"""Short, hand-written <title>s for each exam's home page (Anil, 10 Dec 2026).

Bing Webmaster Tools flagged "Title too long" (ChatGPT search leans on Bing). The exam home pages keep their long,
detailed H1 and description; only the <title> tag is replaced here, as the last step of the build.
Keep each title <= 65 characters, exam name first, in the words students type ("previous year question papers").
"""
import os
import re
import html

EXAM_HOME_TITLES = {
    'ap-dsc': 'AP DSC Previous Year Question Papers with Answers',
    'ap-lawcet': 'AP LAWCET Previous Year Question Papers with Answers',
    'ap-eapcet': 'AP EAPCET (EAMCET) Previous Year Question Papers with Answers',
    'ap-police-constable': 'AP Police Constable Previous Year Question Papers with Answers',
    'ap-police-si': 'AP Police SI Previous Year Question Papers with Answers',
    'appsc-amvi': 'APPSC AMVI Previous Year Question Papers with Answers',
    'appsc-analyst-grade-2': 'APPSC Analyst Grade 2 Previous Year Question Papers with Answers',
    'appsc-assistant-environmental-engineer': 'APPSC Assistant Environmental Engineer PYQs with Answers',
    'appsc-assistant-engineer': 'APPSC AE Previous Year Question Papers with Answers',
    'appsc-assistant-executive-engineer': 'APPSC AEE Previous Year Question Papers with Answers',
    'appsc-assistant-statistical-officer': 'APPSC ASO Previous Year Question Papers with Answers',
    'appsc-endowment-officer': 'APPSC Endowment Officer Previous Year Question Papers',
    'appsc-forest-beat-officer': 'APPSC Forest Beat Officer Previous Year Question Papers',
    'appsc-forest-range-officer': 'APPSC FRO Previous Year Question Papers with Answers',
    'appsc-forest-section-officer': 'APPSC Forest Section Officer Previous Year Question Papers',
    'appsc-group-1': 'APPSC Group 1 Previous Year Question Papers with Answers',
    'appsc-group-2': 'APPSC Group 2 Previous Year Question Papers with Answers',
    'appsc-hostel-welfare-officer': 'APPSC Hostel Welfare Officer Previous Year Question Papers',
    'appsc-panchayat-secretary': 'APPSC Panchayat Secretary Previous Year Question Papers',
    'appsc-supervisor': 'APPSC Supervisor Grade 1 Previous Year Question Papers',
    'bpsc-cce': 'BPSC CCE Prelims Previous Year Question Papers with Answers',
    'cg-vyapam-group-2': 'CG Vyapam Group 2 Previous Year Question Papers with Answers',
    'ctet': 'CTET Previous Year Question Papers with Answers',
    'dsssb': 'DSSSB Previous Year Question Papers with Answers',
    'gsssb-cce': 'GSSSB CCE Previous Year Question Papers with Answers',
    'haryana-cet-group-d': 'Haryana CET Group D Mock Test 2026 (HSSC CET Group D)',
    'tgpsc-mpso-aso': 'TGPSC MPSO / ASO Mock Test 2026 (Ganana Test Series)',
    'tgpsc-eo': 'TGPSC Endowment EO Mock Test 2026 (Telugu & English)',
    'nabard-grade-a': 'NABARD Grade A Mock Test 2027 – Phase I Prelims, 200 Q',
    'fmge': 'FMGE Mock Test 2027 – 300 Q in the NBEMS Blueprint',
    'gulf-nursing': 'Prometric Exam for Nurses – DHA, DOH, SNLE, Qatar Mock Test',
    'nclex-rn': 'NCLEX-RN Mock Test 2027 – Free Mock 1, 2026 Test Plan',
    'nmc-cbt': 'NMC CBT Mock Test – Part A & B Practice, Free Mock 1',
    'gulf-pharmacist': 'Prometric Pharmacist Exam – DHA, SPLE, Qatar Mock Test',
    'gulf-doctor': 'Prometric GP Exam – DHA, SMLE, Qatar Doctor Mock Test',
    'life-in-the-uk-test': 'Life in the UK Test 2027 – Free Practice Tests, 24 Q',
    'jamb-utme': 'JAMB 2027 CBT Mock Test – UTME Practice with Answers',
    'prometric-pharmacist-exam': 'Prometric Pharmacist Exam Mock Test – DHA, DOH, SPLE',
    'prometric-gp-exam': 'Prometric GP Exam Mock Test – DHA, DOH, Saudi SMLE',
    'prometric-nursing-exam': 'Prometric Nursing Exam Mock Test – DHA, DOH, SNLE',
    'civil-service-exam-philippines': 'Civil Service Exam Reviewer 2027 – Free CSE Mock Test',
    'philippines-cse': 'Civil Service Exam Reviewer 2027 – CSE Mock Test, Answers',
    'plab-1': 'PLAB 1 Mock Test 2027 – 180 SBA, MLA Content Map',
    'ibps-rrb': 'IBPS RRB Clerk Mock Test 2026 – Prelims & Mains, English & Hindi',
    'ibps-so': 'IBPS SO Mock Test 2026 – Prelims Mocks, English & Hindi',
    'jkssb-je-civil': 'JKSSB JE Civil Previous Year Question Papers with Answers',
    'jkssb-junior-assistant': 'JKSSB Junior Assistant Previous Year Question Paper with Answers',
    'kfd-beat-forester': 'Karnataka Beat Forester Previous Year Question Papers with Answers',
    'kerala-psc': 'Kerala PSC Previous Year Question Papers with Answers',
    'karnataka-cst': 'Karnataka CST Previous Year Questions with Answers',
    'kea-ao-aao': 'KEA AO & AAO Previous Year Questions with Answers',
    'karnataka-fda-sda': 'KEA FDA SDA Previous Year Question Papers with Answers',
    'karnataka-gpstr': 'Karnataka GPSTR Previous Year Question Papers with Answers',
    'karnataka-police-constable': 'Karnataka Police Constable Previous Year Question Papers',
    'karnataka-police-si': 'Karnataka PSI Previous Year Question Papers with Answers',
    'kpsc-kas': 'KPSC KAS Previous Year Question Papers with Answers',
    'meghalaya-psc': 'Meghalaya PSC Previous Year Question Papers with Answers',
    'mpesb-group-4': 'MPESB Group 4 Previous Year Question Papers with Answers',
    'mppsc-state-service': 'MPPSC Previous Year Question Papers with Answers',
    'mpsc-group-c': 'MPSC Group C Previous Year Question Papers with Answers',
    'ncert-class-11': 'NCERT Class 11 MCQs Chapter-wise with Answers',
    'ncert-class-12': 'NCERT Class 12 MCQs Chapter-wise with Answers',
    'olm': 'OLM & Mission Shakti Previous Year Questions with Answers',
    'opsc-aso': 'OPSC ASO Previous Year Question Papers with Answers',
    'osssc-lab-technician': 'OSSSC Lab Technician Previous Year Question Paper with Answers',
    'rajasthan-cet': 'Rajasthan CET Previous Year Question Papers with Answers',
    'rajasthan-rssb': 'Rajasthan Patwari, LDC, VDO & 4th Grade Previous Year Papers with Answers',
    'ap-pgecet': 'AP PGECET Question Papers with Answers & Explanations',
    'ap-edcet': 'AP EdCET Question Papers with Answers & Explanations',
    'ap-ecet': 'AP ECET Question Papers with Answers & Explanations',
    'ap-icet': 'AP ICET Question Paper with Answers & Explanations',
    'upsc-legal-recruitment': 'UPSC Public Prosecutor (CBI & NIA) Question Paper with Answers',
    'upsc-geophysics-recruitment': 'UPSC Assistant Geophysicist (GSI) Question Paper with Answers',
    'upsc-homoeopathy-medical-officer': 'UPSC GDMO (Homoeopathy) & Assistant Professor (Homoeopathy) Question Paper with Answers',
    'upsc-administrative-officer': 'UPSC Administrative Officer (DRDO SAO) Question Paper with Answers',
    'cpwd-architect': 'UPSC CPWD Deputy Architect Question Paper with Answers',
    'upsc-scientist-b-civil': 'UPSC Scientist B (Civil Engineering) Question Paper with Answers',
    'upsc-gdmo-delhi': 'UPSC GDMO Medical Officer (Delhi) Question Paper with Answers',
    'upsc-assistant-director-cost': 'UPSC Assistant Director (Cost) Question Paper with Answers',
    'upsc-msme-assistant-director': 'UPSC MSME Assistant Director Question Paper with Answers',
    'upsc-chemist-recruitment': 'UPSC Assistant Chemist Question Paper with Answers',
    'upsc-geology-recruitment': 'UPSC Assistant Hydrogeologist & Geologist Question Paper with Answers',
    'upsc-adco-investigator': 'UPSC ADCO (Technical) & Investigator Grade-I Question Paper with Answers',
    'dgca-air-safety-officer': 'UPSC DGCA Air Safety Officer Question Paper with Answers',
    'esic-junior-engineer': 'UPSC ESIC Junior Engineer Question Paper with Answers',
    'upsc-ayurveda-medical-officer': 'UPSC Medical Officer (Ayurveda) Question Paper with Answers',
    'upsc-data-processing-assistant': 'UPSC Data Processing Assistant Question Paper with Answers',
    'esic-nursing-officer': 'UPSC ESIC Nursing Officer Question Paper with Answers',
    'dgca-ado': 'UPSC DGCA Assistant Director of Operations Question Paper with Answers',
    'ib-dcio-tech': 'UPSC IB DCIO (Technical) Question Paper with Answers',
    'upsc-drugs-inspector': 'UPSC Drugs Inspector Question Paper with Answers',
    'clat': 'CLAT Question Paper with Answers & Explanations',
    'jee-main': 'JEE Main Question Papers with Answers & Solutions',
    'wbjee': 'WBJEE Previous Year Question Papers with Answers',
    'wbpsc-clerkship': 'WBPSC Clerkship Previous Year Question Papers with Answers',
    'wbcs': 'WBCS Previous Year Question Papers with Answers',
    'jk-police-constable': 'J&K Constable Previous Year Question Papers with Answers',
    'tg-icet': 'TG ICET Previous Year Question Papers with Answers',
    'ailet': 'AILET Previous Year Question Papers with Answers',
    'cbse-board': 'CBSE Board Previous Year Question Papers with Answers',
    'tg-high-court': 'TS High Court Previous Year Question Papers with Answers',
    'kcet': 'KCET Previous Year Question Papers with Answers',
    'gate': 'GATE Previous Year Question Papers with Answers & Solutions',
    'jee-advanced': 'JEE Advanced Question Papers with Answers & Solutions',
    'htet': 'HTET Previous Year Question Papers with Answers',
    'keam': 'KEAM Previous Year Question Papers with Answers',
    'rpsc-ras': 'RPSC RAS Prelims 2026 Question Paper with Answers',
    'rpf-constable': 'RPF Constable Previous Year Question Papers with Answers',
    'rpf-si': 'RPF SI Previous Year Question Papers with Answers',
    'rrb-group-d': 'RRB Group D Previous Year Question Papers with Answers',
    'rrb-ntpc': 'RRB NTPC Previous Year Question Papers with Answers',
    'sbi-po': 'SBI PO Mock Test 2026 – Prelims Mock Tests, English & Hindi',
    'ssc-cgl': 'SSC CGL Previous Year Question Papers with Answers',
    'ssc-chsl': 'SSC CHSL Previous Year Question Papers with Answers',
    'ssc-gd-constable': 'SSC GD Constable Previous Year Question Papers with Answers',
    'ssc-mts': 'SSC MTS Previous Year Question Papers with Answers',
    'tg-lawcet': 'TG LAWCET Previous Year Question Papers with Answers',
    'ap-high-court': 'AP High Court Previous Year Question Papers with Answers',
    'tg-tet': 'TG TET Previous Year Question Papers with Answers',
    'tgpsc-amvi': 'TGPSC AMVI Previous Year Question Papers with Answers',
    'tgpsc-fro': 'TGPSC FRO Previous Year Question Papers with Answers',
    'tgpsc-assistant-executive-engineer': 'TGPSC AEE Civil Previous Year Question Papers with Answers',
    'tgpsc-group-1': 'TGPSC Group 1 Prelims Previous Year Question Papers with Answers',
    'tgpsc-group-2': 'TGPSC Group 2 Previous Year Question Papers with Answers',
    'tgpsc-hmwssb-manager': 'TGPSC HMWSSB Manager Previous Year Question Papers',
    'tnpsc-group-4': 'TNPSC Group 4 Previous Year Question Papers with Answers',
    'ts-police-asi-fpb': 'TS Police ASI FPB Previous Year Question Papers with Answers',
    'ts-police-constable': 'TS Police Constable Previous Year Question Papers with Answers',
    'ts-police-si': 'TS Police SI Previous Year Question Papers with Answers',
    'ugc-net': 'UGC NET Previous Year Question Papers with Answers',
    'ukpsc-lower-pcs': 'UKPSC Lower PCS Previous Year Question Papers with Answers',
    'uppsc-ro-aro': 'UPPSC RO ARO Previous Year Question Papers with Answers',
    'upsc-capf': 'UPSC CAPF AC Previous Year Question Papers with Answers',
    'upsc-cds': 'UPSC CDS Previous Year Question Papers with Answers',
    'upsc-epfo': 'UPSC EPFO Previous Year Question Papers with Answers',
    'upsc-ese': 'UPSC ESE Prelims Previous Year Question Papers with Answers',
    'upsc-nda': 'UPSC NDA Previous Year Question Papers with Answers',
    'upsc-prelims': 'UPSC Prelims Previous Year Question Papers with Answers',
    'upsssc-inter-level': 'UPSSSC Inter Level Mains Previous Year Question Papers',
    'wbpsc-ido': 'WBPSC IDO Previous Year Question Papers with Answers',
}

