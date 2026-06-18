import uvicorn
from fastapi import FastAPI

from src.domain.Loader import Loader
from src.domain.Chunking import Chunking
from src.service.PromptBuilder import PromptBuilder
from src.service.RetrievalService import RetrievalService
from src.service.QdrantRepo import QdrantRepo
from src.service.EmbeddingServices import EmbeddingService
from src.service.IndexDocumentService import IndexDocumentService
from src.api.routes import router

def upload_text():
    """
    Загружает документ
    разрезает на чанки
    заносит в векторную бд qdrant
    :return:
    """
    qd = QdrantRepo()
    embedding = EmbeddingService()
    loader = Loader()
    chunking = Chunking(50, 10)
    index_service = IndexDocumentService(loader=loader, chunking=chunking, embedding_service=embedding, qd_repo=qd)
    index_service.ingest_document(['document/b.txt', 'document/i.txt'])



def search():
    """
    выдает топ k самых релелантных документов из векторной бд
    :return:
    """
    qd = QdrantRepo()
    embedding = EmbeddingService()
    retrieval_service = RetrievalService(emb_service=embedding, qd_repo=qd)
    t = retrieval_service.retrieve('Сломался компьютер')
    print(t)

def rag_ask():
    """
    RAG pipeline
    пользователь задает вопрос
    система находит топ k самых релелантных документов
    формирует промпт и пробрасывает в LLM модель
    отображает result
    :return:
    """
    qd = QdrantRepo()
    embedding = EmbeddingService()
    retrieval_service = RetrievalService(emb_service=embedding, qd_repo=qd)

    quiest = input("какой твой вопрос?\n")
    context = retrieval_service.retrieve(quiest)

    prompt_build = PromptBuilder.build(quiest, context)

    result = embedding.generate_llm(prompt_build)
    print(result)







if __name__ == '__main__':
    uvicorn.run(
        "src.api.app:app",
        host='127.0.0.1',
        port=8000,
        reload=True,
    )

