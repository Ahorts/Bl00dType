"""The cast, painted: every picture is the program's own, drawn from shapes."""
from kit import *
SK=lambda a,*c:a.lin(*(c or('#FFE4D2','#F2B59F')))
PALE=('#FFF6F0','#D9BFC4'); wob=lambda t,k=1:math.sin(t*2*math.pi)*k
def coat(a,l,d,collar=None):
    a.out('M40 520 Q50 430 150 402 L220 384 L256 440 L292 384 L362 402 Q462 430 472 520Z',a.lin(l,d))
def clot(t):
    a=Art(t=t); a.aura('#FF2A3C'); coat(a,'#FFFFFF','#C9BCC4')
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
    a=Art(t=t); a.aura('#8A4CFF'); a.out('M30 520 Q60 410 170 380 L342 380 Q452 410 482 520Z',a.lin('#6B3AC2','#2A1060'))
    for x,y in((92,470),(420,460),(380,500),(130,510)): a.text(x,y,'★',26,'#FFD65A',opacity=.6+.4*abs(wob(t+x/100)))
    d=a.head(SK(a)); 
    a.out('M150 268 Q96 300 116 372 Q104 440 164 470 Q190 520 256 524 Q322 520 348 470 Q408 440 396 372 Q416 300 362 268 Q340 320 256 316 Q172 320 150 268Z',a.lin('#FFFFFF','#CFC4DA'))
    for x in(170,206,256,306,342): a.line(f'M{x} 350 Q{x+wob(t,6)-6} 420 {x+4} 486','#B3A6C4',5)
    a.out('M196 306 Q228 290 256 306 Q284 290 316 306 Q300 330 256 322 Q212 330 196 306Z','#FFFFFF',5); a.nose(294)
    s=blink(t); a.eye(208,242,29,20,'#7A4CFF',-1,-4,shut=s); a.eye(304,242,29,20,'#7A4CFF',1,-4,shut=s)
    a.ell(304,242,42,42,'none',stroke='#FFC83D',stroke_width=8); a.line('M344 256 Q366 320 350 392','#FFC83D',4)
    for k in(-1,1): a.out(f'M{256+k*14} 206 Q{256+k*50} 178 {256+k*96} 200 Q{256+k*60} 200 {256+k*18} 222Z','#FFFFFF',5)
    a.out('M130 186 Q190 60 288 14 Q270 60 330 96 Q372 140 384 186 Q256 150 130 186Z',a.lin('#9A62F0','#3C1880')); a.out('M116 186 Q256 142 396 186 L392 214 Q256 172 120 214Z',a.lin('#FFE38A','#D89A1C'))
    a.glow(256,180,44+8*wob(t),'#FF3B5C',.9); a.out('M256 158 L276 180 L256 204 L236 180Z','#FF2A48',5); return a
def ivy(t):
    a=Art(t=t); a.aura('#3CFFA0',.4); w=wob(t,5)
    a.out(f'M136 220 Q120 80 256 74 Q392 80 380 220 Q{420+w} 340 {396+w} 520 L{116-w} 520 Q{92-w} 340 136 220Z',a.lin('#38C788','#0C4A3A'))
    a.neck(SK(a)); a.out('M70 520 Q90 430 200 412 L256 452 L312 412 Q422 430 442 520Z',a.lin('#FFFFFF','#CFE4DA')); cross(a,256,488,22)
    d=a.head(SK(a)); a.blush()
    s=blink(t); a.eye(206,258,32,27,'#22C480',-1,8,lid=.45,shut=s); a.eye(306,258,32,27,'#22C480',1,8,lid=.45,shut=s)
    a.brow(204,216,28,-1,4,'#0C4A3A',9); a.brow(308,216,28,1,4,'#0C4A3A',9); a.nose(306); a.line('M236 344 Q258 356 284 336','#B3122E',7)
    a.out('M160 262 Q150 130 256 118 Q362 130 352 262 Q340 200 300 172 Q290 214 262 176 Q240 226 212 176 Q176 206 160 262Z',a.lin('#7CFFB2','#2AA874'))
    a.out('M170 112 L186 42 Q256 20 326 42 L342 112 Q256 84 170 112Z',a.lin('#FFFFFF','#D6E4DE')); cross(a,256,68,20)
    a.line('M452 60 V470','#C9D6DC',9); a.out('M418 64 H486 L480 160 Q452 184 424 160Z',a.lin('#CFF3FF','#58B8F0'),6,opacity=.95); a.line(f'M452 180 Q470 300 {390+w} 330 T300 420','#7CFFB2',6)
    a.ell(452,196+t*60,5,9,'#7CFFB2'); return a
