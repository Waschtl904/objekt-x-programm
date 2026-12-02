"""Verify the frozen physical A13 block comparison (Python 3.13, python-flint 0.9.0)."""
import gzip
import hashlib
import json
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path

import flint
from flint import arb, arb_mat, ctx, fmpq, fmpz_mat
from gamma_neu import coefficient_data
from primgewicht import row_bound
from rohstichprobe import compare


ROOT = Path(__file__).resolve().parent
SHIFT = Q(1, 10**80)
N = 384
YOUNG = Q(1, 10**12)


def exact(q):
    q = Q(q)
    return arb(fmpq(q.numerator, q.denominator))


def endpoints(ball, digits=85):
    scale = 10**digits
    lo = int((ball*scale).lower().floor().unique_fmpz())
    hi = int((ball*scale).upper().ceil().unique_fmpz())
    return [str(Q(lo,scale)), str(Q(hi,scale))]


def matrix(pairs, n, scale):
    assert len(pairs) == n and all(len(row) == n for row in pairs)
    def entry(pair):
        lo, hi = map(int, pair)
        assert lo <= hi
        return arb(fmpq(lo+hi,2*scale)) + arb(0,arb(fmpq(hi-lo,2*scale)))
    return arb_mat([[entry(v) for v in row] for row in pairs])


def constants():
    a = arb(13).log()/2
    assert a < exact(Q(13,10)) and exact(Q(13,10)).cosh() < 2
    assert exact(Q(155,100)).cos()>exact(Q(2,100))
    assert exact(Q(3,10)).sinh()>exact(Q(3,10))
    assert exact(Q(15,10)).sin()>exact(Q(9,10)) and arb.pi()/2>exact(Q(155,100))
    for sign, carrier_low in [(1,arb(1)),(-1,a/(2*arb(3).sqrt()))]:
        moment_norm_sq=(a.sinh()/a+sign)/2
        assert carrier_low > exact(Q(1,4)) and moment_norm_sq/carrier_low**2 < 4
    e_m = 8*Q(13,20)**N/factorial(N)
    assert e_m < Q('1e-800')
    q0 = -(2*arb.pi()*a).log()-arb.const_euler()
    harmonic = sum((arb(1)/j for j in range(1,N+1)),arb(0))
    gamma_tail = 2*a*a*exact(Q(3,8))*(arb(2)/(3*N*(N+1))).sqrt()
    cap = row_bound()
    raw_high = harmonic+q0-cap-gamma_tail
    assert 200*e_m+100*e_m**2+4*SHIFT < Q(1,1000)
    high = Q(int(((raw_high-exact(Q(1,1000)))*100).lower().floor().unique_fmpz()),100)
    assert high>0
    return e_m, high, dict(prime_potential_cap=endpoints(cap,16),
                           gamma_high_loss=endpoints(gamma_tail,16),raw_high=endpoints(raw_high,16),
                           high_denominator=str(high))


