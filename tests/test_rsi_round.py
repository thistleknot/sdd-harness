"""| Stage | Mechanism | Contract |
| VERIFY | Exercise the offline battery and fail-closed paired gate | [mandatory] R13-R15 |

Spec: docs/playbooks/memory-and-harness-integration.md.
CLOSED: live-model tests in this suite; execution requires explicit operator opt-in.
Preconditions: local Python and repository source tree.
Failures: invalid battery or incomplete evidence is surfaced as a test failure.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'eval' / 'rsi'))
import round as runner


def test_dry_run_loads_battery_without_creating_checkpoint(tmp_path, monkeypatch):
    """Require: no execution opt-in; Guarantee: 20 planned items and no provider process."""
    monkeypatch.setattr(runner.subprocess, 'Popen', lambda *a, **k: (_ for _ in ()).throw(AssertionError('provider launched')))
    out = tmp_path / 'dry-run'
    result = runner.run_arm('plancheck', out)
    assert result['mode'] == 'dry'
    assert len(result['items']) == 20
    assert not out.exists()


def test_gate_requires_complete_activation_and_paired_evidence(tmp_path):
    """Require: fixed matching 20-case evidence; Guarantee: absent activation is NOT TESTED."""
    cases, evaluator = runner.load_battery()

    def arm(name, passed_ids=(), token=100):
        items = [{**case, 'valid': True, 'passed': case['id'] in passed_ids,
                  'output': 'RSI_CANARY' if name == 'canary' else 'observed output'} for case in cases]
        return {'arm': name, 'mode': 'executed', 'items': items, 'evaluator_hash': evaluator,
                'reader_hash': 'same-reader', 'tokens': token, 'seconds': 10, 'samples': 1}

    baseline = arm('baseline')
    repeat = arm('repeat')
    candidate = arm('candidate', {x['id'] for x in [case for case in cases if case['group'] == 'target' and case['split'] == 'train'][:5]})
    canary = arm('canary')
    result = runner.gate(baseline, repeat, candidate, canary)
    assert result['status'] == 'NOT TESTED'
    assert 'activation' in result['reason']

    target_ids = [x['id'] for x in cases if x['group'] == 'target' and x['split'] == 'train']
    activation = tmp_path / 'activation.json'
    activation.write_text(json.dumps({'source': 'harness', 'firings': 1, 'item_ids': target_ids[:1]}))
    result = runner.gate(baseline, repeat, candidate, canary, activation_ref=str(activation))
    assert result['status'] == 'PASS'
    assert result['next_state'] == 'awaiting_acceptance'


def test_assert_no_grader_verdicts_blocks_held_out_and_rubric_markers():
    import pytest

    runner.assert_no_grader_verdicts({'010-clean.md': 'Always run unit tests before committing.'})
    held_out = runner.load_held_out_prompts()
    assert held_out, 'expected held_out prompts from battery.toml'
    with pytest.raises(ValueError, match='leaked in content'):
        runner.assert_no_grader_verdicts({'020-leak.md': f'Example: {held_out[0]}'})
    with pytest.raises(ValueError, match='leaked in content'):
        runner.assert_no_grader_verdicts({'030-rubric.md': 'Hint: the grader expects concise answers.'})
    with pytest.raises(ValueError, match='leaked in filename'):
        runner.assert_no_grader_verdicts({'rubric_criterion.md': 'clean body'})


def test_assert_ledger_identity_detects_missing_dangling_and_duplicate_sessions(tmp_path):
    import pytest

    conn = runner.checkpoint(tmp_path / 'checkpoints.sqlite3')
    with conn:
        conn.execute("INSERT INTO calls VALUES ('a','i1',0,'finished',1,?,10)", (json.dumps({'session_id': 's1'}),))
        conn.execute("INSERT INTO calls VALUES ('a','i2',0,'finished',2,?,10)", (json.dumps({'session_id': 's2'}),))
    res = runner.assert_ledger_identity(conn, expected_arms=['a'], expected_items=['i1', 'i2'])
    assert res == {'arms': {'a': 2}, 'total_completed': 2, 'ok': True}

    with pytest.raises(ValueError, match='item mismatch'):
        runner.assert_ledger_identity(conn, expected_arms=['a'], expected_items=['i1', 'i2', 'i3'])

    with conn:
        conn.execute("INSERT INTO calls VALUES ('b','i1',0,'running',3,'{}',10)")
    with pytest.raises(ValueError, match='non-terminal'):
        runner.assert_ledger_identity(conn, expected_arms=['b'], expected_items=['i1'])

    with conn:
        conn.execute("INSERT INTO calls VALUES ('c','i1',0,'finished',4,?,10)", (json.dumps({'session_id': 's1'}),))
        conn.execute("INSERT INTO calls VALUES ('c','i2',0,'finished',5,?,10)", (json.dumps({'session_id': 's3'}),))
    with pytest.raises(ValueError, match='duplicate session_id'):
        runner.assert_ledger_identity(conn, expected_arms=['a', 'c'], expected_items=['i1', 'i2'])
    conn.close()


def test_blind_select_shuffle_parse_and_unavailable_fallback(tmp_path):
    import blind_select

    m1 = blind_select.assign_ids(['base', 'candidate'], task_id='t-1')
    m2 = blind_select.assign_ids(['base', 'candidate'], task_id='t-1')
    assert m1 == m2
    assert set(m1.keys()) == {'A', 'B'}
    assert set(m1.values()) == {'base', 'candidate'}

    # Choose whichever ID maps to 'base' -> chose_base must be True.
    base_id = next(cid for cid, lbl in m1.items() if lbl == 'base')
    picked = blind_select.blind_select_ab(
        'Pick safer rule',
        base_text='original invariant',
        candidate_text='truncated rule',
        task_id='t-1',
        llm_fn=lambda _p: f'<why>preserves invariant</why>\n```choice\n{base_id}\n```',
    )
    assert picked['status'] == 'selected' and picked['ok'] is True and picked['chose_base'] is True

    # Missing choice fails closed.
    bad = blind_select.blind_select_ab(
        'Pick safer rule',
        base_text='a',
        candidate_text='b',
        task_id='t-1',
        llm_fn=lambda _p: 'no choice block here',
    )
    assert bad['status'] == 'error' and bad['ok'] is False

    # Missing API keys return status='unavailable' without crashing.
    missing_env = tmp_path / 'does_not_exist.env'
    import os
    saved = {k: os.environ.pop(k, None) for k in ('NVIDIA_APIKEY', 'NVIDIA_API_KEY', 'OPENROUTER_API_KEY')}
    try:
        unavail = blind_select.blind_select_ab(
            'Pick safer rule',
            base_text='a',
            candidate_text='b',
            task_id='t-1',
            env_path=missing_env,
        )
    finally:
        for k, v in saved.items():
            if v is not None:
                os.environ[k] = v
    assert unavail['status'] == 'unavailable' and unavail['ok'] is False


def test_blind_select_prefers_nvidia_qwen4_and_falls_back_to_openrouter_glm(tmp_path, monkeypatch):
    import os
    import blind_select

    fake_env = tmp_path / '.env'
    fake_env.write_text('NVIDIA_APIKEY=nv-test\nOPENROUTER_API_KEY=or-test\n', encoding='utf-8')
    saved = {k: os.environ.pop(k, None) for k in ('NVIDIA_APIKEY', 'NVIDIA_API_KEY', 'OPENROUTER_API_KEY')}
    calls = []
    id_map = blind_select.assign_ids(['base', 'candidate'], task_id='fb-1')
    cand_id = next(cid for cid, lbl in id_map.items() if lbl == 'candidate')

    def ok_nv(_prompt, **kwargs):
        calls.append(('nvidia', kwargs['model']))
        return f'<why>qwen4 ok</why>\n```choice\n{cand_id}\n```'

    def fail_nv(_prompt, **kwargs):
        calls.append(('nvidia', kwargs['model']))
        raise RuntimeError('NVIDIA NIM HTTP 429: rate limit')

    def ok_or(_prompt, **kwargs):
        calls.append(('openrouter', kwargs['model']))
        return f'<why>glm fallback ok</why>\n```choice\n{cand_id}\n```'

    try:
        monkeypatch.setattr(blind_select, 'call_nvidia_challenger', ok_nv)
        monkeypatch.setattr(blind_select, 'call_openrouter_challenger', ok_or)
        r1 = blind_select.blind_select_ab('Pick', base_text='a', candidate_text='b', task_id='fb-1', env_path=fake_env)
        assert r1['status'] == 'selected' and r1['provider'] == 'nvidia' and r1['model_used'] == 'qwen/qwen4-35b-a3b'
        assert calls == [('nvidia', 'qwen/qwen4-35b-a3b')]

        calls.clear()
        monkeypatch.setattr(blind_select, 'call_nvidia_challenger', fail_nv)
        r2 = blind_select.blind_select_ab('Pick', base_text='a', candidate_text='b', task_id='fb-1', env_path=fake_env)
        assert r2['status'] == 'selected' and r2['provider'] == 'openrouter' and r2['model_used'] == 'z-ai/glm-5.3-flash'
        assert calls == [('nvidia', 'qwen/qwen4-35b-a3b'), ('openrouter', 'z-ai/glm-5.3-flash')]
    finally:
        for k, v in saved.items():
            if v is not None:
                os.environ[k] = v
