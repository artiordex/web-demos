"""
함수 실습 모듈.
연습문제 1~4 + 팩토리얼 + 파이썬 심화(enumerate/lambda/map/list comprehension/OOP)
"""

from __future__ import annotations


# ── 함수 연습문제 1: div ────────────────────────────────────────────
def div(a: int | float, b: int | float) -> tuple[int, int | float]:
    """
    연습문제 1 — 앞의 숫자를 뒤로 나눈 몫과 나머지를 튜플로 반환.
    div(10, 3) → (3, 1)
    """
    if b == 0:
        raise ZeroDivisionError("나누는 수(b)는 0이 될 수 없습니다.")
    return (a // b, a % b)


# ── 함수 연습문제 2: div2 ───────────────────────────────────────────
def div2(a: int | float, b: int | float) -> tuple[int, int | float] | str:
    """
    연습문제 2 — 작은 수로 큰 수를 나눈 몫과 나머지 반환.
    두 수 중 작은 수가 0이면 '0은 사용할 수 없습니다.' 반환.
    div2(3, 5) → (1, 2)   # 5 // 3 = 1, 5 % 3 = 2
    div2(0, 5) → '0은 사용할 수 없습니다.'
    """
    smaller = min(a, b)
    larger  = max(a, b)
    if smaller == 0:
        return "0은 사용할 수 없습니다."
    return (larger // smaller, larger % smaller)


# ── 함수 연습문제 3: 문자열 끊기 ────────────────────────────────────
def split_string(string: str, unit: int = 2) -> list[str]:
    """
    연습문제 3 — 문자열을 unit 단위로 끊어서 리스트로 반환.
    split_string('테스트를 위한 문장입니다.') → ['테스', '트를', ' 위', '한 ', '문장', '입니', '다.']
    """
    if unit < 1:
        raise ValueError("unit은 1 이상이어야 합니다.")
    if not string:
        return []
    result = []
    idx = 0
    while idx < len(string):
        result.append(string[idx: idx + unit])
        idx += unit
    return result


# ── 함수 연습문제 4: add_all (*args) ────────────────────────────────
def add_all(*args: int | float) -> int | float:
    """
    연습문제 4 — 가변 인자의 합계 반환.
    add_all(1, 2, 3, 4, 5, 6, 7, 8, 9, 10) → 55
    """
    if not args:
        return 0
    for i, v in enumerate(args):
        if not isinstance(v, (int, float)):
            raise TypeError(f"인자 {i+1}번째({v!r})가 숫자가 아닙니다.")
    return sum(args)


# ── 함수 연습문제 5: factorial ──────────────────────────────────────
def factorial(n: int) -> int:
    """팩토리얼 계산. 5! = 120."""
    if not isinstance(n, int):
        raise TypeError("정수만 입력 가능합니다.")
    if n < 0:
        raise ValueError("음수는 팩토리얼을 계산할 수 없습니다.")
    if n == 0:
        return 1
    return n * factorial(n - 1)


# ── 파이썬 심화: enumerate — 빵집 번호표 ────────────────────────────
def bakery_queue(people: list[str]) -> list[tuple[int, str]]:
    """
    파이썬 심화 Pop quiz — 번호표 나누기.
    출력: '대기번호 x번: 이름'
    반환: [(번호, 이름), ...]
    """
    if not people:
        return []
    result = []
    for num, name in enumerate(people, start=1):
        print(f"대기번호 {num}번 : {name}")
        result.append((num, name))
    return result


# ── 파이썬 심화: lambda + map ────────────────────────────────────────
def map_to_string(items: list) -> list[str]:
    """연습 문제 1 — lambda + map으로 요소를 문자열로 변환."""
    return list(map(lambda x: str(x), items))


def map_square(numbers: list[int]) -> list[int]:
    """연습 문제 2 — 1~10 정수 리스트 요소의 제곱값 리스트 반환."""
    return list(map(lambda x: x ** 2, numbers))


# ── 파이썬 심화: list comprehension ─────────────────────────────────
def lc_multiplication_2() -> list[int]:
    """Quiz 1 — 구구단 2단 list comprehension."""
    return [2 * i for i in range(1, 10)]


def lc_word_analysis(sentence: str) -> list[str]:
    """Quiz 2 — 문장을 띄어쓰기 별로 분리."""
    return sentence.split()


def lc_square_under_50() -> list[int]:
    """2) for+if Quiz 1 — 1~10 제곱 중 50 이하."""
    return [i ** 2 for i in range(1, 11) if i ** 2 <= 50]


def lc_short_words(sentence: str, max_len: int = 5) -> list[str]:
    """2) for+if Quiz 2 — 띄어쓰기 기준으로 나눈 후 길이 max_len 미만인 단어만."""
    return [w for w in sentence.split() if len(w) < max_len]


def lc_transform_scores(numbers: list[int]) -> list[int]:
    """
    Quiz 1 — 40 이하 → +5, 40 초과 → 41로 변경.
    """
    return [n + 5 if n <= 40 else 41 for n in numbers]


def lc_pass_filter(
    score_list: list[tuple[str, int]], cutline: int = 60
) -> list[tuple[str, str]]:
    """
    Quiz 2 — (이름, 점수) 리스트에서 cutline 이상이면 '통과', 미만이면 '미통과'.
    """
    return [(name, "통과" if score >= cutline else "미통과") for name, score in score_list]


# ── 파이썬 심화: OOP — Human / Child 클래스 ─────────────────────────
class Human:
    """
    연습문제 1 (OOP) — Human 클래스.
    birth_date, sex, nation 인스턴스 변수
    give_name(name): name 저장 후 출력
    can_sing(able: bool): True면 'Sing a song' 출력
    """

    def __init__(self, birth_date: str, sex: str, nation: str) -> None:
        self.birth_date = birth_date
        self.sex = sex
        self.nation = nation
        self.name: str | None = None

    def give_name(self, name: str) -> str:
        if not name.strip():
            raise ValueError("이름은 빈 문자열이 될 수 없습니다.")
        self.name = name
        return f"이름이 설정되었습니다: {self.name}"

    def can_sing(self, able: bool) -> str:
        if able:
            return "Sing a song"
        return "노래를 부를 수 없습니다."

    def __repr__(self) -> str:
        return (
            f"Human(name={self.name!r}, birth_date={self.birth_date!r}, "
            f"sex={self.sex!r}, nation={self.nation!r})"
        )


class Child(Human):
    """
    연습문제 2 (OOP) — Human을 상속하는 Child 클래스.
    eye: 눈동자 색깔 (인스턴스 선언 시 추가)
    can_sing(): 무조건 "Can't Sing"
    can_dance(): "Dance Time!"
    """

    def __init__(self, birth_date: str, sex: str, nation: str, eye: str) -> None:
        super().__init__(birth_date, sex, nation)
        self.eye = eye

    def can_sing(self, able: bool = False) -> str:  # type: ignore[override]
        return "Can't Sing"

    def can_dance(self) -> str:
        return "Dance Time!"

    def __repr__(self) -> str:
        return (
            f"Child(name={self.name!r}, birth_date={self.birth_date!r}, "
            f"sex={self.sex!r}, nation={self.nation!r}, eye={self.eye!r})"
        )


# ── 기존 함수 (app.py 호환) ────────────────────────────────────────
def fibonacci(n: int) -> list[int]:
    """피보나치 수열 n번째까지 반환."""
    if n <= 0:
        return []
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


def is_palindrome(text: str) -> bool:
    """회문 여부 확인."""
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]
