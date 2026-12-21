import json,re,subprocess
def sh(*a): return subprocess.run(a,capture_output=True,text=True).stdout
for f in ('rrb-ntpc/hi','ugc-net/hi','kpsc-kas/kn'):
    p=f'src/{f}/explanations.json'; old=sh('git','show','HEAD:'+p); X=json.load(open(p,encoding='utf-8'))
    sep=': ' if re.match(r'\{\n"[^"]+": "',old) else ':'
    end='\n}\n' if old.endswith('\n}\n') else '\n}' if old.endswith('\n}') else '}'
    open(p,'w',encoding='utf-8').write('{\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+sep+json.dumps(v,ensure_ascii=False) for k,v in X.items())+end)
B=open('tools/build.py',encoding='utf-8').read()
def rep(a,b,n=1):
    global B
    assert B.count(a)==n,(B.count(a),a[:90]); B=B.replace(a,b)
# --- RRB NTPC
rep("def _ntpc(pid, level, cbt, year, day, shift, time_, file_, cen):\n","def _ntpc(pid, level, cbt, year, day, shift, time_, file_, cen, **kw):\n")
rep("                mins=90, cen=cen)\nNTPC_PAPERS = [","""                mins=90, cen=cen, **kw)
def _ntpc19(pid, year, day, shift, time_, file_):   # CEN 01/2019 (held 28 December 2020 to 31 July 2021): one CBT-1 for graduate and undergraduate posts together
    return dict(id=pid, file=file_, year=year, stage='CBT-1 (CEN 01/2019)', short=f'CBT-1 · {day} {year} S{shift}',
                title=f'RRB NTPC CBT-1, {day} {year}, Shift {shift}', notif=f'CEN 01/2019 (graduate and undergraduate posts) · Shift {shift} ({time_}) · RRB key', held=f'{day} {year}',
                key=NTPC_KEY, fmt='mcq', slug=f'rrb-ntpc-cbt-1-{year}-{day.lower().replace(" ", "-")}-shift-{shift}-question-paper-with-answers',
                alt='CBT 1', kwname=f'RRB NTPC CBT 1 {year} ({day} Shift {shift})', hi_paper=f'CBT-1 ({day}, पाली {shift})', blurb=NTPC_CBT1_BLURB, mins=90, cen='CEN 01/2019', hi_own=True)
NTPC_PAPERS = [""")
rep("""  _ntpc('uc2617', 'u', 2, 2026, '17 September', 1, '', 'rrb-ntpc-undergraduate-2026-cbt2-17sep-shift1.txt', 'CEN 07/2025'),
]""","""  _ntpc('uc2617', 'u', 2, 2026, '17 September', 1, '', 'rrb-ntpc-undergraduate-2026-cbt2-17sep-shift1.txt', 'CEN 07/2025'),
  # 21 Dec 2026 (ChatGPT traffic, five exams at a time): RRB's own response sheets found on Google Drive (claude/official-paper-sources.md). The sheets are
  # in English, so the Hindi of these four papers is Learn with Anil's translation (hi_own).
  _ntpc('g2618', 'g', 1, 2026, '18 March', 1, '9:00 AM', 'rrb-ntpc-graduate-2026-cbt1-18mar-shift1.txt', 'CEN 06/2025', hi_own=True),
  _ntpc('g2624', 'g', 1, 2026, '24 March', 1, '9:00 AM', 'rrb-ntpc-graduate-2026-cbt1-24mar-shift1.txt', 'CEN 06/2025', hi_own=True),
  _ntpc19('a2101', 2021, '8 January', 1, '10:30 AM', 'rrb-ntpc-2021-cbt1-08jan-shift1.txt'),
  _ntpc19('a2012', 2020, '28 December', 1, '10:30 AM', 'rrb-ntpc-2020-cbt1-28dec-shift1.txt'),
]""")
rep("    years = sorted({p['year'] for p in have}) or [2026]\n    yr = f'{years[0]}–{years[-1]}' if len(years) > 1 else str(years[0])\n    parts = [x for x in (f'{len(g1)} Graduate CBT-1","    c19 = [p for p in have if p['stage'] == 'CBT-1 (CEN 01/2019)']\n    years = sorted({p['year'] for p in have}) or [2026]\n    yr = f'{years[0]}–{years[-1]}' if len(years) > 1 else str(years[0])\n    parts = [x for x in (f'{len(g1)} Graduate CBT-1")
rep("""                         f'{len(u2)} Undergraduate CBT-2 paper{"s" if len(u2) != 1 else ""}' if u2 else '') if x]
    what = (', '.join(parts[:-1]) + ' and ' + parts[-1]) if len(parts) > 1 else (parts[0] if parts else '')
    return dict(n=len(have), years=yr, what=what, g2=bool(g2), u1=bool(u1))""","""                         f'{len(u2)} Undergraduate CBT-2 paper{"s" if len(u2) != 1 else ""}' if u2 else '',
                         f'{len(c19)} CBT-1 paper{"s" if len(c19) != 1 else ""} of CEN 01/2019' if c19 else '') if x]
    what = (', '.join(parts[:-1]) + ' and ' + parts[-1]) if len(parts) > 1 else (parts[0] if parts else '')
    return dict(n=len(have), years=yr, what=what, g2=bool(g2), u1=bool(u1))""")
rep("""                        "Each shift had a different paper. Every question is in English and Hindi, from RRB's English and Hindi papers of the same shift.")),""","""                        "Each shift had a different paper. Every question is in English and Hindi, from RRB's English and Hindi papers of the same shift; for the shifts of "
                        "18 and 24 March 2026, 8 January 2021 and 28 December 2020 only the English paper was found, so their Hindi is Learn with Anil's translation.")),""")
rep("""       'Yes. Tap हिंदी at the top of the page to see every question and option in Hindi, as printed in RRB\\'s Hindi paper of the same shift, with the explanation in Hindi. Tap EN to switch back.'),
      ('Is there an RRB NTPC mock test?',""","""       'Yes. Tap हिंदी at the top of the page to see every question and option in Hindi, as printed in RRB\\'s Hindi paper of the same shift, with the explanation in Hindi. Tap EN to switch back. '
       'For four shifts (18 and 24 March 2026, 8 January 2021 and 28 December 2020) only RRB\\'s English paper was found, so their Hindi is Learn with Anil\\'s translation.'),
      ('Is there an RRB NTPC mock test?',""")
# --- UGC NET (CBSE papers of 2017 and 2018)
rep("UGN_PAPERS = [\n","""def _ugo(pid, held, cycle, keydate, nq, time_):   # the paper-and-pen papers of 2017 and 2018, conducted by CBSE: one Paper I for the whole country (21 Dec 2026)
    d, mon, y = held.split(); slugd = f'{d}-{mon.lower()}-{y}'
    return dict(id=pid, file=f'ugc-net-paper-1-{slugd}.txt', year=int(y), stage='Paper I', short=f'Paper I · {d} {mon[:3]} {y}',
                title=f'UGC NET Paper 1 Question Paper {held} with Answers – {cycle}', notif=f'UGC NET {cycle} · conducted by CBSE · held {held}',
                held=held, key=f"CBSE's final answer key ({keydate})", fmt='mcq', slug=f'ugc-net-paper-1-question-paper-{slugd}-with-answers',
                kwname=f'UGC NET Paper 1 {held}', hi_paper=f'पेपर-1 ({d} {dict(January="जनवरी", July="जुलाई", November="नवंबर")[mon]} {y})',
                blurb=f'Paper I (General Paper on Teaching & Research Aptitude), conducted by CBSE on paper: {nq}, 100 marks, two marks each, no negative marking, {time_}.', mins=60)
UGN_PAPERS = [
""")
rep("_ugn('s22a', 2, '11 October 2022', 1), _ugn('s22b', 2, '11 October 2022', 2),\n]","""_ugn('s22a', 2, '11 October 2022', 1), _ugn('s22b', 2, '11 October 2022', 2),
  _ugo('n18a', '8 July 2018', 'July 2018', '31 July 2018', '50 questions', '1 hour'),
  _ugo('n17b', '5 November 2017', 'November 2017', '29 December 2017', '50 questions', '1 hour 15 minutes'),
  _ugo('n17a', '22 January 2017', 'January 2017', '25 May 2017', '60 questions, of which candidates answered any 50', '1 hour 15 minutes'),
]""")
rep("""       f'This page has {total} questions from {npapers} UGC NET shift papers of the last five years (October 2022 to January 2026): Paper I '
       '(Teaching & Research Aptitude) from 12 shifts and Paper II Political Science from 11 shifts, each in English and Hindi with the answer and '
       'an explanation.'),""","""       f'This page has {total} questions from {npapers} UGC NET papers: Paper I (Teaching & Research Aptitude) from 12 shifts of October 2022 to January 2026 '
       'and from CBSE\\'s three papers of January 2017, November 2017 and July 2018, and Paper II Political Science from 11 shifts, each in English and Hindi '
       'with the answer and an explanation.'),""")
rep("""       'by their Question ID. The rest were checked question by question. Questions NTA dropped are left out; where NTA accepted two options, '
       'both are marked correct.'),""","""       'by their Question ID. The rest were checked question by question. Questions NTA dropped are left out; where NTA accepted two options, '
       'both are marked correct. The 2017 and 2018 papers are CBSE\\'s own booklets with the answers of CBSE\\'s final keys.'),""")
rep("Paper 1 & Political Science (2022–2026), Hindi & English | Learn with Anil","Paper 1 & Political Science (2017–2026), Hindi & English | Learn with Anil")
rep("                'shift papers from October 2022 to January 2026.'),","                'shift papers from October 2022 to January 2026, and CBSE\\'s Paper I of 2017 and 2018.'),")
rep("""                           f"from 2022–2026 shifts in Hindi and English, matched to NTA's final answer key, with explanations, unit-wise practice and mock tests \"""","""                           f"from papers of 2017–2026 in Hindi and English, with the final answer key of NTA or CBSE, explanations, unit-wise practice and mock tests \"""")
rep("""                        "left out; where NTA accepted two options, both are marked correct.")),""","""                        "left out; where NTA accepted two options, both are marked correct. The Paper I booklets of January 2017, November 2017 and July 2018 are "
                        "CBSE's own (CBSE conducted UGC NET until July 2018), with CBSE's final keys; one question of November 2017 for which CBSE gave marks to all is left out.")),""")
# --- KPSC KAS
rep("""    pp = 'I' if paper == 1 else 'II'
    sitting = 'Prelims 2026' if year == 2026 else 'Prelims re-exam 2024'
    t = 'General Studies & Humanities' if paper == 1 else 'General Studies, Science & Mental Ability'
    tag = '2026' if year == 2026 else '2024-re-exam'
""","""    pp = 'I' if paper == 1 else 'II'
    if year < 2024: return _kas_old(pid, year, paper, code, series, held, key, recruit)
    sitting = 'Prelims 2026' if year == 2026 else 'Prelims re-exam 2024'
    t = 'General Studies & Humanities' if paper == 1 else 'General Studies, Science & Mental Ability'
    tag = '2026' if year == 2026 else '2024-re-exam'
""")
rep("def _kas(pid, year, paper, code, series, held, key, recruit):\n","""def _kas_old(pid, year, paper, code, series, held, key, recruit):   # the prelims of 2017 and 2015 (21 Dec 2026): booklets from Google Drive (claude/official-paper-sources.md)
    pp = 'I' if paper == 1 else 'II'; t = 'General Studies & Humanities' if paper == 1 else 'General Studies, Science & Mental Ability'
    return dict(id=pid, file=f'kas-prelims-{year}-paper-{paper}.txt', year=year, stage=f'Prelims {year} · Paper-{pp}', short=f'{year} · P-{pp}',
                title=f'KPSC KAS Prelims {year} Paper-{pp}: {t}', notif=f'{recruit} · Paper-{pp}' + (f', subject code {code}' if code else '') + f' · booklet series {series}', held=held, key=key, fmt='mcq',
                slug=f'kpsc-kas-prelims-{year}-paper-{paper}-question-paper-with-answers', kwname=f'KPSC KAS Prelims {year} Paper {paper}', kn_paper=f'ಪತ್ರಿಕೆ-{paper} ({year})',
                blurb=f'Paper-{pp} General Studies: 100 questions, 200 marks (2 each), 2 hours, in Kannada and English. A quarter of the marks is deducted for a wrong answer.', mins=120)
def _kas(pid, year, paper, code, series, held, key, recruit):
""")
rep("""  _kas('kas24p2', 2024, 2, 590, 'P', '29 December 2024', "KPSC's key answers as revised on 30 January 2025", _KAS24),
]""","""  _kas('kas24p2', 2024, 2, 590, 'P', '29 December 2024', "KPSC's key answers as revised on 30 January 2025", _KAS24),
  # 21 Dec 2026 (ChatGPT traffic): 2017 with KPSC's own key chart and its revised key; for 2015 no key could be obtained, so those answers are ours.
  _kas('kas17p1', 2017, 1, 261, 'A', '20 August 2017', "KPSC's key answers with the changes of its revised key", 'KPSC Gazetted Probationers (Group A & B), preliminary examination of 2017'),
  _kas('kas17p2', 2017, 2, 262, 'A', '20 August 2017', "KPSC's key answers with the changes of its revised key", 'KPSC Gazetted Probationers (Group A & B), preliminary examination of 2017'),
  _kas('kas15p1', 2015, 1, 0, 'A', '19 April 2015', "answers worked out and checked by Learn with Anil (KPSC's key of this paper could not be obtained)", 'KPSC Gazetted Probationers (Group A & B) of the 2014 notification, 440 posts, preliminary examination'),
  _kas('kas15p2', 2015, 2, 0, 'A', '19 April 2015', "answers worked out and checked by Learn with Anil (KPSC's key of this paper could not be obtained)", 'KPSC Gazetted Probationers (Group A & B) of the 2014 notification, 440 posts, preliminary examination'),
]""")
rep("""       'KAS Prelims: Paper-I and Paper-II of the 2026-27 prelims held on 15 November 2026 and of the 2023-24 re-examination held on 29 December 2024. Every '
       'question is in Kannada and English, with KPSC\\'s official answer and an explanation in both languages.'),""","""       'KAS Prelims: Paper-I and Paper-II of the 2026-27 prelims held on 15 November 2026, of the 2023-24 re-examination held on 29 December 2024, and of the '
       'prelims of 20 August 2017 and 19 April 2015. Every question is in Kannada and English, with the answer and an explanation in both languages.'),""")
rep("""       'Yes. The 2026 answers are from KPSC\\'s final key answers of 26 November 2026, and the December 2024 answers from KPSC\\'s key answers as revised on '
       '30 January 2025. Questions""","""       'Yes, for three of the four exams. The 2026 answers are from KPSC\\'s final key answers of 26 November 2026, the December 2024 answers from KPSC\\'s key answers as revised on '
       '30 January 2025, and the 2017 answers from KPSC\\'s key chart with the changes of its revised key. KPSC\\'s key for the April 2015 papers could not be obtained, so those answers are worked out '
       'by Learn with Anil and checked a second time, and doubtful ones are marked. Questions""")
rep('Gazetted Probationers Prelims 2026 & 2024 Paper 1, Paper 2, Kannada & English | Learn with Anil"','Gazetted Probationers Prelims 2015–2026 Paper 1, Paper 2, Kannada & English | Learn with Anil"')
rep("""Prelims Paper-I and Paper-II of 15 November 2026 and of the '
                're-examination of 29 December 2024.'),""","""Prelims Paper-I and Paper-II of 15 November 2026, of the '
                're-examination of 29 December 2024, of 20 August 2017 and of 19 April 2015.'),""")
rep("2026 (15 ನವೆಂಬರ್) ಮತ್ತು 2024ರ ಮರು ಪರೀಕ್ಷೆ (29 ಡಿಸೆಂಬರ್) ಪತ್ರಿಕೆ-1, ಪತ್ರಿಕೆ-2, ಕೆಪಿಎಸ್‌ಸಿ ಕೀ ಉತ್ತರಗಳೊಂದಿಗೆ;","2026 (15 ನವೆಂಬರ್), 2024ರ ಮರು ಪರೀಕ್ಷೆ (29 ಡಿಸೆಂಬರ್), 2017 ಮತ್ತು 2015 ಪತ್ರಿಕೆ-1, ಪತ್ರಿಕೆ-2, ಉತ್ತರಗಳೊಂದಿಗೆ;")
rep("""KPSC KAS previous year question papers with answers from KPSC's key answers: Gazetted Probationers Prelims 2026 (15 November) and the "
                           f"2024 re-exam (29 December), Paper-I and Paper-II.""","""KPSC KAS previous year question papers with answers: Gazetted Probationers Prelims 2026, the 2024 re-exam, 2017 (with KPSC's keys) "
                           f"and 2015, Paper-I and Paper-II.""")
rep("Prelims 2024–2026',\n           papers_note=(\"KPSC publishes","Prelims 2015–2026',\n           papers_note=(\"KPSC publishes")
rep("""                        "accepted more than one option, all of them are marked correct.")),
      dict(id='mpsc-group-c',""","""                        "accepted more than one option, all of them are marked correct. The 2017 papers (20 August 2017, series A) follow KPSC's key chart with the eight changes "
                        "of its revised key. KPSC's key for the papers of 19 April 2015 could not be obtained: those answers are worked out by Learn with Anil and checked a second "
                        "time, doubtful ones are marked, and Q89 of Paper-II is left out because no source settles it. Reading passages of 2017 and 2015 are not reproduced.")),
      dict(id='mpsc-group-c',""")
open('tools/build.py','w',encoding='utf-8').write(B)
b=open('tools/booklets.py',encoding='utf-8').read(); a="'kas24p1': 'B', 'kas24p2': 'P'}}"; assert b.count(a)==1; open('tools/booklets.py','w',encoding='utf-8').write(b.replace(a,"'kas24p1': 'B', 'kas24p2': 'P', 'kas17p1': 'A', 'kas17p2': 'A', 'kas15p1': 'A', 'kas15p2': 'A'}}"))
g=open('src/exam-guides.json',encoding='utf-8').read()
def gr(a,b):
    global g
    assert g.count(a)==1,(g.count(a),a); g=g.replace(a,b)
gr('"papers": ["g2616", "g2617", "g2619", "g2622", "g2625", "g2627"]','"papers": ["g2616", "g2617", "g2618", "g2619", "g2622", "g2624", "g2625", "g2627"]')
gr('"papers": ["kas26p1", "kas24p1"]','"papers": ["kas26p1", "kas24p1", "kas17p1", "kas15p1"]'); gr('"papers": ["kas26p2", "kas24p2"]','"papers": ["kas26p2", "kas24p2", "kas17p2", "kas15p2"]')
gr('"n23a", "n23b", "n22a", "n22b"]','"n23a", "n23b", "n22a", "n22b", "n18a", "n17b", "n17a"]')
open('src/exam-guides.json','w',encoding='utf-8').write(g)
s=open('src/paper-insights.json',encoding='utf-8').read(); print('insight home groups', s.count('"papers": ["g2627", "g2625", "g2622", "g2619", "g2617", "g2616"]'))
print('site edits done')
