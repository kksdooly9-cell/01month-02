"""python -m src 명령줄 인터페이스."""
import argparse

from .calculations import total
from .text_utils import normalize_space
from .date_utils import days_between
from .settings import BANNER, GUIDE

def main(argv=None):
    parser = argparse.ArgumentParser(description=BANNER, epilog=GUIDE)
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("sum", help="숫자 합계")
    add.add_argument("numbers", nargs="+", type=float)
    normalize = commands.add_parser("normalize", help="문자열 공백 정리")
    normalize.add_argument("text")
    days = commands.add_parser("days", help="두 날짜 차이")
    days.add_argument("start")
    days.add_argument("end")
    args = parser.parse_args(argv)
    try:
        if args.command == "sum":
            print(total(args.numbers))
        elif args.command == "normalize":
            print(normalize_space(args.text))
        elif args.command == "days":
            print(days_between(args.start, args.end))
    except ValueError as exc:
        parser.error(str(exc))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
