# Aljabar Multilinear dan Tensor: Ruang Dual, Produk Luar, dan Ruang Tensor

## Daftar Bab Buku 29

<details>
<summary><strong>Bab 1: Multilinear bukan linear bersama</strong></summary>

**Catatan:** Batas: bentuk multilinear, ruang dual, produk luar, dan ruang tensor. Aljabar linear dasar di Buku 09–11; kalkulus tensor atas ruang dan koordinat menjadi milik cabang Calculus, serta aplikasi medan fisika menjadi milik bidang Fisika. Uji setiap slot sebelum membangun ruang universal. Definisi Bab: k field, V, W, U finite-dimensional; b:V×W→U bilinear berarti linear pada setiap slot terpisah. Batas Bab: Tidak membangun ulang linear algebra Buku09–11.

<details>
<summary><strong>A. Dua slot terpisah</strong></summary>

**Catatan:** B29-01A (Dua slot terpisah) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.

**Brief:**
- **Tujuan:** Pembaca mampu menguji bilinearitas dengan residual pada masing-masing slot dan menolak uji linearitas gabungan yang tidak sesuai.
- **Poin bahasan:** • memeriksa linearitas b(v, −) dan b(−, w); • skalar keluar dari satu slot; • b(0, w)=0
- **Definisi & notasi:** Peta bilinear ialah fungsi dua masukan v∈V, w∈W yang linear terhadap setiap masukan ketika yang lain ditahan tetap. Notasi b_v adalah fungsi w↦b(v, w). Notasi lokal: b_v(w)=b(v, w), b^w(v)=b(v, w).
- **Rumus & prosedur:** 1) Tetapkan v dan tulis residual Rw=b(v, αw+βw′)−αb(v, w)−βb(v, w′); ekspansi rumus b harus membatalkan setiap suku untuk semua skalar α, β; Pada data Contoh: Bentuk bilinear b pada Q² diberikan b(x, y)=x1y2+2x2y1 sehingga b((1, 2), (3, 4))=16 dan b((2, 4), (3,, hitung kembali nilai 32 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Tetapkan w lalu evaluasi Rv=b(αv+βv′, w)−αb(v, w)−βb(v′, w); simpulkan bilinear hanya jika Rv=Rw=0 identik, termasuk pengujian b(0, w)=b(v, 0)=0; Cocokkan keluaran 32 untuk Contoh: Bentuk bilinear b pada Q² diberikan b(x, y)=x1y2+2x2y1 sehingga b((1, 2), (3, 4))=16 dan b((2, 4), (3, dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Bentuk bilinear b pada Q² diberikan b(x, y)=x1y2+2x2y1 sehingga b((1, 2), (3, 4))=16 dan b((2, 4), (3, 4))=32. Latihan: Tentukan b((1, 2), (0, 1)) lalu periksa linearitas slot kedua pada jumlah (3, 4)+(0, 1).
- **Batas & asumsi:** V=W=Q² pada perhitungan; linearitas setiap slot memakai skalar dalam field yang sama.
- **Keterkaitan:** Alat: —; Pemakai: B29-01B, B29-01C, B29-01D, B29-01E; Orientasi: Memfiksasi satu slot pada B29-01A menjadi tolok untuk uji additivitas gabungan di B29-01B; Catatan: Uji klaim pada Contoh: Bentuk bilinear b pada Q² diberikan b(x, y)=x1y2+2x2y1 sehingga b((1, 2), (3, 4))=16 dan b(( melalui definisi Dua slot terpisah; hitung tanda dan koefisien tiap suku sebelum menyimpulkan.

</details>

<details>
<summary><strong>B. Peta universal bukan linear gabungan</strong></summary>

**Catatan:** B29-01B (Peta universal bukan linear gabungan) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan sifat linear pada ruang hasil kali dengan sifat linear terpisah melalui suku silang.
- **Poin bahasan:** • membandingkan b(v+v′, w+w′); • empat suku muncul; • cross terms tidak hilang
- **Definisi & notasi:** Linearitas gabungan berarti f(u+v)=f(u)+f(v) pada ruang V×W dengan penjumlahan komponen. Bilinearitas tidak mensyaratkan persamaan ini karena kedua slot dapat berubah sekaligus. Notasi lokal: v, v′∈V; w, w′∈W.
- **Rumus & prosedur:** 1) Ekspansi dengan linearitas terpisah memberi b(v+v′, w+w′)=b(v, w)+b(v, w′)+b(v′, w)+b(v′, w′); pertahankan kedua suku silang saat membandingkan penjumlahan pasangan; Pada data Contoh: Peta hasil kali b:Q×Q→Q, b(x, y)=xy, bersifat bilinear tetapi b((1, 0)+(0, 1))=1 sementara b(1, 0)+b(0, hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Kurangkan b(v, w)+b(v′, w′) dan hitung R=b(v, w′)+b(v′, w); pada Q dengan b(x, y)=xy dan semua input 1, R=2≠0, jadi linearitas gabungan gagal; Cocokkan keluaran 0 untuk Contoh: Peta hasil kali b:Q×Q→Q, b(x, y)=xy, bersifat bilinear tetapi b((1, 0)+(0, 1))=1 sementara b(1, 0)+b(0 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Peta hasil kali b:Q×Q→Q, b(x, y)=xy, bersifat bilinear tetapi b((1, 0)+(0, 1))=1 sementara b(1, 0)+b(0, 1)=0. Latihan: Ulangi uji linearitas gabungan pada pasangan (2, 0) dan (0, 3), lalu jelaskan asal selisih 6.
- **Batas & asumsi:** Ruang hasil kali menggunakan operasi komponen; b(x, y)=xy dihitung atas Q, bukan sebagai peta satu variabel.
- **Keterkaitan:** Alat: B29-01A; Pemakai: B29-01E; Orientasi: Kegagalan penjumlahan gabungan tidak membatalkan linearitas per slot, sehingga B29-01C menguji perluasan ke tiga masukan; Catatan: Uji klaim pada Contoh: Peta hasil kali b:Q×Q→Q, b(x, y)=xy, bersifat bilinear tetapi b((1, 0)+(0, 1))=1 sementara b melalui definisi Peta universal bukan linear gabungan; hitung tanda dan koefisien tiap suku sebelum menyimpulkan.

</details>

<details>
<summary><strong>C. Tiga slot</strong></summary>

**Catatan:** B29-01C (Tiga slot) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan peta trilinear dari nilai basis dan membuktikan linearitas tiga slot secara terpisah.
- **Poin bahasan:** • mengembangkan t(v₁+v₂, w, u); • slot lain tetap; • iterasikan ekspansi
- **Definisi & notasi:** Peta trilinear adalah fungsi tiga masukan yang linear pada masing-masing slot dengan dua slot lain tetap. Koefisien t(ei, ej, ek) menentukan seluruh nilai lewat ekspansi basis. Notasi lokal: t:V×W×U→k.
- **Rumus & prosedur:** 1) Nyatakan v=Σi ai ei, w=Σj bj fj, u=Σl cl gl lalu kembangkan slot pertama t(v, w, u)=Σi ai t(ei, w, u), dengan dua slot lainnya tetap dan jumlah hingga; Pada data Contoh: Peta trilinear t:Q²×Q²×Q²→Q, t(x, y, z)=x1y2z1, bernilai 30 pada ((2, 1), (0, 3), (5, 4))., hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Kembangkan slot kedua dan ketiga menjadi t(v, w, u)=Σi, j, l ai bj cl t(ei, fj, gl); periksa masing-masing keluarga koefisien muncul berpangkat satu untuk membuktikan tiga linearitas terpisah; Cocokkan keluaran 1 untuk Contoh: Peta trilinear t:Q²×Q²×Q²→Q, t(x, y, z)=x1y2z1, bernilai 30 pada ((2, 1), (0, 3), (5, 4)). dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Peta trilinear t:Q²×Q²×Q²→Q, t(x, y, z)=x1y2z1, bernilai 30 pada ((2, 1), (0, 3), (5, 4)). Latihan: Ganti z dengan (1, 0)+(4, 4) dan tunjukkan bahwa dua nilai trilinear yang dijumlahkan tetap menghasilkan 30.
- **Batas & asumsi:** Ketiga ruang pada contoh Q²; tiga slot tidak digabung menjadi satu syarat linearitas pada Q⁶.
- **Keterkaitan:** Alat: B29-01A; Pemakai: B29-12A; Orientasi: Pola tiga slot memberi konteks bagi B29-01D untuk menghitung peta dari nilai pada basis; Catatan: Uji klaim pada Contoh: Peta trilinear t:Q²×Q²×Q²→Q, t(x, y, z)=x1y2z1, bernilai 30 pada ((2, 1), (0, 3), (5, 4)). melalui definisi Tiga slot; hitung tanda dan koefisien tiap suku sebelum menyimpulkan.

</details>

<details>
<summary><strong>D. Nilai pada basis</strong></summary>

**Catatan:** B29-01D (Nilai pada basis) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.

**Brief:**
- **Tujuan:** Pembaca mampu merekonstruksi bentuk bilinear secara unik dari tabel nilainya pada pasangan basis.
- **Poin bahasan:** • menulis semua argumen dalam basis; • mengumpulkan product koefisien; • nilai basis menentukan map
- **Definisi & notasi:** Tabel koefisien bilinear adalah keluarga Bij=b(ei, fj) untuk dua basis yang ditentukan. Rumus b(x, y)=Σij xiBijyj memperluas tabel menjadi peta bilinear. Notasi lokal: Bij=b(ei, fj).
- **Rumus & prosedur:** 1) Tetapkan Bij=b(ei, fj), lalu substitusi x=Σi xi ei, y=Σj yj fj agar ekspansi bilinear memberi b(x, y)=Σi, j xi Bij yj; cocokkan ukuran matriks dengan dua basis input; Pada data Contoh: Dengan basis standar Q², matriks nilai bilinear B=[[1, 2], [0, 3]] memberi b((2, 1), (1, 4))=30 melalu, hitung kembali nilai 30 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Evaluasi kembali pada x=ei, y=fj untuk memperoleh Bij=b(ei, fj); jika seluruh Bij=0 maka ekspansi identik nol, dan sebaliknya b=0 memaksa setiap koefisien basis nol; Cocokkan keluaran 30 untuk Contoh: Dengan basis standar Q², matriks nilai bilinear B=[[1, 2], [0, 3]] memberi b((2, 1), (1, 4))=30 melalu dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Dengan basis standar Q², matriks nilai bilinear B=[[1, 2], [0, 3]] memberi b((2, 1), (1, 4))=30 melalui xᵀBy. Latihan: Cari b((0, 1), (5, 2)) hanya dari empat nilai basis, kemudian ubah B22 menjadi 0 dan hitung perbedaannya.
- **Batas & asumsi:** Basis domain kiri dan kanan harus disebut sebelum tabel B ditafsirkan; x, y adalah vektor kolom.
- **Keterkaitan:** Alat: B29-01A; Pemakai: B29-01E; Orientasi: Data basis di B29-01D menyediakan uji konkret bagi residual nonzero yang dipakai B29-01E; Catatan: Uji klaim pada Contoh: Dengan basis standar Q², matriks nilai bilinear B=[[1, 2], [0, 3]] memberi b((2, 1), (1, 4)) melalui definisi Nilai pada basis; hitung tanda dan koefisien tiap suku sebelum menyimpulkan.

</details>

<details>
<summary><strong>E. Sertifikat kegagalan multilinear</strong></summary>

**Catatan:** B29-01E (Sertifikat kegagalan multilinear) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: k adalah medan; peta diuji pada ruang berhingga atas k, sedangkan kegagalan memakai fungsi bernilai skalar yang dicantumkan.

**Brief:**
- **Tujuan:** Pembaca mampu menyajikan satu sertifikat numerik yang sah untuk membantah klaim multilinearitas.
- **Poin bahasan:** • mencari satu slot nonlinear; • memilih input yang melanggar additivity; • menyatakan field
- **Definisi & notasi:** Sertifikat kegagalan bilinearitas ialah pilihan masukan dan skalar yang membuat salah satu residual linearitas tidak nol. Residual r mengukur selisih nilai fungsi dengan nilai yang diwajibkan aksioma. Notasi lokal: r(x, x′; y)=b(x+x′, y)−b(x, y)−b(x′, y).
- **Rumus & prosedur:** 1) Pada Q gunakan b(x, y)=x²y dan bekukan y=1; bandingkan b(1+1, 1)=4 dengan b(1, 1)+b(1, 1)=2 untuk menguji aditivitas slot pertama pada input terdefinisi; Pada data c(3, 3)−c(1, 3)−c(2, 3)=12, hitung kembali nilai 12 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Hitung residual 4−2=2≠0 di Q lalu simpulkan slot pertama bukan linear; satu pelanggaran cukup membantah bilinearitas walaupun b(x, −) linear untuk setiap x tetap; Cocokkan keluaran 12 untuk c(3, 3)−c(1, 3)−c(2, 3)=12 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk c(x, y)=x²y di Q, residual penjumlahan slot pertama pada (1, 2; 3) adalah c(3, 3)−c(1, 3)−c(2, 3)=12. Latihan: Uji residual homogenitas c(2x, y)−2c(x, y) pada x=y=1 dan jelaskan mengapa satu kegagalan sudah cukup.
- **Batas & asumsi:** Field Q untuk c(x, y)=x²y; pada F2 fungsi x² sama dengan x sehingga saksi ini tidak dipindahkan langsung.
- **Keterkaitan:** Alat: B29-01A, B29-01B, B29-01D; Pemakai: —; Orientasi: Residual di B29-01E menunjukkan mengapa slot harus diperiksa terpisah; B29-02A beralih ke alat koordinat untuk evaluasi; Catatan: Uji data c(3, 3)−c(1, 3)−c(2, 3)=12 memakai definisi Sertifikat kegagalan multilinear; hitungan eksak harus memberi 12.

</details>

</details>

<details>
<summary><strong>Bab 2: Dual untuk evaluasi</strong></summary>

**Catatan:** Dual dipakai sebagai alat koefisien tensor, bukan pengulangan kursus dual. Definisi Bab: V*=Homk(V, k); basis ei dan dual εi dengan εi(ej)=δij. Batas Bab: Dimensi hingga untuk identifikasi double dual onto.

<details>
<summary><strong>A. Mengekstrak koordinat</strong></summary>

**Catatan:** B29-02A (Mengekstrak koordinat) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.

**Brief:**
- **Tujuan:** Pembaca mampu mengekstrak dan merekonstruksi koordinat vektor melalui basis dual serta membuktikan keunikan koefisiennya.
- **Poin bahasan:** • menerapkan εi pada jumlah basis; • memakai delta Kronecker; • memperoleh koefisien tunggal
- **Definisi & notasi:** Fungsional koordinat terhadap suatu basis adalah peta linear yang mengembalikan koefisien satu anggota basis dalam ekspansi unik setiap vektor. Notasi lokal: εi(ej)=δij dan εi(Σj aj ej)=ai.
- **Rumus & prosedur:** 1) Untuk v=Σj aj ej, gunakan linearitas εi agar εi(v)=Σj aj εi(ej)=Σj aj δij; periksa bahwa semua suku kecuali j=i lenyap; Pada data Contoh: Di Q³ dengan basis standar, v=5e1−7e2+2e3 mempunyai ε2(v)=−7 dan 2ε1(v)+ε3(v)=12., hitung kembali nilai 12 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Kumpulkan nilai ai=εi(v) pada seluruh indeks lalu bentuk kembali Σi εi(v)ei=v; jika semua evaluasi nol maka seluruh koefisien nol dan v=0; Cocokkan keluaran 12 untuk Contoh: Di Q³ dengan basis standar, v=5e1−7e2+2e3 mempunyai ε2(v)=−7 dan 2ε1(v)+ε3(v)=12. dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Di Q³ dengan basis standar, v=5e1−7e2+2e3 mempunyai ε2(v)=−7 dan 2ε1(v)+ε3(v)=12. Latihan: Tentukan koordinat w jika ε1(w)=−2, ε2(w)=4, ε3(w)=1, lalu hitung (ε1−3ε3)(w).
- **Batas & asumsi:** V=Q³ untuk angka contoh; secara umum basis e1, …, en pada ruang berdimensi hingga atas satu field k ditetapkan sebelum εi didefinisikan.
- **Keterkaitan:** Alat: —; Pemakai: B29-02B, B29-02C, B29-02D, B29-03E, B29-05A, B29-05B, B29-05E, B29-08A, B29-09A, B29-16A; Orientasi: Koordinat dual yang diekstrak di B29-02A mendefinisikan evaluasi bilinear yang diuji di B29-02B; Catatan: Uji klaim pada Contoh: Di Q³ dengan basis standar, v=5e1−7e2+2e3 mempunyai ε2(v)=−7 dan 2ε1(v)+ε3(v)=12. melalui definisi Mengekstrak koordinat; hitung tanda dan koefisien tiap suku sebelum menyimpulkan.

</details>

<details>
<summary><strong>B. Evaluasi dua arah</strong></summary>

**Catatan:** B29-02B (Evaluasi dua arah) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dua linearitas pasangan evaluasi sambil menjaga tipe vektor, kovektor, dan nilai scalar tetap terpisah.
- **Poin bahasan:** • membentuk ev:V*×V→k; • memeriksa dua linearitas; • membedakan domain dan codomain
- **Definisi & notasi:** Pasangan evaluasi adalah peta bilinear dari ruang dual dan ruang asal yang menerapkan suatu fungsional linear kepada sebuah vektor. Notasi lokal: ev:V*×V→k, ev(φ, v)=φ(v).
- **Rumus & prosedur:** 1) Untuk φ, ψ∈V* dan a, b∈k, hitung ev(aφ+bψ, v)=(aφ+bψ)(v)=aφ(v)+bψ(v), sehingga slot kovektor linear dengan v tetap; Pada data Contoh: Di Q², φ=2ε1−ε2 dan v=3e1+5e2 memberi ev(φ, v)=1, sedangkan ev(3φ, v)=3., hitung kembali nilai 3 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Dengan φ tetap, terapkan linearitas φ pada av+bw untuk memperoleh ev(φ, av+bw)=aφ(v)+bφ(w); kedua residual nol membuktikan bilinearitas evaluasi; Cocokkan keluaran 3 untuk Contoh: Di Q², φ=2ε1−ε2 dan v=3e1+5e2 memberi ev(φ, v)=1, sedangkan ev(3φ, v)=3. dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Di Q², φ=2ε1−ε2 dan v=3e1+5e2 memberi ev(φ, v)=1, sedangkan ev(3φ, v)=3. Latihan: Ambil ψ=ε1+ε2 dan w=e1−e2, lalu periksa linearitas kedua slot pada ev(φ+ψ, v+w).
- **Batas & asumsi:** V=Q² dalam contoh; untuk pembuktian, V adalah ruang vektor atas k dan V*=Hom_k(V, k), tanpa memilih hasil kali dalam.
- **Keterkaitan:** Alat: B29-02A; Pemakai: B29-02C, B29-02D, B29-02E; Orientasi: Linearitas evaluasi di B29-02B menjadi isi peta kanonik J pada B29-02C; Catatan: Uji klaim pada Contoh: Di Q², φ=2ε1−ε2 dan v=3e1+5e2 memberi ev(φ, v)=1, sedangkan ev(3φ, v)=3. melalui definisi Evaluasi dua arah; hitung tanda dan koefisien tiap suku sebelum menyimpulkan.

</details>

<details>
<summary><strong>C. Double dual kanonik</strong></summary>

**Catatan:** B29-02C (Double dual kanonik) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan peta evaluasi menuju dual ganda injektif dan mengidentifikasi peran dimensi hingga dalam kesimpulan bijektif.
- **Poin bahasan:** • mengirim v ke evaluasi pada v; • membuktikan injeksi memakai dual basis; • memakai dimensi untuk onto
- **Definisi & notasi:** Peta kanonik menuju dual ganda mengirim setiap vektor menjadi fungsional pada ruang dual yang mengevaluasi kovektor di vektor tersebut. Notasi lokal: J:V→V**, J(v)(φ)=φ(v).
- **Rumus & prosedur:** 1) Verifikasi J(av+bw)(φ)=aφ(v)+bφ(w) bagi setiap φ∈V* sehingga J linear; jika J(v)=0, evaluasi pada setiap εi untuk memperoleh seluruh koordinat v nol; Pada data Contoh: Untuk V=Q² dan v=2e1−e2, J(v)(3ε1+4ε2)=2 karena 3·2+4·(−1)=2., hitung kembali nilai 2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Simpulkan ker J={0}; untuk dim V=n<∞ gunakan dim V**=n dan peringkat-nullity sehingga peringkat J=n dan J surjektif, tanpa menggunakan dimensi pada langkah injeksi; Cocokkan keluaran 2 untuk Contoh: Untuk V=Q² dan v=2e1−e2, J(v)(3ε1+4ε2)=2 karena 3·2+4·(−1)=2. dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk V=Q² dan v=2e1−e2, J(v)(3ε1+4ε2)=2 karena 3·2+4·(−1)=2. Latihan: Hitung J(e1+3e2)(ε1−ε2) lalu tentukan kernel J melalui evaluasi pada ε1 dan ε2.
- **Batas & asumsi:** V berdimensi hingga atas field k untuk kesimpulan J bijektif; contoh numerik memakai Q² dan basis standar beserta basis dualnya.
- **Keterkaitan:** Alat: B29-02A, B29-02B; Pemakai: —; Orientasi: Kernel J di B29-02C diperiksa melalui kovektor basis, sedangkan B29-02D memakai dualisasi untuk membalik arah peta; Catatan: Uji klaim pada Contoh: Untuk V=Q² dan v=2e1−e2, J(v)(3ε1+4ε2)=2 karena 3·2+4·(−1)=2. melalui definisi Double dual kanonik; hitung tanda dan koefisien tiap suku sebelum menyimpulkan.

</details>

<details>
<summary><strong>D. Transposisi sebagai pullback</strong></summary>

**Catatan:** B29-02D (Transposisi sebagai pullback) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung peta dual dari matriks dan membuktikan bahwa dualisasi membalik urutan komposisi.
- **Poin bahasan:** • mendefinisikan f*(ψ)=ψ∘f; • menukar urutan komposisi; • memakai basis dual
- **Definisi & notasi:** Peta dual suatu transformasi linear adalah prapenyusunan kovektor kodomain dengan transformasi itu, sehingga arah domain dan kodomain berbalik. Notasi lokal: f*:W*→V*, f*(ψ)=ψ∘f.
- **Rumus & prosedur:** 1) Untuk f:V→W dan ψ∈W*, hitung f*(ψ)(v)=ψ(f(v)); jika matriks f adalah A, evaluasi pada anggota basis memberi matriks f* sama Aᵀ terhadap basis dual terkait; Pada data Contoh: Jika f:Q²→Q² bermatriks [[1, 2], [0, 3]], maka f*(ε2)=3ε2 dan f*(ε1)=ε1+2ε2., hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Untuk g:W→U dan χ∈U*, evaluasi (g∘f)*(χ)(v)=χ(g(f(v)))=f*(g*(χ))(v); kesamaan seluruh evaluasi membuktikan (g∘f)*=f*∘g*; Cocokkan keluaran 1 untuk Contoh: Jika f:Q²→Q² bermatriks [[1, 2], [0, 3]], maka f*(ε2)=3ε2 dan f*(ε1)=ε1+2ε2. dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Jika f:Q²→Q² bermatriks [[1, 2], [0, 3]], maka f*(ε2)=3ε2 dan f*(ε1)=ε1+2ε2. Latihan: Hitung f*(2ε1−ε2), kemudian periksa nilainya pada v=e1+e2 dengan evaluasi sesudah f.
- **Batas & asumsi:** V, W, U berdimensi hingga atas field k untuk penyajian matriks; pada contoh seluruh ruang Q² dan matriks memakai koordinat kolom.
- **Keterkaitan:** Alat: B29-02A, B29-02B; Pemakai: B29-16E; Orientasi: Pullback pada B29-02D membedakan peta linear dual dari identifikasi tambahan yang dibahas B29-02E; Catatan: Uji klaim pada Contoh: Jika f:Q²→Q² bermatriks [[1, 2], [0, 3]], maka f*(ε2)=3ε2 dan f*(ε1)=ε1+2ε2. melalui definisi Transposisi sebagai pullback; hitung tanda dan koefisien tiap suku sebelum menyimpulkan.

