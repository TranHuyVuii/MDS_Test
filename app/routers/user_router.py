from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db_session
from app.schemas.user_schema import UserCreate, UserChangePassword, UserResponse
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user_endpoint(
    user_in: UserCreate,
    session: AsyncSession = Depends(get_db_session)
):
    user_repo = UserRepository(session)
    user_service = UserService(user_repo)

    return await user_service.register_user(user_in)

@router.get("/{user_id}", response_model=UserResponse)
async def get_user_endpoint(
    user_id: int,
    session: AsyncSession = Depends(get_db_session)
):
    user_repo = UserRepository(session)
    user_service = UserService(user_repo)

    return await user_service.get_user_by_id(user_id)

@router.get("/by-email/{email}", response_model=UserResponse)
async def get_user_by_email_endpoint(
    email: str,
    session: AsyncSession = Depends(get_db_session)
):
    user_repo = UserRepository(session)
    user_service = UserService(user_repo)

    return await user_service.get_user_by_email(email)

@router.patch("/{user_id}/password", status_code=status.HTTP_200_OK)
async def change_password_endpoint(
    user_id: int,
    payload: UserChangePassword,
    session: AsyncSession = Depends(get_db_session)
):
    user_repo = UserRepository(session)
    user_service = UserService(user_repo)

    await user_service.change_password(user_id, payload.old_password, payload.new_password)
    return {"message": "Đổi mật khẩu thành công!"}
