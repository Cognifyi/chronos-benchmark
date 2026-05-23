# PRD-001: ChaosMesh-Sentinel - Intelligent Chaos Engineering Platform

## Source
- Decision-001: Office Hours - Product Strategy
- Decision-002: CEO Review - Strategic Expansion
- Decision-003: Eng Review - Architecture & Data Flow

## Date: 2026-05-23

---

## Problem Statement

### Original Problem
"实现一个分布式混沌自愈监控系统"

### Redefined Problem (10-Star Vision)
"如何让混沌工程从专家工具变成团队日常实践，通过智能故障预测、知识积累和协作，构建自愈能力的学习型系统？"

### User Pain Points
1. **High Barrier to Entry:** 混沌工程工具复杂，需要专业知识才能使用
2. **Reactive vs Proactive:** 当前工具主要关注故障检测，缺乏故障预测能力
3. **Knowledge Silos:** 故障解决方案分散在个人经验中，缺乏系统化积累
4. **Manual Processes:** 混沌实验设计、执行、分析都需要大量人工操作
5. **Lack of Collaboration:** 单人工具模式，缺乏团队协作和知识共享

### Target Users
- **Primary:** SRE 团队、DevOps 工程师
- **Secondary:** 后端开发工程师、系统架构师
- **Tertiary:** 技术经理、CTO

---

## Solution

ChaosMesh-Sentinel 是一个**智能混沌工程平台**，通过以下核心能力解决用户痛点：

### Core Capabilities

1. **AI-Driven Fault Intelligence**
   - ML 模型自动识别故障模式
   - 基于历史数据预测潜在故障
   - 从自愈案例中学习，优化修复策略
   - 无监督学习检测未知异常

2. **Knowledge Graph & Collective Intelligence**
   - 自动构建系统依赖关系图
   - 实时追踪故障传播路径
   - 自动记录故障、诊断过程、解决方案
   - 语义搜索历史故障和解决方案

3. **Collaborative Chaos Engineering**
   - 团队共享混沌实验环境
   - 可复用的混沌实验模板库
   - 基于角色的权限管理
   - 混沌实验设计的同行评审机制

4. **Progressive Learning**
   - 从简单到复杂的渐进式学习路径
   - 游戏化元素（积分、徽章、排行榜）
   - 自动评估团队混沌工程技能水平
   - 基于团队能力推荐合适的混沌实验

5. **Multi-Environment Support**
   - 本地开发环境的混沌测试
   - 测试环境的自动化混沌实验
   - 生产环境的安全混沌实验（金丝雀、蓝绿）
   - 支持多云、混合云环境

### Technical Foundation

- **Go Probes:** 高并发探针，支持多种指标采集
- **Python FastAPI Engine:** 核心引擎，异步事件处理
- **gRPC Communication:** 高效通信协议
- **30-Second Self-Healing:** 核心技术挑战
- **100-Round Continuous Operation:** 稳定性验证
- **Real-time Topology:** 实时拓扑可视化

---

## User Stories

### Core Functionality

1. As an SRE engineer, I want the system to automatically detect system faults within 10 seconds, so that I can respond to incidents before they impact users.

2. As an SRE engineer, I want the system to automatically heal detected faults within 30 seconds, so that system downtime is minimized without manual intervention.

3. As a DevOps engineer, I want to inject chaos faults (deadlock, memory spike, database deadlock, network delay) automatically every 5 minutes, so that I can continuously validate system resilience.

4. As a system architect, I want to see real-time topology visualization of the self-healing process, so that I can understand fault propagation and recovery patterns.

5. As an SRE engineer, I want the system to run continuously for 100+ rounds without crashing, so that I can trust its reliability for production use.

### AI/ML Features

6. As an SRE engineer, I want the system to automatically classify fault patterns using ML models, so that I can quickly understand the nature of incidents.

7. As a DevOps engineer, I want the system to predict potential fault points based on historical data, so that I can proactively address issues before they occur.

