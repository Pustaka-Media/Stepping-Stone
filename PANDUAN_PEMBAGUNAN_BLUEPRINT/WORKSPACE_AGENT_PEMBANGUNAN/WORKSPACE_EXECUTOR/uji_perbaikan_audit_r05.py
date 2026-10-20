"""Regresi lima temuan audit R05; hasil lokal, bukan keputusan Auditor."""
from copy import deepcopy
import json
import re
import subprocess
import bangun_r05 as b
from keterkaitan_r05 import slots,check_graph,ID
from perbaiki_audit_r05 import AUDITED,main as repair

def run():
 b.validate();ss=[b.fields(n) for n in b.BOOKS]
 units={u['id']:u for s in ss for c in s['chapters'] for u in c['units']}
 graph=check_graph(ss)
 def text(uid,key):return units[uid]['brief'][key]
 # Specific mathematical scope/ownership assertions, not an automatic proof checker.
 assert 'maximal ideal p yang tersedia' in text('B23-15A','Batas & asumsi')
 assert 'lemma Zorn di luar cakupan' in text('B23-15A','Batas & asumsi')
 assert 'B18-18B' in slots(text('B23-15A','Keterkaitan'))['Alat']
 assert 'Maximal ideal p merupakan data hipotesis' in text('B23-15A','Rumus & prosedur')
 for uid in ['B23-15B','B23-15C','B23-15D']:
  assert 'maximal ideal' in text(uid,'Batas & asumsi')
 assert 'tidak memakai rank' in text('B23-17C','Batas & asumsi')
 for source,target in [('B23-02B','B23-11D'),('B23-05E','B23-12C'),('B23-06D','B23-16C'),('B23-12E','B23-16A'),('B24-08D','B24-12E'),('B23-12E','B23-17A'),('B23-12E','B24-09C')]:
  assert source in re.findall(ID,slots(text(target,'Keterkaitan'))['Alat'])
 assert 'B23-14D' not in slots(text('B23-11D','Keterkaitan'))['Pemakai']
 assert 'B23-15B' in slots(text('B23-11D','Keterkaitan'))['Pemakai']
 assert 'S dan generator K tidak harus finite' in text('B23-17A','Rumus & prosedur')
 assert 'berindeks infinite' in text('B23-17A','Batas & asumsi')
 e=slots(text('B23-06E','Keterkaitan'))
 assert 'B23-07C' not in e['Alat'] and 'B23-07C' in e['Orientasi'] and 'B23-07E' in e['Orientasi']
 # Preserve cosmetic substance: no random Poin or goal variation.
 for n in b.BOOKS:
  old=json.loads(subprocess.check_output(['git','show',AUDITED+':'+str((b.D/f'spec_buku_{n}.json').relative_to(b.ROOT))],cwd=b.ROOT,text=True))
  for c in old['chapters']:
   for u in c['units']:
    assert u['brief']['Poin bahasan']==text(u['id'],'Poin bahasan')
    if u['id']!='B23-15A':assert u['brief']['Tujuan']==text(u['id'],'Tujuan')
 rejected=[]
 def reject(name,mutate):
  z=deepcopy(ss);lookup={u['id']:u for s in z for c in s['chapters'] for u in c['units']};mutate(lookup)
  try:check_graph(z)
  except AssertionError:rejected.append(name)
  else:raise AssertionError('mutant lolos: '+name)
 def replace(u,uid,old,new):u[uid]['brief']['Keterkaitan']=u[uid]['brief']['Keterkaitan'].replace(old,new)
 reject('backlink_material_hilang',lambda u:replace(u,'B23-11D','B23-02B,',''))
 reject('pemakai_palsu',lambda u:replace(u,'B23-02B','Pemakai: B23-11D','Pemakai: B24-19F'))
 reject('alat_maju_06E',lambda u:replace(u,'B23-06E','Alat: B23-06A','Alat: B23-07C,B23-06A'))
 reject('awalan_tidak_baku',lambda u:replace(u,'B23-01C','Alat:','Alatnya:'))
 reject('id_pemakai_tidak_ada',lambda u:replace(u,'B23-02B','Pemakai: B23-11D','Pemakai: B23-99A'))
 reject('pemakai_mundur',lambda u:replace(u,'B23-02B','Pemakai: B23-11D','Pemakai: B23-01A'))
 reject('pemakai_tanpa_id',lambda u:replace(u,'B23-02B','Pemakai: B23-11D','Pemakai: bab basis'))
 paths=[b.D/f'field_brief_buku_{n}.txt' for n in b.BOOKS]
 before={str(p):b.sha(p) for p in paths};repair();assert before=={str(p):b.sha(p) for p in paths}
 b.validate()
 historical=b.D/'hasil_pembangunan_r05_fase_awal.json'
 assert historical.read_bytes()==subprocess.check_output(['git','show',AUDITED+':'+str((b.D/'hasil_pembangunan_r05.json').relative_to(b.ROOT))],cwd=b.ROOT)
 # Historical baseline/review/source ledgers are not relabeled as new verification.
 for name in ['baseline_pembangunan_r05.json','review_authoring_r05.json','sumber_riset_r05.json','sumber_pembangunan_r05.json']:
  p=b.D/name;assert p.read_bytes()==subprocess.check_output(['git','show',AUDITED+':'+str(p.relative_to(b.ROOT))],cwd=b.ROOT)
 report={'phase':'PERBAIKAN_AUDIT_R05','audit_commit':AUDITED,'status':'PASS_LOKAL_MENUNGGU_AUDITOR','graph':graph,'regression_mutants_rejected':rejected,'original_points_unchanged':196,'original_goals_unchanged':195,'source_field_repair_idempotent':True,'historical_report_preserved':historical.name,'protected_blueprints':b.protected(),'targets':{str(s['number']):b.sha(b.ROOT/s['target']) for s in ss},'scope':'Graf deklaratif dan regresi sasaran; tidak membuktikan isi matematika atau menutup temuan oleh Auditor.'}
 b.dump(b.D/'hasil_perbaikan_audit_r05.json',report)
 b.dump(b.D/'review_perbaikan_audit_r05.json',{'phase':'REVIEW_EXECUTOR_PERBAIKAN','audit_commit':AUDITED,'scope':'Review terarah atas lima temuan, bukan penggantian review seluruh196 Brief pada snapshot awal.','decisions':{'R05-L1-01':'Batasi rank ke ring dengan maximal ideal tersedia;B18-18B hanya criterion quotient field, bukan existence. Zorn di luar cakupan. B23-17C tidak bergantung rank.','R05-L2-01':'48 backlink ditambahkan; klaim yang tidak dipakai proof dihapus/diturunkan jadi orientasi, bukan membuat dependensi palsu. Graph validator terintegrasi build.','R05-L2-02':'16A/16B/17A menyebut penutup bebas umum12E;17A membedakan indeks infinite dan presentasi finite;09C merujuk12E.','R05-L2-03':'06E hanya memakai06A/B;07C/E di Orientasi.','R05-L2-04':'196 Keterkaitan dibakukan empat slot;196 Poin dan195 Tujuan tetap. Tujuan15A hanya diubah untuk hipotesis, bukan variasi kosmetik.'},'field_hashes':{str(n):b.sha(b.D/f'field_brief_buku_{n}.txt') for n in b.BOOKS},'target_hashes':report['targets'],'limits':'Simetri graf bukan proof kebutuhan seluruh Alat. Tidak menyatakan audit independen lulus.'})
 print('PASS repair:',len(graph['consumer_edges']),'edges;',len(rejected),'mutants;',graph['units'],'units')
if __name__=='__main__':run()
