<h1>Jalur dan Siklus Hamilton</h1>

<p><strong>Catatan:</strong> Blueprint ini merancang struktur buku <em>Jalur dan Siklus Hamilton</em> (Bidang 01. MATEMATIKA — Cabang 06. Matematika Diskrit — Rumpun 04. Teori Graf Dasar). Cakupan buku meliputi definisi jalur dan siklus Hamilton, permainan Icosian dodekahedron, graf traceable, perbandingan struktural dengan jalur dan sirkuit Euler, syarat cukup Dirac, Ore, Bondy-Chvátal, dan batas sisi, pembuktian graf non-Hamiltonian lewat c(G - S), argumen bipartit hitam-putih, sisi wajib derajat 2, dan graf Petersen, pencarian runut balik dan dua pena, keluarga graf lengkap K_n, graf bipartit K_{m,n}, graf papan catur dan heuristik Warnsdorff, pengantar rute keliling TSP beserta heuristik tetangga terdekat/sisi termurah/2-opt, tabel kasus klasik, katalog kesalahan umum, latihan bertahap, soal cerita rute kunjungan, penaksiran banyak siklus, serta kajian kasus rute antar kecamatan.</p>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> jalur dan siklus Hamilton beserta sifat keberadaannya; jalur serta sirkuit Euler menjadi milik Buku 20, graf planar dan formula Euler menjadi milik Buku 22, pewarnaan graf menjadi milik Buku 23, pohon menjadi milik Buku 24–25, penelusuran jalur umum menjadi milik Buku 28, dan kecocokan menjadi milik Buku 30.</p>

