"""Запись результатов ассемблирования и исполнения."""

from pathlib import Path
from tempfile import NamedTemporaryFile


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
