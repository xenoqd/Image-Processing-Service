from sqlmodel.ext.asyncio.session import AsyncSession
from backend.models.image import Image
from sqlmodel import select, func
from uuid import UUID

class ImageRepository:
    @staticmethod
    async def create(session: AsyncSession, image: Image):
        session.add(image)
        await session.commit()
        await session.refresh(image)
        return image

    @staticmethod
    async def get_image_by_id(session: AsyncSession, image_id: UUID):
        query = select(Image).where(Image.id == image_id)
        result = await session.execute(query)
        image = result.scalar_one_or_none()
        return image

    @staticmethod
    async def list_images_by_user(session: AsyncSession, user_id: UUID, limit: int, offset: int):
        query = ( 
            select(Image)
            .where(Image.user_id == user_id)
            .order_by(Image.created_at.desc())
            .limit(limit)
            .offset(offset)
        )

        result = await session.execute(query)
        return result.scalars().all()

    @staticmethod
    async def count_images_by_user(
        session: AsyncSession,
        user_id: UUID
    ):
        result = await session.execute(
            select(func.count())
            .select_from(Image)
            .where(Image.user_id == user_id)
        )
        return result.scalar()
