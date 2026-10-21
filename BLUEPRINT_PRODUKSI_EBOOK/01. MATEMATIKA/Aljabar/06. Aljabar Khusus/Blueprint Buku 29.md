# Aljabar Multilinear dan Tensor: Ruang Dual, Produk Luar, dan Ruang Tensor

## Daftar Bab Buku 29

<details>
<summary><strong>Bab 1: Multilinear bukan linear bersama</strong></summary>

**Catatan:** Batas: bentuk multilinear, ruang dual, produk luar, dan ruang tensor. Aljabar linear dasar di Buku 09–11; kalkulus tensor atas ruang dan koordinat menjadi milik cabang Calculus, serta aplikasi medan fisika menjadi milik bidang Fisika. Uji setiap slot sebelum membangun ruang universal. Definisi Bab: k field, V, W, U finite-dimensional; b:V×W→U bilinear berarti linear pada setiap slot terpisah. Batas Bab: Tidak membangun ulang linear algebra Buku09–11.

<details>
<summary><strong>A. Dua slot terpisah</strong></summary>

**Catatan:** Menguji b pada satu pasangan v, w tidak membuktikan linearitas untuk seluruh masukan.

**Brief:**
- **Tujuan:** Pembaca mampu menguji bilinearitas dengan residual pada masing-masing slot dan menolak uji linearitas gabungan yang tidak sesuai.
- **Poin bahasan:** • memeriksa linearitas b(v, −) dan b(−, w); • skalar keluar dari satu slot; • b(0, w)=0
- **Definisi & notasi:** Peta bilinear ialah fungsi dua masukan v∈V, w∈W yang linear terhadap setiap masukan ketika yang lain ditahan tetap. Notasi b_v adalah fungsi w↦b(v, w). Notasi lokal: b_v(w)=b(v, w), b^w(v)=b(v, w).
- **Rumus & prosedur:** 1) Tetapkan v dan tulis residual Rw=b(v, αw+βw′)−αb(v, w)−βb(v, w′); ekspansi rumus b harus membatalkan setiap suku untuk semua skalar α, β. 2) Tetapkan w lalu evaluasi Rv=b(αv+βv′, w)−αb(v, w)−βb(v′, w); simpulkan bilinear hanya jika Rv=Rw=0 identik, termasuk pengujian b(0, w)=b(v, 0)=0.
- **Contoh & latihan:** Contoh: Bentuk bilinear b pada Q² diberikan b(x, y)=x1y2+2x2y1 sehingga b((1, 2), (3, 4))=16 dan b((2, 4), (3, 4))=32. Latihan: Tentukan b((1, 2), (0, 1)) lalu periksa linearitas slot kedua pada jumlah (3, 4)+(0, 1).
- **Batas & asumsi:** V=W=Q² pada perhitungan; linearitas setiap slot memakai skalar dalam field yang sama.
- **Keterkaitan:** Alat: —; Pemakai: B29-01B, B29-01C, B29-01D, B29-01E, B29-03A, B29-03B, B29-03C, B29-03D, B29-03E; Orientasi: Penggunaan hasil: Menguji bilinearitas dengan residual pada masing-masing slot dan menolak uji linearitas gabungan yang tidak sesuai. Selanjutnya, tentukan b((1, 2), (0, 1)) lalu periksa linearitas slot kedua pada jumlah (3, 4)+(0, 1); Catatan: Menguji b pada satu pasangan v, w tidak membuktikan linearitas untuk seluruh masukan.

</details>

<details>
<summary><strong>B. Peta universal bukan linear gabungan</strong></summary>

**Catatan:** Penjumlahan dua pasangan mengubah kedua slot sehingga menghasilkan dua suku silang.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan sifat linear pada ruang hasil kali dengan sifat linear terpisah melalui suku silang.
- **Poin bahasan:** • membandingkan b(v+v′, w+w′); • empat suku muncul; • cross terms tidak hilang
- **Definisi & notasi:** Linearitas gabungan berarti f(u+v)=f(u)+f(v) pada ruang V×W dengan penjumlahan komponen. Bilinearitas tidak mensyaratkan persamaan ini karena kedua slot dapat berubah sekaligus. Notasi lokal: v, v′∈V; w, w′∈W.
- **Rumus & prosedur:** 1) Ekspansi dengan linearitas terpisah memberi b(v+v′, w+w′)=b(v, w)+b(v, w′)+b(v′, w)+b(v′, w′); pertahankan kedua suku silang saat membandingkan penjumlahan pasangan. 2) Kurangkan b(v, w)+b(v′, w′) dan hitung R=b(v, w′)+b(v′, w); pada Q dengan b(x, y)=xy dan semua input 1, R=2≠0, jadi linearitas gabungan gagal.
- **Contoh & latihan:** Contoh: Peta hasil kali b:Q×Q→Q, b(x, y)=xy, bersifat bilinear tetapi b((1, 0)+(0, 1))=1 sementara b(1, 0)+b(0, 1)=0. Latihan: Ulangi uji linearitas gabungan pada pasangan (2, 0) dan (0, 3), lalu jelaskan asal selisih 6.
- **Batas & asumsi:** Ruang hasil kali menggunakan operasi komponen; b(x, y)=xy dihitung atas Q, bukan sebagai peta satu variabel.
- **Keterkaitan:** Alat: B29-01A; Pemakai: B29-01E; Orientasi: Penggunaan hasil: Membedakan sifat linear pada ruang hasil kali dengan sifat linear terpisah melalui suku silang. Selanjutnya, ulangi uji linearitas gabungan pada pasangan (2, 0) dan (0, 3), lalu jelaskan asal selisih 6; Catatan: Penjumlahan dua pasangan mengubah kedua slot sehingga menghasilkan dua suku silang.

</details>

<details>
<summary><strong>C. Tiga slot</strong></summary>

**Catatan:** Contoh dua slot tidak cukup untuk memeriksa koefisien pada slot ketiga.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan peta trilinear dari nilai basis dan membuktikan linearitas tiga slot secara terpisah.
- **Poin bahasan:** • mengembangkan t(v₁+v₂, w, u); • slot lain tetap; • iterasikan ekspansi
- **Definisi & notasi:** Peta trilinear adalah fungsi tiga masukan yang linear pada masing-masing slot dengan dua slot lain tetap. Koefisien t(ei, ej, ek) menentukan seluruh nilai lewat ekspansi basis. Notasi lokal: t:V×W×U→k.
- **Rumus & prosedur:** 1) Nyatakan v=Σi ai ei, w=Σj bj fj, u=Σl cl gl lalu kembangkan slot pertama t(v, w, u)=Σi ai t(ei, w, u), dengan dua slot lainnya tetap dan jumlah finite. 2) Kembangkan slot kedua dan ketiga menjadi t(v, w, u)=Σi, j, l ai bj cl t(ei, fj, gl); periksa masing-masing keluarga koefisien muncul berpangkat satu untuk membuktikan tiga linearitas terpisah.
- **Contoh & latihan:** Contoh: Peta trilinear t:Q²×Q²×Q²→Q, t(x, y, z)=x1y2z1, bernilai 30 pada ((2, 1), (0, 3), (5, 4)). Latihan: Ganti z dengan (1, 0)+(4, 4) dan tunjukkan bahwa dua nilai trilinear yang dijumlahkan tetap menghasilkan 30.
- **Batas & asumsi:** Ketiga ruang pada contoh Q²; tiga slot tidak digabung menjadi satu syarat linearitas pada Q⁶.
- **Keterkaitan:** Alat: B29-01A; Pemakai: B29-12A, B29-12B, B29-12C, B29-12D, B29-12E; Orientasi: Penggunaan hasil: Menentukan peta trilinear dari nilai basis dan membuktikan linearitas tiga slot secara terpisah. Selanjutnya, ganti z dengan (1, 0)+(4, 4) dan tunjukkan bahwa dua nilai trilinear yang dijumlahkan tetap menghasilkan 30; Catatan: Contoh dua slot tidak cukup untuk memeriksa koefisien pada slot ketiga.

</details>

<details>
<summary><strong>D. Nilai pada basis</strong></summary>

**Catatan:** Kesamaan satu nilai b(x, y) tidak menjamin kesamaan seluruh tabel koefisien.

**Brief:**
- **Tujuan:** Pembaca mampu merekonstruksi bentuk bilinear secara unik dari tabel nilainya pada pasangan basis.
- **Poin bahasan:** • menulis semua argumen dalam basis; • mengumpulkan product koefisien; • nilai basis menentukan map
- **Definisi & notasi:** Tabel koefisien bilinear adalah keluarga Bij=b(ei, fj) untuk dua basis yang ditentukan. Rumus b(x, y)=Σij xiBijyj memperluas tabel menjadi peta bilinear. Notasi lokal: Bij=b(ei, fj).
- **Rumus & prosedur:** 1) Tetapkan Bij=b(ei, fj), lalu substitusi x=Σi xi ei, y=Σj yj fj agar ekspansi bilinear memberi b(x, y)=Σi, j xi Bij yj; cocokkan ukuran matrix dengan dua basis input. 2) Evaluasi kembali pada x=ei, y=fj untuk memperoleh Bij=b(ei, fj); jika seluruh Bij=0 maka ekspansi identik nol, dan sebaliknya b=0 memaksa setiap koefisien basis nol.
- **Contoh & latihan:** Contoh: Dengan basis standar Q², matriks nilai bilinear B=[[1, 2], [0, 3]] memberi b((2, 1), (1, 4))=30 melalui xᵀBy. Latihan: Cari b((0, 1), (5, 2)) hanya dari empat nilai basis, kemudian ubah B22 menjadi 0 dan hitung perbedaannya.
- **Batas & asumsi:** Basis domain kiri dan kanan harus disebut sebelum tabel B ditafsirkan; x, y adalah vektor kolom.
- **Keterkaitan:** Alat: B29-01A; Pemakai: B29-01E; Orientasi: Penggunaan hasil: Merekonstruksi bentuk bilinear secara unik dari tabel nilainya pada pasangan basis. Selanjutnya, cari b((0, 1), (5, 2)) hanya dari empat nilai basis, kemudian ubah B22 menjadi 0 dan hitung perbedaannya; Catatan: Kesamaan satu nilai b(x, y) tidak menjamin kesamaan seluruh tabel koefisien.

</details>

<details>
<summary><strong>E. Sertifikat kegagalan multilinear</strong></summary>

**Catatan:** Saksi penolakan bergantung field, sedangkan pembuktian linearitas memerlukan semua masukan.

**Brief:**
- **Tujuan:** Pembaca mampu menyajikan satu sertifikat numerik yang sah untuk membantah klaim multilinearitas.
- **Poin bahasan:** • mencari satu slot nonlinear; • memilih input yang melanggar additivity; • menyatakan field
- **Definisi & notasi:** Sertifikat kegagalan bilinearitas ialah pilihan masukan dan skalar yang membuat salah satu residual linearitas tidak nol. Residual r mengukur selisih nilai fungsi dengan nilai yang diwajibkan aksioma. Notasi lokal: r(x, x′; y)=b(x+x′, y)−b(x, y)−b(x′, y).
- **Rumus & prosedur:** 1) Pada Q gunakan b(x, y)=x²y dan bekukan y=1; bandingkan b(1+1, 1)=4 dengan b(1, 1)+b(1, 1)=2 untuk menguji additivity slot pertama pada input terdefinisi. 2) Hitung residual 4−2=2≠0 di Q lalu simpulkan slot pertama bukan linear; satu pelanggaran cukup membantah bilinearitas walaupun b(x, −) linear untuk setiap x tetap.
- **Contoh & latihan:** Contoh: Untuk c(x, y)=x²y di Q, residual penjumlahan slot pertama pada (1, 2; 3) adalah c(3, 3)−c(1, 3)−c(2, 3)=12. Latihan: Uji residual homogenitas c(2x, y)−2c(x, y) pada x=y=1 dan jelaskan mengapa satu kegagalan sudah cukup.
- **Batas & asumsi:** Field Q untuk c(x, y)=x²y; pada F2 fungsi x² sama dengan x sehingga saksi ini tidak dipindahkan langsung.
- **Keterkaitan:** Alat: B29-01A, B29-01B, B29-01D; Pemakai: —; Orientasi: Penggunaan hasil: Menyajikan satu sertifikat numerik yang sah untuk membantah klaim multilinearitas. Selanjutnya, uji residual homogenitas c(2x, y)−2c(x, y) pada x=y=1 dan jelaskan mengapa satu kegagalan sudah cukup; Catatan: Saksi penolakan bergantung field, sedangkan pembuktian linearitas memerlukan semua masukan.

</details>

</details>

<details>
<summary><strong>Bab 2: Dual untuk evaluasi</strong></summary>

**Catatan:** Dual dipakai sebagai alat koefisien tensor, bukan pengulangan kursus dual. Definisi Bab: V*=Homk(V, k); basis ei dan dual εi dengan εi(ej)=δij. Batas Bab: Dimensi hingga untuk identifikasi double dual onto.

<details>
<summary><strong>A. Mengekstrak koordinat</strong></summary>

**Catatan:** Fungsional koordinat bergantung pada basis; vektor yang direkonstruksi tidak berubah bila seluruh data ditransformasikan secara konsisten.

**Brief:**
- **Tujuan:** Pembaca mampu mengekstrak dan merekonstruksi koordinat vektor melalui basis dual serta membuktikan keunikan koefisiennya.
- **Poin bahasan:** • menerapkan εi pada jumlah basis; • memakai delta Kronecker; • memperoleh koefisien tunggal
- **Definisi & notasi:** Fungsional koordinat terhadap suatu basis adalah peta linear yang mengembalikan koefisien satu anggota basis dalam ekspansi unik setiap vektor. Notasi lokal: εi(ej)=δij dan εi(Σj aj ej)=ai.
- **Rumus & prosedur:** 1) Untuk v=Σj aj ej, gunakan linearitas εi agar εi(v)=Σj aj εi(ej)=Σj aj δij; periksa bahwa semua suku kecuali j=i lenyap. 2) Kumpulkan nilai ai=εi(v) pada seluruh indeks lalu bentuk kembali Σi εi(v)ei=v; jika semua evaluasi nol maka seluruh koefisien nol dan v=0.
- **Contoh & latihan:** Contoh: Di Q³ dengan basis standar, v=5e1−7e2+2e3 mempunyai ε2(v)=−7 dan 2ε1(v)+ε3(v)=12. Latihan: Tentukan koordinat w jika ε1(w)=−2, ε2(w)=4, ε3(w)=1, lalu hitung (ε1−3ε3)(w).
- **Batas & asumsi:** V=Q³ untuk angka contoh; secara umum basis e1, …, en pada ruang berdimensi hingga atas satu field k ditetapkan sebelum εi didefinisikan.
- **Keterkaitan:** Alat: —; Pemakai: B29-02B, B29-02C, B29-02D, B29-05A, B29-05B, B29-05C, B29-05D, B29-05E, B29-05F, B29-08A, B29-08B, B29-08C, B29-08D, B29-08E, B29-16A, B29-16B, B29-16C, B29-16D, B29-16E; Orientasi: Evaluasi koordinat menyediakan cara memisahkan vektor yang dipakai dalam bukti injektivitas peta kanonik B29-02C; Catatan: Substitusi v=5e1−7e2+2e3 harus memberi kembali v ketika tiga nilai εi(v) dikalikan anggota basis masing-masing.

</details>

<details>
<summary><strong>B. Evaluasi dua arah</strong></summary>

**Catatan:** Evaluasi V*×V tidak boleh diganti evaluasi V×V sebelum tersedia peta yang mengidentifikasi vektor dengan kovektor.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dua linearitas pasangan evaluasi sambil menjaga tipe vektor, kovektor, dan nilai scalar tetap terpisah.
- **Poin bahasan:** • membentuk ev:V*×V→k; • memeriksa dua linearitas; • membedakan domain dan codomain
- **Definisi & notasi:** Pasangan evaluasi adalah peta bilinear dari ruang dual dan ruang asal yang menerapkan suatu fungsional linear kepada sebuah vektor. Notasi lokal: ev:V*×V→k, ev(φ, v)=φ(v).
- **Rumus & prosedur:** 1) Untuk φ, ψ∈V* dan a, b∈k, hitung ev(aφ+bψ, v)=(aφ+bψ)(v)=aφ(v)+bψ(v), sehingga slot kovektor linear dengan v tetap. 2) Dengan φ tetap, terapkan linearitas φ pada av+bw untuk memperoleh ev(φ, av+bw)=aφ(v)+bφ(w); kedua residual nol membuktikan bilinearitas evaluasi.
- **Contoh & latihan:** Contoh: Di Q², φ=2ε1−ε2 dan v=3e1+5e2 memberi ev(φ, v)=1, sedangkan ev(3φ, v)=3. Latihan: Ambil ψ=ε1+ε2 dan w=e1−e2, lalu periksa linearitas kedua slot pada ev(φ+ψ, v+w).
- **Batas & asumsi:** V=Q² dalam contoh; untuk pembuktian, V adalah ruang vektor atas k dan V*=Hom_k(V, k), tanpa memilih hasil kali dalam.
- **Keterkaitan:** Alat: B29-02A; Pemakai: B29-02C, B29-02D, B29-02E; Orientasi: Pembedaan slot vektor dan kovektor menghindari salah domain saat memasangkan dua exterior powers pada B29-16A; Catatan: Evaluasi langsung (2ε1−ε2)(3e1+5e2)=2·3−5=1 harus sama dengan penjumlahan nilai pada dua suku vektor.

</details>

<details>
<summary><strong>C. Double dual kanonik</strong></summary>

**Catatan:** Definisi J tidak memilih basis; basis dual dipakai sebagai alat pembuktian, bukan sebagai data tambahan definisinya.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan peta evaluasi menuju dual ganda injektif dan mengidentifikasi peran dimensi hingga dalam kesimpulan bijektif.
- **Poin bahasan:** • mengirim v ke evaluasi pada v; • membuktikan injeksi memakai dual basis; • memakai dimensi untuk onto
- **Definisi & notasi:** Peta kanonik menuju dual ganda mengirim setiap vektor menjadi fungsional pada ruang dual yang mengevaluasi kovektor di vektor tersebut. Notasi lokal: J:V→V**, J(v)(φ)=φ(v).
- **Rumus & prosedur:** 1) Verifikasi J(av+bw)(φ)=aφ(v)+bφ(w) bagi setiap φ∈V* sehingga J linear; jika J(v)=0, evaluasi pada setiap εi untuk memperoleh seluruh koordinat v nol. 2) Simpulkan ker J={0}; untuk dim V=n<∞ gunakan dim V**=n dan rank-nullity sehingga rank J=n dan J surjektif, tanpa menggunakan dimensi pada langkah injeksi.
- **Contoh & latihan:** Contoh: Untuk V=Q² dan v=2e1−e2, J(v)(3ε1+4ε2)=2 karena 3·2+4·(−1)=2. Latihan: Hitung J(e1+3e2)(ε1−ε2) lalu tentukan kernel J melalui evaluasi pada ε1 dan ε2.
- **Batas & asumsi:** V berdimensi hingga atas field k untuk kesimpulan J bijektif; contoh numerik memakai Q² dan basis standar beserta basis dualnya.
- **Keterkaitan:** Alat: B29-02A, B29-02B; Pemakai: —; Orientasi: Dual ganda memisahkan identifikasi kanonik V→V** dari pilihan hasil kali dalam yang dibahas pada B29-02E; Catatan: Vektor 2e1−e2 tidak berada di kernel J karena J(2e1−e2)(ε1)=2≠0, walaupun beberapa kovektor lain dapat mengevaluasinya menjadi nol.

