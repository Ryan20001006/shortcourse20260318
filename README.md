<<<<<<< HEAD
# StraitWatch

StraitWatch is a desktop-first geopolitical intelligence dashboard focused on Iran, the Strait of Hormuz, energy markets, shipping flows, critical minerals, and related breaking news.

## Stack

- Frontend: Vue 3, Vite, TypeScript, Tailwind CSS, Pinia, ECharts, MapLibre GL JS
- Backend: FastAPI, Python 3.11+
- Data: provider adapters with mock fallback

## Monorepo Structure

```text
backend/   FastAPI application and provider adapters
frontend/  Vue dashboard application
shared/    Shared contract notes and future cross-stack schema home
```

## Quick Start

### Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend expects the API at `http://localhost:8000` by default.

## Environment Files

- Backend example: [backend/.env.example](/Users/ryan/Documents/New project/backend/.env.example)
- Frontend example: [frontend/.env.example](/Users/ryan/Documents/New project/frontend/.env.example)

## Replacing Mock Providers

Provider implementations live in `backend/app/providers/`. Today they return realistic mock payloads from `backend/app/mock/data.py`.

To plug in real services later:

- Markets and commodities: add adapters for exchange or market data APIs in `backend/app/providers/market.py`
- News: add RSS, editorial, or intelligence-feed adapters in `backend/app/providers/news.py`
- Shipping and route risk: add AIS or maritime intelligence adapters in `backend/app/providers/map.py`
- Minerals and supply chain: add trade/custom analytics providers in `backend/app/providers/minerals.py`

Keep the route layer unchanged and return the same Pydantic response models so the frontend does not need to change.

## Notes

- No secrets are hardcoded.
- The app is client-side rendered only.
- Mock data includes degraded-source metadata to exercise UI states.
- Refresh timestamps and source labels are exposed by the API and rendered in the UI.

=======
# Short-course-20260318
>>>>>>> ff19ecebcd8679ae7146562bdf9b79c159802d0c
