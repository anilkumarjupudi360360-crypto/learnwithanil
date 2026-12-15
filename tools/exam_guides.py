"""Exam guide pages: /<exam>/syllabus-exam-pattern.html (ChatGPT traffic roadmap, workstream W2; 13 Dec 2026).

Anil, 13 Dec 2026: "need more people to visit from chatgpt ... apart from pyqs there are many things chatgpt can show me as source".
Students ask ChatGPT for an exam's syllabus, pattern, eligibility and "which topics are asked most". Each page answers that in its
first two lines, from the official notification (shown as the source), and adds the part only this site has: how many questions
each subject and topic got in the board's own previous papers, counted from the site's subject tags.

Data: src/exam-guides.json (one entry per exam; 'groups' name the papers whose questions are counted).
build.py calls load() for the links (exam home, PYQs page, notification pages, llms.txt) and build() to write the pages.
Questions and answers stay where they are (paper pages); this page shows only counts and links, so the paid model is unchanged.
"""
import json
import os
from collections import Counter

FILE = 'syllabus-exam-pattern.html'
CSS = ('<style>main{overflow-wrap:break-word}main td{overflow-wrap:anywhere}.gd-by{font-size:15px;color:var(--muted,#55627C);margin:0 0 14px}'
       '.gd-w{overflow-x:auto;margin:8px 0 6px}.gd-w table{min-width:100%}.gd-w td.n,.gd-w th.n{text-align:right;white-space:nowrap}'
       '.gd-bar{display:inline-block;height:9px;border-radius:5px;background:var(--accent,#1d4ed8);vertical-align:middle;margin-right:6px;opacity:.75}'
       '.qa{border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:8px 0;background:var(--surface)}.qa summary{font-weight:700;cursor:pointer}.qa p{margin:8px 0 2px}'
       '.gd-sum{border:1px solid var(--line);border-left:4px solid var(--accent,#1d4ed8);border-radius:12px;padding:12px 16px;margin:0 0 16px;background:var(--surface)}'
       '.gd-sum p{margin:6px 0}</style>')


def load(src):
    p = os.path.join(src, 'exam-guides.json')
    if not os.path.exists(p): return {}
    return {g['exam']: g for g in json.load(open(p, encoding='utf-8'))['guides']}


def rel_of(conf):
    # an exam with no folder of its own (APPSC Group-II) keeps its pages under its pb path (/appsc-group-2/), like pyqs.html and mock-test.html
    return (conf['dir'] + '/' if conf.get('dir') else conf['pb'].strip('/') + '/') + FILE


def _pct(a, b):
    return f'{(100.0 * a / b):.1f}%' if b else '–'


def _count(n):
    return 'only' if n == 1 else str(n)   # "the only ... paper", not "the 1 ... paper"


def _ands(xs):
    return ', '.join(xs[:-1]) + ' and ' + xs[-1] if len(xs) > 1 else (xs[0] if xs else '')


def weightage(conf, papers, questions, group):
    """Counts for one group of papers: per subject per paper, and the most-asked topics."""
    want = group['papers']
    ps = [p for p in papers if p['id'] in want]
    ps.sort(key=lambda p: want.index(p['id']))
    ids = {p['id'] for p in ps}
    qs = [q for q in questions if q['p'] in ids]
    subj = [s for s in conf['subjects']]
    per = {p['id']: Counter(q['s'] for q in qs if q['p'] == p['id']) for p in ps}
    tot = Counter(q['s'] for q in qs)
    topics = Counter((q['s'], q['t']) for q in qs)
    tpapers = {}
    for q in qs: tpapers.setdefault((q['s'], q['t']), set()).add(q['p'])
    rows = [(s, tot[s[0]]) for s in subj if tot.get(s[0])]
    rows.sort(key=lambda r: -r[1])
    return dict(papers=ps, qs=qs, per=per, rows=rows, total=len(qs), topics=topics.most_common(10), tpapers=tpapers)


