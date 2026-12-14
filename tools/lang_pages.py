"""Regional-language PYQs pages, /te/<exam>/pyqs.html (ChatGPT traffic roadmap, workstream W6; 14 Dec 2026).

The weekly check of 13 Dec found ChatGPT answering Telugu questions ("APPSC గ్రూప్ 2 పాత ప్రశ్నపత్రాలు") from our English papers pages. A page written
in the student's language answers those questions directly. Each page listed in src/lang-pages.json is built only from the site's own data:
  - an answer-first Telugu heading and lede (papers, years, questions, whose key, how many questions carry the official Telugu text, what is free);
  - a byline (link to /about.html) with the date;
  - one table of every paper (year, paper in Telugu with its English name, held on, questions, link to the paper page);
  - questions per subject (links to the subject PYQ pages);
  - a few of the latest questions in the official Telugu text with the official answer (no explanations: paid model);
  - an FAQ in Telugu (FAQPage data) answered from the counts;
  - hreflang both ways with the English /<exam>/pyqs.html (pyq_page adds the same links there), llms.txt lines, sitemap.
A new page is a new entry in the JSON file. Kannada and Hindi pages can follow with their own words in WORDS.
"""
import json
import os
import re
from collections import Counter

SAMPLE = 15          # latest questions shown in the page's language
PER_PAPER = 3        # at most this many from one paper, so the sample spans papers and subjects
MONTHS_TE = ['జనవరి', 'ఫిబ్రవరి', 'మార్చి', 'ఏప్రిల్', 'మే', 'జూన్', 'జూలై', 'ఆగస్టు', 'సెప్టెంబర్', 'అక్టోబర్', 'నవంబర్', 'డిసెంబర్']
MONTHS_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
SCRIPT = {'te': r'[ఀ-౿]'}
CSS = ('<style>.lp-by{font-size:15px;color:var(--muted,#55627C);margin:0 0 12px}.lp-w{overflow-x:auto;margin:8px 0 14px}'
       '.lp-w td.n,.lp-w th.n{text-align:right;white-space:nowrap}.lp-en{display:block;font-size:13px;color:var(--muted,#55627C)}'
       '.lp-q{border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:10px 0;background:var(--surface)}.lp-q p{margin:0 0 6px}'
       '.lp-q ol{margin:4px 0 6px;padding-left:22px}.lp-q .ok{font-weight:700}.lp-q small{color:var(--muted,#55627C)}'
       '.qa{border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:8px 0;background:var(--surface)}.qa summary{font-weight:700;cursor:pointer}'
       '.qa p{margin:8px 0 2px}</style>')
PAGES = {}           # exam id -> entry, read by pyq_page (hreflang + link) and the exam home


def load(src):
    p = os.path.join(src, 'lang-pages.json')
    if not os.path.exists(p): return {}
    cfg = json.load(open(p, encoding='utf-8'))
    PAGES.clear()
    for e in cfg['pages']:
        e.setdefault('updated', cfg['updated'])
        PAGES[e['exam']] = e
    return PAGES


def rel_of(conf, lang='te'):
    return f'{lang}/' + conf['pb'].strip('/') + '/pyqs.html'


def en_rel(conf):
    return conf['pb'].strip('/') + '/pyqs.html'


def date_te(d):
    """'14 December 2026' -> '14 డిసెంబర్ 2026'."""
    for en, te in zip(MONTHS_EN, MONTHS_TE): d = d.replace(en, te)
    return d


def _span(papers):
    ys = sorted({p['year'] for p in papers})
    return f'{ys[0]}–{ys[-1]}' if len(ys) > 1 else str(ys[0])


def alternates(B, conf):
    """hreflang links for both pages (English and the regional page), or '' when the exam has none."""
    e = PAGES.get(conf['id'])
    if not e: return ''
    en, te = f'{B.SITE_URL}/{en_rel(conf)}', f'{B.SITE_URL}/{rel_of(conf, e["lang"])}'
    return (f'<link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="{e["lang"]}" href="{te}">'
            f'<link rel="alternate" hreflang="x-default" href="{en}">\n')


def add_alternates(B, conf, html):
    alt = alternates(B, conf)
    return html.replace('<link rel="canonical"', alt + '<link rel="canonical"', 1) if alt else html


def en_link_html(B, conf):
    """The note on the English PYQs page (and the exam home) that links the Telugu page."""
    e = PAGES.get(conf['id'])
    if not e: return ''
    return (f'<p class="note" lang="{e["lang"]}"><b>తెలుగులో:</b> <a href="/{rel_of(conf, e["lang"])}" hreflang="{e["lang"]}">{B.esc(e["h1"])}</a></p>')


