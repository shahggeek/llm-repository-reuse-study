"""Regression checks for the public-only reviewer and diagnostic audit aids."""
import json
from pathlib import Path
import sys
import unittest

EXTENSION = Path(__file__).resolve().parents[1] / "replication/2026-12-11"
if EXTENSION.is_dir():
    sys.path.insert(0, str(EXTENSION / "scripts"))
    from verify_reviewer_sample import verify_sample
    from verify_southeastcon_evidence import verify_score_provider_diagnostics


@unittest.skipUnless(EXTENSION.is_dir(), "requires December extension")
class PublicReplicationReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def load(name):
            return json.loads((EXTENSION / name).read_text())
        cls.eligible = load("results/pilot/southeastcon-replication-functional-summary.json")["eligible_checkpoints"]
        cls.models = [x["slug"] for x in load("experiment/config/southeastcon-replication.json")["models"]]
        cls.comparisons = load("results/pilot/southeastcon-reuse-agreement.json")["comparisons"]

    def test_frozen_sample_and_blind_assignment(self):
        self.assertEqual(verify_sample(self.eligible, self.models, self.comparisons), 15)

    def test_sample_verification_ignores_reuse_labels(self):
        comparisons = [dict(row, author_reuse="R0", reviewer_reuse="R3") for row in self.comparisons]
        self.assertEqual(verify_sample(self.eligible, self.models, comparisons), 15)

    def test_swapped_variant_is_detected(self):
        rows = [dict(row) for row in self.comparisons]
        rows[0]["run_id"], rows[1]["run_id"] = rows[1]["run_id"], rows[0]["run_id"]
        with self.assertRaisesRegex(AssertionError, "frozen selection rule"):
            verify_sample(self.eligible, self.models, rows)

    def test_missing_variant_is_detected(self):
        with self.assertRaisesRegex(AssertionError, "Duplicate or missing comparison"):
            verify_sample(self.eligible, self.models, self.comparisons[:-1])

    def test_score_provider_diagnostic_links(self):
        verify_score_provider_diagnostics(EXTENSION)


if __name__ == "__main__":
    unittest.main()
