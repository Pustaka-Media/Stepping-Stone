"""Uji struktur dan fixture exact terpilih; bukan pembuktian umum/audit independen."""
from copy import deepcopy
from html.parser import HTMLParser
import html
import re
import subprocess
import bangun_r05 as b
class Nesting(HTMLParser):
 def __init__(self):super().__init__();self.depth=0;self.opens=0;self.summaries=0
 def handle_starttag(self,t,a):
  if t=='details':self.depth+=1;self.opens+=1;assert 1<=self.depth<=3
  if t=='summary':self.summaries+=1;assert 1<=self.depth<=3
 def handle_endtag(self,t):
  if t=='details':assert self.depth>0;self.depth-=1

def inspect(text,s):
 p=Nesting();p.feed(text);assert p.depth==0;total=sum(len(c['units']) for c in s['chapters']);assert p.opens==1+len(s['chapters'])+total and p.summaries==p.opens
 blocks=text.split('**Brief:**\n')[1:];assert len(blocks)==total
 units=[u for c in s['chapters'] for u in c['units']]
 for block,u in zip(blocks,units):
  rows=block.split('</details>',1)[0].strip().splitlines();actual={}
  for row in rows:
   m=re.fullmatch(r'- \*\*(.*?):\*\* (.+)',row);assert m and m[1] not in actual;actual[m[1]]=html.unescape(m[2])
  assert list(actual)==b.LABELS and actual==u['brief']
 assert b.baseline()['buku'][str(s['number'])]['skeleton'].rsplit('</details>',1)[0].rstrip() in text
 return total

def run():
 b.validate();ss=[b.fields(n) for n in b.BOOKS];fixtures=[];mutants=[]
 def exact(name,actual,expected,scope):
  assert actual==expected,(name,actual,expected);fixtures.append({'id':name,'actual':actual,'expected':expected,'scope':scope})
 for s in ss:inspect((b.ROOT/s['target']).read_text(),s)
 # Exhaustive finite example: images allowed for [1] under Z6→Z8.
 exact('B23-16D',[a for a in range(8) if 6*a%8==0],[0,4],'Seluruh8 calon, bukan theorem peta arbitrary')
 exact('B23-17B',len({(a%2,c%3) for a in range(-6,7) for c in range(-6,7)}),6,'Jumlah wakil contoh diagonal')
 exact('B23-06C',[a for a in range(6) if 2*a%6==0],[0,3],'Seluruh6 residu')
 exact('B23-11C',[3-2,2],[1,2],'Koordinat satu contoh')
 exact('B23-16C',[2*3+3*(-2),-2+3],[0,1],'Relation dan witness onto, bukan seluruh kernel')
 exact('B24-11A',[r for r in range(12) if r*8%12==0],[0,3,6,9],'Residues colon integer modulo12')
 exact('B24-11B',[[r for r in range(8) if r*2**n%8==0] for n in (1,2,3)],[[0,4],[0,2,4,6],list(range(8))],'Seluruh8 residu tiap pangkat contoh')
 for a in range(12):
  for c in range(12):
   lhs=(a>=1 and (a>=2 or c>=1));rhs=(a>=2 or (a>=1 and c>=1))
   exact(f'B24-17C-grid-{a}-{c}',lhs,rhs,'Grid144 monomial; proof universal tetap criterion coefficient B24-17B,C')
 # T(a,b)=(0,a), so T²=0 exactly on samples, not a proof of all inputs.
 def operator(pair):return (0,pair[0])
 exact('B23-18A',[operator(operator((a,c))) for a,c in [(1,0),(0,1),(3,-2)]],[(0,0)]*3,'Nilpotent matrix square is separately checked below')
 T=[[0,0],[1,0]];exact('B23-18B',[[sum(T[i][k]*T[k][j] for k in range(2)) for j in range(2)] for i in range(2)],[[0,0],[0,0]],'Exact matrix product over Z, hence all fields via coefficient map')
 def reject(name,fn):
  try:fn()
  except (AssertionError,KeyError,IndexError,TypeError):mutants.append(name)
  else:raise AssertionError('mutant diterima: '+name)
 s=ss[0]
 for name,change in [('label_hilang',lambda z:z['chapters'][0]['units'][0]['brief'].pop('Tujuan')),('peran_palsu',lambda z:z['chapters'][0]['units'][0].update(role='bebas')),('catatan_kosong',lambda z:z['chapters'][0]['units'][0].update(note='')),('batas_asli_berubah',lambda z:z.update(original_bounds='salah')),('poin_kurang',lambda z:z['chapters'][0]['units'][0]['brief'].update({'Poin bahasan':'satu'})),('id_salah',lambda z:z['chapters'][0]['units'][0].update(id='B23-99Z'))]:
  z=deepcopy(s);change(z);reject(name,lambda:b.check(z))
 z=deepcopy(ss);z[0]['chapters'][0]['units'][0]['brief']['Keterkaitan']='B24-99A';reject('link_tidak_ada',lambda:b.check_all(z))
 text=b.render(s);reject('nesting_hilang',lambda:inspect(text.replace('</details>','',1),s));reject('label_target_hilang',lambda:inspect(text.replace('- **Tujuan:**','- **Hilang:**',1),s))
 paths=[b.ROOT/s['target'] for s in ss]+[b.D/f'{kind}_buku_{n}.json' for n in b.BOOKS for kind in ['spec','export']]
 before={str(p):b.sha(p) for p in paths};b.build();assert before=={str(p):b.sha(p) for p in paths}
 # Earlier validators stay byte-identical to the preceding committed phase.
 guards=['bangun_r04.py','uji_pembangunan_r04.py','perbaiki_audit_r04.py','uji_perbaikan_audit_r04.py','validasi_riset_r05.py']
 for name in guards:
  p=b.W/name;original=subprocess.check_output(['git','show',b.baseline()['commit']+':'+str(p.relative_to(b.ROOT))],cwd=b.ROOT);assert original==p.read_bytes()
 b.dump(b.D/'registry_contoh_r05.json',{'coverage':'Subset exact terpilih, bukan seluruh196 contoh/angka. Grid bukan proof universal.','fixtures':fixtures})
 report={'status':'PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN','books':{str(s['number']):{'bab':len(s['chapters']),'brief':b.check(s),'target_sha256':b.sha(b.ROOT/s['target']),'pola':[len(c['units']) for c in s['chapters']]} for s in ss},'fixtures':len(fixtures),'mutants_rejected':mutants,'protected_blueprint_hashes':b.protected(),'historical_tool_guards':guards,'idempotent_files':len(paths),'independent_export':False,'scope':'Struktur dan fixture terpilih; proof umum perlu audit manusia.'}
 b.dump(b.D/'hasil_pembangunan_r05.json',report);print(report)
if __name__=='__main__':run()
