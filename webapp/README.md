# Webapp

Flask/FastAPI web control panel running on the NUC.

## Endpoints (planned)
- `GET /` — Dashboard
- `POST /bot/dispatch` — Send bot out to roam
- `GET /bot/status` — Current bot state
- `GET /encounters` — Encounter history
- `POST /schedule` — Update roam schedule

## Run
```bash
pip install -r requirements.txt
python app.py
```
