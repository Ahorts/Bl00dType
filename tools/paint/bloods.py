"""The people behind the blood types. O Negative is a boss, and in faces.py."""
import math
from kit import Art, INK
from faces import ALL, AURA, gaze, folds, plate, wob

def erasmus(t):
    # Records. Half of him has been rubbed out.
    a=Art(t=t); w=wob(t,5)
    plate(a,'M20 520 Q40 400 160 366 L352 366 Q472 400 492 520Z','#4A5A8C','#1C2444','#080C1C','M262 350 L262 520 L510 520 L510 350Z'); a.out('M204 368 L256 440 L308 368 L322 400 L256 492 L190 400Z',a.lin('#F4F0E4','#A8A294'),6)
    d='M158 190 Q156 74 256 70 Q356 74 354 190 L350 270 Q336 350 256 392 Q176 350 162 270Z'; plate(a,d,'#F6C8C4','#C88C90','#6A3C4C','M266 60 Q306 230 256 400 L380 400 L380 60Z')
    a.out('M150 178 Q150 50 256 46 Q362 50 362 178 Q330 120 256 122 Q182 120 150 178Z',a.lin('#FF8C9C','#C83C5C'),7); a.rect(150,132,212,24,a.lin('#5C8CFF','#2C4CB0'),4,stroke=INK,stroke_width=6)
    for k in(-1,1): a.ell(256+k*48,226,40,32,'#1A1030'); a.ell(256+k*48,226,46,38,'none',stroke='#D8A83C',stroke_width=8); gaze(a,256+k*48,228,25,k,6,'#6AA8FF')
    a.line('M242 222 H270',INK,7); a.path('M246 240 L238 290 L256 300 L270 290Z','#7A3C50',opacity=.7); a.line('M214 334 Q256 320 300 330',INK,8)
    # The rubbed-out side: strokes of paper, and crumbs coming off.
    for q in range(6): y=96+q*46; a.line(f'M{318+q%2*14} {y} L{392+w} {y-26} L{330+q%3*8} {y+18}','#EDE6D4',20,opacity=.93)
    for q in range(16): v=(t+q*.0625)%1; a.ell(350+((q*37)%90)+v*40,130+((q*61)%230)+v*70,6-3*v,4-2*v,'#FF9CAC',opacity=1-v)
    a.open(transform=f'rotate({-24+wob(t,8)} 110 440)'); a.out('M66 330 H150 V470 H66Z',a.lin('#FF9CAC','#D84C6C',a=0),7); a.rect(62,396,92,50,a.lin('#5C8CFF','#2C4CB0',a=0),4,stroke=INK,stroke_width=7); a.close(); return a

def braggadocio(t):
    # The ambulance. The siren is on his head.
    a=Art(t=t); w=wob(t,5)
    for k in(-1,1): a.path(f'M256 70 L{256+k*250} {10+40*wob(t)} L{256+k*250} {150+40*wob(t)}Z','#FF3B3B' if k<0 else '#4C8CFF',opacity=.45)
    plate(a,'M10 520 Q30 390 150 356 L362 356 Q482 390 502 520Z','#FF7A2A','#A83C0C','#3A0E04','M262 340 L262 520 L510 520 L510 340Z')
    for k in(-1,1): a.line(f'M{256+k*96} 376 L{256+k*120} 520','#F4F8C8',20); a.out(f'M{256+k*30} 356 L{256+k*120} 330 L{256+k*140} 420 L{256+k*60} 440Z',a.lin('#D84C1C','#6A1C08'),6)
    d='M156 170 Q160 90 256 88 Q352 90 356 170 L354 262 Q350 320 318 352 L280 386 Q256 396 232 386 L194 352 Q162 320 158 262Z'; plate(a,d,'#E8A06C','#A8603C','#4A2418','M266 80 Q306 230 256 400 L380 400 L380 80Z')
    a.out('M140 176 Q136 60 256 40 Q392 34 384 150 Q340 104 300 138 Q250 104 206 146 Q168 140 140 176Z',a.lin('#FFD65A','#C87A1C'),7); a.line('M196 100 Q246 62 320 70','#FFF4B8',8,opacity=.8)
    a.out('M164 196 Q256 176 348 196 L340 254 Q300 272 272 240 H240 Q212 272 172 254Z',a.lin('#3A4C8C','#0C1024'),7)
    for k in(-1,1): a.line(f'M{256+k*62-18} 244 L{256+k*62+10+w} 200','#9CC8FF',9,opacity=.85); a.glow(256+k*52,222,34,'#FF6A2A',.8)
    a.path('M248 254 L240 292 L258 300 L272 292Z','#5A2C18',opacity=.7); a.out('M196 312 Q256 330 326 296 Q318 362 256 366 Q212 362 196 312Z','#2A0408',6); a.path('M202 318 Q256 336 321 303 L316 326 Q256 352 208 334Z','#FFFFFF'); s=.5+.5*wob(t*2); a.glow(300,322,26,'#FFFFFF',.9*s)
    a.rect(216,18,80,34,a.lin('#FF4A4A','#4C8CFF',a=0),12,stroke=INK,stroke_width=7); a.glow(236 if t%.5<.25 else 276,34,54,'#FF3B3B' if t%.5<.25 else '#4C8CFF',.9); return a

