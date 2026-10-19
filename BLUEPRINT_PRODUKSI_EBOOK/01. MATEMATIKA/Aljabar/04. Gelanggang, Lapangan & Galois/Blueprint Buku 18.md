# Ideal, Kernel, dan Gelanggang Hasil Bagi: Teorema Isomorfisme

## Daftar Bab Buku 18

<details>
<summary><strong>Bab 1: Homomorfisme dua operasi dan konvensi satuan</strong></summary>

**Catatan:** Homomorfisme umum melestarikan tambah serta kali; pelestarian satuan adalah syarat tambahan yang selalu disebut.

<details>
<summary><strong>A. Dua persamaan pelestarian</strong></summary>

**Catatan:** Satu operasi yang terjaga belum cukup.

**Brief:**
- **Tujuan:** Pembaca mampu menguji suatu peta terhadap tambah dan kali secara terpisah sebelum menyebutnya homomorfisme ring.
- **Poin bahasan:** • Domain dan target; • Jumlah; • Produk. Rujukan: R04-S01.
- **Definisi & notasi:** φ:R→S homomorfisme umum iff φ(a+b)=φ(a)+φ(b) dan φ(ab)=φ(a)φ(b) untuk semua a,b.
- **Rumus & prosedur:** Tuliskan domain/codomain dan verifikasi dua equality universal.
- **Contoh & latihan:** Peta Z→Z6,k↦[k] melestarikan keduanya; latihan periksa k↦2k pada Z.
- **Batas & asumsi:** Ring boleh tanpa1; tidak menambahkan φ(1)=1 ke definisi umum.
- **Keterkaitan:** Alat: aksioma B17-01; dipakai B18-01B dan B18-02A.

</details>

<details>
<summary><strong>B. Nol dan negatif ditentukan tambah</strong></summary>

**Catatan:** Kernel mencari preimage nol, bukan satu.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan φ(0)=0 dan φ(−a)=−φ(a) tanpa menjadikannya syarat baru.
- **Poin bahasan:** • Pembatalan aditif; • Invers tambah; • Selisih. Rujukan: R04-S01.
- **Definisi & notasi:** Untuk semua a∈R, homomorfisme umum memenuhi φ(0_R)=0_S dan φ(−a)=−φ(a).
- **Rumus & prosedur:** φ(0)=φ(0)+φ(0); batalkan. Petakan a+(−a)=0.
- **Contoh & latihan:** Gunakan proyeksi Z→Z7 untuk φ(−3) dan φ(0).
- **Batas & asumsi:** Tidak menggunakan invers kali atau identitas target.
- **Keterkaitan:** Memakai B18-01A dan B17-02A; diperlukan kernel B18-02A.

</details>

<details>
<summary><strong>C. Satuan citra tidak selalu satuan target</strong></summary>

**Catatan:** Identitas image berbeda dari identitas codomain.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan φ(1_R) bertindak sebagai identitas pada image dan membedakannya dari1_S.
- **Poin bahasan:** • Citra satuan; • Identitas relatif; • Peta nonunital. Rujukan: R04-S01.
- **Definisi & notasi:** Jika R ber-1, φ(1_R)φ(r)=φ(r)=φ(r)φ(1_R) bagi semua r.
- **Rumus & prosedur:** Petakan1r=r1=r; baru uji apakah identitas itu meluas ke seluruh S.
- **Contoh & latihan:** φ:Q→M2(Q),q↦qE11 homomorfisme umum dengan φ(1)=E11≠I2.
- **Batas & asumsi:** Tidak menyebut map ini unital; image subring bisa punya1 berbeda.
- **Keterkaitan:** Alat: B17-04D dan B18-01A; dipakai B18-03C.

</details>

<details>
<summary><strong>D. Homomorfisme unital</strong></summary>

**Catatan:** Pelestarian satuan harus berstatus jelas.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kapan pelestarian satuan dapat diasumsikan dan mengapa surjektif memaksanya bila kedua ring ber-1.
- **Poin bahasan:** • Syarat tambahan; • Surjektivitas; • Keunikan satuan. Rujukan: R04-S01.
- **Definisi & notasi:** φ unital iff φ(1_R)=1_S; homomorfisme umum surjektif antar ring ber-1 otomatis unital.
- **Rumus & prosedur:** Untuk setiap s=φ(r), buktikan φ(1_R)s=s=sφ(1_R), lalu gunakan keunikan.
- **Contoh & latihan:** Bandingkan proyeksi Z→Z6 yang unital dengan map sudut Q→M2(Q).
- **Batas & asumsi:** Ring nol ber-1 boleh1=0; field nonnol ditangani terpisah.
- **Keterkaitan:** Alat: B18-01C dan B17-04B; dipakai canonical quotient B18-10A.

</details>

<details>
<summary><strong>E. Peta aditif yang gagal kali</strong></summary>

**Catatan:** Aditif dan unital saja belum menjaga produk.

**Brief:**
- **Tujuan:** Pembaca mampu menolak dua kandidat peta ring melalui saksi pelestarian produk yang gagal.
- **Poin bahasan:** • Map scalar; • Map transpose; • Urutan anti-homomorfisme. Rujukan: R04-S01.
- **Definisi & notasi:** φ(k)=2k di Z aditif tetapi φ(1·1)≠φ(1)φ(1); transpose(AB)=BᵀAᵀ.
- **Rumus & prosedur:** Hitung satu pasangan pembeda pada setiap map.
- **Contoh & latihan:** Untuk transpose M2(Q), gunakan E12,E21 dan bandingkan E11 dengan E22.
- **Batas & asumsi:** Tidak membahas opposite ring; cukup diagnosis homomorfisme biasa.
- **Keterkaitan:** Menutup Bab homomorfisme sebagai uji mandiri dua pelestarian, memakai B18-01A dan B17-10B. Tidak menjadi lemma pembuktian first iso.

</details>

</details>

<details>
<summary><strong>Bab 2: Kernel sebagai ideal dua sisi</strong></summary>

**Catatan:** Kernel diperoleh dari nol target, lalu sifat ideal dibuktikan dari kedua operasi.

<details>
<summary><strong>A. Definisi dan ambient kernel</strong></summary>

**Catatan:** Tipe kernel harus tetap di domain.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung kerφ sebagai subset domain dan membedakannya dari image.
- **Poin bahasan:** • Preimage nol; • Tipe unsur; • Kernel nonempty. Rujukan: R04-S01.
- **Definisi & notasi:** kerφ={r∈R:φ(r)=0_S}; subset R, bukan S.
- **Rumus & prosedur:** Tuliskan domain tiap variabel sebelum menyelesaikan persamaan φ(r)=0.
- **Contoh & latihan:** Untuk Z→Z8,k↦[k], ker=8Z; image berupa kelas residu.
- **Batas & asumsi:** Homomorfisme umum; tidak mencari preimage1_S.
- **Keterkaitan:** Alat: B18-01B; dipakai B18-02B, B18-02C, B18-02D.

</details>

<details>
<summary><strong>B. Kernel subgroup aditif</strong></summary>

**Catatan:** Grup tambah memberi separuh sifat ideal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kerφ tertutup selisih dan memuat nol melalui sifat peta tambah.
- **Poin bahasan:** • Nol; • Selisih; • Criterion subgroup. Rujukan: R04-S01.
- **Definisi & notasi:** Jika a,b∈kerφ maka φ(a−b)=0; jadi kerφ≤(R,+).
- **Rumus & prosedur:** Gunakan φ0=0 dan pelestarian negatif; pakai uji subgroup Buku12.
- **Contoh & latihan:** Untuk peta evaluasi Z[x]→Z,f↦f(0), uji x dan2x dalam kernel.
- **Batas & asumsi:** Absorpsi kali dibuktikan unit berikut, tidak disimpulkan dari subgroup saja.
- **Keterkaitan:** Alat: B18-01B dan subgroup Buku12; menyiapkan B18-02C.

</details>

<details>
<summary><strong>C. Absorpsi kiri dan kanan kernel</strong></summary>

**Catatan:** Kernel selalu memiliki dua absorpsi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ra,ar masuk kernel untuk r arbitrary dan a dalam kernel.
- **Poin bahasan:** • Perkalian kiri; • Perkalian kanan; • Nol menyerap. Rujukan: R04-S01.
- **Definisi & notasi:** Untuk a∈kerφ,r∈R, φ(ra)=φ(r)0=0 dan φ(ar)=0φ(r)=0.
- **Rumus & prosedur:** Tulis kedua formula secara terpisah sebelum menamai ideal dua sisi.
- **Contoh & latihan:** Untuk map diagonal T2(Q)→Q×Q, tunjukkan matriks segitiga ketat diserap kedua sisi.
- **Batas & asumsi:** Target ring boleh nonkomutatif; jangan memakai satu sisi untuk sisi lain.
- **Keterkaitan:** Alat: B17-03A dan B18-02B; dipakai B18-04A.

</details>

<details>
<summary><strong>D. Kernel trivial dan injektif</strong></summary>

**Catatan:** Injektivitas dikendalikan oleh satu fiber khusus.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kerφ={0} iff φ injektif memakai selisih, bukan perbandingan ukuran.
- **Poin bahasan:** • Arah perlu; • Selisih dua preimage; • Arah cukup. Rujukan: R04-S01.
- **Definisi & notasi:** φ injektif iff kerφ={0_R}.
- **Rumus & prosedur:** Jika φ(a)=φ(b), petakan a−b; jika kernel trivial maka a=b.
- **Contoh & latihan:** Bandingkan inklusi Z→Q dengan reduksi Z→Z8.
- **Batas & asumsi:** Tidak perlu ring finite atau φ unital.
- **Keterkaitan:** Alat: B18-02A, B18-02B dan B17-02B; dipakai B18-11D.

</details>

<details>
<summary><strong>E. Fiber sebagai kelas aditif</strong></summary>

**Catatan:** Fiber berbeda dari kernel hanya lewat translasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan φ(a)=φ(b) iff a−b∈kerφ dan menyatakan fiber nonempty sebagai coset.
- **Poin bahasan:** • Equality image; • Selisih kernel; • Bentuk fiber; • Kasus fiber kosong di luar image. Rujukan: R04-S01.
- **Definisi & notasi:** Jika φ(r)=s, φ⁻¹({s})=r+kerφ; fiber kosong bila s di luar image.
- **Rumus & prosedur:** Buktikan dua inclusion dengan memetakan selisih.
- **Contoh & latihan:** Untuk Z→Z8, fiber kelas3 ialah3+8Z; bandingkan fiber(1,0) untuk map diagonal k↦(k,k) ke Z².
- **Batas & asumsi:** Notasi inverse-image bukan invers peta; ring target image proper boleh terjadi.
- **Keterkaitan:** Alat: B18-02B, B18-02D dan koset Buku12; dipakai quotient B18-08B.

</details>

</details>

<details>
<summary><strong>Bab 3: Image dan preimage substruktur</strong></summary>

**Catatan:** Penjagaan struktur dibaca dari arah peta; image ideal tidak otomatis ideal di seluruh codomain.

<details>
<summary><strong>A. Image sebagai subring</strong></summary>

**Catatan:** Image adalah codomain efektif theorem pertama.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan imφ tertutup selisih dan produk melalui pilihan preimage.
- **Poin bahasan:** • Preimage dua anggota; • Closure selisih; • Closure produk. Rujukan: R04-S01.
- **Definisi & notasi:** imφ={φ(r):r∈R}⊆S merupakan subring umum.
- **Rumus & prosedur:** Ambil u=φ(a),v=φ(b); u−v=φ(a−b),uv=φ(ab).
- **Contoh & latihan:** Inklusi Z→Q mempunyai image Z yang proper di Q.
- **Batas & asumsi:** Tidak menganggap φ surjektif; satuan image mengikuti B18-01C.
- **Keterkaitan:** Alat: B18-01A, B18-01B dan B17-15A; dipakai B18-11A.

</details>

<details>
<summary><strong>B. Preimage subring</strong></summary>

**Catatan:** Preimage tidak memerlukan peta onto.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan φ⁻¹(T) subring untuk T subring S dan menguji versi unital.
- **Poin bahasan:** • Nol terangkat; • Selisih; • Produk. Rujukan: R04-S01.
- **Definisi & notasi:** φ⁻¹(T)={r:φ(r)∈T}; jika T subring S, preimage subring R.
- **Rumus & prosedur:** Gunakan0_S∈T; petakan selisih/produk dua anggota preimage.
- **Contoh & latihan:** Reduksi Z→Z12, T={0,4,8}; preimage4Z.
- **Batas & asumsi:** Jika membahas unital, φ dan T harus unital; klaim umum tidak memerlukannya.
- **Keterkaitan:** Alat: B18-03A dan B17-15A; dipakai correspondence B18-14A.

</details>

<details>
<summary><strong>C. Image ring ber-1</strong></summary>

