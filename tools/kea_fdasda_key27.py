"""PREPARED, NOT WIRED (24 Dec 2026, Task C "up to 2 days before"): Learn with Anil's provisional answer key for the KEA FDA/SDA
(Group-C) competitive exam of January 2027 (KEA notifications ED/KEA/14-17/Recruitment/2026 of 29 October 2026).

Schedule (KEA notifications; Kannada test revised by KEA's notice of 11 December 2026):
  Kannada language test (qualifying, no key here)  Sat 2 Jan 2027, 3-5 pm
  FDA-level, Kalyana Karnataka (No. 15)             Sat 9 Jan 2027   Paper-1 10.30 am-12.30 pm, Paper-2 2.30-4.30 pm   <- first key
  FDA-level, rest of Karnataka (No. 14)             Sun 10 Jan 2027  same timings
  SDA-level, Kalyana Karnataka (No. 17)             Sat 16 Jan 2027  same timings
  SDA-level, rest of Karnataka (No. 16)             Sun 17 Jan 2027  same timings
Each paper: 100 questions, 100 marks, 2 hours, OMR; a quarter mark cut for a wrong answer, and for a blank unless its fifth circle
("not attempted") is shaded. KEA prints several versions (A1, A2, ... D4); the questions are the same in a different order.

Copied from tools/epfo_key26.py, with one change: there are two papers a day, so the data file and PARTS are chosen by PAPER below
(key_html(paper), brand_hero(h1, lede, paper)). NOT imported by build.py: no page, tile or PDF exists, and none may say "answer key"
until the key is worked out on exam day and Anil says "pls publish/upload".
Data: src/karnataka-fda-sda/key-2027-fda-kk-paper-1-a1.json and key-2027-fda-kk-paper-2-a1.json (meta filled, key [] empty).
Row format as the EPFO key, with a = option number 1-4 as KEA prints it. For 10, 16 and 17 January copy the two files and change meta.
KEA posts its own provisional key one to three days after each exam (FDA RPC 11 Jan 2026 -> 12 Jan; SDA RPC 25 Jan 2026 -> 27 Jan;
SDA KK 22 Feb 2026 -> 23 Feb; VAO 4 Oct 2026 -> by 7 Oct) and a revised key 5-8 days after. Compare and annotate then.
"""
import html
import json
import os

import telegram_channels

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'karnataka-fda-sda', 'key-2027-fda-kk-paper-1-a1.json')
PDF = 'kea-fda-kk-answer-key-2027-paper-1-a1.pdf'
CALC_ID = 'sckea'

# Section ranges from KEA's own 2026 booklets (src/karnataka-fda-sda/kea-fda-2026-paper-2.txt and kea-sda-2026-paper-2.txt: Kannada 1-35,
# English 36-70, Computer 71-100). Paper-1 General Knowledge is mixed in KEA's order, so it is shown in four blocks of 25.
PARTS = [(1, 25, 'General Knowledge (1)'), (26, 50, 'General Knowledge (2)'), (51, 75, 'General Knowledge (3)'), (76, 100, 'General Knowledge (4)')]
PARTS2 = [(1, 35, 'General Kannada'), (36, 70, 'General English'), (71, 100, 'Computer Knowledge')]
ROOT_SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'karnataka-fda-sda')
PAPER = {1: dict(src=SRC, parts=PARTS, pdf=PDF),
         2: dict(src=os.path.join(ROOT_SRC, 'key-2027-fda-kk-paper-2-a1.json'), parts=PARTS2, pdf='kea-fda-kk-answer-key-2027-paper-2-a1.pdf')}
NQ, MARK, NEG = 100, 1.0, 0.25   # per paper (KEA notifications of 29 October 2026, as on the site's notification page)
MIN_PCT = 35                     # "at least 35% in the competitive exam" (same source). Whether KEA applies it per paper or on the 200-mark total: check the notification.


def esc(s):
    return html.escape(str(s), quote=True)


def load(paper=1):
    return json.load(open(PAPER[paper]['src'], encoding='utf-8'))


