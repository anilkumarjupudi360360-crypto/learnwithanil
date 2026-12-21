import re,json,shutil,os
S=os.path.dirname(os.path.abspath(__file__))+'/'; W=S+'work/'; R='/home/claude/learnwithanil/src/'; P=json.load(open(S+'parts.json')); K=json.load(open(S+'key.json'))
NT=" Explanations by Learn with Anil."
M=[('n18m','g2618','rrb-ntpc','hi','rrb-ntpc-graduate-2026-cbt1-18mar-shift1.txt','RRB NTPC Graduate Level CBT-1 (CEN 06/2025), held 18 March 2026, Shift 1 (9:00 AM - 10:30 AM). 100 questions, 100 marks, 90 minutes, -1/3 for a wrong answer.',"the question paper as printed from the RRB portal (candidate response sheet, copy via Guidely's Drive); answers are the options RRB marked correct on that sheet (tentative answer key stage)."),
('n24m','g2624','rrb-ntpc','hi','rrb-ntpc-graduate-2026-cbt1-24mar-shift1.txt','RRB NTPC Graduate Level CBT-1 (CEN 06/2025), held 24 March 2026, Shift 1 (9:00 AM - 10:30 AM). 100 questions, 100 marks, 90 minutes, -1/3 for a wrong answer.',"the question paper as printed from the RRB portal (candidate response sheet, copy via Guidely's Drive); answers are the options RRB marked correct on that sheet (tentative answer key stage)."),
('n28d','a2012','rrb-ntpc','hi','rrb-ntpc-2020-cbt1-28dec-shift1.txt','RRB NTPC CBT-1 (CEN 01/2019, graduate and undergraduate posts), held 28 December 2020, Shift 1 (10:30 AM - 12:00 PM), the first shift of that exam. 100 questions, 100 marks, 90 minutes, -1/3 for a wrong answer.',"the question paper as printed from the RRB portal (candidate response sheet, copy via Schools360's Drive); answers are the options RRB marked correct on that sheet."),
('n08j','a2101','rrb-ntpc','hi','rrb-ntpc-2021-cbt1-08jan-shift1.txt','RRB NTPC CBT-1 (CEN 01/2019, graduate and undergraduate posts), held 8 January 2021, Shift 1 (10:30 AM - 12:00 PM). 100 questions, 100 marks, 90 minutes, -1/3 for a wrong answer.',"the question paper as printed from the RRB portal (candidate response sheet, copy via Schools360's Drive); answers are the options RRB marked correct on that sheet."),
('u18','n18a','ugc-net','hi','ugc-net-paper-1-8-july-2018.txt','UGC NET July 2018, Paper I, held 8 July 2018 (conducted by CBSE for UGC), booklet series P. 50 questions, 100 marks, 1 hour.',"CBSE's own question booklet; answers from CBSE's final key of 31 July 2018. Left out: Q11-15 (reading passage, not reproduced)."),
('u17n','n17b','ugc-net','hi','ugc-net-paper-1-5-november-2017.txt','UGC NET November 2017, Paper I, held 5 November 2017 (conducted by CBSE for UGC), booklet series A. 50 questions, 100 marks, 1 hour 15 minutes.',"CBSE's own question booklet; answers from CBSE's final key of 29 December 2017. Left out: Q11-15 (reading passage, not reproduced) and Q35 (CBSE gave marks to all)."),
('u17j','n17a','ugc-net','hi','ugc-net-paper-1-22-january-2017.txt','UGC NET January 2017, Paper I, held 22 January 2017 (conducted by CBSE for UGC), booklet series W. 60 questions, of which candidates answered any 50; 100 marks, 1 hour 15 minutes.',"CBSE's own question booklet; answers from CBSE's final key of 25 May 2017. Left out: Q7-12 (reading passage, not reproduced)."),
('k17a','kas17p1','kpsc-kas','kn','kas-prelims-2017-paper-1.txt','KPSC Gazetted Probationers (Group A & B) Preliminary Examination, Paper-I (subject code 261), held 20 August 2017, booklet series A.',"KPSC's question booklet; answers: KPSC's key chart with the six changes of its revised key."),
('k17b','kas17p2','kpsc-kas','kn','kas-prelims-2017-paper-2.txt','KPSC Gazetted Probationers (Group A & B) Preliminary Examination, Paper-II (subject code 262), held 20 August 2017, booklet series A.',"KPSC's question booklet; answers: KPSC's key chart with the two changes of its revised key. Left out: Q97-100 (reading passage, not reproduced)."),
('k14a','kas15p1','kpsc-kas','kn','kas-prelims-2015-paper-1.txt','KPSC Gazetted Probationers (Group A & B) Preliminary Examination of the 2014 notification, Paper-I, held 19 April 2015, booklet version A.',"KPSC's question booklet; KPSC's key of this paper could not be obtained, so the answers are worked out by Learn with Anil and checked a second time independently."),
('k14b','kas15p2','kpsc-kas','kn','kas-prelims-2015-paper-2.txt','KPSC Gazetted Probationers (Group A & B) Preliminary Examination of the 2014 notification, Paper-II, held 19 April 2015.',"KPSC's question booklet; KPSC's key of this paper could not be obtained, so the answers are worked out by Learn with Anil and checked a second time independently. Left out: Q95-100 (reading passages, not reproduced) and Q89 (no source found to settle it).")]
LN={'rrb-ntpc':"# Hindi translation of the same paper by Learn with Anil (the sheet was in English).",'ugc-net':"# Hindi text of the same paper, as printed in CBSE's booklet.",'kpsc-kas':"# Kannada text of the same paper, as printed in KPSC's booklet."}
DE=" (KPSC's key for this paper is not available; another option can also be defended.)"; DK=' (ಈ ಪತ್ರಿಕೆಯ KPSC ಕೀ ಉತ್ತರ ಲಭ್ಯವಿಲ್ಲ; ಇನ್ನೊಂದು ಆಯ್ಕೆಯನ್ನೂ ಸಮರ್ಥಿಸಬಹುದು.)'
def blk(f):
    o={}
    for b in re.split(r'\n\s*\n(?=Q \d+)',open(W+f,encoding='utf-8').read().strip()):
        n=int(re.match(r'Q (\d+)',b)[1]); assert n not in o; o[n]=b.strip()
    return o
