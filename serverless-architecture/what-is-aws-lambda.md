---
title: "What is AWS Lambda?"
id: 107
category: "Serverless Architecture"
difficulty: "Beginner"
tags:
  - devops
  - serverless-architecture
  - interview-questions
---

# What is AWS Lambda?

**Short answer:** AWS Lambda is Amazon's function-as-a-service platform. You upload code as a zip or container image, configure memory and a trigger, and AWS runs it on demand - scaling automatically and billing per millisecond of execution.

## Detail

**Execution model.** An event invokes a handler function. Lambda provisions an execution environment (a Firecracker microVM), runs the initialisation code, then the handler. The environment is reused for subsequent invocations while warm, which is why global-scope initialisation - database clients, SDK objects - should sit outside the handler.

**Configuration that matters**

- **Memory** (128 MB to 10 GB) also determines CPU allocation proportionally. Increasing memory often _reduces_ cost by finishing faster - worth measuring with a tuning tool.
- **Timeout** - up to 15 minutes.
- **Concurrency** - reserved concurrency guarantees capacity and caps blast radius; provisioned concurrency keeps environments warm to eliminate cold starts.
- **Layers** for shared dependencies, and container images up to 10 GB for large runtimes; `x86_64` or `arm64` (Graviton) architectures.
- **VPC attachment** for private resources (now with much-improved cold-start behaviour via Hyperplane ENIs).

**Limits worth knowing by heart:** 15-minute timeout; 128 MB-10,240 MB memory (up to about 6 vCPUs at the top end); `/tmp` ephemeral storage configurable to 10 GB; request/response payload 6 MB synchronous and 1 MB asynchronous (raised from 256 KB in October 2025); 250 MB unzipped for zip packages including layers, 10 GB for images; a default regional concurrency quota of 1,000 (raisable), with each function scaling by up to 1,000 execution environments every 10 seconds.

**Recent additions worth knowing:** SnapStart (Java, Python, .NET) for faster cold starts, billed init duration for all functions since August 2025, Lambda Managed Instances (functions on EC2 capacity for steady workloads), and durable functions for long-running, checkpointed workflows.

**Common triggers:** API Gateway or Function URLs (HTTP), SQS and Kinesis (streams), S3 events, EventBridge (schedules and events), DynamoDB Streams, and Step Functions.

**Operational practices:** structured JSON logging to CloudWatch, tracing with X-Ray or OpenTelemetry, a dead-letter queue or on-failure destination for failed asynchronous invocations, idempotent handlers (retries happen), and least-privilege IAM per function.

## Example

```python
import json, os, boto3

# Initialised once per execution environment, reused across invocations
table = boto3.resource("dynamodb").Table(os.environ["TABLE_NAME"])

def handler(event, context):
    failures = []
    for record in event["Records"]:                 # SQS batch
        try:
            body = json.loads(record["body"])
            table.put_item(Item={"id": body["id"], "payload": body})  # same id -> same item: idempotent
        except Exception:
            failures.append({"itemIdentifier": record["messageId"]})
    return {"batchItemFailures": failures}          # needs ReportBatchItemFailures on the trigger
```

## Interview tips

- Initialising clients outside the handler is the most common practical optimisation - mention it.
- Memory tuning affecting CPU (and therefore cost) surprises people; it is a strong detail.
- Idempotency, DLQs, and retry behaviour show you have run Lambda in production, not just deployed a demo.
- Quote the limits correctly (15 minutes, 10 GB memory, 6 MB sync / 1 MB async payload) and say what you do when you hit them: Step Functions or durable functions for long work, S3 references for large payloads, containers for steady heavy compute.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How Do You Optimize AWS Lambda Cold Starts Using SnapStart and Provisioned Concurrency?]] (`#735`): [How Do You Optimize AWS Lambda Cold Starts Using SnapStart and Provisioned Concurrency?](../aws-engineering/how-do-you-optimize-aws-lambda-cold-starts-using-snapstart-and-provisioned-concurrency.md)
- [[What is Cloud Run and when do you choose it?]] (`#211`): [What is Cloud Run and when do you choose it?](../gcp-engineering/what-is-cloud-run-and-when-do-you-choose-it.md)
- [[When do you choose App Service, Container Apps, or Azure Functions?]] (`#206`): [When do you choose App Service, Container Apps, or Azure Functions?](../azure-engineering/when-do-you-choose-app-service-container-apps-or-azure-functions.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Serverless Architecture](./README.md) · [All topics](../README.md)
