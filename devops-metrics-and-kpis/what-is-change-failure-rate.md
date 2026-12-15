---
title: "What is Change Failure Rate?"
id: 103
category: "DevOps Metrics and KPIs"
difficulty: "Intermediate"
tags:
  - devops
  - devops-metrics-and-kpis
  - interview-questions
---

# What is Change Failure Rate?

**Short answer:** Change failure rate is the percentage of deployments to production that cause a degraded service requiring remediation - a rollback, hotfix, or patch. It is DORA's primary quality metric.

## Detail

**Calculation:** `failed changes / total changes × 100`. The strongest teams sit in the low single digits - recent DORA reporting puts the top band near 5% - while low performers can exceed 40%. (DORA retired the elite/high/medium/low tiers in the 2025 report, so treat these as a scale rather than a grade.)

**Defining "failure" is the hard part** - and it must be defined once, written down, and applied consistently:

- Requires a rollback, or
- Requires an unplanned hotfix within a defined window, or
- Causes an incident of a given severity, or
- Breaches an SLO.

A deployment that fails in the pipeline and never reaches production is _not_ a change failure - that is the pipeline working. Counting those punishes teams for having good gates.

**What reduces it**

- **Smaller changes.** The strongest correlation in the DORA data. A ten-line change fails far less often than a ten-thousand-line one.
- **Better automated testing**, especially integration and contract tests that catch cross-service breakage.
- **Progressive delivery.** Canary releases limit a bad change to a fraction of users, and automated analysis catches it before full rollout.
- **Feature flags** - decouple deploy from release so a bad feature is disabled without a deployment.
- **Consistent environments** through IaC, so staging genuinely predicts production.
- **Post-incident learning** that produces systemic fixes rather than "be more careful."

**Beware the perverse incentive.** Optimising change failure rate alone encourages deploying less often - which is exactly wrong. Always read it alongside deployment frequency and lead time.

## Example

Change failure rate from deployments linked to incidents or rollbacks within 24 hours:

```sql
SELECT date_trunc('month', d.deployed_at) AS month,
       count(*)                           AS deploys,
       count(*) FILTER (WHERE d.rolled_back
                        OR EXISTS (SELECT 1 FROM incidents i
                                    WHERE i.caused_by_deploy_id = d.id
                                      AND i.severity IN ('sev1','sev2'))) AS failed,
       round(100.0 * count(*) FILTER (WHERE d.rolled_back
                        OR EXISTS (SELECT 1 FROM incidents i
                                    WHERE i.caused_by_deploy_id = d.id
                                      AND i.severity IN ('sev1','sev2'))) / count(*), 1) AS cfr_pct
  FROM deployments d
 WHERE d.environment = 'production'
 GROUP BY 1 ORDER BY 1;
```

## Interview tips

- Insist on a written definition of failure; ambiguity makes the metric meaningless.
- "Smaller batches" is the single highest-impact lever - say it with the reason.
- Pair it with throughput metrics explicitly to show you understand balanced measurement.
- Mention DORA's 2024 companion metric, rework rate (unplanned deployments to fix production issues), which catches failures that were quietly hotfixed rather than rolled back.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What are the core capabilities measured by DORA metrics and why do they correlate with high performance?]] (`#512`): [What are the core capabilities measured by DORA metrics and why do they correlate with high performance?](../core-devops-concepts/what-are-the-core-capabilities-measured-by-dora-metrics-and-why-do-they-correlate-with-high-performance.md)
- [[How do you measure the success of a platform?]] (`#228`): [How do you measure the success of a platform?](../platform-engineering/how-do-you-measure-the-success-of-a-platform.md)
- [[How do you take a monthly release process to daily deployments?]] (`#285`): [How do you take a monthly release process to daily deployments?](../core-devops-concepts/how-do-you-take-a-monthly-release-process-to-daily-deployments.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to DevOps Metrics and KPIs](./README.md) · [All topics](../README.md)
