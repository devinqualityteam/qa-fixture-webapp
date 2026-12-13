# API

- `GET /`: HTML board, with a state filter.
- `GET /health`: readiness response, `{"status":"ok"}`.
- `GET /api/summary`: number of reports in each lifecycle state, including states with no reports.
- `GET /api/reports`: report collection, with optional exact-match `state` and `trail` parameters. Supplying both applies both filters.

Results are returned in fixture order. An unmatched filter yields an empty collection, not a 404. Unknown paths return 404 and unsupported methods return 405.