</details>

<details>
<summary><strong>D. Transposisi sebagai pullback</strong></summary>

**Catatan:** Transposisi berlaku terhadap dua basis dual yang sesuai; perubahan basis sembarang tidak boleh dicampur dengan transposisi koordinat lama.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung peta dual dari matriks dan membuktikan bahwa dualisasi membalik urutan komposisi.
- **Poin bahasan:** • mendefinisikan f*(ψ)=ψ∘f; • menukar urutan komposisi; • memakai basis dual
- **Definisi & notasi:** Peta dual suatu transformasi linear adalah prapenyusunan kovektor kodomain dengan transformasi itu, sehingga arah domain dan kodomain berbalik. Notasi lokal: f*:W*→V*, f*(ψ)=ψ∘f.
- **Rumus & prosedur:** 1) Untuk f:V→W dan ψ∈W*, hitung f*(ψ)(v)=ψ(f(v)); jika matriks f adalah A, evaluasi pada anggota basis memberi matriks f* sama Aᵀ terhadap basis dual terkait. 2) Untuk g:W→U dan χ∈U*, evaluasi (g∘f)*(χ)(v)=χ(g(f(v)))=f*(g*(χ))(v); equality seluruh evaluasi membuktikan (g∘f)*=f*∘g*.
- **Contoh & latihan:** Contoh: Jika f:Q²→Q² bermatriks [[1, 2], [0, 3]], maka f*(ε2)=3ε2 dan f*(ε1)=ε1+2ε2. Latihan: Hitung f*(2ε1−ε2), kemudian periksa nilainya pada v=e1+e2 dengan evaluasi sesudah f.
- **Batas & asumsi:** V, W, U berdimensi hingga atas field k untuk penyajian matriks; pada contoh seluruh ruang Q² dan matriks memakai koordinat kolom.
- **Keterkaitan:** Alat: B29-02A, B29-02B; Pemakai: B29-16E; Orientasi: Arah berlawanan peta dual menjadi bekal untuk menafsirkan peta terinduksi pada exterior dual di B29-16E; Catatan: Dari f(e1+e2)=3e1+3e2, kovektor 2ε1−ε2 bernilai 3; hasil pullback yang dihitung juga harus bernilai 3 pada e1+e2.

</details>

<details>
<summary><strong>E. Pairing versus inner product</strong></summary>

**Catatan:** Peta menuju dual yang berasal dari bentuk Hermitian bukan pilihan kanonik bebas data, meskipun menjadi bijeksi pada ruang hingga berdimensi.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan dual linear kompleks dari identifikasi melalui bentuk Hermitian dan menunjukkan ketergantungan identifikasi itu pada data tambahan.
- **Poin bahasan:** • membedakan V* dengan V; • tanpa metric tidak ada identifikasi pilihan bebas; • complex dual linear bukan conjugate-linear
- **Definisi & notasi:** Bentuk Hermitian kompleks adalah fungsi dua vektor yang konjugat-linear pada slot pertama, linear pada slot kedua, dan simetris setelah konjugasi. Notasi lokal: h(av, w)=conj(a)h(v, w), sedangkan φ(av)=aφ(v) untuk φ∈V*.
- **Rumus & prosedur:** 1) Pada V=C dengan h(v, w)=conj(v)w, hitung h(iv, w)=−i h(v, w), lalu bandingkan dengan φ(iv)=iφ(v) bagi fungsional linear φ; tanda membedakan dua jenis linearitas. 2) Definisikan R(v)(w)=h(v, w); periksa R(av)=conj(a)R(v), sehingga R:V→V* konjugat-linear dan memakai pilihan h, berbeda dari peta linear kanonik J:V→V**.
- **Contoh & latihan:** Contoh: Dengan h(v, w)=conj(v)w pada C, h(i, 1)=−i tetapi φ(i)=i untuk φ(z)=z, sehingga kedua aturan memberi tanda berlawanan. Latihan: Ganti h dengan h2(v, w)=2conj(v)w dan hitung perubahan kovektor R(1).
- **Batas & asumsi:** V=C pada perhitungan; h positif definit dengan konvensi konjugat-linear pada slot pertama. Identifikasi R memerlukan bentuk h yang dipilih.
- **Keterkaitan:** Alat: B29-02B; Pemakai: —; Orientasi: Perbedaan dual linear dan Hermitian mencegah masuknya konjugasi yang tidak semestinya ketika memakai pasangan exterior dual pada B29-16A; Catatan: Untuk a=i, nilai R(i)(1)=−i harus sesuai conj(i)R(1)(1), bukan iR(1)(1); pergantian h menjadi 2h menggandakan nilai itu.

</details>

</details>

<details>
<summary><strong>Bab 3: Konstruksi tensor melalui quotient</strong></summary>

**Catatan:** Relasi bilinear dipaksakan sebelum memakai simbol tensor. Definisi Bab: F=k^(V×W) free vector space, N span relasi additivity dan scalar balancing; T=F/N. Batas Bab: Free space dapat infinite meskipun hasil tensor finite-dimensional.

<details>
<summary><strong>A. Generator formal</strong></summary>

**Catatan:** Relasi bilinear dipaksakan sebelum memakai simbol tensor.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk vector berhingga Σci[vi, wi] di F dan memeriksa alasannya pada “Generator formal”.
- **Poin bahasan:** • memberi simbol [v, w] independen di F; • membedakan simbol dan pasangan; • mendefinisikan finite support
- **Definisi & notasi:** Notasi lokal: F=k^(V×W); [v, w] generator formal.
- **Rumus & prosedur:** 1) Bentuk vector berhingga Σci[vi, wi] di F. 2) Evaluasi sebuah functional yang bernilai berbeda pada [v+v′, w] dan [v, w]+[v′, w]; equality baru dipaksakan modulo N.
- **Contoh & latihan:** [v+w, u] belum sama [v, u]+[w, u] di F.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-01A; Pemakai: B29-03B, B29-03C, B29-03D, B29-03E; Orientasi: Pemeriksaan Bab pada B29-03E; Catatan: Titik verifikasi Bab: Keempat hasil nol membuktikan τ bilinear / q surjective membuat pure tensors span T.

</details>

<details>
<summary><strong>B. Relasi penjumlahan</strong></summary>

**Catatan:** Relasi bilinear dipaksakan sebelum memakai simbol tensor.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Karena r∈N, projection q memberi q(r)=0” pada “Relasi penjumlahan”.
- **Poin bahasan:** • memasukkan [v+v′, w]−[v, w]−[v′, w] ke N; • melakukan pada slot kedua; • menurunkan additivity quotient
- **Definisi & notasi:** Notasi lokal: r=[v+v′, w]−[v, w]−[v′, w].
- **Rumus & prosedur:** 1) Karena r∈N, projection q memberi q(r)=0. 2) Tulis q([v, w])=v⊗w untuk memperoleh additivity; ulangi relasi slot kedua.
- **Contoh & latihan:** (e1+e2)⊗f1=e1⊗f1+e2⊗f1. Dalam quotient tensor Q×Q, (2⊗3)=6(1⊗1) karena balancing dua kali. Functional ℓ(a⊗b)=ab memberi 6, memastikan class tersebut nonzero. Bandingkan generator formal [2, 3] sebelum quotient.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-01A, B29-03A; Pemakai: B29-03D, B29-03E, B31-16A, B31-16B, B31-16C, B31-16D, B31-16E; Orientasi: Pemeriksaan Bab pada B29-03E; Catatan: Titik verifikasi Bab: Keempat hasil nol membuktikan τ bilinear / q surjective membuat pure tensors span T.

</details>

<details>
<summary><strong>C. Balancing scalar</strong></summary>

**Catatan:** Relasi bilinear dipaksakan sebelum memakai simbol tensor.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Quotient mematikan [av, w]−a[v, w] dan [v, aw]−a[v, w]” pada “Balancing scalar”.
- **Poin bahasan:** • memaksa [av, w]−a[v, w] dan[v, aw]−a[v, w]; • menurunkan av⊗w=v⊗aw; • membedakan scalar dengan tensor
- **Definisi & notasi:** Notasi lokal: a∈k; scalar balancing.
- **Rumus & prosedur:** 1) Quotient mematikan [av, w]−a[v, w] dan [v, aw]−a[v, w]. 2) Samakan kedua image a[v, w] sehingga av⊗w=v⊗aw.
- **Contoh & latihan:** (2e1)⊗ (3f1)=6(e1⊗f1). Dalam quotient tensor Q×Q, (2⊗3)=6(1⊗1) karena balancing dua kali. Functional ℓ(a⊗b)=ab memberi 6, memastikan class tersebut nonzero. Bandingkan generator formal [2, 3] sebelum quotient.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-01A, B29-03A; Pemakai: B29-03D, B29-03E; Orientasi: Pemeriksaan Bab pada B29-03E; Catatan: Titik verifikasi Bab: Keempat hasil nol membuktikan τ bilinear / q surjective membuat pure tensors span T.

</details>

<details>
<summary><strong>D. Peta quotient bilinear</strong></summary>

**Catatan:** Relasi bilinear dipaksakan sebelum memakai simbol tensor.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan q pada empat jenis generator relasi N dan memeriksa alasannya pada “Peta quotient bilinear”.
- **Poin bahasan:** • mendefinisikan τ(v, w)=[v, w]+N; • memeriksa empat relasi; • membuktikan pure tensors span
- **Definisi & notasi:** Notasi lokal: τ(v, w)=q([v, w]).
- **Rumus & prosedur:** 1) Terapkan q pada empat jenis generator relasi N. 2) Keempat hasil nol membuktikan τ bilinear; q surjective membuat pure tensors span T.
- **Contoh & latihan:** 0⊗w=0 meskipun simbol formal [0, w] ada di F.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-01A, B29-03A, B29-03B, B29-03C; Pemakai: B29-03E, B29-04A, B29-04B, B29-04C, B29-04D, B29-04E; Orientasi: Pemeriksaan Bab pada B29-03E; Catatan: Titik verifikasi Bab: Keempat hasil nol membuktikan τ bilinear / q surjective membuat pure tensors span T.

</details>

<details>
<summary><strong>E. Kelas nol versus simbol nol</strong></summary>

**Catatan:** Relasi bilinear dipaksakan sebelum memakai simbol tensor.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Map ε1(v)η1(w) bilinear, maka turun melalui quotient” pada “Kelas nol versus simbol nol”.
- **Poin bahasan:** • mengenali kombinasi relasi dalam kernel; • tidak membatalkan tensor sembarang; • memakai evaluasi linear sebagai saksi nonzero
- **Definisi & notasi:** Notasi lokal: ℓij:T→k, ℓij(v⊗w)=εi(v)ηj(w).
- **Rumus & prosedur:** 1) Map ε1(v)η1(w) bilinear, maka turun melalui quotient. 2) Nilainya pada e1⊗f1 adalah 1, jadi kelas itu bukan nol.
- **Contoh & latihan:** e1⊗f1≠0 akan disaksikan ε1⊗η1. Dalam quotient tensor Q×Q, (2⊗3)=6(1⊗1) karena balancing dua kali. Functional ℓ(a⊗b)=ab memberi 6, memastikan class tersebut nonzero. Bandingkan generator formal [2, 3] sebelum quotient.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-01A, B29-03A, B29-03B, B29-03C, B29-03D; Pemakai: B29-05E; Orientasi: Integrasi hasil dan batas Bab: Konstruksi tensor melalui quotient; Catatan: Titik verifikasi Bab: Keempat hasil nol membuktikan τ bilinear / q surjective membuat pure tensors span T.

</details>

</details>

<details>
<summary><strong>Bab 4: Universal property dan keunikan</strong></summary>

**Catatan:** Isomorfisme unik berarti kompatibel dengan peta universal. Definisi Bab: b bilinear, V⊗W=T, τ:V×W→T; b̃:T→U linear dengan b̃τ=b. Batas Bab: Tidak menyebut setiap isomorfisme antara dua ruang sebagai unik.

<details>
<summary><strong>A. Menurunkan map dari free space</strong></summary>

**Catatan:** Isomorfisme unik berarti kompatibel dengan peta universal.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan B([v, w])=b(v, w); tiap generator N dievaluasi nol karena bilinearitas dan memeriksa alasannya pada “Menurunkan map dari free space”.
- **Poin bahasan:** • memperluas b pada generator; • membuktikan N dalam kernel; • mendapat b̃ pada quotient
- **Definisi & notasi:** Notasi lokal: B:F→U linear extension b.
- **Rumus & prosedur:** 1) Tetapkan B([v, w])=b(v, w); tiap generator N dievaluasi nol karena bilinearitas. 2) Definisikan b̃(qx)=B(x); jika qx=qx′, x−x′∈N menjamin nilainya sama.
- **Contoh & latihan:** Dot product menghasilkan functional T→k. Bilinear b(a, b)=5ab memiliki faktor unik F:Q⊗Q→Q dengan F(1⊗1)=5. Karena 2⊗3=6(1⊗1), F(2⊗3)=30. Verifikasi uniqueness memakai spanning singleton tensor.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-03D; Pemakai: B29-04B, B29-04C, B29-04D, B29-04E; Orientasi: Pemeriksaan Bab pada B29-04E; Catatan: Titik verifikasi Bab: Universal property memberi satu map linear L dengan L(v⊗w)=F(v, w) / jangan mendefinisikannya pada dekomposisi yang belum terbukti bebas.

</details>

<details>
<summary><strong>B. Keunikan faktor</strong></summary>

**Catatan:** Isomorfisme unik berarti kompatibel dengan peta universal.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan t=Σciτ(vi, wi) dan memeriksa alasannya pada “Keunikan faktor”.
- **Poin bahasan:** • memakai pure tensors sebagai spanning set; • dua faktor sepakat pada generator; • menyimpulkan sama di semua T
- **Definisi & notasi:** Notasi lokal: f, g:T→U dengan fτ=gτ.
- **Rumus & prosedur:** 1) Tulis t=Σciτ(vi, wi). 2) Hitung (f−g)t=Σci(fτ−gτ)(vi, wi)=0, sehingga f=g.
- **Contoh & latihan:** Tidak cukup hanya mencocokkan dimensi. Bilinear b(a, b)=5ab memiliki faktor unik F:Q⊗Q→Q dengan F(1⊗1)=5. Karena 2⊗3=6(1⊗1), F(2⊗3)=30. Verifikasi uniqueness memakai spanning singleton tensor.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-03D, B29-04A; Pemakai: B29-04C, B29-04D, B29-04E, B29-05A, B29-05B, B29-05C, B29-05D, B29-05E, B29-05F, B29-18A, B29-18B, B29-18C, B29-18D, B29-18E; Orientasi: Pemeriksaan Bab pada B29-04E; Catatan: Titik verifikasi Bab: Universal property memberi satu map linear L dengan L(v⊗w)=F(v, w) / jangan mendefinisikannya pada dekomposisi yang belum terbukti bebas.

</details>

<details>
<summary><strong>C. Keunikan pasangan universal</strong></summary>

**Catatan:** Komposisi harus bertipe benar: j′j pada T dan jj′ pada T′; uniqueness hanya untuk maps kompatibel dengan universal maps.

**Brief:**
- **Tujuan:** Pembaca mampu memfaktorkan τ′ melalui τ dan τ melalui τ′ untuk memperoleh j, j′ dan memeriksa alasannya pada “Keunikan pasangan universal”.
- **Poin bahasan:** • membangun j:T→T′ dan j′:T′→T; • j′jτ=τ dan jj′τ′=τ′; • uniqueness memberi kedua identitas
- **Definisi & notasi:** Notasi lokal: j:T→T′, j′:T′→T.
- **Rumus & prosedur:** 1) Faktorkan τ′ melalui τ dan τ melalui τ′ untuk memperoleh j, j′. 2) j′jτ=τ dan jj′τ′=τ′; uniqueness faktor masing-masing memberi kedua identitas.
- **Contoh & latihan:** Periksa domain j′j=T→T, bukan T′→T′. Bilinear b(a, b)=5ab memiliki faktor unik F:Q⊗Q→Q dengan F(1⊗1)=5. Karena 2⊗3=6(1⊗1), F(2⊗3)=30. Verifikasi uniqueness memakai spanning singleton tensor.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-03D, B29-04A, B29-04B; Pemakai: B29-04D; Orientasi: Pemeriksaan Bab pada B29-04E; Catatan: Titik verifikasi Bab: Universal property memberi satu map linear L dengan L(v⊗w)=F(v, w) / jangan mendefinisikannya pada dekomposisi yang belum terbukti bebas.

</details>

<details>
<summary><strong>D. Memakai universal property untuk definisi</strong></summary>

**Catatan:** Menentukan nilai simbol belum membuktikan rumus turun ke hasil bagi.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan peta pada tensor melalui universal property dan membuktikan kebebasannya dari presentasi tensor.
- **Poin bahasan:** • memulai dengan bilinear formula; • menyebut codomain; • baru menyatakan linear extension
- **Definisi & notasi:** Universal property tensor mengubah peta bilinear dari V×W menjadi peta linear tunggal pada V⊗W. Formula pada simbol murni sah hanya setelah bilinearitas masukan dipastikan. Notasi lokal: F(v, w)=f(v)⊗g(w).
- **Rumus & prosedur:** 1) Linearitas f, g dan balancing tensor target membuat F bilinear. 2) Universal property memberi satu map linear L dengan L(v⊗w)=F(v, w); jangan mendefinisikannya pada dekomposisi yang belum terbukti bebas.
- **Contoh & latihan:** Contoh: Jika f:Q→Q, f(x)=2x dan g:Q→Q, g(y)=3y, peta tensor yang diturunkan mengirim 1⊗1 ke 6(1⊗1). Latihan: Buktikan bilinearitas (x, y)↦f(x)⊗g(y), lalu hitung citra 4⊗5 melalui faktor linear.
- **Batas & asumsi:** f, g linear atas field Q pada contoh; nilai simbol murni harus kompatibel relasi tensor.
- **Keterkaitan:** Alat: B29-03D, B29-04A, B29-04B, B29-04C; Pemakai: B29-06A, B29-06B, B29-06C, B29-06D, B29-06E; Orientasi: Penggunaan hasil: Mendefinisikan peta pada tensor melalui universal property dan membuktikan kebebasannya dari presentasi tensor. Selanjutnya, buktikan bilinearitas (x, y)↦f(x)⊗g(y), lalu hitung citra 4⊗5 melalui faktor linear; Catatan: Menentukan nilai simbol belum membuktikan rumus turun ke hasil bagi.

</details>

<details>
<summary><strong>E. Membedakan existence dan uniqueness</strong></summary>

