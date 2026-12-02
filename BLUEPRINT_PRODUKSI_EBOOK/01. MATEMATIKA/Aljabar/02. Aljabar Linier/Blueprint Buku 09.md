# Ruang Vektor dan Transformasi Linear: Basis, Kernel, dan Isomorfisme

## Daftar Bab Buku 09

<details>
<summary><strong>Bab 1: Medan skalar dan aksioma ruang vektor</strong></summary>

**Catatan:** Memindahkan fokus dari susunan angka menuju himpunan dengan operasi dan medan yang dinyatakan eksplisit.

<details>
<summary><strong>A. Menetapkan medan sebelum membahas vektor</strong></summary>

**Catatan:** Dimensi tidak bermakna lengkap sebelum medan skalarnya disebut.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan peran skalar dan objek vektor.
- **Poin bahasan:** ℝ; ℂ; operasi; medan tetap.
- **Definisi & notasi:** V atas 𝔽 dengan 𝔽=ℝ atau ℂ.
- **Rumus & prosedur:** nyatakan medan → tentukan jenis elemen V → periksa operasi.
- **Contoh & latihan:** ℂ mempunyai basis (1,i) atas ℝ tetapi (1) atas ℂ.
- **Batas & asumsi:** Tidak membangun teori medan umum; ℂ hanya memerlukan aljabar dasar, bukan analisis kompleks.
- **Keterkaitan:** Perubahan medan diuji lagi pada Bab 6E dan linearitas pada Bab 10F.

</details>

<details>
<summary><strong>B. Aksioma penjumlahan vektor</strong></summary>

**Catatan:** Daftar lengkap mencegah pemeriksaan berhenti setelah melihat penutupan.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa struktur aditif tanpa bergantung bentuk koordinat.
- **Poin bahasan:** tertutup; asosiatif; komutatif; nol; lawan.
- **Definisi & notasi:** u+v∈V, (u+v)+w=u+(v+w), u+v=v+u, v+0=v, v+(−v)=0.
- **Rumus & prosedur:** daftar aksioma → cocokkan operasi → bedakan nol skalar dan nol vektor.
- **Contoh & latihan:** [1,2]+[3,−2]=[4,0] pada ℝ²; nolnya [0,0].
- **Batas & asumsi:** Menunjukkan satu contoh benar tidak membuktikan aksioma untuk semua elemen.
- **Keterkaitan:** Operasi warisan memungkinkan uji subruang lebih pendek pada Bab 2A.

</details>

<details>
<summary><strong>C. Aksioma perkalian skalar</strong></summary>

**Catatan:** Dua distributivitas melibatkan jenis penjumlahan berbeda sehingga ditulis terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa kompatibilitas aksi skalar dengan dua penjumlahan.
- **Poin bahasan:** 1v=v; a(bv)=(ab)v; dua distributivitas.
- **Definisi & notasi:** a(u+v)=au+av dan (a+b)v=av+bv.
- **Rumus & prosedur:** pilih v,u,a,b sembarang → verifikasi tiap identitas dari operasi yang didefinisikan.
- **Contoh & latihan:** 2([1,0]+[0,1])=[2,2]=2[1,0]+2[0,1].
- **Batas & asumsi:** Penutupan skalar juga diperlukan; operasi tidak boleh diasumsikan operasi standar tanpa definisi.
- **Keterkaitan:** Menjadi dasar kombinasi linear Bab 3A dan pembuktian linearitas Bab 10A.

</details>

<details>
<summary><strong>D. Polinomial, matriks, dan fungsi sebagai vektor</strong></summary>

**Catatan:** Objek berbeda dapat memakai aksioma yang sama tanpa dianggap identik secara literal.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali ruang selain ℝⁿ dengan operasi titik demi titik.
- **Poin bahasan:** P₂; M₂₂; fungsi pada himpunan hingga.
- **Definisi & notasi:** P₂={a+bt+ct²:a,b,c∈𝔽}; (f+g)(s)=f(s)+g(s).
- **Rumus & prosedur:** nyatakan nol dan skalar → buktikan tertutup → gunakan hukum skalar.
- **Contoh & latihan:** (1+t)+(2−t+t²)=3+t²; 2[1,0;0,1]=[2,0;0,2].
- **Batas & asumsi:** Tidak memakai diferensiasi/integrasi sebagai contoh utama; turunan dan integral vektor milik Calculus.
- **Keterkaitan:** Basis untuk ketiga jenis ruang dibangun pada Bab 5B–D.

</details>

<details>
<summary><strong>E. Akibat aksioma dan contoh bukan ruang</strong></summary>

**Catatan:** Satu saksi cukup menolak klaim universal, berbeda dari verifikasi semua aksioma.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan 0v=0 serta menolak himpunan yang gagal satu aksioma.
- **Poin bahasan:** pembatalan aditif; skalar nol; kegagalan penutupan.
- **Definisi & notasi:** 0v=(0+0)v=0v+0v sehingga 0v=0.
- **Rumus & prosedur:** buktikan konsekuensi umum → cari saksi kegagalan pada kandidat ruang.
- **Contoh & latihan:** {(x,y):x&gt;0} gagal skalar −1 karena (1,0) berpindah ke (−1,0).
- **Batas & asumsi:** Himpunan dan operasi harus tetap; jangan mengubah operasi untuk menyelamatkan contoh tanpa menyatakannya.
- **Keterkaitan:** Strategi penyangkal dipakai pada subruang afin Bab 2C.

</details>

</details>

<details>
<summary><strong>Bab 2: Subruang dan kendala homogen</strong></summary>

**Catatan:** Menguji himpunan bagian dengan operasi warisan dan membedakan syarat linear homogen dari batas nonlinear.

<details>
<summary><strong>A. Uji subruang dengan kombinasi dua vektor</strong></summary>

**Catatan:** Syarat nonkosong tidak boleh dihilangkan karena penutupan saja berlaku hampa pada himpunan kosong.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kriteria singkat subruang.
- **Poin bahasan:** nonkosong; au+bv; aksioma diwarisi.
- **Definisi & notasi:** U≤V iff U≠∅ dan au+bv∈U untuk semua u,v∈U,a,b∈𝔽.
- **Rumus & prosedur:** buktikan arah perlu → ambil a=b=0 untuk nol → pulihkan penutupan dan lawan.
- **Contoh & latihan:** U={(x,y):x+y=0}; 2(1,−1)+3(2,−2)=(8,−8)∈U.
- **Batas & asumsi:** U menggunakan operasi dan medan yang sama dengan V.
- **Keterkaitan:** Dasar pembuktian kernel dan image subruang pada Bab 11A–B.

</details>

<details>
<summary><strong>B. Sistem homogen sebagai subruang</strong></summary>

**Catatan:** Homogenitas adalah alasan ketertutupan, bukan sekadar bentuk jawaban parametrik.

**Brief:**
- **Tujuan:** Pembaca mampu mengangkat ruang nol konkret menjadi subruang abstrak.
- **Poin bahasan:** persamaan homogen; penutupan; nol.
- **Definisi & notasi:** U={x∈ℝ³:x₁+x₂+x₃=0}.
- **Rumus & prosedur:** substitusi nol → jumlahkan dua persamaan → skalakan → simpulkan.
- **Contoh & latihan:** (1,−1,0)+(0,1,−1)=(1,0,−1) tetap memenuhi kendala.
- **Batas & asumsi:** Tidak mengulang prosedur eliminasi Buku 07; fokus alasan struktural.
- **Keterkaitan:** Parameterisasi memberi basis subruang pada Bab 5A dan kernel pada Bab 11C.

</details>

<details>
<summary><strong>C. Himpunan afin yang bukan subruang</strong></summary>

**Catatan:** Terjemahan himpunan tidak boleh mengubah istilah ruang solusi menjadi ruang vektor secara otomatis.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kendala nonhomogen umumnya menghasilkan translasi.
- **Poin bahasan:** nol tidak lolos; pangkal; arah homogen.
- **Definisi & notasi:** S={v:ℓ(v)=1} untuk ℓ linear tak nol.
- **Rumus & prosedur:** uji nol → tolak subruang → bandingkan selisih dua anggota.
- **Contoh & latihan:** x+y=1 memuat (1,0),(0,1), tetapi tidak (0,0).
- **Batas & asumsi:** Himpunan kosong juga bukan subruang; kasus ruas kanan nol berbeda.
- **Keterkaitan:** Serat transformasi ditulis x₀+ker(T) pada Bab 11E.

</details>

<details>
<summary><strong>D. Subruang polinomial dari syarat nilai</strong></summary>

**Catatan:** Contoh menguji struktur fungsi tanpa mengambil materi kalkulus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan evaluasi nol memberi subruang P₂.
- **Poin bahasan:** nilai pada titik tetap; koefisien; penutupan.
- **Definisi & notasi:** U={p∈P₂:p(1)=0}.
- **Rumus & prosedur:** evaluasi ap+bq pada 1 → gunakan nilai nol → simpulkan.
- **Contoh & latihan:** 1−t dan t²−t berada di U; jumlahnya 1−2t+t² juga di U.
- **Batas & asumsi:** Titik input tetap; polinomial nol tetap termasuk.
- **Keterkaitan:** Evaluasi menjadi transformasi linear pada Bab 10C dan objek kernel Bab 11D.

</details>

<details>
<summary><strong>E. Subruang matriks dengan kendala entri</strong></summary>

**Catatan:** Struktur yang dikenal dari Buku 08 kini ditafsirkan sebagai ruang yang dapat diberi basis.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan matriks simetris membentuk subruang.
- **Poin bahasan:** transpose linear; ukuran sama; parameter entri.
- **Definisi & notasi:** S={A∈M₂₂(ℝ):Aᵀ=A}.
- **Rumus & prosedur:** periksa nol → transpose aA+bB → gunakan simetri.
- **Contoh & latihan:** [1,2;2,3]+[0,1;1,0]=[1,3;3,3].
- **Batas & asumsi:** Tidak membahas eigen matriks simetris atau definiteness.
- **Keterkaitan:** Basis simetris dibangun pada Bab 5C dan jumlah langsung pada Bab 9D.

</details>

<details>
<summary><strong>F. Gabungan dua subruang tidak selalu subruang</strong></summary>

**Catatan:** Contoh geometris kecil menyiapkan operasi jumlah yang benar.

**Brief:**
- **Tujuan:** Pembaca mampu memberi contoh tandingan terhadap penutupan gabungan.
- **Poin bahasan:** dua sumbu; jumlah lintas anggota; beda union dan sum.
- **Definisi & notasi:** U∪W berbeda dari U+W.
- **Rumus & prosedur:** ambil u∈U dan w∈W → u+w mungkin di luar gabungan.
- **Contoh & latihan:** U=span(1,0),W=span(0,1): (1,1)∉U∪W.
- **Batas & asumsi:** Gabungan subruang menjadi subruang bila salah satunya memuat yang lain; jangan menyatakan tidak pernah.
- **Keterkaitan:** U+W dan irisan dipelajari sistematis pada Bab 8.

</details>

</details>

<details>
<summary><strong>Bab 3: Kombinasi linear dan span</strong></summary>

**Catatan:** Menjelaskan konstruksi subruang terkecil dari pembangkit dan membedakan keberadaan representasi dari keunikannya.

<details>
<summary><strong>A. Kombinasi linear berhingga</strong></summary>

**Catatan:** Kata berhingga menjaga pemisahan aljabar dari deret dan topologi.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun vektor dari koefisien dan pembangkit.
- **Poin bahasan:** daftar hingga; koefisien; hasil dalam ruang.
- **Definisi & notasi:** Σᵢaᵢvᵢ adalah kombinasi linear berhingga.
- **Rumus & prosedur:** tentukan koefisien → hitung operasi → verifikasi jenis objek.
- **Contoh & latihan:** 2(1,0,1)+3(0,1,1)=(2,3,5).
- **Batas & asumsi:** Span aljabar memakai jumlah berhingga, juga ketika himpunan pembangkit tak hingga.
- **Keterkaitan:** Penutupan kombinasi memberi subruang pada Bab 3B.

</details>

<details>
<summary><strong>B. Span sebagai subruang terkecil</strong></summary>

**Catatan:** Minimalitas adalah klaim inklusi yang harus dibuktikan, bukan hanya deskripsi gambar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan span(S) sama dengan irisan subruang yang memuat S.
- **Poin bahasan:** memuat nol; tertutup; minimalitas.
- **Definisi & notasi:** span(S)={Σhingga aᵢsᵢ}.
- **Rumus & prosedur:** buktikan span subruang → memuat S → setiap subruang yang memuat S memuat semua kombinasinya.
- **Contoh & latihan:** span{(1,0,1),(0,1,1)}={(a,b,a+b)}.
- **Batas & asumsi:** span(∅)={0} menggunakan jumlah kosong, bukan himpunan kosong.
- **Keterkaitan:** Digunakan saat menggabungkan pembangkit pada Bab 8B.

</details>

<details>
<summary><strong>C. Keanggotaan span melalui sistem koefisien</strong></summary>

**Catatan:** Solusi satu komponen saja belum memenuhi semua syarat representasi.

**Brief:**
- **Tujuan:** Pembaca mampu memutuskan apakah target dapat dibangun.
- **Poin bahasan:** target; koefisien tak diketahui; konsistensi.
- **Definisi & notasi:** a(1,0,1)+b(0,1,1)=(x,y,z) iff z=x+y.
- **Rumus & prosedur:** cocokkan komponen → selesaikan a,b → cek komponen tersisa.
- **Contoh & latihan:** (2,3,5) lolos, (2,3,6) tidak.
- **Batas & asumsi:** Eliminasi hanya alat dari Buku 07; pembaca tetap menyatakan alasan keanggotaan.
- **Keterkaitan:** Konsistensi Ax=b ditafsirkan sebagai keanggotaan image pada Bab 11B.

</details>

<details>
<summary><strong>D. Menghapus pembangkit redundan</strong></summary>

**Catatan:** Pembaca diminta menjelaskan apa yang tetap setelah daftar dipendekkan.

