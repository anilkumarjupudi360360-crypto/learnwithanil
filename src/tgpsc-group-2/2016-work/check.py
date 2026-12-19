import sys,re,json
b=sys.argv[1]; plan=json.load(open('/home/claude/g2016/plan.json'))[b]; P={'i':1,'ii':2,'iii':3,'iv':4}[b.split('-')[0]]
live=plan['live']; keys=plan['keys']; errs=[]
SUB={'cur':['National','International','Telangana Affairs','Sports & Awards','Reports & Indices'],'irl':['International Relations & Organisations'],
'sci':['Physics','Chemistry','Biology & Health','Science & Technology'],'env':['Environment & Ecology','Disaster Management'],'geo':['World Geography','Indian Geography','Telangana Geography'],
'ih':['Ancient India','Medieval India','Modern India & Freedom Struggle','Art & Culture'],'tsh':['Telangana History','Telangana Culture & Heritage'],
'pol':['Constitution & Rights','Union & State Government','Local Government','Governance & Schemes'],'soc':['Indian Social Structure','Social Exclusion & Rights','Social Movements','Welfare & Inclusive Policies'],
'eco':['Growth, Planning & Public Finance','Agriculture & Rural Economy','Industry, Services & Infrastructure','Money, Banking & External Sector','Poverty, Employment & Human Development','Telangana Economy'],
'dev':['Development & Environment','Land Reforms & Agrarian Change','Displacement & Regional Disparities','Social Development & Welfare'],'tsp':['Telangana Policies & Schemes'],
'tsm':['Idea of Telangana (1948–1970)','Mobilisation Phase (1971–1990)','Towards Statehood (1991–2014)'],'men':['Reasoning','Arithmetic','Data Interpretation'],'eng':['Grammar & Usage','Vocabulary & Comprehension']}
try: en=open(f'/home/claude/g2016/out/{b}.en.txt').read()
except Exception as e: print('missing en'); sys.exit(1)
blocks=[x for x in re.split(r'\n(?=Q \d+ \|)','\n'+en) if x.strip().startswith('Q ')]
ns=[]; engq=set()
for bl in blocks:
    L=bl.strip().split('\n'); m=re.match(r'Q (\d+) \| (\w+) \| (.+)$',L[0])
    if not m: errs.append('bad header '+L[0]); continue
    n=int(m.group(1)); ns.append(n)
    if m.group(2)=='eng': engq.add(n)
    if m.group(2) not in SUB or m.group(3) not in SUB[m.group(2)]: errs.append(f'Q{n} bad subject/topic {m.group(2)}/{m.group(3)}')
    opts=[l for l in L if re.match(r'^\([1-4]\) ',l)]; ans=[l for l in L if l.startswith('= ')]; ex=[l for l in L if l.startswith('~ ')]
    if len(opts)!=4: errs.append(f'Q{n} {len(opts)} options')
    if [l[:3] for l in opts]!=['(1)','(2)','(3)','(4)']: errs.append(f'Q{n} option order')
    if not ans or ans[0][2:].strip()!=keys.get(str(n),keys.get(n)): errs.append(f'Q{n} key {ans} != {keys.get(str(n))}')
    if len(ex)!=1: errs.append(f'Q{n} explanation lines {len(ex)}')
    elif not 35<=len(ex[0].split())<=110: errs.append(f'Q{n} explanation {len(ex[0].split())} words')
    oi=[i for i,l in enumerate(L) if re.match(r'^\([1-4]\) ',l)]
    if oi and any(l.strip() and not re.match(r'^(\([1-4]\) |= |~ )',l) for l in L[oi[0]:]): errs.append(f'Q{n} text after options')
if ns!=live: errs.append(f'en numbers {ns} != live {live}')
try: te=open(f'/home/claude/g2016/out/{b}.te.txt').read()
except: errs.append('missing te'); te=''
tb=[x for x in re.split(r'\n(?=Q \d+\s*\n)','\n'+te) if x.strip().startswith('Q ')]
tn=[]
for bl in tb:
    L=bl.strip().split('\n'); n=int(L[0].split()[1]); tn.append(n)
    if len([l for l in L if re.match(r'^\([1-4]\) ',l)])!=4: errs.append(f'te Q{n} options')
    if not re.search('[\u0c00-\u0c7f]','\n'.join(L[1:])): errs.append(f'te Q{n} no Telugu')
if tn!=[q for q in live if q not in engq]: errs.append(f'te numbers {tn} != live minus English-section {sorted(engq)}')
try:
    tx=json.load(open(f'/home/claude/g2016/out/{b}.tex.json'))
    want=[f'g16p{P}-{n}' for n in live]
    if sorted(tx)!=sorted(want): errs.append(f'tex keys mismatch: missing {set(want)-set(tx)} extra {set(tx)-set(want)}')
    for k,v in tx.items():
        if not re.search('[\u0c00-\u0c7f]',v) or len(v.split())<20: errs.append(f'tex {k} short/no Telugu')
except Exception as e: errs.append(f'tex json: {e}')
print('\n'.join(errs) if errs else f'OK {b}: {len(live)} questions')
