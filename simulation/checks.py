"""Independent checks on the paper's examples. No network or third-party packages."""
import unittest
import reproduce as m
import controls as c
import detour as d
from itertools import product
from fractions import Fraction as Q

def transitions(states,price):
    return {(s,r):price(s,r)-price(r,r) for s,r in product(states,repeat=2)}

def defect(states,price):
    d=transitions(states,price)
    row={r:d['AB',r] for r in states}
    for _ in range(len(states)-1):
        row={r:min(row[s]+d[s,r] for s in states) for r in states}
    return max(d['AB',r]-row[r] for r in states)

class Checks(unittest.TestCase):
    def test_payment_by_event(self):
        for prev,r in product(m.PAIRS,repeat=2):
            a=Q(m.AGREE[r],100)
            u,v=[m.charge(m.BIDS[i][int(i not in prev)]) for i in r]
            t=m.charge(m.TRUSTED)
            total=m.FLAT+a*(u+v)+(1-a)/2*(u+t+v+t)
            self.assertEqual(m.cost(prev,r),total)
            self.assertLessEqual(total,m.reserve(r))

    def test_certificate_and_grid(self):
        rows=list(m.grid())
        self.assertEqual(len(rows),240)
        self.assertEqual(sum(x['saves_partial'] for x in rows),154)
        self.assertEqual(sum(x['saves_dynamic'] for x in rows),0)
        self.assertEqual(defect(m.PAIRS,m.cost),Q('68.175'))
        for p in [Q(1,2),Q(7,10),Q(4,5),Q(9,10),Q(1)]:
            H=m.horizon(12,p)
            for j in range(12):
                self.assertLessEqual(sum(p**k for k in range(j,12)),H*p**j)

    def test_brute_force(self):
        for h,p in product([Q(0),Q(3,4),Q(1)],[Q(1,2),Q(1)]):
            brute=min(sum(p**t*m.cost(s,r,h) for t,(s,r) in enumerate(zip(('AB',)+path,path)))
                      for path in product(m.PAIRS,repeat=4))
            self.assertEqual(brute,m.solve(4,p,h)[0])

    def test_bound(self):
        for p in [Q(1,2),Q(9,10),Q(1)]:
            for d in [1150,4000,5000,6000]:
                old=m.BIDS['D']
                try:
                    m.BIDS['D']=(250,d)
                    best=min(m.static(r,48,p,Q(1),0) for r in m.PAIRS)
                    val,path=m.solve(48,p)
                    self.assertLessEqual(best-val,defect(m.PAIRS,m.cost))
                    if d==5000 and p==1:
                        self.assertEqual(path,('AD',)+('CD',)*47)
                        self.assertEqual(best-val,Q('104.395'))
                        self.assertEqual(best,Q('40492.7'))
                        self.assertEqual(defect(m.PAIRS,m.cost),Q('359.85'))
                        def fixed(s,r):
                            return m.cost(r,r)+sum(m.charge(m.BIDS[i][1])-m.charge(m.BIDS[i][0])
                                                   for i in r if i not in s)
                        self.assertEqual(defect(m.PAIRS,fixed),0)
                        for i,j,k in product(m.PAIRS,repeat=3):
                            f=transitions(m.PAIRS,fixed)
                            self.assertLessEqual(f[i,k],f[i,j]+f[j,k])
                finally:
                    m.BIDS['D']=old

    def test_reported_grid_rows(self):
        rows=list(m.grid())
        for h,restricted,myopic,maximum in ((0,60,0,6.81),(.5,47,47,10.08),(.8,28,33,9.22),(1,19,30,8.75)):
            sub=[row for row in rows if row['discount']==h]
            self.assertEqual(sum(r['saves_partial'] for r in sub),restricted)
            self.assertEqual(sum(r['adaptive']<r['myopic'] for r in sub),myopic)
            self.assertEqual(round(max(r['pct_vs_restricted'] for r in sub),2),maximum)
        self.assertEqual([m.reserve(r) for r in m.PAIRS],[2998,2897,3331,3230])

    def test_thresholds_and_participation(self):
        for r,s,expected in [('AB','CB',3.264),('CB','CD',7.125),('AB','CD',5.081)]:
            f,mr=m.components(r)
            g,ms=m.components(s)
            self.assertEqual(round(float((g-f)/(mr-ms)),3),expected)
        self.assertEqual(Q(195,200)*297-270,Q('19.575'))
        self.assertEqual(Q(176,200)*297-270,Q('-8.64'))
        self.assertEqual(Q(9,10)*1+Q(1,10)*100,Q('10.9'))
        self.assertEqual(10+Q(1,10)*20,12)

    def test_split_proxy(self):
        a=Q(76,100)
        i,j=m.charge(430),m.charge(1150)
        proxy=m.FLAT+a*(i+j)+(1-a)*(m.charge(m.TRUSTED)+max(i,j))
        self.assertEqual(proxy-m.cost("AB","AD"),Q("87.24"))
        self.assertEqual(proxy-m.cost("AB","AD"),(1-a)*abs(i-j)/2)

    def test_preparation_score(self):
        # Independent enumeration of a match and the two equally likely split winners.
        for prev,r,h,shift in product(m.PAIRS,m.PAIRS,(Q(0),Q(1,2),Q(4,5),Q(1)),(-10,0,5)):
            agree=Q(m.AGREE[r]+(shift if r=='CB' else 0),100)
            def bid(i):
                warm,cold=map(m.charge,m.BIDS[i])
                return warm*h+cold*(1-h) if i in prev else cold
            i,j=map(bid,r)
            judge=m.charge(m.TRUSTED)
            invoice=m.FLAT+agree*(i+j)+(1-agree)*((i+judge)+(j+judge))/2
            work=m.FLAT+i+j+(1-agree)*judge
            self.assertEqual((invoice,work),c.scores(prev,r,h,shift))
            self.assertEqual(invoice,m.cost(prev,r,h,shift))
            self.assertEqual(work-invoice,(1-agree)*(i+j)/2)
        data=list(c.comparison())
        self.assertEqual(len(data),240)
        self.assertEqual(sum(row['changed'] for row in data),20)
        for row in data:
            flip=row['discount']==0 and row['CB_shift_pp']==-10
            self.assertEqual((row['changed'],row['proxy_lower'],row['charge_higher']),(flip,)*3)
        ca,wa=c.scores('AB','AB',0,-10)
        cb,wb=c.scores('AB','CB',0,-10)
        self.assertEqual((ca,wa,cb,wb),tuple(map(Q,['1808.140','1858.720','1747.925','1866.800'])))
        self.assertEqual((ca-cb,wb-wa),(Q('60.215'),Q('8.08')))

    def test_delivery_screen(self):
        a,b=c.delivery()
        self.assertEqual((a['score'],b['score']),(1000,775))
        self.assertEqual([a['bid_ceiling'],b['bid_ceiling']],[880,880])
        self.assertEqual(Q(b['bid']+b['overhead'],1000),Q(62,100))
        self.assertEqual(10000-b['bid'],9580)
        self.assertEqual(b['slack'],460)

    def test_general_horizon_bound(self):
        # Enumerate all 81 paths for each market and duration distribution.
        states=('AB','AC','BC')
        markets=(
            ((5,3,1),((0,2,4),(2,0,2),(4,2,0))),
            ((6,5,1),((0,1,9),(2,0,1),(3,2,0))),
            ((0,2,4),((0,1,9),(2,0,1),(3,2,0))),
            ((5,0,2),((0,4,1),(3,0,1),(2,2,0))),
        )
        n=0
        for weights in product(range(3), repeat=4):
            if weights[-1]==0:
                continue
            q=[Q(sum(weights[t:]),sum(weights)) for t in range(5)]
            H=sum(q)
            alpha=min(q[j]+sum(q[:j])/H for j in range(5))
            self.assertEqual(alpha==1,all(sum(q[j:])<=H*q[j] for j in range(5)))
            for rates,fees in markets:
                def cost(s,r):
                    i,j=states.index(s),states.index(r)
                    return fees[i][j]+rates[j]
                delta=defect(states,cost)
                fixed=min(f+H*r for f,r in zip(fees[0],rates))
                optimum=min(sum(q[t]*cost(s,r) for t,(s,r) in enumerate(zip(('AB',)+p,p)))
                            for p in product(states,repeat=4))
                self.assertLessEqual(alpha*max(0,fixed-delta),optimum)
                self.assertLessEqual(optimum,fixed)
                n+=1
        self.assertEqual(n,216)

    def test_tight_two_state_example(self):
        # Realize both stopping times directly, allowing switches back to rent.
        def paid(path):
            prev=0
            total=0
            for state in path:
                total+=1 if state==0 else 5*(prev==0)
                prev=state
            return total
        def expected(path):
            return Q(paid(path[:1])+paid(path),2)
        best=min(expected(path) for path in product((0,1),repeat=9))
        fixed=min(expected((s,)*9) for s in (0,1))
        self.assertEqual((fixed,best,best/fixed),(5,Q(7,2),Q(7,10)))
        self.assertEqual(expected((0,)+(1,)*8),best)

    def test_partner_change_identity(self):
        # Compare event-level path charges before and after the target is reached.
        for a,b,p,h in product((71,76,81),(1150,3622,3623,5000),(Q(0),Q(2,5),Q(1)),(Q(0),Q(1,2),Q(1))):
            with d.market(a,cold=b):
                def cost(s,r):
                    return m.cost(s,r,h)
                direct=cost('AB','CD')+p*cost('CD','CD')
                indirect=cost('AB','AD')+p*cost('AD','CD')
                diff=Q(91-a,200)*h*(m.charge(b)-252)
                delay=(1-p)*Q(191,200)*h*(757-303)
                gap=cost('AD','AD')-cost('CD','CD')
                self.assertEqual(direct-indirect,diff+delay-gap)
                if h==1:
                    self.assertEqual(d.saving(p),direct-indirect)

    def test_thresholds_directly(self):
        rows=list(d.rows())
        self.assertEqual([r['minimum_cold_D'] for r in rows],[3210,3623,4449,2450,4797])
        for r in rows:
            t=r['minimum_cold_D']
            for b in (t-1,t):
                with d.market(r['agreement_AD'],r['repeat_A'],b):
                    direct=m.cost('AB','CD')+m.cost('CD','CD')
                    indirect=m.cost('AB','AD')+m.cost('AD','CD')
                    self.assertEqual(direct>indirect,b==t)
        for row,g in zip(d.paths(),[0,0,0,.07,18.22,28.645,104.395],strict=True):
            self.assertEqual(row['optimal_gain'],g)
            with d.market(cold=row['cold_D']):
                self.assertEqual(row['fixed'],float(m.static('CD',48,Q(1),Q(1),0)))
            expected=(['AD'] if g else [])+['CD']*(47 if g else 48)
            self.assertEqual(row['path'].split(),expected)
        self.assertEqual((row['D_direct_net'],row['D_detour_net']),(15858.73,15487.48))
        self.assertEqual(Q(955,1000)*4950-Q(88,100)*4950,Q('371.25'))
        self.assertEqual(d.calibration(24576,256,230),(Q('250.128'),Q('3862.8')))
        warm,cold=d.calibration(24576,256,1000)
        self.assertEqual(round(cold/warm,3),Q('6.073'))
        self.assertEqual(round(Q(38628,10)),3863)

    def test_certificate_by_simple_paths(self):
        # Independently enumerate every simple path from the incumbent.
        from itertools import permutations
        data=list(d.certificates())
        self.assertEqual(len(data),240)
        for row in data:
            p,h=Q(str(row['p'])),Q(str(row['discount']))
            H=m.horizon(row['T'],p)
            shift=row['CB_shift_pp']
            def c(s,r):
                return m.cost(s,r,h,shift)
            def entry(path):
                return sum(c(s,r)-c(r,r) for s,r in zip(path,path[1:]))
            paths=[('AB',)+seq for n in range(4) for seq in permutations(m.PAIRS[1:],n)]
            bd=min(entry(path)+H*c(path[-1],path[-1]) for path in paths)
            fixed=min(m.static(r,row['T'],p,h,shift) for r in m.PAIRS)
            self.assertEqual((row['relaxed'],row['certified']),(float(bd),fixed==bd))
            self.assertLessEqual(bd,fixed)
        self.assertEqual(sum(x['certified'] for x in data),223)
        self.assertEqual(sum(x['certified'] and x['delta']>0 for x in data),163)

if __name__=='__main__':
    unittest.main()
