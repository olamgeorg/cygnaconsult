import redis
from redis import Redis

from backend.app.core.config import settings


redis_client: Redis = redis.Redis.from_url(
    settings.REDIS_URL,
    decode_responses=True,
    socket_connect_timeout=5,
    socket_timeout=5,
    health_check_interval=30,
)


def get_redis() -> Redis:
    return redis_client
