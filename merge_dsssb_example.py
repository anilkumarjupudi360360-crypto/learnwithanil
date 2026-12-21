import re,json,shutil,os
S='/tmp/claude-0/-home-claude-learnwithanil/2ff58726-ee09-5dea-b8f0-be034eceebd4/scratchpad/'; W=S+'W/work/'; R=S+'wt4/src/dsssb/'; P=json.load(open(S+'W/parts.json')); K=json.load(open(S+'W/key.json'))
M=[('ds1','jsa22','dsssb-junior-secretariat-assistant-2022-paper.txt',"DSSSB Junior Secretariat Assistant, Post Code 44/21, online exam of 1 April 2022, Shift 2 (DSSSB's own question paper with answers; copy from Google Drive), 200 questions, Hindi and English; answers: DSSSB's key (green options). Left out: Q151-160 and Q191-200 (reading passages, not reproduced).",'DSSSB Junior Secretariat Assistant 2022'),
('ds2','lab22','dsssb-laboratory-attendant-2022-paper.txt',"DSSSB Laboratory Attendant, Post Code 12/21, online exam of 22 March 2022, Shift 2 (DSSSB's own question paper with answers; copy from Google Drive), Hindi and English; answers: DSSSB's key (green options). Q1-180, the compulsory part; the optional subject (Q181-220, Mathematics or Biology) is not on the site. Left out: Q76-80 and Q96-100 (reading passages, not reproduced).",'DSSSB Laboratory Attendant 2022')]
def blk(f):
    o={}; t=open(W+f,encoding='utf-8').read().strip()
    for b in re.split(r'\n\s*\n(?=Q \d+)',t) if t else []:
        n=int(re.match(r'Q (\d+)',b)[1]); assert n not in o; o[n]=b.strip()
    return o
EX=json.load(open(R+'hi/explanations.json',encoding='utf-8'))
for s,pid,fn,head,nm in M:
    en={};h={};x={};sk=set()
    for p in P[s]['parts']:
        en.update(blk(s+p+'.en.txt')); h.update(blk(s+p+'.l2.txt')); x.update({int(k):v for k,v in json.load(open(W+s+p+'.l2exp.json')).items()})
        if os.path.exists(W+s+p+'.skip.json'): sk|=set(map(int,json.load(open(W+s+p+'.skip.json'))))
    N=max(b for a,b,_,_ in P[s]['parts'].values()); want=[n for n in range(1,N+1) if n not in sk]; assert sorted(en)==want,(s,set(want)^set(en))
    eng={n for n in want if ' | eng | ' in en[n].split('\n')[0]}; assert sorted(h)==[n for n in want if n not in eng],(s,set(h)^(set(want)-eng))
    for n in want: assert int(re.search(r'^= (\d)$',en[n],flags=re.M)[1])==K[s][str(n)],(s,n)
    pics=0
    for n,b in en.items():
        m=re.search(r'^! img/(\S+)$',b,flags=re.M)
        if m: shutil.copy(W+'img/'+m[1],R+f'img/{pid}-q{n}.png'); en[n]=b.replace(m[0],f'! img/{pid}-q{n}.png'); pics+=1
    open(R+fn,'w',encoding='utf-8').write(f'# {head}\n\n'+'\n\n'.join(en[n] for n in want)+'\n')
    open(R+'hi/'+fn,'w',encoding='utf-8').write(f'# Hindi text of {nm}, as printed.\n\n'+'\n\n'.join(h[n] for n in sorted(h))+'\n')
    for n in want:
        if n not in eng: EX[f'{pid}-{n}']=re.sub(r'\s*\n\s*',' ',x[n]).strip()
    from collections import Counter
    print(pid,len(en),'skipped',len(sk),'pictures',pics,Counter(b.split(' | ')[1] for b in en.values()))
p=R+'hi/explanations.json'; old=open(p,encoding='utf-8').read(); sep=': ' if re.match(r'\{\n"[^"]+": "',old) else ':'; assert re.match(r'\{\n"[^"]+":',old)
end='\n}\n' if old.endswith('\n}\n') else '\n}' if old.endswith('\n}') else '}'
open(p,'w',encoding='utf-8').write('{\n'+',\n'.join(json.dumps(k,ensure_ascii=False)+sep+json.dumps(v,ensure_ascii=False) for k,v in EX.items())+end); print('explanations',len(EX))
