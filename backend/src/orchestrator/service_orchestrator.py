"""Core orchestration logic coordinating clouds, scaling and monitoring."""
from __future__ import annotations

from typing import Dict, List

from backend.src.cloud_providers.aws_client import AWSClient
from backend.src.cloud_providers.azure_client import AzureClient
from backend.src.cloud_providers.openstack_client import OpenStackClient
from backend.src.orchestrator.monitoring_engine import MonitoringEngine
from backend.src.orchestrator.policy_engine import Policy, PolicyEngine
from backend.src.orchestrator.scaling_engine import ScalingEngine
from backend.src.utils.logger import logger
from backend.src.yang.parser import parse_vnf_model


class ServiceOrchestrator:
    def __init__(self) -> None:
        self.aws = AWSClient()
        self.azure = AzureClient()
        self.openstack = OpenStackClient()
        self.policy_engine = PolicyEngine()
        self.scaling_engine = ScalingEngine(self.policy_engine)
        self.monitoring_engine = MonitoringEngine()
        self.deployed_resources: List[Dict[str, str]] = []

    def _client_for_cloud(self, cloud: str):
        try:
            return {
                "aws": self.aws,
                "azure": self.azure,
                "openstack": self.openstack,
            }[cloud]
        except KeyError as exc:
            raise ValueError(f\"Unsupported cloud provider: {cloud}\") from exc

    def deploy_service_from_yang(self, service_name: str, yang_file: str) -> Dict[str, str]:
        logger.info("Deploying %s from %s", service_name, yang_file)
        spec = parse_vnf_model(yang_file)
        vnf = spec["vnf-spec"]
        cloud = vnf["cloud"].get("default", "aws")
        client = self._client_for_cloud(cloud)
        response = client.create_instance(service_name, vnf)
        resource_id = response.get("resource_id", f"{cloud}-{service_name}")
        self.deployed_resources.append({"resource_id": resource_id, "cloud": cloud})
        return {"status": "deployed", "cloud": cloud, "resource_id": resource_id}

    def scale_service(self, resource_id: str, cloud: str, metrics: Dict[str, float]) -> Dict[str, str]:
        client = self._client_for_cloud(cloud)
        return self.scaling_engine.auto_scale(resource_id, metrics, client)

    def monitor_service(self) -> List[Dict[str, float]]:
        return self.monitoring_engine.poll_metrics(self.deployed_resources, self._client_for_cloud)

    def delete_service(self, resource_id: str, cloud: str) -> Dict[str, str]:
        client = self._client_for_cloud(cloud)
        resp = client.delete_instance(resource_id)
        self.deployed_resources = [r for r in self.deployed_resources if r["resource_id"] != resource_id]
        return resp

    def auto_policy_action(self, metrics: Dict[str, float], policy_payload: Dict[str, int]) -> Dict[str, bool]:
        policy = Policy.from_dict(policy_payload)
        self.policy_engine.policy = policy
        decision = self.policy_engine.evaluate(metrics.get("cpu", 0), metrics.get("memory", 0))
        logger.info("Policy decision %s", decision)
        return decision

    def status(self) -> Dict[str, List[Dict[str, str]]]:
        return {"resources": self.deployed_resources}
