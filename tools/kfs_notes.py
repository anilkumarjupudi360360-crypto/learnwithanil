"""Free chapter notes for KEA FDA & SDA, made from the three Learn with Anil books
(Anil, 9 Dec 2026: "for FDA & SDA exam...we have made some material.....pls copy that material and publish that material in our site").

Source: src/kfs-notes/<book>-<nn>-<slug>.json, one file per chapter:
  {book, ch, slug, title, seo, desc, kw, body (HTML), practice: [{q, o[4], a (1-based), w}], more (practice MCQs left in the book)}
Pages: /karnataka-fda-sda/notes/<slug>.html and the list /karnataka-fda-sda/notes/free/.
The notes are free; the book (PDF) keeps all practice MCQs, so each page shows a few and links to the book.
"""
import glob
import json
import os

BOOKS = {
    'kahis-en': dict(name='Karnataka History, Culture & Geography', paper='Paper-1 General Knowledge',
                     page='/study-material/karnataka-history-culture-geography-kea-fda-sda-book.html',
                     sample='/LearnWithAnil-Karnataka-History-Culture-Geography-KEA-FDA-SDA-Free-Sample.pdf'),
    # Anil, 21 Dec 2026: "history and karnataka geography...fda/ sda exam...transalte them to kannada and upload them"
    'kahis-kn': dict(name='ಕರ್ನಾಟಕದ ಇತಿಹಾಸ, ಸಂಸ್ಕೃತಿ ಮತ್ತು ಭೂಗೋಳ', paper='ಪತ್ರಿಕೆ-1 ಸಾಮಾನ್ಯ ಜ್ಞಾನ', lang='kn',
                     page='/study-material/karnataka-history-culture-geography-kea-fda-sda-book.html',
                     sample='/LearnWithAnil-Karnataka-History-Culture-Geography-KEA-FDA-SDA-Free-Sample.pdf'),
    'kaeco-en': dict(name='Karnataka Economy, Co-operation, Panchayat Raj & Rural Development', paper='Paper-1 General Knowledge',
                     page='/study-material/karnataka-economy-panchayat-raj-kea-fda-sda-book.html',
                     sample='/LearnWithAnil-Karnataka-Economy-KEA-FDA-SDA-Free-Sample.pdf'),
    'kacomp-en': dict(name='Computer Knowledge', paper='Paper-2 Computer Knowledge',
                      page='/study-material/computer-knowledge-kea-fda-sda-paper-2-book.html',
                      sample='/LearnWithAnil-Computer-Knowledge-KEA-FDA-SDA-Free-Sample.pdf'),
}
ORDER = ['kahis-en', 'kahis-kn', 'kaeco-en', 'kacomp-en']
L = {   # page text by language
    'en': dict(practice='Practice questions', show='Show answer', ans='Answer', all='All free FDA/SDA notes', free='Free notes', ch='Ch',
               chapter='Chapter', from_book='From the book', fda='for KEA FDA &amp; SDA', title_sfx=': notes for KEA FDA & SDA',
               lede='Free notes for KEA FDA & SDA {paper}: {title}. Tables, quick revision and practice questions.', eyebrow='Free notes · {name} · Chapter {ch}',
               other='ಈ ಅಧ್ಯಾಯವನ್ನು ಕನ್ನಡದಲ್ಲಿ ಓದಿ →'),
    'kn': dict(practice='ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು', show='ಉತ್ತರ ನೋಡಿ', ans='ಉತ್ತರ', all='ಎಲ್ಲಾ ಉಚಿತ FDA/SDA ನೋಟ್ಸ್', free='ಉಚಿತ ನೋಟ್ಸ್', ch='ಅಧ್ಯಾಯ',
               chapter='ಅಧ್ಯಾಯ', from_book='ಪುಸ್ತಕದಿಂದ', fda='(KEA FDA &amp; SDA)', title_sfx=': KEA FDA & SDA ಕನ್ನಡ ನೋಟ್ಸ್',
               lede='KEA FDA & SDA {paper} – ಉಚಿತ ಕನ್ನಡ ನೋಟ್ಸ್: {title}. ಕೋಷ್ಟಕಗಳು, ತ್ವರಿತ ಪುನರಾವರ್ತನೆ ಮತ್ತು ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು.',
               eyebrow='ಉಚಿತ ಕನ್ನಡ ನೋಟ್ಸ್ · {name} · ಅಧ್ಯಾಯ {ch}', other='Read this chapter in English →'),
}


def lang(c):
    return BOOKS[c['book']].get('lang', 'en')
