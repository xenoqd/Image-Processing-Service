import cloudinary
import cloudinary.uploader

from backend.core.config import settings

cloudinary.config(
    cloud_name=settings.CLOUD_NAME,
    api_key=settings.CLOUD_API_KEY,
    api_secret=settings.CLOUD_API_KEY_SECRET,
    secure=True,
)


async def upload_to_cloudinary(file_bytes: bytes, filename: str):
    result = cloudinary.uploader.upload(file_bytes, folder="my_images")
    return {
        "url": result["secure_url"],
        "public_id": result["public_id"],
        "format": result["format"],
        "width": result["width"],
        "height": result["height"],
    }
