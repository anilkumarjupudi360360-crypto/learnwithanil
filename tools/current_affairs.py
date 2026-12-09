"""Daily Current Affairs portal (Anil, 9 Dec 2026: "start a page for every day current affairs ... cover all major exams ... also state
news of that respective state and exam ... only pick both telugu states, karnataka and maharastra ... (+ Odisha the same day) ... at end of the news give ... the
source ... use only govt sources ... if there is no current affairs only then pick others" -> sample approved "ok go ahead").

One JSON file a day in src/current-affairs/YYYY-MM-DD.json (written each morning by a scheduled task):
  {"date": "2026-12-09", "covers": "2026-12-08",
   "sections": {"national": [item, ...], "andhra-pradesh": [...], "telangana": [...], "karnataka": [...], "maharashtra": [...]},
   "quiz": [{"q": "...", "o": ["a", "b", "c", "d"], "a": 1, "w": "why"}]}
  item = {"g": group, "h": headline, "p": summary, "a": exam angle, "tags": [...], "exam": true for exam updates,
          "src": [{"t": "PIB, 8 Dec 2026", "u": "https://...", "gov": true}]}

Pages (all free; reading needs the student's usual sign-in on this device, checked in the browser, so search engines still see the text):
  /current-affairs/                     latest issue, national + state cards + archive
  /current-affairs/<state>/             latest issue for that state
  /current-affairs/YYYY-MM-DD/          that day's national page
  /current-affairs/YYYY-MM-DD/<state>/  that day's state page
"""
import json, os, glob, html
from datetime import date

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src', 'current-affairs')
STATES = [('national', 'National', 'For every exam: UPSC, SSC, Banking, Railways, State PSC, Police', '/appsc-group-2/join/'),
          ('andhra-pradesh', 'Andhra Pradesh', 'APPSC, AP Police, AP DSC', '/appsc-group-2/join/'),
          ('telangana', 'Telangana', 'TGPSC, TGPRB (TS Police), TG TET', '/tgpsc-group-2/join/'),
          ('karnataka', 'Karnataka', 'KPSC, KEA, Karnataka Police', '/karnataka-fda-sda/join/'),
          ('maharashtra', 'Maharashtra', 'MPSC', '/mpsc-group-c/join/'),
          ('odisha', 'Odisha', 'OPSC, OSSSC, OLM', '/opsc-aso/join/')]   # Anil, 9 Dec 2026: "add odisha also"
SNAME = {s[0]: s[1] for s in STATES}
esc = lambda s: html.escape(str(s), quote=True)


def _nice(d):   # 2026-12-09 -> Wednesday, 9 December 2026
    y, m, dd = map(int, d.split('-'))
    x = date(y, m, dd)
    return f'{x.strftime("%A")}, {x.day} {x.strftime("%B %Y")}'


def _short(d):
    y, m, dd = map(int, d.split('-'))
    x = date(y, m, dd)
    return f'{x.day} {x.strftime("%b %Y")}'


def issues():
    out = []
    for f in sorted(glob.glob(os.path.join(SRC, '20*.json'))):
        try:
            j = json.load(open(f, encoding='utf-8'))
            if j.get('date') and j.get('sections'): out.append(j)
        except Exception as e:
            print('  ! current affairs: skipped', os.path.basename(f), e)
    return sorted(out, key=lambda j: j['date'])


