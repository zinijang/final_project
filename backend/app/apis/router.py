"""모든 API 를 한 곳에서 묶어요. 새 API 파일을 만들면 여기에 한 줄 추가."""
from fastapi import APIRouter

from app.apis import cs, markets, orders, products, sales

api_router = APIRouter(prefix="/api")
api_router.include_router(markets.router, prefix="/markets", tags=["마켓 연동"])
api_router.include_router(products.router, prefix="/products", tags=["상품 등록"])
api_router.include_router(orders.router, prefix="/orders", tags=["주문·재고"])
api_router.include_router(sales.router, prefix="/sales", tags=["매출·정산"])
api_router.include_router(cs.router, prefix="/cs", tags=["CS·리뷰"])


@api_router.get("/health")
def health():
    return {"ok": True}
