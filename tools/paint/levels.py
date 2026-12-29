"""Where each boss waits."""
from kit import *
W,H=640,320
def L(t): return Art(W,H,t)
wob=lambda t,k=1:math.sin(t*2*math.pi)*k
def room(a,top,bot,floor,line=214,far=None):
    a.rect(0,0,W,line,a.lin(top,bot)); a.rect(0,line,W,H-line,a.lin(floor,'#0A0406'))
    a.rect(0,line-6,W,6,'#0A0406',opacity=.6)
    for k in range(-9,10): a.line(f'M{320+k*34} {line} L{320+k*110} {H}','#000000',2,opacity=.28)
    for y in(236,266): a.line(f'M0 {y} H{W}','#000000',2,opacity=.22)
def vig(a):
    a.rect(0,0,W,H,a.rad(('#000000',0),('#000000',.12),('#000000',.75),r=.72)); 
def beam(a,x,y,w,h,c,o=.25): a.path(f'M{x-8} {y} L{x+8} {y} L{x+w} {y+h} L{x-w} {y+h}Z',a.lin((c,o),(c,0)))
def moon(a,x,y,r,c='#FFE9C9'): a.glow(x,y,r*3,c,.35); a.ell(x,y,r,r,a.rad('#FFFDF2',c,cx=.4,cy=.35)); a.ell(x-r*.3,y+r*.2,r*.18,r*.14,'#D9BE98',opacity=.5); a.ell(x+r*.35,y-r*.2,r*.12,r*.1,'#D9BE98',opacity=.5)
def window(a,x,y,w,h,sky='#1A2350',m=True):
    a.rect(x-6,y-6,w+12,h+12,'#1C0C10',4); a.rect(x,y,w,h,a.lin(sky,'#4A2A50'))
    if m: a.open(clip_path=a.clip(f'M{x} {y}h{w}v{h}h{-w}Z')); moon(a,x+w*.62,y+h*.35,min(w,h)*.16); a.close()
    a.rect(x+w/2-2,y,4,h,'#1C0C10'); a.rect(x,y+h/2-2,w,4,'#1C0C10')
def bed(a,x,y,s=1,sheet='#E9E2EA'):
    a.open(transform=f'translate({x} {y}) scale({s})'); a.rect(0,-46,8,82,'#8A8F9E',3,stroke=INK,stroke_width=3); a.rect(172,-26,8,62,'#8A8F9E',3,stroke=INK,stroke_width=3)
    a.rect(4,4,172,14,'#6A6F80',4,stroke=INK,stroke_width=3); a.out('M8 4 V-16 Q12 -24 40 -22 L170 -14 V6Z',a.lin(sheet,'#A79FB4'),4); a.out('M10 -18 Q12 -36 34 -36 Q54 -34 52 -18Z',a.lin('#FFFFFF','#C9C2D4'),4)
    for w in(14,162): a.ell(w,38,6,6,'#2A2430',stroke=INK,stroke_width=3)
    a.close()
def drip(a,x,y,h,c='#E0182D',t=0):
    a.line(f'M{x} {y} V{y+h} M{x-16} {y+h+4} H{x+16} M{x-12} {y} H{x+12}','#A8B0C0',4); a.out(f'M{x+2} {y+6} h22 v34 q-11 12 -22 0Z',a.lin(c,'#3A0410'),3); a.ell(x+13,y+52+t*22,2.5,4,c)
def fog(a,y,c='#B8A0C8',o=.18,t=0):
    for k in range(5): a.ell(60+k*140+wob(t+k*.3,14),y+(k%2)*12,130,22,a.rad((c,o),(c,0)))
def candle(a,x,y,h,t,p=0):
    a.rect(x-5,y-h,10,h,a.lin('#FFF3DC','#C9A878'),2,stroke=INK,stroke_width=2); s=1+wob(t+p,.18); a.glow(x,y-h-10,46*s,'#FFB347',.7); a.path(f'M{x} {y-h-24*s} Q{x+8} {y-h-8} {x} {y-h-2} Q{x-8} {y-h-8} {x} {y-h-24*s}Z','#FFE38A')
