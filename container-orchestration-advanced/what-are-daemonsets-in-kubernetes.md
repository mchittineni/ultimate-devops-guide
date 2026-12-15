---
title: "What are DaemonSets in Kubernetes?"
id: 82
category: "Container Orchestration Advanced"
difficulty: "Intermediate"
tags:
  - devops
  - container-orchestration-advanced
  - interview-questions
---

# What are DaemonSets in Kubernetes?

**Short answer:** A DaemonSet ensures a copy of a pod runs on every node (or every node matching a selector), automatically adding pods to new nodes and removing them when nodes leave - the pattern for node-level agents.

## Detail

**Typical uses:** log collectors (Fluent Bit, Filebeat), metrics agents (node_exporter, Datadog agent), CNI network plugins (Calico, Cilium), storage drivers (CSI node plugins), security agents (Falco), and node-level maintenance daemons.

**Behaviour.** The DaemonSet controller - not a replica count - decides that one pod should exist per eligible node. Since Kubernetes 1.12 it creates each Pod with a node affinity pinning it to its target node and lets the default scheduler bind it, so taints, resource fit, and preemption apply as for any Pod. New nodes get the pod as soon as they join; nodes removed take their pod with them. `nodeSelector`, node affinity, and tolerations control which nodes are eligible.

**Tolerations matter.** Control-plane and specialised nodes carry taints. A monitoring agent that must run everywhere needs the corresponding tolerations, otherwise you get silent blind spots on exactly the nodes you most want to watch.

**Update strategies:** `RollingUpdate` with `maxUnavailable` (and `maxSurge`, stable since Kubernetes 1.25, which starts the new Pod before stopping the old one on each node) or `OnDelete` for manual control, which is common for network plugins where a botched rollout can partition the cluster.

**Priority and resources.** Node agents should carry a high `priorityClassName` (`system-node-critical`) so they are not evicted under pressure, and conservative resource requests since they multiply by node count - on a 500-node cluster, 100 MiB per agent is 50 GiB of cluster memory.

## Example

```yaml
apiVersion: apps/v1
kind: DaemonSet
metadata: { name: fluent-bit, namespace: logging }
spec:
  selector: { matchLabels: { app: fluent-bit } }
  updateStrategy: { type: RollingUpdate, rollingUpdate: { maxUnavailable: 1 } }
  template:
    metadata: { labels: { app: fluent-bit } }
    spec:
      priorityClassName: system-node-critical
      tolerations:
        - operator: Exists # run on every node, including tainted ones
      containers:
        - name: fluent-bit
          image: fluent/fluent-bit:4.0
          resources:
            requests: { cpu: 50m, memory: 64Mi }
            limits: { memory: 128Mi }
          volumeMounts:
            - { name: varlog, mountPath: /var/log, readOnly: true }
      volumes:
        - { name: varlog, hostPath: { path: /var/log } }
```

## Interview tips

- Tolerations for tainted nodes is the operational gotcha worth raising.
- Multiply resource requests by node count when discussing cost - it shows scale awareness.
- Contrast with a Deployment: DaemonSet replica count is derived from the node count, not declared.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How do you control which node a Pod runs on?]] (`#256`): [How do you control which node a Pod runs on?](../kubernetes/how-do-you-control-which-node-a-pod-runs-on.md)
- [[How do you troubleshoot a Pod stuck in Pending or CrashLoopBackOff?]] (`#234`): [How do you troubleshoot a Pod stuck in Pending or CrashLoopBackOff?](../kubernetes/how-do-you-troubleshoot-a-pod-stuck-in-pending-or-crashloopbackoff.md)
- [[How do requests, limits, and QoS classes work in Kubernetes?]] (`#444`): [How do requests, limits, and QoS classes work in Kubernetes?](../kubernetes/how-do-requests-limits-and-qos-classes-work-in-kubernetes.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Container Orchestration Advanced](./README.md) · [All topics](../README.md)
