# Docker Deployment

This directory contains the Docker configuration required to run the streaming system
as a set of containerized services.

Docker Compose is used to orchestrate all components.

---

## Services

The Docker Compose configuration defines the following services:

### kafka
- Apache Kafka broker (KRaft mode)
- Acts as the central streaming platform

### producer
- Kafka producer service
- Generates simulated IoT sensor events
- Publishes data to Kafka topic `sensor-events`

### processor
- Kafka consumer service
- Performs streaming aggregation and anomaly detection
- Writes processing results to a shared state file

### web
- FastAPI-based Web UI
- Exposes REST API and HTML dashboard
- Reads shared state produced by the processor

---

## Shared Volume

A Docker volume is used to share state between services:

- `state.json` is written by the processor
- `state.json` is read by the web service

This approach keeps services decoupled while enabling data exchange.

---

## Startup Order

Service startup order is controlled using `depends_on`:

Kafka → Producer → Processor → Web

---

## How to Run

From this directory, execute:

```bash
docker compose up --build
```

After startup:

Kafka listens on port 9092

Web UI is available on port 8000

## Purpose

This Docker setup demonstrates:

containerized stream processing

Kafka-based data pipelines

reproducible and scalable deployment