def nick(t):
    a=L(t); room(a,'#3A2A44','#6A4A5C','#4A3440'); window(a,60,34,110,120); a.path('M66 160 L166 160 L300 300 L130 300Z','#BFD0FF',opacity=.1)
    a.rect(430,0,6,190,'#8A8F9E'); a.out('M436 20 Q470 30 520 20 Q580 30 640 20 V196 Q600 186 560 196 Q500 186 436 196Z',a.lin('#4A8A80','#234A4C'),4); [a.line(f'M{x} 26 V188','#1C3A3C',3,opacity=.6) for x in range(462,640,30)]
    bed(a,190,216,1.35); beam(a,310,0,120,214,'#FFE9C9',.28); a.rect(286,0,48,10,'#FFF6DC',3); a.glow(312,160,70,'#FF2A3C',.45)
    a.out('M276 176 l54 -14 l10 34 l-54 14Z',a.lin('#FFFDF6','#D8CBB8'),4); a.line('M276 176 L312 188 L330 162',INK,3); a.ell(300,190,3+wob(t),4,'#FF2A3C'); a.ell(320,184,3+wob(t),4,'#FF2A3C'); vig(a); return a
def scab(t):
    a=L(t); room(a,'#2A1420','#6A2A28','#3A1A1C')
    for k in range(5):
        x=20+k*140; a.rect(x,20,60,194,a.lin('#2A1218','#1A0A10'),30,stroke=INK,stroke_width=4); a.glow(x+100,80,56+wob(t+k*.2,7),'#FF8A2A',.55); a.rect(x+96,84,8,30,'#4A2A1C'); a.path(f'M{x+100} {54+wob(t+k*.3,4)} Q{x+114} 76 {x+100} 86 Q{x+86} 76 {x+100} {54+wob(t+k*.3,4)}Z','#FFD65A')
    a.out('M262 300 Q250 210 290 170 Q286 120 320 112 Q354 120 350 170 Q390 210 378 300Z',a.lin('#4A4658','#14101C'),4); a.path('M298 140 H342 L338 150 H302Z','#FF6A2A'); a.glow(320,146,34,'#FF4A1C',.7); a.out('M322 112 Q340 70 384 84 Q360 92 350 122Z','#C0182E',4)
    a.line('M396 120 V300','#B9C0CC',7); a.line('M382 224 H410','#FFC83D',6); a.path('M0 300 Q320 268 640 300 V320 H0Z','#8C2A18',opacity=.5); vig(a); return a
def bruise(t):
    a=L(t); room(a,'#2C2448','#5A4478','#3A2E50')
    for x in(40,250,460): a.rect(x,44,140,170,a.lin('#4A3E70','#2C2448'),4,stroke=INK,stroke_width=4); a.rect(x+48,60,44,44,'#9AB8E0',3,opacity=.5); a.ell(x+124,136,5,5,'#C9C2D4')
    for x in(110,320,530): beam(a,x,0,90,214,'#C8B0FF',.2+.05*wob(t+x/300)); a.rect(x-30,0,60,8,'#F0E8FF',3)
    a.open(transform=f'translate({wob(t,5)} 0) rotate(-3 340 230)'); bed(a,210,226,1.5,'#B8C4E0'); a.close(); a.ell(238,214,40,40,a.rad(('#7A3CE0',.85),('#4A2AA0',.4),('#4A2AA0',0)))
    for r in(-40,0,40): a.path(f'M196 {196+r*.6} l-26 {r*.3} l22 8Z','#FFD65A')
    a.line('M430 250 q30 -10 60 0 M440 266 q26 -8 52 0','#FFFFFF',4,opacity=.3); vig(a); return a
