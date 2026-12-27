# Repository guide

MiroFish runs a Vue 3 frontend with Vite and a Flask backend. The backend builds
knowledge graphs in Zep, runs OASIS simulations and writes reports.

## Development

- Use Node.js 20.19 or 22.12+ and Python 3.11 or 3.12 with uv.
- Run `npm run setup:all` from the repository root. Copy `.env.example` to
  `.env` and configure the model and Zep credentials for live runs.
- Run `npm run dev` to start the frontend and backend together.
- Run `npm run build` to check the frontend production build.
- Run `cd backend && uv run --extra dev python -m pytest tests` for backend tests.
  Run `python3 -m unittest discover -s tests` from the root for repository tests.
- The live Zep validation script writes to a remote graph. Keep it separate from
  local tests. Keep credentials and generated files under backend/uploads out of Git.

## English language conventions

Use English for identifiers, paths, comments, documentation, prompts, examples,
logs and interface text. Keep user documents and simulation inputs intact.
Use `locales/en.json` for shared messages. Preserve interpolation placeholders.
Keep machine-readable stage IDs and API keys stable when changing display labels.

When changing report headings, tool output or interview markers, check both
`backend/app/services/zep_tools.py` and `frontend/src/components/Step4Report.vue`.
The frontend parses the Markdown produced by the backend.
