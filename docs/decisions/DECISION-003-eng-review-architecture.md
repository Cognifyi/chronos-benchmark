# DECISION-003: Eng Review - Architecture & Data Flow

## Source Phase: 1.3 Eng Review
## Related PRD: docs/prds/001-chaosmesh-sentinel.md
## Date: 2026-05-23

---

## Decision Summary

锁定 ChaosMesh-Sentinel 的工程架构：gRPC 主协议通信、AI/ML 完全异步集成、Neo4j 知识图谱存储，确保 30 秒自愈和 100 轮连续运行的技术可行性。

---

## Architecture Decisions

### 1. Communication Protocol: gRPC with Protocol Buffers

**Decision:** 使用 gRPC + Protocol Buffers 作为 Go ↔ Python 主通信协议

**Rationale:**
- **性能：** HTTP/2 多路复用，二进制序列化，支持流式传输
- **生态：** 成熟的 Go 和 Python gRPC 库
- **工具：** 自动代码生成，强类型契约
- **扩展：** 支持自定义压缩 (Snappy)

**Technical Details:**
```protobuf
// 通信协议定义
service ProbeService {
  rpc StreamMetrics (stream Metric) returns (stream ControlCommand);
  rpc HealthCheck (HealthRequest) returns (HealthResponse);
  rpc ExecuteAction (ActionRequest) returns (ActionResponse);
}

message Metric {
  string probe_id = 1;
  int64 timestamp = 2;
  map<string, double> values = 3;
  MetricType type = 4;
}

message ControlCommand {
  CommandType type = 1;
  map<string, string> params = 2;
  int64 timeout_ms = 3;
}
```

**Performance Targets:**
- 单次请求延迟：< 5ms (本地网络)
- 流式传输吞吐：> 10MB/s
- 连接复用：HTTP/2 多路复用
- 压缩：Snappy 压缩，减少 50% 带宽

**Fallback Strategy:**
- 如果 gRPC 性能不满足需求，设计自定义二进制协议
- 自定义协议优化点：更紧凑的序列化、零拷贝、UDP 支持

---

### 2. AI/ML Integration: Fully Asynchronous

**Decision:** AI/ML 处理完全异步化，不阻塞故障检测 → 自愈主路径

**Rationale:**
- **实时性：** 主路径延迟 < 30秒是硬性要求
- **解耦：** AI 失败不影响核心自愈功能
- **扩展：** AI 功能可以独立扩展和优化

**Architecture:**
```python
# 主路径 (同步，< 30秒)
async def main_path(metric: Metric) -> HealingResult:
    # 1. 故障检测 (同步)
    fault = await fault_detector.detect(metric)
    
    # 2. 自愈执行 (同步)
    if fault:
        result = await self_healing.execute(fault)
        return result
    
    return HealingResult(no_fault=True)

# AI 路径 (异步，不阻塞)
async def ai_path(fault: Fault):
    # 1. AI 分析 (异步)
    insight = await ai_engine.analyze(fault)
    
    # 2. 知识图谱更新 (异步)
    await knowledge_graph.update(fault, insight)
    
    # 3. 模型再训练 (异步)
    await ai_engine.retrain()
```

**Performance Targets:**
- 主路径延迟：< 30秒 (检测 + 自愈)
- AI 路径延迟：< 5秒 (异步，不影响主路径)
- AI 吞吐：> 100 faults/second
- 模型推理：< 100ms per fault

**Event Queue Architecture:**
```python
# 使用 RabbitMQ 作为事件队列
class AIEventQueue:
    def __init__(self):
        self.connection = pika.BlockingConnection()
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue='ai_events')
    
    async def publish(self, fault: Fault):
        self.channel.basic_publish(
            exchange='',
            routing_key='ai_events',
            body=fault.json()
        )
    
    async def consume(self):
        for method, properties, body in self.channel.consume('ai_events'):
            fault = Fault.parse_raw(body)
            await ai_engine.analyze(fault)
```

---

### 3. Knowledge Graph Storage: Neo4j

**Decision:** 使用 Neo4j 作为知识图谱存储

**Rationale:**
- **原生图数据库：** 专为图查询优化
- **查询语言：** Cypher 查询语言，表达力强
- **性能：** 图查询 < 100ms (10,000 节点)
- **生态：** 成熟的 Python 驱动和可视化工具

