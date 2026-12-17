<h1>Pohon: Sifat, Pohon Berakar, dan Pohon Biner</h1>

<h2>Identitas Buku dan Batas Cakupan</h2>
<ul>
  <li><strong>Bidang:</strong> 01. MATEMATIKA</li>
  <li><strong>Cabang:</strong> Matematika Diskrit</li>
  <li><strong>Rumpun:</strong> 05. Pohon, Algoritma, dan Optimasi Graf</li>
  <li><strong>Berkas:</strong> Blueprint Buku 24.md</li>
  <li><strong>Struktur:</strong> 19 bab, 98 subbab (seluruh subbab memuat 7 label wajib dan 1 label opsional <em>Kesalahan umum</em> di posisi terakhir)</li>
</ul>
<p><strong>Batas Cakupan:</strong> sifat dasar pohon, pohon berakar, dan pohon biner sebagai struktur — graf asiklik dan hutan, daun serta barisan derajat pohon, teorema $e = v - 1$ dan $e = v - c$ beserta pembuktiannya, enam karakterisasi ekuivalen pohon, sifat bipartit dan jembatan, metrik jarak (eksentrisitas, radius, diameter, pusat, dan <em>centroid</em>), isomorfisme pohon tak berakar, rumus Cayley dan bijeksi kode Prüfer, kosakata pohon berakar (orang tua, anak, leluhur, keturunan), level, kedalaman, tinggi, panjang lintasan internal/eksternal, pohon berurutan dan korespondensi LCRS, pohon $m$-ari umum/penuh/lengkap/sempurna, rumus pencacahan $(v, i, \ell)$ dan batas tinggi $h \ge \lceil \log_m \ell \rceil$, pohon biner (jenis, induksi struktural, $n_0 = n_2 + 1$, pohon biner diperluas), bilangan Catalan, pohon ekspresi aritmetika dan logika, serta pohon keputusan, kode prefiks biner, dan rata-rata panjang kode. Pohon perentang beserta penelusuran pohon penuh (praorder, in-order, pascaorder) menjadi milik <strong>Buku 25</strong> (<em>Pohon Perentang dan Penelusuran Pohon</em>); pohon perentang minimum (Kruskal dan Prim) menjadi milik <strong>Buku 26</strong>; penelusuran graf umum BFS dan DFS menjadi milik <strong>Buku 28</strong>; serta struktur data pohon dinamis sebagai implementasi kode (AVL, Red-Black, B-Tree, Heap) menjadi milik cabang <strong>Ilmu Komputer</strong>.</p>