def rat(t):
    a=L(t); room(a,'#0E2A2C','#1C4A44','#143432')
    for r in range(2):
        for c in range(5):
            x,y=40+c*114,26+r*82; is_l=(r,c)==(1,2); a.rect(x,y,98,70,a.lin('#0A1A1C','#122A2A'),4,stroke='#7A9A98',stroke_width=4)
            if is_l: a.glow(x+49,y+36,60,'#3CFFA0',.55); a.ell(x+49,y+46,24,17,'#8A8494',stroke=INK,stroke_width=3); a.ell(x+30,y+30,9,9,'#C04A74'); a.ell(x+66,y+30,9,9,'#C04A74'); a.ell(x+41,y+42,4,4+wob(t),'#3CFFA0'); a.ell(x+57,y+42,4,4+wob(t),'#3CFFA0')
            for b in range(1,7):
                if is_l: a.line(f'M{x+b*14} {y} v70','#7A9A98',3)
            if not is_l: a.path(f'M{x} {y} l-16 10 v60 l16 0Z','#4A6A68',stroke=INK,stroke_width=3)
    a.rect(30,222,580,16,a.lin('#5A7A78','#2A4442'),3,stroke=INK,stroke_width=4)
    for x,c in((80,'#3CFFA0'),(140,'#FF4A5C'),(500,'#8A5CFF'),(560,'#FFC83D')): a.glow(x,206,32,c,.5); a.out(f'M{x-8} 178 h16 v14 l12 30 h-40 l12 -30Z',a.lin('#DDF6F0',c),3,opacity=.9); a.ell(x,200-t*26,3,3,c,opacity=1-t*.7)
    a.rect(250,176,130,46,'#F2ECDC',2,stroke=INK,stroke_width=3); a.line('M260 212 L284 204 L304 208 L330 190 L352 194 L372 182','#E0182D',4); vig(a); return a
def needle(t):
    a=L(t); room(a,'#0A0814','#1A1428','#120C1C'); a.rect(360,34,130,182,'#FFF3DC',0); a.rect(360,34,130,182,a.lin('#FFE9B8','#C99A5A')); a.path('M360 216 H490 L620 320 H250Z','#FFD98A',opacity=.25)
    a.path('M360 34 L300 14 V236 L360 216Z',a.lin('#2A2038','#120C1C'),stroke=INK,stroke_width=4); a.ell(312,134,5,5,'#C9A24A')
    a.path('M388 216 Q384 150 404 128 L446 128 Q466 150 462 216Z M372 88 Q425 104 478 88 Q450 100 448 110 Q440 126 425 128 Q410 126 402 110 Q400 100 372 88Z M400 90 L404 52 Q425 44 446 52 L450 90Z','#0A0612'); a.path('M414 106 L396 146 L408 150 L430 116Z','#1A1020')
    a.line('M402 146 L392 172','#DCE8FF',3); a.glow(392,174,16+3*wob(t),'#FFFFFF',.9)
    for x in(414,436): a.glow(x,105,15+3*wob(t),'#4CFFE0',.9); a.ell(x,105,5,5,'#B8FFF4')
    for k in range(5): a.rect(30+k*50,60,36,60,a.lin('#1C1630','#0E0A18'),3,stroke='#2A2240',stroke_width=2); a.line(f'M{48+k*50} 66 v40','#4A6A8A',4,opacity=.5)
    fog(a,296,'#8A7AC0',.14,t); vig(a); return a
def systolic(t):
    a=L(t); room(a,'#2A0A18','#5A1428','#3A0C1C'); 
    for x in(60,230,400,570): a.rect(x-12,0,24,214,a.lin('#7A5A2C','#3A2410',a=0),0,stroke=INK,stroke_width=3)
    window(a,266,24,110,150,'#1A1038'); a.out('M250 10 Q262 100 236 200 H200 V10Z',a.lin('#C0182E','#4A0414'),4); a.out('M392 10 Q380 100 406 200 H440 V10Z',a.lin('#C0182E','#4A0414'),4)
    a.line('M320 0 V26','#C9A24A',4); 
    for k in range(-2,3): a.line(f'M320 26 Q{320+k*30} 50 {320+k*34} 36','#C9A24A',4); a.glow(320+k*34,28,22+wob(t+k*.2,4),'#FFD98A',.8); a.ell(320+k*34,28,4,6,'#FFF3C0')
    a.out('M100 300 V200 Q104 160 140 158 Q176 160 180 200 V300Z',a.lin('#8C1028','#3A0410'),4); a.out('M92 240 H188 V258 H92Z','#C9A24A',4); a.rect(430,238,120,10,a.lin('#8A5A2C','#4A2A10'),3,stroke=INK,stroke_width=3); a.line('M490 248 V304 M466 306 H514','#5A3418',8); a.out('M476 206 Q478 226 490 228 Q502 226 504 206Z',a.lin('#FFE4E8','#C0102A'),3); a.line('M490 228 V238','#F2E4EA',4); candle(a,530,238,26,t); candle(a,448,238,18,t,.4); vig(a); return a
