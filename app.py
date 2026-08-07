"""
Python & MySQL Practice Lab
메인 Streamlit 애플리케이션.
"""

import os
import pathlib

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Python & MySQL Practice Lab",
    page_icon="🐍",
    layout="wide",
)


# ─────────────────────────────────────────────
# 비밀번호 보호
# ─────────────────────────────────────────────
def check_password() -> bool:
    app_password = os.getenv("APP_PASSWORD", "")
    if not app_password:
        return True
    if st.session_state.get("authenticated"):
        return True
    st.title("🔒 Python & MySQL Practice Lab")
    st.info("이 앱은 비밀번호로 보호되어 있습니다.")
    pwd = st.text_input("비밀번호를 입력하세요", type="password")
    if st.button("로그인"):
        if pwd == app_password:
            st.session_state["authenticated"] = True
            st.rerun()
        else:
            st.error("비밀번호가 올바르지 않습니다.")
    return False


if not check_password():
    st.stop()


# ─────────────────────────────────────────────
# 커스텀 CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
[data-testid="stSidebar"] {
    background-color: #ffffff;
    border-right: 1px solid #e8e8e8;
}
[data-testid="stSidebar"] > div:first-child {
    padding-top: 20px;
    padding-left: 0;
    padding-right: 0;
}

/* 모든 버튼 공통 초기화 */
[data-testid="stSidebar"] .stButton > button {
    background: none !important;
    border: none !important;
    box-shadow: none !important;
    border-radius: 0 !important;
    width: 100% !important;
    text-align: left !important;
    justify-content: flex-start !important;
    line-height: 1.5 !important;
    transition: background 0.1s;
}
/* 버튼 내부 flex 컨테이너도 왼쪽 정렬 */
[data-testid="stSidebar"] .stButton > button > div {
    justify-content: flex-start !important;
    text-align: left !important;
}

/* 아코디언 헤더 버튼 — 제목과 화살표를 양끝 정렬 */
[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
    color: #222 !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    padding: 11px 16px !important;
    display: flex !important;
    justify-content: space-between !important;
    align-items: center !important;
}
[data-testid="stSidebar"] .stButton > button[kind="secondary"] > div {
    justify-content: space-between !important;
    width: 100% !important;
}
[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
    background: #f5f5f5 !important;
    color: #000 !important;
}

/* 서브 아이템 — 활성 */
[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: none !important;
    color: #1a73e8 !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    padding: 8px 20px 8px 13px !important;
    border-left: 3px solid #1a73e8 !important;
}

/* 서브 아이템 — 비활성(클릭 가능) */
[data-testid="stSidebar"] .stButton > button[kind="tertiary"] {
    color: #333 !important;
    font-size: 14px !important;
    font-weight: 400 !important;
    padding: 8px 20px 8px 16px !important;
}
[data-testid="stSidebar"] .stButton > button[kind="tertiary"]:hover {
    background: #f5f5f5 !important;
    color: #000 !important;
}

/* 준비 중 아이템 (disabled) */
[data-testid="stSidebar"] .stButton > button:disabled {
    color: #bbb !important;
    font-size: 14px !important;
    font-weight: 400 !important;
    padding: 8px 20px 8px 16px !important;
    cursor: default !important;
    opacity: 1 !important;
}

/* 준비 중 아이템 (disabled) — 자식 없는 경우 */
[data-testid="stSidebar"] .stButton > button:disabled {
    color: #bbb !important;
    font-size: 14px !important;
    padding: 8px 20px 8px 16px !important;
    cursor: default !important;
    opacity: 1 !important;
}