CSS = '''<style>
.ca-tabs{display:flex;gap:6px;overflow-x:auto;margin:4px 0 18px;padding-bottom:4px}
.ca-tabs a{flex:none;text-decoration:none;border:1px solid var(--line,#dfe6e2);border-radius:99px;padding:9px 16px;font-weight:600;font-size:15px;min-height:44px;display:inline-flex;align-items:center}
.ca-tabs a[aria-current=page]{background:#00463c;color:#fff;border-color:#00463c}
.ca-grp{margin:24px 0 6px;font-size:15px;font-weight:600;opacity:.75;border-bottom:1px solid var(--line,#dfe6e2);padding-bottom:6px}
.ca-it{border-bottom:1px solid var(--line,#dfe6e2);padding:16px 0;display:grid;grid-template-columns:30px minmax(0,1fr);gap:2px 12px}
.ca-it .n{font-weight:700;font-size:19px;color:#00634f}
.ca-it h3{font-size:18.5px;line-height:1.3;margin:0}
.ca-it p{margin:6px 0 0}
.ca-an{margin-top:8px;background:#eef8dc;color:#2f4a12;padding:8px 12px;border-radius:8px;font-size:15px}
.ca-tg{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}
.ca-tg span{font-size:13px;border:1px solid var(--line,#dfe6e2);border-radius:99px;padding:2px 9px;opacity:.85}
.ca-src{font-size:14px;margin-top:8px;opacity:.85;overflow-wrap:anywhere}
.ca-src .ng{color:#b4432f;font-weight:600}
.ca-it.ex{border-left:4px solid #ff6f59;padding-left:10px}
.ca-it.ex .n{color:#d0442c}
.ca-st{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px;margin:8px 0 4px}
.ca-st a{display:block;text-decoration:none;border:1px solid var(--line,#dfe6e2);border-radius:12px;padding:14px 16px}
.ca-st a:hover{border-color:#00463c}
.ca-st b{display:block;font-size:18px}
.ca-st span{font-size:14px;opacity:.75}
.ca-q{border:1px solid var(--line,#dfe6e2);border-radius:12px;padding:14px 16px;margin-top:12px}
.ca-q p{margin:0 0 8px;font-weight:600}
.ca-q button{display:block;width:100%;text-align:left;font:inherit;min-height:44px;margin-top:6px;padding:9px 12px;border-radius:9px;border:1px solid var(--line,#dfe6e2);background:transparent;color:inherit;cursor:pointer}
.ca-q button.ok{background:#d9f2df;border-color:#2e8a52;color:#0f3d22}
.ca-q button.no{background:#ffe1dc;border-color:#ff6f59;color:#5c1a10}
.ca-q .w{display:none;margin-top:8px;font-size:15px;opacity:.85}
.ca-q.done .w{display:block}
.ca-arc{columns:2 220px;padding-left:20px}
.ca-arc li{margin:4px 0}
.ca-srcs{font-size:14px;opacity:.85;padding-left:22px}
.ca-srcs li{overflow-wrap:anywhere;margin:3px 0}
.ca-gate{display:none}
body.ca-locked .ca-hide{filter:blur(5px);pointer-events:none;user-select:none;max-height:520px;overflow:hidden}
body.ca-locked .ca-gate{display:block;position:relative;margin:-60px 0 20px;background:#00463c;color:#fff;border-radius:14px;padding:22px}
.ca-gate h3{margin:0 0 6px;font-size:21px}
.ca-gate p{margin:0 0 12px;color:#d6ebe2}
.ca-gate a{display:inline-block;background:#e6f5c8;color:#00463c;font-weight:700;border-radius:10px;padding:12px 18px;text-decoration:none}
</style>'''

GATE_JS = '''<script>{
let ok=false;try{const s=JSON.parse(localStorage.getItem("lwa-appsc-g2-student-v1")||"{}");ok=!!(s&&(s.name||s.session));}catch(_){ok=true;}
if(!ok){document.body.classList.add("ca-locked");try{sessionStorage.setItem("lwa-ca-back",location.pathname);}catch(_){}}
const qz=document.getElementById("caquiz");
if(qz)qz.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;const q=b.closest(".ca-q");if(q.classList.contains("done"))return;
const a=+q.dataset.a;q.querySelectorAll("button")[a].classList.add("ok");if(+b.dataset.j!==a)b.classList.add("no");q.classList.add("done");});
}</script>'''


def _item(x, i):
    srcs = []
    for s in x.get('src', []):
        srcs.append(('' if s.get('gov', True) else '<span class="ng">Non-government source · </span>') +
                    f'<a href="{esc(s["u"])}" target="_blank" rel="noopener">{esc(s["t"])}</a>')
    return (f'<article class="ca-it{" ex" if x.get("exam") else ""}"><span class="n">{i + 1}</span><div><h3>{esc(x["h"])}</h3><p>{esc(x["p"])}</p>'
            + (f'<div class="ca-an"><b>Exam angle:</b> {esc(x["a"])}</div>' if x.get('a') else '')
            + (f'<div class="ca-tg">{"".join(f"<span>{esc(t)}</span>" for t in x.get("tags", []))}</div>' if x.get('tags') else '')
            + f'<div class="ca-src">Source: {" · ".join(srcs)}</div></div></article>')


