"""Vector painting kit: every picture is a function of t, 0 to 1, so it can move."""
import math,subprocess,io,sys
from PIL import Image
INK='#14060A'
class Art:
    def __init__(s,w=512,h=512,t=0.0): s.w,s.h,s.t,s.defs,s.b,s.n=w,h,t,[],[],0
    def id(s): s.n+=1; return f'g{s.n}'
    def lin(s,*stops,a=90):
        i=s.id(); r=math.radians(a); x,y=math.cos(r)/2,math.sin(r)/2
        s.defs.append(f'<linearGradient id="{i}" x1="{.5-x:.3f}" y1="{.5-y:.3f}" x2="{.5+x:.3f}" y2="{.5+y:.3f}">'+s._st(stops)+'</linearGradient>'); return f'url(#{i})'
    def rad(s,*stops,cx=.5,cy=.5,r=.5):
        i=s.id(); s.defs.append(f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">'+s._st(stops)+'</radialGradient>'); return f'url(#{i})'
    def _st(s,st):
        o=''
        for k,c in enumerate(st):
            op=''
            if isinstance(c,tuple): c,a=c; op=f' stop-opacity="{a}"'
            o+=f'<stop offset="{k/max(1,len(st)-1):.3f}" stop-color="{c}"{op}/>'
        return o
    def blur(s,d):
        i=s.id(); s.defs.append(f'<filter id="{i}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{d}"/></filter>'); return f'url(#{i})'
    def clip(s,d):
        i=s.id(); s.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>'); return f'url(#{i})'
    def a(s,**k): return ''.join(f' {x.rstrip("_").replace("_","-")}="{v}"' for x,v in k.items() if v is not None)
    def path(s,d,fill='none',**k): s.b.append(f'<path d="{d}" fill="{fill}"{s.a(**k)}/>')
    def out(s,d,fill,sw=7,**k): s.path(d,fill,stroke=INK,stroke_width=sw,stroke_linejoin='round',stroke_linecap='round',**k)
    def line(s,d,c=INK,sw=5,**k): s.path(d,'none',stroke=c,stroke_width=sw,stroke_linecap='round',stroke_linejoin='round',**k)
    def ell(s,x,y,rx,ry,fill,**k): s.b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}"{s.a(**k)}/>')
    def rect(s,x,y,w,h,fill,rx=0,**k): s.b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{s.a(**k)}/>')
    def open(s,**k): s.b.append(f'<g{s.a(**k)}>')
    def close(s): s.b.append('</g>')
    def glow(s,x,y,r,c,a=.8): s.ell(x,y,r,r,s.rad((c,a),(c,a*.35),(c,0)))
    def shade(s,d,over,c='#3A0716',a=.45): s.path(over,c,clip_path=s.clip(d),opacity=a)
    def text(s,x,y,t,size,fill,**k): s.b.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="middle" font-family="DejaVu Serif" font-weight="bold"{s.a(**k)}>{t}</text>')
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{s.w}" height="{s.h}" viewBox="0 0 {s.w} {s.h}"><defs>{"".join(s.defs)}</defs>{"".join(s.b)}</svg>'
    def png(s,scale=1):
        r=subprocess.run(['rsvg-convert','-w',str(int(s.w*scale)),'-h',str(int(s.h*scale))],input=s.svg().encode(),capture_output=True)
        if r.returncode: sys.exit(r.stderr.decode()[:400])
        return Image.open(io.BytesIO(r.stdout)).convert('RGBA')
    # -- people --
    def aura(s,c,a=.55): s.glow(256,250,250,c,a)
    def eye(s,x,y,w,h,iris,side,tilt=0,lid=.25,pupil='round',white='#FFF6F0',shut=0,lash=True):
        """side -1 left, 1 right. tilt lifts the outer corner."""
        s.open(transform=f'rotate({-side*tilt} {x} {y})')
        if shut>.6:
            s.line(f'M{x-w} {y+h*.2} Q{x} {y+h*.75} {x+w} {y+h*.2}',INK,8); s.close(); return
        h=h*(1-shut); d=f'M{x-w} {y+h*.15} Q{x-w*.4} {y-h} {x+w*.35} {y-h*.9} Q{x+w} {y-h*.5} {x+w} {y+h*.1} Q{x+w*.3} {y+h} {x-w*.3} {y+h*.85} Q{x-w*.8} {y+h*.6} {x-w} {y+h*.15}Z'
        s.path(d,white); c=s.clip(d); s.open(clip_path=c)
        r=min(w,h)*.88; s.ell(x,y,r*.92,r*1.1,s.lin(INK,iris,iris,'#FFFFFF'))
        if pupil=='slit': s.ell(x,y,r*.2,r*.95,INK)
        elif pupil=='swirl':
            p=' '.join(f'{"M" if k==0 else "L"}{x+r*(k/40)*math.cos(k*.45+s.t*6.283):.1f} {y+r*(k/40)*math.sin(k*.45+s.t*6.283):.1f}' for k in range(41)); s.line(p,INK,3.5)
        else: s.ell(x,y,r*.42,r*.5,INK)
        s.rect(x-w,y-h*1.1,2*w,h*(.35+lid),'#2A0710',opacity=.5)
        s.close(); s.ell(x-r*.35,y-r*.42,r*.27,r*.3,'#FFFFFF'); s.ell(x+r*.35,y+r*.4,r*.12,r*.13,'#FFFFFF',opacity=.85)
        s.line(f'M{x-w} {y+h*.15} Q{x-w*.4} {y-h} {x+w*.35} {y-h*.9} Q{x+w} {y-h*.5} {x+w} {y+h*.1}',INK,8)
        if lash: s.line(f'M{x+side*w} {y} l{side*13} {-10} M{x+side*w*.8} {y-h*.55} l{side*12} {-12}',INK,5)
        s.close()
    def brow(s,x,y,w,side,tilt,c=INK,sw=11): s.line(f'M{x-side*w} {y+tilt} Q{x} {y-10} {x+side*w} {y-tilt*.2}',c,sw)
    def nose(s,y=300,x=256,c='#7A2C38'): s.line(f'M{x-3} {y-22} L{x-10} {y} L{x+4} {y+3}',c,4,opacity=.8)
    def blush(s,y=306,c='#FF5A78',dx=66,a=.45):
        for k in(-1,1): s.ell(256+k*dx,y,24,12,s.rad((c,a),(c,0)))
    def head(s,skin,d=None,dark=None):
        d=d or 'M168 210 Q166 110 256 108 Q346 110 344 210 Q346 290 322 336 Q296 380 256 398 Q216 380 190 336 Q166 290 168 210Z'
        s.out(d,skin); s.shade(d,'M290 90 Q300 260 262 402 L380 420 L380 90Z'); return d
    def neck(s,skin,y=360): s.out(f'M222 {y} L220 440 Q256 470 292 440 L290 {y}Z',skin); s.path(f'M222 {y+6} Q256 {y+52} 290 {y+6} L290 {y}L222 {y}Z','#3A0716',opacity=.45)
def cross(a,x,y,r,c='#E0182D',sw=5):
    k=r*.36; a.out(f'M{x-k} {y-r}H{x+k}V{y-k}H{x+r}V{y+k}H{x+k}V{y+r}H{x-k}V{y+k}H{x-r}V{y-k}H{x-k}Z',c,sw)
def blink(t): return 1.0 if t>=.75 else 0
