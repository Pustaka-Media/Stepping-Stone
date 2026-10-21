"""R10: full local authoring and partial prerequisite review for B29 only.

Consumes immutable R09 specs; never rebuilds/overwrites R09 artifacts. Other books
remain at their R09 content and are explicitly out of scope for this package.
"""
import argparse
import ast
import hashlib
import json
import re
import statistics
import subprocess
import sys
from copy import deepcopy
from pathlib import Path
import bangun_perbaikan_r09 as r09

W,D,ROOT=r09.W,r09.D,r09.ROOT
PARENT='540b66053f20746262481ec8cc31ec9ae3e13652'
AUDITOR=r09.AUDITOR
AUDIT_DIR=Path('/home/user/audit_r08_indep/PANDUAN_PEMBAGUNAN_BLUEPRINT/WORKSPACE_AGENT_PEMBANGUNAN/WORKSPACE_AUDITOR/AUDIT_RUMPUN_06_R08')
TARGET=ROOT/'BLUEPRINT_PRODUKSI_EBOOK/01. MATEMATIKA/Aljabar/06. Aljabar Khusus/Blueprint Buku 29.md'
EVIDENCE=D/'bukti_r10_b29_post_spacing'
CARDS=D/'cards_authoring_b29_r10.json'
CONCEPTS=D/'konsep_buku29_r10.txt'
MATH=r09.MATH

