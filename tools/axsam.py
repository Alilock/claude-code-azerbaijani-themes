"""Paints hooks/axsam.ts and docs/axsam-night.svg. Run it from anywhere: python3 tools/axsam.py [tree seed]"""
import json
import math
import random
import re
import sys
from pathlib import Path

# Caspian night, painted in strokes. Units 1600x1000, horizon at HZ. Sky, sea, derricks in haze, moon path, shore.
R=random.Random(1909); HZ=232; MX=1492
U=R.uniform; out=[]; n=lambda v:('%.0f'%v)
class Bag:
    def __init__(s): s.d={}
    def add(s,cls,w,p): s.d.setdefault((cls,w),[]).append(p)
    def svg(s): return ''.join(f'<path class="{c}" stroke-width="{w}" d="{"".join(p)}"/>' for (c,w),p in s.d.items())
def q(x,y,dx,dy,bend): return f'M{n(x)} {n(y)}q{n(dx/2-dy*bend)} {n(dy/2+dx*bend)} {n(dx)} {n(dy)}'
# sky: strokes that run along slow contours, the way his hills and air flow
sky=Bag()
for _ in range(370):
    x,y=U(-20,1600),U(0,HZ-6); a=.16*math.sin(x/190+y/60)+.10*math.sin(x/70)
    L=U(34,96); t=y/HZ; near=math.exp(-(((x-MX)/210)**2+((y-104)/90)**2))
    c='s5' if R.random()<near*.75 else R.choice(['s1','s2','s2','s3'] if t<.45 else ['s2','s3','s3','s4'])
    sky.add(c,R.choice((3,4,5)),q(x,y,L*math.cos(a),L*math.sin(a),U(-.12,.12)))
# haze lying across the water line, over and under it
haze=Bag()
for _ in range(300):
    x=U(-60,1600); y=HZ+R.gauss(-4,22); haze.add(R.choice(('s4','s4','h','s3','s5')),R.choice((4,6,9)),q(x,y,U(50,170),U(-4,4),U(-.04,.04)))
# moon: dabs thrown loosely around a small disc, thinning outward
halo=Bag()
for i in range(120):
    r=20+abs(R.gauss(0,1))*44; a=U(0,2*math.pi); x,y=MX+r*1.25*math.cos(a),104+r*.8*math.sin(a); b=.16*math.sin(x/190+y/60)
    L=U(9,24); halo.add('m1' if r<34 else 'm2' if r<62 else 's5',R.choice((2,3)),q(x-L/2,y,L*math.cos(b),L*math.sin(b),U(-.1,.1)))
# derricks dissolving into the haze
rigs=Bag(); drip=Bag(); lamps=Bag()
def rig(x,h,c):
    b=HZ+4; hw=h*.17; tw=h*.045; j=lambda:U(-1.6,1.6)
    for k in range(3):                               # each leg is drawn more than once, never ruled
        for sd in(-1,1): rigs.add(c,R.choice((2,3)),f'M{n(x+sd*hw+j())} {n(b-U(0,h*.25))}Q{n(x+sd*(hw+tw)/2+2*j())} {n(b-h*.5)} {n(x+sd*tw+j())} {n(b-h+j())}')
    for t in(.28,.46,.62,.77,.9):
        l=hw+(tw-hw)*t; rigs.add(c,2,f'M{n(x-l+j())} {n(b-h*t+j())}L{n(x+l+j())} {n(b-h*t-U(2,9))}')
    rigs.add(c,3,f'M{n(x-tw-3)} {n(b-h)}h{n(tw*2+6)}')
    if R.random()<.6: lamps.add('m1',3,f'M{n(x)} {n(b-h-4)}h.1')
    for _ in range(int(h/4)):                       # reflections fall like wet paint
        xx=x+R.gauss(0,hw*.8); drip.add(R.choice(('d1','d2','d2')),R.choice((2,3,4)),f'M{n(xx)} {n(HZ+U(2,20))}q{n(U(-4,4))} {n(U(20,60))} {n(U(-3,3))} {n(U(40,h*1.7))}')
