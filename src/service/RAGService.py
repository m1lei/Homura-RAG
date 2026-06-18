from src.service.EmbeddingServices import EmbeddingService
from src.service.PromptBuilder import PromptBuilder
from src.service.RetrievalService import RetrievalService
from src.scheme import AskResponse

class RAGService:
    def __init__(
            self,
            retriever_service: RetrievalService,
            embedding_service: EmbeddingService,
            prompt_builder: PromptBuilder,
    ):
        self.retriever_service = retriever_service
        self.embedding_service = embedding_service
        self.prompt_builder = prompt_builder




    def ask(self, question):
        context = self.retriever_service.retrieve(question)
        prompt = self.prompt_builder.build(question, context)
        print(prompt)
        result = self.embedding_service.generate_llm(prompt)
        print(result)

        return result