</details>

<details>
<summary><strong>E. Pairing versus inner product</strong></summary>

**Catatan:** B29-02E (Pairing versus inner product) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi hingga atas k untuk basis dual dan kesimpulan berdimensi; contoh koordinat memakai Q dan basis standar.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan dual linear kompleks dari identifikasi melalui bentuk Hermitian dan menunjukkan ketergantungan identifikasi itu pada data tambahan.
- **Poin bahasan:** • membedakan V* dengan V; • tanpa metric tidak ada identifikasi pilihan bebas; • complex dual linear bukan conjugate-linear
- **Definisi & notasi:** Bentuk Hermitian kompleks adalah fungsi dua vektor yang konjugat-linear pada slot pertama, linear pada slot kedua, dan simetris setelah konjugasi. Notasi lokal: h(av, w)=conj(a)h(v, w), sedangkan φ(av)=aφ(v) untuk φ∈V*.
- **Rumus & prosedur:** 1) Pada V=C dengan h(v, w)=conj(v)w, hitung h(iv, w)=−i h(v, w), lalu bandingkan dengan φ(iv)=iφ(v) bagi fungsional linear φ; tanda membedakan dua jenis linearitas; Pada data Contoh: Dengan h(v, w)=conj(v)w pada C, h(i, 1)=−i tetapi φ(i)=i untuk φ(z)=z, sehingga kedua aturan memberi t, hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Definisikan R(v)(w)=h(v, w); periksa R(av)=conj(a)R(v), sehingga R:V→V* konjugat-linear dan memakai pilihan h, berbeda dari peta linear kanonik J:V→V**; Cocokkan keluaran 1 untuk Contoh: Dengan h(v, w)=conj(v)w pada C, h(i, 1)=−i tetapi φ(i)=i untuk φ(z)=z, sehingga kedua aturan memberi t dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Dengan h(v, w)=conj(v)w pada C, h(i, 1)=−i tetapi φ(i)=i untuk φ(z)=z, sehingga kedua aturan memberi tanda berlawanan. Latihan: Ganti h dengan h2(v, w)=2conj(v)w dan hitung perubahan kovektor R(1).
- **Batas & asumsi:** V=C pada perhitungan; h positif definit dengan konvensi konjugat-linear pada slot pertama. Identifikasi R memerlukan bentuk h yang dipilih.
- **Keterkaitan:** Alat: B29-02B; Pemakai: —; Orientasi: Ketergantungan Hermitian pada B29-02E menegaskan bahwa konstruksi berikutnya harus memakai definisi tensor, bukan identifikasi inner product; Catatan: Uji klaim pada Contoh: Dengan h(v, w)=conj(v)w pada C, h(i, 1)=−i tetapi φ(i)=i untuk φ(z)=z, sehingga kedua aturan melalui definisi Pairing versus inner product; hitung tanda dan koefisien tiap suku sebelum menyimpulkan.

</details>

</details>

<details>
<summary><strong>Bab 3: Konstruksi tensor melalui quotient</strong></summary>

**Catatan:** Relasi bilinear dipaksakan sebelum memakai simbol tensor. Definisi Bab: F=k^(V×W) free vector space, N span relasi additivity dan scalar balancing; T=F/N. Batas Bab: Free space dapat infinite meskipun hasil tensor finite-dimensional.

<details>
<summary><strong>A. Generator formal</strong></summary>

**Catatan:** B29-03A (Generator formal) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.

**Brief:**
- **Tujuan:** Membedakan kombinasi simbol bebas dari relasi bilinear yang baru diberlakukan setelah mengambil hasil bagi.
- **Poin bahasan:** • memberi simbol [v, w] independen di F; • membedakan simbol dan pasangan; • mendefinisikan finite support
- **Definisi & notasi:** Ruang vektor bebas atas pasangan masukan mempunyai satu vektor basis formal untuk setiap pasangan, tanpa relasi linear tambahan antarpasangan berbeda.
- **Rumus & prosedur:** 1) Bentuk vektor berhingga Σci[vi, wi] di F; Pada data 2[e1,f1]−[e2,f2], hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Evaluasi sebuah fungsional yang bernilai berbeda pada [v+v′, w] dan [v, w]+[v′, w]; kesamaan baru dipaksakan modulo N; Cocokkan keluaran 1 untuk 2[e1,f1]−[e2,f2] dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Di F, x=2[e1,f1]−[e2,f2] memiliki dua generator formal berbeda dan jumlah koefisien 2+(−1)=1. Latihan: Tuliskan dukungan hingga untuk y=3[e1,f2]+[e2,f1] dan nyatakan mengapa belum ada relasi tensor yang memindah faktor skalar
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: —; Pemakai: B29-03B, B29-03C; Orientasi: Simbol bebas di B29-03A menahan semua relasi, lalu B29-03B memaksa relasi aditif pada satu slot; Catatan: Substitusikan 2[e1,f1]−[e2,f2] ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Relasi penjumlahan</strong></summary>

**Catatan:** B29-03B (Relasi penjumlahan) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.

**Brief:**
- **Tujuan:** Menurunkan aditivitas kedua slot dari generator subruang relasi melalui peta hasil bagi.
- **Poin bahasan:** • memasukkan [v+v′, w]−[v, w]−[v′, w] ke N; • melakukan pada slot kedua; • menurunkan additivity quotient
- **Definisi & notasi:** Relasi aditivitas tensor adalah vektor pembangun subruang relasi yang menyamakan simbol jumlah pada satu slot dengan jumlah simbol terpisah.
- **Rumus & prosedur:** 1) Karena r∈N, proyeksi q memberi q(r)=0; Pada data q([e1+e2,f1]), hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Tulis q([v, w])=v⊗w untuk memperoleh aditivitas; ulangi relasi slot kedua; Cocokkan keluaran 1 untuk q([e1+e2,f1]) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pada hasil bagi, q([e1+e2,f1])=e1⊗f1+e2⊗f1 sehingga koefisien e2⊗f1 ialah 1+0=1. Latihan: Turunkan relasi yang sama untuk q([e1−e2,f1]) dan periksa koefisien kedua kelas basis
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-03A; Pemakai: B29-03D; Orientasi: Relasi aditif B29-03B belum memindahkan skalar, sehingga B29-03C menambahkan penyeimbangan; Catatan: Substitusikan q([e1+e2,f1]) ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Balancing scalar</strong></summary>

**Catatan:** B29-03C (Balancing scalar) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.

**Brief:**
- **Tujuan:** Membuktikan pemindahan skalar antarslot tanpa menganggap simbol bebas telah memenuhi relasi tersebut.
- **Poin bahasan:** • memaksa [av, w]−a[v, w] dan[v, aw]−a[v, w]; • menurunkan av⊗w=v⊗aw; • membedakan scalar dengan tensor
- **Definisi & notasi:** Relasi penyeimbangan skalar mengidentifikasi perkalian skalar pada masing-masing slot dengan perkalian skalar pada simbol tensor di ruang hasil bagi.
- **Rumus & prosedur:** 1) hasil bagi mematikan [av, w]−a[v, w] dan [v, aw]−a[v, w]; Pada data q([2e1,3f1]), hitung kembali nilai 6 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Samakan kedua citra a[v, w] sehingga av⊗w=v⊗aw; Cocokkan keluaran 6 untuk q([2e1,3f1]) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Relasi skalar memberi q([2e1,3f1])=6(e1⊗f1) karena 2·3=6. Latihan: Hitung kelas q([−2e2,4f1]) melalui penyeimbangan skalar pada dua slot
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-03A; Pemakai: B29-03D; Orientasi: Dua jenis relasi B29-03C dan B29-03B dipakai B29-03D untuk membuktikan peta kanonik bilinear; Catatan: Substitusikan q([2e1,3f1]) ke definisi dan hitung hasil 6 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Peta quotient bilinear</strong></summary>

**Catatan:** B29-03D (Peta quotient bilinear) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.

**Brief:**
- **Tujuan:** Memeriksa bilinearitas peta kanonik dan membuktikan bahwa tensor murni merentang kodomainnya.
- **Poin bahasan:** • mendefinisikan τ(v, w)=[v, w]+N; • memeriksa empat relasi; • membuktikan pure tensors span
- **Definisi & notasi:** Peta tensor kanonik mengirim pasangan vektor ke kelas simbol formalnya dalam hasil bagi oleh seluruh relasi penjumlahan dan skalar.
- **Rumus & prosedur:** 1) Terapkan q pada empat jenis pembangkit relasi N; Pada data r=[e1+e2,f1]−[e1,f1]−[e2,f1], hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Keempat hasil nol membuktikan τ bilinear; q surjective membuat tensor murni rentangan T; Cocokkan keluaran 0 untuk r=[e1+e2,f1]−[e1,f1]−[e2,f1] dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk r=[e1+e2,f1]−[e1,f1]−[e2,f1] di N, koefisien q(r) adalah 1+1−2=0. Latihan: Uji satu relasi penyeimbangan skalar dengan q dan jelaskan mengapa empat keluarga pembangkit harus diperiksa
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-03B, B29-03C; Pemakai: B29-03E, B29-04A, B29-04B, B29-05A; Orientasi: Setelah peta quotient di B29-03D terdefinisi, B29-03E menguji apakah kelas tertentu benar-benar nol; Catatan: Substitusikan r=[e1+e2,f1]−[e1,f1]−[e2,f1] ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>E. Kelas nol versus simbol nol</strong></summary>

**Catatan:** B29-03E (Kelas nol versus simbol nol) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi.

**Brief:**
- **Tujuan:** Membedakan nol di ruang bebas dan hasil bagi dengan fungsional yang turun melalui relasi.
- **Poin bahasan:** • mengenali kombinasi relasi dalam kernel; • tidak membatalkan tensor sembarang; • memakai evaluasi linear sebagai saksi nonzero
- **Definisi & notasi:** Kelas tensor nol berarti simbol formal terletak dalam subruang relasi, bukan berarti simbol tersebut merupakan vektor nol pada ruang bebas.
- **Rumus & prosedur:** 1) peta ε1(v)η1(w) bilinear, maka turun melalui hasil bagi; Pada data (ε1⊗η1)(e1⊗f1), hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Nilainya pada e1⊗f1 adalah 1, jadi kelas itu bukan nol; Cocokkan keluaran 1 untuk (ε1⊗η1)(e1⊗f1) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Fungsional ε1⊗η1 turun ke hasil bagi dan memberi (ε1⊗η1)(e1⊗f1)=1·1=1. Latihan: Tentukan apakah kelas e1⊗f2 terdeteksi oleh ε1⊗η1 atau memerlukan fungsional dual lain
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; F adalah ruang vektor bebas atas pasangan V×W dan N hanya memuat relasi yang disebut; belum ada relasi modul atau topologi. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-03D; Pemakai: —; Orientasi: Fungsional pendeteksi di B29-03E menjadi alat untuk memastikan faktor universal pada B29-04A tidak kehilangan informasi; Catatan: Substitusikan (ε1⊗η1)(e1⊗f1) ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

</details>

<details>
<summary><strong>Bab 4: Universal property dan keunikan</strong></summary>

**Catatan:** Isomorfisme unik berarti kompatibel dengan peta universal. Definisi Bab: b bilinear, V⊗W=T, τ:V×W→T; b̃:T→U linear dengan b̃τ=b. Batas Bab: Tidak menyebut setiap isomorfisme antara dua ruang sebagai unik.

<details>
<summary><strong>A. Menurunkan map dari free space</strong></summary>

**Catatan:** B29-04A (Menurunkan map dari free space) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.

**Brief:**
- **Tujuan:** Mengonstruksi faktor linear serta membuktikan nilainya tidak bergantung pada wakil kelas hasil bagi.
- **Poin bahasan:** • memperluas b pada generator; • membuktikan N dalam kernel; • mendapat b̃ pada quotient
- **Definisi & notasi:** Faktor linear suatu peta bilinear adalah peta pada hasil bagi tensor yang nilainya kompatibel dengan peta bilinear pada seluruh pasangan masukan.
- **Rumus & prosedur:** 1) Tetapkan B([v, w])=b(v, w); tiap pembangkit N dievaluasi nol karena bilinearitas; Pada data b((2,1), (3,4)), hitung kembali nilai 10 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Definisikan b̃(qx)=B(x); jika qx=qx′, x−x′∈N menjamin nilainya sama; Cocokkan keluaran 10 untuk b((2,1), (3,4)) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk b(x,y)=x1y1+x2y2, nilai b((2,1), (3,4))=2·3+1·4=10. Latihan: Periksa bahwa b(x,y)=x1y1+x2y2 mematikan setiap relasi N sebelum mendefinisikan faktor linear
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-03D; Pemakai: B29-04C, B29-04D, B29-04E, B29-18A; Orientasi: Peta yang turun pada B29-04A menyediakan kandidat faktor yang keunikannya dibuktikan di B29-04B; Catatan: Substitusikan b((2,1), (3,4)) ke definisi dan hitung hasil 10 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Keunikan faktor</strong></summary>

**Catatan:** B29-04B (Keunikan faktor) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.

**Brief:**
- **Tujuan:** Menurunkan kesamaan dua faktor dari kesamaan komposisinya dengan peta tensor kanonik.
- **Poin bahasan:** • memakai pure tensors sebagai spanning set; • dua faktor sepakat pada generator; • menyimpulkan sama di semua T
- **Definisi & notasi:** Keunikan faktor tensor menyatakan dua peta linear yang sama pada semua tensor murni harus sama pada seluruh ruang yang direntangnya.
- **Rumus & prosedur:** 1) Tulis t=Σciτ(vi, wi); Pada data e1⊗f1+e2⊗f2, hitung kembali nilai 3 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Hitung (f−g)t=Σci(fτ−gτ)(vi, wi)=0, sehingga f=g; Cocokkan keluaran 3 untuk e1⊗f1+e2⊗f2 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Jika b(x,y)=x1y1+2x2y2, faktor pada e1⊗f1+e2⊗f2 bernilai 1+2=3. Latihan: Bandingkan dua calon faktor pada tensor murni e1⊗f2 yang tidak muncul di jumlah tersebut
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-03D; Pemakai: B29-04C, B29-04E; Orientasi: Rentangan tensor murni pada B29-04B menjadi argumen untuk membandingkan dua pasangan universal di B29-04C; Catatan: Substitusikan e1⊗f1+e2⊗f2 ke definisi dan hitung hasil 3 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Keunikan pasangan universal</strong></summary>

**Catatan:** B29-04C (Keunikan pasangan universal) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.

**Brief:**
- **Tujuan:** Membuktikan dua peta pembanding universal saling invers melalui keunikan faktor, bukan melalui kesamaan dimensi saja.
- **Poin bahasan:** • membangun j:T→T′ dan j′:T′→T; • j′jτ=τ dan jj′τ′=τ′; • uniqueness memberi kedua identitas
- **Definisi & notasi:** Pasangan universal terdiri dari objek tensor beserta peta bilinearnya, dan dua pasangan universal dihubungkan isomorfisme tunggal yang menghormati kedua peta.
- **Rumus & prosedur:** 1) Faktorkan τ′ melalui τ dan τ melalui τ′ untuk memperoleh j, j′; Pada data 2τ(e1,f1), hitung kembali nilai 2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) j′jτ=τ dan jj′τ′=τ′; keunikan faktor masing-masing memberi kedua identitas; Cocokkan keluaran 2 untuk 2τ(e1,f1) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk pasangan universal, komposisi j′j mempertahankan 2τ(e1,f1) dengan koefisien 2·1=2. Latihan: Tulis tipe domain dan kodomain kedua komposisi sebelum menerapkan keunikan faktor
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04A, B29-04B; Pemakai: —; Orientasi: Isomorfisme unik B29-04C memberi dasar bagi B29-04D untuk mendefinisikan peta tensor baru dari aturan bilinear; Catatan: Substitusikan 2τ(e1,f1) ke definisi dan hitung hasil 2 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Memakai universal property untuk definisi</strong></summary>

