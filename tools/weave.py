"""Weaves hooks/daryanur.ts. Run it from anywhere: python3 tools/weave.py

Every cell of a grid is one knot, and a letter is its yarn:
border: K outline, R madder, D deep madder, N indigo, B sky, G gold, I ivory, V green;
field: H night indigo, M madder, m deep madder, n indigo, g gold, i ivory, t teal, b sky, r rose, o orange.
"""
import json
import math
import random
from pathlib import Path


def grid(w,h,c=None): return [[c]*w for _ in range(h)]
def paths(g):
    runs={}
    h,w=len(g),len(g[0]); used=grid(w,h,False)
    for y in range(h):
        for x in range(w):
            c=g[y][x]
            if c is None or used[y][x]: continue
            x2=x
            while x2<w and g[y][x2]==c and not used[y][x2]: x2+=1
            y2=y+1
            while y2<h and all(g[y2][i]==c and not used[y2][i] for i in range(x,x2)): y2+=1
            for yy in range(y,y2):
                for i in range(x,x2): used[yy][i]=True
            runs.setdefault(c,[]).append(f"M{x} {y}h{x2-x}v{y2-y}h{x-x2}z")
    return ''.join(f'<path class="{c}" d="{"".join(p)}"/>' for c,p in runs.items())
def stamp(g,art,x0,y0,key,fx=False,fy=False):
    rows=art.strip('\n').split('\n'); w=max(map(len,rows)); rows=[r.ljust(w,'.') for r in rows]
    if fx: rows=[r[::-1] for r in rows]
    if fy: rows=rows[::-1]
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch in key and 0<=y0+j<len(g) and 0<=x0+i<len(g[0]): g[y0+j][x0+i]=key[ch]

BUTA="""
.....oo...
....o..oo.
....o...oo
.....o..oo
......oooo
....ooaaoo
...oaabaao
..oaabcbao
.oaabcccbo
.oabccdcbo
.oabcdddco
.oabccdcbo
.oaabcccbo
..oaabbbao
...oaaaao.
....oooo..
.....ee...
...e.ee.e.
....eeee..
.....ee..."""
HORN="""
.ooo.....ooo.
oo.oo...oo.oo
o...oo.oo...o
o.o..ooo..o.o
ooo...o...ooo
.....ooo.....
....ooooo....
.....ooo.....
......o......"""
ROS="""
......o......
....oo.oo....
...obbobbo...
..obaabaabo..
.oobacccaboo.
.obaccoccabo.
obbbcodocbbbo
.obaccoccabo.
.oobacccaboo.
..obaabaabo..
...obbobbo...
....oo.oo....
......o......"""
def star8(dx,dy):
    s=min(max(dx,dy)*7, (dx+dy)*5)          # square + diamond = eight points
    return s/7
