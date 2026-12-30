from math import sqrt
from scipy.stats import norm, chisquare

# Simulated aggregate trial, one row per arm (visitors, purchases, refunds).
control = (20100, 2010, 80)
variant = (19900, 2150, 132)
srm = chisquare([control[0], variant[0]]).pvalue
assert srm > .01, 'Investigate allocation before interpreting results'
print(f'Allocation check p={srm:.3f}')


def compare(a, b):
    n, m = control[0], variant[0]
    p, q = a / n, b / m
    se = sqrt(p*(1-p)/n + q*(1-q)/m)
    pooled = (a+b)/(n+m)
    z = (q-p)/sqrt(pooled*(1-pooled)*(1/n+1/m))
    return q-p, q-p-1.96*se, q-p+1.96*se, 2*norm.sf(abs(z))


for metric, a, b in [('Purchase', control[1], variant[1]), ('Refund', control[2], variant[2]),
                     ('Kept purchase', control[1]-control[2], variant[1]-variant[2])]:
    lift, lo, hi, p = compare(a, b)
    print(f'{metric} | {100*lift:+.2f} pp | 95% CI [{100*lo:.2f}, {100*hi:.2f}] | p={p:.4f}')
    if metric == 'Refund':
        safe = hi < .002
    if metric == 'Purchase':
        effective = lo > 0
print('Ship' if effective and safe else 'Hold')
