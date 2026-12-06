"""Local smoke tests using synthetic evidence; no network or AI model calls."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "TITAN-WORKFLOW.py"


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.record = self.root / "titan-work.json"
        self.evidence = self.root / "sample.txt"
        self.evidence.write_bytes(b"Approved test total: 125\n")

    def command(self, *args, code=0):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), *args], cwd=self.root,
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result

    def start(self):
        self.command("init", "--task", "Synthetic evidence check")

    def track(self):
        self.command("track", "sample.txt", "--id", "sample", "--quote", "125")

    def summary(self, code=0):
        return json.loads(self.command("check", "--json", code=code).stdout)

    def test_initialize_record(self):
        self.start()
        data = json.loads(self.record.read_text(encoding="utf-8"))
        self.assertEqual(data["task"], "Synthetic evidence check")
        self.assertEqual(data["evidence"], [])
        self.command("init", "--task", "Replacement", code=2)
        self.assertEqual(json.loads(self.record.read_text(encoding="utf-8")), data)

    def test_track_and_verify_hash(self):
        self.start()
        self.track()
        entry = json.loads(self.record.read_text(encoding="utf-8"))["evidence"][0]
        self.assertEqual(entry["sha256"], hashlib.sha256(self.evidence.read_bytes()).hexdigest())
        result = self.summary()
        self.assertEqual(result["counts"]["evidence"], 1)
        self.assertEqual(result["problems"], [])

    def test_changed_evidence_fails(self):
        self.start()
        self.track()
        self.evidence.write_bytes(b"Approved test total: 126\n")
        result = self.summary(code=1)
        self.assertTrue(any("changed" in issue for issue in result["problems"]))

    def test_missing_evidence_fails(self):
        self.start()
        self.track()
        self.evidence.unlink()
        self.assertTrue(any("missing" in issue for issue in self.summary(code=1)["problems"]))

    def test_wrong_quote_is_rejected(self):
        self.start()
        result = self.command("track", "sample.txt", "--id", "sample", "--quote", "999", code=2)
        self.assertIn("quoted passage", result.stderr)
        self.assertEqual(self.summary()["counts"]["evidence"], 0)

    def test_unresolved_reference_fails(self):
        self.start()
        data = json.loads(self.record.read_text(encoding="utf-8"))
        data["findings"].append({"id": "F1", "claim": "Synthetic claim", "evidence": ["missing"]})
        self.record.write_text(json.dumps(data), encoding="utf-8")
        self.assertTrue(any("has no record" in issue for issue in self.summary(code=1)["problems"]))

    def test_open_question_is_not_integrity_failure(self):
        self.start()
        data = json.loads(self.record.read_text(encoding="utf-8"))
        data["open"].append({"id": "Q1", "question": "Was the task accepted?"})
        self.record.write_text(json.dumps(data), encoding="utf-8")
        result = self.summary()
        self.assertEqual(result["problems"], [])
        self.assertEqual(result["open_questions"][0]["id"], "Q1")


if __name__ == "__main__":
    unittest.main()
