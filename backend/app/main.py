"""FastAPI 시작점."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.apis.router import api_router

app = FastAPI(title="셀러 통합 관리 API")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])
app.include_router(api_router)
