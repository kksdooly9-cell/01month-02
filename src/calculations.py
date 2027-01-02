"""숫자 유틸리티 (강관식 담당 영역)."""
from collections.abc import Iterable
from math import isfinite
from statistics import mean as _arithmetic_mean

def total(values: Iterable[float]) -> float:
    """유한한 숫자를 합산한다. 빈 목록은 0이다."""
    numbers = list(values)
    if not all(isinstance(n, (int, float)) and not isinstance(n, bool) and isfinite(n) for n in numbers):
        raise ValueError("유한한 숫자만 입력할 수 있다.")
    result = sum(numbers)
    if not isfinite(result):
        raise ValueError("합계가 표현 가능한 범위를 벗어났다.")
    return result


def mean(values: Iterable[float]) -> float:
    """유한한 숫자 목록의 산술평균을 반환한다.

    예: mean([10, 20, 30]) -> 20.0
    빈 목록, 잘못된 자료형, 비유한 숫자는 ValueError로 처리한다.
    """
    try:
        numbers = list(values)
    except TypeError as exc:
        raise ValueError("숫자 목록을 입력해야 한다.") from exc
    if not numbers:
        raise ValueError("평균을 계산할 숫자가 하나 이상 필요하다.")
    try:
        if not all(
            isinstance(n, (int, float)) and not isinstance(n, bool) and isfinite(n)
            for n in numbers
        ):
            raise ValueError("유한한 숫자만 입력할 수 있다.")
        # 중간 합계의 오버플로를 방지하고 최종 결과는 float로 통일한다.
        result = float(_arithmetic_mean(numbers))
    except OverflowError as exc:
        raise ValueError("숫자가 표현 가능한 범위를 벗어났다.") from exc
    if not isfinite(result):
        raise ValueError("평균이 표현 가능한 범위를 벗어났다.")
    return result
