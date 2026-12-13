"""Generate portable HTML, print PDF, Excel and Markdown from a verified study."""
import argparse
import base64
import json
import mimetypes
import shutil
from html import escape
from pathlib import Path
from urllib.parse import quote, urlsplit
from study import SCHEMA, validate, aggregate, local

AR = dict(line.split('|') for line in """matrix|مصفوفة المقارنة
title|العنوان
sources|المصادر
products|المنافسون
features|مقارنة المزايا
screens|الشاشات
reviews|آراء المستخدمين
ratings|مبررات التقييم
decisions|الأولويات
feedback|الآراء حسب الميزة
scores|النتائج من ٥
weights|الأوزان
summary|الخلاصة
method|المنهج والعينة
limits|حدود البحث
brief|موجز التصميم
id|المعرّف
kind|النوع
url|الرابط
date|التاريخ
locator|الموضع
name|الاسم
scope|النطاق
profile|الملف
refs|الأدلة
product|المنافس
feature|الميزة
market|السوق
platform|المنصة
status|التوفر
analysis|التحليل
flow|الخطوات
screen_gap|سبب غياب الصورة
item|معرّف الميزة
file|الملف
step|الخطوة
caption|الملاحظة
review|المراجعة
theme|الموضوع
sentiment|الرأي
note|الملخص
criterion|المعيار
score|النتيجة
reason|المبرر
priority|الأولوية
proposal|المقترح
test|الاختبار
coverage|التغطية
n|حجم العينة
positive|إيجابي
mixed|مختلط
negative|سلبي
neutral|محايد
available|متاحة
partial|جزئية
unavailable|غير متاحة
unknown|غير مؤكدة
search|ابحث في النتائج
all|الكل
empty|لا توجد أدلة كافية
weight|الوزن
usability|سهولة الاستخدام
ia|هيكل المعلومات
visual|التصميم البصري
interaction|التفاعل
access|إمكانية الوصول
locale|التوطين
trust|الثقة
innovation|الابتكار""".splitlines())


def tables(d):
    scores, feedback = aggregate(d)
    matrix = {}
    for r in d['features']:
        key = (r['feature'],r['market'],r['platform'])
        if key not in matrix:
            matrix[key] = dict(feature=key[0],market=key[1],platform=key[2])
            for p in d['products']:
                matrix[key][p['id']+' · '+p['name']] = '—'
        name = next(p['name'] for p in d['products'] if p['id']==r['product'])
        status = AR[r['status']] if d['lang'].startswith('ar') else r['status']
        matrix[key][r['product']+' · '+name] = status+' · '+r['id']
    rows = dict(d, matrix=list(matrix.values()), scores=scores, feedback=feedback,
                weights=[dict(criterion=k, weight=v) for k, v in d['weights'].items()])
    return {k: rows[k] for k in 'decisions products matrix features screens feedback reviews scores ratings weights sources'.split()}


def plain(v):
    return ', '.join(v) if isinstance(v, list) else str(v)


def esc(v):
    return escape(plain(v))


