---
title: "How do you monitor AI/LLM applications for latency, GPU metrics, and token costs?"
id: 242
category: "Platform Engineering"
difficulty: "Intermediate"
tags:
  - devops
  - platform-engineering
  - interview-questions
---

# How do you monitor AI/LLM applications for latency, GPU metrics, and token costs?

**Short answer:** Monitor AI/LLM applications by collecting hardware telemetry via NVIDIA DCGM Exporter (GPU utilization, VRAM, temperature), tracking inference performance metrics (TTFT, ITL, queue depth), capturing LLM app traces via OpenTelemetry/LangSmith, and calculating per-tenant token consumption for FinOps cost governance.

## Detail

Monitoring generative AI workloads requires expanding traditional RED (Rate, Errors, Duration) metrics to include GPU hardware metrics, streaming token dynamics, and model cost allocation:

### 1. GPU Hardware Telemetry (NVIDIA DCGM Exporter)

- **DCGM Exporter:** Scrapes low-level GPU metrics via the NVIDIA Data Center GPU Manager (DCGM) and exposes them to Prometheus.
- **Key DCGM Metrics** (default names since DCGM Exporter 4.9.0; the 4.8.4 names are in brackets):
  - `DCGM_FI_DEV_GPU_UTIL_RATIO` (`DCGM_FI_DEV_GPU_UTIL`): GPU utilization as a ratio from 0 to 1 (was a percentage).
  - `DCGM_FI_DEV_FB_USED_BYTES` / `DCGM_FI_DEV_FB_FREE_BYTES` (`DCGM_FI_DEV_FB_USED` / `DCGM_FI_DEV_FB_FREE`): Frame buffer (VRAM) memory in bytes (was MiB).
  - `DCGM_FI_DEV_BOARD_POWER_WATTS` (`DCGM_FI_DEV_POWER_USAGE`): Power draw in watts (crucial for energy & cooling management).
  - `DCGM_FI_DEV_XID_ERROR` (`DCGM_FI_DEV_XID_ERRORS`): Code of the last XID error reported by the GPU driver (e.g. XID 31 memory fault). It is a gauge that holds the code, not a count.

### 2. Streaming LLM Inference Metrics

Unlike standard HTTP endpoints returning single payloads, LLM responses stream over time:

- **Time to First Token (TTFT):** Latency from request receipt until the first generated token arrives. Critical for user-perceived responsiveness.
- **Inter-Token Latency (ITL):** Time taken to generate each subsequent token (determines streaming smooth reading speed).
- **Tokens Per Second (TPS):** Total throughput generated across batch requests.

### 3. AI FinOps & Token Cost Management

- **Prompt & Completion Token Tracking:** Instrument application code (or API Gateway proxies) to record `prompt_tokens` and `completion_tokens` parsed from model response metadata (for streaming OpenAI-compatible APIs, request `stream_options: {"include_usage": true}` to get the final counts). The OpenTelemetry GenAI semantic conventions standardise these as `gen_ai.usage.input_tokens` / `gen_ai.usage.output_tokens` on spans, so traces and cost data line up.
- **Serving-engine metrics:** vLLM and Triton already export TTFT, inter-token latency, queue depth, and KV-cache usage on `/metrics` - scrape those before writing your own.
- **Cost Allocation:** Multiply token counts by provider pricing models (e.g. AWS Bedrock, OpenAI, or self-hosted GPU node hourly costs) grouped by team, application, or user environment tags.

## Example

Prometheus ServiceMonitor scraping NVIDIA DCGM Exporter metrics:

```yaml
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: dcgm-exporter-monitor
  namespace: ai-platform
spec:
  selector:
    matchLabels:
      app: dcgm-exporter
  endpoints:
    - port: metrics
      interval: 10s
      path: /metrics
```

Python application recording TTFT and token metrics with the Prometheus client:

```python
import time
from prometheus_client import Counter, Histogram

TTFT_HISTOGRAM = Histogram(
    "llm_time_to_first_token_seconds",
    "Time to first token latency in seconds",
    buckets=[0.1, 0.25, 0.5, 1.0, 2.5, 5.0]
)
TOKEN_COUNTER = Counter(
    "llm_tokens_total",
    "Total tokens processed",
    ["type", "model", "team"]
)

def track_llm_inference(prompt: str, model_name: str, team_id: str):
    start_time = time.time()

    # Call vLLM or OpenAI streaming client
    stream = call_llm_api_streaming(prompt, model=model_name)

    first_token_received = False
    prompt_tokens = 0  # taken from the usage block in the final chunk, never estimated
    completion_tokens = 0

    for chunk in stream:
        if chunk.choices and not first_token_received:
            TTFT_HISTOGRAM.observe(time.time() - start_time)
            first_token_received = True
        if chunk.usage:  # sent last when stream_options include_usage is set
            prompt_tokens = chunk.usage.prompt_tokens
            completion_tokens = chunk.usage.completion_tokens

    TOKEN_COUNTER.labels(type="prompt", model=model_name, team=team_id).inc(prompt_tokens)
    TOKEN_COUNTER.labels(type="completion", model=model_name, team=team_id).inc(completion_tokens)
```

Useful Grafana PromQL Queries (DCGM Exporter 4.9.0 or later):

```promql
# Average GPU VRAM Utilization percentage across node pool
sum(DCGM_FI_DEV_FB_USED_BYTES) / sum(DCGM_FI_DEV_FB_USED_BYTES + DCGM_FI_DEV_FB_FREE_BYTES) * 100

# GPU XID error alert: the value is the last error code, so compare it, do not use increase()
DCGM_FI_DEV_XID_ERROR > 0

# To count errors, enable the counter DCGM_EXP_XID_ERRORS_TOTAL in the exporter's metrics CSV and use increase() on it.
# A series only appears with its first error, so increase() misses that one. Keep the gauge for the alert.
```

## Interview tips

- Define **TTFT** (Time to First Token) vs **ITL** (Inter-Token Latency) clearly: TTFT reflects model startup/prompt processing time, while ITL reflects generation throughput.
- Know the critical **DCGM metrics**: `DCGM_FI_DEV_GPU_UTIL_RATIO`, `DCGM_FI_DEV_FB_USED_BYTES`, and `DCGM_FI_DEV_XID_ERROR`.
- Explain how **AI FinOps** operates: tracking token usage at the API Gateway level (e.g. Kong, Ambassador, or LiteLLM Proxy) allows enforcing per-team rate limits and cost budgets.

<!-- BEGIN GENERATED RELATED TOPICS -->

## Related Concepts

- [[What are the Four Golden Signals of Monitoring and how do you monitor them in distributed systems?]] (`#644`): [What are the Four Golden Signals of Monitoring and how do you monitor them in distributed systems?](../site-reliability-engineering/what-are-the-four-golden-signals-of-monitoring-and-how-do-you-monitor-them-in-distributed-systems.md)
- [[How does Node Exporter collect Linux host hardware and OS metrics for Prometheus?]] (`#687`): [How does Node Exporter collect Linux host hardware and OS metrics for Prometheus?](../infrastructure-monitoring/how-does-node-exporter-collect-linux-host-hardware-and-os-metrics-for-prometheus.md)
- [[How do you secure LLM applications and AI agents against prompt injection?]] (`#763`): [How do you secure LLM applications and AI agents against prompt injection?](../devsecops/how-do-you-secure-llm-applications-and-ai-agents-against-prompt-injection.md)

<!-- END GENERATED RELATED TOPICS -->

---

[⬅ Back to Platform Engineering](./README.md) · [All topics](../README.md)
