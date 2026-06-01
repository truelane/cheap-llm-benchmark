# Cheap LLM Benchmark

Compare latency and throughput of AI APIs across providers. Measure TTFT (Time to First Token), tokens/second, and cost per request — all from one script.

## Quick Start

```python
from benchmark import run_benchmark

results = run_benchmark(
    models=["deepseek-ai/DeepSeek-V4-Flash", "qwen3-32b", "glm-5", "kimi-k2.5"],
    base_url="https://global-apis.com/v1",
    api_key="your-global-api-key",
    rounds=50,         # 50 requests per model
    prompt="Write a Python function to merge two sorted arrays.",
)

results.print_summary()
```

## Sample Output

| Model | TTFT (ms) | Tokens/s | Cost/1K req | Provider |
|-------|-----------|----------|-------------|----------|
| deepseek-ai/DeepSeek-V4-Flash | 420 | 85.2 | $0.012 | Global API |
| qwen3-32b | 510 | 72.1 | $0.018 | Global API |
| glm-5 | 480 | 68.5 | $0.022 | Global API |
| kimi-k2.5 | 560 | 60.3 | $0.025 | Global API |

## Why Global API?

- **One API key** — test 184 models without signing up for each provider
- **No Chinese payment** — pay with PayPal, never-expiring credits
- **Same latency** — direct access to DeepSeek/Qwen/Kimi/GLM at official speed
- **Free tier** — 100 credits to run all benchmarks in this repo

## Install

```bash
pip install openai tabulate
python benchmark.py
```

## Benchmarks Included

- TTFT (Time to First Token) by model
- Throughput (tokens/second) by model
- Cost per 1,000 requests projection
- Streaming vs non-streaming comparison
- Multi-region latency test

*Data collected May 2026 from us-east-1. Your mileage may vary.*
