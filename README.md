<!--
=============================================================================
파일명: README.md
경로: README.md
목적: 배포형 웹 데모·시각화·Streamlit 앱과 외부 사이트 링크를 통합 관리하는 인덱스임
작성자: AI전략팀
작성일: 2026-12-20
수정일: 2026-12-20
=============================================================================
-->

# <img src="assets/brand/web-demos.svg" alt="" width="36" height="36"> web-demos

남에게 링크로 공유하는 **웹 데모 · 데이터 시각화 · Streamlit 앱 · 외부 사이트(Google Sites 등)**를 한곳에서 관리하는 공개 저장소임

## 통합 배포 목록

| 이름 | 분야 | 원본 위치 | 플랫폼 | 배포 URL | 상태 |
|---|---|---|---|---|---|
| `bi-sql-lab` | Python · MySQL BI 실습 앱 | [`bi-sql-lab/`](bi-sql-lab/) (`bi-sql-lab/app.py`) | Streamlit Cloud | 등록 예정 | 이관 |
| (추가 예정) | Google Sites / 외부 페이지 | 외부 링크 | Google Sites | 등록 예정 | 대기 |

## 폴더 구조

```text
web-demos/
├── README.md        # 전체 배포 데모 · 외부 링크 통합 표
├── bi-sql-lab/      # Python & MySQL Practice Lab (기존 bi-data-analyst)
├── viz/             # 공개 데이터 시각화 · 대시보드 데모
└── sites/           # 정적 HTML · 랜딩 · 발표용 웹 페이지
```

## 운영 규칙

- 코드 없이 Google Sites · ChatGPT 등으로 만든 공개 링크는 위 **통합 배포 목록** 표에 URL 1줄만 추가함
- 1달 이상 꾸준히 개선하거나 DB·인증·장기 운영이 필요한 앱은 독립 저장소로 분리해 `side-projects/`로 승격함
- 가벼운 미완성 실험·시안은 `playground/`에 두고, 비공개 연습 코드는 `practice/`에 둠
- `.env` · API 키 · 개인정보(PII) · 회사 기밀(L3)은 절대 커밋하지 않음

## Streamlit Cloud 경로 주의

`bi-data-analyst`를 `web-demos/bi-sql-lab/`로 정리했으므로, 기존 Streamlit Cloud 배포 앱을 계속 쓸 경우 **Main file path**를 `bi-sql-lab/app.py`로 변경함

[규칙](AGENTS.md) · [목표](GOAL.md) · [스킬](SKILLS.md) · [로고 원본](assets/brand/web-demos.svg)
