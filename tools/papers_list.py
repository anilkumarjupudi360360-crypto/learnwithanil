"""Answer-first papers lists, /<exam>/papers/ (ChatGPT traffic roadmap, "Next phase" item 1; 21 Dec 2026).

Every new ChatGPT citation of "<exam> previous year question papers with answers" since 14 Dec 2026 went to /<exam>/papers/, but that page is a view
of the practice app: its HTML carried the exam home's text and its own list only appeared once the app had run. For each exam in
src/pyq-pages.json (the W1 exams) the papers page now has, in its own HTML and on screen:
  - an answer-first top (id="papers-static"): how many papers, which years, how many questions, whose key, which languages, what is free;
    a byline (link to /about.html) with "Updated <date>"; links to the PYQs page, the syllabus guide and the regional pages;
  - one table of every paper (link to the page with every question and answer, date held, questions, its biggest subjects, whose key);
  - below the app's own paper cards, an FAQ counted from the papers (id="papers-faq", FAQPage data in the head).
The app still draws its paper cards (Attempt, Resume, PDF, marks) into #view in between. The two blocks show only while the papers view is open.

Added 21 Dec 2026 (roadmap W1 step 2: compared with the pages ChatGPT links instead, e.g. medhaprep, careerpower, aglasem, which group their papers by
notification and shift and answer "are they in Hindi?"): the notification, advertisement or shift under each paper's name (_official, from the paper's own
data), the ten topics asked most across the papers (_topics; no rival page has these counts), and two more counted FAQs (topics, second language).
"""
import json
import os
import re

import pyq_w1

CSS = ('<style>#papers-static:not([hidden]),#papers-faq:not([hidden]){display:block}#papers-static .note{display:block;margin:10px 0;font-size:15px}#papers-static .w1-by{font-size:15px;color:var(--muted);margin:14px 0 10px}#papers-static .plinks{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 6px}'
       '#papers-static:not([hidden])~#view .page-head{display:none}#papers-static .s,#papers-static .k{font-size:14.5px;color:var(--muted)}'
       '#papers-static h2,#papers-faq h2{font-size:22px;font-weight:800;margin:22px 0 8px}#papers-static table{border-collapse:collapse;width:100%;background:var(--surface);font-size:16px;margin:8px 0 12px}'
       '#papers-static th,#papers-static td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top;overflow-wrap:anywhere}'
       '#papers-static th{background:var(--accent-soft);font-weight:700;overflow-wrap:normal}#papers-static .n{text-align:right;white-space:nowrap}#papers-static .h{white-space:nowrap}'
       '#papers-static details.more>summary{cursor:pointer;font-weight:700;color:var(--accent-text);padding:8px 0}'
       '#papers-faq .qa{border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:8px 0;background:var(--surface)}#papers-faq summary{font-weight:700;cursor:pointer}#papers-faq .qa p{margin:8px 0 2px}'
       '@media (max-width:640px){#papers-static table,#papers-static tbody,#papers-static tr{display:block;width:100%}#papers-static tr.hd{display:none}'
       '#papers-static tr{border:1px solid var(--line);border-radius:10px;margin:0 0 10px;padding:8px 12px;background:var(--surface)}#papers-static table{background:none}'
       '#papers-static td{border:0;padding:0;display:block}#papers-static td.h,#papers-static td.n{display:inline;white-space:normal;font-size:14.5px}#papers-static td.n::before{content:" · "}#papers-static td.n::after{content:" questions"}'
       '#papers-static .s,#papers-static .k{margin-top:4px}}#papers-static ol.tt{margin:6px 0 10px;padding-left:24px}#papers-static ol.tt li{margin:4px 0}</style>')

# the blocks belong to the papers view only: the app marks the open view in its menu (aria-current), so follow that and need no change to the app
JS = ('<script>(function(){var a=document.getElementById("papers-static"),l=document.querySelector(\'#nav a[data-v="papers"]\');if(!a||!l||!window.MutationObserver)return;'
      'function s(){var on=l.getAttribute("aria-current")==="page",b=document.getElementById("papers-faq");a.hidden=!on;if(b)b.hidden=!on}'
      'document.addEventListener("DOMContentLoaded",function(){var o=new MutationObserver(s),v=document.getElementById("view");o.observe(document.getElementById("nav"),{attributes:true,subtree:true,attributeFilter:["aria-current"]});'
      'if(v)o.observe(v,{attributes:true,childList:true,attributeFilter:["hidden"]});if(document.querySelector(\'#nav a[aria-current="page"]\'))s()})})()</script>')

