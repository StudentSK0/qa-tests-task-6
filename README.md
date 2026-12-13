# Task 6. Статический анализ и CI



В рамках задания исправлены замечания анализаторов, добавлены тесты и настроена автоматическая проверка проекта через GitHub Actions.

## Локальный запуск

Требуются Python 3.12, Java 17 или новее и свободный порт 7000.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt -c requirements-lock.txt
python scripts/run_checks.py
```

Java-сервер запускается и останавливается тестами автоматически. Результаты проверок сохраняются в `reports/after/`.

Для запуска только тестов после установки зависимостей:

```bash
pytest -q
```

## GitHub Actions

При каждом push и pull request последовательно выполняются:
```
1) Black
2) flake8
3) проверка когнитивной сложности
4) Pyrefly
5) Vulture
6) Bandit
7) pytest
```
Отчет доступен для скачивания как artifact `static-analysis-report`.

## Содержимое репозитория

- `src/` — код Python-клиента.
- `tests/` — тесты с моками и проверки взаимодействия с сервером.
- `server/` — Java-сервер и его зависимости.
- `reports/` — результаты запусков анализаторов и тестов.
- [REPORT.md](REPORT.md) — разбор найденных ошибок и обоснование исправлений.
