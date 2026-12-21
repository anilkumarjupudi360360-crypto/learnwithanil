"""Free chapter summaries from the Learn with Anil books: /ap-history/<chapter>.html and the hub /ap-history/ (ChatGPT traffic roadmap W8).

Anil, 18 Dec 2026: free public chapter-summary pages from his AP History, AP Economy and Polity books, with each chapter's previous questions,
while the full books stay in the All-in-One Pass. So a page here is a short summary written for the web (about 600-900 words), never the book's text.

Data, src/chapter-notes/:
- books.json: one entry per book (id, dir = the folder of the pages, names, the study-material page of the book, the exams it is for);
- <book id>-questions.json: chapter number -> the questions of that chapter as "<exam id>/<question id>", sorted by hand from the exams' own papers;
- <book id>-<nn>.json: one chapter: n, slug, name (short), title (at most 65 characters), h1, desc, lede (the answer first), `glance` (rows of the
  "at a glance" table), `parts` (list of blocks: ["h", id, heading], ["p", text], ["ul", [items]], ["table", [head], [rows]], ["note", text]),
  `revise` (one-line facts), `faqs`, optional `sources` ([url, name] rows, shown at the foot; 21 Dec 2026) and `updated`. **bold** is the only markup. A chapter without its file is named in the hub without a link.
Each page shows every question of the chapter with the official answer (no explanations: they stay in the pass). A question whose key printed only the
answer (`lwo`: the other options are Learn with Anil's) is shown with its answer alone.
"""
import datetime
import glob
import json
import os
import re

REL = ' rel="nofollow noopener" target="_blank"'   # official and news sources open in a new tab
LINKS = {}   # exam id -> [(book, number of chapter pages)], read by pyq_page
CSS = ('<style>.cn-q{border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:10px 0;background:var(--surface)}.cn-q p{margin:0 0 6px;white-space:pre-line}'
       '.cn-q ol{margin:0 0 6px;padding-left:22px}.cn-q small{color:var(--muted,#55627C)}.cn-q .ok{font-weight:700;color:#0B7A43}:root[data-theme="dark"] .cn-q .ok{color:#5BD69A}'
       '.gd-w .facts td,.gd-w .facts th{overflow-wrap:normal}.gd-w .facts td:nth-child(3),.gd-w .facts td:nth-child(4){min-width:96px}'   # wide tables scroll sideways on a phone instead of breaking words
       '.cn-nav{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:20px 0}'
       '.cn-cta{border:2px solid var(--accent,#1d4ed8);border-radius:14px;padding:14px 16px;margin:18px 0;background:var(--accent-soft,#eef2ff)}</style>')


def load(src):
    d = os.path.join(src, 'chapter-notes')
    if not os.path.exists(os.path.join(d, 'books.json')): return []
    out = []
    for b in json.load(open(os.path.join(d, 'books.json'), encoding='utf-8'))['books']:
        ch = [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(d, f'{b["id"]}-[0-9][0-9].json')))]
        qm = json.load(open(os.path.join(d, f'{b["id"]}-questions.json'), encoding='utf-8'))
        out.append((b, ch, qm))
    return out


def _b(B, t):
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', B.esc(t))