**Catatan:** B29-04D (Memakai universal property untuk definisi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.

**Brief:**
- **Tujuan:** Pembaca mampu mendefinisikan peta pada tensor melalui universal property dan membuktikan kebebasannya dari presentasi tensor.
- **Poin bahasan:** • memulai dengan bilinear formula; • menyebut codomain; • baru menyatakan linear extension
- **Definisi & notasi:** Universal property tensor mengubah peta bilinear dari V×W menjadi peta linear tunggal pada V⊗W. Formula pada simbol murni sah hanya setelah bilinearitas masukan dipastikan. Notasi lokal: F(v, w)=f(v)⊗g(w).
- **Rumus & prosedur:** 1) Linearitas f, g dan penyeimbangan tensor target membuat F bilinear; Pada data 2·3=6, hitung kembali nilai 6 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Sifat universal memberi satu peta linear L dengan L(v⊗w)=F(v, w); jangan mendefinisikannya pada dekomposisi yang belum terbukti bebas; Cocokkan keluaran 6 untuk 2·3=6 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Jika f:Q→Q, f(x)=2x dan g:Q→Q, g(y)=3y, faktor tensor mengirim 1⊗1 ke 6(1⊗1) karena 2·3=6. dengan klaim akhir 2·3=6. Latihan: Hitung citra 4⊗5 dan buktikan peta (x,y)↦f(x)⊗g(y) bilinear.
- **Batas & asumsi:** f, g linear atas field Q pada contoh; nilai simbol murni harus kompatibel relasi tensor.
- **Keterkaitan:** Alat: B29-04A; Pemakai: B29-06A, B29-07A, B29-07B, B29-07C, B29-07D, B29-10A, B29-10C, B29-12E; Orientasi: Konstruksi B29-04D memisahkan keberadaan faktor dari keunikannya, pembedaan yang diuji B29-04E; Catatan: Uji data 2·3=6 memakai definisi Memakai universal property untuk definisi; hitungan eksak harus memberi 6.

</details>

<details>
<summary><strong>E. Membedakan existence dan uniqueness</strong></summary>

**Catatan:** B29-04E (Membedakan existence dan uniqueness) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Universal property dibaca dalam kategori ruang vektor atas k; existence memerlukan bilinearitas dan uniqueness memerlukan rentangan tensor murni.

**Brief:**
- **Tujuan:** Pembaca mampu memisahkan syarat existence dan uniqueness pada objek universal melalui counterexample bertipe benar.
- **Poin bahasan:** • memisahkan pembentukan quotient dan penentuan map; • menguji pasangan palsu; • menjelaskan mengapa T=0 gagal umum
- **Definisi & notasi:** Pasangan universal terdiri dari ruang T dan peta bilinear τ sedemikian sehingga setiap b mempunyai tepat satu faktor linear T→U. Kata tepat satu memuat dua kewajiban, yaitu adanya faktor dan keunikannya. Notasi lokal: τ0:k×k→0.
- **Rumus & prosedur:** 1) Andaikan τ0 universal lalu faktor b(x, y)=xy melalui0; Pada data b(1,1)=1, hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Setiap map0→k bernilai0, berlawanan dengan b(1,1)=1; existence objek universal bukan hanya klaim keunikan; Cocokkan keluaran 1 untuk b(1,1)=1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Objek nol tidak universal bagi b:Q×Q→Q, b(x, y)=xy karena setiap peta linear dari 0 bernilai nol tetapi b(1,1)=1. Latihan: Jelaskan mengapa uniqueness faktor melalui 0 dapat berlaku tanpa existence, dengan memakai b yang sama.
- **Batas & asumsi:** Counterexample atas Q dengan U=Q; universal property harus mencakup semua b dan semua kodomain U.
- **Keterkaitan:** Alat: B29-04A, B29-04B; Pemakai: —; Orientasi: Contoh kegagalan existence pada B29-04E memotivasi basis tensor B29-05A sebagai cara membuat peta dapat dihitung; Catatan: Uji data b(1,1)=1 memakai definisi Membedakan existence dan uniqueness; hitungan eksak harus memberi 1.

</details>

</details>

<details>
<summary><strong>Bab 5: Basis tensor dan dimensi</strong></summary>

**Catatan:** Coordinate functionals membuktikan independence, tidak hanya spanning. Definisi Bab: dim V=m, dim W=n; ei, fj basis, εi, ηj dual. Batas Bab: Formula mn mencakup ruang nol.

<details>
<summary><strong>A. Ekspansi semua tensor</strong></summary>

**Catatan:** B29-05A (Ekspansi semua tensor) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.

**Brief:**
- **Tujuan:** Mengekspansi tensor murni dan jumlahnya ke keluarga pasangan basis tanpa mengasumsikan kebebasan linear keluarga itu.
- **Poin bahasan:** • mengembangkan v⊗w menjadi Σij ai bj ei⊗fj; • menjumlahkan untuk tensor umum; • memperoleh spanning mn
- **Definisi & notasi:** Ekspansi koordinat tensor menuliskan elemen hasil kali tensor sebagai kombinasi pasangan basis dengan koefisien hasil kali koordinat kedua faktor.
- **Rumus & prosedur:** 1) Ekspansi slot pertama dan kedua memberi v⊗w=Σij ai bj ei⊗fj; Pada data (e1+2e2)⊗ (3f1−f2), hitung kembali nilai 6 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Karena tensor umum jumlah hingga tensor murni, pasangan basis ini rentangan seluruh T; Cocokkan keluaran 6 untuk (e1+2e2)⊗ (3f1−f2) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Ekspansi (e1+2e2)⊗ (3f1−f2) memberi koefisien e2⊗f1 sebesar 2·3=6. Latihan: Lengkapi tiga koefisien pasangan basis lainnya lalu cocokkan dengan bilinearity pada kedua slot
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-03D; Pemakai: B29-05B; Orientasi: Ekspansi B29-05A menyediakan koefisien yang akan diambil fungsional B29-05B; Catatan: Substitusikan (e1+2e2)⊗ (3f1−f2) ke definisi dan hitung hasil 6 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Functional koefisien</strong></summary>

**Catatan:** B29-05B (Functional koefisien) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.

**Brief:**
- **Tujuan:** Mengonstruksi pengambil koefisien melalui bilinearitas dan mengevaluasinya pada kombinasi tensor basis.
- **Poin bahasan:** • membentuk bij(v, w)=εi(v)ηj(w); • memfaktor melalui tensor; • membaca satu koefisien
- **Definisi & notasi:** Fungsional koefisien tensor adalah faktor linear dari hasil kali dua fungsional koordinat yang mengambil satu koefisien pasangan basis tertentu.
- **Rumus & prosedur:** 1) Faktor bilinear εi(v)ηj(w) melalui τ; Pada data ε2⊗η1, hitung kembali nilai 6 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Terapkan hasilnya pada Σcab ea⊗fb; semua kecuali cab dengan a=i, b=j gugur; Cocokkan keluaran 6 untuk ε2⊗η1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk v=e1+2e2 dan w=3f1−f2, fungsional ε2⊗η1 pada v⊗w bernilai 2·3=6. Latihan: Hitung nilai ε1⊗η2 pada tensor yang sama dan jelaskan koefisien yang dipilih
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-05A; Pemakai: B29-05C, B29-05E; Orientasi: Fungsional B29-05B mengisolasi koefisien, sehingga B29-05C dapat menguji independence pasangan basis; Catatan: Substitusikan ε2⊗η1 ke definisi dan hitung hasil 6 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Independence basis pasangan</strong></summary>

**Catatan:** B29-05C (Independence basis pasangan) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.

**Brief:**
- **Tujuan:** Membuktikan kebebasan pasangan basis menggunakan seluruh fungsional pengambil koefisien yang sesuai.
- **Poin bahasan:** • mengandaikanΣcij ei⊗fj=0; • menerapkan setiap b̃ij; • semua cij nol
- **Definisi & notasi:** Kebebasan linear pasangan basis tensor berarti relasi linear nol di antara pasangan tersebut memaksa setiap koefisiennya menjadi nol secara terpisah.
- **Rumus & prosedur:** 1) Aplikasikan ℓab untuk setiap pasangan(a, b); Pada data ℓ21(t), hitung kembali nilai 6 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Diperoleh cab=0 untuk semua pasangan, yang membuktikan independence; Cocokkan keluaran 6 untuk ℓ21(t) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pada kombinasi t=3e1⊗f1−e1⊗f2+6e2⊗f1−2e2⊗f2, ℓ21(t)=6. Latihan: Terapkan tiga fungsional koefisien lain agar semua koefisien t diperoleh satu per satu
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-05B; Pemakai: B29-05D, B29-06C, B29-08A, B29-18A; Orientasi: Independence di B29-05C menutup bukti basis dan memungkinkan hitungan dimensi pada B29-05D; Catatan: Substitusikan ℓ21(t) ke definisi dan hitung hasil 6 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Dimensi dan ruang nol</strong></summary>

**Catatan:** B29-05D (Dimensi dan ruang nol) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung dimensi tensor dari basis pasangan termasuk kasus salah satu ruang nol.
- **Poin bahasan:** • menggabungkan span dan independence; • menghitung mn; • membuktikan V⊗0=0
- **Definisi & notasi:** Basis tensor diperoleh dari seluruh pasangan anggota dua basis melalui ei⊗fj. Jumlah anggota mn memberi dimensi tensor, dengan basis kosong ketika m=0 atau n=0. Notasi lokal: m=dim V, n=dim W.
- **Rumus & prosedur:** 1) Hitung mn anggota basis pasangan yang telah terbukti independent; Pada data dim(Q²⊗Q³)=2·3=6, hitung kembali nilai 6 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Jika n=0, semua v⊗0=0 sehingga T=0 dan formula tetap berlaku; Cocokkan keluaran 6 untuk dim(Q²⊗Q³)=2·3=6 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Basis Q²⊗Q³ memiliki dimensi dim(Q²⊗Q³)=2·3=6. Latihan: Tentukan dimensi Q⁰⊗Q³ dan buktikan semua simbol 0⊗w nol.
- **Batas & asumsi:** Kedua ruang finite-dimensional atas field sama; formula dimensi tidak memakai penjumlahan m+n.
- **Keterkaitan:** Alat: B29-05C; Pemakai: —; Orientasi: Dimensi hasil kali di B29-05D memberi ukuran ruang, sementara B29-05E menguji nonnol tensor murni secara langsung; Catatan: Uji data dim(Q²⊗Q³)=2·3=6 memakai definisi Dimensi dan ruang nol; hitungan eksak harus memberi 6.

</details>

<details>
<summary><strong>E. Pure tensor nonzero</strong></summary>

**Catatan:** B29-05E (Pure tensor nonzero) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.

**Brief:**
- **Tujuan:** Menghasilkan saksi dual bahwa tensor murni tak nol dan menjelaskan perlunya kedua faktor tak nol.
- **Poin bahasan:** • memilih functional dengan φ(v)=ψ(w)=1 untuk v, w nonzero; • evaluasi tensor memberi 1; • menyimpulkan v⊗w nonzero
- **Definisi & notasi:** Tensor murni dari dua vektor tak nol di atas medan tidak nol karena terdapat fungsional dual yang mendeteksi masing-masing faktor secara nontrivial.
- **Rumus & prosedur:** 1) Perluas v dan w ke basis untuk memilih φ, ψ; Pada data (ε1⊗η2)(v⊗w), hitung kembali nilai 4 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) fungsional φ⊗ψ menilai v⊗w menjadi 1, sehingga tensor itu tidak nol; Cocokkan keluaran 4 untuk (ε1⊗η2)(v⊗w) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk v=e1+2e2 dan w=3f1+4f2, (ε1⊗η2)(v⊗w)=1·4=4 sehingga tensor tak nol. Latihan: Pilih fungsional dual lain yang juga mendeteksi tensor itu dan hitung nilainya
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-05B; Pemakai: B29-05F; Orientasi: Saksi fungsional B29-05E menjadi alat membandingkan representasi skalar tensor di B29-05F; Catatan: Substitusikan (ε1⊗η2)(v⊗w) ke definisi dan hitung hasil 4 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>F. Pure tensor berskala</strong></summary>

**Catatan:** B29-05F (Pure tensor berskala) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: dim V=m dan dim W=n berhingga atas k; kasus dimensi nol dipisahkan dari rumus jumlah pasangan basis.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan ketidakunikan pasangan faktor suatu tensor murni nonzero melalui penskalaan.
- **Poin bahasan:** • membandingkan v⊗w=v′⊗w′ nonzero lewat functional; • membuktikan v′=av, w′=a⁻¹w; • membedakan penjumlahan
- **Definisi & notasi:** Tensor murni adalah elemen yang dapat ditulis v⊗w dengan satu pasangan faktor. Pada tensor murni nonzero, persamaan v⊗w=v′⊗w′ memaksa v′=av, w′=a⁻¹w untuk a≠0. Notasi lokal: v⊗w=v′⊗w′≠0.
- **Rumus & prosedur:** 1) Pilih ψ(w)=1; kontraksi memberi v=ψ(w′)v′ sehingga v′=av dengan a≠0; Pada data (3e1)⊗ (2f1)=6, hitung kembali nilai 6 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Pilih φ(v)=1 lalu kontraksi kedua memberi w=aw′, jadi w′=a⁻¹w; Cocokkan keluaran 6 untuk (3e1)⊗ (2f1)=6 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Di Q²⊗Q², (3e1)⊗ (2f1)=6e1⊗f1=e1⊗ (6f1), sehingga koefisien basisnya ialah 6=6. Latihan: Buktikan faktor tak nol pada representasi tensor murni yang sama berbeda melalui skalar saling invers.
- **Batas & asumsi:** Semua faktor nonzero dalam pembuktian penskalaan; kasus tensor nol mempunyai kebebasan yang lebih besar.
- **Keterkaitan:** Alat: B29-05E; Pemakai: B29-17A; Orientasi: Penyeimbangan pada B29-05F menetapkan koefisien tensor murni sebelum peta antartensor dibangun di B29-06A; Catatan: Uji data (3e1)⊗ (2f1)=6 memakai definisi Pure tensor berskala; hitungan eksak harus memberi 6.

</details>

</details>

<details>
<summary><strong>Bab 6: Functorialitas tensor</strong></summary>

**Catatan:** Produk dua map memiliki matrix Kronecker setelah basis ditetapkan. Definisi Bab: f:V→V′, g:W→W′; (f⊗g)(v⊗w)=f(v)⊗g(w). Batas Bab: Basis pasangan diurutkan lexicographic sebelum menulis matrix.

<details>
<summary><strong>A. Existence map tensor</strong></summary>

**Catatan:** B29-06A (Existence map tensor) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.

**Brief:**
- **Tujuan:** Mengonstruksi peta tensor dengan domain serta kodomain benar dan memeriksa kebebasannya dari presentasi tensor.
- **Poin bahasan:** • memeriksa bilinear formula target; • memakai universal property; • membuktikan uniqueness
- **Definisi & notasi:** Peta tensor dua transformasi linear adalah faktor linear dari peta bilinear yang menerapkan masing-masing transformasi pada slot yang bersesuaian.
- **Rumus & prosedur:** 1) Periksa F(v, w)=f(v)⊗g(w) bilinear; Pada data f=diag(2,1), hitung kembali nilai 6 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Faktor F melalui τ; faktor unik itulah f⊗g, dengan domain T dan target V′⊗W′; Cocokkan keluaran 6 untuk f=diag(2,1) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk f=diag(2,1) dan g=diag(3,1), (f⊗g)(e1⊗f1)=6(e1′⊗f1′) karena 2·3=6. Latihan: Uji bilinearitas penugasan (v,w)↦f(v)⊗g(w) sebelum menurunkannya ke tensor
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04D; Pemakai: B29-06B, B29-06C, B29-06D, B29-13D, B31-05A; Orientasi: Bilinearitas pada B29-06A menghasilkan peta tensor yang aturan komposisinya diperiksa di B29-06B; Catatan: Substitusikan f=diag(2,1) ke definisi dan hitung hasil 6 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Identitas dan komposisi</strong></summary>

**Catatan:** B29-06B (Identitas dan komposisi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.

**Brief:**
- **Tujuan:** Membuktikan aturan komposisi dan identitas peta tensor melalui evaluasi pada pembangkit murni.
- **Poin bahasan:** • menghitung pada pure tensors; • memperoleh (f′f)⊗ (g′g)=(f′⊗g′)(f⊗g); • memperluas secara linear
- **Definisi & notasi:** Functorialitas tensor berarti operasi tensor pada peta mempertahankan identitas dan komposisi dengan memasangkan transformasi yang bekerja pada slot bersesuaian.
- **Rumus & prosedur:** 1) Evaluasi kedua sisi pada v⊗w: f′f(v)⊗g′g(w); Pada data f′f mengalikan e1, hitung kembali nilai 120 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) tensor murni rentangan, maka kesamaan pada pembangkit memberi kesamaan peta dan kasus identitas; Cocokkan keluaran 120 untuk f′f mengalikan e1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Jika f′f mengalikan e1 dengan 2·3 dan g′g mengalikan f1 dengan 4·5, koefisien hasil tensor ialah 2·3·4·5=120. Latihan: Periksa aturan identitas dengan mengganti keempat peta komposisi oleh peta identitas
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-06A; Pemakai: B29-15C; Orientasi: Functorialitas B29-06B menjamin komposisi sah dan B29-06C menerjemahkan peta itu menjadi matriks Kronecker; Catatan: Substitusikan f′f mengalikan e1 ke definisi dan hitung hasil 120 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Matrix Kronecker</strong></summary>

**Catatan:** B29-06C (Matrix Kronecker) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.

**Brief:**
- **Tujuan:** Menyusun matriks peta tensor dan menunjukkan pengaruh pilihan urutan basis pasangan pada letak entri.
- **Poin bahasan:** • menghitung image ei⊗fj; • membaca coefficient Aki Blj; • menulis block matrix
- **Definisi & notasi:** Matriks Kronecker merepresentasikan peta tensor dengan entri yang merupakan hasil kali entri kedua matriks asal menurut urutan pasangan indeks.
- **Rumus & prosedur:** 1) Ekspansi f(ei)⊗g(fj)=Σkl Aki Blj e′k⊗f′l; Pada data A=diag(2,3), hitung kembali nilai 3 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Letakkan koefisien pada baris(k, l), kolom(i, j) menurut urutan yang ditetapkan; Cocokkan keluaran 3 untuk A=diag(2,3) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk A=diag(2,3) dan C=[[1,1],[0,1]], entri Kronecker pada pasangan (2,2) ialah 3·1=3. Latihan: Susun seluruh matriks Kronecker menurut urutan basis (1,1), (1,2), (2,1), (2,2)
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas. Batas unit: Matrix Kronecker memerlukan urutan basis pasangan yang sama di domain dan codomain.
- **Keterkaitan:** Alat: B29-05C, B29-06A; Pemakai: —; Orientasi: Koefisien Kronecker di B29-06C memberi perhitungan koordinat bagi kasus injeksi pada B29-06D; Catatan: Substitusikan A=diag(2,3) ke definisi dan hitung hasil 3 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Tensor injeksi atas field</strong></summary>

**Catatan:** B29-06D (Tensor injeksi atas field) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.

**Brief:**
- **Tujuan:** Membuktikan tensor injeksi tetap injektif melalui peta invers kiri yang bertipe benar.
- **Poin bahasan:** • memperluas basis image; • memilih left inverses; • menensor left inverses untuk injeksi
- **Definisi & notasi:** Injeksi linear di atas medan memiliki invers kiri setelah memilih komplemen citranya, sehingga hasil kali tensor dua injeksi juga memiliki invers kiri.
- **Rumus & prosedur:** 1) Perluas basis citra f, g untuk memperoleh s, t; Pada data (s⊗t)(f⊗g)(e1⊗f1), hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Hitung (s⊗t)(f⊗g)=id; peta yang mempunyai kiri invers injective; Cocokkan keluaran 1 untuk (s⊗t)(f⊗g)(e1⊗f1) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Jika s f=id pada e1 dan t g=id pada f1, maka (s⊗t)(f⊗g)(e1⊗f1)=1·1=1. Latihan: Tunjukkan bahwa persamaan komposisi itu berlaku untuk setiap tensor murni lalu gunakan spanning
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas. Batas unit: f, g injective linear atas field; tensor modules arbitrary tidak dijamin menjaga injeksi.
- **Keterkaitan:** Alat: B29-06A; Pemakai: B29-06E; Orientasi: Invers kiri di B29-06D adalah alat utama untuk menentukan kernel peta tensor di B29-06E; Catatan: Substitusikan (s⊗t)(f⊗g)(e1⊗f1) ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>E. Kernel tensor satu map</strong></summary>

**Catatan:** B29-06E (Kernel tensor satu map) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas.

