---
title: "How do you write effective PromQL queries and Alertmanager rules?"
id: 253
category: "Monitoring and Logging"
difficulty: "Intermediate"
tags:
  - devops
  - monitoring-and-logging
  - interview-questions
---

# How do you write effective PromQL queries and Alertmanager rules?

**Short answer:** Write effective PromQL queries by using `rate()` over range vectors for counter metrics, `histogram_quantile()` for latency percentiles, and structuring Alertmanager rules with multi-window burn rates, inhibition rules, and routing trees to prevent alert fatigue.

## Detail

Prometheus Query Language (PromQL) and Alertmanager form the core monitoring and alerting stack in cloud-native environments:

### 1. Key PromQL Functions & Best Practices

- **Instant Vector vs Range Vector:** An instant vector returns the single newest sample per series; a range vector (`http_requests_total[5m]`) returns a window of historical samples.
- **`rate()` vs `increase()`:**
  - `rate(http_requests_total[5m])`: Calculates per-second average rate of increase over a counter. Always use `rate()` on Counters, never on Gauges.
  - `increase(http_requests_total[1h])`: Calculates absolute count increase over the time window.
- **`histogram_quantile()`:** Calculates p90/p99 latency percentiles from Prometheus histogram buckets: `histogram_quantile(0.99, sum(rate(http_request_duration_seconds_bucket[5m])) by (le))`. Always `rate()` first, then `sum ... by (le)`, then the quantile - never average quantiles.
- **Aggregate ratios correctly:** `sum(rate(errors[5m])) / sum(rate(requests[5m]))`, not `avg()` of per-instance ratios, which over-weights idle instances.
- **Range size:** use at least 4x the scrape interval (`[1m]` is the minimum with a 15 s scrape) so each window has enough samples; Prometheus 3 range selectors are left-open, so a window can hold one sample fewer than under 2.x.
- **Detect missing data:** an error-ratio alert is silent when the target disappears; pair it with `up == 0` or `absent(up{job="api"})`.
- **Recording rules** precompute expensive expressions (`job:http_requests:rate5m`) so dashboards and alerts stay fast and consistent.

### 2. Prometheus Alerting Rules Structure

Alert rules evaluate PromQL expressions continuously. If an expression returns results for longer than the `for` duration, the alert transitions from `PENDING` to `FIRING`. `keep_firing_for` holds an alert in `FIRING` for a period after the condition clears, which stops flapping alerts from resolving and re-paging. For SLO-based paging, prefer multi-window burn-rate expressions over a fixed threshold (see the SLO topic).

### 3. Alertmanager Routing & Inhibition

- **Routing Trees:** Direct alerts to appropriate receivers (Slack, PagerDuty, incident.io, Jira Service Management - Opsgenie reached end of sale in 2025 and end of support is April 2027) based on severity labels (`severity: critical` vs `severity: warning`).
- **Inhibition Rules:** Suppress downstream notification spam when a root cause alert is already firing (e.g. inhibit `InstanceDown` warnings if `ClusterUnreachable` critical alert is firing).
- **Validate before you ship:** `promtool check rules alerts.yml`, `promtool test rules` for unit tests of alert expressions, and `amtool check-config alertmanager.yml`.
- **Group Waiting & Interval:** Buffer alerts (`group_wait: 30s`, `group_interval: 5m`) to send a single consolidated notification during incident cascades.

## Example

**1. Production Prometheus Alert Rules (`alerts.yml`):**

```yaml
groups:
  - name: production-workload-alerts
    rules:
      # High Error Rate Alert
      - alert: HighHttpErrorRate
        expr: |
          sum by (service) (rate(http_requests_total{status=~"5.."}[5m]))
          /
          sum by (service) (rate(http_requests_total[5m])) * 100 > 5
        for: 3m
        labels:
          severity: critical
          team: devops
        annotations:
          summary: "High HTTP 5xx error rate on {{ $labels.service }}"
          description: "Service {{ $labels.service }} has a 5xx error rate of {{ $value | printf \"%.2f\" }}% over the last 5 minutes."

      # Latency P99 Spike Alert
      - alert: HighP99Latency
        expr: |
          histogram_quantile(0.99, sum(rate(http_request_duration_seconds_bucket[5m])) by (le, service)) > 2.0
        for: 5m
        labels:
          severity: warning
          team: backend
        annotations:
          summary: "P99 latency exceeding 2 seconds on {{ $labels.service }}"
```

**2. Alertmanager Routing & Inhibition Configuration (`alertmanager.yml`):**

```yaml
global:
  resolve_timeout: 5m
  slack_api_url: 'https://hooks.slack.com/services/REPLACE/ME/TOKEN'

route:
  group_by: ['alertname', 'cluster', 'service']
  group_wait: 30s
  group_interval: 5m
  repeat_interval: 4h
  receiver: 'slack-notifications'
  routes:
    - matchers: ['severity="critical"'] # `match:` is deprecated in favour of `matchers:`
      receiver: 'pagerduty-oncall'

inhibit_rules:
  # Inhibit warnings if the whole cluster is unreachable
  - source_matchers: ['alertname="ClusterDown"']
    target_matchers: ['severity="warning"']
    equal: ['cluster']

receivers:
  - name: 'slack-notifications'
    slack_configs:
      - channel: '#alerts-prod'
        send_resolved: true

  - name: 'pagerduty-oncall'
    pagerduty_configs:
      - routing_key: 'YOUR_PAGERDUTY_EVENTS_V2_INTEGRATION_KEY' # Events API v2
        send_resolved: true
```

## Interview tips

- Highlight why `rate()` must only be used on **Counter** metrics: counters strictly reset to 0 on container restarts; `rate()` handles counter resets automatically.
- Explain **Histogram Quantile calculation**: explain that histograms store cumulative bucket counts (`le`), enabling accurate percentile calculation across aggregated multi-instance pods.
- Mention **Inhibition rules** in Alertmanager: they prevent alert storms during major outages, keeping on-call engineers focused on root causes rather than secondary symptoms.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is multi-window multi-burn-rate alerting?]] (`#178`): [What is multi-window multi-burn-rate alerting?](../slo-engineering/what-is-multi-window-multi-burn-rate-alerting.md)
- [[What is Multi-Window Multi-Burn-Rate alerting and why does it eliminate alert fatigue?]] (`#642`): [What is Multi-Window Multi-Burn-Rate alerting and why does it eliminate alert fatigue?](../site-reliability-engineering/what-is-multi-window-multi-burn-rate-alerting-and-why-does-it-eliminate-alert-fatigue.md)
- [[How do you measure a latency SLI correctly?]] (`#179`): [How do you measure a latency SLI correctly?](../slo-engineering/how-do-you-measure-a-latency-sli-correctly.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Monitoring and Logging](./README.md) · [All topics](../README.md)
