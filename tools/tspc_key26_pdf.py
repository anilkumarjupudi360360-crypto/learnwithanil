"""PDF of the Learn with Anil answer key for the TS Police Constable Preliminary Written Test, 20 Dec 2026 (booklet B, Q.B.N. 550442).

Made the same way as the SI key PDF (tools/tssi_key26_pdf.py). Free download (the same key as the public page
/ts-police-constable-answer-key-2026.html). Writes src/static/ts-police-constable-answer-key-2026-booklet-b.pdf (served at
/ts-police-constable-answer-key-2026-booklet-b.pdf); the TS Constable exam home has a tile "Answer key 2026" that links to it
(extra_tiles() in tools/build.py).
Run again whenever src/ts-police-constable/key-2026-prelims-booklet-b.json changes:  python3 tools/tspc_key26_pdf.py
Needs Playwright Chromium (as tools/booklets.py).
"""
import base64
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tspc_key26  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'src', 'static', 'ts-police-constable-answer-key-2026-booklet-b.pdf')
FONTS = os.path.join(ROOT, 'tools', 'fonts')


def b64(p):
    return base64.b64encode(open(p, 'rb').read()).decode()


def font(face, file, w):
    return f"@font-face{{font-family:'{face}';src:url(data:font/woff2;base64,{b64(os.path.join(FONTS, file))}) format('woff2');font-weight:{w}}}"


