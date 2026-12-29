"""The cast, painted: every picture is the program's own, drawn from shapes."""
from kit import *
SK=lambda a,*c:a.lin(*(c or('#FFE4D2','#F2B59F')))
PALE=('#FFF6F0','#D9BFC4'); wob=lambda t,k=1:math.sin(t*2*math.pi)*k
def coat(a,l,d,collar=None):
    a.out('M40 520 Q50 430 150 402 L220 384 L256 440 L292 384 L362 402 Q462 430 472 520Z',a.lin(l,d))
def clot(t):
    a=Art(t=t); coat(a,'#FFFFFF','#C9BCC4')
    a.out('M222 384 L256 520 L290 384Z',a.lin('#5A0C1C','#2C0610')); a.out('M244 404 L268 404 L280 500 L256 520 L232 500Z','#D9152B',5)
    for k in(-1,1): a.out(f'M{256-k*34} 380 L{256-k*96} 414 L{256-k*70} 520 L{256-k*30} 520Z',a.lin('#FFFFFF','#DCD0D6'),6)
    d='M150 250 Q128 210 156 178 Q132 130 184 118 Q190 66 244 88 Q280 50 318 92 Q372 92 366 146 Q404 178 372 222 Q392 272 356 300 Q344 372 256 392 Q168 380 158 304 Q136 280 150 250Z'
    a.out(d,a.rad('#FF7A72','#E8203A','#8C0A20',cx=.35,cy=.28,r=.8)); a.shade(d,'M300 60 Q330 260 250 400 L420 420 L420 60Z','#4A0014',.5)
    for x,y,r in((196,140,20),(300,112,15),(338,268,12),(176,300,10)): a.ell(x,y,r,r*.7,'#FFB3A8',opacity=.55)
    a.brow(204,192,32,-1,-14,sw=13); a.brow(314,192,32,1,-14,sw=13)
    for x in(204,310):
        a.out(f'M{x-44} 214 H{x+44} L{x+36} 268 Q{x} 284 {x-36} 268Z',a.lin('#2A0A14','#14060A'),8)
        g=(t*1.6-.3)*88; c=a.clip(f'M{x-40} 218 H{x+40} L{x+33} 265 Q{x} 279 {x-33} 265Z'); a.path(f'M{x-44+g} 284 l26 -72 h20 l-26 72Z','#FFFFFF',clip_path=c,opacity=.85)
    a.line('M246 226 Q257 216 268 226',INK,8); a.line('M160 226 L142 218 M354 226 L374 216',INK,8)
    a.out('M196 316 Q258 344 324 310 Q312 366 256 366 Q208 364 196 316Z','#4A0010',6); a.path('M203 322 Q258 347 318 316 L313 334 Q258 358 210 336Z','#FFF6F0'); return a
def embolus(t):
    a=Art(t=t); a.out('M30 520 Q60 410 170 380 L342 380 Q452 410 482 520Z',a.lin('#6B3AC2','#2A1060'))
    for x,y in((92,470),(420,460),(380,500),(130,510)): a.text(x,y,'★',26,'#FFD65A',opacity=.6+.4*abs(wob(t+x/100)))
    d=a.head(SK(a)); 
    a.out('M150 268 Q96 300 116 372 Q104 440 164 470 Q190 520 256 524 Q322 520 348 470 Q408 440 396 372 Q416 300 362 268 Q340 320 256 316 Q172 320 150 268Z',a.lin('#FFFFFF','#CFC4DA'))
    for x in(170,206,256,306,342): a.line(f'M{x} 350 Q{x+wob(t,6)-6} 420 {x+4} 486','#B3A6C4',5)
    a.out('M196 306 Q228 290 256 306 Q284 290 316 306 Q300 330 256 322 Q212 330 196 306Z','#FFFFFF',5); a.nose(294)
    a.path('M160 206 Q256 178 352 206 L346 296 Q256 316 166 296Z','#1A0A38',opacity=.82); gaze(a,208,246,29,-1,8,'#B07CFF'); gaze(a,304,246,29,1,8,'#B07CFF')
    a.ell(304,242,42,42,'none',stroke='#FFC83D',stroke_width=8); a.line('M344 256 Q366 320 350 392','#FFC83D',4)
    for k in(-1,1): a.out(f'M{256+k*14} 206 Q{256+k*50} 178 {256+k*96} 200 Q{256+k*60} 200 {256+k*18} 222Z','#FFFFFF',5)
    a.out('M130 186 Q190 60 288 14 Q270 60 330 96 Q372 140 384 186 Q256 150 130 186Z',a.lin('#9A62F0','#3C1880')); a.out('M116 186 Q256 142 396 186 L392 214 Q256 172 120 214Z',a.lin('#FFE38A','#D89A1C'))
    a.glow(256,180,44+8*wob(t),'#FF3B5C',.9); a.out('M256 158 L276 180 L256 204 L236 180Z','#FF2A48',5); return a
def nick(t):
    a=Art(t=t); a.open(transform=f'rotate({-9+wob(t,2)} 256 260)')
    d='M88 140 L424 140 L432 398 L80 398Z'; a.out(d,a.lin('#FFFDF6','#D8CBB8')); a.shade(d,'M330 120 L250 420 L450 420 L450 120Z','#8A6A58',.35)
    a.line('M84 396 L226 286 M428 396 L286 286','#B7A58F',5); a.out('M88 140 L256 268 L424 140 Q256 96 88 140Z',a.lin('#FFF3D0','#D9B978'))
    a.glow(256,228,40,'#FF2A3C',.5); a.out('M232 214 Q256 196 280 214 Q292 246 256 262 Q220 246 232 214Z',a.rad('#FF6A6A','#B00C22'),5)
    a.path('M118 250 L214 280 Q196 322 156 316 Q122 300 118 250Z',INK); a.path('M394 250 L298 280 Q316 322 356 316 Q390 300 394 250Z',INK)
    for x in(168,344): a.ell(x+wob(t,6),290,15,18,'#FF2A3C'); a.ell(x-4+wob(t,6),283,5,6,'#FFFFFF')
    a.out('M150 336 Q256 372 372 326 Q352 410 254 408 Q170 400 150 336Z','#5A0012',7)
    for k in range(8): x=170+k*25; y=346+10*math.sin((x-150)/222*3.14); a.path(f'M{x} {y} l24 0 l-12 {24 if k%2 else 16}Z','#FFFFFF')
    a.close(); y=430+t*70; a.path('M250 402 Q246 440 256 452 Q266 440 262 402Z','#E0182D'); a.path(f'M256 {y-22} Q272 {y+4} 256 {y+10} Q240 {y+4} 256 {y-22}Z','#E0182D',opacity=1-t*.8)
    a.line('M414 116 l24 -30 M438 140 l36 -14 M392 100 l8 -36','#BFE8FF',7); return a
