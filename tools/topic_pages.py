"""Topic pages across exams: /topics/<slug>-pyqs.html, "most repeated questions" (ChatGPT traffic roadmap, workstream W4; 14 Dec 2026).

Students ask ChatGPT "<topic> questions asked in APPSC / TGPSC / KEA" and "most repeated <topic> questions". The weekly check of 13 Dec found ChatGPT
already answering those from our subject PYQ pages. Each topic page is built only from the site's own data: every question of every exam that
carries the topic tag (src/topic-pages.json names the tags), counted by exam and by year, the questions asked again in later papers (same
correct answer, nearly the same wording), and the latest questions with their official answers. Explanations stay in the app (paid model).
/topics/ lists the topic pages; each exam's PYQs page links the topic pages it has questions in.
"""
import datetime
import json
import os
import re
from collections import Counter, defaultdict

DIR = 'topics'
LATEST = 30          # newest questions shown with their answers
MIN_Q = 30           # a topic page needs at least this many questions (roadmap rule)
STOP = set('the of a an in and to is was which following who what by for on with from as at be are were it its this that these those one not or '
           'correct statement statements given below choose answer code select codes using option options among about has have had'.split())
LINKS = {}           # exam id -> [(topic name, url, questions of that exam)], read by pyq_page


def load(src):
    p = os.path.join(src, 'topic-pages.json')
    if not os.path.exists(p): return {}
    return json.load(open(p, encoding='utf-8'))


def _ands(xs):
    return ', '.join(xs[:-1]) + ' and ' + xs[-1] if len(xs) > 1 else (xs[0] if xs else '')


def _yspan(ys):
    return f'{ys[0]}–{ys[-1]}' if len(ys) > 1 and ys[0] != ys[-1] else str(ys[0])


def _words(t):
    return {w for w in re.findall(r'[a-z0-9]+', t.lower()) if w not in STOP and len(w) > 1}


def _opts(q):
    o = q.get('o')
    return o if isinstance(o, list) else []


def _ans(q):
    a = q.get('a')
    return a if isinstance(a, list) else ([a] if isinstance(a, int) else [])


def _right(q):
    o = _opts(q)
    return [o[i] for i in _ans(q) if isinstance(i, int) and 0 <= i < len(o)]


def _plain(t):
    return re.sub(r'\s+', ' ', str(t).replace('```', ' ')).strip()


def collect(B, loaded, T):
    """Every question with this topic tag, with its exam and paper. 15 Dec 2026 (W4 batch 4): an entry may give 'tags' (several tag names: the same
    topic is tagged differently in different exams, e.g. 'Panchayati Raj', 'Local Government', 'Panchayat Raj & Local Bodies') and 'match' (a regular
    expression the question's own words must contain, for a topic finer than the tags, e.g. Fundamental Rights inside the polity tags)."""
    T = {'tag': T} if isinstance(T, str) else T
    tags = set(T.get('tags') or [T['tag']])
    rx = re.compile(T['match'], re.I) if T.get('match') else None
    rows = []
    for conf, papers, questions in loaded:
        if conf.get('ncert') or conf.get('mockonly'): continue
        pm = {p['id']: p for p in papers}
        subj = {s[0]: s for s in conf['subjects']}
        for q in questions:
            if (q.get('t') or '').strip() not in tags or q['p'] not in pm: continue
            if rx and not rx.search(_plain(q['q'])): continue
            if any('img' in k or 'fig' in k for k in q): continue   # figure questions need their picture; they stay on the paper pages
            rows.append(dict(conf=conf, p=pm[q['p']], q=q, s=subj.get(q['s'])))
    return rows


def _key(r):
    return (int(r['p']['year']), ' '.join(sorted(_words(_plain(r['q']['q'])))), tuple(_plain(x).lower() for x in _right(r['q'])))


def distinct(rows):
    """One entry per distinct question: a paper that several notifications shared (e.g. APPSC's common General Studies paper of 2026) is counted
    once, with every exam it appeared in."""
    seen = {}
    for r in rows:
        k = _key(r)
        if k in seen: seen[k]['also'].append(r)
        else: seen[k] = dict(r, also=[r])
    return list(seen.values())


def repeats(rows, limit=12):
    """Questions asked again: same correct answer and at least 60% of the same words, in different papers."""
    items = []
    for r in rows:
        if r['conf'].get('frompapers'): continue   # 15 Dec 2026: OLM's practice sets are copies of other boards' questions, not a new asking (W4 batch 4)
        right = [_plain(x).lower() for x in _right(r['q'])]
        if not right: continue
        items.append((r, _words(_plain(r['q']['q'])), right[0]))
    used, groups = set(), []
    for i, (r, w, a) in enumerate(items):
        if i in used or len(w) < 4: continue
        g = [i]
        for j in range(i + 1, len(items)):
            if j in used: continue
            r2, w2, a2 = items[j]
            if a2 != a or len(w2) < 4: continue
            if len(w & w2) / len(w | w2) >= 0.6: g.append(j)
        if len({items[k][0]['p']['year'] for k in g}) > 1:   # asked again in another year (not the same paper shared by two exams)
            used.update(g)
            groups.append([items[k][0] for k in g])
    groups.sort(key=lambda g: (-len(g), -max(int(x['p']['year']) for x in g)))
    return groups[:limit]


