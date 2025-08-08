import pandas as pd
import numpy as np
from pathlib import Path
from faker import Faker

RAW_FILE_PATH = Path("/opt/airflow/data/raw/creditcard.csv")
TRANSFORMED_FILE_PATH = Path("/tmp/transactions_transformed.csv")


def transform():
    if not RAW_FILE_PATH.exists():
        raise FileNotFoundError(f"Файл не найден: {RAW_FILE_PATH}")

    df = pd.read_csv(RAW_FILE_PATH)

    required_columns = {'Amount', 'Class'}
    if not required_columns.issubset(df.columns):
        missing = required_columns - set(df.columns)
        raise ValueError(f"Отсутствуют столбцы: {missing}")

    df.rename(columns={'Amount': 'amount', 'Class': 'is_fraud'}, inplace=True)

    df['amount_log'] = df['amount'].apply(lambda x: np.log1p(x))

    fake = Faker()
    Faker.seed(0)

    start_date = "-30d"
    df['transaction_time'] = [fake.date_time_between(start_date=start_date, end_date="now") for _ in range(len(df))]

    df.to_csv(TRANSFORMED_FILE_PATH, index=False)
    print(f"Файл успешно сохранен: {TRANSFORMED_FILE_PATH}")

    summary = df.groupby('is_fraud').agg(
        count=('amount', 'count'),
        avg_amount=('amount', 'mean')
    )
    print("Transformation completed:\n", summary)


if __name__ == "__main__":
    transform()