def scab(t):
    a=Art(t=t); w=wob(t,8)
    a.out(f'M262 90 Q300 10 {410+w} 34 Q{470+w} 70 {450+w} 190 Q{420+w} 130 370 130 Q320 120 262 130Z',a.lin('#FF4A3C','#8C0A20'))
    a.out('M20 520 Q30 410 150 388 L362 388 Q482 410 492 520Z',a.lin('#A3A9B8','#3B3F52'))
    for k in(-1,1): a.out(f'M{256+k*110} 392 Q{256+k*236} 380 {256+k*236} 486 Q{256+k*170} 520 {256+k*104} 480Z',a.lin('#D6DCE8','#555B70')); a.ell(256+k*172,440,26,24,'#8A4A22',stroke=INK,stroke_width=5)
    d='M146 230 Q138 84 256 72 Q374 84 366 230 L356 356 Q306 420 256 432 Q206 420 156 356Z'; a.out(d,a.lin('#E6EAF2','#7A8096','#4A4F64')); a.shade(d,'M280 60 Q300 260 256 440 L400 440 L400 60Z','#14102A',.5)
    a.out('M242 72 H270 L266 220 H246Z',a.lin('#FFC27A','#A3541C'),5); a.path('M158 224 Q256 190 354 224 L346 282 Q256 256 166 282Z',INK,stroke=INK,stroke_width=8)
    for k in(-1,1): a.glow(256+k*50,248,40+6*wob(t),'#FF4A1C',.9); a.path(f'M{256+k*20} 256 L{256+k*76} 234 L{256+k*72} 256 Q{256+k*44} 266 {256+k*20} 256Z','#FFD65A')
    for x in(200,228,256,284,312): a.line(f'M{x} 306 L{256+(x-256)*.8} 380',INK,8)
    for x,y,r in((180,150,16),(330,170,20),(322,330,14),(190,330,11),(214,110,9)): a.out(f'M{x-r} {y} Q{x-r*.6} {y-r} {x} {y-r*.8} Q{x+r} {y-r*.5} {x+r} {y+r*.2} Q{x+r*.4} {y+r} {x-r*.3} {y+r*.8}Z','#9C3C18',4)
    return a
def gaze(a,x,y,w,side,tilt,c,h=17,hot='#FFFFFF'):
    """An eye that is only light: a wedge, a hot middle and a glow. side -1 left, 1 right."""
    a.glow(x,y,w*1.9+5*wob(a.t),c,.95)
    d=f'M{x-side*w} {y+tilt*.75} Q{x-side*w*.2} {y-h*.55} {x+side*w} {y-tilt} Q{x+side*w*.75} {y+h*.5} {x} {y+h*.75} Q{x-side*w*.6} {y+h*.8} {x-side*w} {y+tilt*.75}Z'
    a.path(d,c); a.ell(x+side*2,y+h*.1,w*.4,h*.36,hot,opacity=.95)
def folds(a,xs,y0,y1,c='#000000',o=.35,w=7):
    for x,dx in xs: a.line(f'M{x} {y0} Q{x+dx*.3} {(y0+y1)/2} {x+dx} {y1}',c,w,opacity=o)
def plate(a,d,l,m,k,over=None,sw=7):
    a.out(d,a.lin(l,m,k),sw)
    if over: a.shade(d,over,'#08040E',.55)
def bruise(t):
    a=Art(t=t); w=wob(t,5)
    plate(a,'M-20 520 Q-30 330 90 270 Q160 236 256 240 Q352 236 422 270 Q542 330 532 520Z','#6A4AA8','#3A2470','#180C34','M270 200 Q300 380 262 520 L560 520 L560 200Z')
    a.path('M40 330 Q90 286 150 292 Q100 330 70 400 Q40 380 40 330Z','#2A6AC8',opacity=.5); a.path('M400 300 Q470 320 470 390 Q420 360 400 300Z','#8AA43A',opacity=.4)
    a.line('M256 330 V440 M170 372 Q220 402 252 384 M342 372 Q292 402 260 384','#14081E',7,opacity=.8)
    d='M168 176 Q166 70 256 66 Q346 70 344 176 L350 250 Q330 320 256 330 Q182 320 162 250Z'
    plate(a,d,'#9A78E0','#5A3AA4','#2A1658','M276 60 Q300 200 262 340 L380 340 L380 60Z')
    a.path('M168 236 Q210 226 214 262 Q196 292 172 276Z','#7A9A3A',opacity=.55)
    a.out('M156 130 Q256 78 356 130 L354 172 Q256 126 158 172Z',a.lin('#FF3B4C','#7A0818')); a.out(f'M350 134 Q{410+w} 84 {462+w} 96 Q{426+w} 128 {470+w} 176 Q{410+w} 176 350 164Z','#C8142A')
    a.out('M172 186 Q214 176 248 206 L244 226 Q206 206 176 214Z','#2A1450',5); a.out('M340 186 Q298 176 264 206 L268 226 Q306 206 336 214Z','#2A1450',5)
    gaze(a,212,222,28,-1,8,'#FFC22E'); a.ell(306,226,36,25,a.rad('#1A2A8C','#241468','#120A34'),stroke=INK,stroke_width=5); a.line('M276 230 Q306 242 336 226','#050208',7); a.line('M286 232 Q304 239 318 233','#FFC22E',4)
    a.out('M236 236 Q256 222 276 236 L288 262 Q256 282 224 262Z',a.lin('#7A58C8','#3A2070'),6)
    a.out('M196 288 Q256 270 316 288 L308 312 Q256 298 204 312Z','#12040A',5)
    for x in(214,236,262,284): a.out(f'M{x-8} 284 h17 l-2 19 h-13Z','#F6E8C8',3)
    for k in(-1,1):
        x=256+k*152; y=420+k*w; a.out(f'M{x-k*20} {y+20} L{x+k*62} {y+30} L{x+k*70} 540 L{x-k*30} 540Z',a.lin('#E8DCC8','#8A7A68'))
        for q in range(3): a.line(f'M{x-k*22} {y+58+q*22} L{x+k*64} {y+48+q*22}','#5A4A3A',4)
        g=f'M{x-78} {y+6} Q{x-88} {y-92} {x} {y-98} Q{x+88} {y-92} {x+80} {y+6} Q{x+66} {y+48} {x} {y+50} Q{x-66} {y+48} {x-78} {y+6}Z'
        a.out(g,a.rad('#FF6A6A','#C8142A','#4A0410',cx=.35,cy=.25,r=.85),8); a.path(f'M{x-50} {y-52} Q{x-26} {y-84} {x+14} {y-80} Q{x-22} {y-66} {x-36} {y-34}Z','#FFC8C0',opacity=.8)
        a.line(f'M{x-k*66} {y-10} Q{x-k*26} {y-22} {x-k*22} {y+38}',INK,8); a.line(f'M{x-60} {y+26} Q{x} {y+40} {x+60} {y+26}','#FFD65A',5)
    return a
