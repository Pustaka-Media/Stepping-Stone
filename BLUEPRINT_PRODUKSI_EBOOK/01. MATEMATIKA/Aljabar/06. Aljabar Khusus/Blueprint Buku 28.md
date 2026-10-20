# Semigrup dan Monoid: Struktur Satu Operasi Tanpa Invers

## Daftar Bab Buku 28

<details>
<summary><strong>Bab 1: Aksioma semigrup dan contoh tanpa invers</strong></summary>

**Catatan:** Batas: semigrup dan monoid — operasi satu tanpa invers, kongruen, dan struktur dasarnya. Grup berada di Buku 12–16; automata, bahasa formal, dan implementasinya menjadi milik Matematika Diskrit dan Ilmu Komputer. Mulai dari operasi total dan asosiatif, lalu gunakan contoh bukan grup agar keberadaan identitas tidak terselip sebagai aksioma.

<details>
<summary><strong>A. Operasi total pada satu himpunan</strong></summary>

**Catatan:** Mengunci domain sebelum menguji aksioma. ID B28-01A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca membedakan ketertutupan dari asosiativitas.
- **Poin bahasan:** • Domain operasi; • Nilai tunggal; • Ketertutupan hasil
- **Definisi & notasi:** Operasi biner μ:S×S→S, ditulis xy; S≠∅.
- **Rumus & prosedur:** Tentukan S, periksa setiap hasil tetap di S, baru tulis persamaan (xy)z=x(yz).
- **Contoh & latihan:** Pengurangan pada N0 tidak tertutup: 1−2∉N0; latihan bandingkan pengurangan pada Z.
- **Batas & asumsi:** Ketertutupan bukan asosiativitas, dan tabel parsial bukan operasi total.
- **Keterkaitan:** Alat: bekal himpunan/fungsi dan induksi elementer; Pemakai: B28-01B, B28-01E; Orientasi: B28-01B; Catatan: Bekal himpunan dan fungsi Buku06; B28-01B

</details>

<details>
<summary><strong>B. Asosiativitas tanpa komutativitas</strong></summary>

**Catatan:** Contoh dua elemen memisahkan dua hukum. ID B28-01B; peran inti.

**Brief:**
- **Tujuan:** Pembaca memeriksa hukum tiga variabel tanpa menukar urutan faktor.
- **Poin bahasan:** • Dua pengelompokan; • Urutan faktor; • Contoh nonkomutatif
- **Definisi & notasi:** Semigrup ialah operasi total asosiatif; komutatif berarti xy=yx.
- **Rumus & prosedur:** Untuk xy=x, hitung (xy)z=x dan x(yz)=x; bedakan ini dari xy=yx.
- **Contoh & latihan:** S={a,b} left-zero: ab=a≠b=ba; latihan uji operasi xy=y.
- **Batas & asumsi:** Identitas dan invers tidak diasumsikan.
- **Keterkaitan:** Alat: B28-01A; Pemakai: B28-01C, B28-01D, B28-02A, B28-02C, B28-03A, B28-04A, B28-04C, B28-05C, B28-06A, B28-07A, B28-07D, B28-08E, B28-12A, B28-14A, B28-14D, B28-16B, B28-17A; Orientasi: B28-01C; Catatan: B28-01A; B28-01C; Buku12 sebagai pembanding aksioma

</details>

<details>
<summary><strong>C. Tabel perkalian dan sertifikat kegagalan</strong></summary>

**Catatan:** Memisahkan pemeriksaan hingga lengkap dari sampling. ID B28-01C; peran uji.

**Brief:**
- **Tujuan:** Pembaca memberikan triple yang membantah asosiativitas.
- **Poin bahasan:** • Pembacaan tabel; • Pemeriksaan triple; • Saksi kegagalan
- **Definisi & notasi:** Tabel hingga t(i,j) mewakili μ pada himpunan bernomor.
- **Rumus & prosedur:** Uji t(t(i,j),k)=t(i,t(j,k)) untuk seluruh triple; satu ketaksamaan cukup menolak.
- **Contoh & latihan:** Pada Z, x*y=x−y memberi (1*2)*3=−4 sedangkan 1*(2*3)=2; latihan uji tabel left-zero dua elemen.
- **Batas & asumsi:** Sampel triple tidak membuktikan hukum untuk himpunan tak hingga.
- **Keterkaitan:** Alat: B28-01B; Pemakai: B28-05D, B28-08C, B28-15A; Orientasi: tidak dinyatakan; Catatan: B28-01B

</details>

<details>
<summary><strong>D. Band idempoten paling sederhana</strong></summary>

**Catatan:** Hasil ini kelak dibandingkan dengan semilattice. ID B28-01D; peran inti.

**Brief:**
- **Tujuan:** Pembaca mengenali idempoten yang tidak menjadi identitas.
- **Poin bahasan:** • Hukum x²=x; • Band left-zero; • Tidak ada identitas
- **Definisi & notasi:** Idempoten e memenuhi e²=e; band ialah semigrup seluruh elemennya idempoten.
- **Rumus & prosedur:** Pada xy=x semua x idempoten; bila e identitas kiri maka ex=e harus x, mustahil untuk dua x berbeda.
- **Contoh & latihan:** S={a,b}: a²=a,b²=b tetapi bukan monoid; latihan ulang untuk right-zero.
- **Batas & asumsi:** Idempoten tidak otomatis identitas global.
- **Keterkaitan:** Alat: B28-01B; Pemakai: B28-09E, B28-15C, B28-17A, B28-17B; Orientasi: B28-17A; Catatan: B28-01B; B28-17A

</details>

<details>
<summary><strong>E. Hierarki semigrup, monoid, dan grup</strong></summary>

**Catatan:** Batas asli buku dipakai sebagai pagar hierarki. ID B28-01E; peran uji.

**Brief:**
- **Tujuan:** Pembaca menempatkan contoh pada kelas terkuat yang benar.
- **Poin bahasan:** • Penambahan aksioma; • Contoh N0; • Monoid satu elemen
- **Definisi & notasi:** Monoid memiliki identitas dua sisi 1; grup monoid dengan invers dua sisi tiap elemen.
- **Rumus & prosedur:** Klasifikasikan dari total/asosiatif, lalu identitas, baru invers; jangan memakai implikasi terbalik.
- **Contoh & latihan:** (N0,+,0) monoid bukan grup karena 1+x=0 tak punya solusi; latihan klasifikasikan ({0},+).
- **Batas & asumsi:** Grup hanya pembanding, klasifikasi grup tidak dibuka.
- **Keterkaitan:** Alat: B28-01A; Pemakai: B28-02A, B28-04B; Orientasi: B28-02A; Catatan: B28-01A; B28-02A; Buku12

</details>

</details>

<details>
<summary><strong>Bab 2: Identitas, nol penyerap, dan penambahan satu</strong></summary>

**Catatan:** Identitas dua sisi dibedakan dari penyerap dan identitas sepihak; penambahan simbol baru disertai universal property yang domainnya tepat.

<details>
<summary><strong>A. Keunikan identitas dua sisi</strong></summary>

**Catatan:** Bukti tidak memakai pembatalan. ID B28-02A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca membuktikan identitas monoid unik.
- **Poin bahasan:** • Identitas kiri; • Identitas kanan; • Perbandingan e=f
- **Definisi & notasi:** e identitas kiri jika ex=x; f identitas kanan jika xf=x untuk semua x.
- **Rumus & prosedur:** Jika keduanya ada, ef=f dari sisi kiri dan ef=e dari sisi kanan, sehingga e=f dan menjadi identitas dua sisi.
- **Contoh & latihan:** Dalam left-zero setiap elemen identitas kanan tetapi tidak ada identitas kiri untuk ukuran&gt;1; latihan dual right-zero.
- **Batas & asumsi:** Keunikan tidak berlaku untuk identitas sepihak saja.
- **Keterkaitan:** Alat: B28-01B, B28-01E; Pemakai: B28-02B, B28-02C, B28-03B, B28-04C, B28-05A, B28-06B, B28-07A, B28-09B, B28-14A, B28-14C, B28-18C; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-01E

</details>

<details>
<summary><strong>B. Nol penyerap bukan identitas</strong></summary>

**Catatan:** Nol semigrup adalah sifat perkalian saja. ID B28-02B; peran inti.

**Brief:**
- **Tujuan:** Pembaca membedakan 0S dari elemen netral.
- **Poin bahasan:** • Penyerap dua sisi; • Identitas 1; • Kasus 0=1
- **Definisi & notasi:** Nol semigrup z memenuhi zx=xz=z; simbol 0S tidak berarti nol aditif.
- **Rumus & prosedur:** Bila z,z′ menyerap, zz′=z=z′; jika pada monoid 0=1 maka x=1x=0x=0.
- **Contoh & latihan:** {0,1} dengan perkalian biasa punya dua elemen; latihan buktikan monoid 0=1 hanya satu elemen.
- **Batas & asumsi:** Monoid trivial diizinkan; tidak mengasumsikan operasi penjumlahan.
- **Keterkaitan:** Alat: B28-02A; Pemakai: B28-11C, B28-13C; Orientasi: B28-11C; Catatan: B28-02A; B28-11C

</details>

<details>
<summary><strong>C. Unitisasi paksa dengan simbol baru</strong></summary>

**Catatan:** Gabungan terpisah mencegah benturan nama. ID B28-02C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membangun monoid dari semigrup tanpa merusak operasi lama.
- **Poin bahasan:** • Gabungan terpisah; • Identitas baru; • Uji asosiatif
- **Definisi & notasi:** U(S)=S⊔{𝟙baru}; perkalian lama dipertahankan dan 𝟙baru netral.
- **Rumus & prosedur:** Periksa triple seluruhnya di S memakai asosiativitas lama; bila mengandung 𝟙baru hapus faktor itu pada kedua sisi.
- **Contoh & latihan:** Unitisasi left-zero {a,b} memiliki tiga elemen; latihan tulis tabel dan bedakan a𝟙baru dari 𝟙barua.
- **Batas & asumsi:** Selalu tambah simbol baru, bahkan bila S sudah monoid; identitas lama tidak lagi identitas seluruh U(S).
- **Keterkaitan:** Alat: B28-01B, B28-02A; Pemakai: B28-02D, B28-02E; Orientasi: B28-02D; Catatan: B28-01B; B28-02A; B28-02D

</details>

<details>
<summary><strong>D. Perluasan peta dari unitisasi</strong></summary>

**Catatan:** Pernyataan mendahului istilah homomorfisme formal di Bab6. ID B28-02D; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan universal property U(S) untuk peta semigrup.
- **Poin bahasan:** • Peta f:S→M; • Nilai pada satu; • Pelestarian produk; • Keunikan perluasan
- **Definisi & notasi:** M monoid; f hanya diwajibkan f(xy)=f(x)f(y).
- **Rumus & prosedur:** Tetapkan f̃(s)=f(s),f̃(𝟙baru)=1M; cek perkalian kasus lama/baru, dan keunikan karena nilai seluruh elemen dipaksa.
- **Contoh & latihan:** Peta konstan 0 dari monoid {0,1} ke dirinya diperluas dengan 𝟙baru↦1; latihan cek 1lama↦0.
- **Batas & asumsi:** f tidak harus menjaga identitas lama; kodomain M monoid dan f̃ unital.
- **Keterkaitan:** Alat: B28-02C; Pemakai: B28-06A; Orientasi: B28-06A, B28-06B; Catatan: B28-02C; B28-06A; B28-06B

</details>

<details>
<summary><strong>E. Konvensi S¹ untuk kelipatan</strong></summary>

**Catatan:** Dua konstruksi mirip mempunyai fungsi berbeda. ID B28-02E; peran uji.

**Brief:**
- **Tujuan:** Pembaca memilih konvensi identitas secara konsisten saat membentuk ideal.
- **Poin bahasan:** • S sudah monoid; • S tanpa identitas; • Perbedaan U(S)
- **Definisi & notasi:** S¹=S jika S sudah beridentitas, selain itu U(S); setiap a∈S juga 1a=a1.
- **Rumus & prosedur:** Nyatakan konvensi sebelum menulis S¹a dan aS¹; bandingkan U(S) yang selalu menambah simbol.
- **Contoh & latihan:** Pada N0 aditif, S¹=S dan satu perkalian berarti 0; latihan tulis S¹a untuk left-zero dua elemen.
- **Batas & asumsi:** S¹ bukan selalu unitisasi paksa dalam universal property B28-02D.
- **Keterkaitan:** Alat: B28-02C; Pemakai: B28-10D, B28-11A, B28-11B, B28-14D, B28-16A; Orientasi: B28-11A, B28-16A; Catatan: B28-02C; B28-11A; B28-16A

</details>

</details>

<details>
<summary><strong>Bab 3: Pangkat dan subsemigrup monogenik</strong></summary>

**Catatan:** Pangkat dibangun dari asosiativitas dengan eksponen positif sebelum menambahkan pangkat nol pada monoid.

<details>
<summary><strong>A. Pangkat positif tanpa identitas</strong></summary>

**Catatan:** Menyediakan hukum yang nanti dipakai periodisitas. ID B28-03A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca menurunkan hukum pangkat semigrup.
- **Poin bahasan:** • Rekursi pangkat; • Penjumlahan eksponen; • Pengelompokan faktor
- **Definisi & notasi:** a¹=a,aⁿ⁺¹=aⁿa untuk n≥1.
- **Rumus & prosedur:** Induksi pada n membuktikan aᵐaⁿ=aᵐ⁺ⁿ; induksi kedua memberi (aᵐ)ⁿ=aᵐⁿ.
- **Contoh & latihan:** Dalam N positif aditif, pangkat perkalian berarti n·a; latihan hitung pangkat a pada left-zero.
- **Batas & asumsi:** Eksponen nol belum didefinisikan.
- **Keterkaitan:** Alat: B28-01B; Pemakai: B28-03B, B28-03C, B28-03D, B28-03E, B28-03F, B28-07E, B28-12C, B28-15B, B28-15C; Orientasi: B28-03B; Catatan: B28-01B; B28-03B

</details>

<details>
<summary><strong>B. Pangkat nol dan empty product</strong></summary>

**Catatan:** Penekanan pada notasi struktur, bukan analisis limit. ID B28-03B; peran inti.