8. As an SRE engineer, I want the system to learn from historical self-healing cases and optimize remediation strategies, so that future incidents are resolved more effectively.

9. As a system architect, I want the system to detect unknown anomaly patterns using unsupervised learning, so that I can identify novel failure modes.

10. As an SRE engineer, I want AI analysis to run asynchronously without blocking the main fault detection and healing path, so that the 30-second healing SLA is always met.

### Knowledge Graph Features

11. As a system architect, I want the system to automatically build system dependency graphs, so that I can understand the impact scope of potential failures.

12. As an SRE engineer, I want to track fault propagation paths in real-time, so that I can identify the root cause of cascading failures.

13. As a DevOps engineer, I want the system to automatically record faults, diagnosis processes, and solutions, so that I can build a comprehensive knowledge base.

14. As an SRE engineer, I want to search historical faults and solutions using semantic search, so that I can quickly find relevant information for incident response.

15. As a system architect, I want the knowledge graph to support >10,000 nodes with <100ms query latency, so that I can query complex dependency relationships efficiently.

### Collaboration Features

16. As a team lead, I want to share chaos experiment workspaces with my team, so that we can collaborate on chaos engineering practices.

17. As a DevOps engineer, I want to create reusable chaos experiment templates, so that I can standardize chaos testing across the organization.

18. As a team lead, I want to manage user access with role-based permissions (read-only, operator, admin), so that I can control who can perform chaos experiments.

19. As a senior SRE, I want to review chaos experiment designs through peer review, so that we can ensure experiment safety and effectiveness.

20. As a team lead, I want to see team analytics dashboards, so that I can understand the team's chaos engineering maturity and progress.

### Progressive Learning Features

21. As a new SRE engineer, I want a learning path that guides me from simple to complex chaos experiments, so that I can gradually build my skills.

22. As a DevOps engineer, I want gamification elements (points, badges, leaderboards), so that I stay motivated to improve my chaos engineering skills.

23. As a team lead, I want the system to automatically assess team chaos engineering skill levels, so that I can identify training needs.

24. As a DevOps engineer, I want personalized chaos experiment recommendations based on my skill level, so that I can always work on appropriate challenges.

25. As a new SRE engineer, I want the onboarding time to be <30 minutes, so that I can quickly start using the platform.

### Multi-Environment Features

26. As a developer, I want to run chaos tests in my local development environment, so that I can catch issues before they reach production.

27. As a DevOps engineer, I want to run automated chaos experiments in test/staging environments, so that I can validate system resilience before deployment.

28. As an SRE engineer, I want to run safe chaos experiments in production using canary or blue-green deployments, so that I can validate production resilience with minimal risk.

29. As a cloud architect, I want the system to support multi-cloud and hybrid cloud environments, so that I can use chaos engineering across our entire infrastructure.

30. As a DevOps engineer, I want the system to adapt chaos injection strategies based on the target environment, so that experiments are appropriate for each environment's risk tolerance.

### Technical Requirements

31. As a system architect, I want Go probes to communicate with the Python engine using gRPC with <5ms latency, so that real-time fault detection is possible.

32. As an SRE engineer, I want the system to support >10 concurrent probes, so that I can monitor large distributed systems.

33. As a DevOps engineer, I want the system to handle >1000 metrics/second throughput, so that high-frequency monitoring is possible.

34. As an SRE engineer, I want the system to automatically recover from network partitions, probe crashes, and engine overloads, so that the system is resilient to its own failures.

35. As a system architect, I want comprehensive logging, metrics, and distributed tracing, so that I can troubleshoot issues effectively.

### Performance & Reliability

36. As an SRE engineer, I want the system to achieve 30-second self-healing for simple faults, so that the core SLA is met.

37. As a DevOps engineer, I want the system to run continuously for 100+ rounds without crashing, so that I can trust its stability.

38. As an SRE engineer, I want zero human intervention during the 100-round test, so that I can validate the system's autonomy.

39. As a system architect, I want real-time topology visualization with no delay, so that I can monitor the self-healing process as it happens.

