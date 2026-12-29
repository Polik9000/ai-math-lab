"""Checker self-test on published records (Packing Arena certificates of EPC categories) and on damaged copies."""
import sys,json,glob,copy,collections
from fractions import Fraction as F
sys.path.insert(0,__file__.rsplit('/',1)[0]); import checker
acc=collections.Counter();rej=collections.Counter();no=0;und=0
for f in sorted(glob.glob(sys.argv[1]+'/*.json')):
    d=json.load(open(f));fam=f.split('/')[-1].split('_')[0]
    if 'certificate' not in d['best']: no+=1;continue
    r=checker.check(d);acc[fam,not r['bad']]+=1;und+=r['touch']>0
    if r['bad']: print('REJECTED',f,r['bad'][:2])
    # damage 1: container smaller by 1e-7 (relative); damage 2: one piece shifted by 1e-3 towards another
    c=d['best']['certificate']
    if d['case']['n']<2: continue
    # 1: enlarge all pieces by 1e-7 -> must be rejected
    e=copy.deepcopy(d);e['best']['certificate']['unit']='('+c.get('unit','1')+')*1.0000001'
    rej[fam,bool(checker.check(e)['bad'])]+=1
print('accepted published:',dict(acc));print('rejected damaged (pieces enlarged by 1e-7):',dict(rej));print('no certificate:',no,'files with exact touches undecided by intervals:',und)
