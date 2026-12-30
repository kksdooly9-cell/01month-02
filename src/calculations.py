"""숫자 유틸리티 (강관식 담당 영역)."""
from collections.abc import Iterable
from math import isfinite

def total(values: Iterable[float]) -> float:
    """유한한 숫자를 합산한다. 빈 목록은 0이다."""
    numbers = list(values)
    if not all(isinstance(n, (int, float)) and not isinstance(n, bool) and isfinite(n) for n in numbers):
        raise ValueError("유한한 숫자만 입력할 수 있다.")
    result = sum(numbers)
    if not isfinite(result):
        raise ValueError("합계가 표현 가능한 범위를 벗어났다.")
    return result
