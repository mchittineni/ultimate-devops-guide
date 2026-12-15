---
title: "What are DevOps Metrics?"
id: 101
category: "DevOps Metrics and KPIs"
difficulty: "Beginner"
tags:
  - devops
  - devops-metrics-and-kpis
  - interview-questions
---

# What are DevOps Metrics?

**Short answer:** DevOps metrics measure the performance of the software delivery system itself. The four DORA metrics - deployment frequency, lead time for changes, change failure rate, and time to restore - are the industry standard, complemented by reliability and flow metrics.

## Detail

**The four DORA metrics**

| Metric                          | Definition                                | Top-band performance            |
| ------------------------------- | ----------------------------------------- | ------------------------------- |
| Deployment frequency            | How often you deploy to production        | On demand, multiple times a day |
| Lead time for changes           | Commit to running in production           | Less than one day               |
| Change failure rate             | Percentage of deploys causing degradation | Roughly 5%                      |
| Failed deployment recovery time | Time to restore after a failed change     | Less than one hour              |

Two measure **throughput**, two measure **stability** - and the central DORA finding is that they rise together. Teams that deploy more often also fail less, because small changes are safer. DORA also tracks **reliability** (operational performance against SLOs) alongside these, and in 2024 added a fifth delivery metric, **rework rate** - the share of deployments that are unplanned fixes for production issues. The 2024 model regroups them: _throughput_ is lead time, deployment frequency, and failed deployment recovery time; _instability_ is change failure rate and rework rate.

**Know that the tiers were retired.** DORA renamed "time to restore service" to _failed deployment recovery time_, and the 2025 DORA report (_State of AI-assisted Software Development_) abandoned the elite/high/medium/low ranking entirely, replacing it with seven team archetypes that pair delivery performance with human factors - burnout, friction, and perceived product value. The numbers above are still a useful scale for orienting yourself; they are no longer a league table you get placed in.

**Complementary measures**

- **Flow** - cycle time, work in progress, flow efficiency (active time versus waiting time), queue lengths.
- **Quality** - escaped defects, test coverage trends, flaky test rate.
- **Operational** - MTTD, MTTA, MTTR, alert volume, percentage of alerts that were actionable.
- **Developer experience** - build times, time to first commit for a new joiner, and survey-based measures such as the SPACE framework.

**How to use them well.** Metrics are for the team to improve its own system, not for comparing teams or individuals. Every metric is gameable - deployment frequency rises if you split one deploy into ten, change failure rate falls if you redefine "failure." Use them in balanced pairs, look at trends rather than absolute values, and always pair a quantitative metric with a qualitative signal.

## Example

The two most common metrics computed from a deployments table (the system of record, not a spreadsheet):

```sql
-- Per service, last 30 days: deployment frequency and change failure rate
SELECT service,
       count(*)                                         AS deploys_30d,
       round(count(*) / 30.0, 2)                        AS deploys_per_day,
       round(100.0 * count(*) FILTER (WHERE caused_incident OR rolled_back)
             / count(*), 1)                             AS change_failure_rate_pct
  FROM deployments
 WHERE environment = 'production'
   AND deployed_at >= now() - interval '30 days'
 GROUP BY service
 ORDER BY deploys_30d DESC;
```

## Interview tips

- Name all four DORA metrics precisely, then add rework rate as the 2024 fifth metric; getting this list right is table stakes.
- The throughput/stability pairing and the fact they correlate positively is the insight worth stating.
- Volunteer the gaming risk before being asked - it shows you have used these in practice.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What are the core capabilities measured by DORA metrics and why do they correlate with high performance?]] (`#512`): [What are the core capabilities measured by DORA metrics and why do they correlate with high performance?](../core-devops-concepts/what-are-the-core-capabilities-measured-by-dora-metrics-and-why-do-they-correlate-with-high-performance.md)
- [[How do you measure the success of a platform?]] (`#228`): [How do you measure the success of a platform?](../platform-engineering/how-do-you-measure-the-success-of-a-platform.md)
- [[What is DevOps?]] (`#1`): [What is DevOps?](../core-devops-concepts/what-is-devops.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to DevOps Metrics and KPIs](./README.md) · [All topics](../README.md)
