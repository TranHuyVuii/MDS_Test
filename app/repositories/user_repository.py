from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user_model import User

class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session
    async def get_user_by_email(self, email: str) -> User | None:
        query = select(User).where(User.email == email)
        result = await self.session.execute(query)
        return result.scalars().first()
    async def create_user(self, user: User) -> User:
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        
        return user
    async def get_user_by_id(self, user_id: int) -> User | None:
        user = await self.session.get(User, user_id)
        return user
    async def update_password(self, user: User, new_password: str) -> User:
        user.password = new_password
        await self.session.commit()
        await self.session.refresh(user)
        return user