"""PREPARED, NOT WIRED (24 Dec 2026, Task C "up to 2 days before"): Learn with Anil's provisional answer key for TNPSC Group 4
(Combined Civil Services Examination-IV, Notification No. 11/2026 of 6 October 2026), Sunday 10 January 2027, 9.30 am to 12.30 pm, OMR.

Pattern (notification): one paper of 200 questions for 300 marks (1.5 a question), 3 hours. Part A Tamil Eligibility-cum-Scoring Test Q1-100
(150 marks; Parts B and C are valued only if Part A is at least 40% = 60 marks); Parts B General Studies (75) and C Aptitude & Mental Ability (25)
together Q101-200 (150 marks), interleaved in TNPSC's order. Minimum qualifying mark 90 / 300 for all communities. No negative mark for a wrong
answer. Option (E) "Answer not known". Deductions (Notification 1/2024 para 5.2; CHECK 11/2026): 2 marks off the total if even one question
has no bubble shaded, 2 marks for a wrong A-E count, 5 marks for the booklet number not written.

Copied from tools/epfo_key26.py. NOT imported by build.py: no page, tile or PDF exists, and none may say "answer key" until the key is
worked out on exam day and Anil says "pls publish/upload".
Data: src/tnpsc-group-4/key-2027-booklet-a.json (meta filled, key [] empty). Row format as the EPFO key, with a = option letter A-D as
TNPSC prints it. TNPSC posts its own tentative key (with the question booklet) about 9 days after the exam (2022: 24 Jul -> by 2 Aug;
2024: 9 Jun -> 18 Jun; 2025: 12 Jul -> 21 Jul), objections for a week. Compare and annotate then.
Marks checker skeleton: tools/tnpsc_g4_checker27.py (also unregistered).
"""
import html
import json
import os

import telegram_channels

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'tnpsc-group-4', 'key-2027-booklet-a.json')
PDF = 'tnpsc-group-4-answer-key-2027.pdf'
CALC_ID = 'sctn4'

# Part A is Q1-100 in every recent paper; Parts B and C share Q101-200 in TNPSC's own interleaved order (2024 and 2025 papers in
# src/tnpsc-group-4/), so they are shown in two blocks of 50.
PARTS = [(1, 50, 'Part A: Tamil Eligibility-cum-Scoring Test (1)'), (51, 100, 'Part A: Tamil Eligibility-cum-Scoring Test (2)'),
         (101, 150, 'Parts B and C: General Studies and Aptitude (1)'), (151, 200, 'Parts B and C: General Studies and Aptitude (2)')]
NQ, MARK = 200, 1.5            # 300 marks; no negative mark for a wrong answer
PART_A_MIN, TOTAL_MIN = 60, 90   # Part A at least 40% (60 / 150); minimum qualifying 90 / 300 for all communities (Notification 11/2026, as on the site's page)
UNSHADED_DEDUCT = 2            # flat 2 marks if even one question has no bubble shaded (Notification 1/2024 para 5.2.3). VERIFY in 11/2026: the site's page says 0.5 a blank.


def esc(s):
    return html.escape(str(s), quote=True)


def load():
    return json.load(open(SRC, encoding='utf-8'))