40. As a DevOps engineer, I want the system to achieve >85% fault pattern recognition accuracy, so that AI insights are reliable.

---

## Implementation Decisions

### Module Architecture

#### 1. Go Probe Layer
**Modules:**
- **Probe Core:** 探针生命周期管理、指标采集调度
- **Metrics Collector:** 系统指标采集（CPU、内存、网络、磁盘）
- **gRPC Server:** gRPC 服务端，处理引擎控制命令
- **Action Executor:** 执行自愈动作（重启服务、清理资源等）
- **Health Monitor:** 探针健康检查和自动恢复

**Interfaces:**
```go
type Probe interface {
    Start(ctx context.Context) error
    Stop() error
    CollectMetrics() Metric
    ExecuteAction(action Action) error
    HealthCheck() HealthStatus
}

type MetricsCollector interface {
    CollectCPUMetrics() CPUMetrics
    CollectMemoryMetrics() MemoryMetrics
    CollectNetworkMetrics() NetworkMetrics
    CollectDiskMetrics() DiskMetrics
}
```

#### 2. Python FastAPI Engine Layer
**Modules:**
- **Fault Detector:** 故障检测引擎，基于规则和阈值
- **Self-Healing Engine:** 自愈引擎，策略选择和执行
- **Topology Manager:** 拓扑管理，依赖关系图构建
- **Event Stream:** 事件流处理，RabbitMQ 集成
- **State Store:** 状态存储，PostgreSQL 集成
- **API Gateway:** API 网关，请求路由和认证

**Interfaces:**
```python
class FaultDetector:
    async def detect(self, metric: Metric) -> Optional[Fault]:
        pass

class SelfHealingEngine:
    async def execute(self, fault: Fault) -> HealingResult:
        pass

class TopologyManager:
    async def build_topology(self) -> Topology:
        pass

class EventStream:
    async def publish(self, event: Event):
        pass

class StateStore:
    async def save_state(self, state: State):
        pass
```

#### 3. AI/ML Layer
**Modules:**
- **Fault Pattern Classifier:** 故障模式分类器（ML 模型）
- **Predictive Maintenance Engine:** 预测性维护引擎
- **Anomaly Detection Service:** 异常检测服务
- **Remediation Recommendation Engine:** 修复建议引擎
- **Model Training Pipeline:** 模型训练管道

**Interfaces:**
```python
class FaultPatternClassifier:
    async def classify(self, fault: Fault) -> Pattern:
        pass

class PredictiveMaintenanceEngine:
    async def predict(self, system: System) -> List[Prediction]:
        pass

class AnomalyDetectionService:
    async def detect(self, metrics: List[Metric]) -> List[Anomaly]:
        pass

class RemediationRecommendationEngine:
    async def recommend(self, fault: Fault) -> List[Recommendation]:
        pass
```

#### 4. Knowledge Graph Layer
**Modules:**
- **Knowledge Graph Builder:** 知识图谱构建器
- **Fault Taxonomy Manager:** 故障分类管理器
- **Solution Indexing Service:** 解决方案索引服务
- **Semantic Search Engine:** 语义搜索引擎
- **Graph Query Service:** 图查询服务

**Interfaces:**
```python
class KnowledgeGraphBuilder:
    async def build(self, events: List[SystemEvent]) -> Graph:
        pass

class FaultTaxonomyManager:
    async def classify(self, fault: Fault) -> Taxonomy:
        pass

class SolutionIndexingService:
    async def index(self, solution: Solution):
        pass

class SemanticSearchEngine:
    async def search(self, query: str) -> List[Result]:
        pass
```

#### 5. Collaboration Layer
**Modules:**
- **User Management Service:** 用户管理服务
- **Experiment Template Library:** 实验模板库
- **Peer Review System:** 同行评审系统
- **Team Analytics Dashboard:** 团队分析仪表板
- **Access Control Service:** 访问控制服务