def _table(B, head, rows):
    h = '<tr>' + ''.join(f'<th>{_b(B, x)}</th>' for x in head) + '</tr>' if head else ''
    return ('<div class="gd-w"><table class="facts">' + h
            + ''.join('<tr>' + ''.join(f'<th scope="row">{_b(B, c)}</th>' if not i else f'<td>{_b(B, c)}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows) + '</table></div>')


def _parts(B, parts):
    out = []
    for x in parts:
        k = x[0]
        if k == 'h': out.append(f'<h2 id="{B.esc(x[1])}">{_b(B, x[2])}</h2>')
        elif k == 'p': out.append(f'<p>{_b(B, x[1])}</p>')
        elif k == 'ul': out.append('<ul>' + ''.join(f'<li>{_b(B, i)}</li>' for i in x[1]) + '</ul>')
        elif k == 'table': out.append(_table(B, x[1], x[2]))
        elif k == 'note': out.append(f'<p class="note">{_b(B, x[1])}</p>')
        else: raise SystemExit(f'chapter_notes: unknown block {k}')
    return ''.join(out)


def words(c):
    """Words of the summary itself (not the questions), for the smoke test and the 600-900 word rule."""
    t = [c['lede']] + [x for r in c.get('glance', []) for x in r] + c.get('revise', []) + [x for f in c.get('faqs', []) for x in f]
    for p in c['parts']:
        for x in p[1:]: t.append(json.dumps(x, ensure_ascii=False) if isinstance(x, list) else x)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.,-]*", ' '.join(t)))


def _q(B, conf, p, q):
    esc = B.esc
    pl = B.gk_pages._plain
    a = q.get('a'); a = a if isinstance(a, list) else ([a] if isinstance(a, int) else [])
    o = q.get('o') if isinstance(q.get('o'), list) else []
    txt = esc(re.sub(r'\n\s*\n+', '\n', str(q['q']).replace('```', '')).strip())
    ref = f'<small><a href="{conf["pb"]}q/{q["id"]}.html">{esc(B.paper_kw(conf, p))}, Q{q["n"]}</a></small>'
    if q.get('lwo') or not o:   # the key printed only the answer
        ans = ' / '.join(pl(o[i]) for i in a) if o else pl(q.get('at') or '')
        return f'<div class="cn-q"><p><b>{txt}</b></p><p class="ok">Official answer: {esc(ans)} ✓</p>{ref}</div>'
    li = ''.join(f'<li{" class=ok" if i in a else ""}>{esc(pl(x))}{" ✓" if i in a else ""}</li>' for i, x in enumerate(o))
    return f'<div class="cn-q"><p><b>{txt}</b></p><ol type="a">{li}</ol>{ref}</div>'


def page(B, b, c, chs, rows, total):
    esc, SITE_URL = B.esc, B.SITE_URL
    rel = f'{b["dir"]}/{c["slug"]}.html'
    can = f'{SITE_URL}/{rel}'
    price = B.PAY['pyq_price']
    exams = []
    for cf, _, _ in rows:
        if cf['seo'] not in exams: exams.append(cf['seo'])
    body = [B.exam_guides.CSS, CSS,
            f'<p class="gd-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(c["updated"])} · Chapter {c["n"]} of {total} · a short free summary of the chapter in the book '
            f'<a href="{b["page"]}">{esc(b["book"])}</a></p>']
    if c.get('glance'): body.append(f'<h2 id="glance">{esc(c["name"])} at a glance</h2>' + _table(B, None, c['glance']))
    body.append(_parts(B, c['parts']))
    if rows:
        n = len(rows)
        body.append(f'<h2 id="asked">Previous year questions on {esc(c["name"])}: {n} with official answers</h2>'
                    f'<p>The questions of this chapter in the official papers on this site ({esc(", ".join(exams))}), newest first; one asked again in the same words is shown once. ✓ marks the answer in the board\'s key.</p>'
                    + ''.join(_q(B, *r) for r in rows)
                    + f'<p class="note">The explanation of each answer, and these questions as a timed quiz, are in the practice app with the ₹{price} All-in-One Pass.</p>')
    if c.get('revise'): body.append('<h2 id="revise">Quick revision</h2><ul>' + ''.join(f'<li>{_b(B, x)}</li>' for x in c['revise']) + '</ul>')
    fq = c.get('faqs', [])
    body.append('<h2 id="faq">Questions students ask</h2>' + ''.join(f'<details class="qa" open><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in fq)
                + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in fq]}, ensure_ascii=False) + '</script>')
    body.append(f'<div class="cn-cta"><b>The full chapter is in the book.</b> {esc(b["pitch"])} <a href="{b["page"]}">See the book and its free sample</a> · it comes with the ₹{price} All-in-One Pass.</div>')
    i = [x['n'] for x in chs].index(c['n'])
    pv, nx = (chs[i - 1] if i else None), (chs[i + 1] if i + 1 < len(chs) else None)
    body.append('<div class="cn-nav">' + (f'<a href="/{b["dir"]}/{pv["slug"]}.html">← {esc(pv["name"])}</a>' if pv else '<span></span>')
                + f'<a href="/{b["dir"]}/">All {esc(b["name"])} chapters</a>' + (f'<a href="/{b["dir"]}/{nx["slug"]}.html">{esc(nx["name"])} →</a>' if nx else '<span></span>') + '</div>')
    body.append('<h2 id="more">Practise more</h2><ul>' + ''.join(f'<li><a href="{u}">{esc(t)}</a></li>' for t, u in b['more']) + '</ul>')
    if c.get('sources'): body.append('<h2 id="sources">Sources</h2><ul>' + ''.join(f'<li><a href="{esc(u)}"{"" if u.startswith("/") else REL}>{esc(t)}</a></li>' for u, t in c['sources']) + '</ul>')
    crumbs = [('Home', SITE_URL + '/'), (b['name'], f'{SITE_URL}/{b["dir"]}/'), (c['name'], can)]
    html = B.static_page(0, c['title'], c['desc'], can, c['h1'], esc(c['lede']), ''.join(body), crumbs, None, ename=b['name'], at_root=True, head_all=True,
                         foot_text='A free summary from the Learn with Anil book named on the page; questions and answers from the official papers and keys of each board; compiled by Jupudi Anil Kumar, Learn with Anil.',
                         eyebrow=f'{esc(b["name"])} · Chapter {c["n"]} · Updated {esc(c["updated"])}')
    return rel, html


