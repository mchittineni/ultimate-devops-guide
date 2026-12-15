---
title: "What is Function as a Service (FaaS)?"
id: 110
category: "Serverless Architecture"
difficulty: "Beginner"
tags:
  - devops
  - serverless-architecture
  - interview-questions
---

# What is Function as a Service (FaaS)?

**Short answer:** FaaS is the compute model at the heart of serverless: you deploy individual functions that the platform executes in response to events, scaling each independently and billing only for execution time.

## Detail

**How it differs from neighbouring models**

|                     | FaaS                | Serverless containers  | PaaS              | IaaS              |
| ------------------- | ------------------- | ---------------------- | ----------------- | ----------------- |
| Unit of deployment  | A function          | A container image      | An application    | A virtual machine |
| Scales to zero      | Yes                 | Usually                | Rarely            | No                |
| Billing granularity | Per ms of execution | Per request/CPU-second | Per instance-hour | Per instance-hour |
| Startup concern     | Cold start          | Cold start             | Warm              | Always on         |
| State               | Stateless           | Stateless              | Can be stateful   | Anything          |

**Implementations:** AWS Lambda, Azure Functions (the **Flex Consumption** plan is the current serverless plan - per-function scaling, configurable per-instance concurrency and instance memory, VNet integration, and optional always-ready instances; the older Linux Consumption plan retires on 30 September 2028), Cloud Run functions (formerly Google Cloud Functions), Cloudflare Workers (V8 isolates, near-zero cold start), and self-hosted options such as Knative and OpenFaaS on Kubernetes.

**Concurrency models differ.** Classic Lambda gives each execution environment one request at a time, so concurrency equals environments; Cloud Run and Azure Flex Consumption let one instance serve many concurrent requests, which cuts cold starts and cost for I/O-bound code but means your handler must be thread- or async-safe. Cloudflare Workers run many isolates inside one process.

**The programming model.** A function receives an event and a context, does one thing, and returns. It is stateless between invocations, subject to execution time and memory limits, and must tolerate being run concurrently many times over and being retried.

**Where FaaS fits best:** event processing (a file lands, a message arrives), scheduled jobs, webhook receivers, lightweight APIs with variable traffic, glue between managed services, and stream processing.

**Where it does not:** long-running computation, workloads needing persistent connections (though WebSocket support exists via gateways), consistently high throughput where reserved compute is cheaper, and applications with heavyweight runtimes where cold start dominates.

## Example

```javascript
// The FaaS programming model: an event in, a result out, no server code.
// Azure Functions (Node.js v4 programming model), HTTP-triggered.
const { app } = require("@azure/functions");

app.http("greet", {
  methods: ["GET"],
  authLevel: "function",
  handler: async (request, context) => {
    const name = request.query.get("name") ?? "world";
    context.log(`greeting ${name}`); // goes to the platform's logs
    return { status: 200, jsonBody: { message: `Hello, ${name}` } };
  },
});
```

## Interview tips

- Position FaaS as a subset of serverless - serverless also covers databases, queues, and containers.
- Cloudflare Workers' isolate model is a good example of how cold starts are being engineered away.
- Knative or OpenFaaS is the answer if asked about FaaS without vendor lock-in.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is Cloud Run and when do you choose it?]] (`#211`): [What is Cloud Run and when do you choose it?](../gcp-engineering/what-is-cloud-run-and-when-do-you-choose-it.md)
- [[When do you choose App Service, Container Apps, or Azure Functions?]] (`#206`): [When do you choose App Service, Container Apps, or Azure Functions?](../azure-engineering/when-do-you-choose-app-service-container-apps-or-azure-functions.md)
- [[What are the different types of cloud services?]] (`#25`): [What are the different types of cloud services?](../cloud-platforms/what-are-the-different-types-of-cloud-services.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Serverless Architecture](./README.md) · [All topics](../README.md)