def te_paper(B, conf, p):
    s = B.paper_kw_l2(conf, p) or ''
    s = s.replace(' ప్రశ్నపత్రం సమాధానాలతో', '').strip()
    return s or p['title']


def _has(lang, t):
    return bool(t) and re.search(SCRIPT[lang], t) is not None


def _plain(t):
    return re.sub(r'\s+', ' ', str(t).replace('```', ' ')).strip()


def sample(conf, papers, questions, lang):
    """A few of the latest questions that carry the official text in the page's language, at most PER_PAPER per paper."""
    out = []
    for p in sorted(papers, key=lambda p: (-p['year'], p['id'])):
        if p['fmt'] != 'mcq' or p.get('own'): continue
        took, subj = 0, set()
        for q in sorted((q for q in questions if q['p'] == p['id']), key=lambda q: q['n']):
            if took >= PER_PAPER or len(out) >= SAMPLE: break
            if any('img' in k or 'fig' in k for k in q) or q['s'] in subj: continue
            ot, a = q.get('ot'), q.get('a')
            idx = a if isinstance(a, list) else ([a] if isinstance(a, int) else [])
            if not (_has(lang, q.get('qt')) and isinstance(ot, list) and len(ot) >= 2 and idx and all(isinstance(i, int) and 0 <= i < len(ot) for i in idx)): continue
            if len(_plain(q['qt'])) > 420: continue   # long passages stay on the paper pages
            out.append((p, q, idx)); took += 1; subj.add(q['s'])
        if len(out) >= SAMPLE: break
    return out


def free_te(free, part, price):
    if part:
        return (f'ప్రతి ప్రశ్న, దాని అధికారిక సమాధానం పేపర్ పేజీలలో ఉచితంగా చదవవచ్చు; కొన్ని పేపర్లను ఆన్‌లైన్ టెస్ట్‌గా కూడా ఉచితంగా రాయవచ్చు. '
                f'మిగతా పేపర్లను టెస్టులుగా రాయడం, అన్ని వివరణలు, మాక్ టెస్టులు ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో.')
    if free:
        return (f'ప్రతి పేపర్‌ను ఆన్‌లైన్‌లో క్విజ్‌గా, టైమ్డ్ టెస్ట్‌గా ఉచితంగా రాయవచ్చు; ప్రతి ప్రశ్న, దాని అధికారిక సమాధానం పేపర్ పేజీలలో ఉచితం. '
                f'వివరణలు, మాక్ టెస్టులు ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో.')
    return (f'ప్రతి ప్రశ్న, దాని అధికారిక సమాధానం పేపర్ పేజీలలో ఉచితంగా చదవవచ్చు (ప్రతి పేపర్‌లో మొదటి కొన్ని వివరణలు కూడా). '
            f'పేపర్లను క్విజ్‌లుగా, టైమ్డ్ టెస్టులుగా రాయడం, అన్ని వివరణలు, మాక్ టెస్టులు ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో.')


