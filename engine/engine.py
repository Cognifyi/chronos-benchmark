import asyncio
import grpc
import sys
sys.path.append('/home/user/chronos-benchmark')
from proto import metrics_pb2, metrics_pb2_grpc
from engine.grpc_client import GRPCClient
from engine.fault_detector import FaultDetector
from engine.self_healing import SelfHealingEngine
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FaultEngine:
    def __init__(self):
        self.grpc_client = GRPCClient()
        self.fault_detector = FaultDetector()
        self.self_healing = SelfHealingEngine()
        self.running = False
    
    async def start(self):
        """启动引擎"""
        self.running = True
        logger.info("Fault Engine started")
        
        # 启动指标接收任务
        asyncio.create_task(self.receive_metrics())
    
    async def receive_metrics(self):
        """接收指标"""
        while self.running:
            try:
                # 健康检查
                response = self.grpc_client.health_check()
                if response:
                    logger.info(f"Health check: {response.status}")
                await asyncio.sleep(5)
            except Exception as e:
                logger.error(f"Error receiving metrics: {e}")
                await asyncio.sleep(1)
    
    async def process_metric(self, metric: metrics_pb2.Metric):
        """处理指标"""
        # 故障检测
        fault = await self.fault_detector.detect(metric)
        if fault:
            logger.warning(f"Fault detected: {fault.fault_type} - {fault.message}")
            
            # 自愈执行
            result = await self.self_healing.execute(fault)
            if result.success:
                logger.info(f"Self-healing successful: {result.message} ({result.healing_time:.2f}ms)")
            else:
                logger.error(f"Self-healing failed: {result.message}")
    
    async def stop(self):
        """停止引擎"""
        self.running = False
        self.grpc_client.close()
        logger.info("Fault Engine stopped")


async def main():
    engine = FaultEngine()
    await engine.start()
    
    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        await engine.stop()


if __name__ == "__main__":
    asyncio.run(main())
