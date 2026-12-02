# 가짜 마켓: 쿠팡형 (포트 4001)

담당: (이름 적기)

- 새로 만들 예정이에요.
- 쿠팡 개발자 센터(https://developers.coupang.com) 공식 문서를 기준으로 경로, 인증(HMAC 서명), 요청·응답 JSON 모양을 맞춰요. 문서로 확인 못 한 건 이 README 에 "추정"이라고 적어 두세요.
- 백엔드의 `backend/app/services/markets/coupang.py` 가 이 서버를 불러요. 서명 방식과 경로를 그 파일과 맞춰 주세요.
- 포트는 환경 변수 PORT 로 받고, 기본값은 4001 로 해 주세요.
- 다 만들면 루트 `docker-compose.yml` 에서 market-coupang 부분의 주석(#)을 풀어요.
- 저장 데이터 파일(data.json)은 깃허브에 올라가지 않아요(.gitignore).
