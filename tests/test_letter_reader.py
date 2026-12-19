"""Offline unit tests for 305 HackShells EmpowHER letter reader and static demo."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "gemma"))

import letter_reader  # noqa: E402


class TestLetterReader(unittest.TestCase):
    def test_elc_letter_returns_three_actions(self):
        out = letter_reader.answer("ELC letter says my School Readiness case needs documents by Friday. ZIP 33142.")
        self.assertIn("Early Learning Coalition of Miami-Dade/Monroe", out)
        self.assertIn("1.", out)
        self.assertIn("2.", out)
        self.assertIn("3.", out)
        self.assertIn("not an eligibility decision", out)

    def test_dcf_access_letter_detection(self):
        out = letter_reader.answer("DCF ACCESS renewal notice for SNAP benefits.")
        self.assertIn("DCF ACCESS", out)

    def test_crisis_routing_english_spanish_haitian_creole(self):
        en = letter_reader.answer("I am unsafe and scared tonight", lang="en")
        es = letter_reader.answer("Hay abuso y golpe en casa", lang=letter_reader.detect_lang("Cómo pedir ayuda por abuso", ""))
        ht = letter_reader.answer("Gen vyolans ak danje", lang=letter_reader.detect_lang("Kijan mwen ka jwenn èd pou pitit mwen", ""))
        for msg in (en, es, ht):
            self.assertIn("911", msg)
            self.assertIn("1-800-962-2873", msg)
            self.assertIn("305-631-4211", msg)

    def test_static_demo_exists_and_has_crisis_numbers(self):
        demo_html = (ROOT / "demo" / "index.html").read_text(encoding="utf-8")
        self.assertIn("911", demo_html)
        self.assertGreater(len(demo_html), 500)


if __name__ == "__main__":
    unittest.main()