**Brief:**
- **Tujuan:** Pembaca mampu mempertahankan span ketika satu pembangkit kombinasi yang lain.
- **Poin bahasan:** relasi nontrivial; penghapusan; span tidak berubah.
- **Definisi & notasi:** bila v₃=v₁+2v₂ maka span(v₁,v₂,v₃)=span(v₁,v₂).
- **Rumus & prosedur:** tulis v₃ sebagai kombinasi → substitusi setiap kemunculan → buktikan dua inklusi.
- **Contoh & latihan:** (1,2,3)=(1,0,1)+2(0,1,1).
- **Batas & asumsi:** Tidak semua pembangkit boleh dihapus; harus ada relasi yang membenarkan.
- **Keterkaitan:** Proses ini mengekstrak basis pada Bab 6B.

</details>

<details>
<summary><strong>E. Ruang polinomial semua derajat</strong></summary>

**Catatan:** Contoh ini menandai batas teorema dimensi hingga sebelum penggunaannya.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan pembangkit tak hingga dari kombinasi tak hingga.
- **Poin bahasan:** 1,t,t²,…; koefisien hampir semua nol; tiada basis hingga.
- **Definisi & notasi:** 𝔽[t]=span{tᵏ:k≥0}.
- **Rumus & prosedur:** ambil polinomial sembarang → tulis sebagai kombinasi berhingga dari {tᵏ:k≥0} → simpulkan setiap anggota 𝔽[t] berderajat berhingga; bukti bahwa tidak ada pembangkit berhingga dibuktikan umum pada Bab 6F.
- **Contoh & latihan:** 3−2t+5t⁴=3·1−2·t+5·t⁴ adalah satu kombinasi berhingga; latihan: tulis t⁷−4t²+1 sebagai kombinasi berhingga dan sebutkan suku-suku tak nolnya.
- **Batas & asumsi:** Tidak menganggap deret formal atau fungsi analitik sebagai polinomial.
- **Keterkaitan:** Pembuktian 𝔽[t] tak berdimensi hingga menjadi milik Bab 6F; syarat hingga juga dipakai pada rank–nullity Bab 12.

</details>

</details>

<details>
<summary><strong>Bab 4: Kebebasan linear dan relasi</strong></summary>

**Catatan:** Menentukan kapan koefisien representasi dapat dibaca unik serta menguji dependensi di beberapa jenis ruang.

<details>
<summary><strong>A. Relasi nol dan definisi independen</strong></summary>

**Catatan:** Dua koordinat dapat menjadi saksi umum tanpa mencoba banyak koefisien.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kebebasan melalui koefisien relasi nol.
- **Poin bahasan:** relasi trivial; semua koefisien nol; daftar terurut.
- **Definisi & notasi:** (v₁,…,vₖ) bebas iff Σaᵢvᵢ=0 ⇒ semua aᵢ=0.
- **Rumus & prosedur:** tulis relasi → cocokkan komponen → tutup semua koefisien.
- **Contoh & latihan:** (1,0,1),(0,1,1) bebas karena komponen pertama dan kedua menentukan a=b=0.
- **Batas & asumsi:** Kebebasan adalah sifat daftar, bukan kualitas sebuah vektor tanpa konteks.
- **Keterkaitan:** Keunikan representasi dibuktikan pada Bab 4F.

</details>

<details>
<summary><strong>B. Dependensi dari satu relasi nontrivial</strong></summary>

**Catatan:** Saksi nontrivial memberi penolakan yang dapat diperiksa langsung.

**Brief:**
- **Tujuan:** Pembaca mampu membangun saksi koefisien yang menggugurkan independensi.
- **Poin bahasan:** relasi eksplisit; satu koefisien tak nol; redundansi.
- **Definisi & notasi:** v₁+2v₂−v₃=0.
- **Rumus & prosedur:** hitung kombinasi → tunjukkan hasil nol → nyatakan koefisien tidak semua nol.
- **Contoh & latihan:** v₁=(1,0,1),v₂=(0,1,1),v₃=(1,2,3).
- **Batas & asumsi:** Sekadar menghitung banyak vektor tanpa dimensi yang telah diketahui belum menjadi bukti.
- **Keterkaitan:** Hubungannya dengan penghapusan pembangkit ada pada Bab 3D.

</details>

<details>
<summary><strong>C. Vektor nol, pengulangan, dan daftar kosong</strong></summary>

**Catatan:** Kasus kosong diperlukan agar ruang nol memiliki basis yang konsisten dengan definisi.

**Brief:**
- **Tujuan:** Pembaca mampu menangani kasus batas kebebasan tanpa pengecualian diam-diam.
- **Poin bahasan:** nol; dua vektor sama; daftar kosong.
- **Definisi & notasi:** daftar kosong bebas; daftar yang memuat nol dependen.
- **Rumus & prosedur:** tulis relasi satu atau dua koefisien → bandingkan kasus tanpa anggota.
- **Contoh & latihan:** (0,0) sendiri dependen karena 1·(0,0)=0; dua salinan (1,0) memiliki koefisien 1,−1.
- **Batas & asumsi:** Daftar berulang diperlakukan sebagai daftar, bukan himpunan yang otomatis membuang duplikat.
- **Keterkaitan:** Basis ruang nol dan dimensi nol dibahas pada Bab 5E.

</details>

<details>
<summary><strong>D. Independensi polinomial dari koefisien</strong></summary>

**Catatan:** Identitas koefisien menyediakan bukti untuk semua input sekaligus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan daftar polinomial bebas secara identitas.
- **Poin bahasan:** kesamaan polinomial; koefisien tiap pangkat; variabel formal.
- **Definisi & notasi:** a+bt+ct²=0 sebagai polinomial iff a=b=c=0.
- **Rumus & prosedur:** perluas relasi → cocokkan koefisien → jangan hanya uji satu nilai t.
- **Contoh & latihan:** (1,1+t,t²) bebas; a+b(1+t)+ct²=0 memberi b=c=a=0.
- **Batas & asumsi:** Kesamaan nilai pada satu titik bukan kesamaan polinomial.
- **Keterkaitan:** Teknik digunakan dalam koordinat polinomial Bab 7C dan evaluasi Bab 13C.

</details>

<details>
<summary><strong>E. Independensi matriks melalui entri</strong></summary>

**Catatan:** Struktur matriks tidak memerlukan teori determinan untuk mengenali basis standar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan independensi pembangkit matriks tanpa meratakan secara sembarang.
- **Poin bahasan:** entri pembaca koefisien; M₂₂; basis kandidat.
- **Definisi & notasi:** Eᵢⱼ memiliki satu entri 1 pada posisi i,j.
- **Rumus & prosedur:** samakan ΣaᵢⱼEᵢⱼ dengan nol → baca tiap entri.
- **Contoh & latihan:** E₁₁,E₁₂,E₂₁,E₂₂ bebas karena setiap koefisien adalah satu entri hasil.
- **Batas & asumsi:** Perataan entri boleh dipakai hanya dengan urutan yang dinyatakan.
- **Keterkaitan:** Jumlah empat koefisien menentukan dimensi M₂₂ pada Bab 5C.

</details>

<details>
<summary><strong>F. Keunikan representasi pada span</strong></summary>

**Catatan:** Pemisahan eksistensi dan keunikan mengantar definisi basis tanpa melingkar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ekuivalensi independensi dan representasi unik di span.
- **Poin bahasan:** selisih dua ekspresi; nol; eksistensi terpisah.
- **Definisi & notasi:** Σaᵢvᵢ=Σbᵢvᵢ memberi Σ(aᵢ−bᵢ)vᵢ=0.
- **Rumus & prosedur:** buktikan independen ⇒ paling banyak satu → gunakan dua ekspresi nol untuk arah balik.
- **Contoh & latihan:** (2,3,5)=2(1,0,1)+3(0,1,1) secara unik pada span kedua vektor.
- **Batas & asumsi:** Unik di span belum berarti daftar membangun seluruh ruang ambien.
- **Keterkaitan:** Dua syarat basis disatukan pada Bab 5A.

</details>

</details>

<details>
<summary><strong>Bab 5: Basis pada beberapa jenis ruang</strong></summary>

**Catatan:** Memadukan span dan independensi serta memperjelas ruang yang sedang diberi basis.

<details>
<summary><strong>A. Dua syarat basis dan ruang ambien</strong></summary>

**Catatan:** Dua bukti pendek lebih informatif daripada mengatakan vektor tampak berbeda arah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan suatu daftar merupakan basis bagi ruang yang disebut.
- **Poin bahasan:** spanning; independensi; ambient space.
- **Definisi & notasi:** B basis V iff span(B)=V dan B bebas.
- **Rumus & prosedur:** buktikan tiap v∈V terwakili → buktikan relasi nol trivial.
- **Contoh & latihan:** (1,0,1),(0,1,1) basis bidang z=x+y, bukan basis ℝ³.
- **Batas & asumsi:** Klaim basis harus selalu menyebut V.
- **Keterkaitan:** Menggunakan Bab 3B dan Bab 4A; koordinat relatif diperkenalkan Bab 7.

</details>

<details>
<summary><strong>B. Basis standar dan basis bergeser polinomial</strong></summary>

**Catatan:** Basis bergeser mengubah koefisien tanpa mengubah polinomial.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan basis berbeda untuk P₂.
- **Poin bahasan:** koefisien baku; pengembangan (t−1)²; independensi.
- **Definisi & notasi:** E=(1,t,t²), B=(1,t−1,(t−1)²).
- **Rumus & prosedur:** tulis ekspansi → bentuk hubungan segitiga → buktikan span dan bebas.
- **Contoh & latihan:** 1+t²=2+2(t−1)+(t−1)².
- **Batas & asumsi:** Derajat paling tinggi dua mencakup nol; tidak memakai turunan Taylor.
- **Keterkaitan:** Koordinat contoh ini dihitung lagi pada Bab 7C dan isomorfisme Bab 16B.

</details>

<details>
<summary><strong>C. Basis matriks umum dan simetris</strong></summary>

**Catatan:** Simetri menyatukan dua posisi entri menjadi satu parameter bebas.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun basis M₂₂ dan subruang simetris.
- **Poin bahasan:** unit matriks; pasangan entri luar diagonal; jumlah pembangkit.
- **Definisi & notasi:** basis simetris ialah E₁₁,E₁₂+E₂₁,E₂₂.
- **Rumus & prosedur:** tulis matriks sembarang sesuai bentuk → baca koefisien → buktikan unik.
- **Contoh & latihan:** [a,b;b,c]=aE₁₁+b(E₁₂+E₂₁)+cE₂₂, sehingga dimensinya 3.
- **Batas & asumsi:** Dimensi dasar dibenarkan jumlah basis, bukan jumlah entri tercetak semata.
- **Keterkaitan:** Hasil digunakan pada dekomposisi matriks Bab 9D.

</details>

<details>
<summary><strong>D. Basis fungsi pada himpunan hingga</strong></summary>

**Catatan:** Setiap nilai fungsi dibaca oleh satu indikator sehingga contoh abstrak tetap konkret.

**Brief:**
- **Tujuan:** Pembaca mampu membangun basis indikator tanpa kalkulus.
- **Poin bahasan:** domain tiga titik; nilai bebas; indikator δⱼ.
- **Definisi & notasi:** X={a,b,c}, δⱼ(s)=1 jika s=j dan 0 selainnya.
- **Rumus & prosedur:** tulis f=Σf(j)δⱼ → evaluasi di tiap titik untuk independensi.
- **Contoh & latihan:** f(a)=2,f(b)=−1,f(c)=3 memberi f=2δₐ−δ_b+3δ_c.
- **Batas & asumsi:** Tidak memperluas klaim basis hingga ini ke semua fungsi pada domain tak hingga.
- **Keterkaitan:** Evaluasi dan ruang dual dipadukan pada Bab 18A–B.

</details>

<details>
<summary><strong>E. Basis ruang nol dan batas klaim daftar</strong></summary>

**Catatan:** Kasus nol menyelesaikan definisi basis secara konsisten pada ujung paling kecil.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan mengapa basis {0} salah bagi ruang {0}.
- **Poin bahasan:** span kosong; relasi trivial; dimensi nol.
- **Definisi & notasi:** basis {0} adalah daftar kosong dan dim{0}=0.
- **Rumus & prosedur:** cek span daftar kosong → cek independensi hampa → bandingkan daftar berisi nol.
- **Contoh & latihan:** daftar ((0,0)) memiliki span {0} tetapi dependen.
- **Batas & asumsi:** Tidak menyamakan nol vektor dengan daftar kosong atau himpunan kosong ruang.
- **Keterkaitan:** Berguna untuk kernel trivial pada Bab 11A dan rank penuh Bab 12C.

</details>

</details>

<details>
<summary><strong>Bab 6: Dimensi, pertukaran, dan perluasan basis</strong></summary>

**Catatan:** Memberi landasan ukuran ruang yang tidak bergantung pilihan basis serta menandai hipotesis hingga.

<details>
<summary><strong>A. Lemma pertukaran dan ukuran daftar</strong></summary>

**Catatan:** Pertukaran menyediakan alasan ukuran basis sama, bukan asumsi dari gambar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan daftar bebas tidak lebih panjang dari pembangkit hingga.
- **Poin bahasan:** pertukaran satu vektor; koefisien tak nol; iterasi.
- **Definisi & notasi:** daftar bebas panjang r dan pembangkit panjang n memberi r≤n.
- **Rumus & prosedur:** gantikan pembangkit dengan vektor bebas satu per satu → pilih koefisien tak nol → pertahankan span.
- **Contoh & latihan:** (1,0),(0,1),(1,1) tidak mungkin bebas pada ruang yang dibangun dua vektor.
- **Batas & asumsi:** Pembagian hanya oleh koefisien yang telah dibuktikan tak nol.
- **Keterkaitan:** Dipakai dua arah pada Bab 6D dan pembatas dimensi kernel Bab 12.

</details>

<details>
<summary><strong>B. Mengekstrak basis dari pembangkit</strong></summary>

**Catatan:** Proses berhenti karena panjang daftar berkurang, bukan karena memilih vektor secara acak.

**Brief:**
- **Tujuan:** Pembaca mampu menghapus redundansi sampai tersisa basis.
- **Poin bahasan:** daftar pembangkit hingga; penghapusan aman; berhenti.
- **Definisi & notasi:** hapus vⱼ bila berada dalam span anggota lain.
- **Rumus & prosedur:** pilih relasi nontrivial → isolasi satu vⱼ → hapus → ulangi sampai bebas.
- **Contoh & latihan:** dari (1,0,1),(0,1,1),(1,2,3) buang anggota ketiga.
- **Batas & asumsi:** Hasil basis mungkin tidak tunggal; ruang span harus tetap.
- **Keterkaitan:** Memakai Bab 3D dan lemma dependensi Bab 4B.

