"""문자열 유틸리티 (김기동 담당 영역)."""

def normalize_space(text: str) -> str:
    """공백, 탭, 줄바꿈을 한 칸 공백으로 통일한다."""
    if not isinstance(text, str):
        raise ValueError("문자열을 입력해야 한다.")
    return " ".join(text.split())
