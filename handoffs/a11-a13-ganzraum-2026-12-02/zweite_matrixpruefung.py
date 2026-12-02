"""Reversed-order interval elimination as a second check of rounded v2 endpoints."""
import gzip
import json
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
from flint import arb, ctx, fmpq

ROOT=Path(__file__).parent/'v2'


def ball(x):
    x=Q(x)
    return arb(fmpq(x.numerator,x.denominator))


def run():
    ctx.prec=1800
    raw=json.loads(gzip.decompress((ROOT/'ROH.json.gz').read_bytes()))
    primary=json.loads((ROOT/'ERGEBNIS.json').read_bytes())
    assert primary['verdict']=='PASS_CONDITIONAL' and primary['constants']['high_denominator']=='13/10'
    den=10**100
    high=Q(13,10)
    kerr=Q(13,5)*Q(raw['Gamma_kernel_error_exact'])
    merr=8*Q(13,20)**448/factorial(448)
    young=Q('1e-12')
    diagonal=4*Q('1e-80')+4*kerr+(1+1/young)*(2*kerr+200*merr)**2/high
    outputs={}
    for parity, floor, inverse in [('even',Q('1.07820e-54'),Q('9.275e53')),
                                   ('odd',Q('1.98925e-51'),Q('5.028e50'))]:
        r=primary['parities'][parity]['coupling_norm_integer_upper']
        assert r==13
        s=floor*4*(1+r/high)**2
        assert Q(primary['parities'][parity]['physical_penalized_lower'])>floor and floor*inverse>1
        A=raw['parities'][parity]['A']
        G=raw['parities'][parity]['complete_model_raw_high_Gram']
        n=len(A)
        errGram=(1+1/young)*(2*kerr+200*merr)**2
        assert (1+young)*sum(Q(int(G[i][i][1]),den) for i in range(n))+n*errGram<r*r
        # Form a separate integer Loewner minorant from outward raw intervals.
        # Centering the entire interval entry only after the combined operations
        # matters. Off-diagonal interval errors are paid in diagonal row sums.
        scale=10**83
        fixed=[[0]*n for _ in range(n)]
        row_errors=[0]*n
        for i in range(n):
            for j in range(i+1):
                a0,a1=map(int,A[i][j])
                b0,b1=map(int,G[i][j])
                assert A[i][j]==A[j][i] and G[i][j]==G[j][i]
                lo=(a0-(1+young)*b1/high)/den
                hi=(a1-(1+young)*b0/high)/den
                if i==j:
                    lo-=diagonal+s
                    hi-=diagonal+s
                k=(scale*lo).__floor__()
                eps=(hi*scale-k).__ceil__()
                fixed[i][j]=fixed[j][i]=k
                row_errors[i]+=eps
                if i!=j:
                    row_errors[j]+=eps
        for i,e in enumerate(row_errors):
            fixed[i][i]-=e
        seq=list(reversed(range(n)))
        # Starting with exact integer point entries avoids loss from repeated
        # interval dependencies on the original uncertain radii.
        T=[[arb(fixed[i][j])/scale for j in seq] for i in seq]
        pivots=[]
        for j in range(n):
            pivot=T[j][j]
            assert pivot>0,(parity,j,pivot)
            pivots.append(pivot)
            for i in range(j+1,n):
                mul=T[i][j]/pivot
                for k in range(j+1,i+1):
                    T[i][k]-=mul*T[k][j]
        low=int((min(x.lower() for x in pivots)*10**90).lower().floor().unique_fmpz())
        assert low>0
        outputs[parity]=dict(reversed_strict_pivots=len(pivots),min_pivot_lower=str(Q(low,10**90)),
                             physical_lower_strict=str(floor),physical_inverse_upper=str(inverse))
        print(parity,len(pivots),flush=True)
    (ROOT/'ZWEITE_MATRIXPRUEFUNG.json').write_text(json.dumps(outputs,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    run()
