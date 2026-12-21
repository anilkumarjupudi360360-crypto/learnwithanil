import pymupdf,re,json,subprocess
K=json.load(open('key.json')); P=json.load(open('parts.json'))
for f in ('n16b','n17b','n29d','n04j'):
    d=pymupdf.open(f+'.pdf'); ev=[]
    for pn,p in enumerate(d,1):
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip(); y=(l['bbox'][1]+l['bbox'][3])/2; x=l['bbox'][0]
                m=re.match(r'Q\.(\d+)\b',t)
                if m: ev.append((pn,y,'q',int(m[1])))
                m=re.match(r'([1-4A-D])\.(\s|$)',t)
                if m and x>60: ev.append((pn,y,'o','1234ABCD'.index(m[1])%4+1,[s['color'] for s in l['spans'] if s['text'].strip()][0]))
    ev.sort(key=lambda e:(e[0],e[1])); cur=None; k={}
    for e in ev:
        if e[2]=='q': cur=e[3]
        elif cur:
            r,g,b=(e[4]>>16)&255,(e[4]>>8)&255,e[4]&255
            if g>r: k.setdefault(cur,[]).append(e[3])
    bad=[n for n in range(1,101) if len(k.get(n,[]))!=1]; print(f,len(k),'problems',bad)
    K[f]={str(n):v[0] for n,v in k.items() if len(v)==1}
for f,s in (('u16ak','u16a'),('u16jk','u16j')):
    t=subprocess.run(['pdftotext','-layout','-f','1','-l','1',f+'.pdf','-'],capture_output=True,text=True).stdout; k={}
    assert 'Set :- A' in t
    for l in t.split('\n'):
        for a in l.split('|') if f=='u16ak' else []:
            m=re.match(r'^\s*(\d+)\s+(\S)\s*$',a)
            if m: k[int(m[1])]=m[2]
        if f=='u16jk':
            c=[x.strip() for x in l.split('|')][1:-1]
            for i in range(0,len(c)-1,2):
                if c[i].isdigit() and c[i+1]: k[int(c[i])]=c[i+1]
    print(s,len(k),sorted(set(k.values())),[n for n in range(1,61) if n not in k]); K[s]={str(n):int(v) for n,v in k.items() if v.isdigit()}
P.update({'n16b':{'exam':'ntpc','pdf':'n16b','parts':{'A':[1,25,2,6],'B':[26,50,6,10],'C':[51,75,10,13],'D':[76,100,14,18]}},
'n17b':{'exam':'ntpc','pdf':'n17b','parts':{'A':[1,25,2,6],'B':[26,50,6,10],'C':[51,75,10,14],'D':[76,100,14,18]}},
'n29d':{'exam':'ntpc','pdf':'n29d','parts':{'A':[1,25,1,10],'B':[26,50,10,18],'C':[51,75,19,27],'D':[76,100,27,37]}},
'n04j':{'exam':'ntpc','pdf':'n04j','parts':{'A':[1,25,1,10],'B':[26,50,10,18],'C':[51,75,18,27],'D':[76,100,27,36]}},
'u16a':{'exam':'ugc','pdf':'u16aq','parts':{'A':[1,31,2,11],'B':[32,60,12,23]}},
'u16j':{'exam':'ugc','pdf':'u16jq','parts':{'A':[1,29,2,11],'B':[30,60,12,23]}}})
json.dump(K,open('key.json','w')); json.dump(P,open('parts.json','w'))
for s in ('n16b','n17b','n29d','n04j','u16a','u16j'):
    for p,(a,b,x,y) in P[s]['parts'].items(): subprocess.run(['pdftotext','-layout','-f',str(x),'-l',str(y),P[s]['pdf']+'.pdf',f'txt/{s}{p}.txt'])
t=open('SPEC.md',encoding='utf-8').read()
row="| n28d, n08j |"; new="| n16b, n17b | RRB NTPC Graduate CBT-1, 16 and 17 March 2026, Shift 2 | English | the option with the green tick (options A-D = 1-4; also in key.json) |\n| n29d, n04j | RRB NTPC CBT-1, 29 December 2020 and 4 January 2021, Shift 1 | English | the option with the green tick (key.json) |\n| u16a, u16j | UGC NET Paper 1, 28 August 2016 (re-test) and 10 July 2016 (CBSE), booklet series A | odd / even pages English and Hindi | CBSE's official key in W/key.json. A question whose key is 9 is left out. |\n"
assert t.count(row)==1; t=t.replace(row,new+row).replace("for u*, n18m, n24m, n08j","for u*, n*"); open('SPEC.md','w',encoding='utf-8').write(t)
