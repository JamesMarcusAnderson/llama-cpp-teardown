# llama-cpp-teardown

Reverse-engineering [llama.cpp](https://github.com/ggml-org/llama.cpp)'s performance techniques — in our own words — and reimplementing the ideas from scratch in [Verum](https://github.com/JamesMarcusAnderson/Verum-Bespoke-Singularity).

llama.cpp is MIT-licensed (Copyright (c) 2023-2026 The ggml authors). We study it, we credit it, we copy no code: every technique lands in Verum as original C11 written from the idea, not the source.

## What lives here
- `findings.md` — technique-by-technique teardown of the ggml CPU kernels, threading, KV cache, and prefill path, each mapped to the Verum code it challenges.
- The steal list — the top techniques ranked by measured gain, each feeding a Verum PERF-QUEUE item.
- Benchmarks — same model, same box, both engines, reproducible numbers.

## Method
Read the source. Measure both engines. Write the idea down in our own words. Reimplement from scratch. Gate on token-for-token identical output. Credit the source.