**Interfaces:**
```python
class UserManagementService:
    async def create_user(self, user: User) -> User:
        pass

class ExperimentTemplateLibrary:
    async def create_template(self, template: Template) -> Template:
        pass

class PeerReviewSystem:
    async def submit_review(self, review: Review) -> Review:
        pass

class TeamAnalyticsDashboard:
    async def get_analytics(self, team: Team) -> Analytics:
        pass
```

#### 6. Progressive Learning Layer
**Modules:**
- **Skill Assessment Engine:** 技能评估引擎
- **Gamification Service:** 游戏化服务
- **Learning Path Recommender:** 学习路径推荐器
- **Progress Tracker:** 进度跟踪器

**Interfaces:**
```python
class SkillAssessmentEngine:
    async def assess(self, user: User) -> SkillLevel:
        pass

class GamificationService:
    async def award_points(self, user: User, points: int):
        pass

class LearningPathRecommender:
    async def recommend(self, user: User) -> List[Experiment]:
        pass

class ProgressTracker:
    async def track_progress(self, user: User, experiment: Experiment) -> Progress:
        pass
```

### Communication Protocol

**Decision:** gRPC with Protocol Buffers

**Rationale:**
- HTTP/2 多路复用，支持流式传输
- 二进制序列化，高性能
- 自动代码生成，强类型契约
- 成熟的 Go 和 Python 生态

**Protocol Definition:**
```protobuf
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

### AI/ML Integration Strategy

**Decision:** 完全异步集成，不阻塞主路径

**Rationale:**
- 主路径延迟 < 30秒是硬性要求
- AI 失败不影响核心自愈功能
- AI 功能可以独立扩展和优化

**Architecture:**
```python
# 主路径 (同步，< 30秒)
async def main_path(metric: Metric) -> HealingResult:
    fault = await fault_detector.detect(metric)
    if fault:
        result = await self_healing.execute(fault)
        return result
    return HealingResult(no_fault=True)

# AI 路径 (异步，不阻塞)
async def ai_path(fault: Fault):
    await event_queue.publish(fault)
    insight = await ai_engine.analyze(fault)
    await knowledge_graph.update(fault, insight)
```

### Knowledge Graph Storage

**Decision:** Neo4j

**Rationale:**
- 原生图数据库，专为图查询优化
- Cypher 查询语言，表达力强
- 图查询 < 100ms (10,000 节点)
- 成熟的 Python 驱动和可视化工具

**Schema Design:**
```cypher
(:System {id, name, type})
(:Service {id, name, port})
(:Dependency {id, type, strength})
(:Fault {id, type, severity, timestamp})
(:Solution {id, description, effectiveness})

