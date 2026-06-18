from src.domain.Chunking import Chunking
from src.domain.Loader import Loader
from src.domain.interface import TextChunk
from src.service.EmbeddingServices import EmbeddingService
from src.service.QdrantRepo import QdrantRepo


#['document/b.txt', 'document/i.txt']
class IndexDocumentService:
    """
    Загружает данные
    Разбивает на чанки
    Выполняет embedding
    Сохраняет в qdrant
          ЗРВС!
    """
    def __init__(
            self,
            loader:Loader,
            chunking:Chunking,
            embedding_service:EmbeddingService,
            qd_repo:QdrantRepo
    ):
        self.loader = loader
        self.chunking = chunking
        self.embedding_service = embedding_service
        self.qd_repo = qd_repo

    def _prepare_data(self, path_list:list[str])->list[TextChunk]:
        data = self.loader.load_txt(path_list)
        chunk_list = self.chunking.chunking(data)

        return chunk_list


    def ingest_document(self, path_list:list[str]):
        """
        Построить embeddings для каждого chuck
        Save for qdrant
        :param path_list:
        :return:
        """
        chunk_list = self._prepare_data(path_list)
        for chunk in chunk_list:
            embedding = self.embedding_service.get_embedding(chunk.text)
            self.qd_repo.save_chunk(chunk, embedding)