**Catatan:** Keunikan suatu faktor yang tidak ada bukan pemenuhan universal property.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan syarat existence dan uniqueness pada objek universal melalui counterexample bertipe benar.
- **Poin bahasan:** • memisahkan pembentukan quotient dan penentuan map; • menguji pasangan palsu; • menjelaskan mengapa T=0 gagal umum
- **Definisi & notasi:** Pasangan universal terdiri dari ruang T dan peta bilinear τ sedemikian sehingga setiap b mempunyai tepat satu faktor linear T→U. Kata tepat satu memuat dua kewajiban, yaitu adanya faktor dan keunikannya. Notasi lokal: τ0:k×k→0.
- **Rumus & prosedur:** 1) Andaikan τ0 universal lalu faktor b(x, y)=xy melalui0. 2) Setiap map0→k bernilai0, berlawanan dengan b(1,1)=1; existence objek universal bukan hanya klaim uniqueness.
- **Contoh & latihan:** Contoh: Objek nol tidak universal bagi b:Q×Q→Q, b(x, y)=xy karena setiap peta linear dari 0 bernilai nol tetapi b(1,1)=1. Latihan: Jelaskan mengapa uniqueness faktor melalui 0 dapat berlaku tanpa existence, dengan memakai b yang sama.
- **Batas & asumsi:** Counterexample atas Q dengan U=Q; universal property harus mencakup semua b dan semua kodomain U.
- **Keterkaitan:** Alat: B29-03D, B29-04A, B29-04B; Pemakai: B29-18A; Orientasi: Penggunaan hasil: Memisahkan syarat existence dan uniqueness pada objek universal melalui counterexample bertipe benar. Selanjutnya, jelaskan mengapa uniqueness faktor melalui 0 dapat berlaku tanpa existence, dengan memakai b yang sama; Catatan: Keunikan suatu faktor yang tidak ada bukan pemenuhan universal property.

</details>

</details>

<details>
<summary><strong>Bab 5: Basis tensor dan dimensi</strong></summary>

**Catatan:** Coordinate functionals membuktikan independence, tidak hanya spanning. Definisi Bab: dim V=m, dim W=n; ei, fj basis, εi, ηj dual. Batas Bab: Formula mn mencakup ruang nol.

<details>
<summary><strong>A. Ekspansi semua tensor</strong></summary>

**Catatan:** Coordinate functionals membuktikan independence, tidak hanya spanning.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Ekspansi slot pertama dan kedua memberi v⊗w=Σij ai bj ei⊗fj” pada “Ekspansi semua tensor”.
- **Poin bahasan:** • mengembangkan v⊗w menjadi Σij ai bj ei⊗fj; • menjumlahkan untuk tensor umum; • memperoleh spanning mn
- **Definisi & notasi:** Notasi lokal: cij=ai bj untuk v=Σai ei, w=Σbj fj.
- **Rumus & prosedur:** 1) Ekspansi slot pertama dan kedua memberi v⊗w=Σij ai bj ei⊗fj. 2) Karena tensor umum jumlah finite pure tensors, pasangan basis ini span seluruh T.
- **Contoh & latihan:** (e1+2e2)⊗ (f1−f2) mempunyai empat suku. Untuk v=e1+2e2, w=3f1−f2, ekspansi ialah 3e1⊗f1−e1⊗f2+6e2⊗f1−2e2⊗f2. Functional ε2⊗η1 mengambil6. Gunakan extraction empat coordinates untuk memeriksa equality tensor.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-04B; Pemakai: B29-05B, B29-05C, B29-05D; Orientasi: Pemeriksaan Bab pada B29-05F; Catatan: Titik verifikasi Bab: Functional φ⊗ψ menilai v⊗w menjadi 1, sehingga tensor itu tidak nol.

</details>

<details>
<summary><strong>B. Functional koefisien</strong></summary>

**Catatan:** Coordinate functionals membuktikan independence, tidak hanya spanning.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Faktor bilinear εi(v)ηj(w) melalui τ” pada “Functional koefisien”.
- **Poin bahasan:** • membentuk bij(v, w)=εi(v)ηj(w); • memfaktor melalui tensor; • membaca satu koefisien
- **Definisi & notasi:** Notasi lokal: ℓij(ea⊗fb)=δiaδjb.
- **Rumus & prosedur:** 1) Faktor bilinear εi(v)ηj(w) melalui τ. 2) Terapkan hasilnya pada Σcab ea⊗fb; semua kecuali cab dengan a=i, b=j gugur.
- **Contoh & latihan:** b̃12(e1⊗f2)=1. Untuk v=e1+2e2, w=3f1−f2, ekspansi ialah 3e1⊗f1−e1⊗f2+6e2⊗f1−2e2⊗f2. Functional ε2⊗η1 mengambil6. Gunakan extraction empat coordinates untuk memeriksa equality tensor.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-04B, B29-05A; Pemakai: B29-05C, B29-05D, B29-05E, B29-05F; Orientasi: Pemeriksaan Bab pada B29-05F; Catatan: Titik verifikasi Bab: Functional φ⊗ψ menilai v⊗w menjadi 1, sehingga tensor itu tidak nol.

</details>

<details>
<summary><strong>C. Independence basis pasangan</strong></summary>

**Catatan:** Coordinate functionals membuktikan independence, tidak hanya spanning.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Aplikasikan ℓab untuk setiap pasangan(a, b)” pada “Independence basis pasangan”.
- **Poin bahasan:** • mengandaikanΣcij ei⊗fj=0; • menerapkan setiap b̃ij; • semua cij nol
- **Definisi & notasi:** Notasi lokal: Σcij ei⊗fj=0.
- **Rumus & prosedur:** 1) Aplikasikan ℓab untuk setiap pasangan(a, b). 2) Diperoleh cab=0 untuk semua pasangan, yang membuktikan independence.
- **Contoh & latihan:** Basis k²⊗k³ mempunyai enam elemen. Untuk v=e1+2e2, w=3f1−f2, ekspansi ialah 3e1⊗f1−e1⊗f2+6e2⊗f1−2e2⊗f2. Functional ε2⊗η1 mengambil6. Gunakan extraction empat coordinates untuk memeriksa equality tensor.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-04B, B29-05A, B29-05B; Pemakai: B29-05D, B29-05E, B29-05F, B29-06A, B29-06B, B29-06C, B29-06D, B29-06E, B29-08A, B29-08B, B29-08C, B29-08D, B29-08E, B29-14A, B29-14B, B29-14C, B29-14D, B29-14E; Orientasi: Pemeriksaan Bab pada B29-05F; Catatan: Titik verifikasi Bab: Functional φ⊗ψ menilai v⊗w menjadi 1, sehingga tensor itu tidak nol.

</details>

<details>
<summary><strong>D. Dimensi dan ruang nol</strong></summary>

**Catatan:** Ruang nol bukan faktor identitas tensor; faktor identitas adalah field k.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung dimensi tensor dari basis pasangan termasuk kasus salah satu ruang nol.
- **Poin bahasan:** • menggabungkan span dan independence; • menghitung mn; • membuktikan V⊗0=0
- **Definisi & notasi:** Basis tensor diperoleh dari seluruh pasangan anggota dua basis melalui ei⊗fj. Jumlah anggota mn memberi dimensi tensor, dengan basis kosong ketika m=0 atau n=0. Notasi lokal: m=dim V, n=dim W.
- **Rumus & prosedur:** 1) Hitung mn anggota basis pasangan yang telah terbukti independent. 2) Jika n=0, semua v⊗0=0 sehingga T=0 dan formula tetap berlaku.
- **Contoh & latihan:** Contoh: Basis tensor Q²⊗Q³ mempunyai enam anggota ei⊗fj dengan 1≤i≤2, 1≤j≤3 sehingga dimensinya 6. Latihan: Tentukan dimensi Q⁰⊗Q³ dan buktikan mengapa semua simbol 0⊗w nol.
- **Batas & asumsi:** Kedua ruang finite-dimensional atas field sama; formula dimensi tidak memakai penjumlahan m+n.
- **Keterkaitan:** Alat: B29-02A, B29-04B, B29-05A, B29-05B, B29-05C; Pemakai: B29-11C; Orientasi: Penggunaan hasil: Menghitung dimensi tensor dari basis pasangan termasuk kasus salah satu ruang nol. Selanjutnya, tentukan dimensi Q⁰⊗Q³ dan buktikan mengapa semua simbol 0⊗w nol; Catatan: Ruang nol bukan faktor identitas tensor, faktor identitas adalah field k.

</details>

<details>
<summary><strong>E. Pure tensor nonzero</strong></summary>

**Catatan:** Coordinate functionals membuktikan independence, tidak hanya spanning.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas v dan w ke basis untuk memilih φ, ψ dan memeriksa alasannya pada “Pure tensor nonzero”.
- **Poin bahasan:** • memilih functional dengan φ(v)=ψ(w)=1 untuk v, w nonzero; • evaluasi tensor memberi 1; • menyimpulkan v⊗w nonzero
- **Definisi & notasi:** Notasi lokal: v, w≠0; φ(v)=ψ(w)=1.
- **Rumus & prosedur:** 1) Perluas v dan w ke basis untuk memilih φ, ψ. 2) Functional φ⊗ψ menilai v⊗w menjadi 1, sehingga tensor itu tidak nol.
- **Contoh & latihan:** Di atas field tidak ada contoh v, w nonzero dengan pure tensor nol.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-03E, B29-04B, B29-05B, B29-05C; Pemakai: B29-05F; Orientasi: Pemeriksaan Bab pada B29-05F; Catatan: Titik verifikasi Bab: Functional φ⊗ψ menilai v⊗w menjadi 1, sehingga tensor itu tidak nol.

</details>

<details>
<summary><strong>F. Pure tensor berskala</strong></summary>

**Catatan:** Menyamakan tensors tidak sama dengan menyamakan kedua faktor secara terpisah.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan ketidakunikan pasangan faktor suatu tensor murni nonzero melalui penskalaan.
- **Poin bahasan:** • membandingkan v⊗w=v′⊗w′ nonzero lewat functional; • membuktikan v′=av, w′=a⁻¹w; • membedakan penjumlahan
- **Definisi & notasi:** Tensor murni adalah elemen yang dapat ditulis v⊗w dengan satu pasangan faktor. Pada tensor murni nonzero, persamaan v⊗w=v′⊗w′ memaksa v′=av, w′=a⁻¹w untuk a≠0. Notasi lokal: v⊗w=v′⊗w′≠0.
- **Rumus & prosedur:** 1) Pilih ψ(w)=1; contraction memberi v=ψ(w′)v′ sehingga v′=av dengan a≠0. 2) Pilih φ(v)=1 lalu contraction kedua memberi w=aw′, jadi w′=a⁻¹w.
- **Contoh & latihan:** Contoh: Di Q²⊗Q², (3e1)⊗ (2f1)=6e1⊗f1=e1⊗ (6f1), sehingga tiga pilihan faktor menyatakan tensor yang sama. Latihan: Buktikan dua pasangan faktor nonzero untuk tensor murni yang sama harus berbeda oleh skalar nonzero yang saling invers.
- **Batas & asumsi:** Semua faktor nonzero dalam pembuktian penskalaan; kasus tensor nol mempunyai kebebasan yang lebih besar.
- **Keterkaitan:** Alat: B29-02A, B29-04B, B29-05B, B29-05C, B29-05E; Pemakai: B29-17A; Orientasi: Penggunaan hasil: Menentukan ketidakunikan pasangan faktor suatu tensor murni nonzero melalui penskalaan. Selanjutnya, buktikan dua pasangan faktor nonzero untuk tensor murni yang sama harus berbeda oleh skalar nonzero yang saling invers; Catatan: Menyamakan tensors tidak sama dengan menyamakan kedua faktor secara terpisah.

</details>

</details>

<details>
<summary><strong>Bab 6: Functorialitas tensor</strong></summary>

**Catatan:** Produk dua map memiliki matrix Kronecker setelah basis ditetapkan. Definisi Bab: f:V→V′, g:W→W′; (f⊗g)(v⊗w)=f(v)⊗g(w). Batas Bab: Basis pasangan diurutkan lexicographic sebelum menulis matrix.

<details>
<summary><strong>A. Existence map tensor</strong></summary>

**Catatan:** Produk dua map memiliki matrix Kronecker setelah basis ditetapkan.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa F(v, w)=f(v)⊗g(w) bilinear dan memeriksa alasannya pada “Existence map tensor”.
- **Poin bahasan:** • memeriksa bilinear formula target; • memakai universal property; • membuktikan uniqueness
- **Definisi & notasi:** Notasi lokal: f:V→V′, g:W→W′.
- **Rumus & prosedur:** 1) Periksa F(v, w)=f(v)⊗g(w) bilinear. 2) Faktor F melalui τ; faktor unik itulah f⊗g, dengan domain T dan target V′⊗W′.
- **Contoh & latihan:** Projection k²→k memberi map k²⊗W→W. Ambil f=diag(1, 0) pada Q² dan W=Q². Matrix f⊗idW ialah diag(1, 1, 0, 0), sehingga kernel span(e2⊗f1, e2⊗f2). Cocokkan dengan ker(f)⊗W dimension2.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04D, B29-05C; Pemakai: B29-06B, B29-06C, B29-06D, B29-06E; Orientasi: Pemeriksaan Bab pada B29-06E; Catatan: Titik verifikasi Bab: Hitung (s⊗t)(f⊗g)=id / map yang mempunyai left inverse injective.

</details>

<details>
<summary><strong>B. Identitas dan komposisi</strong></summary>

**Catatan:** Produk dua map memiliki matrix Kronecker setelah basis ditetapkan.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi kedua sisi pada v⊗w: f′f(v)⊗g′g(w) dan memeriksa alasannya pada “Identitas dan komposisi”.
- **Poin bahasan:** • menghitung pada pure tensors; • memperoleh (f′f)⊗ (g′g)=(f′⊗g′)(f⊗g); • memperluas secara linear
- **Definisi & notasi:** Notasi lokal: f′f dan g′g komposisi linear.
- **Rumus & prosedur:** 1) Evaluasi kedua sisi pada v⊗w: f′f(v)⊗g′g(w). 2) Pure tensors span, maka equality pada generator memberi equality maps dan kasus identity.
- **Contoh & latihan:** idV⊗idW=idT. Ambil f=diag(1, 0) pada Q² dan W=Q². Matrix f⊗idW ialah diag(1, 1, 0, 0), sehingga kernel span(e2⊗f1, e2⊗f2). Cocokkan dengan ker(f)⊗W dimension2.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04D, B29-05C, B29-06A; Pemakai: B29-06D, B29-06E, B29-07A, B29-07B, B29-07C, B29-07D, B29-07E, B29-15A, B29-15B, B29-15C, B29-15D, B29-15E; Orientasi: Pemeriksaan Bab pada B29-06E; Catatan: Titik verifikasi Bab: Hitung (s⊗t)(f⊗g)=id / map yang mempunyai left inverse injective.

</details>

<details>
<summary><strong>C. Matrix Kronecker</strong></summary>

**Catatan:** Produk dua map memiliki matrix Kronecker setelah basis ditetapkan.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Ekspansi f(ei)⊗g(fj)=Σkl Aki Blj e′k⊗f′l” pada “Matrix Kronecker”.
- **Poin bahasan:** • menghitung image ei⊗fj; • membaca coefficient Aki Blj; • menulis block matrix
- **Definisi & notasi:** Notasi lokal: Aki dan Blj entries map; basis ei⊗fj.
- **Rumus & prosedur:** 1) Ekspansi f(ei)⊗g(fj)=Σkl Aki Blj e′k⊗f′l. 2) Letakkan coefficient pada row(k, l), column(i, j) menurut urutan yang ditetapkan.
- **Contoh & latihan:** diag(2, 3)⊗[[1, 1], [0, 1]] mempunyai dua block 2B, 3B.
- **Batas & asumsi:** Matrix Kronecker memerlukan urutan basis pasangan yang sama di domain dan codomain.
- **Keterkaitan:** Alat: B29-04D, B29-05C, B29-06A; Pemakai: B31-05A; Orientasi: Pemeriksaan Bab pada B29-06E; Catatan: Titik verifikasi Bab: Hitung (s⊗t)(f⊗g)=id / map yang mempunyai left inverse injective.

</details>

<details>
<summary><strong>D. Tensor injeksi atas field</strong></summary>

**Catatan:** Produk dua map memiliki matrix Kronecker setelah basis ditetapkan.

**Brief:**
- **Tujuan:** Pembaca mampu memperluas basis image f, g untuk memperoleh s, t dan memeriksa alasannya pada “Tensor injeksi atas field”.
- **Poin bahasan:** • memperluas basis image; • memilih left inverses; • menensor left inverses untuk injeksi
- **Definisi & notasi:** Notasi lokal: sf=idV, tg=idW untuk left inverses.
- **Rumus & prosedur:** 1) Perluas basis image f, g untuk memperoleh s, t. 2) Hitung (s⊗t)(f⊗g)=id; map yang mempunyai left inverse injective.
- **Contoh & latihan:** Tidak menggeneralisasi ke tensor arbitrary modules Buku26.
- **Batas & asumsi:** f, g injective linear atas field; tensor modules arbitrary tidak dijamin menjaga injeksi.
- **Keterkaitan:** Alat: B29-04D, B29-05C, B29-06A, B29-06B; Pemakai: B29-06E; Orientasi: Pemeriksaan Bab pada B29-06E; Catatan: Titik verifikasi Bab: Hitung (s⊗t)(f⊗g)=id / map yang mempunyai left inverse injective.

</details>

<details>
<summary><strong>E. Kernel tensor satu map</strong></summary>

**Catatan:** Produk dua map memiliki matrix Kronecker setelah basis ditetapkan.

**Brief:**
- **Tujuan:** Pembaca mampu memilih basis K dan C; pada C map f injective, sehingga f|C⊗idW injective lewat left inverse dan memeriksa alasannya pada “Kernel tensor satu map”.
- **Poin bahasan:** • memilih basis kernel dan complement; • memakai tensor basis; • memperoleh ker(f⊗idW)=ker f⊗W
- **Definisi & notasi:** Notasi lokal: K=ker f; V=K⊕C; idW identitas W.
- **Rumus & prosedur:** 1) Pilih basis K dan C; pada C map f injective, sehingga f|C⊗idW injective lewat left inverse. 2) Dalam T=(K⊗W)⊕(C⊗W), kernel tepat summand K⊗W.
- **Contoh & latihan:** Jika rank f=1, dim W=3 maka rank(f⊗id)=3.
- **Batas & asumsi:** k field; V, W finite-dimensional; kesimpulan kernel bukan syarat urutan basis lexicographic.
- **Keterkaitan:** Alat: B29-04D, B29-05C, B29-06A, B29-06B, B29-06D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Functorialitas tensor; Catatan: Titik verifikasi Bab: Hitung (s⊗t)(f⊗g)=id / map yang mempunyai left inverse injective.

</details>

</details>

<details>
<summary><strong>Bab 7: Asosiasi, flip dan direct sum</strong></summary>

**Catatan:** Isomorfisme kanonik ditentukan formula, bukan equality literal ruang. Definisi Bab: α:(V⊗W)⊗U→V⊗ (W⊗U), s(v⊗w)=w⊗v. Batas Bab: Semua peta dibuktikan linear memakai universal property.

<details>
<summary><strong>A. Reassociation</strong></summary>

