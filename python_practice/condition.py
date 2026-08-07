"""
조건문 실습 모듈.
각 문제는 독립적인 함수로 구현되어 있으며
app.py에서 import하여 사용한다.
"""


def check_positive_negative_zero(number: float) -> str:
    """① 양수 / 0 / 음수 판별"""
    if number > 0:
        return f"{number}는 양수입니다."
    elif number == 0:
        return "0입니다."
    else:
        return f"{number}는 음수입니다."


def check_even_odd(number: int) -> str:
    """② 홀수 / 짝수 판별"""
    if number % 2 == 0:
        return f"{number}는 짝수입니다."
    return f"{number}는 홀수입니다."


def check_adult(age: int) -> str:
    """③ 성인 / 미성년자 판별"""
    if age < 0:
        return "나이는 0 이상이어야 합니다."
    if age >= 19:
        return f"나이 {age}세 → 성인입니다."
    return f"나이 {age}세 → 미성년자입니다."


def check_pass_fail(score: float) -> str:
    """④ 합격 / 불합격 판별 (60점 이상 합격)"""
    if score < 0 or score > 100:
        return "점수는 0~100 사이여야 합니다."
    if score >= 60:
        return f"{score}점 → 합격입니다."
    return f"{score}점 → 불합격입니다."


def compare_two_numbers(a: float, b: float) -> str:
    """⑤ 두 숫자 비교"""
    if a > b:
        return f"{a} > {b}"
    elif a < b:
        return f"{a} < {b}"
    return f"{a} == {b} (같습니다)"


def check_grade(score: float) -> str:
    """⑥ 학점 판별 (A/B/C/D/F)"""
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
    """⑦ 특정 배수 판별"""
    if divisor == 0:
        return "나누는 수는 0이 될 수 없습니다."
    if number % divisor == 0:
        return f"{number}는 {divisor}의 배수입니다."
    return f"{number}는 {divisor}의 배수가 아닙니다."
