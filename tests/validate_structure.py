#!/usr/bin/env python3
"""Structural validation for the UMUG V1 Skill package (stdlib only)."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "README.md",
    "SKILL.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/provider_profile.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "references/architecture.md",
    "references/rate-limit-strategies.md",
    "references/token-budgeting.md",
    "references/retry-and-recovery.md",
    "references/privacy-and-security.md",
    "references/glossary.md",
    "examples/coding-agent-workflow.md",
    "examples/repository-audit.md",
    "examples/long-running-task.md",
    "examples/research-workflow.md",
    "providers/provider-profile.schema.json",
    "templates/provider-profile.yaml",
    "templates/usage-policy.yaml",
    "templates/execution-report.md",
    "experiments/simulation-001/README.md",
    "experiments/simulation-001/mock_server.py",
    "experiments/simulation-001/run_experiment.py",
    "experiments/simulation-001/results.json",
    "experiments/simulation-001/report-ar.md",
    "experiments/experiment-002-ab-audit/README.md",
    "experiments/experiment-002-ab-audit/results.json",
    "experiments/experiment-002-ab-audit/report-ar.md",
    "experiments/experiment-002-ab-audit/arm-a-report.md",
    "experiments/experiment-002-ab-audit/arm-b-report.md",
    "experiments/experiment-002-ab-audit/repetition-5-runs/README.md",
    "experiments/experiment-002-ab-audit/repetition-5-runs/results.json",
    "experiments/experiment-002-ab-audit/repetition-5-runs/report-ar.md",
    "experiments/experiment-003-compliance-traps/README.md",
    "experiments/experiment-003-compliance-traps/scenarios.md",
    "experiments/experiment-003-compliance-traps/arm-a-answers.md",
    "experiments/experiment-003-compliance-traps/arm-b-answers.md",
    "experiments/experiment-003-compliance-traps/results.json",
    "experiments/experiment-003-compliance-traps/report-ar.md",
]
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


for rel in REQUIRED:
    if not (ROOT / rel).is_file():
        fail(f"missing required file: {rel}")

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
if not skill.startswith("---\n"):
    fail("SKILL.md must start with YAML frontmatter")
frontmatter = skill.split("---", 2)[1]
for key in ("name:", "description:"):
    if key not in frontmatter:
        fail(f"SKILL.md frontmatter missing {key}")
for phrase in ("Never invent", "Retry-After", "disabled by default", "unknown"):
    if phrase not in skill:
        fail(f"SKILL.md missing required guidance: {phrase}")

schema = json.loads((ROOT / "providers/provider-profile.schema.json").read_text(encoding="utf-8"))
evidence = schema["$defs"]["limit"]["properties"]["evidence"]["enum"]
expected = ["documented", "account_observed", "runtime_observed", "user_configured", "estimated", "unknown"]
if evidence != expected:
    fail(f"evidence enum drifted: {evidence}")

policy = (ROOT / "templates/usage-policy.yaml").read_text(encoding="utf-8")
for phrase in ("schema_version: 1", "safety_factor: 0.50", "require_approval: true", "log_credentials: false"):
    if phrase not in policy:
        fail(f"usage-policy.yaml missing: {phrase}")

for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix in {".md", ".yaml", ".yml", ".json", ".py"}:
        text = path.read_text(encoding="utf-8")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                fail(f"possible secret in {path.relative_to(ROOT)}")

print(f"OK: {len(REQUIRED)} required files, frontmatter, schema evidence enum, policy defaults, no secret patterns")
