"""Perjelas butir satu-token dari snapshot audit; deterministik dan idempotent."""
import subprocess
import unicodedata
import bangun_r05_25_27 as b
AUDITED='bdd0c3990181fb7a8c55032c07edfdf01b25522a'
# Ekspansi terminologi, bukan penambahan theorem atau variasi acak.
EXPANSIONS='''ACC|Kondisi rantai naik
Absorpsi|Absorpsi multiplier ring
Additivity|Pelestarian penjumlahan
Akar|Akar polynomial
Ambient|Modul tengah
Annihilator|Ideal annihilator unsur
Arah|Arah panah
Augmentasi|Map augmentasi
Basis|Pemilihan basis
Bijection7C|Bijection dari B25-07C
Boundary|Unsur boundary
Certificate|Sertifikat kombinasi ideal
Certificate1|Sertifikat satuan ideal
Characteristic|Syarat characteristic medan
Clearing|Pembersihan denominator
Closure|Sifat penutupan
Codomain|Modul tujuan
Cofinite|Topologi kofinite
Cohomology|Quotient cohomology
Cokernel|Cokernel peta
CokernelZ2|Cokernel isomorfik Z2
Complement|Himpunan komplemen
Complex|Syarat chain complex
Components|Komponen irreducible
Composite|Komposisi peta
Composition|Pelestarian komposisi
Connecting|Connecting homomorphism
Continuity|Kontinuitas peta
Continuous|Peta kontinu
Contradiction|Kontradiksi asumsi
Converse|Pembuktian arah balik
Coordinates|Fungsi koordinat
Counterexample|Contoh penyangkal
Criterion|Kriteria isomorfisme
Crossing|Perpotongan dua garis
Cycle|Unsur cycle
D(2)|Open D(2)
D(3)|Open D(3)
Degree0|Degree nol
Degree1|Degree satu
Denominator|Product denominator
Descend|Peta turun quotient
Diferensial|Peta diferensial
Differential|Peta differential
Differential2|Differential kali2
Disjoint|Himpunan saling lepas
Diskret|Topologi diskret
Distribusi|Hukum distributif
Divisibility|Keterbagian integer
Domain|Ring domain
Ekstensi|Ekstensi peta linear
Embedding|Embedding ring pecahan
Equality|Kesamaan kelas
Equation|Persamaan kurva
Equivalence|Pembuktian ekuivalensi
Evaluasi|Evaluasi polynomial
Evaluasi0|Evaluasi di nol
Evaluate|Evaluasi fungsi
Evaluation|Evaluasi pada titik
Extension|Extension ideal
Factors|Faktor linear
Faktor|Map faktor
Field|Struktur medan
Formula|Formula peta
Fractions|Pecahan dalam domain
Gcd|Pembagi bersama terbesar
Generators|Citra generator
Grading|Pembagian degree
Hilbert|Teorema Basis Hilbert
Hipotesis|Hipotesis theorem
Homology|Quotient homology
Homotopy|Sertifikat chain homotopy
Ideal|Ideal vanishing
Identifikasi|Identifikasi modul
Identity|Peta identitas
Image|Image peta
Inclusion|Arah inklusi
Indeks|Indeks degree
Independence|Independensi pilihan resolusi
Induksi|Langkah induksi
Injectivity|Injektivitas peta
Injektivitas|Injektivitas map asal
Intersection|Irisan himpunan
Invariansi|Invariansi pilihan resolusi
Inverse|Peta invers
Irredundancy|Komponen tidak redundant
Iterasi|Iterasi penutup kernel
Jumlah|Penjumlahan pecahan
Kelas|Kelas pecahan
Keluarga|Keluarga persamaan
Kernel|Kernel peta
Kernel0|Kernel sama nol
Kombinasi|Kombinasi cross difference
Komplemen|Komplemen ideal prima
Komplemen0|Komplemen ideal nol
Komposisi|Komposisi peta
Koordinat|Koordinat titik
Koreksi|Koreksi lift sebelumnya
Kosong|Himpunan kosong
Lift|Pengangkatan peta
Lift1|Pengangkatan nilai1
Linear|Linearitas peta
Localization|Lokalisasi pada f
Maximal|Ideal maksimal
Maximal/minimal|Pembalikan maximal dan minimal
Maximal5|Ideal maksimal generated5
Maximality|Sifat ideal maksimal
Modul|Struktur modul
Monotonicity|Pelestarian inklusi
Multiplier|Multiplier ring ambient
Negasi|Negasi pernyataan himpunan
Negatif|Invers aditif
Nilpoten|Unsur nilpoten
Nol|Unsur nol
Nol-pembagi|Unsur nol-pembagi
Nonempty|Himpunan tidak kosong
Nonzero|Ring tidak nol
Nullity|Dimensi kernel
Numerator|Numerator pecahan
Onto|Surjektivitas peta
Open|Himpunan terbuka
Operasi|Operasi ring
Origin|Titik origin
Ownership|Kepemilikan materi
Pelestarian|Pelestarian operasi ring
Pembatalan|Pembatalan unsur regular
Precomposition|Prakomposisi peta
Preimage|Pemilihan preimage
Primality|Sifat ideal prima
Prime0|Ideal prima nol
Product|Perkalian unsur
Projection|Peta proyeksi
Proper|Ideal proper
Properness|Ideal tetap proper
Pullback|Pullback fungsi
Quantifier|Lingkup kuantor
Quotient|Konstruksi hasil bagi
Rabinowitsch|Trik Rabinowitsch
Radical|Radical ideal
Rank|Rank Jacobian
Rantai|Rantai ideal prima
Reconstruct|Rekonstruksi morphism
Reduced|Ring tanpa nilpoten nonzero
Reducible|Kurva yang reducible
Relation|Relasi persamaan
Relation2|Relasi kali2
Residue|Nilai residue
Resolusi|Resolusi bebas
Restriction|Pembatasan fungsi
Retraction|Peta retraksi
Roots|Akar fungsi
Saksi|Saksi annihilasi
Satuan|Unsur satuan
Saturation|Saturasi ideal
Scope|Batas cakupan
Section|Peta section
Seluruh|Seluruh ruang afin
Spektrum|Spektrum prima
Strictness|Inklusi closed strict
Submodul|Penutupan submodul
Subspace|Topologi subruang
Substitusi|Substitusi polynomial
Superscript|Notasi superscript degree
Surjectivity|Surjektivitas peta
Syarat|Syarat regularitas penyebut
Tambah|Pelestarian penjumlahan
Tambah/kali|Pelestarian tambah dan kali
Telescoping|Identitas telescoping
Tensor|Tensor dengan resolusi
Tipe|Domain dan codomain
Titik0|Titik ideal nol
Topologi|Topologi Zariski
Tuple|Tuple koordinat
Type|Domain dan codomain
Uniqueness|Keunikan peta
Unital|Pelestarian satuan
Urutan|Urutan komposisi
Vanishing|Vanishing modul
Witness|Saksi dalam S
Witness1|Saksi berupa satuan'''
MAP=dict(line.split('|') for line in EXPANSIONS.splitlines())
OVERRIDES={('B25-14B','Extreme'):'Kasus ekstrem I=0 dan I=R',('B25-15A','Extreme'):'Kasus ekstrem D(1)=Spec R dan D(0)=∅',('B25-08C','Inverse'):'Invers unsur pecahan',('B27-11C','Domain'):'Domain peta',('B27-11B','Ideal'):'Ideal relasi target',('B27-10A','ACC'):'Kondisi rantai naik ideal',('B27-05A','Independence'):'Kebebasan algebraic',('B25-07C','Uniqueness'):'Keunikan korespondensi',('B25-06B','Preimage'):'Preimage ideal',('B26-14D','Lift'):'Pengangkatan generator',('B27-14B','Identifikasi'):'Identifikasi remainder',('B26-13D','Independence'):'Independensi pilihan lift',('B27-04B','Basis'):'Basis open utama',('B25-14E','Equality'):'Kesamaan radical ideal'}
def short(point):
 words=[w for w in point.split() if any(ch.isalnum() for ch in w)]
 return len(words)<2 and not any(unicodedata.category(ch).startswith('S') for ch in point)