for x,h,c in((62,58,'r2'),(88,84,'r2'),(104,66,'r2'),(388,104,'r1'),(410,132,'r1'),(438,88,'r2'),(520,52,'r2'),(1076,50,'r2'),(1160,92,'r2'),(1182,122,'r1'),(1206,98,'r1'),(1330,140,'r1'),(1352,104,'r2'),(1384,72,'r2')): rig(x,h,c)
for x in range(-20,1620,9):
    if R.random()<.55: rigs.add('r2',3,f'M{x} {n(HZ-U(0,4))}h{n(U(6,20))}')
    if R.random()<.13: lamps.add('m2',2.4,f'M{x} {n(HZ-U(3,12))}h.1')
# sea: dabs that lengthen toward us, in three slow drifting layers
seas=[Bag(),Bag(),Bag()]
for i in range(930):
    t=R.random()**1.25; y=HZ+6+t*(1000-HZ); x=U(-60,1640); L=U(10,24)+t*U(26,78)
    w=R.choice((2,3)) if t<.35 else R.choice((3,4,5)); z=math.sin(x/150+y/38)+.6*math.sin(x/61-y/23)
    c='w4' if z>1.15 else 'w3' if z>.5 else 'w2' if z>-.5 else 'w1'
    if R.random()<.06: c='w5'
    seas[i%3].add(c,w,q(x,y,L,U(-2,2)-2*t*math.sin(x/90),U(.02,.10)*R.choice((1,1,-1))))
patch=Bag()
for _ in range(62):
    t=R.random(); cy=HZ+14+t*(1000-HZ); cx=U(-40,1640); edge=abs(cx-900)/900
    c=R.choice(('w2','t1','l0') if R.random()<.35+.5*edge else ('w1','w2'))
    for _ in range(6): patch.add(c,R.choice((5,7,9)),q(cx+U(-70,40),cy+R.gauss(0,9),U(40,110),U(-4,4),U(-.06,.06)))
# moon path
path=[Bag(),Bag()]
for i in range(330):
    t=R.random()**.9; y=HZ+3+t*560; s=7+t*38; x=MX+R.gauss(0,s*.55); L=U(6,13)+t*U(6,26)
    path[i%2].add('m1' if abs(x-MX)<s*.5 and R.random()<.75 else 'm2',2 if t<.3 else 3,q(x-L/2,y,L,U(-1,1),.06))
# gulls
gulls=Bag()
for x,y,s in((1398,300,9),(1432,322,7),(1420,352,11),(1372,378,8),(1560,330,10),(1538,366,7),(330,296,8),(366,318,6),(298,334,10)):
    gulls.add('g',2.2,f'M{n(x-s*1.3)} {n(y-s*.5)}q{n(s*.8)} {n(-s*.3)} {n(s*1.3)} {n(s*.5)}q{n(s*.5)} {n(-s*.9)} {n(s*1.3)} {n(-s*.7)}')
# low rocks with foam
rock=Bag(); foam=Bag()
for cx,cy,rw,rh in((1408,596,52,13),(1560,640,60,16),(1352,706,40,11)):
    for _ in range(70):
        a=U(0,math.pi); r=math.sqrt(R.random()); x,y=cx+rw*r*math.cos(a),cy-rh*r*math.sin(a); rock.add(R.choice(('k1','k1','k2')),4,q(x-8,y,U(10,20),U(-2,3),.1))
    for _ in range(34): foam.add(R.choice(('g','w5','m2')),2,q(cx+U(-rw,rw)*1.12,cy+abs(R.gauss(0,4)),U(6,16),U(-1,1),.1))
