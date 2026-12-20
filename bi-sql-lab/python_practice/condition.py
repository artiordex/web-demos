"""
조건문 실습 모듈.
연습문제 5-1 ~ 5-6 구현
"""

import datetime


# ── 연습문제 5-1: 나머지 판별 ──────────────────────────────────────
def remainder_result(a: int, b: int) -> str:
    """연습문제 5-1 — b로 a를 나눈 나머지가 3 초과→실패, 3이면→무승부, 3 미만→성공."""
    if b == 0:
        return "나누는 수(b)는 0이 될 수 없습니다."
    remainder = a % b
    if remainder > 3:
        return f"{a} % {b} = {remainder} → 실패"
    elif remainder == 3:
        return f"{a} % {b} = {remainder} → 무승부"
    else:
        return f"{a} % {b} = {remainder} → 성공"


# ── 연습문제 5-2: 홀수/짝수 판별기 ────────────────────────────────
def odd_even_checker(number: int) -> str:
    """연습문제 5-2 — 정수가 홀수인지 짝수인지 판별 (0은 짝수)."""
    if not isinstance(number, int):
        return "정수를 입력해야 합니다."
    if number % 2 == 0:
        return f"입력하신 {number}는 짝수입니다."
    return f"입력하신 {number}는 홀수입니다."


# ── 연습문제 5-3/5-4: 학교 종류 판별 ──────────────────────────────
def school_checker(birth_year: int) -> str:
    """
    연습문제 5-3/5-4 — 태어난 연도로 학교 종류 판별.
    나이 = 현재년도 - 태어난년도 + 1
    26세 이하 20세 이상 → 대학생
    20세 미만 17세 이상 → 고등학생
    17세 미만 14세 이상 → 중학생
    14세 미만  8세 이상 → 초등학생
    그 외        → 학생이 아닙니다
    """
    current_year = datetime.date.today().year
    if birth_year < 1900 or birth_year > current_year:
        return f"올바른 출생 연도를 입력하세요. (1900 ~ {current_year})"
    age = current_year - birth_year + 1
    if 20 <= age <= 26:
        return f"태어난 연도: {birth_year} / 나이: {age}세 → 대학생"
    elif 17 <= age < 20:
        return f"태어난 연도: {birth_year} / 나이: {age}세 → 고등학생"
    elif 14 <= age < 17:
        return f"태어난 연도: {birth_year} / 나이: {age}세 → 중학생"
    elif 8 <= age < 14:
        return f"태어난 연도: {birth_year} / 나이: {age}세 → 초등학생"
    else:
        return f"태어난 연도: {birth_year} / 나이: {age}세 → 학생이 아닙니다."


# ── 연습문제 5-5: 평균 + 과락 판별 ────────────────────────────────
def pass_fail_with_minimum(kor: float, eng: float, math: float) -> str:
    """
    연습문제 5-5 — 평균 70점 이상 AND 모든 과목 40점 이상이면 합격.
    kor=80, eng=75, math=60 → 합격
    """
    for name, score in [("국어", kor), ("영어", eng), ("수학", math)]:
        if not (0 <= score <= 100):
            return f"{name} 점수({score})가 유효하지 않습니다. (0~100)"
    avg = (kor + eng + math) / 3
    all_above_minimum = all(s >= 40 for s in [kor, eng, math])
    if avg >= 70 and all_above_minimum:
        verdict = "합격"
    else:
        reasons = []
        if avg < 70:
            reasons.append(f"평균 {avg:.1f}점 (70점 미만)")
        below = [n for n, s in [("국어", kor), ("영어", eng), ("수학", math)] if s < 40]
        if below:
            reasons.append(f"과락 과목: {', '.join(below)}")
        verdict = "불합격 (" + " / ".join(reasons) + ")"
    return (
        f"국어: {kor} / 영어: {eng} / 수학: {math}\n"
        f"평균: {avg:.1f}점  →  {verdict}"
    )


# ── 연습문제 5-6: 딕셔너리 조건 판별 ──────────────────────────────
def person_category(person: dict) -> str:
    """
    연습문제 5-6 — person 딕셔너리로 카테고리 판별.
    person = {"name": "Yuna", "age": 19, "is_student": True}
    나이 20 이상이고 학생이면 → '대학생 또는 성인 학생'
    20 미만이고 학생이면   → '미성년 학생'
    학생이 아니면          → '일반인'
    """
    required = {"name", "age", "is_student"}
    missing = required - person.keys()
    if missing:
        return f"딕셔너리에 필요한 키가 없습니다: {missing}"
    age = person["age"]
    is_student = person["is_student"]
    if not isinstance(age, (int, float)) or age < 0:
        return "age 값이 올바르지 않습니다."
    if is_student and age >= 20:
        category = "대학생 또는 성인 학생"
    elif is_student and age < 20:
        category = "미성년 학생"
    else:
        category = "일반인"
    return f"이름: {person['name']} / 나이: {age} / 학생: {is_student}  →  {category}"


# ── 기존 함수 (app.py 호환) ────────────────────────────────────────
def check_positive_negative_zero(number: float) -> str:
    if number > 0:
        return f"{number}는 양수입니다."
    elif number == 0:
        return "0입니다."
    return f"{number}는 음수입니다."


def check_even_odd(number: int) -> str:
    if number % 2 == 0:
        return f"{number}는 짝수입니다."
    return f"{number}는 홀수입니다."


def check_adult(age: int) -> str:
    if age < 0:
        return "나이는 0 이상이어야 합니다."
    if age >= 19:
        return f"나이 {age}세 → 성인입니다."
    return f"나이 {age}세 → 미성년자입니다."


def check_pass_fail(score: float) -> str:
    if score < 0 or score > 100:
        return "점수는 0~100 사이여야 합니다."
    if score >= 60:
        return f"{score}점 → 합격입니다."
    return f"{score}점 → 불합격입니다."


def compare_two_numbers(a: float, b: float) -> str:
    if a > b:
        return f"{a} > {b}"
    elif a < b:
        return f"{a} < {b}"
    return f"{a} == {b} (같습니다)"


def check_grade(score: float) -> str:
    if score < 0 or score > 100:
        return "점수는 0~100 사이여야 합니다."
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    return f"{score}점 → 학점: {grade}"


def check_multiple(number: int, divisor: int) -> str:
    if divisor == 0:
        return "나누는 수는 0이 될 수 없습니다."
    if number % divisor == 0:
        return f"{number}는 {divisor}의 배수입니다."
    return f"{number}는 {divisor}의 배수가 아닙니다."
