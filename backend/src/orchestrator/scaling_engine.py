"""Horizontal and vertical scaling utilities."""
from __future__ import annotations

from typing import Dict

from backend.src.orchestrator.policy_engine import PolicyEngine
from backend.src.utils.logger import logger


class ScalingEngine:
    def __init__(self, policy_engine: PolicyEngine) -> None:
        self.policy_engine = policy_engine

    def auto_scale(self, resource_id: str, metrics: Dict[str, float], client) -> Dict[str, str]:
        """Determine scaling action and call provider client."""
        cpu = metrics.get("cpu", 0.0)
        memory = metrics.get("memory", 0.0)
        decision = self.policy_engine.evaluate(cpu, memory)
        logger.info("Scaling decision for %s: %s", resource_id, decision)

        response: Dict[str, str] = {"action": "none", "details": "No scaling required"}
        if decision["scale_out"]:
            resp = client.scale_instance(resource_id, direction="out")
            response = {"action": "scale_out", "details": resp}
        elif decision["scale_in"]:
            resp = client.scale_instance(resource_id, direction="in")
            response = {"action": "scale_in", "details": resp}
        return response

    def vertical_scale(self, resource_id: str, target_size: Dict[str, int], client) -> Dict[str, str]:
        logger.info("Vertical scaling %s to %s", resource_id, target_size)
        return client.scale_instance(resource_id, direction="vertical", target_size=target_size)