</details>

<details>
<summary><strong>C. Memperluas daftar bebas menjadi basis</strong></summary>

**Catatan:** Penambahan harus menguji span, bukan hanya memilih vektor yang belum tercetak.

**Brief:**
- **Tujuan:** Pembaca mampu menambah vektor di luar span sampai membangun ruang.
- **Poin bahasan:** bebas awal; pembangkit hingga V; tambah terpilih.
- **Definisi & notasi:** jika v∉span(S), maka S∪(v) tetap bebas.
- **Rumus & prosedur:** buktikan lemma penambahan → ambil dari pembangkit V yang belum terwakili → hentikan saat span V.
- **Contoh & latihan:** (1,1,0) diperluas dengan (0,1,0),(0,0,1) menjadi basis ℝ³.
- **Batas & asumsi:** V berdimensi hingga untuk argumen algoritmik berhenti ini; hindari klaim keunikan pelengkap.
- **Keterkaitan:** Dasar konstruksi pelengkap Bab 9C dan bukti rank–nullity Bab 12B.

</details>

<details>
<summary><strong>D. Dimensi tidak bergantung basis</strong></summary>

**Catatan:** Bukti ukuran yang sama harus mendahului penggunaan kata dimensi sebagai invariant.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan semua basis hingga mempunyai panjang sama.
- **Poin bahasan:** dua arah pertukaran; invariant; dimensi.
- **Definisi & notasi:** dim(V)=|B| untuk basis hingga B.
- **Rumus & prosedur:** pakai B bebas dan C spanning untuk |B|≤|C| → balikkan peran → simpulkan.
- **Contoh & latihan:** P₂ mempunyai dimensi 3 baik memakai (1,t,t²) maupun (1,t−1,(t−1)²).
- **Batas & asumsi:** Dimensi bukan daftar koefisien suatu vektor dan bukan ukuran entri objek semata.
- **Keterkaitan:** Menjadi syarat klasifikasi isomorfisme pada Bab 16A.

</details>

<details>
<summary><strong>E. Pengaruh medan dan kesamaan dimensi subruang</strong></summary>

**Catatan:** Dua penggunaan angka dimensi dipisahkan agar kesimpulan tidak melompati hipotesis.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan pernyataan dimensi yang memerlukan medan sama.
- **Poin bahasan:** ℂ atas ℝ/ℂ; inklusi U≤V; dimensi hingga.
- **Definisi & notasi:** dimℝℂ=2, dimℂℂ=1; U≤V dan dim U=dim V&lt;∞ ⇒ U=V.
- **Rumus & prosedur:** tetapkan medan → gunakan perluasan basis → tolak subruang proper berdimensi sama.
- **Contoh & latihan:** ℝ·1≤ℂ atas ℝ berdimensi 1, bukan seluruh ℂ.
- **Batas & asumsi:** Jangan memakai kesamaan dimensi untuk mengidentikkan dua ruang yang tidak dalam relasi inklusi.
- **Keterkaitan:** Perbandingan ruang berbeda menghasilkan isomorfisme, bukan kesamaan, pada Bab 16.

</details>

<details>
<summary><strong>F. Batas dimensi hingga dan ruang polinomial</strong></summary>

**Catatan:** Pembatas derajat menjadi penyangkal umum tanpa membutuhkan deretan uji contoh.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan 𝔽[t] tidak memiliki basis hingga.
- **Poin bahasan:** derajat maksimum pembangkit hingga; pangkat berikut; ruang tak hingga.
- **Definisi & notasi:** span(p₁,…,pₙ) berderajat ≤d bila semua pᵢ berderajat ≤d.
- **Rumus & prosedur:** andaikan pembangkit hingga → pilih batas d≥0 → tunjukkan tᵈ⁺¹ di luar span.
- **Contoh & latihan:** span(1,t,t²) tidak memuat t³.
- **Batas & asumsi:** Tidak memakai teori basis tak hingga atau kardinal sebagai materi wajib.
- **Keterkaitan:** Menjelaskan mengapa implikasi injektif⇔surjektif dibatasi pada Bab 12E.

</details>

</details>

<details>
<summary><strong>Bab 7: Koordinat relatif terhadap basis terurut</strong></summary>

**Catatan:** Membaca koefisien sebagai representasi yang bergantung urutan, bukan mengganti vektor dengan daftar angka tanpa label.

<details>
<summary><strong>A. Definisi vektor koordinat terurut</strong></summary>

**Catatan:** Label basis adalah bagian jawaban, bukan hiasan notasi.

**Brief:**
- **Tujuan:** Pembaca mampu menulis [v]B dari ekspansi unik.
- **Poin bahasan:** basis terurut; koefisien kolom; label B.
- **Definisi & notasi:** jika B=(b₁,…,bₙ), v=Σcᵢbᵢ maka [v]B=(c₁,…,cₙ)ᵀ.
- **Rumus & prosedur:** nyatakan urutan B → cocokkan kombinasi → tulis kolom koefisien.
- **Contoh & latihan:** B=((1,1),(1,−1)), v=(3,1) memberi [v]B=(2,1).
- **Batas & asumsi:** Koordinat hanya untuk v∈V yang dibangun B; tanpa label basis dapat ambigu.
- **Keterkaitan:** Dipakai saat mendefinisikan matriks transformasi Bab 13A.

</details>

<details>
<summary><strong>B. Rekonstruksi vektor dari koordinat</strong></summary>

**Catatan:** Rekonstruksi memberikan pemeriksa langsung bagi hasil penyelesaian koefisien.

**Brief:**
- **Tujuan:** Pembaca mampu mengembalikan v melalui matriks kolom basis.
- **Poin bahasan:** basis B di ℝⁿ; P_B; ukuran.
- **Definisi & notasi:** v=P_B[v]B dengan P_B=[b₁ … bₙ].
- **Rumus & prosedur:** kalikan kolom basis dengan koefisien → jumlahkan → cek target.
- **Contoh & latihan:** P_B=[1,1;1,−1] mengirim (2,1) ke (3,1).
- **Batas & asumsi:** P_B tidak disebut transformasi identik pada angka koordinat yang sama; inputnya berlabel B.
- **Keterkaitan:** Invers P_B dan pergantian basis dibahas Bab 14A.

</details>

<details>
<summary><strong>C. Koordinat polinomial pada basis bergeser</strong></summary>

**Catatan:** Perbedaan dua daftar tidak menandakan perbedaan polinomial yang direpresentasikan.

**Brief:**
- **Tujuan:** Pembaca mampu mencari koefisien pada basis bukan monomial.
- **Poin bahasan:** ekspansi identitas; koefisien pangkat baku; urutan.
- **Definisi & notasi:** B=(1,t−1,(t−1)²) pada P₂.
- **Rumus & prosedur:** perluas Σcᵢbᵢ → samakan koefisien → selesaikan → kembangkan kembali.
- **Contoh & latihan:** [1+t²]B=(2,2,1), sedangkan [1+t²]E=(1,0,1).
- **Batas & asumsi:** Tidak memakai pengambilan nilai pada satu titik sebagai pengganti identitas.
- **Keterkaitan:** Menyambung Bab 5B dan menyediakan kasus abstrak pergantian basis Bab 14E.

</details>

<details>
<summary><strong>D. Koordinat subruang berdimensi lebih kecil</strong></summary>

**Catatan:** Panjang koordinat mencerminkan dimensi subruang, bukan banyak komponen ambien.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan dimensi ruang ambien dari panjang koordinat relatif.
- **Poin bahasan:** V≤ℝ³; basis dua anggota; v tiga komponen.
- **Definisi & notasi:** B=((1,0,1),(0,1,1)) memberi [v]B∈ℝ².
- **Rumus & prosedur:** cek v∈V → cari dua bobot → rekonstruksi tiga komponen.
- **Contoh & latihan:** v=(2,3,5) memiliki [v]B=(2,3).
- **Batas & asumsi:** Matriks kolom B berukuran 3×2, tidak memiliki invers dua sisi biasa.
- **Keterkaitan:** Isomorfisme koordinat V≅ℝ² dirumuskan pada Bab 16C.

</details>

<details>
<summary><strong>E. Peta koordinat sebagai peta linear bijektif</strong></summary>

**Catatan:** Pembaca dapat melihat informasi apa yang dijaga meski teori pemetaan belum seluruhnya dibangun.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan κ_B:V→𝔽ⁿ memelihara operasi dan punya pembalik.
- **Poin bahasan:** keunikan ekspansi; penjumlahan koefisien; rekonstruksi.
- **Definisi & notasi:** κ_B(v)=[v]B.
- **Rumus & prosedur:** ekspansikan u,v → cocokkan au+bv → buktikan injektif dan surjektif dari basis.
- **Contoh & latihan:** untuk B=((1,1),(1,−1)), κ_B(3,1)=(2,1) dan κ_B⁻¹(2,1)=(3,1).
- **Batas & asumsi:** Istilah linear dan isomorfisme dibuktikan formal pada Bab 10 dan 16; di sini struktur buktinya dipersiapkan.
- **Keterkaitan:** Menjadi model utama isomorfisme pada Bab 16A–C.

</details>

</details>

<details>
<summary><strong>Bab 8: Irisan, jumlah, dan rumus dimensi</strong></summary>

**Catatan:** Menghitung hubungan subruang melalui basis sambil membedakan jumlah dari gabungan.

<details>
<summary><strong>A. Irisan subruang melalui syarat serentak</strong></summary>

**Catatan:** Keanggotaan serentak memberi syarat lebih ketat, bukan menggabungkan daftar pembangkit begitu saja.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan irisan adalah subruang serta mencari basisnya.
- **Poin bahasan:** dua keanggotaan; kendala gabungan; nol.
- **Definisi & notasi:** U∩W={v:v∈U dan v∈W}.
- **Rumus & prosedur:** buktikan penutupan → gabungkan syarat → parameterkan → pilih basis.
- **Contoh & latihan:** U=span(e₁,e₂),W=span(e₂,e₃) di ℝ³ mempunyai irisan span(e₂).
- **Batas & asumsi:** Kedua subruang berada pada ruang dan medan yang sama.
- **Keterkaitan:** Irisan trivial menentukan jumlah langsung pada Bab 9A.

</details>

<details>
<summary><strong>B. Jumlah subruang dari gabungan pembangkit</strong></summary>

**Catatan:** Semua arah ikut tersedia tetapi hubungan antaranggota tetap harus dihapus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan U+W=span(B_U∪B_W).
- **Poin bahasan:** kombinasi penjumlahan; pembangkit gabungan; redundansi.
- **Definisi & notasi:** U+W={u+w:u∈U,w∈W}.
- **Rumus & prosedur:** tulis u,w sebagai kombinasi → gabungkan → buktikan dua inklusi → ekstrak basis.
- **Contoh & latihan:** U=span(e₁,e₂),W=span(e₂,e₃) memberi U+W=ℝ³.
- **Batas & asumsi:** Gabungan basis belum tentu bebas karena ada anggota bersama.
- **Keterkaitan:** Memakai Bab 3B dan ekstraksi basis Bab 6B.

</details>

<details>
<summary><strong>C. Irisan dari persamaan dua kombinasi</strong></summary>

**Catatan:** Pemisahan koefisien dan objek mencegah salah ruang ambien dalam jawaban.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung U∩W dari basis tanpa deskripsi kendala awal.
- **Poin bahasan:** matriks kolom U,V; koefisien α,β; Uα=Vβ.
- **Definisi & notasi:** [U −V](α,β)ᵀ=0.
- **Rumus & prosedur:** selesaikan sistem koefisien → petakan kembali ke vektor irisan → buang nol/redundansi.
- **Contoh & latihan:** U=[1,0;0,1;0,0], V=[0,0;1,0;0,1] menghasilkan irisan span(0,1,0).
- **Batas & asumsi:** Basis ruang solusi koefisien tidak otomatis basis irisan sebelum dipetakan kembali.
- **Keterkaitan:** Teknik kernel formal akan tersedia pada Bab 11C.

</details>

<details>
<summary><strong>D. Pembuktian rumus dimensi jumlah</strong></summary>

**Catatan:** Perhitungan ukuran mengikuti konstruksi basis yang nyata agar pengurangan irisan bermakna.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dim(U+W)=dim U+dim W−dim(U∩W).
- **Poin bahasan:** basis irisan; perluasan dua sisi; daftar gabungan.
- **Definisi & notasi:** U,W berdimensi hingga atas medan sama.
- **Rumus & prosedur:** pilih basis irisan → perluas ke U dan W → buktikan gabungan dengan irisan sekali bebas dan spanning → hitung.
- **Contoh & latihan:** 2+2−1=3 untuk dua bidang koordinat pada Bab 8A.
- **Batas & asumsi:** Rumus tidak menyatakan dim(U∪W), karena gabungan belum tentu subruang.
- **Keterkaitan:** Syarat jumlah langsung pada Bab 9A adalah kasus irisan berdimensi nol.

</details>

<details>
<summary><strong>E. Perpotongan besar yang dipaksa dimensi</strong></summary>

**Catatan:** Teori dapat memastikan keberadaan sebelum menghitung vektor irisan tertentu.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan batas dim(U∩W)≥dim U+dim W−dim V.
- **Poin bahasan:** inklusi jumlah; batas ambient; keberadaan vektor tak nol.
- **Definisi & notasi:** bila U,W≤V dan dim V=5, dim U=dim W=3 maka dim irisan≥1.
- **Rumus & prosedur:** pakai dim(U+W)≤dim V → susun ulang rumus → tafsirkan.
- **Contoh & latihan:** dua subruang berdimensi 3 dalam ℝ⁵ tidak dapat beririsan hanya di nol.
- **Batas & asumsi:** Batas bawah bukan selalu nilai tepat; jangan menyatakan basis irisan tanpa data tambahan.
- **Keterkaitan:** Menggunakan Bab 6E dan rumus Bab 8D.

</details>

<details>
<summary><strong>F. Jumlah yang tidak langsung dan banyak dekomposisi</strong></summary>

