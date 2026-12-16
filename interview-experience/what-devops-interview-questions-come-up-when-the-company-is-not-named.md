---
title: "What DevOps interview questions come up when the company is not named?"
id: 366
category: "Interview Experience"
difficulty: "Advanced"
tags:
  - devops
  - interview-experience
  - interview-questions
  - unattributed
  - aws-engineering
  - kubernetes
  - infrastructure-as-code
  - docker
  - network-security
  - linux-administration
  - cicd
  - version-control
---

# What DevOps interview questions come up when the company is not named?

## Questions

Eight reported DevOps Engineer rounds whose submitters did not name the employer. Because the company is unknown, these are the closest thing in this collection to a general-market sample.

### Round 1 — L1 and L2 screening

**L1**

- **[In Git, explain the `push` and `pull` commands.](../version-control/what-is-the-difference-between-git-fetch-git-pull-and-git-clone.md)**
- **[What are Git tags used for?](../version-control/how-do-you-version-releases-with-git-tags-and-how-do-you-fix-a-tag-that-is-already-pushed.md)**
- **[What are the different types of branch in Git?](../version-control/what-is-git-branching-strategy.md)**
- **[How do you write an Ansible playbook, and which client requirements do you take into account?](../infrastructure-as-code/what-is-ansible.md)**
- **[In Python, what are lists and tuples and how do they differ?](../scripting-and-automation/what-do-you-use-python-for-as-a-devops-engineer.md)**
- **[In CloudWatch, what are log groups and log trails for?](../aws-engineering/what-is-the-difference-between-cloudwatch-cloudtrail-and-aws-config.md)**
- **[In Terraform, what do `init`, `plan`, and `apply` do?](../infrastructure-as-code/what-do-terraform-init-plan-apply-and-refresh-actually-do.md)**
- **[What happens if the Terraform state file is accidentally deleted?](../infrastructure-as-code/how-do-you-recover-a-lost-or-corrupted-terraform-state-file.md)**
- **[What is the purpose of an S3 bucket policy?](../aws-engineering/how-do-you-secure-and-manage-the-lifecycle-of-an-s3-bucket.md)**
- **[How do you manage the lifecycle of an S3 bucket?](../aws-engineering/how-do-you-secure-and-manage-the-lifecycle-of-an-s3-bucket.md)**
- **In Airflow, if a job fails, how do you debug it?**
- **[If you are facing performance problems on a server, how do you troubleshoot?](../linux-administration/how-do-you-debug-a-linux-performance-problem-from-first-principles.md)**

**L2**

- **[What are network ACLs and security groups, and how do they differ?](../aws-engineering/what-is-the-difference-between-a-security-group-and-a-network-acl.md)**
- **[Explain EC2 instances and how you handle multiple VPCs.](../aws-engineering/how-do-you-connect-many-vpcs-peering-transit-gateway-or-privatelink.md)**
- **[How do you configure RDS, and what factors do you weigh — size, requirements?](../aws-engineering/how-do-you-upgrade-scale-and-resize-an-rds-instance-without-downtime.md)**
- **How much data is in your RDS MySQL instance, and how many primaries and replicas are there?**
- **[How do you build a Grafana dashboard?](../monitoring-and-logging/what-is-grafana.md)**
- **[Which CI/CD pipelines are you familiar with, and what is the difference between declarative and scripted pipelines?](../cicd/what-is-the-difference-between-a-declarative-and-a-scripted-jenkins-pipeline.md)**
- **[In Kubernetes, if a Pod is `Pending`, how do you troubleshoot it?](../kubernetes/how-do-you-troubleshoot-a-pod-stuck-in-pending-or-crashloopbackoff.md)**
- **If Docker containers are consuming too much disk space, how do you fix it?**
- **[In Linux, how do you attach and detach a filesystem?](../linux-administration/how-do-you-manage-disks-filesystems-and-lvm-on-linux.md)**
- **[How do you print the last 15 lines of a file?](../linux-administration/how-do-you-analyse-logs-and-text-files-with-grep-awk-and-sed.md)**
- **[How do you enable passwordless authentication between two servers?](../linux-administration/how-do-you-troubleshoot-ssh-failures-high-cpu-and-disk-space-on-linux-servers.md)**

### Round 2 — AWS and Kubernetes with live writing

