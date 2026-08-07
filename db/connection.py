"""
MySQL 데이터베이스 연결을 담당하는 모듈.
환경변수에서 연결 정보를 읽어 connection을 생성하고 반환한다.
Aiven MySQL의 TLS 연결도 지원한다.
"""

import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()


def _get_config(key: str, default: str = "") -> str:
    """os.environ 또는 st.secrets에서 설정값을 읽어온다."""
    val = os.getenv(key)
    if val:
        return str(val)
    try:
        import streamlit as st
        if hasattr(st, "secrets") and key in st.secrets:
            return str(st.secrets[key])
    except Exception:
        pass
    return default


def get_connection() -> mysql.connector.MySQLConnection | None:
    """환경변수/st.secrets를 읽어 MySQL connection을 반환한다. 실패 시 None 반환."""
    host = _get_config("MYSQL_HOST")
    port_str = _get_config("MYSQL_PORT", "3306")
    user = _get_config("MYSQL_USER")
    password = _get_config("MYSQL_PASSWORD")
    database = _get_config("MYSQL_DATABASE")

    # 필수 환경변수 확인
    if not all([host, user, password, database]):
        return None

    try:
        port = int(port_str)
        conn = mysql.connector.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
            # Aiven MySQL은 TLS를 요구하므로 ssl_disabled=False로 설정
            ssl_disabled=False,
            connection_timeout=10,
        )
        return conn
    except Error:
        return None


def get_connection_status() -> dict:
    """연결 상태와 오류 메시지를 반환한다."""
    host = _get_config("MYSQL_HOST")
    port_str = _get_config("MYSQL_PORT", "3306")
    user = _get_config("MYSQL_USER")
    password = _get_config("MYSQL_PASSWORD")
    database = _get_config("MYSQL_DATABASE")

    if not all([host, user, password, database]):
        return {
            "success": False,
            "message": "MySQL 환경변수(Secrets)가 설정되지 않았습니다. Streamlit App Settings -> Secrets 확인 필요",
            "host": host or "",
            "port": port_str,
            "user": user or "",
            "database": database or "",
        }

    try:
        port = int(port_str)
        conn = mysql.connector.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
            ssl_disabled=False,
            connection_timeout=10,
        )
        conn.close()
        return {
            "success": True,
            "message": "MySQL 연결 성공",
            "host": host,
            "port": port_str,
            "user": user,
            "database": database,
        }
    except Error as e:
        return {
            "success": False,
            "message": f"MySQL 연결 실패: {e}",
            "host": host,
            "port": port_str,
            "user": user,
            "database": database,
        }