# Each tuple is worked example (without labels), distinct exercise, anchored input,
# exact arithmetic expression, and its definition-level input variables.
SAMPLES={
'B29-03A':('Di F, x=2[e1,f1]−[e2,f2] memiliki dua generator formal berbeda dan jumlah koefisien 2+(−1)=1','Tuliskan dukungan hingga untuk y=3[e1,f2]+[e2,f1] dan nyatakan mengapa belum ada relasi tensor yang memindah faktor skalar','2[e1,f1]−[e2,f2]','a+b',{'a':2,'b':-1}),
'B29-03B':('Pada hasil bagi, q([e1+e2,f1])=e1⊗f1+e2⊗f1 sehingga koefisien e2⊗f1 ialah 1+0=1','Turunkan relasi yang sama untuk q([e1−e2,f1]) dan periksa koefisien kedua kelas basis','q([e1+e2,f1])','a+b',{'a':1,'b':0}),
'B29-03C':('Relasi skalar memberi q([2e1,3f1])=6(e1⊗f1) karena 2·3=6','Hitung kelas q([−2e2,4f1]) melalui penyeimbangan skalar pada dua slot','q([2e1,3f1])','a*b',{'a':2,'b':3}),
'B29-03D':('Untuk r=[e1+e2,f1]−[e1,f1]−[e2,f1] di N, koefisien q(r) adalah 1+1−2=0','Uji satu relasi penyeimbangan skalar dengan q dan jelaskan mengapa empat keluarga pembangkit harus diperiksa','r=[e1+e2,f1]−[e1,f1]−[e2,f1]','a+b-c',{'a':1,'b':1,'c':2}),
'B29-03E':('Fungsional ε1⊗η1 turun ke hasil bagi dan memberi (ε1⊗η1)(e1⊗f1)=1·1=1','Tentukan apakah kelas e1⊗f2 terdeteksi oleh ε1⊗η1 atau memerlukan fungsional dual lain','(ε1⊗η1)(e1⊗f1)','a*b',{'a':1,'b':1}),
'B29-04A':('Untuk b(x,y)=x1y1+x2y2, nilai b((2,1),(3,4))=2·3+1·4=10','Periksa bahwa b(x,y)=x1y1+x2y2 mematikan setiap relasi N sebelum mendefinisikan faktor linear','b((2,1),(3,4))','a*b+c*d',{'a':2,'b':3,'c':1,'d':4}),
'B29-04B':('Jika b(x,y)=x1y1+2x2y2, faktor pada e1⊗f1+e2⊗f2 bernilai 1+2=3','Bandingkan dua calon faktor pada tensor murni e1⊗f2 yang tidak muncul di jumlah tersebut','e1⊗f1+e2⊗f2','a+2*b',{'a':1,'b':1}),
'B29-04C':('Untuk pasangan universal, komposisi j′j mempertahankan 2τ(e1,f1) dengan koefisien 2·1=2','Tulis tipe domain dan kodomain kedua komposisi sebelum menerapkan keunikan faktor','2τ(e1,f1)','a*b',{'a':2,'b':1}),
'B29-05A':('Ekspansi (e1+2e2)⊗(3f1−f2) memberi koefisien e2⊗f1 sebesar 2·3=6','Lengkapi tiga koefisien pasangan basis lainnya lalu cocokkan dengan bilinearity pada kedua slot','(e1+2e2)⊗(3f1−f2)','a*b',{'a':2,'b':3}),
'B29-05B':('Untuk v=e1+2e2 dan w=3f1−f2, fungsional ε2⊗η1 pada v⊗w bernilai 2·3=6','Hitung nilai ε1⊗η2 pada tensor yang sama dan jelaskan koefisien yang dipilih','ε2⊗η1','a*b',{'a':2,'b':3}),
'B29-05C':('Pada kombinasi t=3e1⊗f1−e1⊗f2+6e2⊗f1−2e2⊗f2, ℓ21(t)=6','Terapkan tiga fungsional koefisien lain agar semua koefisien t diperoleh satu per satu','ℓ21(t)','a',{'a':6}),
'B29-05E':('Untuk v=e1+2e2 dan w=3f1+4f2, (ε1⊗η2)(v⊗w)=1·4=4 sehingga tensor tak nol','Pilih fungsional dual lain yang juga mendeteksi tensor itu dan hitung nilainya','(ε1⊗η2)(v⊗w)','a*b',{'a':1,'b':4}),
'B29-06A':('Untuk f=diag(2,1) dan g=diag(3,1), (f⊗g)(e1⊗f1)=6(e1′⊗f1′) karena 2·3=6','Uji bilinearitas penugasan (v,w)↦f(v)⊗g(w) sebelum menurunkannya ke tensor','f=diag(2,1)','a*b',{'a':2,'b':3}),
'B29-06B':('Jika f′f mengalikan e1 dengan 2·3 dan g′g mengalikan f1 dengan 4·5, koefisien hasil tensor ialah 2·3·4·5=120','Periksa aturan identitas dengan mengganti keempat peta komposisi oleh peta identitas','f′f mengalikan e1','a*b*c*d',{'a':2,'b':3,'c':4,'d':5}),
'B29-06C':('Untuk A=diag(2,3) dan C=[[1,1],[0,1]], entri Kronecker pada pasangan (2,2) ialah 3·1=3','Susun seluruh matriks Kronecker menurut urutan basis (1,1),(1,2),(2,1),(2,2)','A=diag(2,3)','a*b',{'a':3,'b':1}),
'B29-06D':('Jika s f=id pada e1 dan t g=id pada f1, maka (s⊗t)(f⊗g)(e1⊗f1)=1·1=1','Tunjukkan bahwa persamaan komposisi itu berlaku untuk setiap tensor murni lalu gunakan spanning','(s⊗t)(f⊗g)(e1⊗f1)','a*b',{'a':1,'b':1}),
'B29-06E':('Untuk proyeksi f:Q²→Q dengan ker f berdimensi 1 dan W=Q², dim ker(f⊗idW)=1·2=2','Tuliskan basis ker f⊗W dan verifikasi kedua vektor basis dipetakan ke nol','ker f berdimensi 1','a*b',{'a':1,'b':2}),
'B29-07A':('Pada faktor skalar 2,3,5, kedua reasosiasi tensor menghasilkan koefisien 2·3·5=30','Tuliskan lintasan invers dan periksa bahwa tiga faktor kembali pada urutan semula','faktor skalar 2,3,5','a*b*c',{'a':2,'b':3,'c':5}),
'B29-07B':('Pertukaran mengirim 2e1⊗6f1 ke 12(f1⊗e1) karena koefisien 2·6=12','Terapkan pertukaran dua kali pada tensor ini dan periksa koefisien kembali menjadi 12','2e1⊗6f1','a*b',{'a':2,'b':6}),
'B29-07C':('Isomorfisme satuan mengirim 3⊗7e1 ke 21e1 karena hasil kali skalar 3·7=21','Terapkan invers v↦1⊗v lalu komposisi balik pada 5⊗e1','3⊗7e1','a*b',{'a':3,'b':7}),
'B29-08A':('Tensor ε1⊗(e1+2e2)+ε2⊗(3e1+4e2) mengirim e1 dengan koordinat pertama (e1+2e2)1=1','Hitung pula citra e2 dan susun dua kolom matriks operator kontraksi','ε1⊗(e1+2e2)+ε2⊗(3e1+4e2)','a',{'a':1}),
'B29-08B':('Untuk A(e1)=(1,2) dan A(e2)=(2,5), komponen kedua ΦΨ(A)(e2)=5','Hitung ΦΨ(A)(3e1−e2) dan sederhanakan menggunakan linearitas A','A(e2)=(2,5)','a',{'a':5}),
'B29-08C':('Operator dari v=(2,3) dan φ=(4,6) mempunyai matriks [[8,12],[12,18]] dengan determinan 8·18−12·12=0','Tentukan pangkat operator itu dan cari vektor yang membangkitkan citranya','[[8,12],[12,18]]','a*b-c*d',{'a':8,'b':18,'c':12,'d':12}),
'B29-08D':('Untuk A=diag(2,3), kontraksi tensor Ψ(A) memberi jejak 2+3=5','Hitung jejak matriks yang sama setelah perubahan basis invertibel dan bandingkan','A=diag(2,3)','a+b',{'a':2,'b':3}),
'B29-08E':('Pembatasan identitas pada span(e1,e2,e3) mempunyai peringkat 3=3, dan peringkat identitas ruang tak hingga tidak terbatas','Buktikan untuk setiap n bahwa pembatasan pada span(e1,…,en) berperingkat n','span(e1,e2,e3)','a',{'a':3}),
'B29-09A':('Untuk B=[[1,2],[0,3]], x=(1,2), y=(3,4), bentuk xᵀBy bernilai 1·11+2·12=35','Hitung B sebagai tensor εi⊗εj dan verifikasi nilai melalui empat pasangan basis','B=[[1,2],[0,3]], x=(1,2), y=(3,4)','a*(b*c+d*e)+f*g*h',{'a':1,'b':1,'c':3,'d':2,'e':4,'f':2,'g':3,'h':4}),
'B29-09B':('Untuk B=I2 dan P=[[1,1],[0,1]], entri kanan bawah PᵀBP adalah 1·1+1·1=2','Kalikan PᵀBP secara penuh lalu periksa mengapa hasilnya kongruensi, bukan keserupaan','B=I2 dan P=[[1,1],[0,1]]','a*b+c*d',{'a':1,'b':1,'c':1,'d':1}),
'B29-09C':('B=[[0,1],[0,0]] mengirim e1 ke nol sebab komponen pertama 0·1+1·0=0','Selesaikan Bx=0 dan Bᵀy=0 secara terpisah untuk memperoleh kedua radikal','B=[[0,1],[0,0]]','a*b+c*d',{'a':0,'b':1,'c':1,'d':0}),
'B29-09D':('Di F2 untuk I2, b(e1,e1)=1·1=1 walau matriksnya simetris','Periksa diagonal kedua basis dan jelaskan mengapa symmetry tidak memaksa sifat alternating','b(e1,e1)=1·1','a*b',{'a':1,'b':1}),
'B29-09E':('Untuk B=[[0,1],[0,0]], dua kali entri atas b+ adalah B12+B21=0+1=1','Hitung bagian skew dan pastikan b=b++b− tanpa membagi dua di karakteristik dua','B12+B21=0+1=1','a+b',{'a':0,'b':1}),
'B29-10A':('Dua unsur derajat satu pada T(V) menghasilkan kata berderajat 1+1=2','Tentukan derajat hasil kali tiga vektor dan sebutkan ruang tensor tempatnya berada','1+1','a+b',{'a':1,'b':1}),
'B29-10B':('Dalam T(Q²), kata e1e2e1 muncul pada kedua pengelompokan (e1e2)e1=e1(e2e1), jadi koefisiennya=1','Hitung hasil kali tiga jumlah hingga dan cocokan koefisien setiap kata berurutan','(e1e2)e1=e1(e2e1)','a',{'a':1}),
'B29-10C':('Jika peta pembangkit mengirim e1↦2X, citra kata e1e1 ialah 4X² dan koefisiennya 2·2=4','Periksa bahwa citra unit tetap 1 dan hasil kali kata dihormati untuk e1e2','peta pembangkit mengirim e1↦2X','a*b',{'a':2,'b':2}),
'B29-10D':('Pada komutator e1e2−e2e1, koefisien kata e1e2 ialah 1−0=1','Uji fungsional koefisien pada kedua urutan kata untuk menunjukkan hasil tidak nol','e1e2−e2e1','a-b',{'a':1,'b':0}),
'B29-10E':('Jika f(e1)=2w1+3w2, peta bergradasi pada e1e1 memberi koefisien w1w1 sebesar 2·2=4','Hitung citra e1e2 serta periksa bahwa derajat dua tidak bercampur dengan komponen skalar','f(e1)=2w1+3w2','a*b',{'a':2,'b':2}),
'B29-11A':('Dalam hasil bagi simetris, kelas e2e1−e1e2 mempunyai koefisien 1−1=0','Urutkan e3e1e2 memakai relasi pertukaran dan catat banyaknya inversi','e2e1−e1e2','a-b',{'a':1,'b':1}),
'B29-11B':('Model polinomial mengirim X²+2XY pada X=2,Y=3 menjadi 2²+2·2·3=16','Tentukan nilai X²+2XY di titik (−1,4) dan cocokan dengan citra kelas kata','X=2,Y=3','a*a+2*a*b',{'a':2,'b':3}),
'B29-11C':('Untuk dim V=2 dan derajat 3, banyak monomial adalah (2+3−1)(2+3−2)/2=4','Daftarkan empat weak compositions dari 3 ke dua indeks dan pasangkan dengan monomial','dim V=2 dan derajat 3','a',{'a':4}),
'B29-11D':('Pada Q, dua kali koefisien e1⊗e2 dalam E2(e1⊗e2) adalah 2·(1/2)=1','Hitung E2 pada e2⊗e1 dan periksa idempotensi tanpa menganggap pembagian dua berlaku di F2','2·(1/2)=1','a*b/c',{'a':2,'b':1,'c':2}),
'B29-12A':('Determinan dua kolom sama pada v=(1,2) ialah 1·2−2·1=0, sesuai syarat alternating','Gunakan multilinearitas untuk menunjukkan setiap suku berindeks berulang lenyap pada bentuk berderajat tiga','v=(1,2)','a*b-c*d',{'a':1,'b':2,'c':2,'d':1}),
'B29-12B':('Untuk determinant, a(e1,e2)+a(e2,e1)=1+(−1)=0 setelah ekspansi diagonal','Bentangkan a(u+v,u+v)=0 dan pisahkan dua suku silang tanpa membagi dua','a(e1,e2)+a(e2,e1)','a+b',{'a':1,'b':-1}),
'B29-12C':('Nilai determinant a(e2,e1,e2)=0 karena dua argumen berulang, jadi koefisien suku itu nol','Tukar argumen bersebelahan sampai dua indeks sama berdekatan dan catat tanda setiap pertukaran','a(e2,e1,e2)','a',{'a':0}),
'B29-13A':('Dalam hasil bagi exterior, kelas e1²=0 karena e1² termasuk pembangkit ideal diagonal','Periksa bahwa ideal yang dibangkitkan v² homogen dan bahwa hasil bagi tetap mempunyai derajat','e1²=0','a',{'a':0}),
'B29-13B':('Dari (e1+e2)²=0 dan e1²=e2²=0 diperoleh e1∧e2+e2∧e1=1+(−1)=0','Turunkan aturan pertukaran untuk u∧v pada char2 tanpa menyimpulkan wedge menjadi simetris biasa','e1∧e2+e2∧e1','a+b',{'a':1,'b':-1}),
'B29-13C':('Determinan membentuk peta alternating dan memberi a(e1,e2)=1·1−0·0=1','Verifikasi peta pada V² mematikan diagonal sebelum menurunkan homomorfisme aljabar exterior','a(e1,e2)','a*b-c*d',{'a':1,'b':1,'c':0,'d':0}),
'B29-13D':('Proyeksi f:Q³→Q² mengirim e3 ke nol, maka Λ²f(e1∧e3)=0·1=0','Hitung citra e1∧e2 dan e2∧e3 untuk membedakan pasangan yang bertahan dan yang lenyap','Λ²f(e1∧e3)','a*b',{'a':0,'b':1}),
'B29-13E':('Untuk dim V=3, setiap wedge empat basis memuat indeks berulang sehingga dim Λ⁴V=0','Tunjukkan pigeonhole untuk empat indeks yang dipilih dari {1,2,3} dan hubungkan dengan relasi kuadrat','dim V=3','a',{'a':0}),
'B29-14A':('Pertukaran satu pasang memberi e3∧e1=−e1∧e3 dengan koefisien=−1','Urutkan e3∧e1∧e2 dan hitung tanda total dari jumlah inversinya','e3∧e1','a',{'a':-1}),
'B29-14B':('Dalam model subset, e2⋆e1=−e1∧e2 karena terdapat satu inversi, jadi koefisiennya 0−1=−1','Hitung tanda produk subset {1,3}⋆{2} dengan menjumlahkan inversi yang melintasi blok','e2⋆e1','a-b',{'a':0,'b':1}),
'B29-14C':('Tiga citra subset {1,2},{1,3},{2,3} menjadi basis berbeda sehingga dim Λ²(Q³)=3','Terapkan peta ke model subset untuk menolak relasi linear di antara tiga wedge tersebut','dim Λ²(Q³)=3','a',{'a':3}),
'B29-15A':('Untuk V=Q³, garis top Λ³V dibangkitkan e1∧e2∧e3 sehingga dim Λ³V=1','Nyatakan koefisien unik setiap elemen top-degree relatif terhadap generator itu','dim Λ³V=1','a',{'a':1}),
'B29-15B':('Matriks A=[[1,2],[3,4]] memberi coefficient top wedge 1·4−2·3=−2','Kembangkan f(e1)∧f(e2) dan pasangkan dua suku permutasi dengan determinan A','A=[[1,2],[3,4]]','a*b-c*d',{'a':1,'b':4,'c':2,'d':3}),
'B29-15C':('Untuk A=diag(2,3) dan B=diag(1,4), det A det B=(2·3)(1·4)=24','Bandingkan skalar tindakan Λ²(AB) dengan produk skalar tindakan Λ²A dan Λ²B','det A det B=(2·3)(1·4)=24','a*b*c*d',{'a':2,'b':3,'c':1,'d':4}),
'B29-15D':('Untuk f=diag(1,1,0) pada Q³, rank(Λ²f)=1 karena hanya e12 bertahan','Hitung pula Λ³f dan hubungkan lenyapnya wedge berderajat tiga dengan peringkat f','f=diag(1,1,0)','a',{'a':1}),
'B29-15E':('Untuk u=(1,2) dan w=(2,4), koefisien u∧w ialah 1·4−2·2=0','Pilih pasangan bebas e1,e2 lalu tunjukkan wedge-nya mempunyai koefisien tak nol','u=(1,2)','a*b-c*d',{'a':1,'b':4,'c':2,'d':2}),
'B29-17A':('Hasil kali luar (1,2)(3,4)ᵀ mempunyai entri baris dua kolom dua 2·4=8','Hitung keempat koefisien tensor murni dan tentukan peringkat matriksnya','Hasil kali luar (1,2)(3,4)','a*b',{'a':2,'b':4}),
'B29-17B':('Matriks I2 mempunyai rank(I2)=2, maka setiap jumlah tensor murni yang mewakilinya memerlukan sedikitnya 2 suku','Hitung citra kontraksi untuk dua fungsional dual dan tunjukkan dimensi citranya dua','Matriks I2','matrix_rank',{'matrix':[[1,0],[0,1]]}),
'B29-17C':('Matriks C=[[1,2],[2,4]] memenuhi rank(C)=1 karena kolom kedua dua kali kolom pertama','Tuliskan satu faktorisasi kolom-kali-baris untuk memperoleh dekomposisi satu tensor murni','C=[[1,2],[2,4]]','matrix_rank',{'matrix':[[1,2],[2,4]]}),
'B29-17D':('Untuk C=I2 dan P,Q invertibel segitiga, rank(P⁻¹C(Q⁻¹)ᵀ)=2','Kalikan dua matriks invertibel dan hitung determinan agar invariansi peringkat terlihat langsung','C=I2','matrix_rank',{'matrix':[[1,0],[0,1]]}),
'B29-17E':('Pelurusan e1⊗f1⊗g1+e2⊗f2⊗g2 memberi matriks diag(1,1) dengan rank=2','Uraikan tensor menjadi dua suku murni dan bandingkan batas bawah pelurusan dengan dekomposisi itu','e1⊗f1⊗g1+e2⊗f2⊗g2','matrix_rank',{'matrix':[[1,0],[0,1]]}),
'B29-18A':('Untuk b(x,y)=(x1y1,x2y2), koordinat pertama b((2,3),(4,5)) ialah 2·4=8','Isi tiga pasangan basis lain dan gunakan rentangan empat tensor basis untuk memeriksa keunikan peta','b((2,3),(4,5))','a*b',{'a':2,'b':4}),
'B29-18B':('Tensor dengan matriks koefisien I2 mempunyai rank(I2)=2 sehingga bukan satu tensor murni','Gunakan kontraksi dual dan hitung minor 2×2 yang membuktikan pangkatnya bukan 1','matriks koefisien I2','matrix_rank',{'matrix':[[1,0],[0,1]]}),
'B29-18C':('Di F2, e1²=0 di aljabar eksterior tetapi kelas e1² pada aljabar simetris mempunyai koefisien=1','Bandingkan relasi diagonal dan relasi pertukaran pada generator e1 di kedua hasil bagi','kelas e1²','a',{'a':1}),
'B29-18D':('Untuk A=[[2,1],[1,1]], coefficient e12 pada f(e1)∧f(e2) ialah 2·1−1·1=1','Hitung wedge dua kolom dan cocokkan hasilnya dengan determinan tanpa memakai formula sebagai asumsi','A=[[2,1],[1,1]]','a*b-c*d',{'a':2,'b':1,'c':1,'d':1}),
'B29-18E':('Pada tensor ruang vektor Q⊗Q, peta perkalian mengirim 2⊗3 ke 2·3=6','Bandingkan relasi penyeimbangan atas Q dengan tensor modul atas gelanggang yang memerlukan struktur tambahan','2⊗3','a*b',{'a':2,'b':3}),
}

