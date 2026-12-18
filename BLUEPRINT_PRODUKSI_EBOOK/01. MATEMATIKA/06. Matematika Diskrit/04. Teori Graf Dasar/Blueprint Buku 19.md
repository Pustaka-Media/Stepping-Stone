<h1>Isomorfisme Graf dan Keterhubungan</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> isomorfisme graf sederhana (bijeksi pelestari ketetanggaan, relasi ekuivalensi, automorfisme, komplemen graf), syarat perlu dan invarian isomorfisme, pemeriksaan isomorfisme graf kecil hingga 3-reguler, kaitan isomorfisme dengan matriks adjasensi dan matriks permutasi, keterhubungan dasar (jalan, jejak, lintasan, jarak, ketaksamaan segitiga), komponen terhubung, graf tak terhubung dan batas sisi, simpul pemutus (cut-vertex), sisi pemutus (jembatan), konektivitas simpul dan sisi (ketaksamaan Whitney), eksentrisitas, jari-jari, pusat, dan diameter graf, analisis kesalahan umum, latihan berjenjang, soal cerita jaringan terputus, taksiran batas komponen, gabungan isomorfisme-keterhubungan, serta kajian kasus jaringan listrik desa. Definisi dasar graf menjadi milik Buku 17; representasi matriks dan daftar ketetanggaan menjadi milik Buku 18; jalur serta sirkuit Euler dan Hamilton menjadi milik Buku 20–21; graf planar menjadi milik Buku 22; pewarnaan graf menjadi milik Buku 23; teori konektivitas lanjut (jenjang S2) berada di luar buku ini.</p>

