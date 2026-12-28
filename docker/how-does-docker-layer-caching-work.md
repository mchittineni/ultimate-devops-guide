---
title: "How does Docker layer caching work?"
id: 439
category: "Docker"
difficulty: "Intermediate"
tags:
  - devops
  - docker
  - interview-questions
  - cicd
---

# How does Docker layer caching work?

**Short answer:** Each instruction in a Dockerfile produces a **read-only layer** - a filesystem diff - and the image is those layers stacked by a union filesystem with a thin writable layer on top at runtime. On a rebuild, Docker walks the instructions in order and reuses a cached layer only while **both** the instruction and its parent layer are unchanged. The moment one instruction misses, **every instruction after it is rebuilt**, because each layer's identity depends on the layer beneath it. That single rule drives all the practical advice: put the things that rarely change (base image, package installs) early, and the things that change on every commit (your source code) late.

## Detail

### What invalidates a layer

Docker decides differently depending on the instruction:

- **`RUN`** - the cache key is the **command string**, not its effect. `RUN apt-get update && apt-get install -y curl` hits the cache forever, even when the upstream package index has moved on. This is why pinning versions matters and why "the build worked last month" is not evidence the image is current.
- **`COPY` / `ADD`** - the cache key includes a **checksum of the file contents** (plus path and metadata). Change one byte of one copied file and you miss.
- **`FROM`** - a new digest for the base tag invalidates everything.
- **`ARG` / `ENV`** - changing a value used by a later instruction invalidates from that point.

The classic exam question - _layers 1 to 10 are cached, you edit layer 5, what happens to 6 to 10?_ - is answered by the chaining rule: 1 to 4 are reused, 5 is rebuilt, and **6 to 10 are rebuilt even though their instructions did not change**. There is no way to reuse a layer whose parent changed, because the parent's content is part of the child's identity.

### The ordering that follows from it

```text
FROM            <- changes rarely
system packages <- changes rarely
dependency manifest only  (package.json / requirements.txt / go.mod / pom.xml)
install dependencies      <- the expensive step, now cached across code changes
application source        <- changes every commit
build / entrypoint
```

Copying source before installing dependencies is the single most common cause of slow builds: every commit re-downloads the whole dependency tree.

### Layers are additive - deleting does not shrink

`RUN rm -rf /var/lib/apt/lists/*` in a _later_ instruction does not reclaim anything: the files still exist in the earlier layer, and the image carries both. Clean up **in the same `RUN`** that created the files, chained with `&&`. Same reason a secret copied in and deleted later is still extractable with `docker save`.

### Intermediate images and multi-stage builds

Every instruction historically produced an intermediate image; those are cache entries, not part of your final image. In a multi-stage build, only the stages you `COPY --from=` and the final stage contribute to the shipped image - the compiler, build tools, and source tree in earlier stages are simply not there. BuildKit goes further and skips stages nothing depends on, and builds independent stages concurrently.

### Making the cache work in CI, where the daemon is fresh every run

This is the part most candidates miss. A clean CI runner has an empty local cache, so all your careful ordering achieves nothing unless you import cache from somewhere:

