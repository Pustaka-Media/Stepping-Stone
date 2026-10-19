"""Sumber koreksi terarah audit R03. Tidak menulis Markdown target atau workspace Auditor.
Putaran ini: B12 lengkap untuk empat pola sistemik; kasus khusus di B14–16.
Temuan sistemik R03-L2-01..04 tetap terbuka sampai semua buku ditulis ulang.
"""
import json
from pathlib import Path
import subprocess

W=Path(__file__).resolve().parent
D=W/'Data Hasil Riset/RISET_CABANG_ALJABAR/RUMPUN_03_TEORI_GRUP'
SNAPSHOT='4766478dc8d22bfc9592434a705af95c57d1270f'
ROOT=W.parents[2]
patches={}

def get(ref):
    n=int(ref[1:3]); c=int(ref[4:6]); j=ord(ref[6])-65
    raw=subprocess.check_output(['git','show',SNAPSHOT+':'+str((D/f'spec_buku_{n}.json').relative_to(ROOT))],cwd=ROOT)
    return json.loads(raw)['chapters'][c-1]['subchapters'][j]

def put(ref, **changes):
    original=get(ref)
    row=patches.setdefault(ref,{'title_before':original['title'],'brief_before':original['brief'],'brief':{}})
    for key,val in changes.items():
        if key=='title':row['title']=val
        elif key=='note':row['note']=val
        else:row['brief'][key]=val

def full(ref, goal, points, definition, bounds, links, example=None, procedure=None, title=None):
    assert 3<=len(points)<=5
    put(ref, **{'Tujuan':goal,'Poin bahasan':'• '+'; • '.join(points)+'. Rujukan: '+', '.join(get(ref)['research_ids'])+'.', 'Definisi & notasi':definition,'Batas & asumsi':bounds,'Keterkaitan':links})
    if example is not None:put(ref,**{'Contoh & latihan':example})
    if procedure is not None:put(ref,**{'Rumus & prosedur':procedure})
    if title is not None:put(ref,title=title)

for line in (D/'koreksi_authoring_buku_12.txt').read_text().splitlines():
    a=line.split('|');assert len(a)==6,a
    ref,goal,points,definition,bounds,links=a
    full(ref,goal,points.split('; '),definition,bounds,links)
# Keep the new A4 result promise explicit at its owner.
put('B12-17E',**{'Contoh & latihan':'Orde6 membagi12, tetapi pada A4 tidak ada subgroup orde6; pembuktiannya ditempatkan B16-16A setelah normalitas dan peta quotient tersedia.'})
full('B14-10A','Pembaca mampu mendefinisikan isomorfisme Z/6Z→Z6 dari proyeksi integer dan memastikan inputnya kelas, bukan wakil tunggal.',
 ['Menentukan kernel proyeksi integer','Menetapkan domain kelas dan target image','Membedakan infinite domain asal dari quotient finite'],
 'Untuk φ:Z→Z6, φ(x)=[x]6 bagi semua x∈Z; kerφ=6Z dan barφ(x+6Z)=[x]6.',
 'Z dan Z6 memakai tambah; 6Z normal karena Z abelian; Z infinite sehingga tidak menggunakan rasio ukuran dua grup finite.',
 'Memakai B14-03A Definisi & notasi tentang kernel dan B14-08A proyeksi alami. Menyiapkan B14-10B bebas wakil; arithmetic congruence tetap prasyarat Teori Bilangan.',
 'Tulis φ:Z→Z6, kerφ=6Z dan barφ:Z/6Z→Z6; periksa x=1 dan x=7 mewakili kelas sama.',
 'Hitung kernel φ; nyatakan input x+6Z dan output [x]6; pisahkan ukuran domain asal dari jumlah kelas.')
