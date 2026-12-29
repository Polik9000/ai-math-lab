"""Scheduler: runs src/polysum.c jobs over (category, n) with 4 workers, logs to work/log.csv.
usage: run.py seconds_per_job order(desc|weak) [cats comma] [nmin nmax] [rounds]"""
import sys,os,csv,subprocess,time,random,threading,queue
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATS={'triRsqu':(3,4),'triRpen':(3,5),'penRsqu':(5,4),'triRcir':(3,0),'squRcir':(4,0)}
def rec(cat):
    r={}
    for x in csv.DictReader(open(f'{H}/records/{cat}.csv')): r[int(x['n'])]=x['value']
    return r
def ulp(s): return 10.0**-(len(s.split('.')[1]) if '.' in s else 9)
def best(cat,n):
    try: return float(open(f'{H}/best/{cat}/{n}.txt').readline())
    except Exception: return -1.
def recon(cat,n): return float(open(f'{H}/records/reconstructed/{cat}/{n}.txt').readline())
def status(c,n,b,r):
    """A = beats every value the truncated web number can stand for and the polished picture;
    B = beats the polished reconstruction of the published picture and the shown digits, but not provably the hidden digits"""
    w=recon(c,n)
    if b<=w+1e-9: return 'same' if b>w-1e-9 else 'below'
    return 'A' if b>=float(r)+ulp(r)+1e-9 else 'B' if b>float(r) else 'b'
if __name__=='__main__':
    T=float(sys.argv[1]);order=sys.argv[2];cats=sys.argv[3].split(',') if len(sys.argv)>3 else list(CATS)
    lo,hi=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (3,50);rounds=int(sys.argv[6]) if len(sys.argv)>6 else 1
    os.makedirs(f'{H}/work',exist_ok=True);lock=threading.Lock()
    R={c:rec(c) for c in cats};MODES=[int(x) for x in os.environ.get('MODES','0,1').split(',')]
    for rd in range(rounds):
        jobs=[(c,n,m) for n in range(hi,lo-1,-1) for c in cats for m in MODES]
        if order=='weak': jobs.sort(key=lambda j:best(*j[:2])/float(R[j[0]][j[1]]))   # most behind first
        if order=='open': jobs=[j for j in jobs if best(*j[:2])<float(R[j[0]][j[1]])+ulp(R[j[0]][j[1]])]
        q=queue.Queue();[q.put(j) for j in jobs]
        def w():
            while True:
                try: c,n,md=q.get_nowait()
                except queue.Empty: return
                os.makedirs(f'{H}/best/{c}',exist_ok=True);f=f'{H}/best/{c}/{n}.txt'
                nb=[f'{H}/best/{c}/{m}.txt' for m in (n+1,n-1,n+2,n-2) if os.path.exists(f'{H}/best/{c}/{m}.txt')]
                b0=best(c,n);sd=random.randrange(1<<40);Tn=max(8,T*min(1,(n/45)**1.5))
                o=subprocess.run([f'{H}/polysum',*map(str,CATS[c]),str(n),str(round(Tn,1)),str(sd),f,'0',*nb],capture_output=True,text=True,env=dict(os.environ,SYM=str(md))).stdout.strip()
                b=best(c,n);r=R[c][n];st=status(c,n,b,r)
                with lock: open(f'{H}/work/log.csv','a').write(f'{time.time():.0f},{c},{n},{Tn:.0f}{'s' if md else ''},{b0:.10f},{b:.10f},{r},{b-float(r):+.6f},{st},"{o}"\n')
        ts=[threading.Thread(target=w) for _ in range(4)];[t.start() for t in ts];[t.join() for t in ts]
