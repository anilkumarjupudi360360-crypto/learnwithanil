"""Answer-first tops on the subject pages, /<exam>/subjects/<exam>-<subject>-pyqs.html (ChatGPT traffic roadmap, "Next phase" item 5; 21 Dec 2026).

Weekly check 2 (20 Dec 2026): for a topic question about one exam ("most repeated computer questions in KEA FDA") ChatGPT opened that exam's own subject
page, not the cross-exam topic page. For the exams of src/pyq-pages.json ('pages') each subject page now starts with the answer: how many questions, from
how many papers and years, whose key, what share of the papers, and the topics asked most; then a byline (/about.html) with "Updated", a table of the
topics by year with "asked in N of M papers", and an FAQ counted from the same data. The questions below stay as they were.
"""
import json

import pyq_w1

CSS = ('<style>.st-by{font-size:15px;color:var(--muted,#55627C);margin:0 0 10px}.st-w{overflow-x:auto;margin:8px 0 14px}.st-w td.n,.st-w th.n{text-align:right;white-space:nowrap}'
       '.st-f .qa{border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:8px 0;background:var(--surface)}.st-f summary{font-weight:700;cursor:pointer}.st-f .qa p{margin:8px 0 2px}</style>')


def _span(ys):
    ys = sorted(set(ys))
    return str(ys[0]) if len(ys) == 1 else f'{ys[0]}–{ys[-1]}'


def _pct(a, b): return f'{100 * a / b:.0f}%' if a * 100 >= b else 'under 1%'


def facts(conf, papers, questions, s, qs, pmap):
    """The counts of one subject page: papers that asked it, topics (most asked first), share of those papers' questions."""
    pids = list(dict.fromkeys(q['p'] for q in qs))
    tops = {}
    for q in qs: tops.setdefault(q['t'], []).append(q)
    order = {t: i for i, t in enumerate(s['topics'])}
    T = sorted(tops.items(), key=lambda x: (-len(x[1]), order.get(x[0], 99), x[0]))
    tot = sum(1 for q in questions if q['p'] in set(pids))
    return dict(pids=pids, T=T, tot=tot, years=sorted({pmap[i]['year'] for i in pids}, reverse=True))


def _latest(B, conf, F, qs, pmap):
    """(paper, n) of the newest paper with this subject (paper order of the exam's own list inside a year)."""
    p = max((pmap[i] for i in F['pids']), key=lambda p: p['year'])
    same = [pmap[i] for i in F['pids'] if pmap[i]['year'] == p['year']]
    return [(x, sum(1 for q in qs if q['p'] == x['id'])) for x in same]


def lede(B, conf, F, s, qs, W, name):
    n, k = len(qs), len(F['pids'])
    key = pyq_w1.key_name(conf)
    with_ = f'with {key}' if key.startswith('Learn with Anil') else f'with the answers from {key}'
    top = ', '.join(f'{t} ({len(x)})' for t, x in F['T'][:4])
    return (f'{n} {conf["seo"]} {s["name"]} previous year question{"" if n == 1 else "s"} from {k} paper{"" if k == 1 else "s"} ({_span(F["years"])}), {with_}: '
            f'{_pct(n, F["tot"])} of the questions in {"that paper" if k == 1 else "those papers"}. '
            + (f'Most asked: {top}. ' if len(F['T']) > 1 else '')
            + 'Every question and its answer is free to read below, topic by topic; all the explanations open in the practice app.')


def faqs(B, conf, F, s, qs, pmap):
    seo, n, k = conf['seo'], len(qs), len(F['pids'])
    out = []
    if len(F['T']) > 2:
        everyp = [t for t, x in F['T'] if len({q['p'] for q in x}) == k] if k > 1 else []
        out.append((f'Which {s["name"]} topics are asked most in {seo}?',
                    f'In {k} paper{"" if k == 1 else "s"} ({_span(F["years"])}): ' + ', '.join(f'{t} ({len(x)} questions)' for t, x in F['T'][:5] if len(x) > 1 or len(F['T']) < 5) + '.'
                    + (f' {pyq_w1._ands(everyp[:6])} {"was" if len(everyp) == 1 else "were"} asked in every one of these papers.' if everyp and k > 2 else '')))
    L = _latest(B, conf, F, qs, pmap)
    if k > 1 and len(L) <= 4:
        out.append((f'How many {s["name"]} questions come in the {seo} paper?',
                    f'In the latest papers on this site: ' + ', '.join(f'{m} in {B.paper_kw(conf, p)}' for p, m in L) + f'. Over {k} papers the average is {n / k:.0f}.'))
    return out


def top(B, conf, papers, questions, s, qs, pmap, W, updated):
    """(lede, html for the top of the page, html for the end of the page)"""
    esc = B.esc
    F = facts(conf, papers, questions, s, qs, pmap)
    k, ys = len(F['pids']), F['years']
    by = (f'<p class="st-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(updated)} · counted from the topic tag of every question · '
          f'<a href="{conf["pb"]}pyqs.html">All {esc(conf["seo"])} PYQs</a></p>')
    html = CSS + by
    if len(F['T']) > 1:
        order = {t: i for i, t in enumerate(s['topics'])}
        many = 1 < len(ys) <= 8
        rows = ''
        for t, x in F['T']:
            cells = ''.join(f'<td class="n">{sum(1 for q in x if pmap[q["p"]]["year"] == y)}</td>' for y in ys) if many else ''
            rows += (f'<tr><th scope="row">' + (f'<a href="#t{order[t]}">{esc(t)}</a>' if t in order else esc(t)) + f'</th>{cells}<td class="n"><b>{len(x)}</b></td><td class="n">{_pct(len(x), len(qs))}</td>'
                     + (f'<td class="n">{len({q["p"] for q in x})} of {k}</td>' if k > 1 else '') + '</tr>')
        html += (f'<h2 id="most-asked">Most repeated {esc(s["name"])} topics in {esc(conf["seo"])}</h2>'
                 f'<div class="st-w"><table class="facts"><tr><th>Topic</th>' + (''.join(f'<th class="n">{y}</th>' for y in ys) if many else '')
                 + f'<th class="n">Questions</th><th class="n">Share</th>' + ('<th class="n">Asked in</th>' if k > 1 else '') + f'</tr>{rows}</table></div>')
    fq = faqs(B, conf, F, s, qs, pmap)
    end = ''
    if fq:
        end = ('<div class="st-f"><h2 id="faq">Questions students ask</h2>' + ''.join(f'<details class="qa" open><summary>{esc(a)}</summary><p>{esc(b)}</p></details>' for a, b in fq)
               + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                   {'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in fq]}, ensure_ascii=False) + '</script></div>')
    return esc(lede(B, conf, F, s, qs, W, conf['name'])), html, end
