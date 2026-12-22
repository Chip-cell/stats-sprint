"""Rebuild the notes pages and sitemap from the lessons inside index.html.
Run from the repo root after changing any lesson or guide:  python3 tools/build_pages.py"""
import datetime, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides import G

BASE = 'https://chip-cell.github.io/stats-sprint/'
src = open('index.html', encoding='utf-8').read()
line = next(l for l in src.split('\n') if 'window.DATA=' in l)
D = json.loads(line[line.index('{'):line.rindex('}') + 1])
icon = re.search(r'<link rel="icon"[^\n]*', src).group(0)
fonts = re.search(r'<link rel="preconnect".*?display=swap">', src, re.S).group(0)
css = re.search(r'<body>\s*<style>(.*?)</style>', src, re.S).group(1)
today = datetime.date.today().isoformat()
esc = html.escape
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', 'and')).strip('-')

os.makedirs('notes', exist_ok=True)
for f in os.listdir('notes'):
    if f.endswith('.html'): os.remove('notes/' + f)
open('notes/notes.css', 'w', encoding='utf-8').write(css + '''
/* notes pages */
.lesson-body{display:block;padding:0}
.crumb{font-size:13.5px;color:var(--ink-3);margin-bottom:16px}
.note-h1{font-family:var(--display);font-size:clamp(27px,6vw,40px);line-height:1.15;margin:10px 0 10px}
.lead{font-size:16.5px;color:var(--ink-2);max-width:64ch;margin-bottom:20px}
.toc{background:var(--panel);border:1px solid var(--line);border-radius:var(--r);padding:14px 18px;margin-bottom:26px}
.toc h2{font-size:14px;margin-bottom:7px}.toc ol{padding-left:22px}.toc li{margin:4px 0}
.note{background:var(--panel);border:1px solid var(--line);border-radius:var(--r-l);padding:18px;margin-bottom:16px;font-size:inherit;color:inherit}
.note{scroll-margin-top:62px}
.note .tw table{min-width:0}
.note .tw th,.note .tw td{white-space:normal}
@media(max-width:560px){.note .tw th,.note .tw td{padding:8px 9px;font-size:14px}.note .tw th{letter-spacing:0;text-transform:none;font-size:12.5px}}
.note>h2{font-size:20px;line-height:1.3;margin-bottom:10px}
a.btn{display:inline-block;text-decoration:none}
.pn{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;margin:24px 0}
.foot{font-size:13px;color:var(--ink-3);border-top:1px solid var(--line);padding-top:14px;margin-top:26px}
a.brand{text-decoration:none;color:inherit}
''')
FOOT = 'Independent, student-made revision notes. Not affiliated with or endorsed by IIM Bangalore.'
EXTRA = {4: 'Advanced Statistics for Business'}
mods = [(int(k), m) for k, m in D['modules'].items()]
name = {k: slug(m['title']) + '.html' for k, m in mods}
assert len(set(name.values())) == len(name)

