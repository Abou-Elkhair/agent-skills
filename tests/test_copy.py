import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'skills/ux-writing-localization'
sys.path.insert(0, str(ROOT / 'scripts'))
from check_copy import compare


class CopyTests(unittest.TestCase):
    def test_named_reorder(self):
        self.assertFalse(compare({'a': '{n} {{user}} ${amount}'}, {'a': 'مرحبًا {{user}} ${amount} {n}'}))

    def test_repeat(self):
        self.assertTrue(compare({'a': '{id} {id}'}, {'a': '{id}'}))

    def test_printf_order(self):
        self.assertTrue(compare({'a': '%s %d'}, {'a': '%d %s'}))

    def test_positional(self):
        self.assertFalse(compare({'a': '%1$s %2$d'}, {'a': '%2$d %1$s'}))

    def test_missing_extra_blank(self):
        self.assertEqual(len(compare({'a': 'Go', 'b': 'Hi'}, {'b': ' ', 'c': 'Next'})), 3)

    def test_icu(self):
        value = {'a': '{n, plural, other {items}}'}
        self.assertTrue(compare(value, value))

    def test_links(self):
        for doc in ROOT.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
                if not link.startswith('https://'):
                    self.assertTrue((doc.parent / link).is_file(), link)

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = Path(tmp)/'en.json', Path(tmp)/'ar.json'
            src.write_text('{"a":"Welcome {name}"}')
            for payload, ok in [('{"a":"مرحبًا {name}"}', True), ('{"a":"مرحبًا"}', False),
                                ('{"a":"x","a":"x"}', False), ('{"a":{"b":"x"}}', False)]:
                dst.write_text(payload)
                result = subprocess.run([sys.executable, ROOT/'scripts/check_copy.py', src, dst], capture_output=True)
                self.assertEqual(result.returncode == 0, ok, result.stderr)
