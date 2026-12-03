"""Exact variance and coarse-meter bounds for a quadratic emissions response."""
from fractions import Fraction as F


def f(x):
    return F(str(x))


def cost(power,a,b):
    p,a,b=map(f,(power,a,b))
    return a*p+b*p*p


def emissions_bounds(bins,a,b):
    """Rows are (time share, mean load, lower load, upper load)."""
    bins=[tuple(map(f,r)) for r in bins]
    a,b=map(f,(a,b))
    if b<0 or sum(r[0] for r in bins)!=1:
        raise ValueError("require nonnegative curvature and shares summing to one")
    floor=ceiling=F(0)
    for d,m,L,H in bins:
        if d<0 or not 0<=L<=m<=H:
            raise ValueError("incompatible load bounds, mean or share")
        base=d*cost(m,a,b)
        floor+=base
        ceiling+=base+d*b*(m-L)*(H-m)
    return floor,ceiling


def variance_budget(pre_electric,mean,comparator,a,b):
    A,N,b=map(f,(pre_electric,comparator,b))
    if b<=0:
        raise ValueError("need positive curvature for a variance budget")
    return (A-cost(mean,a,b)-N)/b


if __name__=="__main__":
    a,b=F(".30"),F(".002")
    L,H,mean=20,55,41
    benefit=F(".4")*F("16.173")+F(".6")*F("32.346")
    pure=max(F("16.173")-cost(L,a,b),F("32.346")-cost(H,a,b))
    lo,hi=emissions_bounds([(1,mean,L,H)],a,b)
    print("Best pure:",float(pure),"kg/day")
    print("Steady blend:",float(benefit-lo),"kg/day")
    print("Alternating blend:",float(benefit-hi),"kg/day")
    print("Strict variance budget:",float(variance_budget(benefit,mean,pure,a,b)))
