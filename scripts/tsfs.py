#!/usr/bin/env python3
"""TSFS-AE local quality-control CLI. Python 3.10+, standard library only."""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "AGENTS.md", ".agent/constitution.md", ".agent/operating-rules.md",
    ".agent/quality-policy.md", ".agent/control-plane.yml",
    "docs/standard/01-lifecycle.md", "templates/prd.md",
    "templates/feature/spec.md", "templates/feature/plan.md",
    "templates/feature/tasks.md", "templates/feature/tests.md",
    "templates/feature/traceability.csv",
]
SKILLS = [
    "skills/01-requirement-to-prd/SKILL.md",
    "skills/02-design-and-plan/SKILL.md",
    "skills/03-implement-and-verify/SKILL.md",
    "skills/04-bugfix-and-refactor/SKILL.md",
]
TRACE_COLUMNS = {
    "requirement_id", "acceptance_criteria_id", "task_id",
    "test_case_id", "code_reference", "evidence", "status",
}
STATUSES = [
    "DRAFT", "ANALYZING", "SPEC_READY", "PLAN_READY", "APPROVED",
    "IMPLEMENTING", "VERIFYING", "CONVERGING", "READY_FOR_RELEASE",
    "RELEASED", "BLOCKED",
]
TRANSITIONS = {
    "DRAFT": {"ANALYZING", "BLOCKED"},
    "ANALYZING": {"SPEC_READY", "BLOCKED"},
    "SPEC_READY": {"PLAN_READY", "ANALYZING", "BLOCKED"},
    "PLAN_READY": {"APPROVED", "SPEC_READY", "BLOCKED"},
    "APPROVED": {"IMPLEMENTING", "PLAN_READY", "BLOCKED"},
    "IMPLEMENTING": {"VERIFYING", "BLOCKED"},
    "VERIFYING": {"CONVERGING", "IMPLEMENTING", "BLOCKED"},
    "CONVERGING": {"READY_FOR_RELEASE", "IMPLEMENTING", "BLOCKED"},
    "READY_FOR_RELEASE": {"RELEASED", "CONVERGING", "BLOCKED"},
    "RELEASED": set(),
    "BLOCKED": {"ANALYZING", "SPEC_READY", "PLAN_READY", "IMPLEMENTING", "VERIFYING"},
}