def tourniquet(t):
    a=L(t); room(a,'#1C1424','#3E2A3C','#2A1C28')
    for x in(90,320,550):
        d=f'M{x-46} 196 V90 Q{x-44} 40 {x} 18 Q{x+44} 40 {x+46} 90 V196Z'; a.out(d,a.lin('#FF5A6A','#7A1A4A','#2A3A8A'),5); a.line(f'M{x} 20 V196 M{x-46} 100 H{x+46} M{x-46} 150 H{x+46} M{x-46} 100 L{x} 60 L{x+46} 100',INK,4); a.path(f'M{x-40} 200 L{x+40} 200 L{x+100} 320 L{x-10} 320Z','#FF5A8A',opacity=.09+.03*wob(t+x/600))
    a.rect(206,190,18,40,'#4A2E20',stroke=INK,stroke_width=3); a.rect(250,176,140,50,a.lin('#F2ECF2','#9A8A9C'),4,stroke=INK,stroke_width=4); a.rect(302,176,36,50,'#C0182E'); cross(a,320,200,13,'#FFFFFF',3)
    for k in range(4): candle(a,262+k*38,176,16+(k%2)*8,t,k*.25)
    for y in(250,282): a.rect(30,y,190,12,a.lin('#5A3A28','#2A1810'),2,stroke=INK,stroke_width=3); a.rect(420,y,190,12,a.lin('#5A3A28','#2A1810'),2,stroke=INK,stroke_width=3)
    a.line(f'M0 60 Q160 {110+wob(t,6)} 320 60 T640 60','#E9DCE4',7,opacity=.7); vig(a); return a
def plasma(t):
    a=L(t); room(a,'#1A1030','#3A1C40','#5A3418'); a.path('M0 214 H640 V320 H0Z',a.lin('#A8682C','#3A1C0C')); [a.line(f'M{320+k*40} 214 L{320+k*120} 320','#2A1408',2,opacity=.5) for k in range(-8,9)]
    a.out('M0 0 H640 V40 Q600 70 560 40 Q520 70 480 40 Q440 70 400 40 Q360 70 320 40 Q280 70 240 40 Q200 70 160 40 Q120 70 80 40 Q40 70 0 40Z',a.lin('#E0283C','#7A0A1C'),4)
    for s in(-1,1): x=320+s*320; a.out(f'M{x} 0 Q{x-s*110} 120 {x-s*70} 240 H{x}Z',a.lin('#D9152B','#5A0414'),4); a.line(f'M{x-s*30} 40 Q{x-s*60} 140 {x-s*36} 236','#8C0A20',5)
    beam(a,320,20,130,240,'#FFE9A8',.4); 
    for k in range(6): x=120+k*80; y=96+abs(k-2.5)*10; drip(a,x,y+wob(t+k*.17,4),130,('#E0182D','#FFC83D','#3CA8FF')[k%3],(t+k*.2)%1)
    a.rect(280,268,80,26,a.lin('#7A1A2C','#3A0814'),4,stroke=INK,stroke_width=4); a.out('M296 268 Q300 226 320 222 Q340 226 344 268Z','#0E0814',3); a.ell(320,210,13,14,'#FFE9B8',stroke=INK,stroke_width=3); a.line(f'M340 236 L{372+wob(t,8)} {206+wob(t,10)}','#0E0814',8); a.line(f'M{372+wob(t,8)} {206+wob(t,10)} l20 -18','#FFFDF0',4)
    for k in range(5): a.text(130+k*96,90-((t+k*.2)%1)*36,'♪♫♩♬♪'[k],26,'#FFE38A',opacity=.9-((t+k*.2)%1)*.7)
    vig(a); return a
