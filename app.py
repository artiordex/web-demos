"""
Python & MySQL Practice Lab
메인 Streamlit 애플리케이션.
View 로직 중심으로 작성하며 비즈니스 로직은 각 모듈에서 담당한다.
"""

import os
import sys
import platform
import importlib.metadata

import streamlit as st
from dotenv import load_dotenv

# 로컬 .env 로드 (Render에서는 환경변수가 자동 주입됨)
load_dotenv()

# ─────────────────────────────────────────────
# 페이지 기본 설정
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Python & MySQL Practice Lab",
    page_icon="🐍",
    layout="wide",
)


# ─────────────────────────────────────────────
# 간단한 비밀번호 보호 (APP_PASSWORD 설정 시 활성화)
# ─────────────────────────────────────────────
def check_password() -> bool:
    """APP_PASSWORD 환경변수가 설정된 경우 비밀번호 확인."""
    app_password = os.getenv("APP_PASSWORD", "")
    if not app_password:
        # 비밀번호 미설정 → 보호 없이 접근 허용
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
# 사이드바 메뉴
# ─────────────────────────────────────────────
st.sidebar.title("🐍 Practice Lab")
menu = st.sidebar.radio(
    "메뉴 선택",
    ["Python Practice", "MySQL Practice", "DB Connection", "Environment"],
)


