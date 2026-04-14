from app.repositories.chat_messages import ChatMessageRepository
from app.services.openrouter_client import OpenRouterClient


class ChatUseCase:
    def __init__(
        self,
        chat_repo: ChatMessageRepository,
        llm_client: OpenRouterClient,
    ):
        self.chat_repo = chat_repo
        self.llm_client = llm_client

    async def ask(
        self,
        user_id: int,
        prompt: str,
        system: str | None = None,
        max_history: int = 10,
        temperature: float = 0.7,
    ) -> str:
        """отправляем вопрос к llm с учетом истории"""

        # собираем messages для модели
        messages = []

        # системное сообщение если есть
        if system:
            messages.append({"role": "system", "content": system})

        # добавляем историю из бд
        history = await self.chat_repo.get_last(user_id, limit=max_history)
        for msg in history:
            messages.append({"role": msg.role, "content": msg.content})

        # текущий вопрос пользователя
        messages.append({"role": "user", "content": prompt})

        # сохраняем вопрос в бд
        await self.chat_repo.add(user_id, "user", prompt)

        # отправляем запрос к llm
        answer = await self.llm_client.chat(messages, temperature=temperature)

        # сохраняем ответ в бд
        await self.chat_repo.add(user_id, "assistant", answer)

        return answer

    async def get_history(self, user_id: int, limit: int = 50) -> list:
        """получаем историю сообщений"""
        messages = await self.chat_repo.get_last(user_id, limit=limit)
        return messages

    async def delete_history(self, user_id: int) -> None:
        """удаляем всю историю"""
        await self.chat_repo.delete_all(user_id)
