#!/usr/bin/env python3
"""
批量创建 GitHub Issues - Batch 6 (46-50)
"""

import subprocess

issues = [
    {
        "title": "46. 系统状态监控",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现系统状态监控，包括资源使用、错误率、崩溃检测。

## Acceptance criteria
- [ ] 实现资源使用监控
- [ ] 实现错误率监控
- [ ] 实现崩溃检测
- [ ] 实现告警机制
- [ ] 编写单元测试

## Blocked by
#44""",
        "blocked_by": "45"
    },
    {
        "title": "47. 100轮测试执行",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
执行 100 轮连续运行测试，验证系统稳定性。

## Acceptance criteria
- [ ] 执行 100 轮连续运行测试
- [ ] 验证系统不崩溃
- [ ] 验证零人工介入
- [ ] 验证 30 秒自愈成功率 > 90%
- [ ] 生成测试报告

## Blocked by
#45, #46""",
        "blocked_by": "45,46"
    },
    {
        "title": "48. 多探针注册",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现多探针注册，支持探针动态注册和心跳检测。

## Acceptance criteria
- [ ] 实现探针注册接口
- [ ] 支持动态注册
- [ ] 实现心跳检测
- [ ] 实现探针注销
- [ ] 编写单元测试

## Blocked by
#47""",
        "blocked_by": "47"
    },
    {
        "title": "49. 并发处理优化",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
优化并发处理，支持 >10 个并发探针，>1000 metrics/second。

## Acceptance criteria
- [ ] 优化并发处理逻辑
- [ ] 支持 >10 个并发探针
- [ ] 支持 >1000 metrics/second
- [ ] 性能测试和优化
- [ ] 编写性能测试

## Blocked by
#48""",
        "blocked_by": "48"
    },
    {
        "title": "50. 网络分区恢复",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现网络分区恢复，包括心跳检测、本地缓存、重连。

## Acceptance criteria
- [ ] 实现心跳检测
- [ ] 实现本地缓存
- [ ] 实现重连机制
- [ ] 实现数据同步
- [ ] 编写集成测试

## Blocked by
#49""",
        "blocked_by": "49"
    }
]

for i, issue in enumerate(issues, start=46):
    cmd = f'gh issue create --title "{issue["title"]}" --body \'{issue["body"]}\''
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"Issue {i}: {result.stdout.strip()}")
    if result.returncode != 0:
        print(f"Error creating issue {i}: {result.stderr}")