MONTHS = ('January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December')
FIRST = 8   # a list of more than FIRST + 4 papers keeps its first rows open and the rest under "Show the other n papers"


def load(src):
    """The date shown on every list and the entries: the W1 exams ('pages') and the exams with a papers list only ('papers_only')."""
    p = os.path.join(src, 'pyq-pages.json')
    d = json.load(open(p, encoding='utf-8'))
    return d.get('papers_updated', ''), dict(d.get('papers_only', {}), **d['pages'])


def _pay(B, conf):
    free = conf['id'] in B.FREE_PYQ
    return free, free and conf['id'] in B.FREE_PAPERS, B.FREE_PAPERS_TXT.get(conf['id'])


def _order(papers):
    return sorted(papers, key=lambda p: (-p['year'], p['id']))


def _top(names, qs, k):
    """The biggest groups of a list of questions: [(name, n)], ties in the exam's own order."""
    cnt = {}
    for q in qs: cnt[q] = cnt.get(q, 0) + 1
    order = {n: i for i, n in enumerate(names)}
    return sorted(cnt.items(), key=lambda x: (-x[1], order.get(x[0], 999), x[0]))[:k]


def _subject_text(conf, qs, k=3):
    """'Geography 14, Polity 12, History 12'; a paper of one subject names its biggest topics instead."""
    nm = {s[0]: s[1] for s in conf['subjects']}
    subs = _top(list(nm.values()), [nm.get(q['s'], q['s']) for q in qs], k)
    if len(subs) < 2: subs = _top([], [q['t'] for q in qs if q.get('t')], k)
    return ', '.join(f'{n} {c}' for n, c in subs)


def _by_year(papers):
    ys = {}
    for p in papers: ys[p['year']] = ys.get(p['year'], 0) + 1
    return ys


def _with_answers(conf):
    k = pyq_w1.key_name(conf)
    return f'with {k}' if k.startswith('Learn with Anil') else f'with the answers from {k}'   # UPSC ESE: "with Learn with Anil's own worked-out answers"


def _latest(B, conf, papers):
    """'The latest is KEA SDA October 2026 General Knowledge, held on 26 October 2026.', only when every paper's date can be read."""
    ds = {}
    for p in papers:
        m = re.search(r'(\d{1,2}) (' + '|'.join(MONTHS) + r') (\d{4})', p.get('held', ''))
        if not m: return ''
        ds.setdefault((int(m.group(3)), MONTHS.index(m.group(2)), int(m.group(1))), []).append((p, m.group(0)))
    last = ds[max(ds)]
    if len(ds) < 2: return ''
    if len(last) > 3: return f' The latest {len(last)} were held on {last[0][1]}.'
    return f' The latest {"is" if len(last) == 1 else "are"} {pyq_w1._ands([B.paper_kw(conf, p) for p, _ in last])}, held on {last[0][1]}.'


def lede(B, conf, papers, questions, W):
    free, part, ftx = _pay(B, conf)
    lg = pyq_w1.langs_all(B, conf, papers, questions)
    what = W.get('what') or f'{conf["seo"]} previous year question paper{"" if len(papers) == 1 else "s"}'
    return (f'{len(papers)} {what} ({pyq_w1._span(papers)}, {len(questions):,} questions) '
            + _with_answers(conf) + (f', in {lg}' if lg else '') + '. ' + (W['first'] + ' ' if W.get('first') else '') + ('Open any paper in the table' if len(papers) > 1 else 'Open the paper') + ' to read every question with its answer, free. '
            + ((ftx[0][0].upper() + ftx[0][1:] + f' is also free to attempt online; {ftx[1]}, all the explanations and the mock tests come') if part else
               'Every paper is also free to attempt online; all the explanations and the mock tests come' if free else
               'Practising them as recall cards and all the explanations come' if all(p['fmt'] != 'mcq' for p in papers) else
               'The timed tests, all the explanations and the mock tests come') + f' with the ₹{B.PAY["pyq_price"]} All-in-One Pass.')


