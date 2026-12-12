# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(run(E)["object_count"],2)
    def test_dimensions(self):
        self.assertRaises(ValueError,run,dict(E,width=1024))
    def test_duplicate(self):
        self.assertRaises(ValueError,run,dict(E,objects=E["objects"]*2))
    def test_kind(self):
        d=copy.deepcopy(E);d["objects"][0]["kind"]="script";self.assertRaises(ValueError,run,d)
    def test_color(self):
        d=copy.deepcopy(E);d["objects"][0]["color"]=[2,0,0];self.assertRaises(ValueError,run,d)
    def test_nonfinite(self):
        d=copy.deepcopy(E);d["objects"][0]["size"]=float("nan");self.assertRaises(ValueError,run,d)
    def test_extra(self):
        self.assertRaises(ValueError,run,dict(E,script="demo"))
    def test_limit(self):
        self.assertRaises(ValueError,run,dict(E,objects=[]))