def _years(ps):
    ys = sorted({p['year'] for p in ps})
    return f'{ys[0]}–{ys[-1]}' if len(ys) > 1 else (str(ys[0]) if ys else '')


def _summary_line(G, name, label, W):
    if not W['total']: return ''
    top = [f'{s[1]} {_pct(n, W["total"])}' for s, n in W['rows'][:3]]
    n = len(W['papers'])
    if len(W['rows']) > 1 and len({c for _, c in W['rows']}) == 1:   # every subject the same size by design (SSC CHSL, CTET): no "biggest" (15 Dec 2026)
        return (f'In the {_count(n)} {label} paper{"s" if n > 1 else ""} on this site ({_years(W["papers"])}, {W["total"]:,} questions), the questions were split equally: '
                f'{_ands([s[1] for s, _ in W["rows"]])} each had {_pct(W["rows"][0][1], W["total"])} of them.')
    return (f'In the {_count(n)} {label} paper{"s" if n > 1 else ""} on this site ({_years(W["papers"])}, {W["total"]:,} questions), the biggest subjects were '
            f'{_ands(top)} of all questions.')


def _weight_html(B, conf, label, W):
    esc = B.esc
    if not W['total']: return ''
    base = '/' + (conf['dir'] + '/' if conf.get('dir') else '')
    subjd = {s[0]: s for s in conf['subjects']}
    cols = [(p['short'], p['title'], [p['id']]) for p in W['papers']]
    if len(cols) > 8:   # 15 Dec 2026 (SSC GD: 42 shifts; UGC NET Paper 1: 12): one column per year instead of per paper, none if all are from one year
        ys = sorted({p['year'] for p in W['papers']}, reverse=True)
        cols = [(str(y), f'{sum(1 for p in W["papers"] if p["year"] == y)} papers of {y}', [p['id'] for p in W['papers'] if p['year'] == y]) for y in ys]
        if len(cols) == 1: cols = []
    head = ''.join(f'<th class="n" title="{esc(t)}">{esc(c)}</th>' for c, t, _ in cols)
    many = len(cols) > 1
    multi = len(W['papers']) > 1   # the topics table's "Asked in N of M papers" column
    body = ''
    mx = max(n for _, n in W['rows'])
    for s, n in W['rows']:
        link = f'<a href="{base}subjects/{conf["slugp"]}-{s[2]}-pyqs.html">{esc(s[1])}</a>'
        cells = ''.join(f'<td class="n">{sum(W["per"][i].get(s[0], 0) for i in ids)}</td>' for _, _, ids in cols) if many else ''
        bar = f'<span class="gd-bar" style="width:{max(4, round(60 * n / mx))}px" aria-hidden="true"></span>'
        body += f'<tr><th scope="row">{link}</th>{cells}<td class="n">{n}</td><td class="n">{bar}{_pct(n, W["total"])}</td></tr>'
    foot = ''.join(f'<td class="n"><b>{sum(sum(W["per"][i].values()) for i in ids)}</b></td>' for _, _, ids in cols) if many else ''
    table = (f'<div class="gd-w"><table class="facts"><tr><th>Subject</th>{head if many else ""}<th class="n">{"Total" if many else "Questions"}</th><th class="n">Share</th></tr>'
             f'{body}<tr><th scope="row">All subjects</th>{foot}<td class="n"><b>{W["total"]}</b></td><td class="n">100%</td></tr></table></div>')
    trows = ''
    for (s, t), n in W['topics']:
        np_ = len(W['tpapers'][(s, t)])
        trows += (f'<tr><td>{esc(t)}</td><td>{esc(subjd[s][1]) if s in subjd else esc(s)}</td><td class="n">{n}</td><td class="n">{_pct(n, W["total"])}</td>'
                  + (f'<td class="n">{np_} of {len(W["papers"])}</td>' if multi else '') + '</tr>')
    ttable = (f'<div class="gd-w"><table class="facts"><tr><th>Topic</th><th>Subject</th><th class="n">Questions</th><th class="n">Share</th>'
              + ('<th class="n">Asked in</th>' if multi else '') + f'</tr>{trows}</table></div>')
    return (f'<h3>{esc(label)}: questions per subject</h3>{table}'
            f'<h3>{esc(label)}: the 10 most-asked topics</h3>{ttable}')


