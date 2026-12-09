<h1>Semigrup dan Monoid: Struktur Satu Operasi Tanpa Invers</h1>
<h2>Daftar Bab Buku 28</h2>
<details>
<summary><h2>Bab 1: Aksioma semigrup dan contoh tanpa invers</h2></summary>
  <p><strong>Catatan:</strong> Batas: semigrup dan monoid — operasi satu tanpa invers, kongruen, dan struktur dasarnya. Grup berada di Buku 12–16; automata, bahasa formal, dan implementasinya menjadi milik Matematika Diskrit dan Ilmu Komputer. Mulai dari operasi total dan asosiatif, lalu gunakan contoh bukan grup agar keberadaan identitas tidak terselip sebagai aksioma.</p>

  <details>
  <summary><h3>A. Operasi total pada satu himpunan</h3></summary>
  <p><strong>Catatan:</strong> Mengunci domain sebelum menguji aksioma. ID B28-01A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membedakan ketertutupan dari asosiativitas.</p>

  <h4>Poin bahasan</h4>
  <p>• Domain operasi; • Nilai tunggal; • Ketertutupan hasil</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi biner μ:S×S→S, ditulis xy; S≠∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan S, periksa setiap hasil tetap di S, baru tulis persamaan (xy)z=x(yz).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengurangan pada N0 tidak tertutup: 1−2∉N0; latihan bandingkan pengurangan pada Z.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketertutupan bukan asosiativitas, dan tabel parsial bukan operasi total.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: bekal himpunan/fungsi dan induksi elementer; Pemakai: B28-01B, B28-01E; Orientasi: B28-01B; Catatan: Bekal himpunan dan fungsi Buku06; B28-01B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Asosiativitas tanpa komutativitas</h3></summary>
  <p><strong>Catatan:</strong> Contoh dua elemen memisahkan dua hukum. ID B28-01B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memeriksa hukum tiga variabel tanpa menukar urutan faktor.</p>

  <h4>Poin bahasan</h4>
  <p>• Dua pengelompokan; • Urutan faktor; • Contoh nonkomutatif</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semigrup ialah operasi total asosiatif; komutatif berarti xy=yx.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk xy=x, hitung (xy)z=x dan x(yz)=x; bedakan ini dari xy=yx.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>S={a,b} left-zero: ab=a≠b=ba; latihan uji operasi xy=y.</p>

  <h4>Batas Cakupan</h4>
  <p>Identitas dan invers tidak diasumsikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01A; Pemakai: B28-01C, B28-01D, B28-02A, B28-02C, B28-03A, B28-04A, B28-04C, B28-05C, B28-06A, B28-07A, B28-07D, B28-08E, B28-12A, B28-14A, B28-14D, B28-16B, B28-17A; Orientasi: B28-01C; Catatan: B28-01A; B28-01C; Buku12 sebagai pembanding aksioma. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Tabel perkalian dan sertifikat kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pemeriksaan hingga lengkap dari sampling. ID B28-01C; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memberikan triple yang membantah asosiativitas.</p>

  <h4>Poin bahasan</h4>
  <p>• Pembacaan tabel; • Pemeriksaan triple; • Saksi kegagalan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel hingga t(i,j) mewakili μ pada himpunan bernomor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji t(t(i,j),k)=t(i,t(j,k)) untuk seluruh triple; satu ketaksamaan cukup menolak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Z, x*y=x−y memberi (1*2)*3=−4 sedangkan 1*(2*3)=2; latihan uji tabel left-zero dua elemen.</p>

  <h4>Batas Cakupan</h4>
  <p>Sampel triple tidak membuktikan hukum untuk himpunan tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B; Pemakai: B28-05D, B28-08C, B28-15A; Orientasi: tidak dinyatakan; Catatan: B28-01B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Band idempoten paling sederhana</h3></summary>
  <p><strong>Catatan:</strong> Hasil ini kelak dibandingkan dengan semilattice. ID B28-01D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengenali idempoten yang tidak menjadi identitas.</p>

  <h4>Poin bahasan</h4>
  <p>• Hukum x²=x; • Band left-zero; • Tidak ada identitas</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Idempoten e memenuhi e²=e; band ialah semigrup seluruh elemennya idempoten.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada xy=x semua x idempoten; bila e identitas kiri maka ex=e harus x, mustahil untuk dua x berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>S={a,b}: a²=a,b²=b tetapi bukan monoid; latihan ulang untuk right-zero.</p>

  <h4>Batas Cakupan</h4>
  <p>Idempoten tidak otomatis identitas global.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B; Pemakai: B28-09E, B28-15C, B28-17A, B28-17B; Orientasi: B28-17A; Catatan: B28-01B; B28-17A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Hierarki semigrup, monoid, dan grup</h3></summary>
  <p><strong>Catatan:</strong> Batas asli buku dipakai sebagai pagar hierarki. ID B28-01E; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menempatkan contoh pada kelas terkuat yang benar.</p>

  <h4>Poin bahasan</h4>
  <p>• Penambahan aksioma; • Contoh N0; • Monoid satu elemen</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Monoid memiliki identitas dua sisi 1; grup monoid dengan invers dua sisi tiap elemen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan dari total/asosiatif, lalu identitas, baru invers; jangan memakai implikasi terbalik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(N0,+,0) monoid bukan grup karena 1+x=0 tak punya solusi; latihan klasifikasikan ({0},+).</p>

  <h4>Batas Cakupan</h4>
  <p>Grup hanya pembanding, klasifikasi grup tidak dibuka.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01A; Pemakai: B28-02A, B28-04B; Orientasi: B28-02A; Catatan: B28-01A; B28-02A; Buku12. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 2: Identitas, nol penyerap, dan penambahan satu</h2></summary>
  <p><strong>Catatan:</strong> Identitas dua sisi dibedakan dari penyerap dan identitas sepihak; penambahan simbol baru disertai universal property yang domainnya tepat.</p>

  <details>
  <summary><h3>A. Keunikan identitas dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Bukti tidak memakai pembatalan. ID B28-02A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan identitas monoid unik.</p>

  <h4>Poin bahasan</h4>
  <p>• Identitas kiri; • Identitas kanan; • Perbandingan e=f</p>

  <h4>Definisi &amp; notasi</h4>
  <p>e identitas kiri jika ex=x; f identitas kanan jika xf=x untuk semua x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika keduanya ada, ef=f dari sisi kiri dan ef=e dari sisi kanan, sehingga e=f dan menjadi identitas dua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam left-zero setiap elemen identitas kanan tetapi tidak ada identitas kiri untuk ukuran lebih dari 1; latihan dual right-zero.</p>

  <h4>Batas Cakupan</h4>
  <p>Keunikan tidak berlaku untuk identitas sepihak saja.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B, B28-01E; Pemakai: B28-02B, B28-02C, B28-03B, B28-04C, B28-05A, B28-06B, B28-07A, B28-09B, B28-14A, B28-14C, B28-18C; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-01E. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Nol penyerap bukan identitas</h3></summary>
  <p><strong>Catatan:</strong> Nol semigrup adalah sifat perkalian saja. ID B28-02B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membedakan 0S dari elemen netral.</p>

  <h4>Poin bahasan</h4>
  <p>• Penyerap dua sisi; • Identitas 1; • Kasus 0=1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nol semigrup z memenuhi zx=xz=z; simbol 0S tidak berarti nol aditif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila z,z′ menyerap, zz′=z=z′; jika pada monoid 0=1 maka x=1x=0x=0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>{0,1} dengan perkalian biasa punya dua elemen; latihan buktikan monoid 0=1 hanya satu elemen.</p>

  <h4>Batas Cakupan</h4>
  <p>Monoid trivial diizinkan; tidak mengasumsikan operasi penjumlahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-02A; Pemakai: B28-11C, B28-13C; Orientasi: B28-11C; Catatan: B28-02A; B28-11C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Unitisasi paksa dengan simbol baru</h3></summary>
  <p><strong>Catatan:</strong> Gabungan terpisah mencegah benturan nama. ID B28-02C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membangun monoid dari semigrup tanpa merusak operasi lama.</p>

  <h4>Poin bahasan</h4>
  <p>• Gabungan terpisah; • Identitas baru; • Uji asosiatif</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U(S)=S⊔{𝟙baru}; perkalian lama dipertahankan dan 𝟙baru netral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa triple seluruhnya di S memakai asosiativitas lama; bila mengandung 𝟙baru hapus faktor itu pada kedua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Unitisasi left-zero {a,b} memiliki tiga elemen; latihan tulis tabel dan bedakan a𝟙baru dari 𝟙barua.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu tambah simbol baru, bahkan bila S sudah monoid; identitas lama tidak lagi identitas seluruh U(S).</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B, B28-02A; Pemakai: B28-02D, B28-02E; Orientasi: B28-02D; Catatan: B28-01B; B28-02A; B28-02D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Perluasan peta dari unitisasi</h3></summary>
  <p><strong>Catatan:</strong> Pernyataan mendahului istilah homomorfisme formal di Bab6. ID B28-02D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan universal property U(S) untuk peta semigrup.</p>

  <h4>Poin bahasan</h4>
  <p>• Peta f:S→M; • Nilai pada satu; • Pelestarian produk; • Keunikan perluasan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M monoid; f hanya diwajibkan f(xy)=f(x)f(y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan f̃(s)=f(s),f̃(𝟙baru)=1M; cek perkalian kasus lama/baru, dan keunikan karena nilai seluruh elemen dipaksa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta konstan 0 dari monoid {0,1} ke dirinya diperluas dengan 𝟙baru↦1; latihan cek 1lama↦0.</p>

  <h4>Batas Cakupan</h4>
  <p>f tidak harus menjaga identitas lama; kodomain M monoid dan f̃ unital.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-02C; Pemakai: B28-06A; Orientasi: B28-06A, B28-06B; Catatan: B28-02C; B28-06A; B28-06B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Konvensi S¹ untuk kelipatan</h3></summary>
  <p><strong>Catatan:</strong> Dua konstruksi mirip mempunyai fungsi berbeda. ID B28-02E; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memilih konvensi identitas secara konsisten saat membentuk ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• S sudah monoid; • S tanpa identitas; • Perbedaan U(S)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S¹=S jika S sudah beridentitas, selain itu U(S); setiap a∈S juga 1a=a1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan konvensi sebelum menulis S¹a dan aS¹; bandingkan U(S) yang selalu menambah simbol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N0 aditif, S¹=S dan satu perkalian berarti 0; latihan tulis S¹a untuk left-zero dua elemen.</p>

  <h4>Batas Cakupan</h4>
  <p>S¹ bukan selalu unitisasi paksa dalam universal property B28-02D.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-02C; Pemakai: B28-10D, B28-11A, B28-11B, B28-14D, B28-16A; Orientasi: B28-11A, B28-16A; Catatan: B28-02C; B28-11A; B28-16A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 3: Pangkat dan subsemigrup monogenik</h2></summary>
  <p><strong>Catatan:</strong> Pangkat dibangun dari asosiativitas dengan eksponen positif sebelum menambahkan pangkat nol pada monoid.</p>

  <details>
  <summary><h3>A. Pangkat positif tanpa identitas</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan hukum yang nanti dipakai periodisitas. ID B28-03A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menurunkan hukum pangkat semigrup.</p>

  <h4>Poin bahasan</h4>
  <p>• Rekursi pangkat; • Penjumlahan eksponen; • Pengelompokan faktor</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a¹=a,aⁿ⁺¹=aⁿa untuk n≥1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Induksi pada n membuktikan aᵐaⁿ=aᵐ⁺ⁿ; induksi kedua memberi (aᵐ)ⁿ=aᵐⁿ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam N positif aditif, pangkat perkalian berarti n·a; latihan hitung pangkat a pada left-zero.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksponen nol belum didefinisikan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B; Pemakai: B28-03B, B28-03C, B28-03D, B28-03E, B28-03F, B28-07E, B28-12C, B28-15B, B28-15C; Orientasi: B28-03B; Catatan: B28-01B; B28-03B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Pangkat nol dan empty product</h3></summary>
  <p><strong>Catatan:</strong> Penekanan pada notasi struktur, bukan analisis limit. ID B28-03B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memperluas hukum pangkat pada monoid.</p>

  <h4>Poin bahasan</h4>
  <p>• Nilai a⁰; • Produk kosong; • Kasus n=0</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk M monoid, a⁰=1M; empty product bernilai 1M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa a⁰aⁿ=aⁿ=aⁿa⁰, lalu gabungkan dengan hukum eksponen positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam (N0,+), 3⁰ bermakna 0 dengan notasi operasi multiplikatif abstrak; latihan tulis notasi aditif 0·3.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan memakai notasi 0⁰ aritmetika tanpa menjelaskan operasi; di monoid pangkat nol selalu identitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-02A, B28-03A; Pemakai: B28-03C, B28-04D, B28-12A; Orientasi: tidak dinyatakan; Catatan: B28-02A; B28-03A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Subsemigrup yang dibangkitkan satu elemen</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan notasi akan dipertahankan pada presentasi. ID B28-03C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mendeskripsikan ⟨a⟩ melalui pangkat positif.</p>

  <h4>Poin bahasan</h4>
  <p>• Seluruh pangkat; • Ketertutupan pangkat; • Minimalitas himpunan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨a⟩sg={aⁿ:n≥1}; ⟨a⟩mon={aⁿ:n≥0} dalam monoid.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum pangkat memberi ketertutupan; setiap subsemigrup memuat a juga memuat semua aⁿ lewat induksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>a=2 pada N0 aditif: ⟨2⟩sg={2,4,…}, ⟨2⟩mon={0,2,4,…}; latihan bandingkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Generator semigrup dan monoid berbeda pada produk kosong.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-03A, B28-03B; Pemakai: B28-03D, B28-05A, B28-05C, B28-15D; Orientasi: B28-05C; Catatan: B28-03A; B28-03B; B28-05C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Evaluasi eksponen sebagai homomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Model satu generator dipakai ulang tanpa mengulang teori grup siklik. ID B28-03D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menentukan peta kanonik dari N positif dan N0.</p>

  <h4>Poin bahasan</h4>
  <p>• Peta n↦aⁿ; • Operasi penjumlahan; • Citra siklik</p>

  <h4>Definisi &amp; notasi</h4>
  <p>φa:(N≥1,+)→S, atau (N0,+)→M, diberikan oleh aⁿ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan φa(m+n)=φa(m)φa(n); citra sama dengan himpunan pangkat dan nilai 0 tepat 1M.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk e²=e, semua n≥1 dipetakan ke e; latihan cari citra pada {0,1} multiplikatif dengan a=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Ini evaluasi eksponen, bukan klaim semua semigrup siklik adalah grup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-03A, B28-03C; Pemakai: B28-06C, B28-12E; Orientasi: B28-06C; Catatan: B28-03A; B28-03C; B28-06C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Relasi pangkat yang merambat</h3></summary>
  <p><strong>Catatan:</strong> Menyebut batas eksponen mencegah penggunaan a⁰ tersembunyi. ID B28-03E; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mempropagasikan satu kesamaan pangkat ke ekor.</p>

  <h4>Poin bahasan</h4>
  <p>• Kesamaan aⁱ=aʲ; • Perkalian lanjut; • Selisih j−i</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil 1≤i kurang dari j dan p=j−i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk t≥0 buktikan aⁱ⁺ᵗ=aʲ⁺ᵗ, dengan t=0 terpisah jika semigrup tanpa satu; gunakan perkalian aᵗ untuk t≥1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada penjumlahan terpotong min(3,x+y), a=1 memberi a³=a⁴=3; latihan tentukan a⁵.</p>

  <h4>Batas Cakupan</h4>
  <p>Relasi eksponen belum tentu minimal; periode minimal baru Bab15.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-03A; Pemakai: B28-13D, B28-15A; Orientasi: B28-15A; Catatan: B28-03A; B28-15A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>F. Pangkat produk yang tidak komutatif</h3></summary>
  <p><strong>Catatan:</strong> Contoh transformasi dijelaskan dengan fungsi eksplisit sebelum teori Bab14. ID B28-03F; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menjelaskan kapan (ab)ⁿ=aⁿbⁿ dapat digunakan.</p>

  <h4>Poin bahasan</h4>
  <p>• Kasus ab=ba; • Induksi komutatif; • Saksi kegagalan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komutasi a,b berarti ab=ba, tanpa mewajibkan seluruh S komutatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ab=ba, pindahkan b melewati a dengan induksi; tanpa syarat ini jangan menukar faktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada transformasi {0,1}, a tukar titik dan b konstan 0: (ab)² konstan1 tetapi a²b² konstan0; latihan cek n=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Komposisi fg=f∘g, diterapkan dari kanan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-03A; Pemakai: B28-14A; Orientasi: B28-14A; Catatan: B28-03A; B28-14A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 4: Pembatalan, invers sepihak, dan unit</h2></summary>
  <p><strong>Catatan:</strong> Pembatalan dipisahkan dari keberadaan invers; hasil hingga dibuktikan dengan injeksi dan surjeksi, bukan dipindahkan ke kasus tak hingga.</p>

  <details>
  <summary><h3>A. Pembatalan kiri dan kanan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga orientasi dua hukum. ID B28-04A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membedakan dua hukum pembatalan.</p>

  <h4>Poin bahasan</h4>
  <p>• Peta translasi kiri; • Peta translasi kanan; • Injektivitas translasi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kiri: ax=ay⇒x=y; kanan: xa=ya⇒x=y untuk setiap a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan masing-masing hukum ke injektivitas Lₐ dan Rₐ; uji kedua sisi terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Left-zero dengan dua elemen gagal pembatalan kiri tetapi memenuhi kanan; latihan dual right-zero.</p>

  <h4>Batas Cakupan</h4>
  <p>Penamaan mengikuti faktor yang dibatalkan, bukan posisi variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B; Pemakai: B28-04B, B28-04E, B28-07C, B28-07D, B28-12B; Orientasi: B28-04B; Catatan: B28-01B; B28-04B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Monoid cancellative yang bukan grup</h3></summary>
  <p><strong>Catatan:</strong> Menutup miskonsepsi utama bekal riset. ID B28-04B; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memberikan counterexample tak hingga yang memenuhi pembatalan.</p>

  <h4>Poin bahasan</h4>
  <p>• Penambahan N0; • Tidak ada lawan; • Persamaan tanpa solusi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cancellative berarti pembatalan kiri dan kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari a+x=a+y pada N0 peroleh x=y lewat aritmetika; persamaan 1+x=0 mustahil karena x≥0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan bandingkan (Z,+) dan (N≥1,+) dari identitas dan invers.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketiadaan invers tidak membantah pembatalan; finiteness tidak tersedia.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-04A, B28-01E; Pemakai: B28-04E, B28-18C; Orientasi: tidak dinyatakan; Catatan: B28-04A; B28-01E. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Invers kiri dan kanan yang bertemu</h3></summary>
  <p><strong>Catatan:</strong> Contoh fungsi mencegah transfer diam-diam dari grup. ID B28-04C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan keunikan invers dua sisi.</p>

  <h4>Poin bahasan</h4>
  <p>• Persamaan ba=1; • Persamaan ac=1; • Kesamaan b=c</p>

  <h4>Definisi &amp; notasi</h4>
  <p>b invers kiri a, c invers kanan a dalam monoid.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung b=b(ac)=(ba)c=c; deduksi invers dua sisi tunggal bila ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada monoid fungsi N0→N0, shift s(n)=n+1 dan p(n)=max(n−1,0) memberi ps=id tetapi sp≠id; latihan nilai di0.</p>

  <h4>Batas Cakupan</h4>
  <p>Invers satu sisi sendiri tidak cukup pada monoid tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-02A, B28-01B; Pemakai: B28-04D, B28-04E; Orientasi: B28-14A; Catatan: B28-02A; B28-01B; B28-14A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Unit membentuk bagian grup dalam monoid</h3></summary>
  <p><strong>Catatan:</strong> Hukum grup muncul hanya pada subhimpunan terdefinisi. ID B28-04D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi unit dan aturan invers produk.</p>

  <h4>Poin bahasan</h4>
  <p>• Himpunan U(M); • Perkalian unit; • Invers urutan balik</p>

  <h4>Definisi &amp; notasi</h4>
  <p>U(M)={u:∃v,uv=vu=1}; v ditulis u⁻¹ hanya untuk unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1 unit; jika u,v unit maka (uv)⁻¹=v⁻¹u⁻¹ dengan dua pemeriksaan; invers unit juga unit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit (N0,+) hanya0; unit {0,1} multiplikatif hanya1; latihan unit monoid transformasi dua titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup unit pembanding lokal; bukan seluruh monoid dan bukan klasifikasi grup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-04C, B28-03B; Pemakai: B28-07C, B28-14B, B28-15E, B28-18A; Orientasi: tidak dinyatakan; Catatan: B28-04C; B28-03B; Buku12. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Monoid hingga cancellative adalah grup</h3></summary>
  <p><strong>Catatan:</strong> Semua hipotesis dicatat pada langkah pemakaiannya. ID B28-04E; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan invers ada dengan argumen hingga.</p>

  <h4>Poin bahasan</h4>
  <p>• Injeksi translasi; • Surjeksi hingga; • Penyatuan invers; • Kontras N0 tak hingga</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M monoid hingga dan cancellative kiri maupun kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lₐ,Rₐ injektif maka surjektif, pilih ax=1 dan ya=1, lalu x=y memakai B28-04C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada monoid hingga {0,1}, L₀ tidak injektif; latihan tunjuk mengapa bukti gagal di N0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim satu sisi cukup dari bukti ini, dan tidak menghapus syarat hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-04A, B28-04C, B28-04B; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-04A; B28-04C; B28-04B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 5: Substruktur dan pembangkitan</h2></summary>
  <p><strong>Catatan:</strong> Subsemigrup nonkosong dan submonoid yang memuat identitas dibedakan; generasi dijelaskan dengan produk hingga dan universal minimality.</p>

  <details>
  <summary><h3>A. Subsemigrup dan submonoid</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perpindahan konvensi substruktur. ID B28-05A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memeriksa substruktur dengan konvensi nonkosong.</p>

  <h4>Poin bahasan</h4>
  <p>• Ketertutupan produk; • Identitas warisan; • Satuan internal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T⊆S subsemigrup jika T≠∅ dan TT⊆T; submonoid M harus memuat 1M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketertutupan lalu syarat identitas ambient, bukan sekadar adanya identitas internal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>{0} pada {0,1} multiplikatif adalah semigrup dan monoid internal, bukan submonoid unital; latihan {1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah submonoid selalu unital dalam buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-02A, B28-03C; Pemakai: B28-05B, B28-06B, B28-06C, B28-11A; Orientasi: tidak dinyatakan; Catatan: B28-02A; B28-03C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Irisan dengan syarat nonkosong</h3></summary>
  <p><strong>Catatan:</strong> Pagar nonkosong dipakai pada definisi pembangkitan. ID B28-05B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menentukan kapan irisan tetap substruktur.</p>

  <h4>Poin bahasan</h4>
  <p>• Irisan keluarga; • Elemen bersama; • Submonoid ambient</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∩Tᵢ tertutup produk; nonkosong perlu dicek untuk subsemigrup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila x,y dalam semua Tᵢ maka xy juga; untuk submonoid 1M memastikan nonkosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>{0}∩{1}=∅ dalam {0,1}; latihan irisan submonoid {1} dan {0,1}.</p>

  <h4>Batas Cakupan</h4>
  <p>Subsemigrup kosong tidak dipakai sebagai struktur di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-05A; Pemakai: B28-05C; Orientasi: tidak dinyatakan; Catatan: B28-05A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Produk hingga sebagai pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Minimalitas dibuktikan dari deskripsi produk, bukan diasumsikan. ID B28-05C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membangun struktur terkecil yang memuat A.</p>

  <h4>Poin bahasan</h4>
  <p>• Produk nonkosong; • Produk kosong monoid; • Minimalitas hasil</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A≠∅, ⟨A⟩sg semua a₁…aₙ,n≥1; ⟨A⟩mon mengizinkan n=0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Asosiativitas memberi ketertutupan, dan induksi panjang menunjukkan setiap substruktur yang memuat A memuat seluruh produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>{2,3} membangkitkan {2,3,4,…} sebagai semigrup aditif dan menambah0 sebagai monoid; latihan tunjuk1 tak muncul.</p>

  <h4>Batas Cakupan</h4>
  <p>⟨∅⟩mon={1}, sedangkan ⟨∅⟩sg tidak didefinisikan dengan konvensi nonkosong.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B, B28-03C, B28-05B; Pemakai: B28-05D, B28-05E, B28-12D; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-03C; B28-05B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Closure hingga dan bukti berhenti</h3></summary>
  <p><strong>Catatan:</strong> Bukti terminasi terpisah dari satu hasil program. ID B28-05D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menghitung subsemigrup tabel hingga tanpa klaim untuk kasus tak hingga.</p>

  <h4>Poin bahasan</h4>
  <p>• Himpunan awal; • Penambahan produk; • Titik tetap</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C₀=A≠∅, Cₙ₊₁=Cₙ∪CₙCₙ pada S hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cₙ bertambah dalam S hingga sehingga stabil setelah paling banyak ukuran S kenaikan ketat; titik stabil tertutup dan minimal via induksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada min(3,x+y), A={1} memberi {1},{1,2},{1,2,3}; latihan mulai A={2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi hanya aritmetika lokal, bukan perangkat lunak semigrup eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-05C, B28-01C; Pemakai: B28-05E; Orientasi: tidak dinyatakan; Catatan: B28-05C; B28-01C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Generator berlebih dan generator perlu</h3></summary>
  <p><strong>Catatan:</strong> Hasil komputasi dibatasi pada contoh yang dinyatakan. ID B28-05E; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengevaluasi klaim himpunan generator.</p>

  <h4>Poin bahasan</h4>
  <p>• Penghapusan generator; • Saksi tidak terbangkit; • Ketaktergantian urutan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A menghasilkan T jika ⟨A⟩=T dalam jenis semigrup/monoid yang sudah dipilih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tiap penghapusan pada contoh hingga; gunakan invariant seperti paritas untuk membantah generasi tak hingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N0, {2,3,4} berlebih karena4=2+2, tetapi {2,3} tidak membangkitkan1; latihan bandingkan {1,2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim algoritme basis minimum umum atau keunikan generator.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-05C, B28-05D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-05C; B28-05D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 6: Homomorfisme dan kernel sebagai relasi</h2></summary>
  <p><strong>Catatan:</strong> Peta semigrup hanya menjaga perkalian, peta monoid juga menjaga satu; kernel berupa relasi pasangan, bukan sekadar fiber identitas.</p>

  <details>
  <summary><h3>A. Peta semigrup yang menjaga produk</h3></summary>
  <p><strong>Catatan:</strong> Contoh konstan menjaga perbedaan kategori peta. ID B28-06A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menguji syarat homomorfisme semigrup.</p>

  <h4>Poin bahasan</h4>
  <p>• Domain dan kodomain; • Persamaan f(xy); • Tidak wajib unital</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f:S→T homomorfisme semigrup bila f(xy)=f(x)f(y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis operasi sumber/target, evaluasi kedua sisi untuk x,y, lalu tentukan syarat tambahan bila monoid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta konstan0 pada {0,1} multiplikatif menjaga produk; latihan peta konstan1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak otomatis menjaga identitas walau sumber dan target monoid.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B, B28-02D; Pemakai: B28-06B, B28-06C, B28-06D, B28-06E, B28-08F, B28-11E, B28-17D; Orientasi: B28-06B; Catatan: B28-01B; B28-02D; B28-06B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Peta monoid harus menjaga satu</h3></summary>
  <p><strong>Catatan:</strong> Menghindari konvensi identitas internal yang tersembunyi. ID B28-06B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membedakan morphism monoid dari peta semigrup.</p>

  <h4>Poin bahasan</h4>
  <p>• Syarat f(1)=1; • Identitas citra; • Pembatasan kodomain</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Homomorfisme monoid unital menjaga produk dan identitas ambient.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari f(1)f(x)=f(x)f(1)=f(x), simpulkan f(1) netral pada citra, belum tentu seluruh target tanpa surjeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta konstan0 sebelumnya bukan unital ke {0,1} tetapi unital ke monoid internal {0}; latihan peta n↦2n pada N0.</p>

  <h4>Batas Cakupan</h4>
  <p>Kodomain harus disebut sebelum memutuskan sifat unital.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-06A, B28-02A, B28-05A; Pemakai: B28-06C, B28-06D, B28-06F, B28-09B, B28-12C; Orientasi: tidak dinyatakan; Catatan: B28-06A; B28-02A; B28-05A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Citra dan preimage substruktur</h3></summary>
  <p><strong>Catatan:</strong> Hipotesis nonkosong dinyatakan per jenis substruktur. ID B28-06C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan ketertutupan citra dan preimage yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>• Citra nonkosong; • Preimage mungkin kosong; • Kasus submonoid</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f(T) citra, f⁻¹(V)={s:f(s)∈V}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Citra T tertutup karena f(x)f(y)=f(xy); preimage V tertutup tetapi perlu nonkosong, sedangkan preimage submonoid oleh peta unital memuat1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta konstan0 pada N0 aditif menarik balik subsemigrup N≥1 menjadi kosong; latihan f(n)=2n dan preimage submonoid3N0.</p>

  <h4>Batas Cakupan</h4>
  <p>Preimage kosong bukan subsemigrup; preimage submonoid oleh peta monoid tetap nonkosong.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-06A, B28-06B, B28-05A, B28-03D; Pemakai: B28-06F, B28-09D, B28-11E; Orientasi: tidak dinyatakan; Catatan: B28-06A; B28-06B; B28-05A; B28-03D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Komposisi dan peta identitas</h3></summary>
  <p><strong>Catatan:</strong> Bekal diagram faktorisasi Bab9. ID B28-06D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan tertutupnya kelas homomorfisme terhadap komposisi.</p>

  <h4>Poin bahasan</h4>
  <p>• Urutan g∘f; • Identitas struktur; • Pelestarian satu</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f:S→T,g:T→U dan idS:S→S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (g∘f)(xy)=g(f(x)f(y))=g(f(x))g(f(y)); pada monoid cek nilai1 terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N0, f(n)=2n,g(n)=3n memberi g∘f(n)=6n; latihan dua peta konstan pada monoid berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Komposisi memerlukan kodomain/domain yang cocok, bukan hanya rumus.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-06A, B28-06B; Pemakai: B28-07B, B28-09C, B28-12D; Orientasi: tidak dinyatakan; Catatan: B28-06A; B28-06B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Kernel relasi bukan fiber identitas</h3></summary>
  <p><strong>Catatan:</strong> Ini definisi kernel yang dipakai quotient. ID B28-06E; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan kernel relasi adalah ekuivalensi kompatibel.</p>

  <h4>Poin bahasan</h4>
  <p>• Pasangan bernilai sama; • Tiga aksioma ekuivalensi; • Kompatibilitas dua faktor</p>

  <h4>Definisi &amp; notasi</h4>
  <p>kerrel(f)={(x,y):f(x)=f(y)}; fiber satu f⁻¹(1) berbeda objek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekuivalensi dari kesamaan; bila f(x)=f(x′),f(y)=f(y′), gunakan pelestarian produk untuk f(xy)=f(x′y′).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta panjang produk hingga menuju N0 menyamakan ab dan ba; latihan n↦n mod3 pada N0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menganggap fiber1 menentukan seluruh kernel sebagaimana pada grup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-06A; Pemakai: B28-08A, B28-08D, B28-12B; Orientasi: B28-08A, B28-12B; Catatan: B28-06A; B28-08A; B28-12B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>F. Isomorfisme dan invers peta</h3></summary>
  <p><strong>Catatan:</strong> Mempersiapkan isomorfisme pertama tanpa circularity. ID B28-06F; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan homomorfisme bijektif memiliki invers struktural.</p>

  <h4>Poin bahasan</h4>
  <p>• Injektif dan surjektif; • Preimage dua faktor; • Invers unital</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Isomorfisme ialah homomorfisme bijektif dengan jenis semigrup/monoid dinyatakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil u=f(x),v=f(y); f⁻¹(uv)=xy=f⁻¹(u)f⁻¹(v); jika unital, preimage1 ialah1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n↦2n dari N0 ke2N0 aditif isomorfisme, bukan onto N0; latihan tentukan invers pada2N0.</p>

  <h4>Batas Cakupan</h4>
  <p>Kodomain menentukan surjektivitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-06B, B28-06C; Pemakai: B28-09D, B28-14C; Orientasi: tidak dinyatakan; Catatan: B28-06B; B28-06C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 7: Produk langsung dan semigrup lawan</h2></summary>
  <p><strong>Catatan:</strong> Produk memberi model koordinat independen; operasi lawan menguji orientasi kiri-kanan tanpa menambah teori kategori.</p>

  <details>
  <summary><h3>A. Perkalian pada produk langsung</h3></summary>
  <p><strong>Catatan:</strong> Sumber contoh rectangular band Bab17. ID B28-07A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membangun semigrup koordinat demi koordinat.</p>

  <h4>Poin bahasan</h4>
  <p>• Pasangan terurut; • Asosiativitas koordinat; • Satuan pasangan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S×T dengan (s,t)(u,v)=(su,tv).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa asosiativitas di masing-masing koordinat; jika monoid, identitas (1S,1T).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>N0×N0 aditif: (1,2)+(3,4)=(4,6); latihan produk left-zero dengan right-zero.</p>

  <h4>Batas Cakupan</h4>
  <p>Kedua faktor nonkosong dan operasi tidak dicampur silang.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B, B28-02A; Pemakai: B28-07B, B28-07C, B28-13E, B28-16E, B28-17C; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-02A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Proyeksi dan universal property produk</h3></summary>
  <p><strong>Catatan:</strong> Keunikan berarti dengan diagram tetap, bukan semua peta ke produk. ID B28-07B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memfaktorkan pasangan peta melalui produk.</p>

  <h4>Poin bahasan</h4>
  <p>• Dua proyeksi; • Peta berpasangan; • Keunikan koordinat</p>

  <h4>Definisi &amp; notasi</h4>
  <p>πS,πT proyeksi; untuk f:X→S,g:X→T tetapkan h(x)=(f(x),g(x)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek h(xy)=h(x)h(y); πS∘h=f dan πT∘h=g memaksa setiap koordinat, jadi unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>f(n)=2n,g(n)=3n memberi h(n)=(2n,3n); latihan pulihkan h dari kedua proyeksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua peta harus sejenis; pada monoid cek unital.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-07A, B28-06D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-07A; B28-06D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Diagonal dan preservasi sifat</h3></summary>
  <p><strong>Catatan:</strong> Tugas sifat berbeda dari universal property. ID B28-07C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menentukan sifat yang diwarisi produk.</p>

  <h4>Poin bahasan</h4>
  <p>• Diagonal Δ; • Pembatalan koordinat; • Idempoten pasangan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ:S→S×S, Δ(s)=(s,s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Δ menjaga produk dan injektif; buktikan produk cancellative bila kedua faktor cancellative dan (e,f) idempoten iff e,f idempoten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Produk dua left-zero tetap left-zero; latihan unit N0×{0,1} dengan operasi per faktor.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyatakan setiap subsemigrup produk adalah produk dua substruktur.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-07A, B28-04A, B28-04D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-07A; B28-04A; B28-04D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Operasi lawan membalik faktor</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dualitas daripada sekadar mengganti nama. ID B28-07D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mendefinisikan Sᵒᵖ dan mentransfer hukum kiri-kanan.</p>

  <h4>Poin bahasan</h4>
  <p>• Produk x⋆y=yx; • Asosiativitas lawan; • Dua kali pembalikan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sᵒᵖ memiliki himpunan sama dan perkalian dibalik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>(x⋆y)⋆z=z(yx)=(zy)x=x⋆(y⋆z); identitas tetap, dan (Sᵒᵖ)ᵒᵖ=S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lawan left-zero ialah right-zero; latihan terjemahkan pembatalan kiri menjadi kanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta identitas S→Sᵒᵖ bukan homomorfisme kecuali S komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B, B28-04A; Pemakai: B28-07E, B28-16F; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-04A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Antihomomorfisme sebagai peta ke lawan</h3></summary>
  <p><strong>Catatan:</strong> Konteks konkret membatasi pembicaraan string. ID B28-07E; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membaca pembalikan urutan secara tepat.</p>

  <h4>Poin bahasan</h4>
  <p>• Rumus f(xy)=f(y)f(x); • Kodomain lawan; • Reversal produk</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Antihomomorfisme S→T adalah homomorfisme S→Tᵒᵖ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan rumus dengan operasi ⋆; untuk pembalikan produk hingga, balik urutan seluruh faktor lewat induksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pembalikan urutan tuple memenuhi rev(uv)=rev(v)rev(u); latihan u=ab,v=baa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tuple dipakai sebagai objek aljabar, bukan bahasa formal/automata; tanpa algoritme pengenal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-07D, B28-03A; Pemakai: B28-12A; Orientasi: B28-12A; Catatan: B28-07D; B28-03A; B28-12A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 8: Kongruensi dua sisi</h2></summary>
  <p><strong>Catatan:</strong> Ekuivalensi biasa diuji kompatibilitas kiri dan kanan; counterexample partisi serta kernel memberi dua jalur menuju quotient.</p>

  <details>
  <summary><h3>A. Ekuivalensi dan kompatibilitas dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Definisi mengikuti kebutuhan quotient dua argumen. ID B28-08A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menyatakan definisi kongruensi semigrup.</p>

  <h4>Poin bahasan</h4>
  <p>• Refleksif simetris transitif; • Perkalian kiri; • Perkalian kanan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ kongruensi bila ekuivalensi dan aρb⇒xaρxb serta axρbx untuk semua x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis lima syarat terpisah dan jelaskan mengapa bentuk relasi diperlukan sebelum membagi ke kelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod3 pada N0 aditif: aρb iff3 membagi a−b; latihan buktikan simetri dan transitivitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Selisih dipakai di Z meskipun a,b∈N0; tidak mendefinisikan operasi pengurangan di N0.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-06E; Pemakai: B28-08B, B28-08C, B28-10D, B28-11C; Orientasi: B28-08B; Catatan: B28-06E; B28-08B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Bentuk kompatibilitas serentak</h3></summary>
  <p><strong>Catatan:</strong> Menyambungkan konvensi GAP dan bentuk serentak mathlib. ID B28-08B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan ekuivalensi dua formulasi kongruensi.</p>

  <h4>Poin bahasan</h4>
  <p>• Pasangan aρa′; • Pasangan bρb′; • Langkah abρa′b′</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk serentak: aρa′ dan bρb′⇒abρa′b′.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua sisi memberi abρa′bρa′b′ via transitivitas; sebaliknya tahan satu faktor dengan refleksivitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan tulis kedua arah untuk tabel left-zero; bandingkan definisi Con pada sumber formal.</p>

  <h4>Batas Cakupan</h4>
  <p>Relasi harus refleksif dan transitif untuk argumen ekuivalensi ini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-08A; Pemakai: B28-08D, B28-08E, B28-08F, B28-09A, B28-10A; Orientasi: tidak dinyatakan; Catatan: B28-08A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Partisi yang gagal menjadi kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Saksi kegagalan disimpan sebagai regresi utama. ID B28-08C; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membantah quotient dengan saksi dua wakil.</p>

  <h4>Poin bahasan</h4>
  <p>• Operasi terpotong; • Blok {1,2}; • Hasil blok berbeda</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M={0,1,2,3}, x*y=min(3,x+y); blok {0},{1,2},{3}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan asosiativitas dengan min(3,x+y+z), lalu 1ρ2 tetapi 1*1=2 tidak ρ2*1=3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada M={0,1,2,3}, x*y=min(3,x+y), partisi {0},{1,2},{3}: 1~2 tetapi 1*1=2 dan 1*2=3 berlainan blok, sehingga bukan kongruensi. Latihan: gabungkan {1,2} dan {3} menjadi satu blok; berikan tabel quotient dan periksa kompatibilitas (kunci: kelas E={0}, A={1,2,3}; E identitas, A penyerap; EE=E, EA=AE=AA=A, konsisten untuk semua wakil).</p>

  <h4>Batas Cakupan</h4>
  <p>Ekuivalensi partisi benar, yang gagal adalah kompatibilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-08A, B28-01C; Pemakai: B28-09A, B28-10B, B28-18C; Orientasi: tidak dinyatakan; Catatan: B28-08A; B28-01C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Kernel homomorfisme sebagai kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Fungsi subbab adalah konstruksi quotient, bukan mendefinisikan ulang kernel. ID B28-08D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memakai kernel relasi untuk menghasilkan quotient sah.</p>

  <h4>Poin bahasan</h4>
  <p>• Equality dalam target; • Pelestarian produk; • Kasus injektif</p>

  <h4>Definisi &amp; notasi</h4>
  <p>kerrel f seperti B28-06E; Δ={(x,x)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ulang hanya langkah kompatibilitas yang diperlukan: f(ab)=f(a)f(b); kerrel f=Δ iff f injektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>φ:N0→Z/3Z aditif memiliki kernel relasi mod3; latihan fiber0={0,3,…} dan pasangan (1,4).</p>

  <h4>Batas Cakupan</h4>
  <p>Pasangan (1,4) di kernel relasi meskipun1,4 bukan fiber0.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-06E, B28-08B; Pemakai: B28-09C, B28-14E; Orientasi: B28-09C; Catatan: B28-06E; B28-08B; B28-09C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Kongruensi pada left-zero</h3></summary>
  <p><strong>Catatan:</strong> Menawarkan keluarga positif selain kernel aritmetika. ID B28-08E; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan semua ekuivalensi pada left-zero kompatibel.</p>

  <h4>Poin bahasan</h4>
  <p>• Produk memilih kiri; • Ketergantungan satu faktor; • Quotient left-zero</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada L, xy=x untuk semua x,y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika aρa′,bρb′ maka ab=aρa′=a′b′; jadi setiap ekuivalensi kongruensi; dual untuk right-zero.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk {a,b,c}, blok {a,b},{c} sah; latihan tulis tabel kelas yang tetap left-zero.</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan tidak berlaku untuk semua semigrup seperti counterexample B28-08C.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B, B28-08B; Pemakai: B28-09A, B28-10C; Orientasi: B28-09A; Catatan: B28-01B; B28-08B; B28-09A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>F. Tarikan balik kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Persiapan korespondensi kongruensi melalui surjeksi. ID B28-08F; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membangun kongruensi sumber melalui peta.</p>

  <h4>Poin bahasan</h4>
  <p>• Relasi f(a)σf(b); • Ekuivalensi tarikan; • Kompatibilitas sumber</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk homomorfisme f:S→T dan σ kongruensi T, f⁻¹σ={(a,b):f(a)σf(b)}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga aksioma ditarik dari σ; kompatibilitas memakai f(ab)=f(a)f(b) dan kompatibilitas σ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>f(n)=2n pada N0, σ mod4 ditarik menjadi mod2; latihan f(n)=3n dengan σ mod3.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan preimage satu kelas; relasi berada pada S×S.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-06A, B28-08B; Pemakai: B28-10E, B28-18D; Orientasi: B28-10E; Catatan: B28-06A; B28-08B; B28-10E. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 9: Quotient, faktorisasi, dan isomorfisme pertama</h2></summary>
  <p><strong>Catatan:</strong> Quotient dibangun pada kelas dengan bukti bebas wakil; peta universal dan isomorfisme citra dijelaskan beserta domainnya.</p>

  <details>
  <summary><h3>A. Perkalian kelas yang bebas wakil</h3></summary>
  <p><strong>Catatan:</strong> Formula kelas menjadi simpul utama semua quotient. ID B28-09A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membangun semigrup S/ρ.</p>

  <h4>Poin bahasan</h4>
  <p>• Kelas [a]; • Aturan [a][b]=[ab]; • Bukti bebas wakil</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S/ρ himpunan kelas ekuivalensi kongruensi ρ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila aρa′,bρb′ maka abρa′b′, jadi perkalian terdefinisi; asosiativitas turun dari [(ab)c]=[a(bc)].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mod3 pada N0 memberi [1]+[2]=[0]; latihan quotient left-zero tiga elemen dengan dua blok.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan mendefinisikan perkalian sebelum memeriksa kompatibilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-08B, B28-08C, B28-08E; Pemakai: B28-09B, B28-09E, B28-10A, B28-11D, B28-13A, B28-17E; Orientasi: tidak dinyatakan; Catatan: B28-08B; B28-08C; B28-08E. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Proyeksi quotient dan identitas</h3></summary>
  <p><strong>Catatan:</strong> Satu quotient dapat memiliki struktur lebih sederhana. ID B28-09B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menurunkan monoid dan peta kanonik ke quotient.</p>

  <h4>Poin bahasan</h4>
  <p>• Proyeksi q; • Surjektivitas kelas; • Identitas [1]</p>

  <h4>Definisi &amp; notasi</h4>
  <p>q:S→S/ρ, q(a)=[a]; bila M monoid, [1M] identitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>q(ab)=[ab]=[a][b]; setiap kelas punya wakil, jadi q onto; periksa [1][a]=[a]=[a][1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam quotient monoid terpotong yang menyatukan {1,2,3}, [0] netral dan kelas lain penyerap; latihan tulis tabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi identitas aditif [0] dibedakan dari penyerap kelas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-09A, B28-02A, B28-06B; Pemakai: B28-09C, B28-10E, B28-11D; Orientasi: tidak dinyatakan; Catatan: B28-09A; B28-02A; B28-06B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Peta turun melalui quotient</h3></summary>
  <p><strong>Catatan:</strong> Ada satu peta dengan diagram tetap, bukan satu homomorfisme sembarang. ID B28-09C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan universal property quotient.</p>

  <h4>Poin bahasan</h4>
  <p>• Syarat ρ⊆kerrel f; • Formula f̄([a])=f(a); • Keunikan dari surjeksi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f:S→T homomorfisme dan konstan pada kelas ρ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat memastikan bebas wakil; hitung f̄([a][b]); jika gq=f maka g([a])=f(a) memaksa g=f̄.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n↦n mod6 tidak turun melalui mod3 sebab0ρ3 tetapi nilainya berbeda; latihan peta mod3 turun melalui mod6.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada monoid gunakan f unital dan f̄ unital, domain-codomain ditulis eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-06D, B28-08D, B28-09B; Pemakai: B28-09D, B28-10E, B28-13B; Orientasi: tidak dinyatakan; Catatan: B28-06D; B28-08D; B28-09B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Isomorfisme pertama menuju citra</h3></summary>
  <p><strong>Catatan:</strong> Citra wajib menjadi kodomain kesimpulan. ID B28-09D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan S/kerrel f≅im f.</p>

  <h4>Poin bahasan</h4>
  <p>• Peta kelas ke citra; • Kodomain im f; • Injektivitas tepat kernel; • Surjektivitas definisional</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f̂:S/kerrel f→im f, [a]↦f(a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktor dari universal property; jika nilai sama maka a kerrel f b sehingga kelas sama; setiap elemen citra memiliki preimage.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n↦2n memberi N0/Δ≅2N0, bukan seluruh N0 sebagai kodomain peta itu; latihan peta mod3.</p>

  <h4>Batas Cakupan</h4>
  <p>Hasil semigrup atau monoid sesuai jenis f; bukan isomorfisme S langsung dengan target.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-09C, B28-06F, B28-06C; Pemakai: B28-14E, B28-18B, B28-18D; Orientasi: tidak dinyatakan; Catatan: B28-09C; B28-06F; B28-06C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Kapan quotient menjadi komutatif</h3></summary>
  <p><strong>Catatan:</strong> Menjadi motivasi menambahkan relasi, bukan mengasumsikan hukum baru. ID B28-09E; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menguji hukum yang muncul setelah identifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>• Hukum turun; • Komutasi modulo ρ; • Quotient trivial</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S/ρ komutatif iff abρba untuk semua a,b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan [a][b]=[b][a] menjadi [ab]=[ba]; hukum identitas dan idempotensi diterjemahkan serupa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Left-zero dua elemen tidak komutatif, quotient satu kelas komutatif; latihan syarat idempotensi quotient.</p>

  <h4>Batas Cakupan</h4>
  <p>Quotient dapat memperoleh hukum yang tidak dimiliki sumber.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-09A, B28-01D; Pemakai: B28-10C, B28-17E; Orientasi: B28-10C; Catatan: B28-09A; B28-01D; B28-10C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 10: Irisan dan kongruensi terbangkit</h2></summary>
  <p><strong>Catatan:</strong> Kongruensi ditata oleh inklusi; konstruksi terkecil memakai irisan atau rantai langkah dua sisi.</p>

  <details>
  <summary><h3>A. Irisan kongruensi dan dua ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Nonkosong struktur tidak menghalangi relasi diagonal. ID B28-10A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan irisan keluarga kongruensi tetap kongruensi.</p>

  <h4>Poin bahasan</h4>
  <p>• Relasi diagonal; • Relasi universal; • Irisan keluarga</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ dan ∇=S×S kongruensi; urutan inklusi sebagai himpunan pasangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semua aksioma diwarisi karena berlaku di setiap anggota; irisan keluarga kosong didefinisikan ∇.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N0, mod2∩mod3=mod6; latihan tunjuk Δ⊆ρ⊆∇.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan S hingga; tidak membahas kisi abstrak umum.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-08B, B28-09A; Pemakai: B28-10B, B28-10C, B28-16C; Orientasi: tidak dinyatakan; Catatan: B28-08B; B28-09A; Buku33 sebagai orientasi. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Kongruensi terkecil memuat pasangan</h3></summary>
  <p><strong>Catatan:</strong> Argumen minimal tidak mengasumsikan proses komputasi selesai. ID B28-10B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membangun Cg(R) dengan properti minimal.</p>

  <h4>Poin bahasan</h4>
  <p>• Pasangan yang diwajibkan; • Irisan seluruh kandidat; • Hasil terkecil</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cg(R)=∩{ρ kongruensi:R⊆ρ} untuk R⊆S×S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keluarga kandidat memuat ∇; irisan kongruensi, memuat R, dan termasuk setiap kandidat; deduksi Cg(ρ)=ρ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N0, relasi1~2 memaksa semua bilangan positif sekelas tetapi0 tetap terpisah; latihan beri model dua kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Keberadaan tidak sama dengan algoritme putus ekuivalensi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-10A, B28-08C; Pemakai: B28-10C, B28-10D, B28-13A, B28-13B; Orientasi: B28-10D; Catatan: B28-10A; B28-08C; B28-10D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Join bukan sekadar union</h3></summary>
  <p><strong>Catatan:</strong> Contoh tiga elemen menguji kesalahan union. ID B28-10C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membentuk join lewat kongruensi terbangkit.</p>

  <h4>Poin bahasan</h4>
  <p>• Union pasangan; • Penutupan transitif; • Upper bound terkecil</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ∨σ=Cg(ρ∪σ); ρ∧σ=ρ∩σ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Union belum tentu transitif; Cg memberi kongruensi memuat keduanya dan minimal dari definisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada left-zero {a,b,c}, ρ menyatukan a,b dan σ menyatukan b,c; union tidak memuat a,c tetapi join universal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim distributivitas lattice kongruensi semua semigrup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-10A, B28-10B, B28-08E, B28-09E; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-10A; B28-10B; B28-08E; B28-09E. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Rantai langkah dalam konteks dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dua inklusi menghubungkan definisi abstrak dan derivasi. ID B28-10D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memberikan deskripsi derivasi Cg(R) yang dapat diperiksa.</p>

  <h4>Poin bahasan</h4>
  <p>• Penggantian xuy↔xvy; • Konteks S¹; • Rantai hingga</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah dasar xuy↔xvy untuk (u,v)∈R dan x,y∈S¹; rantai panjang nol diizinkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Relasi terhubung rantai refleksif, simetris, transitif dan stabil kiri/kanan; memuat R serta terkandung setiap kongruensi memuat R, jadi sama dengan Cg(R).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N0 aditif,0+1+2↔0+2+2 memberi3~4 dari1~2; latihan sertifikat2~5.</p>

  <h4>Batas Cakupan</h4>
  <p>Konteks S¹ bukan invers; deskripsi derivasi tidak memberi batas panjang algoritmik.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-10B, B28-02E, B28-08A; Pemakai: B28-13C, B28-13F; Orientasi: tidak dinyatakan; Catatan: B28-10B; B28-02E; B28-08A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Korespondensi melalui proyeksi surjektif</h3></summary>
  <p><strong>Catatan:</strong> Pernyataan memuat data minimal yang menjamin bebas wakil. ID B28-10E; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memasangkan kongruensi target dengan kongruensi sumber di atas kernel.</p>

  <h4>Poin bahasan</h4>
  <p>• Tarikan balik; • Relasi target dari wakil; • Dua invers</p>

  <h4>Definisi &amp; notasi</h4>
  <p>q:S→T surjektif, κ=kerrel q; ρ⊇κ di S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan q(a)σq(b) iff aρb; perubahan wakil aman karena κ⊆ρ, kompatibilitas memakai surjeksi; cek dua konstruksi saling invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>N0→Z/6Z: kongruensi mod3 pada sumber memuat mod6 dan turun ke target; latihan quotient dua tahap.</p>

  <h4>Batas Cakupan</h4>
  <p>Tanpa surjeksi hanya citra terkontrol; jangan menghapus syarat memuat kernel.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-08F, B28-09B, B28-09C; Pemakai: B28-18D; Orientasi: tidak dinyatakan; Catatan: B28-08F; B28-09B; B28-09C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 11: Ideal semigrup dan quotient Rees</h2></summary>
  <p><strong>Catatan:</strong> Ideal memakai penyerapan perkalian, bukan penjumlahan; runtuhkan ideal dua sisi menjadi penyerap lewat kongruensi eksplisit.</p>

  <details>
  <summary><h3>A. Ideal kiri, kanan, dan dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Istilah ideal diberi definisi baru sesuai struktur. ID B28-11A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membedakan ideal dari subsemigrup.</p>

  <h4>Poin bahasan</h4>
  <p>• Penyerapan kiri; • Penyerapan kanan; • Nonkosong ideal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>I≠∅ ideal kiri jika SI⊆I, kanan jika IS⊆I, dua sisi bila keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ideal kiri/kanan otomatis tertutup produk internal; subsemigrup biasa belum tentu menyerap seluruh S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam N0 aditif, {n≥3} ideal dua sisi, 2N0 submonoid bukan ideal; latihan tambah1 ke0∈2N0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak ada syarat penjumlahan tersendiri di semigrup multiplikatif.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-05A, B28-02E; Pemakai: B28-11B, B28-11C, B28-11E, B28-14B; Orientasi: tidak dinyatakan; Catatan: B28-05A; B28-02E. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Ideal utama dan kelipatan dengan satu</h3></summary>
  <p><strong>Catatan:</strong> Formula ini menentukan relasi Green Bab16. ID B28-11B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menurunkan formula ideal utama yang memuat a.</p>

  <h4>Poin bahasan</h4>
  <p>• Ideal kiri S¹a; • Ideal kanan aS¹; • Ideal dua sisi S¹aS¹</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S¹ sesuai B28-02E; generator a∈S.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap himpunan formula menyerap di sisi yang tepat dan memuat a; setiap ideal sejenis memuatnya lewat penyerapan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (N≥1,+), S¹ memakai0 baru sehingga ideal utama a ialah {a,a+1,…}; latihan a=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Sa dapat tidak memuat a bila S tanpa identitas; jangan mengganti S¹a diam-diam.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-11A, B28-02E; Pemakai: B28-16A, B28-16C, B28-16D; Orientasi: tidak dinyatakan; Catatan: B28-11A; B28-02E. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Kongruensi Rees dari ideal</h3></summary>
  <p><strong>Catatan:</strong> Semua kebutuhan ideal ditunjukkan pada kasus penggantian wakil. ID B28-11C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan relasi runtuh ideal kompatibel.</p>

  <h4>Poin bahasan</h4>
  <p>• Satu blok I; • Singleton luar I; • Penyerapan dua sisi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ρI=Δ∪(I×I), I ideal dua sisi nonkosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Relasi adalah partisi; jika mengganti faktor dalam I, hasil kiri/kanan tetap di I, sehingga kompatibel; faktor identik tidak berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada monoid terpotong {0,1,2,3}, I={2,3} memberi kelas {0},{1},{2,3}; latihan verifikasi 1·1 dan 1·2.</p>

  <h4>Batas Cakupan</h4>
  <p>Ideal satu sisi tidak cukup untuk pembuktian dua sisi ini.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-11A, B28-08A, B28-02B; Pemakai: B28-11D; Orientasi: tidak dinyatakan; Catatan: B28-11A; B28-08A; B28-02B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Perkalian dalam quotient Rees</h3></summary>
  <p><strong>Catatan:</strong> Quotient Rees ialah quotient kongruensi khusus, bukan formula ad hoc. ID B28-11D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menghitung S/I dan penyerap barunya.</p>

  <h4>Poin bahasan</h4>
  <p>• Kelas nol I; • Elemen luar ideal; • Produk yang masuk I</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S/I=(S\I)⊔{0I} sebagai model kelas S/ρI.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika a,b∉I dan ab∉I pertahankan ab, selain itu hasil0I; semua perkalian dengan0I menyerap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N0 terpotong di3 dan I={2,3}, model {0,1,0I} mempunyai1·1=0I; latihan bedakan identitas0 dari0I.</p>

  <h4>Batas Cakupan</h4>
  <p>I=S menghasilkan satu elemen; penyerap0I bisa berbeda dari simbol angka0.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-11C, B28-09A, B28-09B; Pemakai: B28-18A; Orientasi: tidak dinyatakan; Catatan: B28-11C; B28-09A; B28-09B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Preimage ideal dan citra dengan surjeksi</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan nonkosong dan onto pada langkah berbeda. ID B28-11E; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memeriksa hipotesis peta pada ideal.</p>

  <h4>Poin bahasan</h4>
  <p>• Preimage nonkosong; • Citra ideal; • Syarat surjektif</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f:S→T homomorfisme; I ideal S, J ideal T.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>f⁻¹(J) menyerap bila nonkosong; jika f onto, untuk t=f(s) dan y=f(i) peroleh ty=f(si)∈f(I), juga sisi kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inklusi2N0→N0 tidak membawa ideal seluruh sumber menjadi ideal target; latihan n↦n mod3 menarik balik ideal seluruh target.</p>

  <h4>Batas Cakupan</h4>
  <p>Preimage J bisa kosong jika f tidak onto; tidak disebut ideal dengan konvensi nonkosong.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-06A, B28-06C, B28-11A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-06A; B28-06C; B28-11A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 12: Konstruksi bebas melalui produk hingga terurut</h2></summary>
  <p><strong>Catatan:</strong> Produk hingga diperlakukan sebagai tuple aljabar, dengan evaluasi unik ke sembarang monoid; tidak membuka teori bahasa formal.</p>

  <details>
  <summary><h3>A. Monoid bebas dari tuple generator</h3></summary>
  <p><strong>Catatan:</strong> Konstruksi konkret menjadi domain universal property. ID B28-12A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membangun A* sebagai objek aljabar.</p>

  <h4>Poin bahasan</h4>
  <p>• Tuple hingga; • Konkatenasi tuple; • Tuple kosong ε</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A* semua tuple hingga elemen A termasukε; perkalian konkatenasi, bukan union himpunan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan (uv)w=u(vw) dari urutan entri dan εu=u=uε; definisikan ι(a) tuple panjang1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A={a,b}, (a,b)(b)=(a,b,b); latihan tunjuk (a,b)≠(b,a).</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi A* di sini konstruksi monoid, bukan pembahasan bahasa.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B, B28-03B, B28-07E; Pemakai: B28-12B, B28-12C, B28-12E, B28-13A; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-03B; B28-07E. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Panjang dan pembatalan tuple</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan contoh bebas dengan counterexample cancellative. ID B28-12B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan invariant panjang dan cancellation.</p>

  <h4>Poin bahasan</h4>
  <p>• Fungsi panjang; • Penjumlahan panjang; • Penghapusan prefix</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ℓ:A*→N0 dengan ℓ(ε)=0 dan ℓ(uv)=ℓ(u)+ℓ(v).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Equality tuple berarti equality entri berurutan; dari uv=uw hapus ℓ(u) entri awal, dual untuk suffix.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ab·ba=ab·x memaksa x=ba; latihan tunjuk a tidak unit bila A memuat a karena panjang positif.</p>

  <h4>Batas Cakupan</h4>
  <p>Cancellation tidak memberi invers; A=∅ menghasilkan monoid satu elemen.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-12A, B28-04A, B28-06E; Pemakai: B28-13E; Orientasi: tidak dinyatakan; Catatan: B28-12A; B28-04A; B28-06E. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Evaluasi tuple ke monoid</h3></summary>
  <p><strong>Catatan:</strong> Eksistensi peta universal dibuktikan secara konstruktif. ID B28-12C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membangun peta dari penetapan generator.</p>

  <h4>Poin bahasan</h4>
  <p>• Penetapan α:A→M; • Produk nilai berurutan; • Nilai ε</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Eα(a₁…aₙ)=α(a₁)…α(aₙ), Eα(ε)=1M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Induksi panjang tuple kedua menunjukkan Eα(uv)=Eα(u)Eα(v); base kosong memakai1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>α(a)=1,α(b)=2 pada N0 aditif memberi Eα(abba)=6; latihan target transformasi dua titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan nilai dipertahankan jika M nonkomutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-12A, B28-03A, B28-06B; Pemakai: B28-12D; Orientasi: tidak dinyatakan; Catatan: B28-12A; B28-03A; B28-06B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Keunikan evaluasi dan universal property</h3></summary>
  <p><strong>Catatan:</strong> Diagram dan data yang dipertahankan dinyatakan eksplisit. ID B28-12D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan bijeksi penetapan generator dan homomorfisme.</p>

  <h4>Poin bahasan</h4>
  <p>• Syarat Eα∘ι=α; • Induksi tuple; • Keunikan dengan generator tetap; • Dua komposisi invers</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Restriksi Hommon(A*,M)→Map(A,M), f↦f∘ι.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Homomorfisme mana pun harus mengirimε ke1 dan tuple ke produk nilai generator; jadi Eα unik; kedua komposisi restriksi/evaluasi identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>α(a)=u memberi aⁿ↦uⁿ; latihan bandingkan dua peta yang sepakat pada a,b.</p>

  <h4>Batas Cakupan</h4>
  <p>Unik relatif α, bukan berarti hanya ada satu homomorfisme menuju M.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-12C, B28-06D, B28-05C; Pemakai: B28-12E, B28-13B, B28-18E; Orientasi: tidak dinyatakan; Catatan: B28-12C; B28-06D; B28-05C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Semigrup bebas dan kasus generator kosong</h3></summary>
  <p><strong>Catatan:</strong> Konvensi lokal dinyatakan saat berbeda dari library formal. ID B28-12E; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membangun A+ tanpa memakai produk kosong.</p>

  <h4>Poin bahasan</h4>
  <p>• Tuple nonkosong; • Penetapan ke semigrup; • Perbedaan A*</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A≠∅, A+=A*\{ε} dengan konkatenasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketertutupan karena panjang positif; evaluasi produk nonkosong ke S asosiatif memberi homomorfisme unik dengan induksi panjang≥1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satu generator a, A+≅(N≥1,+), A*≅(N0,+); latihan jelaskan mengapa A=∅ dikecualikan dari A+.</p>

  <h4>Batas Cakupan</h4>
  <p>Semigrup buku ini nonkosong; sumber formal bisa mengizinkan carrier kosong, tidak diadopsi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-12A, B28-12D, B28-03D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-12A; B28-12D; B28-03D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 13: Presentasi monoid dan relasi</h2></summary>
  <p><strong>Catatan:</strong> Presentasi didefinisikan sebagai quotient monoid bebas oleh kongruensi terbangkit; normal form hanya dibuktikan untuk contoh yang benar-benar ditangani.</p>

  <details>
  <summary><h3>A. Pasangan relasi pada monoid bebas</h3></summary>
  <p><strong>Catatan:</strong> Presentasi menyebut jenis monoid agar produk kosong tidak hilang. ID B28-13A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mendefinisikan monoid yang dipresentasikan.</p>

  <h4>Poin bahasan</h4>
  <p>• Generator A; • Pasangan R; • Quotient A*/Cg(R)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⟨A∣R⟩mon:=A*/Cg(R), relasi berupa pasangan tuple.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun A*, tentukan pasangan, ambil kongruensi terkecil, baru quotient; proyeksi mengirim pasangan R ke nilai sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>⟨a∣a²=a⟩ memiliki relasi idempotensi; latihan tulis pasangan tuple yang dimaksud.</p>

  <h4>Batas Cakupan</h4>
  <p>Simbol ∣ memisahkan data, bukan operasi pembagian; generator belum tentu injektif ke quotient.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-12A, B28-10B, B28-09A; Pemakai: B28-13B; Orientasi: tidak dinyatakan; Catatan: B28-12A; B28-10B; B28-09A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Peta dari presentasi melalui solusi relasi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua universal property dengan domain yang cocok. ID B28-13B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan universal property presentasi.</p>

  <h4>Poin bahasan</h4>
  <p>• Penetapan generator; • Pemenuhan R; • Turun melalui Cg(R)</p>

  <h4>Definisi &amp; notasi</h4>
  <p>α:A→M memenuhi R bila Eα(u)=Eα(v) untuk setiap (u,v)∈R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>R⊆kerrel Eα mengakibatkan Cg(R)⊆kerrel Eα, jadi Eα turun; uniqueness memakai proyeksi onto dan keunikan evaluasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a²=a, peta ke {0,1} ditentukan oleh idempoten pilihan α(a); latihan apakah α(a)=2 dalam N0 aditif memenuhi.</p>

  <h4>Batas Cakupan</h4>
  <p>Harus memenuhi semua relasi; tidak cukup satu pasangan representatif bila R lebih besar.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-13A, B28-12D, B28-10B, B28-09C; Pemakai: B28-13C, B28-13D, B28-13E, B28-13F, B28-18B; Orientasi: tidak dinyatakan; Catatan: B28-13A; B28-12D; B28-10B; B28-09C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Dua normal form untuk a²=a</h3></summary>
  <p><strong>Catatan:</strong> Bukti kedua arah mencegah klaim normal form tanpa pemisahan. ID B28-13C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan presentasi idempoten satu generator berukuran dua.</p>

  <h4>Poin bahasan</h4>
  <p>• Reduksi pangkat positif; • Pemisahan ε dan a; • Model saksi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ⟨a∣a²=a⟩mon, kandidat kelasε dan a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Semua aⁿ,n≥1 setara a lewat relasi dalam konteks; model {1,e},e²=e,e≠1 memisahkanε dari a melalui peta evaluasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel hasil:1 netral,e menyerap; latihan ulang relasi a²=1 dan bandingkan hasil.</p>

  <h4>Batas Cakupan</h4>
  <p>Reduksi hanya membuktikan paling banyak dua kelas; model saksi membuktikan paling sedikit dua.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-13B, B28-10D, B28-02B; Pemakai: B28-13D, B28-18B; Orientasi: tidak dinyatakan; Catatan: B28-13B; B28-10D; B28-02B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Presentasi a³=a dan praperiode</h3></summary>
  <p><strong>Catatan:</strong> Membedakan identitas global dan identitas siklus ekor. ID B28-13D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan tiga kelas normal pada contoh berulang.</p>

  <h4>Poin bahasan</h4>
  <p>• Reduksi n↦n−2; • Eksponen nol; • Model tiga elemen</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Presentasi ⟨a∣a³=a⟩mon; kelasε,a,a².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi n≥3 dua per langkah; model operasi pada{0,1,2} dengan 0 netral dan positif direduksi ke1 jika ganjil,2 jika genap memisahkan ketiganya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>a⁴=a²,a⁵=a; latihan buat tabel dan buktikan asosiatif via reduksi penjumlahan eksponen.</p>

  <h4>Batas Cakupan</h4>
  <p>Relasi ini tidak menyatakan a²=1; model mempunyai a²≠1.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-13B, B28-03E, B28-13C; Pemakai: B28-15B; Orientasi: B28-15B; Catatan: B28-13B; B28-03E; B28-13C; B28-15B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Dua generator komutatif bebas</h3></summary>
  <p><strong>Catatan:</strong> Terminasi dan keunikan diberi alasan berbeda. ID B28-13E; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan normal form aᵐbⁿ untuk ab=ba.</p>

  <h4>Poin bahasan</h4>
  <p>• Pertukaran adjacent; • Penurunan jumlah inversi; • Jumlah masing-masing generator; • Model N0²</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Presentasi ⟨a,b∣ab=ba⟩mon, m,n≥0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Geser setiap b yang mendahului a untuk menurunkan jumlah inversi hingga normal form; peta a↦(1,0),b↦(0,1) memisahkan pasangan eksponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>abba~aabb dengan eksponen(2,2); latihan abaab dan citranya(3,2).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dua generator dan satu relasi komutasi; bukan theorem normal form semua presentasi.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-13B, B28-12B, B28-07A; Pemakai: B28-13F; Orientasi: tidak dinyatakan; Catatan: B28-13B; B28-12B; B28-07A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>F. Sertifikat kesamaan dan batas metode</h3></summary>
  <p><strong>Catatan:</strong> Batas komputasi adalah bagian matematis, bukan panduan implementasi bahasa. ID B28-13F; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membedakan derivasi positif dari klaim ketaksamaan tanpa bukti.</p>

  <h4>Poin bahasan</h4>
  <p>• Rantai relasi; • Model pemisah; • Ketiadaan algoritme umum</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat equality ialah rantai penggantian kontekstual; model pemisah homomorfisme dengan nilai berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk equality tampilkan rantai; untuk inequality cari model yang memenuhi R dan memisahkan kandidat; kegagalan menemukan rantai bukan bukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ⟨a,b∣ab=ba⟩, aba~aab tetapi aab≁abb melalui hitungan generator; latihan tulis kedua sertifikat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim setiap presentasi mempunyai prosedur normal form yang berhenti.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-13E, B28-10D, B28-13B; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-13E; B28-10D; B28-13B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 14: Monoid transformasi dan representasi reguler</h2></summary>
  <p><strong>Catatan:</strong> Semua fungsi pada himpunan membentuk monoid; representasi reguler membenamkan monoid dan unitisasi menangani semigrup tanpa identitas.</p>

  <details>
  <summary><h3>A. Komposisi semua transformasi</h3></summary>
  <p><strong>Catatan:</strong> Konvensi arah harus dipakai seluruh bab. ID B28-14A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menentukan monoid T(X) dengan urutan komposisi tegas.</p>

  <h4>Poin bahasan</h4>
  <p>• Semua fungsi X→X; • Komposisi fg=f∘g; • Identitas idX</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T(X) fungsi total dari X ke X, dengan (fg)(x)=f(g(x)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Asosiativitas dievaluasi di tiap x; idX netral; untuk X hingga berukuran n ada nⁿ transformasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X={0,1}, swap s=(1,0),konstan c₀=(0,0); sc₀=c₁ tetapi c₀s=c₀; latihan daftar empat fungsi.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan hanya permutasi; X nonkosong pada contoh, tidak perlu teori aksi grup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01B, B28-02A, B28-03F; Pemakai: B28-14B, B28-14C; Orientasi: tidak dinyatakan; Catatan: B28-01B; B28-02A; B28-03F. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Unit dan konstanta dalam T(X)</h3></summary>
  <p><strong>Catatan:</strong> Kasus ekstrem ukuran satu dipisahkan. ID B28-14B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengidentifikasi fungsi invertibel dan ideal konstanta.</p>

  <h4>Poin bahasan</h4>
  <p>• Bijektivitas fungsi; • Invers fungsi; • Perkalian konstanta</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cₓ fungsi konstan x, unit T(X) tepat bijeksi X→X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Invers dua sisi fungsi memaksa injektif/surjektif dan sebaliknya; cₓcᵧ=cₓ, sehingga konstanta left-zero dan ideal dua sisi bila X≠∅.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dua titik, id dan swap unit, dua konstanta bukan unit; latihan left/right product dengan c₀.</p>

  <h4>Batas Cakupan</h4>
  <p>X satu elemen membuat konstanta juga identitas; jangan menyatakan semua konstanta nonunit tanpa syarat.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-14A, B28-04D, B28-11A; Pemakai: B28-18B; Orientasi: tidak dinyatakan; Catatan: B28-14A; B28-04D; B28-11A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Translasi kiri sebagai representasi reguler</h3></summary>
  <p><strong>Catatan:</strong> Ini analog lokal Cayley, bukan pengulangan teorema grup. ID B28-14C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan monoid membenam ke T(M).</p>

  <h4>Poin bahasan</h4>
  <p>• Peta Lₐ(x)=ax; • Rumus LₐLᵦ=Lₐᵦ; • Pemisahan di1</p>

  <h4>Definisi &amp; notasi</h4>
  <p>λ:M→T(M), a↦Lₐ, untuk monoid M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi (LₐLᵦ)(x)=a(bx)=(ab)x; L₁=id dan bila Lₐ=Lᵦ evaluasi pada1 memberi a=b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada monoid terpotong min(3,x+y), L₁=(1,2,3,3); latihan hitung L₂ dan L₁².</p>

  <h4>Batas Cakupan</h4>
  <p>Injektivitas memakai1; jangan mengklaim λ:S→T(S) selalu faithful tanpa satu.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-14A, B28-02A, B28-06F; Pemakai: B28-14D; Orientasi: tidak dinyatakan; Catatan: B28-14A; B28-02A; B28-06F. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Pembenaman semigrup melalui S¹</h3></summary>
  <p><strong>Catatan:</strong> Counterexample menjelaskan mengapa pembesaran himpunan perlu. ID B28-14D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memperbaiki representasi reguler tanpa identitas.</p>

  <h4>Poin bahasan</h4>
  <p>• Domain S¹; • Peta a↦Lₐ; • Evaluasi di satu tambahan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>λ:S→T(S¹) dengan Lₐ(x)=ax menggunakan perkalian S¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Asosiativitas memastikan homomorfisme; Lₐ(1)=a memisahkan a, sehingga injektif walau S semula tanpa1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Right-zero dua elemen memiliki Lₐ=id pada S untuk semua a, tetapi nilai Lₐ(1)=a membedakannya pada S¹; latihan tulis tiga nilai.</p>

  <h4>Batas Cakupan</h4>
  <p>Unitisasi target argument adalah S¹, bukan menambahkan invers ke S.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-14C, B28-02E, B28-01B; Pemakai: B28-14E, B28-18E; Orientasi: tidak dinyatakan; Catatan: B28-14C; B28-02E; B28-01B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Kernel dan image contoh transformasi</h3></summary>
  <p><strong>Catatan:</strong> Menguji seluruh diagram faktorisasi pada kegagalan representasi naif. ID B28-14E; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memfaktorkan representasi tidak faithful lewat kernel.</p>

  <h4>Poin bahasan</h4>
  <p>• Translasi pada right-zero; • Kernel universal; • Citra singleton</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S={a,b} right-zero, xy=y; λ₀:S→T(S), x↦Lₓ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap Lₓ=idS, sehingga kerrel λ₀=∇ dan citra{idS}; isomorfisme pertama memberi S/∇≅{idS}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan bandingkan λ₀ dengan pembenaman S→T(S¹) dan tunjuk lokasi evaluasi baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh peta semigrup, bukan peta monoid dari S yang tidak beridentitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-14D, B28-09D, B28-08D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-14D; B28-09D; B28-08D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 15: Semigrup hingga dan ekor pangkat</h2></summary>
  <p><strong>Catatan:</strong> Pigeonhole menghasilkan pengulangan, lalu indeks dan periode menjelaskan ekor siklik serta keberadaan idempoten.</p>

  <details>
  <summary><h3>A. Pengulangan pangkat dari finiteness</h3></summary>
  <p><strong>Catatan:</strong> Keberadaan pengulangan dipisahkan dari normalisasi kanonik. ID B28-15A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan setiap elemen semigrup hingga akhirnya periodik.</p>

  <h4>Poin bahasan</h4>
  <p>• Banyaknya elemen; • Dua pangkat sama; • Propagasi kesamaan</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ∣S∣=N, antara a¹,…,aᴺ⁺¹ ada aⁱ=aʲ dengan i kurang dari j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan pigeonhole pada N+1 nilai; gunakan B28-03E untuk aⁿ⁺ᵖ=aⁿ bagi n≥i,p=j−i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada min(3,x+y), pangkat1 ialah1,2,3,3,…; latihan pangkat2.</p>

  <h4>Batas Cakupan</h4>
  <p>Pigeonhole memberi satu periode sah, belum periode minimal.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-03E, B28-01C; Pemakai: B28-15B; Orientasi: tidak dinyatakan; Catatan: B28-03E; B28-01C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Indeks dan periode minimal</h3></summary>
  <p><strong>Catatan:</strong> Normal form ekor akan dipakai untuk idempoten. ID B28-15B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menjelaskan bentuk kanonik semigrup monogenik hingga.</p>

  <h4>Poin bahasan</h4>
  <p>• Indeks m; • Periode r; • Pemisahan praperiode; • Kriteria kesamaan pangkat</p>

  <h4>Definisi &amp; notasi</h4>
  <p>m terkecil dengan aᵐ berulang kemudian; r terkecil positif dengan aᵐ⁺ʳ=aᵐ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan m≤i kurang dari j kurang dari m+r dan d=j−i. Dari aⁱ=aʲ teruskan dengan t=m+kr−i≥0 untuk k besar; periodisitas r memberi aᵐ=aᵐ⁺ᵈ, bertentangan minimalitas r. Sebelum m tidak ada pengulangan; reduksi n≥m ke m+((n−m) mod r), sehingga kesamaan ekor tepat kesamaan residu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada ⟨a∣a³=a⟩, m=1,r=2 untuk pangkat positif; latihan monoid terpotong a=1 memberi m=3,r=1.</p>

  <h4>Batas Cakupan</h4>
  <p>m untuk pangkat positif, tidak memasukkan a⁰; pembuktian minimalitas harus lengkap, bukan hanya daftar.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-15A, B28-13D, B28-03A; Pemakai: B28-15C, B28-15D, B28-15E; Orientasi: tidak dinyatakan; Catatan: B28-15A; B28-13D; B28-03A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Idempoten dari kelipatan periode</h3></summary>
  <p><strong>Catatan:</strong> Formula k eksplisit menghindari slogan pangkat cukup besar. ID B28-15C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan adanya pangkat idempoten.</p>

  <h4>Poin bahasan</h4>
  <p>• Pilih k≥m; • Syarat r membagi k; • Kesamaan a²ᵏ=aᵏ</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil k kelipatan r dengan k≥m, e=aᵏ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena k,2k dalam ekor dan kongruen modulo r, e²=a²ᵏ=aᵏ=e; ini bukti existence tanpa invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Truncated a=1,m=3,r=1 memberi e=3; contoh a³=a memberi e=a²; latihan cek keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>k bukan selalu m atau r saja; harus memenuhi kedua syarat.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-15B, B28-03A, B28-01D; Pemakai: B28-15D, B28-16D; Orientasi: tidak dinyatakan; Catatan: B28-15B; B28-03A; B28-01D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Keunikan idempoten dalam pangkat satu elemen</h3></summary>
  <p><strong>Catatan:</strong> Kasus monoid dengan satu tambahan mencegah klaim uniqueness berlebihan. ID B28-15D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan setiap semigrup monogenik hingga punya satu idempoten.</p>

  <h4>Poin bahasan</h4>
  <p>• Larangan sebelum ekor; • Residu nol; • Identitas lokal ekor</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika aᵗ idempoten maka a²ᵗ=aᵗ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Equality t kurang dari 2t memaksa t≥m; kriteria kesamaan ekor memberi r membagi t; semua t demikian memberi kelas residu nol yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a³=a, hanya a² idempoten di pangkat positif; monoid juga memiliki1 global di luar pangkat positif; latihan jelaskan perbedaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Keunikan untuk ⟨a⟩sg, bukan seluruh S dan bukan selalu ⟨a⟩mon.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-15B, B28-15C, B28-03C; Pemakai: B28-15E, B28-18A; Orientasi: tidak dinyatakan; Catatan: B28-15B; B28-15C; B28-03C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Siklus ekor sebagai grup lokal</h3></summary>
  <p><strong>Catatan:</strong> Grup lokal digunakan hanya sebagai konsekuensi pangkat, bukan teori struktur umum. ID B28-15E; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan pangkat pada ekor membentuk grup dengan identitas lokal.</p>

  <h4>Poin bahasan</h4>
  <p>• Himpunan C ekor; • Residu modulo r; • Invers lokal</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C={aⁿ:n≥m}; e kelas residu0 modulo r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Produk sesuai penjumlahan residu, setiap residu punya wakil n≥m, invers pilih residu negatif; e netral hanya pada C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a³=a, C={a,a²} grup orde2 dengan identitas a²≠1 monoid; latihan truncated a=1 memberi singleton{3}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyatakan setiap elemen S unit pada identitas global.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-15B, B28-15D, B28-04D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-15B; B28-15D; B28-04D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 16: Relasi Green melalui ideal utama</h2></summary>
  <p><strong>Catatan:</strong> Relasi L,R,J,H mengukur ideal utama yang sama; witness kelipatan dan contoh kecil mengganti klaim klasifikasi struktur yang belum dibuktikan.</p>

  <details>
  <summary><h3>A. Preorder kelipatan kiri dan kanan</h3></summary>
  <p><strong>Catatan:</strong> Memberi saksi yang dapat diperiksa sebelum kelas ekuivalensi. ID B28-16A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menurunkan preorder dari inklusi ideal utama.</p>

  <h4>Poin bahasan</h4>
  <p>• S¹a⊆S¹b; • Saksi a=xb; • Refleksif transitif</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a≤L b iff S¹a⊆S¹b; a≤R b iff aS¹⊆bS¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena a∈S¹a, inklusi memberi a=xb; sebaliknya semua ya=yxb; refleksif pakai1, transitif kalikan saksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada N0 aditif, a≤L b iff a≥b secara urutan angka; latihan a=5,b=2.</p>

  <h4>Batas Cakupan</h4>
  <p>Orientasi inklusi dinyatakan, jangan menukar dengan urutan angka biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-11B, B28-02E; Pemakai: B28-16B; Orientasi: tidak dinyatakan; Catatan: B28-11B; B28-02E. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Relasi L dan R serta witness dua arah</h3></summary>
  <p><strong>Catatan:</strong> Orientasi left-zero diuji eksplisit agar L dan R tidak tertukar. ID B28-16B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan L,R relasi ekuivalensi.</p>

  <h4>Poin bahasan</h4>
  <p>• Equality ideal kiri; • Equality ideal kanan; • Dua saksi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a L b iff S¹a=S¹b; a R b iff aS¹=bS¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Equality himpunan memberi ekuivalensi; L iff a=xb,b=ya untuk x,y∈S¹, dan dual R; tulis kedua inklusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada left-zero dua elemen, S¹a=S sehingga L universal, tetapi aS¹={a} sehingga R diagonal; latihan right-zero.</p>

  <h4>Batas Cakupan</h4>
  <p>Jangan menyatakan L,R kongruensi dua sisi pada semigrup sebarang.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-16A, B28-01B; Pemakai: B28-16C, B28-16E, B28-16F; Orientasi: tidak dinyatakan; Catatan: B28-16A; B28-01B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Relasi J dan irisan H</h3></summary>
  <p><strong>Catatan:</strong> Hanya implikasi yang dibuktikan dipakai selanjutnya. ID B28-16C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mendefinisikan J,H tanpa memakai teorema struktur tambahan.</p>

  <h4>Poin bahasan</h4>
  <p>• Ideal dua sisi; • Irisan L∩R; • Implikasi H ke J</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a J b iff S¹aS¹=S¹bS¹; H=L∩R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>J ekuivalensi dari equality ideal; H irisan ekuivalensi; dari L atau R, kalikan ideal di sisi lain untuk memperoleh J.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada left-zero dua elemen, J universal dan H diagonal; latihan right-zero memberi H diagonal juga.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan H-class adalah grup tanpa idempoten dan theorem tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-16B, B28-11B, B28-10A; Pemakai: B28-16D, B28-16E, B28-16F; Orientasi: tidak dinyatakan; Catatan: B28-16B; B28-11B; B28-10A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Relasi Green pada monoid terpotong</h3></summary>
  <p><strong>Catatan:</strong> Contoh komutatif dipilih agar seluruh klaim dapat ditelusuri. ID B28-16D; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menghitung ideal dan kelas Green dari tabel.</p>

  <h4>Poin bahasan</h4>
  <p>• Ideal utama eksplisit; • Kelas singleton; • Komutasi menyamakan L dan R</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M={0,1,2,3},x*y=min(3,x+y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk a, ideal utama kiri/kanan/dua sisi adalah{a,…,3}; semua berbeda, sehingga L=R=J=H=Δ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan hitung empat ideal dan buktikan3 idempoten penyerap tetapi0 identitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Keberadaan idempoten tidak memaksa kelas Green nontrivial.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-16C, B28-15C, B28-11B; Pemakai: B28-18A; Orientasi: tidak dinyatakan; Catatan: B28-16C; B28-15C; B28-11B. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Relasi Green pada rectangular band</h3></summary>
  <p><strong>Catatan:</strong> Witness koordinat menjaga istilah baris/kolom tidak ambigu. ID B28-16E; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menghitung L,R,H,J pada produk left-zero dan right-zero.</p>

  <h4>Poin bahasan</h4>
  <p>• Produk (i,j)(k,l)=(i,l); • Kolom L; • Baris R</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B=I×J dengan I,J nonkosong; ideal kiri I×{j}, kanan{i}×J.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan seluruh pengali untuk menghasilkan tepat ideal tersebut; ideal dua sisi B, jadi J universal dan H diagonal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk I=J={0,1},(0,0) L (1,0) tetapi tidak R; latihan daftar empat kelas H.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memanggil theorem klasifikasi semua band; contoh ini eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-07A, B28-16B, B28-16C; Pemakai: B28-17C; Orientasi: B28-17C; Catatan: B28-07A; B28-16B; B28-16C; B28-17C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>F. Transfer kiri-kanan melalui semigrup lawan</h3></summary>
  <p><strong>Catatan:</strong> Uji dualitas menutup bab tanpa menambah theorem Green yang tidak dibangun. ID B28-16F; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mengecek dualitas L dan R serta membatasi kesimpulan.</p>

  <h4>Poin bahasan</h4>
  <p>• Ideal pada Sᵒᵖ; • Pertukaran L dan R; • J dan H tetap</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L pada Sᵒᵖ sama dengan R pada S, dan sebaliknya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan x⋆a=ax sehingga ideal kiri lawan ialah ideal kanan asal; deduksi J,H tidak berubah sebagai relasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan cocokkan left-zero dengan right-zero dan hasil rectangular band setelah membalik koordinat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyimpulkan L=R di S hanya karena keduanya saling dual.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-07D, B28-16B, B28-16C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-07D; B28-16B; B28-16C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 17: Band, semilattice, dan urutan intrinsik</h2></summary>
  <p><strong>Catatan:</strong> Band yang komutatif menghasilkan meet dari perkalian; contoh nonkomutatif menunjukkan mengapa komutativitas diperlukan.</p>

  <details>
  <summary><h3>A. Band komutatif sebagai semilattice</h3></summary>
  <p><strong>Catatan:</strong> Membatasi overlap dengan buku kisi lewat fokus perkalian. ID B28-17A; peran fondasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membedakan band dari semilattice perkalian.</p>

  <h4>Poin bahasan</h4>
  <p>• Semua elemen idempoten; • Komutasi wajib; • Perkalian meet</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Band semigrup dengan x²=x; semilattice perkalian band komutatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tiga hukum asosiatif, idempoten, komutatif secara terpisah; beri model irisan subset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X) dengan ∩ adalah semilattice; left-zero dua elemen band bukan semilattice; latihan ∪ pada P({1,2}).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim semua band komutatif atau semua semilattice memiliki identitas.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-01D, B28-01B; Pemakai: B28-17B, B28-17C, B28-17E; Orientasi: tidak dinyatakan; Catatan: B28-01D; B28-01B; Buku33 sebagai pemilik teori urutan lanjut. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Urutan x≤y iff xy=x</h3></summary>
  <p><strong>Catatan:</strong> Semua aksioma urutan diturunkan, bukan dipinjam dari Buku33. ID B28-17B; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan urutan parsial dan meet dari perkalian.</p>

  <h4>Poin bahasan</h4>
  <p>• Refleksif idempoten; • Antisimetri komutatif; • Transitivitas relasi; • Greatest lower bound</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada semilattice, definisikan x≤y iff xy=x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Refleksif x²=x; dua arah memberi x=xy=yx=y; transitif xz=(xy)z=x(yz)=xy=x; xy lower bound, dan t≤x,y⇒t(xy)=(tx)y=ty=t.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada P({1,2}) dengan∩, urutan ialah inklusi; latihan dengan∪ menghasilkan inklusi terbalik.</p>

  <h4>Batas Cakupan</h4>
  <p>Antisimetri memakai komutativitas; contoh left-zero membuat xy=x untuk semua x,y.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-17A, B28-01D; Pemakai: B28-17D, B28-18E; Orientasi: tidak dinyatakan; Catatan: B28-17A; B28-01D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Rectangular band sebagai counterexample terstruktur</h3></summary>
  <p><strong>Catatan:</strong> Peran subbab adalah hukum band, berbeda dari ideal Green Bab16. ID B28-17C; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan band dapat jauh dari komutatif.</p>

  <h4>Poin bahasan</h4>
  <p>• Asosiativitas koordinat; • Idempotensi pasangan; • Identitas xyx=x</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada I×J, (i,j)(k,l)=(i,l).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kedua pengelompokan triple bernilai(i,n); setiap(i,j)²=(i,j), dan xyx=x; komutasi gagal jika koordinat memberi hasil berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan dua baris dan dua kolom,(0,0)(1,1)=(0,1)≠(1,0); latihan tunjuk tidak ada identitas bila keduanya lebih dari 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Ini satu keluarga contoh, bukan klasifikasi seluruh band.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-07A, B28-16E, B28-17A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-07A; B28-16E; B28-17A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Homomorfisme semilattice menjaga meet</h3></summary>
  <p><strong>Catatan:</strong> Counterexample finite menjaga arah implikasi. ID B28-17D; peran inti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menghubungkan peta perkalian dengan urutan.</p>

  <h4>Poin bahasan</h4>
  <p>• Pelestarian meet; • Monotonisitas peta; • Monoton belum cukup</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f:E→F homomorfisme semilattice berarti f(xy)=f(x)f(y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari xy=x peroleh f(x)f(y)=f(x), jadi monoton; untuk converse berikan counterexample monoton yang tidak menjaga meet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada P({1,2}) ke{0,1} dengan meet min, f(∅)=0 dan f(A)=1 bila A≠∅ monoton tetapi f({1}∩{2})=0≠1.</p>

  <h4>Batas Cakupan</h4>
  <p>Monoton saja bukan homomorfisme; tidak membahas semua adjungsi poset.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-17B, B28-06A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-17B; B28-06A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Quotient band dan semilattice</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan quotient pada keluarga band, bukan menyalin bukti umum Bab9. ID B28-17E; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan hukum idempoten dan komutatif diwarisi quotient.</p>

  <h4>Poin bahasan</h4>
  <p>• Identitas polinomial; • Perhitungan kelas; • Contoh quotient</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ρ kongruensi pada band E; quotient tetap band, dan semilattice tetap semilattice.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>[x]²=[x²]=[x]; jika xy=yx maka[x][y]=[y][x]; converse tidak dipaksakan pada sumber.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada P({1,2}), AρB iff status1∈A sama, quotient dua kelas dengan meet; latihan cek kompatibilitas dan tabel.</p>

  <h4>Batas Cakupan</h4>
  <p>Kongruensi tetap harus kompatibel; arbitrary partisi semilattice tidak otomatis sah.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-09A, B28-09E, B28-17A; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-09A; B28-09E; B28-17A. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis struktur satu operasi</h2></summary>
  <p><strong>Catatan:</strong> Evaluasi akhir meminta sertifikat aksioma, peta, quotient dan batas theorem pada kasus lengkap; tidak membuka automata atau wilayah buku lain.</p>

  <details>
  <summary><h3>A. Dossier monoid penjumlahan terpotong</h3></summary>
  <p><strong>Catatan:</strong> Dossier lintas bab menuntut argumen, bukan mengulang tabel saja. ID B28-18A; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menggabungkan struktur, ideal, dan kelas Green pada satu model.</p>

  <h4>Poin bahasan</h4>
  <p>• Asosiativitas min; • Unit dan idempoten; • Quotient ideal; • Perbedaan dengan modulo k</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mk={0,…,k},x*y=min(k,x+y), k≥1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan (x*y)*z=min(k,x+y+z); identitas0, unit hanya0, idempoten0,k; ideal utama a={a,…,k}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil k=3, I={2,3}; latihan buat quotient Rees dan peta q serta periksa kernel relasinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Formula untuk k≥1; k=0 terpisah trivial; bukan aritmetika modulo k.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-11D, B28-16D, B28-04D, B28-15D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-11D; B28-16D; B28-04D; B28-15D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>B. Dossier presentasi ke transformasi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa rangkaian universal property dalam satu diagram. ID B28-18B; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca memverifikasi peta dari presentasi idempoten ke monoid fungsi.</p>

  <h4>Poin bahasan</h4>
  <p>• Generator sebagai konstanta; • Pemenuhan relasi; • Citra dan kernel</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P=⟨a∣a²=a⟩, X={0,1}, α(a)=c₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>c₀²=c₀ memberi peta P→T(X); dua kelas1,a dipetakan id,c₀ yang berbeda, sehingga injektif dan citra{id,c₀}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan pilihα(a)=id lalu hitung kernel universal; jelaskan perubahan citra.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim peta onto seluruh T(X); peta unital wajib1↦id.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-13B, B28-13C, B28-14B, B28-09D; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-13B; B28-13C; B28-14B; B28-09D. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>C. Counterexample untuk penghapusan hipotesis</h3></summary>
  <p><strong>Catatan:</strong> Audit hipotesis adalah capaian tersendiri, bukan daftar kesalahan generik. ID B28-18C; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menunjukkan syarat mana yang gagal pada tiga klaim terlalu kuat.</p>

  <h4>Poin bahasan</h4>
  <p>• Cancellative tak hingga; • Identitas sepihak; • Partisi nonkongruensi</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Counterexample membantah implikasi dengan premis benar dan konklusi salah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap klaim, tulis premis, verifikasi, lalu saksi kegagalan; jangan memakai satu contoh yang premisnya juga gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>N0 menolak cancellative⇒grup; left-zero menolak identitas kanan⇒monoid; partisi truncated menolak ekuivalensi⇒kongruensi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyebut ketiganya kesalahan theorem yang telah dibatasi benar.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-04B, B28-02A, B28-08C; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-04B; B28-02A; B28-08C. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>D. Uji diagram quotient dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Formula eksplisit menguji orientasi containment kongruensi. ID B28-18D; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca membuktikan quotient bertahap pada contoh aritmetika.</p>

  <h4>Poin bahasan</h4>
  <p>• Mod6 lalu mod3; • Peta kelas ke kelas; • Kernel target</p>

  <h4>Definisi &amp; notasi</h4>
  <p>q6:N0→Z/6Z, h:[n]6↦[n]3, ρ3 memuatρ6.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bebas wakil karena6 membagi selisih mengakibatkan3 membagi selisih; h onto, kernel pasangan kelas dengan residu mod3 sama, quotient oleh kernel≅Z/3Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung h([5]6)=[2]3; latihan tunjuk peta balik [n]3↦[n]6 tidak bebas wakil memakai0 dan3.</p>

  <h4>Batas Cakupan</h4>
  <p>Grup aditif residue dipakai hanya sebagai monoid contoh, bukan mengulang teorema grup.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-10E, B28-09D, B28-08F; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-10E; B28-09D; B28-08F. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
  <details>
  <summary><h3>E. Peta batas cakupan dan kesiapan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Penutup mengunci kepemilikan topik, bukan janji theorem lanjutan. ID B28-18E; peran uji.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca menentukan materi yang dapat dipakai tanpa mengambil wilayah buku lain.</p>

  <h4>Poin bahasan</h4>
  <p>• Struktur tanpa invers; • Bekal multilinear berbeda; • Batas automata</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sertifikat kesiapan: definisi struktur, domain peta, kompatibilitas quotient, dan hipotesis hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan tugas: perkalian tuple milik konstruksi bebas di sini, pengenalan bahasa bukan; komposisi fungsi bukan teori orbit grup; ideal semigrup bukan ideal ring.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan jelaskan mengapa tensor Buku29 memerlukan bilinearitas tambahan, bukan konsekuensi monoid bebas; rujuk judul resmi Buku29 saja.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengajarkan tensor, representasi grup, kisi umum atau implementasi automata; buku ini hanya satu operasi asosiatif.</p>

  <h4>Keterkaitan</h4>
  <p>Alat: B28-12D, B28-14D, B28-17B; Pemakai: tidak dinyatakan; Orientasi: tidak dinyatakan; Catatan: B28-12D; B28-14D; B28-17B; Buku29–33 dan cabang Diskrit/Ilmu Komputer sebagai orientasi. Sumber: John M. Howie, Fundamentals of Semigroup Theory (1995), Bab 1.</p>

</details>
</details>
