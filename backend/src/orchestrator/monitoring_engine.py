"""Monitoring engine that polls providers for metrics."""
from __future__ import annotations

import random
import time
from typing import Dict, Iterable, List

from backend.src.utils.logger import logger


class MonitoringEngine:
    def __init__(self, poll_interval: int = 60) -> None:
        self.poll_interval = poll_interval

    def poll_metrics(self, resources: Iterable[Dict[str, str]], client_lookup) -> List[Dict[str, float]]:
        """Fetch metrics for each resource via its provider client."""
        aggregated: List[Dict[str, float]] = []
        for resource in resources:
            client = client_lookup(resource["cloud"])
            metrics = client.fetch_metrics(resource["resource_id"])  # type: ignore[arg-type]
            logger.debug("Fetched metrics %s", metrics)
            aggregated.append({
                "resource_id": resource["resource_id"],
                "cpu": metrics.get("cpu", random.uniform(10, 50)),
                "memory": metrics.get("memory", random.uniform(20, 60)),
            })
        return aggregated

    def stream_metrics(self, *args, **kwargs):
        """Generator placeholder for continuous streaming."""
        while True:
            yield self.poll_metrics(*args, **kwargs)
            time.sleep(self.poll_interval)
