"""Merge batch files into the site's source files.
Batch format (blocks start with 'Q n | subj | topic'):
  E: English question (continuation lines allowed)   EA: English answer   X: English explanation
  T: Telugu question (continuation lines allowed)    TA: Telugu answer    TX: Telugu explanation
Usage: merge.py  (all papers)"""
import os, re, json, glob
REPO = '/home/claude/learnwithanil'; SRC = f'{REPO}/src/appsc-group-3'
PAPERS = {
 'sc': ('p19s', 'appsc-panchayat-secretary-2019-screening-test.txt',
        "# APPSC Panchayat Secretary (Grade-IV), A.P. Panchayat Raj Subordinate Service, Group-III Services (Notification 13/2018): Screening Test held 21 April 2019 (offline, OMR). Part A General Studies & Mental Ability (Q1-75), Part B Rural Development and Problems in Rural Areas with special reference to A.P. (Q76-150).\n# Answers: APPSC final key of 19/07/2019 (questions with only the correct answer; options not printed). Explanations by Learn with Anil.\n# Left out (deleted by APPSC): {left}.\n"),
 'm1': ('p19a', 'appsc-panchayat-secretary-2019-mains-paper1-gsma.txt',
        "# APPSC Panchayat Secretary (Grade-IV), A.P. Panchayat Raj Subordinate Service, Group-III Services (Notification 13/2018): Main Examination Paper I General Studies & Mental Ability, computer-based test held 26 August 2019 (Shift 1).\n# Answers: APPSC final key of 21/01/2020 with the correction of 27/01/2020 (master question paper showing only the ticked correct option). Explanations by Learn with Anil.\n# Left out (ignored or deleted by APPSC): {left}.\n"),
 'm2': ('p19b', 'appsc-panchayat-secretary-2019-mains-paper2-rural-development.txt',
        "# APPSC Panchayat Secretary (Grade-IV), A.P. Panchayat Raj Subordinate Service, Group-III Services (Notification 13/2018): Main Examination Paper II Rural Development and Problems in Rural Areas with special reference to A.P., computer-based test held 26 August 2019 (Shift 2).\n# Answers: APPSC final key of 21/01/2020 (master question paper showing only the ticked correct option). Explanations by Learn with Anil.\n# Left out (ignored by APPSC): {left}.\n"),
}
LEFT = {'sc': [72, 110, 140], 'm1': [6, 49, 125, 126, 135], 'm2': [95]}
TAGS = ('E', 'EA', 'X', 'T', 'TA', 'TX')
def read_batches(tag):
    recs = {}
    for fn in sorted(glob.glob(f'/home/claude/ps/batches/{tag}/*.txt')):
        for b in re.split(r'\n(?=Q \d+ \|)', '\n' + open(fn, encoding='utf-8').read()):
            b = b.strip()
            if not b.startswith('Q '): continue
            lines = b.split('\n'); m = re.match(r'Q (\d+) \| (\w+) \| (.+)$', lines[0].strip())
            assert m, (fn, lines[0])
            r = dict(n=int(m.group(1)), s=m.group(2), t=m.group(3).strip()); cur = None
            for ln in lines[1:]:
                mm = re.match(r'^(EA|TA|TX|E|X|T): ?(.*)$', ln)
                if mm: cur = mm.group(1); r[cur] = mm.group(2).strip()
                elif cur and ln.strip(): r[cur] += '\n' + ln.strip()
            miss = [t for t in TAGS if not r.get(t)]
            if miss: print(f'  ! {tag} Q{r["n"]}: missing {miss}')
            recs[r['n']] = r
    return recs
def main():
    os.makedirs(f'{SRC}/te', exist_ok=True)
    xp = f'{SRC}/te/explanations.json'
    tex = json.load(open(xp, encoding='utf-8')) if os.path.exists(xp) else {}
    for tag, (pid, fname, head) in PAPERS.items():
        recs = read_batches(tag)
        if not recs: continue
        en = [head.format(left=', '.join(map(str, LEFT[tag])))]
        te = ['# Telugu text of the same paper, as printed in APPSC\'s final key.\n']
        for n in sorted(recs):
            r = recs[n]
            if n in LEFT[tag]: print(f'  ! {tag} Q{n} is in LEFT'); continue
            en.append(f"\nQ {n} | {r['s']} | {r['t']}\n{r.get('E','')}\n= {r.get('EA','')}\n~ {' '.join(r.get('X','').split())}\n")
            if r.get('T'):
                te.append(f"\nQ {n}\n{r['T']}\n= {r.get('TA','')}\n")
            if r.get('TX'): tex[f'{pid}-{n}'] = ' '.join(r['TX'].split())
        open(f'{SRC}/{fname}', 'w', encoding='utf-8').write(''.join(en))
        open(f'{SRC}/te/{fname}', 'w', encoding='utf-8').write(''.join(te))
        exp = [n for n in range(1, 151) if n not in LEFT[tag]]
        have = sorted(recs); gaps = [n for n in exp if n not in recs]
        wc = [len(recs[n].get('X', '').split()) for n in have]
        print(f'{tag}/{pid}: {len(have)} questions, missing {len(gaps)} ({gaps[:12]}{"…" if len(gaps) > 12 else ""}); EN words min {min(wc) if wc else 0} avg {sum(wc)//max(1,len(wc))} max {max(wc) if wc else 0}')
        short = [n for n in have if not 95 <= len(recs[n].get('X', '').split()) <= 215]
        if short: print('   EN length out of 95–215:', short)
    json.dump(dict(sorted(tex.items())), open(xp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
main()
