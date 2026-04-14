from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import ChatMessage


class ChatMessageRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, user_id: int, role: str, content: str) -> ChatMessage:
        """сохраняем одно сообщение в бд"""
        msg = ChatMessage(user_id=user_id, role=role, content=content)
        self.session.add(msg)
        await self.session.commit()
        await self.session.refresh(msg)
        return msg

    async def get_last(self, user_id: int, limit: int = 10) -> list[ChatMessage]:
        """получаем последние N сообщений пользователя"""
        query = (
            select(ChatMessage)
            .where(ChatMessage.user_id == user_id)
            .order_by(ChatMessage.id.desc())
            .limit(limit)
        )
        result = await self.session.execute(query)
        messages = list(result.scalars().all())
        # разворачиваем чтобы шли от старых к новым
        messages.reverse()
        return messages

    async def delete_all(self, user_id: int) -> None:
        """удаляем всю историю пользователя"""
        query = delete(ChatMessage).where(ChatMessage.user_id == user_id)
        await self.session.execute(query)
        await self.session.commit()
