# AGENTS (root)

Last-updated: 2026-04-24

Purpose
- High-level project guidance and pointer hub. Keep this file concise; domain specifics live in docs/.

Docs (domain specifics)
- Backend notes: docs/backend.md
- Frontend notes: docs/frontend.md
- CI and contribution: docs/CI.md and docs/CONTRIBUTING.md

Quick commands
- Stamp docs: python scripts/stamp_last_updated.py
- Run backend: cd backend && ./.venv/bin/uvicorn app.main:app --reload --port 8000
- Run frontend: cd frontend && npm install && npm run dev

Notes
- For detailed working agreements, validation checks, and run commands see the domain docs above.
