"""Azure helpers using SDKs."""
from __future__ import annotations

import os
from typing import Dict

from azure.identity import DefaultAzureCredential
from azure.mgmt.compute import ComputeManagementClient

from backend.src.utils.logger import logger


class AzureClient:
    def __init__(self) -> None:
        credential = DefaultAzureCredential(exclude_environment_credentials=False)
        subscription_id = os.getenv("AZURE_SUBSCRIPTION_ID", "00000000-0000-0000-0000-000000000000")
        self.compute_client = ComputeManagementClient(credential, subscription_id)
        self.resource_group = os.getenv("AZURE_RESOURCE_GROUP", "orchestrator-rg")

    def deploy_vm(self, name: str, spec: Dict) -> Dict[str, str]:
        logger.info("Deploying Azure VM %s", name)
        # Placeholder for actual SDK call
        return {"resource_id": f"azure-{name}", "status": "submitted"}

    def delete_vm(self, resource_id: str) -> Dict[str, str]:
        logger.info("Deleting Azure VM %s", resource_id)
        return {"resource_id": resource_id, "status": "deleted"}

    def scale_vm(self, resource_id: str, direction: str) -> Dict[str, str]:
        logger.info("Scaling Azure VM %s %s", resource_id, direction)
        return {"resource_id": resource_id, "action": direction}

    def get_monitoring_data(self, resource_id: str) -> Dict[str, float]:
        return {"cpu": 35.0, "memory": 55.0}

    # Compatibility shim for orchestrator expecting AWS-like interface
    def create_instance(self, name: str, spec: Dict) -> Dict[str, str]:
        return self.deploy_vm(name, spec)

    def delete_instance(self, resource_id: str) -> Dict[str, str]:
        return self.delete_vm(resource_id)

    def scale_instance(self, resource_id: str, direction: str, **kwargs) -> Dict[str, str]:
        return self.scale_vm(resource_id, direction)

    def fetch_metrics(self, resource_id: str) -> Dict[str, float]:
        return self.get_monitoring_data(resource_id)
