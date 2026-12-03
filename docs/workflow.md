# 작업 가이드 (팀원 공유용)

기능을 만들 때 **매번 이 순서대로** 하면 돼요. 설치·실행 방법은 [README](../README.md)를, 데이터 모양은 [data-model.md](data-model.md)를, 포트는 [ports.md](ports.md)를 보세요.
이 문서를 바꿀 때도 Pull Request로 합의해요.

---

## 1. 하루 작업 흐름 (체크리스트)

```
[ ] 1. main 최신으로 받기          git switch main && git pull
[ ] 2. 내 브랜치 만들기/이어가기     git switch -c feature/<기능>-<작업>
[ ] 3. 켜기                        docker compose up --build
[ ] 4. (큰 작업이면) 계획서 쓰기    plans/<기능>-<작업>.md
[ ] 5. 내 기능 파일에서만 작업
[ ] 6. 내 것만 바뀌었는지 확인       git status / git diff
[ ] 7. 커밋 → 푸시 → Pull Request
[ ] 8. 리뷰 1명 받고 합치기 → 브랜치 삭제
```

오래 걸리는 브랜치는 중간에 main을 받아 와서 충돌을 미리 줄여요.

```bash
git switch main && git pull
git switch feature/<내 브랜치>
git merge main
```

---

## 2. 누가 어떤 파일을 맡나요

기능 이름은 `markets`, `products`, `orders`, `sales`, `cs` 다섯 개예요. 담당자 이름은 확정되면 채워 주세요.

| 기능 | 담당 | 백엔드 파일 | 프론트 폴더 |
| --- | --- | --- | --- |
| markets (마켓 연결·어댑터) | (이름) | `apis/markets.py` `services/markets/` `models/markets.py` `schemas/markets.py` | — |
| products (상품 등록) | (이름) | `apis/products.py` `services/products.py` `models/products.py` `schemas/products.py` | `app/products/` |
| orders (주문) | (이름) | `apis/orders.py` … | `app/orders/` |
| sales (매출) | (이름) | `apis/sales.py` … | `app/sales/` |
| cs (문의·CS) | (이름) | `apis/cs.py` … | `app/cs/` |
| Docker·설정 | (이름) | `Dockerfile` `docker-compose.yml` `.env.example` | — |

### 여러 사람이 같이 쓰는 파일 (고치기 전에 말하기)

| 파일 | 왜 조심하나요 | 어떻게 하나요 |
| --- | --- | --- |
| `docs/*.md` | 팀 약속이에요 | 팀 채팅에 먼저 공유 → PR로 변경 |
| `backend/app/apis/router.py` | 모든 기능의 주소가 모여요 | 내 기능 한 줄만 추가, 다른 줄은 건드리지 않기 |
| `backend/app/main.py`, `config/` | 서버 전체에 영향 | 담당자에게 요청 |
| `backend/app/services/markets/base.py` | 모든 마켓 어댑터의 틀 | markets 담당자와 상의 |
| `frontend/lib/api.js` | 백엔드 호출이 모두 여기 | 내 기능 함수만 추가 |
| `frontend/components/` | 공통 컴포넌트 | 새로 만들기는 OK, 기존 것 수정은 말하기 |
| `requirements.txt`, `package.json` | 모두 다시 빌드해야 해요 | 추가 후 팀에 알리기 |
| `Dockerfile`, `docker-compose.yml` | 담당자 전용 | 담당자에게 요청 |

---

## 3. 브랜치·커밋·PR 규칙

### 브랜치 이름

```
feature/<기능>-<작업>     새 기능      예) feature/products-register
fix/<기능>-<작업>         버그 수정    예) fix/orders-status-mapping
docs/<내용>              문서만       예) docs/data-model-order
```

### 커밋 메시지

`<종류>(<기능>): 한 일` 모양으로 한 줄 써요.

| 종류 | 언제 |
| --- | --- |
| `feat` | 기능 추가 |
| `fix` | 버그 수정 |
| `docs` | 문서 |
| `refactor` | 동작은 같고 코드 정리 |
| `test` | 테스트 |
| `chore` | 설정, 라이브러리 등 |

```
feat(products): 상품 등록 API 추가
fix(orders): 쿠팡 주문 상태 변환 오류 수정
docs(data-model): Order에 배송비 필드 추가
```

### Pull Request

- 하나의 PR에는 **하나의 작업**만 담아요. 300줄이 넘으면 나눌 수 있는지 먼저 생각해 보세요.
- 리뷰어는 1명 이상. 리뷰어는 하루 안에 봐 주세요.
- 합친 뒤 브랜치는 삭제해요.

PR 설명은 아래를 복사해서 채워요.

```markdown
## 무엇을 했나요
- 

## 어떻게 확인했나요
- [ ] docker compose up --build 로 켜서 확인
- [ ] http://localhost:8000/docs 에서 API 호출해 봄
- [ ] 화면에서 확인 (스크린샷 첨부)

## 다른 사람에게 영향이 있나요
- [ ] 없음
- [ ] docs/ 약속 변경 (어떤 파일: )
- [ ] 공통 파일 수정 (어떤 파일: )
- [ ] 라이브러리 추가 → 다시 빌드 필요
- [ ] .env.example 값 추가 → 각자 .env 에 추가 필요
```

### 리뷰어가 보는 것

- [ ] 내 기능 파일 밖을 고치지 않았나 (고쳤다면 미리 말했나)
- [ ] 마켓을 `services/markets` 밖에서 직접 부르지 않나
- [ ] 주고받는 모양이 `docs/data-model.md` 와 같나
- [ ] 비밀 값, 개인정보(받는 분 이름·전화·주소)가 코드나 로그에 없나
- [ ] 켜서 실제로 동작하나

