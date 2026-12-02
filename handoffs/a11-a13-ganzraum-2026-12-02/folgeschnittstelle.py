"""Exact real source-energy interval for verified scalar parity majorants."""
import json
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path


def inverse_bounds(result):
    if result['verdict'] != 'PASS_CONDITIONAL':
        raise ValueError('The complete comparison requires a positive certificate in both parities')
    return {p:1/(Q('1e-80')+Q(v['physical_penalized_lower']))
            for p,v in result['parities'].items()}


def norm_upper(vector):
    squared=sum((x*x for x in vector),Q(0))
    scale=10**100
    floor=isqrt(squared.numerator*scale*scale//squared.denominator)
    if Q(floor*floor,scale*scale)<squared:
        floor+=1
    return Q(floor,scale)


def mutual_energy(bound, f, g, error_f, error_g):
    """Finite rational coordinates in a common physical ONB, with whole L2 errors."""
    bound, error_f, error_g=map(Q,(bound,error_f,error_g))
    if min(error_f,error_g)<0 or bound<=0:
        raise ValueError('Invalid bound or norm error')
    f=list(map(Q,f))
    g=list(map(Q,g))
    # Missing final coordinates of either finite approximation are exactly zero.
    midpoint=bound*sum((x*y for x,y in zip(f,g)),Q(0))
    error=bound*(error_f*norm_upper(g)+error_g*norm_upper(f)+error_f*error_g)
    return midpoint-error,midpoint+error


if __name__=='__main__':
    result=json.loads((Path(__file__).parent/'v2'/'ERGEBNIS.json').read_bytes())
    bounds=inverse_bounds(result)
    for bound in bounds.values():
        assert mutual_energy(bound,[3,4],[2],0,0)==(6*bound,6*bound)
        lo,hi=mutual_energy(bound,[3,4],[3,4],Q(1,10),Q(1,10))
        assert lo<=bound*(Q(49,10))**2<=bound*(Q(51,10))**2<=hi
    print('Both scalar parity majorants checked on exact-coordinate and nonzero-error examples.')