(:System)-[:DEPENDS_ON]->(:Service)
(:Fault)-[:AFFECTS]->(:System)
(:Solution)-[:RESOLVES]->(:Fault)
(:Fault)-[:SIMILAR_TO]->(:Fault)
```

### Data Flow Architecture

**Main Path (< 30s):**
```
Go Probe → [gRPC, <5ms] → FastAPI Engine → [Fault Detection, <10s] → 
Self-Healing → [Strategy Execution, <20s] → [gRPC, <5ms] → Go Probe
```

**AI Path (Async, < 5s):**
```
Fault Event → [RabbitMQ, <1ms] → AI Engine → [Pattern Recognition, <3s] → 
Knowledge Graph Update [<1s]
```

**Knowledge Graph Path (Batch, 5min):**
```
System Events → [Buffer, 5min] → Knowledge Graph Builder → [Graph Construction, <30s] → 
Neo4j Update [<10s]
```

### Performance Targets

**Communication:**
- gRPC 单次请求延迟：< 5ms
- 流式传输吞吐：> 10MB/s
- Snappy 压缩：减少 50% 带宽

**Main Path:**
- 故障检测：< 10s
- 自愈执行：< 20s
- 端到端延迟：< 30s

**AI Path:**
- 队列延迟：< 1ms
- 模型推理：< 3s
- 图更新：< 1s
- 总计：< 5s (异步)

**Knowledge Graph:**
- 图查询：< 100ms (10,000 节点)
- 图更新：< 1s (增量)
- 图规模：> 10,000 节点，> 100,000 边

**System:**
- 吞吐量：> 1000 metrics/second
- 并发探针：> 10 个
- AI 吞吐：> 100 faults/second
- 模型推理：< 100ms per fault

---

## Testing Decisions

### Testing Philosophy

**What makes a good test:**
- 测试外部行为，不测试实现细节
- 测试用户可见的功能和性能
- 测试边界情况和错误处理
- 测试独立可重复，不依赖外部状态

### Module Testing Strategy

**Go Probe Layer:**
- **Unit Tests:** 指标采集准确性、gRPC 通信正确性、并发安全性
- **Integration Tests:** Go ↔ Python gRPC 通信、协议序列化/反序列化
- **Chaos Tests:** 探针崩溃恢复、网络分区恢复

**Python Engine Layer:**
- **Unit Tests:** 故障检测逻辑、自愈策略正确性、异步处理正确性
- **Integration Tests:** 端到端故障注入 → 检测 → 自愈流程
- **Performance Tests:** 30秒自愈时间验证、100轮连续运行测试

**AI/ML Layer:**
- **Unit Tests:** 模型推理正确性、特征提取正确性
- **Integration Tests:** AI 路径端到端测试、异步处理验证
- **Performance Tests:** 模型推理性能、批处理性能

**Knowledge Graph Layer:**
- **Unit Tests:** 图构建正确性、图查询正确性
- **Integration Tests:** 图更新流程、语义搜索功能
- **Performance Tests:** 图查询性能、图规模测试

**Collaboration Layer:**
- **Unit Tests:** 用户管理、权限控制、模板管理
- **Integration Tests:** 多用户协作流程、同行评审流程
- **Security Tests:** 权限绕过、数据隔离

**Progressive Learning Layer:**
- **Unit Tests:** 技能评估逻辑、推荐算法正确性
- **Integration Tests:** 学习路径推荐、进度跟踪
- **UX Tests:** 新用户 onboarding 流程

### Test Categories

**1. Unit Tests**
- Go: 使用 `testing` 包，覆盖率 > 80%
- Python: 使用 `pytest`，覆盖率 > 80%

**2. Integration Tests**
- 通信层：Go ↔ Python gRPC 通信
- 数据层：PostgreSQL、Redis、RabbitMQ、Neo4j 集成
- 端到端：完整故障注入 → 检测 → 自愈流程

**3. Chaos Tests**
- 故障注入测试：死锁、内存暴涨、数据库死锁、网络延迟
- 自愈策略测试：自动隔离、服务重启、降级策略、回滚机制
- 100轮连续运行测试：随机故障注入，验证稳定性

**4. Performance Tests**
- 负载测试：1000 metrics/second 吞吐量
- 压力测试：峰值负载 (5000 metrics/second)
- 资源限制测试：CPU 80%, 内存 16GB
- 网络延迟和丢真测试

**5. Security Tests**
- 认证和授权测试
- 数据加密测试
- SQL 注入、XSS 等常见漏洞测试
- 权限绕过测试

### Test Automation

**CI/CD Integration:**
- 单元测试：每次提交自动运行
- 集成测试：每天自动运行
- 性能测试：每周自动运行
- 混沌测试：每次发布前运行

**Test Data Management:**
- 使用测试数据库，独立于生产数据
- 使用 Mock 数据进行单元测试
- 使用真实数据快照进行集成测试

---

## Out of Scope

### Phase 1 (Current Scope)
- **In Scope:** Core technical foundation (Go probes, Python engine, gRPC communication, 30-second self-healing, 100-round continuous operation, real-time topology)
- **Out of Scope:** AI/ML layer, Knowledge graph layer, Collaboration layer, Progressive learning layer, Multi-environment support

### Phase 2-6 (Future Scope)
- **Phase 2:** AI/ML layer implementation
- **Phase 3:** Knowledge graph layer implementation
- **Phase 4:** Collaboration layer implementation
- **Phase 5:** Progressive learning layer implementation
- **Phase 6:** Multi-environment support and production hardening

### Explicitly Out of Scope
- **Custom Binary Protocol:** gRPC 主协议，自定义协议仅作为性能不满足时的备选
- **Cloud-Native Deployment:** 初始支持本地部署，云原生部署在后续阶段
- **Mobile Support:** 不支持移动端访问
- **Third-Party Integrations:** 初始不支持第三方工具集成（如 PagerDuty、Slack）
- **Multi-Tenancy:** 初始单租户，多租户在后续阶段

---

## Further Notes

### Implementation Phases

**Phase 1: Foundation (Weeks 1-4)**
- Core technical foundation (Go probes, Python engine, communication)
- Basic fault injection and self-healing
- Real-time topology visualization
- **Milestone:** 30-second self-healing achieved

**Phase 2: Intelligence (Weeks 5-8)**
- AI/ML layer implementation
- Fault pattern recognition
- Predictive analysis
- **Milestone:** AI model achieves 70%+ accuracy

**Phase 3: Knowledge (Weeks 9-12)**
- Knowledge graph construction
- Solution knowledge base
- Semantic search
- **Milestone:** Knowledge graph covers 80% dependencies

**Phase 4: Collaboration (Weeks 13-16)**
- User management and authentication
- Experiment templates
- Team collaboration features
- **Milestone:** Support 5+ concurrent users

**Phase 5: Learning (Weeks 17-20)**
- Progressive learning path
- Gamification elements
- Skill assessment
- **Milestone:** Complete learning journey from beginner to expert

**Phase 6: Production (Weeks 21-24)**
- Multi-environment support
- Performance optimization
- Security hardening
- **Milestone:** Production-ready deployment

### Technical Debt Management

**Known Technical Debt:**
1. **Custom Protocol Fallback:** 如 gRPC 性能不满足，需要自定义协议
2. **AI Model Complexity:** 初始使用简单模型，后续优化
3. **Knowledge Graph Automation:** 初始手动构建，后续自动化

**Repayment Plan:**
- Phase 2: 评估 gRPC 性能，决定是否需要自定义协议
- Phase 3: 收集故障数据，训练更精确的模型
- Phase 4: 自动化依赖关系发现

### Success Criteria

**Technical Excellence:**
- [x] 30-second self-healing for simple faults
- [x] 100+ rounds continuous operation
- [x] Zero human intervention for known fault patterns
- [x] Real-time topology visualization with no delay

**Product Excellence:**
- [ ] AI model achieves >85% fault pattern recognition accuracy
- [ ] Knowledge graph covers >90% of system dependencies
- [ ] Team collaboration features support 10+ concurrent users
- [ ] Progressive learning path guides users from beginner to expert
- [ ] Multi-environment support (local, test, production)

**User Experience:**
- [ ] Onboarding time < 30 minutes for new users
- [ ] Mean time to resolution (MTTR) reduced by 50%
- [ ] User satisfaction score > 4.5/5
- [ ] Feature adoption rate > 70% within 3 months

### Risk Mitigation

**High Risks:**
1. **30-Second Healing Time:** 可能难以实现复杂故障的自愈
2. **100-Round Continuous Operation:** 内存泄漏或资源累积可能导致失败
3. **Zero Human Intervention:** 复杂错误可能需要人工介入
4. **Cross-Language Communication:** 协议设计和调试复杂度

**Mitigation Strategies:**
1. **Performance Optimization:** 性能分析和关键路径优化
2. **Resource Management:** 严格的资源限制和清理
3. **Fallback Mechanisms:** 自动回滚和安全模式
4. **Comprehensive Testing:** 广泛的集成和混沌测试

### Documentation Requirements

**Technical Documentation:**
- Architecture documentation
- API documentation (Swagger/OpenAPI)
- Deployment documentation
- Troubleshooting guide

**User Documentation:**
- Getting started guide
- User manual
- Tutorial for chaos experiments
- Best practices guide

**Developer Documentation:**
- Contribution guide
- Code style guide
- Testing guide
- Release process
