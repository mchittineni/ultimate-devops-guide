---
title: "What DevOps and SRE interview questions does JPMorgan ask?"
id: 343
category: "Interview Experience"
difficulty: "Advanced"
tags:
  - devops
  - interview-experience
  - interview-questions
  - jpmorgan
  - kubernetes
  - azure-engineering
  - aws-engineering
  - infrastructure-as-code
  - site-reliability-engineering
  - cicd
  - monitoring-and-logging
  - backup-and-disaster-recovery
---

# What DevOps and SRE interview questions does JPMorgan ask?

## Questions

### Round set 1 — application-plus-platform round

**Round 1 — Spring Boot, security, and AWS**

- **[Explain the project you are currently working on.](./how-do-you-explain-your-devops-project-in-an-interview.md)**
- **Which Spring Boot starters have you used?**
- **How have you implemented transaction management?**
- **How do you connect to two databases, and how do you guarantee rollback when an exception is thrown?**
- **[How do you manage code coverage in your project?](../cicd/how-do-you-integrate-sonarqube-and-quality-gates-into-a-pipeline.md)**
- **[How do you load test the application?](../performance-testing/how-do-you-load-test-safely-against-production.md)**
- **[How have you implemented security in your project?](../devsecops/what-does-a-devsecops-pipeline-look-like-end-to-end.md)**
- **Explain the Okta integration for identity and access management.**
- **[How do you secure internal communication between microservices?](../api-gateway-and-service-mesh/what-is-mutual-tls-mtls-and-how-does-a-service-mesh-automate-certificate-issuance-and-rotation.md)**
- **[How do you implement a retry mechanism for a failed API call?](../scalability-and-high-availability/what-is-the-thundering-herd-problem-and-how-do-jitter-and-exponential-backoff-prevent-it.md)**
- **[How do you implement blue-green deployment in your project?](../advanced-devops-cloud/what-is-blue-green-deployment.md)**
- **[How do you deploy an application to AWS?](../aws-engineering/how-do-you-build-a-ci-cd-pipeline-using-aws-codepipeline-codebuild-and-codedeploy.md)**
- **[What is serverless on AWS, and how are you using it?](../serverless-architecture/what-is-serverless-computing.md)**
- **[How would you handle the case where the payment succeeds but the order or shipping service fails?](../cloud-native-architecture/how-does-the-saga-pattern-manage-distributed-transactions-across-microservices-without-two-phase-commit-2pc.md)**
- **Using streams, build a map of duplicate colours and their counts from a list.**
- **Remove duplicates from that list of colours to produce a unique list.**
- **You have two candles and need to measure exactly 45 minutes. You may not cut or measure them.**

**Round 2 — cloud provisioning and messaging**

- **[How are you provisioning your AWS services?](../infrastructure-as-code/what-is-terraform.md)**
- **[How do you provision container-based services for microservice deployment?](../aws-engineering/how-do-you-run-a-service-on-amazon-ecs.md)**
- **Which database services did you provision alongside the application?**
- **[What is the primary difference between ECS and EKS?](../aws-engineering/what-is-the-difference-between-ecs-eks-and-fargate.md)**
- **[Where do you define autoscaling parameters?](../aws-engineering/how-do-you-configure-auto-scaling-group-policies-health-checks-and-instance-refresh.md)**
- **[What do you know about serverless architecture, and what is serverless deployment on AWS?](../serverless-architecture/what-is-serverless-computing.md)**
- **[How do you reduce cold starts in Lambda?](../serverless-architecture/what-are-serverless-cold-starts-and-how-do-runtime-selection-provisioned-concurrency-and-architecture-mitigate-them.md)**
- **[What is an HPA?](../kubernetes/how-do-you-autoscale-workloads-and-nodes-in-kubernetes.md)**
- **[What is a region and what is an availability zone?](../cloud-platforms/what-are-cloud-availability-zones-and-how-are-they-engineered-for-fault-independence.md)**
- **[How do you monitor the health of your microservices?](../site-reliability-engineering/what-are-the-four-golden-signals-of-monitoring-and-how-do-you-monitor-them-in-distributed-systems.md)**
- **How do you enable Spring Boot Actuator, and are its endpoints reachable without authentication?**
- **Have you worked with Kafka or another messaging service?**
- **Have you used serialisation or deserialisation frameworks, and where do you register the Avro schema you create?**
- **Have you used Java concurrency APIs, and how do you combine the responses of three separate API calls?**
- **[What is active-active, and how does active-passive differ from it?](../scalability-and-high-availability/what-are-the-differences-between-active-active-and-active-passive-multi-region-disaster-recovery-architectures.md)**
- **[Find all pairs in an array that sum to a specific number.](../scripting-and-automation/what-python-exercises-come-up-in-devops-interviews.md)**