def _body(iss, sec, all_iss, latest):
    d = iss['date']
    arr = iss['sections'].get(sec, [])
    base = '/current-affairs/' if latest else f'/current-affairs/{d}/'
    tabs = ''.join(f'<a href="{base}{"" if s == "national" else s + "/"}"{" aria-current=page" if s == sec else ""}>{esc(n)}</a>'
                   for s, n, _, _ in STATES if s == 'national' or iss['sections'].get(s))
    out = [CSS, f'<nav class="ca-tabs" aria-label="Sections">{tabs}</nav>']
    if sec == 'national':
        cards = ''.join(f'<a href="{base}{s}/"><b>{esc(n)}</b><span>{len(iss["sections"][s])} items · {esc(sub)}</span></a>'
                        for s, n, sub, _ in STATES[1:] if iss['sections'].get(s))
        out.append(f'<div class="ca-grp">Choose your state</div><div class="ca-st">{cards}</div>')
    shown, last = [], None
    for i, x in enumerate(arr):
        if x.get('g') != last:
            shown.append(f'<div class="ca-grp">{esc(x.get("g", ""))}</div>'); last = x.get('g')
        shown.append(_item(x, i))
    join = next(j for s, _, _, j in STATES if s == sec)
    gate = (f'<div class="ca-gate"><h3>Sign in free to read today’s current affairs</h3><p>Use your Learn with Anil login (name, phone and email, or Google). '
            f'It is free, and then every day’s issue opens on this device.</p><a href="{join}">Sign in free</a></div>')
    out.append(''.join(shown[:4]) + gate + '<div class="ca-hide">' + ''.join(shown[4:]))
    if sec != 'national':
        out.append(f'<p style="margin-top:16px"><a href="{base}">Also read today’s {len(iss["sections"].get("national", []))} national items →</a></p>')
    qz = iss.get('quiz') or []
    if qz and sec == 'national':
        out.append(f'<h2 style="margin-top:30px">Today’s quiz</h2><p>{len(qz)} questions from today’s news. Tap an answer to check it.</p><div id="caquiz">'
                   + ''.join(f'<div class="ca-q" data-a="{int(q["a"])}"><p>{i + 1}. {esc(q["q"])}</p>'
                             + ''.join(f'<button type="button" data-j="{j}">{esc(o)}</button>' for j, o in enumerate(q['o']))
                             + f'<div class="w">{esc(q.get("w", ""))}</div></div>' for i, q in enumerate(qz)) + '</div>')
    seen, lis = set(), []
    for x in arr:
        for s in x.get('src', []):
            if s['u'] in seen: continue
            seen.add(s['u']); lis.append(f'<li>{esc(s["t"])}: <a href="{esc(s["u"])}" target="_blank" rel="noopener">{esc(s["u"])}</a></li>')
    out.append(f'<h2 style="margin-top:30px">Sources</h2><ol class="ca-srcs">{"".join(lis)}</ol>'
               '<p style="font-size:14px;opacity:.8">Government sources first: Press Information Bureau (pib.gov.in), All India Radio News (newsonair.gov.in), state governments '
               'and the official commission websites. Where no government source covered a state’s news, another outlet is used and marked “Non-government source”. '
               'Every item is written in our own words.</p>')
    out.append('</div>')   # .ca-hide
    arc = [j for j in reversed(all_iss)][:60]
    out.append('<h2 style="margin-top:30px">Earlier issues</h2><ul class="ca-arc">' + ''.join(
        f'<li><a href="/current-affairs/{j["date"]}/{"" if sec == "national" or not j["sections"].get(sec) else sec + "/"}">{esc(_short(j["date"]))}</a></li>' for j in arc) + '</ul>')
    out.append(GATE_JS)
    return ''.join(out)


def build(static_page, dist, site_url):
    """Writes the pages into dist/site/current-affairs/... and returns {rel: None} for the sitemap."""
    all_iss = issues()
    if not all_iss: return {}
    pages = {}
    latest = all_iss[-1]
    for iss in all_iss:
        for latest_copy in ((False, True) if iss is latest else (False,)):
            for sec, name, sub, _ in STATES:
                if sec != 'national' and not iss['sections'].get(sec): continue
                d = iss['date']
                rel = ('current-affairs/' if latest_copy else f'current-affairs/{d}/') + ('' if sec == 'national' else sec + '/') + 'index.html'
                url = site_url + '/' + rel[:-len('index.html')]
                place = 'India' if sec == 'national' else name
                n = len(iss['sections'].get(sec, []))
                title = (f'Daily Current Affairs {_short(d)}' + ('' if sec == 'national' else f' – {name}') +
                         f': {"National" if sec == "national" else name} news for APPSC, TGPSC, KPSC, MPSC, UPSC, SSC, Bank & Police exams | Learn with Anil')
                desc = (f'{name if sec != "national" else "National"} current affairs for {_short(d)}: {n} news items with the exam angle, '
                        + ('state exam updates, ' if sec != 'national' else 'a quiz, ') + 'and the government source for each item. Free daily current affairs by Learn with Anil.')
                h1 = (f'{name} current affairs, ' if sec != 'national' else 'Daily current affairs, ') + _short(d)
                lede = esc(f'{_nice(d)} · news of {_short(iss.get("covers", d))}. ' + ('For every exam: UPSC, SSC, Banking, Railways, State PSC and Police.' if sec == 'national' else f'{place} news and exam updates for {sub}.'))
                crumbs = [('Home', site_url + '/'), ('Current affairs', site_url + '/current-affairs/')] + ([] if latest_copy and sec == 'national' else [(h1, url)])
                pg = static_page(0, title, desc, url, h1, lede, _body(iss, sec, all_iss, latest_copy), crumbs, None, ename='Current affairs', at_root=True,
                                 head_all=True, foot_text='Daily current affairs compiled from government sources by Jupudi Anil Kumar, Learn with Anil.')
                fp = os.path.join(dist, 'site', rel)
                os.makedirs(os.path.dirname(fp), exist_ok=True)
                open(fp, 'w', encoding='utf-8').write(pg)
                pages[rel[:-len('index.html')]] = None
    print(f'  current affairs: {len(all_iss)} issue(s), {len(pages)} pages, latest {latest["date"]}')
    return pages