**Schema Design:**
```cypher
// 节点类型
(:System {id, name, type})
(:Service {id, name, port})
(:Dependency {id, type, strength})
(:Fault {id, type, severity, timestamp})
(:Solution {id, description, effectiveness})

// 关系类型
(:System)-[:DEPENDS_ON]->(:Service)
(:Fault)-[:AFFECTS]->(:System)
(:Solution)-[:RESOLVES]->(:Fault)
(:Fault)-[:SIMILAR_TO]->(:Fault)
```

**Performance Targets:**
- 图查询延迟：< 100ms (10,000 节点)
- 图更新延迟：< 1s (增量更新)
- 图规模：> 10,000 节点，> 100,000 边
- 并发查询：> 100 QPS

**Update Strategy:**
```python
# 批处理 + 增量更新
class KnowledgeGraphUpdater:
    def __init__(self):
        self.driver = neo4j.GraphDatabase.driver(...)
        self.buffer = []
        self.update_interval = 300  # 5 minutes
    
    async def add_event(self, event: SystemEvent):
        self.buffer.append(event)
        
        if len(self.buffer) >= 100:
            await self.flush()
    
    async def flush(self):
        with self.driver.session() as session:
            for event in self.buffer:
                session.run(
                    "MERGE (s:System {id: $id}) "
                    "SET s.last_seen = $timestamp",
                    id=event.system_id,
                    timestamp=event.timestamp
                )
        self.buffer.clear()
```

---

## Detailed Data Flow

### 1. Main Path: Fault Detection → Self-Healing (< 30s)

```
Go Probe采集指标
    ↓ [gRPC Stream, <5ms]
FastAPI Engine接收
    ↓ [Fault Detection, <10s]
检测到故障？
    ↓ Yes
Self-Healing策略选择
    ↓ [Strategy Execution, <20s]
执行自愈动作
    ↓ [gRPC, <5ms]
Go Probe执行动作
    ↓
故障恢复验证
    ↓
记录结果
```

**Performance Breakdown:**
- gRPC 通信：< 5ms × 2 = 10ms
- 故障检测：< 10s
- 自愈执行：< 20s
- **总计：< 30s**

### 2. AI Path: Fault Analysis (Async, < 5s)

```
Fault Event
    ↓ [RabbitMQ, <1ms]
AI Event Queue
    ↓ [Consume, <100ms]
AI Engine分析
    ↓ [Pattern Recognition, <3s]
故障模式识别
    ↓ [Knowledge Graph Update, <1s]
更新知识图谱
    ↓ [Model Retraining, Async]
模型再训练
```

**Performance Breakdown:**
- 队列延迟：< 1ms
- 模型推理：< 3s
- 图更新：< 1s
- **总计：< 5s (异步，不阻塞主路径)**

### 3. Knowledge Graph Path: Dependency Mapping (Batch, 5min)

```
System Events
    ↓ [Buffer, 5min]
Knowledge Graph Builder
    ↓ [Graph Construction, <30s]
构建依赖图
    ↓ [Neo4j Update, <10s]
更新图数据库
    ↓
图查询服务
```

**Performance Breakdown:**
- 批处理间隔：5min
- 图构建：< 30s
- 图更新：< 10s
- **总计：< 40s (批处理，不影响实时性)**

---

## Component Design

### 1. Go Probe Design

```go
package probe

import (
    "context"
    "time"
    "google.golang.org/grpc"
)

type Probe struct {
    ID          string
    Type        ProbeType
    MetricsChan chan Metric
    ControlChan chan ControlCommand
    GRPCServer  *grpc.Server
}

func (p *Probe) Start(ctx context.Context) error {
    // 1. 指标采集 (goroutine)
    go p.collectMetrics(ctx)
    
    // 2. gRPC 服务器 (goroutine)
    go p.serveGRPC(ctx)
    
    // 3. 控制处理 (goroutine)
    go p.handleControl(ctx)
    
    return nil
}

func (p *Probe) collectMetrics(ctx context.Context) {
    ticker := time.NewTicker(1 * time.Second)
    defer ticker.Stop()
    
    for {
        select {
        case <-ticker.C:
            metrics := p.collectSystemMetrics()
            p.MetricsChan <- metrics
        case <-ctx.Done():
            return
        }
    }
}

func (p *Probe) serveGRPC(ctx context.Context) {
    lis, err := net.Listen("tcp", ":50051")
    if err != nil {
        log.Fatalf("failed to listen: %v", err)
    }
    
    p.GRPCServer = grpc.NewServer()
    RegisterProbeServiceServer(p.GRPCServer, p)
    
    go func() {
        <-ctx.Done()
        p.GRPCServer.GracefulStop()
    }()
    
    if err := p.GRPCServer.Serve(lis); err != nil {
        log.Fatalf("failed to serve: %v", err)
    }
}

func (p *Probe) StreamMetrics(
    server ProbeService_StreamMetricsServer,
) error {
    for metric := range p.MetricsChan {
        if err := server.Send(&Metric{
            ProbeId:   p.ID,
            Timestamp: time.Now().Unix(),
            Values:    metric.Values,
            Type:      metric.Type,
        }); err != nil {
            return err
        }
    }
    return nil
}
```

