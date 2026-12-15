"""Exam eligibility checker: /tools/exam-eligibility-checker.html (ChatGPT traffic roadmap, workstream W9; 15 Dec 2026).

Students ask ChatGPT "which exams am I eligible for", "age limit for TS Police SI", "which govt exams after 12th". This page answers that
from the rules already on the site's exam guides: one table of every exam's education rule, age limit, the date the age is counted on and
the relaxations (plain text, so ChatGPT can read and quote it), lists by education level, and a small checker that works out a student's
age on each exam's date from the date of birth.

Rules come from src/eligibility.json, copied from the eligibility section of each exam's guide (src/exam-guides.json, the latest official
notification named in `rules`); nothing is added. The checker is careful with the upper limit: when a notification gives the birth-date
window it uses that; when the notification says "below N" it treats N as excluded; otherwise a student whose completed age equals the
upper limit is told to check the exact birth-date window in the notification, as notifications word this differently.
"""
import datetime
import json
import os

REL = 'tools/exam-eligibility-checker.html'
EXAMS = {}   # exam id -> True, filled by load(); read by pyq_page and the guides
LEVELS = [('10', 'Class 10 (SSC / matriculation)'), ('12', 'Class 12 / Intermediate / PUC'), ('dip', 'Diploma (polytechnic)'),
          ('deg', "Bachelor's degree (any)"), ('eng', 'B.E. / B.Tech. (engineering degree)'), ('pg', "Master's degree")]
LNAME = {'10': 'Class 10', '12': 'Class 12', 'dip': 'a diploma', 'deg': 'a degree', 'eng': 'an engineering degree', 'pg': "a Master's degree",
         'ted': 'a teacher-training qualification (D.El.Ed / B.Ed)'}
# what each level of the student also counts as (an engineering degree is a degree; a degree needs Class 12 first)
IMPLIES = {'10': ['10'], '12': ['12', '10'], 'dip': ['dip', '10'], 'deg': ['deg', '12', '10'], 'eng': ['eng', 'deg', '12', '10'], 'pg': ['pg', 'deg', '12', '10']}


def load(src):
    p = os.path.join(src, 'eligibility.json')
    if not os.path.exists(p): return {}
    cfg = json.load(open(p, encoding='utf-8'))
    EXAMS.clear()
    for e in cfg['list']: EXAMS[e['exam']] = True
    return cfg


def _d(s):
    return datetime.datetime.strptime(s, '%Y-%m-%d').date()


def _date_text(s):
    d = _d(s)
    return f'{d.day} {d.strftime("%B %Y")}'


def _limit_text(e):
    if e.get('born'):
        return f'Born {_date_text(e["born"][0])} to {_date_text(e["born"][1])}'
    lo = e.get('min')
    hi = e.get('max')
    if lo is None: return f'Up to {hi}'
    return f'{lo} to below {hi}' if e.get('excl') else f'{lo} to {hi}'


