"""
医学教育知识图谱 Schema 定义
Medical Education Knowledge Graph Schema
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from enum import Enum


class NodeType(Enum):
    """节点类型枚举"""
    # 医学实体
    DISEASE_ENTITY = "DiseaseEntity"
    PATHOPHYSIOLOGY = "Pathophysiology"
    ANATOMICAL_STRUCTURE = "AnatomicalStructure"
    CLINICAL_FINDING = "ClinicalFinding"
    THERAPEUTIC_INTERVENTION = "TherapeuticIntervention"
    DIAGNOSTIC_PROCEDURE = "DiagnosticProcedure"
    CLINICAL_PROCEDURE = "ClinicalProcedure"
    STEP_IN_PROCESS = "StepInProcess"
    MEDICAL_EQUIPMENT = "MedicalEquipment"
    RISK_FACTOR = "RiskFactor"
    CONTRAINDICATION = "Contraindication"
    ADVERSE_EFFECT = "AdverseEffect"

    # 教育标准
    USMLE_CONTENT_AREA = "USMLEContentArea"
    EPA_MILESTONE = "EPAMilestone"
    LEARNING_OBJECTIVE = "LearningObjective"
    COMPETENCY_LEVEL = "CompetencyLevel"
    BLOOMS_LEVEL = "BloomsLevel"
    ASSESSMENT_TYPE = "AssessmentType"
    LEARNING_MODULE = "LearningModule"

    # 安全与质量
    CRITICAL_ACTION = "CriticalAction"
    SAFETY_CHECKPOINT = "SafetyCheckpoint"
    SYSTEM_FAILURE = "SystemFailure"
    QUALITY_METRIC = "QualityMetric"

    # 元数据
    CITATION = "Citation"
    EVIDENCE_SOURCE = "EvidenceSource"
    VERSION_INFO = "VersionInfo"


class RelationshipType(Enum):
    """关系类型枚举"""
    # 医学语义关系
    CAUSES = "CAUSES"
    MANIFESTS_AS = "MANIFESTS_AS"
    DIAGNOSED_BY = "DIAGNOSED_BY"
    TREATS = "TREATS"
    CONTRAINDICATED_IN = "CONTRAINDICATED_IN"
    HAS_ADVERSE_EFFECT = "HAS_ADVERSE_EFFECT"
    HAS_DIFFERENTIAL_DX = "HAS_DIFFERENTIAL_DX"
    REQUIRES_MONITORING = "REQUIRES_MONITORING"
    LOCATED_IN = "LOCATED_IN"
    PART_OF = "PART_OF"
    ASSOCIATED_WITH = "ASSOCIATED_WITH"
    PREVENTS = "PREVENTS"

    # 教育逻辑关系
    TESTED_IN_STEP = "TESTED_IN_STEP"
    MAPS_TO_EPA = "MAPS_TO_EPA"
    HAS_PREREQUISITE_KNOWLEDGE = "HAS_PREREQUISITE_KNOWLEDGE"
    HAS_PREREQUISITE_SKILL = "HAS_PREREQUISITE_SKILL"
    REQUIRES_BLOOMS_LEVEL = "REQUIRES_BLOOMS_LEVEL"
    COVERED_IN_MODULE = "COVERED_IN_MODULE"
    ASSESSED_BY = "ASSESSED_BY"
    ALIGNS_TO_OBJECTIVE = "ALIGNS_TO_OBJECTIVE"
    ENTRUSTABLE_AT_LEVEL = "ENTRUSTABLE_AT_LEVEL"

    # 操作流程关系
    HAS_STEP = "HAS_STEP"
    NEXT_STEP = "NEXT_STEP"
    REQUIRES_EQUIPMENT = "REQUIRES_EQUIPMENT"
    HAS_CRITICAL_ACTION = "HAS_CRITICAL_ACTION"
    HAS_SAFETY_CHECK = "HAS_SAFETY_CHECK"
    PERFORMED_BY_ROLE = "PERFORMED_BY_ROLE"
    SUPERVISED_AT_LEVEL = "SUPERVISED_AT_LEVEL"
    HAS_COMPETENCY_THRESHOLD = "HAS_COMPETENCY_THRESHOLD"
    HAS_FAILURE_MODE = "HAS_FAILURE_MODE"

    # 证据与引用关系
    SUPPORTED_BY = "SUPPORTED_BY"
    BASED_ON_GUIDELINE = "BASED_ON_GUIDELINE"
    EVIDENCE_LEVEL = "EVIDENCE_LEVEL"
    VERSION_OF = "VERSION_OF"

    # 组织与分类关系
    BELONGS_TO_SYSTEM = "BELONGS_TO_SYSTEM"
    SUBCLASS_OF = "SUBCLASS_OF"
    RELATED_TO = "RELATED_TO"
    REPLACES = "REPLACES"


@dataclass
class Node:
    """图节点定义"""
    node_type: NodeType
    name: str
    standard_code: Optional[str] = None
    synonyms: List[str] = field(default_factory=list)
    properties: Dict[str, Any] = field(default_factory=dict)

    def to_cypher(self) -> str:
        """生成 Neo4j CREATE 语句"""
        props = {
            "name": self.name,
            "type": self.node_type.value,
        }
        if self.standard_code:
            props["standard_code"] = self.standard_code
        if self.synonyms:
            props["synonyms"] = self.synonyms
        props.update(self.properties)

        props_str = ", ".join(f"{k}: ${k}" for k in props.keys())
        return f"CREATE (n:{self.node_type.value} {{{props_str}}}) RETURN n"

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            "node_type": self.node_type.value,
            "name": self.name,
            "standard_code": self.standard_code,
            "synonyms": self.synonyms,
            "properties": self.properties
        }


@dataclass
class Relationship:
    """图关系定义"""
    relationship_type: RelationshipType
    source_name: str
    target_name: str
    confidence: Optional[float] = None
    properties: Dict[str, Any] = field(default_factory=dict)

    def to_cypher(self) -> str:
        """生成 Neo4j CREATE 语句"""
        props = {}
        if self.confidence:
            props["confidence"] = self.confidence
        props.update(self.properties)

        if props:
            props_str = " ".join(f"{k}: ${k}" for k in props.keys())
            return f"MATCH (s), (t) WHERE s.name = $source AND t.name = $target CREATE (s)-[r:{self.relationship_type.value} {props_str}]->(t) RETURN r"
        else:
            return f"MATCH (s), (t) WHERE s.name = $source AND t.name = $target CREATE (s)-[r:{self.relationship_type.value}]->(t) RETURN r"

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            "relationship_type": self.relationship_type.value,
            "source": self.source_name,
            "target": self.target_name,
            "confidence": self.confidence,
            "properties": self.properties
        }


@dataclass
class KnowledgeGraphSchema:
    """知识图谱 Schema 定义"""

    # Neo4j 索引定义
    @staticmethod
    def get_indexes() -> List[str]:
        """获取所有需要的索引"""
        return [
            # 节点唯一性约束
            "CREATE CONSTRAINT disease_entity_name IF NOT EXISTS FOR (n:DiseaseEntity) REQUIRE n.name IS UNIQUE",
            "CREATE CONSTRAINT pathophysiology_name IF NOT EXISTS FOR (n:Pathophysiology) REQUIRE n.name IS UNIQUE",
            "CREATE CONSTRAINT anatomical_structure_name IF NOT EXISTS FOR (n:AnatomicalStructure) REQUIRE n.name IS UNIQUE",
            "CREATE CONSTRAINT clinical_finding_name IF NOT EXISTS FOR (n:ClinicalFinding) REQUIRE n.name IS UNIQUE",
            "CREATE CONSTRAINT therapeutic_intervention_name IF NOT EXISTS FOR (n:TherapeuticIntervention) REQUIRE n.name IS UNIQUE",
            "CREATE CONSTRAINT diagnostic_procedure_name IF NOT EXISTS FOR (n:DiagnosticProcedure) REQUIRE n.name IS UNIQUE",
            "CREATE CONSTRAINT clinical_procedure_name IF NOT EXISTS FOR (n:ClinicalProcedure) REQUIRE n.name IS UNIQUE",
            "CREATE CONSTRAINT epa_milestone_number IF NOT EXISTS FOR (n:EPAMilestone) REQUIRE n.epa_number IS UNIQUE",
            "CREATE CONSTRAINT usMLE_content_area_name IF NOT EXISTS FOR (n:USMLEContentArea) REQUIRE n.name IS UNIQUE",
            "CREATE CONSTRAINT citation_id IF NOT EXISTS FOR (n:Citation) REQUIRE n.paragraph_id IS UNIQUE",

            # 标准编码索引
            "CREATE CONSTRAINT disease_entity_standard_code IF NOT EXISTS FOR (n:DiseaseEntity) REQUIRE n.standard_code IS UNIQUE",
            "CREATE CONSTRAINT anatomical_structure_standard_code IF NOT EXISTS FOR (n:AnatomicalStructure) REQUIRE n.standard_code IS UNIQUE",

            # 常用查询索引
            "CREATE INDEX clinical_finding_type IF NOT EXISTS FOR (n:ClinicalFinding) ON (n.finding_type)",
            "CREATE INDEX disease_system IF NOT EXISTS FOR (n:DiseaseEntity) ON (n.system)",
            "CREATE INDEX epa_number IF NOT EXISTS FOR (n:EPAMilestone) ON (n.epa_number)",
        ]

    @staticmethod
    def get_full_text_indexes() -> List[str]:
        """获取全文索引"""
        return [
            "CREATE FULLTEXT INDEX entityNames IF NOT EXISTS FOR (n) ON EACH [n.name]",
            "CREATE FULLTEXT INDEX entitySynonyms IF NOT EXISTS FOR (n) ON EACH [n.synonyms]",
        ]

    @staticmethod
    def get_common_queries() -> Dict[str, str]:
        """获取常用查询模板"""
        return {
            # 查找疾病的完整知识路径
            "disease_knowledge_path": """
                MATCH path = (d:DiseaseEntity {name: $disease_name})-[*1..3]-(related)
                RETURN path
                LIMIT 50
            """,

            # 查找 EPA 相关的所有知识点
            "epa_related_knowledge": """
                MATCH (e:EPAMilestone {epa_number: $epa_number})<-[:MAPS_TO_EPA]-(knowledge)
                RETURN knowledge
                ORDER BY knowledge.name
            """,

            # 查找临床操作的完整步骤
            "procedure_steps": """
                MATCH (p:ClinicalProcedure {name: $procedure_name})
                MATCH (p)-[:HAS_STEP]->(step:StepInProcess)
                WITH p, step ORDER BY step.step_number
                MATCH (step)-[:NEXT_STEP*0..]->(next_step:StepInProcess)
                OPTIONAL MATCH (step)-[:REQUIRES_EQUIPMENT]->(equipment:MedicalEquipment)
                OPTIONAL MATCH (step)-[:HAS_CRITICAL_ACTION]->(critical:CriticalAction)
                OPTIONAL MATCH (step)-[:HAS_SAFETY_CHECK]->(safety:SafetyCheckpoint)
                RETURN step, next_step, equipment, critical, safety
            """,

            # 查找 USMLE 考点
            "usmle_content": """
                MATCH (u:USMLEContentArea {name: $content_area})
                MATCH (u)<-[:BELONGS_TO_SYSTEM|TESTED_IN_STEP*1..2]-(knowledge)
                RETURN knowledge, count(*) as frequency
                ORDER BY frequency DESC
                LIMIT 100
            """,

            # 学习路径推荐
            "learning_path": """
                MATCH (start:LearningObjective {name: $start_objective})
                MATCH path = (start)-[:HAS_PREREQUISITE_KNOWLEDGE*1..5]->(advanced:LearningObjective)
                RETURN path
            """,

            # 胜任力追踪
            "competency_tracking": """
                MATCH (student:Student {id: $student_id})-[:HAS_COMPETENCY]->(c:CompetencyLevel)
                MATCH (c)<-[:ENTRUSTABLE_AT_LEVEL]-(epa:EPAMilestone)
                OPTIONAL MATCH (epa)<-[:MAPS_TO_EPA]-(knowledge)
                RETURN epa, c, knowledge
            """,

            # 鉴别诊断推理
            "differential_diagnosis": """
                MATCH (finding:ClinicalFinding {name: $symptom})
                MATCH (finding)-[:HAS_DIFFERENTIAL_DX]->(disease:DiseaseEntity)
                OPTIONAL MATCH (disease)-[:MANIFESTS_AS]->(other_findings:ClinicalFinding)
                RETURN disease, other_findings
            """,

            # 治疗推荐
            "treatment_recommendation": """
                MATCH (disease:DiseaseEntity {name: $disease_name})
                MATCH (treatment:TherapeuticIntervention)-[:TREATS]->(disease)
                OPTIONAL MATCH (treatment)-[:HAS_ADVERSE_EFFECT]->(adverse:AdverseEffect)
                OPTIONAL MATCH (patient_contraindication:Contraindication)-[:CONTRAINDICATED_IN]->(treatment)
                RETURN treatment, adverse, patient_contraindications
            """
        }


# JSON Schema 用于 LLM 输出验证
KNOWLEDGE_EXTRACTION_SCHEMA = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "医学教育知识图谱抽取结果",
    "type": "object",
    "properties": {
        "entities": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "type": {
                        "type": "string",
                        "enum": [
                            "DiseaseEntity", "Pathophysiology", "AnatomicalStructure",
                            "ClinicalFinding", "TherapeuticIntervention", "DiagnosticProcedure",
                            "ClinicalProcedure", "StepInProcess", "MedicalEquipment",
                            "RiskFactor", "Contraindication", "AdverseEffect"
                        ]
                    },
                    "standard_code": {"type": "string"},
                    "synonyms": {"type": "array", "items": {"type": "string"}}
                },
                "required": ["name", "type"]
            }
        },
        "medical_relations": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "source": {"type": "string"},
                    "target": {"type": "string"},
                    "type": {
                        "type": "string",
                        "enum": [
                            "CAUSES", "MANIFESTS_AS", "DIAGNOSED_BY", "TREATS",
                            "CONTRAINDICATED_IN", "HAS_ADVERSE_EFFECT", "HAS_DIFFERENTIAL_DX",
                            "REQUIRES_MONITORING", "LOCATED_IN", "PART_OF",
                            "ASSOCIATED_WITH", "PREVENTS"
                        ]
                    },
                    "confidence": {"type": "number", "minimum": 0, "maximum": 1}
                },
                "required": ["source", "target", "type", "confidence"]
            }
        },
        "procedure_relations": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "source": {"type": "string"},
                    "target": {"type": "string"},
                    "type": {
                        "type": "string",
                        "enum": [
                            "HAS_STEP", "NEXT_STEP", "REQUIRES_EQUIPMENT",
                            "HAS_CRITICAL_ACTION", "HAS_SAFETY_CHECK"
                        ]
                    },
                    "step_order": {"type": "integer"},
                    "confidence": {"type": "number", "minimum": 0, "maximum": 1}
                },
                "required": ["source", "target", "type", "confidence"]
            }
        },
        "educational_metadata": {
            "type": "object",
            "properties": {
                "usmle_step_relevance": {
                    "type": "array",
                    "items": {
                        "type": "string",
                        "enum": ["Step1", "Step2CK", "Step2CS", "Step3", "None"]
                    }
                },
                "usmle_content_area": {"type": "string"},
                "epa_mapping": {
                    "type": "array",
                    "items": {
                        "type": "string",
                        "enum": [
                            "EPA1", "EPA2", "EPA3", "EPA4", "EPA5", "EPA6", "EPA7",
                            "EPA8", "EPA9", "EPA10", "EPA11", "EPA12", "EPA13"
                        ]
                    }
                },
                "blooms_level": {
                    "type": "string",
                    "enum": ["Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"]
                },
                "competency_level": {
                    "type": "string",
                    "enum": ["Novice", "Advanced Beginner", "Competent", "Proficient", "Expert"]
                },
                "assessment_type": {
                    "type": "array",
                    "items": {
                        "type": "string",
                        "enum": ["MCQ", "OSCE", "Case", "Written", "Oral", "None"]
                    }
                }
            }
        },
        "safety_attributes": {
            "type": "object",
            "properties": {
                "is_critical_action": {"type": "boolean"},
                "safety_checkpoint": {"type": "string"},
                "failure_mode": {"type": "string"},
                "contraindications": {"type": "array", "items": {"type": "string"}}
            }
        },
        "citation": {
            "type": "object",
            "properties": {
                "textbook": {"type": "string"},
                "edition": {"type": "string"},
                "chapter": {"type": "string"},
                "section": {"type": "string"},
                "page": {"type": "string"},
                "paragraph_id": {"type": "string"},
                "extraction_date": {"type": "string", "format": "date"}
            },
            "required": ["textbook", "chapter", "extraction_date"]
        }
    },
    "required": ["entities", "medical_relations", "educational_metadata", "citation"]
}