EX={}; F={'rrb-ntpc':'hi','ugc-net':'hi','kpsc-kas':'kn'}; tot=0
for e,l in F.items(): EX[e]=json.load(open(R+f'{e}/{l}/explanations.json',encoding='utf-8'))
for s,pid,ex,l,fn,head,src in M:
    en={};h={};x={};db={};sk=set()
    for p,(a,b,_,_) in P[s]['parts'].items():
        en.update(blk(s+p+'.en.txt')); h.update(blk(s+p+'.l2.txt')); x.update({int(k):v for k,v in json.load(open(W+s+p+'.l2exp.json')).items()})
        if os.path.exists(W+s+p+'.skip.json'): sk|=set(map(int,json.load(open(W+s+p+'.skip.json'))))
        if s[:3]=='k14': db.update({int(k):v for k,v in json.load(open(W+s+p+'.doubt.json')).items()})
    N=max(b for a,b,_,_ in P[s]['parts'].values()); sk|={int(q) for q,v in K.get(s,{}).items() if v==9}
    want=[n for n in range(1,N+1) if n not in sk]; assert sorted(en)==sorted(h)==want,(s,set(want)^set(en),set(want)^set(h)); x={n:x[n] for n in want}
    for n in db:
        if n in en: en[n]+=DE; x[n]=x[n].rstrip()+DK
    for n in want:
        if s in K and 'k14' not in s: assert int(re.search(r'^= (\d)$',en[n],flags=re.M)[1])==K[s][str(n)],(s,n)
    pics=0; os.makedirs(R+ex+'/img',exist_ok=True)
    for n,b in en.items():
        m=re.search(r'^! img/(\S+)$',b,flags=re.M)
        if m: shutil.copy(W+'img/'+m[1],R+ex+f'/img/{pid}-q{n}.png'); en[n]=b.replace(m[0],f'! img/{pid}-q{n}.png'); pics+=1
    open(R+ex+'/'+fn,'w',encoding='utf-8').write(f'# {head}\n# Source: {src}{NT}\n\n'+'\n\n'.join(en[n] for n in want)+'\n')
    open(R+f'{ex}/{l}/'+fn,'w',encoding='utf-8').write(LN[ex]+'\n\n'+'\n\n'.join(h[n] for n in want)+'\n')
    for n in want: EX[ex][f'{pid}-{n}']=re.sub(r'\s*\n\s*',' ',x[n]).strip()
    tot+=len(en); print(pid,len(en),'skipped',sorted(sk),'pictures',pics,'doubt notes',len([n for n in db if n in en]))
for e,l in F.items():
    p=R+f'{e}/{l}/explanations.json'; old=open(p,encoding='utf-8').read()
    ind=1 if re.match(r'\{\n "',old) else (2 if re.match(r'\{\n  "',old) else None)
    open(p,'w',encoding='utf-8').write(json.dumps(EX[e],ensure_ascii=False,indent=ind)+('\n' if old.endswith('\n') else ''))
    print(e,'explanations',len(EX[e]),'style',ind,repr(old[:12]))
print('total',tot)