def page(B, cfg, gurl):
    esc, SITE_URL = B.esc, B.SITE_URL
    L = cfg['list']
    n = len(L)
    can = f'{SITE_URL}/{REL}'
    # the rules table (plain HTML: what ChatGPT reads)
    rows = ''
    for e in L:
        g = gurl.get(e['exam'])
        nm = f'<a href="{g}">{esc(e["name"])}</a>' if g else esc(e['name'])
        rows += (f'<tr><th scope="row">{nm}<br><span class="sm">{esc(e["rules"])}</span></th><td>{esc(e["edu_text"])}</td>'
                 f'<td>{esc(e["age_text"])}</td><td>{esc(e["relax_text"])}</td></tr>')
    table = ('<div class="gd-w"><table class="facts" id="rules"><tr><th>Exam (latest notification)</th><th>Education</th><th>Age limit (open category)</th>'
             f'<th>Age relaxation</th></tr>{rows}</table></div>')
    # lists by education level
    def by(level):
        return [e for e in L if level in e['edu']]
    lists = ''
    for lv, label in [('10', 'After Class 10'), ('12', 'After Class 12 (Intermediate / PUC)'), ('deg', 'After a degree (any subject)'),
                      ('eng', 'After an engineering degree'), ('pg', "After a Master's degree"), ('ted', 'With a teacher-training qualification')]:
        xs = by(lv)
        if not xs: continue
        lists += (f'<h3>{esc(label)}: {len(xs)} exam{"s" if len(xs) > 1 else ""}</h3><ul>'
                  + ''.join(f'<li><a href="{gurl.get(e["exam"], "#rules")}">{esc(e["name"])}</a>: {esc(_limit_text(e))}'
                            + (f' on {esc(_date_text(e["on"]))}' if e.get('on') and not e.get('born') else '') + '</li>' for e in xs) + '</ul>')
    lists += ('<p class="note">An exam that asks for a degree also takes candidates with a higher qualification. Exams that need a particular subject, '
              'branch or language say so in the table above.</p>')
    # the checker (works in the browser; nothing is sent anywhere)
    data = [{k: e.get(k) for k in ('name', 'edu', 'min', 'max', 'excl', 'on', 'born', 'relax', 'cat_max', 'women', 'women_cat', 'women_max', 'cap',
                                   'state_only', 'post_note', 'over_note', 'cat_note')} | {'url': gurl.get(e['exam'], '')} for e in L]
    opts = ''.join(f'<option value="{k}">{esc(v)}</option>' for k, v in LEVELS)
    form = (f'<div class="card ec"><form id="ecf" onsubmit="return false">'
            f'<label>Date of birth (as in your Class 10 certificate)<br><input type="date" id="ecdob" required></label>'
            f'<label>Highest education (passed)<br><select id="ecedu">{opts}</select></label>'
            '<label><input type="checkbox" id="ected"> I also have a teacher-training qualification (D.Ed / D.El.Ed / B.Ed)</label>'
            '<label>Category<br><select id="eccat"><option value="gen">General / Open / UR</option><option value="obc">OBC / BC (non-creamy layer)</option>'
            '<option value="sc">SC</option><option value="st">ST</option><option value="ews">EWS</option></select></label>'
            '<label>Gender<br><select id="ecsex"><option value="m">Man</option><option value="f">Woman</option></select></label>'
            '<button type="button" id="ecgo">Check my exams</button></form>'
            '<div id="ecout" aria-live="polite"></div>'
            '<p class="note">The checker only works out your age on each exam\'s date and compares your education level. It does not check marks, subjects, '
            'physical standards, domicile, attempts or disability and ex-servicemen relaxations: read the notification before you apply.</p></div>')
    js = ('<script>(function(){var D=' + json.dumps(data, ensure_ascii=False) + ';'
          "var IM=" + json.dumps(IMPLIES) + ";"
          "function P(s){var a=s.split('-');return new Date(+a[0],+a[1]-1,+a[2]);}"
          "function age(b,d){var y=d.getFullYear()-b.getFullYear();if(d.getMonth()<b.getMonth()||(d.getMonth()==b.getMonth()&&d.getDate()<b.getDate()))y--;return y;}"
          "function fmt(d){return d.getDate()+' '+['January','February','March','April','May','June','July','August','September','October','November','December'][d.getMonth()]+' '+d.getFullYear();}"
          "function esc(s){return String(s).replace(/[&<>\"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}[c];});}"
          "function run(){var v=document.getElementById('ecdob').value;var o=document.getElementById('ecout');if(!v){o.innerHTML='<p><b>Enter your date of birth first.</b></p>';return;}"
          "var b=P(v),lv=document.getElementById('ecedu').value,ted=document.getElementById('ected').checked,cat=document.getElementById('eccat').value,f=document.getElementById('ecsex').value=='f';"
          "var have=IM[lv].slice();if(ted)have.push('ted');var R=[];"
          "D.forEach(function(e){var eok=e.edu.some(function(x){return have.indexOf(x)>=0;});var extra=0,st='',lim='',ag='',note='';"
          "var rel=(cat!='gen'&&e.relax&&e.relax[cat])||0;var cm=(cat!='gen'&&e.cat_max&&e.cat_max[cat])||0;"
          "if(f){if(cat=='gen'&&e.women)rel=e.women;if(cat!='gen'&&e.women_cat&&(e.relax&&e.relax[cat]))rel=e.women_cat;}"
          "if(e.born){var lo=P(e.born[0]),hi=P(e.born[1]);lo=new Date(lo.getFullYear()-rel,lo.getMonth(),lo.getDate());"
          "lim='born '+fmt(lo)+' to '+fmt(hi);st=b<lo?'over':(b>hi?'under':'ok');ag='';}"
          "else{var d=P(e.on),a=age(b,d),mx=e.max+rel;if(cm)mx=cm;if(cat=='gen'&&f&&e.women_max)mx=e.women_max;if(e.cap&&mx>e.cap)mx=e.cap;var mn=e.min||0;"
          "ag=a+' on '+fmt(d);lim=(mn?mn+' to ':'up to ')+(e.excl?'below '+mx:mx);"
          "st=a<mn?'under':(e.excl?(a<mx?'ok':'over'):(a<mx?'ok':(a==mx?'edge':'over')));}"
          "if((rel||cm)&&e.state_only)note+='Relaxed limit only if you belong to '+e.state_only+'\\'s own '+cat.toUpperCase()+' list. ';"
          "if(e.cat_note&&cat=='obc')note+=e.cat_note+' ';if(e.post_note)note+=e.post_note;if(e.over_note&&st=='over')note+=e.over_note;"
          "R.push({e:e,eok:eok,st:st,lim:lim,ag:ag,note:note});});"
          "var W={ok:0,edge:1,under:2,over:3};R.sort(function(x,y){return (x.eok?0:4)+W[x.st]-((y.eok?0:4)+W[y.st]);});"
          "var T={ok:'&#10003; Within the age limit',edge:'Just at the upper limit: check the exact birth-date window in the notification',under:'Too young for this notification',over:'Over the age limit'};"
          "var n=R.filter(function(r){return r.eok&&r.st=='ok';}).length;"
          "var h='<p><b>'+n+' of '+R.length+' exams</b> fit your age and education level (latest notifications on this site).</p><div class=\"gd-w\"><table class=\"facts\"><tr><th>Exam</th><th>Your age</th><th>Limit for you</th><th>Result</th></tr>';"
          "R.forEach(function(r){h+='<tr><th scope=\"row\">'+(r.e.url?'<a href=\"'+r.e.url+'\">'+esc(r.e.name)+'</a>':esc(r.e.name))+'</th><td>'+esc(r.ag||'–')+'</td><td>'+esc(r.lim)+'</td><td>'"
          "+(r.eok?T[r.st]:'Needs '+esc(r.e.edu.map(function(x){return ({'10':'Class 10','12':'Class 12','dip':'a diploma','deg':'a degree','eng':'an engineering degree','pg':'a Master\\'s degree','ted':'teacher training'})[x];}).join(' or ')))"
          "+(r.note?'<br><span class=\"sm\">'+esc(r.note)+'</span>':'')+'</td></tr>';});"
          "o.innerHTML=h+'</table></div>';}"
          "document.getElementById('ecgo').addEventListener('click',run);})();</script>")
    css = ('<style>.ec form{display:grid;gap:10px;margin:0 0 12px}.ec label{display:block}.ec input[type=date],.ec select{width:100%;max-width:340px;padding:8px;font:inherit}'
           '.ec button{padding:10px 16px;font:inherit;font-weight:600;cursor:pointer;max-width:340px}.sm{font-size:14px;color:var(--muted,#55627C)}</style>')
    # FAQ from the data
    a12 = [e['name'] for e in L if '12' in e['edu']]
    a10 = [e['name'] for e in L if '10' in e['edu']]
    ad = [e['name'] for e in L if 'deg' in e['edu']]
    faqs = [
        ('Which government exams can I write after 12th?', f'On this site, {len(a12)} exams need Class 12 (Intermediate / PUC): {", ".join(a12)}. Their age limits are in the table above; '
         f'with a degree you can also write the {len(ad)} graduate-level exams.'),
        ('Which government exams can I write after 10th?', f'{", ".join(a10)}: {len(a10)} exams on this site need only Class 10 (RRB Group D also takes ITI or NAC holders).'),
        ('Which exams can I write after graduation?', f'{len(ad)} of the {n} exams here take a bachelor\'s degree in any subject, among them ' + ', '.join(ad[:8])
         + '. Some posts need a particular subject (for example the APPSC forest posts) or a language (Odia for OPSC ASO, Marathi for MPSC, Gujarati or Hindi for GSSSB).'),
        ('On which date is my age counted?', 'On the date each notification fixes, not on the exam day: for example 1 July 2026 for the TS and AP police and APPSC notifications, '
         '1 August 2026 for SSC CGL and CHSL, 1 January 2027 for RRB NTPC and 1 August of the exam year for UPSC Civil Services. The table gives each date.'),
        ('Will these age limits change?', 'They are the limits of each exam\'s latest notification on this site. A new notification can change them: Telangana added 5 years for uniformed posts '
         '(G.O.Ms.No.87 of 18 May 2026) and Maharashtra one year for MPSC Group C (5 November 2026). Each exam guide is updated when a new notification comes.'),
    ]
    faq_html = ('<h2 id="faq">Questions students ask</h2>'
                + ''.join(f'<details class="qa"{" open" if i < 2 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(faqs))
                + '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}, ensure_ascii=False) + '</script>')
    body = (B.exam_guides.CSS + css
            + f'<p class="gd-by">By <a href="/about.html">Jupudi Anil Kumar</a>, Learn with Anil · Updated {esc(cfg["updated"])} · '
              f'Rules from the latest official notification of each exam, as given on its exam guide</p>'
            + '<h2 id="check">Check your exams</h2>' + form + js
            + f'<h2 id="age-limits">Age limits and education rules of {n} exams</h2>'
              '<p>Each row is copied from the exam\'s guide on this site, which names the official notification. Ages are completed years on the date shown.</p>' + table
            + '<h2 id="by-education">Exams by education level</h2>' + lists + faq_html
            + '<p class="note">Sources: the official notifications named in the table, as summarised on each exam\'s syllabus and exam pattern guide '
              '(the guides show the notification number, date and link).</p>')
    n12, n10, nd = len(a12), len(a10), len(ad)
    lede = (f'Enter your date of birth and education to see which of {n} government exams you can apply for by age: {nd} need a degree, {n12} Class 12 and {n10} Class 10. '
            'The age limits and dates are from each exam\'s latest official notification (for example TS Police SI: 21 to below 30 on 1 July 2026; '
            'SSC CHSL: 18 to 27 on 1 August 2026), with the relaxations for OBC, SC, ST and EWS.')
    title = 'Which Exams Am I Eligible For? Age Limit & Eligibility Checker'
    desc = (f'Check which of {n} government exams (TGPRB, APPSC, UPSC, SSC, RRB, TNPSC and more) you can apply for by age and education, '
            'with the official age limits, cut-off dates and relaxations.')
    html = B.static_page(0, title, desc, can, 'Which exams am I eligible for? Age limit and education checker', esc(lede), body,
                         [('Home', SITE_URL + '/'), ('Eligibility checker', can)], None, ename='Eligibility checker', at_root=True, head_all=True,
                         foot_text='Rules from the official notifications named on the page; compiled by Jupudi Anil Kumar, Learn with Anil.',
                         eyebrow=f'Updated {esc(cfg["updated"])}')
    return html, title, n


def build(B, loaded, dist, src):
    cfg = load(src)
    if not cfg: return {}
    gurl = {}
    for conf, _, _ in loaded:
        if conf['id'] in EXAMS and conf['id'] in B.GUIDES: gurl[conf['id']] = '/' + B.exam_guides.rel_of(conf)
    html, title, n = page(B, cfg, gurl)
    fp = os.path.join(dist, 'site', REL)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(html)
    build.made = dict(title=title, n=n)
    print(f'  eligibility checker: {n} exams')
    return {REL: None}


def llms_lines(B):
    m = getattr(build, 'made', None)
    if not m: return []
    return [f'- [{m["title"]}]({B.SITE_URL}/{REL}): the education rule, age limit, the date the age is counted on and the age relaxations of {m["n"]} government exams '
            '(TS and AP police, APPSC, TGPSC, UPSC, SSC, RRB, TNPSC, UKPSC, UPPSC, BPSC, Rajasthan CET, GSSSB, OPSC, MPSC), from their latest official notifications, '
            'with a checker that works out your age on each exam\'s date.']


def link_html(B, conf):
    if conf['id'] not in EXAMS: return ''
    return (f'<p class="note"><b>Age limit:</b> <a href="/{REL}">Which exams am I eligible for? Check your age and education against this and other exams</a></p>')