**Catatan:** Arah yang tersedia pada dua sisi dapat dipindahkan tanpa mengubah hasil total.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan sumber ketidakunikan u+w.
- **Poin bahasan:** irisan tak nol; pemindahan vektor bersama; keluarga dekomposisi.
- **Definisi & notasi:** bila h∈U∩W, u+w=(u+h)+(w−h).
- **Rumus & prosedur:** pilih h tak nol → bangun dua pasangan → cek keduanya sah.
- **Contoh & latihan:** e₂=e₂+0=0+e₂ untuk U,W Bab 8A.
- **Batas & asumsi:** Ini ketidakunikan pasangan komponen, bukan kegagalan mendefinisikan vektor jumlah.
- **Keterkaitan:** Kebalikan sifat ini menjadi kriteria Bab 9B.

</details>

</details>

<details>
<summary><strong>Bab 9: Jumlah langsung dan pelengkap</strong></summary>

**Catatan:** Menyatukan dekomposisi unik, perluasan basis, dan proyeksi aljabar tanpa mengasumsikan ortogonalitas.

<details>
<summary><strong>A. Definisi jumlah langsung internal</strong></summary>

**Catatan:** Kedua syarat memastikan eksistensi dan keunikan secara terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu memutuskan V=U⊕W melalui dua syarat.
- **Poin bahasan:** V=U+W; U∩W={0}; ruang tetap.
- **Definisi & notasi:** jumlah langsung berarti setiap v memiliki tepat satu pasangan u,w.
- **Rumus & prosedur:** cek spanning jumlah → cek irisan nol → simpulkan.
- **Contoh & latihan:** ℝ³=span(e₁,e₂)⊕span(e₃).
- **Batas & asumsi:** Irisan nol saja tidak cukup bila jumlah belum mencakup V.
- **Keterkaitan:** Memakai Bab 8A–B dan mendasari proyeksi Bab 9E.

</details>

<details>
<summary><strong>B. Ekuivalensi irisan nol dan dekomposisi unik</strong></summary>

**Catatan:** Bukti dua arah memperlihatkan tepat letak syarat yang menghapus pilihan komponen.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kriteria keunikan pada U+W.
- **Poin bahasan:** selisih dua dekomposisi; vektor irisan; nol.
- **Definisi & notasi:** u+w=u′+w′ ⇒ u−u′=w′−w∈U∩W.
- **Rumus & prosedur:** gunakan irisan nol untuk arah maju → gunakan h+0=0+h untuk arah balik.
- **Contoh & latihan:** untuk sumbu x dan y, (3,2)=(3,0)+(0,2) secara unik.
- **Batas & asumsi:** Hanya keunikan di U+W; untuk menyebut dekomposisi V perlu U+W=V.
- **Keterkaitan:** Memakai mekanisme ketidakunikan Bab 8F.

</details>

<details>
<summary><strong>C. Pelengkap ada tetapi tidak unik</strong></summary>

**Catatan:** Banyak pilihan basis tambahan menghasilkan banyak cara membagi ruang yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu membangun pelengkap lewat perluasan basis.
- **Poin bahasan:** basis U; basis V; vektor tambahan; ruang pelengkap.
- **Definisi & notasi:** V=U⊕W dengan W span vektor tambahan.
- **Rumus & prosedur:** perluas basis U → ambil span bagian baru → buktikan irisan nol.
- **Contoh & latihan:** U=span(1,0) di ℝ² mempunyai pelengkap span(0,1) maupun span(1,1).
- **Batas & asumsi:** Konstruksi hingga tidak menyatakan pelengkap ortogonal sebelum inner product dipilih.
- **Keterkaitan:** Dipasangkan dengan pelengkap ortogonal yang unik relatif hasil kali dalam pada Bab 20A.

</details>

<details>
<summary><strong>D. Dekomposisi simetris dan antisimetris</strong></summary>

**Catatan:** Rumus Buku 08 kini memperoleh makna dekomposisi ruang yang unik.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan M₂₂(ℝ)=Sym₂⊕Skew₂.
- **Poin bahasan:** A=(A+Aᵀ)/2+(A−Aᵀ)/2; irisan nol; dimensi.
- **Definisi & notasi:** Sᵀ=S,Kᵀ=−K.
- **Rumus & prosedur:** bangun dua komponen → cek sifat → buktikan irisan hanya nol → jumlahkan dimensi.
- **Contoh & latihan:** rujuk S=(A+Aᵀ)/2 dan K=(A−Aᵀ)/2 dari Buku 08 Bab 5D; contoh baru A=[2,4;0,−1] memberi S=[2,2;2,−1] dan K=[0,2;−2,0]; latihan: buktikan Sym₂∩Skew₂={0} dan keunikan dekomposisi tanpa mengulang derivasi transpose.
- **Batas & asumsi:** Medan ℝ, sehingga pembagian dua sah; tidak dibawa ke karakteristik dua.
- **Keterkaitan:** Menggunakan basis matriks Bab 5C dan proyeksi aljabar Bab 9E.

</details>

<details>
<summary><strong>E. Proyeksi aljabar sepanjang pelengkap</strong></summary>

**Catatan:** Operasi dapat disebut proyeksi secara aljabar tanpa memakai panjang dan sudut.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan p_U(u+w)=u dan menentukan kernel serta image.
- **Poin bahasan:** dekomposisi unik; linearitas; idempoten.
- **Definisi & notasi:** p_U²=p_U, image=U, kernel=W.
- **Rumus & prosedur:** buktikan well-defined dari keunikan → cek linearitas → baca kernel/image.
- **Contoh & latihan:** U=span(1,0),W=span(1,1) memberi p_U(x,y)=(x−y,0).
- **Batas & asumsi:** Proyeksi sepanjang pelengkap tidak selalu ortogonal atau bermatriks simetris.
- **Keterkaitan:** Definisi kernel/image formal pada Bab 11; proyeksi ortogonal berbeda pada Bab 20C.

</details>

</details>

<details>
<summary><strong>Bab 10: Transformasi linear dan ruang peta</strong></summary>

**Catatan:** Mendefinisikan pelestarian operasi dan membangun peta melalui basis sebelum merepresentasikannya dengan matriks.

<details>
<summary><strong>A. Definisi linearitas dua skalar</strong></summary>

**Catatan:** Peta dipandang sebagai aturan pada objek, bukan hanya matriks yang sudah tersedia.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan T(au+bv)=aT(u)+bT(v).
- **Poin bahasan:** domain; kodomain; medan sama; universalitas.
- **Definisi & notasi:** T:V→W linear bila identitas berlaku untuk semua a,b,u,v.
- **Rumus & prosedur:** nyatakan domain/kodomain → substitusi kombinasi umum → pisahkan dua suku.
- **Contoh & latihan:** untuk T(x,y,z)=(x+y,y+z): T(au+bv)=(a(u₁+u₂)+b(v₁+v₂), a(u₂+u₃)+b(v₂+v₃))=aT(u)+bT(v), jadi T linear ℝ³→ℝ². Latihan ilustrasi (bukan bukti): hitung T(1,2,3)=(3,5) dan T(−1,2,0)=(1,2), lalu nyatakan mengapa dua uji angka saja tidak membuktikan linearitas.
- **Batas & asumsi:** Menguji beberapa pasangan saja tidak membuktikan linearitas.
- **Keterkaitan:** Kernel dan image peta ini dipelajari pada Bab 11C.

</details>

<details>
<summary><strong>B. Nol dipertahankan tetapi tidak cukup</strong></summary>

**Catatan:** Contoh sengaja memenuhi uji nol agar pembaca memeriksa syarat penuh.

**Brief:**
- **Tujuan:** Pembaca mampu menolak kriteria T(0)=0 sebagai bukti linear.
- **Poin bahasan:** syarat perlu; contoh nonlinear; homogenitas gagal.
- **Definisi & notasi:** T linear ⇒ T(0)=0.
- **Rumus & prosedur:** buktikan perlu → berikan peta bernilai nol di nol tetapi gagal tambah.
- **Contoh & latihan:** f(x)=x² mempunyai f(0)=0, namun f(1+1)=4≠2=f(1)+f(1).
- **Batas & asumsi:** Satu kegagalan cukup menolak linearitas; peta afin bukan linear bila translasi tak nol.
- **Keterkaitan:** Strategi contoh tandingan kembali pada audit Bab 21E.

</details>

<details>
<summary><strong>C. Evaluasi dan pengambilan koefisien polinomial</strong></summary>

**Catatan:** Linearitas dapat muncul tanpa mengoperasikan turunan atau integral.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dua jenis fungsional linear tanpa kalkulus.
- **Poin bahasan:** p(c); koefisien; kodomain skalar.
- **Definisi & notasi:** ev₁(a+bt+ct²)=a+b+c; coeff₂(p)=c.
- **Rumus & prosedur:** ekspansikan ap+bq → evaluasi/ambil koefisien → cocokkan kombinasi.
- **Contoh & latihan:** ev₁(1+2t+3t²)=6 dan coeff₂(1+2t+3t²)=3.
- **Batas & asumsi:** Titik evaluasi tetap dan berbeda peran dari koefisien bernama c.
- **Keterkaitan:** Evaluasi dua titik direpresentasikan pada Bab 13C; fungsional masuk ruang dual Bab 18.

</details>

<details>
<summary><strong>D. Peta ditentukan nilai pada basis</strong></summary>

**Catatan:** Kebebasan basis adalah alasan semua pilihan citra diizinkan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ekstensi linear ada dan unik.
- **Poin bahasan:** basis; data citra bebas; ekspansi unik.
- **Definisi & notasi:** T(Σcᵢbᵢ)=Σcᵢwᵢ ketika T(bᵢ)=wᵢ.
- **Rumus & prosedur:** gunakan keunikan ekspansi agar terdefinisi → buktikan linear → buktikan setiap ekstensi harus sama.
- **Contoh & latihan:** B=((1,1),(1,−1)), T(b₁)=(2,0),T(b₂)=(0,3) memberi T(3,1)=(4,3).
- **Batas & asumsi:** Data pada pembangkit dependen harus mematuhi relasi; tidak bisa dipilih sembarang.
- **Keterkaitan:** Menjadi konstruksi matriks peta pada Bab 13A dan isomorfisme Bab 16A.

</details>

<details>
<summary><strong>E. Ruang L(V,W) dengan operasi titik demi titik</strong></summary>

**Catatan:** Ruang baru beranggotakan fungsi, sehingga nolnya adalah peta nol.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan jumlah dan kelipatan peta linear tetap linear.
- **Poin bahasan:** operasi pada keluaran; nol peta; domain/kodomain sama.
- **Definisi & notasi:** (S+T)(v)=S(v)+T(v), (aT)(v)=aT(v).
- **Rumus & prosedur:** periksa linearitas kombinasi → buktikan aksioma diwarisi W.
- **Contoh & latihan:** pada ℝ², S(x,y)=(x,0),T(x,y)=(0,y), S+T=I.
- **Batas & asumsi:** Komposisi berbeda dari penjumlahan; L(V,W) tidak selalu memiliki komposisi internal.
- **Keterkaitan:** Dimensi L(V,W) dihitung pada Bab 13E dan kasus W=𝔽 memberi dual Bab 18A.

</details>

<details>
<summary><strong>F. Linear atas ℝ tetapi tidak atas ℂ</strong></summary>

**Catatan:** Mempertahankan penjumlahan saja tidak mengunci jenis linearitas yang dimaksud.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa ketergantungan linearitas pada medan.
- **Poin bahasan:** konjugasi; skalar i; homogenitas real.
- **Definisi & notasi:** K(z)=conj(z) pada ℂ.
- **Rumus & prosedur:** buktikan tambah dan skala real → uji skalar i → tolak ℂ-linear.
- **Contoh & latihan:** K(i·1)=−i tetapi iK(1)=i.
- **Batas & asumsi:** Tidak memakai fungsi holomorfik, Cauchy–Riemann, atau analisis kompleks Buku 10.
- **Keterkaitan:** Menggunakan pembedaan medan Bab 1A dan dimensi Bab 6E.

</details>

</details>

<details>
<summary><strong>Bab 11: Kernel, ruang hasil, dan serat</strong></summary>

**Catatan:** Menempatkan kernel di domain dan image di kodomain serta menghubungkan keduanya dengan himpunan prapeta.

<details>
<summary><strong>A. Kernel sebagai subruang domain</strong></summary>

**Catatan:** Arah yang hilang pada keluaran tetap merupakan objek dalam ruang masukan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ker(T)={v:T(v)=0} subruang.
- **Poin bahasan:** nol W; kombinasi; domain V.
- **Definisi & notasi:** ker(T)≤V.
- **Rumus & prosedur:** T(0)=0 → hitung T(au+bv) untuk u,v dalam kernel → simpulkan.
- **Contoh & latihan:** T(x,y,z)=(x+y,y+z) mempunyai arah kernel (1,−1,1).
- **Batas & asumsi:** Vektor nol masukan dan keluaran dapat berbeda ukuran.
- **Keterkaitan:** Kernel trivial menjadi kriteria injektif pada Bab 12C.

</details>

<details>
<summary><strong>B. Image sebagai subruang kodomain</strong></summary>

**Catatan:** Bukti memakai saksi masukan, bukan menganggap setiap keluaran punya prapeta begitu saja.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan im(T)={T(v):v∈V} subruang.
- **Poin bahasan:** preimage saksi; kombinasi keluaran; surjektivitas terpisah.
- **Definisi & notasi:** im(T)≤W.
- **Rumus & prosedur:** ambil T(u),T(v) → gabungkan sebagai T(au+bv) → periksa nol.
- **Contoh & latihan:** T(x,y,z)=(x+y,y+z) mencapai (2,3) dari (2,0,3).
- **Batas & asumsi:** Im(T) tidak otomatis seluruh W; kodomain harus tetap dinyatakan.
- **Keterkaitan:** Basis image dihitung Bab 11C dan surjektif ditentukan Bab 12D.

</details>

<details>
<summary><strong>C. Basis kernel dan image pada model koordinat</strong></summary>

**Catatan:** Perhitungan warisan sekarang diikat pada dua jenis objek abstrak yang berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung basis dua ruang dengan keluaran yang benar.
- **Poin bahasan:** nullspace; kolom asli; bobot; ambient space.
- **Definisi & notasi:** A=[1,1,0;0,1,1] mewakili T:ℝ³→ℝ².
- **Rumus & prosedur:** selesaikan Ax=0 → ambil kolom asli independen untuk image → periksa.
- **Contoh & latihan:** ker=span(1,−1,1), im=ℝ² dengan basis (1,0),(0,1).
- **Batas & asumsi:** Kolom pivot diambil dari A asal, bukan sembarang kolom RREF.
- **Keterkaitan:** Memakai Buku 07 dan menjadi contoh rank–nullity Bab 12A.