# Step 1 (10 Dec 2026): only bpsc-cce and karnataka-fda-sda; step 2 (14 Dec 2026, fast-tracked by Anil, claude/seo-roadmap.md open check 2):
# every exam home. To go back to step 1, set STEP1 = ('bpsc-cce', 'karnataka-fda-sda') here and SHORT_TITLE_EXAMS to the same tuple in build.py.
STEP1 = tuple(EXAM_HOME_TITLES)

TITLE_RE = re.compile(r'<title>.*?</title>', re.S)


def apply(site_dir):
    n = 0
    for d, t in EXAM_HOME_TITLES.items():
        if d not in STEP1:
            continue
        fp = os.path.join(site_dir, d, 'index.html')
        if not os.path.exists(fp):
            continue
        s = open(fp, encoding='utf-8').read()
        s2 = TITLE_RE.sub('<title>' + html.escape(t, quote=False) + '</title>', s, count=1)
        if s2 != s:
            open(fp, 'w', encoding='utf-8').write(s2)
            n += 1
    print(f'  short titles: {n} exam home pages')


# Short <title> and meta description for the foreign exam pages and their guides (Anil, 27 Dec 2026: Bing flagged
# "Title too long" / "Meta Description too long or too short"). Titles <= 60 characters, descriptions 110-160.
PAGE_META = {
    'nclex-rn/index.html': (None, 'Free NCLEX-RN Mock 1: 150 questions on the 2026 test plan Client Needs, with an explanation for every answer. Take it in full or by category.'),
    'nmc-cbt/index.html': (None, 'Free NMC CBT Mock 1 in the Test of Competence pattern: Part A numeracy (15) and Part B clinical (100), with an explanation for every answer.'),
    'prometric-pharmacist-exam/index.html': (None, 'Free Gulf pharmacist Mock 1: 150 questions in 3 hours on the SPLE blueprint, for DHA, DOH, MOHAP, Saudi SPLE, Qatar and Oman, with explanations.'),
    'prometric-gp-exam/index.html': (None, 'Free Gulf GP Mock 1: 150 questions in 3 hours on the SMLE blueprint (Medicine, OB/GYN, Paediatrics, Surgery) for DHA, DOH, MOHAP and Qatar.'),
    'life-in-the-uk-test/index.html': (None, 'Free Life in the UK practice test in the real format: 24 questions, 45 minutes, pass mark 18, on the official handbook, with explanations.'),
    'jamb-utme/index.html': (None, 'Free JAMB UTME CBT Mock 1: Use of English (60) and Maths, Physics, Chemistry, Biology (40 each) on the JAMB syllabus, with explanations.'),
    'civil-service-exam-philippines/index.html': (None, 'Free Civil Service Exam (Professional) mock: 150 items in Verbal, Numerical and Analytical Ability and General Information, with explanations.'),
    'plab-1/index.html': (None, 'Free PLAB 1 Mock 1: 180 single best answer questions in 3 hours on the GMC MLA content map, NICE and BNF, with an explanation for every answer.'),
    'fmge/index.html': (None, 'Free FMGE Mock 1: 300 questions in the NBEMS subject blueprint, no negative marking, with an explanation for every answer and sectional tests.'),
    'prometric-nursing-exam/index.html': (None, 'Free Gulf nursing Mock 1: 150 questions in 3 hours for the DHA, DOH, MOHAP, Saudi SNLE, Qatar, Kuwait and Oman RN exams, with explanations.'),
    'nclex-rn-exam-pattern-2026-test-plan-free-questions.html': ('NCLEX-RN 2027: Pattern, Test Plan, Fees & Free Questions',
        'NCLEX-RN explained: 85-150 adaptive items in up to 5 hours, the 2026 test plan percentages, fees, testing in India and free practice questions.'),
    'nmc-cbt-exam-pattern-part-a-part-b-free-questions.html': ('NMC CBT 2027: Part A & B Pattern, Pass Mark & Free Questions',
        'UK NMC CBT for overseas nurses: Part A numeracy (15 Q, pass 13), Part B (100 Q in 2.5 hours), fee, 3 attempts and free practice questions.'),
    'prometric-exam-for-pharmacists-dha-doh-sple-qatar.html': ('Prometric Pharmacist Exam 2027: DHA, DOH, SPLE, Qatar',
        'Gulf pharmacist exams compared: DHA and Qatar (150 Q, 60% pass), Saudi SPLE (200 Q), DOH, the SPLE blueprint and free practice questions.'),
    'prometric-exam-for-doctors-dha-doh-smle-qatar-gp.html': ('Prometric Exam for Doctors 2027: DHA, DOH, SMLE, Qatar GP',
        'Gulf GP exams compared: DHA and Qatar (150 Q, 60% pass), DOH (120 Q), Saudi SMLE (200 Q) and its blueprint, with free GP practice questions.'),
    'life-in-the-uk-test-2027-questions-pass-mark.html': ('Life in the UK Test 2027: Pass Mark, Fee & Free Questions',
        'Life in the UK Test: 24 questions in 45 minutes, pass mark 18, £50 fee, the official handbook, who needs it, and free practice questions.'),
    'jamb-2027-utme-date-registration-cbt-questions.html': ('JAMB 2027: UTME Date, Registration & Free CBT Questions',
        'JAMB UTME 2027: registration to 17 Jan 2027, exam 15-25 March; 180 questions in 2 hours, the Use of English novel and free CBT practice questions.'),
    'civil-service-exam-2027-philippines-date-coverage-reviewer.html': ('Civil Service Exam 2027 Philippines: Date & Coverage',
        'CSE-PPT 2027 on 14 March and 8 August: Professional 170 items, Subprofessional 165, coverage, passing rate 80 and free reviewer questions.'),
    'plab-1-2027-dates-pattern-mla-free-questions.html': ('PLAB 1 2027: Pattern, Fee, Dates & Free Practice Questions',
        'PLAB 1: 180 single best answer questions in 3 hours on the MLA content map, fee £283, 2027 dates, India centre changes and free practice questions.'),
    'fmge-2027-exam-date-pattern-syllabus.html': ('FMGE 2027: Exam Date, Pattern, Syllabus & Free Questions',
        'FMGE 2027: date to be notified by NBEMS, 300 MCQs in two parts, pass 150/300, no negative marking, the subject blueprint and free questions.'),
    'prometric-exam-for-nurses-dha-doh-snle-qatar.html': ('Prometric Exam for Nurses 2027: DHA, DOH, SNLE, Qatar',
        'Gulf nursing exams compared: DHA (150 Q, 3 hours), Saudi SNLE (200 Q), DOH, MOHAP, Qatar and Kuwait, eligibility and free practice questions.'),
}
DESC_RE = re.compile(r'(<meta name="description" content=")[^"]*(")')
OGD_RE = re.compile(r'(<meta property="og:description" content=")[^"]*(")')
OGT_RE = re.compile(r'(<meta property="og:title" content=")[^"]*(")')


def apply_meta(site_dir):
    n = 0
    for rel, (t, d) in PAGE_META.items():
        fp = os.path.join(site_dir, rel)
        if not os.path.exists(fp):
            continue
        s = open(fp, encoding='utf-8').read(); s2 = s
        if t:
            s2 = TITLE_RE.sub('<title>' + html.escape(t, quote=False) + '</title>', s2, count=1)
            s2 = OGT_RE.sub(lambda m: m.group(1) + html.escape(t) + m.group(2), s2, count=1)
        if d:
            s2 = DESC_RE.sub(lambda m: m.group(1) + html.escape(d) + m.group(2), s2, count=1)
            s2 = OGD_RE.sub(lambda m: m.group(1) + html.escape(d) + m.group(2), s2, count=1)
        if s2 != s:
            open(fp, 'w', encoding='utf-8').write(s2); n += 1
    print(f'  short titles and descriptions: {n} foreign exam and guide pages')