**Catatan:** Isomorfisme kanonik ditentukan formula, bukan equality literal ruang.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Trilinear assignment memberi map dua parenthesizations” pada “Reassociation”.
- **Poin bahasan:** • mengirim (v⊗w)⊗u ke v⊗ (w⊗u); • membangun map balik; • memeriksa generator triple
- **Definisi & notasi:** Notasi lokal: α((v⊗w)⊗u)=v⊗ (w⊗u).
- **Rumus & prosedur:** 1) Definisikan α((u⊗v)⊗w)=u⊗ (v⊗w) dengan memeriksa linearitas pada ketiga masukan, sehingga aturan tersebut turun melalui kedua hasil bagi tensor. 2) Bangun β(u⊗ (v⊗w))=(u⊗v)⊗w dengan pemeriksaan yang sama; komposisi βα dan αβ mempertahankan setiap tensor murni, lalu linearitas memberi identitas seluruh ruang.
- **Contoh & latihan:** Dimensi dua sisi mnr. Pada (Q⊕Q)⊗Q², vector ((2, 3)⊗ (4, 5)) dipetakan ke ((8, 10), (12, 15)). Inverse memasukkan dua components dan menjumlah. Periksa flip dua kali pada tensor yang sama menghasilkan tensor asal.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-06B; Pemakai: B29-07B, B29-07C, B29-07D, B29-07E, B29-10A, B29-10B, B29-10C, B29-10D, B29-10E; Orientasi: Pemeriksaan Bab pada B29-07E; Catatan: Titik verifikasi Bab: Jumlah map dari inclusions memberi inverse, diperiksa pada masing-masing summand generators.

</details>

<details>
<summary><strong>B. Flip involution</strong></summary>

**Catatan:** Isomorfisme kanonik ditentukan formula, bukan equality literal ruang.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Bilinear (v, w)↦w⊗v memberi s” pada “Flip involution”.
- **Poin bahasan:** • membangun s lewat bilinear interchange; • membuktikan s²=id; • membedakan flip dengan tanda exterior
- **Definisi & notasi:** Notasi lokal: s:V⊗W→W⊗V.
- **Rumus & prosedur:** 1) Bilinear (v, w)↦w⊗v memberi s. 2) Map balik s′ memenuhi s′s(v⊗w)=v⊗w; tidak menyimpulkan v⊗w=w⊗v dalam satu ruang.
- **Contoh & latihan:** e1⊗e2 tidak sama e2⊗e1 umumnya. Pada (Q⊕Q)⊗Q², vector ((2, 3)⊗ (4, 5)) dipetakan ke ((8, 10), (12, 15)). Inverse memasukkan dua components dan menjumlah. Periksa flip dua kali pada tensor yang sama menghasilkan tensor asal.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-06B, B29-07A; Pemakai: B29-07E; Orientasi: Pemeriksaan Bab pada B29-07E; Catatan: Titik verifikasi Bab: Jumlah map dari inclusions memberi inverse, diperiksa pada masing-masing summand generators.

</details>

<details>
<summary><strong>C. Unit field</strong></summary>

**Catatan:** Isomorfisme kanonik ditentukan formula, bukan equality literal ruang.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “μ(a⊗v)=av well-defined dari bilinear multiplication” pada “Unit field”.
- **Poin bahasan:** • memetakan a⊗v ke av; • memberi invers v↦1⊗v; • memakai balancing
- **Definisi & notasi:** Notasi lokal: μ:k⊗V→V; ν(v)=1⊗v.
- **Rumus & prosedur:** 1) μ(a⊗v)=av well-defined dari bilinear multiplication. 2) μν(v)=v dan νμ(a⊗v)=1⊗av=a⊗v oleh balancing.
- **Contoh & latihan:** k⊗V≅V secara kanonik. Pada (Q⊕Q)⊗Q², vector ((2, 3)⊗ (4, 5)) dipetakan ke ((8, 10), (12, 15)). Inverse memasukkan dua components dan menjumlah. Periksa flip dua kali pada tensor yang sama menghasilkan tensor asal.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-06B, B29-07A; Pemakai: B29-07D, B29-07E; Orientasi: Pemeriksaan Bab pada B29-07E; Catatan: Titik verifikasi Bab: Jumlah map dari inclusions memberi inverse, diperiksa pada masing-masing summand generators.

</details>

<details>
<summary><strong>D. Distributivitas direct sum</strong></summary>

**Catatan:** Kesamaan dimensi kedua ruang tidak menentukan isomorfisme kanonik yang dimaksud.

**Brief:**
- **Tujuan:** Pembaca mampu mengonstruksi isomorfisme tensor dengan jumlah langsung serta invers eksplisitnya.
- **Poin bahasan:** • memetakan (v, w)⊗u ke (v⊗u, w⊗u); • menyusun invers dari inclusions; • cek compositions
- **Definisi & notasi:** Distributivitas tensor adalah isomorfisme (V⊕W)⊗U→(V⊗U)⊕(W⊗U) yang mengirim (v, w)⊗u ke (v⊗u, w⊗u). Invers menjumlah citra dua penyisipan. Notasi lokal: D:(V⊕W)⊗U→(V⊗U)⊕(W⊗U).
- **Rumus & prosedur:** 1) Tetapkan D((v, w)⊗u)=(v⊗u, w⊗u). 2) Jumlah map dari inclusions memberi inverse, diperiksa pada masing-masing summand generators.
- **Contoh & latihan:** Contoh: Peta distributivitas mengirim ((2, 3)⊗4) pada (Q⊕Q)⊗Q ke pasangan (8, 12) di Q⊗Q⊕Q⊗Q. Latihan: Tulis inverse menggunakan dua penyisipan jumlah langsung dan periksa kedua komposisi pada simbol murni.
- **Batas & asumsi:** V, W, U atas field tetap; equality ruang tidak literal karena carrier dua konstruksi berbeda.
- **Keterkaitan:** Alat: B29-06B, B29-07A, B29-07C; Pemakai: B29-07E; Orientasi: Penggunaan hasil: Mengonstruksi isomorfisme tensor dengan jumlah langsung serta invers eksplisitnya. Selanjutnya, tulis inverse menggunakan dua penyisipan jumlah langsung dan periksa kedua komposisi pada simbol murni; Catatan: Kesamaan dimensi kedua ruang tidak menentukan isomorfisme kanonik yang dimaksud.

</details>

<details>
<summary><strong>E. Coherence terukur</strong></summary>

**Catatan:** Menghapus tanda kurung pada notasi tidak menggantikan pemeriksaan equality dua komposisi.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi coherence reassociation empat faktor dengan membandingkan dua peta linear bertipe sama.
- **Poin bahasan:** • membandingkan dua reassociation empat faktor; • keduanya sama pada pure tensors; • memakai spanning
- **Definisi & notasi:** Coherence menyatakan komposisi peta reassociation yang mempunyai domain dan kodomain sama menghasilkan peta linear sama. Pemeriksaan dilakukan pada tensors murni yang merentang domain. Notasi lokal: A, B dua map reassociation empat faktor.
- **Rumus & prosedur:** 1) Ambil generator ((v⊗w)⊗u)⊗z dan telusuri kedua lintasan. 2) Keduanya memberi v⊗ (w⊗ (u⊗z)); spanning membuktikan A=B.
- **Contoh & latihan:** Contoh: Dua urutan reassociation pada (((e⊗f)⊗g)⊗h) sama-sama memberi e⊗ (f⊗ (g⊗h)), sehingga persamaan berlaku pada pembangkit murni. Latihan: Tuliskan dua komposisi dari empat faktor dan jelaskan mengapa equality pada pembangkit memperluas ke seluruh ruang.
- **Batas & asumsi:** Empat ruang dan seluruh tanda kurung ditetapkan; hanya komposisi dengan domain-kodomain cocok yang dibandingkan.
- **Keterkaitan:** Alat: B29-06B, B29-07A, B29-07B, B29-07C, B29-07D; Pemakai: —; Orientasi: Penggunaan hasil: Memverifikasi coherence reassociation empat faktor dengan membandingkan dua peta linear bertipe sama. Selanjutnya, tuliskan dua komposisi dari empat faktor dan jelaskan mengapa equality pada pembangkit memperluas ke seluruh ruang; Catatan: Menghapus tanda kurung pada notasi tidak menggantikan pemeriksaan equality dua komposisi.

</details>

</details>

<details>
<summary><strong>Bab 8: Tensor sebagai ruang peta</strong></summary>

**Catatan:** Dual pada faktor pertama diperlukan dalam identifikasi dengan Hom. Definisi Bab: Φ:V*⊗W→Hom(V, W), Φ(φ⊗w)(v)=φ(v)w. Batas Bab: V finite-dimensional; tanpa itu image hanya finite-rank maps.

<details>
<summary><strong>A. Definisi kontraksi ke Hom</strong></summary>

**Catatan:** Dual pada faktor pertama diperlukan dalam identifikasi dengan Hom.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Formula linear terpisah dalam φ, w memberi Φ” pada “Definisi kontraksi ke Hom”.
- **Poin bahasan:** • memeriksa bilinear pasangan(φ, w); • mendapat Φ linear; • menulis domain evaluasi
- **Definisi & notasi:** Notasi lokal: Φ(φ⊗w)(v)=φ(v)w.
- **Rumus & prosedur:** 1) Formula linear terpisah dalam φ, w memberi Φ. 2) Untuk tensor Σφi⊗wi, operator yang diperoleh v↦Σφi(v)wi; columns-nya didapat dengan v=ej.
- **Contoh & latihan:** ε1⊗ (1, 2)+ε2⊗ (3, 4) memberi [[1, 3], [2, 4]].
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-05C; Pemakai: B29-08B, B29-08C, B29-08D, B29-08E; Orientasi: Pemeriksaan Bab pada B29-08E; Catatan: Titik verifikasi Bab: Jumlah diagonal ini tr A, sehingga contraction basis-independent.

</details>

<details>
<summary><strong>B. Invers lewat dual basis</strong></summary>

**Catatan:** Dual pada faktor pertama diperlukan dalam identifikasi dengan Hom.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “ΦΨ(A)(v)=Σi εi(v)A(ei)=A(v)” pada “Invers lewat dual basis”.
- **Poin bahasan:** • mengirim A ke Σi εi⊗A(ei); • menghitung Φ balik; • membuktikan dua compositions
- **Definisi & notasi:** Notasi lokal: Ψ(A)=Σi εi⊗A(ei).
- **Rumus & prosedur:** 1) ΦΨ(A)(v)=Σi εi(v)A(ei)=A(v). 2) ΨΦ(φ⊗w)=Σi φ(ei)εi⊗w=φ⊗w, sehingga maps inverse.
- **Contoh & latihan:** Identitas V bersesuaianΣi εi⊗ei. Tensor ε1⊗ (2f1+f2)+ε2⊗3f2 memberi matrix [[2, 0], [1, 3]] dari Q² ke Q². Inverse memakai columns map. Untuk W=V, trace contraction bernilai2+3=5.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-05C, B29-08A; Pemakai: B29-08C, B29-08D, B29-08E, B29-09A, B29-09B, B29-09C, B29-09D, B29-09E, B29-17A, B29-17B, B29-17C, B29-17D, B29-17E, B30-16A, B30-16B, B30-16C, B30-16D, B30-16E, B31-05A, B31-05B, B31-05C, B31-05D, B31-05E; Orientasi: Pemeriksaan Bab pada B29-08E; Catatan: Titik verifikasi Bab: Jumlah diagonal ini tr A, sehingga contraction basis-independent.

</details>

<details>
<summary><strong>C. Rank satu dan pure</strong></summary>

**Catatan:** Dual pada faktor pertama diperlukan dalam identifikasi dengan Hom.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Image Rφ, w berada kw, jadi rank≤1” pada “Rank satu dan pure”.
- **Poin bahasan:** • menghitung image functional tunggal; • memperoleh rank≤1; • memperlihatkan rank satu nonzero pure
- **Definisi & notasi:** Notasi lokal: Rφ, w:v↦φ(v)w.
- **Rumus & prosedur:** 1) Image Rφ, w berada kw, jadi rank≤1. 2) Jika φ, w nonzero, pilih φ(v)=1 dan image memuat w, maka rank=1; I2 rank2 bukan pure.
- **Contoh & latihan:** Matrix I2 rank2 bukan pure tensor. Tensor ε1⊗ (2f1+f2)+ε2⊗3f2 memberi matrix [[2, 0], [1, 3]] dari Q² ke Q². Inverse memakai columns map. Untuk W=V, trace contraction bernilai2+3=5.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-05C, B29-08A, B29-08B; Pemakai: B29-08E; Orientasi: Pemeriksaan Bab pada B29-08E; Catatan: Titik verifikasi Bab: Jumlah diagonal ini tr A, sehingga contraction basis-independent.

</details>

<details>
<summary><strong>D. Trace sebagai kontraksi</strong></summary>

**Catatan:** Dual pada faktor pertama diperlukan dalam identifikasi dengan Hom.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Pada tensor Ψ(A)=Σi εi⊗Aei, hitungan CΨ(A)=Σi εi(Aei)” pada “Trace sebagai kontraksi”.
- **Poin bahasan:** • mendefinisikan φ⊗v↦φ(v); • menunjukkan hasil trace endomorphism; • membuktikan basis-independent
- **Definisi & notasi:** Notasi lokal: C:V*⊗V→k, C(φ⊗v)=φ(v).
- **Rumus & prosedur:** 1) Pada tensor Ψ(A)=Σi εi⊗Aei, hitungan CΨ(A)=Σi εi(Aei). 2) Jumlah diagonal ini tr A, sehingga contraction basis-independent.
- **Contoh & latihan:** Tensor identitas berkontraksi menjadi dim V dalam k.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-05C, B29-08A, B29-08B; Pemakai: B31-09D; Orientasi: Pemeriksaan Bab pada B29-08E; Catatan: Titik verifikasi Bab: Jumlah diagonal ini tr A, sehingga contraction basis-independent.

</details>

<details>
<summary><strong>E. Batas infinite dimension</strong></summary>

**Catatan:** Dual pada faktor pertama diperlukan dalam identifikasi dengan Hom.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Image ΦT berada span(w1, …, wr), yang finite-dimensional” pada “Batas infinite dimension”.
- **Poin bahasan:** • setiap jumlah finite φi⊗wi punya image finite-dimensional; • identity infinite rank tidak tercapai; • membatasi claim onto
- **Definisi & notasi:** Notasi lokal: T=Σi=1..r φi⊗wi pada ruang tak hingga.
- **Rumus & prosedur:** 1) Image ΦT berada span(w1, …, wr), yang finite-dimensional. 2) Identity V mempunyai image V tak hingga, maka tidak di image Φ.
- **Contoh & latihan:** Ini counterexample, bukan kursus topological tensor. Tensor ε1⊗ (2f1+f2)+ε2⊗3f2 memberi matrix [[2, 0], [1, 3]] dari Q² ke Q². Inverse memakai columns map. Untuk W=V, trace contraction bernilai2+3=5.
- **Batas & asumsi:** V infinite-dimensional; hanya finite-rank operators berada pada image tensor-Hom biasa.
- **Keterkaitan:** Alat: B29-02A, B29-05C, B29-08A, B29-08B, B29-08C; Pemakai: B31-05C; Orientasi: Integrasi hasil dan batas Bab: Tensor sebagai ruang peta; Catatan: Titik verifikasi Bab: Jumlah diagonal ini tr A, sehingga contraction basis-independent.

</details>

</details>

<details>
<summary><strong>Bab 9: Bentuk bilinear dan perubahan basis</strong></summary>

**Catatan:** Bentuk adalah covariant tensor, bukan endomorphism tanpa identifikasi tambahan. Definisi Bab: b:V×V→k; B=(b(ei, ej)); V*⊗V*≅Bil(V×V, k). Batas Bab: Kongruensi matrix bukan similarity umum.

<details>
<summary><strong>A. Bilinear form sebagai tensor dual</strong></summary>

**Catatan:** Bentuk adalah covariant tensor, bukan endomorphism tanpa identifikasi tambahan.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan tensor β=ΣBij εi⊗εj dan memeriksa alasannya pada “Bilinear form sebagai tensor dual”.
- **Poin bahasan:** • mengembangkan b=ΣBij εi⊗εj; • memeriksa evaluasi; • membedakan b dari vector tensor
- **Definisi & notasi:** Notasi lokal: Bij=b(ei, ej); εi dual basis.
- **Rumus & prosedur:** 1) Definisikan tensor β=ΣBij εi⊗εj. 2) Evaluasi β(x, y)=ΣBij xi yj=b(x, y), memakai ekspansi basis dua slot.
- **Contoh & latihan:** b(x, y)=2x1y2−x2y1. B=diag(1, 2), P=[[1, 1], [0, 1]] memberi PᵀBP=[[1, 1], [1, 3]]. Hitung radical dengan solving Bx=0, yang hanya zero. Bandingkan determinant kongruensi det(P)²det(B)=2.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-08B; Pemakai: B29-09B, B29-09C, B29-09D, B29-09E; Orientasi: Pemeriksaan Bab pada B29-09E; Catatan: Titik verifikasi Bab: Alternating diuji dengan Bii=0 dan Bij+Bji=0 / pada F2, I2 memenuhi symmetry tetapi b(e1, e1)=1.

</details>

<details>
<summary><strong>B. Transformasi dua slot</strong></summary>

**Catatan:** Bentuk adalah covariant tensor, bukan endomorphism tanpa identifikasi tambahan.

**Brief:**
- **Tujuan:** Pembaca mampu mensubstitusikan xlama=Pxbaru dan ylama=Pybaru dalam xᵀBy dan memeriksa alasannya pada “Transformasi dua slot”.
- **Poin bahasan:** • mengganti basis dengan matrix P; • menghitung xold=Pxnew; • memperoleh Bnew=PᵀBP
- **Definisi & notasi:** Notasi lokal: P columns basis baru dalam basis lama.
- **Rumus & prosedur:** 1) Substitusi xlama=Pxbaru dan ylama=Pybaru dalam xᵀBy. 2) Koefisien baru xbaruᵀ(PᵀBP)ybaru, bukan P⁻¹BP.
- **Contoh & latihan:** Ambil B=I2, P=[[1, 1], [0, 1]] memberi [[1, 1], [1, 2]].
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-08B, B29-09A; Pemakai: B29-09C, B29-09D; Orientasi: Pemeriksaan Bab pada B29-09E; Catatan: Titik verifikasi Bab: Alternating diuji dengan Bii=0 dan Bij+Bji=0 / pada F2, I2 memenuhi symmetry tetapi b(e1, e1)=1.

</details>

<details>
<summary><strong>C. Radical kiri dan kanan</strong></summary>

**Catatan:** Bentuk adalah covariant tensor, bukan endomorphism tanpa identifikasi tambahan.

