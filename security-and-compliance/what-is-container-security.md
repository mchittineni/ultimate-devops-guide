---
title: "What is Container Security?"
id: 38
category: "Security and Compliance"
difficulty: "Intermediate"
tags:
  - devops
  - security-and-compliance
  - interview-questions
---

# What is Container Security?

**Short answer:** Container security spans the whole lifecycle - securing the image, the build pipeline, the registry, the runtime configuration, and the orchestrator - because a container is only as safe as the weakest of those layers.

## Detail

**Image security.** Start from minimal, trusted bases (distroless, Alpine, or a hardened vendor image), pin by digest rather than a floating tag, and rebuild regularly so patches land. Scan for CVEs on every build and again periodically for deployed images, because new CVEs are discovered against images that have not changed.

**Build security.** Multi-stage builds so no compilers or credentials ship to production. Never bake secrets into layers - they persist in the image history even if deleted later. Generate an SBOM and sign the image (cosign) so provenance is verifiable.

**Runtime configuration.** Run as a non-root user, with a read-only root filesystem, `allowPrivilegeEscalation: false`, all Linux capabilities dropped, and a seccomp profile. Never use `--privileged` or mount the Docker socket into a container - both are effectively host root.

**Orchestrator security.** RBAC with least privilege, separate namespaces per team or environment, NetworkPolicies to restrict pod-to-pod traffic, Pod Security Admission (or an OPA/Kyverno policy) to enforce the above, and admission control that rejects unsigned images.

**Detection.** Runtime tools (Falco, cloud workload protection) alert on unexpected process execution, outbound connections, or filesystem changes inside containers.

## Example

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: app
  namespace: prod # namespace labelled pod-security.kubernetes.io/enforce: restricted
spec:
  automountServiceAccountToken: false
  securityContext: # pod level
    runAsNonRoot: true
    runAsUser: 10001
    fsGroup: 10001
    seccompProfile: { type: RuntimeDefault }
  containers:
    - name: app
      image: ghcr.io/org/app@sha256:9f2a... # pinned by digest
      securityContext: # container level
        allowPrivilegeEscalation: false
        readOnlyRootFilesystem: true
        capabilities: { drop: ["ALL"] }
      resources:
        limits: { cpu: "1", memory: 512Mi }
```

## Interview tips

- "Containers share the host kernel" is the sentence that frames why isolation is weaker than a VM.
- Mounting `/var/run/docker.sock` is the classic dangerous pattern - name it.
- Mention supply chain: signing, SBOM, and admission policies that verify signatures.
- Know the enforcement mechanism: PodSecurityPolicy was removed in Kubernetes 1.25; Pod Security Admission (namespace labels `baseline`/`restricted`) is the built-in replacement, with Kyverno or Gatekeeper for anything more specific.
- Name the trade-off: the hardened settings break images that expect root or a writable filesystem, so plan for `emptyDir` mounts for scratch paths and fix images rather than weakening the policy.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How do you harden a container image and a Dockerfile?]] (`#441`): [How do you harden a container image and a Dockerfile?](../docker/how-do-you-harden-a-container-image-and-a-dockerfile.md)
- [[Why should you avoid running containers as the root user and how do you enforce non-root execution?]] (`#518`): [Why should you avoid running containers as the root user and how do you enforce non-root execution?](../docker/why-should-you-avoid-running-containers-as-the-root-user-and-how-do-you-enforce-non-root-execution.md)
- [[What are Pod Security Standards and how does Pod Security Admission enforce them?]] (`#753`): [What are Pod Security Standards and how does Pod Security Admission enforce them?](../kubernetes/what-are-pod-security-standards-and-how-does-pod-security-admission-enforce-them.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Security and Compliance](./README.md) · [All topics](../README.md)
