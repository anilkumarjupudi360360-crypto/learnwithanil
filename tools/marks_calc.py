"""Marks calculator with negative marking: /tools/marks-calculator.html (ChatGPT traffic roadmap, workstream W9 batch 2; 15 Dec 2026).

Students ask ChatGPT "how are TS Police Constable marks calculated", "RRB NTPC negative marking", "UPSC Prelims marks calculation",
"which exams have no negative marking". This page answers that from the marking rules already on the site's exam guides: one table of
every paper's questions, marks, the cut for a wrong answer and for an unshaded blank, and the minimum to qualify where the notification
gives one (plain text, so ChatGPT can read and quote it); lists by negative-marking rule; the arithmetic of guessing; and a small calculator
that turns right / wrong / blank counts into marks under the chosen paper's rule. It works in the browser; nothing is sent anywhere.

Rules come from src/marks-calc.json, copied from the exam pattern section of each exam's guide (src/exam-guides.json); nothing is added.
"""
import json
import os
from fractions import Fraction

REL = 'tools/marks-calculator.html'
EXAMS = {}   # exam id -> True, filled by load(); read by the guides, pyqs.html and the answer-key pages
NEG_WORD = {Fraction(0): 'No negative marking', Fraction(1, 3): 'One third of the question\'s marks', Fraction(1, 4): 'A quarter of the question\'s marks',
            Fraction(1, 5): 'One fifth of the question\'s marks', Fraction(1, 8): 'One eighth of the question\'s marks'}


def load(src):
    p = os.path.join(src, 'marks-calc.json')
    if not os.path.exists(p): return {}
    cfg = json.load(open(p, encoding='utf-8'))
    EXAMS.clear()
    for e in cfg['list']: EXAMS[e['exam']] = True
    return cfg


def _n(x):
    """A number as students read it: 2, 0.5, 0.33, 0.83."""
    x = float(x)
    if abs(x - round(x)) < 1e-9: return f'{int(round(x)):,}'
    return f'{x:.2f}'.rstrip('0').rstrip('.')


def _rows(cfg, B):
    out = []
    for e in cfg['list']:
        G = B.GUIDES.get(e['exam'])
        f = Fraction(e['neg'])
        mark = Fraction(e['marks'], e['q'])
        bf = Fraction(e['blank']) if e.get('blank') else Fraction(0)
        out.append(dict(e=e, G=G, f=f, mark=mark, cut=mark * f, bf=bf, bcut=mark * bf))
    return out


def _ex_score(r, right, wrong, blank=0):
    return r['mark'] * right - r['cut'] * wrong - r['bcut'] * blank


