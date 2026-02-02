from backend.repositories.image_repository import ImageRepository

from backend.infrastructure.cloudinary.cloudinary_storage import upload_to_cloudinary
from backend.schemas.transformations import Transformations
from backend.storage.cloudinary import build_transform_url
from backend.schemas.image import ImageOut
from backend.models.image import Image

from sqlmodel.ext.asyncio.session import AsyncSession
from uuid import UUID, uuid4

from fastapi.exceptions import HTTPException
from fastapi import status

class ImageService:
    @staticmethod
    async def upload_image(
        session: AsyncSession,
        user_id: UUID,
        file_bytes: bytes,
        filename: str,
        width: int,
        height: int,
        size: int,
        format: str,
    ):
        image_id = uuid4()

        result = await upload_to_cloudinary(file_bytes, filename)
        path = result["url"]

        image = Image(
            id=image_id,
            user_id=user_id,
            storage_path=path,
            original_filename=filename,
            format=format,
            width=width,
            height=height,
            size_bytes=size,
        )

        await ImageRepository.create(session, image)
        return image

    @staticmethod
    async def transform_image(
        session: AsyncSession,
        image_id: UUID,
        data: Transformations
    ):
        image = await ImageRepository.get_image_by_id(session, image_id)
        if not image:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")

        url = build_transform_url(image.storage_path, data)

        return {
            "image_id": image.id,
            "original_url": image.storage_path,
            "transformed_url": url
        }

    @staticmethod
    async def get_image(
        session: AsyncSession,
        image_id: UUID,
    ):
        image = await ImageRepository.get_image_by_id(session, image_id)
        if not image:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")

        return ImageOut(
            id = image.id,
            url = image.storage_path,
            width=image.width,
            height=image.height,
            format=image.format,
            size_bytes=image.size_bytes,
            created_at=image.created_at
        )

    @staticmethod
    async def list_images(
        session: AsyncSession,
        user_id: UUID,
        page: int,
        limit: int
    ):
        if page < 1:
            page = 1
        if limit > 100:
            limit = 100
        
        offset = (page - 1) * limit

        items = await ImageRepository.list_images_by_user(
            user_id=user_id,
            session=session,
            limit=limit,
            offset=offset
        )

        total = await ImageRepository.count_images_by_user(session,user_id)

        return {
            "page": page,
            "limit": limit,
            "total": total,
            "items": items
        }