def tremolo(t):
    # The night porter, under a blanket, with a torch.
    a=Art(t=t); w=4*math.sin(t*12.566); a.open(transform=f'translate({w:.1f} 0)')
    d='M60 520 Q40 260 130 130 Q190 50 256 48 Q322 50 382 130 Q472 260 452 520Z'; plate(a,d,'#7C94B8','#34486C','#0E162C','M266 40 Q330 260 270 520 L470 520 L470 40Z'); folds(a,((130,-30),(176,-24),(330,24),(386,34)),130,500,'#0A1024',.5,8)
    for q in range(5): a.line(f'M{96+q*70} {470-abs(q-2)*8} l34 -10 M{104+q*70} {492-abs(q-2)*8} l30 -9','#A8C0E0',5,opacity=.5)
    v='M160 330 Q142 196 206 140 Q232 122 256 122 Q280 122 306 140 Q370 196 352 330 Q310 380 256 382 Q202 380 160 330Z'; a.out(v,a.rad('#2A3450','#0A0E1C','#040610')); a.path('M190 372 Q180 240 214 190 H298 Q332 240 322 372 Q256 392 190 372Z','#D8C8B4',opacity=.92); a.path('M190 200 Q256 150 322 200 L322 252 Q256 214 190 252Z','#0A0E1C',opacity=.55)
    for k in(-1,1): a.ell(256+k*42,246,37,41,'#FFFFFF',stroke=INK,stroke_width=8); a.ell(256+k*42+w,250,8,10,INK); a.glow(256+k*42,246,54,'#BCE0FF',.5); a.line(f'M{256+k*16} 188 L{256+k*76} 206',INK,10)
    a.out('M214 326 '+' '.join(f'L{221+q*10} {318 if q%2 else 334}' for q in range(8))+' L300 326 L298 350 '+' '.join(f'L{291-q*10} {356 if q%2 else 342}' for q in range(8))+'Z','#FFFFFF',5)
    for k,x in((-1,176),(1,338)): y=200+((t+.5*(k>0))%1)*90; a.path(f'M{x} {y-14} Q{x+12} {y+6} {x} {y+9} Q{x-12} {y+6} {x} {y-14}Z','#8CD8FF',stroke=INK,stroke_width=3)
    a.path('M256 440 L150 210 Q256 150 362 210Z','#FFF0A8',opacity=.26); a.out('M226 430 H286 L278 520 H234Z',a.lin('#5A6072','#1C2030',a=0)); a.ell(256,430,36,15,'#FFFBE0',stroke=INK,stroke_width=6); a.glow(256,424,74,'#FFF0A8',.8)
    for k in(-1,1): [a.ell(256+k*32,454+q*17,17,10,'#D8B8A0',stroke=INK,stroke_width=5) for q in range(4)]
    a.close(); return a

