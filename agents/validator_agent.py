"""
质量验证 Agent
验证抽取知识的质量
"""

import json
import re
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)


@dataclass
class ValidationResult:
    """验证结果"""
    entity_validations: List[Dict[str, Any]] = field(default_factory=list)
    relationship_validations: List[Dict[str, Any]] = field(default_factory=list)
    overall_quality_score: float = 0.0
    recommendations: List[str] = field(default_factory=list)
    needs_human_review: bool = False
    issues: List[Dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "entity_validations": self.entity_validations,
            "relationship_validations": self.relationship_validations,
            "overall_quality_score": self.overall_quality_score,
            "recommendations": self.recommendations,
            "needs_human_review": self.needs_human_review,
            "issues": self.issues
        }


class ValidatorAgent:
    """
    质量验证 Agent

    负责：
    1. 验证实体抽取准确性
    2. 验证关系正确性
    3. 检查教育元数据合理性
    4. 识别潜在错误
    5. 计算质量分数
    """

    def __init__(
        self,
        llm_client: Any = None,
        quality_threshold: float = 0.7,
        strict_mode: bool = False
    ):
        """
        Args:
            llm_client: LLM 客户端（可选，用于复杂验证）
            quality_threshold: 质量阈值
            strict_mode: 严格模式（更严格的验证）
        """
        self.llm_client = llm_client
        self.quality_threshold = quality_threshold
        self.strict_mode = strict_mode

        # 实体类型定义
        self.valid_entity_types = [
            "DiseaseEntity", "Pathophysiology", "AnatomicalStructure",
            "ClinicalFinding", "TherapeuticIntervention", "DiagnosticProcedure",
            "ClinicalProcedure", "StepInProcess", "MedicalEquipment",
            "RiskFactor", "Contraindication", "AdverseEffect"
        ]

        # 医学关系定义
        self.valid_medical_relations = [
            "CAUSES", "MANIFESTS_AS", "DIAGNOSED_BY", "TREATS",
            "CONTRAINDICATED_IN", "HAS_ADVERSE_EFFECT", "HAS_DIFFERENTIAL_DX",
            "REQUIRES_MONITORING", "LOCATED_IN", "PART_OF",
            "ASSOCIATED_WITH", "PREVENTS"
        ]

        # 教育元数据有效值
        self.valid_usmle_steps = ["Step1", "Step2CK", "Step2CS", "Step3", "None"]
        self.valid_blooms_levels = [
            "Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"
        ]
        self.valid_competency_levels = [
            "Novice", "Advanced Beginner", "Competent", "Proficient", "Expert"
        ]
        self.valid_epas = [f"EPA{i}" for i in range(1, 14)]
        self.valid_assessment_types = ["MCQ", "OSCE", "Case", "Written", "Oral", "None"]

    async def validate(
        self,
        chunk: Dict[str, Any],
        extraction_result: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        验证抽取结果

        Args:
            chunk: 原始文本分块
            extraction_result: 抽取结果

        Returns:
            验证结果字典
        """
        validation = ValidationResult()

        # 1. 基础验证
        base_validation = self._base_validation(extraction_result)
        validation.issues.extend(base_validation.get("issues", []))

        # 2. 实体验证
        entity_validation = self._validate_entities(
            chunk.get("content", ""),
            extraction_result.get("entities", [])
        )
        validation.entity_validations = entity_validation

        # 3. 关系验证
        relation_validation = self._validate_relationships(
            chunk.get("content", ""),
            extraction_result.get("medical_relations", []),
            extraction_result.get("procedure_relations", [])
        )
        validation.relationship_validations = relation_validation

        # 4. 教育元数据验证
        meta_validation = self._validate_educational_metadata(
            extraction_result.get("educational_metadata", {})
        )
        validation.recommendations.extend(meta_validation.get("recommendations", []))

        # 5. 安全属性验证
        safety_validation = self._validate_safety_attributes(
            extraction_result.get("safety_attributes", {})
        )
        validation.issues.extend(safety_validation.get("issues", []))

        # 6. 计算总体质量分数
        validation.overall_quality_score = self._calculate_quality_score(
            entity_validation,
            relation_validation,
            meta_validation
        )

        # 7. 判断是否需要人工审核
        validation.needs_human_review = self._determine_human_review(
            validation
        )

        return validation.to_dict()

    def _base_validation(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """基础验证"""
        issues = []

        # 检查必填字段
        if not data.get("entities"):
            issues.append({
                "type": "missing_entities",
                "severity": "error",
                "message": "No entities extracted"
            })

        if not data.get("medical_relations") and not data.get("procedure_relations"):
            issues.append({
                "type": "missing_relations",
                "severity": "warning",
                "message": "No relations extracted"
            })

        # 检查引用信息
        citation = data.get("citation", {})
        if not citation.get("textbook"):
            issues.append({
                "type": "missing_citation",
                "severity": "error",
                "message": "Missing textbook citation"
            })

        if not citation.get("chapter"):
            issues.append({
                "type": "missing_citation",
                "severity": "warning",
                "message": "Missing chapter information"
            })

        return {"issues": issues}

    def _validate_entities(
        self,
        text: str,
        entities: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """验证实体"""
        validations = []

        for entity in entities:
            validation = {
                "entity_name": entity.get("name"),
                "entity_type": entity.get("type"),
                "verified": True,
                "confidence": 1.0,
                "evidence": None,
                "issues": []
            }

            # 验证实体类型
            if entity.get("type") not in self.valid_entity_types:
                validation["verified"] = False
                validation["issues"].append({
                    "type": "invalid_entity_type",
                    "message": f"Invalid entity type: {entity.get('type')}"
                })

            # 验证实体名称存在
            if not entity.get("name"):
                validation["verified"] = False
                validation["issues"].append({
                    "type": "missing_entity_name",
                    "message": "Entity name is missing"
                })

            # 检查实体是否在原文中出现（简单匹配）
            entity_name = entity.get("name", "")
            if entity_name and entity_name.lower() not in text.lower():
                # 可能是同义词或相关概念
                validation["confidence"] = 0.7
                validation["evidence"] = "Entity not directly found in text (may be inferred)"

            # 验证标准编码格式（如存在）
            standard_code = entity.get("standard_code", "")
            if standard_code:
                if not self._validate_standard_code(standard_code):
                    validation["issues"].append({
                        "type": "invalid_standard_code",
                        "message": f"Invalid standard code format: {standard_code}"
                    })

            validations.append(validation)

        return validations

    def _validate_relationships(
        self,
        text: str,
        medical_relations: List[Dict[str, Any]],
        procedure_relations: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """验证关系"""
        validations = []

        # 验证医学关系
        for relation in medical_relations:
            validation = {
                "source": relation.get("source"),
                "target": relation.get("target"),
                "relationship_type": relation.get("type"),
                "verified": True,
                "confidence": relation.get("confidence", 0.5)
            }

            # 验证关系类型
            if relation.get("type") not in self.valid_medical_relations:
                validation["verified"] = False
                validation["confidence"] = 0.0

            # 验证置信度
            if relation.get("confidence", 0) < 0.7:
                validation["confidence"] = relation.get("confidence", 0) * 0.5

            validations.append(validation)

        # 验证操作关系
        for relation in procedure_relations:
            validation = {
                "source": relation.get("source"),
                "target": relation.get("target"),
                "relationship_type": relation.get("type"),
                "verified": True,
                "confidence": relation.get("confidence", 0.5)
            }

            validations.append(validation)

        return validations

    def _validate_educational_metadata(
        self,
        metadata: Dict[str, Any]
    ) -> Dict[str, Any]:
        """验证教育元数据"""
        recommendations = []

        # 验证 USMLE Step
        usmle_steps = metadata.get("usmle_step_relevance", [])
        for step in usmle_steps:
            if step not in self.valid_usmle_steps:
                recommendations.append(f"Invalid USMLE step: {step}")

        # 验证 Bloom's Level
        blooms_level = metadata.get("blooms_level")
        if blooms_level and blooms_level not in self.valid_blooms_levels:
            recommendations.append(f"Invalid Bloom's level: {blooms_level}")

        # 验证 Competency Level
        competency_level = metadata.get("competency_level")
        if competency_level and competency_level not in self.valid_competency_levels:
            recommendations.append(f"Invalid competency level: {competency_level}")

        # 验证 EPA 映射
        epa_mapping = metadata.get("epa_mapping", [])
        for epa in epa_mapping:
            if epa not in self.valid_epas:
                recommendations.append(f"Invalid EPA: {epa}")

        # 验证 Assessment Type
        assessment_types = metadata.get("assessment_type", [])
        for at in assessment_types:
            if at not in self.valid_assessment_types:
                recommendations.append(f"Invalid assessment type: {at}")

        # 检查元数据完整性
        if not usmle_steps:
            recommendations.append("Consider adding USMLE step relevance")

        if not epa_mapping:
            recommendations.append("Consider adding EPA mapping for better educational alignment")

        return {"recommendations": recommendations}

    def _validate_safety_attributes(
        self,
        safety: Dict[str, Any]
    ) -> Dict[str, Any]:
        """验证安全属性"""
        issues = []

        # 如果是关键动作，应该有安全检查点
        if safety.get("is_critical_action"):
            if not safety.get("safety_checkpoint"):
                issues.append({
                    "type": "missing_safety_checkpoint",
                    "severity": "warning",
                    "message": "Critical action without safety checkpoint"
                })

        # 检查禁忌症
        contraindications = safety.get("contraindications", [])
        if contraindications and not isinstance(contraindications, list):
            issues.append({
                "type": "invalid_contraindications",
                "severity": "error",
                "message": "Contraindications should be a list"
            })

        return {"issues": issues}

    def _calculate_quality_score(
        self,
        entity_validation: List[Dict[str, Any]],
        relation_validation: List[Dict[str, Any]],
        meta_validation: Dict[str, Any]
    ) -> float:
        """计算总体质量分数"""
        scores = []

        # 实体验证分数
        if entity_validation:
            entity_scores = [
                v.get("confidence", 0) for v in entity_validation
            ]
            scores.append(sum(entity_scores) / len(entity_scores))

        # 关系验证分数
        if relation_validation:
            relation_scores = [
                v.get("confidence", 0) for v in relation_validation
            ]
            scores.append(sum(relation_scores) / len(relation_scores))

        # 元数据完整性分数
        meta_score = 1.0
        if meta_validation.get("recommendations"):
            meta_score = max(0.5, 1.0 - len(meta_validation["recommendations"]) * 0.1)
        scores.append(meta_score)

        # 加权平均
        if not scores:
            return 0.0

        return sum(scores) / len(scores)

    def _determine_human_review(self, validation: ValidationResult) -> bool:
        """判断是否需要人工审核"""
        # 质量分数低于阈值
        if validation.overall_quality_score < self.quality_threshold:
            return True

        # 有严重问题
        for issue in validation.issues:
            if issue.get("severity") == "error":
                return True

        # 严格模式下，任何警告都需要审核
        if self.strict_mode:
            for issue in validation.issues:
                if issue.get("severity") in ["error", "warning"]:
                    return True

        return False

    def _validate_standard_code(self, code: str) -> bool:
        """验证标准编码格式"""
        # ICD-10 格式：I10-I99, E10-E14 等
        icd10_pattern = r'^[A-Z]\d{2}(-\d{2})?$'

        # SNOMED-CT 格式：纯数字
        snomed_pattern = r'^\d{9,}$'

        # FMA 格式：FMA:\d+
        fma_pattern = r'^FMA:\d+$'

        if re.match(icd10_pattern, code):
            return True
        if re.match(snomed_pattern, code):
            return True
        if re.match(fma_pattern, code):
            return True

        return False