**Brief:**
- **Tujuan:** Menentukan kernel peta tensor melalui pemisahan domain menjadi kernel dan komplemen linear.
- **Poin bahasan:** • memilih basis kernel dan complement; • memakai tensor basis; • memperoleh ker(f⊗idW)=ker f⊗W
- **Definisi & notasi:** Kernel peta tensor satu transformasi di atas medan merupakan hasil kali tensor kernel transformasi itu dengan ruang faktor yang tidak berubah.
- **Rumus & prosedur:** 1) Pilih basis K dan C; pada C peta f injective, sehingga f|C⊗idW injective lewat kiri invers; Pada data ker f berdimensi 1, hitung kembali nilai 2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Dalam T=(K⊗W)⊕(C⊗W), ruang nol tepat suku langsung K⊗W; Cocokkan keluaran 2 untuk ker f berdimensi 1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk proyeksi f:Q²→Q dengan ker f berdimensi 1 dan W=Q², dim ker(f⊗idW)=1·2=2. Latihan: Tuliskan basis ker f⊗W dan verifikasi kedua vektor basis dipetakan ke nol
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; f dan g adalah peta linear ruang berhingga atas satu medan; rumus kernel yang dipakai hanya untuk tensor satu peta dengan faktor identitas. Batas unit: k field; V, W finite-dimensional; kesimpulan kernel bukan syarat urutan basis lexicographic.
- **Keterkaitan:** Alat: B29-06D; Pemakai: —; Orientasi: Rumus kernel di B29-06E berlandas pemetaan tensor; Bab07 berikutnya membandingkan bentuk tanda kurung dan unitnya; Catatan: Substitusikan ker f berdimensi 1 ke definisi dan hitung hasil 2 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

</details>

<details>
<summary><strong>Bab 7: Asosiasi, flip dan direct sum</strong></summary>

**Catatan:** Isomorfisme kanonik ditentukan formula, bukan equality literal ruang. Definisi Bab: α:(V⊗W)⊗U→V⊗ (W⊗U), s(v⊗w)=w⊗v. Batas Bab: Semua peta dibuktikan linear memakai universal property.

<details>
<summary><strong>A. Reassociation</strong></summary>

**Catatan:** B29-07A (Reassociation) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.

**Brief:**
- **Tujuan:** Mengonstruksi reasosiasi beserta inversnya dan membuktikan kedua komposisi identitas pada seluruh ruang.
- **Poin bahasan:** • mengirim (v⊗w)⊗u ke v⊗ (w⊗u); • membangun map balik; • memeriksa generator triple
- **Definisi & notasi:** Reasosiasi tensor adalah isomorfisme kanonik antara dua penempatan tanda kurung yang mempertahankan urutan ketiga faktor dan setiap tensor murni.
- **Rumus & prosedur:** 1) Definisikan α((u⊗v)⊗w)=u⊗ (v⊗w) dengan memeriksa linearitas pada ketiga masukan, sehingga aturan tersebut turun melalui kedua hasil bagi tensor; Pada data faktor skalar 2,3,5, hitung kembali nilai 30 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Bangun β(u⊗ (v⊗w))=(u⊗v)⊗w dengan pemeriksaan yang sama; komposisi βα dan αβ mempertahankan setiap tensor murni, lalu linearitas memberi identitas seluruh ruang; Cocokkan keluaran 30 untuk faktor skalar 2,3,5 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pada faktor skalar 2,3,5, kedua reasosiasi tensor menghasilkan koefisien 2·3·5=30. Latihan: Tuliskan lintasan invers dan periksa bahwa tiga faktor kembali pada urutan semula
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04D; Pemakai: B29-07E; Orientasi: Peta reasosiasi B29-07A mengubah tanda kurung, sedangkan B29-07B mengubah urutan faktor; Catatan: Substitusikan faktor skalar 2,3,5 ke definisi dan hitung hasil 30 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Flip involution</strong></summary>

**Catatan:** B29-07B (Flip involution) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.

**Brief:**
- **Tujuan:** Membedakan isomorfisme pertukaran faktor dari kesamaan literal dua tensor dalam satu ruang.
- **Poin bahasan:** • membangun s lewat bilinear interchange; • membuktikan s²=id; • membedakan flip dengan tanda exterior
- **Definisi & notasi:** Peta pertukaran tensor mengirim kedua faktor ke urutan terbalik dalam ruang tensor yang sesuai dan menjadi invers bagi pertukaran balik.
- **Rumus & prosedur:** 1) Bilinear (v, w)↦w⊗v memberi s; Pada data 2e1⊗6f1, hitung kembali nilai 12 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) peta balik s′ memenuhi s′s(v⊗w)=v⊗w; tidak menyimpulkan v⊗w=w⊗v dalam satu ruang; Cocokkan keluaran 12 untuk 2e1⊗6f1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pertukaran mengirim 2e1⊗6f1 ke 12(f1⊗e1) karena koefisien 2·6=12. Latihan: Terapkan pertukaran dua kali pada tensor ini dan periksa koefisien kembali menjadi 12
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04D; Pemakai: —; Orientasi: Involusi flip B29-07B menjadi pembanding bagi identifikasi faktor tunggal di B29-07C; Catatan: Substitusikan 2e1⊗6f1 ke definisi dan hitung hasil 12 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Unit field</strong></summary>

**Catatan:** B29-07C (Unit field) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.

**Brief:**
- **Tujuan:** Membuktikan perkalian skalar dan penyisipan satu saling invers melalui relasi penyeimbangan tensor.
- **Poin bahasan:** • memetakan a⊗v ke av; • memberi invers v↦1⊗v; • memakai balancing
- **Definisi & notasi:** Isomorfisme satuan tensor mengidentifikasi hasil kali tensor medan dengan ruang vektor melalui perkalian skalar, dengan invers yang menggunakan satu medan.
- **Rumus & prosedur:** 1) μ(a⊗v)=av terdefinisi dengan baik dari bilinear multiplication; Pada data 3⊗7e1, hitung kembali nilai 21 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) μν(v)=v dan νμ(a⊗v)=1⊗av=a⊗v oleh penyeimbangan; Cocokkan keluaran 21 untuk 3⊗7e1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Isomorfisme satuan mengirim 3⊗7e1 ke 21e1 karena hasil kali skalar 3·7=21. Latihan: Terapkan invers v↦1⊗v lalu komposisi balik pada 5⊗e1
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04D; Pemakai: —; Orientasi: Isomorfisme unit B29-07C memberi struktur yang diperlukan saat memecah tensor terhadap jumlah langsung di B29-07D; Catatan: Substitusikan 3⊗7e1 ke definisi dan hitung hasil 21 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Distributivitas direct sum</strong></summary>

**Catatan:** B29-07D (Distributivitas direct sum) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.

**Brief:**
- **Tujuan:** Pembaca mampu mengonstruksi isomorfisme tensor dengan jumlah langsung serta invers eksplisitnya.
- **Poin bahasan:** • memetakan (v, w)⊗u ke (v⊗u, w⊗u); • menyusun invers dari inclusions; • cek compositions
- **Definisi & notasi:** Distributivitas tensor adalah isomorfisme (V⊕W)⊗U→(V⊗U)⊕(W⊗U) yang mengirim (v, w)⊗u ke (v⊗u, w⊗u). Invers menjumlah citra dua penyisipan. Notasi lokal: D:(V⊕W)⊗U→(V⊗U)⊕(W⊗U).
- **Rumus & prosedur:** 1) Tetapkan D((v, w)⊗u)=(v⊗u, w⊗u); Pada data 3·4=12, hitung kembali nilai 12 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Jumlah peta dari inclusions memberi invers, diperiksa pada masing-masing suku langsung pembangkit; Cocokkan keluaran 12 untuk 3·4=12 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Peta distributivitas mengirim (2,3)⊗4 ke (8,12), dan komponen kedua dihitung 3·4=12. dengan klaim akhir 3·4=12. Latihan: Bentuk invers dari dua penyisipan dan uji kedua komposisi pada tensor murni.
- **Batas & asumsi:** V, W, U atas field tetap; equality ruang tidak literal karena carrier dua konstruksi berbeda.
- **Keterkaitan:** Alat: B29-04D; Pemakai: —; Orientasi: Invers eksplisit B29-07D melengkapi peta struktur yang dibandingkan pada coherence B29-07E; Catatan: Uji data 3·4=12 memakai definisi Distributivitas direct sum; hitungan eksak harus memberi 12.

</details>

<details>
<summary><strong>E. Coherence terukur</strong></summary>

**Catatan:** B29-07E (Coherence terukur) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Peta dibandingkan bertipe sama dan mempertahankan urutan faktor; isomorfisme bersifat kanonik, bukan kesamaan carrier.

**Brief:**
- **Tujuan:** Pembaca mampu memverifikasi coherence reassociation empat faktor dengan membandingkan dua peta linear bertipe sama.
- **Poin bahasan:** • membandingkan dua reassociation empat faktor; • keduanya sama pada pure tensors; • memakai spanning
- **Definisi & notasi:** Coherence menyatakan komposisi peta reassociation yang mempunyai domain dan kodomain sama menghasilkan peta linear sama. Pemeriksaan dilakukan pada tensors murni yang merentang domain. Notasi lokal: A, B dua map reassociation empat faktor.
- **Rumus & prosedur:** 1) Ambil pembangkit ((v⊗w)⊗u)⊗z dan telusuri kedua lintasan; Pada data 2·3·5·7=210, hitung kembali nilai 210 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Keduanya memberi v⊗ (w⊗ (u⊗z)); merentang membuktikan A=B; Cocokkan keluaran 210 untuk 2·3·5·7=210 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk v=2e, w=3f, u=5g, z=7h, kedua lintasan reassociation memberi koefisien 2·3·5·7=210 pada e⊗ (f⊗ (g⊗h)). dengan klaim akhir 2·3·5·7=210. Latihan: Telusuri kedua komposisi peta empat faktor dan cocokkan tanda kurung.
- **Batas & asumsi:** Empat ruang dan seluruh tanda kurung ditetapkan; hanya komposisi dengan domain-kodomain cocok yang dibandingkan.
- **Keterkaitan:** Alat: B29-07A; Pemakai: —; Orientasi: Coherence B29-07E membuat notasi bertanda kurung dapat dipercaya sebelum kontraksi menuju Hom di B29-08A; Catatan: Uji data 2·3·5·7=210 memakai definisi Coherence terukur; hitungan eksak harus memberi 210.

</details>

</details>

<details>
<summary><strong>Bab 8: Tensor sebagai ruang peta</strong></summary>

**Catatan:** Dual pada faktor pertama diperlukan dalam identifikasi dengan Hom. Definisi Bab: Φ:V*⊗W→Hom(V, W), Φ(φ⊗w)(v)=φ(v)w. Batas Bab: V finite-dimensional; tanpa itu image hanya finite-rank maps.

<details>
<summary><strong>A. Definisi kontraksi ke Hom</strong></summary>

**Catatan:** B29-08A (Definisi kontraksi ke Hom) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.

**Brief:**
- **Tujuan:** Membentuk transformasi linear dari tensor dual serta menghitung matriksnya dengan evaluasi pada basis domain.
- **Poin bahasan:** • memeriksa bilinear pasangan(φ, w); • mendapat Φ linear; • menulis domain evaluasi
- **Definisi & notasi:** Peta kontraksi menuju ruang transformasi menerapkan kovektor pada masukan lalu mengalikan hasilnya dengan vektor keluaran, kemudian memperluas aturan secara linear.
- **Rumus & prosedur:** 1) Formula linear terpisah dalam φ, w memberi Φ; Pada data ε1⊗ (e1+2e2)+ε2⊗ (3e1+4e2), hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Untuk tensor Σφi⊗wi, operator yang diperoleh v↦Σφi(v)wi; kolom-nya didapat dengan v=ej; Cocokkan keluaran 1 untuk ε1⊗ (e1+2e2)+ε2⊗ (3e1+4e2) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Tensor ε1⊗ (e1+2e2)+ε2⊗ (3e1+4e2) mengirim e1 dengan koordinat pertama (e1+2e2)1=1. Latihan: Hitung pula citra e2 dan susun dua kolom matriks operator kontraksi
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A, B29-05C; Pemakai: B29-08B, B29-08C, B29-08E; Orientasi: Aturan kontraksi B29-08A mendefinisikan peta tensor-ke-Hom, dan B29-08B membangun inversnya; Catatan: Substitusikan ε1⊗ (e1+2e2)+ε2⊗ (3e1+4e2) ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Invers lewat dual basis</strong></summary>

**Catatan:** B29-08B (Invers lewat dual basis) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.

**Brief:**
- **Tujuan:** Memverifikasi dua komposisi peta tensor dan ruang transformasi serta menjelaskan kebebasan hasil dari pilihan basis.
- **Poin bahasan:** • mengirim A ke Σi εi⊗A(ei); • menghitung Φ balik; • membuktikan dua compositions
- **Definisi & notasi:** Invers representasi tensor suatu transformasi adalah jumlah tensor fungsional koordinat dengan citra anggota basis, yang mengembalikan transformasi melalui kontraksi.
- **Rumus & prosedur:** 1) ΦΨ(A)(v)=Σi εi(v)A(ei)=A(v); Pada data A(e2)=(2,5), hitung kembali nilai 5 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) ΨΦ(φ⊗w)=Σi φ(ei)εi⊗w=φ⊗w, sehingga peta invers; Cocokkan keluaran 5 untuk A(e2)=(2,5) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk A(e1)=(1,2) dan A(e2)=(2,5), komponen kedua ΦΨ(A)(e2)=5. Latihan: Hitung ΦΨ(A)(3e1−e2) dan sederhanakan menggunakan linearitas A
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-08A; Pemakai: B29-08D, B29-17A, B30-16C, B31-05C; Orientasi: Isomorfisme B29-08B mengubah tensor menjadi operator sehingga B29-08C dapat menguji rank satu; Catatan: Substitusikan A(e2)=(2,5) ke definisi dan hitung hasil 5 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Rank satu dan pure</strong></summary>

**Catatan:** B29-08C (Rank satu dan pure) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.

**Brief:**
- **Tujuan:** Menguji kemurnian tensor melalui pangkat operator kontraksinya dan memperlakukan tensor nol secara terpisah.
- **Poin bahasan:** • menghitung image functional tunggal; • memperoleh rank≤1; • memperlihatkan rank satu nonzero pure
- **Definisi & notasi:** Operator berpangkat satu yang berasal dari tensor murni mempunyai citra di garis faktor keluaran dan berpangkat tepat satu bila kedua faktor tak nol.
- **Rumus & prosedur:** 1) citra Rφ, w berada kw, jadi peringkat≤1; Pada data [[8,12],[12,18]], hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Jika φ, w tak nol, pilih φ(v)=1 dan citra memuat w, maka peringkat=1; I2 rank2 bukan murni; Cocokkan keluaran 0 untuk [[8,12],[12,18]] dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Operator dari v=(2,3) dan φ=(4,6) mempunyai matriks [[8,12],[12,18]] dengan determinan 8·18−12·12=0. Latihan: Tentukan pangkat operator itu dan cari vektor yang membangkitkan citranya
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-08A; Pemakai: —; Orientasi: Peringkat operator di B29-08C menjadi contoh kontraksi numerik yang dipakai B29-08D untuk jejak; Catatan: Substitusikan [[8,12],[12,18]] ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Trace sebagai kontraksi</strong></summary>

**Catatan:** B29-08D (Trace sebagai kontraksi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.

**Brief:**
- **Tujuan:** Menurunkan formula jejak sebagai kontraksi dan membuktikan nilainya tidak berubah oleh pergantian basis.
- **Poin bahasan:** • mendefinisikan φ⊗v↦φ(v); • menunjukkan hasil trace endomorphism; • membuktikan basis-independent
- **Definisi & notasi:** Kontraksi evaluasi pada tensor dual dan vektor memberikan skalar yang sama dengan jejak transformasi yang direpresentasikan tensor tersebut pada ruang hingga.
- **Rumus & prosedur:** 1) Pada tensor Ψ(A)=Σi εi⊗Aei, hitungan CΨ(A)=Σi εi(Aei); Pada data A=diag(2,3), hitung kembali nilai 5 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Jumlah diagonal ini tr A, sehingga kontraksi basis-independent; Cocokkan keluaran 5 untuk A=diag(2,3) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk A=diag(2,3), kontraksi tensor Ψ(A) memberi jejak 2+3=5. Latihan: Hitung jejak matriks yang sama setelah perubahan basis invertibel dan bandingkan
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-08B; Pemakai: B31-09D; Orientasi: Jejak hasil kontraksi B29-08D memperlihatkan batas dimensi hingga yang dipertajam B29-08E; Catatan: Substitusikan A=diag(2,3) ke definisi dan hitung hasil 5 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>E. Batas infinite dimension</strong></summary>

**Catatan:** B29-08E (Batas infinite dimension) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar.

**Brief:**
- **Tujuan:** Menunjukkan kegagalan surjektivitas kontraksi menuju semua endomorfisme melalui operator identitas berpangkat tak hingga.
- **Poin bahasan:** • setiap jumlah finite φi⊗wi punya image finite-dimensional; • identity infinite rank tidak tercapai; • membatasi claim onto
- **Definisi & notasi:** Citra kontraksi tensor aljabar pada ruang berdimensi tak hingga hanya terdiri dari operator berpangkat hingga karena tiap tensor adalah jumlah hingga tensor murni.
- **Rumus & prosedur:** 1) citra ΦT berada rentangan(w1, …, wr), yang berdimensi hingga; Pada data span(e1,e2,e3), hitung kembali nilai 3 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) identitas V mempunyai citra V tak hingga, maka tidak di citra Φ; Cocokkan keluaran 3 untuk span(e1,e2,e3) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pembatasan identitas pada span(e1,e2,e3) mempunyai peringkat 3=3, dan peringkat identitas ruang tak hingga tidak terbatas. Latihan: Buktikan untuk setiap n bahwa pembatasan pada span(e1,…,en) berperingkat n
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Identifikasi V*⊗W dengan Hom(V,W) mensyaratkan V berdimensi hingga; kegagalan infinite-dimensional hanya memakai tensor aljabar. Batas unit: V infinite-dimensional; hanya finite-rank operators berada pada image tensor-Hom biasa.
- **Keterkaitan:** Alat: B29-08A; Pemakai: —; Orientasi: Kegagalan surjektivitas di B29-08E membatasi identifikasi tensor-Hom sebelum bentuk bilinear dibahas di B29-09A; Catatan: Substitusikan span(e1,e2,e3) ke definisi dan hitung hasil 3 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

</details>

<details>
<summary><strong>Bab 9: Bentuk bilinear dan perubahan basis</strong></summary>

**Catatan:** Bentuk adalah covariant tensor, bukan endomorphism tanpa identifikasi tambahan. Definisi Bab: b:V×V→k; B=(b(ei, ej)); V*⊗V*≅Bil(V×V, k). Batas Bab: Kongruensi matrix bukan similarity umum.

<details>
<summary><strong>A. Bilinear form sebagai tensor dual</strong></summary>

**Catatan:** B29-09A (Bilinear form sebagai tensor dual) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.

**Brief:**
- **Tujuan:** Merekonstruksi bentuk bilinear dari tensor dualnya dan memeriksa nilai pada vektor umum.
- **Poin bahasan:** • mengembangkan b=ΣBij εi⊗εj; • memeriksa evaluasi; • membedakan b dari vector tensor
- **Definisi & notasi:** Bentuk bilinear pada ruang berdimensi hingga direpresentasikan tensor dua ruang dual dengan koefisien yang sama dengan nilai bentuk pada pasangan basis.
- **Rumus & prosedur:** 1) Definisikan tensor β=ΣBij εi⊗εj; Pada data B=[[1,2],[0,3]], x=(1,2), y=(3,4), hitung kembali nilai 35 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Evaluasi β(x, y)=ΣBij xi yj=b(x, y), memakai ekspansi basis dua slot; Cocokkan keluaran 35 untuk B=[[1,2],[0,3]], x=(1,2), y=(3,4) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk B=[[1,2],[0,3]], x=(1,2), y=(3,4), bentuk xᵀBy bernilai 1·11+2·12=35. Latihan: Hitung B sebagai tensor εi⊗εj dan verifikasi nilai melalui empat pasangan basis
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-02A; Pemakai: B29-09B, B29-09C, B29-09D, B29-09E; Orientasi: Representasi bentuk pada B29-09A menyediakan matriks dua slot yang ditransformasikan di B29-09B; Catatan: Substitusikan B=[[1,2],[0,3]], x=(1,2), y=(3,4) ke definisi dan hitung hasil 35 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Transformasi dua slot</strong></summary>

**Catatan:** B29-09B (Transformasi dua slot) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.

