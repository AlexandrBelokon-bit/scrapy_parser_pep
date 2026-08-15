Scrapy Parser PEP

Асинхронный парсер документов PEP, созданный на базе фреймворка Scrapy.

Парсер собирает с сайта Python Enhancement Proposals информацию обо всех документах PEP и сохраняет результаты в CSV-файлы.

Возможности

получение ссылок на документы из числового индекса PEP;

асинхронный обход страниц документов;

сбор номера, названия и статуса каждого PEP;

сохранение полного списка документов в CSV через механизм Scrapy Feeds;

подсчёт количества документов в каждом статусе через Item Pipeline;

подсчёт общего количества обработанных документов.

Технологии

Python 3.9;

Scrapy 2.5.1;

CSS- и XPath-селекторы;

CSV;

Pytest;

Flake8.

Установка

Клонируйте репозиторий и перейдите в его корневую директорию:

git clone https://github.com/AlexandrBelokon-bit/scrapy_parser_pep
cd scrapy_parser_pep

Создайте виртуальное окружение:

python -m venv venv

Активируйте виртуальное окружение.

Для Windows Git Bash:

source venv/Scripts/activate

Для Linux и macOS:

source venv/bin/activate

Установите зависимости:

python -m pip install -r requirements.txt

Запуск парсера

Из корневой директории проекта выполните:

scrapy crawl pep

Результаты будут сохранены в директории results/.

Парсер формирует два файла:

pep_ДатаВремя.csv — номер, название и статус каждого документа PEP;

status_summary_ДатаВремя.csv — количество документов в каждом статусе и итоговая строка Total.

Запуск тестов

python -m pytest

Проверка стиля кода

flake8 pep_parse

Структура проекта

scrapy_parser_pep/
├── pep_parse/
│   ├── spiders/
│   │   └── pep.py
│   ├── items.py
│   ├── pipelines.py
│   └── settings.py
├── results/
├── tests/
├── requirements.txt
├── scrapy.cfg
└── README.md

Автор

Alex