def needle(t):
    a=Art(t=t); w=wob(t,4)
    plate(a,'M10 520 Q30 400 140 366 L372 366 Q482 400 502 520Z','#3C3A4C','#1C1A28','#0A080E','M270 340 L262 520 L520 520 L520 340Z')
    for k in(-1,1):
        for q in range(5): x=256+k*(92+q*34); a.out(f'M{x} {372+q*13} Q{x+k*34} {382+q*12} {x+k*30} {444+q*14} Q{x+k*4} {432+q*10} {x-k*8} {396+q*12}Z',a.lin('#4A485E','#15131E'),5)
    a.out('M150 380 Q256 330 362 380 L346 452 Q256 408 166 452Z',a.lin('#5A2A34','#1E0A10'))
    for q,x in enumerate((188,222,290,324)): a.rect(x-9,404-(6 if q in(1,2) else 0),18,72,a.lin('#D8F4FF','#7AB0C8'),6,stroke=INK,stroke_width=5); a.rect(x-5,434,10,38,('#FF2A48','#7CFFB2','#FFC22E','#B45CFF')[q],3)
    d='M160 180 Q160 104 256 100 Q352 104 352 180 Q356 290 320 340 Q288 376 256 380 Q224 376 192 340 Q156 290 160 180Z'
    plate(a,d,'#6A5A50','#3A2E2C','#160E10','M270 90 Q300 240 262 390 L380 390 L380 90Z')
    for x,y in((180,190),(178,232),(188,280),(204,322),(332,190),(334,232),(324,280),(308,322)): a.ell(x,y,4,4,'#C8A878')
    # The beak is a syringe.
    a.open(transform=f'rotate({24+w*.6} 256 270)')
    a.out('M224 246 Q256 230 288 246 L280 398 L232 398Z',a.lin('#F0FBFF','#9ACCE0',a=0),7,opacity=.96); f=292+wob(t,8); a.path(f'M229 {f} Q256 {f+7} 284 {f} L278 393 H234Z','#E0142C'); a.path(f'M229 {f} Q256 {f+7} 284 {f} L283 {f+14} Q256 {f+20} 230 {f+14}Z','#FF6A6A')
    for q in range(6): a.line(f'M{268-q*.6} {262+q*22} h12',INK,4)
    a.line('M240 254 L244 384','#FFFFFF',7,opacity=.8); a.out('M236 398 H276 L268 420 H244Z',a.lin('#C9D0DC','#5A6072'),5); a.path('M251 420 H261 L256 506Z','#F2F8FF',stroke=INK,stroke_width=4); a.glow(256,504,24,'#FFFFFF',.95)
    a.close()
    for k in(-1,1):
        x=256+k*50; a.ell(x,218,42,42,a.lin('#D8A850','#6A4414'),stroke=INK,stroke_width=7); a.ell(x,218,29,29,'#0A0A12',stroke=INK,stroke_width=5); a.glow(x,218,46+5*wob(t),'#4CFFE0',.9); a.ell(x,218,20,20,a.rad('#FFFFFF','#5CFFE4','#0A8C88')); a.line(f'M{x-20} 204 Q{x-10} 192 {x+4} 192','#FFFFFF',5)
    a.out('M20 156 Q100 176 160 146 L352 146 Q412 176 492 156 Q440 206 256 202 Q72 206 20 156Z',a.lin('#34303E','#0C0A12')); a.out('M156 152 Q162 30 196 20 Q256 40 316 20 Q350 30 356 152 Q256 184 156 152Z',a.lin('#4A4658','#1A1824','#0C0A12')); a.path('M158 122 Q256 156 354 122 L356 150 Q256 182 156 150Z','#B0142A',stroke=INK,stroke_width=5); a.out('M232 124 H280 V170 H232Z',a.lin('#FFE38A','#A8741C'),5); a.rect(243,136,26,22,'#2A0A10')
    return a
def tourniquet(t):
    a=Art(t=t); w=wob(t,7)
    for k,(x0,y0,x1,y1,x2,y2) in enumerate(((120,300,20,250,14,110),(392,300,490,240,496,90),(110,380,-10,400,30,240),(402,380,520,390,476,250))):
        s=(1 if k%2 else -1)*w; a.line(f'M{x0} {y0} Q{x1+s} {y1} {x2-s} {y2}',INK,34); a.line(f'M{x0} {y0} Q{x1+s} {y1} {x2-s} {y2}','#B8122A',22); a.line(f'M{x0} {y0-5} Q{x1+s} {y1-5} {x2-s} {y2}','#FF5A6A',6)
        a.rect(x2-s-16,y2-14,32,28,'#D8A83C',4,stroke=INK,stroke_width=6); a.rect(x2-s-6,y2-5,12,11,INK)
    plate(a,'M30 520 Q40 420 140 370 L372 370 Q472 420 482 520Z','#5A1424','#2C0812','#0E0206','M262 350 L262 520 L500 520 L500 350Z')
    d='M112 402 Q96 180 176 86 Q216 34 256 14 Q296 34 336 86 Q416 180 400 402 Q330 440 256 444 Q182 440 112 402Z'
    plate(a,d,'#8C1C30','#4A0A18','#1C0408','M262 0 Q300 240 262 460 L430 460 L430 0Z'); folds(a,((150,-14),(178,-22),(334,22),(362,14)),130,400)
    v='M164 372 Q146 214 200 150 Q228 122 256 116 Q284 122 312 150 Q366 214 348 372 Q300 408 256 410 Q212 408 164 372Z'; a.out(v,'#070204'); c=a.clip(v); a.open(clip_path=c)
    for y,r,l in((300,-9,'#D8CBB8'),(332,7,'#C8142A'),(364,-6,'#D8CBB8'),(396,8,'#C8142A'),(186,10,'#D8CBB8'),(160,-8,'#C8142A')): a.rect(130,y-15,260,30,a.lin(l,'#3A1418'),0,stroke=INK,stroke_width=6,transform=f'rotate({r} 256 {y})')
    a.path('M262 100 L262 420 L380 420 L380 100Z','#000000',opacity=.45); a.close()
    gaze(a,212,246,30,-1,10,'#FF2A3C'); gaze(a,300,246,30,1,10,'#FF2A3C')
    a.open(transform='rotate(7 256 332)'); a.out('M224 306 H288 V358 H224Z',a.lin('#FFE38A','#D09A2C','#6A4410')); a.rect(239,320,34,24,'#1A0408',3,stroke=INK,stroke_width=4); a.line('M256 308 V342','#FFF3C0',7); a.close()
    a.line('M256 402 V500 M226 430 H286','#D8A83C',14); a.line('M256 402 V500 M226 430 H286','#FFE9A0',5); return a
def systolic(t):
    a=Art(t=t); w=wob(t,6)
    a.out(f'M6 520 Q{-6+w} 250 84 128 Q116 250 196 350 L256 420 L316 350 Q396 250 428 128 Q{518-w} 250 506 520Z',a.lin('#3A0A18','#100206'))
    for k in(-1,1): a.out(f'M{256+k*164} 150 Q{256+k*200} 300 {256+k*140} 440 L{256+k*20} 440 L{256+k*52} 348 Q{256+k*134} 260 {256+k*164} 150Z',a.lin('#FF2A44','#A00A20','#3A0410'))
    a.out('M196 380 L256 430 L316 380 L336 520 H176Z',a.lin('#FFFFFF','#9A8C98')); a.out('M256 410 L214 388 V440Z M256 410 L298 388 V440Z','#0E060A',5)
    d='M172 176 Q176 96 256 92 Q336 96 340 176 L346 226 Q340 300 306 346 L272 392 Q256 402 240 392 L206 346 Q172 300 166 226Z'
    plate(a,d,'#F4E8EE','#B8A4B8','#6A5674','M268 90 Q306 240 256 404 L380 404 L380 90Z')
    for k in(-1,1): a.path(f'M{256+k*88} 268 Q{256+k*50} 286 {256+k*46} 344 Q{256+k*76} 326 {256+k*88} 268Z','#4A3458',opacity=.6); a.ell(256+k*46,226,42,24,'#2A1430',opacity=.85)
    gaze(a,210,228,29,-1,11,'#FF1A34'); gaze(a,302,228,29,1,11,'#FF1A34')
    a.line('M172 198 Q200 186 240 214',INK,13); a.line('M340 198 Q312 186 272 214',INK,13); a.path('M250 232 L240 284 L256 294 L268 284Z','#5A4260',opacity=.75)
    a.out('M206 314 Q256 326 308 306 Q302 348 256 350 Q214 348 206 314Z','#2A0008',5); a.path('M212 319 Q256 330 302 312 L298 322 Q256 338 216 328Z','#FFFFFF')
    for x in(226,284): a.path(f'M{x-7} 324 L{x} 352 L{x+7} 324Z','#FFFFFF',stroke=INK,stroke_width=2)
    a.out('M162 208 Q140 70 256 58 Q372 70 350 208 Q342 150 316 134 Q286 130 256 176 Q226 130 196 134 Q170 150 162 208Z',a.lin('#3A2C48','#0C0612')); a.line('M184 116 Q214 84 262 80','#A890C8',8,opacity=.75)
    for k in(-1,1): a.path(f'M{256+k*92} 204 Q{256+k*92} 160 {256+k*76} 140 Q{256+k*84} 170 {256+k*82} 204Z','#D8D0E0')
    a.ell(256,424,17,17,a.rad('#FF8A8A','#D0142A','#4A0410'),stroke='#D8A83C',stroke_width=5)
    a.open(transform=f'rotate({-8+wob(t,3)} 420 430)'); a.out('M380 356 H460 Q464 430 420 438 Q376 430 380 356Z',a.lin('#FFFFFF','#C8B8C8'),6,opacity=.9); a.path(f'M384 {384+wob(t,4)} Q420 {376-wob(t,5)} 457 {384+wob(t+.3,4)} Q456 424 420 431 Q384 424 384 384Z','#C8102A'); a.line('M420 438 V500 M388 504 H452','#E8DCE8',9); a.path('M390 366 L396 408','#FFFFFF',stroke='#FFFFFF',stroke_width=5); a.close(); return a
