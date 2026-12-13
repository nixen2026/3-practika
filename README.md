# Практическая № 3 · Вариант 20

Все команды вводи в PowerShell по порядку.

## Подготовка

| Команда | Что делает |
| --- | --- |
| `git clone https://github.com/nixen2026/3-practika.git` | Скачивает проект с историей всех этапов. |
| `cd 3-practika` | Открывает папку проекта. |
| `python --version` | Показывает версию Python. |
| `New-Item -ItemType Directory -Force out` | Создаёт папку для результатов. |

## Этап 1 · Поля команд

| Команда | Что делает |
| --- | --- |
| `git switch --detach f3e89e7` | Открывает первый этап. |
| `.\run.bat assemble examples/specification.asm out/specification.bin --test` | Разбирает четыре команды и печатает поля `A` и `B`. |

### Язык ассемблера

Одна команда записывается на строке. Числа десятичные, пробелы вокруг
операторов допускаются, а `;` начинает комментарий.
`acc` — аккумулятор, `mem[адрес]` — ячейка памяти.

Ассемблер преобразует строки в список объектов `Instruction`.
Поле `A` хранит код операции, поле `B` — её операнд
(константу, смещение или адрес). Для `examples/specification.asm`
режим `--test` на первом этапе показывает следующие пары.

| Команда ассемблера | Действие | Ожидаемый вывод |
| --- | --- | --- |
| `acc = 430` | Загружает число 430 в аккумулятор. | `A=14, B=430` |
| `acc = mem[acc + 314]` | Читает ячейку по адресу `acc + 314` и сохраняет значение в аккумулятор. | `A=6, B=314` |
| `mem[1003] = acc` | Записывает значение аккумулятора в ячейку 1003. | `A=2, B=1003` |
| `acc = acc / mem[311]` | Делит аккумулятор на значение ячейки 311 и сохраняет целое частное в аккумулятор. | `A=5, B=311` |

Параметры `assemble SOURCE OUTPUT --test` задают входной файл,
путь для двоичного результата и режим проверки. Запись двоичного файла
появляется на втором этапе.

## Этап 2 · Машинный код

| Команда | Что делает |
| --- | --- |
| `git switch --detach d62b044` | Открывает второй этап. |
| `.\run.bat assemble examples/specification.asm out/specification.bin --test` | Записывает двоичный файл и выводит четыре строки байтов. Размер — 16 байт. |

## Этап 3 · Копирование массива

| Команда | Что делает |
| --- | --- |
| `git switch --detach aa01be0` | Открывает третий этап. |
| `.\run.bat assemble examples/copy.asm out/copy.bin` | Собирает программу копирования массива. |
| `.\run.bat interpret out/copy.bin out/copy.csv --range 200 204` | Запускает программу и сохраняет ячейки 200–204 в CSV. |
| `Get-Content out/copy.csv` | Показывает копию массива — `4, 7, 12, 9, 25`. |

## Этап 4 · Деление

| Команда | Что делает |
| --- | --- |
| `git switch --detach fb160d6` | Открывает четвёртый этап. |
| `.\run.bat assemble examples/division.asm out/division.bin` | Собирает пример целочисленного деления `17 / 5`. |
| `.\run.bat interpret out/division.bin out/division.csv --range 320 320` | Выполняет деление и выгружает ячейку 320. |
| `Get-Content out/division.csv` | Показывает строку `320,3`. |

## Этап 5 · Деление векторов

| Команда | Что делает |
| --- | --- |
| `git switch --detach a2bcfa4` | Открывает пятый этап. |
| `.\run.bat assemble examples/vectors_exact.asm out/vectors_exact.bin` | Собирает пример деления без остатка. |
| `.\run.bat interpret out/vectors_exact.bin out/vectors_exact.csv --range 120 124` | Выполняет деление и сохраняет ячейки 120–124. |
| `Get-Content out/vectors_exact.csv` | Показывает результат — `10, 8, 9, 7, 7`. |
| `.\run.bat assemble examples/vectors_remainder.asm out/vectors_remainder.bin` | Собирает пример деления с остатком. |
| `.\run.bat interpret out/vectors_remainder.bin out/vectors_remainder.csv --range 120 124` | Выполняет деление и сохраняет ячейки 120–124. |
| `Get-Content out/vectors_remainder.csv` | Показывает результат — `3, 3, 0, 9, 0`. |
| `.\run.bat assemble examples/vectors_limits.asm out/vectors_limits.bin` | Собирает пример с нулём и максимальной константой. |
| `.\run.bat interpret out/vectors_limits.bin out/vectors_limits.csv --range 120 124` | Выполняет деление и сохраняет ячейки 120–124. |
| `Get-Content out/vectors_limits.csv` | Показывает результат — `0, 65793, 157, 59, 43`. |
| `python -m unittest discover -s tests -v` | Запускает все 17 тестов итоговой версии. |
