"""Командная строка УВМ."""

import argparse
from pathlib import Path
import sys

from .assembly import assemble_source
from .files import replace_file, write_dump
from .machine import Machine, check_range
from .machine_code import encode_program, format_bytes


def configure_assembler(commands):
    """Задать параметры ассемблера."""
    parser = commands.add_parser("assemble", help="ассемблировать программу")
    parser.add_argument("source", type=Path, help="исходный файл .asm")
    parser.add_argument("output", type=Path, help="двоичный выходной файл")
    parser.add_argument(
        "--test", action="store_true", help="показать байты команд",
    )
    parser.set_defaults(handler=run_assembler)


def run_assembler(options):
    """Записать двоичную программу и при необходимости показать байты."""
    source = options.source.read_text(encoding="utf-8-sig")
    code = encode_program(assemble_source(source))
    replace_file(options.output, code)
    print(f"Размер двоичного файла: {len(code)} байт")
    if options.test:
        for line in format_bytes(code):
            print(line)


def configure_interpreter(commands):
    """Задать пути и диапазон дампа для интерпретатора."""
    parser = commands.add_parser("interpret", help="выполнить программу")
    parser.add_argument("binary", type=Path, help="двоичная программа")
    parser.add_argument("dump", type=Path, help="выходной CSV")
    parser.add_argument(
        "--range", dest="addresses", type=int, nargs=2, required=True,
        metavar=("START", "END"), help="диапазон адресов включительно",
    )
    parser.set_defaults(handler=run_interpreter)


def run_interpreter(options):
    """Загрузить УВМ, выполнить программу и записать дамп."""
    start, end = options.addresses
    check_range(start, end)
    machine = Machine(options.binary.read_bytes())
    machine.run()
    write_dump(options.dump, machine, start, end)
    print(f"Дамп памяти сохранён: {options.dump}")


def main(argv=None):
    """Разобрать параметры, вызвать выбранную команду и вернуть статус."""
    parser = argparse.ArgumentParser(description="Учебная ВМ, вариант 20")
    commands = parser.add_subparsers(dest="command", required=True)
    configure_assembler(commands)
    configure_interpreter(commands)
    options = parser.parse_args(argv)
    try:
        options.handler(options)
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    return 0
