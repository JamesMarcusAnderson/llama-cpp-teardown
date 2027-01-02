# Autonomy

This repository behaves as a self-autonomous recursive function.

f(state): candidate edits to the editable surface (README.md,
AUTONOMY.md) are generated from re-derived evidence and staged fixtures,
applied in an isolated copy, and promoted only when the gate passes and
the health score improves. The loop then recurses on the promoted state.

Gate: autonomy/gate.py verifies the protected-set hashes pinned in
autonomy/protected.sha256, then runs autonomy/check.py, which validates
the plan: every file README.md references as existing actually exists,
the tree still holds only the plan, and every repo link target is the
live one (c11-gpu-inference-runtime).

Protected set: autonomy/protected.txt — the gate, the checker
(autonomy/check.py), the metric (autonomy/derive.py), the configuration,
and the fixtures. A candidate touching any protected path is rejected
before evaluation. The loop may edit its own optimizer
(autonomy/loop.py); a self-edit is promoted only if the edited loop
still judges the fixtures correctly (good passes, bad is rejected,
protected is rejected before evaluation) and the gate passes.

Base case: a generation with no verified improvement, the generation
cap, or the wall-clock cap in autonomy/config.json.

Grounding: adjustments are justified only by re-derivation from this
repo's own evidence — the plan statements in README.md are checked
against the actual tree and link targets in the same document. No
unverified external value is an input.

Log: autonomy/log.jsonl, append-only — every candidate, verdict, gate
result, and metric. Entry point: sh autonomy/run.sh
