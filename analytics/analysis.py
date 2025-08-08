import pandas as pd
import matplotlib.pyplot as plt
import os

TRANSFORMED_FILE_PATH = "data/transformed/transactions_transformed.csv"

def run_analysis():
    if not os.path.exists(TRANSFORMED_FILE_PATH):
        raise FileNotFoundError(f"Файл {TRANSFORMED_FILE_PATH} не найден.")

    df = pd.read_csv(TRANSFORMED_FILE_PATH)

    df['transaction_time'] = pd.to_datetime(df['transaction_time'])

    df['date'] = df['transaction_time'].dt.date
    daily_counts = df.groupby('date').size()

    fraud_ratio = df['is_fraud'].mean()
    print(f"Доля мошеннических транзакций: {fraud_ratio:.2%}")

    stolen_amount = df[df['is_fraud'] == True]['amount'].sum()
    print(f"Сумма украденных денег: {stolen_amount:,.2f}")

    daily_counts.plot(title="Количество транзакций в день", figsize=(10, 4))
    plt.xlabel("Дата")
    plt.ylabel("Количество")
    plt.tight_layout()
    plt.savefig("analytics/output/daily_transactions.png")
    plt.close()

    fraud_daily = df[df['is_fraud'] == True].groupby('date').size()
    fraud_daily.plot(title="Мошеннические транзакции в день", figsize=(10, 4), color='red')
    plt.xlabel("Дата")
    plt.ylabel("Мошеннические транзакции")
    plt.tight_layout()
    plt.savefig("analytics/output/daily_fraud.png")
    plt.close()

    print("Анализ завершён. Графики сохранены в analytics/output/")

if __name__ == "__main__":
    run_analysis()