# shore: a tapestry of bushes, climbing to the right, dabs packed like knots
shore=[]
for cx,cy,rx,ry,pal in((1600,800,90,74,('k2','w3','l1')),(1500,852,84,62,('y1','y2','l1')),(1588,884,92,66,('o','y1','p')),(1424,906,74,50,('t','l2','w5')),(1512,934,92,56,('p','p2','o')),(1342,962,78,40,('y1','l1','t')),(1602,958,84,60,('t','y2','l2')),(1428,980,96,46,('y2','y1','o')),(1262,996,74,28,('l1','t','k2')),(1534,1004,80,46,('l2','p2','y1'))):
    b=Bag()
    for _ in range(34): a=U(0,2*math.pi); r=math.sqrt(R.random()); b.add(R.choice(('k1','k2')),13,q(cx+rx*r*math.cos(a)-7,cy+ry*r*math.sin(a)*.95,14,U(-4,4),.2))
    for _ in range(58):
        r=math.sqrt(R.random()); a=U(math.pi,2*math.pi); x,y=cx+rx*r*math.cos(a),cy+ry*.35+ry*1.15*r*math.sin(a); L=U(14,34)
        d=-math.pi/2+(x-cx)/rx*.75-.25; b.add(R.choice(pal[:2]+(pal[0],'k2')),R.choice((3,4,5)),q(x,y+L/2,L*math.cos(d),L*math.sin(d),U(-.25,.05)))
    for _ in range(44):
        a=U(math.pi*.9,2.1*math.pi); r=.35+.65*math.sqrt(R.random()); x,y=cx+rx*r*math.cos(a),cy+ry*.3+ry*1.1*r*math.sin(a); b.add(R.choice(pal+(pal[2],'l2')),R.choice((4,5,7)),f'M{n(x)} {n(y)}l{n(U(-3,3))} {n(U(1,4))}')
    shore.append(b.svg())
# a wind-bent Absheron tree, drawn as flames
tree=Bag()
def limb(x,y,a,L,d):
    steps=7; pts=[(x,y)]
    for i in range(steps): a-=.055+U(-.02,.02); x+=L/steps*math.cos(a); y+=L/steps*math.sin(a); pts.append((x,y))
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]): tree.add('k1',max(2,9-2*d),f'M{n(x0)} {n(y0)}L{n(x1)} {n(y1)}')
    if d<3:
        for i in(3,5,7): limb(*pts[i],a+U(.1,.75)*R.choice((1,-.35)),L*U(.5,.68),d+1)
    if d>=1:
        for px,py in pts[1:]:
            for _ in range(4):
                b=a+U(-.7,.5); r=U(0,24); tree.add(R.choice(('t','t','n1','l1','n2','k2','y2')),R.choice((2,3,4)),q(px+U(-14,14),py+U(-14,14),U(14,30)*math.cos(b),U(14,30)*math.sin(b),-.18))
R.seed(int(sys.argv[1]) if len(sys.argv)>1 else 4); limb(1590,850,-1.55,235,0)
pal_dark=dict(s1='#222c63',s2='#2b3473',s3='#3b3f83',s4='#4d4c90',s5='#6c6a9f',h='#5a5a9a',m1='#f4ecca',m2='#c9c3c9',r1='#8278b8',r2='#6b66a4',d1='#41438c',d2='#57539b',
 w1='#1d2a60',w2='#23386e',w3='#29467a',w4='#33568a',w5='#6468a8',t1='#235070',n1='#33568a',n2='#29467a',l0='#343577',g='#dfe3f2',k1='#1e1f4c',k2='#33336f',y1='#d8c98a',y2='#a9a88a',o='#d58a4a',p='#b8455a',p2='#8f3f72',t='#3f8a93',l1='#8d86c4',l2='#b3a9d6')
pal_light=dict(s1='#dcdcf0',s2='#e8e0ee',s3='#f1e3e2',s4='#f3e6d3',s5='#f8efcf',h='#e6d8e6',m1='#fffbe8',m2='#f3dfc0',r1='#a39cc9',r2='#b9b2d6',d1='#cdcbe4',d2='#dbcfe2',
 w1='#d0dbea',w2='#d7e0ec',w3='#dfe3f0',w4='#e7e3ef',w5='#f4efe6',t1='#c9e0e2',n1='#7f9cc4',n2='#97a6d2',l0='#dcd6ea',g='#ffffff',k1='#6f6aa6',k2='#8f8abc',y1='#e9cf7c',y2='#d9d3a0',o='#e0995a',p='#cf5a66',p2='#b0679a',t='#63aeb4',l1='#a59cd3',l2='#c9bfe4')