def plasma(t):
    a=Art(t=t)
    plate(a,'M20 520 Q40 420 150 384 L362 384 Q472 420 492 520Z','#2C3C9C','#141C54','#060820','M262 370 L262 520 L510 520 L510 370Z')
    for k in(-1,1): a.line(f'M{256+k*60} 396 Q{256+k*120} 430 {256+k*128} 520','#FFC83D',9); [a.ell(256+k*(72+q*12),430+q*30,8,8,'#FFE38A',stroke=INK,stroke_width=4) for q in range(3)]
    for q in range(4): a.out(f'M{204+q*6} {396+q*30} Q256 {436+q*30} {308-q*6} {396+q*30} L{302-q*6} {424+q*28} Q256 {462+q*28} {210+q*6} {424+q*28}Z',a.lin('#FFFFFF','#A8A4C8'),5)
    # A wig of living plasma.
    for k in(-1,1):
        for q in range(4):
            x=256+k*(118+8*math.sin(q+t*6.283)); y=182+q*56; r=42-q*4
            a.glow(x,y,r*1.6,'#FFA62A',.7); a.ell(x,y,r,r*.8,a.rad('#FFFFFF','#FFE98A','#F08A1C',cx=.5-k*.15,cy=.35,r=.7),stroke=INK,stroke_width=7); [a.line(f'M{x+k*r*b} {y-r*.52} Q{x+k*r*(b+.3)} {y} {x+k*r*b} {y+r*.52}','#C8640C',5) for b in(-.5,-.1,.3)]
    d='M178 190 Q176 116 256 112 Q336 116 334 190 L338 240 Q330 312 300 350 L270 386 Q256 394 242 386 L212 350 Q182 312 174 240Z'
    plate(a,d,'#E8C8C0','#9A6A78','#4A2A48','M262 100 L256 400 L360 400 L360 100Z')
    # Half of it is behind a mask.
    m='M258 124 Q174 122 176 196 L176 244 Q184 296 214 306 L240 300 Q236 270 258 262Z'; a.out(m,a.lin('#FFFFFF','#D8D4EC','#8C88B4'),6); a.line('M190 176 Q214 160 244 178','#FFC83D',5); a.line('M196 268 Q210 288 230 288','#8C88B4',5)
    a.out('M190 226 Q214 200 246 228 Q216 250 190 226Z','#0A0818',5); gaze(a,218,226,24,-1,7,'#4CB8FF'); gaze(a,300,226,27,1,9,'#4CB8FF'); a.line('M340 196 Q310 184 274 212',INK,12)
    a.path('M262 232 L272 286 L256 294Z','#3A1C34',opacity=.7); a.line('M224 334 Q262 344 302 318','#2A0818',9); a.line('M300 318 q9 -4 12 -12','#2A0818',6)
    h='M168 206 Q136 60 256 44 Q376 60 344 206 Q336 140 296 148 Q256 118 216 148 Q176 140 168 206Z'; a.glow(256,90,130,'#FFA62A',.5); a.out(h,a.lin('#FFFFFF','#FFE07A','#E07A14'))
    for x in(196,226,256,286,316): a.line(f'M{x} {74+abs(x-256)*.35} Q{x+9*wob(t+x/90)} 108 {x+(256-x)*.12} {136}','#C8640C',6)
    a.open(transform=f'rotate({26+wob(t,9)} 430 470)'); a.line('M430 480 V150',INK,15); a.line('M430 480 V150','#FFFFFF',7); a.rect(421,430,18,66,'#5A2A14',6,stroke=INK,stroke_width=5); a.glow(430,150,46,'#7CE0FF',1); a.ell(430,150,10,10,'#FFFFFF'); a.close()
    return a
def twins(t):
    a=Art(t=t); w=wob(t,3)
    for k,(l,m,d2,e) in((-1,('#FFD65A','#B8781C','#3A2008','#FFD02A')),(1,('#FF4A5C','#A30A20','#34040C','#FF2A3C'))):
        x=256+k*106; y=236+k*w
        a.out(f'M{x-k*106} 520 L{x-k*100} 400 Q{x} 362 {x+k*82} 396 Q{x+k*140} 440 {x+k*146} 520Z',a.lin(m,d2))
        a.out(f'M{x-74} {y+126} Q{x} {y+176} {x+74} {y+126} L{x+58} {y+178} Q{x} {y+218} {x-58} {y+178}Z',a.lin('#FFFFFF','#8A7C90'),6)
        spikes=' '.join(f'L{x+(142 if q%2 else 98)*math.cos(math.pi+q*math.pi/12):.0f} {y-8+(150 if q%2 else 100)*math.sin(math.pi+q*math.pi/12):.0f}' for q in range(25)); a.out(f'M{x-98} {y+30} {spikes} L{x+98} {y+30}Z',a.lin(l,m,d2))
        f=f'M{x-84} {y-10} Q{x-80} {y-84} {x} {y-86} Q{x+80} {y-84} {x+84} {y-10} Q{x+80} {y+82} {x+30} {y+128} Q{x} {y+144} {x-30} {y+128} Q{x-80} {y+82} {x-84} {y-10}Z'
        plate(a,f,'#FBF2F4','#B4A2B4','#5E4A66',(f'M{x+14} {y-100} L{x} {y+160} L{x+120} {y+160} L{x+120} {y-100}Z' if k>0 else f'M{x-14} {y-100} L{x} {y+160} L{x-120} {y+160} L{x-120} {y-100}Z'))
        for s in(-1,1): a.ell(x+s*38,y+16,29,33,'#120610'); gaze(a,x+s*38,y+18,20,s,4,e,h=26)
        a.line(f'M{x+k*40} {y-78} l{k*-10} 26 l{k*18} 14 l{k*-8} 22','#3A2438',5); a.line(f'M{x+k*40} {y-40} l{k*18} -6','#3A2438',4)
        a.line(f'M{x-54} {y+72} Q{x} {y+116} {x+54} {y+72}','#16040A',12); [a.line(f'M{x+q} {y+72+(54*54-q*q)/54*.42-9} v22','#16040A',6) for q in range(-42,43,14)]
        a.out(f'M{x-86} {y-20} Q{x-70} {y-92} {x} {y-92} Q{x+70} {y-92} {x+86} {y-20} L{x+58} {y-50} L{x+36} {y-22} L{x+6} {y-54} L{x-24} {y-20} L{x-50} {y-50}Z',a.lin(l,m),6)
    a.line('M204 470 Q256 440 308 470',INK,34); a.line('M204 470 Q256 440 308 470','#D8C4CC',22); a.line('M240 452 l-6 20 M256 448 v22 M272 452 l6 20','#5E4A66',5); return a