**Brief:**
- **Tujuan:** Pembaca mampu menyelesaikan dua sistem linear masing-masing transpose dan ordinary B dan memeriksa alasannya pada “Radical kiri dan kanan”.
- **Poin bahasan:** • mendefinisikan kernel maps ke dual; • menghitung dua nullspaces; • menyebut nondegenerate iff invertible
- **Definisi & notasi:** Notasi lokal: RadL={x:xᵀB=0}, RadR={y:By=0}.
- **Rumus & prosedur:** 1) Selesaikan dua sistem linear masing-masing transpose dan ordinary B. 2) Untuk B=[[0, 1], [0, 0]], diperoleh x1=0, y2=0 sehingga radicals berbeda.
- **Contoh & latihan:** B=[[0, 1], [0, 0]] punya radical kiri span e2, kanan span e1.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-08B, B29-09A, B29-09B; Pemakai: —; Orientasi: Pemeriksaan Bab pada B29-09E; Catatan: Titik verifikasi Bab: Alternating diuji dengan Bii=0 dan Bij+Bji=0 / pada F2, I2 memenuhi symmetry tetapi b(e1, e1)=1.

</details>

<details>
<summary><strong>D. Symmetric versus alternating</strong></summary>

**Catatan:** Bentuk adalah covariant tensor, bukan endomorphism tanpa identifikasi tambahan.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Symmetry diuji dengan Bᵀ=B” pada “Symmetric versus alternating”.
- **Poin bahasan:** • menguji Bᵀ=B dan b(v, v)=0; • memeriksa diagonal dan tanda; • menangani char2 terpisah
- **Definisi & notasi:** Notasi lokal: Bᵀ dan b(v, v).
- **Rumus & prosedur:** 1) Symmetry diuji dengan Bᵀ=B. 2) Alternating diuji dengan Bii=0 dan Bij+Bji=0; pada F2, I2 memenuhi symmetry tetapi b(e1, e1)=1.
- **Contoh & latihan:** Di F2 matrix I2 symmetric tetapi tidak alternating.
- **Batas & asumsi:** Alternating harus diuji termasuk diagonal; skew saja cukup hanya ketika2 invertible.
- **Keterkaitan:** Alat: B29-08B, B29-09A, B29-09B; Pemakai: B29-09E; Orientasi: Pemeriksaan Bab pada B29-09E; Catatan: Titik verifikasi Bab: Alternating diuji dengan Bii=0 dan Bij+Bji=0 / pada F2, I2 memenuhi symmetry tetapi b(e1, e1)=1.

</details>

<details>
<summary><strong>E. Transposisi bentuk</strong></summary>

**Catatan:** Bentuk adalah covariant tensor, bukan endomorphism tanpa identifikasi tambahan.

**Brief:**
- **Tujuan:** Pembaca mampu membentuk b+=(b+bᵗ)/2, b−=(b−bᵗ)/2 dan memeriksa alasannya pada “Transposisi bentuk”.
- **Poin bahasan:** • mengirim b ke bᵗ(x, y)=b(y, x); • mengidentifikasi flip dua dual factors; • memisahkan dua eigenspaces bila 2 invertible
- **Definisi & notasi:** Notasi lokal: bᵗ(x, y)=b(y, x).
- **Rumus & prosedur:** 1) Bentuk b+=(b+bᵗ)/2, b−=(b−bᵗ)/2. 2) Periksa b+ᵗ=b+, b−ᵗ=−b− dan b=b++b−.
- **Contoh & latihan:** b=(b+bᵗ)/2+(b−bᵗ)/2 atas Q. B=diag(1, 2), P=[[1, 1], [0, 1]] memberi PᵀBP=[[1, 1], [1, 3]]. Hitung radical dengan solving Bx=0, yang hanya zero. Bandingkan determinant kongruensi det(P)²det(B)=2.
- **Batas & asumsi:** 2 invertible dalam k; formula pembagian tidak digunakan di char2.
- **Keterkaitan:** Alat: B29-08B, B29-09A, B29-09D; Pemakai: B29-12D; Orientasi: Integrasi hasil dan batas Bab: Bentuk bilinear dan perubahan basis; Catatan: Titik verifikasi Bab: Alternating diuji dengan Bii=0 dan Bij+Bji=0 / pada F2, I2 memenuhi symmetry tetapi b(e1, e1)=1.

</details>

</details>

<details>
<summary><strong>Bab 10: Tensor algebra bergradasi</strong></summary>

**Catatan:** Concatenation memperluas map linear menjadi homomorfisme algebra. Definisi Bab: T(V)=⊕r≥0 V⊗r, V⊗0=k; multiplication concatenation. Batas Bab: Direct sum berarti finite support; bukan tensor completion.

<details>
<summary><strong>A. Grade nol dan satu</strong></summary>

**Catatan:** Concatenation memperluas map linear menjadi homomorfisme algebra.

**Brief:**
- **Tujuan:** Pembaca mampu memilih unit1 di grade0 dan vector v di grade1 dan memeriksa alasannya pada “Grade nol dan satu”.
- **Poin bahasan:** • mengenali unit1∈k dan V⊂T(V); • membedakan degree dengan scalar; • menentukan product degree
- **Definisi & notasi:** Notasi lokal: T⁰V=k, T¹V=V.
- **Rumus & prosedur:** 1) Ambil unit1 di grade0 dan vector v di grade1. 2) Concatenation v·w ada pada V⊗2; tidak diidentifikasi dengan vector V tanpa map tambahan.
- **Contoh & latihan:** v·w berada degree2, bukan V. Di T(Q²), (e1+e2)e1=e1e1+e2e1. Coefficient functional words membedakan e1e2 dari e2e1. Untuk f(e1)=2, f(e2)=3 ke Q, universal algebra map memberi f̂(e1e2)=6 dan f̂(1)=1.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-07A; Pemakai: B29-10B, B29-10C, B29-10D, B29-10E; Orientasi: Pemeriksaan Bab pada B29-10E; Catatan: Titik verifikasi Bab: Hasil1−0=1, maka commutator nonzero bila e1, e2 independent.

</details>

<details>
<summary><strong>B. Asosiativitas concatenation</strong></summary>

**Catatan:** Concatenation memperluas map linear menjadi homomorfisme algebra.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Kedua (uv)w dan u(vw) adalah urutan letters yang sama” pada “Asosiativitas concatenation”.
- **Poin bahasan:** • mengecek urutan pure words; • memperluas bilinear; • memakai reassociation
- **Definisi & notasi:** Notasi lokal: words u, v, w di tensor algebra.
- **Rumus & prosedur:** 1) Untuk kata u=v1⊗…⊗vr, v=w1⊗…⊗ws, dan w=z1⊗…⊗zt, hitung (uv)w dan u(vw) sebagai penggabungan tiga daftar berurutan yang sama. 2) Bentangkan a=Σi ai ui, b=Σj bj vj, c=Σl cl wl menjadi jumlah hingga; kedua hasil (ab)c dan a(bc) mempunyai suku ai bj cl ui vj wl yang sama.
- **Contoh & latihan:** (e1e2)e1=e1(e2e1). Di T(Q²), (e1+e2)e1=e1e1+e2e1. Coefficient functional words membedakan e1e2 dari e2e1. Untuk f(e1)=2, f(e2)=3 ke Q, universal algebra map memberi f̂(e1e2)=6 dan f̂(1)=1.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-07A, B29-10A; Pemakai: B29-10C, B29-10D, B29-10E; Orientasi: Pemeriksaan Bab pada B29-10E; Catatan: Titik verifikasi Bab: Hasil1−0=1, maka commutator nonzero bila e1, e2 independent.

</details>

<details>
<summary><strong>C. Universal algebra map</strong></summary>

**Catatan:** Concatenation memperluas map linear menjadi homomorfisme algebra.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Multilinear product A memberi linear map pada setiap tensor grade, termasuk1↦1A” pada “Universal algebra map”.
- **Poin bahasan:** • memperluas f:V→A ke word products; • memeriksa multiplication; • uniqueness karena V generates
- **Definisi & notasi:** Notasi lokal: f:V→A; f̂(v1…vr)=f(v1)…f(vr).
- **Rumus & prosedur:** 1) Multilinear product A memberi linear map pada setiap tensor grade, termasuk1↦1A. 2) Concatenation words menjaga multiplication; generator V memaksa uniqueness.
- **Contoh & latihan:** Tidak memerlukan A commutative. Di T(Q²), (e1+e2)e1=e1e1+e2e1. Coefficient functional words membedakan e1e2 dari e2e1. Untuk f(e1)=2, f(e2)=3 ke Q, universal algebra map memberi f̂(e1e2)=6 dan f̂(1)=1.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-07A, B29-10A, B29-10B; Pemakai: B29-10E, B29-11A, B29-11B, B29-11C, B29-11D, B29-11E, B29-13A, B29-13B, B29-13C, B29-13D, B29-13E; Orientasi: Pemeriksaan Bab pada B29-10E; Catatan: Titik verifikasi Bab: Hasil1−0=1, maka commutator nonzero bila e1, e2 independent.

</details>

<details>
<summary><strong>D. Tidak commutative umum</strong></summary>

**Catatan:** Concatenation memperluas map linear menjadi homomorfisme algebra.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan coordinate functional ε1⊗ε2 pada selisih keduanya dan memeriksa alasannya pada “Tidak commutative umum”.
- **Poin bahasan:** • memakai basis tensor degree2; • membedakan e1e2 dan e2e1; • memberi commutator nonzero
- **Definisi & notasi:** Notasi lokal: e1e2, e2e1∈V⊗2.
- **Rumus & prosedur:** 1) Terapkan coordinate functional ε1⊗ε2 pada selisih keduanya. 2) Hasil1−0=1, maka commutator nonzero bila e1, e2 independent.
- **Contoh & latihan:** Untuk dim V=1 tensor algebra kebetulan k[t].
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-07A, B29-10A, B29-10B; Pemakai: B29-11A; Orientasi: Pemeriksaan Bab pada B29-10E; Catatan: Titik verifikasi Bab: Hasil1−0=1, maka commutator nonzero bila e1, e2 independent.

</details>

<details>
<summary><strong>E. Map bergradasi</strong></summary>

**Catatan:** Concatenation memperluas map linear menjadi homomorfisme algebra.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan map per grade dan jumlahkan pada finite support dan memeriksa alasannya pada “Map bergradasi”.
- **Poin bahasan:** • memperluas f ke T(f); • memeriksa setiap degree; • membedakan ideal homogeneous dan sembarang
- **Definisi & notasi:** Notasi lokal: T(f)|grade r=f⊗r.
- **Rumus & prosedur:** 1) Dari peta linear f:V→W, tetapkan F_r(v1⊗…⊗vr)=f(v1)⊗…⊗f(vr) dan F_0=id_k, lalu jumlahkan F_r pada elemen dengan dukungan derajat hingga. 2) Periksa F_(r+s)(uv)=F_r(u)F_s(v) pada tensor murni u, v; bentangkan jumlah hingga untuk memperoleh F(ab)=F(a)F(b) dan F(1)=1 tanpa mencampur derajat.
- **Contoh & latihan:** Map V→W mengirim grade r ke grade r.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-07A, B29-10A, B29-10B, B29-10C; Pemakai: B29-13D; Orientasi: Integrasi hasil dan batas Bab: Tensor algebra bergradasi; Catatan: Titik verifikasi Bab: Hasil1−0=1, maka commutator nonzero bila e1, e2 independent.

</details>

</details>

<details>
<summary><strong>Bab 11: Symmetric algebra sebagai pembanding</strong></summary>

**Catatan:** Commutativity dipaksakan melalui ideal, tidak melalui pembagian factorial. Definisi Bab: S(V)=T(V)/(vw−wv), Sr grade r. Batas Bab: Field arbitrary; symmetrizer(1/r!) hanya bila r! invertible.

<details>
<summary><strong>A. Relasi symmetric</strong></summary>

**Catatan:** Commutativity dipaksakan melalui ideal, tidak melalui pembagian factorial.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Di quotient tukar neighboring letters memakai uv=vu” pada “Relasi symmetric”.
- **Poin bahasan:** • menurunkan uv=vu pada quotient; • menyortir words; • memperoleh monomial spanning
- **Definisi & notasi:** Notasi lokal: S(V)=T(V)/J, J=(uv−vu).
- **Rumus & prosedur:** 1) Di quotient tukar neighboring letters memakai uv=vu. 2) Inversion count turun setiap pertukaran, sehingga words berurutan span Sr.
- **Contoh & latihan:** e2e1e2=e1e2² di S3. Di S²(Q²), basis e1², e1e2, e2² mempunyai dimension3. Ekspansi(e1+2e2)²=e1²+4e1e2+4e2². Bandingkan symmetrizer e1⊗e2 menjadi setengah jumlah dua urutan hanya ketika2 invertible.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10C, B29-10D; Pemakai: B29-11B, B29-11C, B29-11D, B29-11E; Orientasi: Pemeriksaan Bab pada B29-11E; Catatan: Titik verifikasi Bab: Er mematikan permutation differences dan mengidentifikasi quotient symmetric dengan image Er.

</details>

<details>
<summary><strong>B. Model polynomial</strong></summary>

**Catatan:** Commutativity dipaksakan melalui ideal, tidak melalui pembagian factorial.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Map T(V)→k[X1, …, Xn] membunuh J sehingga turun ke S(V)” pada “Model polynomial”.
- **Poin bahasan:** • mengirim ei ke Xi; • membangun inverse polynomial map; • membuktikan independence monomials
- **Definisi & notasi:** Notasi lokal: Xi polynomial variables corresponding ei.
- **Rumus & prosedur:** 1) Map T(V)→k[X1, …, Xn] membunuh J sehingga turun ke S(V). 2) Map balik Xi↦[ei] menjaga commutativity; compositions identity pada generators memberi isomorphism.
- **Contoh & latihan:** S(k²)≅k[X, Y]. Di S²(Q²), basis e1², e1e2, e2² mempunyai dimension3. Ekspansi(e1+2e2)²=e1²+4e1e2+4e2². Bandingkan symmetrizer e1⊗e2 menjadi setengah jumlah dua urutan hanya ketika2 invertible.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10C, B29-11A; Pemakai: B29-11C, B29-11D, B29-11E; Orientasi: Pemeriksaan Bab pada B29-11E; Catatan: Titik verifikasi Bab: Er mematikan permutation differences dan mengidentifikasi quotient symmetric dengan image Er.

</details>

<details>
<summary><strong>C. Dimensi symmetric degree</strong></summary>

**Catatan:** Commutativity dipaksakan melalui ideal, tidak melalui pembagian factorial.

**Brief:**
- **Tujuan:** Pembaca mampu memasangkan monomial X1^a1…Xn^an dengan weak compositions r dan memeriksa alasannya pada “Dimensi symmetric degree”.
- **Poin bahasan:** • menghitung exponent nonnegative berjumlah r; • memakai stars-and-bars dim Sr(kⁿ)=binomial(n+r−1, r) untuk n≥1; • menyatakan kasus n=0
- **Definisi & notasi:** Notasi lokal: a1+…+an=r, ai≥0.
- **Rumus & prosedur:** 1) Pasangkan monomial X1^a1…Xn^an dengan weak compositions r. 2) Untuk n≥1 jumlahnya binomial(n+r−1, r); pada n=0 hanya grade0 yang berdimensi1.
- **Contoh & latihan:** dim S3(k²)=4, dim S0(0)=1. Di S²(Q²), basis e1², e1e2, e2² mempunyai dimension3. Ekspansi(e1+2e2)²=e1²+4e1e2+4e2². Bandingkan symmetrizer e1⊗e2 menjadi setengah jumlah dua urutan hanya ketika2 invertible.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-05D, B29-10C, B29-11A, B29-11B; Pemakai: B29-11E; Orientasi: Pemeriksaan Bab pada B29-11E; Catatan: Titik verifikasi Bab: Er mematikan permutation differences dan mengidentifikasi quotient symmetric dengan image Er.

</details>

<details>
<summary><strong>D. Symmetrizer terbatas</strong></summary>

**Catatan:** Commutativity dipaksakan melalui ideal, tidak melalui pembagian factorial.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Reindex sum menunjukkan PσEr=Er dan Er²=Er” pada “Symmetrizer terbatas”.
- **Poin bahasan:** • merata-ratakan permutasi r factors bila r! invertible; • memeriksa projection; • menolak formula di characteristic pembagi r!
- **Definisi & notasi:** Notasi lokal: Er=(1/r!)Σπ Pπ pada V⊗r.
- **Rumus & prosedur:** 1) Reindex sum menunjukkan PσEr=Er dan Er²=Er. 2) Er mematikan permutation differences dan mengidentifikasi quotient symmetric dengan image Er.
- **Contoh & latihan:** Untuk r=2 atas F2 tidak membagi dengan 2.
- **Batas & asumsi:** r! invertible di k; quotient S(V) sendiri tetap terdefinisi di semua characteristic.
- **Keterkaitan:** Alat: B29-10C, B29-11A, B29-11B; Pemakai: B29-11E; Orientasi: Pemeriksaan Bab pada B29-11E; Catatan: Titik verifikasi Bab: Er mematikan permutation differences dan mengidentifikasi quotient symmetric dengan image Er.

</details>

<details>
<summary><strong>E. Symmetric bukan exterior</strong></summary>

**Catatan:** Persamaan commutativity tidak memaksa square semua vektor menjadi nol.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan relasi symmetric dan exterior melalui square vektor serta dimensi komponen homogen.
- **Poin bahasan:** • membandingkan relasi v² pada dua quotient; • menghitung degree2 dimensions; • menyatakan apa yang hilang
- **Definisi & notasi:** Aljabar symmetric memaksakan uv=vu, sedangkan aljabar exterior memaksakan v²=0 untuk setiap v. Kedua hasil bagi tensor algebra mempunyai komponen homogen yang umumnya berbeda. Notasi lokal: S²(k²) dan Λ²(k²).
- **Rumus & prosedur:** 1) Basis symmetric adalah e1², e1e2, e2². 2) Exterior membunuh kedua squares dan mengidentifikasi e2e1=−e1e2, menyisakan satu basis.
- **Contoh & latihan:** Contoh: Pada Q², basis S² adalah e1², e1e2, e2² sedangkan basis Λ² hanya e1∧e2, sehingga dimensi 3 dan 1 berbeda. Latihan: Hitung citra (e1+e2)² pada masing-masing hasil bagi dan jelaskan mengapa tidak ada isomorfisme linear antar dua ruang derajat dua ini.
- **Batas & asumsi:** V=Q² pada perhitungan dimensi; kedua konstruksi juga didefinisikan pada characteristic dua dengan relasi masing-masing.
- **Keterkaitan:** Alat: B29-10C, B29-11A, B29-11B, B29-11C, B29-11D; Pemakai: B29-18C; Orientasi: Penggunaan hasil: Membedakan relasi symmetric dan exterior melalui square vektor serta dimensi komponen homogen. Selanjutnya, hitung citra (e1+e2)² pada masing-masing hasil bagi dan jelaskan mengapa tidak ada isomorfisme linear antar dua ruang derajat dua ini; Catatan: Persamaan commutativity tidak memaksa square semua vektor menjadi nol.

</details>

</details>

<details>
<summary><strong>Bab 12: Alternating multilinear</strong></summary>

**Catatan:** Relasi v∧v=0 adalah aksioma yang aman pada characteristic2. Definisi Bab: a:Vr→U alternating bila nol saat dua argumen sama; sign permutation diturunkan. Batas Bab: Tidak mengganti alternating hanya dengan skew di char2.

