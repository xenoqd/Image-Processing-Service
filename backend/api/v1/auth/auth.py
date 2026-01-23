from backend.services.auth_services import AuthService
from backend.schemas.user import UserCreate, UserRead, UserLogin
from backend.db.session import get_session

from sqlalchemy.ext.asyncio import AsyncSession

from fastapi import APIRouter, Depends, Response


auth_router = APIRouter()

@auth_router.post("/register", response_model=UserRead)
async def register(
    data: UserCreate,
    response: Response,
    session: AsyncSession = Depends(get_session)
    ):
    user = await AuthService.register(response, data, session)
    return user

@auth_router.post("/login", response_model=UserRead)
async def login(
    data: UserLogin,
    response: Response,
    session: AsyncSession = Depends(get_session)
    ):
    user = await AuthService.login(response, data, session)
    return user
