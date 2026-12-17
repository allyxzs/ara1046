import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from guia_agua_potavel.core import DEMO, grafico_svg, guide  # noqa: E402
from guia_agua_potavel.i18n import I18N  # noqa: E402
from guia_agua_potavel.web import page_html  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestGuide(unittest.TestCase):
    def test_demo_trail(self):
        r = guide(DEMO)
        self.assertIn("flush_taps_after_outage", r["steps"])
        self.assertIn("filter_before_drinking", r["steps"])
        self.assertEqual(r["storage_verdict"], "use_soon")

    def test_official_notice_wins_and_high_risk(self):
        r = guide({**DEMO, "official_notice": True})
        self.assertEqual(r["steps"][0], "follow_official_notice")
        self.assertEqual(r["risk_level"], "high")

    def test_river_untreated(self):
        r = guide({**DEMO, "source": "river", "clear": False})
        self.assertIn("do_not_drink_untreated", r["steps"])
        self.assertIn("boil_one_minute", r["steps"])

    def test_old_storage_discarded(self):
        r = guide({**DEMO, "stored_hours": 72})
        self.assertEqual(r["storage_verdict"], "discard")

    def test_validation(self):
        with self.assertRaises(ValueError):
            guide({"source": "moon"})
        with self.assertRaises(ValueError):
            guide({"stored_hours": -1})

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("ARA 1046", grafico_svg())

    def test_i18n_same_keys_and_page(self):
        keys = set(I18N["en"])
        for lang in ("pt", "es"):
            self.assertEqual(set(I18N[lang]), keys)
        page = page_html()
        for want in ("localStorage", 'data-lang="en"', 'data-lang="pt"',
                     'data-lang="es"', "Guia de Água", "Guía de Agua"):
            self.assertIn(want, page)

    def test_step_codes_all_translated(self):
        r = guide({"source": "river", "clear": False, "odor_or_taste": True,
                   "official_notice": True, "stored_hours": 72,
                   "vulnerable_person": True})
        for step in r["steps"]:
            for lang in ("en", "pt", "es"):
                self.assertIn(f"step_{step}", I18N[lang])

    def test_readmes_trilingual(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            en = fh.read()
        for f in ("README.pt-BR.md", "README.es.md"):
            self.assertTrue(os.path.exists(os.path.join(ROOT, f)))
            self.assertIn(f, en)


if __name__ == "__main__":
    unittest.main()
