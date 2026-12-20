"""
자료형 실습 모듈.
연습문제 3 (문자열), 3-1 (리스트), 4 (문자열 인덱싱) 구현
"""


# ── 연습문제 3: 문자열 연결 ─────────────────────────────────────────
def string_concat_quiz() -> dict:
    """연습문제 3 — a+c*3+b → '아메리카노를많이많이많이좋아한다'."""
    a = "아메리카노를"
    b = "좋아한다"
    c = "많이"
    result = a + c * 3 + b
    return {
        "a": a,
        "b": b,
        "c": c,
        "결과 (a + c*3 + b)": result,
    }


# ── 연습문제 3-1: 리스트 조작 ──────────────────────────────────────
def list_food_quiz(food: list[str]) -> dict:
    """
    연습문제 3-1 — food 리스트 조작.
    2번: 리스트 확인
    3번: 앞에 '파이썬이', 뒤에 '집' 삽입
    4번: pop()으로 첫 번째 요소('파이썬이') 삭제
    5번: remove()로 '집' 삭제
    """
    if not food:
        raise ValueError("food 리스트는 비어 있으면 안 됩니다.")

    result = {"원본 food": food[:]}

    # 3번: 삽입
    food_mod = food[:]
    food_mod.insert(0, "파이썬이")
    food_mod.append("집")
    result["3번 — insert/append 후"] = food_mod[:]

    # 4번: pop(0)
    popped = food_mod.pop(0)
    result["4번 — pop(0) 제거 값"] = popped
    result["4번 — pop 후 리스트"] = food_mod[:]

    # 5번: remove('집')
    if "집" in food_mod:
        food_mod.remove("집")
    result["5번 — remove('집') 후"] = food_mod[:]

    return result


# ── 연습문제 4: 문자열 인덱싱 ──────────────────────────────────────
def string_indexing_quiz() -> dict:
    """연습문제 4 — '20190505chicken19000' 인덱싱으로 분리."""
    a = "20190505chicken19000"
    year  = a[0:4]
    day   = a[4:8]
    menu  = a[8:15]
    money = a[15:]
    return {
        "원본 a": a,
        "year  (a[0:4])":  year,
        "day   (a[4:8])":  day,
        "menu  (a[8:15])": menu,
        "money (a[15:])":  money,
    }


# ── 기존 유틸 (app.py 호환) ────────────────────────────────────────
def list_operations(items: list) -> dict:
    return {
        "원본": items,
        "길이": len(items),
        "정렬": sorted(items, key=lambda x: (isinstance(x, str), x)),
        "역순": list(reversed(items)),
    }


def dict_operations(data: dict) -> dict:
    return {
        "키 목록": list(data.keys()),
        "값 목록": list(data.values()),
        "항목 수": len(data),
    }


def string_methods(text: str) -> dict:
    return {
        "원본": text,
        "대문자": text.upper(),
        "소문자": text.lower(),
        "길이": len(text),
        "공백 제거": text.strip(),
        "단어 수": len(text.split()),
    }
