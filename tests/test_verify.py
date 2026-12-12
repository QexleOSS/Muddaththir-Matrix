import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import verify


class VerifyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = verify.load_corpus()

    def test_corpus_shape(self):
        self.assertEqual(len(self.c.suras) - 1, 114)
        self.assertEqual(sum(len(self.c.suras[s]) for s in range(1, 115)), 6236)
        self.assertEqual(len(self.c.prefixed), 112)

    def test_basmala(self):
        self.assertEqual(verify.letter_count(verify.BASMALA), 19)
        self.assertEqual(verify.rasm(self.c.suras[2][0]), "الم")

    def test_basmala_inside_27_30(self):
        self.assertIn(verify.rasm(verify.BASMALA), verify.rasm(self.c.suras[27][29]))

    def test_qaf(self):
        self.assertEqual(verify.rasm(verify.sura_text(self.c, 50)).count("ق"), 57)
        self.assertEqual(verify.rasm(verify.sura_text(self.c, 42)).count("ق"), 57)

    def test_hm_aggregate(self):
        self.assertEqual(sum(verify.hm_total(self.c, s) for s in range(40, 47)), 2147)

    def test_rahim_opens_without_9_128(self):
        self.assertEqual(verify.tokens_containing(self.c.text(), "رحيم"), 115)
        clipped = self.c.text().replace(self.c.suras[9][127], "", 1)
        self.assertEqual(verify.tokens_containing(clipped, "رحيم"), 114)


if __name__ == "__main__":
    unittest.main()
