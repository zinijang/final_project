# 우리 표준 데이터 모양

모든 모듈과 어댑터가 주고받는 "우리 서비스 안의 모양"이에요. 마켓별 JSON은 어댑터 안에서만 쓰고, 밖으로는 이 모양으로 바꿔서 내보내요.
1주차에 팀 전체가 같이 정하고, 바꿀 때는 팀에 먼저 말해 주세요.

## 상품 (Product) — 원본 1개
| 필드 | 타입 | 설명 |
| --- | --- | --- |
| id | int | 우리 상품 번호 |
| name | str | 상품명 |
| brand | str | 브랜드 |
| category | str | 우리 카테고리 (마켓 카테고리는 어댑터가 매칭) |
| images | list[str] | 이미지 주소, 첫 번째가 대표 |
| options | list[Option] | 색상·사이즈 등 옵션별 가격·재고 |
| notices | dict | 상품정보제공고시 (항목: 내용) |

## 마켓 등록 (Listing) — 상품 1개 × 마켓 N개
| 필드 | 타입 | 설명 |
| --- | --- | --- |
| product_id | int | 원본 상품 |
| market | str | coupang, naver, elevenst, gmarket |
| market_product_id | str | 마켓이 준 번호 |
| status | str | DRAFT, IN_REVIEW, APPROVED, DENIED |
| reasons | list[str] | 반려 사유 |

## 주문 (Order)
| 필드 | 타입 | 설명 |
| --- | --- | --- |
| market | str | 어느 마켓 주문인지 |
| market_order_id | str | 마켓 주문번호 |
| ordered_at | datetime | 주문 시각 (KST) |
| status | str | NEW, CONFIRMED, SHIPPING, DONE, CANCELED |
| items | list | 상품, 옵션, 수량, 금액(원, 정수) |
| receiver | dict | 받는 분 (개인정보: 화면·로그에 그대로 찍지 않기) |