CSS = ('<style>.kn-book{font-size:15px;color:var(--muted,#55627C);margin:0 0 14px}'
       '.kn-q{border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:10px 0;background:var(--surface)}'
       '.kn-q ol{margin:8px 0 6px 22px;padding:0}.kn-q details{margin-top:6px}.kn-q summary{cursor:pointer;font-weight:600;color:var(--accent,#1d4ed8)}'
       '.kn-cta{border:2px solid var(--accent,#1d4ed8);border-radius:14px;padding:14px 16px;margin:18px 0;background:var(--accent-soft,#eef2ff)}'
       '.kn-cta a.btn{display:inline-block;margin:6px 8px 0 0}.kn-nav{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:20px 0}'
       'table.rapid details summary{cursor:pointer;color:var(--accent,#1d4ed8)}.kn-list li{margin:6px 0}'
       '.kn-fig{margin:16px 0;border-radius:14px;overflow:hidden;background:var(--surface,#fff);border:1px solid var(--line,#e5e7eb);box-shadow:0 2px 10px rgba(0,0,0,.06)}'
       '.kn-fig img{display:block;width:100%;height:auto;max-height:440px;object-fit:cover}.kn-fig figcaption{padding:9px 12px;font-size:14.5px;line-height:1.45}'
       '.kn-fig .kn-cr{display:block;font-size:11.5px;color:var(--muted,#6b7280);margin-top:3px}.kn-fig .kn-cr a{color:inherit}'
       '.kn-svg{background:transparent;border:0;box-shadow:none}.kn-svg svg{display:block}.kn-svg figcaption{text-align:center;color:var(--muted,#6b7280)}'
       '.kn-figs{display:grid;grid-template-columns:1fr 1fr;gap:12px}.kn-figs .kn-fig{margin:6px 0}.kn-figs .kn-fig img{height:240px}'
       '@media(max-width:640px){.kn-figs{grid-template-columns:1fr}.kn-figs .kn-fig img{height:auto}}</style>')


def chapters(src='src/kfs-notes'):
    out = [json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(src, '*.json')))]
    return sorted(out, key=lambda c: (ORDER.index(c['book']), c['ch']))


def _practice(c, esc):
    if not c.get('practice'):
        return ''
    t = L[lang(c)]
    h = f'<h2>{t["practice"]}</h2>'
    for i, q in enumerate(c['practice'], 1):
        opts = ''.join(f'<li>{o}</li>' for o in q['o'])
        h += (f'<div class="kn-q"><b>{i}.</b> {q["q"]}<ol>{opts}</ol>'
              f'<details><summary>{t["show"]}</summary><p><b>{t["ans"]}: ({q["a"]}) {q["o"][q["a"] - 1]}</b>. {q["w"]}</p></details></div>')
    return h


def _cta(c):
    b = BOOKS[c['book']]
    more = c.get('more', 0)
    if lang(c) == 'kn':
        return ('<div class="kn-cta"><b>ಪೂರ್ಣ ಅಧ್ಯಾಯ ಮತ್ತು ಎಲ್ಲಾ ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು ಬೇಕೇ?</b> '
                + (f'ಈ ಅಧ್ಯಾಯದ ಇನ್ನೂ {more} ಅಭ್ಯಾಸ ಪ್ರಶ್ನೆಗಳು ಉತ್ತರಗಳೊಂದಿಗೆ ಪುಸ್ತಕದಲ್ಲಿವೆ. ' if more else '')
                + 'ಈ ನೋಟ್ಸ್ Learn with Anil ಪುಸ್ತಕ <b>Karnataka History, Culture &amp; Geography for KEA FDA &amp; SDA</b> (ಪತ್ರಿಕೆ-1) ಇದರ ಕನ್ನಡ ಅನುವಾದ. '
                'ಪುಸ್ತಕದಲ್ಲಿ ಈ ವಿಷಯಗಳ ಎಲ್ಲಾ KEA 2026 ಪ್ರಶ್ನೆಗಳು ಅಧಿಕೃತ ಉತ್ತರಗಳೊಂದಿಗೆ ಇವೆ.<br>'
                f'<a class="btn" href="{b["page"]}">ಪುಸ್ತಕ ನೋಡಿ</a> <a class="btn" href="{b["sample"]}">ಉಚಿತ ಮಾದರಿ PDF</a> '
                '<a class="btn" href="/karnataka-fda-sda/practice/">KEA ಪ್ರಶ್ನೆಗಳ ಅಭ್ಯಾಸ</a> <a class="btn" href="/karnataka-fda-sda/mocks/">ವಿಜಯ FDA-SDA ಮಾಕ್ ಟೆಸ್ಟ್‌ಗಳು</a></div>')
    return (f'<div class="kn-cta"><b>Want the full chapter with all its practice questions?</b> '
            + (f'{more} more practice MCQs on this chapter, with answers, are in the book. ' if more else '')
            + f'These notes come from the Learn with Anil book <b>{b["name"]} for KEA FDA &amp; SDA</b> ({b["paper"]}), which also has every KEA 2026 question '
            'on these topics with the official answer.<br>'
            f'<a class="btn" href="{b["page"]}">See the book</a> <a class="btn" href="{b["sample"]}">Free sample PDF</a> '
            '<a class="btn" href="/karnataka-fda-sda/practice/">Practise KEA questions</a> <a class="btn" href="/karnataka-fda-sda/mocks/">Vijaya FDA-SDA mock tests</a></div>')


