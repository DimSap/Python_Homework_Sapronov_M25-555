from app.core.errors import ConflictError, NotAuthorizedError, NotFoundError
from app.core.security import create_access_token, hash_password, verify_password
from app.db.models import User
from app.repositories.users import UserRepository


class AuthUseCase:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def register(self, email: str, password: str) -> User:
        """регистрация нового пользователя"""
        # проверяем что email свободен
        existing = await self.user_repo.get_by_email(email)
        if existing is not None:
            raise ConflictError("пользователь с таким email уже существует")

        hashed = hash_password(password)
        user = await self.user_repo.create(email=email, password_hash=hashed)
        return user

    async def login(self, email: str, password: str) -> str:
        """логин, возвращает jwt токен"""
        user = await self.user_repo.get_by_email(email)
        if user is None:
            raise NotAuthorizedError("неверный email или пароль")

        if not verify_password(password, user.password_hash):
            raise NotAuthorizedError("неверный email или пароль")

        # все ок, создаем токен
        token = create_access_token(user_id=user.id, role=user.role)
        return token

    async def get_profile(self, user_id: int) -> User:
        """получаем профиль по id"""
        user = await self.user_repo.get_by_id(user_id)
        if user is None:
            raise NotFoundError("пользователь не найден")
        return user