full('B14-10B','Pembaca mampu membuktikan nilai peta faktor pada (Z2×Z4)/(0×{0,2}) tidak berubah ketika wakil diganti.',
 ['Menghitung kernel pada produk koordinat','Menyatakan equality kelas dengan selisih kernel','Membuktikan konsistensi dua wakil berbeda'],
 'Bagi semua a∈Z2,b∈Z4, φ(a,b)=(a,[b]2)∈Z2×Z2; N=kerφ={(0,0),(0,2)}, dan barφ((a,b)+N)=(a,[b]2).',
 'Produk memakai tambah koordinat dan N normal; codomain Z2×Z2 adalah image penuh, bukan image proper. Tiap koordinat harus direduksi pada modulusnya.',
 'Memakai B14-04B syarat bebas wakil dan B14-03D Definisi & notasi tentang fiber. Hasil menyiapkan uji homomorfisme faktor B14-10C; klasifikasi produk abelian tetap Buku16.',
 'Bandingkan (1,1)+N dan (1,3)+N: keduanya menuju (1,1). Untuk onto, cari preimage setiap pasangan target.',
 'Jika u+N=v+N, maka u−v∈N; petakan selisih dan dapatkan φ(u)=φ(v). Uji eksplisit perubahan koordinat kedua sebesar2.')
full('B14-10C','Pembaca mampu membuktikan peta faktor sgn:S4/A4→C2 mempertahankan produk dengan menguji kelas, bukan hanya wakil.',
 ['Memakai multiplicativity tanda','Menerjemahkan produk coset normal','Membedakan well-defined dan pelestarian operasi'],
 'C2 di sini ditulis multiplicative {1,−1}. Untuk semua σ∈S4, barφ(σA4)=sgn(σ); A4=ker sgn.',
 'Komposisi kanan dahulu; A4 normal di S4; sign dibaca dari theorem parity, bukan didefinisikan ulang sebagai formula yang belum dibuktikan.',
 'Alat: B13-14E Rumus & prosedur tanda produk dan B14-07D operasi quotient. Menyiapkan B14-10D pembuktian bijeksi ke image; representasi linear bukan topik unit.',
 'Ambil σ=(12),τ=(123). Bandingkan barφ((σA4)(τA4)) dengan barφ(σA4)barφ(τA4).',
 'Tulis barφ((σA4)(τA4))=sgn(στ)=sgnσ sgnτ; sebutkan normalitas yang menjamin produk kelas sah.')
full('B14-10D','Pembaca mampu membuktikan GL2(Q)/SL2(Q)→Q* bijektif melalui kernel determinant dan matriks preimage tiap rational nonzero.',
 ['Mengidentifikasi kernel determinant','Membuktikan injektif pada coset','Membangun witness surjektivitas untuk semua q nonzero'],
 'Untuk semua A∈GL2(Q), φ(A)=det A∈Q*=Q\{0}; kerφ=SL2(Q) dan barφ(A SL2(Q))=det A.',
 'Matriks2×2 atas Q harus invertibel; SL2(Q) normal sebagai kernel. Domain dan target infinite sehingga equality ukuran finite bukan argumen bijeksi.',
 'Memakai B14-03C Rumus & prosedur kernel trivial dan Buku08 multiplicativity determinant. Menyiapkan contoh matrix homomorphism B14-15B–C; teori representasi Buku31 tidak dibuka.',
 'Untuk q=3/2, diag(3/2,1) memberi preimage. Buktikan det A=det B iff B⁻¹A∈SL2(Q).',
 'Untuk injektif gunakan det(B⁻¹A)=1; untuk onto, bagi setiap q∈Q* pilih diag(q,1). Jangan mengganti dua bukti itu dengan perbandingan kardinalitas.')
full('B14-17B','Pembaca mampu menemukan salah tipe ketika kernel φ:Z→{1,−1} ditempatkan di codomain dan memperbaikinya menjadi 2Z⊆Z.',
 ['Mencatat domain tiap himpunan','Menghitung kernel infinite','Membedakan kernel dan image dua unsur'],
 'Untuk semua k∈Z, φ(k)=(−1)^k dengan domain aditif Z dan target perkalian {1,−1}; kerφ=2Z⊆Z dan imφ={1,−1}.',
 'Notasi inverse-image tidak mengasumsikan φ bijektif; unsur kernel adalah integer genap, bukan tanda positif.',
 'Memakai B14-03A Definisi & notasi dan B14-02E arah image/preimage. Menguji ketepatan tipe sebelum B14-17E memilih theorem; tidak mengulang map residu pada definisi kernel.',
 'Koreksi klaim kerφ={1}: nilai1 adalah identitas target, sedangkan kernel terdiri atas semua integer genap.')
