"""
SQL 입력을 검증하는 모듈.
외부 배포 환경에서 위험한 SQL 실행을 차단한다.
"""

import os
import re


# 항상 허용하는 SQL 명령
ALLOWED_READ_COMMANDS = {"SELECT", "SHOW", "DESCRIBE", "DESC", "EXPLAIN"}

# ALLOW_WRITE_SQL=true일 때 추가로 허용하는 명령
ALLOWED_WRITE_COMMANDS = {"INSERT", "UPDATE", "DELETE"}

# 환경과 상관없이 무조건 차단
ALWAYS_BLOCKED = {"DROP", "TRUNCATE", "ALTER", "CREATE", "GRANT", "REVOKE"}


def _get_first_keyword(sql: str) -> str:
    """SQL 첫 번째 키워드를 추출한다."""
    cleaned = sql.strip().lstrip("--").strip()
    # 멀티라인 주석 제거
    cleaned = re.sub(r"/\*.*?\*/", "", cleaned, flags=re.DOTALL)
    tokens = cleaned.strip().split()
    if not tokens:
        return ""
    return tokens[0].upper()


def _has_multiple_statements(sql: str) -> bool:
    """세미콜론으로 구분된 다중 Statement가 있는지 확인한다."""
    # 문자열 리터럴 내의 세미콜론은 무시하고 간단히 검사
    statements = [s.strip() for s in sql.split(";") if s.strip()]
    return len(statements) > 1


def validate_sql(sql: str) -> dict:
    """
    SQL을 검증하고 결과를 반환한다.
    반환: {"allowed": bool, "reason": str}
    """
    if not sql or not sql.strip():
        return {"allowed": False, "reason": "SQL이 비어 있습니다."}

    # 다중 Statement 차단
    if _has_multiple_statements(sql):
        return {
            "allowed": False,
            "reason": "다중 SQL Statement는 허용되지 않습니다. SQL을 하나씩 실행해 주세요.",
        }

    first_keyword = _get_first_keyword(sql)

    if not first_keyword:
        return {"allowed": False, "reason": "SQL 키워드를 인식할 수 없습니다."}

    # 무조건 차단
    if first_keyword in ALWAYS_BLOCKED:
        return {
            "allowed": False,
            "reason": f"'{first_keyword}' 명령은 보안상 차단됩니다.",
        }

    # 읽기 명령은 항상 허용
    if first_keyword in ALLOWED_READ_COMMANDS:
        return {"allowed": True, "reason": ""}

    # 쓰기 명령: ALLOW_WRITE_SQL 환경변수 확인
    allow_write = os.getenv("ALLOW_WRITE_SQL", "false").lower() == "true"
    if first_keyword in ALLOWED_WRITE_COMMANDS:
        if allow_write:
            return {"allowed": True, "reason": ""}
        else:
            return {
                "allowed": False,
                "reason": f"'{first_keyword}' 명령은 현재 비활성화되어 있습니다. (ALLOW_WRITE_SQL=false)",
            }

    return {
        "allowed": False,
        "reason": f"'{first_keyword}' 명령은 허용되지 않습니다.",
    }
