"""FastAPI routes for orchestrator."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException

from backend.src.api import schemas
from backend.src.orchestrator.service_orchestrator import ServiceOrchestrator
from backend.src.utils.logger import logger

router = APIRouter(prefix="/api", tags=["orchestrator"])


def get_orchestrator() -> ServiceOrchestrator:
    return ServiceOrchestrator()


@router.post("/deploy", response_model=schemas.DeployResponse)
async def deploy_service(request: schemas.DeployRequest, orchestrator: ServiceOrchestrator = Depends(get_orchestrator)):
    result = orchestrator.deploy_service_from_yang(request.service_name, request.yang_file)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@router.post("/scale")
async def scale_service(request: schemas.ScaleRequest, orchestrator: ServiceOrchestrator = Depends(get_orchestrator)):
    return orchestrator.scale_service(request.resource_id, request.cloud, request.metrics)


@router.post("/delete")
async def delete_service(request: schemas.DeleteRequest, orchestrator: ServiceOrchestrator = Depends(get_orchestrator)):
    return orchestrator.delete_service(request.resource_id, request.cloud)


@router.get("/status", response_model=schemas.StatusResponse)
async def status(orchestrator: ServiceOrchestrator = Depends(get_orchestrator)):
    return orchestrator.status()


@router.get("/metrics", response_model=list[schemas.MetricsResponse])
async def metrics(orchestrator: ServiceOrchestrator = Depends(get_orchestrator)):
    data = orchestrator.monitor_service()
    return data


@router.post("/policy")
async def apply_policy(request: schemas.PolicyRequest, orchestrator: ServiceOrchestrator = Depends(get_orchestrator)):
    logger.info("Applying policy %s", request)
    return orchestrator.auto_policy_action({"cpu": 0, "memory": 0}, request.dict(exclude_none=True))
