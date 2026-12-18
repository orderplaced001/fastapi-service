# fastapi-service

Небольшой сервис на FastAPI со счётчиком посещений в Redis.

| Метод | Путь      | Описание                                   |
|-------|-----------|--------------------------------------------|
| GET   | `/`       | Приветствие + счётчик посещений из Redis   |
| GET   | `/health` | Healthcheck (`status` и состояние Redis)   |

## Запуск в Docker

```bash
cp .env.example .env
docker compose up --build
```

Сервис: http://localhost:8000, документация: http://localhost:8000/docs

## Запуск без Docker

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
