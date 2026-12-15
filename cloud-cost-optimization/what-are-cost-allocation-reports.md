---
title: "What are cost allocation reports?"
id: 95
category: "Cloud Cost Optimization"
difficulty: "Intermediate"
tags:
  - devops
  - cloud-cost-optimization
  - interview-questions
---

# What are cost allocation reports?

**Short answer:** Cost allocation reports break cloud spend down by dimensions such as account, service, tag, and team, so costs can be attributed to the group that incurred them - enabling showback, chargeback, and informed optimisation.

## Detail

**Data sources.** AWS Cost and Usage Report (hourly or resource-level line items delivered to S3 - now CUR 2.0 via Data Exports, the most detailed source available), Cost Explorer for interactive analysis, Azure Cost Management exports, and GCP billing export to BigQuery. Third-party platforms (CloudHealth, Cloudability, Vantage) and the open-source OpenCost and Kubecost add Kubernetes-level attribution.

**Dimensions that matter:** linked account, service, region, resource ID, usage type, purchase option (on-demand/spot/reserved), and - most importantly - your own tags.

**Showback vs chargeback.** Showback reports each team's spend for visibility without moving budget; chargeback actually bills it to their cost centre. Showback is the usual starting point because it drives behaviour without the political overhead.

**The hard part: shared costs.** Kubernetes clusters, NAT gateways, data transfer, logging platforms, and support fees serve many teams. You need an agreed allocation rule - proportional to usage, evenly split, or absorbed centrally - documented and applied consistently. For Kubernetes, OpenCost attributes node cost to namespaces and workloads by their resource requests, which is the standard approach.

**Amortisation.** Report upfront reservation payments spread over the commitment term rather than as a spike in the purchase month; otherwise a team's monthly trend is meaningless.

**Make it actionable.** A report nobody acts on is overhead. Pair it with unit economics - cost per customer, per transaction, per environment - which is what makes cost a comparable engineering metric rather than a raw total.

**A common format.** The FinOps Foundation's **FOCUS** specification defines a standard schema for billing data, and AWS, Azure, Google Cloud, and Oracle all offer FOCUS-formatted exports, so multi-cloud allocation reports no longer need a bespoke normalisation layer for every provider.

## Example

```sql
-- Showback by team from a FOCUS-format export (column names are provider-neutral).
SELECT
  COALESCE(Tags['team'], 'UNALLOCATED')  AS team,
  ServiceCategory,
  ROUND(SUM(EffectiveCost), 2)            AS effective_cost  -- amortised, net of discounts
FROM focus_billing
WHERE BillingPeriodStart = DATE '2026-08-01'
GROUP BY 1, 2
ORDER BY effective_cost DESC;
```

## Interview tips

- Unit cost metrics (cost per transaction) are the mature answer; absolute spend rising is fine if unit cost is falling.
- Shared-cost allocation is the question that reveals whether you have actually done this.
- Mention amortised versus unblended cost - it shows familiarity with real billing data.
- Knowing FOCUS as the cross-cloud billing schema shows you are current with FinOps tooling.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is FinOps?]] (`#142`): [What is FinOps?](../advanced-devops-cloud/what-is-finops.md)
- [[What are Cloud Egress fees and how do you architect networks to minimize them?]] (`#547`): [What are Cloud Egress fees and how do you architect networks to minimize them?](../cloud-platforms/what-are-cloud-egress-fees-and-how-do-you-architect-networks-to-minimize-them.md)
- [[What Kubernetes production best practices do you follow for reliability, security, and cost?]] (`#790`): [What Kubernetes production best practices do you follow for reliability, security, and cost?](../kubernetes/what-kubernetes-production-best-practices-do-you-follow-for-reliability-security-and-cost.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Cloud Cost Optimization](./README.md) · [All topics](../README.md)
