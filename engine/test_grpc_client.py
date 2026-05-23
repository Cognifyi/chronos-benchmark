import unittest
from engine.grpc_client import GRPCClient
import time


class TestGRPCClient(unittest.TestCase):
    def setUp(self):
        self.client = GRPCClient()
    
    def tearDown(self):
        self.client.close()
    
    def test_health_check(self):
        """测试健康检查调用"""
        response = self.client.health_check()
        self.assertIsNotNone(response)
        self.assertEqual(response.status, 1)  # HEALTHY
    
    def test_connection_error_handling(self):
        """测试连接错误处理"""
        # 连接到不存在的服务器
        client = GRPCClient(host="invalid-host", port=9999)
        response = client.health_check()
        self.assertIsNone(response)
        client.close()


if __name__ == "__main__":
    unittest.main()
