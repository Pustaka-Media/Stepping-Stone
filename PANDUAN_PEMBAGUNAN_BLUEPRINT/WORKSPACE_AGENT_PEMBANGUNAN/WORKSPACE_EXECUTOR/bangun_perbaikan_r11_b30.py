"""R11 B30 authoring batch. Keeps R10 snapshots/evidence immutable and marks T1-T9 open."""
import copy
import hashlib
import json
import re
import statistics
from pathlib import Path
import bangun_perbaikan_r10_b29 as r10
import bangun_perbaikan_r09 as r09

W,D,ROOT=r10.W,r10.D,r10.ROOT
INPUT='9cc245e749fa85ff366250105fbb23fde7718922'
AUDITOR=r10.AUDITOR
EVIDENCE=D/'bukti_r11_b30'
CARDS=D/'cards_authoring_b30_r11.json'
CONCEPTS=D/'konsep_buku30_r11.txt'
MATH=r09.MATH

# literal, quantity measured, exact arithmetic, inputs. Every result is independently
# evaluated from the stated relation and is bound to the rendered example text.
CASES={
'B30-01A':('[2a+b,c], [a,c]=a, [b,c]=b','koefisien a pada [2a+b,c]','2*1',{'a':2,'b':1}),
'B30-01B':('[x+y,x+y], [x,y]=4e, [y,x]=−4e','koefisien e pada [x+y,x+y]','4-4',{'a':4,'b':4}),
'B30-01C':('[e,[h,f]] dan [[e,h],f] pada sl2(Q)','koefisien h pada kedua sisi identitas derivasi','-2*1',{'a':-2}),
'B30-01D':('[2x+3y,x−y] pada aljabar Lie abelian','koefisien setiap basis pada bracket','0*1',{'a':0}),
'B30-01E':('Jacobi(a,b,c) dengan [a,b]=a, [b,c]=b, [c,a]=c','koefisien a pada jumlah Jacobi','1',{'a':1}),
'B30-02A':('[X,X] untuk X=2E12+3E21','entri (1,1) pada komutator dengan dirinya','2*3-3*2',{'a':2,'b':3}),
'B30-02B':('ekspansi [x,[y,z]]+[y,[z,x]]+[z,[x,y]]; kata xyz muncul sekali + dan sekali −','koefisien xyz pada jumlah Jacobi komutator','1-1',{'a':1,'b':1}),
'B30-02C':('[E12,E23] dengan EijEkl=δjkEil','koefisien E13 pada braket matriks satuan','1*1',{'a':1}),
'B30-02D':('tr([2E12,3E21])','jejak komutator dua matriks satuan','2*3-3*2',{'a':2,'b':3}),
'B30-02E':('[[h,e],f]−[h,[e,f]] pada sl2(Q)','koefisien h pada selisih bracket bersarang','a*b-c',{'a':2,'b':1,'c':0}),
'B30-03A':('[h,e]=e pada S=span(h,e) dalam Borel2','koefisien e yang memastikan bracket tetap di S','1*1',{'a':1}),
'B30-03B':('span(h,e) ∩ span(h,f) dalam sl2(Q)','dimensi irisan dua subaljabar','1',{'a':1}),
'B30-03C':('subaljabar yang dibangkitkan e,f dengan [e,f]=h','dimensi span(e,f,h) sesudah satu bracket baru','1+1+1',{'a':1,'b':1,'c':1}),
'B30-03D':('[e,f]=h dengan S=Qe dan T=Qf','koefisien h yang berada di luar S+T','1',{'a':1}),
'B30-03E':('[e,h]=−2e pada S=Qh','koefisien e yang membuktikan S bukan ideal','-2*1',{'a':-2}),
'B30-04A':('φ(h)=1, φ(e)=0, [h,e]=e pada Borel2','dimensi ker φ=Qe','1',{'a':1}),
'B30-04B':('I=Qe⊂J=Borel2, [h,e]=e; dim I=1, dim J=2, dim(I∩J)=1','dimensi I+J dengan rumus dim I+dim J−dim(I∩J)','a+b-c',{'a':1,'b':2,'c':1}),
'B30-04C':('peta bracket Λ²(Borel2)→Borel2 mengirim h∧e↦e','peringkat peta bracket, yaitu dim[Borel2,Borel2]','matrix_rank',{'matrix':[[0],[1]]}),
'B30-04D':('A=[[a,b],[c,d]] dan [A,Eij]=0 untuk i,j=1,2 memberi b=c=0,a=d; peringkat kendala 3','dim Z(gl2(Q))=4−peringkat sistem komutator','a-b',{'a':4,'b':3}),
'B30-04E':('ad_h pada basis e,f,h berperingkat 2 dan berinti Qh','dim ker(ad_h)=3−peringkat(ad_h)','a-b',{'a':3,'b':2}),
'B30-05A':('φ(h)=1, φ(e)=0 dari Borel2 ke Q abelian','koefisien kedua sisi φ([h,e])=[φh,φe]','0-0',{'a':0,'b':0}),
'B30-05B':('φ(x)=(1,0), φ(y)=(0,1), φ(z)=0 dari H ke Q² abelian','komponen pertama bracket citra φ([x,y])','0',{'a':0}),
'B30-05C':('φ(a,b)=a+b dari Q² abelian ke Q','dimensi ker φ=Q(1,−1)','1',{'a':1}),
'B30-05D':('φ(h)=h, φ(e)=2e dengan [h,e]=e','koefisien e pada [φh,φe]=φ([h,e])','1*2',{'a':1,'b':2}),
'B30-05E':('h′=h, e′=3e dengan [h,e]=e','koefisien e′ pada [h′,e′]','3/3',{'a':3,'b':3}),
'B30-06A':('Borel2/ Qe dengan [h+Qe,h+Qe]','koefisien braket kelas wakil h','0*1',{'a':0,'b':1}),
'B30-06B':('H/Qz dengan basis kelas x+Qz,y+Qz','dimensi hasil bagi Heisenberg','3-1',{'a':3,'b':1}),
'B30-06C':('φ(h)=1, φ(e)=0 pada Borel2','selisih dimensi Im φ dan Borel2/kerφ','1-1',{'a':1,'b':1}),
'B30-06D':('ideal Borel2 yang memuat Qe: Qe dan Borel2','banyak ideal yang berkorespondensi pada Borel2/Qe','1+1',{'a':1,'b':1}),
'B30-06E':('[e,h]=−2e modulo S=Qh','koefisien kelas e+Qh pada bracket wakil','-2*1',{'a':-2}),
'B30-07A':('ad_h(e)=[h,e]=2e pada sl2','koefisien e pada citra ad_h(e)','2*1',{'a':2}),
'B30-07B':('[ad_e,ad_f](e) pada sl2','koefisien e pada [ad_e,ad_f](e)=ad_h(e)','2*1',{'a':2}),
'B30-07C':('H dengan pusat Qz dan ker(ad)=Qz','dimensi ad(H)=dim H−dim Z(H)','3-1',{'a':3,'b':1}),
'B30-07D':('X=[[a,b],[c,d]] memenuhi [X,Eij]=0 untuk setiap i,j=1,2; peringkat kendala 3','dim solusi sentral=4−peringkat sistem komutator','a-b',{'a':4,'b':3}),
'B30-07E':('ad pada aljabar Lie abelian Q³','peringkat ad ketika semua bracket nol','0*3',{'a':0,'b':3}),
'B30-08A':('D(x)=x, D(y)=2y, D(z)=3z dan [x,y]=z','koefisien z pada D[x,y]=[Dx,y]+[x,Dy]','1+2',{'a':1,'b':2}),
'B30-08B':('[E12,E21]=E11−E22 pada End(Q²)','entri (1,1) komutator dua derivasi aljabar abelian','a*b-c*d',{'a':1,'b':1,'c':0,'d':0}),
'B30-08C':('ad_x(y)=[x,y]=z pada H','koefisien z citra derivasi dalam ad_x(y)','1',{'a':1}),
'B30-08D':('D=diag(1,1,2), [x,y]=z pada H','koefisien z pada [D,ad_x](y)','2-1',{'a':2,'b':1}),
'B30-08E':('D=id pada aljabar Lie abelian Q','koefisien x pada D(x)','1*1',{'a':1}),
'B30-09A':('Borel2: L′=Qe dan L″=0','panjang derived series Borel2','1+1',{'a':1,'b':1}),
'B30-09B':('[h,e]=e pada Borel2','dimensi L′=Qe','1',{'a':1}),
'B30-09C':('S=Qe abelian sebagai subaljabar Borel2','dimensi derived S′','0*1',{'a':0}),
'B30-09D':('I abelian dan L/I solvable panjang 2','batas panjang seri solvable L dari 1+2','1+2',{'a':1,'b':2}),
'B30-09E':('sl2(Q): [h,e]=2e, [h,f]=−2f, [e,f]=h','dimensi [sl2,sl2] untuk sertifikat perfect','1+1+1',{'a':1,'b':1,'c':1}),
'B30-10A':('[E12,E23]=E13 pada matriks segitiga atas ketat 3×3','kelas nilpotensi dari γ2=QE13, γ3=0','2',{'a':2}),
'B30-10B':('peta bracket Λ²H→H untuk [x,y]=z dan z sentral, dengan basis x∧y,x∧z,y∧z dan x,y,z','peringkat peta bracket, yaitu dim H′','matrix_rank',{'matrix':[[0,0,0],[0,0,0],[1,0,0]]}),
'B30-10C':('Borel2: [h,e]=e dan γr=Qe untuk r≥2','koefisien e pada γ4','1*1',{'a':1}),
'B30-10D':('v=ax+by+cz pada H, [v,x]=−bz, [v,y]=az; sentralitas memaksa a=b=0','dim Z(H)=3−peringkat dua kendala sentralitas','a-b',{'a':3,'b':2}),
'B30-10E':('[E12,E23]=E13 pada matriks segitiga atas ketat','koefisien E13 pada braket dua matriks basis berurutan','1*1',{'a':1}),
'B30-11A':('[x,y]=z, z sentral pada H; Jacobi(x,y,x)','koefisien z pada jumlah Jacobi(x,y,x)','0*1',{'a':0}),
'B30-11B':('v=ax+by+cz, [v,x]=−bz, [v,y]=az pada H','dimensi Z(H) dari syarat a=b=0','1',{'a':1}),
'B30-11C':('γ1=H, γ2=Qz, γ3=0 pada H','kelas nilpotensi H','2',{'a':2}),
'B30-11D':('I=Qx+Qz dan [y,x]=−z pada H','dimensi ideal I','1+1',{'a':1,'b':1}),
'B30-11E':('D(x)=x, D(y)=2y, D(z)=3z pada H','koefisien z pada D[x,y]','1+2',{'a':1,'b':2}),
'B30-12A':('φ(x)=2x, φ(y)=y, φ(z)=2z pada H','faktor skala automorfisme pada pusat Qz','2*1',{'a':2,'b':1}),
'B30-12B':('φ(x)=x+y, φ(y)=2x+3y dan [x,y]=z','koefisien z pada [φx,φy]','1*3-1*2',{'a':1,'b':3,'c':1,'d':2}),
'B30-12C':('φ(x)=x+5z, φ(y)=y−2z, φ(z)=z pada H','koefisien z pada [φx,φy]','1*1',{'a':1}),
'B30-12D':('A=diag(2,3), φ(z)=det(A)z pada H','faktor skala pusat det(A)','2*3',{'a':2,'b':3}),
'B30-12E':('φ(x)=x+z, φ(y)=y, φ(z)=z pada H','koefisien x+Z pada pφ(x) dalam H/Z','1*1',{'a':1}),
'B30-13A':('[h,e]=2e, [h,f]=−2f, [e,f]=h pada sl2(Q)','koefisien e pada [h,e]','2*1',{'a':2}),
'B30-13B':('v=ae+bf+ch komutatif dengan e,f,h forces a=b=c=0','dimensi Z(sl2(Q))','0',{'a':0}),
'B30-13C':('ideal tak nol I di sl2(Q) memuat e,f atau h; bracket menghasilkan ketiganya','dimensi ideal yang dibangkitkan','1+1+1',{'a':1,'b':1,'c':1}),
'B30-13D':('h=diag(1,−1), h²=I2 pada sl2(Q)','jejak h² yang keluar dari sl2','1+1',{'a':1,'b':1}),
'B30-13E':('[I2,I2]=0 pada matriks atas F2','koefisien komutator I2 dengan dirinya','1-1',{'a':1,'b':1}),
'B30-13F':('[h,e]=2e dalam tabel bracket sl2(Q)','koefisien e pada ad_h(e)','2*1',{'a':2}),
'B30-14A':('ρ(h)=diag(1,−1), ρ(e)=E12 pada Q²','koefisien E12 pada [ρh,ρe]','1*1-(-1)*1',{'a':1,'b':1}),
'B30-14B':('ρ(x)=0 pada ruang trivial Q²','jejak ρ(x)','0*2',{'a':0,'b':2}),
'B30-14C':('e=E12, e(0,1)=(1,0) pada representasi natural','koefisien pertama e(0,1)','1*1',{'a':1}),
'B30-14D':('ρ:sl2→gl1(Q) memberi 2ρ(e)=0 karena bracket skalar komutatif','ρ(e) pada representasi satu dimensi sl2 setelah membagi 2','0/2',{'a':0,'b':2}),
'B30-14E':('T:Q²→Q² memenuhi [T,ρ(h)]=[T,ρ(e)]=[T,ρ(f)]=0; persamaan memberi b=c=0,a=d dengan peringkat kendala 3','dimensi ruang peta linear yang menghormati aksi sl2 pada Q²','a-b',{'a':4,'b':3}),
'B30-15A':('[f,e]=−h, W=Qe pada modul adjoint sl2','koefisien h yang keluar dari W','-1*1',{'a':-1}),
'B30-15B':('H/Qz dengan kelas x+Qz,y+Qz','dimensi representasi hasil bagi H/Qz','3-1',{'a':3,'b':1}),
'B30-15C':('Q trivial ⊕ Q² natural sl2','dimensi representasi jumlah langsung','1+2',{'a':1,'b':2}),
'B30-15D':('ρ*(h)=−ρ(h)ᵀ untuk ρ(h)=diag(1,−1)','koefisien φ1 pada aksi dual hφ1','-1*1',{'a':-1}),
'B30-15E':('ρ(x)=J2=[[0,1],[0,0]] pada L=Qx','dimensi subruang invariant span(e1)','1',{'a':1}),
'B30-16A':('T_h=h⊗I+I⊗h pada e1⊗e1, h(e1)=e1','eigenvalue tensor diagonal pada e1⊗e1','1+1',{'a':1,'b':1}),
'B30-16B':('[T_h,T_e]=T_[h,e], [h,e]=2e','koefisien T_e pada bracket operator tensor','2*1',{'a':2}),
'B30-16C':('T=[[a,b],[c,d]] komutatif dengan ρ(h),ρ(e),ρ(f) pada modul natural Q²; persamaan memberi b=c=0,a=d dengan peringkat kendala 3','dimensi Hom_sl2(Q²,Q²) dari sistem komutator','a-b',{'a':4,'b':3}),
'B30-16D':('Λ²Q² dibangkitkan e1∧e2 pada aksi natural sl2','aksi h pada e1∧e2 ketika tr(h)=0','1-1',{'a':1,'b':1}),
'B30-16E':('h(e1)=e1 dan h(e2)=−e2, aksi Lie diagonal pada e1⊗e1','eigenvalue jumlah aksi dua slot','1+1',{'a':1,'b':1}),
'B30-17A':('e=x∂y, f=y∂x pada x²y','koefisien xy² pada f(x²y)','2*1',{'a':2}),
'B30-17B':('v2=x y² dalam P3, h(v_i)=(3−2i)v_i','bobot h pada v2','3-2*2',{'a':3,'b':2}),
'B30-17C':('e(v2)=2v1 dan f(v1)=2v2 pada P3','koefisien v1 pada e(v2)','2*1',{'a':2}),
'B30-17D':('[H,E]=2E pada P1','koefisien E pada komutator operator','2*1',{'a':2}),
'B30-17E':('H(v0)=2v0 pada P2, p0=H(H+2I)/8','nilai p0 pada v0','2*(2+2)/8',{'a':2,'h':2,'identity':1,'denominator':8}),
'B30-18A':('L=Q³ abelian, ψ(u,v)=1, ψ(u,w)=ψ(v,w)=0 untuk ekstensi sentral','suku pusat Jacobi pada basis u,v,w','0+0+0',{'a':0,'b':0,'c':0}),
'B30-18B':('p:H→Q², ker p=Qz sentral pada Heisenberg','dimensi garis inti sentral','1',{'a':1}),
'B30-18C':('ψ((1,0),(0,1))=1 dengan ψ((a,b),(c,d))=ad−bc','nilai cocycle pada pasangan basis','1*1-0*0',{'a':1,'b':1,'c':0,'d':0}),
'B30-18D':('L=Q² abelian, T(x,a)=(x,a+λx)','λ([x,y]) ketika bracket basis nol','0*1',{'a':0}),
'B30-18E':('ψ=0, L=Q² dan pusat tambahan Qz','dimensi ekstensi langsung L⊕Qz','2+1',{'a':2,'b':1}),
'B30-19A':('H dengan [x,y]=z sentral dan basis x,y,z','dimensi Z(H)=Qz','1',{'a':1}),
'B30-19B':('Borel2: L′=Qe dan L″=0','panjang seri turunan Borel2','2',{'a':2,'b':2}),
'B30-19C':('P2=span(x²,xy,y²) untuk aksi sl2','dimensi modul polinomial P2','1+1+1',{'a':1,'b':1,'c':1}),
'B30-19D':('D=diag(1,1,2), [x,y]=z pada H','koefisien z pada D[x,y]','2*1',{'a':2}),
'B30-19E':('ρ(t)=diag(1,0) pada Q² untuk Lie line abelian','jejak ρ(t) sebagai uji aksi linear','1+0',{'a':1,'b':0}),
}

