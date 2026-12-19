"""Student accounts on the website (Google login, phone step, My Account, link a payment, log out), against a fake payments
script and a fake Google button. Needs a PAY_TEST build:  PAY_TEST=1 python3 tools/build.py && python3 test/account_ui_test.py"""
import asyncio, json, os, sys, threading, http.server, functools
from playwright.async_api import async_playwright
SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dist', 'site')
PORT = 8791
errors = []
def check(c, m): print(('ok   ' if c else 'FAIL ') + m); (None if c else errors.append(m))
GSTUB = """window.google = {accounts: {id: {initialize(o){ window.__gcb = o.callback; },
  renderButton(el){ const b = document.createElement('button'); b.className = 'gfake'; b.textContent = 'Continue with Google'; b.onclick = ()=>window.__gcb({credential:'cred-1'}); el.appendChild(b); }}}};"""
async def main():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=SITE)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), h); threading.Thread(target=srv.serve_forever, daemon=True).start()
    st = dict(phone='', claimed=False, calls=[], sessions=0)
    async def api(route):
        b = json.loads(route.request.post_data or '{}'); st['calls'].append((b['action'], bool(b.get('session'))))
        acc = dict(email='ravi@gmail.com', name='Ravi Kumar', phone=st['phone'], district='Guntur' if st['phone'] else '')
        paid = dict(pyq='2027-11-02', paid=True, mock='2027-11-02') if st['claimed'] else {}
        a = b['action']
        if a == 'glogin': st['sessions'] += 1; r = dict(ok=True, session='a' * 64, account=acc)
        elif a == 'setphone' and b['phone'] == '9000000001': r = dict(ok=False, error='This number is already linked to another Google account.')
        elif a == 'setphone' and b['phone'] == '9000000002' and not b.get('payment'): r = dict(ok=False, needPayment=True, error='This number has a PYQ Pass bought with another email. Enter the payment ID.')
        elif a == 'setphone': st['phone'] = b['phone']; acc['phone'] = b['phone']; acc['district'] = b.get('district', ''); r = dict(ok=True, account=acc, passes=paid)
        elif a == 'passes': r = dict(ok=True, passes=paid)
        elif a == 'me': r = dict(ok=True, account=acc, passes=paid, devices=[dict(id='x1', name='Android phone · Chrome', since='2026-11-02', seen='2026-11-02', current=True), dict(id='x2', name='Windows computer · Chrome', since='2026-10-30', seen='', current=False)], payments=[])
        elif a == 'claim': st['claimed'] = True; r = dict(ok=True, passes=dict(pyq='2027-11-02', paid=True, mock='2027-11-02'), note='Payment linked. Your All-in-One Pass is active.')
        elif a == 'logout': r = dict(ok=True)
        elif a == 'mock': r = dict(ok=False, need='pyq', error='needs pass')
        else: r = dict(ok=True)
        await route.fulfill(status=200, content_type='application/json', body=json.dumps(r))
    async with async_playwright() as pw:
        br = await pw.chromium.launch(); ctx = await br.new_context(viewport=dict(width=420, height=900))
        await ctx.add_init_script(GSTUB)
        pg = await ctx.new_page(); perr = []; pg.on('pageerror', lambda e: perr.append(str(e)))
        await pg.route('https://pay.test/**', api); await pg.route('**/formResponse', lambda r: r.fulfill(status=200, body='ok'))
        await pg.route('https://accounts.google.com/**', lambda r: r.fulfill(status=200, body=''))
        base = f'http://127.0.0.1:{PORT}'
        await pg.goto(base + '/ts-police-si/'); await pg.wait_for_timeout(800)
        check((await pg.text_content('#navAcct')).strip() == 'Login', 'top bar says Login before logging in')
        check(await pg.is_visible('#navSub'), 'Subscribe button shows without a pass')
        await pg.eval_on_selector('#navAcct', 'a => a.click()'); await pg.wait_for_timeout(500)   # on a phone the menu sits behind More
        check(await pg.locator('.gfake').count() == 1, 'account page shows the Google button')
        await pg.click('.gfake'); await pg.wait_for_timeout(800)
        check(await pg.locator('#gPhoneForm').count() == 1, 'after Google: the one-time phone step')
        await pg.fill('#gPhoneForm input[name=phone]', '9959346357'); await pg.fill('#gPhoneForm input[name=district]', 'Guntur'); await pg.select_option('#gPhoneForm select[name=state]', 'Andhra Pradesh')
        await pg.click('#gPhoneForm button[type=submit]'); await pg.wait_for_timeout(1200)
        check(await pg.eval_on_selector('#navAcct', 'a => !a.hidden') and (await pg.text_content('#navAcct')).strip() == 'My account', 'logged in: top bar says My account, no name (Anil, 6 Dec 2026)')
        check(await pg.locator('footer a[href$="/account/"]').count() >= 1, 'footer links My account')
        stv = json.loads(await pg.evaluate("localStorage.getItem('lwa-appsc-g2-student-v1')"))
        check(stv.get('session') == 'a' * 64 and stv.get('phone') == '9959346357', 'session and phone saved on the device')
        await pg.goto(base + '/ts-police-si/account/'); await pg.wait_for_timeout(1200)
        check(await pg.locator('.devs li').count() == 2, 'My Account lists the devices')
        check(await pg.is_visible('text=No active pass'), 'My Account shows no active pass')
        await pg.fill('#claimForm input[name=payment]', 'MOJO6b01G05Q80872432'); await pg.click('#claimForm button[type=submit]'); await pg.wait_for_timeout(800)
        check(await pg.is_visible('text=All-in-One Pass · active'), 'linking a payment ID opens the pass')
        check(not await pg.is_visible('#navSub'), 'Subscribe button hides with a pass')
        await pg.goto(base + '/appsc-group-1/'); await pg.wait_for_timeout(1000)
        check((await pg.text_content('#navAcct')).strip() == 'My account', 'still logged in on another exam (no second login)')
        check(any(a == 'passes' and s for a, s in st['calls']), 'pass checks send the session')
        # Anil, 6 Dec 2026: a logged-in student changes her number under Edit details -> the account changes too
        st['setcalls'] = []
        await pg.goto(base + '/appsc-group-1/join/'); await pg.wait_for_timeout(1000)
        await pg.fill('#joinForm input[name=phone]', '9000000001'); await pg.click('#joinForm button[type=submit]'); await pg.wait_for_timeout(800)
        check('another Google account' in (await pg.text_content('#joinErr')) and st['phone'] == '9959346357', 'Edit details: a number linked to another account is refused, old number kept')
        await pg.fill('#joinForm input[name=phone]', '9000000002'); await pg.click('#joinForm button[type=submit]'); await pg.wait_for_timeout(800)
        check(await pg.is_visible('#joinForm input[name=payment]') and st['phone'] == '9959346357', 'Edit details: a number with another email\'s pass asks for the payment ID')
        await pg.fill('#joinForm input[name=phone]', '9876543210'); await pg.click('#joinForm button[type=submit]'); await pg.wait_for_timeout(1200)
        stv = json.loads(await pg.evaluate("localStorage.getItem('lwa-appsc-g2-student-v1')"))
        check(st['phone'] == '9876543210' and stv.get('phone') == '9876543210', 'Edit details: new number saved to the account and the device')
        await pg.goto(base + '/appsc-group-1/account/'); await pg.wait_for_timeout(1000)
        await pg.click('[data-act=logoutme]'); await pg.wait_for_timeout(800)
        check(await pg.eval_on_selector('#navAcct', 'a => !a.hidden') and (await pg.text_content('#navAcct')).strip() == 'Login', 'log out of this device')
        await pg.goto(base + '/appsc-group-1/account/'); await pg.wait_for_timeout(1000)
        await pg.click('.gfake'); await pg.wait_for_timeout(1500)
        stv = json.loads(await pg.evaluate("localStorage.getItem('lwa-appsc-g2-student-v1')"))
        check(stv.get('phone') == '9876543210', 'logging in again brings the new number, not the old one')
        check(not perr, 'no page errors: ' + '; '.join(perr[:3]))
        await br.close()
    srv.shutdown()
    print('ERRORS:', errors or 'none'); sys.exit(1 if errors else 0)
asyncio.run(main())