**Catatan:** Idempoten citra satuan mempunyai fungsi internal.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan identitas internal image walau peta tidak unital ke codomain.
- **Poin bahasan:** • Identitas image; • Idempoten target; • Batas proper. Rujukan: R04-S01.
- **Definisi & notasi:** Jika R ber-1, φ(1_R)²=φ(1_R) dan menjadi satuan imφ.
- **Rumus & prosedur:** Terapkan B18-01C untuk semua anggota image, bukan semua codomain.
- **Contoh & latihan:** Map q↦qE11 menghasilkan image QE11 dengan identitas E11.
- **Batas & asumsi:** Tidak mengulangi proof subring sudut; fokus efek map terhadap identitas.
- **Keterkaitan:** Alat: B18-01C dan B17-07C; dipakai B18-11B.

</details>

<details>
<summary><strong>D. Image ideal perlu onto</strong></summary>

**Catatan:** Arah image mempunyai hipotesis tambahan.

**Brief:**
- **Tujuan:** Pembaca mampu memberikan tandingan image ideal di codomain lalu membuktikan hasil ketika peta surjektif.
- **Poin bahasan:** • Tandingan inklusi; • Mengangkat multiplier; • Dua absorpsi; • Ideal image relatif subring imφ. Rujukan: R04-S01.
- **Definisi & notasi:** Jika I ideal R dan φ onto S, φ(I) ideal S; tanpa onto hanya dijamin ideal imφ.
- **Rumus & prosedur:** Untuk s∈S pilih r dengan φ(r)=s; sφ(i)=φ(ri) dan sebaliknya.
- **Contoh & latihan:** Inklusi Z→Q membawa ideal2Z ke2Z yang bukan ideal Q sebab(1/2)·2=1∉2Z.
- **Batas & asumsi:** Ring umum; surjektivitas disebut tepat pada pemilihan preimage multiplier.
- **Keterkaitan:** Gunakan B18-02C untuk pola dua absorpsi dan B18-01A untuk memetakan product. Surjektivitas menyediakan preimage multiplier codomain; hasil ini dipakai B18-14C ketika projection onto.

</details>

<details>
<summary><strong>E. Preimage ideal tanpa onto</strong></summary>

**Catatan:** Preimage ideal lebih stabil daripada image ideal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan preimage ideal selalu ideal dua sisi dengan multiplier dari domain.
- **Poin bahasan:** • Subgroup preimage; • Absorpsi kiri; • Absorpsi kanan. Rujukan: R04-S01.
- **Definisi & notasi:** Jika J ideal S, φ⁻¹(J) ideal R untuk semua homomorfisme umum φ.
- **Rumus & prosedur:** Petakan ra,ar dan gunakan φ(r)∈S; tidak mencari preimage elemen arbitrary S.
- **Contoh & latihan:** Evaluasi Z[x]→Z,f↦f(0), preimage2Z ialah polynomial berkonstanta genap.
- **Batas & asumsi:** Tidak mensyaratkan onto atau unital untuk hasil ini.
- **Keterkaitan:** Alat: B18-03B dan B18-02C; dipakai correspondence B18-14A.

</details>

</details>

<details>
<summary><strong>Bab 4: Ideal dan penyerapan multiplier ambient</strong></summary>

**Catatan:** Ideal ditentukan oleh grup tambah serta absorpsi semua elemen ring, bukan hanya closure internal subring.

<details>
<summary><strong>A. Definisi ideal dua sisi</strong></summary>

**Catatan:** Multiplier harus arbitrary dari ambient.

**Brief:**
- **Tujuan:** Pembaca mampu menguji subgroup aditif I⊆R bersama dua absorpsi dan membedakannya dari subring.
- **Poin bahasan:** • Subgroup tambah; • Multiplier kiri; • Multiplier kanan. Rujukan: R04-S01.
- **Definisi & notasi:** I◁R berarti I≤(R,+),rI⊆I dan Ir⊆I untuk setiap r∈R.
- **Rumus & prosedur:** Uji nonempty, selisih dan dua produk mixed; closure internal mengikuti.
- **Contoh & latihan:** Buktikan nZ ideal Z dari r(nk)=n(rk).
- **Batas & asumsi:** R tidak harus komutatif atau ber-1; simbol◁ untuk ideal dijelaskan terpisah dari normal subgroup.
- **Keterkaitan:** Alat: B18-02C dan B17-15A; dipakai quotient B18-09A.

</details>

<details>
<summary><strong>B. Subring yang bukan ideal</strong></summary>

**Catatan:** Subring unital proper tidak bisa ideal ambient unital.

**Brief:**
- **Tujuan:** Pembaca mampu menolak Z⊆Q sebagai ideal melalui satu multiplier luar subring.
- **Poin bahasan:** • Subring sah; • Absorpsi gagal; • Ambient eksplisit. Rujukan: R04-S01.
- **Definisi & notasi:** Z subring unital Q, tetapi bukan ideal Q karena(1/2)·1∉Z.
- **Rumus & prosedur:** Periksa terlebih dahulu bahwa perkalian dua integer tidak relevan untuk semua multiplier Q.
- **Contoh & latihan:** Latihan: uji diagonal D2(Q) di M2(Q) dengan E12·I2.
- **Batas & asumsi:** Tidak memakai maximal ideal atau field simple sebagai jalan pintas.
- **Keterkaitan:** Alat: B17-04F dan B18-04A; dipakai kegagalan quotient B18-09F.

</details>

<details>
<summary><strong>C. Ideal yang memuat satuan</strong></summary>

**Catatan:** Ideal proper tidak berbagi satuan ambient.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan I=R ketika1_R∈I dan mengkarakterisasi ideal proper.
- **Poin bahasan:** • Absorpsi satuan; • Seluruh ambient; • Proper ideal. Rujukan: R04-S01.
- **Definisi & notasi:** Dalam R ber-1, I ideal proper iff1_R∉I.
- **Rumus & prosedur:** Jika1∈I, r=r1∈I untuk setiap r; arah balik langsung.
- **Contoh & latihan:** Di Z, ideal(2) proper tetapi(1)=Z; ring nol tidak punya ideal proper.
- **Batas & asumsi:** R ber-1; bukan syarat1∈I dalam definisi ideal.
- **Keterkaitan:** Alat: B18-04A dan B17-04C; dipakai maximal B18-18A.

</details>

<details>
<summary><strong>D. Ideal dalam field</strong></summary>

**Catatan:** Inverse membuat ideal field sangat terbatas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan field hanya mempunyai ideal0 dan seluruh field menggunakan inverse unsur nonnol.
- **Poin bahasan:** • Memilih unsur nonzero; • Menghasilkan satuan; • Menutup klasifikasi. Rujukan: R04-S01.
- **Definisi & notasi:** Jika F field, ideal I≠{0} memuat a≠0 dan a⁻¹a=1, sehingga I=F.
- **Rumus & prosedur:** Pisahkan I=0; untuk kasus lain gunakan absorpsi lalu unit criterion.
- **Contoh & latihan:** Uji klaim2Z ideal Q dan jelaskan mengapa bukan contoh ideal field proper nonzero.
- **Batas & asumsi:** F field nonnol; tidak menggeneralisasi ke semua ring tanpa nol-pembagi.
- **Keterkaitan:** Alat: B18-04C dan unit B17-05A; dipakai quotient field B18-18B.

</details>

<details>
<summary><strong>E. Ideal nol dan ideal seluruh ring</strong></summary>

**Catatan:** Jangan menghapus ideal seluruh ring dari definisi umum.

**Brief:**
- **Tujuan:** Pembaca mampu mengevaluasi kedua extreme ideal serta dampaknya pada quotient sebelum membatasi ke ideal proper.
- **Poin bahasan:** • Absorpsi nol; • Closure ambient; • Dua quotient ekstrem. Rujukan: R04-S01.
- **Definisi & notasi:** 0={0_R} dan R ideal dua sisi; quotient R/0≅R dan R/R ring nol.
- **Rumus & prosedur:** Verifikasi definisi ideal pada dua kandidat; hitung coset yang terbentuk.
- **Contoh & latihan:** Di Z6, bandingkan quotient oleh{0} dan seluruh Z6.
- **Batas & asumsi:** Ideal tidak selalu proper; proper diwajibkan pada prime/maximal nanti.
- **Keterkaitan:** Alat: B17-03A dan B18-04A; menyiapkan B18-08E.

</details>

<details>
<summary><strong>F. Semua ideal integer berbentuk nZ</strong></summary>

**Catatan:** Sisa minimum mengubah containment menjadi equality.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan klasifikasi ideal Z dengan elemen positif minimum dan division algorithm.
- **Poin bahasan:** • Kasus nol; • Minimum positif; • Sisa dalam ideal. Rujukan: R04-S01.
- **Definisi & notasi:** Setiap ideal I⊆Z ialah nZ untuk n≥0 unik.
- **Rumus & prosedur:** Untuk I≠0 pilih n&gt;0 minimum; a=qn+r memberi r∈I,0≤r&lt;n, jadi r=0.
- **Contoh & latihan:** Tentukan ideal Z yang memuat6 dan10 sebagai2Z.
- **Batas & asumsi:** Hanya Z; ED⇒PID umum dibuktikan Buku19, tidak dianggap sudah terbukti di sini.
- **Keterkaitan:** Alat: B18-04A dan well-ordering integer; dipakai CRT B18-19F.

</details>

</details>

<details>
<summary><strong>Bab 5: Ideal satu sisi pada ring nonkomutatif</strong></summary>

**Catatan:** Contoh matriks menunjukkan mengapa quotient ring membutuhkan dua absorpsi, bukan pilihan sisi sembarang.

<details>
<summary><strong>A. Ideal kiri</strong></summary>

**Catatan:** Nama sisi harus mengikuti letak multiplier.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan matriks berkolom kedua nol membentuk ideal kiri M2(Q).
- **Poin bahasan:** • Subgroup tambah; • Multiplier kiri umum; • Bentuk kolom. Rujukan: R04-S01.
- **Definisi & notasi:** L={ [a,0;b,0]:a,b∈Q }; rL⊆L untuk semua r∈M2(Q).
- **Rumus & prosedur:** Kalikan [p,q;r,s][a,0;b,0]; periksa kolom kedua tetap nol.
- **Contoh & latihan:** Gunakan E11∈L, lalu uji E11E12 di luar L.
- **Batas & asumsi:** Konvensi ideal kiri berarti multiplier ambient di kiri.
- **Keterkaitan:** Alat: B17-10B dan B18-04A; dipakai B18-05C.

</details>

<details>
<summary><strong>B. Ideal kanan</strong></summary>

**Catatan:** Baris dan kolom memberi absorpsi berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan matriks berbaris kedua nol ideal kanan tetapi bukan ideal kiri.
- **Poin bahasan:** • Closure selisih; • Multiplier kanan; • Tandingan kiri. Rujukan: R04-S01.
- **Definisi & notasi:** J={ [a,b;0,0]:a,b∈Q }; Jr⊆J untuk semua r.
- **Rumus & prosedur:** Kalikan bentuk umum dari kanan; uji E21E11∉J.
- **Contoh & latihan:** Bandingkan L pada unit sebelumnya dan J tanpa menukar istilah kiri/kanan.
- **Batas & asumsi:** Ambient M2(Q), operasi matriks biasa.
- **Keterkaitan:** Alat: B18-05A dan B17-10B; dipakai B18-05D.

</details>

<details>
<summary><strong>C. Kegagalan perkalian coset satu sisi</strong></summary>

**Catatan:** Coset aditif belum menjamin operasi kali turun.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan kelas sama modulo L dapat memberi produk kelas berbeda dengan mengganti wakil faktor pertama.
- **Poin bahasan:** • Kesamaan coset; • Multiplier salah sisi; • Hasil beda. Rujukan: R04-S01.
- **Definisi & notasi:** Untuk L ideal kiri di B18-05A,0+L=E11+L tetapi0·E12+L≠E11E12+L.
- **Rumus & prosedur:** Karena E11E12=E12∉L, hasil product bergantung wakil.
- **Contoh & latihan:** Tulis tepat dua wakil0,E11 dan multiplier E12.
- **Batas & asumsi:** Quotient grup aditif ada; product ring yang diusulkan tidak well-defined.
- **Keterkaitan:** Alat: B18-05A dan koset Buku12; dipakai syarat B18-09A.

</details>

<details>
<summary><strong>D. Irisan kiri dan kanan bukan otomatis ideal dua sisi</strong></summary>

**Catatan:** Jangan menerapkan theorem dua sisi ke objek satu sisi.

**Brief:**
- **Tujuan:** Pembaca mampu menolak inferensi bahwa L∩J ideal dua sisi dengan uji multiplier konkret.
- **Poin bahasan:** • Irisan additive; • Bentuk sudut; • Uji mixed. Rujukan: R04-S01.
- **Definisi & notasi:** Untuk L,J sebelumnya, L∩J=QE11; E21E11=E21∉QE11.
- **Rumus & prosedur:** Hitung bentuk intersection lalu uji kedua sisi secara mandiri.
- **Contoh & latihan:** Latihan: uji E11E12 dan simpulkan kegagalan sisi lain.
- **Batas & asumsi:** Irisan dua ideal dua sisi tetap ideal, tetapi L,J di sini bukan dua sisi.
- **Keterkaitan:** Alat: B18-05A, B18-05B dan B17-04D; dipakai operasi ideal B18-07A.

</details>

<details>
<summary><strong>E. Ideal dua sisi M2(Q)</strong></summary>

