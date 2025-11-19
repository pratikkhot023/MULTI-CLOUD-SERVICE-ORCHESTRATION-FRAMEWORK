# Setup Guide

## Prerequisites
- Python 3.11+
- Node.js 18+
- MongoDB (local or Atlas)
- AWS, Azure, and OpenStack credentials with sufficient permissions

## Backend Installation
```bash
cd multi-cloud-orchestrator/backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create `.env` with credentials:
```
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...
AWS_REGION=us-east-1
AZURE_SUBSCRIPTION_ID=...
AZURE_RESOURCE_GROUP=...
OS_AUTH_URL=...
OS_USERNAME=...
OS_PASSWORD=...
MONGODB_URI=mongodb://localhost:27017
```

Run FastAPI:
```bash
uvicorn backend.src.main:app --host 0.0.0.0 --port 8000 --reload
```

## Frontend Installation
```bash
cd multi-cloud-orchestrator/frontend
npm install
npm run dev
```
The Vite dev server proxies `/api` calls to `localhost:8000`.

## Connecting Clouds
- **AWS**: Ensure IAM user has EC2 + CloudWatch permissions.
- **Azure**: `az login` or set service principal vars for `DefaultAzureCredential` to succeed.
- **OpenStack**: Source `openrc` file or export variables used by `openstacksdk`.

## Mock Deployments
If credentials are absent, SDK calls fall back to logging-only execution. You can still exercise the API and UI flows; the orchestrator returns synthetic resource IDs and metrics.
