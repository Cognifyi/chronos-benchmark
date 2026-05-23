# DECISION-001: Office Hours - Product Strategy

## Source Phase: 1.1 Office Hours
## Related PRD: docs/prds/001-chaosmesh-sentinel.md
## Date: 2026-05-23

---

## Decision Summary

ChaosMesh-Sentinel 定位为**生产可用工具**，采用**完整实现**策略，严格执行性能指标，使用 Go 实现探针。

---

## Key Decisions

### 1. Product Positioning: Production-Ready Tool
- **Rationale:** 作为基准测试项目，但目标是交付实际可用的混沌工程监控工具
- **Implication:** 需要考虑可维护性、可扩展性、监控、日志、部署等生产要素
- **Trade-off:** 增加开发复杂度，但提升实际价值

### 2. Implementation Strategy: Complete Implementation
- **Rationale:** 用户明确要求完整实现，不做 MVP 缩减
- **Implication:** 需要一次性实现所有功能模块
- **Trade-off:** 开发周期长，风险高，但交付物完整

### 3. Performance Metrics: Strict Enforcement
- **Rationale:** 30秒自愈和100轮连续运行是核心指标
- **Implication:** 需要精确的性能监控和自动化测试
- **Trade-off:** 可能需要多次迭代优化才能达标

### 4. Probe Language: Go
- **Rationale:** Go 提供更好的并发模型和成熟的生态系统
- **Implication:** 探针使用 Go 实现，引擎使用 Python FastAPI
- **Trade-off:** 放弃 Rust 的内存安全优势，但降低开发复杂度

---

## Requirements Clarification

### Core Components
1. **Go Probe:** 高并发探针，采集系统指标
2. **Python FastAPI Engine:** 核心引擎，处理故障检测和自愈逻辑
3. **Custom Binary Protocol:** 高效通信协议（或 gRPC）
4. **Chaos Injection Script:** 自动化故障注入（死锁、内存暴涨、数据库死锁、网络延迟）
5. **Self-Healing Mechanism:** 30秒内感知并自动完成隔离和自愈
6. **Frontend Dashboard:** 实时绘制自愈过程拓扑图

### Performance Requirements
- **Detection Time:** < 10秒
- **Healing Time:** < 30秒
- **Continuous Operation:** 100+ rounds without crash
- **Real-time Visualization:** No delay in topology updates

### Non-Functional Requirements
- **Zero Human Intervention:** Autonomous error resolution
- **High Concurrency:** Support multiple probes simultaneously
- **Fault Tolerance:** System must not crash under chaos conditions
- **Observability:** Comprehensive logging and monitoring

---

## Technical Stack

### Probe Layer (Go)
- **Language:** Go 1.21+
- **Concurrency:** Goroutines + Channels
- **Communication:** gRPC with custom binary protocol
- **Metrics:** Prometheus client library
- **Monitoring:** System metrics (CPU, memory, network, disk)

### Engine Layer (Python FastAPI)
- **Framework:** FastAPI 0.104+
- **Async:** asyncio + uvicorn
- **Database:** PostgreSQL (for state persistence)
- **Caching:** Redis (for real-time data)
- **Message Queue:** RabbitMQ (for event streaming)

### Communication Layer
- **Protocol:** gRPC with Protocol Buffers
- **Compression:** Snappy compression
- **Serialization:** Protocol Buffers
- **Fallback:** Custom binary protocol if gRPC insufficient

### Frontend Layer
- **Framework:** React + TypeScript
- **Visualization:** D3.js / Cytoscape.js for topology
- **Real-time:** WebSocket / Server-Sent Events
- **State Management:** Redux Toolkit

### Chaos Injection Layer
- **Fault Types:** Deadlock, memory spike, database deadlock, network delay
- **Scheduler:** Cron-based (every 5 minutes)
- **Targeting:** Random selection of system components
- **Safety:** Rollback mechanisms and limits

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend Dashboard                       │
│                  (React + D3.js + WebSocket)                 │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           │ WebSocket/SSE
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                  Python FastAPI Engine                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Fault Detect │  │ Self-Healing │  │ Topology Mgr │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Event Stream │  │ State Store  │  │ API Gateway  │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           │ gRPC / Custom Protocol
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    Go Probes (Distributed)                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ System Probe │  │ Network Probe│  │ App Probe    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                           │
                           │ Chaos Injection
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                  Chaos Injection Script                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Deadlock Inj │  │ Memory Spike │  │ Net Delay    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
```

---

## Risk Assessment

### High Risks
1. **30-Second Healing Time:** May be difficult to achieve for complex failures
2. **100-Round Continuous Operation:** Memory leaks or resource accumulation may cause failures
3. **Zero Human Intervention:** Complex errors may require manual intervention
4. **Cross-Language Communication:** Protocol design and debugging complexity

### Mitigation Strategies
1. **Performance Optimization:** Profile and optimize critical paths
2. **Resource Management:** Implement strict resource limits and cleanup
3. **Fallback Mechanisms:** Automatic rollback and safe mode
4. **Comprehensive Testing:** Extensive integration and chaos testing

---

## Success Criteria

1. **Functional:** All 4 chaos types can be injected and healed
2. **Performance:** < 30s healing time, 100+ rounds continuous operation
3. **Reliability:** Zero human intervention during 100-round test
4. **Observability:** Real-time topology visualization with no delay
5. **Production-Ready:** Complete logging, monitoring, deployment docs

---

## Next Steps

1. **CEO Review:** Validate strategic direction and scope
2. **Eng Review:** Lock down architecture and data flow
3. **Design Review:** Design frontend topology visualization
4. **PRD Finalization:** Create detailed PRD with implementation specs
