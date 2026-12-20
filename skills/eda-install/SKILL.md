---
name: eda-install
description: Set up and verify the open-source RTL-to-GDS EDA tools used by the R2G workflows when the user asks to provision a machine or a required tool is missing. Start with a dry run and report disk, platform, and install-channel constraints.
---

# EDA Install

Provision the upstream R2G EDA toolchain only when the user asks for setup or an R2G workflow is blocked by missing tools. This skill does not implement the installer. It requires a checkout of [ShenShan123/r2g-skills](https://github.com/ShenShan123/r2g-skills) at a reviewed revision; this package contains the instructions, not the installer scripts or EDA binaries.

## Workflow

1. Locate the checkout and inspect its current `r2g-skills/eda-install/` and top-level `r2g-skills/bootstrap.sh`. Do not assume commands in another checkout match. On a platform the upstream installer does not support, stop and explain the limitation; the upstream project targets Linux x86_64.
2. Run the upstream bootstrap in `--dry-run` mode first. Summarize detected tools, missing tiers, install destinations, free-space needs, and any strict platform checks. The dry run must install nothing.
3. Explain any large downloads, PDK/tool installation, repository edits, or required elevation. Obtain user authorization for installation before running the mutating command. Never disable security controls or expose API keys. Let the user complete sign-in or administrator prompts.
4. Run only the selected tiers/platforms. Preserve existing installations and user overrides. Do not quietly select a partial tier set when the requested R2G use needs more tiers; state which capability would be absent.
5. Verify with the upstream environment checker and platform capability checks. Report each tool and platform as verified, missing, optional, or unverified. Never infer signoff readiness from binary presence alone.

Use upstream `r2g-skills/eda-install/SKILL.md` and its current scripts as the operational source of truth. Read it before setup because platform policy and installer behavior can change. Do not continue if the checkout is missing or the dry-run result is unclear.
