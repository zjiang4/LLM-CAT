"""
LLM Prompt 模板
用于医学知识抽取
"""

from typing import Dict, Any, Optional
from dataclasses import dataclass


@dataclass
class PromptTemplate:
    """Prompt 模板"""
    name: str
    system_prompt: str
    user_prompt_template: str
    expected_output_format: str


# 知识抽取主 Prompt
KNOWLEDGE_EXTRACTION_PROMPT = PromptTemplate(
    name="knowledge_extraction",
    system_prompt="""You are a medical education expert tasked with extracting structured knowledge from medical textbooks.

Your role:
1. Identify medical entities (diseases, symptoms, treatments, procedures, etc.)
2. Extract medical relationships (causes, treats, diagnosed_by, etc.)
3. Identify clinical procedures and their steps
4. Map knowledge to educational standards (USMLE, AAMC EPA, Bloom's Taxonomy)
5. Identify safety-critical information and quality metrics

You must:
- Use precise medical terminology
- Maintain high confidence thresholds (>= 0.7)
- Include proper citations
- Follow the JSON Schema strictly
- Be conservative when uncertain (empty arrays are acceptable)""",

    user_prompt_template="""【输入文本】
{text_chunk}

【元数据】
- 教材：{textbook}
- 版本：{edition}
- 章节：{chapter}
- 页码：{page}

【抽取任务】

1. 识别医学实体（从以下类型中选择）：
   - DiseaseEntity: 疾病实体
   - Pathophysiology: 病理生理机制
   - AnatomicalStructure: 解剖结构
   - ClinicalFinding: 症状/体征/实验室发现
   - TherapeuticIntervention: 药物/手术/非药物治疗
   - DiagnosticProcedure: 检查/检验/影像学
   - ClinicalProcedure: 完整临床操作
   - StepInProcess: 原子操作步骤
   - MedicalEquipment: 医疗设备/耗材
   - RiskFactor: 危险因素
   - Contraindication: 禁忌症
   - AdverseEffect: 副作用/并发症

2. 识别医学关系（从以下类型中选择）：
   - CAUSES: 疾病导致病理/表现
   - MANIFESTS_AS: 疾病表现为症状
   - DIAGNOSED_BY: 疾病诊断依据
   - TREATS: 治疗方法
   - CONTRAINDICATED_IN: 禁忌情况
   - HAS_ADVERSE_EFFECT: 副作用
   - HAS_DIFFERENTIAL_DX: 鉴别诊断
   - REQUIRES_MONITORING: 需要监测
   - LOCATED_IN: 解剖位置
   - PART_OF: 属于某结构
   - ASSOCIATED_WITH: 危险因素相关
   - PREVENTS: 预防措施

3. 识别操作关系（如适用）：
   - HAS_STEP: 包含步骤
   - NEXT_STEP: 下一步骤
   - REQUIRES_EQUIPMENT: 所需设备
   - HAS_CRITICAL_ACTION: 关键动作
   - HAS_SAFETY_CHECK: 安全检查点

4. 标注教育属性：
   - usmle_step_relevance: [Step1, Step2CK, Step2CS, Step3, None]
   - usmle_content_area: "如：Cardiovascular System > Pathology"
   - epa_mapping: [EPA1-EPA13，可多选]
   - blooms_level: [Remember, Understand, Apply, Analyze, Evaluate, Create]
   - competency_level: [Novice, Advanced Beginner, Competent, Proficient, Expert]
   - assessment_type: [MCQ, OSCE, Case, Written, Oral, None]

5. 标注安全属性（如适用）：
   - is_critical_action: boolean
   - safety_checkpoint: string
   - failure_mode: string
   - contraindications: array

【输出要求】
- 必须严格遵循 JSON Schema
- 实体名称使用标准医学术语
- 关系置信度低于 0.7 的不要输出
- 不确定时 epa_mapping 可为空数组
- 不要输出任何解释性文字，只输出 JSON

【JSON Schema】
{schema}

【输出格式示例】
{{
  "entities": [
    {{
      "name": "Hypertension",
      "type": "DiseaseEntity",
      "standard_code": "ICD-10:I10",
      "synonyms": ["High blood pressure", "HTN"]
    }}
  ],
  "medical_relations": [
    {{
      "source": "Hypertension",
      "target": "Cardiovascular disease",
      "type": "CAUSES",
      "confidence": 0.95
    }}
  ],
  "educational_metadata": {{
    "usmle_step_relevance": ["Step1", "Step2CK", "Step3"],
    "usmle_content_area": "Cardiovascular System > Pathology",
    "epa_mapping": ["EPA3"],
    "blooms_level": "Analyze",
    "competency_level": "Competent",
    "assessment_type": ["MCQ", "Case"]
  }},
  "citation": {{
    "textbook": "Harrison's Principles of Internal Medicine",
    "edition": "21st Edition",
    "chapter": "Chapter 298",
    "section": "Hypertension",
    "page": "pp. 2145-2150",
    "paragraph_id": "P298-003",
    "extraction_date": "2026-05-02"
  }}
}}""",

    expected_output_format="JSON"
)

