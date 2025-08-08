FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt /requirements.txt

RUN python -m pip install --upgrade pip && \
    pip install --no-cache-dir -r /requirements.txt

COPY . .

CMD ["python3"]

USER airflow