- `docker buildx build --cache-from type=registry,ref=repo/app:buildcache --cache-to type=registry,ref=repo/app:buildcache,mode=max` - push and pull the cache through your registry. `mode=max` also exports intermediate stage layers, which is what makes multi-stage builds cache properly.
- **Cache mounts** for package managers: `RUN --mount=type=cache,target=/root/.m2 mvn package` keeps the dependency cache outside the layer, so it neither bloats the image nor invalidates on manifest changes. The catch is that a cache mount belongs to the builder and is **not** exported by `--cache-to`, so on a fresh runner it starts empty.
- In GitHub Actions, `type=gha` is the registry cache idea backed by the Actions cache.
- **Keep the builder, not just the cache.** A builder that outlives the job keeps both the layer cache and the cache mounts, with nothing to import. Run your own BuildKit and connect to it with the buildx `remote` driver, or use a hosted builder such as [Docker Build Cloud](https://docs.docker.com/build-cloud/) or [Depot](https://depot.dev/docs/container-builds/overview).
- Pull the previous image before building if you use the legacy builder, or the daemon has nothing to compare against.

### Layer count is not the metric

"Fewer layers" was a pressing constraint under old storage drivers (AUFS capped images at 127 layers; overlay2 still has a ceiling of 128), but no sensible Dockerfile gets near it - the things that matter are **total content** and **cache hit rate**. Do not merge unrelated `RUN` steps just to reduce the count - you lose cache granularity. Merge the ones that must be atomic for cleanup.

## Example

```dockerfile
# syntax=docker/dockerfile:1
FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /src

# 1. POM alone -> dependency layer survives every source change
COPY pom.xml .
RUN --mount=type=cache,target=/root/.m2 mvn -B dependency:go-offline

# 2. source last (no -o here: on a fresh runner step 1 can come from the imported
#    layer cache while the cache mount is empty, and an offline build would fail)
COPY src ./src
RUN --mount=type=cache,target=/root/.m2 mvn -B package -DskipTests

# 3. runtime stage carries no Maven, no source, no build cache
FROM eclipse-temurin:21-jre-alpine
WORKDIR /app
COPY --from=build /src/target/app.jar app.jar
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
```

```dockerfile
# Cleanup must be in the SAME RUN, or the files live on in the earlier layer
# (pin exact package versions only if you also pin the base image digest -
#  Debian drops superseded versions from its mirrors, which breaks the build)
RUN apt-get update \
 && apt-get install -y --no-install-recommends ca-certificates curl \
 && rm -rf /var/lib/apt/lists/*
```

```bash
# CI: import and export cache so a fresh runner still hits it
docker buildx build \
  --cache-from type=registry,ref=ghcr.io/acme/app:buildcache \
  --cache-to   type=registry,ref=ghcr.io/acme/app:buildcache,mode=max \
  --tag ghcr.io/acme/app:1.9.0 --push .

# Prove where the size and the cache misses actually are
docker history --no-trunc ghcr.io/acme/app:1.9.0
docker buildx build --progress=plain . 2>&1 | grep -E "CACHED|=> \["
```

## Interview tips

- Answer the chaining question crisply: a layer's identity includes its parent, so a miss at step 5 forces 6 onwards to rebuild regardless of their own content. That is the whole mechanism.
- Distinguish the cache keys: `RUN` is keyed on the **command string** (so `apt-get update` can serve stale indexes forever), `COPY` on the **file checksum**. This is the detail that shows you understand rather than remember.
- Say "layers are additive" and give the consequence twice - deleted files still occupy space, and copied-in secrets are still extractable. Cleanup belongs in the same `RUN`.
- Bring up CI cold caches unprompted. "Ordering only helps if the runner can import the cache - `--cache-from`/`--cache-to` against the registry, or a builder that persists between runs - and cache mounts only survive with the second." Very few candidates get here.
- Mention BuildKit cache mounts for `~/.m2`, `~/.npm`, `~/.cache/pip` as the fix for dependency downloads dominating build time.
- Push back gently on "fewer layers is better": the real goals are cache-hit rate and total content, not layer count. See [reducing Docker image size and build time](./how-do-you-reduce-docker-image-size-and-build-time.md), [COPY versus ADD](./what-is-the-difference-between-the-copy-and-add-instructions-in-a-dockerfile.md), and [speeding up a slow CI/CD pipeline](../cicd/how-do-you-speed-up-a-slow-ci-cd-pipeline.md).

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[How do you write an efficient and secure GitHub Actions workflow?]] (`#457`): [How do you write an efficient and secure GitHub Actions workflow?](../cicd/how-do-you-write-an-efficient-and-secure-github-actions-workflow.md)
- [[How do you design a robust CI/CD caching strategy to minimize build duration without cache poisoning?]] (`#541`): [How do you design a robust CI/CD caching strategy to minimize build duration without cache poisoning?](../cicd/how-do-you-design-a-robust-ci-cd-caching-strategy-to-minimize-build-duration-without-cache-poisoning.md)
- [[How do you speed up a slow CI/CD pipeline?]] (`#396`): [How do you speed up a slow CI/CD pipeline?](../cicd/how-do-you-speed-up-a-slow-ci-cd-pipeline.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Docker](./README.md) · [All topics](../README.md)
