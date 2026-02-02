from fastapi import APIRouter, Depends, File, UploadFile

from sqlalchemy.ext.asyncio import AsyncSession
from PIL import Image as PILImage
from io import BytesIO
from uuid import UUID

from backend.core.dependencies.current_user import get_current_user
from backend.core.dependencies.redis import redis_dep

from backend.schemas.transformations import Transformations
from backend.services.image_service import ImageService

from backend.infrastructure.redis.rate_limit import check_transform_rate_limit

from backend.db.session import get_session

image_router = APIRouter(prefix="/images", tags=["Images"])


@image_router.post("/")
async def upload_image(
    file: UploadFile = File(...),
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user),
):
    content = await file.read()
    img = PILImage.open(BytesIO(content))
    image = await ImageService.upload_image(
        session=session,
        user_id=user.id,
        file_bytes=content,
        filename=file.filename,
        width=img.width,
        height=img.height,
        size=len(content),
        format=img.format.lower(),
    )
    return image


@image_router.post("/{image_id}/transform")
async def transform(
    image_id: UUID,
    data: Transformations,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user),
    redis=Depends(redis_dep),
):
    check_transform_rate_limit(redis, user.id, 1)

    image = await ImageService.transform_image(session, image_id, data)
    return image


@image_router.get("/retrieve/")
async def retrieve(
    image_id: UUID,
    session: AsyncSession = Depends(get_session),
):

    image = await ImageService.get_image(session, image_id)
    return image


@image_router.get("/")
async def list_images(
    page: int = 1,
    limit: int = 10,
    session: AsyncSession = Depends(get_session),
    user=Depends(get_current_user),
):
    images = await ImageService.list_images(
        session=session,
        user_id=user.id,
        page=page,
        limit=limit,
    )
    return images