def haemoglobin(t):
    a=Art(t=t)
    for x,y,r in((90,210,60),(422,210,60),(126,104,72),(386,104,72),(256,70,84)):
        y+=wob(t+x/300,4); a.ell(x,y,r,r*.94,a.rad('#FF7A6A','#C0122A','#3A0208',cx=.35,cy=.28,r=.85),stroke=INK,stroke_width=8); a.ell(x,y,r*.46,r*.38,a.rad('#3A0208','#8C0A1C')); a.path(f'M{x-r*.7} {y-r*.2} Q{x-r*.5} {y-r*.7} {x} {y-r*.76} Q{x-r*.4} {y-r*.5} {x-r*.7} {y-r*.2}Z','#FFC0B0',opacity=.75)
    plate(a,'M10 520 Q40 404 170 380 L342 380 Q472 404 502 520Z','#8C1426','#4A0814','#160206','M262 366 L262 520 L520 520 L520 366Z')
    a.out('M206 396 Q256 440 306 396 L330 520 H182Z',a.lin('#FFF6E8','#A89088')); d='M158 214 Q158 118 256 116 Q354 118 354 214 Q358 300 322 344 Q294 382 256 386 Q218 382 190 344 Q154 300 158 214Z'
    plate(a,d,'#E0A274','#8C4A34','#34100E','M270 100 Q304 260 258 396 L380 396 L380 100Z')
    a.out('M150 228 Q144 104 256 100 Q368 104 362 228 Q338 152 256 152 Q174 152 150 228Z',a.lin('#D8203A','#5A0412')); a.line('M172 160 Q206 118 262 116','#FF9A8A',7,opacity=.8)
    gaze(a,208,250,31,-1,7,'#FFB02A',h=22); gaze(a,304,250,31,1,7,'#FFB02A',h=22); a.line('M166 216 Q200 196 240 226','#1E0608',13); a.line('M346 216 Q312 196 272 226','#1E0608',13); a.path('M252 254 L240 298 L258 306 L272 298Z','#4A1A14',opacity=.7)
    a.out('M196 322 Q256 336 316 322 Q304 370 256 372 Q208 370 196 322Z','#1E0206',6); a.path('M204 328 Q256 342 308 328 L303 341 Q256 354 209 341Z','#FFF6E8')
    for k in(-1,1): a.ell(256+k*106,308,15,24,a.lin('#FFE38A','#A8741C'),stroke=INK,stroke_width=5)
    # The pot, and what it gives off.
    a.glow(256,470,210,'#FF7A1C',.55); a.out('M70 452 Q256 496 442 452 L424 540 H88Z',a.lin('#4A4654','#0E0C12')); a.ell(256,454,190,30,'#1A0408',stroke=INK,stroke_width=8); a.ell(256,454,174,23,a.lin('#FFB02A','#E0341C'))
    for q in range(6): x=116+q*56; u=(t+q*.37)%1; a.ell(x,452-u*20,13*(1-u*.4),11*(1-u*.4),'#FFD65A',stroke='#B8340C',stroke_width=4,opacity=1-u*.7)
    a.open(transform=f'rotate({-24+wob(t,5)} 110 440)'); a.line('M110 440 V206',INK,20); a.line('M110 440 V206','#C9D0DC',11); a.out('M74 150 Q74 212 110 214 Q146 212 146 150Z',a.lin('#DCE2EC','#5A6072')); a.ell(110,150,36,12,'#FF7A1C',stroke=INK,stroke_width=6); a.glow(110,146,44,'#FF9A2A',.7); a.close(); return a
def aorta(t):
    a=Art(t=t)
    for k,(x,h,b) in enumerate(((132,40,-34),(190,8,-14),(322,8,14),(380,40,34))):
        a.line(f'M{x-b*.4} 190 Q{x-b*.2} 110 {x+b} {h+34}',INK,54); a.line(f'M{x-b*.4} 190 Q{x-b*.2} 110 {x+b} {h+34}','#A3122A',40); a.line(f'M{x-b*.4-9} 190 Q{x-b*.2-9} 110 {x+b-9} {h+34}','#FF5A5A',9); a.ell(x+b,h+34,25,12,'#2A0208',stroke=INK,stroke_width=6); u=(t+k*.25)%1; a.ell(x+b,h+28-u*26,7*(1-u),9*(1-u),'#FF2A3C')
    plate(a,'M-10 520 Q10 400 150 372 L362 372 Q502 400 522 520Z','#7A1024','#38060E','#120204','M262 360 L262 520 L540 520 L540 360Z')
    for k in(-1,1):
        for q in range(6): x=256+k*(96+q*32); y=398+q*q*2.2; a.out(f'M{x-19} {y-24} Q{x} {y-40} {x+19} {y-24} L{x+13} {y+28} Q{x} {y+40} {x-13} {y+28}Z',a.lin('#FFE9A0','#C98A1C','#5A3408'),5)
    d='M154 178 Q160 116 256 112 Q352 116 358 178 L354 268 Q346 330 316 352 L196 352 Q166 330 158 268Z'
    plate(a,d,'#FFF0B0','#D8982A','#6A3C0C','M264 100 Q300 230 258 360 L380 360 L380 100Z')
    for k in(-1,1): a.path(f'M{256+k*18} 214 Q{256+k*54} 184 {256+k*92} 210 L{256+k*88} 254 Q{256+k*50} 268 {256+k*18} 240Z','#160804',stroke=INK,stroke_width=6); gaze(a,256+k*54,230,27,k,8,'#FFF2C0',hot='#FFFFFF'); a.line(f'M{256+k*14} 200 Q{256+k*54} 166 {256+k*98} 198','#5A3408',10)
    a.out('M240 214 L272 214 L284 292 Q256 306 228 292Z',a.lin('#FFE9A0','#A8681C'),5); a.line('M212 318 Q256 306 300 318','#3A1C04',9)
    b='M172 316 Q256 352 340 316 L346 384 L322 500 Q256 536 190 500 L166 384Z'; plate(a,b,'#5A3A14','#2A1604','#0C0602','M262 310 L262 530 L380 530 L380 310Z')
    for r in range(6):
        for q in range(-3,4):
            if abs(q)*24+r*3<78: a.ell(256+q*24,350+r*27+abs(q)*-3,10,10,'none',stroke='#D8982A',stroke_width=5)
    a.out('M140 190 Q256 150 372 190 L380 128 L330 156 L300 92 L256 146 L212 92 L182 156 L132 128Z',a.lin('#FFF3B8','#E0A42C','#7A4A10'))
    for x,y,c in((256,166,'#FF2A48'),(196,170,'#3CFFB0'),(316,170,'#3CA8FF')): a.glow(x,y,30+6*wob(t+x/99),c,.9); a.ell(x,y,12,14,c,stroke=INK,stroke_width=4)
    return a
