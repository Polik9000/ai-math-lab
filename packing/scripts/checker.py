#!/usr/bin/env python3
"""Independent rigorous checker (shares no code with the optimiser).
All numbers are read as exact decimals/rationals; rotations are rational via t=tan(phi/2),
cos=(1-t^2)/(1+t^2), sin=2t/(1+t^2); irrational constants are enclosed by mpmath interval
arithmetic with 60 digits. A certificate is ACCEPTED only if, with interval lower bounds,
 (1) every pair of pieces has an edge line of one of them with the other piece entirely on
     the outer side (separating axis => disjoint interiors),
 (2) every vertex of every piece lies in the convex container.
'touch' = interval contains 0 with width <1e-50: cannot be decided by intervals (exact contacts).
For our own results touch is NOT allowed (--strict).

Certificate JSON: {"piece":"triangle|square|pentagon|hexagon|octagon","container":"circle|square|...",
 "size":"1","pieces":[{"x","y","s","turn","quarter"}]}  container centred at the origin (unless
 "corner":true: square with corner (0,0)), regular polygon containers have a horizontal bottom side.
Also reads Packing Arena files (packing-arena-record-1). Usage: checker.py [--strict] file..."""
import sys,json
from fractions import Fraction as F
from mpmath import iv, mpf, mp
iv.dps=60; mp.dps=60
SH={'triangle':3,'square':4,'pentagon':5,'hexagon':6,'heptagon':7,'octagon':8}
def I(f): f=F(f); return iv.mpf(f.numerator)/iv.mpf(f.denominator)
def num(s):
    try: return I(F(s))
    except ValueError:
        if not set(s)<=set('0123456789.+-*/() sqrtincop'): raise
        import re
        e=re.sub(r'\d+\.?\d*|\.\d+',lambda m:f"I('{m.group(0)}')",s)
        return eval(e,{'I':I,'sqrt':iv.sqrt,'sin':iv.sin,'cos':iv.cos,'pi':iv.pi,'__builtins__':{}})
def check(d):
    corner=d.get('corner',False)
    if 'case' in d:   # Packing Arena record
        c=d['best']['certificate']; piece,cont=d['case']['piece'],d['case']['container']; corner=cont=='square'
        u=c.get('unit','1'); P=[dict(p,s=u) for p in c['placements']]; size=c['side']; n=d['case']['n']
        if cont=='triangle': raise SystemExit('triangle container of Packing Arena not supported')
    else: piece,cont,size,P=d['piece'],d['container'],d['size'],d['pieces']; n=d['n']
    assert len(P)==n; k=SH[piece]; S=num(size); pi=iv.pi
    rest=pi/8 if k==8 else pi/4 if k==4 else iv.mpf(0)
    SR=1/(2*iv.sin(pi/k)); SA=1/(2*iv.tan(pi/k))
    bv=[(iv.cos(rest+2*pi*v/k),iv.sin(rest+2*pi*v/k)) for v in range(k)]
    be=[(iv.cos(rest+pi*(2*v+1)/k),iv.sin(rest+pi*(2*v+1)/k)) for v in range(k)]
    pcs=[];tot=iv.mpf(0)
    for p in P:
        s=num(p['s']); assert s.a>0; tot+=s
        t=num(p.get('turn','0'));q=1+t*t;c=(1-t*t)/q;sn=2*t/q
        for _ in range(int(p.get('quarter',0))%4): c,sn=-sn,c
        x,y=num(p['x']),num(p['y']); r=lambda w:(c*w[0]-sn*w[1],sn*w[0]+c*w[1])
        pcs.append((x,y,s,[(x+s*SR*a,y+s*SR*b) for a,b in map(r,bv)],[r(w) for w in be]))
    worst=None;touch=0;bad=[]
    def judge(lo_iv,what):
        nonlocal worst,touch
        a,b=mpf(lo_iv.a),mpf(lo_iv.b)
        if worst is None or a<worst: worst=a
        if a>=0: return
        if b>=0 and b-a<mpf(10)**-50: touch+=1
        else: bad.append((what,mp.nstr(a,8)))
    def mn(L):
        return iv.mpf([min(x.a for x in L),min(x.b for x in L)])
    for i,(x,y,s,V,E) in enumerate(pcs):
        if cont=='circle': g=mn([S*S-(a*a+b*b) for a,b in V])
        else:
            m=SH[cont];A=S/(2*iv.tan(pi/m));o=S/2 if corner else iv.mpf(0)
            g=mn([A-(iv.cos(-pi/2+2*pi*e/m)*(a-o)+iv.sin(-pi/2+2*pi*e/m)*(b-o)) for a,b in V for e in range(m)])
        judge(g,f'piece {i} outside')
    fl=[(float(p[0].mid),float(p[1].mid),float((p[2]*SR).mid)) for p in pcs]
    def axis(p,q): # best gap of q's vertices beyond an edge of p
        best=None
        for ex,ey in p[4]:
            g=mn([ex*(a-p[0])+ey*(b-p[1])-SA*p[2] for a,b in q[3]])
            if best is None or g.a>best.a: best=g
        return best
    for i in range(n):
        for j in range(i+1,n):
            dx=pcs[i][0]-pcs[j][0];dy=pcs[i][1]-pcs[j][1];rr=(pcs[i][2]+pcs[j][2])*SR
            if (dx*dx+dy*dy-rr*rr).a>0: continue       # circumscribed discs disjoint
            g=axis(pcs[i],pcs[j])
            if g.a<0:
                h=axis(pcs[j],pcs[i]); g=h if h.a>g.a else g
            judge(g,f'overlap {i},{j}')
    return dict(n=n,sum=tot,size=S,worst=worst,touch=touch,bad=bad)
if __name__=='__main__':
    a=sys.argv[1:];strict='--strict' in a;ok=True
    for f in a:
        if f.startswith('--'): continue
        r=check(json.load(open(f))); good=not r['bad'] and (not strict or r['touch']==0); ok&=good
        print(f"{'ACCEPTED' if good else 'REJECTED'} {f}: n={r['n']} sum of sides in [{mp.nstr(mpf(r['sum'].a),35)}, {mp.nstr(mpf(r['sum'].b),35)}]"
              f" container size {mp.nstr(mpf(r['size'].a),15)} min margin {mp.nstr(r['worst'],5)} undecided touches {r['touch']} violations {len(r['bad'])}"+(f" {r['bad'][:3]}" if r['bad'] else ''))
    sys.exit(0 if ok else 1)
