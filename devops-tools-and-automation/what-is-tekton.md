---
title: "What is Tekton?"
id: 89
category: "DevOps Tools and Automation"
difficulty: "Intermediate"
tags:
  - devops
  - devops-tools-and-automation
  - interview-questions
---

# What is Tekton?

**Short answer:** Tekton is a Kubernetes-native CI/CD framework where pipelines are custom resources - Tasks, Pipelines, and their Runs - so builds execute as pods in the cluster and are managed with the same tooling as any other Kubernetes workload.

## Detail

**Resource model**

- **Step** - a single container execution.
- **Task** - an ordered set of steps that run in one pod, sharing a workspace.
- **Pipeline** - a graph of Tasks with parameters, results passed between them, and `runAfter` ordering or implicit parallelism.
- **TaskRun / PipelineRun** - an execution instance, with its own logs and status.
- **Workspace** - shared storage (PVC, ConfigMap, Secret, or emptyDir) mounted across Tasks.
- **Triggers** - EventListener, TriggerBinding, and TriggerTemplate turn a webhook into a PipelineRun.

**Why Kubernetes-native matters.** Pipelines are YAML in Git, versioned and reviewed. Executions are pods, so they use existing cluster autoscaling, RBAC, network policy, node selection, and monitoring. There is no separate CI server to operate, patch, and scale. Reusable Tasks (git-clone, buildah, ko) are published on **Artifact Hub** - the old Tekton Hub was deprecated and its public instance shut down in January 2026 - and are pulled in at run time with **resolvers** (hub, bundles, git, cluster) rather than installed by hand. Cluster-scoped `ClusterTask`s have been removed in favour of the cluster resolver.

**Trade-offs.** It is a framework rather than a product: there is no rich built-in UI (Tekton Dashboard is basic), the YAML is verbose compared with GitHub Actions, and you assemble the developer experience yourself. Products like OpenShift Pipelines build on it to close that gap.

**Where it fits:** platform teams building an internal CI/CD offering on Kubernetes, and organisations that want builds isolated in their own cluster with strict supply-chain controls (Tekton Chains signs artifacts and generates provenance).

## Example

```yaml
apiVersion: tekton.dev/v1
kind: Pipeline
metadata: { name: build-and-deploy }
spec:
  params:
    - { name: repo-url, type: string }
    - { name: revision, type: string }
  workspaces: [{ name: source }]
  tasks:
    - name: clone
      taskRef: # fetched from Artifact Hub at run time via the hub resolver
        resolver: hub
        params:
          - { name: type, value: artifact }
          - { name: kind, value: task }
          - { name: name, value: git-clone }
          - { name: version, value: "0.9" }
      workspaces: [{ name: output, workspace: source }]
      params:
        - { name: url, value: $(params.repo-url) }
        - { name: revision, value: $(params.revision) }
    - name: test
      runAfter: [clone]
      taskRef: { name: golang-test }
      workspaces: [{ name: source, workspace: source }]
    - name: build-image # buildah: kaniko's upstream repository was archived in 2025
      runAfter: [test]
      taskRef: { name: buildah }
      workspaces: [{ name: source, workspace: source }]
```

## Interview tips

- "Pipelines as Kubernetes CRDs, builds as pods" is the one-line summary.
- Tekton Chains for supply-chain provenance is a strong detail to raise.
- Knowing that Tekton Hub is gone (Artifact Hub plus resolvers now) and that kaniko's original repository was archived shows your knowledge is current.
- Be honest that most teams choose GitHub Actions or GitLab CI unless they specifically need Kubernetes-native execution.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What does a platform engineer actually do day to day?]] (`#299`): [What does a platform engineer actually do day to day?](../platform-engineering/what-does-a-platform-engineer-actually-do-day-to-day.md)
- [[What is SLSA and how do you secure the software supply chain?]] (`#164`): [What is SLSA and how do you secure the software supply chain?](../devsecops/what-is-slsa-and-how-do-you-secure-the-software-supply-chain.md)
- [[What are SLSA (Supply-chain Levels for Software Artifacts) frameworks and how do they verify build integrity?]] (`#539`): [What are SLSA (Supply-chain Levels for Software Artifacts) frameworks and how do they verify build integrity?](../cicd/what-are-slsa-supply-chain-levels-for-software-artifacts-frameworks-and-how-do-they-verify-build-integrity.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to DevOps Tools and Automation](./README.md) · [All topics](../README.md)