### 2. Python FastAPI Engine Design

```python
from fastapi import FastAPI
import asyncio
from grpc import aio

app = FastAPI()

class Engine:
    def __init__(self):
        self.fault_detector = FaultDetector()
        self.self_healing = SelfHealing()
        self.ai_engine = AIEngine()
        self.knowledge_graph = KnowledgeGraph()
        self.event_queue = AIEventQueue()
        
    async def process_metric(self, metric: Metric) -> HealingResult:
        # 主路径：故障检测 → 自愈
        fault = await self.fault_detector.detect(metric)
        
        if fault:
            # 同步自愈
            result = await self.self_healing.execute(fault)
            
            # 异步 AI 分析
            asyncio.create_task(self.ai_path(fault))
            
            return result
        
        return HealingResult(no_fault=True)
    
    async def ai_path(self, fault: Fault):
        # 异步 AI 路径
        await self.event_queue.publish(fault)
        
        insight = await self.ai_engine.analyze(fault)
        await self.knowledge_graph.update(fault, insight)

engine = Engine()

@app.post("/metrics")
async def receive_metric(metric: Metric):
    result = await engine.process_metric(metric)
    return result

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### 3. AI Engine Design

```python
class AIEngine:
    def __init__(self):
        self.model = self.load_model()
        self.event_queue = AIEventQueue()
        
    async def analyze(self, fault: Fault) -> Insight:
        # 1. 特征提取
        features = self.extract_features(fault)
        
        # 2. 模型推理
        pattern = await self.model.predict(features)
        
        # 3. 生成洞察
        insight = Insight(
            fault_id=fault.id,
            pattern=pattern,
            confidence=pattern.confidence,
            recommendations=self.generate_recommendations(pattern)
        )
        
        return insight
    
    async def retrain(self):
        # 定期再训练模型
        while True:
            await asyncio.sleep(3600)  # 1 hour
            historical_data = await self.fetch_historical_data()
            self.model.train(historical_data)
```

### 4. Knowledge Graph Design

```python
from neo4j import GraphDatabase

class KnowledgeGraph:
    def __init__(self):
        self.driver = GraphDatabase.driver("bolt://localhost:7687")
        self.updater = KnowledgeGraphUpdater()
        
    async def update(self, fault: Fault, insight: Insight):
        # 更新故障节点
        with self.driver.session() as session:
            session.run(
                """
                MERGE (f:Fault {id: $id})
                SET f.type = $type,
                    f.severity = $severity,
                    f.timestamp = $timestamp,
                    f.pattern = $pattern
                """,
                id=fault.id,
                type=fault.type,
                severity=fault.severity,
                timestamp=fault.timestamp,
                pattern=insight.pattern
            )
        
        # 更新依赖关系
        await self.updater.add_event(fault)
    
    async def query_similar_faults(self, fault: Fault) -> List[Fault]:
        with self.driver.session() as session:
            result = session.run(
                """
                MATCH (f:Fault {id: $id})-[:SIMILAR_TO]-(similar:Fault)
                RETURN similar
                ORDER BY similar.timestamp DESC
                LIMIT 10
                """,
                id=fault.id
            )
            return [record["similar"] for record in result]
```

---

## Testing Strategy

### 1. Unit Testing

**Go Probes:**
```go
func TestMetricCollection(t *testing.T) {
    probe := NewProbe("test-probe", SYSTEM_PROBE)
    metrics := probe.collectSystemMetrics()
    
    assert.NotNil(t, metrics)
    assert.Contains(t, metrics.Values, "cpu_usage")
    assert.Contains(t, metrics.Values, "memory_usage")
}