def _src(B, r):
    return f'{B.paper_kw(r["conf"], r["p"])}, Q{r["q"]["n"]}'


def _qurl(r):
    return f'{r["conf"]["pb"]}q/{r["q"]["id"]}.html'


def _surl(r):
    c, s = r['conf'], r['s']
    return '/' + (c['dir'] + '/' if c['dir'] else '') + f'subjects/{c["slugp"]}-{s[2]}-pyqs.html' if s else c['pb']


def page(B, T, rows, updated, alt=None):
    """alt (15 Dec 2026): [(lang, entry)] of this topic's regional-language versions, for hreflang and a "తెలుగులో:" line under the byline."""
    esc, SITE_URL = B.esc, B.SITE_URL
    rel = f'{DIR}/{T["slug"]}-pyqs.html'
    can = f'{SITE_URL}/{rel}'
    name = T['name']
    by_exam = defaultdict(list)
    for r in rows: by_exam[r['conf']['id']].append(r)
    exams = sorted(by_exam.values(), key=lambda rs: -len(rs))
    papers = {(r['conf']['id'], r['p']['id']) for r in rows}
    years = sorted({int(r['p']['year']) for r in rows})
    span = _yspan(years)
    top = [f'{rs[0]["conf"]["seo"]} ({len(rs)})' for rs in exams[:3]]
    boards = []
    for rs in exams:
        b = rs[0]['conf']['board']
        if b not in boards: boards.append(b)
    uniq = distinct(rows)
    groups = repeats(uniq)
    lede = (f'{name}: {len(uniq):,} different questions in the official papers of {len(exams)} exams on Learn with Anil ({span}); '
            f'most often in {_ands(top)}. '
            f'Below: how often each exam asked it, year by year, ' + (f'{len(groups)} question{"s" if len(groups) > 1 else ""} asked again in a later year, ' if groups else '')
            + f'and the {min(LATEST, len(uniq))} latest questions with the official answers.')
    body = [B.exam_guides.CSS,
            f'<p class="gd-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(updated)} · Counted from the official papers and keys on this site '
            f'(topic tags by Jupudi Anil Kumar).</p>'] + ([f'<p class="note">{esc(T["note"])}</p>'] if T.get('note') else [])
    for lg, L in (alt or []):   # the page in Telugu (W6 for the topic pages, 15 Dec 2026)
        body.append(f'<p class="note" lang="{lg}"><b>{LW[lg]["in_"]}</b> <a href="/{lang_rel(T["slug"], lg)}" hreflang="{lg}">{esc(L["h1"])}</a></p>')
    # 1. by exam
    trs = ''
    for rs in exams:
        c = rs[0]['conf']
        ys = sorted({int(r['p']['year']) for r in rs})
        np_ = len({r['p']['id'] for r in rs})
        trs += (f'<tr><th scope="row"><a href="{_surl(rs[0])}">{esc(c["seo"])}</a></th><td class="n">{len(rs)}</td><td class="n">{np_}</td>'
                f'<td>{_yspan(ys)}</td></tr>')
    body.append(f'<h2 id="exams">{esc(name)} questions in each exam</h2><p>Tap an exam to practise all its questions on this subject.</p>'
                f'<div class="gd-w"><table class="facts"><tr><th>Exam</th><th class="n">Questions</th><th class="n">Papers</th><th>Years</th></tr>{trs}'
                f'<tr><th scope="row">All exams</th><td class="n"><b>{len(rows):,}</b></td><td class="n"><b>{len(papers)}</b></td><td>{span}</td></tr></table></div>')
    # 2. by year
    yc = Counter(int(r['p']['year']) for r in rows)
    ypc = defaultdict(set)
    for r in rows: ypc[int(r['p']['year'])].add((r['conf']['id'], r['p']['id']))
    yrs = ''.join(f'<tr><td>{y}</td><td class="n">{yc[y]}</td><td class="n">{len(ypc[y])}</td></tr>' for y in sorted(yc, reverse=True))
    body.append(f'<h2 id="years">{esc(name)} questions year by year</h2><div class="gd-w"><table class="facts"><tr><th>Year</th><th class="n">Questions</th>'
                f'<th class="n">Papers</th></tr>{yrs}</table></div>')
    # 3. asked again
    if groups:
        li = ''
        for g in groups:
            g = sorted(g, key=lambda r: int(r['p']['year']))
            q0 = g[-1]
            where = '; '.join(f'<a href="{_qurl(x)}">{esc(_src(B, x))}</a>' for r in g for x in r['also'])
            li += (f'<li><p><b>{esc(_plain(q0["q"]["q"]))}</b></p><p>Answer: {esc(_plain(_right(q0["q"])[0]))}</p>'
                   f'<p class="sm">Asked in {len({r["p"]["year"] for r in g})} different years: {where}</p></li>')
        body.append(f'<h2 id="repeated">{esc(name)} questions asked again</h2><p>The same fact was asked again, with the same answer and nearly the same words, '
                    f'in another paper. These are the surest marks: learn them first.</p><ol class="rep">{li}</ol>')
    # 4. latest questions with answers
    latest = sorted(uniq, key=lambda r: (-int(r['p']['year']), r['conf']['seo'], int(re.sub(r'\D', '', str(r['q']['n'])) or 0)))[:LATEST]
    li = ''
    for r in latest:
        q = r['q']
        opts = _opts(q)
        right = set(_ans(q))
        ol = ''.join(f'<li>{"<b>" if i in right else ""}{esc(_plain(o))}{" ✓</b>" if i in right else ""}</li>' for i, o in enumerate(opts))
        li += (f'<li><p><b>{esc(_plain(q["q"]))}</b></p>' + (f'<ol type="a">{ol}</ol>' if ol else '')
               + f'<p class="sm">' + '; '.join(f'<a href="{_qurl(x)}">{esc(_src(B, x))}</a>' for x in r['also']) + '</p></li>')
    body.append(f'<h2 id="latest">The latest {len(latest)} {esc(name)} questions, with the official answers</h2>'
                f'<p>The correct option is in bold with ✓, as in the official key. Explanations are in the practice app with the ₹{B.PAY["pyq_price"]} All-in-One Pass '
                f'(the first few of every paper are free).</p><ol class="lq">{li}</ol>')
    body.append('<style>.rep li,.lq>li{margin:0 0 14px}.rep p,.lq p{margin:4px 0}.sm{font-size:14px;color:var(--muted,#55627C)}</style>')
    # 5. FAQ from the counts
    share = []
    for rs in exams[:3]:
        c = rs[0]['conf']
        allq = rs[0]['conf_total']
        share.append(f'{c["seo"]}: {len(rs)} of its {allq:,} questions ({100.0 * len(rs) / allq:.1f}%)')
    faqs = [(f'How many {name} questions have been asked in exams?',
             f'{len(uniq):,} different questions in the official papers of {len(exams)} exams on Learn with Anil, from {years[0]} to {years[-1]}'
             + (f' ({len(rows):,} counting each exam separately, because some papers were common to several recruitments).' if len(rows) > len(uniq) else '.')),
            (f'Which exam asks the most {name} questions?', '; '.join(share) + '.')]
    if groups:
        g = sorted(groups[0], key=lambda r: int(r['p']['year']))
        faqs.append((f'Which {name} questions are repeated?',
                     (f'{len(groups)} questions were' if len(groups) > 1 else 'One question was') + f' asked again in a later year with the same answer, for example "{_plain(g[-1]["q"]["q"])[:160]}" ({"; ".join(_src(B, r) for r in g)}).'))
    faqs.append((f'Where can I practise {name} previous year questions?',
                 f'On the subject page of each exam listed above (every question with the official answer), and as topic-wise quizzes in the practice app with the ₹{B.PAY["pyq_price"]} All-in-One Pass.'))
    body.append('<h2 id="faq">Questions students ask</h2>'
                + ''.join(f'<details class="qa"{" open" if i < 2 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(faqs))
                + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}, ensure_ascii=False) + '</script>')
    body.append(f'<p><a href="/{DIR}/">All topic-wise previous year question pages</a></p>')
    bl = _ands(boards[:4])
    title = f'{name}: Questions Asked in {_ands(boards[:3]).replace(" and ", " & ")} (with Answers)'
    desc = (f'{name} previous year questions from {len(exams)} exams ({span}): {len(uniq):,} questions counted by exam and year, '
            f'{len(groups)} repeated questions, and the latest {min(LATEST, len(rows))} with official answers. Most in {", ".join(top)}.')
    h1 = f'{name}: previous year questions asked in {bl} exams, with answers'
    crumbs = [('Home', SITE_URL + '/'), ('Topic-wise PYQs', SITE_URL + f'/{DIR}/'), (name, can)]
    html = B.static_page(0, title, desc, can, h1, esc(lede), ''.join(body), crumbs, None, ename='Topic-wise PYQs', at_root=True, head_all=True,
                         foot_text='Questions and answers from the official papers and keys of each board; topic tags and counts by Jupudi Anil Kumar, Learn with Anil.',
                         eyebrow=f'Topic-wise PYQs · Updated {esc(updated)}')
    if alt: html = html.replace('<link rel="canonical"', _alternates(B, T['slug'], [lg for lg, _ in alt]) + '<link rel="canonical"', 1)
    return rel, html, dict(name=name, url='/' + rel, n=len(uniq), exams=len(exams), by_exam={rs[0]['conf']['id']: len(rs) for rs in exams}, title=title, span=span)


