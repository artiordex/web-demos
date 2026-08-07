"""기본 문법 실습 모듈."""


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