<details>
<summary><strong>A. Dua argumen sama</strong></summary>

**Catatan:** Relasi v∧v=0 adalah aksioma yang aman pada characteristic2.

**Brief:**
- **Tujuan:** Pembaca mampu mensubstitusikan tuple dengan slot i, j sama v dan memeriksa alasannya pada “Dua argumen sama”.
- **Poin bahasan:** • memakai definisi alternating; • menguji diagonal; • memperluas nilai basis
- **Definisi & notasi:** Notasi lokal: a:Vr→U alternating.
- **Rumus & prosedur:** 1) Ambil bentuk alternating a:V^r→k dan masukan dengan vi=vj untuk i≠j; substitusikan ke syarat diagonal sehingga a(v1, …, vr)=0 tanpa membagi skalar 2. 2) Bentangkan setiap vi=Σm cim em menggunakan multilinearitas; setiap suku dengan dua indeks basis sama bernilai 0 sehingga hanya indeks berbeda yang perlu dijumlahkan.
- **Contoh & latihan:** Determinant dua kolom sama nol. Determinant Q² memberi a((1, 2), (3, 4))=4−6=−2. Swap inputs memberi 2 dan repeated input memberi 0. Di F2, scalar product b(x, y)=xy mempunyai b(1,1)=1 meskipun skew identity otomatis.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-01C; Pemakai: B29-12B, B29-12C, B29-12D, B29-12E; Orientasi: Pemeriksaan Bab pada B29-12E; Catatan: Titik verifikasi Bab: Akan tetapi b(1,1)=1, jadi skew tidak cukup menjadi alternating.

</details>

<details>
<summary><strong>B. Swap dari polarization</strong></summary>

**Catatan:** Relasi v∧v=0 adalah aksioma yang aman pada characteristic2.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan nilai nol a(…, u+v, …, u+v, …) menjadi empat terms dan memeriksa alasannya pada “Swap dari polarization”.
- **Poin bahasan:** • mengevaluasi dua slot u+v yang sama; • membatalkan diagonal; • memperoleh a(..., u, v, ...)=-a(..., v, u, ...)
- **Definisi & notasi:** Notasi lokal: slot i, j diisi u+v.
- **Rumus & prosedur:** 1) Expand nilai nol a(…, u+v, …, u+v, …) menjadi empat terms. 2) Dua diagonal nol, jadi dua cross terms jumlah nol; inilah swap sign tanpa pembagian2.
- **Contoh & latihan:** Derivasi berlaku juga char2. Determinant Q² memberi a((1, 2), (3, 4))=4−6=−2. Swap inputs memberi 2 dan repeated input memberi 0. Di F2, scalar product b(x, y)=xy mempunyai b(1,1)=1 meskipun skew identity otomatis.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-01C, B29-12A; Pemakai: B29-12C, B29-12D, B29-12E, B29-13A, B29-13B, B29-13C, B29-13D, B29-13E; Orientasi: Pemeriksaan Bab pada B29-12E; Catatan: Titik verifikasi Bab: Akan tetapi b(1,1)=1, jadi skew tidak cukup menjadi alternating.

</details>

<details>
<summary><strong>C. Repeated basis index</strong></summary>

**Catatan:** Relasi v∧v=0 adalah aksioma yang aman pada characteristic2.

**Brief:**
- **Tujuan:** Pembaca mampu mempertukarkan slots untuk mendekatkan index sama; setiap swap mengubah sign dan memeriksa alasannya pada “Repeated basis index”.
- **Poin bahasan:** • menukar posisi hingga index sama berdampingan; • alternating membuat nol; • menyortir index tersisa
- **Definisi & notasi:** Notasi lokal: a(ei1, …, eir) dengan index repeated.
- **Rumus & prosedur:** 1) Untuk a(e_i1, …, e_ir) dengan ip=iq dan p<q, pindahkan e_iq ke dekat e_ip melalui pertukaran bersebelahan sambil mengalikan nilai dengan (−1)^(q−p−1). 2) Setelah dua masukan sama bersebelahan, sifat alternating memberi nilai 0; faktor tanda tetap mengalikan nol sehingga suku awal juga nol, termasuk di karakteristik dua.
- **Contoh & latihan:** Nilai 3-form pada(e2, e1, e2) nol. Determinant Q² memberi a((1, 2), (3, 4))=4−6=−2. Swap inputs memberi 2 dan repeated input memberi 0. Di F2, scalar product b(x, y)=xy mempunyai b(1,1)=1 meskipun skew identity otomatis.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-01C, B29-12A, B29-12B; Pemakai: B29-12E; Orientasi: Pemeriksaan Bab pada B29-12E; Catatan: Titik verifikasi Bab: Akan tetapi b(1,1)=1, jadi skew tidak cukup menjadi alternating.

</details>

<details>
<summary><strong>D. Char2 counterexample</strong></summary>

**Catatan:** Mengganti istilah alternating dengan antisymmetric tanpa memeriksa diagonal menghilangkan hipotesis pokok.

**Brief:**
- **Tujuan:** Pembaca mampu membantah identifikasi skew dengan alternating ketika karakteristik field dua.
- **Poin bahasan:** • mengambil b(x, y)=xy pada F2; • skew karena −1=1; • diagonal b(1,1)=1 melanggar alternating
- **Definisi & notasi:** Bentuk alternating harus bernilai nol saat dua argumen sama. Skew hanya mensyaratkan perubahan tanda pada pertukaran argumen, yang di karakteristik dua tidak lagi memaksa diagonal nol. Notasi lokal: b:F2×F2→F2, b(x, y)=xy.
- **Rumus & prosedur:** 1) Di F2 nilai−b(y, x)=b(x, y) karena −1=1. 2) Akan tetapi b(1,1)=1, jadi skew tidak cukup menjadi alternating.
- **Contoh & latihan:** Contoh: Di F2, bentuk b(x, y)=xy memenuhi b(x, y)=−b(y, x) tetapi b(1,1)=1 sehingga tidak alternating. Latihan: Tuliskan tabel keempat nilai b dan periksa secara terpisah sifat bilinear, skew, dan diagonal nol.
- **Batas & asumsi:** Field F2 untuk counterexample; inferensi diagonal dari pembagian 2 tidak tersedia.
- **Keterkaitan:** Alat: B29-01C, B29-09E, B29-12A, B29-12B; Pemakai: B29-12E; Orientasi: Penggunaan hasil: Membantah identifikasi skew dengan alternating ketika karakteristik field dua. Selanjutnya, tuliskan tabel keempat nilai b dan periksa secara terpisah sifat bilinear, skew, dan diagonal nol; Catatan: Mengganti istilah alternating dengan antisymmetric tanpa memeriksa diagonal menghilangkan hipotesis pokok.

</details>

<details>
<summary><strong>E. Faktorisasi bentuk alternating</strong></summary>

**Catatan:** Menghitung jumlah koefisien tidak menggantikan pemeriksaan bahwa faktor linear memenuhi rumus semula.

**Brief:**
- **Tujuan:** Pembaca mampu merekonstruksi peta alternating dari nilai pada indeks basis meningkat dan memfaktorkannya melalui wedge.
- **Poin bahasan:** • menentukan nilai pada tuple basis meningkat; • mengembangkan melalui signed permutations; • membuktikan uniqueness
- **Definisi & notasi:** Nilai peta alternating pada repeated basis indices nol dan pada urutan berbeda ditentukan tanda permutasi. Karena itu koefisien pada indeks meningkat memberi peta linear tunggal pada ΛrV. Notasi lokal: aI=a(e_i1, …, e_ir) untuk index meningkat.
- **Rumus & prosedur:** 1) Tulis vi=Σj cij ej dan bentangkan a(v1, …, vr)=Σj1, …, jr c1j1…crjr a(e_j1, …, e_jr); hapus suku yang mempunyai dua indeks sama karena nilainya nol. 2) Urutkan tiap indeks tersisa memakai tanda permutasi, lalu tetapkan A(e_i1∧…∧e_ir)=a(e_i1, …, e_ir) untuk i1<…<ir; perluasan linear A memenuhi A(v1∧…∧vr)=a(v1, …, vr).
- **Contoh & latihan:** Contoh: Bentuk alternating dua slot pada Q³ dengan a(e1, e2)=2, a(e1, e3)=−1, a(e2, e3)=4 memberi a(e1+e2, e3)=3. Latihan: Hitung a(e2+e3, e1−e2) melalui ekspansi basis dan tunjukkan bagaimana tiga koefisien menentukan semua nilainya.
- **Batas & asumsi:** Basis finite V tetap dan field Q pada angka contoh; diagonal nol tetap ditetapkan bila karakteristik berubah.
- **Keterkaitan:** Alat: B29-01C, B29-12A, B29-12B, B29-12C, B29-12D; Pemakai: B29-13C; Orientasi: Penggunaan hasil: Merekonstruksi peta alternating dari nilai pada indeks basis meningkat dan memfaktorkannya melalui wedge. Selanjutnya, hitung a(e2+e3, e1−e2) melalui ekspansi basis dan tunjukkan bagaimana tiga koefisien menentukan semua nilainya; Catatan: Menghitung jumlah koefisien tidak menggantikan pemeriksaan bahwa faktor linear memenuhi rumus semula.

</details>

</details>

<details>
<summary><strong>Bab 13: Exterior algebra dari ideal kuadrat</strong></summary>

**Catatan:** Quotient homogeneous memaksakan square zero semua vector, bukan hanya basis tanpa cross relations. Definisi Bab: Λ(V)=T(V)/(v²:v∈V); wedge ditulis ∧; Λr grade r. Batas Bab: Untuk semua characteristic, pure v∧v=0.

<details>
<summary><strong>A. Ideal diagonal</strong></summary>

**Catatan:** Quotient homogeneous memaksakan square zero semua vector, bukan hanya basis tanpa cross relations.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Generator v² berada grade2 sehingga ideal homogeneous” pada “Ideal diagonal”.
- **Poin bahasan:** • membentuk two-sided ideal generated semua v²; • grade relations homogeneous; • mendefinisikan quotient algebra
- **Definisi & notasi:** Notasi lokal: I=(v²:v∈V) homogeneous ideal T(V).
- **Rumus & prosedur:** 1) Generator v² berada grade2 sehingga ideal homogeneous. 2) Quotient graded mematikan setiap square dan mewarisi associative multiplication dari T(V).
- **Contoh & latihan:** e1⊗e1 nonzero di tensor tetapi nol di exterior.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10C, B29-12B; Pemakai: B29-13B, B29-13C, B29-13D, B29-13E; Orientasi: Pemeriksaan Bab pada B29-13E; Catatan: Titik verifikasi Bab: Induced quotient map menjaga grades dan compositions pada generator wedges.

</details>

<details>
<summary><strong>B. Cross relation exterior</strong></summary>

**Catatan:** Quotient homogeneous memaksakan square zero semua vector, bukan hanya basis tanpa cross relations.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Ketiga squares berada ideal I” pada “Cross relation exterior”.
- **Poin bahasan:** • memakai (u+v)²−u²−v²; • memperoleh uv+vu=0 dalam quotient; • tidak membagi2
- **Definisi & notasi:** Notasi lokal: (u+v)²−u²−v²=uv+vu.
- **Rumus & prosedur:** 1) Ketiga squares berada ideal I. 2) Image uv+vu nol dalam Λ(V), maka u∧v=−v∧u juga ketika char2.
- **Contoh & latihan:** e2∧e1=−e1∧e2. Di Λ(Q²), (e1+e2)²=e1²+e1e2+e2e1+e2²=0 memaksa e1e2=−e2e1. Pada F2, tanda sama tetapi setiap square tetap0. Hitung product tiga vectors, yang nol karena degree3>2.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10C, B29-12B, B29-13A; Pemakai: B29-13C, B29-13D, B29-13E, B29-14A, B29-14B, B29-14C, B29-14D, B29-14E; Orientasi: Pemeriksaan Bab pada B29-13E; Catatan: Titik verifikasi Bab: Induced quotient map menjaga grades dan compositions pada generator wedges.

</details>

<details>
<summary><strong>C. Universal alternating algebra</strong></summary>

**Catatan:** Quotient homogeneous memaksakan square zero semua vector, bukan hanya basis tanpa cross relations.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Universal algebra map T(f) mematikan semua generators v² dari I” pada “Universal alternating algebra”.
- **Poin bahasan:** • memperluas linear f:V→A dengan f(v)²=0; • ideal masuk kernel; • faktor unik hom algebra
- **Definisi & notasi:** Notasi lokal: f:V→A linear dengan f(v)²=0.
- **Rumus & prosedur:** 1) Universal algebra map T(f) mematikan semua generators v² dari I. 2) Factor melalui Λ(V); uniqueness mengikuti generator V dan unit.
- **Contoh & latihan:** Codomain tidak diasumsikan commutative biasa. Di Λ(Q²), (e1+e2)²=e1²+e1e2+e2e1+e2²=0 memaksa e1e2=−e2e1. Pada F2, tanda sama tetapi setiap square tetap0. Hitung product tiga vectors, yang nol karena degree3>2.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10C, B29-12B, B29-12E, B29-13A, B29-13B; Pemakai: B29-13D; Orientasi: Pemeriksaan Bab pada B29-13E; Catatan: Titik verifikasi Bab: Induced quotient map menjaga grades dan compositions pada generator wedges.

</details>

<details>
<summary><strong>D. Functor exterior</strong></summary>

**Catatan:** Quotient homogeneous memaksakan square zero semua vector, bukan hanya basis tanpa cross relations.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Tensor map T(f) mengirim v² ke f(v)², sehingga preserves square ideal” pada “Functor exterior”.
- **Poin bahasan:** • mengirim v₁∧...∧vr ke f(v₁)∧...∧f(vr); • memeriksa ideal square; • komposisi terjaga
- **Definisi & notasi:** Notasi lokal: Λr f(v1∧…∧vr)=fv1∧…∧fvr.
- **Rumus & prosedur:** 1) Tensor map T(f) mengirim v² ke f(v)², sehingga preserves square ideal. 2) Induced quotient map menjaga grades dan compositions pada generator wedges.
- **Contoh & latihan:** Projection k³→k² menghapus wedge yang memuat e3.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10C, B29-10E, B29-12B, B29-13A, B29-13B, B29-13C; Pemakai: B29-13E, B30-16A, B30-16B, B30-16C, B30-16D, B30-16E; Orientasi: Pemeriksaan Bab pada B29-13E; Catatan: Titik verifikasi Bab: Induced quotient map menjaga grades dan compositions pada generator wedges.

</details>

<details>
<summary><strong>E. Grade degree tinggi</strong></summary>

**Catatan:** Quotient homogeneous memaksakan square zero semua vector, bukan hanya basis tanpa cross relations.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan r factors dalam n-element basis dan memeriksa alasannya pada “Grade degree tinggi”.
- **Poin bahasan:** • memakai repeated index untuk r>n; • menunjukkan ΛrV=0; • membedakan total algebra dan grade tunggal
- **Definisi & notasi:** Notasi lokal: r>n=dim V.
- **Rumus & prosedur:** 1) Expand r factors dalam n-element basis. 2) Pigeonhole memberi repeated index setiap term, semuanya nol; karena terms span, ΛrV=0.
- **Contoh & latihan:** Λ4(k³)=0 tetapi Λ(k³) tidak nol. Di Λ(Q²), (e1+e2)²=e1²+e1e2+e2e1+e2²=0 memaksa e1e2=−e2e1. Pada F2, tanda sama tetapi setiap square tetap0. Hitung product tiga vectors, yang nol karena degree3>2.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10C, B29-12B, B29-13A, B29-13B, B29-13D; Pemakai: B29-15A; Orientasi: Integrasi hasil dan batas Bab: Exterior algebra dari ideal kuadrat; Catatan: Titik verifikasi Bab: Induced quotient map menjaga grades dan compositions pada generator wedges.

</details>

</details>

<details>
<summary><strong>Bab 14: Basis wedge dan sign model</strong></summary>

**Catatan:** Model subset membuktikan independence yang tidak diberi bukti di dokumentasi software. Definisi Bab: eI=e_i1∧...∧e_ir, index meningkat; product subset nol jika overlap, lainnya sign inversions. Batas Bab: Sign−1=1 di char2 tetapi overlap tetap nol.

<details>
<summary><strong>A. Spanning wedge terurut</strong></summary>

**Catatan:** Model subset membuktikan independence yang tidak diberi bukti di dokumentasi software.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Swap neighboring out-of-order indices dan catat sign” pada “Spanning wedge terurut”.
- **Poin bahasan:** • menyortir index; • meniadakan repeated index; • menulis kombinasi eI
- **Definisi & notasi:** Notasi lokal: eI=e_i1∧…∧e_ir, i1<…<ir.
- **Rumus & prosedur:** 1) Untuk hasil kali e_i1∧…∧e_ir, tukar setiap pasangan bersebelahan yang tidak terurut memakai ej∧ei=−ei∧ej sambil mencatat setiap faktor tanda. 2) Jika dua indeks sama muncul, pindahkan keduanya berdekatan dan gunakan ei∧ei=0; jika tidak, hasilnya ±e_j1∧…∧e_jr dengan j1<…<jr, sehingga suku terurut merentang.
- **Contoh & latihan:** e3∧e1∧e2=e1∧e2∧e3. Pada Λ²(Q³), (e1+e2)∧(e2+e3)=e12+e13+e23. Ketiga basis subset distinct sehingga coefficients masing-masing1. Hitung e23∧e1=+e123 melalui dua inversions dan e12∧e2=0.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-05C, B29-13B; Pemakai: B29-14B, B29-14C, B29-14D, B29-14E; Orientasi: Pemeriksaan Bab pada B29-14E; Catatan: Titik verifikasi Bab: Jumlahkan semua r:Σr binomial(n, r)=2ⁿ / untuk n=4, grade2 mempunyai6 basis.

</details>

<details>
<summary><strong>B. Model subset asosiatif</strong></summary>

**Catatan:** Model subset membuktikan independence yang tidak diberi bukti di dokumentasi software.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Untuk subsets disjoint, bandingkan inv(I, J)+inv(I∪J, K) dengan inv(J, K)+inv(I, J∪K)” pada “Model subset asosiatif”.
- **Poin bahasan:** • menghitung inversion counts gabungan; • menunjukkan dua grouping memberi sign sama; • memakai overlap untuk kasus nol
- **Definisi & notasi:** Notasi lokal: inv(I, J)=jumlah(i, j) dengan i>j.
- **Rumus & prosedur:** 1) Bagi I, J, K yang saling lepas, hitung inv(I, J)+inv(I∪J, K)=inv(I, J)+inv(I, K)+inv(J, K) sebagai jumlah pasangan indeks yang melintasi urutan. 2) Bandingkan dengan inv(J, K)+inv(I, J∪K) yang memberi jumlah sama; tanda kedua pengelompokan sama, sedangkan irisan tak kosong membuat keduanya 0 oleh aturan perkalian model subset.
- **Contoh & latihan:** (e1∧e2)∧e3=e1∧(e2∧e3). Pada Λ²(Q³), (e1+e2)∧(e2+e3)=e12+e13+e23. Ketiga basis subset distinct sehingga coefficients masing-masing1. Hitung e23∧e1=+e123 melalui dua inversions dan e12∧e2=0.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-05C, B29-13B, B29-14A; Pemakai: B29-14C, B29-14D, B29-14E; Orientasi: Pemeriksaan Bab pada B29-14E; Catatan: Titik verifikasi Bab: Jumlahkan semua r:Σr binomial(n, r)=2ⁿ / untuk n=4, grade2 mempunyai6 basis.