def twins(t):
    a=L(t); room(a,'#3A2050','#7A4A7C','#5A3A54')
    for k in range(9): a.path(f'M{k*76+20} 40 l6 14 l15 2 l-11 10 l3 15 l-13 -7 l-13 7 l3 -15 l-11 -10 l15 -2Z','#FFC8E0',opacity=.16)
    window(a,262,26,116,104,'#141A48'); a.line('M320 0 V20','#C9C2D4',3); 
    for k in range(5): x=230+k*45+wob(t+k*.1,7); a.line(f'M320 20 L{x} {44+k%2*12}','#C9C2D4',2); a.glow(x,54+k%2*12,16,'#FF6A8A',.5); a.path(f'M{x} {44+k%2*12} q11 18 0 22 q-11 -4 0 -22Z','#E0182D',stroke=INK,stroke_width=2)
    for x,c in((70,'#FFC83D'),(400,'#E0182D')):
        a.rect(x,150,170,86,'#14060A',6,opacity=.7); [a.rect(x+6+b*20,140,8,96,a.lin('#FFFFFF','#B8A0B4'),3,stroke=INK,stroke_width=2) for b in range(9)]; a.rect(x-6,132,182,12,c,5,stroke=INK,stroke_width=4); a.rect(x-6,226,182,16,c,5,stroke=INK,stroke_width=4)
        for e in(66,94): a.glow(x+e+4,186,11,c,.8); a.ell(x+e+4,186,4,6*(1-blink(t))+.5,'#FFFFFF')
    a.ell(320,284,26,26,'#3CA8FF',stroke=INK,stroke_width=4); a.path('M296 276 Q320 262 344 276 L342 292 Q320 280 298 292Z','#FFFFFF'); a.rect(210,268,34,34,'#FFC83D',4,stroke=INK,stroke_width=4); a.text(227,294,'O',24,'#5A0414'); vig(a); return a
def haemoglobin(t):
    a=L(t); room(a,'#5A2418','#B0603A','#5A2C20'); 
    for r in range(4):
        for c in range(17): a.rect(c*40-(r%2)*20,130+r*22,38,20,'#D98A5A',2,opacity=.35)
    a.rect(30,30,250,12,'#5A3018',3,stroke=INK,stroke_width=3); a.rect(370,30,240,12,'#5A3018',3,stroke=INK,stroke_width=3)
    for x,c in((60,'#E0182D'),(104,'#FFC83D'),(150,'#C0182E'),(200,'#E9DCC8'),(246,'#8C0A20'),(400,'#FFC83D'),(450,'#E0182D'),(500,'#E9DCC8'),(556,'#C0182E')): a.rect(x-14,0,28,30,a.lin(c,'#3A0A10'),5,stroke=INK,stroke_width=3)
    a.rect(190,176,260,144,a.lin('#3A3444','#14101C'),8,stroke=INK,stroke_width=5); a.rect(220,216,200,76,a.lin('#FF9A3C','#A3200C'),6,stroke=INK,stroke_width=4); a.glow(320,256,130+8*wob(t),'#FF8A2A',.45)
    a.out('M218 104 H422 L410 176 H230Z',a.lin('#C9D0DC','#5A6478'),5); a.ell(320,104,104,18,a.lin('#FF3B4C','#8C0A20'),stroke=INK,stroke_width=5)
    for k in range(5): p=(t+k*.21)%1; a.ell(250+k*36,104-p*5,8*(1-p*.4),5,'#FF8A8A',stroke=INK,stroke_width=2)
    for k in range(4): p=(t+k*.25)%1; a.line(f'M{260+k*40} {88-p*30} q14 -16 0 -32 q-14 -16 0 -32','#FFFFFF',7,opacity=.35*(1-p))
    for x in(80,540): a.out(f'M{x-34} 240 H{x+34} L{x+24} 268 H{x-24}Z',a.lin('#FFFFFF','#C9B8B0'),4); a.ell(x,240,34,8,'#E0182D',stroke=INK,stroke_width=3)
    vig(a); return a
