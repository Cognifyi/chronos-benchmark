import grpc
import sys
sys.path.append('/home/user/chronos-benchmark')
from proto import metrics_pb2, metrics_pb2_grpc
import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class GRPCClient:
    def __init__(self, host="localhost", port=50051):
        self.host = host
        self.port = port
        self.channel = None
        self.stub = None
        self._connect()
    
    def _connect(self):
        """建立 gRPC 连接"""
        self.channel = grpc.insecure_channel(f"{self.host}:{self.port}")
        self.stub = metrics_pb2_grpc.ProbeServiceStub(self.channel)
        logger.info(f"Connected to gRPC server at {self.host}:{self.port}")
    
    def reconnect(self):
        """重连机制"""
        if self.channel:
            self.channel.close()
        self._connect()
    
    def health_check(self, probe_id="probe-1"):
        """健康检查"""
        try:
            request = metrics_pb2.HealthRequest(probe_id=probe_id)
            response = self.stub.HealthCheck(request)
            return response
        except grpc.RpcError as e:
            logger.error(f"Health check failed: {e}")
            return None
    
    def close(self):
        """关闭连接"""
        if self.channel:
            self.channel.close()
            logger.info("gRPC connection closed")
