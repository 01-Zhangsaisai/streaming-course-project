# Streaming Data Processing Project (Kafka-based)

## Overview

This project is a completed and working example of a **scalable streaming data processing system**.
It was developed as part of a graduate-level course on stream processing technologies.

The system simulates IoT sensor data, processes it in real time using **Apache Kafka**, and exposes
aggregated metrics and alerts through a **Web UI**.

The project fully satisfies the course requirements:
- streaming data source
- scalable stream processing
- Docker-based deployment
- Web interface for visualization

---

## Architecture

The system consists of the following components:
IoT Producer → Kafka → Stream Processor → State Storage → Web UI
### Components

- **Producer**
  - Simulates IoT temperature and humidity sensors
  - Publishes events to a Kafka topic

- **Kafka**
  - Acts as a distributed message broker
  - Decouples data ingestion from processing

- **Processor**
  - Consumes events from Kafka
  - Computes sliding window averages
  - Detects temperature anomalies
  - Writes results to a shared state file

- **Web UI**
  - Provides HTTP API endpoints
  - Displays real-time metrics and alerts in a browser

---

## Technologies Used

- Python 3.10
- Apache Kafka
- FastAPI + Uvicorn
- Docker & Docker Compose

---

## Data Model

Each sensor event has the following structure:

```json
{
  "event_id": "uuid",
  "device_id": "device-01",
  "ts": "2025-12-24T18:51:53.984Z",
  "temperature": 24.5,
  "humidity": 57.6
}
```
## Processing Logic

Events are grouped by device_id

Sliding time window: 10 seconds

For each device:

average temperature is calculated

alerts are generated if temperature exceeds 80°C

## Web Interface

After startup, the Web UI is available at:

```bash
http://localhost:8000/ui
```

The interface displays:

current window size

per-device average temperatures

recent temperature alerts

## Running the Project (Docker)

The entire system can be started with a single command:

```bash
docker compose up --build
```
Once started:

Kafka broker runs inside Docker

Producer and processor connect to Kafka

Web UI becomes available on port 8000

## Notes

The project was designed to clearly demonstrate:

streaming architecture

separation of concerns

transition from simple pipelines to Kafka-based processing


reproducible deployment using Docker