def key_html(paper=1):
    """Key block for one paper (1 = General Knowledge, 2 = Kannada, English & Computer). Anchors are akq<paper>x<q>, so both papers can sit on one page."""
    d = load(paper)
    rows = d['key']
    doubt = [x['q'] for x in rows if x.get('doubt')]
    css = ('<style>.akg{display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));gap:6px;margin:10px 0 6px;font-variant-numeric:tabular-nums}'
           '.akg a{display:block;border:1px solid var(--line);border-radius:8px;padding:5px 4px;text-align:center;text-decoration:none;color:inherit;background:var(--surface)}'
           '.akg a span{display:block;font-size:12px;opacity:.75}.akg a b{font-size:18px}.akg a.dq{border-color:#d97706;background:#fff7ed}'
           '.akp{border:1px solid var(--line);border-radius:12px;margin:8px 0;background:var(--surface)}.akp>summary{font-weight:700;cursor:pointer;padding:10px 14px}'
           '.akr{padding:8px 14px;border-top:1px solid var(--line);margin:0}.akr .an{font-weight:700}.akr .wy{display:block;font-size:14px;opacity:.85;margin-top:2px}'
           '.akr .dn{display:block;font-size:14px;color:#92400e;margin-top:2px}.akbox{border:2px solid #1846C7;border-radius:12px;padding:12px 16px;margin:10px 0}</style>')
    m = d['meta']
    intro = ('<div class="akbox"><p style="margin:0 0 6px"><b>' + esc(f'{m["paper_label"]} · {m["series_label"]} · 100 questions · 100 marks.') + '</b> Worked out by Jupudi Anil Kumar (Learn with Anil) '
             f'on {esc(m["prepared"])}, the exam day, from the ' + esc(m['series_label']) + ' question paper. ' + 'Every calculation was done again and the current-affairs answers were checked against Karnataka and Union government releases and news reports. Marking: 1 mark for a right answer, a quarter mark cut for a wrong one, and a quarter mark cut for a blank unless its fifth circle was shaded.' + '</p>'
             f'<p style="margin:0 0 6px">This is <b>' + "our provisional key, not KEA's" + '</b>. ' + esc(m['official_key_note']) + ' '
             f'{len(doubt)} questions marked ⚑ ({", ".join(map(str, doubt)) or "none"}) are debatable; the note under each says why.</p>'
             '<p style="margin:0">' + 'Wrote another version (A2, B1, C3 …)? The questions are the same but in a different order. Find each question by its first words in the lists below and check the answer text, not only the option number.' + '</p>'
             '<p style="margin:10px 0 0"><a href="#' + CALC_ID + '" style="display:inline-block;background:#1846C7;color:#fff;border-radius:999px;padding:10px 18px;font-weight:700;text-decoration:none">'
             'Work out your marks →</a> '
             '<a href="/' + PAPER[paper]['pdf'] + '" download style="display:inline-block;margin-top:6px;border:2px solid #1846C7;color:#1846C7;border-radius:999px;padding:8px 16px;font-weight:700;text-decoration:none">'
             '⬇ Download this key as PDF</a></p></div>')
    DQ = ' class="dq"'
    grid = '<div class="akg" role="list" aria-label="Answer key, ' + esc(m['paper_label']) + ', version ' + esc(m['series']) + '">' + ''.join(
        f'<a role="listitem" href="#akq{paper}x{x["q"]}"{DQ if x.get("doubt") else ""}><span>Q{x["q"]}{" ⚑" if x.get("doubt") else ""}</span><b>{x["a"]}</b></a>'
        for x in rows) + '</div>'
    parts = []
    for i, (lo, hi, name) in enumerate(PAPER[paper]['parts']):
        items = ''.join(
            f'<p class="akr" id="akq{paper}x{x["q"]}"><b>Q{x["q"]}.</b> {esc(x["cue"])}<br>'
            f'<span class="an">Answer: ({x["a"]}) {esc(x["ans"])}</span>'
            f'<span class="wy">{esc(x["why"])}</span>'
            + (f'<span class="dn">⚑ {esc(x["doubt"])}</span>' if x.get('doubt') else '') + '</p>'
            for x in rows if lo <= x['q'] <= hi)
        parts.append(f'<details class="akp"{" open" if i == 0 else ""}><summary>Q{lo}–{hi} · {esc(name)}</summary>{items}</details>')
    script = ('<script>(function(){function o(){var h=location.hash;if(!/^#akq\\d+x\\d+$/.test(h))return;var e=document.querySelector(h);'
              'if(!e)return;var p=e.closest("details");if(p)p.open=true;e.scrollIntoView({block:"center"})}'
              'window.addEventListener("hashchange",o);o()})();</script>')
    return (css + intro + grid + '<p class="note">Tap a number to see the question, the answer text and the reason.</p>'
            + '<h3>Question-wise answers with reasons</h3>' + ''.join(parts) + script)


