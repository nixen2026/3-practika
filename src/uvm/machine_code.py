"""Преобразование промежуточного представления в машинное."""

from struct import Struct

from .isa import OPCODE_BITS


WORD = Struct("<I")


def encode(instruction):
    """Упаковать команду в 32-битное слово little-endian."""
    value = (instruction.operand << OPCODE_BITS) | instruction.opcode
    return WORD.pack(value)


def encode_program(program):
    """Склеить двоичные представления команд без заголовка."""
    return b"".join(map(encode, program))


def format_bytes(code):
    """Выдать строки вида 0xEE, 0x1A, 0x00, 0x00."""
    for offset in range(0, len(code), WORD.size):
        yield ", ".join(f"0x{byte:02X}" for byte in
                        code[offset:offset + WORD.size])