def bypass(t):
    a=Art(t=t)
    for q in(3,2,1): a.open(transform=f'translate({-q*(34+6*wob(t))} 0)',opacity=.16+.1*(3-q)); a.path('M150 180 Q150 70 256 66 Q362 70 362 180 Q366 300 316 366 L362 390 Q462 420 482 520 L30 520 Q50 420 150 390 L196 366 Q146 300 150 180Z','#4CE0FF'); a.close()
    plate(a,'M24 520 Q44 420 150 388 L362 388 Q468 420 488 520Z','#1C7A78','#0C3C44','#041418','M262 370 L262 520 L510 520 L510 370Z'); a.out('M206 380 L256 440 L306 380 L326 398 L256 486 L186 398Z',a.lin('#2CA8A0','#0C3C44'),6)
    a.out('M214 340 H298 V410 Q256 440 214 410Z',a.lin('#B8C0C8','#4A525E'))
    d='M164 186 Q160 92 256 88 Q352 92 348 186 L350 256 Q342 320 304 358 Q256 392 208 358 Q170 320 162 256Z'
    plate(a,d,'#FBFCFF','#B0B8C6','#565E70','M264 80 Q306 240 258 390 L380 390 L380 80Z')
    # Marble, and it has seen better centuries.
    for p in('M318 120 l-14 30 l16 22 l-20 34 l10 18','M300 206 l-22 8','M182 250 l18 14 l-8 26'): a.line(f'{p}','#3A4252',5)
    for k in(-1,1): a.ell(256+k*46,228,38,25,'#1E2838'); gaze(a,256+k*46,230,28,k,9,'#4CF4FF'); a.path(f'M{256+k*12} 214 Q{256+k*48} 182 {256+k*92} 204 L{256+k*88} 220 Q{256+k*48} 200 {256+k*16} 230Z','#8C94A4',stroke=INK,stroke_width=5)
    a.path('M246 216 L240 270 H274 L266 216Z','#D8DEE8',opacity=.9)
    for r in range(3):
        for q in range(9): x=168+q*22+(r%2)*10; a.ell(x,116-r*26+abs(x-256)**2/900,17,15,a.rad('#FFFFFF','#AAB2C0','#5A6272',cx=.4,cy=.3),stroke=INK,stroke_width=5)
    m='M170 268 Q256 238 342 268 L332 330 Q302 372 256 378 Q210 372 180 330Z'; plate(a,m,'#5CE8D8','#1C8C8C','#083C44','M262 240 L262 390 L370 390 L370 240Z'); a.line('M186 292 Q256 270 326 292 M194 318 Q256 298 318 318','#0A4A50',5); a.line('M172 270 L156 226 M340 270 L356 226','#9AF4EC',5)
    a.out('M152 150 Q256 112 360 150 L358 172 Q256 134 154 172Z',a.lin('#3A4252','#12161E'),5); a.glow(300,120,90,'#E8FFFF',.85); a.ell(300,122,42,42,a.lin('#FFFFFF','#6A7688'),stroke=INK,stroke_width=7); a.ell(300,122,26,26,a.rad('#FFFFFF','#C8FFFF','#5CC8E0')); a.ell(300,122,8,8,'#12202C')
    a.open(transform=f'rotate({24+wob(t,6)} 440 480)'); a.rect(428,330,24,170,a.lin('#DCE2EC','#5A6072',a=0),5,stroke=INK,stroke_width=6); a.out('M428 332 L426 220 Q432 176 462 160 Q460 260 452 332Z',a.lin('#FFFFFF','#8AA4B8',a=0),6); a.glow(456,176,40,'#FFFFFF',.95); a.close(); return a
def leucocyte(t):
    a=Art(t=t)
    for q in range(17):
        g=math.pi+q*math.pi/16; r=212+8*math.sin(q*2+t*6.283); x,y=256+r*math.cos(g),330+r*1.04*math.sin(g); s=38 if q%2 else 30
        a.ell(x,y,s,s,a.rad('#FFFFFF','#CDB8F0','#5A3C9C',cx=.35,cy=.3,r=.8),stroke=INK,stroke_width=6); [a.ell(x+dx,y+dy,s*.3,s*.26,'#5A2CB0',opacity=.75) for dx,dy in((-6,-3),(8,-6),(2,9))]
    plate(a,'M50 520 Q70 420 180 384 L332 384 Q442 420 462 520Z','#6A2CC0','#2C0E60','#0E0424','M262 370 L262 520 L480 520 L480 370Z')
    for q in range(-5,6): x=256+q*30; y=408-abs(q)**1.6*4.4; a.out(f'M{x-18} {y+20} Q{x-20} {y-36} {x} {y-42} Q{x+20} {y-36} {x+18} {y+20}Z',a.lin('#FFFFFF','#B49CDC','#5A3C9C'),5)
    a.out('M150 330 Q112 120 256 100 Q400 120 362 330 Q340 380 318 384 L194 384 Q172 380 150 330Z',a.lin('#FFFFFF','#B8A0E0','#5A3C9C'))
    d='M182 210 Q180 140 256 138 Q332 140 330 210 L332 250 Q322 316 290 350 L268 374 Q256 382 244 374 L222 350 Q190 316 180 250Z'; plate(a,d,'#F4EAF8','#AE98C0','#54406C','M264 130 Q296 250 256 384 L350 384 L350 130Z')
    for k in(-1,1): a.path(f'M{256+k*12} 246 Q{256+k*42} 214 {256+k*76} 226 L{256+k*70} 262 Q{256+k*38} 276 {256+k*12} 246Z','#2A1048',opacity=.9); a.line(f'M{256+k*46} 262 Q{256+k*52} 300 {256+k*40} 326','#7A2CE0',5,opacity=.8)
    gaze(a,214,244,27,-1,11,'#C45CFF'); gaze(a,298,244,27,1,11,'#C45CFF'); a.line('M182 214 Q208 196 242 220','#3A1C5C',9); a.line('M330 214 Q304 196 270 220','#3A1C5C',9); a.path('M252 252 L244 292 L257 299 L268 292Z','#54406C',opacity=.7)
    a.out('M226 322 Q244 312 256 319 Q268 312 288 320 Q262 348 226 322Z','#A00A28',4)
    a.out('M172 254 Q160 140 256 126 Q352 140 340 254 Q330 188 256 164 Q182 188 172 254Z',a.lin('#FFFFFF','#A88CD8'))
    a.out('M166 152 L132 24 L196 86 L214 6 L256 70 L298 6 L316 86 L380 24 L346 152 Q256 112 166 152Z',a.lin('#F4F0FF','#A890D8','#4A2C80'))
    for x,y,c in((256,106,'#FF2A5C'),(200,118,'#B45CFF'),(312,118,'#B45CFF'),(214,12,'#FFFFFF'),(298,12,'#FFFFFF'),(134,28,'#FFFFFF'),(378,28,'#FFFFFF')): a.glow(x,y,26+6*wob(t+x/200),c,.9); a.ell(x,y,9,11,c,stroke=INK,stroke_width=4)
    return a
def nosferatype(t):
    a=Art(t=t); w=wob(t,4)
    plate(a,'M20 520 Q20 330 120 250 Q150 330 200 372 L312 372 Q362 330 392 250 Q492 330 492 520Z','#2C2440','#120C1E','#040208','M262 250 L262 520 L500 520 L500 250Z')
    for k in(-1,1): a.out(f'M{256+k*84} 210 Q{256+k*190} 150 {256+k*232} 56 Q{256+k*238} 190 {256+k*96} 290Z',a.lin('#8C84A8','#3A3050')); a.path(f'M{256+k*98} 220 Q{256+k*176} 160 {256+k*214} 96 Q{256+k*210} 190 {256+k*104} 266Z','#7A1C3C',opacity=.75); a.line(f'M{256+k*110} 236 Q{256+k*170} 190 {256+k*204} 126','#2A0814',5)
    d='M170 160 Q172 50 256 46 Q340 50 342 160 L344 230 Q334 316 296 366 Q256 408 216 366 Q178 316 168 230Z'; plate(a,d,'#CFC8DC','#7C7294','#2A2240','M266 40 Q306 220 256 400 L370 400 L370 40Z')
    a.path('M196 90 Q220 64 250 66 Q222 80 210 112Z','#FFFFFF',opacity=.7); a.line('M212 142 Q256 130 300 142 M222 120 Q256 110 290 120','#4A4060',5)
    for k in(-1,1): a.ell(256+k*46,214,43,34,'#0C0614'); a.path(f'M{256+k*84} 262 Q{256+k*44} 278 {256+k*44} 340 Q{256+k*72} 318 {256+k*84} 262Z','#1E1430',opacity=.7); a.glow(256+k*46,214,62,'#FFE22A',.7); a.ell(256+k*46,214,19+2*wob(t),19+2*wob(t),a.rad('#FFFFFF','#FFF06A','#E0A00C')); a.ell(256+k*46,214,3.5,13,INK); a.line(f'M{256+k*10} 196 Q{256+k*40} 164 {256+k*94} 176','#0C0614',13)
    a.path('M244 226 Q236 282 230 296 Q256 312 282 296 Q276 282 268 226Z','#5A5074',opacity=.8); a.ell(244,298,5,4,INK); a.ell(268,298,5,4,INK)
    a.out('M212 326 Q256 316 300 326 Q292 366 256 368 Q220 366 212 326Z','#0C0206',5); [a.path(f'M{x-6} 325 L{x} {y} L{x+6} 325Z','#FFFFFF') for x,y in((226,340),(246,360),(266,360),(286,340))]
    # Long hands, at the keys.
    for k in(-1,1):
        for q in range(4):
            x=256+k*(70+q*42); y=430+abs(q-1.5)*14+(9 if (q+k)%2 else -9)*wob(t*2+q*.2); a.line(f'M{x+k*26} 530 Q{x+k*20} {y+14} {x} {y-20}',INK,24); a.line(f'M{x+k*26} 530 Q{x+k*20} {y+14} {x} {y-20}','#8C84A8',14); a.path(f'M{x-8} {y-22} L{x-k*4} {y-74} L{x+9} {y-18}Z','#F4F0E0',stroke=INK,stroke_width=5)
    for q in range(11): a.rect(12+q*45,488,38,34,a.lin('#3A344C','#12101A'),5,stroke=INK,stroke_width=5)
    return a
