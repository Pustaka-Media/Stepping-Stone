"""Pemeriksaan lokal ronde17–18: struktur, angka terpilih, mutant dan batas penulisan."""
from copy import deepcopy
from fractions import Fraction as F
import itertools
import json
import math
import re
import bangun_r04 as b

fixtures=[]
def serial(v):
    if isinstance(v,F):return str(v)
    if isinstance(v,(tuple,list)):return [serial(x) for x in v]
    if isinstance(v,set):return sorted(serial(x) for x in v)
    return v

def eq(ref,name,actual,expected):
    actual,expected=serial(actual),serial(expected)
    assert actual==expected,(ref,name,actual,expected)
    fixtures.append({'unit':ref,'klaim':name,'metode':'Aritmetika exact / enumerasi finite; bukan bukti universal','aktual':actual,'acuan':expected})

def M(a,b,c,d):return tuple(F(x) for x in [a,b,c,d])
def add(A,B):return tuple(x+y for x,y in zip(A,B))
def neg(A):return tuple(-x for x in A)
def mul(A,B):
    a,c,e,g=A;b,d,f,h=B
    return (a*b+c*f,a*d+c*h,e*b+g*f,e*d+g*h)
def det(A):a,c,e,g=A;return a*g-c*e
I=M(1,0,0,1);O=M(0,0,0,0);E11=M(1,0,0,0);E12=M(0,1,0,0);E21=M(0,0,1,0);E22=M(0,0,0,1)

def inv(A):
    a,c,e,g=A;d=det(A);assert d
    return tuple(x/d for x in (g,-c,-e,a))
def units(n):return [x for x in range(n) if math.gcd(x,n)==1]
def idem(n):return [x for x in range(n) if x*x%n==x]
def nils(n):return [x for x in range(n) if any(pow(x,j,n)==0 for j in range(1,n+1))]
def pmul(f,g,mod=None):
    a=[F(0)]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):a[i+j]+=x*y
    if mod:a=[int(x)%mod for x in a]
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def padd(f,g):return [(f[i] if i<len(f) else 0)+(g[i] if i<len(g) else 0) for i in range(max(len(f),len(g)))]
def prem(f,g):
    f=[F(x) for x in f];g=[F(x) for x in g]
    while len(f)>1 and f[-1]==0:f.pop()
    while len(f)>=len(g) and any(f):
        k=len(f)-len(g);c=f[-1]/g[-1]
        for j,a in enumerate(g):f[k+j]-=c*a
        while len(f)>1 and f[-1]==0:f.pop()
    return f

def peval(f,x,mod=None):
    r=sum(c*x**i for i,c in enumerate(f));return r%mod if mod else r

