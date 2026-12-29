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
if __name__=='__main__':
    T=float(sys.argv[1]);order=sys.argv[2];cats=sys.argv[3].split(',') if len(sys.argv)>3 else list(CATS)
    lo,hi=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (3,50);rounds=int(sys.argv[6]) if len(sys.argv)>6 else 1
    os.makedirs(f'{H}/work',exist_ok=True);lock=threading.Lock()
    R={c:rec(c) for c in cats}
    for rd in range(rounds):
        jobs=[(c,n) for n in range(hi,lo-1,-1) for c in cats]
        if order=='weak': jobs.sort(key=lambda j:best(*j)/float(R[j[0]][j[1]]))   # most behind first
        if order=='open': jobs=[j for j in jobs if best(*j)<float(R[j[0]][j[1]])+ulp(R[j[0]][j[1]])]
        q=queue.Queue();[q.put(j) for j in jobs]
        def w():
            while True:
                try: c,n=q.get_nowait()
                except queue.Empty: return
                os.makedirs(f'{H}/best/{c}',exist_ok=True);f=f'{H}/best/{c}/{n}.txt'
                nb=[f'{H}/best/{c}/{m}.txt' for m in (n+1,n-1,n+2,n-2) if os.path.exists(f'{H}/best/{c}/{m}.txt')]
                b0=best(c,n);sd=random.randrange(1<<40)
                o=subprocess.run([f'{H}/polysum',*map(str,CATS[c]),str(n),str(T),str(sd),f,'0',*nb],capture_output=True,text=True).stdout.strip()
                b=best(c,n);r=R[c][n];st='RECORD' if b>=float(r)+ulp(r)+1e-9 else 'match' if b>=float(r)-1e-9 else 'below'
                with lock: open(f'{H}/work/log.csv','a').write(f'{time.time():.0f},{c},{n},{T:.0f},{b0:.10f},{b:.10f},{r},{b-float(r):+.6f},{st},"{o}"\n')
        ts=[threading.Thread(target=w) for _ in range(4)];[t.start() for t in ts];[t.join() for t in ts]
