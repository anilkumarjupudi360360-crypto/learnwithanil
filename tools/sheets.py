"""Contact sheets: per question EN q, EN a, TE q, TE a crops stacked. sheets.py <tag> <per_sheet>"""
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
tag, per = sys.argv[1], int(sys.argv[2])
d = json.load(open(f'/home/claude/ps/{tag}.json'))
os.makedirs(f'/home/claude/ps/sheets/{tag}', exist_ok=True)
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
def load(fn):
    im = Image.open(f'/home/claude/ps/img/{tag}/{fn}')
    return im.resize((im.width // 3, im.height // 3), Image.LANCZOS)
for s in range(0, len(d), per):
    rows = []
    for r in d[s:s + per]:
        ims = []
        for lang in ('en', 'te'):
            for part in ('q', 'a'):
                fns = sorted(f for f in os.listdir(f'/home/claude/ps/img/{tag}') if f.startswith(f"q{r['n']}-{lang}-{part}"))
                ims += [load(f) for f in fns]
        rows.append((r['n'], ims, r['note']))
    W = 60 + max([max([i.width for i in ims] + [100]) for _, ims, _ in rows])
    H = sum(sum(i.height + 2 for i in ims) + 14 for _, ims, _ in rows)
    sheet = Image.new('L', (min(W, 900), H), 255); dr = ImageDraw.Draw(sheet); y = 0
    for n, ims, note in rows:
        dr.text((2, y + 2), f'Q{n}', fill=0, font=font)
        if note: dr.text((2, y + 20), 'DEL', fill=0, font=font)
        for i in ims:
            sheet.paste(i.convert('L'), (60, y)); y += i.height + 2
        dr.line((0, y + 6, sheet.width, y + 6), fill=120); y += 14
    sheet.save(f'/home/claude/ps/sheets/{tag}/s{s // per + 1:02d}.png')
    print(f's{s // per + 1:02d}', sheet.size)
