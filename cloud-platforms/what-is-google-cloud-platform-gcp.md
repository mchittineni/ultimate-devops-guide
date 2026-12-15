---
title: "What is Google Cloud Platform (GCP)?"
id: 24
category: "Cloud Platforms"
difficulty: "Beginner"
tags:
  - devops
  - cloud-platforms
  - interview-questions
---

# What is Google Cloud Platform (GCP)?

**Short answer:** Google Cloud Platform is Google's cloud, known for Kubernetes (which it created), a genuinely global network, and strong data and machine-learning services such as BigQuery.

## Detail

Signature services:

- **GKE** - the most mature managed Kubernetes offering, with Autopilot mode running nodes for you entirely.
- **BigQuery** - serverless analytics warehouse; separates storage from compute and scales to petabytes with plain SQL.
- **Cloud Run** - run any container serverlessly, scale to zero, pay per request. Often the simplest good answer for a stateless HTTP service.
- **Compute Engine** - VMs, with live migration during host maintenance and sustained-use discounts applied automatically on older families (N1, N2, N2D, C2 and similar - not E2 or the newest generations such as C3, C4, and N4, where committed use discounts are the lever).
- **Cloud Storage** - object storage with a single global namespace and lifecycle-managed classes.
- **Pub/Sub** - global messaging, and **Dataflow** for stream and batch processing.
- **Vertex AI** - managed ML platform.
- **Google Cloud Observability** (formerly Cloud Operations suite, originally Stackdriver) - Cloud Monitoring, Cloud Logging, and Cloud Trace.

The resource hierarchy is **organisation → folders → projects → resources**. The **project** is the fundamental unit of isolation, billing, and IAM - a much stronger boundary than an AWS tag and often used per-environment or per-team.

Networking is distinctive: VPCs are global rather than regional, with subnets per region, so a single VPC can span the world. The trade-off is a single blast radius - one bad firewall rule or route applies everywhere - and a smaller third-party ecosystem and service catalogue than AWS.

## Example

```bash
# Projects are the unit of isolation: create one, link billing, enable only the APIs you need
gcloud projects create acme-payments-prod --folder=123456789012
gcloud billing projects link acme-payments-prod --billing-account=0X0X0X-0X0X0X-0X0X0X
gcloud services enable run.googleapis.com artifactregistry.googleapis.com --project=acme-payments-prod

# One global VPC, regional subnets
gcloud compute networks create core --subnet-mode=custom --project=acme-payments-prod
gcloud compute networks subnets create eu --network=core --region=europe-west1 \
  --range=10.10.0.0/20 --enable-private-ip-google-access --project=acme-payments-prod
```

## Interview tips

- Global VPC and project-based isolation are the GCP-specific answers.
- Workload Identity Federation is how GCP avoids service-account key files - say it when asked about credentials.
- If the interview leans data, BigQuery's separation of storage and compute is the concept to explain.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How do you architect an end-to-end production DevOps project on GCP?]] (`#251`): [How do you architect an end-to-end production DevOps project on GCP?](../gcp-engineering/how-do-you-architect-an-end-to-end-production-devops-project-on-gcp.md)
- [[How do you monitor Google Cloud with the Cloud Operations Suite?]] (`#212`): [How do you monitor Google Cloud with the Cloud Operations Suite?](../gcp-engineering/how-do-you-monitor-google-cloud-with-the-cloud-operations-suite.md)
- [[How do the core services of AWS, Azure, and GCP map to each other?]] (`#221`): [How do the core services of AWS, Azure, and GCP map to each other?](../cloud-engineering/how-do-the-core-services-of-aws-azure-and-gcp-map-to-each-other.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Cloud Platforms](./README.md) · [All topics](../README.md)