**Catatan:** Dua absorpsi memungkinkan isolasi setiap entri.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ideal nonzero M2(Q) harus seluruh ring memakai matrix units dan koefisien nonzero.
- **Poin bahasan:** • Memilih entri; • Mengisolasi matrix unit; • Menghasilkan satuan; • Normalisasi entri dengan scalar inverse; • Kontras dengan ideal satu sisi proper. Rujukan: R04-S01.
- **Definisi & notasi:** Jika A∈I mempunyai aij≠0, Eki A Ejl=aij Ekl∈I untuk semua k,l.
- **Rumus & prosedur:** Kalikan oleh scalar aij⁻¹I2 agar Ekl∈I; jumlah E11+E22=I2.
- **Contoh & latihan:** Ambil A=[0,2;0,0] sebagai ilustrasi proses sebelum proof umum.
- **Batas & asumsi:** Q field dan I dua sisi; tidak memperluas ke ideal satu sisi.
- **Keterkaitan:** Alat: B17-10B dan B18-04C; dipakai pembanding ideal commutatif B18-18E.

</details>

</details>

<details>
<summary><strong>Bab 6: Ideal yang dibangkitkan dan kombinasi finite</strong></summary>

**Catatan:** Generator ideal dibaca dengan multiplier ambient; dalam ring nonkomutatif harus dijaga dua sisi sekaligus.

<details>
<summary><strong>A. Ideal principal komutatif</strong></summary>

**Catatan:** Satuan memastikan generator berada dalam Ra.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan(a)={ra:r∈R} ideal terkecil pemuat a di ring komutatif ber-1.
- **Poin bahasan:** • Closure; • Memuat generator; • Minimalitas. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** (a)=Ra untuk R komutatif ber-1;1a=a menjamin generator ikut.
- **Rumus & prosedur:** Uji selisih serta absorpsi; setiap ideal pemuat a memuat seluruh ra.
- **Contoh & latihan:** Di Z12, hitung(8)={0,4,8}.
- **Batas & asumsi:** R komutatif ber-1; bentuk Ra saja bukan formula umum ideal dua sisi nonkomutatif.
- **Keterkaitan:** Alat: B18-04A dan B18-04C; dipakai B18-06B.

</details>

<details>
<summary><strong>B. Beberapa generator</strong></summary>

**Catatan:** Daftar generator bukan daftar seluruh anggota.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan(a1,…,an) sebagai jumlah kombinasi finite dan menguji membership dengan sertifikat.
- **Poin bahasan:** • Linear combination ring; • Dua inclusion; • Certificate. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Dalam R komutatif ber-1,(a1,…,an)={Σr_i a_i:r_i∈R}.
- **Rumus & prosedur:** Periksa ideal lalu buktikan minimalitas; untuk membership tuliskan koefisien.
- **Contoh & latihan:** Di Z,(6,10)=(2), karena2=2·6−10 dan semua kombinasi genap.
- **Batas & asumsi:** Tidak menyebut kombinasi ini ruang vektor; koefisien ring belum field.
- **Keterkaitan:** Alat: B18-06A dan B18-04F; dipakai sum ideal B18-07B.

</details>

<details>
<summary><strong>C. Generator dua sisi nonkomutatif</strong></summary>

**Catatan:** Satu multiplier tidak cukup dalam ring nonkomutatif.

**Brief:**
- **Tujuan:** Pembaca mampu membangun ideal pemuat a dari jumlah finite r_i a s_i dan membedakannya dari Ra.
- **Poin bahasan:** • Multiplier dua sisi; • Jumlah finite; • Minimalitas. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Dalam R ber-1,(a)_two={Σr_i a s_i}; jumlah kosong0 diizinkan.
- **Rumus & prosedur:** Absorpsi kiri/kanan terserap koefisien; gunakan a=1a1.
- **Contoh & latihan:** Di M2(Q), ideal dua sisi dibangkitkan E12 ialah seluruh ring; temukan E11,E22.
- **Batas & asumsi:** Ring ber-1 diperlukan untuk formula ini memuat a langsung.
- **Keterkaitan:** Latihan mandiri formula generator dua sisi memakai B18-05E dan B18-04A; operasi product ideal B18-07D mempunyai proof closure sendiri, bukan memakai formula principal ini.

</details>

<details>
<summary><strong>D. Ideal polinomial evaluasi nol</strong></summary>

**Catatan:** Syarat satu koefisien dapat mendeskripsikan ideal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan(x)⊆F[x] terdiri tepat polinomial berkonstanta nol dengan penggeseran indeks.
- **Poin bahasan:** • Konstanta produk; • Faktorisasi x; • Dua arah. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Untuk F field,(x)={f∈F[x]:f(0)=0}.
- **Rumus & prosedur:** Jika f=xg konstanta nol; sebaliknya geser koefisien f yang a0=0.
- **Contoh & latihan:** Di F3[x], x³+2x∈(x), tetapi1+x∉(x).
- **Batas & asumsi:** Tidak memakai theorem isomorfisme dulu; bukti koefisien langsung.
- **Keterkaitan:** Alat: B17-14A, B17-14C dan B18-06A; dipakai B18-12A.

</details>

<details>
<summary><strong>E. Pembangkitan tak sama dengan pembangkitan subring</strong></summary>

**Catatan:** Istilah dibangkitkan harus menyebut jenis substruktur.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan ideal dan subring pemuat2 di Q memakai dua jenis closure.
- **Poin bahasan:** • Ambient multiplier; • Closure internal; • Hasil berbeda. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Subring umum Q dibangkitkan{2} ialah2Z, tetapi ideal Q dibangkitkan2 ialah Q.
- **Rumus & prosedur:** Untuk ideal gunakan(1/2)·2=1; untuk subring gunakan kombinasi kata integer.
- **Contoh & latihan:** Jelaskan mengapa menambahkan multiplier arbitrary Q mengubah hasil drastis.
- **Batas & asumsi:** Konvensi pembangkitan subring umum B17 tetap; versi unital berbeda lagi.
- **Keterkaitan:** Menutup Bab pembangkitan dengan perbandingan mandiri subring dan ideal, memakai B17-16C, B17-16D dan B18-04D. Kegagalan quotient B18-09F memiliki saksi tersendiri.

</details>

</details>

<details>
<summary><strong>Bab 7: Irisan, jumlah dan produk ideal</strong></summary>

**Catatan:** Operasi ideal dikonstruksi dari definisi dan dihubungkan dengan quotient tanpa memperkenalkan dekomposisi primer.

<details>
<summary><strong>A. Irisan ideal dua sisi</strong></summary>

**Catatan:** Absorpsi bertahan pada semua anggota irisan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan intersection keluarga nonempty ideal dua sisi tetap ideal.
- **Poin bahasan:** • Nol bersama; • Closure selisih; • Dua absorpsi. Rujukan: R04-S01.
- **Definisi & notasi:** Jika I_t ideal R untuk setiap t∈T≠∅, ∩I_t ideal R.
- **Rumus & prosedur:** Uji setiap sifat pada t arbitrary; tidak memerlukan ring komutatif.
- **Contoh & latihan:** Di Z, (4)∩(6)=(12); periksa dua containment.
- **Batas & asumsi:** Operasi infinite intersection diizinkan; tidak membahas descending chain condition.
- **Keterkaitan:** Alat: B18-04A dan B17-16A; dipakai kernel CRT B18-19B.

</details>

<details>
<summary><strong>B. Jumlah dua ideal</strong></summary>

**Catatan:** Tambah ideal mengizinkan banyak representasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan I+J={i+j} ideal dan terkecil yang memuat kedua ideal.
- **Poin bahasan:** • Closure jumlah; • Absorpsi; • Minimalitas. Rujukan: R04-S01.
- **Definisi & notasi:** I+J={i+j:i∈I,j∈J} untuk ideal dua sisi I,J.
- **Rumus & prosedur:** Pisahkan komponen dalam selisih dan produk mixed; tunjukkan inclusion I,J.
- **Contoh & latihan:** Di Z,(4)+(6)=(2), bukan(10); beri witness2=6−4.
- **Batas & asumsi:** Tidak menyamakan jumlah ideal dengan union.
- **Keterkaitan:** Alat: B18-06B dan B18-04A; dipakai comaximal B18-19A.

</details>

<details>
<summary><strong>C. Union ideal berantai</strong></summary>

**Catatan:** Kondisi berantai mengatasi masalah pasangan silang.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan union keluarga ideal yang total terurut inklusi tetap ideal, lalu menolak union arbitrary.
- **Poin bahasan:** • Dua anggota; • Satu ideal penampung; • Tandingan. Rujukan: R04-S01.
- **Definisi & notasi:** Jika keluarga ideal nonempty berantai inklusi, union-nya ideal.
- **Rumus & prosedur:** Dua unsur berada dalam satu anggota lebih besar; absorpsi memakai anggota pemilik.
- **Contoh & latihan:** Di Z, union(2)∪(3) bukan ideal karena2+3=5 di luar keduanya.
- **Batas & asumsi:** Tidak memakai Zorn atau existence maximal di sini.
- **Keterkaitan:** Uji mandiri syarat berantai memakai B18-04A dan B17-16B. Tidak menjadi lemma existence maximal; theorem tersebut tidak dibuktikan pada ronde ini.

</details>

<details>
<summary><strong>D. Produk ideal</strong></summary>

**Catatan:** Definisi produk harus sudah tertutup tambah.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan IJ harus berisi jumlah finite produk, bukan hanya produk tunggal.
- **Poin bahasan:** • Definisi jumlah finite; • Closure; • Dua absorpsi. Rujukan: R04-S01.
- **Definisi & notasi:** IJ={Σ_(k=1)^n i_k j_k:n≥0,i_k∈I,j_k∈J} ideal dua sisi.
- **Rumus & prosedur:** Kalikan multiplier ke faktor luar; selisih gabungkan daftar suku.
- **Contoh & latihan:** Di Z,(4)(6)=(24); bandingkan dengan intersection(12).
- **Batas & asumsi:** Nonkomutatif diperbolehkan, IJ belum tentu JI; jangan menghapus jumlah finite.
- **Keterkaitan:** Alat: B18-07B dan B18-04A; dipakai B18-07E.

</details>

<details>
<summary><strong>E. Produk termuat irisan</strong></summary>

**Catatan:** Containment umum tidak boleh dinaikkan menjadi equality.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan IJ⊆I∩J dan memperoleh equality pada kasus komutatif comaximal.
- **Poin bahasan:** • Absorpsi tiap faktor; • Jumlah finite; • Dekomposisi satuan; • Syarat tambahan equality product dan intersection. Rujukan: R04-S01.
- **Definisi & notasi:** Selalu IJ⊆I∩J; jika R komutatif ber-1 dan I+J=R maka IJ=I∩J.
- **Rumus & prosedur:** Untuk x∈I∩J pilih u∈I,v∈J,u+v=1; x=xu+xv∈IJ.
- **Contoh & latihan:** Di Z,(3)∩(5)=(15) tetapi(4)∩(6)≠(24).
- **Batas & asumsi:** Equality memakai komutatif serta comaximal; bukan berlaku semua ideal.
- **Keterkaitan:** Alat: B18-07D dan B18-04C; dipakai CRT B18-19D.

</details>

</details>

<details>
<summary><strong>Bab 8: Koset aditif dan himpunan hasil bagi</strong></summary>

**Catatan:** Struktur grup aditif memberi kelas, ukuran dan equality sebelum perkalian kelas disahkan.

<details>
<summary><strong>A. Equality kelas melalui selisih</strong></summary>

**Catatan:** Equality kelas bukan equality wakil.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan r+I=s+I iff r−s∈I dengan I subgroup aditif.
- **Poin bahasan:** • Arah perlu; • Arah cukup; • Keanggotaan kelas. Rujukan: R04-S01.
- **Definisi & notasi:** r+I={r+i:i∈I}; equality iff r−s∈I.
- **Rumus & prosedur:** Gunakan satu wakil bersama lalu closure tambah I untuk dua containment.
- **Contoh & latihan:** Di Z,(1+4Z)=(9+4Z), bukan2+4Z.
- **Batas & asumsi:** Hanya subgroup aditif cukup untuk set coset; ideal dipakai product nanti.
- **Keterkaitan:** Alat: koset Buku12 dan B18-02E; dipakai B18-09B.

</details>

<details>
<summary><strong>B. Nol quotient dan fiber proyeksi</strong></summary>

**Catatan:** Nol quotient adalah kelas, bukan hanya satu wakil.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi nol sebagai kelas I serta menyatakan kapan satu wakil mewakili nol.
- **Poin bahasan:** • Kelas identitas; • Membership I; • Projection fiber. Rujukan: R04-S01.
- **Definisi & notasi:** 0_(R/I)=0+I=I dan r+I=I iff r∈I.
- **Rumus & prosedur:** Buktikan dari criterion selisih dengan s=0.
- **Contoh & latihan:** Di Z12 dengan I={0,4,8}, tentukan seluruh wakil kelas nol.
- **Batas & asumsi:** Belum menyatakan I punya satuan; nol quotient ialah himpunan kelas.
- **Keterkaitan:** Alat: B18-08A dan B18-04E; dipakai kernel projection B18-10B.