def nick(t):
    a=Art(t=t); a.aura('#FFE0B0',.4); a.open(transform=f'rotate({-9+wob(t,2)} 256 260)')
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
    a=Art(t=t); a.aura('#FF6A2A',.45); w=wob(t,8)
    a.out(f'M262 90 Q300 10 {410+w} 34 Q{470+w} 70 {450+w} 190 Q{420+w} 130 370 130 Q320 120 262 130Z',a.lin('#FF4A3C','#8C0A20'))
    a.out('M20 520 Q30 410 150 388 L362 388 Q482 410 492 520Z',a.lin('#A3A9B8','#3B3F52'))
    for k in(-1,1): a.out(f'M{256+k*110} 392 Q{256+k*236} 380 {256+k*236} 486 Q{256+k*170} 520 {256+k*104} 480Z',a.lin('#D6DCE8','#555B70')); a.ell(256+k*172,440,26,24,'#8A4A22',stroke=INK,stroke_width=5)
    d='M146 230 Q138 84 256 72 Q374 84 366 230 L356 356 Q306 420 256 432 Q206 420 156 356Z'; a.out(d,a.lin('#E6EAF2','#7A8096','#4A4F64')); a.shade(d,'M280 60 Q300 260 256 440 L400 440 L400 60Z','#14102A',.5)
    a.out('M242 72 H270 L266 220 H246Z',a.lin('#FFC27A','#A3541C'),5); a.path('M158 224 Q256 190 354 224 L346 282 Q256 256 166 282Z',INK,stroke=INK,stroke_width=8)
    for k in(-1,1): a.glow(256+k*50,248,40+6*wob(t),'#FF4A1C',.9); a.path(f'M{256+k*20} 256 L{256+k*76} 234 L{256+k*72} 256 Q{256+k*44} 266 {256+k*20} 256Z','#FFD65A')
    for x in(200,228,256,284,312): a.line(f'M{x} 306 L{256+(x-256)*.8} 380',INK,8)
    for x,y,r in((180,150,16),(330,170,20),(322,330,14),(190,330,11),(214,110,9)): a.out(f'M{x-r} {y} Q{x-r*.6} {y-r} {x} {y-r*.8} Q{x+r} {y-r*.5} {x+r} {y+r*.2} Q{x+r*.4} {y+r} {x-r*.3} {y+r*.8}Z','#9C3C18',4)
    return a
def bruise(t):
    a=Art(t=t); a.aura('#8A5CFF',.45); a.out('M10 520 Q20 400 140 372 L372 372 Q492 400 502 520Z',a.lin('#A77BF0','#4A2A94')); a.line('M256 420 V520 M120 470 Q190 500 244 470 M392 470 Q322 500 268 470','#3A1E78',7)
    d='M140 220 Q130 90 256 88 Q382 90 372 220 Q392 300 360 350 Q320 408 256 408 Q192 408 152 350 Q120 300 140 220Z'
    a.out(d,a.rad('#D0A8FF','#9060E0','#4E2AA0',cx=.35,cy=.3,r=.8)); a.shade(d,'M300 70 Q330 260 250 420 L420 420 L420 70Z','#1C0A50',.5)
    a.ell(186,322,34,22,'#8FBF4A',opacity=.55); a.ell(176,140,30,18,'#4A6AE0',opacity=.5)
    a.out('M134 148 Q256 104 378 148 L380 186 Q256 140 132 186Z',a.lin('#FF5A5A','#B00C22')); a.out(f'M372 160 L{446+wob(t,8)} 118 L{440+wob(t,8)} 170 L{456+wob(t,6)} 218Z','#D9152B')
    a.brow(204,220,36,-1,16,sw=18); a.eye(208,252,32,22,'#FFC83D',-1,-6,shut=blink(t),lash=False)
    a.ell(314,250,48,40,a.rad('#1E2A80','#3A4AC0',('#6A5AE0',0))); a.line('M280 250 Q314 268 350 246',INK,10); a.line('M284 266 Q314 282 344 264','#1C1450',6)
    a.out('M232 270 Q256 250 282 272 Q300 306 276 312 Q254 302 236 314 Q216 306 232 270Z',a.lin('#A77BF0','#6A40C0'),6)
    a.out('M192 344 Q258 330 326 340 Q318 380 256 384 Q206 382 192 344Z','#2A0A30',6)
    for x in(204,228,276,300): a.rect(x,342,20,18,'#FFF6E0',3,stroke=INK,stroke_width=3)
    a.out('M326 296 l40 -14 l8 20 l-40 14Z','#F2D0A8',4); return a
def rat(t):
    a=Art(t=t); a.aura('#2AFF9A',.4)
    for k in(-1,1): a.ell(256+k*142,128,86,84,a.lin('#7A7480','#3C3844'),stroke=INK,stroke_width=8); a.ell(256+k*140,134,54,54,a.rad('#FFA8C0','#C04A74'))
    a.out('M50 520 Q70 400 190 372 L322 372 Q442 400 462 520Z',a.lin('#3A2436','#140A16'))
    d='M150 190 Q180 96 256 92 Q332 96 362 190 Q380 280 330 340 Q300 392 256 400 Q212 392 182 340 Q132 280 150 190Z'
    a.out(d,a.lin('#A8A2B0','#5A5464')); a.shade(d,'M280 80 Q300 260 256 410 L400 410 L400 80Z','#14102A',.5)
    a.path('M236 92 Q256 150 276 92 L300 120 L256 96 L212 120Z','#2C2834')
    for x,s in((204,-1),(308,1)): a.glow(x,226,62+8*wob(t),'#3CFFA0',.8); a.eye(x,226,38,34,'#22D488',s,6,pupil='swirl',white='#CFFFE4',lash=False)
    a.brow(202,176,36,-1,14,sw=14); a.brow(310,176,36,1,14,sw=14)
    a.out('M214 284 Q256 258 298 284 Q314 330 256 344 Q198 330 214 284Z',a.lin('#E6E0EA','#A39CB0'),6); a.out('M236 278 Q256 264 276 278 Q270 298 256 300 Q242 298 236 278Z','#FF7AA0',5)
    a.out('M244 336 H268 V362 H244Z','#FFFDF0',4); a.line('M256 338 V360',INK,3)
    for k in(-1,1):
        for y in(-12,4,20): a.line(f'M{256+k*52} {306+y*.5} Q{256+k*120} {296+y} {256+k*184} {292+y*2.2+wob(t,5)}','#F2ECF6',4)
    a.out('M196 368 Q222 470 256 520 Q290 470 316 368 Q300 420 256 440 Q212 420 196 368Z',a.lin('#4A3440','#1C0E18')); a.line('M196 404 Q256 470 316 404','#FFC83D',7); a.out('M248 440 H264 V456 H280 V472 H264 V506 H248 V472 H232 V456 H248Z','#FFC83D',4); return a
