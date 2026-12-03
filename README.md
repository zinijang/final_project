# 온라인 셀러 통합 관리 시스템 (부트캠프 파이널)

여러 마켓(쿠팡, 네이버 등)에 상품을 한 번에 올리고, 주문·매출·CS를 한 곳에서 관리하는 웹 서비스예요.
개발 중에는 실제 마켓 대신 **가짜 마켓 서버**(`mock-markets/`)에 연결해요.
상품은 우리 표준 모양으로 한 번 입력하면 마켓별 양식으로 자동 변환해서 등록해요. 반려되면 사유를 보여 주고, 반려를 자동으로 고쳐 다시 등록하는 기능은 이후 목표예요.
제품 설명과 요구사항은 [`docs/PRD.md`](docs/PRD.md)를 보세요.

## 기술 스택

| 영역 | 사용 기술 |
| --- | --- |
| 프론트엔드 | Next.js |
| 백엔드(서버) | FastAPI (단일 서버, 기능별 파일로 나눔) |
| DB | MySQL 8.0 |
| 가짜 마켓 | Node.js (마켓마다 별도 서버) |
| 실행 | Docker Compose (배포 전까지 전부 Docker로 묶어서 실행·확인) |
| 배포(예정) | AWS EC2 + Docker Compose + Nginx. 첫 배포는 12월 말(IP 주소), 도메인·HTTPS는 1월 초 |

## 폴더 구조

`(예정)`은 아직 없고 앞으로 만들 항목이에요.

```
.
├─ README.md
├─ CLAUDE.md               AI 코딩 도구가 읽는 프로젝트 규칙 (예정)
├─ docker-compose.yml      전부 한 번에 켜는 설정 (담당자만 수정)
├─ .env.example            환경 변수 예시 (복사해서 .env 로)
├─ docs/                   팀이 같이 지키는 약속 (오래 유지하는 문서)
│   ├─ workflow.md         작업 순서·브랜치·PR·코드 약속 (작업 전에 꼭 읽기)
│   ├─ PRD.md              요구사항 복사본. 원본 링크와 기준 날짜는 파일 맨 위에 (예정)
│   ├─ data-model.md       우리 표준 데이터 모양
│   ├─ ports.md            포트 표
│   ├─ api-spec.md         프론트↔백엔드 API 명세, 화면별 응답 모양 (예정)
│   ├─ status-mapping.md   마켓 상태값 → 우리 상태값 변환표 (예정)
│   └─ mock-data.md        가짜 데이터 시나리오 (예정)
├─ plans/                  진행 중인 작업 계획서 (예정)
│   └─ done/               끝난 계획서
├─ frontend/               화면 (Next.js)
│   ├─ Dockerfile
│   ├─ app/                페이지: 대시보드, products, orders, sales, cs
│   ├─ components/         공통 컴포넌트
│   ├─ lib/api.js          백엔드 호출은 여기서만
│   └─ mocks/              백엔드 연결 전 화면 개발용 고정 예시 응답 (예정)
├─ backend/                서버 (FastAPI)
│   ├─ Dockerfile
│   ├─ alembic/            DB 변경 이력 관리 (사용하기로 하면) (예정)
│   ├─ tests/
│   │   └─ fixtures/       마켓 응답 예시 JSON (예정)
│   └─ app/
│       ├─ main.py         시작점
│       ├─ config/         설정(settings.py), DB 연결(database.py)
│       ├─ apis/           주소(엔드포인트)만. 요청 받고 services 호출 후 돌려주기
│       ├─ services/       실제 처리 로직
│       │   └─ markets/    마켓별 어댑터 (마켓과 통신하는 유일한 통로)
│       ├─ agents/         AI 에이전트 공통 틀과 에이전트별 파일 (예정)
│       ├─ models/         DB 테이블 (SQLAlchemy)
│       └─ schemas/        요청·응답 모양 (pydantic)
└─ mock-markets/           가짜 마켓 (외부 회사 역할), 모두 새로 만들 예정
    ├─ _shared/            5개 마켓이 함께 쓰는 상품 목록·이미지 (예정)
    ├─ coupang/            포트 4001
    │   ├─ seed/           초기 가짜 데이터 (깃허브에 올림) (예정)
    │   └─ data.json       실행 중 저장되는 데이터 (깃허브에 안 올라감, 자동 생성)
    ├─ naver/              4002
    ├─ elevenst/           4003
    ├─ gmarket/            4004
    └─ musinsa/            4005
```

