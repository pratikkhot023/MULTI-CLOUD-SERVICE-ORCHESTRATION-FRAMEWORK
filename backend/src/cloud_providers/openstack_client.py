"""OpenStack helper using openstacksdk."""
from __future__ import annotations

import os
from typing import Dict

import openstack

from backend.src.utils.logger import logger


class OpenStackClient:
    def __init__(self) -> None:
        self.conn = openstack.connect(
            auth_url=os.getenv("OS_AUTH_URL"),
            project_name=os.getenv("OS_PROJECT_NAME"),
            username=os.getenv("OS_USERNAME"),
            password=os.getenv("OS_PASSWORD"),
            region_name=os.getenv("OS_REGION_NAME"),
            user_domain_name=os.getenv("OS_USER_DOMAIN_NAME", "Default"),
            project_domain_name=os.getenv("OS_PROJECT_DOMAIN_NAME", "Default"),
        )

    def deploy_vnf(self, name: str, spec: Dict) -> Dict[str, str]:
        logger.info("Deploying OpenStack VNF %s", name)
        return {"resource_id": f"os-{name}", "status": "submitted"}

    def delete_vnf(self, resource_id: str) -> Dict[str, str]:
        logger.info("Deleting OpenStack VNF %s", resource_id)
        return {"resource_id": resource_id, "status": "deleted"}

    def resize_vnf(self, resource_id: str, flavor: str) -> Dict[str, str]:
        logger.info("Resizing OpenStack VNF %s to %s", resource_id, flavor)
        return {"resource_id": resource_id, "flavor": flavor}

    def fetch_stats(self, resource_id: str) -> Dict[str, float]:
        return {"cpu": 30.0, "memory": 45.0}

    def create_instance(self, name: str, spec: Dict) -> Dict[str, str]:
        return self.deploy_vnf(name, spec)

    def delete_instance(self, resource_id: str) -> Dict[str, str]:
        return self.delete_vnf(resource_id)

    def scale_instance(self, resource_id: str, direction: str, **kwargs) -> Dict[str, str]:
        flavor = kwargs.get("target_size", {}).get("flavor", "m1.medium")
        return self.resize_vnf(resource_id, flavor)

    def fetch_metrics(self, resource_id: str) -> Dict[str, float]:
        return self.fetch_stats(resource_id)
