"""
知识抽取 Agent
从医学文本中抽取结构化知识
"""

import json
import re
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, field
import logging

try:
    from ..extraction.prompt_templates import (
        build_knowledge_extraction_prompt,
        KNOWLEDGE_EXTRACTION_PROMPT
    )
    from ..graph.schema import (
        Node, Relationship, NodeType, RelationshipType,
        KNOWLEDGE_EXTRACTION_SCHEMA
    )
    KNOWLEDGE_EXTRACTION_SCHEMA = KNOWLEDGE_EXTRACTION_SCHEMA
except ImportError:
    from extraction.prompt_templates import (
        build_knowledge_extraction_prompt,
        KNOWLEDGE_EXTRACTION_PROMPT
    )
    from graph.schema import (
        Node, Relationship, NodeType, RelationshipType,
        KNOWLEDGE_EXTRACTION_SCHEMA
    )

logger = logging.getLogger(__name__)


@dataclass
class ExtractionOutput:
    """抽取输出"""
    entities: List[Dict[str, Any]] = field(default_factory=list)
    medical_relations: List[Dict[str, Any]] = field(default_factory=list)
    procedure_relations: List[Dict[str, Any]] = field(default_factory=list)
    educational_metadata: Dict[str, Any] = field(default_factory=dict)
    safety_attributes: Dict[str, Any] = field(default_factory=dict)
    citation: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "entities": self.entities,
            "medical_relations": self.medical_relations,
            "procedure_relations": self.procedure_relations,
            "educational_metadata": self.educational_metadata,
            "safety_attributes": self.safety_attributes,
            "citation": self.citation
        }


