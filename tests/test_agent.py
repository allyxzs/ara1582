
import json,os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from utility_bill_auditor.core import analyze,chart_svg,DEMO
from utility_bill_auditor.web import PAGE
ROOT=os.path.join(os.path.dirname(__file__),"..")
class TestCore(unittest.TestCase):
    def test_demo_count(self): self.assertEqual(analyze(DEMO)["count"],len(DEMO))
    def test_demo_totals_positive(self):
        r=analyze(DEMO); self.assertGreater(r["total"],0); self.assertGreaterEqual(r["stake"],0)
    def test_score_range(self): self.assertTrue(0<=analyze(DEMO)["score"]<=100)
    def test_empty_rejected(self):
        with self.assertRaises(ValueError): analyze([])
    def test_chart_deterministic(self): self.assertEqual(chart_svg(),chart_svg())
    def test_chart_has_palette(self): self.assertIn("#fbbf24",chart_svg())

    def test_overcharge_flagged(self):
        r=analyze(DEMO); self.assertTrue(any("overcharge" in i["notes"] for i in r["items"]))
    def test_spike_flagged(self):
        r=analyze(DEMO); self.assertTrue(any("consumption_spike" in i["notes"] for i in r["items"]))
    def test_expected_math(self):
        r=analyze([{"label":"2026-01 water","utility":"water","consumption":10,"tariff":5,"fixed_fee":10,"taxes":6,"amount":66,"paid_late":False}])
        self.assertEqual(r["items"][0]["expected"],66); self.assertEqual(r["stake"],0)

class TestTrilingual(unittest.TestCase):
    def test_selector_and_storage(self):
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"','localStorage','ara1582-lang'): self.assertIn(s,PAGE)
    def test_three_dictionaries_same_keys(self):
        for key in ("subtitle","disclaimer","analyze","total","stake"):
            self.assertEqual(PAGE.count('"'+key+'":'),3,key)
    def test_readmes_link_each_other(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            txt=open(os.path.join(ROOT,f),encoding="utf-8").read()
            for other in ("README.md","README.pt-BR.md","README.es.md"): self.assertIn(other,txt)
    def test_legal_disclaimer_present(self):
        self.assertIn("not legal advice",PAGE)
if __name__=="__main__": unittest.main()
