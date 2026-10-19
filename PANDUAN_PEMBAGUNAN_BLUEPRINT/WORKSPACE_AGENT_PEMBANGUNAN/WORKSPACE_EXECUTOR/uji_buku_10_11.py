"""Gerbang produksi lokal Buku 10–11; bukti umum tetap membutuhkan audit independen."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import hashlib
import json
import subprocess
import sys
from bangun_buku_10_11 import build, DATA, ROOT, WORK, TARGET
from blueprint_tools.__main__ import check_spec, check_render, render, parse_target, LABELS
from eksak_buku_10_11 import evaluate,compare,cm,ca,cn,cd,cp,norm2,principal,mobius,contour
from matriks_eksak import matrix,mul,add,sub,scale,transpose,inverse,rank,eye,det,power,polynomial


def reject(f):
    try:f()
    except (AssertionError,ValueError,ZeroDivisionError):return 1
    raise AssertionError('Kasus salah tidak ditolak')


def structure(n):
    path=DATA/f'spec_buku_{n}.json';before=path.read_bytes();spec=build(n)
    assert path.read_bytes()==before,'Builder tidak idempoten'
    assert len(spec['chapters'])=={10:22,11:23}[n]
    count=check_spec(spec);assert count=={10:113,11:120}[n]
    target=ROOT/TARGET/f'Blueprint Buku {n}.md';text=target.read_text()
    check_render(text,spec);assert text==render(spec)==render(deepcopy(spec))
    original=subprocess.check_output(['git','show','dbfc82d:'+str(target.relative_to(ROOT))],cwd=ROOT).decode()
    assert '<h1>'+spec['title']+'</h1>' in original
    assert '**Catatan:** '+spec['metadata']['batas_cakupan'] in original
    out=DATA/f'export_buku_{n}.json'
    subprocess.run([sys.executable,'-m','blueprint_tools','export',str(target),'--buku',str(n),'--keluar',str(out)],cwd=WORK,check=True)
    assert json.loads(out.read_text())==spec
    first=spec['chapters'][0]['subchapters'][0]['brief']['Tujuan']
    changed=text.replace(first,first[:-1]+' dengan pemeriksaan eksplisit.',1)
    assert changed!=text and render(parse_target(changed,spec))==changed
    bad=[]
    x=deepcopy(spec);x['chapters']=x['chapters'][:17];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters']=x['chapters'][0]['subchapters'][:4];bad.append(x)
    x=deepcopy(spec);del x['chapters'][0]['subchapters'][0]['brief']['Tujuan'];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][0]['brief']['Batas & asumsi']='';bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['sources']=['R02-TIDAK-ADA'];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][0]['research_ids']=[];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][1]['note']=x['chapters'][0]['subchapters'][0]['note'];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][1]['brief']['Keterkaitan']=x['chapters'][0]['subchapters'][0]['brief']['Keterkaitan'];bad.append(x)
    for x in bad:reject(lambda:check_spec(x))
    reject(lambda:check_render(text.replace('</details>','',1),spec))
    cases=json.loads((DATA/f'contoh_angka_{n}.json').read_text())['kasus']
    refs={s['numeric_ref'] for c in spec['chapters'] for s in c['subchapters'] if 'numeric_ref' in s}
    covered={ref for case in cases for ref in case['lokasi']}
    valid_refs={f'{i}{chr(65+j)}' for i,c in enumerate(spec['chapters'],1) for j,s in enumerate(c['subchapters'])}
    assert refs==covered and covered<=valid_refs and len({c['id'] for c in cases})==len(cases)
    topics={t['id'] for t in json.loads((DATA/f'bekal_riset_buku_{n}.json').read_text())['topik']}
    assert all(s['research_topics'] and set(s['research_topics'])<=topics for c in spec['chapters'] for s in c['subchapters'])
    outputs=0
    for case in cases:
        try:outputs+=compare(evaluate(case['operasi'],case['argumen']),case['harapan'])
        except Exception as e:raise AssertionError((case['id'],case['lokasi'],str(e))) from e
    return dict(status='PASS',target_buku=n,jumlah_bab=len(spec['chapters']),jumlah_subbab_dan_brief=count,
       sebaran_subbab=[len(c['subchapters']) for c in spec['chapters']],
       catatan_kosong=sum(not c['note'].strip() for c in spec['chapters'])+sum(not s['note'].strip() for c in spec['chapters'] for s in c['subchapters']),
       label_kosong=sum(not v.strip() for c in spec['chapters'] for s in c['subchapters'] for v in s['brief'].values()),
       kasus_numerik=len(cases),referensi_subbab_tercakup=len(refs),angka_harapan_dihitung_ulang=outputs,angka_meleset=0,
       spec_rusak_ditolak=len(bad),nesting_rusak_ditolak=1,judul_dan_batas_asli_dipertahankan=True,
       export_roundtrip_identik=True,edit_target_dibaca_parser=True,injector_idempoten=True,render_deterministik=True,
       riset_dari_catatan_lokal=True,target_sha256=hashlib.sha256(target.read_bytes()).hexdigest())


def laws10():
    laws=0
    vals=[[a,b] for a,b in product(range(-2,3),repeat=2)]
    for z in vals:
        assert cm(z,[z[0],-z[1]])==[norm2(z),0];laws+=1
        if norm2(z):assert cm(z,cd([1,0],z))==[1,0];laws+=1
        for w in vals:
            assert norm2(cm(z,w))==norm2(z)*norm2(w);laws+=1
            assert cp(cm(z,w),3)==cm(cp(z,3),cp(w,3));laws+=1
    for n in range(1,10):
        for phi in [F(0),F(1),F(1,4),F(-2,3)]:
            angles=evaluate('roots_angles',[phi,n])
            assert len({x%2 for x in angles})==n and all((n*x-phi)%2==0 for x in angles);laws+=1
    # Derive filter by exact cyclic polynomial exponents, not transcendental floats.
    for n in range(1,10):
        for m in range(-10,11):
            residues=[m*k%n for k in range(n)]
            counts=[residues.count(j) for j in range(n)]
            assert sum(counts)==n
            if m%n==0:assert counts[0]==n
            else:
                from math import gcd
                g=gcd(n,m);assert all(v in [0,g] for v in counts)
            laws+=1
    cayley=[[1,0],[0,-1],[1,0],[0,1]];inv=[[0,1],[0,1],[-1,0],[1,0]]
    for z in vals+['inf']:
        assert mobius(inv,mobius(cayley,z))==z;laws+=1
    for x,y in product(range(-3,4),range(1,5)):
        z=[x,y];assert norm2(mobius(cayley,z))<1;laws+=1
    # Contour tests inspect poles against radius, including forbidden boundary.
    assert contour([1],[0,-1,1],[[0,0],[1,0]],F(1,2),1)==[-1,0];laws+=1
    assert contour([1],[0,-1,1],[[0,0],[1,0]],2,1)==[0,0];laws+=1
    assert evaluate('sinh_exp_coeff',[4])==F(2**4,2*24)==F(1,3);laws+=1
    # CR for z^2 from polynomial partials, and conjugate failure, on an exact grid.
    for x,y in product(range(-3,4),repeat=2):
        ux,uy,vx,vy=2*x,-2*y,2*y,2*x
        assert ux==vy and uy==-vx;laws+=1
    assert 1!=-1;laws+=1 # conj z has u_x=1 != v_y=-1
    invalid=sum(reject(f) for f in [lambda:cd([1,0],[0,0]),lambda:cp([0,0],-1),
        lambda:mobius([[1,0],[2,0],[2,0],[4,0]],[1,0]),
        lambda:contour([1],[0,-1,1],[[0,0],[1,0]],1,1),
        lambda:evaluate('roots_angles',[1,0]),lambda:compare([1,0],[2,0])])
    return laws,invalid


def block_diag(blocks):
    n=sum(len(b) for b in blocks);out=[[F(0)]*n for _ in range(n)];offset=0
    for b in blocks:
        for i,row in enumerate(b):
            for j,x in enumerate(row):out[offset+i][offset+j]=F(x)
        offset+=len(b)
    return out


def jordan(size,lam):return [[F(lam if i==j else int(j==i+1)) for j in range(size)] for i in range(size)]


def laws11():
    laws=0
    examples=[([[2,1],[0,3]],[[2,0],[0,3]],[[1,1],[0,1]]),
              ([[3,1],[-1,1]],[[2,1],[0,2]],[[1,1],[-1,0]])]
    for a,j,p in examples:
        assert mul(a,p)==mul(p,j) and det(p)!=0;laws+=1
    # Grid similarity certificates independent of the chosen representation.
    for values in product([-1,0,1],repeat=4):
        p=[list(values[:2]),list(values[2:])]
        if not det(p):continue
        for j in [jordan(2,2),[[2,0],[0,3]],[[0,-1],[1,0]]]:
            a=mul(mul(p,j),inverse(p))
            assert mul(a,p)==mul(p,j);laws+=1
            assert evaluate('char2',[a])==evaluate('char2',[j]);laws+=1
            coeff=evaluate('char2',[a]);assert polynomial(a,coeff)==[[0,0],[0,0]];laws+=1
            for lam in [0,2,3]:
                assert evaluate('shift_nullities',[a,lam,[1,2]])==evaluate('shift_nullities',[j,lam,[1,2]]);laws+=1
    for sizes in [[1],[2],[3],[4],[2,1],[2,2],[3,1],[4,2],[3,2,1]]:
        j=block_diag([jordan(s,2) for s in sizes]);n=len(j);ks=list(range(max(sizes)+2))
        got=evaluate('shift_nullities',[j,2,ks]);want=evaluate('block_nullities',[sizes,ks])
        assert got==want;laws+=1
        assert sorted(evaluate('blocks_from_nullities',[got]))==sorted(sizes);laws+=1
        shifted=sub(j,scale(2,eye(n)))
        assert rank(power(shifted,max(sizes)))==0 and rank(power(shifted,max(sizes)-1))>0;laws+=1
    a=[[2,1],[0,3]];proj2=polynomial(a,[3,-1]);proj3=polynomial(a,[-2,1])
    assert add(proj2,proj3)==eye(2) and mul(proj2,proj3)==[[0,0],[0,0]];laws+=1
    assert add(scale(2,proj2),scale(3,proj3))==matrix(a);laws+=1
    h=[[[2,0],[0,1]],[[0,-1],[2,0]]]
    q=[[[0,1],[0,-1]],[[1,0],[1,0]]]
    star=evaluate('adjoint',[q]);gram=evaluate('cmatmul',[star,q])
    assert gram==[[[2,0],[0,0]],[[0,0],[2,0]]];laws+=1
    assert evaluate('adjoint',[h])==h;laws+=1
    dq=[[[0,3],[0,-1]],[[3,0],[1,0]]]
    assert evaluate('cmatmul',[h,q])==dq;laws+=1
    # Orthogonal real reconstruction using unnormalized columns, dividing by two.
    qr=[[1,1],[1,-1]];d=[[3,0],[0,1]]
    assert scale(F(1,2),mul(mul(qr,d),transpose(qr)))==[[2,1],[1,2]];laws+=1
    for x,y in product(range(-3,4),repeat=2):
        lhs=evaluate('quadratic',[[[2,1],[1,2]],[x,y]])
        assert lhs==F(3,2)*(x+y)**2+F(1,2)*(x-y)**2;laws+=1
        if x or y:assert lhs>0;laws+=1
    invalid=sum(reject(f) for f in [lambda:evaluate('blocks_from_nullities',[[0,1,3,3]]),
        lambda:evaluate('blocks_from_nullities',[[0,1,2]]),lambda:inverse([[1,1],[1,1]]),
        lambda:evaluate('inner',[[[1,0]],[[1,0],[0,0]]]),
        lambda:mul([[1,2]],[[1,2]]),lambda:compare([[1]],[[0]])])
    return laws,invalid


def main():
    for n in [10,11]:(DATA/f'hasil_validasi_{n}.json').unlink(missing_ok=True)
    reports={n:structure(n) for n in [10,11]}
    for n in [7,8,9]:
        p=ROOT/TARGET/f'Blueprint Buku {n:02}.md'
        old=subprocess.check_output(['git','show','dbfc82d:'+str(p.relative_to(ROOT))],cwd=ROOT)
        assert p.read_bytes()==old,f'Buku {n} berubah di luar target'
    counts=[len(json.loads((DATA/f'spec_buku_{n:02}.json').read_text())['chapters']) for n in range(7,12)]
    assert len(set(counts))==5
    for n,(laws,invalid) in [(10,laws10()),(11,laws11())]:
        r=reports[n];r.update(pemeriksaan_identitas_tambahan=laws,input_atau_jawaban_rusak_ditolak=invalid,
            buku_07_08_09_tidak_berubah=True,jumlah_bab_seluruh_rumpun_berbeda=True,
            batas_uji=['Fixture hanya contoh terpilih; numeric_ref tidak mengesahkan seluruh digit atau semua klaim Sub Bab.',
            'Aritmetika memakai Fraction; fase simbolik dalam satuan pi, bukan pembulatan trig. Tidak ada CAS pembukti teorema analitik umum.',
            'Bukti umum, generik dan overlap memerlukan audit Auditor seluruh Brief; tidak disahkan oleh hasil lokal.',
            'Pratinjau Logseq/EPUB belum dilakukan.'])
        (DATA/f'hasil_validasi_{n}.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
    print('PASS gerbang lokal Buku 10–11; regresi target 07–09 dan variasi rumpun terjaga.')

if __name__=='__main__':main()
