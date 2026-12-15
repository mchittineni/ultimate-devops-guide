---
title: "What is Observability?"
id: 153
category: "Advanced DevOps & Cloud"
difficulty: "Advanced"
tags:
  - devops
  - advanced-devops-cloud
  - interview-questions
---

# What is Observability?

**Short answer:** Observability is the property of a system that lets you understand its internal state from its external outputs - well enough to answer questions you did not anticipate when you instrumented it.

## Detail

**Monitoring vs observability.** Monitoring answers known questions with predefined dashboards and alerts: is the error rate high? Observability lets you interrogate the system freely: why are requests from this specific customer, on this API version, in this region, slow only when they include a particular parameter? Monitoring tells you _that_ something is wrong; observability lets you discover _why_, including for failure modes nobody predicted.

**The three pillars - and what actually matters**

- **Metrics** - cheap, aggregated numbers over time. Great for alerting and trends, poor for explaining specific requests.
- **Logs** - detailed discrete events. Great for specifics, expensive at volume.
- **Traces** - request paths across services with per-span timing. Great for locating latency and failures in distributed systems.

The pillars framing is useful but incomplete. What actually delivers observability is **high-cardinality, high-dimensionality structured events** that you can slice arbitrarily - by user, version, region, feature flag, and any other attribute - combined with the ability to correlate freely between signals.

**What makes a system observable**

- Wide structured events with rich attributes, not just counters.
- Consistent correlation IDs propagated through every service and included in logs and traces.
- Instrumentation via **OpenTelemetry**, so signals are portable across backends.
- Exemplars linking metrics to representative traces.
- Deploy and configuration-change annotations, so "what changed?" is answerable instantly.

**Why it matters more now:** in a monolith, a stack trace usually explained the failure. In a distributed system with dozens of services and dynamic scheduling, the interesting failures are emergent and cannot be predicted in advance - so pre-defined dashboards are structurally insufficient.

## Example

```json
{
  "timestamp": "2026-09-14T10:32:11.482Z",
  "service": "checkout",
  "version": "3.8.0",
  "region": "eu-west-1",
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "span_id": "00f067aa0ba902b7",
  "route": "POST /orders",
  "http.status_code": 502,
  "duration_ms": 1840,
  "customer.tier": "enterprise",
  "feature_flag.new_pricing": true,
  "db.pool_wait_ms": 1210,
  "error.type": "UpstreamTimeout"
}
```

One wide, structured event like this can be sliced by version, region, customer tier, or flag state after the fact - and its `trace_id` links it to the full distributed trace.

## Interview tips

- "Answering questions you did not anticipate" is the definition that shows real understanding.
- Cardinality as the enabler of observability - and the enemy of Prometheus - is a nuanced point worth making.
- OpenTelemetry plus correlation IDs is the concrete implementation answer.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What are the Three Pillars of Observability and where do their operational boundaries blur?]] (`#556`): [What are the Three Pillars of Observability and where do their operational boundaries blur?](../monitoring-and-logging/what-are-the-three-pillars-of-observability-and-where-do-their-operational-boundaries-blur.md)
- [[Explain the difference between monitoring and logging]] (`#35`): [Explain the difference between monitoring and logging](../monitoring-and-logging/explain-the-difference-between-monitoring-and-logging.md)
- [[What is Application Performance Monitoring?]] (`#134`): [What is Application Performance Monitoring?](../infrastructure-monitoring/what-is-application-performance-monitoring.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Advanced DevOps & Cloud](./README.md) · [All topics](../README.md)
