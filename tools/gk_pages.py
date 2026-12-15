"""State GK fact pages: /gk/<state>/<fact>.html (ChatGPT traffic roadmap, workstream W5; 15 Dec 2026).

Students ask ChatGPT for state GK lists ("national parks in Andhra Pradesh", "wildlife sanctuaries in Telangana list"). The weekly check of
13 Dec found ChatGPT answering those only from state portals, PIB and PRS, so a page of ours must add what they lack: the official list as
one clean table, the source and its date, and the real questions the exam boards asked on that fact, with the official answers.

Each page comes from one entry of src/gk-pages.json:
- every fact in the tables and the text comes from the official source named on the page (MoEFCC, the state's Forest Department, a gazette,
  the state portal), with its "as on" date; nothing is estimated;
- `qids` lists the questions shown under "Asked in exams" as "<exam id>/<question id>", picked by hand from the site's own papers (a word
  match alone picks up a "Kasu Brahmananda Reddy" or a "Kudremukh iron ore" question); each is shown with its options and the official
  answer in bold ✓, linked to its question page; no explanations (paid model);
- `link_from`: exam-id prefixes whose PYQs pages link the page (as do the exams of the questions shown).
/gk/ lists the pages, state by state.
"""
import datetime
import json
import os
import re

DIR = 'gk'
NC = ' class="n"'
LINKS = {}           # exam id -> [(page name, url)], read by pyq_page


def load(src):
    p = os.path.join(src, 'gk-pages.json')
    if not os.path.exists(p): return {}
    return json.load(open(p, encoding='utf-8'))


def _plain(t):
    return re.sub(r'\s+', ' ', str(t).replace('```', ' ')).strip()


def _num(x):
    return f'{x:,.2f}'.rstrip('0').rstrip('.') if isinstance(x, float) else (f'{x:,}' if isinstance(x, int) else str(x))


def _table(B, T):
    """One table of the entry: head, rows; with `total` (index of a number column) a last row sums it and counts the rows."""
    esc = B.esc
    h = '<tr>' + ''.join(f'<th{NC if i in T.get("num", []) else ""}>{esc(x)}</th>' for i, x in enumerate(T['head'])) + '</tr>'
    body = ''
    for r in T['rows']:
        body += '<tr>' + ''.join((f'<th scope="row">{esc(str(c))}</th>' if not i else f'<td{NC if i in T.get("num", []) else ""}>{esc(_num(c))}</td>')
                                 for i, c in enumerate(r)) + '</tr>'
    if T.get('total') is not None:
        k = T['total']
        tot = sum(float(r[k]) for r in T['rows'])
        cells = ''.join(f'<td class="n"><b>{_num(round(tot, 2))}</b></td>' if i == k else '<td></td>' for i in range(1, len(T['head'])))
        body += f'<tr><th scope="row">{esc(T.get("total_label", "Total"))}: {len(T["rows"])}</th>{cells}</tr>'
    return f'<div class="gd-w"><table class="facts">{h}{body}</table></div>'


def _qhtml(B, conf, p, q):
    esc = B.esc
    o = q.get('o') if isinstance(q.get('o'), list) else []
    a = q.get('a'); a = a if isinstance(a, list) else ([a] if isinstance(a, int) else [])
    right = set(a)
    ol = ''.join(f'<li>{"<b>" if i in right else ""}{esc(_plain(x))}{" ✓</b>" if i in right else ""}</li>' for i, x in enumerate(o))
    return (f'<li><p><b>{esc(_plain(q["q"]))}</b></p>' + (f'<ol type="a">{ol}</ol>' if ol else '')
            + f'<p class="sm"><a href="{conf["pb"]}q/{q["id"]}.html">{esc(B.paper_kw(conf, p))}, Q{q["n"]}</a></p></li>')


def page(B, E, qrows, updated):
    esc, SITE_URL = B.esc, B.SITE_URL
    rel = f'{DIR}/{E["state"]}/{E["slug"]}.html'
    can = f'{SITE_URL}/{rel}'
    srcs = ' · '.join(f'<a href="{esc(u)}" rel="nofollow">{esc(n)}</a>' for u, n in E['sources'])
    body = [B.exam_guides.CSS,
            f'<p class="gd-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(updated)} · '
            f'As of {esc(E["asof"])} · Source: {srcs}</p>']
    for T in E['tables']:
        body.append(f'<h2 id="{esc(T["id"])}">{esc(T["h"])}</h2>' + (f'<p>{esc(T["p"])}</p>' if T.get('p') else '') + _table(B, T)
                    + (f'<p class="note">{esc(T["note"])}</p>' if T.get('note') else ''))
    if E.get('facts'):
        body.append(f'<h2 id="facts">{esc(E["facts_h"])}</h2>' + B.facts_table(E['facts'])
                    + (f'<p class="note">{esc(E["facts_note"])}</p>' if E.get('facts_note') else ''))
    # asked in exams: the questions the boards asked on these facts, from the site's own papers, with the official answers
    if qrows:
        li = ''.join(_qhtml(B, c, p, q) for c, p, q in qrows)
        boards = []
        for c, _, _ in qrows:
            if c['seo'] not in boards: boards.append(c['seo'])
        body.append(f'<h2 id="asked">Asked in exams: {len(qrows)} question{"s" if len(qrows) > 1 else ""} on these facts</h2>'
                    f'<div class="card" style="padding:12px 16px"><p>From the official papers on this site ({esc(", ".join(boards))}). The correct option is in bold with ✓, '
                    f'as in the official key. Explanations are in the practice app with the ₹{B.PAY["pyq_price"]} All-in-One Pass (the first few of every paper are free).</p>'
                    f'<ol class="lq">{li}</ol></div>')
    body.append('<style>.lq>li{margin:0 0 14px}.lq p{margin:4px 0}.sm{font-size:14px;color:var(--muted,#55627C)}</style>')
    faqs = [tuple(x) for x in E.get('faqs', [])]
    if faqs:
        body.append('<h2 id="faq">Questions students ask</h2>'
                    + ''.join(f'<details class="qa"{" open" if i < 3 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(faqs))
                    + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}, ensure_ascii=False) + '</script>')
    if E.get('more'):
        body.append('<h2 id="more">Practise more</h2><ul>' + ''.join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in E['more']) + '</ul>')
    body.append(f'<p class="note">Sources: {srcs}.' + (f' {esc(E["src_note"])}' if E.get('src_note') else '') + '</p>'
                f'<p><a href="/{DIR}/">All state GK lists</a></p>')
    crumbs = [('Home', SITE_URL + '/'), ('State GK', SITE_URL + f'/{DIR}/'), (E['short'], can)]
    html = B.static_page(0, E['title'], E['desc'], can, E['h1'], esc(E['lede']), ''.join(body), crumbs, None, ename='State GK', at_root=True, head_all=True,
                         foot_text='Facts from the official sources named on each page; questions and answers from the official papers and keys of each board; compiled by Jupudi Anil Kumar, Learn with Anil.',
                         eyebrow=f'{esc(E["state_name"])} GK · Updated {esc(updated)}')
    return rel, html, dict(name=E['short'], state=E['state_name'], url='/' + rel, title=E['title'], llm=E['llm'], nq=len(qrows))


