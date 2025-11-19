"""Pydantic request/response models for FastAPI."""
from __future__ import annotations

from typing import Dict, List, Optional

from pydantic import BaseModel, Field


class DeployRequest(BaseModel):
    service_name: str = Field(..., description="Logical name of the service")
    yang_file: str = Field(..., description="YANG file name stored in repository")


class DeployResponse(BaseModel):
    status: str
    cloud: str
    resource_id: str


class ScaleRequest(BaseModel):
    resource_id: str
    cloud: str
    metrics: Dict[str, float]


class DeleteRequest(BaseModel):
    resource_id: str
    cloud: str


class MetricsResponse(BaseModel):
    resource_id: str
    cpu: float
    memory: float


class StatusResponse(BaseModel):
    resources: List[Dict[str, str]]


class PolicyRequest(BaseModel):
    cpu_threshold: Optional[int]
    memory_threshold: Optional[int]
    scale_out: Optional[bool]
    scale_in: Optional[bool]