def aorta(t):
    a=L(t); room(a,'#2A0810','#6A1420','#4A0C18'); p=1+wob(t,.06)
    for k,(x,w) in enumerate(((40,34),(120,26),(200,40),(440,40),(520,26),(600,34))): a.path(f'M{x} 0 Q{x+(20 if x<320 else -20)} 110 {320+(x-320)*.38} 190',stroke=INK,stroke_width=w*p+8); a.path(f'M{x} 0 Q{x+(20 if x<320 else -20)} 110 {320+(x-320)*.38} 190',stroke=('#C0182E','#3A4AA0')[k%2],stroke_width=w*p); a.path(f'M{x-6} 0 Q{x+(14 if x<320 else -26)} 110 {312+(x-320)*.38} 190',stroke='#FF8A8A' if k%2==0 else '#8A9AE0',stroke_width=5,opacity=.6)
    a.path('M230 320 L270 226 H370 L410 320Z',a.lin('#E0182D','#6A0414')); a.line('M230 320 L270 226 M410 320 L370 226','#FFC83D',5)
    a.rect(230,214,180,14,'#8A5A1C',3,stroke=INK,stroke_width=4); a.out('M262 214 V90 L280 60 L300 82 L320 44 L340 82 L360 60 L378 90 V214Z',a.lin('#FFE38A','#A8741C'),5); a.rect(280,104,80,84,a.lin('#C0182E','#5A0414'),10,stroke=INK,stroke_width=4); a.rect(252,150,24,64,'#D89A1C',5,stroke=INK,stroke_width=4); a.rect(364,150,24,64,'#D89A1C',5,stroke=INK,stroke_width=4); a.glow(320,130,90*p,'#FF3B4C',.5); a.path('M320 168 Q284 140 300 120 Q314 110 320 126 Q326 110 340 120 Q356 140 320 168Z','#FF3B4C',stroke=INK,stroke_width=4)
    for x in(130,510): a.rect(x-12,238,24,60,a.lin('#D89A1C','#6A4410'),4,stroke=INK,stroke_width=4); a.out(f'M{x-26} 226 H{x+26} L{x+16} 244 H{x-16}Z','#FFC83D',4); a.glow(x,210,50+5*wob(t+x/300),'#FF8A2A',.7); a.path(f'M{x} {186+wob(t,4)} Q{x+18} 214 {x} 228 Q{x-18} 214 {x} {186+wob(t,4)}Z','#FFD65A')
    vig(a); return a
def bypass(t):
    a=L(t); room(a,'#3A1C08','#8A4A14','#3A2010'); a.rect(0,0,W,H,'#FF8A1C',opacity=.12+.06*wob(t))
    a.line('M320 0 V40','#5A6478',8); a.ell(320,54,110,24,a.lin('#DCE4F0','#5A6478'),stroke=INK,stroke_width=5)
    for k in range(5): a.ell(248+k*36,60,14,9,'#FFF3C0'); a.glow(248+k*36,62,30,'#FFD98A',.6)
    a.path('M220 64 H420 L520 270 H120Z',a.lin(('#FFE9B0',.38),('#FFE9B0',.02))); a.rect(180,212,280,18,a.lin('#3CC49A','#0E5A50'),5,stroke=INK,stroke_width=4); a.out('M196 212 Q210 176 260 184 Q330 168 380 186 Q430 184 444 212Z',a.lin('#4AD0A8','#17705E'),4); a.rect(306,230,28,54,'#5A6478',stroke=INK,stroke_width=4); a.rect(264,284,112,10,'#5A6478',4,stroke=INK,stroke_width=4)
    a.rect(500,110,92,70,'#0A1410',6,stroke='#8A93A8',stroke_width=5); a.line(f'M508 148 h22 l8 {-24+8*wob(t)} l12 44 l10 -20 h26','#7CFFB2',4); a.line('M546 180 V290 M524 292 H568','#5A6478',6)
    a.rect(50,196,96,10,'#A8B0C0',3,stroke=INK,stroke_width=3); a.line('M62 206 V290 M134 206 V290','#5A6478',5); [a.line(f'M{64+k*16} 192 l8 -26','#F0F6FF',4) for k in range(5)]
    s=1 if t<.5 else .35; a.ell(60,40,24,16,'#5A1408',stroke=INK,stroke_width=4); a.glow(60,40,90,'#FF4A1C',.8*s); vig(a); return a
