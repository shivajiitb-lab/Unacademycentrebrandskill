"""Render four square offers with Pillow. Coordinates use centres for vertical alignment."""
import argparse, json, os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageColor
from functools import lru_cache

A = Path(__file__).resolve().parents[1] / 'assets'
S = 3
W, B, I, G, Y, D, L = '#FFFFFF','#2678BE','#E7F0FA','#00B375','#FFD768','#3C4A54','#92C5EA'
faces = {400:'Regular',600:'Semibold',700:'Bold'}
def font_dirs():
    if os.getenv('UNACADEMY_FONT_DIR'):
        yield Path(os.environ['UNACADEMY_FONT_DIR']).expanduser()
    yield A
    if os.name == 'nt':
        yield Path(os.environ.get('LOCALAPPDATA', Path.home()/'AppData/Local'))/'Microsoft/Windows/Fonts'
        yield Path(os.environ.get('WINDIR', 'C:/Windows'))/'Fonts'
    elif sys.platform == 'darwin':
        yield Path.home()/'Library/Fonts'
        yield Path('/Library/Fonts')
    else:
        yield Path.home()/'.local/share/fonts'
        yield Path('/usr/local/share/fonts')
        yield Path('/usr/share/fonts')

def discover():
    wanted={'avertastd'+style.lower():weight for weight,style in faces.items()}
    found={}
    support={}
    trial={}
    trial_names={'avertapetrial'+style.lower():weight for weight,style in faces.items()}
    support_names={'avertaregular':400}
    for directory in font_dirs():
        if not directory.is_dir():
            continue
        for path in sorted(directory.rglob('*')):
            if path.suffix.lower() not in ('.ttf','.otf'):
                continue
            key=''.join(c for c in path.stem.lower() if c.isalnum())
            if 'averta' not in key:
                continue
            try:
                family,style=ImageFont.truetype(str(path),24).getname()
            except OSError:
                continue
            name=''.join(c for c in (family+style).lower() if c.isalnum())
            if name in trial_names:
                trial.setdefault(trial_names[name],path)
            if name in support_names:
                support.setdefault(support_names[name],path)
            weight=wanted.get(name) or wanted.get(name.removesuffix('regular'))
            if weight and weight not in found:
                found[weight]=path
        if len(found)==len(faces):
            break
    return found,support,trial

available,support,trial=discover()
has_trial=all(w in trial for w in faces)
has_support=400 in support
preview_name='Averta PE Trial (Regular, Semibold, Bold)' if has_trial else None
brand=all(w in available for w in faces)
preview=False

def check_fonts(allow_preview=False):
    global preview
    preview=allow_preview and not brand
    if brand:
        print('Averta Std', *(str(available[w]) for w in faces), sep='\n')
    else:
        missing=', '.join(style for w,style in faces.items() if w not in available)
        message=f'Missing Averta Std weights: {missing}. Set UNACADEMY_FONT_DIR to your licensed font folder.'
        if not preview:
            raise SystemExit(message+' Use --preview for drafts.')
        if not preview_name:
            raise SystemExit(message+' No complete Averta preview set found.')
        print(message+f' Preview only: {preview_name}.',file=sys.stderr)

def font(n,w):
    if not brand and not preview:
        check_fonts()
    return load_font(n,w)

@lru_cache(128)
def load_font(n,w):
    if not brand and has_trial:
        return ImageFont.truetype(str(trial[w]),round(n*S))
    return ImageFont.truetype(str(available[w]),round(n*S))

def box(*args): return tuple(round(i*S) for i in args)
def start(bg):
    global im,d,base
    base=bg
    im=Image.new('RGB',box(1080,1080),bg)
    d=ImageDraw.Draw(im)
def tint(c,p):
    return tuple(round(a*(1-p)+b*p) for a,b in zip(ImageColor.getrgb(base),ImageColor.getrgb(c)))
def rings(x,y,r,n,step,c,opacity):
    for j in range(n):
        k=r+j*step
        d.ellipse(box(x-k,y-k,x+k,y+k),outline=tint(c,opacity),width=2*S)
def logo(x,y,width,left=False):
    a=Image.open(A/('white.png' if base==B else 'colour.png'))
    a=a.resize(box(width,width*a.height/a.width),Image.Resampling.LANCZOS)
    im.paste(a,(round(x*S-(0 if left else a.width/2)),round(y*S-a.height/2)),a)
@lru_cache(128)
def support_font(n,w):
    return ImageFont.truetype(str(support[400]),round(n*S))

@lru_cache(1024)
def missing(face,c,w):
    if c.isspace():
        return False
    f=face(56,w)
    glyph=bytes(f.getmask(c))
    return (not glyph or glyph==bytes(f.getmask(chr(0x10ffff))) or
            (c!='o' and glyph==bytes(f.getmask('o'))))

OFFER_PERCENT_SCALE=.72

