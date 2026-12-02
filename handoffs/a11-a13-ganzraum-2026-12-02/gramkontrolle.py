"""Verify sample entries of the complete high Gram by direct full-image integration."""
import gzip
import json
import sys
from math import comb, factorial
from pathlib import Path
from flint import arb, arb_poly, arb_series, ctx, fmpq


def inner(coefs, moments):
    return sum((c*moments[j] for j,c in enumerate(coefs)),arb(0))


def shifted_gamma(f, kernel, a):
    # Split the physical integral at t, set y=t +/- u, integrate u^(k+l).
    t=arb_poly([0,1])
    powers=[t**i for i in range(len(f))]
    result=arb_poly([])
    plus=t+1
    minus=1-t
    maxpow=len(kernel)+len(f)
    left=[plus**j for j in range(maxpow)]
    right=[minus**j for j in range(maxpow)]
    for k,c in enumerate(kernel):
        coeff=a*c*(a/2)**k
        for j,v in enumerate(f):
            for l in range(j+1):
                n=k+l+1
                result+=coeff*v*comb(j,l)/n*powers[j-l]*((-1)**l*left[n]+right[n])
    return result


def log_moments(x,maxdeg,whole):
    if x==1:
        return whole[:maxdeg+1]
    V=-(1-x*x).log()/2
    primitive=[x.atanh(),V]
    powers=[arb(1)]
    for j in range(maxdeg+2):
        powers.append(powers[-1]*x)
    for j in range(2,maxdeg+3):
        primitive.append(primitive[j-2]-powers[j-1]/(j-1))
    return [(V*powers[j+1]-primitive[j+2])/(j+1) for j in range(maxdeg+1)]


def columns(raw):
    ctx.prec=3100
    ctx.cap=3
    a=arb(13).log()/2
    cutoff=raw['cutoff']
    top=cutoff+180
    t=arb_poly([0,1])
    leg=[arb_poly([1]),t]
    for j in range(1,cutoff):
        leg.append(((2*j+1)*t*leg[-1]-j*leg[-2])*(arb(1)/(j+1)))
    # Derivatives at s=0 of int t^j (1-t^2)^s; series coefficient of s^2 is half its derivative.
    s=arb_series([0,1],prec=3)
    beta=[]
    for j in range(top+1):
        if j<2:
            alpha=arb(j+1)/2
            x=alpha.gamma()*(1+s).gamma()/(2*(1+alpha+s).gamma())
        else:
            x=beta[j-2]*(j-1)/(j+1+2*s)
        beta.append(x)
    whole_V=[-v[1]/2 for v in beta]
    whole_V2=[v[2]/2 for v in beta]
    channels=[(arb(q).log()/a,arb(p).log()/arb(q).sqrt()) for q,p in
              [(2,2),(3,3),(4,2),(5,5),(7,7),(8,2),(9,3),(11,11)]]
    grid=[arb(0),arb(1)]+[abs(1-d) for d,_ in channels]
    grid.sort(key=float)
    assert all(l<r for l,r in zip(grid,grid[1:]))
    kernel=[arb(fmpq(v)) for v in raw['Gamma_polynomial_coefficients']]
    sources={}
    kmaps={}
    degrees=(2,6,3,7)
    def moment(j):
        power=leg[j]
        # Integral on the half interval after parity, full exp kernel integrated termwise.
        val=arb(0)
        for k in range(j%2,300,2):
            val+=(a/2)**k/factorial(k)*sum((v/(k+i+1) for i,v in enumerate(power)),arb(0))
        # |P_j|<=1, uniformly bounded truncated exponential tail for |a/2|<0.65.
        return val+arb(0,arb('1e-650'))
    for n in degrees:
        p=n%2
        sources[n]=arb(2*n+1).sqrt()*(leg[n]-leg[p]*(moment(n)/moment(p)))
        kmaps[n]=shifted_gamma(sources[n],kernel,a)
    pairs=[(2,2),(2,6),(6,6),(3,3),(3,7),(7,7)]
    square={pair:inner(sources[pair[0]]*sources[pair[1]],whole_V2) for pair in pairs}
    projections={n:[inner((t**j)*sources[n],whole_V) for j in range(cutoff+1)] for n in degrees}
    vlog=[log_moments(x,181,whole_V) for x in grid]
    for k,(l,r) in enumerate(zip(grid,grid[1:])):
        mid=(r+l)/2
        logmass=[v-u for u,v in zip(vlog[k],vlog[k+1])]
        mass=[(r**(j+1)-l**(j+1))/(j+1) for j in range(top+1)]
        smooth={}
        for n in degrees:
            w=kmaps[n]
            for d,weight in channels:
                for shift in (-d,d):
                    if abs(mid+shift)<1:
                        w=w+weight*sources[n](t+shift)
                    else:
                        assert abs(mid+shift)>1
            smooth[n]=w
            for j in range(cutoff+1):
                projections[n][j]-=inner(w,mass[j:])
        for pair in pairs:
            n,m=pair
            square[pair]+=inner(smooth[n]*smooth[m],mass)-inner(sources[n]*smooth[m]+sources[m]*smooth[n],logmass)
    low={n:[inner(leg[j],projections[n]) for j in range(n%2,cutoff+1,2)] for n in degrees}
    output=[]
    for n,m in pairs:
        p=n%2
        coeff=square[n,m]-sum(((2*j+1)*u*v for j,u,v in zip(range(p,cutoff+1,2),low[n],low[m])),arb(0))
        pair=raw['parities'][('even','odd')[p]]['complete_model_raw_high_Gram'][(n-p-2)//2][(m-p-2)//2]
        lo,hi=(arb(fmpq(int(z),10**raw['scale_digits'])) for z in pair)
        assert lo<coeff and coeff<hi,(n,m,coeff.str(25),(lo.str(25),hi.str(25)))
        output.append(dict(degrees=[n,m],inside_published_interval=True,display=coeff.str(17)))
    return output


if __name__=='__main__':
    base=Path(sys.argv[1])
    data=json.loads(gzip.decompress((base/'ROH.json.gz').read_bytes()))
    result=columns(data)
    (base/'GRAMSTICHPROBE.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(result)