def hub(B, made, updated, lmade=()):
    esc, SITE_URL = B.esc, B.SITE_URL
    rel = f'{DIR}/index.html'
    can = f'{SITE_URL}/{DIR}/'
    li = ''.join(f'<li><a href="{m["url"]}">{esc(m["name"])}</a> · {m["n"]:,} questions from {m["exams"]} exams ({m["span"]})</li>' for m in made)
    body = (f'<p class="gd-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(updated)}</p>'
            f'<p>Each page counts how often a topic was asked in the official papers on this site, exam by exam and year by year, lists the questions asked again, '
            f'and shows the latest questions with the official answers.</p><ul>{li}</ul>')
    for lg in LW:   # the regional-language topic pages (15 Dec 2026)
        xs = [m for m in lmade if m['lang'] == lg]
        if xs:
            body += (f'<h2 id="{lg}" lang="{lg}">{LW[lg]["hub_h"]}</h2><p>{esc(LW[lg]["hub_p"])}</p><ul lang="{lg}">'
                     + ''.join(f'<li><a href="{m["url"]}" hreflang="{lg}">{esc(m["h1"])}</a> · {m["n"]:,}</li>' for m in xs) + '</ul>')
    lede = esc(f'{len(made)} topics that the exam boards ask again and again, counted from {sum(m["n"] for m in made):,} questions of the official papers on Learn with Anil.')
    html = B.static_page(0, 'Most Repeated Topics in Previous Year Question Papers (Topic-wise PYQs) | Learn with Anil',
                         'Topic-wise previous year questions across APPSC, TGPSC, TS Police, KEA, KPSC, UPSC, SSC and other exams: how often each topic was asked, repeated questions and official answers.',
                         can, 'Topic-wise previous year questions: the most repeated topics', lede, body,
                         [('Home', SITE_URL + '/'), ('Topic-wise PYQs', can)], None, ename='Topic-wise PYQs', at_root=True, head_all=True,
                         foot_text='Questions and answers from the official papers and keys of each board; topic tags and counts by Jupudi Anil Kumar, Learn with Anil.',
                         eyebrow=f'Updated {esc(updated)}')
    return rel, html