apis, services, models, schemas 안의 파일은 기능별로 같은 이름을 써요: `markets`, `products`, `orders`, `sales`, `cs`.
예를 들어 상품 등록 담당은 `apis/products.py`, `services/products.py`, `models/products.py`, `schemas/products.py` 네 파일을 맡아요.
기능 이름은 PRD 제안 기준이라, 팀에서 확정되면 파일 이름을 바꿔도 돼요.

## 실행 (전부 Docker로)

### 처음 한 번

1. Docker Desktop을 설치하고 실행해 두세요. 고래 아이콘이 떠 있어야 해요.
2. 저장소를 받아요.
   ```bash
   git clone <저장소 주소>
   cd <저장소 폴더>
   ```
3. 환경 변수 파일을 만들어요. `.env` 는 깃허브에 올라가지 않으니 비밀 값은 여기에만 쓰세요.
   ```bash
   cp .env.example .env
   ```

### 작업을 시작할 때마다

```bash
git pull
docker compose up --build   # 전부 켜기. 바뀐 부분만 다시 만들어요
```

- 화면: http://localhost:3000
- API 문서: http://localhost:8000/docs
- 가짜 마켓 주소는 `docs/ports.md` 참고. 서버를 만든 마켓부터 `docker-compose.yml` 의 주석을 풀어야 켜져요.
- 내 코드를 고치고 저장하면 자동으로 반영돼요. 컨테이너를 직접 지우고 다시 만들 필요는 없어요.

### 자주 쓰는 Docker 명령

프로젝트 루트(`docker-compose.yml` 이 있는 폴더)에서 실행해요.

| 하고 싶은 일 | 명령 |
| --- | --- |
| 전부 켜기 | `docker compose up --build` |
| 백그라운드로 켜기 | `docker compose up -d --build` |
| DB만 켜기 | `docker compose up -d db` |
| 끄기 | `docker compose down` (DB 데이터는 남아요) |
| 한 서비스만 재시작 | `docker compose restart backend` |
| 떠 있는 서비스 보기 | `docker compose ps` |
| 로그 보기 (오류가 나면 먼저 확인) | `docker compose logs -f backend` |
| 컨테이너 안에 들어가기 | `docker compose exec backend bash` |
| 새로 빌드 (캐시 무시) | `docker compose build --no-cache` |
| DB 데이터까지 초기화 (**주의: DB가 지워져요**) | `docker compose down -v` |

바뀐 것에 따라 할 일이 달라요.

| 바뀐 것 | 할 일 |
| --- | --- |
| 코드만 | 없음 (저장하면 자동 반영) |
| `requirements.txt`, `package.json`, Dockerfile | `docker compose up --build` |
| `docker-compose.yml` | `docker compose up -d --build` |
| `.env.example` 에 새 값이 생김 | 내 `.env` 에도 같은 값을 추가한 뒤 `docker compose up -d` |

### Docker와 설정 파일 담당

- `Dockerfile` 과 `docker-compose.yml` 은 담당자 **(이름 적기)** 만 수정해요. 직접 고치지 말아 주세요.
- 새 서버·포트, 환경 변수, 설치할 프로그램, 가짜 마켓 서버 추가가 필요하면 담당자에게 알려 주세요.
- `requirements.txt` 나 `package.json` 에 라이브러리를 추가했을 때도 알려 주세요. 컨테이너를 다시 빌드해야 해요.

### DB를 워크벤치로 보기

Docker 안의 MySQL도 내 컴퓨터의 `3306` 포트로 연결돼 있어서, 평소처럼 접속하면 돼요.

| 항목 | 값 |
| --- | --- |
| Hostname | `127.0.0.1` (`localhost` 가 안 되면 이쪽) |
| Port | `3306` |
| Username | `root` |
| Password | `.env` 의 `MYSQL_ROOT_PASSWORD` |
| Default Schema | `.env` 의 `MYSQL_DATABASE` (기본 `seller`) |

