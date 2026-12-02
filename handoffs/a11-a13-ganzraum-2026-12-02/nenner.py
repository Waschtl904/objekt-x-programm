"""Post-test diagnostic: bracket the threshold of the fixed sufficient matrix."""
import gzip
import json
from math import floor, sqrt, factorial
from fractions import Fraction as Q
from flint import arb, arb_mat, ctx
from pruefen import ROOT, N, SHIFT, YOUNG, exact, matrix, rational_certificate


def estimate(A, G):
    n=A.nrows()
    D=A.mid()
    L=arb_mat(n,n)
    for k in range(n):
        assert D[k,k]>0
        L[k,k]=D[k,k].sqrt().mid()
        for i in range(k+1,n):
            L[i,k]=(D[i,k]/L[k,k]).mid()
        for i in range(k+1,n):
            for j in range(k+1,i+1):
                D[i,j]=(D[i,j]-L[i,k]*L[j,k]).mid()
    X=L.inv().mid()
    T=X*G*X.transpose()
    rows=[[float(T[i,j].mid()) for j in range(n)] for i in range(n)]
    v=[1.0/sqrt(n)]*n
    for _ in range(500):
        y=[sum(x*y for x,y in zip(row,v)) for row in rows]
        norm=sqrt(sum(t*t for t in y))
        v=[t/norm for t in y]
    return norm


def run():
    ctx.prec=1024
    ctx.threads=4
    data=json.loads(gzip.decompress((ROOT/'ROH.json.gz').read_bytes()))
    eps=Q(data['Gamma_kernel_error_exact'])
    em=8*Q(13,20)**N/factorial(N)
    e_K=Q(26,10)*eps
    e_B=2*e_K+200*em
    result={}
    for par,row in data['parities'].items():
        n=row['dimension']
        A=matrix(row['A'],n,10**100)
        G=exact(1+YOUNG)*matrix(row['complete_model_raw_high_Gram'],n,10**100)
        for i in range(n):
            A[i,i]-=exact(4*e_K+4*SHIFT)
            G[i,i]+=exact((1+1/YOUNG)*e_B**2)
        middle=floor(100*estimate(A,G))
        for sign in (-1,1):
            tick=middle if sign==-1 else middle+1
            while True:
                den=Q(tick,100)
                assert 0<den<100
                cert=rational_certificate(A-G/exact(den),den,G.trace())
                if sign==1 and cert['positive']:
                    result.setdefault(par,{})['sufficient']=dict(denominator=str(den),check=cert)
                    break
                if sign==-1 and cert.get('negative_surrogate_witness'):
                    result.setdefault(par,{})['insufficient']=dict(denominator=str(den),check=cert)
                    break
                tick+=sign
        print(par,[(k,v['denominator']) for k,v in result[par].items()],flush=True)
    (ROOT/'NENNER.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    run()