def counts(paper=1):
    from collections import Counter
    return Counter(x['a'] for x in load(paper)['key'])


if __name__ == '__main__':
    print(len(key_html(1)), counts(1), len(key_html(2)), counts(2))


def brand_hero(h1, lede_html, paper=1):
    """Branded top of /kea-fda-sda-answer-key-2027.html (as the EPFO and police key pages): replaces the plain h1 + lede of static_page()
    (notif_page passes NOTIFS[rel]['hero'] through). Keeps the same h1 text for search. NOT WIRED: build.py does not import this module yet."""
    d = load(paper)
    rows, m = d['key'], d['meta']
    nd = sum(1 for x in rows if x.get('doubt'))
    css = ('<style>.lwah{position:relative;overflow:hidden;border-radius:18px;margin:6px 0 16px;color:#fff;'
           'background:radial-gradient(circle at 92% 8%,rgba(251,191,36,.35),transparent 38%),linear-gradient(135deg,#0b1f5c 0%,#1846C7 58%,#2f6bff 100%);'
           'box-shadow:0 10px 30px rgba(24,70,199,.25)}'
           '.lwah:before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.08) 1px,transparent 1px);background-size:18px 18px;pointer-events:none}'
           '.lwah-in{position:relative;padding:18px 22px 20px}'
           '.lwah-top{display:flex;align-items:center;gap:10px;flex-wrap:wrap}'
           '.lwah-la{width:40px;height:40px;border-radius:50%;background:#fff;color:#1846C7;display:grid;place-items:center;font-family:Archivo,sans-serif;font-weight:800;font-size:16px;box-shadow:inset 0 0 0 3px rgba(24,70,199,.25)}'
           '.lwah-br{font-family:Archivo,sans-serif;font-weight:800;font-size:19px;letter-spacing:.2px}'
           '.lwah-chip{margin-left:auto;border:1px solid rgba(255,255,255,.45);border-radius:999px;padding:4px 12px;font-size:13px;font-weight:700;background:rgba(255,255,255,.1)}'
           '.lwah-main{display:grid;grid-template-columns:1fr 230px;gap:22px;align-items:center;margin-top:14px}'
           '.lwah-kick{display:inline-block;background:#fbbf24;color:#3b2300;border-radius:6px;padding:3px 9px;font-size:12.5px;font-weight:800;letter-spacing:.4px;text-transform:uppercase}'
           '.lwah h1{color:#fff;font-size:clamp(26px,4.4vw,40px);line-height:1.1;margin:10px 0 8px;max-width:none;text-wrap:wrap}'
           '.lwah .lede{color:rgba(255,255,255,.9);margin:0 0 12px;font-size:15.5px;max-width:none}'
           '.lwah-st{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}.lwah-st span{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.25);border-radius:10px;padding:6px 10px;font-size:13.5px;font-weight:600}'
           '.lwah-st b{font-family:Archivo,sans-serif;font-size:17px;margin-right:4px}'
           '.lwah-ac{display:flex;flex-wrap:wrap;gap:10px}.lwah-ac a{border-radius:999px;padding:11px 18px;font-weight:800;text-decoration:none;font-size:15px}'
           '.lwah-ac .tg{background:#229ED9;color:#fff}.lwah-ac .wac{background:#25D366;color:#073b2c}.lwah-ac .p{background:#fbbf24;color:#2b1a00}.lwah-ac .s{background:#fff;color:#1846C7}.lwah-ac .t{color:#fff;box-shadow:inset 0 0 0 2px rgba(255,255,255,.6)}'
           '.lwah-who{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.25);border-radius:16px;padding:14px;text-align:center}'
           '.lwah-who img{width:120px;height:120px;border-radius:50%;object-fit:cover;border:4px solid #fbbf24;display:block;margin:0 auto 8px}'
           '.lwah-who b{display:block;font-size:16px}.lwah-who span{display:block;font-size:13px;opacity:.88;line-height:1.35}'
           '.lwah-who a{display:inline-block;margin-top:8px;background:#22c55e;color:#fff;border-radius:999px;padding:6px 12px;font-weight:700;font-size:13px;text-decoration:none}'
           '@media(max-width:720px){.lwah-main{grid-template-columns:1fr}.lwah-who{display:flex;gap:12px;align-items:center;text-align:left}'
           '.lwah-who img{width:64px;height:64px;margin:0;border-width:3px}.lwah-who a{margin-top:4px}.lwah-chip{margin-left:0}.lwah-in{padding:16px}}</style>')
    return (css + '<section class="lwah" aria-label="Learn with Anil answer key"><div class="lwah-in">'
            '<div class="lwah-top"><span class="lwah-la" aria-hidden="true">LA</span><span class="lwah-br">Learn with Anil</span>'
            '<span class="lwah-chip">Exam held · ' + esc(m['date_short']) + '</span></div>'
            '<div class="lwah-main"><div>'
            '<span class="lwah-kick">KEA · ' + esc(m['level']) + ' · ' + esc(m['paper_label'].split(':')[0]) + ' · ' + esc(m['series']) + '</span>'
            f'<h1>{h1}</h1><p class="lede">{lede_html}</p>'
            '<div class="lwah-st"><span><b>' + str(len(rows)) + '</b>answers with reasons</span>' f'<span><b>{nd}</b>debatable, flagged</span><span><b>Free</b>PDF download</span></div>'
            '<div class="lwah-ac"><a class="p" href="/' + PAPER[paper]['pdf'] + '" download>⬇ Download PDF</a>'
            '<a class="s" href="#sckea">Work out my marks →</a>'
            '<a class="t" href="#akq' + str(paper) + 'x1">See the answers</a>'
            + (f'<a class="wac" href="{telegram_channels.wa_for("karnataka-fda-sda")}" rel="noopener">📢 Follow our WhatsApp channel</a>'
               if telegram_channels.wa_for("karnataka-fda-sda") else
               f'<a class="tg" href="{telegram_channels.url_for("karnataka-fda-sda")}" rel="noopener">✈ Join our Telegram</a>')
            + '</div></div>'
            '<div class="lwah-who"><img src="/anil.jpg" alt="Jupudi Anil Kumar" width="120" height="120"><div>'
            '<b>Key by Jupudi Anil Kumar</b><span>Faculty &amp; mentor · Founder, Learn with Anil</span>'
            '<a href="https://wa.me/919494792739?text=' + 'Doubt%20on%20the%20KEA%20FDA%20SDA%202027%20answer%20key' + '" rel="nofollow">💬 Doubt? WhatsApp</a></div></div>'
            '</div></div></section>')


