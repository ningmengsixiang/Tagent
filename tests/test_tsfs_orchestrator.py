import json
import tempfile
import unittest
from pathlib import Path

from scripts.tsfs_orchestrator import validate_plan, topological_order, init_feature


class OrchestratorTests(unittest.TestCase):
    def write_plan(self, root, tasks):
        path = root / "tasks.json"
        path.write_text(json.dumps({"feature_id": "FEAT-X", "tasks": tasks}), encoding="utf-8")
        return path

    def task(self, task_id, deps=None):
        return {"id": task_id, "role": "implementer", "title": task_id,
                "depends_on": deps or [], "allowed_paths": ["src/**"],
                "acceptance_criteria": ["AC-1"], "verification": ["pytest"], "risk": "R1"}

    def test_valid_dag_and_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.write_plan(Path(tmp), [self.task("TASK-1"), self.task("TASK-2", ["TASK-1"])])
            self.assertEqual(validate_plan(path), [])
            self.assertEqual(topological_order(path), ["TASK-1", "TASK-2"])

    def test_unknown_dependency_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.write_plan(Path(tmp), [self.task("TASK-1", ["TASK-MISSING"])])
            self.assertTrue(any("unknown dependency" in x for x in validate_plan(path)))

    def test_cycle_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.write_plan(Path(tmp), [self.task("TASK-1", ["TASK-2"]), self.task("TASK-2", ["TASK-1"])])
            self.assertTrue(any("cycle" in x for x in validate_plan(path)))

    def test_duplicate_ids_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.write_plan(Path(tmp), [self.task("TASK-1"), self.task("TASK-1")])
            self.assertTrue(any("unique" in x for x in validate_plan(path)))


if __name__ == "__main__":
    unittest.main()