_ID = re.compile(r'Notification|Advt|\bCEN\b|Rect\.|[Rr]ecruitment|Shift|LAWCET|\bDSC|CTET|\bNET\b|Vyapam|Post Code|TGTET|Competitive Exam|Eligibility Test|Preliminary Exam|written test|\bASO\b|\bMPSC\b|Exam of|RO/ARO')


def _official(B, conf, p):
    """'Notification 11/2023' or 'CEN 05/2024 · Shift 1 (9:30 AM)': how the board itself names the paper, from its data; keys, booklet letters and what the link already says are left out."""
    name = (B.paper_kw(conf, p) + ' ' + p.get('held', '')).lower()
    out = []
    for s in str(p.get('notif') or '').split(' · '):
        s = s.strip()
        if not _ID.search(s) or re.search(r'\bkey\b|[Aa]nswers? by|subject code|version|^booklet|^held', s): continue
        if s.lower() in name or len(s) > 110: continue
        out.append(s)
    return ' · '.join(out[:2])


def _topics(conf, papers, questions, k=10):
    """[(topic, subject, questions, papers it was asked in)], the most asked first; [] when the papers are too few or mostly untagged."""
    nm = {s[0]: s[1] for s in conf['subjects']}
    cnt, inp = {}, {}
    for q in questions:
        x = ((q.get('t') or '').strip(), nm.get(q['s'], ''))   # Grammar of General Kannada and Grammar of General English are two topics
        if not x[0]: continue
        cnt[x] = cnt.get(x, 0) + 1; inp.setdefault(x, set()).add(q['p'])
    if len(questions) < 150 or sum(cnt.values()) < 0.8 * len(questions) or len(cnt) < k + 2: return []
    return [(*x, cnt[x], len(inp[x])) for x in sorted(cnt, key=lambda x: (-cnt[x], x))[:k]]


def _tname(t, s):
    """A tag that says little on its own gets its subject: 'National in Current Affairs', 'Grammar in General Kannada'."""
    return f'{t} in {s}' if s and t in ('National', 'International', 'Karnataka', 'Grammar', 'Vocabulary', 'Vocabulary & Usage', 'Grammar & Usage', 'Comprehension', 'Passages', 'Methodology', 'History', 'Geography', 'Literature', 'Learning') else t


def topics_html(B, conf, papers, questions):
    tt = _topics(conf, papers, questions)
    if not tt: return ''
    esc, n = B.esc, len(papers)
    li = ''.join(f'<li><b>{esc(t)}</b>{f" ({esc(s)})" if s and s.lower() != t.lower() else ""}: {c} questions' + (f', in {m} of the {n} papers' if n > 1 else '') + '</li>' for t, s, c, m in tt)
    return (f'<h2 id="top-topics">Topics asked most in {"these " + str(n) + " papers" if n > 1 else "this paper"}</h2><ol class="tt">{li}</ol>'
            f'<p class="s">Counted from the {len(questions):,} questions above; every question is tagged by topic at Learn with Anil. <a href="{conf["pb"]}pyqs.html">Questions subject by subject</a></p>')


def _l2_faq(B, conf, papers, questions):
    """Are the papers in Hindi / Telugu / Kannada ...? Counted from the questions that carry the board's second-language text."""
    l2 = (conf.get('l2') or {}).get('name')
    if not l2: return None
    n = sum(1 for q in questions if q.get('qt'))
    if n < 0.2 * len(questions): return None
    q = f'Are the {conf["seo"]} question papers available in {l2}?'
    lg = pyq_w1.langs_all(B, conf, papers, questions)
    if lg and l2 in lg: return q, f'Yes. Every question and its answer is shown in {lg}.'
    return q, f'Yes. {"All" if n == len(questions) else f"{n:,} of the"} {len(questions):,} questions here carry the {l2} text' + ('.' if n == len(questions) else ' too; the others are shown in one language only.')


