import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills/design-system-architect"
sys.path.insert(0, str(ROOT / "scripts"))
from check_tokens import check


class SystemTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "assets/example.tokens.json").read_text())
        self.pairs = json.loads((ROOT / "assets/contrast.json").read_text())

    def test_references(self):
        for doc in ROOT.rglob("*.md"):
            for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
                if not link.startswith("https://"):
                    self.assertTrue((doc.parent / link).is_file(), link)

    def test_alias_chain(self):
        self.assertTrue(check(self.data, self.pairs)[0][-1])

    def test_missing(self):
        del self.data["palette"]["ink"]
        with self.assertRaisesRegex(ValueError, "Unknown"):
            check(self.data, self.pairs)

    def test_cycle(self):
        self.data["action"]["fill"]["$value"] = "{button.fill}"
        with self.assertRaisesRegex(ValueError, "cycle"):
            check(self.data, self.pairs)

    def test_type(self):
        self.data["button"]["$type"] = "number"
        with self.assertRaisesRegex(ValueError, "Type mismatch"):
            check(self.data, self.pairs)

    def test_brand_override(self):
        self.data["palette"]["ink"]["$value"]["components"] = [1, 1, 1]
        self.assertEqual(check(self.data, self.pairs)[0][2:], (1, 4.5, False))

    def test_unrounded(self):
        gray = 1.055 * (1.05 / 4.49999 - .05) ** (1 / 2.4) - .055
        self.data["palette"]["ink"]["$value"]["components"] = [gray] * 3
        self.assertFalse(check(self.data, self.pairs)[0][-1])

    def test_transparency(self):
        self.data["palette"]["ink"]["$value"]["alpha"] = .6
        with self.assertRaisesRegex(ValueError, "opaque"):
            check(self.data, self.pairs)