def render(d, data, root, label):
    rtl = d['lang'].split('-')[0] in ('ar','fa','he','ur')
    names = {p['id']:p['name'] for p in d['products']}
    features = {r['id']:r for r in d['features']}
    parts = [f'<html lang="{esc(d["lang"])}" dir="{"rtl" if rtl else "ltr"}"><meta charset="utf-8">',
             '<meta name="viewport" content="width=device-width, initial-scale=1">',
             f'<title>{esc(d["title"])}</title>', STYLE,
             f'<main><header>{esc(d["date"])}<h1>{esc(d["title"])}</h1>{esc(d["summary"])}</header>']
    for k in ('method','limits'):
        parts.append(f'<p><b>{label(k)}</b> · {esc(d[k])}</p>')
    parts.append('<nav>' + ' '.join(f'<a href="#{k}">{label(k)}</a>' for k in data) + '</nav>')
    parts.append(f'<aside><input type="search" aria-label="{label("search")}" placeholder="{label("search")}">')
    for key in ('product','feature','market','platform'):
        options = sorted({r[key] for r in features.values()})
        parts.append(f'<select aria-label="{label(key)}"><option value="">{label(key)} · {label("all")}</option>')
        for v in options:
            parts.append(f'<option value="{esc(v)}">{esc(names[v] if key=="product" else v)}</option>')
        parts.append('</select>')
    parts.append('</aside>')
    for k, rows in data.items():
        parts.append(f'<section id="{k}"><h2>{label(k)}</h2>')
        if not rows:
            parts.append(f'<p>{label("empty")}</p></section>')
            continue
        cols = SCHEMA[k].split() if k in SCHEMA else list(rows[0])
        parts.append('<div class="scroll"><table><thead><tr>'+''.join(f'<th>{label(c)}</th>' for c in cols)+'</tr></thead><tbody>')
        for r in rows:
            f = features.get(r.get('item'), r)
            attrs = ''
            if k in ('features','screens','reviews','feedback'):
                attrs = ' data-f="'+esc(json.dumps([f[x] for x in ('product','feature','market','platform')]))+'"'
            if k == 'sources':
                attrs += ' id="ref-'+esc(r['id'])+'"'
            parts.append('<tr'+attrs+'>')
            for c in cols:
                v = r[c]
                cell = esc(v)
                if c in ('sentiment','status','criterion') and d['lang'].startswith('ar'):
                    cell = esc('، '.join(AR.get(x,x) for x in v.split(', ')))
                if c == 'product' and k != 'scores':
                    cell = esc(names[v])
                if c == 'item':
                    cell += ' · '+esc(names[f['product']])+' · '+esc(f['feature'])
                if c == 'refs':
                    cell = ' '.join(f'<a href="#ref-{esc(x)}">{esc(x)}</a>' for x in v)
                if c == 'url':
                    target = v if urlsplit(v).scheme else '../'+quote(v)
                    cell = f'<a href="{esc(target)}">{esc(v)}</a>'
                if c == 'file':
                    image = base64.b64encode(local(root,v).read_bytes()).decode()
                    cell = f'<a href="#preview"><img alt="{esc(r["caption"])}" src="data:{mimetypes.guess_type(v)[0]};base64,{image}"></a>'
                parts.append(f'<td dir="auto">{cell or "—"}</td>')
            parts.append('</tr>')
        parts.append('</tbody></table></div></section>')
    parts.append('<h2>'+label('brief')+'</h2>')
    for key, value in d['brief'].items():
        parts.append(f'<h3>{esc(key)}</h3><p>{esc(value)}</p>')
    return ''.join(parts)+JS

STYLE = """<style>
*{box-sizing:border-box}body{margin:0;background:#f2f6f5;color:#18303b;font:16px/1.65 Arial,sans-serif}
main{max-width:1400px;margin:auto;padding:3vw}header{background:#133743;color:white;border-radius:16px;padding:28px;border-inline-start:7px solid #31b995}
h1,h2,h3{margin:.4em 0}p,td,header{white-space:pre-line;overflow-wrap:anywhere}
nav,aside{display:flex;flex-wrap:wrap;gap:12px;padding:14px 0}a{color:#006657;text-underline-offset:3px}
input,select{font:inherit;border:1px solid #abbfbc;border-radius:6px;padding:6px;background:white;max-width:100%}
.scroll{overflow:auto}table{border-collapse:collapse;background:white;width:100%}
td,th{text-align:start;vertical-align:top;padding:11px;border-bottom:1px solid #dae3e2;min-width:95px}
th{background:#dceeea;color:#164c46;white-space:nowrap}td{max-width:400px;min-width:110px}
tr:target{background:#fff1c5}img{width:170px;max-height:270px;object-fit:contain}
dialog{border:0;border-radius:10px}dialog img{width:auto;max-width:85vw;max-height:80vh}
@page{size:A4 landscape;margin:12mm}
@media print{body{background:white;font-size:10pt}main{padding:0}aside,nav,dialog{display:none} #matrix{break-before:page} #matrix td,#matrix th{font-size:8pt;padding:3px}
.scroll{overflow:visible}th,td{min-width:0;max-width:none;white-space:normal;overflow-wrap:anywhere;padding:5px}
table{table-layout:fixed;font-size:9pt}h2,h3{break-after:avoid}tr{break-inside:avoid}
tr[hidden]{display:table-row}#screens td:nth-child(2){width:23%}img{max-width:100%;max-height:105mm}
*{-webkit-print-color-adjust:exact}}
</style>"""

JS = """<dialog><form method="dialog"><button>×</button></form><img alt=""></dialog></main>
<script>
const box=document.querySelector('input'),menus=[...document.querySelectorAll('select')];
function filter(){
 document.querySelectorAll('tbody tr').forEach(row=>{
 const fields=row.dataset.f?JSON.parse(row.dataset.f):null;
 row.hidden=!row.textContent.toLowerCase().includes(box.value.toLowerCase()) ||
 !!(fields && menus.some((m,i)=>m.value && m.value!==fields[i]));
 });
}
document.querySelector('aside').addEventListener('input',filter);
document.querySelectorAll('a[href^="#ref-"]').forEach(a=>a.onclick=()=>{box.value='';filter()});
const dialog=document.querySelector('dialog');
document.querySelectorAll('td img').forEach(img=>img.parentElement.onclick=e=>{
 e.preventDefault();const full=dialog.querySelector('img');full.src=img.src;full.alt=img.alt;dialog.showModal();
});
</script></html>"""


