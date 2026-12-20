"""
파이썬의 기본 실습 모듈.
연습문제 1, 2-1, 2-2 구현
"""


def square_of_ten() -> dict:
    """연습문제 1 — 10의 제곱을 두 가지 방법으로 출력."""
    method1 = 10 ** 2
    method2 = 10 * 10
    return {
        "** 연산자": method1,
        "* 연산자": method2,
    }


def fruit_total(apple: int, orange: int) -> dict:
    """연습문제 2-1 — 사과·오렌지 개수로 총 과일 수 계산."""
    if apple < 0 or orange < 0:
        raise ValueError("과일 개수는 0 이상이어야 합니다.")
    total = apple + orange
    return {
        "apple (사과)": apple,
        "orange (오렌지)": orange,
        "total (합계)": total,
    }


def score_average(kor: float, eng: float, math: float) -> dict:
    """연습문제 2-2 — 세 과목 점수 평균 계산."""
    for name, val in [("국어", kor), ("영어", eng), ("수학", math)]:
        if not (0 <= val <= 100):
            raise ValueError(f"{name} 점수는 0~100 사이여야 합니다.")
    avg = (kor + eng + math) / 3
    return {
        "kor (국어)": kor,
        "eng (영어)": eng,
        "math (수학)": math,
        "avg (평균)": round(avg, 2),
    }


def hello_world() -> str:
    return "Hello, World!"


def add(a: float, b: float) -> float:
    return a + b


def concat_strings(s1: str, s2: str) -> str:
    return s1 + s2


def get_type(value: str) -> str:
    """문자열로 입력받은 값의 Python 타입을 반환한다."""
    for converter in (int, float):
        try:
            converted = converter(value)
            return f"입력값: {converted!r}  타입: {type(converted).__name__}"
        except ValueError:
            continue
    if value.lower() in ("true", "false"):
        return f"입력값: {value.lower() == 'true'}  타입: bool"
    return f"입력값: {value!r}  타입: str"
