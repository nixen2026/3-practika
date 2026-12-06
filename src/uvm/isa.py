"""Коды операций и промежуточное представление команд УВМ."""

from dataclasses import dataclass
from enum import IntEnum


OPCODE_BITS = 4


class Opcode(IntEnum):
    """Значения поля A из спецификации варианта 20."""

    LOAD = 14
    READ = 6
    WRITE = 2
    DIVIDE = 5


OPERAND_BITS = {
    Opcode.LOAD: 24,
    Opcode.READ: 9,
    Opcode.WRITE: 15,
    Opcode.DIVIDE: 15,
}


@dataclass(frozen=True)
class Instruction:
    """Команда с кодом операции и беззнаковым полем B."""

    opcode: Opcode
    operand: int

    def __post_init__(self):
        """Проверить, что операнд помещается в поле B."""
        maximum = (1 << OPERAND_BITS[self.opcode]) - 1
        if not 0 <= self.operand <= maximum:
            raise ValueError(f"поле B должно быть в диапазоне 0..{maximum}")

    def fields(self):
        """Получить строку полей в формате тестов спецификации."""
        return f"A={self.opcode.value}, B={self.operand}"