full('B15-06E','Pembaca mampu memisahkan faithful dan bebas pada aksi natural S4 dengan menghitung kernel trivial, stabilizer enam unsur dan orbit empat titik.',
 ['Menggunakan penetapan semua label untuk kernel','Mencacah stabilizer satu label','Membandingkan rasio24/6 dengan ukuran orbit'],
 'Untuk semua σ∈S4 dan i∈X={1,2,3,4}, σ·i=σ(i). G1={σ:σ(1)=1}≅S3, sedangkan kerρ={σ:σ(i)=i untuk semua i∈X}.',
 'G=S4 finite, X empat label abstrak; stabilizer titik tidak harus normal. Faithful bukan syarat stabilizer tiap titik trivial; tidak memakai geometri sudut.',
 'Alat: B15-02D kernel aksi dan B15-05D Rumus & prosedur orbit–stabilizer. Bandingkan hasil lokal dengan B15-03E tanpa menghitung ulang S3; menyiapkan B15-06F.',
 'Tunjukkan card G=24, card G1=6, orbit1=X dan kerρ={e}; aksi faithful dan transitif, tetapi tidak bebas atau reguler.',
 'Jika σ menetapkan semua empat label, σ=id. Jika hanya label1 dikunci, tiga label lain dapat dipermutasi dalam3!=6 cara; lalu hitung24/6=4.')
full('B16-16A','Pembaca mampu membuktikan A4 tidak mempunyai subgroup berorde6 dengan memadukan indeks dua dan citra unsur berorde3.',
 ['Mengubah subgroup indeks dua menjadi kernel','Membatasi orde citra tiap3-siklus','Memperoleh kontradiksi lewat jumlah anggota kernel'],
 'A4={σ∈S4:sgnσ=1} berorde12. Jika H≤A4 berorde6, [A4:H]=2 dan π:A4→A4/H mempunyai kernel H; setiap3-siklus berorde3.',
 'A4 finite dan H diasumsikan ada hanya untuk kontradiksi. Orde citra membagi orde asal; quotient A4/H berorde2 karena H indeks dua sehingga normal.',
 'Memakai B14-05D normalitas indeks dua, B14-08E orde citra dan B13-16B pencacahan3-siklus. Menuntaskan janji B12-17E; V4 normal cukup dirujuk B14-05E, tidak dibuktikan ulang.',
 'Ada delapan3-siklus dalam A4. Semuanya dipetakan ke identitas quotient orde2, sehingga H harus memuat setidaknya sembilan unsur bersama e, bertentangan card H=6.',
 'Andaikan H orde6; buktikan H normal; untuk3-siklus c, ord π(c) membagi3 dan2 sehingga π(c)=e; hitung delapan3-siklus berbeda dan identitas dalam H.',
 title='A4 tanpa subgrup orde enam')
# Adjacent reference containing the renamed heading must not become stale.
put('B16-16B',**{'Keterkaitan':'Memakai B13-16D Rumus & prosedur pencacahan cycle type dan B16-15D normal subgroup sebagai union kelas. Setelah hambatan subgroup pada B16-16A, hitungan tipe menyiapkan pemisahan kelas B16-16C; parity tetap milik Buku13.'})
full('B16-10A','Pembaca mampu membuktikan keberadaan unsur orde p ketika p membagi orde grup finite melalui alur Cauchy yang tidak menggunakan klasifikasi abelian atau converse Lagrange.',
 ['Menyatakan hipotesis prima dan finite','Memilih proof tuple-rotation','Menjelaskan tidak adanya ketergantungan sirkular'],
 'Teorema Cauchy: untuk setiap grup finite G dan setiap prima p yang membagi card G, terdapat g∈G dengan ord(g)=p.',
 'p prima dan p membagi card G; tidak menyimpulkan existence subgroup setiap pembagi komposit. Proof dirangkai dari B16-10B–D, tanpa memakai hasil klasifikasi abelian.',
 'Bandingkan batas theorem di B12-17E satu kali saja. Alat: B15-12B Rumus & prosedur congruence fixed-points; menyiapkan B16-10B–E dan existence Sylow, bukan mengambil alih Lagrange.',
 'Untuk card G=30, rangkai bukti untuk p=2,3,5; jelaskan mengapa p=6 bukan input theorem meski6 membagi30.',
 'Nyatakan theorem; bangun set tuple di unit berikut; gunakan aksi Cp dan congruence fixed-points untuk memperoleh akar nonidentitas, lalu prima p memaksa orde tepat p.')