**Brief:**
- **Tujuan:** Pembaca memperluas hukum pangkat pada monoid.
- **Poin bahasan:** • Nilai a⁰; • Produk kosong; • Kasus n=0
- **Definisi & notasi:** Untuk M monoid, a⁰=1M; empty product bernilai 1M.
- **Rumus & prosedur:** Periksa a⁰aⁿ=aⁿ=aⁿa⁰, lalu gabungkan dengan hukum eksponen positif.
- **Contoh & latihan:** Dalam (N0,+), 3⁰ bermakna 0 dengan notasi operasi multiplikatif abstrak; latihan tulis notasi aditif 0·3.
- **Batas & asumsi:** Jangan memakai notasi 0⁰ aritmetika tanpa menjelaskan operasi; di monoid pangkat nol selalu identitas.
- **Keterkaitan:** Alat: B28-02A, B28-03A; Pemakai: B28-03C, B28-04D, B28-12A; Orientasi: tidak dinyatakan; Catatan: B28-02A; B28-03A

</details>

<details>
<summary><strong>C. Subsemigrup yang dibangkitkan satu elemen</strong></summary>

**Catatan:** Perbedaan notasi akan dipertahankan pada presentasi. ID B28-03C; peran inti.

**Brief:**
- **Tujuan:** Pembaca mendeskripsikan ⟨a⟩ melalui pangkat positif.
- **Poin bahasan:** • Seluruh pangkat; • Ketertutupan pangkat; • Minimalitas himpunan
- **Definisi & notasi:** ⟨a⟩sg={aⁿ:n≥1}; ⟨a⟩mon={aⁿ:n≥0} dalam monoid.
- **Rumus & prosedur:** Hukum pangkat memberi ketertutupan; setiap subsemigrup memuat a juga memuat semua aⁿ lewat induksi.
- **Contoh & latihan:** a=2 pada N0 aditif: ⟨2⟩sg={2,4,…}, ⟨2⟩mon={0,2,4,…}; latihan bandingkan.
- **Batas & asumsi:** Generator semigrup dan monoid berbeda pada produk kosong.
- **Keterkaitan:** Alat: B28-03A, B28-03B; Pemakai: B28-03D, B28-05A, B28-05C, B28-15D; Orientasi: B28-05C; Catatan: B28-03A; B28-03B; B28-05C

</details>

<details>
<summary><strong>D. Evaluasi eksponen sebagai homomorfisme</strong></summary>

**Catatan:** Model satu generator dipakai ulang tanpa mengulang teori grup siklik. ID B28-03D; peran inti.

**Brief:**
- **Tujuan:** Pembaca menentukan peta kanonik dari N positif dan N0.
- **Poin bahasan:** • Peta n↦aⁿ; • Operasi penjumlahan; • Citra siklik
- **Definisi & notasi:** φa:(N≥1,+)→S, atau (N0,+)→M, diberikan oleh aⁿ.
- **Rumus & prosedur:** Buktikan φa(m+n)=φa(m)φa(n); citra sama dengan himpunan pangkat dan nilai 0 tepat 1M.
- **Contoh & latihan:** Untuk e²=e, semua n≥1 dipetakan ke e; latihan cari citra pada {0,1} multiplikatif dengan a=0.
- **Batas & asumsi:** Ini evaluasi eksponen, bukan klaim semua semigrup siklik adalah grup.
- **Keterkaitan:** Alat: B28-03A, B28-03C; Pemakai: B28-06C, B28-12E; Orientasi: B28-06C; Catatan: B28-03A; B28-03C; B28-06C

</details>

<details>
<summary><strong>E. Relasi pangkat yang merambat</strong></summary>

**Catatan:** Menyebut batas eksponen mencegah penggunaan a⁰ tersembunyi. ID B28-03E; peran inti.

**Brief:**
- **Tujuan:** Pembaca mempropagasikan satu kesamaan pangkat ke ekor.
- **Poin bahasan:** • Kesamaan aⁱ=aʲ; • Perkalian lanjut; • Selisih j−i
- **Definisi & notasi:** Ambil 1≤i&lt;j dan p=j−i.
- **Rumus & prosedur:** Untuk t≥0 buktikan aⁱ⁺ᵗ=aʲ⁺ᵗ, dengan t=0 terpisah jika semigrup tanpa satu; gunakan perkalian aᵗ untuk t≥1.
- **Contoh & latihan:** Pada penjumlahan terpotong min(3,x+y), a=1 memberi a³=a⁴=3; latihan tentukan a⁵.
- **Batas & asumsi:** Relasi eksponen belum tentu minimal; periode minimal baru Bab15.
- **Keterkaitan:** Alat: B28-03A; Pemakai: B28-13D, B28-15A; Orientasi: B28-15A; Catatan: B28-03A; B28-15A

</details>

<details>
<summary><strong>F. Pangkat produk yang tidak komutatif</strong></summary>

**Catatan:** Contoh transformasi dijelaskan dengan fungsi eksplisit sebelum teori Bab14. ID B28-03F; peran uji.

**Brief:**
- **Tujuan:** Pembaca menjelaskan kapan (ab)ⁿ=aⁿbⁿ dapat digunakan.
- **Poin bahasan:** • Kasus ab=ba; • Induksi komutatif; • Saksi kegagalan
- **Definisi & notasi:** Komutasi a,b berarti ab=ba, tanpa mewajibkan seluruh S komutatif.
- **Rumus & prosedur:** Jika ab=ba, pindahkan b melewati a dengan induksi; tanpa syarat ini jangan menukar faktor.
- **Contoh & latihan:** Pada transformasi {0,1}, a tukar titik dan b konstan 0: (ab)² konstan1 tetapi a²b² konstan0; latihan cek n=2.
- **Batas & asumsi:** Komposisi fg=f∘g, diterapkan dari kanan.
- **Keterkaitan:** Alat: B28-03A; Pemakai: B28-14A; Orientasi: B28-14A; Catatan: B28-03A; B28-14A

</details>

</details>

<details>
<summary><strong>Bab 4: Pembatalan, invers sepihak, dan unit</strong></summary>

**Catatan:** Pembatalan dipisahkan dari keberadaan invers; hasil hingga dibuktikan dengan injeksi dan surjeksi, bukan dipindahkan ke kasus tak hingga.

<details>
<summary><strong>A. Pembatalan kiri dan kanan</strong></summary>

**Catatan:** Menjaga orientasi dua hukum. ID B28-04A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca membedakan dua hukum pembatalan.
- **Poin bahasan:** • Peta translasi kiri; • Peta translasi kanan; • Injektivitas translasi
- **Definisi & notasi:** Kiri: ax=ay⇒x=y; kanan: xa=ya⇒x=y untuk setiap a.
- **Rumus & prosedur:** Terjemahkan masing-masing hukum ke injektivitas Lₐ dan Rₐ; uji kedua sisi terpisah.
- **Contoh & latihan:** Left-zero dengan dua elemen gagal pembatalan kiri tetapi memenuhi kanan; latihan dual right-zero.
- **Batas & asumsi:** Penamaan mengikuti faktor yang dibatalkan, bukan posisi variabel.
- **Keterkaitan:** Alat: B28-01B; Pemakai: B28-04B, B28-04E, B28-07C, B28-07D, B28-12B; Orientasi: B28-04B; Catatan: B28-01B; B28-04B

</details>

<details>
<summary><strong>B. Monoid cancellative yang bukan grup</strong></summary>

**Catatan:** Menutup miskonsepsi utama bekal riset. ID B28-04B; peran uji.

**Brief:**
- **Tujuan:** Pembaca memberikan counterexample tak hingga yang memenuhi pembatalan.
- **Poin bahasan:** • Penambahan N0; • Tidak ada lawan; • Persamaan tanpa solusi
- **Definisi & notasi:** Cancellative berarti pembatalan kiri dan kanan.
- **Rumus & prosedur:** Dari a+x=a+y pada N0 peroleh x=y lewat aritmetika; persamaan 1+x=0 mustahil karena x≥0.
- **Contoh & latihan:** Latihan bandingkan (Z,+) dan (N≥1,+) dari identitas dan invers.
- **Batas & asumsi:** Ketiadaan invers tidak membantah pembatalan; finiteness tidak tersedia.
- **Keterkaitan:** Alat: B28-04A, B28-01E; Pemakai: B28-04E, B28-18C; Orientasi: tidak dinyatakan; Catatan: B28-04A; B28-01E

</details>

<details>
<summary><strong>C. Invers kiri dan kanan yang bertemu</strong></summary>

**Catatan:** Contoh fungsi mencegah transfer diam-diam dari grup. ID B28-04C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan keunikan invers dua sisi.
- **Poin bahasan:** • Persamaan ba=1; • Persamaan ac=1; • Kesamaan b=c
- **Definisi & notasi:** b invers kiri a, c invers kanan a dalam monoid.
- **Rumus & prosedur:** Hitung b=b(ac)=(ba)c=c; deduksi invers dua sisi tunggal bila ada.
- **Contoh & latihan:** Pada monoid fungsi N0→N0, shift s(n)=n+1 dan p(n)=max(n−1,0) memberi ps=id tetapi sp≠id; latihan nilai di0.
- **Batas & asumsi:** Invers satu sisi sendiri tidak cukup pada monoid tak hingga.
- **Keterkaitan:** Alat: B28-02A, B28-01B; Pemakai: B28-04D, B28-04E; Orientasi: B28-14A; Catatan: B28-02A; B28-01B; B28-14A

</details>

<details>
<summary><strong>D. Unit membentuk bagian grup dalam monoid</strong></summary>

**Catatan:** Hukum grup muncul hanya pada subhimpunan terdefinisi. ID B28-04D; peran inti.

**Brief:**
- **Tujuan:** Pembaca mengidentifikasi unit dan aturan invers produk.
- **Poin bahasan:** • Himpunan U(M); • Perkalian unit; • Invers urutan balik
- **Definisi & notasi:** U(M)={u:∃v,uv=vu=1}; v ditulis u⁻¹ hanya untuk unit.
- **Rumus & prosedur:** 1 unit; jika u,v unit maka (uv)⁻¹=v⁻¹u⁻¹ dengan dua pemeriksaan; invers unit juga unit.
- **Contoh & latihan:** Unit (N0,+) hanya0; unit {0,1} multiplikatif hanya1; latihan unit monoid transformasi dua titik.
- **Batas & asumsi:** Grup unit pembanding lokal; bukan seluruh monoid dan bukan klasifikasi grup.
- **Keterkaitan:** Alat: B28-04C, B28-03B; Pemakai: B28-07C, B28-14B, B28-15E, B28-18A; Orientasi: tidak dinyatakan; Catatan: B28-04C; B28-03B; Buku12

</details>

<details>
<summary><strong>E. Monoid hingga cancellative adalah grup</strong></summary>

**Catatan:** Semua hipotesis dicatat pada langkah pemakaiannya. ID B28-04E; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan invers ada dengan argumen hingga.
- **Poin bahasan:** • Injeksi translasi; • Surjeksi hingga; • Penyatuan invers; • Kontras N0 tak hingga
- **Definisi & notasi:** M monoid hingga dan cancellative kiri maupun kanan.
- **Rumus & prosedur:** Lₐ,Rₐ injektif maka surjektif, pilih ax=1 dan ya=1, lalu x=y memakai B28-04C.
- **Contoh & latihan:** Pada monoid hingga {0,1}, L₀ tidak injektif; latihan tunjuk mengapa bukti gagal di N0.
- **Batas & asumsi:** Tidak mengklaim satu sisi cukup dari bukti ini, dan tidak menghapus syarat hingga.
- **Keterkaitan:** Alat: B28-04A, B28-04C, B28-04B; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-04A; B28-04C; B28-04B

</details>

</details>

<details>
<summary><strong>Bab 5: Substruktur dan pembangkitan</strong></summary>

**Catatan:** Subsemigrup nonkosong dan submonoid yang memuat identitas dibedakan; generasi dijelaskan dengan produk hingga dan universal minimality.

<details>
<summary><strong>A. Subsemigrup dan submonoid</strong></summary>

**Catatan:** Mencegah perpindahan konvensi substruktur. ID B28-05A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca memeriksa substruktur dengan konvensi nonkosong.
- **Poin bahasan:** • Ketertutupan produk; • Identitas warisan; • Satuan internal
- **Definisi & notasi:** T⊆S subsemigrup jika T≠∅ dan TT⊆T; submonoid M harus memuat 1M.
- **Rumus & prosedur:** Uji ketertutupan lalu syarat identitas ambient, bukan sekadar adanya identitas internal.
- **Contoh & latihan:** {0} pada {0,1} multiplikatif adalah semigrup dan monoid internal, bukan submonoid unital; latihan {1}.
- **Batas & asumsi:** Istilah submonoid selalu unital dalam buku ini.
- **Keterkaitan:** Alat: B28-02A, B28-03C; Pemakai: B28-05B, B28-06B, B28-06C, B28-11A; Orientasi: tidak dinyatakan; Catatan: B28-02A; B28-03C

</details>

<details>
<summary><strong>B. Irisan dengan syarat nonkosong</strong></summary>

**Catatan:** Pagar nonkosong dipakai pada definisi pembangkitan. ID B28-05B; peran inti.

**Brief:**
- **Tujuan:** Pembaca menentukan kapan irisan tetap substruktur.
- **Poin bahasan:** • Irisan keluarga; • Elemen bersama; • Submonoid ambient
- **Definisi & notasi:** ∩Tᵢ tertutup produk; nonkosong perlu dicek untuk subsemigrup.
- **Rumus & prosedur:** Bila x,y dalam semua Tᵢ maka xy juga; untuk submonoid 1M memastikan nonkosong.
- **Contoh & latihan:** {0}∩{1}=∅ dalam {0,1}; latihan irisan submonoid {1} dan {0,1}.
- **Batas & asumsi:** Subsemigrup kosong tidak dipakai sebagai struktur di sini.
- **Keterkaitan:** Alat: B28-05A; Pemakai: B28-05C; Orientasi: tidak dinyatakan; Catatan: B28-05A

</details>

<details>
<summary><strong>C. Produk hingga sebagai pembangkit</strong></summary>

