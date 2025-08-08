# Тестовый pet project ETL Pipeline with Apache Airflow and PostgreSQL


Проект представляет собой реализацию ETL-пайплайна с использованием Apache Airflow для оркестрации и PostgreSQL в качестве хранилища данных. Основная цель — автоматизация процесса извлечения, трансформации и загрузки данных о транзакциях, включая обработку возможных случаев мошенничества
. Синтетик данные взяты с kaggle и расширен при помощи faker.

## Стек технологий

- Python 3.x
- Apache Airflow
- PostgreSQL
- Docker
- Pandas
- Faker

## Структура проекта

project/
├── dags/ # DAG-файлы Airflow
│ └── etl_pipeline.py
├── data/ # Исходные CSV-файлы
├── scripts/ # Вспомогательные Python-скрипты
├── docker-compose.yml # Поднятие Airflow и PostgreSQL
├── requirements.txt
└── README.md

   ```bash
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name

docker-compose up --build

DAG - bank_etl_pipeline