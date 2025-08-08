import os
import pandas as pd
from sqlalchemy import create_engine
from airflow.models import Variable

RAW_DATA_PATH = "/opt/airflow/data/raw/creditcard.csv"


def get_engine():
    db_url = Variable.get("DATABASE_URL")
    return create_engine(db_url)


def ingest():

    if not os.path.exists(RAW_DATA_PATH):
        raise FileNotFoundError(f"Файл не найден: {RAW_DATA_PATH}")

    df = pd.read_csv(RAW_DATA_PATH)
    print("Колонки в файле:", list(df.columns))

    engine = get_engine()
    with engine.begin() as conn:
        df.to_sql(
            'staging_creditcard',
            conn,
            if_exists='replace',
            index=False
        )

    print(f"Успешно загружено {len(df)} строк в staging_creditcard")


if __name__ == '__main__':
    ingest()