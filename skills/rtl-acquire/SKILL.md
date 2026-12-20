---
name: rtl-acquire
description: Acquire and screen many RTL designs for a training corpus, run synthesis-only expansion, deduplicate and validate candidates, and gate publication when the user asks to grow a pre-layout corpus. Use signoff-loop for one design to GDS.
---

# RTL Acquire

Grow a candidate RTL corpus through the upstream R2G workflow. This skill requires a checkout of [ShenShan123/r2g-skills](https://github.com/ShenShan123/r2g-skills); this package does not include its acquisition engine, scripts, or EDA tools. Inspect and follow the checkout's current `r2g-skills/rtl-acquire/SKILL.md` before acting.

## Workflow

Keep the flow artifact-first: acquire -> expand (synthesis only) -> repair -> validate -> publish. Treat workspace manifests and ledgers as authoritative state. Do not run place-and-route in this workflow; promote a selected design to `signoff-loop` when the user wants GDS and physical signoff. Use `def-graph` only for datasets from signed-off physical artifacts.

For large-scale acquisition, use the upstream rtl-expander contract. Import only a certified snapshot through its designated importer; do not read live frontiers, queues, mutable manifests, or partially completed rounds as a release corpus. Preserve repository revision, source bytes, license and provenance. Exclude candidates that fail the explicit policy; do not relabel cost-deferred or oversized designs as RTL correctness failures.

Before network-scale search, cloning, or publication, state the proposed scope, source/license policy, output location and resource cost. Proceed only within the user's request and existing repository policy. Never publish source or derived corpus material unless its license and destination allow it. Use deterministic scripts for screening, repair, deduplication and manifest updates; do not hand-edit generated ledgers unless upstream instructions require it.

Report counts by stage, exclusions with reasons, artifacts, unresolved failures, and whether the publication gate passed. A successful synthesis screen is pre-layout evidence, not proof of physical signoff or design correctness.