def numbers():
    eq('B17-02A','pembatalan kali tidak sah Z6',(2*1%6,2*4%6),(2,2))
    eq('B17-02E','orde aditif2,3 dalam Z6',[next(j for j in range(1,7) if j*x%6==0) for x in [2,3]],[3,2])
    eq('B17-03D','ekspansi matriks',mul(add(I,E12),add(I,E21)),M(2,1,1,1))
    eq('B17-03E','kuadrat jumlah units silang',mul(add(E12,E21),add(E12,E21)),I)
    eq('B17-03E','dua silang bukan2ab',add(mul(E12,E21),mul(E21,E12))!=add(E11,E11),True)
    eq('B17-04D','satuan subring sudut',mul(E11,M(3,0,0,0)),M(3,0,0,0))
    eq('B17-05A','dua inverse berbeda Z12',(5*5%12,(5+7)%12),(1,0))
    u=M(1,1,0,1)
    eq('B17-05C','dua sisi solusi matriks',(mul(inv(u),E21),mul(E21,inv(u))),(M(-1,0,1,0),M(0,0,1,-1)))
    eq('B17-05D','invers satu sisi sample Z8',3*3%8,1)
    eq('B17-06A','pasangan nol-pembagi',(3*4%12,mul(E11,E22)),(0,O))
    eq('B17-06E','saksi singular dua sisi',(mul(E11,E22),mul(E22,E11)),(O,O))
    eq('B17-07A','indeks nilpotensi2 Z8',[pow(2,j,8) for j in [1,2,3]],[2,4,0])
    eq('B17-07B','inverse geometric finite Z8',((1-2)*(1+2+4))%8,1)
    eq('B17-07C','idempoten Z12',idem(12),[0,1,4,9])
    eq('B17-07D','idempoten komplementer Z12',((4+9)%12,4*9%12),(1,0))
    eq('B17-07E','tiga sifat Z12',(5 in units(12),6 in nils(12),4 in idem(12),0 in nils(12) and 0 in idem(12)),(True,True,True,True))
    eq('B17-08C','periode I2 mod5',[k for k in range(-10,11) if k%5==0],[-10,-5,0,5,10])
    eq('B17-08D','karakteristik Z4xZ6',next(k for k in range(1,25) if k%4==k%6==0),12)
    eq('B17-09B','product dua wakil Z10',(3*4%10,13*14%10),(2,2))
    eq('B17-09D','unit Z10',units(10),[1,3,7,9])
    eq('B17-09D','invers3 dan7 Z10',(3*7%10,7*3%10),(1,1))
    eq('B17-09E','unit3 Z8',3*3%8,1)
    eq('B17-09F','unit Z18',units(18),[1,5,7,11,13,17])
    eq('B17-09F','nilpoten Z18',nils(18),[0,6,12])
    eq('B17-09F','idempoten Z18',idem(18),[0,1,9,10])
    eq('B17-10B','matrix units triple',(mul(E12,E21),mul(E21,E12),mul(E12,E12)),(E11,E22,O))
    eq('B17-10C','selisih product trace nol nonzero',(add(mul(E12,E21),neg(mul(E21,E12))),sum(add(mul(E12,E21),neg(mul(E21,E12)))[i] for i in [0,3])),(M(1,0,0,-1),F(0)))
    eq('B17-10D','dua determinant',(det(M(2,1,1,1)),det(M(1,2,2,4))),(F(1),F(0)))
    eq('B17-10D','dua product inverse matriks',(mul(M(2,1,1,1),inv(M(2,1,1,1))),mul(inv(M(2,1,1,1)),M(2,1,1,1))),(I,I))
    eq('B17-11A','product segitiga sample',mul(M(1,2,0,3),M(4,5,0,6)),M(4,17,0,18))
    eq('B17-11B','diagonal tak sentral',(mul(M(1,0,0,2),E12),mul(E12,M(1,0,0,2))),(E12,M(0,2,0,0)))
    A=M(2,3,0,5);B=M(F(1,2),F(-3,10),0,F(1,5))
    eq('B17-11C','inverse segitiga dua sisi',(mul(A,B),mul(B,A)),(I,I))
    eq('B17-11D','produk subring segitiga ketat',mul(M(0,3,0,0),M(0,7,0,0)),O)
    eq('B17-11E','trace product keluar',sum(mul(E12,E21)[i] for i in [0,3]),F(1))
    eq('B17-12D','ukuran diagonal dan product Z3',(len({(x,x) for x in range(3)}),len(list(itertools.product(range(3),repeat=2)))),(3,9))
    eq('B17-13A','product fungsi dua titik',[x*y for x,y in zip([1,2],[3,4])],[3,8])
    eq('B17-13D','indikator intersection',[int(x in {'p','q'})*int(x in {'q','r'}) for x in ['p','q','r']],[0,1,0])
    eq('B17-13E','komposisi gagal distribusi',(2**2,1**2+1**2),(4,2))
    eq('B17-14A','nonzero formal tetapi fungsi nol F2',[peval([0,1,1],x,2) for x in [0,1]],[0,0])
    eq('B17-14B','jumlah beda panjang',padd([1,0,0,2],[0,3,0,-2]),[1,3,0,0])
    eq('B17-14C','konvolusi Z',pmul([1,2],[3,0,1]),[F(3),F(6),F(1),F(2)])
    eq('B17-14C','konvolusi F3',pmul([1,2],[3,0,1],3),[0,0,1,2])
    eq('B17-14D','koefisien triple x2',pmul(pmul([1,1],[1,2]),[1,3])[2],F(11))
    eq('B17-14E','derajat jatuh mod4',pmul([1,2],[1,2],4),[1])
    eq('B17-14F','fungsi x3 dan x F2',[[peval(f,x,2) for x in [0,1]] for f in [[0,0,0,1],[0,1]]],[[0,1],[0,1]])
    eq('B17-15C','product Zsqrt2',(1*3+2*1*(-2),1*(-2)+1*3),(-1,1))
    eq('B17-15C','inverse1+sqrt2',(1*(-1)+2*1*1,1*1+1*(-1)),(1,0))
    # Exhaustive matrix generator closure over finite field models; not proof over Q.
    for i,j,k,l in itertools.product(range(2),repeat=4):
        def e(a,c):return tuple(F(int((r,s)==(a,c))) for r in range(2) for s in range(2))
        eq('B17-16D','formula matrix units '+str((i,j,k,l)),mul(e(i,j),e(k,l)),e(i,l) if j==k else O)
    # Universal centralizer formula coefficient comparison checked on a finite grid.
    grid=[M(*x) for x in itertools.product([-1,0,1],repeat=4)]
    eq('B17-17B','center equality on finite grid',all((mul(A,E11)==mul(E11,A) and mul(A,E12)==mul(E12,A))==(A[1]==A[2]==0 and A[0]==A[3]) for A in grid),True)
    eq('B17-17C','centralizer E12 finite grid',all((mul(A,E12)==mul(E12,A))==(A[2]==0 and A[0]==A[3]) for A in grid),True)
    eq('B17-17E','beda kuadrat gagal tanpa commute',mul(add(E12,neg(E21)),add(E12,E21)),M(1,0,0,-1))
    pair=lambda a,c:(F(a),F(c))
    dp=lambda x,y:(x[0]*y[0],x[0]*y[1]+x[1]*y[0])
    eq('B17-18A','product pasangan',dp(pair(2,3),pair(4,5)),pair(8,22))
    eq('B17-18D','inverse dual numbers',dp(pair(2,3),pair(F(1,2),F(-3,4))),pair(1,0))
    eq('B17-18E','idempoten D pada grid kecil',[serial(x) for x in [pair(a,c) for a,c in itertools.product([-1,0,1],repeat=2)] if dp(x,x)==x],[serial(pair(0,0)),serial(pair(1,0))])
    eq('B18-01E','map2k gagal multiplicative',(2*(1*1),(2*1)*(2*1)),(2,4))
    eq('B18-02A','kernel integer mod8 pada truncation',[k for k in range(-16,17) if k%8==0],[-16,-8,0,8,16])
    eq('B18-03B','preimage subring residu',[k for k in range(12) if k%12 in [0,4,8]],[0,4,8])
    eq('B18-04B','Z bukan ideal Q',F(1,2)*1,F(1,2))
    eq('B18-04F','generator6 dan10',(math.gcd(6,10),2*6-10),(2,2))
    eq('B18-05A','ideal kiri gagal sisi kanan',mul(E11,E12),E12)
    eq('B18-05B','ideal kanan gagal sisi kiri',mul(E21,E11),E21)
    eq('B18-05D','irisan sudut gagal absorpsi',(mul(E21,E11),mul(E11,E12)),(E21,E12))
    eq('B18-06A','ideal8 dalam Z12',sorted({8*k%12 for k in range(12)}),[0,4,8])
    eq('B18-07A','intersection4 dan6 dalam Z pada truncation',[k for k in range(0,25) if k%4==k%6==0],[0,12,24])
    eq('B18-07B','jumlah4 dan6',math.gcd(4,6),2)
    eq('B18-07D','product principal4 dan6',4*6,24)
    eq('B18-07E','intersection3 dan5',math.lcm(3,5),15)
    eq('B18-08A','dua equality kelas',(1%4,9%4,2%4),(1,1,2))
    eq('B18-08C','dua wakil jumlah Z6',((1+2)%6,(7+8)%6),(3,3))
    eq('B18-08D','ukuran Z12 quotient ideal size3',12//3,4)
    eq('B18-09B','product quotient Z8',3*5%8,7)
    eq('B18-10B','kernel dan kelas quotient Z12',[len({3*k%12 for k in range(12)}),12//4],[4,3])
    eq('B18-10C','turun mod4 dari8 tetapi bukan6',(8%4,6%4),(0,2))
    eq('B18-10E','kernel Z8 ke Z4',[x for x in range(8) if x%4==0],[0,4])
    eq('B18-11E','map diagonal product',(mul(M(2,3,0,5),M(7,11,0,13))[0],mul(M(2,3,0,5),M(7,11,0,13))[3]),(F(14),F(65)))
    eq('B18-12A','evaluasi dua polinomial F5',(peval([1,0,1],2,5),peval([1,1],2,5)),(0,3))
    eq('B18-12B','factor x2plus1 F5',pmul([-2,1],[2,1],5),[1,0,1])
    eq('B18-12C','reduction linear Q',peval([0,2,1],3),15)
    eq('B18-12D','interpolasi dua titik',(peval([2,2],0,5),peval([2,2],1,5)),(2,4))
    eq('B18-13A','remainder mod x2plus1',prem([3,0,2,1],[1,0,1]),[F(1),F(-1)])
    eq('B18-13B','product modulo x2plus1',prem(pmul([1,1],[2,-1]),[1,0,1]),[F(3),F(1)])
    eq('B18-13C','cardinality coefficient tuples F3 degree2',len(list(itertools.product(range(3),repeat=2))),9)
    eq('B18-13D','reducible product',pmul([-1,1],[1,1]),[F(-1),F(0),F(1)])
    eq('B18-13F','Bezout polynomial identity',padd([F(1,2),0,F(1,2)],pmul([F(1,2),F(-1,2)],[1,1])),[F(1),F(0),F(0)])
    eq('B18-13G','inverse1+x modulo x2plus1',prem(pmul([1,1],[F(1,2),F(-1,2)]),[1,0,1]),[F(1)])
    eq('B18-14C','divisors12 generating all ideals',[d for d in range(1,13) if 12%d==0],[1,2,3,4,6,12])
    eq('B18-15C','second iso cardinalities integer examples',(12//4,6//2),(3,3))
    eq('B18-16B','kernel Z12 to Z4',[x for x in range(12) if x%4==0],[0,4,8])
    eq('B18-16D','two quotient sizes Z24',(24//2,6//2,(24//2)//(6//2)),(12,3,4))
    eq('B18-17A','composite nonprime witness',2*3%6,0)
    eq('B18-18B','inverse2 mod5',2*3%5,1)
    eq('B18-19A','comaximal witness',2*3-5,1)
    eq('B18-19C','CRT preimage14',(14%3,14%5),(2,4))
    crt={(x%3,x%5) for x in range(15)}
    eq('B18-19D','CRT bijection size',len(crt),15)
    eq('B18-19D','CRT both operations all pairs',all((((a+c)%15)%3,((a+c)%15)%5)==((a%3+c%3)%3,(a%5+c%5)%5) and (((a*c)%15)%3,((a*c)%15)%5)==((a%3*c%3)%3,(a%5*c%5)%5) for a,c in itertools.product(range(15),repeat=2)),True)
    image={(x%4,x%6) for x in range(12)}
    eq('B18-19E','noncomaximal image parity',image=={(a,c) for a,c in itertools.product(range(4),range(6)) if a%2==c%2},True)
    eq('B18-19E','sizes and absent target',(len(image),4*6,(0,1) in image),(12,24,False))
    eq('B18-19F','CRT idempotents',(10%3,10%5,6%3,6%5,10*10%15,6*6%15,(10+6)%15,10*6%15),(1,0,0,1,10,6,1,0))


def rejects(name,fn):
    try:fn()
    except (AssertionError,IndexError,KeyError,ValueError):return name
    raise AssertionError('Mutasi diterima: '+name)

def main():
    b.validate();specs=[b.fields(n) for n in b.BOOKS];units=b.check_all(specs)
    baseline=json.loads((b.D/'baseline_pembangunan_r04.json').read_text())
    for path,h in baseline['dilindungi'].items():assert b.sha(b.ROOT/path)==h,('File di luar lingkup berubah',path)
    review=json.loads((b.D/'review_authoring_r04.json').read_text())
    assert all(b.sha(b.D/f'field_brief_buku_{n}.txt')==review['sha_authoring'][str(n)] for n in b.BOOKS),'Review sampel kedaluwarsa'
    assert len(review['sampel'])==40 and all(r['id'] in units for r in review['sampel'])
    registry=[]
    for ref,u in units.items():
        t=u['brief']['Contoh & latihan']
        registry.append({'id':ref,'contoh':t,'token_angka':re.findall(r'\d+(?:/\d+)?',t),'fixture_terpilih':[]})
    numbers()
    for row in registry:row['fixture_terpilih']=[f['klaim'] for f in fixtures if f['unit']==row['id']]
    mutant=[]
    for key in ['Tujuan','Batas & asumsi']:
        s=deepcopy(specs[0]);del s['chapters'][0]['subchapters'][0]['brief'][key]
        mutant.append(rejects('label hilang '+key,lambda:b.check(s)))
    s=deepcopy(specs[0]);s['chapters'][0]['subchapters'][1]['brief']['Tujuan']=s['chapters'][0]['subchapters'][0]['brief']['Tujuan']
    mutant.append(rejects('tujuan sama',lambda:b.check(s)))
    s=deepcopy(specs[0]);s['chapters'][0]['subchapters'][0]['research_ids']=['R04-PALSU']
    mutant.append(rejects('sumber palsu',lambda:b.check(s)))
    s=deepcopy(specs[0]);s['chapters'][0]['subchapters'][0]['brief']['Poin bahasan']='• satu; • dua'
    mutant.append(rejects('poin kurang tiga',lambda:b.check(s)))
    s=deepcopy(specs[0]);s['chapters'][0]['subchapters'][0]['brief']['Batas & asumsi']='2026-10-20'
    mutant.append(rejects('tanggal di target',lambda:b.check(s)))
    s=deepcopy(specs[0]);s['metadata']['batas_cakupan']='hilang'
    mutant.append(rejects('batas asli hilang',lambda:b.check(s)))
    text=b.render(specs[0]).replace('</details>','',1)
    mutant.append(rejects('toggle rusak',lambda:b.parse(text,specs[0])))
    paths=[b.ROOT/s['target'] for s in specs]+[b.D/f'{kind}_buku_{n}.json' for n in b.BOOKS for kind in ['spec','export']]
    before={str(p.relative_to(b.ROOT)):b.sha(p) for p in paths};b.build()
    after={str(p.relative_to(b.ROOT)):b.sha(p) for p in paths};assert before==after
    report={'status':'PASS_PEMERIKSAAN_MANDIRI_BUKAN_AUDIT','ronde':[17,18],'belum_dibangun':[19,20,21,22],'bab':sum(len(s['chapters']) for s in specs),'brief':len(units),'per_buku':{str(s['number']):{'bab':len(s['chapters']),'brief':b.check(s),'jumlah_subbab':[len(c['subchapters']) for c in s['chapters']]} for s in specs},'catatan_kosong':sum(not u['note'].strip() for u in units.values()),'fixture_lulus':len(fixtures),'fixture_meleset':0,'mutasi_ditolak':mutant,'idempotensi_enam_berkas':before==after,'target_di_luar_lingkup_tetap':len(baseline['dilindungi']),'sha256':after,'batas_klaim':'Fixture terpilih dan pemeriksaan bentuk bukan audit independen seluruh proposisi. Registry seluruh contoh/token bukan klaim seluruh angka dibuktikan otomatis. Buku19–22 belum dibangun; R03 temuan sistemik tetap terbuka. Export adalah hasil parse target dengan metadata seed; pada snapshot ini byte-identik dengan spec, bukan jalur renderer atau export independen. Enam berkas byte-identical menguji idempotensi saja.'}
    b.dump(b.D/'registry_contoh_r04.json',{'cakupan':'Seluruh contoh ronde17–18; fixture subset terpilih','contoh':registry,'fixture':fixtures})
    b.dump(b.D/'hasil_pembangunan_r04.json',report)
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