def donor(t):
    a=Art(t=t); w=wob(t,6)
    a.glow(256,190,250,'#FF1A2C',.5)
    for k in range(28):
        g=k*math.pi/14+t*math.pi/14; r=(236 if k%2 else 218); a.path(f'M{256+194*math.cos(g-.035):.0f} {196+194*math.sin(g-.035):.0f} L{256+r*math.cos(g):.0f} {196+r*math.sin(g):.0f} L{256+194*math.cos(g+.035):.0f} {196+194*math.sin(g+.035):.0f}Z','#FFD65A')
    a.ell(256,196,190,190,'none',stroke=INK,stroke_width=20); a.ell(256,196,190,190,'none',stroke='#FFC83D',stroke_width=10); a.ell(256,196,176,176,'none',stroke='#C8142A',stroke_width=5)
    for k in(-1,1):
        for q in range(3): x=256+k*(150+q*36); a.out(f'M{x-k*30} 520 Q{x+k*(24+w)} 440 {x+k*(q*4-w)} {330+q*34} Q{x-k*8} 420 {x-k*52} 520Z',a.lin('#FF3B4C','#7A0412'),6)
    plate(a,'M40 520 Q60 400 158 360 L354 360 Q452 400 472 520Z','#A3122A','#4A0410','#160104','M262 350 L262 520 L500 520 L500 350Z')
    d='M116 420 Q92 190 170 90 Q214 36 256 26 Q298 36 342 90 Q420 190 396 420 Q330 452 256 456 Q182 452 116 420Z'; plate(a,d,'#F0283E','#8C0A1C','#2A0206','M264 10 Q304 240 262 470 L430 470 L430 10Z'); folds(a,((146,-10),(172,-20),(340,20),(366,10)),140,420,'#2A0004',.5)
    v='M170 370 Q150 212 206 146 Q232 118 256 114 Q280 118 306 146 Q362 212 342 370 Q300 402 256 404 Q212 402 170 370Z'; a.out(v,a.rad('#1E0006','#0A0002','#020000')); a.line('M184 352 Q166 216 212 154','#FF6A6A',5,opacity=.8)
    gaze(a,214,244,30,-1,5,'#FF1A2C',h=20); gaze(a,298,244,30,1,5,'#FF1A2C',h=20)
    for x in(212,300): a.path(f'M{x-6} 258 Q{x-10} 318 {x-2} 344 Q{x+9} 326 {x+6} 258Z','#E0142C'); y=352+t*58; a.path(f'M{x-1} {y-16} Q{x+9} {y+4} {x-1} {y+7} Q{x-11} {y+4} {x-1} {y-16}Z','#FF2A3C',opacity=1-t*.9)
    a.line('M256 404 V424',INK,14); a.out('M206 420 Q256 408 306 420 L300 506 Q256 524 212 506Z',a.lin('#FFFDF6','#E8C8CC'),7); a.path(f'M212 {466+w*.6} Q256 {458-w*.6} 301 {466+w*.6} L297 503 Q256 518 215 503Z','#D0142A'); a.text(256,466,'O−',42,'#7A0412'); return a
def ivy(t):
    a=Art(t=t); w=wob(t,5)
    a.out(f'M104 520 Q{70+w} 190 160 92 Q256 20 352 92 Q{442-w} 190 408 520Z',a.lin('#4CE09A','#0E6A48','#04241C'))
    folds(a,((146,-16),(176,-26),(336,26),(366,16)),200,510,'#02140E',.55,8)
    plate(a,'M84 520 Q104 430 204 398 L308 398 Q408 430 428 520Z','#D8F4E8','#6A9C8C','#1C3A34','M262 380 L262 520 L440 520 L440 380Z'); a.out('M228 360 H284 V412 Q256 436 228 412Z',a.lin('#A8C8B8','#4A6A5E'),6)
    d='M180 214 Q178 132 256 130 Q334 132 332 214 L332 252 Q322 316 288 352 L268 374 Q256 382 244 374 L224 352 Q190 316 180 252Z'; plate(a,d,'#EAF8EE','#94B8A8','#3A5C54','M264 120 Q298 250 256 384 L350 384 L350 120Z')
    for k in(-1,1): a.path(f'M{256+k*12} 248 Q{256+k*42} 216 {256+k*76} 230 L{256+k*70} 266 Q{256+k*38} 278 {256+k*12} 248Z','#06281E',opacity=.88)
    gaze(a,214,248,27,-1,8,'#4CFFA8'); gaze(a,298,248,27,1,8,'#4CFFA8'); a.line('M184 218 Q210 202 242 224','#0A3A2A',9); a.line('M328 218 Q302 202 270 224','#0A3A2A',9); a.path('M252 256 L245 294 L257 300 L267 294Z','#3A5C54',opacity=.7); a.line('M230 330 Q258 344 288 322','#0C4A38',8)
    a.out('M168 268 Q154 130 256 118 Q358 130 344 268 Q338 206 306 176 L284 214 L262 168 L232 210 L212 178 Q176 208 168 268Z',a.lin('#7CFFC0','#1C9A68','#0A4A34'))
    a.out('M166 134 L176 54 Q256 26 336 54 L346 134 Q256 98 166 134Z',a.lin('#FFFFFF','#8CB4A8')); cross(a,256,82,23,'#1CB878')
    for k in(-1,1):
        p=f'M{256+k*150} 520 Q{256+k*(236+w)} 420 {256+k*180} 330 Q{256+k*(150-w)} 270 {256+k*206} 200'; a.line(p,INK,17); a.line(p,'#1C9A68',9)
        for x,y,r in((222,430,20),(176,330,-30),(170,268,30),(206,200,-10)): x=256+k*x; a.open(transform=f'rotate({k*(r+w)} {x} {y})'); a.out(f'M{x} {y-30} Q{x+26} {y-6} {x} {y+24} Q{x-26} {y-6} {x} {y-30}Z',a.lin('#7CFFC0','#0E6A48'),5); a.line(f'M{x} {y-18} V{y+14}','#04241C',3); a.close()
    return a
