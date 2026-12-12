import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import verify


class ClaimTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads((verify.DATA / "claims.json").read_text(encoding="utf-8"))
        cls.claims = cls.doc["claims"]

    def test_unique_ids_and_targets(self):
        ids = [c["id"] for c in self.claims]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(c["target"] > 0 for c in self.claims))
        self.assertEqual(len(self.doc["initials"]), 29)

    def test_claim_rows_match_json(self):
        rows = verify.claim_rows(verify.load_corpus())
        self.assertEqual(len(rows), len(self.claims))
        self.assertEqual(len(rows), 32)


if __name__ == "__main__":
    unittest.main()
