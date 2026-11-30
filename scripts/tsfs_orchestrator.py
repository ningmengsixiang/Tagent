#!/usr/bin/env python3
"""TSFS-AE deterministic orchestration scaffold; no LLM/provider execution."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates" / "feature"
VALID_ROLES = {"product-analyst", "architect", "planner", "implementer", "qa", "release"}
VALID_RISKS = {"R0", "R1", "R2", "R3"}


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read JSON {path}: {exc}") from exc


def validate_plan(path: Path) -> list[str]:
    data = load_json(path)
    errors: list[str] = []
    feature_id = data.get("feature_id")
    if not isinstance(feature_id, str) or not feature_id.startswith("FEAT-"):
        errors.append("feature_id must start with FEAT-")
    tasks = data.get("tasks")
    if not isinstance(tasks, list) or not tasks:
        return errors + ["tasks must be a non-empty array"]
    ids = [t.get("id") for t in tasks if isinstance(t, dict)]
    if len(ids) != len(tasks):
        errors.append("every task must be an object")
    if len(ids) != len(set(ids)):
        errors.append("task IDs must be unique")
    known = set(ids)
    graph: dict[str, list[str]] = {}
    for i, task in enumerate(tasks):
        if not isinstance(task, dict):
            continue
        tid = task.get("id", f"index-{i}")
        for field in ("id", "title", "role", "depends_on", "allowed_paths", "acceptance_criteria", "verification"):
            if field not in task:
                errors.append(f"{tid}: missing {field}")
        if task.get("role") not in VALID_ROLES:
            errors.append(f"{tid}: invalid role {task.get('role')!r}")
        if task.get("risk", "R1") not in VALID_RISKS:
            errors.append(f"{tid}: invalid risk")
        deps = task.get("depends_on", [])
        if not isinstance(deps, list):
            errors.append(f"{tid}: depends_on must be an array")
            deps = []
        for dep in deps:
            if dep not in known:
                errors.append(f"{tid}: unknown dependency {dep}")
            if dep == task.get("id"):
                errors.append(f"{tid}: task cannot depend on itself")
        for field in ("allowed_paths", "acceptance_criteria", "verification"):
            if not isinstance(task.get(field), list) or not task[field]:
                errors.append(f"{tid}: {field} must be a non-empty array")
        graph[tid] = deps
    # DFS cycle detection
    visiting, visited = set(), set()
    def visit(node: str):
        if node in visiting:
            errors.append(f"dependency cycle detected at {node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for dep in graph.get(node, []):
            if dep in graph:
                visit(dep)
        visiting.remove(node)
        visited.add(node)
    for node in graph:
        visit(node)
    return errors


def topological_order(path: Path) -> list[str]:
    data = load_json(path)
    remaining = {t["id"]: set(t.get("depends_on", [])) for t in data["tasks"]}
    order: list[str] = []
    while remaining:
        ready = sorted(k for k, deps in remaining.items() if not deps)
        if not ready:
            raise ValueError("task graph contains a cycle or unresolved dependency")
        order.extend(ready)
        for key in ready:
            remaining.pop(key)
        for deps in remaining.values():
            deps.difference_update(ready)
    return order


def init_feature(feature_id: str, title: str, dest: Path) -> int:
    if not feature_id.startswith("FEAT-") or any(c not in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_" for c in feature_id):
        print("FAIL: feature id must use FEAT- prefix and alphanumeric/hyphen characters")
        return 1
    if dest.exists():
        print(f"FAIL: refusing to overwrite existing feature directory: {dest}")
        return 1
    shutil.copytree(TEMPLATE, dest)
    tasks = json.loads((ROOT / "templates/feature/tasks.json").read_text(encoding="utf-8"))
    tasks["feature_id"] = feature_id
    (dest / "tasks.json").write_text(json.dumps(tasks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (dest / "orchestration.json").write_text(json.dumps({
        "feature_id": feature_id, "title": title, "status": "DRAFT",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "approvals": [], "tasks": {t["id"]: "NOT_RUN" for t in tasks["tasks"]},
        "history": [{"event": "initialized", "at": datetime.now(timezone.utc).isoformat()}]
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Created Feature Bundle: {dest}")
    return 0


def approve(path: Path, gate: str, approver: str, note: str) -> int:
    if not approver.strip():
        print("FAIL: approver is required")
        return 1
    data = load_json(path)
    if gate not in {"specification", "implementation", "release"}:
        print("FAIL: gate must be specification, implementation or release")
        return 1
    data.setdefault("approvals", []).append({
        "gate": gate, "approver": approver, "note": note,
        "at": datetime.now(timezone.utc).isoformat()
    })
    data.setdefault("history", []).append({"event": "approval-recorded", "gate": gate, "approver": approver})
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Recorded {gate} approval by {approver}; this records an approval and does not execute work.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="TSFS-AE Orchestrator V2 scaffold")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("init-feature")
    p.add_argument("feature_id"); p.add_argument("--title", default="New Feature")
    p.add_argument("--dest", type=Path)
    p = sub.add_parser("validate-plan"); p.add_argument("path", type=Path)
    p = sub.add_parser("run"); p.add_argument("path", type=Path); p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("status"); p.add_argument("path", type=Path)
    p = sub.add_parser("approve"); p.add_argument("path", type=Path)
    p.add_argument("--gate", required=True); p.add_argument("--approver", required=True); p.add_argument("--note", default="")
    args = parser.parse_args()
    try:
        if args.command == "init-feature":
            dest = args.dest or ROOT / "docs/features" / args.feature_id
            return init_feature(args.feature_id, args.title, dest)
        if args.command == "validate-plan":
            errors = validate_plan(args.path)
            for error in errors: print("FAIL:", error)
            if not errors: print("PASS: task plan structure and DAG are valid")
            return 1 if errors else 0
        if args.command == "run":
            errors = validate_plan(args.path)
            if errors:
                for error in errors: print("FAIL:", error)
                return 1
            if not args.dry_run:
                print("BLOCKED: no execution provider is configured; use --dry-run or install a host adapter.")
                return 2
            print("DRY-RUN ONLY — no agent was invoked and no files were changed.")
            for index, task_id in enumerate(topological_order(args.path), 1):
                print(f"{index}. {task_id}")
            return 0
        if args.command == "status":
            data = load_json(args.path)
            print(json.dumps(data, ensure_ascii=False, indent=2))
            return 0
        if args.command == "approve":
            return approve(args.path, args.gate, args.approver, args.note)
    except (ValueError, KeyError, TypeError) as exc:
        print(f"FAIL: {exc}")
        return 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
