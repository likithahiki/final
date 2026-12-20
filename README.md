# Virtual Organ-on-Chip

A microfluidic simulation with machine-learning monitoring and a FastAPI backend.

---

## Quickstart — standalone simulation

Open **`Virtual Organ-on-chip.html`** in any modern browser.  
An internet connection is needed for fonts and Three.js (loaded from CDN).  
Every reading on the page is simulated. This is an illustrative model, not a validated physical-chip or CFD simulation.

---

## Frontend (React + Vite)

The React app (`src/`) is a lightweight shell that connects to the backend.  
The full simulation lives in `Virtual Organ-on-chip.html`.

```bash
npm install
npm run dev        # http://localhost:5173
npm run build
```

Copy `.env.example` to `.env` and fill in your Supabase credentials if you are using Supabase:

```
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_PUBLISHABLE_KEY=sb_publishable_...
```

---

## Backend (FastAPI)

```bash
cd backend
pip install -r requirements.txt
uvicorn backend.main:app --reload   # http://localhost:8000
```

Interactive API docs: `http://localhost:8000/docs`

### Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/health` | Liveness check |
| GET | `/api/device/status` | Simulated pump state |
| POST | `/api/telemetry` | Ingest a sensor reading |
| GET | `/api/telemetry/latest` | Most recent reading |
| GET | `/api/dashboard` | Latest reading + analysis + recommendations |
| POST | `/api/ai/analyze` | Rule-based analysis of a reading |
| POST | `/api/control/pump` | Send ON/OFF pump command |
| GET | `/api/control/history` | Recent pump commands |
| POST | `/api/experiments` | Create an experiment record |
| GET | `/api/experiments` | List experiment records |

> All readings and device outputs are simulated.  No physical hardware is controlled.

---

## Project structure

```
├── Virtual Organ-on-chip.html   # Standalone simulation (open in browser)
├── index.html                   # Vite entry point
├── src/
│   ├── main.jsx
│   └── App.jsx
├── backend/
│   ├── main.py                  # FastAPI application
│   ├── database.py              # SQLite helpers
│   ├── schemas.py               # Pydantic request models
│   ├── models.py                # ORM stubs (future use)
│   ├── requirements.txt
│   └── services/
│       ├── analysis.py          # Rule-based telemetry analysis
│       ├── recommendations.py   # Maps flags to suggestions
│       └── device.py            # Simulated pump interface
└── .env.example
```