full('B16-09E','Pembaca mampu menentukan apakah teorema A≅Z^r×T dapat diterapkan dengan memeriksa sifat abelian dan finite generation, tanpa menyamakan generated finite dengan finite cardinality.',
 ['Menguji generation oleh daftar finite','Memisahkan rank dari subgroup torsion','Membatasi penggunaan theorem pada hipotesisnya'],
 'A abelian dibangkitkan hingga berarti terdapat n≥0 dan a1,…,an∈A sehingga untuk setiap a∈A ada integer k1,…,kn dengan a=Σ ki ai; ditulis A=⟨a1,…,an⟩.',
 'Theorem struktur dinyatakan hanya untuk A abelian finitely generated. Bukti struktur umum infinite dan alat modul tidak dibuka; sifat finite generation tidak berarti card A finite.',
 'Alat: B16-08D Definisi & notasi torsion dan B16-09D tandingan Q. Menyiapkan perbandingan invariant rank/torsion; theorem finite B16-04 tidak dipakai sebagai proof kasus infinite.',
 'A=Z×C6 memenuhi hipotesis dengan dua generator, sedangkan Q aditif tidak. Jelaskan di mana penerapan theorem pada Q akan gagal.',
 'Tuliskan daftar generator finite atau buktikan tidak ada; baru gunakan pernyataan A≅Z^r×T dengan T finite. Bedakan keputusan hipotesis dari pembuktian theorem.')
# L1-01: mathematical scopes replace reading-status prose at every cited occurrence.
for letter,local in zip('ABCDE',[
 'Himpunan p^jA adalah image perkalian scalar; bedakan dari kernel A[p^j].',
 'Untuk kernel gunakan persamaan p^j a=0; identitas termasuk hitungan dan hanya dibuang bila menghitung orde tepat.',
 'j≥0 dan t0=0; log_p yang dipakai adalah integer exact karena menghitung subgroup p-primer.',
 'Data r_j akhirnya nol; multiplicity eksponen j diperoleh dari r_j−r_(j+1), bukan dari satu nilai eksponen grup.',
 'Perbandingan dua grup dilakukan untuk setiap prima p pada komponen primernya; subgroup faktor konkret tidak harus unik.'
]):
 put('B16-05'+letter,**{'Batas & asumsi':'A grup abelian hingga; p prima. Untuk rumus log dan filtrasi ambil komponen p-primer A_p dan tulis sementara A=A_p. '+local})
for letter,local in zip('ABCDE',[
 'Faktor berorde1 diabaikan dan diurutkan d1 membagi d2 hingga dr.',
 'Eksponen tiap prima diurutkan menaik dan dipad nol di kiri, lalu faktor prime-power berbeda prima digabung.',
 'Setiap d_i difaktorkan ke prime powers dan faktor coprime dipisahkan; repeated primes tidak diperlakukan coprime.',
 'Kedua daftar harus dinormalisasi ke konvensi sama sebelum dibandingkan; kesamaan orde total saja tidak cukup.',
 'Criterion cyclic memakai tepat satu faktor nontrivial dalam bentuk invariant; jangan menghitung faktor satu.'
]):
 put('B16-06'+letter,**{'Batas & asumsi':'A grup abelian hingga, ditulis sebagai produk finite faktor cyclic. Pembahasan bukan khusus satu p-group dan bukan grup abelian infinite. '+local})
for letter,local in zip('ABCDE',[
 'Generator3-siklus diturunkan dari pasangan transposisi, memakai komposisi kanan dahulu.',
 'Ambil N◁An yang memuat satu3-siklus; dua label di luar support memberi koreksi paritas konjugator.',
 'Ambil {e}≠N◁An; pilih σ∈N nonidentitas dan pisahkan kasus tipe siklus sebelum memakai komutator.',
 'Setelah lemma N mengandung3-siklus dan lemma pembangkitan dibuktikan, simpulkan N=An; jangan memakai simplicity sebagai asumsi.',
 'Simplicity An hanya satu keluarga finite simple; tidak memberi proof klasifikasi seluruh finite simple groups.'
]):
 put('B16-17'+letter,**{'Batas & asumsi':'n≥5 dan An grup permutasi genap pada n label. '+local})
