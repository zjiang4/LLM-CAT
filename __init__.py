"""
医学教育知识图谱项目
Constructing Knowledge Map for Medical Education from AI Agents

This project builds a knowledge graph aligned with AAMC standards for medical education.
"""

__version__ = "0.1.0"
__author__ = "Medical Education AI Team"

from .graph.schema import (
    NodeType,
    RelationshipType,
    Node,
    Relationship,
    KnowledgeGraphSchema
)

from .graph.storage import (
    GraphConnection,
    KnowledgeGraphStorage
)

from .extraction.pdf_parser import (
    TextChunk,
    DocumentMetadata,
    ChapterInfo,
    PDFParser,
    TextChunker
)

from .extraction.prompt_templates import (
    PromptTemplate,
    KNOWLEDGE_EXTRACTION_PROMPT,
    get_prompt_template,
    build_knowledge_extraction_prompt
)

from .agents.coordinator import (
    AgentStatus,
    WorkflowStage,
    ExtractionResult,
    WorkflowState,
    AgentCoordinator,
    SimpleAgentCoordinator
)

from .agents.extractor_agent import (
    ExtractionOutput,
    ExtractorAgent
)

from .agents.validator_agent import (
    ValidationResult,
    ValidatorAgent
)

from .agents.mapper_agent import (
    MappingResult,
    MapperAgent
)

__all__ = [
    # Schema
    "NodeType",
    "RelationshipType",
    "Node",
    "Relationship",
    "KnowledgeGraphSchema",
    # Storage
    "GraphConnection",
    "KnowledgeGraphStorage",
    # Extraction
    "TextChunk",
    "DocumentMetadata",
    "ChapterInfo",
    "PDFParser",
    "TextChunker",
    # Prompts
    "PromptTemplate",
    "KNOWLEDGE_EXTRACTION_PROMPT",
    "get_prompt_template",
    "build_knowledge_extraction_prompt",
    # Agents
    "AgentStatus",
    "WorkflowStage",
    "ExtractionResult",
    "WorkflowState",
    "AgentCoordinator",
    "SimpleAgentCoordinator",
    "ExtractionOutput",
    "ExtractorAgent",
    "ValidationResult",
    "ValidatorAgent",
    "MappingResult",
    "MapperAgent"
]
