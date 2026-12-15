---
title: "What is GitHub Actions?"
id: 157
category: "Advanced DevOps & Cloud"
difficulty: "Beginner"
tags:
  - devops
  - advanced-devops-cloud
  - interview-questions
---

# What is GitHub Actions?

**Short answer:** GitHub Actions is GitHub's built-in CI/CD and automation platform. Workflows defined in YAML in `.github/workflows/` respond to repository events, running jobs on GitHub-hosted or self-hosted runners.

## Detail

**Structure**

- **Workflow** - a YAML file triggered by events (`push`, `pull_request`, `schedule`, `workflow_dispatch`, `release`, or a repository dispatch).
- **Job** - a set of steps running on one runner. Jobs run in parallel by default; `needs:` creates dependencies.
- **Step** - a shell command (`run`) or a reusable **action** (`uses`).
- **Runner** - GitHub-hosted (Linux, Windows, macOS, and larger runners) or self-hosted for private networks and specialised hardware.

**Features that matter in practice**

- **Matrix builds** - the same job across versions, operating systems, or architectures.
- **Reusable workflows and composite actions** - factor shared logic out across repositories.
- **Environments** - deployment targets with required reviewers, wait timers, and scoped secrets. This is how you implement approval gates.
- **OIDC** - exchange a short-lived GitHub token for cloud credentials, eliminating stored long-lived cloud keys. This is the single most important security practice on the platform.
- **Caching and artifacts** - speed up builds and pass outputs between jobs.
- **Concurrency groups** - cancel superseded runs and serialise deployments.

**Security.** Set `permissions:` explicitly at the minimum required - repositories and organisations created before February 2023 still default the `GITHUB_TOKEN` to read-write, and even a read-only default is broader than most jobs need. Pin third-party actions to a commit SHA, not a mutable tag. Be extremely careful with `pull_request_target`: it runs in the context of the base repository, with its secrets and a write-capable token, so a workflow that checks out and builds the fork's code under it hands those credentials to whoever opened the pull request (the "pwn request" pattern). Treat anything from a fork as untrusted input, including branch names and PR titles interpolated into `run:` steps, which are a script-injection vector - pass them through `env:` instead. Restrict which actions are allowed at the organisation level.

## Example

```yaml
name: deploy
on:
  push: { branches: [main] }

permissions:
  contents: read
  id-token: write # for OIDC only

concurrency:
  group: deploy-production
  cancel-in-progress: false

jobs:
  deploy:
    runs-on: ubuntu-latest
    environment: production # required reviewers configured in repo settings
    steps:
      # tags shown for readability; in production pin each action to a full commit SHA
      - uses: actions/checkout@v7
      - uses: aws-actions/configure-aws-credentials@v6
        with:
          role-to-assume: arn:aws:iam::123456789012:role/gha-deploy
          aws-region: eu-west-1
      - run: ./deploy.sh
```

## Interview tips

- OIDC instead of stored cloud keys is the security answer interviewers are listening for.
- Pinning actions to a SHA is a supply-chain detail that distinguishes serious users - the March 2025 `tj-actions/changed-files` compromise, where the attacker repointed existing version tags at malicious code that dumped CI secrets into workflow logs, is the example to cite.
- Environments with required reviewers is how approval gates are done properly - not a manual step in a script.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How do you write an efficient and secure GitHub Actions workflow?]] (`#457`): [How do you write an efficient and secure GitHub Actions workflow?](../cicd/how-do-you-write-an-efficient-and-secure-github-actions-workflow.md)
- [[How do you secure CI/CD runners against supply-chain attacks and untrusted pull requests?]] (`#538`): [How do you secure CI/CD runners against supply-chain attacks and untrusted pull requests?](../cicd/how-do-you-secure-ci-cd-runners-against-supply-chain-attacks-and-untrusted-pull-requests.md)
- [[How do you manage secrets in CI/CD pipelines?]] (`#166`): [How do you manage secrets in CI/CD pipelines?](../devsecops/how-do-you-manage-secrets-in-ci-cd-pipelines.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Advanced DevOps & Cloud](./README.md) · [All topics](../README.md)