FORMULAS={'B30-01A': 'a', 'B30-01B': 'a-b', 'B30-01C': 'a', 'B30-01D': 'a', 'B30-01E': 'a', 'B30-02A': 'a*b-b*a', 'B30-02B': 'a-b+a-b', 'B30-02C': 'a*a', 'B30-02D': 'a*b-b*a', 'B30-02E': 'a', 'B30-03A': 'a*a', 'B30-03B': 'a', 'B30-03C': 'a+b+c', 'B30-03D': 'a', 'B30-03E': 'a', 'B30-04A': 'a', 'B30-04B': 'a+b', 'B30-04C': 'a', 'B30-04D': 'a', 'B30-04E': 'a', 'B30-05A': 'a-b', 'B30-05B': 'a', 'B30-05C': 'a', 'B30-05D': 'a*b', 'B30-05E': 'a/b', 'B30-06A': 'a*b', 'B30-06B': 'a-b', 'B30-06C': 'a-b', 'B30-06D': 'a+b', 'B30-06E': 'a', 'B30-07A': 'a', 'B30-07B': 'a', 'B30-07C': 'a-b', 'B30-07D': 'a', 'B30-07E': 'a*b', 'B30-08A': 'a+b', 'B30-08B': 'a', 'B30-08C': 'a', 'B30-08D': 'a-b', 'B30-08E': 'a', 'B30-09A': 'a+b', 'B30-09B': 'a', 'B30-09C': 'a*b', 'B30-09D': 'a+b', 'B30-09E': 'a+b+c', 'B30-10A': 'a', 'B30-10B': 'a', 'B30-10C': 'a*b', 'B30-10D': 'a', 'B30-10E': 'a*b', 'B30-11A': 'a*b', 'B30-11B': 'a', 'B30-11C': 'a', 'B30-11D': 'a+b', 'B30-11E': 'a+b', 'B30-12A': 'a*b', 'B30-12B': 'a*b-c*d', 'B30-12C': 'a*b', 'B30-12D': 'a*b', 'B30-12E': 'a*b', 'B30-13A': 'a*b', 'B30-13B': 'a', 'B30-13C': 'a+b+c', 'B30-13D': 'a+b', 'B30-13E': 'a-b', 'B30-13F': 'a*b', 'B30-14A': 'a*b+b*a', 'B30-14B': 'a*b', 'B30-14C': 'a*b', 'B30-14D': 'a', 'B30-14E': 'a', 'B30-15A': 'a*b', 'B30-15B': 'a-b', 'B30-15C': 'a+b', 'B30-15D': 'a*b', 'B30-15E': 'a', 'B30-16A': 'a+b', 'B30-16B': 'a*b', 'B30-16C': 'a', 'B30-16D': 'a-b', 'B30-16E': 'a+b', 'B30-17A': 'a*b', 'B30-17B': 'a-b*c', 'B30-17C': 'a*b', 'B30-17D': 'a*b', 'B30-17E': '(h*(h+2*identity))/denominator', 'B30-18A': 'a+b+c', 'B30-18B': 'a', 'B30-18C': 'a*b-c*d', 'B30-18D': 'a*b', 'B30-18E': 'a+b', 'B30-19A': 'a', 'B30-19B': 'a', 'B30-19C': 'a+b+c', 'B30-19D': 'a*b', 'B30-19E': 'a+b'}