</details>

<details>
<summary><strong>C. Penjumlahan kelas bebas wakil</strong></summary>

**Catatan:** Penjumlahan turun lebih mudah daripada perkalian.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan(r+I)+(s+I)=(r+s)+I tidak berubah saat dua wakil diganti.
- **Poin bahasan:** • Penggantian wakil; • Selisih jumlah; • Hukum grup turun. Rujukan: R04-S01.
- **Definisi & notasi:** Jika r′−r,s′−s∈I, maka(r′+s′)−(r+s)∈I.
- **Rumus & prosedur:** Pakai komutativitas tambah untuk mengumpulkan dua selisih.
- **Contoh & latihan:** Di Z, I=6Z, bandingkan1+2 dengan7+8 pada kelas.
- **Batas & asumsi:** I subgroup aditif; ideal dua sisi belum diperlukan untuk tambah.
- **Keterkaitan:** Alat: B18-08A dan B17-01B; dipakai ring quotient B18-09C.

</details>

<details>
<summary><strong>D. Ukuran quotient finite</strong></summary>

**Catatan:** Ukuran quotient berasal dari partisi aditif.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung banyak kelas sebagai indeks grup aditif ketika R finite.
- **Poin bahasan:** • Coset seragam; • Partisi; • Rasio exact. Rujukan: R04-S01.
- **Definisi & notasi:** Jika R finite dan I ideal, card(R/I)=card R/card I.
- **Rumus & prosedur:** Pakai Lagrange grup aditif, bukan asumsi kelas singleton.
- **Contoh & latihan:** Di Z12,I={0,4,8}, quotient mempunyai4 kelas masing-masing3 unsur.
- **Batas & asumsi:** R finite; rasio cardinality integer tidak dipakai untuk ring infinite.
- **Keterkaitan:** Alat: Lagrange Buku12 dan B18-08A; dipakai B18-13C.

</details>

<details>
<summary><strong>E. Dua quotient ekstrem</strong></summary>

**Catatan:** Quotient tidak selalu mengurangi banyak unsur secara strict.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan R/{0} dari R/R dengan menuliskan input kelas dan identitas keduanya.
- **Poin bahasan:** • Kelas singleton; • Kelas tunggal; • Isomorfisme natural. Rujukan: R04-S01.
- **Definisi & notasi:** R/{0} mempunyai kelas{r}; R/R mempunyai satu kelas R.
- **Rumus & prosedur:** Buat peta r+{0}↦r dan periksa tambah/kali setelah definisi product sah.
- **Contoh & latihan:** Untuk Z3 tulis semua kelas dua quotient tersebut.
- **Batas & asumsi:** Kasus I=R menghasilkan ring nol; field/domain quotient harus I proper.
- **Keterkaitan:** Alat: B18-04E dan B18-08B; dipakai B18-09E.

</details>

</details>

<details>
<summary><strong>Bab 9: Perkalian kelas dan aksioma quotient ring</strong></summary>

**Catatan:** Dua absorpsi ideal menjamin operasi kali bebas wakil; hukum lain diturunkan pada kelas arbitrary.

<details>
<summary><strong>A. Mengapa ideal dua sisi diperlukan</strong></summary>

**Catatan:** Well-defined adalah gerbang sebelum hukum ring.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan perubahan dua wakil menambah elemen I pada hasil product.
- **Poin bahasan:** • Ekspansi dua perubahan; • Tiga suku koreksi; • Dua absorpsi; • Kegagalan bila hanya satu absorpsi tersedia. Rujukan: R04-S01.
- **Definisi & notasi:** Jika I ideal dua sisi dan r′=r+i,s′=s+j, r′s′−rs=rj+is+ij∈I.
- **Rumus & prosedur:** Identifikasi absorpsi untuk tiap suku; simpulkan kelas product sama.
- **Contoh & latihan:** Di Z[x],I=(x²), bandingkan wakil1+x dengan1+x+x² saat dikali x.
- **Batas & asumsi:** R ring umum; I subring saja tidak cukup.
- **Keterkaitan:** Syarat dua absorpsi berasal B18-04A, sedangkan ekspansi pergantian wakil memakai B17-03D. Setelah setiap suku koreksi masuk ideal, operasi kelas B18-09B dapat didefinisikan.

</details>

<details>
<summary><strong>B. Operasi kali pada quotient</strong></summary>

**Catatan:** Peta operasi berakhir pada satu kelas.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan product(r+I)(s+I)=rs+I dengan input kelas dan membedakannya dari product subset.
- **Poin bahasan:** • Tipe input; • Wakil; • Kelas output. Rujukan: R04-S01.
- **Definisi & notasi:** Operasi ring pada R/I ialah[r]·[s]=[rs], bukan seluruh himpunan semua product pasangan coset.
- **Rumus & prosedur:** Pilih wakil, kalikan di R lalu kembalikan kelas; rujuk bukti A.
- **Contoh & latihan:** Di Z,I=8Z, hitung(3+I)(5+I)=7+I.
- **Batas & asumsi:** I ideal dua sisi; perkalian subset tidak dijadikan definisi.
- **Keterkaitan:** Alat: B18-09A dan B18-08A; dipakai B18-09C.

</details>

<details>
<summary><strong>C. Asosiatif dan distributif diwarisi</strong></summary>

**Catatan:** Mewarisi hukum tetap membutuhkan penjelasan kelas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan tiga hukum quotient dengan kelas arbitrary, bukan enumerasi satu contoh.
- **Poin bahasan:** • Asosiatif kali; • Distribusi kiri; • Distribusi kanan. Rujukan: R04-S01.
- **Definisi & notasi:** ([a][b])[c]=[(ab)c]=[a(bc)]; [a]([b]+[c])=[ab+ac].
- **Rumus & prosedur:** Tulis kedua sisi sebagai kelas wakil; gunakan equality universal di R.
- **Contoh & latihan:** Latihan: tulis proof distribusi kanan tanpa mengasumsikan ring komutatif.
- **Batas & asumsi:** R ring dan I dua sisi; grup tambah berasal B18-08C.
- **Keterkaitan:** Grup tambah quotient sudah dibuktikan B18-08C; asosiativitas dan distribusi di ambient memakai B17-01C dan B17-01D. Operasi kali B18-09B memungkinkan semua hukum diterjemahkan ke kelas.

</details>

<details>
<summary><strong>D. Satuan dan komutativitas quotient</strong></summary>

**Catatan:** Quotient dapat menghapus sumber nonkomutativitas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan[1] identitas dan komutativitas turun dari ambient sambil menolak converse.
- **Poin bahasan:** • Satuan kelas; • Commute terwaris; • Arah implication. Rujukan: R04-S01.
- **Definisi & notasi:** Jika R ber-1,1_(R/I)=1_R+I; jika R komutatif, R/I komutatif.
- **Rumus & prosedur:** Kalikan[1][r] dan[r][1]; petakan rs=sr.
- **Contoh & latihan:** R=T2(Q),I=matriks segitiga ketat; quotient diagonal komutatif walau R tidak.
- **Batas & asumsi:** I dua sisi; tidak menyimpulkan ambient komutatif dari quotient komutatif.
- **Keterkaitan:** Alat: B18-09C dan B17-11A, B17-11D; dipakai B18-11E.

</details>

<details>
<summary><strong>E. Quotient nonnol iff ideal proper</strong></summary>

**Catatan:** Properness menjamin quotient punya dua unsur berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan[1]≠[0] tepat saat I proper pada ring ber-1.
- **Poin bahasan:** • Equality dua kelas; • Membership satuan; • Properness. Rujukan: R04-S01.
- **Definisi & notasi:** Dalam R ber-1, R/I nonnol iff1_R∉I iff I≠R.
- **Rumus & prosedur:** Gunakan equality coset serta criterion ideal memuat satuan.
- **Contoh & latihan:** Bandingkan Z/(1) dan Z/(5).
- **Batas & asumsi:** Tidak menghapus quotient ring nol dari theorem umum; field wajib nonnol.
- **Keterkaitan:** Alat: B18-04C dan B18-08B; diperlukan prime/maximal B18-17A/18A.

</details>

<details>
<summary><strong>F. Subring bukan modulus ring</strong></summary>

**Catatan:** Struktur quotient bergantung jenis substruktur.

**Brief:**
- **Tujuan:** Pembaca mampu memberikan kegagalan bebas wakil pada Q/Z meski quotient grup aditif ada.
- **Poin bahasan:** • Subgroup sah; • Dua wakil sama; • Product beda. Rujukan: R04-S01.
- **Definisi & notasi:** 0+Z=1+Z dalam Q/Z, tetapi0·(1/2)+Z≠1·(1/2)+Z.
- **Rumus & prosedur:** Pilih dua wakil satu kelas dan satu multiplier tetap; tunjukkan selisih bukan integer.
- **Contoh & latihan:** Bandingkan dengan ideal2Z dalam Z yang quotient ring sah.
- **Batas & asumsi:** Z subring Q, bukan ideal; tidak mengklaim Q/Z tidak ada sebagai grup.
- **Keterkaitan:** Alat: B18-04B dan B18-08A; memperkuat peran B18-09A.

</details>

</details>

<details>
<summary><strong>Bab 10: Proyeksi alami dan peta yang turun</strong></summary>

**Catatan:** Proyeksi universal menghubungkan ideal dengan kernel; faktorisasi map diperoleh dari syarat penghilangan ideal.

<details>
<summary><strong>A. Proyeksi ke kelas</strong></summary>

**Catatan:** Onto mengikuti definisi seluruh kelas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan π:R→R/I surjektif serta menjaga dua operasi dan satuan bila ada.
- **Poin bahasan:** • Definisi π; • Dua pelestarian; • Onto. Rujukan: R04-S01.
- **Definisi & notasi:** π(r)=r+I untuk semua r∈R; setiap kelas punya wakil sehingga π onto.
- **Rumus & prosedur:** Hitung π(r+s),π(rs); jika ber-1,π1=[1].
- **Contoh & latihan:** Gunakan Z→Z10, bukan hanya map sebagai fungsi himpunan.
- **Batas & asumsi:** I ideal dua sisi; φ unital tidak diwajibkan untuk R tanpa1.
- **Keterkaitan:** Alat: B18-09B, B18-09C dan B18-01D; dipakai B18-10B.

</details>

<details>
<summary><strong>B. Kernel proyeksi tepat ideal</strong></summary>

**Catatan:** Setiap ideal dua sisi muncul sebagai suatu kernel.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kerπ=I lewat equality kelas nol dalam dua arah.
- **Poin bahasan:** • Nol target; • Equality kelas; • Dua containment. Rujukan: R04-S01.
- **Definisi & notasi:** π(r)=0_(R/I) iff r∈I.
- **Rumus & prosedur:** Tuliskan r+I=I dan gunakan B18-08B.
- **Contoh & latihan:** Untuk R=Z12,I={0,3,6,9}, hitung kernel serta tiga kelas.
- **Batas & asumsi:** Ideal umum tidak harus proper; jika I=R kernel seluruh R.
- **Keterkaitan:** Alat: B18-02A dan B18-08B; dipakai first iso B18-11A.

</details>

<details>
<summary><strong>C. Syarat map turun</strong></summary>

**Catatan:** Arah containment menentukan sahnya peta faktor.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan f:R→S memberi map bar f:R/I→S tepat ketika I⊆ker f.
- **Poin bahasan:** • Kebutuhan kelas nol; • Kecukupan bebas wakil; • Formula. Rujukan: R04-S01.
- **Definisi & notasi:** bar f(r+I)=f(r) well-defined iff I⊆ker f.
- **Rumus & prosedur:** Arah perlu petakan i+I=0+I; arah cukup gunakan selisih dua wakil.
- **Contoh & latihan:** Reduksi Z→Z4 turun dari Z/8Z tetapi tidak dari Z/6Z.
- **Batas & asumsi:** f homomorfisme umum; syarat inclusion tidak dibalik.
- **Keterkaitan:** Alat: B18-02E dan B18-08A; dipakai B18-10D.

</details>

<details>
<summary><strong>D. Pelestarian dan keunikan map faktor</strong></summary>

**Catatan:** Faktorisasi unik belum tentu isomorfisme.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan map turun menjaga tambah/kali dan merupakan satu-satunya peta dengan f=bar f∘π.
- **Poin bahasan:** • Dua operasi kelas; • Diagram komutatif; • Onto π; • Peran onto projection pada uniqueness. Rujukan: R04-S01.
- **Definisi & notasi:** Jika I⊆ker f, bar f([r])=f(r) dan f=bar fπ; keunikan mengikuti π onto.
- **Rumus & prosedur:** Hitung pada dua kelas; untuk uniqueness pilih wakil tiap kelas.
- **Contoh & latihan:** Untuk Z/8Z→Z4,[k]8↦[k]4, periksa penjumlahan dan produk.
- **Batas & asumsi:** Bukan klaim bar f injektif; kernel lebih besar dari I mungkin.
- **Keterkaitan:** Alat: B18-10A, B18-10C dan B18-01A; dipakai theorem B18-11B.

</details>

<details>
<summary><strong>E. Kapan map faktor injektif</strong></summary>

