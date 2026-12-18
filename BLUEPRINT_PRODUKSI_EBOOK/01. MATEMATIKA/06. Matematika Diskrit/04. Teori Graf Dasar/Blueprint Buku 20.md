<h1>Jalur dan Sirkuit Euler</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA | Cabang 06. Matematika Diskrit | Rumpun 04. Teori Graf Dasar | Blueprint Buku 20</p>

<p><strong>Batas Cakupan:</strong> jalur dan sirkuit Euler pada multigraf, pseudograf, serta graf berarah; Teorema Euler–Hierholzer dan bukti paritas derajat; algoritma Fleury (1883) dan Hierholzer (1873) beserta kompleksitasnya; masalah tujuh jembatan Königsberg (Euler, 1736/1741); graf de Bruijn dan pengantar teorema BEST; serta perluasan optimasi Chinese Postman Problem (Kwan, 1962; Edmonds &amp; Johnson, 1973) dan perakitan fragmen DNA (Pevzner et al., 2001). Definisi dasar graf menjadi milik Buku 17, representasi matriks menjadi milik Buku 18, isomorfisme dan keterhubungan lanjutan menjadi milik Buku 19, jalur/siklus Hamilton menjadi milik Buku 21, graf planar serta rumus polihedron V − E + F = 2 menjadi milik Buku 22, pewarnaan graf menjadi milik Buku 23, dan pohon maupun optimasi graf lanjutan menjadi milik Rumpun 05.</p>

<h2>Daftar Bab Buku 20</h2>


