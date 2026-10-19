"""Gerbang struktur, contoh eksak terpilih, sifat struktural dan regresi Buku 09."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import hashlib
import json
import subprocess
import sys
from bangun_buku_09 import build, DATA, ROOT, WORK
from blueprint_tools.__main__ import check_spec, check_render, parse_target, render, TARGET
from matriks_eksak import matrix, eye, mul, add, sub, scale, transpose, inverse, rank


def dot(a,b):
    assert len(a)==len(b)
    return sum((F(x)*F(y) for x,y in zip(a,b)),F(0))


def gram(vectors):
    out=[]
    for v in vectors:
        u=list(map(F,v))
        for q in out:
            factor=dot(v,q)/dot(q,q)
            u=[a-factor*b for a,b in zip(u,q)]
        if dot(u,u)==0:raise ValueError('Input dependen: residu nol tidak boleh dinormalisasi')
        out.append(u)
    return out


def project(v,basis):
    assert basis and all(dot(q,q)>0 for q in basis)
    assert all(dot(a,b)==0 for i,a in enumerate(basis) for b in basis[i+1:]),'Basis harus ortogonal'
    out=[F(0)]*len(v)
    for u in basis:
        c=dot(v,u)/dot(u,u)
        out=[a+c*F(b) for a,b in zip(out,u)]
    return out


def evaluate(op,args):
    if op=='mul':return mul(*args)
    if op=='add':return add(*args)
    if op=='scale':return scale(*args)
    if op=='rank':return rank(*args)
    if op=='inverse':return inverse(*args)
    if op=='transpose':return transpose(*args)
    if op=='scalar_square':return F(args[0])**2
    if op=='dot':return dot(*args)
    if op=='weighted_dot':
        a,b,w=args
        assert len(a)==len(b)==len(w) and all(F(x)>0 for x in w)
        return dot([F(x)*F(y) for x,y in zip(a,w)],b)
    if op=='gram':return gram(*args)
    if op=='project':return project(*args)
    if op=='change':
        a,r,s=args
        return mul(mul(inverse(s),a),r)
    if op=='chain':
        a,p,b=args
        return mul(mul(a,p),b)
    raise ValueError(op)


def compare(got,want):
    if isinstance(want,list):
        assert isinstance(got,list) and len(got)==len(want)
        return sum(compare(a,b) for a,b in zip(got,want))
    assert F(got)==F(want),(got,want)
    return 1


def main():
    report_path=DATA/'hasil_validasi_09.json';report_path.unlink(missing_ok=True)
    path=DATA/'spec_buku_09.json';before=path.read_bytes();spec=build()
    assert path.read_bytes()==before,'Injector tidak idempoten'
    assert len(spec['chapters'])==21
    count=check_spec(spec);assert count==115
    target=ROOT/TARGET/'Blueprint Buku 09.md';text=target.read_text()
    check_render(text,spec);assert text==render(spec)==render(deepcopy(spec))
    exported=DATA/'export_buku_09.json'
    subprocess.run([sys.executable,'-m','blueprint_tools','export',str(target),'--buku','9','--keluar',str(exported)],cwd=WORK,check=True)
    assert json.loads(exported.read_text())==spec
    changed=text.replace('Pembaca mampu membedakan peran skalar dan objek vektor.','Pembaca mampu menyebut peran skalar dan objek vektor secara terpisah.',1)
    assert changed!=text and render(parse_target(changed,spec))==changed
    for n in [7,8]:
        p=ROOT/TARGET/f'Blueprint Buku {n:02}.md'
        old=subprocess.check_output(['git','show','a7ce3bf:'+str(p.relative_to(ROOT))],cwd=ROOT)
        assert old==p.read_bytes(),f'Target {n} berubah'
    from regresi_target_r02 import active_or_stub
    for later in [10,11]:active_or_stub(later,'a7ce3bf')
    assert len({len(json.loads((DATA/f'spec_buku_{n:02}.json').read_text())['chapters']) for n in [7,8,9]})==3
    cases=json.loads((DATA/'contoh_angka_09.json').read_text())['kasus']
    refs={s['numeric_ref'] for c in spec['chapters'] for s in c['subchapters'] if 'numeric_ref' in s}
    covered={ref for case in cases for ref in case['lokasi']}
    assert refs==covered and len({c['id'] for c in cases})==len(cases)
    numeric=sum(compare(evaluate(c['operasi'],c['argumen']),c['harapan']) for c in cases)
    bad=[]
    x=deepcopy(spec);x['chapters']=x['chapters'][:17];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters']=x['chapters'][0]['subchapters'][:4];bad.append(x)
    x=deepcopy(spec);del x['chapters'][0]['subchapters'][0]['brief']['Tujuan'];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][0]['brief']['Rumus & prosedur']='';bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['sources']=['R02-TIDAK-ADA'];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][0]['research_ids']=[];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][1]['note']=x['chapters'][0]['subchapters'][0]['note'];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][1]['brief']['Keterkaitan']=x['chapters'][0]['subchapters'][0]['brief']['Keterkaitan'];bad.append(x)
    for x in bad:
        try:check_spec(x)
        except AssertionError:pass
        else:raise AssertionError('Spec rusak lolos')
    try:check_render(text.replace('</details>','',1),spec)
    except AssertionError:pass
    else:raise AssertionError('Nesting rusak lolos')
    invalid=0
    for f in [lambda:gram([[1,1],[2,2]]),lambda:project([1,2],[[0,0]]),
              lambda:project([1,2],[[1,0],[1,1]]),lambda:inverse([[1,2],[2,4]]),
              lambda:compare([[1]],[[2]]),lambda:dot([1],[1,2])]:
        try:f()
        except (AssertionError,ValueError,ZeroDivisionError):invalid+=1
        else:raise AssertionError('Input/hasil salah lolos')
    # Exact property tests on deterministic grids; no floating normalization.
    laws=0
    a=[[1,1,0],[0,1,1]];k=[[1],[-1],[1]]
    for x,y,z in product([-2,-1,0,1,2],repeat=3):
        v=[[x],[y],[z]];w=mul(a,v)
        assert mul(a,add(v,scale(3,k)))==w;laws+=1
        q=project([x,y,z],[[1,1,0]])
        residual=[F(t)-s for t,s in zip([x,y,z],q)]
        assert dot(residual,[1,1,0])==0 and project(q,[[1,1,0]])==q;laws+=1
        assert dot([x,y,z],[x,y,z])==dot(q,q)+dot(residual,residual);laws+=1
    # Both independent rank routes: row reduction and exhaustive minors for 2x3.
    for values in product([-1,0,1],repeat=6):
        m=[list(values[:3]),list(values[3:])]
        expected=2 if any(m[0][i]*m[1][j]-m[0][j]*m[1][i] for i in range(3) for j in range(i+1,3)) else int(any(values))
        assert rank(m)==expected;laws+=1
        # Explicit nullspace construction for every nonzero 2x2 pivot.
        if expected==2:
            i,j=next((i,j) for i in range(3) for j in range(i+1,3) if m[0][i]*m[1][j]!=m[0][j]*m[1][i])
            free=next(t for t in range(3) if t not in (i,j))
            pivot=[[m[0][i],m[0][j]],[m[1][i],m[1][j]]]
            sol=mul(inverse(pivot),[[-m[0][free]],[-m[1][free]]])
            v=[[F(0)] for _ in range(3)];v[free]=[F(1)];v[i]=sol[0];v[j]=sol[1]
            assert mul(m,v)==[[0],[0]];laws+=1
    B=[[1,1],[1,-1]];C=[[1,1],[0,1]];A=[[1,2],[0,1]]
    new=evaluate('change',[A,B,C])
    for x,y in product(range(-2,3),repeat=2):
        coord=[[x],[y]]
        assert mul(C,mul(new,coord))==mul(A,mul(B,coord));laws+=1
        # Dual pullback equation f(Tv)=(T*f)(v).
        f=[[2,-1]];v=mul(B,coord)
        assert mul(f,mul(A,v))==mul(mul(f,A),v);laws+=1
    u=gram([[1,1,0],[1,0,1],[0,1,1]])
    assert all(dot(a,b)==0 for i,a in enumerate(u) for b in u[i+1:]) and rank(u)==3;laws+=1
    report={'status':'PASS','target_buku':9,'jumlah_bab':21,'jumlah_subbab_dan_brief':count,
      'sebaran_subbab':[len(c['subchapters']) for c in spec['chapters']],
      'catatan_kosong':sum(not c['note'].strip() for c in spec['chapters'])+sum(not s['note'].strip() for c in spec['chapters'] for s in c['subchapters']),
      'label_kosong':sum(not v.strip() for c in spec['chapters'] for s in c['subchapters'] for v in s['brief'].values()),
      'kasus_numerik':len(cases),'referensi_subbab_tercakup':len(covered),'angka_harapan_dihitung_ulang':numeric,'angka_meleset':0,
      'pemeriksaan_identitas_tambahan':laws,'spec_rusak_ditolak':len(bad),'nesting_rusak_ditolak':1,'input_atau_hasil_rusak_ditolak':invalid,
      'export_roundtrip_identik':True,'edit_target_terbaca_parser':True,'injector_idempoten':True,'render_deterministik':True,
      'buku_07_08_tidak_berubah':True,'buku_10_11_sinkron_spec_aktif_atau_stub':True,'jumlah_bab_07_08_09_berbeda':True,'target_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
      'batas_uji':['Fixture memeriksa contoh terpilih, tidak semua digit atau setiap Sub Bab; lokasi eksplisit pada registry.',
        'Bukti umum dan hipotesis substantif membutuhkan audit independen, bukan otomatis disahkan oleh fixture.',
        'Pratinjau Logseq/EPUB serta audit independen belum dilakukan; Buku 10–11 mengikuti spec aktif atau stub asli.']}
    report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