def hub(B, b, chs, qm):
    esc, SITE_URL = B.esc, B.SITE_URL
    can = f'{SITE_URL}/{b["dir"]}/'
    made = {c['n']: c for c in chs}
    upd = max((c['updated'] for c in chs), key=lambda d: datetime.datetime.strptime(d, '%d %B %Y'))
    tot = sum(len(v) for v in qm.values())
    rows = ''
    for i, t in enumerate(b['chapters'], 1):
        nm = f'<a href="/{b["dir"]}/{made[i]["slug"]}.html">{esc(t)}</a>' if i in made else f'{esc(t)} <small>(summary coming soon)</small>'
        rows += f'<tr><th scope="row">{i}</th><td>{nm}</td><td class="n">{len(qm.get(str(i), []))}</td></tr>'
    top = sorted(((len(v), int(k)) for k, v in qm.items()), reverse=True)[:3]
    lede = esc(f'{b["name"]} in {len(b["chapters"])} chapters, with the {tot} questions {b["board"]} asked on them sorted chapter by chapter. '
               f'Most asked: ' + ', '.join(f'{b["chapters"][k - 1]} ({n})' for n, k in top) + (f'. Every chapter has a free summary with its questions and official answers.' if len(chs) == len(b['chapters']) else f'. {len(chs)} chapter summaries are free to read now.'))
    body = (B.exam_guides.CSS + CSS + f'<p class="gd-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(upd)}</p>'
            f'<h2 id="chapters">Chapters, and how many questions each one got</h2><div class="gd-w"><table class="facts"><tr><th>No.</th><th>Chapter</th><th class="n">Questions asked</th></tr>{rows}'
            f'<tr><th scope="row"></th><td><b>Total</b></td><td class="n"><b>{tot}</b></td></tr></table></div>'
            f'<p class="note">Counted from the official papers on this site: {esc(b["count_note"])}</p>'
            f'<div class="cn-cta"><b>{esc(b["book"])}</b>: {esc(b["pitch"])} <a href="{b["page"]}">See the book and its free sample</a> (with the ₹{B.PAY["pyq_price"]} All-in-One Pass).</div>'
            '<h2 id="more">Practise more</h2><ul>' + ''.join(f'<li><a href="{u}">{esc(t)}</a></li>' for t, u in b['more']) + '</ul>')
    html = B.static_page(0, b['hub_title'], b['hub_desc'], can, b['hub_h1'], lede, body, [('Home', SITE_URL + '/'), (b['name'], can)], None, ename=b['name'], at_root=True, head_all=True,
                         foot_text='Free summaries from the Learn with Anil books; questions and answers from the official papers and keys of each board; compiled by Jupudi Anil Kumar, Learn with Anil.',
                         eyebrow=f'Free notes · Updated {esc(upd)}')
    return f'{b["dir"]}/index.html', html


def build(B, loaded, dist, src):
    """Write the chapter pages and the hub of each book; return {rel: None} for the sitemap."""
    LINKS.clear(); build.made = []
    byq = {}
    for conf, papers, questions in loaded:
        pm = {p['id']: p for p in papers}
        for q in questions:
            if q['p'] in pm: byq[f'{conf["id"]}/{q["id"]}'] = (conf, pm[q['p']], q)
    out = {}
    for b, chs, qm in load(src):
        if not chs: continue
        allq = [k for v in qm.values() for k in v]
        miss = [k for k in allq if k not in byq]
        if miss or len(allq) != len(set(allq)): raise SystemExit(f'chapter_notes: {b["id"]}-questions.json: not found {miss[:6]}, or a question under two chapters')
        for c in chs:
            if len(c['title']) > 65: raise SystemExit(f'chapter_notes: title over 65 characters: {c["title"]}')
            rel, html = page(B, b, c, chs, [byq[k] for k in qm.get(str(c['n']), [])], len(b['chapters']))
            fp = os.path.join(dist, 'site', rel); os.makedirs(os.path.dirname(fp), exist_ok=True)
            open(fp, 'w', encoding='utf-8').write(html); out[rel] = None
            build.made.append((b, c, rel, len(qm.get(str(c['n']), []))))
        rel, html = hub(B, b, chs, qm)
        open(os.path.join(dist, 'site', rel), 'w', encoding='utf-8').write(html); out[f'{b["dir"]}/'] = None
        for e in b['exams']: LINKS.setdefault(e, []).append((b, chs))
        print(f'  {b["name"]} chapter summaries: {len(chs)} pages + hub')
    return out


build.made = []


def llms_lines(B):
    return [f'- [{c["title"]}]({B.SITE_URL}/{rel}): {c["desc"]} {n} previous year questions with official answers.' for b, c, rel, n in build.made]


def link_html(B, conf):
    """On the PYQs page of each exam the book is for."""
    return ''.join(f'<p class="note"><b>Free {B.esc(b["name"])} notes, chapter by chapter, with the questions asked:</b> <a href="/{b["dir"]}/">all {len(b["chapters"])} chapters with question counts</a>'
                   + ''.join(f' · <a href="/{b["dir"]}/{c["slug"]}.html">{B.esc(c["name"])}</a>' for c in chs) + '</p>' for b, chs in LINKS.get(conf['id'], []))


def topic_html(B, slug):
    """On the cross-exam topic page of a book's subject (books.json 'topics')."""
    return ''.join(f'<p class="note"><b>Read the chapters first:</b> <a href="/{b["dir"]}/">{B.esc(b["name"])} notes, chapter by chapter</a></p>' for b in {id(x[0]): x[0] for x in build.made}.values() if slug in b.get('topics', []))