**Brief:**
- **Tujuan:** Menurunkan aturan kongruensi matriks bentuk dengan menyubstitusikan koordinat kedua masukan secara eksplisit.
- **Poin bahasan:** • mengganti basis dengan matrix P; • menghitung xold=Pxnew; • memperoleh Bnew=PᵀBP
- **Definisi & notasi:** Pergantian basis serentak pada kedua slot bentuk bilinear mengubah matriksnya melalui kongruensi, bukan melalui keserupaan matriks operator satu slot.
- **Rumus & prosedur:** 1) Substitusi xlama=Pxbaru dan ylama=Pybaru dalam xᵀBy; Pada data B=I2 dan P=[[1,1],[0,1]], hitung kembali nilai 2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Koefisien baru xbaruᵀ(PᵀBP)ybaru, bukan P⁻¹BP; Cocokkan keluaran 2 untuk B=I2 dan P=[[1,1],[0,1]] dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk B=I2 dan P=[[1,1],[0,1]], entri kanan bawah PᵀBP adalah 1·1+1·1=2. Latihan: Kalikan PᵀBP secara penuh lalu periksa mengapa hasilnya kongruensi, bukan keserupaan
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-09A; Pemakai: —; Orientasi: Kongruensi B29-09B mengarahkan perhitungan kernel yang membentuk radikal pada B29-09C; Catatan: Substitusikan B=I2 dan P=[[1,1],[0,1]] ke definisi dan hitung hasil 2 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Radical kiri dan kanan</strong></summary>

**Catatan:** B29-09C (Radical kiri dan kanan) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.

**Brief:**
- **Tujuan:** Menghitung kedua radikal dari kernel matriks yang sesuai dan memberikan contoh ketika kedua subruang berbeda.
- **Poin bahasan:** • mendefinisikan kernel maps ke dual; • menghitung dua nullspaces; • menyebut nondegenerate iff invertible
- **Definisi & notasi:** Radikal kiri dan kanan bentuk bilinear adalah himpunan vektor yang menghasilkan nol terhadap seluruh masukan pada slot lawan, masing-masing merupakan subruang.
- **Rumus & prosedur:** 1) Selesaikan dua sistem linear masing-masing transpose dan ordinary B; Pada data B=[[0,1],[0,0]], hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Untuk B=[[0, 1], [0, 0]], diperoleh x1=0, y2=0 sehingga radicals berbeda; Cocokkan keluaran 0 untuk B=[[0,1],[0,0]] dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: B=[[0,1],[0,0]] mengirim e1 ke nol sebab komponen pertama 0·1+1·0=0. Latihan: Selesaikan Bx=0 dan Bᵀy=0 secara terpisah untuk memperoleh kedua radikal
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-09A; Pemakai: —; Orientasi: Radikal kiri-kanan B29-09C memberi contoh ketaksimetrian yang dibedakan dari alternating di B29-09D; Catatan: Substitusikan B=[[0,1],[0,0]] ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Symmetric versus alternating</strong></summary>

**Catatan:** B29-09D (Symmetric versus alternating) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.

**Brief:**
- **Tujuan:** Membedakan simetri dan sifat alternating melalui koefisien diagonal serta contoh di karakteristik dua.
- **Poin bahasan:** • menguji Bᵀ=B dan b(v, v)=0; • memeriksa diagonal dan tanda; • menangani char2 terpisah
- **Definisi & notasi:** Bentuk simetris mempertahankan nilai ketika masukan ditukar, sedangkan bentuk alternating bernilai nol pada diagonal dan memaksakan relasi tanda pertukaran.
- **Rumus & prosedur:** 1) Symmetry diuji dengan Bᵀ=B; Pada data b(e1,e1)=1·1, hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) alternating diuji dengan Bii=0 dan Bij+Bji=0; pada F2, I2 memenuhi symmetry tetapi b(e1, e1)=1; Cocokkan keluaran 1 untuk b(e1,e1)=1·1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Di F2 untuk I2, b(e1,e1)=1·1=1 walau matriksnya simetris. Latihan: Periksa diagonal kedua basis dan jelaskan mengapa symmetry tidak memaksa sifat alternating
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel. Batas unit: Alternating harus diuji termasuk diagonal; skew saja cukup hanya ketika2 invertible.
- **Keterkaitan:** Alat: B29-09A; Pemakai: B29-09E; Orientasi: Kriteria diagonal B29-09D menjadi hipotesis pemisahan transpose pada B29-09E; Catatan: Substitusikan b(e1,e1)=1·1 ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>E. Transposisi bentuk</strong></summary>

**Catatan:** B29-09E (Transposisi bentuk) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel.

**Brief:**
- **Tujuan:** Menghitung kedua proyeksi bentuk dan menunjukkan mengapa pembagian dua membatasi karakteristik medan.
- **Poin bahasan:** • mengirim b ke bᵗ(x, y)=b(y, x); • mengidentifikasi flip dua dual factors; • memisahkan dua eigenspaces bila 2 invertible
- **Definisi & notasi:** Transposisi bentuk menukar kedua slot, dan ketika dua invertibel setiap bentuk terurai menjadi jumlah bagian simetris dan bagian skew secara unik.
- **Rumus & prosedur:** 1) Bentuk b+=(b+bᵗ)/2, b−=(b−bᵗ)/2; Pada data B12+B21=0+1=1, hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Periksa b+ᵗ=b+, b−ᵗ=−b− dan b=b++b−; Cocokkan keluaran 1 untuk B12+B21=0+1=1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk B=[[0,1],[0,0]], dua kali entri atas b+ adalah B12+B21=0+1=1. Latihan: Hitung bagian skew dan pastikan b=b++b− tanpa membagi dua di karakteristik dua
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Bentuk memakai dua slot ruang yang sama dan koordinat basis kolom; pemisahan simetris-skew memerlukan 2 invertibel. Batas unit: 2 invertible dalam k; formula pembagian tidak digunakan di char2.
- **Keterkaitan:** Alat: B29-09A, B29-09D; Pemakai: —; Orientasi: Penguraian transpose B29-09E menutup perbandingan bentuk sebelum T(V) dibangun dengan perkalian bebas di B29-10A; Catatan: Substitusikan B12+B21=0+1=1 ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

</details>

<details>
<summary><strong>Bab 10: Tensor algebra bergradasi</strong></summary>

**Catatan:** Concatenation memperluas map linear menjadi homomorfisme algebra. Definisi Bab: T(V)=⊕r≥0 V⊗r, V⊗0=k; multiplication concatenation. Batas Bab: Direct sum berarti finite support; bukan tensor completion.

<details>
<summary><strong>A. Grade nol dan satu</strong></summary>

**Catatan:** B29-10A (Grade nol dan satu) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.

**Brief:**
- **Tujuan:** Memisahkan peran satuan dan vektor pembangkit serta menentukan derajat hasil kali tanpa mengidentifikasinya dengan ruang asal.
- **Poin bahasan:** • mengenali unit1∈k dan V⊂T(V); • membedakan degree dengan scalar; • menentukan product degree
- **Definisi & notasi:** Aljabar tensor adalah jumlah langsung semua pangkat tensor suatu ruang, dengan medan sebagai komponen derajat nol dan penggabungan sebagai perkalian.
- **Rumus & prosedur:** 1) Ambil unit1 di grade0 dan vektor v di grade1; Pada data 1+1, hitung kembali nilai 2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) penggabungan v·w ada pada V⊗2; tidak diidentifikasi dengan vektor V tanpa peta tambahan; Cocokkan keluaran 2 untuk 1+1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Dua unsur derajat satu pada T(V) menghasilkan kata berderajat 1+1=2. Latihan: Tentukan derajat hasil kali tiga vektor dan sebutkan ruang tensor tempatnya berada
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04D; Pemakai: B29-10B; Orientasi: Derajat hasil kali pada B29-10A menjadi data yang dibutuhkan untuk membuktikan associativity di B29-10B; Catatan: Substitusikan 1+1 ke definisi dan hitung hasil 2 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Asosiativitas concatenation</strong></summary>

**Catatan:** B29-10B (Asosiativitas concatenation) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.

**Brief:**
- **Tujuan:** Membuktikan asosiativitas perkalian aljabar tensor untuk kata murni lalu jumlah hingga kata.
- **Poin bahasan:** • mengecek urutan pure words; • memperluas bilinear; • memakai reassociation
- **Definisi & notasi:** Penggabungan kata tensor menyusun faktor secara berurutan, sehingga dua pengelompokan tiga kata menghasilkan urutan faktor identik sebelum perluasan bilinear.
- **Rumus & prosedur:** 1) Untuk kata u=v1⊗…⊗vr, v=w1⊗…⊗ws, dan w=z1⊗…⊗zt, hitung (uv)w dan u(vw) sebagai penggabungan tiga daftar berurutan yang sama; Pada data (e1e2)e1=e1(e2e1), hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Bentangkan a=Σi ai ui, b=Σj bj vj, c=Σl cl wl menjadi jumlah hingga; kedua hasil (ab)c dan a(bc) mempunyai suku ai bj cl ui vj wl yang sama; Cocokkan keluaran 1 untuk (e1e2)e1=e1(e2e1) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Dalam T(Q²), kata e1e2e1 muncul pada kedua pengelompokan (e1e2)e1=e1(e2e1), jadi koefisiennya=1. Latihan: Hitung hasil kali tiga jumlah hingga dan cocokan koefisien setiap kata berurutan
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10A; Pemakai: B29-10C, B29-10D, B29-11A, B29-13A; Orientasi: Asosiativitas penggabungan kata B29-10B menopang perluasan peta pembangkit ke aljabar pada B29-10C; Catatan: Substitusikan (e1e2)e1=e1(e2e1) ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Universal algebra map</strong></summary>

**Catatan:** B29-10C (Universal algebra map) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.

**Brief:**
- **Tujuan:** Mengonstruksi homomorfisme universal bersatuan dan membuktikan keunikannya dari citra ruang pembangkit.
- **Poin bahasan:** • memperluas f:V→A ke word products; • memeriksa multiplication; • uniqueness karena V generates
- **Definisi & notasi:** Peta universal aljabar tensor memperluas peta linear pembangkit menjadi homomorfisme aljabar bersatuan tunggal melalui perkalian citra setiap faktor tensor.
- **Rumus & prosedur:** 1) Multilinear product A memberi linear peta pada setiap tensor derajat, termasuk1↦1A; Pada data peta pembangkit mengirim e1↦2X, hitung kembali nilai 4 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) penggabungan kata menjaga multiplication; pembangkit V memaksa keunikan; Cocokkan keluaran 4 untuk peta pembangkit mengirim e1↦2X dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Jika peta pembangkit mengirim e1↦2X, citra kata e1e1 ialah 4X² dan koefisiennya 2·2=4. Latihan: Periksa bahwa citra unit tetap 1 dan hasil kali kata dihormati untuk e1e2
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04D, B29-10B; Pemakai: B29-10E, B29-11B; Orientasi: Peta universal B29-10C mempertahankan perkalian, yang memungkinkan B29-10D mendeteksi komutator tak nol; Catatan: Substitusikan peta pembangkit mengirim e1↦2X ke definisi dan hitung hasil 4 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Tidak commutative umum</strong></summary>

**Catatan:** B29-10D (Tidak commutative umum) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.

**Brief:**
- **Tujuan:** Mendeteksi komutator tensor yang tak nol menggunakan fungsional koefisien dan hipotesis kebebasan vektor.
- **Poin bahasan:** • memakai basis tensor degree2; • membedakan e1e2 dan e2e1; • memberi commutator nonzero
- **Definisi & notasi:** Ketakkomutatifan aljabar tensor muncul karena urutan faktor dipertahankan, sehingga dua kata dengan faktor bebas pada urutan berlawanan tetap berbeda.
- **Rumus & prosedur:** 1) Terapkan coordinate fungsional ε1⊗ε2 pada selisih keduanya; Pada data e1e2−e2e1, hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Hasil1−0=1, maka komutator tak nol bila e1, e2 independent; Cocokkan keluaran 1 untuk e1e2−e2e1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pada komutator e1e2−e2e1, koefisien kata e1e2 ialah 1−0=1. Latihan: Uji fungsional koefisien pada kedua urutan kata untuk menunjukkan hasil tidak nol
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10B; Pemakai: —; Orientasi: Kata yang tidak komutatif pada B29-10D tetap berderajat, sifat yang diangkat oleh peta bergradasi B29-10E; Catatan: Substitusikan e1e2−e2e1 ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>E. Map bergradasi</strong></summary>

**Catatan:** B29-10E (Map bergradasi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum.

**Brief:**
- **Tujuan:** Membuktikan peta terinduksi mempertahankan derajat, perkalian, dan satuan menggunakan dukungan derajat hingga.
- **Poin bahasan:** • memperluas f ke T(f); • memeriksa setiap degree; • membedakan ideal homogeneous dan sembarang
- **Definisi & notasi:** Peta bergradasi aljabar tensor bekerja pada tiap pangkat tensor melalui transformasi linear yang sama pada semua faktor dan mempertahankan komponen skalar.
- **Rumus & prosedur:** 1) Dari peta linear f:V→W, tetapkan F_r(v1⊗…⊗vr)=f(v1)⊗…⊗f(vr) dan F_0=id_k, lalu jumlahkan F_r pada elemen dengan dukungan derajat hingga; Pada data f(e1)=2w1+3w2, hitung kembali nilai 4 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Periksa F_(r+s)(uv)=F_r(u)F_s(v) pada tensor murni u, v; bentangkan jumlah hingga untuk memperoleh F(ab)=F(a)F(b) dan F(1)=1 tanpa mencampur derajat; Cocokkan keluaran 4 untuk f(e1)=2w1+3w2 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Jika f(e1)=2w1+3w2, peta bergradasi pada e1e1 memberi koefisien w1w1 sebesar 2·2=4. Latihan: Hitung citra e1e2 serta periksa bahwa derajat dua tidak bercampur dengan komponen skalar
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; T(V) memakai direct sum pangkat tensor dan elemen berdukungan derajat hingga; perkalian adalah penggabungan, bukan komutatif secara umum. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10C; Pemakai: —; Orientasi: Peta bergradasi B29-10E membawa tensor algebra menuju hasil bagi simetris yang dimulai di B29-11A; Catatan: Substitusikan f(e1)=2w1+3w2 ke definisi dan hitung hasil 4 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

</details>

<details>
<summary><strong>Bab 11: Symmetric algebra sebagai pembanding</strong></summary>

**Catatan:** Commutativity dipaksakan melalui ideal, tidak melalui pembagian factorial. Definisi Bab: S(V)=T(V)/(vw−wv), Sr grade r. Batas Bab: Field arbitrary; symmetrizer(1/r!) hanya bila r! invertible.

<details>
<summary><strong>A. Relasi symmetric</strong></summary>

**Catatan:** B29-11A (Relasi symmetric) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.

**Brief:**
- **Tujuan:** Menurunkan bentuk monomial terurut dari relasi pertukaran tanpa menyamakan hasil bagi dengan tensor semula.
- **Poin bahasan:** • menurunkan uv=vu pada quotient; • menyortir words; • memperoleh monomial spanning
- **Definisi & notasi:** Aljabar simetris adalah hasil bagi aljabar tensor oleh ideal relasi pertukaran, sehingga kata yang berbeda hanya pada urutan faktor memiliki citra sama.
- **Rumus & prosedur:** 1) Di hasil bagi tukar neighboring letters memakai uv=vu; Pada data e2e1−e1e2, hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Inversion count turun setiap pertukaran, sehingga kata berurutan rentangan Sr; Cocokkan keluaran 0 untuk e2e1−e1e2 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Dalam hasil bagi simetris, kelas e2e1−e1e2 mempunyai koefisien 1−1=0. Latihan: Urutkan e3e1e2 memakai relasi pertukaran dan catat banyaknya inversi
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10B; Pemakai: B29-11B, B29-11D; Orientasi: Relasi pertukaran B29-11A memungkinkan kata diurutkan dan mengantar model polinomial B29-11B; Catatan: Substitusikan e2e1−e1e2 ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Model polynomial</strong></summary>

**Catatan:** B29-11B (Model polynomial) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.

**Brief:**
- **Tujuan:** Membuktikan isomorfisme aljabar simetris dan polinomial melalui dua homomorfisme yang saling invers pada pembangkit.
- **Poin bahasan:** • mengirim ei ke Xi; • membangun inverse polynomial map; • membuktikan independence monomials
- **Definisi & notasi:** Model polinomial aljabar simetris mengirim basis ruang pembangkit ke variabel komutatif dan menghubungkan monomial dengan kelas kata tensor terurut.
- **Rumus & prosedur:** 1) peta T(V)→k[X1, …, Xn] membunuh J sehingga turun ke S(V); Pada data X=2,Y=3, hitung kembali nilai 16 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) peta balik Xi↦[ei] menjaga komutativitas; komposisi identitas pada pembangkit memberi isomorfisme; Cocokkan keluaran 16 untuk X=2,Y=3 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Model polinomial mengirim X²+2XY pada X=2,Y=3 menjadi 2²+2·2·3=16. Latihan: Tentukan nilai X²+2XY di titik (−1,4) dan cocokan dengan citra kelas kata
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10C, B29-11A; Pemakai: B29-11C; Orientasi: Isomorfisme polinomial B29-11B memberi basis monomial untuk menghitung dimensi di B29-11C; Catatan: Substitusikan X=2,Y=3 ke definisi dan hitung hasil 16 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Dimensi symmetric degree</strong></summary>

**Catatan:** B29-11C (Dimensi symmetric degree) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.

**Brief:**
- **Tujuan:** Menghitung dimensi komponen simetris dan memisahkan kasus ruang pembangkit nol dari rumus umum.
- **Poin bahasan:** • menghitung exponent nonnegative berjumlah r; • memakai stars-and-bars dim Sr(kⁿ)=binomial(n+r−1, r) untuk n≥1; • menyatakan kasus n=0
- **Definisi & notasi:** Komponen homogen aljabar simetris mempunyai basis monomial dengan jumlah eksponen tetap, yang dihitung melalui komposisi lemah bilangan derajat tersebut.
- **Rumus & prosedur:** 1) Pasangkan monomial X1^a1…Xn^an dengan weak komposisi r; Pada data dim V=2 dan derajat 3, hitung kembali nilai 4 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Untuk n≥1 jumlahnya binomial(n+r−1, r); pada n=0 hanya grade0 yang berdimensi1; Cocokkan keluaran 4 untuk dim V=2 dan derajat 3 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk dim V=2 dan derajat 3, banyak monomial adalah (2+3−1)(2+3−2)/2=4. Latihan: Daftarkan empat weak compositions dari 3 ke dua indeks dan pasangkan dengan monomial
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-11B; Pemakai: —; Orientasi: Hitungan monomial B29-11C menjelaskan ukuran grade, sementara B29-11D membangun proyeksi simetris ketika faktorial invertibel; Catatan: Substitusikan dim V=2 dan derajat 3 ke definisi dan hitung hasil 4 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Symmetrizer terbatas</strong></summary>

**Catatan:** B29-11D (Symmetrizer terbatas) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.

**Brief:**
- **Tujuan:** Memeriksa idempotensi simetrisasi dan menjelaskan kapan normalisasi faktorial tidak tersedia.
- **Poin bahasan:** • merata-ratakan permutasi r factors bila r! invertible; • memeriksa projection; • menolak formula di characteristic pembagi r!
- **Definisi & notasi:** Operator simetrisasi merata-ratakan semua permutasi faktor tensor ketika faktorial derajat invertibel, menghasilkan proyeksi ke tensor invariant terhadap permutasi tersebut.
- **Rumus & prosedur:** 1) Reindex sum menunjukkan PσEr=Er dan Er²=Er; Pada data 2·(1/2)=1, hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Er mematikan permutasi differences dan mengidentifikasi hasil bagi simetris dengan citra Er; Cocokkan keluaran 1 untuk 2·(1/2)=1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pada Q, dua kali koefisien e1⊗e2 dalam E2(e1⊗e2) adalah 2·(1/2)=1. Latihan: Hitung E2 pada e2⊗e1 dan periksa idempotensi tanpa menganggap pembagian dua berlaku di F2
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k. Batas unit: r! invertible di k; quotient S(V) sendiri tetap terdefinisi di semua characteristic.
- **Keterkaitan:** Alat: B29-11A; Pemakai: —; Orientasi: Operator B29-11D membandingkan quotient simetris dengan exterior, pembedaan yang diringkas di B29-11E; Catatan: Substitusikan 2·(1/2)=1 ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>E. Symmetric bukan exterior</strong></summary>

