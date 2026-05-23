#!/usr/bin/env python3
"""
批量创建 GitHub Issues
"""

import subprocess
import json

issues = [
    {
        "title": "5. Go gRPC 服务端监听和连接管理",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现 gRPC 服务端监听、连接管理、优雅关闭。

## Acceptance criteria
- [ ] 实现 gRPC 服务端监听逻辑
- [ ] 实现连接管理
- [ ] 实现优雅关闭（Graceful Shutdown）
- [ ] 添加信号处理（SIGTERM, SIGINT）

## Blocked by
#5""",
        "blocked_by": "5"
    },
    {
        "title": "6. Go HealthCheck 接口实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现 HealthCheck gRPC 接口，返回服务健康状态。

## Acceptance criteria
- [ ] 实现 HealthCheck RPC 方法
- [ ] 返回服务健康状态
- [ ] 添加健康检查逻辑
- [ ] 编写单元测试

## Blocked by
#5""",
        "blocked_by": "5"
    },
    {
        "title": "7. Go StreamMetrics 接口框架",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现 StreamMetrics gRPC 接口框架，支持流式传输。

## Acceptance criteria
- [ ] 实现 StreamMetrics RPC 方法
- [ ] 支持流式传输
- [ ] 实现服务端流逻辑
- [ ] 编写单元测试

## Blocked by
#5""",
        "blocked_by": "5"
    },
    {
        "title": "8. Python gRPC 客户端项目初始化",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
初始化 Python 项目，配置依赖，创建基础目录结构。

## Acceptance criteria
- [ ] 创建 Python 虚拟环境
- [ ] 创建基础目录结构（app, tests, proto）
- [ ] 添加 gRPC 依赖（grpcio）
- [ ] 添加 FastAPI 依赖
- [ ] 创建 requirements.txt

## Blocked by
#3""",
        "blocked_by": "3"
    },
    {
        "title": "9. Python gRPC 客户端连接管理",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现 gRPC 客户端连接管理、重连机制。

## Acceptance criteria
- [ ] 实现 gRPC 客户端连接
- [ ] 实现连接管理
- [ ] 实现重连机制
- [ ] 添加连接状态监控

## Blocked by
#8""",
        "blocked_by": "8"
    },
    {
        "title": "10. Python HealthCheck 调用实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现 HealthCheck gRPC 调用，验证连接。

## Acceptance criteria
- [ ] 实现 HealthCheck gRPC 调用
- [ ] 验证连接状态
- [ ] 处理连接错误
- [ ] 编写单元测试

## Blocked by
#9""",
        "blocked_by": "9"
    }
]

for i, issue in enumerate(issues, start=6):
    cmd = f'gh issue create --title "{issue["title"]}" --body \'{issue["body"]}\''
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"Issue {i}: {result.stdout.strip()}")
    if result.returncode != 0:
        print(f"Error creating issue {i}: {result.stderr}")