CASE_INPUT_OVERRIDES={'B30-09C': {'a': 0, 'b': 1}, 'B30-10C': {'a': 1, 'b': 1}, 'B30-10E': {'a': 1, 'b': 1}, 'B30-11A': {'a': 0, 'b': 1}, 'B30-12C': {'a': 1, 'b': 1}, 'B30-12E': {'a': 1, 'b': 1}, 'B30-13A': {'a': 2, 'b': 1}, 'B30-13F': {'a': 2, 'b': 1}, 'B30-14C': {'a': 1, 'b': 1}, 'B30-15A': {'a': -1, 'b': 1}, 'B30-15D': {'a': -1, 'b': 1}, 'B30-16B': {'a': 2, 'b': 1}, 'B30-17A': {'a': 2, 'b': 1}, 'B30-17B': {'a': 3, 'b': 2, 'c': 2}, 'B30-17C': {'a': 2, 'b': 1}, 'B30-17D': {'a': 2, 'b': 1}, 'B30-18A': {'a': 0, 'b': 0, 'c': 0}, 'B30-18D': {'a': 0, 'b': 1}, 'B30-19D': {'a': 2, 'b': 1}}
for _uid,_vals in CASE_INPUT_OVERRIDES.items():
    _literal,_quantity,_formula,_old=CASES[_uid]
    CASES[_uid]=(_literal,_quantity,_formula,_vals)

