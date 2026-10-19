"""Mesin hitung rasional kecil untuk verifikasi fixture, bukan algoritme numerik produksi."""
from fractions import Fraction as F
from functools import reduce


def matrix(a):
    assert isinstance(a,list) and a and a[0] and len({len(r) for r in a})==1
    return [[F(x) for x in r] for r in a]

def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]

def transpose(a):
    return [list(r) for r in zip(*matrix(a))]

def scale(c,a):
    return [[F(c)*v for v in r] for r in matrix(a)]

def add(a,b):
    a,b=matrix(a),matrix(b)
    assert len(a)==len(b) and len(a[0])==len(b[0])
    return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]

def sub(a,b):
    return add(a,scale(-1,b))

def mul(a,b):
    a,b=matrix(a),matrix(b)
    assert len(a[0])==len(b),'Ukuran produk tidak kompatibel'
    return [[sum((x*y for x,y in zip(r,c)),F(0)) for c in zip(*b)] for r in a]

def power(a,k):
    a=matrix(a); assert len(a)==len(a[0]) and isinstance(k,int) and k>=0
    out=eye(len(a))
    for _ in range(k): out=mul(out,a)
    return out

def minor_matrix(a,i,j):
    return [[v for q,v in enumerate(r) if q!=j] for p,r in enumerate(a) if p!=i]

def det(a):
    a=matrix(a); assert len(a)==len(a[0]),'Determinan memerlukan matriks persegi'
    if len(a)==1:return a[0][0]
    return sum(((-1)**j*v*det(minor_matrix(a,0,j)) for j,v in enumerate(a[0])),F(0))

def elimination_det(a):
    """Lintasan independen dari rekursi kofaktor."""
    a=matrix(a); n=len(a); assert n==len(a[0]); out=F(1)
    for j in range(n):
        k=next((i for i in range(j,n) if a[i][j]),None)
        if k is None:return F(0)
        if k!=j:a[k],a[j]=a[j],a[k];out=-out
        p=a[j][j];out*=p
        for i in range(j+1,n):
            c=a[i][j]/p
            a[i]=[u-c*v for u,v in zip(a[i],a[j])]
    return out

def rank(a):
    a=matrix(a);i=0
    for j in range(len(a[0])):
        k=next((k for k in range(i,len(a)) if a[k][j]),None)
        if k is None:continue
        a[i],a[k]=a[k],a[i];p=a[i][j];a[i]=[v/p for v in a[i]]
        for k in range(i+1,len(a)):
            c=a[k][j];a[k]=[x-c*y for x,y in zip(a[k],a[i])]
        i+=1
        if i==len(a):break
    return i

def inverse(a):
    a=matrix(a);n=len(a);assert n==len(a[0]),'Invers dua sisi memerlukan persegi'
    a=[r+s for r,s in zip(a,eye(n))]
    for j in range(n):
        k=next((i for i in range(j,n) if a[i][j]),None)
        if k is None:raise ValueError('Matriks singular')
        a[j],a[k]=a[k],a[j];p=a[j][j];a[j]=[v/p for v in a[j]]
        for i in range(n):
            if i==j:continue
            c=a[i][j];a[i]=[x-c*y for x,y in zip(a[i],a[j])]
    return [r[n:] for r in a]

def cofactors(a):
    a=matrix(a);n=len(a);assert n==len(a[0])
    if n==1:return [[F(1)]] # convention det(empty)=1
    return [[(-1)**(i+j)*det(minor_matrix(a,i,j)) for j in range(n)] for i in range(n)]

def cramer(a,b):
    a,b=matrix(a),matrix(b);d=det(a);assert d!=0 and len(b)==len(a) and len(b[0])==1
    out=[]
    for j in range(len(a)):
        c=[r[:] for r in a]
        for i in range(len(a)):c[i][j]=b[i][0]
        out.append([det(c)/d])
    return out

def polynomial(a,coeff):
    out=scale(0,a)
    for k,c in enumerate(coeff):out=add(out,scale(c,power(a,k)))
    return out

def evaluate(op,args):
    if op=='entry':return matrix(args[0])[args[1]-1][args[2]-1]
    if op=='shape_product':
        a,b=args;assert len(a[0])==len(b);return [len(a),len(b[0])]
    if op=='submatrix':
        a,rows,cols=args;return [[a[i-1][j-1] for j in cols] for i in rows]
    if op=='solve_scalar_equation':
        c,a,b=args;assert F(c)!=0;return scale(1/F(c),sub(b,a))
    if op=='hadamard':
        a,b=map(matrix,args);assert len(a)==len(b) and len(a[0])==len(b[0]);return [[x*y for x,y in zip(r,s)] for r,s in zip(a,b)]
    if op=='symmetric_part':return scale(F(1,2),add(args[0],transpose(args[0])))
    if op=='skew_part':return scale(F(1,2),sub(args[0],transpose(args[0])))
    if op=='left_solve':return mul(inverse(args[0]),args[1])
    if op=='right_solve':return mul(args[1],inverse(args[0]))
    if op=='two_sided_solve':return mul(mul(inverse(args[0]),args[2]),inverse(args[1]))
    if op=='inverse_elimination_product':
        total=eye(len(args[0]))
        for e in args:total=mul(e,total)
        return inverse(total)
    if op=='minor':return det(minor_matrix(matrix(args[0]),args[1]-1,args[2]-1))
    if op=='area':return abs(det(args[0]))
    if op=='triangle_area':return abs(det(args[0]))/2
    if op=='schur':
        a,b,c,d=args;return sub(d,mul(mul(c,inverse(a)),b))
    if op=='chain':return reduce(mul,args)
    if op=='adj':return transpose(cofactors(args[0]))
    if op=='trace':
        a=matrix(args[0]);assert len(a)==len(a[0]);return sum(a[i][i] for i in range(len(a)))
    operations={'mul':mul,'add':add,'sub':sub,'scale':scale,'transpose':transpose,'pow':power,
                'det':det,'inv':inverse,'rank':rank,'cofactors':cofactors,'cramer':cramer,'polynomial':polynomial}
    return operations[op](*args)