# ─────────────────────────────────────────────
# 1. Python Practice
# ─────────────────────────────────────────────
if menu == "Python Practice":
    st.title("🐍 Python Practice")

    category = st.selectbox(
        "카테고리 선택",
        ["조건문", "기본 문법", "자료형", "반복문", "함수"],
    )

    st.divider()

    # 조건문
    if category == "조건문":
        from python_practice.condition import (
            check_positive_negative_zero,
            check_even_odd,
            check_adult,
            check_pass_fail,
            compare_two_numbers,
            check_grade,
            check_multiple,
        )

        problem = st.selectbox(
            "문제 선택",
            [
                "① 양수 / 0 / 음수 판별",
                "② 홀수 / 짝수 판별",
                "③ 성인 / 미성년자 판별",
                "④ 합격 / 불합격 판별",
                "⑤ 두 숫자 비교",
                "⑥ 학점 판별",
                "⑦ 특정 배수 판별",
            ],
        )

        if problem == "① 양수 / 0 / 음수 판별":
            st.subheader("① 양수 / 0 / 음수 판별")
            st.caption("입력한 숫자가 양수인지, 0인지, 음수인지 판별합니다.")
            num = st.number_input("숫자 입력", value=0.0, step=1.0)
            if st.button("실행"):
                st.success(check_positive_negative_zero(num))

        elif problem == "② 홀수 / 짝수 판별":
            st.subheader("② 홀수 / 짝수 판별")
            st.caption("입력한 정수가 홀수인지 짝수인지 판별합니다.")
            num = st.number_input("정수 입력", value=0, step=1)
            if st.button("실행"):
                st.success(check_even_odd(int(num)))

        elif problem == "③ 성인 / 미성년자 판별":
            st.subheader("③ 성인 / 미성년자 판별")
            st.caption("나이를 입력하면 성인(19세 이상) / 미성년자를 판별합니다.")
            age = st.number_input("나이 입력", min_value=0, max_value=150, value=20, step=1)
            if st.button("실행"):
                st.success(check_adult(int(age)))

        elif problem == "④ 합격 / 불합격 판별":
            st.subheader("④ 합격 / 불합격 판별")
            st.caption("점수를 입력하면 60점 이상 합격, 미만 불합격으로 판별합니다.")
            score = st.number_input("점수 입력 (0~100)", min_value=0.0, max_value=100.0, value=75.0)
            if st.button("실행"):
                st.success(check_pass_fail(score))

        elif problem == "⑤ 두 숫자 비교":
            st.subheader("⑤ 두 숫자 비교")
            st.caption("두 숫자의 크기를 비교합니다.")
            col1, col2 = st.columns(2)
            a = col1.number_input("첫 번째 숫자", value=10.0, step=1.0)
            b = col2.number_input("두 번째 숫자", value=5.0, step=1.0)
            if st.button("실행"):
                st.success(compare_two_numbers(a, b))

        elif problem == "⑥ 학점 판별":
            st.subheader("⑥ 학점 판별")
            st.caption("점수를 입력하면 A/B/C/D/F 학점을 판별합니다. (90↑A, 80↑B, 70↑C, 60↑D, 미만F)")
            score = st.number_input("점수 입력 (0~100)", min_value=0.0, max_value=100.0, value=85.0)
            if st.button("실행"):
                st.success(check_grade(score))

        elif problem == "⑦ 특정 배수 판별":
            st.subheader("⑦ 특정 배수 판별")
            st.caption("입력한 숫자가 지정한 수의 배수인지 판별합니다.")
            col1, col2 = st.columns(2)
            num = col1.number_input("판별할 숫자", value=12, step=1)
            div = col2.number_input("배수 기준", value=3, step=1)
            if st.button("실행"):
                result = check_multiple(int(num), int(div))
                if "수 없습니다" in result:
                    st.error(result)
                else:
                    st.success(result)

    # 기본 문법
    elif category == "기본 문법":
        from python_practice.basics import hello_world, add, concat_strings, get_type

        problem = st.selectbox("문제 선택", ["Hello World", "덧셈", "문자열 연결", "타입 확인"])

        if problem == "Hello World":
            st.subheader("Hello World 출력")
            if st.button("실행"):
                st.code(hello_world())

        elif problem == "덧셈":
            st.subheader("두 수의 합")
            col1, col2 = st.columns(2)
            a = col1.number_input("첫 번째", value=10.0)
            b = col2.number_input("두 번째", value=20.0)
            if st.button("실행"):
                st.success(f"결과: {add(a, b)}")

        elif problem == "문자열 연결":
            st.subheader("문자열 연결")
            s1 = st.text_input("첫 번째 문자열", value="Hello, ")
            s2 = st.text_input("두 번째 문자열", value="World!")
            if st.button("실행"):
                st.success(f"결과: {concat_strings(s1, s2)}")

        elif problem == "타입 확인":
            st.subheader("Python 자료형 확인")
            val = st.text_input("값 입력", value="42")
            if st.button("실행"):
                st.info(get_type(val))

    # 반복문
    elif category == "반복문":
        from python_practice.loop import sum_to_n, count_even_odd, multiplication_table

        problem = st.selectbox("문제 선택", ["1~N 합계", "홀짝 분류", "구구단"])

        if problem == "1~N 합계":
            st.subheader("1부터 N까지 합계")
            n = st.number_input("N 입력", min_value=1, max_value=10000, value=10, step=1)
            if st.button("실행"):
                st.success(f"1부터 {n}까지의 합: {sum_to_n(int(n))}")

        elif problem == "홀짝 분류":
            st.subheader("리스트에서 홀수/짝수 분류")
            raw = st.text_input("숫자를 쉼표로 구분하여 입력", value="1,2,3,4,5,6,7,8,9,10")
            if st.button("실행"):
                try:
                    nums = [int(x.strip()) for x in raw.split(",")]
                    result = count_even_odd(nums)
                    st.write(result)
                except ValueError:
                    st.error("정수만 입력해 주세요.")

        elif problem == "구구단":
            st.subheader("구구단")
            n = st.number_input("단 입력 (1~9)", min_value=1, max_value=9, value=3, step=1)
            if st.button("실행"):
                st.text(multiplication_table(int(n)))

    # 함수
    elif category == "함수":
        from python_practice.function import factorial, fibonacci, is_palindrome

        problem = st.selectbox("문제 선택", ["팩토리얼", "피보나치 수열", "회문 확인"])

        if problem == "팩토리얼":
            st.subheader("팩토리얼 계산")
            n = st.number_input("N 입력", min_value=0, max_value=20, value=5, step=1)
            if st.button("실행"):
                try:
                    st.success(f"{n}! = {factorial(int(n))}")
                except ValueError as e:
                    st.error(str(e))

        elif problem == "피보나치 수열":
            st.subheader("피보나치 수열")
            n = st.number_input("N번째까지", min_value=1, max_value=30, value=10, step=1)
            if st.button("실행"):
                st.write(fibonacci(int(n)))

        elif problem == "회문 확인":
            st.subheader("회문(Palindrome) 확인")
            text = st.text_input("문자열 입력", value="racecar")
            if st.button("실행"):
                result = is_palindrome(text)
                if result:
                    st.success(f"'{text}'는 회문입니다.")
                else:
                    st.info(f"'{text}'는 회문이 아닙니다.")

    # 자료형
    elif category == "자료형":
        from python_practice.datatype import string_methods

        st.subheader("문자열 메서드 탐구")
        text = st.text_input("문자열 입력", value="  Hello, Python!  ")
        if st.button("실행"):
            result = string_methods(text)
            for k, v in result.items():
                st.write(f"**{k}**: `{v}`")


