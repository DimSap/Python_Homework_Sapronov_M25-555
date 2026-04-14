import httpx

from app.core.config import settings
from app.core.errors import ExternalServiceError


class OpenRouterClient:
    """клиент для общения с OpenRouter LLM API"""

    def __init__(self):
        self.base_url = settings.openrouter_base_url
        self.model = settings.openrouter_model
        self.headers = {
            "Authorization": f"Bearer {settings.openrouter_api_key}",
            "HTTP-Referer": settings.openrouter_site_url,
            "X-Title": settings.openrouter_app_name,
            "Content-Type": "application/json",
        }

    async def chat(
        self, messages: list[dict], temperature: float = 0.7
    ) -> str:
        """отправляем запрос к llm и возвращаем текст ответа"""
        url = f"{self.base_url}/chat/completions"
        body = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    url, json=body, headers=self.headers, timeout=60.0
                )
            except httpx.HTTPError as e:
                raise ExternalServiceError(f"не удалось подключиться к OpenRouter: {e}")

            if response.status_code != 200:
                raise ExternalServiceError(
                    f"OpenRouter вернул {response.status_code}: {response.text}"
                )

            data = response.json()

        # достаем текст ответа из json
        try:
            answer = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError):
            raise ExternalServiceError("неожиданный формат ответа от OpenRouter")

        return answer
