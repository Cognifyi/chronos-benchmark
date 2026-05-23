#!/usr/bin/env python3
"""
批量创建 GitHub Issues - Batch 2
"""

import subprocess

issues = [
    {
        "title": "12. Go CPU 指标采集",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现 CPU 使用率采集，包括用户态、内核态、空闲时间。

## Acceptance criteria
- [ ] 实现 CPU 使用率采集
- [ ] 采集用户态、内核态、空闲时间
- [ ] 支持多核 CPU
- [ ] 编写单元测试

## Blocked by
#7""",
        "blocked_by": "7"
    },
    {
        "title": "13. Go 内存指标采集",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现内存使用率采集，包括总内存、已用内存、缓存、缓冲。

## Acceptance criteria
- [ ] 实现内存使用率采集
- [ ] 采集总内存、已用内存、缓存、缓冲
- [ ] 计算内存使用率
- [ ] 编写单元测试

## Blocked by
#7""",
        "blocked_by": "7"
    },
    {
        "title": "14. Go 网络指标采集",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现网络指标采集，包括接收/发送字节数、包数、错误数。

## Acceptance criteria
- [ ] 实现网络指标采集
- [ ] 采集接收/发送字节数
- [ ] 采集接收/发送包数
- [ ] 采集错误数
- [ ] 编写单元测试

## Blocked by
#7""",
        "blocked_by": "7"
    },
    {
        "title": "15. Go 磁盘指标采集",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现磁盘指标采集，包括磁盘使用率、I/O 读写速率。

## Acceptance criteria
- [ ] 实现磁盘指标采集
- [ ] 采集磁盘使用率
- [ ] 采集 I/O 读写速率
- [ ] 支持多磁盘
- [ ] 编写单元测试

## Blocked by
#7""",
        "blocked_by": "7"
    },
    {
        "title": "16. Go 指标流式发送实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现指标流式发送逻辑，通过 gRPC StreamMetrics 接口发送。

## Acceptance criteria
- [ ] 实现指标流式发送逻辑
- [ ] 通过 gRPC StreamMetrics 接口发送
- [ ] 支持批量发送
- [ ] 处理发送错误
- [ ] 编写单元测试

## Blocked by
#12, #13, #14, #15""",
        "blocked_by": "12,13,14,15"
    },
    {
        "title": "17. Go 指标采集调度器",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现指标采集调度器，支持定时采集和流式发送。

## Acceptance criteria
- [ ] 实现指标采集调度器
- [ ] 支持定时采集（1秒间隔）
- [ ] 集成流式发送
- [ ] 支持启停控制
- [ ] 编写单元测试

## Blocked by
#16""",
        "blocked_by": "16"
    }
]

for i, issue in enumerate(issues, start=12):
    cmd = f'gh issue create --title "{issue["title"]}" --body \'{issue["body"]}\''
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"Issue {i}: {result.stdout.strip()}")
    if result.returncode != 0:
        print(f"Error creating issue {i}: {result.stderr}")