**Catatan:** Quotient yang terlalu kecil meninggalkan kernel.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan bar f injektif iff ker f=I dengan memakai fiber nol.
- **Poin bahasan:** • Kernel quotient; • Inclusion; • Criterion injektif. Rujukan: R04-S01.
- **Definisi & notasi:** Dengan I⊆ker f, ker bar f=(ker f)/I; trivial iff ker f=I.
- **Rumus & prosedur:** Hitung preimage nol lalu gunakan B18-02D.
- **Contoh & latihan:** Map Z/8Z→Z4 punya kernel{[0],[4]}, jadi bukan injektif.
- **Batas & asumsi:** R umum, I dua sisi; image bar f sama dengan image f.
- **Keterkaitan:** Alat: B18-10C, B18-10D dan B18-02D; menyiapkan first iso B18-11D.

</details>

</details>

<details>
<summary><strong>Bab 11: Teorema isomorfisme pertama</strong></summary>

**Catatan:** Theorem dibuktikan ke image, dengan pemisahan well-defined, homomorfisme, injeksi dan surjeksi.

<details>
<summary><strong>A. Merumuskan domain quotient dan image</strong></summary>

**Catatan:** Codomain theorem harus image yang sebenarnya.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan R/kerφ serta target imφ dengan tipe yang benar sebelum mendefinisikan isomorfisme.
- **Poin bahasan:** • Kernel ideal; • Quotient sah; • Target efektif. Rujukan: R04-S01.
- **Definisi & notasi:** Untuk homomorfisme φ:R→S, η:R/kerφ→imφ akan diberi η([r])=φ(r).
- **Rumus & prosedur:** Buktikan kerφ dua sisi, lalu pastikan setiap output berada pada target.
- **Contoh & latihan:** Inklusi Z→Q menghasilkan quotient Z/0 dengan target Z, bukan otomatis Q.
- **Batas & asumsi:** Tidak mengasumsikan φ onto S atau unital.
- **Keterkaitan:** Kernel dua sisi dari B18-02C menjamin quotient sah menurut B18-09A; B18-03A menyediakan subring image sebagai target efektif. Ketiga objek ini disatukan sebelum formula kelas B18-11B.

</details>

<details>
<summary><strong>B. Bebas wakil pada peta isomorfisme</strong></summary>

**Catatan:** Peta kelas harus melewati gerbang wakil.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kelas sama menghasilkan output sama melalui selisih dalam kernel.
- **Poin bahasan:** • Equality coset; • Petakan selisih; • Well-defined. Rujukan: R04-S01.
- **Definisi & notasi:** Jika r−s∈kerφ maka φ(r)=φ(s).
- **Rumus & prosedur:** Gunakan pelestarian selisih; baru simpulkan η fungsi pada kelas.
- **Contoh & latihan:** Untuk φ:Z→Z6, bandingkan[2] dan[8] sebagai kelas modulo kernel6Z.
- **Batas & asumsi:** Tidak memakai inverse map sebelum well-defined dibuktikan.
- **Keterkaitan:** Alat: B18-02E dan B18-11A; dipakai B18-11C.

</details>

<details>
<summary><strong>C. Dua operasi dijaga peta kelas</strong></summary>

**Catatan:** Theorem grup saja belum memberi isomorfisme ring.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan η menjaga product selain penjumlahan yang diwarisi theorem grup.
- **Poin bahasan:** • Jumlah kelas; • Produk kelas; • Satuan image. Rujukan: R04-S01.
- **Definisi & notasi:** η([r]+[s])=φ(r)+φ(s), η([r][s])=φ(r)φ(s).
- **Rumus & prosedur:** Tulis rantai equality untuk dua operasi; jika R ber-1, η([1])=φ1 identitas image.
- **Contoh & latihan:** Gunakan φ:T2(Q)→Q², φ([a,b;0,c])=(a,c).
- **Batas & asumsi:** φ:R→S homomorfisme umum dan K=kerφ dua sisi; Q² pada contoh memakai product koordinat, bukan matriks ambient.
- **Keterkaitan:** Alat: B18-09B dan B18-01A, B18-01C; dipakai B18-11D.

</details>

<details>
<summary><strong>D. Bijeksi ke image</strong></summary>

**Catatan:** Image dan bijeksi tidak memerlukan ukuran finite.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan injektif lewat kernel dan onto lewat definisi image, tanpa argumen ukuran.
- **Poin bahasan:** • Kernel tepat; • Preimage target; • Dua sifat terpisah; • Menolak perbandingan ukuran sebagai pengganti proof. Rujukan: R04-S01.
- **Definisi & notasi:** η([r])=η([s]) iff r−s∈kerφ iff[r]=[s]; semua φ(r) tercapai.
- **Rumus & prosedur:** Buktikan dua sifat lalu simpulkan R/kerφ≅imφ.
- **Contoh & latihan:** Untuk determinant tidak gunakan sebagai map ring; pilih constant evaluation Q[x]→Q.
- **Batas & asumsi:** Ukuran ring boleh infinite; determinant bukan homomorfisme tambah umum.
- **Keterkaitan:** B18-10E memberi criterion injektif saat ideal quotient tepat kernel; B18-11B dan B18-11C telah memeriksa wakil dan dua operasi. Onto diperoleh dari definisi image; hasil diterapkan B18-11E.

</details>

<details>
<summary><strong>E. Quotient segitiga menjadi diagonal</strong></summary>

**Catatan:** Ambient ideal harus ikut ditulis pada aplikasi.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan theorem pada map diagonal T2(Q)→Q×Q dengan menghitung kernel dan preimage pasangan.
- **Poin bahasan:** • Map dua koordinat; • Kernel strict upper; • Onto diagonal. Rujukan: R04-S01.
- **Definisi & notasi:** φ([a,b;0,c])=(a,c), kerφ=QE12 dan imφ=Q×Q.
- **Rumus & prosedur:** Periksa product formula T2; pilih diag(a,c) sebagai preimage.
- **Contoh & latihan:** Tulis T2(Q)/(QE12)≅Q×Q dan jelaskan quotient komutatif bukan field.
- **Batas & asumsi:** Ker dua sisi di T2(Q), bukan di seluruh M2(Q).
- **Keterkaitan:** Product segitiga B17-11A dan kernel segitiga ketat B17-11D memasok map konkret untuk B18-11A, B18-11B, B18-11C, B18-11D. B18-09D menjelaskan komutativitas quotient meski ambient tidak; hasil menjadi contoh quotient terhitung.

</details>

</details>

<details>
<summary><strong>Bab 12: Evaluasi polinomial dan kernel linear</strong></summary>

**Catatan:** Evaluasi memberi keluarga map konkret dengan theorem remainder yang telah diketahui, bukan pengulangan faktorisasi elementer.

<details>
<summary><strong>A. Evaluasi ke koefisien</strong></summary>

**Catatan:** Syarat commute membenarkan evaluasi produk.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ev_a:F[x]→F menjaga dua operasi menggunakan formula koefisien.
- **Poin bahasan:** • Substitusi finite; • Jumlah; • Produk. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** F field,a∈F, ev_a(Σc_i x^i)=Σc_i a^i.
- **Rumus & prosedur:** Distribusikan finite dan pakai commute koefisien dengan a.
- **Contoh & latihan:** Di F5,a=2, hitung ev(x²+1)=0 dan ev(x+1)=3.
- **Batas & asumsi:** F komutatif; evaluasi matriks noncommuting tidak dianggap otomatis map ring.
- **Keterkaitan:** Alat: B17-14C, B17-14D dan B18-01A; dipakai B18-12B.

</details>

<details>
<summary><strong>B. Kernel evaluasi satu titik</strong></summary>

**Catatan:** Remainder konstanta adalah nilai evaluasi.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan ker ev_a=(x−a) lewat pembagian bersisa konstanta.
- **Poin bahasan:** • Division algorithm; • Sisa; • Dua inclusion. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** f=q(x−a)+r,r∈F; f(a)=r, maka kernel tepat(x−a).
- **Rumus & prosedur:** Bagi f lalu evaluasi; arah balik langsung product dengan faktor nol.
- **Contoh & latihan:** Di F5,a=2, faktorkan x²+1=(x−2)(x+2).
- **Batas & asumsi:** Division algorithm atas field dipakai dari prasyarat; struktur Euclid umum Buku19.
- **Keterkaitan:** Alat: B18-12A dan remainder Buku05; dipakai B18-12C.

</details>

<details>
<summary><strong>C. Quotient evaluasi menjadi field</strong></summary>

**Catatan:** Konstanta menjadi wakil unik pada modulus linear.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan F[x]/(x−a)≅F karena ev_a onto melalui konstanta.
- **Poin bahasan:** • Kernel; • Onto; • Perwakilan konstanta. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Setiap kelas f+(x−a) sama dengan kelas f(a); F[x]/(x−a)≅F.
- **Rumus & prosedur:** Pilih constant polynomial b untuk target b; gunakan first iso.
- **Contoh & latihan:** Di Q[x]/(x−3), reduksi x²+2x menjadi15.
- **Batas & asumsi:** Tidak menyebut semua quotient polynomial field; modulus linear khusus.
- **Keterkaitan:** Alat: B18-11D dan B18-12B; dipakai maximal contoh B18-18D.

</details>

<details>
<summary><strong>D. Dua titik dan kernel irisan</strong></summary>

**Catatan:** Pemisahan titik memungkinkan dua nilai independen.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan kernel map f↦(f(a),f(b)) serta witness onto bila a≠b.
- **Poin bahasan:** • Dua evaluasi; • Kernel intersection; • Interpolasi linear. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Untuk a≠b∈F, kernel=(x−a)∩(x−b) dan map ke F² onto.
- **Rumus & prosedur:** Gunakan u(x)=(x−b)/(a−b),v(x)=(x−a)/(b−a); f=cu+dv.
- **Contoh & latihan:** Di F5,a=0,b=1, target(2,4) diperoleh f=2+2x.
- **Batas & asumsi:** Field dan a≠b wajib; tidak membuktikan interpolasi umum banyak titik.
- **Keterkaitan:** Alat: B18-07A dan B18-12A; dipakai CRT B18-19G.

</details>

<details>
<summary><strong>E. Ketika dua titik berimpit</strong></summary>

**Catatan:** Dua koordinat tidak selalu dua syarat independen.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan mengapa map ke F² gagal onto bila a=b dan memperbaiki target theorem.
- **Poin bahasan:** • Image diagonal; • Kernel tunggal; • Salah jumlah kondisi. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Jika a=b, image f↦(f(a),f(a)) ialahΔ(F), bukan F².
- **Rumus & prosedur:** Ambil target(0,1) yang tak tercapai; hitung kernel masih(x−a).
- **Contoh & latihan:** Bandingkan map ke F3² pada titik0,0 dan0,1.
- **Batas & asumsi:** Tidak membagi oleh a−b ketika nol; multiplicity derivative bukan topik ini.
- **Keterkaitan:** Menutup Bab evaluasi dengan tandingan titik berimpit, memakai B17-12D dan B18-12B, B18-12D. Perbandingan kasus berbeda dan berimpit dirujuk eksplisit B18-19G.

</details>

</details>

<details>
<summary><strong>Bab 13: Quotient polinomial dan contoh struktural</strong></summary>

**Catatan:** Reduksi modulo polynomial dipakai untuk melihat field, nol-pembagi dan nilpoten; ekstensi umum tetap Buku20.

<details>
<summary><strong>A. Wakil derajat terbatas</strong></summary>

**Catatan:** Representasi unik memerlukan alasan selisih derajat.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan tiap kelas F[x]/(f) mempunyai wakil unik berderajat kurang dari deg f.
- **Poin bahasan:** • Pembagian; • Eksistensi remainder; • Keunikan. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** f∈F[x] monik,deg f=n≥1; kelas punya wakil Σ_(i=0)^(n−1)c_i x^i.
- **Rumus & prosedur:** Gunakan division algorithm; selisih dua remainder dalam(f) tak mungkin nonzero berderajat&lt;n.
- **Contoh & latihan:** Mod x²+1 di Q[x], reduksi x³+2x²+3 menjadi−x+1.
- **Batas & asumsi:** F field; deg zero tak didefinisikan, wakil nol ditangani terpisah.
- **Keterkaitan:** Alat: B17-14E dan B18-08A; dipakai B18-13B.

</details>

<details>
<summary><strong>B. Relasi modulus untuk product</strong></summary>

**Catatan:** Relasi mengikuti kelas modulus nol.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung product kelas melalui relasi α^n=−Σc_i α^i setelah well-defined tersedia.
- **Poin bahasan:** • Simbol kelas x; • Product; • Reduksi berulang. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** α=x+(f); jika f=x^n+Σ_(i&lt;n)c_i x^i maka f(α)=0.
- **Rumus & prosedur:** Kalikan polynomial wakil lalu kurangi pangkat dengan relasi.
- **Contoh & latihan:** Di Q[x]/(x²+1), hitung(1+α)(2−α)=3+α.
- **Batas & asumsi:** Tidak membuktikan field dari simbol akar saja; criterion field diperiksa B18-13F–G.
- **Keterkaitan:** Alat: B18-09B dan B18-13A; konstruksi umum adjoin Buku20.

