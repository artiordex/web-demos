"""
MySQL 데이터베이스 연결을 담당하는 모듈.
환경변수에서 연결 정보를 읽어 connection을 생성하고 반환한다.
Aiven MySQL의 TLS 연결도 지원한다.
"""

import os
import mysql.connector
from mysql.connector import Error


def get_connection() -> mysql.connector.MySQLConnection | None:
    """환경변수를 읽어 MySQL connection을 반환한다. 실패 시 None 반환."""
    host = os.getenv("MYSQL_HOST")
    port_str = os.getenv("MYSQL_PORT", "3306")
    user = os.getenv("MYSQL_USER")
    password = os.getenv("MYSQL_PASSWORD")
    database = os.getenv("MYSQL_DATABASE")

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
    host = os.getenv("MYSQL_HOST")
    port_str = os.getenv("MYSQL_PORT", "3306")
    user = os.getenv("MYSQL_USER")
    password = os.getenv("MYSQL_PASSWORD")
    database = os.getenv("MYSQL_DATABASE")

    if not all([host, user, password, database]):
        return {
            "success": False,
            "message": "MySQL 환경변수가 설정되지 않았습니다. (.env 또는 Render 환경변수 확인)",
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
