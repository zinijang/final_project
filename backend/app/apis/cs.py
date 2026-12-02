"""CS·리뷰 API. 담당: (이름 적기)"""
from fastapi import APIRouter

router = APIRouter()


@router.get("/ping")
def ping():
    return {"api": "cs", "ok": True}