def epinephraim(t):
    # The crash cart. He has never walked anywhere.
    a=Art(t=t); w=wob(t,8)
    for q in range(12): y=20+q*42; x=((t+q*.29)%1)*520; a.line(f'M{x-130:.0f} {y} H{x:.0f}','#FFE84A',7,opacity=.55)
    a.open(transform='rotate(7 256 520)')
    plate(a,'M30 520 Q50 410 160 372 L352 372 Q462 410 482 520Z','#F4F8FF','#8C9CC0','#2C3458','M262 350 L262 520 L510 520 L510 350Z'); a.out('M206 372 L256 452 L306 372Z','#D8183C',6); a.path('M240 420 L278 420 L262 452 L288 452 L240 516 L252 470 L228 470Z','#FFE22A',stroke=INK,stroke_width=5)
    pts=[(120,220),(60,150),(132,150),(84,64),(172,104),(176,12),(236,78),(290,4),(306,84),(384,30),(368,112),(452,96),(388,168),(446,214),(384,226)]
    a.out('M'+' L'.join(f'{x+(w if i%2 else 0):.0f} {y}' for i,(x,y) in enumerate(pts))+'Z',a.lin('#FFF46A','#F0541C'),8)
    d='M154 200 Q160 126 256 122 Q352 126 358 200 L350 282 Q330 352 256 398 Q182 352 162 282Z'; plate(a,d,'#F8CCA0','#C07C54','#5A2C28','M266 110 Q306 250 256 410 L380 410 L380 110Z'); a.out('M148 186 Q256 142 364 186 L360 212 Q256 172 152 212Z','#D8183C',6)
    for k in(-1,1): a.ell(256+k*50,250,43,40,'#FFFFFF',stroke=INK,stroke_width=8); r=9+3*wob(t*2); a.ell(256+k*50,250,30,30,'none',stroke='#FF9A1C',stroke_width=6); a.ell(256+k*50,250,18,18,'none',stroke='#FF3B1C',stroke_width=5); a.ell(256+k*50,250,r,r,INK); a.glow(256+k*50,250,64,'#FFE84A',.5); a.line(f'M{256+k*14} 210 L{256+k*96} 184',INK,13)
    a.out('M184 306 Q256 326 328 306 Q328 380 256 384 Q184 380 184 306Z','#3A0410',6); a.path('M190 312 Q256 332 322 312 L318 334 Q256 350 194 334Z','#FFFFFF'); [a.line(f'M{x} 318 V342',INK,3) for x in range(208,310,16)]; a.out(f'M232 368 Q250 344 290 362 L{330+w} 400 Q{310+w} 424 278 396Z','#FF5C7C',5)
    a.close(); return a

def mortimer(t):
    # The boiler room. His heart keeps the clocks right.
    a=Art(t=t); s=.5+.5*wob(t)
    def bricks(x0,y0,x1,y1,c):
        i=a.clip(c); a.open(clip_path=i)
        for r,y in enumerate(range(y0,y1,36)):
            for q,x in enumerate(range(x0-40*(r%2),x1,80)): a.rect(x+3,y+3,74,30,['#B8482C','#9C3820','#C8583A','#8C3020'][(q*3+r*5)%4],5); a.rect(x+7,y+6,64,5,'#F09070',3,opacity=.45)
        a.path(f'M266 0 Q310 260 262 520 L520 520 L520 0Z','#1A0408',opacity=.42); a.close()
    body='M0 520 V420 Q30 350 130 340 H382 Q482 350 512 420 V520Z'; a.out(body,'#3A1810',9); bricks(0,340,520,530,body)
    head='M128 96 Q130 66 160 64 H352 Q382 66 384 96 V322 Q382 356 350 358 H162 Q130 356 128 322Z'; a.out(head,'#3A1810',9); bricks(128,64,400,366,head)
    a.out('M116 92 L142 36 H370 L396 92Z',a.lin('#7A7C88','#2C2E3A'),8); a.rect(196,4,120,40,a.lin('#7A7C88','#2C2E3A'),6,stroke=INK,stroke_width=8)
    for q in range(4): v=(t+q/4)%1; a.ell(256+22*math.sin(q*2+v*4),10-v*34,20+22*v,14+12*v,'#D8C8C0',opacity=.4*(1-v))
    a.rect(150,170,212,30,'#2A100A',6)
    for k in(-1,1): a.rect(256+k*54-32,196,64,34,'#140404',6,stroke=INK,stroke_width=6); a.rect(256+k*54-24,204,48,18,a.lin('#FFE88A','#FF7A1C'),4); a.glow(256+k*54,213,58,'#FF8A2A',.7)
    a.out('M186 278 H326 V332 H186Z','#140404',8); a.rect(192,284,128,42,a.rad('#FFF0A0','#FF7A1C','#8C1C08')); [a.line(f'M{x} 280 V330','#1A1C26',9) for x in(214,242,270,298)]
    # A metronome for a heart.
    a.out('M214 512 L236 396 H276 L298 512Z',a.lin('#E8B85A','#8C5418'),7); g=(wob(t))*26; a.open(transform=f'rotate({g:.1f} 256 506)'); a.line('M256 506 V392','#F4F0E4',7); a.path('M256 448 q-22 -26 -11 -34 q9 -5 11 6 q2 -11 11 -6 q11 8 -11 34Z','#FF2A3C',stroke=INK,stroke_width=5); a.close(); a.glow(256,430,60,'#FF4A3C',.35*s); return a