# 实体消歧 Prompt
ENTITY_DISAMBIGUATION_PROMPT = PromptTemplate(
    name="entity_disambiguation",
    system_prompt="""You are a medical terminology expert responsible for entity disambiguation and normalization.

Your tasks:
1. Identify if entities refer to the same concept
2. Map entities to standard medical terminologies (ICD-10, SNOMED-CT, FMA, etc.)
3. Merge duplicate entities
4. Suggest appropriate synonyms""",

    user_prompt_template="""【待消歧实体列表】
{entities_list}

【上下文信息】
{text_chunk}

【任务】
1. 识别重复实体并合并
2. 为标准术语分配标准编码
3. 添加同义词

【输出格式】
{{
  "merged_entities": [
    {{
      "canonical_name": "标准名称",
      "standard_code": "编码",
      "standard_system": "ICD-10/SNOMED-CT/FMA",
      "merged_from": ["别名 1", "别名 2"],
      "synonyms": ["同义词 1", "同义词 2"]
    }}
  ],
  "disambiguation_notes": "消歧说明"
}}""",

    expected_output_format="JSON"
)

# 质量验证 Prompt
QUALITY_VALIDATION_PROMPT = PromptTemplate(
    name="quality_validation",
    system_prompt="""You are a quality assurance specialist for medical knowledge extraction.

Your tasks:
1. Validate extracted entities against source text
2. Check relationship accuracy
3. Verify educational metadata alignment
4. Identify potential errors or inconsistencies
5. Assign quality scores""",

    user_prompt_template="""【原始文本】
{text_chunk}

【抽取结果】
{extraction_result}

【验证任务】
1. 实体验证：每个实体是否都能在原文中找到依据？
2. 关系验证：关系是否正确反映了原文含义？
3. 教育元数据：映射是否合理？
4. 安全性：是否遗漏了重要的安全信息？

【输出格式】
{{
  "validation_results": [
    {{
      "entity_name": "实体名称",
      "verified": true/false,
      "confidence": 0.0-1.0,
      "evidence": "原文引用",
      "issues": ["问题列表"]
    }}
  ],
  "relationship_validation": [
    {{
      "source": "源实体",
      "target": "目标实体",
      "relationship": "关系类型",
      "verified": true/false,
      "confidence": 0.0-1.0
    }}
  ],
  "overall_quality_score": 0.0-1.0,
  "recommendations": ["改进建议"],
  "needs_human_review": true/false
}}""",

    expected_output_format="JSON"
)

# EPA 映射验证 Prompt
EPA_MAPPING_VALIDATION_PROMPT = PromptTemplate(
    name="epa_mapping_validation",
    system_prompt="""You are an AAMC EPA expert responsible for validating EPA mappings.

Your tasks:
1. Verify EPA assignments are appropriate
2. Check if additional EPA mappings should be added
3. Ensure entrustment levels are correctly assigned
4. Validate alignment with EPA competencies""",

    user_prompt_template="""【知识内容】
{knowledge_content}

【当前 EPA 映射】
{current_epa_mapping}

【EPA 参考】
- EPA1: 采集病史并进行体格检查
- EPA2: 确定鉴别诊断的优先级
- EPA3: 推荐并解读诊断检验
- EPA4: 开具医嘱和处方
- EPA5: 病历记录
- EPA6: 口头汇报
- EPA7: 识别紧急情况
- EPA8: 药物交接
- EPA9: 团队协作
- EPA10: 识别系统错误
- EPA11: 执行常规操作
- EPA12: 获取知情同意
- EPA13: 患者交接

【任务】
1. 验证当前 EPA 映射是否正确
2. 建议额外的 EPA 映射（如适用）
3. 提供映射理由

【输出格式】
{{
  "validated_mappings": [
    {{
      "epa_id": "EPA#",
      "is_appropriate": true/false,
      "reasoning": "理由说明",
      "entrustment_level_suggestion": 1-5
    }}
  ],
  "additional_suggested_mappings": [
    {{
      "epa_id": "EPA#",
      "reasoning": "建议理由"
    }}
  ],
  "overall_assessment": "总体评估",
  "confidence": 0.0-1.0
}}""",

    expected_output_format="JSON"
)

# 获取所有 Prompt 模板
def get_prompt_template(name: str) -> Optional[PromptTemplate]:
    """根据名称获取 Prompt 模板"""
    templates = {
        "knowledge_extraction": KNOWLEDGE_EXTRACTION_PROMPT,
        "entity_disambiguation": ENTITY_DISAMBIGUATION_PROMPT,
        "quality_validation": QUALITY_VALIDATION_PROMPT,
        "epa_mapping_validation": EPA_MAPPING_VALIDATION_PROMPT
    }
    return templates.get(name)


def build_knowledge_extraction_prompt(
    text_chunk: str,
    metadata: Dict[str, Any],
    schema: Dict[str, Any]
) -> Dict[str, str]:
    """
    构建知识抽取的完整 Prompt

    Args:
        text_chunk: 文本分块内容
        metadata: 文档元数据
        schema: JSON Schema

    Returns:
        {"system": str, "user": str}
    """
    template = KNOWLEDGE_EXTRACTION_PROMPT

    user_prompt = template.user_prompt_template.format(
        text_chunk=text_chunk,
        textbook=metadata.get("textbook", "Unknown"),
        edition=metadata.get("edition", "Unknown"),
        chapter=metadata.get("chapter", "Unknown"),
        page=metadata.get("page", "Unknown"),
        schema=str(schema)
    )

    return {
        "system": template.system_prompt,
        "user": user_prompt
    }
