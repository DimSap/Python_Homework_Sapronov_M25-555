# llm-p

Защищённый API для работы с большой языковой моделью (LLM) через OpenRouter.

FastAPI + JWT-аутентификация + SQLite + OpenRouter LLM.

## Стек

- **FastAPI** — асинхронный веб-фреймворк
- **SQLAlchemy** + **aiosqlite** — асинхронная работа с SQLite
- **Pydantic** — валидация данных
- **python-jose** — JWT-токены
- **passlib** + **bcrypt** — хеширование паролей
- **httpx** — HTTP-клиент для OpenRouter
- **uv** — менеджер зависимостей

## Структура проекта

```
app/
├── main.py                    # Точка входа FastAPI
├── core/
│   ├── config.py              # Настройки из .env
│   ├── security.py            # JWT, хеширование паролей
│   └── errors.py              # Доменные исключения
├── db/
│   ├── base.py                # DeclarativeBase
│   ├── session.py             # Async engine и sessionmaker
│   └── models.py              # ORM-модели User, ChatMessage
├── schemas/
│   ├── auth.py                # RegisterRequest, TokenResponse
│   ├── user.py                # UserPublic
│   └── chat.py                # ChatRequest, ChatResponse
├── repositories/
│   ├── users.py               # CRUD пользователей
│   └── chat_messages.py       # CRUD сообщений
├── services/
│   └── openrouter_client.py   # Клиент OpenRouter LLM
├── usecases/
│   ├── auth.py                # Логика регистрации/логина
│   └── chat.py                # Логика общения с LLM
└── api/
    ├── deps.py                # Dependency Injection
    ├── routes_auth.py         # /auth/*
    └── routes_chat.py         # /chat/*
```

## Установка и запуск

### 1. Установить uv

```bash
pip install uv
```

### 2. Клонировать репозиторий

```bash
git clone <url>
cd Python_Homework_Sapronov_M25-555
```

### 3. Создать виртуальное окружение

```bash
uv venv
```

### 4. Активировать виртуальное окружение

```bash
# MacOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate.bat
```

### 5. Установить зависимости

```bash
uv pip install -r <(uv pip compile pyproject.toml)
```

### 6. Настроить переменные окружения

Скопировать `.env.example` в `.env` и вставить свой API-ключ OpenRouter:

```bash
cp .env.example .env
```

Затем в файле `.env` заполнить `OPENROUTER_API_KEY=` — ключ можно получить на https://openrouter.ai (раздел Keys).

### 7. Запустить приложение

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

После запуска Swagger UI доступен по адресу: http://localhost:8000/docs

## API эндпоинты

| Метод  | URL               | Описание                        | Авторизация |
|--------|-------------------|---------------------------------|-------------|
| GET    | /health           | Проверка работоспособности      | Нет         |
| POST   | /auth/register    | Регистрация пользователя        | Нет         |
| POST   | /auth/login       | Логин и получение JWT           | Нет         |
| GET    | /auth/me          | Профиль текущего пользователя   | JWT         |
| POST   | /chat             | Отправка вопроса к LLM          | JWT         |
| GET    | /chat/history     | История диалога                 | JWT         |
| DELETE | /chat/history     | Очистка истории                 | JWT         |

## Проверка линтером

```bash
ruff check
```

Ответ: `All checks passed!`

## Демонстрация работы

### Регистрация пользователя (POST /auth/register)

![Регистрация](screenshots/register.png)

### Логин и получение JWT (POST /auth/login)

![Логин](screenshots/login.png)

### Авторизация через Swagger (кнопка Authorize)

![Авторизация — ввод данных](screenshots/authorize_1.png)

![Авторизация — успех](screenshots/authorize_2.png)

### Получение профиля (GET /auth/me)

![Профиль](screenshots/me.png)

### Отправка запроса к LLM (POST /chat)

![Чат с LLM](screenshots/chat.png)

### Получение истории (GET /chat/history)

![История](screenshots/history.png)

### Удаление истории (DELETE /chat/history)

![Удаление истории](screenshots/delete_history.png)

![История после удаления](screenshots/history_after_delete.png)
