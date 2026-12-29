"""For every improvement in best/: re-download the category page, compare, write exact certificate, run the
independent checker (strict), draw SVG, store in results/<cat>/<n>/ and rebuild results/summary.csv."""
import sys,os,math,json,subprocess,csv,time,colorsys
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H+'/scripts')
import parse_epc,checker
from run import CATS,recon,ulp,best,status
from mpmath import mpf,mp
from decimal import Decimal as D
NAME={3:'triangle',4:'square',5:'pentagon',0:'circle'}
def fresh(cat):
    os.makedirs(H+'/work/fresh',exist_ok=True);f=f'{H}/work/fresh/{cat}.html'
    subprocess.run(['curl','-sSf','--retry','3','-H','Cache-Control: no-cache','-o',f,f'https://erich-friedman.github.io/packing/{cat}/?t={int(time.time())}'],check=True)
    return {r[0]:r for r in parse_epc.parse(f)}
def cert(cat,n):
    k,C=CATS[cat];L=[list(map(float,l.split())) for l in open(f'{H}/best/{cat}/{n}.txt').read().split('\n')[1:] if l.strip()]
    rest=math.pi/4 if k==4 else 0
    for e in range(-16,-9):
        P=[]
        for x,y,t,s in L:
            a=math.remainder(t-rest,2*math.pi/k)        # symmetry => |a|<=pi/k
            P.append(dict(x='%.18f'%x,y='%.18f'%y,s=format(D(s)*(1-D(3)*D(10)**e),'.20f'),turn='%.20f'%math.tan(a/2)))
        d=dict(piece=NAME[k],container=NAME[C],n=n,size='1',pieces=P)
        r=checker.check(d)
        if not r['bad'] and not r['touch']: return d,r
    raise SystemExit(f'cannot certify {cat} {n}: {r["bad"][:3]}')
def svg(d,cat,n,val):
    k=checker.SH[d['piece']];C=0 if d['container']=='circle' else checker.SH[d['container']]
    Z=480;SR=1/(2*math.sin(math.pi/k));R=1 if C==0 else 1/(2*math.sin(math.pi/C));cr=[(R*math.cos(-math.pi/2+math.pi/C+2*math.pi*i/C),R*math.sin(-math.pi/2+math.pi/C+2*math.pi*i/C)) for i in range(C)] if C else [(-1,-1),(1,1)]
    x0=min(p[0] for p in cr);x1=max(p[0] for p in cr);y0=min(p[1] for p in cr);y1=max(p[1] for p in cr);sc=Z/(x1-x0);m=6
    X=lambda x,y:'%.4f,%.4f'%(m+(x-x0)*sc,m+(y1-y)*sc);ss=[float(p['s']) for p in d['pieces']];lo,hi=min(ss),max(ss)
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Z+2*m} {(y1-y0)*sc+2*m:.2f}" width="{Z+2*m}"><title>{cat} n={n} sum={val}</title><g stroke="#000" stroke-width="1" stroke-linejoin="round">']
    for p,s in zip(d['pieces'],ss):
        t=2*math.atan(float(p['turn']))+(math.pi/4 if k==4 else 0);h=0.72*(1-(s-lo)/(hi-lo+1e-15));c=colorsys.hls_to_rgb(h,.66,.8)
        o.append('<polygon fill="#%02x%02x%02x" points="%s"/>'%(*[int(255*v) for v in c],' '.join(X(float(p['x'])+s*SR*math.cos(t+2*math.pi*i/k),float(p['y'])+s*SR*math.sin(t+2*math.pi*i/k)) for i in range(k))))
    o.append(f'<circle cx="{m+Z/2}" cy="{m+Z/2}" r="{Z/2}" fill="none" stroke-width="2"/>' if C==0 else '<polygon fill="none" stroke-width="2" points="%s"/>'%' '.join(X(*p) for p in cr));o.append('</g></svg>');return '\n'.join(o)
if __name__=='__main__':
    rows=[]
    for cat in CATS:
        W=fresh(cat)
        for n in range(3,51):
            b=best(cat,n);web=W[n][1];w=recon(cat,n)
            if b<=w+1e-9 or b<=float(web): continue
            p=f'{H}/results/{cat}/{n}';d,r=cert(cat,n);lo=mpf(r['sum'].a);st=status(cat,n,float(lo),web)
            if st not in 'AB': continue
            v=mp.nstr(lo,14,strip_zeros=False);old=json.load(open(p+'/record.json')) if os.path.exists(p+'/record.json') else None
            if old and float(old['new'])>=float(lo)-1e-12: rows.append((cat,n,web,W[n][3],W[n][4],f'{w:.9f}',old['new'],f"{float(old['new'])-w:.2e}",st,p[len(H)+1:]));continue
            os.makedirs(p,exist_ok=True);json.dump(d,open(p+'/packing.json','w'),indent=1)
            open(p+'/packing.svg','w').write(svg(d,cat,n,v))
            o=subprocess.run([sys.executable,'scripts/checker.py','--strict',p[len(H)+1:]+'/packing.json'],cwd=H,capture_output=True,text=True)
            assert o.returncode==0,o.stdout
            open(p+'/checker.txt','w').write(o.stdout)
            json.dump(dict(category=cat,n=n,web_value=web+'+',web_author=W[n][3],web_date=W[n][4],web_checked=time.strftime('%Y-%m-%dT%H:%MZ',time.gmtime()),old_reconstructed=f'{w:.10f}',new=v,status=st),open(p+'/record.json','w'),indent=1)
            print(('NEW ' if not old else 'UPD ')+cat,n,web,'->',v,st,flush=True)
            rows.append((cat,n,web,W[n][3],W[n][4],f'{w:.9f}',v,f'{float(lo)-w:.2e}',st,p[len(H)+1:]))
    with open(H+'/results/summary.csv','w',newline='') as g:
        w=csv.writer(g);w.writerow('category n web author date old_reconstructed new diff status path'.split());w.writerows(rows)
    print(len(rows),'improvements; A:',sum(r[8]=='A' for r in rows))