</details>

<details>
<summary><strong>D. Kernel evaluasi pada ruang polinomial</strong></summary>

**Catatan:** Contoh nonkoordinat langsung menunjukkan bahwa kernel bukan selalu daftar tuple sebelum basis dipilih.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan polinomial yang hilang di dua titik tetap.
- **Poin bahasan:** E:P₂→ℝ²; p(0),p(1); faktor t(t−1).
- **Definisi & notasi:** E(a+bt+ct²)=(a,a+b+c).
- **Rumus & prosedur:** set kedua nilai nol → a=0,b=−c → tulis basis kernel.
- **Contoh & latihan:** ker E=span(t²−t), dan E(1+2t)=(1,3).
- **Batas & asumsi:** Tidak menggunakan teorema turunan; identitas koefisien cukup.
- **Keterkaitan:** Matriks E dibangun pada Bab 13C dan quotient terkait Bab 17D.

</details>

<details>
<summary><strong>E. Serat kosong atau translasi kernel</strong></summary>

**Catatan:** Bentuk solusi afin memperoleh bukti umum yang tidak bergantung pada eliminasi tertentu.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan T⁻¹({w})=v₀+ker(T) bila w tercapai.
- **Poin bahasan:** satu prapeta; selisih; dua arah; bukan fungsi invers.
- **Definisi & notasi:** T(v₀)=w ⇒ semua prapeta berbentuk v₀+k.
- **Rumus & prosedur:** tunjukkan T(v₀+k)=w → untuk v lain gunakan k=v−v₀ → jika tak tercapai serat kosong.
- **Contoh & latihan:** T Bab 11A: serat (2,3)=(2,0,3)+s(1,−1,1).
- **Batas & asumsi:** Notasi prapeta himpunan tidak mengandaikan T bijektif.
- **Keterkaitan:** Memperluas Buku 07 Bab 9 dan menyiapkan kelas quotient Bab 17.

</details>

</details>

<details>
<summary><strong>Bab 12: Teorema rank–nullity dan kriteria bijeksi</strong></summary>

**Catatan:** Membuktikan keseimbangan dimensi lewat perluasan basis kernel dan membatasi kesimpulan dimensi hingga.

<details>
<summary><strong>A. Rank dan nullitas sebagai dimensi</strong></summary>

**Catatan:** Kesamaan angka tidak menyamakan himpunan kernel dan image.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan rank(T) dan nullity(T) tanpa menyamakan ruangnya.
- **Poin bahasan:** dim kernel; dim image; angka dibanding objek.
- **Definisi & notasi:** rank(T)=dim im(T), nullity(T)=dim ker(T).
- **Rumus & prosedur:** cari basis masing-masing → hitung panjangnya → sebut ruang ambien.
- **Contoh & latihan:** T:ℝ³→ℝ² dengan matriks [1,1,0;0,1,1] memiliki rank 2,nullitas 1.
- **Batas & asumsi:** Definisi matriks dari Buku 07 adalah representasi kasus peta setelah basis dipilih.
- **Keterkaitan:** Hubungan jumlah kedua angka dibuktikan pada Bab 12B.

</details>

<details>
<summary><strong>B. Bukti rank–nullity melalui basis kernel</strong></summary>

**Catatan:** Pembuktian harus menguji kebebasan citra, bukan hanya menghitung daftar yang membangun.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dim V=dim ker T+dim im T.
- **Poin bahasan:** perluasan basis; citra tambahan; bebas dan spanning.
- **Definisi & notasi:** jika (k₁,…,k_r,v₁,…,v_s) basis V dengan k basis kernel, maka (Tv₁,…,Tv_s) basis image.
- **Rumus & prosedur:** buktikan span dari ekspansi → relasi citra memberi kombinasi v di kernel → independensi basis V mematikan koefisien → hitung.
- **Contoh & latihan:** untuk contoh Bab 12A, 3=1+2.
- **Batas & asumsi:** V berdimensi hingga; W boleh lebih besar, tetapi image tetap hingga.
- **Keterkaitan:** Memakai perluasan basis Bab 6C dan mendasari klasifikasi Bab 12C–E.

</details>

<details>
<summary><strong>C. Injektif tepat ketika kernel trivial</strong></summary>

**Catatan:** Kriteria objek nol lebih umum daripada uji determinan matriks persegi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan T satu-satu iff ker(T)={0}.
- **Poin bahasan:** T(u)=T(v); selisih; nol.
- **Definisi & notasi:** T(u)=T(v) iff u−v∈ker T.
- **Rumus & prosedur:** gunakan linearitas pada selisih → dua arah → tafsirkan dim kernel nol pada kasus hingga.
- **Contoh & latihan:** T(x,y)=(x,y,0) injektif dengan kernel {0}.
- **Batas & asumsi:** Injektif tidak memerlukan dimensi hingga; ekuivalensi dengan angka dimensi memerlukan basis yang sesuai.
- **Keterkaitan:** Menghubungkan Bab 11A dan saksi gagal isomorfisme Bab 16E.

</details>

<details>
<summary><strong>D. Surjektif dan basis ruang hasil</strong></summary>

**Catatan:** Satu rumus dapat memperoleh status onto berbeda karena himpunan target berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan T onto iff image sama dengan kodomain.
- **Poin bahasan:** target semua; span citra basis; dim W.
- **Definisi & notasi:** im(T)=W, dan untuk W hingga setara rank(T)=dim W.
- **Rumus & prosedur:** periksa citra basis membangun W → cocokkan target → jangan ganti kodomain diam-diam.
- **Contoh & latihan:** T(x,y)=(x,0) tidak onto ℝ² tetapi onto span(1,0) bila kodomain dipersempit.
- **Batas & asumsi:** Mengubah kodomain menghasilkan peta dengan spesifikasi berbeda.
- **Keterkaitan:** Dipakai saat teorema isomorfisme pertama menuju image pada Bab 17E.

</details>

<details>
<summary><strong>E. Injektif dan surjektif pada dimensi sama</strong></summary>

**Catatan:** Contoh batas memperjelas hipotesis yang menjadikan dua sifat berbeda ekuivalen.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan tiga syarat bijeksi setara untuk dim V=dim W&lt;∞.
- **Poin bahasan:** rank–nullity; dim sama; injektif⇔surjektif.
- **Definisi & notasi:** T:V→W, dim V=dim W=n memberi satu-satu iff onto iff bijektif.
- **Rumus & prosedur:** mulai kernel nol atau rank n → gunakan teorema → tutup arah lain.
- **Contoh & latihan:** T(x,y)=(x+y,y) bijektif pada ℝ².
- **Batas & asumsi:** Tidak diperluas ke ruang tak hingga; pada 𝔽[t], p↦tp injektif tetapi tidak onto.
- **Keterkaitan:** Invers linear dibuktikan pada Bab 15D dan isomorfisme pada Bab 16A.

</details>

<details>
<summary><strong>F. Batas rank untuk komposisi</strong></summary>

**Catatan:** Menggabungkan peta dapat menghilangkan informasi baru, bukan otomatis mempertahankan rank.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan rank(S∘T)≤min(rank S,rank T).
- **Poin bahasan:** image gabungan; restriksi S; kernel mungkin membesar.
- **Definisi & notasi:** im(ST)=S(im T)≤im S.
- **Rumus & prosedur:** buktikan dua batas melalui pembangkit im T dan inklusi im S → buat contoh penurunan ketat.
- **Contoh & latihan:** T(x,y)=(x,0),S(x,y)=(0,y) memberi ST=0, rank 0&lt;1.
- **Batas & asumsi:** Ruang perantara harus cocok; argumen dimensi dibatasi hingga.
- **Keterkaitan:** Dihitung sebagai produk matriks pada Bab 15B.

</details>

</details>

<details>
<summary><strong>Bab 13: Matriks representasi transformasi</strong></summary>

**Catatan:** Menurunkan matriks dari citra basis dan memastikan koordinat domain/kodomain dilabeli berbeda.

<details>
<summary><strong>A. Kolom sebagai koordinat citra basis</strong></summary>

**Catatan:** Angka citra standar belum tentu angka kolom bila basis keluaran tidak standar.

**Brief:**
- **Tujuan:** Pembaca mampu membangun [T]C←B menurut definisi.
- **Poin bahasan:** basis B domain; C kodomain; kolom j.
- **Definisi & notasi:** M_C←B(T)=[ [Tb₁]C … [Tbₙ]C ].
- **Rumus & prosedur:** hitung citra tiap bⱼ → koordinatkan pada C → susun sebagai kolom.
- **Contoh & latihan:** T(x,y)=(x+2y,y), B=((1,1),(1,−1)), C=((1,0),(1,1)) memberi M=[2,0;1,−1].
- **Batas & asumsi:** Basis terurut dan medan sama; matriks berukuran dim W×dim V.
- **Keterkaitan:** Evaluasi dengan koordinat dibuktikan pada Bab 13B.

</details>

<details>
<summary><strong>B. Identitas evaluasi koordinat</strong></summary>

**Catatan:** Diagram hitung harus selesai dengan rekonstruksi bila jawaban diminta sebagai objek semula.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan [T(v)]C=M_C←B(T)[v]B.
- **Poin bahasan:** ekspansi v; linearitas T; rekonstruksi.
- **Definisi & notasi:** setiap koefisien [v]B membobot kolom citra.
- **Rumus & prosedur:** ekspansikan v → terapkan T → ambil koordinat C → cocokkan produk.
- **Contoh & latihan:** v=(3,1), [v]B=(2,1), M[2;1]=[4;1], dan T(v)=(5,1).
- **Batas & asumsi:** Jangan menyamakan [T(v)]C=(4,1) dengan vektor standar T(v)=(5,1).
- **Keterkaitan:** Memakai Bab 7B dan memeriksa pergantian basis Bab 14C.

</details>

<details>
<summary><strong>C. Matriks evaluasi dua titik pada P₂</strong></summary>

**Catatan:** Jenis objek berbeda tidak menghalangi satu mekanisme representasi matriks.

**Brief:**
- **Tujuan:** Pembaca mampu merepresentasikan peta antar jenis ruang berbeda.
- **Poin bahasan:** basis (1,t,t²); evaluasi 0 dan 1; matriks 2×3.
- **Definisi & notasi:** E(p)=(p(0),p(1)) memiliki matriks [1,0,0;1,1,1].
- **Rumus & prosedur:** evaluasi setiap polinomial basis → susun kolom → cek pada p umum.
- **Contoh & latihan:** koefisien (1,2,3) dikirim ke (1,6).
- **Batas & asumsi:** Ruang polinomial tidak dianggap sama literal dengan ℝ³; isomorfisme koefisien harus disebut.
- **Keterkaitan:** Kernel polinomial Bab 11D cocok dengan nullspace matriks ini.

</details>

<details>
<summary><strong>D. Rank representasi dan pilihan basis</strong></summary>

**Catatan:** Invariant dimensi bertahan meskipun entri dan label koordinat berganti.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan rank matriks representasi sama dengan rank peta.
- **Poin bahasan:** koordinat linear bijektif; image berubah representasi; dim tetap.
- **Definisi & notasi:** rank M_C←B(T)=dim im T.
- **Rumus & prosedur:** peta koordinat mengirim image T ke Col(M) bijektif → gunakan basis → simpulkan.
- **Contoh & latihan:** matriks [2,0;1,−1] pada Bab 13A berdet −2 sehingga rank 2, sama dengan T.
- **Batas & asumsi:** Determinan hanya alat untuk contoh persegi, bukan definisi rank peta umum.
- **Keterkaitan:** Menjadi pemeriksa perubahan basis Bab 14F.

</details>

<details>
<summary><strong>E. Dimensi ruang semua transformasi</strong></summary>

**Catatan:** Basis ruang peta menjelaskan mengapa seluruh entri matriks dapat dipilih bebas.

**Brief:**
- **Tujuan:** Pembaca mampu membangun basis L(V,W) dari peta unit.
- **Poin bahasan:** n basis domain; m basis kodomain; mn peta.
- **Definisi & notasi:** Eᵢⱼ(b_k)=δⱼₖcᵢ.
- **Rumus & prosedur:** buktikan setiap T kombinasi peta unit → baca koefisien melalui citra basis → simpulkan bebas.
- **Contoh & latihan:** dim L(P₂,ℝ²)=2·3=6.
- **Batas & asumsi:** V,W hingga dan medan sama; ini bukan dimensi salah satu peta tertentu.
- **Keterkaitan:** Kasus W=𝔽 dipakai untuk dimensi dual pada Bab 18B.

</details>

</details>

<details>
<summary><strong>Bab 14: Pergantian basis dan diagram koordinat</strong></summary>

**Catatan:** Menurunkan arah konversi serta rumus dua basis tanpa mengambil diagonalisasi atau bentuk kanonik.

<details>
<summary><strong>A. Matriks transisi sebagai koordinat basis lama</strong></summary>

**Catatan:** Arah konversi harus dapat dibaca dari persamaan, bukan tebakan posisi subskrip.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun P_C←B yang mengubah koordinat B ke C.
- **Poin bahasan:** kolom [bⱼ]C; identitas objek; arah panah.
- **Definisi & notasi:** [v]C=P_C←B[v]B.
- **Rumus & prosedur:** koordinatkan bⱼ pada C → susun kolom → uji satu vektor.
- **Contoh & latihan:** B=((1,1),(1,−1)), C=((1,0),(1,1)) memberi P=[0,2;1,−1].
- **Batas & asumsi:** P merepresentasikan identitas pada objek dengan dua basis, bukan perpindahan geometris vektor.
- **Keterkaitan:** Memakai Bab 7 dan menyiapkan komposisi transisi Bab 14B.

</details>

<details>
<summary><strong>B. Invers dan komposisi matriks transisi</strong></summary>

**Catatan:** Kembali ke objek yang sama menyediakan tes arah yang kuat.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan transisi balik dan transisi berantai.
- **Poin bahasan:** kembali ke basis awal; urutan; identitas.
- **Definisi & notasi:** P_B←C=P_C←B⁻¹; P_D←B=P_D←C P_C←B.
- **Rumus & prosedur:** gunakan keunikan koordinat untuk identitas → verifikasi produk → buktikan umum pada setiap vektor.
- **Contoh & latihan:** P=[0,2;1,−1] mempunyai invers [1/2,1;1/2,0].
- **Batas & asumsi:** Semua basis bagi ruang yang sama; dimensi tidak berubah.
- **Keterkaitan:** Menggunakan invers Buku 08 dan menjelaskan diagram Bab 14D.

