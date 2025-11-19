"""FastAPI application entry-point."""
from __future__ import annotations

import uvicorn
from fastapi import FastAPI

from backend.src.api.routes import router

app = FastAPI(title="Multi-Cloud Service Orchestration Framework")
app.include_router(router)


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("backend.src.main:app", host="0.0.0.0", port=8000, reload=True)