def needle(t):
    a=Art(t=t); a.aura('#FF5A8A',.45); a.out('M128 230 Q110 80 256 74 Q402 80 384 230 Q400 330 372 400 L140 400 Q112 330 128 230Z',a.lin('#3A3048','#120A1C'))
    a.neck(SK(a,*PALE)); a.out('M70 520 Q90 432 206 410 L256 444 L306 410 Q422 432 442 520Z',a.lin('#FFFFFF','#CDBFCB')); a.out('M206 410 L256 444 L306 410 L300 392 L256 424 L212 392Z','#E0182D',5)
    d=a.head(SK(a,*PALE)); a.blush(a=.3); s=blink(t)
    a.eye(204,262,34,29,'#FF2A5C',-1,14,lid=.3,shut=s,pupil='slit'); a.eye(308,262,34,29,'#3CA8FF',1,14,lid=.3,shut=s,pupil='slit')
    a.brow(202,214,30,-1,10,sw=8); a.brow(310,214,30,1,10,sw=8); a.nose(308); a.line('M222 340 Q262 368 300 330','#C0102A',8); a.path('M288 342 l6 17 l8 -20Z','#FFFFFF')
    a.out('M160 268 Q148 126 256 114 Q364 126 352 268 L330 192 L318 232 L290 176 L256 214 L222 176 L194 232 L182 192Z',a.lin('#5A4C70','#1C1228'))
    a.line('M196 150 Q240 128 290 142','#9A8CC0',7,opacity=.8); a.out('M158 116 L170 40 Q256 14 342 40 L354 116 Q256 84 158 116Z',a.lin('#FFFFFF','#D9CCD6')); cross(a,256,66,22)
    a.open(transform=f'translate(0 {wob(t,5)}) rotate(28 430 300)'); a.rect(408,190,44,170,a.lin('#E8FAFF','#A8D8EE'),8,stroke=INK,stroke_width=6,opacity=.95); a.rect(412,250,36,106,'#E0182D',4); a.line('M418 212 h14 M418 236 h14 M418 260 h14 M418 284 h14','#14060A',4)
    a.rect(398,356,64,14,'#C9D0DC',4,stroke=INK,stroke_width=5); a.line('M430 370 V420','#C9D0DC',12); a.rect(406,418,48,14,'#C9D0DC',5,stroke=INK,stroke_width=5); a.line('M430 190 V96','#F0F6FF',6); a.close()
    a.glow(484,100+wob(t,5),24,'#FFFFFF',.9); return a
def systolic(t):
    a=Art(t=t); a.aura('#C0102A',.5); w=wob(t,4)
    a.out(f'M{20-w} 520 Q40 330 {86-w} 206 Q170 260 196 400 L316 400 Q342 260 {426+w} 206 Q472 330 {492+w} 520Z',a.lin('#3A0A1C','#12030A')); a.path(f'M{98-w} 236 Q176 290 206 420 L230 520 L120 520 Q80 380 {98-w} 236Z',a.lin('#E0182D','#5A0414')); a.path(f'M{414+w} 236 Q336 290 306 420 L282 520 L392 520 Q432 380 {414+w} 236Z',a.lin('#B00C22','#3A020C'))
    a.neck(SK(a,*PALE)); a.out('M206 410 L256 432 L306 410 L330 520 L182 520Z',a.lin('#FFFFFF','#D0C4D0')); a.out('M216 416 L256 440 L296 416 L300 454 L256 440 L212 454Z','#14060A',5); a.glow(256,440,30,'#FF2A3C',.8); a.ell(256,440,13,13,'#FF2A3C',stroke=INK,stroke_width=4)
    d=a.head(SK(a,*PALE),'M172 210 Q168 112 256 108 Q344 112 340 210 Q340 290 316 344 Q290 396 256 412 Q222 396 196 344 Q172 290 172 210Z')
    a.path('M186 300 Q206 330 206 360 Q186 330 186 300Z M326 300 Q306 330 306 360 Q326 330 326 300Z','#7A4A60',opacity=.45)
    s=blink(t); a.eye(208,254,32,20,'#E0182D',-1,6,lid=.75,shut=s,lash=False); a.eye(304,254,32,20,'#E0182D',1,6,lid=.75,shut=s,lash=False)
    a.brow(206,218,34,-1,10,sw=12); a.brow(306,206,34,1,4,sw=12); a.nose(312); a.line('M218 352 Q250 360 296 344','#7A0A20',7); a.path('M230 353 l6 20 l7 -18Z M272 352 l7 18 l6 -21Z','#FFFFFF',stroke=INK,stroke_width=2)
    a.out('M158 246 Q138 96 256 84 Q374 96 354 246 L340 190 Q318 142 256 196 Q194 142 172 190Z',a.lin('#3C2C44','#0E060E')); a.path('M160 214 Q160 160 186 134 Q172 176 172 206Z M352 214 Q352 160 326 134 Q340 176 340 206Z','#CFC6D6'); a.line('M206 128 Q250 100 304 124','#7A6A8A',7,opacity=.7)
    a.out(f'M404 {386+w} Q404 {452+w} 440 {456+w} Q476 {452+w} 476 {386+w}Z',a.lin('#FFE4E8','#C0102A','#7A0414'),5,opacity=.95); a.line(f'M440 {456+w} V{500+w} M418 {502+w} H462','#F2E4EA',7); return a