**Catatan:** B29-11E (Symmetric bukan exterior) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: S(V) adalah hasil bagi komutatif; simetrisasi ternormalisasi hanya berlaku ketika faktorial derajat invertibel pada k.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan relasi symmetric dan exterior melalui square vektor serta dimensi komponen homogen.
- **Poin bahasan:** • membandingkan relasi v² pada dua quotient; • menghitung degree2 dimensions; • menyatakan apa yang hilang
- **Definisi & notasi:** Aljabar symmetric memaksakan uv=vu, sedangkan aljabar exterior memaksakan v²=0 untuk setiap v. Kedua hasil bagi tensor algebra mempunyai komponen homogen yang umumnya berbeda. Notasi lokal: S²(k²) dan Λ²(k²).
- **Rumus & prosedur:** 1) Basis simetris adalah e1², e1e2, e2²; Pada data 3−1=2, hitung kembali nilai 2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) eksterior membunuh kedua squares dan mengidentifikasi e2e1=−e1e2, menyisakan satu basis; Cocokkan keluaran 2 untuk 3−1=2 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pada Q², dim S²=3 dan dim Λ²=1, sehingga selisih dimensi 3−1=2. dengan klaim akhir 3−1=2. Latihan: Hitung citra (e1+e2)² pada dua hasil bagi dan jelaskan sumber perbedaan.
- **Batas & asumsi:** V=Q² pada perhitungan dimensi; kedua konstruksi juga didefinisikan pada characteristic dua dengan relasi masing-masing.
- **Keterkaitan:** Alat: —; Pemakai: —; Orientasi: Kontras diagonal B29-11E memotivasi definisi alternating B29-12A tanpa mengandalkan karakteristik medan; Catatan: Uji data 3−1=2 memakai definisi Symmetric bukan exterior; hitungan eksak harus memberi 2.

</details>

</details>

<details>
<summary><strong>Bab 12: Alternating multilinear</strong></summary>

**Catatan:** Relasi v∧v=0 adalah aksioma yang aman pada characteristic2. Definisi Bab: a:Vr→U alternating bila nol saat dua argumen sama; sign permutation diturunkan. Batas Bab: Tidak mengganti alternating hanya dengan skew di char2.

<details>
<summary><strong>A. Dua argumen sama</strong></summary>

**Catatan:** B29-12A (Dua argumen sama) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.

**Brief:**
- **Tujuan:** Menghapus suku berindeks berulang melalui syarat diagonal tanpa menggunakan pembagian dua.
- **Poin bahasan:** • memakai definisi alternating; • menguji diagonal; • memperluas nilai basis
- **Definisi & notasi:** Peta alternating bernilai nol pada setiap masukan dengan dua slot sama, dan syarat ini dipertahankan ketika slot lain dibekukan.
- **Rumus & prosedur:** 1) Ambil bentuk alternating a:V^r→k dan masukan dengan vi=vj untuk i≠j; substitusikan ke syarat diagonal sehingga a(v1, …, vr)=0 tanpa membagi skalar 2; Pada data v=(1,2), hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Bentangkan setiap vi=Σm cim em menggunakan multilinearitas; setiap suku dengan dua indeks basis sama bernilai 0 sehingga hanya indeks berbeda yang perlu dijumlahkan; Cocokkan keluaran 0 untuk v=(1,2) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Determinan dua kolom sama pada v=(1,2) ialah 1·2−2·1=0, sesuai syarat alternating. Latihan: Gunakan multilinearitas untuk menunjukkan setiap suku berindeks berulang lenyap pada bentuk berderajat tiga
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-01C; Pemakai: B29-12B, B29-12D; Orientasi: Syarat diagonal di B29-12A adalah titik awal polarisasi yang menurunkan tanda pertukaran di B29-12B; Catatan: Substitusikan v=(1,2) ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Swap dari polarization</strong></summary>

**Catatan:** B29-12B (Swap dari polarization) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.

**Brief:**
- **Tujuan:** Membuktikan aturan pertukaran tanda pada semua karakteristik dengan membentangkan empat suku diagonal.
- **Poin bahasan:** • mengevaluasi dua slot u+v yang sama; • membatalkan diagonal; • memperoleh a(..., u, v, ...)=-a(..., v, u, ...)
- **Definisi & notasi:** Polarisasi diagonal alternating menurunkan hukum perubahan tanda pertukaran dengan mengevaluasi jumlah dua vektor pada dua slot dan membatalkan nilai diagonal.
- **Rumus & prosedur:** 1) kembangkan nilai nol a(…, u+v, …, u+v, …) menjadi empat suku; Pada data a(e1,e2)+a(e2,e1), hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Dua diagonal nol, jadi dua cross suku jumlah nol; inilah pertukaran tanda tanpa pembagian2; Cocokkan keluaran 0 untuk a(e1,e2)+a(e2,e1) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk determinant, a(e1,e2)+a(e2,e1)=1+(−1)=0 setelah ekspansi diagonal. Latihan: Bentangkan a(u+v,u+v)=0 dan pisahkan dua suku silang tanpa membagi dua
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-12A; Pemakai: B29-12C; Orientasi: Tanda pertukaran B29-12B menggerakkan indeks berulang agar bersebelahan pada B29-12C; Catatan: Substitusikan a(e1,e2)+a(e2,e1) ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Repeated basis index</strong></summary>

**Catatan:** B29-12C (Repeated basis index) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.

**Brief:**
- **Tujuan:** Membuktikan lenyapnya suku berulang tanpa menganggap perubahan tanda sendiri sudah memaksa nilai nol.
- **Poin bahasan:** • menukar posisi hingga index sama berdampingan; • alternating membuat nol; • menyortir index tersisa
- **Definisi & notasi:** Indeks basis berulang dalam evaluasi alternating menyebabkan nilai nol setelah dua salinan dibawa berdekatan melalui pertukaran dengan tanda yang sesuai.
- **Rumus & prosedur:** 1) Untuk a(e_i1, …, e_ir) dengan ip=iq dan p<q, pindahkan e_iq ke dekat e_ip melalui pertukaran bersebelahan sambil mengalikan nilai dengan (−1)^(q−p−1); Pada data a(e2,e1,e2), hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Setelah dua masukan sama bersebelahan, sifat alternating memberi nilai 0; faktor tanda tetap mengalikan nol sehingga suku awal juga nol, termasuk di karakteristik dua; Cocokkan keluaran 0 untuk a(e2,e1,e2) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Nilai determinant a(e2,e1,e2)=0 karena dua argumen berulang, jadi koefisien suku itu nol. Latihan: Tukar argumen bersebelahan sampai dua indeks sama berdekatan dan catat tanda setiap pertukaran
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-12B; Pemakai: B29-12E; Orientasi: Lenyapnya indeks berulang di B29-12C diuji pada karakteristik dua melalui contoh B29-12D; Catatan: Substitusikan a(e2,e1,e2) ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Char2 counterexample</strong></summary>

**Catatan:** B29-12D (Char2 counterexample) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.

**Brief:**
- **Tujuan:** Pembaca mampu membantah identifikasi skew dengan alternating ketika karakteristik field dua.
- **Poin bahasan:** • mengambil b(x, y)=xy pada F2; • skew karena −1=1; • diagonal b(1,1)=1 melanggar alternating
- **Definisi & notasi:** Bentuk alternating harus bernilai nol saat dua argumen sama. Skew hanya mensyaratkan perubahan tanda pada pertukaran argumen, yang di karakteristik dua tidak lagi memaksa diagonal nol. Notasi lokal: b:F2×F2→F2, b(x, y)=xy.
- **Rumus & prosedur:** 1) Di F2 nilai−b(y, x)=b(x, y) karena −1=1; Pada data b(1,1)=1, hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Akan tetapi b(1,1)=1, jadi skew tidak cukup menjadi alternating; Cocokkan keluaran 1 untuk b(1,1)=1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Di F2, bentuk b(x, y)=xy memenuhi b(x, y)=−b(y, x) tetapi b(1,1)=1 sehingga tidak alternating. Latihan: Tuliskan tabel keempat nilai b dan periksa secara terpisah sifat bilinear, skew, dan diagonal nol.
- **Batas & asumsi:** Field F2 untuk counterexample; inferensi diagonal dari pembagian 2 tidak tersedia.
- **Keterkaitan:** Alat: B29-12A; Pemakai: B29-18C; Orientasi: Counterexample B29-12D menunjukkan diagonal nol tidak boleh diganti skew saja; B29-12E menyusun pemfaktoran bentuk alternating; Catatan: Uji data b(1,1)=1 memakai definisi Char2 counterexample; hitungan eksak harus memberi 1.

</details>

<details>
<summary><strong>E. Faktorisasi bentuk alternating</strong></summary>

**Catatan:** B29-12E (Faktorisasi bentuk alternating) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Sifat alternating didefinisikan lewat diagonal nol; identitas tanda diturunkan tanpa membagi 2, termasuk pada karakteristik dua.

**Brief:**
- **Tujuan:** Pembaca mampu merekonstruksi peta alternating dari nilai pada indeks basis meningkat dan memfaktorkannya melalui wedge.
- **Poin bahasan:** • menentukan nilai pada tuple basis meningkat; • mengembangkan melalui signed permutations; • membuktikan uniqueness
- **Definisi & notasi:** Nilai peta alternating pada repeated basis indices nol dan pada urutan berbeda ditentukan tanda permutasi. Karena itu koefisien pada indeks meningkat memberi peta linear tunggal pada ΛrV. Notasi lokal: aI=a(e_i1, …, e_ir) untuk index meningkat.
- **Rumus & prosedur:** 1) Tulis vi=Σj cij ej dan bentangkan a(v1, …, vr)=Σj1, …, jr c1j1…crjr a(e_j1, …, e_jr); hapus suku yang mempunyai dua indeks sama karena nilainya nol; Pada data a(e1+e2,e3)=−1+4=3, hitung kembali nilai 3 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Urutkan tiap indeks tersisa memakai tanda permutasi, lalu tetapkan A(e_i1∧…∧e_ir)=a(e_i1, …, e_ir) untuk i1<…<ir; perluasan linear A memenuhi A(v1∧…∧vr)=a(v1, …, vr); Cocokkan keluaran 3 untuk a(e1+e2,e3)=−1+4=3 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Bentuk alternating dengan a(e1,e2)=2, a(e1,e3)=−1, a(e2,e3)=4 memberi a(e1+e2,e3)=−1+4=3. Latihan: Hitung a(e2+e3,e1−e2) melalui ekspansi basis.
- **Batas & asumsi:** Basis finite V tetap dan field Q pada angka contoh; diagonal nol tetap ditetapkan bila karakteristik berubah.
- **Keterkaitan:** Alat: B29-12C, B29-04D; Pemakai: B29-13C; Orientasi: Faktorisasi B29-12E menjadi jembatan menuju ideal kuadrat yang mengonstruksi aljabar exterior di B29-13A; Catatan: Uji data a(e1+e2,e3)=−1+4=3 memakai definisi Faktorisasi bentuk alternating; hitungan eksak harus memberi 3.

</details>

</details>

<details>
<summary><strong>Bab 13: Exterior algebra dari ideal kuadrat</strong></summary>

**Catatan:** Quotient homogeneous memaksakan square zero semua vector, bukan hanya basis tanpa cross relations. Definisi Bab: Λ(V)=T(V)/(v²:v∈V); wedge ditulis ∧; Λr grade r. Batas Bab: Untuk semua characteristic, pure v∧v=0.

<details>
<summary><strong>A. Ideal diagonal</strong></summary>

**Catatan:** B29-13A (Ideal diagonal) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.

**Brief:**
- **Tujuan:** Menunjukkan relasi kuadrat menghasilkan ideal homogen dan perkalian bergradasi yang turun dengan sah.
- **Poin bahasan:** • membentuk two-sided ideal generated semua v²; • grade relations homogeneous; • mendefinisikan quotient algebra
- **Definisi & notasi:** Ideal diagonal exterior dibangkitkan kuadrat semua vektor pada derajat dua aljabar tensor dan bersifat homogen sehingga hasil baginya tetap bergradasi.
- **Rumus & prosedur:** 1) pembangkit v² berada grade2 sehingga ideal homogen; Pada data e1²=0, hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) hasil bagi bergradasi mematikan setiap square dan mewarisi associative multiplication dari T(V); Cocokkan keluaran 0 untuk e1²=0 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Dalam hasil bagi exterior, kelas e1²=0 karena e1² termasuk pembangkit ideal diagonal. Latihan: Periksa bahwa ideal yang dibangkitkan v² homogen dan bahwa hasil bagi tetap mempunyai derajat
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-10B; Pemakai: B29-13B, B29-13C, B29-13E; Orientasi: Ideal diagonal B29-13A menghapus kuadrat dan menghasilkan relasi silang yang diturunkan di B29-13B; Catatan: Substitusikan e1²=0 ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Cross relation exterior</strong></summary>

**Catatan:** B29-13B (Cross relation exterior) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.

**Brief:**
- **Tujuan:** Menurunkan antikomutativitas wedge dari relasi kuadrat termasuk di karakteristik dua.
- **Poin bahasan:** • memakai (u+v)²−u²−v²; • memperoleh uv+vu=0 dalam quotient; • tidak membagi2
- **Definisi & notasi:** Relasi silang exterior diperoleh dengan membentangkan kuadrat jumlah dua vektor dan menghapus kuadrat masing-masing vektor di dalam ideal diagonal.
- **Rumus & prosedur:** 1) Ketiga squares berada ideal I; Pada data e1∧e2+e2∧e1, hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) citra uv+vu nol dalam Λ(V), maka u∧v=−v∧u juga ketika char2; Cocokkan keluaran 0 untuk e1∧e2+e2∧e1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Dari (e1+e2)²=0 dan e1²=e2²=0 diperoleh e1∧e2+e2∧e1=1+(−1)=0. Latihan: Turunkan aturan pertukaran untuk u∧v pada char2 tanpa menyimpulkan wedge menjadi simetris biasa
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-13A; Pemakai: B29-13E, B29-14A, B29-18C; Orientasi: Relasi silang B29-13B memberi aturan tanda bagi universal property alternating B29-13C; Catatan: Substitusikan e1∧e2+e2∧e1 ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Universal alternating algebra</strong></summary>

**Catatan:** B29-13C (Universal alternating algebra) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.

**Brief:**
- **Tujuan:** Memeriksa hipotesis kuadrat citra sebelum menurunkan homomorfisme dari aljabar tensor ke aljabar exterior.
- **Poin bahasan:** • memperluas linear f:V→A dengan f(v)²=0; • ideal masuk kernel; • faktor unik hom algebra
- **Definisi & notasi:** Sifat universal exterior memfaktorkan peta linear ke aljabar bersatuan yang mematikan kuadrat citra setiap vektor melalui hasil bagi ideal diagonal.
- **Rumus & prosedur:** 1) universal algebra peta T(f) mematikan semua pembangkit v² dari I; Pada data a(e1,e2), hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Factor melalui Λ(V); keunikan mengikuti pembangkit V dan unit; Cocokkan keluaran 1 untuk a(e1,e2) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Determinan membentuk peta alternating dan memberi a(e1,e2)=1·1−0·0=1. Latihan: Verifikasi peta pada V² mematikan diagonal sebelum menurunkan homomorfisme aljabar exterior
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-12E, B29-13A; Pemakai: B29-13D; Orientasi: Peta universal B29-13C memastikan transformasi linear turun ke exterior, yang diformalkan B29-13D; Catatan: Substitusikan a(e1,e2) ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Functor exterior</strong></summary>

**Catatan:** B29-13D (Functor exterior) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.

**Brief:**
- **Tujuan:** Membuktikan peta exterior terdefinisi pada kelas hasil bagi dan mempertahankan komposisi serta derajat.
- **Poin bahasan:** • mengirim v₁∧...∧vr ke f(v₁)∧...∧f(vr); • memeriksa ideal square; • komposisi terjaga
- **Definisi & notasi:** Peta exterior suatu transformasi linear diperoleh dari peta aljabar tensor yang mengirim ideal kuadrat domain ke ideal kuadrat kodomain.
- **Rumus & prosedur:** 1) Tensor peta T(f) mengirim v² ke f(v)², sehingga preserves square ideal; Pada data Λ²f(e1∧e3), hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) terinduksi hasil bagi peta menjaga derajat dan komposisi pada pembangkit wedges; Cocokkan keluaran 0 untuk Λ²f(e1∧e3) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Proyeksi f:Q³→Q² mengirim e3 ke nol, maka Λ²f(e1∧e3)=0·1=0. Latihan: Hitung citra e1∧e2 dan e2∧e3 untuk membedakan pasangan yang bertahan dan yang lenyap
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-13C, B29-06A; Pemakai: B29-15B, B30-16D; Orientasi: Functor exterior B29-13D menjaga derajat, lalu B29-13E memakai relasi kuadrat untuk meniadakan grade tinggi; Catatan: Substitusikan Λ²f(e1∧e3) ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>E. Grade degree tinggi</strong></summary>

**Catatan:** B29-13E (Grade degree tinggi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua.

**Brief:**
- **Tujuan:** Membuktikan lenyapnya seluruh komponen derajat tinggi melalui prinsip banyaknya indeks dan keluarga perentang.
- **Poin bahasan:** • memakai repeated index untuk r>n; • menunjukkan ΛrV=0; • membedakan total algebra dan grade tunggal
- **Definisi & notasi:** Komponen exterior berderajat lebih besar dari dimensi ruang adalah nol karena setiap suku ekspansi basis mempunyai indeks yang berulang.
- **Rumus & prosedur:** 1) kembangkan r factors dalam n-element basis; Pada data dim V=3, hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Pigeonhole memberi berulang index setiap suku, semuanya nol; karena suku rentangan, ΛrV=0; Cocokkan keluaran 0 untuk dim V=3 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk dim V=3, setiap wedge empat basis memuat indeks berulang sehingga dim Λ⁴V=0. Latihan: Tunjukkan pigeonhole untuk empat indeks yang dipilih dari {1,2,3} dan hubungkan dengan relasi kuadrat
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Λ(V)=T(V)/I dengan I dibangkitkan semua v²; relasi diagonal tetap diperlukan di karakteristik dua. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-13A, B29-13B; Pemakai: —; Orientasi: Batas derajat di B29-13E membatasi daftar wedge yang perlu diurutkan pada B29-14A; Catatan: Substitusikan dim V=3 ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

</details>

<details>
<summary><strong>Bab 14: Basis wedge dan sign model</strong></summary>

**Catatan:** Model subset membuktikan independence yang tidak diberi bukti di dokumentasi software. Definisi Bab: eI=e_i1∧...∧e_ir, index meningkat; product subset nol jika overlap, lainnya sign inversions. Batas Bab: Sign−1=1 di char2 tetapi overlap tetap nol.

<details>
<summary><strong>A. Spanning wedge terurut</strong></summary>

**Catatan:** B29-14A (Spanning wedge terurut) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.

**Brief:**
- **Tujuan:** Mengurutkan wedge umum sambil mencatat tanda dan memisahkan argumen perentangan dari kebebasan linear.
- **Poin bahasan:** • menyortir index; • meniadakan repeated index; • menulis kombinasi eI
- **Definisi & notasi:** Wedge basis terurut adalah hasil kali anggota basis dengan indeks meningkat, yang merentang komponen exterior melalui pertukaran bertanda dan penghapusan pengulangan.
- **Rumus & prosedur:** 1) Untuk hasil kali e_i1∧…∧e_ir, tukar setiap pasangan bersebelahan yang tidak terurut memakai ej∧ei=−ei∧ej sambil mencatat setiap faktor tanda; Pada data e3∧e1, hitung kembali nilai -1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Jika dua indeks sama muncul, pindahkan keduanya berdekatan dan gunakan ei∧ei=0; jika tidak, hasilnya ±e_j1∧…∧e_jr dengan j1<…<jr, sehingga suku terurut merentang; Cocokkan keluaran -1 untuk e3∧e1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pertukaran satu pasang memberi e3∧e1=−e1∧e3 dengan koefisien=−1. Latihan: Urutkan e3∧e1∧e2 dan hitung tanda total dari jumlah inversinya
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-13B; Pemakai: B29-14B, B29-14C, B29-14E, B29-15E; Orientasi: Aturan pertukaran di B29-14A merentangkan wedge terurut, dan B29-14B memberi model subset untuk melacak tanda; Catatan: Substitusikan e3∧e1 ke definisi dan hitung hasil -1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Model subset asosiatif</strong></summary>

**Catatan:** B29-14B (Model subset asosiatif) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.

