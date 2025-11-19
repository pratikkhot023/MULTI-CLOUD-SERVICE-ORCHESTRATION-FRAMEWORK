"""AWS helper leveraging boto3 abstractions."""
from __future__ import annotations

import os
from datetime import datetime, timedelta
from typing import Dict, Optional

import boto3
from botocore.exceptions import ClientError

from backend.src.utils.logger import logger


class AWSClient:
    def __init__(self) -> None:
        self.region = os.getenv("AWS_REGION", "us-east-1")
        self.ec2 = boto3.client("ec2", region_name=self.region)
        self.cloudwatch = boto3.client("cloudwatch", region_name=self.region)

    def create_instance(self, name: str, spec: Dict) -> Dict[str, str]:
        try:
            response = self.ec2.run_instances(
                ImageId=os.getenv("AWS_AMI", "ami-12345678"),
                MinCount=1,
                MaxCount=1,
                InstanceType=self._instance_type(spec),
                TagSpecifications=[{"ResourceType": "instance", "Tags": [{"Key": "Name", "Value": name}]}],
            )
            instance_id = response["Instances"][0]["InstanceId"]
            return {"resource_id": instance_id, "message": "AWS instance created"}
        except ClientError as exc:
            logger.error("AWS create_instance failed: %s", exc)
            return {"error": str(exc)}

    def delete_instance(self, resource_id: str) -> Dict[str, str]:
        try:
            self.ec2.terminate_instances(InstanceIds=[resource_id])
            return {"status": "terminated", "resource_id": resource_id}
        except ClientError as exc:
            logger.error("AWS delete_instance failed: %s", exc)
            return {"error": str(exc)}

    def scale_instance(self, resource_id: str, direction: str, target_size: Optional[Dict[str, int]] = None) -> Dict[str, str]:
        logger.info("Scaling AWS %s %s", resource_id, direction)
        return {"resource_id": resource_id, "action": direction, "details": target_size or {}}

    def fetch_metrics(self, resource_id: str) -> Dict[str, float]:
        try:
            metrics = self.cloudwatch.get_metric_statistics(
                Namespace="AWS/EC2",
                MetricName="CPUUtilization",
                Dimensions=[{"Name": "InstanceId", "Value": resource_id}],
                StartTime=datetime.utcnow() - timedelta(minutes=5),
                EndTime=datetime.utcnow(),
                Period=300,
                Statistics=["Average"],
            )
            datapoints = metrics.get("Datapoints", [])
            cpu = datapoints[0]["Average"] if datapoints else 20.0
            return {"cpu": cpu, "memory": 50.0}
        except ClientError as exc:
            logger.error("AWS fetch_metrics failed: %s", exc)
            return {"cpu": 0.0, "memory": 0.0}

    def _instance_type(self, spec: Dict) -> str:
        resources = spec.get("resources", {})
        cpu = int(resources.get("cpu_cores", {}).get("default", 2))
        memory = int(resources.get("memory_gb", {}).get("default", 4))
        if cpu >= 8:
            return "m6i.2xlarge"
        if memory >= 16:
            return "m6i.xlarge"
        return "t3.medium"
