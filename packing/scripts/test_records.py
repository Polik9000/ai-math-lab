"""Run the independent checker (strict) on the reconstructed CURRENT web records of the 5 categories."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import finalize as f, checker, copy
from run import CATS,rec
H=f.H;ok=0;tot=0;agree=0;neg=0
os.makedirs(H+'/work/chk/best',exist_ok=True)
for c in sys.argv[1:] or CATS:
    R=rec(c)
    for n in range(3,51):
        f.H=H+'/work/chk'; p=f'{f.H}/best/{c}';os.makedirs(p,exist_ok=True)
        open(f'{p}/{n}.txt','w').write(open(f'{H}/records/reconstructed/{c}/{n}.txt').read())
        d,r=f.cert(c,n);tot+=1;ok+=not r['bad'];v=float(r['sum'].a);w=float(R[n]);dec=len(R[n].split('.')[1]) if '.' in R[n] else 0
        agree+=w-1e-9<=v<w+10.0**-dec
        e=copy.deepcopy(d)
        for q in e['pieces']: q['s']=str(checker.F(q['s'])*checker.F('1.0000001'))
        neg+=bool(checker.check(e)['bad'])
    print(f'{c}: reconstructed records accepted {ok}/{tot}, value agrees with all digits on the web {agree}/{tot}, enlarged by 1e-7 rejected {neg}/{tot}',flush=True)
