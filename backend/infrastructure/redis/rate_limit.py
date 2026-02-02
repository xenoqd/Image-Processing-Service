from uuid import UUID

from fastapi import status
from fastapi.exceptions import HTTPException

LIMIT = 10
WINDOW_SECONDS = 60


def check_transform_rate_limit(
    redis,
    user_id: UUID,
    count: int,
):
    key = f"rate_limit:transform:{user_id}"

    current = redis.incrby(key, count)

    if current == count:
        redis.expire(key, WINDOW_SECONDS)

    if current > LIMIT:
        ttl = redis.ttl(key)
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded: 10 transformations per minute",
            headers={"Retry-After": str(ttl)},
        )