"""
PDF 解析模块
从医学教材中提取文本和元数据
"""

import os
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Generator
from pathlib import Path
import re


@dataclass
class TextChunk:
    """文本分块"""
    content: str
    chunk_id: str
    metadata: Dict[str, Any] = field(default_factory=dict)
    start_position: int = 0
    end_position: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "content": self.content,
            "chunk_id": self.chunk_id,
            "metadata": self.metadata,
            "start_position": self.start_position,
            "end_position": self.end_position
        }


@dataclass
class DocumentMetadata:
    """文档元数据"""
    textbook: str
    edition: str
    author: Optional[str] = None
    publication_year: Optional[int] = None
    isbn: Optional[str] = None
    total_pages: Optional[int] = None
    language: str = "en"


@dataclass
class ChapterInfo:
    """章节信息"""
    chapter_number: Optional[int]
    chapter_title: str
    section_title: Optional[str]
    page_start: int
    page_end: Optional[int]


class PDFParser:
    """PDF 解析器"""

    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.metadata: Optional[DocumentMetadata] = None
        self.chapters: List[ChapterInfo] = []

        # 检查文件是否存在
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    def extract_metadata(self) -> DocumentMetadata:
        """
        提取 PDF 元数据
        注意：实际实现需要使用 PyMuPDF 或 pdfplumber
        这里提供模拟实现
        """
        # TODO: 实现真实的 PDF 元数据提取
        # 使用 PyMuPDF:
        # import fitz
        # doc = fitz.open(self.pdf_path)
        # metadata = doc.metadata

        # 模拟元数据
        self.metadata = DocumentMetadata(
            textbook="Harrison's Principles of Internal Medicine",
            edition="21st Edition",
            author="J. Larry Jameson et al.",
            publication_year=2022,
            total_pages=2100
        )
        return self.metadata

    def extract_text_by_page(self, page_num: int) -> str:
        """
        提取单页文本
        TODO: 使用 PyMuPDF 实现
        """
        # import fitz
        # doc = fitz.open(self.pdf_path)
        # page = doc[page_num]
        # text = page.get_text()
        # doc.close()
        # return text
        return ""

    def extract_text_by_range(self, page_start: int, page_end: int) -> str:
        """
        提取页面范围的文本
        """
        all_text = []
        for page_num in range(page_start - 1, page_end):
            text = self.extract_text_by_page(page_num)
            all_text.append(text)
        return "\n\n".join(all_text)

    def detect_chapters(self, text: str) -> List[ChapterInfo]:
        """
        检测章节结构
        """
        chapters = []

        # 匹配章节标题模式
        chapter_patterns = [
            r'Chapter\s+(\d+)\s*:?\s*(.+?)(?=\n|$)',
            r'PART\s+[IVX]+\s*[:\s]+(.+?)(?=\n|$)',
            r'^(\d+)\s+([A-Z][^\n]+)$',  # 数字开头的标题
        ]

        lines = text.split('\n')
        current_chapter = None
        current_section = None

        for i, line in enumerate(lines):
            line = line.strip()

            # 检测章节
            for pattern in chapter_patterns:
                match = re.match(pattern, line, re.IGNORECASE)
                if match:
                    if current_chapter:
                        current_chapter.page_end = i
                    current_chapter = ChapterInfo(
                        chapter_number=int(match.group(1)) if match.group(1).isdigit() else None,
                        chapter_title=match.group(2) if len(match.groups()) > 1 else match.group(1),
                        section_title=None,
                        page_start=i
                    )
                    chapters.append(current_chapter)
                    break

        return chapters

    def parse(self) -> Generator[TextChunk, None, None]:
        """
        解析 PDF 并生成文本分块
        """
        # 提取元数据
        self.extract_metadata()

        # TODO: 实际实现需要读取 PDF
        # 这里提供框架结构

        yield from []


