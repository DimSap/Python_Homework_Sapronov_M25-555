from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_chat_usecase, get_current_user_id
from app.core.errors import ExternalServiceError
from app.schemas.chat import ChatRequest, ChatResponse
from app.usecases.chat import ChatUseCase

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
async def ask(
    body: ChatRequest,
    user_id: int = Depends(get_current_user_id),
    chat_uc: ChatUseCase = Depends(get_chat_usecase),
):
    """отправляем вопрос к llm"""
    try:
        answer = await chat_uc.ask(
            user_id=user_id,
            prompt=body.prompt,
            system=body.system,
            max_history=body.max_history,
            temperature=body.temperature,
        )
    except ExternalServiceError as e:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY, detail=e.detail
        )
    return ChatResponse(answer=answer)


@router.get("/history")
async def get_history(
    user_id: int = Depends(get_current_user_id),
    chat_uc: ChatUseCase = Depends(get_chat_usecase),
):
    """получаем историю сообщений"""
    messages = await chat_uc.get_history(user_id)
    return [
        {"role": m.role, "content": m.content, "created_at": str(m.created_at)}
        for m in messages
    ]


@router.delete("/history")
async def delete_history(
    user_id: int = Depends(get_current_user_id),
    chat_uc: ChatUseCase = Depends(get_chat_usecase),
):
    """удаляем всю историю"""
    await chat_uc.delete_history(user_id)
    return {"detail": "история удалена"}