def medallion(g,cx,cy,W,H,pal):
    for y in range(cy-H,cy+H):
        for x in range(cx-W,cx+W):
            dx=int(abs(x+.5-cx)); dy=int(abs(y+.5-cy))
            r=max(dx, dx//2*2+(dy*4//3)//2*2-6, )   # stepped octagon
            e=max(r, dy-5)
            c=None
            if e<=W-4: c=pal['line']
            if e<=W-5: c=pal['a']
            if e<=W-7: c=pal['tick'] if (dx+dy)%4<2 else pal['a']
            if e<=W-8: c=pal['line']
            if e<=W-9: c=pal['b']
            s=star8(dx,dy)
            if s<=8: c=pal['line']
            if s<=7: c=pal['c']
            if s<=5: c=pal['line']
            if s<=4: c=pal['d']
            if s<=2: c=pal['e']
            if dx+dy==0: c=pal['line']
            t=star8(abs(dx-9),abs(dy-11))
            if e<=W-9 and s>9:
                if t<=3: c=pal['line']
                if t<=2: c=pal['e']
                if t<1: c=pal['a']
            if e==W-9 and (dx+dy)%3==0: c=pal['c']
            if abs(dx-dy)<1 and 8<s<=11: c=pal['e']
            if c: g[y][x]=c
    # latch hooks around the rim
    for k in (2,6,10):
        for sx in(-1,1):
            for sy in(-1,1):
                px=(W-4)-max(0,k-5)
                X=lambda n:cx+(n if sx>0 else -n-1)
                Y=lambda n:cy+(n if sy>0 else -n-1)
                for (a,b) in((px+1,k),(px+2,k),(px+2,k-1),(px+2,k-2)):
                    if 0<=X(a)<len(g[0]): g[Y(b)][X(a)]=pal['hook']

def mainborder(W,H,ground):
    g=grid(W,H,ground); cx=W//2; q=H//4
    P1=dict(line='K',a='R',tick='I',b='N',c='G',d='R',e='I',hook='G')
    P2=dict(line='K',a='B',tick='N',b='R',c='I',d='V',e='G',hook='I')
    medallion(g,cx,q,18,21,P1); medallion(g,cx,3*q,18,21,P2)
    for y,k in((q,'G'),(3*q,'I')):
        stamp(g,HORN,cx-6,y-27,{'o':k}); stamp(g,HORN,cx-6,y+18,{'o':k},fy=True)
    for y,fy in((2*q,False),(0,False),(H,False)):
        stamp(g,ROS,cx-6,y-6,{'o':'K','a':'G','b':'R','c':'I','d':'N'})
        for fx,x in((False,1),(True,W-11)):
            stamp(g,BUTA,x,y-10,{'o':'I','a':'R','b':'G','c':'N','d':'I','e':'V'},fx=fx)
    free=lambda x,y:0<=x<W and g[y%H][x]==ground
    for side in(-1,1):
        last=None
        for y in range(H):
            x=round(cx-.5+side*(13.5+5.5*math.cos(2*math.pi*y/q)))
            for xx in range(min(x,last if last is not None else x),max(x,last if last is not None else x)+1):
                if free(xx,y): g[y][xx]='V'
            last=x
            if y%8==4:
                for k,(a1,b1,c1) in enumerate(((1,0,'B'),(2,-1,'B'),(2,0,'G'),(3,-1,'I'),(-1,1,'B'),(-2,0,'G'),(-2,1,'B'),(-3,0,'I'))):
                    if free(x+side*a1,y+b1): g[(y+b1)%H][x+side*a1]=c1
    for y in range(H):
        for x in range(W):
            if y%5==2 and (x+y)%7==0 and 0<x<W-1 and all(g[(y+j)%H][x+i]==ground for i in(-1,0,1) for j in(-1,0,1)):
                g[y][x]='G'
                for i,j in((1,0),(-1,0),(0,1),(0,-1)): g[(y+j)%H][x+i]='R'
    return g
def medaxil(W,H,a,b):                                    # reciprocal trefoil guard
    tri="""
aaaaaaaaaaaaaaaa
aaaaaa.aa.aaaaaa
aaaaa......aaaaa
aaaaa......aaaaa
aaaaaa.aa.aaaaaa
aaaa........aaaa
aa............aa
................"""
    rows=[r.replace('.','b') for r in tri.strip().split('\n')]
    k={'a':a,'b':b}; n=len(rows)
    return [[k[rows[min(x,n-1)][y%16]] for x in range(W)] for y in range(H)]
def wave(W,H,a,b):                                       # running dog
    p="""
bbbbbbbb
abbbbbba
aabbbbaa
aaabbaaa
abaabaab
abbabaab
aabbbaaa
aaaaaaaa"""
    rows=p.strip().split('\n'); k={'a':a,'b':b}
    return [[k[rows[min(x,7)][y%8]] for x in range(W)] for y in range(H)]
def strip(H=160):
    line=lambda c,w=1:grid(w,H,c)
    edge=[line('K'),line('G'),line('K')]
    cols=[line('K',2),medaxil(8,H,'R','N'),*edge,mainborder(42,H,'D'),*edge,wave(8,H,'N','R'),line('K',2)]
    return [sum((c[y] for c in cols),[]) for y in range(H)]
def put(g,x,y,c):
    if 0<=int(y)<len(g) and 0<=int(x)<len(g[0]): g[int(y)][int(x)]=c
def disc(g,cx,cy,r,c):
    for y in range(int(cy-r),int(cy+r)+1):
        for x in range(int(cx-r),int(cx+r)+1):
            if (x-cx)**2+(y-cy)**2<=r*r+.5: put(g,x,y,c)
def flower(g,cx,cy,a,b,c,s=1):
    for dx,dy in((2,0),(-2,0),(0,2),(0,-2),(1,1),(-1,1),(1,-1),(-1,-1)): disc(g,cx+dx*s,cy+dy*s,s*.9,a)
    disc(g,cx,cy,s,b); put(g,cx,cy,c)
def tulip(g,cx,cy,th,a,b,c):           # a bud on the end of a branch
    for u in range(-1,9):
        w=[1,2,3,4,4,4,3,2,1,0][u+1]
        for v in range(-w,w+1):
            col=c if abs(v)==w or u in(-1,8) else (b if abs(v)<=w-2 and u>2 else a)
            put(g,round(cx+u*math.cos(th)-v*math.sin(th)),round(cy+u*math.sin(th)+v*math.cos(th)),col)
def branch(g,x,y,th,L,turn,c,leaf,depth=0):
    for s in range(int(L)):
        x+=math.cos(th); y+=math.sin(th); th+=turn; put(g,round(x),round(y),c); put(g,round(x+.6),round(y),c)
        if s%9==5: disc(g,x+3*math.cos(th+math.pi/2*(1 if s%18==5 else -1)),y+3*math.sin(th+math.pi/2*(1 if s%18==5 else -1)),1.2,leaf)
    return x,y,th
def lace(g,cx,cy,R,n=8):               # a round of branches, as in the corners of a Daryanur
    for k in range(n):
        th=2*math.pi*(k+.5)/n
        for sg in(1,-1):
            x,y,t=branch(g,cx+R*.16*math.cos(th),cy+R*.16*math.sin(th),th+sg*.25,R*.62,sg*.028,'g','t')
            tulip(g,x,y,t,'r' if k%2 else 'o','g','K')
            x,y,t=branch(g,cx+R*.34*math.cos(th),cy+R*.34*math.sin(th),th+sg*.95,R*.36,-sg*.06,'g','t')
            flower(g,x,y,'b' if sg>0 else 'i','r','g',1.4)
        flower(g,cx+R*.52*math.cos(th),cy+R*.52*math.sin(th),'t','g','r',2)
        th+=math.pi/n; tulip(g,cx+R*.72*math.cos(th),cy+R*.72*math.sin(th),th,'i','r','K')
        flower(g,cx+R*.40*math.cos(th),cy+R*.40*math.sin(th),'o','i','n',1.6)
    for y in range(int(cy-15),int(cy+16)):
        for x in range(int(cx-15),int(cx+16)):
            s=star8(abs(x-cx),abs(y-cy))
            if s<=12: put(g,x,y,'K')
            if s<=11: put(g,x,y,'r')
            if s<=7: put(g,x,y,'K')
            if s<=6: put(g,x,y,'g')
            if s<=3: put(g,x,y,'n')
def grow(mask,n):                      # widen a mask by n knots, corners kept square: clean stepped outlines
    H,W=len(mask),len(mask[0])
    for _ in range(n):
        mask=[[any(mask[min(H-1,max(0,y+b))][min(W-1,max(0,x+a))] for a in(-1,0,1) for b in(-1,0,1)) for x in range(W)] for y in range(H)]
    return mask
def paint(g,mask,c):
    for y,r in enumerate(mask):
        for x,v in enumerate(r):
            if v: g[y][x]=c
def daryanur():
    W,H=150,190; g=grid(W,H,'H'); q=lambda v,s:v//s*s
    lace(g,W,H,118,10)
    # stepped lakes of madder with a head on each of four sides, joined tip to tip
    lake=[[q(x,5)*1.22+q(y,5)*.98<=128 or (x<=11 and y<=H) or (y<=9 and x<=W) or (abs(q(abs(x-W+22),3))+q(y,3)<=18) or (abs(q(abs(y-H+26),3))+q(x,3)<=21) for x in range(W)] for y in range(H)]
    for n,c in((9,'K'),(8,'H'),(6,'K'),(5,'b'),(4,'n'),(3,'K'),(2,'i'),(1,'K')): paint(g,grow(lake,n),c)
    paint(g,lake,'M')
    inner=[[q(x,4)*1.24+q(y,4)*1.02<=78 for x in range(W)] for y in range(H)]
    for n,c in((7,'K'),(6,'g'),(4,'K'),(3,'n'),(1,'K')): paint(g,grow(inner,n),c)
    m7=grow(inner,6); m4=grow(inner,4)
    for y in range(H):
        for x in range(W):
            if m7[y][x] and not m4[y][x] and (x+y)//3%3==0: g[y][x]='r'
    paint(g,inner,'m')
    sub=grid(W,H,None); lace(sub,0,0,72,8)
    for y in range(H):
        for x in range(W):
            if inner[y][x] and sub[y][x]: g[y][x]=sub[y][x]
    for cx,cy in((W-22,0),(0,H-26)): lace_s(g,cx,cy)
    # sprays in the ground between lake and round
    rnd=random.Random(11)
    for _ in range(500):
        x,y=rnd.randrange(8,W-4),rnd.randrange(8,H-4)
        if all(g[jj][ii] in 'HM' and g[jj][ii]==g[y][x] for jj in range(max(0,y-6),min(H,y+7)) for ii in range(max(0,x-6),min(W,x+7))):
            th=rnd.random()*6.28; ex,ey,t=branch(g,x-4*math.cos(th),y-4*math.sin(th),th,8,.12,'g','t'); flower(g,ex,ey,rnd.choice('oibr' if g[y][x]!='M' else 'gib'),'g','K',1.2)
    return g
def lace_s(g,cx,cy):
    for k in range(4): tulip(g,cx+5*math.cos(k*math.pi/2),cy+5*math.sin(k*math.pi/2),k*math.pi/2,'b' if k%2 else 'g','i','K')
    flower(g,cx,cy,'g','r','i',2)

dark=dict(K='#150c10',R='#6b242b',D='#3a1219',N='#1c2c55',B='#42628a',G='#84663a',I='#8c7f6c',V='#2d4a3c',
          H='#141c38',M='#561a22',m='#3f1219',n='#24386a',g='#84663a',i='#8c7f6c',t='#2d5650',b='#42628a',r='#85323a',o='#8a5530')
light=dict(K='#8d6f66',R='#cf8f86',D='#dcb0a4',N='#93a3c6',B='#b3c6da',G='#d8b878',I='#f7ecda',V='#a3bcae',
           H='#e9dcc6',M='#e8c3b6',m='#dcb0a4',n='#b7c2d8',g='#dcc08a',i='#f7ecda',t='#b4ccc0',b='#c0d3e0',r='#dba49c',o='#e2bc98')
if __name__ == '__main__':
    st=strip(); SW,SH,N=len(st[0]),len(st),7; T=N*SH
    css=lambda p,v:''.join(f'.{k}{{fill:{c}}}' for k,c in p.items())+f'.v{{stop-color:{v}}}'
    field=''.join(f'<use href="#q" transform="translate({cx} 0) scale({a} {b})"/>' for cx in range(-600,601,300) for a in(1,-1) for b in(1,-1))
    # a lamp turned down over the middle, where the words are
    lamp='<linearGradient id="l">'+''.join(f'<stop offset="{o}" class="v" stop-opacity="{a}"/>' for o,a in((.1,0),(.22,.5),(.74,.5),(.9,0)))+'</linearGradient>'
    border=''.join(f'<use href="#b" y="{k*SH}"/>' for k in range(N))
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%"><style>{css(light,"#efe4d2")}@media (prefers-color-scheme: dark){{{css(dark,"#141a30")}}}@media (max-width: 1100px){{.side{{display:none}}}}</style>'
     f'<defs><g id="q" shape-rendering="crispEdges">{paths(daryanur())}</g><g id="b">{paths(st)}</g>{lamp}</defs><rect class="H" width="100%" height="100%"/>'
     f'<svg width="100%" height="100%" viewBox="-300 -190 600 380" preserveAspectRatio="xMidYMid slice">{field}</svg><rect width="100%" height="100%" fill="url(#l)"/>'
     f'<svg class="side" width="100%" height="100%" viewBox="0 0 {SW} {T}" preserveAspectRatio="xMaxYMid meet"><g transform="translate({SW} 0) scale(-1 1)"><rect class="K" width="{SW}" height="{T}"/>{border}</g></svg></svg>')
    Path(__file__).parent.parent.joinpath('hooks/daryanur.ts').write_text('// Woven by tools/weave.py. Edit that, not this.\nexport const DARYANUR = ' + json.dumps(svg) + '\n')
    print(f'{len(svg):,} of 131,072 characters')
