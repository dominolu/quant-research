"""Python 3.12+, synthetic prices only."""
import csv
import math
import random
import statistics as stats
import sys
from concurrent.futures import ProcessPoolExecutor
from itertools import accumulate

CUT = 1764
ANNUAL = math.sqrt(252)
N = stats.NormalDist()


def market(seed, edge):
    rng = random.Random(seed)
    prices = []
    price, change = 100., 0.
    for _ in range(2520):
        change = rng.gauss(0, .012) + edge * change
        price *= 1 + change
        prices.append(price)
    return prices


def signals(prices):
    # Last close cannot earn another return in this sample.
    for lag in range(1, 201):
        yield f'momentum_{lag}', [0]*(lag+1) + [
            (a > b) - (a < b) for a, b in zip(prices[lag:-1], prices)]
    totals = list(accumulate(prices[:-1], initial=0.))
    means = {n: [(a-b)/n for a, b in zip(totals[n:], totals)]
             for n in [*range(2,42,2), *range(45,245,5)]}
    for fast in range(2,42,2):
        for slow in range(45,245,5):
            yield f'cross_{fast}_{slow}', [0]*slow + [
                (a > b) - (a < b)
                for a, b in zip(means[fast][slow-fast:], means[slow])]


def judge(build, tries):
    assert len(build) == CUT
    sd = stats.pstdev(build)
    mean = stats.fmean(build)
    if sd == 0 or not math.isfinite(sd):
        raise ValueError('invalid variance')
    sr = mean / sd
    skew, kurt = [stats.fmean(((v-mean)/sd)**k for v in build) for k in (3,4)]
    gamma = .5772156649
    n = max(2, tries)
    bar = ((1-gamma)*N.inv_cdf(1-1/n) + gamma*N.inv_cdf(1-1/(n*math.e))) / math.sqrt(CUT)
    z = (sr-bar)*math.sqrt(CUT-1)/math.sqrt(1-skew*sr+(kurt-1)*sr**2/4)
    passed = N.cdf(z) > .95
    return dict(train=sr*ANNUAL,
                balance=10000*math.prod(1+x for x in build),
                bar=bar*ANNUAL, confidence=N.cdf(z), judge=int(passed))


def evaluate(test, result):
    test_sr = stats.fmean(test)/stats.pstdev(test)*ANNUAL
    return dict(**result, test=test_sr,
                both=int(result['judge'] and test_sr >= result['train']/2))


def experiment(case):
    seed, edge, bps = case
    prices = market(seed, edge)
    moves = [0.] + [a/b-1 for a,b in zip(prices[1:],prices)]
    best = -math.inf
    rows = []
    for index, (name, pos) in enumerate(signals(prices), 1):
        # Both directions pay identical costs. Their second moments differ.
        gross = [p*r for p,r in zip(pos[:CUT],moves)]
        cost = [abs(a-b)*bps/10000 for a,b in zip(pos[:CUT],[0]+pos)]
        square = math.sumprod(gross,gross)+math.sumprod(cost,cost)
        cross = 2*math.sumprod(gross,cost)
        gain, fee = sum(gross), sum(cost)
        for side in (1,-1):
            mean = (side*gain-fee)/CUT
            variance = (square-side*cross)/CUT-mean**2
            sr = mean/math.sqrt(variance) if variance>0 else 0
            if sr > best:
                best = sr
                winner = f'{name}_{side}'
                held = [side*p for p in pos]
        if index in (10,1000):
            net = [a*r-abs(a-b)*bps/10000 for a,b,r in zip(held,[0]+held,moves)]
            result = evaluate(net[CUT:], judge(net[:CUT],2*index))
            assert math.isclose(result['train'],best*ANNUAL,abs_tol=1e-10)
            rows.append(dict(seed=seed,edge=edge,bps=bps,tries=index*2,
                             winner=winner,**result))
    return rows


if __name__ == '__main__':
    if sys.argv[1:] == ['batch']:
        cases = [(i,e,2.) for e in (0.,.05,.15) for i in range(1,101)]
        with ProcessPoolExecutor(4) as pool:
            rows = [row for pair in pool.map(experiment,cases) for row in pair]
        with open('results.csv','w',newline='') as out:
            writer = csv.DictWriter(out,fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        for e in (0.,.05,.15):
            for n in (20,2000):
                group = [r for r in rows if r['edge']==e and r['tries']==n]
                print(e,n,*(round(stats.median(r[k] for r in group),4)
                           for k in ('balance','train','test','bar')),
                      *(sum(r[k] for r in group) for k in ('judge','both')))
    else:
        for row in experiment((int(sys.argv[1]),float(sys.argv[2]),
                               float(sys.argv[3]) if len(sys.argv)>3 else 2.)):
            print(row)