**Catatan:** Minimalitas dibuktikan dari deskripsi produk, bukan diasumsikan. ID B28-05C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membangun struktur terkecil yang memuat A.
- **Poin bahasan:** • Produk nonkosong; • Produk kosong monoid; • Minimalitas hasil
- **Definisi & notasi:** Untuk A≠∅, ⟨A⟩sg semua a₁…aₙ,n≥1; ⟨A⟩mon mengizinkan n=0.
- **Rumus & prosedur:** Asosiativitas memberi ketertutupan, dan induksi panjang menunjukkan setiap substruktur yang memuat A memuat seluruh produk.
- **Contoh & latihan:** {2,3} membangkitkan {2,3,4,…} sebagai semigrup aditif dan menambah0 sebagai monoid; latihan tunjuk1 tak muncul.
- **Batas & asumsi:** ⟨∅⟩mon={1}, sedangkan ⟨∅⟩sg tidak didefinisikan dengan konvensi nonkosong.
- **Keterkaitan:** Alat: B28-01B, B28-03C, B28-05B; Pemakai: B28-05D, B28-05E, B28-12D; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-03C; B28-05B

</details>

<details>
<summary><strong>D. Closure hingga dan bukti berhenti</strong></summary>

**Catatan:** Bukti terminasi terpisah dari satu hasil program. ID B28-05D; peran inti.

**Brief:**
- **Tujuan:** Pembaca menghitung subsemigrup tabel hingga tanpa klaim untuk kasus tak hingga.
- **Poin bahasan:** • Himpunan awal; • Penambahan produk; • Titik tetap
- **Definisi & notasi:** C₀=A≠∅, Cₙ₊₁=Cₙ∪CₙCₙ pada S hingga.
- **Rumus & prosedur:** Cₙ bertambah dalam S hingga sehingga stabil setelah paling banyak ukuran S kenaikan ketat; titik stabil tertutup dan minimal via induksi.
- **Contoh & latihan:** Pada min(3,x+y), A={1} memberi {1},{1,2},{1,2,3}; latihan mulai A={2}.
- **Batas & asumsi:** Implementasi hanya aritmetika lokal, bukan perangkat lunak semigrup eksternal.
- **Keterkaitan:** Alat: B28-05C, B28-01C; Pemakai: B28-05E; Orientasi: tidak dinyatakan; Catatan: B28-05C; B28-01C

</details>

<details>
<summary><strong>E. Generator berlebih dan generator perlu</strong></summary>

**Catatan:** Hasil komputasi dibatasi pada contoh yang dinyatakan. ID B28-05E; peran uji.

**Brief:**
- **Tujuan:** Pembaca mengevaluasi klaim himpunan generator.
- **Poin bahasan:** • Penghapusan generator; • Saksi tidak terbangkit; • Ketaktergantian urutan
- **Definisi & notasi:** A menghasilkan T jika ⟨A⟩=T dalam jenis semigrup/monoid yang sudah dipilih.
- **Rumus & prosedur:** Uji tiap penghapusan pada contoh hingga; gunakan invariant seperti paritas untuk membantah generasi tak hingga.
- **Contoh & latihan:** Pada N0, {2,3,4} berlebih karena4=2+2, tetapi {2,3} tidak membangkitkan1; latihan bandingkan {1,2}.
- **Batas & asumsi:** Tidak mengklaim algoritme basis minimum umum atau keunikan generator.
- **Keterkaitan:** Alat: B28-05C, B28-05D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-05C; B28-05D

</details>

</details>

<details>
<summary><strong>Bab 6: Homomorfisme dan kernel sebagai relasi</strong></summary>

**Catatan:** Peta semigrup hanya menjaga perkalian, peta monoid juga menjaga satu; kernel berupa relasi pasangan, bukan sekadar fiber identitas.

<details>
<summary><strong>A. Peta semigrup yang menjaga produk</strong></summary>

**Catatan:** Contoh konstan menjaga perbedaan kategori peta. ID B28-06A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca menguji syarat homomorfisme semigrup.
- **Poin bahasan:** • Domain dan kodomain; • Persamaan f(xy); • Tidak wajib unital
- **Definisi & notasi:** f:S→T homomorfisme semigrup bila f(xy)=f(x)f(y).
- **Rumus & prosedur:** Tulis operasi sumber/target, evaluasi kedua sisi untuk x,y, lalu tentukan syarat tambahan bila monoid.
- **Contoh & latihan:** Peta konstan0 pada {0,1} multiplikatif menjaga produk; latihan peta konstan1.
- **Batas & asumsi:** Tidak otomatis menjaga identitas walau sumber dan target monoid.
- **Keterkaitan:** Alat: B28-01B, B28-02D; Pemakai: B28-06B, B28-06C, B28-06D, B28-06E, B28-08F, B28-11E, B28-17D; Orientasi: B28-06B; Catatan: B28-01B; B28-02D; B28-06B

</details>

<details>
<summary><strong>B. Peta monoid harus menjaga satu</strong></summary>

**Catatan:** Menghindari konvensi identitas internal yang tersembunyi. ID B28-06B; peran inti.

**Brief:**
- **Tujuan:** Pembaca membedakan morphism monoid dari peta semigrup.
- **Poin bahasan:** • Syarat f(1)=1; • Identitas citra; • Pembatasan kodomain
- **Definisi & notasi:** Homomorfisme monoid unital menjaga produk dan identitas ambient.
- **Rumus & prosedur:** Dari f(1)f(x)=f(x)f(1)=f(x), simpulkan f(1) netral pada citra, belum tentu seluruh target tanpa surjeksi.
- **Contoh & latihan:** Peta konstan0 sebelumnya bukan unital ke {0,1} tetapi unital ke monoid internal {0}; latihan peta n↦2n pada N0.
- **Batas & asumsi:** Kodomain harus disebut sebelum memutuskan sifat unital.
- **Keterkaitan:** Alat: B28-06A, B28-02A, B28-05A; Pemakai: B28-06C, B28-06D, B28-06F, B28-09B, B28-12C; Orientasi: tidak dinyatakan; Catatan: B28-06A; B28-02A; B28-05A

</details>

<details>
<summary><strong>C. Citra dan preimage substruktur</strong></summary>

**Catatan:** Hipotesis nonkosong dinyatakan per jenis substruktur. ID B28-06C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan ketertutupan citra dan preimage yang tepat.
- **Poin bahasan:** • Citra nonkosong; • Preimage mungkin kosong; • Kasus submonoid
- **Definisi & notasi:** f(T) citra, f⁻¹(V)={s:f(s)∈V}.
- **Rumus & prosedur:** Citra T tertutup karena f(x)f(y)=f(xy); preimage V tertutup tetapi perlu nonkosong, sedangkan preimage submonoid oleh peta unital memuat1.
- **Contoh & latihan:** Peta konstan0 pada N0 aditif menarik balik subsemigrup N≥1 menjadi kosong; latihan f(n)=2n dan preimage submonoid3N0.
- **Batas & asumsi:** Preimage kosong bukan subsemigrup; preimage submonoid oleh peta monoid tetap nonkosong.
- **Keterkaitan:** Alat: B28-06A, B28-06B, B28-05A, B28-03D; Pemakai: B28-06F, B28-09D, B28-11E; Orientasi: tidak dinyatakan; Catatan: B28-06A; B28-06B; B28-05A; B28-03D

</details>

<details>
<summary><strong>D. Komposisi dan peta identitas</strong></summary>

**Catatan:** Bekal diagram faktorisasi Bab9. ID B28-06D; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan tertutupnya kelas homomorfisme terhadap komposisi.
- **Poin bahasan:** • Urutan g∘f; • Identitas struktur; • Pelestarian satu
- **Definisi & notasi:** f:S→T,g:T→U dan idS:S→S.
- **Rumus & prosedur:** Hitung (g∘f)(xy)=g(f(x)f(y))=g(f(x))g(f(y)); pada monoid cek nilai1 terpisah.
- **Contoh & latihan:** Pada N0, f(n)=2n,g(n)=3n memberi g∘f(n)=6n; latihan dua peta konstan pada monoid berbeda.
- **Batas & asumsi:** Komposisi memerlukan kodomain/domain yang cocok, bukan hanya rumus.
- **Keterkaitan:** Alat: B28-06A, B28-06B; Pemakai: B28-07B, B28-09C, B28-12D; Orientasi: tidak dinyatakan; Catatan: B28-06A; B28-06B

</details>

<details>
<summary><strong>E. Kernel relasi bukan fiber identitas</strong></summary>

**Catatan:** Ini definisi kernel yang dipakai quotient. ID B28-06E; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan kernel relasi adalah ekuivalensi kompatibel.
- **Poin bahasan:** • Pasangan bernilai sama; • Tiga aksioma ekuivalensi; • Kompatibilitas dua faktor
- **Definisi & notasi:** kerrel(f)={(x,y):f(x)=f(y)}; fiber satu f⁻¹(1) berbeda objek.
- **Rumus & prosedur:** Ekuivalensi dari kesamaan; bila f(x)=f(x′),f(y)=f(y′), gunakan pelestarian produk untuk f(xy)=f(x′y′).
- **Contoh & latihan:** Peta panjang produk hingga menuju N0 menyamakan ab dan ba; latihan n↦n mod3 pada N0.
- **Batas & asumsi:** Tidak menganggap fiber1 menentukan seluruh kernel sebagaimana pada grup.
- **Keterkaitan:** Alat: B28-06A; Pemakai: B28-08A, B28-08D, B28-12B; Orientasi: B28-08A, B28-12B; Catatan: B28-06A; B28-08A; B28-12B

</details>

<details>
<summary><strong>F. Isomorfisme dan invers peta</strong></summary>

**Catatan:** Mempersiapkan isomorfisme pertama tanpa circularity. ID B28-06F; peran uji.

**Brief:**
- **Tujuan:** Pembaca membuktikan homomorfisme bijektif memiliki invers struktural.
- **Poin bahasan:** • Injektif dan surjektif; • Preimage dua faktor; • Invers unital
- **Definisi & notasi:** Isomorfisme ialah homomorfisme bijektif dengan jenis semigrup/monoid dinyatakan.
- **Rumus & prosedur:** Ambil u=f(x),v=f(y); f⁻¹(uv)=xy=f⁻¹(u)f⁻¹(v); jika unital, preimage1 ialah1.
- **Contoh & latihan:** n↦2n dari N0 ke2N0 aditif isomorfisme, bukan onto N0; latihan tentukan invers pada2N0.
- **Batas & asumsi:** Kodomain menentukan surjektivitas.
- **Keterkaitan:** Alat: B28-06B, B28-06C; Pemakai: B28-09D, B28-14C; Orientasi: tidak dinyatakan; Catatan: B28-06B; B28-06C

</details>

</details>

<details>
<summary><strong>Bab 7: Produk langsung dan semigrup lawan</strong></summary>

**Catatan:** Produk memberi model koordinat independen; operasi lawan menguji orientasi kiri-kanan tanpa menambah teori kategori.

<details>
<summary><strong>A. Perkalian pada produk langsung</strong></summary>

**Catatan:** Sumber contoh rectangular band Bab17. ID B28-07A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca membangun semigrup koordinat demi koordinat.
- **Poin bahasan:** • Pasangan terurut; • Asosiativitas koordinat; • Satuan pasangan
- **Definisi & notasi:** S×T dengan (s,t)(u,v)=(su,tv).
- **Rumus & prosedur:** Periksa asosiativitas di masing-masing koordinat; jika monoid, identitas (1S,1T).
- **Contoh & latihan:** N0×N0 aditif: (1,2)+(3,4)=(4,6); latihan produk left-zero dengan right-zero.
- **Batas & asumsi:** Kedua faktor nonkosong dan operasi tidak dicampur silang.
- **Keterkaitan:** Alat: B28-01B, B28-02A; Pemakai: B28-07B, B28-07C, B28-13E, B28-16E, B28-17C; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-02A

</details>

<details>
<summary><strong>B. Proyeksi dan universal property produk</strong></summary>

**Catatan:** Keunikan berarti dengan diagram tetap, bukan semua peta ke produk. ID B28-07B; peran inti.

**Brief:**
- **Tujuan:** Pembaca memfaktorkan pasangan peta melalui produk.
- **Poin bahasan:** • Dua proyeksi; • Peta berpasangan; • Keunikan koordinat
- **Definisi & notasi:** πS,πT proyeksi; untuk f:X→S,g:X→T tetapkan h(x)=(f(x),g(x)).
- **Rumus & prosedur:** Cek h(xy)=h(x)h(y); πS∘h=f dan πT∘h=g memaksa setiap koordinat, jadi unik.
- **Contoh & latihan:** f(n)=2n,g(n)=3n memberi h(n)=(2n,3n); latihan pulihkan h dari kedua proyeksi.
- **Batas & asumsi:** Semua peta harus sejenis; pada monoid cek unital.
- **Keterkaitan:** Alat: B28-07A, B28-06D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-07A; B28-06D

</details>

<details>
<summary><strong>C. Diagonal dan preservasi sifat</strong></summary>

**Catatan:** Tugas sifat berbeda dari universal property. ID B28-07C; peran inti.

**Brief:**
- **Tujuan:** Pembaca menentukan sifat yang diwarisi produk.
- **Poin bahasan:** • Diagonal Δ; • Pembatalan koordinat; • Idempoten pasangan
- **Definisi & notasi:** Δ:S→S×S, Δ(s)=(s,s).
- **Rumus & prosedur:** Δ menjaga produk dan injektif; buktikan produk cancellative bila kedua faktor cancellative dan (e,f) idempoten iff e,f idempoten.
- **Contoh & latihan:** Produk dua left-zero tetap left-zero; latihan unit N0×{0,1} dengan operasi per faktor.
- **Batas & asumsi:** Tidak menyatakan setiap subsemigrup produk adalah produk dua substruktur.
- **Keterkaitan:** Alat: B28-07A, B28-04A, B28-04D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-07A; B28-04A; B28-04D

</details>

<details>
<summary><strong>D. Operasi lawan membalik faktor</strong></summary>

**Catatan:** Membuktikan dualitas daripada sekadar mengganti nama. ID B28-07D; peran inti.

**Brief:**
- **Tujuan:** Pembaca mendefinisikan Sᵒᵖ dan mentransfer hukum kiri-kanan.
- **Poin bahasan:** • Produk x⋆y=yx; • Asosiativitas lawan; • Dua kali pembalikan
- **Definisi & notasi:** Sᵒᵖ memiliki himpunan sama dan perkalian dibalik.
- **Rumus & prosedur:** (x⋆y)⋆z=z(yx)=(zy)x=x⋆(y⋆z); identitas tetap, dan (Sᵒᵖ)ᵒᵖ=S.
- **Contoh & latihan:** Lawan left-zero ialah right-zero; latihan terjemahkan pembatalan kiri menjadi kanan.
- **Batas & asumsi:** Peta identitas S→Sᵒᵖ bukan homomorfisme kecuali S komutatif.
- **Keterkaitan:** Alat: B28-01B, B28-04A; Pemakai: B28-07E, B28-16F; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-04A

