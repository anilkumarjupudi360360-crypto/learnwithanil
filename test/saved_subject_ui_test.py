"""Vishnu's three requests (18 Dec 2026): ☆ Save on every question (My Mistakes → Saved questions), the Practice summary saying
"only N match" with one-tap fixes, and the Subject-wise test. A pass holder on a phone, against the fake payments script.
Needs a PAY_TEST build:  PAY_TEST=1 python3 tools/build.py && python3 test/saved_subject_ui_test.py"""
import asyncio, json, os, threading, http.server, functools
from playwright.async_api import async_playwright
SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dist', 'site')
PORT = 8794
errors = []
def check(c, m): print(('ok   ' if c else 'FAIL ') + m); (None if c else errors.append(m))
STUDENT = dict(name='Vishnu', phone='9959346357', email='vishnu@gmail.com', district='Guntur', session='s' * 64, gmail='vishnu@gmail.com')
async def main():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), functools.partial(Quiet, directory=SITE)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    store = {}
    async def api(route):
        b = json.loads(route.request.post_data or '{}'); a = b.get('action')
        if a == 'progget': r = dict(ok=True, data=store.get(b['exam']))
        elif a == 'progput': store[b['exam']] = b.get('data'); r = dict(ok=True)
        elif a == 'passes': r = dict(ok=True, passes=dict(pyq='2027-12-01', paid=True, mock='2027-12-01'))
        elif a == 'me': r = dict(ok=True, account=dict(email=STUDENT['email'], name=STUDENT['name'], phone=STUDENT['phone'], district='Guntur'), passes=dict(pyq='2027-12-01', paid=True), devices=[], payments=[])
        else: r = dict(ok=True)
        await route.fulfill(status=200, content_type='application/json', body=json.dumps(r))
    init = "try{ localStorage.setItem('lwa_sa_last', String(Date.now())); if(!localStorage.getItem('lwa-appsc-g2-student-v1')) localStorage.setItem('lwa-appsc-g2-student-v1', JSON.stringify(%s)); }catch(e){}" % json.dumps(STUDENT)
    async with async_playwright() as pw:
        br = await pw.chromium.launch()
        async def device():
            ctx = await br.new_context(viewport=dict(width=390, height=844), is_mobile=True, has_touch=True)
            await ctx.add_init_script(init)
            pg = await ctx.new_page(); pg.perr = []; pg.on('pageerror', lambda e: pg.perr.append(str(e)))
            await pg.route('https://pay.test/**', api); await pg.route('**/formResponse', lambda r: r.fulfill(status=200, body='ok'))
            for h in ('https://accounts.google.com/**', 'https://www.googletagmanager.com/**', 'https://fonts.googleapis.com/**'): await pg.route(h, lambda r: r.fulfill(status=200, body=''))
            return pg
        base = f'http://127.0.0.1:{PORT}/appsc-group-2'
        pg = await device()
        await pg.goto(base + '/practice/'); await pg.wait_for_selector('#subjtest', timeout=30000)
        check(True, 'Practice: Subject-wise test box is shown to a pass holder')
        await pg.locator('#subjtest [data-act="sws"]').nth(1).click()
        await pg.fill('#swIn', '7'); await pg.locator('#swIn').dispatch_event('change'); await pg.wait_for_timeout(300)
        summ = await pg.locator('.swgo span').first.inner_text()
        check(summ.strip().startswith('7'), 'subject-wise: typed 7 questions -> ' + summ.strip()[:60])
        await pg.click('[data-act="swgo"]'); await pg.wait_for_timeout(1000)
        qn = await pg.locator('.qnum').first.inner_text()
        check('of 7' in qn, 'subject-wise test starts with 7 questions: ' + qn)
        await pg.locator('[data-act="bm"]').first.click(); await pg.wait_for_timeout(400)
        t = (await pg.locator('[data-act="bm"]').first.inner_text()).replace('\n', ' ')
        check('Saved' in t, 'quiz: ☆ Save turns into ★ Saved: ' + t)
        await pg.goto(base + '/mistakes/'); await pg.wait_for_timeout(1500)
        await pg.click('[data-act="mtab"][data-t="saved"]'); await pg.wait_for_timeout(400)
        h = await pg.locator('.mis-go h2').inner_text()
        check('1 saved question' in h, 'My Mistakes → Saved questions lists it: ' + h)
        await pg.click('[data-act="bmquiz"][data-mode="practice"]'); await pg.wait_for_timeout(800)
        check('of 1' in await pg.locator('.qnum').first.inner_text(), 'saved questions can be practised')
        await pg.goto(base + '/practice/'); await pg.wait_for_selector('#subjtest', timeout=30000)
        await pg.click('[data-act="nopapers"]'); await pg.locator('[data-act="paper"]').first.click()
        await pg.click('[data-act="notopics"]'); await pg.locator('[data-act="topic"]').first.click(); await pg.wait_for_timeout(300)
        await pg.fill('#cntIn', '500'); await pg.locator('#cntIn').dispatch_event('change'); await pg.wait_for_timeout(400)
        w = pg.locator('.qwarn')
        check(await w.count() == 1 and 'Only' in await w.inner_text(), 'builder: "Only N match" warning when fewer than asked')
        before = int((await pg.locator('.big').first.inner_text()).strip())
        fix = pg.locator('.qwarn [data-act^="fix"]').last
        check(await fix.count() > 0, 'builder: a one-tap fix is offered')
        await fix.click(); await pg.wait_for_timeout(400)
        after = int((await pg.locator('.big').first.inner_text()).strip())
        check(after > before, f'builder: the fix adds questions ({before} -> {after})')
        await pg.screenshot(path='/tmp/practice_phone.png')
        # a second device with the same login gets the saved question
        await pg.wait_for_timeout(2500)
        pg2 = await device(); await pg2.goto(base + '/mistakes/'); await pg2.wait_for_timeout(3000)
        await pg2.click('[data-act="mtab"][data-t="saved"]'); await pg2.wait_for_timeout(400)
        check('1 saved question' in await pg2.locator('.mis-go h2').inner_text(), 'second device: the saved question followed the login')
        check(not pg.perr and not pg2.perr, 'no page errors ' + str(pg.perr + pg2.perr)[:200])
        await br.close()
    print('ERRORS: ' + (str(len(errors)) if errors else 'none'))
    raise SystemExit(1 if errors else 0)
asyncio.run(main())
