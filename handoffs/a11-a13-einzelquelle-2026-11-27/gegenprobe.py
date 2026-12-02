"""Alternative point formula and exact audit of the serialized vectors."""
import gzip
import hashlib
import json
import sys
from fractions import Fraction
from math import factorial
from pathlib import Path
from flint import arb,arb_poly,ctx,fmpq
from original_schnittstelle import mutual_energy
from quellenlauf import (DEGREE,KERNEL_DEGREE,Geometry,SCALE,interval,mvalue,
                         moment_coords,require,fixed)


def original_gamma(g,t,s):
    # Direct physical D_H+V+q0-K_reg applied to exp(s*t/2).
    hpart=arb(0)
    kpart=arb(0)
    for L,k in [(g.b+t,arb(-s)/2),(g.b-t,arb(s)/2)]:
        hpart-=sum(((k*L)**j/(2*j*factorial(j)) for j in range(1,101)),arb(0))
        ep=arb_poly([k**j/factorial(j) for j in range(101)])
        kpart+=(g.A.derivative()*ep).integral()(L)
    V=-(1-(t/g.b)**2).log()/2
    # |kL|<1.2. Polynomial-exponential truncation and D_H error <1e-131.
    err=16*(arb(25)/31)**(KERNEL_DEGREE+1)/(1-arb(25)/31)
    require(100*arb("1.2")**101/factorial(101)<arb("1e-131"),"exp bound")
    return (s*t/2).exp()*(hpart+V+g.q0-kpart)+arb(0,(50*err+arb("1e-131")).upper())


def exponential_contact(g,s):
    J=2600
    dist=g.b-s
    first=(-dist/2).exp()
    step=(-2*dist).exp()
    tail_h=(-g.h/2).exp()
    step_h=(-2*g.h).exp()
    total=arb(0)
    for j in range(J):
        a=2*j+arb(1)/2
        total+=first*((1-tail_h)/a+(1-(1+a*g.h)*tail_h)/(g.h*a*a))
        first*=step
        tail_h*=step_h
    tail=2*g.h*first/(1-step)
    return total+arb(0,tail.upper())


def verify(folder):
    ctx.prec=540
    g=Geometry()
    checks=[]
    for t in [g.b/5,3*g.b/4,g.b-g.h/3]:
        exact=[original_gamma(g,t,s) for s in (1,-1)]
        old=[(exact[0]+exact[1])/2,(exact[0]-exact[1])/2]
        contact=[exponential_contact(g,t),exponential_contact(g,-t)]
        target=g.values(t,g.stencil(t))
        for p in (0,1):
            source=-contact[0]-(-1)**p*contact[1]
            for _,d,w in g.channels:
                for x in [t-d,t+d]:
                    if abs(x)<g.b:
                        old[p]-=w*mvalue(p,x)
                    elif abs(x)<g.c:
                        source-=w*(1 if x>0 else (-1)**p)*g.z(abs(x))
            difference=source-g.lift[p]*old[p]-target[p]
            require(abs(difference)<arb("1e-25"),"alternate raw signed source")
            checks.append(fixed(abs(difference),30,True))
    report=json.loads((folder/"ERGEBNIS.json").read_bytes())
    data=gzip.decompress((folder/"KOORDINATEN.json.gz").read_bytes())
    require(hashlib.sha256(data).hexdigest()==report["coordinate_json_sha256"],"coordinates hash")
    decoded=json.loads(data)
    original=Path(__file__).with_name("original_schnittstelle.py").read_bytes().replace(b"\r\n",b"\n")
    require(hashlib.sha1(b"blob "+str(len(original)).encode()+bytes([0])+original).hexdigest()
            =="ad1084157bbdb924a4ffbedc1074d770db8dd4ba","pinned interface")
    edges=g.edges()
    require(decoded["edges"]==[label for _,label in edges],"edges")
    control_moments={}
    for p,name in enumerate(("gerade","ungerade")):
        info=report["parities"][name]
        coeff=list(map(int,decoded[name]))
        norm2=Fraction(sum(k*k for k in coeff),SCALE**2)
        nlo,nhi=map(Fraction,info["approximation_norm_interval"])
        eps=Fraction(info["epsilon_upper"])
        require(nlo*nlo<=norm2<=nhi*nhi and eps<=Fraction(1,2**40),"rational norm gate")
        lo,hi=map(int,info["majorant_energy_interval_integer"])
        require(lo<=10**44*max(0,nlo-eps)**2 and hi>=10**44*(nhi+eps)**2,
                "whole outward energy")
        values=[Fraction(k,SCALE) for k in coeff]
        ref_lo,ref_hi=mutual_energy(values,values,eps,eps)
        require(max(lo,ref_lo)<=10**44*norm2<=min(hi,ref_hi),"published interface")
        moment=arb(0)
        for i,((l,_),(r,_)) in enumerate(zip(edges[:-2],edges[1:-1])):
            v=moment_coords((l+r)/2,(r-l)/2,DEGREE+1)[p]
            c=coeff[i*(DEGREE+1):(i+1)*(DEGREE+1)]
            moment+=sum((x*k for x,k in zip(v,c)),arb(0))/SCALE
        require(abs(moment)<(2*g.mu[p]).sqrt()*arb(fmpq(eps.numerator,eps.denominator)),
                "serialized moment")
        control_moments[name]=fixed(abs(moment),55,True)
    return dict(raw_point_error_uppers=checks,raw_point_locations=["b/5","3b/4","b-h/3"],
                rational_norm_energy_checks=2,physical_moment_checks=2,published_interface_checks=2,
                moment_abs_upper=control_moments)

if __name__=="__main__":
    result=verify(Path(sys.argv[1]))
    print(json.dumps(result,indent=2))
