#!/usr/bin/env python3
"""
Simple script to update or insert a `Last-updated: YYYY-MM-DD` header in markdown files under docs/ and the root AGENTS.md.
Usage: python scripts/stamp_last_updated.py [paths...]
If no paths provided, defaults to docs/ and AGENTS.md
"""
import sys
from pathlib import Path
from datetime import date

TODAY = date.today().isoformat()

def stamp_file(p: Path):
    text = p.read_text(encoding='utf-8')
    lines = text.splitlines()
    # Find existing Last-updated line (case-insensitive)
    for i, ln in enumerate(lines[:8]):
        if ln.lower().startswith('last-updated:') or ln.lower().startswith('last-updated'):
            lines[i] = f'Last-updated: {TODAY}'
            p.write_text('\n'.join(lines) + '\n', encoding='utf-8')
            return True
    # Insert after first heading if none found
    for i, ln in enumerate(lines[:8]):
        if ln.strip().startswith('#'):
            insert_at = i+1
            lines.insert(insert_at, f'Last-updated: {TODAY}')
            p.write_text('\n'.join(lines) + '\n', encoding='utf-8')
            return True
    # Fallback: prepend
    p.write_text(f'Last-updated: {TODAY}\n' + text, encoding='utf-8')
    return True


def main():
    paths = sys.argv[1:] or ['docs', 'AGENTS.md']
    modified = []
    for p in paths:
        path = Path(p)
        if path.is_dir():
            for md in path.rglob('*.md'):
                if stamp_file(md):
                    modified.append(str(md))
        elif path.is_file():
            if stamp_file(path):
                modified.append(str(path))
    if modified:
        print('Stamped:', '\n'.join(modified))
    else:
        print('Nothing stamped')

if __name__ == '__main__':
    main()
