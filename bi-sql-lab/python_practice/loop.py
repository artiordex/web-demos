"""
반복문 실습 모듈.
연습문제 1~8 구현
"""

import random


# ── 연습문제 1: 기본 반복 출력 ─────────────────────────────────────
def repeat_hello(n: int) -> list[str]:
    """연습문제 1-(1) — n번 '안녕' 출력 (리스트로 반환)."""
    if n < 0:
        raise ValueError("횟수는 0 이상이어야 합니다.")
    return ["안녕"] * n


def star_stairs_simple(n: int) -> list[str]:
    """연습문제 1-(2) — n줄, 1~n개 별 찍기."""
    if n < 0:
        raise ValueError("줄 수는 0 이상이어야 합니다.")
    return ["*" * i for i in range(1, n + 1)]


# ── 연습문제 2: 별 찍기 패턴 ───────────────────────────────────────
def star_left_bottom(n: int) -> list[str]:
    """연습문제 2-(1) — 왼쪽 아래 직각삼각형."""
    if n < 0:
        raise ValueError("높이는 0 이상이어야 합니다.")
    return ["*" * i for i in range(1, n + 1)]


def star_right_bottom(n: int) -> list[str]:
    """연습문제 2-(2-1) — 오른쪽 아래 직각삼각형."""
    if n < 0:
        raise ValueError("높이는 0 이상이어야 합니다.")
    return [" " * (n - i) + "*" * i for i in range(1, n + 1)]


def star_left_top(n: int) -> list[str]:
    """연습문제 2-(3) — 왼쪽 위 직각삼각형 (역삼각형)."""
    if n < 0:
        raise ValueError("높이는 0 이상이어야 합니다.")
    return ["*" * i for i in range(n, 0, -1)]


def star_right_top(n: int) -> list[str]:
    """연습문제 2-(3-1) — 오른쪽 위 직각삼각형."""
    if n < 0:
        raise ValueError("높이는 0 이상이어야 합니다.")
    return [" " * (n - i) + "*" * i for i in range(n, 0, -1)]


# ── 연습문제 3: 리스트·딕셔너리 요소 연산 ──────────────────────────
def multiply_list(x: list[int | float], factor: int = 10) -> dict:
    """
    연습문제 3-(1) — 리스트 요소에 factor 곱하기.
    원본 x = [3, 6, 9, -20, 7, 5]
    """
    result = [v * factor for v in x]
    return {
        "원본": x,
        f"각 요소 × {factor}": result,
    }


def add_to_dict_values(y: dict[str, int | float], addend: int = 10) -> dict:
    """
    연습문제 3-(2) — 딕셔너리 값에 addend 더하기.
    y = {"math": 70, "science": 80, "english": 20}
    """
    result = {k: v + addend for k, v in y.items()}
    return {
        "원본": y,
        f"각 값 + {addend}": result,
    }


# ── 연습문제 4: 숫자 맞추기 게임 ───────────────────────────────────
def number_guess_game(secret: int | None = None) -> dict:
    """
    연습문제 4 — 1~100 랜덤 숫자 맞추기.
    Streamlit에서는 단계별로 호출하므로, secret을 외부에서 주입 가능.
    반환: {"secret": int, "hint": ""}
    """
    if secret is None:
        secret = random.randint(1, 100)
    return {"secret": secret}


def number_guess_check(secret: int, guess: int) -> str:
    """guess가 secret보다 크다/작다/정답 반환."""
    if not (1 <= guess <= 100):
        return "1~100 사이의 숫자를 입력하세요."
    if guess < secret:
        return f"{guess} → 너무 작습니다! 더 큰 수를 입력하세요."
    elif guess > secret:
        return f"{guess} → 너무 큽니다! 더 작은 수를 입력하세요."
    return f"{guess} → 정답입니다!"


