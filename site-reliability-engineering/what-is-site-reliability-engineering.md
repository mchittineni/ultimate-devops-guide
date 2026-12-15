---
title: "What is Site Reliability Engineering?"
id: 96
category: "Site Reliability Engineering (SRE)"
difficulty: "Beginner"
tags:
  - devops
  - site-reliability-engineering
  - interview-questions
---

# What is Site Reliability Engineering?

**Short answer:** SRE is Google's discipline of applying software engineering to operations - running services against explicit reliability targets, using error budgets to balance velocity against stability, and automating away repetitive operational work.

## Detail

**The founding idea:** treat operations as a software problem. Rather than scaling operations by hiring more people, you write software that makes the system self-managing.

**Core practices**

- **SLIs, SLOs, and error budgets.** Define what reliability means numerically, agree the target, and use the remaining budget to decide whether to ship features or fix reliability.
- **Toil budget.** SRE teams cap manual operational work - Google's guideline is 50% - with the remainder spent on engineering that reduces it.
- **Blameless post-mortems.** Every significant incident produces a written analysis focused on systemic causes and concrete actions.
- **Release engineering.** Canaries, progressive rollout, and automated rollback owned as first-class engineering work.
- **Capacity planning and demand forecasting** based on measured headroom, not guesses.
- **Monitoring and observability** designed around user-visible symptoms.

**The error budget is the cultural mechanism.** A 99.9% SLO permits 43 minutes of unreliability per month. While budget remains, teams ship freely. When it is exhausted, the agreed consequence - typically a feature freeze until reliability is restored - applies automatically. This converts an argument between development and operations into a data-driven policy both sides agreed to in advance.

**SRE vs DevOps:** DevOps is a set of cultural goals; SRE is a specific, opinionated implementation of them. As the saying goes, "class SRE implements DevOps."

## Example

```text
An SRE week for one service, in practice

SLO        checkout: 99.9% of requests succeed, 99% < 300 ms, rolling 28 days
Budget     38% remaining  -> normal release cadence
On-call    3 pages this week, all actionable; 1 non-actionable alert deleted
Toil       measured at 31% of team time (cap: 50%); top item = manual cert renewals
Project    automate cert renewal with cert-manager -> est. 4 h/week returned
Review     post-incident review for Tuesday's 12-minute outage; 3 owned actions
```

## Interview tips

- Lead with error budgets - they are what makes SRE distinct from "operations with a better name."
- "100% is the wrong reliability target" is a genuinely SRE thing to say, and true: the cost curve is exponential.
- Mention the 50% toil cap; interviewers listen for whether you know SRE has structural rules, not just principles.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What are Service Level Objective (SLO) Error Budget Policies and how do they enforce engineering consequences?]] (`#703`): [What are Service Level Objective (SLO) Error Budget Policies and how do they enforce engineering consequences?](../advanced-devops-cloud/what-are-service-level-objective-slo-error-budget-policies-and-how-do-they-enforce-engineering-consequences.md)
- [[How Do You Establish an Actionable Error Budget Policy with Engineering Leadership?]] (`#722`): [How Do You Establish an Actionable Error Budget Policy with Engineering Leadership?](../slo-engineering/how-do-you-establish-an-actionable-error-budget-policy-with-engineering-leadership.md)
- [[What is a Service Level Objective (SLO)?]] (`#149`): [What is a Service Level Objective (SLO)?](../advanced-devops-cloud/what-is-a-service-level-objective-slo.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Site Reliability Engineering (SRE)](./README.md) · [All topics](../README.md)
