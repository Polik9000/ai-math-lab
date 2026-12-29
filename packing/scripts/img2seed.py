"""Reconstruct start configurations from the published pictures (current records have no coordinates).
usage: img2seed.py imgdir cat [n...]  -> work/seed/<cat>/<n>.txt, polished to work/web/<cat>/<n>.txt"""
import sys,os,math,subprocess,numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H+'/scripts')
from run import CATS,rec
UP=4
def extract(path,k,C,n):
    im=Image.open(path).convert('RGBA');bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im);im=bg.convert('RGB')
    a=np.asarray(im.resize((im.width*UP,im.height*UP),Image.BICUBIC)).astype(float)
    lum=a.max(axis=2);sat=a.max(axis=2)-a.min(axis=2);dark=a.mean(axis=2)<128
    ys,xs=np.where(dark);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    if C==0: cx,cy=(x0+x1)/2,(y0+y1)/2;sc=((x1-x0)+(y1-y0))/4
    elif C==4: cx,cy=(x0+x1)/2,(y0+y1)/2;sc=((x1-x0)+(y1-y0))/2
    else:
        sc=(x1-x0)/(2*math.cos(math.pi/10)/(2*math.sin(math.pi/5)));cx=(x0+x1)/2;cy=y1-sc/(2*math.tan(math.pi/5))
    out=None
    for thr in (150,175,130,200,110,215,90):
        m=(lum>thr)&(sat>40);lab,c=nd.label(m);ar=nd.sum(m,lab,range(1,c+1));P=[]
        amin=0.0002*(x1-x0)*(y1-y0)
        for q in np.argsort(-ar):
            if ar[q]<amin: break
            yy,xx=np.where(lab==q+1);px,py=xx.mean(),yy.mean()
            er=nd.binary_dilation(lab[yy.min():yy.max()+1,xx.min():xx.max()+1]==q+1)
            dx,dy=xx-px,-(yy-py);r=np.hypot(dx,dy);t=np.arctan2(dy,dx)
            z=np.sum(r**(k)*np.exp(1j*k*t));th=np.angle(z)/k
            kar=k/(4*math.tan(math.pi/k));s=math.sqrt(ar[q]/kar)+2*0.6*UP*math.tan(math.pi/k)
            P.append(((px-cx)/sc,-(py-cy)/sc,th,s/sc,ar[q]))
        if out is None or abs(len(P)-n)<abs(len(out)-n): out=P
        if len(P)==n: break
    return out
if __name__=='__main__':
    d,cat=sys.argv[1:3];k,C=CATS[cat];R=rec(cat);ns=list(map(int,sys.argv[3:])) or list(range(3,51))
    for x in ('seed','web'): os.makedirs(f'{H}/work/{x}/{cat}',exist_ok=True)
    for n in ns:
        f=next(p for p in (f'{d}/{cat}/{n}.{e}' for e in ('png','gif')) if os.path.exists(p))
        P=extract(f,k,C,n);c=len(P)
        P=P[:n]+[(0,0,0,0.01,0)]*(n-c)
        sf=f'{H}/work/seed/{cat}/{n}.txt';wf=f'{H}/work/web/{cat}/{n}.txt'
        open(sf,'w').write('0\n'+''.join('%.8f %.8f %.8f %.8f\n'%p[:4] for p in P))
        o=subprocess.run([f'{H}/polish',str(k),str(C),str(n),'0','1',sf,wf],capture_output=True,text=True).stdout.strip()
        v=float(open(wf).readline());r=R[n];u=10.0**-len(r.split('.')[1]) if '.' in r else 1e-9
        print(cat,n,'parts',c,'polished %.8f'%v,'web',r,'diff %+.6f'%(v-float(r)),'BETTER' if v>=float(r)+u+1e-9 else 'same' if v>=float(r)-1e-9 else 'lower',flush=True)
