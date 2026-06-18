from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
from src.domain.interface import TextChunk, SearchResult


class QdrantRepo:
    def __init__(
            self,
            base_url = 'http://localhost:6333',
            vector_size = 768,
            collection_name = "doc_base",
    ):
        self.base_url = base_url
        self.client = QdrantClient(self.base_url)
        self.vector_size = vector_size
        self.collection_name = collection_name
        self._create_collection(vector_size)

    def _create_collection(self, vector_size: int) -> None:
        """Создаёт коллекцию, если её нет. Иначе — использует существующую."""
        collections = [c.name for c in self.client.get_collections().collections]

        if self.collection_name not in collections:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=vector_size,
                    distance=Distance.COSINE
                )
            )
            print(f"Коллекция '{self.collection_name}' создана")
        else:
            print(f"Коллекция '{self.collection_name}' уже существует")


    def save_chunk(self, chunk:TextChunk, embedding: list[float]) -> None:
        self.client.upsert(
            collection_name=self.collection_name,
            points=[
                PointStruct(
                    id=chunk.chunk_uuid,
                    vector=embedding,
                    payload={
                        "text": chunk.text,
                        "metadata": {
                            "document_id": chunk.document_id,
                            "chunk_id": chunk.chunk_id,
                            "source_file": chunk.source_file,
                        }
                    }
                )
            ]
        )
    def search(self, embedding: list[float], limit = 5)->list[SearchResult]:
        hits = self.client.query_points(
            collection_name=self.collection_name,
            query=embedding,
            limit=limit,
        )
        doc_list = []
        for hit in hits.points:
            doc = SearchResult(
                chunk_id=hit.payload['metadata']["chunk_id"],
                document_id=hit.payload['metadata']["document_id"],
                source_file=hit.payload['metadata']["source_file"],
                content=hit.payload["text"],
                score=hit.score
            )
            doc_list.append(doc)

        return doc_list



