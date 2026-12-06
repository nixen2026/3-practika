"""Сквозные проверки файлов ассемблера, УВМ и формата CSV."""

import csv
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[1]
VECTORS = {
    "vectors_exact": [10, 8, 9, 7, 7],
    "vectors_remainder": [3, 3, 0, 9, 0],
    "vectors_limits": [0, 65793, 157, 59, 43],
}


def invoke(*args):
    """Запустить ту же точку входа, что и скрипты запуска."""
    return subprocess.run(
        [sys.executable, "-X", "utf8", str(ROOT / "src/main.py"),
         *map(str, args)],
        encoding="utf-8", capture_output=True, check=False, timeout=15,
    )


class CliTest(unittest.TestCase):
    """Байты на диске, дампы примеров и сохранность файла при ошибке."""

    def test_specification_binary(self):
        with TemporaryDirectory() as folder:
            binary = Path(folder) / "программа.bin"
            source = ROOT / "examples/specification.asm"
            command = invoke("assemble", source, binary, "--test")
            self.assertEqual(command.returncode, 0, command.stderr)
            self.assertIn("16 байт", command.stdout)
            self.assertIn("0xEE, 0x1A, 0x00, 0x00", command.stdout)
            expected = bytes.fromhex("EE1A0000 A6130000 B23E0000 75130000")
            self.assertEqual(binary.read_bytes(), expected)

    def test_vector_dumps(self):
        with TemporaryDirectory() as folder:
            for name, expected in VECTORS.items():
                with self.subTest(program=name):
                    source = ROOT / "examples" / f"{name}.asm"
                    binary = Path(folder) / f"{name}.bin"
                    dump = binary.with_suffix(".csv")
                    assembled = invoke("assemble", source, binary)
                    self.assertEqual(assembled.returncode, 0, assembled.stderr)
                    run = invoke("interpret", binary, dump, "--range", 120, 124)
                    self.assertEqual(run.returncode, 0, run.stderr)
                    with dump.open(encoding="utf-8", newline="") as stream:
                        rows = list(csv.reader(stream))
                    self.assertEqual(rows[0], ["address", "value"])
                    self.assertEqual(
                        [tuple(map(int, row)) for row in rows[1:]],
                        list(enumerate(expected, start=120)),
                    )

    def test_execution_error_preserves_dump(self):
        with TemporaryDirectory() as folder:
            binary = Path(folder) / "invalid.bin"
            dump = binary.with_suffix(".csv")
            binary.write_bytes(b"\xFF\x00\x00\x00")
            dump.write_text("old", encoding="utf-8")
            result = invoke("interpret", binary, dump, "--range", 0, 1)
            self.assertEqual(result.returncode, 1)
            self.assertIn("адрес команды 0", result.stderr)
            self.assertEqual(dump.read_text(encoding="utf-8"), "old")