</details>

<details>
<summary><strong>C. Mengubah basis domain dan kodomain sekaligus</strong></summary>

**Catatan:** Penurunan dari arah panah mencegah rumus konjugasi dipakai tanpa hipotesis.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan M_baru=S⁻¹M_lama R.
- **Poin bahasan:** R mengirim koordinat domain baru ke lama; S mengirim koordinat kodomain baru ke lama.
- **Definisi & notasi:** [v]B_lama=R[v]B_baru, [w]C_lama=S[w]C_baru.
- **Rumus & prosedur:** tulis rantai koordinat → substitusi dua relasi → isolasi keluaran baru → cek.
- **Contoh & latihan:** M_lama=[1,2;0,1], R=[1,1;1,−1], S=[1,1;0,1] memberi M_baru=[2,0;1,−1].
- **Batas & asumsi:** R,S dapat berbeda; jangan memakai rumus satu basis otomatis pada dua ruang berbeda.
- **Keterkaitan:** Memakai Bab 13B dan menjadi dasar kasus operator pada Bab 14D.

</details>

<details>
<summary><strong>D. Operator dengan basis sama di dua sisi</strong></summary>

**Catatan:** Kesamaan ruang memungkinkan satu basis dipakai untuk masukan dan keluaran, bukan alasan menukar urutan faktor.

**Brief:**
- **Tujuan:** Pembaca mampu menafsirkan representasi satu operator dalam basis lain.
- **Poin bahasan:** endomorfisme; domain=kodomain; P satu transisi.
- **Definisi & notasi:** bila [v]lama=P[v]baru, M_baru=P⁻¹M_lama P.
- **Rumus & prosedur:** gunakan rumus dua ruang dengan R=S=P → cek aksi pada vektor.
- **Contoh & latihan:** M_lama=[1,2;0,1], P=[1,1;1,−1] memberi M_baru=[2,−1;1,0].
- **Batas & asumsi:** Hanya perubahan representasi umum; tidak mencari eigenbasis, diagonalisasi atau bentuk kanonik.
- **Keterkaitan:** Materi eigen yang memilih basis khusus ditunda ke Buku 11.

</details>

<details>
<summary><strong>E. Pergantian basis polinomial tanpa turunan</strong></summary>

**Catatan:** Basis nonkoordinat memperlihatkan bahwa rumus transisi bukan hanya cerita sumbu bidang.

**Brief:**
- **Tujuan:** Pembaca mampu membangun transisi monomial dan basis bergeser.
- **Poin bahasan:** ekspansi koefisien; tiga kolom; matriks segitiga.
- **Definisi & notasi:** B=(1,t−1,(t−1)²), E=(1,t,t²).
- **Rumus & prosedur:** ekspansikan tiga anggota B → susun P_E←B → uji polinomial.
- **Contoh & latihan:** P=[1,−1,1;0,1,−2;0,0,1] mengirim (2,2,1) ke (1,0,1).
- **Batas & asumsi:** Tidak memakai Taylor atau perubahan variabel integral.
- **Keterkaitan:** Menggunakan Bab 5B dan Bab 7C.

</details>

<details>
<summary><strong>F. Audit invariant dan arah transisi</strong></summary>

**Catatan:** Contoh kedua dipilih agar kesalahan yang tertutup kebetulan contoh pertama dapat terdeteksi.

**Brief:**
- **Tujuan:** Pembaca mampu mendeteksi rumus terbalik lewat rekonstruksi dan rank.
- **Poin bahasan:** rank tetap; domain/kodomain; nilai keluaran.
- **Definisi & notasi:** P_balik P=I dan rank M_baru=rank M_lama.
- **Rumus & prosedur:** cek produk balik → uji koordinat satu vektor → buktikan rank umum dari isomorfisme koordinat.
- **Contoh & latihan:** v=(3,1) mempunyai [v]B=(2,1), [v]C=(2,1); gunakan juga v=(1,0) dengan [v]B=(1/2,1/2), [v]C=(1,0).
- **Batas & asumsi:** Satu vektor dapat kebetulan memberi angka sama pada dua basis; jangan menjadikannya satu-satunya uji.
- **Keterkaitan:** Memakai rank representasi Bab 13D dan diagram Bab 14A–C.

</details>

</details>

<details>
<summary><strong>Bab 15: Komposisi, restriksi, dan invers linear</strong></summary>

**Catatan:** Menghubungkan operasi pada peta dengan representasi serta memastikan domain setiap komposisi benar.

<details>
<summary><strong>A. Komposisi linear dengan ruang perantara cocok</strong></summary>

**Catatan:** Titik perantara membantu memeriksa tipe sebelum menghitung nilai.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan S∘T linear dan urutan aksi benar.
- **Poin bahasan:** T:U→V; S:V→W; kanan lebih dahulu.
- **Definisi & notasi:** (S∘T)(u)=S(T(u)).
- **Rumus & prosedur:** gunakan linearitas T lalu S pada kombinasi umum → cocokkan kodomain.
- **Contoh & latihan:** T(x,y)=(x+y,y), S(a,b)=a−b memberi ST(x,y)=x.
- **Batas & asumsi:** Rumus S dan T yang tampak cocok belum cukup bila domain/kodomain tidak sesuai.
- **Keterkaitan:** Matriks komposisinya diperoleh pada Bab 15B.

</details>

<details>
<summary><strong>B. Matriks komposisi dan basis perantara yang sama</strong></summary>

**Catatan:** Ukuran angka dapat cocok meskipun label basis salah, sehingga kedua syarat perlu.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan M_D←B(ST)=M_D←C(S)M_C←B(T).
- **Poin bahasan:** basis C yang sama di tengah; kolom; evaluasi.
- **Definisi & notasi:** produk matriks mengikuti urutan komposisi.
- **Rumus & prosedur:** gunakan identitas koordinat dua kali → gabungkan → uji.
- **Contoh & latihan:** T=[1,1;0,1], S=[1,−1] memberi ST=[1,0] pada basis standar.
- **Batas & asumsi:** Jika basis perantara berbeda, sisipkan transisi; tidak langsung mengalikan dua matriks berlabel tak cocok.
- **Keterkaitan:** Menggunakan Bab 13B dan transisi Bab 14A.

</details>

<details>
<summary><strong>C. Restriksi peta pada subruang</strong></summary>

**Catatan:** Pembatasan domain dapat mengubah kernel dan sifat bijeksi walaupun rumus sama.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk T|U dan menguji apakah image masuk ruang target yang dipilih.
- **Poin bahasan:** domain dipersempit; kodomain tetap atau diperjelas; linearitas warisan.
- **Definisi & notasi:** T|U:U→W linear bila U≤V dan T:V→W linear.
- **Rumus & prosedur:** batasi input → cek keluaran → gunakan linearitas diwarisi.
- **Contoh & latihan:** T(x,y)=(x+y,y), U=span(1,0) menghasilkan image span(1,0).
- **Batas & asumsi:** Tidak menyatakan setiap subruang dipetakan ke dirinya sendiri.
- **Keterkaitan:** Membantu membaca syarat peta quotient pada Bab 17C.

</details>

<details>
<summary><strong>D. Invers fungsi bijektif otomatis linear</strong></summary>

**Catatan:** Membuktikan linearitas pembalik menutup celah definisi isomorfisme.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan pembalik T linear tanpa mengasumsikannya.
- **Poin bahasan:** preimage unik; linearitas T; identitas dua sisi.
- **Definisi & notasi:** T bijektif linear memberi T⁻¹(au+bv)=aT⁻¹u+bT⁻¹v.
- **Rumus & prosedur:** pilih prapeta x,y → terapkan T pada ax+by → gunakan keunikan prapeta → simpulkan.
- **Contoh & latihan:** T(x,y)=(x+y,y) memiliki invers (a,b)↦(a−b,b).
- **Batas & asumsi:** T harus bijektif; notasi prapeta himpunan pada Bab 11E tidak sama dengan inverse fungsi.
- **Keterkaitan:** Digunakan dalam kriteria isomorfisme Bab 16A.

</details>

<details>
<summary><strong>E. Kernel komposisi dan relasi citra</strong></summary>

**Catatan:** Ruang yang dimatikan tahap kedua dapat berasal dari keluaran tidak nol tahap pertama.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ker(ST)=T⁻¹(ker S).
- **Poin bahasan:** prapeta subruang; inklusi ker T; syarat lebih besar.
- **Definisi & notasi:** ST(u)=0 iff T(u)∈ker S.
- **Rumus & prosedur:** uraikan definisi → buktikan dua arah → tentukan kapan kernel membesar.
- **Contoh & latihan:** T(x,y)=(x,0), S(a,b)=b memberi ST=0 sehingga kernel ℝ², lebih besar dari ker T=span(0,1).
- **Batas & asumsi:** Tidak selalu ker(ST)=ker T; kesamaan perlu kondisi tambahan pada S di im T.
- **Keterkaitan:** Melengkapi batas rank komposisi Bab 12F.

</details>

</details>

<details>
<summary><strong>Bab 16: Isomorfisme dan klasifikasi dimensi hingga</strong></summary>

**Catatan:** Membedakan kesamaan objek dari kesamaan struktur dan membangun peta pembanding yang eksplisit.

<details>
<summary><strong>A. Definisi dan konstruksi isomorfisme dari basis</strong></summary>

**Catatan:** Isomorfisme mengkodekan operasi yang dijaga, bukan sekadar banyak elemen himpunan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan pemetaan basis ke basis memberi bijeksi linear.
- **Poin bahasan:** dua ruang atas medan sama; urutan; ekstensi unik.
- **Definisi & notasi:** T(bᵢ)=cᵢ untuk dua basis panjang n.
- **Rumus & prosedur:** gunakan ekstensi linear → kirim basis balik → cek dua komposisi identitas.
- **Contoh & latihan:** P₁→ℝ², a+bt↦(a,b) adalah isomorfisme.
- **Batas & asumsi:** Tidak perlu objek kedua identik literal dengan objek pertama.
- **Keterkaitan:** Menggunakan Bab 10D dan pembalik linear Bab 15D.

</details>

<details>
<summary><strong>B. Isomorfisme koefisien polinomial</strong></summary>

**Catatan:** Konstruksi konkret membedakan pernyataan ada dari pilihan peta tertentu.

**Brief:**
- **Tujuan:** Pembaca mampu mengonstruksi korespondensi P₂ dengan 𝔽³.
- **Poin bahasan:** koefisien baku; linear; invers rekonstruksi.
- **Definisi & notasi:** Φ(a+bt+ct²)=(a,b,c).
- **Rumus & prosedur:** buktikan linear → kernel nol → setiap tuple punya polinomial → tulis invers.
- **Contoh & latihan:** 1+2t+3t² berpasangan dengan (1,2,3).
- **Batas & asumsi:** Memilih basis lain menghasilkan isomorfisme koordinat lain; tidak ada identifikasi koefisien bebas basis.
- **Keterkaitan:** Memakai Bab 7C dan mewakili prinsip dimensi Bab 16D.

</details>

<details>
<summary><strong>C. Subruang ambien besar isomorfik ke koordinat kecil</strong></summary>

**Catatan:** Besar representasi ambien tidak sama dengan dimensi intrinsik ruang.

**Brief:**
- **Tujuan:** Pembaca mampu membangun isomorfisme bidang z=x+y dengan ℝ².
- **Poin bahasan:** dua koefisien; batas subruang; rekonstruksi.
- **Definisi & notasi:** Φ(x,y,x+y)=(x,y).
- **Rumus & prosedur:** buktikan linear dan dua arah → tulis invers (a,b)↦(a,b,a+b).
- **Contoh & latihan:** Φ(2,3,5)=(2,3).
- **Batas & asumsi:** Tidak mengklaim ℝ³ isomorfik ℝ²; domain hanya subruang berdimensi dua.
- **Keterkaitan:** Menggunakan basis bidang Bab 5A dan koordinat Bab 7D.

</details>

<details>
<summary><strong>D. Klasifikasi ruang hingga oleh dimensi</strong></summary>

**Catatan:** Teorema menyatakan keberadaan peta, tetapi tugas tetap dapat meminta pilihan peta eksplisit.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan V≅W iff dim V=dim W untuk medan sama dan dimensi hingga.
- **Poin bahasan:** citra basis; ekstensi basis ke basis; dua arah.
- **Definisi & notasi:** dimensi invariant di bawah isomorfisme.
- **Rumus & prosedur:** isomorfisme mengirim basis ke basis → panjang sama; jika panjang sama bangun peta Bab 16A.
- **Contoh & latihan:** P₂ dan Sym₂(ℝ) isomorfik karena sama berdimensi 3.
- **Batas & asumsi:** Kesamaan dimensi bukan kesamaan literal; medan sama wajib dan contoh harus menyebutnya.
- **Keterkaitan:** Konstruksi antara polinomial dan matriks dipakai pada Bab 21B.

</details>

<details>
<summary><strong>E. Saksi ketidakisomorfikan dan peta yang salah</strong></summary>

**Catatan:** Dua jenis penolakan ini memerlukan alasan yang berbeda dan tidak boleh dicampur.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan tidak ada isomorfisme dari satu kandidat gagal.
- **Poin bahasan:** dimensi berbeda; kernel kandidat; onto; klaim global.
- **Definisi & notasi:** V≇W bila dimensi hingga berbeda.
- **Rumus & prosedur:** cek dimensi → jika sama audit peta tertentu → jangan simpulkan tidak ada peta hanya dari satu kegagalan.
- **Contoh & latihan:** P₂≇ℝ², tetapi T:ℝ²→ℝ²,T(x,y)=(x,0) gagal meski kedua ruang isomorfik.
- **Batas & asumsi:** Gagal satu kandidat tidak menolak keberadaan kandidat lain.
- **Keterkaitan:** Memakai Bab 12C–D dan klasifikasi Bab 16D.

</details>

<details>
<summary><strong>F. Isomorfisme memindahkan subruang dan basis</strong></summary>

