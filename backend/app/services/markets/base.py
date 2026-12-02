"""모든 마켓 어댑터가 지켜야 하는 약속.
기능 모듈은 이 함수들만 불러요. 마켓마다 JSON 모양이 달라도, 여기서 나가고 들어오는 모양은 '우리 표준 모양'이에요.
"""
from abc import ABC, abstractmethod


class MarketAdapter(ABC):
    market: str  # "coupang", "naver" ...

    @abstractmethod
    async def register_product(self, product: dict) -> dict:
        """우리 표준 상품 → 마켓 등록. 반환: {"market_product_id": ..., "status": ...}"""

    @abstractmethod
    async def get_product_status(self, market_product_id: str) -> dict:
        """반환: {"status": "APPROVED|DENIED|IN_REVIEW", "reasons": [...]}"""

    @abstractmethod
    async def fetch_orders(self, date_from: str, date_to: str) -> list[dict]:
        """마켓 주문 → 우리 표준 주문 목록"""
