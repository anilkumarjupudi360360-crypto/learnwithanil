"""Progress on every device (a student, 18 Dec 2026: "the progress shows different on both the devices ... I tried some questions on
laptop and want to analyse on mobile but it doesn't show"). Two browsers logged in with the same Google account, a laptop and a phone
that opens the site as the Android app (?source=twa), against a fake payments script that keeps one progress row per account and exam.
Needs a PAY_TEST build:  PAY_TEST=1 python3 tools/build.py && python3 test/sync_ui_test.py"""
import asyncio, json, os, threading, http.server, functools
from playwright.async_api import async_playwright
SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dist', 'site')
PORT = 8793
errors = []
def check(c, m): print(('ok   ' if c else 'FAIL ') + m); (None if c else errors.append(m))
STUDENT = dict(name='Ravi Kumar', phone='9959346357', email='ravi@gmail.com', district='Guntur', session='s' * 64, gmail='ravi@gmail.com')
async def main():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    h = functools.partial(Quiet, directory=SITE)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
    store, calls = {}, []
    async def api(route, who='?'):
        b = json.loads(route.request.post_data or '{}'); a = b.get('action'); calls.append(a)
        if a == 'progget':
            r = dict(ok=True, data=store.get(b['exam']))
            if os.environ.get('SYNC_DEBUG'): print('GET', who, len((r['data'] or {}).get('r', [])), [u['tk'] for u in (r['data'] or {}).get('u', [])])
        elif a == 'progput':
            s = json.dumps(b.get('data'))
            if len(s) > 45000: r = dict(ok=False, error='Too much to save.')
            else: store[b['exam']] = json.loads(s); r = dict(ok=True)
            if os.environ.get('SYNC_DEBUG'): print('PUT', who, len(b['data'].get('r', [])), [u['tk'] for u in b['data'].get('u', [])])
        elif a == 'passes': r = dict(ok=True, passes=dict(pyq='2027-12-01', paid=True, mock='2027-12-01'))
        elif a == 'me': r = dict(ok=True, account=dict(email=STUDENT['email'], name=STUDENT['name'], phone=STUDENT['phone'], district='Guntur'), passes=dict(pyq='2027-12-01', paid=True), devices=[], payments=[])
        else: r = dict(ok=True)
        await route.fulfill(status=200, content_type='application/json', body=json.dumps(r))
    init = "try{ localStorage.setItem('lwa_sa_last', String(Date.now())); }catch(e){}" + "try{ if(!localStorage.getItem('lwa-appsc-g2-student-v1')) localStorage.setItem('lwa-appsc-g2-student-v1', JSON.stringify(%s)); }catch(e){}" % json.dumps(STUDENT)
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        async def device(w, hgt, mobile, who):
            ctx = await br.new_context(viewport=dict(width=w, height=hgt), is_mobile=mobile, has_touch=mobile)
            await ctx.add_init_script(init)
            pg = await ctx.new_page(); pg.perr = []; pg.on('pageerror', lambda e: pg.perr.append(str(e)))
            await pg.route('https://pay.test/**', lambda r: api(r, who)); await pg.route('**/formResponse', lambda r: r.fulfill(status=200, body='ok'))
            await pg.route('https://accounts.google.com/**', lambda r: r.fulfill(status=200, body=''))
            await pg.route('https://www.googletagmanager.com/**', lambda r: r.fulfill(status=200, body=''))
            await pg.route('https://fonts.googleapis.com/**', lambda r: r.fulfill(status=200, body=''))
            return pg
        base = f'http://127.0.0.1:{PORT}'
        LS = lambda pg, k: pg.evaluate("JSON.parse(localStorage.getItem(%s)||'null')" % json.dumps(k))
        async def answer(pg, n, opts):   # pick options for the first n questions, then stay on question n+1
            for i in range(n):
                await pg.click(f'.pb[data-i="{i}"]'); await pg.click(f'.opts [data-act=pick][data-i="{opts[i]}"]')
            await pg.click(f'.pb[data-i="{n}"]')
        async def submit(pg):
            last = await pg.locator('.pb').count(); await pg.click(f'.pb[data-i="{last-1}"]')
            await pg.click('[data-act=asksubmit]'); await pg.click('.confirm [data-act=finish]')
        lap = await device(1280, 900, False, 'laptop')
        await lap.goto(base + '/ts-police-si/papers/'); await lap.wait_for_timeout(3800)
        pids = await lap.evaluate("[...new Set([...document.querySelectorAll('[data-tk*=\"test:\"]')].flatMap(e=>e.dataset.tk.split(' ')).filter(k=>k.startsWith('test:')).map(k=>k.slice(5)))]")
        pid, pid2 = pids[0], pids[1]
        # laptop: a timed test of a whole paper, 5 answers, submitted
        await lap.goto(base + f'/ts-police-si/?test={pid}'); await lap.wait_for_timeout(1500)
        check(await lap.locator('.pb').count() > 10, 'laptop: timed test of a paper started')
        await answer(lap, 5, [0, 1, 2, 3, 0]); await submit(lap); await lap.wait_for_timeout(2500)
        S_lap = await LS(lap, 'lwa-ts-si-v1')
        d = store.get('ts-police-si') or {}
        check(d.get('v') == 2, 'saved to the account in the new format')
        check(bool(d.get('t', {}).get('test:' + pid)), 'the test marks are in the saved copy')
        R_lap = (await LS(lap, 'lwa-ts-si-results-v1'))[0]
        check(len(d.get('r', [])) == 1 and '~' in d['r'][0]['i'] and len(d['r'][0]['a']) == len(R_lap['ids']), 'the result with its answers is in the saved copy (compact)')
        check(len(d.get('h', [])) == 1, '"Your recent quizzes" is in the saved copy')
        check(sum(len(v.split(',')) for v in d.get('qs', {}).values()) == len(S_lap['qs']), 'every attempted question is in the saved copy')
        res_lap = dict(c=R_lap['c'], w=R_lap['w'], k=R_lap['k'], n=len(R_lap['ids']))
        # laptop: a second test, 7 answers, left half-way (back to the papers list from the menu)
        await lap.goto(base + f'/ts-police-si/?test={pid2}'); await lap.wait_for_timeout(1500)
        await answer(lap, 7, [1] * 7)
        await lap.evaluate("document.querySelector('#nav a[data-v=papers]').click()"); await lap.wait_for_timeout(2500)
        d = store.get('ts-police-si') or {}
        check(any(u['tk'] == 'test:' + pid2 for u in d.get('u', [])), 'the unfinished test is in the saved copy')

        # phone: the Android app (TWA), same Google login, nothing on the device yet
        ph = await device(400, 860, True, 'phone')
        await ph.goto(base + '/ts-police-si/papers/?source=twa'); await ph.wait_for_timeout(4500)
        check(await ph.evaluate("document.documentElement.classList.contains('twa')"), 'phone runs as the Android app')
        S_ph = await LS(ph, 'lwa-ts-si-v1')
        check(set(S_ph['qs']) == set(S_lap['qs']), 'phone: the same questions attempted as on the laptop')
        tr = (S_ph.get('tres') or {}).get('test:' + pid)
        check(bool(tr) and tr['last']['c'] == res_lap['c'] and tr['last']['w'] == res_lap['w'], 'phone: the same marks for the test')
        check(await ph.locator('.tview').count() >= 1, 'phone: "View result & analysis" shows on the test row')
        await ph.locator('.tview').first.click(); await ph.wait_for_timeout(800)
        check(await ph.locator('text=Saved result').count() == 1 and (await ph.text_content('.score .lbl b')).strip() == f"{res_lap['c']}/{res_lap['n']}", 'phone: the laptop result opens with its score')
        check(await ph.locator('text=Topic-wise analysis').count() == 1, 'phone: topic-wise analysis shows')
        check(await ph.locator('.verdict.bad').count() == res_lap['w'], 'phone: the wrong answers show in the review')
        await ph.goto(base + '/ts-police-si/papers/?source=twa'); await ph.wait_for_timeout(4500)
        rb = ph.locator(f'[data-tk~="test:{pid2}"] .tres')
        check(await rb.count() >= 1 and await rb.first.is_visible(), 'phone: Resume shows for the test left half-way on the laptop')
        await rb.first.click(); await ph.wait_for_timeout(1000)
        check((await ph.text_content('.pb.cur')).strip() == '8' and await ph.locator('.pb.ans').count() == 7, 'phone: Resume opens it at question 8 with the 7 answers')
        # phone: finish it; the laptop sees the result and the run is gone there too
        await submit(ph)
        for _ in range(20):   # the phone saves 1.5 s after the result, then reads and writes the account's copy
            await ph.wait_for_timeout(500)
            if len((store.get('ts-police-si') or {}).get('r', [])) == 2: break
        check(len((store.get('ts-police-si') or {}).get('r', [])) == 2, 'phone: its result is saved to the account')
        await lap.goto(base + '/ts-police-si/papers/'); await lap.wait_for_timeout(4500)
        check(len(await LS(lap, 'lwa-ts-si-results-v1')) == 2, 'laptop: both results (one made on the phone)')
        rb2 = lap.locator(f'[data-tk~="test:{pid2}"] .tres')
        check(await rb2.count() >= 1 and not await rb2.first.is_visible(), 'laptop: the test finished on the phone is no longer "in progress"')
        check(len((await LS(lap, 'lwa-ts-si-v1'))['history']) == 2, 'laptop: recent quizzes from both devices')
        # an old page (v1 copy, mistakes only) does not wipe this device's progress
        store['ts-police-si'] = dict(v=1, m={}, gone={}, d=None, ed='')
        await lap.reload(); await lap.wait_for_timeout(4500)
        check(len(store['ts-police-si'].get('r') or []) == 2, 'an older copy is filled again from this device')
        # My account: sync line and Sync now
        await ph.goto(base + '/ts-police-si/account/?source=twa'); await ph.wait_for_timeout(2500)
        check(await ph.locator('.acct-sync').count() == 1, 'My account shows that progress is saved to the login')
        n0 = calls.count('progget'); await ph.click('[data-act=syncnow]'); await ph.wait_for_timeout(1200)
        check(calls.count('progget') > n0, 'Sync now reads the account again')
        # a student registered with phone + email only (no Google login): the result says it stays on this device
        solo = dict(STUDENT); solo.pop('session'); solo.pop('gmail')
        ctx3 = await br.new_context(viewport=dict(width=400, height=860))
        await ctx3.add_init_script("localStorage.setItem('lwa_sa_last', String(Date.now())); localStorage.setItem('lwa-appsc-g2-student-v1', JSON.stringify(%s));" % json.dumps(solo))
        p3 = await ctx3.new_page(); p3.perr = []; p3.on('pageerror', lambda e: p3.perr.append(str(e))); await p3.route('https://pay.test/**', api); await p3.route('**/formResponse', lambda r: r.fulfill(status=200, body='ok'))
        await p3.route('https://accounts.google.com/**', lambda r: r.fulfill(status=200, body=''))
        n1 = calls.count('progput')
        await p3.goto(base + f'/ts-police-si/?test={pid}'); await p3.wait_for_timeout(1500)
        await answer(p3, 1, [0]); await submit(p3); await p3.wait_for_timeout(1800)
        check(await p3.locator('.sync-tip').count() == 1, 'no Google login: the result says it is saved on this device only')
        check(calls.count('progput') == n1, 'no Google login: nothing is sent')
        # a very busy student: 4,000 questions attempted, 300 mistakes, 20 saved results: the saved copy stays under the 45,000 limit
        store.clear()
        heavy = "(()=>{ const qs = {}, mis = {}, now = Date.now(); for(let i = 1; i <= 4000; i++) qs['s20' + (10 + i % 15) + 'x-' + i] = {c:i%2, w:1-i%2, k:0, last:i%2?'c':'w', at:now - i*6e4};" \
                "for(let i = 1; i <= 300; i++) mis['s2022-' + i] = {reason:'w', added:now - i*1e5, recall:0, miss:1};" \
                "localStorage.setItem('lwa-ts-si-v1', JSON.stringify({qs, mistakes:mis, bm:{}, history:[]}));" \
                "const L = []; for(let j = 0; j < 20; j++){ const ids = [], ans = {}; for(let i = 1; i <= 150; i++){ ids.push('s2022-' + i); ans['s2022-' + i] = i % 4; } L.push({tk:'test:s2022', title:'TS SI Prelims 2022 · Mock test', mode:'test', source:'paper', ids, total:150, ans, secs:9000, c:80, w:60, k:10, at:now - j*864e5}); }" \
                "localStorage.setItem('lwa-ts-si-results-v1', JSON.stringify(L)); })();"
        ctx4 = await br.new_context(viewport=dict(width=1280, height=900))
        await ctx4.add_init_script(init + "if(!sessionStorage.getItem('h')){ sessionStorage.setItem('h','1'); " + heavy + " }")
        p4 = await ctx4.new_page(); p4.perr = []; p4.on('pageerror', lambda e: p4.perr.append(str(e)))
        await p4.route('https://pay.test/**', lambda r: api(r, 'heavy')); await p4.route('**/formResponse', lambda r: r.fulfill(status=200, body='ok'))
        await p4.route('https://accounts.google.com/**', lambda r: r.fulfill(status=200, body=''))
        await p4.goto(base + '/ts-police-si/papers/'); await p4.wait_for_timeout(5000)
        d = store.get('ts-police-si') or {}
        sz = len(json.dumps(d, separators=(',', ':'), ensure_ascii=False))
        check(bool(d) and sz <= 45000, f'busy student: the saved copy is {sz} characters (limit 45,000)')
        check(len(d.get('m', {})) > 0 and len(d.get('r', [])) >= 4 and sum(len(v.split(',')) for v in d.get('qs', {}).values()) > 1000, 'busy student: mistakes, results and the newest attempts are all in it')
        for p, nm in ((lap, 'laptop'), (ph, 'phone'), (p3, 'phone + email'), (p4, 'busy student')):
            check(not p.perr if hasattr(p, 'perr') else True, f'{nm}: no page errors {getattr(p, "perr", "")}')
        await br.close()
    srv.shutdown()
    print('\nSYNC UI TEST:', 'all passed' if not errors else f'{len(errors)} failed')
    raise SystemExit(1 if errors else 0)
asyncio.run(main())