</details>

<details>
<summary><strong>E. Antihomomorfisme sebagai peta ke lawan</strong></summary>

**Catatan:** Konteks konkret membatasi pembicaraan string. ID B28-07E; peran uji.

**Brief:**
- **Tujuan:** Pembaca membaca pembalikan urutan secara tepat.
- **Poin bahasan:** • Rumus f(xy)=f(y)f(x); • Kodomain lawan; • Reversal produk
- **Definisi & notasi:** Antihomomorfisme S→T adalah homomorfisme S→Tᵒᵖ.
- **Rumus & prosedur:** Terjemahkan rumus dengan operasi ⋆; untuk pembalikan produk hingga, balik urutan seluruh faktor lewat induksi.
- **Contoh & latihan:** Pembalikan urutan tuple memenuhi rev(uv)=rev(v)rev(u); latihan u=ab,v=baa.
- **Batas & asumsi:** Tuple dipakai sebagai objek aljabar, bukan bahasa formal/automata; tanpa algoritme pengenal.
- **Keterkaitan:** Alat: B28-07D, B28-03A; Pemakai: B28-12A; Orientasi: B28-12A; Catatan: B28-07D; B28-03A; B28-12A

</details>

</details>

<details>
<summary><strong>Bab 8: Kongruensi dua sisi</strong></summary>

**Catatan:** Ekuivalensi biasa diuji kompatibilitas kiri dan kanan; counterexample partisi serta kernel memberi dua jalur menuju quotient.

<details>
<summary><strong>A. Ekuivalensi dan kompatibilitas dua sisi</strong></summary>

**Catatan:** Definisi mengikuti kebutuhan quotient dua argumen. ID B28-08A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca menyatakan definisi kongruensi semigrup.
- **Poin bahasan:** • Refleksif simetris transitif; • Perkalian kiri; • Perkalian kanan
- **Definisi & notasi:** ρ kongruensi bila ekuivalensi dan aρb⇒xaρxb serta axρbx untuk semua x.
- **Rumus & prosedur:** Tulis lima syarat terpisah dan jelaskan mengapa bentuk relasi diperlukan sebelum membagi ke kelas.
- **Contoh & latihan:** Mod3 pada N0 aditif: aρb iff3 membagi a−b; latihan buktikan simetri dan transitivitas.
- **Batas & asumsi:** Selisih dipakai di Z meskipun a,b∈N0; tidak mendefinisikan operasi pengurangan di N0.
- **Keterkaitan:** Alat: B28-06E; Pemakai: B28-08B, B28-08C, B28-10D, B28-11C; Orientasi: B28-08B; Catatan: B28-06E; B28-08B

</details>

<details>
<summary><strong>B. Bentuk kompatibilitas serentak</strong></summary>

**Catatan:** Menyambungkan konvensi GAP dan bentuk serentak mathlib. ID B28-08B; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan ekuivalensi dua formulasi kongruensi.
- **Poin bahasan:** • Pasangan aρa′; • Pasangan bρb′; • Langkah abρa′b′
- **Definisi & notasi:** Bentuk serentak: aρa′ dan bρb′⇒abρa′b′.
- **Rumus & prosedur:** Dua sisi memberi abρa′bρa′b′ via transitivitas; sebaliknya tahan satu faktor dengan refleksivitas.
- **Contoh & latihan:** Latihan tulis kedua arah untuk tabel left-zero; bandingkan definisi Con pada sumber formal.
- **Batas & asumsi:** Relasi harus refleksif dan transitif untuk argumen ekuivalensi ini.
- **Keterkaitan:** Alat: B28-08A; Pemakai: B28-08D, B28-08E, B28-08F, B28-09A, B28-10A; Orientasi: tidak dinyatakan; Catatan: B28-08A

</details>

<details>
<summary><strong>C. Partisi yang gagal menjadi kongruensi</strong></summary>

**Catatan:** Saksi kegagalan disimpan sebagai regresi utama. ID B28-08C; peran uji.

**Brief:**
- **Tujuan:** Pembaca membantah quotient dengan saksi dua wakil.
- **Poin bahasan:** • Operasi terpotong; • Blok {1,2}; • Hasil blok berbeda
- **Definisi & notasi:** M={0,1,2,3}, x*y=min(3,x+y); blok {0},{1,2},{3}.
- **Rumus & prosedur:** Tunjukkan asosiativitas dengan min(3,x+y+z), lalu 1ρ2 tetapi 1*1=2 tidak ρ2*1=3.
- **Contoh & latihan:** Latihan cek perkalian kiri oleh1 dan usulkan penggabungan blok yang memperbaiki relasi.
- **Batas & asumsi:** Ekuivalensi partisi benar, yang gagal adalah kompatibilitas.
- **Keterkaitan:** Alat: B28-08A, B28-01C; Pemakai: B28-09A, B28-10B, B28-18C; Orientasi: tidak dinyatakan; Catatan: B28-08A; B28-01C

</details>

<details>
<summary><strong>D. Kernel homomorfisme sebagai kongruensi</strong></summary>

**Catatan:** Fungsi subbab adalah konstruksi quotient, bukan mendefinisikan ulang kernel. ID B28-08D; peran inti.

**Brief:**
- **Tujuan:** Pembaca memakai kernel relasi untuk menghasilkan quotient sah.
- **Poin bahasan:** • Equality dalam target; • Pelestarian produk; • Kasus injektif
- **Definisi & notasi:** kerrel f seperti B28-06E; Δ={(x,x)}.
- **Rumus & prosedur:** Ulang hanya langkah kompatibilitas yang diperlukan: f(ab)=f(a)f(b); kerrel f=Δ iff f injektif.
- **Contoh & latihan:** φ:N0→Z/3Z aditif memiliki kernel relasi mod3; latihan fiber0={0,3,…} dan pasangan (1,4).
- **Batas & asumsi:** Pasangan (1,4) di kernel relasi meskipun1,4 bukan fiber0.
- **Keterkaitan:** Alat: B28-06E, B28-08B; Pemakai: B28-09C, B28-14E; Orientasi: B28-09C; Catatan: B28-06E; B28-08B; B28-09C

</details>

<details>
<summary><strong>E. Kongruensi pada left-zero</strong></summary>

**Catatan:** Menawarkan keluarga positif selain kernel aritmetika. ID B28-08E; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan semua ekuivalensi pada left-zero kompatibel.
- **Poin bahasan:** • Produk memilih kiri; • Ketergantungan satu faktor; • Quotient left-zero
- **Definisi & notasi:** Pada L, xy=x untuk semua x,y.
- **Rumus & prosedur:** Jika aρa′,bρb′ maka ab=aρa′=a′b′; jadi setiap ekuivalensi kongruensi; dual untuk right-zero.
- **Contoh & latihan:** Untuk {a,b,c}, blok {a,b},{c} sah; latihan tulis tabel kelas yang tetap left-zero.
- **Batas & asumsi:** Pernyataan tidak berlaku untuk semua semigrup seperti counterexample B28-08C.
- **Keterkaitan:** Alat: B28-01B, B28-08B; Pemakai: B28-09A, B28-10C; Orientasi: B28-09A; Catatan: B28-01B; B28-08B; B28-09A

</details>

<details>
<summary><strong>F. Tarikan balik kongruensi</strong></summary>

**Catatan:** Persiapan korespondensi kongruensi melalui surjeksi. ID B28-08F; peran inti.

**Brief:**
- **Tujuan:** Pembaca membangun kongruensi sumber melalui peta.
- **Poin bahasan:** • Relasi f(a)σf(b); • Ekuivalensi tarikan; • Kompatibilitas sumber
- **Definisi & notasi:** Untuk homomorfisme f:S→T dan σ kongruensi T, f⁻¹σ={(a,b):f(a)σf(b)}.
- **Rumus & prosedur:** Tiga aksioma ditarik dari σ; kompatibilitas memakai f(ab)=f(a)f(b) dan kompatibilitas σ.
- **Contoh & latihan:** f(n)=2n pada N0, σ mod4 ditarik menjadi mod2; latihan f(n)=3n dengan σ mod3.
- **Batas & asumsi:** Bukan preimage satu kelas; relasi berada pada S×S.
- **Keterkaitan:** Alat: B28-06A, B28-08B; Pemakai: B28-10E, B28-18D; Orientasi: B28-10E; Catatan: B28-06A; B28-08B; B28-10E

</details>

</details>

<details>
<summary><strong>Bab 9: Quotient, faktorisasi, dan isomorfisme pertama</strong></summary>

**Catatan:** Quotient dibangun pada kelas dengan bukti bebas wakil; peta universal dan isomorfisme citra dijelaskan beserta domainnya.

<details>
<summary><strong>A. Perkalian kelas yang bebas wakil</strong></summary>

**Catatan:** Formula kelas menjadi simpul utama semua quotient. ID B28-09A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca membangun semigrup S/ρ.
- **Poin bahasan:** • Kelas [a]; • Aturan [a][b]=[ab]; • Bukti bebas wakil
- **Definisi & notasi:** S/ρ himpunan kelas ekuivalensi kongruensi ρ.
- **Rumus & prosedur:** Bila aρa′,bρb′ maka abρa′b′, jadi perkalian terdefinisi; asosiativitas turun dari [(ab)c]=[a(bc)].
- **Contoh & latihan:** Mod3 pada N0 memberi [1]+[2]=[0]; latihan quotient left-zero tiga elemen dengan dua blok.
- **Batas & asumsi:** Jangan mendefinisikan perkalian sebelum memeriksa kompatibilitas.
- **Keterkaitan:** Alat: B28-08B, B28-08C, B28-08E; Pemakai: B28-09B, B28-09E, B28-10A, B28-11D, B28-13A, B28-17E; Orientasi: tidak dinyatakan; Catatan: B28-08B; B28-08C; B28-08E

</details>

<details>
<summary><strong>B. Proyeksi quotient dan identitas</strong></summary>

**Catatan:** Satu quotient dapat memiliki struktur lebih sederhana. ID B28-09B; peran inti.

**Brief:**
- **Tujuan:** Pembaca menurunkan monoid dan peta kanonik ke quotient.
- **Poin bahasan:** • Proyeksi q; • Surjektivitas kelas; • Identitas [1]
- **Definisi & notasi:** q:S→S/ρ, q(a)=[a]; bila M monoid, [1M] identitas.
- **Rumus & prosedur:** q(ab)=[ab]=[a][b]; setiap kelas punya wakil, jadi q onto; periksa [1][a]=[a]=[a][1].
- **Contoh & latihan:** Dalam quotient monoid terpotong yang menyatukan {1,2,3}, [0] netral dan kelas lain penyerap; latihan tulis tabel.
- **Batas & asumsi:** Notasi identitas aditif [0] dibedakan dari penyerap kelas.
- **Keterkaitan:** Alat: B28-09A, B28-02A, B28-06B; Pemakai: B28-09C, B28-10E, B28-11D; Orientasi: tidak dinyatakan; Catatan: B28-09A; B28-02A; B28-06B

</details>

<details>
<summary><strong>C. Peta turun melalui quotient</strong></summary>

**Catatan:** Ada satu peta dengan diagram tetap, bukan satu homomorfisme sembarang. ID B28-09C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan universal property quotient.
- **Poin bahasan:** • Syarat ρ⊆kerrel f; • Formula f̄([a])=f(a); • Keunikan dari surjeksi
- **Definisi & notasi:** f:S→T homomorfisme dan konstan pada kelas ρ.
- **Rumus & prosedur:** Syarat memastikan bebas wakil; hitung f̄([a][b]); jika gq=f maka g([a])=f(a) memaksa g=f̄.
- **Contoh & latihan:** n↦n mod6 tidak turun melalui mod3 sebab0ρ3 tetapi nilainya berbeda; latihan peta mod3 turun melalui mod6.
- **Batas & asumsi:** Pada monoid gunakan f unital dan f̄ unital, domain-codomain ditulis eksplisit.
- **Keterkaitan:** Alat: B28-06D, B28-08D, B28-09B; Pemakai: B28-09D, B28-10E, B28-13B; Orientasi: tidak dinyatakan; Catatan: B28-06D; B28-08D; B28-09B

</details>

<details>
<summary><strong>D. Isomorfisme pertama menuju citra</strong></summary>

**Catatan:** Citra wajib menjadi kodomain kesimpulan. ID B28-09D; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan S/kerrel f≅im f.
- **Poin bahasan:** • Peta kelas ke citra; • Kodomain im f; • Injektivitas tepat kernel; • Surjektivitas definisional
- **Definisi & notasi:** f̂:S/kerrel f→im f, [a]↦f(a).
- **Rumus & prosedur:** Faktor dari universal property; jika nilai sama maka a kerrel f b sehingga kelas sama; setiap elemen citra memiliki preimage.
- **Contoh & latihan:** n↦2n memberi N0/Δ≅2N0, bukan seluruh N0 sebagai kodomain peta itu; latihan peta mod3.
- **Batas & asumsi:** Hasil semigrup atau monoid sesuai jenis f; bukan isomorfisme S langsung dengan target.
- **Keterkaitan:** Alat: B28-09C, B28-06F, B28-06C; Pemakai: B28-14E, B28-18B, B28-18D; Orientasi: tidak dinyatakan; Catatan: B28-09C; B28-06F; B28-06C

</details>

<details>
<summary><strong>E. Kapan quotient menjadi komutatif</strong></summary>

**Catatan:** Menjadi motivasi menambahkan relasi, bukan mengasumsikan hukum baru. ID B28-09E; peran uji.

**Brief:**
- **Tujuan:** Pembaca menguji hukum yang muncul setelah identifikasi.
- **Poin bahasan:** • Hukum turun; • Komutasi modulo ρ; • Quotient trivial
- **Definisi & notasi:** S/ρ komutatif iff abρba untuk semua a,b.
- **Rumus & prosedur:** Terjemahkan [a][b]=[b][a] menjadi [ab]=[ba]; hukum identitas dan idempotensi diterjemahkan serupa.
- **Contoh & latihan:** Left-zero dua elemen tidak komutatif, quotient satu kelas komutatif; latihan syarat idempotensi quotient.
- **Batas & asumsi:** Quotient dapat memperoleh hukum yang tidak dimiliki sumber.
- **Keterkaitan:** Alat: B28-09A, B28-01D; Pemakai: B28-10C, B28-17E; Orientasi: B28-10C; Catatan: B28-09A; B28-01D; B28-10C