<details>
<summary><h2>Bab 1: Gagasan jalur Hamilton</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan konsep mengunjungi setiap simpul graf tepat satu kali beserta sejarah singkat permainan Icosian Hamilton dan contoh dasar pada graf kecil.</p>

  <details>
  <summary><h3>A. Definisi jalur Hamilton pada graf sederhana</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jalur biasa yang boleh melewatkan simpul dari jalur Hamilton yang wajib melintasi seluruh himpunan simpul V(G).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan jalur Hamilton secara formal dan memeriksa apakah urutan simpul tertentu merupakan jalur Hamilton pada graf sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pertama: setiap simpul v in V(G) muncul tepat satu kali dalam urutan.</li>
    <li>Syarat kedua: setiap pasangan simpul berurutan terhubung oleh sebuah sisi di E(G).</li>
    <li>Panjang jalur Hamilton selalu tepat |V(G)| - 1 sisi.</li>
    <li>Tidak diwajibkan kembali ke simpul awal (berbeda dari siklus Hamilton).</li>
    <li>Notasi graf G = (V, E) dengan n = |V| simpul.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf sederhana tak berarah G = (V, E) dengan n = |V| &gt;= 1, jalur Hamilton (Hamiltonian path) adalah lintasan sederhana v_1, v_2, ..., v_n sehingga {v_i, v_{i+1}} in E(G) untuk seluruh 1 &lt;= i &lt;= n - 1 dan V(G) = {v_1, v_2, ..., v_n} dengan semua v_i berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar cek jalur Hamilton P = (v_1, ..., v_n): (1) |P| = n simpul; (2) semua simpul berbeda (tidak ada ulang); (3) semua n - 1 pasangan berurutan adalah sisi valid di E(G).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf lintasan P_4 dengan sisi {1,2}, {2,3}, {3,4}, urutan 1-2-3-4 adalah jalur Hamilton (4 simpul berbeda, 3 sisi valid). Latihan: Pada graf bintang K_{1,3} dengan pusat 0 dan daun 1, 2, 3, apakah terdapat jalur Hamilton? Kunci: Tidak; setiap simpul daun hanya bertetangga dengan 0 sehingga mengunjungi 2 daun sudah memaksa melewati 0 dua kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas jalur Hamilton pada graf sederhana tak berarah; sirkuit/jalur Euler menjadi milik Buku 20, sedangkan algoritma pencarian jalur umum (DFS/BFS) menjadi milik Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi utama sebelum siklus Hamilton di Bab 2. Sumber: Rosen (2019), §10.5; West (2001), §7.2, hlm. 286.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap lintasan yang melewati seluruh simpul namun mengulang satu simpul jembatan masih sah sebagai jalur Hamilton.</p>
  </details>

  <details>
  <summary><h3>B. Latar sejarah: permainan Icosian pada dodekahedron</h3></summary>
  <p><strong>Catatan:</strong> Mengangkat teka-teki William Rowan Hamilton (1857) yang melahirkan istilah jalur dan siklus Hamilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami asal-usul masalah Hamilton pada graf rangka dodekahedron beraturan (20 simpul, 30 sisi, derajat 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur graf dodekahedron: n = 20 simpul, m = 30 sisi, seluruh simpul berderajat 3.</li>
    <li>Tujuan permainan: memulai di satu kota, mengunjungi 20 kota tepat sekali, lalu kembali ke kota awal.</li>
    <li>Penggambaran proyeksi datar dodekahedron untuk mempermudah pelacakan rute.</li>
    <li>Perbedaan sejarah Hamilton (tahun 1857, simpul) dengan jembatan Königsberg Euler (tahun 1736, sisi).</li>
    <li>Keberadaan banyak solusi berbeda akibat simetri tinggi graf dodekahedron.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf dodekahedron adalah graf 3-reguler planar dengan 20 simpul, 30 sisi, dan 12 muka segilima yang merepresentasikan titik sudut bangun ruang dodekahedron beraturan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat hitung dodekahedron: n = 20, m = 30, derajat seragam d(v) = 3; setiap jalur Hamilton memakai 19 sisi, dan setiap siklus Hamilton memakai 20 sisi (menyisakan 10 sisi tak terpakai).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada proyeksi datar 20 simpul yang tersusun sebagai tiga cincin (5 luar, 10 tengah, 5 dalam), setiap siklus Hamilton melewati seluruh 20 simpul dan meninggalkan tepat 1 sisi tak terpakai pada masing-masing simpul (derajat 3 dikurangi 2 = 1), sehingga total 20/2 = 10 sisi tidak terpakai. Latihan: Berapa sisi graf dodekahedron yang TIDAK dilewati oleh sebuah siklus Hamilton? Kunci: m - n = 30 - 20 = 10 sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Sejarah dan struktur dasar saja; sifat planaritas dodekahedron (V - E + F = 2) menjadi milik Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani intuisi teka-teki menuju kajian kasus rute keliling di Bab 10. Sumber: Rosen (2019), §10.5; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan permainan Icosian dengan masalah Euler pada dodekahedron (dodekahedron justru tidak punya sirkuit Euler karena semua simpulnya berderajat ganjil 3).</p>
  </details>

  <details>
  <summary><h3>C. Graf dapat ditelusuri (traceable) dan contoh dasarnya</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan istilah traceable graph untuk graf yang memuat jalur Hamilton beserta keluarga graf dasar yang selalu memilikinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali graf lintasan P_n, siklus C_n, graf lengkap K_n, dan graf roda W_n sebagai graf yang selalu memiliki jalur Hamilton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi graf traceable: graf yang memiliki setidaknya satu jalur Hamilton.</li>
    <li>Setiap P_n (n &gt;= 1) memiliki tepat satu jalur Hamilton (hingga pembalikan arah).</li>
    <li>Setiap C_n (n &gt;= 3) bersifat traceable dengan mulai dari simpul mana pun.</li>
    <li>Setiap K_n (n &gt;= 1) bersifat traceable untuk sembarang permutasi simpul.</li>
    <li>Graf yang punya siklus Hamilton otomatis traceable, tetapi kebalikannya tidak berlaku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf G disebut graf yang dapat ditelusuri (traceable graph) apabila G memuat sedikitnya satu jalur Hamilton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Implikasi satu arah: G Hamiltonian =&gt; G traceable. Untuk G = P_n (n &gt;= 2): traceable, tetapi tidak Hamiltonian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P_3 (1-2-3), jalur Hamilton ada (1-2-3), tetapi tidak ada siklus yang memuat 1, 2, dan 3 tanpa mengulang simpul. Latihan: Apakah graf roda W_4 (1 pusat dan 4 simpul keliling) memiliki jalur Hamilton? Kunci: Ya; mulai dari pusat ke satu simpul keliling lalu ikuti seluruh keliling: c-v_1-v_2-v_3-v_4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan sifat traceable pada keluarga dasar; graf lengkap secara mendalam dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 2 (siklus Hamilton) dan Bab 11 (tabel kasus). Sumber: West (2001), §7.2; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa setiap graf terhubung sederhana pasti memiliki jalur Hamilton (kontra-contoh: bintang K_{1,3}).</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh simpul berderajat 1 dan simpul terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batasan langsung bahwa simpul berderajat 1 hanya boleh menjadi ujung awal atau akhir jalur Hamilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggugurkan keberadaan jalur Hamilton secara instan jika terdapat lebih dari dua simpul berderajat 1 atau ada simpul terisolasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul terisolasi (derajat 0) langsung menggugurkan jalur Hamilton untuk n &gt;= 2.</li>
    <li>Setiap simpul berderajat 1 hanya punya satu sisi, sehingga wajib menjadi ujung jalur.</li>
    <li>Karena jalur hanya punya 2 ujung, graf dengan &gt;= 3 daun tidak mungkin memiliki jalur Hamilton.</li>
    <li>Graf dengan tepat 2 daun hanya dapat memulai dan mengakhiri jalurnya di kedua daun tersebut.</li>
    <li>Dampak pemutusan graf (tidak terhubung) terhadap keberadaan jalur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpul daun (pendant vertex) adalah simpul berderajat 1. Dalam setiap jalur Hamilton pada graf dengan n &gt;= 2, setiap simpul daun wajib menjadi simpul awal v_1 atau simpul akhir v_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat perlu jalur Hamilton (n &gt;= 2): (1) G terhubung; (2) banyak simpul berderajat 1 paling banyak 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pohon berbentuk huruf Y dengan 1 simpul pusat dan 3 cabang daun memiliki 3 simpul berderajat 1, sehingga mustahil memiliki jalur Hamilton. Latihan: Jika graf G terhubung memiliki n = 6 simpul dengan tepat dua simpul berderajat 1, di mana saja jalur Hamilton boleh dimulai? Kunci: Hanya di salah satu dari dua simpul berderajat 1 tersebut dan harus berakhir di yang lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk syarat perlu jalur Hamilton; daftar syarat perlu graf non-Hamiltonian lengkap dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan teknik eliminasi cepat pada Bab 6 dan Bab 13. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai syarat 'maksimal dua simpul berderajat 1' untuk membenarkan bahwa graf PASTI memiliki jalur Hamilton (itu hanya syarat perlu, bukan cukup).</p>
  </details>

  <details>
  <summary><h3>E. Jalur Hamilton pada graf berarah (sekilas konsep)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan variasi jalur Hamilton berarah di mana arah panah wajib dipatuhi, khususnya pada graf turnamen kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan jalur Hamilton tak berarah dari jalur Hamilton berarah serta mencari jalur berarah pada graf 3–4 simpul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada digraf D = (V, A), tiap langkah (v_i, v_{i+1}) wajib berupa busur searah.</li>
    <li>Graf turnamen: orientasi lengkap dari graf lengkap K_n.</li>
    <li>Teorema Rédei: setiap graf turnamen memuat sedikitnya satu jalur Hamilton berarah.</li>
    <li>Perbandingan: K_4 berarah mungkin tak punya siklus Hamilton berarah, namun tetap punya jalur berarah.</li>
    <li>Contoh aplikasi pada urutan pemeringkatan pemain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur Hamilton berarah pada digraf D = (V, A) adalah barisan semua simpul v_1, ..., v_n berbeda sehingga terdapat busur berarah v_i -&gt; v_{i+1} untuk setiap 1 &lt;= i &lt;= n - 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan penyisipan induktif pada turnamen: jika v_1-&gt;...-&gt;v_k adalah jalur berarah dan w simpul baru, maka w dapat disisipkan di awal (jika w-&gt;v_1), di akhir (jika v_k-&gt;w), atau di antara v_i-&gt;w-&gt;v_{i+1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada turnamen 3 simpul A-&gt;B, B-&gt;C, A-&gt;C (transitif), jalur Hamilton berarah tunggalnya adalah A-&gt;B-&gt;C. Latihan: Jika ada jalur 1-&gt;2-&gt;3 dan simpul baru 4 memiliki busur 1-&gt;4, 4-&gt;2, 4-&gt;3, di mana 4 disisipkan? Kunci: Di antara 1 dan 2, menghasilkan jalur 1-&gt;4-&gt;2-&gt;3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan konsep dasar saja; sebagian besar buku ini berfokus pada graf sederhana tak berarah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan kasus khusus pemeringkatan rute di Bab 15. Sumber: West (2001), §7.2; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menelusuri busur melawan arah panah saat memeriksa jalur Hamilton pada graf berarah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Siklus Hamilton</h2></summary>
<p><strong>Catatan:</strong> Membahas lintasan tertutup yang kembali ke simpul asal setelah mengunjungi seluruh simpul tepat sekali, sifat subgraf siklus merentang, dan syarat perlu dasar.</p>

  <details>
  <summary><h3>A. Definisi siklus Hamilton dan graf Hamiltonian</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan siklus Hamilton sebagai siklus merentang yang panjangnya tepat sama dengan banyak simpul n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan siklus Hamilton dari jalur Hamilton maupun siklus biasa yang tidak memuat semua simpul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: siklus C = (v_1, v_2, ..., v_n, v_1) yang memuat seluruh V(G).</li>
    <li>Panjang siklus tepat n sisi dengan n &gt;= 3 pada graf sederhana.</li>
    <li>Penggunaan setiap simpul tepat satu kali (kecuali v_1 yang diulang di akhir sebagai penutup).</li>
    <li>Sifat rotasi dan pembalikan: siklus 1-2-3-4-1 sama dengan 2-3-4-1-2 dan 1-4-3-2-1.</li>
    <li>Istilah graf Hamiltonian untuk graf yang memiliki minimal satu siklus Hamilton.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf sederhana G = (V, E) dengan n &gt;= 3, siklus Hamilton (Hamiltonian cycle) adalah siklus v_1, v_2, ..., v_n, v_1 yang memuat seluruh n simpul di V(G) tepat satu kali (selain penutup v_1). Graf yang memuatnya disebut graf Hamiltonian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat validitas C = (v_1, ..., v_n, v_1): (1) n &gt;= 3; (2) {v_1, ..., v_n} = V(G) semua berbeda; (3) {v_i, v_{i+1}} in E(G) untuk 1 &lt;= i &lt;= n - 1 dan {v_n, v_1} in E(G).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf C_5 (1-2-3-4-5-1), ada 5 sisi dan semua simpul tercakup sehingga C_5 Hamiltonian. Sebaliknya pada graf dua segitiga yang berbagi satu simpul (dasi kupu-kupu, n = 5), tidak ada siklus Hamilton karena pusat harus dikunjungi dua kali. Latihan: Apakah graf lengkap K_2 Hamiltonian? Kunci: Tidak; graf sederhana memerlukan minimal n = 3 simpul untuk membentuk siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas siklus Hamilton graf sederhana tak berarah; tidak mencakup siklus Euler (Buku 20) maupun sifat planar (Buku 22).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep jalur Hamilton di Bab 1. Sumber: West (2001), §7.2, hlm. 286; Diestel (2017), Ch. 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira graf dua segitiga yang berbagi satu simpul memiliki siklus Hamilton karena semua simpul berderajat genap (itu ciri Euler, bukan Hamilton).</p>
  </details>

  <details>
  <summary><h3>B. Syarat perlu derajat minimum &gt;= 2 dan ketiadaan titik potong</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dua uji penolakan instan sebelum menghabiskan waktu mencari siklus Hamilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi alasan cepat kegagalan siklus Hamilton bila terdapat simpul berderajat &lt;= 1, jembatan, atau titik artikulasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap simpul pada siklus Hamilton menyumbang tepat 2 sisi ke siklus, sehingga deg(v) &gt;= 2 wajib berlaku.</li>
    <li>Jika ada jembatan (sisi potong), tidak mungkin siklus melewati seluruh simpul.</li>
    <li>Jika ada titik potong (cut vertex) v, penghapusan v memisahkan graf menjadi &gt;= 2 komponen sehingga siklus mustahil.</li>
    <li>Graf Hamiltonian selalu bersifat 2-terhubung (2-connected).</li>
    <li>Peringatan: graf 2-terhubung tetap belum tentu Hamiltonian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpul v disebut titik potong (cut vertex) jika G - v memiliki lebih banyak komponen terhubung daripada G. Graf terhubung dengan n &gt;= 3 tanpa titik potong disebut 2-terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat perlu Hamiltonian (n &gt;= 3): delta(G) &gt;= 2, G tidak memiliki jembatan, dan G bersifat 2-terhubung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf dua segitiga yang terhubung satu jembatan (barbell graph, n = 6), semua simpul berderajat &gt;= 2, namun adanya jembatan langsung menggugurkan siklus Hamilton. Latihan: Mengapa graf roda W_n (n &gt;= 3) lolos uji syarat perlu ini? Kunci: Seluruh simpul keliling berderajat 3, pusat berderajat n &gt;= 3, dan tidak ada titik potong.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pengujian perlu cepat; perluasan teorema komponen penghapusan himpunan S dibahas di Bab 5.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 1.D dan menjadi pintu masuk Bab 5. Sumber: West (2001), §7.2, hlm. 287; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira graf 2-terhubung berderajat minimum &gt;= 2 pasti memiliki siklus Hamilton (kontra-contoh: graf bipartite K_{2,3}).</p>
  </details>

  <details>
  <summary><h3>C. Membaca siklus Hamilton sebagai subgraf 2-reguler terhubung</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan cara pandang pemangkasan sisi: mencari siklus Hamilton berarti memilih tepat n sisi sehingga tiap simpul berderajat tepat 2 dan tetap terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan 'tepat dua sisi terpilih per simpul' untuk membangun atau menggugurkan siklus Hamilton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap simpul pada siklus H memiliki tepat 2 sisi terpilih (deg_H(v) = 2).</li>
    <li>Aturan paksa: jika simpul v berderajat 2, kedua sisi di v WAJIB masuk ke siklus Hamilton.</li>
    <li>Aturan hapus: bila 2 sisi di v sudah terpilih, semua sisi lain di v WAJIB dibuang.</li>
    <li>Aturan cegah sub-siklus: sisi yang menutup siklus lebih pendek dari n DILARANG dipilih.</li>
    <li>Trik ini sangat efektif pada graf kisi, dodekahedron, dan graf simpul kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor-2 terhubung adalah subgraf merentang H dari G sedemikian sehingga deg_H(v) = 2 untuk setiap v in V(G) dan H terhubung; definisi ini persis setara dengan siklus Hamilton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan 3 langkah untuk himpunan sisi kandidat H: (1) Wajibkan semua sisi yang menempel pada simpul berderajat 2; (2) Hapus sisa sisi pada simpul yang sudah memiliki 2 sisi di H; (3) Hindari siklus berpanjang k &lt; n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika simpul u berderajat 2 bertetangga dengan x dan y, maka sisi ux dan uy otomatis wajib masuk H. Bila ternyata x sudah memiliki 2 sisi lain di H (sehingga simpul x berderajat 3 di H), langsung timbul kontradiksi dan G tidak Hamiltonian. Latihan: Jika graf Hamiltonian G memiliki n = 8 simpul dan m = 14 sisi, berapa banyak sisi yang harus dihapus agar tersisa tepat satu siklus Hamilton? Kunci: m - n = 14 - 8 = 6 sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai kerangka deduksi manual; algoritma pencarian backtrack sistematis diulas di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi senjata utama di Bab 5 (graf tanpa siklus Hamilton) dan Bab 13–14. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih tepat 2 sisi di setiap simpul lalu menganggap selesai tanpa memeriksa bahwa hasilnya terpecah menjadi dua siklus kecil yang terpisah.</p>
  </details>

  <details>
  <summary><h3>D. Menambahkan dan menghapus sisi: pengaruh pada sifat Hamiltonian</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat monoton: menambah sisi tidak pernah merusak siklus Hamilton, sedangkan menghapus sisi dapat merusaknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan sifat subgraf merentang untuk segera menyimpulkan graf G Hamiltonian bila memuat subgraf merentang Hamiltonian H.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika G memiliki siklus Hamilton, menambahkan sisi baru apa pun tetap mempertahankan sifat Hamiltonian.</li>
    <li>Jika H subgraf merentang Hamiltonian dari G, maka G pasti Hamiltonian.</li>
    <li>Sebaliknya, jika G tidak Hamiltonian, menghapus sisi mana pun tidak akan menjadikannya Hamiltonian.</li>
    <li>Keunggulan sifat ini: cukup cari satu cincin luar atau pola merentang yang sudah dikenal.</li>
    <li>Perbedaan tajam dengan sifat Euler (menambah sisi justru bisa merusak paritas derajat genap!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat Hamiltonian bersifat monoton naik terhadap penambahan sisi: bila H &lt;= G dengan V(H) = V(G) dan H Hamiltonian, maka G juga Hamiltonian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>V(H) = V(G), E(H) subset E(G), H Hamiltonian =&gt; G Hamiltonian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Graf prismatik atau graf roda W_n memiliki subgraf merentang siklus C_n sehingga langsung dijamin Hamiltonian tanpa memeriksa sisi dalam lainnya. Latihan: Jika G tidak Hamiltonian, apakah G' = G - e (satu sisi dihapus) mungkin menjadi Hamiltonian? Kunci: Tidak mungkin, karena siklus di G' otomatis juga ada di G.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pada operasi tambah/hapus sisi; operasi tambah/hapus simpul mengubah |V| dan memerlukan pemeriksaan ulang.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas perbedaan mendalam terhadap graf Euler pada Bab 3. Sumber: West (2001), §7.2; Diestel (2017), Ch. 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menambahkan satu sisi pada graf Hamiltonian dapat membuat simpul jadi berderajat ganjil dan merusak siklus (kekeliruan mencampur aturan Euler).</p>
  </details>

  <details>
  <summary><h3>E. Perhitungan banyak simpul dan sisi pada contoh graf klasik</h3></summary>
  <p><strong>Catatan:</strong> Menelaah keberadaan siklus Hamilton pada graf piramida, prisma segitiga/segiempat, dan kubus Q_3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan siklus Hamilton eksplisit pada kubus Q_3 dan prisma beraturan serta mencatat ciri simetrisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Graf kubus Q_3 (8 simpul, 12 sisi, 3-reguler): memuat siklus Hamilton (kode Gray 3-bit).</li>
    <li>Graf prisma segitiga (6 simpul, 9 sisi): naik-keliling-turun-keliling membentuk siklus Hamilton.</li>
    <li>Graf oktahedron (6 simpul, 12 sisi, 4-reguler): Hamiltonian.</li>
    <li>Graf Petersen (10 simpul, 15 sisi, 3-reguler): terkenal traceable tetapi TIDAK Hamiltonian.</li>
    <li>Pencatatan cepat pada tabel perbandingan keluarga graf.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf kubus Q_d memiliki simpul berupa string biner panjang d (sebanyak 2^d simpul) dengan dua simpul bertetangga bila berbeda tepat di satu posisi bit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk Q_3: n = 8, m = 12, satu siklus Hamilton diberikan oleh urutan kode Gray: 000-001-011-010-110-111-101-100-000.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada prisma segiempat (kubus Q_3), urutan 000-001-011-010 melintasi muka bawah, sisi 010-110 naik ke muka atas, lalu 110-111-101-100-000 menutup seluruh simpul. Latihan: Tentukan berapa banyak sisi yang tersisa tak terpakai pada siklus Hamilton graf Q_3. Kunci: m - n = 12 - 8 = 4 sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf klasik berdimensi kecil; tidak membahas pembuktian umum kode Gray n-bit.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bahan konkret untuk tabel kasus di Bab 11. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira graf Petersen memiliki siklus Hamilton karena bersifat 3-reguler dan 3-terhubung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Perbedaan dengan Euler</h2></summary>
<p><strong>Catatan:</strong> Membedakan secara tegas masalah kunjungan simpul (Hamilton) dari masalah penelusuran sisi (Euler) agar tidak terjadi pencampuran teorema maupun kriteria derajat.</p>

  <details>
  <summary><h3>A. Fokus objek: mengunjungi semua simpul versus semua sisi</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan definisi inti, panjang lintasan, dan larangan pengulangan pada kedua konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan empat perbedaan struktural utama antara sirkuit Euler dan siklus Hamilton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Euler: wajib melewati tiap SISI tepat sekali (simpul boleh diulang).</li>
    <li>Hamilton: wajib melewati tiap SIMPUL tepat sekali (sisi boleh dilewatkan).</li>
    <li>Panjang sirkuit Euler adalah m = |E(G)| sisi.</li>
    <li>Panjang siklus Hamilton adalah n = |V(G)| sisi.</li>
    <li>Contoh langsung: pada graf lengkap K_4, siklus Hamilton ada, tetapi sirkuit Euler tidak ada (semua derajat 3).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sirkuit Euler adalah jejak tertutup yang memuat setiap sisi di E(G) tepat satu kali; siklus Hamilton adalah siklus yang memuat setiap simpul di V(G) tepat satu kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan cepat: Euler &lt;-&gt; semua sisi (panjang |E|, simpul boleh ulang); Hamilton &lt;-&gt; semua simpul (panjang |V|, sisi boleh lewat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf K_4 (n=4, m=6), siklus 1-2-3-4-1 melewati 4 simpul (Hamiltonian) namun melewatkan 2 sisi diagonal; tidak ada sirkuit Euler karena seluruh simpul berderajat 3 (ganjil). Latihan: Pada graf C_4, apakah ia Euler sekaligus Hamilton? Kunci: Ya; panjang keduanya sama-sama 4 karena m = n = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya perbandingan konseptual; teori dan algoritma konstruksi sirkuit Euler (Fleury/Hierholzer) tetap milik Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan miskonsepsi terbesar pembaca yang baru berpindah dari Buku 20 ke Buku 21. Sumber: Rosen (2019), §10.5; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa apakah sebuah graf Hamiltonian dengan menghitung banyaknya simpul berderajat ganjil.</p>
  </details>

  <details>
  <summary><h3>B. Matriks empat kuadran: contoh graf untuk tiap kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh graf konkret untuk keempat kombinasi (Ya/Ya, Ya/Tidak, Tidak/Ya, Tidak/Tidak) guna membuktikan kedua sifat saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun masing-masing satu contoh graf sederhana kecil untuk keempat kuadran Euler-Hamilton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Euler &amp; Hamilton: C_n (n &gt;= 3) dan K_5 (semua derajat genap 4).</li>
    <li>Euler tetapi tidak Hamilton: dua segitiga berbagi tepat satu simpul (dasi kupu-kupu, n = 5).</li>
    <li>Hamilton tetapi tidak Euler: K_4 (semua derajat 3) dan roda W_4 (4 simpul berderajat 3).</li>
    <li>Tidak Euler &amp; tidak Hamilton: pohon bintang K_{1,3} atau graf lintasan P_4 (untuk siklus/sirkuit).</li>
    <li>Kesimpulan: tidak ada implikasi logis satu arah maupun dua arah antara Euler dan Hamilton.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua sifat graf dikatakan independen secara logis apabila terdapat contoh nyata untuk keempat kombinasi kebenaran (B,B), (B,S), (S,B), dan (S,S).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kuadran: (E, H) = (Ya,Ya): C_4; (Ya,Tidak): dasi kupu-kupu (n=5); (Tidak,Ya): K_4; (Tidak,Tidak): K_{1,3}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf K_4, derajat tiap simpul adalah 3 (ganjil -&gt; bukan Euler), sedangkan 1-2-3-4-1 adalah siklus Hamilton. Pada graf dasi kupu-kupu (dua C_3 bertemu di simpul v), semua derajat genap (2 atau 4 -&gt; Euler), tetapi v adalah titik potong (bukan Hamilton). Latihan: Masukkan graf kubus Q_3 ke dalam kuadran yang tepat. Kunci: Tidak Euler (semua 8 simpul berderajat 3 ganjil), tetapi Hamiltonian (kode Gray).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk sirkuit tertutup; varian lintasan terbuka mengikuti logika analog yang ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung saat mengisi tabel kasus di Bab 11. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira graf yang memiliki sirkuit Euler pasti juga memiliki siklus Hamilton.</p>
  </details>

  <details>
  <summary><h3>C. Ketersediaan syarat perlu-dan-cukup vs ketiadaan kriteria tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesenjangan kesulitan teori: Euler memiliki karakterisasi lengkap (semua derajat genap + terhubung), sedangkan Hamilton tidak punya kriteria sederhana yang setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami mengapa penentuan siklus Hamilton memerlukan kombinasi syarat perlu, syarat cukup, dan pencarian sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Euler: syarat perlu-dan-cukup sangat sederhana dan dapat dicek dalam waktu linear.</li>
    <li>Hamilton: tidak diketahui karakterisasi tunggal sederhana (tergolong masalah sulit/NP-lengkap).</li>
    <li>Implikasi praktis: teorema Dirac dan Ore hanya cukup (bila gagal, graf masih mungkin Hamiltonian!).</li>
    <li>Pengujian penolakan memakai titik potong, bipartit tak seimbang, dan aturan derajat 2.</li>
    <li>Pentingnya memisahkan arah implikasi (=&gt;) dari ekuivalensi (&lt;=&gt;).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karakterisasi perlu-dan-cukup (iff) memberi kondisi yang selalu benar tepat ketika sifat berlaku. Untuk Hamilton, hanya tersedia berbagai syarat perlu terpisah dan syarat cukup terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Euler: G terhubung (non-terisolasi) &amp; semua deg(v) genap &lt;=&gt; G Euler. Hamilton: Syarat cukup =&gt; G Hamiltonian =&gt; Syarat perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Graf siklus C_6 memiliki semua simpul berderajat 2 (&lt; n/2 = 3), sehingga gagal uji Dirac, tetapi C_6 jelas Hamiltonian! Latihan: Jika suatu graf gagal memenuhi syarat Ore (ada u, v tak bertetangga dengan deg(u)+deg(v) &lt; n), apakah itu membuktikan graf tidak Hamiltonian? Kunci: Tidak; syarat Ore hanya syarat cukup, bukan syarat perlu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori formal NP-completeness secara mendalam selain konteks kesulitan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pola pikir tepat sebelum masuk ke Bab 4 (Syarat cukup) dan Bab 5 (Graf tanpa siklus). Sumber: Diestel (2017), Ch. 10; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'tidak memenuhi Dirac, jadi bukan graf Hamiltonian' — kesalahan logika klasik membalik implikasi.</p>
  </details>

  <details>
  <summary><h3>D. Dampak penambahan satu sisi terhadap Euler versus Hamilton</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kontras perilaku kedua sifat ketika graf dimodifikasi dengan menambah atau menghapus satu sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi akibat modifikasi lokal (+1 sisi) pada status Euler maupun Hamilton suatu graf.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada graf Euler, menambah 1 sisi baru membuat tepat 2 simpul berderajat ganjil sehingga sirkuit Euler langsung rusak.</li>
    <li>Pada graf Hamiltonian, menambah 1 sisi baru tidak pernah merusak siklus Hamilton.</li>
    <li>Menghapus sisi dari graf Hamiltonian dapat memutus siklusnya.</li>
    <li>Implikasi pemodelan: rute kunjungan kota (Hamilton) diuntungkan oleh jalan pintas baru.</li>
    <li>Sebaliknya, rute pengangkutan sampah/penyapuan jalan (Euler) harus menelusuri jalan baru tersebut juga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas modifikasi sisi mengukur apakah sifat graf tetap terjaga di bawah penambahan sisi baru e in E(K_n) \ E(G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika e ditambahkan ke G: (1) G Euler =&gt; G + e pasti bukan Euler (kecuali loop); (2) G Hamiltonian =&gt; G + e pasti tetap Hamiltonian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tambahkan satu diagonal pada C_4 (membentuk C_4 + e). Graf semula Euler &amp; Hamilton; setelah ditambah diagonal, 2 simpul menjadi berderajat 3 (Euler hilang), namun siklus 1-2-3-4-1 tetap ada (Hamilton bertahan). Latihan: Jika graf G hanya punya 1 siklus Hamilton dan salah satu sisi siklus itu dihapus, apakah G mungkin tetap Hamiltonian? Kunci: Tidak mungkin, karena siklus tunggal itu sudah terputus.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penambahan/penghapusan sisi tanpa menambah simpul baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan sifat monoton Bab 2.D terhadap sudut pandang pembanding Euler. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penambahan jalan/sisi baru selalu membuat jaringan lebih mudah diselesaikan untuk masalah Euler maupun Hamilton.</p>
  </details>

  <details>
  <summary><h3>E. Memilih model yang tepat pada soal cerita (Euler vs Hamilton)</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca menerjemahkan deskripsi soal dunia nyata ke masalah yang tepat: sapu semua jalan (Euler) atau kunjungi semua lokasi (Hamilton).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan skenario nyata seperti pengumpulan sampah, inspeksi kabel, kurir paket, dan wisata keliling kota ke dalam Euler atau Hamilton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kata kunci Euler: melewati setiap jalan/jembatan/kabel/pipa tepat sekali.</li>
    <li>Kata kunci Hamilton: mengunjungi setiap kota/gedung/kecamatan/titik tepat sekali.</li>
    <li>Trik cek: tanyakan 'apakah semua garis penghubung wajib dilewati, atau hanya titik tujuannya saja?'</li>
    <li>Kaitan biaya: rute keliling terpendek (TSP) berbasis siklus Hamilton.</li>
    <li>Persiapan soal cerita rute kunjungan di Bab 15 dan Bab 18.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemodelan lintasan diskrit memilih representasi Euler bila objek wajib kunjung adalah sisi (edge-covering), dan Hamilton bila objek wajib kunjung adalah simpul (vertex-covering).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan identifikasi: 'setiap sisi/jalan/jembatan' =&gt; Euler (Buku 20); 'setiap simpul/kota/pelanggan' =&gt; Hamilton (Buku 21).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Petugas pembersih jalan raya harus menyusuri seluruh ruas jalan -&gt; Euler. Salesman yang mengunjungi 8 toko dan pulang ke gudang -&gt; Hamilton. Latihan: Seorang teknisi harus memeriksa 10 menara pemancar tanpa perlu melalui seluruh jalur penghubung antar menara, lalu kembali ke kantor. Model mana yang tepat? Kunci: Siklus Hamilton.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya penentuan jenis model; penyelesaian optimasi bobot jarak terpendek (TSP) dibahas secara deskriptif di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka jalan ke syarat cukup Bab 4 serta aplikasi Bab 10 dan Bab 15. Sumber: Epp (2020), §10.1; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memodelkan rute kurir antar rumah sebagai masalah Euler padahal kurir tidak wajib melewati seluruh jalan buntu atau gang kosong.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Syarat cukup sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab inti enam subbab yang mengupas teorema Dirac, Ore, penguatan sisi, batas kelengkapan minimal, dan cara membuktikan eksistensi siklus maupun jalur Hamilton dari kepadatan derajat.</p>

  <details>
  <summary><h3>A. Teorema Dirac: derajat minimum minimal n/2</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan syarat cukup paling terkenal dan paling mudah diperiksa untuk keberadaan siklus Hamilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat Teorema Dirac (n &gt;= 3, delta(G) &gt;= n/2), menerapkannya dengan benar pada graf berderajat tinggi, dan memahami batas pakainya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat n &gt;= 3 wajib dipenuhi (gagal pada K_2 meski deg = 1 = 2/2).</li>
    <li>Batas derajat minimum delta(G) &gt;= n/2 (untuk n ganjil, setara ceil(n/2)).</li>
    <li>Penggunaan praktis: hitung nilai terkecil derajat simpul, lalu bandingkan dengan n/2.</li>
    <li>Teorema Dirac adalah syarat cukup (tidak semua graf Hamiltonian memenuhi Dirac).</li>
    <li>Contoh graf batas: K_{k,k} (n = 2k, delta = k = n/2) tepat memenuhi Dirac.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk graf sederhana G dengan n &gt;= 3 simpul, derajat minimum dinotasikan delta(G) = min_{v in V(G)} deg(v). Teorema Dirac (1952) menyatakan: jika delta(G) &gt;= n/2, maka G pasti Hamiltonian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>n &gt;= 3 dan deg(v) &gt;= n/2 untuk semua v in V(G) =&gt; G Hamiltonian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf sederhana dengan n = 7 simpul, nilai n/2 = 3,5. Karena derajat bilangan bulat, syarat Dirac menuntut delta(G) &gt;= 4. Jika semua simpul berderajat &gt;= 4, graf dijamin Hamiltonian. Latihan: Apakah graf siklus C_8 memenuhi Teorema Dirac? Kunci: Tidak, karena delta(C_8) = 2 &lt; 8/2 = 4 (meskipun C_8 jelas Hamiltonian).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf sederhana tanpa sisi ganda dan tanpa loop.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kasus khusus dari Teorema Ore (Subbab 4.B). Sumber: Rosen (2019), §10.5; West (2001), §7.2, hlm. 288; Diestel (2017), Ch. 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan n/2 ke bawah untuk n ganjil (misal untuk n = 7 menulis delta &gt;= 3 padahal 3 &lt; 3,5).</p>
  </details>

  <details>
  <summary><h3>B. Teorema Ore: jumlah derajat pasangan tak bertetangga &gt;= n</h3></summary>
  <p><strong>Catatan:</strong> Mengeneralisasi Dirac sehingga dapat menjamin sifat Hamiltonian bahkan saat beberapa simpul berderajat kurang dari n/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji Teorema Ore pada seluruh pasangan simpul tak bertetangga {u, v} dan menunjukkan hubungan langsungnya dengan Dirac.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat: n &gt;= 3, dan untuk setiap pasangan simpul berbeda u, v yang TIDAK bertetangga berlaku deg(u) + deg(v) &gt;= n.</li>
    <li>Jika G = K_n (tidak ada pasangan tak bertetangga), syarat terpenuhi secara hampa (vacuously true).</li>
    <li>Penurunan Dirac dari Ore: jika tiap simpul &gt;= n/2, jumlah dua simpul mana pun &gt;= n.</li>
    <li>Menguji hanya pasangan yang paling 'berisiko' (simpul berderajat paling kecil).</li>
    <li>Contoh graf yang lolos Ore tetapi gagal Dirac.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Ore (1960) menyatakan bahwa graf sederhana G dengan n &gt;= 3 simpul bersifat Hamiltonian apabila untuk setiap dua simpul berbeda u, v in V(G) dengan {u, v} not in E(G) berlaku deg(u) + deg(v) &gt;= n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk semua u != v dengan {u, v} not in E(G): deg(u) + deg(v) &gt;= n =&gt; G Hamiltonian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan G diperoleh dari K_5 dengan menghapus dua sisi yang berbagi satu simpul, yakni {a,b} dan {b,c}, sehingga barisan derajatnya (4, 4, 3, 3, 2) dengan deg(b) = 2, deg(a) = deg(c) = 3, dan deg(d) = deg(e) = 4. Graf ini gagal Teorema Dirac karena delta(G) = 2 &lt; 2,5, namun seluruh pasangan tak bertetangganya adalah {a,b} (jumlah 3 + 2 = 5 &gt;= 5) dan {b,c} (jumlah 2 + 3 = 5 &gt;= 5), sehingga lolos Teorema Ore. Latihan: Pada graf n = 6, simpul u berderajat 2 tidak bertetangga dengan simpul v. Berapa derajat minimal v agar pasangan ini lolos syarat Ore? Kunci: deg(v) &gt;= 6 - 2 = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf sederhana tak berarah; tidak menjamin keunikan siklus Hamilton.</p>
  <h4>Keterkaitan</h4>
  <p>Pengembangan langsung dari Teorema Dirac (Bab 4.A) dan dasar penutupan graf (Bab 4.D). Sumber: Rosen (2019), §10.5; West (2001), §7.2, hlm. 288-289.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa jumlah derajat pasangan yang BERTETANGGA alih-alih pasangan yang TIDAK bertetangga, atau salah menyimpulkan gagal Ore berarti bukan Hamiltonian.</p>
  </details>

  <details>
  <summary><h3>C. Syarat cukup untuk jalur Hamilton (batas (n-1)/2 dan n-1)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan versi Dirac dan Ore untuk jalur Hamilton dengan trik menambahkan satu simpul semu z yang terhubung ke semua simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan varian Dirac/Ore untuk menjamin keberadaan jalur Hamilton ketika graf gagal sedikit di bawah ambang siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi cerdas: tambahkan simpul baru z terhubung ke seluruh V(G) membentuk G' (memiliki n+1 simpul).</li>
    <li>G memiliki jalur Hamilton &lt;=&gt; G' memiliki siklus Hamilton.</li>
    <li>Versi Dirac jalur: n &gt;= 2 dan delta(G) &gt;= (n - 1)/2 =&gt; G traceable.</li>
    <li>Versi Ore jalur: deg(u) + deg(v) &gt;= n - 1 untuk setiap u, v tak bertetangga =&gt; G traceable.</li>
    <li>Uji konsistensi pada graf P_3 (n = 3, delta = 1 = (3-1)/2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk graf G dengan n simpul, graf perluasan G* diperoleh dengan menambah satu simpul baru z yang bertetangga dengan seluruh simpul di V(G). Menghapus z dari siklus Hamilton di G* menghasilkan jalur Hamilton di G.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Versi jalur (n &gt;= 2): (1) delta(G) &gt;= (n - 1)/2 =&gt; G traceable; (2) deg(u) + deg(v) &gt;= n - 1 (u, v tak bertetangga) =&gt; G traceable.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf n = 5 dengan delta(G) = 2 (seperti C_5 atau K_{2,3}), nilai (5-1)/2 = 2 terpenuhi, sehingga G dijamin memiliki jalur Hamilton (terlihat jelas pada K_{2,3}: a_1-b_1-a_2-b_2-a_3). Latihan: Buktikan memakai versi Ore jalur bahwa pada n = 4, graf bintang K_{1,3} tidak lolos uji. Kunci: Dua daun tak bertetangga memiliki jumlah derajat 1 + 1 = 2 &lt; 4 - 1 = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pembuktian eksistensi jalur; tidak menghasilkan daftar semua jalur yang mungkin.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung dengan konsep graf traceable di Bab 1.C. Sumber: West (2001), §7.2; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah simpul semu z tetapi lupa menaikkan jumlah simpul dari n menjadi n + 1 saat menerapkan Teorema Dirac/Ore ke G*.</p>
  </details>

  <details>
  <summary><h3>D. Ide penutupan graf (Bondy-Chvátal closure)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan gagasan iteratif menambah sisi {u, v} bila deg(u) + deg(v) &gt;= n tanpa mengubah sifat Hamiltonian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur penutupan graf pada graf kecil (n = 5–6) dan menyimpulkan graf Hamiltonian jika penutupannya menjadi K_n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lemma Ore: jika {u, v} not in E(G) dan deg(u) + deg(v) &gt;= n, maka G Hamiltonian &lt;=&gt; G + uv Hamiltonian.</li>
    <li>Penutupan c(G): ulangi penambahan sisi seperti itu sampai tidak ada pasangan yang memenuhi lagi.</li>
    <li>Penutupan graf bersifat unik (tidak bergantung pada urutan penambahan sisi).</li>
    <li>Jika c(G) = K_n, maka G pasti Hamiltonian.</li>
    <li>Contoh kasus: graf yang gagal Ore awal tetapi menjadi lengkap sesudah dua tahap penutupan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penutupan (closure) c(G) dari graf sederhana G berorde n adalah graf yang diperoleh dengan berulang kali menambahkan sisi di antara sepasang simpul tak bertetangga u, v yang memenuhi deg(u) + deg(v) &gt;= n hingga tidak ada lagi pasangan semacam itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teorema Bondy-Chvátal: G Hamiltonian &lt;=&gt; c(G) Hamiltonian. Khususnya, jika c(G) = K_n (n &gt;= 3), maka G Hamiltonian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan n = 5 dan terdapat graf G dengan satu pasang tak bertetangga deg(u)=3, deg(v)=2 (jumlah 5 &gt;= 5). Tambahkan sisi uv; sekarang derajat u jadi 4 dan v jadi 3 sehingga pasangan lain ikut memenuhi jumlah &gt;= 5 dan akhirnya seluruh sisi terisi menjadi K_5. Jadi G Hamiltonian. Latihan: Jika c(G) ternyata bukan K_n, apakah itu membuktikan G tidak Hamiltonian? Kunci: Tidak; c(G) masih bisa Hamiltonian meskipun tidak lengkap (misal pada C_6, c(C_6) = C_6).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tingkat dasar pada contoh kecil; bukti ketunggalan c(G) dipelajari lebih mendalam di teori graf lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pemahaman atas Teorema Ore (Bab 4.B). Sumber: West (2001), §7.2, hlm. 289-290; Diestel (2017), Ch. 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti sesudah satu putaran penambahan sisi tanpa mengecek ulang apakah kenaikan derajat tadi memicu pasangan baru memenuhi &gt;= n.</p>
  </details>

  <details>
  <summary><h3>E. Syarat banyaknya sisi total (minimal C(n-1, 2) + 2)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan syarat cukup berbasis jumlah total sisi m tanpa memeriksa derajat tiap simpul satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ambang sisi minimal C(n-1, 2) + 2 dan memakainya untuk memastikan graf padat pasti Hamiltonian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai ekstrem: K_{n-1} ditambah 1 simpul daun memiliki m = C(n-1, 2) + 1 sisi dan TIDAK Hamiltonian.</li>
    <li>Begitu ditambah 1 sisi lagi menjadi m &gt;= C(n-1, 2) + 2 (n &gt;= 3), setiap graf sederhana dijamin Hamiltonian.</li>
    <li>Pembuktian singkat memakai Teorema Ore: jika deg(u)+deg(v) &lt;= n-1, maksimum sisi yang ada tidak melampaui C(n-1, 2) + 1.</li>
    <li>Uji cepat saat n = 4 (ambang 5), n = 5 (ambang 8), n = 6 (ambang 12).</li>
    <li>Keterbatasan: syarat ini sangat ketat sehingga graf jarang yang Hamiltonian (seperti C_n) tidak terdeteksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kepadatan sisi menyatakan bahwa graf sederhana G dengan n &gt;= 3 simpul dan m &gt;= C(n-1, 2) + 2 sisi pasti memuat siklus Hamilton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>m &gt;= (n-1)(n-2)/2 + 2 =&gt; G Hamiltonian (untuk n &gt;= 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk graf sederhana berorde n = 5, C(4, 2) + 2 = 6 + 2 = 8 sisi. Setiap graf sederhana 5 simpul dengan 8, 9, atau 10 sisi pasti Hamiltonian. (Graf 7 sisi K_4 + 1 daun bukan Hamiltonian). Latihan: Berapa sisi minimal yang menjamin sebarang graf sederhana 6 simpul bersifat Hamiltonian? Kunci: C(5, 2) + 2 = 10 + 2 = 12 sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf sederhana; adanya loop atau sisi ganda dapat melanggar batas ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan grafik ekstremal dan bukti ketajaman syarat di Bab 4.F. Sumber: Rosen (2019), §10.5 (Latihan); West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ambang sebagai C(n, 2) - 1 alih-alih C(n-1, 2) + 2 (pada n = 6 nilainya 14 vs 12).</p>
  </details>

  <details>
  <summary><h3>F. Ketajaman batas Dirac dan Ore (mengapa -1 saja gagal)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kontra-contoh tepat satu tingkat di bawah batas Dirac dan Ore untuk menegaskan bahwa kedua batas itu tidak bisa diturunkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun kontra-contoh graf non-Hamiltonian yang memiliki delta(G) = floor((n-1)/2) atau pasangan tak bertetangga dengan jumlah derajat n - 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk n ganjil n = 2k + 1: K_{k, k+1} memiliki delta = k = (n-1)/2 namun tidak Hamiltonian.</li>
    <li>Untuk n genap n = 2k: K_{k-1, k+1} memiliki delta = k - 1 = n/2 - 1 namun tidak Hamiltonian.</li>
    <li>Artinya menurunkan batas Dirac walau hanya 1 langsung membuat teorema salah.</li>
    <li>Contoh tajam Ore: K_{n-1} dengan 1 simpul baru berderajat 1 (deg(u)+deg(v) = 1 + (n-2) = n - 1, tidak Hamiltonian).</li>
    <li>Melatih kepekaan merancang kontra-contoh di teori graf.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu syarat cukup disebut tajam (sharp/tight) apabila melemahkan ambangnya sebesar satu satuan langsung memunculkan graf yang tidak memenuhi sifat tujuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kontra-contoh Dirac: n = 2k+1 =&gt; K_{k, k+1} (delta = k); n = 2k =&gt; K_{k-1, k+1} (delta = k-1). Kontra-contoh Ore: K_{n-1} + 1 simpul daun (jumlah derajat = n - 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 5, K_{2,3} memiliki 5 simpul, seluruh derajat minimal 2 (= (5-1)/2), namun tidak Hamiltonian karena ukuran dua bagian bipartit berbeda (2 != 3). Latihan: Bangun kontra-contoh Ore pada n = 4 simpul dengan jumlah derajat dua simpul tak bertetangga tepat 3. Kunci: K_3 (segitiga) dengan satu simpul tambahan terhubung ke satu titik sudut segitiga; derajat daun = 1, derajat titik sudut tak bertetangga = 2, jumlah = 3, dan graf tidak Hamiltonian.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyajikan kontra-contoh ketajaman; pembahasan klasifikasi ekstremal umum tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 4 ke Bab 5 (Graf tanpa siklus Hamilton). Sumber: West (2001), §7.2, hlm. 288-289; Diestel (2017), Ch. 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membangun kontra-contoh dengan K_{k,k} (padahal K_{k,k} tepat memenuhi delta = k = n/2 dan bersifat Hamiltonian).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Graf tanpa siklus Hamilton</h2></summary>
<p><strong>Catatan:</strong> Membahas alat pembuktian negatif yang sistematis: syarat komponen penghapusan himpunan S, graf bipartit tak seimbang, aturan sisi wajib, dan graf klasik non-Hamiltonian.</p>

  <details>
  <summary><h3>A. Uji penghapusan himpunan simpul (c(G - S) &lt;= |S|)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan syarat perlu paling kuat di teori graf dasar untuk membuktikan ketiadaan siklus Hamilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih himpunan pemisah S subset V(G) yang tepat sehingga banyaknya komponen c(G - S) &gt; |S|, lalu menyimpulkan G tidak Hamiltonian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gagasan intuitif: bila siklus Hamilton dipotong di |S| titik, paling banyak terbentuk |S| potongan terpisah.</li>
    <li>Notasi c(G - S): banyaknya komponen terhubung yang tersisa sesudah S beserta seluruh sisinya dihapus.</li>
    <li>Syarat perlu: untuk setiap S subset V(G) tak kosong, wajib berlaku c(G - S) &lt;= |S|.</li>
    <li>Bukti penolakan: cukup temukan SATU himpunan S dengan c(G - S) &gt; |S|.</li>
    <li>Untuk jalur Hamilton, batasnya melonggar menjadi c(G - S) &lt;= |S| + 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan bagian tak kosong S subset V(G), graf G - S diperoleh dengan menghapus semua simpul di S beserta sisi-sisi yang menempel padanya. Banyaknya komponen terhubung di G - S ditulis c(G - S).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>G Hamiltonian =&gt; c(G - S) &lt;= |S| untuk semua S tak kosong. Kontraposisi: jika ada S dengan c(G - S) &gt; |S|, maka G pasti BUKAN Hamiltonian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf K_{2,3} (bagian A berisi 2 simpul, bagian B berisi 3 simpul), pilih S = A (|S| = 2). Menghapus S menyisakan 3 simpul terisolasi di B, jadi c(G - S) = 3 &gt; 2 = |S|. Terbukti K_{2,3} tidak Hamiltonian. Latihan: Gunakan uji ini untuk menggugurkan siklus Hamilton pada graf bintang K_{1,4}. Kunci: Pilih S = {pusat}, |S| = 1, tersisa 4 komponen terisolasi (c = 4 &gt; 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk bukti penolakan; memenuhi c(G - S) &lt;= |S| untuk semua S belum tentu cukup (contoh: graf Petersen!).</p>
  <h4>Keterkaitan</h4>
  <p>Pengembangan menyeluruh dari uji titik potong (|S| = 1) di Bab 2.B. Sumber: West (2001), §7.2, hlm. 287; Diestel (2017), Ch. 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan graf Hamiltonian hanya karena sudah mencoba 2 himpunan S dan tidak menemukan pelanggaran.</p>
  </details>

  <details>
  <summary><h3>B. Bukti non-Hamiltonian dengan bipartit tak seimbang</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan argumen warna hitam-putih (selang-seling) untuk membuktikan ketiadaan siklus maupun jalur Hamilton pada graf bipartit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan argumen paritas dua warna untuk menggugurkan siklus Hamilton ketika |A| != |B| dan jalur Hamilton ketika ||A| - |B|| &gt; 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada graf bipartit G = (A union B, E), setiap langkah siklus wajib berpindah warna A -&gt; B -&gt; A -&gt; B.</li>
    <li>Akibatnya, siklus Hamilton hanya mungkin bila |A| = |B| (sehingga n selalu genap!).</li>
    <li>Jalur Hamilton hanya mungkin bila ||A| - |B|| &lt;= 1.</li>
    <li>Kapan argumen ini mematahkan graf kisi ganjil m x n (seperti 3 x 3 atau 5 x 5).</li>
    <li>Kelebihan argumen: sangat pendek, visual, dan mutlak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf bipartit G memiliki partisi simpul V(G) = A union B (saling lepas) di mana setiap sisi menghubungkan satu simpul di A ke satu simpul di B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bipartit Hamiltonian =&gt; |A| = |B|. Bipartit traceable =&gt; ||A| - |B|| &lt;= 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan catur 3 x 3 memiliki 9 kotak (5 hitam, 4 putih). Karena 5 != 4, mustahil terdapat siklus Hamilton (tur benteng/raja tertutup yang melangkah ortogonal). Latihan: Apakah papan catur 3 x 5 memiliki siklus Hamilton ortogonal? Kunci: Tidak, karena 15 ganjil sehingga kotak hitam dan putih tidak sama banyak (8 vs 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf bipartit; aplikasi khusus papan catur kuda dan pion dibahas lengkap di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar utama bagi Bab 8 (Graf dua sisi) dan Bab 9 (Papan catur). Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua graf bipartit dengan |A| = |B| pasti Hamiltonian (kontra-contoh: pohon bintang ganda atau dua C_4 disambung jembatan).</p>
  </details>

  <details>
  <summary><h3>C. Kontradiksi lewat aturan sisi wajib di simpul derajat 2</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan graf tidak Hamiltonian dengan memaksa semua sisi dari simpul derajat 2 masuk ke H lalu menemukan simpul berderajat &gt;= 3 di H atau sub-siklus prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan bukti kontradiksi sisi wajib secara bersih dan terstruktur pada graf dengan banyak simpul berderajat 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsikan siklus Hamilton H ada.</li>
    <li>Setiap simpul berderajat 2 memaksa kedua sisinya masuk ke H.</li>
    <li>Jika satu simpul v terpaksa menerima &gt;= 3 sisi di H -&gt; langsung kontradiksi.</li>
    <li>Jika sisi wajib membentuk siklus tertutup panjang k &lt; n -&gt; langsung kontradiksi.</li>
    <li>Jika sisa sisi setelah pembuangan menyebabkan simpul lain berderajat &lt; 2 -&gt; kontradiksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti kontradiksi aturan sisi wajib menunjukkan bahwa himpunan sisi paksa F yang harus berada dalam setiap siklus Hamilton melanggar syarat deg_H(v) = 2 atau keterhubungan tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga kontradiksi fatal: (1) terdapat v dengan deg_F(v) &gt;= 3; (2) F memuat siklus k &lt; n; (3) menghapus sisi berlebih membuat suatu simpul memiliki deg &lt; 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf theta (dua simpul u dan v dihubungkan tiga lintasan panjang 2: u-a-v, u-b-v, u-c-v), ketiga simpul tengah a, b, c berderajat 2. Jadi keenam sisinya wajib masuk H, menyebabkan deg_H(u) = 3 (kontradiksi). Maka graf tidak Hamiltonian. Latihan: Mengapa graf roda W_n yang diputus dua sisi keliling tak berdekatan sehingga dua simpul bertetangga jadi berderajat 2 bisa langsung dianalisis dengan aturan ini? Kunci: Kedua sisi paksa dari masing-masing simpul derajat 2 segera menentukan jalur di sekitar titik potong.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk bukti penolakan pada graf terstruktur kecil hingga menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan deduktif langsung dari Bab 2.C. Sumber: Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang sisi yang masih mungkin dibutuhkan tanpa membuktikan bahwa dua sisi lain di simpul tersebut benar-benar wajib.</p>
  </details>

  <details>
  <summary><h3>D. Graf Petersen: lolos uji dasar tetapi tetap non-Hamiltonian</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa graf Petersen (10 simpul, 15 sisi, 3-reguler) menjadi contoh klasik keterbatasan semua uji sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan sifat graf Petersen dan mengapa ia menjadi kontra-contoh populer bagi berbagai dugaan keliru tentang graf Hamiltonian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Anatomi Petersen: cincin luar 5-siklus, bintang dalam 5-siklus, dan 5 jari penghubung (n=10, m=15).</li>
    <li>Sifat kuat: 3-reguler, 3-terhubung, tidak bipartit (memuat C_5), dan memenuhi c(G-S) &lt;= |S|.</li>
    <li>Meskipun demikian, Petersen tidak memiliki siklus Hamilton.</li>
    <li>Petersen tetap memiliki jalur Hamilton (bersifat traceable).</li>
    <li>Alasan populer: sering dipakai untuk membuktikan 'keterhubungan tinggi dan reguler tidak menjamin Hamiltonian'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf Petersen adalah graf 3-reguler berorde 10 dan berukuran 15 dengan girth (panjang siklus terpendek) tepat 5, yang merupakan graf Kneser KG(5, 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Parameter Petersen: n = 10, m = 15, delta = 3, girth = 5. Siklus Hamilton tidak ada; jalur Hamilton ada (panjang 9 sisi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Salah satu bukti ringkas bahwa Petersen non-Hamiltonian memakai pengamatan bahwa setiap siklus Hamilton harus memakai 2 atau 4 jari penghubung (harus genap), lalu masing-masing kasus menghasilkan sub-siklus atau kontradiksi 5-siklus dalam. Latihan: Tunjukkan bahwa Petersen gagal memenuhi Teorema Dirac. Kunci: delta = 3 &lt; n/2 = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis konseptual dan verifikasi jalur; tidak membahas struktur aljabar Kneser umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 2.E dan menjadi bintang di tabel kasus Bab 11. Sumber: West (2001), §7.2; Diestel (2017), Ch. 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira graf Petersen juga tidak memiliki jalur Hamilton (faktanya Petersen traceable).</p>
  </details>

  <details>
  <summary><h3>E. Menghindari argumen yang tidak cukup untuk menolak siklus</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga jebakan argumen penolakan yang sering dipakai keliru saat membuktikan graf non-Hamiltonian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bukti penolakan yang sahih (berdasarkan syarat perlu) dari alasan keliru (berdasarkan gagalnya syarat cukup).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jebakan 1: 'gagal Dirac/Ore berarti tidak Hamiltonian' (salah!).</li>
    <li>Jebakan 2: 'saya sudah mencoba 3 rute dan buntu, jadi tidak ada siklus' (salah jika tidak lengkap!).</li>
    <li>Jebakan 3: 'ada simpul berderajat ganjil, jadi tidak Hamiltonian' (itu aturan Euler!).</li>
    <li>Bukti penolakan yang sah: titik potong, c(G-S) &gt; |S|, bipartit tak seimbang, kontradiksi sisi wajib.</li>
    <li>Daftar audit singkat sebelum menulis kesimpulan 'tidak Hamiltonian'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti penolakan yang sahih wajib menurunkan kontradiksi logis dari asumsi 'siklus Hamilton H ada' memakai sifat wajib siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sah: melanggar delta &gt;= 2, 2-terhubung, c(G-S) &lt;= |S|, |A|=|B| (bipartit), atau aturan sisi wajib. Tidak sah: gagal Dirac, gagal Ore, ada derajat ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim 'graf C_10 tidak Hamiltonian karena delta = 2 &lt; 5' adalah salah total; C_10 adalah siklus Hamilton itu sendiri. Latihan: Periksa apakah alasan 'graf G memiliki satu jembatan, jadi G tidak Hamiltonian' sah. Kunci: Ya, sah karena setiap sisi dalam siklus bukan jembatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validitas argumen matematis pada graf sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 3.C dan mempersiapkan Bab 12 (Kesalahan umum Hamilton). Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah 'tidak ditemukan' sebagai sinonim dari 'terbukti tidak ada'.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Mencari siklus dengan mencoba</h2></summary>
<p><strong>Catatan:</strong> Menguraikan teknik pencarian manual sistematis (pencatatan cabang, pemangkasan sisi paksa, dan runut balik/backtracking) untuk menemukan siklus Hamilton pada graf kecil.</p>

  <details>
  <summary><h3>A. Memilih simpul awal strategis (simpul berderajat kecil)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa memulai pencarian dari simpul berderajat 2 atau 3 drastis memangkas cabang percobaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih simpul awal paling efisien dan mengunci arah pertama untuk membuang simetri pembalikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena siklus memuat semua simpul, kita bebas memilih simpul awal mana pun.</li>
    <li>Simpul berderajat 2 langsung menentukan dua sisi wajib tanpa percabangan.</li>
    <li>Simpul berderajat 3 hanya memberi paling banyak 3 pilihan pasangan sisi (bahkan 2 setelah satu arah dikunci).</li>
    <li>Hindari memulai di simpul pusat berderajat tinggi kecuali dipaksa.</li>
    <li>Simetri rotasi memastikan tidak ada solusi yang hilang akibat pemilihan awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan awal strategis adalah penentuan v_1 dengan deg(v_1) = delta(G) untuk meminimalkan faktor percabangan di awal pohon pencarian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan mulai: pilih v_1 berderajat terkecil; bila deg(v_1) = 2, langsung tandai kedua sisi {v_1, x} dan {v_1, y} sebagai sisi wajib.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf roda W_5 (pusat derajat 5, keliling derajat 3), mulai dari salah satu simpul keliling mempersempit pilihan pertama jauh lebih baik daripada mulai dari pusat. Latihan: Jika graf G memiliki satu simpul v berderajat 2 dengan tetangga a dan b, mengapa cabang pertama cukup menulis jalur a-v-b? Kunci: Karena kedua sisi va dan vb wajib berada pada setiap siklus Hamilton (pembalikan arah b-v-a dianggap sama).</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi pencarian manual pada graf kecil; implementasi komputasi umum (DFS/BFS) berada di Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan aturan sisi wajib di Bab 2.C dan Bab 5.C. Sumber: Rosen (2019), §10.5; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih simpul berderajat terbesar sebagai awal sehingga harus menggambar terlalu banyak cabang yang sia-sia.</p>
  </details>

  <details>
  <summary><h3>B. Aturan pemangkasan cepat di tengah percobaan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan tiga cek cepat sesudah tiap langkah agar jalan buntu terdeteksi seawal mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghentikan cabang buntu sebelum panjang jalur mencapai n menggunakan cek derajat tersisa, keterhubungan, dan sub-siklus prematur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1 (Sub-siklus): jangan menutup ke v_1 bila jumlah simpul terlewati masih &lt; n.</li>
    <li>Cek 2 (Simpul terisolasi): jangan tinggalkan simpul belum terkunjungi dengan 0 atau 1 tetangga tersisa yang tersedia.</li>
    <li>Cek 3 (Sisi wajib otomatis): bila satu simpul sisa derajat efektifnya turun ke 2, kedua sisi sisanya wajib diambil.</li>
    <li>Mencoret sisi tak terpakai pada simpul yang sudah dikunjungi sebagai simpul tengah.</li>
    <li>Penghematan drastis jumlah langkah coba-coba.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemangkasan (pruning) adalah penghentian cabang pencarian parsial P = (v_1, ..., v_k) segera setelah terbukti P tidak mungkin diperluas menjadi siklus Hamilton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pangkas P bila: (1) terdapat simpul u belum terkunjungi yang hanya tersisa &lt;= 1 sisi ke simpul belum terkunjungi/ujung; atau (2) penutupan dini ke v_1 terjadi untuk k &lt; n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat jalur parsial di graf n = 6 baru sampai (1-2-3), jika terlihat simpul 5 hanya punya tetangga 2 (sudah dipakai di tengah!) dan 6, maka derajat efektif 5 tinggal 1; cabang ini langsung dipangkas tanpa meneruskan ke simpul 4. Latihan: Pada jalur parsial 1-2-3-4 (graf n = 6), bolehkah kita mengambil sisi 4-1? Kunci: Tidak; itu membentuk sub-siklus panjang 4 &lt; 6 sehingga simpul 5 dan 6 tertinggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pemangkasan manual sederhana; heuristik lanjutan seperti Warnsdorff untuk kuda catur dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung erat dengan teknik backtrack di Bab 6.C. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus melangkah sampai simpul ke-n baru menyadari bahwa satu simpul di belakang sudah terisolasi sejak langkah ke-3.</p>
  </details>

  <details>
  <summary><h3>C. Menyusun pohon pencarian runut balik (backtracking)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan pencatatan langkah sistematis memakai pohon keputusan sehingga tidak ada cabang yang terlewat atau dicoba dua kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar pohon pencarian runut balik yang rapi dan menyimpulkan 'ada siklus' atau 'terbukti tidak ada siklus' dari kelengkapan pohon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul akar pohon adalah lintasan awal v_1.</li>
    <li>Tiap cabang mewakili pilihan tetangga berikutnya yang belum dikunjungi.</li>
    <li>Label 'X' untuk cabang buntu (beserta alasan singkat seperti 'sub-siklus' atau 'simpul 5 terputus').</li>
    <li>Label 'V' untuk cabang lengkap panjang n yang memiliki sisi kembali ke v_1.</li>
    <li>Bila seluruh daun berlabel 'X', ketiadaan siklus Hamilton terbukti tuntas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Runut balik (backtracking) adalah penelusuran menyeluruh secara berurutan di mana setiap kali sebuah jalur parsial mentok, kita mundur ke titik percabangan terakhir yang masih memiliki alternatif belum diuji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format pohon: [lintasan saat ini] -&gt; pilih tetangga terurut menaik -&gt; uji aturan pemangkasan -&gt; mundur bila semua anak berlabel X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf 4 simpul dengan sisi {1,2}, {2,3}, {3,4}, {4,1}, {1,3}: mulai dari 1 -&gt; pilih 2 -&gt; 3 -&gt; 4 -&gt; kembali ke 1 (V!). Cabang 1-&gt;2-&gt;3-&gt;1 langsung diberi X (sub-siklus panjang 3). Latihan: Mengapa pencarian urut menaik (selalu pilih indeks tetangga terkecil terlebih dulu) mencegah pengulangan cabang? Kunci: Karena setiap permutasi parsial hanya dikunjungi paling banyak satu kali.</p>
  <h4>Batas Cakupan</h4>
  <p>Praktis secara manual untuk n &lt;= 8; untuk n besar dibutuhkan algoritma komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pencarian acak menuju latihan sistematis di Bab 13–14. Sumber: Rosen (2019), §11.4 (backtracking umum) &amp; §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret-coret langsung di gambar graf tanpa catatan urutan cabang sehingga lupa rute mana yang sudah diuji.</p>
  </details>

  <details>
  <summary><h3>D. Menghapus sisi berlebih dengan metode warna dua pena</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan trik visual menandai sisi 'wajib (tebal)' dan sisi 'dibuang (silang)' untuk mempercepat penemuan siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan gambar graf berderajat 3–4 secara visual menggunakan dua status sisi (Wajib / Dibuang).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Status 1 (Tebal/Biru): sisi dipastikan masuk ke siklus Hamilton.</li>
    <li>Status 2 (Silang/Putus): sisi dipastikan tidak masuk ke siklus.</li>
    <li>Status 3 (Biasa): belum diputuskan.</li>
    <li>Aturan rantai: begitu satu simpul punya 2 sisi Tebal, sisa sisi Biasa di situ otomatis Silang.</li>
    <li>Aturan rantai balik: begitu derajat (Tebal + Biasa) turun ke 2, seluruh sisi Biasa otomatis Tebal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelabelan status sisi adalah penyebaran kendala lokal (constraint propagation) di mana setiap keputusan memaksa pembaruan di kedua ujung simpulnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap simpul v: #Tebal(v) = 2 =&gt; ubah semua Biasa di v jadi Silang; #Tebal(v) + #Biasa(v) = 2 =&gt; ubah semua Biasa di v jadi Tebal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf prisma segitiga (6 simpul, semua derajat 3), menebalkan 1 sisi dan menyilang 1 sisi di salah satu simpul memaksa rantai keputusan menyebar cepat hingga tersisa satu siklus 6 simpul bersih. Latihan: Jika suatu simpul v berderajat 3 memiliki 1 sisi Silang, apa status 2 sisi lainnya? Kunci: Keduanya otomatis menjadi Tebal (wajib).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya alat bantu visual manual; tidak menjamin selesai tanpa sesekali melakukan percabangan tebakan.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat serasi dengan pemahaman faktor-2 di Bab 2.C. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah sisi Tebal yang terkumpul membentuk sub-siklus pendek sebelum menuntaskan seluruh simpul.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi akhir terhadap siklus hasil percobaan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan cek akhir 4 poin agar rute yang ditemukan lewat percobaan dijamin bebas dari salah baca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi ulang sebuah urutan kandidat siklus Hamilton dari gambar maupun daftar ketetanggaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung banyak simpul unik: wajib tepat sama dengan n.</li>
    <li>Periksa setiap pasangan berurutan benar-benar dihubungkan oleh sisi di graf asli.</li>
    <li>Periksa sisi penutup dari simpul terakhir kembali ke simpul pertama.</li>
    <li>Periksa tidak ada simpul yang tertulis dua kali di tengah urutan.</li>
    <li>Tulis ulang urutan dalam bentuk standar v_1 - v_2 - ... - v_n - v_1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi kandidat siklus Hamilton memastikan kesesuaian penuh antara urutan simpul tertulis dan himpunan sisi aktual E(G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit 4-cek: (1) |{v_1, ..., v_n}| == n; (2) semua {v_i, v_{i+1}} in E(G); (3) {v_n, v_1} in E(G); (4) panjang daftar tertulis == n + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C_5 (sisi 1-2-3-4-5-1), kandidat 1-2-3-4-5-1 lolos seluruh 4 cek: 5 simpul unik, semua sisi berurutan ada, sisi 5-1 ada, panjang daftar 6. Latihan: Temukan galat pada kandidat 1-2-4-3-2-5-1 untuk graf n = 5. Kunci: Simpul 2 muncul dua kali dan total ada 6 simpul (seharusnya 5 simpul unik).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya verifikasi satu solusi; penghitungan banyaknya siklus Hamilton berbeda dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 sebelum masuk ke keluarga graf khusus (lengkap, bipartit, papan catur) di Bab 7–9. Sumber: Epp (2020), §10.1; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek sisi penutup {v_n, v_1} sehingga sebenarnya hanya menemukan jalur Hamilton, bukan siklus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Hamilton pada graf lengkap</h2></summary>
<p><strong>Catatan:</strong> Membahas sifat istimewa graf lengkap K_n: setiap permutasi simpul adalah siklus Hamilton, perhitungan (n-1)!/2 siklus tak berarah berbeda, serta dekomposisi siklus lepas sisi.</p>

  <details>
  <summary><h3>A. Mengapa setiap graf lengkap K_n (n &gt;= 3) pasti Hamiltonian</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara langsung bahwa keberadaan semua pasangan sisi membuat setiap urutan simpul menjadi siklus yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa sebarang permutasi dari V(K_n) menghasilkan siklus Hamilton dan jalur Hamilton yang valid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada K_n, dua simpul berbeda selalu bertetangga sehingga tak ada langkah buntu.</li>
    <li>Setiap simpul memiliki derajat n - 1 &gt;= n/2 untuk seluruh n &gt;= 3 (lolos Dirac).</li>
    <li>Untuk n = 1 dan n = 2, K_n tetap traceable namun belum Hamiltonian.</li>
    <li>Banyak jalur Hamilton terarah pada K_n adalah n!.</li>
    <li>Banyak jalur Hamilton tak berarah pada K_n adalah n!/2 (untuk n &gt;= 2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf lengkap K_n adalah graf sederhana berorde n yang memiliki seluruh C(n, 2) = n(n-1)/2 sisi antara setiap pasangan simpul berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n &gt;= 3: K_n memiliki n! permutasi -&gt; n! jalur Hamilton berarah dan n!/2 jalur Hamilton tak berarah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 (simpul A, B, C, D), urutan A-B-C-D-A maupun A-C-B-D-A keduanya siklus Hamilton valid. Latihan: Berapa banyak jalur Hamilton tak berarah pada K_4? Kunci: 4!/2 = 24/2 = 12 jalur.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas graf lengkap tak berarah sederhana; multigraf tidak dicakup.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi perhitungan rute keliling TSP pada Bab 10 dan Bab 16. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan banyak siklus Hamilton pada K_n sebagai n! padahal rotasi dan pembalikan arah menghasilkan siklus yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung (n - 1)!/2 siklus Hamilton berbeda pada K_n</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tepat banyaknya siklus Hamilton tak berarah berbeda menggunakan fiksasi simpul awal dan simetri pembalikan arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menghitung (n-1)!/2 siklus Hamilton unik pada K_n untuk n = 3 sampai n = 7.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci simpul awal v_1 untuk membuang n rotasi siklik yang identik -&gt; tersisa (n - 1)! siklus berarah.</li>
    <li>Bagi dengan 2 untuk membuang pasangan arah searah dan berlawanan jarum jam -&gt; (n - 1)!/2.</li>
    <li>Uji nilai kecil: K_3 -&gt; 1; K_4 -&gt; 3; K_5 -&gt; 12; K_6 -&gt; 60; K_7 -&gt; 360.</li>
    <li>Perhatikan bahwa pada K_3, hanya ada 1 segitiga (cocok dengan 2!/2 = 1).</li>
    <li>Lonjakan faktorial menjadi alasan mengapa pencarian brute-force TSP meledak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua siklus Hamilton dianggap identik sebagai subgraf tak berarah apabila memiliki himpunan sisi yang persis sama (ekivalen di bawah rotasi dan pembalikan arah).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>H(K_n) = (n - 1)!/2 untuk seluruh n &gt;= 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 (simpul 1,2,3,4), kunci simpul 1. Tersisa 3! = 6 urutan; pasangan berlawanan adalah (1-2-3-4-1 &amp; 1-4-3-2-1), (1-2-4-3-1 &amp; 1-3-4-2-1), (1-3-2-4-1 &amp; 1-4-2-3-1). Tepat 3 siklus berbeda. Latihan: Berapa banyak siklus Hamilton tak berarah berbeda pada K_6? Kunci: (6-1)!/2 = 5!/2 = 120/2 = 60 siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini khusus graf lengkap K_n; penaksiran untuk graf umum dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan Bab 10 (TSP) dan Bab 16 (Menaksir banyak siklus). Sumber: Rosen (2019), §10.5; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan n saja (hasil (n-1)!) sehingga menghitung arah searah dan berlawanan jarum jam sebagai dua siklus berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Dekomposisi K_{2k+1} menjadi k siklus Hamilton lepas sisi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan hasil klasik bahwa graf lengkap ganjil dapat dipecah tepat menjadi k buah siklus Hamilton tanpa ada satu sisi pun dipakai ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun k siklus Hamilton lepas sisi (edge-disjoint) pada K_5 (2 siklus) dan K_7 (3 siklus) menggunakan metode rotasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah sisi K_{2k+1} adalah (2k+1)(2k)/2 = k*(2k+1), tepat k kali panjang siklus.</li>
    <li>Derajat tiap simpul adalah 2k, tepat dapat dibagi rata menjadi k siklus (2 sisi per simpul per siklus).</li>
    <li>Metode rotasi lingkaran: tempatkan 2k simpul di lingkaran dan 1 simpul di tengah, lalu buat satu jalur zig-zag dan putar k kali.</li>
    <li>Contoh praktis K_5: 1-2-3-4-5-1 dan 1-3-5-2-4-1 (total 5 + 5 = 10 sisi, tanpa tumpang tindih).</li>
    <li>Aplikasi langsung: menyusun jadwal kunjungan berbeda yang tidak pernah memakai jalan yang sama dua kali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua siklus Hamilton H_1 dan H_2 disebut lepas sisi (edge-disjoint) apabila E(H_1) intersect E(H_2) = himpunan kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n = 2k + 1 (k &gt;= 1): |E(K_{2k+1})| = k * (2k + 1), sehingga K_{2k+1} terdekomposisi tepat menjadi k siklus Hamilton lepas sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_5 (simpul 1,2,3,4,5), siklus pertama C_1 = 1-2-3-4-5-1 memakai sisi selisih 1; siklus kedua C_2 = 1-3-5-2-4-1 memakai sisi selisih 2. Total 10 sisi, seluruhnya unik. Latihan: Jika K_9 dipecah menjadi siklus-siklus Hamilton lepas sisi, berapa banyak siklus yang terbentuk dan berapa panjang tiap siklus? Kunci: k = (9-1)/2 = 4 siklus, masing-masing sepanjang 9 sisi (4*9 = 36 = C(9,2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf lengkap ganjil K_{2k+1}; untuk K_{2k} genap sisa 1 sisi per simpul membentuk matching sempurna (tidak menjadi siklus murni).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan ide optimasi jadwal kunjungan di Bab 15. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memecah K_6 menjadi 3 siklus Hamilton lepas sisi (mustahil karena tiap simpul K_6 berderajat 5 ganjil!).</p>
  </details>

  <details>
  <summary><h3>D. Dampak menghapus satu atau beberapa sisi dari K_n</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis ketahanan siklus Hamilton pada K_n ketika beberapa sisi hilang atau ditutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah maksimal sisi yang dapat dihapus dari K_n dengan tetap menjamin graf yang tersisa masih Hamiltonian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghapus hingga n - 3 sisi dari K_n (n &gt;= 3) masih menyisakan &gt;= C(n-1, 2) + 2 sisi sehingga PASTI Hamiltonian.</li>
    <li>Menghapus n - 2 sisi bisa merusak siklus bila semua sisi yang dihapus bertemu di satu simpul (membuat simpul berderajat 1).</li>
    <li>Namun jika sisi yang dihapus tersebar merata, graf dengan lebih banyak sisi terhapus tetap bisa Hamiltonian.</li>
    <li>Penerapan langsung pada keandalan jaringan penuh (mesh).</li>
    <li>Uji cepat memakai rumus batas Bab 4.E.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena |E(K_n)| = C(n, 2) = C(n-1, 2) + (n - 1), menghapus t sisi menyisakan C(n-1, 2) + (n - 1 - t) sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n &gt;= 3: t &lt;= n - 3 =&gt; K_n - (t sisi) PASTI Hamiltonian. Pada t = n - 2, graf dapat dibuat non-Hamiltonian (hapus n - 2 sisi dari satu simpul).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_5 (10 sisi), menghapus 2 sisi mana pun (t = 2 = 5 - 3) menyisakan 8 sisi sehingga dijamin tetap Hamiltonian. Menghapus 3 sisi yang semuanya berujung di simpul 1 membuat deg(1) = 1 sehingga tidak lagi Hamiltonian. Latihan: Berapa banyak sisi maksimal yang boleh dihapus dari K_7 agar graf sisanya tetap dijamin Hamiltonian tanpa melihat posisi sisi? Kunci: 7 - 3 = 4 sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penghapusan sisi pada K_n tanpa menghapus simpul.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari ambang sisi Bab 4.E. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menghapus 3 sisi dari K_5 pasti merusak siklus Hamilton (padahal hanya rusak bila ketiga sisi tersebut kebetulan mengisolasi satu simpul menjadi derajat 1).</p>
  </details>

  <details>
  <summary><h3>E. Menghitung siklus Hamilton yang memuat satu sisi wajib tertentu</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan perhitungan kombinatorial bersyarat bila rute pada K_n diwajibkan melewati sisi {u, v}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak siklus Hamilton pada K_n yang melewati satu sisi tertentu maupun jalur dua sisi berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci sisi {u, v} sebagai permulaan urutan: u - v - (permutasi n - 2 simpul lain) - u.</li>
    <li>Arah pembalikan sudah terkunci oleh urutan u diikuti v, sehingga tidak perlu dibagi 2 lagi!</li>
    <li>Total siklus yang melewati {u, v}: tepat (n - 2)!.</li>
    <li>Verifikasi peluang: (n - 2)! / [(n - 1)!/2] = 2/(n - 1), cocok karena tiap siklus memakai 2 dari n - 1 sisi di u.</li>
    <li>Generalisasi bila harus melewati jalur tetap sepanjang k simpul: (n - k)!.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus Hamilton bersyarat pada K_n adalah siklus yang diwajibkan memuat sub-jalur tetap tertentu P_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Banyak siklus di K_n yang memuat sisi {u, v} tertentu = (n - 2)! untuk n &gt;= 3. Bila memuat jalur tetap k simpul (2 &lt;= k &lt;= n-1): (n - k)!.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_5 (total 12 siklus), banyak siklus yang memakai sisi {1, 2} adalah (5 - 2)! = 3! = 6 siklus (tepat setengah dari 12, cocok dengan 2/(5-1) = 1/2). Latihan: Pada K_6, berapa banyak siklus Hamilton yang memuat kedua sisi {1, 2} dan {2, 3}? Kunci: Jalur tetap 1-2-3 terdiri dari k = 3 simpul; sisanya 3 simpul lain dapat disusun dalam 3! = 6 cara.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk kendala satu sisi atau satu jalur kontinu tetap pada K_n.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung perhitungan banyak siklus dan peluang pada Bab 16. Sumber: Rosen (2019), §6.3 &amp; §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi (n - 2)! dengan 2 padahal penempatan urutan u lalu v sudah membuang simetri pembalikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Hamilton pada graf dua sisi</h2></summary>
<p><strong>Catatan:</strong> Membahas graf bipartit lengkap K_{m,n} dan graf bipartit umum: syarat ukuran bagian sama |A| = |B|, perhitungan siklus pada K_{k,k}, dan pengecekan mudah pada graf dua sisi.</p>

  <details>
  <summary><h3>A. Syarat ukuran bagian sama (m = n) pada graf bipartit lengkap K_{m,n}</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan karakterisasi lengkap kapan graf bipartit lengkap memiliki siklus Hamilton maupun jalur Hamilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan seketika apakah K_{m,n} Hamiltonian atau traceable hanya dari nilai m dan n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>K_{m,n} Hamiltonian &lt;=&gt; m = n dan m &gt;= 2.</li>
    <li>Perhatikan pengecualian K_{1,1}: hanya 2 simpul, sehingga traceable tetapi belum Hamiltonian.</li>
    <li>K_{m,n} traceable (punya jalur Hamilton) &lt;=&gt; |m - n| &lt;= 1.</li>
    <li>Alasan bukti: siklus harus bergantian A-B-A-B-...-A sehingga jumlah simpul A dan B wajib sama.</li>
    <li>Konstruksi eksplisit untuk K_{k,k}: a_1-b_1-a_2-b_2-...-a_k-b_k-a_1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf bipartit lengkap K_{m,n} memiliki partisi V = A union B dengan |A| = m, |B| = n, dan setiap simpul di A bertetangga dengan seluruh simpul di B (total m*n sisi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>K_{m,n} Hamiltonian &lt;=&gt; m = n &gt;= 2. K_{m,n} traceable &lt;=&gt; |m - n| &lt;= 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_{3,3} Hamiltonian (a_1-b_1-a_2-b_2-a_3-b_3-a_1). K_{3,4} tidak Hamiltonian namun punya jalur Hamilton (b_1-a_1-b_2-a_2-b_3-a_3-b_4). K_{2,4} tidak Hamiltonian dan tidak traceable. Latihan: Tentukan status siklus dan jalur Hamilton bagi K_{4,4} dan K_{4,6}. Kunci: K_{4,4} Hamiltonian &amp; traceable; K_{4,6} bukan keduanya (|4 - 6| = 2 &gt; 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf bipartit lengkap K_{m,n}; graf bipartit tak lengkap dibahas di Subbab 8.D.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung dari argumen paritas Bab 5.B. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa K_{1,1} memiliki siklus Hamilton karena m = n = 1 (terlupa syarat n_total &gt;= 3 pada graf sederhana).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung banyak siklus Hamilton berbeda pada K_{k,k}</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus kombinatorial untuk menghitung banyaknya siklus Hamilton tak berarah unik di dalam K_{k,k}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak siklus Hamilton berbeda pada K_{k,k} menggunakan prinsip perkalian permutasi selang-seling.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kunci simpul awal a_1 in A untuk menghilangkan k rotasi.</li>
    <li>Urutan tersisa: b_{(1)} - a_{(2)} - b_{(2)} - ... - a_{(k)} - b_{(k)} - a_1.</li>
    <li>Sisa k - 1 simpul di A dapat disusun (k - 1)! cara; seluruh k simpul di B dapat disusun k! cara.</li>
    <li>Bagi 2 untuk membuang pembalikan arah: H(K_{k,k}) = (k - 1)! * k! / 2.</li>
    <li>Cek nilai kecil: K_{2,2} = C_4 =&gt; 1!*2!/2 = 1; K_{3,3} =&gt; 2!*3!/2 = 6.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus Hamilton pada K_{k,k} adalah urutan tertutup selang-seling yang mengunjungi seluruh k simpul di A dan k simpul di B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>H(K_{k,k}) = k! * (k - 1)! / 2 untuk seluruh k &gt;= 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_{2,2} (= C_4), hanya ada 1 siklus Hamilton (cocok: 2!*1!/2 = 1). Pada K_{3,3}, ada 3!*2!/2 = 6 siklus berbeda. Latihan: Hitung banyaknya siklus Hamilton tak berarah pada K_{4,4}. Kunci: 4!*3!/2 = 24*6/2 = 72 siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus graf bipartit lengkap seimbang K_{k,k}.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan H(K_n) di Bab 7.B dan persiapan Bab 16. Sumber: West (2001), §7.2; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dengan 2 atau memakai k! * k! sehingga gagal mengunci simpul awal a_1.</p>
  </details>

  <details>
  <summary><h3>C. Syarat cukup versi bipartit (Moon-Moser sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa Teorema Dirac tidak berlaku ketat untuk graf bipartit dengan m = n besar kecuali delta &gt;= k, namun versi bipartit jauh lebih tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan versi bipartit Ore: untuk u in A dan v in B tak bertetangga, deg(u) + deg(v) &gt;= k + 1 =&gt; graf bipartit seimbang Hamiltonian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada graf bipartit seimbang (|A| = |B| = k &gt;= 2), dua simpul di bagian yang sama pasti tak bertetangga.</li>
    <li>Cukup periksa pasangan lintas bagian u in A, v in B yang tak bertetangga.</li>
    <li>Jika deg(u) + deg(v) &gt;= k + 1 untuk setiap pasangan tersebut, graf pasti Hamiltonian.</li>
    <li>Versi derajat minimum: delta(G) &gt; k/2 (setara delta &gt;= floor(k/2) + 1) menjamin Hamiltonian.</li>
    <li>Jauh lebih kuat dibanding Dirac biasa (yang menuntut delta &gt;= k).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf bipartit seimbang G = (A union B, E) dengan |A| = |B| = k &gt;= 2, syarat cukup lintas-bagian memeriksa kepadatan sisi hanya di antara pasangan (u, v) in A x B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk seluruh u in A, v in B dengan {u, v} not in E(G): deg(u) + deg(v) &gt;= k + 1 =&gt; G Hamiltonian. Akibat: delta(G) &gt; k/2 =&gt; G Hamiltonian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf bipartit seimbang dengan k = 4 (total n = 8), Dirac biasa menuntut delta &gt;= 4 (yang hanya dipenuhi K_{4,4} penuh!). Namun versi bipartit hanya menuntut delta &gt; 4/2 = 2, yakni delta &gt;= 3. Jadi menghapus hingga satu sisi dari setiap simpul K_{4,4} tetap dijamin Hamiltonian! Latihan: Untuk graf bipartit seimbang dengan k = 6 (n = 12), berapa derajat minimum yang cukup menjamin Hamiltonian? Kunci: delta &gt; 6/2 = 3 =&gt; delta &gt;= 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk graf bipartit seimbang (|A| = |B| = k &gt;= 2).</p>
  <h4>Keterkaitan</h4>
  <p>Pengkhususan penting dari syarat cukup Bab 4. Sumber: West (2001), §7.2; Diestel (2017), Ch. 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan batas deg(u)+deg(v) &gt;= n = 2k untuk graf bipartit tak lengkap padahal batas cukup lintas-bagian hanya k + 1.</p>
  </details>

  <details>
  <summary><h3>D. Graf bipartit seimbang yang tetap tidak Hamiltonian</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh graf bipartit dengan |A| = |B| yang gagal memiliki siklus Hamilton karena hambatan konektivitas lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa syarat |A| = |B| hanya syarat perlu, bukan syarat cukup, dengan contoh konkret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh 1: dua buah C_4 yang disambung satu jembatan (|A| = |B| = 4, namun ada jembatan!).</li>
    <li>Contoh 2: graf bipartit 2-terhubung dengan himpunan bagian S subset A yang memiliki terlalu banyak tetangga wajib atau komponen sisa.</li>
    <li>Contoh 3: graf bipartit K_{k,k} yang satu simpulnya hanya menyisakan 1 sisi (deg = 1).</li>
    <li>Penerapan uji c(G - S) &lt;= |S| pada graf bipartit tak lengkap.</li>
    <li>Peringatan: selalu periksa keterhubungan dan derajat sebelum menyimpulkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf bipartit seimbang non-Hamiltonian adalah graf bipartit dengan |A| = |B| &gt;= 2 yang gagal memuat siklus Hamilton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat perlu berlapis untuk bipartit: (1) |A| = |B|; (2) delta(G) &gt;= 2; (3) 2-terhubung; (4) c(G - S) &lt;= |S|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pohon lintasan P_4 adalah graf bipartit seimbang (|A| = 2, |B| = 2), tetapi tidak Hamiltonian karena kedua ujungnya berderajat 1. Latihan: Jika K_{3,3} dihapus satu sisinya, apakah masih Hamiltonian? Kunci: Ya; derajat simpul yang kehilangan sisi turun ke 2, sedangkan yang lain 3, dan siklus 6 simpul masih ada (semua sisi dari simpul derajat 2 otomatis wajib).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk ilustrasi syarat perlu dan cukup pada graf bipartit kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 5.A dan Bab 5.B. Sumber: West (2001), §7.2; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat n genap dan |A| = |B| lalu langsung menulis 'berarti graf bipartit ini Hamiltonian'.</p>
  </details>

  <details>
  <summary><h3>E. Contoh aplikasi: pemasangan tugas pada dua kelompok berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan masalah penjadwalan giliran berselang-seling antara dua tim (A dan B) ke siklus Hamilton bipartit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan masalah wawancara/pertandingan/rotasi lintas kelompok sebagai pencarian siklus atau jalur Hamilton pada graf bipartit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul A mewakili tim/operator/kandidat; simpul B mewakili stasiun/pewawancara/lawan.</li>
    <li>Sisi ada jika pasangan (a, b) kompatibel atau diperbolehkan.</li>
    <li>Siklus Hamilton mewakili rotasi tertutup yang mengunjungi semua entitas selang-seling.</li>
    <li>Jika |A| = |B| + 1, hanya mungkin mencari jalur terbuka yang mulai dan berakhir di A.</li>
    <li>Keunggulan model visual dua kolom.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf kompatibilitas dua kelompok adalah graf bipartit G = (A union B, E) di mana sisi {a, b} menyatakan pasangan yang diizinkan bertemu berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat sebelum menjadwalkan: rotasi tertutup butuh |A| = |B|; rotasi terbuka butuh ||A| - |B|| &lt;= 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ada 3 mentor (A) dan 3 ruangan (B); mentor 1 cocok dengan semua ruang, mentor 2 dengan ruang 1 &amp; 2, mentor 3 dengan ruang 2 &amp; 3. Siklus Hamilton: M1-R1-M2-R2-M3-R3-M1. Latihan: Jika ada 4 pembeli dan 2 penjual yang harus dikunjungi bergantian tanpa mengulang, apakah mungkin? Kunci: Tidak, karena |4 - 2| = 2 &gt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya penentuan urutan selang-seling; masalah pemasangan pasangan satu-satu (matching) menjadi milik Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani graf dua sisi ke soal cerita Bab 15. Sumber: Rosen (2019), §10.5; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan sisi antar dua anggota kelompok yang sama sehingga model kehilangan sifat bipartit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Hamilton pada papan catur</h2></summary>
<p><strong>Catatan:</strong> Bab enam subbab yang mengkaji tur kuda (knight's tour), tur raja, tur benteng, argumen pewarnaan papan catur, serta heuristik Warnsdorff untuk mencari rute lengkap.</p>

  <details>
  <summary><h3>A. Memodelkan papan catur dan gerak bidak sebagai graf</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kotak (i, j) menjadi simpul graf dan langkah sah sebuah bidak menjadi sisi graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun representasi graf bagi gerak benteng, raja, dan kuda pada papan berukuran m x n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul V: pasangan koordinat (i, j) dengan 1 &lt;= i &lt;= m dan 1 &lt;= j &lt;= n (total m*n simpul).</li>
    <li>Langkah kuda (L): |i_1 - i_2| = 1 dan |j_1 - j_2| = 2 (atau sebaliknya).</li>
    <li>Langkah benteng ortogonal: selisih tepat 1 kotak mendatar atau vertikal.</li>
    <li>Derajat kotak pada graf kuda bergantung jaraknya dari tepi papan (sudut berderajat 2 di papan &gt;= 4x4).</li>
    <li>Masalah tur kuda tertutup persis sama dengan siklus Hamilton; tur terbuka sama dengan jalur Hamilton.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf kuda K_{m,n}^{kuda} (knight's graph) adalah graf dengan himpunan simpul kotak papan m x n di mana dua kotak dihubungkan sisi jika dapat dicapai satu langkah huruf L (2+1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dua kotak (x_1, y_1) dan (x_2, y_2) bertetangga di graf kuda &lt;=&gt; (x_1 - x_2)^2 + (y_1 - y_2)^2 = 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari kotak sudut (1,1) pada papan 8x8, kuda hanya punya 2 langkah sah: (2,3) dan (3,2), sehingga deg((1,1)) = 2. Dari kotak tengah (4,4), kuda punya 8 langkah sah. Latihan: Berapa derajat kotak sudut (1,1) pada graf langkah benteng bertetangga-satu (kisi 4x4)? Kunci: 2 (hanya ke (1,2) dan (2,1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada langkah kuda, raja, dan kisi ortogonal; tidak membahas strategi permainan catur kompetitif.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 1 dan Bab 2 pada ruang kisi. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis derajat kotak tengah papan 8x8 sebagai 4 (itu derajat kisi ortogonal) alih-alih 8 untuk langkah kuda.</p>
  </details>

  <details>
  <summary><h3>B. Argumen warna hitam-putih pada tur kuda tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dengan satu baris mengapa graf kuda bersifat bipartit sehingga papan ganjil x ganjil mustahil punya tur kuda tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap papan m x n dengan m*n ganjil tidak memiliki siklus Hamilton untuk bidak kuda maupun gerak ortogonal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap langkah kuda mengubah paritas jumlah koordinat (i + j) sebesar +1/-1/+3/-3 (selalu ganjil!).</li>
    <li>Artinya kuda selalu berpindah dari kotak hitam ke putih atau putih ke hitam.</li>
    <li>Maka graf kuda adalah graf bipartit murni dengan partisi (Hitam, Putih).</li>
    <li>Untuk papan ganjil x ganjil (misal 3x3, 5x5, 7x7), |Hitam| != |Putih| sehingga siklus tertutup MUSTAHIL.</li>
    <li>Namun jalur terbuka (tur terbuka) tetap mungkin pada papan 5x5.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pewarnaan papan catur menetapkan warna Hitam bila (i + j) genap dan Putih bila (i + j) ganjil. Karena langkah kuda selalu mengubah paritas (i + j), graf kuda selalu bipartit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>m*n ganjil =&gt; |Hitam| - |Putih| = 1 =&gt; tidak ada tur kuda tertutup (siklus Hamilton).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan 5 x 5 memiliki 13 kotak hitam dan 12 kotak putih. Karena 13 != 12, tur kuda tertutup mustahil. Bila tur kuda terbuka ada, ia wajib mulai dan berakhir di kotak hitam. Latihan: Mengapa papan 4 x 4 yang dihapus dua kotak sudut berlawanan (1,1) dan (4,4) tidak punya tur kuda tertutup? Kunci: Kedua sudut itu berwarna sama (genap), sehingga sisa kotak menjadi 6 hitam dan 8 putih (tidak seimbang!).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk gerak bipartit (kuda dan ortogonal); gerak raja (yang boleh diagonal) TIDAK bipartit.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan paling elegan dari Bab 5.B dan Bab 8.A. Sumber: Rosen (2019), §10.5; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan argumen hitam-putih pada gerak raja catur (raja boleh melangkah diagonal dari hitam ke hitam!).</p>
  </details>

  <details>
  <summary><h3>C. Membuktikan papan 3 x 3 dan 4 x 4 tidak punya tur kuda tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dua bukti berbeda: paritas warna untuk 3x3 dan analisis derajat sudut + pemisahan untuk 4x4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara singkat bahwa papan 3x3 tidak punya jalur kuda dan papan 4x4 tidak punya siklus kuda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Papan 3x3: kotak tengah (2,2) berderajat 0 (terisolasi!), langsung gugur untuk jalur maupun siklus.</li>
    <li>Papan 4x4: keempat sudut (1,1), (1,4), (4,1), (4,4) berderajat 2.</li>
    <li>Setiap sudut memaksa kedua sisinya masuk ke siklus -&gt; langsung membentuk empat pasangan sisi wajib.</li>
    <li>Keempat simpul tengah (2,2), (2,3), (3,2), (3,3) masing-masing terhubung ke satu sudut dan dua tepi; penelusuran rantai wajib segera menciptakan sub-siklus prematur atau simpul berderajat 3.</li>
    <li>Kesimpulan: tidak ada tur kuda tertutup pada papan 4 x 4.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis papan kecil menggunakan sifat derajat lokal dan larangan sub-siklus untuk menuntaskan kasus papan berukuran kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat papan kuda: n = 3 (terisolasi), n = 4 (gagal siklus tertutup akibat sub-siklus), n = 5 (ganjil, gagal siklus tertutup tetapi ada jalur terbuka).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada papan 3 x 3, kotak (2,2) tidak dapat dijangkau oleh langkah L dari kotak mana pun (jarak kuadrat maksimum dari (2,2) adalah 1^2 + 1^2 = 2 &lt; 5). Jadi mustahil ada tur kuda. Latihan: Mengapa pada papan 4 x 4 argumen warna hitam-putih saja tidak cukup untuk menolak tur kuda tertutup? Kunci: Karena 4 x 4 memiliki 8 hitam dan 8 putih (seimbang).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada papan kecil 3x3 dan 4x4; teorema Schwenk lengkap untuk seluruh papan m x n diringkas di Subbab 9.E.</p>
  <h4>Keterkaitan</h4>
  <p>Penggunaan langsung dari Bab 1.D dan Bab 5.C. Sumber: West (2001), §7.2; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa papan 4 x 4 gagal karena kotak hitam dan putih tidak sama banyak.</p>
  </details>

  <details>
  <summary><h3>D. Heuristik Warnsdorff untuk mencari tur kuda</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan aturan praktis Warnsdorff (1823): selalu pindah ke kotak sah yang memiliki paling sedikit langkah lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan aturan Warnsdorff secara manual pada papan 5x5 atau 6x6 untuk menemukan jalur kuda lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan inti: dari posisi sekarang, hitung derajat sisa setiap tetangga yang belum dikunjungi.</li>
    <li>Pilih tetangga dengan derajat sisa TERKECIL (paling terjepit).</li>
    <li>Alasan intuitif: segera mengunjungi sudut dan tepi agar tidak tertinggal buntu di akhir.</li>
    <li>Penanganan seri (tie-breaking): pilih kotak paling dekat ke tepi atau urut koordinat terkecil.</li>
    <li>Peringatan: heuristik sangat ampuh tetapi bukan jaminan matematis 100% di setiap ukuran papan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Warnsdorff adalah heuristik tamak (greedy) yang memilih langkah berikutnya v_{k+1} = argmin deg_sisa(u) di antara seluruh tetangga u yang belum dikunjungi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah ulangi: hitung jumlah tetangga belum terpakai dari tiap opsi langkah L -&gt; pilih yang nilainya minimum -&gt; lanjutkan sampai n = m*n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kuda berada di (3,2) papan 5x5 dan memiliki opsi (1,1) [derajat sisa 1] serta (4,4) [derajat sisa 5], Warnsdorff langsung memilih (1,1) agar sudut tidak terisolasi. Latihan: Mengapa kita lebih baik segera mengunjungi kotak yang derajat sisanya turun menjadi 1? Kunci: Karena jika tidak segera dikunjungi sekarang, saat kita pindah ke tempat lain ia bisa kehilangan satu-satunya jalan masuk dan tak pernah bisa dikunjungi lagi.</p>
  <h4>Batas Cakupan</h4>
  <p>Heuristik pencarian jalur manual; tidak membuktikan ketidakberadaan tur jika suatu percobaan buntu.</p>
  <h4>Keterkaitan</h4>
  <p>Peningkatan langsung dari pemangkasan manual di Bab 6.B. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kotak di tengah papan (derajat besar) lebih dulu sehingga kotak-kotak sudut menjadi terisolasi di akhir.</p>
  </details>

  <details>
  <summary><h3>E. Tur ortogonal (kisi m x n) dan kapan siklus ada</h3></summary>
  <p><strong>Catatan:</strong> Merangkum syarat lengkap keberadaan siklus Hamilton pada graf kisi segiempat G_{m,n} (langkah benteng satu petak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dengan cepat apakah kisi m x n memiliki siklus Hamilton (m*n genap dan m, n &gt;= 2) dan menggambar pola zig-zagnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi G_{m,n} (m, n &gt;= 2) memiliki siklus Hamilton &lt;=&gt; m*n genap.</li>
    <li>Pola zig-zag klasik: bila m genap, turun sepanjang kolom 1, sisir mendatar bolak-balik di baris 2..m, lalu pulang di baris 1.</li>
    <li>Bila m dan n keduanya ganjil, kisi tidak punya siklus Hamilton (argumen hitam-putih).</li>
    <li>Kisi m x n selalu punya jalur Hamilton (cukup pola ular bolak-balik).</li>
    <li>Untuk tur kuda tertutup (Teorema Schwenk): pada m &lt;= n, ada &lt;=&gt; tidak termasuk (m,n) ganjil-ganjil, m=1,2,4, atau (3,4),(3,6),(3,8).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf kisi m x n (P_m □ P_n) adalah graf dengan m*n simpul di mana dua kotak bertetangga jika berbagi satu sisi penuh (selisih jarak Manhattan tepat 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kisi P_m □ P_n (m, n &gt;= 2) Hamiltonian &lt;=&gt; m*n genap. P_m □ P_n selalu traceable untuk seluruh m, n &gt;= 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi 4 x 5 (m=4 genap), siklus Hamilton dibuat dengan menelusuri kolom 1 ke bawah (4 kotak), lalu menyisir baris 4 ke kanan, naik ke baris 3 ke kiri sampai kolom 2, naik ke baris 2 ke kanan, naik ke baris 1 ke kiri kembali ke (1,1). Latihan: Apakah kisi 3 x 7 memiliki siklus Hamilton? Kunci: Tidak, karena 3*7 = 21 ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk papan segiempat penuh; papan berlubang harus dianalisis ulang dengan pewarnaan hitam-putih.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan kasus nyata rute penyapuan gudang atau lahan di Bab 15. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa kisi 1 x 4 (genap!) memiliki siklus Hamilton (terlupa syarat m, n &gt;= 2 agar ada lebar untuk berbalik arah).</p>
  </details>

  <details>
  <summary><h3>F. Pengaruh menghapus kotak dari papan catur</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji teka-teki populer menghapus dua sudut berlawanan dari papan 8x8 atau menghapus kotak tertentu lalu menguji kembali keberadaan tur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji cepat apakah papan berlubang masih mungkin memiliki jalur atau siklus Hamilton dengan menghitung ulang selisih hitam vs putih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung jumlah kotak hitam (H) dan putih (P) yang tersisa.</li>
    <li>Bila |H - P| &gt;= 1, siklus Hamilton langsung gugur.</li>
    <li>Bila |H - P| &gt;= 2, jalur Hamilton juga langsung gugur.</li>
    <li>Bila papan 8x8 dihapus dua sudut berlawanan (sama warna), tersisa 32 vs 30 sehingga baik siklus maupun jalur Hamilton gugur!</li>
    <li>Bila dihapus satu hitam dan satu putih (31 vs 31), tur masih perlu diperiksa apakah konektivitas tidak rusak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Subgraf papan berlubang diperoleh dengan menghapus himpunan kotak terlarang B dari papan m x n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisa (H, P): siklus Hamilton butuh H = P; jalur Hamilton butuh |H - P| &lt;= 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Papan 4 x 4 memiliki 8 hitam dan 8 putih. Jika kotak (1,1) [hitam] dan (1,2) [putih] dihapus, sisa 7 hitam dan 7 putih (masih lolos syarat perlu warna). Jika (1,1) dan (3,3) [keduanya hitam] dihapus, sisa 6 hitam dan 8 putih (jalur maupun siklus tertutup langsung gugur). Latihan: Apakah papan 6 x 6 yang dihapus satu kotak sudut memiliki siklus Hamilton? Kunci: Tidak, karena total tersisa 35 kotak (ganjil).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk gerak bipartit (ortogonal dan kuda).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengaitkan langsung dengan prinsip Bab 5.B. Sumber: Rosen (2019), §10.5; Lehman, Leighton, &amp; Meyer (2015), Ch. 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung total kotak tersisa genap tanpa memeriksa apakah jumlah hitam dan putihnya sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Siklus Hamilton untuk rute keliling</h2></summary>
<p><strong>Catatan:</strong> Mengenalkan masalah perjalanan keliling (Traveling Salesperson Problem / TSP) berbobot sebagai aplikasi paling terkenal dari siklus Hamilton, lengkap dengan contoh kecil dan heuristik dasar.</p>

  <details>
  <summary><h3>A. Dari siklus Hamilton ke rute keliling berbobot (TSP)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan bobot jarak/biaya pada tiap sisi graf lengkap untuk mencari siklus Hamilton dengan total bobot minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan masalah TSP dari tabel jarak antar kota dan menghitung total bobot sebuah siklus Hamilton yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Input: graf lengkap berbobot (K_n, w) dengan w(e) &gt;= 0 menyatakan jarak/biaya.</li>
    <li>Kandidat solusi: seluruh siklus Hamilton tak berarah (sebanyak (n-1)!/2).</li>
    <li>Tujuan: meminimalkan total bobot W(C) = sum_{e in C} w(e).</li>
    <li>Perbedaan: masalah Hamilton bertanya 'apakah ada?', sedangkan TSP bertanya 'mana yang termurah?'.</li>
    <li>Catatan bobot kembali: jangan lupa menjumlahkan sisi penutup dari kota terakhir pulang ke kota asal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah Penjual Keliling (TSP) pada graf lengkap berbobot K_n mencari siklus Hamilton C yang meminimalkan jumlah bobot sisi W(C) = sum_{e in E(C)} w(e).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W(v_1 - v_2 - ... - v_n - v_1) = sum_{i=1}^{n-1} w(v_i, v_{i+1}) + w(v_n, v_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4 kota (A, B, C, D) dengan bobot AB=2, BC=3, CD=4, DA=5, AC=6, BD=7: rute A-B-C-D-A berjarak 2+3+4+5 = 14; rute A-C-B-D-A berjarak 6+3+7+5 = 21. Latihan: Hitung bobot rute ketiga A-B-D-C-A pada graf yang sama. Kunci: 2 + 7 + 4 + 6 = 19. Jadi rute optimal adalah A-B-C-D-A (14).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tingkat pengantar untuk n kecil; metode optimasi lanjut (branch-and-bound, pemrograman dinamik) di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 7.B dan persiapan kajian kasus Bab 18. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan jarak kembali dari kota terakhir ke kota asal sehingga hasil hanya berupa panjang jalur terbuka.</p>
  </details>

  <details>
  <summary><h3>B. Pencarian menyeluruh pada n = 4 dan n = 5 kota</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan TSP eksak dengan mendaftar seluruh (n-1)!/2 siklus Hamilton dan mencatat mengapa cara ini tidak praktis untuk n besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar tepat 3 siklus pada K_4 (dan 12 siklus pada K_5) secara sistematis serta menentukan solusi optimalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk n = 4: hanya 3 siklus unik — mudah diperiksa habis.</li>
    <li>Untuk n = 5: 12 siklus unik — masih bisa diperiksa dengan tabel rapi.</li>
    <li>Untuk n = 10: 181.440 siklus unik — mulai tak realistis secara manual.</li>
    <li>Untuk n = 15: &gt; 43 miliar siklus unik.</li>
    <li>Inilah alasan praktis mengapa dibutuhkan heuristik cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Enumerasi penuh (brute-force TSP) mengevaluasi bobot setiap satu dari (n-1)!/2 siklus Hamilton berbeda untuk menjamin tercapainya minimum global.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Banyak siklus diuji = (n - 1)!/2: n=4 -&gt; 3; n=5 -&gt; 12; n=6 -&gt; 60; n=10 -&gt; 181.440.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4 kota (1,2,3,4), tiga siklus yang selalu wajib dicek adalah 1-2-3-4-1, 1-2-4-3-1, dan 1-3-2-4-1. Pilih nilai minimum. Latihan: Jika waktu pengecekan 1 siklus adalah 1 milidetik, berapa detik yang dibutuhkan untuk mengecek seluruh siklus K_7 secara menyeluruh? Kunci: (7-1)!/2 = 360 siklus =&gt; 0,36 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk demonstrasi eksak ukuran kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan laju faktorial pada Bab 16. Sumber: Rosen (2019), §10.5-10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rute 1-2-3-4-1 dan 1-4-3-2-1 dua kali sehingga daftar menjadi 6 rute untuk K_4.</p>
  </details>

  <details>
  <summary><h3>C. Heuristik tetangga terdekat (nearest neighbor)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan aturan tamak paling populer untuk memperoleh siklus Hamilton yang cukup baik secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan heuristik tetangga terdekat dari suatu titik awal dan memahami mengapa hasilnya belum tentu optimal global.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari simpul awal v_1.</li>
    <li>Di setiap langkah, pindah ke simpul belum dikunjungi yang memiliki bobot sisi terkecil.</li>
    <li>Sesudah semua n simpul dikunjungi, tutup kembali ke v_1.</li>
    <li>Kelebihan: sangat cepat dan mudah dijalankan manual.</li>
    <li>Kelemahan: langkah akhir terpaksa pulang lewat sisi yang sangat mahal sehingga bisa gagal optimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Heuristik tetangga terdekat (nearest neighbor) membangun siklus Hamilton secara tamak dengan selalu memilih sisi berbobot minimum ke simpul yang belum dikunjungi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>v_{k+1} = argmin_{u belum dikunjungi} w(v_k, u); tutup dengan sisi (v_n, v_1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4 kota dengan AB=2, BC=3, CD=4, DA=5, AC=6, BD=7: mulai dari A -&gt; B (2) -&gt; C (3) -&gt; D (4) -&gt; A (5) total 14 (kebetulan optimal). Bila mulai dari D: D-&gt;C(4)-&gt;B(3)-&gt;A(2)-&gt;D(5) juga 14. Latihan: Mengapa heuristik ini bisa memberikan hasil berbeda jika dimulai dari kota yang berbeda? Kunci: Karena pilihan tamak lokal pertama bergantung pada bobot sisi yang menempel pada kota awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menghasilkan pendekatan yang baik; bukan bukti keoptimalan.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada kajian kasus rute antar kecamatan di Bab 18. Sumber: Epp (2020), §10.1; Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim hasil nearest neighbor pasti merupakan rute terpendek global tanpa membandingkan alternatif lain.</p>
  </details>

  <details>
  <summary><h3>D. Heuristik sisi termurah (sorted edges / greedy edge)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan alternatif heuristik dengan mengurutkan semua sisi dari termurah ke termahal sambil mematuhi aturan siklus Hamilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan algoritma sisi termurah sambil mencegah simpul berderajat 3 dan sub-siklus prematur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutkan seluruh m sisi dari bobot terkecil ke terbesar.</li>
    <li>Tambahkan sisi berikutnya HANYA jika: (1) tidak membuat simpul mana pun berderajat 3, dan (2) tidak menutup siklus berpanjang &lt; n.</li>
    <li>Berhenti tepat ketika terkumpul n sisi (membentuk satu siklus Hamilton lengkap).</li>
    <li>Sering memberi hasil lebih bagus daripada tetangga terdekat.</li>
    <li>Penerapan ulang dari prinsip faktor-2 Bab 2.C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma sisi termurah (cheapest link / sorted edges) memilih sisi secara global dari yang terkecil dengan dua kendala: derajat tiap simpul &lt;= 2 dan tanpa sub-siklus pendek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Loop sisi terurut e: jika deg_H(u) &lt; 2 dan deg_H(v) &lt; 2 dan (tidak membentuk sub-siklus k &lt; n), masukkan e ke H.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_4 (AB=2, BC=3, CD=4, DA=5, AC=6, BD=7): ambil AB(2), BC(3), CD(4). Sisi berikutnya DA(5) menutup siklus panjang 4 = n (sah!). Total 14. Latihan: Jika sudah dipilih AB, BC, dan CA pada graf 5 kota, mengapa CA harus ditolak? Kunci: Membentuk sub-siklus segitiga panjang 3 &lt; 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengantar heuristik; tidak menjamin solusi optimal pada graf umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung erat dengan aturan dua sisi per simpul Bab 2.C. Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima sisi termurah ke-3 yang langsung membentuk segitiga tertutup pada graf 5 kota.</p>
  </details>

  <details>
  <summary><h3>E. Perbaikan sederhana lewat tukar dua sisi (2-opt)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ide memperbaiki rute yang bersilangan dengan memutus dua sisi dan menyambungnya ulang secara lebih pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi sepasang sisi {a, b} dan {c, d} pada siklus Hamilton lalu menguji apakah penukaran {a, c} dan {b, d} menurunkan total bobot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala visual di peta: dua ruas jalan yang saling bersilangan biasanya tidak optimal.</li>
    <li>Ambil dua sisi tak berdekatan {a, b} dan {c, d} pada siklus.</li>
    <li>Uji apakah w(a, c) + w(b, d) &lt; w(a, b) + w(c, d).</li>
    <li>Jika lebih kecil, balik arah sub-jalur antara b dan c agar tetap satu siklus tunggal.</li>
    <li>Ulangi hingga tidak ada lagi penukaran yang menurunkan biaya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi 2-opt mengganti dua sisi tak berdekatan {a, b} dan {c, d} dalam siklus Hamilton dengan {a, c} dan {b, d} (sambil membalik segmen lintasan b..c) guna mempertahankan konektivitas satu siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbaikan terjadi bila Delta = [w(a, c) + w(b, d)] - [w(a, b) + w(c, d)] &lt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada siklus A-C-B-D-A dengan AC=6, BD=7, AB=2, CD=4: tukar {A,C} dan {B,D} menjadi {A,B} dan {C,D}. Delta = (2+4) - (6+7) = -7 (hemat 7 satuan!), siklus baru A-B-C-D-A. Latihan: Jika suatu siklus setelah ditukar malah terpecah menjadi dua siklus kecil, mengapa itu terjadi? Kunci: Karena memasangkan {a, d} dan {b, c} dengan salah atau lupa membalik urutan sub-jalur di antaranya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk perbaikan lokal satu langkah (2-opt); dapat terjebak pada minimum lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan dipakai sebagai verifikasi kualitas rute di Bab 18. Sumber: West (2001), §7.2; Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih dua sisi yang berbagi simpul (berdekatan) sehingga penukaran tidak mengubah struktur siklus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel kasus Hamilton</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh keluarga graf klasik ke dalam tabel acuan cepat mengenai sifat traceable, Hamiltonian, Eulerian, dan rumus banyak siklusnya.</p>

  <details>
  <summary><h3>A. Tabel keluarga dasar: P_n, C_n, K_n, dan W_n</h3></summary>
  <p><strong>Catatan:</strong> Menyusun acuan cepat sifat dasar lintasan, siklus, lengkap, dan roda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan secara instan status jalur/siklus Hamilton dan jumlah siklus berbeda pada P_n, C_n, K_n, dan W_n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>P_n (n &gt;= 2): traceable = Ya, Hamiltonian = Tidak.</li>
    <li>C_n (n &gt;= 3): traceable = Ya, Hamiltonian = Ya (tepat 1 siklus).</li>
    <li>K_n (n &gt;= 3): traceable = Ya, Hamiltonian = Ya ((n-1)!/2 siklus).</li>
    <li>W_n (n &gt;= 3, 1 pusat + n keliling): traceable = Ya, Hamiltonian = Ya.</li>
    <li>Semua perbandingan disertai nilai ambang n terkecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf roda W_n (n &gt;= 3) terbentuk dari siklus C_n ditambah satu simpul pusat yang bertetangga dengan seluruh n simpul keliling (total n + 1 simpul).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>W_n: |V| = n + 1, |E| = 2n, delta = 3, selalu Hamiltonian (misal c - v_1 - v_2 - ... - v_n - c).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada W_4 (5 simpul, 8 sisi), sebuah siklus Hamilton adalah c-v_1-v_2-v_3-v_4-c. Latihan: Tentukan berapa banyak siklus Hamilton berbeda pada W_4 (pilih mana dua jari yang dipakai pusat c!). Kunci: Pusat c harus memilih 2 simpul keliling berurutan agar tidak terbentuk sub-siklus =&gt; tepat 4 siklus berbeda (secara umum W_n memiliki n siklus Hamilton).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk keluarga graf dasar tanpa modifikasi penghapusan sisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 1, 2, dan 7. Sumber: Rosen (2019), §10.2 &amp; §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa W_n gagal Hamiltonian karena semua simpul keliling berderajat 3 (ganjil).</p>
  </details>

  <details>
  <summary><h3>B. Tabel graf bipartit dan graf kisi: K_{m,n} dan P_m □ P_n</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sifat traceable dan Hamiltonian seluruh variasi graf dua sisi dan papan kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan syarat untuk K_{m,n} dan kisi m x n tanpa tertukar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>K_{m,n} Hamiltonian &lt;=&gt; m = n &gt;= 2.</li>
    <li>K_{m,n} traceable &lt;=&gt; |m - n| &lt;= 1.</li>
    <li>Kisi P_m □ P_n (m, n &gt;= 2) Hamiltonian &lt;=&gt; m*n genap.</li>
    <li>Kisi P_m □ P_n selalu traceable untuk seluruh m, n &gt;= 1.</li>
    <li>Pohon bintang K_{1,n} (n &gt;= 3): bukan traceable dan bukan Hamiltonian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan tabulasi memetakan parameter ukuran (m, n) langsung ke predikat biner (Ya/Tidak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat: K_{m,n} cek m=n&gt;=2; Kisi cek m,n&gt;=2 dan m*n genap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: K_{2,2} (genap, m=n=2) dan kisi 2x2 sama-sama C_4 sehingga keduanya Hamiltonian. Latihan: Bandingkan K_{2,3} terhadap kisi 2x3. Kunci: K_{2,3} hanya traceable (tidak Hamiltonian karena 2!=3), sedangkan kisi 2x3 traceable DAN Hamiltonian (2*3=6 genap).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf bipartit dan kisi lengkap tanpa lubang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 8 dan Bab 9.E. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar syarat K_{m,n} (m = n) dengan syarat kisi (cukup m*n genap meski m != n, seperti 2x3).</p>
  </details>

  <details>
  <summary><h3>C. Tabel graf polihedral dan graf klasik (kubus, dodekahedron, Petersen)</h3></summary>
  <p><strong>Catatan:</strong> Memuat parameter n, m, derajat, Euler, dan Hamilton bagi graf terkenal di buku teks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali profil lengkap kubus Q_3, oktahedron, dodekahedron, ikosahedron, dan graf Petersen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetrahedron (K_4): n=4, m=6, 3-reg, Euler=Tidak, Hamilton=Ya.</li>
    <li>Kubus Q_3: n=8, m=12, 3-reg, Euler=Tidak, Hamilton=Ya.</li>
    <li>Oktahedron: n=6, m=12, 4-reg, Euler=Ya, Hamilton=Ya.</li>
    <li>Dodekahedron: n=20, m=30, 3-reg, Euler=Tidak, Hamilton=Ya.</li>
    <li>Petersen: n=10, m=15, 3-reg, Euler=Tidak, Hamilton=Tidak (traceable=Ya).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf Platonik adalah graf rangka dari lima bangun ruang beraturan cembung: tetrahedron, kubus, oktahedron, dodekahedron, dan ikosahedron.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fakta ringkas: kelima graf Platonik semuanya Hamiltonian; hanya oktahedron (4-reguler, derajat genap) yang sekaligus Eulerian, sedangkan tetrahedron, kubus, dodekahedron (3-reguler), dan ikosahedron (5-reguler) bukan Eulerian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Oktahedron berderajat 4 (genap) sehingga memiliki sirkuit Euler sekaligus siklus Hamilton. Dodekahedron berderajat 3 (ganjil) sehingga hanya Hamiltonian. Latihan: Graf klasik mana dari lima contoh di atas yang TIDAK Hamiltonian? Kunci: Graf Petersen (10 simpul, 15 sisi, 3-reguler).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sifat lintasan Euler/Hamilton; sifat muka dan planaritas V-E+F=2 menjadi milik Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 1.B, 2.E, dan 5.D. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua graf 3-reguler simetris (seperti Petersen) pasti Hamiltonian seperti Q_3 dan dodekahedron.</p>
  </details>

  <details>
  <summary><h3>D. Tabel perbandingan syarat perlu dan syarat cukup</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh teorema di Bab 4 dan Bab 5 menjadi satu tabel referensi dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan dengan tegas mana kondisi 'Jika benar =&gt; Hamiltonian' dan mana 'Jika salah =&gt; TIDAK Hamiltonian'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat CUKUP (benar =&gt; Ya): Dirac (delta &gt;= n/2), Ore (deg(u)+deg(v) &gt;= n), m &gt;= C(n-1,2)+2, penutupan c(G) = K_n.</li>
    <li>Syarat PERLU (salah =&gt; Tidak): n &gt;= 3, terhubung, delta &gt;= 2, 2-terhubung (tanpa titik potong), c(G-S) &lt;= |S|, |A|=|B| (bipartit).</li>
    <li>Tidak ada satu pun syarat di atas yang sekaligus perlu dan cukup untuk graf umum.</li>
    <li>Arah implikasi selalu dicek sebelum menulis simpulan.</li>
    <li>Gunakan tabel ini sebagai lembar contekan audit bukti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel arah implikasi memisahkan kondisi pengesah (sufficient) dari kondisi penggugur (necessary).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup =&gt; Hamiltonian =&gt; Perlu. Gagal Perlu =&gt; Non-Hamiltonian. Gagal Cukup =&gt; belum dapat disimpulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika graf n = 6 memiliki satu simpul potong, ia gagal syarat perlu (2-terhubung) =&gt; pasti non-Hamiltonian. Jika graf n = 6 gagal Dirac (delta = 2), belum dapat disimpulkan =&gt; lanjutkan uji siklus manual (contoh: C_6 tetap Hamiltonian). Latihan: Golongkan 'm &gt;= C(n-1,2)+2' ke syarat perlu atau cukup. Kunci: Syarat cukup.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada teorema elementer graf sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 4 dan Bab 5 menjadi alat cepat di Bab 13. Sumber: West (2001), §7.2; Diestel (2017), Ch. 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan baris syarat cukup sebagai syarat perlu.</p>
  </details>

  <details>
  <summary><h3>E. Alur pemeriksaan lima tahap untuk graf sembarang</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tabel kasus, syarat perlu, syarat cukup, dan pencarian runut balik ke dalam satu SOP pemeriksaan berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur lima langkah teratur setiap kali diminta menilai apakah graf G Hamiltonian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: kenali apakah G termasuk keluarga terkenal (P_n, C_n, K_n, K_{m,n}, kisi, Petersen).</li>
    <li>Tahap 2: jalankan uji syarat perlu cepat (terhubung, delta &gt;= 2, tanpa jembatan/titik potong, paritas bipartit).</li>
    <li>Tahap 3: jalankan uji syarat cukup cepat (Dirac, Ore, jumlah sisi m).</li>
    <li>Tahap 4: bila belum terjawab, jalankan pemangkasan sisi wajib derajat 2 atau cari c(G - S) &gt; |S|.</li>
    <li>Tahap 5: jika masih terbuka, bangun pohon runut balik lengkap (Bab 6.C).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SOP lima tahap meminimalkan waktu kerja dengan mengurutkan uji paling murah terlebih dahulu sebelum melakukan pencarian pohon cabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan: Keluarga -&gt; Perlu cepat -&gt; Cukup cepat -&gt; Sisi wajib / c(G-S) -&gt; Backtracking.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan graf K_5 - 1 sisi (n=5, m=9). Tahap 2 lolos. Tahap 3: m = 9 &gt;= C(4,2)+2 = 8 =&gt; langsung terbukti Hamiltonian dalam 5 detik tanpa menggambar rute. Latihan: Tahap mana yang langsung menyelesaikan pertanyaan tentang graf K_{3,4}? Kunci: Tahap 1/2 (bipartit tak seimbang, 3 != 4 =&gt; langsung non-Hamiltonian).</p>
  <h4>Batas Cakupan</h4>
  <p>Praktis secara manual untuk graf kecil-menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan langsung dipakai pada Bab 13 dan Bab 14. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menggambar pohon coba-coba pada Tahap 5 padahal satu titik potong atau uji Dirac sudah menyelesaikan soal di Tahap 2/3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum Hamilton</h2></summary>
<p><strong>Catatan:</strong> Katalog kesalahan logika, salah hitung, dan kekeliruan visual yang paling sering muncul saat mengerjakan soal jalur dan siklus Hamilton.</p>

  <details>
  <summary><h3>A. Tertukar aturan derajat genap Euler dengan Hamilton</h3></summary>
  <p><strong>Catatan:</strong> Membongkar kesalahan paling sering: mengklaim graf tidak Hamiltonian karena ada simpul berderajat ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki argumen yang mencampur kriteria paritas Euler ke masalah Hamilton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>K_4 dan kubus Q_3 seluruhnya berderajat 3 (ganjil), namun keduanya Hamiltonian.</li>
    <li>Graf dasi kupu-kupu seluruhnya berderajat genap, namun tidak Hamiltonian.</li>
    <li>Paritas derajat hanya mengatur sirkuit/jalur Euler (Buku 20).</li>
    <li>Untuk Hamilton, yang penting adalah derajat minimum &gt;= 2 dan struktur konektivitas.</li>
    <li>Uji cepat: setiap kali melihat kata 'derajat ganjil', periksa apakah soalnya Euler atau Hamilton.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan transfer Euler-Hamilton adalah penggunaan syarat paritas derajat (yang khusus untuk sisi) pada masalah kunjungan simpul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat: Euler -&gt; derajat genap; Hamilton -&gt; tiap simpul dipakai sekali (boleh derajat ganjil!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim salah: 'W_4 tidak Hamiltonian karena memiliki 4 simpul berderajat 3.' Koreksi: W_4 Hamiltonian melalui c-v_1-v_2-v_3-v_4-c. Latihan: Tentukan apakah graf dodekahedron (semua derajat 3) memiliki siklus Hamilton. Kunci: Ya (teka-teki Icosian).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan kekeliruan konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali perbedaan Bab 3.A. Sumber: Rosen (2019), §10.5; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 'jumlah simpul derajat ganjil = 0' ke daftar syarat perlu siklus Hamilton.</p>
  </details>

  <details>
  <summary><h3>B. Menganggap gagal Dirac atau Ore berarti graf tidak Hamiltonian</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kekeliruan logika membalik implikasi (converse fallacy / denying the antecedent).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan 'syarat cukup gagal' dari 'terbukti tidak ada siklus Hamilton'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk salah: P =&gt; Q, bukan P, maka disimpulkan bukan Q.</li>
    <li>Contoh nyata: C_10 gagal Dirac (2 &lt; 5) dan gagal Ore (4 &lt; 10), tetapi C_10 tetap Hamiltonian.</li>
    <li>Bila uji cukup gagal, status graf masih 'BELUM DIKETAHUI'.</li>
    <li>Untuk menjawab 'Tidak', wajib buktikan pelanggaran syarat perlu atau selesaikan pohon runut balik.</li>
    <li>Latihan menyunting kalimat kesimpulan agar presisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan membalik implikasi terjadi ketika syarat cukup dianggap seolah-olah syarat perlu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salah: ¬(Dirac) =&gt; ¬(Hamiltonian). Benar: (Dirac) =&gt; (Hamiltonian); untuk menolak pakai ¬(Syarat Perlu) =&gt; ¬(Hamiltonian).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf prisma segitiga (n=6, semua derajat 3), nilai delta = 3 = 6/2 kebetulan lolos Dirac. Pada prisma segiempat/kubus Q_3 (n=8, semua derajat 3), delta = 3 &lt; 4 gagal Dirac, namun Q_3 tetap Hamiltonian lewat kode Gray. Latihan: Sunting kalimat 'Graf ini tidak Hamiltonian karena gagal Teorema Ore.' Kunci: 'Graf ini tidak memenuhi syarat cukup Teorema Ore, sehingga keberadaannya masih harus diperiksa dengan metode lain.'</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan logika pembuktian.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan Bab 3.C, Bab 4, dan Bab 5.E. Sumber: West (2001), §7.2; Diestel (2017), Ch. 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pemeriksaan segera setelah mendapati delta(G) &lt; n/2.</p>
  </details>

  <details>
  <summary><h3>C. Mengulang satu simpul di tengah lintasan atau lupa menutup siklus</h3></summary>
  <p><strong>Catatan:</strong> Membedah kesalahan teknis saat menuliskan urutan rute secara manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan pengulangan simpul tersembunyi dan memastikan sisi penutup {v_n, v_1} benar-benar ada di graf.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terutama terjadi saat melintas graf besar (n &gt;= 8) di mana pandangan melompat.</li>
    <li>Kesalahan kedua: menemukan jalur Hamilton (ujung tak bertetangga) lalu melaporkannya sebagai siklus.</li>
    <li>Kesalahan ketiga: melewati satu simpul terpencil di sudut gambar.</li>
    <li>Kebiasaan mencoret simpul pada daftar cek 1..n saat menulis urutan.</li>
    <li>Cek akhir selalu menghitung panjang string dan adanya sisi penutup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat teknis rute adalah ketidaksesuaian antara definisi formal siklus Hamilton dan urutan simpul yang dituliskan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib cek: daftar simpul unik == V(G), tidak ada pengulangan internal, dan {v_n, v_1} in E(G).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf dua segitiga berbagi simpul C (A-B-C dan C-D-E), urutan A-B-C-D-E-C-A mengulang simpul C (dan A) sehingga bukan siklus Hamilton. Latihan: Pada graf P_4 (1-2-3-4), mengapa 1-2-3-4 bukan siklus Hamilton? Kunci: Tidak ada sisi {4, 1} untuk menutup kembali ke simpul awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesalahan penulisan solusi manual.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan protokol verifikasi Bab 6.E. Sumber: Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap urutan n simpul otomatis membentuk siklus tanpa mengecek apakah simpul terakhir terhubung dengan simpul pertama.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung sub-siklus terpisah sebagai satu siklus Hamilton</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan jebakan klasik saat memakai aturan derajat-2: semua simpul punya 2 sisi tetapi hasilnya terpecah menjadi dua lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi faktor-2 tak terhubung (dua siklus kecil) dan membedakannya dari satu siklus Hamilton tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh graf prisma segitiga (6 simpul): memilih segitiga atas + segitiga bawah membuat semua simpul berderajat tepat 2!</li>
    <li>Tetapi itu adalah DUA siklus panjang 3, bukan SATU siklus panjang 6.</li>
    <li>Sifat wajib siklus Hamilton: seluruh n simpul harus berada dalam SATU komponen terhubung tunggal.</li>
    <li>Saat menandai sisi tebal, selalu ikuti rantai dari v_1 dan hitung berapa simpul tercapai sebelum kembali.</li>
    <li>Jika kembali ke v_1 sebelum hitungan mencapai n -&gt; gagal (sub-siklus).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sub-siklus terpisah (faktor-2 diskonek) adalah subgraf merentang berderajat 2 di tiap simpul yang terdiri dari &gt;= 2 siklus saling lepas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat lengkap: deg_H(v) = 2 untuk semua v DAN jumlah komponen c(H) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_6, dua segitiga terpisah (1-2-3-1) dan (4-5-6-4) memberi derajat 2 di semua simpul, tetapi bukan siklus Hamilton. Solusi valid harus menyatukannya, misal 1-2-3-4-5-6-1. Latihan: Jika subgraf H pada graf n = 8 memiliki tepat 8 sisi dan tiap simpul berderajat 2, apakah H pasti siklus Hamilton? Kunci: Tidak; H bisa berupa dua C_4 terpisah atau satu C_3 ditambah satu C_5.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pada verifikasi faktor-2.</p>
  <h4>Keterkaitan</h4>
  <p>Peringatan langsung terhadap Bab 2.C dan Bab 6.D. Sumber: West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menelusuri segera setelah setiap simpul memiliki tepat 2 sisi berwarna tebal.</p>
  </details>

  <details>
  <summary><h3>E. Salah hitung jumlah siklus pada graf simetris</h3></summary>
  <p><strong>Catatan:</strong> Merangkum galat kombinatorial saat lupa membagi rotasi n atau pembalikan arah 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki rumus salah (seperti n! atau (n-1)!) menjadi (n-1)!/2 untuk K_n dan k!(k-1)!/2 untuk K_{k,k}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lupa rotasi (membagi n) -&gt; menghasilkan hitungan n kali terlalu besar.</li>
    <li>Lupa pembalikan arah (membagi 2) -&gt; menghasilkan hitungan 2 kali terlalu besar.</li>
    <li>Uji kewajaran wajib pada n = 3 (K_3 hanya punya 1 siklus) dan k = 2 (K_{2,2} hanya punya 1 siklus).</li>
    <li>Bedakan pertanyaan 'berapa siklus tak berarah' vs 'berapa rute berarah dari kota asal tetap A'.</li>
    <li>Pada rute berarah dari asal tetap A: tidak dibagi 2 (tetap (n-1)!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat hitung simetri terjadi ketika beberapa representasi urutan dari satu siklus yang sama dihitung sebagai solusi berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek wajib: K_n (tak berarah) = (n-1)!/2; K_n (berarah, asal tetap) = (n-1)!; K_{k,k} (tak berarah) = k!(k-1)!/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang siswa menghitung 24 siklus Hamilton pada K_4 (4! = 24). Cek kewajaran: K_4 hanya punya 6 sisi; mustahil ada 24 siklus berbeda (faktanya hanya 3!). Latihan: Jika sebuah rumus calon jumlah siklus pada K_n memberi nilai 2 pada n = 3, faktor koreksi apa yang terlewat? Kunci: Pembagi 2 untuk simetri pembalikan arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penghitungan siklus pada graf lengkap dan bipartit lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7.B, Bab 8.B, dan Bab 16. Sumber: Rosen (2019), §6.3 &amp; §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan 2 untuk n = 2 (saat siklus belum ada) atau lupa membaca apakah soal membedakan arah perjalanan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan memeriksa Hamilton</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan bertahap untuk menguji apakah sebuah graf bersifat Hamiltonian, traceable, atau tidak keduanya memakai SOP lima tahap Bab 11.E.</p>

  <details>
  <summary><h3>A. Latihan cepat memakai syarat perlu dasar</h3></summary>
  <p><strong>Catatan:</strong> Soal deteksi cepat penolakan berdasarkan simpul daun, jembatan, dan titik potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak graf non-Hamiltonian dalam hitungan detik dan menuliskan alasan syarat perlu yang dilanggar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek keterhubungan dan delta(G) &gt;= 2.</li>
    <li>Cek keberadaan jembatan atau titik potong (cut vertex).</li>
    <li>Cek uji c(G - S) &gt; |S| untuk |S| = 1 dan |S| = 2.</li>
    <li>Pisahkan soal yang menolak siklus tetapi masih menerima jalur.</li>
    <li>Wajib menuliskan alasan spesifik (bukan sekadar 'tidak ada').</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe A menguji ketepatan argumen penolakan berbasis syarat perlu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak siklus bila: tak terhubung, delta &lt;= 1, ada titik potong, atau ada S dengan c(G - S) &gt; |S|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Graf dua segitiga berbagi satu simpul pusat v memiliki titik potong v, sehingga langsung ditolak untuk siklus Hamilton (meski masih punya jalur Hamilton 1-2-v-4-5). Latihan: Tentukan status siklus dan jalur Hamilton untuk graf berbentuk huruf H (6 simpul, 5 sisi). Kunci: Tidak ada siklus (pohon/ada jembatan) dan tidak ada jalur (ada 4 daun berderajat 1 &gt; 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memuat graf kecil dengan pelanggaran syarat perlu yang jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 1.D, 2.B, dan 5.A. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menjawab 'tidak Hamiltonian' tanpa menunjuk titik potong atau himpunan S yang melanggar.</p>
  </details>

  <details>
  <summary><h3>B. Latihan memeriksa Dirac, Ore, dan batas jumlah sisi</h3></summary>
  <p><strong>Catatan:</strong> Soal penerapan tiga syarat cukup kepadatan derajat dan sisi pada graf n = 5 hingga n = 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih uji cukup yang paling cepat (Dirac, Ore, atau batas m) serta menghindari jebakan salah menyimpulkan saat uji gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung derajat minimum delta dan bandingkan dengan n/2 (Dirac).</li>
    <li>Periksa jumlah derajat seluruh pasangan tak bertetangga terhadap n (Ore).</li>
    <li>Bandingkan jumlah sisi m terhadap C(n-1, 2) + 2.</li>
    <li>Uji kasus yang gagal Dirac tetapi lolos Ore.</li>
    <li>Uji kasus yang gagal keduanya namun tetap Hamiltonian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe B melatih pemeriksaan numerik ketiga syarat cukup kepadatan graf.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dirac: delta &gt;= n/2; Ore: deg(u)+deg(v) &gt;= n (tak bertetangga); Sisi: m &gt;= C(n-1, 2) + 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Graf n = 6 dengan m = 12 sisi langsung lolos uji sisi karena C(5,2)+2 = 12 (pasti Hamiltonian). Latihan: Pada graf n = 7 dengan barisan derajat (6, 5, 5, 4, 4, 4, 4), teorema mana yang paling cepat membuktikan sifat Hamiltonian? Kunci: Teorema Dirac, karena delta = 4 &gt;= 7/2 = 3,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada graf sederhana berorde n &gt;= 3.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 4.A, 4.B, dan 4.E. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap graf berderajat (4, 4, 3, 2, 2) (n=5) tidak Hamiltonian hanya karena gagal Dirac (delta=2 &lt; 2,5).</p>
  </details>

  <details>
  <summary><h3>C. Latihan bukti non-Hamiltonian dengan sisi wajib dan bipartit</h3></summary>
  <p><strong>Catatan:</strong> Soal yang tidak memiliki titik potong namun tetap gagal karena aturan dua sisi per simpul atau ketimpangan warna hitam-putih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti kontradiksi bersih memakai sisi wajib derajat 2 maupun paritas dua warna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek apakah graf bipartit; jika ya, hitung |A| dan |B|.</li>
    <li>Tandai seluruh sisi dari simpul berderajat 2 sebagai sisi wajib.</li>
    <li>Deteksi bila ada simpul terpaksa menerima &gt;= 3 sisi wajib.</li>
    <li>Deteksi bila sisi wajib membentuk siklus lebih pendek dari n.</li>
    <li>Periksa papan berlubang dengan menghitung ulang hitam vs putih.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tipe C melatih pembuktian negatif dua lapis ketika uji konektivitas dasar lolos.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kontradiksi: (bipartit dengan |A| != |B|) atau (deg_wajib(v) &gt;= 3) atau (sub-siklus wajib &lt; n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Graf theta tiga cabang (dua ujung u, v dihubungkan tiga lintasan panjang 2) lolos 2-terhubung dan delta = 2, tetapi seluruh 6 sisinya wajib sehingga deg_H(u) = 3 (kontradiksi). Latihan: Mengapa graf bipartit dengan 4 simpul merah dan 5 simpul biru yang 2-terhubung tetap mustahil Hamiltonian? Kunci: Karena setiap siklus bipartit harus melewati simpul merah dan biru bergantian sehingga |merah| harus sama dengan |biru|.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk graf kecil yang strukturnya dapat diaudit manual.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5.B, 5.C, dan 9.B. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan terlebih dahulu bahwa graf memang bipartit (tidak ada siklus ganjil) sebelum memakai argumen |A| != |B|.</p>
  </details>

  <details>
  <summary><h3>D. Latihan membandingkan Euler versus Hamilton pada graf yang sama</h3></summary>
  <p><strong>Catatan:</strong> Soal gabungan di mana pembaca diminta menentukan empat label (Jalur Euler, Sirkuit Euler, Jalur Hamilton, Siklus Hamilton) untuk setiap graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi matriks evaluasi empat kolom dengan alasan tepat tanpa mencampur aturan Euler dan Hamilton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1: hitung simpul berderajat ganjil (untuk Euler).</li>
    <li>Uji 2: terapkan SOP Hamilton lima tahap (untuk Hamilton).</li>
    <li>Graf uji mencakup K_4, K_5, K_{2,3}, K_{2,4}, W_4, dan C_6.</li>
    <li>Bandingkan perbedaan hasil antara versi jalur terbuka dan siklus tertutup.</li>
    <li>Tulis contoh singkat untuk setiap jawaban 'Ya'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi empat-label mengklasifikasikan graf terhadap keberadaan jalur/sirkuit Euler dan jalur/siklus Hamilton secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Euler: 0 ganjil (sirkuit), 2 ganjil (jalur terbuka). Hamilton: pakai SOP Bab 11.E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk K_{2,3}: derajat (3,3,2,2,2) =&gt; 2 simpul ganjil =&gt; Jalur Euler Ada, Sirkuit Euler Tidak; bipartit 2 vs 3 =&gt; Jalur Hamilton Ada, Siklus Hamilton Tidak. Latihan: Tentukan keempat label untuk K_5. Kunci: Semua derajat 4 (genap) dan n=5 &gt;= 3 =&gt; Keempatnya Ada (Jalur Euler, Sirkuit Euler, Jalur Hamilton, Siklus Hamilton).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma konstruksi sirkuit Euler (Buku 20).</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3.A-3.B dan Bab 11. Sumber: Rosen (2019), §10.5; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan jawaban Jalur Hamilton dengan Siklus Hamilton pada K_{2,3}.</p>
  </details>

  <details>
  <summary><h3>E. Latihan diagnosis pernyataan benar/salah tentang graf Hamiltonian</h3></summary>
  <p><strong>Catatan:</strong> Soal penalaran logika berbentuk benar/salah di mana setiap klaim salah wajib disertai kontra-contoh graf kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan atau membantah klaim umum teori graf sederhana dengan kontra-contoh minimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klaim: 'Setiap graf 2-reguler terhubung Hamiltonian' (Benar: tepat C_n).</li>
    <li>Klaim: 'Setiap graf 3-reguler terhubung Hamiltonian' (Salah: Petersen).</li>
    <li>Klaim: 'Menambah sisi ke graf Hamiltonian bisa merusak siklusnya' (Salah: monoton naik).</li>
    <li>Klaim: 'Setiap graf bipartit seimbang 2-terhubung Hamiltonian' (Salah jika tak cukup padat).</li>
    <li>Klaim: 'Jika G Hamiltonian, setiap simpul berderajat &gt;= 2' (Benar).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal benar/salah teori graf menuntut pembuktian umum untuk jawaban 'Benar' dan satu kontra-contoh konkret untuk jawaban 'Salah'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan jawab: Benar =&gt; beri alasan/teorema; Salah =&gt; gambar/sebutkan satu graf kontra-contoh terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim 'Jika G tidak punya titik potong dan delta &gt;= 2 maka G Hamiltonian' adalah SALAH; kontra-contoh: K_{2,3} (2-terhubung, delta = 2, tidak Hamiltonian). Latihan: Nilai klaim 'Setiap graf dengan n = 5 dan m = 8 sederhana pasti Hamiltonian.' Kunci: Benar, karena m = 8 = C(4,2) + 2 memenuhi batas cukup Bab 4.E.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada graf sederhana tak berarah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis seluruh Bab 1–5 dan Bab 12. Sumber: West (2001), §7.2; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab 'Salah' tanpa memberikan satu pun contoh graf yang membantah pernyataan tersebut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan menemukan siklus</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan konstruktif untuk menemukan siklus atau jalur Hamilton eksplisit pada graf bertingkat, roda, prisma, kisi, papan catur, dan graf dodekahedron kecil.</p>

  <details>
  <summary><h3>A. Latihan menemukan siklus dengan aturan sisi wajib</h3></summary>
  <p><strong>Catatan:</strong> Soal graf yang memiliki beberapa simpul berderajat 2 sehingga rantai paksa langsung mempersempit solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai sisi wajib dengan metode dua pena dan menuntaskan satu siklus Hamilton terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi seluruh simpul berderajat 2 terlebih dahulu.</li>
    <li>Tebalkan kedua sisi wajib di tiap simpul derajat 2.</li>
    <li>Buang sisi berlebih saat suatu simpul sudah menerima 2 sisi tebal.</li>
    <li>Cegah sub-siklus pendek di tengah langkah.</li>
    <li>Verifikasi akhir dengan 4 cek Bab 6.E.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi sisi wajib memanfaatkan penyebaran kendala lokal hingga terbentuk satu siklus merentang tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisi wajib -&gt; buang sisa -&gt; sambungkan potongan lintasan tanpa membentuk sub-siklus prematur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf rumah (segiempat 1-2-3-4 ditambah atap segitiga 3-5-4), simpul 1, 2, dan 5 berderajat 2. Sisi wajibnya 4-1-2-3 dan 3-5-4 langsung membentuk satu siklus tunggal 1-2-3-5-4-1; sisi diagonal {3,4} otomatis terbuang. Latihan: Jika graf segilima 1-2-3-4-5-1 ditambah satu tali busur {1,3}, temukan seluruh siklus Hamilton-nya. Kunci: Hanya 1 siklus (1-2-3-4-5-1), sebab simpul 2, 4, dan 5 semuanya berderajat 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada graf kecil yang dapat diselesaikan secara visual.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2.C dan Bab 6.D. Sumber: Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan sisi {3,4} pada graf rumah sehingga membentuk sub-siklus 3-4-5-3 yang meninggalkan simpul 1 dan 2.</p>
  </details>

  <details>
  <summary><h3>B. Latihan runut balik lengkap pada graf berderajat 3–4</h3></summary>
  <p><strong>Catatan:</strong> Soal graf yang memerlukan 1–2 titik percabangan runut balik untuk menemukan siklus atau membuktikan ketiadaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar pohon pencarian runut balik rapi sampai daun V atau seluruh daun X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih simpul awal berderajat terkecil.</li>
    <li>Urutkan tetangga secara menaik agar cabang konsisten.</li>
    <li>Beri alasan di setiap daun buntu X.</li>
    <li>Hentikan pencarian begitu ditemukan satu daun V (bila soal hanya meminta satu siklus).</li>
    <li>Lanjutkan semua cabang bila soal meminta semua siklus berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi runut balik mencatat eksplorasi pohon pilihan secara sistematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pohon parsial -&gt; pangkas bila sub-siklus / simpul terisolasi -&gt; mundur bila buntu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf prisma segitiga (atas 1-2-3, bawah 4-5-6, vertikal 1-4, 2-5, 3-6), mulai 1-2-3 -&gt; turun ke 6 -&gt; 5 -&gt; 4 -&gt; kembali ke 1 (V!). Latihan: Temukan satu jalur Hamilton pada graf K_4 yang dihapus dua sisi berseberangan {1,3} dan {2,4} (tepat C_4). Kunci: 1-2-3-4 (dan siklus 1-2-3-4-1).</p>
  <h4>Batas Cakupan</h4>
  <p>Praktis secara manual untuk n &lt;= 8.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 6.C. Sumber: Rosen (2019), §10.5 &amp; §11.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ulang cabang yang simetris terbalik tanpa menyadari keduanya berasal dari pasangan sisi yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Latihan pola siklus pada graf roda, prisma, dan kubus</h3></summary>
  <p><strong>Catatan:</strong> Membangun siklus Hamilton eksplisit menggunakan struktur simetris graf keluarga tiga dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun siklus Hamilton pada W_6, prisma segilima, dan kubus Q_3 tanpa percobaan acak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Roda W_n: sisipkan pusat di antara dua simpul keliling berurutan.</li>
    <li>Prisma n-sisi: susuri keliling atas (n-1 langkah), turun ke bawah, susuri keliling bawah balik arah, naik ke atas.</li>
    <li>Kubus Q_3: gunakan urutan kode Gray 3-bit.</li>
    <li>Untuk prisma ber-n ganjil maupun genap, pola naik-turun tunggal selalu berhasil.</li>
    <li>Uji kelengkapan n simpul dan sisi penutup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi pola simetris memanfaatkan dekomposisi graf menjadi cincin-cincin sejajar atau satu pusat-keliling.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prisma n-sisi (atas a_1..a_n, bawah b_1..b_n): a_1 - a_2 - ... - a_n - b_n - b_{n-1} - ... - b_1 - a_1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada prisma segilima (10 simpul), siklus Hamilton diperoleh langsung: a_1-a_2-a_3-a_4-a_5-b_5-b_4-b_3-b_2-b_1-a_1. Latihan: Tulis satu siklus Hamilton untuk graf roda W_5 (pusat c, keliling 1-2-3-4-5). Kunci: c-1-2-3-4-5-c.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk keluarga graf prisma, roda, dan kubus kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2.E dan Bab 11.C. Sumber: Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Pada prisma, berjalan searah di cincin bawah (b_1..b_n) alih-alih berbalik arah sehingga sisi penutup {b_n, a_1} tidak ada.</p>
  </details>

  <details>
  <summary><h3>D. Latihan merancang siklus pada graf kisi dan papan catur</h3></summary>
  <p><strong>Catatan:</strong> Soal konstruksi pola sisir pada kisi m x n genap dan langkah kuda terbuka pada papan 5 x 5 memakai aturan Warnsdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar siklus kisi ortogonal 4 x 4 dan 4 x 5 serta menelusuri jalur kuda terbuka dengan panduan derajat sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kisi m x n (m genap): gunakan kolom tulang punggung 1 lalu pola sisir bolak-balik.</li>
    <li>Kisi ganjil x ganjil: buat jalur ular (Hamiltonian path) dan nyatakan siklus tidak ada.</li>
    <li>Tur kuda 5 x 5: mulai dari kotak sudut (1,1) dan terapkan Warnsdorff.</li>
    <li>Verifikasi bahwa setiap langkah kuda memenuhi Delta x^2 + Delta y^2 = 5.</li>
    <li>Verifikasi tidak ada kotak yang terinjak dua kali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi kisi dan papan catur menuntut pemenuhan aturan langkah geometris di atas tabel koordinat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek langkah kuda: (x_{k+1} - x_k)^2 + (y_{k+1} - y_k)^2 == 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kisi 2 x 4, siklus Hamilton: (1,1)-(1,2)-(1,3)-(1,4)-(2,4)-(2,3)-(2,2)-(2,1)-(1,1) (8 kotak unik). Latihan: Buat satu siklus Hamilton pada kisi 4 x 3 (4 baris, 3 kolom). Kunci: (1,1)-(2,1)-(3,1)-(4,1)-(4,2)-(4,3)-(3,3)-(3,2)-(2,2)-(2,3)-(1,3)-(1,2)-(1,1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk papan ukuran kecil yang mudah ditulis manual.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 9.D dan Bab 9.E. Sumber: Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat langkah diagonal 1x1 pada graf kisi ortogonal atau keluar batas papan saat mengaplikasikan aturan Warnsdorff.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menemukan jalur Hamilton pada graf Petersen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara konstruktif bahwa graf Petersen (meski non-Hamiltonian) tetap memiliki jalur Hamilton sepanjang 9 sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan satu jalur Hamilton valid 10 simpul pada graf Petersen dengan pelabelan cincin luar dan bintang dalam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beri label luar 1-2-3-4-5-1 dan dalam 6-8-10-7-9-6 (jari 1-6, 2-7, 3-8, 4-9, 5-10).</li>
    <li>Susuri empat sisi luar: 1-2-3-4-5.</li>
    <li>Masuk lewat satu jari ke bintang dalam: 5-10.</li>
    <li>Susuri empat sisi bintang dalam: 10-7-9-6-8 (atau mulai 10-8-6-9-7).</li>
    <li>Periksa apakah simpul akhir 8 terhubung ke 1 (tidak terhubung — sesuai sifat non-Hamiltonian).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi jalur Hamilton Petersen memadukan lintasan cincin luar dan bintang dalam dihubungkan tepat satu sisi jari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sisi Petersen (label baku): luar {1,2},{2,3},{3,4},{4,5},{5,1}; jari {1,6},{2,7},{3,8},{4,9},{5,10}; dalam {6,8},{8,10},{10,7},{7,9},{9,6}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur 1-2-3-4-5-10-8-6-9-7 melewati seluruh 10 simpul berbeda dan seluruh 9 sisinya valid (cek: {1,2},{2,3},{3,4},{4,5},{5,10},{10,8},{8,6},{6,9},{9,7} semuanya ada). Latihan: Periksa apakah ujung jalur {7, 1} merupakan sisi pada graf Petersen di atas. Kunci: Tidak (tetangga simpul 1 hanya 2, 5, dan 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk konstruksi jalur terbuka pada Petersen.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis teoritis graf Petersen di Bab 5.D. Sumber: West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sisi bintang dalam sebagai 6-7-8-9-10 (itu membuat prisma segilima, bukan graf Petersen!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita rute kunjungan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan jalur dan siklus Hamilton pada masalah nyata: rute kurir, tur inspeksi fasilitas, rotasi penguji, penjadwalan museum, dan pengiriman dengan kendala arah.</p>

  <details>
  <summary><h3>A. Rute kurir mengunjungi seluruh toko lalu kembali ke gudang</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan skenario logistik harian menjadi siklus Hamilton berbobot (TSP kecil).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan lokasi, jarak, dan kendala jalan putus ke graf berbobot lalu mencari rute optimal untuk 4–5 titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapkan gudang dan tiap toko sebagai simpul graf.</li>
    <li>Hilangkan sisi bila dua lokasi tidak punya jalur langsung (atau pakai jarak terpendek jaringan).</li>
    <li>Bandingkan hasil enumerasi penuh terhadap heuristik tetangga terdekat.</li>
    <li>Hitung total jarak pulang ke gudang.</li>
    <li>Pastikan tidak ada toko yang terlewat atau dikunjungi dua kali.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rute kurir tertutup adalah siklus Hamilton berbobot minimum yang dimulai dan diakhiri pada simpul depot/gudang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Total jarak = sum w(e) untuk n sisi yang membentuk siklus Hamilton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gudang G dan 3 toko (A, B, C) dengan GA=4, GB=6, GC=5, AB=3, BC=2, CA=7. Rute G-A-B-C-G berjarak 4+3+2+5 = 14 km; rute G-A-C-B-G berjarak 4+7+2+6 = 19 km; rute G-B-A-C-G berjarak 6+3+7+5 = 21 km. Optimal: G-A-B-C-G (14 km). Latihan: Jika jalan langsung B-C ditutup, rute mana saja yang masih mungkin? Kunci: Hanya G-B-A-C-G (jarak 21 km).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada 4–5 lokasi tanpa kendala kapasitas muatan truk (VRP).</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 10.A-10.C. Sumber: Rosen (2019), §10.5-10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih rute terbaik memakai tetangga terdekat tanpa menyadari ada penutupan jalan di sisi penutup.</p>
  </details>

  <details>
  <summary><h3>B. Rute wisata satu arah (tanpa harus pulang ke titik awal)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan tur museum atau kota yang mulai di pintu masuk dan berakhir di pintu keluar sebagai jalur Hamilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan rute wisata terbuka dengan titik awal tetap v_1 dan titik akhir tetap v_n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan dari TSP tertutup: tidak ada sisi penutup {v_n, v_1}.</li>
    <li>Penggunaan kendala simpul awal v_1 dan akhir v_n langsung memangkas ruang pencarian.</li>
    <li>Pada graf kisi ruang museum, cek warna hitam-putih agar tidak buntu.</li>
    <li>Verifikasi setiap ruangan dilewati tepat sekali.</li>
    <li>Pencarian jalur minimum bila tiap perpindahan ruang memiliki jarak tertentu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jalur wisata terbuka dari s ke t adalah jalur Hamilton v_1, ..., v_n dengan syarat tambahan v_1 = s dan v_n = t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek cepat pada kisi bipartit: bila s dan t sewarna, jumlah total simpul n wajib GANJIL; bila beda warna, n wajib GENAP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah galeri 3x3 ruang (hitam-putih: 5 hitam, 4 putih) memiliki pintu masuk di sudut (1,1) [hitam] dan pintu keluar di sudut (3,3) [hitam]. Karena keduanya hitam dan 5 - 4 = 1, jalur Hamilton terbuka mungkin ada! Latihan: Jika pintu keluar digeser ke (1,2) [putih] pada galeri 3x3, apakah masih ada jalur Hamilton? Kunci: Tidak, karena jalur hitam-putih pada 9 kotak wajib mulai dan berakhir di kotak warna mayoritas (hitam).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk kunjungan tunggal per ruang tanpa kendala waktu tunggu.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 1 dan Bab 9.B. Sumber: Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat siklus tertutup |H| = |P| pada masalah wisata terbuka yang tidak mengharuskan kembali ke pintu masuk.</p>
  </details>

  <details>
  <summary><h3>C. Penjadwalan inspeksi mesin atau menara dengan syarat koneksi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan aturan 'dua tugas berurutan harus berbagi komponen/lokasi yang dekat' ke pencarian jalur/siklus Hamilton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kelayakan jadwal inspeksi memakai Teorema Dirac/Ore dan menyusun satu jadwal valid.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul merepresentasikan unit/stasiun inspeksi.</li>
    <li>Sisi menghubungkan dua unit yang memenuhi syarat transisi aman.</li>
    <li>Jika setiap unit punya &gt;= n/2 alternatif aman, jadwal siklik pasti ada (Dirac).</li>
    <li>Jika ada unit terisolasi atau dua grup terpisah oleh satu unit kunci, jadwal tertutup mustahil.</li>
    <li>Penyajian solusi akhir dalam urutan bernomor 1..n.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf transisi layak memetakan seluruh tugas ke simpul dan pasangan transisi yang diperbolehkan ke sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>G memiliki jadwal melingkar tanpa ulang &lt;=&gt; G Hamiltonian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ada 6 mesin; tiap mesin dapat berpindah langsung ke minimal 3 mesin lain. Karena delta &gt;= 3 = 6/2, menurut Teorema Dirac pasti ada siklus inspeksi tertutup yang mengunjungi semua 6 mesin tepat sekali. Latihan: Jika 5 mesin memiliki transisi di mana 1 mesin hanya bisa berpindah ke 1 mesin lain, apakah siklus tertutup mungkin? Kunci: Tidak (delta = 1 &lt; 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan kelayakan urutan tanpa penjadwalan durasi jam/shift.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 4.A dan Bab 5.A. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira masalah ini adalah pewarnaan graf (Buku 23) padahal yang diminta adalah urutan kunjungan tunggal semua simpul.</p>
  </details>

  <details>
  <summary><h3>D. Pengaturan tempat duduk melingkar agar semua berteman</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan siklus Hamilton pada teka-teki klasik meja bundar di mana setiap dua orang bersebelahan harus saling mengenal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan daftar pertemanan menjadi graf, menguji syarat Dirac/Ore, dan menyusun denah meja bundar yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul = tamu; sisi = pasangan tamu yang saling mengenal.</li>
    <li>Susunan meja bundar sah persis sama dengan siklus Hamilton.</li>
    <li>Jika tiap tamu mengenal minimal setengah dari total tamu (deg &gt;= n/2), susunan meja bundar PASTI ada (Dirac).</li>
    <li>Jika ada 1 tamu yang hanya mengenal 1 orang, susunan meja bundar mustahil.</li>
    <li>Bila hanya diminta barisan lurus (bukan melingkar), cukup cari jalur Hamilton.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf pertemanan adalah graf tak berarah di mana dua simpul dihubungkan sisi jika keduanya saling mengenal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>n &gt;= 3 tamu, masing-masing mengenal &gt;= n/2 tamu lain =&gt; susunan meja bundar pasti mungkin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ada 8 tamu undangan; setiap tamu mengenal sedikitnya 4 tamu lain. Karena delta &gt;= 4 = 8/2, Teorema Dirac langsung menjamin adanya susunan meja bundar sehingga seluruh tetangga saling mengenal. Latihan: Jika ada 6 tamu dan satu tamu tidak mengenal siapa pun, apakah meja bundar mungkin? Kunci: Tidak (simpul terisolasi, derajat 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk relasi pertemanan simetris (tak berarah).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi intuitif favorit bagi Teorema Dirac (Bab 4.A) dan Ore (Bab 4.B). Sumber: West (2001), §7.2; Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung dirinya sendiri ke dalam derajat sehingga salah menyimpulkan delta &gt;= n/2.</p>
  </details>

  <details>
  <summary><h3>E. Kunjungan dua kelompok bergantian (rekrutmen / wawancara)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal cerita rotasi bergantian antara dua kategori berbeda menggunakan graf bipartit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan aturan 'tidak boleh dua simpul dari kategori sama berurutan' sebagai pencarian siklus atau jalur Hamilton bipartit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok A (misal dosen/penguji) dan kelompok B (misal mahasiswa/peserta).</li>
    <li>Syarat tak boleh dua A berurutan atau dua B berurutan membuat graf wajib bipartit.</li>
    <li>Urutan melingkar menuntut |A| = |B|; urutan garis lurus menuntut ||A| - |B|| &lt;= 1.</li>
    <li>Tambahkan kendala kecocokan topik bila tidak semua pasangan (a, b) boleh bertemu.</li>
    <li>Gunakan syarat cukup bipartit Bab 8.C bila graf cukup padat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rotasi selang-seling adalah siklus atau jalur Hamilton di dalam graf bipartit kompatibilitas G = (A union B, E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rotasi tertutup =&gt; |A| = |B| &gt;= 2. Rotasi terbuka =&gt; ||A| - |B|| &lt;= 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ada 4 juri pria dan 4 juri wanita; bila panitia ingin menyusun tempat duduk melingkar selang-seling pria-wanita sesuai daftar saling kenal, syarat minimal tiap juri mengenal &gt; 4/2 = 2 (yakni &gt;= 3) juri lawan jenis menjamin solusi ada (Bab 8.C). Latihan: Jika terdapat 5 peserta dan 3 penguji, bisakah semua dijadwalkan dalam satu urutan wawancara bergantian? Kunci: Tidak, karena |5 - 3| = 2 &gt; 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya penentuan urutan; masalah penempatan pasangan paralel (matching) berada di Buku 30.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 8.A dan Bab 8.C. Sumber: West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai syarat Dirac biasa (deg &gt;= 4) pada 4 pria + 4 wanita padahal versi bipartit hanya butuh deg &gt;= 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir banyak siklus</h2></summary>
<p><strong>Catatan:</strong> Membahas cara menghitung tepat atau menaksir batas atas dan bawah banyaknya siklus Hamilton berbeda pada graf lengkap, bipartit, roda, kubus, dan graf padat.</p>

  <details>
  <summary><h3>A. Skala pertumbuhan faktorial (n - 1)!/2 pada K_n</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan betapa cepatnya jumlah siklus Hamilton meledak seiring bertambahnya n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio lonjakan H(K_{n+1}) / H(K_n) = n dan menjelaskan mengapa pencarian penuh segera tak layak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel eksak: n=3 -&gt; 1; n=4 -&gt; 3; n=5 -&gt; 12; n=6 -&gt; 60; n=7 -&gt; 360; n=8 -&gt; 2.520; n=10 -&gt; 181.440.</li>
    <li>Rasio dari n ke n + 1 selalu tepat dikalikan n (sebab H(K_{n+1}) = n * H(K_n)).</li>
    <li>Perbandingan terhadap 2^n: untuk n &gt;= 6, faktorial melampaui eksponensial 2^n.</li>
    <li>Implikasi praktis terhadap waktu komputer untuk TSP brute-force.</li>
    <li>Penggunaan batas atas universal H(G) &lt;= (n - 1)!/2 untuk sebarang graf sederhana G.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap graf sederhana G berorde n merupakan subgraf merentang dari K_n, banyaknya siklus Hamilton di G tidak pernah melampaui (n - 1)!/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>0 &lt;= H(G) &lt;= (n - 1)!/2 untuk seluruh graf sederhana G berorde n &gt;= 3. Rasio: H(K_{n+1}) / H(K_n) = n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari n = 8 (2.520 siklus) ke n = 9, jumlah siklus dikalikan 8 menjadi 20.160 siklus. Latihan: Jika K_{10} memiliki 181.440 siklus Hamilton, berapa siklus yang dimiliki K_{11}? Kunci: 10 * 181.440 = 1.814.400 siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk perhitungan siklus tak berarah; tidak membahas rumus Stirling mendalam selain gambaran orde.</p>
  <h4>Keterkaitan</h4>
  <p>Pengembangan kuantitatif langsung dari Bab 7.B dan Bab 10.B. Sumber: Rosen (2019), §10.5-10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dari K_n ke K_{n+1} jumlah siklus bertambah dua kali lipat alih-alih dikalikan n.</p>
  </details>

  <details>
  <summary><h3>B. Batas atas berdasarkan derajat setiap simpul</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas sederhana menggunakan pilihan dua sisi keluar pada simpul awal dan paling banyak d_i - 1 pilihan keluar pada setiap simpul berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir batas atas jumlah siklus Hamilton pada graf tak lengkap menggunakan hasil kali derajat simpul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari simpul awal v_1, pilih pasangan 2 sisi pertama dalam C(deg(v_1), 2) cara (otomatis menghilangkan rotasi &amp; pembalikan).</li>
    <li>Di setiap simpul berikutnya v_i (i = 2..n-1), karena 1 sisi sudah dipakai untuk masuk, paling banyak tersisa deg(v_i) - 1 pilihan keluar.</li>
    <li>Akibatnya, H(G) &lt;= C(d_1, 2) * prod_{i=2}^{n-1} (d_i - 1).</li>
    <li>Untuk graf d-reguler: H(G) &lt;= (d(d-1)/2) * (d-1)^{n-2}.</li>
    <li>Jauh lebih ketat dibanding (n-1)!/2 bila graf jarang (misal graf 3-reguler!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas derajat lokal menaksir banyaknya siklus Hamilton dengan mengalikan banyaknya pilihan sisi keluar tersisa di tiap simpul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>H(G) &lt;= C(d_1, 2) * prod_{i=2}^{n-1} (d_i - 1). Khusus d-reguler: H(G) &lt;= d * (d - 1)^{n-1} / 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf kubus Q_3 (n = 8, 3-reguler): batas lengkap (7)!/2 = 2.520; batas derajat lokal memberi 3 * 2^7 / 2 = 192 siklus (jauh lebih realistis dari 2.520, meski nilai sebenarnya hanya 6 siklus!). Latihan: Hitung batas derajat lokal untuk graf K_4 (n=4, 3-reguler). Kunci: 3 * 2^3 / 2 = 12 (batas lengkap memberi 3, jadi gunakan nilai minimum keduanya).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberi batas atas kasar; tidak menjamin H(G) &gt; 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung dengan analisis pencarian runut balik Bab 6.C. Sumber: West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan seluruh d_i (bukan d_i - 1) padahal 1 sisi sudah dipakai untuk masuk ke simpul tersebut.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung siklus tepat pada graf terstruktur (W_n, prisma, K_n - e)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus eksak untuk variasi kecil dari graf lengkap dan graf roda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung H(K_n - e), H(W_n), dan H(C_n) secara eksak memakai pengurangan sisi terlarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>H(C_n) = 1 untuk seluruh n &gt;= 3.</li>
    <li>H(W_n) = n untuk seluruh n &gt;= 3 (pusat wajib memakai dua jari bersebelahan).</li>
    <li>H(K_n - e) = H(K_n) - (siklus di K_n yang memuat e) = (n-1)!/2 - (n-2)! = (n-3)(n-2)!/2.</li>
    <li>Cek cepat K_4 - e (graf wajik/diamond, n=4): (1)(2)/2 = 1 siklus (benar!).</li>
    <li>Cek cepat K_5 - e (n=5): (2)(6)/2 = 6 siklus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip pengurangan menghitung H(G - e) dengan mengurangkan jumlah siklus yang wajib melewati e dari total H(G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>H(K_n - e) = (n - 1)!/2 - (n - 2)! = (n - 3)*(n - 2)!/2 untuk n &gt;= 4. H(W_n) = n untuk n &gt;= 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_6 - e (menghapus 1 sisi dari K_6): H(K_6) = 60, yang memuat e ada 4! = 24, jadi tersisa 60 - 24 = 36 siklus. Cek rumus: (6-3)*4!/2 = 3*24/2 = 36. Latihan: Hitung jumlah siklus Hamilton berbeda pada graf K_7 yang dihapus satu sisi e. Kunci: (7-3)*5!/2 = 4*120/2 = 240 siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penghapusan 1 sisi pada K_n dan keluarga roda W_n.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 7.E dan Bab 11.A. Sumber: Rosen (2019), §6.3 &amp; §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menghapus satu sisi dari K_n selalu membuang setengah siklusnya (itu hanya benar saat n = 5).</p>
  </details>

  <details>
  <summary><h3>D. Dampak penghapusan dua sisi pada K_n (berdekatan vs lepas)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan penggunaan prinsip inklusi-eksklusi untuk menghitung H(K_n - {e_1, e_2}) tergantung apakah kedua sisi berbagi simpul atau tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung banyak siklus di K_n yang tidak melewati dua sisi terlarang memakai inklusi-eksklusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan |tak memuat e_1, e_2| = H(K_n) - |muat e_1| - |muat e_2| + |muat keduanya|.</li>
    <li>Kasus 1 (berdekatan, misal {1,2} dan {2,3}): jalur tetap 3 simpul =&gt; |muat keduanya| = (n - 3)!.</li>
    <li>Kasus 2 (lepas, misal {1,2} dan {3,4}): dua segmen arah bebas =&gt; |muat keduanya| = 2*(n - 3)!.</li>
    <li>Uji kecil K_4: hapus dua sisi lepas = C_4 =&gt; 3 - 2 - 2 + 2 = 1 siklus (cocok!).</li>
    <li>Uji kecil K_4: hapus dua sisi berdekatan = ada simpul derajat 1 =&gt; 3 - 2 - 2 + 1 = 0 siklus (cocok!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip inklusi-eksklusi pada penghitungan siklus Hamilton mengoreksi penghitungan ganda siklus yang memuat kedua sisi terlarang sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berdekatan: (n-1)!/2 - 2(n-2)! + (n-3)!. Lepas: (n-1)!/2 - 2(n-2)! + 2(n-3)! (untuk n &gt;= 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada K_5 (12 siklus), hapus dua sisi lepas {1,2} dan {3,4}: 12 - 2(6) + 2(2) = 4 siklus. Jika dua sisi berdekatan {1,2} dan {2,3} dihapus: 12 - 2(6) + 2 = 2 siklus. Latihan: Mengapa K_4 yang dihapus dua sisi berdekatan menghasilkan tepat 0 siklus? Kunci: Karena satu simpul kehilangan 2 dari 3 sisinya sehingga derajatnya turun menjadi 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penghapusan dua sisi pada K_n.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7.E dan Bab 16.C dengan prinsip inklusi-eksklusi. Sumber: Rosen (2019), §8.5 &amp; §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan suku irisan |muat e_1 dan e_2| untuk sisi lepas dan berdekatan (sisi lepas punya faktor pengali 2 karena orientasi segmen kedua dapat dibalik).</p>
  </details>

  <details>
  <summary><h3>E. Estimasi taksiran banyak siklus pada graf acak atau padat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan nilai ekspektasi sederhana pada graf K_n yang tiap sisinya bertahan dengan peluang p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perkiraan kasar (nilai harap) jumlah siklus Hamilton bila setiap sisi ada secara independen dengan peluang p.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu siklus tertentu panjang n bertahan dengan peluang p^n.</li>
    <li>Dengan linearitas ekspektasi, E[H] = [(n - 1)!/2] * p^n.</li>
    <li>Contoh: pada n = 10 dan p = 0,5, E[H] = 181.440 / 1024 ≈ 177 siklus.</li>
    <li>Nilai harap &gt; 1 menjadi indikasi kuat (meski bukan bukti mutlak) bahwa siklus mungkin ada.</li>
    <li>Menghubungkan kepadatan graf dengan kelimpahan siklus Hamilton.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model graf acak G(n, p), setiap pasangan simpul dihubungkan sisi secara bebas dengan peluang p, sehingga nilai harap banyak siklus Hamilton adalah E[H] = ((n-1)!/2)*p^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E[H(G(n, p))] = [(n - 1)! / 2] * p^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 6 dengan p = 0,5: E[H] = 60 * (1/64) = 0,9375 (rata-rata kurang dari 1 siklus per graf acak). Untuk n = 8 dengan p = 0,5: E[H] = 2.520 / 256 ≈ 9,84 siklus. Latihan: Hitung nilai harap banyak siklus Hamilton pada G(5, 0,5). Kunci: 12 * (1/32) = 0,375 siklus.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pengenalan intuisi nilai harap; metode probabilistik lanjut (second moment) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebelum integrasi penuh di Bab 17. Sumber: Lehman, Leighton, &amp; Meyer (2015), Ch. 18; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap E[H] &gt;= 1 menjamin setiap graf dengan kepadatan tersebut pasti Hamiltonian (nilai harap adalah rata-rata, bukan nilai minimum).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan Hamilton</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan seluruh metode buku ini: klasifikasi, syarat perlu, syarat cukup, pemangkasan sisi wajib, perbandingan Euler, serta penaksiran jumlah siklus pada masalah campuran.</p>

  <details>
  <summary><h3>A. Menggabungkan syarat perlu, cukup, dan runut balik dalam satu kasus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana seorang analis menyelesaikan soal graf campuran dari nol secara bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan evaluasi graf utuh: uji perlu, uji cukup, konstruksi/penolakan, dan verifikasi akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat n, m, barisan derajat, serta sifat bipartit/planar dasar.</li>
    <li>Periksa apakah ada titik potong atau pelanggaran c(G - S) &lt;= |S|.</li>
    <li>Periksa apakah lolos Dirac, Ore, batas m, atau versi bipartit.</li>
    <li>Jika belum tuntas, lakukan pelabelan sisi wajib dan runut balik.</li>
    <li>Lampirkan verifikasi 4-cek (bila ada) atau bukti kontradiksi (bila tidak ada).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi terpadu adalah alur kerja dokumentatif yang menyatukan seluruh kriteria buku ini untuk menjamin putusan bebas celah logika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format laporan: [Statistik n,m,d] -&gt; [Uji Perlu] -&gt; [Uji Cukup] -&gt; [Konstruksi / Kontradiksi] -&gt; [Verifikasi].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada graf K_{3,3} ditambah satu sisi di dalam A (sehingga tidak lagi bipartit, n=6, m=10, derajat (4,4,3,3,3,3)): uji perlu lolos; Dirac delta=3 &gt;= 6/2=3 lolos! Jadi langsung Hamiltonian tanpa perlu pohon pencarian. Latihan: Terapkan format laporan pada graf C_6 ditambah satu tali busur panjang 2. Kunci: n=6, m=7, delta=2 (gagal Dirac/Ore); namun C_6 adalah subgraf merentang sehingga langsung terbukti Hamiltonian lewat sifat monoton Bab 2.D.</p>
  <h4>Batas Cakupan</h4>
  <p>Mencakup graf sederhana tak berarah ukuran kecil hingga menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 2, 4, 5, 6, dan 11. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke pohon percobaan padahal graf memiliki subgraf merentang C_n yang langsung terlihat.</p>
  </details>

  <details>
  <summary><h3>B. Membongkar graf dengan jembatan: dekomposisi jalur antar blok</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mencari jalur Hamilton (ketika siklus mustahil) pada graf yang tersusun dari beberapa blok terhubung jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah graf berjembatan menjadi blok-blok kecil, menolak siklus Hamilton seketika, dan menguji keberadaan jalur Hamilton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jembatan langsung mematikan siklus Hamilton.</li>
    <li>Untuk jalur Hamilton, graf tidak boleh punya cabang seperti huruf Y (3 blok ujung menempel di satu blok tengah).</li>
    <li>Setiap blok ujung harus memiliki jalur Hamilton yang berakhir di ujung jembatan.</li>
    <li>Blok tengah harus memiliki jalur Hamilton yang dimulai di jembatan masuk dan berakhir di jembatan keluar.</li>
    <li>Contoh aplikasi: dua kota K_4 yang terhubung tepat satu jembatan jalan tol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur rantai blok adalah graf di mana penghapusan satu atau lebih jembatan membagi graf menjadi beberapa komponen (blok) yang tersambung berurutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalur Hamilton ada &lt;=&gt; blok membentuk rantai linear (tanpa percabangan &gt;= 3) dan tiap blok punya jalur Hamilton antar titik lekatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua buah K_4 (A={1,2,3,4} dan B={5,6,7,8}) dihubungkan satu jembatan {4,5}. Siklus Hamilton tidak ada. Jalur Hamilton ada: 1-2-3-4-5-6-7-8. Latihan: Jika ada tiga buah segitiga yang masing-masing terhubung ke satu simpul pusat v dengan jembatan, apakah ada jalur Hamilton? Kunci: Tidak, karena menghapus v memisahkan menjadi 3 komponen (c = 3 &gt; |S| + 1 = 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk rantai blok sederhana; teori dekomposisi blok-titik potong umum dipelajari di teori graf lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Pengembangan langsung dari Bab 1.D dan Bab 5.A. Sumber: West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira graf yang gagal memiliki siklus Hamilton akibat jembatan otomatis juga tidak memiliki jalur Hamilton.</p>
  </details>

  <details>
  <summary><h3>C. Menggabungkan pencarian jalur Hamilton dan dekomposisi dua warna</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah hibrida papan catur atau graf bipartit yang memiliki satu sisi pintas diagonal (hampir bipartit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan efek satu sisi pintas (merusak bipartit) untuk menentukan apakah siklus Hamilton kini menjadi mungkin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada graf bipartit ganjil (misal |A|=5, |B|=4), siklus Hamilton mustahil.</li>
    <li>Menambahkan tepat SATU sisi di antara dua simpul A (A-A) memungkinkan rute 'membuang satu langkah warna sama'.</li>
    <li>Sisi A-A tersebut WAJIB masuk ke dalam setiap siklus Hamilton yang mungkin ada!</li>
    <li>Jika ada 2 sisi B-B padahal |A|=|B|+1, cek ulang dengan menghitung selisih warna.</li>
    <li>Trik yang sangat tajam pada masalah kisi dan papan catur yang dimodifikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisi pelanggar bipartit (defect edge) adalah sisi yang menghubungkan dua simpul dari bagian warna yang sama pada pewarnaan hitam-putih hampir-bipartit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika |H| = |P| + 1 dan hanya ada tepat satu sisi (H-H) di papan, maka sisi (H-H) tersebut wajib digunakan pada setiap siklus Hamilton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada papan kisi 3 x 3 (5 hitam, 4 putih), siklus Hamilton tidak ada. Bila ditambahkan satu jalan pintas diagonal antara dua kotak hitam (1,1) dan (2,2), sisi itu wajib dipakai: (1,1)-(2,2)-(2,1)-(3,1)-(3,2)-(3,3)-(2,3)-(1,3)-(1,2)-(1,1) — siklus Hamilton langsung muncul! Latihan: Jika jalan pintas diagonal ditambahkan antara dua kotak PUTIH pada kisi 3 x 3, apakah siklus Hamilton menjadi mungkin? Kunci: Tidak; kita justru membutuhkan sisi yang menghubungkan dua kotak warna mayoritas (hitam).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk papan dengan satu sisi tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan kreatif Bab 5.B dan Bab 9.E. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan satu sisi antara dua kotak putih untuk menyeimbangkan papan yang kelebihan kotak hitam.</p>
  </details>

  <details>
  <summary><h3>D. Transisi antar topik: dari Hamilton ke Buku 22 dan Buku 23</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana siklus Hamilton membantu menganalisis masalah graf planar (Buku 22) dan pewarnaan graf (Buku 23).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami hubungan konseptual siklus Hamilton terhadap formula Euler planaritas dan pewarnaan simpul (Teorema Grinberg sekilas).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada graf planar Hamiltonian, siklus Hamilton membagi muka menjadi muka dalam dan muka luar.</li>
    <li>Dalam siklus Hamilton, simpul berurutan selalu mendapat warna berbeda (pewarnaan minimal &gt;= 2; &gt;= 3 bila n ganjil).</li>
    <li>Kaitan dengan graf Platonik (semuanya planar sekaligus Hamiltonian).</li>
    <li>Batas cakupan tegas: V - E + F = 2 dan Kuratowski dibahas di Buku 22; nomor kromatik dan Welsh-Powell di Buku 23.</li>
    <li>Batas cakupan tegas: pohon rentang dan penelusuran DFS/BFS di Buku 24–25 dan 28.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jembatan lintas buku memetakan bagaimana sifat siklus Hamilton berinteraksi dengan topik graf planar dan pewarnaan tanpa melampaui batas cakupan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fakta penghubung: jika G Hamiltonian dengan n ganjil, maka G memuat siklus ganjil C_n sehingga bilangan kromatik chi(G) &gt;= 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena C_5 Hamiltonian berorde ganjil, ia pasti membutuhkan sedikitnya 3 warna simpul (tidak bipartit). Latihan: Sebutkan nomor buku yang membahas teorema Kuratowski dan nomor kromatik Welsh-Powell. Kunci: Kuratowski di Buku 22; pewarnaan graf dan Welsh-Powell di Buku 23.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya gambaran penghubung konseptual; tidak menurunkan rumus planaritas maupun algoritma pewarnaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 21 menuju Buku 22, 23, 24–25, dan 28. Sumber: Diestel (2017), Ch. 4 &amp; Ch. 10; West (2001), §7.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membahas tuntas pembuktian formula Euler V - E + F = 2 di dalam bab Hamilton.</p>
  </details>

  <details>
  <summary><h3>E. Lembar kerja evaluasi mandiri untuk graf tak dikenal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan format audit satu halaman agar seluruh langkah penyelesaian kasus Hamilton rapi dan mudah diperiksa ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan analisis graf sembarang dalam lima bagian standar: profil, syarat perlu, syarat cukup, konstruksi/bukti tolak, dan verifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1: gambar ulang graf, daftar V, E, n, m, dan barisan derajat.</li>
    <li>Bagian 2: cek keterhubungan, delta &gt;= 2, titik potong, c(G-S), dan bipartit.</li>
    <li>Bagian 3: cek Dirac, Ore, batas m, atau versi bipartit.</li>
    <li>Bagian 4: catat sisi wajib/runut balik hingga ditemukan solusi atau kontradiksi.</li>
    <li>Bagian 5: tulis verifikasi 4-cek dan hitung taksiran banyak siklus (bila relevan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lembar kerja mandiri adalah templat dokumentasi baku untuk mencegah kesalahan proses saat menghadapi graf baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Format: [Profil n,m,d] -&gt; [Syarat Perlu] -&gt; [Syarat Cukup] -&gt; [Konstruksi/Tolak] -&gt; [Verifikasi].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Terapkan pada K_5 - e (n=5, m=9): Bagian 1 (derajat 4,4,4,3,3); Bagian 2 (lolos); Bagian 3 (delta=3 &gt;= 2,5 =&gt; lolos Dirac!); Bagian 4 (misal 1-2-3-4-5-1); Bagian 5 (valid, H(K_5-e) = 6 siklus). Latihan: Terapkan format pada P_4. Kunci: Bagian 1 (n=4, m=3, deg 1,2,2,1); Bagian 2 (delta = 1 &lt; 2 =&gt; siklus langsung ditolak; jalur 1-2-3-4 valid).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat bantu kerja manual untuk seluruh materi Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung menuju kajian kasus utuh di Bab 18. Sumber: Rosen (2019), §10.5; Epp (2020), §10.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menulis urutan simpul jawaban akhir tanpa mencatat profil n, m, dan verifikasi penutupan siklus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus rute antar kecamatan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup enam subbab yang menerapkan seluruh perangkat Buku 21 pada perencanaan rute kunjungan keliling melintasi 6 kecamatan (dari pemodelan graf, uji kelayakan, enumerasi/heuristik jarak, hingga dampak penutupan jalan).</p>

  <details>
  <summary><h3>A. Pemodelan jaringan jalan 6 kecamatan sebagai graf berbobot</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan 6 kecamatan (K1 hingga K6) sebagai simpul dan jarak jalan raya langsung (dalam km) sebagai bobot sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi peta jalan antar kecamatan dan tabel jarak langsung menjadi graf sederhana berbobot yang siap dianalisis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul: 6 kecamatan (K1 = Pusat Kabupaten, K2..K6 = kecamatan sekitar).</li>
    <li>Sisi: hanya ada bila tersedia jalan raya langsung antar dua kecamatan.</li>
    <li>Bobot w(u, v): jarak tempuh dalam kilometer (simetris).</li>
    <li>Sifat masalah: tim kesehatan/kurir harus mengunjungi seluruh 6 kecamatan tepat sekali lalu pulang ke K1 -&gt; siklus Hamilton.</li>
    <li>Catatan batas: rute tidak mewajibkan melewati seluruh ruas jalan desa (jadi bukan Euler).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf jaringan kecamatan G = (V, E, w) memiliki |V| = 6 simpul dan himpunan sisi E berisi jalur jalan raya langsung yang dapat dilalui kendaraan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh jaringan 6 simpul (10 sisi, 15 kemungkinan pada K_6): K1-K2(5), K1-K3(8), K1-K4(6), K1-K6(7), K2-K3(4), K2-K5(9), K3-K4(5), K3-K5(6), K4-K6(4), K5-K6(5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Derajat tiap simpul pada graf contoh di atas: K1=4, K2=3, K3=4, K4=3, K5=3, K6=3 (total derajat = 20 = 2*10 sisi, konsisten!). Latihan: Mengapa model ini termasuk masalah siklus Hamilton dan bukan sirkuit Euler? Kunci: Karena tim hanya wajib mengunjungi setiap kecamatan tepat sekali lalu kembali ke K1, bukan menyusuri seluruh 10 ruas jalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan bobot jarak tetap; tidak memasukkan kemacetan waktu nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3.E dan Bab 10.A. Sumber: Rosen (2019), §10.5-10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan dua kecamatan yang tidak punya jalan langsung sebagai sisi berbobot 0.</p>
  </details>

  <details>
  <summary><h3>B. Uji kelayakan rute memakai syarat perlu dan Teorema Dirac/Ore</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah jaringan 6 kecamatan pasti memiliki rute keliling sebelum menghitung jaraknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji derajat minimum dan pasangan tak bertetangga pada jaringan kecamatan untuk memastikan keberadaan siklus Hamilton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek syarat perlu: terhubung, delta = 3 &gt;= 2, tanpa jembatan atau titik potong.</li>
    <li>Cek Dirac: n = 6, nilai n/2 = 3. Karena seluruh derajat &gt;= 3 (K1=4, K2=3, K3=4, K4=3, K5=3, K6=3), Dirac langsung TERPENUHI!</li>
    <li>Simpulan instan: pasti terdapat sedikitnya satu rute keliling tertutup yang mengunjungi semua 6 kecamatan tepat sekali.</li>
    <li>Cek pula Ore: karena Dirac terpenuhi, semua pasangan tak bertetangga (seperti K1-K5: 4+3=7 &gt;= 6) otomatis lolos.</li>
    <li>Efisiensi: tak perlu menebak apakah graf buntu sebelum mulai mencari rute terpendek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kelayakan rute memastikan himpunan kandidat siklus Hamilton tidak kosong sebelum proses optimasi jarak dimulai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>n = 6, delta(G) = 3 &gt;= 6/2 = 3 =&gt; Dirac terpenuhi =&gt; graf dijamin Hamiltonian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Periksa pasangan tak bertetangga {K2, K4} (deg 3 dan 3 =&gt; jumlah 6 &gt;= 6) dan {K2, K6} (3+3 = 6 &gt;= 6). Seluruhnya memenuhi Ore pula. Latihan: Bila satu ruas jalan K2-K5 ditutup sehingga deg(K2) dan deg(K5) turun ke 2, apakah Teorema Dirac masih terpenuhi? Kunci: Tidak (delta = 2 &lt; 3), sehingga kelayakan harus dicek ulang memakai aturan sisi wajib.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memastikan keberadaan rute, belum mencari rute terpendek.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 4.A dan Bab 4.B. Sumber: Rosen (2019), §10.5; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada 'karena ada 4 kecamatan berderajat 3 (ganjil), rute keliling mustahil' (mencampur aturan Euler!).</p>
  </details>

  <details>
  <summary><h3>C. Menyusun kandidat rute memakai heuristik tetangga terdekat</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan aturan nearest neighbor dari pusat kabupaten K1 untuk memperoleh rute awal secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeksekusi heuristik tetangga terdekat pada jaringan tak lengkap dan memeriksa apakah sisi penutup kembali ke K1 tersedia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mulai dari K1: tetangga terdekat adalah K2 (5 km).</li>
    <li>Dari K2: tetangga belum kunjung terdekat adalah K3 (4 km).</li>
    <li>Dari K3: tetangga belum kunjung terdekat adalah K4 (5 km).</li>
    <li>Dari K4: tetangga belum kunjung terdekat adalah K6 (4 km).</li>
    <li>Dari K6: satu-satunya tersisa adalah K5 (5 km), tetapi cek sisi penutup K5-K1: TIDAK ADA!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Heuristik tetangga terdekat pada graf tak lengkap dapat berakhir buntu di langkah terakhir bila simpul akhir tidak bertetangga dengan simpul awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rute gagal: K1-K2-K3-K4-K6-K5 (sisi penutup K5-K1 tidak ada). Harus mundur satu langkah (runut balik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mundur ke K3 lalu pilih K5 (6 km), lanjut ke K6 (5 km), lalu K4 (4 km), dan tutup lewat sisi K4-K1 (6 km). Diperoleh rute lengkap K1-K2-K3-K5-K6-K4-K1 dengan total jarak 5 + 4 + 6 + 5 + 4 + 6 = 30 km. Latihan: Cek ulang apakah semua 6 kecamatan dikunjungi tepat sekali pada rute K1-K2-K3-K5-K6-K4-K1. Kunci: Ya ({K1,K2,K3,K5,K6,K4} semua berbeda, 6 sisi valid, tertutup di K1).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberi satu rute layak cepat (belum tentu optimal).</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan gabungan Bab 6.C (runut balik) dan Bab 10.C (nearest neighbor). Sumber: Rosen (2019), §10.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis K5-K1 sebagai sisi penutup padahal jalan langsung antara K5 dan K1 tidak tersedia di graf.</p>
  </details>

  <details>
  <summary><h3>D. Mencari rute lebih pendek dengan sisi termurah dan perbaikan 2-opt</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil nearest neighbor (30 km) terhadap metode sisi termurah dan penukaran 2-opt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan heuristik sisi termurah (dengan cek derajat &lt;= 2 dan tanpa sub-siklus) lalu memeriksa kemungkinan perbaikan lokal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutkan seluruh 10 sisi: K2-K3(4), K4-K6(4), K1-K2(5), K3-K4(5), K5-K6(5), K1-K4(6), K3-K5(6), K1-K6(7), K1-K3(8), K2-K5(9).</li>
    <li>Ambil K2-K3(4), K4-K6(4), K1-K2(5), dan K3-K4(5) membentuk lintasan K1-K2-K3-K4-K6.</li>
    <li>Jika dilanjutkan dengan K5-K6(5), kedua ujung K1 dan K5 tidak bertetangga sehingga rute buntu.</li>
    <li>Sebagai pembanding, evaluasi rute alternatif valid K1-K2-K5-K3-K4-K6-K1 memberi 5+9+6+5+4+7 = 36 km.</li>
    <li>Dengan demikian rute R1 = K1-K2-K3-K5-K6-K4-K1 (30 km) tetap lebih pendek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan lintas heuristik menguji beberapa metode konstruksi agar tidak terjebak pada satu rute buruk atau jalan buntu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan total bobot: R1 (K1-K2-K3-K5-K6-K4-K1) = 30 km; R2 (K1-K2-K5-K3-K4-K6-K1) = 5+9+6+5+4+7 = 36 km.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji 2-opt pada R1 = K1-K2-K3-K5-K6-K4-K1: pasangan sisi {K1,K2}(5) dan {K3,K5}(6) tidak dapat ditukar karena sisi {K1,K5} tidak tersedia di graf. Latihan: Hitung total jarak rute valid K1-K3(8)-K2(4)-K5(9)-K6(5)-K4(4)-K1(6). Kunci: 8 + 4 + 9 + 5 + 4 + 6 = 36 km (lebih panjang dari R1 yang 30 km).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan optimalitas mutlak tanpa enumerasi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 10.D dan Bab 10.E. Sumber: Rosen (2019), §10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima rute K1-K2-K3-K4-K6-K5 dari metode sisi termurah tanpa memeriksa bahwa ujung K5 dan K1 tidak tersambung.</p>
  </details>

  <details>
  <summary><h3>E. Dampak penutupan satu ruas jalan (analisis sisi wajib dan ketahanan)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis apakah rute keliling tetap ada bila satu ruas jalan penting (misalnya K2-K5 atau K1-K6) ditutup karena perbaikan jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ulang keberadaan siklus Hamilton setelah penghapusan sisi memakai aturan sisi wajib simpul berderajat 2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Misalkan ruas jalan K2-K5 ditutup: derajat K2 dan K5 sama-sama turun dari 3 menjadi 2.</li>
    <li>Aturan sisi wajib langsung bekerja: di K2, sisi K1-K2 dan K2-K3 WAJIB masuk rute!</li>
    <li>Di K5, sisi K3-K5 dan K5-K6 WAJIB masuk rute!</li>
    <li>Karena K3 sudah menerima 2 sisi wajib (K2-K3 dan K3-K5), sisa sisi K3-K4 dan K3-K1 otomatis terbuang.</li>
    <li>Akibatnya K4 turun menjadi derajat 2 -&gt; K1-K4 dan K4-K6 wajib! Terbentuk tepat SATU siklus tunggal: K1-K2-K3-K5-K6-K4-K1 (30 km!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis ketahanan rute mengevaluasi apakah penghapusan satu sisi merusak sifat Hamiltonian atau justru memaksa keunikan satu siklus tersisa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup {K2, K5} =&gt; 6 sisi wajib langsung mengunci satu siklus tunggal K1-K2-K3-K5-K6-K4-K1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ruas K1-K4 ditutup, maka K4 hanya tersisa bertetangga dengan K3 dan K6 (deg = 2), sehingga K3-K4 dan K4-K6 wajib dipakai. Rute valid tetap tersedia, yaitu K1-K2-K5-K3-K4-K6-K1 (36 km). Latihan: Mengapa penutupan ruas K2-K5 tidak menaikkan jarak rute terbaik (tetap 30 km)? Kunci: Karena rute terbaik R1 sebelumnya memang tidak melewati ruas K2-K5 yang sepanjang 9 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk analisis penghapusan satu ruas jalan tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2.C, Bab 6.D, dan Bab 7.D. Sumber: Rosen (2019), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gagalnya Teorema Dirac setelah satu jalan ditutup berarti tidak ada lagi rute keliling yang dapat dipakai.</p>
  </details>

  <details>
  <summary><h3>F. Evaluasi akhir kajian kasus dan ringkasan batas cakupan Buku 21</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sintesis perbandingan rute (sebelum/sesudah penutupan jalan), verifikasi lengkap, serta peta menuju Buku 22 dan Buku 23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan beberapa kandidat siklus Hamilton secara menyeluruh dan menyajikan rekomendasi rute yang terverifikasi penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekap seluruh rute valid ditemukan beserta total jarak dan status ketahanan.</li>
    <li>Rute terbaik R1 = K1-K2-K3-K5-K6-K4-K1 (30 km) lolos uji bila K2-K5 ditutup, tetapi harus dialihkan bila K4-K6 atau K1-K4 ditutup.</li>
    <li>Uji 4-cek terakhir untuk R1: 6 simpul unik, seluruh sisi ada di graf, sisi penutup K4-K1 ada, panjang daftar 7.</li>
    <li>Taksiran batas atas jumlah siklus: (6-1)!/2 = 60 (batas lengkap); batas derajat lokal memberi jauh lebih kecil.</li>
    <li>Arah belajar selanjutnya: graf planar &amp; formula Euler di Buku 22, pewarnaan simpul &amp; nomor kromatik di Buku 23.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi akhir kajian kasus merangkum validitas, jarak tempuh, dan ketahanan topologi dari seluruh solusi rute Hamilton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit rekomendasi: (1) validitas siklus; (2) total jarak km; (3) sensitivitas terhadap penutupan satu sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika biaya bahan bakar adalah Rp2.000/km, rute R1 (30 km) memakan Rp60.000 per perjalanan, menghemat Rp12.000 dibanding rute 36 km. Latihan: Jika K1-K2 dan K4-K6 sama-sama tersedia, sebutkan tiga simpul mana yang harus Anda cek terlebih dahulu bila suatu saat K5 mendapat penutupan jalan. Kunci: Cek apakah K5 masih memiliki &gt;= 2 jalan tersisa dan apakah tetangga K5 tidak terputus dari sisa jaringan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh cakupan Buku 21; topik graf planar menjadi milik Buku 22, pewarnaan graf menjadi milik Buku 23, pohon menjadi milik Buku 24–25, dan penelusuran jalur umum menjadi milik Buku 28.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis seluruh Bab 1 hingga Bab 17. Sumber: Rosen (2019), §10.5-10.6; West (2001), §7.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan rekomendasi rute akhir tanpa mencantumkan alternatif darurat ketika satu ruas jalan ditutup.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Diestel, R. (2017). <em>Graph Theory</em>, ed. 5. Springer. ISBN 978-3-662-53621-6. https://daiwz.net/course/disc_math/2023/Diestel_Graph_Theory.pdf</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em>, ed. 5. Cengage Learning. ISBN 978-0-357-11408-7.</li>
  <li>Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015). <em>Mathematics for Computer Science</em>. MIT OpenCourseWare (CC BY-NC-SA 3.0). https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em>, ed. 8. McGraw-Hill Education. ISBN 978-1-259-67651-2. https://cis.temple.edu/~latecki/Courses/CIS2166-Fall25/RosenDiscreteMath8Ed.pdf</li>
  <li>West, D. B. (2001). <em>Introduction to Graph Theory</em>, ed. 2. Prentice Hall. ISBN 978-0-13-014400-3.</li>
</ul>
