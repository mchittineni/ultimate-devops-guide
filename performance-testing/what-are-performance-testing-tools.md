---
title: "What are Performance Testing Tools?"
id: 73
category: "Performance Testing"
difficulty: "Beginner"
tags:
  - devops
  - performance-testing
  - interview-questions
---

# What are Performance Testing Tools?

**Short answer:** k6 and Gatling for modern code-first load testing, JMeter for broad protocol support, Locust for Python-based scripting, and Vegeta or wrk for quick HTTP benchmarks - plus APM tooling to see what the system did under load.

## Detail

| Tool                   | Language                        | Strengths                                                    | Watch out for                                                                  |
| ---------------------- | ------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| **k6**                 | JavaScript/TypeScript           | Modern, low resource use, CI-friendly, good thresholds       | Browser tests (built-in `k6/browser`) cost far more per VU than protocol tests |
| **Gatling**            | Java, Kotlin, Scala, JS/TS DSLs | Very efficient, excellent HTML reports, open-model injection | Some features (distributed runs, dashboards) are in the commercial edition     |
| **JMeter**             | GUI + XML                       | Mature, many protocols, huge plugin set                      | Heavy, resource-hungry, XML in Git is painful                                  |
| **Locust**             | Python                          | Easy to script complex logic, distributed                    | Python concurrency limits per worker                                           |
| **Artillery**          | YAML/JS                         | Simple YAML scenarios, serverless-friendly                   | Less powerful reporting                                                        |
| **wrk / Vegeta / hey** | CLI                             | Instant micro-benchmarks                                     | HTTP only, no scenario logic                                                   |

**Choosing:** prefer a code-first tool that lives in Git and runs in CI. k6 (Grafana Labs; 1.0 shipped in 2025 with stable APIs and native TypeScript support) is the common modern default for HTTP, gRPC, and WebSocket services, with the k6 Operator or Grafana Cloud k6 for distributed runs. Check how the tool models load, too: closed-model virtual users that wait for each response under-report latency when the system stalls (coordinated omission), so use arrival-rate executors or open injection profiles when measuring tail latency. JMeter still wins when you must test JDBC, JMS, or legacy protocols.

**Do not test in a vacuum.** Pair the load generator with server-side observability - Prometheus/Grafana, an APM (Datadog, New Relic, Dynatrace), database performance insights, and profilers. The load tool tells you _that_ p99 rose; the APM tells you _why_.

## Example

```javascript
// k6: thresholds turn a load test into a pass/fail gate
import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  stages: [
    { duration: "2m", target: 200 }, // ramp up
    { duration: "5m", target: 200 }, // steady state
    { duration: "2m", target: 0 }, // ramp down
  ],
  thresholds: {
    http_req_duration: ["p(95)<400", "p(99)<1000"],
    http_req_failed: ["rate<0.001"],
  },
};

export default function () {
  const res = http.get("https://api.example.com/products");
  check(res, { "status 200": (r) => r.status === 200 });
  sleep(Math.random() * 2); // think time
}
```

## Interview tips

- Thresholds as pass/fail criteria are what make a load test usable in a pipeline - show that in the example.
- Always mention pairing with server-side metrics and profiling.
- Note that distributed load generation is needed once one machine cannot produce the target load: k6 Operator on Kubernetes, Locust master/workers, JMeter remote engines, or a managed service (Grafana Cloud k6, Azure Load Testing, BlazeMeter).
- Know the load-model difference: closed-model virtual users versus open-model arrival rates (k6 `constant-arrival-rate`, Gatling `constantUsersPerSec`), and which one avoids coordinated omission.
- Pick by team and protocol, not fashion: k6/Gatling for code-first HTTP in CI, Locust when the team writes Python, JMeter for JDBC/JMS/legacy protocols.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What are Monitoring Tools?]] (`#132`): [What are Monitoring Tools?](../infrastructure-monitoring/what-are-monitoring-tools.md)
- [[What is Application Performance Monitoring?]] (`#134`): [What is Application Performance Monitoring?](../infrastructure-monitoring/what-is-application-performance-monitoring.md)
- [[What are the Three Pillars of Observability and where do their operational boundaries blur?]] (`#556`): [What are the Three Pillars of Observability and where do their operational boundaries blur?](../monitoring-and-logging/what-are-the-three-pillars-of-observability-and-where-do-their-operational-boundaries-blur.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Performance Testing](./README.md) · [All topics](../README.md)
