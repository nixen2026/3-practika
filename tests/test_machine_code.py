"""Побайтовая сверка с примерами из методички."""

from pathlib import Path
import unittest

from src.uvm.assembly import assemble_source
from src.uvm.machine_code import encode_program, format_bytes


EXAMPLE = Path(__file__).resolve().parents[1] / "examples/specification.asm"


class MachineCodeTest(unittest.TestCase):
    """Все четыре слова сравниваются с байтами спецификации."""

    def test_specification_bytes(self):
        program = assemble_source(EXAMPLE.read_text(encoding="utf-8"))
        code = encode_program(program)
        expected = bytes.fromhex("EE1A0000 A6130000 B23E0000 75130000")
        self.assertEqual(code, expected)
        self.assertEqual(list(format_bytes(code)), [
            "0xEE, 0x1A, 0x00, 0x00",
            "0xA6, 0x13, 0x00, 0x00",
            "0xB2, 0x3E, 0x00, 0x00",
            "0x75, 0x13, 0x00, 0x00",
        ])
