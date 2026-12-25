"""python -m bench prepare | run <вариант> | recheck | score | sample | report | check"""
import argparse
import sys

from . import check, prepare, recheck, report, run, score
from .common import ROOT, VARIANTS, VERSIONS, BenchError


def main():
    parser = argparse.ArgumentParser(prog="bench", description="Бенчмарк чтения корпуса")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("prepare", help="скачать версии, собрать корпус и хранилище OpenViking")
    runner = commands.add_parser("run", help="получить ответы одного варианта")
    runner.add_argument("variant", choices=VARIANTS)
    runner.add_argument("--run", default="first", help="имя прогона в runs/")
    runner.add_argument("--scenario", action="append", help="только этот сценарий, можно несколько раз")
    runner.add_argument("--repeats", type=int, default=VERSIONS["run"]["repeats"])
    again = commands.add_parser("recheck", help="пересмотреть отклонённые ответы по текущему правилу")
    again.add_argument("--run", default="first", help="имя прогона в runs/")
    judge = commands.add_parser("score", help="оценить сохранённые ответы")
    judge.add_argument("--run", default="first", help="имя прогона в runs/")
    judge.add_argument("--pass", dest="number", type=int, default=1, help="номер независимого прохода оценки")
    judge.add_argument("--limit", type=int, help="только первые N ответов")
    for name, text in (("sample", "выборка для ручной проверки, затем сравнение с ней"), ("report", "обновить таблицы отчёта")):
        commands.add_parser(name, help=text).add_argument("--run", default="first", help="имя прогона в runs/")
    commands.add_parser("check", help="найти в runs/ ключи и локальные пути")
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            return prepare.main()
        if args.command == "run":
            return run.main(args.variant, args.run, args.scenario, args.repeats)
        if args.command == "recheck":
            return recheck.main(ROOT / "runs" / args.run)
        if args.command == "score":
            return score.main(ROOT / "runs" / args.run, args.number, args.limit)
        if args.command in ("sample", "report"):
            return getattr(report, args.command)(ROOT / "runs" / args.run)
        return check.main()
    except BenchError as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1


sys.exit(main())