def tourniquet(t):
    a=Art(t=t); a.aura('#FF2A3C',.4); w=wob(t,5)
    a.out('M110 520 Q70 200 160 100 Q256 20 352 100 Q442 200 402 520Z',a.lin('#3A2A38','#0E060C')); a.out('M146 262 Q140 96 256 90 Q372 96 366 262 Q370 380 310 420 L202 420 Q142 380 146 262Z',a.lin('#FFFFFF','#C9BCC8'))
    a.head(SK(a),'M178 220 Q176 140 256 138 Q336 140 334 220 Q334 292 312 336 Q288 376 256 388 Q224 376 200 336 Q178 292 178 220Z')
    s=blink(t); a.eye(212,266,29,21,'#B00C22',-1,10,lid=.6,shut=s); a.eye(300,266,29,21,'#B00C22',1,10,lid=.6,shut=s); a.brow(210,230,28,-1,14,sw=9); a.brow(302,230,28,1,14,sw=9); a.nose(312); a.line('M230 348 Q256 340 284 348','#8C0A20',8)
    a.out('M150 176 Q256 126 362 176 L364 218 Q256 164 148 218Z',a.lin('#FF4A5C','#A30A20')); a.out(f'M356 186 Q{420+w} 130 {462+w} 156 Q{430+w} 180 {470+w} 226 Q{410+w} 226 356 204Z','#D9152B')
    a.out('M60 440 Q160 398 256 452 Q352 398 452 440 L462 492 Q350 452 256 500 Q162 452 50 492Z',a.lin('#FF3B4C','#8C0A20')); a.out('M222 440 H290 V506 H222Z',a.lin('#FFE38A','#C98A14')); a.rect(238,456,36,34,'#5A0414',3,stroke=INK,stroke_width=4); a.line('M256 440 V478','#FFF3C0',7)
    return a
def plasma(t):
    a=Art(t=t); a.aura('#FFC83D',.45)
    for k in(-1,1):
        for y,r in((190,46),(256,42),(318,38),(374,34)): a.ell(256+k*(128+(y%3)*3),y,r,32,a.lin('#FFF0C0','#D8A02C'),stroke=INK,stroke_width=7); a.line(f'M{256+k*128-16} {y+4} q16 14 32 0','#B87A14',5)
    a.out('M40 520 Q60 420 180 396 L332 396 Q452 420 472 520Z',a.lin('#4A7AF0','#1C2C80')); a.line('M110 440 L150 520 M402 440 L362 520','#FFC83D',8)
    a.neck(SK(a)); 
    for y,w in((408,50),(440,60),(474,54)): a.out(f'M{256-w} {y} Q{256-w*.5} {y+36} 256 {y+16} Q{256+w*.5} {y+36} {256+w} {y} Q256 {y-20} {256-w} {y}Z',a.lin('#FFFFFF','#D6D6EE'),5)
    a.head(SK(a)); a.blush(a=.55); s=blink(t); a.eye(206,256,33,28,'#3C8CFF',-1,2,shut=s); a.eye(306,256,33,28,'#3C8CFF',1,2,shut=s); a.brow(202,208,32,-1,-8,'#A8741C',10); a.brow(310,200,32,1,-8,'#A8741C',10); a.nose(306); a.ell(320,322,5,5,INK)
    a.out('M214 334 Q256 352 304 326 Q296 380 254 378 Q222 372 214 334Z','#7A0A24',6); a.path('M222 340 Q256 354 298 334 L294 346 Q256 364 228 350Z','#FFFFFF')
    a.out('M140 214 Q120 60 256 50 Q392 60 372 214 Q350 150 316 142 Q286 176 256 140 Q226 176 196 142 Q162 150 140 214Z',a.lin('#FFF6D6','#E0A834')); a.line('M190 98 Q250 66 320 92 M176 130 Q180 118 196 110','#FFFFFF',8,opacity=.8)
    r=-28+wob(t,16); a.open(transform=f'rotate({r} 430 470)'); a.line('M430 480 V250','#FFFDF0',9); a.rect(420,440,20,56,'#8A4A22',6,stroke=INK,stroke_width=5); a.close()
    for k,(x,y) in enumerate(((444,110),(66,120),(470,186))): a.text(x,y+wob(t+k/3,9),'♪♫♩'[k],54,'#FFE38A'); 
    return a
