"""Perbaikan sumber field dari snapshot audit; tidak mengubah baseline pra-build."""
import re
import subprocess
import bangun_r05 as b
AUDITED='7c8b30d30f182f210dfccc4acec05855d9ef5f3a'
PAT=r'B(?:23|24)-\d{2}[A-G]'

def main():
 rows={};files={};chapters={}
 for n in b.BOOKS:
  p=b.D/f'field_brief_buku_{n}.txt'
  text=subprocess.check_output(['git','show',AUDITED+':'+str(p.relative_to(b.ROOT))],cwd=b.ROOT,text=True)
  lines=text.splitlines();files[n]=(p,lines);c=j=0
  for i,line in enumerate(lines):
   if line.startswith('@ '):c+=1;j=0;chapters[(n,c)]=i;continue
   if not line:continue
   uid=f'B{n}-{c:02}{chr(65+j)}';j+=1;rows[uid]={'n':n,'line':i,'a':line.split('|')}
 def a(uid):return rows[uid]['a']
 def expand(text):
  def ran(m):return ','.join(m[1]+chr(i) for i in range(ord(m[2]),ord(m[3])+1))
  text=re.sub(r'(B(?:23|24)-\d{2})([A-G])[–−-]([A-G])\b',ran,text)
  def chapter(m):return ','.join(uid for uid in rows if uid.startswith(m[0]))
  return re.sub(r'B(?:23|24)-\d{2}(?![\dA-G])',chapter,text)
 # Explicit curriculum decision: no unprovided general maximal-existence theorem.
 p,lines=files[23];i=chapters[(23,15)];lines[i]='@ Rank finite free melalui maximal ideal yang tersedia|Rute bukti membandingkan basis melalui satu maximal ideal yang diasumsikan tersedia; tidak membuktikan existence untuk semua ring nonnol.|R komutatif ber-1 nonnol dengan maximal ideal p yang diberikan atau diketahui eksplisit; contoh Z dengan p=2Z. Keberadaan untuk ring nonnol arbitrary memerlukan lemma Zorn di luar cakupan.'
 a('B23-15A')[2]='membuktikan R^m≅R^n memaksa m=n untuk R yang dilengkapi maximal ideal p melalui quotient koordinat'
 a('B23-15A')[4]='Diberikan maximal ideal p⊊R; (R^m)/pR^m≅(R/p)^m, dengan R/p field menurut B18-18B.'
 a('B23-15A')[5]='Iso linear dan inversnya membawa pR^m tepat ke pR^n; turunkan iso quotient lalu gunakan dimensi finite ruang vektor. Maximal ideal p merupakan data hipotesis, bukan hasil existence yang diambil dari Buku18.'
 a('B23-15A')[7]='R komutatif ber-1 nonnol dengan maximal ideal p yang tersedia. Bukti memakai maximal ideal; existence untuk setiap ring nonnol arbitrary memerlukan lemma Zorn di luar cakupan. B18-18B hanya memberi criterion quotient field bila p sudah maximal.'
 a('B23-15A')[8]='Alat B23-12G,B23-07C dan B18-18B untuk quotient oleh ideal yang sudah maximal; dipakai B23-15B.'
 a('B23-15B')[4]='Untuk R dengan maximal ideal p yang tersedia, F≅R^n dengan n finite mempunyai rank_R F=n, invariant melalui B23-15A.'
 a('B23-15B')[7]='Konteks R komutatif ber-1 nonnol dengan maximal ideal yang tersedia; tidak memberi rank=jumlah generator minimal untuk modul arbitrary atau mengimpor existence umum.'
 a('B23-15B')[8]='Alat B23-15A,B23-11D; dipakai B23-15C dan B23-15D.'
 for uid in ['B23-15C','B23-15D']:
  a(uid)[7]+=' Konvensi rank dari B23-15B hanya dipakai untuk R dengan maximal ideal yang tersedia.'
 a('B23-17C')[7]+=' Definisi fg/fp dan fp⇒fg ini tidak memakai rank atau existence maximal ideal.'
 # Fix misleading use claims instead of inventing dependencies.
 a('B23-11D')[8]='Alat B23-02B,B23-09C,B23-06C; dipakai B23-15B.'
 a('B23-01A')[8]='Bekal grup aditif Buku12 dan fungsi; menyiapkan B23-01B dan B23-01D.'
 a('B23-06E')[8]='Alat B23-06A,B23-06B; bukti lengkap menyusul di B23-07C dan B23-07E.'
 a('B23-07C')[8]='Alat B23-07B dan B23-01; dipakai B23-07E.'
 a('B23-07E')[8]='Alat B23-06E,B23-07C,B23-06C; dipakai B23-09C dan B23-16B.'
 a('B23-14C')[8]='Alat B23-10C dan B23-03A; latihan mandiri pewarisan torsion-free.'
 a('B23-12D')[8]='Alat B23-12C dan B23-05C; orientasi perbandingan dengan perubahan data presentasi B23-17E, bukan alat proof operasi invertibel.'
 a('B24-04C')[8]='Alat B24-03A,B24-04B; dipakai B24-04E.'
 # Make material reciprocity substantive, not just references.
 a('B23-12C')[5]+=' Dengan struktur Hom pada B23-05E, nyatakan pula bijeksi penentuan citra basis Hom_R(R^(S),M)≅M^S sebagai kamus data, tanpa teori functor.'
 a('B23-16C')[5]+=' Hubungkan kernel ini dengan fiber homogen B23-06D; solusi nonhomogen memakai translasi oleh satu solusi.'
 a('B23-16A')[7]+=' B23-12E memberi penutup bebas R^(M) untuk setiap modul; R^n di unit ini hanya kasus finite generating set.'
 a('B23-17A')[5]+=' Dahului kasus finite dengan B23-12E: setiap M adalah quotient R^(S)/K untuk suatu himpunan S dan submodul K; S dan generator K tidak harus finite. Matriks finite memodelkan kasus kedua data finite.'
 a('B23-17A')[7]+=' Presentasi umum boleh berindeks infinite melalui B23-12E; presentasi finite bukan syarat semua modul mempunyai penutup bebas.'
 a('B23-17A')[8]='Alat B23-12E,B23-06B,B23-16B; dipakai B23-17B.'
 a('B23-16B')[7]+=' Untuk modul arbitrary gunakan penutup bebas berindeks himpunan dari B23-12E, bukan mengasumsikan generator finite.'
 a('B24-09C')[8]='Alat B24-09B,B23-17C,B23-12D,B23-12E; perbandingan dengan B24-04E.'
 a('B24-12E')[6]+=' Pakai B24-08D untuk mengingat bahwa quotient ini dapat Noetherian walau mempunyai nol-pembagi; Noetherian tidak menyelamatkan criterion primer.'
 # Canonical machine-readable slots. Forward consumers vs orientation are distinct.
 links={}
 for uid,row in rows.items():
  text=expand(row['a'][8]);parts=text.split(';',1);head=parts[0].strip();tail=parts[1].strip().rstrip('.') if len(parts)>1 else ''
  head=re.sub(r'^(Alatnya|Alat|Memakai|Bekal:?|Menggabungkan|Prasyarat)\s*','',head).strip().rstrip('.')
  consumers=[];orient='';note=''
  refs=re.findall(PAT,tail)
  if re.match(r'(?i)^(dipakai|digunakan|menyiapkan|menjadi pembanding)\b',tail):
   consumers=[x for x in refs if x>uid];back=[x for x in refs if x<=uid]
   if back:orient='Perbandingan atau pembacaan kembali: '+', '.join(back)+'.'
   if not refs:note=tail+'.'
  elif refs:orient=tail+'.'
  elif tail:note=tail+'.'
  links[uid]={'head':head,'consumers':list(dict.fromkeys(consumers)),'orient':orient,'note':note}
 # All declared consumer edges receive an explicit source ID in Alat.
 added=[]
 for uid,l in links.items():
  for target in l['consumers']:
   assert target in links,(uid,target)
   if uid not in re.findall(PAT,links[target]['head']):
    links[target]['head']+=', '+uid;added.append([uid,target])
 # Explicit general presentation link even when not previously claimed as consumer.
 for target,source in [('B23-17A','B23-12E'),('B24-09C','B23-12E')]:
  if source not in re.findall(PAT,links[target]['head']):links[target]['head']+=', '+source
 for uid,l in links.items():
  out=['Alat: '+l['head'].rstrip('.')+'.','Pemakai: '+(', '.join(l['consumers']) if l['consumers'] else 'tidak dinyatakan')+'.']
  out+=['Orientasi: '+(l['orient'] or 'tidak dinyatakan.'),'Catatan: '+(l['note'] or 'tidak dinyatakan.')]
  a(uid)[8]='; '.join(out)
 for uid,row in rows.items():files[row['n']][1][row['line']]='|'.join(row['a'])
 for p,lines in files.values():p.write_text('\n'.join(lines)+'\n')
 b.dump(b.D/'perubahan_tautan_audit_r05.json',{'audit_commit':AUDITED,'status':'PERBAIKAN_EXECUTOR_MENUNGGU_AUDITOR','backlinks_added':added,'policy':'Alat/Pemakai/Orientasi/Catatan; Pemakai hanya arah ke depan; rujukan balik/preview bukan dependensi. Tidak memaksa simetri semua Alat, hanya setiap klaim Pemakai.','removed_or_reclassified':['B23-11D→14D diganti15B','B23-15B→17C dihapus;17C tidak memakai rank','B23-06E→09C dihapus;07E pemilik proof','B23-07C→06E diganti07E','B23-14C→14D dihapus: proof Q nonfree tidak memakai pewarisan submodul','B23-12D→17E orientasi, bukan alat proof invertible operations','B24-04C→07C dihapus: Hilbert coefficient proof tidak memakai theorem submodule finite','Klaim target sebelumnya menjadi orientasi pembacaan kembali, bukan dependency maju']})
 print('Backlinks added',len(added))

if __name__=='__main__':main()
