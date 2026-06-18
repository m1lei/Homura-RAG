import uuid
from dataclasses import dataclass, field
from typing import List




@dataclass
class TextChunk:
    text: str
    chunk_id: int
    document_id: str # ссылка на родительский документ
    source_file: str
    chunk_uuid: str = field(default_factory=lambda: str(uuid.uuid4()))

@dataclass
class Document:
    content: str
    source_file: str
    document_id: str = field(default_factory=lambda: str(uuid.uuid4()))# генерируем рандомный, если не передан

@dataclass
class SearchResult:
    chunk_id: str
    document_id: str
    source_file: str
    content: str
    score: float

