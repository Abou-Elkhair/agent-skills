import json
import re
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]/'skills/ux-competitive-analysis'
sys.path.insert(0,str(SKILL/'scripts'))
from study import validate, aggregate
from report import render, tables


def fixture():
    d = json.loads((SKILL/'assets/study.json').read_text())
    d.update(title='دراسة افتراضية لاختبار التقارير', date='2026-01-10', method='عينة اختبار',
             limits='بيانات تجريبية', summary='لا توجد بيانات فعلية', brief={'IA':'الحجوزات ← تفاصيل الموعد','MVP':'تعديل الموعد'})
    d['sources'] = [dict(id='S1', kind='test', url='https://example.org/demo', date=d['date'],locator='Synthetic fixture')]
    d['products'] = [dict(id=p,name='منتج '+p,scope='محلي',profile='افتراضي',refs=['S1']) for p in ('A','B')]
    d['features'] = [dict(id=p+'1',product=p,feature='تعديل الموعد',market='مصر',platform='iOS',status='partial',
                          analysis='مثال تجريبي فقط',flow='اختيار الموعد ثم التأكيد',screen_gap='غير متاحة',refs=['S1']) for p in ('A','B')]
    d['decisions'] = [dict(priority='Must',proposal='عرض حالة الطلب',reason='تفادي التكرار',test='فهم الحالة',refs=['S1'])]
    d['reviews'] = [dict(item='A1',review='R1',date=d['date'],theme='الحالة',sentiment='mixed',note='=1+1',refs=['S1'])]
    d['ratings'] = [dict(product='A',criterion=c,score=n,reason='example',refs=['S1']) for c,n in [('usability',4),('features',3)]]
    return d


class ResearchTests(unittest.TestCase):
    def setUp(self):
        self.d = fixture()

    def test_sparse(self):
        validate(self.d,SKILL)
        scores, feedback = aggregate(self.d)
        self.assertEqual((scores[0]['score'],scores[0]['coverage']),(3.57,'35%'))
        self.assertEqual(scores[1]['score'],'—')
        self.assertEqual(feedback[0]['mixed'],1)
        self.assertEqual(feedback[1]['neutral'],'—')

    def test_duplicate(self):
        self.d['reviews'] *= 2
        with self.assertRaisesRegex(ValueError,'Duplicate'):
            validate(self.d,SKILL)

    def test_share(self):
        self.d['reviews'] = [dict(self.d['reviews'][0],review=str(i)) for i in range(10)]
        validate(self.d,SKILL)
        self.assertEqual(aggregate(self.d)[1][0]['mixed'],'10 (100.0%)')

    def test_unknown_source(self):
        self.d['decisions'][0]['refs']=['missing']
        with self.assertRaises(ValueError):
            validate(self.d,SKILL)

    def test_unsupported_absence(self):
        self.d['features'][0].update(status='unavailable',refs=[])
        with self.assertRaises(ValueError):
            validate(self.d,SKILL)

    def test_screen_gap(self):
        self.d['features'][0]['screen_gap']=''
        with self.assertRaises(ValueError):
            validate(self.d,SKILL)

    def test_html(self):
        self.d['summary']='<script>bad()</script>'
        self.assertNotIn(self.d['summary'],render(self.d,tables(self.d),SKILL,str))

    def test_links(self):
        for doc in SKILL.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
                if not link.startswith('https://'):
                    self.assertTrue((doc.parent/link).is_file(),link)
