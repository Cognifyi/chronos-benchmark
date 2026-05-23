#!/usr/bin/env python3
"""
批量创建 GitHub Issues - Batch 4 (26-35)
"""

import subprocess

issues = [
    {
        "title": "26. 自愈策略数据模型",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
设计自愈策略数据模型，包括策略类型、执行步骤、参数。

## Acceptance criteria
- [ ] 设计策略数据模型
- [ ] 定义策略类型
- [ ] 定义执行步骤
- [ ] 定义参数结构
- [ ] 创建数据库表

## Blocked by
#24, #25""",
        "blocked_by": "24,25"
    },
    {
        "title": "27. 自愈策略选择器",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现自愈策略选择器，根据故障类型选择合适的自愈策略。

## Acceptance criteria
- [ ] 实现策略选择器
- [ ] 根据故障类型选择策略
- [ ] 支持策略优先级
- [ ] 支持策略回退
- [ ] 编写单元测试

## Blocked by
#26""",
        "blocked_by": "26"
    },
    {
        "title": "28. gRPC 控制命令扩展",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
扩展 Protocol Buffers 定义，添加 ExecuteAction 接口和 ActionRequest/Response。

## Acceptance criteria
- [ ] 扩展 Protocol Buffers 定义
- [ ] 添加 ExecuteAction RPC 方法
- [ ] 定义 ActionRequest 消息
- [ ] 定义 ActionResponse 消息
- [ ] 重新生成 Go 和 Python 代码

## Blocked by
#3""",
        "blocked_by": "3"
    },
    {
        "title": "29. Go ExecuteAction 接口实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现 ExecuteAction gRPC 接口，接收控制命令。

## Acceptance criteria
- [ ] 实现 ExecuteAction RPC 方法
- [ ] 接收控制命令
- [ ] 解析命令参数
- [ ] 返回执行结果
- [ ] 编写单元测试

## Blocked by
#28""",
        "blocked_by": "28"
    },
    {
        "title": "30. Go 服务重启动作实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现服务重启动作，包括进程查找、停止、启动。

## Acceptance criteria
- [ ] 实现进程查找
- [ ] 实现进程停止
- [ ] 实现进程启动
- [ ] 实现服务重启
- [ ] 编写单元测试

## Blocked by
#29""",
        "blocked_by": "29"
    },
    {
        "title": "31. Go 资源清理动作实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现资源清理动作，包括文件清理、缓存清理、进程终止。

## Acceptance criteria
- [ ] 实现文件清理
- [ ] 实现缓存清理
- [ ] 实现进程终止
- [ ] 实现资源清理动作
- [ ] 编写单元测试

## Blocked by
#29""",
        "blocked_by": "29"
    },
    {
        "title": "32. 故障注入调度器框架",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现故障注入调度器框架，支持 cron 风格调度。

## Acceptance criteria
- [ ] 实现调度器框架
- [ ] 支持 cron 风格调度
- [ ] 支持每 5 分钟触发
- [ ] 支持启停控制
- [ ] 编写单元测试

## Blocked by
#30, #31""",
        "blocked_by": "30,31"
    },
    {
        "title": "33. 死锁注入实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现死锁注入，创建死锁场景。

## Acceptance criteria
- [ ] 实现进程死锁注入
- [ ] 实现资源死锁注入
- [ ] 创建死锁场景
- [ ] 支持死锁恢复
- [ ] 编写单元测试

## Blocked by
#32""",
        "blocked_by": "32"
    },
    {
        "title": "34. 内存暴涨注入实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现内存暴涨注入，分配大内存模拟内存泄漏。

## Acceptance criteria
- [ ] 实现内存暴涨注入
- [ ] 分配大内存
- [ ] 模拟内存泄漏
- [ ] 支持内存释放
- [ ] 编写单元测试

## Blocked by
#32""",
        "blocked_by": "32"
    },
    {
        "title": "35. 数据库死锁注入实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现数据库死锁注入，创建锁竞争场景。

## Acceptance criteria
- [ ] 实现数据库死锁注入
- [ ] 创建锁竞争场景
- [ ] 模拟事务超时
- [ ] 支持死锁恢复
- [ ] 编写单元测试

## Blocked by
#32""",
        "blocked_by": "32"
    }
]

for i, issue in enumerate(issues, start=26):
    cmd = f'gh issue create --title "{issue["title"]}" --body \'{issue["body"]}\''
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"Issue {i}: {result.stdout.strip()}")
    if result.returncode != 0:
        print(f"Error creating issue {i}: {result.stderr}")
