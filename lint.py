import sys,re,json,os
s,P=sys.argv[1],sys.argv[2]; S=os.path.dirname(os.path.abspath(__file__))+'/'
C=json.load(open(S+'parts.json'))[s]; a,b,_,_=C['parts'][P]; T=json.load(open(S+'topics.json'))[C['exam']]; K=json.load(open(S+'key.json')).get(s) or {}
own=C['exam'] in('kas','cds','nda'); two=C['exam'] in('ugc','ntpc','kas','dsssb','rpfc','ag2'); W=S+'work/'+s+P; bad=0
def say(*x):
    global bad; bad+=1; print(*x)
def blocks(f): return [x for x in re.split(r'\n\s*\n(?=Q \d+)',open(f,encoding='utf-8').read().strip()) if x.strip()]
skip=set(map(int,json.load(open(W+'.skip.json')))) if os.path.exists(W+'.skip.json') else set()
skip|={int(q) for q,v in K.items() if v==9}
want=[n for n in range(a,b+1) if n not in skip]; en=[]; eng=set()
for x in blocks(W+'.en.txt'):
    m=re.match(r'Q (\d+) \| (\w+) \| (.+)\n',x)
    if not m: say('bad head',x[:60]); continue
    n=int(m[1]); en.append(n)
    if m[2]=='eng': eng.add(n)
    if m[3].strip() not in T.get(m[2],[]): say(n,'subject/topic not in topics.json:',m[2],m[3])
    if re.findall(r'^\(([1-9])\) \S',x,flags=re.M)!=['1','2','3','4']: say(n,'needs 4 options (1)-(4)')
    k=re.search(r'^= ([1-4])$',x,flags=re.M)
    if not k: say(n,'answer line')
    elif str(n) in K and K[str(n)]!=int(k[1]): say(n,'answer',k[1],'but the official key / green tick read by code is',K[str(n)],': look again')
    f=re.search(r'^! (img/\S+)$',x,flags=re.M)
    if f and not os.path.exists(S+'work/'+f[1]): say(n,'missing picture',f[1])
    if 'Figure 1' in x and not f: say(n,'picture line missing')
    e=re.search(r'^~ (.+)',x,flags=re.M|re.S); w=len(e[1].split()) if e else 0
    if not 30<=w<=170: say(n,'English explanation words',w)
    if '\n\n' in x: say(n,'blank line inside')
    if own and re.search(r'official key|answer key|the key',x): say(n,'mentions a key')
if en!=want: say('questions in file differ from the wanted list: missing',[n for n in want if n not in en],'extra',[n for n in en if n not in want],'(leave out only what is in skip.json)')
if two:
    rx={'kas':'[\u0c80-\u0cff]','ag2':'[\u0c00-\u0c7f]'}.get(C['exam'],'[\u0900-\u097f]'); X=json.load(open(W+'.l2exp.json')); h=[]
    for x in blocks(W+'.l2.txt'):
        m=re.match(r'Q (\d+)\n',x)
        if not m: say('bad l2 head',x[:40]); continue
        n=int(m[1]); h.append(n)
        if re.findall(r'^\(([1-9])\) \S',x,flags=re.M)!=['1','2','3','4']: say(n,'l2 needs 4 options')
        if not re.search(rx,x): say(n,'l2 has no text in its script')
        if '\n= ' in x or '\n~ ' in x: say(n,'answer or explanation in the l2 file')
    if h!=[n for n in want if n not in eng]: say('l2 list differs: missing',[n for n in want if n not in h and n not in eng])
    for n in want:
        if n in eng: continue
        w=len(X.get(str(n),'').split())
        if not 22<=w<=200: say(n,'l2 explanation words',w)
if own:
    if not os.path.exists(W+'.doubt.json'): say('doubt.json missing ({} if none)')
    else: json.load(open(W+'.doubt.json'))
print('OK' if not bad else f'{bad} problems',len(en),'questions, skipped',sorted(skip&set(range(a,b+1))))