</details>

</details>

<details>
<summary><strong>Bab 10: Irisan dan kongruensi terbangkit</strong></summary>

**Catatan:** Kongruensi ditata oleh inklusi; konstruksi terkecil memakai irisan atau rantai langkah dua sisi.

<details>
<summary><strong>A. Irisan kongruensi dan dua ekstrem</strong></summary>

**Catatan:** Nonkosong struktur tidak menghalangi relasi diagonal. ID B28-10A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca membuktikan irisan keluarga kongruensi tetap kongruensi.
- **Poin bahasan:** • Relasi diagonal; • Relasi universal; • Irisan keluarga
- **Definisi & notasi:** Δ dan ∇=S×S kongruensi; urutan inklusi sebagai himpunan pasangan.
- **Rumus & prosedur:** Semua aksioma diwarisi karena berlaku di setiap anggota; irisan keluarga kosong didefinisikan ∇.
- **Contoh & latihan:** Pada N0, mod2∩mod3=mod6; latihan tunjuk Δ⊆ρ⊆∇.
- **Batas & asumsi:** Tidak memerlukan S hingga; tidak membahas kisi abstrak umum.
- **Keterkaitan:** Alat: B28-08B, B28-09A; Pemakai: B28-10B, B28-10C, B28-16C; Orientasi: tidak dinyatakan; Catatan: B28-08B; B28-09A; Buku33 sebagai orientasi

</details>

<details>
<summary><strong>B. Kongruensi terkecil memuat pasangan</strong></summary>

**Catatan:** Argumen minimal tidak mengasumsikan proses komputasi selesai. ID B28-10B; peran inti.

**Brief:**
- **Tujuan:** Pembaca membangun Cg(R) dengan properti minimal.
- **Poin bahasan:** • Pasangan yang diwajibkan; • Irisan seluruh kandidat; • Hasil terkecil
- **Definisi & notasi:** Cg(R)=∩{ρ kongruensi:R⊆ρ} untuk R⊆S×S.
- **Rumus & prosedur:** Keluarga kandidat memuat ∇; irisan kongruensi, memuat R, dan termasuk setiap kandidat; deduksi Cg(ρ)=ρ.
- **Contoh & latihan:** Pada N0, relasi1~2 memaksa semua bilangan positif sekelas tetapi0 tetap terpisah; latihan beri model dua kelas.
- **Batas & asumsi:** Keberadaan tidak sama dengan algoritme putus ekuivalensi.
- **Keterkaitan:** Alat: B28-10A, B28-08C; Pemakai: B28-10C, B28-10D, B28-13A, B28-13B; Orientasi: B28-10D; Catatan: B28-10A; B28-08C; B28-10D

</details>

<details>
<summary><strong>C. Join bukan sekadar union</strong></summary>

**Catatan:** Contoh tiga elemen menguji kesalahan union. ID B28-10C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membentuk join lewat kongruensi terbangkit.
- **Poin bahasan:** • Union pasangan; • Penutupan transitif; • Upper bound terkecil
- **Definisi & notasi:** ρ∨σ=Cg(ρ∪σ); ρ∧σ=ρ∩σ.
- **Rumus & prosedur:** Union belum tentu transitif; Cg memberi kongruensi memuat keduanya dan minimal dari definisi.
- **Contoh & latihan:** Pada left-zero {a,b,c}, ρ menyatukan a,b dan σ menyatukan b,c; union tidak memuat a,c tetapi join universal.
- **Batas & asumsi:** Tidak mengklaim distributivitas lattice kongruensi semua semigrup.
- **Keterkaitan:** Alat: B28-10A, B28-10B, B28-08E, B28-09E; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-10A; B28-10B; B28-08E; B28-09E

</details>

<details>
<summary><strong>D. Rantai langkah dalam konteks dua sisi</strong></summary>

**Catatan:** Membuktikan dua inklusi menghubungkan definisi abstrak dan derivasi. ID B28-10D; peran inti.

**Brief:**
- **Tujuan:** Pembaca memberikan deskripsi derivasi Cg(R) yang dapat diperiksa.
- **Poin bahasan:** • Penggantian xuy↔xvy; • Konteks S¹; • Rantai hingga
- **Definisi & notasi:** Langkah dasar xuy↔xvy untuk (u,v)∈R dan x,y∈S¹; rantai panjang nol diizinkan.
- **Rumus & prosedur:** Relasi terhubung rantai refleksif, simetris, transitif dan stabil kiri/kanan; memuat R serta terkandung setiap kongruensi memuat R, jadi sama dengan Cg(R).
- **Contoh & latihan:** Pada N0 aditif,0+1+2↔0+2+2 memberi3~4 dari1~2; latihan sertifikat2~5.
- **Batas & asumsi:** Konteks S¹ bukan invers; deskripsi derivasi tidak memberi batas panjang algoritmik.
- **Keterkaitan:** Alat: B28-10B, B28-02E, B28-08A; Pemakai: B28-13C, B28-13F; Orientasi: tidak dinyatakan; Catatan: B28-10B; B28-02E; B28-08A

</details>

<details>
<summary><strong>E. Korespondensi melalui proyeksi surjektif</strong></summary>

**Catatan:** Pernyataan memuat data minimal yang menjamin bebas wakil. ID B28-10E; peran inti.

**Brief:**
- **Tujuan:** Pembaca memasangkan kongruensi target dengan kongruensi sumber di atas kernel.
- **Poin bahasan:** • Tarikan balik; • Relasi target dari wakil; • Dua invers
- **Definisi & notasi:** q:S→T surjektif, κ=kerrel q; ρ⊇κ di S.
- **Rumus & prosedur:** Definisikan q(a)σq(b) iff aρb; perubahan wakil aman karena κ⊆ρ, kompatibilitas memakai surjeksi; cek dua konstruksi saling invers.
- **Contoh & latihan:** N0→Z/6Z: kongruensi mod3 pada sumber memuat mod6 dan turun ke target; latihan quotient dua tahap.
- **Batas & asumsi:** Tanpa surjeksi hanya citra terkontrol; jangan menghapus syarat memuat kernel.
- **Keterkaitan:** Alat: B28-08F, B28-09B, B28-09C; Pemakai: B28-18D; Orientasi: tidak dinyatakan; Catatan: B28-08F; B28-09B; B28-09C

</details>

</details>

<details>
<summary><strong>Bab 11: Ideal semigrup dan quotient Rees</strong></summary>

**Catatan:** Ideal memakai penyerapan perkalian, bukan penjumlahan; runtuhkan ideal dua sisi menjadi penyerap lewat kongruensi eksplisit.

<details>
<summary><strong>A. Ideal kiri, kanan, dan dua sisi</strong></summary>

**Catatan:** Istilah ideal diberi definisi baru sesuai struktur. ID B28-11A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca membedakan ideal dari subsemigrup.
- **Poin bahasan:** • Penyerapan kiri; • Penyerapan kanan; • Nonkosong ideal
- **Definisi & notasi:** I≠∅ ideal kiri jika SI⊆I, kanan jika IS⊆I, dua sisi bila keduanya.
- **Rumus & prosedur:** Ideal kiri/kanan otomatis tertutup produk internal; subsemigrup biasa belum tentu menyerap seluruh S.
- **Contoh & latihan:** Dalam N0 aditif, {n≥3} ideal dua sisi, 2N0 submonoid bukan ideal; latihan tambah1 ke0∈2N0.
- **Batas & asumsi:** Tidak ada syarat penjumlahan tersendiri di semigrup multiplikatif.
- **Keterkaitan:** Alat: B28-05A, B28-02E; Pemakai: B28-11B, B28-11C, B28-11E, B28-14B; Orientasi: tidak dinyatakan; Catatan: B28-05A; B28-02E

</details>

<details>
<summary><strong>B. Ideal utama dan kelipatan dengan satu</strong></summary>

**Catatan:** Formula ini menentukan relasi Green Bab16. ID B28-11B; peran inti.

**Brief:**
- **Tujuan:** Pembaca menurunkan formula ideal utama yang memuat a.
- **Poin bahasan:** • Ideal kiri S¹a; • Ideal kanan aS¹; • Ideal dua sisi S¹aS¹
- **Definisi & notasi:** S¹ sesuai B28-02E; generator a∈S.
- **Rumus & prosedur:** Setiap himpunan formula menyerap di sisi yang tepat dan memuat a; setiap ideal sejenis memuatnya lewat penyerapan.
- **Contoh & latihan:** Pada (N≥1,+), S¹ memakai0 baru sehingga ideal utama a ialah {a,a+1,…}; latihan a=2.
- **Batas & asumsi:** Sa dapat tidak memuat a bila S tanpa identitas; jangan mengganti S¹a diam-diam.
- **Keterkaitan:** Alat: B28-11A, B28-02E; Pemakai: B28-16A, B28-16C, B28-16D; Orientasi: tidak dinyatakan; Catatan: B28-11A; B28-02E

</details>

<details>
<summary><strong>C. Kongruensi Rees dari ideal</strong></summary>

**Catatan:** Semua kebutuhan ideal ditunjukkan pada kasus penggantian wakil. ID B28-11C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan relasi runtuh ideal kompatibel.
- **Poin bahasan:** • Satu blok I; • Singleton luar I; • Penyerapan dua sisi
- **Definisi & notasi:** ρI=Δ∪(I×I), I ideal dua sisi nonkosong.
- **Rumus & prosedur:** Relasi adalah partisi; jika mengganti faktor dalam I, hasil kiri/kanan tetap di I, sehingga kompatibel; faktor identik tidak berubah.
- **Contoh & latihan:** Pada monoid terpotong {0,1,2,3}, I={2,3} memberi kelas {0},{1},{2,3}; latihan verifikasi 1·1 dan 1·2.
- **Batas & asumsi:** Ideal satu sisi tidak cukup untuk pembuktian dua sisi ini.
- **Keterkaitan:** Alat: B28-11A, B28-08A, B28-02B; Pemakai: B28-11D; Orientasi: tidak dinyatakan; Catatan: B28-11A; B28-08A; B28-02B

</details>

<details>
<summary><strong>D. Perkalian dalam quotient Rees</strong></summary>

**Catatan:** Quotient Rees ialah quotient kongruensi khusus, bukan formula ad hoc. ID B28-11D; peran inti.

**Brief:**
- **Tujuan:** Pembaca menghitung S/I dan penyerap barunya.
- **Poin bahasan:** • Kelas nol I; • Elemen luar ideal; • Produk yang masuk I
- **Definisi & notasi:** S/I=(S\I)⊔{0I} sebagai model kelas S/ρI.
- **Rumus & prosedur:** Jika a,b∉I dan ab∉I pertahankan ab, selain itu hasil0I; semua perkalian dengan0I menyerap.
- **Contoh & latihan:** Pada N0 terpotong di3 dan I={2,3}, model {0,1,0I} mempunyai1·1=0I; latihan bedakan identitas0 dari0I.
- **Batas & asumsi:** I=S menghasilkan satu elemen; penyerap0I bisa berbeda dari simbol angka0.
- **Keterkaitan:** Alat: B28-11C, B28-09A, B28-09B; Pemakai: B28-18A; Orientasi: tidak dinyatakan; Catatan: B28-11C; B28-09A; B28-09B

</details>

<details>
<summary><strong>E. Preimage ideal dan citra dengan surjeksi</strong></summary>

**Catatan:** Menyatakan nonkosong dan onto pada langkah berbeda. ID B28-11E; peran uji.

**Brief:**
- **Tujuan:** Pembaca memeriksa hipotesis peta pada ideal.
- **Poin bahasan:** • Preimage nonkosong; • Citra ideal; • Syarat surjektif
- **Definisi & notasi:** f:S→T homomorfisme; I ideal S, J ideal T.
- **Rumus & prosedur:** f⁻¹(J) menyerap bila nonkosong; jika f onto, untuk t=f(s) dan y=f(i) peroleh ty=f(si)∈f(I), juga sisi kanan.
- **Contoh & latihan:** Inklusi2N0→N0 tidak membawa ideal seluruh sumber menjadi ideal target; latihan n↦n mod3 menarik balik ideal seluruh target.
- **Batas & asumsi:** Preimage J bisa kosong jika f tidak onto; tidak disebut ideal dengan konvensi nonkosong.
- **Keterkaitan:** Alat: B28-06A, B28-06C, B28-11A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-06A; B28-06C; B28-11A

</details>

</details>

<details>
<summary><strong>Bab 12: Konstruksi bebas melalui produk hingga terurut</strong></summary>

**Catatan:** Produk hingga diperlakukan sebagai tuple aljabar, dengan evaluasi unik ke sembarang monoid; tidak membuka teori bahasa formal.

<details>
<summary><strong>A. Monoid bebas dari tuple generator</strong></summary>

**Catatan:** Konstruksi konkret menjadi domain universal property. ID B28-12A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca membangun A* sebagai objek aljabar.
- **Poin bahasan:** • Tuple hingga; • Konkatenasi tuple; • Tuple kosong ε
- **Definisi & notasi:** A* semua tuple hingga elemen A termasukε; perkalian konkatenasi, bukan union himpunan.
- **Rumus & prosedur:** Tunjukkan (uv)w=u(vw) dari urutan entri dan εu=u=uε; definisikan ι(a) tuple panjang1.
- **Contoh & latihan:** Untuk A={a,b}, (a,b)(b)=(a,b,b); latihan tunjuk (a,b)≠(b,a).
- **Batas & asumsi:** Notasi A* di sini konstruksi monoid, bukan pembahasan bahasa.
- **Keterkaitan:** Alat: B28-01B, B28-03B, B28-07E; Pemakai: B28-12B, B28-12C, B28-12E, B28-13A; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-03B; B28-07E

</details>

<details>
<summary><strong>B. Panjang dan pembatalan tuple</strong></summary>

**Catatan:** Menghubungkan contoh bebas dengan counterexample cancellative. ID B28-12B; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan invariant panjang dan cancellation.
- **Poin bahasan:** • Fungsi panjang; • Penjumlahan panjang; • Penghapusan prefix
- **Definisi & notasi:** ℓ:A*→N0 dengan ℓ(ε)=0 dan ℓ(uv)=ℓ(u)+ℓ(v).
- **Rumus & prosedur:** Equality tuple berarti equality entri berurutan; dari uv=uw hapus ℓ(u) entri awal, dual untuk suffix.
- **Contoh & latihan:** ab·ba=ab·x memaksa x=ba; latihan tunjuk a tidak unit bila A memuat a karena panjang positif.
- **Batas & asumsi:** Cancellation tidak memberi invers; A=∅ menghasilkan monoid satu elemen.
- **Keterkaitan:** Alat: B28-12A, B28-04A, B28-06E; Pemakai: B28-13E; Orientasi: tidak dinyatakan; Catatan: B28-12A; B28-04A; B28-06E

