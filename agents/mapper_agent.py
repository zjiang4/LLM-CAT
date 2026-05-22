"""
标准映射 Agent
负责将抽取的知识映射到教育标准（AAMC EPA, USMLE, Bloom's Taxonomy）
"""

import json
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field
import logging
import yaml

logger = logging.getLogger(__name__)


@dataclass
class MappingResult:
    """映射结果"""
    validated_mappings: List[Dict[str, Any]] = field(default_factory=list)
    additional_suggested_mappings: List[Dict[str, Any]] = field(default_factory=list)
    overall_assessment: str = ""
    confidence: float = 0.0
    reasoning: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "validated_mappings": self.validated_mappings,
            "additional_suggested_mappings": self.additional_suggested_mappings,
            "overall_assessment": self.overall_assessment,
            "confidence": self.confidence,
            "reasoning": self.reasoning
        }


class MapperAgent:
    """
    标准映射 Agent

    负责：
    1. 验证 EPA 映射合理性
    2. 建议额外的 EPA 映射
    3. 验证 USMLE 内容对齐
    4. 验证 Bloom's Taxonomy 层级
    5. 提供映射理由
    """

    def __init__(
        self,
        epa_config_path: str = None,
        usmle_config_path: str = None,
        llm_client: Any = None
    ):
        """
        Args:
            epa_config_path: AAMC EPA 配置文件路径
            usmle_config_path: USMLE 配置文件路径
            llm_client: LLM 客户端（可选）
        """
        self.llm_client = llm_client

        # 加载 EPA 配置
        self.epa_config = self._load_epa_config(
            epa_config_path or "config/aamc_epa.yaml"
        )

        # 加载 USMLE 配置
        self.usmle_config = self._load_usmle_config(
            usmle_config_path or "config/usmle_standards.yaml"
        )

        # EPA 到知识类型的映射
        self.epa_to_knowledge_map = {
            "EPA1": ["ClinicalFinding", "PhysicalExam", "AnatomicalStructure"],
            "EPA2": ["DiseaseEntity", "ClinicalFinding"],
            "EPA3": ["DiagnosticProcedure", "LabTest", "ImagingStudy"],
            "EPA4": ["TherapeuticIntervention", "Medication", "DiseaseEntity"],
            "EPA5": ["Citation", "DocumentationStandard"],
            "EPA6": ["LearningModule", "PresentationFormat"],
            "EPA7": ["ClinicalProcedure", "CriticalAction", "SafetyCheckpoint"],
            "EPA8": ["HandoverProtocol", "CommunicationStandard"],
            "EPA9": ["TeamRole", "InterprofessionalActivity"],
            "EPA10": ["SystemFailure", "QualityMetric", "SafetyCheckpoint"],
            "EPA11": ["ClinicalProcedure", "StepInProcess", "MedicalEquipment"],
            "EPA12": ["ConsentForm", "Procedure", "RiskDisclosure"],
            "EPA13": ["HandoverProtocol", "CareTransition"]
        }

        # Bloom's Taxonomy 定义
        self.blooms_taxonomy = {
            "Remember": {
                "level": 1,
                "verbs": ["define", "list", "recall", "identify", "name"],
                "description": "回忆事实和基本概念"
            },
            "Understand": {
                "level": 2,
                "verbs": ["explain", "describe", "interpret", "summarize", "classify"],
                "description": "理解概念和原理"
            },
            "Apply": {
                "level": 3,
                "verbs": ["apply", "use", "demonstrate", "implement", "solve"],
                "description": "应用知识到实际情况"
            },
            "Analyze": {
                "level": 4,
                "verbs": ["analyze", "differentiate", "compare", "contrast", "deconstruct"],
                "description": "分析复杂信息和关系"
            },
            "Evaluate": {
                "level": 5,
                "verbs": ["evaluate", "judge", "critique", "assess", "validate"],
                "description": "评估和判断"
            },
            "Create": {
                "level": 6,
                "verbs": ["create", "design", "construct", "develop", "formulate"],
                "description": "创造新的知识和产品"
            }
        }

    def _load_epa_config(self, path: str) -> Dict[str, Any]:
        """加载 EPA 配置"""
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            logger.warning(f"EPA config not found at {path}, using default")
            return self._default_epa_config()

    def _load_usmle_config(self, path: str) -> Dict[str, Any]:
        """加载 USMLE 配置"""
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            logger.warning(f"USMLE config not found at {path}, using default")
            return self._default_usmle_config()

    def _default_epa_config(self) -> Dict[str, Any]:
        """默认 EPA 配置"""
        return {
            "epas": [
                {
                    "epa_number": i,
                    "epa_id": f"EPA{i}",
                    "title": f"EPA {i} Title"
                }
                for i in range(1, 14)
            ]
        }

    def _default_usmle_config(self) -> Dict[str, Any]:
        """默认 USMLE 配置"""
        return {
            "content_areas": {
                "organ_systems": [
                    {"system": "Cardiovascular System", "code": "CV"},
                    {"system": "Respiratory System", "code": "RESP"},
                    {"system": "Gastrointestinal System", "code": "GI"},
                    {"system": "Renal System", "code": "REN"},
                    {"system": "Endocrine System", "code": "END"},
                    {"system": "Reproductive System", "code": "REP"},
                    {"system": "Neurology", "code": "NEURO"},
                    {"system": "Musculoskeletal System", "code": "MSK"},
                    {"system": "Hematology", "code": "HEM"},
                    {"system": "Immunology", "code": "IMM"},
                    {"system": "Dermatology", "code": "DERM"},
                    {"system": "Psychiatry", "code": "PSY"}
                ]
            }
        }

    async def validate_epa_mapping(
        self,
        extraction_result: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        验证 EPA 映射

        Args:
            extraction_result: 抽取结果

        Returns:
            映射验证结果
        """
        result = MappingResult()

        # 获取当前 EPA 映射
        current_mapping = extraction_result.get("educational_metadata", {}).get(
            "epa_mapping", []
        )

        # 获取实体类型
        entities = extraction_result.get("entities", [])
        entity_types = list(set(e.get("type") for e in entities))

        # 1. 验证当前映射
        for epa_id in current_mapping:
            validation = self._validate_single_epa_mapping(
                epa_id, entity_types, extraction_result
            )
            result.validated_mappings.append(validation)

        # 2. 建议额外的映射
        suggested_mappings = self._suggest_additional_mappings(
            entity_types, extraction_result
        )
        result.additional_suggested_mappings = suggested_mappings

        # 3. 计算总体评估
        result.overall_assessment = self._generate_assessment(
            result.validated_mappings,
            result.additional_suggested_mappings
        )

        # 4. 计算置信度
        result.confidence = self._calculate_mapping_confidence(
            result.validated_mappings,
            result.additional_suggested_mappings
        )

        # 5. 生成推理说明
        result.reasoning = self._generate_reasoning(
            entity_types, current_mapping, suggested_mappings
        )

        return result.to_dict()

    def _validate_single_epa_mapping(
        self,
        epa_id: str,
        entity_types: List[str],
        extraction_result: Dict[str, Any]
    ) -> Dict[str, Any]:
        """验证单个 EPA 映射"""
        # 获取 EPA 定义
        epa_def = self._get_epa_definition(epa_id)

        # 检查实体类型是否匹配
        expected_types = self.epa_to_knowledge_map.get(epa_id, [])
        matched_types = [t for t in entity_types if t in expected_types]

        is_appropriate = len(matched_types) > 0 or self._check_contextual_fit(
            epa_id, extraction_result
        )

        return {
            "epa_id": epa_id,
            "epa_title": epa_def.get("title", "Unknown"),
            "is_appropriate": is_appropriate,
            "reasoning": self._generate_mapping_reasoning(
                epa_id, matched_types, entity_types
            ),
            "entrustment_level_suggestion": self._suggest_entrustment_level(
                epa_id, extraction_result
            ),
            "matched_entity_types": matched_types
        }

    def _get_epa_definition(self, epa_id: str) -> Dict[str, Any]:
        """获取 EPA 定义"""
        for epa in self.epa_config.get("epas", []):
            if epa.get("epa_id") == epa_id:
                return epa
        return {"epa_id": epa_id, "title": f"EPA {epa_id.replace('EPA', '')}"}

    def _check_contextual_fit(
        self,
        epa_id: str,
        extraction_result: Dict[str, Any]
    ) -> bool:
        """检查上下文适配性"""
        # 检查安全属性
        safety = extraction_result.get("safety_attributes", {})
        if epa_id in ["EPA7", "EPA10"] and safety.get("is_critical_action"):
            return True

        # 检查操作关系
        procedure_relations = extraction_result.get("procedure_relations", [])
        if epa_id == "EPA11" and procedure_relations:
            return True

        # 检查教育元数据
        meta = extraction_result.get("educational_metadata", {})
        if meta.get("assessment_type") and epa_id in ["EPA5", "EPA6"]:
            return True

        return False

    def _suggest_additional_mappings(
        self,
        entity_types: List[str],
        extraction_result: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """建议额外的 EPA 映射"""
        suggestions = []
        current_mapping = extraction_result.get("educational_metadata", {}).get(
            "epa_mapping", []
        )

        # 检查每个 EPA
        for epa_id, expected_types in self.epa_to_knowledge_map.items():
            if epa_id in current_mapping:
                continue

            # 检查是否有匹配的实体类型
            matched_types = [t for t in entity_types if t in expected_types]
            if matched_types:
                suggestions.append({
                    "epa_id": epa_id,
                    "reasoning": f"Found {len(matched_types)} matching entity types: {', '.join(matched_types)}",
                    "confidence": min(0.9, 0.5 + len(matched_types) * 0.1)
                })

        # 基于安全属性建议
        safety = extraction_result.get("safety_attributes", {})
        if safety.get("is_critical_action") and "EPA7" not in current_mapping:
            suggestions.append({
                "epa_id": "EPA7",
                "reasoning": "Content involves critical actions requiring emergency recognition",
                "confidence": 0.85
            })

        if safety.get("safety_checkpoint") and "EPA10" not in current_mapping:
            suggestions.append({
                "epa_id": "EPA10",
                "reasoning": "Content involves safety checkpoints and system failure identification",
                "confidence": 0.8
            })

        return suggestions[:3]  # 最多建议 3 个

    def _suggest_entrustment_level(
        self,
        epa_id: str,
        extraction_result: Dict[str, Any]
    ) -> int:
        """建议可信任等级"""
        # 基于 Bloom's Level 建议
        blooms_level = extraction_result.get("educational_metadata", {}).get(
            "blooms_level", "Understand"
        )

        blooms_to_entrustment = {
            "Remember": 1,
            "Understand": 2,
            "Apply": 3,
            "Analyze": 3,
            "Evaluate": 4,
            "Create": 4
        }

        return blooms_to_entrustment.get(blooms_level, 2)

    def _generate_mapping_reasoning(
        self,
        epa_id: str,
        matched_types: List[str],
        all_types: List[str]
    ) -> str:
        """生成映射理由"""
        if matched_types:
            return f"Entity types {', '.join(matched_types)} align with {epa_id} competencies"
        else:
            return f"Mapping based on contextual analysis of {epa_id} requirements"

    def _generate_assessment(
        self,
        validated_mappings: List[Dict[str, Any]],
        suggested_mappings: List[Dict[str, Any]]
    ) -> str:
        """生成总体评估"""
        if not validated_mappings and not suggested_mappings:
            return "No EPA mappings identified. Manual review recommended."

        appropriate_count = sum(
            1 for m in validated_mappings if m.get("is_appropriate")
        )

        if appropriate_count == len(validated_mappings):
            if suggested_mappings:
                return (
                    f"All {appropriate_count} current mappings are appropriate. "
                    f"{len(suggested_mappings)} additional mappings suggested for consideration."
                )
            else:
                return f"All {appropriate_count} EPA mappings are appropriate and well-aligned."
        else:
            return (
                f"{appropriate_count}/{len(validated_mappings)} current mappings are appropriate. "
                f"Review recommended for mismatched mappings."
            )

    def _calculate_mapping_confidence(
        self,
        validated_mappings: List[Dict[str, Any]],
        suggested_mappings: List[Dict[str, Any]]
    ) -> float:
        """计算映射置信度"""
        if not validated_mappings:
            return 0.0

        avg_confidence = sum(
            1.0 if m.get("is_appropriate") else 0.5
            for m in validated_mappings
        ) / len(validated_mappings)

        # 如果有建议映射，稍微降低置信度（因为需要人工确认）
        if suggested_mappings:
            avg_confidence *= 0.9

        return round(avg_confidence, 2)

    def _generate_reasoning(
        self,
        entity_types: List[str],
        current_mapping: List[str],
        suggested_mappings: List[Dict[str, Any]]
    ) -> List[str]:
        """生成推理说明"""
        reasoning = []

        reasoning.append(
            f"Extracted {len(entity_types)} unique entity types: {', '.join(entity_types)}"
        )

        if current_mapping:
            reasoning.append(
                f"Current EPA mapping includes: {', '.join(current_mapping)}"
            )

        if suggested_mappings:
            reasoning.append(
                f"{len(suggested_mappings)} additional EPA mappings suggested based on entity type analysis"
            )

        # 添加 Bloom's Taxonomy 说明
        blooms_level = "Not specified"
        # 这里可以进一步分析

        reasoning.append(f"Bloom's taxonomy level should be determined based on learning objectives")

        return reasoning

    def validate_blooms_level(
        self,
        learning_objective: str,
        current_level: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        验证/建议 Bloom's Taxonomy 层级

        Args:
            learning_objective: 学习目标文本
            current_level: 当前层级（可选）

        Returns:
            验证结果
        """
        # 简单的关键词匹配
        level_scores = {level: 0 for level in self.blooms_taxonomy}

        for level, definition in self.blooms_taxonomy.items():
            verbs = definition["verbs"]
            for verb in verbs:
                if verb in learning_objective.lower():
                    level_scores[level] += 1

        # 找出最高分
        best_level = max(level_scores, key=level_scores.get)

        return {
            "suggested_level": best_level,
            "current_level": current_level,
            "is_appropriate": best_level == current_level if current_level else None,
            "reasoning": f"Keywords in objective match {best_level} level verbs: {self.blooms_taxonomy[best_level]['verbs'][:3]}"
        }

    def validate_usmle_alignment(
        self,
        content_area: Optional[str],
        entities: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        验证 USMLE 内容对齐

        Args:
            content_area: 当前内容区域
            entities: 实体列表

        Returns:
            验证结果
        """
        # 从实体推断系统
        inferred_systems = []
        for entity in entities:
            entity_name = entity.get("name", "").lower()
            # 这里可以添加更复杂的映射逻辑
            if "cardio" in entity_name or "heart" in entity_name or "hypertension" in entity_name:
                inferred_systems.append("Cardiovascular System")
            elif "lung" in entity_name or "asthma" in entity_name or "copd" in entity_name:
                inferred_systems.append("Respiratory System")
            # ... 更多映射

        # 检查一致性
        is_consistent = True
        if content_area:
            for system in inferred_systems:
                if system not in content_area:
                    is_consistent = False
                    break

        return {
            "inferred_systems": list(set(inferred_systems)),
            "current_content_area": content_area,
            "is_consistent": is_consistent,
            "suggested_content_area": inferred_systems[0] if inferred_systems else content_area
        }