</details>

<details>
<summary><strong>C. Menghitung ukuran quotient finite</strong></summary>

**Catatan:** Cardinality saja tidak menguji field.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan q^n dari q pilihan tiap koefisien dan keunikan remainder.
- **Poin bahasan:** • Parameter koefisien; • Pilihan independen; • Ukuran exact. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Jika F punya q unsur dan f monik derajat n≥1, card F[x]/(f)=q^n.
- **Rumus & prosedur:** Bangun bijeksi tuple F^n ke wakil remainder.
- **Contoh & latihan:** Di F3[x]/(x²+1), ada9 kelas; bedakan ukuran ini dari irreducibility.
- **Batas & asumsi:** Ukuran q^n tidak otomatis field; finite fields khusus Buku22.
- **Keterkaitan:** Alat: B18-13A dan pencacahan; dipakai contoh irreducible B18-18D.

</details>

<details>
<summary><strong>D. Modulus reducible memberi nol-pembagi</strong></summary>

**Catatan:** Memiliki akar formal tidak menjamin quotient field.

**Brief:**
- **Tujuan:** Pembaca mampu menghasilkan dua kelas nonnol berproduk nol dari f=gh dengan faktor derajat positif lebih kecil.
- **Poin bahasan:** • Faktor proper; • Kelas faktor nonnol; • Product nol. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Jika f=gh,1≤deg g,deg h&lt;deg f, maka[g],[h]≠0 tetapi[g][h]=0.
- **Rumus & prosedur:** Pakai derajat untuk nonzero kelas; product termasuk(f).
- **Contoh & latihan:** Di Q[x]/(x²−1), gunakan[x−1] dan[x+1].
- **Batas & asumsi:** F field; tidak memakai semua factorization algorithm Buku05.
- **Keterkaitan:** Alat: B18-13A dan B17-06A; dipakai prime criterion B18-17B.

</details>

<details>
<summary><strong>E. Modulus kuadrat dan nilpoten</strong></summary>

**Catatan:** Isomorfisme menjelaskan contoh pasangan terdahulu.

**Brief:**
- **Tujuan:** Pembaca mampu mengidentifikasi Q[x]/(x²) dengan ring pasangan D melalui kernel map eksplisit.
- **Poin bahasan:** • Map koefisien rendah; • Kernel; • Onto. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** φ(Σa_i x^i)=a0+a1ε ke D dengan ε²=0; kerφ=(x²).
- **Rumus & prosedur:** Periksa dua operasi dengan koefisien; semua a+bε tercapai; pakai first iso.
- **Contoh & latihan:** Tulis[x]²=0 tetapi[x]≠0 dan inverse[2+3x]=[1/2−3x/4].
- **Batas & asumsi:** D dibangun B17-18; bukan proof semua local ring atau nilradical.
- **Keterkaitan:** Gunakan konstruksi B17-18A dan invers B17-18D untuk map ke D, lalu B18-11D untuk identifikasi quotient. Bandingkan unit nonkonstan B17-14G; ini bukan pengulangan konstruksi pasangan.

</details>

<details>
<summary><strong>F. Lemma kombinasi untuk invers kelas</strong></summary>

**Catatan:** Minimalitas derajat menyediakan sertifikat inverse.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan1∈(f,g) ketika f irreducible dan g bukan kelipatannya tanpa menunggu teori PID umum.
- **Poin bahasan:** • Kombinasi nonzero minimum; • Normalisasi monik; • Sisa lebih kecil; • Closure kombinasi saat mengambil remainder; • Normalisasi remainder nonzero untuk kontradiksi minimum. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** F field, f irreducible,g∉(f); pilih d monik berderajat minimum di antara kombinasi uf+vg nonzero.
- **Rumus & prosedur:** Tuliskan d=uf+vg dan bagi f=qd+r; maka r=f−qd=(1−qu)f−qvg tetap kombinasi, dengan r=0 atau deg r&lt;deg d. Jika r≠0, kalikan r oleh invers leading coefficient agar monik tanpa mengubah derajat atau sifat kombinasi; ini menyalahi pilihan d minimum, jadi r=0, dan argumen sama untuk g menunjukkan d membagi keduanya. Karena f irreducible dan g∉(f), d tidak associate f sehingga d monik harus1.
- **Contoh & latihan:** Untuk f=x²+1,g=x+1 di Q[x], periksa1=(f−(x−1)g)/2.
- **Batas & asumsi:** Hanya lemma khusus polynomial di atas field; jangan klaim gcd unik tanpa normalisasi monik. ED/PID/UFD umum tetap Buku19.
- **Keterkaitan:** Alat: division algorithm polynomial dan B18-06B; dipakai B18-13G agar proof invers tidak sirkular.

</details>

<details>
<summary><strong>G. Criterion field dari irreducibility</strong></summary>

**Catatan:** Irreducibility adalah syarat, bukan akibat notasi akar.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan F[x]/(f) field iff f irreducible dan membuktikan arah reducible serta inverse via gcd.
- **Poin bahasan:** • Reducible obstruction; • Bézout polynomial; • Invers kelas. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Untuk F field dan deg f≥1, f irreducible iff quotient field.
- **Rumus & prosedur:** Jika[g]≠0, gcd(f,g)=1 untuk f irreducible; Bézout uf+vg=1 memberi[v] inverse[g].
- **Contoh & latihan:** Di Q[x]/(x²+1), inverse[1+x]=[1−x]/2.
- **Batas & asumsi:** Lemma kombinasi sudah dibuktikan B18-13F; proof ED/PID/UFD umum Buku19 dan adjoin Buku20.
- **Keterkaitan:** Alat: B18-13D dan B18-13F Rumus &amp; prosedur; dipakai maximal B18-18D.

</details>

</details>

<details>
<summary><strong>Bab 14: Korespondensi substruktur melalui quotient</strong></summary>

**Catatan:** Korespondensi dibuktikan dengan image/preimage dan containment I; ideal serta subring umum dibedakan.

<details>
<summary><strong>A. Mengangkat ideal dari quotient</strong></summary>

**Catatan:** Ideal quotient mengangkat ke ideal di atas kernel.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan π⁻¹(Jbar) ideal R yang selalu memuat I.
- **Poin bahasan:** • Preimage ideal; • Kernel inclusion; • Arah lift. Rujukan: R04-S01.
- **Definisi & notasi:** π:R→R/I, Jbar ideal R/I; lift J=π⁻¹(Jbar) memuat I.
- **Rumus & prosedur:** Gunakan preimage ideal dan0∈Jbar; tunjukkan i dipetakan nol.
- **Contoh & latihan:** Pada Z→Z12, lift ideal{0,4,8} ialah4Z.
- **Batas & asumsi:** I ideal dua sisi; tidak memerlukan commutative.
- **Keterkaitan:** Alat: B18-03E dan B18-10B; dipakai B18-14C.

</details>

<details>
<summary><strong>B. Menurunkan ideal pemuat I</strong></summary>

**Catatan:** Containment menentukan arah quotient internal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan J/I ideal R/I bila I⊆J ideal R.
- **Poin bahasan:** • Image projection; • Multiplier kelas; • Syarat containment. Rujukan: R04-S01.
- **Definisi & notasi:** J/I={j+I:j∈J}; karena π onto, ini ideal R/I.
- **Rumus & prosedur:** Gunakan image ideal onto; jelaskan mengapa notation J/I memerlukan I⊆J.
- **Contoh & latihan:** Di Z,12Z⊆4Z;4Z/12Z ideal Z12.
- **Batas & asumsi:** Tidak menulis J/I sebagai quotient bila inclusion salah.
- **Keterkaitan:** Alat: B18-03D dan B18-14A; dipakai B18-14C.

</details>

<details>
<summary><strong>C. Dua operasi saling invers</strong></summary>

**Catatan:** Bijeksi korespondensi memiliki dua gerbang eksplisit.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan lift lalu turun serta turun lalu lift mengembalikan ideal asal.
- **Poin bahasan:** • Onto π; • Equality kelas; • Dua equality set. Rujukan: R04-S01.
- **Definisi & notasi:** π⁻¹(J/I)=J bila I⊆J, dan π(π⁻¹(Jbar))=Jbar.
- **Rumus & prosedur:** Untuk equality pertama gunakan r−j∈I⊆J; kedua gunakan onto.
- **Contoh & latihan:** Daftarkan ideal Z12 melalui divisor1,2,3,4,6,12 dari ideal Z di atas12Z.
- **Batas & asumsi:** Tidak mengklaim arbitrary image/preimage invers tanpa hipotesis onto/containment.
- **Keterkaitan:** Alat: B18-14A, B18-14B dan B18-08A; dipakai B18-14D.

</details>

<details>
<summary><strong>D. Inklusi dan maximal di atas kernel</strong></summary>

**Catatan:** Korespondensi menjaga arah inklusi, bukan membalikkannya.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan correspondence melestarikan inclusion dan posisi maximal di atas I.
- **Poin bahasan:** • Inklusi dua arah; • Properness; • Tidak ada ideal antara. Rujukan: R04-S01.
- **Definisi & notasi:** Untuk I⊆J⊆K, J/I⊆K/I; ideal maximal J di R dengan I⊆J turun maximal.
- **Rumus & prosedur:** Gunakan bijeksi ideal dan preservation inclusion untuk memindahkan intermediate ideal.
- **Contoh & latihan:** Di Z12, ideal kelipatan2 dan3 maximal; lift ke2Z,3Z.
- **Batas & asumsi:** R komutatif ber-1 untuk istilah maximal quotient field berikutnya; proof order bersifat umum.
- **Keterkaitan:** Alat: B18-14C dan definisi inclusion; dipakai B18-18B.

</details>

<details>
<summary><strong>E. Subring pemuat ideal</strong></summary>

**Catatan:** Versi subring harus konsisten dengan konvensi awal.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan versi correspondence subring umum serta menjelaskan containment kernel tetap perlu.
- **Poin bahasan:** • Subring lift; • Image subring; • Dua invers. Rujukan: R04-S01.
- **Definisi & notasi:** Subring S⊆R dengan I⊆S berkorespondensi dengan subring S/I di R/I.
- **Rumus & prosedur:** Ulangi dua equality set memakai closure selisih; satuan ambient bukan syarat.
- **Contoh & latihan:** Di Z→Z6, lift subring{0,2,4} ialah2Z, subring umum bukan unital Z.
- **Batas & asumsi:** Tidak memaksakan semua subring unital; jika memilih unital harus dibatasi kedua sisi.
- **Keterkaitan:** Menutup Bab correspondence dengan versi subring umum, memakai B18-03A, B18-03B dan B17-04F. Proof theorem kedua berikutnya dibangun langsung dari projection, bukan mengasumsikan versi ini sebagai lemma wajib.

</details>

</details>

<details>
<summary><strong>Bab 15: Teorema isomorfisme kedua</strong></summary>

**Catatan:** Pembatasan proyeksi ke subring membangun isomorfisme tanpa menganggap subring itu ideal ambient.

<details>
<summary><strong>A. Membangun subring S+I</strong></summary>

**Catatan:** Ideal menyerap suku silang yang subring tidak kuasai.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan S+I subring ketika S subring R dan I ideal dua sisi.
- **Poin bahasan:** • Selisih; • Ekspansi product; • Empat suku. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** S+I={s+i:s∈S,i∈I}; product(s+i)(t+j)=st+sj+it+ij.
- **Rumus & prosedur:** Gunakan st∈S dan tiga suku lain∈I.
- **Contoh & latihan:** Dalam Z, S=4Z,I=6Z, maka S+I=2Z.
- **Batas & asumsi:** S tidak perlu ideal untuk proof umum; tidak menuntut satuan bersama.
- **Keterkaitan:** Closure internal S memakai criterion B17-15A; absorpsi I dari B18-04A menangani tiga suku silang. Hasil S+I menyediakan domain target pembatasan projection B18-15C.

</details>

<details>
<summary><strong>B. Irisan S dengan I sebagai ideal S</strong></summary>

**Catatan:** Irisan ideal dengan subring memerlukan label ambient.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan S∩I ideal di S, bukan otomatis ideal di seluruh R.
- **Poin bahasan:** • Subgroup intersection; • Multiplier S; • Ambient berubah. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Untuk s∈S,a∈S∩I, sa,as∈S∩I.
- **Rumus & prosedur:** Gunakan closure S dan absorpsi I secara bersamaan.
- **Contoh & latihan:** Untuk R=M2(Q),S=D2(Q),I=R, hasil S∩I=S bukan ideal R.
- **Batas & asumsi:** Tidak mengubah ambient ideal secara diam-diam.
- **Keterkaitan:** Alat: B18-04A dan B18-07A; dipakai B18-15C.

</details>

<details>
<summary><strong>C. Peta pembatasan proyeksi</strong></summary>

**Catatan:** Onto diperoleh dari menghapus komponen ideal.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung kernel serta image θ:S→(S+I)/I,s↦s+I.
- **Poin bahasan:** • Well-defined target; • Kernel intersection; • Onto; • Menghapus komponen ideal pada target kelas. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** kerθ=S∩I; setiap(s+i)+I=s+I, jadi θ onto.
- **Rumus & prosedur:** Periksa operasi dengan restriction π; hitung kernel dan wakil target.
- **Contoh & latihan:** Untuk S=4Z,I=6Z, kernel12Z dan target2Z/6Z.
- **Batas & asumsi:** I ideal S+I; S ring umum, mungkin tanpa1.
- **Keterkaitan:** Alat: B18-10A, B18-10B dan B18-15A, B18-15B; dipakai B18-15D.