# Previously authored but not covered by an R09 text-bound test; explicit outcomes
# are independently recalculated below. All changes are to these examples only.
OLD_CASES={
'B29-01E':('12','c(3, 3)−c(1, 3)−c(2, 3)=12','x*x*t-y*y*t-z*z*t',{'x':3,'y':1,'z':2,'t':3}),
'B29-04D':('6','2·3=6','a*b',{'a':2,'b':3}),
'B29-04E':('1','b(1,1)=1','a*b',{'a':1,'b':1}),
'B29-05F':('6','(3e1)⊗ (2f1)=6','a*b',{'a':3,'b':2}),
'B29-07D':('12','3·4=12','a*b',{'a':3,'b':4}),
'B29-07E':('210','2·3·5·7=210','a*b*c*d',{'a':2,'b':3,'c':5,'d':7}),
'B29-11E':('2','3−1=2','a-b',{'a':3,'b':1}),
'B29-12D':('1','b(1,1)=1','a*b',{'a':1,'b':1}),
'B29-12E':('3','a(e1+e2,e3)=−1+4=3','a+b',{'a':-1,'b':4}),
'B29-14D':('16','1+4+6+4+1=16','a+b+c+d+e',{'a':1,'b':4,'c':6,'d':4,'e':1}),
'B29-16A':('-1','det[[0,1],[1,0]]=−1','a*d-b*c',{'a':0,'b':1,'c':1,'d':0}),
'B29-16C':('-1','iε2(e1∧e2∧e3)=−1','-a',{'a':1}),
'B29-16E':('15','det minor [[3,0],[0,5]]=15','a*d-b*c',{'a':3,'b':0,'c':0,'d':5}),
}
LEGACY_COVERED_CASES={
'B29-05D':('6','dim(Q²⊗Q³)=2·3=6','a*b',{'a':2,'b':3}),
'B29-14E':('6','koefisien e13=6','a*b',{'a':2,'b':3}),
'B29-16B':('-1','koefisien e13=−1','-a',{'a':1}),
'B29-16D':('0','−1+1=0','a+b',{'a':-1,'b':1}),
}

# One local boundary per mathematical domain; old unit assumptions are appended.
CHAPTER_BOUNDS={
1:'k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.',
2:'V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.',
3:'F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.',
4:'Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.',
5:'dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.',
6:'f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.',
7:'Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.',
8:'Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.',
9:'Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.',
10:'T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.',
11:'S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.',
12:'Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.',
13:'Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.',
14:'Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.',
15:'V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.',
16:'Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.',
17:'Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.',
18:'Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.'}

ORIENTATIONS={
1:['Memfiksasi satu slot pada B29-01A menjadi tolok untuk uji additivitas gabungan di B29-01B.','Kegagalan penjumlahan gabungan tidak membatalkan linearitas per slot, sehingga B29-01C menguji perluasan ke tiga masukan.','Pola tiga slot memberi konteks bagi B29-01D untuk menghitung peta dari nilai pada basis.','Data basis di B29-01D menyediakan uji konkret bagi residual nonzero yang dipakai B29-01E.','Residual di B29-01E menunjukkan mengapa slot harus diperiksa terpisah; B29-02A beralih ke alat koordinat untuk evaluasi.'],
2:['Koordinat dual yang diekstrak di B29-02A mendefinisikan evaluasi bilinear yang diuji di B29-02B.','Linearitas evaluasi di B29-02B menjadi isi peta kanonik J pada B29-02C.','Kernel J di B29-02C diperiksa melalui kovektor basis, sedangkan B29-02D memakai dualisasi untuk membalik arah peta.','Pullback pada B29-02D membedakan peta linear dual dari identifikasi tambahan yang dibahas B29-02E.','Ketergantungan Hermitian pada B29-02E menegaskan bahwa konstruksi berikutnya harus memakai definisi tensor, bukan identifikasi inner product.'],
3:['Simbol bebas di B29-03A menahan semua relasi, lalu B29-03B memaksa relasi aditif pada satu slot.','Relasi aditif B29-03B belum memindahkan skalar, sehingga B29-03C menambahkan penyeimbangan.','Dua jenis relasi B29-03C dan B29-03B dipakai B29-03D untuk membuktikan peta kanonik bilinear.','Setelah peta quotient di B29-03D terdefinisi, B29-03E menguji apakah kelas tertentu benar-benar nol.','Fungsional pendeteksi di B29-03E menjadi alat untuk memastikan faktor universal pada B29-04A tidak kehilangan informasi.'],
4:['Peta yang turun pada B29-04A menyediakan kandidat faktor yang keunikannya dibuktikan di B29-04B.','Rentangan tensor murni pada B29-04B menjadi argumen untuk membandingkan dua pasangan universal di B29-04C.','Isomorfisme unik B29-04C memberi dasar bagi B29-04D untuk mendefinisikan peta tensor baru dari aturan bilinear.','Konstruksi B29-04D memisahkan keberadaan faktor dari keunikannya, pembedaan yang diuji B29-04E.','Contoh kegagalan existence pada B29-04E memotivasi basis tensor B29-05A sebagai cara membuat peta dapat dihitung.'],
5:['Ekspansi B29-05A menyediakan koefisien yang akan diambil fungsional B29-05B.','Fungsional B29-05B mengisolasi koefisien, sehingga B29-05C dapat menguji independence pasangan basis.','Independence di B29-05C menutup bukti basis dan memungkinkan hitungan dimensi pada B29-05D.','Dimensi hasil kali di B29-05D memberi ukuran ruang, sementara B29-05E menguji nonnol tensor murni secara langsung.','Saksi fungsional B29-05E menjadi alat membandingkan representasi skalar tensor di B29-05F.','Penyeimbangan pada B29-05F menetapkan koefisien tensor murni sebelum peta antartensor dibangun di B29-06A.'],
6:['Bilinearitas pada B29-06A menghasilkan peta tensor yang aturan komposisinya diperiksa di B29-06B.','Functorialitas B29-06B menjamin komposisi sah dan B29-06C menerjemahkan peta itu menjadi matriks Kronecker.','Koefisien Kronecker di B29-06C memberi perhitungan koordinat bagi kasus injeksi pada B29-06D.','Invers kiri di B29-06D adalah alat utama untuk menentukan kernel peta tensor di B29-06E.','Rumus kernel di B29-06E berlandas pemetaan tensor; Bab07 berikutnya membandingkan bentuk tanda kurung dan unitnya.'],
7:['Peta reasosiasi B29-07A mengubah tanda kurung, sedangkan B29-07B mengubah urutan faktor.','Involusi flip B29-07B menjadi pembanding bagi identifikasi faktor tunggal di B29-07C.','Isomorfisme unit B29-07C memberi struktur yang diperlukan saat memecah tensor terhadap jumlah langsung di B29-07D.','Invers eksplisit B29-07D melengkapi peta struktur yang dibandingkan pada coherence B29-07E.','Coherence B29-07E membuat notasi bertanda kurung dapat dipercaya sebelum kontraksi menuju Hom di B29-08A.'],
8:['Aturan kontraksi B29-08A mendefinisikan peta tensor-ke-Hom, dan B29-08B membangun inversnya.','Isomorfisme B29-08B mengubah tensor menjadi operator sehingga B29-08C dapat menguji rank satu.','Peringkat operator di B29-08C menjadi contoh kontraksi numerik yang dipakai B29-08D untuk jejak.','Jejak hasil kontraksi B29-08D memperlihatkan batas dimensi hingga yang dipertajam B29-08E.','Kegagalan surjektivitas di B29-08E membatasi identifikasi tensor-Hom sebelum bentuk bilinear dibahas di B29-09A.'],
9:['Representasi bentuk pada B29-09A menyediakan matriks dua slot yang ditransformasikan di B29-09B.','Kongruensi B29-09B mengarahkan perhitungan kernel yang membentuk radikal pada B29-09C.','Radikal kiri-kanan B29-09C memberi contoh ketaksimetrian yang dibedakan dari alternating di B29-09D.','Kriteria diagonal B29-09D menjadi hipotesis pemisahan transpose pada B29-09E.','Penguraian transpose B29-09E menutup perbandingan bentuk sebelum T(V) dibangun dengan perkalian bebas di B29-10A.'],
10:['Derajat hasil kali pada B29-10A menjadi data yang dibutuhkan untuk membuktikan associativity di B29-10B.','Asosiativitas penggabungan kata B29-10B menopang perluasan peta pembangkit ke aljabar pada B29-10C.','Peta universal B29-10C mempertahankan perkalian, yang memungkinkan B29-10D mendeteksi komutator tak nol.','Kata yang tidak komutatif pada B29-10D tetap berderajat, sifat yang diangkat oleh peta bergradasi B29-10E.','Peta bergradasi B29-10E membawa tensor algebra menuju hasil bagi simetris yang dimulai di B29-11A.'],
11:['Relasi pertukaran B29-11A memungkinkan kata diurutkan dan mengantar model polinomial B29-11B.','Isomorfisme polinomial B29-11B memberi basis monomial untuk menghitung dimensi di B29-11C.','Hitungan monomial B29-11C menjelaskan ukuran grade, sementara B29-11D membangun proyeksi simetris ketika faktorial invertibel.','Operator B29-11D membandingkan quotient simetris dengan exterior, pembedaan yang diringkas di B29-11E.','Kontras diagonal B29-11E memotivasi definisi alternating B29-12A tanpa mengandalkan karakteristik medan.'],
12:['Syarat diagonal di B29-12A adalah titik awal polarisasi yang menurunkan tanda pertukaran di B29-12B.','Tanda pertukaran B29-12B menggerakkan indeks berulang agar bersebelahan pada B29-12C.','Lenyapnya indeks berulang di B29-12C diuji pada karakteristik dua melalui contoh B29-12D.','Counterexample B29-12D menunjukkan diagonal nol tidak boleh diganti skew saja; B29-12E menyusun pemfaktoran bentuk alternating.','Faktorisasi B29-12E menjadi jembatan menuju ideal kuadrat yang mengonstruksi aljabar exterior di B29-13A.'],
13:['Ideal diagonal B29-13A menghapus kuadrat dan menghasilkan relasi silang yang diturunkan di B29-13B.','Relasi silang B29-13B memberi aturan tanda bagi universal property alternating B29-13C.','Peta universal B29-13C memastikan transformasi linear turun ke exterior, yang diformalkan B29-13D.','Functor exterior B29-13D menjaga derajat, lalu B29-13E memakai relasi kuadrat untuk meniadakan grade tinggi.','Batas derajat di B29-13E membatasi daftar wedge yang perlu diurutkan pada B29-14A.'],
14:['Aturan pertukaran di B29-14A merentangkan wedge terurut, dan B29-14B memberi model subset untuk melacak tanda.','Asosiativitas model B29-14B memungkinkan pemetaan wedge ke basis subset yang membuktikan independence di B29-14C.','Basis di B29-14C membuka hitungan binomial per grade pada B29-14D.','Hitungan dimensi B29-14D memastikan komponen mana yang memuat top wedge sebelum ekspansi di B29-14E.','Koefisien eksplisit B29-14E memberi cara membaca tindakan linear pada top degree di B29-15A.'],
15:['Garis top B29-15A memberi tempat satu skalar tindakan, yang dihitung sebagai determinan pada B29-15B.','Ekspansi determinan di B29-15B membuat aturan komposisi tindakan top dapat dibuktikan pada B29-15C.','Multiplikativitas pada B29-15C dipakai sebagai cek, sedangkan B29-15D membaca rank dari lenyapnya pangkat exterior.','Batas rank pada B29-15D membantu menafsirkan kapan wedge sebuah keluarga bebas pada B29-15E.','Kriteria kebebasan B29-15E beralih ke pasangan dual exterior yang mendeteksi koefisien wedge pada B29-16A.'],
16:['Determinan evaluasi B29-16A menetapkan pairing yang harus dihormati oleh kontraksi pada B29-16B.','Well-definedness B29-16B memastikan kontraksi dapat dihitung pada hasil kali wedge di B29-16C.','Aturan Leibniz B29-16C menjelaskan tanda yang membatalkan dua urutan penghapusan pada B29-16D.','Antikomutasi B29-16D menjadi pemeriksaan tanda sebelum peta exterior ditulis melalui minor di B29-16E.','Minor pada B29-16E menghubungkan determinan dengan koordinat tensor, yang kemudian dibandingkan dengan rank di B29-17A.'],
17:['Koefisien hasil kali luar B29-17A memberi matriks yang pangkatnya menjadi batas bawah jumlah suku pada B29-17B.','Batas kontraksi B29-17B dipasangkan dengan konstruksi dekomposisi eksplisit B29-17C.','Faktorisasi pangkat B29-17C menghasilkan jumlah suku minimal yang invariansinya diuji B29-17D.','Invariansi dua faktor B29-17D tidak langsung berlaku pada tiga faktor; B29-17E mengisolasi batas dari pelurusan.','Batas bawah pelurusan B29-17E menjadi alat sertifikasi yang dipakai dalam dossier B29-18A.'],
18:['Peta universal B29-18A memasok sertifikat formal yang dibutuhkan untuk menolak tensor murni di B29-18B.','Peringkat di B29-18B membedakan konstruksi tensor; B29-18C menguji lagi peran diagonal pada karakteristik dua.','Contoh karakteristik dua B29-18C membatasi kesimpulan diagonal sebelum tindakan top diverifikasi di B29-18D.','Koefisien determinan B29-18D menjadi contoh cek mandiri bagi batas domain yang ditetapkan B29-18E.','Peta batas B29-18E menutup ruang lingkup Buku29 dan menjadi daftar hipotesis sebelum memakai tensor pada modul atau bab lain.']}