def build(B, loaded, dist, src):
    """Write the topic pages and the /topics/ hub; fill LINKS for the PYQs pages; return {rel: None} for the sitemap."""
    cfg = load(src)
    if not cfg: return {}
    totals = {c['id']: len(qs) for c, _, qs in loaded}
    out, made = {}, []
    LINKS.clear(); LANG_LINKS.clear()
    bys = {T['slug']: T for T in cfg['list']}
    # regional-language versions (15 Dec 2026): the questions of the English topic that carry the board's official text in that language
    lrows = {}
    for L in cfg.get('lang', []):
        T = bys.get(L['of'])
        if not T: raise SystemExit(f'topic-pages.json: lang entry for unknown topic {L["of"]}')
        rows = [r for r in collect(B, loaded, T) if _in_lang(r['q'], L['lang'])]
        if len(rows) < MIN_Q: continue
        for r in rows: r['conf_total'] = totals[r['conf']['id']]
        lrows[(L['of'], L['lang'])] = (L, rows)
    alts = defaultdict(list)
    for (slug, lg), (L, _) in lrows.items(): alts[slug].append((lg, L))
    ens = {}
    for T in cfg['list']:
        rows = collect(B, loaded, T)
        if len(rows) < MIN_Q: continue
        for r in rows: r['conf_total'] = totals[r['conf']['id']]
        rel, html, m = page(B, T, rows, T.get('updated') or cfg['updated'], alt=alts.get(T['slug']))   # an entry's own date (15 Dec 2026), so older pages keep theirs
        fp = os.path.join(dist, 'site', rel)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, 'w', encoding='utf-8').write(html)
        out[rel] = None
        made.append(m)
        ens[T['slug']] = m
        for eid, n in m['by_exam'].items():
            if n >= 5: LINKS.setdefault(eid, []).append((m['name'], m['url'], n))
    lmade = []
    build.lmade = [dict(lang=lg, url='/' + lang_rel(slug, lg), h1=L['h1']) for (slug, lg), (L, _) in lrows.items()]   # every regional topic page links the others
    for (slug, lg), (L, rows) in lrows.items():
        rel, html, m = lang_page(B, bys[slug], L, rows, ens[slug], L.get('updated') or cfg['updated'])
        fp = os.path.join(dist, 'site', rel)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, 'w', encoding='utf-8').write(html)
        out[rel] = None
        lmade.append(m)
        for eid, n in m['by_exam'].items():
            if n >= 5: LANG_LINKS.setdefault(eid, {}).setdefault(lg, []).append((L['h1'], m['url'], n))
    build.lmade = lmade
    if made:
        rel, html = hub(B, made, max([cfg['updated']] + [T['updated'] for T in cfg['list'] + cfg.get('lang', []) if T.get('updated')], key=lambda d: datetime.datetime.strptime(d, '%d %B %Y')), lmade)
        open(os.path.join(dist, 'site', rel), 'w', encoding='utf-8').write(html)
        out[f'{DIR}/'] = None
        print(f'  topic pages (most repeated questions): {len(made)} pages + hub' + (f'; regional-language topic pages: {len(lmade)}' if lmade else ''))
    build.made = made
    return out


def llms_lines(B):
    return [f'- [{m["title"]}]({B.SITE_URL}{m["url"]}): {m["name"]} questions from {m["exams"]} exams ({m["span"]}), counted by exam and year, '
            f'with the repeated questions and the latest questions with official answers.' for m in getattr(build, 'made', [])]


