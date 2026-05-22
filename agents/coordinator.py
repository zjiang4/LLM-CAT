"""
多 Agent 协调器
协调 Extractor、Validator、Mapper Agents 的工作流程
"""

import asyncio
import json
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Callable
from enum import Enum
from datetime import datetime
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AgentStatus(Enum):
    """Agent 状态"""
    IDLE = "idle"
    RUNNING = "running"
    COMPLETED = "completed"
    ERROR = "error"
    RETRYING = "retrying"


class WorkflowStage(Enum):
    """工作流阶段"""
    PDF_PARSING = "pdf_parsing"
    TEXT_CHUNKING = "text_chunking"
    KNOWLEDGE_EXTRACTION = "knowledge_extraction"
    ENTITY_DISAMBIGUATION = "entity_disambiguation"
    QUALITY_VALIDATION = "quality_validation"
    EPA_MAPPING = "epa_mapping"
    GRAPH_STORAGE = "graph_storage"
    COMPLETED = "completed"


@dataclass
class ExtractionResult:
    """抽取结果"""
    chunk_id: str
    entities: List[Dict[str, Any]] = field(default_factory=list)
    medical_relations: List[Dict[str, Any]] = field(default_factory=list)
    procedure_relations: List[Dict[str, Any]] = field(default_factory=list)
    educational_metadata: Dict[str, Any] = field(default_factory=dict)
    safety_attributes: Dict[str, Any] = field(default_factory=dict)
    citation: Dict[str, Any] = field(default_factory=dict)
    confidence_score: float = 0.0
    validation_status: str = "pending"
    errors: List[str] = field(default_factory=list)


@dataclass
class WorkflowState:
    """工作流状态"""
    current_stage: WorkflowStage = WorkflowStage.PDF_PARSING
    total_chunks: int = 0
    processed_chunks: int = 0
    successful_extractions: int = 0
    failed_extractions: int = 0
    results: List[ExtractionResult] = field(default_factory=list)
    errors: List[Dict[str, Any]] = field(default_factory=list)
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "current_stage": self.current_stage.value,
            "total_chunks": self.total_chunks,
            "processed_chunks": self.processed_chunks,
            "successful_extractions": self.successful_extractions,
            "failed_extractions": self.failed_extractions,
            "progress_percent": (self.processed_chunks / self.total_chunks * 100) if self.total_chunks > 0 else 0,
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "end_time": self.end_time.isoformat() if self.end_time else None
        }