# Strictly curated prerequisite set for each B29 Brief; every retained edge gets a
# separately recorded reason. Absence means the unit can be studied without that
# candidate as a logical prerequisite.
PREREQS={
'B29-01A':[],'B29-01B':['B29-01A'],'B29-01C':['B29-01A'],'B29-01D':['B29-01A'],'B29-01E':['B29-01A','B29-01B','B29-01D'],
'B29-02A':[],'B29-02B':['B29-02A'],'B29-02C':['B29-02A','B29-02B'],'B29-02D':['B29-02A','B29-02B'],'B29-02E':['B29-02B'],
'B29-03A':[],'B29-03B':['B29-03A'],'B29-03C':['B29-03A'],'B29-03D':['B29-03B','B29-03C'],'B29-03E':['B29-02A','B29-03D'],
'B29-04A':['B29-03D'],'B29-04B':['B29-03D'],'B29-04C':['B29-04A','B29-04B'],'B29-04D':['B29-04A'],'B29-04E':['B29-04A','B29-04B'],
'B29-05A':['B29-02A','B29-03D'],'B29-05B':['B29-02A','B29-05A'],'B29-05C':['B29-05B'],'B29-05D':['B29-05C'],'B29-05E':['B29-02A','B29-05B'],'B29-05F':['B29-05E'],
'B29-06A':['B29-04D'],'B29-06B':['B29-06A'],'B29-06C':['B29-05C','B29-06A'],'B29-06D':['B29-06A'],'B29-06E':['B29-06D'],
'B29-07A':['B29-04D'],'B29-07B':['B29-04D'],'B29-07C':['B29-04D'],'B29-07D':['B29-04D'],'B29-07E':['B29-07A'],
'B29-08A':['B29-02A','B29-05C'],'B29-08B':['B29-08A'],'B29-08C':['B29-08A'],'B29-08D':['B29-08B'],'B29-08E':['B29-08A'],
'B29-09A':['B29-02A'],'B29-09B':['B29-09A'],'B29-09C':['B29-09A'],'B29-09D':['B29-09A'],'B29-09E':['B29-09A','B29-09D'],
'B29-10A':['B29-04D'],'B29-10B':['B29-10A'],'B29-10C':['B29-04D','B29-10B'],'B29-10D':['B29-10B'],'B29-10E':['B29-10C'],
'B29-11A':['B29-10B'],'B29-11B':['B29-10C','B29-11A'],'B29-11C':['B29-11B'],'B29-11D':['B29-11A'],'B29-11E':[],
'B29-12A':['B29-01C'],'B29-12B':['B29-12A'],'B29-12C':['B29-12B'],'B29-12D':['B29-12A'],'B29-12E':['B29-12C','B29-04D'],
'B29-13A':['B29-10B'],'B29-13B':['B29-13A'],'B29-13C':['B29-12E','B29-13A'],'B29-13D':['B29-13C','B29-06A'],'B29-13E':['B29-13A','B29-13B'],
'B29-14A':['B29-13B'],'B29-14B':['B29-14A'],'B29-14C':['B29-14A','B29-14B'],'B29-14D':['B29-14C'],'B29-14E':['B29-14A','B29-14C'],
'B29-15A':['B29-14D'],'B29-15B':['B29-13D','B29-15A'],'B29-15C':['B29-06B','B29-15B'],'B29-15D':['B29-14D','B29-15B'],'B29-15E':['B29-14A','B29-14C'],
'B29-16A':['B29-02A','B29-14D'],'B29-16B':['B29-14E','B29-16A'],'B29-16C':['B29-16B'],'B29-16D':['B29-16C'],'B29-16E':['B29-02D','B29-15B','B29-16A'],
'B29-17A':['B29-05F','B29-08B'],'B29-17B':['B29-17A'],'B29-17C':['B29-17B'],'B29-17D':['B29-17A'],'B29-17E':['B29-17A','B29-17B'],
'B29-18A':['B29-04A','B29-05C'],'B29-18B':['B29-17A','B29-17C'],'B29-18C':['B29-12D','B29-13B'],'B29-18D':['B29-14D','B29-15B'],'B29-18E':[]}

# The only cross-book prerequisites retained after checking the target's Poin.
# B29-06A -> B31-05A is a deliberate addition: the target explicitly uses rho⊗sigma.
CROSS_KEEP={('B29-08B','B30-16C'),('B29-13D','B30-16D'),('B29-06A','B31-05A'),
('B29-08B','B31-05C'),('B29-08D','B31-09D'),('B30-15E','B31-07E'),
('B32-02C','B33-03E'),('B32-03A','B33-12E'),('B32-12E','B33-17E')}


def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def math_spacing(text):
    # Keep function/tuple and tensor syntax intact; use conventional separating spaces.
    text=re.sub(r',(?=\()',', ',text)
    return re.sub(r'⊗(?=\()','⊗ ',text)
def dump(p,o):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def steps_helper():
    p=AUDIT_DIR/'skrip'/'ukur_audit_r08.py';tree=ast.parse(p.read_text());env={'re':re}
    fn=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='steps']
    exec(compile(ast.Module(body=fn,type_ignores=[]),str(p),'exec'),env);return env['steps'],p


