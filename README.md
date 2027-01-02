# llama-cpp-teardown

Plan: reverse-engineering [llama.cpp](https://github.com/ggml-org/llama.cpp)'s performance techniques — in our own words — and reimplementing the ideas from scratch in [Verum](https://github.com/JamesMarcusAnderson/c11-gpu-inference-runtime). This repository currently holds only this plan; no teardown artifacts have been produced yet.

llama.cpp is MIT-licensed (Copyright (c) 2023-2026 The ggml authors). We study it, we credit it, we copy no code: every technique lands in Verum as original C11 written from the idea, not the source.

## Planned contents
- `findings.md` — technique-by-technique teardown of the ggml CPU kernels, threading, KV cache, and prefill path, each mapped to the Verum code it challenges. Not yet written.
- The steal list — the top techniques ranked by measured gain, each feeding a Verum PERF-QUEUE item. To be compiled once measurements exist.
- Benchmarks — same model, same box, both engines, reproducible numbers. To be run and recorded here.

## Method
Read the source. Measure both engines. Write the idea down in our own words. Reimplement from scratch. Gate on token-for-token identical output. Credit the source.