def page(B, cfg, gurl):
    esc, SITE_URL = B.esc, B.SITE_URL
    R = _rows(cfg, B)
    exams = []
    for r in R:
        if r['e']['exam'] not in exams: exams.append(r['e']['exam'])
    n, ne = len(R), len(exams)
    can = f'{SITE_URL}/{REL}'

    def ename(r): return r['G']['name'] if r['G'] else r['e']['exam']

    def elink(r):
        g = gurl.get(r['e']['exam'])
        return f'<a href="{g}">{esc(ename(r))}</a>' if g else esc(ename(r))

    def cut_text(r):
        if r['f'] == 0: return r['e'].get('neg_none') or 'Nothing (no negative marking)'
        w = NEG_WORD.get(r['f'])
        return f'{_n(r["cut"])} ({w[0].lower() + w[1:]})' if w else _n(r['cut'])

    def qual_text(r):
        q = r['e'].get('qual')
        if not q: return '–'
        tot = r['e']['marks']
        return '; '.join(f'{esc(lbl)}: {p}% ({_n(Fraction(p * tot, 100))} marks)' for lbl, p in q)

    # the rules table (plain HTML: what ChatGPT reads)
    rows = ''
    for r in R:
        e = r['e']
        blank = (f'{_n(r["bcut"])} cut if left without shading the "not attempted" / E option; nothing if you shade it' if r['bf'] else 'Nothing')
        src = r['G']['source'][1] if r['G'] else ''
        rows += (f'<tr><th scope="row">{elink(r)}<br><span class="sm">{esc(e["paper"])}</span></th><td>{e["q"]} · {_n(e["marks"])}</td><td>{_n(r["mark"])}</td>'
                 f'<td>{esc(cut_text(r))}</td><td>{esc(blank)}</td><td>{qual_text(r)}'
                 + (f'<br><span class="sm">{esc(e["note"])}</span>' if e.get('note') else '') + (f'<br><span class="sm">Rules: {esc(src)}</span>' if src else '') + '</td></tr>')
    table = ('<div class="gd-w"><table class="facts" id="rules"><tr><th>Exam and paper</th><th>Questions · marks</th><th>Each right answer</th>'
             f'<th>Each wrong answer</th><th>Question left blank</th><th>Minimum to qualify in this paper</th></tr>{rows}</table></div>')

    # lists by negative-marking rule (one line per exam)
    groups = {}
    for r in R:
        k = 'unstated' if r['e'].get('neg_none') else r['f']
        groups.setdefault(k, [])
        nm = ename(r)
        if nm not in [x[0] for x in groups[k]]: groups[k].append((nm, r['e']['exam']))
    order = [Fraction(0), Fraction(1, 5), Fraction(1, 8), Fraction(1, 4), Fraction(1, 3)]
    label = {Fraction(0): 'No negative marking', Fraction(1, 5): '0.2 of a mark (one fifth) cut for a wrong answer',
             Fraction(1, 8): '0.25 cut from a 2-mark question (one eighth)', Fraction(1, 4): 'A quarter of the question\'s marks cut',
             Fraction(1, 3): 'One third of the question\'s marks cut'}
    lists = ''
    for f in order:
        xs = groups.get(f)
        if not xs: continue
        lists += (f'<h3>{esc(label[f])}: {len(xs)} exam{"s" if len(xs) > 1 else ""}</h3><ul>'
                  + ''.join(f'<li><a href="{gurl.get(ex, "#rules")}">{esc(nm)}</a></li>' for nm, ex in xs) + '</ul>')
    if groups.get('unstated'):
        lists += ('<h3>Not stated in the notification</h3><p>' + ', '.join(f'<a href="{gurl.get(ex, "#rules")}">{esc(nm)}</a>' for nm, ex in groups['unstated'])
                  + ': the notification does not mention negative marking, so the calculator counts none.</p>')
    lists += ('<p class="note">An exam is listed once per rule; where an exam\'s papers differ (for example a qualifying paper without negative marking), '
              'the table above gives each paper.</p>')

    # guessing: what a blind guess between four options is worth, by rule (arithmetic only)
    def ev(f, k): return Fraction(1, k) - Fraction(k - 1, k) * f
    grows = ''
    for f in order:
        if f not in groups: continue
        e4, e3 = ev(f, 4), ev(f, 3)
        def word(x): return ('gain' if x > 0 else ('loss' if x < 0 else 'break-even')) + (f' of {_n(abs(x))} of a question\'s marks' if x else '')
        grows += f'<tr><th scope="row">{esc(label[f])}</th><td>{esc(word(e4))}</td><td>{esc(word(e3))}</td></tr>'
    guess = ('<p>With four options, a blind guess is right one time in four. Weighing that against the cut for the three wrong times gives what a guess is worth '
             'on average (this is arithmetic, not advice from the boards):</p>'
             '<div class="gd-w"><table class="facts" id="guessing"><tr><th>Rule</th><th>Blind guess (4 options left)</th><th>After striking out one option (3 left)</th></tr>'
             f'{grows}</table></div>'
             '<p class="note">With a one-third cut a blind guess gains nothing on average, but once you can rule out even one option it gains. '
             'In KEA FDA &amp; SDA and Rajasthan CET a question left blank also loses marks unless you shade the "not attempted" (fifth) circle or option E, '
             'so never leave a circle empty there.</p>')

    # the calculator (works in the browser)
    data = [dict(x=r['e']['exam'], n=ename(r), p=r['e']['paper'], q=r['e']['q'], t=float(r['e']['marks']), m=float(r['mark']), c=float(r['cut']),
                 b=float(r['bcut']), bl=r['e'].get('blank_label', ''), bm=r['e'].get('blank_max', 0), ql=r['e'].get('qual') or [],
                 nt=r['e'].get('note', ''), nn=r['e'].get('neg_none', ''), g=gurl.get(r['e']['exam'], ''), k=('/' + r['e']['key']) if r['e'].get('key') else '')
            for r in R]
    opts, cur = '', None
    for i, r in enumerate(R):
        if r['e']['exam'] != cur:
            if cur is not None: opts += '</optgroup>'
            cur = r['e']['exam']
            opts += f'<optgroup label="{esc(ename(r))}">'
        opts += f'<option value="{i}">{esc(ename(r))}: {esc(r["e"]["paper"])}</option>'
    opts += '</optgroup>'
    form = (f'<div class="card ec"><form id="mcf" onsubmit="return false">'
            f'<label>Exam and paper<br><select id="mcp">{opts}</select></label>'
            '<p class="sm" id="mcrule"></p>'
            '<label>Questions you got right<br><input type="number" id="mcr" min="0" inputmode="numeric"></label>'
            '<label>Questions you got wrong<br><input type="number" id="mcw" min="0" inputmode="numeric"></label>'
            '<label id="mcbl" hidden><span id="mcblt"></span><br><input type="number" id="mcb" min="0" inputmode="numeric"></label>'
            '<button type="button" id="mcgo">Work out my marks</button></form>'
            '<div id="mcout" aria-live="polite"></div>'
            '<p class="note">The calculator applies the paper\'s rule to the counts you type. Your official score can differ: boards drop or change questions after '
            'objections (their marks are shared out or given to all), and exams held in several shifts (RRB, SSC, CBT exams) publish normalised marks. '
            'To count your right and wrong answers, check your response sheet or booklet against the answer key.</p></div>')
    js = ('<script>(function(){var D=' + json.dumps(data, ensure_ascii=False) + ';'
          "function f2(x){var r=Math.round(x*100)/100;return (Math.abs(r-Math.round(r))<1e-9?String(Math.round(r)):r.toFixed(2).replace(/0$/,''));}"
          "function esc(s){return String(s).replace(/[&<>\"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}[c];});}"
          "var S=document.getElementById('mcp'),O=document.getElementById('mcout');"
          "function rule(){var e=D[+S.value];document.getElementById('mcrule').textContent=e.q+' questions, '+f2(e.t)+' marks: '+f2(e.m)+' for a right answer, '"
          "+(e.c?f2(e.c)+' cut for a wrong answer':(e.nn||'no negative marking'))+(e.b?', '+f2(e.b)+' cut for a question '+e.bl.charAt(0).toLowerCase()+e.bl.slice(1):'')+'.';"
          "var bl=document.getElementById('mcbl');bl.hidden=!e.b;document.getElementById('mcblt').textContent=e.bl+' (optional)';O.innerHTML='';}"
          "function num(id){var v=document.getElementById(id).value;return v===''?0:Math.max(0,Math.floor(+v)||0);}"
          "function run(){var e=D[+S.value],r=num('mcr'),w=num('mcw'),b=e.b?num('mcb'):0;"
          "if(r+w+b>e.q){O.innerHTML='<p><b>That is more than the '+e.q+' questions in this paper.</b> Check the numbers.</p>';return;}"
          "var s=r*e.m-w*e.c-b*e.b,lft=e.q-r-w-b;"
          "var h='<p class=\"mcs\"><b>'+f2(s)+' out of '+f2(e.t)+'</b> ('+f2(s/e.t*100)+'%)</p><p>'+r+' right × '+f2(e.m)+' = '+f2(r*e.m)+' marks'"
          "+(e.c?'; '+w+' wrong × '+f2(e.c)+' = '+f2(w*e.c)+' cut':'; '+w+' wrong: nothing cut')+(e.b?'; '+b+' blank × '+f2(e.b)+' = '+f2(b*e.b)+' cut':'')"
          "+((e.c&&w)||(e.b&&b)?'. '+f2(r*e.m)+(e.c&&w?' − '+f2(w*e.c):'')+(e.b&&b?' − '+f2(b*e.b):'')+' = '+f2(s):'')"
          "+'. '+lft+' question'+(lft==1?'':'s')+' left '+(e.b?'with the \"not attempted\" option shaded (nothing cut)':'unanswered (nothing cut)')+'.</p>';"
          "if(e.bm&&b>e.q*e.bm/100)h+='<p><b>Warning:</b> more than '+e.bm+'% of the questions with no circle darkened disqualifies you.</p>';"
          "if(e.ql.length){h+='<div class=\"gd-w\"><table class=\"facts\"><tr><th>Category</th><th>Minimum in this paper</th><th>You</th></tr>';"
          "e.ql.forEach(function(q){var need=q[1]*e.t/100;h+='<tr><th scope=\"row\">'+esc(q[0])+'</th><td>'+q[1]+'% ('+f2(need)+' marks)</td><td>'"
          "+(s>=need-1e-9?'&#10003; Reached':'Short by '+f2(need-s))+'</td></tr>';});h+='</table></div>';}"
          "if(e.nt)h+='<p class=\"sm\">'+esc(e.nt)+'</p>';"
          "var L=[];if(e.k)L.push('<a href=\"'+e.k+'\">'+esc(e.n)+' answer key on this site</a>');if(e.g)L.push('<a href=\"'+e.g+'\">'+esc(e.n)+' exam pattern and syllabus</a>');"
          "if(L.length)h+='<p>'+L.join(' · ')+'</p>';O.innerHTML=h;}"
          "S.addEventListener('change',rule);document.getElementById('mcgo').addEventListener('click',run);"
          "var m=location.hash.match(/^#([a-z0-9-]+)$/);if(m){for(var i=0;i<D.length;i++){if(D[i].x==m[1]){S.value=i;break;}}}rule();})();</script>")
    css = ('<style>.ec form{display:grid;gap:10px;margin:0 0 12px}.ec label{display:block}.ec input[type=number],.ec select{width:100%;max-width:420px;padding:8px;font:inherit;box-sizing:border-box}'
           '.ec button{padding:10px 16px;font:inherit;font-weight:600;cursor:pointer;max-width:340px}.sm{font-size:14px;color:var(--muted,#55627C)}.mcs{font-size:22px;margin:8px 0}</style>')

    # worked examples from the data
    def find(ex, i=0):
        xs = [r for r in R if r['e']['exam'] == ex]
        return xs[i] if len(xs) > i else None
    exs = []
    for ex, i, right, wrong in (('ts-police-constable', 0, 150, 30), ('upsc-prelims', 0, 60, 25), ('rrb-ntpc', 0, 70, 15), ('ap-dsc', 0, 140, 20)):
        r = find(ex, i)
        if not r: continue
        s = _ex_score(r, right, wrong)
        exs.append((r, right, wrong, s))
    work = ''.join(f'<li><b>{esc(ename(r))}, {esc(r["e"]["paper"])}:</b> {right} right × {_n(r["mark"])} = {_n(r["mark"] * right)}'
                   + (f', minus {wrong} wrong × {_n(r["cut"])} = {_n(r["cut"] * wrong)}' if r['cut'] else f'; the {wrong} wrong answers cost nothing')
                   + f', so <b>{_n(s)} out of {_n(r["e"]["marks"])}</b>.</li>' for r, right, wrong, s in exs)
    how = ('<p>Your marks = (right answers × marks for each question) − (wrong answers × the cut for a wrong answer) − (blank questions × the blank cut, only in the exams that have one). '
           'Questions you leave unanswered cost nothing in most exams.</p><ul>' + work + '</ul>')

    # FAQ from the data
    none_ = [nm for nm, _ in groups.get(Fraction(0), [])]
    third = [nm for nm, _ in groups.get(Fraction(1, 3), [])]
    quarter = [nm for nm, _ in groups.get(Fraction(1, 4), [])]
    ex1, ex2 = exs[0] if exs else None, exs[1] if len(exs) > 1 else None
    faqs = [
        ('How do I calculate my marks with negative marking?',
         'Multiply your right answers by the marks for each question and subtract your wrong answers times the cut for a wrong answer. '
         + (f'For example, in the {ename(ex1[0])} {ex1[0]["e"]["paper"]} ({ex1[0]["e"]["q"]} questions, {_n(ex1[0]["e"]["marks"])} marks, {_n(ex1[0]["cut"])} cut for each wrong answer), '
            f'{ex1[1]} right and {ex1[2]} wrong give {_n(ex1[1] * ex1[0]["mark"])} − {_n(ex1[2] * ex1[0]["cut"])} = {_n(ex1[3])} marks.' if ex1 else '')),
        ('Which government exams have no negative marking?',
         f'Of the {ne} exams on this page: {", ".join(none_)}. In these a wrong answer costs nothing, so it pays to answer every question.'),
        ('Which exams cut one third of a mark for a wrong answer?',
         f'{", ".join(third)}: {len(third)} exams on this page cut one third of the question\'s marks for each wrong answer.'),
        ('Which exams cut a quarter mark for a wrong answer?',
         f'{", ".join(quarter)}. SSC CGL and CHSL Tier-I cut 0.5 from a 2-mark question, which is also a quarter.'),
        ('Should I guess when there is negative marking?',
         f'With four options and a one-third cut, a blind guess gains nothing on average; once you can strike out one option, a guess gains about {_n(ev(Fraction(1, 3), 3))} of a question\'s marks. '
         f'With a quarter cut a blind guess gains about {_n(ev(Fraction(1, 4), 4))}, and with the 0.2 cut of the TS Police prelims {_n(ev(Fraction(1, 5), 4))}. This is arithmetic, not a rule of the boards.'),
        ('Does leaving a question blank cost marks?',
         'In most exams, no. In KEA FDA & SDA a question left blank loses a quarter mark unless you shade its fifth ("not attempted") circle, and in Rajasthan CET a question '
         'with no circle darkened loses a third of its marks (and leaving more than 10% of the questions that way disqualifies you).'),
    ]
    if ex2:
        faqs.insert(1, (f'How are {ename(ex2[0])} marks calculated?',
                        f'{ename(ex2[0])} {ex2[0]["e"]["paper"]}: {ex2[0]["e"]["q"]} questions for {_n(ex2[0]["e"]["marks"])} marks, so {_n(ex2[0]["mark"])} for each right answer and '
                        f'{_n(ex2[0]["cut"])} (one third) cut for each wrong one. {ex2[1]} right and {ex2[2]} wrong give {_n(ex2[3])} marks. '
                        + (find('upsc-prelims', 1) and f'CSAT (Paper II) has 80 questions for 200 marks with the same one-third cut, and you need 33% (66 marks).' or '')))
    faq_html = ('<h2 id="faq">Questions students ask</h2>'
                + ''.join(f'<details class="qa"{" open" if i < 2 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(faqs))
                + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}, ensure_ascii=False) + '</script>')

    elig = getattr(B, 'elig_tool', None)
    body = (B.exam_guides.CSS + css
            + f'<p class="gd-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(cfg["updated"])} · '
              f'Marking rules from the latest official notification of each exam, as given on its exam guide</p>'
            + '<h2 id="calc">Work out your marks</h2>' + form + js
            + f'<h2 id="marking-rules">Marking rules of {n} papers in {ne} exams</h2>'
              '<p>Each row is copied from the exam pattern on the exam\'s guide, which names the official notification. "Minimum to qualify" is filled only where the '
              'notification sets a minimum for that paper; most cut-offs are fixed by the board after the exam.</p>' + table
            + '<h2 id="by-rule">Exams by negative-marking rule</h2>' + lists
            + '<h2 id="how">How marks are worked out</h2>' + how
            + '<h2 id="guess">Is guessing worth it?</h2>' + guess + faq_html
            + (f'<p class="note"><b>Age limit:</b> <a href="/{elig.REL}">Which exams am I eligible for? Check your age and education</a></p>' if elig else '')
            + '<p class="note">Sources: the official notifications named in the table, as summarised on each exam\'s syllabus and exam pattern guide '
              '(the guides show the notification number, date and link).</p>')
    both = [nm for nm in third if nm in quarter]
    t1 = find('ts-police-constable')
    u1 = find('upsc-prelims')
    lede = (f'Type your right and wrong answers to get your marks under the official marking rule of {n} papers in {ne} exams: {len(groups.get(Fraction(0), []))} have no negative marking, '
            f'{len(third)} cut a third of a question\'s marks for a wrong answer and {len(quarter)} a quarter'
            + (f' ({", ".join(both)} {"has" if len(both) == 1 else "have"} papers under both rules)' if both else '') + '.'
            + (f' For example, the TS Police Constable prelims gives {_n(t1["mark"])} mark a question and cuts {_n(t1["cut"])} for each wrong answer' if t1 else '')
            + (f'; UPSC Prelims GS gives {_n(u1["mark"])} and cuts {_n(u1["cut"])}.' if u1 else '.'))
    title = f'Marks Calculator with Negative Marking for {ne} Govt Exams'
    desc = (f'Work out your marks with negative marking for {ne} exams (TS Police, APPSC, UPSC, SSC, RRB, KEA and more): the official marks per question, '
            'the cut for a wrong answer and the minimum to qualify.')
    html = B.static_page(0, title, desc, can, 'Marks calculator with negative marking', esc(lede), body,
                         [('Home', SITE_URL + '/'), ('Marks calculator', can)], None, ename='Marks calculator', at_root=True, head_all=True,
                         foot_text='Marking rules from the official notifications named on the page; compiled by Jupudi Anil Kumar, Learn with Anil.',
                         eyebrow=f'Updated {esc(cfg["updated"])}')
    return html, title, n, ne


