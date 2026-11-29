"""Learn with Anil's own answer key for the TS Police SI Preliminary Written Test held on 29 November 2026 (booklet D, set code Q).

Anil, 29 Nov 2026 (exam day): "prepare our key and upload in website". The key was worked out question by question from the
booklet-D scan he sent (arithmetic redone, 2026 current-affairs answers checked against news and official releases). It is shown on
/ts-police-si-answer-key-2026.html above the score calculator. Data: src/ts-police-si/key-2026-prelims-booklet-d.json
(q, a = option 1-4, cue = first words of the question in our wording, ans = text of the keyed option, why = one-line reason,
doubt = note for a debatable question). Replace or annotate it when TGPRB's preliminary key comes out.
"""
import html
import json
import os

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'ts-police-si', 'key-2026-prelims-booklet-d.json')

PARTS = [(1, 50, 'Arithmetic'), (51, 100, 'Reasoning and mental ability'), (101, 115, 'General science'),
         (116, 135, 'Current affairs'), (136, 155, 'History'), (156, 170, 'Geography'),
         (171, 185, 'Polity and economy'), (186, 200, 'Telangana movement and state')]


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
    intro = ('<div class="akbox"><p style="margin:0 0 6px"><b>Booklet D · Set Code Q · 200 questions.</b> Worked out by Jupudi Anil Kumar (Learn with Anil) '
             'on 29 November 2026, the exam day, from the booklet D question paper. Every calculation was done again and the 2026 current-affairs answers '
             'were checked against news reports and official releases.</p>'
             '<p style="margin:0 0 6px">This is <b>our key, not TGPRB\'s</b>. The official preliminary key may differ, and TGPRB may delete a question or accept two answers. '
             f'{len(doubt)} questions marked ⚑ ({", ".join(map(str, doubt))}) are debatable; the note under each says why.</p>'
             '<p style="margin:0">Wrote booklet A, B or C? The questions are the same but in a different order. Find each question by its first words in the lists below '
             'and check the answer text, not only the option number.</p>'
             '<p style="margin:10px 0 0"><a href="/ts-police-si-key-2026-marks-checker.html" style="display:inline-block;background:#1846C7;color:#fff;border-radius:999px;padding:10px 18px;font-weight:700;text-decoration:none">'
             'Check your marks in every institute key →</a> '
             '<a href="/ts-police-si-answer-key-2026-booklet-d.pdf" download style="display:inline-block;margin-top:6px;border:2px solid #1846C7;color:#1846C7;border-radius:999px;padding:8px 16px;font-weight:700;text-decoration:none">'
             '⬇ Download this key as PDF</a></p></div>')
    DQ = ' class="dq"'
    grid = '<div class="akg" role="list" aria-label="Answer key, booklet D">' + ''.join(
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
