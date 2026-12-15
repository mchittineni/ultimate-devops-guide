---
title: "What is Infrastructure Automation?"
id: 86
category: "DevOps Tools and Automation"
difficulty: "Beginner"
tags:
  - devops
  - devops-tools-and-automation
  - interview-questions
---

# What is Infrastructure Automation?

**Short answer:** Infrastructure automation is the use of code and tooling to provision, configure, scale, and repair infrastructure without manual intervention - covering everything from creating a VPC to rotating credentials and replacing failed nodes.

## Detail

**The layers**

- **Provisioning** - Terraform (or its open-source fork OpenTofu, since Terraform moved to the Business Source License in 2023), CloudFormation/CDK, Pulumi, Crossplane create the resources.
- **Configuration** - Ansible, Puppet, or image baking with Packer bring them to a desired state.
- **Orchestration** - Kubernetes schedules and supervises workloads.
- **Deployment** - CI/CD pipelines and GitOps controllers ship application changes.
- **Operations** - autoscaling, automated patching, certificate rotation, backup jobs, and self-healing controllers.

**Why it matters beyond speed.** Manual change is the largest single source of production incidents. Automation makes change reviewable (a pull request), reversible (a revert), and consistent (the same code produced every environment). It also makes the system's design legible - the repository _is_ the documentation.

**Maturity progression:** manual → scripted → declarative and version-controlled → self-service (developers provision through a platform without tickets) → fully autonomous (the system detects and corrects its own drift and failures).

**What to automate first:** whatever is done most often, is riskiest by hand, or blocks other people. Environment creation, deployment, and certificate renewal usually top that list.

**Guardrails matter as much as automation.** Automated change with no policy checks propagates a mistake faster than a human could. Pair automation with plan review, policy as code, staged rollout, and the ability to revert.

## Example

```yaml
# GitHub Actions: infrastructure changes are planned on the PR and applied only after merge.
name: infra
on:
  pull_request: { paths: ["infra/**"] }
  push: { branches: [main], paths: ["infra/**"] }
permissions: { id-token: write, contents: read, pull-requests: write }
jobs:
  plan-apply:
    runs-on: ubuntu-latest
    defaults: { run: { working-directory: infra } }
    steps:
      - uses: actions/checkout@v7 # pin third-party actions to a commit SHA in production
      - uses: opentofu/setup-opentofu@v2
      - uses: aws-actions/configure-aws-credentials@v6
        with: { role-to-assume: "arn:aws:iam::111122223333:role/infra-ci", aws-region: eu-west-1 }
      - run: tofu init -input=false
      - run: tofu plan -input=false -out=tfplan # reviewed on the pull request
      - if: github.ref == 'refs/heads/main'
        run: tofu apply -input=false tfplan
```

## Interview tips

- Frame it as making change safe and reviewable, not merely fast.
- The maturity ladder is a useful structure for an open-ended question.
- Name the risk - automation scales mistakes too - and the guardrails you use.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is Crossplane and how does it compare to Terraform?]] (`#226`): [What is Crossplane and how does it compare to Terraform?](../platform-engineering/what-is-crossplane-and-how-does-it-compare-to-terraform.md)
- [[What is Infrastructure as Code?]] (`#26`): [What is Infrastructure as Code?](../infrastructure-as-code/what-is-infrastructure-as-code.md)
- [[What is the difference between declarative and imperative Infrastructure as Code?]] (`#553`): [What is the difference between declarative and imperative Infrastructure as Code?](../infrastructure-as-code/what-is-the-difference-between-declarative-and-imperative-infrastructure-as-code.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to DevOps Tools and Automation](./README.md) · [All topics](../README.md)
