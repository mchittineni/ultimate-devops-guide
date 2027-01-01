---
title: "AWS Engineering"
category: "AWS Engineering"
tags:
  - devops
  - aws-engineering
  - index
---

# AWS Engineering

Depth on AWS: VPC design, IAM policy evaluation, ECS/EKS/Fargate, Auto Scaling with load balancers, S3 storage classes, highly available databases, multi-account organisations, and IaC choices.

**41 questions** · 🟢 Beginner: 7 · 🟡 Intermediate: 23 · 🔴 Advanced: 11

## Questions

**Asked in** is the number of interview pages that link a question to this answer. Not every interview page has links yet.

| #   | Question                                                                                                                                                                                               | Difficulty      | Asked in |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------- | -------- |
| 191 | [How do you design a production-ready VPC on AWS?](./how-do-you-design-a-production-ready-vpc-on-aws.md)                                                                                               | 🟡 Intermediate | 2        |
| 192 | [How does AWS IAM evaluate a request?](./how-does-aws-iam-evaluate-a-request.md)                                                                                                                       | 🔴 Advanced     | 3        |
| 193 | [What is the difference between ECS, EKS, and Fargate?](./what-is-the-difference-between-ecs-eks-and-fargate.md)                                                                                       | 🟡 Intermediate | 7        |
| 194 | [How do Auto Scaling groups and load balancers work together on AWS?](./how-do-auto-scaling-groups-and-load-balancers-work-together-on-aws.md)                                                         | 🟡 Intermediate | 1        |
| 195 | [What are the S3 storage classes and when do you use each?](./what-are-the-s3-storage-classes-and-when-do-you-use-each.md)                                                                             | 🟡 Intermediate | 1        |
| 196 | [How do you run a highly available database on AWS?](./how-do-you-run-a-highly-available-database-on-aws.md)                                                                                           | 🔴 Advanced     | -        |
| 197 | [How do you structure a multi-account AWS organisation?](./how-do-you-structure-a-multi-account-aws-organisation.md)                                                                                   | 🔴 Advanced     | 1        |
| 198 | [When do you choose CloudFormation, CDK, or Terraform on AWS?](./when-do-you-choose-cloudformation-cdk-or-terraform-on-aws.md)                                                                         | 🟡 Intermediate | 4        |
| 236 | [How do you automate EC2 log shipping to S3 with IAM boundaries and CloudWatch?](./how-do-you-automate-ec2-log-shipping-to-s3-with-iam-boundaries-and-cloudwatch.md)                                   | 🟡 Intermediate | -        |
| 247 | [How do you secure pod access to AWS resources using EKS Pod Identity or IRSA?](./how-do-you-secure-pod-access-to-aws-resources-using-eks-pod-identity-or-irsa.md)                                     | 🟡 Intermediate | 3        |
| 248 | [How do you build a CI/CD pipeline using AWS CodePipeline, CodeBuild, and CodeDeploy?](./how-do-you-build-a-ci-cd-pipeline-using-aws-codepipeline-codebuild-and-codedeploy.md)                         | 🟡 Intermediate | 3        |
| 249 | [How do you architect an end-to-end production DevOps project on AWS?](./how-do-you-architect-an-end-to-end-production-devops-project-on-aws.md)                                                       | 🔴 Advanced     | 2        |
| 277 | [What are the core AWS services a DevOps engineer uses daily?](./what-are-the-core-aws-services-a-devops-engineer-uses-daily.md)                                                                       | 🟢 Beginner     | 6        |
| 472 | [What is the difference between a security group and a network ACL?](./what-is-the-difference-between-a-security-group-and-a-network-acl.md)                                                           | 🟢 Beginner     | 5        |
| 473 | [How does a private subnet reach the internet?](./how-does-a-private-subnet-reach-the-internet.md)                                                                                                     | 🟢 Beginner     | 9        |
| 474 | [What are VPC endpoints, and when do you use a gateway versus an interface endpoint?](./what-are-vpc-endpoints-and-when-do-you-use-a-gateway-versus-an-interface-endpoint.md)                          | 🟡 Intermediate | 2        |
| 475 | [How do you connect many VPCs — peering, Transit Gateway, or PrivateLink?](./how-do-you-connect-many-vpcs-peering-transit-gateway-or-privatelink.md)                                                   | 🔴 Advanced     | 5        |
| 476 | [How do you access an instance in a private subnet without SSH keys or a bastion host?](./how-do-you-access-an-instance-in-a-private-subnet-without-ssh-keys-or-a-bastion-host.md)                     | 🟡 Intermediate | 1        |
| 477 | [How do you authenticate to AWS without long-lived access keys?](./how-do-you-authenticate-to-aws-without-long-lived-access-keys.md)                                                                   | 🔴 Advanced     | 3        |
| 478 | [How do you secure and manage the lifecycle of an S3 bucket?](./how-do-you-secure-and-manage-the-lifecycle-of-an-s3-bucket.md)                                                                         | 🟡 Intermediate | 8        |
| 479 | [How do you choose between EBS, EFS, and S3?](./how-do-you-choose-between-ebs-efs-and-s3.md)                                                                                                           | 🟢 Beginner     | 2        |
| 480 | [How do you upgrade, scale, and resize an RDS instance without downtime?](./how-do-you-upgrade-scale-and-resize-an-rds-instance-without-downtime.md)                                                   | 🔴 Advanced     | 3        |
| 481 | [What are the DNS record types, and how do you delegate a domain?](./what-are-the-dns-record-types-and-how-do-you-delegate-a-domain.md)                                                                | 🟢 Beginner     | 3        |
| 482 | [How do you configure Auto Scaling group policies, health checks, and instance refresh?](./how-do-you-configure-auto-scaling-group-policies-health-checks-and-instance-refresh.md)                     | 🟡 Intermediate | 4        |
| 483 | [What is the difference between CloudWatch, CloudTrail, and AWS Config?](./what-is-the-difference-between-cloudwatch-cloudtrail-and-aws-config.md)                                                     | 🟢 Beginner     | 3        |
| 484 | [How do you run a service on Amazon ECS?](./how-do-you-run-a-service-on-amazon-ecs.md)                                                                                                                 | 🟡 Intermediate | 3        |
| 729 | [How Do AWS Transit Gateway and VPC Peering Compare for Enterprise Interconnectivity?](./how-do-aws-transit-gateway-and-vpc-peering-compare-for-enterprise-interconnectivity.md)                       | 🟡 Intermediate | 1        |
| 730 | [How Do You Implement AWS IAM Permission Boundaries and Service Control Policies (SCPs)?](./how-do-you-implement-aws-iam-permission-boundaries-and-service-control-policies-scps.md)                   | 🔴 Advanced     | -        |
| 731 | [How Do You Architect Multi-Region Active-Active Deployments on AWS with DynamoDB Global Tables?](./how-do-you-architect-multi-region-active-active-deployments-on-aws-with-dynamodb-global-tables.md) | 🔴 Advanced     | 1        |
| 732 | [How Does AWS KMS Envelope Encryption Work and How Is It Audited with CloudTrail?](./how-does-aws-kms-envelope-encryption-work-and-how-is-it-audited-with-cloudtrail.md)                               | 🟡 Intermediate | -        |
| 733 | [How Do You Secure and Inspect Egress Traffic on AWS Using AWS Network Firewall?](./how-do-you-secure-and-inspect-egress-traffic-on-aws-using-aws-network-firewall.md)                                 | 🔴 Advanced     | -        |
| 734 | [What is AWS PrivateLink and How Does It Enable Secure Cross-VPC Service Consumption?](./what-is-aws-privatelink-and-how-does-it-enable-secure-cross-vpc-service-consumption.md)                       | 🟡 Intermediate | 1        |
| 735 | [How Do You Optimize AWS Lambda Cold Starts Using SnapStart and Provisioned Concurrency?](./how-do-you-optimize-aws-lambda-cold-starts-using-snapstart-and-provisioned-concurrency.md)                 | 🟡 Intermediate | -        |
| 736 | [How Do You Protect S3 Buckets from Accidental Deletion and Ransomware Attacks?](./how-do-you-protect-s3-buckets-from-accidental-deletion-and-ransomware-attacks.md)                                   | 🟡 Intermediate | -        |
| 737 | [How Do You Implement Blue-Green and Canary Deployments on Amazon ECS with CodeDeploy?](./how-do-you-implement-blue-green-and-canary-deployments-on-amazon-ecs-with-codedeploy.md)                     | 🟡 Intermediate | -        |
| 738 | [How Do You Implement Automated Drift Detection and Remediation in AWS CloudFormation?](./how-do-you-implement-automated-drift-detection-and-remediation-in-aws-cloudformation.md)                     | 🟡 Intermediate | -        |
| 755 | [How do you upgrade an Amazon EKS cluster safely?](./how-do-you-upgrade-an-amazon-eks-cluster-safely.md)                                                                                               | 🔴 Advanced     | 5        |
| 795 | [How do you control image sprawl and storage cost in Amazon ECR?](./how-do-you-control-image-sprawl-and-storage-cost-in-amazon-ecr.md)                                                                 | 🟡 Intermediate | 1        |
| 796 | [What baseline security controls would you apply to an AWS account on a tight budget?](./what-baseline-security-controls-would-you-apply-to-an-aws-account-on-a-tight-budget.md)                       | 🟡 Intermediate | 3        |
| 797 | [What are the pillars of the AWS Well-Architected Framework?](./what-are-the-pillars-of-the-aws-well-architected-framework.md)                                                                         | 🟢 Beginner     | 1        |
| 798 | [When do you use Amazon API Gateway versus an Application Load Balancer?](./when-do-you-use-amazon-api-gateway-versus-an-application-load-balancer.md)                                                 | 🟡 Intermediate | 2        |

## What interviewers probe here

- How IAM evaluates a request, including SCPs and cross-account access.
- Why the account is the blast-radius boundary.
- Making an application survive a database failover.

---

[⬅ Back to all topics](../README.md) · [📝 Practise this topic](https://mchittineni.github.io/ultimate-devops-guide/practice/?topic=aws-engineering)