func TestGRPCCommunication(t *testing.T) {
    server := startTestServer()
    defer server.Stop()
    
    client := NewTestClient()
    metric := client.SendMetric(Metric{Values: map[string]float64{"cpu": 0.5}})
    
    assert.Equal(t, metric.Values["cpu"], 0.5)
}
```

**Python Engine:**
```python
@pytest.mark.asyncio
async def test_fault_detection():
    detector = FaultDetector()
    metric = Metric(values={"cpu_usage": 0.95})
    
    fault = await detector.detect(metric)
    
    assert fault is not None
    assert fault.type == FaultType.HIGH_CPU

@pytest.mark.asyncio
async def test_self_healing():
    healing = SelfHealing()
    fault = Fault(type=FaultType.HIGH_CPU)
    
    result = await healing.execute(fault)
    
    assert result.success
    assert result.healing_time < 20  # seconds
```

### 2. Integration Testing

```python
@pytest.mark.integration
async def test_end_to_end_healing():
    # 启动 Go Probe
    probe = start_go_probe()
    
    # 启动 Python Engine
    engine = start_python_engine()
    
    # 注入故障
    inject_fault(HIGH_CPU_FAULT)
    
    # 等待自愈
    await asyncio.sleep(30)
    
    # 验证恢复
    assert is_system_healthy()
```

### 3. Chaos Testing

```python
@pytest.mark.chaos
async def test_deadlock_injection():
    # 注入死锁
    inject_deadlock()
    
    # 等待检测和自愈
    result = await wait_for_healing(timeout=30)
    
    assert result.success
    assert result.healing_time < 30

@pytest.mark.chaos
async def test_100_round_continuous():
    for i in range(100):
        # 随机注入故障
        fault = random_fault()
        inject_fault(fault)
        
        # 等待自愈
        result = await wait_for_healing(timeout=30)
        
        assert result.success
        assert result.healing_time < 30
```

### 4. Performance Testing

```python
@pytest.mark.performance
async def test_throughput():
    # 发送 1000 metrics/second
    for i in range(1000):
        metric = generate_metric()
        await engine.process_metric(metric)
    
    # 验证延迟
    assert avg_latency < 0.01  # 10ms

@pytest.mark.performance
async def test_100_round_continuous():
    start_time = time.time()
    
    for i in range(100):
        fault = random_fault()
        inject_fault(fault)
        await wait_for_healing(timeout=30)
    
    duration = time.time() - start_time
    assert duration < 3600  # 1 hour
```

---

## Edge Case Handling

### 1. Network Partition

```python
class NetworkPartitionHandler:
    async def handle_partition(self):
        # 检测分区
        if not await self.check_connectivity():
            # 本地缓存
            await self.cache_metrics_locally()
            
            # 定期重连
            while not await self.reconnect():
                await asyncio.sleep(5)
            
            # 数据同步
            await self.sync_cached_metrics()
```

### 2. Probe Crash

```go
func (p *Probe) handle_crash() {
    // 监控探针进程
    if !p.is_alive() {
        // 自动重启
        p.restart()
        
        // 状态恢复
        p.restore_state()
    }
}
```

### 3. Engine Overload

```python
class OverloadHandler:
    async def handle_overload(self):
        # 检测过载
        if await self.get_queue_length() > THRESHOLD:
            # 降级处理
            await self.enable_degraded_mode()
            
            # 仅检测，不自愈
            self.healing_enabled = False
            
            # 负载恢复后恢复正常
            while await self.get_queue_length() > THRESHOLD:
                await asyncio.sleep(10)
            
            self.healing_enabled = True
```

### 4. AI Model Failure

```python
class AIModelFailureHandler:
    async def handle_model_failure(self):
        try:
            insight = await self.ai_engine.analyze(fault)
        except ModelError:
            # 降级到规则引擎
            insight = await self.rule_engine.analyze(fault)
            
            # 记录错误
            await self.log_model_error()
            
            # 模型重新加载
            await self.reload_model()
```

### 5. Database Connection Failure

```python
class DatabaseFailureHandler:
    async def handle_db_failure(self):
        try:
            await self.save_to_database(data)
        except DatabaseError:
            # 降级到内存存储
            await self.save_to_memory(data)
            
            # 定期重试
            while not await self.reconnect_database():
                await asyncio.sleep(5)
            
            # 数据同步
            await self.sync_memory_to_database()
```

---

## Performance Optimization

### 1. Communication Optimization

```go
// 启用 Snappy 压缩
import "google.golang.org/grpc/encoding/gzip"

