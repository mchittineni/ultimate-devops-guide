---
title: "What is Network Segmentation?"
id: 120
category: "Network Security"
difficulty: "Intermediate"
tags:
  - devops
  - network-security
  - interview-questions
---

# What is Network Segmentation?

**Short answer:** Network segmentation divides a network into isolated zones so that a compromise in one cannot move freely into another - limiting lateral movement, reducing blast radius, and shrinking compliance scope.

## Detail

**Why it works.** Most breaches involve lateral movement: an attacker gains a foothold on a low-value host, then pivots towards data. Segmentation makes each pivot require crossing an enforced, logged boundary.

**Levels of granularity**

- **Physical / VLAN** - traditional network zones.
- **Cloud networks** - separate VPCs or VNets, ideally separate accounts or subscriptions per environment, with subnet tiers: public (load balancers only), private (application), and data (databases, no internet route at all).
- **Security groups / firewall rules** - instance-level, referencing other security groups rather than CIDR blocks so rules follow the workload.
- **Micro-segmentation** - per-workload policy. In Kubernetes, NetworkPolicies; in a service mesh, identity-based authorisation policies that do not depend on IP addresses at all.
- **Application-level** - separate services and databases per domain, with authorisation at each boundary.

**Practical guidance**

- Segment by trust level and data sensitivity, not by convenience.
- Databases never get an internet gateway route; access is via bastion-free brokered sessions or private endpoints.
- Use egress control at boundaries, not only ingress.
- Keep management and CI/CD networks separate from production workloads.

**Compliance value:** PCI-DSS explicitly permits segmentation to reduce the cardholder data environment scope, which can dramatically reduce audit cost. Auditors will ask for evidence that the segmentation is effective - usually penetration test results.

**Watch out for** the segmentation that exists on the diagram but not in the rules, and for over-segmentation that makes the network unmanageable and encourages engineers to open broad exceptions.

## Example

```hcl
# Data tier: no route to the internet, reachable only from the app tier's security group
resource "aws_route_table" "data" {
  vpc_id = aws_vpc.main.id
  # deliberately no 0.0.0.0/0 route: no internet or NAT gateway
}

resource "aws_security_group" "db" {
  vpc_id = aws_vpc.main.id

  ingress {
    from_port       = 5432
    to_port         = 5432
    protocol        = "tcp"
    security_groups = [aws_security_group.app.id] # the rule follows the workload, not an IP range
  }
}
```

```bash
# Prove the boundary from the other side (the evidence auditors ask for)
nc -vz -w 3 db.internal 5432   # from an app-tier host: succeeds
nc -vz -w 3 db.internal 5432   # from a web-tier host: times out
```

## Interview tips

- Lateral movement is the threat to name - it explains _why_ segmentation matters.
- Referencing security groups by group rather than CIDR is a practical detail that shows cloud experience.
- Mention PCI scope reduction if the role touches regulated environments.
- Name the trade-off: every boundary adds rules to maintain and a path to debug. Segment where trust or data sensitivity changes, and test the boundaries continuously rather than trusting the diagram.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is Infrastructure Security?]] (`#37`): [What is Infrastructure Security?](../security-and-compliance/what-is-infrastructure-security.md)
- [[How do you design a production-ready VPC on AWS?]] (`#191`): [How do you design a production-ready VPC on AWS?](../aws-engineering/how-do-you-design-a-production-ready-vpc-on-aws.md)
- [[How Do You Detect and Respond to Lateral Movement Within Kubernetes Clusters?]] (`#716`): [How Do You Detect and Respond to Lateral Movement Within Kubernetes Clusters?](../secops/how-do-you-detect-and-respond-to-lateral-movement-within-kubernetes-clusters.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Network Security](./README.md) · [All topics](../README.md)
