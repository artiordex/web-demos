"""자료형 실습 모듈."""


def list_operations(items: list) -> dict:
    return {
        "원본": items,
        "길이": len(items),
        "정렬": sorted(items),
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