def score_calc():
    """Score calculator for one KEA paper: 1 mark a question, a quarter cut for a wrong answer and for a blank without the fifth circle."""
    return ('<div class="calc" id="sckea" style="border:1px solid #d0d7e2;border-radius:12px;padding:14px 16px;margin:10px 0 14px">'
            '<p style="margin:0 0 10px">Count with the key, paper by paper (100 questions each): right answers, wrong answers, and questions you left blank '
            '<b>without</b> shading the fifth circle. Each right answer gets 1 mark; each wrong answer and each such blank loses a quarter mark. '
            'A blank with the fifth circle shaded gets 0.</p>'
            '<div style="display:flex;flex-wrap:wrap;gap:10px 16px;align-items:flex-end">'
            '<label style="display:flex;flex-direction:column;font-weight:600">Right<input type="number" min="0" max="100" inputmode="numeric" style="width:110px;padding:8px;font-size:16px"></label>'
            '<label style="display:flex;flex-direction:column;font-weight:600">Wrong<input type="number" min="0" max="100" inputmode="numeric" style="width:110px;padding:8px;font-size:16px"></label>'
            '<label style="display:flex;flex-direction:column;font-weight:600">Blank, 5th circle not shaded<input type="number" min="0" max="100" inputmode="numeric" style="width:110px;padding:8px;font-size:16px"></label></div>'
            '<p class="out" aria-live="polite" style="margin:12px 0 0;font-weight:700"></p>'
            f'<p style="margin:8px 0 0;font-size:14px">You need at least {MIN_PCT}% in the competitive exam (KEA notifications of 29 October 2026). '
            'Selection is on the total marks of Paper-1 and Paper-2.</p></div>'
            '<script>(function(){var b=document.getElementById("sckea"),i=b.querySelectorAll("input"),o=b.querySelector(".out");'
            'function f(){var R=+i[0].value||0,W=+i[1].value||0,U=+i[2].value||0;if(!i[0].value&&!i[1].value&&!i[2].value){o.textContent="";return}'
            'if(R+W+U>100||R<0||W<0||U<0){o.textContent="Right + wrong + blank cannot be more than 100.";return}'
            'var s=Math.round((R-(W+U)*0.25)*100)/100;o.textContent="This paper: "+s+" / 100. Add your other paper for the total out of 200."}'
            'i.forEach(function(x){x.addEventListener("input",f)})})();</script>')
