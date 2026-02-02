from backend.infrastructure.redis.client import get_redis


def redis_dep():
    return get_redis()
