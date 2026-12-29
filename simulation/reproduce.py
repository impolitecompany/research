"""Exact finite-horizon procurement examples. Python 3.10+, standard library."""
import csv
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAIRS = ('AB', 'CB', 'AD', 'CD')
# Each entry is the repeat bid followed by the new or cold bid.
BIDS = dict(A=(430,850), B=(410,820), C=(300,750), D=(250,1150))
AGREE = dict(AB=94, CB=95, AD=76, CD=91)
TRUSTED = 1200
FLAT = 100

def charge(p):
    return p + p*200//20000

def reserve(r):
    return FLAT + charge(TRUSTED) + sum(charge(BIDS[i][1]) for i in r)

def cost(prev,r,hit=Q(1),shift=0):
    # Discount eligibility is a scenario probability independent of the payment outcome.
    a = Q(AGREE[r]+(shift if r=='CB' else 0),100)
    def one(i):
        warm,cold=map(charge,BIDS[i])
        return cold - (hit if i in prev else 0)*(cold-warm)
    return FLAT + (1+a)/2*sum(one(i) for i in r) + (1-a)*charge(TRUSTED)

def components(r,hit=Q(1),shift=0):
    repeat=cost(r,r,hit,shift)
    return cost('AB',r,hit,shift)-repeat,repeat

def horizon(T,p):
    return sum(p**t for t in range(T))

def static(r,T,p,hit,shift):
    f,m=components(r,hit,shift)
    return f+horizon(T,p)*m

def solve(T,p,hit=Q(1),shift=0,allowed=PAIRS):
    # All outcomes are resolved, all admitted pairs have the same external quality.
    # Price ceilings are screened per step. No cumulative budget binds in this example.
    assert T>=1 and 0<=p<=1 and 0<=hit<=1 and allowed
    C={(s,r):cost(s,r,hit,shift) for s in PAIRS for r in allowed}
    V=dict.fromkeys(PAIRS,Q(0))
    paths=dict.fromkeys(PAIRS,())
    for _ in range(T):
        which={s:min(allowed,key=lambda r:(C[s,r]+p*V[r],r!=s,PAIRS.index(r))) for s in PAIRS}
        V={s:C[s,r]+p*V[r] for s,r in which.items()}
        paths={s:(r,)+paths[r] for s,r in which.items()}
    return V['AB'],paths['AB']

def grid():
    for T,p,h,shift in product((3,6,12,24),map(lambda x: Q(x,10),(5,7,8,9,10)),
                                (Q(0),Q(1,2),Q(4,5),Q(1)),(-10,0,5)):
        opt,path=solve(T,p,h,shift)
        both,_=solve(T,p,h,shift,('AB','CD'))
        const=min(static(r,T,p,h,shift) for r in PAIRS)
        incumbent=static('AB',T,p,h,shift)
        s='AB'
        greedy=Q(0)
        for t in range(T):
            r=min(PAIRS,key=lambda r:(cost(s,r,h,shift),r!=s,PAIRS.index(r)))
            greedy+=p**t*cost(s,r,h,shift)
            s=r
        assert opt<=min(const,both,greedy,incumbent)
        yield dict(T=T,p=float(p),discount=float(h),CB_shift_pp=shift,H=float(horizon(T,p)),
                   first=path[0],path=' '.join(path),adaptive=float(opt),static=float(const),
                   incumbent=float(incumbent),myopic=float(greedy),restricted=float(both),
                   saves_partial=opt<both,saves_dynamic=opt<const,
                   pct_vs_restricted=float(100*(both-opt)/both))

def save(name,rows):
    rows=list(rows)
    with (ROOT/name).open('w',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return rows

if __name__=='__main__':
    for r in PAIRS:
        f,m=components(r)
        print(r,'F, m, reserve',float(f),float(m),reserve(r))
    for r,s in [('AB','CB'),('CB','CD'),('AB','CD')]:
        f,m=components(r)
        g,n=components(s)
        print(r,s,'intersection',float((g-f)/(m-n)))
    data=save('grid.csv',grid())
    def stats(rows):
        print(len(rows),'beats restricted',sum(r['saves_partial'] for r in rows),
              'beats static',sum(r['saves_dynamic'] for r in rows),
              'max %',max(r['pct_vs_restricted'] for r in rows))
    stats(data)
    for h in (0,.5,.8,1):
        stats([r for r in data if r['discount']==h])
    for r in data:
        if r['T']==12 and r['CB_shift_pp']==0 and r['discount']==1:
            print(r)
