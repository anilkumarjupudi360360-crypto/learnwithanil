import json,re
B=open('tools/build.py',encoding='utf-8').read()
def rep(a,b,n=1):
    global B
    assert B.count(a)==n,(B.count(a),a[:110]); B=B.replace(a,b)
rep("DSB_PAPERS = [\n","""DSB_BLURB_A = ('DSSSB online test of 200 questions for 200 marks in 2 hours: Reasoning, General Awareness, Arithmetic, English and Hindi, 40 questions each, '
               'the same five parts of 40 as the DSSSB MTS 2026 exam.')
DSB_BLURB_L = ('DSSSB one-tier objective test: 200 questions, 200 marks, 2 hours, ¼ mark cut for each wrong answer — Mental Ability, General Awareness, '
               'Arithmetic, English and Hindi (20 each), Physics and Chemistry (40 each), and 20 questions of an optional subject (Mathematics or Biology), which is not on this page.')
DSB_PAPERS = [
""")
rep("""       kwname='DSSSB Patwari 2022', hi_paper='पटवारी', blurb=DSB_BLURB_P, mins=120),
]""","""       kwname='DSSSB Patwari 2022', hi_paper='पटवारी', blurb=DSB_BLURB_P, mins=120),
  # 21 Dec 2026 (ChatGPT traffic, five exams at a time): two more of DSSSB's own papers with answers, copies found on Google Drive (claude/official-paper-sources.md)
  dict(id='jsa22', file='dsssb-junior-secretariat-assistant-2022-paper.txt', year=2022, stage='Written', short='Junior Secretariat Assistant 2022 · 1 April',
       title='DSSSB Junior Secretariat Assistant Exam 2022 (1 April, Shift 2) Question Paper', notif='DSSSB Post Code 44/21 · Shift 2',
       held='1 April 2022', key="DSSSB's answer key (question paper with answers)", fmt='mcq', slug='dsssb-junior-secretariat-assistant-2022-question-paper-with-answers',
       kwname='DSSSB Junior Secretariat Assistant 2022', hi_paper='जूनियर सचिवालय सहायक', blurb=DSB_BLURB_A, mins=120),
  dict(id='lab22', file='dsssb-laboratory-attendant-2022-paper.txt', year=2022, stage='Written', short='Laboratory Attendant 2022 · 22 March',
       title='DSSSB Laboratory Attendant Exam 2022 (22 March, Shift 2) Question Paper', notif='DSSSB Post Code 12/21 · Shift 2',
       held='22 March 2022', key="DSSSB's answer key (question paper with answers)", fmt='mcq', slug='dsssb-laboratory-attendant-2022-question-paper-with-answers',
       kwname='DSSSB Laboratory Attendant 2022', hi_paper='प्रयोगशाला परिचर', blurb=DSB_BLURB_L, mins=120),
]""")
rep("""                                                              'Power Systems & Utilisation', 'Measurements & Instruments', 'Electronics & Power Electronics']),
]
DSB_SUBJ_HI""","""                                                              'Power Systems & Utilisation', 'Measurements & Instruments', 'Electronics & Power Electronics']),
  ('sci', 'Physics & Chemistry', 'physics-chemistry', ['Physics', 'Chemistry']),
]
DSB_SUBJ_HI""")
rep("'dl': 'दिल्ली सामान्य ज्ञान', 'comp': 'कंप्यूटर ज्ञान', 'ee': 'इलेक्ट्रिकल इंजीनियरिंग'}","'dl': 'दिल्ली सामान्य ज्ञान', 'comp': 'कंप्यूटर ज्ञान', 'ee': 'इलेक्ट्रिकल इंजीनियरिंग', 'sci': 'भौतिकी और रसायन विज्ञान'}")
rep("""the Junior Engineer (Electrical) / Section Officer exam of 22 June 2022 and the Patwari '
       'exam of 20 August 2022 — DSSSB\\'s own question papers with answers from its Question Bank, in Hindi and English, each with an explanation. Both '
       'papers have the same five general parts as the 2026 MTS exam and JE Tier-I Section A.'),""","""the Junior Secretariat Assistant exam of 1 April 2022 (the same five parts of 40 questions as the 2026 MTS '
       'exam), the Junior Engineer (Electrical) / Section Officer exam of 22 June 2022, the Patwari exam of 20 August 2022 and the Laboratory Attendant exam of 22 March 2022: '
       'DSSSB\\'s own question papers with answers, in Hindi and English, each question with an explanation. All four have the same five general parts as the 2026 MTS exam and JE Tier-I Section A.'),
      ('Is there a DSSSB MTS previous year question paper?',
       'DSSSB\\'s own MTS paper is not on this page. The nearest one is the Junior Secretariat Assistant paper of 1 April 2022: it has exactly the parts of the MTS 2026 exam '
       '(General Awareness, Reasoning, Arithmetic, Hindi and English, 40 questions each). The other three papers have the same five parts with 20 questions each.'),""")
