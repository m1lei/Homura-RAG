from typing import List

from src.domain.interface import TextChunk, Document

class Chunking:
    def __init__(self, chunk_size=500, overlap=100):
        self.chunk_size = chunk_size
        self.overlap = overlap


    def chunking(self, document_list: list):
        all_chunks = []
        for doc in document_list:
            doc_chunks = self._split_chunk(doc)
            all_chunks.extend(doc_chunks)# модифицирует текущий массив

        return all_chunks


    def _split_chunk(self, document: Document) -> List[TextChunk]:
        words = document.content.split()
        chunks = []

        step = self.chunk_size - self.overlap
        if step <= 0:
            step = self.chunk_size

        chunk_id = 0
        for i in range(0, len(words), step):
            chunk_words = words[i:i + self.chunk_size]
            chunk_text = " ".join(chunk_words)
            chunk_obj = TextChunk(
                text=chunk_text,
                chunk_id=chunk_id,
                document_id=document.document_id,
                source_file=document.source_file,
            )
            chunks.append(chunk_obj)
            chunk_id += 1

        return chunks


