---
title: "What is the difference between Docker Image and Docker Container?"
id: 7
category: "Docker"
difficulty: "Beginner"
tags:
  - devops
  - docker
  - interview-questions
---

# What is the difference between Docker Image and Docker Container?

**Short answer:** An image is an immutable, read-only template built from a Dockerfile; a container is a running instance of that image with a thin writable layer on top. Image is to container what a class is to an object, or a binary to a process.

## Detail

An **image** is a stack of read-only layers plus metadata (entrypoint, environment, exposed ports). Each Dockerfile instruction that changes the filesystem creates a layer, identified by a content digest. Layers are shared: ten containers from the same image consume the image's disk space once.

A **container** adds a writable layer on top of those read-only layers, using a copy-on-write filesystem. Writes inside a running container land in this layer, and it is deleted when the container is removed - which is why anything you need to keep belongs in a volume or an external datastore. The trade-off of copy-on-write is performance: the first write to a file from a lower layer copies the whole file up, so write-heavy paths (databases, caches, logs) should live on a volume rather than in the container's writable layer.

An image is identified by its **digest** (`sha256:...`), a hash of its manifest; a **tag** such as `nginx:1.29` is a movable pointer that can be re-pushed to a different digest. Deploy by digest when you need to know exactly what is running.

|           | Image                         | Container                          |
| --------- | ----------------------------- | ---------------------------------- |
| State     | Immutable                     | Mutable (writable layer)           |
| Lifecycle | Built, pushed, pulled         | Created, started, stopped, removed |
| Storage   | Shared read-only layers       | Own thin writable layer            |
| Command   | `docker build`, `docker pull` | `docker run`, `docker stop`        |

## Example

```bash
docker images                      # list images (templates)
docker ps -a                       # list containers (instances)
docker run -d --name a nginx:1.29  # two containers...
docker run -d --name b nginx:1.29  # ...one shared image on disk
docker diff a                      # inspect a container's writable layer
```

## Interview tips

- Use the class/object analogy, then immediately back it with copy-on-write layers.
- Mention that data in the writable layer is lost on `docker rm` - it leads naturally into volumes.
- A follow-up is often "why are my images so large?" - answer with layer caching and multi-stage builds.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What is Container Security?]] (`#38`): [What is Container Security?](../security-and-compliance/what-is-container-security.md)
- [[What is the difference between Artifact Promotion and rebuilding binaries across environments?]] (`#534`): [What is the difference between Artifact Promotion and rebuilding binaries across environments?](../cicd/what-is-the-difference-between-artifact-promotion-and-rebuilding-binaries-across-environments.md)
- [[What is immutable infrastructure and how do you adopt it?]] (`#421`): [What is immutable infrastructure and how do you adopt it?](../infrastructure-as-code/what-is-immutable-infrastructure-and-how-do-you-adopt-it.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Docker](./README.md) · [All topics](../README.md)
