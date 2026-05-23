#!/usr/bin/env python3
"""
批量创建 GitHub Issues - Batch 3 (18-25)
"""

import subprocess

issues = [
    {
        "title": "18. PostgreSQL 时序表设计",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
设计和创建 PostgreSQL 时序数据表，包括指标表和索引。

## Acceptance criteria
- [ ] 设计指标表结构
- [ ] 创建时序数据表
- [ ] 创建索引（timestamp, probe_id, type）
- [ ] 编写迁移脚本
- [ ] 测试表性能

## Blocked by
#10""",
        "blocked_by": "10"
    },
    {
        "title": "19. Python StreamMetrics 接口实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现 StreamMetrics gRPC 接口，接收流式指标。

## Acceptance criteria
- [ ] 实现 StreamMetrics gRPC 接口
- [ ] 接收流式指标
- [ ] 处理流式数据
- [ ] 错误处理
- [ ] 编写单元测试

## Blocked by
#10""",
        "blocked_by": "10"
    },
    {
        "title": "20. Python 指标存储逻辑",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现指标存储逻辑，将接收到的指标写入 PostgreSQL。

## Acceptance criteria
- [ ] 实现指标存储逻辑
- [ ] 写入 PostgreSQL
- [ ] 批量插入优化
- [ ] 错误处理和重试
- [ ] 编写单元测试

## Blocked by
#18, #19""",
        "blocked_by": "18,19"
    },
    {
        "title": "21. 故障检测规则数据模型",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
设计故障检测规则数据模型，包括规则配置、阈值、条件。

## Acceptance criteria
- [ ] 设计规则数据模型
- [ ] 定义规则配置结构
- [ ] 定义阈值类型
- [ ] 定义条件逻辑
- [ ] 创建数据库表

## Blocked by
#20""",
        "blocked_by": "20"
    },
    {
        "title": "22. 故障检测规则加载器",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现规则加载器，从数据库或配置文件加载检测规则。

## Acceptance criteria
- [ ] 实现规则加载器
- [ ] 从数据库加载规则
- [ ] 从配置文件加载规则
- [ ] 规则验证
- [ ] 编写单元测试

## Blocked by
#21""",
        "blocked_by": "21"
    },
    {
        "title": "23. 故障检测规则匹配引擎",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现规则匹配引擎，根据指标数据匹配检测规则。

## Acceptance criteria
- [ ] 实现规则匹配引擎
- [ ] 根据指标数据匹配规则
- [ ] 支持多种条件类型
- [ ] 性能优化
- [ ] 编写单元测试

## Blocked by
#22""",
        "blocked_by": "22"
    },
    {
        "title": "24. CPU/内存故障检测规则配置",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
配置 CPU 和内存故障检测规则，包括高 CPU、内存泄漏阈值。

## Acceptance criteria
- [ ] 配置高 CPU 检测规则
- [ ] 配置内存泄漏检测规则
- [ ] 设置合理的阈值
- [ ] 测试规则有效性
- [ ] 编写集成测试

## Blocked by
#23""",
        "blocked_by": "23"
    },
    {
        "title": "25. 网络/磁盘故障检测规则配置",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
配置网络和磁盘故障检测规则，包括网络延迟、磁盘空间阈值。

## Acceptance criteria
- [ ] 配置网络延迟检测规则
- [ ] 配置磁盘空间检测规则
- [ ] 设置合理的阈值
- [ ] 测试规则有效性
- [ ] 编写集成测试

## Blocked by
#23""",
        "blocked_by": "23"
    }
]

for i, issue in enumerate(issues, start=18):
    cmd = f'gh issue create --title "{issue["title"]}" --body \'{issue["body"]}\''
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"Issue {i}: {result.stdout.strip()}")
    if result.returncode != 0:
        print(f"Error creating issue {i}: {result.stderr}")
