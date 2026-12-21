"""Studio style, real-screen layouts and honesty badges. Offline: no network, no key, no paid calls."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import layouts as lay  # noqa: E402
import social as soc  # noqa: E402
import studio as stu  # noqa: E402

PRICING = {"checked": "2026-12-20", "max_age_days": 7, "allowed_amounts": ["19"], "coming_soon": [], "never_post": []}
DASH = "brand/captures/bookings/desktop-fade-factory-calendar.jpg"
PHONE = "brand/captures/bookings/phone-fade-factory-1-services.jpg"
CONCEPT = "brand/captures/concepts/crown-cove/d-hero.jpg"


def post(slide, *assets):
    return {"slug": "t", "topic": "t", "pillar": "show", "post_format": "carousel", "format": "portrait", "style": "studio",
            "brand": {"name": "AERELO", "theme": "black"},
            "assets": [{"id": f"a{i}", "existing": p} for i, p in enumerate(assets)],
            "slides": [slide, {"layout": "close", "headline": "Bye"}],
            "caption": "A short caption.", "hashtags": "#AERELO #OnlineBooking #JamaicaBusiness"}


class Studio(unittest.TestCase):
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

    def test_layouts_registered(self):
        for name in ("screen-cover", "annotate", "split", "flow", "browser", "bignum", "versus", "quote"):
            self.assertIn(name, lay.LAYOUTS)
            self.assertIn(name, stu.REQUIRED)

    def test_demo_badge_required_on_dashboard(self):
        s = {"layout": "annotate", "title": "Calendar", "artwork": {"asset": "a0"}, "pins": [{"x": 10, "y": 10, "text": "Today"}]}
        self.assertTrue(any("demo" in e.lower() for e in self.errs(post(s, DASH))))
        self.assertFalse(any("demo" in e.lower() for e in self.errs(post(dict(s, badge="Demo shop · sample data"), DASH))))

    def test_phone_booking_flow_needs_no_demo_badge(self):
        s = {"layout": "flow", "title": "4 taps", "screens": ["a0", "a1"], "steps": ["Pick", "Book"]}
        self.assertFalse(any("demo" in e.lower() for e in self.errs(post(s, PHONE, PHONE))))

    def test_concept_label_required(self):
        s = {"layout": "screen-cover", "headline": "A salon homepage", "artwork": {"asset": "a0"}, "device": "browser"}
        self.assertTrue(any("concept" in e.lower() for e in self.errs(post(s, CONCEPT))))
        self.assertFalse(any("concept" in e.lower() and "slide" in e for e in self.errs(post(dict(s, badge="Concept build"), CONCEPT))))

    def test_flow_needs_two_to_four_screens(self):
        s = {"layout": "flow", "title": "One", "screens": ["a0"], "steps": ["Only"]}
        self.assertTrue(self.errs(post(s, PHONE)))

    def test_accent_markup(self):
        html = stu.H("Book in *4 taps.*", 80, 0, lay.TH["black"], {"theme": "black"})
        self.assertIn("4 taps.", html)
        self.assertNotIn("*", html)

    def test_social_palette(self):
        for t in ("ink", "lagoon", "hibiscus", "sand", "seaglass", "blush", "sun"):
            self.assertIn(t, lay.THEMES)
        self.assertIn("sun", lay.LIGHT_THEMES)
        self.assertEqual(lay.TH["sun"]["gold"], "#0C2027")        # gold ground: the rail/pins switch to ink

    def test_grid_rhythm(self):
        ok = [("a", "screen", "black"), ("b", "type", "teal"), ("c", "image", "photo"),
              ("d", "type", "mist"), ("e", "image", "photo"), ("f", "screen", "black")]
        self.assertEqual(soc.grid_problems(ok), [])
        bad = [("a", "screen", "black"), ("b", "screen", "mist"), ("c", "type", "black"), ("d", "type", "black")]
        probs = soc.grid_problems(bad)
        self.assertTrue(any("a and b" in p for p in probs))          # side by side, same kind
        self.assertTrue(any("a and d" in p for p in probs))          # stacked, same ground
        self.assertEqual(soc.grid_tile({"brand": {"theme": "mist"}, "slides": [{"layout": "photo"}]}), ("image", "photo"))

    def test_photo_and_poster_layouts(self):
        self.assertIn("photo", lay.LAYOUTS)
        self.assertIn("poster", lay.LAYOUTS)
        s = {"layout": "photo", "artwork": {"asset": "a0"}, "badge": "Concept build"}
        self.assertFalse([e for e in self.errs(post(s, CONCEPT)) if "slide 1" in e])
        p = {"layout": "poster", "headline": "Instagram is not your *website.*"}
        self.assertFalse([e for e in self.errs(post(p)) if "slide 1" in e])


if __name__ == "__main__":
    unittest.main()
