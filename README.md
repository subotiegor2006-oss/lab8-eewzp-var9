# Лабораторная работа № 8. Экосистемы Python

**Субботин Егор Сергеевич** · группа 221341 · вариант 9  
Методы и технологии программирования, часть 1

## Задания варианта 9

| Уровень | № | Реализация |
|---|---:|---|
| Средний | 9 | Класс RideFare с проверкой числа пассажиров в сеттере и вычисляемой стоимостью |
| Средний | 1 | Проект Poetry, описание пакета и группы зависимостей в pyproject.toml |
| Средний | 6 | Правила flake8 в файле .flake8 |
| Повышенный | 9 | Пакет ridefare-eewzp-v9 собирается в wheel и sdist. Публикация на TestPyPI не выполнялась |
| Повышенный | 2 | GitHub Actions запускает pytest при push, pull request и вручную |

## Установка и проверка

Команды выполняются из корня проекта. Для macOS и Linux с Python 3.12
можно установить Poetry в отдельное окружение, чтобы отделить его от проекта.

```bash
python3.12 -m venv "$HOME/.venvs/poetry-lab8"
"$HOME/.venvs/poetry-lab8/bin/python" -m pip install poetry==2.1.3
export PATH="$HOME/.venvs/poetry-lab8/bin:$PATH"
poetry --version
poetry env use python3.12
poetry install
poetry run flake8 ridefare_eewzp_v9 tests
poetry run python -m pytest -q
poetry build
```

При успешной проверке flake8 не выводит замечаний, pytest сообщает
о 11 пройденных тестах. После сборки в каталоге dist появляются
файлы с расширениями .whl и .tar.gz.

## Пример расчёта

За одного пассажира нужно заплатить 45 рублей 5 копеек.
Суммы хранятся в целых копейках, поэтому умножение не требует округления.

```bash
poetry run python - <<'PY'
from ridefare_eewzp_v9 import RideFare

fare = RideFare(4505)
print(fare.receipt)
fare.passengers = 3
print(fare.total_kopecks)
print(fare.receipt)
PY
```

Результат программы

```text
45,05 ₽
13515
135,15 ₽
```

Свойство `passengers` позволяет менять число пассажиров. Сеттер проверяет
значение до записи. Для нуля и отрицательных чисел возникает ValueError,
для строк, дробных чисел и логических значений — TypeError. При ошибке
предыдущее значение сохраняется. Свойства `total_kopecks` и `receipt`
доступны только для чтения. Они используют текущее число пассажиров,
поэтому после его изменения отдельно обновлять итог не нужно.

## Непрерывная интеграция

Файл [.github/workflows/ci.yml](.github/workflows/ci.yml) задаёт порядок
проверок на Ubuntu. После установки зависимостей выполняются flake8 и pytest.
Затем Poetry собирает оба дистрибутива. Для проверки содержимого wheel
сценарий устанавливает его в новое окружение и запускает Python с ключом
`-I`, чтобы исключить импорт из рабочей папки. В разделе Actions успешного
запуска доступен архив `ridefare-distributions`.
