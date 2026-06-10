# AI Agent Security Guardian — Project Overview

## Summary

AI Agent Security Guardian is an enterprise-focused backend + frontend application that provides runtime protections and monitoring for autonomous AI agents. It includes rule-based prompt firewalling, secret scanning, RAG protection, MCP tool evaluation, policy management, analytics, and agent trust scoring.

## Repository layout

- `backend/` — FastAPI backend service (primary API). Key subfolders:
  - `routes/` — FastAPI route handlers (API surface)
  - `services/` — Business logic: `risk_engine`, `prompt_firewall`, `mcp_protection`, `secret_scanner`, `rag_protection`, `action_monitor`, `trust_engine`
  - `models/` — Pydantic models and DTOs
  - `database/` — MongoDB connection helper using Motor
  - `tests/` — Unit tests (pure, non-DB) and test README

- `frontend/` — Vite + React UI demonstrating dashboards and tools
- `docker-compose.yml` — Example composition for local dev (frontend + backend + db)
- `README.md` — project-level README (short)

## Key functionality

- Prompt analysis and persistence (`services/prompt_firewall.py`)
- Rule-based risk scoring (`services/risk_engine.py`)
- Secret detection (`services/secret_scanner.py`)
- RAG (retrieval-augmented generation) protection scanning (`services/rag_protection.py`)
- MCP tool evaluation and registry (`services/mcp_protection.py`)
- Action monitoring / policy enforcement (`services/action_monitor.py`)
- Agent trust scoring (`services/trust_engine.py`)

## Important files

- Backend entry: [backend/main.py](backend/main.py#L1-L53)
- MongoDB helper: [backend/database/mongodb.py](backend/database/mongodb.py#L1-L40)
- Risk engine: [backend/services/risk_engine.py](backend/services/risk_engine.py#L1-L64)
- Prompt firewall service: [backend/services/prompt_firewall.py](backend/services/prompt_firewall.py#L1-L100)
- MCP protection: [backend/services/mcp_protection.py](backend/services/mcp_protection.py#L1-L200)

## Environment & prerequisites

- Python 3.11+ (recommended)
- MongoDB for full integration tests / runtime (local or hosted)
- Environment variables (typical):
  - `MONGODB_URL` — MongoDB connection string (default: `mongodb://localhost:27017/guardian_db`)
  - `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` — optional AI provider keys for explanation/chat features

## Setup (developer)

1. Install Python 3.11+ and create a virtual environment in `backend/`:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pytest anyio
```

2. Run unit tests (these are pure unit tests and do not require MongoDB):

```powershell
pytest -q
```

3. Start the backend (requires MongoDB for full functionality):

```powershell
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

4. Frontend (optional):

```bash
cd frontend
npm install
npm run dev
```

## Tests added by assistant

- `backend/tests/test_services.py` — lightweight tests for `risk_engine`, `secret_scanner`, `mcp_protection`, and `rag_protection`.
- `backend/tests/conftest.py` — adjusts `sys.path` so tests import backend modules when run from the repo root.

## Running without external services

- Many server functions depend on MongoDB or external AI provider keys. The unit tests added avoid external dependencies and should pass after installing `requirements.txt` and `pytest`.

## Common runtime issues & notes

- `get_db()` raises `RuntimeError` if `connect_db()` hasn't been called — when running the app via `uvicorn main:app`, the startup lifespan calls `connect_db()`.
- AI client code paths will try Anthropic first if `ANTHROPIC_API_KEY` exists, then OpenAI. Missing API keys lead to 503 in some routes.
- Regex patterns and categorisation live in `risk_engine.py` and `secret_scanner.py`. Adjust patterns carefully — tests exercise core patterns.

## Next steps / suggestions

- Add integration tests that spin up a test MongoDB (e.g., with `mongomock` or a test container) and exercise routers.
- Add GitHub Actions workflow to run the pytest suite on push/PR.
- Harden CORS and production config before deployment.

## License & attribution

Check root `README.md` for licensing details. Contact the project owner for contribution rules.

---

If you'd like, I can also add a `docs/` folder with endpoint reference and example curl commands, or create a GitHub Actions CI workflow to run tests automatically.