def twins(t):
    a=Art(t=t); a.glow(170,250,220,'#FFC83D',.45); a.glow(350,250,220,'#FF2A3C',.5)
    for x,side,h1,h2,ir,sk,top in((336,1,'#FF6A5A','#A30A20','#FFB01C',('#FFE4D2','#F2B59F'),('#D9152B','#5A0414')),(172,-1,'#FFE88A','#D8941C','#E0182D',('#FFF6F0','#E0C4C8'),('#FFC83D','#8A5A10'))):
        y=8+wob(t+(.5 if side>0 else 0),5); a.open(transform=f'translate(0 {y})')
        a.out(f'M{x-112} 530 Q{x-96} 410 {x-34} 388 L{x+34} 388 Q{x+96} 410 {x+112} 530Z',a.lin(*top))
        p=' '.join(f'{"M" if k==0 else "L"}{x+(136 if k%2==0 else 104)*math.cos(k*math.pi/13+math.pi*.92):.0f} {236+(132 if k%2==0 else 104)*math.sin(k*math.pi/13+math.pi*.92):.0f}' for k in range(16)); a.out(p+'Z',a.lin(h1,h2))
        d=f'M{x-78} 230 Q{x-78} 158 {x} 156 Q{x+78} 158 {x+78} 230 Q{x+76} 320 {x} 362 Q{x-76} 320 {x-78} 230Z'; a.out(d,a.lin(*sk)); a.shade(d,f'M{x+30} 140 Q{x+40} 260 {x} 370 L{x+100} 370 L{x+100} 140Z')
        s=blink(t) if side>0 else blink((t+.5)%1); a.eye(x-32,258,24,25,ir,-1,6,shut=s,lash=False); a.eye(x+34,258,24,25,ir,1,6,shut=s,lash=False)
        for k in(-1,1): a.ell(x+k*48,292,16,9,'#FF5A78',opacity=.45)
        a.out(f'M{x-24} 306 Q{x} 316 {x+26} 302 Q{x+18} 336 {x} 336 Q{x-18} 334 {x-24} 306Z','#6A0A1C',5); a.path(f'M{x-14} 311 l7 12 l6 -10Z M{x+6} 312 l7 10 l5 -13Z','#FFFFFF')
        q=f'M{x-84} 240 Q{x-86} 146 {x} 142 Q{x+86} 146 {x+84} 240 L{x+58} 196 L{x+40} 222 L{x+14} 184 L{x-12} 218 L{x-38} 186 L{x-60} 224Z'; a.out(q,a.lin(h1,h2))
        a.close()
    a.out('M222 442 Q256 414 292 442 Q300 484 256 492 Q214 484 222 442Z',a.lin('#FFE4D2','#F2B59F'),6); cross(a,256,456,20); return a
def haemoglobin(t):
    a=Art(t=t); a.aura('#FF5A3C',.5)
    for x,y,r in((128,120,66),(384,120,66),(256,78,74),(104,226,54),(408,226,54)): a.ell(x,y,r,r*.92,a.rad('#FF6A5A','#B00C22','#5A0414',cx=.35,cy=.3,r=.8),stroke=INK,stroke_width=8); a.ell(x,y,r*.4,r*.32,'#5A0414',opacity=.45)
    a.out('M20 520 Q50 410 180 386 L332 386 Q462 410 492 520Z',a.lin('#E0283C','#7A0A1C')); a.neck(SK(a,'#F6C49C','#D08A62')); a.out('M176 416 L200 520 L312 520 L336 416 Q256 474 176 416Z',a.lin('#FFFFFF','#DCD0D0')); a.path('M256 512 Q218 484 236 462 Q250 454 256 470 Q262 454 276 462 Q294 484 256 512Z','#E0182D',stroke=INK,stroke_width=5)
    a.head(SK(a,'#F9CFA8','#D99A70'),'M156 230 Q154 122 256 120 Q358 122 356 230 Q360 310 326 352 Q296 388 256 392 Q216 388 186 352 Q152 310 156 230Z'); a.blush(314,'#FF4A5C',74,.6)
    s=blink(t); a.eye(204,264,30,24,'#E08A14',-1,0,shut=s); a.eye(308,264,30,24,'#E08A14',1,0,shut=s); a.brow(202,222,32,-1,-6,'#5A0414',12); a.brow(310,222,32,1,-6,'#5A0414',12); a.nose(306,c='#9A4A2C')
    a.out('M200 326 Q256 346 312 326 Q302 376 256 376 Q210 376 200 326Z','#7A0A1C',6); a.path('M208 332 Q256 350 304 332 L300 346 Q256 362 212 346Z','#FFFFFF')
    a.out('M150 236 Q150 112 256 108 Q362 112 362 236 Q340 160 256 160 Q172 160 150 236Z',a.lin('#C0182E','#5A0414'))
    for k in(-1,1): a.ell(256+k*108,322,14,18,'#FFC83D',stroke=INK,stroke_width=5)
    a.open(transform=f'rotate({12+wob(t,5)} 440 480)'); a.line('M440 500 V230','#B9C0CC',15); a.line('M440 500 V230','#F2F6FF',5); a.out('M400 176 Q400 236 440 238 Q480 236 480 176Z',a.lin('#DCE2EC','#7A8296')); a.ell(440,176,40,14,'#E0182D',stroke=INK,stroke_width=6); a.close()
    for k in range(3): a.line(f'M{418+k*20} {128-t*24} q12 -16 0 -32 q-10 -14 2 -28','#FFFFFF',6,opacity=.55*(1-t*.6))
    return a
