---
title: "Monitoring and Logging"
category: "Monitoring and Logging"
tags:
  - devops
  - monitoring-and-logging
  - index
---

# Monitoring and Logging

Metrics, logs, and the toolchain - Prometheus, Grafana, and the ELK stack - plus the conceptual split between monitoring and logging.

**19 questions** · 🟢 Beginner: 6 · 🟡 Intermediate: 11 · 🔴 Advanced: 2

## Questions

**Asked in** is the number of interview pages that link a question to this answer. Not every interview page has links yet.

| #   | Question                                                                                                                                                                                                                             | Difficulty      | Asked in |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------- | -------- |
| 31  | [What is monitoring in DevOps?](./what-is-monitoring-in-devops.md)                                                                                                                                                                   | 🟢 Beginner     | -        |
| 32  | [What is ELK Stack?](./what-is-elk-stack.md)                                                                                                                                                                                         | 🟡 Intermediate | -        |
| 33  | [What is Prometheus?](./what-is-prometheus.md)                                                                                                                                                                                       | 🟢 Beginner     | -        |
| 34  | [What is Grafana?](./what-is-grafana.md)                                                                                                                                                                                             | 🟢 Beginner     | 2        |
| 35  | [Explain the difference between monitoring and logging](./explain-the-difference-between-monitoring-and-logging.md)                                                                                                                  | 🟢 Beginner     | -        |
| 253 | [How do you write effective PromQL queries and Alertmanager rules?](./how-do-you-write-effective-promql-queries-and-alertmanager-rules.md)                                                                                           | 🟡 Intermediate | 2        |
| 296 | [How do you design a logging pipeline that stays affordable at scale?](./how-do-you-design-a-logging-pipeline-that-stays-affordable-at-scale.md)                                                                                     | 🔴 Advanced     | 2        |
| 500 | [How does Prometheus collect metrics, and what components sit around it?](./how-does-prometheus-collect-metrics-and-what-components-sit-around-it.md)                                                                                | 🟡 Intermediate | 3        |
| 501 | [How do the ELK and EFK stacks fit together?](./how-do-the-elk-and-efk-stacks-fit-together.md)                                                                                                                                       | 🟡 Intermediate | 5        |
| 556 | [What are the Three Pillars of Observability and where do their operational boundaries blur?](./what-are-the-three-pillars-of-observability-and-where-do-their-operational-boundaries-blur.md)                                       | 🟢 Beginner     | 2        |
| 557 | [What is the difference between Prometheus Pushgateway and Pull-based scraping?](./what-is-the-difference-between-prometheus-pushgateway-and-pull-based-scraping.md)                                                                 | 🟡 Intermediate | -        |
| 558 | [What is OpenTelemetry (OTel) and how does the OpenTelemetry Collector architecture work?](./what-is-opentelemetry-otel-and-how-does-the-opentelemetry-collector-architecture-work.md)                                               | 🟡 Intermediate | -        |
| 559 | [What is high cardinality in metrics systems and why does it crash time-series databases?](./what-is-high-cardinality-in-metrics-systems-and-why-does-it-crash-time-series-databases.md)                                             | 🟡 Intermediate | 1        |
| 560 | [What is the difference between Prometheus Counters, Gauges, Histograms, and Summaries?](./what-is-the-difference-between-prometheus-counters-gauges-histograms-and-summaries.md)                                                    | 🟢 Beginner     | -        |
| 561 | [What are structured logging best practices and how do you design log retention policies for cost control?](./what-are-structured-logging-best-practices-and-how-do-you-design-log-retention-policies-for-cost-control.md)           | 🟡 Intermediate | -        |
| 562 | [How does distributed tracing propagate context across asynchronous message queues and HTTP boundaries?](./how-does-distributed-tracing-propagate-context-across-asynchronous-message-queues-and-http-boundaries.md)                 | 🟡 Intermediate | -        |
| 768 | [How do you scale Prometheus for high availability and long-term storage with Thanos, Mimir, or VictoriaMetrics?](./how-do-you-scale-prometheus-for-high-availability-and-long-term-storage-with-thanos-mimir-or-victoriametrics.md) | 🔴 Advanced     | -        |
| 769 | [How does Grafana Loki store logs, and how do you query them with LogQL?](./how-does-grafana-loki-store-logs-and-how-do-you-query-them-with-logql.md)                                                                                | 🟡 Intermediate | 1        |
| 770 | [What is the difference between head-based and tail-based trace sampling?](./what-is-the-difference-between-head-based-and-tail-based-trace-sampling.md)                                                                             | 🟡 Intermediate | -        |

## What interviewers probe here

- Pull versus push metric collection.
- What you alert on versus what you only dashboard.
- How logs get from a container to a searchable index.

---

[⬅ Back to all topics](../README.md) · [📝 Practise this topic](https://mchittineni.github.io/ultimate-devops-guide/practice/?topic=monitoring-and-logging)
