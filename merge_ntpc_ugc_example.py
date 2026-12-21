import re,json,shutil,os
S='/tmp/claude-0/-home-claude-learnwithanil/2ff58726-ee09-5dea-b8f0-be034eceebd4/scratchpad/'; W=S+'W/work/'; R=S+'wt3/src/'; P=json.load(open(S+'W/parts.json')); K=json.load(open(S+'W/key.json'))
NT=" Explanations by Learn with Anil."
G="the question paper as printed from the RRB portal (candidate response sheet, copy via Guidely's Drive); answers are the options RRB marked correct on that sheet (tentative answer key stage)."
Z="the question paper as printed from the RRB portal (candidate response sheet, copy via Schools360's Drive); answers are the options RRB marked correct on that sheet."
M=[('n16b','g2616b','rrb-ntpc','rrb-ntpc-graduate-2026-cbt1-16mar-shift2.txt','RRB NTPC Graduate Level CBT-1 (CEN 06/2025), held 16 March 2026, Shift 2 (12:45 PM - 2:15 PM). 100 questions, 100 marks, 90 minutes, -1/3 for a wrong answer.',G),
('n17b','g2617b','rrb-ntpc','rrb-ntpc-graduate-2026-cbt1-17mar-shift2.txt','RRB NTPC Graduate Level CBT-1 (CEN 06/2025), held 17 March 2026, Shift 2 (12:45 PM - 2:15 PM). 100 questions, 100 marks, 90 minutes, -1/3 for a wrong answer.',G),
('n04j','a2104','rrb-ntpc','rrb-ntpc-2021-cbt1-04jan-shift1.txt','RRB NTPC CBT-1 (CEN 01/2019, graduate and undergraduate posts), held 4 January 2021, Shift 1 (10:30 AM - 12:00 PM). 100 questions, 100 marks, 90 minutes, -1/3 for a wrong answer.',Z),
('n29d','a2029','rrb-ntpc','rrb-ntpc-2020-cbt1-29dec-shift1.txt','RRB NTPC CBT-1 (CEN 01/2019, graduate and undergraduate posts), held 29 December 2020, Shift 1 (10:30 AM - 12:00 PM). 100 questions, 100 marks, 90 minutes, -1/3 for a wrong answer.',Z+" Left out: Q100 (RRB cancelled it for all candidates)."),
('u16a','n16b','ugc-net','ugc-net-paper-1-28-august-2016.txt','UGC NET July 2016, Paper I, re-test held 28 August 2016 (conducted by CBSE for UGC), booklet series A. 60 questions, of which candidates answered any 50; 100 marks, 1 hour 15 minutes.',"CBSE's own question booklet; answers from CBSE's key of 31 August 2016. Left out: Q5-10 (reading passage, not reproduced)."),
('u16j','n16a','ugc-net','ugc-net-paper-1-10-july-2016.txt','UGC NET July 2016, Paper I, held 10 July 2016 (conducted by CBSE for UGC), booklet series A. 60 questions, of which candidates answered any 50; 100 marks, 1 hour 15 minutes.',"CBSE's own question booklet; answers from CBSE's key of 4 November 2016. Left out: Q11-16 (reading passage, not reproduced) and Q50 (CBSE's key says no option is correct or the question is wrong).")]
LN={'rrb-ntpc':"# Hindi translation of the same paper by Learn with Anil (the sheet was in English).",'ugc-net':"# Hindi text of the same paper, as printed in CBSE's booklet."}
def blk(f):
    o={}
    for b in re.split(r'\n\s*\n(?=Q \d+)',open(W+f,encoding='utf-8').read().strip()):
        n=int(re.match(r'Q (\d+)',b)[1]); assert n not in o; o[n]=b.strip()
    return o
EX={e:json.load(open(R+f'{e}/hi/explanations.json',encoding='utf-8')) for e in LN}; tot=0
for s,pid,ex,fn,head,src in M:
    en={};h={};x={};sk=set()
    for p in P[s]['parts']:
        en.update(blk(s+p+'.en.txt')); h.update(blk(s+p+'.l2.txt')); x.update({int(k):v for k,v in json.load(open(W+s+p+'.l2exp.json')).items()})
        if os.path.exists(W+s+p+'.skip.json'): sk|=set(map(int,json.load(open(W+s+p+'.skip.json'))))
    N=max(b for a,b,_,_ in P[s]['parts'].values()); sk|={int(q) for q,v in K[s].items() if v==9}
    want=[n for n in range(1,N+1) if n not in sk]; assert sorted(en)==sorted(h)==want,(s,set(want)^set(en),set(want)^set(h))
    for n in want: assert int(re.search(r'^= (\d)$',en[n],flags=re.M)[1])==K[s][str(n)],(s,n)
    pics=0; os.makedirs(R+ex+'/img',exist_ok=True)
    for n,b in en.items():
        m=re.search(r'^! img/(\S+)$',b,flags=re.M)
        if m: shutil.copy(W+'img/'+m[1],R+ex+f'/img/{pid}-q{n}.png'); en[n]=b.replace(m[0],f'! img/{pid}-q{n}.png'); pics+=1
    assert not os.path.exists(R+ex+'/'+fn)
    open(R+ex+'/'+fn,'w',encoding='utf-8').write(f'# {head}\n# Source: {src}{NT}\n\n'+'\n\n'.join(en[n] for n in want)+'\n')
    open(R+ex+'/hi/'+fn,'w',encoding='utf-8').write(LN[ex]+'\n\n'+'\n\n'.join(h[n] for n in want)+'\n')
    for n in want: assert f'{pid}-{n}' not in EX[ex]; EX[ex][f'{pid}-{n}']=re.sub(r'\s*\n\s*',' ',x[n]).strip()
    tot+=len(en); print(pid,len(en),'skipped',sorted(sk),'pictures',pics)
for e in LN:
    p=R+f'{e}/hi/explanations.json'; old=open(p,encoding='utf-8').read()
    sep=': ' if re.match(r'\{\n"[^"]+": "',old) else ':'; assert re.match(r'\{\n"[^"]+":',old),old[:30]
    end='\n}\n' if old.endswith('\n}\n') else '\n}' if old.endswith('\n}') else '}'
    new='{\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+sep+json.dumps(v,ensure_ascii=False) for k,v in EX[e].items())+end; open(p,'w',encoding='utf-8').write(new); print(e,len(EX[e]))
print('total',tot)