def pyq_links_html(B, conf):
    xs = sorted(LINKS.get(conf['id'], []), key=lambda x: -x[2])
    if not xs: return ''
    return ('<p class="note"><b>Most repeated topics across exams:</b> '
            + ' · '.join(f'<a href="{u}">{B.esc(n)} ({k} questions here)</a>' for n, u, k in xs) + '</p>')


# ---------- Regional-language topic pages: /te/topics/<slug>-pyqs.html (ChatGPT roadmap W6 for the W4 pages, 15 Dec 2026) ----------
# The weekly check of 13 Dec found ChatGPT citing our pages for Telugu questions (3 of 3) and for "most repeated" questions (2 of 3). A Telugu topic
# page joins the two: the questions of an English topic page (same tags and match) that carry the board's own Telugu text (APPSC, TGPSC, TGPRB,
# SLPRB AP and the other AP / TG boards print every question in English and Telugu), counted by exam and year, the ones asked again, and the latest
# ones in the official Telugu text with the official answer. Entries: the 'lang' list of src/topic-pages.json (of = the English slug, lang, name,
# title, desc with {n} {exams} {years}, h1, optional updated). Every count is the site's own data; nothing is translated except the page's sentences.
SCRIPT = {'te': re.compile(r'[ఀ-౿]')}
LANG_LINKS = {}      # exam id -> {lang: [(h1, url, questions of that exam)]}, read by the regional PYQs pages (tools/lang_pages.py)
LAT_PER_PAPER = 6    # the latest questions span papers: at most this many from one paper
LW = {
  'te': dict(
    in_='తెలుగులో:', native='తెలుగు', lang_name='Telugu',
    hub_h='తెలుగులో టాపిక్ వారీ పాత ప్రశ్నలు',
    hub_p='AP, తెలంగాణ బోర్డులు ఇచ్చిన అధికారిక తెలుగు పాఠంతో ఉన్న ప్రశ్నలు మాత్రమే, అధికారిక సమాధానాలతో.',
    lede=('{name}: Learn with Anil లోని {E} పరీక్షల అధికారిక ప్రశ్నపత్రాల్లో {N} వేర్వేరు ప్రశ్నలు బోర్డు ఇచ్చిన అధికారిక తెలుగు పాఠంతో ఉన్నాయి ({span}); '
          'ఎక్కువ ప్రశ్నలు: {top}. కింద: ఏ పరీక్షలో ఎన్ని ప్రశ్నలు, సంవత్సరం వారీగా లెక్క, {rep}తాజా {L} ప్రశ్నలు అధికారిక సమాధానాలతో.'),
    rep_many='మళ్ళీ అడిగిన {R} ప్రశ్నలు, ', rep_one='మళ్ళీ అడిగిన ఒక ప్రశ్న, ',
    by=('రచన: <a href="/about.html">జూపూడి అనిల్ కుమార్</a>, Learn with Anil · అప్‌డేట్: {upd} · ప్రశ్నలు, సమాధానాలు ఆయా బోర్డుల అధికారిక ప్రశ్నపత్రాలు, '
        'కీల నుండి; టాపిక్ ట్యాగులు, లెక్కలు జూపూడి అనిల్ కుమార్. '),
    en_link='Read this page in English',
    note_some=('ఏ ప్రశ్నలు లెక్కలోకి వచ్చాయి: ఈ సైట్‌లో {en} టాపిక్ ప్రశ్నలు {NE} ఉన్నాయి ({EE} పరీక్షలు; ఇంగ్లీష్ పేజీ). వాటిలో బోర్డు అధికారిక తెలుగు పాఠం '
               'ఇచ్చిన {N} ప్రశ్నలను ({boards} పేపర్లు) మాత్రమే ఈ పేజీలో లెక్కించాం.'),
    note_all=('ఏ ప్రశ్నలు లెక్కలోకి వచ్చాయి: ఈ సైట్‌లోని {en} టాపిక్ ప్రశ్నలన్నీ ({N}) బోర్డు ఇచ్చిన అధికారిక తెలుగు పాఠంతో ఉన్నాయి, '
              'కాబట్టి ఇంగ్లీష్ పేజీలోని లెక్కలే ఇక్కడ కూడా.'),
    ex_h='{name}: ఏ పరీక్షలో ఎన్ని ప్రశ్నలు', ex_p='పరీక్షపై నొక్కితే ఆ పరీక్షలో ఈ సబ్జెక్టు పాత ప్రశ్నలన్నీ ఒకే చోట, తెలుగు, ఇంగ్లీష్ రెండింటిలో, అధికారిక సమాధానాలతో.',
    th_ex=('పరీక్ష', 'ప్రశ్నలు', 'పేపర్లు', 'సంవత్సరాలు'), all_ex='అన్ని పరీక్షలు',
    yr_h='{name}: సంవత్సరం వారీగా ప్రశ్నలు', th_yr=('సంవత్సరం', 'ప్రశ్నలు', 'పేపర్లు'),
    rep_h='{name}: మళ్ళీ అడిగిన ప్రశ్నలు',
    rep_p='ఒకే విషయాన్ని, అదే సమాధానంతో, దాదాపు అవే మాటలతో మరో సంవత్సరం పేపర్‌లో మళ్ళీ అడిగారు. ఇవి ఖాయమైన మార్కులు: ముందు వీటిని నేర్చుకోండి.',
    ans='సమాధానం: {a}', rep_where='{k} వేర్వేరు సంవత్సరాల్లో అడిగారు: ', q_ref='{paper}, ప్రశ్న {n}',
    lat_h='తాజా {L} {name} ప్రశ్నలు, అధికారిక సమాధానాలతో',
    lat_p=('బోర్డు ఇచ్చిన అధికారిక తెలుగు పాఠంలో; సరైన ఆప్షన్ బోల్డ్‌లో ✓ తో, అధికారిక కీ ప్రకారం. ఒక్కో పేపర్ నుండి గరిష్ఠంగా {pp}. '
           'వివరణలు ప్రాక్టీస్ యాప్‌లో ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో (ప్రతి పేపర్‌లో మొదటి కొన్ని ఉచితం).'),
    more_h='ఇంకా చూడండి', en_more='{name}: questions asked in all exams (English)', hub_link='All topic-wise previous year question pages (English)',
    faq_h='విద్యార్థులు అడిగే ప్రశ్నలు',
    faq_n_q='{name} ప్రశ్నలు పరీక్షల్లో ఎన్ని వచ్చాయి?',
    faq_n_a=('అధికారిక తెలుగు పాఠంతో {N} వేర్వేరు ప్రశ్నలు, Learn with Anil లోని {E} పరీక్షల పేపర్లలో {yrs}. '
             'అన్ని పరీక్షలు, అన్ని భాషలు కలిపి {NE} ప్రశ్నలు ({EE} పరీక్షలు; ఇంగ్లీష్ పేజీ చూడండి).'),
    yrs2='({a} నుండి {b} వరకు)', yrs1='({a})',
    faq_top_q='{name} ప్రశ్నలు ఏ పరీక్షలో ఎక్కువగా వస్తాయి?', faq_top_one='{exam}: దాని మొత్తం {T} ప్రశ్నల్లో {k} ({pct})',
    faq_rep_q='{name} ప్రశ్నలు మళ్ళీ మళ్ళీ అడుగుతారా?',
    faq_rep_many='అవును. {R} ప్రశ్నలను తర్వాతి సంవత్సరాల్లో అదే సమాధానంతో మళ్ళీ అడిగారు, ఉదాహరణకు "{q}" ({refs}).',
    faq_rep_one='అవును. ఒక ప్రశ్నను తర్వాతి సంవత్సరంలో అదే సమాధానంతో మళ్ళీ అడిగారు: "{q}" ({refs}).',
    faq_prac_q='{name} పాత ప్రశ్నలను తెలుగులో ఎక్కడ ప్రాక్టీస్ చేయాలి?',
    faq_prac_a=('పై పట్టికలోని ప్రతి పరీక్ష సబ్జెక్టు పేజీలో (ప్రతి ప్రశ్న తెలుగు, ఇంగ్లీష్ రెండింటిలో, అధికారిక సమాధానంతో), '
                'ప్రాక్టీస్ యాప్‌లో టాపిక్ వారీ క్విజ్‌లుగా ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో.'),
    crumb='తెలుగు', eyebrow='తెలుగు · టాపిక్ వారీ PYQs · అప్‌డేట్ {upd}',
    foot='ప్రశ్నలు, సమాధానాలు ఆయా బోర్డుల అధికారిక ప్రశ్నపత్రాలు, కీల నుండి; టాపిక్ ట్యాగులు, లెక్కలు జూపూడి అనిల్ కుమార్, Learn with Anil.'),
}


