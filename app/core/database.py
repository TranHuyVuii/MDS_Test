from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from typing import AsyncGenerator

# Địa chỉ kết nối đến cơ sở dữ liệu PostgreSQL
DATABASE_URL = "postgresql+asyncpg://postgres:123456@localhost:5432/project1"

# Tạo engine bất đồng bộ cho cơ sở dữ liệu
engine = create_async_engine(DATABASE_URL, echo=True)

# Tạo một sessionmaker bất đồng bộ với các tùy chọn
async_session = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Hàm này tạo ra một generator bất đồng bộ để lấy phiên làm việc với cơ sở dữ liệu.

    Trả về:
        AsyncGenerator[AsyncSession, None]: Một generator bất đồng bộ cung cấp phiên làm việc với cơ sở dữ liệu.
    """
    # Mở một phiên làm việc với cơ sở dữ liệu
    async with async_session() as session:
        # Trả về phiên làm việc
        yield session
