"""Regresi tujuh temuan R04; tidak menetapkan kelulusan Auditor."""
from collections import Counter
import hashlib
import json
import re
import subprocess
import bangun_r04 as b

specs=[b.fields(n) for n in b.BOOKS];units=b.check_all(specs)
old=json.loads(subprocess.check_output(['git','show','9a5146a:'+str((b.D/'hasil_validasi_riset_r04.json').relative_to(b.ROOT))],cwd=b.ROOT,text=True))
now=json.loads((b.D/'hasil_validasi_riset_r04.json').read_text())
assert {k:now[k] for k in old}==old,'Nilai historis ditimpa'
assert set(now)-set(old)=={'konteks_snapshot'}
assert now['konteks_snapshot']['fase']=='PRA_PEMBANGUNAN'
assert now['konteks_snapshot']['commit_berlaku'].startswith('63ae16a')
for n in b.BOOKS:
    baseline=json.loads((b.D/'baseline_pembangunan_r04.json').read_text())['buku'][str(n)]
    assert hashlib.sha256(baseline['isi_asli'].encode()).hexdigest()==baseline['sha256']

proc=units['B18-13F']['brief']['Rumus & prosedur']
assert 'r=f−qd=(1−qu)f−qvg' in proc and 'deg r<deg d' in proc
assert 'invers leading coefficient' in proc and 'monik' in proc and 'minimum' in proc
proc=units['B18-19G']['brief']['Rumus & prosedur']
assert 'u_k+v_k=1' in proc and 'I_k+I_n=R' in proc and 'e+(1−e)=1' in proc
# Pemeriksaan exact saksi induksi tiga ideal integer, bukan proof CRT umum.
assert 6%3==0 and 16%4==0 and 6%5==16%5==1
assert (6*16)%12==0 and (1-6*16)%5==0
lengths=Counter(len(u['brief']['Poin bahasan'].split('. Rujukan:')[0].split('; • ')) for u in units.values())
assert set(lengths)=={3,4,5} and sum(lengths.values())==195
assert 'B18-05B' in units['B18-18E']['brief']['Keterkaitan']
first=lambda r:units[r]['brief']['Keterkaitan'].split(';')[0]
assert first('B18-03D')!=first('B18-11A')
assert first('B18-09A')!=first('B18-15A')
incoming=set()
for u in units.values():
    t=u['brief']['Keterkaitan']
    assert not re.search(r'B(?:17|18)-\d{2}[A-G](?:/[A-G]|–[A-G])',t),'ID singkat belum diperluas'
    incoming.update(re.findall(r'B(?:17|18)-\d{2}[A-G]',t))
terminal=[]
for ref,u in units.items():
    if ref not in incoming:
        assert any(word in u['brief']['Keterkaitan'].lower() for word in ['mandiri','menutup bab']),ref
        terminal.append(ref)
assert 'definisi ini mengikat buku19' in units['B18-17B']['brief']['Batas & asumsi'].lower()
readme=(b.W/'README_STATUS_R04.md').read_text()
assert 'bukan jalur export/renderer independen' in readme
report=json.loads((b.D/'hasil_pembangunan_r04.json').read_text())
assert 'bukan jalur renderer atau export independen' in report['batas_klaim']
# Spec/export memang sama; parser dibekali seed metadata, bukan implementasi kedua.
for n in b.BOOKS:assert (b.D/f'spec_buku_{n}.json').read_bytes()==(b.D/f'export_buku_{n}.json').read_bytes()
source_paths=[b.D/f'field_brief_buku_{n}.txt' for n in b.BOOKS]+[b.D/'hasil_validasi_riset_r04.json']
before=[b.sha(p) for p in source_paths]
subprocess.check_call(['python',str(b.W/'perbaiki_audit_r04.py')],cwd=b.ROOT)
assert before==[b.sha(p) for p in source_paths],'Patch authoring tidak idempoten'
b.validate()
b.dump(b.D/'hasil_perbaikan_audit_r04.json',{'status':'PASS_LOKAL_MENUNGGU_AUDITOR','temuan':['R04-L1-01','R04-L1-02','R04-L2-01','R04-L2-02','R04-L2-03','R04-L2-04','R04-L2-05'],'nilai_historis_lama_tetap':True,'pola_poin':dict(lengths),'terminal_tanpa_rujukan_masuk':terminal,'batas':'Graf menghitung semua ID eksplisit, termasuk yang menyatakan perbandingan atau bukan prasyarat; bukan bukti dependensi semantik. Terminal diperiksa peran mandirinya; penilaian ulang Auditor tetap diperlukan. Pembuka Tujuan tetap seragam. Export identik dengan spec menggunakan metadata seed; hanya idempotensi, bukan jalur independen. Buku19–22 tetap belum dibangun.'})
print('PASS REGRESI LOKAL R04; poin',dict(lengths),'terminal',len(terminal))
