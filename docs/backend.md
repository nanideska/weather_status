# Backend Notes

Last-updated: 2026-04-24

Purpose
- Backend-specific run, test, DB, and migration guidance for contributors.

Run & dev
- Preferred: `flox activate && flox services start` (when using Flox).
- Manual run (dev):

  ```bash
  cd backend
  # activate venv if present
  . ./.venv/bin/activate
  # run uvicorn on port 8000
  ./.venv/bin/uvicorn app.main:app --reload --port 8000
  ```

Database
- Lightweight SQLite is used for persistence. The project performs simple DDL at startup (see backend/app/main.py).
- For schema changes:
  - Add a migration plan and backup data before destructive changes.
  - Prefer non-destructive evolution (add columns, backfill, then switch reads).
- Indexes: add indexes on frequently queried columns (e.g., readings.location_id, observed_at) when data grows.

Environment
- Keep secrets and API keys out of source. Use a backend/.env.example to document required variables.
- Example variables to define in backend/.env (documented):
  - PROVIDER_API_KEY=...
  - DATABASE_URL=sqlite:///data/db.sqlite

Testing
- Unit tests: `cd backend && ./.venv/bin/pytest`.
- Tests should avoid touching production data; use fixtures, temp DBs, or mocks.
- Add tests for new endpoints and for DB migration steps when applicable.

Validation checklist (before PR)
- `python -m compileall app` (quick sanity check)
- `pytest` (unit tests)
- Document any manual verification steps in the PR description.

Operational notes
- If multiple processes attempt to bind the same port (8000), stop the other process (flox or manual uvicorn) before starting a dev server.
- For production deployments, use a proper process manager and a separate DB (SQLite is fine for prototypes only).

Contact
- Document the relevant owners or teams in the PR if changes affect shared infra.

