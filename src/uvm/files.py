"""Запись результатов ассемблирования и исполнения."""

import csv
from io import StringIO
from pathlib import Path
from tempfile import NamedTemporaryFile

from .machine import check_range


def replace_file(path, content):
    """Заменить целевой файл после успешной записи всего содержимого."""
    temporary_path = None
    try:
        with NamedTemporaryFile(
            mode="wb", dir=path.parent, prefix=".uvm-", delete=False,
        ) as temporary:
            temporary_path = Path(temporary.name)
            temporary.write(content)
        temporary_path.replace(path)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def write_dump(path, machine, start, end):
    """Записать указанный включительный диапазон памяти в UTF-8 CSV."""
    check_range(start, end)
    stream = StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(("address", "value"))
    writer.writerows((address, machine.read(address))
                     for address in range(start, end + 1))
    replace_file(path, stream.getvalue().encode("utf-8"))