# ── 연습문제 5: 리스트 필터링 + 구구단 ────────────────────────────
def filter_long_words(words: list[str], min_len: int = 6) -> list[str]:
    """연습문제 5-(1) — min_len 글자 이상인 단어만 추출."""
    return [w for w in words if len(w) >= min_len]


def multiplication_table_all() -> list[str]:
    """연습문제 5-(2) — 구구단 1~9단 전체."""
    lines = []
    for dan in range(1, 10):
        for i in range(1, 10):
            lines.append(f"{dan} × {i} = {dan * i}")
        lines.append("")
    return lines


# ── 연습문제 6: FizzBuzz 확장 ──────────────────────────────────────
def fizzbuzz_extended(limit: int) -> list[str]:
    """
    연습문제 6 — 1~limit까지:
    3과 5의 공배수 → '3과 5의 공배수'
    3의 배수       → '3의배수'
    5의 배수       → '5의배수'
    그 외          → 숫자 문자열
    """
    if limit < 1:
        raise ValueError("limit는 1 이상이어야 합니다.")
    result = []
    for i in range(1, limit + 1):
        if i % 15 == 0:
            result.append("3과 5의 공배수")
        elif i % 3 == 0:
            result.append("3의배수")
        elif i % 5 == 0:
            result.append("5의배수")
        else:
            result.append(str(i))
    return result


# ── 연습문제 7: 합계 누적 (예외처리 포함) ──────────────────────────
def accumulate_sum(inputs: list[str]) -> dict:
    """
    연습문제 7 — 문자열 리스트에서 숫자는 누적, 's'/'S'는 합계 출력, 나머지는 오류.
    반환: {"total": int, "log": [str], "error": str|None}
    """
    total = 0
    log: list[str] = []
    for raw in inputs:
        raw = raw.strip()
        if raw.lower() == "s":
            log.append(f"s 입력 → 합계는? {total}")
            break
        try:
            value = int(raw)
            total += value
            log.append(f"{value} 누적 → 현재 합계: {total}")
        except ValueError:
            log.append(f"[오류] '{raw}'은(는) 숫자나 s/S가 아닙니다 (무시).")
    return {"total": total, "log": log}


# ── 연습문제 8: 사람별 평균 ────────────────────────────────────────
def person_averages(
    kor_score: list[float],
    math_score: list[float],
    eng_score: list[float],
    names: list[str] | None = None,
) -> list[dict]:
    """
    연습문제 8 — 과목별 점수 리스트로 사람별 평균 계산.
    기본 데이터: kor=[39,69,20,100,80], math=[32,59,85,30,90], eng=[49,70,48,60,100]
    """
    lengths = {len(kor_score), len(math_score), len(eng_score)}
    if len(lengths) != 1:
        raise ValueError("세 과목 리스트의 길이가 동일해야 합니다.")
    n = len(kor_score)
    if names is None:
        names = [chr(65 + i) for i in range(n)]  # A, B, C ...
    if len(names) != n:
        raise ValueError("이름 리스트와 점수 리스트의 길이가 다릅니다.")
    result = []
    for i in range(n):
        avg = (kor_score[i] + math_score[i] + eng_score[i]) / 3
        result.append({
            "이름": names[i],
            "국어": kor_score[i],
            "수학": math_score[i],
            "영어": eng_score[i],
            "평균": round(avg, 2),
        })
    return result


# ── 기존 함수 (app.py 호환) ────────────────────────────────────────
def sum_to_n(n: int) -> int:
    if n < 0:
        raise ValueError("n은 0 이상이어야 합니다.")
    return sum(range(1, n + 1))


def count_even_odd(numbers: list[int]) -> dict:
    evens = [x for x in numbers if x % 2 == 0]
    odds = [x for x in numbers if x % 2 != 0]
    return {"짝수": evens, "홀수": odds, "짝수 개수": len(evens), "홀수 개수": len(odds)}


def multiplication_table(n: int) -> str:
    lines = [f"{n} × {i} = {n * i}" for i in range(1, 10)]
    return "\n".join(lines)
