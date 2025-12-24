import json
import os
from collections import defaultdict, deque
from datetime import datetime
from kafka import KafkaConsumer
from pathlib import Path

KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "kafka:9092")
TOPIC = os.getenv("TOPIC", "sensor-events")

WINDOW_SECONDS = 10
ALERT_TEMP = 80.0
STATE_FILE = Path("state.json")


class WindowState:
    def __init__(self):
        self.data = defaultdict(deque)
        self.averages = {}
        self.alerts = []

    def add_event(self, device_id, ts, temperature):
        self.data[device_id].append((ts, temperature))
        self._evict(ts)

    def _evict(self, now_ts):
        for dq in self.data.values():
            while dq and now_ts - dq[0][0] > WINDOW_SECONDS:
                dq.popleft()

    def compute(self):
        self.averages = {
            d: round(sum(t for _, t in dq) / len(dq), 2)
            for d, dq in self.data.items()
            if dq
        }

    def add_alert(self, device_id, temperature):
        self.alerts.append({
            "device_id": device_id,
            "temperature": temperature,
            "ts": datetime.utcnow().isoformat() + "Z",
        })
        self.alerts = self.alerts[-20:]


def main():
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP,
        value_deserializer=lambda m: json.loads(m.decode("utf-8")),
        auto_offset_reset="latest",
        enable_auto_commit=True,
    )

    state = WindowState()
    print("Kafka processor started")

    for msg in consumer:
        ev = msg.value
        ts = datetime.fromisoformat(ev["ts"]).timestamp()
        temp = ev["temperature"]

        state.add_event(ev["device_id"], ts, temp)
        state.compute()

        if temp >= ALERT_TEMP:
            state.add_alert(ev["device_id"], temp)

        payload = {
            "window_seconds": WINDOW_SECONDS,
            "averages": state.averages,
            "alerts": state.alerts,
            "updated_at": datetime.utcnow().isoformat() + "Z",
        }

        STATE_FILE.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