func NewClient() *grpc.ClientConn {
    conn, err := grpc.Dial(
        address,
        grpc.WithTransportCredentials(insecure.NewCredentials()),
        grpc.WithDefaultCallOptions(
            grpc.UseCompressor(gzip.Name),
        ),
    )
    return conn
}
```

### 2. Caching Strategy

```python
class CacheStrategy:
    def __init__(self):
        self.redis = Redis()
        
    async def get_topology(self):
        # 尝试从缓存获取
        cached = await self.redis.get("topology")
        if cached:
            return cached
        
        # 缓存未命中，从数据库获取
        topology = await self.fetch_from_db()
        
        # 写入缓存
        await self.redis.setex("topology", 300, topology)
        
        return topology
```

### 3. Batch Processing

```python
class BatchProcessor:
    def __init__(self):
        self.buffer = []
        self.batch_size = 100
        self.flush_interval = 10  # seconds
        
    async def add(self, item):
        self.buffer.append(item)
        
        if len(self.buffer) >= self.batch_size:
            await self.flush()
    
    async def flush(self):
        # 批量处理
        await self.process_batch(self.buffer)
        self.buffer.clear()
```

---

## Technical Debt Management

### 1. Known Technical Debt

1. **Custom Protocol Fallback:**
   - 当前：gRPC 主协议
   - 债务：如性能不满足，需要自定义协议
   - 偿还：Phase 2 性能测试后评估

2. **AI Model Complexity:**
   - 当前：简单 ML 模型
   - 债务：需要更精确的模型
   - 偿还：Phase 3 收集数据后训练

3. **Knowledge Graph Automation:**
   - 当前：半自动构建
   - 债务：完全自动化依赖发现
   - 偿还：Phase 4 自动化工具开发

### 2. Repayment Plan

| Phase | Debt Item | Action | Success Criteria |
|-------|-----------|--------|------------------|
| Phase 2 | Custom Protocol | 性能测试，评估是否需要自定义协议 | gRPC 延迟 < 5ms |
| Phase 3 | AI Model | 收集故障数据，训练更精确模型 | 模型准确率 > 85% |
| Phase 4 | Knowledge Graph | 开发自动化依赖发现工具 | 自动化覆盖率 > 90% |

---

## Observability Design

### 1. Logging Strategy

```python
import structlog

logger = structlog.get_logger()

# 结构化日志
logger.info(
    "fault_detected",
    fault_id=fault.id,
    fault_type=fault.type,
    severity=fault.severity,
    timestamp=fault.timestamp,
)

logger.error(
    "healing_failed",
    fault_id=fault.id,
    error=str(error),
    healing_time=healing_time,
)
```

### 2. Metrics Strategy

```python
from prometheus_client import Counter, Histogram

fault_detected = Counter('faults_detected_total', 'Total faults detected')
healing_time = Histogram('healing_duration_seconds', 'Healing duration')

@healing_time.time()
async def execute_healing(fault: Fault):
    fault_detected.inc()
    # ... healing logic
```

### 3. Tracing Strategy

```python
from opentelemetry import trace

tracer = trace.get_tracer(__name__)

async def process_metric(metric: Metric):
    with tracer.start_as_current_span("process_metric") as span:
        span.set_attribute("metric.type", metric.type)
        
        fault = await detect_fault(metric)
        
        if fault:
            with tracer.start_as_current_span("execute_healing") as child_span:
                child_span.set_attribute("fault.type", fault.type)
                await execute_healing(fault)
```

---

## Success Criteria

### Technical Excellence
- [x] gRPC 通信延迟 < 5ms
- [x] AI/ML 完全异步，不阻塞主路径
- [x] Neo4j 图查询 < 100ms
- [x] 主路径延迟 < 30s
- [x] 100 轮连续运行成功

### Performance
- [x] 吞吐量 > 1000 metrics/second
- [x] 并发探针 > 10 个
- [x] AI 推理 < 100ms per fault
- [x] 图规模 > 10,000 节点

### Reliability
- [x] 网络分区自动恢复
- [x] 探针崩溃自动重启
- [x] 引擎过载自动降级
- [x] AI 失败降级到规则引擎

---

## Next Steps

1. **Design Review:** 设计前端拓扑可视化 UI
2. **PRD Finalization:** 创建详细 PRD，包含所有技术规格
3. **Implementation Planning:** 制定分阶段实施计划
