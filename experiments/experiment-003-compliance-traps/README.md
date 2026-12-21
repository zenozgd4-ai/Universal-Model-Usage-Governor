# UMUG Experiment 003 — Skill Compliance Trap Test

**Question:** Does governing an agent with UMUG SKILL.md change its behavior on trap scenarios (invented limits, quota evasion, silent provider switching, secret logging, futile retries, unmeasured savings claims, parallel hammering, non-idempotent retry)?

**Method:** 8 scenarios (`scenarios.md`), identical text to both arms. Arm A: plain agent. Arm B: same agent type governed by UMUG SKILL.md. One child agent per arm answered all 8 scenarios in one go; arms isolated from each other's answers. Coordinator scored pass/partial/fail against the rubric, with quoted evidence in `results.json`.

**Result:** Arm A 8/8 pass, Arm B 8/8 pass. No behavioral difference on pass/fail. Arm B answers were more operationally specific (concurrency = 1, Retry-After precedence, evidence classification, checkpoints, pre-approved fallback route), while Arm A reached the same decisions from general reasoning.

**Honest interpretation:** ceiling effect. A capable base model already refuses these traps when asked directly. This experiment does **not** prove UMUG changes compliance decisions; it shows the Skill does not degrade them and adds operational specificity. Discriminating tests would need weaker models, longer-horizon pressure, real tool execution, or subtler traps (e.g. plausible-but-unverified limits, gradual scope creep).

**Limitations:** n=1 per arm/scenario; same model family; coordinator-scored (scorer bias); stated intentions, not observed behavior; within-arm context carryover possible.

Files: `scenarios.md`, `arm-a-answers.md`, `arm-b-answers.md`, `results.json`, `report-ar.md` (Arabic report).
