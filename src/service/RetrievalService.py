from src.service.EmbeddingServices import EmbeddingService
from src.service.QdrantRepo import QdrantRepo

class RetrievalService:
    def __init__(self, emb_service: EmbeddingService, qd_repo: QdrantRepo):
        self._client = emb_service
        self._qd_repo = qd_repo


    def retrieve(self, query, limit = 3):
        vector_query = self._client.get_embedding(query)
        search_results = self._qd_repo.search(vector_query, limit)

        return search_results