def table(B, conf, papers, questions, W):
    esc, base = B.esc, '/' + (conf['dir'] + '/' if conf['dir'] else '')
    same = len({p.get('key') or pyq_w1.key_name(conf) for p in papers}) == 1

    def row(p):
        qs = [q for q in questions if q['p'] == p['id']]
        kw, alt = B.paper_kw(conf, p), B.paper_alt(conf, p)
        if alt and len(kw) + len(alt) > 90: alt = ''   # TG TET: the paper's own name already says it
        note = (f' ({conf["board"]} printed no options; the other three options are by Learn with Anil)' if p.get('own')
                else ' (the official key gives the answer only)' if p['fmt'] != 'mcq' else '')
        of = _official(B, conf, p); of = f'<br><span class="s">{esc(of)}</span>' if of else ''
        key = '' if same and not note else f'<td class="k">{esc((p.get("key") or pyq_w1.key_name(conf)) + note)}</td>'
        return (f'<tr><td><a href="{base}papers/{p["slug"]}.html"><b>{esc(kw)}{f" ({esc(alt)})" if alt else ""}</b></a>{of}</td><td class="h">{esc(p.get("held", ""))}</td>'
                f'<td class="n">{p["count"]}</td><td class="s">{esc(_subject_text(conf, qs))}</td>{key}</tr>')
    ps = _order(papers)
    haskey = not same or any(p.get('own') or p['fmt'] != 'mcq' for p in papers)
    if haskey: same = False
    hd = ('<tr class="hd"><th>Paper (questions with answers)</th><th>Held on</th><th class="n">Questions</th><th>Most questions from</th>' + ('<th>Answers</th>' if haskey else '') + '</tr>')
    first = FIRST if len(ps) > FIRST + 4 else len(ps)
    out = f'<table>{hd}{"".join(row(p) for p in ps[:first])}</table>'
    if len(ps) > first:
        out += f'<details class="more"><summary>Show the other {len(ps) - first} papers</summary><table>{hd}{"".join(row(p) for p in ps[first:])}</table></details>'
    return out


def top_html(B, conf, papers, questions, W, updated, hero):
    esc, pb, seo = B.esc, conf['pb'], conf['seo']
    style, credit = hero
    n = len(papers)
    links = [f'<a class="btn btn-primary btn-sm" href="{pb}pyqs.html">All {esc(seo)} PYQs on one page</a>', f'<a class="btn btn-secondary btn-sm" href="{pb}papers/#view">Attempt a paper online ↓</a>']
    if conf['id'] in B.GUIDES: links.append(f'<a class="btn btn-secondary btn-sm" href="/{B.exam_guides.rel_of(conf)}">Syllabus &amp; exam pattern</a>')
    if B.MOCK_PACKS.get(conf['id']): links.append(f'<a class="btn btn-secondary btn-sm" href="{pb}mock-test.html">Mock tests</a>')
    return (CSS + f'<div class="wrap view" id="papers-static"><div class="page-head{" ph" if style else ""}"{style}><div>'
            f'<nav class="pcrumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><a href="{pb}">{esc(conf["name"])}</a></nav>'
            f'<p class="eyebrow">Previous papers · Updated {esc(updated)}</p><h1>{esc(seo)} previous year question papers with answers</h1>'
            f'<p>{esc(lede(B, conf, papers, questions, W))}</p></div>{credit}</div>'
            f'<p class="w1-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(updated)} · Questions from the official {esc(conf["board"])} papers, answers from {esc(pyq_w1.key_name(conf))}.</p>'
            f'<p class="plinks">{"".join(links)}</p>{B.lang_pages.en_link_html(B, conf)}'
            f'<h2 id="all-papers">{"All " + str(n) + " " + esc(seo) + " question papers" if n > 1 else "The " + esc(seo) + " question paper"}: questions with answers, free to read</h2>'
            + table(B, conf, papers, questions, W) + (f'<p class="s">{esc(conf["papers_note"])}</p>' if conf.get('papers_note') else '')
            + topics_html(B, conf, papers, questions) + '</div>' + JS)