/* 구분선 */
[data-testid="stSidebar"] hr {
    margin: 4px 0 !important;
    border-color: #eee !important;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# 사이드바 메뉴 구조
#
# ★ 항목 추가 방법 ★
#   COURSES 안의 해당 과정 items 리스트에 추가:
#   ("01", "항목 이름", "page_key", True/False)
#   True = 클릭 가능 / False = 준비 중(비활성)
#   그 다음 하단 elif page == "page_key" 블록 추가
# ─────────────────────────────────────────────
# ★ 항목 구조
# children 없는 항목: {"num": "01", "label": "...", "key": "...", "enabled": True/False}
# children 있는 항목: 위에 "children": [{"label": "...", "key": "..."}] 추가
COURSES = [
    {
        "label": "데이터 BI 분석가 과정",
        "key": "course_ict",
        "items": [
            {"num": "01", "label": "BI 전략 개요",        "key": "week1", "enabled": False},
            {"num": "02", "label": "KPI 도출 프레임워크",  "key": "week2", "enabled": False},
            {"num": "03", "label": "데이터 거버넌스",      "key": "week3", "enabled": True,
             "children": [
                 {"label": "파이썬 기초", "key": "week3_python"},
                 {"label": "MySQL 기초",  "key": "week3_mysql"},
             ]},
            {"num": "04", "label": "시각화 원리 및 전략", "key": "week4", "enabled": False},
            {"num": "05", "label": "고급 계산 필드",      "key": "week5", "enabled": False},
            {"num": "06", "label": "BI 아키텍처 통합",    "key": "week6", "enabled": False},
            {"num": "07", "label": "프로젝트 주제 선정",  "key": "week7", "enabled": False},
            {"num": "08", "label": "대시보드 품질 고도화", "key": "week8", "enabled": False},
        ],
    },
    {
        "label": "AI 어시스턴트 기반 업무\n정리/보고/리서치 (자동화) 실무",
        "key": "course_ai",
        "items": [
            {"num": "01", "label": "AI 기초 윤리 & 수리",            "key": "ai_week1", "enabled": False},
            {"num": "02", "label": "AI 어시스턴트 개념 및 기본 활용", "key": "ai_week2", "enabled": False},
            {"num": "03", "label": "실습 기반 자동화 프로젝트",        "key": "ai_week3", "enabled": False},
            {"num": "04", "label": "산업 적용과 고도화",              "key": "ai_week4", "enabled": False},
        ],
    },
]

# 현재 페이지 — query_params 우선
page = st.query_params.get("page", "week3_python")


# 아코디언 / 자식 토글 상태
if "accordion_open" not in st.session_state:
    st.session_state["accordion_open"] = {"course_ict": True, "course_ai": False}
if "item_open" not in st.session_state:
    st.session_state["item_open"] = {"week3": True}


def _render_child(label: str, key: str) -> None:
    """자식 항목 — HTML 링크 (버튼 여백 없음, 깜빡임 없음)."""
    active = page == key
    color  = "#1a73e8" if active else "#555"
    weight = "600"     if active else "400"
    border = "border-left:3px solid #1a73e8; padding-left:13px;" if active else "padding-left:16px;"
    bg     = "background:rgba(26,115,232,0.07);" if active else ""
    st.sidebar.markdown(
        f'<a href="?page={key}" target="_self" style="display:block;margin:0;'
        f'padding:6px 8px 6px 36px;color:{color};font-weight:{weight};'
        f'font-size:13px;text-decoration:none;{border}{bg}border-radius:4px;line-height:1.4;">'
        f'{label}</a>',
        unsafe_allow_html=True,
    )


def _render_item(item: dict) -> None:
    num, label, key = item["num"], item["label"], item["key"]
    enabled  = item.get("enabled", False)
    children = item.get("children")
    display  = f"{num}   {label}"

    if children:
        is_open = st.session_state["item_open"].get(key, False)
        arrow   = "▾" if is_open else "▸"
        if st.sidebar.button(display + f"  {arrow}", key=f"nav_{key}",
                             use_container_width=True, type="tertiary"):
            st.session_state["item_open"][key] = not is_open
            st.rerun(scope="fragment")
        if is_open:
            for child in children:
                _render_child(child["label"], child["key"])
    elif enabled:
        active = page == key
        color  = "#1a73e8" if active else "#333"
        weight = "600"     if active else "400"
        border = "border-left:3px solid #1a73e8; padding-left:13px;" if active else "padding-left:16px;"
        bg     = "background:rgba(26,115,232,0.07);" if active else ""
        st.sidebar.markdown(
            f'<a href="?page={key}" target="_self" style="display:block;margin:0;'
            f'padding:7px 8px 7px 16px;color:{color};font-weight:{weight};'
            f'font-size:14px;text-decoration:none;{border}{bg}border-radius:4px;line-height:1.4;">'
            f'{display}</a>',
            unsafe_allow_html=True,
        )
    else:
        st.sidebar.markdown(
            f'<span style="display:block;padding:7px 8px 7px 16px;color:#bbb;'
            f'font-size:14px;line-height:1.4;cursor:default;">{display}</span>',
            unsafe_allow_html=True,
        )


@st.fragment
def _render_sidebar() -> None:
    for course in COURSES:
        ckey    = course["key"]
        is_open = st.session_state["accordion_open"].get(ckey, False)
        arrow   = "▾" if is_open else "▸"
        if st.sidebar.button(f"{course['label']}  {arrow}", key=f"acc_{ckey}",
                             use_container_width=True):
            st.session_state["accordion_open"][ckey] = not is_open
            st.rerun(scope="fragment")
        if is_open:
            for item in course["items"]:
                _render_item(item)
        st.sidebar.markdown("---")


_render_sidebar()


# ─────────────────────────────────────────────
# 준비 중 화면 (아직 내용 없는 주차)
# ─────────────────────────────────────────────
def page_coming_soon(title: str):
    st.title(title)
    st.divider()
    st.info("📝 아직 준비 중인 주차입니다.")


# ─────────────────────────────────────────────
# 파이썬 기초
# ─────────────────────────────────────────────
if page == "week3_python":
    import python_practice.basics   as _basics
    import python_practice.datatype as _dtype
    import python_practice.condition as _cond
    import python_practice.loop      as _loop
    import python_practice.function  as _func

    st.title("파이썬 기초")
    st.divider()

    import io as _io
    import contextlib as _ctx
    import builtins as _builtins
    from streamlit_ace import st_ace  # type: ignore

    # 에디터 공통 CSS — Consolas 폰트, 터미널 출력
    st.markdown("""
<style>
/* ACE 에디터 Consolas 강제 적용 */
.ace_editor, .ace_editor * {
    font-family: 'Consolas', 'Courier New', monospace !important;
    font-variant-ligatures: none !important;
}
/* VS Code 스타일 들여쓰기 가이드라인 */
.ace_indent-guide {
    background: url("data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAACCAYAAACZgbYnAAAAEklEQVQImWNgYGBg+M9ABQAHggF/QualIQAAAABJRU5ErkJggg==") right repeat-y !important;
    opacity: 0.3;
}
/* 현재 행 하이라이트 */
.ace_active-line {
    background: rgba(255,255,255,0.06) !important;
}
/* OUTPUT 헤더 */
.output-bar {
    background: #1a1a2e;
    color: #7ec8e3;
    font-family: 'Consolas', monospace;
    font-size: 11px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    padding: 4px 14px;
    border-radius: 4px 4px 0 0;
    border-top: 2px solid #0f3460;
    margin-bottom: 0;
}
/* st.code 출력 터미널 스타일 */
.stCode, .stCode pre, .stCode code {
    font-family: 'Consolas', monospace !important;
    font-size: 13px !important;
    background: #0d1117 !important;
    color: #e6edf3 !important;
    border: 1px solid #21262d !important;
    border-radius: 0 0 4px 4px !important;
}
/* 결과 패널 바 */
.result-bar {
    background: #161b22;
    color: #3fb950;
    font-family: 'Consolas', monospace;
    font-size: 12px;
    padding: 5px 14px;
    border-top: 2px solid #21262d;
    border-bottom: 1px solid #21262d;
    border-radius: 4px 4px 0 0;
    margin-top: 12px;
}
.result-bar.error { color: #f85149; }
/* 문제 설명 패널 */
.prob-desc {
    background: #161b22;
    border-left: 3px solid #3fb950;
    color: #8b949e;
    font-size: 13px;
    line-height: 1.6;
    padding: 10px 14px;
    border-radius: 0 6px 6px 0;
    margin-bottom: 10px;
    font-family: 'Consolas', monospace;
}
.prob-desc .prob-title { color: #58a6ff; font-weight: bold; display: block; margin-bottom: 4px; }
/* 접속 상태 바 */
.conn-bar {
    background: #161b22;
    color: #8b949e;
    font-family: 'Consolas', monospace;
    font-size: 12px;
    padding: 5px 14px;
    border-bottom: 1px solid #21262d;
    border-radius: 6px 6px 0 0;
    margin-bottom: 0;
}
.conn-bar .ok  { color: #3fb950; }
.conn-bar .db  { color: #d29922; }
</style>
""", unsafe_allow_html=True)

    def _py_run(code: str, key: str, height: int = 200) -> None:
        edited = st_ace(
            value=code,
            language="python",
            theme="tomorrow_night_eighties",
            key=f"ace_{key}",
            height=height,
            font_size=14,
            tab_size=4,
            show_gutter=True,
            show_print_margin=False,
            wrap=False,
            auto_update=True,
            readonly=False,
            keybinding="vscode",
        )
        run = st.button("▶ Run", key=f"cr_{key}", type="primary")
        if run:
            buf = _io.StringIO()
            try:
                with _ctx.redirect_stdout(buf):
                    exec(compile(edited or code, "<editor>", "exec"), {"__builtins__": vars(_builtins)})
                out = buf.getvalue()
                st.markdown('<div class="output-bar">OUTPUT</div>', unsafe_allow_html=True)
                st.code(out if out else "(출력 없음)", language="text")
            except Exception as e:
                st.markdown('<div class="output-bar" style="color:#f85149;">ERROR</div>', unsafe_allow_html=True)
                st.code(f"{type(e).__name__}: {e}", language="text")

    # ── 카테고리별 개념 설명 ───────────────────────────────────────
    PY_CONCEPTS: dict[str, str] = {
        "기본 문법": """\
## 기본 문법

**변수와 대입**  `변수명 = 값` 형태로 데이터를 저장합니다.

**산술 연산자**
| 연산자 | 의미 | 예시 |
|--------|------|------|
| `+` `-` `*` `/` | 사칙연산 | `10 / 3` → `3.333...` |
| `//` | 몫 (정수 나눗셈) | `10 // 3` → `3` |
| `%` | 나머지 | `10 % 3` → `1` |
| `**` | 거듭제곱 | `10 ** 2` → `100` |

**출력**  `print(값)` — 여러 값은 쉼표로 구분: `print("결과:", result)`

**주석**  `#` 뒤의 내용은 실행되지 않습니다.
""",
        "자료형": """\
## 자료형

**문자열 `str`**  따옴표로 감쌉니다. `"hello"` `'world'`
- 인덱싱: `s[0]` (첫 글자), `s[-1]` (마지막)
- 슬라이싱: `s[2:5]` (2번~4번 인덱스)
- 반복: `"abc" * 3` → `"abcabcabc"`
- 주요 메서드: `.upper()` `.lower()` `.strip()` `.split()` `.replace()`

**리스트 `list`**  순서 있는 변경 가능한 컬렉션 `[1, 2, 3]`
| 메서드 | 동작 |
|--------|------|
| `.append(x)` | 끝에 추가 |
| `.insert(i, x)` | i번째에 삽입 |
| `.pop(i)` | i번째 제거 후 반환 |
| `.remove(x)` | 값 x 첫 번째 제거 |

**딕셔너리 `dict`**  `{"key": value}` — 순서 있는 키-값 매핑
- 접근: `d["key"]` / 추가: `d["new"] = val`
- `.keys()` `.values()` `.items()`

**형변환**  `int("3")` → `3`  /  `str(42)` → `"42"`  /  `float("3.14")` → `3.14`
""",
        "조건문": """\
## 조건문

```python
if 조건A:
    ...
elif 조건B:
    ...
else:
    ...
```

**비교 연산자**  `==` `!=` `>` `<` `>=` `<=`

**논리 연산자**
- `and` — 둘 다 참일 때
- `or` — 하나라도 참일 때
- `not` — 참↔거짓 반전

**삼항 표현식**  `값A if 조건 else 값B`

**주의**  들여쓰기(4칸)가 블록을 결정합니다. 콜론(`:`)을 빠뜨리지 마세요.
""",
        "반복문": """\
## 반복문

**`for` 반복**
```python
for i in range(5):       # 0, 1, 2, 3, 4
    print(i)

for item in 리스트:      # 요소 순회
    print(item)

for i, v in enumerate(리스트, start=1):  # 인덱스 + 값
    print(i, v)
```

**`while` 반복**
```python
while 조건:
    ...
```

**흐름 제어**
| 키워드 | 동작 |
|--------|------|
| `break` | 반복문 즉시 종료 |
| `continue` | 현재 회차 건너뛰고 다음으로 |

**`range(start, stop, step)`**  `range(1, 10, 2)` → 1, 3, 5, 7, 9

**예외 처리 (try/except)**
```python
try:
    value = int(input())
except ValueError:
    print("숫자가 아닙니다.")
```
""",
        "함수": """\
## 함수

**기본 정의**
```python
def 함수명(매개변수):
    ...
    return 결과
```

**가변 인자**  `def fn(*args):` — `args`는 튜플로 전달됨

**람다 (익명 함수)**  `lambda x: x * 2`

**`map(함수, 이터러블)`**  각 요소에 함수를 적용한 결과를 반환

**리스트 컴프리헨션**
```python
[표현식 for 변수 in 이터러블 if 조건]
# 예: [x**2 for x in range(10) if x % 2 == 0]
```

**재귀 함수**  함수 내에서 자기 자신을 호출. 반드시 종료 조건 필요.

**클래스 (OOP)**
```python
class 클래스명:
    def __init__(self, 속성):
        self.속성 = 속성
    def 메서드(self):
        return self.속성

class 자식(부모):          # 상속
    def __init__(self, ...):
        super().__init__(...)
```
""",
    }

    category = st.selectbox("카테고리", list(PY_CONCEPTS.keys()))

    # ── 개념 설명 (카테고리별) ──────────────────────────────────────
    with st.expander("개념 보기", expanded=True):
        st.markdown(PY_CONCEPTS[category])

    st.markdown("---")

    # ── 기본 문법 ──────────────────────────────────────────────────
    if category == "기본 문법":
        problem = st.selectbox("문제 선택", [
            "연습문제 1 — 10의 제곱",
            "연습문제 2-1 — 과일 합계",
            "연습문제 2-2 — 세 과목 평균",
        ])
        if problem == "연습문제 1 — 10의 제곱":
            st.subheader("연습문제 1: 10의 제곱을 출력해보자")
            st.caption("** 연산자와 * 연산자 두 가지 방법으로 출력")
            _py_run("""\
# ** 연산자
result1 = 10 ** 2
print("** 연산자:", result1)

# * 연산자
result2 = 10 * 10
print("* 연산자:", result2)
""", "b_q1", height=140)
        elif problem == "연습문제 2-1 — 과일 합계":
            st.subheader("연습문제 2-1: 사과 5개, 오렌지 3개 → 총 과일 수")
            _py_run("""\
apple = 5
orange = 3
total = apple + orange
print("apple:", apple)
print("orange:", orange)
print("total:", total)
""", "b_q21", height=130)
        elif problem == "연습문제 2-2 — 세 과목 평균":
            st.subheader("연습문제 2-2: 국어 100 / 영어 88 / 수학 94 → 평균")
            _py_run("""\
kor = 100
eng = 88
math = 94
avg = (kor + eng + math) / 3
print("kor:", kor)
print("eng:", eng)
print("math:", math)
print("avg:", round(avg, 2))
""", "b_q22", height=150)

    # ── 자료형 ─────────────────────────────────────────────────────
    elif category == "자료형":
        problem = st.selectbox("문제 선택", [
            "연습문제 3 — 문자열 연결",
            "연습문제 3-1 — 리스트 조작",
            "연습문제 4 — 문자열 인덱싱",
            "문자열 메서드 탐구",
        ])
        if problem == "연습문제 3 — 문자열 연결":
            st.subheader("연습문제 3: a + c*3 + b 출력")
            _py_run("""\
a = '아메리카노를'
b = '좋아한다'
c = '많이'

result = a + c * 3 + b
print(result)
""", "dt_q3", height=120)
        elif problem == "연습문제 3-1 — 리스트 조작":
            st.subheader("연습문제 3-1: food 리스트 조작")
            st.caption("insert/append → pop → remove 순서로 실습")
            _py_run("""\
food = ['피자', '치킨', '파스타', '초밥', '떡볶이']
print("원본:", food)

food.insert(0, '파이썬이')
food.append('집')
print("insert/append 후:", food)

removed = food.pop(0)
print("pop(0) 제거 값:", removed)
print("pop 후:", food)

food.remove('집')
print("remove('집') 후:", food)
""", "dt_q31", height=200)
        elif problem == "연습문제 4 — 문자열 인덱싱":
            st.subheader('연습문제 4: "20190505chicken19000" 인덱싱으로 분리')
            _py_run("""\
a = "20190505chicken19000"

year  = a[0:4]    # '2019'
day   = a[4:8]    # '0505'
menu  = a[8:15]   # 'chicken'
money = a[15:]    # '19000'

print("year:", year)
print("day:", day)
print("menu:", menu)
print("money:", money)
""", "dt_q4", height=180)
        elif problem == "문자열 메서드 탐구":
            st.subheader("문자열 메서드")
            _py_run("""\
text = "  Hello, Python!  "

print(text.upper())
print(text.lower())
print(len(text))
print(text.strip())
print(len(text.split()))
""", "dt_sm", height=140)

    # ── 조건문 ─────────────────────────────────────────────────────
    elif category == "조건문":
        problem = st.selectbox("문제 선택", [
            "연습문제 5-1 — 나머지 판별",
            "연습문제 5-2 — 홀수/짝수 판별기",
            "연습문제 5-3/5-4 — 학교 종류 판별",
            "연습문제 5-5 — 평균+과락 판별",
            "연습문제 5-6 — 딕셔너리 조건 판별",
        ])
        if problem == "연습문제 5-1 — 나머지 판별":
            st.subheader("연습문제 5-1: b로 a를 나눈 나머지 판별")
            st.caption("나머지 > 3 → 실패 / 나머지 == 3 → 무승부 / 나머지 < 3 → 성공")
            _py_run("""\
a = 34
b = 4
remainder = a % b

if remainder > 3:
    print(f"{a} % {b} = {remainder} -> 실패")
elif remainder == 3:
    print(f"{a} % {b} = {remainder} -> 무승부")
else:
    print(f"{a} % {b} = {remainder} -> 성공")
""", "co_q51", height=160)
        elif problem == "연습문제 5-2 — 홀수/짝수 판별기":
            st.subheader("연습문제 5-2: 홀수/짝수 판별기 (0은 짝수)")
            _py_run("""\
number = 5

if number % 2 == 0:
    print(f"입력하신 {number}는 짝수입니다.")
else:
    print(f"입력하신 {number}는 홀수입니다.")
""", "co_q52", height=120)
        elif problem == "연습문제 5-3/5-4 — 학교 종류 판별":
            st.subheader("연습문제 5-3/5-4: 태어난 연도 → 학교 종류")
            st.caption("나이 = 현재년도 - 태어난년도 + 1")
            _py_run("""\
import datetime

birth_year = 2000
current_year = datetime.date.today().year
age = current_year - birth_year + 1

if 20 <= age <= 26:
    print(f"나이: {age}세 -> 대학생")
elif 17 <= age < 20:
    print(f"나이: {age}세 -> 고등학생")
elif 14 <= age < 17:
    print(f"나이: {age}세 -> 중학생")
elif 8 <= age < 14:
    print(f"나이: {age}세 -> 초등학생")
else:
    print(f"나이: {age}세 -> 학생이 아닙니다.")
""", "co_q5354", height=200)
        elif problem == "연습문제 5-5 — 평균+과락 판별":
            st.subheader("연습문제 5-5: 평균 70 이상 + 모든 과목 40 이상 → 합격")
            _py_run("""\
kor = 80
eng = 75
math = 60

avg = (kor + eng + math) / 3
all_above_minimum = all(s >= 40 for s in [kor, eng, math])

if avg >= 70 and all_above_minimum:
    print("합격")
else:
    if avg < 70:
        print(f"불합격 - 평균 {avg:.1f}점 (70점 미만)")
    if not all_above_minimum:
        print("불합격 - 과락 과목 존재 (40점 미만)")
""", "co_q55", height=180)
        elif problem == "연습문제 5-6 — 딕셔너리 조건 판별":
            st.subheader('연습문제 5-6: person 딕셔너리 카테고리 판별')
            _py_run("""\
person = {"name": "Yuna", "age": 19, "is_student": True}

age = person["age"]
is_student = person["is_student"]

if is_student and age >= 20:
    category = "대학생 또는 성인 학생"
elif is_student and age < 20:
    category = "미성년 학생"
else:
    category = "일반인"

print(f"이름: {person['name']} / 나이: {age} -> {category}")
""", "co_q56", height=190)

    # ── 반복문 ─────────────────────────────────────────────────────
    elif category == "반복문":
        problem = st.selectbox("문제 선택", [
            "연습문제 1 — 안녕/별 찍기",
            "연습문제 2 — 별 패턴",
            "연습문제 3 — 리스트/딕셔너리 연산",
            "연습문제 4 — 숫자 맞추기 게임",
            "연습문제 5 — 단어 필터/구구단",
            "연습문제 6 — FizzBuzz 확장",
            "연습문제 7 — 합계 누적 (예외처리)",
            "연습문제 8 — 사람별 평균",
        ])
        if problem == "연습문제 1 — 안녕/별 찍기":
            st.subheader("연습문제 1")
            tab1, tab2 = st.tabs(["(1) '안녕' 반복", "(2) 별 찍기"])
            with tab1:
                _py_run("""\
n = 5
for i in range(n):
    print("안녕")
""", "lo_q1a", height=100)
            with tab2:
                _py_run("""\
n = 5
for i in range(1, n + 1):
    print("*" * i)
""", "lo_q1b", height=100)
        elif problem == "연습문제 2 — 별 패턴":
            st.subheader("연습문제 2: 별 찍기 패턴")
            _py_run("""\
n = 5

# (1) 왼쪽 아래 직각
for i in range(1, n + 1):
    print("*" * i)

print()

# (2-1) 오른쪽 아래 직각
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * i)

print()

# (3) 왼쪽 위 직각 (역삼각형)
for i in range(n, 0, -1):
    print("*" * i)

print()

# (3-1) 오른쪽 위 직각
for i in range(n, 0, -1):
    print(" " * (n - i) + "*" * i)
""", "lo_q2", height=280)
        elif problem == "연습문제 3 — 리스트/딕셔너리 연산":
            st.subheader("연습문제 3")
            tab1, tab2 = st.tabs(["(1) 리스트 × factor", "(2) 딕셔너리 + addend"])
            with tab1:
                _py_run("""\
x = [3, 6, 9, -20, 7, 5]
result = []
for v in x:
    result.append(v * 10)
print("원본:", x)
print("x 10:", result)
""", "lo_q3a", height=130)
            with tab2:
                _py_run("""\
y = {"math": 70, "science": 80, "english": 20}
result = {}
for k, v in y.items():
    result[k] = v + 10
print("원본:", y)
print("+ 10:", result)
""", "lo_q3b", height=130)
        elif problem == "연습문제 4 — 숫자 맞추기 게임":
            st.subheader("연습문제 4: 1~100 숫자 맞추기 게임")
            st.caption("에디터에서 guesses 리스트를 바꿔가며 테스트해보세요.")
            _py_run("""\
import random

secret = random.randint(1, 100)
guesses = [30, 70, 50, secret]  # 원하는 숫자로 바꿔보세요

for guess in guesses:
    if guess < secret:
        print(f"{guess} -> 더 큰 수를 입력하세요.")
    elif guess > secret:
        print(f"{guess} -> 더 작은 수를 입력하세요.")
    else:
        print(f"{guess} -> 정답입니다!")
        break
""", "lo_q4", height=200)
        elif problem == "연습문제 5 — 단어 필터/구구단":
            st.subheader("연습문제 5")
            tab1, tab2 = st.tabs(["(1) 단어 필터링", "(2) 구구단 1~9단"])
            with tab1:
                _py_run("""\
words = ["school", "game", "piano", "science", "hotel", "mountain"]
result = [w for w in words if len(w) >= 6]
print(result)
""", "lo_q5a", height=110)
            with tab2:
                _py_run("""\
for dan in range(1, 10):
    for i in range(1, 10):
        print(f"{dan} x {i} = {dan * i}")
    print()
""", "lo_q5b", height=110)
        elif problem == "연습문제 6 — FizzBuzz 확장":
            st.subheader("연습문제 6: 3의 배수 / 5의 배수 / 공배수")
            _py_run("""\
for i in range(1, 101):
    if i % 15 == 0:
        print("3과 5의 공배수")
    elif i % 3 == 0:
        print("3의배수")
    elif i % 5 == 0:
        print("5의배수")
    else:
        print(i)
""", "lo_q6", height=160)
        elif problem == "연습문제 7 — 합계 누적 (예외처리)":
            st.subheader("연습문제 7: 숫자 누적 합계 (s/S 입력 시 종료)")
            _py_run("""\
inputs = ["30", "20", "abc", "50", "40", "30", "s"]

total = 0
for raw in inputs:
    if raw.lower() == "s":
        print(f"합계는? {total}")
        break
    try:
        value = int(raw)
        total += value
        print(f"{value} 누적 -> 현재 합계: {total}")
    except ValueError:
        print(f"[오류] '{raw}'은(는) 숫자나 s/S가 아닙니다.")
""", "lo_q7", height=210)
        elif problem == "연습문제 8 — 사람별 평균":
            st.subheader("연습문제 8: 사람별 국·수·영 평균")
            _py_run("""\
kor_score  = [39, 69, 20, 100, 80]
math_score = [32, 59, 85,  30, 90]
eng_score  = [49, 70, 48,  60, 100]

for i in range(len(kor_score)):
    avg = (kor_score[i] + math_score[i] + eng_score[i]) / 3
    print(f"사람 {chr(65+i)}: 국어={kor_score[i]}, 수학={math_score[i]}, 영어={eng_score[i]}, 평균={avg:.2f}")
""", "lo_q8", height=160)

    # ── 함수 ───────────────────────────────────────────────────────
    elif category == "함수":
        problem = st.selectbox("문제 선택", [
            "연습문제 1 — div (몫과 나머지)",
            "연습문제 2 — div2 (작은 수로 나누기)",
            "연습문제 3 — 문자열 끊기",
            "연습문제 4 — add_all (*args)",
            "연습문제 5 — 팩토리얼",
            "심화 — 빵집 번호표 (enumerate)",
            "심화 — lambda + map",
            "심화 — list comprehension",
            "심화 — OOP (Human / Child)",
        ])
        if problem == "연습문제 1 — div (몫과 나머지)":
            st.subheader("연습문제 1: div(a, b) → (몫, 나머지)")
            _py_run("""\
def div(a, b):
    if b == 0:
        raise ZeroDivisionError("나누는 수(b)는 0이 될 수 없습니다.")
    return (a // b, a % b)

print(div(10, 3))
print(div(7, 2))
""", "fn_q1", height=150)
        elif problem == "연습문제 2 — div2 (작은 수로 나누기)":
            st.subheader("연습문제 2: div2(a, b) — 작은 수로 큰 수 나누기")
            _py_run("""\
def div2(a, b):
    smaller = min(a, b)
    larger  = max(a, b)
    if smaller == 0:
        return "0은 사용할 수 없습니다."
    return (larger // smaller, larger % smaller)

print(div2(3, 5))
print(div2(0, 5))
""", "fn_q2", height=160)
        elif problem == "연습문제 3 — 문자열 끊기":
            st.subheader("연습문제 3: 문자열을 n글자 단위로 끊기")
            _py_run("""\
def split_string(string, unit=2):
    result = []
    idx = 0
    while idx < len(string):
        result.append(string[idx: idx + unit])
        idx += unit
    return result

print(split_string("테스트를 위한 문장입니다."))
""", "fn_q3", height=160)
        elif problem == "연습문제 4 — add_all (*args)":
            st.subheader("연습문제 4: add_all(*args) — 가변 인자 합계")
            _py_run("""\
def add_all(*args):
    return sum(args)

print(add_all(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))
""", "fn_q4", height=110)
        elif problem == "연습문제 5 — 팩토리얼":
            st.subheader("연습문제 5: 팩토리얼 계산 (5! = 120)")
            _py_run("""\
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
print(factorial(0))
""", "fn_q5", height=130)
        elif problem == "심화 — 빵집 번호표 (enumerate)":
            st.subheader("파이썬 심화: enumerate — 빵집 번호표")
            _py_run("""\
people = ['펭수', '뽀로로', '뚝딱이', '텔레토비']

result = []
for num, name in enumerate(people, start=1):
    print(f"대기번호 {num}번 : {name}")
    result.append((num, name))

print(result)
""", "fn_q6", height=160)
        elif problem == "심화 — lambda + map":
            st.subheader("파이썬 심화: lambda + map")
            tab1, tab2 = st.tabs(["연습 문제 1 — int→str 변환", "연습 문제 2 — 제곱값 리스트"])
            with tab1:
                _py_run("""\
items = [1, 24, 3, 6, 7]
str_items = list(map(lambda x: str(x), items))
print(str_items)
""", "fn_q7a", height=100)
            with tab2:
                _py_run("""\
numbers = list(range(1, 11))
squared = list(map(lambda x: x ** 2, numbers))
print(squared)
""", "fn_q7b", height=100)
        elif problem == "심화 — list comprehension":
            st.subheader("파이썬 심화: list comprehension")
            lc_quiz = st.selectbox("Quiz 선택", [
                "구구단 2단",
                "문장 단어 분석",
                "제곱 중 50 이하",
                "단어 길이 필터",
                "점수 변환 (40이하+5 / 초과→41)",
                "합격 여부 필터 (컷트라인 60)",
            ])
            if lc_quiz == "구구단 2단":
                _py_run("""\
result = [2 * i for i in range(1, 10)]
print(result)
""", "fn_lc1", height=90)
            elif lc_quiz == "문장 단어 분석":
                _py_run("""\
sentence = "코로나 바이러스를 예방하기 위해 사회적 거리두기를 실천합시다."
words = sentence.split()
print(words)
""", "fn_lc2", height=100)
            elif lc_quiz == "제곱 중 50 이하":
                _py_run("""\
result = [i ** 2 for i in range(1, 11) if i ** 2 <= 50]
print(result)
""", "fn_lc3", height=90)
            elif lc_quiz == "단어 길이 필터":
                _py_run("""\
sentence = "코로나 바이러스를 예방하기 위해 사회적 거리두기를 실천합시다."
result = [w for w in sentence.split() if len(w) < 5]
print(result)
""", "fn_lc4", height=100)
            elif lc_quiz == "점수 변환 (40이하+5 / 초과→41)":
                _py_run("""\
numbers = [10, 30, 40, 50, 80, 100]
result = [n + 5 if n <= 40 else 41 for n in numbers]
print(result)
""", "fn_lc5", height=100)
            elif lc_quiz == "합격 여부 필터 (컷트라인 60)":
                _py_run("""\
score_list = [('홍길동', 85), ('김철수', 55), ('이영희', 70)]
cutline = 60

result = [
    (name, '통과' if score >= cutline else '미통과')
    for name, score in score_list
]
print(result)
""", "fn_lc6", height=150)
        elif problem == "심화 — OOP (Human / Child)":
            st.subheader("파이썬 심화: 클래스(OOP)")
            tab1, tab2 = st.tabs(["Human 클래스", "Child 클래스 (상속)"])
            with tab1:
                _py_run("""\
class Human:
    def __init__(self, birth_date, sex, nation):
        self.birth_date = birth_date
        self.sex = sex
        self.nation = nation
        self.name = None

    def give_name(self, name):
        self.name = name
        print(f"이름이 설정되었습니다: {self.name}")

    def can_sing(self, able):
        if able:
            print("Sing a song")
        else:
            print("노래를 부를 수 없습니다.")

h = Human("1990-01-01", "남", "Korea")
h.give_name("홍길동")
h.can_sing(True)
""", "fn_oop1", height=270)
            with tab2:
                _py_run("""\
class Human:
    def __init__(self, birth_date, sex, nation):
        self.birth_date = birth_date
        self.sex = sex
        self.nation = nation
        self.name = None

    def give_name(self, name):
        self.name = name
        print(f"이름이 설정되었습니다: {self.name}")

class Child(Human):
    def __init__(self, birth_date, sex, nation, eye):
        super().__init__(birth_date, sex, nation)
        self.eye = eye

    def can_sing(self):
        return "Can't Sing"

    def can_dance(self):
        return "Dance Time!"

c = Child("2010-05-15", "여", "Korea", "갈색")
c.give_name("김어린이")
print(c.can_sing())
print(c.can_dance())
""", "fn_oop2", height=350)


# ─────────────────────────────────────────────
# 3주차 — MySQL 기초
# ─────────────────────────────────────────────
elif page == "week3_mysql":
    from db.query import run_sql

    st.title("MySQL 기초 — sakila DB 실습")
    st.divider()

    # ── 문제 데이터 ─────────────────────────────────────────────────
    SAKILA_PROBLEMS: dict[str, list[dict]] = {
        "SELECT": [
            {
                "title": "Q1. customer 테이블 전체 조회",
                "desc": "customer 테이블에서 모든 열을 가져오세요.",
                "sql": "SELECT *\nFROM sakila.customer\nLIMIT 20;",
            },
            {
                "title": "Q2. first_name, last_name 조회",
                "desc": "모든 고객의 first_name과 last_name을 조회하세요.",
                "sql": "SELECT first_name, last_name\nFROM sakila.customer;",
            },
            {
                "title": "Q3. 열 순서 바꾸기",
                "desc": "email, first_name, last_name 순서로 조회하세요.",
                "sql": "SELECT email, first_name, last_name\nFROM sakila.customer;",
            },
            {
                "title": "Q4. 테이블 구조 조회",
                "desc": "customer 테이블의 열 정보를 조회하세요.",
                "sql": "DESCRIBE sakila.customer;",
            },
        ],
        "WHERE": [
            {
                "title": "Q1. 활성 고객 조회 (active=1)",
                "desc": "active 상태가 1인 고객만 조회하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nWHERE active = 1;",
            },
            {
                "title": "Q2. 이메일이 없는 고객",
                "desc": "이메일이 없는 고객만 조회하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nWHERE email IS NULL;",
            },
            {
                "title": "Q3. customer_id 범위 조회 (2~4)",
                "desc": "customer_id가 2부터 4 사이인 고객만 조회하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nWHERE customer_id BETWEEN 2 AND 4;",
            },
            {
                "title": "Q4. 이름이 'J'로 시작하는 고객 (LIKE)",
                "desc": "이름(first_name)이 'J'로 시작하는 고객만 조회하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nWHERE first_name LIKE 'J%';",
            },
            {
                "title": "Q5. 활성 상태이고 이메일이 있는 고객",
                "desc": "active=1이고 이메일이 존재하는 고객만 조회하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nWHERE active = 1\n  AND email IS NOT NULL;",
            },
            {
                "title": "Q6. create_date가 '2006-03-01' 이후",
                "desc": "create_date가 '2006-03-01' 이후인 고객만 조회하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nWHERE create_date > '2006-03-01';",
            },
            {
                "title": "Q7. 이름에 'LEE'가 포함된 고객",
                "desc": "first_name에 'LEE'가 포함된 고객의 이름 목록을 조회하세요.",
                "sql": "SELECT first_name\nFROM sakila.customer\nWHERE first_name LIKE '%LEE%';",
            },
            {
                "title": "Q8. 이름 길이가 정확히 5자",
                "desc": "first_name의 길이가 정확히 5자인 고객을 찾으세요.",
                "sql": "SELECT *\nFROM sakila.customer\nWHERE first_name LIKE '_____';",
            },
            {
                "title": "Q9. IN 연산자 — customer_id 1, 3, 4",
                "desc": "customer_id가 1, 3, 4인 고객만 조회하세요. (IN 연산자 사용)",
                "sql": "SELECT *\nFROM sakila.customer\nWHERE customer_id IN (1, 3, 4);",
            },
            {
                "title": "Q10. first_name이 'JOHN', 'LISA', 'EMMA'",
                "desc": "first_name이 'JOHN', 'LISA', 'EMMA'인 고객만 조회하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nWHERE first_name IN ('JOHN', 'LISA', 'EMMA');",
            },
            {
                "title": "Q11. 복합 조건 — city 테이블",
                "desc": "sakila.city에서 country_id=103 이거나, country_id=86이면서 city가 'Cheju','Sunnyvale','Dallas'인 데이터 조회",
                "sql": (
                    "SELECT *\nFROM sakila.city\n"
                    "WHERE country_id = 103\n"
                    "   OR (country_id = 86\n"
                    "       AND city IN ('Cheju', 'Sunnyvale', 'Dallas'));"
                ),
            },
            {
                "title": "Q12. 복합 AND/OR — customer 테이블",
                "desc": (
                    "sakila.customer에서 store_id가 1 또는 2이고, "
                    "first_name이 'MARY' 또는 'JOHN'이며, "
                    "last_update가 NOT NULL이고 2006-01-01 이후인 데이터를 조회하세요."
                ),
                "sql": (
                    "SELECT *\nFROM sakila.customer\n"
                    "WHERE store_id IN (1, 2)\n"
                    "  AND first_name IN ('MARY', 'JOHN')\n"
                    "  AND last_update IS NOT NULL\n"
                    "  AND last_update > '2006-01-01';"
                ),
            },
        ],
        "ORDER BY": [
            {
                "title": "Q1. last_name 오름차순 정렬",
                "desc": "last_name 기준으로 오름차순 정렬하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nORDER BY last_name ASC;",
            },
            {
                "title": "Q2. first_name 내림차순 정렬",
                "desc": "first_name 기준으로 내림차순 정렬하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nORDER BY first_name DESC;",
            },
            {
                "title": "Q3. last_name, first_name 오름차순 (다중 정렬)",
                "desc": "last_name과 first_name 기준으로 오름차순 정렬하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nORDER BY last_name ASC, first_name ASC;",
            },
            {
                "title": "Q4. store_id 오름차순 → last_update 내림차순",
                "desc": "store_id 기준으로 오름차순 정렬하고, 같은 store_id 안에서는 last_update 내림차순으로 정렬하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nORDER BY store_id ASC, last_update DESC;",
            },
            {
                "title": "Q5. first_name='MARY'인 데이터만 오름차순",
                "desc": "first_name이 'MARY'인 데이터만 오름차순 정렬하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nWHERE first_name = 'MARY'\nORDER BY last_name ASC;",
            },
            {
                "title": "Q6. active 기준 정렬 → first_name 오름차순",
                "desc": "활성 상태(active)를 기준으로 정렬하되, 같은 활성 상태에서는 first_name을 오름차순으로 정렬하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nORDER BY active DESC, first_name ASC;",
            },
            {
                "title": "Q7. 가입일 최신순 (create_date 내림차순)",
                "desc": "가입일(create_date)이 최신인 순서대로 고객을 정렬하세요.",
                "sql": "SELECT *\nFROM sakila.customer\nORDER BY create_date DESC;",
            },
            {
                "title": "Q8. first_name에 'a' 포함 → create_date 오름차순",
                "desc": "first_name에 'a'가 포함된 고객만 검색한 후 create_date 오름차순으로 정렬하세요.",
                "sql": (
                    "SELECT *\nFROM sakila.customer\n"
                    "WHERE first_name LIKE '%a%'\n"
                    "ORDER BY create_date ASC;"
                ),
            },
            {
                "title": "Q9. first_name 길이 기준 짧은 순",
                "desc": "first_name의 길이를 기준으로 짧은 순서대로 정렬하세요.",
                "sql": "SELECT *, LENGTH(first_name) AS name_len\nFROM sakila.customer\nORDER BY LENGTH(first_name) ASC;",
            },
            {
                "title": "Q10. first_name 'M'으로 시작, last_name에 'e' 포함",
                "desc": "first_name이 'M'으로 시작하고, last_name에 'e'가 포함된 고객을 이름 오름차순으로 정렬하세요.",
                "sql": (
                    "SELECT *\nFROM sakila.customer\n"
                    "WHERE first_name LIKE 'M%'\n"
                    "  AND last_name LIKE '%e%'\n"
                    "ORDER BY first_name ASC;"
                ),
            },
            {
                "title": "Q11. 활성/비활성 고객 수 + 비율",
                "desc": "전체 고객 중 활성 고객(active=1)이 차지하는 비율을 계산하고, 활성/비활성 고객 수를 함께 표시하세요.",
                "sql": (
                    "SELECT\n"
                    "  SUM(active)                                         AS active_count,\n"
                    "  SUM(1 - active)                                     AS inactive_count,\n"
                    "  COUNT(*)                                             AS total_count,\n"
                    "  ROUND(SUM(active) / COUNT(*) * 100, 2)              AS active_ratio\n"
                    "FROM sakila.customer;"
                ),
            },
            {
                "title": "Q12. 최근 가입 고객 10명",
                "desc": "가장 최근에 가입한 고객 10명의 ID, 이름, 성, 가입일을 검색하세요.",
                "sql": (
                    "SELECT customer_id, first_name, last_name, create_date\n"
                    "FROM sakila.customer\n"
                    "ORDER BY create_date DESC\n"
                    "LIMIT 10;"
                ),
            },
            {
                "title": "Q13. first_name 길이 6 이상 → 길이 내림차순",
                "desc": "first_name의 길이가 6 이상인 고객을 검색하고, 이름 길이 기준 내림차순으로 정렬하세요.",
                "sql": (
                    "SELECT *, LENGTH(first_name) AS name_len\n"
                    "FROM sakila.customer\n"
                    "WHERE LENGTH(first_name) >= 6\n"
                    "ORDER BY LENGTH(first_name) DESC;"
                ),
            },
        ],
        "GROUP BY / HAVING": [
            {
                "title": "Q1. 활성 상태별 고객 수",
                "desc": "활성 상태(active)가 1(활성) 또는 0(비활성)인 고객의 수를 각각 구하세요.",
                "sql": (
                    "SELECT active, COUNT(*) AS customer_count\n"
                    "FROM sakila.customer\n"
                    "GROUP BY active;"
                ),
            },
            {
                "title": "Q2. last_name 첫 글자별 고객 수",
                "desc": "성(last_name)의 첫 글자별 고객 수를 구하세요.",
                "sql": (
                    "SELECT LEFT(last_name, 1) AS initial, COUNT(*) AS cnt\n"
                    "FROM sakila.customer\n"
                    "GROUP BY LEFT(last_name, 1)\n"
                    "ORDER BY initial;"
                ),
            },
            {
                "title": "Q3. first_name 길이별 고객 수",
                "desc": "first_name의 길이를 기준으로 고객 수를 구하세요.",
                "sql": (
                    "SELECT LENGTH(first_name) AS name_len, COUNT(*) AS cnt\n"
                    "FROM sakila.customer\n"
                    "GROUP BY LENGTH(first_name)\n"
                    "ORDER BY name_len;"
                ),
            },
            {
                "title": "Q4. 활성 상태별 first_name 평균 길이",
                "desc": "활성 상태(active) 별로 first_name의 평균 길이를 구하세요.",
                "sql": (
                    "SELECT active, AVG(LENGTH(first_name)) AS avg_name_len\n"
                    "FROM sakila.customer\n"
                    "GROUP BY active;"
                ),
            },
            {
                "title": "Q5. last_name 첫 글자별 활성 고객 비율",
                "desc": "성(last_name)의 첫 글자별로 활성 고객(active=1)의 비율을 구하세요.",
                "sql": (
                    "SELECT\n"
                    "  LEFT(last_name, 1)                        AS initial,\n"
                    "  COUNT(*)                                   AS total,\n"
                    "  SUM(active)                                AS active_cnt,\n"
                    "  ROUND(SUM(active) / COUNT(*) * 100, 2)    AS active_ratio\n"
                    "FROM sakila.customer\n"
                    "GROUP BY LEFT(last_name, 1)\n"
                    "ORDER BY initial;"
                ),
            },
            {
                "title": "Q6. 활성 상태별 이름 최대/최소/평균 길이",
                "desc": "활성 상태별로 first_name의 최대 길이, 최소 길이, 평균 길이를 구하세요.",
                "sql": (
                    "SELECT\n"
                    "  active,\n"
                    "  MAX(LENGTH(first_name)) AS max_len,\n"
                    "  MIN(LENGTH(first_name)) AS min_len,\n"
                    "  AVG(LENGTH(first_name)) AS avg_len\n"
                    "FROM sakila.customer\n"
                    "GROUP BY active;"
                ),
            },
            {
                "title": "Q7. store_id별 고객 수",
                "desc": "각 store_id별 고객 수를 구하세요.",
                "sql": (
                    "SELECT store_id, COUNT(*) AS customer_count\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id;"
                ),
            },
            {
                "title": "Q8. 매장별 전체 고객수 + 활성 고객수",
                "desc": "매장별 전체 고객 수와 활성 고객 수를 함께 구하세요.",
                "sql": (
                    "SELECT\n"
                    "  store_id,\n"
                    "  COUNT(*)       AS total_count,\n"
                    "  SUM(active)    AS active_count\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id;"
                ),
            },
            {
                "title": "Q9. 매장별 활성 고객 비율",
                "desc": "매장별 활성 고객 비율을 백분율로 구하세요.",
                "sql": (
                    "SELECT\n"
                    "  store_id,\n"
                    "  COUNT(*)                                    AS total,\n"
                    "  SUM(active)                                 AS active_cnt,\n"
                    "  ROUND(SUM(active) / COUNT(*) * 100, 2)     AS active_ratio\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id;"
                ),
            },
            {
                "title": "Q10. HAVING — 고객수 2명 이상인 store",
                "desc": "각 store_id별 고객 수가 2명 이상인 store만 출력하세요.",
                "sql": (
                    "SELECT store_id, COUNT(*) AS cnt\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id\n"
                    "HAVING COUNT(*) >= 2;"
                ),
            },
            {
                "title": "Q11. HAVING — 고객수 300명 이상인 매장",
                "desc": "고객 수가 300명 이상인 매장만 출력하세요.",
                "sql": (
                    "SELECT store_id, COUNT(*) AS cnt\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id\n"
                    "HAVING COUNT(*) >= 300;"
                ),
            },
            {
                "title": "Q12. HAVING — 활성 고객수 250명 이상인 매장",
                "desc": "활성 고객 수가 250명 이상인 매장만 구하세요.",
                "sql": (
                    "SELECT store_id, SUM(active) AS active_cnt\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id\n"
                    "HAVING SUM(active) >= 250;"
                ),
            },
            {
                "title": "Q13. HAVING — WHERE + HAVING 조합 (활성 고객 250명 이상)",
                "desc": "활성 고객(active=1)만 대상으로 매장별 고객 수를 계산하고, 250명 이상인 매장만 출력하세요.",
                "sql": (
                    "SELECT store_id, COUNT(*) AS active_customer_count\n"
                    "FROM sakila.customer\n"
                    "WHERE active = 1\n"
                    "GROUP BY store_id\n"
                    "HAVING COUNT(*) >= 250;"
                ),
            },
            {
                "title": "Q14. HAVING — first_name 평균 길이 6 이상인 활성 상태",
                "desc": "first_name의 평균 길이가 6 이상인 활성 상태만 출력하세요.",
                "sql": (
                    "SELECT active, AVG(LENGTH(first_name)) AS avg_len\n"
                    "FROM sakila.customer\n"
                    "GROUP BY active\n"
                    "HAVING AVG(LENGTH(first_name)) >= 6;"
                ),
            },
            {
                "title": "Q15. HAVING — last_name 첫글자별 고객 20명 이상",
                "desc": "last_name의 첫 글자별로 그룹화한 후, 고객이 20명 이상인 글자만 출력하세요.",
                "sql": (
                    "SELECT LEFT(last_name, 1) AS initial, COUNT(*) AS cnt\n"
                    "FROM sakila.customer\n"
                    "GROUP BY LEFT(last_name, 1)\n"
                    "HAVING COUNT(*) >= 20\n"
                    "ORDER BY cnt DESC;"
                ),
            },
            {
                "title": "Q16. HAVING — 활성 고객 비율 90% 이상",
                "desc": "성의 첫 글자별 활성 고객 비율을 구하고, 활성 고객 비율이 90% 이상인 그룹만 출력하세요.",
                "sql": (
                    "SELECT\n"
                    "  LEFT(last_name, 1)                          AS initial,\n"
                    "  COUNT(*)                                     AS total,\n"
                    "  SUM(active)                                  AS active_cnt,\n"
                    "  ROUND(SUM(active) / COUNT(*) * 100, 2)      AS active_ratio\n"
                    "FROM sakila.customer\n"
                    "GROUP BY LEFT(last_name, 1)\n"
                    "HAVING ROUND(SUM(active) / COUNT(*) * 100, 2) >= 90;"
                ),
            },
            {
                "title": "Q17. 다중 컬럼 GROUP BY — 매장별 활성 상태별 고객 수",
                "desc": "각 매장의 활성 상태별 고객 수를 구하세요. (두 개 이상의 컬럼으로 그룹화)",
                "sql": (
                    "SELECT store_id, active, COUNT(*) AS cnt\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id, active\n"
                    "ORDER BY store_id, active;"
                ),
            },
            {
                "title": "Q18. HAVING — 비활성 고객 20명 이상인 매장",
                "desc": "매장별 비활성 고객 수를 계산하고, 비활성 고객이 20명 이상인 매장만 출력하세요.",
                "sql": (
                    "SELECT\n"
                    "  store_id,\n"
                    "  SUM(1 - active) AS inactive_cnt\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id\n"
                    "HAVING SUM(1 - active) >= 20;"
                ),
            },
            {
                "title": "Q19. HAVING — address_id 5 이상 고객 그룹",
                "desc": "address_id가 5 이상인 고객 그룹만 가져오세요.",
                "sql": (
                    "SELECT store_id, AVG(address_id) AS avg_addr\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id\n"
                    "HAVING AVG(address_id) > 5;"
                ),
            },
            {
                "title": "Q20. HAVING — 활성 고객수 2명 이상 + address_id 평균 5 초과",
                "desc": "store_id별로 활성(active=1) 고객 수가 2명 이상이고, address_id의 평균 값이 5를 초과하는 경우만 가져오세요.",
                "sql": (
                    "SELECT store_id, SUM(active) AS active_cnt, AVG(address_id) AS avg_addr\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id\n"
                    "HAVING SUM(active) >= 2 AND AVG(address_id) > 5;"
                ),
            },
        ],
        "DISTINCT": [
            {
                "title": "Q1. store_id, active 고유 조합 (last_update 2006-02-15 이후)",
                "desc": "store_id와 active 컬럼의 고유한 조합을 찾되, last_update가 '2006-02-15' 이후인 경우만 포함하세요.",
                "sql": (
                    "SELECT DISTINCT store_id, active\n"
                    "FROM sakila.customer\n"
                    "WHERE last_update > '2006-02-15';"
                ),
            },
            {
                "title": "Q2. store_id별 중복 없는 customer_id 수",
                "desc": "store_id별로 중복되지 않은 고객(customer_id)의 수를 계산하세요.",
                "sql": (
                    "SELECT store_id, COUNT(DISTINCT customer_id) AS unique_customers\n"
                    "FROM sakila.customer\n"
                    "GROUP BY store_id;"
                ),
            },
        ],
        "윈도우 함수": [
            {
                "title": "Q1. 고객별 결제 순번 (ROW_NUMBER)",
                "desc": "고객별로 결제 날짜 순서에 따라 결제 순번을 부여하세요.",
                "sql": (
                    "SELECT\n"
                    "  customer_id,\n"
                    "  payment_date,\n"
                    "  amount,\n"
                    "  ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY payment_date) AS payment_seq\n"
                    "FROM sakila.payment\n"
                    "LIMIT 30;"
                ),
            },
            {
                "title": "Q2. 고객별 결제 금액 순위 (RANK)",
                "desc": "고객별로 결제 금액이 큰 순서대로 순위를 매기세요.",
                "sql": (
                    "SELECT\n"
                    "  customer_id,\n"
                    "  payment_date,\n"
                    "  amount,\n"
                    "  RANK() OVER (PARTITION BY customer_id ORDER BY amount DESC) AS amount_rank\n"
                    "FROM sakila.payment\n"
                    "LIMIT 30;"
                ),
            },
            {
                "title": "Q3. 각 결제 내역 + 고객별 평균 결제 금액 (AVG OVER)",
                "desc": "각 결제 내역은 그대로 유지하면서 고객별 평균 결제 금액을 함께 출력하세요.",
                "sql": (
                    "SELECT\n"
                    "  customer_id,\n"
                    "  payment_date,\n"
                    "  amount,\n"
                    "  AVG(amount) OVER (PARTITION BY customer_id) AS avg_amount\n"
                    "FROM sakila.payment\n"
                    "LIMIT 30;"
                ),
            },
            {
                "title": "Q4. 고객별 누적 결제 금액 (SUM OVER)",
                "desc": "고객별로 결제 날짜 순서에 따라 누적 결제 금액을 계산하세요.",
                "sql": (
                    "SELECT\n"
                    "  customer_id,\n"
                    "  payment_date,\n"
                    "  amount,\n"
                    "  SUM(amount) OVER (PARTITION BY customer_id ORDER BY payment_date) AS cumulative_amount\n"
                    "FROM sakila.payment\n"
                    "LIMIT 30;"
                ),
            },
        ],
        "JOIN": [
            {
                "title": "Q1. LEFT JOIN — customer + store",
                "desc": "모든 고객 정보를 가져오되, 각 고객이 속한 매장의 정보도 함께 가져오세요. 매장 정보가 없는 고객도 포함합니다.",
                "sql": (
                    "SELECT c.customer_id, c.first_name, c.last_name, c.store_id,\n"
                    "       s.manager_staff_id, s.address_id AS store_address_id\n"
                    "FROM sakila.customer c\n"
                    "LEFT JOIN sakila.store s ON c.store_id = s.store_id\n"
                    "LIMIT 20;"
                ),
            },
            {
                "title": "Q2. RIGHT JOIN — customer + store",
                "desc": "store 테이블을 기준으로, 모든 매장 데이터를 가져오고 매장에 속한 고객 정보도 함께 표시하세요.",
                "sql": (
                    "SELECT c.customer_id, c.first_name, c.last_name,\n"
                    "       s.store_id, s.manager_staff_id\n"
                    "FROM sakila.customer c\n"
                    "RIGHT JOIN sakila.store s ON c.store_id = s.store_id\n"
                    "LIMIT 20;"
                ),
            },
            {
                "title": "Q3. INNER JOIN — customer + store",
                "desc": "고객이 속한 매장 정보를 함께 가져오세요. 매칭되는 데이터만 출력합니다.",
                "sql": (
                    "SELECT c.customer_id, c.first_name, c.last_name,\n"
                    "       s.store_id, s.manager_staff_id\n"
                    "FROM sakila.customer c\n"
                    "INNER JOIN sakila.store s ON c.store_id = s.store_id\n"
                    "LIMIT 20;"
                ),
            },
            {
                "title": "Q4. CROSS JOIN — customer + store (모든 조합)",
                "desc": "모든 매장과 고객 간의 가능한 조합을 생성하세요. (결과 수 주의: LIMIT 30 적용)",
                "sql": (
                    "SELECT c.customer_id, c.first_name, s.store_id\n"
                    "FROM sakila.customer c\n"
                    "CROSS JOIN sakila.store s\n"
                    "LIMIT 30;"
                ),
            },
            {
                "title": "Q5. SELF JOIN — 같은 store_id 고객 쌍",
                "desc": "같은 store_id에 속한 고객을 찾아 표시하세요. 각 고객은 자기 자신과 비교되지 않도록 조건을 추가하세요.",
                "sql": (
                    "SELECT\n"
                    "  a.customer_id AS cust_a,\n"
                    "  a.first_name  AS name_a,\n"
                    "  b.customer_id AS cust_b,\n"
                    "  b.first_name  AS name_b,\n"
                    "  a.store_id\n"
                    "FROM sakila.customer a\n"
                    "JOIN sakila.customer b\n"
                    "  ON a.store_id = b.store_id\n"
                    " AND a.customer_id < b.customer_id\n"
                    "LIMIT 20;"
                ),
            },
            {
                "title": "Q6. [중] 대여 기록 있는 고객 + 대여 영화 수 (≥5편)",
                "desc": (
                    "customer, rental, inventory 테이블을 사용하여\n"
                    "1. 대여 기록이 있는 고객만 조회\n"
                    "2. 각 고객이 대여한 영화 수를 구하기\n"
                    "3. 고객이 속한 매장(store_id) 함께 표시\n"
                    "4. 대여한 영화 수가 5편 이상인 고객만 출력\n"
                    "5. 대여한 영화 수 기준 내림차순 정렬"
                ),
                "sql": (
                    "SELECT\n"
                    "  c.customer_id,\n"
                    "  c.first_name,\n"
                    "  c.last_name,\n"
                    "  c.store_id,\n"
                    "  COUNT(r.rental_id) AS rental_count\n"
                    "FROM sakila.customer c\n"
                    "INNER JOIN sakila.rental r ON c.customer_id = r.customer_id\n"
                    "INNER JOIN sakila.inventory i ON r.inventory_id = i.inventory_id\n"
                    "GROUP BY c.customer_id, c.first_name, c.last_name, c.store_id\n"
                    "HAVING COUNT(r.rental_id) >= 5\n"
                    "ORDER BY rental_count DESC;"
                ),
            },
            {
                "title": "Q7. [상] 고객별 대여 현황 종합 (평균 초과 고객만)",
                "desc": (
                    "customer, rental, inventory, film 테이블을 사용하여\n"
                    "1. 대여 기록 있는 고객만 조회\n"
                    "2. 고객별 전체 대여 횟수 + 서로 다른 영화 수 계산\n"
                    "3. 최초/최근 대여일 출력\n"
                    "4. 서로 다른 영화 수 ≥ 5편\n"
                    "5. 전체 대여 횟수가 전체 평균보다 많은 고객만\n"
                    "6. 전체 대여 횟수 내림차순, 최근 대여일 내림차순 정렬"
                ),
                "sql": (
                    "SELECT\n"
                    "  c.customer_id,\n"
                    "  CONCAT(c.first_name, ' ', c.last_name)  AS full_name,\n"
                    "  c.store_id,\n"
                    "  COUNT(r.rental_id)                       AS total_rentals,\n"
                    "  COUNT(DISTINCT f.film_id)                AS distinct_films,\n"
                    "  MIN(r.rental_date)                       AS first_rental,\n"
                    "  MAX(r.rental_date)                       AS last_rental\n"
                    "FROM sakila.customer c\n"
                    "INNER JOIN sakila.rental    r ON c.customer_id  = r.customer_id\n"
                    "INNER JOIN sakila.inventory i ON r.inventory_id = i.inventory_id\n"
                    "INNER JOIN sakila.film      f ON i.film_id      = f.film_id\n"
                    "GROUP BY c.customer_id, c.first_name, c.last_name, c.store_id\n"
                    "HAVING COUNT(DISTINCT f.film_id) >= 5\n"
                    "   AND COUNT(r.rental_id) > (\n"
                    "       SELECT AVG(cnt) FROM (\n"
                    "           SELECT COUNT(*) AS cnt\n"
                    "           FROM sakila.rental\n"
                    "           GROUP BY customer_id\n"
                    "       ) t\n"
                    "   )\n"
                    "ORDER BY total_rentals DESC, last_rental DESC;"
                ),
            },
        ],
        "서브쿼리": [
            {
                "title": "Q1. 평균 customer_id보다 큰 고객 조회",
                "desc": "전체 고객의 평균 customer_id보다 큰 customer_id를 가진 고객을 조회하세요.",
                "sql": (
                    "SELECT customer_id, first_name, last_name\n"
                    "FROM sakila.customer\n"
                    "WHERE customer_id > (\n"
                    "    SELECT AVG(customer_id) FROM sakila.customer\n"
                    ");"
                ),
            },
            {
                "title": "Q2. 대여 기록이 없는 고객",
                "desc": "대여 기록이 없는 고객의 ID, 이름, 성을 조회하세요.",
                "sql": (
                    "SELECT customer_id, first_name, last_name\n"
                    "FROM sakila.customer\n"
                    "WHERE customer_id NOT IN (\n"
                    "    SELECT DISTINCT customer_id FROM sakila.rental\n"
                    ");"
                ),
            },
            {
                "title": "Q3. customer_id=5인 고객의 대여 횟수 (서브쿼리)",
                "desc": "서브쿼리를 사용해 customer_id=5인 고객의 대여 횟수를 구하고, 고객 ID, 이름, 성과 함께 출력하세요.",
                "sql": (
                    "SELECT\n"
                    "  c.customer_id,\n"
                    "  c.first_name,\n"
                    "  c.last_name,\n"
                    "  (SELECT COUNT(*) FROM sakila.rental r\n"
                    "   WHERE r.customer_id = c.customer_id) AS rental_count\n"
                    "FROM sakila.customer c\n"
                    "WHERE c.customer_id = 5;"
                ),
            },
            {
                "title": "Q4. 대여 횟수 10번 이상인 고객",
                "desc": "대여 기록이 10번 이상인 고객의 ID, 이름, 성을 출력하세요. 서브쿼리를 사용하여 WHERE 절에 적용하세요.",
                "sql": (
                    "SELECT customer_id, first_name, last_name\n"
                    "FROM sakila.customer\n"
                    "WHERE customer_id IN (\n"
                    "    SELECT customer_id\n"
                    "    FROM sakila.rental\n"
                    "    GROUP BY customer_id\n"
                    "    HAVING COUNT(*) >= 10\n"
                    ")\n"
                    "ORDER BY customer_id ASC;"
                ),
            },
            {
                "title": "Q5. 각 고객의 대여 횟수 함께 출력 (스칼라 서브쿼리)",
                "desc": "각 고객의 대여 횟수를 함께 출력하세요.",
                "sql": (
                    "SELECT\n"
                    "  c.customer_id,\n"
                    "  c.first_name,\n"
                    "  c.last_name,\n"
                    "  (SELECT COUNT(*) FROM sakila.rental r\n"
                    "   WHERE r.customer_id = c.customer_id) AS rental_count\n"
                    "FROM sakila.customer c\n"
                    "LIMIT 20;"
                ),
            },
            {
                "title": "Q6. 평균보다 많이 결제한 고객",
                "desc": "고객별 총 결제 금액을 구하고, 전체 고객 평균 총 결제 금액보다 많이 결제한 고객만 조회하세요.",
                "sql": (
                    "SELECT\n"
                    "  customer_id,\n"
                    "  SUM(amount) AS total_payment\n"
                    "FROM sakila.payment\n"
                    "GROUP BY customer_id\n"
                    "HAVING SUM(amount) > (\n"
                    "    SELECT AVG(total) FROM (\n"
                    "        SELECT SUM(amount) AS total\n"
                    "        FROM sakila.payment\n"
                    "        GROUP BY customer_id\n"
                    "    ) t\n"
                    ")\n"
                    "ORDER BY total_payment DESC;"
                ),
            },
            {
                "title": "Q7. [중] 평균 대여 횟수보다 많은 고객",
                "desc": (
                    "대여 횟수가 전체 고객 평균 대여 횟수보다 많은 고객을 찾아\n"
                    "ID, 이름, 성, 대여 횟수를 대여 횟수 내림차순으로 출력하세요."
                ),
                "sql": (
                    "SELECT\n"
                    "  c.customer_id,\n"
                    "  c.first_name,\n"
                    "  c.last_name,\n"
                    "  COUNT(r.rental_id) AS rental_count\n"
                    "FROM sakila.customer c\n"
                    "JOIN sakila.rental r ON c.customer_id = r.customer_id\n"
                    "GROUP BY c.customer_id, c.first_name, c.last_name\n"
                    "HAVING COUNT(r.rental_id) > (\n"
                    "    SELECT AVG(cnt) FROM (\n"
                    "        SELECT COUNT(*) AS cnt\n"
                    "        FROM sakila.rental\n"
                    "        GROUP BY customer_id\n"
                    "    ) avg_t\n"
                    ")\n"
                    "ORDER BY rental_count DESC;"
                ),
            },
            {
                "title": "Q8. [상] 대여 횟수 + 총 결제 금액 (평균 초과 고객만)",
                "desc": (
                    "customer, rental, payment 테이블을 사용하여\n"
                    "1. 고객별 대여 횟수 + 총 결제 금액 계산\n"
                    "2. 대여 횟수가 전체 평균 대여 횟수보다 많은 고객만\n"
                    "3. 총 결제 금액이 전체 평균 총 결제 금액보다 많은 순으로 정렬\n"
                    "4. 대여 횟수 내림차순, 총 결제 금액 내림차순 정렬"
                ),
                "sql": (
                    "SELECT\n"
                    "  c.customer_id,\n"
                    "  c.first_name,\n"
                    "  c.last_name,\n"
                    "  COUNT(r.rental_id)  AS rental_count,\n"
                    "  SUM(p.amount)       AS total_payment\n"
                    "FROM sakila.customer c\n"
                    "JOIN sakila.rental  r ON c.customer_id = r.customer_id\n"
                    "JOIN sakila.payment p ON c.customer_id = p.customer_id\n"
                    "GROUP BY c.customer_id, c.first_name, c.last_name\n"
                    "HAVING COUNT(r.rental_id) > (\n"
                    "    SELECT AVG(cnt) FROM (\n"
                    "        SELECT COUNT(*) AS cnt FROM sakila.rental GROUP BY customer_id\n"
                    "    ) t\n"
                    ")\n"
                    "ORDER BY rental_count DESC, total_payment DESC;"
                ),
            },
        ],
    }

    from streamlit_ace import st_ace as _sql_ace  # type: ignore

    def _run_and_show(sql: str) -> None:
        with st.spinner("실행 중..."):
            result = run_sql(sql)
        elapsed_ms = result.get("elapsed", 0) * 1000
        if result["success"]:
            rows = result["rowcount"]
            st.markdown(
                f'<div class="result-bar">'
                f'● {rows} row(s) &nbsp;|&nbsp; {elapsed_ms:.1f} ms'
                f'</div>',
                unsafe_allow_html=True,
            )
            if result["df"] is not None and not result["df"].empty:
                st.dataframe(result["df"], use_container_width=True, height=300)
            else:
                st.info("결과가 없습니다.")
        else:
            err_code = result.get("error_code", "")
            err_msg  = result.get("error_message", "")
            st.markdown('<div class="result-bar error">✕ Error</div>', unsafe_allow_html=True)
            st.error(f"[{err_code}] {err_msg}" if err_code else err_msg)

    # ── 접속 상태 바 ────────────────────────────────────────────────
    allow_write = os.getenv("ALLOW_WRITE_SQL", "false").lower() == "true"
    write_badge = '&nbsp;<span class="db" style="color:#f85149;">[WRITE ON]</span>' if allow_write else ''
    st.markdown(
        f'<div class="conn-bar">'
        f'<span class="ok">●</span>&nbsp; sakila <span class="db">@ Aiven MySQL</span>'
        f'{write_badge}'
        f'</div>',
        unsafe_allow_html=True,
    )
    if allow_write:
        st.warning("ALLOW_WRITE_SQL=true — INSERT/UPDATE/DELETE가 허용된 상태입니다.")

    st.markdown("<div style='margin-top:10px'></div>", unsafe_allow_html=True)

    # ── 카테고리별 개념 ─────────────────────────────────────────────
    SQL_CONCEPTS: dict[str, str] = {
        "SELECT": """\
## SELECT — 데이터 조회

```sql
SELECT 열1, 열2          -- * 는 전체 열
FROM 테이블명
WHERE 조건
ORDER BY 열 ASC|DESC
LIMIT 행수;
```

| 절 | 역할 |
|----|------|
| `SELECT` | 가져올 열 지정 |
| `FROM` | 대상 테이블 |
| `WHERE` | 행 필터 조건 |
| `ORDER BY` | 정렬 (`ASC` 오름차순, `DESC` 내림차순) |
| `LIMIT` | 반환 행 수 제한 |

**별칭 (Alias)**  `열 AS 이름` — 결과 열 이름을 바꿀 때 사용
""",
        "WHERE": """\
## WHERE — 조건 필터링

```sql
WHERE 조건1 AND 조건2
WHERE 조건1 OR  조건2
WHERE 열 BETWEEN 10 AND 20
WHERE 열 IN (1, 2, 3)
WHERE 열 LIKE '%검색어%'
WHERE 열 IS NULL
```

| 연산자 | 의미 |
|--------|------|
| `=` `!=` `>` `<` `>=` `<=` | 비교 |
| `AND` / `OR` / `NOT` | 논리 |
| `BETWEEN a AND b` | 범위 (a ≤ x ≤ b) |
| `IN (...)` | 목록 중 하나 |
| `LIKE 'pat%'` | 패턴 매칭 (`%` 임의 문자열, `_` 한 글자) |
| `IS NULL` | NULL 여부 |
""",
        "GROUP BY": """\
## GROUP BY — 집계

```sql
SELECT 그룹열, 집계함수(열)
FROM 테이블
GROUP BY 그룹열
HAVING 집계조건
ORDER BY 집계함수(열) DESC;
```

**집계 함수**
| 함수 | 의미 |
|------|------|
| `COUNT(*)` | 행 수 |
| `SUM(열)` | 합계 |
| `AVG(열)` | 평균 |
| `MAX(열)` / `MIN(열)` | 최대 / 최소 |

**WHERE vs HAVING**
- `WHERE` → 집계 **전** 행 필터
- `HAVING` → 집계 **후** 그룹 필터
""",
        "JOIN": """\
## JOIN — 테이블 연결

```sql
SELECT a.col, b.col
FROM 테이블A a
JOIN 테이블B b ON a.id = b.a_id   -- INNER JOIN (기본)
LEFT JOIN 테이블C c ON ...         -- 왼쪽 테이블 모두 보존
```

| 종류 | 의미 |
|------|------|
| `INNER JOIN` | 양쪽 모두 일치하는 행 |
| `LEFT JOIN` | 왼쪽 테이블 전체 + 오른쪽 일치 |
| `RIGHT JOIN` | 오른쪽 테이블 전체 + 왼쪽 일치 |

sakila 주요 관계: `customer` → `rental` → `inventory` → `film` / `rental` → `payment`
""",
        "서브쿼리": """\
## 서브쿼리 — 쿼리 속 쿼리

```sql
-- WHERE 절 서브쿼리
SELECT * FROM film
WHERE length > (SELECT AVG(length) FROM film);

-- FROM 절 서브쿼리 (인라인 뷰)
SELECT * FROM (
    SELECT customer_id, COUNT(*) AS cnt
    FROM rental GROUP BY customer_id
) t
WHERE t.cnt > 10;
```

**스칼라 서브쿼리** — 단일 값 반환 (= / > / < 비교에 사용)
**IN 서브쿼리** — `WHERE 열 IN (SELECT ...)`
**EXISTS** — 존재 여부 확인 `WHERE EXISTS (SELECT 1 FROM ...)`
""",
        "집계함수": """\
## 집계 함수 심화

```sql
SELECT
    COUNT(*)           AS 총행수,
    COUNT(DISTINCT 열) AS 고유값수,
    SUM(열)            AS 합계,
    AVG(열)            AS 평균,
    MAX(열)            AS 최대,
    MIN(열)            AS 최소
FROM 테이블;
```

**NULL 처리**  `COUNT(열)` 은 NULL 제외 / `COUNT(*)` 는 NULL 포함
**ROUND**  `ROUND(AVG(amount), 2)` — 소수점 제어
**GROUP BY 없이** 쓰면 전체 테이블을 하나의 그룹으로 집계
""",
        "복합쿼리": """\
## 복합 쿼리 — JOIN + GROUP BY + HAVING + 서브쿼리

실무에서는 여러 절을 조합합니다.

```sql
SELECT
    c.customer_id,
    c.first_name,
    COUNT(r.rental_id)  AS rental_count,
    SUM(p.amount)       AS total_payment
FROM sakila.customer c
JOIN sakila.rental  r ON c.customer_id = r.customer_id
JOIN sakila.payment p ON c.customer_id = p.customer_id
GROUP BY c.customer_id, c.first_name
HAVING COUNT(r.rental_id) > (
    SELECT AVG(cnt)
    FROM (SELECT COUNT(*) AS cnt FROM sakila.rental GROUP BY customer_id) t
)
ORDER BY rental_count DESC;
```

**작성 순서** (논리적): SELECT → FROM → JOIN → WHERE → GROUP BY → HAVING → ORDER BY → LIMIT
**실행 순서**: FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
""",
    }

    # ── 카테고리 / 문제 선택 ────────────────────────────────────────
    category = st.selectbox(
        "카테고리",
        list(SAKILA_PROBLEMS.keys()),
        key="mysql_cat",
    )
    with st.expander("개념 보기", expanded=True):
        st.markdown(SQL_CONCEPTS.get(category, ""))

    problems = SAKILA_PROBLEMS[category]
    prob_titles = [p["title"] for p in problems]

    sel = st.selectbox("문제 선택", prob_titles, key="mysql_prob")
    prob = next(p for p in problems if p["title"] == sel)

    # ── 문제 설명 패널 ──────────────────────────────────────────────
    desc_html = prob["desc"].replace("\n", "<br>")
    st.markdown(
        f'<div class="prob-desc">'
        f'<span class="prob-title">-- {prob["title"]}</span>'
        f'{desc_html}'
        f'</div>',
        unsafe_allow_html=True,
    )

    # ── SQL 에디터 ──────────────────────────────────────────────────
    sql_key = f"mysql_sql_{sel}"
    if sql_key not in st.session_state:
        st.session_state[sql_key] = prob["sql"]

    edited_sql = _sql_ace(
        value=st.session_state[sql_key],
        language="sql",
        theme="tomorrow_night_eighties",
        key=f"ace_{sql_key}",
        height=260,
        font_size=14,
        tab_size=2,
        show_gutter=True,
        show_print_margin=False,
        wrap=False,
        auto_update=True,
        readonly=False,
        keybinding="vscode",
    )

    run_clicked = st.button("▶ Run", type="primary", key="mysql_run")

    if run_clicked:
        sql_to_run = (edited_sql or "").strip()
        if not sql_to_run:
            st.warning("SQL을 입력해 주세요.")
        else:
            _run_and_show(sql_to_run)


# ─────────────────────────────────────────────
# ICT 교육 정리 — 나머지 주차 (준비 중)
# ─────────────────────────────────────────────
elif page in ("week1", "week2", "week4", "week5", "week6", "week7", "week8"):
    week_num = page.replace("week", "")
    page_coming_soon(f"{week_num}주차")


# ─────────────────────────────────────────────
# AI 어시스턴트 기반 업무 정리/보고/리서치 (자동화) 실무
# ─────────────────────────────────────────────
elif page == "ai_week1":
    st.title("01  AI 기초 윤리 & 수리")
    st.divider()
    st.info("📝 아직 준비 중인 주차입니다.")

elif page == "ai_week2":
    st.title("02  Foundation — AI 어시스턴트 개념 및 기본 활용")
    st.divider()
    st.info("📝 아직 준비 중인 주차입니다.")

elif page == "ai_week3":
    st.title("03  Practitioner — 실습 기반 자동화 프로젝트")
    st.divider()
    st.info("📝 아직 준비 중인 주차입니다.")

elif page == "ai_week4":
    st.title("04  Applied — 산업 적용과 고도화")
    st.divider()
    st.info("📝 아직 준비 중인 주차입니다.")