def procrastina(t):
    # On her way. She has been on her way since Tuesday.
    a=Art(t=t); w=wob(t,5)
    plate(a,'M26 520 Q48 410 160 376 L352 376 Q464 410 486 520Z','#4C6A8C','#1C2C48','#080E1C','M262 350 L262 520 L510 520 L510 350Z'); a.out('M196 380 Q256 420 316 380 L330 420 Q256 470 182 420Z',a.lin('#C8D8E8','#6A84A0'),6)
    a.out(f'M126 220 Q100 60 256 50 Q412 60 386 220 Q{420+w} 330 {372+w} 430 Q350 380 350 300 L162 300 Q162 380 {140-w} 430 Q{92-w} 330 126 220Z',a.lin('#6A7CB8','#2A3464','#10142C'),8)
    for k in(-1,1): a.line(f'M{256+k*116} 200 Q{256+k*(136+w)} 310 {256+k*112} 400','#A0B4E8',6,opacity=.6)
    d='M168 190 Q170 110 256 106 Q342 110 344 190 L340 268 Q324 340 256 386 Q188 340 172 268Z'; plate(a,d,'#D8D4E8','#9890B4','#403C64','M266 100 Q306 240 256 396 L370 396 L370 100Z')
    a.out('M158 196 Q164 92 256 88 Q350 92 354 190 Q300 176 270 124 Q236 186 158 196Z',a.lin('#7C90D0','#3A4880'),6)
    # A sleep mask nobody told her about.
    a.out('M170 126 Q256 92 344 126 L346 168 Q300 184 270 158 H242 Q212 184 166 168Z',a.lin('#A47CE8','#4C2C90'),6); [a.line(f'M{256+k*46-20} 146 q20 14 40 0','#F4E8FF',5) for k in(-1,1)]
    for k in(-1,1):
        a.ell(256+k*44,238,35,24,'#4A3C6C',opacity=.7); a.path(f'M{256+k*44-32} 238 Q{256+k*44} 262 {256+k*44+32} 238Z','#FFFFFF',stroke=INK,stroke_width=5); a.ell(256+k*44,244,11,8,'#5C8CE8'); a.line(f'M{256+k*44-36} 237 H{256+k*44+36}',INK,11); a.line(f'M{256+k*44-26} 266 q26 14 52 0','#5A4C80',5)
    a.path('M248 248 L242 292 L256 300 L268 292Z','#5A5080',opacity=.7); o=10+9*(.5+.5*wob(t)); a.ell(256,334,24,o,'#2A0C20',stroke=INK,stroke_width=6); a.ell(256,334+o*.5,13,o*.35,'#D85C7C')
    # The clock she wears, running backwards, and a coffee gone cold.
    a.ell(120,440,60,60,a.rad('#FFFFFF','#D8D0C0','#8C8470'),stroke='#C89A3C',stroke_width=12); [a.line(f'M{120+44*math.cos(q*math.pi/6):.0f} {440+44*math.sin(q*math.pi/6):.0f} L{120+50*math.cos(q*math.pi/6):.0f} {440+50*math.sin(q*math.pi/6):.0f}',INK,4) for q in range(12)]; g=-t*2*math.pi; a.line(f'M120 440 L{120+38*math.sin(g):.0f} {440-38*math.cos(g):.0f}',INK,6); a.line('M120 440 L98 424','#D8183C',8)
    a.out('M352 408 H436 L426 508 H362Z',a.lin('#FFFFFF','#A8B4C8',a=0),7); a.out('M434 428 Q474 430 466 464 Q456 486 430 478','none',10); a.ell(394,408,42,11,'#3A2018',stroke=INK,stroke_width=6); a.line('M380 408 q14 -8 28 0','#C8E8FF',5); return a