def excel(d, data, path, label):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, PatternFill, Font
    from openpyxl.utils import get_column_letter
    wb = Workbook()
    wb.remove(wb.active)
    summary = [{ 'item':label(k), 'note':d[k]} for k in ('title','date','summary','method','limits')]
    summary += [{'item':k,'note':v} for k,v in d['brief'].items()]
    for key, rows in dict(summary=summary, **data).items():
        ws = wb.create_sheet(label(key))
        ws.sheet_view.rightToLeft = d['lang'].split('-')[0] in ('ar','fa','he','ur')
        cols = SCHEMA[key].split() if key in SCHEMA else list(rows[0])
        ws.freeze_panes = 'B2'
        for j,k in enumerate(cols,1):
            ws.column_dimensions[get_column_letter(j)].width = 60 if k in ('profile','note','flow','reason','analysis','locator') else 24
        for i, row in enumerate([dict(zip(cols,map(label,cols)))]+rows,1):
            ws.row_dimensions[i].height = 30 if i == 1 else 99
            for j,k in enumerate(cols,1):
                v = row[k]
                cell = ws.cell(i,j)
                if i > 1 and d['lang'].startswith('ar') and k in ('sentiment','status','criterion'):
                    v = '، '.join(AR.get(x,x) for x in v.split(', '))
                if isinstance(v,(int,float)):
                    cell.value = v
                else:
                    cell.value = plain(v)
                    cell.data_type = 's'
                cell.alignment = Alignment(vertical='center',wrap_text=True)
                cell.fill = PatternFill('solid',fgColor='133743' if i==1 else ('E4F2EF' if i%2==0 else 'FFFFFF'))
                cell.font = Font(name='Arial',bold=i==1,color='FFFFFF' if i==1 else '133743')
                if i > 1 and k=='url' and urlsplit(v).scheme:
                    cell.hyperlink = v
        ws.auto_filter.ref = ws.dimensions
    wb.save(path)


def pdf(folder):
    try:
        from weasyprint import HTML
        HTML(filename=str(folder/'report.html')).write_pdf(folder/'report.pdf')
        return
    except (ImportError, OSError):
        pass
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch()
        except Exception:
            browser = pw.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'))
        page = browser.new_page()
        page.goto((folder/'report.html').as_uri())
        if page.locator('td img').evaluate_all('imgs=>imgs.some(x=>!x.naturalWidth)'):
            raise ValueError('Unreadable screenshot')
        page.pdf(path=str(folder/'report.pdf'), prefer_css_page_size=True, print_background=True)
        browser.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('study', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    root = args.study.resolve().parent
    d = json.loads(args.study.read_text(encoding='utf8'))
    validate(d,root)
    print('Validated structure and local evidence paths')
    if args.check:
        return
    folder = root/'report'
    folder.mkdir(exist_ok=True)
    def label(k):
        return k if ' · ' in k else AR.get(k,k) if d['lang'].startswith('ar') else k.replace('_',' ').title()
    data = tables(d)
    (folder/'report.html').write_text(render(d,data,root,label),encoding='utf8')
    brief = ['# '+d['title'], d['date'], d['summary'], d['limits']]
    for k,v in d['brief'].items():
        brief.extend(['## '+k,v])
    brief.append('## '+label('decisions'))
    for r in d['decisions']:
        brief.extend(['### '+r['priority']+' · '+r['proposal'],r['reason'],r['test'],plain(r['refs'])])
    brief.append('## '+label('sources'))
    brief.extend('- '+r['id']+' · '+r['locator']+' · '+(r['url'] if urlsplit(r['url']).scheme else '../'+r['url']) for r in d['sources'])
    (folder/'design-brief.md').write_text('\n\n'.join(brief)+'\n',encoding='utf8')
    errors = []
    for name, task in [('Excel',lambda:excel(d,data,folder/'research.xlsx',label)),('PDF',lambda:pdf(folder))]:
        try:
            task()
        except Exception as exc:
            errors.append(name+' unavailable: '+str(exc))
    if errors:
        raise SystemExit('\n'.join(errors))
    print(folder)


if __name__ == '__main__':
    main()
