"""
SQL 실행을 담당하는 모듈.
SELECT 결과는 pandas DataFrame으로 반환한다.
"""

import time
import pandas as pd
import mysql.connector
from mysql.connector import Error

from db.connection import get_connection
from db.sql_validator import validate_sql


def run_sql(sql: str) -> dict:
    """
    SQL을 실행하고 결과를 반환한다.
    반환 형태:
    {
        "success": bool,
        "df": DataFrame | None,  # SELECT 결과
        "rowcount": int,         # 조회/영향 행 수
        "elapsed": float,        # 실행 시간(초)
        "error_code": int | None,
        "error_message": str,
    }
    """
    # SQL 검증
    validation = validate_sql(sql)
    if not validation["allowed"]:
        return {
            "success": False,
            "df": None,
            "rowcount": 0,
            "elapsed": 0.0,
            "error_code": None,
            "error_message": validation["reason"],
        }

    conn = get_connection()
    if conn is None:
        return {
            "success": False,
            "df": None,
            "rowcount": 0,
            "elapsed": 0.0,
            "error_code": None,
            "error_message": "MySQL 연결 실패. 환경변수 및 DB 상태를 확인해 주세요.",
        }

    cursor = None
    start = time.perf_counter()
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql)

        first_keyword = sql.strip().split()[0].upper()
        is_select = first_keyword in {"SELECT", "SHOW", "DESCRIBE", "DESC", "EXPLAIN"}

        if is_select:
            rows = cursor.fetchall()
            elapsed = time.perf_counter() - start
            df = pd.DataFrame(rows) if rows else pd.DataFrame()
            return {
                "success": True,
                "df": df,
                "rowcount": len(rows),
                "elapsed": elapsed,
                "error_code": None,
                "error_message": "",
            }
        else:
            conn.commit()
            elapsed = time.perf_counter() - start
            return {
                "success": True,
                "df": None,
                "rowcount": cursor.rowcount,
                "elapsed": elapsed,
                "error_code": None,
                "error_message": "",
            }

    except Error as e:
        elapsed = time.perf_counter() - start
        return {
            "success": False,
            "df": None,
            "rowcount": 0,
            "elapsed": elapsed,
            "error_code": e.errno,
            "error_message": str(e),
        }
    finally:
        if cursor:
            cursor.close()
        conn.close()