---

## 4. 코드 약속

### 백엔드 (FastAPI)

요청 하나가 지나가는 길은 항상 같아요.

```
apis/<기능>.py      주소만. 요청 받고 → services 부르고 → 돌려주기
    ↓
services/<기능>.py  실제 처리 로직
    ↓                 ↘
models/<기능>.py     services/markets/<마켓>.py
(DB 테이블)           (마켓과 통신하는 유일한 통로)
```

- `apis/` 에는 로직을 넣지 않아요. 계산·판단은 `services/` 에서.
- 요청·응답 모양은 `schemas/` 의 pydantic 모델로 정해요.
- 다른 기능의 데이터가 필요하면 그 기능의 `services` 함수를 불러요. 남의 `models` 를 직접 고치지 않아요.
- 시간은 KST, 금액은 원 단위 정수예요.

### 마켓 어댑터

- 마켓마다 `services/markets/<마켓>.py` 하나, 모두 `base.py` 의 틀을 따라요.
- 마켓 JSON은 어댑터 **안에서만** 써요. 밖으로는 `data-model.md` 모양으로 바꿔서 내보내요.
- 마켓 주소는 `.env` 의 `<마켓>_BASE_URL` 로만 받아요. 코드에 `localhost:4001` 같은 주소를 직접 쓰지 않아요.
- 마켓 상태값 → 우리 상태값 변환은 `docs/status-mapping.md` 기준이에요.

### 프론트엔드 (Next.js)

- 백엔드 호출은 `lib/api.js` 를 통해서만 해요. 페이지에서 `fetch` 를 직접 쓰지 않아요.
- 백엔드가 아직 없으면 `mocks/` 의 고정 응답으로 먼저 화면을 만들어요. 응답 모양은 `docs/api-spec.md` 기준이에요.
- 받는 분 정보는 화면에서 가려서 보여 줘요 (예: `홍*동`, `010-****-1234`).

### 가짜 마켓 (mock-markets)

- 외부 회사 역할이에요. 우리 서비스는 이 폴더의 파일을 **직접 읽지 않고** API로만 불러요.
- 초기 데이터는 `seed/` 에 (깃허브에 올라감), 실행 중 데이터는 `data.json` 에 (안 올라감) 저장돼요.
- 데이터가 꼬이면 `data.json` 을 지우고 다시 켜면 `seed/` 로 초기화돼요.

---

## 5. 작업 계획서 (plans/)

DB 구조, 어댑터 틀, API 모양처럼 **다른 사람에게 영향이 있는 작업**은 시작 전에 계획서를 써요. 작은 작업은 안 써도 돼요.
파일 이름은 `plans/<기능>-<작업>.md`, 길이는 반 페이지~한 페이지면 충분해요.

```markdown
# <작업 이름>

- 담당: 
- 기간: 12/__ ~ 12/__
- 관련 PRD 항목: 

## 하려는 것
한두 줄로.

## 바뀌는 것
- 새로 만드는 파일:
- 고치는 파일:
- 다른 사람에게 영향: (없음 / 누구에게 무엇이)

## 정해야 할 것
- [ ] 

## 끝났다고 보는 기준
- [ ] 
```

끝나면 새로 정한 약속만 `docs/` 에 옮겨 적고, 계획서는 `plans/done/` 으로 옮겨요.

---

## 6. AI 코딩 도구 쓸 때

범위를 정해 주지 않으면 AI가 남의 파일까지 고쳐요. 요청할 때 아래처럼 시작하세요.

```
나는 <기능> 담당이야. 이번 작업은 <작업 내용>이야.
- 수정해도 되는 파일: backend/app/*/<기능>.py, frontend/app/<기능>/
- 그 밖의 파일은 고치지 말고, 필요하면 바꿀 내용만 보여 줘.
- 데이터 모양은 docs/data-model.md 를 따라.
- 마켓 호출은 services/markets 의 어댑터만 써.
```

끝나면 꼭 확인해요.

```bash
git status      # 내 것이 아닌 파일이 바뀌지 않았나
git diff        # 무엇이 바뀌었나 한 번 읽어 보기
```

---

## 7. 막혔을 때

| 증상 | 먼저 해 볼 것 |
| --- | --- |
| 화면·API가 안 뜸 | `docker compose ps` 로 떠 있는지 → `docker compose logs -f <서비스>` 로 오류 확인 |
| 라이브러리를 못 찾음 (`ModuleNotFoundError`, `Cannot find module`) | `docker compose up --build` |
| 다른 사람 PR 합친 뒤 오류 | `git pull` 후 `.env.example` 과 내 `.env` 비교 → `docker compose up --build` |
| 포트가 이미 사용 중 | 내 컴퓨터에서 같은 포트를 쓰는 프로그램 끄기, 안 되면 담당자에게 |
| DB 테이블이 없음 | 백엔드가 켜진 뒤에 생겨요. `docker compose logs backend` 확인 |
| 가짜 마켓 데이터가 이상함 | 해당 마켓의 `data.json` 삭제 후 재시작 |
| git 충돌 | 혼자 해결이 어려우면 그 파일 담당자와 같이 보기. 남의 코드를 지우는 쪽으로 해결하지 않기 |

30분 넘게 막히면 혼자 붙잡지 말고 팀 채팅에 **증상 + 오류 메시지 + 해 본 것**을 올려 주세요.