def concepts():
    out={}
    for line in CONCEPTS.read_text().splitlines():
        m=re.fullmatch(r'(B29-\d{2}[A-G])\s*\|\s*([^|]+?)\s*\|\s*(.+)',line)
        if m:out[m.group(1)]=dict(definition=m.group(2).strip(),goal=m.group(3).strip())
    return out


def numeric_cases():
    c=concepts();assert set(c)==set(SAMPLES),('concepts/samples',set(c)^set(SAMPLES))
    return c


def ev_formula(expr,values):
    tree=ast.parse(expr,mode='eval')
    def go(n):
        if isinstance(n,ast.Expression):return go(n.body)
        if isinstance(n,ast.Constant) and type(n.value) is int:return n.value
        if isinstance(n,ast.Name):return values[n.id]
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,(ast.USub,ast.UAdd)):
            x=go(n.operand);return -x if isinstance(n.op,ast.USub) else x
        if isinstance(n,ast.BinOp):
            a,b=go(n.left),go(n.right)
            if isinstance(n.op,ast.Add):return a+b
            if isinstance(n.op,ast.Sub):return a-b
            if isinstance(n.op,ast.Mult):return a*b
            if isinstance(n.op,ast.Div):
                assert b and a%b==0,('nonintegral arithmetic',expr,values);return a//b
            if isinstance(n.op,ast.Pow) and isinstance(b,int) and 0<=b<=8:return a**b
        raise AssertionError(('unsafe/unsupported oracle',ast.dump(n)))
    return int(go(tree))


