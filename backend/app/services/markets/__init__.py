"""마켓 어댑터 모음. 마켓을 추가하면 ADAPTERS 에 한 줄 추가."""
from .base import MarketAdapter
from .coupang import CoupangAdapter

ADAPTERS: dict[str, MarketAdapter] = {
    "coupang": CoupangAdapter(),
    # "naver": NaverAdapter(),
    # "musinsa": MusinsaAdapter(),
}


def get_adapter(market: str) -> MarketAdapter | None:
    return ADAPTERS.get(market)
