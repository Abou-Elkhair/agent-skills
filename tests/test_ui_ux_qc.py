import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills/ui-ux-qc"
SPEC = importlib.util.spec_from_file_location("qc_contrast", ROOT / "scripts/contrast.py")
contrast = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(contrast)


class DesignReviewTests(unittest.TestCase):
    def test_links(self):
        for doc in ROOT.rglob("*.md"):
            for target in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
                if not target.startswith("https://"):
                    self.assertTrue((doc.parent / target).is_file(), target)

    def test_coverage(self):
        text = (ROOT / "references/behavior.md").read_text()
        self.assertEqual(re.findall(r'^\| H(\d+) ', text, re.M), list(map(str, range(1, 11))))
        self.assertEqual(len(re.findall(r'^\| [A-Z]', text.split("## Laws of UX")[1], re.M))-1, 30)

    def test_contrast(self):
        self.assertEqual(contrast.check("#000000", "#FFFFFF", "text"), (21, 4.5, True))
        self.assertFalse(contrast.check("#777777", "#ffffff", "text")[2])
        self.assertTrue(contrast.check("#ffffff", "#777777", "large")[2])
        self.assertTrue(contrast.check("#767676", "#FFFFFF", "text")[2])
        self.assertFalse(contrast.check("#ffffff", "#ffffff", "nontext")[2])

    def test_alpha_refused(self):
        with self.assertRaises(ValueError):
            contrast.check("#FFFFFF80", "#FFFFFF", "text")