def hub(B, made, updated):
    esc, SITE_URL = B.esc, B.SITE_URL
    rel = f'{DIR}/index.html'
    can = f'{SITE_URL}/{DIR}/'
    states = []
    for m in made:
        if m['state'] not in states: states.append(m['state'])
    li = ''.join(f'<h2>{esc(s)}</h2><ul>' + ''.join(f'<li><a href="{m["url"]}">{esc(m["name"])}</a>' + (f' · {m["nq"]} exam questions on it' if m['nq'] else '') + '</li>'
                                                     for m in made if m['state'] == s) + '</ul>' for s in states)
    body = (f'<p class="gd-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(updated)}</p>'
            f'<p>Each page gives one state GK list from its official source (with the source\'s date), and the questions the exam boards asked on it, '
            f'with the official answers.</p>{li}')
    lede = esc(f'{len(made)} state GK lists for {", ".join(states)}, each from its official source, with the previous year questions asked on it.')
    html = B.static_page(0, 'State GK Lists with Previous Year Questions (AP, Telangana, Karnataka) | Learn with Anil',
                         'State GK lists for Andhra Pradesh, Telangana and Karnataka from official sources (MoEFCC, the Forest Survey of India, the state Forest Departments, the Indian Bureau of Mines), each with the exam questions asked on it and the official answers.',
                         can, 'State GK lists, from official sources, with the questions asked in exams', lede, body,
                         [('Home', SITE_URL + '/'), ('State GK', can)], None, ename='State GK', at_root=True, head_all=True,
                         foot_text='Facts from the official sources named on each page; questions and answers from the official papers and keys of each board; compiled by Jupudi Anil Kumar, Learn with Anil.',
                         eyebrow=f'Updated {esc(updated)}')
    return rel, html


def build(B, loaded, dist, src):
    """Write the GK pages and the /gk/ hub; fill LINKS for the PYQs pages; return {rel: None} for the sitemap."""
    cfg = load(src)
    if not cfg: return {}
    byq = {}
    for conf, papers, questions in loaded:
        pm = {p['id']: p for p in papers}
        for q in questions:
            if q['p'] in pm: byq[f'{conf["id"]}/{q["id"]}'] = (conf, pm[q['p']], q)
    out, made = {}, []
    LINKS.clear()
    ids = [c['id'] for c, _, _ in loaded]
    for E in cfg['list']:
        missing = [k for k in E.get('qids', []) if k not in byq]
        if missing: raise SystemExit(f'gk_pages: {E["slug"]}: questions not found: {missing}')
        qrows = [byq[k] for k in E.get('qids', [])]
        rel, html, m = page(B, E, qrows, E.get('updated') or cfg['updated'])
        fp = os.path.join(dist, 'site', rel)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, 'w', encoding='utf-8').write(html)
        out[rel] = None
        made.append(m)
        for eid in sorted({c['id'] for c, _, _ in qrows} | {i for i in ids if any(i.startswith(x) for x in E.get('link_from', []))}):
            LINKS.setdefault(eid, []).append((m['name'], m['url']))
    if made:
        rel, html = hub(B, made, max([cfg['updated']] + [E['updated'] for E in cfg['list'] if E.get('updated')], key=lambda d: datetime.datetime.strptime(d, '%d %B %Y')))
        open(os.path.join(dist, 'site', rel), 'w', encoding='utf-8').write(html)
        out[f'{DIR}/'] = None
        print(f'  state GK pages: {len(made)} pages + hub')
    build.made = made
    return out


def llms_lines(B):
    return [f'- [{m["title"]}]({B.SITE_URL}{m["url"]}): {m["llm"]}' for m in getattr(build, 'made', [])]


def pyq_links_html(B, conf):
    xs = LINKS.get(conf['id'], [])
    if not xs: return ''
    return ('<p class="note"><b>State GK lists with the questions asked in exams:</b> '
            + ' · '.join(f'<a href="{u}">{B.esc(n)}</a>' for n, u in xs) + '</p>')