def rat(t):
    a=Art(t=t); w=wob(t,5)
    for k in(-1,1):
        x=256+k*146; a.ell(x,120,90,88,a.lin('#6A6474','#2A2632'),stroke=INK,stroke_width=8); a.ell(x+k*2,126,58,58,a.rad('#D0587C','#5A1430')); a.out(f'M{x+k*92} 96 L{x+k*50} 112 L{x+k*86} 136Z','#0E060A',4); a.line(f'M{x-20} 150 Q{x} 120 {x+14} 92 M{x} 160 L{x+8} 126','#8C2C4C',4)
    plate(a,'M20 520 Q50 392 180 366 L332 366 Q462 392 492 520Z','#3A2438','#180C1A','#060208','M262 356 L262 520 L510 520 L510 356Z')
    a.out('M132 210 Q120 80 256 74 Q392 80 380 210 Q400 330 366 430 L330 380 L182 380 L146 430 Q112 330 132 210Z',a.lin('#4A3E46','#1C141C','#0A060A')); folds(a,((150,-6),(170,-10),(342,10),(362,6)),190,410,'#000000',.6,6)
    d='M164 190 Q184 104 256 100 Q328 104 348 190 Q358 262 316 326 Q290 366 256 372 Q222 366 196 326 Q154 262 164 190Z'; plate(a,d,'#A49CAE','#5E5668','#241E2C','M268 90 Q300 240 256 380 L380 380 L380 90Z')
    a.out('M232 78 Q256 160 280 78 Q330 92 344 176 Q306 116 262 128 L256 150 L250 128 Q206 116 168 176 Q182 92 232 78Z',a.lin('#3A2E36','#120C12'),6)
    for x,s in((206,-1),(306,1)): a.ell(x,216,44,36,'#0A1A12'); a.glow(x,216,78+9*wob(t),'#2CFF94',.95); a.eye(x,216,34,31,'#12B870',s,8,lid=.1,pupil='swirl',white='#B8FFD8',lash=False)
    a.line('M154 172 Q196 150 244 194',INK,16); a.line('M358 172 Q316 150 268 194',INK,16)
    a.out('M170 312 Q256 268 342 312 Q352 400 300 474 Q276 506 256 520 Q236 506 212 474 Q160 400 170 312Z',a.lin('#5A4C56','#241A22','#0A060A')); folds(a,((200,18),(226,12),(256,0),(286,-12),(312,-18)),320,480,'#000000',.6,6)
    a.out('M216 278 Q256 244 296 278 Q312 312 256 328 Q200 312 216 278Z',a.lin('#C8C0D0','#7A7288'),6); a.out('M236 268 Q256 254 276 268 Q270 288 256 290 Q242 288 236 268Z','#C03A64',5); a.out('M241 318 H271 L268 356 L257 350 L245 356Z','#F6EAC0',4); a.line('M256 320 V348',INK,3)
    for k in(-1,1):
        for y in(-14,2,18): a.line(f'M{256+k*48} {294+y*.5} Q{256+k*116} {280+y} {256+k*178} {282+y*2.4+wob(t,6)}','#B8FFD8',4,opacity=.8)
    a.line('M182 392 Q256 486 330 392','#D8A83C',8); a.out('M248 446 H264 V464 H282 V480 H264 V516 H248 V480 H230 V464 H248Z',a.lin('#FFE9A0','#B87A1C'),4); return a
def bolt(a,x0,y0,x1,y1,seed,sw=9):
    n=7; p=[(x0,y0)]+[(x0+(x1-x0)*q/n+22*math.sin(seed*7+q*2.9),y0+(y1-y0)*q/n+22*math.cos(seed*5+q*4.1)) for q in range(1,n)]+[(x1,y1)]; d='M'+' L'.join(f'{x:.0f} {y:.0f}' for x,y in p)
    a.line(d,'#FFB01C',sw*2.2,opacity=.45); a.line(d,'#FFF3A0',sw); a.line(d,'#FFFFFF',sw*.45)
def defibrillator(t):
    a=Art(t=t); q=int(t*4+.01)
    for k in(-1,1):
        x=256+k*190; a.line(f'M{256+k*130} 350 Q{x+k*40} 430 {x} 300',INK,26); a.line(f'M{256+k*130} 350 Q{x+k*40} 430 {x} 300','#4A4654',13)
        a.open(transform=f'rotate({k*(14+wob(t,4))} {x} 230)'); a.out(f'M{x-46} 96 H{x+46} V130 H{x+28} V176 H{x-28} V130 H{x-46}Z',a.lin('#8C1426','#3A0410')); a.rect(x-42,170,84,120,a.lin('#7A7688','#2A2634','#0E0C14'),12,stroke=INK,stroke_width=8); a.rect(x-54,284,108,28,a.lin('#E8ECF4','#6A7082'),6,stroke=INK,stroke_width=7); a.close(); a.glow(x,312,74,'#FFE02A',.95)
    a.rect(156,436,66,70,a.lin('#3A3444','#0E0C14'),8,stroke=INK,stroke_width=8); a.rect(290,436,66,70,a.lin('#3A3444','#0E0C14'),8,stroke=INK,stroke_width=8)
    d='M112 116 L146 76 H366 L400 116 V410 L372 446 H140 L112 410Z'; plate(a,d,'#FFD84A','#C07A10','#4A2404','M300 60 L262 460 H420 V60Z',9)
    for x,y in((134,112),(378,112),(134,412),(378,412)): a.ell(x,y,9,9,'#6A6472',stroke=INK,stroke_width=5)
    for z in range(5): a.path(f'M{150+z*44} 400 l22 0 l-22 36 l-22 0Z','#14060A',opacity=.85)
    s='M140 118 H372 V300 L352 320 H160 L140 300Z'; a.out(s,a.lin('#062018','#020A08'),9); a.glow(256,212,140,'#3CFFA0',.3)
    for k in(-1,1): x=256+k*54; a.glow(x,184,56,'#FFE02A',.8); a.path(f'M{x-k*36} 200 L{x+k*42} 152 L{x+k*36} 206 Q{x} 224 {x-k*36} 200Z','#FFF06A'); a.path(f'M{x-k*8} 198 L{x+k*20} 180 L{x+k*16} 204Z','#FFFFFF')
    y=262; pts=[(164,y),(192,y),(204,y-(26,8,34,14)[q]),(220,y+(30,16,20,34)[q]),(238,y-(34,40,16,28)[q]),(256,y+(18,36,30,12)[q]),(274,y-(30,14,38,24)[q]),(292,y+(26,30,12,34)[q]),(308,y-(12,26,24,8)[q]),(320,y),(348,y)]; p='M'+' L'.join(f'{x} {v}' for x,v in pts); a.line(p,'#3CFFA0',18,opacity=.35); a.line(p,'#B8FFDC',8)
    a.ell(158,362,27,27,'#3A0410',stroke=INK,stroke_width=7); a.ell(158,360,19,19,a.rad('#FFB0A0','#E0182D')); a.glow(158,360,50,'#FF2A3C',.5+.4*(q%2)); a.rect(206,340,160,42,'#0E0406',6,stroke=INK,stroke_width=5)
    for k in range(6): a.rect(214+k*25,347,19,28,('#FFE02A' if k<=q+2 else '#4A2410'),3)
    a.out('M200 78 L210 34 H302 L312 78 L292 78 L286 54 H226 L220 78Z',a.lin('#7A7688','#2A2634'),7)
    bolt(a,66,316,446,316,q+1,8) if q%2 else (bolt(a,66,316,20,480,q+2,7),bolt(a,446,316,494,470,q+3,7)); bolt(a,(150,360)[q%2],80,(120,392)[q%2],4,q+4,6); return a
ALL=dict(clot=clot,embolus=embolus,ivy=ivy,nick=nick,scab=scab,bruise=bruise,rat=rat,needle=needle,systolic=systolic,tourniquet=tourniquet,plasma=plasma,twins=twins,haemoglobin=haemoglobin,aorta=aorta,bypass=bypass,leucocyte=leucocyte,defibrillator=defibrillator,nosferatype=nosferatype,donor=donor)

# The colour each of them burns with.
AURA=dict(clot='#FF2A3C',embolus='#8A4CFF',ivy='#2CE08A',nick='#FF4A5C',scab='#FF6A2A',bruise='#6A5CFF',rat='#3CFF9A',needle='#3CE8D0',systolic='#E0102C',tourniquet='#D0142A',plasma='#FFA62A',twins='#FF7A3C',haemoglobin='#FF6A1C',aorta='#FFC22E',bypass='#3CD8F0',leucocyte='#A45CFF',defibrillator='#FFE02A',nosferatype='#7A5CD8',donor='#FF1A2C')