**Catatan:** Struktur bagian dapat dipindahkan sesudah pembalik yang sah tersedia.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan T(U) subruang dengan basis citra bila T isomorfisme.
- **Poin bahasan:** linearitas; injektif; dimensi; struktur diwariskan.
- **Definisi & notasi:** bila (uᵢ) basis U, maka (Tuᵢ) basis T(U).
- **Rumus & prosedur:** buktikan spanning citra → tarik relasi nol melalui injektivitas → simpulkan.
- **Contoh & latihan:** Φ:P₂→ℝ³ mengirim span(1,t²) ke span(e₁,e₃).
- **Batas & asumsi:** Tidak menyatakan setiap peta linear mempertahankan independensi; injektivitas diperlukan.
- **Keterkaitan:** Mendukung penalaran quotient Bab 17 dan basis dual Bab 18.

</details>

</details>

<details>
<summary><strong>Bab 17: Ruang quotient dan isomorfisme pertama</strong></summary>

**Catatan:** Memberi pengayaan yang menjelaskan hilangnya arah kernel melalui kelas ekuivalensi, bukan sekadar kesamaan angka dimensi.

<details>
<summary><strong>A. Kelas v+U dan kesamaan kelas</strong></summary>

**Catatan:** Menyebut kelas secara eksplisit menghindari salah memilih satu wakil sebagai seluruh elemen.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan quotient sebagai himpunan kelas, bukan subset pilihan wakil.
- **Poin bahasan:** U≤V; v−w∈U; nol quotient.
- **Definisi & notasi:** v+U=w+U iff v−w∈U; nolnya U.
- **Rumus & prosedur:** buktikan relasi ekuivalensi → deskripsikan kelas → identifikasi nol.
- **Contoh & latihan:** U=span(1,0) pada ℝ² membuat (2,3)+U=(0,3)+U.
- **Batas & asumsi:** Elemen V/U adalah kelas; wakil tidak unik dan bukan koordinat baru otomatis.
- **Keterkaitan:** Operasi quotient dibuktikan terdefinisi pada Bab 17B.

</details>

<details>
<summary><strong>B. Operasi quotient yang tidak bergantung wakil</strong></summary>

**Catatan:** Penutupan U tepat menjadi alasan pilihan wakil tidak memengaruhi hasil.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan penjumlahan dan skalar pada kelas sah.
- **Poin bahasan:** perubahan wakil oleh U; penutupan; operasi warisan.
- **Definisi & notasi:** (v+U)+(w+U)=(v+w)+U, a(v+U)=av+U.
- **Rumus & prosedur:** ubah wakil v+u,w+u′ → tunjukkan selisih hasil tetap di U → warisi aksioma.
- **Contoh & latihan:** untuk U=span(1,0), (2,3)+U ditambah (4,1)+U menghasilkan (0,4)+U.
- **Batas & asumsi:** Harus membuktikan kedua operasi well-defined sebelum memakai aksioma quotient.
- **Keterkaitan:** Peta turun pada Bab 17C memakai mekanisme yang sama.

</details>

<details>
<summary><strong>C. Peta turun melalui quotient</strong></summary>

**Catatan:** Syarat mematikan U adalah uji inti, bukan tambahan opsional.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan syarat agar T(v+U)=T(v) terdefinisi.
- **Poin bahasan:** U⊆ker T; keluaran sama; pemfaktoran.
- **Definisi & notasi:** T̄:V/U→W, T̄(v+U)=T(v) ada iff U≤ker T.
- **Rumus & prosedur:** bandingkan v dan v+u → buktikan perlu dan cukup → cek linearitas.
- **Contoh & latihan:** T(x,y)=y turun melalui U=span(1,0), tetapi T(x,y)=x tidak.
- **Batas & asumsi:** Kodomain tetap W; jangan menjamin bijektif hanya karena peta turun ada.
- **Keterkaitan:** Mengarah ke U=ker T pada Bab 17E.

</details>

<details>
<summary><strong>D. Dimensi quotient dari basis yang diperluas</strong></summary>

**Catatan:** Dimensi quotient menghitung arah yang masih dibedakan setelah U dihapus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dim(V/U)=dim V−dim U.
- **Poin bahasan:** basis U; vektor tambahan; kelas tambahan.
- **Definisi & notasi:** bila basis V=(u₁,…,u_r,v₁,…,v_s), basis quotient=(v₁+U,…,v_s+U).
- **Rumus & prosedur:** buktikan span kelas → relasi kelas nol berarti kombinasi v masuk U → gunakan basis V untuk independensi.
- **Contoh & latihan:** P₂/ker E untuk E(p)=(p(0),p(1)) berdimensi 3−1=2.
- **Batas & asumsi:** V hingga; basis kelas U sendiri adalah nol sehingga tidak ikut basis quotient.
- **Keterkaitan:** Memakai Bab 6C dan kernel evaluasi Bab 11D.

</details>

<details>
<summary><strong>E. Teorema isomorfisme pertama dengan peta eksplisit</strong></summary>

**Catatan:** Peta eksplisit memberi informasi lebih kuat daripada kebetulan dua ruang berdimensi sama.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan V/ker T≅im T.
- **Poin bahasan:** well-defined; linear; injektif; onto image.
- **Definisi & notasi:** T̃(v+ker T)=T(v) dengan kodomain im T.
- **Rumus & prosedur:** gunakan Bab 17C → kernel kelas nol → setiap elemen image memiliki wakil → simpulkan.
- **Contoh & latihan:** E:P₂→ℝ² memberi P₂/span(t²−t)≅ℝ².
- **Batas & asumsi:** Tidak mengganti kodomain dengan seluruh W kecuali T onto W; bukti tidak perlu dimensi hingga.
- **Keterkaitan:** Menggabungkan Bab 11, Bab 12 dan konstruksi quotient Bab 17A–D.

</details>

</details>

<details>
<summary><strong>Bab 18: Ruang dual, basis dual, dan annihilator</strong></summary>

**Catatan:** Memperlakukan pembaca koefisien sebagai vektor fungsi serta membedakannya dari identifikasi berbasis inner product.

<details>
<summary><strong>A. Fungsional linear dan ruang dual</strong></summary>

**Catatan:** Skalar hasil evaluasi tidak berarti fungsional itu sendiri adalah skalar.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan V* sebagai L(V,𝔽).
- **Poin bahasan:** keluaran skalar; operasi titik demi titik; nol fungsional.
- **Definisi & notasi:** V*={f:V→𝔽 linear}.
- **Rumus & prosedur:** buktikan penutupan operasi → bandingkan vektor dan fungsional → evaluasi contoh.
- **Contoh & latihan:** f(x,y)=2x−y memberi f(3,1)=5.
- **Batas & asumsi:** Dual aljabar; tidak ada asumsi inner product atau kontinuitas.
- **Keterkaitan:** Memakai L(V,W) Bab 10E dan menyediakan basis dual Bab 18B.

</details>

<details>
<summary><strong>B. Basis dual sebagai pembaca koefisien</strong></summary>

**Catatan:** Mengevaluasi pada anggota basis membuat koefisien relasi fungsional terbaca satu per satu.

**Brief:**
- **Tujuan:** Pembaca mampu membangun bⁱ dengan bⁱ(bⱼ)=δᵢⱼ.
- **Poin bahasan:** basis terurut; ekstensi linear; koordinat.
- **Definisi & notasi:** bⁱ(Σcⱼbⱼ)=cᵢ.
- **Rumus & prosedur:** tentukan nilai pada basis → perluas → buktikan bebas dan spanning setiap f dari f(bⱼ).
- **Contoh & latihan:** B=((1,1),(1,−1)) memberi b¹(x,y)=(x+y)/2,b²(x,y)=(x−y)/2.
- **Batas & asumsi:** Finite-dimensional; basis dual bergantung basis awal.
- **Keterkaitan:** Menggunakan Bab 10D dan matriks inverse basis Buku 08.

</details>

<details>
<summary><strong>C. Matriks dual sebagai transpose</strong></summary>

**Catatan:** Transpose memiliki makna konseptual sebagai menarik pembaca keluaran ke pembaca masukan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan [T*]B*←C*=[T]C←Bᵀ.
- **Poin bahasan:** arah berbalik; T*(f)=f∘T; evaluasi basis.
- **Definisi & notasi:** T*:W*→V*.
- **Rumus & prosedur:** evaluasi T*(cⁱ) pada bⱼ → baca entri matriks → cocokkan transpose.
- **Contoh & latihan:** M=[1,1,0;0,1,1] memberi Mᵀ=[1,0;1,1;0,1].
- **Batas & asumsi:** Ini dual aljabar, bukan adjoint Hermitian; basis dual harus cocok.
- **Keterkaitan:** Menghubungkan transpose Buku 08 Bab 5 dengan komposisi Bab 15.

</details>

<details>
<summary><strong>D. Annihilator subruang dan dimensinya</strong></summary>

**Catatan:** Pernyataan mematikan U tidak memerlukan pilihan panjang dan sudut.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung U°={f:f(U)=0} dalam V*.
- **Poin bahasan:** basis U diperluas; pembaca tambahan; dimensi hingga.
- **Definisi & notasi:** dim U°=dim V−dim U.
- **Rumus & prosedur:** perluas basis U → pilih fungsional dual untuk vektor tambahan → buktikan basis annihilator.
- **Contoh & latihan:** U=span(1,1,0)≤ℝ³ memberi U°={(a,−a,c):a,c∈ℝ}, dimensi 2.
- **Batas & asumsi:** Anggota U° adalah fungsional, bukan otomatis vektor ortogonal dalam V.
- **Keterkaitan:** Dibandingkan dengan komplemen ortogonal pada Bab 20A setelah inner product tersedia.

</details>

<details>
<summary><strong>E. Dual ganda dan evaluasi alami</strong></summary>

**Catatan:** Identifikasi ke dual ganda berbeda dari memilih pasangan basis untuk dual pertama.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan v↦(f↦f(v)) isomorfisme ketika V hingga.
- **Poin bahasan:** V**; injektif dari pembaca koordinat; dimensi sama.
- **Definisi & notasi:** J(v)(f)=f(v).
- **Rumus & prosedur:** buktikan linear → jika semua f(v)=0 gunakan basis dual untuk v=0 → samakan dimensi untuk onto.
- **Contoh & latihan:** V=ℝ²,v=(3,1),f(x,y)=2x−y memberi J(v)(f)=5.
- **Batas & asumsi:** Jangan menyatakan J onto bagi semua ruang tak hingga; tidak menyamakan V≅V* secara kanonik tanpa struktur tambahan.
- **Keterkaitan:** Memakai Bab 18B dan kriteria bijeksi Bab 12E.

</details>

<details>
<summary><strong>F. Irisan annihilator dan jumlah subruang</strong></summary>

**Catatan:** Identitas menukar operasi jumlah objek dengan irisan pembaca yang menolkan objek tersebut.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan (U+W)°=U°∩W°.
- **Poin bahasan:** f mematikan dua bagian; dua inklusi; linearitas.
- **Definisi & notasi:** f(u+w)=f(u)+f(w).
- **Rumus & prosedur:** nol pada jumlah ⇒ nol masing-masing dengan komponen lain nol → arah balik dari linearitas.
- **Contoh & latihan:** U=span(e₁),W=span(e₂) pada ℝ³ memberi annihilator jumlah span(e₃*).
- **Batas & asumsi:** Tidak menyamakan tanda ° dengan ⊥ sebelum inner product ditetapkan.
- **Keterkaitan:** Menggunakan Bab 8B dan definisi Bab 18D.

</details>

</details>

<details>
<summary><strong>Bab 19: Bekal hasil kali dalam real dan ortogonalitas</strong></summary>

**Catatan:** Menambah struktur pengukuran secara eksplisit sebagai bekal Buku 11, bukan menganggapnya melekat pada semua ruang vektor.

<details>
<summary><strong>A. Aksioma hasil kali dalam real</strong></summary>

**Catatan:** Hasil kali dalam adalah pilihan struktur tambahan yang dapat berbeda pada ruang sama.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa bilinear, simetris dan positif definit.
- **Poin bahasan:** dua masukan; nilai skalar; positif untuk v≠0.
- **Definisi & notasi:** ⟨u,v⟩ linear tiap masukan, ⟨u,v⟩=⟨v,u⟩, ⟨v,v⟩&gt;0 untuk v≠0.
- **Rumus & prosedur:** nyatakan rumus → verifikasi tiga sifat → tunjukkan nol hanya untuk v=0.
- **Contoh & latihan:** ⟨(x,y),(a,b)⟩=2xa+yb memberi ⟨(1,2),(3,4)⟩=14.
- **Batas & asumsi:** Bagian ini real; rumus kompleks memerlukan konjugasi dan dipetakan sebagai prasyarat lanjutan Buku 11.
- **Keterkaitan:** Memisahkan annihilator Bab 18D dari ortogonalitas Bab 20A.

</details>

<details>
<summary><strong>B. Norma dan ortogonalitas dari hasil kali dalam</strong></summary>

**Catatan:** Pilihan rumus menentukan ukuran, sehingga panjang tidak boleh dibaca hanya dari tampilan koordinat.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan panjang dan tegak lurus tanpa mengandaikan basis standar.
- **Poin bahasan:** norma kuadrat; nilai nol; sudut tidak wajib.
- **Definisi & notasi:** ‖v‖²=⟨v,v⟩ dan u⊥v iff ⟨u,v⟩=0.
- **Rumus & prosedur:** hitung hasil kali dalam → periksa norma → bedakan vektor nol dari ortogonalitas.
- **Contoh & latihan:** pada dot standar, (3,4) bernorma 5 dan (1,1)⊥(1,−1).
- **Batas & asumsi:** Tidak memakai bilinear tak definit sebagai inner product; norma nol harus memaksa v=0.
- **Keterkaitan:** Normalisasi dan Gram–Schmidt memakai norma ini pada Bab 19E.

</details>

<details>
<summary><strong>C. Cauchy–Schwarz dan tanda positif</strong></summary>

**Catatan:** Bukti ketaksamaan menjadi latihan membedakan kasus nol sebelum pembagian.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan |⟨u,v⟩|²≤‖u‖²‖v‖².
- **Poin bahasan:** kasus v=0; norma kuadrat tidak negatif; proyeksi satu arah.
- **Definisi & notasi:** 0≤‖u−(⟨u,v⟩/‖v‖²)v‖² untuk v≠0.
- **Rumus & prosedur:** pisahkan v=0 → perluas kuadrat → susun ulang → sebut syarat kesamaan dependen.
- **Contoh & latihan:** u=(1,2),v=(2,1): 16≤25.
- **Batas & asumsi:** Pembagian oleh norma kuadrat hanya bila v≠0; tidak mengambil teori norma umum.
- **Keterkaitan:** Menopang interpretasi ortogonal Bab 20 tanpa analisis numerik kondisi.

