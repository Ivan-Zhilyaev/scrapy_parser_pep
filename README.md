# scrapy_parser_pep

Асинхронный парсер документов PEP на базе фреймворка Scrapy.

Проект собирает информацию о всех документах PEP с сайта
[peps.python.org](https://peps.python.org/) и сохраняет её в два CSV-файла:

- список всех PEP — номер, название, статус;
- сводка по статусам — сколько документов в каждом статусе и общее
  количество.

## Стек технологий

- Python 3.12
- Scrapy 2.19
- SQLAlchemy 2.x (не используется, только через Scrapy)
- pytest
- flake8, isort

## Как развернуть проект локально

1. Клонировать репозиторий

```bash
git clone https://github.com/Ivan-Zhilyaev/scrapy_parser_pep.git
cd scrapy_parser_pep
```

2. Создать виртуальное окружение

```bash
python3 -m venv venv
source venv/bin/activate
```

Для Windows:

```bash
venv\Scripts\activate
```

3. Установить зависимости

```bash
pip install -r requirements.txt
```

Если `pip` ругается на сборку `cffi` из исходников, установи его
отдельно — свежую версию:

```bash
pip install --upgrade pip setuptools wheel
pip install cffi
pip install -r requirements.txt
```

4. Запустить парсер

```bash
scrapy crawl pep
```

После запуска в директории `results/` появятся два файла:

- `pep_<дата>_<время>.csv` — список всех PEP;
- `status_summary_<дата>_<время>.csv` — сводка по статусам.

## Структура проекта

```text
scrapy_parser_pep
 ├── pep_parse/
 │   ├── spiders/
 │   │   ├── __init__.py
 │   │   └── pep.py
 │   ├── __init__.py
 │   ├── items.py
 │   ├── middlewares.py
 │   ├── pipelines.py
 │   └── settings.py
 ├── results/
 │   ├── pep_<дата>.csv
 │   └── status_summary_<дата>.csv
 ├── tests/
 ├── .flake8
 ├── .gitignore
 ├── README.md
 ├── pytest.ini
 ├── requirements.txt
 └── scrapy.cfg
```

## Что делает парсер

### Паук `PepSpider`

- `parse()` — собирает ссылки на все документы PEP со стартовой страницы.
- `parse_pep()` — парсит страницу отдельного PEP и формирует `PepParseItem`
  с полями `number`, `name`, `status`.

### Модель `PepParseItem`

Описывает один документ PEP:

- `number` — номер PEP;
- `name` — название PEP;
- `status` — статус, указанный на странице PEP.

### Pipeline `PepParsePipeline`

- Считает количество документов в каждом статусе.
- По завершении парсинга формирует файл
  `status_summary_<дата>_<время>.csv` с двумя колонками:
  «Статус» и «Количество».
- В последней строке пишет `Total` и общее количество документов.

### Feeds

Список PEP сохраняется через настройку `FEEDS` в `settings.py`. Формат —
CSV, поля: `number`, `name`, `status`.

## Результаты

Пример `pep_<дата>.csv`:

```csv
number,name,status
8,Style Guide for Python Code,Active
20,The Zen of Python,Active
202,List Comprehensions,Final
...
```

Пример `status_summary_<дата>.csv`:

```csv
Статус,Количество
Active,37
Final,375
Rejected,131
...
Total,744
```

## Автор

Иван Жиляев

GitHub: [@Ivan-Zhilyaev](https://github.com/Ivan-Zhilyaev)

## Лицензия

MIT License