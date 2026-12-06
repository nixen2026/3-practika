"""Единая память команд и данных и цикл выполнения УВМ."""

from .isa import OPERAND_BITS, Opcode
from .machine_code import WORD, decode


MEMORY_SIZE = 1 << OPERAND_BITS[Opcode.WRITE]


def check_address(address):
    """Проверить существование ячейки памяти."""
    if not 0 <= address < MEMORY_SIZE:
        raise ValueError(f"адрес {address} вне памяти 0..{MEMORY_SIZE - 1}")


def check_range(start, end):
    """Проверить границы включительного диапазона дампа."""
    check_address(start)
    check_address(end)
    if start > end:
        raise ValueError("начальный адрес больше конечного")


class Machine:
    """Исполнить загруженную программу на общей памяти."""

    def __init__(self, code):
        """Загрузить слова программы с адреса 0, обнулить остальную память."""
        if len(code) % WORD.size:
            raise ValueError("размер программы должен быть кратен 4 байтам")
        self.program_size = len(code) // WORD.size
        if self.program_size > MEMORY_SIZE:
            raise ValueError("программа не помещается в память")
        self.memory = [0] * MEMORY_SIZE
        self.memory[:self.program_size] = [
            word for (word,) in WORD.iter_unpack(code)
        ]
        self.acc = 0
        self.pc = 0

    def read(self, address):
        """Вернуть содержимое ячейки с проверкой адреса."""
        check_address(address)
        return self.memory[address]

    def write(self, address, value):
        """Сохранить слово в общей памяти."""
        check_address(address)
        self.memory[address] = value

    def execute(self, instruction):
        """Выполнить одну команду с указанным операндом."""
        operand = instruction.operand
        if instruction.opcode == Opcode.LOAD:
            self.acc = operand
        elif instruction.opcode == Opcode.READ:
            self.acc = self.read(self.acc + operand)
        elif instruction.opcode == Opcode.WRITE:
            self.write(operand, self.acc)
        elif instruction.opcode == Opcode.DIVIDE:
            divisor = self.read(operand)
            if divisor == 0:
                raise ValueError("деление на ноль")
            self.acc //= divisor

    def run(self):
        """Декодировать и выполнить слова вплоть до конца программы."""
        while self.pc < self.program_size:
            try:
                self.execute(decode(self.read(self.pc)))
            except ValueError as error:
                raise ValueError(f"адрес команды {self.pc}: {error}") from None
            self.pc += 1