</details>

<details>
<summary><strong>D. Koordinat terhadap basis ortogonal</strong></summary>

**Catatan:** Koefisien diperoleh melalui struktur pengukuran yang kini sudah dinyatakan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan koefisien ⟨v,uᵢ⟩/⟨uᵢ,uᵢ⟩.
- **Poin bahasan:** basis ortogonal nonnol; pembaca koefisien; ortonormal khusus.
- **Definisi & notasi:** v=Σcᵢuᵢ memberi cᵢ=⟨v,uᵢ⟩/‖uᵢ‖².
- **Rumus & prosedur:** ambil hasil kali dalam dengan uᵢ → hapus suku silang → bagi normanya.
- **Contoh & latihan:** u₁=(1,1),u₂=(1,−1),v=(3,1) memberi koefisien (2,1).
- **Batas & asumsi:** Rumus tidak berlaku langsung untuk basis tidak ortogonal; v harus di span untuk ekspansi lengkap.
- **Keterkaitan:** Dibandingkan pembaca basis dual Bab 18B dan proyeksi Bab 20B.

</details>

<details>
<summary><strong>E. Gram–Schmidt dan normalisasi yang sah</strong></summary>

**Catatan:** Pembuktian nonnol adalah syarat algoritme, bukan detail yang dapat dilewati.

**Brief:**
- **Tujuan:** Pembaca mampu membangun basis ortogonal dari daftar bebas.
- **Poin bahasan:** kurangi komponen terdahulu; nonnol; span prefiks sama.
- **Definisi & notasi:** uₖ=vₖ−Σⱼ&lt;ₖ(⟨vₖ,uⱼ⟩/‖uⱼ‖²)uⱼ lalu eₖ=uₖ/‖uₖ‖.
- **Rumus & prosedur:** buktikan ortogonal dan span tiap prefiks → uₖ≠0 dari independensi → normalisasi.
- **Contoh & latihan:** v₁=(1,1,0),v₂=(1,0,1) memberi u₂=(1/2,−1/2,1), ‖u₂‖²=3/2.
- **Batas & asumsi:** Bila input dependen, residu nol tidak boleh dinormalisasi; QR numerik/SVD tidak dibahas.
- **Keterkaitan:** Memakai Bab 4A, Bab 19D dan menyediakan basis untuk dekomposisi Bab 20.

</details>

</details>

<details>
<summary><strong>Bab 20: Komplemen dan proyeksi ortogonal</strong></summary>

**Catatan:** Menafsirkan dekomposisi ruang melalui hasil kali dalam yang telah dipilih serta membedakannya dari pelengkap aljabar umum.

<details>
<summary><strong>A. Komplemen ortogonal sebagai subruang</strong></summary>

**Catatan:** Kuantor semua u dapat diganti pengujian basis setelah linearitas dibuktikan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan U⊥={v:⟨v,u⟩=0 untuk semua u∈U} subruang.
- **Poin bahasan:** semua anggota U; basis cukup; ukuran ambien.
- **Definisi & notasi:** U⊥≤V.
- **Rumus & prosedur:** gunakan bilinear untuk penutupan → cukup uji basis U → selesaikan kendala.
- **Contoh & latihan:** U=span(1,1,0) di ℝ³ dengan dot standar memberi U⊥={(a,−a,c)}.
- **Batas & asumsi:** Notasi sama bentuknya dengan annihilator koordinat tetapi jenis objek berbeda.
- **Keterkaitan:** Menggunakan Bab 18D sebagai perbandingan, bukan identifikasi otomatis.

</details>

<details>
<summary><strong>B. Proyeksi dari basis ortogonal</strong></summary>

**Catatan:** Verifikasi dua syarat memberi alasan proyeksi benar tanpa menebak titik terdekat.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan p_U(v)=Σ⟨v,uᵢ⟩uᵢ/‖uᵢ‖².
- **Poin bahasan:** keluaran dalam U; residual ortogonal; basis nonnol.
- **Definisi & notasi:** v−p_U(v)∈U⊥.
- **Rumus & prosedur:** bentuk jumlah → cek keanggotaan U → uji residual pada setiap basis → simpulkan.
- **Contoh & latihan:** U=span(1,1,0),v=(3,1,2) memberi p=(2,2,0), residual=(1,−1,2).
- **Batas & asumsi:** U berdimensi hingga dan basis ortogonal tersedia; tidak menggunakan rumus ini untuk basis umum.
- **Keterkaitan:** Memakai Gram–Schmidt Bab 19E dan menyediakan dekomposisi Bab 20D.

</details>

<details>
<summary><strong>C. Peta proyeksi ortogonal dan idempoten</strong></summary>

**Catatan:** Jenis proyeksi harus dibuktikan, bukan disimpulkan dari satu identitas kuadrat.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kernel dan image dari proyeksi yang dipilih.
- **Poin bahasan:** linear; p²=p; im U; ker U⊥.
- **Definisi & notasi:** matriks p untuk garis (1,1) ialah (1/2)[1,1;1,1].
- **Rumus & prosedur:** buktikan linear dari formula → p identitas pada U → karakterisasi kernel dari residual.
- **Contoh & latihan:** p(3,1)=(2,2), p²=p.
- **Batas & asumsi:** Idempoten saja tidak menjamin ortogonal; proyeksi Bab 9E menjadi pembanding.
- **Keterkaitan:** Menggabungkan Bab 9E, Bab 11 dan Bab 20B.

</details>

<details>
<summary><strong>D. Dekomposisi V=U⊕U⊥ pada dimensi hingga</strong></summary>

**Catatan:** Positif definit membuat pelengkap ortogonal unik sesudah struktur pengukuran ditetapkan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan eksistensi dan keunikan komponen ortogonal.
- **Poin bahasan:** v=p(v)+(v−p(v)); irisan nol; positif definit.
- **Definisi & notasi:** bila V real hingga dengan inner product, V=U⊕U⊥.
- **Rumus & prosedur:** gunakan formula proyeksi untuk jumlah → w di irisan memiliki ⟨w,w⟩=0 → simpulkan nol.
- **Contoh & latihan:** (3,1,2)=(2,2,0)+(1,−1,2) untuk U Bab 20B.
- **Batas & asumsi:** Jangan mengklaim dekomposisi setiap subruang pada ruang inner product tak hingga tanpa hipotesis tambahan.
- **Keterkaitan:** Memperkuat pelengkap aljabar tak unik Bab 9C.

</details>

<details>
<summary><strong>E. Dimensi komplemen dan ortogonal ganda</strong></summary>

**Catatan:** Hasil dimensi mengikuti struktur yang sudah dibuktikan, bukan menjadi tebakan untuk mengganti bukti.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dim U⊥=dim V−dim U dan (U⊥)⊥=U.
- **Poin bahasan:** jumlah langsung; inklusi; dimensi sama.
- **Definisi & notasi:** V hingga, inner product real tetap.
- **Rumus & prosedur:** hitung dari dekomposisi → buktikan U⊆(U⊥)⊥ → bandingkan dimensi → simpulkan.
- **Contoh & latihan:** U garis dalam ℝ³ memberi dim U⊥=2 dan dim (U⊥)⊥=1.
- **Batas & asumsi:** Kesamaan dimensi baru menyimpulkan kesamaan setelah inklusi tersedia.
- **Keterkaitan:** Memakai Bab 6E dan Bab 20D; bekal teori spektral tetap dilanjutkan di Buku 11.

</details>

<details>
<summary><strong>F. Pemeriksaan ortogonalitas bergantung struktur</strong></summary>

**Catatan:** Struktur tambahan yang berubah dapat mengubah proyeksi tanpa mengubah ruang vektornya.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan pelengkap untuk dua hasil kali dalam.
- **Poin bahasan:** dot standar; bobot positif; fungsional nol berubah.
- **Definisi & notasi:** pada ⟨(x,y),(a,b)⟩₂=2xa+yb, ortogonal (1,1) memenuhi 2x+y=0.
- **Rumus & prosedur:** tulis rumus terpilih → uji vektor → jangan pakai hasil dot standar begitu saja.
- **Contoh & latihan:** (1,−1) ortogonal (1,1) untuk dot standar, tetapi hasil kali dalam berbobotnya 1; (1,−2) ortogonal berbobot.
- **Batas & asumsi:** Tidak mengidentikkan inner product berbobot dengan perubahan medan.
- **Keterkaitan:** Menutup perbedaan dual aljabar Bab 18 dengan geometri inner product Bab 19–20.

</details>

</details>

<details>
<summary><strong>Bab 21: Tugas integratif ruang dan peta</strong></summary>

**Catatan:** Menguji basis, representasi, kernel/image dan isomorfisme dalam satu argumen yang jelas objek serta medan skalarnya.

<details>
<summary><strong>A. Evaluasi, serat, dan quotient polinomial</strong></summary>

**Catatan:** Beberapa bahasa harus saling cocok, bukan menjadi hasil terpisah tanpa pembuktian hubungan.

**Brief:**
- **Tujuan:** Pembaca mampu mengklasifikasi peta evaluasi P₂→ℝ² secara lengkap.
- **Poin bahasan:** basis; kernel; image; semua prapeta; peta quotient.
- **Definisi & notasi:** E(p)=(p(0),p(1)).
- **Rumus & prosedur:** buat matriks → cari kernel/image → tulis serat target → bangun isomorfisme quotient.
- **Contoh & latihan:** E⁻¹(1,3)={1+2t+s(t²−t):s∈ℝ}, kernel dimensi 1, image dimensi 2.
- **Batas & asumsi:** Tugas meminta seluruh keluarga, bukan satu polinomial interpolan; tanpa turunan/integral.
- **Keterkaitan:** Mengintegrasikan Bab 11D–E, Bab 12B, Bab 13C dan Bab 17E.

</details>

<details>
<summary><strong>B. Isomorfisme polinomial dan matriks simetris</strong></summary>

**Catatan:** Struktur yang dijaga harus disebut agar isomorfisme vektor tidak disalahartikan sebagai isomorfisme aljabar.

**Brief:**
- **Tujuan:** Pembaca mampu membangun peta eksplisit serta memeriksa operasi dan pembalik.
- **Poin bahasan:** Φ(a+bt+ct²)=[a,b;b,c]; tiga parameter.
- **Definisi & notasi:** Φ:P₂→Sym₂(ℝ).
- **Rumus & prosedur:** cek linear → tulis inverse dari tiga entri → verifikasi dua komposisi → pindahkan basis.
- **Contoh & latihan:** Φ(1+2t+3t²)=[1,2;2,3].
- **Batas & asumsi:** Tidak menyatakan peta ini mempertahankan produk polinomial atau perkalian matriks.
- **Keterkaitan:** Menggunakan Bab 5C dan Bab 16D–F.

</details>

<details>
<summary><strong>C. Tiga subruang dan jebakan irisan sepasang</strong></summary>

**Catatan:** Contoh tiga arah memaksa pembaca memeriksa hipotesis di luar kasus pasangan.

**Brief:**
- **Tujuan:** Pembaca mampu menolak syarat irisan berpasangan nol sebagai cukup untuk tiga jumlah langsung.
- **Poin bahasan:** L₁,L₂,L₃; relasi tiga komponen; total dimensi.
- **Definisi & notasi:** L₁=span(e₁),L₂=span(e₂),L₃=span(e₁+e₂) di ℝ².
- **Rumus & prosedur:** cek tiga irisan sepasang nol → tulis e₁+e₂−(e₁+e₂)=0 → tolak jumlah langsung tiga.
- **Contoh & latihan:** setiap Lᵢ berdimensi 1 tetapi jumlahnya berdimensi 2, bukan 3.
- **Batas & asumsi:** Untuk banyak subruang, gunakan keunikan semua komponen sekaligus, bukan menerapkan kriteria dua ruang secara salah.
- **Keterkaitan:** Memperluas Bab 9A–B dan rumus dimensi Bab 8D.

</details>

<details>
<summary><strong>D. Komposisi dengan basis perantara berbeda</strong></summary>

**Catatan:** Label basis dapat mendeteksi kesalahan yang tidak terlihat dari ukuran matriks saja.

**Brief:**
- **Tujuan:** Pembaca mampu menyisipkan matriks transisi agar produk mewakili peta yang benar.
- **Poin bahasan:** label tengah; P transisi; urutan ST.
- **Definisi & notasi:** M(ST)=M(S)P_C′←C M(T) bila keluaran T memakai C dan input S memakai C′.
- **Rumus & prosedur:** tulis diagram → hitung P → lakukan produk terurut → cek pada objek.
- **Contoh & latihan:** T=I dengan keluaran B=((1,1),(1,−1)), S(x,y)=x dengan input standar: M(T)=1/2[1,1;1,−1], P=[1,1;1,−1], M(S)=[1,0], hasil [1,0].
- **Batas & asumsi:** Mengalikan M(S)M(T) tanpa P menghasilkan [1/2,1/2] yang salah meskipun ukuran cocok.
- **Keterkaitan:** Mengintegrasikan Bab 13B, Bab 14A dan Bab 15B.

</details>

<details>
<summary><strong>E. Audit klaim universal dengan bukti dan penyangkal</strong></summary>

**Catatan:** Audit akhir meminta alasan tiap koreksi, bukan hanya jawaban benar/salah.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan uji contoh dari bukti lengkap mengenai ruang dan peta.
- **Poin bahasan:** kernel nol; contoh nonlinear; proyeksi; batas hingga.
- **Definisi & notasi:** klaim harus menyertakan kuantor, medan dan domain/kodomain.
- **Rumus & prosedur:** cari hipotesis yang hilang → bangun saksi → ganti dengan pernyataan benar dan buktikan.
- **Contoh & latihan:** p↦tp pada ℝ[t] injektif tidak onto; f(x)=x² lolos nol tetapi tidak linear; (x,y)↦(x−y,0) idempoten bukan proyeksi ortogonal standar.
- **Batas & asumsi:** Jangan mengubah definisi ruang atau hasil kali dalam diam-diam untuk menyelamatkan klaim.
- **Keterkaitan:** Menggabungkan batas Bab 6F, Bab 10B, Bab 12E dan Bab 20C.

</details>

</details>