- `docker compose ps` 로 `db` 가 실행 중인지 먼저 확인하세요.
- 내 컴퓨터에 MySQL이 이미 있어서 3306이 겹치면, 담당자에게 포트 변경(예: `3307`)을 요청하세요.
- 테이블은 백엔드가 실행된 뒤에 생겨요. 비어 있어도 정상일 수 있어요.
- 확인용으로만 보세요. 값을 직접 고치면 가짜 마켓과 어긋날 수 있어요. 필요하면 동기화로 다시 가져오세요.

### Docker가 내 컴퓨터에서 안 될 때만

Docker가 계속 안 되는 사람은 DB만 Docker로 켜고 나머지는 직접 실행할 수 있어요. 담당자에게 먼저 알려 주세요.

```bash
docker compose up -d db
cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload
cd frontend && npm install && npm run dev
cd mock-markets/coupang && node server.js
```

이때는 `.env` 의 주소를 `localhost` 로 바꿔야 해요. 예: `COUPANG_BASE_URL=http://localhost:4001`, DB 주소는 `localhost:3306`.

## 문서와 작업 계획

- **`docs/workflow.md`**: 작업 순서, 브랜치·커밋·PR 규칙, 계획서 양식, 막혔을 때 할 일을 모아 둔 가이드예요. 처음 작업하기 전에 한 번 읽어 주세요.
- **`docs/`**: 팀이 오래 지키는 약속이에요. 5명이 같은 파일 하나를 공유하고, 바꿀 때는 Pull Request로 합의해요. 작업 시작 전에 `git pull` 로 최신본을 받으세요.
- **`docs/PRD.md`**: 요구사항 문서의 복사본이에요. 원본은 PRD 문서 하나이고, 크게 바뀌면 복사본을 다시 만들어 올려요. 맨 위에 원본 링크와 기준 날짜를 적어 두세요.
- **`plans/`**: 기능 하나를 시작할 때 쓰는 짧은 작업 계획서예요(반 페이지~한 페이지). 팀이 같이 읽어야 하는 큰 변경(DB 구조, 어댑터 틀 등)은 꼭 쓰고, 작은 작업은 안 써도 돼요.
  - 끝나면 새로 정한 약속만 `docs/` 에 옮겨 적고, 계획서는 `plans/done/` 으로 옮겨요.
- **`CLAUDE.md`**: AI 코딩 도구가 읽는 짧은 규칙 파일이에요. README는 사람용, `CLAUDE.md` 는 AI용이에요.

## 팀 규칙

1. **자기 기능 파일에서만 작업해요.** 다른 사람 폴더를 고쳐야 하면 먼저 말하기.
2. **마켓은 `services/markets` 로만 불러요.** 다른 기능이 마켓 주소를 직접 부르지 않기.
3. **우리 서비스는 가짜 마켓 폴더의 파일을 직접 읽지 않아요.** 꼭 API(주소)로만. 그래야 나중에 실제 마켓으로 주소만 바꿔서 연결돼요.
4. **기능끼리 주고받는 모양은 `docs/data-model.md` 기준이에요.** 바꿀 땐 팀에 먼저 공유하고 Pull Request로 바꿔요.
5. **비밀 값(API 키, 비밀번호)은 `.env` 에만.** `.env` 는 깃허브에 안 올라가요.
6. **`main` 에 바로 올리지 않아요.** `feature/모듈-작업` 브랜치 → Pull Request → 1명 확인 후 합치기.
7. **`Dockerfile`, `docker-compose.yml` 은 담당자만 수정해요.** 필요한 게 생기면 알려 주세요.
8. **작업 시작 전에 `git pull`.** 오래된 사본으로 작업하면 이미 바뀐 약속대로 만들어요.
9. **AI에게 시킬 때는 수정 범위를 정해 주세요.** 내 기능 파일만 고치고, 겹치는 파일은 덮어쓰지 않고 차이만 보여 달라고 하세요. 끝나면 `git status` 로 내 것이 아닌 파일이 바뀌지 않았는지 확인해요.