</details>

<details>
<summary><strong>C. Evaluasi tuple ke monoid</strong></summary>

**Catatan:** Eksistensi peta universal dibuktikan secara konstruktif. ID B28-12C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membangun peta dari penetapan generator.
- **Poin bahasan:** • Penetapan α:A→M; • Produk nilai berurutan; • Nilai ε
- **Definisi & notasi:** Eα(a₁…aₙ)=α(a₁)…α(aₙ), Eα(ε)=1M.
- **Rumus & prosedur:** Induksi panjang tuple kedua menunjukkan Eα(uv)=Eα(u)Eα(v); base kosong memakai1.
- **Contoh & latihan:** α(a)=1,α(b)=2 pada N0 aditif memberi Eα(abba)=6; latihan target transformasi dua titik.
- **Batas & asumsi:** Urutan nilai dipertahankan jika M nonkomutatif.
- **Keterkaitan:** Alat: B28-12A, B28-03A, B28-06B; Pemakai: B28-12D; Orientasi: tidak dinyatakan; Catatan: B28-12A; B28-03A; B28-06B

</details>

<details>
<summary><strong>D. Keunikan evaluasi dan universal property</strong></summary>

**Catatan:** Diagram dan data yang dipertahankan dinyatakan eksplisit. ID B28-12D; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan bijeksi penetapan generator dan homomorfisme.
- **Poin bahasan:** • Syarat Eα∘ι=α; • Induksi tuple; • Keunikan dengan generator tetap; • Dua komposisi invers
- **Definisi & notasi:** Restriksi Hommon(A*,M)→Map(A,M), f↦f∘ι.
- **Rumus & prosedur:** Homomorfisme mana pun harus mengirimε ke1 dan tuple ke produk nilai generator; jadi Eα unik; kedua komposisi restriksi/evaluasi identitas.
- **Contoh & latihan:** α(a)=u memberi aⁿ↦uⁿ; latihan bandingkan dua peta yang sepakat pada a,b.
- **Batas & asumsi:** Unik relatif α, bukan berarti hanya ada satu homomorfisme menuju M.
- **Keterkaitan:** Alat: B28-12C, B28-06D, B28-05C; Pemakai: B28-12E, B28-13B, B28-18E; Orientasi: tidak dinyatakan; Catatan: B28-12C; B28-06D; B28-05C

</details>

<details>
<summary><strong>E. Semigrup bebas dan kasus generator kosong</strong></summary>

**Catatan:** Konvensi lokal dinyatakan saat berbeda dari library formal. ID B28-12E; peran uji.

**Brief:**
- **Tujuan:** Pembaca membangun A+ tanpa memakai produk kosong.
- **Poin bahasan:** • Tuple nonkosong; • Penetapan ke semigrup; • Perbedaan A*
- **Definisi & notasi:** Untuk A≠∅, A+=A*\{ε} dengan konkatenasi.
- **Rumus & prosedur:** Ketertutupan karena panjang positif; evaluasi produk nonkosong ke S asosiatif memberi homomorfisme unik dengan induksi panjang≥1.
- **Contoh & latihan:** Untuk satu generator a, A+≅(N≥1,+), A*≅(N0,+); latihan jelaskan mengapa A=∅ dikecualikan dari A+.
- **Batas & asumsi:** Semigrup buku ini nonkosong; sumber formal bisa mengizinkan carrier kosong, tidak diadopsi.
- **Keterkaitan:** Alat: B28-12A, B28-12D, B28-03D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-12A; B28-12D; B28-03D

</details>

</details>

<details>
<summary><strong>Bab 13: Presentasi monoid dan relasi</strong></summary>

**Catatan:** Presentasi didefinisikan sebagai quotient monoid bebas oleh kongruensi terbangkit; normal form hanya dibuktikan untuk contoh yang benar-benar ditangani.

<details>
<summary><strong>A. Pasangan relasi pada monoid bebas</strong></summary>

**Catatan:** Presentasi menyebut jenis monoid agar produk kosong tidak hilang. ID B28-13A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca mendefinisikan monoid yang dipresentasikan.
- **Poin bahasan:** • Generator A; • Pasangan R; • Quotient A*/Cg(R)
- **Definisi & notasi:** ⟨A∣R⟩mon:=A*/Cg(R), relasi berupa pasangan tuple.
- **Rumus & prosedur:** Bangun A*, tentukan pasangan, ambil kongruensi terkecil, baru quotient; proyeksi mengirim pasangan R ke nilai sama.
- **Contoh & latihan:** ⟨a∣a²=a⟩ memiliki relasi idempotensi; latihan tulis pasangan tuple yang dimaksud.
- **Batas & asumsi:** Simbol ∣ memisahkan data, bukan operasi pembagian; generator belum tentu injektif ke quotient.
- **Keterkaitan:** Alat: B28-12A, B28-10B, B28-09A; Pemakai: B28-13B; Orientasi: tidak dinyatakan; Catatan: B28-12A; B28-10B; B28-09A

</details>

<details>
<summary><strong>B. Peta dari presentasi melalui solusi relasi</strong></summary>

**Catatan:** Menggabungkan dua universal property dengan domain yang cocok. ID B28-13B; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan universal property presentasi.
- **Poin bahasan:** • Penetapan generator; • Pemenuhan R; • Turun melalui Cg(R)
- **Definisi & notasi:** α:A→M memenuhi R bila Eα(u)=Eα(v) untuk setiap (u,v)∈R.
- **Rumus & prosedur:** R⊆kerrel Eα mengakibatkan Cg(R)⊆kerrel Eα, jadi Eα turun; uniqueness memakai proyeksi onto dan keunikan evaluasi.
- **Contoh & latihan:** Untuk a²=a, peta ke {0,1} ditentukan oleh idempoten pilihan α(a); latihan apakah α(a)=2 dalam N0 aditif memenuhi.
- **Batas & asumsi:** Harus memenuhi semua relasi; tidak cukup satu pasangan representatif bila R lebih besar.
- **Keterkaitan:** Alat: B28-13A, B28-12D, B28-10B, B28-09C; Pemakai: B28-13C, B28-13D, B28-13E, B28-13F, B28-18B; Orientasi: tidak dinyatakan; Catatan: B28-13A; B28-12D; B28-10B; B28-09C

</details>

<details>
<summary><strong>C. Dua normal form untuk a²=a</strong></summary>

**Catatan:** Bukti kedua arah mencegah klaim normal form tanpa pemisahan. ID B28-13C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan presentasi idempoten satu generator berukuran dua.
- **Poin bahasan:** • Reduksi pangkat positif; • Pemisahan ε dan a; • Model saksi
- **Definisi & notasi:** Dalam ⟨a∣a²=a⟩mon, kandidat kelasε dan a.
- **Rumus & prosedur:** Semua aⁿ,n≥1 setara a lewat relasi dalam konteks; model {1,e},e²=e,e≠1 memisahkanε dari a melalui peta evaluasi.
- **Contoh & latihan:** Tabel hasil:1 netral,e menyerap; latihan ulang relasi a²=1 dan bandingkan hasil.
- **Batas & asumsi:** Reduksi hanya membuktikan paling banyak dua kelas; model saksi membuktikan paling sedikit dua.
- **Keterkaitan:** Alat: B28-13B, B28-10D, B28-02B; Pemakai: B28-13D, B28-18B; Orientasi: tidak dinyatakan; Catatan: B28-13B; B28-10D; B28-02B

</details>

<details>
<summary><strong>D. Presentasi a³=a dan praperiode</strong></summary>

**Catatan:** Membedakan identitas global dan identitas siklus ekor. ID B28-13D; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan tiga kelas normal pada contoh berulang.
- **Poin bahasan:** • Reduksi n↦n−2; • Eksponen nol; • Model tiga elemen
- **Definisi & notasi:** Presentasi ⟨a∣a³=a⟩mon; kelasε,a,a².
- **Rumus & prosedur:** Kurangi n≥3 dua per langkah; model operasi pada{0,1,2} dengan 0 netral dan positif direduksi ke1 jika ganjil,2 jika genap memisahkan ketiganya.
- **Contoh & latihan:** a⁴=a²,a⁵=a; latihan buat tabel dan buktikan asosiatif via reduksi penjumlahan eksponen.
- **Batas & asumsi:** Relasi ini tidak menyatakan a²=1; model mempunyai a²≠1.
- **Keterkaitan:** Alat: B28-13B, B28-03E, B28-13C; Pemakai: B28-15B; Orientasi: B28-15B; Catatan: B28-13B; B28-03E; B28-13C; B28-15B

</details>

<details>
<summary><strong>E. Dua generator komutatif bebas</strong></summary>

**Catatan:** Terminasi dan keunikan diberi alasan berbeda. ID B28-13E; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan normal form aᵐbⁿ untuk ab=ba.
- **Poin bahasan:** • Pertukaran adjacent; • Penurunan jumlah inversi; • Jumlah masing-masing generator; • Model N0²
- **Definisi & notasi:** Presentasi ⟨a,b∣ab=ba⟩mon, m,n≥0.
- **Rumus & prosedur:** Geser setiap b yang mendahului a untuk menurunkan jumlah inversi hingga normal form; peta a↦(1,0),b↦(0,1) memisahkan pasangan eksponen.
- **Contoh & latihan:** abba~aabb dengan eksponen(2,2); latihan abaab dan citranya(3,2).
- **Batas & asumsi:** Hanya dua generator dan satu relasi komutasi; bukan theorem normal form semua presentasi.
- **Keterkaitan:** Alat: B28-13B, B28-12B, B28-07A; Pemakai: B28-13F; Orientasi: tidak dinyatakan; Catatan: B28-13B; B28-12B; B28-07A

</details>

<details>
<summary><strong>F. Sertifikat kesamaan dan batas metode</strong></summary>

**Catatan:** Batas komputasi adalah bagian matematis, bukan panduan implementasi bahasa. ID B28-13F; peran uji.

**Brief:**
- **Tujuan:** Pembaca membedakan derivasi positif dari klaim ketaksamaan tanpa bukti.
- **Poin bahasan:** • Rantai relasi; • Model pemisah; • Ketiadaan algoritme umum
- **Definisi & notasi:** Sertifikat equality ialah rantai penggantian kontekstual; model pemisah homomorfisme dengan nilai berbeda.
- **Rumus & prosedur:** Untuk equality tampilkan rantai; untuk inequality cari model yang memenuhi R dan memisahkan kandidat; kegagalan menemukan rantai bukan bukti.
- **Contoh & latihan:** Pada ⟨a,b∣ab=ba⟩, aba~aab tetapi aab≁abb melalui hitungan generator; latihan tulis kedua sertifikat.
- **Batas & asumsi:** Tidak mengklaim setiap presentasi mempunyai prosedur normal form yang berhenti.
- **Keterkaitan:** Alat: B28-13E, B28-10D, B28-13B; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-13E; B28-10D; B28-13B

</details>

</details>

<details>
<summary><strong>Bab 14: Monoid transformasi dan representasi reguler</strong></summary>

**Catatan:** Semua fungsi pada himpunan membentuk monoid; representasi reguler membenamkan monoid dan unitisasi menangani semigrup tanpa identitas.

<details>
<summary><strong>A. Komposisi semua transformasi</strong></summary>

**Catatan:** Konvensi arah harus dipakai seluruh bab. ID B28-14A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca menentukan monoid T(X) dengan urutan komposisi tegas.
- **Poin bahasan:** • Semua fungsi X→X; • Komposisi fg=f∘g; • Identitas idX
- **Definisi & notasi:** T(X) fungsi total dari X ke X, dengan (fg)(x)=f(g(x)).
- **Rumus & prosedur:** Asosiativitas dievaluasi di tiap x; idX netral; untuk X hingga berukuran n ada nⁿ transformasi.
- **Contoh & latihan:** Pada X={0,1}, swap s=(1,0),konstan c₀=(0,0); sc₀=c₁ tetapi c₀s=c₀; latihan daftar empat fungsi.
- **Batas & asumsi:** Bukan hanya permutasi; X nonkosong pada contoh, tidak perlu teori aksi grup.
- **Keterkaitan:** Alat: B28-01B, B28-02A, B28-03F; Pemakai: B28-14B, B28-14C; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-02A; B28-03F

</details>

<details>
<summary><strong>B. Unit dan konstanta dalam T(X)</strong></summary>

**Catatan:** Kasus ekstrem ukuran satu dipisahkan. ID B28-14B; peran inti.

**Brief:**
- **Tujuan:** Pembaca mengidentifikasi fungsi invertibel dan ideal konstanta.
- **Poin bahasan:** • Bijektivitas fungsi; • Invers fungsi; • Perkalian konstanta
- **Definisi & notasi:** cₓ fungsi konstan x, unit T(X) tepat bijeksi X→X.
- **Rumus & prosedur:** Invers dua sisi fungsi memaksa injektif/surjektif dan sebaliknya; cₓcᵧ=cₓ, sehingga konstanta left-zero dan ideal dua sisi bila X≠∅.
- **Contoh & latihan:** Pada dua titik, id dan swap unit, dua konstanta bukan unit; latihan left/right product dengan c₀.
- **Batas & asumsi:** X satu elemen membuat konstanta juga identitas; jangan menyatakan semua konstanta nonunit tanpa syarat.
- **Keterkaitan:** Alat: B28-14A, B28-04D, B28-11A; Pemakai: B28-18B; Orientasi: tidak dinyatakan; Catatan: B28-14A; B28-04D; B28-11A

</details>

<details>
<summary><strong>C. Translasi kiri sebagai representasi reguler</strong></summary>

**Catatan:** Ini analog lokal Cayley, bukan pengulangan teorema grup. ID B28-14C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan monoid membenam ke T(M).
- **Poin bahasan:** • Peta Lₐ(x)=ax; • Rumus LₐLᵦ=Lₐᵦ; • Pemisahan di1
- **Definisi & notasi:** λ:M→T(M), a↦Lₐ, untuk monoid M.
- **Rumus & prosedur:** Evaluasi (LₐLᵦ)(x)=a(bx)=(ab)x; L₁=id dan bila Lₐ=Lᵦ evaluasi pada1 memberi a=b.
- **Contoh & latihan:** Pada monoid terpotong min(3,x+y), L₁=(1,2,3,3); latihan hitung L₂ dan L₁².
- **Batas & asumsi:** Injektivitas memakai1; jangan mengklaim λ:S→T(S) selalu faithful tanpa satu.
- **Keterkaitan:** Alat: B28-14A, B28-02A, B28-06F; Pemakai: B28-14D; Orientasi: tidak dinyatakan; Catatan: B28-14A; B28-02A; B28-06F

