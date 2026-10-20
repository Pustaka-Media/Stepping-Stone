"""Syntax/roundtrip/negative guards dan exact fixtures,bukan audit independen."""
from copy import deepcopy
from pathlib import Path
import json,subprocess,sys
import bangun_r06_lanjutan as b
from fixture_r06_lanjutan import run
# Generic nested-layout parser already used in R04; its original module is unchanged.
from uji_r04_lanjutan import parse

def main():
 ss,g=b.validate();rejected=[]
 for s in ss:parse((b.ROOT/s['target']).read_text(),s)
 def bad(name,f):
  z=deepcopy(ss);f(z)
  for s in z:
   for c in s['chapters']:
    if all('Tujuan' in u['brief'] for u in c['units']):c['outcomes']=[u['brief']['Tujuan'] for u in c['units']]
  try:b.check(z)
  except (AssertionError,KeyError,IndexError):rejected.append(name)
  else:raise AssertionError('mutant accepted '+name)
 def setlinks(z,uid,tools=None,users=None):
  u={v['id']:v for s in z for c in s['chapters'] for v in c['units']}[uid];parts=u['brief']['Keterkaitan'].split('; ')
  if tools is not None:u['tools']=tools;parts[0]='Alat: '+(', '.join(tools) or 'bekal metadata buku')
  if users is not None:u['users']=users;parts[1]='Pemakai: '+(', '.join(users) or 'tidak dicatat')
  u['brief']['Keterkaitan']='; '.join(parts)
 def forward(z):
  setlinks(z,'B29-01A',tools=['B33-22E']);setlinks(z,'B33-22E',users=['B29-01A'])
 bad('bab_duplicate',lambda z:z[0]['chapters'][1].update(title=z[0]['chapters'][0]['title']))
 bad('metadata_hilang',lambda z:z[0]['metadata'].pop('pengayaan'))
 bad('sumber_palsu',lambda z:z[0]['chapters'][0]['evidence'].update(source_ids=['SUMBER_PALSU']))
 bad('label_hilang',lambda z:z[0]['chapters'][0]['units'][0]['brief'].pop('Tujuan'))
 bad('batas_asli_salah',lambda z:z[0].update(original_bounds='lain'))
 bad('catatan_kosong',lambda z:z[0]['chapters'][0].update(note=''))
 bad('subbab_kurang',lambda z:z[0]['chapters'][0].update(units=[]))
 bad('bab_kurang',lambda z:z[0].update(chapters=z[0]['chapters'][:17]))
 bad('id_palsu',lambda z:z[0]['chapters'][0]['units'][0].update(id='B29-99A'))
 bad('poin_truncated',lambda z:z[0]['chapters'][0]['units'][0]['brief'].update({'Poin bahasan':'• Extreme; • Dua slot; • Linear map'}))
 bad('poin_kurang',lambda z:z[0]['chapters'][0]['units'][0]['brief'].update({'Poin bahasan':'• Dua slot; • Linear map'}))
 bad('tujuan_duplicate',lambda z:z[0]['chapters'][0]['units'][1]['brief'].update({'Tujuan':z[0]['chapters'][0]['units'][0]['brief']['Tujuan']}))
 bad('alat_maju',forward)
 bad('backlink_hilang',lambda z:setlinks(z,'B29-01A',users=[]))
 bad('urutan_label',lambda z:z[0]['chapters'][0]['units'][0].update(brief=dict(reversed(list(z[0]['chapters'][0]['units'][0]['brief'].items())))))
 for uid,label,term in b.CONTRACTS:
  def remove(z):
   u={v['id']:v for s in z for c in s['chapters'] for v in c['units']}[uid];u['brief'][label]=u['brief'][label].replace(term,'DIHAPUS')
   for s in z:
    for c in s['chapters']:c['outcomes']=[v['brief']['Tujuan'] for v in c['units']]
  bad('anchor-'+uid,remove)
 for s in ss:
  text=(b.ROOT/s['target']).read_text()
  for name,mut in [('wrapper','<details>\n'+text),('nesting',text.replace('</details>','',1)),('h2',text.replace(f'## Daftar Bab Buku {s["number"]}','## Daftar Bab Buku 99'))]:
   try:parse(mut,s)
   except AssertionError:rejected.append(str(s['number'])+'-'+name)
   else:raise AssertionError(name)
 # CLI rejects foreign path and spec altered without changing its authored seed.
 s=ss[0];sp=b.D/'spec_buku_29.json';original=sp.read_bytes();target_before=b.sha(b.ROOT/s['target'])
 foreign=Path('/home/user/r06_foreign_spec.json');foreign.write_bytes(original)
 def cli(path):return subprocess.run([sys.executable,'-m','blueprint_tools','run',str(path)],cwd=b.W/'pipeline_r06_lanjutan',capture_output=True)
 assert cli(foreign).returncode!=0;rejected.append('CLI-foreign-path')
 try:
  x=json.loads(original);x['chapters'][0]['units'][0]['brief']['Tujuan']='MUTANT';b.dump(sp,x);assert cli(sp).returncode!=0;rejected.append('CLI-edited-spec')
 finally:sp.write_bytes(original)
 assert b.sha(b.ROOT/s['target'])==target_before
 paths=[b.ROOT/s['target'] for s in ss]+[b.D/f'{k}_buku_{s["number"]}.json' for s in ss for k in ['spec','export']]+[b.D/'graf_keterkaitan_r06_29_33.json'];before={str(p):b.sha(p) for p in paths};b.build();assert before=={str(p):b.sha(p) for p in paths}
 cases=json.loads(json.dumps(run(),default=lambda f:{'numerator':f.numerator,'denominator':f.denominator}));b.dump(b.D/'registry_contoh_r06_29_33.json',{'cases':cases,'encoding':'Exact Rational numerator/denominator; JSON dictionary keys stringified,exterior keys bitmasks;chain3 labels0,1,2 with top2;M3/N5 labels0,a,b,c,top encoded0..4.','limits':'Selected finite models and formula evaluations,not all505 examples. Formal associative-word cancellation is a proof schema under word evaluation,not general theorem proving. No Sage/GAP/Lean execution.'})
 result={'status':'PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN','phase':'PEMBANGUNAN_BUKU29_33','baseline_commit':b.baseline()['commit'],'books':{str(s['number']):{'chapters':len(s['chapters']),'briefs':sum(len(c['units']) for c in s['chapters']),'pattern':[len(c['units']) for c in s['chapters']],'target_sha256':b.sha(b.ROOT/s['target']),'cards_sha256':b.sha(b.D/f'cards_buku_{s["number"]}.txt')} for s in ss},'briefs':g['briefs'],'fixtures':len(cases),'negative_mutants_rejected':rejected,'idempotent_files':len(paths),'protected_existing_files':b.protected(),'graph_edges':len(g['edges']),'graph_role':g['role'],'missing_backlinks':g['missing_backlinks'],'forward_tools':g['forward_tools'],'layout_parser':'Reused generic parse in uji_r04_lanjutan.py; no historical tools edited. Syntax equality only.','export_independent':False,'limits':'Not all propositions/examples tested. Manual proof additions still audit objects. Hypothesis anchors lexical,not mathematical theorem prover. Complete pairwise overlap review and independent audit not performed.'}
 b.dump(b.D/'hasil_pembangunan_r06_29_33.json',result);print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
