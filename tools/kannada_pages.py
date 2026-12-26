"""General Kannada PYQs by grammar topic, in Kannada (ChatGPT traffic roadmap, "Next phase" item 2: Karnataka and Kannada; 21 Dec 2026).

/kn/karnataka-fda-sda/general-kannada-pyqs.html: every General Kannada question of the KEA FDA & SDA Paper-2s and of GPSTR 2022 Paper-1, sorted by hand
into grammar topics in src/kannada-topics.json. The page gives the answer-first counts, a table of topics by paper, the newest questions of each topic with
the official answer (no explanations: they stay in the pass) and an FAQ counted from the table. The build stops when a General Kannada question of these
papers is missing from the JSON, so a new paper cannot be left out of the counts by mistake.
"""
import json
import os
import re

import lang_pages

REL = 'kn/karnataka-fda-sda/general-kannada-pyqs.html'
H1 = 'ಸಾಮಾನ್ಯ ಕನ್ನಡ ಹಳೆಯ ಪ್ರಶ್ನೆಗಳು ಉತ್ತರಗಳೊಂದಿಗೆ: KEA FDA, SDA ಮತ್ತು GPSTR, ಟಾಪಿಕ್‌ವಾರು'
SHOW = 3   # newest questions shown per topic
CSS = ('<style>.kp-w{overflow-x:auto;margin:8px 0 14px}.kp-w td.n,.kp-w th.n{text-align:right;white-space:nowrap}.kp-w th small{display:block;font-weight:400}'
       '.kp-en{display:block;font-size:14px;color:var(--muted,#55627C)}.kp-q{border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:10px 0;background:var(--surface)}'
       '.kp-q p{margin:0 0 6px;font-weight:600;white-space:pre-line}.kp-q ol{margin:0 0 6px;padding-left:22px}.kp-q li.ok{font-weight:700;color:#0B7A43}.kp-q small{color:var(--muted,#55627C)}'
       ':root[data-theme="dark"] .kp-q li.ok{color:#5BD69A}</style>')




HEAD = {'e26k': ('SDA', 'ಅಕ್ಟೋ 2026'), 'v25k': ('VAO KK', 'ಅಕ್ಟೋ 2026'), 'v04k': ('VAO', 'ಅಕ್ಟೋ 2026'), 'k22k': ('SDA KK', 'ಫೆಬ್ರ 2026'), 's25k': ('SDA', 'ಜನ 2026'), 'f11k': ('FDA', 'ಜನ 2026'), 'd21k': ('FDA KK', 'ಡಿಸೆಂ 2025'),
        'l23k': ('KLC', 'ಮಾರ್ಚ್ 2025'), 'b29k': ('SDA', 'ಅಕ್ಟೋ 2023'), 'g22g': ('GPSTR', '2022')}


