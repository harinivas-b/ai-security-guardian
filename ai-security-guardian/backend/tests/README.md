Run these tests from the repository root or from the `backend/` folder.

Setup (one-time):

```bash
python -m pip install -r backend/requirements.txt
python -m pip install pytest anyio
```

Run tests:

```bash
# from repo root
pytest -q

# or from backend folder
cd backend
pytest -q
```

Notes:
- Tests are lightweight unit tests that avoid touching the database and external AI providers.
- If you run into import errors, ensure `python` on PATH is the same environment where dependencies were installed.
