"""Free notes for the Telangana Forensic Science Laboratory (TGFSL) Computers posts, recruited by TSLPRB / TGPRB
(Anil, 21 Dec 2026: "TG foresign police...pls prepare a short and crisp material"; a student had asked for the Computer Science syllabus).

Source: src/tgfsl-notes/tgfsl-cs-en-<nn>-<slug>.json, one file per chapter, same fields as src/kfs-notes:
  {book, ch, slug, title, seo, desc, kw, body (HTML), practice: [{q, o[4], a (1-based), w}], more}
Pages: /ts-police-fsl/notes/<slug>.html and the hub /ts-police-fsl/ (exam facts, syllabus, chapter list).
"""
import glob
import json
import os

from kfs_notes import CSS

BASE = 'ts-police-fsl/'
NOTIF = 'https://www.tgprb.in/FSL_PDF/FSL%20Notification.pdf'
NAME = 'TG FSL Scientific Officer / Scientific Assistant (Computers)'


def chapters(src='src/tgfsl-notes'):
    return sorted((json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(src, '*.json'))), key=lambda c: c['ch'])


def _practice(c):
    if not c.get('practice'):
        return ''
    h = '<h2>Quick-check MCQs</h2>'
    for i, q in enumerate(c['practice'], 1):
        opts = ''.join(f'<li>{o}</li>' for o in q['o'])
        h += (f'<div class="kn-q"><b>{i}.</b> {q["q"]}<ol>{opts}</ol>'
              f'<details><summary>Show answer</summary><p><b>Answer: ({q["a"]}) {q["o"][q["a"] - 1]}</b>. {q["w"]}</p></details></div>')
    return h


CTA = ('<div class="kn-cta"><b>About the exam.</b> TSLPRB selects on 100 marks: 70 marks weightage for your academics and FSL experience, '
       'and a 30-mark written exam, one descriptive paper of one hour. Write short, pointed answers: a definition, key points, a table or diagram. '
       f'<br><a class="btn" href="/{BASE}">All TG FSL notes &amp; syllabus</a> <a class="btn" href="{NOTIF}">Official notification (PDF)</a> '
       '<a class="btn" href="/ts-police-si/">TS Police SI</a></div>')

SYLLABUS = [
    ('Unit I: General Forensic Science', ['History, principles and scope of forensic science', 'Crime scene management',
                                          'Crime scene evidence: collection, packaging, chain of custody']),
    ('Unit II: Computers', ['Computer hardware fundamentals', 'Operating systems', 'TCP/IP and internet protocols', 'Number systems and codes',
                            'Trees, hash tables and digital signatures', 'Cyber crime and digital forensics', 'Mobile phone forensics',
                            'Network forensics', 'IPv6 and RFID', 'Malware, covert channels and social engineering', 'Current computer forensic tools',
                            'Initial response and forensic duplication', 'Ethical hacking and cryptography', 'Forensic audio and video']),
]


