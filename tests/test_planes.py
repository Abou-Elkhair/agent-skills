"""Offline structural regressions. Fixtures are synthetic, not approvals or deliverables."""
import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT/'skills'
COORD = SKILLS/'ux-design-process'
spec = importlib.util.spec_from_file_location('handoffs',COORD/'scripts/check_handoffs.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class Planes(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.paths = []
        for stage in mod.STAGES:
            home = Path(tmp.name)/stage
            home.mkdir()
            sample = SKILLS/('ux-'+stage)/'assets/handoff.json'
            obj = json.loads(sample.read_text())
            for file in obj['artifacts']:
                (home/file).write_text('Test fixture')
            self.paths.append(home/'handoff.json')
            self.paths[-1].write_text(json.dumps(obj))

    def update(self, i, **changes):
        p = self.paths[i]
        obj = json.loads(p.read_text())
        obj.update(changes)
        p.write_text(json.dumps(obj))

    def fails(self, text, release=False):
        with self.assertRaisesRegex(ValueError,text):
            mod.check(self.paths,release)

    def test_release(self):
        self.assertEqual(mod.check(self.paths[::-1]),(5,5))
        self.fails('not ready',True)
        for i in range(5):
            self.update(i,status='approved', approval='synthetic test decision')
        self.assertEqual(mod.check(self.paths,True),(5,5))
        self.update(1,open=['Pending entitlement review'])
        self.fails('not ready',True)

    def test_approval(self):
        self.update(1,status='approved')
        self.fails('approval evidence')

    def test_stale(self):
        self.update(1,revision=2)
        self.fails('structure: stale')

    def test_orphan(self):
        self.update(2,records=[dict(id='F1',parents=['R99'],summary='orphan',evidence=['fiction'])])
        self.fails('incorrect parents')

    def test_deferral(self):
        records=json.loads(self.paths[0].read_text())['records']
        self.update(0,records=records+[dict(records[0],id='N2')])
        self.fails('unmapped')
        self.update(1,deferred={'N2':'post MVP per test case'})
        self.assertEqual(mod.check(self.paths),(5,6))

    def test_repeat(self):
        self.update(2,records=[dict(id='R1',parents=['R1'],summary='repeated',evidence=['fiction'])])
        self.fails('duplicate ID')

    def test_scope_only(self):
        self.update(1,inputs=['N1'],upstream={})
        self.assertEqual(mod.check(self.paths[1:2]),(1,1))

    def test_skip(self):
        del self.paths[2]
        self.fails('skipped predecessor')

    def test_missing_file(self):
        self.update(3,artifacts=['absent.html'])
        self.fails('missing or invalid artifact')

    def test_escape(self):
        self.update(4,artifacts=['../scope/prd.md'])
        self.fails('invalid artifact')

    def test_portable_links(self):
        for stage in (*mod.STAGES,'design-process'):
            base = SKILLS/('ux-'+stage)
            text = (base/'SKILL.md').read_text()
            self.assertIn('name: ux-'+stage+'\n',text)
            self.assertIn('$ux-'+stage,(base/'agents/openai.yaml').read_text())
            for f in base.rglob('*.md'):
                for target in re.findall(r'\]\(([^)]+)\)',f.read_text()):
                    if target.startswith('https://'):
                        continue
                    dest = (f.parent/target).resolve()
                    self.assertTrue(dest.is_file() and dest.is_relative_to(base),target)

    def test_readme(self):
        text=(ROOT/'README.md').read_text()
        for folder in SKILLS.glob('*/SKILL.md'):
            name = folder.parent.name
            for part in [f'(skills/{name}/SKILL.md)', f'tree/main/skills/{name}',f'{name}.zip',f'$PWD/skills/{name}']:
                self.assertIn(part,text)
        for link in re.findall(r'\]\(([^)]+)\)',text):
            if not link.startswith(('https://','#')):
                self.assertTrue((ROOT/link).is_file(),link)
