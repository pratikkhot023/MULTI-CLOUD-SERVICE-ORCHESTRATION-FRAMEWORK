# Multi-Cloud Service Orchestration Framework

Lightweight ONAP-style orchestrator coordinating AWS, Azure, and OpenStack deployments from YANG service definitions. Includes a FastAPI backend, React dashboard, and comprehensive documentation.

## Structure
- `backend/` – FastAPI app, orchestrator engines, cloud clients, YANG parser.
- `frontend/` – React + Tailwind dashboard built with Vite.
- `docs/` – Architecture, API reference, setup guide, YANG overview, project report.

## Quick Start
```bash
# Backend
cd multi-cloud-orchestrator/backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.src.main:app --reload

# Frontend
cd ../frontend
npm install
npm run dev
```

Visit `http://localhost:5173` for the dashboard. API docs available at `http://localhost:8000/docs`.

## Key Features
- YANG-driven service templates
- AWS/Azure/OpenStack provider adapters
- Policy-based scaling and monitoring engines
- RESTful orchestration API
- React dashboard with inventory, monitoring, and logs views

## Documentation
Detailed architecture diagrams, setup guidance, and project report live under `docs/`.
