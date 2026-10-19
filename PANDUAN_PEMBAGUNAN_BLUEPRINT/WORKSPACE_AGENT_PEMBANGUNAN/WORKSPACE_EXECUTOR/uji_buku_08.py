"""Gerbang Buku 08: struktur, jejak, regresi, contoh acuan, identitas dan penolakan kasus rusak."""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from pathlib import Path
import random
import re
import subprocess
import sys

from bangun_buku_08 import build, DATA, ROOT, WORK
from blueprint_tools.__main__ import check_spec, check_render, parse_target, render, TARGET
from matriks_eksak import (matrix, eye, mul, add, sub, scale, transpose, det, elimination_det,
                           inverse, rank, cofactors, cramer, evaluate)


def compare(got, expected):
    """Return count of explicit expected numeric leaves, fail on any mismatch."""
    if isinstance(expected,list):
        assert isinstance(got,list) and len(got)==len(expected),'Bentuk hasil berbeda'
        return sum(compare(a,b) for a,b in zip(got,expected))
    assert F(got)==F(expected),(got,expected)
    return 1


def numeric_leaves(x):
    if isinstance(x,list):return sum(numeric_leaves(v) for v in x)
    F(x)
    return 1


def main():
    (DATA/'hasil_validasi_08.json').unlink(missing_ok=True)
    spec_path=DATA/'spec_buku_08.json';before=spec_path.read_bytes();spec=build()
    assert before==spec_path.read_bytes(),'Injector tidak idempoten'
    assert len(spec['chapters'])==20
    brief_count=check_spec(spec)
    assert brief_count==110
    target=ROOT/TARGET/'Blueprint Buku 08.md';text=target.read_text()
    check_render(text,spec);assert text==render(spec)==render(deepcopy(spec))
    assert not re.search(r'\b\d{4}-\d{2}-\d{2}\b|\bv2\b',text)
    # Recovery has to preserve metadata not rendered in Markdown.
    exported=DATA/'export_buku_08.json'
    subprocess.run([sys.executable,'-m','blueprint_tools','export',str(target),'--buku','8','--keluar',str(exported)],check=True,cwd=WORK)
    assert json.loads(exported.read_text())==spec
    changed=text.replace('Pembaca mampu membaca lokasi entri tanpa menukar dua indeks.',
                         'Pembaca mampu mengidentifikasi entri menurut pasangan indeks baris dan kolom.',1)
    assert changed!=text and render(parse_target(changed,spec))==changed
    # Prior Blueprint is frozen at delivered commit; do not relax this assertion.
    for n in [7]:
        p=ROOT/TARGET/f'Blueprint Buku {n:02}.md'
        original=subprocess.check_output(['git','show','9526434:'+str(p.relative_to(ROOT))],cwd=ROOT)
        assert p.read_bytes()==original,f'Buku {n} berubah di luar target'
    from regresi_target_r02 import active_or_stub
    for later in [10,11]:active_or_stub(later,'9526434')
    spec9_path=DATA/'spec_buku_09.json'
    if spec9_path.exists():
        spec9=json.loads(spec9_path.read_text());check_spec(spec9)
        assert (ROOT/TARGET/'Blueprint Buku 09.md').read_text()==render(spec9)
    else:
        p=ROOT/TARGET/'Blueprint Buku 09.md'
        assert p.read_bytes()==subprocess.check_output(['git','show','9526434:'+str(p.relative_to(ROOT))],cwd=ROOT)
    spec7=json.loads((DATA/'spec_buku_07.json').read_text())
    assert len(spec7['chapters'])!=len(spec['chapters'])
    assert (ROOT/TARGET/'Blueprint Buku 07.md').read_text()==render(spec7)
    bad=[]
    x=deepcopy(spec);x['chapters']=x['chapters'][:17];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters']=x['chapters'][0]['subchapters'][:4];bad.append(x)
    x=deepcopy(spec);del x['chapters'][0]['subchapters'][0]['brief']['Tujuan'];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][0]['brief']['Rumus & prosedur']='';bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['sources']=['R02-SUMBER-TIDAK-ADA'];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][0]['research_ids']=[];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][1]['note']=x['chapters'][0]['subchapters'][0]['note'];bad.append(x)
    x=deepcopy(spec);x['chapters'][0]['subchapters'][1]['brief']['Keterkaitan']=x['chapters'][0]['subchapters'][0]['brief']['Keterkaitan'];bad.append(x)
    for broken in bad:
        try:check_spec(broken)
        except AssertionError:pass
        else:raise AssertionError('Spec rusak diterima')
    try:check_render(text.replace('</details>','',1),spec)
    except AssertionError:pass
    else:raise AssertionError('Nesting rusak diterima')
    cases=json.loads((DATA/'contoh_angka_08.json').read_text())['kasus']
    refs={s['numeric_ref'] for c in spec['chapters'] for s in c['subchapters']}
    covered={r for c in cases for r in c['lokasi']}
    assert refs==covered,(refs-covered,covered-refs)
    assert len({c['id'] for c in cases})==len(cases)
    expected_count,input_count=0,0
    for c in cases:
        try:
            got=evaluate(c['operasi'],c['argumen'])
            expected_count+=compare(got,c['harapan'])
            input_count+=numeric_leaves(c['argumen'])
        except Exception as e:
            raise AssertionError((c['id'],c['lokasi'],str(e))) from e
    # Independent routes: recursive cofactor, elimination, inverse GJ, Cramer.
    laws=0
    grid_matrices=[[[a,b],[c,d]] for a,b,c,d in product([-1,0,1],repeat=4)]
    rng=random.Random(8)
    grid_matrices += [[[rng.randint(-3,3) for _ in range(n)] for _ in range(n)] for n in [1,3,4] for _ in range(12)]
    for a in grid_matrices:
        n=len(a);d=det(a);adj=transpose(cofactors(a))
        assert d==elimination_det(a);laws+=1
        assert det(transpose(a))==d; laws+=1
        assert mul(a,adj)==scale(d,eye(n)) and mul(adj,a)==scale(d,eye(n));laws+=1
        assert det(scale(2,a))==2**n*d;laws+=1
        if d:
            inv=inverse(a)
            assert mul(a,inv)==eye(n)==mul(inv,a);laws+=1
            b=[[F(i+1)] for i in range(n)]
            assert cramer(a,b)==mul(inv,b);laws+=1
        else:
            try:inverse(a)
            except ValueError:pass
            else:raise AssertionError('Invers singular diterima')
            laws+=1
    # Multiplicativity checks include singular matrices; noncommutativity still holds.
    for a,b in zip(grid_matrices[:80],grid_matrices[1:81]):
        assert det(mul(a,b))==det(a)*det(b);laws+=1
    # Exact polynomial identities for A(t)adj(A(t)) and the final task numerator.
    def padd(a,b):
        n=max(len(a),len(b));return [F(a[i] if i<len(a) else 0)+F(b[i] if i<len(b) else 0) for i in range(n)]
    def pmul(a,b):
        out=[F(0)]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):out[i+j]+=F(x)*F(y)
        return out
    def pmatrix(a,b):
        return [[padd(pmul(a[i][0],b[0][j]),pmul(a[i][1],b[1][j])) for j in range(2)] for i in range(2)]
    ap=[[[0,1],[1]],[[1],[0,1]]];ad=[[[0,1],[-1]],[[-1],[0,1]]]
    proof_product=pmatrix(ap,ad)
    assert proof_product==[[[-1,0,1],[0,0]],[[0,0],[-1,0,1]]];laws+=1
    # (1-t)x=2-3t, (1-t)y=1; multiply the original equation before division.
    assert padd([2,-3],pmul([0,1],[1]))==[2,-2];laws+=1
    assert pmul([1,-1],[1])==[1,-1];laws+=1
    for t in [-3,-2,0,1,2,3]:
        a=[[t,1],[1,t]]
        assert det(a)==t*t-1;laws+=1
        if t not in [-1,1]:
            num=[[t,-1],[-1,t]]
            assert mul(a,num)==scale(t*t-1,eye(2));laws+=1
    assert mul([[1,1],[1,1]],[[1],[0]])==[[F(1)],[F(1)]]
    assert mul([[1,1],[1,1]],[[-1],[1]])==[[F(0)],[F(0)]];laws+=1
    assert mul([[-1,1],[1,-1]],[[0],[1]])==[[F(1)],[F(-1)]]
    assert mul([[-1,1],[1,-1]],[[1],[1]])==[[F(0)],[F(0)]];laws+=1
    # Verify an actual non-scalar Schur factorization, not just a scalar analogy.
    i=eye(2);z=scale(0,i);a=scale(2,i);s=scale(F(5,2),i)
    def block(a,b,c,d):return [r+t for r,t in zip(a,b)]+[r+t for r,t in zip(c,d)]
    m=block(a,i,i,scale(3,i));left=block(i,z,scale(F(1,2),i),i)
    middle=block(a,z,z,s);right=block(i,scale(F(1,2),i),z,i)
    assert mul(mul(left,middle),right)==m;laws+=1
    assert det(m)==det(a)*det(s)==25;laws+=1
    singular_block=block(i,i,i,i)
    assert det(singular_block)==0 and rank(singular_block)==2;laws+=1
    assert evaluate('schur',[i,i,i,i])==z;laws+=1
    invalid=0
    for f in [lambda:mul([[1,2]],[[1,2]]),lambda:det([[1,2,3],[4,5,6]]),
              lambda:inverse([[1,2],[2,4]]),lambda:inverse([[1,2,3],[4,5,6]]),
              lambda:compare([[1]],[[2]])]:
        try:f()
        except (AssertionError,ValueError):invalid+=1
        else:raise AssertionError('Input/hasil salah diterima')
    report={'status':'PASS','target_buku':8,'jumlah_bab':len(spec['chapters']), 'jumlah_subbab_dan_brief':brief_count,
      'sebaran_subbab':[len(c['subchapters']) for c in spec['chapters']],
      'catatan_kosong':sum(not c['note'].strip() for c in spec['chapters'])+sum(not s['note'].strip() for c in spec['chapters'] for s in c['subchapters']),
      'label_kosong':sum(not v.strip() for c in spec['chapters'] for s in c['subchapters'] for v in s['brief'].values()),
      'kasus_numerik':len(cases),'referensi_subbab_tercakup':len(covered), 'angka_masukan_registry':input_count,
      'angka_harapan_dihitung_ulang':expected_count,'angka_meleset':0,'pemeriksaan_identitas_tambahan':laws,
      'matriks_grid_dan_acak_deterministik':len(grid_matrices),'spec_rusak_ditolak':len(bad),'nesting_rusak_ditolak':1,
      'input_atau_jawaban_numerik_rusak_ditolak':invalid,'export_roundtrip_identik':True,'injector_idempoten':True,
      'render_deterministik':True,'buku_07_tidak_berubah':True,'buku_10_11_sinkron_spec_aktif_atau_stub':True,'buku_09_sinkron_spec_aktif_atau_stub':True,
      'jumlah_bab_07_08_berbeda':True,'target_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
      'batas_uji':['Tidak mengklaim seluruh bukti umum otomatis diverifikasi; yang diuji fixture, identitas tertentu, dan kasus batas.',
        'Pemeriksaan numerik mencakup setiap numeric_ref Sub Bab; sebagian fixture dipakai pada lebih dari satu Sub Bab.',
        'Angka harapan adalah nilai keluaran eksplisit, bukan semua digit di teks atau jumlah seluruh pernyataan matematika.',
        'Audit substantif independen serta pratinjau Logseq/EPUB belum dilakukan; Buku 09–11 mengikuti spec aktif bila ada, atau stub asli bila belum dibangun.']}
    (DATA/'hasil_validasi_08.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
