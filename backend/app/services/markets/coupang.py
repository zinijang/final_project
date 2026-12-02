"""쿠팡(형) 어댑터. 개발 중엔 가짜 쿠팡(mock-markets/coupang), 실제 연결 땐 .env 의 주소와 키만 바꿔요.
서명: 쿠팡 공식 HMAC 방식 (CEA algorithm=HmacSHA256). 가짜 쿠팡도 같은 방식으로 검사하게 만드세요.
"""
import hashlib
import hmac
import json
from datetime import datetime, timezone

import httpx

from app.config.settings import settings
from .base import MarketAdapter

SELLER_PRODUCTS = "/v2/providers/seller_api/apis/api/v1/marketplace/seller-products"


def authorization(method: str, path_with_query: str) -> str:
    path, _, query = path_with_query.partition("?")
    signed_date = datetime.now(timezone.utc).strftime("%y%m%dT%H%M%SZ")
    message = signed_date + method + path + query
    signature = hmac.new(settings.coupang_secret_key.encode(), message.encode(), hashlib.sha256).hexdigest()
    return (f"CEA algorithm=HmacSHA256, access-key={settings.coupang_access_key}, "
            f"signed-date={signed_date}, signature={signature}")


async def call(method: str, path_with_query: str, body: dict | None = None) -> httpx.Response:
    headers = {
        "Content-Type": "application/json;charset=UTF-8",
        "Authorization": authorization(method, path_with_query),
        "X-Requested-By": settings.coupang_vendor_id,
    }
    async with httpx.AsyncClient(base_url=settings.coupang_base_url, timeout=10) as client:
        return await client.request(method, path_with_query, headers=headers,
                                    content=json.dumps(body, ensure_ascii=False) if body else None)


class CoupangAdapter(MarketAdapter):
    market = "coupang"

    async def register_product(self, product: dict) -> dict:
        raise NotImplementedError("우리 표준 상품 → 쿠팡 등록 JSON 변환을 여기에")

    async def get_product_status(self, market_product_id: str) -> dict:
        r = await call("GET", f"{SELLER_PRODUCTS}/{market_product_id}")
        data = r.json().get("data") or {}
        return {"status": data.get("statusName"), "raw": data}

    async def fetch_orders(self, date_from: str, date_to: str) -> list[dict]:
        v = settings.coupang_vendor_id
        r = await call("GET", f"/v2/providers/openapi/apis/api/v5/vendors/{v}/ordersheets"
                              f"?createdAtFrom={date_from}%2B09:00&createdAtTo={date_to}%2B09:00&status=ACCEPT&maxPerPage=50")
        return r.json().get("data") or []  # TODO: 우리 표준 주문 모양으로 변환
