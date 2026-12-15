---
title: "What is On-Call Management?"
id: 125
category: "Incident Management"
difficulty: "Intermediate"
tags:
  - devops
  - incident-management
  - interview-questions
---

# What is On-Call Management?

**Short answer:** On-call management is the practice of organising who responds to production alerts outside normal hours - rotations, escalation policies, compensation, and the alert hygiene that makes the rotation sustainable.

## Detail

**Structure**

- **Rotation** - typically weekly, with a primary and a secondary. Follow-the-sun rotations across time zones eliminate night pages entirely and are the best option where team distribution allows.
- **Escalation policy** - if the primary does not acknowledge within a few minutes, escalate to the secondary, then to a manager. Automatic, not hopeful.
- **Handover** - a documented shift handover covering ongoing issues, recent changes, and known risks.
- **Compensation** - paid, in money or time off. Unpaid on-call is a retention problem waiting to happen.

**What makes it sustainable**

- **Alert hygiene above all.** Every page must be urgent, actionable, and real. Track pages per shift and the percentage that were actionable; anything that pages without needing human action tonight becomes a ticket instead.
- **Runbooks linked from every alert**, so the responder is not starting from a blank page.
- **You build it, you run it.** Teams on call for their own services fix the causes of their own pages - the incentive alignment is the whole point.
- **Onboarding** - shadow shifts before carrying the pager alone, and access verified in advance.
- **Follow-up** - review pages weekly, convert noisy alerts into fixes, and treat a night page as a bug in the system.

**Healthy targets:** fewer than two pages per shift on average, and near-zero pages that required no action. Beyond that, you are burning people out and training them to ignore the pager.

## Example

```text
On-call health review - payments rotation, last 4 weeks

Rotation        6 engineers, weekly primary + secondary, 10-min escalation
Pages           23 total = 1.4 per 12-hour shift  (target < 2)
Actionable      17 / 23 = 74%                      (target > 90%)
Night pages     9 - of which 6 from "PaymentsQueueDepthHigh" (self-resolved every time)
Ack time p90    4 min

Actions: demote PaymentsQueueDepthHigh to a ticket and replace with a queue-age SLO
alert; add runbook to the 2 alerts without one; next review in 2 weeks.
Compensation: 1 day off in lieu per week of primary on-call.
```

## Interview tips

- Alert quality is the answer to almost every on-call question - noise is the core problem.
- Naming compensation and sustainable limits shows you think about people, not just systems.
- "You build it, you run it" plus weekly page review is the loop that actually improves things.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How do On-Call rotations and escalation policies ensure rapid incident triage without engineer burnout?]] (`#647`): [How do On-Call rotations and escalation policies ensure rapid incident triage without engineer burnout?](../site-reliability-engineering/how-do-on-call-rotations-and-escalation-policies-ensure-rapid-incident-triage-without-engineer-burnout.md)
- [[How do you design alerts that page a human?]] (`#233`): [How do you design alerts that page a human?](../site-reliability-engineering/how-do-you-design-alerts-that-page-a-human.md)
- [[What are Monitoring Best Practices?]] (`#133`): [What are Monitoring Best Practices?](../infrastructure-monitoring/what-are-monitoring-best-practices.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Incident Management](./README.md) · [All topics](../README.md)
