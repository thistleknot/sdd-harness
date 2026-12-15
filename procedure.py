"""AIP-style enforced procedure, audit log, and NOOA-style pass-by-reference views.

Provides a declarative 10-stage pipeline runner (`HarnessProcedure`) for the
`LOAD -> LOAD_RULES -> PROJECT -> ROUTE -> FILTER -> CAVEMAN -> RULE_PLUGIN -> CLEAN -> WRITE -> VERIFY`
harness sync lifecycle, plus read-only bounded-preview views (`RuleStoreView`,
`RegistryView`) so callers inspect metadata and slices instead of bulk prompt dumps.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import time
from typing import Any, Callable, Literal, Sequence
import yaml


StepMode = Literal["deterministic", "llm"]
StepStatus = Literal["passed", "failed"]

PIPELINE_STAGES: tuple[tuple[str, bool, tuple[str, ...]], ...] = (
    ("LOAD", True, ()),
    ("LOAD_RULES", True, ("LOAD",)),
    ("PROJECT", True, ("LOAD", "LOAD_RULES")),
    ("ROUTE", False, ("PROJECT",)),
    ("FILTER", False, ("PROJECT",)),
    ("CAVEMAN", False, ("PROJECT",)),
    ("RULE_PLUGIN", False, ("LOAD_RULES", "PROJECT")),
    ("CLEAN", True, ("PROJECT",)),
    ("WRITE", True, ("CLEAN",)),
    ("VERIFY", True, ("WRITE",)),
)


@dataclass(frozen=True)
class ProcedureStep:
    """One declarative step in an enforced harness procedure.

    Require: `name` is unique within a procedure; `fn` accepts a shared `state` dict.
    Guarantee: `required_prior` names steps that must have status `passed` first.
    """

    name: str
    mode: StepMode
    fn: Callable[[dict[str, Any]], Any]
    required_prior: tuple[str, ...] = ()
    mandatory: bool = True


@dataclass(frozen=True)
class StepAuditRecord:
    """Immutable audit entry recorded for every executed procedure step."""

    step_name: str
    mode: StepMode
    status: StepStatus
    duration_s: float
    summary: str = ""
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """Return a JSON-serializable dict representation."""
        return asdict(self)


class ProcedureError(RuntimeError):
    """Raised when a mandatory AIP step fails or preconditions are violated."""


class HarnessProcedure:
    """Enforced, auditable step runner for the harness sync pipeline.

    Require: steps are registered in valid topological order with unique names.
    Guarantee: no step runs unless all `required_prior` steps passed; every
               execution appends a `StepAuditRecord` to `self.audit_log`.
    Maintain: `state` holds intermediate stage artifacts without silent mutation
              when a mandatory step fails.
    Assert: a failed mandatory step raises `ProcedureError` immediately.
    """

    def __init__(self, steps: Sequence[ProcedureStep]) -> None:
        seen: set[str] = set()
        for step in steps:
            if step.name in seen:
                raise ValueError(f"Duplicate procedure step: {step.name}")
            seen.add(step.name)
        self.steps = list(steps)
        self.audit_log: list[StepAuditRecord] = []

    def run(self, initial_state: dict[str, Any] | None = None) -> dict[str, Any]:
        """Execute all steps in order, enforcing preconditions and recording audits."""
        state: dict[str, Any] = dict(initial_state or {})
        passed: set[str] = set()
        self.audit_log = []

        for step in self.steps:
            missing = [req for req in step.required_prior if req not in passed]
            if missing:
                msg = f"Step '{step.name}' blocked; missing prior steps: {missing}"
                self.audit_log.append(
                    StepAuditRecord(
                        step_name=step.name,
                        mode=step.mode,
                        status="failed",
                        duration_s=0.0,
                        error=msg,
                    )
                )
                raise ProcedureError(msg)

            t0 = time.monotonic()
            try:
                out = step.fn(state)
                dt = round(time.monotonic() - t0, 4)
                summary = f"type={type(out).__name__}"
                if isinstance(out, dict) and "summary" in out:
                    summary = str(out["summary"])
                self.audit_log.append(
                    StepAuditRecord(
                        step_name=step.name,
                        mode=step.mode,
                        status="passed",
                        duration_s=dt,
                        summary=summary,
                    )
                )
                passed.add(step.name)
            except Exception as ex:
                dt = round(time.monotonic() - t0, 4)
                err = f"{type(ex).__name__}: {ex}"
                self.audit_log.append(
                    StepAuditRecord(
                        step_name=step.name,
                        mode=step.mode,
                        status="failed",
                        duration_s=dt,
                        error=err,
                    )
                )
                if step.mandatory:
                    raise ProcedureError(f"Mandatory step '{step.name}' failed: {err}") from ex

        return state

    def export_audit(self) -> list[dict[str, Any]]:
        """Return the full step audit trail as JSON-serializable dicts."""
        return [rec.to_dict() for rec in self.audit_log]


def _slice_record(name: str, text: str, digest: str, offset: int, limit: int) -> dict[str, Any]:
    """Return a bounded slice payload for pass-by-reference fragment reads."""
    if offset < 0:
        raise ValueError("offset must be >= 0")
    if limit <= 0:
        raise ValueError("limit must be > 0")
    total = len(text)
    content = text[offset : offset + limit]
    return {
        "name": name,
        "offset": offset,
        "limit": limit,
        "total_chars": total,
        "sha256": digest,
        "content": content,
        "has_more": (offset + limit) < total,
    }


def _preview_record(
    name: str,
    text: str,
    digest: str,
    max_chars: int,
    **extra: Any,
) -> dict[str, Any]:
    """Return a bounded preview summary without dumping full content."""
    return {
        "name": name,
        "sha256": digest,
        "total_chars": len(text),
        "preview": text[:max_chars],
        "truncated": len(text) > max_chars,
        **extra,
    }


class RuleStoreView:
    """NOOA-style pass-by-reference, read-only view over rule fragments or RuleStore SQLite.

    Require: `source_dir` and/or `database` are optional Path references.
    Guarantee: never writes to the filesystem or SQLite; returns bounded previews/slices.
    """

    def __init__(
        self,
        *,
        source_dir: Path | None = None,
        database: Path | None = None,
    ) -> None:
        self.source_dir = Path(source_dir) if source_dir is not None else None
        self.database = Path(database) if database is not None else None

    def _load_source_fragments(self) -> list[dict[str, Any]]:
        if self.source_dir is None or not self.source_dir.is_dir():
            return []
        fragments: list[dict[str, Any]] = []
        for path in sorted(self.source_dir.glob("*.md"), key=lambda item: item.name.casefold()):
            raw = path.read_bytes()
            text = raw.decode("utf-8")
            if not text.startswith("---\n") and not text.startswith("---\r\n"):
                continue
            match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", text, re.DOTALL)
            if not match:
                continue
            metadata = yaml.safe_load(match.group(1))
            if not isinstance(metadata, dict) or metadata.get("superseded_by"):
                continue
            audience = metadata.get("harnesses")
            order = metadata.get("order")
            if (
                not isinstance(audience, list)
                or not audience
                or isinstance(order, bool)
                or not isinstance(order, int)
                or order < 0
            ):
                continue
            body = match.group(2)
            if body.startswith("\r\n"):
                body = body[2:]
            elif body.startswith("\n"):
                body = body[1:]
            fragments.append(
                {
                    "name": path.name,
                    "order": order,
                    "audience": sorted(str(a) for a in audience),
                    "sha256": hashlib.sha256(raw).hexdigest(),
                    "body": body,
                }
            )
        return sorted(fragments, key=lambda item: (item["order"], item["name"].casefold()))

    def _load_db_documents(self) -> list[dict[str, Any]]:
        if self.database is None or not self.database.is_file():
            return []
        uri = self.database.resolve().as_uri() + "?mode=ro"
        with sqlite3.connect(uri, uri=True) as db:
            db.row_factory = sqlite3.Row
            docs = db.execute(
                "SELECT document_id, source_sha256, render_sha256, revision FROM documents ORDER BY document_id"
            ).fetchall()
            out: list[dict[str, Any]] = []
            for idx, doc in enumerate(docs):
                rows = db.execute(
                    "SELECT n.payload FROM emissions e JOIN nodes n USING(node_id) "
                    "WHERE e.document_id=? ORDER BY e.emission",
                    (doc["document_id"],),
                ).fetchall()
                body = b"".join(bytes(r["payload"]) for r in rows).decode("utf-8", errors="replace")
                out.append(
                    {
                        "name": doc["document_id"],
                        "order": idx,
                        "audience": [],
                        "sha256": doc["render_sha256"] or doc["source_sha256"],
                        "body": body,
                    }
                )
            return out

    def _resolve_fragments(self) -> list[dict[str, Any]]:
        frags = self._load_source_fragments()
        if frags:
            return frags
        return self._load_db_documents()

    def preview_fragments(
        self,
        client: str | None = None,
        *,
        limit: int = 20,
        max_chars: int = 120,
    ) -> list[dict[str, Any]]:
        """Return bounded metadata and text previews for matching rule fragments."""
        if limit < 0 or max_chars < 0:
            raise ValueError("limit and max_chars must be >= 0")
        items = self._resolve_fragments()
        if client is not None:
            items = [item for item in items if not item["audience"] or client in item["audience"]]
        return [
            _preview_record(
                item["name"],
                item["body"],
                item["sha256"],
                max_chars,
                order=item["order"],
                audience=item["audience"],
            )
            for item in items[:limit]
        ]

    def read_fragment(
        self,
        name: str,
        *,
        offset: int = 0,
        limit: int = 2000,
    ) -> dict[str, Any]:
        """Return a bounded slice of a single named fragment or document."""
        for item in self._resolve_fragments():
            if item["name"] == name:
                return _slice_record(name, item["body"], item["sha256"], offset, limit)
        raise KeyError(f"Unknown rule fragment: {name}")


class RegistryView:
    """NOOA-style pass-by-reference, read-only view over harness.json MCP registry."""

    def __init__(
        self,
        *,
        config: dict[str, Any] | None = None,
        config_path: Path | None = None,
    ) -> None:
        self._config = dict(config) if config is not None else None
        self.config_path = Path(config_path) if config_path is not None else None

    def _data(self) -> dict[str, Any]:
        if self._config is not None:
            return self._config
        if self.config_path is not None and self.config_path.is_file():
            self._config = json.loads(self.config_path.read_text(encoding="utf-8"))
            return self._config
        return {"mcp_servers": {}}

    def preview_fragments(
        self,
        harness: str | None = None,
        *,
        limit: int = 50,
        max_chars: int = 120,
    ) -> list[dict[str, Any]]:
        """Return bounded previews of registered MCP server entries."""
        if limit < 0 or max_chars < 0:
            raise ValueError("limit and max_chars must be >= 0")
        servers = self._data().get("mcp_servers", {})
        previews: list[dict[str, Any]] = []
        for name, srv in servers.items():
            if harness is not None and harness in srv.get("exclude_harnesses", []):
                continue
            rendered = json.dumps(srv, sort_keys=True, ensure_ascii=False)
            digest = hashlib.sha256(rendered.encode("utf-8")).hexdigest()
            previews.append(
                _preview_record(
                    name,
                    rendered,
                    digest,
                    max_chars,
                    server_type=srv.get("type", "unknown"),
                )
            )
            if len(previews) >= limit:
                break
        return previews

    def read_fragment(
        self,
        name: str,
        *,
        offset: int = 0,
        limit: int = 2000,
    ) -> dict[str, Any]:
        """Return a bounded JSON slice of one registered MCP server entry."""
        servers = self._data().get("mcp_servers", {})
        if name not in servers:
            raise KeyError(f"Unknown registry server: {name}")
        rendered = json.dumps(servers[name], indent=2, sort_keys=True, ensure_ascii=False)
        digest = hashlib.sha256(rendered.encode("utf-8")).hexdigest()
        return _slice_record(name, rendered, digest, offset, limit)


def build_sync_procedure(
    *,
    config: dict[str, Any] | None = None,
    targets: Sequence[str] | None = None,
    config_path: Path | None = None,
    source_dir: Path | None = None,
    database: Path | None = None,
    dry_run: bool = True,
    stage_overrides: dict[str, Callable[[dict[str, Any]], Any]] | None = None,
) -> HarnessProcedure:
    """Construct the 10-stage enforced `HarnessProcedure` for harness sync."""
    overrides = dict(stage_overrides or {})

    def _load(state: dict[str, Any]) -> dict[str, Any]:
        if config is not None:
            cfg = dict(config)
        elif config_path is not None:
            cfg = json.loads(Path(config_path).read_text(encoding="utf-8"))
        else:
            import adapter

            cfg = adapter.load_harness()
        state["config"] = cfg
        state["registry_view"] = RegistryView(config=cfg)
        servers = cfg.get("mcp_servers", {})
        return {"summary": f"servers={len(servers)}"}

    def _load_rules(state: dict[str, Any]) -> dict[str, Any]:
        import adapter

        s_dir = source_dir if source_dir is not None else adapter.RULES_SOURCE_DIR
        db_path = database if database is not None else adapter.HARNESS_RULES_DB
        view = RuleStoreView(source_dir=s_dir, database=db_path)
        state["rule_store_view"] = view
        previews = view.preview_fragments(limit=20, max_chars=80)
        return {"summary": f"fragments={len(previews)}"}

    def _project(state: dict[str, Any]) -> dict[str, Any]:
        import adapter

        selected = list(targets) if targets is not None else list(adapter.TARGETS)
        unknown = [t for t in selected if t not in adapter.TARGETS]
        if unknown:
            raise ValueError(f"Unknown sync targets: {unknown}")
        state["planned_targets"] = selected
        state["dry_run"] = dry_run
        return {"summary": f"targets={len(selected)} dry_run={dry_run}"}

    def _optional_stage(stage_name: str) -> Callable[[dict[str, Any]], dict[str, Any]]:
        def _fn(state: dict[str, Any]) -> dict[str, Any]:
            state.setdefault("optional_stages", []).append(stage_name)
            return {"summary": f"{stage_name}:ok"}

        return _fn

    def _clean(state: dict[str, Any]) -> dict[str, Any]:
        state["clean_checked"] = True
        return {"summary": f"dry_run={dry_run}"}

    def _write(state: dict[str, Any]) -> dict[str, Any]:
        if dry_run:
            state["written_targets"] = []
            return {"summary": "dry_run=True; no writes"}
        import adapter

        written: list[str] = []
        for name in state.get("planned_targets", []):
            adapter.TARGETS[name](state["config"])
            written.append(name)
        state["written_targets"] = written
        return {"summary": f"written={len(written)}"}

    def _verify(state: dict[str, Any]) -> dict[str, Any]:
        if "registry_view" not in state or "rule_store_view" not in state:
            raise RuntimeError("Missing pass-by-reference views for verification")
        if "written_targets" not in state:
            raise RuntimeError("WRITE stage did not record written_targets")
        return {"summary": f"verified_targets={len(state['written_targets'])}"}

    defaults: dict[str, Callable[[dict[str, Any]], Any]] = {
        "LOAD": _load,
        "LOAD_RULES": _load_rules,
        "PROJECT": _project,
        "ROUTE": _optional_stage("ROUTE"),
        "FILTER": _optional_stage("FILTER"),
        "CAVEMAN": _optional_stage("CAVEMAN"),
        "RULE_PLUGIN": _optional_stage("RULE_PLUGIN"),
        "CLEAN": _clean,
        "WRITE": _write,
        "VERIFY": _verify,
    }

    steps = [
        ProcedureStep(
            name=name,
            mode="deterministic",
            fn=overrides.get(name, defaults[name]),
            required_prior=prior,
            mandatory=mandatory,
        )
        for name, mandatory, prior in PIPELINE_STAGES
    ]
    return HarnessProcedure(steps)


def run_sync_procedure(
    *,
    config: dict[str, Any] | None = None,
    targets: Sequence[str] | None = None,
    config_path: Path | None = None,
    source_dir: Path | None = None,
    database: Path | None = None,
    dry_run: bool = True,
    stage_overrides: dict[str, Callable[[dict[str, Any]], Any]] | None = None,
    initial_state: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Execute the 10-stage enforced sync procedure and return state plus audit trail."""
    proc = build_sync_procedure(
        config=config,
        targets=targets,
        config_path=config_path,
        source_dir=source_dir,
        database=database,
        dry_run=dry_run,
        stage_overrides=stage_overrides,
    )
    state = proc.run(initial_state)
    return {"state": state, "audit": proc.export_audit()}
