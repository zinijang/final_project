"""주문·재고 + 대시보드 API. 담당: (이름 적기)"""
from fastapi import APIRouter

router = APIRouter()


@router.get("/ping")
def ping():
    return {"api": "orders", "ok": True}
