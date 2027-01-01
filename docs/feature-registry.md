# Feature registry contract

The operator requested a durable catalog of harness features with a SQLite source
and a derived Markdown view. A feature records a title, description, evidence,
and zero or more existing harness requirement IDs. Unlinked entries remain
explicitly open rather than acquiring inferred links. Requirements remain owned
by `specs/specs.db`; this catalog does not modify that database.

`python scripts/features.py add --title ... --description ... --evidence ...`
adds a record and renders `features.md`. Supply `--requirement ID` repeatedly
for supported links. `python scripts/features.py render` regenerates the view.
The view includes both feature-to-requirement and requirement-to-feature indexes.
Validate links against the actual Specs database before writing and on rendering.
Only record a feature when its evidence is available. The initial catalog is
partial and must not be treated as a complete inventory of historical features.

When reviewing a requirement, run `python scripts/features.py requirement ID`
from the harness root to find linked catalog entries. This query supplements the
Specs graph and does not register feature nodes in that graph. Recording a link
requires evidence that the requirement governs the feature. The database commit
precedes replacement of the view. If rendering fails after a commit, run the
render command again to repair the view from the database.