def page(B, conf, papers, questions, G):
    esc, SITE_URL = B.esc, B.SITE_URL
    rel = rel_of(conf)
    can = f'{SITE_URL}/{rel}'
    Ws = [(g['label'], weightage(conf, papers, questions, g)) for g in G['groups']]
    npapers = len({p['id'] for _, W in Ws for p in W['papers']})
    first = next((x for x in Ws if x[1]['total']), None)
    sline = _summary_line(G, G['name'], first[0], first[1]) if first else ''
    src_url, src_name = G['source']
    by = (f'<p class="gd-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(G["updated"])} · '
          f'Rules from <a href="{esc(src_url)}" rel="nofollow">{esc(src_name)}</a>; question counts from the '
          + (f'only official {esc(G["board"])} paper' if npapers == 1 else f'{npapers} official {esc(G["board"])} papers') + ' on this site.</p>')
    body = [CSS, by]
    tel = getattr(B, 'lang_pages', None)
    if tel: body.append(tel.guide_en_note(B, conf))   # the Telugu version of this guide, where there is one (ChatGPT roadmap W6, 14 Dec 2026)
    if sline: body.append(f'<div class="gd-sum"><p><b>From the previous papers:</b> {esc(sline)} Full tables below.</p></div>')
    # 2. pattern
    body.append(f'<h2 id="pattern">{esc(G["name"])} exam pattern</h2>')
    body.append('<div class="gd-w">' + B.facts_table(G['pattern'], G['pattern_head']) + '</div>')
    if G.get('pattern_note'): body.append(f'<p class="note">{esc(G["pattern_note"])}</p>')
    _mc = getattr(B, 'marks_calc', None)   # the cross-exam marks calculator (ChatGPT roadmap W9 batch 2, 15 Dec 2026)
    if _mc: body.append(_mc.link_html(B, conf))
    # 3. syllabus
    body.append(f'<h2 id="syllabus">{esc(G["name"])} syllabus</h2><p>{esc(G["syllabus_intro"])}</p>')
    body.append(B.facts_table(G['syllabus']))
    if G.get('syllabus_note'): body.append(f'<p class="note">{esc(G["syllabus_note"])}</p>')
    # 4. eligibility, 5. pay, 6. selection
    body.append(f'<h2 id="eligibility">Eligibility and age limit</h2>' + B.facts_table(G['eligibility']))
    _el = getattr(B, 'elig_tool', None)   # the cross-exam age and education checker (ChatGPT roadmap W9, 15 Dec 2026)
    if _el: body.append(_el.link_html(B, conf))
    if G.get('pay_table') or G.get('pay'):   # left out when the source gives no pay (never guessed)
        body.append('<h2 id="salary">Pay scale</h2>')
        if G.get('pay_table'): body.append(B.facts_table(G['pay_table'], G.get('pay_head') or ['Post', 'Pay scale (per month)']))
        if G.get('pay'): body.append(f'<p>{esc(G["pay"])}</p>')
    body.append('<h2 id="selection">Selection process</h2><ol>' + ''.join(f'<li>{esc(x)}</li>' for x in G['selection']) + '</ol>')
    # 7-8. topic weightage (counted from the site's own subject tags)
    body.append(f'<h2 id="weightage">Topic weightage from {esc(G["name"])} previous papers</h2>'
                f'<p>Every question of the {"only official paper" if npapers == 1 else str(npapers) + " official papers"} on this site is tagged with its subject and topic. The tables count those tags: how many questions each '
                f'subject got in each paper, its share of all questions, and the topics asked most. Use them to decide where your study hours go. '
                f'Tap a subject to practise its previous questions.</p>')
    for label, W in Ws: body.append(_weight_html(B, conf, label, W))
    body.append('<p class="note">Counts are from the official question papers on Learn with Anil, tagged by subject and topic by Jupudi Anil Kumar. '
                'A future paper can be balanced differently; the board\'s syllabus is the rule.</p>')
    # 9. links
    body.append(f'<h2 id="practise">Practise {esc(G["name"])} previous papers</h2>'
                f'<p>{esc(G.get("answer_line", "Each paper page shows every question with the official answer."))} Explanations after the free sample, the timed tests and the PDF booklets come with the '
                f'₹149 All-in-One Pass.</p>' + B.practice_links(conf, papers, questions))
    if G.get('links'):
        body.append(f'<h2>More on {esc(G["name"])}</h2><ul>' + ''.join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in G['links']) + '</ul>')
    # FAQ: the questions students ask; the last ones are answered from the counts above
    faqs = [tuple(x) for x in G.get('faqs', [])]
    auto = G.get('auto_faq')   # optional list of group labels that get the counted FAQ (14 Dec 2026: AP DSC has 10 groups; one FAQ each would repeat itself)
    for label, W in Ws:
        if auto is not None and label not in auto: continue
        if W['total'] and W['rows']:
            (s, n) = W['rows'][0]
            tt = W['topics'][0] if W['topics'] else None
            faqs.append((f'Which subject has the most questions in the {G["name"]} {label}?',
                         f'{s[1]}: {n} of {W["total"]:,} questions ({_pct(n, W["total"])}) in the {_count(len(W["papers"]))} {label} paper{"s" if len(W["papers"]) > 1 else ""} on Learn with Anil ({_years(W["papers"])}).'
                         + (f' The most-asked single topic was {tt[0][1]} ({tt[1]} questions).' if tt else '')))
    if faqs:
        body.append('<h2 id="faq">Questions students ask</h2>'
                    + ''.join(f'<details class="qa"{" open" if i < 3 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(faqs))
                    + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}, ensure_ascii=False) + '</script>')
    # 10. source
    more = ''.join(f'; <a href="{esc(u)}" rel="nofollow">{esc(n)}</a>' for u, n in G.get('more_src', []))
    body.append(f'<p class="note">Source: <a href="{esc(src_url)}" rel="nofollow">{esc(src_name)}</a>{more}. Rules can change with a corrigendum or a new notification; '
                f'always check the official website {esc(G["site"])}. Learn with Anil is not connected with {esc(G["board"])}.'
                + (f' {esc(G["src_note"])}' if G.get('src_note') else '') + '</p>')
    crumbs = [('Home', SITE_URL + '/'), (conf['name'], SITE_URL + conf['pb']), ('Syllabus & exam pattern', can)]
    desc = G['desc'].replace('{n}', str(npapers))
    html = B.static_page(0 if conf.get('dir') else 1, G['title'], desc, can, G['h1'], esc(G['lede']), ''.join(body), crumbs, conf,
                         eyebrow=f'Exam guide · Updated {esc(G["updated"])}')
    if tel: html = tel.add_guide_alternates(B, conf, html)   # hreflang en / te / x-default
    return rel, html


def build(B, loaded, dist):
    """Write every guide page whose exam is loaded; returns {rel: None} for the sitemap."""
    out = {}
    for conf, papers, questions in loaded:
        G = B.GUIDES.get(conf['id'])
        if not G: continue
        rel, html = page(B, conf, papers, questions, G)
        fp = os.path.join(dist, 'site', rel)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, 'w', encoding='utf-8').write(html)
        out[rel] = None
    if out: print(f'  exam guides (syllabus & exam pattern): {len(out)} pages')
    return out


def llms_lines(B, loaded):
    L = []
    for conf, papers, questions in loaded:
        G = B.GUIDES.get(conf['id'])
        if not G: continue
        L.append(f'- [{G["title"]}]({B.SITE_URL}/{rel_of(conf)}): pattern, syllabus, eligibility, {"pay and " if (G.get("pay") or G.get("pay_table")) else "and "}selection from {G["source"][1]}, '
                 f'plus questions per subject and the most-asked topics counted from the official {G["board"]} papers on the site.')
    return L