def key_html():
    d = load()
    rows = d['key']
    doubt = [x['q'] for x in rows if x.get('doubt')]
    css = ('<style>.akg{display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));gap:6px;margin:10px 0 6px;font-variant-numeric:tabular-nums}'
           '.akg a{display:block;border:1px solid var(--line);border-radius:8px;padding:5px 4px;text-align:center;text-decoration:none;color:inherit;background:var(--surface)}'
           '.akg a span{display:block;font-size:12px;opacity:.75}.akg a b{font-size:18px}.akg a.dq{border-color:#d97706;background:#fff7ed}'
           '.akp{border:1px solid var(--line);border-radius:12px;margin:8px 0;background:var(--surface)}.akp>summary{font-weight:700;cursor:pointer;padding:10px 14px}'
           '.akr{padding:8px 14px;border-top:1px solid var(--line);margin:0}.akr .an{font-weight:700}.akr .wy{display:block;font-size:14px;opacity:.85;margin-top:2px}'
           '.akr .dn{display:block;font-size:14px;color:#92400e;margin-top:2px}.akbox{border:2px solid #1846C7;border-radius:12px;padding:12px 16px;margin:10px 0}</style>')
    m = d['meta']
    intro = ('<div class="akbox"><p style="margin:0 0 6px"><b>' + esc(f'Group 4 (CCSE-IV) · 200 questions · 300 marks.') + '</b> Worked out by Jupudi Anil Kumar (Learn with Anil) '
             f'on {esc(m["prepared"])}, the exam day, from the ' + esc(m['series_label']) + ' question paper. ' + 'The Tamil answers were checked against the Samacheer Kalvi textbooks, every calculation was done again and the current-affairs answers were checked against Tamil Nadu and Union government releases. Marking: 1.5 marks for a right answer, no mark cut for a wrong one.' + '</p>'
             f'<p style="margin:0 0 6px">This is <b>' + "our provisional key, not TNPSC's" + '</b>. ' + esc(m['official_key_note']) + ' '
             f'{len(doubt)} questions marked ⚑ ({", ".join(map(str, doubt)) or "none"}) are debatable; the note under each says why.</p>'
             '<p style="margin:0">' + 'TNPSC numbers the questions the same way in every booklet. Still, find each question by its first words and check the answer text, not only the option letter.' + '</p>'
             '<p style="margin:10px 0 0"><a href="#' + CALC_ID + '" style="display:inline-block;background:#1846C7;color:#fff;border-radius:999px;padding:10px 18px;font-weight:700;text-decoration:none">'
             'Work out your marks →</a> '
             '<a href="/' + PDF + '" download style="display:inline-block;margin-top:6px;border:2px solid #1846C7;color:#1846C7;border-radius:999px;padding:8px 16px;font-weight:700;text-decoration:none">'
             '⬇ Download this key as PDF</a></p></div>')
    DQ = ' class="dq"'
    grid = '<div class="akg" role="list" aria-label="Answer key, question booklet">' + ''.join(
        f'<a role="listitem" href="#akq{x["q"]}"{DQ if x.get("doubt") else ""}><span>Q{x["q"]}{" ⚑" if x.get("doubt") else ""}</span><b>{x["a"]}</b></a>'
        for x in rows) + '</div>'
    parts = []
    for i, (lo, hi, name) in enumerate(PARTS):
        items = ''.join(
            f'<p class="akr" id="akq{x["q"]}"><b>Q{x["q"]}.</b> {esc(x["cue"])}<br>'
            f'<span class="an">Answer: ({x["a"]}) {esc(x["ans"])}</span>'
            f'<span class="wy">{esc(x["why"])}</span>'
            + (f'<span class="dn">⚑ {esc(x["doubt"])}</span>' if x.get('doubt') else '') + '</p>'
            for x in rows if lo <= x['q'] <= hi)
        parts.append(f'<details class="akp"{" open" if i == 0 else ""}><summary>Q{lo}–{hi} · {esc(name)}</summary>{items}</details>')
    script = ('<script>(function(){function o(){var h=location.hash;if(!/^#akq\\d+$/.test(h))return;var e=document.querySelector(h);'
              'if(!e)return;var p=e.closest("details");if(p)p.open=true;e.scrollIntoView({block:"center"})}'
              'window.addEventListener("hashchange",o);o()})();</script>')
    return (css + intro + grid + '<p class="note">Tap a number to see the question, the answer text and the reason.</p>'
            + '<h3>Question-wise answers with reasons</h3>' + ''.join(parts) + script)


def counts():
    from collections import Counter
    return Counter(x['a'] for x in load()['key'])


if __name__ == '__main__':
    print(len(key_html()), counts())


