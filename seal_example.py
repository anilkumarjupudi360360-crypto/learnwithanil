# key file from the sheet row (read by the connector in this session), checked against the live bundles, then sealing; the key is never printed
import json,re,glob,os,base64,subprocess
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
S='/tmp/claude-0/-home-claude-learnwithanil/2ff58726-ee09-5dea-b8f0-be034eceebd4/scratchpad/'; os.chdir(S+'wt4')
J=glob.glob('/root/.claude/projects/-home-claude-learnwithanil/2ff58726*.jsonl')[0]; t=open(J,encoding='utf-8').read(); K={}
for e in ('dsssb',):
    c=set(re.findall(r'bk-ex-'+e+r'\\*",\s*\\*"([A-Za-z0-9+/]{43}=)',t)); assert len(c)==1,(e,len(c)); K['bk-ex-'+e]=c.pop()
m=json.load(open('src/books/explanations.json')); old={}
for e in ('dsssb',):
    b=open('src/books/'+m[e]['file'],'rb').read(); d=json.loads(AESGCM(base64.b64decode(K['bk-ex-'+e])).decrypt(b[:12],b[12:],('bk-ex-'+e).encode())); old[e]=len(d); print(e,'the key opens the live bundle:',len(d),'explanations')
json.dump(K,open(S+'priv/ex-keys.json','w')); os.chmod(S+'priv/ex-keys.json',0o600)
r=subprocess.run(['python3','tools/ex_seal.py','dsssb'],env=dict(os.environ,BOOKS_PRIV=S+'priv'),capture_output=True,text=True); print('\n'.join(l for l in r.stdout.split('\n') if 'sealed' in l)[-600:],r.stderr[-300:])
for f in ('ex-keys.json','ex-keys-tab.tsv'):
    if os.path.exists(S+'priv/'+f): os.remove(S+'priv/'+f)
