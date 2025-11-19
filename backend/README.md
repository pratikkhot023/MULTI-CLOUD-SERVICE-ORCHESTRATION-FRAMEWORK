# Backend

FastAPI-powered orchestration core exposing a REST API that consumes YANG models
to deploy VNFs across AWS, Azure, and OpenStack.

## Run locally

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export AWS_ACCESS_KEY_ID=xxx
export AWS_SECRET_ACCESS_KEY=yyy
uvicorn backend.src.main:app --reload
```

## Environment variables

- `AWS_REGION`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`
- `AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`
- `OS_AUTH_URL`, `OS_USERNAME`, `OS_PASSWORD`, etc.
- `MONGODB_URI`

## Key modules

- `src/yang` – YANG models & parser
- `src/cloud_providers` – Cloud SDK shims
- `src/orchestrator` – Service, scaling, monitoring and policy engines
