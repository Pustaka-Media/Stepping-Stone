"""Aritmetika eksak untuk fixture terpilih, bukan CAS atau mesin bukti analitik umum."""
from fractions import Fraction as F
from math import factorial
from matriks_eksak import matrix, mul, add, sub, scale, transpose, power, rank, inverse, eye, det, polynomial


def c(z):
    assert isinstance(z,list) and len(z)==2
    return [F(z[0]),F(z[1])]

def ca(z,w):return [a+b for a,b in zip(c(z),c(w))]
def cn(z):return [-x for x in c(z)]
def cm(z,w):
    a,b=c(z);u,v=c(w)
    return [a*u-b*v,a*v+b*u]
def norm2(z):
    a,b=c(z);return a*a+b*b

def cd(z,w):
    a,b=c(w);d=a*a+b*b
    if not d:raise ValueError('Pembagi kompleks nol')
    u,v=cm(z,[a,-b]);return [u/d,v/d]

def cp(z,n):
    assert isinstance(n,int)
    if n<0:return cp(cd([1,0],z),-n)
    out=[F(1),F(0)]
    for _ in range(n):out=cm(out,z)
    return out

def peval(coeff,z):
    out=[F(0),F(0)]
    for a in reversed(coeff):out=ca(cm(out,z),[a,0])
    return out

def residue(p,q,a):
    assert peval(q,a)==[0,0]
    dq=[F(j)*F(q[j]) for j in range(1,len(q))]
    return cd(peval(p,a),peval(dq,a))

def principal(angle):
    angle=F(angle)%2
    return angle-2 if angle>1 else angle

def mobius(coeff,z):
    assert len(coeff)==4
    a,b,c_,d=coeff
    assert ca(cm(a,d),cn(cm(b,c_)))!=[0,0],'Det koefisien nol'
    if z=='inf':return 'inf' if c(c_)==[0,0] else cd(a,c_)
    num=ca(cm(a,z),b);den=ca(cm(c_,z),d)
    return 'inf' if den==[0,0] else cd(num,den)

def contour(p,q,poles,radius,turns):
    # Here only centered circles and complete simple-pole lists are supported.
    radius=F(radius);assert radius>0 and isinstance(turns,int)
    assert len(poles)==len(q)-1 and len({tuple(c(z)) for z in poles})==len(poles)
    out=[F(0),F(0)]
    for a in poles:
        assert peval(q,a)==[0,0]
        d=norm2(a)
        if d==radius*radius:raise ValueError('Pole pada kontur')
        res=residue(p,q,a)
        if d<radius*radius:out=ca(out,res)
    return [turns*x for x in out] # integral = 2*pi*i times this complex coefficient

def evaluate(op,args):
    if op=='cmul':return cm(*args)
    if op=='cadd':return ca(*args)
    if op=='cdiv':return cd(*args)
    if op=='cpow':return cp(*args)
    if op=='norm2':return norm2(*args)
    if op=='roots_angles':
        phi,n=args;assert isinstance(n,int) and n>0
        return [(F(phi)+2*k)/n for k in range(n)] # angle units pi; modulus tested separately
    if op=='principal':return principal(*args)
    if op=='coefficient_classes':
        coeff,n=args;assert isinstance(n,int) and n>0
        return [sum((F(a) for j,a in enumerate(coeff) if j%n==r),F(0)) for r in range(n)]
    if op=='phase_filter':
        n,m=args;assert isinstance(n,int) and n>0 and isinstance(m,int)
        return n if m%n==0 else 0
    if op=='log_gap':
        a,b=map(F,args);return principal(a+b)-principal(a)-principal(b)
    if op=='mobius':return mobius(*args)
    if op=='residue_simple':return residue(*args)
    if op=='cot_residue_integer':
        k=args[0];assert isinstance(k,int)
        cosine=F((-1)**k) # cos(k*pi), also sin prime at k*pi
        return cosine/cosine
    if op=='contour':return contour(*args)
    if op=='exp_over_geom':return sum((F(1,factorial(k)) for k in range(args[0]+1)),F(0))
    if op=='sinh_exp_coeff':
        n=args[0];assert n>=1
        return sum((F(1,factorial(j)*factorial(n-j)) for j in range(1,n+1,2)),F(0))
    if op=='exp_pole_residue':
        a,m=args;assert isinstance(m,int) and m>=1
        return F(a)**(m-1)/factorial(m-1)
    if op=='mul':return mul(*args)
    if op=='rank':return rank(*args)
    if op=='det':return det(*args)
    if op=='inverse':return inverse(*args)
    if op=='transpose':return transpose(*args)
    if op=='power':return power(*args)
    if op=='poly':return polynomial(*args)
    if op=='char2':
        a=matrix(args[0]);assert len(a)==len(a[0])==2
        return [det(a),-a[0][0]-a[1][1],F(1)]
    if op=='shift_nullities':
        a,lam,ks=args;a=matrix(a);n=len(a);assert n==len(a[0])
        shifted=sub(a,scale(lam,eye(n)))
        return [n-rank(power(shifted,k)) for k in ks]
    if op=='block_nullities':
        sizes,ks=args;assert sizes and all(isinstance(s,int) and s>0 for s in sizes)
        return [sum(min(k,s) for s in sizes) for k in ks]
    if op=='blocks_from_nullities':
        ds=args[0];assert ds[0]==0 and len(ds)>2
        inc=[b-a for a,b in zip(ds,ds[1:])]
        assert all(x>=0 for x in inc) and all(a>=b for a,b in zip(inc,inc[1:]))
        assert inc[-1]==0,'Diperlukan satu langkah stabil untuk penutupan data'
        return [k for k in range(1,len(inc)) for _ in range(inc[k-1]-inc[k])]
    if op=='quadratic':
        a,v=args;return mul([v],mul(a,[[x] for x in v]))[0][0]
    if op=='cmatmul':
        a,b=args;assert len(a[0])==len(b) and len({len(r) for r in a})==len({len(r) for r in b})==1
        return [[sumc([cm(x,y) for x,y in zip(row,col)]) for col in zip(*b)] for row in a]
    if op=='adjoint':return [[[F(z[0]),-F(z[1])] for z in row] for row in zip(*args[0])]
    if op=='inner':
        assert len(args)==2 and len(args[0])==len(args[1])
        return sumc([cm(u,[v[0],-F(v[1])]) for u,v in zip(*args)])
    raise ValueError(op)

def sumc(values):
    out=[F(0),F(0)]
    for v in values:out=ca(out,v)
    return out

def compare(got,want):
    if isinstance(want,list):
        assert isinstance(got,list) and len(got)==len(want),(got,want)
        return sum(compare(a,b) for a,b in zip(got,want))
    if want=='inf':assert got=='inf';return 1
    assert F(got)==F(want),(got,want)
    return 1