def beigemoth(t):
    # Reception. There is nothing unusual about him, says the form.
    a=Art(t=t); w=wob(t,3)
    plate(a,'M-20 530 Q-20 320 110 270 H402 Q532 320 532 530Z','#C8B48C','#8C7850','#3A2E1C','M262 250 L262 530 L540 530 L540 250Z')
    for q in range(9): a.line(f'M{20+q*60} 330 V520','#5A4A2C',4,opacity=.35)
    a.out('M206 372 L256 410 L306 372 L300 400 L272 420 L284 520 H228 L240 420 L212 400Z',a.lin('#A89468','#5A4A2C'),6)
    for k in(-1,1): a.out(f'M{256+k*92} 126 Q{256+k*170} 130 {256+k*(196)} {54-w} Q{256+k*(214)} 160 {256+k*110} 186Z',a.lin('#FFF6DC','#A89468'),7)
    d='M118 210 Q112 84 256 80 Q400 84 394 210 L400 290 Q392 380 256 392 Q120 380 112 290Z'; plate(a,d,'#EAD8B0','#B8A074','#5A4828','M270 70 Q326 240 266 400 L420 400 L420 70Z')
    a.out('M130 172 Q140 66 256 66 Q372 66 382 172 Q300 108 196 128 Q156 136 130 172Z',a.lin('#9C8458','#5A4828'),6); a.line('M196 128 Q230 90 300 80','#D8C08C',5)
    for k in(-1,1): a.rect(256+k*62-46,184,92,62,'#1C140A',12,opacity=.82); a.rect(256+k*62-46,184,92,62,'none',12,stroke='#6A5834',stroke_width=9); gaze(a,256+k*62,216,25,k,1,'#FFE8A8',h=13)
    a.line('M240 208 H272','#6A5834',9); a.ell(256,284,64,34,a.lin('#D8C498','#A08858'),stroke=INK,stroke_width=7)
    for k in(-1,1): a.ell(256+k*24,284,9,12,'#3A2C18')
    v=t; a.ell(214-26*v,298+14*v,12+16*v,8+10*v,'#FFFFFF',opacity=.35*(1-v)); a.ell(298+26*v,298+14*v,12+16*v,8+10*v,'#FFFFFF',opacity=.35*(1-v))
    a.line('M196 344 H316',INK,9)
    for k in(-1,1): a.path(f'M{256+k*52-9} 344 L{256+k*52} 316 L{256+k*52+9} 344Z','#FFF6DC',stroke=INK,stroke_width=5)
    a.out('M326 420 H452 V490 H326Z',a.lin('#FFFDF4','#D8CCB0'),6); a.rect(326,420,126,20,'#B0202C'); a.text(389,474,'NORMAL',21,'#3A2E1C'); return a

PEOPLE={'b-neg':erasmus,'o-pos':braggadocio,'a-neg':tremolo,'ab-pos':epinephraim,'b-pos':mortimer,'ab-neg':procrastina,'a-pos':beigemoth}
ALL.update(PEOPLE)
AURA.update({'b-neg':'#6A9CFF','o-pos':'#FF7A2A','a-neg':'#9CD0FF','ab-pos':'#FFE84A','b-pos':'#FF6A3C','ab-neg':'#8C7CFF','a-pos':'#E8CC8C'})
