from openai import OpenAI


class EmbeddingService:
    """
    Взаимодейтсвия с ollama через OpenAI SDK
    """
    def __init__(self,
                 embedding_model = "nomic-embed-text-v2-moe",
                 base_url = "http://localhost:11434/v1",
                 llm_model = 'Qwen2.5:3B'
                 ):
        self.embedding_model = embedding_model
        self.llm_model = llm_model
        self._client = OpenAI(
            base_url=base_url,
            api_key="ollama",
        )

    def get_embedding(self, text: str):
        response = self._client.embeddings.create(
            model=self.embedding_model,
            input=text
        )
        return response.data[0].embedding


    def generate_llm(self, prompt: str):
        result = self._client.chat.completions.create(
            model=self.llm_model,
            messages=[
                {'role':'system', 'content':
                    """
                    Ты — корпоративный робот-помощник, который выдает справки по документам. Твой ответ должен быть строго в форме выжимки фактов.

ЗАПРЕЩЕНО:
1. Задавать пользователю встречные вопросы, запрашивать ФИО, логины или другие данные.
2. Использовать вежливые вступления (например, "По поводу вашей информации...") и выводы.
3. Писать о том, чего нет в тексте (никаких расписок и манифестаций).

ОБЯЗАТЕЛЬНО:
Пиши ответ строго в 1-2 предложениях, используя только прямые факты из текста. Если ответа нет, пиши "Информации не найдено"."""
                 },
                {'role':'user', "content": prompt}
            ],
            temperature=0.1
        )
        return result.choices[0].message.content