**Manager round**

- **[Tell me about your previous experience, and any recently challenging tasks in your project.](./how-do-you-answer-tell-me-about-a-challenge-you-faced-in-a-devops-interview.md)**
- **How do you deal with high-pressure situations or several critical deadlines at once?**
- **If your lead or a team member is not technically strong or behaves poorly, how do you handle it and keep working as a team?**
- **What do you do in your free time or at weekends?**

### Round set 2 — Senior DevOps Engineer, Azure scenarios

- **[You deployed an application to AKS and it fails health checks intermittently. How do you debug that end to end?](../kubernetes/how-do-liveness-readiness-and-startup-probes-differ.md)**
- **[In a canary deployment to production, half the traffic returns 502 and the rest succeeds. Walk me through your troubleshooting.](../api-gateway-and-service-mesh/what-do-the-common-http-status-codes-mean-and-how-do-you-debug-a-502-503-or-504.md)**
- **[The CI/CD pipeline takes 40 minutes to deploy a small change. How would you optimise it?](../cicd/how-do-you-speed-up-a-slow-ci-cd-pipeline.md)**
- **[One Pod shows high CPU usage but the logs look clean. What do you do next?](../performance-testing/how-do-you-profile-cpu-memory-and-i-o-bottlenecks-in-production-with-ebpf-and-flame-graphs.md)**
- **[Design a highly available logging system for more than 100 microservices across three regions. Which tools and what architecture?](../monitoring-and-logging/how-do-you-design-a-logging-pipeline-that-stays-affordable-at-scale.md)**
- **[A production application works for internal users but returns 403 for external ones. How do you isolate that?](../api-gateway-and-service-mesh/what-do-the-common-http-status-codes-mean-and-how-do-you-debug-a-502-503-or-504.md)**
- **[How do you achieve secure, dynamic secret rotation in Azure DevOps pipelines?](../devsecops/how-do-you-rotate-secrets-without-downtime.md)**
- **[How would you use Azure Application Gateway with a WAF for a sensitive banking application?](../azure-engineering/how-do-you-choose-between-azure-load-balancer-application-gateway-and-front-door.md)**
- **[During an Azure deployment you get intermittent DNS resolution failures. What could cause that?](../kubernetes/how-do-you-debug-dns-resolution-failures-inside-a-kubernetes-cluster.md)**
- **[A user reports 10-second delays every 15 minutes on an application in AKS, with no code changes. How do you begin root cause analysis?](../cloud-native-architecture/how-do-you-troubleshoot-high-latency-in-a-microservices-architecture.md)**
- **Jenkins jobs fail randomly at the artefact upload step. Which layers would you check?**
- **[How would you set up automated rollback in Kubernetes for a failed deployment?](../kubernetes/how-do-you-perform-and-roll-back-a-rolling-update-in-kubernetes.md)**
- **[Design a cost-optimised architecture for an internal reporting application that runs nightly and retains logs for three years.](../cloud-cost-optimization/how-do-you-cut-a-cloud-bill-without-hurting-reliability.md)**
- **[How do you handle zero-downtime database migrations in a distributed application?](../database-management-in-devops/how-do-you-change-a-production-database-schema-without-downtime.md)**
- **[What is your approach to disaster recovery for stateful applications running in containers?](../container-orchestration-advanced/how-do-you-run-and-scale-a-stateful-application-on-kubernetes.md)**
- **[An Azure Function is being throttled. How do you detect that and fix it?](../serverless-architecture/how-do-you-monitor-and-debug-a-serverless-application.md)**
- **[Define a plan for blue-green deployment with rollback on Azure using Terraform and pipelines.](../advanced-devops-cloud/what-is-blue-green-deployment.md)**
- **[How would you monitor end-to-end SLA across the services in a payments pipeline?](../sla-management/how-do-you-calculate-composite-availability-across-dependencies.md)**
- **How do scaling strategies differ for compute-intensive versus I/O-intensive workloads on Azure?**
- **Your production pipeline is blocked on missing approvals and the stakeholders are unreachable. What do you do?**

### Round set 3 — DevOps/SRE (5 YOE)