<h2>Daftar Bab Buku 24</h2>
<ol>
  <li>Bab 1: Gagasan Pohon, Hutan, dan Graf Asiklik (5 subbab)</li>
  <li>Bab 2: Daun (Leaves), Derajat, dan Sifat Penghapusan (5 subbab)</li>
  <li>Bab 3: Hubungan Simpul dan Sisi pada Pohon (e = v − 1) (5 subbab)</li>
  <li>Bab 4: Hutan dan Rumus Komponen (e = v − c) (5 subbab)</li>
  <li>Bab 5: Karakterisasi Ekuivalen Pohon (Enam Syarat Setara) (6 subbab)</li>
  <li>Bab 6: Ketunggalan Lintasan, Jembatan, dan Sifat Bipartit Pohon (5 subbab)</li>
  <li>Bab 7: Jarak, Eksentrisitas, Radius, Diameter, dan Pusat Pohon (5 subbab)</li>
  <li>Bab 8: Isomorfisme Pohon Tak Berakar dan Pencacahan Dasar (5 subbab)</li>
  <li>Bab 9: Rumus Cayley dan Barisan Prüfer (Pohon Berlabel) (5 subbab)</li>
  <li>Bab 10: Pengantar Pohon Berakar dan Relasi Hierarkis (5 subbab)</li>
  <li>Bab 11: Kedalaman, Aras (Level), dan Tinggi Pohon Berakar (5 subbab)</li>
  <li>Bab 12: Pohon Berurutan (Ordered Trees) dan Struktur Hierarki (5 subbab)</li>
  <li>Bab 13: Pohon m-ari Penuh dan Lengkap (5 subbab)</li>
  <li>Bab 14: Rumus Pencacahan Pohon m-ari Penuh (v, i, ℓ) (6 subbab)</li>
  <li>Bab 15: Batas Tinggi dan Jumlah Daun Pohon m-ari (5 subbab)</li>
  <li>Bab 16: Pohon Biner: Jenis, Kesetimbangan, dan Sifat Rekursif (6 subbab)</li>
  <li>Bab 17: Bilangan Catalan dan Pencacahan Pohon Biner (5 subbab)</li>
  <li>Bab 18: Pohon Ekspresi dan Representasi Aritmetika (5 subbab)</li>
  <li>Bab 19: Pohon Keputusan, Kode Prefiks, dan Sintesis ke Buku 25 (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan Pohon, Hutan, dan Graf Asiklik</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka mendefinisikan pohon sebagai graf terhubung tanpa siklus serta membedakannya dari hutan dan graf bersiklus dengan contoh konkret.</p>

  <details>
  <summary><h3>A. Definisi graf asiklik, hutan, dan pohon</h3></summary>

  <p><strong>Catatan:</strong> Membedakan graf asiklik (bebas siklus), hutan (kumpulan komponen pohon), dan pohon (graf asiklik terhubung).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan graf asiklik (bebas siklus), hutan (kumpulan komponen pohon), dan pohon (graf asiklik terhubung).</p>
  <h4>Poin bahasan</h4><p>Graf asiklik adalah graf sederhana tanpa siklus sepanjang apa pun; Hutan adalah graf asiklik yang dapat terdiri atas satu atau lebih komponen terhubung; Pohon adalah hutan yang terhubung sehingga hanya memiliki tepat satu komponen; Sifat pohon melarang loop dan sisi paralel karena keduanya membentuk siklus panjang 1 atau 2.</p>
  <h4>Definisi &amp; notasi</h4><p>$T=(V,E)$ pohon; $F=(V,E)$ hutan; $c(G)$ banyak komponen terhubung (Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Graf sederhana $G$ adalah pohon bila dan hanya bila $G$ terhubung dan tidak memuat siklus (West, 2001, Bab 2.1). Uji cepat: (1) pastikan tidak ada loop/sisi paralel; (2) periksa keterhubungan; (3) periksa ketiadaan siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lintasan $P_4$ ($v=4, e=3$) adalah pohon; dua $P_3$ terpisah ($v=6, e=4$) adalah hutan bukan pohon. Latihan: apakah satu simpul terisolasi $K_1$ termasuk pohon? (jawab: ya, karena $K_1$ terhubung dan tidak memuat siklus).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau graf berhingga tak berarah; pohon tak berhingga dan arboresensi berarah berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik masuk seluruh Buku 24 dan terhubung ke konsep keterhubungan serta siklus pada Buku 17–21.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap graf tanpa siklus pasti terhubung, sehingga keliru menyebut hutan multi-komponen sebagai pohon.</p>
  </details>

  <details>
  <summary><h3>B. Pohon trivial dan keluarga pohon dasar ($K_1, K_2, P_n, K_{1,n}$)</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi keluarga pohon dasar beserta struktur simpul dan derajatnya sebagai bahan uji teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi keluarga pohon dasar beserta struktur simpul dan derajatnya sebagai bahan uji teorema.</p>
  <h4>Poin bahasan</h4><p>Pohon trivial $K_1$ memiliki satu simpul dan nol sisi; Pohon lintasan $P_n$ membentuk rantai dengan dua simpul ujung berderajat 1; Pohon bintang $K_{1,n}$ memiliki satu simpul pusat berderajat $n$ dan $n$ simpul daun.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_n$ lintasan dengan $n$ simpul ($n \ge 1$); $K_{1,n}$ graf bipartit lengkap bintang dengan $n+1$ simpul (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $P_n$ ($n \ge 2$): $v=n, e=n-1$, dua simpul berderajat 1 dan $n-2$ simpul berderajat 2. Pada $K_{1,n}$ ($n \ge 1$): $v=n+1, e=n$, satu simpul berderajat $n$ dan $n$ simpul berderajat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $P_5$ memiliki 5 simpul, 4 sisi, dan barisan derajat $(2,2,2,1,1)$. Latihan: berapa banyak sisi dan simpul berderajat 1 pada pohon bintang $K_{1,6}$? (jawab: $e=6$ sisi dan 6 simpul berderajat 1, plus 1 simpul pusat berderajat 6).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penamaan pohon berakar atau pengurutan simpul yang baru dibahas mulai Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menyediakan contoh pembanding standar untuk seluruh pembuktian induksi pada Bab 2–7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $K_{1,1}$ berbeda dari $P_2$ atau menghitung $P_n$ sebagai graf dengan $n$ sisi alih-alih $n$ simpul.</p>
  </details>

  <details>
  <summary><h3>C. Ular pohon (caterpillar) dan pohon bertubuh cabang sederhana</h3></summary>

  <p><strong>Catatan:</strong> Mengenali struktur pohon tak seimbang seperti ulat pohon dan pohon ganda-bintang sebagai penyangkal intuisi keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali struktur pohon tak seimbang seperti ulat pohon dan pohon ganda-bintang sebagai penyangkal intuisi keliru.</p>
  <h4>Poin bahasan</h4><p>Caterpillar adalah pohon yang jika seluruh daunnya dihapus menghasilkan lintasan (tulang punggung); Bintang ganda $S_{a,b}$ menghubungkan dua pusat berderajat $a+1$ dan $b+1$ oleh satu sisi; Pohon non-caterpillar terkecil adalah pohon bersudut tiga dengan setiap lengan sepanjang 2 ($v=7$).</p>
  <h4>Definisi &amp; notasi</h4><p>$S_{a,b}$ bintang ganda dengan $a+b+2$ simpul; tulang punggung (*spine*) berupa lintasan $P_k$ (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah pohon $T$ adalah caterpillar: (1) hapus semua simpul berderajat 1 dari $T$; (2) periksa apakah graf sisa berupa lintasan tunggal atau graf kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $S_{2,3}$ memiliki $v=2+3+2=7$ simpul dan $e=6$ sisi; menghapus 5 daun menyisakan $P_2$. Latihan: apakah pohon hasil menempelkan 1 daun pada masing-masing 3 ujung $K_{1,3}$ (total $v=7$) merupakan caterpillar? (jawab: bukan, karena menghapus 3 daun menyisakan $K_{1,3}$ yang bukan lintasan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas enumerasi jumlah caterpillar non-isomorfik yang berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Memperkaya intuisi bentuk pohon di luar $P_n$ dan bintang, berguna saat menguji pusat/diameter di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membayangkan semua pohon selalu berbentuk hierarki simetris seperti pohon biner lengkap.</p>
  </details>

  <details>
  <summary><h3>D. Mengidentifikasi bukan-pohon: siklus tersembunyi dan diskontinuitas</h3></summary>

  <p><strong>Catatan:</strong> Mendiagnosis mengapa suatu graf gagal menjadi pohon secara cepat berdasarkan keberadaan siklus atau keterputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis mengapa suatu graf gagal menjadi pohon secara cepat berdasarkan keberadaan siklus atau keterputusan.</p>
  <h4>Poin bahasan</h4><p>Graf dapat gagal menjadi pohon karena memuat siklus, tidak terhubung, atau keduanya; Uji sederhana jumlah sisi $e \ne v-1$ langsung menggugurkan status pohon; Kasus $e = v-1$ saja tidak cukup jika graf memiliki siklus di satu komponen dan simpul terisolasi di komponen lain.</p>
  <h4>Definisi &amp; notasi</h4><p>$G = C_3 \cup K_1$ gabungan saling lepas segitiga dan satu simpul terisolasi (Epp, 2020, Bab 10.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis: (1) hitung $v$ dan $e$; jika $e \ne v-1$, bukan pohon; (2) jika $e = v-1$, periksa apakah ada siklus atau komponen terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $G = C_3 \cup K_1$ mempunyai $v=4, e=3$ (memenuhi $e=v-1$), tetapi bukan pohon karena memuat siklus $C_3$ dan tidak terhubung. Latihan: graf $H = C_4 \cup P_2$ memiliki $v=6, e=5$; mengapa $H$ bukan pohon? (jawab: tidak terhubung dan memuat siklus $C_4$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma DFS pendeteksi siklus graf umum yang menjadi milik Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 5 yang membuktikan kesetaraan enam syarat karakterisasi pohon.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan graf pasti pohon hanya karena memenuhi persamaan $e = v - 1$ tanpa memeriksa keterhubungan atau asiklisitas.</p>
  </details>

  <details>
  <summary><h3>E. Contoh pemodelan nyata pohon tak berakar</h3></summary>

  <p><strong>Catatan:</strong> Memetakan struktur masalah nyata (jaringan tanpa redundansi, silsilah dasar, pohon filogenetik) ke dalam graf pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan struktur masalah nyata (jaringan tanpa redundansi, silsilah dasar, pohon filogenetik) ke dalam graf pohon.</p>
  <h4>Poin bahasan</h4><p>Jaringan komunikasi minimal tanpa jalur cadangan memodelkan hubungan simpul sebagai pohon; Struktur molekul hidrokarbon jenuh asiklik (alkana $C_n H_{2n+2}$) membentuk pohon dengan derajat karbon paling banyak 4; Pohon berbeda dari bagan organisasi berakar karena belum menetapkan simpul pimpinan tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Alkana $C_n H_{2n+2}$: graf karbon memiliki $n$ simpul dengan $\deg(u) \le 4$ (Bondy & Murty, 2008, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) tetapkan entitas sebagai simpul; (2) tetapkan tautan langsung sebagai sisi; (3) verifikasi ketiadaan siklus tertutup (redundansi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: butana ($C_4 H_{10}$) memiliki dua isomer kerangka karbon yang merupakan dua pohon non-isomorfik dengan $v=4$: lintasan $P_4$ ($n$-butana) dan bintang $K_{1,3}$ (isobutana). Latihan: berapa banyak ikatan karbon–karbon pada heksana ($C_6 H_{14}$)? (jawab: $e = 6 - 1 = 5$ ikatan).</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan topologi graf tanpa pembahasan kimia kuantum atau desain jaringan komputer fisik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks terapan sebelum formalisasi sifat kombinatorik di Bab 2–4 dan isomer pohon di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan hubungan redundan atau ikatan cincin (sikloalkana) ke dalam model pohon tanpa memeriksa syarat asiklik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Daun (Leaves), Derajat, dan Sifat Penghapusan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas peran simpul berderajat 1 (daun) sebagai tuas utama induksi pada pohon, termasuk keberadaan minimal dua daun pada setiap pohon non-trivial.</p>

  <details>
  <summary><h3>A. Definisi daun dan simpul dalam pada pohon tak berakar</h3></summary>

  <p><strong>Catatan:</strong> Mengklasifikasikan simpul pohon menjadi daun (derajat 1) dan simpul dalam (derajat $\ge 2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan simpul pohon menjadi daun (derajat 1) dan simpul dalam (derajat $\ge 2$).</p>
  <h4>Poin bahasan</h4><p>Daun (*leaf* atau *pendant vertex*) pada graf tak berarah adalah simpul berderajat tepat 1; Simpul dalam (*internal vertex*) adalah simpul berderajat minimal 2; Pada pohon trivial $K_1$, satu-satunya simpul berderajat 0 sehingga tidak memiliki daun menurut konvensi graf tak berakar.</p>
  <h4>Definisi &amp; notasi</h4><p>$L(T) = \{u \in V(T) : \deg(u) = 1\}$ himpunan daun; $\ell = |L(T)|$ banyak daun (Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi simpul pohon $T$ dengan $|V(T)| \ge 2$: setiap simpul memenuhi $\deg(u) \ge 1$, terbagi atas daun ($\deg = 1$) dan simpul dalam ($\deg \ge 2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon bintang $K_{1,4}$ ($v=5$) memiliki 4 daun dan 1 simpul dalam berderajat 4. Latihan: tentukan banyak daun dan simpul dalam pada lintasan $P_7$! (jawab: 2 daun di kedua ujung dan 5 simpul dalam berderajat 2).</p>
  <h4>Batas Cakupan</h4><p>Konvensi daun pada pohon berakar (simpul tanpa anak, termasuk akar $K_1$) dibedakan secara khusus di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar klaim induksi pada Bab 3 dan perhitungan barisan derajat pohon pada Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap akar pada pohon berakar sama dengan simpul dalam tanpa memeriksa apakah akarnya berderajat 1.</p>
  </details>

  <details>
  <summary><h3>B. Teorema keberadaan minimal dua daun pada pohon ($v \ge 2$)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap pohon berhingga dengan minimal dua simpul pasti memiliki sekurang-kurangnya dua daun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap pohon berhingga dengan minimal dua simpul pasti memiliki sekurang-kurangnya dua daun.</p>
  <h4>Poin bahasan</h4><p>Bukti lintasan terpanjang (*extremal principle*): ambil lintasan $P = v_0 v_1 \dots v_k$ terpanjang di $T$; Ujung $v_0$ dan $v_k$ tidak boleh bertetangga dengan simpul di luar $P$ karena akan memperpanjang $P$; Ujung $v_0$ dan $v_k$ juga tidak boleh bertetangga dengan simpul lain di dalam $P$ karena akan membentuk siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>$P = (v_0, v_1, \dots, v_k)$ lintasan sederhana maksimum dengan panjang $k \ge 1$ (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lema daun: setiap pohon berhingga $T$ dengan $|V(T)| \ge 2$ memiliki minimal 2 daun, yaitu kedua ujung lintasan terpanjang mana pun di $T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah pohon $T$ memiliki derajat maksimum $\Delta(T) = 2$, maka $T$ tepat memiliki 2 daun dan pasti berupa lintasan $P_v$. Latihan: apakah graf hingga dengan semua simpul berderajat $\ge 2$ selalu memuat siklus? (jawab: ya, karena jika asiklik maka tiap komponen non-trivial wajib punya minimal 2 daun).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi pohon tak berhingga seperti sinar (*ray*) satu arah yang hanya punya satu simpul ujung.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada Bab 2C untuk mengkonstruksi bukti induksi penghapusan daun.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua ujung lintasan terpanjang bisa identik; padahal karena $v \ge 2$ dan $T$ terhubung, panjang $k \ge 1$ sehingga $v_0 \ne v_k$.</p>
  </details>

  <details>
  <summary><h3>C. Penghapusan dan penambahan daun melestarikan sifat pohon</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa menghapus satu daun dari pohon menghasilkan pohon yang lebih kecil, begitu pula sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa menghapus satu daun dari pohon menghasilkan pohon yang lebih kecil, begitu pula sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Menghapus daun $u$ beserta satu-satunya sisi insidennya tidak dapat menciptakan siklus baru; Keterhubungan terjaga karena lintasan sederhana antara dua simpul lain $x, y \ne u$ tidak mungkin melewati simpul berderajat 1; Menambahkan simpul baru yang dihubungkan oleh tepat 1 sisi ke simpul mana pun pada pohon selalu menghasilkan pohon baru.</p>
  <h4>Definisi &amp; notasi</h4><p>$T - u$ subgraf terinduksi setelah menghapus simpul $u$ dan sisi insidennya (Wilson, 1996, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema pelestarian: jika $T$ pohon dengan $v \ge 2$ dan $u$ daun di $T$, maka $T - u$ adalah pohon dengan $v-1$ simpul dan $e-1$ sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghapus satu daun dari $K_{1,4}$ ($v=5, e=4$) menghasilkan $K_{1,3}$ ($v=4, e=3$) yang tetap pohon. Latihan: bila $T$ pohon dengan 8 simpul, berapa banyak simpul dan sisi yang tersisa setelah 3 kali penghapusan daun berurutan? (jawab: $v=5$ simpul dan $e=4$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghapusan simpul dalam (derajat $\ge 2$) yang langsung memutus pohon menjadi beberapa komponen.</p>
  <h4>Keterkaitan</h4><p>Merupakan langkah induktif utama bagi bukti $e = v - 1$ di Bab 3 dan pengkodean Prüfer di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghapus simpul dalam secara sembarangan dan mengasumsikan graf hasilnya tetap terhubung.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan jumlah daun dengan derajat simpul dalam</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus eksak jumlah daun pohon berdasarkan distribusi derajat simpul dalamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus eksak jumlah daun pohon berdasarkan distribusi derajat simpul dalamnya.</p>
  <h4>Poin bahasan</h4><p>Kombinasikan Lema Jabat Tangan $\sum \deg(u) = 2e$ dengan identitas $e = v - 1$; Pisahkan kontribusi daun ($\deg = 1$) dari simpul berderajat $k \ge 2$; Setiap simpul berderajat $k \ge 3$ menyumbang tambahan $(k-2)$ daun di atas basis dua daun.</p>
  <h4>Definisi &amp; notasi</h4><p>$n_k$ menyatakan banyak simpul berderajat $k$ dalam pohon $T$; $\ell = n_1$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas daun: $\ell = 2 + \sum_{k \ge 3} (k - 2) n_k$. Perhatikan bahwa simpul berderajat 2 ($k=2$) tidak memengaruhi jumlah daun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pohon memiliki 2 simpul berderajat 4, 1 simpul berderajat 3, dan 5 simpul berderajat 2; maka $\ell = 2 + (4-2)(2) + (3-2)(1) = 7$ daun. Latihan: tentukan banyak daun pada pohon dengan 3 simpul berderajat 3 dan 4 simpul berderajat 2! (jawab: $\ell = 2 + 1(3) = 5$ daun).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pohon berhingga ($v \ge 2$); hutan memerlukan koreksi $+2c$ untuk $c$ komponen non-trivial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung Lema Jabat Tangan dari Buku 17 ke sifat ekstremal pohon dan barisan derajat di Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan simpul berderajat 2 sebagai penambah jumlah daun atau lupa suku konstan $+2$ pada rumus $\ell$.</p>
  </details>

  <details>
  <summary><h3>E. Syarat realisasi barisan derajat sebagai sebuah pohon</h3></summary>

  <p><strong>Catatan:</strong> Menentukan apakah suatu barisan bilangan bulat positif dapat diwujudkan sebagai barisan derajat pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu barisan bilangan bulat positif dapat diwujudkan sebagai barisan derajat pohon.</p>
  <h4>Poin bahasan</h4><p>Setiap bilangan $d_i$ harus memenuhi $d_i \ge 1$ untuk $v \ge 2$; Jumlah total derajat wajib tepat sama dengan $2v - 2$; Cukupnya kedua syarat ini dibuktikan lewat induksi dengan memasangkan simpul derajat 1 ke simpul derajat terbesar $\ge 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan $(d_1, d_2, \dots, d_v)$ dengan $d_1 \ge d_2 \ge \dots \ge d_v \ge 1$ (Bondy & Murty, 2008, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema realisasi: barisan $(d_1, \dots, d_v)$ ($v \ge 2$) adalah barisan derajat suatu pohon bila dan hanya bila $d_i \ge 1$ untuk semua $i$ dan $\sum_{i=1}^v d_i = 2v - 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: barisan $(4, 2, 2, 1, 1, 1, 1)$ memiliki $v=7$ dan jumlah $12 = 2(7)-2$, seluruhnya $\ge 1$, sehingga dapat direalisasikan sebagai pohon. Latihan: apakah barisan $(3, 3, 2, 1, 1)$ dapat menjadi barisan derajat pohon? (jawab: tidak, karena $v=5$ butuh jumlah $8$, sedangkan jumlahnya $10$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma Havel–Hakimi untuk graf umum (Buku 17) maupun hitungan berapa pohon non-isomorfik yang merealisasikannya.</p>
  <h4>Keterkaitan</h4><p>Berperan langsung dalam memahami struktur kode Prüfer pada Bab 9 (frekuensi kemunculan label = derajat dikurangi 1).</p>
  <h4>Kesalahan umum</h4><p>Menguji jumlah derajat sama dengan $2v$ atau mengizinkan entri $d_i = 0$ untuk pohon dengan $v \ge 2$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Hubungan Simpul dan Sisi pada Pohon (e = v − 1)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara ketat teorema paling ikonis pada pohon — setiap pohon dengan v simpul memiliki tepat v − 1 sisi — beserta tiga pendekatan bukti berbeda.</p>

  <details>
  <summary><h3>A. Pernyataan teorema e = v − 1 dan uji pada keluarga standar</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan teorema jumlah sisi pohon dan memverifikasinya pada berbagai ukuran dan bentuk pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan teorema jumlah sisi pohon dan memverifikasinya pada berbagai ukuran dan bentuk pohon.</p>
  <h4>Poin bahasan</h4><p>Nilai $e = v - 1$ tidak bergantung pada bentuk, percabangan, maupun diameter pohon; Untuk $v=1$, diperoleh $e=0$ (pohon trivial $K_1$); Menambah satu simpul ke pohon yang ada selalu menambah tepat satu sisi agar sifat pohon terjaga.</p>
  <h4>Definisi &amp; notasi</h4><p>$v = |V(T)|$ banyak simpul (orde), $e = |E(T)|$ banyak sisi (ukuran) (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema fundamental: setiap pohon berhingga $T$ dengan $v \ge 1$ simpul memiliki tepat $e = v - 1$ sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lintasan $P_{10}$ ($v=10, e=9$), bintang $K_{1,9}$ ($v=10, e=9$), dan bintang ganda $S_{4,4}$ ($v=10, e=9$) seluruhnya memiliki tepat 9 sisi. Latihan: sebuah pohon memiliki 27 sisi; berapa banyak simpul yang dimilikinya? (jawab: $v = 27 + 1 = 28$ simpul).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada graf pohon terhubung tanpa siklus; graf hutan dibahas terpisah di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat hitung paling sering dipakai di seluruh Bab 4–19 dan pada Buku 25–26.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $e = v - 1$ sebagai syarat cukup pohon padahal keterhubungan dan asiklisitas belum diverifikasi.</p>
  </details>

  <details>
  <summary><h3>B. Bukti 1: Induksi matematika via penghapusan daun</h3></summary>

  <p><strong>Catatan:</strong> Menyusun bukti induksi biasa yang ketat dari basis $v=1$ dengan menghapus satu daun pada langkah induktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti induksi biasa yang ketat dari basis $v=1$ dengan menghapus satu daun pada langkah induktif.</p>
  <h4>Poin bahasan</h4><p>Basis $v=1$: graf sederhana satu simpul tidak memiliki sisi ($e=0=1-1$); Hipotesis induksi: setiap pohon dengan $k$ simpul memiliki $k-1$ sisi; Langkah induktif: pada pohon $T$ dengan $k+1$ simpul, pilih satu daun $u$ (dijamin Bab 2B); maka $T-u$ pohon berorde $k$ sehingga $|E(T)| = |E(T-u)| + 1 = (k-1)+1 = k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hipotesis induksi $P(k)$: $\forall T$ pohon dengan $|V(T)|=k \implies |E(T)|=k-1$ (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Struktur bukti mundur (*shrinking*): selalu mulai dari sembarang pohon $T$ orde $k+1$, lalu hapus daun — jangan membangun dari pohon orde $k$ dengan menambah satu daun (jebakan *induction trap*).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $T$ orde 4, hapus daun untuk mencapai $T'$ orde 3 ($e=2$), sehingga $T$ punya $2+1=3$ sisi. Latihan: mengapa membangun pohon orde $k+1$ dengan menambah satu daun ke pohon orde $k$ saja tidak cukup sah? (jawab: karena harus dibuktikan bahwa *setiap* pohon orde $k+1$ bisa diperoleh dengan cara itu).</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan induksi kuat berbasis penghapusan sisi yang disajikan di Subbab 3C.</p>
  <h4>Keterkaitan</h4><p>Melatih disiplin pembuktian induksi yang benar dan menyambung dengan teknik induksi kuat dari cabang Logika.</p>
  <h4>Kesalahan umum</h4><p>Terjebak pada induksi maju yang keliru (*build-up fallacy*) tanpa membuktikan cakupan seluruh pohon orde $k+1$.</p>
  </details>

  <details>
  <summary><h3>C. Bukti 2: Induksi kuat via penghapusan satu sisi</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan $e = v - 1$ menggunakan induksi kuat dengan memutus sembarang sisi pada pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $e = v - 1$ menggunakan induksi kuat dengan memutus sembarang sisi pada pohon.</p>
  <h4>Poin bahasan</h4><p>Menghapus sembarang sisi $uv$ pada pohon $T$ memecahnya menjadi tepat dua komponen terhubung $T_1$ dan $T_2$; Kedua komponen $T_1$ dan $T_2$ masing-masing tetap bebas siklus sehingga keduanya adalah pohon; Karena $|V(T_1)|, |V(T_2)| \lt v$, hipotesis induksi kuat berlaku untuk keduanya secara serentak.</p>
  <h4>Definisi &amp; notasi</h4><p>$T - e = T_1 \cup T_2$ dengan $v_1 + v_2 = v$ dan $1 \le v_1, v_2 \le v-1$ (Epp, 2020, Bab 10.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan: $|E(T)| = |E(T_1)| + |E(T_2)| + 1 = (v_1 - 1) + (v_2 - 1) + 1 = (v_1 + v_2) - 1 = v - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memutus sisi tengah pada $P_6$ ($v=6$) menghasilkan dua $P_3$ ($v_1=3, v_2=3$); $e = 2 + 2 + 1 = 5$. Latihan: memutus satu sisi jembatan pada pohon 11 simpul menghasilkan komponen berorde 4 dan berapa? (jawab: $11-4 = 7$ simpul, dengan total sisi $3+6+1=10$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat jembatan secara mendalam yang diulas pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Memberikan alternatif bukti yang tidak memerlukan Lema Daun dan langsung memperkenalkan sifat *cut-edge*.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan $+1$ untuk sisi yang dihapus saat menjumlahkan sisi $T_1$ dan $T_2$.</p>
  </details>

  <details>
  <summary><h3>D. Bukti 3: Pendekatan jarak/akar dan formula Euler planar</h3></summary>

  <p><strong>Catatan:</strong> Memahami dua sudut pandang lain yang membuktikan $e = v - 1$ (pemetaan simpul–sisi induk serta $v-e+f=2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dua sudut pandang lain yang membuktikan $e = v - 1$ (pemetaan simpul–sisi induk serta $v-e+f=2$).</p>
  <h4>Poin bahasan</h4><p>Pendekatan berakar: pilih akar $r$; setiap simpul $u \ne r$ memiliki tepat satu sisi menuju induknya pada lintasan tunggal ke $r$; Korespondensi satu-ke-satu antara $V \setminus \{r\}$ dan $E$ langsung menghasilkan $e = v - 1$; Pendekatan planar (Buku 22): setiap pohon planar memiliki tepat $f=1$ muka sehingga $v - e + 1 = 2 \implies e = v - 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta induk $\pi: V(T) \setminus \{r\} \to E(T)$ yang bijektif; $f = 1$ muka tak terbatas (Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedua argumen menghasilkan $|E(T)| = |V(T) \setminus \{r\}| = v - 1$ tanpa induksi eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pohon 9 simpul berakar di $r$, ada 8 simpul non-akar yang masing-masing menunjuk tepat 1 sisi ke atas, sehingga $e=8$. Latihan: menggunakan formula Euler planar, berapa muka sebuah pohon 15 simpul? (jawab: $f = 1$ muka, sehingga $15 - 14 + 1 = 2$).</p>
  <h4>Batas Cakupan</h4><p>Argumen planar mengandalkan fakta bahwa setiap pohon bersifat planar (dibuktikan di Buku 22).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan materi pohon langsung dengan Buku 22 (Formula Euler) dan menyiapkan intuisi pohon berakar di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan formula Euler secara sirkular bila bukti Euler sendiri memakai fakta $e = v - 1$ pada basis pohon.</p>
  </details>

  <details>
  <summary><h3>E. Implikasi batas bawah sisi pada graf terhubung</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan bahwa setiap graf terhubung memerlukan sekurang-kurangnya $v - 1$ sisi dan menganalisis kelebihan sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bahwa setiap graf terhubung memerlukan sekurang-kurangnya $v - 1$ sisi dan menganalisis kelebihan sisi.</p>
  <h4>Poin bahasan</h4><p>Jika graf terhubung memiliki siklus, menghapus satu sisi dari siklus menjaga keterhubungan; Ulangi penghapusan sampai bebas siklus untuk memperoleh pohon rentang berorde $v$ dengan $v-1$ sisi; Selisih $e - (v - 1)$ mengukur banyaknya sisi berlebih (rank siklomatik atau *nullity*) pada graf terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mu(G) = e - v + 1$ bilangan siklomatik graf terhubung $G$ (Bondy & Murty, 2008, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas keterhubungan: setiap graf terhubung $G$ memenuhi $e \ge v - 1$, dengan kesamaan tepat saat $G$ merupakan pohon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: graf terhubung dengan $v=8$ dan $e=11$ membutuhkan penghapusan minimal $11 - 7 = 4$ sisi untuk menjadi pohon. Latihan: mungkinkah graf dengan 10 simpul dan 8 sisi bersifat terhubung? (jawab: tidak mungkin, karena $8 \lt 10 - 1 = 9$).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi pohon perentang algoritmik (BFS/DFS) dibahas penuh di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat dasar pohon dengan batas efisiensi jaringan dan penghitungan sisi hutan di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $e - (v-1)$ selalu sama dengan jumlah total seluruh siklus sederhana di $G$, padahal nilai itu hanya dimensi ruang siklus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Hutan dan Rumus Komponen (e = v − c)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas teorema e = v − 1 dari pohon tunggal ke hutan berhingga yang terdiri atas c komponen terhubung serta penerapannya pada pemecahan jaringan.</p>

  <details>
  <summary><h3>A. Penurunan rumus e = v − c untuk hutan</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan relasi eksak antara simpul, sisi, dan jumlah komponen pada sembarang hutan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan relasi eksak antara simpul, sisi, dan jumlah komponen pada sembarang hutan berhingga.</p>
  <h4>Poin bahasan</h4><p>Misalkan hutan $F$ memiliki komponen pohon $T_1, T_2, \dots, T_c$ dengan $v_i$ simpul; Setiap komponen memenuhi $e_i = v_i - 1$ menurut Bab 3; Jumlahkan seluruh komponen: $e = \sum_{i=1}^c (v_i - 1) = v - c$.</p>
  <h4>Definisi &amp; notasi</h4><p>$F = T_1 \cup \dots \cup T_c$ hutan dengan $c$ komponen; $v = \sum v_i$ dan $e = \sum e_i$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus hutan: setiap hutan berhingga $F$ memenuhi $e = v - c$, atau ekuivalen $c = v - e$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hutan terdiri atas 4 pohon dengan masing-masing 5 simpul memiliki $v=20, c=4$, dan $e = 20 - 4 = 16$ sisi. Latihan: sebuah hutan memiliki 32 simpul dan 25 sisi; berapa banyak komponen pohon di dalamnya? (jawab: $c = 32 - 25 = 7$ komponen).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi graf yang mengandung siklus (di mana $c \ge v - e$ menjadi pertidaksamaan).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan formula Euler tak terhubung $v - e + f = c + 1$ pada Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap komponen hutan wajib memiliki minimal satu sisi, padahal simpul terisolasi ($K_1$) dihitung sebagai satu komponen.</p>
  </details>

  <details>
  <summary><h3>B. Efek penghapusan k sisi pada pohon</h3></summary>

  <p><strong>Catatan:</strong> Menentukan banyaknya komponen yang terbentuk saat $k$ sisi berbeda dihapus dari sebuah pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan banyaknya komponen yang terbentuk saat $k$ sisi berbeda dihapus dari sebuah pohon.</p>
  <h4>Poin bahasan</h4><p>Setiap kali satu sisi dihapus dari hutan, tidak ada siklus yang bisa terputus sehingga jumlah komponen pasti bertambah tepat 1; Memulai dari 1 pohon ($c=1$) dan menghapus $k$ sisi menghasilkan hutan dengan tepat $c = k + 1$ komponen; Jumlah total sisi berkurang dari $v-1$ menjadi $v - 1 - k$.</p>
  <h4>Definisi &amp; notasi</h4><p>$T - S$ dengan $S \subseteq E(T)$ dan $|S| = k$ (Wilson, 1996, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip pemotongan: menghapus $k$ sisi dari pohon $T$ menghasilkan hutan dengan $c(T-S) = k + 1$ komponen dan $|E(T-S)| = v - 1 - k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah jaringan pohon dengan 15 simpul mengalami putusnya 4 kabel berbeda; jaringan terpecah menjadi $4 + 1 = 5$ sub-jaringan terpisah. Latihan: sebuah pohon 20 simpul dipecah menjadi 6 komponen; berapa sisi yang harus dihapus? (jawab: $k = 6 - 1 = 5$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari penghapusan $k$ *simpul* yang jumlah komponen hasilnya bergantung pada derajat masing-masing simpul.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis ketahanan jaringan dan sifat jembatan di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah sisi yang dihapus dengan jumlah komponen yang terbentuk (lupa suku $+1$).</p>
  </details>

  <details>
  <summary><h3>C. Penambahan sisi ke dalam hutan: kapan tetap asiklik?</h3></summary>

  <p><strong>Catatan:</strong> Menentukan perubahan jumlah komponen ketika satu sisi baru ditambahkan ke hutan dan kapan siklus tercipta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perubahan jumlah komponen ketika satu sisi baru ditambahkan ke hutan dan kapan siklus tercipta.</p>
  <h4>Poin bahasan</h4><p>Menambah sisi antara dua komponen berbeda mengurangi $c$ sebesar 1 dan menjaga graf tetap asiklik; Menambah sisi antara dua simpul dalam komponen yang sama langsung membentuk tepat satu siklus baru; Untuk menyatukan hutan dengan $c$ komponen menjadi satu pohon tunggal dibutuhkan tepat $c - 1$ sisi tambahan.</p>
  <h4>Definisi &amp; notasi</h4><p>$F + xy$ penambahan sisi antara simpul $x, y \in V(F)$ (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji penyatuan: dari hutan $c$ komponen, banyak sisi minimum yang harus ditambahkan untuk membentuk satu pohon adalah $c - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah hutan dengan 12 simpul dan 7 sisi memiliki $c = 5$ komponen; dibutuhkan tepat $5 - 1 = 4$ sisi penghubung antarkomponen untuk menjadikannya pohon ($e=11$). Latihan: jika pada hutan $F$ ($v=9, e=6$) ditambahkan 1 sisi antara dua simpul dalam komponen sama, apakah $F+e$ masih hutan? (jawab: tidak, karena terbentuk siklus).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan sisi berbiaya minimum saat menyatukan hutan dibahas dalam algoritma Kruskal di Buku 26.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan prinsip kerja penggabungan komponen pada algoritma pembangun pohon rentang.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan $c - 1$ sisi tanpa memeriksa bahwa setiap sisi benar-benar menghubungkan dua komponen yang berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Batas jumlah komponen pada graf umum dengan v simpul dan e sisi</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan rumus hutan sebagai batas bawah untuk menaksir jumlah komponen pada sembarang graf sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus hutan sebagai batas bawah untuk menaksir jumlah komponen pada sembarang graf sederhana.</p>
  <h4>Poin bahasan</h4><p>Hapus sisi-sisi dari siklus pada graf $G$ tanpa mengubah banyak komponen hingga tersisa hutan rentang $F$; Hutan $F$ memiliki $e(F) \le e(G)$ sisi sehingga $c(G) = c(F) = v - e(F) \ge v - e(G)$; Kesamaan $c(G) = v - e(G)$ tercapai bila dan hanya bila $G$ sendiri adalah hutan.</p>
  <h4>Definisi &amp; notasi</h4><p>$c(G) \ge v - e$ untuk sembarang graf sederhana $G=(V,E)$ (Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas atas jumlah sisi graf dengan $c$ komponen: $e \le \binom{v - c + 1}{2}$, dicapai ketika satu komponen berupa klik $K_{v-c+1}$ dan sisanya $K_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah graf sederhana dengan 10 simpul dan 6 sisi pasti memiliki minimal $c \ge 10 - 6 = 4$ komponen (sehingga tidak mungkin terhubung). Latihan: berapa banyak sisi maksimum pada graf sederhana tak terhubung ($c \ge 2$) dengan 7 simpul? (jawab: $\binom{7-2+1}{2} = \binom{6}{2} = 15$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Batas bawah $v-e$ bisa sangat longgar jika graf memuat komponen padat penuh siklus.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis keterhubungan pada Buku 18 dan memberikan uji ketakterhubungan cepat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $e = v - c$ pada graf umum tanpa mengecek apakah graf tersebut bebas siklus.</p>
  </details>

  <details>
  <summary><h3>E. Hutan daun dan batas banyak daun pada hutan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jumlah minimal daun pada hutan berdasarkan banyaknya komponen non-trivial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah minimal daun pada hutan berdasarkan banyaknya komponen non-trivial.</p>
  <h4>Poin bahasan</h4><p>Setiap komponen non-trivial ($v_i \ge 2$) menyumbang minimal 2 daun; Komponen trivial ($v_i = 1$) menyumbang 0 daun dan 0 sisi; Hutan dengan $k$ komponen non-trivial dan $s$ simpul terisolasi memiliki minimal $2k$ daun dan $e = v - (k+s)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$c = k + s$ dengan $k$ komponen berorde $\ge 2$ dan $s$ komponen terisolasi (Bondy & Murty, 2008, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah daun hutan: $\ell(F) = \sum_{v_i \ge 2} \ell(T_i) \ge 2k$, dengan kesamaan tepat saat setiap komponen non-trivial berupa lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hutan dengan 3 lintasan $P_4$ dan 2 titik terisolasi ($v=14, c=5$) memiliki $e = 9$ sisi dan tepat $2(3) = 6$ daun. Latihan: sebuah hutan memiliki 11 simpul, 7 sisi, dan tidak memiliki simpul terisolasi; berapa minimal banyak daunnya? (jawab: $c = 11 - 7 = 4$ komponen non-trivial, sehingga minimal $2(4) = 8$ daun).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung daun dari sudut pandang pohon berakar (yang dibahas pada Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan hutan sekaligus melengkapi variasi latihan derajat dari Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $2c$ secara langsung ketika hutan mengandung simpul terisolasi berderajat 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Karakterisasi Ekuivalen Pohon (Enam Syarat Setara)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun bukti siklik yang menghubungkan enam definisi standar pohon sehingga pembaca dapat memilih syarat termudah saat membuktikan suatu graf adalah pohon.</p>

  <details>
  <summary><h3>A. Daftar enam pernyataan karakterisasi ekuivalen pohon</h3></summary>

  <p><strong>Catatan:</strong> Merangkum enam kondisi yang masing-masing secara tunggal mendefinisikan graf pohon berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum enam kondisi yang masing-masing secara tunggal mendefinisikan graf pohon berhingga.</p>
  <h4>Poin bahasan</h4><p>(1) $T$ terhubung dan asiklik (definisi baku); (2) Terdapat tepat satu lintasan sederhana di antara setiap pasangan simpul berbeda; (3) $T$ terhubung dan setiap sisinya merupakan jembatan (terhubung minimal); (4) $T$ asiklik dan penambahan satu sisi baru mana pun menciptakan tepat satu siklus (asiklik maksimal); (5) $T$ terhubung dan $e = v - 1$; (6) $T$ asiklik dan $e = v - 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf sederhana berhingga $T$ dengan $v \ge 1$; tanda $\iff$ menyatakan ekuivalensi logis (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi pembuktian melingkar: buktikan (1) $\implies$ (2) $\implies$ (3) $\implies$ (1) serta ekuivalensi numerik dengan (4), (5), dan (6).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk membuktikan graf $G$ berorde 8 adalah pohon saat sudah diketahui $G$ terhubung dan $e=7$, cukup gunakan syarat (5) tanpa mencari siklus satu per satu. Latihan: pasangan syarat mana yang tidak cukup membuktikan pohon? (jawab: 'terhubung' saja, 'asiklik' saja, atau '$e = v-1$' saja).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada graf sederhana berhingga; pada graf tak berhingga syarat (5) dan (6) tidak bermakna secara langsung.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 1–4 ke dalam satu kerangka teorema besar dan menjadi alat bukti Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim salah satu setengah syarat (misal $e=v-1$ saja) sudah cukup untuk menyimpulkan graf adalah pohon.</p>
  </details>

  <details>
  <summary><h3>B. Bukti ekuivalensi (1) terhubung & asiklik ⇔ (2) lintasan tunggal</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan dua arah antara ketiadaan siklus dengan ketunggalan lintasan di antara setiap pasang simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dua arah antara ketiadaan siklus dengan ketunggalan lintasan di antara setiap pasang simpul.</p>
  <h4>Poin bahasan</h4><p>(1) $\implies$ (2): keterhubungan menjamin minimal satu lintasan; jika ada dua lintasan berbeda antara $u$ dan $v$, gabungan bedanya memuat siklus (kontradiksi); (2) $\implies$ (1): keberadaan lintasan menjamin keterhubungan; jika ada siklus, memilih dua titik pada siklus memberi dua lintasan berbeda (kontradiksi).</p>
  <h4>Definisi &amp; notasi</h4><p>$P_1, P_2$ dua lintasan $u$–$v$ berbeda dalam $T$ (Bondy & Murty, 2008, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstraksi siklus: dari dua lintasan berbeda $P_1, P_2$ antara $u$ dan $v$, temukan titik pisah pertama $x$ dan titik temu berikutnya $y$; dua segmen berbeda $x$–$y$ membentuk siklus tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P_4$, jalur dari ujung ke ujung hanya satu arah tanpa alternatif; pada $C_4$, dua simpul berseberangan punya 2 lintasan berbeda. Latihan: mengapa adanya dua *walk* berbeda tidak otomatis menghasilkan siklus? (jawab: karena *walk* boleh mengulang sisi bolak-balik pada pohon).</p>
  <h4>Batas Cakupan</h4><p>Penting untuk membedakan *path* (lintasan sederhana) dari *walk* (perjalanan biasa).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi konsep jarak unik dan pusat pohon di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'dua jalan (*walk*) berbeda membentuk siklus' tanpa mensyaratkan keduanya berupa lintasan sederhana.</p>
  </details>

  <details>
  <summary><h3>C. Bukti ekuivalensi (2) ⇔ (3) terhubung minimal (semua sisi jembatan)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa pohon tepat merupakan graf terhubung yang kehilangan keterhubungan jika sembarang sisi dihapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pohon tepat merupakan graf terhubung yang kehilangan keterhubungan jika sembarang sisi dihapus.</p>
  <h4>Poin bahasan</h4><p>(2) $\implies$ (3): jika $uv \in E(T)$ dan $T - uv$ tetap terhubung, maka ada lintasan $u$–$v$ di $T-uv$ yang berbeda dari sisi langsung $uv$ (kontradiksi); (3) $\implies$ (2): jika ada dua lintasan berbeda antara $u$ dan $v$, hapus satu sisi di siklus yang terbentuk maka graf tetap terhubung (kontradiksi).</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi $e$ disebut jembatan (*cut-edge*) bila $c(T - e) > c(T)$ (Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji jembatan: sisi $e$ berada pada suatu siklus bila dan hanya bila $e$ bukan jembatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_5$, tidak ada satu pun sisi yang merupakan jembatan; pada $K_{1,4}$, keempat sisinya adalah jembatan. Latihan: graf terhubung 6 simpul memiliki tepat 5 jembatan; berapa banyak siklus yang dimilikinya? (jawab: 0 siklus, karena graf tersebut pasti pohon).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma Tarjan untuk menemukan jembatan graf umum (cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori pohon dengan konsep keterhubungan sisi pada Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira graf dapat memiliki semua sisi sebagai jembatan sekaligus memiliki siklus.</p>
  </details>

  <details>
  <summary><h3>D. Bukti ekuivalensi (1) ⇔ (4) asiklik maksimal</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa menambahkan satu sisi antara dua simpul tak bertetangga pada pohon selalu menciptakan tepat satu siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa menambahkan satu sisi antara dua simpul tak bertetangga pada pohon selalu menciptakan tepat satu siklus.</p>
  <h4>Poin bahasan</h4><p>(1) $\implies$ (4): jika $u, v$ tak bertetangga di $T$, ada lintasan tunggal $P$ di antara keduanya; menambah sisi $uv$ menutup $P$ menjadi tepat satu siklus $P + uv$; (4) $\implies$ (1): andaikan $T$ tidak terhubung dengan $u, v$ di komponen berbeda; menambah sisi $uv$ tidak mungkin menciptakan siklus (kontradiksi).</p>
  <h4>Definisi &amp; notasi</h4><p>Graf *unicyclic* adalah graf terhubung dengan tepat satu siklus (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karakterisasi unik: pohon $T$ ditambah satu sisi tak ada $e'$ selalu menghasilkan graf unicyclic dengan tepat satu siklus fundamental $C_e = P(u,v) + e'$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan sisi penghubung ujung ke $P_5$ ($v=5, e=4$) menghasilkan siklus tunggal $C_5$. Latihan: jika pada pohon 7 simpul ditambahkan sisi antara dua simpul berjarak 4, berapa panjang siklus tunggal yang terbentuk? (jawab: $4 + 1 = 5$).</p>
  <h4>Batas Cakupan</h4><p>Siklus fundamental secara sistematis untuk graf umum dibahas dalam konteks pohon perentang di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi prinsip utama *cycle-exchange* pada pembuktian pohon perentang minimum di Buku 26.</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan satu sisi pada pohon bisa menciptakan dua siklus sekaligus.</p>
  </details>

  <details>
  <summary><h3>E. Bukti ekuivalensi dengan syarat hitung (5) dan (6)</h3></summary>

  <p><strong>Catatan:</strong> Menutup rantai ekuivalensi dengan menghubungkan syarat (1) dengan (5) terhubung & $e=v-1$ serta (6) asiklik & $e=v-1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup rantai ekuivalensi dengan menghubungkan syarat (1) dengan (5) terhubung & $e=v-1$ serta (6) asiklik & $e=v-1$.</p>
  <h4>Poin bahasan</h4><p>(1) $\implies$ (5) dan (6) langsung diperoleh dari Teorema Bab 3 ($e=v-1$); (5) $\implies$ (1): andaikan $T$ terhubung dengan $e=v-1$ namun memuat siklus; hapus sisi-sisi siklus hingga menjadi pohon rentang, diperoleh $e' \lt v-1$ (kontradiksi dengan Bab 3); (6) $\implies$ (1): jika $T$ asiklik (hutan) dengan $c$ komponen, maka $e = v - c$; karena $e = v - 1$, wajib $c = 1$ sehingga terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Formula hutan $e = v - c$ dan batas bawah keterhubungan $e \ge v - 1$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan 2-dari-3: setiap graf sederhana memenuhi minimal dua dari tiga sifat {terhubung, asiklik, $e = v - 1$} otomatis memenuhi sifat ketiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah graf sederhana 12 simpul diketahui bebas siklus dan memiliki 11 sisi; maka menurut (6), graf itu otomatis terhubung (sehingga pohon). Latihan: sebuah graf terhubung memiliki 9 simpul dan 8 sisi; apakah mungkin memuat segitiga $C_3$? (jawab: tidak, karena syarat (5) memastikannya pohon).</p>
  <h4>Batas Cakupan</h4><p>Hanya valid untuk graf berhingga sederhana tanpa loop atau sisi paralel.</p>
  <h4>Keterkaitan</h4><p>Menjadi prinsip kerja paling praktis saat memeriksa output pohon perentang pada Buku 25–26.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan 2-dari-3 pada graf yang memiliki loop atau sisi paralel.</p>
  </details>

  <details>
  <summary><h3>F. Tabel pemilihan syarat dan latihan pembuktian terapan</h3></summary>

  <p><strong>Catatan:</strong> Melatih pemilihan karakterisasi pohon yang paling ringkas sesuai informasi awal yang diketahui pada soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pemilihan karakterisasi pohon yang paling ringkas sesuai informasi awal yang diketahui pada soal.</p>
  <h4>Poin bahasan</h4><p>Jika informasi awal berupa keterhubungan dan hitungan sisi, pilih syarat (5); Jika informasi awal berupa ketiadaan siklus dan hitungan sisi, pilih syarat (6); Jika informasi awal berupa struktur jalur antar-pasangan simpul, pilih syarat (2).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan 6 karakterisasi pohon (West, 2001, Bab 2.1; Epp, 2020, Bab 10.4; Bondy & Murty, 2008, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pembuktian: (1) pastikan graf sederhana dan berhingga; (2) cocokkan dua informasi yang diketahui ke salah satu syarat (1)–(6); (3) simpulkan sifat pohon secara sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap subgraf terhubung dari sebuah pohon pasti pohon (karena mewarisi asiklisitas, gunakan syarat (1)). Latihan: buktikan bahwa jika graf terhubung $G$ memiliki setiap derajat simpul $\ge 2$, maka $G$ bukan pohon! (jawab: $2e = \sum \deg \ge 2v \implies e \ge v > v - 1$, gagal syarat (5)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian matriks Kirchhoff (*Matrix-Tree Theorem*) yang berada di tingkat teori graf aljabar.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh kompetensi struktural Bagian I buku sebelum masuk ke topik metrik dan enumerasi.</p>
  <h4>Kesalahan umum</h4><p>Memulai bukti dari definisi (1) padahal syarat (5) atau (6) dapat menyelesaikan soal dalam dua baris.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Ketunggalan Lintasan, Jembatan, dan Sifat Bipartit Pohon</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas konsekuensi struktural dari sifat pohon: setiap pohon adalah graf bipartit (2-pewarnaan), dekomposisi pohon menjadi jembatan, serta keunikan lintasan.</p>

  <details>
  <summary><h3>A. Setiap pohon adalah graf bipartit (2-pewarnaan)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap pohon dapat diwarnai dengan tepat dua warna tanpa konflik sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap pohon dapat diwarnai dengan tepat dua warna tanpa konflik sisi.</p>
  <h4>Poin bahasan</h4><p>Karena pohon tidak memuat siklus sama sekali, pohon otomatis tidak memuat siklus ganjil; Secara konstruktif: pilih simpul $r$; beri warna merah pada simpul berjarak genap dari $r$ dan biru pada simpul berjarak ganjil; Setiap sisi menghubungkan simpul yang jaraknya ke $r$ berbeda tepat 1, sehingga selalu beda warna.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi bipartit $V(T) = X \cup Y$ dengan $X = \{u : d(r,u) \text{ genap}\}$ dan $Y = \{u : d(r,u) \text{ ganjil}\}$ (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bilangan kromatik pohon: $\chi(K_1) = 1$, dan untuk setiap pohon dengan minimal satu sisi ($v \ge 2$), $\chi(T) = 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bintang $K_{1,5}$, partisi bipartitnya adalah $X = \{\text{pusat}\}$ ($|X|=1$) dan $Y = \{\text{5 daun}\}$ ($|Y|=5$). Latihan: pada lintasan $P_6$ ($1-2-3-4-5-6$), tentukan ukuran kedua partisi bipartitnya! (jawab: $|X|=3$ dan $|Y|=3$, yaitu $\{1,3,5\}$ dan $\{2,4,6\}$).</p>
  <h4>Batas Cakupan</h4><p>Teori pewarnaan graf umum (termasuk bilangan kromatik dan Teorema Brooks) menjadi milik Buku 23.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan ketunggalan lintasan dari Bab 5B untuk memastikan fungsi jarak $d(r,u)$ terdefinisi baik.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua warna selalu dapat mempartisi pohon menjadi dua himpunan berukuran sama besar.</p>
  </details>

  <details>
  <summary><h3>B. Ketunggalan partisi bipartit pohon</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa partisi bipartit $(X, Y)$ pada pohon terhubung bersifat unik (hingga penukaran nama $X$ dan $Y$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa partisi bipartit $(X, Y)$ pada pohon terhubung bersifat unik (hingga penukaran nama $X$ dan $Y$).</p>
  <h4>Poin bahasan</h4><p>Begitu warna simpul awal $r$ ditetapkan, warna setiap simpul lain $u$ ditentukan secara paksa oleh paritas jarak tunggal $d(r,u)$; Pada hutan dengan $c$ komponen, terdapat $2^{c-1}$ cara berbeda mempartisi seluruh hutan (hingga pertukaran global warna); Sifat ini menjadi uji cepat ketidaksamaan dua pohon berdasarkan pasangan ukuran bipartisi $\{|X|, |Y|\}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bipartisi unik $\{X, Y\}$ dengan invarian ukuran $\{|X|, |Y|\}$ (Diestel, 2017, Bab 1.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji non-isomorfisme: jika dua pohon memiliki pasangan $\{|X|, |Y|\}$ yang berbeda, keduanya dipastikan tidak isomorfik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $P_4$ memiliki bipartisi $(2, 2)$ sedangkan $K_{1,3}$ memiliki bipartisi $(1, 3)$; sehingga $P_4 \not\cong K_{1,3}$. Latihan: berapa banyak cara berbeda mempartisi hutan yang terdiri atas 3 pohon tak terisolasi menjadi $(X,Y)$ tanpa membedakan penukaran $(X,Y)$ vs $(Y,X)$? (jawab: $2^{3-1} = 4$ cara).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bipartisi graf terhubung ber-siklus genap yang juga unik.</p>
  <h4>Keterkaitan</h4><p>Menjadi salah satu invarian cepat sebelum analisis isomorfisme pohon di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa menukar $X$ dan $Y$ tetap menghasilkan partisi bipartit tak berlabel yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Dekomposisi jarak genap/ganjil dan himpunan bebas maksimum</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan bipartisi pohon untuk mengidentifikasi himpunan bebas (*independent set*) dan pencocokan (*matching*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan bipartisi pohon untuk mengidentifikasi himpunan bebas (*independent set*) dan pencocokan (*matching*).</p>
  <h4>Poin bahasan</h4><p>Kedua partisi $X$ dan $Y$ masing-masing merupakan himpunan bebas karena tidak ada sisi internal; Ukuran himpunan bebas terbesar memenuhi $\alpha(T) \ge \max(|X|, |Y|) \ge \lceil v/2 \rceil$; Pemilihan himpunan bebas maksimum pada pohon dapat dilakukan secara serakah dari daun ke arah dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha(T)$ bilangan independensi pohon; $\nu(T)$ ukuran *matching* maksimum (Bondy & Murty, 2008, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma serakah daun: (1) masukkan seluruh daun ke himpunan bebas $I$; (2) hapus daun dan seluruh tetangganya; (3) ulangi pada hutan sisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_{1,5}$, $|X|=1, |Y|=5$, dan $\alpha(K_{1,5}) = 5$ (seluruh daun). Latihan: tentukan $\alpha(P_5)$ dan apakah mungkin diambil dari $X$ saja? (jawab: $\alpha(P_5) = 3$, yaitu ketiga simpul berindeks ganjil).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema Kőnig secara penuh yang termasuk materi teori graf lanjut.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kegunaan praktis bipartisi pohon bagi masalah optimasi kombinatorik sederhana.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\alpha(T)$ selalu sama dengan $\max(|X|, |Y|)$ (penyangkal: $S_{2,2}$ berorde 6 punya $|X|=|Y|=3$, namun $\alpha=4$ dengan mengambil semua 4 daun!).</p>
  </details>

  <details>
  <summary><h3>D. Seluruh sisi sebagai cut-edge dan sifat pohon blok (*block-cut*)</h3></summary>

  <p><strong>Catatan:</strong> Menelaah hubungan antara daun, simpul potong (*cut-vertex*), dan blok pada pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelaah hubungan antara daun, simpul potong (*cut-vertex*), dan blok pada pohon.</p>
  <h4>Poin bahasan</h4><p>Pada pohon $T$ dengan $v \ge 3$, setiap simpul dalam ($\deg \ge 2$) tepat merupakan simpul potong (*cut-vertex*); Menghapus simpul $u$ berderajat $d$ dari pohon memecahnya menjadi tepat $d$ komponen terhubung; Setiap blok (subgraf bikoneks maksimal) pada pohon hanyalah sebuah sisi tunggal $K_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa(T) = 1$ keterhubungan simpul; $\lambda(T) = 1$ keterhubungan sisi untuk $v \ge 2$ (West, 2001, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus pemecahan simpul: untuk setiap simpul $u$ dalam pohon $T$, $c(T - u) = \deg_T(u)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghapus simpul pusat berderajat 4 pada $K_{1,4}$ menghasilkan 4 komponen terisolasi. Latihan: pada sebuah pohon, menghapus simpul $u$ menghasilkan 3 komponen berorde 2, 3, dan 5; berapa orde pohon $T$ dan derajat $u$? (jawab: $v = 2+3+5+1 = 11$ simpul dan $\deg(u) = 3$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pohon blok-potong untuk graf umum bersiklus.</p>
  <h4>Keterkaitan</h4><p>Memperjelas perbedaan dampak penghapusan sisi (selalu 2 komponen) vs penghapusan simpul ($\deg(u)$ komponen).</p>
  <h4>Kesalahan umum</h4><p>Mengira menghapus simpul berderajat 3 dari pohon hanya memecahnya menjadi 2 komponen.</p>
  </details>

  <details>
  <summary><h3>E. Pohon sebagai subgraf: sifat pewarisan dan jembatan ke *spanning tree*</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kondisi ketika sebuah pohon termuat sebagai subgraf dalam graf yang lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kondisi ketika sebuah pohon termuat sebagai subgraf dalam graf yang lebih besar.</p>
  <h4>Poin bahasan</h4><p>Setiap subgraf terhubung dari pohon pasti tetap pohon; Lema penyisipan pohon: jika graf $G$ memiliki derajat minimum $\delta(G) \ge k$, maka $G$ memuat setiap pohon berorde $k+1$ sebagai subgraf; Bukti lema dilakukan secara serakah dengan menempelkan daun satu per satu karena setiap simpul punya minimal $k$ tetangga.</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta(G)$ derajat minimum graf $G$ (Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Proposisi Diestel 1.5.4: jika $\delta(G) \ge k$, maka setiap pohon dengan tepat $k$ sisi ($k+1$ simpul) terkandung di dalam $G$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap graf dengan $\delta(G) \ge 3$ pasti memuat $P_4$ dan $K_{1,3}$. Latihan: graf sederhana $G$ memiliki $\delta(G) = 4$; berapakah ukuran maksimum pohon yang *pasti* selalu termuat dalam $G$? (jawab: pohon berorde $4+1=5$ simpul, yaitu 4 sisi).</p>
  <h4>Batas Cakupan</h4><p>Pohon perentang (*spanning tree*) yang mencakup seluruh simpul graf menjadi pokok resmi Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami menuju konsep penanaman pohon dalam graf umum.</p>
  <h4>Kesalahan umum</h4><p>Mengira derajat maksimum $\Delta(G) \ge k$ sudah cukup menjamin termuatnya semua pohon berorde $k+1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Jarak, Eksentrisitas, Radius, Diameter, dan Pusat Pohon</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan sifat metrik pada pohon — karena lintasan antarsimpul tunggal, jarak dan pusat pohon dapat dihitung secara pasti tanpa ambiguitas.</p>

  <details>
  <summary><h3>A. Jarak antarsimpul dan eksentrisitas pada pohon</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jarak terpendek $d(u,v)$ dan eksentrisitas $\varepsilon(u)$ setiap simpul pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak terpendek $d(u,v)$ dan eksentrisitas $\varepsilon(u)$ setiap simpul pohon.</p>
  <h4>Poin bahasan</h4><p>Karena terdapat lintasan tunggal antara $u$ dan $v$ pada pohon, panjang lintasan tersebut langsung sama dengan jarak $d(u,v)$; Eksentrisitas $\varepsilon(u)$ adalah jarak terjauh dari simpul $u$ ke sembarang simpul lain di $T$; Eksentrisitas simpul mana pun pada pohon selalu tercapai di salah satu simpul daun.</p>
  <h4>Definisi &amp; notasi</h4><p>$d(u,v)$ panjang lintasan tunggal $u$–$v$; $\varepsilon(u) = \max_{w \in V(T)} d(u,w)$ (Bondy & Murty, 2008, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung: (1) daftar semua jarak dari $u$ ke seluruh daun; (2) ambil nilai maksimum sebagai $\varepsilon(u)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lintasan $P_5$ ($v_1-v_2-v_3-v_4-v_5$), nilai eksentrisitas berturut-turut adalah $(4, 3, 2, 3, 4)$. Latihan: hitung eksentrisitas simpul pusat dan setiap daun pada pohon bintang $K_{1,6}$! (jawab: pusat memiliki $\varepsilon = 1$; tiap daun memiliki $\varepsilon = 2$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma BFS penghitung jarak graf umum (milik Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menjadi definisi dasar langsung untuk radius, diameter, dan pusat pohon di Subbab 7B–7D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah *simpul* pada lintasan alih-alih jumlah *sisi* sebagai jarak $d(u,v)$.</p>
  </details>

  <details>
  <summary><h3>B. Radius dan diameter pohon serta relasi tajamnya</h3></summary>

  <p><strong>Catatan:</strong> Menentukan radius $r(T)$, diameter $d(T)$, dan membuktikan hubungan eksak antara keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan radius $r(T)$, diameter $d(T)$, dan membuktikan hubungan eksak antara keduanya.</p>
  <h4>Poin bahasan</h4><p>Radius $r(T) = \min_u \varepsilon(u)$ dan diameter $d(T) = \max_u \varepsilon(u)$; Untuk sembarang graf terhubung berlaku $r(G) \le d(G) \le 2r(G)$; Khusus pada pohon, relasi lebih tajam berlaku: $d(T) = 2r(T)$ (pusat tunggal) atau $d(T) = 2r(T) - 1$ (dua pusat bertetangga).</p>
  <h4>Definisi &amp; notasi</h4><p>$r(T) = \min_{u \in V} \varepsilon(u)$, $d(T) = \max_{u \in V} \varepsilon(u)$ (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Relasi metrik pohon: $r(T) = \lceil d(T) / 2 \rceil$. Sebaliknya, bila $d$ genap maka $d = 2r$; bila $d$ ganjil maka $d = 2r - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $P_6$ memiliki $d(P_6) = 5$ dan $r(P_6) = \lceil 5/2 \rceil = 3$ (memenuhi $5 = 2(3)-1$). Latihan: sebuah pohon memiliki diameter 8; berapakah nilai radiusnya? (jawab: $r = 8/2 = 4$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas graf berdiameter 2 umum (*Moore graphs*).</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung pada pembuktian Teorema Jordan tentang pusat pohon di Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Mengira untuk pohon selalu berlaku $d(T) = 2r(T)$ dan melupakan kasus diameter ganjil.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Jordan: pusat pohon terdiri atas 1 atau 2 simpul bertetangga</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara ketat bahwa himpunan pusat setiap pohon berhingga hanyalah $K_1$ atau $K_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara ketat bahwa himpunan pusat setiap pohon berhingga hanyalah $K_1$ atau $K_2$.</p>
  <h4>Poin bahasan</h4><p>Pusat (*center*) $Z(T)$ adalah himpunan simpul dengan eksentrisitas minimum: $\varepsilon(u) = r(T)$; Bukti pemangkasan daun: menghapus seluruh daun secara serentak dari $T$ ($v \ge 3$) mengurangi eksentrisitas setiap simpul sisa tepat 1; Akibatnya pusat tidak berubah; ulangi hingga tersisa $K_1$ (1 pusat, diameter genap) atau $K_2$ (2 pusat bertetangga, diameter ganjil).</p>
  <h4>Definisi &amp; notasi</h4><p>$Z(T) = \{u \in V(T) : \varepsilon(u) = r(T)\}$ (Wilson, 1996, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma pemangkasan daun: ulangi `hapus semua daun saat ini secara serentak` selama $|V| > 2$. Simpul yang tersisa adalah pusat $Z(T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P_5$, pangkas $\{v_1, v_5\} \to P_3 \to$ pangkas $\{v_2, v_4\} \to \{v_3\}$ (1 pusat). Latihan: berapa banyak pusat yang dimiliki bintang ganda $S_{3,4}$? (jawab: 2 pusat bertetangga, yaitu kedua simpul berderajat tinggi, karena memangkas 7 daun sekaligus menyisakan $K_2$).</p>
  <h4>Batas Cakupan</h4><p>Membedakan *center* (minimasi jarak maksimum) dari *centroid* (minimasi ukuran subpohon terbesar) di Subbab 7E.</p>
  <h4>Keterkaitan</h4><p>Algoritma ini digunakan langsung untuk pengkanonisan pohon dalam uji isomorfisme di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghapus daun satu per satu alih-alih serentak tiap putaran sehingga pusat pohon bergeser.</p>
  </details>

  <details>
  <summary><h3>D. Algoritma dua-lintasan untuk mencari diameter pohon</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan sifat metrik pohon untuk menemukan diameter dalam dua penelusuran jarak linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan sifat metrik pohon untuk menemukan diameter dalam dua penelusuran jarak linear.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: pilih sembarang simpul $s$; cari simpul $u$ yang paling jauh dari $s$ (pasti merupakan salah satu ujung diameter); Langkah 2: cari simpul $w$ yang paling jauh dari $u$; lintasan $u$–$w$ pasti berpanjang $d(T)$; Bukti kebenaran memakai kontradiksi ketunggalan lintasan bila ada lintasan yang lebih panjang dari $u$–$w$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan diametral $(u, w)$ dengan $d(u,w) = d(T)$ (Bondy & Murty, 2008, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 2-pass: `u = farthest(s)`; `w = farthest(u)`; `diameter = dist(u, w)`.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $S_{2,3}$ dengan pusat $a, b$, mulai dari $a$ diperoleh daun terjauh $u$ di sisi $b$ (jarak 2); dari $u$, daun terjauh $w$ berada di sisi $a$ (jarak 3), sehingga $d = 3$. Latihan: apakah lintasan diameter pada pohon selalu unik? (jawab: tidak; pada $K_{1,4}$ semua pasangan daun membentuk diameter panjang 2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi kode BFS/DFS graf umum (milik Buku 28).</p>
  <h4>Keterkaitan</h4><p>Menjadi metode cepat untuk menemukan diameter tanpa menghitung tabel jarak seluruh pasangan simpul.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup satu kali penelusuran dari simpul sembarang untuk langsung memperoleh diameter pohon.</p>
  </details>

  <details>
  <summary><h3>E. Pengantar titik berat (centroid) pohon</h3></summary>

  <p><strong>Catatan:</strong> Membedakan *centroid* (titik keseimbangan bobot simpul) dari *center* (titik keseimbangan jarak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan *centroid* (titik keseimbangan bobot simpul) dari *center* (titik keseimbangan jarak).</p>
  <h4>Poin bahasan</h4><p>Bobot simpul $u$ adalah ukuran komponen terbesar dalam $T - u$; Centroid adalah simpul yang meminimumkan bobot tersebut (selalu $\le \lfloor v/2 \rfloor$); Menurut Teorema Jordan, himpunan centroid juga selalu berupa $K_1$ atau $K_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{wt}(u) = \max \{|V(C)| : C \text{ komponen } T-u\}$ (Bondy & Murty, 2008, Bab 4.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji centroid: simpul $u$ adalah centroid bila dan hanya bila setiap komponen $T - u$ memiliki paling banyak $\lfloor v/2 \rfloor$ simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bintang ganda $S_{1,5}$ ($v=8$, dua pusat $a$ berderajat 2 dan $b$ berderajat 6), *center* adalah $\{a, b\}$ karena $d=3$, tetapi *centroid* tunggalnya adalah $b$ (komponen terbesar dari $T-b$ berorde 2 $\le 4$). Latihan: pada $K_{1,5}$ ($v=6$), samakah *center* dan *centroid*-nya? (jawab: ya, keduanya adalah simpul pusat tunggal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas *centroid decomposition* rekursif sebagai teknik algoritma kompetitif.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan metrik pohon dan mencegah kerancuan antara optimasi jarak vs optimasi beban.</p>
  <h4>Kesalahan umum</h4><p>Menganggap *center* dan *centroid* selalu berada di simpul yang sama pada pohon asimetris.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Isomorfisme Pohon Tak Berakar dan Pencacahan Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana menentukan apakah dua pohon tak berakar memiliki struktur identik serta menghitung jumlah pohon non-isomorfik untuk orde kecil.</p>

  <details>
  <summary><h3>A. Invarian cepat uji isomorfisme pohon</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan invarian graf dasar khusus pohon untuk menolak isomorfisme secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan invarian graf dasar khusus pohon untuk menolak isomorfisme secara cepat.</p>
  <h4>Poin bahasan</h4><p>Dua pohon isomorfik wajib memiliki orde $v$, barisan derajat, radius $r$, diameter $d$, banyak pusat $|Z(T)|$, dan pasangan ukuran bipartisi yang sama; Invarian ini merupakan syarat perlu, bukan syarat cukup; Mulai dari barisan derajat dan diameter karena paling cepat dihitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian: $(v, \text{barisan derajat}, d, r, |Z(T)|, \{|X|, |Y|\})$ (Rosen, 2019, Bab 10.3 & 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur saring: bandingkan (1) orde $v$; (2) barisan derajat; (3) diameter dan ukuran pusat; jika ada satu saja berbeda, pohon dipastikan tak isomorfik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua pohon orde 7 sama-sama berbarisan derajat $(3,2,2,2,1,1,1)$ — satu berbentuk T ($d=4$) dan satu asimetris ($d=5$); diameter langsung membedakannya. Latihan: apakah $P_6$ dan $K_{1,5}$ dapat dibedakan lewat invarian jumlah daun? (jawab: ya, $P_6$ punya 2 daun sedangkan $K_{1,5}$ punya 5 daun).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap isomorfisme graf umum berada di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh sifat Bab 2, 6, dan 7 sebagai alat uji struktur pohon.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua pohon pasti isomorfik hanya karena barisan derajatnya identik.</p>
  </details>

  <details>
  <summary><h3>B. Katalog lengkap pohon non-isomorfik untuk v = 1 sampai 6</h3></summary>

  <p><strong>Catatan:</strong> Mendaftar secara sistematis seluruh pohon tak berlabel yang berbeda untuk $v \le 6$ tanpa duplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendaftar secara sistematis seluruh pohon tak berlabel yang berbeda untuk $v \le 6$ tanpa duplikasi.</p>
  <h4>Poin bahasan</h4><p>$v=1$: 1 pohon ($K_1$); $v=2$: 1 ($P_2$); $v=3$: 1 ($P_3$); $v=4$: 2 pohon ($P_4$ dan $K_{1,3}$); $v=5$: 3 pohon ($P_5$, bintang $K_{1,4}$, dan pohon derajat 3 asimetris); $v=6$: tepat 6 pohon (klasifikasi berdasarkan diameter $d = 2, 3, 4, 5$).</p>
  <h4>Definisi &amp; notasi</h4><p>$t_v$ menyatakan banyak pohon tak berlabel non-isomorfik berorde $v$ (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode enumerasi tanpa terlewat: kelompokkan berdasarkan diameter maksimum $d$ dari $v-1$ turun ke $2$, lalu sisipkan sisa simpul pada lintasan diameter tanpa menciptakan panjang $> d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $v=6$ dengan $d=4$, mulai dari $P_5$ lalu tempelkan 1 simpul ke simpul ke-2 (bentuk garpu asimetris) atau ke simpul ke-3 (bentuk simetris) sehingga diperoleh 2 pohon. Latihan: berapa banyak pohon non-isomorfik berorde 6 yang berdiameter 3? (jawab: 2 pohon, yaitu bintang ganda $S_{1,3}$ dan $S_{2,2}$ karena $a+b+2=6$ memberi $a+b=4$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung pohon berlabel (yang dibahas di Bab 9 dengan rumus Cayley).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur verifikasi langsung bagi pembaca sebelum beralih ke pencacahan pohon berlabel.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pohon hasil rotasi atau pencerminan gambar sebagai pohon berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Reduksi isomorfisme pohon tak berakar ke pohon berakar di pusat</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan Teorema Jordan (1 atau 2 pusat) untuk menyederhanakan uji isomorfisme pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan Teorema Jordan (1 atau 2 pusat) untuk menyederhanakan uji isomorfisme pohon.</p>
  <h4>Poin bahasan</h4><p>Jika dua pohon sama-sama berpusat tunggal ($|Z|=1$), jadikan pusat masing-masing sebagai akar; keduanya isomorfik bila pohon berakarnya isomorfik; Jika sama-sama berpusat ganda ($|Z|=2$), sisipkan satu simpul tengah pada sisi penghubung pusat (subdivisi) agar menjadi berpusat tunggal; Pengakaran di pusat menyingkirkan ambiguitas pemilihan akar.</p>
  <h4>Definisi &amp; notasi</h4><p>Subdivisi sisi pusat $e = c_1 c_2$ menjadi $c_1 - m - c_2$ dengan akar $m$ (Bondy & Murty, 2008, Bab 4.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah reduksi: (1) temukan pusat $Z(T_1)$ dan $Z(T_2)$; (2) pastikan $|Z(T_1)| = |Z(T_2)|$; (3) jika 2 pusat, bagi dua sisi pusat dengan simpul baru; (4) uji isomorfisme pohon berakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $S_{2,2}$ dengan pusat $c_1, c_2$, menyisipkan akar virtual $m$ menghasilkan akar berderajat 2 dengan dua cabang identik berbentuk $K_{1,2}$. Latihan: mengapa dua pohon dengan satu berpusat tunggal dan satu berpusat ganda pasti tidak isomorfik? (jawab: karena diameter satunya genap dan lainnya ganjil).</p>
  <h4>Batas Cakupan</h4><p>Algoritma AHU linear penuh berada di ranah Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung Teorema Jordan (Bab 7C) dengan konsep pohon berakar (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya satu pasangan pilihan akar ketika kedua pohon memiliki dua pusat yang mungkin saling tertukar.</p>
  </details>

  <details>
  <summary><h3>D. Pengkodean kanonik AHU (pengantar tanda tangan tanda kurung)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun tanda tangan string tanda kurung (`()` / `(()())`) untuk merepresentasikan bentuk pohon berakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tanda tangan string tanda kurung (`()` / `(()())`) untuk merepresentasikan bentuk pohon berakar.</p>
  <h4>Poin bahasan</h4><p>Setiap daun diberi kode dasar `'()'`; Setiap simpul dalam mengumpulkan kode seluruh anaknya, mengurutkannya secara leksikografis, lalu membungkusnya dalam `'(' + ... + ')'`; Dua pohon berakar isomorfik bila dan hanya bila kode kanonik akarnya persis sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda tangan biner/tanda kurung $C(u) = '(' + \text{sort}(\{C(v) : v \text{ anak } u\}) + ')'$ (Knuth, 1997, Bagian 2.3.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bawah-ke-atas: (1) tandai semua daun dengan `()`; (2) naik aras demi aras; (3) urutkan kode anak sebelum digabung dan dibungkus kurung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $P_3$ berakar di tengah memiliki dua daun `()` sehingga kodenya `(()())`; $P_3$ berakar di ujung berkode `((()))`. Latihan: tuliskan kode kanonik untuk bintang $K_{1,3}$ berakar di pusatnya! (jawab: `(()()())`).</p>
  <h4>Batas Cakupan</h4><p>Hanya disajikan pada tingkat konseptual untuk pohon kecil tanpa analisis struktur data string.</p>
  <h4>Keterkaitan</h4><p>Memberikan algoritma tangan yang andal untuk memverifikasi isomorfisme pohon tanpa menggambar ulang berkali-kali.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurutkan kode anak-anaknya sebelum menggabungkan sehingga dua pohon isomorfik tampak berkode berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Automorfisme dan simetri pada pohon kecil</h3></summary>

  <p><strong>Catatan:</strong> Mengamati simetri (automorfisme) pohon sederhana untuk memahami perbedaan cacah berlabel vs tak berlabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati simetri (automorfisme) pohon sederhana untuk memahami perbedaan cacah berlabel vs tak berlabel.</p>
  <h4>Poin bahasan</h4><p>Automorfisme adalah isomorfisme dari pohon $T$ ke dirinya sendiri; Pada $K_{1,n}$, setiap permutasi $n$ daun menghasilkan automorfisme, sehingga $|\text{Aut}(K_{1,n})| = n!$; Pada $P_n$ ($n \ge 2$), hanya ada 2 automorfisme (identitas dan pembalikan urutan).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Aut}(T)$ grup automorfisme pohon $T$; cacah pelabelan berbeda $= v! / |\text{Aut}(T)|$ (West, 2001, Bab 2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema orbit-stabilizer: jumlah pohon berlabel berbeda yang isomorfik dengan $T$ adalah $v! / |\text{Aut}(T)|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $v=4$, $P_4$ memiliki $4!/2 = 12$ pelabelan berbeda dan $K_{1,3}$ memiliki $4!/3! = 4$ pelabelan berbeda; jumlahnya $12 + 4 = 16 = 4^2$. Latihan: hitung banyak pelabelan berbeda dari pohon lintasan $P_5$ dan cocokkan dengan $5!/2$! (jawab: $120/2 = 60$ pohon berlabel).</p>
  <h4>Batas Cakupan</h4><p>Teori grup abstrak berada di cabang Aljabar; di sini cukup digunakan sebagai intuisi pembagi simetri.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 9 (Rumus Cayley $n^{n-2}$).</p>
  <h4>Kesalahan umum</h4><p>Membagi $v!$ dengan $v$ untuk setiap pohon tanpa memperhatikan ukuran grup simetrinya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Rumus Cayley dan Barisan Prüfer (Pohon Berlabel)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan hasil enumerasi terkenal oleh Cayley ($n^{n-2}$ pohon berlabel) melalui bijeksi kode Prüfer yang elegan dan dapat dikerjakan langsung dengan tangan.</p>

  <details>
  <summary><h3>A. Pernyataan rumus Cayley dan verifikasi n = 1 sampai 4</h3></summary>

  <p><strong>Catatan:</strong> Membedakan pohon berlabel dari tak berlabel serta memverifikasi rumus $n^{n-2}$ untuk ukuran kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pohon berlabel dari tak berlabel serta memverifikasi rumus $n^{n-2}$ untuk ukuran kecil.</p>
  <h4>Poin bahasan</h4><p>Dua pohon berlabel berbeda bila himpunan sisinya tidak sama (meski mungkin isomorfik); Untuk $n=1$: $1^{-1} = 1$; $n=2$: $2^0 = 1$; $n=3$: $3^1 = 3$; $n=4$: $4^2 = 16$; Jumlah pohon berlabel setara dengan banyak pohon perentang dari graf lengkap $K_n$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau(K_n) = n^{n-2}$ banyak pohon berlabel pada himpunan simpul $\{1, 2, \dots, n\}$ (West, 2001, Bab 2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus Cayley: untuk setiap bilangan bulat $n \ge 1$, terdapat tepat $n^{n-2}$ pohon berlabel berbeda pada $n$ simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $n=3$, tiga pohon berlabel pada $\{1,2,3\}$ dibedakan oleh simpul tengahnya (1, 2, atau 3), tepat $3^1 = 3$. Latihan: berapa banyak pohon berlabel berbeda pada 5 simpul? (jawab: $5^{5-2} = 5^3 = 125$ pohon).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung pohon berakar berlabel yang berjumlah $n \cdot n^{n-2} = n^{n-1}$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hitungan manual orbit-stabilizer dari Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua pohon isomorfik dengan label berbeda dihitung sebagai satu pohon berlabel.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi kode Prüfer (encoding pohon menjadi barisan)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah sembarang pohon berlabel berorde $n \ge 2$ menjadi barisan unik sepanjang $n - 2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah sembarang pohon berlabel berorde $n \ge 2$ menjadi barisan unik sepanjang $n - 2$.</p>
  <h4>Poin bahasan</h4><p>Selama masih tersisa lebih dari 2 simpul, pilih daun dengan label terkecil $u$; Catat label tetangga tunggal $v$ dari $u$ sebagai elemen berikutnya pada barisan Prüfer; Hapus simpul $u$ beserta sisi $uv$ dari pohon; berhenti saat tersisa tepat 2 simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Kode Prüfer $P(T) = (a_1, a_2, \dots, a_{n-2}) \in \{1, \dots, n\}^{n-2}$ (Bondy & Murty, 2008, Bab 4.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catatan panjang: karena $n-2$ simpul dihapus dan 2 simpul tersisa, barisan selalu berpanjang tepat $n-2$ (barisan kosong untuk $n=2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon lintasan $1-2-3-4$ ($n=4$): daun terkecil 1 (catat 2, hapus 1); sisa $2-3-4$, daun terkecil 2 (catat 3, hapus 2); sisa $3-4$ (berhenti) $\implies$ kode $(2, 3)$. Latihan: tentukan kode Prüfer untuk bintang $K_{1,4}$ berpusat di label 5! (jawab: $(5, 5, 5)$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pohon berlabel pada himpunan terurut $\{1, \dots, n\}$ dengan $n \ge 2$.</p>
  <h4>Keterkaitan</h4><p>Menjadi paruh pertama pembuktian bijektif rumus Cayley di Subbab 9D.</p>
  <h4>Kesalahan umum</h4><p>Mencatat label *daun* yang dihapus alih-alih label *tetangganya*.</p>
  </details>

  <details>
  <summary><h3>C. Rekonstruksi pohon dari kode Prüfer (decoding)</h3></summary>

  <p><strong>Catatan:</strong> Membangun kembali pohon berlabel unik secara eksak dari sembarang barisan Prüfer sepanjang $n-2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun kembali pohon berlabel unik secara eksak dari sembarang barisan Prüfer sepanjang $n-2$.</p>
  <h4>Poin bahasan</h4><p>Siapkan himpunan label tersedia $S = \{1, \dots, n\}$ dan barisan $a = (a_1, \dots, a_{n-2})$; Di tiap langkah $i = 1, \dots, n-2$, pilih label terkecil $u \in S$ yang *tidak muncul* di sisa barisan $(a_i, \dots, a_{n-2})$; Tambahkan sisi $(u, a_i)$, lalu hapus $u$ dari $S$ dan lanjutkan ke $a_{i+1}$; di akhir hubungkan 2 label tersisa di $S$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa barisan $a[i..n-2]$ dan himpunan simpul aktif $S$ (West, 2001, Bab 2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi: setiap label muncul tepat $1 + \text{freq}(v)$ kali sebagai derajat simpul $v$ pada pohon hasil rekonstruksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kode $(2, 3)$ dengan $n=4$, $S=\{1,2,3,4\}$: langkah 1 pilih 1 (hubungkan $1-2$, $S=\{2,3,4\}$); langkah 2 pilih 2 (hubungkan $2-3$, $S=\{3,4\}$); terakhir hubungkan $3-4$. Latihan: pohon apa yang dikodekan oleh $(3, 3, 3)$ untuk $n=5$? (jawab: bintang $K_{1,4}$ dengan pusat simpul 3).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekonstruksi graf umum atau hutan berlabel.</p>
  <h4>Keterkaitan</h4><p>Memastikan sifat satu-ke-satu dan pada (*bijection*) dari pemetaan Prüfer.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghubungkan dua simpul terakhir yang tersisa di $S$ setelah seluruh $n-2$ langkah selesai.</p>
  </details>

  <details>
  <summary><h3>D. Frekuensi label dalam kode Prüfer dan derajat simpul</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan langsung banyaknya kemunculan label $k$ dalam kode Prüfer dengan derajat simpul $k$ di pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan langsung banyaknya kemunculan label $k$ dalam kode Prüfer dengan derajat simpul $k$ di pohon.</p>
  <h4>Poin bahasan</h4><p>Setiap simpul $k$ dicatat sebagai tetangga satu kali untuk setiap sisi yang dihapus menuju dirinya, kecuali sisi terakhir bila $k$ termasuk 2 simpul akhir; Akibatnya frekuensi kemunculan $k$ dalam kode Prüfer tepat sama dengan $\deg(k) - 1$; Khususnya, simpul daun ($\deg = 1$) tidak pernah muncul di dalam kode Prüfer.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{freq}_P(k) = \deg_T(k) - 1$; $\sum_{k=1}^n (\deg_T(k) - 1) = (2n-2) - n = n - 2$ (West, 2001, Bab 2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pencacahan pohon berlabel berbarisan derajat tertentu $(d_1, \dots, d_n)$: $\frac{(n-2)!}{(d_1-1)!(d_2-1)!\cdots(d_n-1)!}$ (koefisien multinomial).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: banyak pohon berlabel pada $\{1,2,3,4,5\}$ dengan barisan derajat $(3, 2, 1, 1, 1)$ untuk label berurutan adalah $\frac{3!}{2!1!0!0!0!} = 3$. Latihan: berapa banyak pohon berlabel berorde 6 yang memiliki simpul 1 berderajat 4 dan sisanya 1 atau 2? (jawab: derajat harus $(4, 2, 1, 1, 1, 1)$ — untuk simpul derajat 2 ada 5 pilihan; tiap pilihan menghasilkan $\frac{4!}{3!1!} = 4$ pohon, total $5 \times 4 = 20$ pohon).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teorema ekspansi hutan berakar berlabel ($k n^{n-k-1}$).</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep koefisien multinomial (cabang Kombinatorika) dengan teori pohon.</p>
  <h4>Kesalahan umum</h4><p>Mengira frekuensi label di kode Prüfer sama dengan $\deg(k)$ (lupa menguranginya dengan 1).</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi: jumlah pohon berlabel dengan syarat khusus</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan bijeksi Prüfer dan koefisien multinomial untuk menyelesaikan soal cacah berbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan bijeksi Prüfer dan koefisien multinomial untuk menyelesaikan soal cacah berbatas.</p>
  <h4>Poin bahasan</h4><p>Hitung jumlah pohon berlabel dengan semua daun bernomor genap atau simpul $k$ wajib jadi daun; Menentukan jumlah pohon berlabel yang berbentuk bintang ($n$ buah) dan lintasan ($n!/2$ buah); Menghubungkan cacah pohon berlabel berakar ($n^{n-1}$) lewat pemilihan 1 akar.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan barisan Prüfer terbatas $\subseteq \{1, \dots, n\}^{n-2}$ (Bondy & Murty, 2008, Bab 4.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat: jika tepat $k$ simpul tertentu dipaksa menjadi daun, maka $k$ label tersebut dilarang muncul di kode Prüfer, sehingga tersisa $(n-k)^{n-2}$ pohon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $n=5$, banyak pohon berlabel di mana simpul 1 dan 2 sama-sama daun adalah $(5-2)^{5-2} = 3^3 = 27$ pohon. Latihan: berapa banyak pohon berlabel berorde 6 yang seluruh simpul bernomor ganjilnya ($\{1,3,5\}$) berupa daun? (jawab: $(6-3)^{6-2} = 3^4 = 81$ pohon).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau pembatasan langsung pada derajat/daun; kendala sisi terlarang memakai Teorema Matriks-Pohon.</p>
  <h4>Keterkaitan</h4><p>Menutup Bagian I (Pohon Tak Berakar) sebelum beralih ke Bagian II (Pohon Berakar) pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira 'minimal $k$ daun' sama dengan 'tepat $k$ simpul tertentu jadi daun'.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pengantar Pohon Berakar dan Relasi Hierarkis</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka Bagian II memperkenalkan pohon berakar beserta kosakata hierarki keluarga (orang tua, anak, saudara, leluhur, keturunan) dan definisi subpohon.</p>

  <details>
  <summary><h3>A. Definisi pohon berakar dan orientasi sisi otomatis</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan pohon berakar $(T, r)$ dan menjelaskan bagaimana penetapan satu akar mengorientasikan seluruh sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan pohon berakar $(T, r)$ dan menjelaskan bagaimana penetapan satu akar mengorientasikan seluruh sisi.</p>
  <h4>Poin bahasan</h4><p>Pohon berakar adalah pohon $T$ dengan satu simpul khusus $r$ yang dipilih sebagai akar (*root*); Setiap sisi otomatis berarah menjauh dari akar (menuju simpul berjarak lebih jauh dari $r$); Satu pohon tak berakar berorde $n$ dapat menghasilkan paling banyak $n$ pohon berakar berbeda (lebih sedikit jika simetris).</p>
  <h4>Definisi &amp; notasi</h4><p>$(T, r)$ dengan $r \in V(T)$; arah sisi $(u, v)$ memenuhi $d(r, v) = d(r, u) + 1$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah orientasi: (1) tetapkan akar $r$; (2) urutkan simpul berdasarkan jarak dari $r$; (3) arahkan setiap sisi dari jarak $k$ ke jarak $k+1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lintasan $P_4$ menghasilkan tepat 2 pohon berakar tak isomorfik: satu berakar di ujung ($d=3$), satu berakar di simpul dalam ($d=2$). Latihan: berapa banyak pohon berakar tak isomorfik yang dapat dibentuk dari bintang $K_{1,4}$? (jawab: 2 pohon — berakar di pusat atau berakar di salah satu daun).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas graf berarah asiklik umum (DAG) yang tidak berasal dari pohon.</p>
  <h4>Keterkaitan</h4><p>Mengalihkan pembahasan dari struktur simetris Bab 1–9 ke hierarki bertingkat Bab 10–19.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemilihan akar yang berbeda pada pohon tak berakar selalu menghasilkan pohon berakar non-isomorfik.</p>
  </details>

  <details>
  <summary><h3>B. Terminologi hubungan keluarga: orang tua, anak, dan saudara</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan relasi orang tua (*parent*), anak (*child*), dan saudara (*sibling*) secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan relasi orang tua (*parent*), anak (*child*), dan saudara (*sibling*) secara presisi.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap simpul $v \ne r$, orang tua $v$ adalah satu-satunya tetangga $u$ yang lebih dekat ke akar; Akar $r$ adalah satu-satunya simpul yang tidak memiliki orang tua; Dua simpul berbeda disebut saudara bila keduanya memiliki orang tua yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{parent}(v) = u$; $\text{children}(u) = \{v : \text{parent}(v) = u\}$ (Epp, 2020, Bab 10.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan dasar: setiap simpul non-akar memiliki tepat 1 orang tua; jumlah seluruh anak dari semua simpul dalam pohon berorde $v$ tepat sama dengan $v - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam pohon berakar 10 simpul, akar memiliki 3 anak dan dua dari anaknya masing-masing punya 2 anak; maka sisa $10 - 1 - 3 - 4 = 2$ simpul pasti merupakan cucu lebih bawah. Latihan: berapa banyak jumlah anak total pada pohon berakar 15 simpul? (jawab: tepat $15 - 1 = 14$ anak).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengizinkan dua orang tua bagi satu simpul (itu membentuk siklus/DAG, bukan pohon).</p>
  <h4>Keterkaitan</h4><p>Menjadi kosakata kerja wajib pada seluruh subbab pohon $m$-ari dan pohon biner (Bab 13–19).</p>
  <h4>Kesalahan umum</h4><p>Menganggap akar memiliki derajat sama dengan banyak anaknya ditambah satu.</p>
  </details>

  <details>
  <summary><h3>C. Leluhur (ancestors), keturunan (descendants), dan relasi urutan parsial</h3></summary>

  <p><strong>Catatan:</strong> Mengenali leluhur dan keturunan sebagai lintasan turun dari akar serta kaitannya dengan urutan parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali leluhur dan keturunan sebagai lintasan turun dari akar serta kaitannya dengan urutan parsial.</p>
  <h4>Poin bahasan</h4><p>Leluhur sejati $v$ adalah seluruh simpul pada lintasan tunggal dari akar $r$ ke $v$ (tidak termasuk $v$ sendiri); Keturunan sejati $u$ adalah seluruh simpul yang memuat $u$ sebagai leluhur sejatinya; Relasi '$u$ leluhur dari $v$' bersifat refleksif, antisimetris, dan transitif (urutan parsial).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Anc}(v)$ himpunan leluhur; $\text{Desc}(u)$ himpunan keturunan (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Leluhur bersama terendah (*lowest common ancestor*, LCA) dari $u$ dan $v$ adalah simpul terdalam yang berada di $\text{Anc}(u) \cap \text{Anc}(v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rantai $r \to a \to b \to c$, leluhur sejati $c$ adalah $\{r, a, b\}$ dan keturunan sejati $a$ adalah $\{b, c\}$. Latihan: apakah dua saudara berbeda dapat menjadi leluhur bagi satu sama lain? (jawab: tidak, karena jarak mereka ke akar sama).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma *binary lifting* pencari LCA (ranah Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Menyambung dengan konsep urutan parsial (*poset*) dan diagram Hasse pada cabang Logika/Diskrit.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan himpunan leluhur hanya dengan orang tua saja dan melupakan kakek/buyut hingga akar.</p>
  </details>

  <details>
  <summary><h3>D. Subpohon berakar dan definisi rekursif pohon berakar</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan subpohon $T_u$ yang berakar di $u$ serta menyusun definisi induktif pohon berakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan subpohon $T_u$ yang berakar di $u$ serta menyusun definisi induktif pohon berakar.</p>
  <h4>Poin bahasan</h4><p>Subpohon berakar di $u$ terdiri atas $u$ beserta seluruh keturunannya dan sisi-sisi di antaranya; Definisi rekursif: sebuah simpul tunggal adalah pohon berakar; jika $T_1, \dots, T_k$ adalah pohon berakar saling lepas, menghubungkan akar barunya $r$ ke setiap akar $T_i$ membentuk pohon berakar baru; Definisi rekursif ini memungkinkan pembuktian lewat induksi struktural.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_u$ subpohon terinduksi pada $\{u\} \cup \text{Desc}(u)$ dengan akar $u$ (Epp, 2020, Bab 10.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas ukuran: $|V(T_u)| = 1 + \sum_{w \in \text{children}(u)} |V(T_w)|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika akar $r$ memiliki 3 anak yang ukuran subpohonnya berturut-turut 4, 2, dan 5, maka total simpul pohon adalah $1 + 4 + 2 + 5 = 12$. Latihan: apakah penghapusan satu daun pada pohon berakar mempertahankan struktur pohon berakar (selama bukan $K_1$)? (jawab: ya).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pohon rentang atau penghapusan subtree dalam manajemen memori.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi definisi rekursif pohon biner (Bab 16) dan bilangan Catalan (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung simpul $u$ sendiri ($+1$) saat menjumlahkan ukuran subpohon anak-anaknya.</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan definisi daun dan simpul internal pada pohon berakar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara eksplisit perbedaan status akar $r$ sebagai simpul dalam vs daun pada pohon berakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara eksplisit perbedaan status akar $r$ sebagai simpul dalam vs daun pada pohon berakar.</p>
  <h4>Poin bahasan</h4><p>Pada pohon berakar, daun adalah simpul yang tidak memiliki anak ($|\text{children}(u)| = 0$); Simpul internal (*internal vertex*) adalah simpul yang memiliki minimal satu anak ($|\text{children}(u)| \ge 1$); Akibatnya akar pada pohon $K_1$ dianggap daun, dan akar berderajat 1 (punya tepat 1 anak) dianggap simpul internal — berbeda dari konvensi tak berakar!.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $u \ne r$: $\deg(u) = |\text{children}(u)| + 1$; untuk $u = r$: $\deg(r) = |\text{children}(r)|$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus penting: $v = i + \ell$, di mana $i$ banyak simpul internal dan $\ell$ banyak daun (selalu saling lepas dan mencakup semua simpul).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lintasan $r - a - b$ yang berakar di $r$, simpul internalnya adalah $\{r, a\}$ ($i=2$) dan daunnya hanya $\{b\}$ ($\ell=1$), total $v=3$. Latihan: pada pohon bintang $K_{1,4}$ yang berakar di salah satu daunnya, berapa banyak simpul internal dan daunnya? (jawab: $i=2$ yaitu akar dan pusat bintang, serta $\ell=3$ daun tersisa).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah definisi daun tak berakar pada Bab 2 untuk soal graf biasa.</p>
  <h4>Keterkaitan</h4><p>Wajib dikuasai sebelum mempelajari rumus pencacahan pohon $m$-ari di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan syarat $\deg(u)=1$ pada akar berakar lalu keliru menyebut akar beranak satu sebagai daun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kedalaman, Aras (Level), dan Tinggi Pohon Berakar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membakukan ukuran vertikal pohon berakar — level (aras), kedalaman simpul, dan tinggi pohon — beserta konvensi berbasis sisi versus berbasis simpul.</p>

  <details>
  <summary><h3>A. Level (aras) dan kedalaman simpul dari akar</h3></summary>

  <p><strong>Catatan:</strong> Menghitung level/kedalaman sebuah simpul sebagai panjang lintasan tunggal dari akar ke simpul tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung level/kedalaman sebuah simpul sebagai panjang lintasan tunggal dari akar ke simpul tersebut.</p>
  <h4>Poin bahasan</h4><p>Level (atau kedalaman) simpul $u$ adalah panjang lintasan dari akar $r$ menuju $u$; Akar $r$ berada pada level 0 (konvensi berbasis sisi); anak-anak akar berada pada level 1; Setiap langkah ke anak meningkatkan level simpul sebesar tepat 1.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{level}(u) = \text{depth}(u) = d(r, u)$ dengan $\text{level}(r) = 0$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rekursif: $\text{depth}(r) = 0$; jika $u = \text{parent}(v)$, maka $\text{depth}(v) = \text{depth}(u) + 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rantai $r \to a \to b \to c$, kedalaman berturut-turut adalah $0, 1, 2, 3$. Latihan: jika simpul $x$ berada pada level 4 dan memiliki 2 anak, pada level berapa kedua anaknya berada? (jawab: level 5).</p>
  <h4>Batas Cakupan</h4><p>Sebagian kecil buku teks ilmu komputer memakai konvensi level akar = 1; buku ini konsisten memakai level akar = 0 mengikuti Rosen dan Epp.</p>
  <h4>Keterkaitan</h4><p>Menjadi besaran dasar bagi tinggi pohon di Subbab 11B dan batas daun di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konvensi level akar = 0 dan level akar = 1 di tengah satu perhitungan yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Tinggi pohon berakar dan tinggi simpul individual</h3></summary>

  <p><strong>Catatan:</strong> Membedakan tinggi pohon $h(T)$ (kedalaman maksimum seluruh daun) dari kedalaman simpul tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tinggi pohon $h(T)$ (kedalaman maksimum seluruh daun) dari kedalaman simpul tunggal.</p>
  <h4>Poin bahasan</h4><p>Tinggi pohon berakar $h(T)$ adalah level maksimum di antara seluruh simpul di $T$; Tinggi suatu simpul $u$ adalah panjang lintasan terpanjang ke bawah dari $u$ menuju daun dalam subpohon $T_u$; Seluruh daun memiliki tinggi 0; pohon trivial $K_1$ memiliki tinggi $h(K_1) = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$h(T) = \max_{u \in V(T)} \text{depth}(u) = \text{height}(r)$ (Epp, 2020, Bab 10.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus rekursif tinggi: $\text{height}(\text{daun}) = 0$; $\text{height}(u) = 1 + \max_{w \in \text{children}(u)} \text{height}(w)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pohon lintasan $P_5$ berakar di ujung, tingginya $h = 4$; berakar di simpul tengah, tingginya $h = 2$. Latihan: berapa tinggi pohon bintang $K_{1,7}$ yang berakar di pusatnya? (jawab: $h = 1$, karena seluruh daun berada di level 1).</p>
  <h4>Batas Cakupan</h4><p>Tinggi berbasis jumlah simpul ($h + 1$) tidak digunakan sebagai rumus utama di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi ukuran langsung pada teorema batas daun $\ell \le m^h$ di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tinggi simpul sama dengan kedalamannya (keduanya bergerak dari arah yang berlawanan).</p>
  </details>

  <details>
  <summary><h3>C. Hubungan tinggi pohon berakar dengan radius dan diameter tak berarah</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan tinggi pohon berakar $h(T, r)$ terhadap radius $r(T)$ dan diameter $d(T)$ dari pohon tak berakar dasarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan tinggi pohon berakar $h(T, r)$ terhadap radius $r(T)$ dan diameter $d(T)$ dari pohon tak berakar dasarnya.</p>
  <h4>Poin bahasan</h4><p>Memilih sembarang akar $r$ menghasilkan tinggi $h(T, r) = \varepsilon(r)$; Tinggi minimum yang mungkin diperoleh tepat ketika akar dipilih di pusat pohon: $\min_r h(T, r) = r(T) = \lceil d(T)/2 \rceil$; Tinggi maksimum yang mungkin diperoleh ketika akar dipilih di ujung diameter: $\max_r h(T, r) = d(T)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$r(T) \le h(T, r) \le d(T)$ untuk setiap pilihan akar $r \in V(T)$ (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Optimasi pengakaran: untuk meminimumkan tinggi pohon berakar dari suatu pohon tak berakar, selalu pilih salah satu simpul di pusat $Z(T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon $P_7$ ($d=6, r=3$) memiliki tinggi 3 jika diakar di simpul tengah, dan tinggi 6 jika diakar di ujung. Latihan: bila diameter suatu pohon adalah 9, berapakah tinggi minimum dan maksimum saat pohon itu diberi akar? (jawab: minimum $\lceil 9/2 \rceil = 5$ dan maksimum $9$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penyeimbangan ulang pohon biner pencarian dinamis (AVL/Red-Black).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara erat Bab 7 (Metrik Pohon) dengan Bab 11 (Tinggi Pohon Berakar).</p>
  <h4>Kesalahan umum</h4><p>Mengira akar dengan tinggi minimum selalu unik (untuk diameter ganjil ada dua pilihan pusat optimal).</p>
  </details>

  <details>
  <summary><h3>D. Jumlah kedalaman dan panjang lintasan internal/eksternal</h3></summary>

  <p><strong>Catatan:</strong> Menghitung panjang lintasan internal ($I$) dan eksternal ($E$) pada pohon berakar sebagai ukuran biaya akses rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang lintasan internal ($I$) dan eksternal ($E$) pada pohon berakar sebagai ukuran biaya akses rata-rata.</p>
  <h4>Poin bahasan</h4><p>Panjang lintasan internal $I$ adalah jumlah kedalaman seluruh simpul internal; Panjang lintasan eksternal $E$ adalah jumlah kedalaman seluruh daun; Pada pohon biner penuh dengan $n$ simpul internal, berlaku identitas klasik $E = I + 2n$.</p>
  <h4>Definisi &amp; notasi</h4><p>$I = \sum_{u \text{ internal}} \text{depth}(u)$; $E = \sum_{w \text{ daun}} \text{depth}(w)$ (Knuth, 1997, Bagian 2.3.4.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Induksi identitas Knuth: mengganti satu daun berkedalaman $d$ menjadi simpul internal dengan 2 daun berkedalaman $d+1$ menambah $I$ sebesar $d$ dan menambah $E$ sebesar $2(d+1) - d = d + 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pohon biner penuh tinggi 2 ($n=3$ internal, 4 daun): $I = 0 + 1 + 1 = 2$ dan $E = 4(2) = 8 = 2 + 2(3)$. Latihan: sebuah pohon biner penuh memiliki 5 simpul internal dan panjang lintasan internal $I = 6$; hitung panjang lintasan eksternalnya! (jawab: $E = 6 + 2(5) = 16$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya rata-rata pohon pencarian biner acak ($\approx 1{,}386 n \log_2 n$).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kedalaman rata-rata pada kode prefiks dan pohon keputusan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan akar ke dalam $E$ atau menghitung simpul daun di $I$ sehingga identitas $E = I + 2n$ meleset.</p>
  </details>

  <details>
  <summary><h3>E. Pohon berakar seimbang (balanced) vs sangat miring (degenerate)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan dua ekstrem struktural pohon berakar: seimbang sempurna versus rantai linier miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua ekstrem struktural pohon berakar: seimbang sempurna versus rantai linier miring.</p>
  <h4>Poin bahasan</h4><p>Pohon berakar disebut seimbang (*balanced*) bila seluruh daun berada pada level $h$ atau $h - 1$; Pohon miring (*skewed/degenerate*) adalah lintasan panjang di mana setiap simpul internal hanya memiliki 1 anak; Selisih tinggi keduanya untuk $v$ simpul sangat besar: $\Theta(\log v)$ dibanding $v - 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat seimbang (Rosen): $\forall w \in L(T),\; \text{depth}(w) \in \{h-1, h\}$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan ekstrem biner ($v=15$): pohon biner sempurna memiliki $h = 3$ (8 daun di level 3), sedangkan pohon miring memiliki $h = 14$ (1 daun di level 14).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon biner dengan 6 daun pada level 3 dan 2 daun pada level 2 bersifat seimbang karena seluruh daun berada di level 2 atau 3. Latihan: apakah pohon berakar dengan daun di level 1, 2, dan 3 tergolong seimbang menurut definisi Rosen? (jawab: tidak, karena ada daun di level $1 \lt 3-1=2$).</p>
  <h4>Batas Cakupan</h4><p>Definisi seimbang berbasis tinggi subpohon AVL ($|\Delta h| \le 1$) berbeda sedikit dan dibahas di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke pohon $m$-ari lengkap dan batas tinggi di Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Mengira definisi 'seimbang Rosen' sama dengan 'jumlah daun kiri = jumlah daun kanan'.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Pohon Berurutan (Ordered Trees) dan Struktur Hierarki</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan pohon berakar biasa dari pohon berurutan (anak-anak tersusun kiri ke kanan) serta menunjukkan penerapannya pada daftar isi, sistem berkas, dan silsilah.</p>

  <details>
  <summary><h3>A. Pohon berakar tak berurutan vs pohon berurutan (*ordered/plane trees*)</h3></summary>

  <p><strong>Catatan:</strong> Memahami kapan urutan kiri-ke-kanan anak suatu simpul memengaruhi kesamaan struktur dua pohon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kapan urutan kiri-ke-kanan anak suatu simpul memengaruhi kesamaan struktur dua pohon.</p>
  <h4>Poin bahasan</h4><p>Pada pohon berakar tak berurutan, anak-anak suatu simpul membentuk himpunan tanpa urutan; Pada pohon berakar berurutan, anak-anak setiap simpul disusun dalam daftar terurut dari kiri ke kanan; Dua pohon berurutan dapat isomorfik sebagai pohon tak berurutan namun *berbeda* sebagai pohon berurutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon berurutan (*plane tree*): setiap simpul $u$ memiliki tupel terurut anak $(c_1, c_2, \dots, c_k)$ (Knuth, 1997, Bagian 2.3.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kesetaraan: pohon berurutan $T_1 = T_2$ hanya jika akarnya sama dan urutan subpohon anak ke-$i$ identik untuk setiap $i = 1, \dots, k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: akar $r$ dengan anak kiri beranak 1 dan anak kanan berupa daun *berbeda* dari akar $r$ dengan anak kiri daun dan anak kanan beranak 1 (keduanya tetap isomorfik sebagai pohon tak berurutan). Latihan: berapa banyak pohon berurutan berbeda dengan 4 simpul? (jawab: bilangan Catalan $C_3 = 5$ pohon).</p>
  <h4>Batas Cakupan</h4><p>Konsep pohon biner berurutan khusus (bedakan anak kiri vs kanan meski hanya punya 1 anak) dibahas penuh di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib untuk pohon ekspresi (Bab 18) dan pencacahan Catalan (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi dua subpohon anak berbeda pada pohon berurutan lalu menganggap keduanya tetap sama.</p>
  </details>

  <details>
  <summary><h3>B. Representasi pohon berurutan dengan sistem penomoran Dewey</h3></summary>

  <p><strong>Catatan:</strong> Menuliskan alamat unik setiap simpul pohon berurutan menggunakan notasi penomoran desimal bertingkat (*universal address system*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan alamat unik setiap simpul pohon berurutan menggunakan notasi penomoran desimal bertingkat (*universal address system*).</p>
  <h4>Poin bahasan</h4><p>Akar diberi alamat `0` (atau string kosong); Anak-anak akar diberi label `1, 2, ..., k` dari kiri ke kanan; Secara umum, anak ke-$j$ dari simpul beralamat `A` diberi alamat `A.j`.</p>
  <h4>Definisi &amp; notasi</h4><p>Alamat universal $\text{addr}(u) = (a_1, a_2, \dots, a_d)$ dengan $d = \text{depth}(u)$ (Rosen, 2019, Bab 11.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan leksikografis pada himpunan alamat universal tepat memulihkan urutan kunjungan praorder (dibahas lebih lanjut di Buku 25).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada struktur bab buku, `2.3.1` adalah anak pertama dari simpul `2.3`, yang berada pada level 3 dari akar. Latihan: siapa orang tua dan saudara kiri dari simpul beralamat `3.2.4`? (jawab: orang tua `3.2` dan saudara kiri `3.2.3`).</p>
  <h4>Batas Cakupan</h4><p>Penelusuran praorder, in-order, dan pascaorder secara algoritmik dibahas penuh di Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menyediakan notasi indeks praktis bagi struktur hierarki nyata seperti daftar isi dokumen dan direktori.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira panjang kode `2.3.1` menunjukkan jumlah saudara alih-alih kedalaman simpul.</p>
  </details>

  <details>
  <summary><h3>C. Notasi kurung bersarang (*nested parentheses*) dan diagram himpunan</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi pohon berurutan ke bentuk teks satu baris menggunakan kurung bersarang dan diagram Venn bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi pohon berurutan ke bentuk teks satu baris menggunakan kurung bersarang dan diagram Venn bertingkat.</p>
  <h4>Poin bahasan</h4><p>Pohon berurutan dapat ditulis sebagai `r(T1, T2, ..., Tk)` tanpa kehilangan informasi urutan; Setiap pasangan kurung mewakili tepat satu subpohon berakar; Diagram Venn bersarang merepresentasikan relasi keturunan secara visual melalui inklusi wilayah.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk tekstual: $\text{str}(r) = r(\text{str}(c_1), \dots, \text{str}(c_k))$; untuk daun $\text{str}(w) = w$ (Knuth, 1997, Bagian 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan validitas: jumlah kurung buka `'('` wajib tepat sama dengan jumlah kurung tutup `')'`, dan selalu sama dengan banyak simpul internal $i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon `A(B(D, E), C(F))` memiliki akar `A`, 3 simpul internal (`A, B, C`), dan 3 daun (`D, E, F`). Latihan: tentukan orang tua dan level dari simpul `G` pada pohon `R(A(B, C), D(E(F, G)))`! (jawab: orang tua `E`, level 3).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup format serialisasi JSON/XML dalam pemrograman (cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Memudahkan penulisan pohon berurutan secara ringkas pada soal ujian maupun dokumentasi Blueprint.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung kurung tutup saat membaca level simpul di sebelah kanan pohon.</p>
  </details>

  <details>
  <summary><h3>D. Transformasi korespondensi alami: pohon berurutan ke pohon biner</h3></summary>

  <p><strong>Catatan:</strong> Mengubah sembarang pohon berurutan (anak tak terbatas) menjadi pohon biner menggunakan aturan *left-child, right-sibling* (LCRS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah sembarang pohon berurutan (anak tak terbatas) menjadi pohon biner menggunakan aturan *left-child, right-sibling* (LCRS).</p>
  <h4>Poin bahasan</h4><p>Anak paling kiri dari $u$ menjadi **anak kiri** dari $u$ pada pohon biner hasil; Saudara tepat di sebelah kanan dari $v$ menjadi **anak kanan** dari $v$ pada pohon biner hasil; Akibat korespondensi Knuth ini, akar pohon berurutan selalu tidak memiliki anak kanan pada pohon binernya.</p>
  <h4>Definisi &amp; notasi</h4><p>Bijeksi Knuth (*natural correspondence*) antara pohon berurutan $n+1$ simpul dan pohon biner $n$ simpul (pada akar tanpa anak kanan) (Knuth, 1997, Bagian 2.3.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) sambungkan tiap simpul hanya ke anak pertamanya (edge kiri); (2) sambungkan tiap simpul ke saudara kanannya (edge kanan); (3) hapus semua sisi induk–anak lama selain anak pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada `A(B, C, D)`, di representasi biner: `B` anak kiri `A`, `C` anak kanan `B`, `D` anak kanan `C`. Latihan: jika simpul `X` pada pohon berurutan memiliki 4 anak dan 2 saudara kanan, berapa anak kiri dan kanan `X` di pohon biner LCRS? (jawab: anak kirinya adalah anak pertama `X`, dan anak kanannya adalah saudara kanan pertama `X`).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur pointer memori C/Python untuk implementasi LCRS.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara langsung mengapa cacah pohon berurutan $n+1$ simpul sama dengan cacah pohon biner $n$ simpul (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan seluruh saudara ke induk yang sama alih-alih membentuk rantai anak kanan berurutan.</p>
  </details>

  <details>
  <summary><h3>E. Pemodelan hierarki nyata: sistem berkas, organisasi, dan silsilah</h3></summary>

  <p><strong>Catatan:</strong> Memetakan tiga contoh hierarki sehari-hari ke dalam model pohon berurutan beserta aturan batasannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan tiga contoh hierarki sehari-hari ke dalam model pohon berurutan beserta aturan batasannya.</p>
  <h4>Poin bahasan</h4><p>Sistem berkas direktori membentuk pohon berakar dengan folder sebagai simpul internal dan berkas sebagai daun (tanpa *symlink* siklik); Bagan organisasi dengan satu pimpinan puncak dan garis komando tunggal membentuk pohon berurutan; Pohon keturunan keluarga dari satu leluhur membentuk pohon berakar (berbeda dari graf silsilah dua orang tua yang dapat memuat siklus).</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur absolut direktori `/home/user/docs` koresponden dengan lintasan tunggal dari akar `/` ke simpul (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keabsahan model: pastikan setiap entitas non-akar tepat memiliki 1 simpul induk dan tidak ada tautan melingkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: direktori kosong adalah daun (tidak punya anak), bukan simpul internal. Latihan: mengapa penambahan *shortcut/symlink* dari subfolder ke folder induk merusak model pohon sistem berkas? (jawab: karena menciptakan siklus sehingga graf bukan lagi pohon).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas graf ketergantungan paket perangkat lunak (DAG).</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pohon berurutan sebelum masuk ke keluarga khusus pohon $m$-ari di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan struktur organisasi matriks (satu karyawan punya dua atasan langsung) sebagai pohon.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pohon m-ari Penuh dan Lengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendefinisikan kelas terstruktur pohon berakar di mana jumlah anak setiap simpul dibatasi oleh konstanta m, membedakan pohon m-ari umum, penuh (full), lengkap (complete), dan sempurna (perfect).</p>

  <details>
  <summary><h3>A. Definisi pohon m-ari umum ($m \ge 2$)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan pohon berakar $m$-ari berdasarkan batas maksimum jumlah anak pada setiap simpulnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan pohon berakar $m$-ari berdasarkan batas maksimum jumlah anak pada setiap simpulnya.</p>
  <h4>Poin bahasan</h4><p>Pohon berakar disebut **$m$-ari** jika setiap simpul internal memiliki paling banyak $m$ anak; Untuk $m=2$ diperoleh pohon biner (*binary tree*); untuk $m=3$ diperoleh pohon terner (*ternary tree*); Pohon $m$-ari umum mengizinkan simpul internal memiliki antara $1$ hingga $m$ anak.</p>
  <h4>Definisi &amp; notasi</h4><p>$\forall u \in V(T),\; |\text{children}(u)| \le m$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keanggotaan: temukan nilai $k = \max_{u} |\text{children}(u)|$; pohon tergolong $m$-ari untuk setiap $m \ge k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon di mana simpul internal memiliki berturut-turut 1, 2, dan 3 anak adalah pohon 3-ari (juga sah disebut 4-ari), bukan biner. Latihan: apakah pohon bintang $K_{1,5}$ berakar di pusat termasuk pohon 4-ari? (jawab: tidak, karena akarnya memiliki 5 anak $> 4$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pohon-B (*B-tree*) yang memiliki batas bawah jumlah anak sekaligus urutan kunci.</p>
  <h4>Keterkaitan</h4><p>Menjadi definisi induk bagi pohon $m$-ari penuh (Subbab 13B) dan pohon biner (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengira pohon $m$-ari wajib memiliki tepat $m$ anak pada setiap simpul internal.</p>
  </details>

  <details>
  <summary><h3>B. Definisi pohon m-ari penuh (*full m-ary tree*)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan pohon $m$-ari penuh (setiap simpul internal tepat punya $m$ anak) dari pohon $m$-ari umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pohon $m$-ari penuh (setiap simpul internal tepat punya $m$ anak) dari pohon $m$-ari umum.</p>
  <h4>Poin bahasan</h4><p>Pohon $m$-ari disebut **penuh (*full*)** bila setiap simpul internal memiliki tepat $m$ anak (tidak boleh kurang); Setiap simpul dalam pohon $m$-ari penuh hanya memiliki dua pilihan jumlah anak: $0$ (daun) atau $m$ (internal); Istilah alternatif pada beberapa literatur adalah *strictly $m$-ary* atau *proper $m$-ary*.</p>
  <h4>Definisi &amp; notasi</h4><p>$\forall u \in V(T),\; |\text{children}(u)| \in \{0, m\}$ (Epp, 2020, Bab 10.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan cepat: bila ada satu saja simpul internal yang hanya memiliki 1 sampai $m-1$ anak, pohon itu bukan $m$-ari penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon biner penuh selalu memiliki 0 atau 2 anak per simpul (tidak boleh ada simpul beranak 1). Latihan: sebuah pohon terner penuh memiliki 4 simpul internal; berapa banyak total anaknya? (jawab: $4 \times 3 = 12$ anak, sehingga total $v = 13$ simpul).</p>
  <h4>Batas Cakupan</h4><p>Perhatikan perbedaan istilah Inggris: di beberapa buku algoritma, *full* disebut *strict* dan *perfect* disebut *full*.</p>
  <h4>Keterkaitan</h4><p>Sifat 'penuh' adalah syarat wajib agar rumus eksak $v = mi + 1$ di Bab 14 berlaku.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pohon biner penuh (0 atau 2 anak) dengan pohon biner sempurna (seluruh daun di level sama).</p>
  </details>

  <details>
  <summary><h3>C. Pohon m-ari lengkap (*complete m-ary tree*)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan pohon $m$-ari lengkap berdasarkan aturan pengisian penuh pada setiap aras dan pengisian kiri-ke-kanan di aras terakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan pohon $m$-ari lengkap berdasarkan aturan pengisian penuh pada setiap aras dan pengisian kiri-ke-kanan di aras terakhir.</p>
  <h4>Poin bahasan</h4><p>Pada pohon $m$-ari lengkap ber-tinggi $h$, seluruh level $0, 1, \dots, h-1$ terisi penuh (maksimal $m^k$ simpul pada level $k$); Pada level terakhir $h$, simpul-simpul terisi rapat dari kiri ke kanan tanpa celah kosong di sebelah kiri; Pohon $m$-ari lengkap sangat penting karena dapat disimpan dalam larik (*array*) tanpa pointer kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk level $k \lt h$, jumlah simpul $= m^k$; untuk $k = h$, jumlah simpul berada di $[1, m^h]$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Indeks larik berbasis-0 untuk pohon biner lengkap: induk di $\lfloor (j-1)/2 \rfloor$, anak kiri di $2j+1$, anak kanan di $2j+2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon biner lengkap dengan 10 simpul memiliki level 0 (1), level 1 (2), level 2 (4), dan level 3 (3 simpul paling kiri); tingginya $h = 3$. Latihan: tentukan tinggi pohon biner lengkap dengan 20 simpul! (jawab: $\lfloor \log_2 20 \rfloor = 4$).</p>
  <h4>Batas Cakupan</h4><p>Struktur *binary heap* dan algoritma *heapsort* menjadi milik cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi struktur penghubung antara pohon $m$-ari penuh dan batas tinggi minimum di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira pohon $m$-ari lengkap selalu juga pohon $m$-ari penuh (penyangkal: pohon biner lengkap dengan 2 simpul punya akar beranak 1).</p>
  </details>

  <details>
  <summary><h3>D. Pohon m-ari sempurna (*perfect m-ary tree*)</h3></summary>

  <p><strong>Catatan:</strong> Memahami pohon $m$-ari sempurna di mana seluruh simpul internal tepat punya $m$ anak dan semua daun berada pada level yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pohon $m$-ari sempurna di mana seluruh simpul internal tepat punya $m$ anak dan semua daun berada pada level yang sama.</p>
  <h4>Poin bahasan</h4><p>Pohon $m$-ari sempurna adalah kasus khusus yang sekaligus *penuh*, *lengkap*, dan *seimbang sempurna*; Jumlah simpul pada level $k$ tepat sama dengan $m^k$ untuk setiap $k = 0, 1, \dots, h$; Seluruh daun berada tepat pada level terbawah $h$ sehingga berjumlah $\ell = m^h$.</p>
  <h4>Definisi &amp; notasi</h4><p>$v = \sum_{k=0}^h m^k = \frac{m^{h+1} - 1}{m - 1}$; $\ell = m^h$; $i = \frac{m^h - 1}{m - 1}$ (Epp, 2020, Bab 10.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi deret geometri: pada pohon biner sempurna ($m=2$) tinggi $h$, berlaku $v = 2^{h+1} - 1$, $\ell = 2^h$, dan $i = 2^h - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon terner sempurna tinggi 2 memiliki $v = (3^3-1)/2 = 13$ simpul, $\ell = 9$ daun, dan $i = 4$ simpul internal. Latihan: berapa banyak total simpul pada pohon biner sempurna tinggi 5? (jawab: $2^{5+1} - 1 = 63$ simpul, terdiri atas 31 internal dan 32 daun).</p>
  <h4>Batas Cakupan</h4><p>Pada praktik, ukuran pohon jarang tepat berbentuk $(m^{h+1}-1)/(m-1)$.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas atas maksimum jumlah simpul dan daun untuk tinggi $h$ tertentu di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambah 1 pada pangkat $h$ di rumus $v = 2^{h+1} - 1$.</p>
  </details>

  <details>
  <summary><h3>E. Diagram klasifikasi dan contoh pembanding (full vs complete vs perfect)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan perbandingan tegas ketiga sifat agar pembaca mampu mengklasifikasikan setiap diagram pohon dengan benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan perbandingan tegas ketiga sifat agar pembaca mampu mengklasifikasikan setiap diagram pohon dengan benar.</p>
  <h4>Poin bahasan</h4><p>Setiap pohon sempurna pasti penuh dan sekaligus lengkap; Pohon penuh belum tentu lengkap maupun seimbang (misalnya pohon miring beranak 0 atau 2); Pohon lengkap belum tentu penuh (boleh ada tepat satu simpul internal terakhir beranak kurang dari $m$).</p>
  <h4>Definisi &amp; notasi</h4><p>Inklusi himpunan: $\text{Sempurna} \subset (\text{Penuh} \cap \text{Lengkap})$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga pertanyaan uji: (1) Apakah tiap simpul internal punya tepat $m$ anak? (penuh) (2) Apakah tiap level atas penuh dan level bawah rapat kiri? (lengkap) (3) Apakah semua daun di level sama dan penuh? (sempurna).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon biner dengan akar punya 2 anak, dan hanya anak kirinya punya 2 anak ($v=5, h=2$) bersifat penuh dan lengkap sekaligus, namun *bukan* sempurna karena ada daun di level 1 dan level 2. Latihan: dapatkah pohon biner lengkap dengan 6 simpul bersifat penuh? (jawab: tidak, karena $v$ pohon biner penuh selalu ganjil!).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas klasifikasi ke pohon multi-arah tak seragam.</p>
  <h4>Keterkaitan</h4><p>Mencegah miskonsepsi paling umum di seluruh topik pohon berakar sebelum masuk ke rumus hitung Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap istilah *full* dan *complete* selalu memiliki arti yang sama lintas buku teks.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Rumus Pencacahan Pohon m-ari Penuh (v, i, ℓ)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dan melatih teorema fundamental yang menghubungkan jumlah total simpul (v), simpul internal (i), dan daun (ℓ) pada setiap pohon m-ari penuh.</p>

  <details>
  <summary><h3>A. Penurunan teorema v = mi + 1 pada pohon m-ari penuh</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa mengetahui salah satu dari $(v, i, \ell)$ langsung menentukan dua besaran lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa mengetahui salah satu dari $(v, i, \ell)$ langsung menentukan dua besaran lainnya.</p>
  <h4>Poin bahasan</h4><p>Setiap simpul internal pada pohon $m$-ari penuh memiliki tepat $m$ anak, sehingga total seluruh anak di pohon adalah $mi$; Setiap simpul dalam pohon kecuali akar merupakan anak dari tepat satu simpul internal, sehingga $v - 1 = mi$; Oleh karena itu, $v = mi + 1$ berlaku untuk semua pohon $m$-ari penuh tanpa peduli bentuk dan tingginya.</p>
  <h4>Definisi &amp; notasi</h4><p>$v$ total simpul, $i$ simpul internal, $\ell$ daun, $m$ aritas ($m \ge 2$) (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas dasar: $v = mi + 1$ dan $v = i + \ell$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon 4-ari penuh dengan 7 simpul internal memiliki $v = 4(7) + 1 = 29$ simpul dan $\ell = 29 - 7 = 22$ daun. Latihan: mungkinkah ada pohon terner penuh dengan 20 simpul? (jawab: tidak, karena $20 - 1 = 19$ tidak habis dibagi 3).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pohon $m$-ari *penuh*; pada pohon $m$-ari umum berlaku pertidaksamaan $v \le mi + 1$.</p>
  <h4>Keterkaitan</h4><p>Menjadi teorema paling sering diuji pada topik pohon berakar dan langsung dipakai di Bab 14B–14F.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan $v = mi + 1$ pada pohon $m$-ari yang memiliki simpul internal beranak kurang dari $m$.</p>
  </details>

  <details>
  <summary><h3>B. Tiga pasangan rumus ekivalen dari v, i, dan ℓ</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan enam bentuk eksplisit yang menghubungkan $v, i,$ dan $\ell$ pada pohon $m$-ari penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan enam bentuk eksplisit yang menghubungkan $v, i,$ dan $\ell$ pada pohon $m$-ari penuh.</p>
  <h4>Poin bahasan</h4><p>Diketahui $i$: $v = mi + 1$ dan $\ell = (m - 1)i + 1$; Diketahui $v$: $i = (v - 1)/m$ dan $\ell = ((m - 1)v + 1)/m$; Diketahui $\ell$: $i = (\ell - 1)/(m - 1)$ dan $v = (m\ell - 1)/(m - 1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi silang antara $v = mi + 1$ dan $v = i + \ell$ (Rosen, 2019, Bab 11.1, Teorema 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi konsistensi: setiap kali salah satu nilai diketahui, hasil pembagian $i$ dan $\ell$ wajib berupa bilangan bulat tak negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turnamen sistem gugur 1-lawan-1 ($m=2$) dengan 32 tim ($\ell = 32$ daun) memerlukan tepat $i = (32-1)/(2-1) = 31$ pertandingan (simpul internal) dan $v = 63$ simpul. Latihan: turnamen 3-tim-per-laga ($m=3$) dengan 1 pemenang per laga dimulai oleh 27 tim; berapa banyak pertandingan berlangsung? (jawab: $i = (27-1)/(3-1) = 13$ laga).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup turnamen sistem gugur ganda (*double elimination*) yang bukan pohon.</p>
  <h4>Keterkaitan</h4><p>Memberikan rumus siap pakai untuk seluruh pemodelan sistem gugur, pemecahan pesan, dan pembagian tugas.</p>
  <h4>Kesalahan umum</h4><p>Menukar $m$ dan $m-1$ pada penyebut ketika mencari $i$ dari jumlah daun $\ell$.</p>
  </details>

  <details>
  <summary><h3>C. Uji keterwujudan: syarat keterbagian m pada (v − 1) dan (m − 1) pada (ℓ − 1)</h3></summary>

  <p><strong>Catatan:</strong> Menentukan apakah suatu nilai $(m, v)$ atau $(m, \ell)$ dapat direalisasikan sebagai pohon $m$-ari penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu nilai $(m, v)$ atau $(m, \ell)$ dapat direalisasikan sebagai pohon $m$-ari penuh.</p>
  <h4>Poin bahasan</h4><p>Agar $i = (v-1)/m$ bulat, wajib berlaku $v \equiv 1 \pmod m$; Agar $i = (\ell-1)/(m-1)$ bulat, wajib berlaku $\ell \equiv 1 \pmod{m-1}$; Khusus pohon biner penuh ($m=2$), $v$ selalu ganjil sementara $\ell$ boleh berupa bilangan bulat positif apa pun.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kongruensi: $v \equiv 1 \pmod m$ dan $\ell \equiv 1 \pmod{m-1}$ (Epp, 2020, Bab 10.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) cek syarat kongruensi; (2) bila lolos, hitung $i, v, \ell$ dan pastikan semuanya $\ge 0$; (3) bila perlu, konstruksi satu contoh nyata pohonnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: apakah ada pohon 5-ari penuh dengan 18 daun? Cek $18 - 1 = 17$, tidak habis dibagi $5-1 = 4$, sehingga *tidak mungkin ada*. Latihan: tentukan apakah pohon 4-ari penuh dengan 19 daun dapat dibuat! (jawab: ya, karena $(19-1)/(4-1) = 18/3 = 6$ simpul internal dan $v = 25$).</p>
  <h4>Batas Cakupan</h4><p>Uji kongruensi tidak membatasi tinggi pohon; pembatasan tinggi dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aritmetika modular dasar dengan struktur pohon berakar.</p>
  <h4>Kesalahan umum</h4><p>Mengira untuk $m=2$ jumlah daun $\ell$ harus genap (padahal $\ell = i + 1$ boleh genap maupun ganjil).</p>
  </details>

  <details>
  <summary><h3>D. Perubahan (Δv, Δi, Δℓ) saat ekspansi satu daun</h3></summary>

  <p><strong>Catatan:</strong> Memahami dinamika pertumbuhan pohon $m$-ari penuh ketika satu daun dipecah menjadi simpul internal beranak $m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dinamika pertumbuhan pohon $m$-ari penuh ketika satu daun dipecah menjadi simpul internal beranak $m$.</p>
  <h4>Poin bahasan</h4><p>Memecah satu daun menjadi simpul internal dengan $m$ daun baru mengubah: $\Delta i = +1$, $\Delta \ell = m - 1$, dan $\Delta v = +m$; Invariansi $\ell - (m-1)i = 1$ selalu terjaga pada setiap langkah ekspansi; Sifat ini menjadi bukti alternatif paling intuitif bagi seluruh rumus Bab 14B.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi ekspansi daun: $i' = i + 1$, $\ell' = \ell + (m - 1)$, $v' = v + m$ (Knuth, 1997, Bagian 2.3.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari pohon trivial $K_1$ ($i=0, \ell=1, v=1$): setelah $k$ kali ekspansi daun diperoleh $i=k, \ell=1+k(m-1), v=1+km$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mulai dari 1 simpul, lakukan 5 kali ekspansi pada pohon terner ($m=3$): $i=5, \ell=1+5(2)=11, v=1+5(3)=16$. Latihan: sebuah pesan berantai dikirim oleh 1 orang ke 4 orang; setiap penerima boleh meneruskan lagi ke 4 orang lain. Jika telah terjadi 9 kali pengiriman berantai ($i=9$), berapa banyak orang total yang menerima pesan dan berapa yang tidak meneruskan? (jawab: $v = 4(9)+1 = 37$ orang termasuk pengirim awal; $36$ penerima; $\ell = 3(9)+1 = 28$ orang tidak meneruskan).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila satu simpul dibiarkan memiliki kurang dari $m$ anak.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti bukti rekursif bagi identitas pohon ekspresi dan kode prefiks penuh.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\Delta \ell = +m$ dan lupa mengurangi 1 daun lama yang berubah menjadi simpul internal.</p>
  </details>

  <details>
  <summary><h3>E. Pohon m-ari hampir penuh dan pertidaksamaan untuk pohon umum</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan pertidaksamaan yang berlaku ketika sebagian simpul internal memiliki kurang dari $m$ anak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan pertidaksamaan yang berlaku ketika sebagian simpul internal memiliki kurang dari $m$ anak.</p>
  <h4>Poin bahasan</h4><p>Pada pohon $m$-ari umum (tidak wajib penuh), setiap simpul internal memiliki antara 1 hingga $m$ anak; Jumlah total anak memenuhi $i \le v - 1 \le mi$; Akibatnya diperoleh batas $\ell \le (m - 1)i + 1$ dan $i \ge (v - 1)/m$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pohon $m$-ari umum: $i + 1 \le v \le mi + 1$ (West, 2001, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Celah kekurangan anak (*deficit*): $D = (mi + 1) - v$ mengukur tepat berapa banyak posisi anak yang masih kosong pada simpul-simpul internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah pohon terner ($m=3$) memiliki 5 simpul internal dan 13 simpul total; defisit anaknya $D = (3(5)+1) - 13 = 3$ slot anak kosong. Latihan: berapakah jumlah daun maksimum pada pohon biner (tidak wajib penuh) dengan 8 simpul internal? (jawab: $\ell \le (2-1)(8) + 1 = 9$ daun).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau batas global tanpa membedakan distribusi kekurangan antar-level.</p>
  <h4>Keterkaitan</h4><p>Menjaga pembaca agar tidak mengaplikasikan rumus kesamaan secara buta pada pohon umum.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda sama dengan `$=$` pada pohon $m$-ari umum yang jelas memiliki simpul internal beranak 1.</p>
  </details>

  <details>
  <summary><h3>F. Aplikasi pencacahan klasik: sistem gugur dan surat berantai</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan rumus $(v, i, \ell)$ pada tiga pola soal cerita standar tanpa terjebak bahasa naratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus $(v, i, \ell)$ pada tiga pola soal cerita standar tanpa terjebak bahasa naratif.</p>
  <h4>Poin bahasan</h4><p>Pada turnamen sistem gugur 1-lawan-1 ($m=2$) dengan $n$ peserta tanpa *bye* ganda, jumlah pertandingan selalu $n - 1$ (masing-masing laga mengeliminasi tepat 1 peserta); Pada surat berantai dengan aturan 'kirim ke $m$ orang', jumlah orang yang meneruskan berperan sebagai $i$ dan jumlah penerima pasif berperan sebagai $\ell$; Selalu petakan dengan tegas: siapa akar, siapa simpul internal, dan siapa daun.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan masalah cerita $\to$ parameter $(m, v, i, \ell)$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) identifikasi $m$; (2) tentukan apakah akar dihitung dalam total; (3) pilih satu rumus Bab 14B; (4) verifikasi dengan $v = i + \ell$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah lomba catur sistem gugur diikuti 128 peserta; berapa banyak babak dan pertandingan total? (jawab: $128-1 = 127$ pertandingan dalam $\log_2 128 = 7$ babak). Latihan: sebuah kompetisi esports grup-ke-gugur meloloskan 19 tim ke babak gugur 1-lawan-1; berapa pertandingan gugur total hingga lahir 1 juara? (jawab: $19 - 1 = 18$ pertandingan, termasuk *play-in*).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penjadwalan *round-robin* yang merupakan graf lengkap $K_n$.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sekaligus memastikan seluruh rumus $(v,i,\ell)$ tertanam melalui konteks konkret.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah total pertandingan sistem gugur dengan menjumlahkan setengah per babak sambil lupa membulatkan *bye* ganjil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Batas Tinggi dan Jumlah Daun Pohon m-ari</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan batas atas jumlah daun ($\ell \le m^h$) dan batas bawah tinggi ($h \ge \lceil \log_m \ell \rceil$) yang menjadi tulang punggung batas bawah informasi algoritma.</p>

  <details>
  <summary><h3>A. Bukti batas atas daun ℓ ≤ m^h pada pohon m-ari</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan dengan induksi terhadap tinggi $h$ bahwa pohon $m$-ari bertinggi $h$ memuat paling banyak $m^h$ daun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan induksi terhadap tinggi $h$ bahwa pohon $m$-ari bertinggi $h$ memuat paling banyak $m^h$ daun.</p>
  <h4>Poin bahasan</h4><p>Basis $h=0$: pohon hanya terdiri atas akar tunggal $K_1$, sehingga $\ell = 1 = m^0$; Langkah induktif: hapus akar $r$ sehingga terbentuk paling banyak $m$ subpohon $T_1, \dots, T_k$ ($k \le m$), masing-masing bertinggi paling banyak $h - 1$; Menurut hipotesis induksi, tiap subpohon punya $\le m^{h-1}$ daun; totalnya $\ell \le k \cdot m^{h-1} \le m \cdot m^{h-1} = m^h$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\ell \le m^h$ untuk setiap pohon $m$-ari ber-tinggi $h \ge 0$ (Rosen, 2019, Bab 11.1, Teorema 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat kesamaan: $\ell = m^h$ tercapai bila dan hanya bila pohon tersebut merupakan pohon $m$-ari sempurna bertinggi $h$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon terner ($m=3$) bertinggi 4 memiliki paling banyak $3^4 = 81$ daun. Latihan: mungkinkah ada pohon biner bertinggi 5 dengan 35 daun? (jawab: tidak mungkin, karena batas maksimumnya $2^5 = 32 \lt 35$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk pohon $m$-ari *umum* (tidak disyaratkan penuh).</p>
  <h4>Keterkaitan</h4><p>Langsung dibalik menjadi batas bawah tinggi pada Subbab 15B dan batas pohon keputusan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $m^{h+1}$ sebagai batas jumlah *daun* (padahal itu pembilang rumus jumlah *total simpul*).</p>
  </details>

  <details>
  <summary><h3>B. Batas bawah tinggi h ≥ ⌈log_m ℓ⌉ untuk pohon m-ari</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan tinggi minimum yang wajib dimiliki pohon $m$-ari agar mampu menampung $\ell$ daun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tinggi minimum yang wajib dimiliki pohon $m$-ari agar mampu menampung $\ell$ daun.</p>
  <h4>Poin bahasan</h4><p>Dari $\ell \le m^h$, ambil logaritma basis $m$ di kedua ruas: $h \ge \log_m \ell$; Karena tinggi pohon $h$ berupa bilangan bulat, batas diperketat menjadi fungsi atap $h \ge \lceil \log_m \ell \rceil$; Untuk pohon $m$-ari *penuh dan seimbang*, nilai tepat $h = \lceil \log_m \ell \rceil$ selalu tercapai.</p>
  <h4>Definisi &amp; notasi</h4><p>$h \ge \lceil \log_m \ell \rceil$; $\lceil x \rceil$ fungsi *ceiling* (pembulatan ke atas) (Epp, 2020, Bab 10.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tanpa kalkulator: cari bilangan bulat terkecil $h$ sehingga $m^h \ge \ell$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon biner dengan 50 daun wajib memiliki tinggi minimal $h \ge \lceil \log_2 50 \rceil = 6$ (karena $2^5=32 \lt 50 \le 64=2^6$). Latihan: tentukan tinggi minimum pohon terner yang memiliki 100 daun! (jawab: $3^4=81 \lt 100 \le 243=3^5$, sehingga $h \ge 5$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kasus ketika pohon tidak seimbang (tinggi bisa jauh lebih besar).</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus utama untuk menentukan jumlah penimbangan minimum pada masalah koin palsu dan pengurutan (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $\log_m \ell$ ke bawah (*floor*) sehingga pohon kekurangan tempat bagi seluruh $\ell$ daun.</p>
  </details>

  <details>
  <summary><h3>C. Batas total simpul v dalam kaitannya dengan tinggi h</h3></summary>

  <p><strong>Catatan:</strong> Menentukan batas bawah dan batas atas jumlah total simpul $v$ pada pohon $m$-ari ber-tinggi $h$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas bawah dan batas atas jumlah total simpul $v$ pada pohon $m$-ari ber-tinggi $h$.</p>
  <h4>Poin bahasan</h4><p>Batas atas total simpul dicapai oleh pohon $m$-ari sempurna: $v \le \frac{m^{h+1}-1}{m-1}$; Batas bawah untuk pohon $m$-ari *umum*: $v \ge h + 1$ (dicapai oleh lintasan); Batas bawah untuk pohon $m$-ari *penuh*: $v \ge mh + 1$ (satu cabang panjang diperluas di tiap level).</p>
  <h4>Definisi &amp; notasi</h4><p>$mh + 1 \le v \le \frac{m^{h+1} - 1}{m - 1}$ untuk pohon $m$-ari penuh bertinggi $h$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Membalik batas atas memberi batas bawah tinggi dari $v$: $h \ge \lceil \log_m ((m-1)v + 1) \rceil - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon biner penuh bertinggi $h=3$ memiliki minimal $2(3)+1 = 7$ simpul dan maksimal $2^4-1 = 15$ simpul. Latihan: tentukan batas bawah dan batas atas jumlah simpul pada pohon terner penuh bertinggi 3! (jawab: minimal $3(3)+1=10$ dan maksimal $(3^4-1)/2 = 40$ simpul).</p>
  <h4>Batas Cakupan</h4><p>Untuk pohon biner lengkap (tidak wajib penuh), tinggi ditentukan tepat oleh $h = \lfloor \log_2 v \rfloor$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hubungan $(v, i, \ell)$ dari Bab 14 dengan parameter keempat yaitu tinggi $h$.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa pohon $m$-ari penuh bertinggi $h$ memiliki minimal $mh + 1$ simpul, bukan $h + 1$.</p>
  </details>

  <details>
  <summary><h3>D. Ketidaksamaan Kraft–McMillan pada pohon biner dan m-ari</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan ketidaksamaan Kraft sebagai versi berbobot kedalaman dari batas $\ell \le m^h$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan ketidaksamaan Kraft sebagai versi berbobot kedalaman dari batas $\ell \le m^h$.</p>
  <h4>Poin bahasan</h4><p>Setiap daun pada kedalaman $d_k$ 'mengambil jatah' sebesar $m^{-d_k}$ dari kapasitas pohon sempurna bertinggi $h$; Akibatnya jumlah seluruh bobot daun memenuhi $\sum_{k=1}^{\ell} m^{-d_k} \le 1$; Kesamaan $= 1$ tercapai tepat bila pohon tersebut merupakan pohon $m$-ari penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{k=1}^{\ell} m^{-d_k} \le 1$, dengan $d_k = \text{depth}(w_k)$ (Knuth, 1997, Bagian 2.3.4.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catatan khusus: jika semua daun berada pada kedalaman seragam $d_k = h$, ketidaksamaan Kraft tereduksi langsung menjadi $\ell m^{-h} \le 1 \iff \ell \le m^h$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pohon biner, dapatkah ada 3 daun berkedalaman $(1, 2, 2)$? Cek $2^{-1} + 2^{-2} + 2^{-2} = 0{,}5 + 0{,}25 + 0{,}25 = 1$ (ya, dan pohonnya penuh!). Latihan: apakah mungkin ada pohon biner dengan 4 daun berkedalaman $(1, 2, 2, 3)$? (jawab: tidak, karena $0{,}5 + 0{,}25 + 0{,}25 + 0{,}125 = 1{,}125 > 1$).</p>
  <h4>Batas Cakupan</h4><p>Konsep entropi Shannon dan optimasi kode Huffman penuh berada di cabang Teori Informasi / Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar struktural bagi bahasan kode prefiks biner pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\sum m^{-d_k} \le 1$ menjamin keberadaan pohon *penuh*, padahal hanya menjamin keberadaan pohon *umum*.</p>
  </details>

  <details>
  <summary><h3>E. Latihan diagnostik kelayakan kombinasi (m, h, v, i, ℓ)</h3></summary>

  <p><strong>Catatan:</strong> Melatih pengecekan konsistensi seluruh lima parameter sekaligus agar mustahil tertipu soal jebakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengecekan konsistensi seluruh lima parameter sekaligus agar mustahil tertipu soal jebakan.</p>
  <h4>Poin bahasan</h4><p>Periksa syarat kongruensi (Bab 14C) untuk memastikan nilai $v, i, \ell$ kompatibel satu sama lain; Periksa batas tinggi daun $h \ge \lceil \log_m \ell \rceil$ dan batas tinggi simpul penuh $mh+1 \le v \le (m^{h+1}-1)/(m-1)$; Jika satu saja syarat dilanggar, konfigurasi pohon tersebut mustahil ada.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem uji terpadu 4 syarat untuk parameter $(m, h, v, i, \ell)$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur cepat: (1) uji $v = mi + 1$; (2) uji $v = i + \ell$; (3) uji $\ell \le m^h$; (4) uji $mh + 1 \le v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah soal menyebut pohon biner penuh memiliki $h=3, v=15, \ell=8, i=7$. Semua uji lulus ($15=2(7)+1, 8 \le 8, 7 \le 15$). Sebaliknya, $(m=2, h=3, v=5, i=2, \ell=3)$ gagal uji $v \ge 2(3)+1 = 7$ karena $5 \lt 7$ (tinggi maksimalnya 2, bukan 3). Latihan: uji kelayakan pohon terner penuh dengan $h=2, v=10, i=3, \ell=7$! (jawab: valid — $10=3(3)+1$, $7 \le 9$, dan $3(2)+1=7 \le 10 \le 13$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas enumerasi berapa banyak pohon berbeda untuk kombinasi yang lolos.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pohon $m$-ari umum dan masuk ke fokus khusus pohon biner di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek $v = mi + 1$ dan melupakan batas tinggi $v \ge mh + 1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pohon Biner: Jenis, Kesetimbangan, dan Sifat Rekursif</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada pohon biner ($m=2$) dengan membedakan secara tegas antara anak kiri dan anak kanan, definisi rekursifnya, serta varian kesetimbangannya.</p>

  <details>
  <summary><h3>A. Definisi formal pohon biner (membedakan kiri dan kanan)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan pohon biner secara rekursif sebagai struktur berurutan di mana posisi anak kiri dan kanan selalu dibedakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan pohon biner secara rekursif sebagai struktur berurutan di mana posisi anak kiri dan kanan selalu dibedakan.</p>
  <h4>Poin bahasan</h4><p>Pohon biner boleh berupa pohon kosong ($\emptyset$), atau terdiri atas satu akar beserta dua subpohon biner saling lepas: subpohon kiri $T_L$ dan subpohon kanan $T_R$; Berbeda dari pohon 2-ari berurutan biasa, pada pohon biner sebuah simpul beranak satu dibedakan menjadi 'hanya punya anak kiri' versus 'hanya punya anak kanan'; Akibatnya terdapat tepat 2 pohon biner berbeda dengan 2 simpul, bukan 1.</p>
  <h4>Definisi &amp; notasi</h4><p>$T = (r, T_L, T_R)$ dengan $T_L, T_R$ pohon biner (mungkin kosong) (Knuth, 1997, Bagian 2.3.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan $v=2$: sebagai pohon tak berakar ada 1; sebagai pohon berakar ada 1; sebagai pohon biner ada **2** (anak kiri saja vs anak kanan saja).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $v=3$, terdapat tepat 5 pohon biner berbeda (4 pohon miring tinggi 2 dan 1 pohon seimbang tinggi 1). Latihan: mengapa dua pohon biner berakar $r$ yang masing-masing hanya memiliki 1 anak (kiri pada $T_1$, kanan pada $T_2$) dianggap berbeda? (jawab: karena definisi rekursif pohon biner membedakan slot $(T_L, \emptyset)$ dari $(\emptyset, T_R)$).</p>
  <h4>Batas Cakupan</h4><p>Struktur BST (*Binary Search Tree*) sebagai algoritma pencarian dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Definisi ini langsung menjadi dasar penurunan rekurensi bilangan Catalan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pohon 2-ari biasa (di mana anak tunggal tidak diberi arah) dengan pohon biner formal.</p>
  </details>

  <details>
  <summary><h3>B. Induksi struktural pada pohon biner</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan induksi struktural sesuai definisi rekursif $T = (r, T_L, T_R)$ untuk membuktikan sifat pohon biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan induksi struktural sesuai definisi rekursif $T = (r, T_L, T_R)$ untuk membuktikan sifat pohon biner.</p>
  <h4>Poin bahasan</h4><p>Basis: buktikan klaim untuk pohon kosong (atau pohon satu simpul $K_1$); Langkah induktif: asumsikan klaim benar untuk $T_L$ dan $T_R$, lalu buktikan benar untuk $T = (r, T_L, T_R)$; Induksi struktural jauh lebih ringkas dan alami daripada induksi atas tinggi atau jumlah simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Hipotesis struktural: $P(T_L) \land P(T_R) \implies P((r, T_L, T_R))$ (Epp, 2020, Bab 5.9 & 10.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh templat bukti: $n(T) = 1 + n(T_L) + n(T_R)$; $h(T) = 1 + \max(h(T_L), h(T_R))$ dengan konvensi $h(\emptyset) = -1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuktikan $n_0 = n_2 + 1$ (banyak daun $=$ banyak simpul beranak 2 ditambah 1) dengan induksi struktural langsung selesai melalui penjumlahan $(n_2(T_L)+1) + (n_2(T_R)+1) = (n_2(T_L)+n_2(T_R)+1)+1$ saat keduanya tak kosong. Latihan: berapa banyak simpul beranak 2 pada pohon biner (tidak wajib penuh) yang memiliki 7 daun? (jawab: $n_2 = 7 - 1 = 6$ simpul).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas induksi transfinit untuk pohon tak berhingga.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknik induksi struktural dari cabang Logika/Diskrit langsung ke pohon biner.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kasus ketika salah satu subpohon ($T_L$ atau $T_R$) kosong dalam langkah induktif.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan n0, n1, dan n2 pada sembarang pohon biner</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan identitas klasik $n_0 = n_2 + 1$ yang berlaku pada *semua* pohon biner tak kosong, termasuk yang tidak penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan identitas klasik $n_0 = n_2 + 1$ yang berlaku pada *semua* pohon biner tak kosong, termasuk yang tidak penuh.</p>
  <h4>Poin bahasan</h4><p>Bagi seluruh simpul pohon biner menjadi tiga kelas saling lepas: $n_0$ (daun, 0 anak), $n_1$ (1 anak), dan $n_2$ (2 anak); Total simpul: $v = n_0 + n_1 + n_2$; total sisi/anak: $e = v - 1 = n_1 + 2n_2$; Mengeliminasi $n_1$ dari kedua persamaan langsung memberi $n_0 = n_2 + 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$n_k = |\{u \in V(T) : |\text{children}(u)| = k\}|$ untuk $k \in \{0, 1, 2\}$ (Knuth, 1997, Bagian 2.3.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catatan penting: banyaknya simpul beranak satu ($n_1$) tidak pernah memengaruhi selisih antara daun ($n_0$) dan simpul bercabang dua ($n_2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon biner memiliki 4 simpul beranak 1 dan 5 simpul beranak 2; maka pasti memiliki $n_0 = 5 + 1 = 6$ daun dan total $v = 6+4+5 = 15$ simpul. Latihan: sebuah pohon biner memiliki 9 daun dan 14 simpul total; berapa banyak simpul beranak 1 di dalamnya? (jawab: $n_2 = 9-1 = 8$, maka $n_1 = 14 - 9 - 8 = -3$ — pohon tersebut *mustahil ada*!).</p>
  <h4>Batas Cakupan</h4><p>Untuk pohon biner penuh, $n_1 = 0$ sehingga kembali ke $n_0 = n_2 + 1 \iff \ell = i + 1$.</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus Bab 14 untuk mencakup sembarang pohon biner tak penuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira identitas $n_0 = n_2 + 1$ hanya berlaku untuk pohon biner penuh.</p>
  </details>

  <details>
  <summary><h3>D. Pohon biner penuh, lengkap, sempurna, dan seimbang tinggi</h3></summary>

  <p><strong>Catatan:</strong> Merangkum keempat jenis utama pohon biner beserta sifat batas tinggi dan contoh visualnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum keempat jenis utama pohon biner beserta sifat batas tinggi dan contoh visualnya.</p>
  <h4>Poin bahasan</h4><p>Pohon biner **penuh**: setiap simpul punya 0 atau 2 anak ($n_1 = 0$); Pohon biner **lengkap**: seluruh level atas terisi penuh, level bawah terisi dari kiri ke kanan; Pohon biner **sempurna**: penuh dan semua daun berada tepat di level $h$ ($v = 2^{h+1}-1$); Pohon biner **seimbang tinggi (AVL)**: di setiap simpul, selisih tinggi subpohon kiri dan kanan paling banyak 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keseimbangan $bf(u) = h(T_L(u)) - h(T_R(u)) \in \{-1, 0, +1\}$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji seimbang tinggi: konvensi $h(\emptyset) = -1$ dan $h(\text{daun}) = 0$; pastikan $|h(T_L) - h(T_R)| \le 1$ berlaku rekursif di setiap simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon biner minimal yang seimbang tinggi dengan $h=2$ memiliki $v = 1 + 1 + 2 = 4$ simpul (bilangan Fibonacci: $N(h) = 1 + N(h-1) + N(h-2)$). Latihan: berapa banyak simpul minimal pada pohon biner seimbang tinggi (AVL) bertinggi $h=3$? (jawab: $N(3) = 1 + N(2) + N(1) = 1 + 4 + 2 = 7$ simpul).</p>
  <h4>Batas Cakupan</h4><p>Operasi rotasi penyeimbangan AVL/Red-Black sepenuhnya berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi penegas standar terminologi yang konsisten sebelum membahas pencacahan Catalan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kondisi $|h(T_L) - h(T_R)| \le 1$ pada simpul-simpul dalam di bawah akar.</p>
  </details>

  <details>
  <summary><h3>E. Pohon biner diperluas (*extended binary tree*) dan slot eksternal</h3></summary>

  <p><strong>Catatan:</strong> Mengenal konstruksi pohon biner diperluas dengan mengganti seluruh anak kosong ($\emptyset$) menjadi simpul eksternal berbentuk kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal konstruksi pohon biner diperluas dengan mengganti seluruh anak kosong ($\emptyset$) menjadi simpul eksternal berbentuk kotak.</p>
  <h4>Poin bahasan</h4><p>Setiap simpul pohon biner biasa berorde $n$ memiliki tepat $n + 1$ penunjuk anak kosong (*null pointers*); Mengisi setiap anak kosong dengan simpul eksternal (daun baru) selalu menghasilkan pohon biner *penuh* dengan $n$ simpul internal dan $n + 1$ daun eksternal; Sifat ini menjelaskan langsung mengapa array representasi pointer pohon biner membutuhkan ruang untuk $n+1$ tautan `NULL`.</p>
  <h4>Definisi &amp; notasi</h4><p>Total slot anak $= 2n$; slot terpakai $= n - 1$; slot kosong $= 2n - (n-1) = n + 1$ (Knuth, 1997, Bagian 2.3.4.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus tautan kosong: setiap pohon biner tak kosong dengan $n$ simpul tepat memiliki $n + 1$ penunjuk kosong (`null links`).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon biner dengan 1 simpul punya 2 penunjuk kosong; dengan 5 simpul punya tepat 6 penunjuk kosong. Latihan: sebuah pohon $m$-ari umum dengan $n$ simpul memiliki berapa total penunjuk anak kosong? (jawab: $mn - (n - 1) = (m-1)n + 1$ penunjuk kosong).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penerapan *threaded binary tree* untuk meniadakan pointer kosong.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 11D ($E = I + 2n$) dengan pohon keputusan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menghitung penunjuk kosong hanya dari daun (lupa simpul beranak satu yang juga punya 1 penunjuk kosong).</p>
  </details>

  <details>
  <summary><h3>F. Batas ukuran subpohon dan pengantar representasi larik</h3></summary>

  <p><strong>Catatan:</strong> Menghitung hubungan indeks induk dan anak pada pohon biner lengkap saat dipetakan ke larik satu dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan indeks induk dan anak pada pohon biner lengkap saat dipetakan ke larik satu dimensi.</p>
  <h4>Poin bahasan</h4><p>Pohon biner lengkap $n$ simpul dipetakan tanpa celah ke indeks $1, 2, \dots, n$ (berbasis-1); Simpul berindeks $j$ memiliki anak kiri di $2j$, anak kanan di $2j + 1$, dan induk di $\lfloor j/2 \rfloor$; Pemetaan ini sangat boros jika digunakan pada pohon biner miring (butuh $2^n - 1$ slot memori).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks berbasis-1: $\text{left}(j)=2j$, $\text{right}(j)=2j+1$, $\text{parent}(j)=\lfloor j/2 \rfloor$ (Rosen, 2019, Bab 11.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek daun: pada pohon biner lengkap berbasis-1 dengan $n$ simpul, simpul-simpul internal berada di indeks $1, \dots, \lfloor n/2 \rfloor$ dan daun di $\lfloor n/2 \rfloor + 1, \dots, n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pohon biner lengkap 12 simpul (indeks 1–12), simpul 5 memiliki induk 2, anak kiri 10, dan anak kanan 11; simpul 6 hanya memiliki anak kiri 12. Latihan: pada pohon biner lengkap 15 simpul, siapa induk dari simpul ke-13 dan apa posisinya (kiri/kanan)? (jawab: induk $\lfloor 13/2 \rfloor = 6$, dan karena $2(6)+1 = 13$, simpul ke-13 adalah anak kanan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kode implementasi array heap atau priority queue.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan efisiensi struktur pohon biner lengkap dibanding pohon biner tak beraturan.</p>
  <h4>Kesalahan umum</h4><p>Tertukar rumus anak kiri/kanan antara indeks berbasis-0 ($2j+1, 2j+2$) dan indeks berbasis-1 ($2j, 2j+1$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Bilangan Catalan dan Pencacahan Pohon Biner</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara rekursif dan tertutup bahwa banyaknya pohon biner berbeda dengan $n$ simpul tepat sama dengan bilangan Catalan ke-$n$, serta hubungannya dengan pohon penuh dan kurung sah.</p>

  <details>
  <summary><h3>A. Penurunan rekurensi Catalan untuk pohon biner berorde n</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan relasi rekurensi konvolusi $C_n = \sum_{k=0}^{n-1} C_k C_{n-1-k}$ langsung dari definisi rekursif pohon biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan relasi rekurensi konvolusi $C_n = \sum_{k=0}^{n-1} C_k C_{n-1-k}$ langsung dari definisi rekursif pohon biner.</p>
  <h4>Poin bahasan</h4><p>Tetapkan $C_n$ sebagai banyaknya pohon biner berbeda dengan $n$ simpul ($C_0 = 1$ untuk pohon kosong); Satu simpul dipakai sebagai akar; sisa $n - 1$ simpul dibagi antara subpohon kiri ($k$ simpul) dan subpohon kanan ($n - 1 - k$ simpul); Dengan aturan perkalian dan penjumlahan untuk semua $k = 0, \dots, n-1$, diperoleh $C_n = \sum_{k=0}^{n-1} C_k C_{n-1-k}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_0 = 1$, $C_n = \sum_{k=0}^{n-1} C_k C_{n-1-k}$ untuk $n \ge 1$ (Knuth, 1997, Bagian 2.3.4.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai awal: $C_0=1, C_1=1, C_2=2, C_3=5, C_4=14, C_5=42, C_6=132$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung $C_3 = C_0 C_2 + C_1 C_1 + C_2 C_0 = (1)(2) + (1)(1) + (2)(1) = 5$ pohon biner. Latihan: gunakan rekurensi Catalan untuk menghitung $C_4$ dari nilai $C_0..C_3$! (jawab: $C_4 = 1(5) + 1(2) + 2(1) + 5(1) = 14$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup derivasi penuh fungsi pembangkit kuadratik (milik cabang Kombinatorika).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung definisi rekursif Bab 16A dengan barisan rekursif terkenal dalam matematika diskrit.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $C_0 = 0$ sehingga seluruh perkalian dalam rekurensi menjadi nol.</p>
  </details>

  <details>
  <summary><h3>B. Rumus tertutup bilangan Catalan dan verifikasi langsung</h3></summary>

  <p><strong>Catatan:</strong> Mengenal dan memakai rumus binomial tertutup $C_n = \frac{1}{n+1}\binom{2n}{n}$ untuk menghitung cepat tanpa iterasi rekursif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal dan memakai rumus binomial tertutup $C_n = \frac{1}{n+1}\binom{2n}{n}$ untuk menghitung cepat tanpa iterasi rekursif.</p>
  <h4>Poin bahasan</h4><p>Rumus tertutup: $C_n = \frac{1}{n+1}\binom{2n}{n} = \binom{2n}{n} - \binom{2n}{n+1}$; Bukti kombinatorik klasik menggunakan prinsip refleksi pada lintasan kisi (*Dyck paths*); Pertumbuhan asimtotik Stirling: $C_n \sim \frac{4^n}{n^{3/2}\sqrt{\pi}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_n = \frac{1}{n+1}\binom{2n}{n}$ untuk $n \ge 0$ (West, 2001, Bab 2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung cepat: (1) hitung $\binom{2n}{n}$; (2) bagi hasilnya dengan $n+1$ (selalu habis terbagi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $n=5$, $\binom{10}{5} = 252$, maka $C_5 = 252 / 6 = 42$ pohon biner. Latihan: hitung banyak pohon biner berbeda dengan 6 simpul menggunakan rumus tertutup! (jawab: $\binom{12}{6} = 924$, maka $C_6 = 924 / 7 = 132$).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian asimtotik Stirling lengkap berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kombinatorika koefisien binomial dengan enumerasi pohon.</p>
  <h4>Kesalahan umum</h4><p>Membagi $\binom{2n}{n}$ dengan $n$ alih-alih $n+1$.</p>
  </details>

  <details>
  <summary><h3>C. Korespondensi dengan pohon biner penuh dan pohon berurutan</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan cacah Catalan pohon biner dengan pohon biner penuh ($2n+1$ simpul) dan pohon berurutan ($n+1$ simpul).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan cacah Catalan pohon biner dengan pohon biner penuh ($2n+1$ simpul) dan pohon berurutan ($n+1$ simpul).</p>
  <h4>Poin bahasan</h4><p>Menurut Bab 16E, setiap pohon biner berorde $n$ berkorespondensi 1-ke-1 dengan pohon biner *penuh* yang punya $n$ simpul internal (dan $n+1$ daun, total $2n+1$ simpul); Menurut bijeksi Knuth LCRS (Bab 12D), pohon biner berorde $n$ berkorespondensi 1-ke-1 dengan pohon berurutan berorde $n + 1$; Ketiga objek ini seluruhnya berjumlah tepat $C_n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga himpunan ber-kardinalitas $C_n$: pohon biner ($n$ simpul), pohon biner penuh ($n$ internal), pohon berurutan ($n+1$ simpul) (Knuth, 1997, Bagian 2.3.4.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta indeks: selalu periksa apakah soal menyebut 'simpul internal' ($n$) atau 'total simpul' ($2n+1$ untuk penuh, $n+1$ untuk berurutan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berapa banyak pohon biner penuh berbeda dengan 9 simpul total? Karena $2n+1 = 9 \implies n = 4$ simpul internal, jawabannya $C_4 = 14$. Latihan: berapa banyak pohon berurutan berbeda dengan 5 simpul? (jawab: $n+1 = 5 \implies n = 4$, jadi $C_4 = 14$ pohon).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung pohon biner *berlabel* (yang berjumlah $n! \cdot C_n$).</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep Bab 12D, Bab 16E, dan Bab 17A dalam satu teorema bijeksi rapi.</p>
  <h4>Kesalahan umum</h4><p>Mengira banyak pohon biner penuh dengan $v$ simpul total adalah $C_v$ (padahal $C_{(v-1)/2}$).</p>
  </details>

  <details>
  <summary><h3>D. Hubungan dengan pasangan kurung seimbang dan urutan perkalian</h3></summary>

  <p><strong>Catatan:</strong> Memetakan pohon biner ke string tanda kurung sah dan cara pengelompokan tanda kurung perkalian tak asosiatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan pohon biner ke string tanda kurung sah dan cara pengelompokan tanda kurung perkalian tak asosiatif.</p>
  <h4>Poin bahasan</h4><p>String $n$ pasang tanda kurung sah (*balanced parentheses*) dibentuk dengan aturan: `'(' + kode(T_L) + ')' + kode(T_R)`; Cara meletakkan tanda kurung penuh pada perkalian $n+1$ faktor $a_1 a_2 \dots a_{n+1}$ tepat koresponden dengan pohon biner penuh ber-$n$ simpul internal ($n$ operator); Total seluruh cara pengelompokan tersebut adalah $C_n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bijeksi `T -> '(' + f(T_L) + ')' + f(T_R)` dengan `f(∅) = ''` (Rosen, 2019, Bab 8.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi Dyck path: pada setiap prefiks string kurung, jumlah `'('` selalu $\ge$ jumlah `')'`, dan di akhir keduanya sama-sama $n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 4 faktor $abcd$ ($n=3$ operator), terdapat tepat $C_3 = 5$ pengelompokan penuh: `((ab)c)d`, `(a(bc))d`, `(ab)(cd)`, `a((bc)d)`, `a(b(cd))`. Latihan: berapa banyak cara berbeda mengalikan 5 matriks $M_1 M_2 M_3 M_4 M_5$ dengan tanda kurung penuh? (jawab: $n=4$ perkalian $\implies C_4 = 14$ cara).</p>
  <h4>Batas Cakupan</h4><p>Optimasi urutan perkalian matriks (*matrix chain multiplication*) via DP berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan langsung ke struktur pohon ekspresi aritmetika pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menukar $n$ banyak faktor dengan $n$ banyak operator pada soal pengelompokan kurung.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan pertumbuhan: pohon tak berlabel vs berlabel vs biner</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan laju pertumbuhan $t_n$ (tak berlabel), $n^{n-2}$ (berlabel), $C_n$ (biner tak berlabel), dan $n! C_n$ (biner berlabel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju pertumbuhan $t_n$ (tak berlabel), $n^{n-2}$ (berlabel), $C_n$ (biner tak berlabel), dan $n! C_n$ (biner berlabel).</p>
  <h4>Poin bahasan</h4><p>Pohon tak berlabel $t_n$ tumbuh paling lambat (sekitar $0{,}5349 \cdot 2{,}9557^n n^{-5/2}$); Pohon biner tak berlabel $C_n$ tumbuh eksponensial moderat ($\sim 4^n / (n^{3/2}\sqrt{\pi})$); Pohon berlabel $n^{n-2}$ dan biner berlabel $n! C_n$ tumbuh super-eksponensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel perbandingan $n=1..5$: $t_n = (1,1,1,2,3)$, $C_n = (1,2,5,14,42)$, $n^{n-2} = (1,1,3,16,125)$ (West, 2001, Bab 2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan perbandingan: penambahan struktur (urutan kiri/kanan atau pelabelan unik) selalu melipatgandakan cacah struktur yang berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $n=4$, hanya ada 2 pohon tak berlabel, tetapi ada 14 pohon biner tak berlabel, 16 pohon berlabel, dan $4! \times 14 = 336$ pohon biner berlabel. Latihan: hitung rasio banyak pohon biner berlabel dibanding pohon tak berakar berlabel untuk $n=3$! (jawab: $3! \times 5 = 30$ berbanding $3^1 = 3$, rasio $10:1$).</p>
  <h4>Batas Cakupan</h4><p>Konstanta Otter untuk asimtotik $t_n$ hanya dicantumkan sebagai wawasan tanpa pembuktian analitik.</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan seluruh bahasan enumerasi pohon di Buku 24 sebelum aplikasi representasi Bab 18–19.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan rumus $C_n$, $t_n$, dan $n^{n-2}$ saat membaca pertanyaan cacah pohon.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Pohon Ekspresi dan Representasi Aritmetika</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan pohon biner penuh dalam peran konkretnya untuk merepresentasikan ekspresi aritmetika dan logika tanpa ambiguitas prioritas operator.</p>

  <details>
  <summary><h3>A. Anatomi pohon ekspresi: daun sebagai operan, internal sebagai operator</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan ekspresi aritmetika biner sebagai pohon biner penuh dengan aturan hirarki prioritas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan ekspresi aritmetika biner sebagai pohon biner penuh dengan aturan hirarki prioritas.</p>
  <h4>Poin bahasan</h4><p>Setiap simpul internal berisi satu operator biner (mis. $+, -, \times, /, \wedge$); Setiap daun berisi satu operan (konstanta bilangan atau variabel); Subpohon kiri dan kanan dari simpul operator menjadi argumen pertama dan kedua — urutan tidak boleh tertukar untuk operator non-komutatif ($-, /$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon ekspresi $E$: akar = operator evaluasi *terakhir*, daun = operan atomik (Rosen, 2019, Bab 11.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip konstruksi: (1) identifikasi operator berprioritas paling rendah yang berada di luar kurung terdalam sebagai akar; (2) pisahkan ekspresi di kiri dan kanan operator; (3) ulangi rekursif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada `(x + y) * (z - 2)`, operator `*` menjadi akar karena dievaluasi paling akhir; subpohon kiri `+` (`x, y`) dan subpohon kanan `-` (`z, 2`). Latihan: operator mana yang menjadi akar pohon ekspresi untuk `3 + 4 * 5^2`? (jawab: `+`, karena penjumlahan berprioritas paling rendah).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau struktur pohon biner ekspresi; algoritma penelusuran penuh (prefix/infix/postfix) menjadi milik Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh nyata paling jelas mengapa perbedaan anak kiri vs kanan pada pohon biner (Bab 16A) krusial.</p>
  <h4>Kesalahan umum</h4><p>Menjadikan operator berprioritas *tertinggi* (seperti `^` atau `*`) sebagai akar pohon ekspresi.</p>
  </details>

  <details>
  <summary><h3>B. Menghilangkan ambiguitas presedensi dan tanda kurung</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa pohon ekspresi secara tunggal mengkodekan urutan evaluasi tanpa memerlukan tanda kurung tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa pohon ekspresi secara tunggal mengkodekan urutan evaluasi tanpa memerlukan tanda kurung tambahan.</p>
  <h4>Poin bahasan</h4><p>Ekspresi infiks `a - b - c` ambigu tanpa aturan asosiatif, tetapi kedua pohon binernya jelas berbeda: `((a-b)-c)` vs `(a-(b-c))`; Asosiativitas kiri mendorong pohon tumbuh condong ke kiri; asosiativitas kanan (seperti pangkat `^`) condong ke kanan; Jumlah operator biner pada pohon ekspresi selalu tepat sama dengan $i = \ell - 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $k$ operan dan $k-1$ operator biner, banyak pohon ekspresi berbeda (dengan urutan operan tetap) $= C_{k-1}$ (Knuth, 1997, Bagian 2.3.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji evaluasi: ganti tiap simpul internal dari bawah ke atas (daun ke akar) dengan hasil operasi anak kiri dan anak kanannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk `2 - 3 - 4`, asosiatif kiri memberi `(2-3)-4 = -5`, sedangkan asosiatif kanan memberi `2-(3-4) = 3`. Latihan: jika sebuah ekspresi aritmetika biner hanya menggunakan 6 konstanta bilangan, berapa banyak operator biner yang ada di pohon ekspresinya? (jawab: $i = 6 - 1 = 5$ operator).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain *parser* kompilator (LL/LR parsing) di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung bilangan Catalan Bab 17D ke ambiguitas struktur sintaksis.</p>
  <h4>Kesalahan umum</h4><p>Menukar anak kiri dan kanan pada operator `-` atau `/` dengan asumsi pohon tetap bernilai sama.</p>
  </details>

  <details>
  <summary><h3>C. Operator uner dan ekspresi logika proposisional</h3></summary>

  <p><strong>Catatan:</strong> Memperluas struktur pohon ekspresi untuk memuat operator uner (seperti negasi `¬` atau minus uner) serta perangkai logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas struktur pohon ekspresi untuk memuat operator uner (seperti negasi `¬` atau minus uner) serta perangkai logika.</p>
  <h4>Poin bahasan</h4><p>Operator uner memiliki tepat 1 anak (sehingga pohon tidak lagi biner penuh, melainkan pohon biner umum); Ekspresi logika proposisional memakai daun variabel ($p, q, r$) dan operator ($\land, \lor, \to, \leftrightarrow, \neg$); Struktur pohon ini mencerminkan langsung pembentukan rumus terdefinisi baik (*well-formed formula*) dalam logika.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator uner $\neg$: derajat keluar 1; operator biner $\land, \lor, \to$: derajat keluar 2 (Epp, 2020, Bab 5.9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi logika: tetapkan nilai kebenaran pada daun, lalu naikkan ke simpul internal sesuai tabel kebenaran masing-masing operator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada `¬(p ∧ q) ∨ r`, akar adalah `∨`, anak kiri `¬` (beranak tunggal `∧`), dan anak kanan `r`. Latihan: jika $p=\text{T}, q=\text{F}, r=\text{F}$, berapakah nilai kebenaran akar ekspresi `¬(p ∧ q) ∨ r`? (jawab: `p ∧ q = F`, `¬F = T`, `T ∨ F = T`).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyederhanaan gerbang logika atau bentuk normal CNF/DNF.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan materi pohon biner dengan cabang Logika Matematika.</p>
  <h4>Kesalahan umum</h4><p>Memaksa operator uner `¬` memakai dua anak semu sehingga salah menghitung banyak operan.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi nilai ekspresi dari pohon secara bawah-ke-atas</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi nilai numerik pohon ekspresi secara sistematis dari daun menuju akar tanpa kesalahan urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi nilai numerik pohon ekspresi secara sistematis dari daun menuju akar tanpa kesalahan urutan.</p>
  <h4>Poin bahasan</h4><p>Simpan nilai setiap daun pada simpul daunnya; Suatu simpul internal baru dapat dihitung setelah nilai seluruh anaknya tersedia; Proses ini identik secara struktural dengan evaluasi rekursif pasca-anak.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{eval}(u) = \text{op}(u)(\text{eval}(T_L), \text{eval}(T_R))$ untuk simpul internal biner (Rosen, 2019, Bab 11.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan tangan aman: (1) tandai level terdalam; (2) evaluasi semua simpul di level terdalam ke atas; (3) ulangi hingga nilai akar diperoleh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon `+( *(3, 4), -(10, 2) )` menghasilkan `*(3,4)=12`, `-(10,2)=8`, lalu `+(12,8)=20`. Latihan: hitung nilai pohon ekspresi `/( +(8, 4), -(7, 3) )`! (jawab: `(8+4)/(7-3) = 12/4 = 3`).</p>
  <h4>Batas Cakupan</h4><p>Algoritma penelusuran pascaorder berbasis tumpukan (*stack*) menjadi pokok bahasan Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kegunaan praktis definisi rekursif pohon biner (Bab 16A) dalam komputasi.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi simpul akar sebelum menyelesaikan kedua subpohon anaknya.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan struktur notasi prefiks, infiks, dan postfiks</h3></summary>

  <p><strong>Catatan:</strong> Mengenal bentuk ringkas notasi Polandia (prefiks), infiks, dan Polandia terbalik (postfiks) sebagai proyeksi satu baris dari pohon ekspresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal bentuk ringkas notasi Polandia (prefiks), infiks, dan Polandia terbalik (postfiks) sebagai proyeksi satu baris dari pohon ekspresi.</p>
  <h4>Poin bahasan</h4><p>Notasi infiks menempatkan operator di tengah (butuh tanda kurung untuk menghilangkan ambiguitas); Notasi prefiks (Polandia) menempatkan operator *sebelum* kedua argumennya (bebas tanda kurung); Notasi postfiks (Polandia terbalik/RPN) menempatkan operator *sesudah* kedua argumennya (bebas tanda kurung).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga proyeksi `(a + b)`: prefiks `+ a b`, infiks `(a + b)`, postfiks `a b +` (Rosen, 2019, Bab 11.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan cepat: pada prefiks/postfiks, struktur pohon biner penuh dapat direkonstruksi tunggal tanpa satu pun tanda kurung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pohon `*(+(2,3), 4)` ditulis prefiks `* + 2 3 4` dan postfiks `2 3 + 4 *`. Latihan: tuliskan notasi prefiks dan postfiks untuk `(x - y) / z`! (jawab: prefiks `/ - x y z`, postfiks `x y - z /`).</p>
  <h4>Batas Cakupan</h4><p>Algoritma traversal formal (*preorder, inorder, postorder*) dan konversi berbasis tumpukan diserahkan penuh ke Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi pratinjau langsung menuju Buku 25 (*Pohon Perentang dan Penelusuran Pohon*).</p>
  <h4>Kesalahan umum</h4><p>Mengira notasi prefiks/postfiks masih membutuhkan tanda kurung untuk menentukan prioritas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Pohon Keputusan, Kode Prefiks, dan Sintesis ke Buku 25</h2></summary>

<p><strong>Catatan:</strong> Bab penutup memperlihatkan penerapan pohon biner dan $m$-ari pada pohon keputusan (termasuk teka-teki koin palsu dan batas bawah pengurutan), kode prefiks biner, serta merangkum batas serah terima ke Buku 25.</p>

  <details>
  <summary><h3>A. Pohon keputusan (*decision trees*) dan kedalaman kasus terburuk</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan rangkaian pertanyaan atau perbandingan berurutan sebagai pohon keputusan berakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan rangkaian pertanyaan atau perbandingan berurutan sebagai pohon keputusan berakar.</p>
  <h4>Poin bahasan</h4><p>Setiap simpul internal mewakili satu uji/pertanyaan dengan paling banyak $m$ cabang hasil; Setiap daun mewakili satu keputusan atau jawaban akhir yang mungkin; Tinggi pohon $h$ tepat sama dengan jumlah uji maksimum pada kasus terburuk (*worst-case*).</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak jawaban akhir $= \ell$; uji terburuk $= h \ge \lceil \log_m \ell \rceil$ (Rosen, 2019, Bab 11.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi analisis batas bawah: (1) hitung total kemungkinan jawaban $\ell$; (2) tentukan banyak cabang maksimum per uji $m$; (3) terapkan $h \ge \lceil \log_m \ell \rceil$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menebak satu bilangan bulat rahasia dari 1 sampai 100 dengan pertanyaan ya/tidak ($m=2$) memerlukan paling sedikit $\lceil \log_2 100 \rceil = 7$ pertanyaan pada kasus terburuk. Latihan: berapa banyak penimbangan neraca dua-lengan ($m=3$: kiri berat, seimbang, kanan berat) minimum untuk menentukan 1 koin lebih berat dari 9 koin? (jawab: $\lceil \log_3 9 \rceil = 2$ penimbangan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembelajaran mesin pohon keputusan (*CART/ID3/Random Forest*).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Teorema Bab 15B pada analisis batas bawah keputusan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan basis logaritma $m=2$ pada masalah penimbangan neraca yang memiliki 3 kemungkinan keluaran.</p>
  </details>

  <details>
  <summary><h3>B. Batas bawah informasi untuk koin palsu dan pengurutan berbasis perbandingan</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan batas bawah $\Omega(n \log n)$ pengurutan perbandingan dan analisis teka-teki koin palsu menggunakan pohon keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas bawah $\Omega(n \log n)$ pengurutan perbandingan dan analisis teka-teki koin palsu menggunakan pohon keputusan.</p>
  <h4>Poin bahasan</h4><p>Untuk mengurutkan $n$ elemen berbeda terdapat tepat $n!$ permutasi hasil yang mungkin ($\ell = n!$); Setiap perbandingan $a_i \lt a_j$ menghasilkan 2 cabang ($m=2$), sehingga tinggi pohon keputusan minimal $\lceil \log_2(n!) \rceil$; Untuk 8 koin dengan 1 palsu (tak diketahui lebih berat/ringan), terdapat $2(8) = 16$ kemungkinan ($\ell = 16$) sehingga butuh minimal $\lceil \log_3 16 \rceil = 3$ penimbangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas bawah pengurutan: $h \ge \lceil \log_2(n!) \rceil = \Omega(n \log n)$ (Rosen, 2019, Bab 11.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi Stirling: $\log_2(n!) \approx n \log_2 n - 1{,}443 n$; tidak ada algoritma pengurutan berbasis perbandingan yang dapat menembus batas ini di kasus terburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengurutkan 5 elemen berbeda ($5! = 120$), setiap algoritma perbandingan wajib memakai minimal $\lceil \log_2 120 \rceil = 7$ perbandingan di kasus terburuk. Latihan: berapa penimbangan minimum kasus terburuk untuk menemukan 1 koin palsu (diketahui lebih ringan) di antara 27 koin identik? (jawab: $\lceil \log_3 27 \rceil = 3$ penimbangan).</p>
  <h4>Batas Cakupan</h4><p>Pengurutan linear non-perbandingan (*radix/counting sort*) berada di luar cakupan pohon keputusan perbandingan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan pembuktian teoritis pohon biner dalam ilmu komputer teoretis.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan 2 pada jumlah kemungkinan koin palsu bila tidak diketahui apakah palsunya lebih berat atau lebih ringan.</p>
  </details>

  <details>
  <summary><h3>C. Kode prefiks (*prefix codes*) sebagai daun pohon biner</h3></summary>

  <p><strong>Catatan:</strong> Memahami bagaimana penempatan karakter pada daun pohon biner menjamin kode biner yang unik untuk didekode tanpa pemisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana penempatan karakter pada daun pohon biner menjamin kode biner yang unik untuk didekode tanpa pemisah.</p>
  <h4>Poin bahasan</h4><p>Kode prefiks memastikan tidak ada kata kode (*codeword*) satu simbol yang menjadi awalan (*prefix*) dari kata kode simbol lain; Dengan memberi label `0` pada cabang kiri dan `1` pada cabang kanan, setiap jalur akar-ke-daun menghasilkan kata kode unik; Sifat 'tanpa awalan' terpenuhi otomatis karena tidak ada daun yang merupakan leluhur dari daun lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta kode $\phi: \Sigma \to \{0, 1\}^*$ dengan $\phi(x)$ bukan prefiks $\phi(y)$ untuk $x \ne y$ (Rosen, 2019, Bab 11.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Proses dekode: mulai dari akar; baca bit satu per satu (`0` ke kiri, `1` ke kanan); setiap kali sampai di daun, keluarkan simbolnya dan langsung kembali ke akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $A=0$, $B=10$, $C=11$, maka bit `100110` didekode tunggal sebagai `BACA`. Latihan: mungkinkah $\{A=0, B=01, C=10\}$ menjadi kode prefiks? (jawab: tidak, karena `0` adalah awalan dari `01`, sehingga $A$ berada pada simpul internal di atas $B$).</p>
  <h4>Batas Cakupan</h4><p>Algoritma serakah konstruksi pohon optimal (kode Huffman penuh) dibahas ringkas sebagai catatan pengayaan pada Subbab 19D dan secara utuh di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ketidaksamaan Kraft (Bab 15D) dengan efisiensi representasi data biner.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan simbol karakter pada simpul internal sehingga dekode menjadi ambigu.</p>
  </details>

  <details>
  <summary><h3>D. Rata-rata panjang kode berbobot dan pratinjau struktur Huffman</h3></summary>

  <p><strong>Catatan:</strong> Menghitung panjang kode rata-rata berdasarkan frekuensi simbol dan panjang lintasan daun di pohon biner kode prefiks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang kode rata-rata berdasarkan frekuensi simbol dan panjang lintasan daun di pohon biner kode prefiks.</p>
  <h4>Poin bahasan</h4><p>Jika simbol $x_k$ memiliki frekuensi/peluang $p_k$ dan terletak di kedalaman $d_k$, panjang kode rata-rata adalah $L = \sum p_k d_k$; Secara intuitif, kode optimal menempatkan simbol paling sering pada kedalaman paling dangkal (dekat akar); Pohon kode Huffman selalu berupa pohon biner *penuh* dengan dua simbol terjarang bertetangga sebagai saudara pada level terdalam.</p>
  <h4>Definisi &amp; notasi</h4><p>$L = \sum_{k=1}^n p_k d_k$ rata-rata bit per simbol (Rosen, 2019, Bab 11.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi efisiensi: bandingkan $L$ kode variabel terhadap panjang tetap $\lceil \log_2 n \rceil$ bit per simbol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: empat simbol berpeluang $(0{,}5, 0{,}25, 0{,}125, 0{,}125)$ dengan kedalaman $(1, 2, 3, 3)$ memiliki $L = 0{,}5(1)+0{,}25(2)+0{,}125(3)+0{,}125(3) = 1{,}75$ bit/simbol (hemat $12{,}5\%$ dibanding tetap 2 bit). Latihan: jika 4 simbol seluruhnya berpeluang sama $0{,}25$, apakah kode `(0, 10, 110, 111)` lebih baik dari kode tetap 2 bit? (jawab: tidak, karena $L = 0{,}25(1+2+3+3) = 2{,}25 > 2$).</p>
  <h4>Batas Cakupan</h4><p>Analisis kode Huffman dinamis, entropi Shannon, dan kompresi file LZ77 berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung panjang lintasan eksternal berbobot (Bab 11D).</p>
  <h4>Kesalahan umum</h4><p>Mengira kode panjang variabel selalu lebih pendek daripada kode panjang tetap bahkan ketika distribusi peluangnya seragam.</p>
  </details>

  <details>
  <summary><h3>E. Rangkuman capaian Buku 24 dan jembatan serah terima ke Buku 25</h3></summary>

  <p><strong>Catatan:</strong> Memetakan seluruh kompetensi pohon yang telah dikuasai serta batas cakupan serah terima ke Buku 25, 26, dan Ilmu Komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan seluruh kompetensi pohon yang telah dikuasai serta batas cakupan serah terima ke Buku 25, 26, dan Ilmu Komputer.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa penguasaan: sifat asiklik & hutan ($e=v-c$), 6 karakterisasi pohon, bipartisi, pusat & diameter, rumus Cayley & Prüfer, pohon berakar/m-ari ($v=mi+1$, batas tinggi), pohon biner & Catalan, pohon ekspresi, serta pohon keputusan & kode prefiks; Serah terima ke **Buku 25** (*Pohon Perentang dan Penelusuran Pohon*): konstruksi *spanning tree* pada graf umum serta algoritma penelusuran praorder, in-order, dan pascaorder; Serah terima ke **Buku 26** (*Pohon Perentang Minimum*): Kruskal dan Prim; **Buku 28**: BFS/DFS graf umum; **Ilmu Komputer**: struktur data pohon dinamis (AVL, Red-Black, B-tree, Heap).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta estafet Rumpun 05: Buku 24 (Struktur) $\to$ Buku 25 (Spanning & Traversal) $\to$ Buku 26 (MST) (Rosen, 2019, Bab 11.3–11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga uji kesiapan sebelum beralih ke Buku 25: (1) dapatkah membuktikan $e = v-1$ lewat dua cara berbeda? (2) dapatkah mengkode/mendekode barisan Prüfer? (3) dapatkah menurunkan $h \ge \lceil \log_m \ell \rceil$ dan $C_n$?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pratinjau satu baris ke Buku 25: setiap graf terhubung $G$ memuat minimal satu pohon perentang (*spanning tree*) berorde $v$ dan berukuran $v-1$ yang seluruh sisinya dieksplorasi sistematis lewat penelusuran pohon. Latihan: bila graf terhubung $G$ memiliki $v=10$ dan $e=16$, berapa banyak sisi yang harus dibuang untuk menyisakan satu pohon perentang? (jawab: $16 - (10-1) = 7$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma konstruksi pohon perentang, MST, ataupun implementasi traversal kode di dalam Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menjadi simpul akhir resmi Buku 24 sekaligus pintu masuk terstruktur menuju Buku 25 dalam Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan perbedaan konvensi daun tak berakar vs berakar dan batas tinggi $m$-ari sebelum memasuki algoritma graf di buku berikutnya.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Bondy, J. A., &amp; Murty, U. S. R. (2008). <em>Graph Theory</em> (Graduate Texts in Mathematics 244). Springer. ISBN 978-1-84628-969-9. DOI: https://doi.org/10.1007/978-1-84628-970-5.</li>
  <li>Diestel, R. (2017). <em>Graph Theory</em> (5th ed., Graduate Texts in Mathematics 173). Springer. ISBN 978-3-662-53621-6. DOI: https://doi.org/10.1007/978-3-662-53622-3.</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em> (5th ed.). Cengage Learning. ISBN 978-1-337-69419-3.</li>
  <li>Knuth, D. E. (1997). <em>The Art of Computer Programming, Volume 1: Fundamental Algorithms</em> (3rd ed.). Addison-Wesley. ISBN 978-0-201-89683-1.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
  <li>West, D. B. (2001). <em>Introduction to Graph Theory</em> (2nd ed.). Prentice Hall. ISBN 978-0-13-014400-3.</li>
  <li>Wilson, R. J. (1996). <em>Introduction to Graph Theory</em> (4th ed.). Longman. ISBN 0-582-24993-7.</li>
</ol>