class ExtractorAgent:
    """
    知识抽取 Agent

    负责：
    1. 调用 LLM 进行知识抽取
    2. 验证 JSON 输出
    3. 转换为图节点和关系
    """

    def __init__(
        self,
        llm_client: Any,
        schema: Dict[str, Any] = None,
        confidence_threshold: float = 0.7
    ):
        """
        Args:
            llm_client: LLM 客户端（如 Anthropic 的 Claude 客户端）
            schema: JSON Schema 用于验证
            confidence_threshold: 关系置信度阈值
        """
        self.llm_client = llm_client
        self.schema = schema or KNOWLEDGE_EXTRACTION_SCHEMA
        self.confidence_threshold = confidence_threshold

        # 实体类型映射
        self.entity_type_map = {
            "DiseaseEntity": NodeType.DISEASE_ENTITY,
            "Pathophysiology": NodeType.PATHOPHYSIOLOGY,
            "AnatomicalStructure": NodeType.ANATOMICAL_STRUCTURE,
            "ClinicalFinding": NodeType.CLINICAL_FINDING,
            "TherapeuticIntervention": NodeType.THERAPEUTIC_INTERVENTION,
            "DiagnosticProcedure": NodeType.DIAGNOSTIC_PROCEDURE,
            "ClinicalProcedure": NodeType.CLINICAL_PROCEDURE,
            "StepInProcess": NodeType.STEP_IN_PROCESS,
            "MedicalEquipment": NodeType.MEDICAL_EQUIPMENT,
            "RiskFactor": NodeType.RISK_FACTOR,
            "Contraindication": NodeType.CONTRAINDICATION,
            "AdverseEffect": NodeType.ADVERSE_EFFECT
        }

        # 医学关系类型映射
        self.medical_relation_type_map = {
            "CAUSES": RelationshipType.CAUSES,
            "MANIFESTS_AS": RelationshipType.MANIFESTS_AS,
            "DIAGNOSED_BY": RelationshipType.DIAGNOSED_BY,
            "TREATS": RelationshipType.TREATS,
            "CONTRAINDICATED_IN": RelationshipType.CONTRAINDICATED_IN,
            "HAS_ADVERSE_EFFECT": RelationshipType.HAS_ADVERSE_EFFECT,
            "HAS_DIFFERENTIAL_DX": RelationshipType.HAS_DIFFERENTIAL_DX,
            "REQUIRES_MONITORING": RelationshipType.REQUIRES_MONITORING,
            "LOCATED_IN": RelationshipType.LOCATED_IN,
            "PART_OF": RelationshipType.PART_OF,
            "ASSOCIATED_WITH": RelationshipType.ASSOCIATED_WITH,
            "PREVENTS": RelationshipType.PREVENTS
        }

        # 操作关系类型映射
        self.procedure_relation_type_map = {
            "HAS_STEP": RelationshipType.HAS_STEP,
            "NEXT_STEP": RelationshipType.NEXT_STEP,
            "REQUIRES_EQUIPMENT": RelationshipType.REQUIRES_EQUIPMENT,
            "HAS_CRITICAL_ACTION": RelationshipType.HAS_CRITICAL_ACTION,
            "HAS_SAFETY_CHECK": RelationshipType.HAS_SAFETY_CHECK
        }

    async def extract(self, chunk: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        从文本分块中抽取知识

        Args:
            chunk: 文本分块，包含 content 和 metadata

        Returns:
            抽取结果字典
        """
        text = chunk.get("content", "")
        metadata = chunk.get("metadata", {})

        if not text.strip():
            logger.warning("Empty text chunk, skipping extraction")
            return None

        try:
            # 构建 Prompt
            prompt_data = build_knowledge_extraction_prompt(
                text_chunk=text,
                metadata=metadata,
                schema=self.schema
            )

            # 调用 LLM
            response = await self._call_llm(prompt_data)

            # 解析 JSON 响应
            extracted_data = self._parse_llm_response(response)

            if not extracted_data:
                return None

            # 验证和过滤
            validated_data = self._validate_and_filter(extracted_data)

            return validated_data.to_dict()

        except Exception as e:
            logger.error(f"Extraction error: {str(e)}")
            raise

    async def _call_llm(self, prompt_data: Dict[str, str]) -> str:
        """
        调用 LLM

        Args:
            prompt_data: {"system": str, "user": str}

        Returns:
            LLM 响应文本
        """
        # TODO: 实现真实的 LLM 调用
        # 使用 Anthropic Claude API 示例：
        #
        # from anthropic import Anthropic
        # client = Anthropic()
        #
        # response = client.messages.create(
        #     model="claude-3-5-sonnet-20241022",
        #     max_tokens=4096,
        #     system=prompt_data["system"],
        #     messages=[{"role": "user", "content": prompt_data["user"]}]
        # )
        #
        # return response.content[0].text

        # 模拟响应（用于测试）
        return self._mock_llm_response(prompt_data)

    def _mock_llm_response(self, prompt_data: Dict[str, str]) -> str:
        """
        模拟 LLM 响应（用于测试）

        TODO: 删除此方法，使用真实的 LLM 调用
        """
        # 这是一个示例响应，实际使用时需要真实的 LLM
        return json.dumps({
            "entities": [
                {
                    "name": "Essential Hypertension",
                    "type": "DiseaseEntity",
                    "standard_code": "ICD-10:I10",
                    "synonyms": ["Primary hypertension", "High blood pressure"]
                },
                {
                    "name": "Left ventricular hypertrophy",
                    "type": "Pathophysiology",
                    "synonyms": ["LVH"]
                }
            ],
            "medical_relations": [
                {
                    "source": "Essential Hypertension",
                    "target": "Left ventricular hypertrophy",
                    "type": "CAUSES",
                    "confidence": 0.92
                }
            ],
            "procedure_relations": [],
            "educational_metadata": {
                "usmle_step_relevance": ["Step1", "Step2CK", "Step3"],
                "usmle_content_area": "Cardiovascular System > Pathology",
                "epa_mapping": ["EPA3", "EPA4"],
                "blooms_level": "Analyze",
                "competency_level": "Competent",
                "assessment_type": ["MCQ", "Case"]
            },
            "safety_attributes": {
                "is_critical_action": False,
                "safety_checkpoint": None,
                "failure_mode": None,
                "contraindications": []
            },
            "citation": {
                "textbook": "Harrison's Principles of Internal Medicine",
                "edition": "21st Edition",
                "chapter": "Chapter 298",
                "section": "Hypertension",
                "page": "pp. 2145-2150",
                "paragraph_id": "P298-003",
                "extraction_date": "2026-05-02"
            }
        })

    def _parse_llm_response(self, response: str) -> Optional[ExtractionOutput]:
        """
        解析 LLM JSON 响应

        Args:
            response: LLM 响应文本

        Returns:
            ExtractionOutput 对象
        """
        try:
            # 尝试提取 JSON（可能包含在代码块中）
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                json_str = json_match.group(0)
            else:
                json_str = response

            data = json.loads(json_str)

            return ExtractionOutput(
                entities=data.get("entities", []),
                medical_relations=data.get("medical_relations", []),
                procedure_relations=data.get("procedure_relations", []),
                educational_metadata=data.get("educational_metadata", {}),
                safety_attributes=data.get("safety_attributes", {}),
                citation=data.get("citation", {})
            )

        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON response: {str(e)}")
            logger.error(f"Response: {response[:500]}...")
            return None

    def _validate_and_filter(self, data: ExtractionOutput) -> ExtractionOutput:
        """
        验证和过滤抽取结果

        Args:
            data: 原始抽取数据

        Returns:
            验证后的数据
        """
        # 过滤低置信度的关系
        data.medical_relations = [
            r for r in data.medical_relations
            if r.get("confidence", 0) >= self.confidence_threshold
        ]

        data.procedure_relations = [
            r for r in data.procedure_relations
            if r.get("confidence", 0) >= self.confidence_threshold
        ]

        # 验证必填字段
        data.entities = [
            e for e in data.entities
            if "name" in e and "type" in e
        ]

        return data

    def convert_to_graph_elements(
        self,
        data: Dict[str, Any]
    ) -> Tuple[List[Node], List[Relationship]]:
        """
        将抽取数据转换为图节点和关系

        Args:
            data: 抽取结果字典

        Returns:
            (nodes, relationships) 列表
        """
        nodes = []
        relationships = []

        # 创建实体节点
        for entity in data.get("entities", []):
            node_type = self.entity_type_map.get(entity.get("type"))
            if not node_type:
                logger.warning(f"Unknown entity type: {entity.get('type')}")
                continue

            node = Node(
                node_type=node_type,
                name=entity["name"],
                standard_code=entity.get("standard_code"),
                synonyms=entity.get("synonyms", []),
                properties=entity.get("properties", {})
            )
            nodes.append(node)

        # 创建医学关系
        for relation in data.get("medical_relations", []):
            rel_type = self.medical_relation_type_map.get(relation.get("type"))
            if not rel_type:
                continue

            relationship = Relationship(
                relationship_type=rel_type,
                source_name=relation["source"],
                target_name=relation["target"],
                confidence=relation.get("confidence"),
                properties=relation.get("properties", {})
            )
            relationships.append(relationship)

        # 创建操作关系
        for relation in data.get("procedure_relations", []):
            rel_type = self.procedure_relation_type_map.get(relation.get("type"))
            if not rel_type:
                continue

            relationship = Relationship(
                relationship_type=rel_type,
                source_name=relation["source"],
                target_name=relation["target"],
                confidence=relation.get("confidence"),
                properties={
                    "step_order": relation.get("step_order"),
                    **relation.get("properties", {})
                }
            )
            relationships.append(relationship)

        return nodes, relationships

    def get_extraction_stats(self) -> Dict[str, Any]:
        """获取抽取统计信息"""
        return {
            "entity_types": list(self.entity_type_map.keys()),
            "medical_relation_types": list(self.medical_relation_type_map.keys()),
            "procedure_relation_types": list(self.procedure_relation_type_map.keys()),
            "confidence_threshold": self.confidence_threshold
        }
