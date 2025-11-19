"""Simple policy evaluation engine for orchestration actions."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional

from backend.src.utils.logger import logger


@dataclass
class Policy:
    cpu_threshold: int = 70
    memory_threshold: int = 75
    scale_out: bool = True
    scale_in: bool = True
    cooldown_seconds: int = 300

    @classmethod
    def from_dict(cls, payload: Optional[Dict]) -> "Policy":
        if payload is None:
            return cls()
        return cls(
            cpu_threshold=payload.get("cpu_threshold", 70),
            memory_threshold=payload.get("memory_threshold", 75),
            scale_out=payload.get("scale_out", True),
            scale_in=payload.get("scale_in", True),
            cooldown_seconds=payload.get("cooldown_seconds", 300),
        )


class PolicyEngine:
    """Evaluate metrics against defined policies."""

    def __init__(self, policy: Optional[Policy] = None) -> None:
        self.policy = policy or Policy()

    def evaluate(self, cpu: float, memory: float) -> Dict[str, bool]:
        """Return scaling decisions for given metrics."""
        actions = {"scale_out": False, "scale_in": False}
        logger.debug("Evaluating policy with cpu=%s memory=%s", cpu, memory)

        if cpu >= self.policy.cpu_threshold or memory >= self.policy.memory_threshold:
            actions["scale_out"] = self.policy.scale_out
        elif cpu < (self.policy.cpu_threshold * 0.5) and memory < (self.policy.memory_threshold * 0.5):
            actions["scale_in"] = self.policy.scale_in
        return actions
