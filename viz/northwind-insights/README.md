<!-- 파일명 README.md | 경로 viz/northwind-insights/README.md | 목적 실행과 배포 안내 | 작성자 AI전략팀 | 작성일 2026-12-20 | 수정일 2026-12-20 -->
# WebDemos

[Northwind Insights](https://artiordex.github.io/web-demos/northwind-insights/)는 [원본](https://github.com/artiordex/northwind-insights/tree/8c750b0115ffc50046881acd43af1e8418713921)의 주문 데이터를 활용한 정적 매출 데모임

- 주문일 기준 2018-02 ~ 2021-09로 양 끝 연도는 부분 기간임
- 상품 단가 × 수량 × (1 − 할인율)을 합산하고 화면에서 달러 단위로 반올림함
- 주문 수는 선택 범위의 고유 주문 수이며 분류별 합산 시 중복될 수 있음

## 실행 및 검증

저장소 루트에서 Node.js 24로 `npm ci && npm run build` 후 `python3 -m http.server 8080 --directory docs`로 실행함

별도 터미널에서 `npx playwright-core install chromium` 후 `npm test`로 전체 주문 16,818건과 2019년 4,977건, 분류 변경, 초기화, 모바일 너비를 검증함

원본 CSV 갱신 시 `python3 viz/northwind-insights/aggregate.py <원본_data_디렉터리>`로 집계 파일을 생성함

## 배포

main 브랜치의 docs 디렉터리를 GitHub Pages로 게시함
[Google Sites](https://sites.google.com/view/artiordex-webdemos/webdemos)는 WebDemos 목록을 전체 페이지로 표시함

## 선택적 배포 설정

- Render는 render.yaml에서 main 브랜치의 빌드 명령과 정적 배포 경로를 지정함
- Cloudflare Pages는 `npm ci && npm run build` 후 docs를 배포 대상으로 사용함
- 로컬 미리보기는 `npx wrangler@4.176.0 pages dev --port 8788`로 실행함
- [Supabase](../../supabase/README.md)는 로컬 개발용이며 공개 데모와 독립적으로 관리함
