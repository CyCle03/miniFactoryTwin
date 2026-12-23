# `minifactorytwin` Agent Guide

## Turn-0 Environment & Coordinates
- **Stack:** Python backend + simulator (`/home/ubuntu/minifactorytwin-src/.venv`) & React/Vite/TypeScript frontend (`frontend/`, `pnpm`).
- **Dependencies:** `.venv` and `frontend/node_modules` exist; do not bulk-install packages unprompted.
- **Key Paths:**
  - `backend/tests/` (`test_history.py`, `test_modbus_adapter.py`, `test_api.py`, `test_local_simulator.py`)
  - `simulator/tests/` (`test_vision.py`, `test_machine.py`)
  - `frontend/` (`src/`, `package.json`: `pnpm lint`, `pnpm build`)
  - `docker-compose.yml`, `docker-compose.prod.yml`, `docker-compose.vision.yml`, `ops/`

## Verification Gate
- **Python:** `/home/ubuntu/minifactorytwin-src/.venv/bin/pytest -q` (from repo root or `backend/` / `simulator/`)
- **Frontend:** `cd frontend && pnpm lint && pnpm build`

## Execution Rules
- Batch independent `read_file` calls in one turn; keep `1–8` file edits within a single subagent rather than splitting into parallel workers.
- Use **TDD Fail-First** for bugfixes and Modbus/vision/API boundary changes; run a read-only cross-model review on Modbus/hardware/file-I/O diffs.
- Do not modify `docker-compose*.yml` or restart production/vision containers without explicit user approval.
