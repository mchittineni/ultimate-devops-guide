---
title: "How do the core services of AWS, Azure, and GCP map to each other?"
id: 221
category: "Cloud Engineering"
difficulty: "Beginner"
tags:
  - devops
  - cloud-engineering
  - interview-questions
quiz:
  stem: "An engineer who knows AWS is designing a network on Google Cloud. Which difference matters most?"
  options:
    - "A Google Cloud VPC can hold only one subnet per region"
    - "A Google Cloud VPC is zonal, so each zone needs its own"
    - "A Google Cloud VPC has no firewall rules of its own"
    - "A Google Cloud VPC is global, and its subnets are regional"
  answer: 4
  explanation: "In AWS a VPC belongs to one region and a subnet to one Availability Zone. In Google Cloud one VPC spans all regions and each subnet covers a region, so resources in different regions can talk privately without peering VPCs together."
---

# How do the core services of AWS, Azure, and GCP map to each other?

**Short answer:** Most primitives map closely - compute, object storage, managed Kubernetes, IAM, and monitoring exist everywhere with different names. The mappings that are _not_ one-to-one are the interesting ones: GCP's VPC is global while AWS and Azure networks are regional, Azure adds resource groups and a management-group layer above subscriptions, and each provider's serverless and data services differ in semantics as well as naming.

## Detail

| Capability              | AWS                           | Azure                                                                        | GCP                                        |
| ----------------------- | ----------------------------- | ---------------------------------------------------------------------------- | ------------------------------------------ |
| Tenancy boundary        | account                       | subscription (+ resource group)                                              | project                                    |
| Policy grouping         | organizational unit + SCP     | management group + Azure Policy                                              | folder + org policy                        |
| Virtual machines        | EC2                           | Virtual Machines                                                             | Compute Engine                             |
| Autoscaling group       | Auto Scaling group            | VM Scale Set                                                                 | Managed Instance Group                     |
| Managed Kubernetes      | EKS                           | AKS                                                                          | GKE                                        |
| Serverless containers   | ECS on Fargate (Express Mode) | Container Apps                                                               | Cloud Run                                  |
| Functions               | Lambda                        | Azure Functions                                                              | Cloud Run functions                        |
| Object storage          | S3                            | Blob Storage                                                                 | Cloud Storage                              |
| Block storage           | EBS                           | Managed Disks                                                                | Persistent Disk / Hyperdisk                |
| Managed relational      | RDS / Aurora                  | Azure SQL / Flexible Server                                                  | Cloud SQL / AlloyDB                        |
| Global-scale relational | Aurora Global / Aurora DSQL   | no direct equivalent (Azure SQL Hyperscale geo-replicas; Cosmos DB is NoSQL) | Spanner                                    |
| Key-value / NoSQL       | DynamoDB                      | Cosmos DB                                                                    | Firestore / Bigtable                       |
| Data warehouse          | Redshift                      | Fabric / Synapse                                                             | BigQuery                                   |
| Managed streaming       | Kinesis / MSK                 | Event Hubs (Kafka-compatible)                                                | Pub/Sub / Managed Service for Apache Kafka |
| Queue                   | SQS                           | Service Bus / Storage Queues                                                 | Pub/Sub (or Cloud Tasks)                   |
| Secrets                 | Secrets Manager               | Key Vault                                                                    | Secret Manager                             |
| KMS                     | KMS                           | Key Vault / Managed HSM                                                      | Cloud KMS                                  |
| Private service access  | PrivateLink / VPC endpoint    | Private Endpoint                                                             | Private Service Connect                    |
| Dedicated connectivity  | Direct Connect                | ExpressRoute                                                                 | Cloud Interconnect                         |
| CDN + WAF               | CloudFront + AWS WAF          | Front Door + WAF                                                             | Cloud CDN + Cloud Armor                    |
| Monitoring / logs       | CloudWatch                    | Azure Monitor / Log Analytics                                                | Cloud Monitoring / Cloud Logging           |
| Audit trail             | CloudTrail                    | Activity Log                                                                 | Cloud Audit Logs                           |
| IaC (native)            | CloudFormation / CDK          | Bicep / ARM                                                                  | Infrastructure Manager (Terraform)         |
| Threat detection        | GuardDuty + Security Hub      | Defender for Cloud                                                           | Security Command Center                    |

**Where the mapping breaks down - worth stating explicitly:**

- **Networking scope.** A GCP VPC is global with regional subnets; AWS VPCs and Azure VNets are regional and need peering or transit to join. This changes multi-region designs materially.
- **Resource groups.** Azure's resource group is a lifecycle container with no AWS or GCP equivalent; people coming from AWS routinely misuse it as an environment boundary.
- **IAM semantics.** AWS evaluates identity plus resource policies with explicit-deny precedence; GCP is additive inherited bindings with separate deny policies; Azure separates directory roles from resource RBAC. The models are genuinely different, not renamed.
- **Serverless semantics.** Cloud Run handles many concurrent requests per instance; classic Lambda is one request per execution environment (Lambda Managed Instances, on EC2 capacity you choose, are the multi-concurrency exception); Azure Functions varies by plan, with Flex Consumption allowing configurable per-instance concurrency. "Equivalent" services can require different application designs.
- **Service lifecycles differ.** Providers retire and rename services: AWS App Runner closed to new customers in 2026 (ECS Express Mode is the suggested path), Google Deployment Manager reached end of support in March 2026, and Cloud Functions became Cloud Run functions. Check a mapping table's age before trusting it.
- **Data services.** Cosmos DB is multi-model with five consistency levels; DynamoDB and Firestore are different data models again. Naming similarity hides real design differences.

## Example

```bash
# The same question - "what VMs are running?" - on each provider's CLI
aws ec2 describe-instances --filters Name=instance-state-name,Values=running \
  --query 'Reservations[].Instances[].[InstanceId,InstanceType,Placement.AvailabilityZone]' --output table
az vm list --show-details --query "[?powerState=='VM running'].[name,hardwareProfile.vmSize,location]" -o table
gcloud compute instances list --filter="status=RUNNING" --format="table(name,machineType.basename(),zone.basename())"

# Tenancy boundary you are operating in
aws sts get-caller-identity          # account
az account show                      # subscription (resource groups live inside it)
gcloud config get-value project      # project
```

## Interview tips

- Being able to translate fluently between providers is a genuine hiring signal - practise the top dozen mappings.
- Score points by naming where the mapping _fails_ (global VPC, resource groups, IAM models) rather than reciting the table.
- Expect: "you know AWS, could you work on GCP?" - answer with the primitives that transfer and the specific differences you would need to learn.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is Azure?]] (`#23`): [What is Azure?](../cloud-platforms/what-is-azure.md)
- [[How do AWS Lambda, Google Cloud Run, and Azure Functions compare for serverless workloads?]] (`#776`): [How do AWS Lambda, Google Cloud Run, and Azure Functions compare for serverless workloads?](../serverless-architecture/how-do-aws-lambda-google-cloud-run-and-azure-functions-compare-for-serverless-workloads.md)
- [[How does networking differ across AWS, Azure, and GCP?]] (`#282`): [How does networking differ across AWS, Azure, and GCP?](../cloud-platforms/how-does-networking-differ-across-aws-azure-and-gcp.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Cloud Engineering](./README.md) · [All topics](../README.md)
