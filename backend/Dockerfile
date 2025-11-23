FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

ENV DATABASE_URL=postgresql://taskhub:taskhub@db:5432/taskhub

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