def build(static_page, conf, dist, site_url, esc):   # conf: the TS Police SI exam (a conf with a dir, so depth = folders - 1)
    chs = chapters()
    if not chs:
        return {}
    pages = {}
    hub = site_url + '/' + BASE
    for i, c in enumerate(chs):
        url = f'{site_url}/{BASE}notes/{c["slug"]}.html'
        p = chs[i - 1] if i else None
        n = chs[i + 1] if i + 1 < len(chs) else None
        nav = ('<div class="kn-nav">' + (f'<a href="{p["slug"]}.html">← Ch {p["ch"]}: {esc(p["title"])}</a>' if p else '<span></span>')
               + '<a href="../">All chapters</a>'
               + (f'<a href="{n["slug"]}.html">Ch {n["ch"]}: {esc(n["title"])} →</a>' if n else '<span></span>') + '</div>')
        body = (CSS + f'<p class="kn-book">Free notes · {NAME} · Chapter {c["ch"]} of {len(chs)}</p>'
                + c['body'] + _practice(c) + CTA + nav)
        crumbs = [('Home', site_url + '/'), ('TG FSL (Computers)', hub), (c['title'], url)]
        pg = static_page(1, c['seo'], c['desc'], url, c['title'] + ': TG FSL Computers notes',
                         esc(f'Short notes for the TSLPRB Forensic Science Laboratory Computers posts: {c["title"]}. Definitions, tables and model answers.'),
                         body, crumbs, conf, eyebrow=f'Free notes · TG FSL Computers · Chapter {c["ch"]}')
        if c.get('kw'):
            pg = pg.replace('</head>', f'<meta name="keywords" content="{esc(c["kw"])}">\n</head>', 1)
        fp = os.path.join(dist, 'site', BASE, 'notes', c['slug'] + '.html')
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, 'w', encoding='utf-8').write(pg)
        pages[f'{BASE}notes/{c["slug"]}.html'] = None
    # the book (fslcs-en, src/notes.json): cover, free sample, how to get it (Anil, 23 Dec 2026: "pls place this exam and book live")
    book = ''
    try:
        nb = json.load(open('src/notes.json', encoding='utf-8'))
        bk = next((b for b in (nb if isinstance(nb, list) else nb.get('books', [])) if b.get('id') == 'fslcs-en'), None)
    except Exception:
        bk = None
    if bk:
        bpage = '/study-material/tg-fsl-computers-forensic-science-book.html'
        book = ('<h2>The book: Forensic Science &amp; Computers</h2><div style="display:flex;gap:16px;flex-wrap:wrap;align-items:flex-start">'
                f'<a href="{bpage}"><img src="/{esc(bk["cover"])}" alt="Cover of Forensic Science &amp; Computers" width="180" height="255" loading="lazy" style="border-radius:6px;box-shadow:0 2px 8px #0002"></a>'
                f'<div style="flex:1;min-width:220px"><p><b>{bk["pages"]} pages</b> · English · 16 chapters, the whole syllabus explained, 32 model answers for the descriptive paper and 80 practice MCQs.</p>'
                '<p>Included in the ₹149 All-in-One Pass (12 months, every book, paper and mock on the site).</p><p>'
                + (f'<a class="btn" href="{esc(bk["free"])}">⬇ Free sample chapter (PDF)</a> ' if bk.get('free') else '')
                + f'<a class="btn" href="/ts-police-si/?buy=pyq">Get the All-in-One Pass · ₹149</a> <a class="btn" href="/ts-police-si/notes/">Pass holders: download the book</a> '
                f'<a href="{bpage}">About the book →</a></p></div></div>')
    # the hub: exam facts, syllabus, chapters
    body = CSS + book + (
        '<h2>The exam in short</h2><table class="rapid"><tr><th>Item</th><th>Details</th></tr>'
        '<tr><td>Recruiting body</td><td>Telangana State Level Police Recruitment Board (TSLPRB / TGPRB)</td></tr>'
        '<tr><td>Posts (Computers)</td><td>Scientific Officer (Computers), Scientific Assistant (Computers), Laboratory Technician (Computers) in the Telangana Forensic Science Laboratory</td></tr>'
        '<tr><td>Last notification</td><td>14 November 2025 (60 posts in all); selections announced 20 March 2026. The next notification is awaited.</td></tr>'
        '<tr><td>Selection</td><td>100 marks = 70 weightage (SSC, Inter, degree, PG, M.Phil/PhD, FSL experience) + 30 written</td></tr>'
        '<tr><td>Written exam</td><td>One descriptive paper, 1 hour, 30 marks, answered with ballpoint pen</td></tr>'
        '<tr><td>Qualifying marks</td><td>40% OC/EWS, 35% BC, 30% SC/ST</td></tr></table>'
        f'<p>Source: <a href="{NOTIF}">TSLPRB FSL notification</a> and the board\'s press notes of 18 February and 20 March 2026.</p>'
        '<h2>Syllabus (Scientific Officer / Scientific Assistant, Computers)</h2>'
        + ''.join(f'<h3>{u}</h3><ul>' + ''.join(f'<li>{t}</li>' for t in ts) + '</ul>' for u, ts in SYLLABUS)
        + '<p>Laboratory Technician (Computers) has a shorter Unit II (hardware, operating systems, data science and internet basics, networking, '
          'mobile devices, cyber crimes) and a Unit III on forensic audio/video.</p>'
        '<h2>Full book for this exam</h2><p><a href="/study-material/tg-fsl-computers-forensic-science-book.html"><b>Forensic Science &amp; Computers for TG FSL (Computers)</b></a>: '
        'all 16 chapters explained in detail, with 32 model answers for the descriptive paper and 80 practice MCQs (68 pages). Included in the All-in-One Pass.</p>'
        f'<h2>Free notes: {len(chs)} chapters</h2><ol class="kn-list">'
        + ''.join(f'<li value="{c["ch"]}"><a href="notes/{c["slug"]}.html">{esc(c["title"])}</a></li>' for c in chs) + '</ol>')
    pg = static_page(0, 'TG FSL Computers Syllabus & Free Notes | TSLPRB Scientific Assistant',
                     f'TSLPRB Forensic Science Laboratory Scientific Officer / Scientific Assistant (Computers): exam pattern, full syllabus and {len(chs)} free chapter notes with model answers.',
                     hub, 'TG FSL (Computers): syllabus and free notes',
                     esc('Telangana Forensic Science Laboratory, Computers posts: the exam pattern, the official syllabus and short chapter notes for the descriptive paper.'),
                     body, [('Home', site_url + '/'), ('TG FSL (Computers)', hub)], conf)
    pg = pg.replace('</head>', '<meta name="keywords" content="tg fsl computer science syllabus, tslprb fsl scientific assistant computers, '
                    'telangana forensic science laboratory notes, tgfsl scientific officer computers syllabus, ts police fsl exam pattern, '
                    'cyber forensics notes telugu students">\n</head>', 1)
    fp = os.path.join(dist, 'site', BASE, 'index.html')
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(pg)
    pages[BASE] = None
    print(f'  TG FSL Computers notes: {len(chs)} chapter page(s)')
    return pages