G=dict(dark=('#1d265a','#272f6c','#4a4a8c','#3d4085','#1d2d62','#18244f'),light=('#d9daf0','#e9e0ec','#f5e6d0','#efe2dc','#dbe2ee','#cfdde8'))
css=lambda p,g:''.join(f'.{k}{{stroke:{v}}}' for k,v in p.items())+''.join(f'.g{i}{{stop-color:{c}}}' for i,c in enumerate(g))+f'.o0{{stop-color:{p["m1"]};stop-opacity:.42}}.o1{{stop-color:{p["m1"]};stop-opacity:0}}'+f'.moon{{fill:{p["m1"]}}}'
anim='@keyframes a{from{transform:translate(-9px,0)}to{transform:translate(9px,2px)}}@keyframes b{from{transform:translate(8px,1px)}to{transform:translate(-8px,-1px)}}@keyframes c{from{opacity:.62}to{opacity:1}}@keyframes d{from{transform:rotate(-.5deg)}to{transform:rotate(.6deg)}}.a{animation:a 11s ease-in-out infinite alternate}.b{animation:b 14s ease-in-out infinite alternate}.e{animation:a 17s ease-in-out infinite alternate-reverse}.c{animation:c 6s ease-in-out infinite alternate}.f{animation:c 8s ease-in-out infinite alternate-reverse}.v{transform-origin:1594px 850px;animation:d 9s ease-in-out infinite alternate}'
svg=('<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%"><style>path{fill:none;stroke-linecap:round;stroke-linejoin:round}'+css(pal_light,G['light'])+'@media (prefers-color-scheme: dark){'+css(pal_dark,G['dark'])+'}'+anim+'@media (max-width: 1100px){.shore{display:none}}</style>'
 '<svg width="100%" height="100%" viewBox="0 0 1600 1000" preserveAspectRatio="xMaxYMid slice"><defs><linearGradient id="y" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="g0"/><stop offset=".55" class="g1"/><stop offset="1" class="g2"/></linearGradient><linearGradient id="z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="g3"/><stop offset=".16" class="g4"/><stop offset="1" class="g5"/></linearGradient><radialGradient id="h"><stop offset="0" class="o0"/><stop offset="1" class="o1"/></radialGradient></defs>'
 f'<rect width="1600" height="{HZ+1}" fill="url(#y)"/><rect y="{HZ}" width="1600" height="{1000-HZ}" fill="url(#z)"/>'
 f'<g opacity=".7">{sky.svg()}</g><ellipse cx="{MX}" cy="104" rx="190" ry="130" fill="url(#h)"/><g opacity=".6">{halo.svg()}</g><circle class="moon" cx="{MX}" cy="104" r="15"/>'
 f'<g opacity=".62">{rigs.svg()}</g>'
 f'<g opacity=".6">{patch.svg()}</g><g opacity=".4">{haze.svg()}</g>{lamps.svg()}'
 f'<g class="a" opacity=".8">{seas[0].svg()}</g><g class="b" opacity=".8">{seas[1].svg()}</g><g class="e" opacity=".8">{seas[2].svg()}</g><g opacity=".4">{drip.svg()}</g>'
 f'<g class="c">{path[0].svg()}</g><g class="f">{path[1].svg()}</g>{gulls.svg()}'
 f'<g class="shore">{rock.svg()}<g class="f">{foam.svg()}</g><g class="v">{tree.svg()}</g>{"".join(shore)}</g></svg></svg>')
svg=re.sub(r'(?<=\d) -','-',svg)
Path(__file__).parent.parent.joinpath('hooks/axsam.ts').write_text(
    '// Painted by tools/axsam.py. Edit that, not this.\nexport const AXSAM = ' + json.dumps(svg) + '\n')
# the same night for the README: always dark, always with its shore
night=svg.replace('width="100%" height="100%"','width="1440" height="900"',1).replace(css(pal_light,G['light']),css(pal_dark,G['dark']))
night=night.replace('@media (max-width: 1100px){.shore{display:none}}','')
Path(__file__).parent.parent.joinpath('docs/axsam-night.svg').write_text(night)
print(f'{len(svg):,} of 131,072 characters')