**Brief:**
- **Tujuan:** Memverifikasi asosiativitas model subset melalui penghitungan inversi dan pemeriksaan kasus irisan.
- **Poin bahasan:** • menghitung inversion counts gabungan; • menunjukkan dua grouping memberi sign sama; • memakai overlap untuk kasus nol
- **Definisi & notasi:** Model subset exterior memakai satu vektor basis untuk setiap subset indeks dan perkalian bertanda menurut jumlah inversi, dengan hasil nol jika subset beririsan.
- **Rumus & prosedur:** 1) Bagi I, J, K yang saling lepas, hitung inv(I, J)+inv(I∪J, K)=inv(I, J)+inv(I, K)+inv(J, K) sebagai jumlah pasangan indeks yang melintasi urutan; Pada data e2⋆e1, hitung kembali nilai -1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Bandingkan dengan inv(J, K)+inv(I, J∪K) yang memberi jumlah sama; tanda kedua pengelompokan sama, sedangkan irisan tak kosong membuat keduanya 0 oleh aturan perkalian model subset; Cocokkan keluaran -1 untuk e2⋆e1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Dalam model subset, e2⋆e1=−e1∧e2 karena terdapat satu inversi, jadi koefisiennya 0−1=−1. Latihan: Hitung tanda produk subset {1,3}⋆{2} dengan menjumlahkan inversi yang melintasi blok
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-14A; Pemakai: B29-14C; Orientasi: Asosiativitas model B29-14B memungkinkan pemetaan wedge ke basis subset yang membuktikan independence di B29-14C; Catatan: Substitusikan e2⋆e1 ke definisi dan hitung hasil -1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Independence melalui model</strong></summary>

**Catatan:** B29-14C (Independence melalui model) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.

**Brief:**
- **Tujuan:** Menutup celah antara perentangan dan basis dengan membangun peta ke model independen yang memenuhi relasi kuadrat.
- **Poin bahasan:** • membuat algebra basis formal subsets; • vector squares nol melalui cancellation; • universal quotient map memberi independence
- **Definisi & notasi:** Pembuktian kebebasan wedge melalui model subset memetakan wedge terurut ke vektor basis subset berbeda sehingga setiap relasi linear dapat diuji koefisiennya.
- **Rumus & prosedur:** 1) Pada subset algebra, v=Σai u{i} memenuhi v²=0 dari diagonal nol dan cross cancellations; Pada data dim Λ²(Q³)=3, hitung kembali nilai 3 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) peta Λ(V)→A mengirim wedges meningkat ke basis uI, sehingga setiap linear relation koefisien nol; Cocokkan keluaran 3 untuk dim Λ²(Q³)=3 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Tiga citra subset {1,2},{1,3},{2,3} menjadi basis berbeda sehingga dim Λ²(Q³)=3. Latihan: Terapkan peta ke model subset untuk menolak relasi linear di antara tiga wedge tersebut
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-14A, B29-14B; Pemakai: B29-14D, B29-14E, B29-15E; Orientasi: Basis di B29-14C membuka hitungan binomial per grade pada B29-14D; Catatan: Substitusikan dim Λ²(Q³)=3 ke definisi dan hitung hasil 3 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Dimensi grade dan total</strong></summary>

**Catatan:** B29-14D (Dimensi grade dan total) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung dimensi setiap derajat exterior dan jumlah seluruh derajat dari model subset.
- **Poin bahasan:** • menghitung subsets ukuran r; • memperoleh binomial(n, r); • menjumlahkan menjadi 2ⁿ
- **Definisi & notasi:** Basis ΛrV diindeks subset ukuran r dari basis V, sehingga dimensinya binomial(n, r). Aljabar exterior total adalah jumlah langsung semua derajat, dengan dimensi 2^n jika dim V=n. Notasi lokal: dim ΛrV=binomial(n, r).
- **Rumus & prosedur:** 1) Hitung subsets I ukuran r pada basis eksterior; Pada data 1+4+6+4+1=16, hitung kembali nilai 16 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Jumlahkan semua r:Σr binomial(n, r)=2ⁿ; untuk n=4, grade2 mempunyai6 basis; Cocokkan keluaran 16 untuk 1+4+6+4+1=16 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk V=Q⁴, dimensi grade 0 sampai 4 memberi 1+4+6+4+1=16. dengan klaim akhir 1+4+6+4+1=16. Latihan: Daftar enam wedge basis derajat dua dan buktikan grade lima kosong.
- **Batas & asumsi:** n finite dan 0≤r≤n untuk koefisien nonzero; derajat nol memiliki basis scalar 1.
- **Keterkaitan:** Alat: B29-14C; Pemakai: B29-15A, B29-15D, B29-16A, B29-18D; Orientasi: Hitungan dimensi B29-14D memastikan komponen mana yang memuat top wedge sebelum ekspansi di B29-14E; Catatan: Uji data 1+4+6+4+1=16 memakai definisi Dimensi grade dan total; hitungan eksak harus memberi 16.

</details>

<details>
<summary><strong>E. Ekspansi wedge eksplisit</strong></summary>

**Catatan:** B29-14E (Ekspansi wedge eksplisit) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Basis wedge dan model subset memakai basis hingga terurut; tanda ditentukan jumlah inversi dan irisan subset menghasilkan nol.

**Brief:**
- **Tujuan:** Pembaca mampu mengekspansi wedge kombinasi linear dan mengurutkan indeks dengan tanda yang tepat.
- **Poin bahasan:** • mengalikan bilinear; • menghapus diagonal; • mengumpulkan signs
- **Definisi & notasi:** Ekspansi wedge memakai bilinearitas kemudian relasi ei∧ei=0 dan ej∧ei=−ei∧ej. Basis eij selalu diambil dengan i<j agar setiap koefisien dapat dibandingkan. Notasi lokal: e12=e1∧e2, e13, e23.
- **Rumus & prosedur:** 1) kembangkan (e1+e2)∧(e2+e3) menjadi e12+e13+e22+e23; Pada data koefisien e13=6, hitung kembali nilai 6 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) e22=0, maka koefisien tiga basis tersisa semuanya1; Cocokkan keluaran 6 untuk koefisien e13=6 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Ekspansi (2e1+e2)∧(e1+3e3) memberi −e12+6e13+3e23, sehingga koefisien e13=6. Latihan: Hitung (e1−e3)∧(e2+e3) dalam basis e12,e13,e23.
- **Batas & asumsi:** V=Q³ dan derajat dua pada contoh; tanda minus dipahami sebagai skalar field, bukan urutan baru pada basis.
- **Keterkaitan:** Alat: B29-14A, B29-14C; Pemakai: B29-16B; Orientasi: Koefisien eksplisit B29-14E memberi cara membaca tindakan linear pada top degree di B29-15A; Catatan: Uji data koefisien e13=6 memakai definisi Ekspansi wedge eksplisit; hitungan eksak harus memberi 6.

</details>

</details>

<details>
<summary><strong>Bab 15: Top wedge dan determinant</strong></summary>

**Catatan:** Determinant memperoleh makna intrinsik sebagai scalar pada garis tertinggi. Definisi Bab: dim V=n, ω=e1∧...∧en; Λn f(ω)=det(f)ω. Batas Bab: Definisi determinant dasar Buku10 dipakai, bukan dibangun ulang penuh.

<details>
<summary><strong>A. Top degree satu dimensi</strong></summary>

**Catatan:** B29-15A (Top degree satu dimensi) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.

**Brief:**
- **Tujuan:** Mengidentifikasi komponen tertinggi sebagai ruang satu dimensi dan menangani pergantian generator garis itu.
- **Poin bahasan:** • memakai basis wedge; • menunjukkan ΛnV=kω; • memilih orientation basis tanpa geometri
- **Definisi & notasi:** Pangkat exterior tertinggi ruang berdimensi hingga adalah garis yang dibangkitkan wedge semua anggota basis, dengan koefisien unik untuk setiap elemennya.
- **Rumus & prosedur:** 1) Basis ΛnV hanya satu wedge meningkat ω; Pada data dim Λ³V=1, hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Setiap top-derajat element adalah aω secara unik; ganti basis hanya mengganti pembangkit garis; Cocokkan keluaran 1 untuk dim Λ³V=1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk V=Q³, garis top Λ³V dibangkitkan e1∧e2∧e3 sehingga dim Λ³V=1. Latihan: Nyatakan koefisien unik setiap elemen top-degree relatif terhadap generator itu
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-14D; Pemakai: B29-15B; Orientasi: Garis top B29-15A memberi tempat satu skalar tindakan, yang dihitung sebagai determinan pada B29-15B; Catatan: Substitusikan dim Λ³V=1 ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Coefficient determinant</strong></summary>

**Catatan:** B29-15B (Coefficient determinant) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.

**Brief:**
- **Tujuan:** Memperoleh rumus determinan bertanda dari ekspansi wedge dan memeriksa konvensi kolom matriks.
- **Poin bahasan:** • mengembangkan f(e1)∧...∧f(en); • hanya permutasi survive; • coefficient signed sum
- **Definisi & notasi:** Determinan suatu endomorfisme adalah koefisien tindakannya pada garis exterior tertinggi, dihitung dari suku permutasi ekspansi citra seluruh anggota basis.
- **Rumus & prosedur:** 1) kembangkan f(e1)∧…∧f(en); suku dengan index berulang nol; Pada data A=[[1,2],[3,4]], hitung kembali nilai -2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) suku permutasi memberi Σπ sgnπ∏j Aπ(j), j=det A sebagai koefisien ω; Cocokkan keluaran -2 untuk A=[[1,2],[3,4]] dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Matriks A=[[1,2],[3,4]] memberi coefficient top wedge 1·4−2·3=−2. Latihan: Kembangkan f(e1)∧f(e2) dan pasangkan dua suku permutasi dengan determinan A
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-13D, B29-15A; Pemakai: B29-15C, B29-15D, B29-16E, B29-18D; Orientasi: Ekspansi determinan di B29-15B membuat aturan komposisi tindakan top dapat dibuktikan pada B29-15C; Catatan: Substitusikan A=[[1,2],[3,4]] ke definisi dan hitung hasil -2 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Multiplikativitas top action</strong></summary>

**Catatan:** B29-15C (Multiplikativitas top action) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.

**Brief:**
- **Tujuan:** Menurunkan determinan komposisi dari functorialitas exterior tanpa mengasumsikan matriks kedua peta invertibel.
- **Poin bahasan:** • memakai functor Λn pada composition; • mengalikan scalars; • memperoleh det(fg)=det f det g
- **Definisi & notasi:** Multiplikativitas determinan berasal dari komposisi dua tindakan pada garis exterior tertinggi yang masing-masing bekerja sebagai perkalian oleh satu skalar.
- **Rumus & prosedur:** 1) terapkan functor komposisi pada ω; Pada data det A det B=(2·3)(1·4)=24, hitung kembali nilai 24 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) skalar dua actions menjadi det f det g, sedangkan action komposisi skalar det(fg); kesamaan follows pada garis tak nol; Cocokkan keluaran 24 untuk det A det B=(2·3)(1·4)=24 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk A=diag(2,3) dan B=diag(1,4), det A det B=(2·3)(1·4)=24. Latihan: Bandingkan skalar tindakan Λ²(AB) dengan produk skalar tindakan Λ²A dan Λ²B
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-06B, B29-15B; Pemakai: —; Orientasi: Multiplikativitas pada B29-15C dipakai sebagai cek, sedangkan B29-15D membaca rank dari lenyapnya pangkat exterior; Catatan: Substitusikan det A det B=(2·3)(1·4)=24 ke definisi dan hitung hasil 24 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Rank melalui exterior powers</strong></summary>

**Catatan:** B29-15D (Rank melalui exterior powers) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.

**Brief:**
- **Tujuan:** Menghitung pangkat transformasi melalui wedge citra dan membuktikan kriteria lenyap untuk derajat yang melampaui pangkat.
- **Poin bahasan:** • memilih basis image rank s; • Λr f nonzero iff r≤s untuk r≥1; • menguji minors
- **Definisi & notasi:** Pangkat transformasi linear menentukan pangkat exterior pertama yang lenyap karena jumlah citra basis bebas membatasi ukuran wedge yang tetap tak nol.
- **Rumus & prosedur:** 1) Pilih basis domain dengan first s citra basis citra dan remaining di ruang nol; Pada data f=diag(1,1,0), hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Λrf memetakan beberapa basis wedge tak nol iff r≤s; untuk r>s semuanya nol; Cocokkan keluaran 1 untuk f=diag(1,1,0) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk f=diag(1,1,0) pada Q³, rank(Λ²f)=1 karena hanya e12 bertahan. Latihan: Hitung pula Λ³f dan hubungkan lenyapnya wedge berderajat tiga dengan peringkat f
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-14D, B29-15B; Pemakai: —; Orientasi: Batas rank pada B29-15D membantu menafsirkan kapan wedge sebuah keluarga bebas pada B29-15E; Catatan: Substitusikan f=diag(1,1,0) ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>E. Independence criterion</strong></summary>

**Catatan:** B29-15E (Independence criterion) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan.

**Brief:**
- **Tujuan:** Membuktikan kedua arah kriteria dengan ekspansi relasi linear dan perluasan keluarga bebas ke basis.
- **Poin bahasan:** • memperluas independent tuple ke basis; • wedge nonzero; • dependent tuple memberi zero lewat multilinearity
- **Definisi & notasi:** Kriteria kebebasan exterior menyatakan wedge suatu keluarga vektor tidak nol tepat ketika keluarga itu bebas linear di atas medan yang sama.
- **Rumus & prosedur:** 1) Jika v1, …, vr bergantung linear, pilih koefisien tak nol pada Σi ai vi=0 lalu selesaikan satu vi melalui yang lain; ekspansi v1∧…∧vr hanya menyisakan suku berulang yang nol; Pada data u=(1,2), hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Jika v1, …, vr bebas linear, perluas ke basis V; hasil v1∧…∧vr adalah satu anggota basis ΛrV, sehingga tidak nol dan kedua arah kriteria telah dibuktikan; Cocokkan keluaran 0 untuk u=(1,2) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk u=(1,2) dan w=(2,4), koefisien u∧w ialah 1·4−2·2=0. Latihan: Pilih pasangan bebas e1,e2 lalu tunjukkan wedge-nya mempunyai koefisien tak nol
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; V berdimensi n berhingga; determinant adalah tindakan pada ΛⁿV dan klaim pangkat memakai peta linear atas medan. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-14A, B29-14C; Pemakai: —; Orientasi: Kriteria kebebasan B29-15E beralih ke pasangan dual exterior yang mendeteksi koefisien wedge pada B29-16A; Catatan: Substitusikan u=(1,2) ke definisi dan hitung hasil 0 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

</details>

<details>
<summary><strong>Bab 16: Dual wedge dan contraction</strong></summary>

**Catatan:** Pairing determinant dan interior product adalah operasi aljabar, tanpa differential forms. Definisi Bab: φ∈V*, iφ(v₁∧...∧vr)=Σj(−1)^(j−1)φ(vj)v₁∧...omit vj...∧vr. Batas Bab: Tidak ada exterior derivative/manifold.

<details>
<summary><strong>A. Pairing exterior dual</strong></summary>

**Catatan:** B29-16A (Pairing exterior dual) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung pasangan dual exterior melalui determinan evaluasi serta menjelaskan perubahan tanda akibat pertukaran faktor.
- **Poin bahasan:** • mendefinisikan pairing determinant φi(vj); • alternating menjamin descent; • dual bases memberi nondegenerate
- **Definisi & notasi:** Pasangan exterior dual memperluas evaluasi V*×V secara alternating ke Λr(V*)×Λr(V). Pada masukan murni nilainya det(φi(vj)) dengan urutan faktor tetap. Notasi lokal: 〈φ1∧…∧φr, v1∧…∧vr〉=det(φi(vj)).
- **Rumus & prosedur:** 1) Bentuk matriks Mij=φi(vj) lalu definisikan pasangan dengan det M; pertukaran atau pengulangan dua vektor maupun kovektor memberi aturan alternating sehingga pasangan turun ke Λr; Pada data det[[0,1],[1,0]]=−1, hitung kembali nilai -1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Pada basis dual terurut εI dan eJ, hitung 〈εI, eJ〉=δIJ; matriks pasangan identitas, sehingga setiap vektor tak nol berpasangan tak nol dengan sedikitnya satu anggota basis dual; Cocokkan keluaran -1 untuk det[[0,1],[1,0]]=−1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pada Λ²(Q³), det[[1,0],[0,1]]=1 untuk (ε1∧ε3,e1∧e3), sedangkan det[[0,1],[1,0]]=−1 setelah urutan vektor ditukar. dengan klaim akhir det[[0,1],[1,0]]=−1. Latihan: Hitung pairing (ε1+ε2)∧ε3 dengan e2∧(e1+e3).
- **Batas & asumsi:** V=Q³ pada contoh dan r=2; pasangan ditentukan oleh evaluasi dual, bukan oleh pilihan hasil kali dalam.
- **Keterkaitan:** Alat: B29-02A, B29-14D; Pemakai: B29-16B, B29-16E; Orientasi: Determinan evaluasi B29-16A menetapkan pairing yang harus dihormati oleh kontraksi pada B29-16B; Catatan: Uji data det[[0,1],[1,0]]=−1 memakai definisi Pairing exterior dual; hitungan eksak harus memberi -1.

</details>

<details>
<summary><strong>B. Contraction well-defined</strong></summary>

**Catatan:** B29-16B (Contraction well-defined) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan kontraksi pada hasil bagi exterior dan menghitung tanda setiap suku yang dihapus.
- **Poin bahasan:** • memeriksa repeated-slot cancellation; • menurunkan formula ke quotient; • menurunkan grade satu
- **Definisi & notasi:** Kontraksi oleh φ∈V* adalah peta iφ:ΛrV→Λ^(r−1)V yang mengevaluasi satu faktor lalu menghapusnya dengan tanda (−1)^(j−1). Rumus ini harus mematikan relasi alternating. Notasi lokal: iφ:ΛrV→Λ^(r−1)V.
- **Rumus & prosedur:** 1) Pada murni wedge jumlahkan penghapusan slot j dengan koefisien(−1)^(j−1)φ(vj); Pada data koefisien e13=−1, hitung kembali nilai -1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) berulang-slot input menghasilkan pasangan suku berlawanan tanda; karena itu formula turun ke hasil bagi; Cocokkan keluaran -1 untuk koefisien e13=−1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Kontraksi iε2 pada e1∧e2∧e3 memberi −e1∧e3 dengan koefisien e13=−1 karena hanya suku indeks kedua bertahan. Latihan: Hitung i_(ε1+ε3)(e1∧e2∧e3) dan periksa gradenya.
- **Batas & asumsi:** r≥1; untuk derajat nol kontraksi didefinisikan nol dan bukan menghasilkan derajat negatif.
- **Keterkaitan:** Alat: B29-14E, B29-16A; Pemakai: B29-16C; Orientasi: Well-definedness B29-16B memastikan kontraksi dapat dihitung pada hasil kali wedge di B29-16C; Catatan: Uji data koefisien e13=−1 memakai definisi Contraction well-defined; hitungan eksak harus memberi -1.

</details>

<details>
<summary><strong>C. Graded Leibniz contraction</strong></summary>

**Catatan:** B29-16C (Graded Leibniz contraction) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan aturan Leibniz kontraksi dengan tanda yang ditentukan derajat faktor kiri.
- **Poin bahasan:** • membagi sum menurut dua blocks; • menghitung sign crossing; • memperoleh iφ(a∧b)=iφ(a)∧b+(−1)^deg a a∧iφ(b)
- **Definisi & notasi:** Aturan Leibniz berderajat untuk kontraksi menyatakan iφ(a∧b)=iφ(a)∧b+(−1)^p a∧iφ(b) bagi a homogen berderajat p. Homogen berarti seluruh sukunya berada pada satu derajat exterior. Notasi lokal: a∈ΛpV, b∈ΛqV.
- **Rumus & prosedur:** 1) Pisahkan removal sum menjadi slot di a dan di b; Pada data iε2(e1∧e2∧e3)=−1, hitung kembali nilai -1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Slot b melewati p slots sehingga tanda tambahan(−1)^p; hasil iφ(a∧b)=iφ(a)∧b+(−1)^p a∧iφ(b); Cocokkan keluaran -1 untuk iε2(e1∧e2∧e3)=−1 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk a=e1∧e2, b=e3, φ=ε2, rumus kontraksi memberi koefisien iε2(e1∧e2∧e3)=−1 pada e1∧e3. dengan klaim akhir iε2(e1∧e2∧e3)=−1. Latihan: Uji aturan Leibniz pada a=e1, b=e2∧e3, φ=ε3.
- **Batas & asumsi:** a dan b homogen ketika tanda (−1)^p dipakai; perluas linear untuk jumlah komponen berderajat berbeda.
- **Keterkaitan:** Alat: B29-16B; Pemakai: B29-16D; Orientasi: Aturan Leibniz B29-16C menjelaskan tanda yang membatalkan dua urutan penghapusan pada B29-16D; Catatan: Uji data iε2(e1∧e2∧e3)=−1 memakai definisi Graded Leibniz contraction; hitungan eksak harus memberi -1.

</details>

<details>
<summary><strong>D. Dua contractions</strong></summary>

