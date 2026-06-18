from src.domain.interface import Document

class Loader:
    """
    единый загрузчик документов
    """
    def __init__(self):
        pass

    def load_txt(self, file_paths: list):
        """
        парсит .txt файлы избравляется от табуляции
        :param file_paths:
        :return:
        """

        documents = []
        for file_path in file_paths:
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()

                text = text.replace('\n', ' ')
                text = " ".join(text.split())


                doc = Document(
                    content=text,
                    source_file=file_path
                )
                documents.append(doc)

        return documents