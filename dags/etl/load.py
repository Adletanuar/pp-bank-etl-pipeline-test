import os
import pandas as pd
from sqlalchemy import create_engine
from airflow.models import Variable

TRANSFORMED_FILE_PATH = "/tmp/transactions_transformed.csv"


def get_engine():
    db_url = Variable.get("DATABASE_URL")
    return create_engine(db_url)


def load():
    if not os.path.exists(TRANSFORMED_FILE_PATH):
        raise FileNotFoundError(f"Файл {TRANSFORMED_FILE_PATH} не найден. Выполни transform.py сначала.")

    df = pd.read_csv(TRANSFORMED_FILE_PATH)

    engine = get_engine()

    df.to_sql("transactions", engine, if_exists="replace", index=False)

    print(f"Загружено {len(df)} строк в таблицу 'transactions'")


if __name__ == "__main__":
    load()