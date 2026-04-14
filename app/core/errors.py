# Доменные исключения приложения
# Используются в usecases чтобы не зависеть от FastAPI


class AppError(Exception):
    def __init__(self, detail: str = "Application error"):
        self.detail = detail
        super().__init__(detail)


class ConflictError(AppError):
    """например email уже занят"""

    def __init__(self, detail: str = "Conflict"):
        super().__init__(detail)


class NotAuthorizedError(AppError):
    """неверный пароль или токен"""

    def __init__(self, detail: str = "Not authorized"):
        super().__init__(detail)


class ForbiddenError(AppError):
    """нет прав"""

    def __init__(self, detail: str = "Forbidden"):
        super().__init__(detail)


class NotFoundError(AppError):
    """объект не найден в бд"""

    def __init__(self, detail: str = "Not found"):
        super().__init__(detail)


class ExternalServiceError(AppError):
    """ошибка внешнего сервиса (OpenRouter и тд)"""

    def __init__(self, detail: str = "External service error"):
        super().__init__(detail)
