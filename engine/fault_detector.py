from typing import Optional, Dict, Any
import sys
sys.path.append('/home/user/chronos-benchmark')
from proto import metrics_pb2
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Fault:
    def __init__(self, fault_type: str, severity: str, message: str, timestamp: int):
        self.fault_type = fault_type
        self.severity = severity
        self.message = message
        self.timestamp = timestamp


class FaultDetector:
    def __init__(self):
        self.rules = {
            "high_cpu": {"threshold": 90.0, "severity": "high"},
            "high_memory": {"threshold": 85.0, "severity": "high"},
            "network_latency": {"threshold": 1000.0, "severity": "medium"},
            "disk_full": {"threshold": 90.0, "severity": "high"},
        }
    
    async def detect(self, metric: metrics_pb2.Metric) -> Optional[Fault]:
        """检测故障"""
        if metric.type == metrics_pb2.MetricType.CPU:
            cpu_total = metric.values.get("total_percent", 0)
            if cpu_total > self.rules["high_cpu"]["threshold"]:
                return Fault(
                    fault_type="high_cpu",
                    severity=self.rules["high_cpu"]["severity"],
                    message=f"High CPU usage: {cpu_total}%",
                    timestamp=metric.timestamp,
                )
        
        elif metric.type == metrics_pb2.MetricType.MEMORY:
            memory_usage = metric.values.get("usage_percent", 0)
            if memory_usage > self.rules["high_memory"]["threshold"]:
                return Fault(
                    fault_type="high_memory",
                    severity=self.rules["high_memory"]["severity"],
                    message=f"High memory usage: {memory_usage}%",
                    timestamp=metric.timestamp,
                )
        
        return None