def aorta(t):
    a=Art(t=t); a.aura('#FFB01C',.45)
    a.out('M10 520 Q30 400 160 380 L352 380 Q482 400 502 520Z',a.lin('#B00C22','#3A0410')); 
    for x in range(30,500,46): a.ell(x,452+abs(x-256)*.12,27,24,'#FFFFFF',stroke=INK,stroke_width=5); a.ell(x+4,456+abs(x-256)*.12,5,8,INK)
    for x,h,s in((176,20,-1),(256,-8,0),(336,20,1)): a.out(f'M{x-24} 150 L{x-24+s*14} {40+h} Q{x+s*14} {20+h} {x+24+s*14} {40+h} L{x+24} 150Z',a.lin('#FF5A5A','#A30A20')); a.ell(x+s*14,40+h,24,12,'#5A0414',stroke=INK,stroke_width=6)
    a.head(SK(a,'#C98A62','#8A5236')); s=blink(t); a.eye(206,250,31,19,'#FFC83D',-1,6,lid=.6,shut=s,lash=False); a.eye(306,250,31,19,'#FFC83D',1,6,lid=.6,shut=s,lash=False); a.brow(204,214,36,-1,14,sw=14); a.brow(308,214,36,1,14,sw=14); a.nose(306,c='#4A2014')
    a.out('M164 270 Q176 330 214 322 Q256 306 298 322 Q336 330 348 270 Q366 420 306 474 Q256 512 206 474 Q146 420 164 270Z',a.lin('#2C1A24','#0E060C'))
    for y in(372,404,436): 
        for x in(-1,0,1): a.ell(256+x*36,y,15,11,'#4A3040'); 
    a.rect(188,414,136,12,'#FFC83D',4,stroke=INK,stroke_width=4); a.line('M226 344 Q256 336 286 344','#C0392B',9)
    a.out('M140 210 L126 118 L190 150 L256 96 L322 150 L386 118 L372 210 Q256 166 140 210Z',a.lin('#FFF0A0','#E0981C')); a.path('M144 200 Q256 156 368 200 L366 186 Q256 142 146 186Z','#B87414')
    for x,y,c in((256,140,'#FF2A48'),(184,170,'#3CFFA0'),(328,170,'#3CA8FF')): a.glow(x,y,28+7*wob(t+x/300),c,.9); a.ell(x,y,11,13,c,stroke=INK,stroke_width=4)
    return a
def bypass(t):
    a=Art(t=t); a.aura('#5AD0FF',.4); a.out('M50 520 Q70 420 190 394 L322 394 Q442 420 462 520Z',a.lin('#3CC49A','#0E5A50')); a.neck(SK(a)); a.out('M206 402 L256 470 L306 402 L286 392 L256 436 L226 392Z','#0E5A50',5)
    a.head(SK(a)); s=blink(t); a.eye(206,250,28,18,'#3C9CE0',-1,0,lid=.5,shut=s,lash=False); a.eye(308,250,28,18,'#3C9CE0',1,0,lid=.5,shut=s,lash=False); a.nose(300)
    for k in(-1,1): a.out(f'M{256+k*14} 214 Q{256+k*56} 188 {256+k*92} 212 Q{256+k*56} 212 {256+k*16} 230Z','#FFFFFF',5)
    a.out('M160 280 Q172 330 256 318 Q340 330 352 280 Q366 380 316 424 Q256 462 196 424 Q146 380 160 280Z',a.lin('#FFFFFF','#C9D0DC')); a.line('M196 350 q10 40 26 58 M256 352 v68 M316 350 q-10 40 -26 58','#A8B0C4',5); a.line('M222 338 Q256 352 290 334','#8C2A3C',7)
    a.out('M146 220 Q140 84 256 78 Q372 84 366 220 Q256 156 146 220Z',a.lin('#FFFFFF','#CBD6E0')); a.line('M144 196 Q256 132 368 196','#5A6478',16)
    g=.55+.45*abs(wob(t/2+.25)); a.ell(256,140,38,36,a.lin('#DCE4F0','#6A748A'),stroke=INK,stroke_width=7); a.glow(256,140,90,'#FFFFFF',.8*g); a.ell(256,140,20,19,'#FFFFFF')
    a.open(transform=f'rotate({20+wob(t,7)} 440 420)'); a.rect(428,320,24,160,a.lin('#DCE2EC','#7A8296'),8,stroke=INK,stroke_width=6); a.out('M428 324 Q424 220 466 186 Q470 270 452 324Z',a.lin('#FFFFFF','#A8B4C8'),6); a.close()
    for k in range(3): a.line(f'M{30-t*20} {300+k*40} h{70-k*14}','#BFEFFF',7,opacity=.7)
    return a