def build(B, loaded, dist, src):
    D = json.load(open(os.path.join(src, 'kannada-topics.json'), encoding='utf-8'))
    ex = {c['id']: (c, ps, qs) for c, ps, qs in loaded if c['id'] in ('karnataka-fda-sda', 'karnataka-gpstr')}
    if 'karnataka-fda-sda' not in ex: return {}
    Q, P, C = {}, {}, {}
    for cid, (c, ps, qs) in ex.items():
        for p in ps: P[p['id']], C[p['id']] = p, c
        for q in qs:
            if q['s'] == 'kan': Q[q['id']] = q
    listed = [i for t in D['topics'] for i in t['q']]
    miss, extra = set(Q) - set(listed), set(listed) - set(Q)
    if miss or extra or len(listed) != len(set(listed)): raise SystemExit(f'src/kannada-topics.json: missing {sorted(miss)[:8]}, unknown {sorted(extra)[:8]}, or a question listed twice')
    esc, SITE_URL, price = B.esc, B.SITE_URL, B.PAY['pyq_price']
    conf = ex['karnataka-fda-sda'][0]
    cols = [i for i in HEAD if any(q['p'] == i for q in Q.values())]
    kea = [i for i in cols if C[i]['id'] == 'karnataka-fda-sda']
    n, nk = len(Q), sum(1 for q in Q.values() if q['p'] in kea)
    T = sorted(D['topics'], key=lambda t: -len(t['q']))
    T = [t for t in T if t['id'] != 'gk'] + [t for t in T if t['id'] == 'gk']
    cnt = lambda t, pid: sum(1 for i in t['q'] if Q[i]['p'] == pid)
    everyk = [t for t in T if all(cnt(t, i) for i in kea)]   # topics asked in every KEA paper
    top = T[:4]
    upd = lang_pages.date_te(D['updated'], 'kn')
    yrs = sorted({P[i]['year'] for i in cols})
    pct = lambda a, b: f'{100.0 * a / b:.1f}%'
    lede = (f'KEA FDA, SDA ಪತ್ರಿಕೆ-2 ರ {len(kea)} ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು ({min(P[i]["year"] for i in kea)}–{max(P[i]["year"] for i in kea)}) ಮತ್ತು GPSTR 2022 ಪತ್ರಿಕೆಯ ಸಾಮಾನ್ಯ ಕನ್ನಡ ವಿಭಾಗದ {n} ಪ್ರಶ್ನೆಗಳು, '
            f'ಅಧಿಕೃತ ಕೀ ಉತ್ತರಗಳೊಂದಿಗೆ, {len(T)} ಟಾಪಿಕ್‌ಗಳಾಗಿ. ಹೆಚ್ಚು ಕೇಳಿದ ಟಾಪಿಕ್‌ಗಳು: ' + ', '.join(f'{t["kn"].split(" (")[0]} ({len(t["q"])})' for t in top)
            + '. FDA, SDA ಪತ್ರಿಕೆ-2 ರ 100 ಪ್ರಶ್ನೆಗಳಲ್ಲಿ 35 ಸಾಮಾನ್ಯ ಕನ್ನಡದಿಂದ ಬರುತ್ತವೆ.')
    surl = lambda c: '/' + c['dir'] + f'/subjects/{c["slugp"]}-general-kannada-pyqs.html'
    body = [CSS, f'<p class="lp-by">ಲೇಖಕರು: <a href="/about.html">ಜೂಪೂಡಿ ಅನಿಲ್ ಕುಮಾರ್</a>, Learn with Anil · ಅಪ್‌ಡೇಟ್: {esc(upd)} · ಪ್ರಶ್ನೆಗಳು ಮತ್ತು ಉತ್ತರಗಳು KEA ಪ್ರಶ್ನೆಪತ್ರಿಕೆಗಳು ಮತ್ತು ಅಂತಿಮ ಕೀಗಳಿಂದ '
                 f'(GPSTR: ಶಾಲಾ ಶಿಕ್ಷಣ ಇಲಾಖೆಯ ಕೀ). KEA ಅಳಿಸಿದ ಪ್ರಶ್ನೆಗಳನ್ನು ಸೇರಿಸಿಲ್ಲ. <a href="{surl(conf)}" lang="en">All General Kannada questions of KEA FDA &amp; SDA on one page</a></p>']
    th = ''.join(f'<th class="n"><a href="/{C[i]["dir"]}/papers/{P[i]["slug"]}.html">{HEAD[i][0]}</a><small>{HEAD[i][1]}</small></th>' for i in cols)
    rows = ''.join(f'<tr><th scope="row"><a href="/{REL}#{t["id"]}">{esc(t["kn"])}</a><span class="kp-en" lang="en">{esc(t["en"])}</span></th>'
                   + ''.join(f'<td class="n">{cnt(t, i)}</td>' for i in cols) + f'<td class="n"><b>{len(t["q"])}</b></td><td class="n">{pct(len(t["q"]), n)}</td></tr>' for t in T)
    foot = ''.join(f'<td class="n"><b>{sum(cnt(t, i) for t in T)}</b></td>' for i in cols)
    body.append('<h2 id="topics">ಯಾವ ಕನ್ನಡ ವ್ಯಾಕರಣ ಟಾಪಿಕ್‌ನಿಂದ ಎಷ್ಟು ಪ್ರಶ್ನೆಗಳು?</h2><p>ಪ್ರತಿ ಪ್ರಶ್ನೆಯನ್ನು ಓದಿ, ಅದು ಮುಖ್ಯವಾಗಿ ಪರೀಕ್ಷಿಸುವ ಒಂದು ಟಾಪಿಕ್‌ನ ಅಡಿಯಲ್ಲಿ ಎಣಿಸಲಾಗಿದೆ. '
                'KK = ಕಲ್ಯಾಣ ಕರ್ನಾಟಕ; KLC = ಕರ್ನಾಟಕ ವಿಧಾನ ಪರಿಷತ್ ಸಚಿವಾಲಯದ ಸಹಾಯಕ, ಕಿರಿಯ ಸಹಾಯಕ ಹುದ್ದೆಗಳ KEA ಪರೀಕ್ಷೆ.</p>'
                f'<div class="kp-w"><table class="facts"><tr><th>ಟಾಪಿಕ್</th>{th}<th class="n">ಒಟ್ಟು</th><th class="n">%</th></tr>{rows}'
                f'<tr><th scope="row">ಒಟ್ಟು</th>{foot}<td class="n"><b>{n}</b></td><td class="n">100%</td></tr></table></div>')
    if everyk: body.append(f'<p class="note">{len(kea)} KEA ಪತ್ರಿಕೆಗಳಲ್ಲಿ ಪ್ರತಿಯೊಂದರಲ್ಲೂ ಕೇಳಿದ ಟಾಪಿಕ್‌ಗಳು: {esc(", ".join(t["kn"].split(" (")[0] for t in everyk))}. ಮೊದಲು ಇವನ್ನು ಓದಿ.</p>')
    shown = 0
    body.append(f'<h2 id="questions">ಟಾಪಿಕ್‌ವಾರು ಪ್ರಶ್ನೆಗಳು, ಅಧಿಕೃತ ಉತ್ತರಗಳೊಂದಿಗೆ</h2><p>ಪ್ರತಿ ಟಾಪಿಕ್‌ನ ಇತ್ತೀಚಿನ {SHOW} ಪ್ರಶ್ನೆಗಳು; ✓ ಸರಿಯಾದ ಉತ್ತರ. ವಿವರಣೆಗಳು ಮತ್ತು ಆನ್‌ಲೈನ್ ಟೆಸ್ಟ್ ₹{price} ಆಲ್-ಇನ್-ಒನ್ ಪಾಸ್‌ನೊಂದಿಗೆ.</p>')
    for t in T:
        items, seen = '', []
        ids = sorted(t['q'], key=lambda i: (cols.index(Q[i]['p']), Q[i]['n']))
        for i in ids:   # one per paper first, then the rest, so the examples span the papers
            if Q[i]['p'] not in [Q[x]['p'] for x in seen]: seen.append(i)
        seen = (seen + [i for i in ids if i not in seen])
        for i in seen[:SHOW]:
            q = Q[i]; c = C[q['p']]; p = P[q['p']]
            opts = q.get('ot') or q['o']; ok = set(q['a'] if isinstance(q['a'], list) else [q['a']])
            li = ''.join(f'<li{" class=ok" if k in ok else ""}>{esc(lang_pages._plain(o))}{" ✓" if k in ok else ""}</li>' for k, o in enumerate(opts))
            items += (f'<div class="kp-q"><p>{esc(re.sub(chr(10) + "+", chr(10), (q.get("qt") or q["q"]).strip()))}</p><ol>{li}</ol>'
                      f'<small><a href="{c["pb"]}q/{q["id"]}.html">{esc(HEAD[q["p"]][0])} {esc(HEAD[q["p"]][1])}, ಪ್ರಶ್ನೆ {q["n"]}</a></small></div>')
            shown += 1
        body.append(f'<h3 id="{t["id"]}">{esc(t["kn"])}: {len(t["q"])} ಪ್ರಶ್ನೆಗಳು</h3>{items}')
    more = [(surl(conf), 'KEA FDA, SDA ಸಾಮಾನ್ಯ ಕನ್ನಡ: ಎಲ್ಲಾ ಪ್ರಶ್ನೆಗಳು ಉತ್ತರಗಳೊಂದಿಗೆ'), ('/kn/karnataka-fda-sda/pyqs.html', lang_pages.PAGES['karnataka-fda-sda']['h1']),
            ('/kn/karnataka-fda-sda/syllabus-exam-pattern.html', lang_pages.GUIDES['karnataka-fda-sda']['h1']), ('/karnataka-fda-sda/papers/', 'KEA FDA SDA question papers with answers (English)')]
    if 'karnataka-gpstr' in ex: more.append(('/karnataka-gpstr/', 'GPSTR 2022 ಪ್ರಶ್ನೆಪತ್ರಿಕೆ ಉತ್ತರಗಳೊಂದಿಗೆ'))
    more += [(u, t) for t, u, _ in B.topic_pages.lang_links(conf, 'kn')]
    body.append('<h2 id="more">ಇನ್ನಷ್ಟು ನೋಡಿ</h2><ul>' + ''.join(f'<li><a href="{esc(u)}">{esc(x)}</a></li>' for u, x in more) + '</ul>')
    lst = ', '.join(f'{t["kn"].split(" (")[0]} ({len(t["q"])})' for t in T[:6])
    faqs = [('KEA FDA, SDA ಪರೀಕ್ಷೆಯಲ್ಲಿ ಸಾಮಾನ್ಯ ಕನ್ನಡದಿಂದ ಎಷ್ಟು ಪ್ರಶ್ನೆಗಳು ಬರುತ್ತವೆ?', 'ಪತ್ರಿಕೆ-2 ರ 100 ಪ್ರಶ್ನೆಗಳಲ್ಲಿ 35 ಸಾಮಾನ್ಯ ಕನ್ನಡ, 35 ಸಾಮಾನ್ಯ ಇಂಗ್ಲಿಷ್ ಮತ್ತು 30 ಕಂಪ್ಯೂಟರ್ ಜ್ಞಾನದಿಂದ ಬಂದಿವೆ (KEA 2023–2026 ಪತ್ರಿಕೆಗಳು).'),
            ('FDA, SDA ಸಾಮಾನ್ಯ ಕನ್ನಡದಲ್ಲಿ ಯಾವ ಟಾಪಿಕ್‌ಗಳು ಮುಖ್ಯ?', f'{n} ಹಳೆಯ ಪ್ರಶ್ನೆಗಳಲ್ಲಿ ಹೆಚ್ಚು ಕೇಳಿದವು: {lst}.'),
            ('ಸಂಧಿ ಮತ್ತು ಸಮಾಸದಿಂದ ಎಷ್ಟು ಪ್ರಶ್ನೆಗಳು ಬಂದಿವೆ?', (lambda a, b: f'ಈ {len(cols)} ಪತ್ರಿಕೆಗಳಲ್ಲಿ ಸಂಧಿಯಿಂದ {a} ಮತ್ತು ಸಮಾಸದಿಂದ {b} ಪ್ರಶ್ನೆಗಳು.')(*[len(next(t for t in T if t['id'] == k)['q']) for k in ('sandhi', 'samasa')])),
            ('ಈ ಉತ್ತರಗಳು ಅಧಿಕೃತವೇ?', 'ಹೌದು. FDA, SDA ಪ್ರಶ್ನೆಗಳ ಉತ್ತರಗಳು KEA ಅಂತಿಮ ಅಥವಾ ಪರಿಷ್ಕೃತ ಕೀ ಪ್ರಕಾರ, GPSTR 2022 ಉತ್ತರಗಳು ಶಾಲಾ ಶಿಕ್ಷಣ ಇಲಾಖೆಯ ಕೀ ಪ್ರಕಾರ. KEA ಎರಡು ಆಯ್ಕೆಗಳನ್ನು ಒಪ್ಪಿದ ಕಡೆ ಎರಡನ್ನೂ ಸರಿ ಎಂದು ತೋರಿಸಲಾಗಿದೆ.')]
    body.append('<h2 id="faq">ವಿದ್ಯಾರ್ಥಿಗಳು ಕೇಳುವ ಪ್ರಶ್ನೆಗಳು</h2>' + ''.join(f'<details class="qa" open><summary>{esc(a)}</summary><p>{esc(b)}</p></details>' for a, b in faqs)
                + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': 'kn', 'mainEntity': [
                    {'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in faqs]}, ensure_ascii=False) + '</script>')
    build.title = f'ಸಾಮಾನ್ಯ ಕನ್ನಡ ಹಳೆಯ ಪ್ರಶ್ನೆಗಳು ಉತ್ತರಗಳೊಂದಿಗೆ: KEA FDA, SDA, GPSTR ({min(yrs)}–{max(yrs)})'
    desc = (f'KEA FDA, SDA ಮತ್ತು GPSTR ಸಾಮಾನ್ಯ ಕನ್ನಡ: {n} ಹಳೆಯ ಪ್ರಶ್ನೆಗಳು ಟಾಪಿಕ್‌ವಾರು ಎಣಿಕೆಯೊಂದಿಗೆ. ಸಂಧಿ, ಸಮಾಸ, ವಿಭಕ್ತಿ, ಕ್ರಿಯಾಪದ, ಅಲಂಕಾರ, ತತ್ಸಮ–ತದ್ಭವ, ಗಾದೆ, ನುಡಿಗಟ್ಟು: ಇತ್ತೀಚಿನ {shown} ಪ್ರಶ್ನೆಗಳು ಅಧಿಕೃತ ಉತ್ತರಗಳೊಂದಿಗೆ.')
    can = f'{SITE_URL}/{REL}'
    crumbs = [('Home', SITE_URL + '/'), (conf['name'], SITE_URL + conf['pb']), ('ಸಾಮಾನ್ಯ ಕನ್ನಡ', can)]
    html = B.static_page(1, build.title, desc, can, H1, esc(lede), ''.join(body), crumbs, conf, eyebrow=f'ಕನ್ನಡ · ಅಪ್‌ಡೇಟ್ {esc(upd)}')
    html = html.replace('<html lang="en">', '<html lang="kn">', 1)
    fp = os.path.join(dist, 'site', REL); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(html)
    print(f'  General Kannada by topic: {n} questions, {len(T)} topics, {shown} shown')
    build.n = n
    return {REL: None}


build.title, build.n = '', 0


def llms_lines(B):
    return [f'- [{build.title}]({B.SITE_URL}/{REL}): General Kannada questions of the KEA FDA & SDA and GPSTR papers in Kannada ({build.n} questions), counted by grammar topic '
            '(sandhi, samasa, case, verbs, idioms, literature), with the newest questions and official answers.'] if build.title else []


def link_html(conf):
    return f'<p class="note" lang="kn"><b>ಸಾಮಾನ್ಯ ಕನ್ನಡ:</b> <a href="/{REL}" hreflang="kn">{H1}</a></p>' if conf['id'] in ('karnataka-fda-sda', 'karnataka-gpstr') else ''