**Catatan:** B29-16D (Dua contractions) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan antikomutasi dua kontraksi dan menangani kuadrat kontraksi tanpa asumsi karakteristik keliru.
- **Poin bahasan:** • mengurutkan penghapusan dua index; • pasangan terms beda tanda; • memperoleh iφ iψ+iψ iφ=0
- **Definisi & notasi:** Komposisi dua kontraksi menurunkan derajat dua kali. Identitas iφiψ+iψiφ=0 berasal dari pembatalan dua urutan penghapusan indeks berbeda, sementara iφ²=0 dibuktikan langsung. Notasi lokal: iφ iψ pada wedge basis.
- **Rumus & prosedur:** 1) Untuk setiap dua index terhapus i<j, bandingkan dua urutan removal; Pada data −1+1=0, hitung kembali nilai 0 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) tanda-nya opposite; sum iφiψ+iψiφ nol, dan untuk φ=ψ pasangan cancel tanpa membagi2; Cocokkan keluaran 0 untuk −1+1=0 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pada ω=e1∧e2∧e3, iε1iε2 memberi −e3 dan iε2iε1 memberi e3, sehingga koefisien jumlahnya −1+1=0. Latihan: Periksa iε1²(ω)=0 tanpa membagi dengan 2.
- **Batas & asumsi:** Perhitungan contoh atas Q; pembuktian kuadrat nol tidak boleh hanya membagi 2 pada field berkarakteristik dua.
- **Keterkaitan:** Alat: B29-16C; Pemakai: —; Orientasi: Antikomutasi B29-16D menjadi pemeriksaan tanda sebelum peta exterior ditulis melalui minor di B29-16E; Catatan: Uji data −1+1=0 memakai definisi Dua contractions; hitungan eksak harus memberi 0.

</details>

<details>
<summary><strong>E. Dual matrix minors</strong></summary>

**Catatan:** B29-16E (Dual matrix minors) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Kontraksi memakai kovektor linear dan konvensi slot tetap; identifikasi exterior dual menggunakan dimensi hingga.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung matriks peta exterior dan peta dualnya dari minor dengan urutan indeks yang konsisten.
- **Poin bahasan:** • mengevaluasi induced map pada dual wedge basis; • memakai determinant submatrices; • memeriksa transpose convention
- **Definisi & notasi:** Matriks exterior ΛrA mempunyai entri determinan submatriks A_I, J untuk himpunan indeks meningkat I, J. Peta dual menarik kovektor melalui komposisi sehingga matriksnya merupakan transpose sesuai basis dual. Notasi lokal: (ΛrA)I, J=det A_I, J.
- **Rumus & prosedur:** 1) kembangkan citra basis wedge berindex J dan ambil koefisien basis I; Pada data det minor [[3,0],[0,5]]=15, hitung kembali nilai 15 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Signed permutations di ekspansi memberi minor tersebut; diag(2, 3, 5) pada grade2 memberi 6, 10, 15; Cocokkan keluaran 15 untuk det minor [[3,0],[0,5]]=15 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk A=diag(2,3,5), minor baris dan kolom {2,3} ialah det[[3,0],[0,5]]=15, koefisien e23 pada Λ²A. dengan klaim akhir det minor [[3,0],[0,5]]=15. Latihan: Tambahkan A12=1 dan hitung koefisien e13 dari minor yang sesuai.
- **Batas & asumsi:** Basis wedge domain dan kodomain diurutkan sama; field Q dan r=2 pada contoh.
- **Keterkaitan:** Alat: B29-02D, B29-15B, B29-16A; Pemakai: —; Orientasi: Minor pada B29-16E menghubungkan determinan dengan koordinat tensor, yang kemudian dibandingkan dengan rank di B29-17A; Catatan: Uji data det minor [[3,0],[0,5]]=15 memakai definisi Dual matrix minors; hitungan eksak harus memberi 15.

</details>

</details>

<details>
<summary><strong>Bab 17: Rank tensor dua faktor</strong></summary>

**Catatan:** Matrix rank berlaku dua faktor, tidak digeneralisasi menjadi teori tensor rank semua order. Definisi Bab: t=Σcij ei⊗fj; matrix C; rank tensor minimum jumlah pure summands. Batas Bab: Hanya order2 finite-dimensional untuk equality dengan matrix rank.

<details>
<summary><strong>A. Outer product coefficients</strong></summary>

**Catatan:** B29-17A (Outer product coefficients) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.

**Brief:**
- **Tujuan:** Menghasilkan matriks tensor murni dan menentukan kapan pangkatnya nol atau satu.
- **Poin bahasan:** • menulis v⊗w sebagai abᵀ; • setiap column dalam span a; • rank≤1
- **Definisi & notasi:** Matriks koefisien tensor murni adalah hasil kali luar dua vektor koordinat sehingga seluruh kolom berada pada garis yang dibangkitkan faktor kiri.
- **Rumus & prosedur:** 1) koefisien matriks v⊗w ialah abᵀ; Pada data Hasil kali luar (1,2)(3,4), hitung kembali nilai 8 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Semua kolom kelipatan a; bila a, b tak nol, pilih bj≠0 untuk memastikan rank1; Cocokkan keluaran 8 untuk Hasil kali luar (1,2)(3,4) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Hasil kali luar (1,2)(3,4)ᵀ mempunyai entri baris dua kolom dua 2·4=8. Latihan: Hitung keempat koefisien tensor murni dan tentukan peringkat matriksnya
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-05F, B29-08B; Pemakai: B29-17B, B29-17D, B29-17E, B29-18B; Orientasi: Koefisien hasil kali luar B29-17A memberi matriks yang pangkatnya menjadi batas bawah jumlah suku pada B29-17B; Catatan: Substitusikan Hasil kali luar (1,2)(3,4) ke definisi dan hitung hasil 8 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Lower bound jumlah summands</strong></summary>

**Catatan:** B29-17B (Lower bound jumlah summands) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.

**Brief:**
- **Tujuan:** Membuktikan pangkat matriks sebagai batas bawah jumlah suku murni pada setiap dekomposisi.
- **Poin bahasan:** • image contracted map ada span faktor kedua; • rank≤jumlah terms; • memberi bound minimal
- **Definisi & notasi:** Setiap dekomposisi tensor dua faktor menjadi sejumlah tensor murni membatasi dimensi citra kontraksi oleh banyaknya vektor faktor keluaran yang dipakai.
- **Rumus & prosedur:** 1) kontraksi V*→W mengirim φ ke Σj φ(vj)wj; Pada data Matriks I2, hitung kembali nilai 2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) citra berada rentangan(w1, …, wr), jadi peringkat matriks≤r untuk setiap decomposition; Cocokkan keluaran 2 untuk Matriks I2 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Matriks I2 mempunyai rank(I2)=2, maka setiap jumlah tensor murni yang mewakilinya memerlukan sedikitnya 2 suku. Latihan: Hitung citra kontraksi untuk dua fungsional dual dan tunjukkan dimensi citranya dua
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-17A; Pemakai: B29-17C, B29-17E; Orientasi: Batas kontraksi B29-17B dipasangkan dengan konstruksi dekomposisi eksplisit B29-17C; Catatan: Substitusikan Matriks I2 ke definisi dan hitung hasil 2 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Upper bound dari rank factorization</strong></summary>

**Catatan:** B29-17C (Upper bound dari rank factorization) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.

**Brief:**
- **Tujuan:** Mengonstruksi dekomposisi murni minimal dari faktorisasi pangkat dan mencocokkannya dengan batas bawah kontraksi.
- **Poin bahasan:** • memilih basis column space; • menulis C=AB; • menjumlah outer products columns/rows; • memperoleh minimal rank
- **Definisi & notasi:** Faktorisasi pangkat matriks memilih basis kolom citra dan menuliskan kolom lain melalui basis tersebut sehingga matriks terurai menjadi jumlah hasil kali luar.
- **Rumus & prosedur:** 1) Pilih s independent kolom C sebagai A dan tulis setiap kolom C dalam koordinat basis itu sebagai B; Pada data C=[[1,2],[2,4]], hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) C=Σi=1..s Acol_i Brow_i adalah decomposition s tensor murni; Cocokkan keluaran 1 untuk C=[[1,2],[2,4]] dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Matriks C=[[1,2],[2,4]] memenuhi rank(C)=1 karena kolom kedua dua kali kolom pertama. Latihan: Tuliskan satu faktorisasi kolom-kali-baris untuk memperoleh dekomposisi satu tensor murni
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-17B; Pemakai: B29-18B; Orientasi: Faktorisasi pangkat B29-17C menghasilkan jumlah suku minimal yang invariansinya diuji B29-17D; Catatan: Substitusikan C=[[1,2],[2,4]] ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Perubahan basis dan rank</strong></summary>

**Catatan:** B29-17D (Perubahan basis dan rank) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.

**Brief:**
- **Tujuan:** Menurunkan transformasi koordinat dua faktor dan membuktikan invariansi pangkat tanpa memakai kongruensi bentuk bilinear.
- **Poin bahasan:** • mentransformasi coefficients dengan invertible factors; • menjaga rank; • membedakan tensor coordinate dari bilinear form
- **Definisi & notasi:** Pergantian basis tensor dua faktor mengalikan matriks koefisien dengan matriks invertibel pada kedua sisi sehingga tidak mengubah pangkat atau jumlah suku minimal.
- **Rumus & prosedur:** 1) Transform koefisien menjadi P⁻¹C(Q⁻¹)ᵀ menurut convention vektor basis; Pada data C=I2, hitung kembali nilai 2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Multiplication kiri/kanan invertible tidak mengubah peringkat, karena citra dan ruang nol dimensinya terpelihara; Cocokkan keluaran 2 untuk C=I2 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk C=I2 dan P,Q invertibel segitiga, rank(P⁻¹C(Q⁻¹)ᵀ)=2. Latihan: Kalikan dua matriks invertibel dan hitung determinan agar invariansi peringkat terlihat langsung
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-17A; Pemakai: —; Orientasi: Invariansi dua faktor B29-17D tidak langsung berlaku pada tiga faktor; B29-17E mengisolasi batas dari pelurusan; Catatan: Substitusikan C=I2 ke definisi dan hitung hasil 2 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>E. Order tiga sebagai batas</strong></summary>

**Catatan:** B29-17E (Order tiga sebagai batas) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah.

**Brief:**
- **Tujuan:** Menggunakan pangkat pelurusan sebagai batas bawah tanpa mengklaim kesamaan umum dengan pangkat tensor tiga faktor.
- **Poin bahasan:** • membentuk contraction flattening sebagai lower bound; • tidak menyatakan equality rank semua flattenings; • membatasi syllabus
- **Definisi & notasi:** Pelurusan tensor tiga faktor mengelompokkan dua faktor menjadi satu sehingga pangkat matriksnya memberikan batas bawah pangkat tensor tiga faktor asal.
- **Rumus & prosedur:** 1) Satu murni triple memberi peringkat≤1 pada flattening; Pada data e1⊗f1⊗g1+e2⊗f2⊗g2, hitung kembali nilai 2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Decomposition r triples memberi peringkat flattening≤r; ini hanya lower bound, bukan kesamaan tensor peringkat umum; Cocokkan keluaran 2 untuk e1⊗f1⊗g1+e2⊗f2⊗g2 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pelurusan e1⊗f1⊗g1+e2⊗f2⊗g2 memberi matriks diag(1,1) dengan rank=2. Latihan: Uraikan tensor menjadi dua suku murni dan bandingkan batas bawah pelurusan dengan dekomposisi itu
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Pangkat tensor dua faktor didefinisikan melalui tensor murni atas medan; pelurusan orde tiga hanya memberikan batas bawah. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-17A, B29-17B; Pemakai: —; Orientasi: Batas bawah pelurusan B29-17E menjadi alat sertifikasi yang dipakai dalam dossier B29-18A; Catatan: Substitusikan e1⊗f1⊗g1+e2⊗f2⊗g2 ke definisi dan hitung hasil 2 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

</details>

<details>
<summary><strong>Bab 18: Dossier tensor tanpa koordinat tersembunyi</strong></summary>

**Catatan:** Satukan universal map, coefficient dan operasi quotient dengan hypothesis tertulis. Definisi Bab: Semua ruang finite-dimensional atas field k kecuali counterexample yang diberi label. Batas Bab: Tanpa Tor, manifold, metric atau aplikasi medan fisika.

<details>
<summary><strong>A. Dossier map universal</strong></summary>

**Catatan:** B29-18A (Dossier map universal) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.

**Brief:**
- **Tujuan:** Menyusun sertifikat peta universal dengan domain, nilai basis, dan pemeriksaan komposisi yang dapat ditelusuri.
- **Poin bahasan:** • merancang bilinear map ke k²; • menulis faktor linear pada tensor basis; • memeriksa uniqueness
- **Definisi & notasi:** Dossier universal merekonstruksi peta linear pada tensor dari nilai peta bilinear pada pasangan basis lalu membuktikan kompatibilitas serta keunikan faktornya.
- **Rumus & prosedur:** 1) Evaluasi pada empat basis pasangan untuk memperoleh citra(e11↦(1, 0), e22↦(0, 1), cross↦0); Pada data b((2,3), (4,5)), hitung kembali nilai 8 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Extend linear; keunikan karena empat tensor basis rentangan; Cocokkan keluaran 8 untuk b((2,3), (4,5)) dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk b(x,y)=(x1y1,x2y2), koordinat pertama b((2,3), (4,5)) ialah 2·4=8. Latihan: Isi tiga pasangan basis lain dan gunakan rentangan empat tensor basis untuk memeriksa keunikan peta
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-04A, B29-05C; Pemakai: —; Orientasi: Peta universal B29-18A memasok sertifikat formal yang dibutuhkan untuk menolak tensor murni di B29-18B; Catatan: Substitusikan b((2,3), (4,5)) ke definisi dan hitung hasil 8 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>B. Dossier tensor bukan pure</strong></summary>

**Catatan:** B29-18B (Dossier tensor bukan pure) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.

**Brief:**
- **Tujuan:** Menolak dekomposisi satu suku memakai minor tak nol dan memberikan dekomposisi dua suku yang cocok.
- **Poin bahasan:** • mengontraksi t=e1⊗f1+e2⊗f2; • memperoleh identity rank2; • menolak satu-factor decomposition
- **Definisi & notasi:** Sertifikat tensor bukan murni dapat berupa kontraksi berpangkat lebih dari satu karena satu tensor murni hanya menghasilkan operator berpangkat paling tinggi satu.
- **Rumus & prosedur:** 1) kontraksi dual basis memberi peta dengan matriks I2; Pada data matriks koefisien I2, hitung kembali nilai 2 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) det I2=1 sehingga rank2; satu tensor murni peringkat≤1 tidak mungkin sama t; Cocokkan keluaran 2 untuk matriks koefisien I2 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Tensor dengan matriks koefisien I2 mempunyai rank(I2)=2 sehingga bukan satu tensor murni. Latihan: Gunakan kontraksi dual dan hitung minor 2×2 yang membuktikan pangkatnya bukan 1
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-17A, B29-17C; Pemakai: —; Orientasi: Peringkat di B29-18B membedakan konstruksi tensor; B29-18C menguji lagi peran diagonal pada karakteristik dua; Catatan: Substitusikan matriks koefisien I2 ke definisi dan hitung hasil 2 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>C. Dossier characteristic dua</strong></summary>

**Catatan:** B29-18C (Dossier characteristic dua) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.

**Brief:**
- **Tujuan:** Membandingkan tiga konstruksi pada vektor sama dan menjelaskan mengapa relasi diagonal tetap diperlukan.
- **Poin bahasan:** • memisahkan symmetric, skew, alternating; • menghitung e1² pada tensor dan exterior; • menyebut quotient yang benar
- **Definisi & notasi:** Perbandingan karakteristik dua memisahkan relasi kuadrat tensor, simetri, dan exterior dengan mengevaluasi diagonal yang tidak dipaksa nol hanya oleh pertukaran tanda.
- **Rumus & prosedur:** 1) fungsional ε1⊗ε1 memberi nilai1 pada e1⊗e1 di T²; Pada data kelas e1², hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) hasil bagi eksterior mematikan e1², sedangkan simetris hasil bagi tidak; kedua quotients berbeda; Cocokkan keluaran 1 untuk kelas e1² dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Di F2, e1²=0 di aljabar eksterior tetapi kelas e1² pada aljabar simetris mempunyai koefisien=1. Latihan: Bandingkan relasi diagonal dan relasi pertukaran pada generator e1 di kedua hasil bagi
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil. Batas unit: Field F2 untuk dossier; alternating diagonal tetap wajib.
- **Keterkaitan:** Alat: B29-12D, B29-13B; Pemakai: —; Orientasi: Contoh karakteristik dua B29-18C membatasi kesimpulan diagonal sebelum tindakan top diverifikasi di B29-18D; Catatan: Substitusikan kelas e1² ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>D. Dossier top action</strong></summary>

**Catatan:** B29-18D (Dossier top action) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.

**Brief:**
- **Tujuan:** Memverifikasi koefisien tindakan tertinggi secara independen dari formula determinan yang diuji.
- **Poin bahasan:** • menghitung Λ²A untuk A2×2; • cocokkan determinant; • menjelaskan basis independence scalar
- **Definisi & notasi:** Sertifikat tindakan tertinggi membandingkan koefisien ekspansi wedge citra basis dengan determinan matriks melalui perhitungan langsung pada ruang yang sama.
- **Rumus & prosedur:** 1) Hitung (2e1+e2)∧(e1+e2)=(2−1)e12; Pada data A=[[2,1],[1,1]], hitung kembali nilai 1 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Coefficient1 sama det A=2·1−1·1, memverifikasi top action; Cocokkan keluaran 1 untuk A=[[2,1],[1,1]] dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Untuk A=[[2,1],[1,1]], coefficient e12 pada f(e1)∧f(e2) ialah 2·1−1·1=1. Latihan: Hitung wedge dua kolom dan cocokkan hasilnya dengan determinan tanpa memakai formula sebagai asumsi
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: B29-14D, B29-15B; Pemakai: —; Orientasi: Koefisien determinan B29-18D menjadi contoh cek mandiri bagi batas domain yang ditetapkan B29-18E; Catatan: Substitusikan A=[[2,1],[1,1]] ke definisi dan hitung hasil 1 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

<details>
<summary><strong>E. Peta pemilik materi tensor</strong></summary>

**Catatan:** B29-18E (Peta pemilik materi tensor) tidak boleh digeneralisasi keluar dari syarat ini tanpa bukti tambahan: Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil.

**Brief:**
- **Tujuan:** Menentukan hipotesis yang diperlukan sebelum memakai identifikasi kontraksi atau formula dimensi tensor di domain baru.
- **Poin bahasan:** • menghubungkan algebraic tensor dengan Buku26 hanya sebagai bekal; • memisahkan contraction dari calculus; • menulis batas hasil
- **Definisi & notasi:** Batas pemakaian tensor membedakan hasil kali ruang vektor atas medan, tensor modul atas gelanggang, dan struktur tambahan pada ruang yang bukan sekadar vektor.
- **Rumus & prosedur:** 1) Tulis domain tensor V⊗kW dan kontraksi V*⊗W→Hom(V, W); Pada data 2⊗3, hitung kembali nilai 6 dari definisi; pemeriksaan ini menguji substitusi tanpa menggantikan argumen untuk semua vektor.. 2) Bedakan skalar penyeimbangan medan dari module tensor dan data manifold; identifikasi hasil yang sah hanya pada domain yang ditulis; Cocokkan keluaran 6 untuk 2⊗3 dengan aturan umum dan telusuri tanda serta urutan faktor jika kedua hasil berbeda..
- **Contoh & latihan:** Contoh: Pada tensor ruang vektor Q⊗Q, peta perkalian mengirim 2⊗3 ke 2·3=6. Latihan: Bandingkan relasi penyeimbangan atas Q dengan tensor modul atas gelanggang yang memerlukan struktur tambahan
- **Batas & asumsi:** Pada contoh digunakan k=Q dan dimensi ruang yang tercantum; Dossier memakai ruang berhingga atas medan kecuali klaim counterexample yang dilabeli; tensor modul, geometri, dan topologi berada di luar hasil. Batas unit: k field; ruang input berdimensi hingga, kecuali free space konstruksi; scalars dan semua maps k-linear pada slot yang dinyatakan.
- **Keterkaitan:** Alat: —; Pemakai: —; Orientasi: Peta batas B29-18E menutup ruang lingkup Buku29 dan menjadi daftar hipotesis sebelum memakai tensor pada modul atau bab lain; Catatan: Substitusikan 2⊗3 ke definisi dan hitung hasil 6 secara terpisah; cocokkan koefisiennya dengan Contoh.

</details>

</details>