<details>
<summary><h2>Bab 1: Gagasan isomorfisme</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun intuisi bahwa dua gambar graf yang tampak berbeda bisa jadi merupakan struktur relasi identik jika simpulnya dilabel ulang dengan benar.</p>
  <details>
  <summary><h3>A. Dua gambar berbeda untuk satu struktur relasi yang sama</h3></summary>
  <p><strong>Catatan:</strong> Posisi titik dan kelengkungan garis di bidang gambar tidak mengubah siapa bertetangga dengan siapa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat struktural graf (ketetanggaan) dari sifat visual gambar (koordinat, panjang garis, persilangan semu).</p>
  <h4>Poin bahasan</h4><p>Perbandingan dua tata letak graf lintasan dan graf siklus; pergeseran titik tanpa memutus sisi; pengertian graf sebagai relasi abstrak bukan lukisan geometri.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf sederhana G = (V, E) hanya ditentukan oleh himpunan simpul V dan pasangan tak berurut sisi E ⊆ { {u, v} : u, v ∈ V, u ≠ v }, tanpa koordinat bidang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji visual awal: periksa daftar pasangan bertetangga kedua gambar; bila garis hanya melengkung atau berpindah posisi tanpa memutus sambungan, kedua gambar mewakili graf yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf siklus C₄ dapat digambar sebagai bujur sangkar maupun sebagai bentuk kupu-kupu (dua sisi menyilang di tengah tanpa simpul perpotongan). Keduanya memiliki 4 simpul berderajat 2 yang saling terhubung melingkar. Latihan: gambar dua tata letak berbeda untuk graf lintasan P₅ dan graf bintang K₁,₄.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas graf sederhana tak berarah; tata letak planar bebas silang merupakan kajian khusus Buku 22.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan definisi simpul-sisi pada Buku 17 dan menjadi pintu masuk definisi formal isomorfisme di Bab 1B. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik persilangan dua sisi pada gambar otomatis merupakan simpul baru.</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal fungsi bijeksi pelestari ketetanggaan</h3></summary>
  <p><strong>Catatan:</strong> Dua graf dinyatakan isomorfik apabila terdapat pemetaan satu-satu dan pada antar-simpul yang mempertahankan seluruh sisi dan bukan-sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dan memeriksa syarat definisi formal isomorfisme f: V(G) → V(H) pada graf sederhana.</p>
  <h4>Poin bahasan</h4><p>Syarat bijeksi (injektif dan surjektif); syarat pelestarian ketetanggaan dua arah (jika dan hanya jika); makna notasi G ≅ H.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf sederhana G = (V₁, E₁) dan H = (V₂, E₂) disebut isomorfik (G ≅ H) jika ada bijeksi f: V₁ → V₂ sehingga untuk setiap u, v ∈ V₁ berlaku {u, v} ∈ E₁ ↔ {f(u), f(v)} ∈ E₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian G ≅ H: (1) definisikan pemetaan eksplisit f untuk setiap simpul V₁, (2) pastikan f bijektif (tidak ada dua simpul dipetakan ke target sama dan semua simpul V₂ tercapai), (3) cocokkan seluruh pasangan bertetangga dan tak bertetangga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada G dengan sisi {a,b}, {b,c} dan H dengan sisi {1,2}, {2,3}, tetapkan f(a)=1, f(b)=2, f(c)=3. Semua 2 sisi dan 1 bukan-sisi ({a,c} ↔ {1,3}) cocok, sehingga G ≅ H. Latihan: tentukan bijeksi f yang valid antara graf lintasan pada {p,q,r,s} dan {1,2,3,4} dengan urutan sisi berbeda.</p>
  <h4>Batas Cakupan</h4><p>Untuk graf berarah atau graf ganda (multigraf), diperlukan pelestarian arah atau multiplisitas sisi yang hanya disinggung ringkas sebagai catatan perbandingan.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan logika bagi seluruh teknik pengujian di Bab 2 sampai Bab 4. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa implikasi satu arah ({u,v} ∈ E₁ → {f(u),f(v)} ∈ E₂) tanpa mengecek apakah H memiliki sisi tambahan.</p>
  </details>
  <details>
  <summary><h3>C. Isomorfisme sebagai relasi ekuivalensi pada kelas graf</h3></summary>
  <p><strong>Catatan:</strong> Sifat refleksif, simetris, dan transitif memungkinkan kita mengelompokkan seluruh graf menjadi kelas-kelas struktur identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dan memanfaatkan tiga sifat relasi ekuivalensi dari isomorfisme graf.</p>
  <h4>Poin bahasan</h4><p>Refleksif (G ≅ G lewat pemetaan identitas); simetris (G ≅ H → H ≅ G lewat invers f⁻¹); transitif (G ≅ H dan H ≅ K → G ≅ K lewat komposisi g ∘ f).</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi ≅ pada himpunan semua graf berhingga merupakan relasi ekuivalensi karena memenuhi sifat refleksif, simetris, dan transitif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membalik arah bukti isomorfisme dari H ke G gunakan f⁻¹; untuk menghubungkan tiga graf berurutan susun komposisi (g ∘ f)(v) = g(f(v)).</p>
  <h4>Contoh &amp; latihan</h4><p>Terdapat tepat 4 kelas isomorfisme graf sederhana pada 3 simpul (0, 1, 2, dan 3 sisi), walaupun ada 2³ = 8 graf berlabel berbeda. Latihan: buktikan bahwa jika f isomorfisme G → H, maka f⁻¹ merupakan isomorfisme H → G.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori grup abstrak atau kelas ekuivalensi tak berhingga.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konsep 'sampai pada isomorfisme' (up to isomorphism) yang dipakai saat mengklasifikasi graf di Bab 3. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan cacah graf berlabel (2^(C(n,2))) dengan cacah graf tak berlabel (kelas isomorfisme).</p>
  </details>
  <details>
  <summary><h3>D. Automorfisme: simetri internal pada satu graf</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan isomorfisme dari graf ke dirinya sendiri menyingkap seluruh simetri struktur graf tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dan menghitung contoh sederhana automorfisme pada graf lintasan, bintang, siklus, dan graf lengkap.</p>
  <h4>Poin bahasan</h4><p>Pengertian automorfisme f: V(G) → V(G); automorfisme identitas; contoh cermin dan rotasi pada siklus Cₙ.</p>
  <h4>Definisi &amp; notasi</h4><p>Automorfisme graf G adalah isomorfisme dari G ke dirinya sendiri; himpunan semua automorfisme membentuk struktur Aut(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyak cara melabel ulang simpul G tanpa mengubah daftar sisinya: misal pada lintasan Pₙ (n ≥ 2) hanya ada 2 (identitas dan balik urutan).</p>
  <h4>Contoh &amp; latihan</h4><p>Graf lengkap Kₙ memiliki n! automorfisme karena setiap permutasi simpul mempertahankan ketetanggaan. Siklus C₄ memiliki 8 automorfisme (4 rotasi dan 4 pencerminan). Latihan: tentukan banyak automorfisme pada graf bintang K₁,₃ dan lintasan P₄.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan teori grup Aut(G) tingkat lanjut (teorema Frucht, graf vertex-transitive) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa sebuah pasangan graf isomorfik bisa memiliki lebih dari satu bijeksi f yang sah. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila dua graf isomorfik, bijeksi f di antara keduanya pasti tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Isomorfisme pada graf komplemen</h3></summary>
  <p><strong>Catatan:</strong> Dua graf sederhana isomorfik tepat ketika graf komplemennya (tempat seluruh sisi dan bukan-sisi ditukar) juga isomorfik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan graf komplemen Ḡ dan H̄ untuk menyederhanakan pemeriksaan isomorfisme pada graf yang sangat padat.</p>
  <h4>Poin bahasan</h4><p>Definisi komplemen graf sederhana; bukti G ≅ H ↔ Ḡ ≅ H̄ menggunakan bijeksi f yang sama; penghematan pemeriksaan pada graf hampir lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Komplemen graf sederhana G = (V, E) adalah Ḡ = (V, E') dengan {u, v} ∈ E' ↔ {u, v} ∉ E untuk setiap u ≠ v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kedua graf memiliki banyak sisi (mendekati C(n,2)), bentuk komplemennya masing-masing lalu uji isomorfisme pada Ḡ dan H̄ yang jauh lebih jarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua graf ber-6 simpul yang masing-masing punya 12 sisi cukup diperiksa komplemennya yang hanya punya C(6,2) − 12 = 3 sisi. Latihan: buktikan bahwa jika Ḡ berupa dua segitiga saling lepas (2K₃), maka G pasti isomorfik dengan K₃,₃.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk graf sederhana tanpa gelung (loop) dan tanpa sisi ganda.</p>
  <h4>Keterkaitan</h4><p>Mempercepat klasifikasi graf padat pada Bab 3 dan latihan Bab 13. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gelung (sisi dari simpul ke dirinya sendiri) saat membentuk graf komplemen.</p>
  </details>
  <details>
  <summary><h3>F. Peran isomorfisme dalam pemodelan molekul dan jaringan</h3></summary>
  <p><strong>Catatan:</strong> Di luar teori murni, uji isomorfisme menjawab apakah dua topologi jaringan atau dua struktur ikatan molekul benar-benar berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali penerapan praktis isomorfisme dalam kimia organik sederhana, desain jaringan, dan deteksi duplikasi.</p>
  <h4>Poin bahasan</h4><p>Isomer struktur dalam kimia sebagai graf tak isomorfik berderajat sama; normalisasi topologi jaringan komputer; alasan mengapa uji cepat untuk n besar sangat menantang.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua model jaringan disebut bertopologi identik bila dan hanya jika graf abstraknya isomorfik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Abaikan nama server atau koordinat peta geografis saat membandingkan rancangan dua jaringan; fokus pada daftar tautan antar-simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Butana (rantai P₄) dan isobutana (bintang K₁,₃) sama-sama memiliki 4 simpul atom karbon dan 3 ikatan C–C, tetapi keduanya tidak isomorfik karena derajat maksimumnya 2 versus 3. Latihan: sebutkan dua skenario dunia nyata lain di mana pergantian label simpul tidak mengubah perilaku sistem.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma pemrograman canggih pengenalan pola kimia seperti Morgan/InChI.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks nyata sebelum membedah syarat perlu isomorfisme di Bab 2. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua skema jaringan dengan jumlah server dan kabel sama pasti memiliki ketahanan yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Syarat perlu isomorfisme</h2></summary>
<p><strong>Catatan:</strong> Bab kedua membahas invariansi graf: sifat-sifat yang wajib sama jika dua graf isomorfik, sehingga ketidakcocokan satu saja langsung menggugurkan isomorfisme.</p>
  <details>
  <summary><h3>A. Jumlah simpul dan jumlah sisi</h3></summary>
  <p><strong>Catatan:</strong> Dua saringan paling cepat dan murah: jika |V(G)| ≠ |V(H)| atau |E(G)| ≠ |E(H)|, graf pasti tidak isomorfik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan jumlah simpul (orde) dan jumlah sisi (ukuran) sebagai tahap eliminasi pertama.</p>
  <h4>Poin bahasan</h4><p>Pengawetan kardinalitas oleh bijeksi f; bukti |E(G)| = |E(H)| dari pemetaan satu-satu pasangan sisi; batas bahwa kesamaan |V| dan |E| belum menjamin isomorfisme.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G ≅ H, maka |V(G)| = |V(H)| dan |E(G)| = |E(H)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |V| dan |E| pada kedua graf; bila salah satu berbeda, segera simpulkan G ≇ H dengan menyebutkan angkanya. Bila sama, lanjutkan ke barisan derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf C₄ (|V|=4, |E|=4) dan graf segitiga berekor (|V|=4, |E|=4) lolos uji awal ini, sedangkan K₁,₃ (|V|=4, |E|=3) langsung tereliminasi terhadap C₄. Latihan: buat pasangan graf 5 simpul yang memiliki jumlah sisi sama (5 sisi) tetapi tidak isomorfik.</p>
  <h4>Batas Cakupan</h4><p>Syarat perlu saja, bukan syarat cukup.</p>
  <h4>Keterkaitan</h4><p>Menjadi filter tahap 1 sebelum seluruh pengujian lebih dalam di Bab 2B–2E. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan G ≅ H hanya karena kedua graf memiliki jumlah simpul dan sisi yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Barisan derajat (degree sequence) terurut</h3></summary>
  <p><strong>Catatan:</strong> Karena isomorfisme mempertahankan semua tetangga setiap simpul, derajat simpul f(v) wajib tepat sama dengan derajat v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun barisan derajat menurun dari kedua graf dan membandingkannya posisi demi posisi.</p>
  <h4>Poin bahasan</h4><p>Bukti deg_G(v) = deg_H(f(v)); pengurutan barisan derajat; contoh klasik dua graf berbeda yang memiliki barisan derajat identik.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan derajat graf G adalah daftar derajat semua simpulnya yang diurutkan tak menaik (d₁ ≥ d₂ ≥ … ≥ dₙ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat derajat tiap simpul di G dan H; urutkan keduanya dari besar ke kecil; periksa jumlah derajat (wajib genap = 2|E| sebagai cek hitung); bandingkan setiap entri.</p>
  <h4>Contoh &amp; latihan</h4><p>Butana (P₄) berbarisan derajat (2, 2, 1, 1), sedangkan isobutana (K₁,₃) berbarisan derajat (3, 1, 1, 1); langsung terbukti tidak isomorfik. Sebaliknya, C₆ dan 2K₃ sama-sama berbarisan (2, 2, 2, 2, 2, 2). Latihan: uji barisan derajat dua graf 6 simpul ber-6 sisi untuk menentukan apakah keduanya langsung gugur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema Havel–Hakimi untuk membangun graf dari barisan derajat.</p>
  <h4>Keterkaitan</h4><p>Memakai rumus jabat tangan dari Buku 17 sebagai cek aritmetika barisan derajat. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurutkan barisan derajat sebelum membandingkan atau salah menghitung jumlah derajat ganjil.</p>
  </details>
  <details>
  <summary><h3>C. Keberadaan dan banyaknya siklus dengan panjang tertentu</h3></summary>
  <p><strong>Catatan:</strong> Dua graf isomorfik wajib memiliki jumlah segitiga (C₃), segiempat (C₄), dan siklus terpendek (girth) yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantah isomorfisme pada dua graf berbarisan derajat sama dengan menghitung panjang siklus kecil.</p>
  <h4>Poin bahasan</h4><p>Pengawetan siklus Cₖ oleh bijeksi; penggunaan segitiga (C₃) sebagai pembeda paling cepat; pengertian girth (panjang siklus terpendek).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G ≅ H, maka untuk setiap k ≥ 3, banyaknya subgraf siklus Cₖ pada G sama dengan pada H, dan girth(G) = girth(H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah kedua graf punya segitiga C₃; jika sama, lanjut cek C₄ atau C₅ atau hitung panjang siklus terpendek pada masing-masing graf.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf C₆ (satu siklus 6, girth 6) dan 2K₃ (dua segitiga saling lepas, girth 3) memiliki barisan derajat identik (2,2,2,2,2,2), tetapi langsung terbukti tak isomorfik lewat jumlah segitiga (0 vs 2). Latihan: bedakan dua graf 3-reguler pada 6 simpul (K₃,₃ vs prisma segitiga) menggunakan segitiga.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai penghitungan siklus kecil manual (C₃–C₆), bukan algoritma enumerasi siklus besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat pembeda utama ketika barisan derajat gagal di Bab 2B. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung siklus ganda (melewati arah sebaliknya) sehingga satu segitiga terhitung dua kali.</p>
  </details>
  <details>
  <summary><h3>D. Invariansi ketetanggaan antar-simpul berderajat khusus</h3></summary>
  <p><strong>Catatan:</strong> Bahkan bila semua jumlah siklus kecil sama, pola siapa bertetangga dengan simpul berderajat tertentu tetap harus sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah simpul berderajat maksimum/minimum pada kedua graf memiliki daftar derajat tetangga yang serupa.</p>
  <h4>Poin bahasan</h4><p>Invariansi profil derajat tetangga; contoh graf berbarisan derajat identik di mana pada G dua simpul berderajat 3 saling bertetangga sedangkan pada H tidak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f: V(G) → V(H) isomorfisme dan u ~ v di G, maka deg_H(f(u)) = deg_G(u) dan deg_H(f(v)) = deg_G(v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokus pada simpul berderajat paling langka (misal simpul derajat 3 atau derajat 1); catat derajat seluruh tetangganya; bandingkan kedua himpunan/multiset derajat tetangga tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua graf 6 simpul dengan barisan derajat (3, 3, 2, 2, 1, 1) dapat dibedakan bila di G kedua simpul berderajat 3 bertetangga langsung sedangkan di H dipisahkan oleh simpul berderajat 2. Latihan: gunakan profil derajat tetangga simpul berderajat 3 untuk membedakan dua graf 6 simpul serupa.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma penyempurnaan warna Weisfeiler–Lehman secara umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi strategi penentu saat mencari kandidat bijeksi f pada Bab 3. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa derajat simpul v sendiri tanpa memperhatikan derajat tetangga-tetangganya.</p>
  </details>
  <details>
  <summary><h3>E. Keterhubungan, jumlah komponen, dan keberadaan titik potong</h3></summary>
  <p><strong>Catatan:</strong> Struktur keterhubungan global tidak pernah berubah oleh pelabelan ulang simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan jumlah komponen terhubung dan ada-tidaknya simpul pemutus sebagai invarian graf.</p>
  <h4>Poin bahasan</h4><p>Pengawetan lintasan u–v oleh isomorfisme; jumlah komponen terhubung sebagai invarian; ukuran tiap komponen sebagai multiset invarian.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G ≅ H, maka keduanya memiliki jumlah komponen terhubung sama, ukuran komponen (diurutkan) sama, serta jumlah simpul pemutus dan jembatan sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung komponen masing-masing graf; jika sama-sama terhubung, hitung apakah ada simpul yang bila dihapus memutus graf.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf C₆ (1 komponen) langsung terbukti tak isomorfik dengan 2K₃ (2 komponen) tanpa perlu menghitung siklus. Latihan: periksa dua graf 7 simpul berbarisan (2,2,2,2,2,2,2) dengan struktur C₇ versus C₃ ∪ C₄.</p>
  <h4>Batas Cakupan</h4><p>Teori mendalam tentang keterhubungan dan titik potong sendiri menjadi fokus penuh Bab 5 sampai Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung paruh pertama buku (isomorfisme) ke paruh kedua (keterhubungan). Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa dua graf sama-sama tak terhubung tetap harus memiliki daftar ukuran komponen yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Memeriksa isomorfisme kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ketiga melatih langkah sistematis untuk membuktikan apakah dua graf berukuran 4 hingga 8 simpul benar-benar isomorfik (bukan sekadar lolos invarian).</p>
  <details>
  <summary><h3>A. Daftar periksa berurutan sebelum mencoba memetakan simpul</h3></summary>
  <p><strong>Catatan:</strong> Jangan pernah langsung menebak permutasi n! sebelum menyaring dengan invarian cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur baku empat tahap untuk memangkas kandidat pemetaan simpul.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: cek |V| dan |E|. Tahap 2: cek barisan derajat. Tahap 3: cek jumlah komponen dan siklus kecil. Tahap 4: kelompokkan simpul berdasarkan derajat dan profil tetangga.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya permutasi naif adalah n!; pengelompokan kelas simpul (n₁, n₂, …, n_k) memangkasnya menjadi n₁!·n₂!·…·n_k!.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tabel partisi simpul untuk G dan H berdasarkan (derajat, derajat tetangga); pasangkan hanya simpul yang berasal dari kelompok identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf 6 simpul berbarisan (5, 3, 2, 2, 1, 1), alih-alih 6! = 720 permutasi, hanya tersisa 1!·1!·2!·2! = 4 kandidat bijeksi. Latihan: hitung reduksi kandidat permutasi untuk graf 7 simpul berbarisan (4, 3, 3, 2, 2, 1, 1).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan manual praktis untuk graf kecil (n ≤ 8).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh invarian Bab 2 ke dalam alur kerja nyata. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencoba seluruh permutasi secara acak tanpa mengelompokkan berdasarkan derajat terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi graf sederhana berorde 4 dan pembandingannya</h3></summary>
  <p><strong>Catatan:</strong> Seluruh graf sederhana pada 4 simpul terbagi menjadi tepat 11 kelas isomorfisme yang berguna sebagai kosakata pola dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali dan mengklasifikasi graf sederhana pada 4 simpul berdasarkan jumlah sisi (0 sampai 6).</p>
  <h4>Poin bahasan</h4><p>Pengelompokan menurut |E| = 0,1,2,3,4,5,6; pasangan komplemen (misal K₁,₃ ↔ K₃ ∪ K₁, C₄ ↔ 2K₂); pengenalan graf P₄ sebagai graf swa-komplemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya kelas isomorfisme graf sederhana pada n = 1, 2, 3, 4 berturut-turut ialah 1, 2, 4, dan 11.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun daftar dari sisi 0 hingga 3, lalu cukup ambil komplemen masing-masing untuk mendapatkan daftar sisi 6 hingga 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk |E| = 3 pada 4 simpul terdapat tepat 3 kelas tak isomorfik: lintasan P₄ (2,2,1,1), bintang K₁,₃ (3,1,1,1), dan segitiga plus titik terisolasi K₃ ∪ K₁ (2,2,2,0). Latihan: tentukan komplemen dari masing-masing ketiga graf tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus umum penghitungan Pólya untuk jumlah graf tak berlabel berorde besar.</p>
  <h4>Keterkaitan</h4><p>Menjadikan P₄, C₄, K₄, dan K₁,₃ sebagai balok pengenalan cepat di Bab 13. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung graf 4 simpul ber-3 sisi hanya 2 jenis karena melupakan kasus simpul terisolasi K₃ ∪ K₁.</p>
  </details>
  <details>
  <summary><h3>C. Menyusun bijeksi f dengan pelacakan maju (constraint propagation)</h3></summary>
  <p><strong>Catatan:</strong> Begitu satu simpul unik dikunci ke pasangannya, seluruh tetangganya langsung mengerucut ke sedikit pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun pemetaan f secara runtut layaknya mengisi teka-teki logika dan memverifikasi setiap sisi.</p>
  <h4>Poin bahasan</h4><p>Pemilihan simpul jangkar unik (derajat unik atau profil unik); penentuan gambar tetangga-tetangganya; pemeriksaan balik bila menemui kontradiksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan parsial sah bila mempertahankan ketetanggaan dan bukan-ketetanggaan pada seluruh simpul yang sudah ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci satu simpul berprofil unik v → w; paksa tetangga v dipetakan ke tetangga w; ulangi langkah hingga seluruh V terpetakan; uji ulang seluruh daftar sisi E.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf P₅ dengan simpul (a–b–c–d–e) dan (1–2–3–4–5) tersusun acak, kunci simpul pusat c (satu-satunya simpul berderajat 2 yang bertetangga dengan dua simpul berderajat 2) ke simpul pusat pada graf kedua, lalu kembangkan ke kedua ujungnya. Latihan: bangun bijeksi antara dua gambar graf ber-5 simpul berbentuk 'rumah' (C₄ dengan satu segitiga menempel).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penalaran manual terstruktur; algoritma pencocokan graf skala besar (VF2/nauty) di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melatih ketepatan verifikasi formal definisi Bab 1B. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan f untuk semua simpul lalu lupa mengecek apakah ada sisi yang hilang atau bertambah pada pasangan tak bertetangga.</p>
  </details>
  <details>
  <summary><h3>D. Menguji pasangan graf yang sama-sama reguler (contoh C₆ dan prisma)</h3></summary>
  <p><strong>Catatan:</strong> Pada graf reguler di mana semua simpul berderajat sama, pembeda harus dicari dari siklus dan jarak antar-simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan isomorfisme pada graf kecil yang seluruh simpulnya berderajat identik.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik: dua graf 3-reguler pada 6 simpul (K₃,₃ bipartit tanpa segitiga vs prisma segitiga yang memuat dua segitiga); analisis simpul tetangga dari satu simpul acuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf disebut k-reguler bila setiap simpulnya berderajat tepat k; contoh penting meliputi Cₙ (2-reguler) dan Kₙ ((n−1)-reguler).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu simpul acuan v; petakan ketetanggaan antara 3 tetangga v (membentuk berapa sisi di antara mereka?); gunakan jumlah segitiga yang melewati v sebagai penentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada K₃,₃ tidak ada satu pun segitiga sehingga G bebas-C₃; pada graf prisma segitiga setiap simpul tepat menjadi bagian dari 1 segitiga. Jadi keduanya tidak isomorfik. Latihan: bandingkan graf 2-reguler C₅ dengan graf bintang atau gabungan C₃ ∪ C₃ pada 6 simpul.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas graf reguler kuat (strongly regular graphs) berorde tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi soal jebakan pada Bab 12 dan Bab 13. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Putus asa menyimpulkan 'pasti isomorfik' begitu melihat semua simpul di kedua graf berderajat sama.</p>
  </details>
  <details>
  <summary><h3>E. Format penulisan bukti 'YA isomorfik' dibandingkan 'TIDAK isomorfik'</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan isomorfik menuntut satu bijeksi terverifikasi lengkap, sedangkan membantahnya cukup satu invarian yang bertentangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun jawaban tertulis yang ringkas, sah secara matematis, dan mudah diverifikasi pemeriksa.</p>
  <h4>Poin bahasan</h4><p>Struktur bukti positif (tabel f(v) + verifikasi seluruh |E| sisi); struktur bukti negatif (sebutkan invarian, hitung nilai di G, hitung nilai di H, tunjukkan ≠).</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti G ≅ H bersifat konstruktif (wajib beri bijeksi f eksplisit); bukti G ≇ H cukup lewat satu invarian pembeda sah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 'YA': tulis f sebagai tabel pasangan dan centang setiap sisi G ke H. Untuk 'TIDAK': sebut nama invarian (misal jumlah C₃), cantumkan angka kedua graf, lalu simpulkan G ≇ H.</p>
  <h4>Contoh &amp; latihan</h4><p>Bukti negatif yang sah: 'G ≇ H karena G memuat tepat 2 segitiga sedangkan H tidak memuat segitiga sama sekali.' Bukti negatif yang tidak sah: 'Karena gambarnya terlihat berbeda.' Latihan: tulis dua bukti lengkap (satu positif, satu negatif) pada pasangan graf 5 simpul.</p>
  <h4>Batas Cakupan</h4><p>Standar argumentasi kombinatorial dasar tanpa notasi bukti formal terkomputerisasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan format penulisan solusi untuk seluruh latihan di Bab 13. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis 'sudah dicek lewat tabel' tanpa mencantumkan pasangan pemetaan atau daftar sisi yang terpetakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Isomorfisme dan matriks</h2></summary>
<p><strong>Catatan:</strong> Bab keempat menghubungkan isomorfisme graf dengan aljabar matriks adjasensi yang telah diperkenalkan di Buku 18 melalui permutasi baris dan kolom.</p>
  <details>
  <summary><h3>A. Pengaruh pelabelan ulang simpul terhadap matriks adjasensi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah urutan nama simpul hanya menukar posisi baris dan kolom secara bersamaan, tanpa mengubah struktur isinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan matriks adjasensi baru ketika label simpul ditukar sesuai sebuah bijeksi f.</p>
  <h4>Poin bahasan</h4><p>Tindakan permutasi f pada indeks baris dan kolom sekaligus; pelestarian nilai entri A_H[f(i), f(j)] = A_G[i, j]; sifat simetri tetap terjaga.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G ≅ H melalui bijeksi f, maka susunan ulang baris dan kolom A(G) menurut urutan f menghasilkan tepat A(H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan urutan baru simpul H; isi baris i kolom j matriks baru dengan melihat apakah pasangan prapeta f⁻¹(i) dan f⁻¹(j) bertetangga di G.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P₃ berlabel 1–2–3 memiliki baris 2 berisi [1,0,1], dan kita tukar label 2 ↔ 3 menjadi 1–3–2, baris dan kolom 2–3 bertukar sehingga baris 3 kini berisi [1,1,0]. Latihan: tukar urutan simpul (1,2,3,4) → (3,1,4,2) pada matriks adjasensi C₄.</p>
  <h4>Batas Cakupan</h4><p>Definisi dasar matriks adjasensi dan daftar ketetanggaan menjadi milik Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung representasi Buku 18 dengan definisi isomorfisme Buku 19. Rujukan: Rosen (2019), Seksi 10.3; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan baris saja tanpa menukar urutan kolom yang sama sehingga matriks menjadi tidak simetris.</p>
  </details>
  <details>
  <summary><h3>B. Matriks permutasi P dan persamaan A_H = P · A_G · Pᵀ</h3></summary>
  <p><strong>Catatan:</strong> Pertukaran baris dan kolom serentak dapat diringkas dalam satu persamaan matriks elegan memakai matriks permutasi ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa isomorfisme dua graf secara aljabar menggunakan identitas P A_G Pᵀ = A_H.</p>
  <h4>Poin bahasan</h4><p>Pengertian matriks permutasi P (tepat satu angka 1 di tiap baris dan kolom); sifat ortogonal P⁻¹ = Pᵀ; arti perkalian kiri (tukar baris) dan kanan (tukar kolom).</p>
  <h4>Definisi &amp; notasi</h4><p>G ≅ H jika dan hanya jika terdapat matriks permutasi P berukuran n×n sehingga P A_G Pᵀ = A_H.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun P dari pemetaan f dengan P[f(i), i] = 1 (lainnya 0); hitung P A_G; kalikan hasilnya di kanan dengan Pᵀ; bandingkan setiap entri terhadap A_H.</p>
  <h4>Contoh &amp; latihan</h4><p>Menukar simpul 2 dan 3 pada graf 3 simpul memakai P = [[1,0,0],[0,0,1],[0,1,0]]. Pada A_G = [[0,1,0],[1,0,1],[0,1,0]], diperoleh P A_G Pᵀ = [[0,0,1],[0,0,1],[1,1,0]]. Latihan: tulis matriks P untuk permutasi siklik (1→2, 2→3, 3→1) dan terapkan pada K₃.</p>
  <h4>Batas Cakupan</h4><p>Sifat teori spektral matriks (determinan dan nilai eigen lanjut) menjadi milik cabang Aljabar Linear.</p>
  <h4>Keterkaitan</h4><p>Memberikan cara komputasional tegas untuk memverifikasi kandidat bijeksi f dari Bab 3C. Rujukan: Rosen (2019), Seksi 10.3; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan A_G Pᵀ tanpa mengalikan P di sebelah kiri, atau membalik urutan Pᵀ A_G P saat mendefinisikan P[f(i), i].</p>
  </details>
  <details>
  <summary><h3>C. Membaca barisan derajat dan jumlah sisi langsung dari matriks</h3></summary>
  <p><strong>Catatan:</strong> Jumlah elemen tiap baris matriks adjasensi adalah derajat simpul tersebut, sehingga invarian awal bisa langsung dihitung tanpa menggambar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak |E| dan barisan derajat dari matriks A_G serta A_H untuk eliminasi cepat.</p>
  <h4>Poin bahasan</h4><p>Jumlah baris = derajat simpul; jumlah seluruh entri matriks = 2|E|; verifikasi diagonal utama bernilai 0 pada graf sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana: deg(vᵢ) = ∑ⱼ A[i, j] dan |E| = (1/2) ∑ᵢ ∑ⱼ A[i, j].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan angka 1 pada tiap baris A_G dan A_H; urutkan keduanya secara menurun; bila berbeda segera simpulkan G ≇ H.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari A = [[0,1,1,0],[1,0,1,1],[1,1,0,1],[0,1,1,0]], jumlah barisnya adalah [2, 3, 3, 2], barisan derajat (3, 3, 2, 2), dan jumlah sisi = 10/2 = 5. Latihan: tentukan apakah dua matriks 4×4 yang diberikan lolos saringan derajat.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk matriks adjasensi graf sederhana tak berarah tanpa bobot.</p>
  <h4>Keterkaitan</h4><p>Memadukan operasi baris matriks dengan invarian Bab 2A–2B. Rujukan: Rosen (2019), Seksi 10.3; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dua total jumlah entri 1 pada matriks adjasensi simetris saat menghitung |E|.</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan kuadrat dan pangkat matriks untuk mendeteksi segitiga</h3></summary>
  <p><strong>Catatan:</strong> Jejak (trace) dari A³ secara otomatis menghitung enam kali banyaknya segitiga pada graf sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah jalan tertutup panjang 2 dan 3 melalui entri diagonal A² dan A³ sebagai invarian isomorfisme.</p>
  <h4>Poin bahasan</h4><p>Makna entri (Aᵏ)[i, j] sebagai banyak jalan sepanjang k dari i ke j; diagonal A² sama dengan derajat simpul; rumus jumlah segitiga = trace(A³)/6.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf sederhana, banyaknya segitiga C₃ adalah (1/6) trace(A³) = (1/6) ∑ᵢ (A³)[i, i].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung A² dan periksa diagonalnya (= derajat); hitung elemen diagonal A³; jumlahkan lalu bagi 6 (karena tiap segitiga memiliki 3 titik awal dan 2 arah).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf lengkap K₄, setiap simpul memiliki 3 pasangan tetangga yang saling terhubung (6 jalan tertutup panjang 3), sehingga trace(A³) = 4 × 6 = 24 dan jumlah segitiga = 24/6 = 4. Latihan: hitung trace(A³)/6 untuk siklus C₄ dan graf berlian (K₄ dikurangi 1 sisi).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian aljabar umum untuk semua pangkat k serta dekomposisi nilai eigen merupakan cakupan Aljabar Linear.</p>
  <h4>Keterkaitan</h4><p>Memberi cara aljabar yang kebal kesalahan mata untuk menghitung invarian segitiga Bab 2C. Rujukan: Rosen (2019), Seksi 10.3; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membagi trace(A³) dengan 3 saja (melupakan bahwa tiap segitiga dapat ditelusuri searah maupun berlawanan jarum jam).</p>
  </details>
  <details>
  <summary><h3>E. Jebakan graf kospektral dan batas matriks sebagai pembeda</h3></summary>
  <p><strong>Catatan:</strong> Sekalipun sifat-sifat sederhana dari matriks sama (bahkan hingga nilai eigennya), dua graf masih bisa tidak isomorfik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa kesamaan invarian matriks seperti trace(Aᵏ) tetap merupakan syarat perlu, bukan syarat cukup.</p>
  <h4>Poin bahasan</h4><p>Pengertian graf kospektral (polinomial karakteristik sama tetapi tak isomorfik); contoh sederhana C₄ ∪ K₁ dan bintang K₁,₄; sikap kritis saat memakai saringan numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan graf non-isomorfik dengan spektrum matriks adjasensi sama disebut pasangan kospektral.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks untuk menyaring cepat dan memverifikasi bijeksi P A_G Pᵀ = A_H; jangan pernah menyimpulkan isomorfik hanya karena trace(A²), trace(A³) cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf bintang K₁,₄ (terhubung, 5 simpul, 4 sisi) dan C₄ ∪ K₁ (tak terhubung, 5 simpul, 4 sisi) sama-sama memiliki trace(A²) = 8 dan trace(A³) = 0 (sama-sama tanpa segitiga!), namun jelas tak isomorfik karena satu terhubung dan satu tidak. Latihan: periksa apakah keduanya memiliki barisan derajat berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus polinomial karakteristik penuh dari matriks 5×5.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis aljabar isomorfisme sebelum beralih ke keterhubungan di Bab 5. Rujukan: Rosen (2019), Seksi 10.3; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap trace(A²) dan trace(A³) yang identik cukup untuk membuktikan G ≅ H.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi balik dari daftar ketetanggaan ke matriks permutasi</h3></summary>
  <p><strong>Catatan:</strong> Dalam praktik rekayasa perangkat lunak, graf lebih sering disimpan sebagai daftar ketetanggaan daripada matriks penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi kandidat bijeksi f pada daftar ketetanggaan menjadi pemeriksaan kesamaan himpunan tetangga.</p>
  <h4>Poin bahasan</h4><p>Syarat ekuivalen: untuk setiap v ∈ V(G), {f(u) : u ∈ N_G(v)} = N_H(f(v)); efisiensi pengecekan untuk graf jarang (sparse).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua graf sederhana isomorfik via f tepat jika citra himpunan tetangga setiap simpul v sama dengan himpunan tetangga f(v).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap baris v pada daftar ketetanggaan G, ganti setiap nama tetangga u menjadi f(u), urutkan, lalu bandingkan dengan daftar tetangga f(v) pada H.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika N_G(a) = {b, c} dan f(a)=2, f(b)=4, f(c)=1, maka himpunan terpetakan adalah {1, 4} yang wajib sama persis dengan N_H(2). Latihan: lakukan verifikasi lengkap pada daftar ketetanggaan dua graf 5 simpul.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi struktur data hash map atau optimasi memori di bahasa pemrograman tertentu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman matriks Bab 4B agar pembaca luwes berpindah antar-representasi Buku 18. Rujukan: Rosen (2019), Seksi 10.3; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan panjang daftar ketetanggaan (derajat) tanpa membandingkan isi elemennya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Keterhubungan</h2></summary>
<p><strong>Catatan:</strong> Bab kelima membuka separuh kedua buku: bagaimana lintasan dan jalan menyatukan simpul-simpul dalam satu jaringan tak berarah.</p>
  <details>
  <summary><h3>A. Jalan (walk), jejak (trail), lintasan (path), dan jarak antar-simpul</h3></summary>
  <p><strong>Catatan:</strong> Ketepatan kosakata gerak di dalam graf mencegah salah tafsir saat mendefinisikan keterhubungan dan diameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara presisi antara walk, trail, dan path serta menentukan jarak terpendek d(u, v).</p>
  <h4>Poin bahasan</h4><p>Walk (simpul dan sisi boleh berulang); trail (sisi tidak boleh berulang); path (simpul tidak boleh berulang); panjang lintasan = banyak sisi yang dilalui.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak d_G(u, v) adalah panjang lintasan terpendek antara u dan v; jika tidak ada lintasan, didefinisikan d_G(u, v) = ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencari d(u, v) pada graf tanpa bobot: telusuri berlapis (lapisan 1 = tetangga langsung, lapisan 2 = tetangga dari lapisan 1, dst.) hingga mencapai v.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf C₅ (1–2–3–4–5–1), urutan 1–2–3–2–1 adalah walk panjang 4 (bukan trail/path); 1–2–3–4 adalah path panjang 3; sedangkan jarak d(1, 4) = 2 melalui lintasan 1–5–4. Latihan: tentukan semua jenis urutan untuk 1–2–3–4–5–1.</p>
  <h4>Batas Cakupan</h4><p>Penelusuran jalur umum berbasis algoritma BFS/DFS secara penuh menjadi bahasan Buku 28; fokus di sini adalah konsep matematis keterhubungan.</p>
  <h4>Keterkaitan</h4><p>Menjadi kosakata dasar untuk seluruh Bab 5 sampai Bab 11. Rujukan: Rosen (2019), Seksi 10.4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyebut setiap urutan simpul yang bersambung sebagai lintasan (path) padahal ada simpul yang dikunjungi berulang.</p>
  </details>
  <details>
  <summary><h3>B. Setiap jalan u–v selalu memuat lintasan sederhana u–v</h3></summary>
  <p><strong>Catatan:</strong> Jika terdapat jalan berputar dari u ke v, memotong bagian putarannya selalu menyisakan lintasan langsung tanpa simpul ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan lemma dasar pemangkasan jalan (shortcutting) sebagai pijakan sifat transitif keterhubungan.</p>
  <h4>Poin bahasan</h4><p>Prosedur memotong siklus dari walk terpendek; akibat: keberadaan walk ↔ keberadaan path; d(u, v) selalu dicapai oleh sebuah path.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam setiap graf, terdapat walk dari u ke v jika dan hanya jika terdapat path sederhana dari u ke v.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil walk u–v berpanjang minimum; jika ada simpul w muncul dua kali, hapus segmen di antara dua kemunculan w sehingga diperoleh walk lebih pendek (kontradiksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Walk 1–2–3–4–2–5 memuat siklus 2–3–4–2; membuang bagian tengahnya langsung menyisakan path sederhana 1–2–5 yang jauh lebih pendek. Latihan: pangkas walk a–b–c–d–b–e–f–e–g menjadi path sederhana a–g.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada graf tak berarah maupun berarah, tetapi fokus utama buku ini ialah graf tak berarah.</p>
  <h4>Keterkaitan</h4><p>Menjadikan verifikasi keterhubungan jauh lebih mudah karena cukup menunjukkan satu jalan tersambung. Rujukan: Rosen (2019), Seksi 10.4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa menghapus siklus dapat memutus sambungan antara simpul awal u dan simpul akhir v.</p>
  </details>
  <details>
  <summary><h3>C. Definisi formal graf terhubung (connected graph)</h3></summary>
  <p><strong>Catatan:</strong> Sebuah graf dikatakan terhubung bila setiap pasang simpul berbeda di dalamnya saling dapat dijangkau lewat sebuah lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah suatu graf tak berarah berstatus terhubung atau terputus.</p>
  <h4>Poin bahasan</h4><p>Definisi kuantifier universal ∀u, v ∈ V terdapat lintasan u–v; kasus khusus graf tunggal K₁ (terhubung) dan graf kosong N₀; uji cukup dari satu simpul jangkar saja.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf tak berarah G disebut terhubung jika untuk setiap pasang u, v ∈ V(G), terdapat lintasan dari u ke v (equivalen: d_G(u, v) kurang dari ∞).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu simpul acuan v₀; tandai seluruh simpul yang dapat dijangkau dari v₀; graf terhubung tepat bila semua simpul V berhasil ditandai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk graf C₅, dari simpul 1 kita dapat menjangkau {2,3,4,5}, sehingga C₅ terhubung. Pada graf K₃ ∪ K₂, dari satu simpul K₃ kita hanya menjangkau 3 dari 5 simpul, sehingga tak terhubung. Latihan: buktikan bahwa jika setiap simpul bisa mencapai v₀, maka setiap pasang (u, w) saling terhubung.</p>
  <h4>Batas Cakupan</h4><p>Keterhubungan kuat dan lemah pada graf berarah (digraf) disinggung singkat sebagai catatan pembeda di Bab 5E.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembedahan komponen terhubung pada Bab 6. Rujukan: Rosen (2019), Seksi 10.4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa graf tanpa simpul terisolasi (seluruh derajat ≥ 1) otomatis terhubung.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan antara jarak terpendek dan ketaksamaan segitiga</h3></summary>
  <p><strong>Catatan:</strong> Fungsi jarak d_G pada graf terhubung memenuhi seluruh aksioma ruang metrik diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan ketaksamaan segitiga d(u, w) ≤ d(u, v) + d(v, w) untuk menaksir batas jarak tanpa menghitung penuh.</p>
  <h4>Poin bahasan</h4><p>Tiga sifat jarak: tak-negatif &amp; d(u,v)=0 ↔ u=v; simetris d(u,v)=d(v,u); ketaksamaan segitiga d(u,w) ≤ d(u,v) + d(v,w).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap tiga simpul u, v, w pada graf terhubung G: d_G(u, w) ≤ d_G(u, v) + d_G(v, w).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan path terpendek u–v dengan path terpendek v–w menjadi walk u–w sepanjang d(u,v)+d(v,w); karena jarak adalah panjang terpendek, d(u,w) tidak mungkin melebihinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jarak kota A–B adalah 2 lompatan dan B–C adalah 3 lompatan, maka jarak A–C pasti ≤ 5 lompatan (bisa lebih kecil jika ada jalan pintas). Latihan: berikan contoh graf di mana d(u,w) tepat sama dengan d(u,v)+d(v,w) dan contoh di mana lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang metrik kontinu maupun analisis topologis umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi pondasi pembuktian relasi jari-jari dan diameter rad(G) ≤ diam(G) ≤ 2·rad(G) di Bab 11. Rujukan: Rosen (2019), Seksi 10.4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jarak d(u, v) pada graf selalu berupa jarak lurus Euklides pada bidang gambar.</p>
  </details>
  <details>
  <summary><h3>E. Catatan perbandingan: keterhubungan lemah dan kuat pada graf berarah</h3></summary>
  <p><strong>Catatan:</strong> Ketika sisi memiliki arah panah, kemampuan menjangkau u → v tidak otomatis menjamin kemampuan pulang v → u.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan istilah terhubung kuat dan terhubung lemah pada graf berarah agar tidak tertukar dengan graf tak berarah.</p>
  <h4>Poin bahasan</h4><p>Definisi terhubung kuat (∀u, v ada lintasan berarah u→v dan v→u); terhubung lemah (graf tak berarah dasarnya terhubung); contoh siklus berarah vs pohon berarah.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf berarah D disebut terhubung kuat bila untuk setiap pasang simpul u, v terdapat lintasan berarah dari u ke v sekaligus dari v ke u.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertama abaikan semua arah panah untuk menguji terhubung lemah; bila lolos, uji apakah tiap simpul dapat menjangkau dan dijangkau kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Siklus berarah 1→2→3→1 terhubung kuat, sedangkan lintasan berarah 1→2→3 hanya terhubung lemah karena tidak ada jalan kembali dari 3 ke 1. Latihan: klasifikasikan tiga graf berarah kecil menjadi terhubung kuat, lemah, atau tak terhubung.</p>
  <h4>Batas Cakupan</h4><p>Pendalaman komponen terhubung kuat (SCC, algoritma Tarjan/Kosaraju) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjaga kejelasan istilah saat pembaca berpindah dari graf tak berarah ke konteks jaringan berarah. Rujukan: Rosen (2019), Seksi 10.4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan graf berarah 'terhubung' hanya karena semua panah tampak menyatu secara visual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Komponen terhubung</h2></summary>
<p><strong>Catatan:</strong> Bab keenam mempartisi setiap graf tak berarah menjadi pulau-pulau terpisah maksimal yang disebut komponen terhubung.</p>
  <details>
  <summary><h3>A. Relasi ketercapaian sebagai partisi himpunan simpul</h3></summary>
  <p><strong>Catatan:</strong> Hubungan 'ada lintasan antara u dan v' bersifat refleksif, simetris, dan transitif sehingga memecah V secara tegas tanpa tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa relasi ketercapaian mempartisi himpunan simpul V menjadi kelas-kelas saling lepas.</p>
  <h4>Poin bahasan</h4><p>Bukti refleksif (lintasan panjang 0), simetris (membalik lintasan), dan transitif (menyambung lintasan); kelas ekuivalensi = himpunan simpul tiap komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen terhubung dari G adalah subgraf terinduksi maksimal yang terhubung; banyaknya komponen dilambangkan c(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftarkan simpul awal; kumpulkan semua simpul yang dapat dijangkau darinya sebagai komponen 1; ambil simpul tersisa yang belum masuk dan ulangi hingga V habis.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf dengan sisi {1,2}, {2,3}, {4,5} dan simpul terisolasi {6} terpartisi tepat menjadi 3 komponen: {1,2,3}, {4,5}, dan {6}, sehingga c(G) = 3. Latihan: tentukan semua komponen dan nilai c(G) dari graf ber-8 simpul yang diberikan daftar sisinya.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada graf tak berarah berhingga.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung pemangkasan jalan Bab 5B untuk membuktikan sifat transitif. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan subgraf terhubung yang belum maksimal (misal hanya mengambil {1,2} padahal 2 terhubung ke 3) sebagai komponen.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma sederhana pelabelan komponen secara manual</h3></summary>
  <p><strong>Catatan:</strong> Dengan menandai setiap simpul secara bertahap (gelombang dari satu simpul awal), kita dapat menghitung c(G) tanpa ada simpul tertinggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan penandaan komponen terstruktur menggunakan tabel antrean atau daftar centang pada graf hingga.</p>
  <h4>Poin bahasan</h4><p>Langkah pilih simpul belum berlabel → beri nomor komponen k → perluas ke semua tetangga tak berlabel → ulangi hingga seluruh V berlabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran algoritma adalah vektor label komp[v] ∈ {1, 2, …, c(G)} dengan u, v satu komponen ↔ komp[u] = komp[v].</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan daftar semua simpul V; mulai dari k = 1; tandai satu simpul bebas dengan k dan tambahkan semua tetangganya berulang kali; bila tidak ada perluasan lagi, naikkan k menjadi k+1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari daftar V = {a,b,c,d,e,f} dengan sisi {a,c}, {b,e}, {c,f}, {e,d}: komponen 1 dimulai dari a → {a,c,f}; komponen 2 dimulai dari b → {b,e,d}; selesai dengan c(G) = 2. Latihan: lacak pelabelan komponen untuk graf 7 simpul dengan 4 sisi.</p>
  <h4>Batas Cakupan</h4><p>Implementasi kode rekursif DFS/BFS serta analisis kompleksitas O(V+E) merupakan ranah Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat praktik langsung untuk Bab 14 (latihan komponen) dan Bab 15 (jaringan terputus). Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Berhenti menelusuri tetangga baru hanya sampai kedalaman 1 sehingga satu komponen besar terpecah menjadi dua label keliru.</p>
  </details>
  <details>
  <summary><h3>C. Simpul terisolasi dan komponen sepasang simpul</h3></summary>
  <p><strong>Catatan:</strong> Simpul berderajat 0 tetap merupakan satu komponen utuh berukuran 1, dan satu sisi terpisah membentuk komponen berukuran 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dengan tepat kontribusi simpul terisolasi dan sisi tunggal terhadap jumlah total komponen c(G).</p>
  <h4>Poin bahasan</h4><p>Simpul terisolasi (deg = 0) menambah c(G) sebesar +1; sisi tunggal tak terhubung ke simpul lain bernilai 1 komponen ukuran 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G memiliki t simpul terisolasi, maka c(G) ≥ t; kesamaan tercapai tepat bila semua simpul tersisa berada dalam nol komponen tambahan (t = |V|).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung simpul yang tidak pernah muncul di daftar sisi E (masing-masing satu komponen K₁); baru kelompokkan simpul sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah graf ber-6 simpul dengan hanya 1 sisi {a, b} memiliki 1 komponen ukuran 2 ({a, b}) dan 4 simpul terisolasi ({c}, {d}, {e}, {f}), sehingga c(G) = 5. Latihan: hitung c(G) jika graf 7 simpul hanya memiliki 2 sisi yang tidak bertemu.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk graf sederhana berhingga tanpa asumsi tersembunyi.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan saat menghitung batas atas/bawah c(G) di Bab 7 dan Bab 16. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan simpul terisolasi saat menghitung c(G) sehingga menganggap graf K₃ ∪ K₁ hanya punya 1 komponen.</p>
  </details>
  <details>
  <summary><h3>D. Efek menambah atau menghapus satu sisi terhadap c(G)</h3></summary>
  <p><strong>Catatan:</strong> Satu sisi baru hanya mampu menyatukan paling banyak dua komponen yang sebelumnya terpisah, tidak pernah lebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi perubahan c(G) tepat sebesar 0 atau ±1 saat satu sisi ditambahkan atau dihapus.</p>
  <h4>Poin bahasan</h4><p>Menambah sisi antar-komponen berbeda mengurangi c(G) tepat 1; menambah sisi dalam komponen sama tidak mengubah c(G) (membentuk siklus); kebalikannya berlaku pada penghapusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap sisi e: c(G + e) ∈ {c(G), c(G) − 1} dan c(G − e) ∈ {c(G), c(G) + 1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kedua ujung sisi e sudah satu komponen (nilai komp sama) atau berbeda; jika berbeda, jumlah komponen berubah sebesar 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah 1 sisi di antara komponen {1,2,3} dan {4,5} menurunkan c(G) dari 3 menjadi 2. Menambah sisi {1,3} di dalam komponen yang sama mempertahankan c(G) = 3. Latihan: tentukan batas minimum dan maksimum c(G) setelah menambahkan 3 sisi ke graf kosong ber-6 simpul.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penggabungan struktur data Union-Find tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi pondasi langsung bagi teorema jumlah komponen Bab 7 dan definisi jembatan di Bab 9. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa menambah 1 sisi dapat menggabungkan 3 komponen sekaligus.</p>
  </details>
  <details>
  <summary><h3>E. Syarat minimum sisi agar graf terhubung: |E| ≥ |V| − 1</h3></summary>
  <p><strong>Catatan:</strong> Setiap sisi yang baru dipasang dapat mengurangi c(G) paling banyak 1, sehingga dari |V| titik terpisah dibutuhkan minimal |V| − 1 sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketaksamaan |E| ≥ |V| − c(G) serta akibat langsungnya untuk graf terhubung.</p>
  <h4>Poin bahasan</h4><p>Mulai dari graf kosong (0 sisi, |V| komponen); tiap penambahan 1 sisi menurunkan c(G) maksimal 1; setelah |E| sisi, c(G) ≥ |V| − |E|.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap graf sederhana G: c(G) ≥ |V(G)| − |E(G)|, sehingga bila G terhubung (c(G) = 1) wajib berlaku |E(G)| ≥ |V(G)| − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan graf dengan |V| simpul dan |E| sisi tidak mungkin terhubung, cukup periksa apakah |E| kurang dari |V| − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah graf dengan 10 simpul dan 8 sisi pasti tidak terhubung karena c(G) ≥ 10 − 8 = 2. Latihan: buktikan bahwa graf dengan 10 simpul dan 9 sisi bisa terhubung tetapi juga bisa memiliki hingga 6 komponen.</p>
  <h4>Batas Cakupan</h4><p>Kajian mendalam tentang pohon (graf terhubung dengan tepat |E| = |V| − 1) merupakan milik Buku 24–25.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi Bab 7 (graf tak terhubung) dan Bab 16 (menaksir jumlah komponen). Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa |E| ≥ |V| − 1 otomatis menjamin graf terhubung (padahal C₃ ∪ K₁ punya 4 simpul, 3 sisi, namun tak terhubung!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Graf tak terhubung</h2></summary>
<p><strong>Catatan:</strong> Bab ketujuh menelaah struktur ekstrem graf tak terhubung, batas maksimum sisinya, serta sifat menakjubkan bahwa komplemen graf tak terhubung selalu terhubung.</p>
  <details>
  <summary><h3>A. Karakterisasi graf tak terhubung dan pasangan tak terjangkau</h3></summary>
  <p><strong>Catatan:</strong> Sebuah graf berstatus tak terhubung tepat ketika ada sedikitnya satu pasangan simpul (u, v) yang tidak memiliki lintasan penghubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketidak-terhubungan dengan membagi simpul ke dua kelompok saling lepas tanpa sisi lintas.</p>
  <h4>Poin bahasan</h4><p>Partisi V = A ∪ B (A, B ≠ ∅, A ∩ B = ∅) tanpa sisi antara A dan B; kesetaraan dengan c(G) ≥ 2; cara memeriksa cepat dari matriks blok diagonal.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf G tak terhubung jika dan hanya jika V(G) dapat dipartisi menjadi dua himpunan tak kosong A dan B sehingga tidak ada sisi {u, v} ∈ E dengan u ∈ A dan v ∈ B.</p>
  <h4>Rumus &amp; prosedur</h4><p>Temukan satu simpul awal a; kumpulkan himpunan A = semua simpul terjangkau dari a; bila A ≠ V, maka B = V \ A menjadi bukti kuat bahwa G tak terhubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf dengan matriks adjasensi berbentuk blok diagonal (satu blok 2×2 dan satu blok 3×3 dengan blok luar seluruhnya nol) langsung terbaca tak terhubung dengan c(G) ≥ 2. Latihan: tunjukkan partisi (A, B) untuk membuktikan graf 6 simpul dengan sisi {1,4}, {4,6}, {2,3}, {3,5} tak terhubung.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada graf sederhana tak berarah; pemotongan graf berbobot (min-cut) menjadi bahasan optimasi graf.</p>
  <h4>Keterkaitan</h4><p>Memperkuat definisi Bab 5C dan Bab 6A dengan sudut pandang partisi himpunan. Rujukan: West (2001), Bab 1; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis partisi (A, B) padahal masih ada satu sisi penghubung antara anggota A dan anggota B.</p>
  </details>
  <details>
  <summary><h3>B. Jumlah sisi maksimum pada graf sederhana tak terhubung</h3></summary>
  <p><strong>Catatan:</strong> Untuk memaksimalkan sisi tanpa menyambung seluruh graf, semua simpul harus dikumpulkan dalam satu graf lengkap sebesar mungkin dan menyisakan satu simpul sendirian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membuktikan batas atas sisi C(n − 1, 2) agar graf sederhana berorde n masih bisa tak terhubung.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dua ukuran komponen n₁ + n₂ = n; ketaksamaan C(n₁,2) + C(n₂,2) ≤ C(n−1, 2); akibat: bila |E| lebih dari C(n−1, 2), graf pasti terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf sederhana berorde n yang tak terhubung memiliki paling banyak C(n − 1, 2) = (n − 1)(n − 2)/2 sisi, dicapai tepat oleh Kₙ₋₁ ∪ K₁.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai ambang T = (n − 1)(n − 2)/2; bila |E| lebih besar dari T, langsung simpulkan G pasti terhubung tanpa perlu menggambar satu pun sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6, ambangnya T = C(5, 2) = 10 sisi. Graf K₅ ∪ K₁ punya 10 sisi dan masih tak terhubung, tetapi begitu ditambah 1 sisi menjadi 11 sisi, graf 6 simpul mana pun dijamin terhubung! Latihan: tentukan batas sisi minimum yang menjamin keterhubungan untuk n = 8 dan n = 10.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk graf sederhana tanpa sisi ganda dan tanpa gelung.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat cukup keterhubungan pertama yang nanti disandingkan dengan syarat derajat minimum di Bab 10. Rujukan: West (2001), Bab 1; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jumlah sisi tepat sama dengan C(n − 1, 2) sudah menjamin keterhubungan (padahal Kₙ₋₁ ∪ K₁ adalah contoh penyangkalnya).</p>
  </details>
  <details>
  <summary><h3>C. Teorema komplemen: jika G tak terhubung maka Ḡ terhubung</h3></summary>
  <p><strong>Catatan:</strong> Dua simpul yang tak tersambung di G otomatis tersambung langsung oleh satu sisi di Ḡ, menyatukan seluruh graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa komplemen dari setiap graf sederhana tak terhubung selalu terhubung dengan diameter ≤ 2.</p>
  <h4>Poin bahasan</h4><p>Bukti dua kasus: u, v di komponen berbeda (tersambung langsung jarak 1 di Ḡ) vs u, v di komponen sama (lewat simpul w di komponen lain jarak 2 di Ḡ).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G adalah graf sederhana tak terhubung, maka graf komplemennya Ḡ pasti terhubung dan diam(Ḡ) ≤ 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua simpul sembarang u, v ∈ V: bila beda komponen di G, {u,v} ∈ E(Ḡ) sehingga d_Ḡ(u,v)=1; bila satu komponen di G, pilih w di komponen lain sehingga u–w–v adalah lintasan panjang 2 di Ḡ.</p>
  <h4>Contoh &amp; latihan</h4><p>Komplemen dari 2K₂ (tak terhubung, 4 simpul) adalah C₄ (terhubung, diameter 2). Komplemen dari K₃ ∪ K₁ adalah graf bintang K₁,₃ (terhubung, diameter 2). Latihan: uji teorema ini pada G = K₂ ∪ K₂ ∪ K₁.</p>
  <h4>Batas Cakupan</h4><p>Konversnya tidak selalu benar: G dan Ḡ keduanya bisa sekaligus terhubung (misal G = P₄ dan Ḡ ≅ P₄).</p>
  <h4>Keterkaitan</h4><p>Menggunakan kembali konsep graf komplemen Bab 1E dalam konteks keterhubungan. Rujukan: West (2001), Bab 1; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jika G terhubung maka Ḡ pasti tak terhubung.</p>
  </details>
  <details>
  <summary><h3>D. Membangun graf dengan jumlah komponen k yang diinginkan</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas bawah dan atas sisi untuk graf berorde n dengan tepat k komponen mengasah intuisi kombinatorial graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang |E| yang memungkinkan sebuah graf sederhana berorde n memiliki tepat k komponen.</p>
  <h4>Poin bahasan</h4><p>Minimum sisi dicapai oleh hutan k pohon (|E| = n − k); maksimum sisi dicapai oleh K_{n−k+1} ∪ (k − 1)K₁ (|E| = C(n − k + 1, 2)).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf sederhana berorde n dengan tepat k komponen (1 ≤ k ≤ n), berlaku n − k ≤ |E| ≤ C(n − k + 1, 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas minimum: bagi menjadi k pohon dengan total n − k sisi. Untuk batas maksimum: satukan n − k + 1 simpul jadi satu graf lengkap dan sisakan k − 1 simpul terisolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 7 dan k = 3 komponen: minimum sisi = 7 − 3 = 4 (misal P₃ ∪ P₂ ∪ P₂) dan maksimum sisi = C(7 − 3 + 1, 2) = C(5, 2) = 10 (yaitu K₅ ∪ K₁ ∪ K₁). Latihan: tentukan rentang |E| untuk n = 8, k = 2.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian umum ketaksamaan C(n₁,2)+…+C(nₖ,2) menggunakan argumen pemindahan satu simpul.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 7B dari kasus khusus k = 2 menjadi k sembarang dan mendasari Bab 16. Rujukan: West (2001), Bab 1; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membagi simpul sama rata untuk memaksimalkan sisi (padahal menyatukan sebanyak mungkin ke satu komponen justru menghasilkan sisi terbanyak).</p>
  </details>
  <details>
  <summary><h3>E. Operasi penyatuan (union) graf dan pengaruhnya pada jumlah komponen</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan dua graf saling lepas G₁ ∪ G₂ langsung menjumlahkan jumlah simpul, sisi, dan komponennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung orde, ukuran, dan jumlah komponen dari disjoint union beberapa graf standar.</p>
  <h4>Poin bahasan</h4><p>Notasi G₁ ∪ G₂ untuk union saling lepas; sifat aditif |V|, |E|, dan c(G₁ ∪ G₂) = c(G₁) + c(G₂); notasi mKₙ untuk m salinan Kₙ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf saling lepas G₁ dan G₂: |V(G₁∪G₂)| = |V₁|+|V₂|, |E(G₁∪G₂)| = |E₁|+|E₂|, dan c(G₁∪G₂) = c(G₁)+c(G₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan notasi graf gabungan menjadi daftar komponen dasarnya; jumlahkan ketiga parameter (simpul, sisi, komponen) satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf 2K₃ ∪ P₄ ∪ K₁ memiliki |V| = 6 + 4 + 1 = 11 simpul, |E| = 6 + 3 + 0 = 9 sisi, dan c(G) = 2 + 1 + 1 = 4 komponen. Latihan: tentukan |V|, |E|, c(G) serta barisan derajat untuk C₅ ∪ K₁,₃ ∪ 2K₂.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari operasi union beririsan simpul (menggabungkan dua graf dengan nama simpul sama).</p>
  <h4>Keterkaitan</h4><p>Membantu penulisan contoh penyangkal ringkas di Bab 2, Bab 3, dan Bab 12. Rujukan: West (2001), Bab 1; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira K₃ ∪ K₃ sama dengan K₆ (tanpa ada sisi di antara kedua segitiga).</p>
  </details>
  <details>
  <summary><h3>F. Mengenali pola graf tak terhubung tersembunyi akibat gambar bertumpuk</h3></summary>
  <p><strong>Catatan:</strong> Dua komponen terpisah kadang digambar saling menyilang sehingga tampak seperti satu jaringan utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi ketidakterhubungan semu pada diagram graf yang garisnya banyak bersilangan.</p>
  <h4>Poin bahasan</h4><p>Pembedaan simpul asli (bertitik/berlabel) vs titik silang garis semu; cara verifikasi bebas mata dengan daftar sisi atau pelabelan komponen Bab 6B.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterhubungan hanya ditentukan oleh relasi himpunan E, bukan tampilan persilangan garis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang daftar sisi E dari gambar; jalankan pelabelan komponen dari satu simpul; jika ada simpul tidak tercapai, gambar tersebut sebenarnya tak terhubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua segitiga terpisah yang digambar membentuk 'Bintang Daud' memiliki 6 garis bersilangan tanpa simpul sudut tambahan: secara graf, keduanya tetap 2K₃ (c = 2, tak terhubung). Latihan: uji keterhubungan dua bujur sangkar yang digambar tumpang tindih tanpa simpul perpotongan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi diagram graf sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum mengkaji kerentanan jaringan tunggal (simpul dan sisi pemutus) di Bab 8–9. Rujukan: West (2001), Bab 1; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan simpul khayalan di persilangan dua sisi sehingga salah menghitung c(G) = 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Simpul pemutus</h2></summary>
<p><strong>Catatan:</strong> Bab kedelapan memperkenalkan titik lemah pertama dalam sebuah jaringan: simpul pemutus (cut-vertex / articulation point) yang bila hilang memecah graf.</p>
  <details>
  <summary><h3>A. Definisi simpul pemutus (cut-vertex) dan dampaknya</h3></summary>
  <p><strong>Catatan:</strong> Menghapus satu simpul berarti membuang simpul itu beserta seluruh sisi yang menempel padanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi secara tepat apakah suatu simpul v merupakan simpul pemutus pada graf G.</p>
  <h4>Poin bahasan</h4><p>Operasi penghapusan simpul G − v; definisi c(G − v) lebih besar dari c(G); makna untuk graf terhubung (G − v menjadi tak terhubung).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul v ∈ V(G) disebut simpul pemutus (cut-vertex) jika c(G − v) lebih besar dari c(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup simpul v beserta semua sisi yang menyentuhnya; hitung kembali jumlah komponen graf sisa G − v; jika jumlah komponen naik, v adalah simpul pemutus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf lintasan P₄ (1–2–3–4), menghapus simpul 2 menghasilkan {1} dan {3,4} (c naik dari 1 ke 2), sehingga 2 dan 3 adalah simpul pemutus, sedangkan 1 dan 4 bukan. Latihan: tentukan semua simpul pemutus pada graf bintang K₁,₅ dan graf kupu-kupu (dua segitiga berbagi satu simpul).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Tarjan berbasis low-link value secara pemrograman (cakupan lanjut).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi konsep konektivitas simpul κ(G) pada Bab 10. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghapus simpul v tetapi tetap meninggalkan sisi-sisi yang ujungnya berada di v.</p>
  </details>
  <details>
  <summary><h3>B. Karakterisasi simpul pemutus lewat pemisahan pasangan simpul</h3></summary>
  <p><strong>Catatan:</strong> Sebuah simpul v adalah simpul pemutus tepat ketika ada dua simpul lain yang seluruh lintasan di antaranya wajib melewati v.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji simpul pemutus tanpa menghapus seluruh graf secara penuh dengan mencari pasangan simpul terpisah.</p>
  <h4>Poin bahasan</h4><p>Kriteria ∀-∃: ∃ x, y ∈ V(G) \ {v} yang satu komponen di G tetapi setiap lintasan x–y melewati v; sifat otomatis pada simpul berderajat 1 (bukan cut-vertex).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf terhubung G, simpul v adalah simpul pemutus ↔ terdapat u, w ∈ V(G) \ {v} sehingga v terletak pada setiap lintasan antara u dan w.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan v adalah cut-vertex, cukup sebutkan dua simpul u dan w yang menjadi terpisah bila v ditutup. Untuk simpul berderajat 1, langsung simpulkan bukan cut-vertex.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf dua segitiga yang berbagi simpul c, simpul c terletak pada setiap lintasan antara segitiga kiri dan segitiga kanan sehingga c adalah cut-vertex, sementara 4 simpul lainnya bukan. Latihan: buktikan bahwa simpul berderajat 1 tidak pernah menjadi simpul pemutus pada graf terhubung berorde ≥ 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk graf tak berarah.</p>
  <h4>Keterkaitan</h4><p>Mempermudah identifikasi simpul kritis pada soal cerita jaringan Bab 15 dan Bab 18. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap simpul berderajat tinggi (misal derajat 4) pasti merupakan simpul pemutus.</p>
  </details>
  <details>
  <summary><h3>C. Graf tanpa simpul pemutus: siklus, graf lengkap, dan 2-connected</h3></summary>
  <p><strong>Catatan:</strong> Pada jaringan melingkar atau lengkap, putusnya satu titik tidak pernah memutus komunikasi antarsimpul yang tersisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali keluarga graf dasar yang tahan terhadap kegagalan satu simpul tunggal.</p>
  <h4>Poin bahasan</h4><p>Siklus Cₙ (n ≥ 3), graf lengkap Kₙ (n ≥ 3), graf bipartit lengkap K_{m,n} (m, n ≥ 2), dan roda Wₙ semuanya bebas simpul pemutus; pengertian graf 2-terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf terhubung G dengan |V| ≥ 3 disebut 2-terhubung (biconnected) jika G tidak memiliki simpul pemutus (κ(G) ≥ 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah setiap pasang simpul tetap terhubung lewat minimal dua lintasan independen (tidak berbagi simpul tengah); jika ya, tidak ada simpul pemutus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf siklus C₅, menghapus sembarang satu simpul menyisakan lintasan P₄ yang tetap terhubung, sehingga C₅ tidak memiliki simpul pemutus. Latihan: tentukan simpul pemutus pada K₂,₃, K₁,₄, dan C₄ dengan satu diagonal.</p>
  <h4>Batas Cakupan</h4><p>Teorema Menger menyeluruh untuk k-terhubung (k ≥ 3) berada pada jenjang S2 / teori graf lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap graf rentan berjembatan pada Bab 9. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyebut graf lengkap K₂ sebagai 2-terhubung padahal syarat orde 2-terhubung ialah |V| ≥ 3.</p>
  </details>
  <details>
  <summary><h3>D. Keberadaan minimal dua simpul bukan-pemutus pada setiap graf terhubung</h3></summary>
  <p><strong>Catatan:</strong> Setiap jaringan terhubung berorde ≥ 2 selalu memiliki sedikitnya dua simpul aman yang bila dihapus tidak memecah jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan fakta klasik bahwa graf terhubung dengan |V| ≥ 2 memiliki minimal dua non-cut-vertex.</p>
  <h4>Poin bahasan</h4><p>Penggunaan dua simpul ujung (x, y) dengan jarak maksimum d(x, y) = diam(G); bukti bahwa x dan y tidak mungkin menjadi simpul pemutus.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap graf terhubung G dengan |V(G)| ≥ 2, terdapat minimal dua simpul v sehingga G − v tetap terhubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pasangan simpul (x, y) berjarak paling jauh (atau kedua daun pada pohon perentang); buktikan bahwa bila x dihapus, semua simpul lain tetap bisa menuju y tanpa melewati x.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf lintasan Pₙ, tepat kedua ujungnya (2 simpul) bukan simpul pemutus, mencapai batas minimum teorema. Pada graf Cₙ, seluruh n simpul bukan pemutus. Latihan: buktikan argumen jarak maksimum untuk simpul x tidak dapat menjadi simpul pemutus.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan pembuktian memakai pohon perentang DFS bila memakai argumen lintasan terpendek/jarak maksimum.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keterkaitan indah antara jarak (Bab 5A) dan simpul pemutus (Bab 8). Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua simpul dalam sebuah graf terhubung bisa menjadi simpul pemutus.</p>
  </details>
  <details>
  <summary><h3>E. Jumlah simpul pemutus pada graf gabungan dan kasus terputus</h3></summary>
  <p><strong>Catatan:</strong> Pada graf yang sudah tak terhubung, simpul pemutus tetap didefinisikan secara lokal di dalam komponennya masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung total simpul pemutus pada graf yang memiliki lebih dari satu komponen.</p>
  <h4>Poin bahasan</h4><p>Kenaikan c(G − v) dibandingkan c(G) awal (bukan dibandingkan 1); kontribusi tiap komponen dijumlahkan secara terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf G = G₁ ∪ G₂ ∪ … ∪ Gₖ, simpul pemutus G adalah gabungan simpul pemutus dari tiap komponen Gᵢ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung simpul pemutus di tiap komponen secara independen (abaikan komponen lain); jumlahkan seluruh hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf P₄ ∪ C₃ ∪ K₁, komponen P₄ menyumbang 2 simpul pemutus, C₃ menyumbang 0, dan K₁ menyumbang 0, sehingga total ada 2 simpul pemutus. Latihan: hitung total simpul pemutus pada P₅ ∪ K₁,₃ ∪ K₃.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi standar c(G − v) lebih besar dari c(G).</p>
  <h4>Keterkaitan</h4><p>Mencegah salah hitung saat menghadapi graf tak terhubung Bab 7 dan latihan Bab 14. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila graf sudah tak terhubung maka ia tidak punya simpul pemutus sama sekali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sisi pemutus</h2></summary>
<p><strong>Catatan:</strong> Bab kesembilan membedah titik lemah kedua: sisi pemutus (bridge / cut-edge) yang bila putus langsung membelah sebuah komponen menjadi tepat dua.</p>
  <details>
  <summary><h3>A. Definisi sisi pemutus (jembatan / bridge) dan kenaikan komponen</h3></summary>
  <p><strong>Catatan:</strong> Berbeda dari penghapusan simpul yang dapat membelah graf jadi banyak komponen sekaligus, menghapus satu sisi paling banyak menambah 1 komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sisi pemutus e ∈ E(G) dengan memeriksa perubahan c(G − e).</p>
  <h4>Poin bahasan</h4><p>Operasi penghapusan sisi G − e (simpul tidak ikut hilang); definisi c(G − e) = c(G) + 1; sifat bahwa tiap komponen yang terbelah terpecah menjadi tepat dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi e ∈ E(G) disebut jembatan (bridge / cut-edge) jika c(G − e) lebih besar dari c(G) (pasti tepat c(G) + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus garis e saja tanpa menghapus kedua simpul ujungnya; periksa apakah kedua ujung e masih saling terhubung; jika tidak, e adalah jembatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf 'barbel' (dua segitiga dihubungkan satu sisi tengah e), menghapus e memecah graf dari 1 menjadi 2 komponen sehingga e satu-satunya jembatan. Keenam sisi pada segitiga bukan jembatan. Latihan: tentukan semua jembatan pada graf lintasan P₅ dan graf pohon bintang K₁,₄.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Tarjan pencari jembatan secara pemrograman.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep kerentanan simpul Bab 8 dengan kerentanan tautan/kabel. Rujukan: West (2001), Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kedua simpul ujung sisi e ketika menguji apakah e adalah jembatan.</p>
  </details>
  <details>
  <summary><h3>B. Teorema jembatan: e jembatan jika dan hanya jika e tidak terletak pada siklus</h3></summary>
  <p><strong>Catatan:</strong> Sisi yang menjadi bagian dari sebuah siklus selalu memiliki jalur cadangan memutar, sehingga tidak mungkin menjadi jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dan menggunakan kriteria siklus sebagai cara tercepat mengenali semua jembatan dalam sebuah graf.</p>
  <h4>Poin bahasan</h4><p>Bukti dua arah: bila e di dalam siklus → hapus e masih ada sisa siklus sebagai jalur cadangan; bila bukan di siklus → tidak ada lintasan lain antar ujungnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi e = {u, v} ∈ E(G) adalah jembatan jika dan hanya jika e tidak berada pada satu pun siklus di dalam graf G.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai semua sisi yang termasuk dalam suatu siklus (segitiga, segiempat, dst.); semua sisi yang tersisa tanpa satu pun siklus yang memuatnya adalah jembatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf 'pancing' (segitiga {1,2,3} disambung ekor 3–4–5), tiga sisi segitiga berada pada siklus sehingga bukan jembatan, sedangkan {3,4} dan {4,5} adalah jembatan. Latihan: tandai seluruh jembatan pada graf rumah (C₄ + segitiga) yang diberi satu ekor panjang 2.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada graf tak berarah sederhana maupun multigraf (dua sisi paralel membentuk siklus panjang 2).</p>
  <h4>Keterkaitan</h4><p>Menjadikan pengecekan jembatan jauh lebih cepat dibandingkan menghapus sisi satu per satu. Rujukan: West (2001), Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira sisi yang menyambung dua siklus berbeda ikut aman padahal sisi itu tidak termasuk siklus mana pun.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan simpul pemutus versus sisi pemutus</h3></summary>
  <p><strong>Catatan:</strong> Memiliki jembatan sering kali melahirkan simpul pemutus, tetapi memiliki simpul pemutus tidak otomatis berarti memiliki jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan secara jernih hubungan sebab-akibat antara jembatan dan simpul pemutus beserta contoh penyangkalnya.</p>
  <h4>Poin bahasan</h4><p>Jika e = {u, v} jembatan dan deg(u) ≥ 2 maka u pasti simpul pemutus; contoh penyangkal kebalikan: graf kupu-kupu (punya simpul pemutus, 0 jembatan); contoh K₂ (punya 1 jembatan, 0 simpul pemutus).</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam graf terhubung G berorde ≥ 3, setiap jembatan {u, v} memiliki setidaknya satu ujung yang menjadi simpul pemutus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kedua contoh kunci (K₂ dan graf kupu-kupu) setiap kali menguji pernyataan hubungan antara jembatan dan simpul pemutus.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf kupu-kupu (dua segitiga bertemu di simpul c) memiliki 1 simpul pemutus (c) tetapi 0 jembatan karena semua 6 sisinya berada di dalam segitiga. Sebaliknya K₂ memiliki 1 jembatan tetapi 0 simpul pemutus. Latihan: rancang graf terhubung berorde 5 yang punya tepat 1 simpul pemutus dan 0 jembatan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dekomposisi blok-cut tree secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 8 dan Bab 9 ke konsep ketaksamaan κ(G) ≤ λ(G) ≤ δ(G) di Bab 10. Rujukan: West (2001), Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 'tidak ada jembatan berarti tidak ada simpul pemutus'.</p>
  </details>
  <details>
  <summary><h3>D. Graf tahan gagal sisi tunggal (2-edge-connected)</h3></summary>
  <p><strong>Catatan:</strong> Suatu jaringan disebut tahan putus satu kabel apabila tidak memiliki satu pun jembatan di dalamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji sifat 2-edge-connected dan mengidentifikasi contoh klasiknya.</p>
  <h4>Poin bahasan</h4><p>Pengertian λ(G) ≥ 2; seluruh graf siklus Cₙ, graf lengkap Kₙ (n ≥ 3), dan graf kupu-kupu bersifat 2-edge-connected.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf terhubung G disebut 2-terhubung-sisi (2-edge-connected) jika G tidak memiliki jembatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah setiap sisi termasuk dalam minimal satu siklus; jika semua sisi tercakup oleh siklus, maka graf bebas jembatan (2-edge-connected).</p>
  <h4>Contoh &amp; latihan</h4><p>Graf roda W₄, kubus Q₃, dan graf kupu-kupu sama-sama 2-edge-connected karena tidak ada satu pun sisi di luar siklus. Latihan: tentukan berapa sisi minimum yang harus ditambahkan ke lintasan P₅ agar berubah menjadi 2-edge-connected.</p>
  <h4>Batas Cakupan</h4><p>Pembangunan jembatan ganda optimal (augmentation problem) menjadi bahasan optimasi graf.</p>
  <h4>Keterkaitan</h4><p>Memberi wawasan praktis untuk desain jaringan komunikasi tahan gangguan. Rujukan: West (2001), Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan graf 2-edge-connected dengan graf 2-connected (padahal graf kupu-kupu tahan 1 sisi putus tapi tidak tahan 1 simpul mati!).</p>
  </details>
  <details>
  <summary><h3>E. Jumlah jembatan pada pohon dan graf dengan sedikit siklus</h3></summary>
  <p><strong>Catatan:</strong> Pohon tidak memuat satu pun siklus, sehingga seluruh sisinya berstatus jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah jembatan pada pohon dan graf yang memiliki tepat satu siklus (unicyclic).</p>
  <h4>Poin bahasan</h4><p>Pada pohon berorde n: seluruh n − 1 sisi adalah jembatan; pada graf terhubung ber-n simpul dan n sisi (1 siklus sepanjang k): tepat n − k jembatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G pohon berorde n, maka banyak jembatan = n − 1. Jika G graf unicyclic berorde n dengan siklus sepanjang k, banyak jembatan = n − k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi seluruh sisi di dalam siklus; kurangkan dari total |E| untuk mendapatkan jumlah jembatan secara instan.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf ber-7 simpul dengan 7 sisi yang membentuk 1 segiempat dan 3 cabang tambahan memiliki tepat 7 − 4 = 3 jembatan. Latihan: hitung banyak jembatan pada graf unicyclic 9 simpul dengan siklus sepanjang 5.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai pengenalan intuisi jembatan; kajian lengkap pohon berada di Buku 24–25.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penghubung alami menuju Rumpun 05 (Pohon, Buku 24). Rujukan: West (2001), Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya sisi di pinggir daun pohon yang merupakan jembatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Keterhubungan dan derajat</h2></summary>
<p><strong>Catatan:</strong> Bab kesepuluh menghubungkan informasi lokal (derajat tiap simpul) dengan ketahanan global (konektivitas simpul κ dan konektivitas sisi λ).</p>
  <details>
  <summary><h3>A. Konektivitas simpul κ(G) dan konektivitas sisi λ(G)</h3></summary>
  <p><strong>Catatan:</strong> Dua angka ini mengukur berapa simpul atau berapa sisi minimum yang harus rusak untuk melumpuhkan sebuah jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai κ(G) dan λ(G) secara tepat untuk graf-graf standar kecil.</p>
  <h4>Poin bahasan</h4><p>Definisi κ(G) (terkecil |S| sehingga G − S tak terhubung atau menyisakan 1 simpul); definisi λ(G) (terkecil |F| sehingga G − F tak terhubung); nilai khusus untuk graf lengkap κ(Kₙ) = λ(Kₙ) = n − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf tak lengkap G, κ(G) adalah ukuran minimum himpunan pemotong simpul; untuk Kₙ, didefinisikan κ(Kₙ) = n − 1. Untuk n ≥ 2, λ(G) adalah ukuran minimum himpunan pemotong sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dari k = 0 (sudah tak terhubung?), k = 1 (ada cut-vertex / bridge?), lalu k = 2, dst., sampai ditemukan jumlah terkecil yang memutus graf.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Pₙ (n ≥ 3): κ = 1, λ = 1. Untuk Cₙ (n ≥ 3): κ = 2, λ = 2. Untuk K₄: κ = 3, λ = 3. Untuk graf kupu-kupu: κ = 1, λ = 2. Latihan: tentukan nilai κ dan λ untuk graf bipartit lengkap K₂,₄ dan kubus Q₃.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian penuh teorema Menger untuk κ(G) ≥ k berada pada jenjang S2.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 8 (κ = 1) dan Bab 9 (λ = 1) dalam satu ukuran numerik terpadu. Rujukan: West (2001), Bab 4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis κ(K₄) = 4 padahal definisi standar menetapkan κ(Kₙ) = n − 1 = 3.</p>
  </details>
  <details>
  <summary><h3>B. Ketaksamaan Whitney: κ(G) ≤ λ(G) ≤ δ(G)</h3></summary>
  <p><strong>Catatan:</strong> Kekuatan sambungan simpul tidak pernah melampaui kekuatan sambungan sisi, dan keduanya selalu dibatasi oleh derajat simpul paling lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan intuisi dan menguji ketaksamaan Whitney pada beragam contoh graf.</p>
  <h4>Poin bahasan</h4><p>Arti δ(G) = derajat minimum; bukti λ(G) ≤ δ(G) (putus semua sisi di satu simpul berderajat δ); bukti κ(G) ≤ λ(G) (konseptual).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap graf sederhana G berorde n ≥ 2: 0 ≤ κ(G) ≤ λ(G) ≤ δ(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung derajat minimum δ(G) lebih dulu sebagai plafon atas cepat bagi λ(G) dan κ(G); bila κ(G) = δ(G), ketiganya otomatis bernilai sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf kubus Q₃ (3-reguler), δ = 3 dan κ = 3, sehingga pasti λ = 3. Pada dua K₄ dihubungkan 1 jembatan, δ = 3, λ = 1, κ = 1 (1 ≤ 1 ≤ 3). Latihan: bangun graf dengan κ = 1, λ = 2, dan δ = 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bukti konstruktif untuk sembarang triple (a, b, c) dengan 1 ≤ a ≤ b ≤ c (teorema Chartrand–Harary).</p>
  <h4>Keterkaitan</h4><p>Menjadi hubungan paling penting di seluruh bab keterhubungan graf dasar. Rujukan: West (2001), Bab 4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila δ(G) = 3, maka graf pasti minimal 3-terhubung (padahal dua K₄ yang terpisah atau dihubungkan 1 sisi sama-sama memiliki δ = 3!).</p>
  </details>
  <details>
  <summary><h3>C. Syarat derajat minimum agar graf pasti terhubung: δ(G) ≥ ⌊n/2⌋</h3></summary>
  <p><strong>Catatan:</strong> Jika setiap simpul terhubung ke minimal separuh simpul lain, mustahil terbentuk dua pulau terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan syarat cukup keterhubungan melalui derajat minimum δ(G) ≥ (n − 1)/2.</p>
  <h4>Poin bahasan</h4><p>Bukti kontradiksi: bila tak terhubung, komponen terkecil berukuran ≤ n/2 sehingga setiap simpul di dalamnya berderajat maksimal n/2 − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika graf sederhana G berorde n memenuhi δ(G) ≥ (n − 1)/2, maka G pasti terhubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas (n − 1)/2; cari derajat minimum δ(G) dari graf; bila δ(G) ≥ (n − 1)/2, langsung simpulkan G terhubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 6, batasnya (6 − 1)/2 = 2,5 → perlu δ ≥ 3 agar dijamin terhubung. Graf 2K₃ (6 simpul) memiliki δ = 2 dan tak terhubung, tepat di bawah batas! Latihan: periksa apakah δ ≥ 3 menjamin keterhubungan untuk graf 7 simpul.</p>
  <h4>Batas Cakupan</h4><p>Syarat cukup saja, bukan syarat perlu (lintasan P₆ terhubung padahal δ = 1).</p>
  <h4>Keterkaitan</h4><p>Menyandingkan syarat derajat lokal dengan syarat jumlah sisi global Bab 7B. Rujukan: West (2001), Bab 4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan batas menjadi δ ≥ n/2 − 1 (yang masih gagal karena 2K₃ memiliki n=6 dan δ=2).</p>
  </details>
  <details>
  <summary><h3>D. Keterhubungan graf dari syarat jumlah derajat sepasang simpul tak bertetangga</h3></summary>
  <p><strong>Catatan:</strong> Bahkan bila satu simpul berderajat rendah, graf tetap terhubung asalkan setiap pasangan tak bertetangga memiliki jumlah derajat ≥ n − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan syarat Ore-style untuk menguji keterhubungan graf tanpa memerlukan semua derajat besar.</p>
  <h4>Poin bahasan</h4><p>Jika u dan v tak bertetangga dengan deg(u) + deg(v) ≥ n − 1, mereka pasti berbagi minimal satu tetangga bersama (jarak ≤ 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika untuk setiap pasang u, v tak bertetangga berlaku deg(u) + deg(v) ≥ n − 1, maka G terhubung dengan diam(G) ≤ 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa pasangan simpul tak bertetangga; bila deg(u) + deg(v) ≥ n − 1, maka jumlah tetangga keduanya (di n − 2 simpul lain) pasti tumpang tindih lewat prinsip sarang merpati.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf bintang K₁,₄ (n = 5), dua daun tak bertetangga hanya punya jumlah derajat 1+1 = 2 (kurang dari 4) tapi tetap terhubung; sedangkan jika n = 5 dan tiap pasangan tak bertetangga berjumlah ≥ 4, maka bahkan diameternya dijamin ≤ 2! Latihan: uji syarat ini pada graf siklus C₅.</p>
  <h4>Batas Cakupan</h4><p>Bukan syarat siklus Hamilton (yang memakai ≥ n dan merupakan bahasan Buku 21).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi jarak ≤ 2 sebelum mendefinisikan diameter secara resmi di Bab 11. Rujukan: West (2001), Bab 4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara syarat keterhubungan (≥ n − 1) dengan syarat Hamilton (≥ n, Buku 21).</p>
  </details>
  <details>
  <summary><h3>E. Kondisi ketika derajat tinggi tetap gagal membuat graf terhubung</h3></summary>
  <p><strong>Catatan:</strong> Graf dengan seluruh simpul berderajat sangat tinggi tetap bisa terpecah menjadi dua kluster rapat yang tidak saling tersambung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun contoh penyangkal terhadap anggapan keliru bahwa derajat besar atau rata-rata tinggi otomatis menjamin keterhubungan.</p>
  <h4>Poin bahasan</h4><p>Konstruksi dua graf lengkap terpisah K_a ∪ K_b; contoh graf berorde 100 dengan δ = 49 namun tetap 2 komponen (2K₅₀).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n genap, 2K_{n/2} adalah graf tak terhubung dengan derajat reguler maksimum sebesar n/2 − 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika menguji dugaan 'graf berderajat ≥ d pasti terhubung', selalu cek apakah 2K_{d+1} dapat masuk ke dalam n simpul (yakni 2(d + 1) ≤ n).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah graf 10 simpul dengan setiap simpul berderajat 4 tampak padat (total 20 sisi), namun tetap bisa terputus sebagai 2K₅ (dua kelompok masing-masing 5 simpul saling lengkap tanpa satu pun penghubung). Latihan: berapa banyak sisi tambahan yang dibutuhkan agar 2K₅ menjadi terhubung dan 2-terhubung?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi contoh penyangkal intuitif.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas tepat teorema δ ≥ (n − 1)/2 dari Bab 10C. Rujukan: West (2001), Bab 4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap derajat rata-rata besar sudah cukup menjamin tidak adanya komponen terisolasi.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan peta indikator lokal versus global keterhubungan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum cara membaca hubungan antara derajat minimum, jumlah sisi, jembatan, simpul pemutus, dan konektivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel sintesis indikator untuk menilai kerentanan jaringan dalam sekali pandang.</p>
  <h4>Poin bahasan</h4><p>Perbandingan empat tingkat: tak terhubung (κ=0), rentan simpul (κ=1, λ≥1), tahan simpul tunggal (κ≥2), dan tahan tinggi (κ≥3).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila ingin jaringan tahan kegagalan satu titik, syarat wajib adalah κ(G) ≥ 2 (yang mensyaratkan δ(G) ≥ 2 dan bebas cut-vertex).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa berurutan: δ(G) ≥ 2? → bebas jembatan? → bebas simpul pemutus? → jika ketiga lolos, jaringan minimal 2-terhubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf kupu-kupu lolos δ ≥ 2 dan lolos bebas jembatan, tetapi gagal di uji simpul pemutus sehingga tingkat ketahanannya tetap κ = 1. Latihan: klasifikasikan empat graf standar (P₄, K₂, C₅, K₁,₃) ke dalam tabel tingkat ketahanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi keandalan probabilistik jaringan (reliabilitas Bernoulli).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum mengukur jarak terjauh (diameter dan jari-jari) di Bab 11. Rujukan: West (2001), Bab 4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira lolos uji δ ≥ 2 sudah otomatis berarti lolos uji bebas simpul pemutus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Diameter graf</h2></summary>
<p><strong>Catatan:</strong> Bab kesebelas mengkuantifikasi seberapa jauh dua simpul bisa terpisah di dalam sebuah jaringan lewat konsep eksentrisitas, jari-jari, pusat, dan diameter.</p>
  <details>
  <summary><h3>A. Eksentrisitas simpul: jarak terjauh dari satu titik acuan</h3></summary>
  <p><strong>Catatan:</strong> Eksentrisitas mengukur kasus terburuk berapa lompatan yang dibutuhkan sebuah simpul untuk mengirim pesan ke simpul paling jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung eksentrisitas ecc(v) untuk setiap simpul pada graf terhubung kecil.</p>
  <h4>Poin bahasan</h4><p>Definisi ecc(v) = max_{u ∈ V} d(v, u); perbedaan antara simpul di tengah (eksentrisitas kecil) dan simpul di pinggir (eksentrisitas besar).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk simpul v dalam graf terhubung G, ecc_G(v) = max { d_G(v, u) : u ∈ V(G) }. Jika G tak terhubung, eksentrisitas bernilai ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari simpul v, daftar lapisan jarak: L₀={v}, L₁=tetangga v, L₂=tetangga baru L₁, dst.; eksentrisitas v adalah indeks lapisan terakhir yang tak kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf lintasan P₅ (1–2–3–4–5): ecc(1) = ecc(5) = 4, ecc(2) = ecc(4) = 3, dan ecc(3) = 2. Latihan: hitung eksentrisitas seluruh simpul pada graf bintang K₁,₄ dan graf P₄ yang salah satu ujungnya diberi segitiga.</p>
  <h4>Batas Cakupan</h4><p>Hanya didefinisikan pada graf tak berarah tanpa bobot.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung bagi jari-jari dan diameter di Bab 11B–11C. Rujukan: Diestel (2017), Bab 1; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata jarak alih-alih jarak maksimum saat menghitung eksentrisitas.</p>
  </details>
  <details>
  <summary><h3>B. Diameter, jari-jari, dan simpul pusat (center) graf</h3></summary>
  <p><strong>Catatan:</strong> Jari-jari adalah eksentrisitas terkecil (posisi terbaik meletakkan server pusat), sedangkan diameter adalah eksentrisitas terbesar (jarak terburuk dalam jaringan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rad(G), diam(G), dan himpunan simpul pusat Center(G) dari sebuah graf terhubung.</p>
  <h4>Poin bahasan</h4><p>Definisi rad(G) = min ecc(v); diam(G) = max ecc(v); Center(G) = {v : ecc(v) = rad(G)}; contoh graf berpusat tunggal vs banyak pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>rad(G) = min_{v ∈ V} ecc(v), diam(G) = max_{v ∈ V} ecc(v), dan Center(G) = { v ∈ V : ecc(v) = rad(G) }.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis nilai ecc(v) di samping setiap simpul; ambil nilai terkecil sebagai rad(G), terbesar sebagai diam(G), dan kumpulkan semua simpul bernilai rad(G) sebagai pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada P₅: rad = 2, diam = 4, Center = {3}. Pada P₄: rad = 2, diam = 3, Center = {2, 3}. Pada Cₙ dan Kₙ, semua simpul adalah pusat (rad = diam). Latihan: tentukan rad, diam, dan Center dari graf 'barbel' (dua K₃ dihubungkan 1 sisi).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penempatan fasilitas berbobot (weighted p-median/p-center).</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan eksentrisitas Bab 11A ke konteks keputusan jaringan. Rujukan: Diestel (2017), Bab 1; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap graf terhubung pasti hanya memiliki tepat 1 simpul pusat.</p>
  </details>
  <details>
  <summary><h3>C. Ketaksamaan rad(G) ≤ diam(G) ≤ 2 · rad(G)</h3></summary>
  <p><strong>Catatan:</strong> Melalui ketaksamaan segitiga yang melewati simpul pusat, jarak dua titik terjauh tidak pernah melebihi dua kali jari-jari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas hubungan antara jari-jari dan diameter pada sembarang graf terhubung.</p>
  <h4>Poin bahasan</h4><p>Bukti rad ≤ diam (min ≤ max); bukti diam ≤ 2·rad lewat simpul pusat c: d(x, y) ≤ d(x, c) + d(c, y) ≤ rad + rad.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap graf terhubung G: rad(G) ≤ diam(G) ≤ 2 · rad(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ketaksamaan ini untuk cek kewajaran: jika hitung manual menghasilkan diam(G) lebih besar dari 2·rad(G), pasti ada kesalahan hitung jarak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bintang K₁,n (n ≥ 2), rad = 1 dan diam = 2 (batas atas tepat tercapai!). Pada siklus C₆, rad = 3 dan diam = 3 (batas bawah tepat tercapai!). Latihan: buktikan bahwa ketaksamaan ini dapat diuji pada graf lengkap Kₙ (n ≥ 2) dengan rad = diam = 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk graf terhubung berhingga.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung ketaksamaan segitiga jarak dari Bab 5D. Rujukan: Diestel (2017), Bab 1; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis diam(G) = 2·rad(G) sebagai persamaan mutlak yang berlaku untuk semua graf.</p>
  </details>
  <details>
  <summary><h3>D. Diameter pada keluarga graf standar (Pₙ, Cₙ, Kₙ, K_{m,n})</h3></summary>
  <p><strong>Catatan:</strong> Mengenali rumus diameter graf dasar memudahkan perbandingan cepat antar-arsitektur jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan membandingkan rumus tertutup diameter untuk graf lintasan, siklus, lengkap, dan bipartit lengkap.</p>
  <h4>Poin bahasan</h4><p>diam(K₁) = 0; diam(Kₙ) = 1 (n ≥ 2); diam(K_{m,n}) = 2 (m,n ≥ 2 atau bintang); diam(Cₙ) = ⌊n/2⌋; diam(Pₙ) = n − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n ≥ 3: diam(Pₙ) = n − 1, diam(Cₙ) = ⌊n/2⌋, dan diam(Kₙ) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek sifat jarak: apakah tiap pasang simpul langsung bertetangga (1), punya tetangga bersama (2), atau harus memutar di siklus/lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf siklus C₇ memiliki diameter ⌊7/2⌋ = 3 (sama seperti C₆ yang juga berdiameter 3). Lintasan P₇ memiliki diameter 6. Latihan: tentukan diameter graf kubus Q₃ dan Q₄ dalam bentuk umum untuk Q_d.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup graf dasar tanpa bobot; rute terpendek berbobot dibahas pada cabang Algoritma Graf.</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi perbandingan efisiensi komunikasi jaringan pada Bab 15 dan Bab 18. Rujukan: Diestel (2017), Bab 1; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis diam(Cₙ) = n/2 untuk n ganjil tanpa pembulatan ke bawah ⌊n/2⌋.</p>
  </details>
  <details>
  <summary><h3>E. Dampak penambahan atau penghapusan sisi terhadap diameter</h3></summary>
  <p><strong>Catatan:</strong> Menambah satu jalan pintas bisa memangkas diameter hampir separuhnya, sedangkan putusnya satu sisi bisa membuat diameter melonjak drastis atau menjadi ∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sensitivitas diameter ketika satu sisi ditambahkan atau dihapus dari graf.</p>
  <h4>Poin bahasan</h4><p>Menambah sisi tidak pernah menaikkan diameter: diam(G + e) ≤ diam(G); menghapus sisi tidak pernah menurunkan diameter: diam(G − e) ≥ diam(G).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap sisi baru e: diam(G + e) ≤ diam(G); bila e jembatan, diam(G − e) = ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan perubahan dengan menghubungkan dua simpul terjauh (efek paling besar) versus menambah sisi antara dua simpul yang sudah berjarak 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintasan P₅ (diam = 4), menambah satu sisi {1, 5} mengubahnya menjadi C₅ sehingga diam turun drastis menjadi 2! Sebaliknya, menghapus satu sisi C₅ mengubahnya menjadi P₅ sehingga diam naik dua kali lipat dari 2 menjadi 4. Latihan: berapa diameter minimum yang dicapai bila 1 sisi ditambahkan ke P₇?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah optimasi graph augmentation untuk target diameter minimum secara algoritmis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan diameter dengan keandalan dan perancangan ulang jaringan desa di Bab 18. Rujukan: Diestel (2017), Bab 1; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah satu sisi sembarang selalu menurunkan diameter minimal sebesar 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum isomorfisme</h2></summary>
<p><strong>Catatan:</strong> Bab kedua belas mengkatalogkan kekeliruan logika dan jebakan hitung yang paling sering muncul saat mengerjakan soal isomorfisme dan keterhubungan.</p>
  <details>
  <summary><h3>A. Menyamakan invarian sama dengan bukti isomorfik</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan logika terbesar dalam topik ini: mengira 'lolos semua syarat perlu' otomatis membuktikan G ≅ H.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dengan tegas implikasi satu arah (G ≅ H → invarian sama) dari kebalikannya yang salah.</p>
  <h4>Poin bahasan</h4><p>Contoh penyangkal: C₆ vs 2K₃ (barisan derajat sama), K₃,₃ vs prisma segitiga (3-reguler sama), serta graf berbarisan derajat sama dengan siklus sama namun profil tetangga berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi hanya sah untuk membuktikan ketidak-isomorfikan (G ≇ H lewat kontraposisi); pembuktian G ≅ H selalu wajib menyertakan bijeksi f eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali merasa 'sepertinya isomorfik karena semua cek sama', hentikan kesimpulan dan tuliskan tabel f(v) lalu cek seluruh |E| sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pernyataan keliru: 'G dan H punya 6 simpul, 9 sisi, dan semua simpul berderajat 3, jadi G ≅ H.' Sanggahan: K₃,₃ dan prisma segitiga memenuhi ketiga hal itu namun K₃,₃ bebas segitiga sedangkan prisma memuat 2 segitiga. Latihan: susun sanggahan serupa untuk dua graf 6 simpul berbarisan (3,3,2,2,1,1).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penalaran dasar teori graf.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang standar bukti Bab 3E. Rujukan: Rosen (2019), Seksi 10.3–10.4; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis kesimpulan 'terbukti isomorfik' tanpa satu pun pemetaan simpul.</p>
  </details>
  <details>
  <summary><h3>B. Terjebak penampilan gambar dan persilangan garis semu</h3></summary>
  <p><strong>Catatan:</strong> Otak manusia cenderung menilai kemiripan bentuk geometris (kotak vs segitiga vs bintang) alih-alih ketetanggaan abstrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi bias visual saat menilai pasangan graf yang sengaja digambar menyilang atau membingungkan.</p>
  <h4>Poin bahasan</h4><p>Bias 'gambar bagus vs gambar kusut'; contoh C₄ berbentuk kupu-kupu; contoh K₄ berbentuk bujur sangkar berdiagonal vs segitiga bertitik tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Keabsahan isomorfisme sepenuhnya bebas dari koordinat gambar dan sudut antar-sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat ragu oleh gambar rumit, konversi segera kedua graf ke daftar ketetanggaan atau matriks adjasensi terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>K₄ yang digambar sebagai segitiga dengan 1 titik di tengah tampak seperti piramida (planar), sedangkan K₄ sebagai bujur sangkar dengan 2 diagonal tampak bersilangan. Keduanya 100% isomorfik lewat pemetaan identitas. Latihan: konversi dua gambar kusut ber-5 simpul ke daftar ketetanggaan dan tentukan apakah keduanya identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori visualisasi graf otomatis (force-directed layout).</p>
  <h4>Keterkaitan</h4><p>Menutup kembali celah intuisi Bab 1A. Rujukan: Rosen (2019), Seksi 10.3–10.4; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menghitung persilangan dua sisi sebagai simpul baru berderajat 4.</p>
  </details>
  <details>
  <summary><h3>C. Bijeksi parsial yang lupa memeriksa bukan-sisi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa bahwa semua sisi di G muncul di H hanya cukup jika |E(G)| = |E(H)| dan semua pemetaan sudah bijektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kekeliruan pemetaan yang memetakan dua simpul berbeda ke simpul sama atau melewatkan sisi tambahan di H.</p>
  <h4>Poin bahasan</h4><p>Tiga cacat umum tabel pemetaan f: (1) tidak bijektif (ada target dobel), (2) tidak memetakan satu sisi G, (3) ada sisi ekstra di H yang prapetanya tak bertetangga di G.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji lengkap memerlukan: f bijektif, |E(G)| = |E(H)|, dan untuk setiap sisi {u, v} ∈ E(G) berlaku {f(u), f(v)} ∈ E(H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan tiga centang wajib: (a) seluruh simpul H muncul tepat 1 kali di kolom hasil, (b) jumlah sisi kedua graf sama, (c) tiap baris sisi G berubah menjadi sisi valid di H.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila kita memetakan P₄ ke C₄ dengan f(1)=1, f(2)=2, f(3)=3, f(4)=4, ketiga sisi P₄ ({1,2},{2,3},{3,4}) memang ada di C₄, tetapi sisi {4,1} di C₄ tidak ada di P₄! Maka f bukan isomorfisme. Latihan: audit dua tabel pemetaan salah yang diberikan.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada graf sederhana tanpa sisi ganda.</p>
  <h4>Keterkaitan</h4><p>Mengamankan ketelitian verifikasi definisi formal Bab 1B. Rujukan: Rosen (2019), Seksi 10.3–10.4; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mencentang 'lolos semua sisi' hanya untuk 3 sisi pertama dan melewatkan sisi penutup siklus.</p>
  </details>
  <details>
  <summary><h3>D. Kekeliruan antara derajat tinggi, jembatan, dan keterhubungan</h3></summary>
  <p><strong>Catatan:</strong> Banyak anggapan intuitif tampak benar tetapi gagal saat diuji oleh contoh penyangkal sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari empat miskonsepsi utama keterhubungan yang sering muncul dalam soal teori maupun aplikasi.</p>
  <h4>Poin bahasan</h4><p>Miskonsepsi 1: tanpa titik terisolasi → terhubung (bantahan: 2K₂). Miskonsepsi 2: δ ≥ 2 → 2-connected (bantahan: 2K₃ atau kupu-kupu). Miskonsepsi 3: ada simpul pemutus → ada jembatan (bantahan: kupu-kupu). Miskonsepsi 4: |E| ≥ n − 1 → terhubung (bantahan: K₃ ∪ K₁).</p>
  <h4>Definisi &amp; notasi</h4><p>Keempat miskonsepsi di atas salah dan wajib diingat bersama masing-masing satu contoh penyangkal terkecilnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji setiap klaim umum dengan tiga graf penguji andalan: 2K₂, K₃ ∪ K₁, dan graf kupu-kupu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seseorang mengklaim 'graf tanpa simpul berderajat 1 tidak mungkin punya jembatan', bantah segera dengan graf barbel (dua K₃ terhubung 1 jembatan: setiap simpul berderajat 2 atau 3, namun tetap punya 1 jembatan!). Latihan: cari contoh penyangkal untuk klaim 'graf reguler 2-derajat pasti terhubung'.</p>
  <h4>Batas Cakupan</h4><p>Daftar kesalahan konseptual tingkat dasar.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh peringatan dari Bab 6 sampai Bab 10. Rujukan: Rosen (2019), Seksi 10.3–10.4; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menerima klaim umum secara intuitif tanpa mencoba membantahnya dengan graf gabungan atau graf kupu-kupu.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa audit cepat sebelum mengunci jawaban</h3></summary>
  <p><strong>Catatan:</strong> Kebiasaan memeriksa ulang selama satu menit menghindari kesalahan sepele yang mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan daftar periksa lima langkah pada setiap soal isomorfisme dan keterhubungan.</p>
  <h4>Poin bahasan</h4><p>Cek 1: apakah definisi graf sederhana/berarah jelas? Cek 2: apakah ∑ deg = 2|E| benar? Cek 3: apakah semua simpul terisolasi terhitung? Cek 4: apakah bukti YA punya bijeksi penuh? Cek 5: apakah bukti TIDAK punya invarian tegas?</p>
  <h4>Definisi &amp; notasi</h4><p>Jawaban tuntas memenuhi konsistensi hitung (jabat tangan) serta kelengkapan argumen bukti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan kelima cek secara berurutan sebelum melanjutkan ke soal berikutnya di Bab 13–15.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada soal graf 6 simpul berbarisan derajat (3,3,2,2,1,0), cek jabat tangan menghasilkan jumlah = 11 (ganjil!) → langsung terdeteksi ada salah hitung derajat atau sisi yang terlewat. Latihan: gunakan daftar periksa lima langkah untuk mengaudit satu solusi contoh lengkap.</p>
  <h4>Batas Cakupan</h4><p>Penutup blok konsep &amp; diagnosis sebelum blok latihan intensif Bab 13–15.</p>
  <h4>Keterkaitan</h4><p>Mengantar pembaca siap penuh menuju Bab 13 (latihan isomorfisme). Rujukan: Rosen (2019), Seksi 10.3–10.4; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Melangkah langsung ke soal sulit tanpa memvalidasi hitungan dasar derajat dan sisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan isomorfisme</h2></summary>
<p><strong>Catatan:</strong> Bab ketiga belas melatih kecepatan dan ketepatan menentukan pasangan graf isomorfik atau tidak isomorfik dari graf kecil hingga graf reguler.</p>
  <details>
  <summary><h3>A. Latihan saringan cepat memakai orde, ukuran, dan barisan derajat</h3></summary>
  <p><strong>Catatan:</strong> Melatih mata langsung menyingkirkan pasangan graf yang jelas berbeda tanpa membuang waktu menyusun tabel pemetaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan enam pasang graf uji dalam waktu singkat dengan mencatat invarian pertama yang berbeda.</p>
  <h4>Poin bahasan</h4><p>Variasi kasus berbeda pada |V|, berbeda pada |E|, dan lolos |V|, |E| namun gugur pada barisan derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Tuliskan selalu nama invarian pembeda beserta pasangan nilai (nilai di G ≠ nilai di H).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan cek dari yang termurah: |V| → |E| → barisan derajat menurun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh soal: G = graf 5 simpul berderajat (3,2,2,2,1) dan H = graf 5 simpul berderajat (3,3,2,1,1). Lolos |V|=5 dan |E|=5, gugur di barisan derajat ((3,2,2,2,1) ≠ (3,3,2,1,1)). Latihan: uji empat pasang graf berorde 5 dan 6 yang diberikan dalam daftar sisi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada eliminasi awal.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 2A–2B. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Salah menjumlahkan derajat sehingga gagal mencocokkan |E| = ∑ deg / 2.</p>
  </details>
  <details>
  <summary><h3>B. Latihan membedakan graf berbarisan derajat identik</h3></summary>
  <p><strong>Catatan:</strong> Ketika barisan derajat sama persis, kita beralih ke senjata berikutnya: siklus C₃/C₄, komponen, dan profil tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan invarian tingkat kedua yang tepat untuk mematahkan pasangan graf yang menipu.</p>
  <h4>Poin bahasan</h4><p>Kasus C₆ vs 2K₃; kasus dua graf 6 simpul berbarisan (3,3,2,2,1,1); kasus dua graf 7 simpul berbarisan (2,2,2,2,2,2,2).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika barisan derajat sama, urutan uji: jumlah komponen → jumlah segitiga C₃ → profil derajat tetangga simpul berderajat ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat dulu apa yang sama; kemudian cari subgraf kecil atau hubungan jarak yang berbeda antara G dan H.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh soal: dua graf berorde 6 dengan barisan (3,3,2,2,1,1). Di G, kedua simpul berderajat 1 menempel pada simpul berderajat 3 yang sama; di H, keduanya menempel pada simpul berderajat 3 berbeda. Profil tetangga langsung memisahkan keduanya. Latihan: bedakan pasangan graf 6 simpul berbarisan (3,3,2,2,2,2) dengan menghitung segitiga.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup graf berorde besar (n ≥ 10).</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 2C–2E. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menyerah terlalu dini dan menebak isomorfik hanya karena barisan derajat sama.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menyusun bijeksi f lengkap pada dua graf isomorfik</h3></summary>
  <p><strong>Catatan:</strong> Latihan konstruktif: menuliskan pemetaan f secara utuh dan memverifikasi setiap sisi agar bukti sah 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun pemetaan isomorfisme pada graf berorde 5 dan 6 dengan tata letak visual berbeda.</p>
  <h4>Poin bahasan</h4><p>Pemilihan simpul jangkar unik; pelacakan tetangga; verifikasi tabel sisi 1-ke-1; pengecekan ulang tidak ada duplikasi target.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti sah memuat tabel pemetaan seluruh n simpul dan daftar verifikasi seluruh |E| sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai derajat unik pada G dan H terlebih dahulu untuk mengunci titik awal; perluas ke tetangganya satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh soal: G memiliki sisi {a,b},{b,c},{c,d},{d,a},{a,c} (berlian) dan H memiliki sisi {1,2},{1,3},{1,4},{2,3},{3,4}. Simpul derajat 3 di G adalah {a,c}, di H adalah {1,3}. Tetapkan f(a)=1, f(c)=3, f(b)=2, f(d)=4; semua 5 sisi cocok! Latihan: cari bijeksi untuk dua tata letak graf 'rumah' berorde 5 dan graf prisma berorde 6.</p>
  <h4>Batas Cakupan</h4><p>Untuk pasangan yang telah dipastikan lolos seluruh invarian dasar.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan teknik Bab 3C dan format Bab 3E. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Melupakan satu sisi diagonal saat memeriksa kecocokan pemetaan.</p>
  </details>
  <details>
  <summary><h3>D. Latihan isomorfisme menggunakan matriks permutasi dan komplemen</h3></summary>
  <p><strong>Catatan:</strong> Pada graf padat (banyak sisi), beralih ke komplemen atau mengecek lewat P A_G Pᵀ = A_H jauh lebih rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih representasi paling hemat—komplemen untuk graf padat, matriks untuk verifikasi akhir.</p>
  <h4>Poin bahasan</h4><p>Uji pasangan graf 6 simpul ber-12 sisi melalui komplemen 3 sisi; verifikasi 1 pemetaan pada matriks 4×4.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf n simpul dengan |E| lebih besar dari C(n,2)/2, graf komplemen Ḡ selalu lebih sederhana daripada G.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |E| komplemen = C(n,2) − |E|; bentuk daftar sisi komplemen; uji isomorfisme di sana dengan bijeksi f yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua graf 5 simpul masing-masing punya 8 sisi: komplemen keduanya hanya punya 10 − 8 = 2 sisi (antara P₃ ∪ 2K₁ atau 2K₂ ∪ K₁). Membandingkan 2 sisi jauh lebih cepat daripada 8 sisi! Latihan: uji dua graf 6 simpul ber-11 sisi lewat komplemennya.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk graf sederhana tak berarah.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 1E dan Bab 4B secara taktis. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Memetakan komplemen lalu keliru mengira Ḡ ≅ H̄ hanya bila f dibalik.</p>
  </details>
  <details>
  <summary><h3>E. Latihan isomorfisme graf 3-reguler kecil</h3></summary>
  <p><strong>Catatan:</strong> Graf reguler melatih pembaca untuk tidak bergantung pada derajat, melainkan pada struktur siklus dan ketetanggaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pasangan graf 3-reguler pada 6 dan 8 simpul (termasuk kubus Q₃ vs tangga Möbius/graf lain).</p>
  <h4>Poin bahasan</h4><p>Perbandingan K₃,₃ vs prisma segitiga (n = 6); pengenalan graf kubus Q₃ (n = 8, bipartit, girth 4) vs graf 3-reguler bersegitiga (girth 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap graf k-reguler berorde n memiliki tepat nk/2 sisi sehingga nilai nk wajib genap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sifat bipartit (ada siklus ganjil?), girth, dan jumlah C₃ serta C₄ pada kedua graf.</p>
  <h4>Contoh &amp; latihan</h4><p>Kubus Q₃ adalah graf 3-reguler 8 simpul tanpa segitiga (girth 4). Jika graf 3-reguler 8 simpul lain memuat satu saja segitiga, ia langsung terbukti tak isomorfik terhadap Q₃! Latihan: tentukan apakah dua graf 3-reguler 8 simpul (keduanya punya 4-siklus) isomorfik atau tidak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi lengkap graf 3-reguler berorde ≥ 10.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 3D. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua graf 3-reguler pada 8 simpul harus isomorfik dengan kubus Q₃.</p>
  </details>
  <details>
  <summary><h3>F. Kunci pemeriksaan mandiri dan rubrik ketuntasan Bab 13</h3></summary>
  <p><strong>Catatan:</strong> Umpan balik ringkas memastikan pembaca mampu membedakan bukti sah dan klaim dangkal sebelum beralih ke latihan komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai sendiri kelengkapan bukti positif dan negatif pada paket latihan Bab 13.</p>
  <h4>Poin bahasan</h4><p>Rubrik 3 kriteria: (1) ketepatan jawaban YA/TIDAK, (2) keabsahan invarian untuk TIDAK, (3) verifikasi seluruh sisi untuk YA.</p>
  <h4>Definisi &amp; notasi</h4><p>Target tuntas Bab 13: tepat membuktikan sedikitnya 4 dari 5 tipe latihan dengan alasan tertulis lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap jawaban sendiri dengan rubrik tiga kriteria di atas; ulangi nomor yang masih belum lengkap verifikasi sisinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh koreksi: jawaban 'G ≇ H karena tidak bisa menemukan bijeksi' dinilai tidak sah; perbaiki menjadi penyebutan invarian spesifik seperti 'G punya segitiga, H tidak'. Latihan: perbaiki dua argumen bukti kurang lengkap yang diberikan.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi diri internal buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang menuju latihan keterhubungan dan komponen di Bab 14. Rujukan: Rosen (2019), Seksi 10.3; West (2001), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa label 'YA/TIDAK' pada kunci tanpa memvalidasi kelengkapan bukti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan komponen</h2></summary>
<p><strong>Catatan:</strong> Bab keempat belas mengasah keterampilan menghitung komponen terhubung, mendeteksi simpul pemutus/jembatan, dan menentukan diameter.</p>
  <details>
  <summary><h3>A. Latihan melabeli komponen dari daftar sisi maupun matriks</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian membaca konektivitas dari teks mentah tanpa harus menggambar indah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan himpunan simpul setiap komponen dan nilai c(G) dari graf berorde 6 hingga 9.</p>
  <h4>Poin bahasan</h4><p>Pelabelan gelombang manual dari daftar sisi; pembacaan blok diagonal tersembunyi dari matriks adjasensi yang barisnya teracak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan jumlah ukuran seluruh komponen selalu tepat sama dengan |V(G)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Coret tiap simpul yang telah masuk ke satu komponen; mulai komponen baru dari simpul tersisa pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V = {1..8} dan E = {{1,5},{2,7},{3,6},{5,8},{2,4}}: komponen 1 = {1,5,8}, komponen 2 = {2,4,7}, komponen 3 = {3,6}, jadi c(G) = 3 (cek: 3+3+2 = 8). Latihan: tentukan semua komponen dan c(G) untuk graf 9 simpul ber-6 sisi.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk graf tak berarah berhingga.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan algoritma manual Bab 6B. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan simpul yang tidak muncul di himpunan sisi E (simpul terisolasi).</p>
  </details>
  <details>
  <summary><h3>B. Latihan menemukan seluruh simpul pemutus dan jembatan sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Dalam satu graf majemuk, pembaca harus mampu membedakan mana simpul yang kritis dan mana sisi yang kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendaftar himpunan lengkap cut-vertex dan bridge pada graf gabungan siklus dan ekor.</p>
  <h4>Poin bahasan</h4><p>Strategi dua tahap: temukan semua siklus dulu → sisi di luar siklus = jembatan → periksa ujung jembatan berderajat ≥ 2 dan titik temu antar-siklus sebagai simpul pemutus.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua sisi yang tidak tergabung pada siklus mana pun adalah jembatan; simpul penghubung dua blok siklus terpisah adalah simpul pemutus meski tanpa jembatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar ulang graf secara sederhana; tandai seluruh siklus; catat jembatan; baru periksa satu per satu kandidat simpul pemutus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf dua segitiga yang dihubungkan satu jalur panjang 2 (ujung–tengah–ujung): ada 2 jembatan (dua sisi jalur), dan 3 simpul pemutus (dua titik tempel segitiga + simpul tengah jalur). Latihan: cari seluruh jembatan dan simpul pemutus pada graf 8 simpul berbentuk kacamata dengan 2 ekor tambahan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memakai algoritma Tarjan low-link.</p>
  <h4>Keterkaitan</h4><p>Menyatukan keterampilan Bab 8 dan Bab 9. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa titik temu dua segitiga sebagai simpul pemutus karena tidak ada jembatan yang menyentuhnya.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menentukan eksentrisitas, jari-jari, pusat, dan diameter</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan tabel jarak mini secara rapi untuk graf terhubung berorde 6 hingga 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dengan tepat ecc(v) setiap simpul serta membaca rad(G), diam(G), dan Center(G).</p>
  <h4>Poin bahasan</h4><p>Penyusunan tabel lapisan BFS mini dari tiap simpul penting; pemanfaatan simetri graf untuk memangkas pekerjaan (simpul simetris punya eksentrisitas sama).</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu uji akhir ketaksamaan rad(G) ≤ diam(G) ≤ 2 · rad(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan simpul yang simetris; hitung jarak terjauh untuk 1 wakil dari tiap kelompok; tarik min dan max.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf lintasan P₄ yang ujung simpul 2-nya diberi 1 daun baru (total 5 simpul, pohon Y tergeser): ecc(ujung) = 3, ecc(simpul derajat 3) = 2, ecc(simpul 3) = 2 → rad = 2, diam = 3, Center = {2, 3}. Latihan: hitung rad, diam, dan Center untuk graf P₆ yang tengahnya diberi dua cabang pendek.</p>
  <h4>Batas Cakupan</h4><p>Graf tak berarah tanpa bobot.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung seluruh prosedur Bab 11A–11C. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung jarak karena terburu-buru melewati jalur memutar bukan jalur terpendek.</p>
  </details>
  <details>
  <summary><h3>D. Latihan mengukur efek penambahan dan penghapusan sisi beruntun</h3></summary>
  <p><strong>Catatan:</strong> Simulasi dinamis: apa yang terjadi pada c(G), jembatan, dan diameter saat 2–3 sisi berubah bertahap?</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak evolusi status keterhubungan graf akibat rangkaian modifikasi sisi.</p>
  <h4>Poin bahasan</h4><p>Pengaruh hapus sisi (pecah komponen vs hapus sisi siklus); pengaruh tambah sisi (gabung komponen vs tutup siklus dan hilangkan jembatan).</p>
  <h4>Definisi &amp; notasi</h4><p>Menambah sisi yang menghubungkan dua ujung luar sebuah lintasan sekaligus menghilangkan seluruh jembatan di antara keduanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui daftar komponen dan jembatan langkah demi langkah setelah setiap perubahan sisi, jangan melompat langsung ke keadaan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Mulai dari P₅ (c=1, 4 jembatan, diam=4). Langkah 1: hapus {2,3} → c=2, 3 jembatan, diam=∞. Langkah 2: tambah {1,5} → c=1, 4 jembatan, diam=4! (pulih jadi P₅ lagi). Langkah 3: tambah {2,3} → menjadi C₅ (c=1, 0 jembatan, diam=2). Latihan: lacak perubahan serupa pada graf barbel.</p>
  <h4>Batas Cakupan</h4><p>Perubahan satu per satu secara manual pada graf kecil.</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 6D, Bab 9B, dan Bab 11E. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah 1 sisi di graf tak terhubung dapat menurunkan diameternya menjadi berhingga bila komponen masih ≥ 3.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menentukan nilai κ(G), λ(G), dan δ(G) serta cek Whitney</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketaksamaan κ ≤ λ ≤ δ pada 4 graf beragam memantapkan pemahaman perbedaan ketahanan simpul dan sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tepat ketiga nilai numerik dan memverifikasi ketaksamaan Whitney.</p>
  <h4>Poin bahasan</h4><p>Graf yang diuji: graf bintang, graf barbel, prisma segitiga, dan bipartit lengkap K₂,₃.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga bilangan wajib memenuhi 0 ≤ κ(G) ≤ λ(G) ≤ δ(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung δ terlebih dahulu; cari apakah graf tak terhubung (0), punya cut-vertex/jembatan (1), atau lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf prisma segitiga: δ = 3, λ = 3, κ = 3. Pada K₂,₃: δ = 2 (tiap simpul di himpunan 3), λ = 2, κ = 2. Latihan: tentukan κ, λ, δ untuk graf kupu-kupu dan graf roda W₅.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada nilai κ dan λ ≤ 4.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan penuh Bab 10A–10B. Rujukan: Rosen (2019), Seksi 10.4; West (2001), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan λ(G) dengan δ(G) pada graf barbel (di mana δ = 2 namun λ = 1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita jaringan terputus</h2></summary>
<p><strong>Catatan:</strong> Bab kelima belas menerjemahkan situasi nyata—jaringan komputer, rute jalan, pipa air, dan relasi sosial—ke model graf keterhubungan.</p>
  <details>
  <summary><h3>A. Pemodelan jaringan komputer dan identifikasi server titik tunggal gagal</h3></summary>
  <p><strong>Catatan:</strong> Single Point of Failure (SPOF) dalam topologi jaringan komputer tidak lain adalah simpul pemutus atau jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan diagram jaringan kantor/kampus menjadi graf lalu menentukan perangkat paling kritis.</p>
  <h4>Poin bahasan</h4><p>Pemetaan router/server → simpul; kabel serat optik → sisi; identifikasi simpul pemutus sebagai SPOF perangkat dan jembatan sebagai SPOF kabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan bebas SPOF perangkat tepat bila κ(G) ≥ 2; bebas SPOF kabel tepat bila λ(G) ≥ 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah denah menjadi daftar (V, E); tandai semua jembatan dan simpul pemutus; sarankan kabel cadangan yang menutup siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua gedung terhubung oleh satu kabel antar-router A dan B (tiap gedung punya 3 switch membentuk cincin): baik A maupun B adalah simpul pemutus, dan kabel A–B adalah jembatan. Menambah 1 kabel cadangan langsung antar dua switch berbeda di kedua gedung menghapus SPOF sepenuhnya. Latihan: rancang penambahan kabel minimum untuk menghapus seluruh SPOF pada denah 3 kluster linear.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas protokol routing jaringan nyata seperti OSPF/BGP atau bandwidth.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8 dan Bab 9 ke rekayasa jaringan dasar. Rujukan: Rosen (2019), Seksi 10.4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menambah kabel cadangan di dalam satu gedung yang sama sehingga kabel antar-gedung tetap menjadi jembatan.</p>
  </details>
  <details>
  <summary><h3>B. Jaringan jalan daerah dan dampak penutupan jembatan akibat banjir</h3></summary>
  <p><strong>Catatan:</strong> Putusnya satu ruas jalan dapat mengisolasi sebuah kecamatan menjadi komponen terpisah atau melipatgandakan jarak tempuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis skenario penutupan ruas jalan sebagai penghapusan sisi serta dampaknya pada ketercapaian dan diameter.</p>
  <h4>Poin bahasan</h4><p>Kota/desa → simpul; jalan dua arah → sisi; ruas rawan putus → uji jembatan; pergeseran jarak terpendek bila bukan jembatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruas yang memutus akses sepenuhnya adalah jembatan; ruas bukan jembatan tetap memperpanjang jarak d(u, v) apabila berada di jalur terpendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus sisi ruas terdampak; periksa apakah graf tetap 1 komponen; jika ya, hitung ulang diameter baru dibandingkan diameter lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 5 desa membentuk cincin C₅ (diam = 2), putusnya 1 jembatan membuat akses antar 2 desa tetangga yang sebelumnya 1 lompatan melonjak menjadi 4 lompatan (diam naik jadi 4), namun tidak ada desa terisolasi. Latihan: analisis dampak penutupan dua ruas sekaligus pada jaringan 6 desa yang diberikan.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan bobot jarak kilometer atau waktu tempuh (ranah algoritma jalur terpendek).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9A dan Bab 11E dengan perencanaan wilayah. Rujukan: Rosen (2019), Seksi 10.4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa apakah kota masih terhubung tanpa mengecek lonjakan jarak tempuh.</p>
  </details>
  <details>
  <summary><h3>C. Kelompok pertemanan dan analisis pulau sosial (komponen)</h3></summary>
  <p><strong>Catatan:</strong> Pada jaringan komunikasi atau media sosial, komponen terhubung merepresentasikan kelompok yang dapat saling menyebarkan informasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung banyak kelompok informasi terpisah dan menentukan sedikitnya tautan baru yang menyatukan seluruh organisasi.</p>
  <h4>Poin bahasan</h4><p>Orang → simpul; kanal komunikasi dua arah → sisi; jumlah pulau komunikasi = c(G); minimum penghubung baru = c(G) − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menyatukan jaringan yang memiliki c(G) komponen terpisah menjadi 1 jaringan utuh, diperlukan tepat minimal c(G) − 1 tautan baru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan anggota ke dalam komponen terpisah; hitung c(G); kurangkan 1 untuk memperoleh minimum kenalan/tautan lintas baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kepanitiaan beranggota 12 orang terpecah menjadi 4 kelompok kerja yang belum saling terhubung. Minimal dibutuhkan 4 − 1 = 3 jalur komunikasi lintas kelompok agar seluruh informasi bisa menyebar ke 12 orang. Latihan: tentukan pula susunan 3 jalur tersebut yang meminimalkan diameter jaringan akhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bobot pengaruh atau analisis sentralitas eigenvector.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 6D–6E ke skenario organisasi. Rujukan: Rosen (2019), Seksi 10.4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan tautan di dalam satu kelompok yang sudah padat sehingga c(G) tidak berkurang.</p>
  </details>
  <details>
  <summary><h3>D. Penempatan titik layanan darurat di simpul pusat jaringan</h3></summary>
  <p><strong>Catatan:</strong> Agar waktu respons maksimum ke seluruh titik kota sekecil mungkin, pos layanan darurat idealnya berada di Center(G).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi optimal satu pos pelayanan memakai perhitungan eksentrisitas dan jari-jari graf.</p>
  <h4>Poin bahasan</h4><p>Optimasi minmax jarak (bukan rata-rata jarak); interpretasi rad(G) sebagai waktu tanggap terburuk minimum; kasus banyak simpul pusat (pilihan setara).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul optimal v* memenuhi ecc(v*) = rad(G), yakni v* ∈ Center(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung eksentrisitas tiap kandidat simpul lokasi; pilih simpul (atau semua simpul) yang memiliki eksentrisitas terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan koridor 6 halte P₆ (1–2–3–4–5–6), menempatkan ambulans di halte 1 memberi jarak terburuk 5, sedangkan di halte 3 atau 4 memberi jarak terburuk hanya 3 (= rad(P₆)). Latihan: tentukan lokasi pusat pada denah 7 persimpangan bercabang yang diberikan.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas penempatan 1 pusat tanpa bobot; kasus multi-pusat menjadi topik riset operasi.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan secara langsung Bab 11B. Rujukan: Rosen (2019), Seksi 10.4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih simpul berderajat tertinggi secara otomatis tanpa memeriksa eksentrisitasnya (terkadang simpul derajat tinggi berada di pinggir!).</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan dua rancangan topologi jaringan lewat isomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Dua proposal jaringan dari vendor berbeda bisa saja tampak sangat berbeda di kertas, namun sebenarnya memiliki topologi (dan kerentanan) identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan uji isomorfisme dan indikator κ, λ, diam untuk memilih rancangan jaringan terbaik secara objektif.</p>
  <h4>Poin bahasan</h4><p>Uji kesamaan topologi (isomorfisme); bila tidak isomorfik, bandingkan biaya (|E|), ketahanan (κ, λ), dan kecepatan terburuk (diam).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua rancangan topologi isomorfik memiliki biaya kabel |E|, ketahanan (κ, λ), dan diameter yang identik 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dulu apakah kedua topologi isomorfik; jika tidak, susun tabel perbandingan (|E|, κ, λ, diam) untuk memilih opsi terbaik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua rancangan ber-6 node sama-sama memakai 9 kabel: Rancangan A berbentuk prisma segitiga (diam = 2, κ = 3) dan Rancangan B berbentuk K₃,₃ (diam = 2, κ = 3). Keduanya tak isomorfik, namun sama kuat dan sama cepat; pilihan beralih ke faktor fisik non-graf. Latihan: bandingkan topologi cincin C₆ vs bintang plus cincin W₅ pada 6 node.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya geografis panjang kabel per meter.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Buku 19 (isomorfisme + keterhubungan + diameter) dalam satu keputusan nyata. Rujukan: Rosen (2019), Seksi 10.4; Diestel (2017), Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih proposal semata-mata karena gambarnya tampak lebih simetris atau modern.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir jumlah komponen</h2></summary>
<p><strong>Catatan:</strong> Bab keenam belas melatih kemampuan menghitung batas bawah dan batas atas jumlah komponen c(G) hanya dari informasi ringkas seperti |V|, |E|, dan derajat.</p>
  <details>
  <summary><h3>A. Batas bawah c(G) ≥ |V| − |E| dan kapan batas itu tepat</h3></summary>
  <p><strong>Catatan:</strong> Hanya dengan dua angka (jumlah simpul dan sisi), kita langsung dapat mematok jumlah komponen minimal sebuah graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas bawah cepat c(G) ≥ max(1, |V| − |E|) dan mengenali syarat tercapainya kesamaan (hutan/tanpa siklus).</p>
  <h4>Poin bahasan</h4><p>Rumus c(G) ≥ |V| − |E|; koreksi batas bawah alami c(G) ≥ 1; syarat tepat c(G) = |V| − |E| ↔ graf tidak memiliki siklus (hutan).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap graf sederhana G: max(1, |V| − |E|) ≤ c(G); kesamaan c(G) = |V| − |E| tercapai tepat bila G asiklik (hutan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |V| − |E|; bila ≤ 0, batas bawahnya tetap 1; bila ≥ 1, gunakan nilai tersebut sebagai batas minimum pasti.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf ber-20 simpul dan 14 sisi pasti memiliki minimal 20 − 14 = 6 komponen (tepat 6 bila tidak ada satu pun siklus!). Graf ber-20 simpul dan 25 sisi hanya memberi batas bawah 1. Latihan: hitung batas bawah c(G) untuk tiga pasangan (|V|, |E|).</p>
  <h4>Batas Cakupan</h4><p>Teori hutan dan pohon secara mendalam dikaji pada Buku 24–25.</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus Bab 6E untuk taksiran cepat tanpa menggambar. Rujukan: West (2001), Bab 1 &amp; Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menulis c(G) ≥ −5 untuk graf ber-10 simpul dan 15 sisi (lupa bahwa c(G) minimal 1).</p>
  </details>
  <details>
  <summary><h3>B. Batas atas c(G) dari jumlah sisi |E|</h3></summary>
  <p><strong>Catatan:</strong> Karena sisi hanya bisa padat maksimal C(m, 2) dalam satu komponen, banyaknya sisi juga memaksa batas atas bagi c(G).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan jumlah komponen maksimum k terbesar yang masih memenuhi |E| ≤ C(n − k + 1, 2).</p>
  <h4>Poin bahasan</h4><p>Pembalikan batas Bab 7D: cari k terbesar sehingga (n − k + 1)(n − k)/2 ≥ |E|; makna intuitif mengumpulkan semua sisi dalam satu klik raksasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G berorde n dan berukuran m, maka c(G) ≤ k_max di mana k_max adalah bilangan bulat terbesar dengan C(n − k_max + 1, 2) ≥ m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari bilangan bulat t terkecil sehingga C(t, 2) ≥ m (ukuran klik terkecil yang memuat m sisi); maka batas atas komponen adalah k_max = n − t + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 10 simpul dan m = 12 sisi: C(5,2)=10 kurang dari 12, C(6,2)=15 ≥ 12 → t = 6. Jadi maksimum komponen adalah 10 − 6 + 1 = 5 (dicapai oleh satu komponen 6 simpul ber-12 sisi + 4 simpul terisolasi). Latihan: tentukan batas atas c(G) untuk n = 9, m = 9.</p>
  <h4>Batas Cakupan</h4><p>Dihitung untuk graf sederhana tanpa sisi ganda.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung hasil ekstrem Bab 7D. Rujukan: West (2001), Bab 1 &amp; Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengambil t terlalu kecil (misal t = 5 untuk m = 12) sehingga tidak ada graf sederhana yang muat menampung seluruh sisi.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir batas atas komponen dari derajat minimum δ(G)</h3></summary>
  <p><strong>Catatan:</strong> Jika setiap simpul wajib punya minimal δ tetangga, setiap komponen harus berisi sedikitnya δ + 1 simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung plafon atas jumlah komponen c(G) ≤ ⌊n / (δ + 1)⌋ dari informasi derajat minimum.</p>
  <h4>Poin bahasan</h4><p>Ukuran tiap komponen ≥ δ + 1 (dicapai oleh K_{δ+1}); akibat c(G)·(δ + 1) ≤ n; kasus δ = 0 memberi batas sepele c(G) ≤ n.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap graf sederhana G berorde n dan derajat minimum δ: c(G) ≤ ⌊n / (δ + 1)⌋.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 1 ke nilai derajat minimum δ; bagi n dengan (δ + 1); bulatkan ke bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah graf 20 simpul dengan setiap simpul berderajat minimal 4 memiliki ukuran tiap komponen minimal 5 simpul, sehingga c(G) ≤ ⌊20/5⌋ = 4 komponen (dicapai oleh 4K₅). Latihan: hitung batas atas c(G) untuk n = 17 dan δ = 3.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk graf sederhana; graf ber-loop atau multi-sisi melanggar syarat ukuran komponen ≥ δ + 1.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali sifat lokal derajat Bab 10C dengan struktur komponen. Rujukan: West (2001), Bab 1 &amp; Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membagi n dengan δ saja alih-alih δ + 1 (lupa menghitung simpul itu sendiri!).</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh keberadaan simpul terisolasi dan derajat 1 terhadap taksiran</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui jumlah pasti simpul berderajat 0 mempertajam batas bawah dan batas atas komponen secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan simpul terisolasi terlebih dahulu sebelum menerapkan rumus batas pada sisa graf.</p>
  <h4>Poin bahasan</h4><p>Pemisahan n' = n − t (dengan t jumlah simpul terisolasi); jumlah sisi tetap m; hasil akhir = t + c(G_sisa).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G memiliki tepat t simpul terisolasi, maka c(G) = t + c(G') di mana G' berorde n − t, berukuran m, dan memiliki δ(G') ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluarkan semua t simpul terisolasi dari hitungan; terapkan batas Bab 16A–16C (dengan δ ≥ 1!) pada graf sisa n − t; tambahkan kembali t.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf 10 simpul, 6 sisi, dengan 2 simpul terisolasi: sisa 8 simpul dan 6 sisi dengan δ' ≥ 1. Batas atas dari δ' ≥ 1 adalah ⌊8/2⌋ = 4, sehingga c(G) ≤ 2 + 4 = 6 (jauh lebih tajam daripada batas tanpa isolasi!). Latihan: taksir rentang c(G) untuk n = 12, m = 5, dengan 3 simpul terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk graf sederhana berhingga.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 6C dengan taksiran rentang Bab 16A–16C. Rujukan: West (2001), Bab 1 &amp; Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan t dua kali saat menjumlahkan kembali hasil batas pada graf sisa.</p>
  </details>
  <details>
  <summary><h3>E. Menggabungkan beberapa batas menjadi satu interval rentang c(G) yang sempit</h3></summary>
  <p><strong>Catatan:</strong> Satu data saja kadang menghasilkan interval lebar, tetapi menggabungkan |V|, |E|, dan δ mempersempit jawaban secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun interval paling ketat [c_min, c_max] dengan mengambil max dari batas bawah dan min dari batas atas.</p>
  <h4>Poin bahasan</h4><p>c_min = max(1, |V| − |E|); c_max = min(k_max_sisi, ⌊|V|/(δ+1)⌋); cek konsistensi c_min ≤ c_max.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas gabungan terbaik: c_min = max dari semua batas bawah valid; c_max = min dari semua batas atas valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketiga batas secara terpisah; iris seluruh intervalnya untuk mendapatkan rentang paling sempit yang mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk graf n = 12, m = 15, δ = 2: batas bawah dari m adalah max(1, 12−15)=1; batas atas dari m adalah t=6 → 12−6+1=7; batas atas dari δ=2 adalah ⌊12/3⌋=4. Interval gabungan paling ketat adalah [1, 4]. Latihan: cari interval [c_min, c_max] untuk n = 15, m = 11, δ = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode spektral (nilai eigen nol matriks Laplacian untuk menghitung c(G) secara eksak).</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak penguasaan estimasi struktur graf tanpa menggambar. Rujukan: West (2001), Bab 1 &amp; Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengambil max dari batas atas bukannya min saat menggabungkan dua informasi.</p>
  </details>
  <details>
  <summary><h3>F. Menaksir komponen pada graf yang kehilangan k sisi</h3></summary>
  <p><strong>Catatan:</strong> Jika k sisi tiba-tiba putus pada graf terhubung, jumlah komponen paling banyak bertambah k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi batas kerusakan terburuk saat sebuah jaringan mengalami k gangguan kabel serentak.</p>
  <h4>Poin bahasan</h4><p>Akibat iterasi Bab 6D sebanyak k kali: c(G) ≤ c(G − F) ≤ c(G) + |F|; keterkaitan dengan nilai λ(G) bila |F| kurang dari λ(G).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan sisi F berukuran k yang dihapus dari graf terhubung G: 1 ≤ c(G − F) ≤ k + 1; khususnya bila k kurang dari λ(G), pasti c(G − F) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan k dengan λ(G): jika k kurang dari λ(G), graf tetap utuh (c = 1); jika tidak, batas kerusakan terburuk adalah k + 1 pulau terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf pohon (λ = 1), putusnya 3 cabang pasti menghasilkan tepat 4 komponen. Pada graf terhubung biasa berorde 10, putusnya 3 kabel sembarang hanya bisa menghasilkan paling banyak 4 komponen. Latihan: tentukan rentang c(G − F) jika 2 sisi dihapus dari C₆.</p>
  <h4>Batas Cakupan</h4><p>Bandingkan terhadap penghapusan k simpul (yang bisa memecah graf bintang K₁,n jadi n komponen hanya dengan menghapus 1 simpul!).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dengan kontras tajam terhadap penghapusan simpul di Bab 8. Rujukan: West (2001), Bab 1 &amp; Bab 4; Diestel (2017), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa menghapus k simpul juga hanya dapat menambah maksimal k komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan isomorfisme dan keterhubungan</h2></summary>
<p><strong>Catatan:</strong> Bab ketujuh belas memadukan kedua separuh buku: memanfaatkan struktur keterhubungan untuk membedakan graf dan menganalisis kelas isomorfisme komponen.</p>
  <details>
  <summary><h3>A. Menggunakan jumlah komponen dan ukuran komponen sebagai pembeda isomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Dua graf tak terhubung isomorfik tepat ketika komponen-komponennya dapat dipasangkan secara bijektif sehingga tiap pasangan saling isomorfik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan atau membantah isomorfisme pada graf tak terhubung melalui dekomposisi komponennya.</p>
  <h4>Poin bahasan</h4><p>Pengurutan multiset ukuran komponen; uji isomorfisme komponen per komponen; contoh 2C₄ vs C₃ ∪ C₅.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G = G₁ ∪ … ∪ Gₖ dan H = H₁ ∪ … ∪ Hₗ, maka G ≅ H ↔ k = l dan ada permutasi π sehingga Gᵢ ≅ H_{π(i)} untuk semua i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah kedua graf menjadi komponen masing-masing; bandingkan jumlah komponen dan ukuran terurutnya; pasangkan komponen berukuran sama lalu uji isomorfisme tiap pasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf G = P₄ ∪ C₃ dan H = K₁,₃ ∪ C₃ memiliki jumlah komponen sama (2) dan daftar ukuran sama (3, 4), tetapi pada komponen ukuran 4 ternyata P₄ ≇ K₁,₃, sehingga G ≇ H! Latihan: uji isomorfisme antara C₃ ∪ P₄ ∪ K₂ dan C₃ ∪ K₂ ∪ P₄ dengan pelabelan acak.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada graf tak berarah berhingga.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 2E (invariansi komponen) dengan Bab 6 (dekomposisi komponen). Rujukan: West (2001), Bab 1 &amp; Bab 4; Rosen (2019), Seksi 10.3–10.4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan G ≅ H hanya karena ukuran komponen terurutnya sama tanpa memeriksa isomorfisme di dalam tiap komponen.</p>
  </details>
  <details>
  <summary><h3>B. Invariansi simpul pemutus, jembatan, dan diameter</h3></summary>
  <p><strong>Catatan:</strong> Jika dua graf sama-sama terhubung, jumlah simpul pemutus, jumlah jembatan, jari-jari, dan diameter keduanya wajib identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan parameter keterhubungan Bab 8–11 sebagai invarian pemisah yang sangat tajam untuk graf terhubung.</p>
  <h4>Poin bahasan</h4><p>Pengawetan jarak d(f(u), f(v)) = d(u, v); pengawetan jumlah cut-vertex, bridge, κ, λ, rad, dan diam.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G ≅ H terhubung, maka diam(G) = diam(H), rad(G) = rad(H), κ(G) = κ(H), λ(G) = λ(H), serta cacah cut-vertex dan jembatan sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat dua graf terhubung lolos uji barisan derajat dan segitiga, bandingkan diameter dan jumlah simpul pemutus/jembatannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua graf 6 simpul berbarisan (3,3,2,2,1,1): satu punya 2 simpul pemutus dan diameter 3, yang lain punya 2 simpul pemutus namun diameter 4 (jalur lebih memanjang). Diameter langsung memisahkan keduanya! Latihan: bedakan dua graf 7 simpul berbarisan (3,2,2,2,2,2,1) memakai jumlah jembatan atau diameter.</p>
  <h4>Batas Cakupan</h4><p>Syarat perlu saja, bukan syarat cukup.</p>
  <h4>Keterkaitan</h4><p>Memperkaya daftar senjata invarian Bab 2. Rujukan: West (2001), Bab 1 &amp; Bab 4; Rosen (2019), Seksi 10.3–10.4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung diameter untuk graf tak terhubung tanpa mencatat nilainya ∞.</p>
  </details>
  <details>
  <summary><h3>C. Mengklasifikasi seluruh graf sederhana terhubung berorde 4 dan 5 (sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Dari 11 graf berorde 4, hanya 6 yang terhubung; mengenalinya membentuk peta mental kilat untuk soal gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui enam graf terhubung berorde 4 beserta profil (|E|, κ, λ, diam) masing-masing.</p>
  <h4>Poin bahasan</h4><p>Daftar 6 graf terhubung n = 4: P₄, K₁,₃, C₄, segitiga berekor (paw), berlian (diamond), dan K₄.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada n = 4, terdapat 11 kelas isomorfisme total yang terbagi atas 6 graf terhubung dan 5 graf tak terhubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun dari jumlah sisi terkecil (|E| = 3: P₄, K₁,₃) naik ke |E| = 4 (C₄, paw), |E| = 5 (diamond), hingga |E| = 6 (K₄).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua graf berorde 4 dengan |E| = 4 yang terhubung hanya C₄ (κ=2, λ=2, diam=2) dan paw (κ=1, λ=1, diam=2); sangat mudah dibedakan lewat jembatan (0 vs 1). Latihan: buat tabel (|E|, barisan derajat, jembatan, diam) untuk keenam graf terhubung berorde 4.</p>
  <h4>Batas Cakupan</h4><p>Graf terhubung berorde 5 (21 buah) hanya disinggung sebagai informasi jumlah tanpa dirinci seluruhnya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3B dengan sudut pandang keterhubungan. Rujukan: West (2001), Bab 1 &amp; Bab 4; Rosen (2019), Seksi 10.3–10.4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan graf segitiga plus 1 titik terisolasi (K₃ ∪ K₁) ke dalam daftar graf terhubung berorde 4.</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan struktur simpul pusat Center(G) untuk memangkas kandidat bijeksi</h3></summary>
  <p><strong>Catatan:</strong> Isomorfisme wajib memetakan simpul pusat G ke simpul pusat H, sehingga pilihan pemetaan awal langsung menyempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan invariansi eksentrisitas ecc_G(v) = ecc_H(f(v)) untuk mengunci titik jangkar bijeksi.</p>
  <h4>Poin bahasan</h4><p>Pemetaan himpunan Center(G) ke Center(H); pemetaan simpul ber-eksentrisitas maksimum (periphery) ke periphery; penggabungan dengan derajat sebagai sidik jari simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f: V(G) → V(H) adalah isomorfisme, maka ecc_H(f(v)) = ecc_G(v) untuk setiap v ∈ V(G).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis pasangan sidik jari (deg(v), ecc(v)) untuk setiap simpul G dan H; pasangkan hanya simpul dengan pasangan angka identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pohon P₅ (1–2–3–4–5) yang diberi 1 cabang pendek di simpul tengah 3 (sisi {3,6}), simpul daun 6 dan simpul daun 1 sama-sama berderajat 1, tetapi eksentrisitasnya berbeda: ecc(6) = 3 sedangkan ecc(1) = ecc(5) = 4! Sidik jari (deg, ecc) langsung memisahkan simpul 6 dari {1, 5}. Sidik jari (deg, ecc) langsung memisahkan keduanya. Latihan: gunakan sidik jari (deg, ecc) untuk menyusun bijeksi pada dua pohon berorde 6.</p>
  <h4>Batas Cakupan</h4><p>Efektif untuk graf berdiameter ≥ 2; pada graf lengkap semua pasangan sama (n−1, 1).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3C (constraint propagation) dengan Bab 11A (eksentrisitas). Rujukan: West (2001), Bab 1 &amp; Bab 4; Rosen (2019), Seksi 10.3–10.4.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan eksentrisitas antar-simpul daun pada pohon bercabang.</p>
  </details>
  <details>
  <summary><h3>E. Kajian sifat isomorfisme pada graf komplemen graf tak terhubung</h3></summary>
  <p><strong>Catatan:</strong> Jika G tak terhubung dengan k komponen, komplemennya Ḡ merupakan graf k-partit lengkap terbungkus yang pasti terhubung dan sangat terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan antara komponen G dan ketahanan keterhubungan Ḡ.</p>
  <h4>Poin bahasan</h4><p>Jika G tak terhubung maka Ḡ terhubung (diam ≤ 2); jika komponen terkecil G berukuran s, maka setiap simpul di Ḡ terhubung ke seluruh simpul di luar komponen asalnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika G = K_a ∪ K_b, maka Ḡ = K_{a, b} dengan κ(Ḡ) = λ(Ḡ) = min(a, b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memodelkan graf bipartit lengkap K_{a,b} sebagai uji isomorfisme, cukup periksa apakah komplemennya berbentuk gabungan dua graf lengkap K_a ∪ K_b.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika graf ber-7 simpul ternyata komplemennya adalah K₃ ∪ K₄, maka tanpa menggambar kita langsung tahu graf aslinya isomorfik dengan K₃,₄ (terhubung, diam = 2, κ = 3, λ = 3). Latihan: tentukan κ, λ, dan diam dari graf yang komplemennya adalah 3K₂.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk graf sederhana tak berarah.</p>
  <h4>Keterkaitan</h4><p>Menutup sintesis teori Bab 1E, Bab 7C, dan Bab 10A sebelum studi kasus puncak Bab 18. Rujukan: West (2001), Bab 1 &amp; Bab 4; Rosen (2019), Seksi 10.3–10.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira komplemen dari K₃ ∪ K₃ adalah K₆.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus jaringan listrik desa</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh perangkat Buku 19 pada satu skenario komprehensif: mengaudit, membandingkan, dan memperkuat jaringan distribusi listrik antardusun.</p>
  <details>
  <summary><h3>A. Pemodelan peta dusun dan gardu menjadi graf tak berarah</h3></summary>
  <p><strong>Catatan:</strong> Langkah pertama rekayasa jaringan adalah menyederhanakan peta geografis menjadi himpunan simpul gardu/dusun V dan saluran distribusi E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun representasi graf sederhana (V, E) beserta tabel derajat dari deskripsi jaringan listrik 8 dusun.</p>
  <h4>Poin bahasan</h4><p>Daftar 8 simpul (G = Gardu Utama, D1–D7 = dusun); 9 saluran distribusi; pengabaian tiang lurus penyangga; pengecekan jumlah derajat = 2|E|.</p>
  <h4>Definisi &amp; notasi</h4><p>Model awal: V = {G, D1, D2, D3, D4, D5, D6, D7} (|V|=8), E = {{G,D1},{G,D2},{D1,D3},{D2,D3},{D3,D4},{D4,D5},{D4,D6},{D5,D6},{D6,D7}} (|E|=9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat semua simpul dan sisi; hitung derajat tiap simpul (G:2, D1:2, D2:2, D3:3, D4:3, D5:2, D6:3, D7:1); pastikan total derajat = 18 = 2 × 9.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari model ini tampak langsung adanya dua lingkar distribusi: {G,D1,D3,D2} di utara dan {D4,D5,D6} di selatan, disambung oleh satu jalur penghubung {D3,D4} serta satu cabang buntu {D6,D7}. Latihan: gambarkan dua tata letak berbeda untuk graf jaringan ini dan pastikan keduanya isomorfik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan daya listrik, tegangan, resistansi kabel, atau aliran beban (load flow).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan Bab 1A dan verifikasi Buku 17 ke studi kasus akhir. Rujukan: Rosen (2019), Seksi 10.3–10.4; Diestel (2017), Bab 1 &amp; Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tiang lurus tanpa percabangan sebagai simpul baru sehingga memanjangkan jarak lompatan semu.</p>
  </details>
  <details>
  <summary><h3>B. Audit kerentanan awal: komponen, jembatan, dan simpul pemutus</h3></summary>
  <p><strong>Catatan:</strong> Sebelum menambah kabel baru, kita harus tahu persis titik mana yang bila tersambar petir atau pohon tumbang akan memadamkan dusun lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan audit lengkap keterhubungan pada model awal 8 dusun.</p>
  <h4>Poin bahasan</h4><p>Uji c(G) = 1 (seluruh dusun tersuplai saat normal); identifikasi jembatan {D3,D4} dan {D6,D7}; identifikasi simpul pemutus D3, D4, dan D6; penentuan κ = 1, λ = 1, δ = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil audit awal: c = 1, jembatan = {{D3,D4}, {D6,D7}}, cut-vertex = {D3, D4, D6}, κ = 1, λ = 1, δ = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai kedua siklus {G,D1,D3,D2} dan {D4,D5,D6}; seluruh sisi di luar siklus tersebut otomatis jembatan; tandai ujung jembatan berderajat ≥ 2 sebagai simpul pemutus.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila saluran {D3,D4} putus, seluruh kelompok selatan {D4,D5,D6,D7} (4 dusun sekaligus!) terpisah dari Gardu Utama G sehingga padam total. Bila {D6,D7} putus, hanya dusun D7 yang padam. Latihan: hitung berapa dusun yang terputus dari G jika gardu D3 mengalami gangguan total.</p>
  <h4>Batas Cakupan</h4><p>Asumsi semua saluran bersifat dua arah (backup transfer dimungkinkan).</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh Bab 8, Bab 9, dan Bab 10 pada kasus nyata. Rujukan: Rosen (2019), Seksi 10.3–10.4; Diestel (2017), Bab 1 &amp; Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa apakah D7 punya kabel tunggal dan melewatkan kerentanan fatal pada saluran tengah {D3,D4}.</p>
  </details>
  <details>
  <summary><h3>C. Analisis jarak terpendek, eksentrisitas, dan diameter awal</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui jarak lompatan terburuk dari Gardu Utama G dan diameter total jaringan menjadi tolok ukur sebelum dilakukan penguatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak tiap dusun dari G, eksentrisitas seluruh simpul, rad(G), diam(G), dan Center(G).</p>
  <h4>Poin bahasan</h4><p>Jarak dari G: D1(1), D2(1), D3(2), D4(3), D5(4), D6(4), D7(5); ecc(G) = 5; ecc(D4) = 3; rad = 3, diam = 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi awal: ecc(G) = 5, diam(G) = 5 (lintasan terpanjang G–D1–D3–D4–D6–D7), rad(G) = 3, Center = {D3, D4}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun lapisan jarak dari G, lalu dari D4 dan D7 untuk memverifikasi nilai eksentrisitas terkecil dan terbesar; uji rad ≤ diam ≤ 2·rad (3 ≤ 5 ≤ 6).</p>
  <h4>Contoh &amp; latihan</h4><p>Dusun D7 adalah titik paling jauh dari Gardu Utama G (5 lompatan). Posisi paling sentral dalam jaringan bukanlah G, melainkan D3 dan D4 (ecc = 3). Latihan: hitung perubahan jarak G ke D7 bila saluran {D3,D4} tidak dipakai dan diganti saluran langsung {D2,D5}.</p>
  <h4>Batas Cakupan</h4><p>Jarak dihitung dalam jumlah segmen saluran (hop count), bukan kilometer aktual.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh Bab 11A–11C. Rujukan: Rosen (2019), Seksi 10.3–10.4; Diestel (2017), Bab 1 &amp; Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan Gardu Utama G otomatis merupakan simpul pusat Center(G) dari graf.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi dua usulan penambahan kabel baru dan uji isomorfisme</h3></summary>
  <p><strong>Catatan:</strong> Anggaran desa hanya cukup untuk menambah 2 kabel cadangan baru; kita membandingkan dua proposal untuk menutup seluruh celah SPOF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dua opsi penambahan 2 sisi agar jaringan menjadi tahan 1 kabel putus dan 1 titik padam (κ ≥ 2, λ ≥ 2).</p>
  <h4>Poin bahasan</h4><p>Opsi A: tambah {D2,D5} dan {D7,G}. Opsi B: tambah {D1,D6} dan {D7,D2}. Evaluasi perubahan jembatan, cut-vertex, κ, λ, dan diameter pada kedua opsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua opsi menaikkan ukuran |E| dari 9 menjadi 11 dan mengubah derajat minimum δ dari 1 menjadi 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap opsi, uji ulang seluruh siklus (hilang semua jembatan?), uji penghapusan 1 simpul (apakah masih terhubung?), hitung ulang jarak G→D7 dan diam(G), lalu cek apakah kedua rancangan isomorfik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Opsi A (+{D2,D5}, +{D7,G}): seluruh simpul tergabung dalam siklus besar sehingga 0 jembatan, 0 simpul pemutus (κ=2, λ=2), dan jarak G→D7 turun dari 5 menjadi tepat 1 lompatan! Latihan: evaluasi Opsi B (+{D1,D6}, +{D7,D2}) lalu bandingkan ecc(G) dan barisan derajatnya terhadap Opsi A.</p>
  <h4>Batas Cakupan</h4><p>Keputusan teknis graf saja; pemilihan akhir di lapangan tetap mempertimbangkan topografi dan biaya aktual kabel.</p>
  <h4>Keterkaitan</h4><p>Memadukan uji isomorfisme (Bab 1–3) dengan evaluasi keterhubungan (Bab 8–11) dan Bab 15E. Rujukan: Rosen (2019), Seksi 10.3–10.4; Diestel (2017), Bab 1 &amp; Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Hanya menambahkan 1 kabel {D2,D5} lalu mengklaim seluruh jaringan aman (padahal D7 masih berupa cabang buntu dengan jembatan {D6,D7}!).</p>
  </details>
  <details>
  <summary><h3>E. Sintesis penutup: alur kerja lengkap isomorfisme dan keterhubungan</h3></summary>
  <p><strong>Catatan:</strong> Seluruh isi Buku 19 bermuara pada satu kebiasaan analisis terstruktur sebelum melangkah ke jalur Euler, Hamilton, dan pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum alur kerja audit struktur graf dari representasi hingga rekomendasi penguatan jaringan.</p>
  <h4>Poin bahasan</h4><p>Enam tahap terpadu: (1) modelkan (V, E), (2) cek invarian &amp; isomorfisme bila membandingkan dua rancangan, (3) petakan komponen c(G), (4) tandai jembatan &amp; simpul pemutus, (5) ukur κ, λ, rad, diam, (6) usulkan penguatan berbasis siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar keluar Buku 19: mampu membuktikan/membantah isomorfisme graf kecil dan mengaudit keterhubungan jaringan sederhana secara menyeluruh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan keenam tahap tersebut sebagai daftar periksa tetap pada proyek analisis jaringan maupun persiapan memasuki Buku 20.</p>
  <h4>Contoh &amp; latihan</h4><p>Refleksi akhir: apabila petugas inspeksi ingin menelusuri setiap kabel listrik tepat satu kali tanpa mengulang (Eulerian), mereka kini berpindah ke Buku 20 (Jalur dan Sirkuit Euler) dengan syarat kunci graf terhubung (c = 1) dan seluruh derajat genap. Latihan: buat rancangan 1 jaringan 7 simpul orisinal beserta laporan audit lengkap 6 tahap.</p>
  <h4>Batas Cakupan</h4><p>Penutup cakupan Buku 19; topik jalur/sirkuit Euler dilanjutkan pada Buku 20 dan siklus Hamilton pada Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 19 secara tuntas dan mengantarkan pembaca langsung ke Buku 20 (Jalur dan Sirkuit Euler). Rujukan: Rosen (2019), Seksi 10.3–10.4; Diestel (2017), Bab 1 &amp; Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencari lintasan Euler pada Buku 20 tanpa memeriksa syarat keterhubungan dasar dari Buku 19 terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Diestel, R. (2017). <em>Graph Theory</em> (Ed. 5). Springer, Bab 1 (The Basics) dan Bab 3 (Connectivity).</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (Ed. 8). McGraw-Hill Education, Seksi 10.3 (Representing Graphs and Graph Isomorphism) dan Seksi 10.4 (Connectivity).</li>
  <li>West, D. B. (2001). <em>Introduction to Graph Theory</em> (Ed. 2). Prentice Hall, Bab 1 (Fundamental Concepts) dan Bab 4 (Connectivity and Paths).</li>
</ul>
</details>