</details>

<details>
<summary><strong>C. Independence melalui model</strong></summary>

**Catatan:** Spanning belum membuktikan basis; model subset menyuplai langkah independence yang tidak dieksekusi oleh dokumentasi Sage.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Pada subset algebra, v=Σai u{i} memenuhi v²=0 dari diagonal nol dan cross cancellations” pada “Independence melalui model”.
- **Poin bahasan:** • membuat algebra basis formal subsets; • vector squares nol melalui cancellation; • universal quotient map memberi independence
- **Definisi & notasi:** Notasi lokal: uI basis formal subsets.
- **Rumus & prosedur:** 1) Pada subset algebra, v=Σai u{i} memenuhi v²=0 dari diagonal nol dan cross cancellations. 2) Map Λ(V)→A mengirim wedges meningkat ke basis uI, sehingga setiap linear relation coefficients nol.
- **Contoh & latihan:** Semua delapan subsets memberi basis Λ(k³). Pada Λ²(Q³), (e1+e2)∧(e2+e3)=e12+e13+e23. Ketiga basis subset distinct sehingga coefficients masing-masing1. Hitung e23∧e1=+e123 melalui dua inversions dan e12∧e2=0.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-05C, B29-13B, B29-14A, B29-14B; Pemakai: B29-14D, B29-14E; Orientasi: Pemeriksaan Bab pada B29-14E; Catatan: Titik verifikasi Bab: Jumlahkan semua r:Σr binomial(n, r)=2ⁿ / untuk n=4, grade2 mempunyai6 basis.

</details>

<details>
<summary><strong>D. Dimensi grade dan total</strong></summary>

**Catatan:** Basis wedge diindeks subset, bukan urutan semua r-tuple yang akan menghitung ulang tanda permutasi.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung dimensi setiap derajat exterior dan jumlah seluruh derajat dari model subset.
- **Poin bahasan:** • menghitung subsets ukuran r; • memperoleh binomial(n, r); • menjumlahkan menjadi 2ⁿ
- **Definisi & notasi:** Basis ΛrV diindeks subset ukuran r dari basis V, sehingga dimensinya binomial(n, r). Aljabar exterior total adalah jumlah langsung semua derajat, dengan dimensi 2^n jika dim V=n. Notasi lokal: dim ΛrV=binomial(n, r).
- **Rumus & prosedur:** 1) Hitung subsets I ukuran r pada basis exterior. 2) Jumlahkan semua r:Σr binomial(n, r)=2ⁿ; untuk n=4, grade2 mempunyai6 basis.
- **Contoh & latihan:** Contoh: Untuk V=Q⁴, dimensi exterior pada derajat 0 hingga 4 adalah 1, 4, 6, 4, 1 sehingga dimensi total 16. Latihan: Daftar keenam wedge basis derajat dua dan jelaskan mengapa derajat lima tidak mempunyai anggota basis.
- **Batas & asumsi:** n finite dan 0≤r≤n untuk koefisien nonzero; derajat nol memiliki basis scalar 1.
- **Keterkaitan:** Alat: B29-05C, B29-13B, B29-14A, B29-14B, B29-14C; Pemakai: B29-14E, B29-15A, B29-15B, B29-15C, B29-15D, B29-15E, B29-16A, B29-16B, B29-16C, B29-16D, B29-16E; Orientasi: Penggunaan hasil: Menghitung dimensi setiap derajat exterior dan jumlah seluruh derajat dari model subset. Selanjutnya, daftar keenam wedge basis derajat dua dan jelaskan mengapa derajat lima tidak mempunyai anggota basis; Catatan: Basis wedge diindeks subset, bukan urutan semua r-tuple yang akan menghitung ulang tanda permutasi.

</details>

<details>
<summary><strong>E. Ekspansi wedge eksplisit</strong></summary>

**Catatan:** Suku repeated index dihapus, sedangkan suku urutan terbalik dipindah dengan tanda dan tidak dihapus.

**Brief:**
- **Tujuan:** Pembaca mampu mengekspansi wedge kombinasi linear dan mengurutkan indeks dengan tanda yang tepat.
- **Poin bahasan:** • mengalikan bilinear; • menghapus diagonal; • mengumpulkan signs
- **Definisi & notasi:** Ekspansi wedge memakai bilinearitas kemudian relasi ei∧ei=0 dan ej∧ei=−ei∧ej. Basis eij selalu diambil dengan i<j agar setiap koefisien dapat dibandingkan. Notasi lokal: e12=e1∧e2, e13, e23.
- **Rumus & prosedur:** 1) Expand (e1+e2)∧(e2+e3) menjadi e12+e13+e22+e23. 2) e22=0, maka coefficient tiga basis tersisa semuanya1.
- **Contoh & latihan:** Contoh: Ekspansi (2e1+e2)∧(e1+3e3) memberi −e12+6e13+3e23 setelah square nol dan pertukaran urutan digunakan. Latihan: Hitung (e1−e3)∧(e2+e3) dan tulis hasil dalam basis e12, e13, e23 yang sama.
- **Batas & asumsi:** V=Q³ dan derajat dua pada contoh; tanda minus dipahami sebagai skalar field, bukan urutan baru pada basis.
- **Keterkaitan:** Alat: B29-05C, B29-13B, B29-14A, B29-14B, B29-14C, B29-14D; Pemakai: B29-16B; Orientasi: Penggunaan hasil: Mengekspansi wedge kombinasi linear dan mengurutkan indeks dengan tanda yang tepat. Selanjutnya, hitung (e1−e3)∧(e2+e3) dan tulis hasil dalam basis e12, e13, e23 yang sama; Catatan: Suku repeated index dihapus, sedangkan suku urutan terbalik dipindah dengan tanda dan tidak dihapus.

</details>

</details>

<details>
<summary><strong>Bab 15: Top wedge dan determinant</strong></summary>

**Catatan:** Determinant memperoleh makna intrinsik sebagai scalar pada garis tertinggi. Definisi Bab: dim V=n, ω=e1∧...∧en; Λn f(ω)=det(f)ω. Batas Bab: Definisi determinant dasar Buku10 dipakai, bukan dibangun ulang penuh.

<details>
<summary><strong>A. Top degree satu dimensi</strong></summary>

**Catatan:** Determinant memperoleh makna intrinsik sebagai scalar pada garis tertinggi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Basis ΛnV hanya satu wedge meningkat ω” pada “Top degree satu dimensi”.
- **Poin bahasan:** • memakai basis wedge; • menunjukkan ΛnV=kω; • memilih orientation basis tanpa geometri
- **Definisi & notasi:** Notasi lokal: ω=e1∧…∧en.
- **Rumus & prosedur:** 1) Basis ΛnV hanya satu wedge meningkat ω. 2) Setiap top-grade element adalah aω secara unik; ganti basis hanya mengganti generator garis.
- **Contoh & latihan:** Untuk k³ hanya e123 sebagai basis top.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-06B, B29-13E, B29-14D; Pemakai: B29-15B, B29-15C, B29-15D, B29-15E; Orientasi: Pemeriksaan Bab pada B29-15E; Catatan: Titik verifikasi Bab: Λrf memetakan beberapa basis wedge nonzero iff r≤s / untuk r>s semuanya nol.

</details>

<details>
<summary><strong>B. Coefficient determinant</strong></summary>

**Catatan:** Determinant memperoleh makna intrinsik sebagai scalar pada garis tertinggi.

**Brief:**
- **Tujuan:** Pembaca mampu mengembangkan f(e1)∧…∧f(en); terms dengan index repeated nol dan memeriksa alasannya pada “Coefficient determinant”.
- **Poin bahasan:** • mengembangkan f(e1)∧...∧f(en); • hanya permutasi survive; • coefficient signed sum
- **Definisi & notasi:** Notasi lokal: A columns f(ej).
- **Rumus & prosedur:** 1) Expand f(e1)∧…∧f(en); terms dengan index repeated nol. 2) Terms permutasi memberi Σπ sgnπ∏j Aπ(j), j=det A sebagai coefficient ω.
- **Contoh & latihan:** A=[[1, 2], [3, 4]] memberi −2e12. A=[[2, 1], [1, 1]] memberi f(e1)∧f(e2)=(2−1)e1∧e2=e1∧e2. Karena determinant1, f invertible. Ganti column kedua dua kali column pertama untuk memperoleh top action0 dan rank1.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-06B, B29-14D, B29-15A; Pemakai: B29-15C, B29-15D, B29-15E, B29-18A, B29-18B, B29-18C, B29-18D, B29-18E; Orientasi: Pemeriksaan Bab pada B29-15E; Catatan: Titik verifikasi Bab: Λrf memetakan beberapa basis wedge nonzero iff r≤s / untuk r>s semuanya nol.

</details>

<details>
<summary><strong>C. Multiplikativitas top action</strong></summary>

**Catatan:** Determinant memperoleh makna intrinsik sebagai scalar pada garis tertinggi.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan functor composition pada ω dan memeriksa alasannya pada “Multiplikativitas top action”.
- **Poin bahasan:** • memakai functor Λn pada composition; • mengalikan scalars; • memperoleh det(fg)=det f det g
- **Definisi & notasi:** Notasi lokal: Λn(fg)=Λnf∘Λng.
- **Rumus & prosedur:** 1) Apply functor composition pada ω. 2) Scalar dua actions menjadi det f det g, sedangkan action composition scalar det(fg); equality follows pada garis nonzero.
- **Contoh & latihan:** Singular map mengirim top wedge ke0. A=[[2, 1], [1, 1]] memberi f(e1)∧f(e2)=(2−1)e1∧e2=e1∧e2. Karena determinant1, f invertible. Ganti column kedua dua kali column pertama untuk memperoleh top action0 dan rank1.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-06B, B29-14D, B29-15A, B29-15B; Pemakai: —; Orientasi: Pemeriksaan Bab pada B29-15E; Catatan: Titik verifikasi Bab: Λrf memetakan beberapa basis wedge nonzero iff r≤s / untuk r>s semuanya nol.

</details>

<details>
<summary><strong>D. Rank melalui exterior powers</strong></summary>

**Catatan:** Determinant memperoleh makna intrinsik sebagai scalar pada garis tertinggi.

**Brief:**
- **Tujuan:** Pembaca mampu memilih basis domain dengan first s images basis image dan remaining di kernel dan memeriksa alasannya pada “Rank melalui exterior powers”.
- **Poin bahasan:** • memilih basis image rank s; • Λr f nonzero iff r≤s untuk r≥1; • menguji minors
- **Definisi & notasi:** Notasi lokal: s=rank f; r≥1.
- **Rumus & prosedur:** 1) Pilih basis domain dengan first s images basis image dan remaining di kernel. 2) Λrf memetakan beberapa basis wedge nonzero iff r≤s; untuk r>s semuanya nol.
- **Contoh & latihan:** Matrix rank2 pada k³ punya Λ³f=0, Λ²f≠0.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-06B, B29-14D, B29-15A, B29-15B; Pemakai: B29-15E; Orientasi: Pemeriksaan Bab pada B29-15E; Catatan: Titik verifikasi Bab: Λrf memetakan beberapa basis wedge nonzero iff r≤s / untuk r>s semuanya nol.

</details>

<details>
<summary><strong>E. Independence criterion</strong></summary>

**Catatan:** Determinant memperoleh makna intrinsik sebagai scalar pada garis tertinggi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Jika dependent, ganti satu vector dengan linear combination others sehingga semua wedges repeated” pada “Independence criterion”.
- **Poin bahasan:** • memperluas independent tuple ke basis; • wedge nonzero; • dependent tuple memberi zero lewat multilinearity
- **Definisi & notasi:** Notasi lokal: v1, …, vr∈V.
- **Rumus & prosedur:** 1) Jika v1, …, vr bergantung linear, pilih koefisien tak nol pada Σi ai vi=0 lalu selesaikan satu vi melalui yang lain; ekspansi v1∧…∧vr hanya menyisakan suku berulang yang nol. 2) Jika v1, …, vr bebas linear, perluas ke basis V; hasil v1∧…∧vr adalah satu anggota basis ΛrV, sehingga tidak nol dan kedua arah kriteria telah dibuktikan.
- **Contoh & latihan:** v₁∧v₂=0 iff v₁, v₂ dependent untuk dua vector.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-06B, B29-14D, B29-15A, B29-15B, B29-15D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Top wedge dan determinant; Catatan: Titik verifikasi Bab: Λrf memetakan beberapa basis wedge nonzero iff r≤s / untuk r>s semuanya nol.

</details>

</details>

<details>
<summary><strong>Bab 16: Dual wedge dan contraction</strong></summary>

**Catatan:** Pairing determinant dan interior product adalah operasi aljabar, tanpa differential forms. Definisi Bab: φ∈V*, iφ(v₁∧...∧vr)=Σj(−1)^(j−1)φ(vj)v₁∧...omit vj...∧vr. Batas Bab: Tidak ada exterior derivative/manifold.

<details>
<summary><strong>A. Pairing exterior dual</strong></summary>

**Catatan:** Baris matriks berasal dari kovektor dan kolom dari vektor; menukar keduanya tanpa penjelasan mengaburkan konvensi.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung pasangan dual exterior melalui determinan evaluasi serta menjelaskan perubahan tanda akibat pertukaran faktor.
- **Poin bahasan:** • mendefinisikan pairing determinant φi(vj); • alternating menjamin descent; • dual bases memberi nondegenerate
- **Definisi & notasi:** Pasangan exterior dual memperluas evaluasi V*×V secara alternating ke Λr(V*)×Λr(V). Pada masukan murni nilainya det(φi(vj)) dengan urutan faktor tetap. Notasi lokal: 〈φ1∧…∧φr, v1∧…∧vr〉=det(φi(vj)).
- **Rumus & prosedur:** 1) Bentuk matriks Mij=φi(vj) lalu definisikan pasangan dengan det M; pertukaran atau pengulangan dua vektor maupun kovektor memberi aturan alternating sehingga pasangan turun ke Λr. 2) Pada basis dual terurut εI dan eJ, hitung 〈εI, eJ〉=δIJ; matriks pasangan identitas, sehingga setiap vektor tak nol berpasangan tak nol dengan sedikitnya satu anggota basis dual.
- **Contoh & latihan:** Contoh: Pada Λ²(Q³), pasangan ε1∧ε3 dengan e1∧e3 bernilai det[[1, 0], [0, 1]]=1, sedangkan dengan e3∧e1 bernilai −1. Latihan: Hitung pasangan (ε1+ε2)∧ε3 dengan e2∧(e1+e3) memakai matriks evaluasi dua kali dua.
- **Batas & asumsi:** V=Q³ pada contoh dan r=2; pasangan ditentukan oleh evaluasi dual, bukan oleh pilihan hasil kali dalam.
- **Keterkaitan:** Alat: B29-02A, B29-14D; Pemakai: B29-16B, B29-16C, B29-16E; Orientasi: Penggunaan hasil: Menghitung pasangan dual exterior melalui determinan evaluasi serta menjelaskan perubahan tanda akibat pertukaran faktor. Selanjutnya, hitung pasangan (ε1+ε2)∧ε3 dengan e2∧(e1+e3) memakai matriks evaluasi dua kali dua; Catatan: Baris matriks berasal dari kovektor dan kolom dari vektor, menukar keduanya tanpa penjelasan mengaburkan konvensi.

</details>

<details>
<summary><strong>B. Contraction well-defined</strong></summary>

**Catatan:** Menghapus faktor tengah mempunyai tanda minus sebelum tanda disederhanakan menurut karakteristik field.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan kontraksi pada hasil bagi exterior dan menghitung tanda setiap suku yang dihapus.
- **Poin bahasan:** • memeriksa repeated-slot cancellation; • menurunkan formula ke quotient; • menurunkan grade satu
- **Definisi & notasi:** Kontraksi oleh φ∈V* adalah peta iφ:ΛrV→Λ^(r−1)V yang mengevaluasi satu faktor lalu menghapusnya dengan tanda (−1)^(j−1). Rumus ini harus mematikan relasi alternating. Notasi lokal: iφ:ΛrV→Λ^(r−1)V.
- **Rumus & prosedur:** 1) Pada pure wedge jumlahkan penghapusan slot j dengan coefficient(−1)^(j−1)φ(vj). 2) Repeated-slot input menghasilkan pasangan terms berlawanan sign; karena itu formula turun ke quotient.
- **Contoh & latihan:** Contoh: Kontraksi iε2 pada e1∧e2∧e3 menghasilkan −e1∧e3 karena hanya suku indeks kedua yang bertahan. Latihan: Hitung i_(ε1+ε3)(e1∧e2∧e3) dan periksa hasilnya berada pada Λ²(Q³).
- **Batas & asumsi:** r≥1; untuk derajat nol kontraksi didefinisikan nol dan bukan menghasilkan derajat negatif.
- **Keterkaitan:** Alat: B29-02A, B29-14D, B29-14E, B29-16A; Pemakai: B29-16C, B29-16D, B29-16E; Orientasi: Penggunaan hasil: Menurunkan kontraksi pada hasil bagi exterior dan menghitung tanda setiap suku yang dihapus. Selanjutnya, hitung i_(ε1+ε3)(e1∧e2∧e3) dan periksa hasilnya berada pada Λ²(Q³); Catatan: Menghapus faktor tengah mempunyai tanda minus sebelum tanda disederhanakan menurut karakteristik field.

</details>

<details>
<summary><strong>C. Graded Leibniz contraction</strong></summary>

**Catatan:** Tanda pada suku kedua mengikuti derajat a, bukan derajat b atau derajat hasil kontraksi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan aturan Leibniz kontraksi dengan tanda yang ditentukan derajat faktor kiri.
- **Poin bahasan:** • membagi sum menurut dua blocks; • menghitung sign crossing; • memperoleh iφ(a∧b)=iφ(a)∧b+(−1)^deg a a∧iφ(b)
- **Definisi & notasi:** Aturan Leibniz berderajat untuk kontraksi menyatakan iφ(a∧b)=iφ(a)∧b+(−1)^p a∧iφ(b) bagi a homogen berderajat p. Homogen berarti seluruh sukunya berada pada satu derajat exterior. Notasi lokal: a∈ΛpV, b∈ΛqV.
- **Rumus & prosedur:** 1) Pisahkan removal sum menjadi slot di a dan di b. 2) Slot b melewati p slots sehingga sign tambahan(−1)^p; hasil iφ(a∧b)=iφ(a)∧b+(−1)^p a∧iφ(b).
- **Contoh & latihan:** Contoh: Dengan a=e1∧e2, b=e3 dan φ=ε2, aturan bertanda memberi iφ(a∧b)=−e1∧e3=(iφa)∧b+(−1)²a∧iφb. Latihan: Ambil a=e1, b=e2∧e3 dan φ=ε3, lalu cocokkan kedua sisi aturan Leibniz berderajat.
- **Batas & asumsi:** a dan b homogen ketika tanda (−1)^p dipakai; perluas linear untuk jumlah komponen berderajat berbeda.
- **Keterkaitan:** Alat: B29-02A, B29-14D, B29-16A, B29-16B; Pemakai: B29-16D; Orientasi: Penggunaan hasil: Membuktikan aturan Leibniz kontraksi dengan tanda yang ditentukan derajat faktor kiri. Selanjutnya, ambil a=e1, b=e2∧e3 dan φ=ε3, lalu cocokkan kedua sisi aturan Leibniz berderajat; Catatan: Tanda pada suku kedua mengikuti derajat a, bukan derajat b atau derajat hasil kontraksi.