@lru_cache(256)
def system_face(px,w):
    filename={400:'segoeui.ttf',600:'seguisb.ttf',700:'segoeuib.ttf'}[w]
    path=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'/filename
    f=ImageFont.truetype(str(path),px)
    if ''.join(f.getname()).replace(' ','').lower()!='segoeui'+faces[w].lower():
        raise ValueError('Unexpected fallback font: '+str(f.getname()))
    return f

def system_font(n,w):
    return system_face(round(n*S),w)

# Approved preview settings in thousandths of an em.
# Each row gives stroke radius, ink height, left bearing and right bearing.
CALIBRATION = {
    'x': {400:(0,487,23,19), 600:(15,487,23,16), 700:(25,488,21,14)},
    '2': {400:(0,697,37,43), 600:(16,698,36,41), 700:(26,699,32,39)},
    '%': {400:(0,720,44,46), 600:(11,723,42,44), 700:(18,725,38,41)},
    "'": {400:(0,238,31,29), 600:(12,248,29,27), 700:(19,254,26,24)},
}

class CalibratedGlyph:
    def __init__(self,c,n,w,scale):
        px=round(n*scale)
        def em(value):
            return round(value*px/1000)
        stroke,height,left,right=CALIBRATION[c][w]
        mask=Image.new('L',(2*px,2*px))
        ImageDraw.Draw(mask).text((px//3,px),c,font=support_font(n,400),
                                  fill=255,anchor='ls',stroke_width=em(stroke))
        mask=mask.crop(mask.getbbox())
        self.mask=mask.resize((mask.width,max(1,em(height))),Image.Resampling.LANCZOS)
        self.left=em(left)
        self.top=-self.mask.height
        if c=='%':
            self.top=-round((self.mask.height+em(688))/2)
        elif c=="'":
            self.top=-em(710)
        self.advance=self.left+self.mask.width+em(right)

    def getbbox(self,part,anchor='ls'):
        return self.left,self.top,self.left+self.mask.width,self.top+self.mask.height

    def getlength(self,part):
        return self.advance

@lru_cache(256)
def fallback_face(c,n,w,scale):
    if not (preview and has_trial and not brand):
        raise ValueError('Missing Averta character: '+ascii(c))
    if c in CALIBRATION and has_support and not missing(support_font,c,400):
        print('Preview fallback:',ascii(c),'calibrated Averta Regular',faces[w],file=sys.stderr)
        return CalibratedGlyph(c,n,w,scale)
    if w==400 and has_support and not missing(support_font,c,w):
        f=support_font(n,w)
    else:
        try:
            if missing(system_font,c,w):
                raise ValueError('Unsupported glyph')
            # Match ink height at a large reference size to avoid rounding drift.
            ref='z' if c.islower() else ('1' if c.isdigit() else 'H')
            def height(face):
                _,top,_,bottom=face.getbbox(ref,anchor='ls')
                return bottom-top
            ratio=height(font(200,w))/height(system_font(200,w))
            f=system_face(round(n*scale*ratio),w)
        except (OSError,ValueError) as error:
            raise ValueError('No matching upright '+faces[w]+' fallback for '+ascii(c)) from error
    print('Preview fallback:',ascii(c),*f.getname(),file=sys.stderr)
    return f

def text_runs(t,n,w):
    from itertools import groupby
    offset=0
    def run_key(ch):
        return ch if missing(font,ch,w) else None, ch=='%' and n>=80
    for (fallback,percent),group in groupby(t,key=run_key):
        part=''.join(group)
        size=n*OFFER_PERCENT_SCALE if percent else n
        f=fallback_face(fallback,size,w,S) if fallback else font(size,w)
        dy=0
        if percent:
            digit=font(n,w).getbbox('0',anchor='ls')
            sign=f.getbbox('%',anchor='ls')
            dy=(digit[1]+digit[3]-sign[1]-sign[3])/2
        # Emit one mask per character, including repeated digits such as 22.
        for run in (part if isinstance(f,CalibratedGlyph) else (part,)):
            if percent:
                offset+=n*S*.023
            yield offset,run,f,dy
            offset+=f.getlength(run)

def measure(t,n,w):
    boxes=[]
    for x,part,f,dy in text_runs(t,n,w):
        l,top,r,b=f.getbbox(part,anchor='ls')
        boxes.append((x+l,top+dy,x+r,b+dy))
    if not boxes:
        return 0,0,0,0
    return tuple(fn(b[i] for b in boxes) for i,fn in enumerate((min,min,max,max)))

def paint(canvas,x,baseline,t,n,w,c):
    for offset,part,f,dy in text_runs(t,n,w):
        pos=round(x+offset),round(baseline+dy)
        if isinstance(f,CalibratedGlyph):
            canvas.bitmap((pos[0]+f.left,pos[1]+f.top),f.mask,fill=c)
        else:
            canvas.text(pos,part,font=f,fill=c,anchor='ls')

def label(t,x,y,n,c,w=700,align='c',limit=950):
    if t.endswith('*') and n>55:
        while True:
            a,b,r,h=measure(t[:-1],n,w)
            star=round(n*.47)
            u,v,m,z=measure('*',star,w)
            width=r-a+m-u+4*S
            if width<=limit*S: break
            n-=1
            if n<28: raise ValueError('Reflow offer')
        xx=x*S-{'l':0,'c':.5,'r':1}[align]*width
        yy=y*S-(h-b)/2
        paint(d,xx-a,yy-b,t[:-1],n,w,c)
        paint(d,xx+r-a+4*S-u,yy-v,'*',star,w,c)
        return
    while True:
        a,b,r,h=measure(t,n,w)
        if r-a<=limit*S: break
        n-=1
        if n<19: raise ValueError('Reflow long copy: '+t)
    xx=x*S-{'l':0,'c':.5,'r':1}[align]*(r-a)
    yy=y*S-(h-b)/2
    if min(xx,yy)<0 or max(xx+r-a,yy+h-b)>1080*S: raise ValueError(t)
    paint(d,xx-a,yy-b,t,n,w,c)
def rule(x,y,x2,y2,c):
    d.line(box(x,y,x2,y2),fill=c,width=2*S)
def button(x,y,n=42):
    a,b,r,h=measure(q['cta'],n,700)
    height=(h-b)/S+56
    width=(r-a)/S+112
    if width>min(x,1080-x)*2-85: raise ValueError('Reflow CTA')
    d.rounded_rectangle(box(x-width/2,y-height/2,x+width/2,y+height/2),radius=round(height*S/10),fill=G)
    label(q['cta'],x,y,n,W)
def foot(c):
    label(q['expiry'],505,946,29,c,600,'r',448)
    rule(540,929,540,963,tint(c,.48))
    label(q['urgency'],575,946,29,c,600,'l',448)
    label(q['terms'],540,1015,22,c,400)
def save(name):
    im.resize((1080,1080),Image.Resampling.LANCZOS).save(dest/(name+('-preview' if preview else '')+'.png'))
def render():
    title,pre,num,post,aud,exam,ben=[q[k] for k in ('title','prefix','value','suffix','audience','exam','benefit')]
    offer=' '.join([pre,num,post])
    detail=' '.join(ben)
    start(B)
    rings(-142,548,128,6,21,W,.14)
    rings(1222,548,128,6,21,W,.14)
    logo(540,97,525)
    label(title,540,239,62,W)
    label(offer,540,392,150,Y,limit=938)
    label(aud,540,520,44,W,600)
    rule(478,587,602,587,tint(W,.53))
    label(exam,540,662,39,W,600)
    label(detail,540,718,40,W,700,limit=910)
    button(540,837)
    foot(W)
    save('01-blue')
    start(W)
    rings(1115,678,119,8,24,L,.45)
    logo(76,91,510,True)
    def left(t,y,n,c,w=700,limit=927): label(t,76,y,n,c,w,'l',limit)
    left(title,238,62,D)
    left(offer,383,148,B)
    left(aud,505,43,D,600)
    left(exam,631,38,D,600,707)
    left(ben[0],693,48,B,700,680)
    left(ben[1],755,48,B,700,680)
    button(237,891,40)
    label(q['expiry'],457,865,31,D,700,'l',535)
    label(q['urgency'],457,918,29,D,600,'l',535)
    left(q['terms'],1012,22,D,400)
    save('02-white')
    start(I)
    logo(540,93,505)
    label(exam,540,232,44,D,600)
    label(detail,540,305,51,B,700,limit=940)
    rule(78,394,1002,394,L)
    label(title,540,469,51,D)
    label(num,540,614,222,B,700,'c',512)
    label(pre,245,627,74,B,700,'r',184)
    label(post,835,627,74,B,700,'l',184)
    label(aud,540,755,37,D,600)
    button(540,851,39)
    foot(D)
    save('03-ice')
    start(B)
    logo(540,87,514)
    label(exam,540,210,39,W,600)
    label(detail,540,276,45,W,700,limit=937)
    edge=tint(W,.72)
    d.rounded_rectangle(box(69,370,1011,877),radius=26*S,outline=edge,width=3*S)
    for x in [69,1011]:
        d.ellipse(box(x-24,694,x+24,742),fill=B,outline=edge,width=3*S)
        if x<540: d.rectangle(box(40,690,68,746),fill=B)
        else: d.rectangle(box(1012,690,1040,746),fill=B)
    for x in range(110,970,23): rule(x,718,x+11,718,edge)
    label(title,540,450,55,Y)
    label(offer,540,597,126,W,limit=856)
    label(aud,128,797,39,W,600,'l',436)
    button(776,797,40)
    foot(W)
    save('04-ticket')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('brief',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--preview',action='store_true',help='Allow preview fonts when Averta Std is incomplete')
    args=parser.parse_args()
    check_fonts(args.preview)
    q=json.loads(args.brief.read_text(encoding='utf-8-sig'))
    dest=args.output
    dest.mkdir(parents=True,exist_ok=True)
    render()
