# 医学教育知识图谱 (Medical Education Knowledge Graph)

一个基于 AI Agents 的医学教育知识图谱系统，构建与 AAMC 标准对齐的图结构（Nodes and Edges）。

## 项目概述

本项目构建一个融合**医学知识**与**教育标准**的双层知识图谱，支撑：

- 🎯 **个性化学习路径推荐**
- 🧠 **临床推理能力训练**
- 📋 **操作技能模拟考核**
- 📊 **胜任力精准评估**

## 三大标准对齐

| 标准 | 用途 | 版本 |
|------|------|------|
| **USMLE Content Outline** | 考点分类与考核阶段 | 2025-2026 |
| **AAMC Core EPA (1-13)** | 胜任力行为映射 | 2023 更新版 |
| **LCME Accreditation** | 课程目标与整合要求 | 最新版 |

## 架构设计

```
autoresearch_knowledge_map/
├── config/                    # 配置文件
│   ├── ontology.yaml         # 本体定义（节点/关系类型）
│   ├── aamc_epa.yaml         # AAMC EPA 1-13 配置
│   └── usmle_standards.yaml  # USMLE 考点分类
│
├── agents/                    # AI Agents 团队
│   ├── extractor_agent.py    # 知识抽取 Agent
│   ├── validator_agent.py    # 质量验证 Agent
│   ├── mapper_agent.py       # 标准映射 Agent
│   └── coordinator.py        # 多 Agent 协调器
│
├── graph/                     # 图谱核心
│   ├── schema.py             # 图模式定义
│   ├── storage.py            # Neo4j 存储层
│   ├── query.py              # 查询接口
│   └── visualization.py      # 可视化组件
│
├── extraction/                # 知识抽取
│   ├── pdf_parser.py         # PDF 解析
│   ├── chunking.py           # 文本分块
│   ├── prompt_templates.py   # LLM Prompt 模板
│   └── schema_validator.py   # JSON Schema 验证
│
├── standards/                 # 教育标准对齐
│   ├── aamc_epa_mapper.py    # EPA 映射器
│   ├── usmle_mapper.py       # USMLE 映射器
│   └── blooms_taxonomy.py    # 布鲁姆分类法
│
├── applications/              # 应用场景
│   ├── learning_path.py      # 学习路径推荐
│   ├── competency_tracker.py # 胜任力追踪
│   └── clinical_reasoning.py # 临床推理训练
│
└── tests/                     # 测试
    ├── test_extraction.py
    ├── test_mapping.py
    └── test_graph_queries.py
```

## 本体设计

### 节点类型（4 大类，24 种）

**【A 类】医学实体本体**
- DiseaseEntity - 疾病实体 (ICD-10/SNOMED)
- Pathophysiology - 病理生理机制
- AnatomicalStructure - 解剖结构 (FMA)
- ClinicalFinding - 症状/体征/实验室发现
- TherapeuticIntervention - 药物/手术/非药物治疗
- DiagnosticProcedure - 检查/检验/影像学
- ClinicalProcedure - 完整临床操作
- StepInProcess - 原子操作步骤
- MedicalEquipment - 医疗设备/耗材
- RiskFactor - 危险因素
- Contraindication - 禁忌症
- AdverseEffect - 副作用/并发症

**【B 类】教育标准本体**
- USMLEContentArea - USMLE 考点分类
- EPAMilestone - AAMC EPA 1-13 胜任力活动
- LearningObjective - LCME 课程学习目标
- CompetencyLevel - 胜任力等级 (Novice→Expert)
- BloomsLevel - 认知层级 (Remember→Create)
- AssessmentType - 考核类型
- LearningModule - 学习模块/课程单元

**【C 类】安全与质量本体**
- CriticalAction - 关键得分点/安全节点
- SafetyCheckpoint - 安全检查点
- SystemFailure - 系统故障/不良事件
- QualityMetric - 质量指标

**【D 类】元数据本体**
- Citation - 引用来源
- EvidenceSource - 证据来源
- VersionInfo - 版本追踪

### 关系类型（5 大类，38 种）

- **医学语义关系** (12 种): CAUSES, MANIFESTS_AS, DIAGNOSED_BY, TREATS 等
- **教育逻辑关系** (9 种): TESTED_IN_STEP, MAPS_TO_EPA, HAS_PREREQUISITE_KNOWLEDGE 等
- **操作流程关系** (9 种): HAS_STEP, NEXT_STEP, REQUIRES_EQUIPMENT, HAS_CRITICAL_ACTION 等
- **证据与引用关系** (4 种): SUPPORTED_BY, BASED_ON_GUIDELINE, EVIDENCE_LEVEL 等
- **组织与分类关系** (4 种): BELONGS_TO_SYSTEM, SUBCLASS_OF, RELATED_TO 等

## AAMC EPA 1-13 完整映射

| 编号 | EPA 名称 | 可映射的图谱节点与关系 |
|------|---------|----------------------|
| 1 | 采集病史并进行体格检查 | ClinicalFinding, PhysicalExam, MAPS_TO_EPA |
| 2 | 确定鉴别诊断的优先级 | DiseaseEntity, HAS_DIFFERENTIAL_DX |
| 3 | 推荐并解读诊断检验 | DiagnosticProcedure, DIAGNOSED_BY |
| 4 | 开具医嘱和处方 | TherapeuticIntervention, TREATS |
| 5 | 病历记录 | Citation, ASSESSED_BY=Written |
| 6 | 口头汇报 | LearningModule, ASSESSED_BY=Oral |
| 7 | 识别紧急情况 | ClinicalProcedure, CriticalAction, HAS_CRITICAL_ACTION |
| 8 | 药物交接 | HandoverProtocol, HAS_SAFETY_CHECK |
| 9 | 团队协作 | TeamRole, PERFORMED_BY_ROLE |
| 10 | 识别系统错误 | SystemFailure, QualityMetric |
| 11 | 执行常规操作 | ClinicalProcedure, HAS_STEP, REQUIRES_EQUIPMENT |
| 12 | 获取知情同意 | ConsentForm, RiskDisclosure |
| 13 | 患者交接 | HandoverProtocol, HAS_SAFETY_CHECK |