def page_html():
    d = tspc_key26.load()
    rows, m = d['key'], d['meta']
    esc = lambda s: html.escape(str(s))
    doubt = [x['q'] for x in rows if x.get('doubt')]
    logo = b64(os.path.join(ROOT, 'src', 'static', 'icon-192.png'))
    css = (font('SS3', 'source-sans-3-latin-400-normal.woff2', 400) + font('SS3', 'source-sans-3-latin-600-normal.woff2', 600)
           + font('SS3', 'source-sans-3-latin-700-normal.woff2', 700) + font('Arch', 'archivo-latin-800-normal.woff2', 800) + '''
@page{size:A4;margin:14mm 12mm 16mm}
*{box-sizing:border-box}body{font-family:SS3,sans-serif;color:#0f172a;font-size:10.5pt;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.wm{position:fixed;top:38%;left:0;right:0;text-align:center;font-family:Arch;font-size:54pt;color:#1846C7;opacity:.05;transform:rotate(-28deg);z-index:-1}
.hd{display:flex;align-items:center;gap:12px;border-bottom:3px solid #1846C7;padding-bottom:8px}
.hd img{width:46px;height:46px;border-radius:50%}.hd .t{flex:1}.hd .b{font-family:Arch;font-size:17pt;color:#1846C7;line-height:1.1}
.hd .s{font-size:10pt;color:#334155}.hd .r{text-align:right;font-size:9.5pt;color:#334155}
h1{font-family:Arch;font-size:17pt;margin:10px 0 2px;line-height:1.15}h2{font-family:Arch;font-size:13pt;color:#1846C7;margin:14px 0 6px;break-after:avoid}
.meta{display:flex;flex-wrap:wrap;gap:4px 16px;font-size:10pt;margin:4px 0 8px}.meta b{color:#1846C7}
.box{border:1.5px solid #1846C7;border-radius:8px;padding:8px 11px;font-size:9.8pt;background:#f5f8ff}.box p{margin:2px 0}
.grid{display:grid;grid-template-columns:repeat(10,1fr);border-top:1px solid #94a3b8;border-left:1px solid #94a3b8;margin-top:6px;break-inside:avoid}
.grid div{border-right:1px solid #94a3b8;border-bottom:1px solid #94a3b8;text-align:center;padding:1px 0;font-size:10pt;line-height:1.05}
.grid div span{display:block;font-size:7pt;color:#475569}.grid div b{font-size:11pt}.grid div.dq{background:#fff3e0}
.leg{font-size:9pt;color:#475569;margin:4px 0 0}
.part{break-inside:auto}.qa{display:grid;grid-template-columns:32px 1fr;gap:0 6px;padding:4px 0;border-bottom:1px solid #e2e8f0;break-inside:avoid}
.qa .n{font-weight:700;color:#1846C7}.qa .c{font-weight:600}.qa .a{font-weight:700}.qa .w{color:#334155;font-size:9.6pt}.qa .d{color:#9a3412;font-size:9.4pt}
.end{margin-top:12px;border-top:2px solid #1846C7;padding-top:8px;font-size:9.8pt}
''')
    cells = ''.join(f'<div{" class=dq" if x.get("doubt") else ""}><span>Q{x["q"]}{" *" if x.get("doubt") else ""}</span><b>{x["a"]}</b></div>' for x in rows)
    parts = ''
    for lo, hi, name in tspc_key26.PARTS:
        parts += f'<div class="part"><h2>Q{lo}–{hi} · {esc(name)}</h2>' + ''.join(
            f'<div class="qa"><span class="n">Q{x["q"]}</span><div><span class="c">{esc(x["cue"])}</span><br>'
            f'<span class="a">Answer: ({x["a"]}) {esc(x["ans"])}</span><br><span class="w">{esc(x["why"])}</span>'
            + (f'<br><span class="d">* Debatable: {esc(x["doubt"])}</span>' if x.get('doubt') else '') + '</div></div>'
            for x in rows if lo <= x['q'] <= hi) + '</div>'
    body = (f'<div class="wm">learnwithanil.in</div>'
            f'<div class="hd"><img src="data:image/png;base64,{logo}" alt=""><div class="t"><div class="b">Learn with Anil</div>'
            '<div class="s">Previous papers, mock tests and answer keys for every government exam</div></div>'
            '<div class="r">learnwithanil.in<br>+91 94947 92739</div></div>'
            '<h1>TS Police Constable Preliminary Written Test 2026: Answer Key</h1>'
            '<div class="meta"><span><b>Exam:</b> 20 December 2026, 10 am – 1 pm (TGPRB)</span><span><b>Booklet:</b> B</span><span><b>Q.B.N.:</b> 550442</span>'
            '<span><b>Questions:</b> 200 · 200 marks · −0.2 per wrong answer</span></div>'
            '<div class="box"><p><b>This is the Learn with Anil key, not TGPRB\'s.</b> Worked out by Jupudi Anil Kumar (Learn with Anil) on the exam day from the booklet B question paper; '
            'every calculation was done again and the 2026 current-affairs answers were checked against news reports and official releases. '
            'TGPRB\'s preliminary key may differ, and TGPRB may delete a question or accept two answers.</p>'
            f'<p><b>Debatable questions (*):</b> {", ".join(map(str, doubt))}. The reason is given under each one.</p>'
            '<p><b>Booklet A, C or D?</b> The questions are the same in a different order: find each question by its first words below and check the answer text, not only the option number.</p>'
            '<p><b>Check your marks in every institute key:</b> learnwithanil.in/ts-police-constable-key-2026-marks-checker.html</p></div>'
            '<h2>Answer key at a glance (booklet B)</h2>' f'<div class="grid">{cells}</div>'
            '<p class="leg">Shaded cells marked * are debatable. Qualifying marks: 60 (OC, EWS), 50 (BC), 40 (SC, ST, Ex-Servicemen, Home Guards) out of 200.</p>'
            '<h2 style="margin-top:16px">Question-wise answers with reasons</h2>' + parts +
            '<div class="end"><b>Learn with Anil</b> · learnwithanil.in · Every previous TS Police Constable and SI paper with answers, the Mission Khaki mock tests and '
            'subject-wise tests are on learnwithanil.in. Questions or doubts: +91 94947 92739 (WhatsApp).</div>')
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>TS Police Constable 2026 Answer Key (Booklet B) – Learn with Anil</title><style>{css}</style></head><body>{body}</body></html>'


def main():
    from playwright.sync_api import sync_playwright
    foot = ('<div style="width:100%;font-family:sans-serif;font-size:8px;color:#475569;padding:0 12mm;display:flex;justify-content:space-between">'
            '<span>Learn with Anil · learnwithanil.in · TS Police Constable 2026 answer key (booklet B)</span>'
            '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.set_content(page_html(), wait_until='load')
        pg.pdf(path=OUT, format='A4', print_background=True, display_header_footer=True, header_template='<div></div>',
               footer_template=foot, margin={'top': '14mm', 'bottom': '16mm', 'left': '12mm', 'right': '12mm'})
        b.close()
    print('wrote', OUT, os.path.getsize(OUT) // 1024, 'KB')


if __name__ == '__main__':
    main()
