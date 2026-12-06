"""Проверки цикла интерпретации, адресации и общей памяти."""

from pathlib import Path
import unittest

from src.uvm.assembly import assemble_source
from src.uvm.machine import MEMORY_SIZE, Machine, check_range
from src.uvm.machine_code import WORD, encode_program


EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def machine_for(source):
    """Собрать исходник и загрузить его в машину."""
    return Machine(encode_program(assemble_source(source)))


class MachineTest(unittest.TestCase):
    """Базовые инструкции и ошибки исполнения."""

    def test_copy_example(self):
        source = (EXAMPLES / "copy.asm").read_text(encoding="utf-8")
        machine = machine_for(source)
        machine.run()
        expected = [4, 7, 12, 9, 25]
        self.assertEqual(machine.memory[100:105], expected)
        self.assertEqual(machine.memory[200:205], expected)

    def test_code_is_readable_as_data(self):
        machine = machine_for("acc = 0\nacc = mem[acc + 0]\nmem[200] = acc")
        machine.run()
        self.assertEqual(machine.read(200), 14)

    def test_modified_instruction_is_fetched_from_memory(self):
        machine = machine_for("acc = 126\nmem[2] = acc\nacc = 1\nmem[9] = acc")
        machine.run()
        self.assertEqual(machine.read(9), 7)

    def test_address_overflow(self):
        machine = machine_for(
            f"acc = {MEMORY_SIZE - 1}\nacc = mem[acc + 1]"
        )
        with self.assertRaisesRegex(ValueError, "адрес команды 1"):
            machine.run()

    def test_invalid_binary(self):
        with self.assertRaisesRegex(ValueError, "кратен"):
            Machine(b"\x00")
        with self.assertRaisesRegex(ValueError, "не помещается"):
            Machine(WORD.pack(14) * (MEMORY_SIZE + 1))

    def test_invalid_instruction_word(self):
        for word, message in ((15, "код операции"), (1 << 28 | 14, "поле B")):
            with self.subTest(word=word):
                machine = Machine(WORD.pack(word))
                with self.assertRaisesRegex(ValueError, message):
                    machine.run()

    def test_dump_range(self):
        check_range(0, MEMORY_SIZE - 1)
        for start, end in ((-1, 2), (0, MEMORY_SIZE), (10, 8)):
            with self.subTest(start=start, end=end):
                with self.assertRaises(ValueError):
                    check_range(start, end)

    def test_division_example(self):
        source = (EXAMPLES / "division.asm").read_text(encoding="utf-8")
        machine = machine_for(source)
        machine.run()
        self.assertEqual(machine.read(311), 5)
        self.assertEqual(machine.read(320), 3)

    def test_division_by_zero(self):
        machine = machine_for("acc = 17\nacc = acc / mem[311]\nmem[320] = acc")
        message = "адрес команды 1: деление на ноль"
        with self.assertRaisesRegex(ValueError, message):
            machine.run()
        self.assertEqual(machine.read(320), 0)
        self.assertEqual(machine.acc, 17)