def main():
 changes=[]
 for n in b.BOOKS:
  p=b.D/f'field_brief_buku_{n}.txt';original=subprocess.check_output(['git','show',AUDITED+':'+str(p.relative_to(b.ROOT))],cwd=b.ROOT,text=True)
  lines=original.splitlines();chapter=unit=0
  for i,line in enumerate(lines):
   if line.startswith('@ '):chapter+=1;unit=0;continue
   if not line.strip():continue
   uid=f'B{n}-{chapter:02}{chr(65+unit)}';unit+=1;a=line.split('|');points=a[3].split(';')
   for j,x in enumerate(points):
    x=x.strip()
    if short(x):
     new=OVERRIDES.get((uid,x),MAP.get(x));assert new,(uid,x);assert not short(new)
     points[j]=new;changes.append({'id':uid,'point':j+1,'before':x,'after':new})
   a[3]='; '.join(x.strip() for x in points);lines[i]='|'.join(a)
  p.write_text('\n'.join(lines)+'\n')
 b.dump(b.D/'perubahan_butir_audit_r05b.json',{'audit_commit':AUDITED,'status':'DITANGANI_EXECUTOR_MENUNGGU_AUDITOR','rule':'Setiap butir mempunyai sedikitnya dua token berhuruf/angka atau satu simbol Unicode kategori S; marker bullet dibuang sebelum cek. Angka, tanda hubung atau kurung saja tidak dianggap simbol matematika.','changes':changes,'count':len(changes),'scope':'Ekspansi frasa Poin saja; bukan klaim seluruh butir pendek sebelumnya terpotong.'})
 print('Expanded points',len(changes),'units',len({c['id'] for c in changes}))
if __name__=='__main__':main()
