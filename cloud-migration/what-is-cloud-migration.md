---
title: "What is Cloud Migration?"
id: 136
category: "Cloud Migration"
difficulty: "Beginner"
tags:
  - devops
  - cloud-migration
  - interview-questions
---

# What is Cloud Migration?

**Short answer:** Cloud migration is the process of moving applications, data, and infrastructure from on-premises data centres (or another cloud) to a cloud platform - planned in phases with assessment, strategy selection per application, execution, and optimisation.

## Detail

**Drivers:** data-centre exit or hardware refresh avoidance, elasticity for variable demand, faster provisioning, global reach, access to managed services, and improved disaster recovery. Cost is often cited but is rarely the primary saving unless the migration includes real modernisation.

**The phases**

1. **Assess** - inventory applications and infrastructure, map dependencies, measure utilisation, and estimate current total cost of ownership.
2. **Plan** - choose a strategy per application, sequence the waves (start with low-risk, low-dependency systems), design landing zones, and define success criteria.
3. **Prepare** - build the landing zone: account structure, networking, identity, security guardrails, logging, and IaC foundations.
4. **Migrate** - execute in waves, with a validation and rollback plan for each.
5. **Validate** - functional, performance, and security testing against agreed criteria.
6. **Optimise** - right-size, adopt managed services, apply commitments, and modernise iteratively after the move.

**Provider frameworks and programmes.** Each hyperscaler packages this lifecycle with methodology and funding. **AWS Migration Acceleration Program (MAP)** runs in three phases - _Assess_ (migration readiness assessment and business case), _Mobilize_ (landing zone, skills, operating model, pilot migrations), and _Migrate and Modernize_ (waves at scale) - and offsets migration cost with credits and partner funding tied to committed spend. Microsoft's **Cloud Adoption Framework** (Strategy, Plan, Ready, Adopt, plus the ongoing Govern, Secure, and Manage disciplines) is the methodology, with funding now packaged under **Azure Accelerate** (which absorbed Azure Migrate and Modernize in 2025). Google Cloud has its own Cloud Adoption Framework and Rapid Migration and Modernization Program (RaMP). Interviewers mostly want to hear that you know a funded, phased programme exists and that the mobilise/landing-zone phase precedes bulk migration.

**Common failure modes:** migrating without a dependency map and discovering an undocumented integration at cutover; lifting and shifting everything and then being surprised by the bill; treating the migration as an infrastructure project without application-team involvement; and no plan for the last few systems that resist migration.

**Landing zone first.** Building the security, network, and account foundations before the first workload arrives is what prevents years of remediation later.

**Trade-off.** Moving fast (rehost to hit a data-centre exit date) and moving well (modernising as you go) pull in opposite directions; most programmes do the former for the bulk and the latter selectively, then fund an optimisation phase so the bill does not simply reflect the old architecture.

## Example

```hcl
# Landing-zone guardrail before any workload arrives: an SCP that blocks unapproved
# regions for every account in the migration OU.
resource "aws_organizations_policy" "region_guardrail" {
  name = "deny-unapproved-regions"
  type = "SERVICE_CONTROL_POLICY"
  content = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Sid       = "DenyOutsideApprovedRegions"
      Effect    = "Deny"
      NotAction = ["iam:*", "organizations:*", "sts:*", "support:*", "cloudfront:*", "route53:*"]
      Resource  = "*"
      Condition = { StringNotEquals = { "aws:RequestedRegion" = ["eu-west-1", "eu-west-2"] } }
    }]
  })
}

resource "aws_organizations_policy_attachment" "migration_ou" {
  policy_id = aws_organizations_policy.region_guardrail.id
  target_id = var.migration_ou_id
}
```

## Interview tips

- "Landing zone before workloads" is the piece of sequencing advice that signals real programme experience.
- Dependency discovery is the phase most underestimated - say so.
- Name the provider programme (AWS MAP: Assess, Mobilize, Migrate and Modernize; Azure CAF) and that it can fund the migration.
- Be clear that cost savings come from optimisation _after_ the move, not the move itself.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is a cloud landing zone?]] (`#215`): [What is a cloud landing zone?](../cloud-engineering/what-is-a-cloud-landing-zone.md)
- [[What are FinOps frameworks and how do the Inform, Optimize, and Operate phases function?]] (`#635`): [What are FinOps frameworks and how do the Inform, Optimize, and Operate phases function?](../cloud-cost-optimization/what-are-finops-frameworks-and-how-do-the-inform-optimize-and-operate-phases-function.md)
- [[How do you manage cloud service quotas and capacity limits?]] (`#777`): [How do you manage cloud service quotas and capacity limits?](../cloud-engineering/how-do-you-manage-cloud-service-quotas-and-capacity-limits.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Cloud Migration](./README.md) · [All topics](../README.md)
