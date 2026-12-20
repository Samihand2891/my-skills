---
name: signoff-loop
description: Run an open-source EDA flow from RTL or a hardware specification through synthesis, place and route, and DRC/LVS/RCX signoff when the user requests physical implementation, PPA iteration, or flow diagnosis. Requires the upstream R2G checkout and supported Linux EDA tools.
---

# Signoff Loop

Guide one or more designs through the upstream R2G RTL-to-GDS flow. This skill requires a checkout of [ShenShan123/r2g-skills](https://github.com/ShenShan123/r2g-skills), its scripts and supported EDA tools; this package does not contain them. Read the checkout's current `r2g-skills/signoff-loop/SKILL.md` and flow scripts before every run because their interfaces and platform policies can change.

## Workflow

1. Inspect the target RTL/spec, top module, constraints, existing project metadata and repository instructions. Preserve the user's RTL and unrelated working changes. Clarify the intended platform, clock/constraints, objective (area, timing, power, or balance), and scope when not already supplied.
2. Check the upstream R2G environment. If required tools are missing, hand off to `eda-install`; do not improvise an installation. Confirm the platform has the required signoff collateral. A detected tool alone does not establish a signoff-capable platform.
3. Run the smallest representative design first when the user requests a larger campaign. Follow upstream stage scripts and retain logs, metadata and reports. For diagnosis, separate RTL/design failures from tool, environment and flow failures; cite the actual report/error.
4. Treat repair recipes as hypotheses until the tools and independent checks verify them. Re-run from the correct stage, inspect changed artifacts, and preserve run provenance. Never let the model declare a pass.
5. Claim a design passed only when required upstream DRC/LVS/flow gates report a clean or explicitly permitted result and RCX artifacts are verified where required. Missing, crashed, skipped-required, stale, or timed-out checks are not clean passes. Record timing/PPA with the constraints and platform that produced it.

The signed-off DEF/LEF/SPEF outputs can feed `def-graph`; do not build a physical dataset from a merely generated DEF. Report output paths, platform, constraints, tool versions, stages completed, DRC/LVS/RCX verdicts, PPA and remaining limitations. Ask before costly multi-design campaigns or mutating the user's RTL; routine runs within an explicit request may follow the repository's approval rules.
