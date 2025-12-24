import json
import random
import time
import uuid
import os
from datetime import datetime, timezone
from kafka import KafkaProducer
from pydantic import BaseModel, Field

KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "kafka:9092")
TOPIC = os.getenv("TOPIC", "sensor-events")


class SensorEvent(BaseModel):
    event_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    device_id: str
    ts: str
    temperature: float
    humidity: float


def iso_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def generate_event(device_id: str) -> SensorEvent:
    temperature = round(random.uniform(18.0, 32.0), 2)
    humidity = round(random.uniform(30.0, 70.0), 2)

    # 注入异常
    if random.random() < 0.03:
        temperature = round(random.uniform(80.0, 110.0), 2)

    return SensorEvent(
        device_id=device_id,
        ts=iso_now(),
        temperature=temperature,
        humidity=humidity,
    )


def main():
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP,
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )

    device_ids = [f"device-{i:02d}" for i in range(1, 6)]
    print("Kafka producer started")

    while True:
        for device_id in device_ids:
            ev = generate_event(device_id)
            producer.send(TOPIC, ev.model_dump())
        producer.flush()
        time.sleep(1)


if __name__ == "__main__":
    main()
