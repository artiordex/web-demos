"""반복문 실습 모듈."""


def sum_to_n(n: int) -> int:
    """1부터 n까지 합계"""
    return sum(range(1, n + 1))


def count_even_odd(numbers: list[int]) -> dict:
    """리스트에서 홀수/짝수 개수"""
    evens = [x for x in numbers if x % 2 == 0]
    odds = [x for x in numbers if x % 2 != 0]
    return {"짝수": evens, "홀수": odds, "짝수 개수": len(evens), "홀수 개수": len(odds)}


def multiplication_table(n: int) -> str:
    """n단 구구단 문자열 반환"""
    lines = [f"{n} × {i} = {n * i}" for i in range(1, 10)]
    return "\n".join(lines)
