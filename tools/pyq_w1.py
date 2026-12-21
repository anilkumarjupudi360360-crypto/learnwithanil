"""Answer-first PYQs pages, /<exam>/pyqs.html (ChatGPT traffic roadmap, workstream W1; 14 Dec 2026).

Anil, 13 Dec 2026: "need more people to visit from chatgpt". ChatGPT cites other sites for "<exam> previous year question papers with answers"
for some big exams (APPSC Group-I and Group-II, TS Police SI ...). For each exam listed in src/pyq-pages.json the PYQs page gets:
  - a title "<Exam> PYQs with Answers: All <n> Papers (<first year>–<last year>)" (the exam home has the "Previous Year Question Papers with
    Answers" title) and an answer-first heading and lede
    (how many papers, which years, how many questions, whose key, which languages, what is free);
  - a byline (link to /about.html) with "Updated <date>";
  - one table of every paper (year, paper, held on, questions, languages, answer key, link to the page with the questions and answers);
  - an FAQ (FAQPage data) answered from the site's own paper data, plus the exam's own questions from the JSON file.
Everything else on the page (the course list, free sample, subjects, plans) stays as it is, and so does the paid model.
"""
import json
import os

CSS = ('<style>.w1-by{font-size:15px;color:var(--muted,#55627C);margin:0 0 12px}.w1-w{overflow-x:auto;margin:8px 0 14px}'
       '.w1-w td.n,.w1-w th.n{text-align:right;white-space:nowrap}.qa{border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:8px 0;'
       'background:var(--surface)}.qa summary{font-weight:700;cursor:pointer}.qa p{margin:8px 0 2px}</style>')


def load(src):
    p = os.path.join(src, 'pyq-pages.json')
    if not os.path.exists(p): return {}
    return json.load(open(p, encoding='utf-8'))['pages']


def _years(papers):
    ys = sorted({p['year'] for p in papers})
    return (ys[0], ys[-1]) if ys else (None, None)


def _span(papers):
    a, b = _years(papers)
    return f'{a}–{b}' if a != b else str(a)


def title(conf, papers, W=None):
    # 15 Dec 2026 (W1 batch 6): optional 'name' in the JSON entry keeps the title within 65 characters (UGC NET's site name is
    # "UGC NET Paper 1 & Political Science")
    # 14 Dec 2026: the exam home now carries "<Exam> Previous Year Question Papers with Answers" (SEO short titles, step 2), so the PYQs page
    # takes the other phrase students type, "<Exam> PYQs", with the number of papers and the years, instead of a near-copy of the home title
    return f'{(W or {}).get("name") or conf["seo"]} PYQs with Answers: All {len(papers)} Papers ({_span(papers)})'


def key_name(conf):
    return conf.get('keyshort') or conf.get('keyname') or f"{conf['board']}'s official keys"


def _ands(xs):
    return ', '.join(xs[:-1]) + ' and ' + xs[-1] if len(xs) > 1 else (xs[0] if xs else '')


def stages(papers, W=None):
    """The entry's own 'stage_text' where the stage names are one per paper (CDS, NDA: 'CDS (II) 2026 · English' …) or only repeat the year
    (CTET 'February 2026'); otherwise stage_list()."""
    return (W or {}).get('stage_text') or stage_list(papers)


def stage_list(papers):
    """'Screening Test (2024, 2019), Mains Paper I (2025, 2019) and Mains Paper III (2019)', stages in the order they first appear."""
    by = {}
    for p in papers:   # the exam's own paper order (prelims first for most exams)
        by.setdefault(p['stage'], set()).add(p['year'])
    return _ands([f'{st} ({", ".join(map(str, sorted(ys, reverse=True)))})' for st, ys in by.items()])


def langs_all(B, conf, papers, questions):
    """The languages every paper shows ('English and Telugu'), or None when they differ from paper to paper."""
    seen = {B.paper_langs(conf, p, [q for q in questions if q['p'] == p['id']])['and'] for p in papers}
    return seen.pop() if len(seen) == 1 else None


def free_text(conf, papers, free, part, ftx, price, W=None):
    # 18 Dec 2026: an entry with 'own_answers' (UPSC ESE: every answer is Learn with Anil's; UPSC EPFO: two of six) says "its answer",
    # not "its official answer"
    off = '' if (W or {}).get('own_answers') else 'official '
    if part:
        return (f'Every question with its {off}answer is free to read on the paper pages; {ftx[0]} is also free to attempt online as a quiz and timed test. '
                f'Attempting {ftx[1]} as tests, all the explanations and the mock tests come with the ₹{price} All-in-One Pass.')
    if free:
        return (f'Every paper is free to attempt online as a quiz and timed test, and every question with its {off}answer is free to read on the paper pages. '
                f'The explanations and the mock tests come with the ₹{price} All-in-One Pass.')
    if papers and all(p['fmt'] != 'mcq' for p in papers):   # answer-only keys (APPSC Panchayat Secretary, 15 Dec 2026): recall cards, no timed tests
        return (f'Every question with its {off}answer is free to read on the paper pages, with the first explanations of each paper. '
                f'Practising the papers as recall cards in the app and all the explanations come with the ₹{price} All-in-One Pass.')
    return (f'Every question with its {off}answer is free to read on the paper pages, with the first explanations of each paper. '
            f'Practising the papers as quizzes and timed tests, all the explanations and the mock tests come with the ₹{price} All-in-One Pass.')


