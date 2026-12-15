---
title: "What is Toil in SRE?"
id: 100
category: "Site Reliability Engineering (SRE)"
difficulty: "Intermediate"
tags:
  - devops
  - site-reliability-engineering
  - interview-questions
---

# What is Toil in SRE?

**Short answer:** Toil is manual, repetitive, automatable, tactical work with no enduring value, that scales linearly with service growth. SRE treats it as a measurable quantity to be capped and systematically eliminated.

## Detail

**The definition has six criteria** - work is toil to the extent that it is:

1. **Manual** - a human performs it.
2. **Repetitive** - done again and again.
3. **Automatable** - a machine could do it.
4. **Tactical** - reactive and interrupt-driven, not strategic.
5. **Without enduring value** - the service is no better afterwards than before.
6. **Linear with service growth** - twice the traffic means twice the work.

**Examples:** manually restarting a stuck service, hand-applying the same configuration change to 50 hosts, processing routine access requests, manually failing over a database, copying data between systems every morning.

**Not toil:** on-call itself (some is inherent), incident response for novel failures, writing automation, capacity planning, design review, post-mortems. Overhead like meetings and email is not toil either - it is just overhead.

**Managing it**

- **Measure it.** Track hours spent on toil per person per week; without a number, it is invisible and always deprioritised.
- **Cap it.** Google's guideline is that SREs spend no more than 50% of their time on operational work, with the rest on engineering.
- **Prioritise by frequency × time × people affected** - automate the highest product first.
- **Eliminate before automating.** The best fix is often making the task unnecessary: fix the root cause of the restarts rather than scripting them.
- **Self-service** removes toil from your team without automating it away entirely - give the requester a safe tool.

**Why it matters:** unmanaged toil grows with the service until the team has no capacity for engineering, at which point reliability stops improving and attrition begins.

## Example

```yaml
# Before: a human deletes old logs on a node every morning (toil).
# After: the kubelet rotates container logs, and a CronJob enforces retention for app files.
apiVersion: batch/v1
kind: CronJob
metadata:
  name: prune-app-logs
  namespace: ops
spec:
  schedule: "0 3 * * *"
  concurrencyPolicy: Forbid
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
            - name: prune
              image: busybox:1.36
              command: ["sh", "-c", "find /data/logs -name '*.log' -mtime +7 -delete"]
              volumeMounts: [{ name: logs, mountPath: /data/logs }]
          volumes:
            - name: logs
              persistentVolumeClaim: { claimName: app-logs }
```

Better still is eliminating the task: log to stdout and let the log pipeline own retention.

## Interview tips

- Reciting the six criteria precisely is the highest-signal answer to this question.
- "Eliminate, then automate, then delegate to self-service" is a good escalation order.
- Have a concrete example: what toil you measured, what you automated, and how many hours a week it returned.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What are the benefits of DevOps?]] (`#2`): [What are the benefits of DevOps?](../core-devops-concepts/what-are-the-benefits-of-devops.md)
- [[What are Automated Remediation and Self-Healing systems and when should automation halt?]] (`#679`): [What are Automated Remediation and Self-Healing systems and when should automation halt?](../incident-management/what-are-automated-remediation-and-self-healing-systems-and-when-should-automation-halt.md)
- [[How do you take a monthly release process to daily deployments?]] (`#285`): [How do you take a monthly release process to daily deployments?](../core-devops-concepts/how-do-you-take-a-monthly-release-process-to-daily-deployments.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Site Reliability Engineering (SRE)](./README.md) · [All topics](../README.md)
