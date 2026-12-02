"""환경 변수 모음. 값은 루트의 .env 에서 들어와요."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "mysql+pymysql://root:devpass@localhost:3306/seller"

    coupang_base_url: str = "http://localhost:4001"
    coupang_access_key: str = "test-access-key"
    coupang_secret_key: str = "test-secret-key"
    coupang_vendor_id: str = "A00012345"
    naver_base_url: str = "http://localhost:4002"
    elevenst_base_url: str = "http://localhost:4003"
    gmarket_base_url: str = "http://localhost:4004"
    musinsa_base_url: str = "http://localhost:4005"

    llm_api_key: str = ""


settings = Settings()
