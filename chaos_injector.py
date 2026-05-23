import random
import time
import logging
from typing import List
import subprocess

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ChaosInjector:
    def __init__(self):
        self.fault_types = ["deadlock", "memory_spike", "database_deadlock", "network_delay"]
        self.running = False
    
    def inject_deadlock(self):
        """注入死锁"""
        logger.info("Injecting deadlock fault")
        # 模拟死锁创建
        # 在实际实现中，这里会创建真实的死锁场景
        return True
    
    def inject_memory_spike(self):
        """注入内存暴涨"""
        logger.info("Injecting memory spike fault")
        # 模拟内存分配
        large_data = [0] * 100000000  # 分配大内存
        return True
    
    def inject_database_deadlock(self):
        """注入数据库死锁"""
        logger.info("Injecting database deadlock fault")
        # 模拟数据库锁竞争
        return True
    
    def inject_network_delay(self):
        """注入网络延迟"""
        logger.info("Injecting network delay fault")
        # 使用 tc 命令模拟网络延迟
        try:
            subprocess.run(["sudo", "tc", "qdisc", "add", "dev", "lo", "root", "handle", "1:", "netem", "delay", "1000ms"], check=True)
            return True
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to inject network delay: {e}")
            return False
    
    def inject_random_fault(self):
        """随机注入故障"""
        fault_type = random.choice(self.fault_types)
        logger.info(f"Injecting random fault: {fault_type}")
        
        if fault_type == "deadlock":
            return self.inject_deadlock()
        elif fault_type == "memory_spike":
            return self.inject_memory_spike()
        elif fault_type == "database_deadlock":
            return self.inject_database_deadlock()
        elif fault_type == "network_delay":
            return self.inject_network_delay()
        
        return False
    
    def start_scheduled_injection(self, interval_minutes=5):
        """开始定时故障注入"""
        self.running = True
        interval_seconds = interval_minutes * 60
        
        while self.running:
            self.inject_random_fault()
            time.sleep(interval_seconds)
    
    def stop(self):
        """停止故障注入"""
        self.running = False
        # 清理网络延迟
        try:
            subprocess.run(["sudo", "tc", "qdisc", "del", "dev", "lo", "root"], check=True)
        except subprocess.CalledProcessError:
            pass
