from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import user_router

app = FastAPI(
    title="FastAPI Project",
    description="Hệ thống quản lý người dùng với FastAPI và PostgreSQL",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Cho phép tất cả các nguồn gốc (có thể thay đổi theo nhu cầu)
    allow_credentials=True,
    allow_methods=["*"],  # Cho phép tất cả các phương thức HTTP
    allow_headers=["*"],  # Cho phép tất cả các tiêu đề HTTP
)

app.include_router(user_router.router)  # Đăng ký router cho các endpoint liên quan đến người dùng

@app.get("/", tags=["root"])
async def root():
    return {
        "status": "healthy",
        "message": "Hệ thống quản lý người dùng đang hoạt động bình thường!"
    }