def lang_rel(slug, lang):
    return f'{lang}/{DIR}/{slug}-pyqs.html'


def _alternates(B, slug, langs):
    en = f'{B.SITE_URL}/{DIR}/{slug}-pyqs.html'
    return (f'<link rel="alternate" hreflang="en" href="{en}">' + ''.join(f'<link rel="alternate" hreflang="{lg}" href="{B.SITE_URL}/{lang_rel(slug, lg)}">' for lg in langs)
            + f'<link rel="alternate" hreflang="x-default" href="{en}">\n')


def _idx(q):
    return [i for i in _ans(q) if isinstance(i, int)]


def _in_lang(q, lang):
    """The question carries the board's own text in this language, with its options, and the official answer points at one of them."""
    qt, ot = q.get('qt'), q.get('ot')
    if not (qt and SCRIPT[lang].search(str(qt)) and isinstance(ot, list) and len(ot) >= 2): return False
    ix = _idx(q)
    return bool(ix) and all(0 <= i < len(ot) for i in ix)


def lang_page(B, T, L, rows, en, updated):
    esc, SITE_URL, price = B.esc, B.SITE_URL, B.PAY['pyq_price']
    lg = L['lang']
    w = LW[lg]
    rel = lang_rel(T['slug'], lg)
    can = f'{SITE_URL}/{rel}'
    name = L['name']
    upd = B.lang_pages.date_te(updated, lg)
    by_exam = defaultdict(list)
    for r in rows: by_exam[r['conf']['id']].append(r)
    exams = sorted(by_exam.values(), key=lambda rs: -len(rs))
    papers = {(r['conf']['id'], r['p']['id']) for r in rows}
    years = sorted({int(r['p']['year']) for r in rows})
    span = _yspan(years)
    boards = []
    for rs in exams:
        b = rs[0]['conf']['board']
        if b not in boards: boards.append(b)
    uniq = distinct(rows)
    groups = repeats(uniq)
    N, E = len(uniq), len(exams)
    top = ', '.join(f'{rs[0]["conf"]["seo"]} ({len(rs)})' for rs in exams[:3])
    rep = (w['rep_many'].format(R=len(groups)) if len(groups) > 1 else w['rep_one']) if groups else ''
    nlat = min(LATEST, N)
    # 4. latest questions (picked first, so the lede can say how many)
    latest, per = [], Counter()
    for r in sorted(uniq, key=lambda r: (-int(r['p']['year']), r['conf']['seo'], r['p']['id'], int(re.sub(r'\D', '', str(r['q']['n'])) or 0))):
        k = (r['conf']['id'], r['p']['id'])
        if per[k] >= LAT_PER_PAPER or len(_plain(r['q']['qt'])) > 600: continue
        latest.append(r); per[k] += 1
        if len(latest) >= LATEST: break
    lede = w['lede'].format(name=name, E=E, N=f'{N:,}', span=span, top=top, rep=rep, L=len(latest))
    body = [B.exam_guides.CSS, B.lang_pages.CSS,
            '<p class="lp-by">' + w['by'].format(upd=esc(upd)) + f'<a href="/{DIR}/{T["slug"]}-pyqs.html" hreflang="en" lang="en">{w["en_link"]}</a></p>']
    body.append('<p class="note">' + esc((w['note_all'] if N == en['n'] else w['note_some']).format(en=T['name'], NE=f'{en["n"]:,}', EE=en['exams'], N=f'{N:,}', boards=', '.join(boards))) + '</p>')
    # 1. by exam
    th = w['th_ex']
    trs = ''
    for rs in exams:
        c = rs[0]['conf']
        ys = sorted({int(r['p']['year']) for r in rs})
        trs += (f'<tr><th scope="row"><a href="{_surl(rs[0])}" lang="en">{esc(c["seo"])}</a></th><td class="n">{len(rs)}</td>'
                f'<td class="n">{len({r["p"]["id"] for r in rs})}</td><td>{_yspan(ys)}</td></tr>')
    body.append(f'<h2 id="exams">{esc(w["ex_h"].format(name=name))}</h2><p>{esc(w["ex_p"])}</p>'
                f'<div class="gd-w"><table class="facts"><tr><th>{th[0]}</th><th class="n">{th[1]}</th><th class="n">{th[2]}</th><th>{th[3]}</th></tr>{trs}'
                f'<tr><th scope="row">{w["all_ex"]}</th><td class="n"><b>{len(rows):,}</b></td><td class="n"><b>{len(papers)}</b></td><td>{span}</td></tr></table></div>')
    # 2. by year
    yc = Counter(int(r['p']['year']) for r in rows)
    ypc = defaultdict(set)
    for r in rows: ypc[int(r['p']['year'])].add((r['conf']['id'], r['p']['id']))
    ty = w['th_yr']
    yrs = ''.join(f'<tr><td>{y}</td><td class="n">{yc[y]}</td><td class="n">{len(ypc[y])}</td></tr>' for y in sorted(yc, reverse=True))
    body.append(f'<h2 id="years">{esc(w["yr_h"].format(name=name))}</h2><div class="gd-w"><table class="facts"><tr><th>{ty[0]}</th><th class="n">{ty[1]}</th>'
                f'<th class="n">{ty[2]}</th></tr>{yrs}</table></div>')
    ref = lambda x: w['q_ref'].format(paper=B.paper_kw(x['conf'], x['p']), n=x['q']['n'])
    # 3. asked again, in the official Telugu text
    if groups:
        li = ''
        for g in groups:
            g = sorted(g, key=lambda r: int(r['p']['year']))
            q0 = g[-1]['q']
            where = '; '.join(f'<a href="{_qurl(x)}">{esc(ref(x))}</a>' for r in g for x in r['also'])
            li += (f'<li><p><b>{esc(_plain(q0["qt"]))}</b></p><p>{esc(w["ans"].format(a=_plain(q0["ot"][_idx(q0)[0]])))}</p>'
                   f'<p class="sm">{w["rep_where"].format(k=len({r["p"]["year"] for r in g}))}{where}</p></li>')
        body.append(f'<h2 id="repeated">{esc(w["rep_h"].format(name=name))}</h2><p>{esc(w["rep_p"])}</p><ol class="rep">{li}</ol>')
    li = ''
    for r in latest:
        q = r['q']
        right = set(_idx(q))
        ol = ''.join(f'<li>{"<b>" if i in right else ""}{esc(_plain(o))}{" ✓</b>" if i in right else ""}</li>' for i, o in enumerate(q['ot']))
        li += (f'<li><p><b>{esc(_plain(q["qt"]))}</b></p><ol type="a">{ol}</ol><p class="sm">'
               + '; '.join(f'<a href="{_qurl(x)}">{esc(ref(x))}</a>' for x in r['also']) + '</p></li>')
    body.append(f'<h2 id="latest">{esc(w["lat_h"].format(L=len(latest), name=name))}</h2><p>{esc(w["lat_p"].format(pp=LAT_PER_PAPER, price=price))}</p><ol class="lq">{li}</ol>')
    body.append('<style>.rep li,.lq>li{margin:0 0 14px}.rep p,.lq p{margin:4px 0}.sm{font-size:14px;color:var(--muted,#55627C)}</style>')
    # 5. more: the English page, the Telugu PYQs pages of these exams, the other Telugu topic pages
    more = [(f'/{DIR}/{T["slug"]}-pyqs.html', w['en_more'].format(name=T['name']), 'en')]
    for rs in exams:
        e = B.lang_pages.PAGES.get(rs[0]['conf']['id'])
        if e and e['lang'] == lg: more.append(('/' + B.lang_pages.rel_of(rs[0]['conf'], lg), e['h1'], lg))
    more += [(m['url'], m['h1'], lg) for m in getattr(build, 'lmade', []) if m['lang'] == lg and m['url'] != '/' + rel]
    more.append((f'/{DIR}/', w['hub_link'], 'en'))
    body.append(f'<h2 id="more">{w["more_h"]}</h2><ul>' + ''.join(f'<li lang="{l_}"><a href="{u}">{esc(t)}</a></li>' for u, t, l_ in more) + '</ul>')
    # FAQ from the counts
    yrs_ = w['yrs2'].format(a=years[0], b=years[-1]) if len(years) > 1 else w['yrs1'].format(a=years[0])
    faqs = [(w['faq_n_q'].format(name=name), w['faq_n_a'].format(N=f'{N:,}', E=E, yrs=yrs_, NE=f'{en["n"]:,}', EE=en['exams'])),
            (w['faq_top_q'].format(name=name), '; '.join(w['faq_top_one'].format(exam=rs[0]['conf']['seo'], T=f'{rs[0]["conf_total"]:,}', k=len(rs),
                                                                              pct=f'{100.0 * len(rs) / rs[0]["conf_total"]:.1f}%') for rs in exams[:3]) + '.')]
    if groups:
        g = sorted(groups[0], key=lambda r: int(r['p']['year']))
        faqs.append((w['faq_rep_q'].format(name=name), (w['faq_rep_many'] if len(groups) > 1 else w['faq_rep_one']).format(
            R=len(groups), q=_plain(g[-1]['q']['qt'])[:160], refs='; '.join(ref(r) for r in g))))
    faqs.append((w['faq_prac_q'].format(name=name), w['faq_prac_a'].format(price=price)))
    body.append(f'<h2 id="faq">{w["faq_h"]}</h2>'
                + ''.join(f'<details class="qa"{" open" if i < 2 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(faqs))
                + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lg, 'mainEntity': [
                    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}, ensure_ascii=False) + '</script>')
    fmt = lambda s: s.replace('{n}', f'{N:,}').replace('{exams}', str(E)).replace('{years}', span)
    title, desc = fmt(L['title']), fmt(L['desc'])
    crumbs = [('Home', SITE_URL + '/'), ('Topic-wise PYQs', SITE_URL + f'/{DIR}/'), (T['name'], f'{SITE_URL}/{DIR}/{T["slug"]}-pyqs.html'), (w['crumb'], can)]
    html = B.static_page(0, title, desc, can, L['h1'], esc(lede), ''.join(body), crumbs, None, ename='Topic-wise PYQs', at_root=True, head_all=True,
                         foot_text=w['foot'], eyebrow=w['eyebrow'].format(upd=esc(upd)))
    html = html.replace('<html lang="en">', f'<html lang="{lg}">', 1).replace('<link rel="canonical"', _alternates(B, T['slug'], [lg]) + '<link rel="canonical"', 1)
    return rel, html, dict(lang=lg, url='/' + rel, h1=L['h1'], title=title, n=N, exams=E, span=span, name=name, by_exam={rs[0]['conf']['id']: len(rs) for rs in exams})


def llms_lang_lines(B, lang):
    """llms.txt lines of one language's topic pages (build.py puts them in that language's section)."""
    ln = LW[lang]['lang_name'] if lang in LW else lang
    return [f'- [{m["title"]}]({B.SITE_URL}{m["url"]}): {m["n"]:,} {m["name"]} questions in the official {ln} text from {m["exams"]} exams ({m["span"]}), '
            f'counted by exam and year, with the repeated questions and the latest questions with official answers.' for m in getattr(build, 'lmade', []) if m['lang'] == lang]


def lang_links(conf, lang):
    """[(h1, url, n)] of the topic pages in this language that have at least 5 questions of this exam, for its regional PYQs page."""
    return sorted(LANG_LINKS.get(conf['id'], {}).get(lang, []), key=lambda x: -x[2])


build.made, build.lmade = [], []