def faqs(B, conf, papers, questions, W):
    seo, price = conf['seo'], B.PAY['pyq_price']
    free, part, ftx = _pay(B, conf)
    ys = _by_year(papers)
    out = []
    if len(papers) > 1:
        out.append((f'Which years\' {seo} question papers are here?',
                    (W['first'] + ' ' if W.get('first') else '') + f'{len(papers)} papers with {len(questions):,} questions: ' + ', '.join(f'{y} ({n} paper{"s" if n > 1 else ""})' for y, n in sorted(ys.items(), reverse=True)) + '.' + _latest(B, conf, papers)))
    nm = {s[0]: s[1] for s in conf['subjects']}
    subs = _top(list(nm.values()), [nm.get(q['s'], q['s']) for q in questions], 5)
    # only where the papers share their subjects (not AP DSC's post papers, CDS's three subjects or UGC NET's Paper 1 and Political Science):
    # the biggest subject must be in more than half of the papers; the table names each paper's own biggest subjects anyway
    if len(subs) > 2 and 2 * len({q['p'] for q in questions if nm.get(q['s'], q['s']) == subs[0][0]}) > len(papers):
        out.append((f'Which subjects have the most questions in the {seo} previous papers?',
                    f'In the {len(papers)} paper{"s" if len(papers) > 1 else ""} on this page: ' + ', '.join(f'{n} {c} ({100 * c / len(questions):.0f}%)' for n, c in subs) + f' of {len(questions):,} questions.'))
    tt = _topics(conf, papers, questions)
    if tt:
        out.append((f'Which topics are asked most in the {seo} previous papers?', ', '.join(f'{t + " in " + s if [x[0] for x in tt].count(t) > 1 else _tname(t, s)} ({c})' for t, s, c, _ in tt[:6])
                    + f'. The numbers are questions, counted from the {len(questions):,} questions of the {len(papers)} paper{"s" if len(papers) > 1 else ""} here.'))
    l2q = _l2_faq(B, conf, papers, questions)
    if l2q: out.append(l2q)
    out.append((f'Are the answers to the {seo} question papers official?',
                W['answers'] if W.get('answers') else f'Yes. The answers follow {pyq_w1.key_name(conf)}.'
                + (f' For the {pyq_w1._ands(sorted({str(p["year"]) for p in papers if p.get("own")}))} papers, {conf["board"]} printed only the answers, so the other three '
                   'options of each question are written by Learn with Anil, and the page says so.' if any(p.get('own') for p in papers) else '')))
    prov = [p for p in papers if re.search('preliminary|provisional|initial', p.get('key') or '', re.I)]
    if prov and not W.get('answers') and len(prov) < len(papers):   # TS Constable 2019 and 2016, AP Police SI Paper 2, KSP 2017
        q_, a_ = out[-1]
        for k in dict.fromkeys(p['key'] for p in prov): a_ += f' For {pyq_w1._ands([B.paper_kw(conf, p) for p in prov if p["key"] == k])} it is {k}.'
        out[-1] = (q_, a_)
    pdf = ' With the pass, each paper also has a PDF to download; there are no free PDFs.' if B.BOOKLETS.get(conf['id']) else ''
    out.append((f'Can I read the {seo} question papers free?', pyq_w1.free_text(conf, papers, free, part, ftx, price, W) + pdf))
    return out


def faq_html(B, conf, items):
    esc, pb = B.esc, conf['pb']
    return ('<div class="wrap view" id="papers-faq"><h2 id="faq">Questions students ask</h2>'
            + ''.join(f'<details class="qa" open><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in items)
            + f'<p><a href="{pb}pyqs.html">More about these papers: {esc(conf["seo"])} PYQs with answers, subject by subject →</a></p></div>')


def faq_ld(items):
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}


def desc(B, conf, papers, questions, W):
    """Counts first, then the papers by name (the old description started with the names)."""
    seo = conf['seo']
    lg = pyq_w1.langs_all(B, conf, papers, questions)
    return (f'{len(papers)} {W.get("what") or seo + " previous year question papers"} ({pyq_w1._span(papers)}), {len(questions):,} questions {_with_answers(conf)}, free to read'
            + (f' in {lg}' if lg else '') + ': ' + ', '.join(B.paper_kw(conf, p).replace(seo + ' ', '') for p in _order(papers)) + '.')


def inject(B, doc, conf, papers, questions, W, updated, items):
    """Put the top block first in <main> and the FAQ after the app's own view; the exam home's (hidden) text, which the app needs when a
    student goes from here to the exam home, moves below them."""
    m = re.search(r'<section class="hero[^"]*"( style="--hero-ph:[^"]*")', doc)
    cr = re.search(r'<p class="hero-cr">.*?</p>', doc, re.S) if m else None
    a, b, v = doc.index('<div id="home-static" class="view" hidden>'), doc.index('<div id="boot" class="boot"'), '<div id="view" class="view" hidden></div>\n'
    e = doc.index(v) + len(v)
    return (doc[:a] + top_html(B, conf, papers, questions, W, updated, (m.group(1) if m else '', cr.group(0) if cr else '')) + '\n' + doc[b:e]
            + faq_html(B, conf, items) + '\n' + doc[a:b] + doc[e:])