def leucocyte(t):
    a=Art(t=t); a.aura('#C08AFF',.5); w=wob(t,5)
    a.out(f'M126 230 Q110 80 256 70 Q402 80 386 230 Q{440+w} 360 {420+w} 520 L{92-w} 520 Q{72-w} 360 126 230Z',a.lin('#FFFFFF','#B8A0E0'))
    for x in(112,138,374,400): a.line(f'M{x} 260 Q{x+(w if x>256 else -w)*2} 380 {x} 510','#9A7CD0',6,opacity=.7)
    a.neck(SK(a,*PALE)); a.out('M90 520 Q120 440 206 420 Q256 470 306 420 Q392 440 422 520Z',a.lin('#8A4CE0','#2C1060'))
    for k,x in enumerate(range(186,336,24)): a.ell(x,432+18*math.sin((x-186)/144*3.14),10,10,'#FFFFFF',stroke=INK,stroke_width=4)
    a.head(SK(a,*PALE)); a.blush(a=.35); s=blink(t); a.eye(204,260,34,28,'#9A4CFF',-1,14,lid=.45,shut=s,pupil='slit'); a.eye(308,260,34,28,'#9A4CFF',1,14,lid=.45,shut=s,pupil='slit'); a.path('M176 288 Q204 304 234 290 Q204 296 176 288Z M336 288 Q308 304 278 290 Q308 296 336 288Z','#7A3CC0',opacity=.6)
    a.brow(202,212,30,-1,8,'#6A4A94',8); a.brow(310,206,30,1,8,'#6A4A94',8); a.nose(308); a.out('M230 342 Q246 332 256 338 Q266 332 284 340 Q264 362 230 342Z','#C0102A',4); a.ell(222,326,4,4,INK)
    a.out('M156 276 Q144 128 256 116 Q368 128 356 276 Q346 200 288 160 Q270 200 224 166 Q170 206 156 276Z',a.lin('#FFFFFF','#CDB8EE')); a.line('M190 160 Q230 132 280 138','#FFFFFF',9)
    a.out('M150 134 L134 34 L196 82 L256 10 L316 82 L378 34 L362 134 Q256 92 150 134Z',a.lin('#FFF0A0','#D8941C'))
    for x,y,c in((256,74,'#B45CFF'),(190,98,'#FF2A48'),(322,98,'#FF2A48')): a.glow(x,y,32+7*wob(t+x/200),c,.9); a.ell(x,y,12,14,c,stroke=INK,stroke_width=4)
    a.out(f'M430 {388+w} h50 l-8 44 q-17 18 -34 0Z',a.lin('#FFE38A','#B87414'),5); a.line(f'M455 {440+w} v44 m-20 4 h40','#FFC83D',8); a.ell(455,388+w,25,8,'#6AFF6A',stroke=INK,stroke_width=4); a.ell(448+t*10,372-t*30+w,6,6,'#6AFF6A',opacity=.9-t*.7); return a
def defibrillator(t):
    a=Art(t=t); z=1 if t>=.5 else 0; a.aura('#5AC8FF' if z else '#FFC83D',.55)
    for k in(-1,1):
        x=256+k*196; a.line(f'M{256+k*140} 330 Q{x+k*20} 390 {x} 300','#2A2430',18); a.rect(x-40,176,80,120,a.lin('#8A8494','#3A3444'),14,stroke=INK,stroke_width=8); a.rect(x-46,280,92,26,'#E0182D',8,stroke=INK,stroke_width=7); a.rect(x-22,150,44,34,'#5A5464',8,stroke=INK,stroke_width=7)
        if z:
            for q in(-1,1): a.path(f'M{x+q*20} 316 l{-10*q} 40 l{18*q} -4 l{-16*q} 50 l{34*q} -62 l{-18*q} 4 l{10*q} -28Z','#BFEFFF',stroke='#3CA8FF',stroke_width=4)
    a.rect(170,436,56,60,'#3A3444',10,stroke=INK,stroke_width=8); a.rect(286,436,56,60,'#3A3444',10,stroke=INK,stroke_width=8)
    d='M116 120 Q116 92 144 92 H368 Q396 92 396 120 V420 Q396 446 368 446 H144 Q116 446 116 420Z'; a.out(d,a.lin('#FFE88A','#E0981C'),9); a.shade(d,'M340 80 L300 460 H420 V80Z','#7A3A00',.4); a.line('M136 112 H330','#FFFFFF',9,opacity=.7)
    a.out('M206 92 Q206 48 256 48 Q306 48 306 92 L290 92 Q290 66 256 66 Q222 66 222 92Z','#5A5464',7)
    a.rect(144,124,224,170,a.lin('#0E2A24','#06140F'),16,stroke=INK,stroke_width=9); a.glow(256,206,130,'#3CFFA0',.35)
    G='#7CFFB2'
    if z: 
        for x in(204,308): a.line(f'M{x-22} 160 L{x+4} 182 L{x-22} 204' if x<256 else f'M{x+22} 160 L{x-4} 182 L{x+22} 204',G,11)
        a.line('M176 246 H214 L230 216 L250 274 L270 222 L284 246 H336',G,10)
    else:
        for x in(204,308): a.ell(x,180,17,24,G)
        a.line('M150 162 L228 150' if 0 else 'M176 150 L222 158 M336 150 L290 158',G,9); a.line('M186 246 Q256 286 326 246',G,10)
    a.ell(178,372,34,34,'#5A0414',stroke=INK,stroke_width=7); a.ell(178,368,26,26,a.rad('#FF8A7A','#E0182D',cx=.35,cy=.3)); 
    if z: a.glow(178,368,60,'#FF4A3C',.8)
    a.rect(236,340,130,38,'#14060A',8); 
    for k in range(5): a.rect(243+k*24,346,18,26,('#FF3B3B' if z or k<=t*8 else '#4A1420'),3)
    a.text(300,420,'CLEAR' if z else 'VIVE',30,'#5A2A00'); return a
