FROM python:3.10-slim

WORKDIR /app

COPY processor /app/processor

RUN pip install --no-cache-dir kafka-python

CMD ["python", "processor/kafka_processor.py"]
