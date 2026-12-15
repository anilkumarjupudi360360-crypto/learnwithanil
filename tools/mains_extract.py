"""Extract APOnline answer-only master paper (questions + ticked answer as images) into records.
Usage: mains_extract.py <pdf> <tag>  -> /home/claude/ps/<tag>.json and img/<tag>/q<n>-<en|te>-<q|a><k>.png"""
import sys, os, re, json, subprocess
import pymupdf
from PIL import Image
pdf, tag = sys.argv[1], sys.argv[2]
out_img = f'/home/claude/ps/img/{tag}'; os.makedirs(out_img, exist_ok=True)
d = pymupdf.open(pdf)
stream = []
for pno, pg in enumerate(d):
    items = []
    for b in pg.get_text('dict')['blocks']:
        if b['type'] == 0:
            t = ' '.join(s['text'] for l in b['lines'] for s in l['spans']).strip()
            if t: items.append((b['bbox'][1], b['bbox'][0], 'T', t, None))
        else:
            items.append((b['bbox'][1], b['bbox'][0], 'I', b, pno))
    items.sort(key=lambda x: (round(x[0]), x[1]))
    stream += items
recs = {}  # n -> list of blocks [ {hdr, q:[imgs], a:[imgs], note} ]
cur = None; state = None
for y, x, kind, val, pno in stream:
    if kind == 'T':
        m = re.match(r'Question Number : (\d+)', val)
        if m:
            cur = dict(n=int(m.group(1)), q=[], a=[], note=''); recs.setdefault(cur['n'], []).append(cur); state = 'q'; continue
        if val.startswith('Options'): state = 'a'; continue
        if cur is not None and ('ignored' in val or 'DEL' in val or 'discrepancy' in val): cur['note'] += val + ' '
        if cur is not None and state == 'q' and not re.match(r'(Single Line|Correct Marks)', val): cur.setdefault('qtext', []).append(val)
        if cur is not None and state == 'a': cur.setdefault('atext', []).append(val)
    elif cur is not None:
        b = val
        cur[state].append((pno, b))
def save(n, lang, part, k, pno, b):
    fn = f'{out_img}/q{n}-{lang}-{part}{k}.png'
    with open(fn, 'wb') as f: f.write(b['image'])
    im = Image.open(fn).convert('L')
    im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS); im.save(fn)
    return fn
def ocr(fn, lang):
    r = subprocess.run(['tesseract', fn, '-', '-l', lang, '--psm', '6'], capture_output=True, text=True, env=dict(os.environ, TESSDATA_PREFIX='/home/claude/tessdata'))
    return ' '.join(r.stdout.split())
out = []
for n in sorted(recs):
    blocks = recs[n]
    rec = dict(n=n, nblocks=len(blocks), note=' '.join(b['note'] for b in blocks).strip())
    for i, b in enumerate(blocks[:2]):
        lang = 'en' if i == 0 else 'te'
        tl = 'eng' if lang == 'en' else 'tel+eng'
        qs = [save(n, lang, 'q', k, p, bb) for k, (p, bb) in enumerate(b['q'])]
        as_ = [save(n, lang, 'a', k, p, bb) for k, (p, bb) in enumerate(b['a'])]
        rec[lang + '_qimgs'] = [(os.path.basename(f), Image.open(f).size) for f in qs]
        rec[lang + '_q'] = ' / '.join(ocr(f, tl) for f in qs) + ((' [TXT] ' + ' '.join(b.get('qtext', []))) if b.get('qtext') else '')
        rec[lang + '_a'] = ' / '.join(ocr(f, tl) for f in as_) + ((' [TXT] ' + ' '.join(b.get('atext', []))) if b.get('atext') else '')
        rec[lang + '_page'] = (b['q'][0][0] + 1) if b['q'] else None
    out.append(rec)
json.dump(out, open(f'/home/claude/ps/{tag}.json', 'w'), ensure_ascii=False, indent=1)
print(tag, len(out), 'questions;', sum(1 for r in out if r['note']), 'with notes;', sum(1 for r in out if r['nblocks'] != 2), 'odd block counts')