</details>

<details>
<summary><strong>D. Pembenaman semigrup melalui S¹</strong></summary>

**Catatan:** Counterexample menjelaskan mengapa pembesaran himpunan perlu. ID B28-14D; peran inti.

**Brief:**
- **Tujuan:** Pembaca memperbaiki representasi reguler tanpa identitas.
- **Poin bahasan:** • Domain S¹; • Peta a↦Lₐ; • Evaluasi di satu tambahan
- **Definisi & notasi:** λ:S→T(S¹) dengan Lₐ(x)=ax menggunakan perkalian S¹.
- **Rumus & prosedur:** Asosiativitas memastikan homomorfisme; Lₐ(1)=a memisahkan a, sehingga injektif walau S semula tanpa1.
- **Contoh & latihan:** Right-zero dua elemen memiliki Lₐ=id pada S untuk semua a, tetapi nilai Lₐ(1)=a membedakannya pada S¹; latihan tulis tiga nilai.
- **Batas & asumsi:** Unitisasi target argument adalah S¹, bukan menambahkan invers ke S.
- **Keterkaitan:** Alat: B28-14C, B28-02E, B28-01B; Pemakai: B28-14E, B28-18E; Orientasi: tidak dinyatakan; Catatan: B28-14C; B28-02E; B28-01B

</details>

<details>
<summary><strong>E. Kernel dan image contoh transformasi</strong></summary>

**Catatan:** Menguji seluruh diagram faktorisasi pada kegagalan representasi naif. ID B28-14E; peran uji.

**Brief:**
- **Tujuan:** Pembaca memfaktorkan representasi tidak faithful lewat kernel.
- **Poin bahasan:** • Translasi pada right-zero; • Kernel universal; • Citra singleton
- **Definisi & notasi:** S={a,b} right-zero, xy=y; λ₀:S→T(S), x↦Lₓ.
- **Rumus & prosedur:** Setiap Lₓ=idS, sehingga kerrel λ₀=∇ dan citra{idS}; isomorfisme pertama memberi S/∇≅{idS}.
- **Contoh & latihan:** Latihan bandingkan λ₀ dengan pembenaman S→T(S¹) dan tunjuk lokasi evaluasi baru.
- **Batas & asumsi:** Contoh peta semigrup, bukan peta monoid dari S yang tidak beridentitas.
- **Keterkaitan:** Alat: B28-14D, B28-09D, B28-08D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-14D; B28-09D; B28-08D

</details>

</details>

<details>
<summary><strong>Bab 15: Semigrup hingga dan ekor pangkat</strong></summary>

**Catatan:** Pigeonhole menghasilkan pengulangan, lalu indeks dan periode menjelaskan ekor siklik serta keberadaan idempoten.

<details>
<summary><strong>A. Pengulangan pangkat dari finiteness</strong></summary>

**Catatan:** Keberadaan pengulangan dipisahkan dari normalisasi kanonik. ID B28-15A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca membuktikan setiap elemen semigrup hingga akhirnya periodik.
- **Poin bahasan:** • Banyaknya elemen; • Dua pangkat sama; • Propagasi kesamaan
- **Definisi & notasi:** Untuk ∣S∣=N, antara a¹,…,aᴺ⁺¹ ada aⁱ=aʲ dengan i&lt;j.
- **Rumus & prosedur:** Terapkan pigeonhole pada N+1 nilai; gunakan B28-03E untuk aⁿ⁺ᵖ=aⁿ bagi n≥i,p=j−i.
- **Contoh & latihan:** Pada min(3,x+y), pangkat1 ialah1,2,3,3,…; latihan pangkat2.
- **Batas & asumsi:** Pigeonhole memberi satu periode sah, belum periode minimal.
- **Keterkaitan:** Alat: B28-03E, B28-01C; Pemakai: B28-15B; Orientasi: tidak dinyatakan; Catatan: B28-03E; B28-01C

</details>

<details>
<summary><strong>B. Indeks dan periode minimal</strong></summary>

**Catatan:** Normal form ekor akan dipakai untuk idempoten. ID B28-15B; peran inti.

**Brief:**
- **Tujuan:** Pembaca menjelaskan bentuk kanonik semigrup monogenik hingga.
- **Poin bahasan:** • Indeks m; • Periode r; • Pemisahan praperiode; • Kriteria kesamaan pangkat
- **Definisi & notasi:** m terkecil dengan aᵐ berulang kemudian; r terkecil positif dengan aᵐ⁺ʳ=aᵐ.
- **Rumus & prosedur:** Misalkan m≤i&lt;j&lt;m+r dan d=j−i. Dari aⁱ=aʲ teruskan dengan t=m+kr−i≥0 untuk k besar; periodisitas r memberi aᵐ=aᵐ⁺ᵈ, bertentangan minimalitas r. Sebelum m tidak ada pengulangan; reduksi n≥m ke m+((n−m) mod r), sehingga kesamaan ekor tepat kesamaan residu.
- **Contoh & latihan:** Pada ⟨a∣a³=a⟩, m=1,r=2 untuk pangkat positif; latihan monoid terpotong a=1 memberi m=3,r=1.
- **Batas & asumsi:** m untuk pangkat positif, tidak memasukkan a⁰; pembuktian minimalitas harus lengkap, bukan hanya daftar.
- **Keterkaitan:** Alat: B28-15A, B28-13D, B28-03A; Pemakai: B28-15C, B28-15D, B28-15E; Orientasi: tidak dinyatakan; Catatan: B28-15A; B28-13D; B28-03A

</details>

<details>
<summary><strong>C. Idempoten dari kelipatan periode</strong></summary>

**Catatan:** Formula k eksplisit menghindari slogan pangkat cukup besar. ID B28-15C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan adanya pangkat idempoten.
- **Poin bahasan:** • Pilih k≥m; • Syarat r membagi k; • Kesamaan a²ᵏ=aᵏ
- **Definisi & notasi:** Ambil k kelipatan r dengan k≥m, e=aᵏ.
- **Rumus & prosedur:** Karena k,2k dalam ekor dan kongruen modulo r, e²=a²ᵏ=aᵏ=e; ini bukti existence tanpa invers.
- **Contoh & latihan:** Truncated a=1,m=3,r=1 memberi e=3; contoh a³=a memberi e=a²; latihan cek keduanya.
- **Batas & asumsi:** k bukan selalu m atau r saja; harus memenuhi kedua syarat.
- **Keterkaitan:** Alat: B28-15B, B28-03A, B28-01D; Pemakai: B28-15D, B28-16D; Orientasi: tidak dinyatakan; Catatan: B28-15B; B28-03A; B28-01D

</details>

<details>
<summary><strong>D. Keunikan idempoten dalam pangkat satu elemen</strong></summary>

**Catatan:** Kasus monoid dengan satu tambahan mencegah klaim uniqueness berlebihan. ID B28-15D; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan setiap semigrup monogenik hingga punya satu idempoten.
- **Poin bahasan:** • Larangan sebelum ekor; • Residu nol; • Identitas lokal ekor
- **Definisi & notasi:** Jika aᵗ idempoten maka a²ᵗ=aᵗ.
- **Rumus & prosedur:** Equality t&lt;2t memaksa t≥m; kriteria kesamaan ekor memberi r membagi t; semua t demikian memberi kelas residu nol yang sama.
- **Contoh & latihan:** Pada a³=a, hanya a² idempoten di pangkat positif; monoid juga memiliki1 global di luar pangkat positif; latihan jelaskan perbedaan.
- **Batas & asumsi:** Keunikan untuk ⟨a⟩sg, bukan seluruh S dan bukan selalu ⟨a⟩mon.
- **Keterkaitan:** Alat: B28-15B, B28-15C, B28-03C; Pemakai: B28-15E, B28-18A; Orientasi: tidak dinyatakan; Catatan: B28-15B; B28-15C; B28-03C

</details>

<details>
<summary><strong>E. Siklus ekor sebagai grup lokal</strong></summary>

**Catatan:** Grup lokal digunakan hanya sebagai konsekuensi pangkat, bukan teori struktur umum. ID B28-15E; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan pangkat pada ekor membentuk grup dengan identitas lokal.
- **Poin bahasan:** • Himpunan C ekor; • Residu modulo r; • Invers lokal
- **Definisi & notasi:** C={aⁿ:n≥m}; e kelas residu0 modulo r.
- **Rumus & prosedur:** Produk sesuai penjumlahan residu, setiap residu punya wakil n≥m, invers pilih residu negatif; e netral hanya pada C.
- **Contoh & latihan:** Untuk a³=a, C={a,a²} grup orde2 dengan identitas a²≠1 monoid; latihan truncated a=1 memberi singleton{3}.
- **Batas & asumsi:** Tidak menyatakan setiap elemen S unit pada identitas global.
- **Keterkaitan:** Alat: B28-15B, B28-15D, B28-04D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-15B; B28-15D; B28-04D

</details>

</details>

<details>
<summary><strong>Bab 16: Relasi Green melalui ideal utama</strong></summary>

**Catatan:** Relasi L,R,J,H mengukur ideal utama yang sama; witness kelipatan dan contoh kecil mengganti klaim klasifikasi struktur yang belum dibuktikan.

<details>
<summary><strong>A. Preorder kelipatan kiri dan kanan</strong></summary>

**Catatan:** Memberi saksi yang dapat diperiksa sebelum kelas ekuivalensi. ID B28-16A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca menurunkan preorder dari inklusi ideal utama.
- **Poin bahasan:** • S¹a⊆S¹b; • Saksi a=xb; • Refleksif transitif
- **Definisi & notasi:** a≤L b iff S¹a⊆S¹b; a≤R b iff aS¹⊆bS¹.
- **Rumus & prosedur:** Karena a∈S¹a, inklusi memberi a=xb; sebaliknya semua ya=yxb; refleksif pakai1, transitif kalikan saksi.
- **Contoh & latihan:** Pada N0 aditif, a≤L b iff a≥b secara urutan angka; latihan a=5,b=2.
- **Batas & asumsi:** Orientasi inklusi dinyatakan, jangan menukar dengan urutan angka biasa.
- **Keterkaitan:** Alat: B28-11B, B28-02E; Pemakai: B28-16B; Orientasi: tidak dinyatakan; Catatan: B28-11B; B28-02E

</details>

<details>
<summary><strong>B. Relasi L dan R serta witness dua arah</strong></summary>

**Catatan:** Orientasi left-zero diuji eksplisit agar L dan R tidak tertukar. ID B28-16B; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan L,R relasi ekuivalensi.
- **Poin bahasan:** • Equality ideal kiri; • Equality ideal kanan; • Dua saksi
- **Definisi & notasi:** a L b iff S¹a=S¹b; a R b iff aS¹=bS¹.
- **Rumus & prosedur:** Equality himpunan memberi ekuivalensi; L iff a=xb,b=ya untuk x,y∈S¹, dan dual R; tulis kedua inklusi.
- **Contoh & latihan:** Pada left-zero dua elemen, S¹a=S sehingga L universal, tetapi aS¹={a} sehingga R diagonal; latihan right-zero.
- **Batas & asumsi:** Jangan menyatakan L,R kongruensi dua sisi pada semigrup sebarang.
- **Keterkaitan:** Alat: B28-16A, B28-01B; Pemakai: B28-16C, B28-16E, B28-16F; Orientasi: tidak dinyatakan; Catatan: B28-16A; B28-01B

</details>

<details>
<summary><strong>C. Relasi J dan irisan H</strong></summary>

**Catatan:** Hanya implikasi yang dibuktikan dipakai selanjutnya. ID B28-16C; peran inti.

**Brief:**
- **Tujuan:** Pembaca mendefinisikan J,H tanpa memakai teorema struktur tambahan.
- **Poin bahasan:** • Ideal dua sisi; • Irisan L∩R; • Implikasi H ke J
- **Definisi & notasi:** a J b iff S¹aS¹=S¹bS¹; H=L∩R.
- **Rumus & prosedur:** J ekuivalensi dari equality ideal; H irisan ekuivalensi; dari L atau R, kalikan ideal di sisi lain untuk memperoleh J.
- **Contoh & latihan:** Pada left-zero dua elemen, J universal dan H diagonal; latihan right-zero memberi H diagonal juga.
- **Batas & asumsi:** Tidak mengasumsikan H-class adalah grup tanpa idempoten dan theorem tambahan.
- **Keterkaitan:** Alat: B28-16B, B28-11B, B28-10A; Pemakai: B28-16D, B28-16E, B28-16F; Orientasi: tidak dinyatakan; Catatan: B28-16B; B28-11B; B28-10A

</details>

<details>
<summary><strong>D. Relasi Green pada monoid terpotong</strong></summary>

**Catatan:** Contoh komutatif dipilih agar seluruh klaim dapat ditelusuri. ID B28-16D; peran uji.

**Brief:**
- **Tujuan:** Pembaca menghitung ideal dan kelas Green dari tabel.
- **Poin bahasan:** • Ideal utama eksplisit; • Kelas singleton; • Komutasi menyamakan L dan R
- **Definisi & notasi:** M={0,1,2,3},x*y=min(3,x+y).
- **Rumus & prosedur:** Untuk a, ideal utama kiri/kanan/dua sisi adalah{a,…,3}; semua berbeda, sehingga L=R=J=H=Δ.
- **Contoh & latihan:** Latihan hitung empat ideal dan buktikan3 idempoten penyerap tetapi0 identitas.
- **Batas & asumsi:** Keberadaan idempoten tidak memaksa kelas Green nontrivial.
- **Keterkaitan:** Alat: B28-16C, B28-15C, B28-11B; Pemakai: B28-18A; Orientasi: tidak dinyatakan; Catatan: B28-16C; B28-15C; B28-11B

</details>

<details>
<summary><strong>E. Relasi Green pada rectangular band</strong></summary>

**Catatan:** Witness koordinat menjaga istilah baris/kolom tidak ambigu. ID B28-16E; peran inti.

