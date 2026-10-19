"""Buku lanjutan: spec aktif valid + render identik, atau stub asli bila belum dibangun."""
import json
import subprocess
from pathlib import Path
from blueprint_tools.__main__ import check_spec, render, TARGET

WORK=Path(__file__).resolve().parent
ROOT=WORK.parents[2]
DATA=WORK/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_02_ALJABAR_LINIER'

def active_or_stub(n,baseline):
    path=DATA/f'spec_buku_{n:02}.json';target=ROOT/TARGET/f'Blueprint Buku {n:02}.md'
    if path.exists():
        spec=json.loads(path.read_text());assert spec['number']==n
        check_spec(spec);assert target.read_text()==render(spec),f'Buku {n} tak sinkron dengan spec'
        return 'spec_aktif_valid'
    original=subprocess.check_output(['git','show',baseline+':'+str(target.relative_to(ROOT))],cwd=ROOT)
    assert target.read_bytes()==original,f'Stub Buku {n} berubah tanpa spec'
    return 'stub_asli'


def audit_authorized(n, text=None):
    """Exact baseline plus enumerated field changes; never accept arbitrary target/spec edits."""
    manifest=json.loads((DATA/'perubahan_diizinkan_audit_r02.json').read_text())
    target=ROOT/TARGET/f'Blueprint Buku {n:02}.md'
    expected=subprocess.check_output(['git','show',manifest['baseline']+':'+str(target.relative_to(ROOT))],cwd=ROOT).decode()
    inventory=json.loads(subprocess.check_output(['git','show',manifest['baseline']+':'+str((DATA/'inventaris_audit_r02.json').relative_to(ROOT))],cwd=ROOT))
    positions={e['id']:e['baris_summary']-1 for e in inventory['brief']}
    lines=expected.splitlines()
    for row in manifest['perubahan']:
        if row['buku']==n:
            start=positions[f"B{n:02}-{row['ref']}"]
            end=next(i for i in range(start,len(lines)) if lines[i]=='</details>')
            matches=[i for i in range(start,end) if lines[i]==row['sebelum']]
            assert len(matches)==1
            lines[matches[0]]=row['sesudah']
    expected='\n'.join(lines)+'\n'
    assert (target.read_text() if text is None else text)==expected,f'Buku {n}: perubahan di luar field temuan yang diizinkan'
    active_or_stub(n,manifest['baseline'])
    return True
