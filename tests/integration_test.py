import asyncio
import subprocess
import time
import logging
import sys
sys.path.append('/home/user/chronos-benchmark')
from engine.grpc_client import GRPCClient
from chaos_injector import ChaosInjector

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def run_integration_test():
    """运行集成测试"""
    logger.info("Starting integration test")
    
    # 启动 Go gRPC 服务端
    logger.info("Starting Go gRPC server")
    go_process = subprocess.Popen(["go", "run", "cmd/probe/main.go"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(5)  # 等待服务启动
    
    try:
        # 测试 gRPC 连接
        client = GRPCClient()
        response = client.health_check()
        
        if response and response.status == 1:  # HEALTHY
            logger.info("✓ gRPC connection successful")
        else:
            logger.error("✗ gRPC connection failed")
            return False
        
        # 测试故障注入
        injector = ChaosInjector()
        logger.info("Testing fault injection")
        
        # 测试内存暴涨注入
        result = injector.inject_memory_spike()
        if result:
            logger.info("✓ Memory spike injection successful")
        else:
            logger.error("✗ Memory spike injection failed")
        
        # 等待一段时间观察系统行为
        logger.info("Waiting for system observation...")
        await asyncio.sleep(10)
        
        client.close()
        logger.info("✓ Integration test passed")
        return True
        
    except Exception as e:
        logger.error(f"Integration test failed: {e}")
        return False
    
    finally:
        # 停止 Go 服务
        go_process.terminate()
        go_process.wait()
        logger.info("Go gRPC server stopped")


async def run_100_round_test():
    """运行 100 轮连续测试"""
    logger.info("Starting 100-round continuous test")
    
    # 启动 Go gRPC 服务端
    logger.info("Starting Go gRPC server")
    go_process = subprocess.Popen(["go", "run", "cmd/probe/main.go"])
    time.sleep(2)
    
    try:
        client = GRPCClient()
        injector = ChaosInjector()
        
        success_count = 0
        for round_num in range(1, 101):
            logger.info(f"Round {round_num}/100")
            
            # 健康检查
            response = client.health_check()
            if response and response.status == 1:
                logger.info(f"Round {round_num}: System healthy")
                success_count += 1
            else:
                logger.error(f"Round {round_num}: System unhealthy")
            
            # 每 5 轮注入一次故障（加速测试）
            if round_num % 5 == 0:
                injector.inject_memory_spike()
            
            await asyncio.sleep(1)  # 加速测试间隔
        
        client.close()
        
        success_rate = success_count / 100 * 100
        logger.info(f"100-round test completed: {success_count}/100 rounds successful ({success_rate}%)")
        
        if success_rate >= 90:
            logger.info("✓ 100-round test passed")
            return True
        else:
            logger.error("✗ 100-round test failed")
            return False
            
    except Exception as e:
        logger.error(f"100-round test failed: {e}")
        return False
    
    finally:
        go_process.terminate()
        go_process.wait()


async def main():
    """主函数"""
    # 运行集成测试
    integration_passed = await run_integration_test()
    
    if integration_passed:
        # 运行 100 轮测试
        await run_100_round_test()
    else:
        logger.error("Integration test failed, skipping 100-round test")


if __name__ == "__main__":
    asyncio.run(main())
