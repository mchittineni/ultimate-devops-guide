---
title: "What is Docker?"
id: 6
category: "Docker"
difficulty: "Beginner"
tags:
  - devops
  - docker
  - interview-questions
---

# What is Docker?

**Short answer:** Docker is a platform for packaging an application together with its dependencies into a portable image, then running that image as an isolated process - a container - on any host with a container runtime.

## Detail

Docker solved "works on my machine" by making the environment part of the artifact. The image contains the application, its runtime, libraries, and filesystem layout; the host contributes only the kernel.

Containers are not lightweight virtual machines. They are ordinary Linux processes constrained by two kernel features:

- **Namespaces** provide isolation - each container gets its own view of process IDs, network interfaces, mounts, hostname, and users.
- **cgroups** provide limits - CPU, memory, and I/O quotas enforced by the kernel.

Because there is no guest operating system, containers start in milliseconds and a host can run hundreds of them.

The trade-off of sharing the kernel is isolation strength: a kernel vulnerability can cross container boundaries in a way that a hypervisor boundary prevents, and Linux containers need a Linux kernel (Docker Desktop on macOS and Windows runs one in a lightweight VM). Licensing is worth knowing too: Docker Engine and the CLI are open source, but Docker Desktop requires a paid subscription for commercial use in organisations with more than 250 employees or more than $10 million in annual revenue - a common reason teams standardise on Podman Desktop, Rancher Desktop, or Colima. Docker is also no longer the only way to build or run OCI images - Podman, Buildah, containerd's `nerdctl`, and Kubernetes (which uses containerd or CRI-O directly) all work with the same images.

The core objects: an **image** (immutable, layered template), a **container** (a running instance of an image), a **Dockerfile** (the build recipe), a **registry** (where images are stored and shared), and **volumes** (persistent storage that outlives the container).

## Example

```bash
docker build -t myapp:1.4.0 .
docker run -d --name web -p 8080:80 \
  --memory=512m --cpus=1 \
  -e NODE_ENV=production myapp:1.4.0
docker logs -f web
docker exec -it web sh
```

## Interview tips

- Namespaces + cgroups is the answer that separates people who have read about containers from people who understand them.
- Be clear that containers share the host kernel - that is both the performance win and the security consideration.
- Know the difference between Docker (the tooling) and the OCI standards it now conforms to.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is Container Runtime Interface (CRI)?]] (`#85`): [What is Container Runtime Interface (CRI)?](../container-orchestration-advanced/what-is-container-runtime-interface-cri.md)
- [[What are Linux namespaces and how do they form the architectural foundation of containers?]] (`#569`): [What are Linux namespaces and how do they form the architectural foundation of containers?](../linux-administration/what-are-linux-namespaces-and-how-do-they-form-the-architectural-foundation-of-containers.md)
- [[What are WebAssembly (Wasm) and WASI and what role do they play alongside containers in cloud computing?]] (`#698`): [What are WebAssembly (Wasm) and WASI and what role do they play alongside containers in cloud computing?](../advanced-devops-cloud/what-are-webassembly-wasm-and-wasi-and-what-role-do-they-play-alongside-containers-in-cloud-computing.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Docker](./README.md) · [All topics](../README.md)
