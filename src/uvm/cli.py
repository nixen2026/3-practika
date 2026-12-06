"""Командная строка УВМ."""

import argparse
from pathlib import Path
import sys

from .assembly import assemble_source
from .files import replace_file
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


def main(argv=None):
    """Разобрать параметры, вызвать выбранную команду и вернуть статус."""
    parser = argparse.ArgumentParser(description="Учебная ВМ, вариант 20")
    commands = parser.add_subparsers(dest="command", required=True)
    configure_assembler(commands)
    options = parser.parse_args(argv)
    try:
        options.handler(options)
    except (OSError, ValueError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    return 0
