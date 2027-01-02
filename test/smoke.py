import subprocess, asyncio, sys, os, threading, functools, json, re
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'dist', 'site')
BOOKS_DIR = os.path.join(ROOT, 'dist', 'books')   # sealed files: not in the site, pushed to the books branch (11 Dec 2026)
BOOKS_URL = os.environ.get('BOOKS_URL', 'https://raw.githubusercontent.com/anilkumarjupudi360360-crypto/learnwithanil/books/')
async def serve_books(route):   # the test serves the books branch from dist/books
    f = os.path.join(BOOKS_DIR, os.path.basename(route.request.url.split('?')[0]))
    if os.path.isfile(f): await route.fulfill(status=200, body=open(f, 'rb').read(), headers={'Access-Control-Allow-Origin': '*', 'Content-Type': 'application/octet-stream'})
    else: await route.fulfill(status=404, body='not found', headers={'Access-Control-Allow-Origin': '*'})
SHOTS = os.path.join(ROOT, 'test')

# build.shared_assets (2 Dec 2026) moves inline <style>/<script> blocks repeated on many pages to /shared/; the text checks below read the
# page source, so a page read from SITE gets those blocks put back in place (the browser checks load the real /shared/ files).
import builtins as _bi, io as _io
_open = _bi.open
def _expand(h):
    h = re.sub(r'<link rel="stylesheet" href="/shared/([0-9a-f]{12}\.css)">', lambda m: '<style>' + _open(os.path.join(SITE, 'shared', m[1]), encoding='utf-8').read() + '</style>', h)
    return re.sub(r'<script src="/shared/([0-9a-f]{12}\.js)"></script>', lambda m: '<script>' + _open(os.path.join(SITE, 'shared', m[1]), encoding='utf-8').read() + '</script>', h)
def open(f, mode='r', *a, **k):
    if isinstance(f, str) and f.endswith('.html') and 'b' not in mode and 'w' not in mode and 'a' not in mode and os.path.abspath(f).startswith(SITE):
        return _io.StringIO(_expand(_open(f, mode, *a, **k).read()))
    return _open(f, mode, *a, **k)


class Pages(SimpleHTTPRequestHandler):
    """Serves dist/site like GitHub Pages: folder/ -> folder/index.html, unknown address -> 404.html with status 404."""
    def log_message(self, *a): pass
    def send_error(self, code, message=None, explain=None):
        if code == 404:
            body = open(os.path.join(SITE, '404.html'), 'rb').read()
            self.send_response(404); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.send_header('Content-Length', str(len(body))); self.end_headers()
            self.wfile.write(body); return
        super().send_error(code, message, explain)


srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Pages, directory=SITE))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{srv.server_address[1]}/'
PAY_API = 'https://script.google.com/macros/**'
# private keys (never in the repo): the sealed books' keys and the Bahubali code, if this machine has them
BOOK_KEYS = json.load(open(os.environ.get('BOOKS_PRIV', '/home/claude/lwa-books/paid') + '/keys.json')) if os.path.exists(os.environ.get('BOOKS_PRIV', '/home/claude/lwa-books/paid') + '/keys.json') else {}
_bbc = os.path.join(os.environ.get('BAHUBALI_SRC', '/home/claude/bahubali'), 'secret', 'code.txt')
BB_CODE = open(_bbc).read().strip() if os.path.exists(_bbc) else os.environ.get('BAHUBALI_CODE', '')
BOOKS = json.load(open(os.path.join(ROOT, 'src', 'books', 'books.json'))) if os.path.exists(os.path.join(ROOT, 'src', 'books', 'books.json')) else {}
BOOKLETS = json.load(open(os.path.join(ROOT, 'src', 'books', 'booklets.json'))) if os.path.exists(os.path.join(ROOT, 'src', 'books', 'booklets.json')) else {}
# books shown on the APPSC Group-II study-material page (a book with an 'exams' list shows only on those exams' pages)
_NOTES = json.load(open(os.path.join(ROOT, 'src', 'notes.json'), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, 'src', 'notes.json')) else []
ALL_BOOKS = {'appsc-group-2'}   # Anil, 17 Nov 2026: the start page (APPSC Group-II) Study Material lists EVERY book, now and in future
G2_BOOKS = {k: v for k, v in BOOKS.items() if any(b['id'] == k for b in _NOTES)}   # so every book with a PDF is on it (was: only Group-2 books, 16 Nov)
EXAM_DIR = {'gj-lrd': 'gujarat-police-lrd', 'appsc-group-3': 'appsc-panchayat-secretary', 'appsc-hwo': 'appsc-hostel-welfare-officer', 'appsc-fso': 'appsc-forest-section-officer', 'appsc-fbo': 'appsc-forest-beat-officer', 'osssc-mlt': 'osssc-lab-technician', 'appsc-eo': 'appsc-endowment-officer', 'appsc-analyst': 'appsc-analyst-grade-2', 'appsc-fro': 'appsc-forest-range-officer', 'appsc-env-engineer': 'appsc-assistant-environmental-engineer', 'appsc-ae': 'appsc-assistant-engineer', 'appsc-aee': 'appsc-assistant-executive-engineer', 'tgpsc-aee': 'tgpsc-assistant-executive-engineer', 'tgprb-asi-fpb': 'ts-police-asi-fpb', 'appsc-aso': 'appsc-assistant-statistical-officer', 'ap-dsc': 'ap-dsc', 'tgpsc-eo': 'tgpsc-endowment-officer', 'tgpsc-mpso-aso': 'tgpsc-mpso-aso'}   # exam id -> folder, where they differ
BOOKLET_FILES = {v['key']: v['file'] for ex in BOOKLETS.values() for v in ex.values()}
def fake_pay(passes):   # the payments script: a student with the given passes (the All-in-One Pass opens mocks, books and Bahubali)
    import json
    async def h(route):
        try: body = json.loads(route.request.post_data or '{}')
        except Exception: body = {}
        act, iid = body.get('action'), str(body.get('id', ''))
        if act in ('passes', 'verify'): r = {'ok': True, 'passes': passes}
        elif act == 'mock' and iid.startswith('bk-'):
            f = (BOOKS.get(iid[3:]) or {}).get('file') or BOOKLET_FILES.get(iid)
            r = ({'ok': True, 'id': iid, 'key': BOOK_KEYS.get(iid, ''), 'file': f} if passes.get('paid') and f else {'ok': False, 'error': 'test', 'need': 'pyq'})
        elif act == 'mock' and iid == 'bb-code': r = {'ok': True, 'id': iid, 'key': BB_CODE} if passes.get('paid') and BB_CODE else {'ok': False, 'error': 'test', 'need': 'pyq'}
        elif act == 'otpsend': r = {'ok': False, 'skip': True, 'error': 'test'}   # no email codes here: registration goes on without one (the code step is in test/otp_ui_test.py)
        else: r = {'ok': False, 'error': 'test'}
        await route.fulfill(status=200, content_type='application/json', body=json.dumps(r))
    return h