# ─────────────────────────────────────────────
# 2. MySQL Practice
# ─────────────────────────────────────────────
elif menu == "MySQL Practice":
    import pathlib
    from db.query import run_sql

    st.title("🗄️ MySQL Practice")

    # SQL 예제 파일 목록
    SQL_EXAMPLES = {
        "SELECT": "sql/select.sql",
        "WHERE": "sql/where.sql",
        "ORDER BY": "sql/order_by.sql",
        "GROUP BY": "sql/group_by.sql",
        "HAVING": "sql/having.sql",
        "JOIN": "sql/join.sql",
        "SUBQUERY": "sql/subquery.sql",
    }

    # 예제 불러오기
    st.subheader("SQL 예제 선택")
    cols = st.columns(len(SQL_EXAMPLES))
    for i, (label, path) in enumerate(SQL_EXAMPLES.items()):
        if cols[i].button(label):
            try:
                content = pathlib.Path(path).read_text(encoding="utf-8")
                st.session_state["sql_editor"] = content
            except FileNotFoundError:
                st.error(f"파일을 찾을 수 없습니다: {path}")

    # SQL 에디터
    st.subheader("SQL Editor")
    default_sql = st.session_state.get(
        "sql_editor",
        "SELECT *\nFROM actor\nLIMIT 10;",
    )
    sql_input = st.text_area("SQL 입력", value=default_sql, height=200)

    allow_write = os.getenv("ALLOW_WRITE_SQL", "false").lower() == "true"
    if allow_write:
        st.warning("⚠️ ALLOW_WRITE_SQL=true — INSERT/UPDATE/DELETE가 허용된 상태입니다.")

    run_col, _ = st.columns([1, 5])
    if run_col.button("▶ SQL 실행", type="primary"):
        if not sql_input.strip():
            st.warning("SQL을 입력해 주세요.")
        else:
            with st.spinner("실행 중..."):
                result = run_sql(sql_input.strip())

            if result["success"]:
                st.success(f"✅ 실행 성공  |  조회 결과: **{result['rowcount']}건**  |  실행시간: **{result['elapsed']:.3f}sec**")
                if result["df"] is not None:
                    if result["df"].empty:
                        st.info("결과가 없습니다.")
                    else:
                        st.dataframe(result["df"], use_container_width=True)
                else:
                    st.info(f"영향 받은 행: {result['rowcount']}건")
            else:
                st.error(f"❌ 실행 실패")
                if result["error_code"]:
                    st.write(f"**오류 코드:** `{result['error_code']}`")
                st.write(f"**오류 메시지:** {result['error_message']}")


# ─────────────────────────────────────────────
# 3. DB Connection
# ─────────────────────────────────────────────
elif menu == "DB Connection":
    from db.connection import get_connection_status

    st.title("🔌 DB Connection")

    status = get_connection_status()

    st.subheader("연결 정보")
    col1, col2 = st.columns(2)
    col1.metric("Host", status["host"] or "(미설정)")
    col2.metric("Port", status["port"] or "3306")
    col1.metric("Database", status["database"] or "(미설정)")
    col2.metric("User", status["user"] or "(미설정)")
    # 비밀번호는 절대 표시하지 않음

    st.divider()

    if st.button("🔄 Test Connection", type="primary"):
        result = get_connection_status()
        if result["success"]:
            st.success(f"✅ {result['message']}")
        else:
            st.error(f"❌ {result['message']}")


# ─────────────────────────────────────────────
# 4. Environment
# ─────────────────────────────────────────────
elif menu == "Environment":
    st.title("⚙️ Environment")

    def get_pkg_version(name: str) -> str:
        try:
            return importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            return "(알 수 없음)"

    # Render 환경인지 로컬인지 구분 (Render는 RENDER 환경변수를 제공함)
    is_render = os.getenv("RENDER", "") != ""
    env_label = "Render" if is_render else "Local"

    info = {
        "Environment": env_label,
        "Python Version": sys.version.split()[0],
        "Streamlit Version": get_pkg_version("streamlit"),
        "pandas Version": get_pkg_version("pandas"),
        "MySQL Connector Version": get_pkg_version("mysql-connector-python"),
        "Current Database": os.getenv("MYSQL_DATABASE", "(미설정)"),
        "ALLOW_WRITE_SQL": os.getenv("ALLOW_WRITE_SQL", "false"),
        "Platform": platform.system(),
    }

    for key, value in info.items():
        st.write(f"**{key}:** `{value}`")
