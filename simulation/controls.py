"""Synthetic score comparison, fixed-price delivery arithmetic and hosted ledger example."""
from fractions import Fraction as Q
from itertools import product
import reproduce as m


def scores(s, r, h, shift):
    # Condition on the prior pair. The discount is a probability, not a measured cache hit.
    a = Q(m.AGREE[r] + (shift if r == 'CB' else 0), 100)
    def price(i):
        warm, cold = map(m.charge, m.BIDS[i])
        return cold - (h if i in s else 0) * (cold - warm)
    both = sum(price(i) for i in r)
    judge = (1-a) * m.charge(m.TRUSTED)
    return m.FLAT + judge + (1+a)*both/2, m.FLAT + judge + both


def evaluate(T, p, h, shift, metric):
    s, path, settled, work = 'AB', [], Q(0), Q(0)
    for t in range(T):
        values = {r:scores(s,r,h,shift) for r in m.PAIRS}
        r = min(m.PAIRS, key=lambda k: (values[k][metric], k != s, m.PAIRS.index(k)))
        settled += p**t * values[r][0]
        work += p**t * values[r][1]
        path.append(r)
        s = r
    return tuple(path), settled, work


def comparison():
    for T,p,h,shift in product((3,6,12,24),[Q(n,10) for n in (5,7,8,9,10)],
                               (Q(0),Q(1,2),Q(4,5),Q(1)),(-10,0,5)):
        a,ca,wa = evaluate(T,p,h,shift,0)
        b,cb,wb = evaluate(T,p,h,shift,1)
        yield dict(T=T,p=float(p),discount=float(h),CB_shift_pp=shift,
                   charge_path=' '.join(a),preparation_path=' '.join(b),
                   charge_under_charge=float(ca),charge_under_preparation=float(cb),
                   proxy_under_charge=float(wa),proxy_under_preparation=float(wb),
                   changed=a!=b,charge_higher=cb>ca,proxy_lower=wb<wa)


def delivery():
    for name,bid,billed,usable in [('A',300,9000,5000),('B',420,9000,8000)]:
        overhead = 200
        yield dict(offer=name,bid=bid,overhead=overhead,billed_bps=billed,usable_bps=usable,
                   score=float(Q((bid+overhead)*10000,usable)),
                   bid_ceiling=3000*4000*billed//10000**2-overhead,
                   slack=3000*4000*billed//10000**2-overhead-bid)


if __name__ == '__main__':
    data=m.save('controls.csv',comparison())
    for h in (0,.5,.8,1,None):
        sub=[r for r in data if h is None or h==r['discount']]
        print(h,len(sub),[(key,sum(r[key] for r in sub)) for key in ('changed','charge_higher','proxy_lower')])
    print(m.save('delivery.csv',delivery()))
