
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/
COPY run.py .

ENV DATABASE_PATH=/data/cloudforge.db

RUN mkdir -p /data

EXPOSE 5000

CMD ["python", "run.py"]
