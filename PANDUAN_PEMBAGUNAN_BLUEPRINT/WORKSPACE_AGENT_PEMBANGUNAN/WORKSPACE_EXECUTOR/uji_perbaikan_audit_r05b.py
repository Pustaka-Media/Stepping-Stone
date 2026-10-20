"""Regresi R05b-L2-01: dua butir sasaran dan aturan global bentuk Poin."""
from copy import deepcopy
import json
import re
import subprocess
import bangun_r05_25_27 as b
from perbaiki_audit_r05b import AUDITED,main as repair

def original(path):return subprocess.check_output(['git','show',AUDITED+':'+str(path.relative_to(b.ROOT))],cwd=b.ROOT)
def run():
 b.validate();ss=b.specs();b.check(ss)
 units={u['id']:u for s in ss for c in s['chapters'] for u in c['units']}
 assert '• Kasus ekstrem I=0 dan I=R' in units['B25-14B']['brief']['Poin bahasan']
 assert '• Kasus ekstrem D(1)=Spec R dan D(0)=∅' in units['B25-15A']['brief']['Poin bahasan']
 point_count=0;changed_units=[];changed_points=0
 for s in ss:
  old=json.loads(original(b.D/f'spec_buku_{s["number"]}.json'))
  for c in old['chapters']:
   for u in c['units']:
    current=deepcopy(units[u['id']]);old_points=u['brief']['Poin bahasan'];new_points=current['brief']['Poin bahasan']
    assert len(old_points.split(';'))==len(new_points.split(';'))
    point_count+=len(new_points.split(';'));b.check_points(new_points,u['id'])
    if old_points!=new_points:changed_units.append(u['id'])
    changed_points+=sum(a!=c for a,c in zip(old_points.split(';'),new_points.split(';')))
    current['brief']['Poin bahasan']=old_points
    assert current==u,('non-Poin unit changed',u['id'])
  for c in s['chapters']:
   for u in c['units']:assert not re.search(r'\bExtreme\b',u['brief']['Poin bahasan'])
 assert changed_points==332 and len(changed_units)==219
 rejected=[]
 for invalid in ['• Extreme','• Open','• Kernel','•','• ...','• -','• ! ?']:
  try:b.check_points(invalid,'MUTANT')
  except AssertionError:rejected.append(invalid)
  else:raise AssertionError('invalid point accepted: '+invalid)
 for valid in ['• Kernel peta','• Kasus ekstrem I=0 dan I=R','• ∅','• x=0','• A→B']:
  assert b.check_points(valid,'POSITIVE')
 z=deepcopy(ss);z[0]['chapters'][13]['units'][1]['brief']['Poin bahasan']='• Containment ideal; • Arah terbalik; • Extreme'
 try:b.check(z)
 except AssertionError:rejected.append('old B25-14B rejected by integrated build validator')
 else:raise AssertionError('old Extreme passed integrated validator')
 paths=[b.D/f'field_brief_buku_{n}.txt' for n in b.BOOKS]
 before={str(p):b.sha(p) for p in paths};repair();assert before=={str(p):b.sha(p) for p in paths};b.validate()
 # Preserve old verification hashes/review/source/baseline exactly, not re-sign old review.
 historical=b.D/'hasil_pembangunan_r05_25_27_fase_awal.json';assert historical.read_bytes()==original(b.D/'hasil_pembangunan_r05_25_27.json')
 for name in ['review_authoring_r05_25_27.json','baseline_pembangunan_r05_25_27.json','sumber_pembangunan_r05_25_27.json']:
  p=b.D/name;assert p.read_bytes()==original(p)
 result={'phase':'PERBAIKAN_AUDIT_R05b_L2_01','audited_commit':AUDITED,'status':'PASS_LOKAL_MENUNGGU_AUDITOR','briefs_checked':len(units),'points_checked':point_count,'changed_points':changed_points,'changed_briefs':len(changed_units),'untouched_briefs':len(units)-len(changed_units),'only_brief_field_changed':'Poin bahasan','all_other_unit_fields_identical':True,'negative_cases_rejected':rejected,'positive_cases':5,'repair_field_idempotent':True,'historical_report_preserved':historical.name,'protected':b.protected(),'target_hashes':{str(s['number']):b.sha(b.ROOT/s['target']) for s in ss},'limits':'Word/symbol guard checks form only; it does not prove completeness of meaning or mathematical correctness.'}
 b.dump(b.D/'hasil_perbaikan_audit_r05b.json',result)
 b.dump(b.D/'review_perbaikan_audit_r05b.json',{'phase':'REVIEW_EKSPANSI_POIN_EXECUTOR','audited_commit':AUDITED,'finding':'R05b-L2-01','decisions':['B25-14B dan15A menyebut kasus ekstrem eksplisit dari definisi yang sudah tersedia.','332 butir satu-token pada219 Brief diekspansi dengan kamus terminologi dan overrides konteks, bukan dianggap332 bukti terpotong.','Overrides membedakan basis opens dari basis modul, independence algebraic dari independence resolusi/lift, domain peta dari ring domain, serta inverse unsur dari peta invers.','Tidak mengubah definisi/proof/contoh/Tujuan/Keterkaitan atau jumlah Poin.','Review awal tetap snapshot audited_commit, bukan klaim review baru seluruh299 Brief.'],'source_hashes':{str(n):b.sha(b.D/f'field_brief_buku_{n}.txt') for n in b.BOOKS},'target_hashes':result['target_hashes'],'change_manifest':'perubahan_butir_audit_r05b.json','status':'DITANGANI_EXECUTOR_MENUNGGU_AUDITOR'})
 print('PASS repair',point_count,'points;',changed_points,'expanded;',len(rejected),'negative cases')
if __name__=='__main__':run()
