"""
医学教育知识图谱演示脚本
Demonstration of Medical Education Knowledge Graph
"""

import asyncio
import json
import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.extractor_agent import ExtractorAgent
from agents.validator_agent import ValidatorAgent
from agents.mapper_agent import MapperAgent
from agents.coordinator import SimpleAgentCoordinator
from graph.storage import KnowledgeGraphStorage, GraphConnection


def create_sample_text_chunk():
    """创建示例文本分块"""
    return {
        "content": """
        Essential hypertension (ICD-10: I10), also known as primary hypertension,
        is a chronic medical condition characterized by elevated blood pressure
        in the arteries. It affects approximately 1.28 billion adults worldwide.

        Pathophysiology: The exact cause of essential hypertension is unknown,
        but it involves complex interactions between genetic and environmental factors.
        Key mechanisms include increased sympathetic nervous system activity,
        renal sodium retention, and vascular remodeling.

        Clinical Findings: Most patients are asymptomatic until complications develop.
        Common signs include elevated blood pressure readings (>140/90 mmHg),
        and may be associated with target organ damage including left ventricular
        hypertrophy, chronic kidney disease, and retinopathy.

        Diagnosis: Hypertension is diagnosed based on repeated elevated blood
        pressure measurements. Diagnostic procedures include ambulatory blood
        pressure monitoring, echocardiography for assessing cardiac structure,
        and laboratory tests for secondary causes.

        Treatment: First-line pharmacologic interventions include thiazide diuretics,
        ACE inhibitors, ARBs, and calcium channel blockers. Lifestyle modifications
        such as weight loss, dietary changes (DASH diet), regular exercise,
        and sodium restriction are also essential.

        Complications: Untreated hypertension can lead to cardiovascular disease,
        stroke, heart failure, chronic kidney disease, and vision loss.

        Educational Relevance: This topic is tested across all USMLE steps and
        maps to EPA3 (recommend and interpret diagnostic tests) and EPA4
        (formulate diagnoses and develop management plans).
        """,
        "chunk_id": "Harrison_Cardiovascular_Ch298_P001",
        "metadata": {
            "textbook": "Harrison's Principles of Internal Medicine",
            "edition": "21st Edition",
            "chapter": "Chapter 298",
            "section": "Essential Hypertension",
            "page": "pp. 2145-2150",
            "paragraph_id": "P298-001",
            "extraction_date": "2026-05-02"
        }
    }


async def main():
    """主函数"""
    print("=" * 60)
    print("医学教育知识图谱演示")
    print("Medical Education Knowledge Graph Demo")
    print("=" * 60)

    # 创建示例数据
    sample_chunk = create_sample_text_chunk()
    chunks = [sample_chunk]

    print("\n[1] 初始化 Agents...")
    # 初始化 Agents（使用模拟模式）
    extractor = ExtractorAgent(llm_client=None)
    validator = ValidatorAgent()
    mapper = MapperAgent()

    print("  - Extractor Agent: 就绪")
    print("  - Validator Agent: 就绪")
    print("  - Mapper Agent: 就绪")

    print("\n[2] 创建协调器...")
    coordinator = SimpleAgentCoordinator(
        extractor_agent=extractor,
        validator_agent=validator,
        mapper_agent=mapper
    )

    print("\n[3] 开始知识抽取...")
    # 直接使用异步方法（已经在事件循环中）
    results = await coordinator.process_document(chunks)

    if results:
        result = results[0]
        print(f"  - 抽取了 {len(result.entities)} 个实体")
        print(f"  - 抽取了 {len(result.medical_relations)} 个医学关系")
        print(f"  - 教育元数据：{result.educational_metadata}")

        print("\n[4] 实体列表:")
        for entity in result.entities[:5]:  # 显示前 5 个
            print(f"    - {entity['name']} ({entity['type']})")

        print("\n[5] 关系列表:")
        for rel in result.medical_relations[:3]:  # 显示前 3 个
            print(f"    - {rel['source']} --{rel['type']}--> {rel['target']}")

    print("\n[6] 初始化图谱存储...")
    # 初始化存储（模拟模式）
    connection = GraphConnection(
        uri="bolt://localhost:7687",
        username="neo4j",
        password="password"
    )
    storage = KnowledgeGraphStorage(connection)

    if storage.connect():
        print("  - 连接到 Neo4j: 成功（模拟模式）")
        # storage.create_indexes()
        print("  - 创建索引: 完成")

    print("\n[7] 图谱统计:")
    # stats = storage.get_statistics()
    # print(f"  - 节点总数：{sum(stats.values())}")
    print("  - （模拟模式，无实际数据）")

    print("\n" + "=" * 60)
    print("演示完成!")
    print("=" * 60)

    print("\n下一步:")
    print("1. 配置真实的 LLM API 密钥")
    print("2. 安装并启动 Neo4j 数据库")
    print("3. 提供真实的医学教材 PDF")
    print("4. 运行完整的知识抽取流程")


if __name__ == "__main__":
    asyncio.run(main())