</details>

<details>
<summary><strong>D. Isomorfisme quotient pembatasan</strong></summary>

**Catatan:** Theorem kedua adalah aplikasi peta konkret.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan S/(S∩I)≅(S+I)/I memakai theorem pertama pada map yang sudah diperiksa.
- **Poin bahasan:** • Domain kernel; • Target image penuh; • Formula kelas. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** η(s+(S∩I))=s+I adalah isomorfisme ring.
- **Rumus & prosedur:** Terapkan B18-11D lalu sebut tipe input dan output; jangan melompati kernel.
- **Contoh & latihan:** Tulis4Z/12Z≅2Z/6Z dari contoh sebelumnya.
- **Batas & asumsi:** Tidak mengklaim kedua ring ber-1 ambient; identity internal tidak dibutuhkan theorem umum.
- **Keterkaitan:** Alat: B18-15C dan B18-11D; dipakai B18-15E.

</details>

<details>
<summary><strong>E. Contoh unital yang tidak mengasumsikan ideal S</strong></summary>

**Catatan:** Subring cukup pada sisi theorem kedua.

**Brief:**
- **Tujuan:** Pembaca mampu menggunakan R=Z[x],S=Z,I=(x) untuk memperoleh isomorfisme dengan menghitung irisan nol.
- **Poin bahasan:** • Subring konstanta; • Irisan nol; • Image quotient. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** S∩I={0},S+I=Z[x]; Z/0≅Z[x]/(x).
- **Rumus & prosedur:** Pisahkan konstanta dan kelipatan x untuk membuktikan S+I=R.
- **Contoh & latihan:** Jelaskan mengapa S=Z bukan ideal Z[x] walau theorem tetap berlaku.
- **Batas & asumsi:** Tidak mengulang kernel evaluasi sebagai proof baru; fokus peran subring bukan ideal.
- **Keterkaitan:** Alat: B18-06D dan B18-15D; menyiapkan theorem ketiga B18-16A.

</details>

</details>

<details>
<summary><strong>Bab 16: Teorema isomorfisme ketiga</strong></summary>

**Catatan:** Dua tahap quotient dibandingkan dengan satu tahap melalui peta kelas ke kelas dengan rantai ideal yang eksplisit.

<details>
<summary><strong>A. Rantai ideal dan target peta</strong></summary>

**Catatan:** Quotient bertingkat mempunyai arah rantai tertentu.

**Brief:**
- **Tujuan:** Pembaca mampu menetapkan J⊆I◁R sebelum menulis map R/J→R/I.
- **Poin bahasan:** • Containment; • Dua quotient sah; • Arah map. Rujukan: R04-S01.
- **Definisi & notasi:** J,I ideal dua sisi R,J⊆I; θ(r+J)=r+I.
- **Rumus & prosedur:** Cek jika r−s∈J maka r−s∈I; arah inclusion penting.
- **Contoh & latihan:** Di Z,12Z⊆4Z; map Z12→Z4 sah.
- **Batas & asumsi:** Jangan memakai I⊆J untuk map yang sama; ring boleh noncommutative.
- **Keterkaitan:** Alat: B18-08A dan B18-10C; dipakai B18-16B.

</details>

<details>
<summary><strong>B. Kernel quotient-ke-quotient</strong></summary>

**Catatan:** Kernel pada tahap kedua berisi kelas tahap pertama.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan kerθ=I/J sebagai ideal di R/J.
- **Poin bahasan:** • Nol target; • Membership I; • Tipe quotient. Rujukan: R04-S01.
- **Definisi & notasi:** θ(r+J)=0 iff r∈I; kerθ={i+J:i∈I}=I/J.
- **Rumus & prosedur:** Uji dua containment dan sebut bahwa I/J ideal R/J.
- **Contoh & latihan:** Untuk Z12→Z4, kernel{[0],[4],[8]}.
- **Batas & asumsi:** I/J subset R/J, bukan subset R tanpa kelas.
- **Keterkaitan:** Alat: B18-16A dan B18-14B; dipakai B18-16C.

</details>

<details>
<summary><strong>C. Isomorfisme quotient dua tahap</strong></summary>

**Catatan:** Dua quotient diringkas hanya setelah tipe kernel benar.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan(R/J)/(I/J)≅R/I dari map onto serta kernel yang dihitung.
- **Poin bahasan:** • Surjektivitas; • Theorem pertama; • Rumus kelas ganda. Rujukan: R04-S01.
- **Definisi & notasi:** η((r+J)+(I/J))=r+I.
- **Rumus & prosedur:** Pilih wakil target untuk onto; gunakan first iso dan kernel B.
- **Contoh & latihan:** Tulis(Z/12Z)/{[0],[4],[8]}≅Z/4Z.
- **Batas & asumsi:** R ring umum; notasi kelas ganda dijaga, tidak diganti dengan r begitu saja.
- **Keterkaitan:** Alat: B18-16A, B18-16B dan B18-11D; dipakai B18-16D.

</details>

<details>
<summary><strong>D. Sertifikat ukuran dua tahap</strong></summary>

**Catatan:** Kecocokan ukuran hanya pemeriksaan pendamping.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa hasil theorem ketiga pada ring finite dengan dua cara menghitung kelas.
- **Poin bahasan:** • Ukuran tahap pertama; • Ukuran ideal quotient; • Ukuran akhir; • Batas bahwa equality ukuran bukan isomorfisme. Rujukan: R04-S01.
- **Definisi & notasi:** Untuk R finite, card((R/J)/(I/J))=card R/card I.
- **Rumus & prosedur:** Gunakan card(R/J)=card R/card J dan card(I/J)=card I/card J.
- **Contoh & latihan:** R=Z24,J={0,12},I={0,4,8,12,16,20}; hitung12,3,4.
- **Batas & asumsi:** Finite wajib; ukuran cocok bukan proof isomorfisme ring.
- **Keterkaitan:** Alat: B18-08D dan B18-16C; dipakai validasi CRT B18-19F.

</details>

<details>
<summary><strong>E. Kesalahan pembalikan rantai</strong></summary>

**Catatan:** Dua ideal dapat tak terbanding.

**Brief:**
- **Tujuan:** Pembaca mampu menolak penulisan I/J jika J bukan subset I melalui kelas yang tidak berada dalam I.
- **Poin bahasan:** • Subset wajib; • Wakil keluar; • Perbaikan rantai. Rujukan: R04-S01.
- **Definisi & notasi:** Quotient grup I/J memerlukan J≤(I,+); untuk ring gunakan ideal yang sesuai.
- **Rumus & prosedur:** Ambil R=Z,I=6Z,J=4Z;4∈J tetapi4∉I.
- **Contoh & latihan:** Latihan: perbaiki memakai J=12Z dan tulis map quotient yang sah.
- **Batas & asumsi:** Tidak menganggap semua ideal otomatis terbanding; inclusion perlu dibuktikan.
- **Keterkaitan:** Menutup Bab quotient bertingkat melalui latihan mandiri arah containment, memakai B18-16A dan B18-08A; teori kisi ideal lanjut tetap di Buku24.

</details>

</details>

<details>
<summary><strong>Bab 17: Ideal prima dan quotient domain</strong></summary>

**Catatan:** Karakterisasi prima memakai ring komutatif ber-1 nonnol dan ideal proper, bukan sekadar nama bilangan prima.

<details>
<summary><strong>A. Definisi ideal prima proper</strong></summary>

**Catatan:** Properness bukan tambahan opsional.

**Brief:**
- **Tujuan:** Pembaca mampu menguji implikasi ab∈P⇒a∈P atau b∈P sekaligus properness.
- **Poin bahasan:** • Proper; • Kuantor pasangan; • Batas noncommutative. Rujukan: R04-S01.
- **Definisi & notasi:** R komutatif ber-1 nonnol; P ideal prima iff P≠R dan untuk semua a,b,ab∈P⇒a∈P atau b∈P.
- **Rumus & prosedur:** Pisahkan gerbang ideal, proper, lalu implication product.
- **Contoh & latihan:** Di Z, uji(5) dan tolak(6) dengan2·3∈(6).
- **Batas & asumsi:** Definisi prime noncommutative tidak dibuka; P=R selalu dikeluarkan.
- **Keterkaitan:** Alat: B18-04A, B18-04C dan B17-06A; dipakai B18-17B.

</details>

<details>
<summary><strong>B. Prima iff quotient tanpa nol-pembagi</strong></summary>

**Catatan:** Satu terjemahan kelas memberi kedua arah theorem.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan P prima iff R/P domain dengan menerjemahkan product kelas nol.
- **Poin bahasan:** • Proper quotient nonnol; • Product nol; • Dua arah. Rujukan: R04-S01.
- **Definisi & notasi:** Untuk R komutatif ber-1,P proper, P prima iff R/P integral domain.
- **Rumus & prosedur:** [a][b]=0 iff ab∈P; [a]=0 iff a∈P; gunakan kedua definisi.
- **Contoh & latihan:** Bandingkan Z/(5) dengan Z/(6) dan tulis saksi kelas untuk kegagalan.
- **Batas & asumsi:** R komutatif ber-1 nonnol dan P ideal proper; domain berarti komutatif ber-1 nonnol tanpa nol-pembagi. Definisi ini mengikat Buku19; pengembangan ED/PID/UFD dan teori faktorisasi tetap milik Buku19.
- **Keterkaitan:** Alat: B18-09E dan B18-17A; dipakai B18-18C.

</details>

<details>
<summary><strong>C. Ideal nol dan nilpoten quotient</strong></summary>

**Catatan:** Nilpoten quotient adalah saksi kegagalan prima.

**Brief:**
- **Tujuan:** Pembaca mampu menghubungkan ideal nol prima dengan ambient domain serta menolak prima saat quotient punya nilpoten nonzero.
- **Poin bahasan:** • Ideal nol; • Pangkat nilpoten; • Product nol. Rujukan: R04-S01.
- **Definisi & notasi:** Jika R domain maka(0) prima; domain tak punya unsur nilpoten nonzero.
- **Rumus & prosedur:** Jika a^n=0 dan n minimum&gt;1, a·a^(n−1)=0 memberi dua nonzero.
- **Contoh & latihan:** Di Q[x],(x²) tidak prima karena[x]≠0 tetapi[x]²=0.
- **Batas & asumsi:** Ring komutatif ber-1; tidak membahas radical ideal atau nilradical.
- **Keterkaitan:** Latihan mandiri mengenali nilpoten quotient sebagai saksi gagal prima, memakai B17-07A dan B18-13E. Criterion maksimal polynomial berikutnya mempunyai proof field sendiri.

</details>

<details>
<summary><strong>D. Prima tak selalu maximal</strong></summary>

**Catatan:** Domain dan field menghasilkan tingkat ideal berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan(0) prima di Z dari maximal dengan intermediate ideal dan quotient yang bukan field.
- **Poin bahasan:** • Domain Z; • Ideal antara; • Unit quotient. Rujukan: R04-S01.
- **Definisi & notasi:** Z/(0)≅Z domain bukan field;(0)⊊(2)⊊Z.
- **Rumus & prosedur:** Buktikan primality dengan product integer dan tolak maximal lewat inclusion strict.
- **Contoh & latihan:** Latihan: bandingkan(0) di field Q yang justru maximal.
- **Batas & asumsi:** Tidak menyimpulkan prima iff maximal di semua ring; finite quotient khusus nanti.
- **Keterkaitan:** Alat: B18-04C dan B18-17B; dipakai B18-18C.

</details>

<details>
<summary><strong>E. Mengangkat dan menurunkan prima</strong></summary>

**Catatan:** Prima dapat ditelusuri lewat quotient yang tepat.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan P/I prima R/I tepat ketika P prima R dengan I⊆P proper.
- **Poin bahasan:** • Containment; • Product kelas; • Properness turun. Rujukan: R04-S01.
- **Definisi & notasi:** R komutatif ber-1, I⊆P⊊R; P/I prima di R/I iff P prima di R.
- **Rumus & prosedur:** Terjemahkan product dua kelas masuk P/I lalu gunakan correspondence.
- **Contoh & latihan:** Di Z12, ideal kelipatan2 dan3 prima karena lift2Z,3Z prima.
- **Batas & asumsi:** Tidak mengganti prime dengan maximal sebelum theorem berikut; R/I bisa punya nol-pembagi.
- **Keterkaitan:** Menutup Bab prima melalui latihan mandiri lift dan turun, memakai B18-14C dan B18-17A. Contoh maksimal polynomial B18-18D memakai criterion field, bukan hasil lift ini.

</details>

</details>

<details>
<summary><strong>Bab 18: Ideal maksimal dan quotient field</strong></summary>

**Catatan:** Maximality dipindahkan ke keberadaan invers di quotient; arah sebaliknya memakai ideal antara yang memuat elemen baru.