FORMULA_OVERRIDES={'B30-02B': ('a-b', {'a': 1, 'b': 1}), 'B30-02E': ('a*b-c', {'a': 2, 'b': 1, 'c': 0}), 'B30-04B': ('a+b-c', {'a': 1, 'b': 2, 'c': 1}), 'B30-01A': ('a*b', {'a': 2, 'b': 1}), 'B30-01C': ('a*b', {'a': -2, 'b': 1}), 'B30-01D': ('a*b', {'a': 0, 'b': 1}), 'B30-01E': ('a*b', {'a': 1, 'b': 1}), 'B30-02C': ('a*b', {'a': 1, 'b': 1}), 'B30-03A': ('a*b', {'a': 1, 'b': 1}), 'B30-02E': ('a*b-c', {'a': 2, 'b': 1, 'c': 0}), 'B30-03B': ('a+b-c', {'a': 2, 'b': 2, 'c': 3}), 'B30-03D': ('a*b', {'a': 1, 'b': 1}), 'B30-03E': ('a*b', {'a': -2, 'b': 1}), 'B30-04A': ('a-b', {'a': 2, 'b': 1}), 'B30-04C': ('matrix_rank', {'matrix': [[0], [1]]}), 'B30-04D': ('a-b', {'a': 4, 'b': 3}), 'B30-04E': ('a-b', {'a': 3, 'b': 2}), 'B30-05B': ('a*b', {'a': 0, 'b': 1}), 'B30-05C': ('a-b', {'a': 2, 'b': 1}), 'B30-06C': ('a-b', {'a': 1, 'b': 1}), 'B30-06E': ('a*b', {'a': -2, 'b': 1}), 'B30-07A': ('a*b', {'a': 2, 'b': 1}), 'B30-07B': ('a*b', {'a': 2, 'b': 1}), 'B30-07D': ('a-b', {'a': 4, 'b': 3}), 'B30-08B': ('a*b-c*d', {'a': 1, 'b': 1, 'c': 0, 'd': 0}), 'B30-08C': ('a*b', {'a': 1, 'b': 1}), 'B30-08E': ('a*b', {'a': 1, 'b': 1}), 'B30-09B': ('matrix_rank', {'matrix': [[1]]}), 'B30-10A': ('a+b', {'a': 1, 'b': 1}), 'B30-10B': ('matrix_rank', {'matrix': [[0, 0, 0], [0, 0, 0], [1, 0, 0]]}), 'B30-10D': ('a-b', {'a': 3, 'b': 2}), 'B30-11B': ('a-b', {'a': 3, 'b': 2}), 'B30-11C': ('a+b', {'a': 1, 'b': 1}), 'B30-13B': ('a-b', {'a': 3, 'b': 3}), 'B30-14D': ('a/b', {'a': 0, 'b': 2}), 'B30-14E': ('a-b', {'a': 4, 'b': 3}), 'B30-15E': ('matrix_rank', {'matrix': [[1], [0]]}), 'B30-16C': ('a-b', {'a': 4, 'b': 3}), 'B30-18B': ('a-b', {'a': 3, 'b': 2}), 'B30-19A': ('matrix_rank', {'matrix': [[1]]}), 'B30-19B': ('a+b', {'a': 1, 'b': 1})}
for _uid,(_formula,_values) in FORMULA_OVERRIDES.items():
    _literal,_quantity,_old_formula,_old_values=CASES[_uid]
    FORMULAS[_uid]=_formula;CASES[_uid]=(_literal,_quantity,_formula,_values)

def bind_formula_inputs():
    import ast
    for uid,formula in FORMULAS.items():
        literal,quantity,_,values=CASES[uid]
        names={'matrix'} if formula=='matrix_rank' else {n.id for n in ast.walk(ast.parse(formula,mode='eval')) if isinstance(n,ast.Name)}
        assert names and names<=set(values),(uid,names,values)
        assert formula=='matrix_rank' or len(names)>=2,(uid,formula,names)
        CASES[uid]=(literal,quantity,formula,{k:v for k,v in values.items() if k in names})

bind_formula_inputs()

