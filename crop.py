import sys,os,json,io,pymupdf
from PIL import Image,ImageDraw,ImageFont
S=os.path.dirname(os.path.abspath(__file__))+'/'; s,n=sys.argv[1],int(sys.argv[2]); c=json.load(open(S+'parts.json'))[s]
d=pymupdf.open(S+c['pdf']+'.pdf'); k=72/(100 if s=="ap17" else 90); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26); T=[]
for a in sys.argv[3:]:
    lab,pg,r=a.split(':'); x=[float(v)*k for v in r.split(',')]; o_=d[int(pg)-1].cropbox_position; x=[x[0]-o_.x,x[1]-o_.y,x[2]-o_.x,x[3]-o_.y]   # the page PNG shows the media box, pymupdf the crop box
    im=Image.open(io.BytesIO(d[int(pg)-1].get_pixmap(matrix=pymupdf.Matrix(3,3),clip=pymupdf.Rect(*x)).tobytes('png'))).convert('RGB')
    if lab!='q':
        o=Image.new('RGB',(im.width+60,max(im.height,40)),'white'); o.paste(im,(60,0)); ImageDraw.Draw(o).text((10,o.height//2-16),lab+'.',fill='black',font=F); im=o
    T.append(im)
W=max(t.width for t in T); H=sum(t.height+12 for t in T); o=Image.new('RGB',(W,H),'white'); y=0
for t in T: o.paste(t,(0,y)); y+=t.height+12
if o.width>900: o=o.resize((900,int(o.height*900/o.width)),Image.LANCZOS)
f=S+f'work/img/{s}-{n}.png'; o.save(f,optimize=True); print(f,o.size)