def shell(title, desc, url, body, ld, css='notes.css', home=('./', 'All notes')):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Stats Sprint">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}share.png">
<meta name="twitter:card" content="summary_large_image">
{icon}
{fonts}
<link rel="stylesheet" href="{css}">
<script>try{{var t=localStorage.getItem("bstat-theme");if(t)document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="topbar"><div class="topbar-in"><a class="brand" href="../"><span class="brand-txt">Stats <em>Sprint</em></span></a><div class="spacer"></div><a href="{home[0]}">{home[1]}</a></div></header>
<main class="wrap">
{body}
<p class="foot">{FOOT}</p>
</main>
</body>
</html>
'''

def crumbs(*items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': n, 'name': a, 'item': u} for n, (a, u) in enumerate(items, 1)]}

for n, (k, m) in enumerate(mods):
    ls = [l for l in D['lessons'] if l['mod'] == k]
    nq = sum(q['mod'] == k for q in D['questions'])
    url = BASE + 'notes/' + name[k]
    title = f"{m['title']} Notes | {m['course']}"
    desc = f"{m['title']}: {len(ls)} short lessons with formulas. {m['sub']}"
    also = f" ({EXTRA[m['part']]})" if m['part'] in EXTRA else ''
    body = (f'<p class="crumb"><a href="../">Stats Sprint</a> &rsaquo; <a href="./">Notes</a> &rsaquo; {esc(m["title"])}</p>'
            f'<span class="subj s{m["part"]}">{esc(m["course"])}</span><h1 class="note-h1">{esc(m["title"])}</h1>'
            f'<p class="lead">{esc(m["sub"])} Revision notes for {esc(m["course"])}{esc(also)}, {esc(m["eyebrow"])}.</p>'
            f'<p style="margin-bottom:22px"><a class="btn" href="../#m{k}">Practise {nq} questions on this</a></p>'
            '<nav class="toc"><h2>On this page</h2><ol>' + ''.join(f'<li><a href="#l{l["id"]}">{esc(l["title"])}</a></li>' for l in ls) + '</ol></nav>'
            + ''.join(f'<article class="note" id="l{l["id"]}"><h2>{esc(l["title"])}</h2><div class="lesson-body">{l["body"]}</div></article>' for l in ls))
    pv, nx = mods[n - 1] if n else None, mods[n + 1] if n + 1 < len(mods) else None
    body += '<div class="pn">' + (f'<a href="{name[pv[0]]}">&larr; {esc(pv[1]["title"])}</a>' if pv else '<span></span>') + \
            (f'<a href="{name[nx[0]]}">{esc(nx[1]["title"])} &rarr;</a>' if nx else '') + '</div>'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'LearningResource', 'name': m['title'], 'description': desc, 'url': url, 'inLanguage': 'en',
         'learningResourceType': 'Lecture notes', 'educationalLevel': 'Undergraduate', 'isAccessibleForFree': True,
         'teaches': [l['title'] for l in ls], 'isPartOf': {'@type': 'WebSite', 'name': 'Stats Sprint', 'url': BASE}},
        crumbs(('Stats Sprint', BASE), ('Notes', BASE + 'notes/'), (m['title'], url))]}
    open('notes/' + name[k], 'w', encoding='utf-8').write(shell(title, desc, url, body, ld))

body = ('<p class="crumb"><a href="../">Stats Sprint</a> &rsaquo; Notes</p><h1 class="note-h1">Business statistics notes</h1>'
        f'<p class="lead">{len(D["lessons"])} short lessons across {len(mods)} modules, for the statistics courses in the IIM Bangalore BBA in Digital Business and Entrepreneurship (BBA DBE). Free, with no sign-up.</p>')
for p in sorted({m['part'] for _, m in mods}):
    c = next(m['course'] for _, m in mods if m['part'] == p)
    body += (f'<article class="note"><h2>{esc(c)}{" &middot; " + EXTRA[p] if p in EXTRA else ""}</h2><ul style="padding-left:20px">' +
             ''.join(f'<li style="margin-bottom:8px"><a href="{name[k]}"><b>{esc(m["title"])}</b></a><br>{esc(m["sub"])}</li>' for k, m in mods if m['part'] == p) + '</ul></article>')
body += f'<p><a class="btn" href="../">Practise {len(D["questions"])} questions</a></p><p style="margin-top:14px"><a href="../guides/">See solved examples, step by step</a></p>'
url = BASE + 'notes/'
desc = 'Free business statistics notes for IIM Bangalore BBA DBE students: probability, distributions, hypothesis testing, regression, forecasting and quality control.'
open('notes/index.html', 'w', encoding='utf-8').write(shell('Business Statistics Notes for IIM Bangalore BBA DBE | Stats Sprint', desc, url, body,
    {'@context': 'https://schema.org', '@graph': [{'@type': 'CollectionPage', 'name': 'Business statistics notes', 'url': url, 'description': desc}, crumbs(('Stats Sprint', BASE), ('Notes', url))]}))

# Solved-example guides (content in tools/guides.py)
os.makedirs('guides', exist_ok=True)
for f in os.listdir('guides'):
    if f.endswith('.html'): os.remove('guides/' + f)
mod = dict(mods)
GS = dict(css='../notes/notes.css', home=('./', 'All solved examples'))
for g in G:
    url = BASE + 'guides/' + g['slug'] + '.html'
    m, nq = mod[g['mod']], sum(q['mod'] == g['mod'] for q in D['questions'])
    body = (f'<p class="crumb"><a href="../">Stats Sprint</a> &rsaquo; <a href="./">Solved examples</a></p><h1 class="note-h1">{g["h1"]}</h1><p class="lead">{g["lead"]}</p>'
            '<nav class="toc"><h2>On this page</h2><ol>' + ''.join(f'<li><a href="#s{i}">{h}</a></li>' for i, (h, _) in enumerate(g['sections'], 1)) + '</ol></nav>'
            + ''.join(f'<article class="note" id="s{i}"><h2>{h}</h2><div class="lesson-body">{b}</div></article>' for i, (h, b) in enumerate(g['sections'], 1))
            + f'<article class="note"><h2>Now try it yourself</h2><p style="margin-bottom:14px">Practise {nq} questions on this topic with full solutions. It is free, with no sign-up.</p><p><a class="btn" href="../#m{g["mod"]}">Start practising</a></p><p style="margin-top:14px"><a href="../notes/{name[g["mod"]]}">Read the full notes: {esc(m["title"])}</a></p></article>'
            + '<nav class="toc"><h2>More solved examples</h2><ul style="padding-left:20px">' + ''.join(f'<li><a href="{o["slug"]}.html">{o["h1"]}</a></li>' for o in G if o is not g) + '</ul></nav>')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'LearningResource', 'name': html.unescape(g['h1']), 'description': g['desc'], 'url': url, 'inLanguage': 'en', 'learningResourceType': 'Worked example',
         'educationalLevel': 'Undergraduate', 'isAccessibleForFree': True, 'isPartOf': {'@type': 'WebSite', 'name': 'Stats Sprint', 'url': BASE}},
        crumbs(('Stats Sprint', BASE), ('Solved examples', BASE + 'guides/'), (html.unescape(g['h1']), url))]}
    open('guides/' + g['slug'] + '.html', 'w', encoding='utf-8').write(shell(g['title'], g['desc'], url, body, ld, **GS))
url = BASE + 'guides/'
desc = 'Business statistics problems solved step by step: hypothesis tests, ANOVA, chi-square, confidence intervals, regression and non-parametric tests.'
body = ('<p class="crumb"><a href="../">Stats Sprint</a> &rsaquo; Solved examples</p><h1 class="note-h1">Statistics solved examples</h1><p class="lead">Full problems worked by hand, one step at a time.</p><article class="note"><ul style="padding-left:20px">'
        + ''.join(f'<li style="margin-bottom:10px"><a href="{g["slug"]}.html"><b>{g["h1"]}</b></a><br>{g["desc"]}</li>' for g in G) + '</ul></article><p><a href="../notes/">Read the full notes</a></p>')
open('guides/index.html', 'w', encoding='utf-8').write(shell('Statistics Solved Examples, Step by Step | Stats Sprint', desc, url, body,
    {'@context': 'https://schema.org', '@graph': [{'@type': 'CollectionPage', 'name': 'Statistics solved examples', 'url': url, 'description': desc}, crumbs(('Stats Sprint', BASE), ('Solved examples', url))]}, css='../notes/notes.css', home=('../notes/', 'All notes')))

urls = [BASE, BASE + 'notes/'] + [BASE + 'notes/' + name[k] for k, _ in mods] + [BASE + 'guides/'] + [BASE + 'guides/' + g['slug'] + '.html' for g in G]
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
# Plain links at the foot of the app, so visitors and search engines can reach every page.
links = '<a href="guides/">Solved examples</a>' + ''.join(f'<a href="notes/{name[k]}">{esc(m["title"])}</a>' for k, m in mods)
new = re.sub(r'(<!-- notes-links -->).*?(<!-- /notes-links -->)', lambda x: x.group(1) + links + x.group(2), src, flags=re.S)
if new != src: open('index.html', 'w', encoding='utf-8', newline='').write(new)
print(len(urls), 'pages')
