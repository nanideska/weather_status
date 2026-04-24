# Frontend Notes

Last-updated: 2026-04-24

Purpose
- Frontend developer guidance, build/run steps, and notes on experimental features.

Run & dev
- Install dependencies: `cd frontend && npm ci`
- Dev server: `npm run dev`
- Build: `npm run build`

Testing & linting
- Run available tests: `npm test` (if present).
- Add linters and run them locally and in CI before merging.

Experimental routes
- /map/leaflet — Leaflet CDN prototype: markers for saved locations.
- /map/onemap — OneMap tiles via Leaflet (may require API key); falls back to iframe viewer.

Assets & fonts
- Reference CSS may reference proprietary fonts (e.g., SF Pro). Replace with open fonts for reproducible builds or commit fonts with correct licensing.

Charts & visualization
- Charts use Chart.js (react-chartjs-2). Time formatting is client-side via toLocaleString; consider time-axis libraries for better UX.

Validation checklist (before PR)
- `npm run build` succeeds
- Charts and experimental routes render without console errors
- Images/fonts referenced in CSS are resolvable or documented to be optional

Deployment notes
- Ensure frontend is built and served with correct base path if reverse-proxied.