def defibrillator(t):
    a=L(t); z=t>=.5; room(a,'#101C30','#24405A','#1A2A3C')
    for x in(60,200,440,580): a.rect(x-36,20,72,130,a.lin('#1C3048','#142236'),4,stroke=INK,stroke_width=3)
    beam(a,320,0,170,280,'#BFE0FF',.3); a.rect(270,0,100,10,'#F0F8FF',3)
    a.out('M250 90 H390 V250 H250Z',a.lin('#FFD65A','#B8741C'),5); a.rect(266,104,108,66,'#06140F',6,stroke=INK,stroke_width=4); a.line('M274 140 h20 l10 -24 l14 44 l10 -20 h38' if z else 'M274 140 h92','#7CFFB2',4); a.rect(272,184,96,16,INK,4)
    for k in range(5): a.rect(276+k*18,187,14,10,'#FF3B3B' if z or k<t*9 else '#4A1420',2)
    a.ell(290,226,13,13,'#E0182D',stroke=INK,stroke_width=4); a.ell(350,226,13,13,'#3CA8FF',stroke=INK,stroke_width=4)
    for x in(268,372): a.ell(x,262,12,12,'#2A2430',stroke=INK,stroke_width=4)
    for s in(-1,1):
        x=320+s*150; a.line(f'M{320+s*70} 200 Q{320+s*110} 260 {x} 196','#14101C',9); a.rect(x-24,150,48,40,a.lin('#8A8494','#3A3444'),8,stroke=INK,stroke_width=4); a.rect(x-28,188,56,12,'#E0182D',4,stroke=INK,stroke_width=3)
        if z: a.glow(x,206,80,'#5AC8FF',.9); a.line(f'M{x} 204 l{-14*s} 22 l{18*s} 4 l{-12*s} 30 l{20*s} 2 l{-10*s} 34','#E8FAFF',5)
    a.path('M120 300 Q160 276 220 290 Q280 280 300 300Z','#0A1018',opacity=.8); vig(a); return a
def leucocyte(t):
    a=L(t); room(a,'#241848','#5A3C8C','#3A2468')
    for x in(50,150,490,590): a.rect(x-16,10,32,204,a.lin('#EDE6FF','#8A74C0',a=0),6,stroke=INK,stroke_width=4); a.rect(x-24,4,48,14,'#FFC83D',4,stroke=INK,stroke_width=3)
    a.path('M270 214 H370 L440 320 H200Z',a.lin('#9A4CFF','#3A1470')); a.out('M276 214 V70 Q320 20 364 70 V214Z',a.lin('#C9A8FF','#5A2CA0'),5); a.rect(294,96,52,90,'#2C1060',24,stroke=INK,stroke_width=4); a.glow(320,110,80,'#E0C8FF',.45); a.path('M296 60 l6 -26 l10 14 l8 -24 l8 24 l10 -14 l6 26Z','#FFC83D',stroke=INK,stroke_width=3)
    for r in range(3):
        for k in range(7):
            for s in(-1,1):
                x=320+s*(86+r*26+k*40); y=226+r*30+wob(t+k*.13+r*.2,4)
                if 0<x<640: a.ell(x,y,17+r*2,16+r*2,a.rad('#FFFFFF','#E6DCFF','#9A84D0',cx=.4,cy=.35),stroke=INK,stroke_width=3); a.ell(x-5,y-2,2.6,3.4,INK); a.ell(x+6,y-2,2.6,3.4,INK)
    vig(a); return a