<details>
<summary><h2>Bab 1: Gagasan Jalur Euler dan Lintasan Sisi</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memformulasikan konsep jejak (trail), jalan (walk), dan jalur Euler pada multigraf serta pseudograf tak berarah berdasarkan kerangka Bondy dan Murty (2008). Pembahasan membedakan pengulangan simpul yang diperbolehkan dari larangan pengulangan sisi tanpa masuk ke syarat derajat penuh yang diuji pada Bab 3 dan Bab 4.</p>
  <details>
  <summary><h3>A. Perjalanan menyusuri seluruh sisi tepat sekali</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah definisi formal jejak penjelajah sisi dan perbedaannya dari jalan biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji apakah suatu barisan simpul-sisi memenuhi syarat jejak Euler terbuka atau tertutup pada graf hingga tak berarah.</p>
  <h4>Poin bahasan</h4><p>Urutan bergantian simpul dan sisi; ketiadaan sisi berulang; pembolehan kunjungan ulang simpul; perbedaan istilah jejak Euler (Eulerian trail) dan tur Euler (Eulerian tour) menurut Bondy &amp; Murty (2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk multigraf G = (V, E), jalan W = (v_0, e_1, v_1, ..., e_k, v_k) memuat pasangan ujung {v_{i-1}, v_i} = e_i. Jalan menjadi jejak bila e_i != e_j untuk setiap i != j. Jejak disebut jejak Euler apabila himpunan {e_1, ..., e_k} sama dengan E dan panjang k = |E|. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan keabsahan jejak dilakukan tiga langkah: (1) pastikan setiap e_i menghubungkan v_{i-1} dan v_i di G; (2) pastikan kardinalitas himpunan sisi yang dilalui tepat |E|; (3) periksa kesamaan v_0 dan v_k untuk membedakan bentuk tertutup dari terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf jalur P_4 dengan simpul {a, b, c, d} dan sisi e_1=ab, e_2=bc, e_3=cd, barisan (a, e_1, b, e_2, c, e_3, d) berpanjang 3 = |E| tanpa pengulangan sisi sehingga sah sebagai jejak Euler terbuka. Latihan: uji barisan (a, b, c, b, a) pada segitiga berjajar dengan ekor ab dan simpul d terhubung ke c; tentukan apakah semua sisi terpakai tepat sekali.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada graf hingga tak berarah dengan sisi tak berbobot; pengujian keterhubungan global dibahas terpisah di Buku 19, dan bobot sisi baru muncul pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan istilah simpul, sisi, serta insidensi dari Buku 17 dan menjadi fondasi definisi sirkuit Euler pada Bab 2 serta klasifikasi derajat Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jejak Euler dengan lintasan sederhana (simple path) sehingga keliru menolak rute yang melewati satu simpul dua kali.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki jalan, jejak, lintasan, dan sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan empat kelas urutan simpul-sisi agar istilah tidak tertukar sepanjang buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan barisan simpul-sisi ke dalam jalan, jejak, lintasan, sirkuit, atau siklus menggunakan kriteria keunikan simpul dan sisi.</p>
  <h4>Poin bahasan</h4><p>Matriks kriteria buka/tutup versus simpul unik/sisi unik; notasi Diestel (2017) dibandingkan terminologi Bondy &amp; Murty (2008); alasan historis penggunaan istilah sirkuit bagi jejak tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Lintasan (path) melarang simpul berulang (kecuali ujung pada siklus). Sirkuit (closed trail) membolehkan simpul berulang namun melarang sisi berulang. Siklus (cycle) menutup lintasan berpanjang minimal 3 pada graf sederhana, atau 1–2 bila memuat loop maupun sisi sejajar. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan klasifikasi berurutan: cek apakah v_0 = v_k (tertutup/terbuka), cek apakah semua e_i unik (jejak/sirkuit), lalu cek apakah semua simpul internal unik (lintasan/siklus). Setiap siklus pasti sirkuit, tetapi tidak sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf kupu-kupu (bowtie) dengan dua segitiga {1,2,3} dan {1,4,5} berbagi simpul 1 memiliki barisan (1,2,3,1,4,5,1). Barisan ini tertutup dan semua 6 sisi unik sehingga merupakan sirkuit Euler, namun bukan siklus karena simpul 1 muncul di tengah. Latihan: klasifikasikan barisan (1,2,3,4,2,5) pada graf rumah berdiagonal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan isomorfisme antar-graf yang melestarikan siklus (cakupan Buku 19) maupun jalur Hamilton yang fokus pada keunikan simpul (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Menyambung terminologi Buku 17 dan memuluskan pemahaman perbedaan sirkuit Euler versus jejak Euler terbuka pada Bab 2.</p>
  </details>
  <details>
  <summary><h3>C. Simpul terisolasi dan komponen tak terhubung</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan konvensi matematis bagaimana simpul berderajat nol diperlakukan dalam teori Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan kapan keberadaan simpul terisolasi memengaruhi atau tidak memengaruhi eksistensi jalur Euler pada suatu graf.</p>
  <h4>Poin bahasan</h4><p>Definisi graf dengan komponen tak trivial tunggal; perbedaan antara keterhubungan graf utuh versus keterhubungan subgraf pembangun sisi; dampak simpul terisolasi pada formulasi teorema Euler di Diestel (2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul v disebut terisolasi bila deg(v) = 0. Subgraf yang diinduksi seluruh sisi G adalah G_e = (V_e, E) dengan V_e = {v in V : deg(v) &gt; 0}. Graf G disebut quasi-terhubung untuk sisi bila G_e terhubung. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat keberadaan rute Euler memeriksa keterhubungan pada G_e, bukan selalu pada seluruh V. Secara formal: jika terdapat komponen terhubung kedua yang memiliki setidaknya 1 sisi (|E(C_2)| &gt;= 1), maka tidak ada jejak Euler yang menjangkau kedua komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf G berisi segitiga K_3 pada {a,b,c} ditambah satu simpul terisolasi z memiliki G_e = K_3 yang terhubung dan berderajat genap, sehingga tetap mempunyai sirkuit Euler (a,b,c,a). Sebaliknya, gabungan disjoin K_3 dan K_2 memiliki dua komponen bersisi sehingga gagal. Latihan: uji gabungan C_4 dengan dua simpul terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Algoritma pencarian komponen terhubung (DFS/BFS) tidak diuraikan penuh di sini karena termasuk Buku 18 dan Buku 19.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan perumusan teorema di Bab 3–5 dan menjadi syarat prapemrosesan input algoritma Fleury serta Hierholzer pada Bab 6.</p>
  </details>
  <details>
  <summary><h3>D. Peran multigraf dan loop dalam rute sisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini meluaskan konsep dari graf sederhana ke graf berjajar (multigraf) dan graf berloop (pseudograf).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan dua jalan sejajar dan jalan melingkar kembali ke persimpangan sama serta menghitung sumbangan derajatnya secara tepat.</p>
  <h4>Poin bahasan</h4><p>Konvensi penamaan sisi sejajar e_1, e_2 dengan pasangan ujung identik; konvensi loop bernilai derajat 2 menurut Euler (1736/1741) dan Bondy &amp; Murty (2008); alasan graf jembatan Königsberg wajib berupa multigraf.</p>
  <h4>Definisi &amp; notasi</h4><p>Multigraf memperbolehkan beberapa sisi berbeda menghubungkan pasangan simpul sama (sisi paralel). Pseudograf menambahkan loop, yakni sisi e dengan kedua ujung di simpul v sama. Setiap loop menyumbang +2 ke deg(v) sehingga persamaan sum_{v in V} deg(v) = 2|E| tetap berlaku. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada representasi jejak Euler dalam multigraf, notasi urutan simpul saja tidak cukup; wajib menuliskan nama sisi: (v_0, e_1, v_1, ..., e_k, v_k). Untuk loop l di v, kontribusi pada jejak adalah segmen (v, l, v) yang menghabiskan 2 kejadian insidensi pada v.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua simpul x dan y dihubungkan oleh 3 sisi paralel p, q, r memiliki deg(x) = deg(y) = 3; jejak (x, p, y, q, x, r, y) valid. Menambahkan 1 loop l di x menaikkan deg(x) menjadi 5 sehingga paritas x berubah? Tidak, karena 3+2=5 tetap ganjil! Latihan: hitung derajat semua simpul pada pseudograf dengan 2 simpul, 2 sisi paralel, dan 1 loop di masing-masing simpul.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas representasi memori matriks insidensi untuk multigraf (sudah dibahas pada Buku 18).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan model jembatan Königsberg (Bab 7) dan operasi penggandaan sisi paralel (eulerisasi) pada Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Membaca kasus awal: jejak tertutup versus terbuka</h3></summary>
  <p><strong>Catatan:</strong> Subbab penutup Bab 1 membandingkan kedua bentuk rute melalui studi graf berorde kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merancang graf kecil berorde 3–5 yang hanya memuat jejak terbuka, yang memuat sirkuit tertutup, atau yang tidak memuat keduanya.</p>
  <h4>Poin bahasan</h4><p>Analisis graf amplop (house graph dengan diagonal), bintang K_{1,3}, dan siklus C_4; intuisi masuk-keluar pada simpul perantara; penandaan titik awal dan akhir pada jejak terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf Eulerian memiliki sirkuit Euler (tertutup). Graf semi-Eulerian (traversable) tidak memiliki sirkuit Euler tetapi memiliki jejak Euler terbuka (dengan v_0 != v_k). (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengamatan pasangan insidensi: setiap kunjungan ke simpul perantara v != v_0, v_k menggunakan 1 sisi masuk dan 1 sisi keluar, menyumbang bilangan genap (2) ke deg(v). Hanya simpul ujung berbeda yang menyisakan 1 sisi tak berpasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf amplop 5 simpul (persegi bawah a,b,c,d dengan dua diagonal ac, bd dan atap e terhubung ke c,d), hitung derajat: deg(a)=3, deg(b)=3, deg(c)=4, deg(d)=4, deg(e)=2. Hanya a dan b yang ganjil, sehingga dapat digambar tanpa angkat pena dari a ke b. Latihan: coba mulai dari simpul e dan catat mengapa satu sisi pasti tersisa.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal bahwa syarat derajat tersebut perlu sekaligus cukup ditunda ke Bab 3 dan Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan intuisi visual Bab 1 dengan kerangka formal sirkuit Euler pada Bab 2 dan teorema derajat pada Bab 3.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sirkuit Euler dan Struktur Graf Eulerian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji sirkuit Euler sebagai jejak tertutup yang melintasi setiap sisi tepat sekali. Fokusnya pada sifat siklis (rotasi titik awal), dekomposisi menjadi siklus saling lepas sisi menurut Hierholzer (1873), dan ketiadaan jembatan pada graf Eulerian.</p>
  <details>
  <summary><h3>A. Karakteristik dasar sirkuit Euler dan simetri titik awal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sifat bahwa setiap simpul pada sirkuit Euler dapat berperan sebagai titik awal sekaligus titik akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggeser (rotasi) suatu sirkuit Euler agar berawal di sembarang simpul yang dikehendaki serta membuktikan jumlah sirkuit ekivalen secara rotasi.</p>
  <h4>Poin bahasan</h4><p>Invariansi siklis sirkuit Euler; notasi sirkuit tertutup tanpa pengulangan titik awal ganda; pembedaan sirkuit terorientasi dan tak terorientasi; rujukan Bondy &amp; Murty (2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila C = (v_0, e_1, v_1, ..., e_m, v_0) adalah sirkuit Euler berpanjang m = |E|, pergeseran siklis sebesar r langkah menghasilkan C_r = (v_r, e_{r+1}, ..., v_m, e_1, ..., e_r, v_r) yang juga sirkuit Euler. (Rujukan: Hierholzer (1873), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk graf siklus C_n dengan n &gt;= 3, terdapat tepat 2n representasi urutan simpul berbeda, tetapi semuanya mewakili satu sirkuit Euler tak terarah yang sama. Pada simpul v berderajat deg(v) = 2k, simpul v muncul tepat k kali sebagai simpul perantara (atau k+1 jika menjadi ujung awal/akhir).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf oktahedron (6 simpul, semua berderajat 4, 12 sisi), setiap sirkuit Euler memuat masing-masing simpul tepat 2 kali di posisi internal. Pergeseran dari v_0 ke v_3 cukup memotong daftar di v_3 lalu menyambungkan prefiks di belakang. Latihan: tuliskan dua rotasi sirkuit berbeda untuk graf K_5 dan verifikasi kedua daftar sisi identik sebagai himpunan.</p>
  <h4>Batas Cakupan</h4><p>Pencacahan eksak jumlah sirkuit Euler berbeda menggunakan teorema BEST hanya dibahas untuk graf berarah pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti definisi Bab 1 dan dipakai dalam langkah penggabungan siklus pada algoritma Hierholzer (Bab 6).</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi siklus saling lepas sisi (Teorema Veblen)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan struktur bahwa graf berderajat genap selalu dapat dipecah menjadi gabungan siklus saling lepas sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguraikan graf Eulerian berukuran kecil hingga sedang menjadi kumpulan siklus sederhana yang tidak berbagi sisi.</p>
  <h4>Poin bahasan</h4><p>Lemma eksistensi siklus saat derajat minimum delta(G) &gt;= 2; pernyataan Teorema Veblen (1912) dalam Diestel (2017); dampak penghapusan sisi siklus terhadap paritas derajat sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi siklus (cycle decomposition) dari G adalah partisi himpunan sisi E = E(C_1) uplus E(C_2) uplus ... uplus E(C_t) sehingga setiap C_i merupakan siklus dan E(C_i) cap E(C_j) = emptyset untuk i != j. (Rujukan: Hierholzer (1873), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika setiap simpul v memiliki deg(v) genap dan C adalah siklus di G, maka pada graf sisa G' = G - E(C), derajat setiap simpul pada C turun tepat 2 sehingga deg_{G'}(v) tetap genap. Induksi pada |E| menjamin seluruh sisi habis terpartisi menjadi siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf K_5 memiliki 10 sisi dan setiap simpul berderajat 4. Hapus siklus luar C_1 = (1,2,3,4,5,1); graf sisa adalah bintang siklus dalam C_2 = (1,3,5,2,4,1) yang juga merupakan siklus berpanjang 5. Jadi K_5 = C_1 uplus C_2. Latihan: dekomposisi graf oktahedron (12 sisi) menjadi empat segitiga C_3 yang saling lepas sisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang siklus biner (cycle space) atas lapangan F_2 secara aljabar linier mendalam (ranah Aljabar Linier).</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung pembuktian konstruktif teorema Hierholzer (1873) di Bab 3 dan algoritma penggabungan siklus di Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Sifat bebas jembatan pada graf Eulerian</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan langsung antara keberadaan sirkuit Euler dan ketiadaan sisi pemutus (bridge).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan mengapa setiap graf Eulerian tidak memiliki jembatan serta membangun contoh tandingan bahwa konversinya salah.</p>
  <h4>Poin bahasan</h4><p>Definisi jembatan (cut-edge) e dengan c(G-e) &gt; c(G); bukti kontradiksi menggunakan sisa sirkuit Euler; contoh tandingan graf 2-terhubung sisi yang bukan Eulerian.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi e = uv adalah jembatan di graf terhubung G bila penghapusan e memutus G menjadi tepat dua komponen terhubung. Graf disebut bebas jembatan (bridgeless atau 2-edge-connected) bila tidak memuat satu pun jembatan. (Rujukan: Hierholzer (1873), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika G Eulerian dengan sirkuit C dan e = uv in E(G), maka C - e adalah jejak dari u ke v di G - e. Oleh karena itu u dan v tetap berada di komponen yang sama, sehingga e mustahil menjadi jembatan. Akibatnya: G Eulerian =&gt; G bebas jembatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh tandingan konvers: graf K_4 bebas jembatan (setiap sisi terletak dalam segitiga), namun setiap simpul berderajat 3 (ganjil) sehingga K_4 tidak Eulerian. Contoh lain: graf theta (dua simpul dihubungkan 3 lintasan berpanjang 2) bebas jembatan tetapi kedua simpul cabang berderajat 3. Latihan: selidiki apakah graf kubus Q_3 bebas jembatan dan apakah ia Eulerian.</p>
  <h4>Batas Cakupan</h4><p>Uji algoritma Tarjan untuk mendeteksi jembatan dalam O(|V|+|E|) cukup dirujuk secara konseptual; rincian DFS penuh ada di Buku 19 dan Rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak untuk memahami aturan penghindaran jembatan pada algoritma Fleury di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira graf tanpa jembatan otomatis memiliki sirkuit Euler tanpa memeriksa paritas derajat.</p>
  </details>
  <details>
  <summary><h3>D. Operasi penambahan dan penghapusan simpul maupun sisi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perubahan sifat Eulerian akibat modifikasi lokal seperti subdivisi sisi dan penghapusan siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memprediksi apakah graf tetap Eulerian setelah dilakukan subdivisi sisi, kontraksi sisi, atau penambahan dua sisi baru.</p>
  <h4>Poin bahasan</h4><p>Invariansi paritas pada subdivisi sisi (edge subdivision); bahaya rusaknya derajat genap akibat kontraksi; preservasi sifat Eulerian pada jumlah sisi genap yang membentuk siklus baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Subdivisi sisi e = uv mengganti e dengan simpul baru w dan dua sisi uw, wv. Kontraksi sisi e menyatukan u dan v menjadi satu simpul baru dengan derajat baru (bila loop dihapus) deg(u)+deg(v)-2. (Rujukan: Hierholzer (1873), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Subdivisi selalu mempertahankan sifat Eulerian: deg(u) dan deg(v) tidak berubah, sementara deg(w) = 2 (genap), dan keterhubungan terjaga. Sebaliknya, penghapusan satu sisi tunggal dari graf Eulerian pasti menciptakan tepat 2 simpul ganjil (menjadi semi-Eulerian).</p>
  <h4>Contoh &amp; latihan</h4><p>Subdivisi satu sisi pada K_3 menghasilkan C_4 (tetap Eulerian). Menghapus satu sisi dari oktahedron (semua derajat 4) menurunkan derajat kedua ujung menjadi 3 sehingga graf menjadi semi-Eulerian. Latihan: periksa apakah kontraksi satu sisi pada C_4 dan pada K_5 mempertahankan sifat Eulerian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema minor graf Kuratowski untuk graf planar (cakupan Buku 22).</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali dalam analisis kasus graf peta jalan yang mengalami penutupan segmen (Bab 9) dan eulerisasi (Bab 15).</p>
  </details>
  <details>
  <summary><h3>E. Graf Eulerian sederhana dan contoh baku berorde kecil</h3></summary>
  <p><strong>Catatan:</strong> Mendaftar keluarga graf sederhana standar yang selalu Eulerian sebagai bank contoh terverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali keluarga graf lengkap K_n, siklus C_n, bipartit lengkap K_{m,n}, dan hiperkubus Q_d yang bersifat Eulerian.</p>
  <h4>Poin bahasan</h4><p>Syarat n ganjil pada K_n; syarat m dan n keduanya genap pada K_{m,n}; syarat d genap pada hiperkubus Q_d; graf roda W_n dan mengapa ia tak pernah Eulerian.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf k-reguler memiliki deg(v) = k untuk setiap v in V. Graf k-reguler terhubung bersifat Eulerian tepat ketika k genap. (Rujukan: Hierholzer (1873), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>K_n reguler berderajat n-1 =&gt; Eulerian iff n ganjil (n &gt;= 3, atau n=1 trivial). K_{m,n} memiliki derajat m dan n =&gt; Eulerian iff m dan n genap (m,n &gt;= 2). Hiperkubus Q_d reguler berderajat d =&gt; Eulerian iff d genap (d &gt;= 2). Graf roda W_n memiliki n simpul keliling berderajat 3 =&gt; tidak pernah Eulerian.</p>
  <h4>Contoh &amp; latihan</h4><p>Q_2 = C_4 (Eulerian), Q_3 = kubus 3D (deg=3, bukan Eulerian), Q_4 (16 simpul, 32 sisi, deg=4, Eulerian). K_{2,4} memiliki 6 simpul berderajat 2 atau 4 dan 8 sisi, sehingga Eulerian. Latihan: tentukan nilai n, m agar graf grid P_m times P_n menjadi Eulerian (apakah mungkin untuk m,n &gt;= 2?).</p>
  <h4>Batas Cakupan</h4><p>Kajian graf bipartit umum dan pencocokan (matching) dibahas pada Rumpun 05 dan Bab 15 khusus T-join.</p>
  <h4>Keterkaitan</h4><p>Menyediakan contoh uji terpercaya bagi pembuktian Bab 3 dan latihan klasifikasi cepat di Bab 11 serta Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Syarat Semua Derajat Genap (Teorema Euler–Hierholzer)</h2></summary>
<p><strong>Catatan:</strong> Bab inti ini menyajikan pembuktian formal dua arah untuk sirkuit Euler berdasarkan Euler (1736/1741) dan Hierholzer (1873) sebagaimana diringkas Bondy &amp; Murty (2008) serta Diestel (2017). Setiap langkah pembuktian dipisah tegas antara arah perlu dan arah cukup.</p>
  <details>
  <summary><h3>A. Lemma jabat tangan dan konsekuensi paritas derajat</h3></summary>
  <p><strong>Catatan:</strong> Mengunci identitas dasar jumlah derajat sebagai alat hitung pertama dalam setiap pemeriksaan Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa banyaknya simpul berderajat ganjil dalam sembarang multigraf hingga selalu genap.</p>
  <h4>Poin bahasan</h4><p>Handshaking lemma sum deg(v) = 2|E|; partisi simpul V = V_genap uplus V_ganjil; mustahilnya graf memiliki tepat satu simpul ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul ganjil adalah v in V dengan deg(v) equiv 1 (mod 2). Simpul genap memenuhi deg(v) equiv 0 (mod 2). Notasi V_odd = {v : deg(v) ganjil}. (Rujukan: Euler (1736/1741), Hierholzer (1873), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena sum_{v in V_even} deg(v) + sum_{v in V_odd} deg(v) = 2|E| dan suku pertama serta ruas kanan bernilai genap, maka sum_{v in V_odd} deg(v) genap. Akibatnya |V_odd| selalu bilangan genap (0, 2, 4, ...).</p>
  <h4>Contoh &amp; latihan</h4><p>Graf dengan barisan derajat (4, 3, 3, 2, 2) memiliki sum=14 (genap) dan |V_odd|=2, sah sebagai graf. Barisan (3, 2, 2, 1, 1) memiliki sum=9 (ganjil) dan |V_odd|=3, mustahil direalisasikan sebagai multigraf. Latihan: buktikan tidak mungkin ada 7 orang yang masing-masing berjabat tangan tepat 3 kali.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema Havel-Hakimi untuk konstruksi graf sederhana dari barisan derajat umum (cakupan Buku 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung bagi pembuktian jumlah simpul ganjil 0 (Bab 3) dan 2 (Bab 4).</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian arah perlu: sirkuit memaksa derajat genap</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara ketat bahwa keberadaan sirkuit Euler mengharuskan semua derajat simpul genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menulis bukti formal arah perlu tanpa celah pada simpul awal/akhir maupun loop.</p>
  <h4>Poin bahasan</h4><p>Pasangan insidensi masuk-keluar untuk simpul internal; pasangan keluar pertama dan masuk terakhir untuk simpul v_0; pencacahan kontribusi loop sebagai 1 masuk + 1 keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sirkuit Euler C = (v_0, e_1, v_1, ..., e_m, v_0), misalkan setiap sisi e_i diorientasikan sementara searah penelusuran dari v_{i-1} ke v_i. (Rujukan: Euler (1736/1741), Hierholzer (1873), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan orientasi sementara tersebut, setiap langkah melewati v menambah 1 ke out-degree (meninggalkan) dan 1 ke in-degree (memasuki). Untuk simpul perantara, masuk = keluar = k =&gt; deg(v) = 2k. Untuk v_0, awal menyumbang 1 keluar, akhir menyumbang 1 masuk, sehingga total juga genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji pada graf 2 simpul {a,b} dengan 2 sisi sejajar e_1, e_2 dan 1 loop l di a. Sirkuit (a, l, a, e_1, b, e_2, a) memberi pasangan (keluar, masuk) pada a: (l, l), (e_1, e_2) -&gt; deg(a)=4; pada b: (e_1 masuk, e_2 keluar) -&gt; deg(b)=2. Latihan: terapkan argumen orientasi sementara pada K_5 untuk membuktikan setiap simpul berderajat genap.</p>
  <h4>Batas Cakupan</h4><p>Arah perlu tidak memerlukan argumen induksi; keterhubungan G_e juga otomatis terbukti karena seluruh sisi muncul dalam satu sirkuit tunggal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi setengah bagian pertama teorema Euler–Hierholzer dan meluas ke kasus terbuka di Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian arah cukup: konstruksi penyambungan Hierholzer</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bukti historis Hierholzer (1873) bahwa keterhubungan sisi dan semua derajat genap menjamin sirkuit Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi bukti eksistensi sirkuit Euler melalui argumen jejak tertutup maksimal dan penyambungan siklus.</p>
  <h4>Poin bahasan</h4><p>Strategi bukti ekstremal (memilih sirkuit terpanjang) versus bukti konstruktif iteratif Hierholzer (1873); alasan mengapa proses tidak mungkin buntu di simpul selain v_0; peran keterhubungan dalam menjamin eksistensi simpul berbagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jejak tertutup maksimal C adalah sirkuit di G yang tidak dapat diperpanjang dengan menyambung sirkuit non-kosong lain dari graf sisa H = G - E(C). (Rujukan: Euler (1736/1741), Hierholzer (1873), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika H memiliki sisi, karena G_e terhubung, terdapat simpul w in V(C) yang memiliki deg_H(w) &gt; 0. Semua simpul di H berderajat genap (setiap pengurangan siklus mengurangi derajat kelipatan 2). Berjalan dari w di H tidak akan buntu di simpul u != w (karena deg_H(u) genap menyisakan sisi keluar) dan wajib kembali ke w membentuk sirkuit D. Menyisipkan D ke C di simpul w membentuk sirkuit lebih panjang C' = C oplus_w D, kontradiksi dengan kemaksimalan C.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal G adalah K_5. Mulai sirkuit C = (1,2,3,1). H = G - E(C) memuat sisa 7 sisi; simpul 1 in V(C) masih berderajat 2 di H. Dari 1 ikuti D = (1,4,2,5,3,4,5,1) di H. Sambungkan D pada posisi 1: C' = (1,4,2,5,3,4,5,1,2,3,1) sepanjang 10 sisi = |E(K_5)|. Latihan: buktikan bahwa pada kasus base |E|=0 sirkuit trivial memenuhi pernyataan.</p>
  <h4>Batas Cakupan</h4><p>Implementasi struktur data stack/linked-list untuk kompleksitas linear O(|E|) dikerjakan terpisah pada Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan arah perlu dari Subbab B dan mendasari pembuktian algoritma Hierholzer serta varian berarah pada Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Keterhubungan sebagai syarat mutlak yang sering terlewat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa kondisi semua derajat genap saja belum cukup tanpa konektivitas komponen bersisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan dengan contoh tandingan bahwa derajat genap tanpa keterhubungan gagal menghasilkan sirkuit Euler.</p>
  <h4>Poin bahasan</h4><p>Analisis graf disjoin K_3 cup K_3 dan K_3 cup C_4; perbedaan antara 'G terhubung' dengan 'G_e terhubung'; pengecekan komponen dengan DFS/BFS sebelum penarikan kesimpulan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk multigraf G, syarat penuh Teorema Euler–Hierholzer adalah: (i) G_e (subgraf tanpa simpul terisolasi) terhubung, dan (ii) untuk setiap v in V, deg(v) genap. (Rujukan: Euler (1736/1741), Hierholzer (1873), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sirkuit C yang melalui semua sisi membentuk lintasan di antara sembarang dua simpul bersisi u, w in V_e. Bila terdapat komponen bersisi kedua yang terpisah dari u, tidak ada jalan menuju w sehingga E(C) subsetneq E.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf G = C_4 cup C_3 memiliki 7 simpul, semua berderajat 2 (genap), dan 7 sisi. Tidak mungkin satu sirkuit melintasi semua 7 sisi karena tidak ada sisi penghubung antara C_4 dan C_3. Latihan: tambahkan satu sisi penghubung antar komponen tersebut; apakah graf menjadi Eulerian? Mengapa?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas teori keterhubungan simpul k-connected lanjutan (ranah Buku 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi checklist baris pertama pada tabel syarat Bab 11 dan audit kesalahan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa paritas derajat pada daftar derajat tanpa mengecek apakah semua simpul bersisi berada dalam satu komponen.</p>
  </details>
  <details>
  <summary><h3>E. Konsekuensi teoretis: partisi menjadi sirkuit saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ekivalensi antara sifat derajat genap pada graf hingga dengan dekomposisi siklusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan ekuivalensi tiga pernyataan: semua derajat genap, setiap komponen bersisi Eulerian, dan E terpartisi menjadi siklus saling lepas sisi.</p>
  <h4>Poin bahasan</h4><p>Implikasi melingkar (1) =&gt; (2) =&gt; (3) =&gt; (1); makna graf Eulerian tak terhubung sebagai gabungan komponen Eulerian; keterkaitan dengan ruang siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf genap (even graph) adalah graf yang setiap simpulnya berderajat genap, tanpa mensyaratkan keterhubungan. (Rujukan: Euler (1736/1741), Hierholzer (1873), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pernyataan (1) G adalah graf genap; (2) Setiap komponen non-trivial dari G memuat sirkuit Euler; (3) E(G) dapat dipartisi menjadi siklus sederhana saling lepas sisi. Berlaku (1) &lt;=&gt; (2) &lt;=&gt; (3) untuk semua graf hingga tak berarah.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf disjoin K_5 cup C_4 adalah graf genap yang terpartisi menjadi 3 siklus sederhana: dua C_5 dari K_5 dan satu C_4. Namun graf itu sendiri bukan Eulerian karena memiliki 2 komponen bersisi. Latihan: cari partisi minimum menjadi siklus sederhana bagi graf K_{4,4} (16 sisi).</p>
  <h4>Batas Cakupan</h4><p>Masalah optimasi meminimalkan jumlah siklus dalam partisi (minimum cycle partition) bersifat lanjut dan tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4><p>Menutup teori derajat genap pada Bab 3 dan membuka pergeseran ke tepat dua simpul ganjil pada Bab 4.</p>
  </details>
  <details>
  <summary><h3>F. Uji keterhubungan dan verifikasi balik bukti derajat genap</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh latihan pembuktian terpadu yang menggabungkan pengecekan paritas derajat dan keterhubungan G_e dalam satu argumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa apakah suatu klaim bukti Eulerian memuat seluruh premis yang dibutuhkan dan menambal celah argumen bila belum lengkap.</p>
  <h4>Poin bahasan</h4><p>Pengecekan tiga komponen bukti lengkap (paritas, keterhubungan G_e, kasus |E|=0); rujukan standar bukti di Diestel (2017) dan Bondy &amp; Murty (2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Premis tersembunyi adalah syarat perlu yang dipakai tanpa dinyatakan eksplisit dalam penarikan kesimpulan teorema. (Rujukan: Euler (1736/1741), Hierholzer (1873), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap komponen C dari G_e, jumlah derajat genap hanya menjamin eksistensi sirkuit di dalam C masing-masing. Agar seluruh sisi G tercakup oleh satu sirkuit tunggal, wajib ditunjukkan |{C : |E(C)| &gt; 0}| = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf bipartit K_{2,4} (simpul {a,b} dan {1,2,3,4}), bukti lengkap berbunyi: (1) setiap simpul terhubung dari a dalam jarak maksimal 2 sehingga G_e terhubung; (2) deg(a)=deg(b)=4 dan deg(1)=deg(2)=deg(3)=deg(4)=2 (semuanya genap); maka menurut Teorema Euler–Hierholzer (Hierholzer, 1873) K_{2,4} memiliki sirkuit Euler. Latihan: lengkapi bukti serupa untuk graf oktahedron.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian algoritma konstruksi secara kode sumber.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh pembuktian Bab 3 sebelum memasuki kasus terbuka pada Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Jalur Euler dengan Tepat Dua Simpul Ganjil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan syarat perlu dan cukup bagi jejak Euler terbuka (graf semi-Eulerian) menggunakan teknik reduksi ke Teorema Euler–Hierholzer lewat penambahan satu sisi bantu antara dua simpul ganjil.</p>
  <details>
  <summary><h3>A. Reduksi ke sirkuit melalui penambahan sisi bantu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik klasik menyambung kedua simpul ganjil agar langsung memakai hasil Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan teorema jejak Euler terbuka dengan menambahkan dan menghapus tepat satu sisi bantu f = xy.</p>
  <h4>Poin bahasan</h4><p>Penggunaan graf teraugmentasi G' = G + f; pelestarian keterhubungan saat menambah sisi; pemotongan sirkuit Euler di G' menjadi jejak terbuka x -&gt; y di G.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf G disebut semi-Eulerian bila tidak memuat sirkuit Euler tetapi memuat jejak Euler terbuka dari x ke y (x != y). (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema: G_e terhubung memuat jejak Euler terbuka iff tepat dua simpul x, y memiliki derajat ganjil. Bukti cukup: bentuk G' = G + f dengan sisi baru f = xy (multigraf diizinkan). Kini semua simpul di G' genap dan terhubung, maka ada sirkuit Euler C' di G'. Hapus f dari C'; sisanya adalah jejak Euler di G berawal di x dan berakhir di y.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf jalur P_4 = (a,b,c,d), dua simpul ganjil adalah a dan d. Tambahkan sisi bantu f = ad sehingga terbentuk C_4 = (a,b,c,d,a). Hapus f kembali untuk memperoleh jejak (a,b,c,d). Latihan: terapkan trik sisi bantu pada graf amplop 5 simpul (Bab 1) termasuk bila sisi bantu paralel dengan sisi yang sudah ada.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah sifat graf sederhana menjadi syarat mutlak karena f boleh menjadi sisi sejajar (multigraf).</p>
  <h4>Keterkaitan</h4><p>Langsung bergantung pada Teorema Euler–Hierholzer di Bab 3 dan dipakai untuk eulerisasi rute pos pada Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan titik awal dan titik akhir wajib</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa penelusuran jejak Euler terbuka harus dimulai pada salah satu simpul ganjil dan berakhir di simpul ganjil lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan alasan matematis kegagalan penelusuran bila dimulai dari simpul berderajat genap pada graf semi-Eulerian.</p>
  <h4>Poin bahasan</h4><p>Analisis keseimbangan masuk-keluar untuk simpul awal, internal, dan akhir; kontradiksi saat mulai dari simpul genap; kebebasan memilih salah satu dari dua simpul ganjil sebagai titik mulai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada jejak terbuka T = (v_0, e_1, ..., e_m, v_m) dengan v_0 != v_m, pasangan simpul ujung adalah {v_0, v_m}. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap simpul internal v berbeda dari ujung mengalami jumlah masuk = keluar, sehingga deg(v) genap. Simpul awal v_0 keluar satu kali lebih banyak daripada masuk (out = in + 1), sehingga deg(v_0) = 2*in + 1 (ganjil). Simpul akhir v_m masuk satu kali lebih banyak (in = out + 1), sehingga deg(v_m) = 2*out + 1 (ganjil).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf rumah berdiagonal dengan simpul ganjil a (deg 3) dan b (deg 3), setiap rute Euler harus berawal di a dan berakhir di b, atau berawal di b dan berakhir di a. Jika mulai dari atap e (deg 2), penelusuran akan kehabisan sisi keluar di a atau b sebelum seluruh sisi terpakai. Latihan: periksa barisan derajat graf K_4 dikurangi 1 sisi (diamond graph), lalu buktikan bahwa setiap jejak Euler pada graf tersebut harus menghubungkan dua simpul berderajat 3.</p>
  <h4>Batas Cakupan</h4><p>Menyelesaikan kebingungan memilih simpul awal pada graf semi-Eulerian tanpa menjalankan seluruh algoritma.</p>
  <h4>Keterkaitan</h4><p>Memandu langkah inisialisasi simpul awal algoritma Fleury dan Hierholzer untuk kasus terbuka pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira graf semi-Eulerian boleh dimulai dari simpul mana saja seperti pada sirkuit Euler.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi menjadi satu jejak dan siklus sisa</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan struktur internal graf semi-Eulerian sebagai gabungan satu lintasan sederhana antar simpul ganjil plus siklus-siklus genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguraikan graf semi-Eulerian menjadi lintasan x–y dan kumpulan siklus saling lepas sisi.</p>
  <h4>Poin bahasan</h4><p>Pemilihan sembarang lintasan P dari x ke y; penurunan derajat x dan y sebesar 1 menjadi genap; penerapan dekomposisi siklus Bab 2 pada G - E(P).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila P adalah lintasan dari simpul ganjil x ke y pada graf semi-Eulerian G, maka graf sisa H = G - E(P) merupakan graf genap (even graph). (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada H = G - E(P), deg_H(x) = deg_G(x) - 1 (genap), deg_H(y) = deg_G(y) - 1 (genap), dan setiap simpul internal v pada P turun derajatnya sebesar 2 (tetap genap). Jadi seluruh sisi H dapat dipartisi menjadi siklus saling lepas sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf diamond (4 simpul: a,b,c,d dengan sisi ab,ac,bc,bd,cd; deg a=2, d=2, b=3, c=3), ambil lintasan P = (b,c). Graf sisa G - {bc} membentuk siklus tunggal C = (a,b,d,c,a) berpanjang 4 dengan semua simpul berderajat 2. Latihan: coba pilih P = (b,a,c) dan uraikan sisa grafnya.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian dekomposisi untuk 2k simpul ganjil (umum) dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi mengapa algoritma Hierholzer untuk jalur terbuka tetap berjalan linear (Bab 6).</p>
  </details>
  <details>
  <summary><h3>D. Graf semi-Eulerian dalam keluarga graf klasik</h3></summary>
  <p><strong>Catatan:</strong> Menyurvei keluarga graf standar yang memiliki tepat dua simpul ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali secara cepat parameter m, n, k yang menjadikan jalur P_n, bipartit lengkap K_{m,n}, dan graf tangga bersifat semi-Eulerian.</p>
  <h4>Poin bahasan</h4><p>Jalur P_n untuk semua n &gt;= 2; syarat K_{m,n} semi-Eulerian (satu parameter bernilai 2 dan parameter lain ganjil); graf bintang K_{1,2} vs K_{1,3}; analisis graf prisma.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga graf semi-Eulerian ditandai oleh |V_odd(G)| = 2 dan keterhubungan G_e. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk P_n (n &gt;= 2), ujung-ujungnya berderajat 1 dan simpul tengah berderajat 2, selalu semi-Eulerian. Untuk K_{m,n}: simpul ganjil muncul jika salah satu paritas ganjil; agar tepat 2 simpul ganjil, m=2 dan n ganjil (atau sebaliknya), sehingga |V_odd| = 2. Graf roda W_n (n &gt;= 3) memiliki minimal 3 simpul keliling berderajat 3, sehingga tidak pernah semi-Eulerian.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf K_{2,3} memiliki 2 simpul berderajat 3 dan 3 simpul berderajat 2 -&gt; semi-Eulerian. Graf K_{2,5} juga semi-Eulerian dengan tepat 2 simpul ganjil. Sebaliknya K_{3,3} memiliki 6 simpul berderajat 3 -&gt; bukan semi-Eulerian. Latihan: periksa apakah K_4 dikurangi 1 sisi bersifat semi-Eulerian dan tentukan pasangan ujungnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kondisi Hamilton pada keluarga graf sama (milik Buku 21).</p>
  <h4>Keterkaitan</h4><p>Memperluas katalog contoh dari Bab 2 Subbab E menuju kasus kegagalan di Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Arah pembalikan jejak dan ketidakunikan jalur</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana satu graf semi-Eulerian sering mempunyai banyak jejak berbeda yang valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan pembalikan urutan jejak dari solusi yang secara struktural berbeda.</p>
  <h4>Poin bahasan</h4><p>Pembalikan jejak x -&gt; y menjadi y -&gt; x; kemunculan banyak solusi berbeda akibat cabang di simpul berderajat tinggi; verifikasi dua rute berbeda pada himpunan sisi sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika T = (x, e_1, v_1, ..., e_m, y) jejak Euler, maka kebalikannya T^{-1} = (y, e_m, ..., e_1, x) juga jejak Euler yang sah. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah jejak Euler berbeda dalam graf semi-Eulerian tidak selalu satu kecuali pada graf jalur P_n atau graf dengan sedikit percabangan. Penentuan unik vs tidak unik bergantung pada jumlah cara menyusun urutan keluar dari setiap simpul berderajat &gt;= 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf diamond (sisi ab,ac,bc,bd,cd) dengan ujung b dan c dapat dilalui lewat (b,a,c,d,b,c) maupun (b,d,c,a,b,c) — keduanya berbeda bukan hanya pembalikan. Latihan: cari seluruh jejak Euler berbeda pada graf amplop mulai dari simpul a dan akhiri di b.</p>
  <h4>Batas Cakupan</h4><p>Formula eksak pencacahan seluruh jejak pada graf umum tidak termasuk cakupan buku tingkat dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi keluaran non-deterministik algoritma Fleury dan Hierholzer di Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Mengenali Graf Tanpa Jalur Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kondisi ketidakmungkinan eksistensi jalur maupun sirkuit Euler akibat jumlah simpul ganjil melebihi 2 atau keterputusan komponen bersisi, serta memperkenalkan teorema minimum penutup jejak (dekomposisi menjadi k = |V_odd|/2 jejak).</p>
  <details>
  <summary><h3>A. Kegagalan akibat empat atau lebih simpul ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan mengapa setiap pasangan simpul ganjil tambahan mengharuskan penarikan pena tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan dengan argumen ujung-ruas mengapa graf terhubung dengan 2k simpul ganjil (k &gt;= 2) mustahil memiliki satu jejak Euler tunggal.</p>
  <h4>Poin bahasan</h4><p>Batas maksimal 2 ujung pada satu jejak tunggal; kasus K_4 (4 simpul ganjil) dan K_{3,3} (6 simpul ganjil); penerapan pada graf Petersen (10 simpul berderajat 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Satu jejak hanya memiliki tepat dua ujung (atau nol bila tertutup). Jumlah simpul ganjil |V_odd| = 2k dengan k &gt;= 2 menandakan graf non-Eulerian sekaligus non-semi-Eulerian. (Rujukan: Bondy &amp; Murty (2008), Biggs et al. (1976)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sebuah jejak melintasi seluruh sisi G, paling banyak 2 simpul (awal dan akhir) dapat berderajat ganjil. Karena |V_odd| &gt;= 4 &gt; 2, terjadi kontradiksi langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf Petersen memiliki 10 simpul dan setiap simpul berderajat 3, sehingga |V_odd| = 10. Tidak mungkin ada sirkuit maupun jejak Euler. Latihan: tentukan nilai minimum sisi yang harus ditambahkan pada K_4 agar memiliki jejak Euler terbuka, dan agar memiliki sirkuit Euler.</p>
  <h4>Batas Cakupan</h4><p>Optimasi pemilihan pasangan sisi tambahan terpendek (bobot minimum) ditunda ke Bab 15 (Chinese Postman Problem).</p>
  <h4>Keterkaitan</h4><p>Menyambung Lemma Jabat Tangan (Bab 3) dan langsung menjelaskan kemustahilan Jembatan Königsberg di Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Teorema dekomposisi minimum |V_odd|/2 jejak saling lepas</h3></summary>
  <p><strong>Catatan:</strong> Memperluas teorema Euler ke graf dengan 2k simpul ganjil: berapa goresan pena minimum yang diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah minimum jejak saling lepas sisi yang menutupi seluruh sisi suatu graf terhubung non-Eulerian.</p>
  <h4>Poin bahasan</h4><p>Penambahan k-1 sisi bantu; penghapusan k-1 sisi bantu dari jejak/sirkuit hasil; bukti batas bawah k dan batas atas k.</p>
  <h4>Definisi &amp; notasi</h4><p>Angka penutup jejak Euler minimum t(G) untuk graf terhubung G dengan sisi adalah banyaknya jejak saling lepas sisi paling sedikit yang gabungannya sama dengan E(G). (Rujukan: Bondy &amp; Murty (2008), Biggs et al. (1976)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema (Listing / Euler lanjutan, Bondy &amp; Murty 2008): bila G terhubung dengan 2k &gt; 0 simpul ganjil, maka E(G) dapat dipartisi menjadi tepat k jejak saling lepas sisi, dan tidak dapat lebih sedikit dari k. Bukti: tambahkan k sisi bantu memasangkan 2k simpul ganjil menjadi graf Eulerian, temukan sirkuit Euler, lalu hapus k sisi bantu sehingga sirkuit terpotong tepat menjadi k jejak.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf K_4 memiliki 4 simpul ganjil (k=2), jadi butuh tepat 2 goresan pena. Tambahkan sisi bantu f_1=12 dan f_2=34, temukan sirkuit Euler pada multigraf, lalu hapus f_1 dan f_2 sehingga diperoleh pembagian sah dua jejak saling lepas sisi: (1,2,3,1,4) berpanjang 4 dan (2,4,3) berpanjang 2 (total 6 sisi = |E(K_4)|). Latihan: cari partisi 3 jejak bagi graf kubus Q_3 (8 simpul ganjil, 12 sisi).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penutupan sisi oleh lintasan sederhana (path cover), melainkan oleh jejak (trail cover).</p>
  <h4>Keterkaitan</h4><p>Menjembatani analisis ketidakmungkinan di Bab 5 dengan proses eulerisasi di Bab 9 dan Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Keterputusan komponen bersisi pada graf dengan derajat cocok</h3></summary>
  <p><strong>Catatan:</strong> Menguji kegagalan tersembunyi ketika barisan derajat terlihat valid (0 atau 2 simpul ganjil) namun graf terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan graf gagal karena paritas derajat dari graf gagal karena diskonektivitas komponen bersisi.</p>
  <h4>Poin bahasan</h4><p>Kasus |V_odd|=0 terputus (C_3 cup C_4); kasus |V_odd|=2 terputus (P_3 cup C_4); pengecualian komponen berupa simpul terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen non-trivial adalah komponen terhubung C yang memenuhi |E(C)| &gt;= 1. Graf gagal syarat konektivitas bila jumlah komponen non-trivial &gt;= 2. (Rujukan: Bondy &amp; Murty (2008), Biggs et al. (1976)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertifikat kegagalan konektivitas cukup berupa satu partisi V_e = A uplus B (A, B != emptyset) sedemikian sehingga tidak ada sisi di E yang menghubungkan simpul di A ke simpul di B.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf G = P_3 cup C_3 memiliki tepat 2 simpul ganjil (kedua ujung P_3 berderajat 1) dan 5 sisi. Walaupun |V_odd|=2, G tidak memiliki jejak Euler karena tidak ada sisi di antara komponen P_3 dan C_3. Latihan: rancang graf 8 simpul dengan tepat 2 simpul ganjil yang tetap gagal memiliki jejak Euler.</p>
  <h4>Batas Cakupan</h4><p>Metode pencarian komponen terhubung berbasis matriks/daftar ketetanggaan dibahas pada Buku 18 dan 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan penting bagi pembaca yang hanya mengandalkan rumus hitung derajat di Bab 11 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan graf dengan tepat dua simpul ganjil pasti memiliki jejak Euler tanpa memeriksa keterhubungan.</p>
  </details>
  <details>
  <summary><h3>D. Strategi eulerisasi minimal tanpa bobot</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan gagasan menggandakan sisi paling sedikit agar graf menjadi Eulerian atau semi-Eulerian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah minimum sisi yang perlu diduplikasi pada graf tak berbobot untuk menghilangkan simpul ganjil.</p>
  <h4>Poin bahasan</h4><p>Perbedaan menambah sisi baru bebas (augmentasi) versus menggandakan sisi yang sudah ada (eulerisasi); batas bawah |V_odd|/2; dampak jarak terpendek antar simpul ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Eulerisasi graf terhubung G adalah penambahan sejumlah salinan sisi yang sudah ada di E sehingga multigraf G' yang terbentuk menjadi Eulerian (semua derajat genap). (Rujukan: Bondy &amp; Murty (2008), Biggs et al. (1976)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap satu salinan sisi e = uv yang diduplikasi mengubah paritas tepat dua simpul (u dan v). Jika G memiliki 2k simpul ganjil, diperlukan paling sedikit k salinan sisi (tercapai bila seluruh simpul ganjil dapat dipasangkan secara bertetangga langsung). Bila pasangan harus dihubungkan melalui lintasan sepanjang d_i, total sisi duplikat adalah sum_{i=1}^k d_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf bintang K_{1,3} (pusat c berderajat 3, tiga daun x,y,z berderajat 1), terdapat 4 simpul ganjil. Menggandakan 1 sisi saja tidak cukup (tersisa 2 simpul ganjil). Untuk menjadikannya Eulerian, perlu menggandakan semua 3 sisi sehingga deg(c)=6 dan deg(daun)=2. Latihan: tentukan eulerisasi minimum untuk graf pohon T dengan 6 simpul.</p>
  <h4>Batas Cakupan</h4><p>Masalah bobot tak seragam dan pencocokan bobot minimum (Blossom Edmonds-Johnson) dibahas terstruktur di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi aplikasi peta jalan di Bab 9, rute sapu di Bab 10, dan soal tukang pos di Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Diagram pohon keputusan klasifikasi cepat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur diagnostik lengkap untuk menguji sembarang graf hingga tak berarah dalam waktu O(|V|+|E|).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan graf ke dalam tiga kategori (Eulerian, semi-Eulerian, atau tidak keduanya) secara sistematis beserta bukti singkatnya.</p>
  <h4>Poin bahasan</h4><p>Urutan cek: (1) ada sisi?, (2) keterhubungan G_e, (3) hitung |V_odd|; penyediaan sertifikat bukti (sirkuit, jejak, partisi komponen, atau daftar simpul ganjil).</p>
  <h4>Definisi &amp; notasi</h4><p>Sertifikat ketidakmungkinan adalah bukti ringkas yang mudah diverifikasi: daftar 4+ simpul ganjil atau sepasang simpul di komponen bersisi berbeda. (Rujukan: Bondy &amp; Murty (2008), Biggs et al. (1976)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompleksitas pengujian: menghitung semua deg(v) membutuhkan O(|V|+|E|); mengecek keterhubungan G_e lewat DFS/BFS membutuhkan O(|V|+|E|). Jadi masalah keputusan Eulerian berada di kelas kompleksitas P (waktu linear).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji graf grid 2x3 (6 simpul, 7 sisi): G_e terhubung; derajat simpul adalah (2,3,2,2,3,2) -&gt; |V_odd|=2 -&gt; semi-Eulerian. Uji graf grid 3x3 (9 simpul, 12 sisi): derajat sudut 2 (4 simpul), tepi 3 (4 simpul), tengah 4 (1 simpul) -&gt; |V_odd|=4 -&gt; bukan Eulerian maupun semi-Eulerian. Latihan: klasifikasikan graf prismatik segitiga (6 simpul, 9 sisi).</p>
  <h4>Batas Cakupan</h4><p>Alur ini khusus untuk graf tak berarah; diagram versi graf berarah disusun di Bab 8 dan diringkas bersama pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Mengikat Bab 1–5 menjadi satu prosedur keputusan sebelum memasuki konstruksi rute pada Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Algoritma Menemukan Jalur dan Sirkuit Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dua algoritma klasik untuk membangun rute Euler secara eksplisit: algoritma Fleury (1883) yang menghindari jembatan dan algoritma Hierholzer (1873) berbasis penyambungan siklus yang berjalan dalam waktu linear O(|E|).</p>
  <details>
  <summary><h3>A. Algoritma Fleury dan prinsip penghindaran jembatan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah algoritma Fleury (1883) dengan alasan geometris mengapa jembatan wajib ditunda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan algoritma Fleury langkah demi langkah pada graf Eulerian maupun semi-Eulerian sambil mencatat jembatan.</p>
  <h4>Poin bahasan</h4><p>Pemilihan titik awal (sembarang untuk Eulerian, simpul ganjil untuk semi-Eulerian); aturan 'jangan bakar jembatan kecuali tidak ada pilihan lain'; pembaruan graf sisa setelah tiap langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada langkah berjalan di graf sisa H, sisi e insiden dengan simpul aktif u disebut aman bila e bukan jembatan di H, atau bila deg_H(u) = 1. (Rujukan: Fleury (1883); Hierholzer (1873); Bondy &amp; Murty (2008); Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan Fleury (1883): (1) mulai dari u = x (simpul ganjil bila ada, atau sembarang bila semua genap); (2) bila masih ada sisi di u, pilih sisi e = uv yang bukan jembatan di H kecuali e adalah satu-satunya sisi insiden dengan u; (3) tambahkan e ke jejak, hapus e dari H (dan buang simpul terisolasi), lalu pindahkan u &lt;- v; (4) ulangi hingga E(H) kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf amplop dengan simpul ganjil a dan b (persegi bawah ab,bc,cd,da, diagonal ac,bd, serta atap ce,de; deg(a)=3, deg(b)=3, deg(c)=4, deg(d)=4, deg(e)=2). Mulai a: sisi ab,ac,ad tak satu pun jembatan; pilih ab. Di b: sisa bc,bd, pilih bc. Di c: sisa ca,cd,ce; sisi ce bukan jembatan karena c tetap terhubung ke e lewat lintasan cd-de. Pilih cd, lalu da, ac, ce, ed, db berakhir di b (8 sisi lengkap). Latihan: jalankan Fleury pada graf kupu-kupu mulai dari simpul pusat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengimplementasikan struktur data dinamis lanjutan Thorup (2000) untuk jembatan; pembahasan difokuskan pada versi DFS standar.</p>
  <h4>Keterkaitan</h4><p>Memakai konsep jembatan dari Bab 2 dan syarat titik mulai dari Bab 4 sebagai prasyarat mutlak.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian kebenaran dan kompleksitas O(|E|^2) Fleury</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa algoritma Fleury tidak pernah meninggalkan komponen terputus yang masih bersisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan invariansi kebenaran Fleury dan menghitung kompleksitas waktu serta ruang versi DFS standar.</p>
  <h4>Poin bahasan</h4><p>Invariansi loop: graf sisa H selalu memiliki tepat 0 atau 2 simpul ganjil dan maksimal 1 komponen non-trivial; biaya uji jembatan per langkah O(|V|+|E|).</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi H(t) setelah t sisi dihapus menyatakan: (i) H(t) punya tepat satu komponen bersisi; (ii) simpul aktif u_t memiliki paritas ganjil jika tujuan belum tercapai (semi-Eulerian) atau tepat dua simpul ganjil {u_0, u_t}. (Rujukan: Fleury (1883); Hierholzer (1873); Bondy &amp; Murty (2008); Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap dari |E| langkah, pemeriksaan apakah sisi kandidat e merupakan jembatan menggunakan DFS/BFS membutuhkan waktu O(|V|+|E|). Dengan rata-rata konstan atau hingga |E| uji di setiap langkah, batas waktu terburuk standar adalah O(|E|^2) (atau O(|V|+|E|^2)) dengan ruang O(|V|+|E|).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada graf kupu-kupu (simpul pusat 1 menghubungkan dua segitiga 123 dan 145) di langkah 1 kita berada di 1 dan telah berjalan 1-2-3-1, maka graf sisa adalah segitiga 145 (bebas jembatan). Bila kita justru melintasi jembatan saat masih ada siklus lokal di sisi lain, komponen lama akan terputus dan tak bisa dijangkau lagi. Latihan: hitung total operasi DFS maksimum yang dilakukan Fleury versi naif pada K_7 (21 sisi).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas modifikasi jembatan dinamis O(log^3 n) karena jauh melampaui tujuan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding kinerja langsung bagi algoritma Hierholzer yang linear pada Subbab D.</p>
  </details>
  <details>
  <summary><h3>C. Algoritma Hierholzer berbasis penyambungan siklus</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan metode iteratif penyusunan siklus dan penggabungannya menurut Hierholzer (1873).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri algoritma Hierholzer secara manual maupun dengan struktur tumpukan (stack) untuk menghasilkan sirkuit atau jejak Euler.</p>
  <h4>Poin bahasan</h4><p>Konstruksi sirkuit awal; penemuan simpul pada sirkuit yang masih memiliki sisi tak terpakai; penggabungan siklus baru (splice); perluasan mudah untuk jejak terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Tumpukan aktif S menyimpan jalur penelusuran maju; daftar keluaran L menyimpan simpul sirkuit secara terbalik saat tidak ada lagi sisi keluar yang belum dipakai dari simpul puncak S. (Rujukan: Fleury (1883); Hierholzer (1873); Bondy &amp; Murty (2008); Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur stack Hierholzer: (1) push simpul awal ke S; (2) selama S tidak kosong, lihat u = top(S); jika u masih memiliki sisi tak terpakai e=uv, tandai e terpakai dan push v ke S; jika tidak, pop u dari S dan append u ke L; (3) balik urutan L sebagai sirkuit/jejak Euler hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf kupu-kupu {12,23,31,14,45,51}, mulai di 1: S=[1] -&gt; [1,2,3,1] -&gt; lanjut ke [1,2,3,1,4,5,1]. Di 1 habis sisi -&gt; pop 1 ke L=[1], pop 5,4,1,3,2,1. Balik L: [1,2,3,1,4,5,1] (6 sisi terpakai semua). Latihan: jalankan algoritma stack pada K_5 (10 sisi) dengan mencatat isi S dan L di setiap langkah.</p>
  <h4>Batas Cakupan</h4><p>Penanganan daftar ketetanggaan terindeks (iterator) agar tidak memindai ulang sisi terpakai dijelaskan di Subbab D.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan bukti eksistensi Bab 3 Subbab C menjadi prosedur komputasional konkret.</p>
  </details>
  <details>
  <summary><h3>D. Analisis kompleksitas linear O(|V|+|E|) Hierholzer</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa algoritma Hierholzer jauh lebih efisien daripada Fleury untuk graf berskala besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan batas waktu O(|V|+|E|) dan memilih struktur data yang mencegah degradasi ke O(|E|^2).</p>
  <h4>Poin bahasan</h4><p>Penghapusan sisi O(1) dengan pointer/iterator daftar ketetanggaan dan flag edge_used; alasan setiap sisi masuk dan keluar tumpukan tepat satu kali; tabel perbandingan Fleury vs Hierholzer.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada graf tak berarah, setiap sisi e diberi ID unik dan array boolean used[e]. Setiap simpul menyimpan pointer idx[v] pada daftar ketetanggaan adj[v]. (Rujukan: Fleury (1883); Hierholzer (1873); Bondy &amp; Murty (2008); Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya total = biaya inisialisasi O(|V|+|E|) + biaya memajukan idx[v] di seluruh simpul O(sum deg(v)) = O(2|E|) + biaya push/pop tiap sisi tepat sekali O(|E|). Maka waktu total Theta(|V|+|E|) dan memori Theta(|V|+|E|).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk graf jejaring jalan kota besar dengan |V|=10.000 simpul dan |E|=20.000 sisi, O(|E|^2) Fleury mencapai orde 4*10^8 operasi, sedangkan O(|V|+|E|) Hierholzer hanya orde 3*10^4 operasi (lebih dari 10.000 kali lebih cepat). Latihan: jelaskan mengapa penggunaan list.remove(e) pada Python/array biasa merusak jaminan O(|E|) Hierholzer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi paralel GPU atau graf eksternal di disk.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pemilihan algoritma untuk kasus graf besar seperti perakitan DNA (Bab 9/10) dan peta jalan (Bab 9).</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian algoritma untuk kasus terbuka dan multigraf</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan rincian teknis kecil ketika Hierholzer maupun Fleury dijalankan pada multigraf berloop atau graf semi-Eulerian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memodifikasi algoritma Hierholzer dan Fleury agar menangani sisi sejajar, loop, dan dua simpul ganjil tanpa bug.</p>
  <h4>Poin bahasan</h4><p>Menandai sisi berdasarkan ID unik (bukan pasangan simpul uv); penanganan loop agar tidak dihapus dua kali; penentuan titik awal di simpul ganjil untuk kasus semi-Eulerian.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk multigraf, daftar ketetanggaan menyimpan pasangan (tetangga, id_sisi). Untuk loop pada simpul v, hanya ada satu id_sisi yang harus ditandai used[id]=true sekali saat dilintasi. (Rujukan: Fleury (1883); Hierholzer (1873); Bondy &amp; Murty (2008); Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika graf semi-Eulerian memiliki ujung ganjil x dan y, mulai stack Hierholzer dari x. Akibat sifat stack, penelusuran utama berakhir di y, memicu pop y terlebih dahulu sehingga setelah pembalikan L, x menjadi elemen pertama dan y menjadi elemen terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf dengan simpul {a,b}, sisi paralel e_1=ab, e_2=ab, e_3=ab, dan loop l di a memiliki deg(a)=5, deg(b)=3 (semi-Eulerian). Dengan id_sisi, mulai di a: push b via e_1, push a via e_2, push a via l (used[l]=true), push b via e_3. Hasil balik: (a, e_1, b, e_2, a, l, a, e_3, b). Latihan: telusuri kesalahan bila penandaan dilakukan dengan pasangan (u,v) tanpa id_sisi.</p>
  <h4>Batas Cakupan</h4><p>Graf berarah memerlukan penyesuaian derajat masuk/keluar yang akan ditangani di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup Bagian I teori &amp; algoritma dasar dan mempersiapkan studi historis Königsberg di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai visited[u][v] berbasis matriks boolean pada multigraf sehingga sisi paralel kedua terabaikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Masalah Tujuh Jembatan Königsberg</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah makalah klasik Leonhard Euler (1736/1741), Solutio problematis ad geometriam situs pertinentis, sebagai tonggak lahirnya teori graf dan topologi sebagaimana dihimpun oleh Biggs, Lloyd, dan Wilson (1976).</p>
  <details>
  <summary><h3>A. Latar geografis Sungai Pregel dan empat wilayah daratan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan topografi historis kota Königsberg abad ke-18 ke dalam elemen abstrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerjemahkan peta fisik pulau dan tepian Sungai Pregel menjadi empat simpul dan tujuh sisi multigraf.</p>
  <h4>Poin bahasan</h4><p>Empat wilayah daratan: tepian utara (B), tepian selatan (C), pulau Kneiphof (A), dan pulau Lomse (D); posisi tujuh jembatan; abstraksi geometria situs Euler (1736/1741).</p>
  <h4>Definisi &amp; notasi</h4><p>Model multigraf Königsberg K_B = (V, E) memiliki V = {A, B, C, D} dan |E| = 7: dua jembatan A–B, dua jembatan A–C, satu jembatan A–D, satu jembatan B–D, dan satu jembatan C–D. (Rujukan: Euler (1736/1741), Biggs et al. (1976)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Abstraksi Euler membuang jarak metrik, kelengkungan pantai, dan ukuran pulau; yang dipertahankan semata hubungan insidensi antara wilayah daratan dan jembatan penghubungnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua pejalan kaki berangkat dari sudut berbeda di Pulau Kneiphof (A), keduanya tetap berada di simpul A yang sama selama tidak menyeberang jembatan. Latihan: gambar diagram multigraf K_B dari daftar insidensi dan periksa apakah terdapat sisi antara B dan C (jawab: tidak ada).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sejarah kota pasca-Perang Dunia II (Kaliningrad) hanya disinggung singkat sebagai modifikasi jumlah jembatan di Subbab E.</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan nyata perdana konsep multigraf dari Bab 1 Subbab D.</p>
  </details>
  <details>
  <summary><h3>B. Notasi kata dan metode asli Leonhard Euler (1736)</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan argumen asli Euler memakai urutan huruf wilayah tanpa menggambar graf modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi tabel hitung kemunculan huruf versi Euler (1736/1741) untuk membuktikan ketidakmungkinan penyeberangan tujuh jembatan.</p>
  <h4>Poin bahasan</h4><p>Penulisan perjalanan 7 jembatan sebagai kata sepanjang 8 huruf; hubungan antara jumlah jembatan dari wilayah X dan frekuensi huruf X dalam kata; rujukan Biggs et al. (1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah perjalanan melintasi tepat n jembatan direpresentasikan oleh kata berpanjang n + 1 huruf dari alfabet {A, B, C, D}. Untuk 7 jembatan, kata harus terdiri dari 8 huruf. (Rujukan: Euler (1736/1741), Biggs et al. (1976)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Euler membuktikan jika suatu wilayah memiliki b jembatan (dengan b ganjil), maka huruf wilayah tersebut harus muncul minimal (b + 1)/2 kali dalam kata penyeberangan. Untuk K_B: deg(A)=5 =&gt; minimal 3; deg(B)=3 =&gt; minimal 2; deg(C)=3 =&gt; minimal 2; deg(D)=3 =&gt; minimal 2. Total kemunculan minimal = 3 + 2 + 2 + 2 = 9 huruf, melebihi panjang kata yang tersedia yakni 8 huruf (kontradiksi).</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan bahwa 9 &gt; 8 langsung mematahkan seluruh kemungkinan rute terbuka maupun tertutup tanpa perlu menguji 7! = 5040 permutasi jembatan. Latihan: terapkan rumus Euler (b+1)/2 pada kota imajiner dengan derajat wilayah (3, 3, 2, 2) dan 5 jembatan (panjang kata = 6); cek apakah batas bawahnya &lt;= 6.</p>
  <h4>Batas Cakupan</h4><p>Euler sendiri menyatakan konversinya tanpa bukti penuh pada 1736; bukti lengkap baru diterbitkan Carl Hierholzer (1873) di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kesetaraan argumen asli Euler dengan teorema paritas derajat pada Bab 3–5.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi derajat simpul dalam model graf modern</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ulang derajat keempat simpul K_B dan mengujinya memakai pohon keputusan Bab 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan ketidakmungkinan masalah jembatan Königsberg secara ringkas dalam format bukti teori graf modern.</p>
  <h4>Poin bahasan</h4><p>Tabel derajat A, B, C, D; pengecekan jumlah derajat = 14 = 2|E|; alasan |V_odd| = 4 melanggar batas Euler maupun semi-Euler.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan derajat multigraf K_B adalah (deg(A), deg(B), deg(C), deg(D)) = (5, 3, 3, 3) dengan |V_odd| = 4. (Rujukan: Euler (1736/1741), Biggs et al. (1976)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek Lemma Jabat Tangan: 5 + 3 + 3 + 3 = 14 = 2 * 7 (konsisten). Cek Teorema Bab 3 &amp; 4: karena |V_odd| = 4 != 0 dan 4 != 2, K_B tidak memiliki sirkuit Euler maupun jejak Euler terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Sekalipun semua pejalan kaki mencoba memulai dari pulau utama A (derajat tertinggi 5), masih tersisa 3 simpul ganjil (B, C, D), sehingga paling sedikit dua goresan terpisah (k = 4/2 = 2) diperlukan untuk melintasi seluruh jembatan tepat sekali. Latihan: tuliskan dua jejak saling lepas sisi yang bersama-sama menutupi seluruh 7 jembatan K_B.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan arus lalu lintas kendaraan di atas jembatan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung teorema penutup minimum |V_odd|/2 jejak dari Bab 5 Subbab B.</p>
  </details>
  <details>
  <summary><h3>D. Modifikasi jembatan agar menjadi semi-Eulerian atau Eulerian</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perubahan topologi minimum — menambah atau meruntuhkan jembatan — agar rute Euler menjadi mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan semua cara menambahkan satu jembatan agar muncul jejak Euler terbuka, serta dua jembatan agar muncul sirkuit tertutup.</p>
  <h4>Poin bahasan</h4><p>Penambahan 1 jembatan antara dua simpul ganjil (menghasilkan |V_odd|=2); penghapusan 1 jembatan (menghasilkan |V_odd|=2); penambahan 2 jembatan (menghasilkan |V_odd|=0); kondisi historis Kaliningrad modern.</p>
  <h4>Definisi &amp; notasi</h4><p>Augmentasi minimum ke semi-Eulerian mengubah 2 simpul ganjil menjadi genap; augmentasi ke Eulerian mengubah keempat simpul ganjil menjadi genap. (Rujukan: Euler (1736/1741), Biggs et al. (1976)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menambah satu sisi di antara pasangan {B, C} mengubah derajat menjadi (5, 4, 4, 3), menyisakan ujung ganjil A dan D (semi-Eulerian). Menambah dua jembatan saling lepas pasangan (misal B–C dan A–D) menghasilkan derajat (6, 4, 4, 4) yang seluruhnya genap (Eulerian). Menghapus satu jembatan di antara dua wilayah juga menyisakan |V_odd|=2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menambah 1 jembatan baru e_8 antara B dan C, jejak terbuka yang valid adalah (A, B, A, C, A, D, B, e_8, C, D). Latihan: verifikasi perubahan derajat bila 1 jembatan dari A ke B diruntuhkan, lalu susun satu jejak Euler terbuka yang sah pada graf tersisa.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji perubahan jumlah sisi tanpa mempertimbangkan biaya konstruksi sipil jembatan (ranah Teknik Sipil).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kasus klasik Königsberg dengan konsep eulerisasi pada Bab 5 dan Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Warisan Königsberg dan kelahiran teori graf</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan masalah Königsberg pada peta perkembangan matematika menuju topologi dan optimasi jaringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa masalah tujuh jembatan dianggap artikel pertama teori graf sekaligus membedakannya dari rumus polihedron Euler.</p>
  <h4>Poin bahasan</h4><p>Karya E53 (1736/1741) sebagai awal teori graf; perbedaan topik dari rumus planar V-E+F=2 (E230/E231, 1752) di Buku 22; jembatan ke teori modern termasuk Hierholzer (1873) dan Edmonds &amp; Johnson (1973).</p>
  <h4>Definisi &amp; notasi</h4><p>Geometria situs (geometri posisi) adalah istilah awal Euler untuk sifat-sifat ruang yang tidak bergantung pada pengukuran panjang atau sudut. (Rujukan: Euler (1736/1741), Biggs et al. (1976)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Timeline verifikasi: 1736 Euler mempresentasikan E53 (terbit 1741); 1873 Hierholzer membuktikan konvers; 1883 Fleury menyusun algoritma penghindaran jembatan; 1962 Kwan Mei-Ko merumuskan masalah tukang pos Tiongkok; 1973 Edmonds &amp; Johnson menyelesaikannya secara polinomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan terhitung: pada multigraf jembatan Königsberg K_B, barisan derajatnya (5, 3, 3, 3) berjumlah 14 = 2 × 7 dengan |V_odd| = 4 (gagal memiliki jejak maupun sirkuit Euler); sedangkan pada graf amplop 5 simpul, barisan derajatnya (3, 3, 4, 4, 2) berjumlah 16 = 2 × 8 dengan |V_odd| = 2 (semi-Eulerian, sah dari satu simpul ganjil ke simpul ganjil lainnya). Sebagai pembeda tambahan terhadap rumus polihedron Euler (E230/E231, 1752) di Buku 22, graf sederhana planar K_4 memenuhi V − E + F = 4 − 6 + 4 = 2 meskipun K_4 tidak Eulerian (semua derajat 3). Latihan analitis: bandingkan kembali K_B dengan graf kupu-kupu (derajat 4, 2, 2, 2, 2) berdasarkan jumlah derajat dan |V_odd|, lalu jelaskan perbedaan topik E53 dari rumus polihedron planar (Biggs et al., 1976).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rumus polihedron Euler dan graf planar secara formal berada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup studi historis dan menjadi transisi ke perluasan modern graf berarah di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira Euler menemukan masalah jembatan sekaligus membuktikan teorema penuh termasuk arah cukup dan rumus V-E+F=2 dalam satu makalah yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Jalur dan Sirkuit Euler pada Graf Berarah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan teori Euler ke digraf (graf berarah) D = (V, A). Syarat derajat genap digantikan oleh keseimbangan derajat masuk dan keluar, serta syarat konektivitas diperketat menjadi keterhubungan kuat pada subgraf bersisi.</p>
  <details>
  <summary><h3>A. Derajat masuk, derajat keluar, dan teorema sirkuit berarah</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat perlu dan cukup keberadaan sirkuit Euler pada graf berarah (digraf).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji eksistensi sirkuit Euler pada digraf hingga dengan memeriksa keseimbangan derajat dan keterhubungan kuat.</p>
  <h4>Poin bahasan</h4><p>Notasi digraf D = (V, A), in-degree deg^-(v), out-degree deg^+(v); lemma jabat tangan berarah sum deg^-(v) = sum deg^+(v) = |A|; syarat konektivitas kuat (strongly connected) pada D_e.</p>
  <h4>Definisi &amp; notasi</h4><p>Subgraf bersisi D_e memuat semua simpul dengan deg^-(v) + deg^+(v) &gt; 0. Digraf disebut Eulerian bila memuat sirkuit berarah yang melintasi setiap busur di A tepat sekali. (Rujukan: van Aardenne-Ehrenfest &amp; de Bruijn (1951), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema (Bondy &amp; Murty, 2008): digraf D memiliki sirkuit Euler iff (1) D_e terhubung kuat (setara dengan terhubung lemah selama syarat (2) terpenuhi!), dan (2) deg^-(v) = deg^+(v) untuk setiap v in V.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada digraf berarah tiga simpul dengan busur (1-&gt;2, 2-&gt;3, 3-&gt;1), tiap simpul memiliki deg^- = deg^+ = 1 dan D_e terhubung kuat, sehingga Eulerian. Sebaliknya, dua siklus berarah disjoin (1-&gt;2-&gt;1) dan (3-&gt;4-&gt;3) memiliki deg^- = deg^+ = 1 di semua simpul tetapi tidak terhubung lemah sehingga gagal. Latihan: buktikan bahwa pada digraf terhubung lemah dengan deg^- = deg^+ di semua simpul, D pasti terhubung kuat.</p>
  <h4>Batas Cakupan</h4><p>Algoritma Tarjan/Kosaraju untuk mencari komponen terhubung kuat tidak diturunkan rinci di sini (ranah Buku 19 dan Rumpun 05).</p>
  <h4>Keterkaitan</h4><p>Mengadaptasi Teorema Euler–Hierholzer Bab 3 ke lingkungan busur satu arah.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan digraf Eulerian hanya karena total derajat tak berarah deg^-(v)+deg^+(v) bernilai genap di setiap simpul.</p>
  </details>
  <details>
  <summary><h3>B. Syarat jejak Euler terbuka pada graf berarah</h3></summary>
  <p><strong>Catatan:</strong> Menentukan keseimbangan asimetris yang mengizinkan penelusuran satu arah dari satu simpul sumber ke satu simpul tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji dan mengonstruksi jejak Euler terbuka pada digraf semi-Eulerian.</p>
  <h4>Poin bahasan</h4><p>Pasangan unik simpul awal s (out = in + 1) dan akhir t (in = out + 1); syarat seimbang bagi semua simpul lain; pengecekan konektivitas lemah pada graf dasar tak berarah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jejak Euler berarah terbuka adalah urutan (v_0, a_1, v_1, ..., a_m, v_m) dengan v_0 != v_m yang memakai setiap busur a in A tepat sekali searah panahnya. (Rujukan: van Aardenne-Ehrenfest &amp; de Bruijn (1951), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema: digraf D memiliki jejak Euler terbuka dari s ke t iff (1) graf dasar tak berarah D_e terhubung lemah; (2) deg^+(s) - deg^-(s) = 1; (3) deg^-(t) - deg^+(t) = 1; dan (4) deg^+(v) = deg^-(v) untuk semua v != s, t. Bukti dilakukan dengan menambah satu busur bantu a* = (t -&gt; s) untuk memperoleh digraf Eulerian lalu menghapus a*.</p>
  <h4>Contoh &amp; latihan</h4><p>Digraf dengan busur (a-&gt;b, b-&gt;c, c-&gt;b, b-&gt;d) memiliki: a(0,1), b(2,2), c(1,1), d(1,0). Karena s=a (out-in=1), t=d (in-out=1), sisanya seimbang, dan graf dasarnya terhubung lemah, maka ada jejak Euler (a,b,c,b,d). Latihan: uji digraf dengan busur (a-&gt;b, b-&gt;c, a-&gt;c) — tentukan mana s dan mana t.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas digraf tak hingga (infinite digraphs).</p>
  <h4>Keterkaitan</h4><p>Menyambung teknik penambahan sisi bantu Bab 4 ke kasus berarah.</p>
  </details>
  <details>
  <summary><h3>C. Adaptasi algoritma Hierholzer untuk digraf</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan algoritma tumpukan linear O(|V|+|A|) pada graf berarah tanpa perlu pengecekan jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjalankan Hierholzer berarah dengan tumpukan dan memahami alasan tidak adanya variasi arah busur.</p>
  <h4>Poin bahasan</h4><p>Penggunaan daftar ketetanggaan keluar (out-adjacency list); tidak perlunya array edge_used karena setiap busur hanya berada di satu daftar keluar; kompleksitas O(|V|+|A|).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada representasi out-list, busur a = (u -&gt; v) hanya disimpan di out_adj[u]. Ketika diambil lewat pop/iterator, a otomatis habis dan tak dapat diakses ulang. (Rujukan: van Aardenne-Ehrenfest &amp; de Bruijn (1951), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: mulai tumpukan S dengan simpul awal s; saat u = top(S) masih punya busur keluar belum terpakai ke v, majukan iterator dan push v ke S; bila habis, pop u dari S dan append ke L; setelah S kosong, balik daftar L.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada digraf Eulerian {1-&gt;2, 2-&gt;3, 3-&gt;1, 1-&gt;4, 4-&gt;1}, mulai di 1: jalur pertama ke 2-3-1, lalu dari 1 masih ada busur ke 4-1. Stack melakukan pop berurutan dari belakang menghasilkan kebalikan L = [1, 2, 3, 1, 4, 1]. Latihan: telusuri algoritma pada digraf 4 simpul dengan 6 busur (1-&gt;2, 2-&gt;3, 3-&gt;4, 4-&gt;1, 1-&gt;3, 3-&gt;1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas algoritma pencetakan seluruh sirkuit Euler sekaligus (kompleksitas eksponensial terhadap |A|).</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan versi tak berarah dari Bab 6 Subbab C–D ke lingkungan berarah.</p>
  </details>
  <details>
  <summary><h3>D. Graf de Bruijn dan barisan siklis biner</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan keluarga digraf Eulerian terkenal yang dipakai dalam kombinatorika dan bioinformatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membangun graf de Bruijn B(k, m) dan menggunakan sirkuit Euler-nya untuk membentuk barisan de Bruijn.</p>
  <h4>Poin bahasan</h4><p>Simpul berupa kata panjang m-1 atas alfabet k-simbol; busur berupa kata panjang m; bukti B(k, m) selalu Eulerian; rujukan van Aardenne-Ehrenfest &amp; de Bruijn (1951).</p>
  <h4>Definisi &amp; notasi</h4><p>Graf de Bruijn B(2, m) atas alfabet {0, 1} memiliki 2^{m-1} simpul dan 2^m busur; terdapat busur dari u ke v bila sufiks m-2 bit dari u sama dengan prefiks m-2 bit dari v. (Rujukan: van Aardenne-Ehrenfest &amp; de Bruijn (1951), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap simpul u di B(k, m) memiliki tepat k busur keluar (menambah satu simbol di kanan) dan tepat k busur masuk (menambah satu simbol di kiri), sehingga deg^+(u) = deg^-(u) = k. Graf juga terhubung kuat (menggeser bit satu per satu dapat mencapai sembarang kata lain dalam m-1 langkah), maka B(k, m) selalu Eulerian.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk B(2, 3) (simpul 2-bit: 00, 01, 10, 11; 8 busur 3-bit), satu sirkuit Euler melintasi 00 -&gt; 00 -&gt; 01 -&gt; 11 -&gt; 11 -&gt; 10 -&gt; 01 -&gt; 10 -&gt; 00 menghasilkan barisan de Bruijn siklis 00011101 yang memuat seluruh 8 kemungkinan subkata 3-bit tepat sekali. Latihan: susun satu barisan de Bruijn B(2, 2) berpanjang 4.</p>
  <h4>Batas Cakupan</h4><p>Penerapan lanjutan de Bruijn untuk genom panjang dipelajari terfokus pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kegunaan nyata teori sirkuit Euler berarah dan membuka pemahaman pencacahan BEST pada Subbab E.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Teorema BEST untuk mencacah sirkuit Euler berarah</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumus terkenal BEST (de Bruijn, van Aardenne-Ehrenfest, Smith, Tutte) yang menghitung jumlah tepat sirkuit Euler pada digraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menggunakan rumus BEST pada digraf Eulerian berorde kecil menggunakan jumlah pohon rentang berakar.</p>
  <h4>Poin bahasan</h4><p>Nama BEST (1951); konsep arborescence (in-tree) berakar di v; faktor faktorial derajat keluar (deg^+(u) - 1)!; hubungan dengan kofaktor matriks Laplacian berarah.</p>
  <h4>Definisi &amp; notasi</h4><p>t_w(D) adalah banyaknya pohon rentang berarah (arborescence) yang seluruh lintasan busurnya mengarah menuju akar w in V. (Rujukan: van Aardenne-Ehrenfest &amp; de Bruijn (1951), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema BEST (van Aardenne-Ehrenfest &amp; de Bruijn, 1951): pada digraf Eulerian terhubung kuat D, banyaknya sirkuit Euler berbeda (hingga rotasi siklis) adalah ec(D) = t_w(D) * prod_{v in V} (deg^+(v) - 1)!, dan nilainya independen dari pilihan akar w.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk digraf kupu-kupu berarah (simpul pusat 1 dengan dua siklus 1-&gt;2-&gt;1 dan 1-&gt;3-&gt;1; deg^+(1)=2, deg^+(2)=1, deg^+(3)=1), t_1(D) = 1 (satu-satunya pohon masuk ke 1 ialah 2-&gt;1 dan 3-&gt;1). Maka ec(D) = 1 * (2-1)! * (1-1)! * (1-1)! = 1 sirkuit unik. Latihan: hitung ec(B(2,2)) dengan menggambar pohon masuk berakar di simpul 0.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap teorema matriks-pohon Tutte (Matrix-Tree Theorem) berada di ranah teori pohon (Rumpun 05).</p>
  <h4>Keterkaitan</h4><p>Menjawab batas pencacahan yang ditunda dari Bab 2 dan melengkapi teori digraf Eulerian.</p>
  </details>
  <details>
  <summary><h3>F. Kesesuaian orientasi Eulerian pada graf tak berarah genap</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan hasil balik menarik: setiap graf tak berarah genap selalu dapat diberi arah panah sehingga menjadi digraf Eulerian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengorientasikan sisi-sisi graf tak berarah Eulerian agar setiap simpul memiliki deg^- sama dengan deg^+.</p>
  <h4>Poin bahasan</h4><p>Orientasi sirkuit tunggal dari awal ke akhir; sifat otomatis keseimbangan dan konektivitas kuat; rujukan Bondy &amp; Murty (2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Orientasi Eulerian dari graf tak berarah G adalah pemberian arah pada setiap sisi e in E sehingga digraf D yang dihasilkan bersifat Eulerian. (Rujukan: van Aardenne-Ehrenfest &amp; de Bruijn (1951), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika G adalah graf tak berarah genap terhubung, ambil sirkuit Euler C = (v_0, e_1, v_1, ..., e_m, v_0) dan arahkan setiap e_i dari v_{i-1} ke v_i. Hasilnya D pasti memenuhi deg^-(v) = deg^+(v) = deg_G(v)/2 untuk semua v dan terhubung kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Orientasikan graf siklus C_4 = (1,2,3,4,1) searah jarum jam menjadi (1-&gt;2, 2-&gt;3, 3-&gt;4, 4-&gt;1); setiap simpul mempunyai deg^-=deg^+=1. Untuk K_5, ikuti satu sirkuit Euler sepanjang 10 sisi dan tandai panah berurutan untuk memperoleh turnamen Eulerian reguler berderajat masuk/keluar 2. Latihan: berikan orientasi Eulerian pada graf kupu-kupu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas orientasi asiklik (DAG) yang berlawanan sifat dengan keberadaan sirkuit.</p>
  <h4>Keterkaitan</h4><p>Menyambung dua dunia (tak berarah Bab 3 dan berarah Bab 8) dalam satu prosedur sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Jalur Euler pada Peta Jalan dan Jaringan Kota</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori abstrak graf ke pemodelan peta jalan perkotaan: jalan dua arah, jalan satu arah (campuran), jalan buntu, dan strategi merapikan jaringan agar efisien dilalui.</p>
  <details>
  <summary><h3>A. Konversi peta jalan menjadi graf multigraf perkotaan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan pemodelan persimpangan sebagai simpul dan ruas jalan sebagai sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memodelkan peta blok kota kecil menjadi graf dengan simpul persimpangan dan sisi segmen jalan secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Persimpangan &amp; ujung jalan buntu sebagai simpul; ruas antar-persimpangan sebagai sisi; penanganan jalan kembar/lingkar (multigraf/loop); jalan layang tanpa pertemuan bukan simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf jalan G_J = (V, E) memetakan simpul v untuk setiap persimpangan fisik dan sisi e untuk setiap segmen jalan yang tidak terpotong persimpangan lain. (Rujukan: Edmonds &amp; Johnson (1973), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan validasi pemodelan: derajat simpul v sama dengan jumlah lengan jalan yang bertemu di persimpangan v. Persimpangan T selalu berderajat 3 (ganjil); persimpangan empat berderajat 4 (genap); ujung jalan buntu (cul-de-sac) berderajat 1 (ganjil).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lingkungan berisi 2 blok persegi panjang berdampingan (grid 2x3: 6 persimpangan) memiliki 2 persimpangan T (derajat 3) dan 4 sudut (derajat 2). Karena |V_odd| = 2, seluruh jalan lingkungan tersebut dapat disusuri tepat sekali tanpa mengulang ruas (mulai di satu T, berakhir di T lain). Latihan: modelkan peta perumahan berbentuk angka 8 dengan satu jalan buntu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas atribut GIS, lebar jalan, maupun lampu lalu lintas.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori Bab 1–5 ke aplikasi praktis Bab 9–10.</p>
  </details>
  <details>
  <summary><h3>B. Dampak jalan buntu dan persimpangan T pada paritas derajat</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa desain jalan raya perumahan sering gagal memiliki sirkuit Euler murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat segera menghitung batas bawah pengulangan jalan dari banyaknya ujung jalan buntu dan simpang T di suatu kawasan.</p>
  <h4>Poin bahasan</h4><p>Setiap jalan buntu (deg=1) dan simpang T (deg=3) selalu menyumbang ke V_odd; dampak jembatan tunggal antar kawasan; aturan paritas genap total.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpul pengganggu Eulerian pada peta jalan ialah himpunan seluruh simpang berderajat ganjil (umumnya simpang T, simpang lima, dan ujung buntu). (Rujukan: Edmonds &amp; Johnson (1973), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sebuah kawasan jalan mempunyai b ujung buntu dan t simpang T (serta tanpa simpang 5+), maka |V_odd| = b + t (wajib genap menurut Lemma Jabat Tangan). Bila b + t &gt;= 4, kendaraan wajib mengulang minimal (b + t)/2 segmen (lebih besar bila pasangan dipisah jarak jauh), atau minimal b ruas pada jalan buntu karena kendaraan wajib masuk-keluar lewat ruas buntu yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Kawasan perumahan dengan 4 jalan buntu yang keluar dari satu koridor lurus memiliki b=4 ujung buntu dan t=4 simpang T (|V_odd|=8). Setiap jalan buntu pasti dilalui pulang-pergi (duplikasi 4 ruas buntu). Latihan: gambarkan peta 3x2 blok dengan 1 jalan buntu tambahan dan hitung |V_odd|.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung penjadwalan jam sibuk atau aturan larangan belok kanan (turn penalties).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input untuk perencanaan rute penyapu jalan di Bab 10 dan tukang pos di Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Penanganan jalan satu arah dan pengenalan graf campuran</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan situasi ketika peta kota menggabungkan jalan satu arah (busur) dan dua arah (sisi tak berarah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi kapan model berubah menjadi graf campuran (mixed graph) serta membedakan kasus murni berarah vs campuran.</p>
  <h4>Poin bahasan</h4><p>Konversi ruas dua arah menjadi pasangan dua busur berlawanan bila pembersihan wajib per lajur; kondisi keseimbangan pada graf campuran (mixed Eulerian graph); kompleksitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf campuran M = (V, E, A) memuat himpunan sisi tak berarah E dan himpunan busur berarah A sekaligus. (Rujukan: Edmonds &amp; Johnson (1973), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila setiap jalan dua arah diperlakukan sebagai dua lintasan terpisah (satu maju, satu mundur, misal penyapuan dua sisi jalan), M berubah menjadi digraf murni dan syarat Bab 8 berlaku langsung. Untuk M campuran sejati (tiap ruas dua arah cukup dilalui sekali), teorema Edmonds–Johnson (1973) mensyaratkan setiap simpul berderajat total genap dan setiap potongan S memenuhi kondisi keseimbangan aliran busur.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah simpang terhubung ke 1 jalan masuk satu arah, 1 jalan keluar satu arah, dan 1 jalan dua arah. Derajat total = 3 (ganjil), sehingga sirkuit Euler mustahil. Jika jalan dua arah itu dipecah menjadi 2 busur berlawanan (lajur kiri dan kanan), maka deg^-=2 dan deg^+=2 (seimbang). Latihan: analisis sebuah blok kota yang keempat jalannya satu arah melingkar searah jarum jam dengan satu jalan potong dua arah.</p>
  <h4>Batas Cakupan</h4><p>Algoritma aliran jaringan (max-flow) untuk menguji kondisi potongan graf campuran tingkat lanjut tidak dijabarkan rinci di sini.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan graf tak berarah (Bab 3) dan graf berarah (Bab 8) dalam skenario nyata.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus kawasan perumahan dengan jalan berulang minimum</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan satu perhitungan pemodelan peta 8 persimpangan hingga terbentuk rute Eulerian hasil eulerisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan, mengecek derajat, memilih pasangan duplikasi sisi terpendek, dan menuliskan sirkuit lengkap pada peta mini.</p>
  <h4>Poin bahasan</h4><p>Langkah: daftar simpul/sisi -&gt; cek V_odd -&gt; pasangkan V_odd via lintasan terpendek -&gt; duplikasi sisi -&gt; jalankan Hierholzer.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisa jarak mati (deadhead distance) adalah total panjang segmen jalan yang dilalui ulang tanpa tujuan pelayanan baru. (Rujukan: Edmonds &amp; Johnson (1973), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Panjang tur total = sum_{e in E} w(e) + sum_{e in E_dup} w(e). Untuk meminimalkan panjang tur, kita harus meminimalkan total bobot himpunan sisi duplikat E_dup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada peta grid 2x3 (6 simpul: u1,u2,u3 baris atas; v1,v2,v3 baris bawah; jarak horizontal 100 m, vertikal 80 m), hanya u2 dan v2 yang berderajat 3 (ganjil). Lintasan terpendek antara u2 dan v2 ialah sisi vertikal langsung sepanjang 80 m. Menggandakan sisi u2-v2 menambah deadhead tepat 80 m dan menghasilkan total panjang jaringan 4 × 100 m (horizontal) + 3 × 80 m (vertikal) = 640 m, sehingga total tur optimal = 640 + 80 = 720 m. Latihan: ulangi jika jalan vertikal u2-v2 sedang ditutup (hitung jarak terpendek lewat u1-v1 atau u3-v3).</p>
  <h4>Batas Cakupan</h4><p>Kasus dengan 4+ simpul ganjil dan jarak bobot berbeda memerlukan teori pencocokan bobot minimum (Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menerapkan eulerisasi tanpa bobot (Bab 5) menuju perumusan penuh Chinese Postman Problem (Bab 15).</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh gangguan sementara: penutupan ruas dan perbaikan jalan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perubahan status Eulerian pada jaringan jalan ketika satu atau beberapa ruas ditutup sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak penutupan ruas terhadap keterhubungan dan jumlah simpul ganjil pada rute layanan kota.</p>
  <h4>Poin bahasan</h4><p>Penutupan 1 ruas pada jaringan Eulerian -&gt; semi-Eulerian; penutupan jembatan -&gt; terbelah menjadi dua zona; penyesuaian titik mulai kendaraan.</p>
  <h4>Definisi &amp; notasi</h4><p>Subgraf gangguan G' = G - F dihasilkan dengan menghapus himpunan ruas tertutup F subset E. (Rujukan: Edmonds &amp; Johnson (1973), Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika G Eulerian dan satu ruas e = xy ditutup tanpa memutus graf, maka derajat x dan y turun 1 menjadi ganjil sementara simpul lain tetap genap: G - e menjadi semi-Eulerian dengan ujung wajib x dan y. Bila e adalah jembatan, terbentuk 2 komponen terpisah yang harus dilayani secara independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Jaringan taman melingkar C_6 (Eulerian, mulai di gerbang mana saja). Jika 1 segmen ditutup untuk pengecatan, jaringan menjadi lintasan P_6 (semi-Eulerian) sehingga petugas harus mulai dan selesai tepat di kedua sisi barikade. Latihan: analisis dampak penutupan dua segmen yang saling bertemu di satu simpang vs dua segmen yang saling lepas pada graf C_6.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kepadatan dinamis atau kemacetan stokastik.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat operasi penghapusan sisi di Bab 2 Subbab D ke konteks aplikasi nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sirkuit Euler untuk Rute Penyapuan, Inspeksi, dan Aplikasi Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aplikasi berbasis penjelajahan sisi tepat sekali: penyapuan jalan kota, inspeksi jaringan utilitas, pemotongan laser CNC, serta perakitan fragmen DNA melalui graf de Bruijn menurut Pevzner, Tang, dan Waterman (2001).</p>
  <details>
  <summary><h3>A. Perancangan rute penyapu jalan dan kendaraan pengumpul sampah</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kebutuhan operasional kendaraan yang harus membersihkan kedua sisi atau satu poros jalan sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan kapan rute penyapuan dimodelkan sebagai graf tak berarah (1 lintasan/ruas) vs graf berarah (2 lintasan berlawanan/ruas).</p>
  <h4>Poin bahasan</h4><p>Model satu-pass untuk jalan sempit vs dua-pass (tepi kiri &amp; kanan) untuk jalan arteri; syarat kapasitas truk; kembalinya kendaraan ke depot.</p>
  <h4>Definisi &amp; notasi</h4><p>Depot w_0 adalah simpul pangkal tempat kendaraan wajib berangkat dan kembali, sehingga menuntut sirkuit tertutup (bukan jejak terbuka). (Rujukan: Pevzner et al. (2001), Kwan (1962), Edmonds &amp; Johnson (1973)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada model dua-pass di mana setiap ruas dua arah e={u,v} dipecah menjadi busur (u-&gt;v) dan (v-&gt;u), setiap simpul otomatis memenuhi deg^-(v) = deg^+(v). Karena jaringan kota terhubung, digraf yang dihasilkan pasti Eulerian tanpa perlu duplikasi tambahan!</p>
  <h4>Contoh &amp; latihan</h4><p>Koridor berbentuk pohon bintang K_{1,3} (pusat c dan 3 ujung buntu x,y,z). Secara tak berarah ia punya 4 simpul ganjil (bukan Eulerian). Dalam model penyapuan dua sisi jalan (berarah), tiap cabang punya busur masuk dan keluar sehingga deg^-(c)=deg^+(c)=3 dan deg^-(daun)=deg^+(daun)=1 -&gt; langsung punya sirkuit Euler mulai dan kembali di depot c. Latihan: tuliskan sirkuit penyapuan dua sisi untuk K_{1,3}.</p>
  <h4>Batas Cakupan</h4><p>Pembatasan kapasitas tangki truk (Capacitated Arc Routing Problem / CARP) bersifat NP-hard dan di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung model digraf Bab 8 dan pemetaan peta jalan Bab 9.</p>
  </details>
  <details>
  <summary><h3>B. Inspeksi jaringan pipa, kabel listrik, dan jembatan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jejak Euler untuk menjamin seluruh segmen fisik diperiksa tepat satu kali tanpa membuang jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merancang jadwal inspeksi segmen utilitas memakai dekomposisi k-jejak ketika beberapa teknisi dikerahkan bersama.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan teorema partisi |V_odd|/2 jejak untuk pembagian kerja multi-teknisi; inspeksi drone pada jalur transmisi; pengecekan kelengkapan berbasis jumlah segmen.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika k teknisi boleh mulai dan berakhir di stasiun berbeda tanpa wajib kembali ke pangkal, maka partisi menjadi k jejak Euler saling lepas sisi memberikan cakupan 100% dengan nol pengulangan. (Rujukan: Pevzner et al. (2001), Kwan (1962), Edmonds &amp; Johnson (1973)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk jaringan utilitas terhubung G dengan |V_odd| = 2k, jumlah minimum teknisi yang menjamin nol jarak mati (zero deadhead) tanpa penambahan sisi adalah k. Jika hanya tersedia 1 teknisi dan wajib kembali ke pangkal, minimal diperlukan eulerisasi (Bab 5 &amp; 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Jaringan pipa berbentuk K_4 (4 simpul katup, 6 segmen pipa; setiap simpul berderajat 3, jadi |V_odd|=4). Satu teknisi tidak dapat memeriksa seluruh 6 segmen tanpa mengulang. Dengan 2 teknisi, segmen terbagi pas: Teknisi 1 menelusuri (1-2-3-1-4) (4 segmen) dan Teknisi 2 menelusuri (2-4-3) (2 segmen), nol pengulangan. Latihan: bagi graf grid 3x3 (|V_odd|=4) menjadi 2 jejak bagi 2 inspektur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar keselamatan tegangan tinggi atau metode pengujian tak merusak (ranah Kelistrikan &amp; Teknik Mesin).</p>
  <h4>Keterkaitan</h4><p>Menerapkan teorema dekomposisi Bab 5 Subbab B secara operasional.</p>
  </details>
  <details>
  <summary><h3>C. Jalur alat potong laser dan penggambaran plotter</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan urutan pemotongan pola 2D agar jumlah pengangkatan kepala potong (pen-up travel) minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan pola garis 2D sebagai graf planar-sisi dan meminimalkan gerakan non-potong memakai teori Euler.</p>
  <h4>Poin bahasan</h4><p>Segmen garis potong sebagai sisi; titik pertemuan sebagai simpul; pengangkatan kepala potong (pen-up) setara berpindah antar jejak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah minimum pengangkatan kepala potong dari suatu pola garis terhubung dengan 2k simpul ganjil adalah k-1 kali (k jejak potong). (Rujukan: Pevzner et al. (2001), Kwan (1962), Edmonds &amp; Johnson (1973)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila graf pola terdiri dari c komponen bersisi dan komponen ke-i memiliki 2k_i simpul ganjil, total goresan potong minimum adalah T = sum_{i=1}^c max(1, k_i), sehingga jumlah perpindahan pen-up minimum adalah T - 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pola desain berisi satu kotak berdiagonal penuh (K_4: k_1=2) dan satu segitiga terpisah (C_3: k_2=0). Total goresan = max(1,2) + max(1,0) = 3 goresan potong dengan minimal 2 kali pengangkatan kepala plotter. Latihan: hitung minimum pengangkatan pena untuk menggambar dua graf amplop terpisah.</p>
  <h4>Batas Cakupan</h4><p>Optimasi urutan terbang non-potong (traveling salesman di antara titik akhir jejak) termasuk ranah Hamilton (Buku 21).</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat multi-komponen Bab 1 dan Bab 5 ke aplikasi manufaktur sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Perakitan fragmen DNA melalui jalur Euler pada graf de Bruijn</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan terobosan bioinformatika Pevzner, Tang, dan Waterman (2001) yang mengubah perakitan genom dari Hamilton (NP-complete) menjadi Euler (linear).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun ulang string DNA pendek dari daftar k-mer dengan membangun graf de Bruijn dan mencari jejak Euler berarah.</p>
  <h4>Poin bahasan</h4><p>Pemecahan bacaan DNA (reads) menjadi k-mer; simpul berupa (k-1)-mer dan busur berupa k-mer; keunggulan komputasional dibanding pendekatan overlap-layout-consensus (Hamilton); rujukan Pevzner et al. (2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum k-mer adalah multihimpunan seluruh subkata berpanjang k dari urutan genom S. Graf de Bruijn D_k memiliki busur (x -&gt; y) untuk setiap k-mer dengan prefiks (k-1) berupa x dan sufiks (k-1) berupa y. (Rujukan: Pevzner et al. (2001), Kwan (1962), Edmonds &amp; Johnson (1973)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tidak ada kesalahan sekuensing, sekuens DNA asli bersesuaian langsung dengan satu jejak Euler berarah pada D_k, yang dapat ditemukan dalam waktu linear O(|A|) menggunakan algoritma Hierholzer (Bab 8). Ini menghindari kesulitan NP-complete masalah jalur Hamilton.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan 4-mer: {ATGC, TGCA, GCAT, CATG, ATGG}. Bentuk busur 3-mer-&gt;3-mer: ATG-&gt;TGC, TGC-&gt;GCA, GCA-&gt;CAT, CAT-&gt;ATG, ATG-&gt;TGG. Periksa derajat: TGC(1,1), GCA(1,1), CAT(1,1), ATG(1,2) [s], TGG(1,0) [t]. Jejak Euler: ATG-&gt;TGC-&gt;GCA-&gt;CAT-&gt;ATG-&gt;TGG -&gt; urutan DNA: ATGCATGG. Latihan: rakit ulang string dari daftar 3-mer {AAC, ACA, CAA, AAG, AGA}.</p>
  <h4>Batas Cakupan</h4><p>Penanganan kesalahan pembacaan basa (error correction) dan daerah ulangan panjang (repeats) dalam genom nyata dibahas di bioinformatika lanjut.</p>
  <h4>Keterkaitan</h4><p>Menerapkan graf de Bruijn dan jejak Euler berarah dari Bab 8 Subbab B–D secara nyata.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi batas model Euler pada kasus operasional nyata</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan daftar periksa kendala dunia nyata yang tidak otomatis terakomodasi model Euler murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi kapan model Euler murni cukup dan kapan harus diperluas dengan bobot, arah, atau batasan kapasitas.</p>
  <h4>Poin bahasan</h4><p>Kendala belok di persimpangan; kapasitas kendaraan; jendela waktu; prioritas layanan; perbedaan objektif jumlah sisi vs total jarak/biaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Validitas model adalah sejauh mana asumsi matematika graf (bobot seragam, tanpa kendala simpul/kapasitas) selaras dengan masalah lapangan. (Rujukan: Pevzner et al. (2001), Kwan (1962), Edmonds &amp; Johnson (1973)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan 4 syarat: (1) apakah setiap sisi wajib dilayani tepat sekali? (2) apakah jarak ulang seragam/diukur? (3) apakah terdapat arah satu jalur? (4) apakah ada batas kapasitas atau jam kerja? Bila syarat (2)–(4) aktif, perluas ke CPP, mixed CPP, atau CARP.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengiriman paket kurir e-commerce yang hanya mengunjungi alamat pelanggan tertentu (bukan setiap rumah di tiap jalan), masalah sebenarnya adalah kunjungan simpul (TSP/VRP, terkait Buku 21), bukan perutean sisi Euler. Latihan: klasifikasikan 3 masalah nyata (membaca meteran air tiap rumah, menyapu jalan, inspeksi gardu listrik) ke dalam masalah Euler atau bukan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas algoritma metaheuristik atau pemrograman linier bilangan bulat untuk VRP.</p>
  <h4>Keterkaitan</h4><p>Mencegah penyalahgunaan teori Euler pada masalah berbasis simpul sebelum perbandingan formal di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan model Euler pada masalah pengiriman yang hanya membutuhkan kunjungan ke beberapa titik pelanggan (ranah Hamilton/TSP).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel Ringkasan dan Matriks Keputusan Syarat Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh syarat keberadaan, titik awal, algoritma pilihan, dan kompleksitas dari Bab 1–8 dalam bentuk tabel referensi cepat yang operasional dan bebas ambiguitas.</p>
  <details>
  <summary><h3>A. Tabel komparatif graf tak berarah: Eulerian, semi-Eulerian, gagal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga kategori graf tak berarah berdasarkan konektivitas sisi dan jumlah simpul ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kategori, syarat titik awal/akhir, dan kebutuhan sisi bantu untuk sembarang multigraf tak berarah.</p>
  <h4>Poin bahasan</h4><p>Kolom: Keterhubungan G_e, |V_odd|, Status, Titik awal/akhir wajib, Sisi bantu minimum ke Eulerian; rujukan Bondy &amp; Murty (2008).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel keputusan memetakan pasangan (terhubung_G_e, |V_odd|) ke dalam kelas keluaran tunggal yang saling eksklusif dan menyeluruh. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan lengkap: (Ya, 0) =&gt; Eulerian (sembarang v_0 = v_k); (Ya, 2) =&gt; semi-Eulerian (wajib x != y in V_odd); (Ya, 2k &gt;= 4) =&gt; gagal (butuh k jejak); (Tidak, berapa pun) =&gt; gagal (cek komponen bersisi).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 3 graf sekaligus: K_5 -&gt; (Ya, 0) Eulerian; P_4 -&gt; (Ya, 2) semi-Eulerian; C_3 cup C_3 -&gt; (Tidak, 0) gagal. Latihan: lengkapi baris tabel untuk graf K_{2,4}, K_{2,5}, K_{3,3}, dan graf kupu-kupu.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan simpul terisolasi sebagai komponen penghalang keterhubungan G_e.</p>
  <h4>Keterkaitan</h4><p>Menyintesis hasil pembuktian Bab 3, Bab 4, dan Bab 5 dalam satu matriks.</p>
  </details>
  <details>
  <summary><h3>B. Tabel komparatif graf berarah (digraf)</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan syarat sirkuit dan jejak terbuka untuk graf berarah menggunakan keseimbangan derajat masuk dan keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan syarat konektivitas kuat vs lemah serta nilai selisih deg^+ - deg^- pada digraf.</p>
  <h4>Poin bahasan</h4><p>Tiga kasus digraf: Eulerian (semua selisih 0, terhubung kuat), semi-Eulerian (satu +1, satu -1, sisanya 0, terhubung lemah), dan gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih derajat (net degree/balance) didefinisikan sebagai b(v) = deg^+(v) - deg^-(v). Jumlah seluruh b(v) selalu nol. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Eulerian iff D_e terhubung kuat dan b(v)=0 untuk semua v. Semi-Eulerian iff graf dasar D_e terhubung lemah, ada tepat satu s dengan b(s)=+1, tepat satu t dengan b(t)=-1, dan b(v)=0 lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Digraf 3-simpul siklus (1-&gt;2-&gt;3-&gt;1) memiliki b=(0,0,0) dan terhubung kuat -&gt; Eulerian. Digraf (1-&gt;2, 1-&gt;3, 2-&gt;3) memiliki b=(+2, 0, -2) -&gt; gagal karena ada nilai +2 dan -2. Latihan: tentukan apakah digraf (1-&gt;2, 2-&gt;3, 3-&gt;2, 2-&gt;4) semi-Eulerian atau gagal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup matriks keseimbangan potongan untuk graf campuran sejati.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel tak berarah di Subbab A menggunakan teori Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Matriks kriteria keluarga graf baku</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar rumus cepat untuk mengklasifikasikan C_n, P_n, K_n, K_{m,n}, W_n, dan Q_d tanpa menghitung derajat satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan status Eulerian dan semi-Eulerian keluarga graf parametrik hanya dari nilai parameternya.</p>
  <h4>Poin bahasan</h4><p>Kondisi parameter n, m, d untuk 6 keluarga graf standar; verifikasi kasus batas n=1, n=2, m=1.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi parametrik menyatakan syarat paritas bilangan bulat pada indeks keluarga graf (misal n ganjil vs genap). (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan aturan parameter: C_n (n&gt;=3): selalu Eulerian. P_n (n&gt;=2): selalu semi-Eulerian. K_n: Eulerian iff n ganjil (n&gt;=3); semi-Eulerian iff n=2. K_{m,n}: Eulerian iff m,n genap; semi-Eulerian iff {m,n}={2, ganjil} atau {1,2}. W_n (n&gt;=3): tidak pernah Eulerian maupun semi-Eulerian. Q_d (d&gt;=1): Eulerian iff d genap; semi-Eulerian iff d=1.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek cepat: K_{2,7} memiliki parameter {2, 7 (ganjil)} =&gt; langsung semi-Eulerian. Q_6 memiliki d=6 (genap) =&gt; langsung Eulerian. K_6 memiliki n=6 (genap &gt; 2) =&gt; langsung gagal. Latihan: buktikan mengapa roda W_n (n&gt;=3) selalu gagal (minimal 3 simpul ganjil).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk graf sederhana tanpa sisi paralel atau loop tambahan.</p>
  <h4>Keterkaitan</h4><p>Menyediakan jembatan verifikasi cepat bagi soal-soal Bab 13 dan Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Panduan memilih antara Fleury dan Hierholzer</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kedua algoritma konstruksi berdasarkan kemudahan peragaan manual versus efisiensi komputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih algoritma yang sesuai dengan konteks pengerjaan (ujian kertas vs kode produksi skala besar) disertai alasannya.</p>
  <h4>Poin bahasan</h4><p>Aspek: kompleksitas waktu, kompleksitas ruang, kebutuhan deteksi jembatan, kemudahan trace manual pada graf kecil, dan dukungan digraf. Sumber: Bondy &amp; Murty (2008); Diestel (2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma naif cocok untuk pedagogi graf kecil (|E| &lt;= 12), sedangkan algoritma optimal linear wajib untuk perangkat lunak (Fleury, 1883; Hierholzer, 1873; Bondy &amp; Murty, 2008; Diestel, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fleury: waktu O(|E|^2) naif, ruang O(|V|+|E|), butuh uji jembatan, cocok untuk latihan visual graf kecil. Hierholzer: waktu O(|V|+|E|), ruang O(|V|+|E|), tanpa uji jembatan, cocok untuk semua skala baik tak berarah maupun berarah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk graf dengan 100.000 sisi (perakitan DNA pendek), Fleury naif butuh ~10^{10} operasi (menit/jam), sedangkan Hierholzer hanya ~10^5 operasi (milidetik). Latihan: sebutkan satu kasus di mana Fleury tetap berguna di kelas pengantar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma jembatan dinamis beroverhead konstan tinggi.</p>
  <h4>Keterkaitan</h4><p>Merangkum perbandingan teknis dari Bab 6 dan Bab 8 Subbab C.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa validasi akhir solusi rute</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur audit mandiri agar pembaca tidak pernah mengumpulkan rute yang salah hitung atau melewatkan sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi keabsahan sembarang kandidat sirkuit atau jejak Euler dalam lima pemeriksaan singkat.</p>
  <h4>Poin bahasan</h4><p>Lima cek wajib: (1) panjang rute = |E|+1 simpul, (2) setiap pasangan berurutan adalah sisi valid, (3) nol sisi duplikat, (4) v_0 = v_k untuk sirkuit, (5) seluruh sisi E tercakup.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifier rute Euler bekerja dalam waktu O(|E|) dengan menandai setiap sisi yang muncul pada kandidat jawaban. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema verifikasi: inisialisasi used[e]=false untuk semua e in E; iterasi i=1..k: cek apakah e_i menghubungkan v_{i-1} dan v_i serta used[e_i]==false; set used[e_i]=true. Solusi sah iff loop tuntas, k = |E|, dan (tertutup =&gt; v_0 = v_k).</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat rute (1,2,3,1,4,2) pada graf K_4 (|E|=6) hanya memuat 5 sisi (panjang 6 simpul -&gt; 5 sisi &lt; 6), sehingga langsung ditolak pada cek nomor (1). Latihan: terapkan 5 cek pada kandidat (a,b,c,d,b,e,c,a) untuk graf 5 simpul dengan sisi {ab,bc,cd,db,be,ec,ca}.</p>
  <h4>Batas Cakupan</h4><p>Pengecekan ini hanya memvalidasi jawaban untuk graf tak berbobot murni (bukan optimalitas CPP).</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai alat uji balik wajib pada seluruh soal latihan Bab 13, 14, dan 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum dan Jebakan Pembuktian Euler</h2></summary>
<p><strong>Catatan:</strong> Bab diagnostik ini mengumpulkan enam miskonsepsi paling sering dijumpai pada pembelajaran dan pembuktian teori Euler, lengkap dengan contoh tandingan (counterexample) serta perbaikan langkahnya.</p>
  <details>
  <summary><h3>A. Jebakan mengabaikan keterhubungan graf</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kekeliruan memeriksa daftar derajat saja tanpa memverifikasi konektivitas komponen bersisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi bukti cacat yang melupakan syarat konektivitas serta segera membangun contoh tandingan minimal.</p>
  <h4>Poin bahasan</h4><p>Contoh tandingan C_3 cup C_3 untuk sirkuit dan P_2 cup C_3 untuk jejak terbuka; perbaikan dengan memeriksa komponen G_e sebelum paritas derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan cukup-semu terjadi ketika syarat perlu (paritas derajat) dianggap sudah cukup tanpa menyertakan syarat keterhubungan. (Rujukan: Euler (1736/1741); Hierholzer (1873); Fleury (1883); Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pernyataan keliru: 'Semua deg(v) genap =&gt; G Eulerian.' Perbaikan eksak: 'G_e terhubung DAN semua deg(v) genap =&gt; G Eulerian.'</p>
  <h4>Contoh &amp; latihan</h4><p>Graf G = K_5 ∪ C_4 (9 simpul: lima simpul berderajat 4 dan empat simpul berderajat 2, total 14 sisi) seluruhnya berderajat genap namun tetap bukan Eulerian karena memiliki dua komponen bersisi yang terpisah. Latihan: bangun contoh tandingan graf 5 simpul dengan tepat dua simpul ganjil yang tidak memiliki jejak Euler.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan analisis syarat dasar sebelum algoritma dijalankan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali peringatan dari Bab 3 Subbab D dan Bab 5 Subbab C.</p>
  </details>
  <details>
  <summary><h3>B. Tertukar antara syarat Euler dan syarat Hamilton</h3></summary>
  <p><strong>Catatan:</strong> Membedah kebingungan klasik antara mengunjungi semua sisi tepat sekali versus mengunjungi semua simpul tepat sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan contoh graf yang Eulerian tetapi tidak Hamilton, serta graf yang Hamilton tetapi tidak Eulerian.</p>
  <h4>Poin bahasan</h4><p>Sisi vs simpul; pengulangan simpul yang legal di Euler; ketiadaan karakterisasi derajat sederhana pada Hamilton.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan pembeda adalah graf yang memenuhi tepat satu dari dua sifat (Eulerian XOR Hamilton). (Rujukan: Euler (1736/1741); Hierholzer (1873); Fleury (1883); Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pembeda: jika sebuah graf memuat simpul potong (cut-vertex) yang membagi dua blok bersisi, graf tidak mungkin Hamilton namun tetap bisa Eulerian (contoh kupu-kupu). Sebaliknya, graf reguler berderajat ganjil ber-siklus penuh bersifat Hamilton namun tidak Eulerian.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf kupu-kupu (2 segitiga berbagi 1 simpul) bersifat Eulerian tetapi tidak Hamilton (simpul pusat wajib dilewati dua kali). Graf K_4 (derajat 3) dan kubus Q_3 (derajat 3) bersifat Hamilton tetapi tidak Eulerian. Latihan: klasifikasikan graf Petersen (10 simpul, deg=3) terhadap kedua sifat.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam teorema Dirac dan Ore untuk siklus Hamilton menjadi milik Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar diagnostik sebelum perbandingan sistematis Bab 16.</p>
  </details>
  <details>
  <summary><h3>C. Kekeliruan menghitung kontribusi loop dan sisi sejajar</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki salah hitung derajat pada pseudograf yang memuat sisi melingkar (loop) maupun sisi paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung derajat setiap simpul pada pseudograf tanpa melupakan sumbangan +2 dari setiap loop.</p>
  <h4>Poin bahasan</h4><p>Mengapa 1 loop bernilai 2 (dua ujung insiden); larangan menggabungkan sisi paralel menjadi satu sisi; pelestarian Lemma Jabat Tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pseudograf, deg(v) = (jumlah sisi non-loop yang insiden dengan v) + 2 * (jumlah loop di v). (Rujukan: Euler (1736/1741); Hierholzer (1873); Fleury (1883); Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salah hitung umum: mengira loop menambah derajat +1 sehingga merusak paritas dan menghasilkan jumlah derajat ganjil (melanggar sum deg(v) = 2|E|). Perbaikan: hitung setiap pangkal busur/sisi yang keluar dari lingkaran kecil di sekitar simpul v.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah graf 1 simpul dengan 1 loop memiliki |E|=1 dan deg(v)=2 (genap), sehingga memiliki sirkuit Euler trivial (v, l, v). Jika loop salah dihitung sebagai 1, derajat menjadi ganjil (salah) dan melanggar 1 != 2*1. Latihan: hitung derajat semua simpul pada pseudograf 2 simpul, 1 sisi penghubung, 2 loop di simpul pertama, dan 1 loop di simpul kedua; cek apakah Eulerian atau semi-Eulerian.</p>
  <h4>Batas Cakupan</h4><p>Konvensi matriks adjasensi dengan diagonal bernilai 2 untuk loop dibahas singkat sesuai Buku 18.</p>
  <h4>Keterkaitan</h4><p>Mengamankan akurasi pemodelan multigraf Bab 1 dan Königsberg Bab 7.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan memilih titik awal pada graf semi-Eulerian</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa memulai dari simpul genap pada graf semi-Eulerian selalu menyebabkan jalan buntu prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menunjukkan dengan argumen masuk-keluar titik tepat tempat perjalanan gagal bila dimulai dari simpul berderajat genap.</p>
  <h4>Poin bahasan</h4><p>Trace kegagalan pada graf amplop mulai dari simpul atap e; alasan matematis simpul ganjil wajib menjadi titik awal dan akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan dini terjadi ketika penelusuran mencapai simpul tanpa sisi tersisa padahal masih ada sisi belum terpakai di tempat lain. (Rujukan: Euler (1736/1741); Hierholzer (1873); Fleury (1883); Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika v_0 berderajat genap dan penelusuran berakhir di v_k != v_0, maka baik v_0 (out = in + 1) maupun v_k (in = out + 1) harus ganjil (kontradiksi dengan v_0 genap). Bila berakhir di v_0, v_0 genap maka kedua simpul ganjil x, y akan kekurangan pasangan insidensi sehingga tersisa sisi tak terpakai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf rumah berdiagonal (ujung ganjil a,b deg=3; atap e deg=2), jika mulai dari e: e-c-d-e (kembali ke e), lalu seluruh 5 sisi bagian bawah tidak tercapai; bahkan jika lanjut e-c-a-b-c-d-b-a, sisi ed tidak pernah kembali terpakai tanpa mengulang. Latihan: periksa mengapa starting point Fleury pada P_4 tidak boleh simpul tengah b.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penelusuran ulang (backtracking) menyeluruh karena solusi tepat telah dijamin oleh teori.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kesalahan klasik Bab 4 Subbab B dan inisialisasi Bab 6.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan melanggar aturan jembatan pada Fleury dan salah urut digraf</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit dua bug prosedural tersering: melintasi jembatan terlalu awal dan memakai arah sisi terbalik pada digraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan baris pertama yang salah pada trace algoritma Fleury atau Hierholzer berarah dan memperbaikinya.</p>
  <h4>Poin bahasan</h4><p>Contoh trace Fleury yang gagal karena membakar jembatan; kesalahan memeriksa deg^-+deg^+ genap pada digraf alih-alih deg^- == deg^+.</p>
  <h4>Definisi &amp; notasi</h4><p>Trace cacat ialah urutan langkah algoritma yang melanggar syarat invariansi sehingga gagal menghabiskan seluruh sisi E atau busur A. (Rujukan: Euler (1736/1741); Hierholzer (1873); Fleury (1883); Bondy &amp; Murty (2008)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada Fleury: sebelum menghapus e=uv, verifikasi apakah masih ada jalur u ke v tanpa e. Pada digraf: verifikasi b(v) = deg^+(v) - deg^-(v) untuk setiap simpul, bukan sekadar paritas jumlah deg^+(v) + deg^-(v).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada digraf {1-&gt;2, 2-&gt;3, 1-&gt;3}, derajat total tiap simpul adalah 2 (semua genap!), namun b(1)=+2, b(2)=0, b(3)=-2, sehingga mustahil memiliki sirkuit maupun jejak Euler berarah. Latihan: tunjukkan langkah pertama yang salah bila Fleury pada graf barbel (dua segitiga terhubung satu jembatan) langsung melintasi sisi jembatan sebelum menyelesaikan siklus segitiga pertama.</p>
  <h4>Batas Cakupan</h4><p>Audit bug implementasi bahasa pemrograman spesifik berada di luar fokus matematika buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi latihan audit dan perbaikan pada Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap graf kupu-kupu memiliki jembatan, padahal sisi penghubung antar dua segitiga adalah simpul potong (cut-vertex), bukan sisi jembatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Memeriksa Keberadaan Jalur dan Sirkuit Euler</h2></summary>
<p><strong>Catatan:</strong> Bab latihan diagnostik ini melatih ketepatan klasifikasi graf (Eulerian, semi-Eulerian, atau gagal) dari beragam representasi: daftar sisi, barisan derajat, matriks adjasensi, dan digraf.</p>
  <details>
  <summary><h3>A. Klasifikasi dari daftar sisi dan diagram graf</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca mengekstrak derajat dan konektivitas langsung dari himpunan sisi E.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan status Eulerian, semi-Eulerian, atau gagal dari sembarang daftar sisi multigraf tanpa harus menggambar rapi.</p>
  <h4>Poin bahasan</h4><p>Teknik penghitungan frekuensi label simpul dalam daftar sisi; pemeriksaan keterhubungan via pelacakan komponen; penulisan bukti singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk multigraf yang ditulis sebagai daftar pasangan sisi E, deg(v) sama dengan banyaknya kemunculan label v di seluruh pasangan sisi (loop {v,v} muncul dua kali). (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek jumlah total kemunculan label simpul = 2|E|. Kemudian hitung |V_odd| dan verifikasi bahwa satu DFS mental dari simpul bersisi pertama menjangkau seluruh simpul bersisi lainnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan E = {ab, ac, ad, bc, bd, cd, ae, be}. Hitung frekuensi kemunculan tiap label simpul: a muncul di ab,ac,ad,ae (4); b di ab,bc,bd,be (4); c di ac,bc,cd (3); d di ad,bd,cd (3); e di ae,be (2), dengan jumlah 4+4+3+3+2=16 = 2|E|. G_e terhubung dan |V_odd|=2 (c dan d), maka semi-Eulerian. Latihan: klasifikasikan E = {12, 23, 31, 45, 56, 64, 14} (perhatikan jembatan 14!).</p>
  <h4>Batas Cakupan</h4><p>Soal pada subbab ini tidak meminta daftar urutan penelusuran penuh (ditunda ke Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menerapkan prosedur pohon keputusan Bab 5 dan tabel Bab 11.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi dari matriks adjasensi dan matriks insidensi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembacaan derajat dan konektivitas dari representasi matriks sebagaimana dipelajari pada Buku 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyimpulkan paritas derajat dan status Eulerian langsung dari jumlah baris matriks adjasensi maupun insidensi.</p>
  <h4>Poin bahasan</h4><p>Jumlah baris matriks adjasensi simetris (diagonal bernilai 2 untuk loop); jumlah baris matriks insidensi; deteksi struktur blok-diagonal (tanda graf tak terhubung).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada matriks adjasensi A multigraf tak berarah (diagonal A_{ii} = 2 * jumlah loop di v_i), derajat simpul v_i adalah sum_j A_{ij}. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika matriks A dapat dipermutasi menjadi blok-diagonal dengan dua blok non-nol terpisah, maka G_e tidak terhubung (langsung gagal). Bila terhubung, periksa paritas setiap jumlah baris sum_j A_{ij} (mod 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Misal A berukuran 4x4 dengan baris: [0,1,1,1], [1,0,1,1], [1,1,0,1], [1,1,1,0] (ini K_4). Setiap jumlah baris = 3 (ganjil), sehingga |V_odd|=4 -&gt; gagal. Bila dua diagonal blok berukuran 3x3 berisi K_3 terpisah, semua jumlah baris = 2 (genap) tetapi graf terputus -&gt; gagal. Latihan: uji matriks 4x4 dengan jumlah baris [2,3,3,2] dan pastikan konektivitasnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan nilai eigen matriks adjasensi (ranah Aljabar Linier).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan keterampilan representasi matriks dari Buku 18 ke teori Euler.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi dari barisan derajat dan keterbatasan informasinya</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji apa yang dapat dan tidak dapat disimpulkan hanya dari barisan derajat (degree sequence).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan kapan barisan derajat cukup untuk menolak eksistensi rute Euler versus kapan konektivitas wajib diperiksa tambahan.</p>
  <h4>Poin bahasan</h4><p>Jika |V_odd| &gt;= 4 atau ganjil, penolakan pasti; jika |V_odd| in {0, 2}, apakah ada realisasi terhubung sekaligus realisasi tak terhubung?</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan derajat d = (d_1, ..., d_n) bersifat grafik (graphic) bila terdapat graf yang memiliki barisan derajat tersebut. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Barisan d = (2,2,2,2,2,2) dapat direalisasikan sebagai C_6 (Eulerian) sekaligus sebagai C_3 cup C_3 (bukan Eulerian). Karena itu barisan derajat dengan |V_odd| in {0,2} tidak pernah cukup untuk memastikan Eulerian tanpa info konektivitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d = (3,3,3,3,2), total derajat = 14 (genap), |V_odd| = 4 -&gt; dipastikan tidak mungkin memiliki sirkuit maupun jejak Euler pada realisasi mana pun. Latihan: selidiki barisan d = (4,4,4,4,4) dan (2,2,2,2,1,1): tentukan mana yang selalu gagal dan mana yang bergantung konektivitas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas algoritma Havel-Hakimi penuh untuk menguji sifat grafik umum (ranah Buku 17).</p>
  <h4>Keterkaitan</h4><p>Memperdalam jebakan Bab 12 Subbab A melalui sudut pandang barisan derajat.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menentukan status graf berarah dan de Bruijn</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengujian keseimbangan deg^- dan deg^+ serta konektivitas kuat pada digraf berorde 4–6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyelesaikan soal diagnostik digraf dengan menyusun tabel (v, deg^-, deg^+, selisih) dan memeriksa komponen kuat.</p>
  <h4>Poin bahasan</h4><p>Tabel keseimbangan busur; identifikasi simpul s dan t unik; pembedaan siklus berarah tunggal vs gabungan dua siklus disjoin.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel keseimbangan memuat kolom deg^-(v), deg^+(v), dan b(v) = deg^+(v) - deg^-(v) dengan syarat cek sum b(v) = 0. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: (a) sum deg^- == sum deg^+ == |A|; (b) hitung jumlah simpul dengan b(v) != 0; (c) periksa keterhubungan kuat (untuk sirkuit) atau lemah (untuk jejak terbuka).</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan digraf A = {(1,2),(2,3),(3,1),(3,4),(4,2),(2,1)}. Tabel derajat (in,out,b): 1(2,1,-1), 2(2,2,0), 3(1,2,+1), 4(1,1,0). Total masuk=6, keluar=6. Ada satu s=3 (+1) dan satu t=1 (-1), sisanya 0, dan terhubung lemah =&gt; semi-Eulerian (jejak terbuka 3-&gt;1). Latihan: uji A = {(1,2),(2,1),(3,4),(4,3),(2,3)} untuk menentukan statusnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung jumlah seluruh sirkuit via BEST pada soal cepat subbab ini.</p>
  <h4>Keterkaitan</h4><p>Melatih penerapan langsung tabel digraf Bab 11 Subbab B.</p>
  </details>
  <details>
  <summary><h3>E. Soal diagnostik campuran dan penulisan sertifikat bukti</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan semua tipe representasi dalam satu paket uji terpadu disertai format bukti ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan jawaban klasifikasi beserta sertifikat matematis yang dapat diverifikasi cepat oleh pemeriksa.</p>
  <h4>Poin bahasan</h4><p>Standar penulisan bukti: 'Ya, Eulerian karena...' (sertakan sirkuit contoh), 'Tidak, gagal karena...' (sertakan 4 simpul ganjil atau dua komponen bersisi).</p>
  <h4>Definisi &amp; notasi</h4><p>Sertifikat YA adalah rute eksplisit; sertifikat TIDAK adalah daftar pelanggaran syarat perlu (V_odd atau partisi komponen). (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip verifikasi asimetris: baik bukti YA maupun bukti TIDAK harus dapat dicek ulang dalam waktu O(|V|+|E|) tanpa mengulang seluruh pencarian.</p>
  <h4>Contoh &amp; latihan</h4><p>Paket latihan berisi 4 soal: (a) graf prisma segilima (10 simpul, deg=3 -&gt; gagal, |V_odd|=10); (b) graf bintang ganda dengan 2 pusat deg=4 dan 6 daun deg=1 -&gt; gagal; (c) graf K_{4,4} -&gt; Eulerian; (d) graf K_{2,3} ditambah 1 sisi antara dua simpul berderajat 2 -&gt; hitung derajat baru! (dua simpul naik jadi 3 -&gt; |V_odd|=4 -&gt; gagal). Latihan: susun sertifikat resmi untuk keempat soal tersebut.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi rute penuh bagi soal Eulerian/semi-Eulerian dilanjutkan pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan keputusan (decision problem) dan beralih ke latihan konstruksi (search problem) di Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Menemukan Jalur dan Sirkuit Euler</h2></summary>
<p><strong>Catatan:</strong> Bab praktik ini menuntun pembaca membangun jejak dan sirkuit Euler secara eksplisit menggunakan algoritma Fleury dan Hierholzer pada berbagai graf tak berarah, multigraf, maupun digraf, lalu mengujinya dengan daftar periksa 5 langkah.</p>
  <details>
  <summary><h3>A. Latihan trace Fleury langkah demi langkah</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemilihan sisi aman dan pelabelan jembatan saat menjalankan Fleury pada graf kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan tabel trace (langkah, simpul aktif, sisi kandidat, status jembatan, sisi dipilih, sisa sisi) hingga selesai.</p>
  <h4>Poin bahasan</h4><p>Penggunaan graf barbel (dua segitiga dihubungkan jembatan), graf amplop, dan K_4 dengan satu sisi ganda; verifikasi 0 sisi tersisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Baris trace mendokumentasikan alasan mengapa suatu sisi dihindari atau diizinkan pada iterasi tersebut. (Rujukan: Fleury (1883); Hierholzer (1873); Bondy &amp; Murty (2008); Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap langkah t, periksa derajat aktif deg_{H(t)}(u): bila &gt;= 2, hanya boleh memilih sisi bukan jembatan; bila = 1, sisi tunggal itu wajib diambil.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf barbel: segitiga (1,2,3) terhubung ke segitiga (4,5,6) melalui sisi jembatan e = 3-4 (deg: 1=2, 2=2, 3=3, 4=3, 5=2, 6=2 -&gt; semi-Eulerian mulai dari 3). Langkah 1 di 3: kandidat 3-1, 3-2 (aman), 3-4 (JEMBATAN -&gt; tunda!). Ambil 3-1, lalu 1-2, lalu 2-3. Kini di 3 hanya tersisa 3-4 (deg_H(3)=1) -&gt; wajib ambil 3-4, lalu 4-5-6-4. Hasil: (3,1,2,3,4,5,6,4), 7 sisi lengkap. Latihan: trace Fleury pada K_5 minus 1 sisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak dianjurkan untuk graf dengan |E| &gt; 15 secara manual tanpa perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung aturan Fleury dari Bab 6 Subbab A–B.</p>
  </details>
  <details>
  <summary><h3>B. Latihan trace Hierholzer dengan penyambungan siklus</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggabungan siklus sederhana saling lepas sisi menjadi satu sirkuit Euler tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun sirkuit awal, menemukan simpul cabang bersisa sisi, menyambung siklus baru, dan memverifikasi panjang total.</p>
  <h4>Poin bahasan</h4><p>Trace graf oktahedron (6 simpul, 12 sisi), graf K_5 (5 simpul, 10 sisi), dan K_{2,4} (6 simpul, 8 sisi).</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi penyambungan (splice) mengganti kemunculan simpul w di sirkuit lama C dengan seluruh urutan sirkuit baru D yang berawal dan berakhir di w. (Rujukan: Fleury (1883); Hierholzer (1873); Bondy &amp; Murty (2008); Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika panjang C adalah l_1 dan panjang D adalah l_2, maka panjang C' = C oplus_w D tepat l_1 + l_2. Ulangi hingga sum l_i = |E|.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf K_{2,4} dengan partisi {a,b} dan {1,2,3,4} (8 sisi). Siklus awal C_1 = (a,1,b,2,a) (4 sisi). Sisa sisi di a: {a3, a4}. Ambil siklus baru D = (a,3,b,4,a) (4 sisi). Sambungkan di simpul a paling depan: (a,3,b,4,a,1,b,2,a) — 8 sisi terpakai semua. Latihan: jalankan penyambungan Hierholzer pada graf oktahedron dengan memilih segitiga sebagai siklus awal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metode visual splice sebelum menggunakan stack formal pada Subbab C.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan konsep dekomposisi siklus Bab 2 dan bukti Bab 3.</p>
  </details>
  <details>
  <summary><h3>C. Latihan algoritma tumpukan (stack) Hierholzer untuk graf berarah</h3></summary>
  <p><strong>Catatan:</strong> Melatih simulasi tepat struktur data tumpukan S dan daftar keluaran L pada digraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencatat evolusi isi stack S dan list L baris demi baris tanpa melewatkan urutan pembalikan akhir.</p>
  <h4>Poin bahasan</h4><p>Simulasi manual pada digraf 4 simpul dan 6–8 busur; penerapan pada graf de Bruijn B(2,3); cek konsistensi arah tiap busur pada hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan tumpukan LIFO: simpul yang terakhir masuk diproses terlebih dahulu; output dicatat hanya ketika simpul tidak lagi punya busur keluar. (Rujukan: Fleury (1883); Hierholzer (1873); Bondy &amp; Murty (2008); Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap busur keluar (u -&gt; v) menghasilkan satu operasi push(v) dan nantinya satu operasi pop(v). Total operasi pop tepat |A| + 1 (termasuk simpul awal).</p>
  <h4>Contoh &amp; latihan</h4><p>Digraf A = {(1,2),(2,3),(3,1),(1,3),(3,2),(2,1)} (digraf simetris K_3 berarah, 6 busur). Mulai 1: S=[1]-&gt;[1,2]-&gt;[1,2,3]-&gt;[1,2,3,1]-&gt;[1,2,3,1,3]-&gt;[1,2,3,1,3,2]-&gt;[1,2,3,1,3,2,1]. Semua busur habis -&gt; pop satu per satu ke L, lalu balik: [1,2,3,1,3,2,1]. Latihan: ulangi simulasi dengan aturan selalu memilih busur ke tetangga bernomor terkecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penulisan kode C++/Python sintaksis penuh (ranah Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 8 Subbab C.</p>
  </details>
  <details>
  <summary><h3>D. Latihan konstruksi pada multigraf dan pseudograf berloop</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan rute dengan nama sisi eksplisit (v_0, e_1, v_1, ...) agar sisi sejajar dan loop tidak rancu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghasilkan daftar urutan simpul-sisi unik pada multigraf dengan 2–3 sisi paralel dan beberapa loop.</p>
  <h4>Poin bahasan</h4><p>Penandaan ID sisi e_1..e_m; penyisipan segmen loop (v, l, v); verifikasi bahwa setiap ID sisi muncul tepat sekali.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi pasangan (v, e) mutlak diperlukan pada multigraf karena notasi simpul (a, b, a) ambigu jika ada lebih dari satu sisi antara a dan b. (Rujukan: Fleury (1883); Hierholzer (1873); Bondy &amp; Murty (2008); Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Himpunan ID sisi yang muncul dalam keluaran {e_{i_1}, ..., e_{i_m}} wajib sama dengan himpunan {e_1, ..., e_m} dengan kardinalitas tepat m.</p>
  <h4>Contoh &amp; latihan</h4><p>Multigraf {a,b,c} dengan e_1=ab, e_2=ab, e_3=bc, e_4=ca, l_1=bb (loop di b). Derajat: a(e_1,e_2,e_4)=3; b(e_1,e_2,e_3,l_1=+2)=5; c(e_3,e_4)=2 (jumlah 10 = 2 × 5 sisi). Semi-Eulerian dari a ke b! Satu solusi: (a, e_1, b, l_1, b, e_2, a, e_4, c, e_3, b). Verifikasi: semua 5 sisi terpakai tepat sekali. Latihan: tambahkan loop l_2 di c dan susun ulang rute sah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas multigraf berbobot.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan keraguan notasi dari Bab 1 Subbab D dan Bab 6 Subbab E.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menemukan seluruh rute berbeda pada graf kecil</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemikiran kombinatorial untuk membedakan rute berbeda vs rotasi siklis atau pembalikan arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenumerasi seluruh sirkuit atau jejak Euler unik pada graf berorde kecil (|E| &lt;= 7) tanpa duplikasi.</p>
  <h4>Poin bahasan</h4><p>Pohon pelacakan kecil (decision tree) di simpul bercabang; eliminasi rute hasil rotasi/pembalikan; penghitungan manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua sirkuit Euler tak terarah dianggap identik jika yang satu dapat diperoleh dari yang lain lewat rotasi siklis dan/atau pembalikan arah. (Rujukan: Fleury (1883); Hierholzer (1873); Bondy &amp; Murty (2008); Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor simetri graf membantu membatasi jumlah: misal pada graf kupu-kupu (2 segitiga di pusat 1), dimulai dari pusat 1 kita dapat memilih segitiga kiri atau kanan lebih dulu dan arah orientasi masing-masing (searah atau berlawanan). Setelah mengidentifikasi rotasi siklis dan pembalikan arah, diperoleh tepat 2 sirkuit Euler tak terarah berbeda: kedua segitiga searah sama, atau keduanya berlawanan arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf diamond (sisi ab,ac,bc,bd,cd; ujung b,c), mulai di b dan akhiri di c: langkah pertama bisa ke a (wajib ke c-d-b-c), ke d (wajib ke c-a-b-c), atau langsung ke c (lalu a-b-d-c atau d-b-a-c) -&gt; tepat 4 jejak terarah dari b ke c. Latihan: hitung seluruh sirkuit Euler tak terarah berbeda pada graf K_5? (Terlalu besar untuk manual — gunakan graf theta berderajat 4 dengan 2 simpul dan 4 sisi paralel).</p>
  <h4>Batas Cakupan</h4><p>Untuk graf besar, enumerasi menyeluruh eksponensial dan bukan tujuan algoritma praktis.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 Subbab A, Bab 4 Subbab E, dan Bab 8 Subbab E.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Masalah Tukang Pos Tiongkok (Chinese Postman Problem)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan perluasan optimasi klasik dari sirkuit Euler — Chinese Postman Problem (CPP) — yang dirumuskan Kwan Mei-Ko (1962) dan diselesaikan dalam waktu polinomial oleh Edmonds dan Johnson (1973).</p>
  <details>
  <summary><h3>A. Perumusan masalah dan fungsi tujuan bobot minimum</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kebutuhan tukang pos melintasi setiap jalan minimal sekali dengan total jarak terpendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memformulasikan Chinese Postman Problem sebagai optimasi pemilihan sisi duplikat x_e &gt;= 0 berbiaya minimum.</p>
  <h4>Poin bahasan</h4><p>Sejarah Kwan Mei-Ko (1962); perbedaan tur tukang pos (setiap sisi &gt;= 1 kali) dari tur Euler (tepat 1 kali); formulasi Edmonds &amp; Johnson (1973).</p>
  <h4>Definisi &amp; notasi</h4><p>Diberikan graf terhubung G = (V, E) dengan bobot sisi tak negatif w(e) &gt;= 0, tur tukang pos adalah jalan tertutup yang melintasi setiap e in E minimal satu kali. (Rujukan: Kwan (1962), Edmonds &amp; Johnson (1973)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika setiap sisi e dilintasi (1 + x_e) kali (x_e bilangan bulat &gt;= 0), maka masalah mencari tur minimum setara dengan: minimalkan sum_{e in E} w(e) * x_e dengan kendala sum_{e insiden v} (1 + x_e) equiv 0 (mod 2) untuk setiap v in V. Setelah x_e optimal ditemukan, multigraf G' dengan (1 + x_e) salinan tiap sisi dijamin Eulerian (Edmonds &amp; Johnson, 1973).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika G sudah Eulerian (semua derajat genap), solusi optimal adalah x_e = 0 untuk semua e, dengan panjang tur tepat sum_{e in E} w(e). Bila ada simpul ganjil, total panjang = sum w(e) + bobot minimum T-join (duplikasi sisi). Latihan: tuliskan kendala paritas untuk keempat simpul pada graf K_4 berbobot.</p>
  <h4>Batas Cakupan</h4><p>Varian kapasitasi (CARP) dan campuran (mixed CPP, NP-complete) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Meneruskan eulerisasi tanpa bobot dari Bab 5 Subbab D ke versi berbobot optimal.</p>
  </details>
  <details>
  <summary><h3>B. Penyelesaian eksak untuk tepat dua simpul ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kasus CPP paling sederhana ketika |V_odd| = 2 yang cukup dipecahkan dengan satu lintasan terpendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyelesaikan CPP untuk graf berbobot dengan tepat dua simpul ganjil menggunakan lintasan terpendek (Dijkstra).</p>
  <h4>Poin bahasan</h4><p>Penggunaan lintasan terpendek x–y sebagai himpunan sisi duplikat; bukti tidak mungkin ada solusi lebih pendek; perakitan sirkuit akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika V_odd = {x, y}, maka setiap himpunan duplikasi sisi yang valid wajib memuat minimal satu lintasan dari x ke y. (Rujukan: Kwan (1962), Edmonds &amp; Johnson (1973)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total bobot minimum CPP saat |V_odd| = 2 adalah W* = sum_{e in E} w(e) + d_G(x, y), dengan d_G(x, y) menyatakan jarak terpendek antara x dan y pada graf G.</p>
  <h4>Contoh &amp; latihan</h4><p>Graf amplop berbobot: sisi persegi bawah ab=4, bc=3, cd=4, da=3; diagonal ac=5, bd=5; atap ce=2, de=2. Total sisi = 28. Simpul ganjil hanya a dan b (deg=3). Jarak terpendek a–b ialah sisi langsung ab=4 (lebih pendek dari a-c-b = 8). Gandakan ab -&gt; W* = 28 + 4 = 32. Latihan: bila bobot ab diubah menjadi 10 (tetap ada diagonal), berapa d_G(a,b) dan W* baru?</p>
  <h4>Batas Cakupan</h4><p>Algoritma Dijkstra sendiri cukup dirujuk; rincian implementasinya menjadi bagian Rumpun 05 (Optimasi Graf).</p>
  <h4>Keterkaitan</h4><p>Langsung memperluas teori semi-Eulerian Bab 4 ke optimasi biaya minimum.</p>
  </details>
  <details>
  <summary><h3>C. Penyelesaian dengan empat simpul ganjil via pencocokan pasangan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan metode enumerasi seluruh 3 pasangan sempurna untuk |V_odd| = 4 secara langsung tanpa algoritma rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung matriks jarak terpendek antar 4 simpul ganjil, membandingkan 3 kemungkinan pasangan sempurna, dan menentukan tur optimal.</p>
  <h4>Poin bahasan</h4><p>Tiga partisi pasangan dari {v_1, v_2, v_3, v_4}: (12)(34), (13)(24), (14)(23); penghitungan jarak terpendek antar simpul ganjil; duplikasi lintasan pemenang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf lengkap abstrak K_{|V_odd|} atas simpul ganjil dengan bobot d_G(u,v), pencocokan sempurna (perfect matching) minimum memilih pasangan saling lepas yang total jaraknya paling kecil. (Rujukan: Kwan (1962), Edmonds &amp; Johnson (1973)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 2k simpul ganjil, banyaknya pencocokan sempurna adalah (2k-1)!! = 1 * 3 * 5 * ... * (2k-1). Untuk k=2 (4 simpul), hanya ada 3 pencocokan: pilih min{ d(1,2)+d(3,4), d(1,3)+d(2,4), d(1,4)+d(2,3) }.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf K_4 berbobot dengan sisi: 12=2, 34=2, 13=5, 24=5, 14=6, 23=6 (total 26). Keempat simpul ganjil. Cek 3 pasangan: (12)+(34)=2+2=4; (13)+(24)=10; (14)+(23)=12. Pemenang adalah (12)+(34) berbiaya 4. Gandakan sisi 12 dan 34 -&gt; W* = 26 + 4 = 30. Latihan: hitung W* bila sisi 12 bernilai 9 (periksa kembali apakah lintasan terpendek antara 1 dan 2 melewati simpul lain alih-alih sisi langsung 12).</p>
  <h4>Batas Cakupan</h4><p>Untuk |V_odd| &gt;= 6, enumerasi manual (2k-1)!! tumbuh cepat; kasus umum ditangani konseptual pada Subbab D.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kasus nyata dengan 4 simpul ganjil seperti K_4 dan grid 3x3 (Bab 9).</p>
  </details>
  <details>
  <summary><h3>D. Ide umum Edmonds–Johnson (1973) untuk banyak simpul ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan garis besar mengapa Chinese Postman Problem tak berarah tetap terpecahkan dalam waktu polinomial untuk sembarang ukuran graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguraikan tiga tahap algoritma Edmonds–Johnson (1973) dan memahami perannya terhadap kompleksitas polinomial.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: hitung jarak terpendek semua pasangan simpul ganjil (Floyd-Warshall / multi-Dijkstra); Tahap 2: pencocokan sempurna bobot minimum (Blossom Edmonds); Tahap 3: duplikasi lintasan &amp; Hierholzer.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsep T-join untuk T = V_odd adalah himpunan sisi J subset E sedemikian sehingga simpul-simpul berderajat ganjil dalam subgraf (V, J) tepat sama dengan T. (Rujukan: Kwan (1962), Edmonds &amp; Johnson (1973)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompleksitas: Edmonds &amp; Johnson (1973) membuktikan bahwa pencocokan bobot minimum pada graf lengkap atas V_odd (dengan bobot jarak terpendek) memberikan T-join optimal J* dalam waktu polinomial O(|V|^3). Setelah duplikasi J*, algoritma Hierholzer menuntaskan tur dalam O(|E|).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf grid 3x4 dengan 6 simpul ganjil (6 tepi), terdapat (6-1)!! = 15 pencocokan sempurna; masih cukup kecil untuk dicek terstruktur, namun pada 20 simpul ganjil terdapat 654.729.075 pasangan sehingga algoritma Blossom wajib dipakai. Latihan: mengapa dua lintasan terpendek dalam pencocokan optimal tidak pernah berbagi sisi pada bobot positif?</p>
  <h4>Batas Cakupan</h4><p>Detail implementasi algoritma Blossom Edmonds (shrinking/expanding blossoms) merupakan topik lanjutan Rumpun 05.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran historis dari Euler (1736) hingga optimasi kombinatorial modern (1973).</p>
  </details>
  <details>
  <summary><h3>E. Chinese Postman Problem pada graf berarah</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan versi berarah CPP di mana ketidakseimbangan positif dan negatif dipasangkan melalui biaya aliran minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan pasangan sumber-kelebihan dan tujuan-kekurangan pada CPP berarah serta menyelesaikannya untuk kasus kecil.</p>
  <h4>Poin bahasan</h4><p>Partisi simpul menjadi V^+ (deg^- &gt; deg^+, defisit keluar) dan V^- (deg^+ &gt; deg^-, defisit masuk); transportasi / min-cost flow; syarat keterhubungan kuat awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada digraf terhubung kuat D=(V,A), setiap simpul v dengan deg^-(v) - deg^+(v) = d_v &gt; 0 membutuhkan tambahan d_v busur keluar. (Rujukan: Kwan (1962), Edmonds &amp; Johnson (1973)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total tambahan keluar selalu sama dengan total tambahan masuk: sum_{v in V^+} (deg^- - deg^+) = sum_{u in V^-} (deg^+ - deg^-). CPP berarah diselesaikan secara polinomial dengan mencari aliran biaya minimum (min-cost flow) dari V^+ menuju V^- (Edmonds &amp; Johnson, 1973).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada digraf 4 simpul dengan busur A={(1-&gt;2, w=3),(2-&gt;3, w=2),(3-&gt;4, w=4),(4-&gt;1, w=1),(1-&gt;3, w=2)}. Cek b=out-in: 1(+1), 2(0), 3(-1), 4(0). Jadi simpul 3 butuh 1 busur keluar menuju 1. Lintasan terpendek 3-&gt;1 adalah 3-&gt;4-&gt;1 (biaya 4+1=5). Duplikasi 3-&gt;4 dan 4-&gt;1 memberi total tur = 12 + 5 = 17. Latihan: periksa apakah ada jalur lebih pendek dari 3 ke 1 jika bobot 4-&gt;1 naik menjadi 8.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan graf campuran (mixed CPP) karena termasuk masalah NP-complete.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori digraf Bab 8 dengan optimasi biaya Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Membandingkan Jalur Euler dan Siklus Hamilton</h2></summary>
<p><strong>Catatan:</strong> Bab komparatif ini menarik garis tegas antara dunia Euler (penjelajahan sisi, waktu linear, karakterisasi derajat) dan dunia Hamilton (penjelajahan simpul, NP-complete, tanpa karakterisasi derajat perlu-cukup sederhana) sebagai pengantar langsung ke Buku 21.</p>
  <details>
  <summary><h3>A. Definisi berdampingan: setiap sisi vs setiap simpul</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan objek yang wajib dikunjungi tepat sekali beserta aturan pengulangan yang berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan definisi formal, objek utama, dan aturan pengulangan jalur/sirkuit Euler terhadap jalur/siklus Hamilton.</p>
  <h4>Poin bahasan</h4><p>Euler: setiap sisi tepat sekali, simpul boleh berulang; Hamilton: setiap simpul tepat sekali, sisi boleh terlewati.</p>
  <h4>Definisi &amp; notasi</h4><p>Jejak Euler mencakup seluruh himpunan E; siklus Hamilton mencakup seluruh himpunan V dengan derajat tepat 2 pada subgraf siklusnya. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk graf G=(V,E), panjang sirkuit Euler selalu tepat |E|, sedangkan panjang siklus Hamilton selalu tepat |V|. Keduanya sama hanya ketika |E| = |V| pada graf terhubung (yaitu graf siklus C_n itu sendiri).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf lengkap K_5 (|V|=5, |E|=10), sirkuit Euler berpanjang 10 sisi, sedangkan siklus Hamilton berpanjang 5 sisi (misal 1-2-3-4-5-1, meninggalkan 5 sisi diagonal tidak dipakai). Latihan: bandingkan panjang keduanya pada graf oktahedron (|V|=6, |E|=12).</p>
  <h4>Batas Cakupan</h4><p>Teorema syarat cukup Hamilton (Dirac, Ore) hanya disebut ringkas sebagai kontras; detail penuh milik Buku 21.</p>
  <h4>Keterkaitan</h4><p>Mencegah miskonsepsi Bab 12 Subbab B dan membangun jembatan ke Buku 21.</p>
  </details>
  <details>
  <summary><h3>B. Empat kuadran klasifikasi graf terhadap Euler dan Hamilton</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan independensi kedua sifat melalui satu contoh graf nyata di setiap empat kuadran Venn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyebutkan dan memverifikasi satu contoh graf untuk keempat kombinasi: (Ya, Ya), (Ya, Tidak), (Tidak, Ya), dan (Tidak, Tidak).</p>
  <h4>Poin bahasan</h4><p>Kuadran (E+, H+): C_4, K_5; (E+, H-): kupu-kupu; (E-, H+): K_4, Q_3; (E-, H-): K_{1,3}, Petersen.</p>
  <h4>Definisi &amp; notasi</h4><p>Independensi logis berarti tidak ada implikasi dua arah maupun satu arah antara sifat Eulerian dan sifat Hamiltonian. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti independensi cukup memberikan 4 saksi graf: C_5 (Eulerian &amp; Hamilton); kupu-kupu (Eulerian, bukan Hamilton karena ada cut-vertex); K_4 (bukan Eulerian karena deg=3, namun Hamilton); Petersen (bukan Eulerian karena deg=3, bukan Hamilton).</p>
  <h4>Contoh &amp; latihan</h4><p>Graf dua segitiga terhubung satu jembatan (barbel) juga berada di kuadran (Tidak, Tidak) karena punya 2 simpul ganjil (bukan Eulerian) dan cut-vertex/jembatan (bukan Hamilton). Latihan: tempatkan K_{2,4}, K_{2,3}, W_4, dan C_6 ke dalam empat kuadran tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian mengapa graf Petersen tidak Hamiltonian menjadi latihan khusus di Buku 21.</p>
  <h4>Keterkaitan</h4><p>Menyediakan peta visual pembeda terkuat antara Buku 20 dan Buku 21.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan kompleksitas komputasional: P versus NP-Complete</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti jurang dramatis antara efisiensi algoritma Euler (linear) dan kebuntuan komputasi Hamilton (NP-complete).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa uji Eulerian selesai dalam O(|V|+|E|) sementara uji Hamiltonian tidak memiliki karakterisasi lokal cepat yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Masalah keputusan Euler di kelas P; masalah keputusan Hamilton di kelas NP-complete (Karp 1972); konsekuensi bagi ukuran graf nyata.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah kelas P memiliki algoritma waktu polinomial; masalah NP-complete bersifat setidaknya sesulit seluruh masalah NP (belum ada algoritma polinomial yang diketahui). (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek Eulerian = Theta(|V|+|E|) karena syaratnya lokal (derajat tiap simpul) ditambah konektivitas global. Cek Hamilton tidak dapat ditentukan hanya dari derajat atau konektivitas lokal saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada graf 500 simpul, algoritma Hierholzer menemukan sirkuit Euler dalam sepersekian milidetik. Pencarian siklus Hamilton eksak secara naif harus meninjau kemungkinan hingga orde (n-1)!/2 yang melampaui umur alam semesta. Latihan: sebutkan dampak praktis jurang kompleksitas ini pada perakitan genom (Bab 10 Subbab D).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian reduksi NP-completeness (3-SAT -&gt; Hamilton) berada di bidang Ilmu Komputer (Teori Kompleksitas).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan latar belakang mengapa Pevzner et al. (2001) beralih dari Hamilton ke Euler di Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan melalui graf garis (line graph)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan fakta matematis indah bahwa sirkuit Euler di graf G berubah menjadi siklus Hamilton di graf garis L(G).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membangun graf garis L(G) kecil dan memverifikasi bahwa sirkuit Euler di G berkorespondensi dengan siklus Hamilton di L(G).</p>
  <h4>Poin bahasan</h4><p>Definisi graf garis L(G) (sisi G menjadi simpul L(G)); pembuktian Euler(G) =&gt; Hamilton(L(G)); contoh tandingan konversi salah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk graf G=(V,E), graf garis L(G) memiliki himpunan simpul E, dan dua simpul e_1, e_2 bertetangga di L(G) iff keduanya berbagi satu simpul ujung di G. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika C = (e_1, e_2, ..., e_m) adalah sirkuit Euler di G, maka setiap e_i berbagi simpul dengan e_{i+1} (dan e_m dengan e_1) serta semua e_i unik, sehingga (e_1, e_2, ..., e_m, e_1) adalah siklus Hamilton di L(G). Catatan penting: konversinya SALAH!</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G = K_4 (bukan Eulerian karena deg=3), L(K_4) adalah graf oktahedron (6 simpul, deg=4) yang memiliki siklus Hamilton! Jadi L(G) Hamiltonian tidak menjamin G Eulerian. Latihan: bentuk L(P_4) dan periksa apakah jejak Euler di P_4 menjadi lintasan Hamilton di L(P_4).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi penuh graf garis (Teorema Beineke) tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan teoritis tingkat lanjut antara Buku 20 dan Buku 21.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemodelan: memilih Euler atau Hamilton pada soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca mengenali kata kunci operasional dalam masalah nyata untuk memilih model yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan soal perutean sisi (Euler/CPP) dari soal kunjungan titik (Hamilton/TSP) secara akurat.</p>
  <h4>Poin bahasan</h4><p>Kata kunci Euler: menyapu jalan, mengantar surat ke tiap rumah di sepanjang ruas, memeriksa pipa/kabel; kata kunci Hamilton: mengunjungi kota, tur wisata titik objek, distribusi paket ke pelanggan tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Perutean sisi (arc routing) meminimalkan biaya penjelajahan elemen E; perutean simpul (node routing) meminimalkan biaya kunjungan elemen V. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: jika tugas mengharuskan setiap jalur penghubung (edge) dilewati secara penuh -&gt; model Euler/CPP. Jika tugas hanya mengharuskan tiap lokasi (vertex) disinggahi melalui jalur mana pun yang tersedia -&gt; model Hamilton/TSP.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil Google Street View wajib memotret seluruh segmen jalan kota -&gt; Euler/CPP. Kurir ekspedisi yang mengunjungi 20 titik gudang antarkota lewat jalan tol bebas pilih -&gt; Hamilton/TSP. Latihan: klasifikasikan 4 masalah nyata (mengecat marka jalan, patroli perbatasan antarpos, pengecekan katup, jadwal inspeksi jembatan) dan jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah gabungan (general routing problem) yang mewajibkan subset simpul sekaligus subset sisi.</p>
  <h4>Keterkaitan</h4><p>Memastikan pembaca siap memasuki Buku 21 tanpa mencampuradukkan jenis masalah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Sintesis Teorema dan Soal Gabungan Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan seluruh perangkat Buku 20 dalam soal-soal analitis gabungan: parameterisasi graf tak lengkap, penghubungan graf Eulerian dengan sifat derajat/konektivitas, dan pembuktian sifat turunan.</p>
  <details>
  <summary><h3>A. Masalah desain: membangun graf Eulerian dengan syarat tertentu</h3></summary>
  <p><strong>Catatan:</strong> Melatih konstruksi graf dari kendala jumlah simpul, sisi, atau barisan derajat yang diinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang contoh multigraf atau graf sederhana yang memenuhi kombinasi syarat Eulerian, semi-Eulerian, dan jumlah sisi tertentu.</p>
  <h4>Poin bahasan</h4><p>Batas jumlah sisi minimum untuk graf Eulerian non-trivial (n &gt;= 3 =&gt; |E| &gt;= n); konstruksi graf semi-Eulerian dengan diameter tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf Eulerian minimal pada n simpul (n &gt;= 3) ialah graf sederhana Eulerian dengan jumlah sisi paling sedikit, yaitu siklus C_n (|E|=n). (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap simpul bersisi pada graf sederhana Eulerian non-trivial wajib memiliki deg(v) &gt;= 2. Menurut Lemma Jabat Tangan, sum deg(v) = 2|E| &gt;= 2n =&gt; |E| &gt;= n, dengan kesamaan tercapai tepat pada C_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Rancang graf sederhana Eulerian 6 simpul dan 8 sisi yang bukan siklus: ambil K_{2,4} (6 simpul, 8 sisi, derajat: 4,4,2,2,2,2). Rancang graf sederhana Eulerian 6 simpul dengan 7 sisi: gabungkan dua siklus C_4 dan C_3 yang berbagi satu simpul (kupu-kupu asimetris: 6 simpul, 7 sisi). Latihan: apakah mungkin ada graf sederhana Eulerian 5 simpul dengan 7 sisi? Buktikan!</p>
  <h4>Batas Cakupan</h4><p>Tidak mengenumerasi seluruh graf tak isomorfik untuk n besar (ranah teori enumerasi lanjutan).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan pemahaman Bab 2, Bab 3, dan sifat graf sederhana Buku 17.</p>
  </details>
  <details>
  <summary><h3>B. Analisis parameter graf terhadap perubahan sifat Eulerian</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan nilai parameter k, m, atau n agar suatu keluarga graf khusus berubah menjadi Eulerian atau semi-Eulerian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan syarat paritas pada parameter n, m dalam operasi hasil kali graf seperti grid P_m x P_n atau prisma C_n x K_2.</p>
  <h4>Poin bahasan</h4><p>Analisis derajat graf grid P_m x P_n; graf prisma C_n x K_2; graf roda ganda (double wheel); graf tangga melingkar.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf grid P_m x P_n (m, n &gt;= 2) memiliki 4 simpul sudut (deg=2), 2(m-2)+2(n-2) simpul tepi (deg=3), dan (m-2)(n-2) simpul dalam (deg=4). (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Banyaknya simpul ganjil pada grid P_m x P_n adalah |V_odd| = 2(m + n - 4). Syarat Eulerian: |V_odd|=0 =&gt; m+n=4 =&gt; m=n=2 (yaitu C_4). Syarat semi-Eulerian: |V_odd|=2 =&gt; m+n=5 =&gt; {m,n}={2,3}. Untuk semua grid lebih besar (m+n &gt;= 6), grid mustahil Eulerian maupun semi-Eulerian!</p>
  <h4>Contoh &amp; latihan</h4><p>Graf prisma C_n x K_2 selalu 3-reguler (semua 2n simpul berderajat 3), sehingga untuk setiap n &gt;= 3, |V_odd| = 2n &gt;= 6 =&gt; tidak pernah Eulerian maupun semi-Eulerian. Latihan: tentukan semua nilai (m,n) dengan m,n &gt;= 1 sehingga graf grid torus C_m x C_n bersifat Eulerian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat keterhubungan atau kromatik hasil kali graf secara umum.</p>
  <h4>Keterkaitan</h4><p>Memperluas matriks keluarga graf Bab 11 Subbab C ke produk Kartesian sederhana.</p>
  </details>
  <details>
  <summary><h3>C. Teorema komplemen graf dan sifat Eulerian</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji hubungan paritas derajat antara suatu graf sederhana G dan komplemennya G^c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan kapan komplemen dari graf reguler Eulerian juga tetap Eulerian berdasarkan paritas n.</p>
  <h4>Poin bahasan</h4><p>Rumus derajat komplemen deg_{G^c}(v) = (n - 1) - deg_G(v); analisis n ganjil vs genap; pengecekan konektivitas komplemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Komplemen G^c dari graf sederhana G=(V,E) memiliki simpul V yang sama dan memuat tepat sisi-sisi yang tidak ada di E. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika n = |V| ganjil, maka n - 1 genap, sehingga deg_{G^c}(v) dan deg_G(v) selalu berparitas SAMA. Jadi bila G graf genap berorde ganjil, G^c pasti juga graf genap (dan Eulerian bila G^c terhubung). Sebaliknya bila n genap, paritas berbalik seluruhnya!</p>
  <h4>Contoh &amp; latihan</h4><p>C_5 (n=5 ganjil, semua deg=2) memiliki komplemen C_5^c isomorphic C_5 (tetap Eulerian!). C_6 (n=6 genap, semua deg=2) memiliki komplemen C_6^c yang 3-reguler (semua 6 simpul ganjil -&gt; bukan Eulerian). Latihan: selidiki apakah komplemen dari graf K_3 cup K_3 bersifat Eulerian.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sifat isomorfisme komplemen (self-complementary) dirujuk kembali ke Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep komplemen graf Buku 19 dengan paritas derajat Buku 20.</p>
  </details>
  <details>
  <summary><h3>D. Soal pembuktian deduktif singkat seputar tur Euler</h3></summary>
  <p><strong>Catatan:</strong> Melatih konstruksi bukti pendek 3–6 baris menggunakan alat-alat teorema Euler dan paritas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun bukti matematis ketat untuk klaim turunan seperti tidak adanya jembatan, jumlah sisi minimum, dan partisi siklus.</p>
  <h4>Poin bahasan</h4><p>Bukti bahwa graf Eulerian tidak memiliki simpul berderajat 1; bukti bahwa menambah satu sisi pada graf Eulerian menghasilkan semi-Eulerian; bukti graf bipartit Eulerian selalu berjumlah sisi genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf bipartit G=(A uplus B, E) memiliki seluruh sisi menghubungkan satu simpul di A dengan satu simpul di B. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada graf bipartit Eulerian, sum_{v in A} deg(v) = |E|. Karena setiap deg(v) genap, jumlah bilangan genap pasti genap =&gt; |E| selalu bilangan genap! (Contoh: C_4 punya 4 sisi, K_{2,4} punya 8 sisi; C_3 bukan bipartit dan punya 3 sisi).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan: setiap sirkuit Euler pada graf sederhana bipartit memiliki panjang genap. Bukti: setiap langkah berpindah antara partisi A dan B; untuk kembali ke partisi awal di akhir sirkuit, jumlah langkah |E| harus genap. Latihan: buktikan bahwa jika G Eulerian dan H diperoleh dengan membalik orientasi satu siklus berarah pada digraf Eulerian D, maka H tetap Eulerian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian graf tak hingga (Erdős–Grünwald–Weiszfeld).</p>
  <h4>Keterkaitan</h4><p>Mengasah ketajaman pembuktian matematis yang diuji di seluruh cabang Matematika Diskrit.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi mandiri lintas bab dan rubrik penilaian solusi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan paket soal evaluasi akhir komprehensif beserta rubrik penilaian ketepatan bukti, algoritma, dan perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai penguasaan seluruh materi Buku 20 dari Bab 1 hingga Bab 16 secara terukur.</p>
  <h4>Poin bahasan</h4><p>Komposisi soal: (1) uji eksistensi &amp; sertifikat, (2) trace Fleury/Hierholzer, (3) digraf &amp; de Bruijn, (4) CPP 4 simpul ganjil, (5) komparasi Euler vs Hamilton.</p>
  <h4>Definisi &amp; notasi</h4><p>Rubrik penilaian memuat 4 dimensi: ketepatan identifikasi syarat, kelengkapan langkah/bukti, keakuratan verifikasi akhir (daftar periksa 5 langkah), dan ketepatan terminologi. (Rujukan: Bondy &amp; Murty (2008), Diestel (2017)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang ketuntasan direkomendasikan bila seluruh jawaban lulus verifikasi 0 kesalahan fatal (salah hitung paritas, lupa konektivitas, atau lupa arah busur).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh item penilaian penuh: 'Diberikan graf K_{2,3} ditambah bobot w(e)=2 untuk semua sisi kecuali satu sisi berderajat ujung 2 dan 3 berbobot 1. Tentukan status Eulerian dan hitung panjang tur CPP optimal.' Kunci ringkas: K_{2,3} semi-Eulerian (|V_odd|=2, dua simpul berderajat 3). Jarak terpendek antar kedua simpul berderajat 3 lewat sisi bobot 1 + 2 = 3 (atau 2+2=4). Total = 11 + 3 = 14. Latihan: kerjakan item serupa untuk K_4 berbobot.</p>
  <h4>Batas Cakupan</h4><p>Kunci lengkap hanya berupa angka akhir dan poin kunci bukti untuk mendorong pengerjaan mandiri.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi studi kasus integratif penuh pada Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Menyeluruh: Rute Penyapu Jalan Kota</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh rantai kerja Buku 20 dari awal sampai akhir pada satu jaringan jalan kota simulasi berisi 10 persimpangan dan 15 ruas jalan berbobot, mulai dari pemodelan graf hingga validasi sirkuit akhir dan audit jarak mati.</p>
  <details>
  <summary><h3>A. Deskripsi kawasan, pengumpulan data ruas, dan abstraksi graf</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan denah kawasan perkotaan simulasi menjadi tabel simpul, sisi, panjang meter, dan status arah jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun model graf berbobot G=(V,E,w) yang tervalidasi dari deskripsi fisik 10 persimpangan dan 15 ruas jalan.</p>
  <h4>Poin bahasan</h4><p>Penetapan depot D di persimpangan utama; pencatatan panjang tiap ruas dalam meter; verifikasi tidak ada jalan layang tanpa simpang yang salah dimodelkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dataset kasus mencakup V = {D, A, B, C, E, F, G, H, I, J} (10 persimpangan) dan 15 ruas jalan dua arah dengan panjang antara 80 m hingga 200 m (total panjang jaringan L_0 = 1.920 m). (Rujukan: Kwan (1962), Edmonds &amp; Johnson (1973), Hierholzer (1873)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek konsistensi awal: setiap ruas mencatat dua ujung dan panjang positif w(e) &gt; 0; hitung jumlah derajat seluruh simpul dan pastikan tepat 2 * 15 = 30.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan ruas utama di sekitar Depot D: D-A (120 m), D-B (150 m), D-C (100 m), A-B (90 m), B-C (110 m). Persimpangan D terhubung 3 lengan sehingga langsung teridentifikasi sebagai simpul ganjil (deg=3). Latihan: selesaikan tabulasi sisa 10 ruas sehingga jumlah derajat tepat 30 dan seluruh kawasan terhubung.</p>
  <h4>Batas Cakupan</h4><p>Data kawasan merupakan kasus simulasi pedagogis yang dirancang terukur agar seluruh perhitungan dapat diaudit manual.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan aturan pemodelan Bab 9 Subbab A pada dataset utuh.</p>
  </details>
  <details>
  <summary><h3>B. Audit konektivitas, tabel derajat, dan identifikasi V_odd</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan uji keputusan pra-optimasi untuk menentukan apakah jaringan dapat disapu tanpa pengulangan ruas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun tabel derajat lengkap, menguji konektivitas dari depot D, dan mendaftar seluruh simpul berderajat ganjil.</p>
  <h4>Poin bahasan</h4><p>Uji BFS/DFS dari Depot D; penghitungan deg(v) per simpul; konfirmasi paritas genap total dan |V_odd| = 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Tahap diagnostik menetapkan besarnya defisit Eulerian sebelum proses optimasi jarak mati dimulai. (Rujukan: Kwan (1962), Edmonds &amp; Johnson (1973), Hierholzer (1873)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika terhubung dan |V_odd| = 4 (misal {D, E, G, I}), maka tidak ada sirkuit Euler murni. Karena truk penyapu wajib berangkat dan kembali ke depot D, diperlukan eulerisasi melalui pencocokan sempurna minimum atas 4 simpul ganjil tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan derajat terverifikasi: D=3, A=4, B=4, C=2, E=3, F=2, G=3, H=4, I=3, J=2 (jumlah = 30 = 2*15!). Empat simpul ganjil: {D, E, G, I}. Tidak ada jalan buntu (semua deg &gt;= 2). Latihan: jika satu ruas tambahan dibuka antara E dan G, hitung ulang |V_odd| dan jelaskan perubahannya.</p>
  <h4>Batas Cakupan</h4><p>Audit ini mengasumsikan seluruh ruas dapat dilalui truk penyapu dengan lebar cukup.</p>
  <h4>Keterkaitan</h4><p>Memakai pohon keputusan Bab 5 dan daftar periksa Bab 11.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi pencocokan lintasan terpendek (Eulerisasi CPP)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak terpendek antar keempat simpul ganjil dan memilih pasangan duplikasi berbiaya paling kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun matriks jarak 4x4 antar {D,E,G,I}, mengevaluasi 3 pencocokan sempurna, dan menetapkan himpunan sisi duplikat optimal.</p>
  <h4>Poin bahasan</h4><p>Evaluasi 3 pasangan: (DE)(GI), (DG)(EI), (DI)(EG); pemilihan minimum; pembentukan multigraf Eulerian G'.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak mati (deadhead) minimum D* adalah nilai minimum dari jumlah dua lintasan terpendek yang memasangkan keempat simpul ganjil. (Rujukan: Kwan (1962), Edmonds &amp; Johnson (1973), Hierholzer (1873)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Misalkan jarak terpendek terukur adalah d(D,E)=160 m, d(G,I)=180 m, d(D,G)=220 m, d(E,I)=200 m, d(D,I)=250 m, d(E,G)=210 m. Bandingkan: (DE)+(GI) = 340 m; (DG)+(EI) = 420 m; (DI)+(EG) = 460 m. Pemenang optimal ialah (DE)+(GI) dengan tambahan jarak mati tepat 340 m!</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio efisiensi rute = L_0 / (L_0 + D*) = 1920 / (1920 + 340) = 1920 / 2260 approx 84,96%. Dengan menggandakan sisi-sisi di sepanjang lintasan terpendek D–E dan G–I, derajat {D, E, G, I} masing-masing naik +1 (genap) dan simpul perantara naik +2 (tetap genap). Latihan: uji bagaimana keputusan pasangan berubah jika ruas terpendek D–E sedang diperbaiki.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan jarak dua arah simetris dan tanpa penalti belok kanan/kiri.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode Edmonds–Johnson (1973) kasus 4 simpul ganjil dari Bab 15 Subbab C.</p>
  </details>
  <details>
  <summary><h3>D. Konstruksi sirkuit Euler final memakai Hierholzer dan verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan belok operasional truk penyapu pada multigraf G' dan memvalidasi kelengkapannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjalankan algoritma Hierholzer pada multigraf G' hasil eulerisasi dan membuktikan seluruh ruas tercakup.</p>
  <h4>Poin bahasan</h4><p>Penyusunan siklus awal dari depot D; penyambungan siklus sisa; penulisan log rute dengan ID sisi unik; audit 5 langkah.</p>
  <h4>Definisi &amp; notasi</h4><p>Sirkuit operasional final memuat 15 ruas pelayanan asli ditambah k_dup ruas duplikat (deadhead) yang berawal dan berakhir tepat di depot D. (Rujukan: Kwan (1962), Edmonds &amp; Johnson (1973), Hierholzer (1873)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi wajib: (1) setiap dari 15 ID sisi asli muncul minimal sekali; (2) setiap ID sisi duplikat muncul tepat dua kali; (3) total panjang lintasan sama dengan L_0 + D* = 2.260 m; (4) simpul awal dan akhir sama-sama D.</p>
  <h4>Contoh &amp; latihan</h4><p>Catat secara terpisah segmen mana yang berstatus 'sapu aktif' (kunjungan pertama tiap sisi) dan segmen mana yang berstatus 'transit deadhead' (kunjungan kedua sisi duplikat) sehingga operator dapat mematikan sikat penyapu untuk menghemat bahan bakar dan keausan. Latihan: jalankan cek apakah menukar arah sirkuit mengubah total jarak atau efisiensi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempertimbangkan batas kapasitas tangki air/sampah (memerlukan ekstensi CARP).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan algoritma Hierholzer Bab 6 dengan daftar periksa validasi Bab 11 Subbab E.</p>
  </details>
  <details>
  <summary><h3>E. Analisis sensitivitas satu arah dan ringkasan rekomendasi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi dampak apabila sebagian ruas diubah menjadi satu arah serta menyusun rekomendasi operasional akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan model dari tak berarah menjadi model dua-pass berarah dan membandingkan jarak totalnya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan skenario: satu-pass eulerisasi (2.260 m) vs dua-pass berarah penuh (2 * 1.920 m = 3.840 m); kapan dua-pass justru wajib (jalan arteri lebar); penutup dan transisi ke Buku 21.</p>
  <h4>Definisi &amp; notasi</h4><p>Model dua-pass berarah memecah setiap ruas dua arah menjadi dua busur berlawanan arah sehingga graf otomatis Eulerian tanpa pencocokan tambahan. (Rujukan: Kwan (1962), Edmonds &amp; Johnson (1973), Hierholzer (1873)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih jarak tempuh antara dua-pass dan satu-pass optimal adalah 3.840 - 2.260 = 1.580 m. Pada jalan lingkungan sempit yang dapat disapu sekali jalan, skenario satu-pass menghemat 41,1% jarak tempuh (1.580 / 3.840).</p>
  <h4>Contoh &amp; latihan</h4><p>Rekomendasi hibrida praktis: gunakan dua-pass untuk jalan arteri utama (lebar &gt; 7 m) dan satu-pass eulerisasi untuk gang perumahan (lebar &lt; 4 m) — inilah bentuk nyata aplikasi teori graf Euler dalam manajemen kota. Latihan: hitung total jarak rute bila tepat 4 ruas arteri wajib disapu dua arah sedangkan 11 ruas sisanya cukup satu arah.</p>
  <h4>Batas Cakupan</h4><p>Kajian ini mengakhiri Buku 20; pembahasan kunjungan titik (Hamilton/TSP) dilanjutkan pada Buku 21 dan graf planar pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 20 dan menjadi jembatan transisi mulus ke Buku 21.</p>
  </details>
</details>


<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Biggs, N. L., Lloyd, E. K., &amp; Wilson, R. J. (1976). <em>Graph Theory 1736–1936</em>. Oxford University Press. (ISBN 0-19-853901-0).</li>
  <li>Bondy, J. A., &amp; Murty, U. S. R. (2008). <em>Graph Theory</em>. Springer (Graduate Texts in Mathematics 244). DOI: 10.1007/978-1-84628-970-5.</li>
  <li>Diestel, R. (2017). <em>Graph Theory</em> (5th ed.). Springer (Graduate Texts in Mathematics 173).</li>
  <li>Edmonds, J., &amp; Johnson, E. L. (1973). Matching, Euler tours and the Chinese postman. <em>Mathematical Programming</em>, 5(1), 88–124.</li>
  <li>Euler, L. (1736/1741). Solutio problematis ad geometriam situs pertinentis. <em>Commentarii Academiae Scientiarum Petropolitanae</em>, 8, 128–140 (E53; Opera Omnia Series 1, Vol. 7, pp. 1–10).</li>
  <li>Fleury (1883). Deux problèmes de géométrie de situation. <em>Journal de mathématiques élémentaires</em>, 257–261.</li>
  <li>Hierholzer, C. (1873). Ueber die Möglichkeit, einen Linienzug ohne Wiederholung und ohne Unterbrechung zu umfahren. <em>Mathematische Annalen</em>, 6(1), 30–32. DOI: 10.1007/BF01442866.</li>
  <li>Kwan, M.-K. (1962). Graphic programming using odd or even points. <em>Chinese Mathematics</em>, 1, 273–277.</li>
  <li>Pevzner, P. A., Tang, H., &amp; Waterman, M. S. (2001). An Eulerian path approach to DNA fragment assembly. <em>Proceedings of the National Academy of Sciences (PNAS)</em>, 98(17), 9748–9753. DOI: 10.1073/pnas.171285098.</li>
  <li>van Aardenne-Ehrenfest, T., &amp; de Bruijn, N. G. (1951). Circuits and trees in oriented linear graphs. <em>Simon Stevin</em>, 28, 203–217.</li>
</ul>
