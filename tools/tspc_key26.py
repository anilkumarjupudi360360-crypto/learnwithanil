"""Learn with Anil's own answer key for the TS Police Constable Preliminary Written Test held on 20 December 2026 (booklet B, Q.B.N. 550442).

Anil, 20 Dec 2026 (exam day): "today we have constable exam..pls prepare key". The key was worked out question by question from the
booklet-B scan published by Sakshi Education (arithmetic redone, 2026 current-affairs answers checked against news and official releases).
Shown on /ts-police-constable-answer-key-2026.html above the score calculator, the same way as the SI key (tools/tssi_key26.py).
Data: src/ts-police-constable/key-2026-prelims-booklet-b.json (q, a = option 1-4, cue = first words of the question in our wording,
ans = text of the keyed option, why = one-line reason, doubt = note for a debatable question). Replace or annotate it when TGPRB's
preliminary key comes out.
"""
import html
import json
import os

import telegram_channels

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'ts-police-constable', 'key-2026-prelims-booklet-b.json')

PARTS = [(1, 25, 'English'), (26, 50, 'Arithmetic'), (51, 75, 'General science'),
         (76, 100, 'History and the national movement'), (101, 123, 'Geography, polity and economy'),
         (124, 150, 'Current events'), (151, 175, 'Reasoning and mental ability'), (176, 200, 'Telangana')]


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
    intro = ('<div class="akbox"><p style="margin:0 0 6px"><b>Booklet B · Q.B.N. 550442 · 200 questions.</b> Worked out by Jupudi Anil Kumar (Learn with Anil) '
             'on 20 December 2026, the exam day, from the booklet B question paper. Every calculation was done again and the 2026 current-affairs answers '
             'were checked against news reports and official releases.</p>'
             '<p style="margin:0 0 6px">This is <b>our key, not TGPRB\'s</b>. The official preliminary key may differ, and TGPRB may delete a question or accept two answers. '
             f'{len(doubt)} questions marked ⚑ ({", ".join(map(str, doubt))}) are debatable; the note under each says why.</p>'
             '<p style="margin:0">Wrote booklet A, C or D? The questions are the same but in a different order. Find each question by its first words in the lists below '
             'and check the answer text, not only the option number.</p>'
             '<p style="margin:10px 0 0"><a href="/ts-police-constable-key-2026-marks-checker.html" style="display:inline-block;background:#1846C7;color:#fff;border-radius:999px;padding:10px 18px;font-weight:700;text-decoration:none">'
             'Check your marks in every institute key →</a> '
             '<a href="/ts-police-constable-answer-key-2026-booklet-b.pdf" download style="display:inline-block;margin-top:6px;border:2px solid #1846C7;color:#1846C7;border-radius:999px;padding:8px 16px;font-weight:700;text-decoration:none">'
             '⬇ Download this key as PDF</a></p></div>')
    DQ = ' class="dq"'
    grid = '<div class="akg" role="list" aria-label="Answer key, booklet B">' + ''.join(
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
    """Branded top of /ts-police-constable-answer-key-2026.html (as the SI key page, Anil, 29 Nov 2026: "make it ... branded page"): replaces the plain
    h1 + lede of static_page() (notif_page passes NOTIFS[rel]['hero'] through). Keeps the same h1 text for search."""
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
            '<span class="lwah-chip">Exam held · 20 Dec 2026</span></div>'
            '<div class="lwah-main"><div>'
            '<span class="lwah-kick">TGPRB · Constable Prelims · Booklet B</span>'
            f'<h1>{h1}</h1><p class="lede">{lede_html}</p>'
            f'<div class="lwah-st"><span><b>200</b>answers with reasons</span><span><b>{nd}</b>debatable, flagged</span><span><b>Free</b>PDF download</span></div>'
            '<div class="lwah-ac"><a class="p" href="/ts-police-constable-answer-key-2026-booklet-b.pdf" download>⬇ Download PDF</a>'
            '<a class="s" href="/ts-police-constable-key-2026-marks-checker.html">Check my marks in every key →</a>'
            '<a class="t" href="#akq1">See the answers</a>'
            + (f'<a class="wac" href="{telegram_channels.wa_for("ts-police-constable")}" rel="noopener">📢 Follow our WhatsApp channel</a>'
               if telegram_channels.wa_for("ts-police-constable") else
               f'<a class="tg" href="{telegram_channels.url_for("ts-police-constable")}" rel="noopener">✈ Join our Telegram</a>')
            + '</div></div>'
            '<div class="lwah-who"><img src="/anil.jpg" alt="Jupudi Anil Kumar" width="120" height="120"><div>'
            '<b>Key by Jupudi Anil Kumar</b><span>UPSC faculty &amp; mentor · Founder, Learn with Anil</span>'
            '<a href="https://wa.me/919494792739?text=' + 'Doubt%20on%20the%20TS%20Constable%202026%20answer%20key' + '" rel="nofollow">💬 Doubt? WhatsApp</a></div></div>'
            '</div></div></section>')
