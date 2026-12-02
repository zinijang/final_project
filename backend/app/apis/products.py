"""상품 등록 (등록 변환 에이전트) API. 담당: (이름 적기)"""
from fastapi import APIRouter

router = APIRouter()


@router.get("/ping")
def ping():
    return {"api": "products", "ok": True}
