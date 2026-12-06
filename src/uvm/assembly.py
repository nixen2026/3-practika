"""Разбор алгебраической записи команд."""

import re

from .isa import Instruction, Opcode


DECIMAL = r"([0-9]+)"
FORMS = (
    (Opcode.LOAD, re.compile(r"acc\s*=\s*" + DECIMAL)),
    (Opcode.READ, re.compile(
        r"acc\s*=\s*mem\[\s*acc\s*\+\s*" + DECIMAL + r"\s*\]"
    )),
    (Opcode.WRITE, re.compile(r"mem\[\s*" + DECIMAL + r"\s*\]\s*=\s*acc")),
    (Opcode.DIVIDE, re.compile(
        r"acc\s*=\s*acc\s*/\s*mem\[\s*" + DECIMAL + r"\s*\]"
    )),
)


def parse_instruction(text):
    """Получить поля A и B из одной команды."""
    for opcode, pattern in FORMS:
        match = pattern.fullmatch(text)
        if match:
            operand = match.group(1).lstrip("0") or "0"
            return Instruction(opcode, int(operand))
    raise ValueError(f"неизвестная форма команды: {text!r}")


def assemble_source(source):
    """Прочитать команды по строкам и добавить номер строки к ошибке."""
    program = []
    for number, line in enumerate(source.splitlines(), start=1):
        text = line.partition(";")[0].strip()
        if not text:
            continue
        try:
            program.append(parse_instruction(text))
        except ValueError as error:
            raise ValueError(f"строка {number}: {error}") from None
    return program
