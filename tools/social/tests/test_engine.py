"""Content-engine rules (brand/content-engine.md). Offline: no network, no key, no paid calls."""
import copy
import datetime as dt
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import layouts as lay  # noqa: E402
import social as soc  # noqa: E402

PRICING = {"checked": "2026-12-20", "max_age_days": 7, "allowed_amounts": ["450", "1480", "19"],
           "coming_soon": ["AERELO Stays", "AERELO Pay"], "never_post": ["ticketing"]}


def v2(**over):
    m = {"slug": "t", "topic": "t", "pillar": "teach", "post_format": "carousel", "format": "portrait",
         "brand": {"name": "AERELO", "theme": "mist"}, "assets": [],
         "slides": [{"layout": "cover", "headline": "Hi"},
                    {"layout": "chat", "messages": [{"from": "them", "text": "how much?"}, {"from": "you", "text": "Hi!"}]},
                    {"layout": "checklist", "title": "Do these", "items": ["One", "Two"]},
                    {"layout": "close", "headline": "Bye"}],
         "caption": "A short caption.", "hashtags": "#AERELO #WebDesign #JamaicaBusiness"}
    m.update(over)
    return m


class Engine(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "t").mkdir()
        self._orig = soc.load_pricing
        soc.load_pricing = lambda: PRICING

    def tearDown(self):
        soc.load_pricing = self._orig
        shutil.rmtree(self.tmp)

    def errs(self, m):
        return soc.validate_manifest(m, self.tmp / "t")[0]

    def test_valid_engine_post(self):
        self.assertEqual(self.errs(v2()), [])

    def test_new_grounds_and_layouts(self):
        for t in ("black", "mist", "teal", "night", "paper"):
            self.assertIn(t, lay.THEMES)
        for L in ("chat", "phone", "checklist"):
            self.assertIn(L, lay.LAYOUTS)
        self.assertEqual(lay.STORY_SAFE, (250, 400))

    def test_hashtag_rules(self):
        self.assertTrue(any("#AERELO" in e for e in self.errs(v2(hashtags="#aerelo #WebDesign #JamaicaBusiness"))))
        self.assertTrue(any("3 to 5" in e for e in self.errs(v2(hashtags="#AERELO #a #b #c #d #e"))))
        self.assertTrue(any("banned" in e for e in self.errs(v2(hashtags="#AERELO #aerostudios #b"))))
        self.assertTrue(any("out of the caption" in e for e in self.errs(v2(caption="Hi #AERELO"))))

    def test_prices_only_from_checked_list(self):
        today = dt.date(2026, 12, 22)
        self.assertIsNone(soc.price_problem("Launch Website from $450", PRICING, today))
        self.assertIsNone(soc.price_problem("Signature from $1,480", PRICING, today))
        self.assertIn("not on the live price list", soc.price_problem("from US$195", PRICING, today))
        self.assertIn("only USD", soc.price_problem("J$5,000", PRICING, today))
        self.assertIn("re-check", soc.price_problem("$450", PRICING, dt.date(2027, 1, 30)))
        # legacy (non-engine) manifests keep the old no-prices rule
        legacy = v2()
        del legacy["pillar"]
        legacy["slides"][0]["headline"] = "from $450"
        self.assertTrue(any("not allowed" in e for e in self.errs(legacy)))

    def test_coming_soon_and_concept_label(self):
        m = v2()
        m["slides"][0]["headline"] = "AERELO Pay is here"
        self.assertTrue(any("not live yet" in e for e in self.errs(m)))
        m["slides"][0]["headline"] = "AERELO Pay is coming soon"
        self.assertEqual(self.errs(m), [])
        self.assertTrue(any("Concept project" in e for e in self.errs(v2(concept=True))))

    def test_layout_shapes(self):
        m = v2()
        m["slides"][1]["messages"] = [{"from": "bot", "text": "x"}]
        self.assertTrue(any("messages" in e for e in self.errs(m)))
        m = v2()
        m["slides"][2]["items"] = [str(k) for k in range(9)]
        self.assertTrue(any("at most 7" in e for e in self.errs(m)))
        m = v2()
        m["slides"].insert(1, {"layout": "phone", "title": "Demo"})
        self.assertTrue(any("screenshot" in e for e in self.errs(m)))

    def test_publish_plan_gated_and_shaped(self):
        post = self.tmp / "t"
        m = v2()
        at = dt.datetime(2026, 12, 28, 12, 0)
        now = dt.datetime(2026, 12, 27, 17, 0, tzinfo=dt.timezone.utc)
        with self.assertRaises(soc.UserError):                       # not approved
            soc.build_publish_plan(m, post, at, "main", now)
        m["status"] = "approved"
        with self.assertRaises(soc.UserError):                       # not rendered
            soc.build_publish_plan(m, post, at, "main", now)
        (post / "source").mkdir()
        (post / "exports").mkdir()
        (post / "source/qa-report.json").write_text(json.dumps({"placeholders_used": [], "placeholder_logo": False, "slides": []}))
        for k in range(len(m["slides"])):
            (post / f"exports/slide-{k + 1:02d}.png").write_bytes(b"x")
        p = soc.build_publish_plan(m, post, at, "main", now)
        z = p["zernio_posts_create"]
        self.assertEqual(z["platform"], "instagram")
        self.assertEqual(z["account_id"], soc.load_engine()["zernio_account_id"])
        self.assertEqual(z["schedule_minutes"], 24 * 60)            # 12:00 Jamaica = 17:00 UTC next day
        self.assertTrue(z["content"].endswith("#AERELO #WebDesign #JamaicaBusiness"))
        self.assertEqual(len(z["media_urls"].split(",")), 4)
        self.assertTrue(p["notion_row"]["Post"].startswith("Mon 12pm | Teach |"))
        with self.assertRaises(soc.UserError):                       # in the past
            soc.build_publish_plan(m, post, at, "main", now + dt.timedelta(days=2))

    def test_first_engine_post_is_valid(self):
        soc.load_pricing = self._orig
        m, post = soc.load_manifest("dms-doing-your-websites-job")
        self.assertEqual(soc.validate_manifest(m, post)[0], [])


if __name__ == "__main__":
    unittest.main()
