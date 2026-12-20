<!-- 파일명 README.md | 경로 viz/northwind-insights/README.md | 목적 실행과 집계 검증 안내 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20 -->
# Northwind Insights

[대시보드](https://artiordex.github.io/web-demos/northwind-insights/) · [통계](https://artiordex.github.io/web-demos/northwind-insights/#stats) · [SQL 실습](https://artiordex.github.io/web-demos/northwind-insights/#sql)

원본 northwind-insights 커밋 `8c750b0115ffc50046881acd43af1e8418713921`의 분석 화면을 TypeScript로 이관함
배포 경로는 [docs/northwind-insights](../../docs/northwind-insights/)임
데이터와 라이브러리를 같은 사이트에서 제공하며 별도 백엔드와 외부 지도 API가 필요하지 않음

| 화면 | 기능 |
|---|---|
| Chart.js | 월별 영역, 직원·배송사·지역 막대, 분류별 선, 상품 산점도, 월별 원형, 계절 레이더, 고객 누적 막대 |
| Plotly | 주문 타임라인과 매출·재고·계절·주차별 히트맵 |
| D3 | 배송 도시 70곳의 지도와 직원 9명의 보고 관계 |
| 주문 통계 | 주문 수와 평균·최고·최저 금액, 매출·주문 상위 고객, 직원 수, 상위 상품·분류 3종, 국가·연도·월별 통계, 지연 출고와 출고일 미기록 등 15개 지표 |
| SQLite | 13개 테이블과 3개 뷰, 직접 조회와 결과 CSV 저장 |

## 집계 기준

- 주문일 2018-02 ~ 2021-09 기준이며 첫해와 마지막 해는 부분 기간임
- 주문 상세의 판매 단가 × 수량 × (1 − 할인율)을 센트 정수로 합산함 배송비를 제외하며 지표 카드의 총매출은 달러 단위 반올림임
- 주문은 선택한 범위의 고유 주문 ID를 집계함 여러 분류가 있는 주문은 각 분류에 포함되므로 분류별 주문 수의 합이 전체보다 클 수 있음
- 재고는 Product의 현재 표본을 상품당 한 번 합산함 연도별 과거 재고를 추정하지 않음 전 상품 3,119개임
- 월과 ISO 연도·주차를 구분함 지연 출고는 ShippedDate가 RequiredDate보다 늦은 경우임
- 고객은 고객 ID로 구분하며 회사명을 표시함 직원은 ID와 직책으로 표시함
- SQL 실습은 대시보드 필터와 무관한 전체 표본을 사용함 읽기 전용 조회문 1개, 최대 500행, 값당 500자, 30초 제한임
- 로그인, 계정 관리, 서버 DB 변경과 Jupyter 서버는 공개 데모에서 제외함

## 실행 및 검증

저장소 루트에서 Node.js 24와 Python 3.11 이상을 사용함

```sh
npm ci
npm run data
npm run build
python3 -m http.server 8847 --bind 127.0.0.1 --directory docs
```

별도 터미널에서 Chromium을 설치하고 실행함

```sh
npx playwright-core install chromium
npm test
BASE=https://artiordex.github.io/web-demos/ npm test
```

- `npm run data`는 저장소의 northwind.sqlite.gz를 읽어 연도와 분류 조합 45개를 생성함 원본 CSV나 개인 경로는 필요하지 않음
- [원본 월별 집계 기준표](MonthlyCategorySales.csv) 352행, 44개월, 주문 16,818건, 매출 458,746,702.27달러를 검증함
- `npm run build`는 타입을 검사하고 출력 파일과 의존성 고지문을 생성함
- 원본 표본을 다시 추출할 때만 `python3 viz/northwind-insights/snapshot.py <원본 저장소 루트>`를 실행함 원본 data 디렉터리와 coordinate_cache.json에서 공개용 열만 복사함
- [MIT 라이선스](LICENSE)와 [지도 및 라이브러리 출처](../../docs/northwind-insights/credits.txt)를 배포물에 포함함