class AgentCoordinator:
    """
    Agent 协调器

    负责：
    1. 管理多 Agent 生命周期
    2. 协调工作流执行
    3. 处理错误和重试
    4. 收集最终结果
    """

    def __init__(
        self,
        extractor_agent: Any,
        validator_agent: Any,
        mapper_agent: Any,
        max_concurrent_tasks: int = 4,
        max_retries: int = 3,
        retry_delay: float = 1.0
    ):
        self.extractor_agent = extractor_agent
        self.validator_agent = validator_agent
        self.mapper_agent = mapper_agent

        self.max_concurrent_tasks = max_concurrent_tasks
        self.max_retries = max_retries
        self.retry_delay = retry_delay

        self.workflow_state = WorkflowState()
        self.callbacks: Dict[str, List[Callable]] = {
            "on_stage_start": [],
            "on_stage_complete": [],
            "on_error": [],
            "on_complete": []
        }

        self.semaphore = asyncio.Semaphore(max_concurrent_tasks)

    def register_callback(self, event: str, callback: Callable):
        """注册回调函数"""
        if event in self.callbacks:
            self.callbacks[event].append(callback)

    async def _trigger_callback(self, event: str, *args, **kwargs):
        """触发回调"""
        for callback in self.callbacks.get(event, []):
            if asyncio.iscoroutinefunction(callback):
                await callback(*args, **kwargs)
            else:
                callback(*args, **kwargs)

    async def process_chunk(self, chunk: Dict[str, Any]) -> Optional[ExtractionResult]:
        """
        处理单个文本分块

        流程：
        1. Extractor Agent 抽取知识
        2. Validator Agent 验证质量
        3. Mapper Agent 映射教育标准
        """
        async with self.semaphore:
            chunk_id = chunk.get("chunk_id", "unknown")
            retry_count = 0

            while retry_count < self.max_retries:
                try:
                    # Stage 1: Knowledge Extraction
                    extraction_result = await self.extractor_agent.extract(chunk)

                    if not extraction_result:
                        raise ValueError(f"Extraction failed for chunk {chunk_id}")

                    # Stage 2: Quality Validation
                    validation_result = await self.validator_agent.validate(
                        chunk, extraction_result
                    )

                    if validation_result.get("needs_human_review"):
                        extraction_result.validation_status = "needs_review"
                    elif validation_result.get("overall_quality_score", 0) < 0.7:
                        extraction_result.validation_status = "low_quality"
                    else:
                        extraction_result.validation_status = "validated"

                    # Stage 3: EPA Mapping Validation
                    mapping_result = await self.mapper_agent.validate_epa_mapping(
                        extraction_result
                    )

                    # 更新结果
                    extraction_result.confidence_score = mapping_result.get(
                        "confidence", extraction_result.confidence_score
                    )

                    return extraction_result

                except Exception as e:
                    retry_count += 1
                    logger.warning(
                        f"Error processing chunk {chunk_id}, retry {retry_count}/{self.max_retries}: {str(e)}"
                    )

                    if retry_count < self.max_retries:
                        await asyncio.sleep(self.retry_delay * retry_count)
                    else:
                        error_info = {
                            "chunk_id": chunk_id,
                            "error": str(e),
                            "retry_count": retry_count,
                            "timestamp": datetime.now().isoformat()
                        }
                        self.workflow_state.errors.append(error_info)
                        await self._trigger_callback("on_error", error_info)

            return None

    async def process_document(
        self,
        chunks: List[Dict[str, Any]],
        on_progress: Optional[Callable[[Dict[str, Any]], None]] = None
    ) -> List[ExtractionResult]:
        """
        处理整个文档

        Args:
            chunks: 文本分块列表
            on_progress: 进度回调函数

        Returns:
            所有抽取结果列表
        """
        self.workflow_state = WorkflowState(
            total_chunks=len(chunks),
            start_time=datetime.now()
        )

        logger.info(f"Starting document processing with {len(chunks)} chunks")
        await self._trigger_callback("on_stage_start", {
            "stage": "document_processing",
            "total_chunks": len(chunks)
        })

        results = []

        # 分批处理
        for i in range(0, len(chunks), self.max_concurrent_tasks):
            batch = chunks[i:i + self.max_concurrent_tasks]
            batch_tasks = []

            for chunk in batch:
                task = self.process_chunk(chunk)
                batch_tasks.append(task)

            # 并发执行批处理
            batch_results = await asyncio.gather(*batch_tasks, return_exceptions=True)

            # 处理结果
            for j, result in enumerate(batch_results):
                if isinstance(result, Exception):
                    self.workflow_state.failed_extractions += 1
                    logger.error(f"Batch error: {str(result)}")
                elif result:
                    results.append(result)
                    self.workflow_state.successful_extractions += 1

                self.workflow_state.processed_chunks += 1

                # 进度更新
                progress_data = self.workflow_state.to_dict()
                if on_progress:
                    on_progress(progress_data)

                await self._trigger_callback("on_progress", progress_data)

        # 完成
        self.workflow_state.end_time = datetime.now()
        self.workflow_state.current_stage = WorkflowStage.COMPLETED

        logger.info(
            f"Document processing completed: "
            f"{self.workflow_state.successful_extractions} successful, "
            f"{self.workflow_state.failed_extractions} failed"
        )

        await self._trigger_callback("on_complete", self.workflow_state.to_dict())

        return results

    def get_workflow_stats(self) -> Dict[str, Any]:
        """获取工作流统计信息"""
        return {
            **self.workflow_state.to_dict(),
            "success_rate": (
                self.workflow_state.successful_extractions /
                self.workflow_state.total_chunks * 100
            ) if self.workflow_state.total_chunks > 0 else 0,
            "error_count": len(self.workflow_state.errors),
            "errors": self.workflow_state.errors[-10:]  # 最近 10 个错误
        }


class SimpleAgentCoordinator(AgentCoordinator):
    """
    简化版协调器（不使用异步）

    用于快速测试和演示
    """

    def process_document_sync(
        self,
        chunks: List[Dict[str, Any]]
    ) -> List[ExtractionResult]:
        """同步处理文档"""
        self.workflow_state = WorkflowState(
            total_chunks=len(chunks),
            start_time=datetime.now()
        )

        results = []

        # 使用顶层的 asyncio.run
        async def run_all():
            return await self.process_document(chunks)

        try:
            results = asyncio.run(run_all())
        except RuntimeError:
            # 如果在事件循环中，直接使用 gather
            import asyncio as aio
            tasks = [self.process_chunk(chunk) for chunk in chunks]
            results = aio.run_coroutine_threadsafe(
                aio.gather(*tasks, return_exceptions=True),
                aio.new_event_loop()
            ).result()

        for result in results:
            if isinstance(result, Exception):
                self.workflow_state.failed_extractions += 1
            elif result:
                self.workflow_state.successful_extractions += 1
                results.append(result)
            else:
                self.workflow_state.failed_extractions += 1

            self.workflow_state.processed_chunks += 1

        self.workflow_state.end_time = datetime.now()
        return [r for r in results if r and not isinstance(r, Exception)]


# 使用示例
if __name__ == "__main__":
    # 示例：创建协调器
    # coordinator = AgentCoordinator(
    #     extractor_agent=ExtractorAgent(),
    #     validator_agent=ValidatorAgent(),
    #     mapper_agent=MapperAgent()
    # )
    #
    # # 注册回调
    # coordinator.register_callback("on_progress", lambda data: print(f"Progress: {data}"))
    #
    # # 处理文档
    # results = asyncio.run(coordinator.process_document(chunks))
    pass
