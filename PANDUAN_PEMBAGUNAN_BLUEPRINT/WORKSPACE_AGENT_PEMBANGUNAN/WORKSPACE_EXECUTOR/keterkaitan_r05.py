"""Graf deklaratif Keterkaitan R05. Tidak menyimpulkan dependensi dari isi proof."""
import re
ID=r'B(?:23|24)-\d{2}[A-G]'
def slots(text):
 m=re.fullmatch(r'Alat: (.+); Pemakai: (.+); Orientasi: (.+); Catatan: (.+)',text)
 assert m,('format keterkaitan',text)
 return dict(zip(['Alat','Pemakai','Orientasi','Catatan'],m.groups()))
def check_graph(specs):
 units={u['id']:u for s in specs for c in s['chapters'] for u in c['units']}
 parsed={uid:slots(u['brief']['Keterkaitan']) for uid,u in units.items()}
 edges=[]
 for uid,d in parsed.items():
  for ref in re.findall(ID,' '.join(d.values())):assert ref in units,(uid,ref)
  for ref in re.findall(ID,d['Alat']):assert ref<uid,('alat belum tersedia',uid,ref)
  consumers=re.findall(ID,d['Pemakai'])
  assert consumers or d['Pemakai']=='tidak dinyatakan.',('pemakai tidak eksplisit',uid)
  for ref in consumers:
   assert uid<ref,('pemakai mundur',uid,ref)
   assert uid in re.findall(ID,parsed[ref]['Alat']),('klaim pemakai tanpa sumber balik',uid,ref)
   edges.append([uid,ref])
 return {'units':len(units),'consumer_edges':edges,'backlinks_missing':0,'forward_tools':0,'scope':'Simetri setiap Pemakai→Alat, bukan semua Alat→Pemakai. Orientasi bukan prasyarat.'}
