import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "tsfs.py"
spec = importlib.util.spec_from_file_location("tsfs", SCRIPT)
tsfs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tsfs)

class ControlPlaneTests(unittest.TestCase):
    def test_state_initialization(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / ".tsfs" / "state.json"
            self.assertEqual(tsfs.init_state(state), 0)
            self.assertEqual(json.loads(state.read_text())["status"], "DRAFT")

    def test_approval_requires_approver(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / "state.json"
            tsfs.init_state(state)
            data = json.loads(state.read_text())
            data["status"] = "PLAN_READY"
            state.write_text(json.dumps(data))
            self.assertEqual(tsfs.transition(state, "APPROVED", None, ""), 1)

    def test_invalid_transition_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / "state.json"
            tsfs.init_state(state)
            self.assertEqual(tsfs.transition(state, "RELEASED", "release-manager", "test"), 1)

    def test_valid_approval_transition(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / "state.json"
            tsfs.init_state(state)
            data = json.loads(state.read_text())
            data["status"] = "PLAN_READY"
            state.write_text(json.dumps(data))
            self.assertEqual(tsfs.transition(state, "APPROVED", "engineering-owner", "reviewed"), 0)
            self.assertEqual(json.loads(state.read_text())["status"], "APPROVED")

if __name__ == "__main__":
    unittest.main()