</details>

<details>
<summary><strong>D. Dua contractions</strong></summary>

**Catatan:** Persamaan 2iφ²=0 saja tidak memaksa iφ²=0 jika 2=0 di field.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan antikomutasi dua kontraksi dan menangani kuadrat kontraksi tanpa asumsi karakteristik keliru.
- **Poin bahasan:** • mengurutkan penghapusan dua index; • pasangan terms beda tanda; • memperoleh iφ iψ+iψ iφ=0
- **Definisi & notasi:** Komposisi dua kontraksi menurunkan derajat dua kali. Identitas iφiψ+iψiφ=0 berasal dari pembatalan dua urutan penghapusan indeks berbeda, sementara iφ²=0 dibuktikan langsung. Notasi lokal: iφ iψ pada wedge basis.
- **Rumus & prosedur:** 1) Untuk setiap dua index terhapus i<j, bandingkan dua urutan removal. 2) Sign-nya opposite; sum iφiψ+iψiφ nol, dan untuk φ=ψ pasangan cancel tanpa membagi2.
- **Contoh & latihan:** Contoh: Pada ω=e1∧e2∧e3, komposisi iε1iε2 memberi −e3 sedangkan iε2iε1 memberi e3 sehingga jumlahnya nol. Latihan: Periksa iε1²(ω)=0 langsung dari rumus penghapusan, tanpa membagi persamaan antikomutasi dengan 2.
- **Batas & asumsi:** Perhitungan contoh atas Q; pembuktian kuadrat nol tidak boleh hanya membagi 2 pada field berkarakteristik dua.
- **Keterkaitan:** Alat: B29-02A, B29-14D, B29-16B, B29-16C; Pemakai: —; Orientasi: Penggunaan hasil: Membuktikan antikomutasi dua kontraksi dan menangani kuadrat kontraksi tanpa asumsi karakteristik keliru. Selanjutnya, periksa iε1²(ω)=0 langsung dari rumus penghapusan, tanpa membagi persamaan antikomutasi dengan 2; Catatan: Persamaan 2iφ²=0 saja tidak memaksa iφ²=0 jika 2=0 di field.

</details>

<details>
<summary><strong>E. Dual matrix minors</strong></summary>

**Catatan:** Transpose pada peta dual tidak berarti seluruh minor harus dihitung dari pasangan indeks terbalik tanpa konvensi basis.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung matriks peta exterior dan peta dualnya dari minor dengan urutan indeks yang konsisten.
- **Poin bahasan:** • mengevaluasi induced map pada dual wedge basis; • memakai determinant submatrices; • memeriksa transpose convention
- **Definisi & notasi:** Matriks exterior ΛrA mempunyai entri determinan submatriks A_I, J untuk himpunan indeks meningkat I, J. Peta dual menarik kovektor melalui komposisi sehingga matriksnya merupakan transpose sesuai basis dual. Notasi lokal: (ΛrA)I, J=det A_I, J.
- **Rumus & prosedur:** 1) Expand image basis wedge berindex J dan ambil coefficient basis I. 2) Signed permutations di expansion memberi minor tersebut; diag(2, 3, 5) pada grade2 memberi 6, 10, 15.
- **Contoh & latihan:** Contoh: Untuk A=diag(2, 3, 5), matriks Λ²A pada basis e12, e13, e23 adalah diag(6, 10, 15), sesuai minor utama ukuran dua. Latihan: Tambahkan entri A12=1 lalu hitung koefisien e13 pada Λ²A(e2∧e3) dari minor baris {1, 3}, kolom {2, 3}.
- **Batas & asumsi:** Basis wedge domain dan kodomain diurutkan sama; field Q dan r=2 pada contoh.
- **Keterkaitan:** Alat: B29-02A, B29-02D, B29-14D, B29-16A, B29-16B; Pemakai: —; Orientasi: Penggunaan hasil: Menghitung matriks peta exterior dan peta dualnya dari minor dengan urutan indeks yang konsisten. Selanjutnya, tambahkan entri A12=1 lalu hitung koefisien e13 pada Λ²A(e2∧e3) dari minor baris {1, 3}, kolom {2, 3}; Catatan: Transpose pada peta dual tidak berarti seluruh minor harus dihitung dari pasangan indeks terbalik tanpa konvensi basis.

</details>

</details>

<details>
<summary><strong>Bab 17: Rank tensor dua faktor</strong></summary>

**Catatan:** Matrix rank berlaku dua faktor, tidak digeneralisasi menjadi teori tensor rank semua order. Definisi Bab: t=Σcij ei⊗fj; matrix C; rank tensor minimum jumlah pure summands. Batas Bab: Hanya order2 finite-dimensional untuk equality dengan matrix rank.

<details>
<summary><strong>A. Outer product coefficients</strong></summary>

**Catatan:** Matrix rank berlaku dua faktor, tidak digeneralisasi menjadi teori tensor rank semua order.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Coefficient matrix v⊗w ialah abᵀ” pada “Outer product coefficients”.
- **Poin bahasan:** • menulis v⊗w sebagai abᵀ; • setiap column dalam span a; • rank≤1
- **Definisi & notasi:** Notasi lokal: v=Σai ei, w=Σbj fj.
- **Rumus & prosedur:** 1) Coefficient matrix v⊗w ialah abᵀ. 2) Semua columns kelipatan a; bila a, b nonzero, pilih bj≠0 untuk memastikan rank1.
- **Contoh & latihan:** (1, 2)⊗ (3, 4) memberi [[3, 4], [6, 8]].
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-05F, B29-08B; Pemakai: B29-17B, B29-17C, B29-17D, B29-17E; Orientasi: Pemeriksaan Bab pada B29-17E; Catatan: Titik verifikasi Bab: Multiplication kiri/kanan invertible tidak mengubah rank, karena image dan kernel dimensinya preserved.

</details>

<details>
<summary><strong>B. Lower bound jumlah summands</strong></summary>

**Catatan:** Matrix rank berlaku dua faktor, tidak digeneralisasi menjadi teori tensor rank semua order.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Contraction V*→W mengirim φ ke Σj φ(vj)wj” pada “Lower bound jumlah summands”.
- **Poin bahasan:** • image contracted map ada span faktor kedua; • rank≤jumlah terms; • memberi bound minimal
- **Definisi & notasi:** Notasi lokal: t=Σj=1..r vj⊗wj.
- **Rumus & prosedur:** 1) Contraction V*→W mengirim φ ke Σj φ(vj)wj. 2) Image berada span(w1, …, wr), jadi rank matrix≤r untuk setiap decomposition.
- **Contoh & latihan:** I2 butuh setidaknya dua pure terms. C=[[1, 0], [0, 1]] rank2 memberi t=e1⊗f1+e2⊗f2, tidak pure. Satu outer product selalu matrix rank≤1. Untuk C=[[1, 2], [2, 4]], factor(1, 2)ᵀ(1, 2) memberi tensor pure.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-08B, B29-17A; Pemakai: B29-17C, B29-17D, B29-17E; Orientasi: Pemeriksaan Bab pada B29-17E; Catatan: Titik verifikasi Bab: Multiplication kiri/kanan invertible tidak mengubah rank, karena image dan kernel dimensinya preserved.

</details>

<details>
<summary><strong>C. Upper bound dari rank factorization</strong></summary>

**Catatan:** Matrix rank berlaku dua faktor, tidak digeneralisasi menjadi teori tensor rank semua order.

**Brief:**
- **Tujuan:** Pembaca mampu memilih s independent columns C sebagai A dan tulis setiap column C dalam koordinat basis itu sebagai B dan memeriksa alasannya pada “Upper bound dari rank factorization”.
- **Poin bahasan:** • memilih basis column space; • menulis C=AB; • menjumlah outer products columns/rows; • memperoleh minimal rank
- **Definisi & notasi:** Notasi lokal: C=AB dengan A rank s.
- **Rumus & prosedur:** 1) Pilih s independent columns C sebagai A dan tulis setiap column C dalam koordinat basis itu sebagai B. 2) C=Σi=1..s Acol_i Brow_i adalah decomposition s pure tensors.
- **Contoh & latihan:** [[1, 2], [2, 4]] pure nonzero. C=[[1, 0], [0, 1]] rank2 memberi t=e1⊗f1+e2⊗f2, tidak pure. Satu outer product selalu matrix rank≤1. Untuk C=[[1, 2], [2, 4]], factor(1, 2)ᵀ(1, 2) memberi tensor pure.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-08B, B29-17A, B29-17B; Pemakai: B29-17D, B29-18A, B29-18B, B29-18C, B29-18D, B29-18E; Orientasi: Pemeriksaan Bab pada B29-17E; Catatan: Titik verifikasi Bab: Multiplication kiri/kanan invertible tidak mengubah rank, karena image dan kernel dimensinya preserved.

</details>

<details>
<summary><strong>D. Perubahan basis dan rank</strong></summary>

**Catatan:** Matrix rank berlaku dua faktor, tidak digeneralisasi menjadi teori tensor rank semua order.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Transform coefficients menjadi P⁻¹C(Q⁻¹)ᵀ menurut convention vector basis” pada “Perubahan basis dan rank”.
- **Poin bahasan:** • mentransformasi coefficients dengan invertible factors; • menjaga rank; • membedakan tensor coordinate dari bilinear form
- **Definisi & notasi:** Notasi lokal: P, Q invertible matrices perubahan basis.
- **Rumus & prosedur:** 1) Transform coefficients menjadi P⁻¹C(Q⁻¹)ᵀ menurut convention vector basis. 2) Multiplication kiri/kanan invertible tidak mengubah rank, karena image dan kernel dimensinya preserved.
- **Contoh & latihan:** Jangan memakai PᵀBP untuk arbitrary V⊗W change tanpa convention.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-08B, B29-17A, B29-17B, B29-17C; Pemakai: —; Orientasi: Pemeriksaan Bab pada B29-17E; Catatan: Titik verifikasi Bab: Multiplication kiri/kanan invertible tidak mengubah rank, karena image dan kernel dimensinya preserved.

</details>

<details>
<summary><strong>E. Order tiga sebagai batas</strong></summary>

**Catatan:** Matrix rank berlaku dua faktor, tidak digeneralisasi menjadi teori tensor rank semua order.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Satu pure triple memberi rank≤1 pada flattening” pada “Order tiga sebagai batas”.
- **Poin bahasan:** • membentuk contraction flattening sebagai lower bound; • tidak menyatakan equality rank semua flattenings; • membatasi syllabus
- **Definisi & notasi:** Notasi lokal: t∈U⊗V⊗W; flattening U*→V⊗W.
- **Rumus & prosedur:** 1) Satu pure triple memberi rank≤1 pada flattening. 2) Decomposition r triples memberi rank flattening≤r; ini hanya lower bound, bukan equality tensor rank umum.
- **Contoh & latihan:** Tidak membangun algoritme general tensor decomposition. C=[[1, 0], [0, 1]] rank2 memberi t=e1⊗f1+e2⊗f2, tidak pure. Satu outer product selalu matrix rank≤1. Untuk C=[[1, 2], [2, 4]], factor(1, 2)ᵀ(1, 2) memberi tensor pure.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-08B, B29-17A, B29-17B; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Rank tensor dua faktor; Catatan: Titik verifikasi Bab: Multiplication kiri/kanan invertible tidak mengubah rank, karena image dan kernel dimensinya preserved.

</details>

</details>

<details>
<summary><strong>Bab 18: Dossier tensor tanpa koordinat tersembunyi</strong></summary>

**Catatan:** Satukan universal map, coefficient dan operasi quotient dengan hypothesis tertulis. Definisi Bab: Semua ruang finite-dimensional atas field k kecuali counterexample yang diberi label. Batas Bab: Tanpa Tor, manifold, metric atau aplikasi medan fisika.

<details>
<summary><strong>A. Dossier map universal</strong></summary>

**Catatan:** Satukan universal map, coefficient dan operasi quotient dengan hypothesis tertulis.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi pada empat basis pairs untuk memperoleh images(e11↦(1, 0), e22↦(0, 1), cross↦0) dan memeriksa alasannya pada “Dossier map universal”.
- **Poin bahasan:** • merancang bilinear map ke k²; • menulis faktor linear pada tensor basis; • memeriksa uniqueness
- **Definisi & notasi:** Notasi lokal: b(x, y)=(x1y1, x2y2).
- **Rumus & prosedur:** 1) Evaluasi pada empat basis pairs untuk memperoleh images(e11↦(1, 0), e22↦(0, 1), cross↦0). 2) Extend linear; uniqueness karena empat tensor basis span.
- **Contoh & latihan:** b(x, y)=(x1y1, x2y2) pada k²×k². Di Q², ambil diagonal bilinear map b(x, y)=(x1y1, x2y2). Faktor tensor mengirim e1⊗f1 ke (1, 0), e2⊗f2 ke (0, 1), dua mixed basis ke0. Kernel span dua mixed tensors dimension2.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04B, B29-04E, B29-15B, B29-17C; Pemakai: B29-18B, B29-18C, B29-18D, B29-18E; Orientasi: Pemeriksaan Bab pada B29-18E; Catatan: Titik verifikasi Bab: Coefficient1 sama det A=2·1−1·1, memverifikasi top action.

</details>

<details>
<summary><strong>B. Dossier tensor bukan pure</strong></summary>

**Catatan:** Satukan universal map, coefficient dan operasi quotient dengan hypothesis tertulis.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Contraction dual basis memberi map dengan matrix I2” pada “Dossier tensor bukan pure”.
- **Poin bahasan:** • mengontraksi t=e1⊗f1+e2⊗f2; • memperoleh identity rank2; • menolak satu-factor decomposition
- **Definisi & notasi:** Notasi lokal: t=e1⊗f1+e2⊗f2.
- **Rumus & prosedur:** 1) Contraction dual basis memberi map dengan matrix I2. 2) det I2=1 sehingga rank2; satu pure tensor rank≤1 tidak mungkin sama t.
- **Contoh & latihan:** Beri sertifikat determinant1. Di Q², ambil diagonal bilinear map b(x, y)=(x1y1, x2y2). Faktor tensor mengirim e1⊗f1 ke (1, 0), e2⊗f2 ke (0, 1), dua mixed basis ke0. Kernel span dua mixed tensors dimension2.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04B, B29-15B, B29-17C, B29-18A; Pemakai: B29-18D, B29-18E; Orientasi: Pemeriksaan Bab pada B29-18E; Catatan: Titik verifikasi Bab: Coefficient1 sama det A=2·1−1·1, memverifikasi top action.

</details>

<details>
<summary><strong>C. Dossier characteristic dua</strong></summary>

**Catatan:** Satukan universal map, coefficient dan operasi quotient dengan hypothesis tertulis.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan dasar dan konsekuensi langkah “Functional ε1⊗ε1 memberi nilai1 pada e1⊗e1 di T²” pada “Dossier characteristic dua”.
- **Poin bahasan:** • memisahkan symmetric, skew, alternating; • menghitung e1² pada tensor dan exterior; • menyebut quotient yang benar
- **Definisi & notasi:** Notasi lokal: k=F2; tensor square dan wedge square.
- **Rumus & prosedur:** 1) Functional ε1⊗ε1 memberi nilai1 pada e1⊗e1 di T². 2) Quotient exterior mematikan e1², sedangkan symmetric quotient tidak; kedua quotients berbeda.
- **Contoh & latihan:** Di F2 tanda minus hilang tetapi diagonal exterior tetap nol.
- **Batas & asumsi:** Field F2 untuk dossier; alternating diagonal tetap wajib.
- **Keterkaitan:** Alat: B29-04B, B29-11E, B29-15B, B29-17C, B29-18A; Pemakai: B29-18E; Orientasi: Pemeriksaan Bab pada B29-18E; Catatan: Titik verifikasi Bab: Coefficient1 sama det A=2·1−1·1, memverifikasi top action.

</details>

<details>
<summary><strong>D. Dossier top action</strong></summary>

**Catatan:** Satukan universal map, coefficient dan operasi quotient dengan hypothesis tertulis.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung (2e1+e2)∧(e1+e2)=(2−1)e12 dan memeriksa alasannya pada “Dossier top action”.
- **Poin bahasan:** • menghitung Λ²A untuk A2×2; • cocokkan determinant; • menjelaskan basis independence scalar
- **Definisi & notasi:** Notasi lokal: A=[[2, 1], [1, 1]].
- **Rumus & prosedur:** 1) Hitung (2e1+e2)∧(e1+e2)=(2−1)e12. 2) Coefficient1 sama det A=2·1−1·1, memverifikasi top action.
- **Contoh & latihan:** A=[[2, 1], [1, 1]] memberi scalar1. Di Q², ambil diagonal bilinear map b(x, y)=(x1y1, x2y2). Faktor tensor mengirim e1⊗f1 ke (1, 0), e2⊗f2 ke (0, 1), dua mixed basis ke0. Kernel span dua mixed tensors dimension2.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04B, B29-15B, B29-17C, B29-18A, B29-18B; Pemakai: B29-18E; Orientasi: Pemeriksaan Bab pada B29-18E; Catatan: Titik verifikasi Bab: Coefficient1 sama det A=2·1−1·1, memverifikasi top action.

</details>

<details>
<summary><strong>E. Peta pemilik materi tensor</strong></summary>

**Catatan:** Satukan universal map, coefficient dan operasi quotient dengan hypothesis tertulis.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan domain tensor V⊗kW dan contraction V*⊗W→Hom(V, W) dan memeriksa alasannya pada “Peta pemilik materi tensor”.
- **Poin bahasan:** • menghubungkan algebraic tensor dengan Buku26 hanya sebagai bekal; • memisahkan contraction dari calculus; • menulis batas hasil
- **Definisi & notasi:** Notasi lokal: Tensor field, balanced module tensor, contraction.
- **Rumus & prosedur:** 1) Tulis domain tensor V⊗kW dan contraction V*⊗W→Hom(V, W). 2) Bedakan scalar balancing field dari module tensor dan data manifold; identifikasi hasil yang sah hanya pada domain yang ditulis.
- **Contoh & latihan:** Serahkan homological tensor ke Buku26 dan tensor calculus ke cabang Calculus.
- **Batas & asumsi:** k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04B, B29-15B, B29-17C, B29-18A, B29-18B, B29-18C, B29-18D; Pemakai: —; Orientasi: Integrasi hasil dan batas Bab: Dossier tensor tanpa koordinat tersembunyi; Catatan: Titik verifikasi Bab: Coefficient1 sama det A=2·1−1·1, memverifikasi top action.

</details>

</details>
