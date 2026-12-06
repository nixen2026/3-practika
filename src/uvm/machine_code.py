"""Преобразование промежуточного представления в машинное."""

from struct import Struct

from .isa import Instruction, OPCODE_BITS, Opcode


WORD = Struct("<I")
OPCODE_MASK = (1 << OPCODE_BITS) - 1


def encode(instruction):
    """Упаковать команду в 32-битное слово little-endian."""
    value = (instruction.operand << OPCODE_BITS) | instruction.opcode
    return WORD.pack(value)


def encode_program(program):
    """Склеить двоичные представления команд без заголовка."""
    return b"".join(map(encode, program))


def decode(word):
    """Извлечь из слова поля A и B и проверить их."""
    value = word & OPCODE_MASK
    try:
        opcode = Opcode(value)
    except ValueError:
        raise ValueError(f"неизвестный код операции A={value}") from None
    return Instruction(opcode, word >> OPCODE_BITS)


def format_bytes(code):
    """Выдать строки вида 0xEE, 0x1A, 0x00, 0x00."""
    for offset in range(0, len(code), WORD.size):
        yield ", ".join(f"0x{byte:02X}" for byte in
                        code[offset:offset + WORD.size])
