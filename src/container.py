from src.domain.Loader import Loader
from src.domain.Chunking import Chunking

from src.service.QdrantRepo import QdrantRepo
from src.service.EmbeddingServices import EmbeddingService
from src.service.IndexDocumentService import IndexDocumentService
from src.service.RetrievalService import RetrievalService
from src.service.RAGService import RAGService
from src.service.PromptBuilder import PromptBuilder

loader = Loader()

chunker = Chunking(
    chunk_size=50,
    overlap=10
)

embedding_service = EmbeddingService()

qdrant_repo = QdrantRepo()

index_service = IndexDocumentService(
    loader,
    chunker,
    embedding_service,
    qdrant_repo
)

retrieval_service = RetrievalService(
    embedding_service,
    qdrant_repo
)
prompt_builder = PromptBuilder()

ragService = RAGService(
    retriever_service=retrieval_service,
    embedding_service=embedding_service,
    prompt_builder=prompt_builder
)
