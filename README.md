# Тестовый pet project ETL Pipeline с Apache Airflow и PostgreSQL


Проект представляет собой реализацию ETL-пайплайна с использованием Apache Airflow и PostgreSQL в качестве хранилища данных. 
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
   git clone https://github.com/your-username/pp-bank-etl-pipeline-test.git
   cd pp-bank-etl-pipeline-test


docker-compose up --build

DAG - bank_etl_pipeline
