# NBS-Pulse

NBS-Pulse is a containerized geospatial analytics platform for monitoring and forecasting the long-term sustainability of urban Nature-Based Solutions in Astana, Kazakhstan.

## Overview

The application combines an interactive Astana GIS catalog, sustainability analytics, climate-scenario forecasting, and threshold-based risk alerts. It is an academic prototype for a Master's thesis and modular frontend architecture coursework.

## System Architecture

The React frontend is organized by business feature. Containers connect Redux state and asynchronous thunks to stateless presenters. A shared HTTP client provides authentication headers and normalized errors. FastAPI exposes REST endpoints and delegates through services, repositories, MongoDB, and Redis. Nginx provides the public gateway.

## Tech Stack

- Frontend: React 18, JavaScript, Vite, Redux Toolkit, Tailwind CSS, React Leaflet, Recharts, lucide-react.
- Backend: Python 3.13, FastAPI, Pydantic v2, Motor, Redis, JWT, Loguru, uv.
- Infrastructure: Docker Compose, Nginx, MongoDB 7, Redis 7.

## Project Structure

```text
frontend/src/app                 Application shell and Redux store
frontend/src/shared              HTTP client, reusable UI, risk hook
frontend/src/features/auth       Authentication and profile UI
frontend/src/features/nbsCatalog GIS map and asset catalog
frontend/src/features/analyticsForecast Analytics and forecast drawer
frontend/src/features/riskAlerts Threshold controls and alert feed
backend/src/nbs_platform/api     FastAPI route modules
backend/src/nbs_platform/service Business use cases
backend/src/nbs_platform/repository MongoDB and cache adapters
backend/src/nbs_platform/schema   Pydantic DTOs
infra/default.conf               Nginx gateway configuration
docker-compose.yaml              Development deployment topology
```

## Getting Started

Requirements: Docker Desktop with Compose. Create an optional `.env` file for deployment secrets, then run:

```bash
docker compose up --build -d
```

Open `http://localhost`. The development Compose configuration enables frontend HMR and backend reload. For local frontend development, run `npm install` and `npm run dev` inside `frontend` while the backend is available on port 8000.

## API Endpoints

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/api/v1/auth/register` | Register and issue JWT |
| POST | `/api/v1/auth/login` | Authenticate and issue JWT |
| GET | `/api/v1/auth/me` | Return the current user |
| POST | `/api/v1/auth/logout` | Revoke the Redis-backed session |
| GET | `/api/assets` | List NBS assets |
| GET | `/api/analytics/{asset_id}?scenario=baseline\|heatwave` | Return cached analytics |
| GET | `/api/alerts?threshold={n}&scenario={scenario}` | Evaluate alerts |
| POST | `/api/alerts/evaluate` | Evaluate alerts from a JSON body |
| GET | `/api/health` | Return service health |

## Demo Credentials

Email: `researcher@aitu.edu.kz`  
Password: `astana2026`

The demo account and seeded Astana zones are for coursework demonstration only. Replace the default JWT secret and credentials before any non-academic deployment.