rep("""online exams: Junior Engineer (Electrical) and Patwari papers of 2022 with DSSSB\\'s own answers, '""","""online exams: Junior Secretariat Assistant, Junior Engineer (Electrical), Patwari and Laboratory Attendant papers of 2022 with DSSSB\\'s own answers, '""")
rep("""desc=lambda t: (f"DSSSB previous year question papers with answers: JE (Electrical) 2022 and Patwari 2022 (DSSSB's own papers with answers), {t:,} \"""","""desc=lambda t: (f"DSSSB previous year question papers with answers: Junior Secretariat Assistant, JE (Electrical), Patwari and Laboratory Attendant 2022 (DSSSB's own papers with answers), {t:,} \"""")
rep("""(published in DSSSB's Question Bank), with every answer \"""","""(from DSSSB's Question Bank, or copies of the same sheet), with every answer \"""")
rep("""                        "only). Both 2022 papers start with the same five general parts that make up the 2026 MTS exam and JE Tier-I Section A; the JE "
                        "paper then has 100 Electrical Engineering questions and the Patwari paper Computer and Delhi questions.")),""","""                        "only). All four papers of 2022 have the same five general parts that make up the 2026 MTS exam and JE Tier-I Section A: the Junior Secretariat "
                        "Assistant paper has only these, 40 questions each, as in MTS; the JE paper then has 100 Electrical Engineering questions, the Patwari paper Computer "
                        "and Delhi questions, and the Laboratory Attendant paper Physics and Chemistry (its optional subject, Mathematics or Biology, is not on the site). "
                        "Reading passages of the Junior Secretariat Assistant and Laboratory Attendant papers are not reproduced.")),""")
rep("previous year question papers in one place: JE (Electrical) 2022 and Patwari 2022, {n} questions '","previous year question papers in one place: Junior Secretariat Assistant, JE (Electrical), Patwari and Laboratory Attendant 2022, {n} questions '")
rep("(DSSSB) के जेई (इलेक्ट्रिकल) 2022 व पटवारी 2022 प्रश्न पत्र","(DSSSB) के जूनियर सचिवालय सहायक, जेई (इलेक्ट्रिकल), पटवारी व प्रयोगशाला परिचर 2022 प्रश्न पत्र")
open('tools/build.py','w',encoding='utf-8').write(B)
b=open('tools/booklets.py',encoding='utf-8').read(); a="'dsssb': {pid: (f'{pid}-qp.pdf',) for pid in ('j22', 'p22')},"; assert b.count(a)==1
g=open('src/exam-guides.json',encoding='utf-8').read()
def gr(a,b_):
    global g
    assert g.count(a)==1,(g.count(a),a[:90]); g=g.replace(a,b_)
gr('{"label": "Junior Engineer (Electrical)", "papers": ["j22"]},','{"label": "Junior Secretariat Assistant", "papers": ["jsa22"]},\n        {"label": "Junior Engineer (Electrical)", "papers": ["j22"]},')
gr('{"label": "Patwari", "papers": ["p22"]}','{"label": "Patwari", "papers": ["p22"]},\n        {"label": "Laboratory Attendant", "papers": ["lab22"]}')
i=g.index('"No DSSSB MTS paper is on the site yet. The counts below'); j=g.index('",',i); print(g[i:j+2])
g=g[:i]+'"No DSSSB MTS paper is on the site yet. The counts below are from four DSSSB papers of 2022 with the same five general parts: Junior Secretariat Assistant of 1 April (40 questions in each part, exactly as in the MTS exam), Junior Engineer (Electrical) of 22 June (20 each, and 100 Electrical Engineering questions), Patwari of 20 August (20 each, Computer 40 and Delhi 60) and Laboratory Attendant of 22 March (20 each, Physics 40 and Chemistry 40); all are DSSSB\'s own question papers with answers. Questions on reading passages of the Junior Secretariat Assistant and Laboratory Attendant papers are not counted.",'+g[j+2:]
i=g.index('"exam": "dsssb"'); j=g.find('"updated": "',i); k=g.find('"exam": "',i+10); print(g[j:j+32],j<k); g=g[:j]+'"updated": "21 December 2026"'+g[g.index('"',j+12)+1:]
json.loads(g); open('src/exam-guides.json','w',encoding='utf-8').write(g)
t=open('test/smoke.py',encoding='utf-8').read(); a="            if e_ == 'ugc-net' and (n_ != 28"; assert t.count(a)==1
t=t.replace(a,"            if e_ == 'dsssb' and (n_ != 4 or 'Junior Secretariat Assistant' not in top_): errors.append(f'{_pd}/papers/: the 4 DSSSB papers are not all in the table')\n"+a); open('test/smoke.py','w',encoding='utf-8').write(t)
