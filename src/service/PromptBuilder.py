from src.domain.interface import SearchResult


class PromptBuilder:
    def __init__(self):
        pass

    @classmethod
    def build(cls, question:str, context: list[SearchResult])->str:
        context_block = []
        for item in context:
            context_block.append(item.content)

        context_text = "\n---\n".join(context_block)
        text = f"""
        Контекст: {context_text} \n---\n Вопрос: {question}
        """

        return text

    @classmethod
    def build2(cls, question: str, context: list[SearchResult]) -> str:

        # Собираем контекст с разделителями и источниками
        context_blocks = []
        for i, item in enumerate(context, 1):
            block = (
                f"[ИСТОЧНИК {i}]\n"
                f"Документ: {item.source_file}\n"
                f"Фрагмент: {item.content.strip()}\n"
            )
            context_blocks.append(block)

        context_text = "\n---\n".join(context_blocks)

        prompt = (
            f"Контекст:"
            f"{context_text}\n\n"
            f"---\n\n"
            f"ВОПРОС: {question}\n\n"
            f"ОТВЕТ:"
        )

        return prompt