def rational_certificate(F, high, trace):
    n = F.nrows()
    # Candidate factorization uses midpoints only. Both verdicts below verify the original balls.
    C = F.mid()
    L = arb_mat(n,n)
    den = 10**85
    for k in range(n):
        pivot = C[k,k].mid()
        if not pivot>0:
            w = [arb(0)]*n
            w[k] = arb(1)
            for j in reversed(range(k)):
                w[j] = (-sum((L[i,j]*w[i] for i in range(j+1,k+1)),arb(0))/L[j,j]).mid()
            integers = [int((v*den).mid().floor().unique_fmpz()) for v in w]
            vec = arb_mat([[arb(fmpq(v,den))] for v in integers])
            value = (vec.transpose()*F*vec)[0,0]
            return dict(positive=False, negative_surrogate_witness=bool(value<0),
                        dimension=n,first_candidate_pivot=k+1, direction_numerators=list(map(str,integers)),
                        direction_denominator=str(den),model_minorant_witness_value=endpoints(value))
        L[k,k] = pivot.sqrt().mid()
        for i in range(k+1,n):
            L[i,k] = (C[i,k]/L[k,k]).mid()
        for i in range(k+1,n):
            for j in range(k+1,i+1):
                C[i,j] = (C[i,j]-L[i,k]*L[j,k]).mid()
    X = L.inv().mid()
    A = fmpz_mat(n,n)
    S = fmpz_mat(n,n)
    for i in range(n):
        for j in range(i+1):
            v=int((F[i,j]*den).mid().floor().unique_fmpz())
            assert abs(F[i,j]*den-v)<2 and abs(F[j,i]*den-v)<2
            A[i,j]=A[j,i]=v
            S[i,j]=int((X[i,j]*den).mid().floor().unique_fmpz())
        assert S[i,i]>0
        A[i,i]-=2*n
    T=S*A*S.transpose()
    margin=min(int(T[i,i])-sum(abs(int(T[i,j])) for j in range(n) if j!=i) for i in range(n))
    assert margin>0
    schur=Q(margin,den*sum(int(S[i,j])**2 for i in range(n) for j in range(i+1)))
    r=isqrt(int(trace.upper().ceil().unique_fmpz()))+1
    assert trace<r*r
    floor=min(high,schur)/(4*(1+r/high)**2)
    assert floor>0
    return dict(positive=True,dimension=n,gershgorin_integer_margin=str(margin),
                finite_lower=str(schur),physical_penalized_lower=str(floor),
                coupling_norm_integer_upper=r)


def run():
    assert flint.__version__=='0.9.0'
    assert hashlib.sha256((ROOT/'VERSUCH.json').read_bytes().replace(b'\r\n',b'\n')).hexdigest() in {
        '90b24a0b7116140b614dfb115afbaaf3eae5da4a94989080b0d78a3c6c850dce'}
    ctx.prec=1024
    ctx.threads=4
    e_m, high, summary=constants()
    raw_bytes=(ROOT/'ROH.json.gz').read_bytes()
    raw=json.loads(gzip.decompress(raw_bytes))
    assert raw['endpoint']=='log(13)/2' and raw['active_prime_powers']==[2,3,4,5,7,8,9,11]
    assert raw['precision_bits']==2560 and raw['cutoff']==383 and raw['Gamma_degree']==160
    assert raw['scale_digits']==100 and raw['model_high_support_last_degree']==544
    assert set(raw['parities'])=={'even','odd'}
    poly,eps=coefficient_data()
    assert Q(raw['Gamma_kernel_error_exact'])==eps and list(map(str,poly))==raw['Gamma_polynomial_coefficients']
    checks=compare(raw)
    ctx.prec=1024
    e_K=Q(26,10)*eps
    e_B=2*e_K+200*e_m
    e_L=4*e_K+4*SHIFT
    summary['kernel_uniform_upper']=endpoints(exact(eps),82)[1]
    cases={}
    for key,row in raw['parities'].items():
        n=row['dimension']
        assert n==191
        A=matrix(row['A'],n,10**100)
        G=matrix(row['complete_model_raw_high_Gram'],n,10**100)
        F=A-exact((1+YOUNG)/high)*G
        margin=exact(e_L+(1+1/YOUNG)*e_B**2/high)
        for i in range(n):
            F[i,i]-=margin
        trace=exact(1+YOUNG)*G.trace()+exact(n*(1+1/YOUNG)*e_B**2)
        cases[key]=rational_certificate(F,high,trace)
        print(key, cases[key]['positive'],flush=True)
    verdict='PASS_CONDITIONAL' if all(v['positive'] for v in cases.values()) else 'UNRESOLVED'
    result=dict(verdict=verdict,rule_sha256=hashlib.sha256((ROOT/'VERSUCH.json').read_bytes()).hexdigest(),
                raw_sha256=hashlib.sha256(raw_bytes).hexdigest(),
                constants=summary,raw_entry_cross_checks=checks,parities=cases)
    (ROOT/'ERGEBNIS.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    run()
