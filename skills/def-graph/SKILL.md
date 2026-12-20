---
name: def-graph
description: Build and independently verify graph or image datasets from already signed-off physical design outputs when the user asks for ML-ready layout data. Use signoff-loop to produce missing physical artifacts; this workflow does not run place and route.
---

# DEF Graph

Convert already signed-off physical design artifacts into the upstream R2G graph or image datasets. This skill requires a checkout of [ShenShan123/r2g-skills](https://github.com/ShenShan123/r2g-skills), its scripts and, for graph assembly, a compatible PyTorch/PyG environment. This package contains the instructions, not the dataset engine. Read the checkout's current `r2g-skills/def-graph/SKILL.md` before acting.

## Workflow

1. Locate the intended design run and establish its platform from explicit user input and run provenance. Inspect for required DEF/ODB/LEF/liberty/SPEF and signoff reports. A final DEF by itself is not evidence of signoff.
2. Apply the upstream signoff gate. If required evidence is missing or dirty, stop dataset construction and route the user to `signoff-loop`; do not treat a failed gate as a warning to bypass. Honor explicit upstream gate modes and record any allowed downgrade.
3. Run the requested upstream graph or image stages using their documented environment and output location. Do not edit or reinterpret physical outputs to force labels. Keep stage-appropriate feature/label boundaries; do not leak downstream information into causal stage data.
4. Run the independent dataset verifier and preserve its reports/manifests. Report verified views, design/platform provenance, incomplete optional stages, and any failed checks. Generated data is not verified until the verifier actually passes.

Use the explicit upstream scripts for dataset assembly. If the graph Python environment is missing, explain the prerequisite and hand off to `eda-install` or the upstream setup guide. Do not run place-and-route here; the input-producing flow is `signoff-loop`.