def nosferatype(t):
    a=Art(t=t); a.aura('#7A4CFF',.35); a.out('M30 520 Q60 400 186 380 L326 380 Q452 400 482 520Z',a.lin('#2C1C38','#0A040E')); a.out('M186 380 Q110 330 96 250 Q160 330 220 392Z M326 380 Q402 330 416 250 Q352 330 292 392Z',a.lin('#4A2A5C','#120818'))
    for k in(-1,1): a.out(f'M{256+k*84} 240 Q{256+k*150} 150 {256+k*224} 116 Q{256+k*206} 230 {256+k*86} 306Z',a.lin('#C9C4D8','#7A7490')); a.path(f'M{256+k*98} 246 Q{256+k*150} 176 {256+k*204} 146 Q{256+k*182} 226 {256+k*100} 284Z',a.lin('#F07AA0','#7A2A54'))
    d='M172 200 Q164 60 256 56 Q348 60 340 200 Q346 290 312 344 Q286 400 256 410 Q226 400 200 344 Q166 290 172 200Z'; a.out(d,a.lin('#EDEAF6','#A39CBE')); a.shade(d,'M280 40 Q300 250 256 420 L390 420 L390 40Z','#1C1040',.5); a.ell(224,104,32,18,'#FFFFFF',opacity=.6); a.line('M222 156 q34 -10 68 0 M232 138 q24 -7 48 0','#8A84A4',4)
    for x,s in((210,-1),(302,1)): a.ell(x,240,46,38,a.rad('#2A1440','#3A2050',('#6A5A8A',0))); a.glow(x,240,46+7*wob(t),'#FFD23C',.8); a.eye(x,240,25,22,'#FFC81C',s,-8,lid=.1,pupil='slit',white='#FFF3B0',shut=blink(t),lash=False)
    a.brow(208,194,34,-1,16,sw=11); a.brow(304,194,34,1,16,sw=11); a.out('M244 250 Q256 240 268 250 L276 300 Q256 316 236 300Z',a.lin('#DAD6E8','#A39CBE'),5)
    a.out('M208 338 Q256 326 304 338 Q290 366 256 366 Q222 366 208 338Z','#2A0410',6); a.path('M240 338 l7 36 l8 -36Z M258 338 l7 36 l8 -36Z','#FFFFFF',stroke=INK,stroke_width=3)
    for k in(-1,1):
        for j in range(4): x=256+k*(66+j*30); y=470+((j+int(t*4))%2)*10; a.out(f'M{x-11} 520 L{x-11} {y} Q{x} {y-34} {x+11} {y} L{x+11} 520Z',a.lin('#EDEAF6','#A39CBE'),5); a.path(f'M{x-7} {y-6} L{x} {y-34} L{x+7} {y-6}Z','#2A1C34')
    return a
def donor(t):
    a=Art(t=t); a.aura('#FF1A2C',.65); a.ell(256,218,206,206,'none',stroke='#FFC83D',stroke_width=9)
    for k in range(24): g=k*math.pi/12+t*math.pi/12; a.line(f'M{256+214*math.cos(g):.0f} {218+214*math.sin(g):.0f} L{256+(246 if k%2 else 232)*math.cos(g):.0f} {218+(246 if k%2 else 232)*math.sin(g):.0f}','#FFD65A',7)
    w=wob(t,6); a.out(f'M120 236 Q104 56 256 48 Q408 56 392 236 Q{452+w} 380 {440+w} 520 L{72-w} 520 Q{60-w} 380 120 236Z',a.lin('#F0283C','#7A0818','#2C0208'))
    for x in(104,136,376,408): a.line(f'M{x} 270 Q{x+(w if x>256 else -w)*2} 400 {x} 512','#FF6A6A',5,opacity=.5)
    a.neck(SK(a,*PALE)); a.out('M112 520 Q140 436 214 420 L256 448 L298 420 Q372 436 400 520Z',a.lin('#FFFFFF','#E0C4CC')); a.rect(206,452,100,62,'#FFFDF6',8,stroke=INK,stroke_width=6); a.text(256,500,'O−',46,'#C0102A')
    a.head(SK(a,'#FFFFFF','#E6CCD4')); s=blink(t); a.eye(206,258,33,24,'#FF1A2C',-1,6,lid=.7,shut=s); a.eye(306,258,33,24,'#FF1A2C',1,6,lid=.7,shut=s); a.brow(204,216,30,-1,-2,'#7A0818',7); a.brow(308,216,30,1,-2,'#7A0818',7); a.nose(306); a.out('M232 344 Q246 336 256 341 Q266 336 280 344 Q256 360 232 344Z','#B00C22',4)
    for x in(200,312): a.path(f'M{x-5} 282 Q{x-9} 322 {x-2} 338 Q{x+8} 326 {x+5} 282Z','#E0182D'); y=346+t*50; a.path(f'M{x-1} {y-16} Q{x+9} {y+4} {x-1} {y+7} Q{x-11} {y+4} {x-1} {y-16}Z','#E0182D',opacity=1-t*.9)
    a.out('M152 280 Q138 120 256 108 Q374 120 360 280 Q344 190 256 142 Q168 190 152 280Z',a.lin('#FF4A5C','#8C0A1C')); a.glow(256,150,52+9*wob(t),'#FF2A48',1); a.path('M256 118 Q282 156 256 172 Q230 156 256 118Z','#FF2A3C',stroke=INK,stroke_width=5); return a
ALL=dict(clot=clot,embolus=embolus,ivy=ivy,nick=nick,scab=scab,bruise=bruise,rat=rat,needle=needle,systolic=systolic,tourniquet=tourniquet,plasma=plasma,twins=twins,haemoglobin=haemoglobin,aorta=aorta,bypass=bypass,leucocyte=leucocyte,defibrillator=defibrillator,nosferatype=nosferatype,donor=donor)