def page(B, conf, papers, questions, E):
    esc, SITE_URL, price = B.esc, B.SITE_URL, B.PAY['pyq_price']
    lang = E['lang']
    rel = rel_of(conf, lang)
    can = f'{SITE_URL}/{rel}'
    base = '/' + (conf['dir'] + '/' if conf['dir'] else '')
    name, board = E['name'], conf['board']
    free = conf['id'] in B.FREE_PYQ
    part = free and conf['id'] in B.FREE_PAPERS
    n, Q, span = len(papers), len(questions), _span(papers)
    k = sum(1 for q in questions if _has(lang, q.get('qt')))
    upd = date_te(E['updated'])
    lede = (f'Learn with Anil లో {name} {n} అధికారిక పాత ప్రశ్నపత్రాలు ఉన్నాయి ({span}, మొత్తం {Q:,} ప్రశ్నలు), {board} అధికారిక కీ ప్రకారం సరైన సమాధానాలతో; '
            f'వీటిలో {k:,} ప్రశ్నలు {board} ఇచ్చిన అధికారిక తెలుగు పాఠంతో ఉన్నాయి. ' + free_te(free, part, price))
    body = [CSS, f'<p class="lp-by">రచన: <a href="/about.html">జూపూడి అనిల్ కుమార్</a>, Learn with Anil · అప్‌డేట్: {esc(upd)} · '
                 f'ప్రశ్నలు, సమాధానాలు {esc(board)} అధికారిక ప్రశ్నపత్రాలు, కీల నుండి. '
                 f'<a href="/{en_rel(conf)}" hreflang="en" lang="en">Read this page in English</a></p>']
    # 1. every paper
    rows = ''
    for p in sorted(papers, key=lambda p: (-p['year'], p['id'])):
        rows += (f'<tr><td>{p["year"]}</td><td><a href="{base}papers/{p["slug"]}.html">{esc(te_paper(B, conf, p))}</a>'
                 f'<span class="lp-en" lang="en">{esc(p["title"])}</span></td><td lang="en">{esc(p.get("held", ""))}</td><td class="n">{p["count"]}</td></tr>')
    body.append(f'<h2 id="all-papers">{esc(name)} అన్ని {n} పాత ప్రశ్నపత్రాలు సమాధానాలతో</h2>'
                f'<p>పేపర్‌పై నొక్కితే ప్రతి ప్రశ్న అధికారిక సమాధానంతో కనిపిస్తుంది. తెలుగు, ఇంగ్లీష్ రెండూ ఉన్న పేపర్లలో పేజీ పైన "తెలుగు" ఎంచుకుంటే ప్రశ్నలు తెలుగులో వస్తాయి.</p>'
                f'<div class="lp-w"><table class="facts"><tr><th>సంవత్సరం</th><th>పేపర్</th><th>పరీక్ష తేదీ</th><th class="n">ప్రశ్నలు</th></tr>{rows}</table></div>')
    # 2. questions per subject
    tot = Counter(q['s'] for q in questions)
    ste = conf.get('subj_te') or {}
    srows, top = '', None
    for s in sorted((s for s in conf['subjects'] if tot.get(s[0])), key=lambda s: -tot[s[0]]):
        nm = ste.get(s[0]) if isinstance(ste, dict) else None
        top = top or (nm or s[1], tot[s[0]])
        srows += (f'<tr><th scope="row"><a href="{base}subjects/{conf["slugp"]}-{s[2]}-pyqs.html">{esc(nm or s[1])}</a>' + (f'<span class="lp-en" lang="en">{esc(s[1])}</span>' if nm else '')
                  + f'</th><td class="n">{tot[s[0]]}</td><td class="n">{100.0 * tot[s[0]] / Q:.1f}%</td></tr>')
    if srows:
        body.append(f'<h2 id="subjects">సబ్జెక్టుల వారీగా ప్రశ్నలు</h2><p>ఈ {n} పేపర్లలో ఏ సబ్జెక్టు నుండి ఎన్ని ప్రశ్నలు వచ్చాయో (Learn with Anil సబ్జెక్టు ట్యాగుల ప్రకారం). '
                    f'సబ్జెక్టుపై నొక్కితే ఆ సబ్జెక్టు పాత ప్రశ్నలన్నీ ఒకే చోట.</p>'
                    f'<div class="lp-w"><table class="facts"><tr><th>సబ్జెక్టు</th><th class="n">ప్రశ్నలు</th><th class="n">శాతం</th></tr>{srows}'
                    f'<tr><th scope="row">మొత్తం</th><td class="n"><b>{Q:,}</b></td><td class="n">100%</td></tr></table></div>')
    # 3. latest questions in Telugu with the official answer
    S = sample(conf, papers, questions, lang)
    if S:
        items = ''
        for p, q, idx in S:
            opts = ''.join(f'<li{" class=ok" if i in idx else ""}>{esc(_plain(o))}{" ✓" if i in idx else ""}</li>' for i, o in enumerate(q['ot']))
            items += (f'<div class="lp-q"><p>{esc(_plain(q["qt"]))}</p><ol>{opts}</ol>'
                      f'<small><a href="{conf["pb"]}q/{q["id"]}.html">{esc(te_paper(B, conf, p))}, ప్రశ్న {q["n"]}</a></small></div>')
        body.append(f'<h2 id="latest">తాజా పేపర్ల నుండి కొన్ని ప్రశ్నలు, అధికారిక సమాధానాలతో</h2>'
                    f'<p>{len(S)} ప్రశ్నలు {board} అధికారిక తెలుగు పాఠంలో; సరైన సమాధానం (✓) {board} కీ ప్రకారం. వివరణలు యాప్‌లో, ₹{price} ఆల్-ఇన్-వన్ పాస్‌తో.</p>' + items)
    # 4. more
    more = [(f'/{en_rel(conf)}', f'{conf["seo"]} PYQs with answers (English)')]
    if conf['id'] in B.GUIDES: more.append((f'/{B.exam_guides.rel_of(conf)}', f'{B.GUIDES[conf["id"]]["name"]} syllabus & exam pattern, topic weightage (English)'))
    more.append((f'{conf["pb"]}mock-test.html', f'{conf["seo"]} మాక్ టెస్టులు'))
    others = [(c, x) for c, x in getattr(build, 'made', []) if c['id'] != conf['id']]
    body.append('<h2 id="more">ఇంకా చూడండి</h2><ul>' + ''.join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for u, t in more)
                + ''.join(f'<li><a href="/{rel_of(c, x["lang"])}">{esc(x["h1"])}</a></li>' for c, x in others) + '</ul>')
    # FAQ
    ys = sorted({p['year'] for p in papers})
    faqs = [(f'{name} పాత ప్రశ్నపత్రాలు ఎన్ని ఉన్నాయి?',
             f'Learn with Anil లో {n} అధికారిక పేపర్లు ఉన్నాయి' + (f' ({ys[0]} నుండి {ys[-1]} వరకు)' if len(ys) > 1 else f' ({ys[0]})') + f', మొత్తం {Q:,} ప్రశ్నలు.'),
            (f'{name} పాత పేపర్ల సమాధానాలు అధికారికమైనవేనా?', f'అవును. సరైన సమాధానాలు {board} విడుదల చేసిన అధికారిక ఆన్సర్ కీ ప్రకారం ఇచ్చాం.'),
            (f'{name} ప్రశ్నలు తెలుగులో ఉన్నాయా?', f'అవును. మొత్తం {Q:,} ప్రశ్నల్లో {k:,} ప్రశ్నలు {board} ఇచ్చిన అధికారిక తెలుగు పాఠంతో ఉన్నాయి; తెలుగు, ఇంగ్లీష్ రెండూ ఉన్న పేపర్లలో పేజీ పైన "తెలుగు" ఎంచుకుంటే అవి తెలుగులో కనిపిస్తాయి.'),
            (f'{name} పాత ప్రశ్నపత్రాలు ఉచితమా?', free_te(free, part, price))]
    if top: faqs.append((f'{name} పేపర్లలో ఏ సబ్జెక్టు నుండి ఎక్కువ ప్రశ్నలు వచ్చాయి?',
                         f'{top[0]}: మొత్తం {Q:,} ప్రశ్నల్లో {top[1]} ({100.0 * top[1] / Q:.1f}%), Learn with Anil లోని {n} పేపర్లలో.'))
    faqs += [tuple(x) for x in E.get('faqs', [])]
    body.append('<h2 id="faq">విద్యార్థులు అడిగే ప్రశ్నలు</h2>'
                + ''.join(f'<details class="qa"{" open" if i < 3 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(faqs))
                + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'mainEntity': [
                    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}, ensure_ascii=False) + '</script>')
    title = E['title'].replace('{n}', str(n)).replace('{years}', span)
    desc = E['desc'].replace('{n}', str(n)).replace('{years}', span).replace('{q}', f'{Q:,}')
    crumbs = [('Home', SITE_URL + '/'), (conf['name'], SITE_URL + conf['pb']), ('తెలుగు PYQs', can)]
    html = B.static_page(1 if conf['dir'] else 2, title, desc, can, E['h1'], esc(lede), ''.join(body), crumbs, conf, eyebrow=f'తెలుగు · అప్‌డేట్ {esc(upd)}')
    html = html.replace('<html lang="en">', f'<html lang="{lang}">', 1)
    return rel, add_alternates(B, conf, html), title


def build(B, loaded, dist):
    """Write every regional-language page whose exam is loaded; returns {rel: None} for the sitemap."""
    out, made = {}, []
    todo = [(c, ps, qs) for c, ps, qs in loaded if c['id'] in PAGES]
    build.made = [(c, PAGES[c['id']]) for c, _, _ in todo]   # every page links the others
    build.titles = {}
    for conf, papers, questions in todo:
        rel, html, title = page(B, conf, papers, questions, PAGES[conf['id']])
        fp = os.path.join(dist, 'site', rel)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, 'w', encoding='utf-8').write(html)
        out[rel] = None
        build.titles[conf['id']] = title
        made.append(rel)
    if out: print(f'  regional-language PYQs pages: {len(out)} pages')
    return out


build.made, build.titles = [], {}


def llms_lines(B):
    return [f'- [{build.titles.get(c["id"], e["h1"])}]({B.SITE_URL}/{rel_of(c, e["lang"])}): {c["seo"]} previous papers in Telugu: every paper, questions per subject, '
            f'the latest questions in the official Telugu text with the official answers, and an FAQ.' for c, e in build.made]