- **What is your strongest area in DevOps and SRE, and which technologies do you want to focus on next?**
- **[Your application runs on EC2 instances in a public subnet. How would you migrate it to a private subnet with no downtime — the complete approach — and how would you roll back if it does not work?](../aws-engineering/how-does-a-private-subnet-reach-the-internet.md)**
- **[Two Pods cannot communicate. There are no errors in logs or events and both Pods look healthy. How do you troubleshoot and restore communication?](../kubernetes/how-do-kubernetes-networkpolicies-work-and-how-do-you-debug-one-that-blocks-traffic.md)**
- **[A Pod's liveness or readiness probe is failing. How do you troubleshoot it?](../kubernetes/how-do-liveness-readiness-and-startup-probes-differ.md)**
- **[Besides Actuator health-check endpoints, what other checks can Kubernetes probes perform?](../kubernetes/how-do-liveness-readiness-and-startup-probes-differ.md)**
- **[An application has a single replica and you perform a rolling restart. Will there be downtime? Explain the sequence of events during the Pod restart, step by step.](../kubernetes/how-do-you-perform-and-roll-back-a-rolling-update-in-kubernetes.md)**
- **[An application has two replicas. During a rollout the first Pod is replaced successfully, but the second enters `CrashLoopBackOff`. At that moment, does the load balancer route traffic to the new Pod, the old Pod, or both? Explain.](../kubernetes/how-do-you-perform-and-roll-back-a-rolling-update-in-kubernetes.md)**
- **[Just as you gate images on code quality and OWASP checks, what mechanisms in Terraform prevent insecure infrastructure changes — for example someone opening a security group to `0.0.0.0/0`?](../devsecops/how-do-you-scan-infrastructure-as-code-before-it-is-applied.md)**
- **[How would you handle Terraform state for a team? Answer all three parts: store the state securely, ensure only one person can modify it at a time, and ensure it cannot be tampered with.](../infrastructure-as-code/how-do-you-manage-terraform-state-safely-in-a-team.md)**
- **[You join a company where a large production estate was built by hand and the engineers who built it have left. How do you bring it under Terraform management? Walk me through the plan.](../infrastructure-as-code/how-do-you-import-existing-cloud-infrastructure-into-terraform.md)**
- **[Are you aware of the recent AWS and Azure outages? What were your takeaways?](../cloud-engineering/how-do-you-design-for-multi-region-resilience.md)**
- **[If an entire region goes down — and even a multi-cloud setup suffers outages — how do you guarantee your data is not lost? What backup and recovery strategies would you use?](../backup-and-disaster-recovery/what-is-the-3-2-1-backup-rule-and-how-is-it-modernized-for-cloud-and-ransomware-protection.md)**
- **[Which components or agents are typically installed alongside Prometheus, and what does each one do?](../monitoring-and-logging/how-does-prometheus-collect-metrics-and-what-components-sit-around-it.md)**
- **[In an EFK or ELK stack, what does each component do, how does the pipeline work overall, and how do filtering and indexing work inside Elasticsearch?](../monitoring-and-logging/how-do-the-elk-and-efk-stacks-fit-together.md)**
- **[Do you have any questions for me?](./what-questions-should-you-ask-your-interviewer.md)**

## Example

```text
JPMorgan — DevOps / SRE, three reported interviews (~79 questions)

  SET 1  App + platform (3 rounds)    37   Spring Boot, Okta, saga/payment
                                           failure, ECS vs EKS, Lambda cold
                                           starts, Avro registry, Java streams,
                                           two-candle puzzle, manager round
  SET 2  Senior DevOps, Azure         20   ALL SCENARIOS. AKS flaky health
                                           checks, canary 502s, 40-min pipeline,
                                           403 external only, 10s delay every
                                           15 min, blocked approvals
  SET 3  DevOps/SRE (5 YOE)           15   public->private migration + rollback,
                                           2 pods can't talk, 1-replica rolling
                                           restart, 2-replica rollout with
                                           CrashLoopBackOff, Terraform policy
                                           gates, manual estate -> Terraform

JPMORGAN'S SIGNATURE
  Set 2 contains no definitions at all — 20 out of 20 are "here is a broken
  production system, what do you do". This is the most scenario-heavy
  employer in the collection. Prepare diagnostic METHOD, not facts.
```

## Interview tips

- The two-replica rollout question has an exact answer and it is the best discriminator in set 3: traffic goes to **both the first new Pod and the remaining old Pod — never the crash-looping one**. The first new Pod passed readiness, so it is a Ready endpoint; the second new Pod in `CrashLoopBackOff` never passes its readiness probe, so its EndpointSlice entry stays not-ready and receives nothing. The rolling update stalls because `maxUnavailable` (0 by default at two replicas) will not let it terminate the remaining healthy old Pod, and after `progressDeadlineSeconds` the Deployment reports `ProgressDeadlineExceeded` rather than rolling back on its own. So you are serving a mix of old and new versions from two Ready Pods with the rollout stuck — which is exactly why both versions must be compatible during a rollout. Say "readiness gates endpoint membership" and the answer is complete. See [how liveness, readiness, and startup probes differ](../kubernetes/how-do-liveness-readiness-and-startup-probes-differ.md).
- The single-replica rolling restart is its companion question, and the answer is "it depends on the strategy, and with the defaults there should be none". With the default `RollingUpdate` (25% / 25%), one replica rounds to `maxUnavailable: 0` and `maxSurge: 1`, so a new Pod must become Ready before the old one is terminated. There _is_ downtime with `strategy: Recreate`, with `maxUnavailable: 1`, or with no readiness probe, because the new Pod receives traffic before the app is actually serving. Then give the sequence they asked for: the Deployment creates a new ReplicaSet, the Pod is scheduled, image pulled, init containers run, the container starts, the startup and readiness probes pass, the endpoint is added; then the old Pod is marked terminating, which removes it from endpoints and runs its `preStop` hook concurrently, `SIGTERM` is sent once `preStop` finishes, and after `terminationGracePeriodSeconds` it is `SIGKILL`ed. Mentioning that endpoint removal races with shutdown — kube-proxy and load balancers take a moment to stop sending traffic, which is why you add a short `preStop` sleep — is a senior-level detail.
- "Two Pods cannot communicate, no errors anywhere" is testing whether you know that a NetworkPolicy denies silently. That should be your first hypothesis: a default-deny policy drops packets with no log and no event. Then work through the rest — wrong Service name or namespace in the client's URL, a Service with an empty EndpointSlice because its selector does not match, the wrong port or `targetPort`, CoreDNS not resolving, or the CNI dataplane broken on one node. Say you would `exec` in and test with `curl` and `nslookup` to separate DNS from connectivity. See [network segmentation](../network-security/what-is-network-segmentation.md).
- The Terraform policy-gate question wants named mechanisms, and there are several: `terraform plan` output scanned by Checkov or Trivy (which absorbed tfsec) in CI with the job failing on a high-severity finding; OPA or Conftest policies evaluated against the plan JSON; Sentinel if you run HCP Terraform or Terraform Enterprise; resource-level guards such as `lifecycle { prevent_destroy }` and variable `validation` or `precondition` blocks; and service control policies denying the API call outright so even a successful apply fails. Say that scanning the _plan_ rather than the HCL is better because it evaluates the resolved values. See [scanning infrastructure as code before it is applied](../devsecops/how-do-you-scan-infrastructure-as-code-before-it-is-applied.md).
- The three-part state question deserves three explicit answers, because the interviewer says "give me answers for all 3": secure storage is a remote backend with encryption at rest via KMS, versioning, and tightly scoped IAM; single-writer is state locking — S3 native locking (`use_lockfile = true`, which replaces the now-deprecated DynamoDB lock table) or the backend's own lock; tamper-evidence is object versioning plus access logging on the bucket, CloudTrail on the key, and restricting write access to the CI role only so no human can modify state directly. Number them as you answer. See [managing Terraform state safely in a team](../infrastructure-as-code/how-do-you-manage-terraform-state-safely-in-a-team.md).
- Bringing an undocumented manual estate under Terraform is a plan question, so give phases: inventory everything first with Config, Resource Explorer, or `aws-nuke --dry-run`-style enumeration; pick one low-risk stack to start; use `import` blocks with `-generate-config-out` to scaffold HCL; iterate until `plan` is empty; then lock the console down so drift cannot reappear; and repeat stack by stack, never big-bang. Say explicitly that you would _not_ start with the production database. See [importing existing cloud infrastructure into Terraform](../infrastructure-as-code/how-do-you-import-existing-cloud-infrastructure-into-terraform.md).
- "Works internally, 403 externally" narrows fast if you say what 403 rules out: the request is reaching something that is deliberately refusing it, so it is not a routing or DNS failure. Candidates: a WAF rule or geo-restriction, an IP allowlist on the gateway, an internal-only DNS record resolving differently outside, missing authentication that internal users get via SSO, or a CDN or bucket policy. Say you would compare the two request paths header by header.
- The "10-second delay every 15 minutes" scenario is a periodicity clue and should be answered as one: something on a 15-minute cycle is doing work — a cron job or `CronJob`, a cache or token expiry and refresh, a metrics scrape or backup, garbage collection, log rotation, or a certificate or DNS TTL refresh. Say you would overlay the latency graph with deploy and job schedules to find the correlation before touching anything.
- For the canary 502 split, the fact that only _half_ fail is the signal: the canary version is the broken one. Check whether the canary Pods are actually Ready, whether the container listens on the port the Service expects, whether the new version needs a config or secret that was not created, and whether the gateway's timeout is shorter than the new version's startup. Say that this is exactly why canary analysis should compare canary against baseline and auto-abort. See [deployment strategies](../devops-tools-and-automation/what-are-deployment-strategies.md).
- The blocked-approvals question is a judgement test, not a technical one. Do not say you would bypass the gate. Say you would follow the documented escalation path to the delegated approver or on-call manager, and if it is a genuine production incident, invoke the break-glass emergency change procedure — which exists precisely for this, is logged, and gets reviewed afterwards. Then say you would raise the single-point-of-approval as a process risk after the fact. That answer wins in a bank.
- Zero-downtime database migrations should reach the expand-and-contract pattern: add the new column or table, deploy code that writes to both and reads from the old, backfill, switch reads to the new, then remove the old in a later release. Say that every migration must be backward compatible with the currently running version, because during a rollout both versions are live at once. See [continuous delivery versus continuous deployment](../cicd/what-is-the-difference-between-continuous-delivery-and-continuous-deployment.md).
- Prometheus companions: node-exporter for host metrics, kube-state-metrics for object state, cAdvisor via the kubelet for container metrics, Alertmanager for routing, application exporters, the Pushgateway for batch jobs, and Thanos or Mimir for long-term storage and global query. Say kube-state-metrics reports the desired state of objects while cAdvisor reports actual resource usage — people confuse the two. See [what Prometheus is](../monitoring-and-logging/what-is-prometheus.md).
- On the EFK question, cover collection (Fluentd or Fluent Bit as a DaemonSet), buffering, Elasticsearch for indexing and storage, Kibana for query, then filtering and indexing specifics: an inverted index for analysed text fields, `keyword` fields for exact matching and aggregation, filter context being cacheable and not scored, shards and replicas, and index lifecycle management moving data through tiers. See [what the ELK stack is](../monitoring-and-logging/what-is-elk-stack.md).
- The multi-region and multi-cloud data-loss question wants the 3-2-1 principle updated for cloud: multiple copies, across at least two providers or media, with one immutable and offline-equivalent copy — object lock or write-once storage so ransomware and accidental deletion cannot touch it — plus regular tested restores and a documented RPO. Say that replication is not backup, because a deletion replicates too. See [disaster recovery](../scalability-and-high-availability/what-is-disaster-recovery.md) and [designing for multi-region resilience](../cloud-engineering/how-do-you-design-for-multi-region-resilience.md).
- The payment-succeeds-but-shipping-fails question is a distributed transaction problem, so name the pattern: a saga with compensating transactions, or the outbox pattern with an idempotent consumer, rather than a two-phase commit across services. Say that the payment must be refundable by a compensating action and that every handler must be idempotent because retries will duplicate messages.
- Two candles measuring 45 minutes: light candle A at both ends and candle B at one end simultaneously. A burns out in 30 minutes; at that instant light B's second end, and B's remaining 30 minutes of material burns in 15. Total 45. Say the reasoning aloud — burning from both ends halves the time.
- Set 1 mixes application development into a DevOps interview, which is normal at JPMorgan. If Spring Boot, Java streams, and Kafka are outside your experience, say so cleanly and pivot to what you do own — but expect the platform half of the round to carry more weight for a DevOps title.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How do you perform and roll back a rolling update in Kubernetes?]] (`#410`): [How do you perform and roll back a rolling update in Kubernetes?](../kubernetes/how-do-you-perform-and-roll-back-a-rolling-update-in-kubernetes.md)
- [[How do you troubleshoot a Kubernetes Service that has no endpoints?]] (`#403`): [How do you troubleshoot a Kubernetes Service that has no endpoints?](../kubernetes/how-do-you-troubleshoot-a-kubernetes-service-that-has-no-endpoints.md)
- [[How do you run Terraform through a CI/CD pipeline?]] (`#466`): [How do you run Terraform through a CI/CD pipeline?](../infrastructure-as-code/how-do-you-run-terraform-through-a-ci-cd-pipeline.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Interview Experience](./README.md) · [All topics](../README.md)