- **[What is your organisation's current CI/CD process and toolchain?](../cicd/what-is-ci-cd-pipeline.md)**
- **[How comfortable are you with AWS — rate yourself out of five.](../aws-engineering/what-are-the-core-aws-services-a-devops-engineer-uses-daily.md)**
- **[Questions on IAM, Fargate, EC2, and Lambda.](../serverless-architecture/what-is-the-difference-between-aws-lambda-fargate-and-ec2-compute-models.md)**
- **[Write a Lambda function.](../serverless-architecture/what-is-aws-lambda.md)**
- **[Explain the Kubernetes architecture and walk me through the workflow.](../kubernetes/what-are-the-main-components-of-kubernetes-architecture.md)**
- **Write Terraform to provision an EC2 instance in a public subnet inside a VPC.**
- **[Are you using a Dockerfile, and do you build it with CodeBuild?](../aws-engineering/how-do-you-build-a-ci-cd-pipeline-using-aws-codepipeline-codebuild-and-codedeploy.md)**
- **[How many containers can run in a Pod? How many did you run, and give a use case for running four or five in one Pod.](../kubernetes/what-are-init-containers-and-sidecar-containers-in-kubernetes.md)**
- **[Did you configure Prometheus and Grafana?](../monitoring-and-logging/how-does-prometheus-collect-metrics-and-what-components-sit-around-it.md)**
- **[What security measures and tools did you put in your CI/CD pipeline?](../devsecops/what-does-a-devsecops-pipeline-look-like-end-to-end.md)**
- **[Questions on RBAC.](../kubernetes/how-does-rbac-work-in-kubernetes.md)**

### Round 3 — networking, DNS, and failure modes

- **[How many NAT gateways do you need for two public and two private subnets in a single VPC — minimum and maximum?](../aws-engineering/how-does-a-private-subnet-reach-the-internet.md)**
- **[Explain TTL in DNS — how it works, when you use it, and the flow.](../cloud-engineering/how-do-you-manage-dns-and-global-traffic-routing.md)**
- **[How does weighted routing work in a load balancer?](../cloud-engineering/how-do-you-manage-dns-and-global-traffic-routing.md)**
- **[How is Docker operable on a Linux machine? Explain the Docker architecture components.](../docker/explain-docker-architecture.md)**
- **[There is one control-plane node and three workers. If the control plane fails, do the Pods keep running or crash?](../kubernetes/what-happens-when-a-kubernetes-control-plane-node-or-etcd-fails.md)**
- **[etcd is a key-value store — can you write to it manually?](../kubernetes/what-happens-when-a-kubernetes-control-plane-node-or-etcd-fails.md)**
- **[How do you roll back a failed deployment in Docker and in Kubernetes?](../kubernetes/how-do-you-perform-and-roll-back-a-rolling-update-in-kubernetes.md)**
- **[How does SSL work — with Certbot, Let's Encrypt, and AWS? Explain the flow.](../network-security/how-do-you-manage-tls-certificates-in-production.md)**
- **[What are the top five infrastructure attacks, and how do you mitigate them?](../network-security/how-do-you-protect-a-public-web-application-against-the-owasp-top-10-and-ddos.md)**
- **[If the state file is lost, what do you do — with a backup, and without one?](../infrastructure-as-code/how-do-you-recover-a-lost-or-corrupted-terraform-state-file.md)**
- **[What does load average mean in Linux, how is it calculated, and in what format is it reported?](../linux-administration/how-do-you-debug-a-linux-performance-problem-from-first-principles.md)**
- **[One of your worker nodes is not joining the cluster. How do you debug it?](../kubernetes/how-do-you-troubleshoot-a-kubernetes-node-that-is-notready.md)**
  The submitter also noted further scenario questions on load balancers, Route 53, and EKS plus database automation and administration.

### Round 4 — security, Terraform, and Kubernetes scheduling

**Security and access**

- **[How do you ensure the best possible security for a highly available three-tier architecture?](../cloud-native-architecture/how-do-you-design-a-secure-highly-available-three-tier-architecture.md)**
- **[What is the difference between security groups and NACLs, and where do you use firewalls, security groups, and NACLs?](../aws-engineering/what-is-the-difference-between-a-security-group-and-a-network-acl.md)**
- **[Can you block traffic on a specific port using a security group?](../aws-engineering/what-is-the-difference-between-a-security-group-and-a-network-acl.md)**
- **[What is VPC peering?](../aws-engineering/how-do-you-connect-many-vpcs-peering-transit-gateway-or-privatelink.md)**
- **[How do you scan for vulnerabilities specifically on AWS instances?](../configuration-management/how-do-you-patch-hundreds-of-servers-safely.md)**
- **[What is the difference between IAM users and roles?](../aws-engineering/how-does-aws-iam-evaluate-a-request.md)**
- **[How do you connect to private instances when SSH is not working?](../aws-engineering/how-do-you-access-an-instance-in-a-private-subnet-without-ssh-keys-or-a-bastion-host.md)**
- **What password security practices does your organisation use?**
- **[Which security parameters must you consider when creating a production EC2 instance, and how do you protect the data on it?](../aws-engineering/what-baseline-security-controls-would-you-apply-to-an-aws-account-on-a-tight-budget.md)**
- **[How do you connect from AWS to on-premises servers, and what is Transit Gateway for?](../cloud-engineering/how-do-you-connect-an-on-premises-network-to-the-cloud.md)**
- **[New members are joining your DevOps team. How do you give them AWS access, and what is the console login behaviour?](../aws-engineering/how-do-you-authenticate-to-aws-without-long-lived-access-keys.md)**

**Terraform**

- **[What provisioners does Terraform have, and what are their use cases?](../infrastructure-as-code/what-are-terraform-provisioners-and-when-should-you-avoid-them.md)**
- **[You have an EC2 instance A and want to create instance B without destroying A. How do you do that?](../infrastructure-as-code/how-do-you-stop-terraform-from-destroying-or-recreating-a-resource.md)**
- **[You created an EC2 instance with Terraform. There is no state backup — not remote, not local. What happens when you apply?](../infrastructure-as-code/how-do-you-recover-a-lost-or-corrupted-terraform-state-file.md)**
- **[If you put a command in a `null_resource` and it should run every time, what is the behaviour?](../infrastructure-as-code/what-are-terraform-provisioners-and-when-should-you-avoid-them.md)**
- **[What is a map of objects in Terraform — write an example.](../infrastructure-as-code/what-is-the-difference-between-count-and-for-each-in-terraform.md)**

**Kubernetes**

- **[You have three nodes — small, medium, and large — and want only the data load to go to the large one. How?](../kubernetes/how-do-you-control-which-node-a-pod-runs-on.md)**
- **[When Pods are deployed they should land on the large and medium nodes but never the small one. How do you configure that?](../kubernetes/how-do-you-control-which-node-a-pod-runs-on.md)**
- **[What does this error mean and how do you debug it: `0/5 nodes are available: insufficient memory`?](../kubernetes/how-do-you-troubleshoot-a-pod-stuck-in-pending-or-crashloopbackoff.md)**
- **[What is the difference between scaling and autoscaling in Kubernetes?](../kubernetes/how-do-you-autoscale-workloads-and-nodes-in-kubernetes.md)**
- **[If you do not specify `targetPort` in a Service, what happens?](../kubernetes/how-do-you-troubleshoot-a-kubernetes-service-that-has-no-endpoints.md)**
- **[What are the different types of Secret in Kubernetes?](../kubernetes/what-is-the-difference-between-a-configmap-and-a-secret-in-kubernetes.md)**
- **[An Ingress object is not routing traffic into the cluster. What are the reasons and how do you troubleshoot?](../kubernetes/how-do-you-debug-a-kubernetes-ingress-that-is-not-routing-traffic.md)**
- **[You created a Service that is not mapped to a Deployment. What could be wrong and how do you debug it?](../kubernetes/how-do-you-troubleshoot-a-kubernetes-service-that-has-no-endpoints.md)**
- **[What are the different ways to specify probes?](../kubernetes/how-do-liveness-readiness-and-startup-probes-differ.md)**
- **[If you set `restartPolicy: Never`, what happens?](../kubernetes/how-do-you-troubleshoot-a-kubernetes-job-or-cronjob-that-never-completes.md)**
- **[What is an init container and why do you need one?](../kubernetes/what-are-init-containers-and-sidecar-containers-in-kubernetes.md)**
- **[What is the difference between EKS, ECS, and Fargate?](../aws-engineering/what-is-the-difference-between-ecs-eks-and-fargate.md)**
- **[What is the difference between an EBS-backed and a non-EBS-backed instance?](../aws-engineering/how-do-you-choose-between-ebs-efs-and-s3.md)**

**Git**

- **[What is the difference between `git push --force-with-lease` and `--force`?](../version-control/what-is-the-difference-between-git-merge-rebase-and-cherry-pick.md)**
- **[How do you delete the last two commits?](../version-control/how-do-you-undo-changes-in-git-safely.md)**

### Round 5 — design and scripting

- **[What happens if the firewall between the Kubernetes control plane and a worker node breaks? Do existing deployments keep working, are new ones affected, and how do you communicate that?](../kubernetes/what-happens-when-a-kubernetes-control-plane-node-or-etcd-fails.md)**
- **[How do you use Secrets in Kubernetes, and what encryption do you use?](../kubernetes/what-is-the-difference-between-a-configmap-and-a-secret-in-kubernetes.md)**
- **[How does a GSLB — global server load balancer — work?](../cloud-engineering/how-do-you-manage-dns-and-global-traffic-routing.md)**
- **[What are SLI, SLO, and SLA?](../site-reliability-engineering/what-is-the-difference-between-sli-slo-sla-and-error-budgets-in-sre-practice.md)**
- **How do you create extensions or plugins in Grafana?**
- **[How was your ELK setup built, and which agents collect the data?](../monitoring-and-logging/how-do-the-elk-and-efk-stacks-fit-together.md)**
- **[Give one scenario where you did a root cause analysis on Linux.](../linux-administration/how-do-you-debug-a-linux-performance-problem-from-first-principles.md)**
- **You have JSON data. How would you ingest and collect it in key format?**
- **[Design the Istio setup for your Kubernetes cluster.](../container-orchestration-advanced/what-is-istio.md)**
- **[How do you create and set up an EventBridge rule via Terraform?](../serverless-architecture/what-are-event-driven-architectures-with-eventbridge-sqs-and-sns-and-how-do-they-decouple-serverless-systems.md)**
- **[What is the command to add an annotation and a label to an existing Pod?](../kubernetes/what-are-labels-and-selectors-in-kubernetes-and-where-are-they-used.md)**
- **[Design a Kubernetes cluster with Ingress.](../kubernetes/how-do-you-expose-an-application-running-in-kubernetes-to-the-outside-world.md)**
- **[A sudden traffic surge makes a web application unresponsive. What steps do you take to mitigate it?](../scalability-and-high-availability/why-did-your-autoscaling-not-kick-in-during-a-traffic-spike.md)**
- **[Write the manifest for a Pod deployment with a replica count of three running the Apache httpd image.](../kubernetes/what-is-the-difference-between-a-deployment-and-a-replicaset-in-kubernetes.md)**
- **[How do you reduce the size of a Dockerfile?](../docker/how-do-you-reduce-docker-image-size-and-build-time.md)**
- **[Write a shell script that finds and deletes all files in a directory older than 30 days.](../scripting-and-automation/what-bash-scripting-exercises-come-up-in-devops-interviews.md)**
- **[Write a script that monitors disk usage and, if it exceeds 80%, logs the details to a file and sends an alert email.](../scripting-and-automation/what-bash-scripting-exercises-come-up-in-devops-interviews.md)**
- **[Write a script that renames every `.txt` file in a directory by appending the current date to the filename.](../scripting-and-automation/what-bash-scripting-exercises-come-up-in-devops-interviews.md)**

### Round 6 — Azure-flavoured Kubernetes and Terraform

- **[What is the difference between an NSG and a firewall?](../azure-engineering/how-do-you-design-an-azure-virtual-network.md)**
- **[What is the difference between `COPY` and `ADD` in a Dockerfile?](../docker/what-is-the-difference-between-the-copy-and-add-instructions-in-a-dockerfile.md)**
- **[What is the difference between `ENTRYPOINT` and `CMD`?](../docker/what-is-the-difference-between-cmd-and-entrypoint-in-a-dockerfile.md)**
- **[What are taints and tolerations?](../kubernetes/how-do-you-control-which-node-a-pod-runs-on.md)**
- **[What is a StatefulSet?](../container-orchestration-advanced/what-are-statefulsets-in-kubernetes.md)**
- **[Explain the Kubernetes architecture.](../kubernetes/what-are-the-main-components-of-kubernetes-architecture.md)**
- **[What is a Pod, what are the Service types, and what are namespaces?](../kubernetes/what-is-the-difference-between-service-types-clusterip-nodeport-loadbalancer-and-externalname.md)**
- **[Give a use case for NodePort and for ClusterIP.](../kubernetes/what-is-the-difference-between-service-types-clusterip-nodeport-loadbalancer-and-externalname.md)**
- **[What is a PodDisruptionBudget?](../kubernetes/what-is-a-poddisruptionbudget-and-when-do-you-need-one.md)**
- **[What is the difference between a PV and a PVC?](../kubernetes/how-does-persistent-storage-work-in-kubernetes.md)**
- **[Why do the kubelet and kube-proxy exist?](../kubernetes/what-are-the-main-components-of-kubernetes-architecture.md)**
- **[Explain a GitHub Actions workflow file.](../cicd/how-do-you-write-an-efficient-and-secure-github-actions-workflow.md)**
- **[Can you connect two VMs that are in different virtual networks?](../azure-engineering/how-do-you-design-an-azure-virtual-network.md)**
- **[What are private endpoints, and what is ExpressRoute in Azure?](../azure-engineering/how-do-you-design-an-azure-virtual-network.md)**
- **[What is the Terraform state file, and what is the lock file?](../infrastructure-as-code/how-do-you-manage-terraform-state-safely-in-a-team.md)**
- **How do you build an image and push it to ACR, and how do you reference an existing image in a YAML file to deploy a Pod?**

### Round 7 — breadth plus live authoring

- **[What is your organisation's current CI/CD process and toolchain?](../cicd/what-is-ci-cd-pipeline.md)**
- **What do you know about CyberArk, and how are you consuming it in your pipeline?**
- **[Which scripting language do you know, and how confident are you in it?](../scripting-and-automation/when-do-you-use-bash-and-when-do-you-use-python.md)**
- **[Which AWS services have you used?](../aws-engineering/what-are-the-core-aws-services-a-devops-engineer-uses-daily.md)**
- **[If you had to design infrastructure for high scalability, how would you do it?](../cloud-native-architecture/how-do-you-design-a-secure-highly-available-three-tier-architecture.md)**
- **[What are NACLs, security groups, and a NAT gateway?](../aws-engineering/what-is-the-difference-between-a-security-group-and-a-network-acl.md)**
- **[Explain the Kubernetes architecture, and the difference between a ReplicaSet and a Deployment.](../kubernetes/what-is-the-difference-between-a-deployment-and-a-replicaset-in-kubernetes.md)**
- **Questions on Ansible and Terraform, and on ConfigMaps, PVs, and PVCs.**
- **[Write a Deployment manifest.](../kubernetes/what-is-the-difference-between-a-deployment-and-a-replicaset-in-kubernetes.md)**
- **[Write a Dockerfile, and explain multi-stage Dockerfiles.](../docker/how-does-docker-multi-stage-building-optimize-container-security-and-image-size.md)**
- **[Which type of `Jenkinsfile` are you using? Write one.](../cicd/what-is-the-difference-between-a-declarative-and-a-scripted-jenkins-pipeline.md)**
- **[What is the toughest situation you have faced implementing something, and what did you learn?](./how-do-you-answer-tell-me-about-a-challenge-you-faced-in-a-devops-interview.md)**
- **[Have you handled debugging or troubleshooting in Kubernetes?](../kubernetes/how-do-you-troubleshoot-a-pod-stuck-in-pending-or-crashloopbackoff.md)**
- **[Questions on Prometheus and Grafana, and on Fargate.](../monitoring-and-logging/how-does-prometheus-collect-metrics-and-what-components-sit-around-it.md)**
- **[What are Lambda functions, have you used any, and what did you achieve with them?](../serverless-architecture/what-is-aws-lambda.md)**

### Round 8 — Jenkins, Terraform, and cross-account access

- **[Write Terraform to create multiple S3 buckets.](../infrastructure-as-code/what-is-the-difference-between-count-and-for-each-in-terraform.md)**
- **[How did you manage the state file, and how do you handle state file conflicts?](../infrastructure-as-code/how-do-you-manage-terraform-state-safely-in-a-team.md)**
- **[What did you do with Jenkins, and how do you integrate SonarQube with the Jenkins server?](../cicd/how-do-you-integrate-sonarqube-and-quality-gates-into-a-pipeline.md)**
- **How were you authenticating Jenkins to push a Docker image to the registry?**
- **[Which deployment strategy do you follow, and how do you implement blue-green?](../advanced-devops-cloud/what-is-blue-green-deployment.md)**
- **[Do you know what an HPA is?](../kubernetes/how-do-you-autoscale-workloads-and-nodes-in-kubernetes.md)**
- **[You deploy an application, find an issue, and want to roll back to a particular version in Kubernetes. What is the command?](../kubernetes/how-do-you-perform-and-roll-back-a-rolling-update-in-kubernetes.md)**
- **[What is a StatefulSet?](../container-orchestration-advanced/what-are-statefulsets-in-kubernetes.md)**
- **[How many types of IAM policy are there?](../aws-engineering/how-does-aws-iam-evaluate-a-request.md)**
- **[What is the difference between S3 bucket policies and ACLs?](../aws-engineering/how-do-you-secure-and-manage-the-lifecycle-of-an-s3-bucket.md)**
- **[What is dynamic autoscaling?](../scalability-and-high-availability/what-is-auto-scaling.md)**
- **[What is the difference between security groups and NACLs?](../aws-engineering/what-is-the-difference-between-a-security-group-and-a-network-acl.md)**
- **[Two AWS accounts in one organisation: account A has an EC2 instance, account B holds some tokens. The instance needs to read those tokens. How do you achieve that?](../aws-engineering/how-do-you-authenticate-to-aws-without-long-lived-access-keys.md)**

## Example

```text
Unattributed DevOps rounds 1-8 — 194 questions

  ROUND 1  L1 + L2 screening            23   Git, Ansible, Python, CloudWatch,
                                             Terraform basics, S3, Airflow,
                                             then NACL/RDS/Grafana/K8s/Linux
  ROUND 2  AWS + K8s, live writing      11   write a Lambda, write Terraform
                                             for EC2 in a public subnet,
                                             containers per Pod use case
  ROUND 3  Networking + failure modes   12   NAT gateway count, DNS TTL,
                                             control plane fails, write to etcd,
                                             top 5 infra attacks, load average
  ROUND 4  Security + TF + scheduling   34   the largest single round: SG vs
                                             NACL, no-state-file apply,
                                             null_resource, node targeting,
                                             insufficient memory, --force-with-lease
  ROUND 5  Design + scripting           18   firewall break between planes,
                                             GSLB, Istio design, traffic surge,
                                             three shell scripts
  ROUND 6  Azure-flavoured              21   NSG vs Firewall, ExpressRoute,
                                             private endpoints, ACR, PDB, PV/PVC
  ROUND 7  Breadth + authoring          15   CyberArk, design for scalability,
                                             write Deployment + Dockerfile +
                                             Jenkinsfile
  ROUND 8  Jenkins + cross-account      13   state conflicts, Sonar in Jenkins,
                                             registry auth, rollback command,
                                             cross-account token access

WHAT AN UNATTRIBUTED SAMPLE TELLS YOU
  Security groups versus NACLs appears in FOUR of eight rounds. Kubernetes
  architecture in four. Terraform state loss in three. Those three topics are
  the closest thing to a guaranteed question in the general market.
```

## Interview tips

- The NAT gateway count question has an exact answer: the **minimum is one** — a single NAT gateway in one public subnet can serve both private subnets, and it is the cheapest option. The **maximum you would sensibly build is two**, one per availability zone, because a NAT gateway is zonal: if its zone fails, private subnets routed through it lose egress. So the real answer is "one for cost, two for availability, and the deciding factor is whether you can tolerate losing egress in one zone" — plus the detail that cross-zone NAT traffic is charged, which is the other reason to run one per zone. See [designing a production-ready VPC](../aws-engineering/how-do-you-design-a-production-ready-vpc-on-aws.md).
- "Can a security group block a specific port?" is a trick and the answer is **no**. Security groups are allow-only — there is no `deny` rule — so you cannot block one port while allowing everything else. To deny a specific port or a hostile source range you need a NACL, which is stateless and supports explicit deny. That contrast is exactly why both exist, and it also answers the "where do you use firewalls, SGs, and NACLs" question in the same round. See [network segmentation](../network-security/what-is-network-segmentation.md).
- "Control plane fails — do Pods crash?" has a precise answer that many candidates get wrong: existing Pods **keep running and keep serving traffic**, because the kubelet on each node continues managing its containers independently. What you lose is the control plane's functions — no new scheduling, no `kubectl`, no controller-driven self-healing, no rescheduling if a node dies, no scaling. The kubelet still restarts a crashed container locally according to its `restartPolicy`, but nothing can replace a Pod that is deleted or evicted. So a control-plane outage is invisible to users until something else breaks. Say both halves. See [main components of Kubernetes architecture](../kubernetes/what-are-the-main-components-of-kubernetes-architecture.md).
- "Can you write to etcd manually?" — technically yes with `etcdctl`, and you must not. The API server owns the schema, performs validation, admission, and defaulting, and maintains resource versions and watch semantics; writing directly bypasses all of it and can corrupt the cluster in ways that are very hard to diagnose. Say "physically possible, operationally forbidden, and the API server is the only supported writer".
- `--force-with-lease` versus `--force` is a genuinely important distinction: `--force` overwrites the remote branch unconditionally and will silently destroy commits a colleague pushed after your last fetch; `--force-with-lease` refuses unless the remote is exactly where you last saw it. Say that `--force-with-lease` is the only force-push you should ever type. Pair it with deleting the last two commits — `git reset --hard HEAD~2` locally, or `git revert` if the commits are already shared, since rewriting published history is the thing that causes the problem in the first place. See [recovering from a bad Git history rewrite](../version-control/how-do-you-recover-from-a-bad-git-history-rewrite.md) and [undoing changes in Git safely](../version-control/how-do-you-undo-changes-in-git-safely.md).
- The apply-with-no-state-file question appears in rounds 3 and 4 and needs the honest answer: Terraform has no record of the resource, so `plan` proposes creating it and `apply` will build a **duplicate** alongside the one already running — it will not adopt or destroy the original. Recovery is to import the existing resources until `plan` is empty. Say that the infrastructure is fine and only Terraform's knowledge is gone, and that this is precisely why remote state with versioning is non-negotiable. See [recovering a lost or corrupted Terraform state file](../infrastructure-as-code/how-do-you-recover-a-lost-or-corrupted-terraform-state-file.md).
- The "create B without destroying A" question is asking about `create_before_destroy` and about _not_ accidentally replacing A. If A and B are separate resources, use `for_each` over a map so each is keyed independently and adding B does not touch A — whereas increasing `count` and reordering a list re-indexes and can destroy the wrong instance. That link between `count` re-indexing and accidental destruction is the real answer.
- `null_resource` with a command that should run every time: without a `triggers` value that changes, it runs **once** and never again, because Terraform considers it unchanged. To force it every apply you need a trigger that always differs — historically `timestamp()` — and the honest answer is that if you need something to run on every apply, Terraform is the wrong tool, because it is a convergence engine and not a task runner. Mention that `null_resource` is superseded by `terraform_data`.
- `0/5 nodes are available: insufficient memory` means the scheduler summed the Pod's memory **requests** against each node's _allocatable_ memory and none had room. Debug it with `kubectl describe node` to compare allocated requests against allocatable, then decide: lower the request if it was inflated, add nodes or let the Cluster Autoscaler do it, or evict lower-priority workloads. Say that allocatable is less than the node's nominal capacity because of kubelet and system reservations, and that scheduling uses requests rather than actual usage. See [autoscaling workloads and nodes](../kubernetes/how-do-you-autoscale-workloads-and-nodes-in-kubernetes.md).
- The two node-targeting questions are a pair with different mechanisms. To send only the data workload to the large node, label the node and use `nodeSelector` or node affinity on that workload — and if you want to _reserve_ the node so nothing else lands there, taint it and add a matching toleration. To exclude the small node, use node affinity with `NotIn` against a size label, which is the expressive form `nodeSelector` cannot provide. Naming affinity's `NotIn` operator is what distinguishes the second answer from the first. See [controlling which node a Pod runs on](../kubernetes/how-do-you-control-which-node-a-pod-runs-on.md).
- Omitting `targetPort` in a Service is a small precise fact: it defaults to the same value as `port`. So a Service with `port: 8080` and no `targetPort` sends traffic to container port 8080 — which silently fails if the container actually listens on 80. Say that this is a common cause of a Service with healthy endpoints that still returns connection refused.
- `restartPolicy: Never` means the kubelet will not restart a container that exits, so the Pod goes to `Succeeded` or `Failed` and stays there. Add the context that makes it useful: `Never` and `OnFailure` are for Jobs and batch work, while `Always` is the only valid value for a Deployment — which is why you cannot set `Never` on a long-running service.
- The cross-account token question in round 8 is answered with role assumption, and the resource-policy half is what people forget: create a role in account B whose trust policy names account A (or the specific role), attach a policy allowing `secretsmanager:GetSecretValue`, give the EC2 instance in A an instance profile permitted to `sts:AssumeRole` into it, and — if the secret is KMS-encrypted with a customer-managed key — grant `kms:Decrypt` in the key policy too. The KMS key policy is the step that most often blocks this in practice. See [how AWS IAM evaluates a request](../aws-engineering/how-does-aws-iam-evaluate-a-request.md) and [structuring a multi-account AWS organisation](../aws-engineering/how-do-you-structure-a-multi-account-aws-organisation.md).
- Load average is asked with three parts, so answer all three: it is the exponentially-damped average number of processes in a runnable _or uninterruptible_ state, reported as three numbers over 1, 5, and 15 minutes, and it must be read relative to core count — 4.0 on a four-core machine is fully loaded, on sixteen cores it is quiet. The detail that earns the point is that Linux includes processes blocked on I/O in the D state, so a high load average can mean disk contention rather than CPU saturation. See [debugging a Linux performance problem from first principles](../linux-administration/how-do-you-debug-a-linux-performance-problem-from-first-principles.md).
- Containers consuming disk is answered with the layers: `docker system df` to see where it went, then `docker system prune -a --volumes` with a warning that it deletes unused volumes, plus log driver limits (`max-size`, `max-file`) because the default `json-file` driver grows without bound, and a check of whether it is actually the overlay filesystem, images, or logs. In Kubernetes the equivalent is the kubelet's image garbage collection thresholds, and `DiskPressure` evictions are the symptom.
- The firewall-break-between-planes question in round 5 is the control-plane question in different clothing, plus a communication element. Existing workloads keep serving; the node goes `NotReady` after the monitor grace period, its Pods are eventually marked for eviction and rescheduled elsewhere, and `kubectl logs` and `exec` to that node stop working because they go through the kubelet. On the communication half, say you would state user impact rather than component status, give a cadence, and be explicit that no user-facing outage has occurred yet — which is the accurate and reassuring message.
- Round 5's three scripts are all one-liners wrapped in safety. Files older than 30 days: `find /path -type f -mtime +30 -delete`, with `-xdev` and a `${DIR:?}` guard so an unset variable cannot expand to `/`. Disk usage above 80%: parse `df -P` with `awk`, log to a file, and send via a webhook rather than SMTP — and say a Prometheus alert on node-exporter is the better production answer. Renaming `.txt` files with a date: loop with parameter expansion `mv "$f" "${f%.txt}-$(date +%F).txt"`, quoting to survive spaces in filenames. See [writing a production-grade Bash script](../scripting-and-automation/how-do-you-write-a-production-grade-bash-script.md).
- GSLB should be explained as DNS-or-anycast-based global traffic distribution: health-checked endpoints in multiple regions, with clients steered by latency, geography, or weight — Route 53 with health checks, or Global Accelerator for anycast IPs that fail over faster than DNS because they are not subject to client-side caching. Say why the DNS approach is slower to fail over: resolvers and browsers cache beyond the TTL. See [managing DNS and global traffic routing](../cloud-engineering/how-do-you-manage-dns-and-global-traffic-routing.md).
- IAM users versus roles, and the new-team-member question, are the same answer: users are long-lived identities with passwords and access keys; roles are assumable identities that vend temporary credentials. For onboarding, say you would not create IAM users at all — federate through IAM Identity Center with permission sets, MFA enforced, so console login goes through SSO and no static key exists. See [least-privilege identity in the cloud](../cloud-engineering/how-do-you-design-least-privilege-identity-in-the-cloud.md).
- For "top 5 infrastructure attacks", pick five with a mitigation each rather than listing threat names: credential compromise and privilege escalation (short-lived federated credentials, MFA, least privilege), exposed storage or management ports (Block Public Access, no `0.0.0.0/0` on 22 or 3389, private subnets), unpatched vulnerabilities and supply-chain compromise (scanning, image signing, immutable rebuilds), DDoS and application-layer abuse (WAF, rate limiting, Shield), and misconfiguration drift (IaC scanning, Config rules, guardrails via SCPs). See [designing defence in depth for a cloud network](../network-security/how-do-you-design-defence-in-depth-for-a-cloud-network.md).
- The multi-container Pod use case question wants a real answer, not a number. Say containers in a Pod share the network namespace and volumes, so legitimate multi-container patterns are a sidecar proxy, a log shipper, a config or secret refresher, and an init container for setup — and that four or five containers in one Pod is usually a design smell unless there is a genuine tight coupling, because they scale and fail together. Naming that as a smell is the better answer. See [what a Pod is](../kubernetes/what-is-a-pod-in-kubernetes.md).

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What happens when a Kubernetes control-plane node or etcd fails?]] (`#448`): [What happens when a Kubernetes control-plane node or etcd fails?](../kubernetes/what-happens-when-a-kubernetes-control-plane-node-or-etcd-fails.md)
- [[What baseline security controls would you apply to an AWS account on a tight budget?]] (`#796`): [What baseline security controls would you apply to an AWS account on a tight budget?](../aws-engineering/what-baseline-security-controls-would-you-apply-to-an-aws-account-on-a-tight-budget.md)
- [[How do you design a secure, highly available three-tier architecture?]] (`#505`): [How do you design a secure, highly available three-tier architecture?](../cloud-native-architecture/how-do-you-design-a-secure-highly-available-three-tier-architecture.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Interview Experience](./README.md) · [All topics](../README.md)