**Brief:**
- **Tujuan:** Pembaca menghitung L,R,H,J pada produk left-zero dan right-zero.
- **Poin bahasan:** • Produk (i,j)(k,l)=(i,l); • Kolom L; • Baris R
- **Definisi & notasi:** B=I×J dengan I,J nonkosong; ideal kiri I×{j}, kanan{i}×J.
- **Rumus & prosedur:** Gunakan seluruh pengali untuk menghasilkan tepat ideal tersebut; ideal dua sisi B, jadi J universal dan H diagonal.
- **Contoh & latihan:** Untuk I=J={0,1},(0,0) L (1,0) tetapi tidak R; latihan daftar empat kelas H.
- **Batas & asumsi:** Tidak memanggil theorem klasifikasi semua band; contoh ini eksplisit.
- **Keterkaitan:** Alat: B28-07A, B28-16B, B28-16C; Pemakai: B28-17C; Orientasi: B28-17C; Catatan: B28-07A; B28-16B; B28-16C; B28-17C

</details>

<details>
<summary><strong>F. Transfer kiri-kanan melalui semigrup lawan</strong></summary>

**Catatan:** Uji dualitas menutup bab tanpa menambah theorem Green yang tidak dibangun. ID B28-16F; peran uji.

**Brief:**
- **Tujuan:** Pembaca mengecek dualitas L dan R serta membatasi kesimpulan.
- **Poin bahasan:** • Ideal pada Sᵒᵖ; • Pertukaran L dan R; • J dan H tetap
- **Definisi & notasi:** L pada Sᵒᵖ sama dengan R pada S, dan sebaliknya.
- **Rumus & prosedur:** Terjemahkan x⋆a=ax sehingga ideal kiri lawan ialah ideal kanan asal; deduksi J,H tidak berubah sebagai relasi.
- **Contoh & latihan:** Latihan cocokkan left-zero dengan right-zero dan hasil rectangular band setelah membalik koordinat.
- **Batas & asumsi:** Tidak menyimpulkan L=R di S hanya karena keduanya saling dual.
- **Keterkaitan:** Alat: B28-07D, B28-16B, B28-16C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-07D; B28-16B; B28-16C

</details>

</details>

<details>
<summary><strong>Bab 17: Band, semilattice, dan urutan intrinsik</strong></summary>

**Catatan:** Band yang komutatif menghasilkan meet dari perkalian; contoh nonkomutatif menunjukkan mengapa komutativitas diperlukan.

<details>
<summary><strong>A. Band komutatif sebagai semilattice</strong></summary>

**Catatan:** Membatasi overlap dengan buku kisi lewat fokus perkalian. ID B28-17A; peran fondasi.

**Brief:**
- **Tujuan:** Pembaca membedakan band dari semilattice perkalian.
- **Poin bahasan:** • Semua elemen idempoten; • Komutasi wajib; • Perkalian meet
- **Definisi & notasi:** Band semigrup dengan x²=x; semilattice perkalian band komutatif.
- **Rumus & prosedur:** Uji tiga hukum asosiatif, idempoten, komutatif secara terpisah; beri model irisan subset.
- **Contoh & latihan:** P(X) dengan ∩ adalah semilattice; left-zero dua elemen band bukan semilattice; latihan ∪ pada P({1,2}).
- **Batas & asumsi:** Tidak mengklaim semua band komutatif atau semua semilattice memiliki identitas.
- **Keterkaitan:** Alat: B28-01D, B28-01B; Pemakai: B28-17B, B28-17C, B28-17E; Orientasi: tidak dinyatakan; Catatan: B28-01D; B28-01B; Buku33 sebagai pemilik teori urutan lanjut

</details>

<details>
<summary><strong>B. Urutan x≤y iff xy=x</strong></summary>

**Catatan:** Semua aksioma urutan diturunkan, bukan dipinjam dari Buku33. ID B28-17B; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan urutan parsial dan meet dari perkalian.
- **Poin bahasan:** • Refleksif idempoten; • Antisimetri komutatif; • Transitivitas relasi; • Greatest lower bound
- **Definisi & notasi:** Pada semilattice, definisikan x≤y iff xy=x.
- **Rumus & prosedur:** Refleksif x²=x; dua arah memberi x=xy=yx=y; transitif xz=(xy)z=x(yz)=xy=x; xy lower bound, dan t≤x,y⇒t(xy)=(tx)y=ty=t.
- **Contoh & latihan:** Pada P({1,2}) dengan∩, urutan ialah inklusi; latihan dengan∪ menghasilkan inklusi terbalik.
- **Batas & asumsi:** Antisimetri memakai komutativitas; contoh left-zero membuat xy=x untuk semua x,y.
- **Keterkaitan:** Alat: B28-17A, B28-01D; Pemakai: B28-17D, B28-18E; Orientasi: tidak dinyatakan; Catatan: B28-17A; B28-01D

</details>

<details>
<summary><strong>C. Rectangular band sebagai counterexample terstruktur</strong></summary>

**Catatan:** Peran subbab adalah hukum band, berbeda dari ideal Green Bab16. ID B28-17C; peran inti.

**Brief:**
- **Tujuan:** Pembaca membuktikan band dapat jauh dari komutatif.
- **Poin bahasan:** • Asosiativitas koordinat; • Idempotensi pasangan; • Identitas xyx=x
- **Definisi & notasi:** Pada I×J, (i,j)(k,l)=(i,l).
- **Rumus & prosedur:** Kedua pengelompokan triple bernilai(i,n); setiap(i,j)²=(i,j), dan xyx=x; komutasi gagal jika koordinat memberi hasil berbeda.
- **Contoh & latihan:** Dengan dua baris dan dua kolom,(0,0)(1,1)=(0,1)≠(1,0); latihan tunjuk tidak ada identitas bila keduanya&gt;1.
- **Batas & asumsi:** Ini satu keluarga contoh, bukan klasifikasi seluruh band.
- **Keterkaitan:** Alat: B28-07A, B28-16E, B28-17A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-07A; B28-16E; B28-17A

</details>

<details>
<summary><strong>D. Homomorfisme semilattice menjaga meet</strong></summary>

**Catatan:** Counterexample finite menjaga arah implikasi. ID B28-17D; peran inti.

**Brief:**
- **Tujuan:** Pembaca menghubungkan peta perkalian dengan urutan.
- **Poin bahasan:** • Pelestarian meet; • Monotonisitas peta; • Monoton belum cukup
- **Definisi & notasi:** f:E→F homomorfisme semilattice berarti f(xy)=f(x)f(y).
- **Rumus & prosedur:** Dari xy=x peroleh f(x)f(y)=f(x), jadi monoton; untuk converse berikan counterexample monoton yang tidak menjaga meet.
- **Contoh & latihan:** Pada P({1,2}) ke{0,1} dengan meet min, f(∅)=0 dan f(A)=1 bila A≠∅ monoton tetapi f({1}∩{2})=0≠1.
- **Batas & asumsi:** Monoton saja bukan homomorfisme; tidak membahas semua adjungsi poset.
- **Keterkaitan:** Alat: B28-17B, B28-06A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-17B; B28-06A

</details>

<details>
<summary><strong>E. Quotient band dan semilattice</strong></summary>

**Catatan:** Menggunakan quotient pada keluarga band, bukan menyalin bukti umum Bab9. ID B28-17E; peran uji.

**Brief:**
- **Tujuan:** Pembaca membuktikan hukum idempoten dan komutatif diwarisi quotient.
- **Poin bahasan:** • Identitas polinomial; • Perhitungan kelas; • Contoh quotient
- **Definisi & notasi:** ρ kongruensi pada band E; quotient tetap band, dan semilattice tetap semilattice.
- **Rumus & prosedur:** [x]²=[x²]=[x]; jika xy=yx maka[x][y]=[y][x]; converse tidak dipaksakan pada sumber.
- **Contoh & latihan:** Pada P({1,2}), AρB iff status1∈A sama, quotient dua kelas dengan meet; latihan cek kompatibilitas dan tabel.
- **Batas & asumsi:** Kongruensi tetap harus kompatibel; arbitrary partisi semilattice tidak otomatis sah.
- **Keterkaitan:** Alat: B28-09A, B28-09E, B28-17A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-09A; B28-09E; B28-17A

</details>

</details>

<details>
<summary><strong>Bab 18: Sintesis struktur satu operasi</strong></summary>

**Catatan:** Evaluasi akhir meminta sertifikat aksioma, peta, quotient dan batas theorem pada kasus lengkap; tidak membuka automata atau wilayah buku lain.

<details>
<summary><strong>A. Dossier monoid penjumlahan terpotong</strong></summary>

**Catatan:** Dossier lintas bab menuntut argumen, bukan mengulang tabel saja. ID B28-18A; peran uji.

**Brief:**
- **Tujuan:** Pembaca menggabungkan struktur, ideal, dan kelas Green pada satu model.
- **Poin bahasan:** • Asosiativitas min; • Unit dan idempoten; • Quotient ideal; • Perbedaan dengan modulo k
- **Definisi & notasi:** Mk={0,…,k},x*y=min(k,x+y), k≥1.
- **Rumus & prosedur:** Buktikan (x*y)*z=min(k,x+y+z); identitas0, unit hanya0, idempoten0,k; ideal utama a={a,…,k}.
- **Contoh & latihan:** Ambil k=3, I={2,3}; latihan buat quotient Rees dan peta q serta periksa kernel relasinya.
- **Batas & asumsi:** Formula untuk k≥1; k=0 terpisah trivial; bukan aritmetika modulo k.
- **Keterkaitan:** Alat: B28-11D, B28-16D, B28-04D, B28-15D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-11D; B28-16D; B28-04D; B28-15D

</details>

<details>
<summary><strong>B. Dossier presentasi ke transformasi</strong></summary>

**Catatan:** Memeriksa rangkaian universal property dalam satu diagram. ID B28-18B; peran uji.

**Brief:**
- **Tujuan:** Pembaca memverifikasi peta dari presentasi idempoten ke monoid fungsi.
- **Poin bahasan:** • Generator sebagai konstanta; • Pemenuhan relasi; • Citra dan kernel
- **Definisi & notasi:** P=⟨a∣a²=a⟩, X={0,1}, α(a)=c₀.
- **Rumus & prosedur:** c₀²=c₀ memberi peta P→T(X); dua kelas1,a dipetakan id,c₀ yang berbeda, sehingga injektif dan citra{id,c₀}.
- **Contoh & latihan:** Latihan pilihα(a)=id lalu hitung kernel universal; jelaskan perubahan citra.
- **Batas & asumsi:** Tidak mengklaim peta onto seluruh T(X); peta unital wajib1↦id.
- **Keterkaitan:** Alat: B28-13B, B28-13C, B28-14B, B28-09D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-13B; B28-13C; B28-14B; B28-09D

</details>

<details>
<summary><strong>C. Counterexample untuk penghapusan hipotesis</strong></summary>

**Catatan:** Audit hipotesis adalah capaian tersendiri, bukan daftar kesalahan generik. ID B28-18C; peran uji.

**Brief:**
- **Tujuan:** Pembaca menunjukkan syarat mana yang gagal pada tiga klaim terlalu kuat.
- **Poin bahasan:** • Cancellative tak hingga; • Identitas sepihak; • Partisi nonkongruensi
- **Definisi & notasi:** Counterexample membantah implikasi dengan premis benar dan konklusi salah.
- **Rumus & prosedur:** Untuk tiap klaim, tulis premis, verifikasi, lalu saksi kegagalan; jangan memakai satu contoh yang premisnya juga gagal.
- **Contoh & latihan:** N0 menolak cancellative⇒grup; left-zero menolak identitas kanan⇒monoid; partisi truncated menolak ekuivalensi⇒kongruensi.
- **Batas & asumsi:** Tidak menyebut ketiganya kesalahan theorem yang telah dibatasi benar.
- **Keterkaitan:** Alat: B28-04B, B28-02A, B28-08C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-04B; B28-02A; B28-08C

</details>

<details>
<summary><strong>D. Uji diagram quotient dua tahap</strong></summary>

**Catatan:** Formula eksplisit menguji orientasi containment kongruensi. ID B28-18D; peran uji.

**Brief:**
- **Tujuan:** Pembaca membuktikan quotient bertahap pada contoh aritmetika.
- **Poin bahasan:** • Mod6 lalu mod3; • Peta kelas ke kelas; • Kernel target
- **Definisi & notasi:** q6:N0→Z/6Z, h:[n]6↦[n]3, ρ3 memuatρ6.
- **Rumus & prosedur:** Bebas wakil karena6 membagi selisih mengakibatkan3 membagi selisih; h onto, kernel pasangan kelas dengan residu mod3 sama, quotient oleh kernel≅Z/3Z.
- **Contoh & latihan:** Hitung h([5]6)=[2]3; latihan tunjuk peta balik [n]3↦[n]6 tidak bebas wakil memakai0 dan3.
- **Batas & asumsi:** Grup aditif residue dipakai hanya sebagai monoid contoh, bukan mengulang teorema grup.
- **Keterkaitan:** Alat: B28-10E, B28-09D, B28-08F; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-10E; B28-09D; B28-08F

</details>

<details>
<summary><strong>E. Peta batas cakupan dan kesiapan lanjut</strong></summary>

**Catatan:** Penutup mengunci kepemilikan topik, bukan janji theorem lanjutan. ID B28-18E; peran uji.

**Brief:**
- **Tujuan:** Pembaca menentukan materi yang dapat dipakai tanpa mengambil wilayah buku lain.
- **Poin bahasan:** • Struktur tanpa invers; • Bekal multilinear berbeda; • Batas automata
- **Definisi & notasi:** Sertifikat kesiapan: definisi struktur, domain peta, kompatibilitas quotient, dan hipotesis hingga.
- **Rumus & prosedur:** Klasifikasikan tugas: perkalian tuple milik konstruksi bebas di sini, pengenalan bahasa bukan; komposisi fungsi bukan teori orbit grup; ideal semigrup bukan ideal ring.
- **Contoh & latihan:** Latihan jelaskan mengapa tensor Buku29 memerlukan bilinearitas tambahan, bukan konsekuensi monoid bebas; rujuk judul resmi Buku29 saja.
- **Batas & asumsi:** Tidak mengajarkan tensor, representasi grup, kisi umum atau implementasi automata; buku ini hanya satu operasi asosiatif.
- **Keterkaitan:** Alat: B28-12D, B28-14D, B28-17B; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-12D; B28-14D; B28-17B; Buku29–33 dan cabang Diskrit/Ilmu Komputer sebagai orientasi

</details>

</details>
