"""Rebuild the partner-change examples. Inputs are synthetic, in microdollars."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from contextlib import contextmanager
import csv
import reproduce as m

@contextmanager
def market(agreement=76, repeat=430, cold=1150):
    old=m.AGREE['AD'],m.BIDS['A'],m.BIDS['D']
    try:
        m.AGREE['AD']=agreement
        m.BIDS['A']=(repeat,850)
        m.BIDS['D']=(250,cold)
        yield
    finally:
        m.AGREE['AD'],m.BIDS['A'],m.BIDS['D']=old

def saving(p=Q(1)):
    # AB -> AD -> CD relative to AB -> CD -> CD.
    gap=m.cost('AD','AD')-m.cost('CD','CD')
    w=lambda r: Q(100+m.AGREE[r],200)
    d=lambda i: m.charge(m.BIDS[i][1])-m.charge(m.BIDS[i][0])
    return (w('CD')-w('AD'))*d('D')-gap+(1-p)*w('CD')*d('C')

def threshold(a,repeat):
    with market(a,repeat):
        gap=m.cost('AD','AD')-m.cost('CD','CD')
        diff=Q(91-a,200)
        b=next(b for b in range(250,10000) if diff*(m.charge(b)-252)>gap)
        return dict(agreement_AD=a,repeat_A=repeat,weight_gap=float(diff),
                    repeat_gap=float(gap),minimum_cold_D=b,ratio=b/250)

def calibration(prefix,fresh,output):
    # DeepSeek Flash, off-peak $/million tokens. Round the two quotes separately.
    tail=Q('0.15')*fresh+Q('0.60')*output
    return (Q('0.003')*prefix+tail,Q('0.15')*prefix+tail)

def rows():
    for a,b in [(71,430),(76,430),(81,430),(76,330),(76,530)]:
        yield threshold(a,b)

def paths():
    for b in (250,1150,3622,3623,3863,4000,5000):
        with market(cold=b):
            v,path=m.solve(48,Q(1))
            best=min(m.static(r,48,Q(1),Q(1),0) for r in m.PAIRS)
            net=lambda x: 2*x-m.charge(x)
            shared=47*Q(191,200)*net(250)
            yield dict(cold_D=b,fixed=float(best),dynamic=float(v),path=' '.join(path),
                       optimal_gain=float(best-v),direct_minus_detour=float(saving()),
                       D_direct_net=float(shared+Q(191,200)*net(b)),
                       D_detour_net=float(shared+Q(88,100)*net(b)))

def certificates():
    for h,shift in product((Q(0),Q(1,2),Q(4,5),Q(1)),(-10,0,5)):
        rates={r:m.cost(r,r,h,shift) for r in m.PAIRS}
        dist={(s,r):m.cost(s,r,h,shift)-rates[r] for s,r in product(m.PAIRS,repeat=2)}
        direct={r:dist['AB',r] for r in m.PAIRS}
        for k in m.PAIRS:
            for s,r in product(m.PAIRS,repeat=2):
                dist[s,r]=min(dist[s,r],dist[s,k]+dist[k,r])
        delta=max(direct[r]-dist['AB',r] for r in m.PAIRS)
        for T,p in product((3,6,12,24),(Q(1,2),Q(7,10),Q(4,5),Q(9,10),Q(1))):
            H=m.horizon(T,p)
            B=min(direct[r]+H*rates[r] for r in m.PAIRS)
            BD=min(dist['AB',r]+H*rates[r] for r in m.PAIRS)
            yield dict(T=T,p=float(p),discount=float(h),CB_shift_pp=shift,
                       delta=float(delta),fixed=float(B),relaxed=float(BD),certified=B==BD)

if __name__=='__main__':
    for name,make in [('thresholds',rows),('detours',paths),('certificates',certificates)]:
        data=list(make())
        with Path(__file__).with_name(name+'.csv').open('w',newline='') as out:
            w=csv.DictWriter(out,fieldnames=data[0])
            w.writeheader()
            w.writerows(data)
        print(name,len(data))
