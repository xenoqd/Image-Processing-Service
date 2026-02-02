from fastapi import FastAPI

from backend.db.session import init_db
from backend.api.v1.auth.auth import auth_router
from backend.api.v1.image.image import image_router

app = FastAPI()


@app.on_event("startup")
async def on_startup():
    await init_db()


app.include_router(auth_router)
app.include_router(image_router)