<details>
<summary><strong>A. Definisi maksimal dan ideal antara</strong></summary>

**Catatan:** Maksimal tidak berarti satu ideal terbesar tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu menguji maximality dengan meniadakan proper intermediate ideal, bukan membandingkan ukuran unsur.
- **Poin bahasan:** • Proper ideal; • Inclusion strict; • Ideal antara. Rujukan: R04-S01.
- **Definisi & notasi:** M maximal iff M≠R dan M⊆J⊆R ideal mengakibatkan J=M atau J=R.
- **Rumus & prosedur:** Tuliskan semua kemungkinan J pada contoh kecil; jelaskan inclusion bukan urutan bilangan.
- **Contoh & latihan:** Di Z,(5) maximal; (4) bukan karena(4)⊊(2)⊊Z.
- **Batas & asumsi:** R komutatif ber-1 nonnol untuk rangkaian theorem ini.
- **Keterkaitan:** Alat: B18-04C, B18-04F dan inclusion himpunan; dipakai B18-18B.

</details>

<details>
<summary><strong>B. Maksimal iff quotient field</strong></summary>

**Catatan:** Inverse quotient muncul dari kombinasi yang menghasilkan satuan.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan dua arah dengan ideal M+(a) dan invers kelas nonzero.
- **Poin bahasan:** • Menambah elemen luar; • Menghasilkan satuan; • Menarik ideal antara; • Properness menjamin kelas nonzero berbeda. Rujukan: R04-S01.
- **Definisi & notasi:** R komutatif ber-1 nonnol; M maximal iff R/M field.
- **Rumus & prosedur:** Jika a∉M, M+(a)=R memberi1=m+ba. Baliknya inverse[a] memaksa ideal antara memuat1.
- **Contoh & latihan:** Di Z/(5), inverse[2]=[3] sesuai1=−5+3·2.
- **Batas & asumsi:** M proper; tidak menggunakan theorem existence maximal ideal umum.
- **Keterkaitan:** Alat: B18-06A, B18-04C dan B18-09E; dipakai B18-18C, B18-18D.

</details>

<details>
<summary><strong>C. Maksimal selalu prima</strong></summary>

**Catatan:** Arah balik memerlukan hipotesis tambahan.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan implication dari field⇒domain dan membatasi converse pada quotient finite.
- **Poin bahasan:** • Field tanpa nol-pembagi; • Dua theorem; • Finite converse. Rujukan: R04-S01.
- **Definisi & notasi:** M maximal⇒M prima. Jika R/P finite dan P prima, quotient finite domain adalah field sehingga P maximal.
- **Rumus & prosedur:** Rangkai karakterisasi; finite domain proof melalui peta perkalian dirujuk Buku19 atau B17-09E.
- **Contoh & latihan:** Di Z, ideal nonzero prima maximal; ideal0 prima tetapi tidak maximal.
- **Batas & asumsi:** Comm R ber-1; untuk finite converse wajib quotient finite, bukan hanya P finite.
- **Keterkaitan:** Rangkai B18-17B dan B18-18B; B17-09E memberi langkah finite domain menjadi field. Tandingan B18-17D membatasi converse tanpa syarat finite, sebelum contoh polynomial B18-18D.

</details>

<details>
<summary><strong>D. Ideal polynomial dari modulus irreducible</strong></summary>

**Catatan:** Field koefisien harus tetap tertulis.

**Brief:**
- **Tujuan:** Pembaca mampu menerapkan criterion quotient field untuk membuktikan(f) maximal di F[x].
- **Poin bahasan:** • Irreducible; • Quotient field; • Proper modulus. Rujukan: R04-S01.
- **Definisi & notasi:** F field,deg f≥1; (f) maximal iff f irreducible.
- **Rumus & prosedur:** Gunakan B18-13G dan maximal-field; jangan ulang algoritme faktorisasi dasar.
- **Contoh & latihan:** Di Q[x],(x²+1) maximal; di R[x], bukan karena faktor linear.
- **Batas & asumsi:** Irreducibility bergantung field koefisien; adjoin akar umum Buku20.
- **Keterkaitan:** Alat: B18-13G dan B18-18B; menyiapkan ekstensi Buku20.

</details>

<details>
<summary><strong>E. Maksimal sebagai ideal bukan subring</strong></summary>

**Catatan:** Hipotesis komutatif melindungi criterion field.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan mengapa ideal dua sisi maximal M2(Q) tidak memenuhi criterion quotient field komutatif.
- **Poin bahasan:** • Maximal dua sisi; • Ring noncommutative; • Batas theorem. Rujukan: R04-S01.
- **Definisi & notasi:** M2(Q) mempunyai hanya ideal dua sisi0 danR;0 maximal dua sisi tetapi quotient M2(Q) bukan field.
- **Rumus & prosedur:** Gunakan proof B18-05E lalu unsur singular untuk menolak field.
- **Contoh & latihan:** Jelaskan mengapa ini bukan contradiction theorem maximal-field yang mensyaratkan commutative.
- **Batas & asumsi:** Tidak membahas simple Artinian classification; tidak menyamakan maximal subring dengan maximal ideal.
- **Keterkaitan:** Bandingkan B18-05B tentang ideal kanan dengan B18-05E tentang ideal dua sisi M2(Q); keduanya menunjukkan jenis ideal tidak dapat dipertukarkan. B17-10E menolak quotient sebagai field dan menguji hipotesis commutative B18-18B.

</details>

</details>

<details>
<summary><strong>Bab 19: Teorema sisa Cina sebagai isomorfisme ring</strong></summary>

**Catatan:** Fokus pada map quotient dan dekomposisi struktural; algoritme congruence elementer tetap prasyarat Teori Bilangan.

<details>
<summary><strong>A. Comaximal melalui kombinasi satuan</strong></summary>

**Catatan:** Comaximal adalah equality ideal, bukan sekadar berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan I+J=R lewat witness u+v=1 dan menggunakannya untuk memisahkan dua koordinat.
- **Poin bahasan:** • Jumlah ideal; • Witness satuan; • Proper faktor. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** I,J ideal dalam R komutatif ber-1; comaximal iff ada u∈I,v∈J dengan u+v=1.
- **Rumus & prosedur:** Gunakan criterion ideal memuat1 pada I+J; jelaskan peran witness.
- **Contoh & latihan:** Di Z,(3)+(5)=Z karena2·3−5=1; (4)+(6) bukan.
- **Batas & asumsi:** Dua ideal; generalisasi banyak faktor dibatasi unit terakhir.
- **Keterkaitan:** Alat: B18-07B dan B18-04C; dipakai B18-19C.

</details>

<details>
<summary><strong>B. Map dua reduksi dan kernel</strong></summary>

**Catatan:** Kernel dihitung sebelum klaim surjektivitas.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan θ:R→R/I×R/J homomorfisme dengan kernel I∩J.
- **Poin bahasan:** • Dua projection; • Product target; • Kernel intersection. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** θ(r)=(r+I,r+J); kerθ=I∩J.
- **Rumus & prosedur:** Periksa dua operasi koordinat; θr=0 iff r∈I dan r∈J.
- **Contoh & latihan:** Untuk Z→Z3×Z5, kernel15Z.
- **Batas & asumsi:** I,J dua sisi cukup untuk map/kernel; comaximal baru diperlukan onto.
- **Keterkaitan:** Alat: B17-12A, B18-10A dan B18-07A; dipakai B18-19C.

</details>

<details>
<summary><strong>C. Onto dari witness comaximal</strong></summary>

**Catatan:** Witness satuan menghasilkan formula preimage.

**Brief:**
- **Tujuan:** Pembaca mampu membangun preimage(a+I,b+J) dengan r=av+bu saat u+v=1.
- **Poin bahasan:** • Memilih witness; • Pemeriksaan koordinat; • Onto eksplisit. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** u∈I,v∈J,u+v=1; r=av+bu memenuhi r≡a mod I,r≡b mod J.
- **Rumus & prosedur:** Kurangkan a dan b secara terpisah, gunakan v−1=−u dan u−1=−v.
- **Contoh & latihan:** Untuk mod3,5, pilih u=6,v=−5 dan target(2,4); r=14 cocok.
- **Batas & asumsi:** R komutatif ber-1; r tidak unik literal, hanya kelas modulo kernel.
- **Keterkaitan:** Alat: B18-19A, B18-19B dan B17-03B; dipakai B18-19D.

</details>

<details>
<summary><strong>D. Isomorfisme quotient ke produk</strong></summary>

**Catatan:** Isomorfisme mempertahankan kedua operasi, bukan hanya pasangan solusi.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan R/(I∩J)≅R/I×R/J dan mengganti intersection dengan IJ hanya saat sah.
- **Poin bahasan:** • Kernel; • Onto; • Product ideal. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Jika I+J=R, first iso memberi R/(I∩J)≅R/I×R/J; comm R memberi I∩J=IJ.
- **Rumus & prosedur:** Rangkai map, kernel dan onto, lalu sebut formula kelas [r]↦([r]_I,[r]_J).
- **Contoh & latihan:** Tulis Z/15Z≅Z3×Z5; tunjukkan kedua faktor field tetapi produknya bukan field.
- **Batas & asumsi:** R comm ber-1, I,J comaximal; tidak menghapus syarat dengan alasan ukuran cocok.
- **Keterkaitan:** Alat: B18-11D, B18-07E dan B18-19C; dipakai B18-19F.

</details>

<details>
<summary><strong>E. Jika comaximal gagal</strong></summary>

**Catatan:** Gagal onto mengubah target theorem menjadi image proper.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung image dua reduksi mod4,6 dan menunjukkan pasangan incompatible.
- **Poin bahasan:** • Syarat paritas; • Kernel lcm; • Image proper. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** θ:Z→Z4×Z6 mempunyai image pasangan residu berparitas sama; kernel12Z.
- **Rumus & prosedur:** Kebutuhan dari parity; cukup selesaikan congruence atau enumerasi12 kelas.
- **Contoh & latihan:** Target(0,1) tidak tercapai; image12 unsur, target24.
- **Batas & asumsi:** Tidak mengklaim Z24≅Z4×Z6; pasangan modulus tidak coprime.
- **Keterkaitan:** Uji mandiri kegagalan onto memakai B18-19B dan congruence integer. Bandingkan dengan syarat theorem B18-19D; tidak diklaim sebagai lemma theorem yang sudah mendahuluinya.

</details>

<details>
<summary><strong>F. Idempoten koordinat dari CRT</strong></summary>

**Catatan:** Isomorfisme menjelaskan pola idempoten aritmetika.

**Brief:**
- **Tujuan:** Pembaca mampu mengangkat(1,0),(0,1) menjadi idempoten Z15 dan memeriksa product silang nol.
- **Poin bahasan:** • Inverse map; • Dua idempoten; • Orthogonality. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Di Z15,e=10 menuju(1,0),f=6 menuju(0,1); e+f=1,ef=0.
- **Rumus & prosedur:** Cari preimage dua coordinate units; periksa e²=e,f²=f di ring awal.
- **Contoh & latihan:** Hitung10²=10 dan6²=6 mod15; jelaskan product ring memiliki nol-pembagi.
- **Batas & asumsi:** Hanya dekomposisi dua faktor; tidak memperluas ke primitive idempotents teori lanjut.
- **Keterkaitan:** Alat: B17-07D, B17-12C dan B18-19D; dipakai struktur finite examples Buku22.

</details>

<details>
<summary><strong>G. Banyak faktor dan titik evaluasi berbeda</strong></summary>

**Catatan:** Faktor berbeda bukan irreducible modulus tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu merumuskan CRT finite untuk ideal pairwise comaximal dan mengilustrasikannya pada faktor linear berbeda.
- **Poin bahasan:** • Pairwise condition; • Induksi; • Evaluasi polynomial; • Witness dari comaximalitas berpasangan; • Intersection comaximal sebagai gerbang induksi. Rujukan: R04-S01, R04-S03.
- **Definisi & notasi:** Jika I1,…,In pairwise comaximal di comm R ber-1, R/∩I_k≅∏R/I_k.
- **Rumus & prosedur:** Untuk setiap k&lt;n, comaximalitas I_k+I_n=R memberi u_k∈I_k dan v_k∈I_n dengan u_k+v_k=1, sehingga u_k≡1 mod I_n. Produk e=∏_(k&lt;n)u_k berada di ∩_(k&lt;n)I_k dan kongruen1 mod I_n; maka e+(1−e)=1 membuktikan intersection itu comaximal dengan I_n dan mengesahkan langkah induksi dari dua faktor. Untuk ideal linear berbeda, selisih konstanta nonzero memberi witness setelah dinormalisasi oleh inversnya.
- **Contoh & latihan:** Di F5[x], modulus x(x−1) memberi quotient≅F5×F5 melalui dua evaluasi.
- **Batas & asumsi:** Cukup proof induksi finite dan dua titik; tidak mengajar kode interpolasi/aplikasi kripto.
- **Keterkaitan:** Prasyarat: B18-12D untuk evaluasi pada titik berbeda dan B18-19D untuk CRT dua faktor. B18-12E memberi tandingan bila titik berimpit; konstruksi field irreducible tetap Buku20/22.

</details>

</details>
