"""Проверки исходного синтаксиса и полей команд."""

from pathlib import Path
import unittest

from src.uvm.assembly import assemble_source, parse_instruction
from src.uvm.isa import OPERAND_BITS, Opcode


EXAMPLE = Path(__file__).resolve().parents[1] / "examples/specification.asm"


class AssemblyTest(unittest.TestCase):
    """Сопоставление программы с полями из спецификации."""

    def test_specification_fields(self):
        program = assemble_source(EXAMPLE.read_text(encoding="utf-8"))
        self.assertEqual(
            [item.fields() for item in program],
            ["A=14, B=430", "A=6, B=314", "A=2, B=1003", "A=5, B=311"],
        )

    def test_comments_and_whitespace(self):
        program = assemble_source("; комментарий\n\n  acc=0 ; ноль\n")
        self.assertEqual([item.fields() for item in program], ["A=14, B=0"])

    def test_error_reports_line(self):
        with self.assertRaisesRegex(ValueError, "строка 2"):
            assemble_source("acc = 1\nacc = acc + 2")

    def test_operand_boundaries(self):
        forms = {
            Opcode.LOAD: "acc = {}",
            Opcode.READ: "acc = mem[acc + {}]",
            Opcode.WRITE: "mem[{}] = acc",
            Opcode.DIVIDE: "acc = acc / mem[{}]",
        }
        for opcode, form in forms.items():
            maximum = (1 << OPERAND_BITS[opcode]) - 1
            with self.subTest(opcode=opcode):
                self.assertEqual(parse_instruction(form.format(0)).operand, 0)
                full = parse_instruction(form.format(maximum))
                self.assertEqual((full.opcode, full.operand), (opcode, maximum))
                with self.assertRaisesRegex(ValueError, "диапазоне"):
                    parse_instruction(form.format(maximum + 1))