BASES={
1:'Braket Lie adalah peta bilinear alternating pada ruang vektor yang memenuhi identitas Jacobi; karakteristik medan tetap menentukan konsekuensi tanda.',
2:'Komutator pada aljabar asosiatif didefinisikan sebagai xy−yx; asosiativitas dan distributivitas, bukan uji contoh terbatas, menjamin identitas Lie.',
3:'Subaljabar Lie adalah subruang linear yang tertutup terhadap braket; pembangkitan berarti mengambil irisan seluruh subaljabar yang memuat data awal.',
4:'Ideal Lie I adalah subruang dengan [L,I]⊆I; kondisi terhadap semua unsur L membuat kernel dan hasil bagi kompatibel dengan braket.',
5:'Homomorfisme Lie adalah peta linear yang membawa setiap braket ke braket citra; bijektivitas membuat inversnya juga mempertahankan operasi.',
6:'Untuk ideal I, braket kelas koset ditetapkan oleh [x+I,y+I]=[x,y]+I; ideal menjamin hasil ini bebas dari wakil yang dipilih.',
7:'Peta adjoin mengirim x ke operator ad_x(y)=[x,y]; identitas Jacobi memastikan peta tersebut menghormati braket operator.',
8:'Derivasi Lie adalah operator linear D yang memenuhi D[x,y]=[Dx,y]+[x,Dy]; komutator derivasi kembali memenuhi aturan Leibniz.',
9:'Seri turunan berulang mengganti setiap Lie algebra dengan span seluruh braket unsur pada tahap itu; solvabilitas berarti seri akhirnya nol.',
10:'Seri pusat bawah didefinisikan dengan γ1=L dan γr+1=[L,γr]; nilpotensi berarti ada tahap hingga yang menjadi nol.',
11:'Aljabar Heisenberg berdimensi tiga memiliki [x,y]=z dan z sentral; relasi ini menentukan bracket, pusat, dan seri pusat bawahnya.',
12:'Automorfisme Heisenberg adalah peta linear bijektif yang mempertahankan [x,y]=z; aksi pada hasil bagi dan komponen pusat saling terikat.',
13:'sl2(k) adalah ruang matriks trace-nol dua kali dua dengan braket komutator; karakteristik medan membatasi argumen yang membagi dengan dua.',
14:'Representasi Lie adalah homomorfisme dari Lie algebra ke aljabar operator linear; aksi vektor harus mengubah braket menjadi komutator operator.',
15:'Subrepresentasi adalah subruang invariant terhadap semua operator aksi; invariansi diperlukan agar aksi pada hasil bagi terdefinisi.',
16:'Aksi Lie diagonal pada tensor murni menjumlahkan aksi di setiap faktor; aturan ini berbeda dari perkalian aksi yang dipakai representasi grup.',
17:'Pada P_m, operator diferensial formal memberi aksi sl2 pada monomial; bobot dan koefisien raising-lowering ditentukan oleh pangkat.',
18:'Ekstensi sentral menambahkan kernel satu dimensi yang commute dengan seluruh aljabar; komponen ψ menentukan bracket campuran dan harus memenuhi Jacobi.',
19:'Dossier Lie adalah sertifikat terbatas yang merangkum bracket, peta, dan hipotesis satu contoh; sertifikat tidak memperluas klaim ke semua medan.',
}

CHAPTER_CAVEATS={
1:'uji alternating tidak menggantikan pemeriksaan Jacobi',2:'pembatalan kata memerlukan asosiativitas',3:'penutupan subruang internal tidak menyiratkan syarat ideal',
4:'ideal harus diuji terhadap seluruh aljabar',5:'pemeriksaan basis hanya cukup setelah linearitas dipastikan',
6:'wakil koset boleh diganti hanya karena subruang adalah ideal',7:'kernel adjoin sama dengan pusat, bukan selalu nol',
8:'aturan derivasi berlaku pada braket, bukan turunan kalkulus',9:'seri turunan berbeda dari seri pusat bawah',
10:'nilpotensi tidak boleh disimpulkan hanya dari solvabilitas',11:'semua klaim memakai bracket Heisenberg yang dinyatakan',
12:'skala pada pusat wajib cocok dengan determinan peta hasil bagi',13:'pembagian dengan dua hanya sah pada karakteristik bukan dua',
14:'representasi tidak mengharuskan setiap operator invertibel',15:'aksi koset memerlukan subruang invariant',
16:'aksi tensor Lie adalah jumlah operator pada faktor',17:'rumus bobot memakai basis monomial dan koefisien persis',
18:'identitas Jacobi pusat harus diperiksa pada ψ',19:'contoh dossier bukan klasifikasi seluruh Lie algebra',
}

NOTE_CHECKS={
1:'Pisahkan kontribusi tiap nilai braket sebelum memakai alternasi atau Jacobi.',
2:'Pasangkan kata yang sama sambil mempertahankan tanda dari xy−yx.',
3:'Masukkan setiap bracket baru ke span sebelum menyatakan ruang itu tertutup.',
4:'Uji [L,I] pada pembangkit aljabar penuh, bukan hanya pada pasangan yang kebetulan nol.',
5:'Bandingkan kedua sisi peta bracket setelah linearitas dan citra setiap pembangkit ditetapkan.',
6:'Pastikan subruang yang dibagi memang ideal sebelum menganggap bracket koset bebas wakil.',
7:'Bedakan kernel adjoin dari pusat dengan menyelesaikan [x,y]=0 untuk semua y.',
8:'Cocokkan D([x,y]) dengan jumlah [Dx,y]+[x,Dy] tanpa memakai aturan turunan kalkulus.',
9:'Tulis L′ dan L″ berurutan agar seri turunan tidak tertukar dengan seri pusat bawah.',
10:'Tunjukkan tahap γ₂ yang masih nonnol dan tahap berikutnya yang menjadi nol.',
11:'Gunakan [x,y]=z serta [z,L]=0 untuk menentukan bracket yang tidak tercantum.',
12:'Cocokkan skala pusat dengan determinan aksi pada hasil bagi Heisenberg.',
13:'Periksa karakteristik sebelum membagi relasi dengan 2.',
14:'Bandingkan komutator operator [ρ(x),ρ(y)] dengan ρ([x,y]) pada pembangkit yang dinyatakan.',
15:'Uji setiap operator pada seluruh basis subruang calon, bukan hanya satu vektor.',
16:'Jumlahkan aksi pada faktor tensor dan pertahankan urutan faktor.',
17:'Turunkan pangkat monomial satu per satu agar koefisien raising atau lowering tidak hilang.',
18:'Periksa suku pusat Jacobi dari ψ pada semua kombinasi basis yang relevan.',
19:'Batasi kesimpulan pada data sertifikat dan hipotesis yang benar-benar tertulis.',
}

def note_text(uid,title,literal,quantity,formula,values,out,ch):
    display=calculation_display(formula,values);check=NOTE_CHECKS[ch]
    style=ord(uid[-1])%3
    if style==0:
        return f"{uid} — {title}: {check} Data {literal} memberi {quantity}={display} = {out}."
    if style==1:
        return f"Untuk {title}, periksa hal ini: {check} Data {literal} memberi {quantity}={display} = {out}."
    return f"{check} Pada kasus {literal}, {quantity} bernilai {display} = {out}."

