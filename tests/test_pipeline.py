import json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from publish import valid_site,next_item
class DeskloomTests(unittest.TestCase):
 def test_unique_pins(self):
  pins=json.loads((ROOT/"data/pins.json").read_text(encoding="utf-8"))
  self.assertEqual(len(pins),len({p["slug"] for p in pins}))
  self.assertGreaterEqual(len(pins),10)
  for pin in pins:
   self.assertLessEqual(len(pin["title"]),100)
   self.assertLessEqual(len(pin["description"]),800)
   self.assertIn("#Werbung",pin["description"])
 def test_default_no_affiliate(self):
  obj=json.loads((ROOT/"data/affiliate.json").read_text())
  self.assertTrue(all(v is None for v in obj.values()))
 def test_urls(self):
  self.assertFalse(valid_site("https://your-site.netlify.app"))
  self.assertFalse(valid_site("javascript:alert(1)"))
  self.assertTrue(valid_site("https://deskloom.netlify.app"))
 def test_dedup(self):
  p=[{"slug":"first"},{"slug":"second"}]
  self.assertEqual(next_item(p,{"first":{}})["slug"],"second")
  self.assertIsNone(next_item(p,{"first":{},"second":{}}))
if __name__=="__main__":unittest.main()
