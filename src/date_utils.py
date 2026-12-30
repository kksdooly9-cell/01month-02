"""날짜 유틸리티 (김미조 담당 영역)."""
from datetime import date

def parse_date(text: str) -> date:
    """YYYY-MM-DD 형식의 유효한 날짜를 반환한다."""
    try:
        if not isinstance(text, str) or len(text) != 10 or text[4] != "-" or text[7] != "-":
            raise ValueError
        parsed = date.fromisoformat(text)
        if parsed.isoformat() != text:
            raise ValueError
        return parsed
    except ValueError as exc:
        raise ValueError("실제 달력에 존재하는 YYYY-MM-DD 날짜를 입력해야 한다.") from exc

def days_between(start: str, end: str) -> int:
    """두 날짜 간 일수(end - start)를 반환한다."""
    return (parse_date(end) - parse_date(start)).days