def report(errors: list[str], warnings: list[str] | None = None) -> int:
    warnings = warnings or []
    for item in errors:
        print(f"FAIL: {item}")
    for item in warnings:
        print(f"WARN: {item}")
    if not errors:
        print("PASS: all requested TSFS-AE checks passed")
    print(f"Summary: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0

def check_repo(root: Path) -> int:
    errors, warnings = [], []
    for rel in REQUIRED + SKILLS:
        if not (root / rel).is_file():
            errors.append(f"missing required file: {rel}")
    for rel in SKILLS:
        p = root / rel
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        if not text.startswith("---"):
            errors.append(f"{rel}: missing YAML frontmatter")
        else:
            head = text.split("---", 2)[1]
            for key in ("name:", "description:"):
                if key not in head:
                    errors.append(f"{rel}: frontmatter missing {key[:-1]}")
    schema = root / "schemas/document-frontmatter.schema.json"
    if schema.exists():
        try:
            json.loads(schema.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"invalid document frontmatter JSON schema: {exc}")
    else:
        warnings.append("schemas/document-frontmatter.schema.json not found")
    return report(errors, warnings)

def check_feature(path: Path) -> int:
    errors, warnings = [], []
    required = ["spec.md", "plan.md", "tasks.md", "tests.md", "traceability.csv"]
    for name in required:
        if not (path / name).is_file():
            errors.append(f"missing feature artifact: {path / name}")
    if errors:
        return report(errors, warnings)
    spec = (path / "spec.md").read_text(encoding="utf-8")
    for heading in ("## 目标", "## 范围", "## 验收标准"):
        if heading not in spec:
            errors.append(f"spec.md missing required section: {heading}")
    ac_ids = set(re.findall(r"\bAC-\d+\b", spec))
    if not ac_ids:
        errors.append("spec.md must define at least one AC-NNN acceptance criterion")
    tests = (path / "tests.md").read_text(encoding="utf-8")
    test_ids = set(re.findall(r"\bTC-\d+\b", tests))
    if not test_ids:
        errors.append("tests.md must define at least one TC-NNN test case")
    with (path / "traceability.csv").open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        headers = set(reader.fieldnames or [])
        missing = TRACE_COLUMNS - headers
        if missing:
            errors.append("traceability.csv missing columns: " + ", ".join(sorted(missing)))
        rows = list(reader)
    if not rows:
        errors.append("traceability.csv has no data rows")
    for i, row in enumerate(rows, start=2):
        if row.get("acceptance_criteria_id") and row["acceptance_criteria_id"] not in ac_ids:
            errors.append(f"traceability.csv row {i}: unknown AC {row['acceptance_criteria_id']}")
        if row.get("test_case_id") and row["test_case_id"] not in test_ids:
            errors.append(f"traceability.csv row {i}: unknown test {row['test_case_id']}")
        if row.get("status", "").upper() not in {"OPEN", "IN_PROGRESS", "PASS", "FAIL", "BLOCKED", "NOT_RUN"}:
            errors.append(f"traceability.csv row {i}: invalid status {row.get('status')!r}")
    return report(errors, warnings)

def check_traceability(path: Path) -> int:
    errors = []
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = TRACE_COLUMNS - set(reader.fieldnames or [])
        if missing:
            errors.append("missing columns: " + ", ".join(sorted(missing)))
            return report(errors)
        rows = list(reader)
    seen = set()
    for i, row in enumerate(rows, start=2):
        key = (row["requirement_id"], row["acceptance_criteria_id"], row["task_id"], row["test_case_id"])
        if key in seen:
            errors.append(f"row {i}: duplicate traceability tuple {key}")
        seen.add(key)
        for field in ("requirement_id", "acceptance_criteria_id", "task_id", "test_case_id"):
            if not row[field].strip():
                errors.append(f"row {i}: {field} is empty")
        if row["status"].upper() == "PASS" and not row["evidence"].strip():
            errors.append(f"row {i}: PASS requires evidence reference")
    return report(errors)

def init_state(path: Path) -> int:
    if path.exists():
        return report([f"state file already exists; refusing to overwrite: {path}"])
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {"standard": "TSFS-AE", "status": "DRAFT", "history": [{"status": "DRAFT", "note": "initialized"}]}
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Created {path}")
    return 0

def transition(path: Path, target: str, approver: str | None, note: str) -> int:
    if not path.exists():
        return report([f"state file not found: {path}; run 'state-init' first"])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return report([f"cannot read state file: {exc}"])
    current = data.get("status")
    if target not in STATUSES:
        return report([f"unknown target state: {target}"])
    if target not in TRANSITIONS.get(current, set()):
        return report([f"transition not allowed: {current} -> {target}"])
    if target in {"APPROVED", "READY_FOR_RELEASE", "RELEASED"} and not (approver and approver.strip()):
        return report([f"transition to {target} requires --approver"])
    data["status"] = target
    data.setdefault("history", []).append({"status": target, "approver": approver, "note": note})
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"State transition: {current} -> {target}")
    return 0

def main() -> int:
    parser = argparse.ArgumentParser(description="TSFS-AE engineering control CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("validate", help="validate this TSFS-AE repository")
    p.add_argument("--root", type=Path, default=ROOT)
    p = sub.add_parser("feature", help="validate a feature document bundle")
    p.add_argument("path", type=Path)
    p = sub.add_parser("traceability", help="validate a traceability CSV")
    p.add_argument("path", type=Path)
    p = sub.add_parser("state-init", help="create a project state file")
    p.add_argument("--path", type=Path, default=ROOT / ".tsfs/state.json")
    p = sub.add_parser("transition", help="apply a guarded lifecycle transition")
    p.add_argument("target", choices=STATUSES)
    p.add_argument("--path", type=Path, default=ROOT / ".tsfs/state.json")
    p.add_argument("--approver")
    p.add_argument("--note", default="")
    args = parser.parse_args()
    if args.command == "validate":
        return check_repo(args.root.resolve())
    if args.command == "feature":
        return check_feature(args.path.resolve())
    if args.command == "traceability":
        return check_traceability(args.path.resolve())
    if args.command == "state-init":
        return init_state(args.path.resolve())
    if args.command == "transition":
        return transition(args.path.resolve(), args.target, args.approver, args.note)
    return 2

if __name__ == "__main__":
    sys.exit(main())
