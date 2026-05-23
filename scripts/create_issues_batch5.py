#!/usr/bin/env python3
"""
批量创建 GitHub Issues - Batch 5 (36-45)
"""

import subprocess

issues = [
    {
        "title": "36. 网络延迟注入实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现网络延迟注入，使用 tc 命令模拟网络延迟。

## Acceptance criteria
- [ ] 实现网络延迟注入
- [ ] 使用 tc 命令模拟延迟
- [ ] 支持延迟配置
- [ ] 支持延迟恢复
- [ ] 编写单元测试

## Blocked by
#32""",
        "blocked_by": "32"
    },
    {
        "title": "37. 故障注入与检测集成",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
集成故障注入和故障检测，验证注入的故障能被检测到。

## Acceptance criteria
- [ ] 集成故障注入和检测
- [ ] 验证死锁注入能被检测
- [ ] 验证内存暴涨能被检测
- [ ] 验证数据库死锁能被检测
- [ ] 验证网络延迟能被检测
- [ ] 编写集成测试

## Blocked by
#33, #34, #35, #36""",
        "blocked_by": "33,34,35,36"
    },
    {
        "title": "38. 检测与自愈集成",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
集成故障检测和自愈执行，验证检测到的故障能触发自愈。

## Acceptance criteria
- [ ] 集成故障检测和自愈
- [ ] 验证故障检测触发自愈
- [ ] 验证自愈策略选择正确
- [ ] 验证自愈动作执行成功
- [ ] 编写集成测试

## Blocked by
#27, #30, #31""",
        "blocked_by": "27,30,31"
    },
    {
        "title": "39. 端到端流程编排和验证",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
编排端到端流程，验证故障注入 → 检测 → 自愈 → 恢复的完整流程。

## Acceptance criteria
- [ ] 编排端到端流程
- [ ] 验证故障注入 → 检测
- [ ] 验证检测 → 自愈
- [ ] 验证自愈 → 恢复
- [ ] 测量端到端延迟
- [ ] 编写端到端测试

## Blocked by
#37, #38""",
        "blocked_by": "37,38"
    },
    {
        "title": "40. 依赖关系发现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现依赖关系发现，自动识别系统组件和依赖。

## Acceptance criteria
- [ ] 实现依赖关系发现
- [ ] 自动识别系统组件
- [ ] 自动识别依赖关系
- [ ] 构建依赖图
- [ ] 编写单元测试

## Blocked by
#39""",
        "blocked_by": "39"
    },
    {
        "title": "41. 拓扑图数据结构",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
设计拓扑图数据结构，包括节点、边、属性。

## Acceptance criteria
- [ ] 设计拓扑图数据结构
- [ ] 定义节点结构
- [ ] 定义边结构
- [ ] 定义属性结构
- [ ] 实现序列化/反序列化

## Blocked by
#40""",
        "blocked_by": "40"
    },
    {
        "title": "42. WebSocket 实时推送",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现 WebSocket 实时推送，Engine 推送拓扑更新到前端。

## Acceptance criteria
- [ ] 实现 WebSocket 服务端
- [ ] 推送拓扑更新
- [ ] 支持多客户端连接
- [ ] 处理连接断开
- [ ] 编写单元测试

## Blocked by
#41""",
        "blocked_by": "41"
    },
    {
        "title": "43. 前端拓扑图渲染",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现前端拓扑图渲染，使用 React + Cytoscape.js。

## Acceptance criteria
- [ ] 初始化 React 项目
- [ ] 集成 Cytoscape.js
- [ ] 实现拓扑图渲染
- [ ] 实现实时更新
- [ ] 编写前端测试

## Blocked by
#42""",
        "blocked_by": "42"
    },
    {
        "title": "44. 测试框架实现",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现连续运行测试框架，支持多轮测试执行。

## Acceptance criteria
- [ ] 实现测试框架
- [ ] 支持多轮测试执行
- [ ] 支持测试状态监控
- [ ] 支持测试结果记录
- [ ] 编写测试框架测试

## Blocked by
#43""",
        "blocked_by": "43"
    },
    {
        "title": "45. 随机故障注入策略",
        "body": """## Parent
PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## What to build
实现随机故障注入策略，每轮随机选择故障类型。

## Acceptance criteria
- [ ] 实现随机故障注入策略
- [ ] 随机选择故障类型
- [ ] 随机选择故障目标
- [ ] 支持权重配置
- [ ] 编写单元测试

## Blocked by
#44""",
        "blocked_by": "44"
    }
]

for i, issue in enumerate(issues, start=36):
    cmd = f'gh issue create --title "{issue["title"]}" --body \'{issue["body"]}\''
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"Issue {i}: {result.stdout.strip()}")
    if result.returncode != 0:
        print(f"Error creating issue {i}: {result.stderr}")