def lede(B, conf, papers, questions, free, part, ftx, W=None):
    lg = langs_all(B, conf, papers, questions)
    # 'what' / 'first' (21 Dec 2026): the papers are not that exam's own (KEA AO & AAO: KEA's 2026 horticulture papers and the 2017 AO paper)
    return (f'Learn with Anil has {len(papers)} {(W or {}).get("what") or conf["seo"] + " previous year question papers"} ({_span(papers)}, {len(questions):,} questions) '
            f'with the answers from {key_name(conf)}' + (f', in {lg}' if lg else '') + f': {stages(papers, W)}. ' + ((W or {}).get('first', '') + ' ' if (W or {}).get('first') else '')
            + free_text(conf, papers, free, part, ftx, B.PAY['pyq_price'], W))


def top_html(B, conf, papers, questions, W):
    esc = B.esc
    base = '/' + (conf['dir'] + '/' if conf['dir'] else '')
    rows = ''
    for p in sorted(papers, key=lambda p: (-p['year'], p['id'])):
        qs = [q for q in questions if q['p'] == p['id']]
        lg = B.paper_langs(conf, p, qs)['en_l2']
        note = (f' ({conf["board"]} printed no options; the other three options are by Learn with Anil)' if p.get('own')
                else ' (the official key gives the answer only)' if p['fmt'] != 'mcq' else '')
        rows += (f'<tr><td>{p["year"]}</td><td><a href="{base}papers/{p["slug"]}.html">{esc(p["title"])}</a></td><td>{esc(p.get("held", ""))}</td>'
                 f'<td class="n">{p["count"]}</td><td>{esc(lg)}</td><td>{esc(p.get("key") or key_name(conf))}{esc(note)}</td></tr>')
    by = (f'<p class="w1-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(W["updated"])} · '
          f'Questions and answers from the official {esc(conf["board"])} papers and {esc(key_name(conf))}.</p>')
    table = (f'<h2 id="all-papers">All {len(papers)} {esc(conf["seo"])} previous year question papers with answers</h2>'
             f'<p>Open a paper to read every question with its {"" if W.get("own_answers") else "official "}answer. '
             + ('Each paper is also in the course below as quick-recall cards: the question first, then the official answer.</p>'
                if papers and all(p['fmt'] != 'mcq' for p in papers) else 'Each paper is also in the course below as a quiz and a timed test.</p>')
             + f'<div class="w1-w"><table class="facts"><tr><th>Year</th><th>Paper</th><th>Held on</th><th class="n">Questions</th><th>Languages</th><th>Answers</th></tr>'
             f'{rows}</table></div>')
    return CSS + by + table


def faqs(B, conf, papers, questions, W, free, part, ftx):
    seo, price = conf['seo'], B.PAY['pyq_price']
    base = '/' + (conf['dir'] + '/' if conf['dir'] else '')
    lg = langs_all(B, conf, papers, questions)
    out = [(f'How many {seo} previous year question papers are on Learn with Anil?',
            f'{len(papers)} official papers' + (f' from {_years(papers)[0]} to {_years(papers)[1]}' if _years(papers)[0] != _years(papers)[1] else f' of {_years(papers)[0]}')
            + f', {len(questions):,} questions in all: {stages(papers, W)}.'),
           (f'Are the answers to the {seo} previous papers official?',
            W['answers'] if W.get('answers') else f'Yes. The answers follow {key_name(conf)}.'
            + (f' For the {_ands(sorted({str(p["year"]) for p in papers if p.get("own")}))} papers, {conf["board"]} printed only the answers, so the other three '
               f'options of each question are written by Learn with Anil, and the page says so.' if any(p.get('own') for p in papers) else ''))]
    l2 = conf['l2']['name']
    if lg and l2 in lg:
        out.append((f'Are the {seo} previous papers available in {l2}?', f'Yes. Every question and its answer is shown in {lg}.'))
    out.append((f'Are the {seo} previous year papers free?', free_text(conf, papers, free, part, ftx, price, W)))
    if B.BOOKLETS.get(conf['id']):
        out.append((f'Can I download the {seo} previous papers as PDF?',
                    f'Yes, with the ₹{price} All-in-One Pass: each paper has a PDF to download. There are no free PDFs; every question and answer can be read free on the paper pages.'))
    out += [tuple(x) for x in W.get('faqs', [])]
    return out


def faq_html(B, items):
    esc = B.esc
    return ('<h2 id="faq">Questions students ask</h2>'
            + ''.join(f'<details class="qa"{" open" if i < 3 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(items))
            + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}, ensure_ascii=False) + '</script>')
