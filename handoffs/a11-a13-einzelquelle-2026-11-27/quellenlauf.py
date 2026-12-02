"""A11->A13: affine physical source, both parities. Python 3.13, python-flint 0.9.0."""
import argparse
import gzip
import hashlib
import json
from math import factorial
from pathlib import Path

import flint
from flint import arb, arb_mat, arb_poly, ctx, fmpq

DEGREE = 80
DEPTH = 144
SCALE = 10**45
KERNEL_DEGREE = 320
POWERS = [(2,2),(3,3),(4,2),(5,5),(7,7),(8,2),(9,3),(11,11)]


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def fixed(value, places, upper):
    scale = 10**places
    scaled=value*scale
    end = scaled.upper().ceil() if upper else scaled.lower().floor()
    n = int(end.unique_fmpz())
    return ("-" if n<0 else "")+str(abs(n)//scale)+"."+str(abs(n)%scale).zfill(places)


def interval(value, places=32):
    return [fixed(value,places,False),fixed(value,places,True)]


def rounded(value):
    n = int((value.mid()*SCALE+arb(1)/2).floor().unique_fmpz())
    require(abs(value-arb(fmpq(n,SCALE))) < arb(1)/SCALE, "coefficient ball too wide")
    return n


def mvalue(p,t):
    return (t/2).cosh() if p==0 else (t/2).sinh()


def regular_primitives():
    degree = KERNEL_DEGREE
    def inverse(even_offset):
        v = [fmpq(0)]*(degree+2)
        v[0] = fmpq(1)
        for k in range(2,degree+2,2):
            v[k] = -sum((v[k-j]/factorial(j+even_offset) for j in range(2,k+1,2)),fmpq(0))
        return v
    a,b = inverse(0),inverse(1)
    kernel = arb_poly([arb((a[k]+b[k+1])/(4*2**k)) for k in range(degree+1)])
    return kernel.integral(),(arb_poly([0,1])*kernel).integral()


class Geometry:
    def __init__(self):
        self.b = arb(11).log()/2
        self.c = arb(13).log()/2
        self.h = self.c-self.b
        self.q0 = -(2*arb.pi()*self.b).log()-arb.const_euler()
        self.channels = [(q,arb(q).log(),arb(r).log()/arb(q).sqrt()) for q,r in POWERS]
        self.A,self.B = regular_primitives()
        self.mu = [(self.b.sinh()+s*self.b)/2 for s in (1,-1)]
        def integral(sign):
            k = arb(sign)/2
            return ((k*self.c).exp()*(2/k-1/(self.h*k*k))
                    -(k*self.b).exp()*(1/k-1/(self.h*k*k)))
        i,j = integral(1),integral(-1)
        self.lam = [(i+j)/2,(i-j)/2]
        self.lift = [self.lam[p]/self.mu[p] for p in range(2)]
        require(all(abs(v)<10 for v in self.lift),"lift bound")
        require(1<self.b and self.b<1.2 and self.c<1.29 and self.h>arb(".08"),"geometry")
        require((self.b+self.c)/2<arb("1.25"),"Taylor radius")
        require(self.channels[-1][1].overlaps(2*self.b),"q11 endpoint")

    def z(self,t):
        return 1+(t-self.b)/self.h

    def contact(self,s):
        l,r = self.b-s,self.c-s
        # All kernels here are integrated with dx on the signed full line.
        return ((self.z(s)*(r.log()-l.log())+1)/2
                +self.z(s)*(self.A(r)-self.A(l))+(self.B(r)-self.B(l))/self.h)

    def old_gamma(self,t):
        l,r = self.b+t,self.b-t
        diag = -(2*arb.pi()).log()-arb.const_euler()
        plus = (t/2).exp()*(diag-((2*(l/2).tanh()).log()+r.sinh().log()+r)/2)
        minus = (-t/2).exp()*(diag-(l.sinh().log()+l+(2*(r/2).tanh()).log())/2)
        return [(plus+minus)/2,(plus-minus)/2]

    def edges(self):
        b,c=self.b,self.c
        values=[(b*k/32,f"{k}*b/32") for k in range(32)]
        values.extend((b-b/2**j,f"b-b/2^{j}") for j in range(6,DEPTH+1))
        for q,d,_ in self.channels:
            for end,name in [(b,"b"),(-b,"-b"),(c,"c"),(-c,"-c")]:
                for sign in (-1,1):
                    x=end+sign*d
                    if q==11 and name=="-b" and sign==1:
                        require(x.overlaps(b),"11 contact"); continue
                    if x>0 and x<b:
                        values.append((x,f"{name}{'+' if sign==1 else '-'}log({q})"))
                    else:
                        require(x<0 or x>b,"ambiguous prime cutoff")
        values.append((b,"b"))
        # Distance from b, sorted with ball comparisons (no float loss near b).
        values.sort(key=lambda pair:pair[0])
        for (l,_),(r,_) in zip(values,values[1:]):
            require(l<r,"unresolved cell ordering")
        return values

    def stencil(self,t):
        old,new=[],[]
        for q,d,w in self.channels:
            for sign in (-1,1):
                s=t+sign*d
                if abs(s)<self.b:
                    old.append((sign*d,w))
                elif abs(s)<self.c:
                    require(abs(s)>self.b and (s>0 or s<0),"ambiguous support")
                    new.append((q,sign*d,w,1 if s>0 else -1))
                else:
                    require(abs(s)>self.c,"ambiguous outer wall")
        return old,new

    def values(self,t,stencil):
        old,new=stencil
        left,right=self.contact(t),self.contact(-t)
        core=self.old_gamma(t)
        ext=[arb(0),arb(0)]
        # Accumulate old signed translations as entire hyperbolic functions.
        for delta,w in old:
            u=t+delta
            for p in (0,1):
                core[p]-=w*mvalue(p,u)
        for q,delta,w,side in new:
            u=side*(t+delta)
            z=self.z(u)
            if q==11:
                require(side==-1 and delta<0 and 2*self.b-self.c<t and t<self.b,"q11 support")
                require(z.overlaps(1+(self.b-t)/self.h),"q11 profile")
            ext[0]+=w*z
            ext[1]+=side*w*z
        return [-left-(-1)**p*right-ext[p]-self.lift[p]*core[p] for p in (0,1)]


def interpolation_matrix(n):
    # Convert discrete Chebyshev coefficients into Legendre coefficients.
    conv=arb_mat(n,n)
    conv[0,0]=1; conv[1,1]=1
    for k in range(1,n-1):
        for j in range(k+2):
            v=-conv[j,k-1]
            if j:
                v+=2*j*conv[j-1,k]/(2*j-1)
            if j+1<n:
                v+=2*(j+1)*conv[j+1,k]/(2*j+3)
            conv[j,k+1]=v
    cos=[(arb.pi()*j/(2*n)).cos() for j in range(4*n)]
    dct=arb_mat([[cos[(k*(2*j+1))%(4*n)]*(1 if k==0 else 2)/n
                  for j in range(n)] for k in range(n)])
    return [cos[2*j+1] for j in range(n)],conv*dct


def moment_coords(center,w,n):
    # Normed physical coefficients from exponential moments on [-1,1].
    z=w/2
    pair=[mvalue(p,center) for p in (0,1)]
    lead=arb(1)
    result=[[],[]]
    for j in range(n):
        if j:
            lead*=z/(2*j+1)
        term=total=arb(1)
        for k in range(1,15):
            term*=z*z/(2*k*(2*j+2*k+1))
            total+=term
        nxt=term*z*z/(30*(2*j+31))
        require(z<1,"moment series ratio")
        total+=arb(0,(2*nxt).upper())
        coeff=(4*w*(2*j+1)).sqrt()*lead*total
        for p in (0,1):
            result[p].append(coeff*pair[p^(j%2)])
    return result


def run(out, precision):
    require(flint.__version__=="0.9.0","python-flint version")
    ctx.prec=precision
    geom=Geometry()
    edges=geom.edges()
    n=DEGREE+1
    nodes,transform=interpolation_matrix(n)
    raw=[[],[]]
    mom=[[],[]]
    for cell,((l,_),(r,_)) in enumerate(zip(edges[:-2],edges[1:-1])):
        center,w=(l+r)/2,(r-l)/2
        require(2*w<arb(".04") and geom.b-center-2*w>arb(2)**(-146),"analytic disc")
        stencil=geom.stencil(center)
        samples=arb_mat([geom.values(center+w*x,stencil) for x in nodes])
        coeffs=transform*samples
        moments=moment_coords(center,w,n)
        for p in (0,1):
            mom[p].extend(moments[p])
            raw[p].extend(rounded((4*w/(2*j+1)).sqrt()*coeffs[j,p]) for j in range(n))
    # Common certified budgets in physical L2; last cell is represented by zero.
    count=len(raw[0])
    depth_width=geom.b/2**DEPTH
    logd=depth_width.log()
    tail=10**5*(2*depth_width*(logd**2-4*logd+5)).sqrt()
    ratio=arb(25)/31
    ek=16*ratio**(KERNEL_DEGREE+1)/(1-ratio)
    leb=2*n-1
    trunc=(2*geom.b).sqrt()*(1+leb)*10**5*arb(2)**(-DEGREE)
    kernel=(2*geom.b).sqrt()*leb*4*geom.h*ek
    rnd=arb(count).sqrt()/SCALE
    # Simple Taylor approximation proves a tail bound for the orthogonal projection of m.
    m_tail=(2*geom.b).sqrt()*3*arb(".02")**n/factorial(n)+2*(2*depth_width).sqrt()
    require(arb("1.55").cos()>arb(".02") and arb.pi()/2>arb("1.55"),"Cauchy circle")
    require(arb("1.5").sin()>arb(".9"),"Cauchy sinh bound")
    require(geom.b/2**DEPTH<arb(".01"),"strip")
    rows={}; allcoef=[]
    for p,label in enumerate(("gerade","ungerade")):
        rawpair=sum((arb(fmpq(k,SCALE))*v for k,v in zip(raw[p],mom[p])),arb(0))
        alpha=rawpair/(2*geom.mu[p])
        final=[rounded(arb(fmpq(k,SCALE))-alpha*v) for k,v in zip(raw[p],mom[p])]
        allcoef.append(final)
        loss=trunc+tail+kernel+2*rnd+abs(alpha)*m_tail
        eps_num=int((loss.upper()*10**28).ceil().unique_fmpz())
        eps=arb(fmpq(eps_num,10**28))
        require(eps<arb(2)**(-40),"norm gate")
        m_pair=sum((arb(fmpq(k,SCALE))*v for k,v in zip(final,mom[p])),arb(0))
        require(abs(m_pair)<(2*geom.mu[p]).sqrt()*eps,"physical moment gate")
        norm=arb(fmpq(sum(k*k for k in final),SCALE**2)).sqrt()
        nlo,nhi=interval(norm,30)
        lower=max(arb(0),arb(nlo)-eps)**2*10**44
        upper=(arb(nhi)+eps)**2*10**44
        raw_norm=14*geom.h/3
        # A second raw norm integral uses three monomial integrals of the affine source.
        us=(arb(1),arb(1)/2,arb(1)/3)
        require(raw_norm.overlaps(2*geom.h*(us[0]+2*us[1]+us[2])),"affine norm")
        rows[label]=dict(W=interval(raw_norm+2*geom.lam[p]**2/geom.mu[p]),
                         mu=interval(geom.mu[p]),lambda_z=interval(geom.lam[p]),
                         old_lift_ratio=interval(geom.lift[p]),projected_raw_coefficient=interval(alpha),
                         final_log_coefficient=interval((1+geom.lift[p]*mvalue(p,geom.b))/2),
                         errors_upper={k:fixed(v,45,True) for k,v in
                             dict(interpolation=trunc,endpoint_strip=tail,regular_kernel=kernel,
                                  raw_grid_rounding=rnd,moment_tail=abs(alpha)*m_tail,
                                  final_grid_rounding=rnd).items()},
                         epsilon_upper=f"0.{eps_num:028d}",epsilon_rational=f"{eps_num}/10^28",
                         moment_abs_upper=fixed(abs(m_pair),40,True),
                         allowed_moment_lower=fixed((2*geom.mu[p]).sqrt()*eps,30,False),
                         approximation_norm_interval=[nlo,nhi],
                         majorant_energy_interval_integer=[fixed(lower,0,False).split('.')[0],
                                                          fixed(upper,0,True).split('.')[0]])
    coords=dict(edges=[name for _,name in edges],degree=DEGREE,denominator=str(SCALE),
                layout="ascending cells, then degree 0..80; final endpoint cell identically zero",
                gerade=[str(k) for k in allcoef[0]],ungerade=[str(k) for k in allcoef[1]])
    body=(json.dumps(coords,separators=(",",":"))+"\n").encode()
    out.mkdir(parents=True,exist_ok=True)
    (out/"KOORDINATEN.json.gz").write_bytes(gzip.compress(body,mtime=0))
    report=dict(test="C_p z0 on both parities",precision_bits=precision,flint=flint.__version__,
                channels=[q for q,_ in POWERS],nonzero_cells=len(edges)-2,coordinates_per_parity=count,
                coordinate_json_sha256=hashlib.sha256(body).hexdigest(),parities=rows,
                A13_positivity_evaluated=False)
    (out/"ERGEBNIS.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("out",type=Path)
    parser.add_argument("--bits",type=int,default=448)
    args=parser.parse_args()
    run(args.out,args.bits)