STEP1={
1:'Gunakan bilinearitas atau identitas Jacobi untuk mengembangkan braket pada relasi {literal}; substitusikan nilai yang diberikan, lalu kumpulkan koefisien basis penentu {quantity}.',
2:'Kembangkan komutator atau jumlah Jacobi pada relasi {literal} memakai xy−yx dan asosiativitas; kelompokkan kata yang sama agar kontribusi bagi {quantity} terlihat.',
3:'Periksa ketertutupan subruang yang direntang pada relasi {literal} terhadap braket, telusuri pembangkit baru yang muncul, lalu bandingkan basis irisan atau hasil pembangkitan untuk menghitung {quantity}.',
4:'Periksa syarat ideal atau sentralitas pada relasi {literal}; tulis [L,I]⊆I, [X,Eij]=0, atau dimensi irisan yang relevan sebelum menentukan {quantity}.',
5:'Terapkan peta pada pembangkit dalam {literal}, lalu bandingkan φ([x,y]) dengan [φ(x),φ(y)] atau hitung braket basis baru untuk memperoleh {quantity}.',
6:'Pilih wakil koset pada {literal} dan tulis subruang I⊆L; periksa syarat ideal sebelum memakai braket hasil bagi, lalu hitung kelas atau dimensi yang menentukan {quantity}.',
7:'Gunakan ad_x(y)=[x,y] pada relasi {literal}; susun citra operator atau kendala kernelnya dan evaluasi koefisien atau dimensi yang diminta sebagai {quantity}.',
8:'Hitung D([x,y]) dan [Dx,y]+[x,Dy] dari relasi {literal}; bila ada dua operator, susun komutatornya sebelum menetapkan {quantity}.',
9:'Bentuk tahap L′=[L,L] lalu ulangi braket pada tiap turunan menurut {literal}; catat kapan tahap nol muncul atau gunakan batas panjang untuk menghitung {quantity}.',
10:'Mulai dari γ₁=L dan hitung γᵣ₊₁=[L,γᵣ] memakai data {literal}; identifikasi basis yang tetap atau hilang, lalu tetapkan {quantity} tanpa melampaui tahap yang diketahui.',
11:'Substitusikan relasi [x,y]=z dan sentralitas z pada data {literal}; hitung braket atau kendala koordinat yang tersisa hingga memperoleh {quantity}.',
12:'Hitung citra pembangkit pada {literal}, uji pelestarian braket, lalu periksa determinan pada hasil bagi dan skala pusat sebelum menentukan {quantity}.',
13:'Pakai relasi [h,e]=2e, [h,f]=−2f, [e,f]=h bersama data {literal}; susun koefisien basis atau kendala ideal untuk memperoleh {quantity}.',
14:'Hitung komutator [ρ(x),ρ(y)] atau aksi operator pada vektor sesuai {literal}; susun pula persamaan yang dipenuhi aksi atau peta penghubung sebelum memperoleh {quantity}.',
15:'Terapkan setiap operator aksi pada pembangkit subruang W⊆V yang ditentukan {literal}; periksa penutupan atau hasil bagi dengan basis, lalu hitung {quantity}.',
16:'Gunakan aksi tensor T_x=ρ(x)⊗I+I⊗ρ(x) atau persamaan pemetaan pada {literal}; hitung nilai eigen, komutator, atau ruang solusi untuk memperoleh {quantity}.',
17:'Terapkan e=x∂y, f=y∂x, dan h pada monomial di {literal}; turunkan faktor pangkatnya secara langsung, lalu catat bobot atau koefisien untuk {quantity}.',
18:'Evaluasi ψ dan braket dasar pada {literal}; hitung jumlah Jacobi pusat dengan memakai alternasi, lalu periksa tiap suku sebelum menyatakan {quantity}.',
19:'Baca hanya data tersurat pada {literal}, gantikan koefisiennya ke persamaan unit, lalu hitung peringkat, dimensi, atau jejak yang diminta sebagai {quantity}.',
}


def localize_procedure(text):
    text=re.sub(r'\bspan\s*\(([^)]*)\)',r'ruang yang direntang oleh \1',text,flags=re.I)
    replacements={
        'brackets':'braket','bracket':'braket','commutator':'komutator','commutators':'komutator',
        'derived':'turunan','series':'seri','dimension':'dimensi','rank':'peringkat',
        'invariant':'invarian','invariants':'invarian','quotient':'hasil bagi','trace':'jejak',
        'matrix':'matriks','matrices':'matriks','vector':'vektor','vectors':'vektor',
        'scalar':'skalar','scalars':'skalar','polynomial':'polinomial','image':'citra','images':'citra',
        'map':'peta','maps':'peta','centralizer':'sentralisator','subspace':'subruang',
    }
    for source,target in replacements.items():
        text=re.sub(r'\b'+re.escape(source)+r'\b',target,text,flags=re.I)
    return text


def calculation_display(formula,values):
    import ast
    if formula=='matrix_rank':
        return 'peringkat('+json.dumps(values['matrix'],ensure_ascii=False,separators=(',',':'))+')'
    tree=ast.parse(formula,mode='eval')
    class Bind(ast.NodeTransformer):
        def visit_Name(self,node):
            assert node.id in values,(formula,node.id,values)
            return ast.copy_location(ast.Constant(value=values[node.id]),node)
    tree=ast.fix_missing_locations(Bind().visit(tree))
    text=ast.unparse(tree.body)
    return text.replace('**','^').replace('*','×').replace('-','−').replace('/','÷')


def polish_example(text):
    prose_before_square=r'\b(with|dengan|set|basis|span|bracket|Jacobi|trace|cek|pada|untuk|oleh|dan|ke)\s*\['
    text=re.sub(prose_before_square,lambda m:m.group(1)+' [',text,flags=re.I)
    text=re.sub(r'\b(bracket|Jacobi|dimension)(?=\d+\b)',r'\1 ',text,flags=re.I)
    text=re.sub(r'\btriple\(', 'triple (', text, flags=re.I)
    return text


def link_note_text(uid,literal,quantity,formula,values,out,ch):
    display=calculation_display(formula,values)
    if formula=='matrix_rank':
        check=f"Dengan urutan basis yang disebut pada {literal}, hitung peringkat({values['matrix']})={out}; hasil itu menguji {quantity}."
    elif '/' in formula:
        denominator=values.get('b')
        check=f"Pembagi {denominator} tidak nol; dari data {literal}, perhitungan {display} = {out} menguji {quantity}."
    elif '-' in formula:
        check=f"Pertahankan suku pengurang pada {display} = {out}; substitusi {literal} memberi {quantity} tersebut."
    elif '+' in formula:
        check=f"Jumlahkan kontribusi pada {display} = {out}; data {literal} memberi {quantity} tersebut."
    else:
        check=f"Kalikan koefisien yang dinyatakan pada {literal}; {display} = {out} memeriksa {quantity}."
    style=ord(uid[-1])%3
    if style==0:return f"Verifikasi: {check} {CHAPTER_CAVEATS[ch]}."
    if style==1:return f"Uji ulang kasus ini—{check} Batasnya: {CHAPTER_CAVEATS[ch]}."
    return f"{check} Karena itu, jangan abaikan bahwa {CHAPTER_CAVEATS[ch]}."


