---
title: "How do you conduct post-incident action item tracking to prevent repeat outages?"
id: 680
category: "Incident Management"
difficulty: "Beginner"
tags:
  - devops
  - interview-questions
  - incident-management
  - action-items
  - post-mortem
  - governance
quiz:
  stem: "What policy prevents engineering teams from perpetually delaying post-incident reliability action items in favor of new product features?"
  options:
    - "Deleting customer tickets after 7 days"
    - "Prohibiting code releases on Mondays"
    - "Enforcing error budget policies that halt new feature deployments until overdue high-severity incident action items are completed"
    - "Fining product managers for every unresolved bug"
  answer: 3
  explanation: "Linking action items to error budget governance creates real business incentives: teams cannot ship new features until outstanding critical reliability vulnerabilities are remediated."
---

# How do you conduct post-incident action item tracking to prevent repeat outages?

**Short answer:** Post-incident action items must be prioritized as engineering bug tickets with strict completion SLAs, single assignees, and executive visibility, preventing preventative reliability work from being buried under product feature backlog.

## Detail

The most common organizational failure after an incident is holding a great post-mortem, writing 10 action items, and **completing none of them** because product managers prioritize new features. Six months later, the exact same outage recurs!

### Ensuring Action Items Actually Get Fixed

1. **Specific, Measurable Tasks**:
   - Bad: _'Improve monitoring.'_
   - Good: _'Add Prometheus alert for PostgreSQL connection pool saturation > 85% with runbook link.'_
2. **Strict SLAs Based on Severity**:
   - Sev-1 Action Items: Must be completed within **14 to 30 days**.
   - Sev-2 Action Items: Must be completed within **60 days**.
3. **Single Accountable Owner**: Every ticket is assigned to a specific engineer, not a team alias.
4. **Error Budget Enforcement**: If a team has overdue Sev-1 action items, the error budget policy freezes feature releases until the reliability tickets are resolved.
5. **Track It as a Metric**: Review open and overdue post-incident actions weekly (per team, visible to leadership), and link each ticket back to its incident so repeat incidents with an unfinished fix are obvious.

**Trade-off.** Too many action items is as bad as too few: a review that produces fifteen items guarantees most will rot. Prefer two or three that remove a class of failure (an automated gate, a guardrail) over a list of reminders, and explicitly close items that are no longer worth doing rather than letting them age.

## Example

```bash
# Jira: every open post-incident action past its due date, oldest first
jql='labels = postincident AND statusCategory != Done AND due < now() ORDER BY due ASC'
curl -s -u "$JIRA_USER:$JIRA_TOKEN" -G "https://acme.atlassian.net/rest/api/3/search/jql" \
  --data-urlencode "jql=$jql" --data-urlencode "fields=key,summary,assignee,duedate" \
  | jq -r '.issues[] | [.key, .fields.duedate, (.fields.assignee.displayName // "UNASSIGNED"), .fields.summary] | @tsv'
```

## Interview tips

- Name the failure mode first: repeat incidents whose fix was written down and never shipped. Linking tickets to incidents makes that visible.
- Action items must be specific, testable, singly owned, and dated - "improve monitoring" is not an action item.
- Use due-date targets by severity (for example 14-30 days for SEV-1 items) and review overdue items weekly with leadership.
- Give the escalation lever: overdue critical items count against the error budget policy, so feature work pauses until they are done.
- Measure outcomes, not activity: action-item completion rate and repeat-incident rate per service. Incident tools (incident.io, Rootly, FireHydrant, PagerDuty) can sync follow-ups to Jira or Linear automatically.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is a Blameless Post-Mortem and how do you write effective incident reviews that drive systemic changes?]] (`#645`): [What is a Blameless Post-Mortem and how do you write effective incident reviews that drive systemic changes?](../site-reliability-engineering/what-is-a-blameless-post-mortem-and-how-do-you-write-effective-incident-reviews-that-drive-systemic-changes.md)
- [[How Do You Establish an Actionable Error Budget Policy with Engineering Leadership?]] (`#722`): [How Do You Establish an Actionable Error Budget Policy with Engineering Leadership?](../slo-engineering/how-do-you-establish-an-actionable-error-budget-policy-with-engineering-leadership.md)
- [[What are Service Level Objective (SLO) Error Budget Policies and how do they enforce engineering consequences?]] (`#703`): [What are Service Level Objective (SLO) Error Budget Policies and how do they enforce engineering consequences?](../advanced-devops-cloud/what-are-service-level-objective-slo-error-budget-policies-and-how-do-they-enforce-engineering-consequences.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Incident Management](./README.md) · [All topics](../README.md)