def brand_hero(h1, lede_html):
    """Branded top of /tnpsc-group-4-answer-key-2027.html (as the EPFO and police key pages): replaces the plain h1 + lede of static_page()
    (notif_page passes NOTIFS[rel]['hero'] through). Keeps the same h1 text for search. NOT WIRED: build.py does not import this module yet."""
    rows = load()['key']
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
            '<span class="lwah-chip">Exam held · 10 Jan 2027</span></div>'
            '<div class="lwah-main"><div>'
            '<span class="lwah-kick">TNPSC · Group 4 (CCSE-IV) · Notification 11/2026</span>'
            f'<h1>{h1}</h1><p class="lede">{lede_html}</p>'
            '<div class="lwah-st"><span><b>' + str(len(rows)) + '</b>answers with reasons</span>' f'<span><b>{nd}</b>debatable, flagged</span><span><b>Free</b>PDF download</span></div>'
            '<div class="lwah-ac"><a class="p" href="/tnpsc-group-4-answer-key-2027.pdf" download>⬇ Download PDF</a>'
            '<a class="s" href="#sctn4">Work out my marks →</a>'
            '<a class="t" href="#akq1">See the answers</a>'
            + (f'<a class="wac" href="{telegram_channels.wa_for("tnpsc-group-4")}" rel="noopener">📢 Follow our WhatsApp channel</a>'
               if telegram_channels.wa_for("tnpsc-group-4") else
               f'<a class="tg" href="{telegram_channels.url_for("tnpsc-group-4")}" rel="noopener">✈ Join our Telegram</a>')
            + '</div></div>'
            '<div class="lwah-who"><img src="/anil.jpg" alt="Jupudi Anil Kumar" width="120" height="120"><div>'
            '<b>Key by Jupudi Anil Kumar</b><span>Faculty &amp; mentor · Founder, Learn with Anil</span>'
            '<a href="https://wa.me/919494792739?text=' + 'Doubt%20on%20the%20TNPSC%20Group%204%202027%20answer%20key' + '" rel="nofollow">💬 Doubt? WhatsApp</a></div></div>'
            '</div></div></section>')


def score_calc():
    """Score calculator for Group 4: 1.5 marks a right answer, no negative mark; Part A at least 60; 90 / 300 overall; flat deduction if a question was left unshaded."""
    return ('<div class="calc" id="sctn4" style="border:1px solid #d0d7e2;border-radius:12px;padding:14px 16px;margin:10px 0 14px">'
            '<p style="margin:0 0 10px">Count your right answers with the key: Part A Tamil (Q1–100) and Parts B and C (Q101–200). Each right answer gets 1.5 marks; '
            'a wrong answer or (E) "Answer not known" gets 0.</p>'
            '<div style="display:flex;flex-wrap:wrap;gap:10px 16px;align-items:flex-end">'
            '<label style="display:flex;flex-direction:column;font-weight:600">Part A right<input type="number" min="0" max="100" inputmode="numeric" style="width:110px;padding:8px;font-size:16px"></label>'
            '<label style="display:flex;flex-direction:column;font-weight:600">Parts B+C right<input type="number" min="0" max="100" inputmode="numeric" style="width:110px;padding:8px;font-size:16px"></label>'
            '<label style="display:flex;flex-direction:row;gap:6px;align-items:center;font-weight:600"><input type="checkbox"> I left a question with no bubble shaded</label></div>'
            '<p class="out" aria-live="polite" style="margin:12px 0 0;font-weight:700"></p>'
            f'<p style="margin:8px 0 0;font-size:14px">Parts B and C are valued only if Part A is at least {PART_A_MIN} out of 150 (40 right answers). '
            f'The minimum qualifying mark is {TOTAL_MIN} out of 300 for all communities; ranking is on the total. '
            f'If even one question has no bubble shaded, TNPSC cuts {UNSHADED_DEDUCT} marks from the total.</p></div>'
            '<script>(function(){var b=document.getElementById("sctn4"),i=b.querySelectorAll("input"),o=b.querySelector(".out");'
            'function f(){var A=+i[0].value||0,B=+i[1].value||0,U=i[2].checked;if(!i[0].value&&!i[1].value){o.textContent="";return}'
            'if(A>100||B>100||A<0||B<0){o.textContent="Each part has 100 questions.";return}'
            'var a=A*1.5,s=a+B*1.5-(U?' + str(UNSHADED_DEDUCT) + ':0);'
            'if(a<' + str(PART_A_MIN) + '){o.textContent="Part A: "+a+" / 150, below 60, so Parts B and C would not be valued.";return}'
            'o.textContent="Your score: "+s+" / 300 (Part A "+a+"). "+(s>=' + str(TOTAL_MIN) + '?"Above":"Below")+" the minimum of 90."}'
            'i.forEach(function(x){x.addEventListener("input",f);x.addEventListener("change",f)})})();</script>')