def nosferatype(t):
    a=L(t); room(a,'#07050E','#16102A','#0C0816')
    for x in(60,210,430,560): a.rect(x-34,30,68,120,'#020104',2,stroke='#2A2240',stroke_width=5); a.line(f'M{x} 30 V150 M{x-34} 90 H{x+34}','#1C1630',4); a.line(f'M{x-20} 150 q3 14 0 {20+x%3*8}','#020104',5)
    a.glow(320,176,150+8*wob(t),'#7CFFB2',.35); a.rect(200,232,240,14,a.lin('#3A2A3C','#1A101C'),3,stroke=INK,stroke_width=4); a.rect(216,246,12,70,'#1A101C'); a.rect(412,246,12,70,'#1A101C')
    a.rect(274,150,92,66,'#0A1410',6,stroke='#5A5470',stroke_width=5); a.rect(282,158,76,50,a.lin('#2A8A5C','#0E3A2A')); [a.line(f'M288 {166+k*8} h{(52,38,60,24,44)[k]}','#7CFFB2',3,opacity=.9 if k<=t*5 else .15) for k in range(5)]; a.rect(306,216,28,16,'#3A3450')
    a.path('M326 300 Q320 210 350 190 Q346 140 372 128 Q398 140 394 190 Q440 214 440 300Z','#05030A'); a.path('M354 156 L330 126 L352 178Z M392 156 L418 126 L394 178Z','#05030A',stroke='#2A3A34',stroke_width=2); a.line(f'M352 226 Q320 236 {306+wob(t*2,5)} 228','#05030A',12)
    for k in range(3): a.path(f'M{90+k*200+t*20} {50+k*14} q8 -10 14 0 q6 -10 14 0 q-8 0 -14 8 q-6 -8 -14 -8Z','#2A2240')
    fog(a,300,'#5A4A9A',.16,t); vig(a); return a
def donor(t):
    a=L(t); room(a,'#1C0408','#5A0A18','#2A0408')
    for r in range(3):
        y=66+r*62; a.rect(20,y,600,8,a.lin('#8A93A8','#3A4054'),2,stroke=INK,stroke_width=3)
        for k in range(12):
            x=34+k*49
            if r==0 and k in(5,6): continue
            a.out(f'M{x} {y-40} h32 v28 q-16 14 -32 0Z',a.lin(('#C0182E','#8C0A20','#A30A20')[(k+r)%3],'#3A0410'),3); a.rect(x+6,y-32,20,11,'#F2E4E4',1); a.line(f'M{x+16} {y-8} v6','#7A0414',3)
    g=1+wob(t,.12); a.glow(320,36,130*g,'#FFC83D',.5); a.glow(320,36,76*g,'#FF2A3C',.9); a.out('M296 6 h48 v40 q-24 20 -48 0Z',a.lin('#FF4A5C','#C0102A'),4); a.rect(302,14,36,18,'#FFFDF6',2); a.text(320,29,'O−',15,'#C0102A')
    for k in range(12): q=k*math.pi/6+t*.5; a.line(f'M{320+58*math.cos(q):.0f} {36+46*math.sin(q):.0f} L{320+76*math.cos(q):.0f} {36+60*math.sin(q):.0f}','#FFD65A',3,opacity=.8)
    a.path('M296 72 H344 L400 320 H240Z',a.lin(('#FF6A5A',.4),('#FF6A5A',.02))); a.path(f'M0 {290+wob(t,3)} Q160 {276-wob(t,4)} 320 {290+wob(t,3)} T640 {288} V320 H0Z',a.lin('#C0102A','#4A0410')); a.line(f'M40 {298} q60 -8 120 0 M400 {302} q70 -8 140 0','#FF6A6A',3,opacity=.6); fog(a,270,'#FF4A5C',.14,t); vig(a); return a
LEVELS=dict(nick=nick,scab=scab,bruise=bruise,rat=rat,needle=needle,systolic=systolic,tourniquet=tourniquet,plasma=plasma,twins=twins,haemoglobin=haemoglobin,aorta=aorta,bypass=bypass,defibrillator=defibrillator,leucocyte=leucocyte,nosferatype=nosferatype,donor=donor)
