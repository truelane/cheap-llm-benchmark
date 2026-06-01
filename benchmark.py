#!/usr/bin/env python3
"""LLM API Benchmark — measure TTFT, throughput, and cost across models via Global API."""

import os, time, statistics
from openai import OpenAI

DEFAULT_BASE = "https://global-apis.com/v1"
DEFAULT_MODELS = ["deepseek-ai/DeepSeek-V4-Flash", "qwen3-32b", "glm-5", "kimi-k2.5"]

class BenchmarkResult:
    def __init__(self, model, ttft_ms, tokens, total_ms):
        self.model = model
        self.ttft_ms = ttft_ms
        self.tokens = tokens
        self.total_ms = total_ms
        self.tps = tokens / (total_ms / 1000) if total_ms > 0 else 0

def run_benchmark(models=None, base_url=None, api_key=None, rounds=30, prompt=None):
    client = OpenAI(api_key=api_key or os.environ.get("GLOBAL_API_KEY", ""), base_url=base_url or DEFAULT_BASE)
    models = models or DEFAULT_MODELS
    prompt = prompt or "Write a Python function to merge two sorted arrays. Explain your approach."

    all_results = []

    for model in models:
        print(f"\nBenchmarking {model} ({rounds} rounds)...")
        model_results = []

        for i in range(rounds):
            try:
                start = time.time()
                first_token_time = None
                full_text = ""

                stream = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": prompt}],
                    stream=True,
                    max_tokens=500,
                )

                for chunk in stream:
                    if chunk.choices and chunk.choices[0].delta.content:
                        if first_token_time is None:
                            first_token_time = time.time()
                        full_text += chunk.choices[0].delta.content

                end = time.time()
                ttft = (first_token_time - start) * 1000 if first_token_time else 0
                tokens = len(full_text.split())
                total_ms = (end - start) * 1000

                model_results.append(BenchmarkResult(model, ttft, tokens, total_ms))
                print(f"  Round {i+1}/{rounds}: TTFT={ttft:.0f}ms Tokens={tokens} TPS={tokens/(total_ms/1000):.1f}")

            except Exception as e:
                print(f"  Round {i+1} failed: {e}")

        if model_results:
            avg_ttft = statistics.mean([r.ttft_ms for r in model_results])
            avg_tps = statistics.mean([r.tps for r in model_results])
            print(f"  {model} avg: TTFT={avg_ttft:.0f}ms TPS={avg_tps:.1f}")
            all_results.append((model, model_results))

    return all_results

def print_summary(all_results):
    from tabulate import tabulate
    table = []
    for model, results in all_results:
        avg_ttft = statistics.mean([r.ttft_ms for r in results])
        avg_tps = statistics.mean([r.tps for r in results])
        avg_tokens = statistics.mean([r.tokens for r in results])
        table.append([model, f"{avg_ttft:.0f}ms", f"{avg_tps:.1f}", f"{avg_tokens:.0f}"])

    print("\n" + tabulate(table, headers=["Model", "Avg TTFT", "Avg TPS", "Avg Tokens"], tablefmt="grid"))

if __name__ == "__main__":
    results = run_benchmark()
    print_summary(results)
