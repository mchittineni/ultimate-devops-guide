---
title: "How do you explain your DevOps project in an interview?"
id: 271
category: "Interview Experience"
difficulty: "Beginner"
tags:
  - devops
  - interview-experience
  - interview-questions
---

# How do you explain your DevOps project in an interview?

**Short answer:** Give a 90-second structured walkthrough - business context, architecture, your specific contribution, and one measurable outcome - then stop and let them drill. Prepare it as a **request path** (a user clicks, and here is every hop to the database and back) because that is the shape most follow-ups take. Above all, be ready to justify every choice: the most common follow-up in real interviews is not "what did you use" but "**why did you choose that?**"

## Detail

**Why this question dominates.** Almost every DevOps interview opens with "explain your current project." It is asked because it is unfakeable: your architecture description sets the agenda for the next forty minutes, and every technical question is then anchored to something you claimed to have built. Answer it vaguely and the interviewer picks the topics; answer it well and you steer them onto ground you know.

**The 90-second structure:**

1. **Context (15s).** What the system does and its scale. "A payments API for a retail platform - about 4,000 requests per second at peak, 60 engineers across 8 teams."
2. **Architecture (30s).** The stack in the order a request travels, not as a tool list. Route 53 → CloudFront → ALB → EKS ingress → 30 microservices → RDS Postgres and ElastiCache.
3. **Your contribution (30s).** Specifically what _you_ owned. "I owned the delivery platform: the Terraform modules for EKS and networking, the Argo CD setup, and the golden-path pipeline every team uses."
4. **Outcome (15s).** One number. "Deploys went from twice a week to about 40 a day, and lead time from commit to production dropped from three days to under an hour."

Then stop talking. Silence invites the drill-down, and the drill-down is where you score.

**Be ready to defend every choice.** Analysis of real interview write-ups shows the follow-ups cluster on justification: _why EKS over ECS? why Argo CD over deploying from Jenkins? why did you put the web tier in a public subnet? why StatefulSet when a Deployment with a PVC would work? why RDS Proxy?_ Prepare a two-sentence rationale for each significant decision - the trade-off you accepted, and what would make you choose differently. "That was decided before I joined" is acceptable exactly once, and only if you follow it with what you would do now.

**Prepare the request path in detail.** A very common deep-dive is: _"walk me through every component a request touches from the browser to the backend pod - including firewalls, NACLs, security groups, and route tables."_ Be able to name, in order: DNS, CDN, WAF, internet gateway, NACL, security group, load balancer, ingress controller, Service, EndpointSlice, Pod - and where TLS terminates. If you can sketch it, sketch it; interviewers consistently note when a candidate draws the diagram.

**Numbers make it real.** Node counts, request rates, cluster sizes, deploy frequency, incident counts, monthly cloud spend, the size of your team. Vague scale ("quite large") reads as second-hand. You do not need exact figures - "roughly 40 nodes, about $80k a month" is fine and far better than nothing.

**Own your actual scope honestly.** If you worked on one component of a large platform, say so and describe that component deeply. Claiming to have architected everything invites questions you cannot answer, and the collapse is worse than the modest version would have been. "I owned X, and I worked alongside the team that owned Y" is a strong, credible framing.

**Switching into DevOps from QA, development or support.** With several years in another stream you are an experienced engineer, not a fresher, so "my project" is still the business system or client you work on now - not a generic "three-tier app deployment". Lead with the real production work, especially the DevOps-adjacent parts you actually did: the CI stage you added, test automation you moved into the pipeline, environments you supported, release scripts you wrote, deployments you helped debug. Then present course or lab work separately and label it plainly as self-directed: the problem it solves, the design choices, what broke and how you fixed it, and a repository the interviewer can look at. Some interview advice recommends describing course projects as work done at your current employer. Do not do this. Two or three follow-ups about scale, approvals, incidents or teammates expose it, background and reference checks catch what the interview misses, and once one claim falls the interviewer discounts the rest. Drawing the boundary clearly makes your production claims more credible, and a well-built lab still leads to a good technical discussion.

**Have a failure story ready.** "Tell me about something that went wrong" is close to universal at senior level. Use a real incident: what broke, how you detected it, what you did, what the root cause was, and - the part most candidates omit - what you changed so it could not recur. Blameless framing, specific timeline, no hero narrative.

**Rehearse it out loud.** This is the one answer worth practising verbatim until it is fluent, because it is the only one you are guaranteed to be asked.

## Example

```text
STRUCTURE — 90 seconds, then stop

  Context      "Payments platform for a retail company. ~4k rps peak,
                60 engineers, 8 product teams, EU + US regions."

  Architecture "Request path: Route 53 → CloudFront → WAF → ALB →
                Gateway API on EKS → ~30 services → RDS Postgres
                (Multi-AZ) + ElastiCache. Async work on SQS.
                Everything in Terraform, deployed by Argo CD from Git."

  My scope     "I owned the delivery platform, not the product services:
                the Terraform modules for VPC and EKS, the Argo CD
                app-of-apps setup, and the reusable pipeline template
                the product teams consume. I ran the on-call rotation
                for the platform itself."

  Outcome      "Deploy frequency went from ~2/week to ~40/day.
                Lead time from commit to prod: 3 days → under 1 hour.
                Change failure rate stayed flat at about 5%."


ANTICIPATED FOLLOW-UPS — prepare two sentences each

  Why EKS and not ECS?            → team already ran K8s on-prem; needed
                                    portability and the operator ecosystem.
  Why Argo CD and not kubectl
    from the pipeline?            → cluster state reconciled from Git, drift
                                    detected, no cluster credentials in CI.
  Why RDS and not Aurora?         → cost at our volume; would reconsider above ~10k rps.
  How do you roll back?           → Argo CD sync to the previous Git SHA;
                                    DB migrations are expand/contract so they
                                    are backward compatible.
  What went wrong once?           → [specific incident, detection, fix, prevention]
```

## Interview tips

- Rehearse the 90 seconds until it is fluent, then deliberately stop and let them pick the thread.
- Order the architecture along the request path, not as a tool list. "We use Docker, Kubernetes, Jenkins, Terraform" tells the interviewer nothing about how it fits together.
- Have a justification ready for every technology named. "Why X over Y" is the single most common follow-up in real interviews.
- Bring numbers. Scale, frequency, cost, team size - specificity is what separates a real project from a tutorial.
- Be precise about your own scope. Overclaiming collapses under two questions; owning one area deeply is more impressive than owning everything vaguely.
- Prepare the full browser-to-Pod request path including NACLs, security groups, and route tables - it is asked verbatim.
- Ask if you may sketch the architecture. It buys thinking time and interviewers remember candidates who draw.
- Keep one failure story and one improvement story loaded. They cover most of the behavioural round too.
- Switching streams? Lead with the real DevOps-adjacent work from your current role, then the lab, explicitly labelled as self-directed. "It's a personal project, not production - here's the repo" is credible; a lab dressed up as client work is not.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How do you design a secure, highly available three-tier architecture?]] (`#505`): [How do you design a secure, highly available three-tier architecture?](../cloud-native-architecture/how-do-you-design-a-secure-highly-available-three-tier-architecture.md)
- [[What is the difference between a security group and a network ACL?]] (`#472`): [What is the difference between a security group and a network ACL?](../aws-engineering/what-is-the-difference-between-a-security-group-and-a-network-acl.md)
- [[How do you respond when a deployment breaks production?]] (`#425`): [How do you respond when a deployment breaks production?](../incident-management/how-do-you-respond-when-a-deployment-breaks-production.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Interview Experience](./README.md) · [All topics](../README.md)
