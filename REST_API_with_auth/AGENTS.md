# AGENTS.md

Scope: this `REST_API_with_auth` project only.

## Source of truth
- `models/*.py` field definitions are authoritative for data shape; do not reshape them to match `spec.md`, which may be inaccurate. Use `spec.md` for endpoint behavior and rules only.
- `resources.md` and `permission_table.md` (Azerbaijani) are design notes, not authority over model fields.
- `main.py` is still a scaffold: `/health` is static and `/api/register` uses an in-memory list, while the spec requires `/auth/signup`, `/auth/login`, `/lists`, `/items` and a real DB. Implement toward the spec; do not preserve scaffold route names.
- Agreed stack beyond the spec: SQLAlchemy + Postgres, JWT access/refresh with refresh tokens persisted in the DB (rotation/revocation), pytest + FastAPI `TestClient`.

## Models
- One shared `Base` in `models/base.py`; `models/__init__.py` imports it plus all four models, so `from models import Base, User, List, Item, Share` registers every table. Importing a single model module leaves `Base.metadata` incomplete.
- Circular relationships require `from __future__ import annotations`; import sibling classes only inside `if TYPE_CHECKING:` and write annotations unquoted (`Mapped[list[List]]`), while `relationship()` targets stay strings (`"List"`, `"Item"`, `"Share"`). Editor Ruff flags uppercase module names (N999) and unsorted imports/`__all__` (I001/RUF022), so keep module filenames lowercase and imports sorted.
- Ownership lives on the child: `Item.list_id` and `Share.list_id`; `List.items`/`List.shares` are the relationships. There is deliberately no `Share.user`/`User.shares` relationship — share access goes through `List.shares`, and `Share.user_id` is only a FK filter.
- `Item.__table_args__` must remain a tuple (`CheckConstraint(...),`); a bare constraint breaks import. `Share` enforces `(list_id, user_id)` uniqueness and role in editor/viewer.

## Commands
Run from this directory; dependencies live in the shared repo-root `.venv`:
- Set `$env:SQLALCHEMY_NO_CEXTENSIONS='1'` first — the compiled SQLAlchemy extension is blocked by Application Control here.
- Verify models: `..\.venv\Scripts\python.exe -B -c "from models import Base; print(sorted(Base.metadata.tables))"` → `['items', 'lists', 'shares', 'users']`.
- Serve: `..\.venv\Scripts\python.exe -m uvicorn main:app --reload`
- All tests: `..\.venv\Scripts\python.exe -m pytest`; one test: `..\.venv\Scripts\python.exe -m pytest test_main.py::test_name`. No tests or pytest config exist yet.
- `requirements.txt` includes PyJWT, psycopg and httpx, not installed in the shared venv yet: `..\.venv\Scripts\python.exe -m pip install -r requirements.txt`.

## Rules that are easy to miss
- A list the caller cannot see returns **404, not 403**. Viewers cannot modify; editors cannot share or delete.
- Signup password minimum is 12 characters. Use a slow salted hash, never log passwords or tokens, and throttle login attempts per account and per IP.
- Every validation error uses `{"error": {"code", "message"}}`.
- `/health` must check database reachability, not just return `{"message": "ok"}`.
- `bcrypt.hashpw(b"{user.password}", salt)` in `main.py` hashes the literal string `{user.password}`; encode the actual password to bytes instead.
- The repo-root `.gitignore` excludes `.env` and `*.db`; keep the DB URL and JWT secret in the environment, out of commits.