def build(B, loaded, dist, src):
    cfg = load(src)
    if not cfg: return {}
    gurl = {}
    for conf, _, _ in loaded:
        if conf['id'] in EXAMS and conf['id'] in B.GUIDES: gurl[conf['id']] = '/' + B.exam_guides.rel_of(conf)
    missing = [e['exam'] for e in cfg['list'] if e['exam'] not in B.GUIDES]
    assert not missing, f'marks calculator: no guide for {missing}'
    html, title, n, ne = page(B, cfg, gurl)
    fp = os.path.join(dist, 'site', REL)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(html)
    build.made = dict(title=title, n=n, ne=ne)
    print(f'  marks calculator: {n} papers of {ne} exams')
    return {REL: None}


def llms_lines(B):
    m = getattr(build, 'made', None)
    if not m: return []
    return [f'- [{m["title"]}]({B.SITE_URL}/{REL}): the marks per question, the cut for a wrong answer (and for an unshaded blank where there is one) and the minimum to qualify '
            f'of {m["n"]} papers in {m["ne"]} government exams (TS and AP police, APPSC, UPSC, SSC, RRB, KEA, KPSC, OPSC, TG TET, LAWCETs and more), from their latest official '
            'notifications, with a calculator that turns right and wrong answers into marks.']


def link_html(B, conf):
    if conf['id'] not in EXAMS: return ''
    return (f'<p class="note"><b>Marks:</b> <a href="/{REL}#{conf["id"]}">Marks calculator with negative marking for this and other exams</a></p>')
