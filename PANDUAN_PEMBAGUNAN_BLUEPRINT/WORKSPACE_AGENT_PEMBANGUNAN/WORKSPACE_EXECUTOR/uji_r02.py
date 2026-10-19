"""Uji struktur, determinisme, jejak sumber, dan contoh rasional Buku 07."""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from blueprint_tools.__main__ import check_spec, render, parse_target, ROOT, TARGET
from bangun_r02 import build, DATA


def rref(matrix):
    a = [[F(v) for v in row] for row in matrix]
    if not a:
        return a, []
    i, pivots = 0, []
    for j in range(len(a[0])):
        k = next((k for k in range(i, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[i], a[k] = a[k], a[i]
        d = a[i][j]
        a[i] = [v/d for v in a[i]]
        for k in range(len(a)):
            if k != i:
                d = a[k][j]
                a[k] = [x-d*y for x,y in zip(a[k], a[i])]
        pivots.append(j)
        i += 1
        if i == len(a):
            break
    return a, pivots


def product(A, x):
    return [sum((F(v)*F(w) for v,w in zip(row,x)), F(0)) for row in A]


def main():
    (DATA / 'hasil_validasi_07.json').unlink(missing_ok=True)
    spec_path = DATA / 'spec_buku_07.json'
    old = spec_path.read_bytes()
    spec = build()
    assert spec_path.read_bytes() == old, 'Builder tidak idempoten'
    content = render(spec)
    target = ROOT / TARGET / 'Blueprint Buku 07.md'
    assert target.read_text() == content, 'Target tidak sama dengan hasil pipeline'
    assert render(spec) == render(spec), 'Renderer tidak deterministik'
    source_ids = {s['id'] for s in json.loads((DATA/'sumber_riset.json').read_text())['sumber']}
    count = check_spec(spec)
    assert len(spec['chapters']) == 19 and count == 104
    assert all(set(c['sources']) <= source_ids for c in spec['chapters'])
    for c in spec['chapters']:
        for sub in c['subchapters']:
            assert set(sub['research_ids']) <= source_ids
    # Later books may now be built: require exact render/spec synchronization,
    # otherwise preserve their untouched original stubs. This does not relax schema validation.
    for n in range(8,12):
        path = ROOT / TARGET / f'Blueprint Buku {n:02}.md'
        later_spec=DATA / f'spec_buku_{n:02}.json'
        if later_spec.exists():
            later=json.loads(later_spec.read_text())
            check_spec(later)
            assert path.read_text()==render(later)
        else:
            original = subprocess.check_output(['git','show','ce04c38:'+str(path.relative_to(ROOT))],cwd=ROOT)
            assert path.read_bytes() == original
    # Export parses visible target content and preserves hidden source metadata.
    exported = DATA / 'export_buku_07.json'
    subprocess.run([sys.executable, '-m', 'blueprint_tools', 'export', str(target),
                    '--buku', '7', '--keluar', str(exported)], check=True, cwd=Path(__file__).resolve().parent)
    assert json.loads(exported.read_text()) == spec
    changed=content.replace('Pembaca mampu membedakan persamaan linear dari persamaan nonlinear.',
                            'Pembaca mampu mengklasifikasi persamaan menurut linearitas variabelnya.', 1)
    parsed=parse_target(changed,spec)
    assert render(parsed)==changed and parsed!=spec
    assert parsed['metadata']==spec['metadata']
    # Validator must reject invalid source instead of repairing or relaxing constraints.
    bad_specs = []
    x=deepcopy(spec); x['chapters']=x['chapters'][:17]; bad_specs.append(x)
    x=deepcopy(spec); x['chapters'][0]['subchapters']=x['chapters'][0]['subchapters'][:4]; bad_specs.append(x)
    x=deepcopy(spec); del x['chapters'][0]['subchapters'][0]['brief']['Tujuan']; bad_specs.append(x)
    x=deepcopy(spec); x['chapters'][0]['subchapters'][0]['brief']['Tujuan']=''; bad_specs.append(x)
    x=deepcopy(spec); x['chapters'][0]['subchapters'][0]['research_ids']=[]; bad_specs.append(x)
    x=deepcopy(spec); x['chapters'][0]['subchapters'][1]['title']=x['chapters'][0]['subchapters'][0]['title']; bad_specs.append(x)
    x=deepcopy(spec); x['chapters'][0]['sources']=['R02-TIDAK-ADA']; bad_specs.append(x)
    x=deepcopy(spec); x['chapters'][0]['subchapters'][1]['note']=x['chapters'][0]['subchapters'][0]['note']; bad_specs.append(x)
    for bad in bad_specs:
        try:
            check_spec(bad)
        except AssertionError:
            pass
        else:
            raise AssertionError('Validator menerima spec rusak')
    cases = json.loads((DATA/'contoh_angka_07.json').read_text())['kasus']
    checks = 0
    for case in cases:
        A,b=case['A'],[F(v) for v in case['b']]
        assert len(A)==len(b) and len({len(row) for row in A})==1
        n=len(A[0]); rank=len(rref(A)[1])
        augmented=[row+[v] for row,v in zip(A,b)]
        rank_aug=len(rref(augmented)[1])
        assert rank == case['rank_A'], case['nama']; checks+=1
        consistent=(rank==rank_aug)
        assert consistent == case['konsisten'],case['nama']; checks+=1
        if not consistent:
            continue
        p=case['partikular']; directions=case['arah']
        assert p is not None and len(p)==n
        assert product(A,p)==b,case['nama']; checks+=1
        assert len(directions)==n-rank,case['nama']; checks+=1
        assert len(rref(directions)[1])==len(directions),case['nama']; checks+=1
        for direction in directions:
            assert len(direction)==n and product(A,direction)==[F(0)]*len(A),case['nama']; checks+=1
        # Together Ap=b, independent null directions, and n-r directions establish
        # a complete affine solution set, not merely several passing samples.
        for rejected in case['kandidat_ditolak']:
            assert product(A,rejected)!=b; checks+=1
    # RREF is invariant under three legal row operations, even in inconsistent cases.
    for case in cases:
        M=[[F(v) for v in row]+[F(b)] for row,b in zip(case['A'],case['b'])]
        expected=rref(M)[0]
        changed=deepcopy(M); changed[0]=[3*v for v in changed[0]]
        assert rref(changed)[0] == expected; checks+=1
        if len(M)>1:
            changed[0],changed[1]=changed[1],changed[0]
            changed[1]=[u+2*v for u,v in zip(changed[1],changed[0])]
            assert rref(changed)[0] == expected; checks+=1
    # Additional numerical statements not expressed as coefficient systems.
    assert 3*F(333,1000)-1 == -F(1,1000); checks+=1
    assert F(1,1000)*999-1 == -F(1,1000) and 999-1000==-1; checks+=1
    assert F(1,5)*6+F(1,2)*4==F(16,5); checks+=1
    assert -10<0 and F(1,5)*(-10)+F(1,2)*20==8; checks+=1
    for t in [-1,0,3,7,8]:
        f=[7-t,5+t,t]
        assert (all(v>=0 for v in f)) == (0<=t<=7); checks+=1
    for t in [-1,0,3,7,10,11]:
        assert (t>=0 and 10-t>=0)==(0<=t<=10); checks+=1
    # Parameter-reparameterization identity is linear; check coefficient and constant terms.
    assert (3-2*1, -2*2)==(1,-4) and (1+1,2)==(2,2); checks+=1
    report = {'status':'PASS','target_uji_buku':7,
              'buku_dibangun':[n for n in range(7,12) if (DATA/f'spec_buku_{n:02}.json').exists()],
              'buku_belum_dibangun':[n for n in range(7,12) if not (DATA/f'spec_buku_{n:02}.json').exists()],
              'jumlah_bab':len(spec['chapters']), 'jumlah_subbab_dan_brief':count,
              'sebaran_subbab':[len(c['subchapters']) for c in spec['chapters']],
              'catatan_kosong':sum(not c['note'].strip() for c in spec['chapters']) +
                                sum(not s['note'].strip() for c in spec['chapters'] for s in c['subchapters']),
              'label_wajib_kosong':sum(not v.strip() for c in spec['chapters'] for s in c['subchapters'] for v in s['brief'].values()),
              'kasus_sistem_rasional':len(cases), 'pemeriksaan_numerik':checks, 'meleset':0,
              'spec_rusak_ditolak':len(bad_specs), 'export_roundtrip_identik':True, 'export_membaca_isi_target':True,
              'target_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
              'batas_uji':['Tidak mengklaim semua pembuktian atau semua kalimat matematika telah diverifikasi otomatis.',
                          'Cabang parameter diuji pada nilai acuan; argumen umum ada dalam reduksi simbolik Brief.',
                          'Audit substantif independen dan pratinjau EPUB/Logseq belum dilakukan.',
                          'Variasi jumlah Bab seluruh rumpun belum dapat diuji sampai Buku 09–11 dibangun.']}
    (DATA/'hasil_validasi_07.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
