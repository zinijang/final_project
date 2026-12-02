"""마켓 연동 API. 담당: (이름 적기)"""
from fastapi import APIRouter, HTTPException

from app.services.markets import ADAPTERS, get_adapter

router = APIRouter()


@router.get("/ping")
def ping():
    return {"api": "markets", "markets": list(ADAPTERS)}


@router.get("/{market}/orders")
async def orders(market: str, date_from: str, date_to: str):
    """예: /api/markets/coupang/orders?date_from=2026-12-02&date_to=2026-12-02"""
    adapter = get_adapter(market)
    if not adapter:
        raise HTTPException(404, f"모르는 마켓: {market}")
    return await adapter.fetch_orders(date_from, date_to)
