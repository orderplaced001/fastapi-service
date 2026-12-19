from contextlib import asynccontextmanager

from fastapi import FastAPI
from redis.asyncio import Redis
from redis.exceptions import RedisError

from app import config


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Клиент создаётся лениво: само подключение произойдёт при первой команде
    app.state.redis = Redis(
        host=config.REDIS_HOST,
        port=config.REDIS_PORT,
        decode_responses=True,
        socket_connect_timeout=1,
        socket_timeout=1,
    )
    yield
    await app.state.redis.aclose()


app = FastAPI(title=config.APP_NAME, debug=config.DEBUG, lifespan=lifespan)


@app.get("/")
async def root():
    """Приветствие и счётчик посещений, который хранится в Redis."""
    try:
        visits = await app.state.redis.incr("visits")
    except RedisError:
        visits = None  # сервис живёт и без Redis, просто без счётчика
    return {"message": f"Hello from {config.APP_NAME}!", "visits": visits}


@app.get("/health")
async def health():
    """Эндпоинт для healthcheck. Всегда 200, пока жив сам процесс."""
    try:
        await app.state.redis.ping()
        redis_status = "up"
    except RedisError:
        redis_status = "down"
    return {"status": "ok", "redis": redis_status}


@app.get("/version")
async def version():
    return {"version": "0.1.0"}