def build(static_page, conf, dist, site_url, esc):
    chs = chapters()
    if not chs:
        return {}
    pages = {}
    base = 'karnataka-fda-sda/notes/'
    lst_url = site_url + '/' + base + 'free/'
    by_en = {c['en_slug']: c for c in chs if c.get('en_slug')}   # Kannada chapter of each English one
    by_slug = {c['slug']: c for c in chs}
    for i, c in enumerate(chs):
        b = BOOKS[c['book']]
        t = L[lang(c)]
        url = site_url + '/' + base + c['slug'] + '.html'
        twin = by_slug.get(c['en_slug']) if c.get('en_slug') else by_en.get(c['slug'])
        prev_c = chs[i - 1] if i > 0 and chs[i - 1]['book'] == c['book'] else None
        next_c = chs[i + 1] if i + 1 < len(chs) and chs[i + 1]['book'] == c['book'] else None
        nav = ('<div class="kn-nav">'
               + (f'<a href="{prev_c["slug"]}.html">← {t["ch"]} {prev_c["ch"]}: {esc(prev_c["title"])}</a>' if prev_c else '<span></span>')
               + f'<a href="free/">{t["all"]}</a>'
               + (f'<a href="{next_c["slug"]}.html">{t["ch"]} {next_c["ch"]}: {esc(next_c["title"])} →</a>' if next_c else '<span></span>') + '</div>')
        other = (f' · <a href="{twin["slug"]}.html" lang="{lang(twin)}"><b>{t["other"]}</b></a>' if twin else '')
        body = (CSS + f'<p class="kn-book">{t["from_book"]} <a href="{b["page"]}">{b["name"]} {t["fda"]}</a> · {t["chapter"]} {c["ch"]} · {b["paper"]}{other}</p>'
                + c['body'] + _practice(c, esc) + _cta(c) + nav)
        crumbs = [('Home', site_url + '/'), ('KEA FDA & SDA', site_url + '/karnataka-fda-sda/'),
                  (t['free'], lst_url), (c['title'], url)]
        lede = esc(t['lede'].format(paper=b['paper'], title=c['title']))
        pg = static_page(1, c['seo'], c['desc'], url, c['title'] + t['title_sfx'], lede, body, crumbs, conf,
                         eyebrow=t['eyebrow'].format(name=esc(b['name']), ch=c['ch']))
        if c.get('kw'):
            pg = pg.replace('</head>', f'<meta name="keywords" content="{esc(c["kw"])}">\n</head>', 1)
        if twin:   # each language version points to the other
            pg = pg.replace('</head>', f'<link rel="alternate" hreflang="{lang(c)}" href="{url}">\n'
                            f'<link rel="alternate" hreflang="{lang(twin)}" href="{site_url}/{base}{twin["slug"]}.html">\n</head>', 1)
        if lang(c) != 'en':
            pg = pg.replace('<html lang="en">', f'<html lang="{lang(c)}">', 1)
        fp = os.path.join(dist, 'site', base + c['slug'] + '.html')
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, 'w', encoding='utf-8').write(pg)
        pages[base + c['slug'] + '.html'] = None
    # the list of all chapters
    body = CSS
    for bk in ORDER:
        cs = [c for c in chs if c['book'] == bk]
        if not cs:
            continue
        b = BOOKS[bk]
        body += (f'<h2{" lang=" + chr(34) + b["lang"] + chr(34) if b.get("lang") else ""}>{b["name"]} <small>({b["paper"]}{" · ಕನ್ನಡದಲ್ಲಿ" if b.get("lang") == "kn" else ""})</small></h2><ol class="kn-list">'
                 + ''.join(f'<li value="{c["ch"]}"><a href="../{c["slug"]}.html">{esc(c["title"])}</a></li>' for c in cs) + '</ol>')
    body += ('<div class="kn-cta"><b>The full books</b> have every chapter with all practice MCQs and every KEA 2026 question with the official answer: '
             + ' · '.join(f'<a href="{BOOKS[k]["page"]}">{BOOKS[k]["name"]}</a>' for k in ORDER if not BOOKS[k].get('lang')) + '.</div>')
    crumbs = [('Home', site_url + '/'), ('KEA FDA & SDA', site_url + '/karnataka-fda-sda/'), ('Free notes', lst_url)]
    pg = static_page(2, 'KEA FDA SDA Free Notes 2026: Karnataka GK & Computer Knowledge',
                     f'Free chapter-wise notes for KEA FDA & SDA 2026: {len([c for c in chs if lang(c) == "en"])} chapters of Karnataka history, culture, geography, economy, Panchayat Raj and computer knowledge, with tables, quick revision and practice MCQs; Karnataka history and geography also in Kannada.',
                     lst_url, 'KEA FDA & SDA free notes', esc('Chapter-wise notes from the Learn with Anil FDA/SDA books, free to read.'), body, crumbs, conf)
    fp = os.path.join(dist, 'site', base + 'free', 'index.html')
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(pg)
    pages[base + 'free/'] = None
    print(f'  KEA FDA & SDA free notes: {len(chs)} chapter page(s) ({len([c for c in chs if lang(c) == "kn"])} in Kannada)')
    return pages
