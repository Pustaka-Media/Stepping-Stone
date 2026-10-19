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