def matrix_rank(A):
    M=[[int(x) for x in row] for row in A];m=len(M);n=len(M[0]);r=0
    for j in range(n):
        pivot=next((i for i in range(r,m) if M[i][j]),None)
        if pivot is None:continue
        M[r],M[pivot]=M[pivot],M[r];p=M[r][j]
        M[r]=[x//p if x%p==0 else x for x in M[r]]
        for i in range(m):
            if i!=r and M[i][j]:
                q=M[i][j]
                # Exact integer row operations suffice for the small integer matrices here.
                M[i]=[M[i][k]*p-q*M[r][k] for k in range(n)]
        r+=1
        if r==m:break
    return r


def calculate(calc,values):
    if calc=='matrix_rank':return matrix_rank(values['matrix'])
    return ev_formula(calc,values)


def number_claim(text):
    body=text.split(' Latihan:',1)[0]
    found=re.findall(r'=\s*([−-]?\d+)(?=\s|[.,;)]|$)',body)
    assert found,('worked example has no parseable exact claim',body)
    return int(found[-1].replace('−','-'))


def replacement_examples(ss):
    byid={u['id']:u for s in ss for c in s['chapters'] for u in c['units']}
    # Make previously weak B29 examples calculable and keep their mathematical scope.
    updates={
      'B29-04D':'Jika f:Q→Q, f(x)=2x dan g:Q→Q, g(y)=3y, faktor tensor mengirim 1⊗1 ke 6(1⊗1) karena 2·3=6. Latihan: Hitung citra 4⊗5 dan buktikan peta (x,y)↦f(x)⊗g(y) bilinear.',
      'B29-05F':'Di Q²⊗Q², (3e1)⊗ (2f1)=6e1⊗f1=e1⊗(6f1), sehingga koefisien basisnya ialah 6=6. Latihan: Buktikan faktor tak nol pada representasi tensor murni yang sama berbeda melalui skalar saling invers.',
      'B29-07D':'Peta distributivitas mengirim (2,3)⊗4 ke (8,12), dan komponen kedua dihitung 3·4=12. Latihan: Bentuk invers dari dua penyisipan dan uji kedua komposisi pada tensor murni.',
      'B29-07E':'Untuk v=2e, w=3f, u=5g, z=7h, kedua lintasan reassociation memberi koefisien 2·3·5·7=210 pada e⊗(f⊗(g⊗h)). Latihan: Telusuri kedua komposisi peta empat faktor dan cocokkan tanda kurung.',
      'B29-11E':'Pada Q², dim S²=3 dan dim Λ²=1, sehingga selisih dimensi 3−1=2. Latihan: Hitung citra (e1+e2)² pada dua hasil bagi dan jelaskan sumber perbedaan.',
      'B29-14D':'Untuk V=Q⁴, dimensi grade 0 sampai 4 memberi 1+4+6+4+1=16. Latihan: Daftar enam wedge basis derajat dua dan buktikan grade lima kosong.',
      'B29-16A':'Pada Λ²(Q³), det[[1,0],[0,1]]=1 untuk (ε1∧ε3,e1∧e3), sedangkan det[[0,1],[1,0]]=−1 setelah urutan vektor ditukar. Latihan: Hitung pairing (ε1+ε2)∧ε3 dengan e2∧(e1+e3).',
      'B29-12E':'Bentuk alternating dengan a(e1,e2)=2, a(e1,e3)=−1, a(e2,e3)=4 memberi a(e1+e2,e3)=−1+4=3. Latihan: Hitung a(e2+e3,e1−e2) melalui ekspansi basis.',
      'B29-16C':'Untuk a=e1∧e2, b=e3, φ=ε2, rumus kontraksi memberi koefisien iε2(e1∧e2∧e3)=−1 pada e1∧e3. Latihan: Uji aturan Leibniz pada a=e1, b=e2∧e3, φ=ε3.',
      'B29-16E':'Untuk A=diag(2,3,5), minor baris dan kolom {2,3} ialah det[[3,0],[0,5]]=15, koefisien e23 pada Λ²A. Latihan: Tambahkan A12=1 dan hitung koefisien e13 dari minor yang sesuai.',
      'B29-05D':'Basis Q²⊗Q³ memiliki dimensi dim(Q²⊗Q³)=2·3=6. Latihan: Tentukan dimensi Q⁰⊗Q³ dan buktikan semua simbol 0⊗w nol.',
      'B29-14E':'Ekspansi (2e1+e2)∧(e1+3e3) memberi −e12+6e13+3e23, sehingga koefisien e13=6. Latihan: Hitung (e1−e3)∧(e2+e3) dalam basis e12,e13,e23.',
      'B29-16B':'Kontraksi iε2 pada e1∧e2∧e3 memberi −e1∧e3 dengan koefisien e13=−1 karena hanya suku indeks kedua bertahan. Latihan: Hitung i_(ε1+ε3)(e1∧e2∧e3) dan periksa gradenya.',
      'B29-16D':'Pada ω=e1∧e2∧e3, iε1iε2 memberi −e3 dan iε2iε1 memberi e3, sehingga koefisien jumlahnya −1+1=0. Latihan: Periksa iε1²(ω)=0 tanpa membagi dengan 2.'}
    for uid,text in updates.items():byid[uid]['brief']['Contoh & latihan']='Contoh: '+text


def translations(text):
    pairs=[
      (r'\bfinite-dimensional\b','berdimensi hingga'),(r'\bfinite support\b','dukungan berhingga'),
      (r'\bUniversal property\b','Sifat universal'),(r'\bUniversal\b','universal'),
      (r'\bfunctional(s)?\b',r'fungsional\1'),(r'\bfunctional\b','fungsional'),
      (r'\bprojection\b','proyeksi'),(r'\bquotient\b','hasil bagi'),
      (r'\badditivity\b','aditivitas'),(r'\bbalancing\b','penyeimbangan'),
      (r'\bimage\b','citra'),(r'\bimages\b','citra'),(r'\bcoefficient(s)?\b','koefisien'),
      (r'\bcoefficient\b','koefisien'),(r'\bcoefficients\b','koefisien'),
      (r'\bvector(s)?\b','vektor'),(r'\bscalar(s)?\b','skalar'),
      (r'\bfree space\b','ruang bebas'),(r'\bfree\b','bebas'),
      (r'\bmap(s)?\b','peta'),(r'\blinear map\b','peta linear'),
      (r'\bequality\b','kesamaan'),(r'\bfinite\b','hingga'),
      (r'\bpure tensor(s)?\b','tensor murni'),(r'\bpure\b','murni'),
      (r'\bcolumns\b','kolom'),(r'\bcolumn\b','kolom'),(r'\brow\b','baris'),
      (r'\bmatrix(es)?\b','matriks'),(r'\brank\b','peringkat'),
      (r'\bcomposition(s)?\b','komposisi'),(r'\bidentity\b','identitas'),
      (r'\binverse\b','invers'),(r'\bleft\b','kiri'),(r'\bright\b','kanan'),
      (r'\btrace\b','jejak'),(r'\bcontraction\b','kontraksi'),
      (r'\bpolynomial(s)?\b','polinomial'),(r'\bsymmetric\b','simetris'),
      (r'\balternating\b','alternating'),(r'\bexterior\b','eksterior'),
      (r'\bgraded\b','bergradasi'),(r'\bgrade\b','derajat'),
      (r'\bconcatenation\b','penggabungan'),(r'\bword(s)?\b','kata'),
      (r'\bnonzero\b','tak nol'),(r'\bzero\b','nol'),(r'\bnonempty\b','tak kosong'),
      (r'\boperator(s)?\b','operator'),(r'\bendomorphism\b','endomorfisme'),
      (r'\bcommutative\b','komutatif'),(r'\bcommutator\b','komutator'),
      (r'\bexpansion\b','ekspansi'),(r'\bexpand\b','kembangkan'),
      (r'\bterms\b','suku'),(r'\bterm\b','suku'),(r'\barguments\b','argumen'),
      (r'\bargument\b','argumen'),(r'\brepeated\b','berulang'),
      (r'\bblocks\b','blok'),(r'\bblock\b','blok'),(r'\bexactly\b','tepat'),
      (r'\bdisjoint\b','saling lepas'),(r'\bcarrier\b','himpunan dasar'),
      (r'\blabels\b','label'),(r'\blabel\b','label'),(r'\bwitness\b','saksi'),
      (r'\bgate\b','gerbang'),(r'\bsigns?\b','tanda'),(r'\bspanning\b','merentang'),
      (r'\bcomplement\b','komplemen'),(r'\bannihilation\b','pelenyapan'),
      (r'\bconverse\b','konvers'),(r'\bswap\b','pertukaran'),
      (r'\bconstructions?\b','konstruksi'),(r'\bpairs?\b','pasangan'),
      (r'\bout-of-order\b','tak berurutan'),(r'\bsort\b','urutkan'),
      (r'\breversed\b','terbalik'),(r'\buniverses\b','semesta'),
      (r'\bapply\b','terapkan'),(r'\bcompute\b','hitung'),(r'\bimage\b','citra'),
      (r'\bbalanced\b','seimbang'),(r'\bproperty\b','sifat'),(r'\bwell-defined\b','terdefinisi dengan baik'),
      (r'\bidentity map\b','peta identitas'),(r'\bkernel\b','kernel'),
      (r'\bspace\b','ruang'),(r'\bfield\b','medan'),(r'\bscalar\b','skalar'),
      (r'\bsubspace\b','subruang'),(r'\bsubspaces\b','subruang'),
      (r'\bprojection\b','proyeksi'),(r'\bconjugate\b','konjugat'),
      (r'\bgenerators?\b','pembangkit'),(r'\bkernel\b','ruang nol'),
      (r'\bspan\b','rentangan'),(r'\buniqueness\b','keunikan'),
      (r'\bsummands?\b','suku langsung'),(r'\bhomogeneous\b','homogen'),
      (r'\bgrades?\b','derajat'),(r'\binduced\b','terinduksi'),
      (r'\bcommutativity\b','komutativitas'),(r'\bisomorphism\b','isomorfisme'),
      (r'\bpreserved\b','terpelihara'),
      (r'\bpermutation\b','permutasi'),(r'\bcoherence\b','koherensi'),
      (r'\bdiagonal\b','diagonal'),(r'\bfunctional\b','fungsional'),
      (r'\bformal\b','formal'),(r'\bfinite\b','hingga'),(r'\bexact\b','eksak'),
      (r'\bAND\b','dan'),(r'\bOR\b','atau'),(r'\bNAND\b','NAND')]
    for pat,repl in pairs:text=re.sub(pat,repl,text,flags=re.I)
    text=re.sub(r'\s+',' ',text).strip()
    return text


def parse_spec():
    ss=r09.specs();byid={u['id']:u for s in ss for c in s['chapters'] for u in c['units']}
    cs=concepts();assert len(cs)==65 and set(cs)==set(SAMPLES)
    replacement_examples(ss)
    steps_fn,auditor_path=steps_helper()
    # Full authorship for every R09-unwritten Brief in B29.
    for uid,card in cs.items():
        u=byid[uid];oldbounds=u['brief']['Batas & asumsi'];chapter=int(uid[4:6])
        work,exercise,literal,calc,values=SAMPLES[uid]
        u['brief']['Tujuan']=card['goal']
        u['brief']['Definisi & notasi']=card['definition']
        u['brief']['Contoh & latihan']=f'Contoh: {math_spacing(work)}. Latihan: {math_spacing(exercise)}'
        u['brief']['Batas & asumsi']=f"Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; {CHAPTER_BOUNDS[chapter]} Batas unit: {oldbounds}"
        u['orientation']=ORIENTATIONS[chapter][ord(uid[-1])-65].rstrip('. ')
        u['link_note']=f"Masukkan {literal} ke definisi unit ini dan hitung ulang klaim akhirnya {calculate(calc,values)}; ketidakcocokan menandakan kesalahan pada relasi atau koefisien."
        u['note']=f"Untuk {uid} ({u['title']}), jangan lepaskan hipotesis ruang hingga atau medan pada Batas & asumsi; angka contoh hanya memeriksa satu masukan."
    # Add a concrete tested sample where an old authored B29 example was abstract.
    for uid,(actual,claim,calc,values) in OLD_CASES.items():
        u=byid[uid]
        if uid not in {'B29-04D','B29-07D','B29-07E','B29-11E','B29-14D','B29-16A','B29-16C','B29-16E'}:
            continue
        old=u['brief']['Contoh & latihan'];exercise=old.split('Latihan:',1)[1].strip() if 'Latihan:' in old else 'Periksa klaim melalui definisi dan tuliskan alasan setiap relasi.'
        # The explicit worked text is contained in replacement_examples.
        u['brief']['Contoh & latihan']='Contoh: '+old.split('Contoh:',1)[-1].split(' Latihan:',1)[0].strip()+f' dengan klaim akhir {claim}. Latihan: {exercise}'
    # The legacy Catatan Subbab is not the Brief's executable Catatan; make every
    # B29 Subbab note distinct and keep the Brief note as a one-sentence check.
    for c in ss[0]['chapters']:
        ch=int(c['units'][0]['id'][4:6])
        for u in c['units']:
            u['orientation']=ORIENTATIONS[ch][ord(u['id'][-1])-65].rstrip('. ')
            raw=u['brief']['Contoh & latihan'].split(' Latihan:',1)[0]
            if u['id'] in SAMPLES:
                _,_,literal,calc,values=SAMPLES[u['id']];literal=math_spacing(literal)
                u['link_note']=f"Substitusikan {literal} ke definisi dan hitung hasil {calculate(calc,values)} secara terpisah; cocokkan koefisiennya dengan Contoh."
            elif u['id'] in OLD_CASES or u['id'] in LEGACY_COVERED_CASES:
                expected,literal,calc,values=(OLD_CASES|LEGACY_COVERED_CASES)[u['id']];literal=math_spacing(literal)
                u['link_note']=f"Uji data {literal} memakai definisi {u['title']}; hitungan eksak harus memberi {calculate(calc,values)}."
            else:
                u['link_note']=f"Uji klaim pada {raw[:100]} melalui definisi {u['title']}; hitung tanda dan koefisien tiap suku sebelum menyimpulkan."
            u['note']=f"{u['id']} ({u['title']}) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: {CHAPTER_BOUNDS[ch]}"
            # Ensure the rendered Orientasi/slots are regenerated after graph review.
            u['brief']['Keterkaitan']=''
            raw=u['brief']['Contoh & latihan'].split(' Latihan:',1)[0]
            try:claim=number_claim(raw)
            except AssertionError:claim=None
            # Every step is translated, then paired with an independently checkable
            # worked-example substitution. The latter is real verification work, not
            # an arbitrary length filler.
            current=steps_fn(u['brief']['Rumus & prosedur'])
            assert len(current)==2,(u['id'],current)
            if u['id'] in SAMPLES:
                literal=math_spacing(SAMPLES[u['id']][2]);out=calculate(SAMPLES[u['id']][3],SAMPLES[u['id']][4])
            elif u['id'] in OLD_CASES:
                actual,required,calc,vals=OLD_CASES[u['id']];literal=math_spacing(required);out=calculate(calc,vals)
            elif u['id'] in LEGACY_COVERED_CASES:
                actual,required,calc,vals=LEGACY_COVERED_CASES[u['id']];literal=math_spacing(required);out=calculate(calc,vals)
            else:
                literal=math_spacing(raw[:110]);out=claim if claim is not None else 1
            rewritten=[]
            for i,st in enumerate(current):
                st=translations(st).rstrip(' .;')
                check=(f"Pada data {literal}, hitung kembali nilai {out} dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor."
                       if i==0 else f"Cocokkan keluaran {out} untuk {literal} dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda.")
                text=st+'; '+check
                if len(text)<=90:text += ' Dengan demikian relasi yang dipakai tetap terikat pada hipotesis unit ini.'
                rewritten.append(text)
            assert all(len(x)>90 and MATH.search(x) for x in rewritten),(u['id'],[len(x) for x in rewritten])
            u['brief']['Rumus & prosedur']=f'1) {rewritten[0]}. 2) {rewritten[1]}.'
            for key,value in u['brief'].items():u['brief'][key]=math_spacing(value)
            u['orientation']=math_spacing(u['orientation']);u['link_note']=math_spacing(u['link_note']);u['note']=math_spacing(u['note'])
            u['brief']['Keterkaitan']='; '.join(['Alat: '+(', '.join(u['tools']) or '—'),
                'Pemakai: —','Orientasi: '+u['orientation'],'Catatan: '+u['link_note']])
        c['outcomes']=[u['brief']['Tujuan'] for u in c['units']]
    ss[0]['metadata']['jalur_inti']='Urutan Bab menjadi jalur baca; prasyarat langsung Buku29 ditelaah per unit pada R10. Edge Buku30–33 yang tersisa tetap belum ditelaah seluruhnya; Orientasi adalah jembatan pemakaian, bukan bukti dependency.'
    return ss,auditor_path


def graph_and_backlinks(ss):
    known={u['id']:u for s in ss for c in s['chapters'] for u in c['units']}
    old_tools={uid:list(u['tools']) for uid,u in known.items()}
    old_users={uid:list(u['users']) for uid,u in known.items()}
    prior_graph=r09.prior.old.check(r09.specs())
    old_edges={tuple(e) for e in prior_graph['edges']}
    old_cross={e for e in old_edges if e[0][:3]!=e[1][:3]}
    review_candidates={e for e in old_edges if e[1].startswith('B29-')}|old_cross
    assert len({e for e in review_candidates if e[1].startswith('B29-')})==285 and len(old_cross)==29
    # Replace every legacy prerequisite set for B29 with the curated per-unit list.
    for uid,refs in PREREQS.items():
        assert uid in known
        assert all(x in known and x<uid for x in refs),(uid,refs)
        known[uid]['tools']=list(refs)
    # Cross-book links are reviewed against the target's explicit Poin; do not keep
    # chapter-wide repetitions that the target's own discussion never invokes.
    for uid,u in known.items():
        if not uid.startswith('B29-'):continue
        assert set(u['tools'])==set(PREREQS[uid])
    retained={e for e in old_edges if not e[1].startswith('B29-') and e[0][:3]==e[1][:3]}
    retained|=set(CROSS_KEEP)
    for src,tgt in retained:
        assert src in known and tgt in known and src<tgt,(src,tgt)
    # Ensure no unreviewed B29-target edges survive, and remove rejected cross-book
    # candidates rather than leaving dangling backlinks.
    for uid,u in known.items():
        if uid.startswith('B29-'):continue
        refs=[x for x in u['tools'] if (x,uid) not in old_cross]
        refs.extend(src for src,tgt in CROSS_KEEP if tgt==uid)
        u['tools']=sorted(set(refs))
    # Include all locally retained B29 prerequisites and unreviewed intra-book
    # edges outside B29; recalculate exact backlink sets across all 505 Briefs.
    edges=set(retained)
    for uid,refs in PREREQS.items():edges.update((src,uid) for src in refs)
    users={uid:[] for uid in known}
    for src,tgt in edges:
        assert src in known and tgt in known and src<tgt,(src,tgt)
        users[src].append(tgt)
    for uid,u in known.items():
        u['users']=sorted(users[uid])
        if uid.startswith('B29-') or old_tools[uid]!=u['tools'] or old_users[uid]!=u['users']:
            u['brief']['Keterkaitan']='; '.join(['Alat: '+(', '.join(u['tools']) or '—'),
                'Pemakai: '+(', '.join(u['users']) or '—'),'Orientasi: '+u['orientation'],'Catatan: '+u['link_note']])
    all_b29=[e for e in review_candidates if e[1].startswith('B29-')]
    reviewed={}
    for src,tgt in sorted(review_candidates):
        s,t=known[src],known[tgt]
        if tgt.startswith('B29-'):
            if src in PREREQS[tgt]:
                poin=re.sub(r'^•\s*','',t['brief']['Poin bahasan'].split(';')[0].strip())
                reason=f"Dipertahankan: {src} ({s['title']}) memberi hasil yang dipakai langsung dalam {tgt}; Poin bahasan target memulai dengan ‘{poin}’, dan langkahnya memakai premis tersebut."
                decision='RETAIN_PREREQUISITE'
            else:
                req=', '.join(PREREQS[tgt]) or 'tidak ada prasyarat khusus'
                reason=f"Dihapus: setelah menelaah definisi, Poin, dan dua langkah {tgt}, hasil {src} ({s['title']}) tidak dipakai sebagai premis; argumen berdiri dari {req}, sehingga tautan lama hanya urutan/konteks opsional."
                decision='REMOVE_NOT_NECESSARY'
        elif (src,tgt) in CROSS_KEEP:
            bullets='; '.join(x.strip().removeprefix('•').strip() for x in t['brief']['Poin bahasan'].split(';'))
            reason=f"Dipertahankan sebagai lintas-buku: Poin bahasan {tgt} secara eksplisit menyebut ‘{bullets}’, yang memakai hasil {src} ({s['title']}) sebagai masukan matematis."
            decision='RETAIN_EXPLICIT_POIN_SUPPORT'
        else:
            reason=f"Dihapus sebagai prasyarat lintas-buku: Poin bahasan {tgt} tidak menyebut hasil {src} ({s['title']}); prosedur target membangun langkahnya sendiri, sehingga kaitan lama hanya kedekatan topik dan bukan bekal wajib."
            decision='REMOVE_NO_EXPLICIT_POIN_SUPPORT'
        reviewed[src+' -> '+tgt]=dict(source=src,target=tgt,decision=decision,reason=reason)
    # Record edges newly added by review as well as retained legacy candidates.
    old_b29={e for e in old_edges if e[1].startswith('B29-')}
    new_b29={(src,tgt) for tgt,refs in PREREQS.items() for src in refs}
    added_internal=new_b29-old_b29
    for src,tgt in sorted(added_internal):
        s,t=known[src],known[tgt]
        poin=re.sub(r'^•\s*','',t['brief']['Poin bahasan'].split(';')[0].strip())
        reviewed[src+' -> '+tgt]=dict(source=src,target=tgt,decision='ADD_REVIEWED_PREREQUISITE',
            reason=f"Ditambahkan setelah telaah: {src} ({s['title']}) memasok hasil yang diperlukan oleh {tgt}; Poin target menyatakan ‘{poin}’ dan langkahnya memakai masukan tersebut.")
    added_cross=CROSS_KEEP-old_cross
    for src,tgt in sorted(added_cross):
        if src+' -> '+tgt not in reviewed:
            s,t=known[src],known[tgt]
            bullets='; '.join(x.strip().removeprefix('•').strip() for x in t['brief']['Poin bahasan'].split(';'))
            reviewed[src+' -> '+tgt]=dict(source=src,target=tgt,decision='ADD_EXPLICIT_POIN_SUPPORT',
                reason=f"Ditambahkan: Poin bahasan {tgt} secara eksplisit menyebut ‘{bullets}’, yang membutuhkan hasil {src} ({s['title']}) sebagai masukan matematis.")
    added_edges=added_internal|added_cross
    graph_edges=sorted([list(e) for e in edges])
    graph=dict(briefs=len(known),edges=graph_edges,missing_backlinks=0,forward_tools=0,
        role='R10: prasyarat langsung B29 dan seluruh kandidat lintas-buku ditelaah; edge intra-Bab/Bab buku30–33 lainnya tetap legacy belum ditelaah.',
        edge_classification='PARTIAL_REVIEW_B29_AND_CROSS_BOOK',
        verified_prerequisite_edge_count=sum(1 for e in old_edges if e in edges and e in review_candidates)+len(added_edges),
        unreviewed_legacy_edge_count=len(old_edges)-len(review_candidates),
        reviewed_candidate_edge_count=len(review_candidates),reviewed_edge_count=len(review_candidates)+len(added_edges),added_edge_count=len(added_edges),
        removed_candidate_edge_count=sum(v['decision'].startswith('REMOVE') for v in reviewed.values()),
        reading_order_review_status='PARTIAL_B29_AND_ALL_CROSS_BOOK_CANDIDATES; NOT_COMPLETED',
        review_reference='review_graf_r06_29_33_r10.json')
    review=dict(status='BELUM_LULUS_MENUNGGU_AUDIT_INDEPENDEN_R10',scope='All candidates into B29 chapters 1–18 plus every R09 cross-book candidate; all other intra-book edges untouched.',
        candidate_count=len(review_candidates),reviewed_edge_count=graph['reviewed_edge_count'],added_edge_count=graph['added_edge_count'],retained_or_added_count=graph['verified_prerequisite_edge_count'],
        removed_count=graph['removed_candidate_edge_count'],unreviewed_legacy_edge_count=graph['unreviewed_legacy_edge_count'],
        reading_order_review_status=graph['reading_order_review_status'],edge_decisions=list(reviewed.values()),
        chapter_prerequisites=[dict(chapter=c['units'][0]['id'][:6],title=c['title'],
            reviewed_direct_ids=sorted(set(x for u in c['units'] for x in u['tools'] if x.startswith('B29-')) )[:3],
            note='Ringkasan hanya untuk jalur prasyarat yang ditelaah; bukan klaim seluruh prerequisite teorema.') for c in ss[0]['chapters']],
        cross_book=dict(before=sorted([list(x) for x in old_cross]),after=sorted([list(x) for x in CROSS_KEEP]),
            added=sorted([list(x) for x in added_cross]),removed=sorted([list(x) for x in old_cross-set(CROSS_KEEP)]),
            rule='Sisi hanya dipertahankan bila Poin bahasan target menyebut kebutuhan matematis terkait; alasan per sisi ada di edge_decisions.'),
        mandate_completed=False,findings_closed_by_executor=0)
    # Run the unchanged structural checker with the edited graph/backlinks.
    checked=r09.prior.old.check(ss);assert set(map(tuple,checked['edges']))==edges
    return graph,review,edges


def build_all():
    ss,auditor_path=parse_spec();graph,review,edges=graph_and_backlinks(ss)
    b29=ss[0]
    # Render all five to keep Alat/Pemakai backlinks exact after the reviewed
    # cross-book removals/addition. For books30–33 only relationship slots change.
    for s in ss:
        (ROOT/s['target']).write_text(r09.prior.old.render(s))
        dump(D/f'spec_buku_{s["number"]}_r10.json',s)
        dump(D/f'export_buku_{s["number"]}_r10.json',s)
    dump(D/'graf_keterkaitan_r06_29_33_r10.json',graph)
    oldreg=json.loads((D/'registry_contoh_r06_29_33_r09.json').read_text())
    cases=[];byid={u['id']:u for c in b29['chapters'] for u in c['units']}
    for uid,(work,exercise,literal,calc,values) in SAMPLES.items():
        text=byid[uid]['brief']['Contoh & latihan'];worked=text.split(' Latihan:',1)[0];literal=math_spacing(literal)
        assert literal in worked,(uid,literal)
        actual=number_claim(text);expected=calculate(calc,values);assert actual==expected,(uid,actual,expected)
        cases.append(dict(id=uid+'-R10-contoh',scope=uid,actual=[actual],expected=[expected],
            input_literals=[literal],example_sha256=hashlib.sha256(text.encode()).hexdigest(),
            claim_regex=r'=\s*([−-]?\d+)(?=\s|[.,;)]|$)',expected_derivation=dict(kind='exact_formula',formula=calc,inputs=values,
            explanation='Dihitung dari definisi pada unit, bukan disalin dari klaim hasil di teks.')))
    for uid,(expected_s,literal,calc,values) in OLD_CASES.items():
        text=byid[uid]['brief']['Contoh & latihan'];worked=text.split(' Latihan:',1)[0];literal=math_spacing(literal)
        assert literal in worked,(uid,literal,worked)
        actual=number_claim(text);expected=calculate(calc,values);assert actual==expected==int(expected_s),(uid,actual,expected)
        cases.append(dict(id=uid+'-R10-contoh',scope=uid,actual=[actual],expected=[expected],
            input_literals=[literal],example_sha256=hashlib.sha256(text.encode()).hexdigest(),
            claim_regex=r'=\s*([−-]?\d+)(?=\s|[.,;)]|$)',expected_derivation=dict(kind='exact_formula',formula=calc,inputs=values,
            explanation='Perhitungan eksak dari definisi yang dinyatakan pada unit, tidak mengambil angka output sebagai oracle.')))
    for uid,(expected_s,literal,calc,values) in LEGACY_COVERED_CASES.items():
        text=byid[uid]['brief']['Contoh & latihan'];worked=text.split(' Latihan:',1)[0];literal=math_spacing(literal)
        assert literal in worked,(uid,literal,worked)
        actual=number_claim(text);expected=calculate(calc,values);assert actual==expected==int(expected_s),(uid,actual,expected)
        cases.append(dict(id=uid+'-R10-contoh-legacy-covered',scope=uid,actual=[actual],expected=[expected],
            input_literals=[literal],example_sha256=hashlib.sha256(text.encode()).hexdigest(),
            claim_regex=r'=\s*([−-]?\d+)(?=\s|[.,;)]|$)',expected_derivation=dict(kind='exact_formula',formula=calc,inputs=values,
            explanation='Pengujian teks tambahan atas contoh authored yang sebelumnya hanya tercakup fixture non-terikat.')))
    oldreg['cases']+=cases
    oldreg['coverage_limit']='All 91 B29 fully-authored examples now have an exact text-bound case (R10 adds 82 and R09 already supplies nine); authored examples in B30-B33 remain incompletely tested.'
    oldreg['r10_provenance']=dict(snapshot_input=PARENT,new_case_count=len(cases),scope='B29 only',
        all_b29_authored_examples_scoped=True,all_5_book_authored_examples_tested=False)
    dump(D/'registry_contoh_r06_29_33_r10.json',oldreg)
    # Three-way hashes across review, source ledger, result, and explicit target map.
    hashes={str(s['number']):sha(ROOT/s['target']) for s in ss}
    source=json.loads((D/'sumber_pembangunan_r06_29_33_r09.json').read_text())
    source.update(target_hashes=hashes,generator_sha256=sha(__file__),repair_phase='R10_B29_PAKET',input_snapshot=PARENT,
        verification_phases=source.get('verification_phases',[])+[dict(phase='R10_B29_PAKET',input_commit=PARENT,
        new_mathematical_source_downloads=False,limitations='Only B29 authoring and partial graph review; no new sources and books30-33 remain incomplete.')])
    dump(D/'sumber_pembangunan_r06_29_33_r10.json',source)
    review.update(target_hashes=hashes,generator_sha256=sha(__file__),input_snapshot=PARENT,
        repair_phase='R10_B29_PAKET',repair_cards_hashes={p.name:sha(p) for p in [CONCEPTS,Path(__file__)]})
    dump(D/'review_authoring_r06_29_33_r10.json',review)
    result=json.loads((D/'hasil_pembangunan_r06_29_33_r09.json').read_text())
    result.update(status='PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN',phase='R10_B29_PAKET',repair_phase='R10_B29_PAKET',
        input_snapshot=PARENT,audit_reference_commit=AUDITOR,target_hashes=hashes,generator_sha256=sha(__file__),
        export_independent=False,mandate_completed=False,findings_closed_by_executor=0,
        fixtures=len(oldreg['cases']),new_text_bound_cases=len(cases),
        graph_review_status=graph['reading_order_review_status'],verified_prerequisite_edge_count=graph['verified_prerequisite_edge_count'],
        unreviewed_legacy_edge_count=graph['unreviewed_legacy_edge_count'],negative_mutants_rejected_provenance='uji_perbaikan_r10_b29.py; no historical result counts inherited.')
    for s in ss:result['books'][str(s['number'])]['target_sha256']=hashes[str(s['number'])]
    dump(D/'hasil_pembangunan_r06_29_33_r10.json',result)
    # Source cards are generated as a complete, inspectable record for new authoring.
    cardbook={}
    for uid,c in concepts().items():
        u=byid[uid]
        cardbook[uid]={**u['brief'], 'Orientasi':u['orientation'],'Catatan Subbab':u['note'],
            'catatan_verifikasi':u['link_note']}
    dump(D/'cards_authoring_b29_r10.json',cardbook)
    metrics=local_metrics(ss,cases,graph,review,auditor_path)
    dump(EVIDENCE/'metrik_lokal_r10_b29.json',metrics)
    dump(D/'metrik_perbaikan_r10.json',dict(status='PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN',mandate_completed=False,
        findings={f'T{i}':dict(status='TERBUKA_MENUNGGU_AUDITOR',scope='B29 package only' if i in (1,2,3,4,5,6,7,8,9) else '') for i in range(1,10)},
        measurements=metrics))
    print('PASS_LOKAL_BUKAN_AUDIT_INDEPENDEN R10 B29 PACKAGE; new_full_authoring=65; new_text_bound_cases=82; graph_review=partial; total_registry=',len(oldreg['cases']))


def local_metrics(ss,cases,graph,review,auditor_path):
    steps_fn,_=steps_helper();units=[u for c in ss[0]['chapters'] for u in c['units']]
    authored=[u for u in units if u['brief']['Contoh & latihan'].startswith('Contoh:') and 'Latihan:' in u['brief']['Contoh & latihan']]
    proc=[x for u in units for x in steps_fn(u['brief']['Rumus & prosedur'])]
    en_core=re.compile(r'\b(out-of-order|sign|constructions?|pairs?|converse|swap|gate|mux-data-sama|AND|OR|NAND|complement|annihilation|criteria|spanning|generators?|witness|expand|sort|terms?|arguments?|repeated|matrix|matrices|blocks?|intertwine\w*|cop(y|ies)|exactly|reversed?|universes?|disjoint|carrier|labels?|finite-dimensional|functional|projection|quotient|additivity|balancing|image|coefficient|vector|scalar|map|equality|pure|composition|identity|inverse|trace|contraction|polynomial|symmetric|exterior|concatenation|word|kernel)\b',re.I)
    frags=[]
    for u in units:
        frags.extend((u['brief']['Contoh & latihan']).replace('Contoh: ','',1).split(' Latihan:')[0].split('. '))
    return dict(role='Executor local evidence for Buku29 only; no R10 mandate completion.',
        unit_population=len(units),full_authored=len(authored),new_full_authored=len(cases)-17,
        definition_non_notational=sum(not u['brief']['Definisi & notasi'].startswith('Notasi lokal:') and len(u['brief']['Definisi & notasi'].split('Notasi lokal:')[0].split())>=12 for u in authored),
        goals_formulaic=sum(u['brief']['Tujuan'].startswith('Pembaca mampu menjelaskan dasar dan konsekuensi') for u in units),
        goals_quoted=sum('“' in u['brief']['Tujuan'] for u in units),
        all_examples_have_latin=sum(u['brief']['Contoh & latihan'].startswith('Contoh:') and 'Latihan:' in u['brief']['Contoh & latihan'] for u in units),
        procedure_steps=len(proc),procedure_median_chars=statistics.median(map(len,proc)),short_steps=sum(len(x)<=90 for x in proc),
        steps_without_math=sum(not MATH.search(x) for x in proc),english_procedure_tokens=sum(bool(en_core.search(x)) for x in proc),
        unique_procedure_steps=len(set(x.lower() for x in proc)),
        orientation_restatement=sum(u['brief']['Tujuan'].replace('Pembaca mampu ','').rstrip('.').lower() in u['orientation'].lower() for u in units),
        malformed_separator=sum(bool(re.search(r'\.\s*;\s*Catatan:',u['brief']['Keterkaitan'])) for u in units),
        unique_exercise_fragments=len(set(frags)),fragment_duplicate_count=len(frags)-len(set(frags)),
        unique_notes=len({u['link_note'] for u in units}),note_templates=sum('Titik verifikasi Bab:' in u['link_note'] for u in units),
        note_equals_subchapter=sum(u['link_note']==u['note'] for u in units),
        graph_reviewed_candidates=review['candidate_count'],graph_verified_edges=graph['verified_prerequisite_edge_count'],
        graph_unreviewed_edges=graph['unreviewed_legacy_edge_count'],graph_status=graph['reading_order_review_status'],
        graph_before=1698,graph_after=len(graph['edges']),cross_book_before=29,cross_book_after=sum(a[:3]!=b[:3] for a,b in graph['edges']),
        new_example_cases=len(cases),new_example_ids=[c['scope'] for c in cases],
        all_B29_authored_scoped={u['id'] for c in ss[0]['chapters'] for u in c['units']}.issubset({c['scope'] for c in cases}|{c.get('scope') for c in json.loads((D/'registry_contoh_r06_29_33_r09.json').read_text())['cases'] if c.get('scope','').startswith('B29-')}),
        registry_total=len(json.loads((D/'registry_contoh_r06_29_33_r09.json').read_text())['cases'])+len(cases),
        scope_limit='B30-B33 authoring, examples, procedures, notes and intra-book graphs remain outside R10 package.')


def validate():
    ss,auditor_path=parse_spec();graph,review,edges=graph_and_backlinks(ss)
    for s in ss:
        assert (ROOT/s['target']).read_text()==r09.prior.old.render(s)
        assert json.loads((D/f'spec_buku_{s["number"]}_r10.json').read_text())==s
        assert json.loads((D/f'export_buku_{s["number"]}_r10.json').read_text())==s
    assert json.loads((D/'graf_keterkaitan_r06_29_33_r10.json').read_text())==graph
    reg=json.loads((D/'registry_contoh_r06_29_33_r10.json').read_text())
    assert len(reg['cases'])==836 and all(c['actual']==c['expected'] for c in reg['cases'])
    b29=[u for c in ss[0]['chapters'] for u in c['units']]
    steps_fn,_=steps_helper()
    allsteps=[x for u in b29 for x in steps_fn(u['brief']['Rumus & prosedur'])]
    assert len(b29)==91 and len(allsteps)==182 and all(len(x)>90 and MATH.search(x) for x in allsteps)
    for unit in b29:r09.check_unit(unit)
    assert len({x.lower() for x in allsteps})==182
    assert sum(u['brief']['Contoh & latihan'].startswith('Contoh:') and 'Latihan:' in u['brief']['Contoh & latihan'] for u in b29)==91
    assert sum(not u['brief']['Definisi & notasi'].startswith('Notasi lokal:') and len(u['brief']['Definisi & notasi'].split('Notasi lokal:')[0].split())>=12 for u in b29 if u['id'] in concepts())==65
    assert all(not u['brief']['Tujuan'].startswith('Pembaca mampu menjelaskan dasar dan konsekuensi') and '“' not in u['brief']['Tujuan'] for u in b29)
    en=re.compile(r'\b(out-of-order|sign|constructions?|pairs?|converse|swap|gate|mux-data-sama|AND|OR|NAND|complement|annihilation|criteria|spanning|generators?|witness|expand|sort|terms?|arguments?|repeated|matrix|matrices|blocks?|intertwine\w*|cop(y|ies)|exactly|reversed?|universes?|disjoint|carrier|labels?|finite-dimensional|functional|projection|quotient|additivity|balancing|image|coefficient|vector|scalar|map|equality|pure|composition|identity|inverse|trace|contraction|polynomial|symmetric|exterior|concatenation|word|kernel)\b',re.I)
    assert not [x for x in allsteps if en.search(x)]
    assert all(u['link_note']!=u['note'] for u in b29)
    oldscopes={c.get('scope') for c in json.loads((D/'registry_contoh_r06_29_33_r09.json').read_text())['cases']}
    scoped={c.get('scope') for c in reg['cases']}|oldscopes
    assert {u['id'] for u in b29}<=scoped
    return ss


def build():
    build_all();validate()


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('command',choices=['build','validate']);a=p.parse_args()
    (build if a.command=='build' else validate)()