class TextChunker:
    """文本分块器"""

    def __init__(
        self,
        chunk_size: int = 800,
        chunk_overlap: int = 100,
        min_chunk_size: int = 300
    ):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.min_chunk_size = min_chunk_size

    def chunk_by_structure(
        self,
        text: str,
        metadata: DocumentMetadata,
        chapter_info: Optional[ChapterInfo] = None
    ) -> List[TextChunk]:
        """
        按结构分块（章->节->段落）
        """
        chunks = []
        chunk_id = 0

        # 按段落分割
        paragraphs = self._split_by_paragraphs(text)

        current_chunk = []
        current_length = 0
        start_pos = 0

        for i, para in enumerate(paragraphs):
            para_length = len(para)

            if current_length + para_length > self.chunk_size and current_chunk:
                # 创建当前块
                chunk_content = "\n\n".join(current_chunk)
                if len(chunk_content) >= self.min_chunk_size:
                    chunks.append(TextChunk(
                        content=chunk_content,
                        chunk_id=f"{metadata.textbook.replace(' ', '_')}_{chapter_info.chapter_title.replace(' ', '_')}_{chunk_id}" if chapter_info else f"chunk_{chunk_id}",
                        metadata={
                            "textbook": metadata.textbook,
                            "edition": metadata.edition,
                            "chapter": chapter_info.chapter_title if chapter_info else "Unknown",
                            "section": chapter_info.section_title if chapter_info else None,
                            "page": f"pp. {start_pos}-{start_pos + current_length}" if start_pos else None,
                            "paragraph_id": f"P{chunk_id:04d}",
                            "extraction_date": "2026-05-02"
                        },
                        start_position=start_pos,
                        end_position=start_pos + current_length
                    ))
                    chunk_id += 1

                # 保留重叠部分
                overlap_text = "\n\n".join(current_chunk[-2:]) if len(current_chunk) > 1 else current_chunk[0]
                current_chunk = [overlap_text, para]
                current_length = len(overlap_text) + len(para) + 2
                start_pos = start_pos + len("\n\n".join(current_chunk[:-2])) if len(current_chunk) > 2 else start_pos
            else:
                current_chunk.append(para)
                current_length += para_length + 2

        # 处理最后一个块
        if current_chunk:
            chunk_content = "\n\n".join(current_chunk)
            if len(chunk_content) >= self.min_chunk_size:
                chunks.append(TextChunk(
                    content=chunk_content,
                    chunk_id=f"{metadata.textbook.replace(' ', '_')}_{chapter_info.chapter_title.replace(' ', '_')}_{chunk_id}" if chapter_info else f"chunk_{chunk_id}",
                    metadata={
                        "textbook": metadata.textbook,
                        "edition": metadata.edition,
                        "chapter": chapter_info.chapter_title if chapter_info else "Unknown",
                        "section": chapter_info.section_title if chapter_info else None,
                        "page": f"pp. {start_pos}-{start_pos + current_length}" if start_pos else None,
                        "paragraph_id": f"P{chunk_id:04d}",
                        "extraction_date": "2026-05-02"
                    },
                    start_position=start_pos,
                    end_position=start_pos + current_length
                ))

        return chunks

    def _split_by_paragraphs(self, text: str) -> List[str]:
        """按段落分割文本"""
        # 分割空行
        paragraphs = re.split(r'\n\s*\n', text)
        # 清理空白
        return [p.strip() for p in paragraphs if p.strip()]

    def chunk_by_size(
        self,
        text: str,
        metadata: DocumentMetadata
    ) -> List[TextChunk]:
        """
        按固定大小分块
        """
        chunks = []
        chunk_id = 0

        for i in range(0, len(text), self.chunk_size - self.chunk_overlap):
            chunk_text = text[i:i + self.chunk_size]

            if len(chunk_text) < self.min_chunk_size:
                continue

            chunks.append(TextChunk(
                content=chunk_text,
                chunk_id=f"chunk_{chunk_id}",
                metadata={
                    "textbook": metadata.textbook,
                    "edition": metadata.edition,
                    "chunk_start": i,
                    "chunk_end": i + self.chunk_size,
                    "extraction_date": "2026-05-02"
                },
                start_position=i,
                end_position=i + self.chunk_size
            ))
            chunk_id += 1

        return chunks


# 使用示例
if __name__ == "__main__":
    # 示例：解析 PDF 并生成分块
    parser = PDFParser("path/to/harrison.pdf")
    chunker = TextChunker(chunk_size=800, chunk_overlap=100)

    # 解析 PDF
    # for chunk in parser.parse():
    #     print(f"Chunk ID: {chunk.chunk_id}")
    #     print(f"Content: {chunk.content[:100]}...")
    #     print(f"Metadata: {chunk.metadata}")
    pass
