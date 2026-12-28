---
layout: page
title: "Event-Driven IoT Architecture (Kafka + Kong)"
description: "Development of a cloud-native microservices infrastructure on Kubernetes for IoT ingestion and monitoring, with a particular focus on non-functional properties such as scalability, fault tolerance, and edge-to-core security."
img:
importance: 20
category: Academic
permalink: /projects/event-driven-iot-kafka-kong/
cv_id: event-driven-iot-kafka-kong
toc:
  sidebar: left
---

{% include cv_project_course.liquid %}

## Overview

A system that collects data from a network of IoT sensors, stores it and computes statistics on it. It runs on Kubernetes, and the focus of the project was on non-functional properties: security, fault tolerance and scalability.

## How it works

1. **Kong**, the API gateway, is the single entry point: it checks the API key of each sensor.
2. The **Producer** (Python, Flask) adds an ID and a timestamp to each event and publishes it to Kafka.
3. **Kafka** keeps the events in two topics, one for alerts and one for everything else.
4. The **Consumer** (Python) reads both topics and saves the events to **MongoDB**.
5. The **Metrics Service** (Python, Flask) exposes 5 REST endpoints: device boots, average temperature by zone, alerts by severity, activity over the last 7 days and firmware updates.

## Design choices

Alerts have their own topic, so that they can be kept longer than telemetry:

| Topic              | Partitions | Replicas | Compression | Retention |
| ------------------ | ---------- | -------- | ----------- | --------- |
| `sensor-telemetry` | 3          | 2        | LZ4         | 7 days    |
| `sensor-alerts`    | 2          | 2        | -           | 30 days   |

- **Storage:** a MongoDB Time Series Collection, where data expires after 30 days.
- **Security:** API keys at the gateway, TLS and SASL/SCRAM-SHA-512 between the services and Kafka, credentials in Kubernetes Secrets.
- **Fault tolerance:** events sent while the Consumer is offline stay in Kafka and are processed when it restarts.
- **Scalability:** the Producer, the Consumer and the Metrics Service each scale from 1 to 4 replicas, based on CPU usage.

## Implementation

{% include cv_project_highlights.liquid %}
