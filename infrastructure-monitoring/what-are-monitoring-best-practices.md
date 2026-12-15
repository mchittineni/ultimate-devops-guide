---
title: "What are Monitoring Best Practices?"
id: 133
category: "Infrastructure Monitoring"
difficulty: "Intermediate"
tags:
  - devops
  - infrastructure-monitoring
  - interview-questions
---

# What are Monitoring Best Practices?

**Short answer:** Monitor what users experience, alert only on actionable symptoms, define signals with USE and RED, keep dashboards purposeful, manage cardinality and cost, and treat monitoring configuration as code.

## Detail

**What to measure**

- Start from user-visible outcomes and SLOs, then add the supporting resource signals.
- Use **RED** (Rate, Errors, Duration) for services and **USE** (Utilisation, Saturation, Errors) for resources.
- Include business metrics - a drop in orders per minute is often the fastest, clearest outage signal you have.

**Alerting**

- Every alert must be **urgent, actionable, and real**. If none of those hold, it is a dashboard or a ticket.
- Alert on symptoms (users failing) rather than causes (one node unhealthy). Cause-based alerts multiply and page for things that self-heal.
- Use SLO burn-rate alerts with multiple windows instead of static thresholds.
- Every alert carries a runbook link, an owner, and a clear severity.
- Review page volume weekly and delete or fix noisy alerts. Alert fatigue is the primary failure mode of monitoring.

**Dashboards**

- One purpose per dashboard: a service overview answering "is it healthy?" in five seconds, with drill-downs beneath.
- Consistent layout across services so responders do not relearn each one.
- Annotate deploys and incidents - "what changed?" is the first question in every investigation.

**Operational hygiene**

- Monitoring configuration (dashboards, alert rules, recording rules) lives in Git and is deployed by pipeline.
- Control metric cardinality; unbounded labels are the most common cause of a monitoring system falling over.
- Set retention deliberately, and downsample old data for long-term trends.
- Monitor the monitoring - a dead-man's-switch alert that fires when the pipeline goes quiet.

## Example

```yaml
# One alert that follows the rules: symptom-based, owned, severity-labelled, with a runbook
groups:
  - name: checkout-slo
    rules:
      - alert: CheckoutErrorBudgetBurn
        expr: |
          job:slo_errors_per_request:ratio_rate1h{job="checkout"} > 14.4 * 0.001
          and job:slo_errors_per_request:ratio_rate5m{job="checkout"} > 14.4 * 0.001
        for: 2m
        labels: { severity: page, team: payments }
        annotations:
          summary: "Checkout burning its 30-day error budget at >14x"
          runbook_url: "https://runbooks.example.com/checkout/error-budget-burn"
      # Monitor the monitoring: always firing; the receiver alerts if it STOPS arriving
      - alert: Watchdog
        expr: vector(1)
        labels: { severity: none }
```

## Interview tips

- "Urgent, actionable, real" is a crisp three-part test worth memorising.
- The dead-man's switch (alerting on silence) is a detail few candidates mention.
- Cardinality control is the operational answer that shows you have run Prometheus at scale.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is monitoring in DevOps?]] (`#31`): [What is monitoring in DevOps?](../monitoring-and-logging/what-is-monitoring-in-devops.md)
- [[How do you design alerts that page a human?]] (`#233`): [How do you design alerts that page a human?](../site-reliability-engineering/how-do-you-design-alerts-that-page-a-human.md)
- [[How does Prometheus collect metrics, and what components sit around it?]] (`#500`): [How does Prometheus collect metrics, and what components sit around it?](../monitoring-and-logging/how-does-prometheus-collect-metrics-and-what-components-sit-around-it.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Infrastructure Monitoring](./README.md) · [All topics](../README.md)
