# 온라인 셀러 통합 관리 시스템 (부트캠프 파이널)

여러 마켓(쿠팡, 네이버 등)에 상품을 한 번에 올리고, 주문·매출·CS를 한 곳에서 관리하는 웹 서비스예요.
개발 중에는 실제 마켓 대신 **가짜 마켓 서버**(`mock-markets/`)에 연결해요.

## 폴더 구조

```
.
├─ docker-compose.yml      전부 한 번에 켜는 설정
├─ .env.example            환경 변수 예시 (복사해서 .env 로)
├─ docs/                   팀이 같이 정하는 약속 (데이터 모양, 포트)
├─ frontend/               화면 (Next.js)
│   ├─ app/                페이지: 대시보드, products, orders, sales, cs
│   ├─ components/         공통 컴포넌트
│   └─ lib/api.js          백엔드 호출은 여기서만
├─ backend/                서버 (FastAPI)
│   └─ app/
│       ├─ main.py         시작점
│       ├─ config/         설정(settings.py), DB 연결(database.py)
│       ├─ apis/           주소(엔드포인트)만. 요청 받고 services 호출 후 돌려주기
│       ├─ services/       실제 처리 로직
│       │   └─ markets/    마켓별 어댑터 (마켓과 통신하는 유일한 통로)
│       ├─ models/         DB 테이블 (SQLAlchemy)
│       └─ schemas/        요청·응답 모양 (pydantic)
└─ mock-markets/           가짜 마켓 (외부 회사 역할), 모두 새로 만들 예정
    ├─ coupang/            포트 4001
    ├─ naver/              4002
    ├─ elevenst/           4003
    ├─ gmarket/            4004
    └─ musinsa/            4005
```

apis, services, models, schemas 안의 파일은 기능별로 같은 이름을 써요: `markets`, `products`, `orders`, `sales`, `cs`.
예를 들어 상품 등록 담당은 `apis/products.py`, `services/products.py`, `models/products.py`, `schemas/products.py` 네 파일을 맡아요.
기능 이름은 PRD 제안 기준이라, 팀에서 확정되면 파일 이름을 바꿔도 돼요.

## 실행

준비물: Docker Desktop

```bash
cp .env.example .env        # 처음 한 번
docker compose up --build   # 전부 켜기
```

- 화면: http://localhost:3000
- API 문서: http://localhost:8000/docs
- 가짜 마켓 주소는 `docs/ports.md` 참고 (마켓을 만든 뒤 docker-compose.yml 에서 주석을 풀어야 켜져요)

Docker 없이 하나만 켜고 싶을 때
- 백엔드: `cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload`
- 프론트: `cd frontend && npm install && npm run dev`
- 가짜 마켓 하나: `cd mock-markets/coupang && node server.js`

## 팀 규칙

1. **자기 기능 파일에서만 작업해요.** 다른 사람 폴더를 고쳐야 하면 먼저 말하기.
2. **마켓은 `services/markets` 로만 불러요.** 다른 기능이 마켓 주소를 직접 부르지 않기.
3. **우리 서비스는 가짜 마켓 폴더의 파일을 직접 읽지 않아요.** 꼭 API(주소)로만. 그래야 나중에 실제 마켓으로 주소만 바꿔서 연결돼요.
4. **기능끼리 주고받는 모양은 `docs/data-model.md` 기준이에요.** 바꿀 땐 팀에 먼저 공유.
5. **비밀 값(API 키, 비밀번호)은 `.env` 에만.** `.env` 는 깃허브에 안 올라가요.
6. **`main` 에 바로 올리지 않아요.** `feature/모듈-작업` 브랜치 → Pull Request → 1명 확인 후 합치기.