PAID = {'pyq': '2099-12-31', 'paid': True}
REGISTERED = 'try{localStorage.setItem("lwa-appsc-g2-student-v1", JSON.stringify({name:"Test Student",phone:"9876543210",email:"t@example.com",district:"Guntur",pending:[]}))}catch(e){}'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        _new = b.new_page
        async def new_page(passes=PAID, share_ask=False, **kw):   # every page talks to a fake payments script: by default a student with the All-in-One Pass
            pg = await _new(**kw); await pg.route(PAY_API, fake_pay(passes)); await pg.route(BOOKS_URL + '**', serve_books)
            if not share_ask: await pg.add_init_script('try{localStorage.setItem("lwa_sa_last",String(Date.now()));sessionStorage.setItem("lwa_sc_x","1")}catch(e){}')   # the once-a-session share request (24 Nov 2026) stays out of the other checks
            return pg
        b.new_page = new_page
        errors = []
        # the share request (Anil, 24 Nov 2026): first visit only a bottom card; a later visit the popup, Skip closes it, not again that week
        sctx = await b.new_context(viewport={'width': 390, 'height': 800}); sp = await sctx.new_page(); await sp.route(PAY_API, fake_pay(PAID))
        await sp.goto(URL); await sp.wait_for_timeout(2000)
        if await sp.locator('#lwa-sa').count() or not await sp.locator('#lwa-sc').count(): errors.append('share request: first visit should get the card, not the popup')
        sp2 = await sctx.new_page(); await sp2.route(PAY_API, fake_pay(PAID)); await sp2.goto(URL); await sp2.wait_for_timeout(2000)
        if await sp2.locator('#lwa-sa').count() != 1: errors.append('share request: no popup on the second visit')
        else:
            await sp2.click('#lwa-sa .s')
            if await sp2.locator('#lwa-sa').count(): errors.append('share request: Skip does not close it')
            sp3 = await sctx.new_page(); await sp3.route(PAY_API, fake_pay(PAID)); await sp3.goto(URL); await sp3.wait_for_timeout(2000)
            if await sp3.locator('#lwa-sa').count(): errors.append('share request: popup again in the same week')
        await sctx.close()
        for width, name in [(1280, 'desk'), (390, 'phone')]:
            pg = await b.new_page(viewport={'width': width, 'height': 900})
            pg.on('pageerror', lambda e: errors.append(f'pageerror: {e}'))
            pg.on('console', lambda m: errors.append(f'console {m.type}: {m.text}') if m.type == 'error' and 'fonts.g' not in m.text and 'ERR_TUNNEL' not in m.text else None)
            await pg.route('**/formResponse', lambda r: r.fulfill(status=200, body='ok'))
            await pg.goto(URL); await pg.wait_for_timeout(600)
            assert await pg.evaluate('!document.getElementById("hub-static").hidden'), 'start page should be the exam hub'
            tiles = await pg.locator('#hub-static .exam').count()
            assert tiles >= 90, f'expected the full exam list, got {tiles}'
            live = await pg.locator('#hub-static .exam.live').count()
            built = sum(1 for d in ('sbi-po', 'ssc-je', 'rrb-je', 'fmge', 'prometric-nursing-exam', 'nclex-rn', 'nmc-cbt', 'prometric-pharmacist-exam', 'prometric-gp-exam', 'life-in-the-uk-test', 'jamb-utme', 'civil-service-exam-philippines', 'plab-1', 'ibps-so', 'ibps-rrb', 'nabard-grade-a', 'appsc-group-1', 'upsc-capf', 'upsc-cds', 'upsc-ese', 'upsc-nda', 'upsc-epfo', 'ssc-cgl', 'ssc-mts', 'ssc-chsl', 'rrb-ntpc', 'ssc-gd-constable', 'tnpsc-group-4', 'karnataka-fda-sda', 'karnataka-gpstr', 'karnataka-cst', 'kea-ao-aao', 'karnataka-police-si', 'karnataka-police-constable', 'kpsc-kas', 'mpsc-group-c', 'gsssb-cce', 'gujarat-police-lrd', 'upsssc-inter-level', 'ugc-net', 'uppsc-ro-aro', 'ukpsc-lower-pcs', 'mppsc-state-service', 'bpsc-cce', 'rajasthan-cet', 'haryana-cet-group-d', 'mpesb-group-4', 'ap-lawcet', 'tg-lawcet', 'ctet', 'cg-vyapam-group-2', 'opsc-aso', 'osssc-lab-technician', 'olm', 'wbpsc-ido', 'dsssb', 'jkssb-je-civil', 'jkssb-junior-assistant', 'kfd-beat-forester', 'kerala-psc', 'rajasthan-rssb', 'ap-pgecet', 'ap-edcet', 'ap-ecet', 'ap-icet', 'upsc-legal-recruitment', 'upsc-geophysics-recruitment', 'upsc-homoeopathy-medical-officer', 'upsc-administrative-officer', 'cpwd-architect', 'upsc-scientist-b-civil', 'upsc-gdmo-delhi', 'upsc-assistant-director-cost', 'upsc-msme-assistant-director', 'upsc-chemist-recruitment', 'upsc-geology-recruitment', 'upsc-adco-investigator', 'dgca-air-safety-officer', 'esic-junior-engineer', 'upsc-ayurveda-medical-officer', 'upsc-data-processing-assistant', 'esic-nursing-officer', 'dgca-ado', 'ib-dcio-tech', 'upsc-drugs-inspector', 'clat', 'jee-main', 'wbjee', 'wbpsc-clerkship', 'wbcs', 'jk-police-constable', 'tg-icet', 'ailet', 'cbse-board', 'tg-high-court', 'kcet', 'gate', 'jee-advanced', 'htet', 'keam', 'ap-eapcet', 'rpsc-ras', 'meghalaya-psc', 'rrb-group-d', 'ts-police-si', 'ts-police-fsl', 'ts-police-constable', 'tgpsc-hmwssb-manager', 'tgpsc-group-1', 'tgpsc-group-2', 'appsc-amvi', 'tgpsc-amvi', 'appsc-endowment-officer', 'ap-high-court', 'appsc-analyst-grade-2', 'appsc-assistant-environmental-engineer', 'appsc-assistant-engineer', 'appsc-assistant-executive-engineer', 'tgpsc-assistant-executive-engineer', 'ts-police-asi-fpb', 'appsc-assistant-statistical-officer', 'appsc-forest-range-officer', 'ap-police-si', 'ap-police-constable', 'upsc-cse', 'upsc-prelims', 'upsc-ifos', 'rpf-si', 'rpf-constable', 'ap-dsc', 'tg-tet', 'appsc-hostel-welfare-officer', 'appsc-supervisor', 'appsc-panchayat-secretary', 'appsc-forest-section-officer', 'appsc-forest-beat-officer', 'tgpsc-mpso-aso', 'tgpsc-endowment-officer') if os.path.exists(os.path.join(SITE, d, 'index.html'))) + 1 + sum(1 for d in os.listdir(SITE) if d.startswith('ncert-class-') and os.path.exists(os.path.join(SITE, d, 'index.html')))
            assert live == built, f'{built} exams are built but {live} tiles are live'
            await pg.fill('#examSearch', 'group 2'); await pg.wait_for_timeout(100)
            found = await pg.eval_on_selector_all('#hub-static .exam:not([hidden])', 'els => els.map(e => e.dataset.id)')   # APPSC and TGPSC Group-II (+ TNPSC Group 2, listed 2 Nov 2026)
            assert 'appsc-group-2' in found and len(found) == 4, f'search "group 2" should find APPSC, TGPSC, TNPSC and CG Vyapam Group 2, found {found}'
            await pg.fill('#examSearch', '')
            # SBI PO / IBPS SO (8 Nov 2026): mock tests only, no previous papers
            for d, nm in (('sbi-po', 'SBI PO'), ('ibps-so', 'IBPS SO'), ('ibps-rrb', 'IBPS RRB Clerk')):
                st = await pg.eval_on_selector(f'#hub-static .exam[data-id="{d}"] .ex-st', 'e => e.textContent')
                if 'mock' not in st.lower(): errors.append(f'{name}: {d} tile should say mock tests, says {st!r}')
                bp = await b.new_page(viewport={'width': width, 'height': 900})
                bp.on('pageerror', lambda e: errors.append(f'pageerror ({d}): {e}'))
                await bp.goto(URL + d + '/'); await bp.wait_for_timeout(700)
                t = await bp.evaluate('document.body.innerText')
                if 'No official papers to publish' not in t or nm + ' Prelims test series' not in t: errors.append(f'{name}: {d} home tiles missing')
                if 'Previous Papers' in await bp.evaluate('document.getElementById("nav").innerText'): errors.append(f'{name}: {d} nav should not offer previous papers')
                # 16 Nov 2026: mock-only exams get My Mistakes (mock-test mistakes are saved) and a Notification card too
                for c, what in (('eh4', 'My Mistakes'), ('eh5', 'Notification')):
                    if not await bp.locator(f'#home-static .etile-hd.{c}').count(): errors.append(f'{name}: {d} has no {what} card')
                await bp.goto(URL + d + '/mistakes/'); await bp.wait_for_timeout(500)
                if 'No mistakes yet' not in await bp.evaluate('document.body.innerText') and 'Unlock' not in await bp.evaluate('document.body.innerText'): errors.append(f'{name}: {d} My Mistakes page did not show')
                await bp.goto(URL + d + '/mock-test.html'); await bp.wait_for_timeout(300)
                if '?mock=bk-' not in await bp.content(): errors.append(f'{name}: {d} mock-test page has no mock link')
                await bp.close()
            await pg.screenshot(path=f'{SHOTS}/hub-{name}.png', full_page=False)
            sw = await pg.evaluate('document.documentElement.scrollWidth');
            if sw > width: errors.append(f'{name}: horizontal overflow {sw}>{width}')
            await pg.evaluate('window.__same = 1')
            # board tiles first (Anil, 1 Nov 2026): the exam tiles show only after a board is opened
            if await pg.locator('#hub-static button.board').count() < 5: errors.append(f'{name}: start page should show the exam-board tiles')
            if await pg.is_visible('#hub-static a.exam.live[href="/appsc-group-2/"]'): errors.append(f'{name}: exam tiles should be folded under the boards')
            await pg.click('#hub-static button.board[data-cat="ap"]'); await pg.wait_for_timeout(150)
            await pg.click('#hub-static a.exam.live[href="/appsc-group-2/"]'); await pg.wait_for_timeout(150)
            assert await pg.evaluate('location.pathname') == '/appsc-group-2/', 'Group-II tile should open /appsc-group-2/'
            assert await pg.evaluate('window.__same === 1'), 'moving between views should not reload the page'
            assert await pg.evaluate('!document.getElementById("home-static").hidden'), 'the live Group-II tile should open the Group-II page'
            if name == 'desk': await pg.screenshot(path=f'{SHOTS}/home-{name}.png', full_page=False)
            for v in ['exams','exam/ssc-cpo','home','papers','practice','mistakes','about','join','notes']:
                await pg.evaluate(f'location.hash="{v}"'); await pg.wait_for_timeout(150)
                sw = await pg.evaluate('document.documentElement.scrollWidth')
                if sw > width: errors.append(f'{name}/{v}: horizontal overflow {sw}>{width}')
            if name == 'desk':
                # MCQ practice flow
                await pg.evaluate('location.hash="papers"'); await pg.wait_for_timeout(150)
                await pg.click('#view [data-act="paperpractice"][data-paper="s2024"]'); await pg.wait_for_timeout(150)
                # the first quiz of a new visitor asks for the one-time registration
                assert (await pg.evaluate('location.pathname')).endswith('/join/'), 'the first quiz should ask for registration'
                await pg.screenshot(path=f'{SHOTS}/join.png')
                await pg.fill('[name=name]', 'Test Student'); await pg.fill('[name=phone]', '9876543210'); await pg.fill('[name=email]', 'test@example.com')
                await pg.fill('[name=district]', 'Guntur'); await pg.select_option('[name=state]', 'Andhra Pradesh'); await pg.check('[name=ok]'); await pg.click('#joinForm button[type=submit]'); await pg.wait_for_timeout(500)
                assert (await pg.evaluate('location.pathname')).endswith('/quiz/'), 'after registering, the quiz should start'
                for i in range(3):
                    await pg.click('[data-act="pick"][data-i="0"]')
                    await pg.click('[data-act="next"]')
                await pg.screenshot(path=f'{SHOTS}/quiz-mcq.png')
                await pg.click('[data-act="finish"]'); await pg.wait_for_timeout(150)
                await pg.screenshot(path=f'{SHOTS}/result.png', full_page=False)
                # an answer-only paper (2019): APPSC's answer plus three options by Learn with Anil, labelled
                await pg.evaluate('location.hash="papers"'); await pg.wait_for_timeout(150)
                await pg.click('#view [data-act="paperpractice"][data-paper="s2019"]'); await pg.wait_for_timeout(150)
                if await pg.locator('[data-act="reveal"]').count():
                    await pg.click('[data-act="reveal"]'); await pg.click('[data-act="self"][data-v="W"]')
                else:
                    if await pg.locator('[data-act="pick"]').count() != 4: errors.append('s2019: question does not show four options')
                    if 'options: Learn with Anil' not in await pg.inner_text('#view'): errors.append('s2019: options are not labelled as written by Learn with Anil')
                    await pg.click('[data-act="pick"][data-i="0"]')
                await pg.screenshot(path=f'{SHOTS}/quiz-recall.png')
                await pg.click('[data-act="finish"]'); await pg.wait_for_timeout(150)
                mis = await pg.evaluate('Object.keys((JSON.parse(localStorage.getItem("lwa-appsc-g2-v1")||"{}").mistakes)||{}).length')
                print('mistakes after two quizzes:', mis)
                # builder + timed test
                await pg.evaluate('location.hash="practice"'); await pg.wait_for_timeout(150)
                await pg.click('[data-act="mode"][data-mode="test"]'); await pg.click('[data-act="start"]'); await pg.wait_for_timeout(150)
                assert (await pg.evaluate('location.pathname')).endswith('/quiz/'), 'a registered student should go straight to the test'
                await pg.screenshot(path=f'{SHOTS}/quiz-test.png')
                await pg.click('[data-act="asksubmit"]'); await pg.click('.confirm [data-act="finish"]'); await pg.wait_for_timeout(150)
                await pg.evaluate('location.hash="mistakes"'); await pg.wait_for_timeout(200)   # My Mistakes replaced Question Bank and My Revision (8 Nov 2026)
                await pg.screenshot(path=f'{SHOTS}/mistakes.png')
                mt = await pg.inner_text('#view')
                if 'my mistakes' not in mt.lower() or ('Practise' not in mt and 'No mistakes yet' not in mt and 'Unlock' not in mt): errors.append('my mistakes: page did not show')
                # Anil, 16 Nov 2026: My Mistakes left the top bar; it is card 04 on the exam page, with the count
                if await pg.locator('#nav a[data-v="mistakes"], #tabbar a[data-v="mistakes"]').count(): errors.append('my mistakes should not be in the top bar any more')
                if 'to practise again' in mt:
                    await pg.evaluate('location.hash="home"'); await pg.wait_for_timeout(250)
                    mc = await pg.evaluate('(document.querySelector("[data-mis]")||{}).textContent||""')
                    if 'to practise again' not in mc: errors.append(f'my mistakes card: no count ({mc!r})')
                await pg.evaluate('location.hash="bank"'); await pg.wait_for_timeout(200)
                if 'papers' not in (await pg.evaluate('location.pathname + location.hash')): errors.append('removed Question Bank should open Previous Papers')
                await pg.evaluate('location.hash="about"'); await pg.wait_for_timeout(150)
                await pg.screenshot(path=f'{SHOTS}/about.png')
                await pg.evaluate('location.hash="q/m2025p2-117"'); await pg.wait_for_timeout(300)
                assert 'GSLV' in await pg.inner_text('#view'), 'question link should open the GSLV question'
                await pg.click('[data-act="pick"][data-i="0"]'); await pg.wait_for_timeout(200)
                if await pg.locator('.qcard [data-act="video"], .qcard .verdict').count(): errors.append('practice shows the answer before submit')
                await pg.click('.qbar [data-act="finish"]'); await pg.wait_for_timeout(500)   # answers and the video explanation come after submit (Anil, 2 Nov 2026)
                await pg.click('[data-act="video"] >> nth=0'); await pg.wait_for_timeout(500)
                assert await pg.evaluate('document.getElementById("videoDlg").open'), 'video dialog should open'
                await pg.screenshot(path=f'{SHOTS}/video-dialog.png')
                await pg.click('[data-act="closevideo"]')
                await pg.evaluate('location.hash="notes"'); await pg.wait_for_timeout(300)
                await pg.screenshot(path=f'{SHOTS}/notes-desk.png', full_page=True)
                print('notes cards:', await pg.locator('.note').count())
                await pg.click('.note-cover >> nth=1'); await pg.wait_for_timeout(400)
                await pg.screenshot(path=f'{SHOTS}/notes-sample.png')
                assert await pg.evaluate('document.getElementById("sampleDlg").open'), 'sample dialog should open'
                await pg.click('[data-act="closesample"]')
            else:
                await pg.evaluate('location.hash="notes"'); await pg.wait_for_timeout(300)
                await pg.screenshot(path=f'{SHOTS}/notes-phone.png', full_page=True)
                await pg.evaluate('location.hash="home"'); await pg.wait_for_timeout(150)
                await pg.screenshot(path=f'{SHOTS}/home-phone.png', full_page=False)
        # exams in their own folders: APPSC Group-I (Telugu) and UPSC CAPF (Hindi)
        for sub, tag, h1word, l2 in [('appsc-group-1', 'g1', 'Group 1', 'te'), ('upsc-capf', 'capf', 'CAPF', 'hi'), ('upsc-epfo', 'epfo', 'EPFO', 'hi'), ('ssc-cgl', 'cgl', 'SSC CGL', 'hi'), ('ssc-mts', 'mts', 'SSC MTS', 'hi'), ('ssc-chsl', 'chsl', 'SSC CHSL', 'hi'), ('rrb-ntpc', 'ntpc', 'RRB NTPC', 'hi'), ('ssc-gd-constable', 'gd', 'SSC GD', 'hi'), ('tnpsc-group-4', 'tn4', 'TNPSC Group 4', 'ta'), ('karnataka-fda-sda', 'kfs', 'KEA FDA', 'kn'), ('karnataka-gpstr', 'gps', 'GPSTR', 'kn'), ('karnataka-police-si', 'kpsi', 'Karnataka PSI', 'kn'), ('karnataka-police-constable', 'kpc', 'Karnataka Police Constable', 'kn'), ('kpsc-kas', 'kas', 'KPSC KAS', 'kn'), ('mpsc-group-c', 'mgc', 'MPSC Group C', 'mr'), ('gsssb-cce', 'gcc', 'GSSSB CCE', 'gu'), ('upsssc-inter-level', 'usi', 'UPSSSC', 'hi'), ('ugc-net', 'ugn', 'UGC NET', 'hi'), ('uppsc-ro-aro', 'ura', 'UPPSC RO/ARO', 'hi'), ('ukpsc-lower-pcs', 'ukl', 'UKPSC Lower PCS', 'hi'), ('cg-vyapam-group-2', 'cgv', 'CG Vyapam', 'hi'), ('opsc-aso', 'oas', 'OPSC ASO', 'or'), ('wbpsc-ido', 'wbi', 'WBPSC IDO', 'bn'), ('dsssb', 'dsb', 'DSSSB', 'hi'), ('jkssb-je-civil', 'jkc', 'JKSSB JE Civil', 'hi'), ('jkssb-junior-assistant', 'jkj', 'JKSSB Junior Assistant', 'hi'), ('kfd-beat-forester', 'kbf', 'Karnataka Beat Forester', 'kn'), ('kerala-psc', 'klp', 'Kerala PSC', 'ml'), ('meghalaya-psc', 'mgp', 'Meghalaya PSC', 'hi'), ('rrb-group-d', 'rrbd', 'RRB Group D', 'hi'), ('ts-police-si', 'tssi', 'TS Police SI', 'te'), ('ts-police-constable', 'tspc', 'TS Police Constable', 'te'), ('tgpsc-hmwssb-manager', 'hmws', 'HMWSSB Manager', 'te'), ('tgpsc-group-1', 'tgg1', 'TGPSC Group 1', 'te'), ('tgpsc-group-2', 'tgg2', 'TGPSC Group 2', 'te'), ('appsc-amvi', 'apamvi', 'APPSC AMVI', 'te'), ('appsc-endowment-officer', 'apeo', 'Endowment Officer', 'te'), ('tgpsc-amvi', 'tgamvi', 'TGPSC AMVI', 'te'), ('appsc-analyst-grade-2', 'apan', 'Analyst Grade-II', 'te'), ('appsc-assistant-environmental-engineer', 'apenv', 'Assistant Environmental Engineer', 'te'), ('appsc-assistant-statistical-officer', 'apaso', 'Assistant Statistical Officer', 'te'), ('appsc-forest-range-officer', 'apfro', 'Forest Range Officer', 'te'), ('ap-police-si', 'apsi', 'AP Police SI', 'te'), ('ap-police-constable', 'appc', 'AP Police Constable', 'te'), ('rpf-si', 'rpfsi', 'RPF SI', 'hi'), ('rpf-constable', 'rpfpc', 'RPF Constable', 'hi'), ('ap-dsc', 'apdsc', 'AP DSC', 'te'), ('tg-tet', 'tgtet', 'TG TET', 'te'), ('appsc-hostel-welfare-officer', 'aphwo', 'Hostel Welfare Officer', 'te'), ('appsc-supervisor', 'apsup', 'Supervisor', 'te'), ('appsc-forest-section-officer', 'apfso', 'Forest Section Officer', 'te'), ('appsc-forest-beat-officer', 'apfbo', 'Forest Beat Officer', 'te')]:
            if not os.path.exists(os.path.join(SITE, sub, 'index.html')): continue
            fp = URL + sub + '/'
            for width, name in [(1280, 'desk'), (390, 'phone')]:
                pg = await b.new_page(viewport={'width': width, 'height': 900})
                await pg.add_init_script(REGISTERED); await pg.route('**/formResponse', lambda r: r.fulfill(status=200, body='ok'))
                pg.on('pageerror', lambda e, tag=tag: errors.append(f'{tag} pageerror: {e}'))
                pg.on('console', lambda m, tag=tag: errors.append(f'{tag} console {m.type}: {m.text}') if m.type == 'error' and 'fonts.g' not in m.text and 'ERR_TUNNEL' not in m.text else None)
                await pg.goto(fp); await pg.wait_for_timeout(500)
                assert await pg.evaluate('!document.getElementById("home-static").hidden'), f'{tag} page should open on its home'
                assert h1word in await pg.inner_text('#home-static h1')
                assert await pg.locator(f'[data-act="lang"][data-l="{l2}"]').count() == 1, f'{tag}: {l2} language button missing'
                await pg.screenshot(path=f'{SHOTS}/{tag}-home-{name}.png', full_page=False)
                for v in ['papers','practice','mistakes','about','notes','mocks','sectionals']:
                    await pg.evaluate(f'location.hash="{v}"'); await pg.wait_for_timeout(150)
                    sw = await pg.evaluate('document.documentElement.scrollWidth')
                    if sw > width: errors.append(f'{tag} {name}/{v}: horizontal overflow {sw}>{width}')
                await pg.evaluate('location.hash="papers"'); await pg.wait_for_timeout(150)
                await pg.click('#view [data-act="paperpractice"] >> nth=0'); await pg.wait_for_timeout(150)
                await pg.click('[data-act="pick"][data-i="0"]')
                await pg.screenshot(path=f'{SHOTS}/{tag}-quiz-{name}.png')
                await pg.click(f'[data-act="lang"][data-l="{l2}"]'); await pg.wait_for_timeout(150)
                if l2 == 'ta':   # TNPSC Group 4: Part A is Tamil only, Part B English + Tamil — either way the question shows in Tamil
                    assert await pg.locator('#view .qtext[lang="ta"]').count() >= 1, 'TNPSC question should show in Tamil'
                if l2 == 'kn':   # KEA FDA/SDA: Paper-1 and Computer Knowledge in Kannada + English, General Kannada in Kannada only
                    assert await pg.locator('#view .qtext[lang="kn"]').count() >= 1, 'KEA question should show in Kannada'
                if l2 == 'mr':   # MPSC Group C: every question in Marathi and English
                    assert await pg.locator('#view .qtext[lang="mr"]').count() >= 1, 'MPSC question should show in Marathi'
                if l2 == 'gu':   # GSSSB CCE: Reasoning and Quant in Gujarati + English, the Gujarati section in Gujarati only
                    assert await pg.locator('#view .qtext[lang="gu"]').count() >= 1, 'GSSSB question should show in Gujarati'
                if l2 == 'hi' and tag not in ('epfo', 'jkc', 'jkj', 'mgp', 'chsl'):   # EPFO Q1-20 (General English) and CHSL Q1-25 (English Language) are English only; JKSSB JE Civil, JKSSB Junior Assistant and Meghalaya PSC papers are printed in English only
                    assert await pg.locator('#view .qtext[lang="hi"]').count() >= 1, 'CAPF question should show in Hindi'
                await pg.screenshot(path=f'{SHOTS}/{tag}-quiz-{l2}-{name}.png')
                sw = await pg.evaluate('document.documentElement.scrollWidth')
                if sw > width: errors.append(f'{tag} {name}/quiz-{l2}: horizontal overflow {sw}>{width}')
                await pg.click('[data-act="lang"][data-l="en"]')
                await pg.close()
        # static page
        pg = await b.new_page(viewport={'width': 390, 'height': 900})
        pg.on('pageerror', lambda e: errors.append(f'static pageerror: {e}'))
        await pg.goto(URL + 'papers/appsc-group-2-screening-test-2024-question-paper-with-answers.html')
        sw = await pg.evaluate('document.documentElement.scrollWidth')
        if sw > 390: errors.append(f'static page overflow {sw}')
        # real addresses: direct loads, old #links, deep links through 404.html, question pages, back button
        pg = await b.new_page(viewport={'width': 1280, 'height': 900})
        await pg.add_init_script(REGISTERED); await pg.route('**/formResponse', lambda r: r.fulfill(status=200, body='ok'))
        pg.on('pageerror', lambda e: errors.append(f'paths pageerror: {e}'))
        async def view():
            return await pg.evaluate("""(()=>{ const hub = document.getElementById('hub-static'), home = document.getElementById('home-static');
                if(hub && !hub.hidden) return 'exams'; if(home && !home.hidden) return 'home';
                const h = document.querySelector('#view h1, #view h2'); return h ? h.innerText : '?'; })()""")
        checks = [('appsc-group-1/bank/', '/appsc-group-1/papers/', 'question papers'), ('appsc-group-1/mistakes/', '/appsc-group-1/mistakes/', 'wrong answers'), ('upsc-capf/practice/', '/upsc-capf/practice/', 'quiz'),
                  ('#home', '/appsc-group-2/', 'home'), ('appsc-group-1/#papers', '/appsc-group-1/papers/', 'question papers'),
                  ('upsc-capf/q/c2026a-3/', '/upsc-capf/quiz/', 'Raghu'), ('upsc-capf/?q=c2026a-4', '/upsc-capf/quiz/', 'Ol Chiki'),
                  ('exam/ssc-cpo/', '/exam/ssc-cpo/', 'CPO'), ('appsc-group-2/papers/', '/appsc-group-2/papers/', 'question papers')]
        for path, want, word in checks:
            await pg.goto(URL + path); await pg.wait_for_timeout(700)
            for _ in range(10):   # slow views (the My Mistakes lock, 16 Nov 2026: no longer named in the top bar) get up to 2 s more
                if word in (await view()) or word in await pg.evaluate('document.body.innerText'): break
                await pg.wait_for_timeout(200)
            got = await pg.evaluate('location.pathname')
            txt = await pg.evaluate('document.body.innerText')
            if got != want: errors.append(f'paths: {path} ended at {got}, wanted {want}')
            elif word not in (await view()) and word not in txt: errors.append(f'paths: {path} did not show "{word}"')
        await pg.goto(URL + 'appsc-group-1/'); await pg.wait_for_timeout(500)
        await pg.click('#nav a[data-v="papers"]'); await pg.wait_for_timeout(200)   # Question Bank left the top menu, 8 Nov 2026
        if await pg.evaluate('location.pathname') != '/appsc-group-1/papers/': errors.append('paths: nav click did not change the address')
        await pg.go_back(); await pg.wait_for_timeout(300)
        if await pg.evaluate('location.pathname') != '/appsc-group-1/' or await view() != 'home': errors.append('paths: back button did not return home')
        # papers lists (21 Dec 2026): the answer-first top and FAQ show with the app's paper cards, one heading, and only on the papers view
        _lp = await b.new_page(viewport={'width': 390, 'height': 844}); await _lp.add_init_script(REGISTERED)
        _lp.on('pageerror', lambda e: errors.append(f'papers list pageerror: {e}'))
        await _lp.goto(URL + 'karnataka-fda-sda/papers/'); await _lp.wait_for_timeout(900)
        if not await _lp.is_visible('#papers-static table') or not await _lp.is_visible('#papers-faq') or not await _lp.locator('#view .paper').count(): errors.append('papers list: table, FAQ or paper cards not shown')
        if await _lp.is_visible('#view .page-head'): errors.append('papers list: the heading shows twice')
        if await _lp.evaluate('document.documentElement.scrollWidth > innerWidth + 1'): errors.append('papers list: scrolls sideways on a phone')
        await _lp.evaluate('document.querySelector(\'#nav a[data-v="home"]\').click()'); await _lp.wait_for_timeout(500)
        if await _lp.is_visible('#papers-static') or await _lp.is_visible('#papers-faq') or not await _lp.is_visible('#home-static'): errors.append('papers list: still shown on the exam home')
        await _lp.close()
        await pg.goto(URL + 'upsc-capf/q/c2026a-3.html'); await pg.wait_for_timeout(300)
        if 'Raghu Rai' not in await pg.inner_text('main'): errors.append('question page: text missing')
        await pg.click('text=Answer it in the practice app'); await pg.wait_for_timeout(800)
        for _ in range(15):   # the pass check runs first (papers, then the quiz); on a slow machine it takes over a second (16 Nov 2026)
            if await pg.evaluate('location.pathname') == '/upsc-capf/quiz/': break
            await pg.wait_for_timeout(200)
        if await pg.evaluate('location.pathname') != '/upsc-capf/quiz/': errors.append('question page: practice link did not open the quiz')
        # an exam page carries only its own heading; "All exams" goes back to the start page
        await pg.goto(URL + 'appsc-group-1/'); await pg.wait_for_timeout(400)
        raw = open(os.path.join(SITE, 'appsc-group-1', 'index.html'), encoding='utf-8').read()
        markup = raw.split('<body>')[1].split('<script')[0]
        if 'id="hub-static"' in raw or markup.count('<h1') != 1: errors.append('appsc-group-1/: should have one h1 and no exam list')
        await pg.click('#nav a[href="/"]'); await pg.wait_for_timeout(800)
        if await pg.evaluate('location.pathname') != '/' or await view() != 'exams': errors.append('All exams link from an exam page did not open the start page')
        # every PDF in the sitemap exists
        import re as _re
        for u in _re.findall(r'<loc>https?://[^/]+/([^<]*\.pdf)</loc>', open(os.path.join(SITE, 'sitemap.xml')).read()):
            f = os.path.join(SITE, u)
            if not os.path.exists(f) or open(f, 'rb').read(4) != b'%PDF': errors.append(f'missing PDF {u} (run tools/pdfs.py)')
        # ?test=<paper>: a full timed mock test of that paper, from the mock-test pages
        for path, n in (('ts-police-si/?test=s2022', 191), ('appsc-group-2/?test=s2024', 143)):
            await pg.goto(URL + path); await pg.wait_for_timeout(700)
            if not (await pg.evaluate('location.pathname')).endswith('/quiz/'): errors.append(f'{path}: did not open the mock test')
            elif str(n) not in await pg.inner_text('main'): errors.append(f'{path}: mock test does not show {n} questions')
        for rel in ('ts-police-si/mock-test.html', 'appsc-group-2/mock-test.html', 'appsc-group-2-notification-2026.html', 'appsc-group-1-notification-2026.html'):
            raw = open(os.path.join(SITE, rel), encoding='utf-8').read()
            for h in _re.findall(r'href="(/[^"#:?]*)', raw):
                f = os.path.join(SITE, h.lstrip('/'))
                if not (os.path.isfile(f) or os.path.isfile(os.path.join(f, 'index.html'))): errors.append(f'{rel}: broken link {h}')
        # every exam home: three tiles (PYQs, mock tests, sectional tests), each a page of its own; no question of the day there
        smx = open(os.path.join(SITE, 'sitemap.xml')).read()
        for sub in ('ts-police-si', 'ts-police-constable', 'appsc-group-2', 'appsc-group-1', 'upsc-capf', 'upsc-cds', 'upsc-ese', 'upsc-nda', 'upsc-epfo', 'ssc-cgl', 'ssc-mts', 'ssc-chsl', 'rrb-ntpc', 'ssc-gd-constable', 'tnpsc-group-4', 'karnataka-fda-sda', 'karnataka-gpstr', 'karnataka-cst', 'kea-ao-aao', 'karnataka-police-si', 'karnataka-police-constable', 'kpsc-kas', 'mpsc-group-c', 'gsssb-cce', 'upsssc-inter-level', 'ugc-net', 'uppsc-ro-aro', 'ukpsc-lower-pcs', 'cg-vyapam-group-2', 'opsc-aso', 'osssc-lab-technician', 'olm', 'wbpsc-ido', 'dsssb', 'jkssb-je-civil', 'jkssb-junior-assistant', 'kfd-beat-forester', 'kerala-psc', 'rajasthan-rssb', 'ap-pgecet', 'ap-edcet', 'ap-ecet', 'ap-icet', 'upsc-legal-recruitment', 'upsc-geophysics-recruitment', 'upsc-homoeopathy-medical-officer', 'upsc-administrative-officer', 'cpwd-architect', 'upsc-scientist-b-civil', 'upsc-gdmo-delhi', 'upsc-assistant-director-cost', 'upsc-msme-assistant-director', 'upsc-chemist-recruitment', 'upsc-geology-recruitment', 'upsc-adco-investigator', 'dgca-air-safety-officer', 'esic-junior-engineer', 'upsc-ayurveda-medical-officer', 'upsc-data-processing-assistant', 'esic-nursing-officer', 'dgca-ado', 'ib-dcio-tech', 'upsc-drugs-inspector', 'clat', 'jee-main', 'wbjee', 'wbpsc-clerkship', 'wbcs', 'jk-police-constable', 'tg-icet', 'ailet', 'cbse-board', 'tg-high-court', 'kcet', 'gate', 'jee-advanced', 'htet', 'keam', 'ap-eapcet', 'rpsc-ras', 'meghalaya-psc', 'tgpsc-hmwssb-manager', 'tgpsc-group-1', 'tgpsc-group-2', 'appsc-amvi', 'tgpsc-amvi', 'appsc-endowment-officer', 'ap-high-court', 'appsc-analyst-grade-2', 'appsc-assistant-environmental-engineer', 'appsc-assistant-engineer', 'appsc-assistant-executive-engineer', 'appsc-assistant-statistical-officer', 'appsc-forest-range-officer', 'ap-police-si', 'ap-police-constable', 'rpf-si', 'rpf-constable', 'ap-dsc', 'tg-tet', 'appsc-hostel-welfare-officer', 'appsc-supervisor', 'appsc-forest-section-officer', 'appsc-forest-beat-officer'):
            for rel in (f'{sub}/pyqs.html', f'{sub}/mock-test.html', f'{sub}/sectional-tests.html'):
                if not os.path.isfile(os.path.join(SITE, rel)): errors.append(f'missing {rel}'); continue
                body = open(os.path.join(SITE, rel), encoding='utf-8').read()
                if rel.endswith('sectional-tests.html'):   # SEO roadmap, 13 Dec 2026: Google skips the sectional lists; they leave the sitemap
                    if f'/{rel}</loc>' in smx: errors.append(f'{rel} still in sitemap')
                    if '<meta name="googlebot" content="noindex,follow">' not in body: errors.append(f'{rel}: no googlebot noindex')
                elif f'/{rel}</loc>' not in smx: errors.append(f'{rel} not in sitemap')
                if 'Payments open soon' in body or 'stays free' in body or 'Read with answers (free)' in body or 'download>PDF' in body:
                    errors.append(f'{rel}: says something is free or offers a free PDF')
                if '<h2>Plans</h2>' not in body or 'All-in-One Pass' not in body: errors.append(f'{rel}: no plans table')
                if 'Free trial' in body or 'days free' in body.lower(): errors.append(f'{rel}: still offers a free trial')
                free_ = rel.startswith(('ts-police-si/', 'ts-police-constable/'))   # TS Police papers are free to attempt (Anil, 28 Oct 2026; again from 24 Nov 2026)
                if ('?sec=' in body or '?practice=' in body or '?test=' in body) and not free_ and 'class="lk"' not in body: errors.append(f'{rel}: PYQ buttons show no lock')
                if free_ and rel.endswith('pyqs.html') and 'Free: attempt every' not in body and 'Free: attempt the Prelims 2022 paper' not in body: errors.append(f'{rel}: free TS Police papers not announced')
                if rel == 'ts-police-si/pyqs.html' and ('href="/ts-police-si/?practice=s2023d"><span class="lk"' not in body or 'href="/ts-police-si/?practice=s2022"><span class="lk"' in body):   # Anil, 6 Dec 2026: SI Mains papers in the pass, Prelims free
                    errors.append(f'{rel}: the Mains papers should carry a lock and the Prelims paper none')
                if rel.endswith('pyqs.html') and ('Attempt as a timed test' in body or 'Practise question by question' in body or 'Attempt this paper</a>' not in body): errors.append(f'{rel}: papers should have one "Attempt this paper" button')
                for h in _re.findall(r'href="(/[^"#:?]*)', open(os.path.join(SITE, rel), encoding='utf-8').read()):
                    f = os.path.join(SITE, h.lstrip('/'))
                    if not (os.path.isfile(f) or os.path.isfile(os.path.join(f, 'index.html'))): errors.append(f'{rel}: broken link {h}')
            await pg.goto(URL + sub + '/'); await pg.wait_for_timeout(400)
            nt = await pg.locator('#home-static .etiles .etile:not(.etile-sm)').count()
            want = {'appsc-group-1': 6, 'tgpsc-group-1': 5}.get(sub, 3)   # APPSC Group-1: Prelims 3 + Mains 3; TGPSC Group-I: Prelims 3 + Mains 2 (questions only)
            # Anil, 16 Nov 2026: plus card 04 My Mistakes (every exam, mock-only ones too), 05 Notification (when the exam has a page), 06 Books (when it has books)
            want += await pg.locator('#home-static .etile .etile-hd.eh4, #home-static .etile .etile-hd.eh5, #home-static .etile .etile-hd.eh6, #home-static .etile .etile-hd.eh7').count()
            # Anil, 29 Nov 2026: 07 Answer key 2026 (TS Police SI only): free PDF of the Learn with Anil key + marks checker
            if sub == 'ts-police-si' and not await pg.locator('#home-static .etile-hd.eh7 ~ .etile-acts a[href="/ts-police-si-answer-key-2026-booklet-d.pdf"]').count(): errors.append('ts-police-si: no answer-key PDF tile')
            # Anil, 20 Dec 2026: the same tile for the TS Police Constable key (booklet B)
            if sub == 'ts-police-constable' and not await pg.locator('#home-static .etile-hd.eh7 ~ .etile-acts a[href="/ts-police-constable-answer-key-2026-booklet-b.pdf"]').count(): errors.append('ts-police-constable: no answer-key PDF tile')
            if sub == 'upsc-epfo' and not await pg.locator('#home-static .etile-hd.eh7 ~ .etile-acts a[href="/upsc-epfo-apfc-answer-key-2026-series-b.pdf"]').count(): errors.append('upsc-epfo: no answer-key PDF tile')   # 20 Dec 2026
            if not await pg.locator('#home-static .etile-hd.eh4').count(): errors.append(f'{sub}: no My Mistakes card')
            if not await pg.locator('#home-static .etile-hd.eh5').count(): errors.append(f'{sub}: no Notification card')   # every exam has one (16 Nov 2026)
            if nt != want: errors.append(f'{sub}: {nt} main tiles on the exam home, expected {want}')
            if await pg.locator('#qotd-home').count(): errors.append(f'{sub}: question of the day should only be on the start page')
            for h in await pg.eval_on_selector_all('#home-static .etiles a', 'els => els.map(e => e.getAttribute("href"))'):
                if h.startswith('#') or h.startswith(('https://wa.me/', 'https://t.me/', 'https://whatsapp.com/channel/')): continue   # card 06 Books asks Anil on WhatsApp; channel strips (30 Nov 2026)
                f = os.path.join(SITE, h.split('#')[0].lstrip('/'))
                if not (os.path.isfile(f) or os.path.isfile(os.path.join(f, 'index.html'))): errors.append(f'{sub}: tile links to missing {h}')
        # every previous paper runs with a countdown timer (1 minute per question), also question by question
        for path in ('appsc-group-2/?practice=s2024', 'appsc-group-1/?practice=p2023a'):
            await pg.goto(URL + path); await pg.wait_for_timeout(1500)
            if (await pg.evaluate('location.pathname')).endswith('/quiz/'):
                t = await pg.inner_text('#timer')
                if t.count(':') != 2: errors.append(f'{path}: no countdown timer (shows {t})')
                # the student can switch the timer off (the clock pauses) and on again
                if not await pg.locator('[data-act="timertoggle"][aria-checked="true"].on').count(): errors.append(f'{path}: no timer on/off button')
                else:
                    await pg.click('[data-act="timertoggle"]'); t1 = await pg.inner_text('#timer'); await pg.wait_for_timeout(2200)
                    if await pg.inner_text('#timer') != t1 or not await pg.locator('#timer.off').count(): errors.append(f'{path}: timer kept running after switching it off')
                    await pg.click('[data-act="timertoggle"]'); await pg.wait_for_timeout(2200)
                    if await pg.inner_text('#timer') == t1: errors.append(f'{path}: timer did not restart after switching it on')
        # study material (APPSC Mains books) only on the APPSC Group 1 / Group 2 pages
        for sub, want in (('appsc-group-2', True), ('appsc-group-1', True), ('upsc-epfo', True), ('ts-police-si', True), ('upsc-capf', False)):   # ts-police-si: TG FSL Computers book (fslcs-en) since 22 Dec 2026; upsc-epfo: EPFO Current Affairs 2026 book since 17 Nov 2026
            raw = open(os.path.join(SITE, sub, 'index.html'), encoding='utf-8').read()
            has = 'class="card notes-promo"' in raw or 'data-v="notes">Study Material' in raw
            if has != want: errors.append(f'{sub}: study material {"missing" if want else "shown"}')
            # exams without books: the Books tile opens /<exam>/notes/, the "not uploaded yet" view with the urgent WhatsApp note (16 Nov 2026)
            dd = os.path.join(SITE, sub, 'data')
            dj = ''.join(open(os.path.join(dd, f), encoding='utf-8').read() for f in os.listdir(dd) if f.endswith('.js')) if not want and os.path.isdir(dd) else ''
            if not want and not (os.path.exists(os.path.join(SITE, sub, 'notes', 'index.html')) and '"booksSoon":true' in dj):
                errors.append(f'{sub}: no "books not uploaded yet" page behind the Books tile')
        # help & grievance page: exists, in the sitemap, linked from footers, form posts a grievance and shows the ticket
        if '/help.html</loc>' not in open(os.path.join(SITE, 'sitemap.xml')).read(): errors.append('help.html not in sitemap')
        if 'href="/help.html"' not in open(os.path.join(SITE, 'appsc-group-1', 'index.html'), encoding='utf-8').read(): errors.append('app footer has no Help & grievances link')
        if '/funders.html</loc>' not in open(os.path.join(SITE, 'sitemap.xml')).read(): errors.append('funders.html not in sitemap')
        if 'href="/funders.html"' not in open(os.path.join(SITE, 'index.html'), encoding='utf-8').read(): errors.append('home page has no Fund this project link')
        _fp = open(os.path.join(SITE, 'funders.html'), encoding='utf-8').read()
        if 'wa.me/' not in _fp or 'instagram.com/learn_with_anil06' not in _fp: errors.append('funders.html: no WhatsApp/Instagram contact')   # Instagram replaced the email, 22 Nov 2026
        if 'src="/og-funders.jpg"' not in _fp: errors.append('funders.html: poster not shown on the page')
        if 'data-l="te"' not in _fp or 'data-l="hi"' not in _fp or 'class="hero"' not in _fp: errors.append('funders.html: no EN/HI/TE switch or hero')
        if '/og-funders.jpg"' not in _fp or not os.path.exists(os.path.join(SITE, 'og-funders.jpg')): errors.append('funders.html: no og:image')
        hp = await b.new_page(viewport={'width': 390, 'height': 900})
        async def griev(route):
            import json as _j
            body = _j.loads(route.request.post_data or '{}')
            ok = body.get('action') == 'grievance' and body.get('category') and len(body.get('message', '')) >= 10
            await route.fulfill(status=200, content_type='application/json', body=_j.dumps({'ok': True, 'ticket': 'LWA-261025-001'} if ok else {'ok': False, 'error': 'bad'}))
        await hp.route(PAY_API, griev)
        await hp.goto(URL + 'help.html'); await hp.wait_for_timeout(300)
        await hp.fill('#gForm [name=name]', 'Test Student'); await hp.fill('#gForm [name=phone]', '9876543210')
        await hp.fill('#gForm [name=message]', 'My pass did not open after paying.'); await hp.click('#gForm button[type=submit]'); await hp.wait_for_timeout(800)
        if 'LWA-261025-001' not in await hp.inner_text('#gMsg'): errors.append('help.html: grievance form did not show a ticket number')
        sw = await hp.evaluate('document.documentElement.scrollWidth')
        if sw > 390: errors.append(f'help.html overflow {sw}')
        await hp.close()
        # practice papers do not close at time-up; a test in progress survives a reload
        tp = await b.new_page(viewport={'width': 1280, 'height': 900}); await tp.add_init_script(REGISTERED)
        await tp.goto(URL + 'appsc-group-2/?practice=s2024'); await tp.wait_for_timeout(1200)
        await tp.click('[data-act="pick"][data-i="0"]'); await tp.wait_for_timeout(200)
        await tp.reload(); await tp.wait_for_timeout(1500)
        if not (await tp.evaluate('location.pathname')).endswith('/quiz/') or 'Question' not in await tp.inner_text('main'): errors.append('reload during a practice paper lost the paper')
        # pretend the paper's time ran out long ago: a practice paper stays open, the extra time shows as +m:ss
        await tp.goto(URL + 'help.html'); await tp.wait_for_timeout(300)
        await tp.evaluate('(()=>{const k=Object.keys(localStorage).find(k=>k.endsWith("-quiz-v1")); const v=JSON.parse(localStorage.getItem(k)); v.QZ.t0-=1e7; localStorage.setItem(k, JSON.stringify(v));})()')
        await tp.goto(URL + 'appsc-group-2/quiz/'); await tp.wait_for_timeout(2500)
        if not (await tp.evaluate('location.pathname')).endswith('/quiz/') or not (await tp.inner_text('#timer')).startswith('+'): errors.append('practice paper closed at time-up (should stay open with +extra time)')
        # pick one answer without pressing "Check answer", then End quiz: the result page, not some other page
        await tp.goto(URL + 'appsc-group-2/?practice=s2024'); await tp.wait_for_timeout(1500)
        if await tp.locator('[data-act="pick"]').count():
            await tp.click('[data-act="pick"][data-i="1"]'); await tp.click('[data-act="finish"]'); await tp.wait_for_timeout(800)
            if not (await tp.evaluate('location.pathname')).endswith('/result/'): errors.append('End quiz after picking one answer did not show the result')
            # the result page asks (optionally) to share the website with a friend (Anil, 28 Oct 2026)
            if not await tp.locator('.share-card [data-act="sitewa"]').count(): errors.append('result page: no "share the website" button')
            await tp.evaluate('window.open=(u)=>{window.__wa=u;return null}')
            await tp.click('.share-card [data-act="sitewa"]')
            wa = await tp.evaluate('window.__wa||""')
            if 'utm_source%3Dfriend' not in wa and 'utm_source=friend' not in wa: errors.append(f'share-the-website link has no utm tag: {wa[:120]}')
            if await tp.locator('.happy').count(): errors.append('a 1-question result shows the "Great score" card')
            # a good score (Anil, 12 Nov 2026): the "Great score" card with a ready score-card image replaces the plain share card
            await tp.evaluate('''(()=>{ const qs = (window.LWA_DATA||JSON.parse(document.getElementById("lwa-data").textContent)).questions
                  .filter(q=>Array.isArray(q.a)&&q.a.length&&q.o).slice(0,10), ans = {};
                qs.forEach(q=>{ ans[q.id] = q.a[0]; });
                const k = Object.keys(localStorage).find(k=>k.endsWith("-quiz-v1")) || "lwa-appsc-g2-quiz-v1";
                localStorage.setItem(k, JSON.stringify({at: Date.now(), QZ: {title: "Smoke good score", mode: "practice", source: "", ids: qs.map(q=>q.id), i: 0,
                  ans, chk: {}, rev: {}, mark: {}, t0: Date.now(), limit: 600, tryPaper: ""}})); })()''')
            await tp.goto(URL + 'appsc-group-2/quiz/'); await tp.wait_for_timeout(1500)
            await tp.click('[data-act="finish"]'); await tp.wait_for_timeout(2500)
            if not await tp.locator('.happy [data-act="scoreimg"]').count(): errors.append('good score: no "Great score" card with the score-card button')
            elif not (await tp.get_attribute('.happy .hcard', 'src') or '').startswith('data:image/'): errors.append('good score: the score-card preview image was not made')
            if await tp.locator('.share-card').count(): errors.append('good score: the plain share card is still shown as well')
        # registering no longer opens the "please share" pop-up (it waits for a good score)
        jp = await b.new_page(viewport={'width': 390, 'height': 800})
        await jp.route('**/formResponse', lambda r: r.fulfill(status=200, body='ok'))
        await jp.goto(URL + 'appsc-group-2/#join'); await jp.wait_for_timeout(900)
        if await jp.locator('#joinForm').count():
            for k, v in (('name', 'Share Test'), ('phone', '9123456700'), ('email', 'st@example.com'), ('district', 'Guntur')):
                await jp.fill(f'#joinForm [name="{k}"]', v)
            await jp.select_option('#joinForm [name="state"]', 'Andhra Pradesh')
            await jp.check('#joinForm [name="ok"]'); await jp.click('#joinForm [type="submit"]'); await jp.wait_for_timeout(6000)
            if await jp.locator('#askshare').count(): errors.append('registering still opens the "please share" pop-up')
        await jp.close()
        await tp.evaluate('localStorage.removeItem("lwa-appsc-g2-quiz-v1")')
        # the last question always has a Submit button below it
        await tp.goto(URL + 'appsc-group-2/?practice=s2024'); await tp.wait_for_timeout(1500)
        n = await tp.locator('[data-act="jump"]').count()
        if n:
            await tp.click(f'[data-act="jump"][data-i="{n-1}"]'); await tp.wait_for_timeout(300)
            if not await tp.locator('.qnav [data-act="finish"]').count(): errors.append('last question has no Submit button below it')
            await tp.click('.qnav [data-act="finish"]'); await tp.wait_for_timeout(600)
        await tp.evaluate('localStorage.removeItem("lwa-appsc-g2-quiz-v1")')
        # leaving the test (other app/tab) pauses the clock; coming back starts it again from the same time
        await tp.goto(URL + 'ts-police-si/?sec=ari'); await tp.wait_for_timeout(1500)
        t1 = await tp.inner_text('#timer')
        await tp.evaluate('Object.defineProperty(document, "hidden", {value: true, configurable: true}); document.dispatchEvent(new Event("visibilitychange"))')
        await tp.wait_for_timeout(4000)
        await tp.evaluate('Object.defineProperty(document, "hidden", {value: false, configurable: true}); document.dispatchEvent(new Event("visibilitychange"))')
        await tp.wait_for_timeout(600); t2 = await tp.inner_text('#timer')
        secs = lambda t: sum(int(x) * 60 ** i for i, x in enumerate(reversed(t.split(':'))))
        if secs(t1) - secs(t2) > 3: errors.append(f'timer kept running while the student was away ({t1} -> {t2})')
        await tp.evaluate('localStorage.clear()'); await tp.goto(URL + 'upsc-epfo/quiz/'); await tp.wait_for_timeout(1200)
        if not (await tp.evaluate('location.pathname')).endswith('/papers/'): errors.append('quiz page with no open test should show the papers list')
        await tp.close()
        # llms.txt (summary for AI assistants) lists every exam, and every link in it is a real page
        lt = open(os.path.join(SITE, 'llms.txt'), encoding='utf-8').read()
        for h in _re.findall(r'https://learnwithanil\.in/([^\s)]*)', lt):
            f = os.path.join(SITE, h)
            if h and not (os.path.isfile(f) or os.path.isfile(os.path.join(f, 'index.html'))): errors.append(f'llms.txt: broken link /{h}')
        epm = open(os.path.join(SITE, 'upsc-epfo', 'mock-test.html'), encoding='utf-8').read()
        if 'Current Affairs Test 3' not in epm or 'bk-epfoca-1' not in epm: errors.append('upsc-epfo/mock-test.html: the three Current Affairs tests are missing')   # 17 Nov 2026
        for _m in ('bk-epfoca-1', 'bk-epfoca-2', 'bk-epfoca-3'):
            if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'upsc-epfo', 'mk'))): errors.append(f'upsc-epfo/mk: sealed {_m} missing')
        if 'Sankalpa EPFO' not in epm or '?buy=mock' in epm or '₹199' in epm: errors.append('upsc-epfo/mock-test.html: should sell Sankalpa EPFO through the All-in-One Pass, with no separate price')   # Sankalpa EPFO live since 16 Nov 2026 (was "coming soon")
        dsm = open(os.path.join(SITE, 'ap-dsc', 'mock-test.html'), encoding='utf-8').read()   # Akshara DSC (AP DSC test series), live since 17 Nov 2026
        if 'Akshara DSC' not in dsm or '?buy=mock' in dsm: errors.append('ap-dsc/mock-test.html: should show the Akshara DSC series in the All-in-One Pass')
        if dsm.count('class="ptile has-ph pmock') != 16 or dsm.count('-mock-test.html"') < 16 or 'id="mock-sa-social-studies"' not in dsm or dsm.count('src="/dsc-post-') != 16:   # post tiles with photos (Anil, 17 Nov 2026)
            errors.append('ap-dsc/mock-test.html: should show the 16 post tiles with photos, each opening its own test-series page')
        for _s, _need in (('sa-social-studies', ['bk-dscmk-sass-1', 'part=socm', '?test=sass25', '?test=sass25c']), ('sgt', ['bk-dscmk-sgt-1', '?test=sgt25a']),
                          ('sa-hindi', ['?test=sahin25', 'coming soon']), ('principal', ['coming soon'])):   # one test-series page per post (Anil, 17 Nov 2026)
            _f = os.path.join(SITE, 'ap-dsc', _s + '-mock-test.html')
            if not os.path.exists(_f): errors.append(f'ap-dsc/{_s}-mock-test.html missing'); continue
            _t = open(_f, encoding='utf-8').read()
            for _x in _need:
                if _x not in _t: errors.append(f'ap-dsc/{_s}-mock-test.html: {_x!r} missing')
            if _s != 'sa-social-studies' and 'bk-dscmk-sass-1' in _t: errors.append(f'ap-dsc/{_s}-mock-test.html shows the SA Social mock')
        dsh = open(os.path.join(SITE, 'ap-dsc', 'index.html'), encoding='utf-8').read()   # one tile per AP DSC post (Anil, 17 Nov 2026)
        if dsh.count('.pgrid{') != 1: errors.append('ap-dsc: a second .pgrid rule in the app CSS (it breaks the test question palette)')
        _npt = len(_re.findall(r'class="ptile has-ph(?: soon)?"', dsh))
        if _npt: errors.append(f'ap-dsc: {_npt} post tiles on the exam home; they belong only inside the Mock tests tile (Anil, 17 Nov 2026)')
        for _s, _need in (('sgt', ['bk-dscmk-sgt-1', '?practice=sgt25a']), ('sa-social-studies', ['bk-dscmk-sass-1', '?practice=sass25', '?practice=sass25b', '?practice=sass25c', 'part=socm']),
                          ('sa-hindi', ['?practice=sahin25']), ('principal', ['coming soon'])):
            _f = os.path.join(SITE, 'ap-dsc', _s + '.html')
            if not os.path.exists(_f): errors.append(f'ap-dsc/{_s}.html missing'); continue
            _t = open(_f, encoding='utf-8').read()
            for _x in _need:
                if _x not in _t: errors.append(f'ap-dsc/{_s}.html: {_x!r} missing')
            if _s != 'sa-social-studies' and 'bk-dscmk-sass-1' in _t: errors.append(f'ap-dsc/{_s}.html shows the SA Social mock')
        for _m in ('bk-dscmk-sgt-1', 'bk-dscmk-sass-1'):
            if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'ap-dsc', 'mk'))): errors.append(f'ap-dsc/mk: sealed {_m} missing')
        anm = open(os.path.join(SITE, 'appsc-analyst-grade-2', 'mock-test.html'), encoding='utf-8').read()   # Pariksha Lab (APPSC Analyst Grade-II Paper II), live since 17 Nov 2026
        if 'Pariksha Lab' not in anm or '?buy=mock' in anm: errors.append('appsc-analyst-grade-2/mock-test.html: should show the Pariksha Lab series in the All-in-One Pass')
        mgc = open(os.path.join(SITE, 'mpsc-group-c', 'mock-test.html'), encoding='utf-8').read()   # Sahyadri Group-C (MPSC Group C), Mocks 2-3 since 22 Nov 2026
        if 'Sahyadri Group-C' not in mgc or '?buy=mock' in mgc: errors.append('mpsc-group-c/mock-test.html: should show the Sahyadri Group-C series in the All-in-One Pass')
        for _n in range(1, 9):   # Sahyadri Mocks 1-8 live (Mock 8 since 6 Dec 2026)
            if not any(f.startswith(f'bk-mgcmk-{_n}-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'mpsc-group-c', 'mk'))): errors.append(f'mpsc-group-c/mk: sealed bk-mgcmk-{_n} missing')
        ksp = open(os.path.join(SITE, 'karnataka-police-constable', 'mock-test.html'), encoding='utf-8').read()   # Abhaya KSP (KSP Constable), Mocks 1-3 live since 26 Dec 2026
        if 'Abhaya KSP' not in ksp or '?buy=mock' in ksp: errors.append('karnataka-police-constable/mock-test.html: should show the Abhaya KSP series in the All-in-One Pass')
        for _n in (1, 2, 3):   # Abhaya KSP Mocks 1-3 live
            if not any(f.startswith(f'bk-kspcmk-{_n}-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'karnataka-police-constable', 'mk'))): errors.append(f'karnataka-police-constable/mk: sealed bk-kspcmk-{_n} missing')
        kbf = open(os.path.join(SITE, 'kfd-beat-forester', 'mock-test.html'), encoding='utf-8').read()   # Vanasiri KFD (Karnataka Beat Forester), Mocks 1-3 live since 1 Jan 2027, 4-10 since 2 Jan 2027
        if 'Vanasiri KFD' not in kbf or '?buy=mock' in kbf: errors.append('kfd-beat-forester/mock-test.html: should show the Vanasiri KFD series in the All-in-One Pass')
        for _n in range(1, 11):   # Grameen Grade A (NABARD) Mocks 1-10 live
            if not any(f.startswith(f'bk-nbmk-{_n}-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'nabard-grade-a', 'mk'))): errors.append(f'nabard-grade-a/mk: sealed bk-nbmk-{_n} missing')
        for _n in range(1, 11):   # Vanasiri KFD Mocks 1-10 live
            if not any(f.startswith(f'bk-kbfmk-{_n}-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'kfd-beat-forester', 'mk'))): errors.append(f'kfd-beat-forester/mk: sealed bk-kbfmk-{_n} missing')
        for _n in (1, 2, 3):   # Pariksha Lab Mocks 1-3 live (Mocks 2-3 since 22 Nov 2026)
            if not any(f.startswith(f'bk-anmk-{_n}-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'appsc-analyst-grade-2', 'mk'))): errors.append(f'appsc-analyst-grade-2/mk: sealed bk-anmk-{_n} missing')
        aee = open(os.path.join(SITE, 'appsc-assistant-environmental-engineer', 'mock-test.html'), encoding='utf-8').read()   # Harita AEE (APPSC AEE Paper II), live since 18 Nov 2026
        if 'Harita AEE' not in aee or '?buy=mock' in aee: errors.append('appsc-assistant-environmental-engineer/mock-test.html: should show the Harita AEE series in the All-in-One Pass')
        for _n in range(1, 7):   # Mocks 4-6 live since 22 Nov 2026
            if not any(f.startswith(f'bk-aeemk-{_n}-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'appsc-assistant-environmental-engineer', 'mk'))): errors.append(f'appsc-assistant-environmental-engineer/mk: sealed bk-aeemk-{_n} missing')
        for _d, _p in (('ssc-je', 'bk-sscje'), ('rrb-je', 'bk-rrbje')):   # subject-wise technical tests, live since 27 Dec 2026
            _t = open(os.path.join(SITE, _d, 'mock-test.html'), encoding='utf-8').read(); _s = open(os.path.join(SITE, _d, 'sectional-tests.html'), encoding='utf-8').read()
            for _b in 'cem':
                if f'?mock={_p}-{_b}' not in _t: errors.append(f'{_d}/mock-test.html: no link to {_p}-{_b}')
                if _s.count(f'?mock={_p}-{_b}') < 10: errors.append(f'{_d}/sectional-tests.html: fewer than 10 subjects for {_p}-{_b}')
                if not any(f.startswith(f'{_p}-{_b}-') for f in os.listdir(os.path.join(SITE, _d, 'mk'))): errors.append(f'{_d}/mk: sealed {_p}-{_b} missing')
        _t = open(os.path.join(SITE, 'appsc-assistant-executive-engineer', 'mock-test.html'), encoding='utf-8').read()   # APPSC AEE (Assistant Executive Engineer) Paper II, live since 27 Dec 2026
        if 'APPSC AEE Test Series' not in _t or '?buy=mock' in _t: errors.append('appsc-assistant-executive-engineer/mock-test.html: should show the APPSC AEE series in the All-in-One Pass')
        for _m in ('bk-aexemk-1', 'bk-aexemk-2'):
            if f'?mock={_m}' not in _t: errors.append(f'appsc-assistant-executive-engineer/mock-test.html: no link to {_m}')
            if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'appsc-assistant-executive-engineer', 'mk'))): errors.append(f'appsc-assistant-executive-engineer/mk: sealed {_m} missing')
        for _d, _ids in (('kpsc-kas', ('bk-kasmk-2a', 'bk-kasmk-2b')), ('karnataka-police-si', ('bk-kpsimk-2',)), ('appsc-amvi', ('bk-amvimk-5',))):   # live since 28 Dec 2026
            _t = open(os.path.join(SITE, _d, 'mock-test.html'), encoding='utf-8').read()
            for _m in _ids:
                if f'?mock={_m}' not in _t: errors.append(f'{_d}/mock-test.html: no link to {_m}')
                if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, _d, 'mk'))): errors.append(f'{_d}/mk: sealed {_m} missing')
        amv = open(os.path.join(SITE, 'appsc-amvi', 'mock-test.html'), encoding='utf-8').read()   # Chakra AMVI (APPSC AMVI Paper II), live since 22 Nov 2026
        if 'Chakra AMVI' not in amv or '?buy=mock' in amv: errors.append('appsc-amvi/mock-test.html: should show the Chakra AMVI series in the All-in-One Pass')
        if not any(f.startswith('bk-amvimk-1-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'appsc-amvi', 'mk'))): errors.append('appsc-amvi/mk: sealed bk-amvimk-1 missing')
        if not any(f.startswith('bk-asomk-1-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'appsc-assistant-statistical-officer', 'mk'))): errors.append('appsc-assistant-statistical-officer/mk: sealed bk-asomk-1 missing')
        fro = open(os.path.join(SITE, 'appsc-forest-range-officer', 'mock-test.html'), encoding='utf-8').read()   # Nallamala FRO (APPSC FRO General Forestry I & II), live since 27 Nov 2026
        if 'Nallamala FRO' not in fro or '?buy=mock' in fro: errors.append('appsc-forest-range-officer/mock-test.html: should show the Nallamala FRO series in the All-in-One Pass')
        for _m in ('bk-nlmk-1a', 'bk-nlmk-1b'):
            if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'appsc-forest-range-officer', 'mk'))): errors.append(f'appsc-forest-range-officer/mk: sealed {_m} missing')
        for _d, _nm, _ids in (('upsc-cds', 'Shaurya CDS', tuple(f'bk-srcds-{i}{x}' for i in (1, 2, 3, 4, 5, 6) for x in 'abc')), ('upsc-nda', 'Parakram NDA', tuple(f'bk-prnda-{i}{x}' for i in (1, 2, 3, 4, 5) for x in 'ab'))):   # Mock 1 live since 27 Nov 2026; NDA Mocks 2 to 5, CDS Mocks 3 to 6 since 2 Jan 2027
            _t = open(os.path.join(SITE, _d, 'mock-test.html'), encoding='utf-8').read()
            if _nm not in _t or '?buy=mock' in _t: errors.append(f'{_d}/mock-test.html: should show the {_nm} series in the All-in-One Pass')
            for _m in _ids:
                if f'?mock={_m}' not in _t: errors.append(f'{_d}/mock-test.html: no link to {_m}')
                if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, _d, 'mk'))): errors.append(f'{_d}/mk: sealed {_m} missing')
        _t = open(os.path.join(SITE, 'tgpsc-endowment-officer', 'mock-test.html'), encoding='utf-8').read()   # Devadaya EO (Telangana Endowment EO), mock-only, live since 22 Dec 2026
        if 'Devadaya EO' not in _t: errors.append('tgpsc-endowment-officer/mock-test.html: should show the Devadaya EO series')
        for _m in ('bk-tgeomk-1a', 'bk-tgeomk-1b'):
            if f'?mock={_m}' not in _t: errors.append(f'tgpsc-endowment-officer/mock-test.html: no link to {_m}')
            if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'tgpsc-endowment-officer', 'mk'))): errors.append(f'tgpsc-endowment-officer/mk: sealed {_m} missing')
        _t = open(os.path.join(SITE, 'appsc-supervisor', 'mock-test.html'), encoding='utf-8').read()   # APPSC Supervisor Grade-I series, live since 26 Dec 2026
        if 'APPSC Supervisor Grade-I Test Series' not in _t or '?buy=mock' in _t: errors.append('appsc-supervisor/mock-test.html: should show the Supervisor Grade-I series in the All-in-One Pass')
        for _m in ('bk-supmk-1a', 'bk-supmk-1b', 'bk-supmk-2a', 'bk-supmk-2b'):
            if f'?mock={_m}' not in _t: errors.append(f'appsc-supervisor/mock-test.html: no link to {_m}')
            if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'appsc-supervisor', 'mk'))): errors.append(f'appsc-supervisor/mk: sealed {_m} missing')
        _t = open(os.path.join(SITE, 'tgpsc-mpso-aso', 'mock-test.html'), encoding='utf-8').read()   # Ganana MPSO-ASO (TGPSC MPSO / ASO), mock-only, live since 20 Dec 2026
        if 'Ganana MPSO-ASO' not in _t or '?buy=mock' in _t: errors.append('tgpsc-mpso-aso/mock-test.html: should show the Ganana MPSO-ASO series in the All-in-One Pass')
        for _m in ('bk-gnmk-1a', 'bk-gnmk-1b', 'bk-gnmk-2a', 'bk-gnmk-2b'):
            if f'?mock={_m}' not in _t: errors.append(f'tgpsc-mpso-aso/mock-test.html: no link to {_m}')
            if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'tgpsc-mpso-aso', 'mk'))): errors.append(f'tgpsc-mpso-aso/mk: sealed {_m} missing')
        for _d, _ids in (('ap-police-si', ('bk-apsimk-1a', 'bk-apsimk-1b')), ('ap-police-constable', ('bk-appcmk-1',))):   # Mission Khaki AP, live since 22 Nov 2026 (Mock 1 free)
            _t = open(os.path.join(SITE, _d, 'mock-test.html'), encoding='utf-8').read()
            if 'Mission Khaki AP' not in _t or '?buy=mock' in _t: errors.append(f'{_d}/mock-test.html: should show the Mission Khaki AP series in the All-in-One Pass')
            for _m in _ids:
                if f'?mock={_m}' not in _t: errors.append(f'{_d}/mock-test.html: no link to {_m}')
                if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, _d, 'mk'))): errors.append(f'{_d}/mk: sealed {_m} missing')
        _t = open(os.path.join(SITE, 'ts-police-si', 'mock-test.html'), encoding='utf-8').read()   # Mission Khaki Mains (SI Final Written Exam), live since 2 Dec 2026
        if 'Mission Khaki Mains' not in _t or '?mock=bk-mkm-1-p4' not in _t or '?mock=mk-si-11' not in _t or 'id="mains-tests"' not in _t: errors.append('ts-police-si/mock-test.html: should show Mission Khaki Mains Test 1 Paper IV and the 11 Prelims mocks')
        if not any(f.startswith('bk-mkm-1-p4-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'ts-police-si', 'mk'))): errors.append('ts-police-si/mk: sealed bk-mkm-1-p4 missing')
        if '?mock=bk-mkm-2-p4' not in _t or not any(f.startswith('bk-mkm-2-p4-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'ts-police-si', 'mk'))): errors.append('ts-police-si: Mission Khaki Mains Test 2 Paper IV (bk-mkm-2-p4) should be live with its sealed file')
        if '?mock=bk-mkm-2-p3' not in _t or not any(f.startswith('bk-mkm-2-p3-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'ts-police-si', 'mk'))): errors.append('ts-police-si: Mission Khaki Mains Test 2 Paper III (bk-mkm-2-p3) should be live with its sealed file')
        for _i in range(5, 11):   # Mission Khaki Mains Tests 5-7 live since 28 Dec 2026, 8-10 since 2 Jan 2027
            for _p in (3, 4):
                if f'?mock=bk-mkm-{_i}-p{_p}' not in _t or not any(f.startswith(f'bk-mkm-{_i}-p{_p}-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'ts-police-si', 'mk'))): errors.append(f'ts-police-si: Mission Khaki Mains Test {_i} Paper {_p} (bk-mkm-{_i}-p{_p}) should be live with its sealed file')
        _h = open(os.path.join(SITE, 'ts-police-si', 'index.html'), encoding='utf-8').read()
        if 'etile-dual' not in _h or '/ts-police-si/mocks/#mains-tests' not in _h: errors.append('ts-police-si home: the Mock tests tile should have Prelims and Mains parts')
        _t = open(os.path.join(SITE, 'tgpsc-hmwssb-manager', 'mock-test.html'), encoding='utf-8').read()   # Jaladhara CSE (HMWSSB Paper 2 CS & IT), 14 Dec 2026
        if 'Jaladhara CSE' not in _t or 'id="cse-tests"' not in _t or 'id="gs-tests"' not in _t or '?mock=bk-hmmk-5' not in _t: errors.append('tgpsc-hmwssb-manager/mock-test.html: should show the Jaladhara CSE box and the 5 Paper 1 mocks')
        if '?mock=bk-hmcs-1' not in _t or not any(f.startswith('bk-hmcs-1-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'tgpsc-hmwssb-manager', 'mk'))): errors.append('tgpsc-hmwssb-manager: Jaladhara CSE Mock 1 (bk-hmcs-1) should be live with its sealed file')
        for _i in range(1, 6):   # all 5 Jaladhara CSE mocks live from 20 Dec 2026
            if f'?mock=bk-hmcs-{_i}' not in _t or not any(f.startswith(f'bk-hmcs-{_i}-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'tgpsc-hmwssb-manager', 'mk'))): errors.append(f'tgpsc-hmwssb-manager: Jaladhara CSE Mock {_i} (bk-hmcs-{_i}) should be live with its sealed file')
        _t = open(os.path.join(SITE, 'rrb-ntpc', 'mock-test.html'), encoding='utf-8').read()   # Mission NTPC: 5 mocks, all live from 21 Dec 2026
        for _i in range(1, 6):
            if f'?mock=bk-ntpcmk-{_i}' not in _t or not any(f.startswith(f'bk-ntpcmk-{_i}-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'rrb-ntpc', 'mk'))): errors.append(f'rrb-ntpc: Mission NTPC Mock {_i} (bk-ntpcmk-{_i}) should be live with its sealed file')
        if '?mock=bk-ntpcmk-6' in _t: errors.append('rrb-ntpc: Mission NTPC has 5 mocks now; Mock 6 should not be listed')
        _h = open(os.path.join(SITE, 'tgpsc-hmwssb-manager', 'index.html'), encoding='utf-8').read()
        if 'etile-dual' not in _h or '/tgpsc-hmwssb-manager/mocks/#cse-tests' not in _h: errors.append('tgpsc-hmwssb-manager home: the Mock tests tile should have Paper 1 and Paper 2 CSE parts')
        g1m = open(os.path.join(SITE, 'appsc-group-1', 'mock-test.html'), encoding='utf-8').read()   # Gandiva Group-I (APPSC Group-I Screening Test), live since 22 Nov 2026
        if 'Gandiva Group-I' not in g1m or '?buy=mock' in g1m: errors.append('appsc-group-1/mock-test.html: should show the Gandiva Group-I series in the All-in-One Pass')
        for _m in ('bk-g1mk-1a', 'bk-g1mk-1b'):
            if not any(f.startswith(_m + '-') and f.endswith('.bin') for f in os.listdir(os.path.join(SITE, 'appsc-group-1', 'mk'))): errors.append(f'appsc-group-1/mk: sealed {_m} missing')
        # one All-in-One Pass for everything (Anil, 26 Oct 2026; ₹149 since 16 Nov 2026, so ₹45 must not show either): no page sells a mock pack, combo, Bahubali or a book separately
        for dp, _, fs in os.walk(SITE):
            for f in fs:
                rel_ = os.path.relpath(os.path.join(dp, f), SITE)
                if not f.endswith('.html') or _re.search(r'(^|/)(q|papers|subjects)/', rel_): continue   # question text can mention ₹ amounts
                t = open(os.path.join(dp, f), encoding='utf-8', errors='ignore').read()
                t = _re.sub(r'<p class="why"[^>]*>.*?</p>', '', t, flags=_re.S)   # sample-question explanations can mention ₹ amounts (e.g. RPF SI arithmetic)
                t = _re.sub(r'<p class="ans"[^>]*>.*?</p>|<button type="button" data-i="\d+">.*?</button>', '', t, flags=_re.S)   # ...and so can their options and answer lines (e.g. UPSC AD (Cost) costing sums)
                for bad in ('₹150', '₹45 All-in-One', '₹45 once', 'Subscribe ₹45', 'Pay ₹45', '₹199', '₹250 for', 'for ₹250', '₹250 once', '?buy=mock', '?buy=combo', 'myinstamojo.com/product', 'bought separately', 'sold separately'):
                    if bad in t: errors.append(f'{rel_}: still sells something separately ({bad})'); break
        if os.path.isdir(os.path.join(SITE, 'books')) and os.listdir(os.path.join(SITE, 'books')): errors.append('dist/site/books/ is not empty: sealed files belong on the books branch (tools/books_branch.py), not in the site')
        _bb = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'books_branch.py'), '--check'], capture_output=True, text=True)
        if _bb.returncode: errors.append('sealed files missing from the books branch, run tools/books_branch.py: ' + (_bb.stdout + _bb.stderr).strip()[-300:])
        bks = BOOKS_DIR
        for f in (os.listdir(bks) if os.path.isdir(bks) else []):
            if b'%PDF' in open(os.path.join(bks, f), 'rb').read(2048): errors.append(f'books/{f} is not encrypted')
        if BOOKS and 'Disallow: /books/' not in open(os.path.join(SITE, 'robots.txt')).read(): errors.append('robots.txt does not keep /books/ out')
        await pg.goto(URL + 'ts-police-si/?sec=ari'); await pg.wait_for_timeout(600)
        if not (await pg.evaluate('location.pathname')).endswith('/quiz/'): errors.append('?sec=ari did not open a sectional test')
        await pg.goto(URL + 'ts-police-si/?buy=mock'); await pg.wait_for_timeout(500)
        pdt = await pg.inner_text('#payDlg') if await pg.evaluate('!!document.querySelector("#payDlg[open]")') else ''
        if 'All-in-One Pass' not in pdt or 'Mission Khaki' not in pdt or '₹149' not in pdt or '₹150' in pdt: errors.append('?buy=mock (old link) did not open the ₹149 All-in-One Pass checkout that lists Mission Khaki')
        # site icon: the files exist and the pages point to them
        for f in ('favicon.ico', 'icon-192.png', 'apple-touch-icon.png', 'icon-512.png'):
            if not os.path.isfile(os.path.join(SITE, f)): errors.append(f'missing {f}')
        for page in ('index.html', 'appsc-group-1/index.html', 'ts-police-pyqs.html', 'ts-police-si/papers/ts-police-si-prelims-2022-question-paper-with-answers.html', 'upsc-capf/q/c2026a-3.html'):
            if 'rel="icon" href="/favicon.ico"' not in open(os.path.join(SITE, page), encoding='utf-8').read(): errors.append(f'{page}: no site icon link')
        # board landing pages: in the sitemap, and every link on them leads to a real file
        sm = open(os.path.join(SITE, 'sitemap.xml')).read()
        for land in ('appsc-pyqs.html', 'ts-police-pyqs.html'):
            if f'/{land}</loc>' not in sm: errors.append(f'{land} not in sitemap')
            for h in _re.findall(r'href="([^"#:]+)"', open(os.path.join(SITE, land), encoding='utf-8').read()):
                f = os.path.join(SITE, h.split('?')[0].lstrip('/'))   # "/<exam>/?buy=pyq" (Subscribe in the header) is the exam page
                if not (os.path.isfile(f) or os.path.isfile(os.path.join(f, 'index.html'))): errors.append(f'{land}: broken link {h}')
        # Bahubali Test Series (paid): the page is built once tests are sealed, and nothing is published unencrypted
        bbdir = os.path.join(SITE, 'appsc-group-2', 'bahubali-test-series')
        if os.path.isfile(os.path.join(ROOT, 'src', 'bahubali', 'series.json')):
            if not os.path.isfile(os.path.join(bbdir, 'index.html')): errors.append('Bahubali page missing')
            else:
                await pg.goto(URL + 'appsc-group-2/bahubali-test-series/'); await pg.wait_for_timeout(300)
                if await pg.locator('[data-test]').count() < 1: errors.append('Bahubali: no live test cards')
                if await pg.locator('#unlockForm').count() != 1: errors.append('Bahubali: no unlock form')
                if BB_CODE:   # a registered student with the All-in-One Pass: the tests open by themselves
                    bp = await b.new_page(viewport={'width': 390, 'height': 900}); await bp.add_init_script(REGISTERED)
                    bp.on('pageerror', lambda e: errors.append(f'bahubali pageerror: {e}'))
                    await bp.goto(URL + 'appsc-group-2/bahubali-test-series/'); await bp.wait_for_timeout(2500)
                    if not await bp.locator('[data-act="start"]').count() or await bp.is_visible('#unlockBox'): errors.append('Bahubali: the All-in-One Pass did not open the tests')
                    if 'PDF password' not in await bp.inner_text('#pdfPass'): errors.append('Bahubali: no PDF password shown to a pass holder')
                    await bp.close()
                    bp = await b.new_page(passes={}, viewport={'width': 390, 'height': 900}); await bp.add_init_script(REGISTERED)
                    await bp.goto(URL + 'appsc-group-2/bahubali-test-series/'); await bp.wait_for_timeout(1500)
                    if await bp.locator('[data-act="start"]').count(): errors.append('Bahubali: open without a pass')
                    if '?buy=pyq' not in await bp.inner_html('#buy'): errors.append('Bahubali: no "Get the All-in-One Pass" button')
                    await bp.close()
                if '/appsc-group-2/bahubali-test-series/</loc>' not in sm: errors.append('Bahubali page not in sitemap')
                for d, bad in (('data', b'"q":'), ('pdf', None)):
                    for f in os.listdir(os.path.join(bbdir, d)):
                        raw = open(os.path.join(bbdir, d, f), 'rb').read()
                        if (bad and bad in raw) or (d == 'pdf' and b'/Encrypt' not in raw): errors.append(f'Bahubali {d}/{f} is not encrypted')
        # no free trial anywhere on the site (Anil, 23 Oct 2026)
        for dp, _, fs in os.walk(SITE):
            for f in fs:
                if f.endswith(('.html', '.js')):
                    t = open(os.path.join(dp, f), encoding='utf-8', errors='ignore').read()
                    if 'days free' in t or 'రోజులు ఉచితం' in t or 'दिन निःशुल्क' in t: errors.append(f'{os.path.relpath(os.path.join(dp, f), SITE)}: mentions a free trial')
        # payments on: without a pass nothing PYQ opens (registered student, old free-trial date, no All-in-One Pass)
        np = await b.new_page(passes={'pyq': '2099-01-03', 'trial': '2099-01-03'}, viewport={'width': 1280, 'height': 900})
        await np.add_init_script(REGISTERED); await np.route('**/formResponse', lambda r: r.fulfill(status=200, body='ok'))
        np.on('pageerror', lambda e: errors.append(f'nopass pageerror: {e}'))
        for path in ('appsc-group-1/?test=p2024a', 'appsc-group-1/?sec=pol', 'upsc-capf/q/c2026a-3/', 'appsc-group-2/?practice=s2024'):
            await np.goto(URL + path); await np.wait_for_timeout(900)
            if (await np.evaluate('location.pathname')).endswith('/quiz/'): errors.append(f'nopass: {path} opened a quiz without a pass')
        await np.goto(URL + 'appsc-group-1/?test=p2024a'); await np.wait_for_timeout(900)
        if not await np.evaluate('!!document.querySelector("#payDlg[open]")') or 'All-in-One Pass' not in await np.inner_text('#payDlg'): errors.append('nopass: ?test= did not open the All-in-One Pass checkout')
        for path in ('ts-police-si/?test=s2022', 'ts-police-constable/?sec=ari'):   # TS Police papers: free without a pass
            await np.goto(URL + path); await np.wait_for_timeout(900)
            if not (await np.evaluate('location.pathname')).endswith('/quiz/'): errors.append(f'nopass: free {path} did not open')
        for path in ('ts-police-si/?test=s2023d', 'ts-police-si/?practice=s2023c'):   # Anil, 6 Dec 2026: TS SI Mains papers need the All-in-One Pass
            await np.goto(URL + path); await np.wait_for_timeout(900)
            if (await np.evaluate('location.pathname')).endswith('/quiz/') or not await np.evaluate('!!document.querySelector("#payDlg[open]")'): errors.append(f'nopass: {path} (SI Mains) should open the All-in-One Pass checkout')
        for v in ('practice', 'mistakes'):
            await np.goto(URL + f'appsc-group-2/{v}/'); await np.wait_for_timeout(600)
            if 'Unlock' not in await np.inner_text('#view'): errors.append(f'nopass: {v} is open without a plan')
        await np.goto(URL + 'upsc-epfo/sectional-tests.html'); await np.wait_for_timeout(400)
        if await np.locator('.lk.ok').count() or not await np.locator('.lk').count(): errors.append('nopass: sectional buttons show no lock')
        await np.goto(URL + 'upsc-epfo/'); await np.wait_for_timeout(600)
        if '🔒' not in await np.inner_text('#home-static .etiles'): errors.append('nopass: exam tiles show no lock')
        await np.close()
        # with a paid pass: "✓ Unlocked", no locks, and a line saying the pass is active
        pp = await b.new_page(viewport={'width': 1280, 'height': 900}); await pp.add_init_script(REGISTERED)
        await pp.add_init_script('try{localStorage.setItem("lwa-passes-v1", JSON.stringify({all:{pyq:"2099-12-31",paid:true}}))}catch(e){}')
        await pp.goto(URL + 'upsc-epfo/sectional-tests.html'); await pp.wait_for_timeout(400)
        if await pp.locator('.lk:not(.ok)').count() or not await pp.locator('.passon:not([hidden])').count(): errors.append('paid: sectional page still locked or no "pass active" line')
        await pp.goto(URL + 'upsc-epfo/'); await pp.wait_for_timeout(800)
        if 'Unlocked' not in await pp.inner_text('#home-static .etiles') or '🔒' in await pp.inner_text('#home-static .etiles'): errors.append('paid: exam tiles not marked unlocked')
        await pp.close()
        # old free-PDF addresses (still in Google) open the paper page
        for old, new in (('pdf/appsc-group-2-prelims-2024-question-paper-with-answers.pdf', '/papers/appsc-group-2-screening-test-2024-question-paper-with-answers.html'),
                         ('ts-police-si/pdf/ts-police-si-mains-2023-paper-3-question-paper-with-answers.pdf', '/ts-police-si/papers/ts-police-si-mains-2023-paper-3-arithmetic-reasoning-question-paper-with-answers.html')):
            await pg.goto(URL + old); await pg.wait_for_timeout(700)
            if await pg.evaluate('location.pathname') != new: errors.append(f'old PDF link {old} did not open {new}')
        r = await pg.goto(URL + 'no-such-page/'); await pg.wait_for_timeout(200)
        if r.status != 404 or 'does not exist' not in await pg.inner_text('body'): errors.append('404 page missing')
        await pg.close()
        # APPSC Group-I Mains tool kit: locked without the All-in-One Pass, four downloads with it, Paper V on WhatsApp;
        # a "paper 5" search on the start page points to WhatsApp too
        if os.path.exists(os.path.join(SITE, 'appsc-group-1', 'mains', 'index.html')):
            for passes, paid in [({}, False), (PAID, True)]:
                mp = await b.new_page(passes=passes, viewport={'width': 390, 'height': 900})
                await mp.add_init_script(REGISTERED)
                mp.on('pageerror', lambda e: errors.append(f'mains pageerror: {e}'))
                await mp.goto(URL + 'appsc-group-1/mains/'); await mp.wait_for_timeout(800)
                dl = await mp.locator('[data-act="kitdl"]').count()
                if not paid and (dl or not await mp.locator('[data-act="unlockpyq"]').count()): errors.append('mains: the tool kit is not locked without the All-in-One Pass')
                if paid:
                    if dl != 4: errors.append(f'mains: {dl} download links with the All-in-One Pass (want 4)')
                    for h in await mp.eval_on_selector_all('[data-act="kitdl"]', 'es=>es.map(e=>e.getAttribute("href"))'):
                        if not os.path.exists(os.path.join(SITE, h.lstrip('/'))): errors.append(f'mains: missing file {h}')
                    await mp.screenshot(path=f'{SHOTS}/mains-phone.png', full_page=True)
                if await mp.locator('.kit-p5 a[href*="wa.me"]').count() != 1: errors.append('mains: Paper V WhatsApp card missing')
                sw = await mp.evaluate('document.documentElement.scrollWidth')
                if sw > 390: errors.append(f'mains: horizontal overflow {sw}>390')
                await mp.close()
            # an exam's own book (notes.json "exams") is only in that exam's data; its free sample PDF is published
            import glob as _g
            for bk in [x for x in _NOTES if x.get('exams')]:
                for eid in bk['exams']:
                    dfs = _g.glob(os.path.join(SITE, {'appsc-group-2': ''}.get(eid, EXAM_DIR.get(eid, eid)), 'data', '*.js'))
                    if not dfs or f'"{bk["id"]}"' not in open(dfs[0], encoding='utf-8').read(): errors.append(f'book {bk["id"]} missing from {eid} data')
                # ... and in no other exam's study material (Anil, 16 Nov 2026: "only relevant books in relevant exam boxs")
                for eid in sorted(({e for x in _NOTES for e in x.get('exams', [])} | {'appsc-group-1', 'appsc-group-2'}) - set(bk['exams']) - ALL_BOOKS):
                    dfs = _g.glob(os.path.join(SITE, {'appsc-group-2': ''}.get(eid, EXAM_DIR.get(eid, eid)), 'data', '*.js'))
                    if dfs and f'"{bk["id"]}"' in open(dfs[0], encoding='utf-8').read(): errors.append(f'book {bk["id"]} is on the {eid} study material, but it is not for that exam')
                if bk.get('free') and not os.path.isfile(os.path.join(SITE, bk['free'].lstrip('/'))): errors.append(f'free sample {bk["free"]} not published')
            # every book has a plain HTML page (Book + FAQ data) for search engines and AI assistants, in the sitemap and llms.txt (16 Nov 2026)
            sys.path.insert(0, os.path.join(ROOT, 'tools')); import book_pages as _bp
            _sm, _ll = open(os.path.join(SITE, 'sitemap.xml')).read(), open(os.path.join(SITE, 'llms.txt'), encoding='utf-8').read()
            if '/study-material.html' not in _sm or '/study-material.html' not in _ll: errors.append('study-material.html missing from the sitemap or llms.txt')
            for bk in _NOTES:
                rel = f'study-material/{_bp.slug(bk)}.html'
                fp = os.path.join(SITE, rel)
                if not os.path.isfile(fp): errors.append(f'book page {rel} missing'); continue
                h = open(fp, encoding='utf-8').read()
                if '"@type": "Book"' not in h or '"@type": "FAQPage"' not in h: errors.append(f'{rel}: no Book/FAQ structured data')
                if f'/{rel}</loc>' not in _sm or f'/{rel})' not in _ll: errors.append(f'{rel}: not in the sitemap or llms.txt')
            _g2d = _g.glob(os.path.join(SITE, 'data', '*.js'))   # ... and every book is on the start page's all-books Study Material (17 Nov 2026)
            _g2t = open(_g2d[0], encoding='utf-8').read() if _g2d else ''
            for bk in _NOTES:
                if f'"{bk["id"]}"' not in _g2t: errors.append(f'book {bk["id"]} missing from the start page (all books) study material')
            for bk in [x for x in _NOTES if not x.get('exams')]:   # the APPSC Mains books: Group-I and Group-II only
                for eid in sorted({e for x in _NOTES for e in x.get('exams', [])} - {'appsc-group-1', 'appsc-group-2'}):
                    dfs = _g.glob(os.path.join(SITE, EXAM_DIR.get(eid, eid), 'data', '*.js'))
                    if dfs and f'"{bk["id"]}"' in open(dfs[0], encoding='utf-8').read(): errors.append(f'book {bk["id"]} is on the {eid} study material, but it is not for that exam')
            # study books: part of the All-in-One Pass, locked without it, a decrypted PDF download with it
            for passes, paid in [({}, False), (PAID, True)]:
                bp = await b.new_page(passes=passes, viewport={'width': 1280, 'height': 900}, accept_downloads=True)
                await bp.add_init_script(REGISTERED); bp.on('pageerror', lambda e: errors.append(f'books pageerror: {e}'))
                await bp.goto(URL + 'appsc-group-2/notes/'); await bp.wait_for_timeout(1500)   # the pass check runs in the background, then the page re-renders
                n_dl, n_lock = await bp.locator('[data-act="bookdl"]').count(), await bp.locator('.note [data-act="unlockpyq"]').count()
                if await bp.locator('.note a[href*="instamojo"]').count(): errors.append('books: an Instamojo "Buy now" link is still shown')
                if not paid and (n_dl or n_lock != len(G2_BOOKS)): errors.append(f'books: without a pass {n_dl} downloads and {n_lock} locks')
                if paid:
                    if n_dl != len(G2_BOOKS): errors.append(f'books: {n_dl} downloads with the pass (want {len(G2_BOOKS)})')
                    elif BOOK_KEYS.get('bk-' + (await bp.locator('[data-act="bookdl"]').first.get_attribute('data-id') or '')):   # only the keys this machine has
                        async with bp.expect_download(timeout=20000) as di: await bp.locator('[data-act="bookdl"]').first.click()
                        d = await di.value; fpath = await d.path()
                        head = open(fpath, 'rb').read(5)
                        if head != b'%PDF-' or not d.suggested_filename.endswith('.pdf'): errors.append(f'books: the download is not a PDF ({d.suggested_filename}, {head!r})')
                await bp.close()
            # exam-booklet PDFs of the previous papers (All-in-One Pass only): a button per paper, a real PDF after decryption
            for eid, ex in BOOKLETS.items():
                edir = EXAM_DIR.get(eid, eid)
                papers_ex = {k: v for k, v in ex.items() if not v.get('mock')}
                if papers_ex:
                    pyq = open(os.path.join(SITE, edir, 'pyqs.html'), encoding='utf-8').read()
                    if pyq.count('?pdf=') != len(papers_ex): errors.append(f'{eid}/pyqs.html: {pyq.count("?pdf=")} PDF links for {len(papers_ex)} paper booklets')
                mocks_ex = [k for k, v in ex.items() if v.get('mock')]
                if mocks_ex:   # every released mock's PDF (Anil, 22 Nov 2026): on the exam's mock-test page(s) (AP DSC: one page per post)
                    import glob as _g
                    mt = ''.join(open(f, encoding='utf-8').read() for f in _g.glob(os.path.join(SITE, edir, '*mock-test.html')))
                    for k in mocks_ex:
                        if f'?pdf={k}' not in mt: errors.append(f'{eid}: no mock-test page has the PDF link for {k}')
                if not papers_ex: continue   # mock-only exams (banking): no papers view to test
                for passes, paid in [({}, False), (PAID, True)]:
                    bp = await b.new_page(passes=passes, viewport={'width': 1280, 'height': 900}, accept_downloads=True)
                    await bp.add_init_script(REGISTERED); bp.on('pageerror', lambda e: errors.append(f'booklet pageerror: {e}'))
                    await bp.goto(URL + edir + '/papers/'); await bp.wait_for_timeout(900)
                    btns = bp.locator('[data-act="paperpdf"]')
                    if await btns.count() != len([k for k, v in papers_ex.items() if not v.get('sec')]): errors.append(f'{eid}: {await btns.count()} PDF buttons for {len(papers_ex)} paper booklets')   # subject-wise PDFs (sec) are on the PYQs and sectional pages, not the papers view; await bp.close(); continue
                    if not paid:
                        await btns.first.click(); await bp.wait_for_timeout(600)
                        if not await bp.locator('#payDlg[open]').count(): errors.append(f'{eid}: PDF button without a pass did not open the checkout')
                    elif all(v['key'] in BOOK_KEYS for v in papers_ex.values()):   # only when this machine has the booklet keys
                        async with bp.expect_download(timeout=20000) as di: await btns.first.click()
                        d = await di.value
                        if open(await d.path(), 'rb').read(5) != b'%PDF-' or not d.suggested_filename.endswith('.pdf'): errors.append(f'{eid}: booklet download is not a PDF ({d.suggested_filename})')
                    await bp.close()
            for f in os.listdir(BOOKS_DIR):
                if b'%PDF' in open(os.path.join(BOOKS_DIR, f), 'rb').read(4096): errors.append(f'books/{f} readable without a key')
            hp = await b.new_page(passes={}); await hp.goto(URL); await hp.wait_for_timeout(400)
            await hp.fill('#examSearch', 'group 1 paper 5'); await hp.wait_for_timeout(200)
            if not await hp.is_visible('#hubP5'): errors.append('hub: a Paper V search does not point to WhatsApp')
            await hp.fill('#examSearch', 'group 1 mains'); await hp.wait_for_timeout(200)
            if await hp.is_visible('#hubP5') or not await hp.locator('#hub-static .exam:not([hidden])').count(): errors.append('hub: "group 1 mains" search is wrong')
            await hp.close()
        await b.close()
        srv.shutdown()
        # paid explanations (tools/ex_seal.py, 27 Oct 2026): no sealed explanation in any public app data file, every bundle published
        xm = os.path.join(ROOT, 'src', 'books', 'explanations.json')
        if os.path.exists(xm):
            man = json.load(open(xm, encoding='utf-8'))
            for ex in man.values():
                if not os.path.exists(os.path.join(BOOKS_DIR, ex['file'])): errors.append(f'sealed explanations books/{ex["file"]} not published')
            for dp, _, fs in os.walk(SITE):
                for f in fs:
                    if not (os.path.basename(dp) == 'data' and f.endswith('.js')): continue
                    d = json.loads(open(os.path.join(dp, f), encoding='utf-8').read()[len('window.LWA_DATA='):].rstrip().rstrip(';'))
                    ex = man.get((d.get('pay') or {}).get('exam', ''))
                    if not ex: continue
                    leak = [q['id'] for q in d['questions'] if q['id'] in ex['h'] and q.get('w')]
                    if leak: errors.append(f'{f}: {len(leak)} paid explanations in the public app data (e.g. {leak[0]})')
                    if (d.get('exb') or {}).get('file') != ex['file']: errors.append(f'{f}: app data does not point to the sealed explanations')
        # APPSC Group-1 Mains PYQs (tools/g1mains.py): 15 year-paper pages of question cards (Papers I-V), one answer page per
        # question of Papers II-V (24 free samples, the rest sealed), part pages, links resolve
        md_ = os.path.join(SITE, 'appsc-group-1', 'mains-pyqs')
        if os.path.isdir(md_):
            yp = [f for f in os.listdir(md_) if re.fullmatch(r'20\d\d-paper-\d\.html', f)]
            apg = [f for f in os.listdir(md_) if re.fullmatch(r'20\d\d-paper-[2-5]-q\d+[ab]\.html', f)]
            nq = sum(open(os.path.join(md_, f), encoding='utf-8').read().count('<li id="g1m-') for f in yp)
            if len(yp) != 15 or nq != 387: errors.append(f'mains-pyqs: {len(yp)} year pages, {nq} question cards (expected 15 and 387: Papers II-V 360 + 27 essay topics)')
            for f in yp:
                h = open(os.path.join(md_, f), encoding='utf-8').read()
                links = re.findall(r'href="(20\d\d-paper-\d-q\d+[ab]\.html)"', h)
                if f.endswith('-paper-1.html') and (links or 'data-ans="' in h): errors.append(f'mains-pyqs/{f}: essay page links to answers')
                nf_ = 2   # Q1(a) and Q1(b) free, the rest in the All-in-One Pass (Anil, 24 Nov 2026: "bring all under pass"; all were free from 2 Nov)
                if not f.endswith('-paper-1.html') and (len(set(links)) != 30 or h.count('Free model answer') != nf_):
                    errors.append(f'mains-pyqs/{f}: {len(set(links))} answer links and {h.count("Free model answer")} free (expected 30 and {nf_})')
            nfree = nlock = 0
            for f in apg:
                h = open(os.path.join(md_, f), encoding='utf-8').read()
                fr, lk = 'Model answer · free' in h, 'data-ans="' in h
                nfree += fr; nlock += lk
                if fr == lk: errors.append(f'mains-pyqs/{f}: answer page is neither free nor sealed')
                if lk and not re.search(r'FILE="g1m-ans-20\d\d-p\d-[0-9a-f]{10}\.bin"', h): errors.append(f'mains-pyqs/{f}: no sealed answer file')
                if lk and 'class="mans pw"' in h and ('"isAccessibleForFree": false' not in h or '"cssSelector": ".pw"' not in h):   # answers.json 'pw' (hidden in the page for Google) is optional
                    errors.append(f'mains-pyqs/{f}: paid answer in the page without the paid-content markup')
            if len(apg) != 360 or nfree != 24 or nlock != 336: errors.append(f'mains-pyqs: {len(apg)} answer pages, {nfree} free, {nlock} sealed (expected 360, 24, 336)')
            for f in os.listdir(md_):
                for h in re.findall(r'href="([^"#?]+\.html)"', open(os.path.join(md_, f), encoding='utf-8').read()):
                    if '/' not in h and not os.path.isfile(os.path.join(md_, h)): errors.append(f'mains-pyqs/{f}: broken link {h}')
            for b in set(re.findall(r'g1m-ans-20\d\d-p\d-[0-9a-f]{10}\.bin', ''.join(open(os.path.join(md_, f), encoding='utf-8').read() for f in apg))):
                if not os.path.isfile(os.path.join(BOOKS_DIR, b)): errors.append(f'mains-pyqs: sealed file {b} missing from /books/')
            print(f'mains pyqs: {len(yp)} year pages, {nq} question cards, {len(apg)} answer pages ({nfree} free), {len(os.listdir(md_)) - len(yp) - len(apg) - 1} part pages')
        # UPSC CSE Mains GS (tools/upscmains.py): hub, 4 papers a year, one answer page per question, links resolve
        ud = os.path.join(SITE, 'upsc-cse', 'mains-pyqs')
        if os.path.isdir(ud):
            if not os.path.isfile(os.path.join(SITE, 'upsc-cse', 'index.html')): errors.append('upsc-cse: no hub page')
            yp = [f for f in os.listdir(ud) if re.fullmatch(r'20\d\d-gs[1-4]\.html', f)]
            ap_ = [f for f in os.listdir(ud) if re.fullmatch(r'20\d\d-gs[1-4]-q\d+[a-e]?\.html', f)]
            nq = sum(open(os.path.join(ud, f), encoding='utf-8').read().count('<li id="upm-') for f in yp)
            if len(yp) % 4 or nq != len(ap_) or not nq: errors.append(f'upsc mains: {len(yp)} paper pages, {nq} cards, {len(ap_)} answer pages')
            for f in os.listdir(ud):
                for h in re.findall(r'href="([^"#?]+\.html)"', open(os.path.join(ud, f), encoding='utf-8').read()):
                    if '/' not in h and not os.path.isfile(os.path.join(ud, h)): errors.append(f'upsc-cse/mains-pyqs/{f}: broken link {h}')
            nfree = nlock = 0
            for f in ap_:
                h = open(os.path.join(ud, f), encoding='utf-8').read()
                fr = 'Model answer · free' in h; lk = re.search(r'FILE="(upm-ans-20\d\d-gs[1-4]-[0-9a-f]{10}\.bin)"', h) if 'data-ans="' in h else None
                nfree += bool(fr); nlock += bool(lk)
                if bool(fr) == bool(lk): errors.append(f'upsc-cse/mains-pyqs/{f}: answer page is neither free nor sealed')
                if lk and not os.path.isfile(os.path.join(BOOKS_DIR, lk.group(1))): errors.append(f'upsc-cse/mains-pyqs/{f}: sealed file {lk.group(1)} missing from /books/')
            if nfree > 2 * len(yp) or not nlock: errors.append(f'upsc mains: {nfree} free and {nlock} sealed answer pages (expected two free samples per paper, the rest sealed; since 24 Nov 2026)')
            print(f'upsc mains: {len(yp)} paper pages, {nq} question cards, {len(ap_)} answer pages ({nfree} free, {nlock} sealed)')
        # UPSC IFoS Mains (General English, General Knowledge): two free samples per paper, the rest sealed in books/ifm-ans-*.bin (24 Nov 2026)
        idr = os.path.join(SITE, 'upsc-ifos', 'mains-pyqs')
        if os.path.isdir(idr):
            yp = [f for f in os.listdir(idr) if re.fullmatch(r'20\d\d-paper-[12]\.html', f)]
            ap_ = [f for f in os.listdir(idr) if re.fullmatch(r'20\d\d-paper-[12]-q.+\.html', f)]
            nfree = nlock = 0
            for f in ap_:
                h = open(os.path.join(idr, f), encoding='utf-8').read()
                fr = 'Model answer · free' in h; lk = re.search(r'FILE="(ifm-ans-20\d\d-if[12]-[0-9a-f]{10}\.bin)"', h) if 'data-ans="' in h else None
                nfree += bool(fr); nlock += bool(lk)
                if bool(fr) == bool(lk): errors.append(f'upsc-ifos/mains-pyqs/{f}: answer page is neither free nor sealed')
                if lk and not os.path.isfile(os.path.join(BOOKS_DIR, lk.group(1))): errors.append(f'upsc-ifos/mains-pyqs/{f}: sealed file {lk.group(1)} missing from /books/')
            if nfree > 2 * len(yp) or not nlock: errors.append(f'ifos mains: {nfree} free and {nlock} sealed answer pages (expected two free samples per paper)')
            print(f'ifos mains: {len(yp)} paper pages, {len(ap_)} answer pages ({nfree} free, {nlock} sealed)')
        # UPSC Anthropology optional Papers I-II (tools/upscmains.py course 'an'): 2 papers a year, an answer page per part,
        # Q1(a) and Q1(b) of every paper free, the rest sealed in books/upa-ans-<year>-an<n>-*.bin
        ad = os.path.join(SITE, 'upsc-cse', 'anthropology-pyqs')
        if os.path.isdir(ad):
            yp = [f for f in os.listdir(ad) if re.fullmatch(r'20\d\d-paper-[12]\.html', f)]
            ap_ = [f for f in os.listdir(ad) if re.fullmatch(r'20\d\d-paper-[12]-q\d[a-e]\.html', f)]
            nq = sum(open(os.path.join(ad, f), encoding='utf-8').read().count('<li id="upa-') for f in yp)
            if len(yp) % 2 or nq != len(ap_) or not nq: errors.append(f'anthropology: {len(yp)} paper pages, {nq} cards, {len(ap_)} answer pages')
            nfree = nlock = 0
            for f in ap_:
                h = open(os.path.join(ad, f), encoding='utf-8').read()
                fr = 'Model answer · free' in h; lk = 'data-ans="' in h and re.search(r'FILE="(upa-ans-20\d\d-an[12]-[0-9a-f]{10}\.bin)"', h)
                nfree += bool(fr); nlock += bool(lk)
                if lk and not os.path.isfile(os.path.join(BOOKS_DIR, lk.group(1))): errors.append(f'anthropology/{f}: sealed file {lk.group(1)} missing from /books/')
            for f in os.listdir(ad):
                for h in re.findall(r'href="([^"#?]+\.html)"', open(os.path.join(ad, f), encoding='utf-8').read()):
                    if '/' not in h and not os.path.isfile(os.path.join(ad, h)): errors.append(f'upsc-cse/anthropology-pyqs/{f}: broken link {h}')
            if nfree > 2 * len(yp) or not nlock: errors.append(f'anthropology: {nfree} free and {nlock} sealed of {len(ap_)} answer pages (expected Q1(a) and Q1(b) of each answered paper free, the rest sealed; since 24 Nov 2026)')
            print(f'upsc anthropology: {len(yp)} paper pages, {nq} question cards, {len(ap_)} answer pages ({nfree} free, {nlock} sealed)')
        # SEO (2 Nov 2026): one-question MCQ pages tell Google not to index them and are not in the sitemap; the Mains answer pages are
        smx = open(os.path.join(SITE, 'sitemap.xml')).read()
        qp = os.path.join(SITE, 'upsc-capf', 'q', 'c2026a-3.html')
        if '<meta name="googlebot" content="noindex,follow">' not in open(qp, encoding='utf-8').read(): errors.append('question pages: no googlebot noindex')
        if re.search(r'<loc>[^<]*/q/[^<]*</loc>', smx): errors.append('question pages are still in the sitemap')
        # SEO roadmap (13 Dec 2026): the practice (quiz builder) views are noindex and out of the sitemap; /about.html is the crawlable About page
        if re.search(r'<loc>[^<]*/practice/</loc>', smx): errors.append('practice views are still in the sitemap')
        for rel in ('upsc-cse/mains-pyqs/2025-gs1.html', 'appsc-group-1/mains-pyqs/2025-paper-2.html'):   # the year pages stay in the sitemap
            if f'/{rel}</loc>' not in smx: errors.append(f'{rel} not in sitemap')
        if 'noindex' not in open(os.path.join(SITE, 'appsc-group-2', 'practice', 'index.html'), encoding='utf-8').read(): errors.append('practice view: no noindex')
        if '/about.html</loc>' not in smx: errors.append('about.html not in sitemap')
        ab_ = open(os.path.join(SITE, 'about.html'), encoding='utf-8').read()
        if '<h1>' not in ab_ or 'Mains answer copies evaluated' not in ab_ or '"ProfilePage"' not in ab_: errors.append('about.html: heading, facts or ProfilePage data missing')
        if 'href="https://learnwithanil.in/about.html"' not in open(os.path.join(SITE, 'appsc-group-2', 'about', 'index.html'), encoding='utf-8').read(): errors.append('about view: canonical is not /about.html')
        # ChatGPT traffic roadmap W2 (13 Dec 2026): exam guide pages /<exam>/syllabus-exam-pattern.html from src/exam-guides.json
        _gd = json.load(open(os.path.join(ROOT, 'src', 'exam-guides.json'), encoding='utf-8'))['guides']
        _llms = open(os.path.join(SITE, 'llms.txt'), encoding='utf-8').read()
        _gdir = {'appsc-fso': 'appsc-forest-section-officer', 'appsc-fbo': 'appsc-forest-beat-officer',   # exams whose folder is not their id (W2 batch 8, 14 Dec 2026)
                 'appsc-aee': 'appsc-assistant-executive-engineer', 'appsc-eo': 'appsc-endowment-officer', 'appsc-fro': 'appsc-forest-range-officer',   # + W2 batch 12 (15 Dec 2026)
                 'ssc-gd': 'ssc-gd-constable',   # + W2 batch 13 (15 Dec 2026)
                 'appsc-group-3': 'appsc-panchayat-secretary',
                 'appsc-analyst': 'appsc-analyst-grade-2', 'tgprb-asi-fpb': 'ts-police-asi-fpb', 'gj-lrd': 'gujarat-police-lrd'}   # + W2 guides (19 Dec 2026)   # + W1 APPSC Panchayat Secretary PYQs page (15 Dec 2026)
        for g_ in _gd:
            g_ = dict(g_, exam=_gdir.get(g_['exam'], g_['exam']))
            grel = f'{g_["exam"]}/syllabus-exam-pattern.html'
            gp = os.path.join(SITE, grel)
            if not os.path.exists(gp): errors.append(f'{grel}: guide page missing'); continue
            gh = open(gp, encoding='utf-8').read()
            if 'href="/"' not in gh: errors.append(f'{grel}: no home link')
            if 'href="/about.html"' not in gh or 'Updated ' not in gh: errors.append(f'{grel}: byline or Updated date missing')
            if 'questions per subject' not in gh or '"FAQPage"' not in gh: errors.append(f'{grel}: weightage table or FAQ data missing')
            if f'/{grel}</loc>' not in smx: errors.append(f'{grel} not in sitemap')
            if f'/{grel})' not in _llms: errors.append(f'{grel} not in llms.txt')
            if f'/{grel}"' not in open(os.path.join(SITE, g_['exam'], 'pyqs.html'), encoding='utf-8').read(): errors.append(f'{grel}: not linked from pyqs.html')
            if f'/{grel}"' not in open(os.path.join(SITE, g_['exam'], 'index.html'), encoding='utf-8').read(): errors.append(f'{grel}: not linked from the exam home')
        if 'ts-police-constable/syllabus-exam-pattern.html"' not in open(os.path.join(SITE, 'ts-police-constable-answer-key-2026.html'), encoding='utf-8').read(): errors.append('TS PC answer-key page: no link to the guide')
        # W2 batch 2 (14 Dec 2026): RRB NTPC, KPSC KAS, MPSC Group C, RRB Group D; each notification page links its guide; NTPC counts all four CBT groups
        for np_, ge_ in (('rrb-ntpc-2026-notification.html', 'rrb-ntpc'), ('kpsc-kas-notification-2026.html', 'kpsc-kas'), ('mpsc-group-c-notification-2026.html', 'mpsc-group-c'), ('rrb-group-d-result-2026.html', 'rrb-group-d')):
            if f'{ge_}/syllabus-exam-pattern.html"' not in open(os.path.join(SITE, np_), encoding='utf-8').read(): errors.append(f'{np_}: no link to the {ge_} guide')
        # W2 batch 3 (14 Dec 2026): APPSC Group 2 (folder-less home: its own link spot), AP DSC, AP Police SI and Constable; notification pages link the guides
        for np_, ge_ in (('appsc-group-2-notification-2026.html', 'appsc-group-2'), ('ap-dsc-2026-notification.html', 'ap-dsc'),
                         ('ap-police-si-notification-2026.html', 'ap-police-si'), ('ap-police-constable-notification-2026.html', 'ap-police-constable')):
            if f'{ge_}/syllabus-exam-pattern.html"' not in open(os.path.join(SITE, np_), encoding='utf-8').read(): errors.append(f'{np_}: no link to the {ge_} guide')
        # W2 batch 5 (14 Dec 2026, month fast-track): TGPSC Group 1 and 2, HMWSSB Manager, KSP Police Constable; their notification / status pages link the guides
        for np_, ge_ in (('tgpsc-group-1-notification-2026.html', 'tgpsc-group-1'), ('tgpsc-group-2-notification-2026.html', 'tgpsc-group-2'),
                         ('tgpsc-hmwssb-manager-notification-2026.html', 'tgpsc-hmwssb-manager'), ('ksp-constable-recruitment-2026.html', 'karnataka-police-constable'),
                         ('tnpsc-group-4-notification-2026.html', 'tnpsc-group-4'), ('tg-tet-notification-2027.html', 'tg-tet')):   # + TNPSC Group 4 and TG TET guides (exams in January 2027)
            if f'{ge_}/syllabus-exam-pattern.html"' not in open(os.path.join(SITE, np_), encoding='utf-8').read(): errors.append(f'{np_}: no link to the {ge_} guide')
        # W2 batch 7 (14 Dec 2026, month fast-track): CG Vyapam Group 2 (exam 10 Jan 2027) and OPSC ASO (17 Jan 2027); notification pages link the guides; OPSC's three paper groups
        for np_, ge_ in (('cg-vyapam-group-2-notification-2026.html', 'cg-vyapam-group-2'), ('opsc-aso-notification-2026.html', 'opsc-aso'),
                         ('appsc-fso-notification-2026.html', 'appsc-forest-section-officer'), ('appsc-fbo-notification-2026.html', 'appsc-forest-beat-officer')):   # + APPSC FSO and FBO (W2 batch 8)
            if f'{ge_}/syllabus-exam-pattern.html"' not in open(os.path.join(SITE, np_), encoding='utf-8').read(): errors.append(f'{np_}: no link to the {ge_} guide')
        # W2 batch 9 (14 Dec 2026, month fast-track): UPPSC RO/ARO, GSSSB CCE, DSSSB MTS & JE, UPSC Prelims; notification pages link the guides; UPSC's two paper groups
        for np_, ge_ in (('uppsc-ro-aro-notification-2026.html', 'uppsc-ro-aro'), ('gsssb-cce-notification-2026.html', 'gsssb-cce'),
                         ('dsssb-mts-je-notification-2026.html', 'dsssb'), ('upsc-cse-2027-notification.html', 'upsc-prelims'),
                         ('ssc-chsl-2026-notification.html', 'ssc-chsl'), ('ssc-cgl-2026-notification.html', 'ssc-cgl'),   # + SSC CHSL and CGL (W2 batch 10)
                         ('upsc-cds-2027-notification.html', 'upsc-cds'), ('upsc-nda-2027-notification.html', 'upsc-nda'), ('upsc-capf-2027-notification.html', 'upsc-capf'),   # + UPSC CDS, NDA and CAPF (W2 batch 11)
                         ('appsc-aee-notification-2026.html', 'appsc-assistant-executive-engineer'), ('appsc-amvi-notification-2026.html', 'appsc-amvi'),
                         ('appsc-eo-grade-3-notification-2026.html', 'appsc-endowment-officer'), ('appsc-fro-notification-2026.html', 'appsc-forest-range-officer'),   # + APPSC AEE, AMVI, EO, FRO (W2 batch 12)
                         ('ugc-net-december-2026-notification.html', 'ugc-net'), ('ssc-gd-constable-2027-notification.html', 'ssc-gd-constable'),   # + UGC NET and SSC GD (W2 batch 13)
                         ('upsc-ese-2027-notification.html', 'upsc-ese'),   # + UPSC ESE (W2 batch 15)
                         ('karnataka-psi-notification-2026.html', 'karnataka-police-si'),   # + Karnataka PSI (W2 batch 19, 15 Dec 2026)
                         ('ssc-mts-2026-notification.html', 'ssc-mts'), ('rpf-si-notification-2026.html', 'rpf-si'),
                         ('rpf-constable-notification-2026.html', 'rpf-constable'), ('kea-ao-aao-notification-2026.html', 'kea-ao-aao'),
                         ('appsc-analyst-grade-2-notification-2026.html', 'appsc-analyst-grade-2')):   # + APPSC Analyst Grade-II (19 Dec 2026)   # + SSC MTS, RPF SI, RPF Constable, KEA AO & AAO (W2, month fast-track, 18 Dec 2026)
            if f'{ge_}/syllabus-exam-pattern.html"' not in open(os.path.join(SITE, np_), encoding='utf-8').read(): errors.append(f'{np_}: no link to the {ge_} guide')
        # W2 batch 19 (15 Dec 2026): Karnataka PSI guide, one weightage group of the six Paper-2s (2017-2024), the source note, and a link from the Kannada PYQs page's English twin
        _kps = open(os.path.join(SITE, 'karnataka-police-si', 'syllabus-exam-pattern.html'), encoding='utf-8').read()
        if 'Paper-2 General Studies: questions per subject' not in _kps or '0.375' not in _kps or 'at least two of them' not in _kps: errors.append('karnataka-police-si guide: no Paper-2 weightage table, wrong-answer note or source note')
        # 15 Dec 2026: an answer-only exam (APPSC Panchayat Secretary) has no mock-test page, so no page links one; its Telugu PYQs page shows answer-only questions
        for f_ in ('appsc-panchayat-secretary/pyqs.html', 'te/appsc-panchayat-secretary/pyqs.html', 'appsc-panchayat-secretary/papers/appsc-panchayat-secretary-screening-test-2019-questions-with-answers.html'):
            if '/appsc-panchayat-secretary/mock-test.html' in open(os.path.join(SITE, f_), encoding='utf-8').read(): errors.append(f'{f_}: links a mock-test page the answer-only exam does not have')
        if '<p class="ok">✓ ' not in open(os.path.join(SITE, 'te', 'appsc-panchayat-secretary', 'pyqs.html'), encoding='utf-8').read(): errors.append('te/appsc-panchayat-secretary/pyqs.html: no answer-only sample question')
        # W2 batch 16 (15 Dec 2026): TG LAWCET guide, both LLB groups, and the answer line naming TGCHE's preliminary key
        _tl = open(os.path.join(SITE, 'tg-lawcet', 'syllabus-exam-pattern.html'), encoding='utf-8').read()
        if 'LLB (3-year): questions per subject' not in _tl or 'preliminary key' not in _tl: errors.append('tg-lawcet guide: no 3-year LLB weightage table or key line')
        _al = open(os.path.join(SITE, 'ap-lawcet', 'syllabus-exam-pattern.html'), encoding='utf-8').read()   # + AP LAWCET (W2 batch 17)
        if 'LLB (5-year): questions per subject' not in _al or "APSCHE&#x27;s preliminary key" not in _al: errors.append('ap-lawcet guide: no 5-year LLB weightage table or key line')
        _ug = open(os.path.join(SITE, 'upsc-prelims', 'syllabus-exam-pattern.html'), encoding='utf-8').read()
        for lb_ in ('General Studies Paper I', 'CSAT Paper II'):
            if f'{lb_}: questions per subject' not in _ug: errors.append(f'upsc-prelims guide: no {lb_} weightage table')
        for ge_, lbs_ in (('upsc-cds', ('English', 'General Knowledge', 'Elementary Mathematics')), ('upsc-nda', ('Mathematics', 'General Ability Test')),   # W2 batch 11 (15 Dec 2026)
                          ('appsc-assistant-executive-engineer', ('Paper I General Studies &amp; Mental Ability', 'Paper II Civil &amp; Mechanical Engineering', 'Paper III Civil Engineering', 'Paper III Mechanical Engineering'))):   # W2 batch 12
            _dg = open(os.path.join(SITE, ge_, 'syllabus-exam-pattern.html'), encoding='utf-8').read()
            for lb_ in lbs_:
                if f'{lb_}: questions per subject' not in _dg: errors.append(f'{ge_} guide: no {lb_} weightage table')
        # W2 batch 13 (15 Dec 2026): a group of more than 8 papers gets one column per year (UGC NET Paper 1: 12 papers, 4 years), none if all are from one year (SSC GD: 42 shifts of 2025)
        _ug2 = open(os.path.join(SITE, 'ugc-net', 'syllabus-exam-pattern.html'), encoding='utf-8').read()
        for lb_ in ('Paper 1 (Teaching &amp; Research Aptitude)', 'Political Science (Paper 2)'):
            if f'{lb_}: questions per subject' not in _ug2: errors.append(f'ugc-net guide: no {lb_} weightage table')
        if 'title="2 papers of 2026">2026</th>' not in _ug2: errors.append('ugc-net guide: Paper 1 table has no year columns')
        _gg = open(os.path.join(SITE, 'ssc-gd-constable', 'syllabus-exam-pattern.html'), encoding='utf-8').read()
        if 'Computer Based Exam: questions per subject' not in _gg or ' of 45</td>' not in _gg: errors.append('ssc-gd guide: weightage table should have "of 45" topic counts')
        for ge_, lb_ in (('bpsc-cce', 'Prelims General Studies'), ('rajasthan-cet', 'Graduation Level')):   # W2 batch 14 (15 Dec 2026): exams with no notification page of their own
            if f'{lb_}: questions per subject' not in open(os.path.join(SITE, ge_, 'syllabus-exam-pattern.html'), encoding='utf-8').read(): errors.append(f'{ge_} guide: no {lb_} weightage table')
        _cg = open(os.path.join(SITE, 'ssc-cgl', 'syllabus-exam-pattern.html'), encoding='utf-8').read()
        for lb_ in ('Tier-I', 'Tier-II Paper I'):
            if f'{lb_}: questions per subject' not in _cg: errors.append(f'ssc-cgl guide: no {lb_} weightage table')
        _og = open(os.path.join(SITE, 'opsc-aso', 'syllabus-exam-pattern.html'), encoding='utf-8').read()
        for lb_ in ('Paper I General Awareness', 'Paper II Reasoning &amp; Mathematics', 'Paper III English &amp; Odia'):
            if f'{lb_}: questions per subject' not in _og: errors.append(f'opsc-aso guide: no {lb_} weightage table')
        _hg = open(os.path.join(SITE, 'tgpsc-hmwssb-manager', 'syllabus-exam-pattern.html'), encoding='utf-8').read()
        for lb_ in ('Paper I General Studies', 'Paper II Civil Engineering', 'Paper II Computer Science &amp; IT', 'Paper II Electronics &amp; Communication'):
            if f'{lb_}: questions per subject' not in _hg: errors.append(f'hmwssb guide: no {lb_} weightage table')
        _dg = open(os.path.join(SITE, 'ap-dsc', 'syllabus-exam-pattern.html'), encoding='utf-8').read()
        for lb_ in ('School Assistant Social Studies', 'Secondary Grade Teacher (SGT)', 'School Assistant Mathematics', 'Physical Education Teacher (PET)'):
            if f'{lb_}: questions per subject' not in _dg: errors.append(f'ap-dsc guide: no {lb_} weightage table')
        if _dg.count('"@type": "Question"') != 8: errors.append('ap-dsc guide: expected 8 FAQ entries (5 written + 3 counted)')
        # W1 (14 Dec 2026): answer-first PYQs pages from src/pyq-pages.json (exact-match title, byline + Updated, table of every paper, FAQPage)
        for e_ in json.load(open(os.path.join(ROOT, 'src', 'pyq-pages.json'), encoding='utf-8'))['pages']:
            prel = f'{_gdir.get(e_, e_)}/pyqs.html'   # ssc-gd lives in /ssc-gd-constable/ (W1 batch 5, 15 Dec 2026)
            ph_ = open(os.path.join(SITE, prel), encoding='utf-8').read()
            if not re.search(r'<title>[^<]* PYQs with Answers: All \d+ Papers \(\d{4}(–\d{4})?\)</title>', ph_): errors.append(f'{prel}: no W1 title')
            if 'href="/"' not in ph_: errors.append(f'{prel}: no home link')
            if 'href="/about.html"' not in ph_ or 'Updated ' not in ph_: errors.append(f'{prel}: byline or Updated date missing')
            if 'id="all-papers"' not in ph_ or '"FAQPage"' not in ph_: errors.append(f'{prel}: papers table or FAQ data missing')
            if f'/{prel}</loc>' not in smx: errors.append(f'{prel} not in sitemap')
        # Papers lists /<exam>/papers/ (21 Dec 2026, tools/papers_list.py): ChatGPT links this page, so its own HTML starts with the counts, a table
        # of every paper (one row and link per paper), the PYQs page link, byline + Updated, and an FAQ (FAQPage); the exam home's text comes after
        _pj = json.load(open(os.path.join(ROOT, 'src', 'pyq-pages.json'), encoding='utf-8'))
        _pdir = dict(_gdir, **{'appsc-ae': 'appsc-assistant-engineer', 'appsc-env-engineer': 'appsc-assistant-environmental-engineer', 'appsc-aso': 'appsc-assistant-statistical-officer', 'appsc-hwo': 'appsc-hostel-welfare-officer', 'tgpsc-aee': 'tgpsc-assistant-executive-engineer', 'osssc-mlt': 'osssc-lab-technician'})
        for e_, w_ in {**_pj['papers_only'], **_pj['pages']}.items():
            _pd = _pdir.get(e_, e_)
            lh_ = open(os.path.join(SITE, _pd, 'papers', 'index.html'), encoding='utf-8').read()
            if 'id="papers-static"' not in lh_ or not (lh_.index('id="papers-static"') < lh_.index('id="view"') < lh_.index('id="papers-faq"') < lh_.index('id="home-static"')):
                errors.append(f'{_pd}/papers/: answer-first top or FAQ missing, or not before the exam home text'); continue
            top_ = lh_[lh_.index('id="papers-static"'):lh_.index('id="boot"')]
            m_ = re.search(r'<p>(\d+) [^<]* previous year question papers?[^<(]* \(\d{4}(–\d{4})?, [\d,]+ questions\)', top_)
            n_ = len(re.findall(r'<tr><td><a href="/[^"]*papers/[^"]+\.html">', top_))
            if not m_ or int(m_.group(1)) != n_: errors.append(f'{_pd}/papers/: {n_} rows in the table of papers, lede says {m_.group(1) if m_ else "nothing"}')
            if f'href="/{_pd}/pyqs.html"' not in top_ or 'href="/about.html"' not in top_ or 'Updated ' not in top_ or '<a href="/">Home</a>' not in top_: errors.append(f'{_pd}/papers/: PYQs link, byline, Updated or home link missing')
            if '"FAQPage"' not in lh_[:lh_.index('<body>')]: errors.append(f'{_pd}/papers/: no FAQPage data')
            if f'/{_pd}/papers/</loc>' not in smx: errors.append(f'{_pd}/papers/ not in sitemap')
            if 'id="top-topics"' in top_ and (top_.count('<li><b>') != 10 or 'Which topics are asked most' not in lh_): errors.append(f'{_pd}/papers/: ten most asked topics or their FAQ missing')
            if e_ in ('appsc-group-2', 'karnataka-fda-sda', 'rrb-ntpc', 'ts-police-constable', 'ssc-cgl') and 'id="top-topics"' not in top_: errors.append(f'{_pd}/papers/: no list of the most asked topics')
            if e_ == 'ctet' and (n_ != 20 or any(top_.count(x_) < 5 for x_ in ('21 January 2024', '7 July 2024', '14 December 2024', '7 February 2026'))): errors.append(f'{_pd}/papers/: the 20 papers of four CTET sessions are not all in the table')   # 21 Dec 2026
            if e_ == 'kpsc-kas' and (n_ != 10 or '24 August 2020' not in top_ or '20 August 2017' not in top_ or '19 April 2015' not in top_): errors.append(f'{_pd}/papers/: the 10 KAS prelims papers of 2026, 2024, 2020, 2017 and 2015 are not all in the table')   # 21 Dec 2026; 2020 added 22 Dec 2026
            if e_ == 'kpsc-kas' and 'the 2015 papers: answers by Learn with Anil' not in top_: errors.append(f'{_pd}/papers/: the top does not say that the 2015 answers are not KPSC\'s')
            if e_ == 'rrb-ntpc' and "the Hindi is Learn with Anil&#x27;s translation" not in open(os.path.join(SITE, 'rrb-ntpc', 'papers', 'rrb-ntpc-cbt-1-2021-4-january-shift-1-question-paper-with-answers.html'), encoding='utf-8').read().replace("Anil's", 'Anil&#x27;s'): errors.append('rrb-ntpc: the 4 January 2021 paper does not say whose Hindi it is')
            if e_ == 'rrb-ntpc' and (n_ != 24 or '28 December 2020' not in top_ or '29 December 2020' not in top_): errors.append(f'{_pd}/papers/: the 24 RRB NTPC shifts are not all in the table')
            if e_ == 'dsssb' and (n_ != 8 or 'Junior Secretariat Assistant' not in top_): errors.append(f'{_pd}/papers/: the 8 DSSSB papers are not all in the table')
            if e_ == 'ugc-net' and (n_ != 28 or '8 July 2018' not in top_ or '10 July 2016' not in top_): errors.append(f'{_pd}/papers/: the 28 UGC NET papers are not all in the table')
            if (e_ == 'upsc-cds' and (n_ != 23 or top_.count('7 February 2021') < 3)) or (e_ == 'upsc-nda' and (n_ != 18 or top_.count('18 April 2021') < 2)): errors.append(f'{_pd}/papers/: the 2021 papers of this exam are not all in the table')   # 21 Dec 2026
            if e_ == 'ssc-gd' and (n_ != 47 or top_.count('20 February 2024') < 3): errors.append(f'{_pd}/papers/: the 47 SSC GD shifts, with the three of 20 February 2024, are not all in the table')
            if e_ == 'ssc-mts' and (n_ != 15 or any(top_.count(x_) < 3 for x_ in ('7 July 2022', '8 July 2022', '14 September 2023', '30 September 2024'))): errors.append(f'{_pd}/papers/: the 15 SSC MTS shifts of 2022, 2023 and 2024 are not all in the table')
            if e_ == 'ssc-cgl' and (n_ != 29 or top_.count('14 July 2023') < 4 or '13 September 2025' not in top_ or '14 September 2025' not in top_): errors.append(f'{_pd}/papers/: the 29 SSC CGL papers, with all four shifts of 14 July 2023, are not all in the table')
            if e_ == 'appsc-group-2' and top_.count('Notification 11/2023') < 3: errors.append(f'{_pd}/papers/: the notification is not shown under the papers')
            if w_.get('own_answers') and ('its official answer' in lh_[:lh_.index('id="home-static"')] or 'Yes. The answers follow' in lh_[:lh_.index('id="home-static"')]): errors.append(f'{_pd}/papers/: calls the answers official although some are Learn with Anil\'s')
        for f_, x_ in (('ts-police-constable-answer-key-2026.html', 'ts-police-constable'), ('upsc-epfo-apfc-answer-key-2026.html', 'upsc-epfo'), ('rrb-ntpc-2026-notification.html', 'rrb-ntpc')):   # key and notification pages link the PYQs page too (21 Dec 2026)
            if f'href="/{x_}/pyqs.html"' not in open(os.path.join(SITE, f_), encoding='utf-8').read(): errors.append(f'{f_}: no link to the PYQs page')
        # General Kannada by grammar topic, in Kannada (21 Dec 2026, tools/kannada_pages.py, src/kannada-topics.json)
        _kr = 'kn/karnataka-fda-sda/general-kannada-pyqs.html'
        _kh = open(os.path.join(SITE, _kr), encoding='utf-8').read(); _kj = json.load(open(os.path.join(ROOT, 'src', 'kannada-topics.json'), encoding='utf-8'))['topics']
        if '<html lang="kn">' not in _kh or 'href="/"' not in _kh or 'href="/about.html"' not in _kh or 'ಅಪ್‌ಡೇಟ್' not in _kh: errors.append(f'{_kr}: lang, home link, byline or date missing')
        if f'>{sum(len(t["q"]) for t in _kj)}</b></td><td class="n">100%' not in _kh or _kh.count('<h3 id="') != len(_kj) or _kh.count(' ✓</li>') < 2 * len(_kj) or '"FAQPage"' not in _kh: errors.append(f'{_kr}: topic table, questions or FAQ data missing')
        if f'/{_kr}</loc>' not in smx or f'/{_kr})' not in _llms: errors.append(f'{_kr} not in sitemap or llms.txt')
        for f_ in ('karnataka-fda-sda/pyqs.html', 'karnataka-fda-sda/papers/index.html', 'kn/karnataka-fda-sda/pyqs.html', 'karnataka-fda-sda/subjects/kea-fda-sda-general-kannada-pyqs.html'):
            if not os.path.exists(os.path.join(SITE, f_)) or f'/{_kr}"' not in open(os.path.join(SITE, f_), encoding='utf-8').read(): errors.append(f'{f_}: no link to the General Kannada page')
        # Subject pages of the W1 exams (21 Dec 2026, tools/subject_top.py): answer-first lede with the counts, byline + Updated, most repeated topics, FAQ
        import glob as _gs
        for e_ in json.load(open(os.path.join(ROOT, 'src', 'pyq-pages.json'), encoding='utf-8'))['pages']:
            _sd = '' if e_ == 'appsc-group-2' else _gdir.get(e_, e_)
            _sp = _gs.glob(os.path.join(SITE, _sd, 'subjects', '*-pyqs.html'))
            if not _sp: errors.append(f'{e_}: no subject pages'); continue
            for f_ in _sp:
                sh_ = open(f_, encoding='utf-8').read(); srel = os.path.relpath(f_, SITE)
                m_ = re.search(r'>(\d+) [^<]* previous year questions? from (\d+) papers? \(\d{4}(–\d{4})?\), with ', sh_)
                if not m_: errors.append(f'{srel}: no answer-first line')
                if 'class="st-by">By <a href="/about.html"' not in sh_ or 'Updated ' not in sh_ or 'href="/"' not in sh_: errors.append(f'{srel}: byline, Updated or home link missing')
                if sh_.count('<h2 id="t') > 1 and 'id="most-asked"' not in sh_: errors.append(f'{srel}: no table of the most repeated topics')
                if f'/{srel}</loc>' not in smx: errors.append(f'{srel} not in sitemap')
        # W4 (14 Dec 2026): topic pages across exams from src/topic-pages.json, the /topics/ hub, and the PYQs pages linking them
        for t_ in json.load(open(os.path.join(ROOT, 'src', 'topic-pages.json'), encoding='utf-8'))['list']:
            trel = f'topics/{t_["slug"]}-pyqs.html'
            tp_ = os.path.join(SITE, trel)
            if not os.path.exists(tp_): errors.append(f'{trel}: topic page missing'); continue
            th_ = open(tp_, encoding='utf-8').read()
            if 'href="/"' not in th_: errors.append(f'{trel}: no home link')
            if 'href="/about.html"' not in th_ or 'Updated ' not in th_: errors.append(f'{trel}: byline or Updated date missing')
            if 'questions in each exam' not in th_ or '"FAQPage"' not in th_ or '✓' not in th_: errors.append(f'{trel}: exam table, answers or FAQ data missing')
            if f'/{trel}</loc>' not in smx: errors.append(f'{trel} not in sitemap')
            if f'/{trel})' not in _llms: errors.append(f'{trel} not in llms.txt')
        if not os.path.exists(os.path.join(SITE, 'topics', 'index.html')) or '/topics/</loc>' not in smx: errors.append('topics hub missing or not in sitemap')
        if '/topics/ancient-indian-history-pyqs.html"' not in open(os.path.join(SITE, 'topics', 'index.html'), encoding='utf-8').read(): errors.append('topics hub: no link to the W4 batch 3 pages')   # W4 batch 3 (14 Dec 2026)
        # W4 batch 4 (15 Dec 2026): topics from several tags ('tags') or finer than a tag ('match'), with their 'note' on which questions count
        _th4 = open(os.path.join(SITE, 'topics', 'index.html'), encoding='utf-8').read()
        for t_ in json.load(open(os.path.join(ROOT, 'src', 'topic-pages.json'), encoding='utf-8'))['list']:
            if not (t_.get('tags') or t_.get('match')): continue
            tp4 = os.path.join(SITE, 'topics', f'{t_["slug"]}-pyqs.html')
            if not os.path.exists(tp4): continue   # reported above
            if t_.get('note') and 'Which questions count' not in open(tp4, encoding='utf-8').read(): errors.append(f'topics/{t_["slug"]}-pyqs.html: no note on which questions count')
            if f'/topics/{t_["slug"]}-pyqs.html"' not in _th4: errors.append(f'topics hub: no link to {t_["slug"]}')
        # W4 batch 5 (15 Dec 2026): Physics, Chemistry, Computer Awareness, Parliament, Supreme Court pages; Biology & Health and Modern India now count their sibling tags
        if '/topics/computer-awareness-pyqs.html"' not in open(os.path.join(SITE, 'karnataka-fda-sda', 'pyqs.html'), encoding='utf-8').read(): errors.append('karnataka-fda-sda/pyqs.html: no link to the Computer Awareness topic page')
        if 'href="/upsc-cds/subjects/' not in open(os.path.join(SITE, 'topics', 'biology-health-pyqs.html'), encoding='utf-8').read(): errors.append('topics/biology-health-pyqs.html: the Biology tag (UPSC CDS) is not counted')
        # W6 for the topic pages (15 Dec 2026): /te/topics/<slug>-pyqs.html ('lang' in src/topic-pages.json), the questions with the board's own Telugu text
        _tl = json.load(open(os.path.join(ROOT, 'src', 'topic-pages.json'), encoding='utf-8')).get('lang', [])
        _TLW = {'te': ('అప్‌డేట్', r'[ఀ-౿]', '[ಀ-೿ऀ-ॣ०-ॿ]'), 'kn': ('ಅಪ್‌ಡೇಟ್', r'[ಀ-೿]', '[ఀ-౿ऀ-ॣ०-ॿ]'), 'hi': ('अपडेट', r'[ऀ-ॿ]', '[ఀ-౿ಀ-೿]')}
        _tlangs = {}
        for L_ in _tl: _tlangs.setdefault(L_['of'], []).append(L_['lang'])
        for L_ in _tl:
            lrel_, erel_ = f'{L_["lang"]}/topics/{L_["of"]}-pyqs.html', f'topics/{L_["of"]}-pyqs.html'
            lp_ = os.path.join(SITE, lrel_)
            if not os.path.exists(lp_): errors.append(f'{lrel_}: regional topic page missing'); continue
            lh_ = open(lp_, encoding='utf-8').read()
            lb_ = re.sub(r'<script.*?</script>|<style.*?</style>', '', lh_, flags=re.S)
            if f'<html lang="{L_["lang"]}">' not in lh_ or 'href="/"' not in lh_: errors.append(f'{lrel_}: html lang or home link missing')
            _lw = _TLW[L_['lang']]   # date word, own script, other scripts (Kannada added 16 Dec 2026)
            if 'href="/about.html"' not in lh_ or _lw[0] not in lh_: errors.append(f'{lrel_}: byline or date missing')
            if 'id="exams"' not in lh_ or 'id="latest"' not in lh_ or '"FAQPage"' not in lh_ or f'"inLanguage": "{L_["lang"]}"' not in lh_: errors.append(f'{lrel_}: exam table, latest questions or FAQ data missing')
            if lb_.count('✓</b>') < 10 or len(re.findall(_lw[1], lb_)) < 2000: errors.append(f'{lrel_}: fewer than 10 answered questions, or little text in the page language')
            if re.search(_lw[2], lb_): errors.append(f'{lrel_}: text in another Indian script')   # the dandas (U+0964, U+0965) are shared punctuation: TS papers write Telugu "కీ॥శ॥"
            for o_ in _tlangs.get(L_['of'], []):   # hreflang to every other language version of the same topic
                if o_ != L_['lang'] and f'hreflang="{o_}" href="https://learnwithanil.in/{o_}/topics/{L_["of"]}-pyqs.html"' not in lh_: errors.append(f'{lrel_}: no hreflang to its {o_} version')
            if f'hreflang="en" href="https://learnwithanil.in/{erel_}"' not in lh_ or f'href="/{erel_}"' not in lh_: errors.append(f'{lrel_}: no hreflang or link to the English topic page')
            eh_ = open(os.path.join(SITE, erel_), encoding='utf-8').read()
            if f'hreflang="{L_["lang"]}" href="https://learnwithanil.in/{lrel_}"' not in eh_ or f'href="/{lrel_}"' not in eh_: errors.append(f'{erel_}: no hreflang or link to {lrel_}')
            if f'/{lrel_}</loc>' not in smx: errors.append(f'{lrel_} not in sitemap')
            if f'/{lrel_})' not in _llms: errors.append(f'{lrel_} not in llms.txt')
            if f'href="/{lrel_}"' not in _th4: errors.append(f'topics hub: no link to {lrel_}')
        if any(L_['of'] == 'andhra-pradesh-economy' for L_ in _tl) and 'href="/te/topics/andhra-pradesh-economy-pyqs.html"' not in open(os.path.join(SITE, 'te', 'appsc-group-2', 'pyqs.html'), encoding='utf-8').read():
            errors.append('te/appsc-group-2/pyqs.html: no link to the Telugu AP Economy topic page')
        if any(L_['of'] == 'computer-awareness' and L_['lang'] == 'kn' for L_ in _tl) and 'href="/kn/topics/computer-awareness-pyqs.html"' not in open(os.path.join(SITE, 'kn', 'karnataka-fda-sda', 'pyqs.html'), encoding='utf-8').read():
            errors.append('kn/karnataka-fda-sda/pyqs.html: no link to the Kannada Computer Awareness topic page')   # Kannada topic pages (16 Dec 2026)
        if any(L_['of'] == 'indian-geography' and L_['lang'] == 'hi' for L_ in _tl) and 'href="/hi/topics/indian-geography-pyqs.html"' not in open(os.path.join(SITE, 'hi', 'rrb-ntpc', 'pyqs.html'), encoding='utf-8').read():
            errors.append('hi/rrb-ntpc/pyqs.html: no link to the Hindi Indian Geography topic page')   # Hindi topic pages (16 Dec 2026)
        for L_ in _tl:   # Hindi topic pages count no Marathi (MPSC) question and no paper whose answers are Learn with Anil's own (16 Dec 2026)
            if L_['lang'] == 'hi' and os.path.exists(os.path.join(SITE, 'hi', 'topics', f'{L_["of"]}-pyqs.html')):
                _hh = open(os.path.join(SITE, 'hi', 'topics', f'{L_["of"]}-pyqs.html'), encoding='utf-8').read()
                if re.search(r'href="/mpsc-group-c/(subjects|q)/', _hh): errors.append(f'hi/topics/{L_["of"]}-pyqs.html: counts Marathi (MPSC) questions')   # the footer links the MPSC home on every page
        if any(L_['of'] == 'telangana-history-culture' for L_ in _tl) and 'href="/te/topics/telangana-history-culture-pyqs.html"' not in open(os.path.join(SITE, 'te', 'ts-police-constable', 'pyqs.html'), encoding='utf-8').read():
            errors.append('te/ts-police-constable/pyqs.html: no link to the Telugu Telangana History topic page')
        # W4 batch 9 (17 Dec 2026): state topic pages (Telangana movement, AP Reorganisation Act, Karnataka history, geography and economy, Telangana economy);
        # the Telangana History & Culture page now counts TGPSC Group 1 and 2, the AP History page APPSC Group 2
        _tsl = {t_['slug'] for t_ in json.load(open(os.path.join(ROOT, 'src', 'topic-pages.json'), encoding='utf-8'))['list']}
        if 'telangana-movement-state-formation' in _tsl and 'href="/topics/telangana-movement-state-formation-pyqs.html"' not in open(os.path.join(SITE, 'tgpsc-group-2', 'pyqs.html'), encoding='utf-8').read():
            errors.append('tgpsc-group-2/pyqs.html: no link to the Telangana Movement topic page')
        if 'karnataka-history' in _tsl and 'href="/topics/karnataka-history-pyqs.html"' not in open(os.path.join(SITE, 'karnataka-fda-sda', 'pyqs.html'), encoding='utf-8').read():
            errors.append('karnataka-fda-sda/pyqs.html: no link to the Karnataka History topic page')
        if 'href="/tgpsc-group-1/subjects/' not in open(os.path.join(SITE, 'topics', 'telangana-history-culture-pyqs.html'), encoding='utf-8').read():
            errors.append('topics/telangana-history-culture-pyqs.html: TGPSC Group 1 questions are not counted')
        if 'href="/subjects/appsc-group-2-' not in open(os.path.join(SITE, 'topics', 'andhra-pradesh-history-pyqs.html'), encoding='utf-8').read():
            errors.append('topics/andhra-pradesh-history-pyqs.html: APPSC Group 2 questions are not counted')
        for f_ in __import__('glob').glob(os.path.join(SITE, '*', 'topics', '*-pyqs.html')):   # 17 Dec 2026: the latest questions of a regional topic page (shown with options) include none whose other options are Learn with Anil's
            _lt = open(f_, encoding='utf-8').read().split('id="latest"', 1)[-1].split('id="faq"', 1)[0]   # the "asked again" list shows only the answer, so it may name them
            if re.search(r'href="/(appsc-group-2/)?q/[sm]2019|href="/appsc-group-1/q/p20(19|23)', _lt):
                errors.append(f'{os.path.relpath(f_, SITE)}: a latest question is an APPSC 2019 / 2023 one whose other options are by Learn with Anil')
        # W1 batches 4-7 (15 Dec 2026): every W1 title within 65 characters ('name' in the entry where the site name is long), stage_text in the lede
        for e_ in json.load(open(os.path.join(ROOT, 'src', 'pyq-pages.json'), encoding='utf-8'))['pages']:
            t1_ = re.search(r'<title>([^<]*)</title>', open(os.path.join(SITE, _gdir.get(e_, e_), 'pyqs.html'), encoding='utf-8').read())
            if t1_ and len(t1_.group(1).replace('&amp;', '&')) > 65: errors.append(f'{e_}/pyqs.html: W1 title longer than 65 characters')
        if 'English (8 papers), General Knowledge (8)' not in open(os.path.join(SITE, 'upsc-cds', 'pyqs.html'), encoding='utf-8').read(): errors.append('upsc-cds/pyqs.html: stage_text not used')
        # W1 (18 Dec 2026): entries with 'own_answers' (answers partly or wholly Learn with Anil's) never say "its official answer", and their
        # "Are the answers official?" FAQ is the entry's own 'answers' text, not "Yes. The answers follow ..."
        for e_, w_ in json.load(open(os.path.join(ROOT, 'src', 'pyq-pages.json'), encoding='utf-8'))['pages'].items():
            if not w_.get('own_answers'): continue
            oh_ = open(os.path.join(SITE, _gdir.get(e_, e_), 'pyqs.html'), encoding='utf-8').read()
            if 'its official answer' in oh_: errors.append(f'{e_}/pyqs.html: says "its official answer" although some answers are Learn with Anil\'s')
            if 'Yes. The answers follow' in oh_ or (w_.get('answers') and json.dumps(w_['answers'], ensure_ascii=False)[1:40] not in oh_):
                errors.append(f'{e_}/pyqs.html: "Are the answers official?" FAQ is not the entry\'s own answer')
        if '/topics/environment-ecology-pyqs.html"' not in open(os.path.join(SITE, 'appsc-group-2', 'pyqs.html'), encoding='utf-8').read(): errors.append('appsc-group-2/pyqs.html: no link to the topic pages')
        _ng = open(os.path.join(SITE, 'rrb-ntpc', 'syllabus-exam-pattern.html'), encoding='utf-8').read()
        for lb_ in ('Graduate CBT-1', 'Graduate CBT-2', 'Undergraduate CBT-1', 'Undergraduate CBT-2'):
            if f'{lb_}: questions per subject' not in _ng: errors.append(f'rrb-ntpc guide: no {lb_} weightage table')
        # W6 (14 Dec 2026): Telugu PYQs pages /te/<exam>/pyqs.html from src/lang-pages.json, hreflang both ways, linked from the English PYQs page and the exam home
        for e_ in json.load(open(os.path.join(ROOT, 'src', 'lang-pages.json'), encoding='utf-8'))['pages']:
            pb_ = 'appsc-group-2' if e_['exam'] == 'appsc-group-2' else _gdir.get(e_['exam'], e_['exam'])   # ssc-gd -> ssc-gd-constable (W6 batch 9, 15 Dec 2026)
            lrel = f'{e_["lang"]}/{pb_}/pyqs.html'
            lp_ = os.path.join(SITE, lrel)
            if not os.path.exists(lp_): errors.append(f'{lrel}: regional-language page missing'); continue
            lh_ = open(lp_, encoding='utf-8').read()
            if f'<html lang="{e_["lang"]}">' not in lh_: errors.append(f'{lrel}: html lang not set')
            if 'href="/"' not in lh_: errors.append(f'{lrel}: no home link')
            if 'href="/about.html"' not in lh_ or {'te': 'అప్‌డేట్', 'kn': 'ಅಪ್‌ಡೇಟ್', 'hi': 'अपडेट'}[e_['lang']] not in lh_: errors.append(f'{lrel}: byline or date missing')   # Kannada pages since W6 batch 5 (14 Dec 2026), Hindi since W6 batch 7 (15 Dec)
            if e_['lang'] == 'kn' and ('ಹಳೆಯ ಪ್ರಶ್ನೆಪತ್ರಿಕೆ' not in lh_ or 'తెలుగు' in lh_): errors.append(f'{lrel}: Kannada page has no Kannada heading, or Telugu text')
            if e_['lang'] == 'hi' and ('पिछले प्रश्न पत्र उत्तर सहित' not in lh_ or 'विषयवार प्रश्न' not in lh_ or 'जुपुडी अनिल कुमार' not in lh_
                                       or re.search(r'[\u0C00-\u0CFF]', re.sub(r'<script.*?</script>|<style.*?</style>', '', lh_, flags=re.S))): errors.append(f'{lrel}: Hindi page has no Hindi heading or byline, or Telugu / Kannada text')   # the shared app script has Telugu words
            if 'id="all-papers"' not in lh_ or '"FAQPage"' not in lh_ or '✓' not in lh_: errors.append(f'{lrel}: papers table, answers or FAQ data missing')
            if f'hreflang="en" href="https://learnwithanil.in/{pb_}/pyqs.html"' not in lh_: errors.append(f'{lrel}: no hreflang to the English page')
            if f'/{lrel}</loc>' not in smx: errors.append(f'{lrel} not in sitemap')
            if f'/{lrel})' not in _llms: errors.append(f'{lrel} not in llms.txt')
            eh_ = open(os.path.join(SITE, pb_, 'pyqs.html'), encoding='utf-8').read()
            if f'hreflang="{e_["lang"]}" href="https://learnwithanil.in/{lrel}"' not in eh_ or f'href="/{lrel}"' not in eh_: errors.append(f'{pb_}/pyqs.html: no hreflang or link to {lrel}')
            if f'href="/{lrel}"' not in open(os.path.join(SITE, pb_, 'index.html') if e_['exam'] != 'appsc-group-2' else os.path.join(SITE, 'appsc-group-2', 'index.html'), encoding='utf-8').read(): errors.append(f'{lrel}: not linked from the exam home')
        if any(x_['lang'] == 'kn' for x_ in json.load(open(os.path.join(ROOT, 'src', 'lang-pages.json'), encoding='utf-8'))['pages']) and '## Previous year question papers and exam guides in Kannada (ಕನ್ನಡ)' not in _llms:
            errors.append('llms.txt: no Kannada section')
        if any(x_['lang'] == 'hi' for x_ in json.load(open(os.path.join(ROOT, 'src', 'lang-pages.json'), encoding='utf-8'))['pages']) and '## Previous year question papers and exam guides in Hindi (हिंदी)' not in _llms:
            errors.append('llms.txt: no Hindi section')   # W6 batch 7 (15 Dec 2026)
        # W6 batch 3 (14 Dec 2026): Telugu exam guides /te/<exam>/syllabus-exam-pattern.html ('guides' in src/lang-pages.json), hreflang both ways with the English guide
        for e_ in json.load(open(os.path.join(ROOT, 'src', 'lang-pages.json'), encoding='utf-8')).get('guides', []):
            e_ = dict(e_, exam=_gdir.get(e_['exam'], e_['exam']))   # ssc-gd -> ssc-gd-constable (W6 batch 13, 15 Dec 2026)
            grel_ = f'{e_["exam"]}/syllabus-exam-pattern.html'
            lrel = f'{e_["lang"]}/{grel_}'
            lp_ = os.path.join(SITE, lrel)
            if not os.path.exists(lp_): errors.append(f'{lrel}: regional guide missing'); continue
            lh_ = open(lp_, encoding='utf-8').read()
            if f'<html lang="{e_["lang"]}">' not in lh_: errors.append(f'{lrel}: html lang not set')
            if 'href="/"' not in lh_: errors.append(f'{lrel}: no home link')
            if 'href="/about.html"' not in lh_ or {'te': 'అప్‌డేట్', 'kn': 'ಅಪ್‌ಡೇಟ್', 'hi': 'अपडेट'}[e_['lang']] not in lh_: errors.append(f'{lrel}: byline or date missing')   # Kannada guides since W6 batch 6, Hindi since batch 11 (15 Dec 2026)
            if 'id="pattern"' not in lh_ or 'id="weightage"' not in lh_ or {'te': 'సబ్జెక్టుల వారీగా ప్రశ్నలు', 'kn': 'ವಿಷಯವಾರು ಪ್ರಶ್ನೆಗಳು', 'hi': 'विषयवार प्रश्न'}[e_['lang']] not in lh_ or '"FAQPage"' not in lh_: errors.append(f'{lrel}: pattern, weightage table or FAQ data missing')
            if e_['lang'] == 'kn' and re.search(r'[\u0C00-\u0C7F]', re.sub(r'<script.*?</script>|<style.*?</style>', '', lh_, flags=re.S)): errors.append(f'{lrel}: Kannada guide has Telugu text')   # the shared app script has Telugu words
            if e_['lang'] == 'hi' and ('जुपुडी अनिल कुमार' not in lh_ or re.search(r'[\u0C00-\u0CFF]', re.sub(r'<script.*?</script>|<style.*?</style>', '', lh_, flags=re.S))): errors.append(f'{lrel}: Hindi guide has no Hindi byline, or Telugu / Kannada text')   # W6 batch 11 (15 Dec 2026)
            if f'hreflang="en" href="https://learnwithanil.in/{grel_}"' not in lh_: errors.append(f'{lrel}: no hreflang to the English guide')
            if f'/{lrel}</loc>' not in smx: errors.append(f'{lrel} not in sitemap')
            if f'/{lrel})' not in _llms: errors.append(f'{lrel} not in llms.txt')
            gh_ = open(os.path.join(SITE, grel_), encoding='utf-8').read()
            if f'hreflang="{e_["lang"]}" href="https://learnwithanil.in/{lrel}"' not in gh_ or f'href="/{lrel}"' not in gh_: errors.append(f'{grel_}: no hreflang or link to {lrel}')
            for src_ in (f'{e_["exam"]}/pyqs.html', f'{e_["exam"]}/index.html', f'{e_["lang"]}/{e_["exam"]}/pyqs.html'):
                if os.path.exists(os.path.join(SITE, src_)) and f'href="/{lrel}"' not in open(os.path.join(SITE, src_), encoding='utf-8').read(): errors.append(f'{lrel}: not linked from {src_}')
        # W8 (21 Dec 2026): free chapter summaries from the books, /ap-history/<chapter>.html (tools/chapter_notes.py, src/chapter-notes/)
        sys.path.insert(0, os.path.join(ROOT, 'tools')); import chapter_notes as _cn
        for b_, chs_, qm_ in _cn.load(os.path.join(ROOT, 'src')):
            hub_ = open(os.path.join(SITE, b_['dir'], 'index.html'), encoding='utf-8').read() if chs_ else ''
            if chs_ and (f'/{b_["dir"]}/</loc>' not in smx or 'href="/"' not in hub_ or 'href="/about.html"' not in hub_ or hub_.count('<tr><th scope="row">') < len(b_['chapters'])): errors.append(f'{b_["dir"]}/: hub not in sitemap, or home link, byline or chapter table missing')
            for c_ in chs_:
                crel = f'{b_["dir"]}/{c_["slug"]}.html'; ch_ = open(os.path.join(SITE, crel), encoding='utf-8').read(); cm_ = ch_[ch_.index('<body'):]
                if not 500 <= _cn.words(c_) <= 1100: errors.append(f'{crel}: the summary has {_cn.words(c_)} words (600-900 wanted)')
                if 'href="/"' not in cm_ or 'href="/about.html"' not in cm_ or f'Updated {c_["updated"]}' not in cm_: errors.append(f'{crel}: home link, byline or Updated missing')
                if cm_.count('class="cn-q"') != len(qm_.get(str(c_['n']), [])) or cm_.count(' ✓') < len(qm_.get(str(c_['n']), [])): errors.append(f'{crel}: chapter questions or official answers missing')
                if '"FAQPage"' not in cm_ or f'href="{b_["page"]}"' not in cm_: errors.append(f'{crel}: FAQ data or book link missing')
                if c_.get('sources') and ('id="sources"' not in cm_ or cm_.count('<li>') < len(c_['sources'])): errors.append(f'{crel}: the sources are not shown')
                if f'/{crel}</loc>' not in smx or f'/{crel})' not in _llms or f'href="/{crel}"' not in hub_: errors.append(f'{crel} not in sitemap, llms.txt or the hub')
            if chs_ and not os.path.exists(os.path.join(SITE, b_['page'].lstrip('/'))): errors.append(f'{b_["id"]}: book page {b_["page"]} missing')
            for f_ in {'aphist': ('appsc-group-2/pyqs.html', 'appsc-group-1/pyqs.html', 'topics/andhra-pradesh-history-pyqs.html'),
                       'apeco': ('appsc-group-2/pyqs.html', 'appsc-group-1/pyqs.html', 'topics/andhra-pradesh-economy-pyqs.html'),
                       'kpol': ('karnataka-fda-sda/pyqs.html', 'kea-ao-aao/pyqs.html')}.get(b_['id'], ()) if chs_ else ():
                if f'href="/{b_["dir"]}/"' not in open(os.path.join(SITE, f_), encoding='utf-8').read(): errors.append(f'{f_}: no link to the {b_["name"]} notes')
        # W5 (15 Dec 2026): state GK pages /gk/<state>/<slug>.html from src/gk-pages.json (official tables, "As of", the PYQs on the facts, FAQ), hub /gk/
        _gkp = os.path.join(ROOT, 'src', 'gk-pages.json')
        _gkc = json.load(open(_gkp, encoding='utf-8'))['list'] if os.path.exists(_gkp) else []
        _gkhub = open(os.path.join(SITE, 'gk', 'index.html'), encoding='utf-8').read() if os.path.exists(os.path.join(SITE, 'gk', 'index.html')) else ''
        if _gkc and (not _gkhub or '/gk/</loc>' not in smx or 'href="/"' not in _gkhub): errors.append('gk/: state GK hub missing, without home link or not in sitemap')
        for e_ in _gkc:
            rel_ = f'gk/{e_["state"]}/{e_["slug"]}.html'
            p_ = os.path.join(SITE, rel_)
            if not os.path.exists(p_): errors.append(f'{rel_}: GK page missing'); continue
            h_ = open(p_, encoding='utf-8').read()
            if 'href="/"' not in h_: errors.append(f'{rel_}: no home link')
            if 'href="/about.html"' not in h_ or 'Updated ' not in h_ or 'As of ' not in h_: errors.append(f'{rel_}: byline, Updated or As of missing')
            if h_.count('<table class="facts">') < len(e_['tables']): errors.append(f'{rel_}: a table is missing')
            if e_.get('qids') and ('id="asked"' not in h_ or h_.count(' ✓</b>') < len(e_['qids'])): errors.append(f'{rel_}: "Asked in exams" box or an official answer missing')
            if e_.get('faqs') and '"FAQPage"' not in h_: errors.append(f'{rel_}: FAQPage data missing')
            if f'/{rel_}</loc>' not in smx: errors.append(f'{rel_} not in sitemap')
            if f'/{rel_})' not in _llms: errors.append(f'{rel_} not in llms.txt')
            if f'href="/{rel_}"' not in _gkhub: errors.append(f'{rel_}: not linked from /gk/')
            _t = re.search(r'<title>(.*?)</title>', h_, re.S)
            if not _t or len(__import__('html').unescape(_t.group(1))) > 65: errors.append(f'{rel_}: title missing or longer than 65 characters')
            ex_ = e_['qids'][0].split('/')[0] if e_.get('qids') else None
            if ex_ and f'href="/{rel_}"' not in open(os.path.join(SITE, _gdir.get(ex_, ex_), 'pyqs.html'), encoding='utf-8').read(): errors.append(f'{rel_}: not linked from {ex_} pyqs.html')
        # W9 (15 Dec 2026): the exam eligibility checker /tools/exam-eligibility-checker.html from src/eligibility.json (rules table, checker, FAQ)
        _elp = os.path.join(ROOT, 'src', 'eligibility.json')
        if os.path.exists(_elp):
            _elc = json.load(open(_elp, encoding='utf-8'))['list']
            _elr = 'tools/exam-eligibility-checker.html'
            _elf = os.path.join(SITE, _elr)
            if not os.path.exists(_elf): errors.append(f'{_elr}: eligibility checker missing')
            else:
                h_ = open(_elf, encoding='utf-8').read()
                if 'href="/"' not in h_: errors.append(f'{_elr}: no home link')
                if 'href="/about.html"' not in h_ or 'Updated ' not in h_: errors.append(f'{_elr}: byline or Updated missing')
                _rt = h_.split('id="rules"', 1)[1].split('</table>', 1)[0] if 'id="rules"' in h_ else ''
                if _rt.count('<tr>') != len(_elc) + 1: errors.append(f'{_elr}: the rules table should have {len(_elc)} exams')
                if 'id="ecgo"' not in h_ or 'id="ecdob"' not in h_: errors.append(f'{_elr}: the checker form is missing')
                if '"FAQPage"' not in h_: errors.append(f'{_elr}: FAQPage data missing')
                if f'/{_elr}</loc>' not in smx: errors.append(f'{_elr} not in sitemap')
                if f'/{_elr})' not in _llms: errors.append(f'{_elr} not in llms.txt')
                _t = re.search(r'<title>(.*?)</title>', h_, re.S)
                if not _t or len(__import__('html').unescape(_t.group(1))) > 65: errors.append(f'{_elr}: title missing or longer than 65 characters')
                for ex_ in ('upsc-prelims', 'ts-police-si'):
                    for rel_ in (f'{ex_}/pyqs.html', f'{ex_}/syllabus-exam-pattern.html'):
                        if f'href="/{_elr}"' not in open(os.path.join(SITE, rel_), encoding='utf-8').read(): errors.append(f'{rel_}: does not link the eligibility checker')
        # W9 batch 2 (15 Dec 2026): the marks calculator /tools/marks-calculator.html from src/marks-calc.json (rules table, calculator, guessing table, FAQ)
        _mcp = os.path.join(ROOT, 'src', 'marks-calc.json')
        if os.path.exists(_mcp):
            _mcc = json.load(open(_mcp, encoding='utf-8'))['list']
            _mcr = 'tools/marks-calculator.html'
            _mcf = os.path.join(SITE, _mcr)
            if not os.path.exists(_mcf): errors.append(f'{_mcr}: marks calculator missing')
            else:
                h_ = open(_mcf, encoding='utf-8').read()
                if 'href="/"' not in h_: errors.append(f'{_mcr}: no home link')
                if 'href="/about.html"' not in h_ or 'Updated ' not in h_: errors.append(f'{_mcr}: byline or Updated missing')
                _rt = h_.split('id="rules"', 1)[1].split('</table>', 1)[0] if 'id="rules"' in h_ else ''
                if _rt.count('<tr>') != len(_mcc) + 1: errors.append(f'{_mcr}: the rules table should have {len(_mcc)} papers')
                if 'id="mcgo"' not in h_ or 'id="mcp"' not in h_ or 'id="guessing"' not in h_: errors.append(f'{_mcr}: the calculator or the guessing table is missing')
                if '"FAQPage"' not in h_: errors.append(f'{_mcr}: FAQPage data missing')
                if f'/{_mcr}</loc>' not in smx: errors.append(f'{_mcr} not in sitemap')
                if f'/{_mcr})' not in _llms: errors.append(f'{_mcr} not in llms.txt')
                _t = re.search(r'<title>(.*?)</title>', h_, re.S)
                if not _t or len(__import__('html').unescape(_t.group(1))) > 65: errors.append(f'{_mcr}: title missing or longer than 65 characters')
                for rel_ in ('ts-police-constable/pyqs.html', 'ts-police-constable/syllabus-exam-pattern.html', 'upsc-prelims/syllabus-exam-pattern.html',
                             'ts-police-constable-answer-key-2026.html', 'ts-police-si-key-2026-marks-checker.html'):
                    if f'href="/{_mcr}#' not in open(os.path.join(SITE, rel_), encoding='utf-8').read(): errors.append(f'{rel_}: does not link the marks calculator')
        # SEO roadmap (14 Dec 2026): short titles (<= 65 characters) on every exam home and paper page; "What this paper tells you" on the money pages
        for rel in ('ts-police-si/index.html', 'appsc-group-2/index.html', 'ts-police-si/papers/ts-police-si-mains-2023-paper-3-arithmetic-reasoning-question-paper-with-answers.html',
                    'papers/appsc-group-2-mains-2025-paper-2-question-paper-with-answers.html', 'rrb-ntpc/index.html'):
            t_ = re.search(r'<title>(.*?)</title>', open(os.path.join(SITE, rel), encoding='utf-8').read(), re.S)
            if not t_ or len(__import__('html').unescape(t_.group(1))) > 65: errors.append(f'{rel}: title missing or longer than 65 characters')
        _pin = {k: v for k, v in json.load(open(os.path.join(ROOT, 'src', 'paper-insights.json'), encoding='utf-8')).items() if not k.startswith('_')}
        _ins = 0
        for dp_, _, fs_ in os.walk(SITE):
            for f_ in fs_:
                if f_.endswith('.html') and os.sep + 'papers' in dp_ and f_ != 'index.html':
                    h_ = open(os.path.join(dp_, f_), encoding='utf-8').read()
                    # every paper and NCERT chapter page (14 Dec 2026, open checks 2 and 3): title <= 65, description <= 155 characters
                    t_ = re.search(r'<title>(.*?)</title>', h_, re.S); d_ = re.search(r'<meta name="description" content="(.*?)"', h_)
                    if not t_ or len(__import__('html').unescape(t_.group(1))) > 65: errors.append(f'{f_}: title missing or longer than 65 characters')
                    if not d_ or len(__import__('html').unescape(d_.group(1))) > 155: errors.append(f'{f_}: description missing or longer than 155 characters')
                    if 'What this paper tells you' in h_:
                        _ins += 1
                        # the topic list is shown when another paper on the site asked the same topics (the only ECE or CS paper of an exam has none)
                        if 'Explanations: <a href="/about.html">' not in h_ or (('were also asked in the other' in h_) != ('Topics of this paper asked again' in h_)):
                            errors.append(f'{f_}: insight byline missing, or the repeated-topics line and list do not match')
        # descriptive Mains year pages (APPSC G1, UPSC GS, Anthropology, IFoS, TGPSC G1; 14 Dec 2026): title <= 65, description <= 155
        _nmy = 0
        for dp_, _, fs_ in os.walk(SITE):
            if not dp_.endswith((os.sep + 'mains-pyqs', os.sep + 'anthropology-pyqs')): continue
            for f_ in fs_:
                if not re.match(r'\d{4}-(gs\d|paper-\d)\.html$', f_): continue
                _nmy += 1
                h_ = open(os.path.join(dp_, f_), encoding='utf-8').read()
                t_ = re.search(r'<title>(.*?)</title>', h_, re.S); d_ = re.search(r'<meta name="description" content="(.*?)"', h_)
                if not t_ or len(__import__('html').unescape(t_.group(1))) > 65: errors.append(f'{dp_[len(SITE):]}/{f_}: Mains title missing or longer than 65 characters')
                if not d_ or len(__import__('html').unescape(d_.group(1))) > 155: errors.append(f'{dp_[len(SITE):]}/{f_}: Mains description missing or longer than 155 characters')
        if _nmy < 80: errors.append(f'Mains year pages: only {_nmy} found (expected 83)')
        # Mains subject-wise part pages (APPSC G1 41, UPSC GS 22, Anthropology 28, IFoS 11; 14 Dec 2026): title <= 65, description <= 155, titles unique
        _nmp, _mpt = 0, {}
        for dp_, _, fs_ in os.walk(SITE):
            if not dp_.endswith((os.sep + 'mains-pyqs', os.sep + 'anthropology-pyqs')) or 'tgpsc-group-1' in dp_: continue
            for f_ in fs_:
                if not re.match(r'(gs\d|paper-\d)-[a-z0-9-]+\.html$', f_) or re.search(r'-q\d+[a-z]?\.html$', f_): continue
                _nmp += 1
                h_ = open(os.path.join(dp_, f_), encoding='utf-8').read()
                t_ = re.search(r'<title>(.*?)</title>', h_, re.S); d_ = re.search(r'<meta name="description" content="(.*?)"', h_)
                if not t_ or len(__import__('html').unescape(t_.group(1))) > 65: errors.append(f'{dp_[len(SITE):]}/{f_}: Mains part title missing or longer than 65 characters')
                if not d_ or len(__import__('html').unescape(d_.group(1))) > 155: errors.append(f'{dp_[len(SITE):]}/{f_}: Mains part description missing or longer than 155 characters')
                if t_:
                    if t_.group(1) in _mpt: errors.append(f'{dp_[len(SITE):]}/{f_}: same title as {_mpt[t_.group(1)]}')
                    _mpt[t_.group(1)] = f_
        if _nmp < 100: errors.append(f'Mains part pages: only {_nmp} found (expected 102)')
        # board landing pages rewritten from the Bing numbers of 14-19 Dec (21 Dec 2026): title <= 65, description <= 155; the KEA page lists KEA AO & AAO
        for l_ in ('kea-pyqs.html', 'mpsc-pyqs.html', 'tnpsc-pyqs.html', 'ts-police-pyqs.html'):
            h_ = open(os.path.join(SITE, l_), encoding='utf-8').read()
            t_ = re.search(r'<title>(.*?)</title>', h_, re.S); d_ = re.search(r'<meta name="description" content="(.*?)"', h_)
            if not t_ or len(__import__('html').unescape(t_.group(1))) > 65: errors.append(f'{l_}: title missing or longer than 65 characters')
            if not d_ or len(__import__('html').unescape(d_.group(1))) > 155: errors.append(f'{l_}: description missing or longer than 155 characters')
            if l_ == 'kea-pyqs.html' and 'kea-ao-aao/papers/' not in h_: errors.append('kea-pyqs.html: the KEA AO & AAO papers are missing')
        # mock-test pages (/<exam>/mock-test.html and /ap-dsc/<post>-mock-test.html; 21 Dec 2026): title <= 65, description <= 155, titles unique and not the exam home's
        _nmt, _mtt = 0, {}
        for d_e in os.listdir(SITE):
            if not os.path.isdir(os.path.join(SITE, d_e)): continue
            for f_ in os.listdir(os.path.join(SITE, d_e)):
                if not f_.endswith('mock-test.html'): continue
                _nmt += 1
                h_ = open(os.path.join(SITE, d_e, f_), encoding='utf-8').read()
                t_ = re.search(r'<title>(.*?)</title>', h_, re.S); d_ = re.search(r'<meta name="description" content="(.*?)"', h_)
                if not t_ or len(__import__('html').unescape(t_.group(1))) > 65: errors.append(f'{d_e}/{f_}: mock-test title missing or longer than 65 characters')
                if not d_ or len(__import__('html').unescape(d_.group(1))) > 155: errors.append(f'{d_e}/{f_}: mock-test description missing or longer than 155 characters')
                if t_:
                    if t_.group(1) in _mtt: errors.append(f'{d_e}/{f_}: same title as {_mtt[t_.group(1)]}')
                    _mtt[t_.group(1)] = f'{d_e}/{f_}'
                    _hm = os.path.join(SITE, d_e, 'index.html')
                    if os.path.exists(_hm) and f'<title>{t_.group(1)}</title>' in open(_hm, encoding='utf-8').read(): errors.append(f'{d_e}/{f_}: same title as the exam home')
        if _nmt < 80: errors.append(f'mock-test pages: only {_nmt} found (expected 84)')
        _pim = [k for k in _pin if '/mains-' in k]   # descriptive Mains year pages (tools/g1mains.py mains_insight(), 14 Dec 2026)
        _pih = [k for k in _pin if k.endswith('/home')]   # exam homes (build.py exam_insight(), 14 Dec 2026)
        if _ins != len(_pin) - len(_pim) - len(_pih): errors.append(f'paper insights: {_ins} pages show them, {len(_pin) - len(_pim) - len(_pih)} paper entries in src/paper-insights.json')
        for k_ in _pih:
            f_ = os.path.join(SITE, k_.split('/')[0], 'index.html')
            h_ = open(f_, encoding='utf-8').read() if os.path.exists(f_) else ''
            if h_.count('id="pyq-insight"') != 1 or 'previous papers tell you</h2>' not in h_ or 'Explanations: <a href="/about.html">' not in h_:
                errors.append(f'{k_}: exam home missing, or no "What the … previous papers tell you" box with the byline')
            elif 'id="pyq-links"' not in h_ or h_.index('id="pyq-insight"') > h_.index('id="pyq-links"'):
                errors.append(f'{k_}: the insight box should sit just above the papers and subject-wise PYQs block')
        _hb = sum(os.path.exists(os.path.join(SITE, d_, 'index.html')) and 'id="pyq-insight"' in open(os.path.join(SITE, d_, 'index.html'), encoding='utf-8').read()
                  for d_ in os.listdir(SITE) if os.path.isdir(os.path.join(SITE, d_)))
        if _hb != len(_pih): errors.append(f'exam-home insights: {_hb} exam homes show them, {len(_pih)} home entries in src/paper-insights.json')
        if 'id="pyq-insight"' in open(os.path.join(SITE, 'index.html'), encoding='utf-8').read():   # APPSC Group 2's box: /appsc-group-2/ only (15 Dec 2026)
            errors.append('index.html: the start page should not carry the APPSC Group 2 exam-home insight box (hidden view)')
        for k_ in _pim:
            ex_, rest_ = k_.split('/', 1)
            f_ = os.path.join(SITE, ex_, 'mains-pyqs', rest_[len('mains-'):] + '.html')
            h_ = open(f_, encoding='utf-8').read() if os.path.exists(f_) else ''
            if 'What this paper tells you' not in h_ or 'Model answers: <a href="/about.html">' not in h_:
                errors.append(f'{k_}: Mains page missing, or no insight box with the byline')
            elif ('were also asked in the' in h_) != ('Topics of this paper asked again' in h_):
                errors.append(f'{k_}: the repeated-topics line and list do not match')
        _mi = sum('What this paper tells you' in open(os.path.join(dp_, f_), encoding='utf-8').read()
                  for dp_, _, fs_ in os.walk(SITE) if dp_.endswith(os.sep + 'mains-pyqs') for f_ in fs_ if f_.endswith('.html'))
        if _mi != len(_pim): errors.append(f'Mains insights: {_mi} pages show them, {len(_pim)} Mains entries in src/paper-insights.json')
        for rel in ('upsc-cse/mains-pyqs/2025-gs1-q1.html', 'appsc-group-1/mains-pyqs/2025-paper-2-q1a.html', 'upsc-cse/anthropology-pyqs/2025-paper-1-q1a.html'):
            if f'/{rel}</loc>' in smx: errors.append(f'{rel} still in sitemap (single answer pages left it on 13 Dec 2026)')
            h_ = open(os.path.join(SITE, rel), encoding='utf-8').read()
            if 'noindex' in h_: errors.append(f'{rel} has noindex')
            if 'class="abox"' not in h_ or '"@type": "Article"' not in h_: errors.append(f'{rel}: no author box / Article data')   # 3 Nov 2026
        # Anil (16 Nov 2026): "pls add photos if any new exams gets added to site" -> every live exam tile needs a photo:
        # an EXAM_PHOTO entry in tools/build.py (with credit) and src/static/ex-<id>-t.webp (480x180) + ex-<id>-h.webp (1000x334).
        # Free licence (Wikimedia Commons), no uniformed people, emblems or logos. See claude/start-page-boards.md in the project.
        hub_ = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
        # Test rows with covers, Attempt / Resume and marks on every exam (Anil, 17 Nov 2026: "this process for all exams, mocks...and also for future exams")
        import glob as _glob
        for _f in _glob.glob(os.path.join(SITE, '*', 'mock-test.html')):
            _t = open(_f, encoding='utf-8').read(); _n = os.path.relpath(_f, SITE)
            if 'class="facts mtab"' in _t: errors.append(f'{_n}: old mock table; use mock_rows / pyq_rows (covers, Attempt, Resume, marks)')
            if 'Real previous papers as mock tests' in _t and 'tcov tc-pyq' not in _t: errors.append(f'{_n}: previous papers without PYQ covers')
            if 'data-tk="' in _t and 'lwa-' not in _t.split('data-tk="', 1)[1]: errors.append(f'{_n}: test rows without the marks/Resume script')
        for _f in _glob.glob(os.path.join(SITE, '*', 'pyqs.html')):   # the PYQs page's paper list too (Anil, 18 Nov 2026)
            _t = open(_f, encoding='utf-8').read()
            if 'papers in this course' in _t and 'tcov tc-pyq' not in _t: errors.append(f'{os.path.relpath(_f, SITE)}: paper list without PYQ covers / Attempt / Resume')
        # start-page exam news box: lines from different boards, not only AP/TG (Anil, 18 Nov 2026: "do it for all exams in webiste")
        _nf = os.path.join(ROOT, 'src', 'exam-news.json')
        if os.path.exists(_nf):
            import json as _json, datetime as _dt, html as _h
            _cut = (_dt.date.today() - _dt.timedelta(days=21)).isoformat()
            _its = [x for x in _json.load(open(_nf, encoding='utf-8')).get('items', []) if x.get('date', '') >= _cut]
            _host = lambda u: re.sub(r'^https?://(www\.)?', '', u).split('/')[0].lower()
            _want = min(4, len({_host(x['url']) for x in _its}))
            _box = re.search(r'<div class="hero-news-box".*?</ul></div>', open(os.path.join(SITE, 'index.html'), encoding='utf-8').read(), re.S)
            if _its and not _box: errors.append('start page: exam news box missing')
            elif _box:
                _by = {_h.unescape(x['short']): _host(x['url']) for x in _its}
                _got = {_by.get(_h.unescape(e)) for e in re.findall(r'<em>([^<]*)</em>', _box.group(0))}
                if len(_got - {None}) < _want: errors.append(f'start page: exam news box shows {len(_got)} boards, want {_want} different boards')
        _g2 = open(os.path.join(SITE, 'appsc-group-2', 'mock-test.html'), encoding='utf-8').read()
        if _g2.count('tcov tc-mock') != 10 or 'data-tk="mock:bk-g2mk-1"' not in _g2 or '&amp;resume=1' not in _g2:
            errors.append('appsc-group-2/mock-test.html: expected 10 mock covers (live and coming soon) with Attempt/Resume rows')
        _app = open(os.path.join(SITE, 'appsc-group-2', 'index.html'), encoding='utf-8').read()
        if 'function decorateTests' not in _app or 'function runRestore' not in _app: errors.append('app: marks/Resume code (decorateTests, runRestore) missing')
        _bb = os.path.join(SITE, 'appsc-group-2', 'bahubali-test-series', 'index.html')
        if os.path.exists(_bb) and 'tcov tc-mock' not in open(_bb, encoding='utf-8').read(): errors.append('bahubali-test-series: test cards without covers')
        nophoto = sorted({i for i in re.findall(r'<a class="card exam [^"]*\blive\b[^"]*"[^>]*data-id="([^"]+)"', hub_) if f'/ex-{i}-t.webp' not in hub_})
        if nophoto: print('REMINDER - live exams without a tile photo (Anil wants one for every new exam):', ', '.join(nophoto))
        print('ERRORS:', errors if errors else 'none')
asyncio.run(main())
