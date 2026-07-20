# Backend — Epiguard AI

FastAPI service that ingests sensor readings, scores them with the AI engine, stores them
in SQLite, and raises alerts.

## Run
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```
API docs: http://localhost:8000/docs

## Endpoints
| Method | Path                | Purpose                                    |
|--------|---------------------|--------------------------------------------|
| POST   | `/readings/`        | Ingest a real sensor reading               |
| POST   | `/readings/simulate`| Generate one simulated reading (demo mode) |
| GET    | `/readings/`        | List recent readings                       |
| GET    | `/readings/alerts`  | List recent alerts                         |
| GET    | `/predict/status`   | Check whether the ML model is loaded       |

## Notes
- DB is SQLite (`epiguard.db`), auto-created on first run. Swap the URL in `database.py`
  for Postgres later — nothing else needs to change.
- Make sure to run `ai-engine/train_model.py` at least once, otherwise this falls back to
  a simple rule-based risk score (still functional, just not ML-based).