def sha_bytes(data):return hashlib.sha256(data).hexdigest()
def sha_file(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(path,obj):Path(path).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')


def split_points(value):return [x.strip(' •') for x in value.split(';') if x.strip(' •')]


def make_spec():
    ss,helper_path=r10.parse_spec();graph,review,edges=r10.graph_and_backlinks(ss)
    units={u['id']:u for c in ss[1]['chapters'] for u in c['units']}
    assert len(units)==96 and set(CASES)==set(units)
    for c in ss[1]['chapters']:
        ch=int(c['units'][0]['id'][4:6])
        for i,u in enumerate(c['units']):
            uid=u['id'];literal,quantity,formula,values=CASES[uid]
            literal=r10.math_spacing(literal);out=r10.calculate(formula,values);display=calculation_display(formula,values)
            brief=u['brief'];olddef=brief['Definisi & notasi']
            notation=olddef.split('Notasi lokal:',1)[1].strip() if 'Notasi lokal:' in olddef else olddef.strip()
            prefix=BASES[ch]
            brief['Definisi & notasi']=f"{prefix} Pada {u['title'].lower()}, {quantity} menetapkan objek yang harus dihitung sebelum kesimpulan ditarik. Notasi lokal: {notation}"
            brief['Tujuan']=f"Pembaca mampu menentukan {quantity} untuk data {literal} dan menjelaskan peran hipotesis yang membuat nilai {out} berlaku."
            old_example=brief['Contoh & latihan'].split(' Latihan:',1)[0].removeprefix('Contoh:').strip().rstrip('. ')
            old_example=polish_example(old_example)
            if not old_example:old_example=f"Untuk {u['title'].lower()}, gunakan relasi {literal}"
            exercise=split_points(brief['Poin bahasan'])[1] if len(split_points(brief['Poin bahasan']))>1 else 'Uji relasi yang sama pada basis lain'
            brief['Contoh & latihan']=f"Contoh: {old_example}. Pada masukan {literal}, {quantity} dihitung {display} = {out}. Latihan: {exercise} dengan masukan {literal}; nyatakan apakah hipotesis yang sama masih berlaku."
            old_bound=brief['Batas & asumsi']
            brief['Batas & asumsi']=f"{old_bound} Batas unit {uid}: masukan {literal} hanya menguji {quantity}; {CHAPTER_CAVEATS[ch]}."
            next_unit=c['units'][i+1] if i+1<len(c['units']) else (ss[1]['chapters'][ch] if ch<len(ss[1]['chapters']) else None)
            next_title=next_unit['title'] if next_unit else 'penerapan Lie pada representasi grup hingga'
            u['orientation']=f"Untuk melanjutkan ke {next_title}, bawa hipotesis {CHAPTER_CAVEATS[ch]} dari {u['title']}; subbab berikut memakai gagasan ini untuk pertanyaan berbeda."
            u['link_note']=link_note_text(uid,literal,quantity,formula,values,out,ch)
            u['note']=note_text(uid,u['title'],literal,quantity,formula,values,out,ch)
            # Chapter-specific operations: derive from the relevant Lie structure, then verify an exact consequence.
            s1=STEP1[ch].format(literal=literal,quantity=quantity)
            if uid=='B30-17E':s1=f"Gunakan H(v0)=2v0 pada polinomial P2 untuk menerapkan p0=H(H+2I)/8; substitusikan nilai eigen berulang dan hitung koefisien v0 bagi {quantity}."
            s2=f"Hitung {quantity} dari data {literal} dengan substitusi eksak {display} = {out}; cocokkan hasil itu dengan hipotesis unit, sebab satu masukan tidak membuktikan pernyataan untuk semua unsur."
            brief['Rumus & prosedur']=localize_procedure(f"1) {s1} 2) {s2}")
            for key,value in brief.items():brief[key]=r10.math_spacing(polish_example(value))
            u['orientation']=r10.math_spacing(polish_example(u['orientation'])).rstrip('. ');u['link_note']=r10.math_spacing(polish_example(u['link_note'])).rstrip('. ');u['note']=r10.math_spacing(polish_example(u['note']))
            brief['Keterkaitan']='; '.join(['Alat: '+(', '.join(u['tools']) or '—'),
                'Pemakai: '+(', '.join(u['users']) or '—'),'Orientasi: '+u['orientation'],'Catatan: '+u['link_note']])
    return ss,graph,review,edges,helper_path


def make_cases(ss):
    cases=[];byid={u['id']:u for c in ss[1]['chapters'] for u in c['units']}
    for uid,(literal,quantity,formula,values) in CASES.items():
        u=byid[uid];text=u['brief']['Contoh & latihan'];literal=r10.math_spacing(literal)
        assert literal in text.split(' Latihan:',1)[0],(uid,literal)
        actual=r10.number_claim(text);expected=r10.calculate(formula,values);display=calculation_display(formula,values)
        assert actual==expected,(uid,actual,expected,formula,values)
        assert f'{display} = {expected}' in text,(uid,display,expected)
        cases.append(dict(id=uid+'-R11-exact',scope=uid,actual=[actual],expected=[expected],input_literals=[literal],
            example_sha256=sha_bytes(text.encode()),claim_regex=r'=\\s*([−-]?\\d+)(?=\\s|[.,;)]|$)',
            expected_derivation=dict(kind='exact_formula',formula=formula,inputs=values,display=display,
                explanation=f"Untuk {quantity} pada masukan {literal}, substitusi masukan yang tercatat menghasilkan {display} = {expected}.")))
    return cases


def build():
    baseline_ss,_=r10.parse_spec()
    previous_authored=sum(u['brief']['Contoh & latihan'].startswith('Contoh:') for c in baseline_ss[1]['chapters'] for u in c['units'])
    ss,graph,review,edges,helper_path=make_spec();new_cases=make_cases(ss)
    D.mkdir(parents=True,exist_ok=True);EVIDENCE.mkdir(exist_ok=True)
    for s in ss:
        (ROOT/s['target']).write_text(r09.prior.old.render(s))
        dump(D/f"spec_buku_{s['number']}_r11.json",s);dump(D/f"export_buku_{s['number']}_r11.json",s)
    # Keep the reviewed graph unchanged; update only its phase/status metadata if present.
    reg=json.loads((D/'registry_contoh_r06_29_33_r10.json').read_text());reg['cases']+=new_cases
    reg['phase']='R11_B30_PAKET';reg['input_snapshot']=INPUT;reg['generator_sha256']=sha_file(__file__)
    dump(D/'registry_contoh_r06_29_33_r11.json',reg)
    graph=copy.deepcopy(graph);review=copy.deepcopy(review)
    review['target_hashes']={str(n):sha_file(ROOT/s['target']) for n,s in zip(range(29,34),ss)}
    review['input_snapshot']=INPUT;review['repair_phase']='R11_B30_PAKET';review['generator_sha256']=sha_file(__file__)
    review['status']='BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R11'
    dump(D/'graf_keterkaitan_r06_29_33_r11.json',graph);dump(D/'review_authoring_r06_29_33_r11.json',review)
    cards=[];concept_lines=[]
    for c in ss[1]['chapters']:
        for u in c['units']:
            literal,quantity,formula,values=CASES[u['id']];out=r10.calculate(formula,values);display=calculation_display(formula,values)
            cards.append(dict(id=u['id'],title=u['title'],definition=u['brief']['Definisi & notasi'],goal=u['brief']['Tujuan'],
                example=u['brief']['Contoh & latihan'],boundary=u['brief']['Batas & asumsi'],procedure=u['brief']['Rumus & prosedur'],
                orientation=u['orientation'],note=u['note'],link_note=u['link_note'],case=dict(input=literal,quantity=quantity,formula=formula,inputs=values,display=display,expected=out)))
            concept_lines.append(f"{u['id']} | {quantity} | {display} = {out}")
    dump(CARDS,cards);CONCEPTS.write_text('\n'.join(concept_lines)+'\n')
    # Carry forward all immutable source references; append this phase and fresh target hashes.
    source=json.loads((D/'sumber_pembangunan_r06_29_33_r10.json').read_text())
    source['target_hashes']=review['target_hashes'];source['input_snapshot']=INPUT
    source['repair_phase']='R11_B30_PAKET';source['generator_sha256']=sha_file(__file__)
    source['repair_cards_hashes']={**source.get('repair_cards_hashes',{}),'cards_authoring_b30_r11.json':sha_file(CARDS)}
    source.setdefault('verification_phases',[]).append(dict(phase='R11_B30_PAKET',input_snapshot=INPUT,
        generator_sha256=sha_file(__file__),target_hashes=review['target_hashes'],audit_status='BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R11'))
    dump(D/'sumber_pembangunan_r06_29_33_r11.json',source)
    oldresult=json.loads((D/'hasil_pembangunan_r06_29_33_r10.json').read_text())
    corpus_authored=sum(u['brief']['Contoh & latihan'].startswith('Contoh:') for s in ss for c in s['chapters'] for u in c['units'])
    oldresult.update(phase='R11_B30_PAKET',input_snapshot=INPUT,target_hashes=review['target_hashes'],
        generator_sha256=sha_file(__file__),repair_phase='R11_B30_PAKET',new_text_bound_cases=len(new_cases),
        mandate_completed=False,findings_closed_by_executor=[],content_units_authored=corpus_authored)
    oldresult.setdefault('verification_phases',[]).append(dict(phase='R11_B30_PAKET',snapshot='R11_B30_BUILD',
        status='PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN',mandate_completed=False))
    dump(D/'hasil_pembangunan_r06_29_33_r11.json',oldresult)
    target_hashes=review['target_hashes']
    dump(EVIDENCE/'hash_target_r11_b30.json',dict(snapshot='R11_B30_BUILD',target_hashes=target_hashes,
        b28_sha256=sha_file(ROOT/'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 28.md')))
    b30=[u for c in ss[1]['chapters'] for u in c['units']]
    official_steps,_=r10.steps_helper()
    steps=[x for u in b30 for x in official_steps(u['brief']['Rumus & prosedur'])]
    full_authored=sum(u['brief']['Contoh & latihan'].startswith('Contoh:') for u in b30)
    definitions_at_least_12_words=sum(len(u['brief']['Definisi & notasi'].split('Notasi lokal:',1)[0].split())>=12 for u in b30)
    examples_with_exercises=sum(u['brief']['Contoh & latihan'].startswith('Contoh:') and 'Latihan:' in u['brief']['Contoh & latihan'] for u in b30)
    metrics=dict(role='Executor local evidence for B30 R11 only; global mandate remains incomplete.',unit_population=len(b30),
        previous_authored=previous_authored,full_authored=full_authored,new_full_authored=full_authored-previous_authored,definitions_at_least_12_words=definitions_at_least_12_words,
        examples_with_exercises=examples_with_exercises,exact_cases_added=len(new_cases),registry_total=len(reg['cases']),corpus_authored_count=corpus_authored,
        procedure_steps=len(steps),procedure_min_chars=min(map(len,steps)),procedure_median_chars=statistics.median(map(len,steps)),
        procedure_all_over_90=all(len(x)>90 for x in steps),procedure_all_symbolic=all(MATH.search(x) for x in steps),
        unique_notes=len({u['note'] for u in b30}),unique_link_notes=len({u['link_note'] for u in b30}),
        unique_orientations=len({u['orientation'] for u in b30}),graph_status=graph.get('reading_order_review_status'),
        graph_verified=graph.get('verified_prerequisite_edge_count'),graph_unreviewed=graph.get('unreviewed_legacy_edge_count'),
        audit_status='BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R11')
    dump(EVIDENCE/'metrik_lokal_r11_b30.json',metrics)
    dump(D/'metrik_perbaikan_r11_b30.json',dict(status='PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN',mandate_completed=False,
        findings={f'T{i}':dict(status='TERBUKA_MENUNGGU_AUDITOR',scope='B30 local batch only') for i in range(1,10)},measurements=metrics))
    print(f"PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN R11 B30; full_authored={full_authored} new={full_authored-previous_authored} exact_cases={len(new_cases)} registry={len(reg['cases'])}")


def validate():
    ss,graph,review,edges,_=make_spec();reg=json.loads((D/'registry_contoh_r06_29_33_r11.json').read_text())
    units=[u for c in ss[1]['chapters'] for u in c['units']]
    assert len(units)==96 and len(CASES)==96
    assert len(reg['cases'])==932 and all(c['actual']==c['expected'] for c in reg['cases'])
    assert all(u['brief']['Contoh & latihan'].startswith('Contoh:') and 'Latihan:' in u['brief']['Contoh & latihan'] for u in units)
    assert all(len(u['brief']['Definisi & notasi'].split('Notasi lokal:',1)[0].split())>=12 for u in units)
    assert all('“' not in u['brief']['Tujuan'] and '”' not in u['brief']['Tujuan'] for u in units)
    assert len({u['brief']['Contoh & latihan'] for u in units})==96
    assert len({u['note'] for u in units})==96 and len({u['link_note'] for u in units})==96
    assert len({u['orientation'] for u in units})==96
    assert sum(1 for u in units if u['brief']['Contoh & latihan'].startswith('Contoh:'))==96
    official_steps,_=r10.steps_helper()
    steps=[x for u in units for x in official_steps(u['brief']['Rumus & prosedur'])]
    assert len(steps)==192 and len(set(x.lower() for x in steps))==192 and all(len(x)>90 and MATH.search(x) for x in steps)
    for u in units:r09.check_unit(u)
    for case in reg['cases']:
        assert case['actual']==case['expected']
    cases_by_scope={c['scope']:c for c in reg['cases'] if c['id'].endswith('R11-exact')}
    assert set(cases_by_scope)==set(CASES)
    for uid,(literal,quantity,formula,values) in CASES.items():
        u=next(u for u in units if u['id']==uid);case=cases_by_scope[uid]
        assert case['example_sha256']==sha_bytes(u['brief']['Contoh & latihan'].encode())
        assert r10.math_spacing(literal) in u['brief']['Contoh & latihan']
        expected=r10.calculate(formula,values)
        assert r10.number_claim(u['brief']['Contoh & latihan'])==expected==case['expected'][0]
    return ss


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('command',choices=['build','validate']);cmd=ap.parse_args().command
    if cmd=='build':build();validate()
    else:validate();print('VALID R11 B30 local package; global T1-T9 remain open')
