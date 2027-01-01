"""Maintain a feature catalog and its generated Markdown view.

Requirements remain in specs/specs.db. Missing requirement links are explicit.
"""
import argparse
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / 'features.db'
SPECS = ROOT / 'specs' / 'specs.db'
VIEW = ROOT / 'features.md'


def main():
    """Add a feature or regenerate the view, validating requirement links."""
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest='command', required=True)
    add = sub.add_parser('add')
    for field in ('title', 'description', 'evidence'):
        add.add_argument('--' + field, required=True)
    add.add_argument('--requirement', type=int, action='append', default=[])
    sub.add_parser('render')
    lookup = sub.add_parser('requirement')
    lookup.add_argument('id', type=int)
    args = parser.parse_args()
    with sqlite3.connect(f'file:{SPECS.as_posix()}?mode=ro', uri=True) as specs, sqlite3.connect(DB) as db:
        db.executescript('CREATE TABLE IF NOT EXISTS features (id INTEGER PRIMARY KEY, title TEXT NOT NULL UNIQUE, description TEXT NOT NULL, evidence TEXT NOT NULL); CREATE TABLE IF NOT EXISTS feature_requirements (feature_id INTEGER NOT NULL REFERENCES features(id), requirement_id INTEGER NOT NULL, PRIMARY KEY(feature_id, requirement_id));')
        db.execute('PRAGMA foreign_keys=ON')
        requirements = dict(specs.execute('SELECT id, title FROM requirements'))
        if args.command == 'requirement':
            if args.id not in requirements:
                parser.error(f'Unknown requirement ID: {args.id}')
            rows = db.execute('SELECT f.id, f.title FROM features f JOIN feature_requirements r ON r.feature_id=f.id WHERE r.requirement_id=? ORDER BY f.id', (args.id,)).fetchall()
            print(f'REQ-{args.id} {requirements[args.id]}')
            for ident, title in rows:
                print(f'F-{ident} {title}')
            if not rows:
                print('No linked features')
            return
        if args.command == 'add':
            missing = set(args.requirement) - requirements.keys()
            if missing:
                parser.error(f'Unknown requirement IDs: {sorted(missing)}')
            cursor = db.execute('INSERT INTO features(title, description, evidence) VALUES (?, ?, ?)', (args.title, args.description, args.evidence))
            db.executemany('INSERT INTO feature_requirements VALUES (?, ?)', [(cursor.lastrowid, i) for i in sorted(set(args.requirement))])
        features = db.execute('SELECT id, title, description, evidence FROM features ORDER BY id').fetchall()
        links = db.execute('SELECT feature_id, requirement_id FROM feature_requirements ORDER BY requirement_id, feature_id').fetchall()
        missing = {r for _, r in links} - requirements.keys()
        if missing:
            raise ValueError(f'Unknown requirement IDs: {sorted(missing)}')
        lines = ['<!-- GENERATED — DO NOT EDIT — source: features.db -->', '# Harness features', '', 'This inventory is partial. Requirement links marked OPEN need review.', '']
        for ident, title, description, evidence in features:
            ids = [r for f, r in links if f == ident]
            refs = ', '.join(f'REQ-{r} ({requirements[r]})' for r in ids) or 'OPEN — no verified requirement link'
            lines.extend([f'## F-{ident} — {title}', '', description, '', f'Evidence: {evidence}', '', f'Requirements: {refs}', ''])
        lines.extend(['# Requirement index', ''])
        for rid in sorted({r for _, r in links}):
            matches = ', '.join(f'F-{f}' for f, r in links if r == rid)
            lines.append(f'- REQ-{rid} {requirements[rid]} — {matches}')
    temporary = VIEW.with_suffix('.md.tmp')
    temporary.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    temporary.replace(VIEW)


if __name__ == '__main__':
    main()
