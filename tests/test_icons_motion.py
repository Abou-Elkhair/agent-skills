import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / "skills"
ICON = ROOT / "icon-design"
MOTION = ROOT / "motion-design"
SOURCE = ICON / "assets/report-approved.svg"


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


icons = load(ICON / "scripts/check_svg.py")
motion = load(MOTION / "scripts/animate.py")


class IconsAndMotion(unittest.TestCase):
    def test_handoff(self):
        manifest = json.loads((ICON / "assets/icon.json").read_text())
        box, ids = icons.check(SOURCE)
        self.assertEqual(manifest["source"], SOURCE.name)
        self.assertEqual(box, manifest["viewBox"])
        self.assertEqual(ids, {layer["id"] for layer in manifest["layers"]})

    def test_invalid_assets(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "invalid.svg"
            for content in ['<path id="a"/><g id="a"/>', '<g/>',
                            '<path fill="url(#missing)"/>', '<path href="https://example.org"/>']:
                path.write_text(f'<svg xmlns="{motion.NS}" viewBox="0 0 20 20">{content}</svg>')
                with self.assertRaises(ValueError):
                    icons.check(path)

    def test_all_effects(self):
        for effect in ("pop", "turn", "lift", "draw"):
            html = motion.page(*motion.prepare(SOURCE.read_text(), "check", effect, 250))
            self.assertIn(f'data-motion="{effect}"', html)
            self.assertIn("prefers-reduced-motion", html)

    def test_invalid_motion(self):
        for layer, effect, duration in [("missing", "turn", 250), ("badge", "draw", 250),
                                        ("check", "lift", -1), ("check", "unknown", 200)]:
            with self.assertRaises(ValueError):
                motion.prepare(SOURCE.read_text(), layer, effect, duration)

    def test_demo_matches_source(self):
        svg, _ = motion.prepare(SOURCE.read_text(), "check", "draw", 250)
        svg = svg.replace('id="badge"', 'id="badge" data-motion="pop"')
        tracks = [("pop", motion.FX["pop"], 220, 0), ("draw", motion.FX["draw"], 250, 115)]
        self.assertEqual(motion.page(svg, tracks), (MOTION / "assets/approval.html").read_text())

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / SOURCE.name
            source.write_bytes(SOURCE.read_bytes())
            out = Path(tmp) / "demo.html"
            command = [sys.executable, motion.__file__, str(source), str(out), "--layer", "badge"]
            subprocess.run(command, check=True)
            self.assertIn("data-motion", out.read_text())
            out.write_text("keep")
            self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertEqual(out.read_text(), "keep")
            self.assertEqual(source.read_bytes(), SOURCE.read_bytes())
