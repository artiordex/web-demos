"""함수 실습 모듈."""


def factorial(n: int) -> int:
    """팩토리얼 계산 (재귀)"""
    if n < 0:
        raise ValueError("음수는 팩토리얼을 계산할 수 없습니다.")
    if n == 0:
        return 1
    return n * factorial(n - 1)


def fibonacci(n: int) -> list[int]:
    """피보나치 수열 n번째까지 반환"""
    if n <= 0:
        return []
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


def is_palindrome(text: str) -> bool:
    """회문(앞뒤 동일) 여부 확인"""
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]
