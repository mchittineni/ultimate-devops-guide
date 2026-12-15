---
title: "What is the Incident Commander (IC) role and how does command structure coordinate major outages?"
id: 676
category: "Incident Management"
difficulty: "Intermediate"
tags:
  - devops
  - interview-questions
  - incident-management
  - incident-commander
  - ics
  - leadership
quiz:
  stem: "Why must the Incident Commander (IC) refrain from actively debugging code or running terminal commands during a major Sev-1 outage?"
  options:
    - "Incident Commanders are not allowed to have terminal access"
    - "Direct technical troubleshooting causes tunnel vision, destroying the IC's high-level situational awareness required to coordinate responders, communication, and mitigation"
    - "Only external consultants can run commands during outages"
    - "To prevent git merge conflicts"
  answer: 2
  explanation: "If the IC gets bogged down debugging a technical detail, they lose oversight of the broader incident response, leaving communication neglected and technical teams uncoordinated."
---

# What is the Incident Commander (IC) role and how does command structure coordinate major outages?

**Short answer:** The Incident Commander (IC) leads the incident response, holding ultimate decision-making authority; the IC does not debug or write code, but directs the response, assigns roles (Ops Lead, Comms Lead), manages cognitive load, and coordinates mitigation.

## Detail

Adapted from the Incident Command System (ICS) used by firefighters: when an outage hits, chaos ensues unless a single person takes command.

### The Cardinal Rule of the Incident Commander

**The Incident Commander does NOT troubleshoot or touch keyboard systems!**
If the IC starts debugging SQL queries, they develop tunnel vision and lose situational awareness of the global incident.

### The Command Roles

1. **Incident Commander (IC)**: Sets strategy, authorizes risky mitigations (e.g. database failovers), manages pacing, and removes blockers.
2. **Operations Lead (Tech Lead)**: Directs engineers running commands, testing hypotheses, and rolling back code; the only person who authorises changes to production during the incident.
3. **Communications Lead**: Writes internal status updates for leadership and publishes customer updates to the public status page (`status.company.com`), shielding engineers from executive interruptions.
4. **Scribe**: Logs all key timestamps, commands executed, and hypothesis results for the post-mortem.

**Scaling the structure.** In a small incident one person may be IC and scribe; in a very large one there are sub-leads per workstream (database, network, customer support), each reporting to the IC - the ICS idea of a manageable span of control (roughly 3-7 direct reports). The IC also owns handoff: after a few hours, a documented handover to a fresh IC. The limitation of the model is that it depends on practice - an IC rotation that never trains or runs drills will freeze on its first real Sev-1.

## Example

```text
IC opening script (first 5 minutes of a SEV-1)

"I am the incident commander. @dana is ops lead - all production changes go through Dana.
 @sam is comms lead - status page within 10 minutes, then every 30.
 @kai is scribe in the incident doc.
 Current impact: checkout failing for ~40% of users since 09:04.
 First question: what changed at 09:00? Dana, check deploys and flags; report back in 5.
 Next check-in 09:20. If you are not in a role, stay off the bridge unless asked."
```

## Interview tips

- The IC coordinates and decides; they do not debug. Say why: hands-on work destroys situational awareness and nobody else is watching the whole incident.
- Name the roles and what each owns: ops lead (all production changes), comms lead (stakeholders and status page), scribe (timeline).
- Describe the rhythm: state impact and roles, set a check-in time, ask for reports against hypotheses, and hand over explicitly ("you are now IC") after a few hours.
- Authority is the point: the IC can pull in any engineer, approve risky mitigations, and tell executives to use the comms channel rather than the bridge.
- Mention that ICs are trained and rotated (a dedicated IC on-call for SEV-1s at larger companies), not chosen ad hoc.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is a Playbook in Incident Response?]] (`#152`): [What is a Playbook in Incident Response?](../advanced-devops-cloud/what-is-a-playbook-in-incident-response.md)
- [[How do you run a security incident response?]] (`#174`): [How do you run a security incident response?](../secops/how-do-you-run-a-security-incident-response.md)
- [[How Do You Design Customer-Facing Status Pages and Real-Time SLA Transparency?]] (`#728`): [How Do You Design Customer-Facing Status Pages and Real-Time SLA Transparency?](../sla-management/how-do-you-design-customer-facing-status-pages-and-real-time-sla-transparency.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Incident Management](./README.md) · [All topics](../README.md)