full('B16-17C','Pembaca mampu menurunkan3-siklus di dalam normal subgroup nontrivial An dengan memisahkan tipe siklus dan menggunakan label kelima pada kasus double transpositions.',
 ['Memilih σ nonidentitas dalam N','Menurunkan dukungan komutator lewat kasus siklus','Menguji langkah label kelima secara eksplisit'],
 'Untuk n≥5 dan {e}≠N◁An, normalitas memastikan σ⁻¹τσ τ⁻¹∈N bagi setiap σ∈N dan τ∈An. Dukungan permutasi ialah set label yang tidak tetap.',
 'n≥5; σ dipilih nonidentitas dan τ genap. Kasus siklus panjang, dua3-siklus, satu3-siklus bersama transposisi dan hanya transposisi ditangani terpisah; satu contoh tidak membuktikan seluruh lemma.',
 'Memakai B13-17A Rumus & prosedur relabeling dan B14-05A normalitas. Menyiapkan B16-17D bersama B16-17B; proof CFSG tidak termasuk.',
 'Untuk σ=(12)(34),τ=(123), periksa δ=σ⁻¹τσ τ⁻¹=(13)(24); dengan μ=(135), periksa μ⁻¹δμδ=(135). Jelaskan pemakaian label kelima.',
 'Pisahkan empat kasus tipe siklus; reduksi lewat komutator ke siklus panjang atau double transposition; untuk dukungan empat gunakan label kelima dan hitung produk kanan dahulu.')
# Additional critical local hypotheses and real dependencies, without claiming the systemic scope finished.
put('B14-16D',**{'Batas & asumsi':'G grup dan N◁G, sehingga G/N sah sebagai grup. [G,G] subgroup dibangkitkan seluruh [a,b]=aba⁻¹b⁻¹ untuk a,b∈G; tidak perlu G finite.'})
put('B14-16A',**{'Batas & asumsi':'G grup; a,b∈G arbitrary dan tidak diasumsikan commute. Konvensi [a,b]=aba⁻¹b⁻¹ tetap; tidak membahas bracket Lie.'})
put('B14-16B',**{'Batas & asumsi':'G grup dan [G,G] berarti subgroup yang dibangkitkan seluruh komutator, bukan set komutator tunggal; produk kata selalu finite.'})
put('B14-16C',**{'Batas & asumsi':'Untuk semua g,a,b∈G, konjugasi g[a,b]g⁻¹ adalah komutator. Gunakan invariansi semua generator untuk normalitas [G,G] di G.'})
put('B14-16E',**{'Batas & asumsi':'φ:G→K homomorfisme dengan K abelian; karena [G,G]◁G dan [G,G]⊆kerφ, peta turun ke quotient. Bukan asumsi G sendiri abelian.'})
put('B16-10D',**{'Keterkaitan':'Memakai B15-12B Rumus & prosedur congruence fixed-points untuk aksi Cp serta B16-10B–C yang membangun set tuple dan aksinya. Hasil akar nonidentitas menyiapkan B16-10E subgroup orde p; tidak bergantung klasifikasi abelian.'})
put('B16-16D',**{'Keterkaitan':'Memakai B15-11C Rumus & prosedur persamaan kelas dan B12-17A divisibility orde subgroup. Gabungkan kelas dari B16-16C untuk uji normal subgroup A5; proof umum An tetap B16-17.'})
put('B14-13D',**{'Keterkaitan':'Alat: B14-10D Rumus & prosedur isomorfisme pertama dan B14-06B tentang HN≤G. Kernel pembatasan pada B14-13C memberi H∩N; hasil diuji pada contoh baru B14-13E. Klasifikasi grup tetap Buku16.'})
# Finish neighboring mathematical scopes without process-history language.
put('B16-17A',**{'Contoh & latihan':'Dengan komposisi kanan dahulu verifikasi (12)(34)=(132)(134); lalu ubah pasangan transposisi beririsan menjadi satu3-siklus.'})
obj={'snapshot_produk':SNAPSHOT,'snapshot_audit':'0873ae8','cakupan':'Putaran koreksi terarah; B12 seluruh Brief. Pola sistemik di B13–16 belum ditulis ulang seluruhnya.','perubahan':patches}
(D/'koreksi_audit_r03.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print('Unit dengan koreksi:',len(patches))