## 快速开始

### 安装

```bash
# 克隆项目
cd autoresearch_knowledge_map

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### 配置 Neo4j

```bash
# 使用 Docker 启动 Neo4j
docker run \
    --name neo4j \
    -p 7474:7474 \
    -p 7687:7687 \
    -e NEO4J_AUTH=neo4j/your_password \
    neo4j:latest
```

### 运行示例

```python
from autoresearch_knowledge_map import (
    AgentCoordinator,
    ExtractorAgent,
    ValidatorAgent,
    MapperAgent,
    KnowledgeGraphStorage,
    GraphConnection
)

# 初始化 Agents
extractor = ExtractorAgent(llm_client=your_llm_client)
validator = ValidatorAgent()
mapper = MapperAgent()

# 创建协调器
coordinator = AgentCoordinator(
    extractor_agent=extractor,
    validator_agent=validator,
    mapper_agent=mapper
)

# 初始化图谱存储
connection = GraphConnection(
    uri="bolt://localhost:7687",
    username="neo4j",
    password="your_password"
)
storage = KnowledgeGraphStorage(connection)
storage.connect()
storage.create_indexes()

# 处理文档
chunks = [...]  # 文本分块列表
results = asyncio.run(coordinator.process_document(chunks))

# 存储到图谱
for result in results:
    # 存储节点
    for entity in result.entities:
        storage.upsert_node({
            "label": entity["type"],
            "properties": entity
        })
    
    # 存储关系
    for rel in result.medical_relations:
        storage.create_relationship(
            source_name=rel["source"],
            target_name=rel["target"],
            relationship_type=rel["type"],
            properties={"confidence": rel["confidence"]}
        )
```

## 使用场景

### 1. 学习路径推荐

```cypher
MATCH (start:LearningObjective {name: $start_objective})
MATCH path = (start)-[:HAS_PREREQUISITE_KNOWLEDGE*1..5]->(advanced:LearningObjective)
RETURN path
```

### 2. 胜任力追踪

```cypher
MATCH (student:Student {id: $student_id})-[:HAS_COMPETENCY]->(c:CompetencyLevel)
MATCH (c)<-[:ENTRUSTABLE_AT_LEVEL]-(epa:EPAMilestone)
OPTIONAL MATCH (epa)<-[:MAPS_TO_EPA]-(knowledge)
RETURN epa, c, knowledge
```

### 3. 鉴别诊断推理

```cypher
MATCH (finding:ClinicalFinding {name: $symptom})
MATCH (finding)-[:HAS_DIFFERENTIAL_DX]->(disease:DiseaseEntity)
OPTIONAL MATCH (disease)-[:MANIFESTS_AS]->(other_findings:ClinicalFinding)
RETURN disease, other_findings
```

### 4. 治疗推荐

```cypher
MATCH (disease:DiseaseEntity {name: $disease_name})
MATCH (treatment:TherapeuticIntervention)-[:TREATS]->(disease)
OPTIONAL MATCH (treatment)-[:HAS_ADVERSE_EFFECT]->(adverse:AdverseEffect)
RETURN treatment, adverse
```

## 开发计划

### Phase 1: 基础架构搭建 ✓
- [x] 创建项目结构
- [x] 配置本体 schema
- [x] 实现 PDF 解析模块
- [x] 实现文本分块模块
- [x] 实现 LLM Prompt 模板
- [x] 实现图谱存储层

### Phase 2: AI Agent 团队构建
- [x] Extractor Agent（知识抽取）
- [x] Validator Agent（质量验证）
- [x] Mapper Agent（标准对齐）
- [x] Coordinator（多 Agent 协调）

### Phase 3: 标准映射与对齐
- [ ] AAMC EPA 1-13 完整映射
- [ ] USMLE 考点分类对齐
- [ ] LCME 课程目标映射
- [ ] 布鲁姆认知层级标注

### Phase 4: 应用场景开发
- [ ] 个性化学习路径推荐
- [ ] 胜任力追踪仪表板
- [ ] 临床推理训练模块
- [ ] 图谱可视化界面

### Phase 5: 验证与优化
- [ ] 与医学教育专家验证
- [ ] 性能优化
- [ ] 用户测试和反馈

## 技术栈

| 组件 | 技术选择 |
|------|---------|
| 图数据库 | Neo4j |
| LLM 接口 | Claude API / GPT-4 |
| PDF 解析 | PyMuPDF + pdfplumber |
| 向量嵌入 | text-embedding-3-large |
| Agent 框架 | LangGraph / AutoGen |
| 可视化 | Neo4j Bloom / D3.js |

## 参考资源

- [AAMC Core EPAs](https://www.aamc.org/core-epas)
- [USMLE Content Outline](https://www.usmle.org)
- [Neo4j Documentation](https://neo4j.com/docs)
- [Harrison's Principles of Internal Medicine](https://accessmedicine.mhmedical.com)

## 许可证

MIT License
