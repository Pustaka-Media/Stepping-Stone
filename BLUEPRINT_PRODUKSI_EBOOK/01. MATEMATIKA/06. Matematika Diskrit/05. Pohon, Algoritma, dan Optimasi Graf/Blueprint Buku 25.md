<h1>Pohon Perentang dan Penelusuran Pohon</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> pohon perentang (<em>spanning trees</em>), metode penghapusan siklus dan penambahan sisi bebas siklus, siklus dasar serta himpunan potong dasar beserta dualitasnya, rumus Cayley dan pengkodean Prüfer, penghitungan banyaknya pohon perentang melalui rekurensi hapus-kontraksi dan Teorema Matriks-Pohon Kirchhoff, pengakaran pohon, serta penelusuran pohon (praorder, <em>in-order</em>, dan pascaorder) berikut rekonstruksi pohon biner, pohon ekspresi, versi iteratif berbasis tumpukan, pemodelan jaringan pipa tak berbobot, dan kajian kasus struktur menu aplikasi. Sifat dasar pohon menjadi milik Buku 24; pemilihan pohon perentang minimum berbobot (Kruskal, Prim) menjadi milik Buku 26; serta penelusuran graf umum BFS dan DFS menjadi milik Buku 28.</p>

<ul>
  <li>Bab 1: Gagasan Pohon Perentang pada Graf Terhubung (5 subbab)</li>
  <li>Bab 2: Membentuk Pohon Perentang dengan Penghapusan Siklus (6 subbab)</li>
  <li>Bab 3: Eksistensi, Jumlah Sisi, dan Sifat Fundamental Pohon Perentang (5 subbab)</li>
  <li>Bab 4: Pohon Perentang dan Siklus Dasar (Fundamental Cycles) (6 subbab)</li>
  <li>Bab 5: Himpunan Potong Dasar (Fundamental Cutsets) dan Dualitasnya (5 subbab)</li>
  <li>Bab 6: Rumus Cayley dan Pengkodean Prüfer (5 subbab)</li>
  <li>Bab 7: Menghitung Banyak Pohon Perentang: Hapus-Kontraksi dan Kasus Dasar (6 subbab)</li>
  <li>Bab 8: Teorema Matriks-Pohon Kirchhoff (Matrix-Tree Theorem) (5 subbab)</li>
  <li>Bab 9: Pohon Perentang Berakar, Aras, dan Orientasi (6 subbab)</li>
  <li>Bab 10: Penelusuran Praorder (Preorder Traversal) (5 subbab)</li>
  <li>Bab 11: Penelusuran In-order (Inorder Traversal) (5 subbab)</li>
  <li>Bab 12: Penelusuran Pascaorder (Postorder Traversal) (5 subbab)</li>
  <li>Bab 13: Rekonstruksi Pohon Biner dari Pasangan Penelusuran (6 subbab)</li>
  <li>Bab 14: Penelusuran pada Pohon Ekspresi dan Notasi Aritmetika (5 subbab)</li>
  <li>Bab 15: Penelusuran Iteratif Berbasis Tumpukan dan Tabel Jejak (5 subbab)</li>
  <li>Bab 16: Kesalahan Umum dalam Pohon Perentang dan Penelusuran (5 subbab)</li>
  <li>Bab 17: Latihan Terstruktur Pohon Perentang, Prüfer, dan Penelusuran (6 subbab)</li>
  <li>Bab 18: Pemodelan Jaringan Pipa dan Perbandingan Jumlah Perentang (5 subbab)</li>
  <li>Bab 19: Kajian Kasus Struktur Menu Aplikasi dan Sintesis Buku 25 (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan Pohon Perentang pada Graf Terhubung</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membangun intuisi pohon perentang sebagai kerangka penghubung paling hemat pada suatu graf terhubung yang memuat seluruh simpul tanpa membentuk satu pun siklus, serta menegaskan batas cakupan terhadap Buku 24, Buku 26, dan Buku 28 (Rosen, 2019; West, 2001).</p>

  <details>
  <summary><h3>A. Motivasi Jaringan Minimal Tanpa Redundansi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah persoalan menjaga seluruh titik tetap terhubung dengan jumlah tautan sesedikit mungkin menjadi gagasan subgraf rentang bebas siklus. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Kebutuhan konektivitas penuh; bahaya siklus sebagai jalur ganda berlebih; contoh jaringan jalan dan kabel komunikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf terhubung sederhana $G=(V,E)$; subgraf rentang $T=(V,E_T)$ dengan $E_T\subseteq E$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi semua simpul yang wajib terhubung, buang tautan berlebih yang hanya membentuk putaran tertutup, dan hentikan saat setiap pemutusan sisi akan memecah jaringan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan empat gedung berbentuk persegi $C_4$ ($4$ sisi) tetap menghubungkan keempat gedung cukup dengan $3$ sisi setelah satu sisi dihapus. Latihan: berapa sisi berlebih pada $K_4$?</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas graf tak berbobot; pemilihan pohon perentang berbobot minimum menjadi milik Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan definisi pohon dasar dari Buku 24 ke konteks subgraf di dalam graf umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jaringan tanpa siklus berarti sebagian simpul boleh terpisah, padahal syarat terhubung wajib terpenuhi.</p>

  </details>

  <details>
  <summary><h3>B. Definisi Formal Pohon Perentang (Spanning Tree)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan tiga syarat mutlak sebuah pohon perentang $T$ dari graf $G$: memuat seluruh simpul, terhubung, dan asiklik. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Syarat $V(T)=V(G)$; sifat $E(T)\subseteq E(G)$; ketiadaan siklus sederhana; alasan graf tak terhubung tidak mempunyai pohon perentang tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$T\subseteq G$ pohon perentang $\iff V(T)=V(G)$, $T$ terhubung, dan $T$ bebas siklus (ekuivalen: $T$ pohon dan $V(T)=V(G)$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiga daftar centang berurutan: (1) hitung $|V(T)|=|V(G)|$, (2) verifikasi keterhubungan seluruh pasangan simpul, (3) pastikan $|E(T)|=|V(G)|-1$ dan tidak ada siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf $K_4-e$ ($4$ simpul, $5$ sisi), subgraf $P_4$ yang melewati keempat simpul merupakan pohon perentang sah. Latihan: beri satu contoh subgraf rentang yang bukan pohon perentang.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat umum pohon tanpa menempel pada graf induk telah dibahas pada Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur kebenaran bagi seluruh bab konstruksi dan penghitungan pohon perentang (Bab 2–8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima subgraf pohon kecil yang hanya mencakup $4$ dari $5$ simpul sebagai pohon perentang.</p>

  </details>

  <details>
  <summary><h3>C. Subgraf Rentang versus Hutan Perentang (Spanning Forest)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pohon perentang pada graf terhubung dari hutan perentang pada graf tak terhubung yang memiliki beberapa komponen. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Graf dengan $c$ komponen terhubung; hutan perentang sebagai gabungan pohon perentang tiap komponen; jumlah sisi $|V|-c$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $G$ mempunyai $c$ komponen terhubung, hutan perentang $F$ memenuhi $|E(F)|=|V(G)|-c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah graf ke masing-masing komponen terhubung $G_1,\dots,G_c$, bangun pohon perentang $T_i$ untuk tiap $G_i$, lalu gabungkan menjadi $F=\bigsqcup_{i=1}^c T_i$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf $7$ simpul dengan dua komponen ($K_4$ dan $C_3$) memiliki hutan perentang berisi $(4-1)+(3-1)=5$ sisi. Latihan: hitung sisi hutan perentang untuk graf $10$ simpul ber-3 komponen.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus utama buku tetap pohon perentang pada graf terhubung; hutan perentang hadir sebagai perluasan kasus tak terhubung.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani konsep komponen terhubung dari Buku 19 ke teori pohon perentang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan rumus $|E|=n-1$ untuk graf tak terhubung tanpa mengurangkan dengan banyak komponen $c$.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Pohon Perentang, Pohon Minimum, dan Penelusuran Graf</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas wilayah Buku 25 dengan tegas terhadap Buku 24 (sifat pohon), Buku 26 (pohon perentang minimum), dan Buku 28 (BFS/DFS graf umum). Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Pohon bebas tanpa bobot (Buku 25) vs bobot minimum Kruskal/Prim (Buku 26); penelusuran pohon berakar (Buku 25) vs BFS/DFS graf umum bersiklus (Buku 28).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta cakupan: $T$ rentang tak berbobot (Buku 25); $\min w(T)$ (Buku 26); jelajah graf umum (Buku 28).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah soal memberi bobot biaya sisi atau meminta traversal pohon berakar; bila menyangkut bobot minimum rujuk Buku 26, bila penjelajahan graf bersiklus rujuk Buku 28.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung banyaknya pohon perentang $K_4$ ($16$ buah) adalah topik Buku 25; mencari pohon rentang termurah di jaringan jalan berjarak adalah topik Buku 26.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga disiplin struktur kurikulum agar tidak tumpang tindih dengan buku tetangga.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan navigasi pembaca di seluruh rumpun 05. Pohon, Algoritma, dan Optimasi Graf.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan soal Kruskal atau Prim di dalam bab tak berbobot Buku 25.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Mengenali dan Memverifikasi Pohon Perentang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembaca membedakan pohon perentang sah dari subgraf yang gagal salah satu dari tiga syarat (rentang, terhubung, asiklik). Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga kartu uji visual/daftar sisi; identifikasi syarat pertama yang dilanggar; perbaikan minimal agar menjadi pohon perentang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar sisi $E_T\subseteq E$ disertai hitung $|V(T)|$ dan $|E(T)|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap kandidat subgraf, cek berurutan: apakah semua simpul termuat, apakah ada sisi asing di luar $E(G)$, apakah $|E_T|=|V|-1$, lalu cek ketiadaan siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf $C_5$ ($5$ simpul, $5$ sisi), subgraf $4$ sisi yang membentuk $C_4$ plus $1$ simpul terisolasi gagal karena memuat siklus dan tidak terhubung meski $|E_T|=4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh contoh memakai graf sederhana kecil berorde $4$ hingga $7$ simpul.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pengantar visual menuju metode sistematis penghapusan siklus di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa setelah melihat $|E_T|=|V|-1$ tanpa mengecek apakah subgraf tersebut terhubung.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Membentuk Pohon Perentang dengan Penghapusan Siklus</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan konstruksi pohon perentang secara langsung lewat metode pemutusan siklus satu per satu serta metode penambahan sisi bebas siklus, lengkap dengan pembuktian bahwa kedua arah berakhir pada pohon perentang sah (Rosen, 2019; West, 2001).</p>

  <details>
  <summary><h3>A. Algoritme Penghapusan Sisi Siklus (Cycle-Breaking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan prosedur membangun pohon perentang dengan mencari siklus sederhana dan menghapus satu sisi di dalamnya secara berulang hingga graf asiklik. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Invarian keterhubungan saat satu sisi siklus dihapus; syarat berhenti (tidak ada siklus tersisa); ketidakunikan hasil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $e$ terletak pada sebuah siklus sederhana di graf terhubung $H$, maka $H-e$ tetap terhubung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari $H\leftarrow G$. 2) Selama $H$ memuat siklus sederhana $C$, pilih satu sisi $e\in E(C)$ dan tetapkan $H\leftarrow H-e$. 3) Keluarkan $H$ saat siklus habis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf rumah ($5$ simpul, $6$ sisi), hapus satu sisi segitiga lalu satu sisi siklus $4$ yang tersisa; diperoleh $4$ sisi yang pasti membentuk pohon perentang.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penghapusan siklus manual tanpa menerapkan bobot biaya (*reverse-delete* berbobot milik Buku 26).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti konstruktif pertama bahwa setiap graf terhubung memuat pohon perentang (Bab 3A).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus sisi jembatan (yang tidak berada di dalam siklus mana pun) sehingga memutus graf menjadi dua komponen.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Menghapus Sisi Siklus Menjaga Keterhubungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara tegas bahwa setiap pasangan simpul yang semula terhubung lewat sisi $e\in E(C)$ tetap memiliki jalur alternatif sepanjang sisa siklus $C-e$. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Penggantian segmen $e=uv$ dengan lintasan $C-e$ dari $u$ ke $v$; perubahan *walk* menjadi lintasan sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$e\in E(C) \implies$ ada lintasan $P_{uv}=C-e$ di dalam $H-e$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sebarang pasangan $x,y\in V$ dan satu lintasan $Q$ di $H$. Bila $Q$ tidak memuat $e$, ia tetap di $H-e$; bila $Q$ memuat $e$, ganti $e$ dengan $C-e$ untuk mendapat *walk* di $H-e$, lalu sederhanakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga $1-2-3-1$, jika sisi $1-3$ dihapus, setiap perjalanan lewat $1-3$ dialihkan ke $1-2-3$ tanpa memutus konektivitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk graf sederhana maupun graf majemuk tak berarah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi logika bagi Bab 2A dan konsep sisi bukan-jembatan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penghapusan sisi siklus bisa meninggalkan salah satu ujungnya terisolasi (tidak mungkin karena derajat setiap simpul di siklus minimal $2$).</p>

  </details>

  <details>
  <summary><h3>C. Metode Alternatif: Penambahan Sisi Tanpa Siklus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konstruksi dari bawah ke atas (bottom-up): mulai dari graf kosong $(V,\emptyset)$ lalu tambahkan sisi $e\in E(G)$ satu per satu asalkan tidak menciptakan siklus. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Graf awal berisi $n$ komponen terisolasi; setiap sisi sah menyatukan tepat dua komponen berbeda; berhenti tepat saat $n-1$ sisi ditambahkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan sisi $uv$ menurunkan banyak komponen $c$ sebesar $1$ jika dan hanya jika $u$ dan $v$ berada di komponen berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Inisialisasi $F=(V,\emptyset)$. Pindai sisi $e=uv\in E(G)$: jika $u$ dan $v$ belum terhubung di $F$, masukkan $e$ ke $F$; jika sudah terhubung, lewati. Hentikan saat $|E(F)|=n-1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf $K_4-e$ ($4$ simpul, $5$ sisi), pindai sisi berurutan dan terima $3$ sisi pertama yang menghubungkan komponen berbeda; tolak sisi ke-4 dan ke-5 yang menutup siklus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengurutkan sisi berdasarkan bobot; versi terurut bobot minimum adalah algoritme Kruskal di Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan dualitas antara memotong sisi berlebih (atas ke bawah) dan menumbuhkan kerangka (bawah ke atas).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sisi kedua yang ujungnya sudah satu komponen sehingga secara tak sengaja menciptakan siklus.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Banyak Sisi yang Wajib Dibuang (Bilangan Siklomatik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan jumlah tepat sisi yang harus dihapus dari graf terhubung $G$ untuk menghasilkan pohon perentang, yaitu $m - n + 1$. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Selisih $|E(G)|-(|V(G)|-1)$; kaitan dengan dimensi ruang siklus (rank nullitas); kasus umum $m-n+c$ untuk graf dengan $c$ komponen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\nu(G)=|E(G)|-|V(G)|+1$ untuk graf terhubung; pada graf umum $\nu(G)=m-n+c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung orde $n=|V(G)|$ dan ukuran $m=|E(G)|$. Selama graf terhubung, buang tepat $m-n+1$ sisi siklus untuk mencapai pohon perentang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf $K_5$ ($n=5, m=10$), setiap pohon perentang membuang tepat $10-5+1=6$ sisi. Latihan: berapa sisi dibuang dari graf jaringan pipa $6$ simpul dan $7$ sisi?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori basis vektor ruang siklus $\mathbb{Z}_2$ secara abstrak; cukup intuisi hitungan sisi.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung terhubung ke banyak siklus dasar di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan $+1$ sehingga menulis $m-n$ sisi (selalu kurang satu sisi).</p>

  </details>

  <details>
  <summary><h3>E. Sisi Jembatan dan Sisi Wajib di Setiap Pohon Perentang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi sisi jembatan (bridge/cut-edge) yang tidak pernah berada di dalam siklus mana pun sehingga wajib muncul di setiap pohon perentang. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Pengertian jembatan; sifat $e$ jembatan $\iff e$ tidak termuat di siklus mana pun; akibat terhadap pemilihan pohon perentang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $e$ adalah jembatan pada graf terhubung $G$, maka $e\in E(T)$ untuk setiap pohon perentang $T$ dari $G$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa setiap sisi $e$: bila $G-e$ menjadi terputus, tandai $e$ sebagai sisi wajib yang tidak pernah boleh dihapus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf barbel (dua segitiga $K_3$ dihubungkan satu sisi jembatan $b$), sisi $b$ wajib hadir di kesembilan ($3\times 3=9$) pohon perentangnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Menyentuh jembatan hanya dalam konteks pohon perentang; algoritme deteksi jembatan umum DFS dibahas pada Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat penyederhanaan hitung pada Bab 7 (perkalian komponen blok).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua sisi pada graf $2$-terhubung wajib hadir atau gagal mengenali jembatan tersembunyi.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Membandingkan Hasil Penghapusan Siklus Berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembaca menghasilkan minimal tiga pohon perentang berbeda dari satu graf kecil dengan memvariasikan urutan sisi yang dihapus. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Daftar sisi berurut; pencatatan sisi terhapus tiap langkah; verifikasi isomorfik vs berlabel berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua pohon perentang $T_1, T_2$ dianggap berbeda (berlabel) jika $E(T_1)\neq E(T_2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tiga percobaan penghapusan sisi siklus dengan pilihan sisi berbeda, verifikasi ketiganya terhubung dan berjumlah $n-1$ sisi, lalu bandingkan himpunan sisinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf rumah ($5$ simpul, $6$ sisi), buang sisi yang berbeda sehingga memperoleh tiga pohon perentang dengan himpunan sisi berlainan. Latihan: pastikan apakah ketiganya termasuk pohon lintasan atau bercabang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut pencacahan seluruh pohon di sini; teknik pencacahan eksak dibahas di Bab 6–8.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka kesadaran ketidakunikan pohon perentang sebelum masuk sifat fundamental Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua pohon perentang yang sama-sama berbentuk lintasan $P_5$ pasti sama walau memakai himpunan sisi berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Eksistensi, Jumlah Sisi, dan Sifat Fundamental Pohon Perentang</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum karakterisasi ekuivalen pohon perentang, teorema eksistensi universal bagi graf terhubung, sifat keunikan lintasan, serta akibat langsung dari penambahan satu sisi luar-pohon (Diestel, 2017; West, 2001).</p>

  <details>
  <summary><h3>A. Teorema Eksistensi bagi Setiap Graf Terhubung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap graf sederhana terhubung berhingga pasti memiliki paling sedikit satu pohon perentang. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Arah maju (terhubung $\implies$ ada pohon perentang); arah balik (ada pohon perentang $\implies$ terhubung); prinsip ekstrem atau induksi penghapusan siklus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf berhingga $G$ memiliki pohon perentang $\iff G$ terhubung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen subgraf rentang terhubung dengan jumlah sisi minimum: andaikan ia masih memuat siklus, hapus satu sisi siklus sehingga tetap terhubung tetapi lebih sedikit sisi (kontradiksi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena $C_6$ terhubung, ia dijamin punya pohon perentang (tepatnya $6$ buah). Latihan: beri alasan mengapa graf $K_3\sqcup K_3$ tidak punya pohon perentang.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada graf berhingga; graf tak berhingga memerlukan aksioma pemilihan (Lemma Zorn) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konstruksi algoritmik Bab 2 menjadi pernyataan teorema formal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira eksistensi berarti ketunggalan, padahal pohon perentang hanya tunggal bila $G$ sendiri sudah berupa pohon.</p>

  </details>

  <details>
  <summary><h3>B. Empat Karakterisasi Ekuivalen Pohon Perentang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan empat cara berbeda mengenali pohon perentang di dalam graf terhubung $G$ berorde $n$. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Subgraf rentang yang: (1) terhubung & asiklik, (2) terhubung & $|E|=n-1$, (3) asiklik & $|E|=n-1$, (4) terhubung minimal terhadap penghapusan sisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $T\subseteq G$ dengan $V(T)=V(G)$: keempat syarat saling menyiratkan secara penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat memeriksa jawaban ujian, pilih dua syarat paling cepat dicek (misalnya hitung $|E_T|=n-1$ lalu cek keterhubungan) untuk menyimpulkan sah atau tidaknya $T$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=5$, subgraf rentang $4$ sisi yang bebas siklus tidak perlu diuji lagi keterhubungannya karena otomatis terhubung.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap sifat dasar pohon umum dirujuk kembali ke Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat bukti serbaguna di seluruh sisa bab pohon perentang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $n-1$ sisi lalu melupakan syarat bahwa sisi-sisi tersebut harus bebas siklus (atau terhubung).</p>

  </details>

  <details>
  <summary><h3>C. Keunikan Lintasan antara Setiap Pasangan Simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa di dalam pohon perentang $T$, terdapat tepat satu lintasan sederhana antara setiap dua simpul berbeda $u$ dan $v$. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Eksistensi dari keterhubungan; ketunggalan dari ketiadaan siklus; akibat pada routing jaringan bebas putaran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\forall u,v\in V(T),\ \exists!\ P_{uv}\subseteq T$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan ada dua lintasan berbeda $P_1, P_2$ dari $u$ ke $v$. Pada titik pertama mereka berpisah hingga titik temu kembali berikutnya, gabungan dua ruas berbeda tersebut membentuk siklus sederhana (kontradiksi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua kantor dihubungkan oleh pohon perentang kabel, hanya ada satu rute paket unik antar kedua kantor tersebut sehingga tidak mungkin terjadi *broadcast storm*.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rute terpendek berbobot (topik lintasan terpendek/Buku 27).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk mendefinisikan siklus dasar saat satu sisi luar ditambahkan di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar *lintasan sederhana* dengan *walk*, padahal pada pohon kita tetap bisa berjalan bolak-balik pada sisi yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Menambahkan Satu Sisi Non-Pohon (Branch vs Chord)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan himpunan sisi graf terhubung $G$ relatif terhadap pohon perentang $T$ menjadi sisi pohon (cabang/branch) dan sisi luar-pohon (tali/chord). Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Partisi $E(G)=E(T)\sqcup (E(G)\setminus E(T))$; jumlah cabang $n-1$; jumlah tali $m-n+1$; munculnya tepat satu siklus saat satu tali ditambahkan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $e=uv\in E(G)\setminus E(T)$, subgraf $T+e$ memuat tepat satu siklus sederhana $C_e=P_{uv}+e$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil satu sisi tali $e=uv$, temukan lintasan unik $P_{uv}$ di dalam $T$, lalu gabungkan $e$ untuk melihat siklus tunggal yang terbentuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $C_5$ dengan pohon perentang $P_5: 1-2-3-4-5$, tali $1-5$ menutup lintasan $1-2-3-4-5$ menjadi satu siklus tunggal $C_5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga istilah cabang dan tali tetap konsisten sepanjang Bab 4 dan Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan jembatan langsung ke pembentukan siklus dasar (Bab 4) dan pertukaran sisi pohon.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambahkan satu tali $e$ ke pohon perentang bisa menciptakan dua siklus terpisah sekaligus.</p>

  </details>

  <details>
  <summary><h3>E. Kapan Pohon Perentang Bersifat Tunggal?</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kriteria perlu dan cukup agar graf terhubung $G$ hanya mempunyai tepat satu pohon perentang: yaitu bila dan hanya bila $G$ sendiri sudah berupa pohon. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Jika ada satu siklus saja, setiap sisi di siklus itu dapat dibuang bergantian sehingga minimal ada $|E(C)|\ge 3$ pohon perentang berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\tau(G)=1 \iff G$ adalah pohon (untuk graf terhubung sederhana).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menyangkal ketunggalan, cukup tunjukkan satu siklus sederhana $C$ dan hapus dua sisi berbeda $e_1, e_2\in E(C)$ secara bergantian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Siklus $C_3$ memiliki tepat $3$ pohon perentang; graf terhubung $10$ simpul dengan $9$ sisi hanya memiliki tepat $1$ pohon perentang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika graf memuat sisi ganda (dua sisi sejajar menghasilkan $2$ pohon perentang meski tanpa siklus panjang $\ge 3$).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi pertumbuhan nilai $\tau(G)$ sebelum bab pencacahan Bab 6–8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan sisi sejajar ketika ditanya kasus graf majemuk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pohon Perentang dan Siklus Dasar (Fundamental Cycles)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji himpunan siklus dasar yang diinduksi oleh satu pohon perentang $T$, membuktikan sifat pertukaran sisi (*edge exchange*) antar pohon perentang, dan menunjukkan bahwa banyaknya siklus dasar selalu $m-n+1$ (Diestel, 2017; Bondy & Murty, 2008).</p>

  <details>
  <summary><h3>A. Definisi Siklus Dasar terhadap Pohon Perentang T</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan siklus dasar $C(T,e)$ sebagai siklus tunggal yang terbentuk ketika satu sisi tali $e\notin E(T)$ ditambahkan ke pohon perentang $T$. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Ketergantungan sistem siklus dasar pada pilihan pohon $T$; notasi $C(T,e)$; sifat bahwa $e$ hanya muncul di tepat satu siklus dasar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $e\in E(G)\setminus E(T)$, $C(T,e)$ adalah siklus unik di $T+e$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan seluruh sisi tali di $E(G)\setminus E(T)$. Untuk tiap tali $e=uv$, telusuri lintasan unik $u\leadsto v$ di dalam $T$ lalu tutup dengan sisi $e$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf rumah ($5$ simpul, $6$ sisi) dengan $T=\{0-1, 1-2, 2-3, 3-4\}$, dua tali adalah $0-3$ (siklus $0-1-2-3-0$) dan $2-4$ (siklus $2-3-4-2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konstruksi daftar siklus dasar tanpa membahas aljabar biner ruang siklus penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep tali Bab 3D menuju operasi pertukaran sisi di Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan sisi-sisi di luar $T+e$ (tali lain) ke dalam siklus dasar $C(T,e)$.</p>

  </details>

  <details>
  <summary><h3>B. Operasi Pertukaran Sisi (T + e - f)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika $e\notin E(T)$ dan $f\in E(C(T,e))$, maka $T'=T+e-f$ kembali menjadi pohon perentang sah dari $G$. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa memilih $f$ di luar $C(T,e)$ merusak keterhubungan; peran pertukaran sisi dalam menelusuri seluruh pohon perentang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$T+e-f$ pohon perentang $\iff f\in E(C(T,e))$ (termasuk kasus $f=e$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan tali $e$ (terbentuk satu siklus tunggal $C$), lalu hapus sebarang satu sisi $f$ milik $C$; karena $f$ berada di siklus, keterhubungan terjaga dan siklus tunggal langsung lenyap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $T=\{0-1,1-2,2-3,3-4\}$ dengan tali $e=0-3$, siklus $0-1-2-3-0$ membolehkan kita membuang $0-1$, $1-2$, atau $2-3$, tetapi **bukan** $3-4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Versi berbobot dari operasi ini menjadi bukti kebenaran algoritme MST di Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembuktian sifat pertukaran matroid grafis pada kajian lanjutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus sisi pohon $f$ yang tidak terletak pada siklus dasar $C(T,e)$ sehingga graf terbelah dua.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur Banyaknya Siklus Dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa meskipun bentuk siklus dasar bergantung pada $T$, jumlah totalnya selalu invarian sebesar $m-n+1$ untuk graf terhubung. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Korespondensi $1$-ke-$1$ antara sisi tali dan siklus dasar; ketidakbergantungan jumlah pada pilihan $T$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$|\{C(T,e):e\in E(G)\setminus E(T)\}| = |E(G)|-|V(G)|+1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $m-n+1$ terlebih dahulu sebagai angka kontrol wajib sebelum mulai menuliskan daftar siklus dasar satu per satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf jaringan pipa $6$ simpul dan $7$ sisi selalu mempunyai tepat $7-6+1=2$ siklus dasar bagi pohon perentang mana pun yang dipilih.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk graf dengan $c$ komponen, rumusnya menjadi $m-n+c$.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali bilangan siklomatik Bab 2D dalam konteks sistem siklus.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua siklus sederhana yang tampak di graf (misal $3$ siklus di graf rumah: dua kecil plus satu besar) termasuk dalam satu sistem siklus dasar.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun Siklus Lain melalui Beda Simetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan secara intuitif bahwa setiap siklus sederhana di luar daftar siklus dasar dapat dibangun dengan menggabungkan (XOR) beberapa siklus dasar. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Pengertian beda simetris himpunan sisi $A\oplus B$; pencoretan sisi bersama yang muncul dua kali; contoh siklus luar graf rumah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$E(C_{\text{luar}})=E(C_1)\oplus E(C_2)$ ketika dua siklus berbagi satu ruas sisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi dua siklus dasar yang saling berbagi sisi, gabungkan seluruh sisinya, lalu buang sisi-sisi yang muncul ganda (genap).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf rumah ($C_1=0-1-2-3-0$ dan $C_2=2-3-4-2$), beda simetris keduanya mencoret sisi bersama $2-3$ dan menghasilkan siklus luar $0-1-2-4-3-0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berupa demonstrasi kombinatorial langsung tanpa teori lapangan $\mathbb{F}_2$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa sistem siklus dasar disebut 'basis' dalam literatur teori graf.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghapus sisi bersama yang terhitung dua kali saat menggabungkan dua siklus dasar.</p>

  </details>

  <details>
  <summary><h3>E. Sifat Pertukaran Dua Pohon Perentang Berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika $T_1$ dan $T_2$ adalah dua pohon perentang berbeda dari $G$, untuk setiap $e\in E(T_1)\setminus E(T_2)$ ada $f\in E(T_2)\setminus E(T_1)$ sehingga $T_1-e+f$ dan $T_2+e-f$ pohon perentang. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi langkah demi langkah dari $T_1$ ke $T_2$; jarak simetris antar pohon perentang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu ada urutan pertukaran sisi tunggal yang membawa $T_1$ menuju $T_2$ melalui barisan pohon perentang valid.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih tali $e\in E(T_2)\setminus E(T_1)$; bentuk siklus $C(T_1,e)$; karena $T_2$ asiklik, pasti ada sisi $f\in C(T_1,e)$ yang tidak ada di $T_2$; tukar $T_1\leftarrow T_1+e-f$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $C_4$ dengan $T_1=C_4-e_1$ dan $T_2=C_4-e_2$, satu kali pertukaran langsung mengubah $T_1$ menjadi $T_2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian versi kuat (pertukaran simultan dua arah) dibahas secara deskriptif saja.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi konektivitas ruang pohon perentang.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $f\in C(T_1,e)\cap E(T_2)$ sehingga menjauhkan $T_1$ dari $T_2$ alih-alih mendekatkannya.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Daftar Siklus Dasar dan Pertukaran Sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan menyusun seluruh siklus dasar bagi graf $5$–$7$ simpul dan menguji tiga transaksi pertukaran sisi valid versus tidak valid. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Pembuatan daftar cabang dan tali; penulisan $C(T,e)$; uji keabsahan $T+e-f$; audit salah pilih $f$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel audit empat kolom: tali $e$, siklus dasar $C(T,e)$, sisi keluar $f$, status sah/tidak sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa dua syarat: $|\text{tali}|=m-n+1$ dan setiap sisi $f$ yang dikeluarkan benar-benar muncul di kolom $C(T,e)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk graf $K_4$ ($4$ simpul, $6$ sisi) dengan bintang berpusat di simpul $1$, tuliskan seluruh $3$ siklus dasar (masing-masing berupa segitiga!) dan lakukan dua pertukaran sisi berurutan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketelitian daftar sisi tanpa bobot.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan siklus dasar sebelum masuk dualnya (himpunan potong dasar) di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu sisi tali sehingga jumlah siklus dasar yang ditulis kurang dari $m-n+1$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Himpunan Potong Dasar (Fundamental Cutsets) dan Dualitasnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pasangan dual dari siklus dasar—himpunan potong dasar yang dipicu oleh penghapusan satu sisi cabang pohon perentang—serta hubungan timbal balik keduanya (Bondy & Murty, 2008; West, 2001).</p>

  <details>
  <summary><h3>A. Definisi Himpunan Potong Dasar (Fundamental Cutset)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa menghapus satu sisi cabang $f\in E(T)$ memecah $T$ menjadi tepat dua komponen simpul $(X, Y)$, dan seluruh sisi $G$ yang menyeberangi $X$ dan $Y$ membentuk himpunan potong dasar $D(T,f)$. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Partisi simpul $V=X\sqcup Y$; keterlibatan sisi cabang $f$ sendiri ditambah sisi tali penyeberang; perbedaan dari *edge cut* umum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$D(T,f)=\{uv\in E(G): u\in X,\ v\in Y\}$ di mana $X,Y$ adalah dua komponen dari $T-f$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus satu cabang $f$ dari pohon $T$, catat anggota simpul kedua sisi yang terpisah ($X$ dan $Y$), lalu kumpulkan seluruh sisi asli di $G$ yang berujung satu di $X$ dan satu di $Y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf rumah dengan $T=\{0-1,1-2,2-3,3-4\}$ dan tali $\{0-3,2-4\}$, menghapus cabang $1-2$ memisahkan $X=\{0,1\}$ dan $Y=\{2,3,4\}$, sehingga $D(T,1-2)=\{1-2, 0-3\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas *cutset* berdasar pohon perentang, bukan *min-cut* atau aliran jaringan.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan konsep kembar dari siklus dasar Bab 4A.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan memasukkan kembali cabang $f$ itu sendiri ke dalam daftar anggota himpunan potong dasar $D(T,f)$.</p>

  </details>

  <details>
  <summary><h3>B. Banyaknya Himpunan Potong Dasar Selalu n - 1</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan korespondensi $1$-ke-$1$ antara setiap sisi cabang $f\in E(T)$ dan himpunan potong dasar $D(T,f)$. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Jumlah cabang $|E(T)|=n-1$; perbandingan berdampingan $n-1$ potong dasar vs $m-n+1$ siklus dasar; total keduanya sama dengan $|E(G)|=m$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$|\{D(T,f):f\in E(T)\}| = n-1$ dan $(n-1)+(m-n+1)=m$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan angka kontrol $n-1$ saat menyusun seluruh himpunan potong dasar graf terhubung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf jaringan pipa $6$ simpul dan $7$ sisi, ada tepat $5$ himpunan potong dasar dan $2$ siklus dasar (total $5+2=7$ sisi).</p>

  <h4>Batas Cakupan</h4>
  <p>Pada graf dengan $c$ komponen, banyak potong dasar adalah $n-c$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas simetri ukuran antara basis siklus dan basis potong.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan potong dasar ditentukan oleh sisi tali alih-alih sisi cabang pohon.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Dualitas Siklus Dasar dan Potong Dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan relasi dua arah yang indah: sebuah tali $e$ berada di dalam $D(T,f)$ jika dan hanya jika cabang $f$ berada di dalam $C(T,e)$. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Tafsir geometris dua ujung tali $e=uv$ terpisah oleh $T-f$; implikasi langsung bagi pertukaran sisi sah $T+e-f$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$e\in D(T,f) \iff f\in E(C(T,e))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kedua pernyataan sama-sama menyatakan bahwa lintasan unik $u\leadsto v$ di dalam pohon $T$ wajib melewati sisi cabang $f$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf rumah di atas, tali $0-3$ ada di $D(T,1-2)$, dan benar saja cabang $1-2$ ada di dalam siklus dasar $C(T,0-3)=0-1-2-3-0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan ortogonalitas ruang vektor $\mathbb{F}_2$ secara abstrak; fokus pada verifikasi langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi cara kedua memvalidasi daftar siklus dasar dan potong dasar secara silang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap relasi ini berlaku untuk sembarang pasangan sisi, bukan khusus tali $e$ dan cabang $f$.</p>

  </details>

  <details>
  <summary><h3>D. Menemukan Sisi Pengganti Saat Satu Kabel Putus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan himpunan potong dasar untuk memulihkan pohon perentang secara cepat ketika satu cabang $f$ mengalami gangguan fisik. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa pengganti wajib berasal dari $D(T,f)\setminus\{f\}$; jika $D(T,f)=\{f\}$ maka $f$ adalah jembatan tanpa pengganti.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$T-f+e$ kembali menjadi pohon perentang $\iff e\in D(T,f)\setminus\{f\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari seluruh tali yang menyeberangi belahan $(X,Y)$ akibat terputusnya $f$. Pilih salah satunya untuk menyambung kembali jaringan; jika kosong, jaringan memang tidak bisa dipulihkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika cabang $1-2$ pada graf rumah putus, satu-satunya sisi pengganti yang sah adalah tali $0-3$ (karena $D(T,1-2)=\{1-2, 0-3\}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemilihan sisi pengganti *termurah* untuk pemulihan MST menjadi kajian Buku 26.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai praktis himpunan potong dasar pada ketahanan jaringan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti cabang putus $f$ dengan tali yang kedua ujungnya berada pada sisi belahan $X$ yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Tabel Silang Siklus-Potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan menyusun matriks biner kecil ($e$ sebagai baris, $f$ sebagai kolom) yang menguji dualitas $e\in D(T,f)\iff f\in C(T,e)$. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Graf uji $K_4-e$ ($4$ simpul, $5$ sisi); penulisan $2$ siklus dasar dan $3$ potong dasar; audit konsistensi matriks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks insidensi cabang-tali berukuran $(m-n+1)\times (n-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi matriks baris demi baris dari daftar $C(T,e)$, lalu periksa kolom demi kolom apakah himpunan $1$ pada tiap kolom tepat sama dengan $D(T,f)\setminus\{f\}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $K_4-e$ (dengan $T$ berupa $P_4$), setiap baris dan kolom yang terisi $1$ wajib cocok persis antara dua metode.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh perhitungan bersifat tabel kecil tanpa aljabar matriks tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok struktur dasar sebelum memasuki bab pencacahan besar di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyusun dimensi baris dan kolom sehingga tertukar antara daftar tali dan cabang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Rumus Cayley dan Pengkodean Prüfer</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan salah satu hasil paling terkenal dalam kombinatorika—banyaknya pohon berlabel pada $n$ simpul adalah $n^{n-2}$ (Rumus Cayley)—beserta bukti bijektif elegan melalui pengkodean Prüfer (1918) (West, 2001; Rosen, 2019).</p>

  <details>
  <summary><h3>A. Pernyataan Rumus Cayley dan Nilai Awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan bahwa banyaknya pohon berlabel berbeda pada himpunan simpul $\{1,2,\dots,n\}$ (identik dengan $\tau(K_n)$) adalah $n^{n-2}$ untuk $n\ge 2$. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan pohon berlabel vs tak berlabel (isomorfik); tabel $n=2,3,4,5$; pertumbuhan super-eksponensial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\tau(K_n)=n^{n-2}$ untuk $n\ge 2$ (dengan konvensi $\tau(K_1)=1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi langsung untuk nilai kecil: $n=2\to 1$, $n=3\to 3$, $n=4\to 16$, $n=5\to 125$, $n=6\to 1296$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=4$, ada $16$ pohon berlabel yang terdiri atas $4$ pohon bintang ($K_{1,3}$) dan $12$ pohon lintasan ($P_4$). Latihan: hitung $\tau(K_7)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pohon berlabel; pencacahan pohon tak berlabel (metode Pólya) berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembuka tiga bab pencacahan pohon perentang (Bab 6–8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $n=4$ hanya memiliki $2$ pohon karena mencampurkan pohon berlabel dengan pohon tak berlabel.</p>

  </details>

  <details>
  <summary><h3>B. Algoritme Pengkodean Prüfer (Pohon ke Barisan)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur mengubah sebarang pohon berlabel $T$ pada $\{1,\dots,n\}$ menjadi barisan unik panjang $n-2$ dari alfabet $\{1,\dots,n\}$. Rujukan: Prüfer (1918).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi daun berlabel terkecil; pencatatan tetangga tunggalnya; penghapusan berulang hingga tersisa tepat $2$ simpul.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan $\Phi: \mathcal{T}_n \to \{1,\dots,n\}^{n-2}$ menghasilkan barisan $(p_1,p_2,\dots,p_{n-2})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi sebanyak $n-2$ kali: cari daun $u$ dengan label angka terkecil, catat tetangga satu-satunya $v$ sebagai suku kode berikutnya, lalu hapus simpul $u$ dan sisi $uv$ dari pohon.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pohon $6$ simpul dengan sisi $\{(1,4),(2,4),(3,4),(4,5),(5,6)\}$: hapus $1$ (catat $4$), hapus $2$ (catat $4$), hapus $3$ (catat $4$), hapus $4$ (catat $5$). Kode Prüfernya $[4,4,4,5]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk pohon berlabel sederhana dengan label terurut total $\{1,\dots,n\}$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi separuh pertama bukti bijektif Rumus Cayley di Bab 6D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan label *daun yang dihapus* ke dalam kode alih-alih label *tetangganya*.</p>

  </details>

  <details>
  <summary><h3>C. Algoritme Dekoding Prüfer (Barisan ke Pohon)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membalikkan proses: merekonstruksi kembali satu pohon berlabel unik dari sebarang barisan $(p_1,\dots,p_{n-2})$. Rujukan: Prüfer (1918).</p>

  <h4>Poin bahasan</h4>
  <p>Sifat kunci: simpul $v$ muncul tepat $d_T(v)-1$ kali di dalam kode; simpul tak muncul di sisa kode adalah daun; penyambungan dua simpul terakhir.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi kemunculan $f(v)=d(v)-1$; daftar derajat awal $d(v)=1+f(v)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung derajat awal tiap $v\in\{1,\dots,n\}$ dengan $d(v)=1+\text{jumlah kemunculan }v\text{ di kode}$. 2) Untuk tiap $x$ di kode: pilih simpul terkecil $u$ dengan $d(u)=1$, tambahkan sisi $(u,x)$, kurangi $d(u)$ dan $d(x)$ sebesar $1$. 3) Sambungkan dua simpul terakhir yang berderajat $1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dekoding kode $[4,4,1,5]$ ($n=6$): derajat awal $(2,1,1,3,2,1)$. Langkah: $(2,4), (3,4), (4,1), (1,5)$, lalu sisa $5,6\to (5,6)$. Hasil: $\{(1,4),(1,5),(2,4),(3,4),(5,6)\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Proses selalu dijamin tidak menghasilkan siklus bila derajat diperbarui dengan benar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi sifat bijeksi untuk membuktikan $\tau(K_n)=n^{n-2}$.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan sisi terakhir antara dua simpul tersisa yang berderajat $1$ sehingga hasil kurang satu sisi.</p>

  </details>

  <details>
  <summary><h3>D. Bukti Bijektif dan Penghitungan Menurut Deret Derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan mengapa $\Phi$ bersifat bijeksi sekaligus menurunkan rumus multinomial banyaknya pohon berlabel dengan deret derajat $(d_1,\dots,d_n)$ tertentu. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Pemulihan tepat $\Phi^{-1}(\Phi(T))=T$; banyak barisan panjang $n-2$ dengan frekuensi $d_i-1$; verifikasi $\sum(d_i-1)=n-2$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak pohon berlabel dengan derajat $d_1,\dots,d_n$ adalah $\binom{n-2}{d_1-1,\ d_2-1,\ \dots,\ d_n-1}=\frac{(n-2)!}{\prod_{i=1}^n (d_i-1)!}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung pohon berlabel dengan derajat tertentu, periksa dulu $\sum d_i = 2n-2$ dan semua $d_i\ge 1$, lalu hitung koefisien multinomial dengan pembilang $(n-2)!$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Banyak pohon berlabel pada $5$ simpul di mana simpul $1$ berderajat $3$ dan sisanya $(1,1,1,2)$ adalah $\frac{3!}{2!0!0!0!1!}=3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan pembuktian induktif panjang dari setiap langkah invarian dekoding.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori graf dengan koefisien multinomial dari rumpun kombinatorika awal.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai $n!$ di pembilang alih-alih $(n-2)!$ atau menggunakan $d_i!$ alih-alih $(d_i-1)!$.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Enkoding dan Dekoding Prüfer Bolak-Balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan memastikan penguasaan dua arah: mengonversi pohon ke kode Prüfer lalu mendekoding kembali untuk verifikasi mandiri. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga soal enkoding ($n=5,6,7$); dua soal dekoding; satu soal hitung jumlah pohon berderajat tertentu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat lulus tiap soal: himpunan sisi hasil dekoding identik dengan pohon asal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cetak ulang barisan derajat tersisa pada tiap langkah dekoding agar label daun terkecil tidak pernah terlewat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Enkoding pohon lintasan $1-2-3-4-5$ menghasilkan $[2,3,4]$; dekoding balik wajib memulihkan keempat sisi semula secara tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada $n\le 7$ agar mudah dikerjakan manual tanpa salah tulis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup metode khusus $K_n$ sebelum beralih ke graf umum di Bab 7 dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih simpul berderajat $0$ (sudah terpakai) kembali sebagai daun saat dekoding.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Menghitung Banyak Pohon Perentang: Hapus-Kontraksi dan Kasus Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan cara menghitung $\tau(G)$ pada graf umum kecil maupun berpola (siklus, bipartit lengkap, graf roda, gabungan blok) menggunakan rekurensi hapus-kontraksi sebelum beralih ke determinan Kirchhoff di Bab 8 (West, 2001; Bondy & Murty, 2008).</p>

  <details>
  <summary><h3>A. Nilai Eksak pada Graf Pohon, Siklus, dan Bipartit Lengkap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan rumus cepat $\tau(G)$ untuk keluarga graf sederhana yang paling sering muncul sebagai kasus uji. Rujukan: Klee & Stamps (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Pohon ($\tau=1$); siklus $C_n$ ($\tau=n$); lengkap $K_n$ ($\tau=n^{n-2}$); bipartit lengkap $K_{m,n}$ ($\tau=m^{n-1}n^{m-1}$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\tau(T)=1$; $\tau(C_n)=n$; $\tau(K_n)=n^{n-2}$; $\tau(K_{m,n})=m^{n-1}n^{m-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kenali keluarga graf terlebih dahulu sebelum menghitung manual; untuk $K_{m,n}$, pangkat $m$ selalu memakai $n-1$ dan pangkat $n$ memakai $m-1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $K_{2,3}$: $\tau(K_{2,3})=2^{3-1}\cdot 3^{2-1}=2^2\cdot 3^1=12$. Latihan: hitung $\tau(K_{3,3})$ dan $\tau(C_8)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti rumus $K_{m,n}$ via matriks Laplacian dirujuk pada Klee & Stamps (2019) di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur verifikasi cepat bagi hasil hapus-kontraksi dan Kirchhoff.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar pangkat pada $K_{m,n}$ menjadi $m^{m-1}n^{n-1}$ sehingga gagal pada $m\neq n$.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Rekurensi Hapus-Kontraksi untuk tau(G)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk setiap sisi bukan-gelung $e\in E(G)$, berlaku $\tau(G)=\tau(G-e)+\tau(G/e)$. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan pohon perentang $G$ menjadi yang tidak memuat $e$ ($\tau(G-e)$) dan yang memuat $e$ ($\tau(G/e)$); pentingnya **mempertahankan sisi ganda** saat kontraksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\tau(G)=\tau(G-e)+\tau(G/e)$ (sisi paralel di $G/e$ **wajib** dipertahankan, hanya gelung yang dibuang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih sisi $e$ berderajat tinggi atau yang paling cepat memecah siklus. Pada $G-e$, hapus $e$. Pada $G/e$, satukan kedua ujung $e$, buang gelung, namun **simpan semua sisi sejajar** yang muncul karena masing-masing memberi pohon berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $K_4-e$ ($5$ sisi), pilih sisi diagonal $d$ yang menghubungkan dua simpul berderajat $3$: $(K_4-e)-d = C_4$ ($\tau=4$), sedangkan $(K_4-e)/d$ adalah lintasan $3$ simpul ($P_3$) dengan dua pasang sisi paralel di kedua ruasnya ($\tau=2\times 2=4$). Total $\tau(K_4-e)=4+4=8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berbeda dari polinom kromatik di Buku 23 yang membuang sisi paralel, pencacahan pohon perentang wajib mempertahankan multiplisitas sisi paralel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat manual terbaik untuk graf berorde kecil ($n\le 6$) dengan sedikit siklus.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan sisi ganda menjadi satu sisi saat melakukan kontraksi $G/e$ sehingga hasilnya jauh lebih kecil dari sebenarnya.</p>

  </details>

  <details>
  <summary><h3>C. Perkalian Antar-Blok pada Simpul Potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika graf terhubung $G$ tersusun dari dua subgraf $G_1$ dan $G_2$ yang bertemu tepat pada satu simpul potong $v$, maka $\tau(G)=\tau(G_1)\tau(G_2)$. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Kebebasan memilih pohon perentang $T_1$ di $G_1$ dan $T_2$ di $G_2$; perluasan ke banyak blok dan jembatan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$G=G_1\cup_v G_2 \implies \tau(G)=\tau(G_1)\cdot \tau(G_2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan graf pada setiap simpul potong maupun jembatan, hitung $\tau$ tiap blok secara mandiri, lalu kalikan seluruhnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf kupu-kupu (dua segitiga bertemu di satu titik) memiliki $\tau=3\cdot 3=9$. Graf barbel (dua segitiga dihubungkan jembatan) memiliki $\tau=3\cdot 1\cdot 3=9$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila dua blok berbagi dua simpul atau lebih (termasuk satu sisi bersama).</p>

  <h4>Keterkaitan</h4>
  <p>Memangkas ukuran masalah secara drastis sebelum menerapkan hapus-kontraksi atau determinan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus perkalian $\tau(G_1)\tau(G_2)$ ketika dua siklus berbagi satu *sisi* bersama (seharusnya dikurangi irisan, contoh Bab 7D).</p>

  </details>

  <details>
  <summary><h3>D. Dua Siklus Berbagi Satu Sisi (Metode Komplementer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung secara cepat banyaknya pohon perentang pada graf dua siklus $C_p$ dan $C_q$ yang menempel sepanjang satu sisi bersama $e$. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Rumus inklusi-eksklusi atau hapus-kontraksi pada sisi bersama $e$; verifikasi pada graf rumah dan jaringan pipa $6$ simpul.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $G$ terdiri atas $C_p$ dan $C_q$ yang berbagi tepat satu sisi $e$, maka $\tau(G)=pq-1$ (bukti hapus-kontraksi: $\tau(G-e)=p+q-2$ dan $\tau(G/e)=(p-1)(q-1)$, sehingga jumlahnya $pq-1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih sisi bersama $e$: $G-e$ adalah satu siklus panjang $p+q-2$ ($\tau=p+q-2$); $G/e$ adalah dua siklus $C_{p-1}$ dan $C_{q-1}$ bertemu di satu titik ($\tau=(p-1)(q-1)$). Jumlahkan: $(p+q-2)+(pq-p-q+1)=pq-1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf rumah ($C_4$ berbagi sisi dengan $C_3$): $\tau=4\cdot 3 - 1 = 11$. Graf jaringan pipa ($C_4$ berbagi sisi dengan $C_4$): $\tau=4\cdot 4 - 1 = 15$.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus dua siklus berbagi tepat satu sisi; bila berbagi $r$ sisi gunakan rumus rekurensi umum atau Matrix-Tree.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keindahan penggabungan Bab 7B dan Bab 7C pada satu kasus populer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\tau=p\cdot q$ dengan lupa mengurangkan $1$ kasus ketika kedua siklus sama-sama membuang sisi bersama $e$.</p>

  </details>

  <details>
  <summary><h3>E. Dampak Penambahan Sisi Ganda dan Gelung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pengaruh langsung sisi sejajar (multiedge) dan gelung (loop) terhadap jumlah pohon perentang $\tau(G)$. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Gelung tidak pernah bisa masuk pohon perentang (tidak mengubah $\tau$); menggandakan satu sisi sederhana mengalikan cabang pohon yang memakainya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $e$ adalah gelung, $\tau(G)=\tau(G-e)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buang seluruh gelung sejak awal tanpa mengubah hitungan; catat multiplisitas setiap pasangan simpul saat ada sisi sejajar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu sisi pada $C_3$ digandakan menjadi dua jalur sejajar (total $4$ sisi), pohon yang memakai pasangan itu dihitung dua kali: $\tau=1+2+2=5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketelitian definisi ketika muncul sisi sejajar dari operasi kontraksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca dari jebakan utama di Bab 7B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus sisi ganda sebelum menghitung $\tau(G/e)$ sehingga merusak jumlah pohon perentang.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Menghitung tau(G) secara Manual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kumpulan latihan bertingkat untuk menghitung $\tau(G)$ dengan memilih metode paling efisien (rumus langsung, dekomposisi blok, atau hapus-kontraksi). Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Empat graf uji ($4$–$6$ simpul); pencatatan pohon rekursi hapus-kontraksi; verifikasi batas atas $\tau(G)\le \binom{m}{n-1}$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban wajib disertai pohon cabang hapus-kontraksi atau dekomposisi blok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas kasar $\tau(G)\le \binom{m}{n-1}$ sebagai cek kewajaran hasil (nilai $\tau$ tidak pernah boleh melampaui kombinasi memilih $n-1$ sisi dari $m$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $K_4-e$ ($n=4, m=5$), $\binom{5}{3}=10$ dan $\tau=8\le 10$ (selisih $2$ tepat sama dengan banyak subgraf segitiga di $K_4-e$).</p>

  <h4>Batas Cakupan</h4>
  <p>Graf berorde lebih besar ($\ge 6$ dan padat) diselesaikan dengan Teorema Kirchhoff di Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan efisiensi terhadap metode determinan di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil hitung $\tau(G)$ yang lebih besar dari $\binom{m}{n-1}$ akibat salah jumlah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teorema Matriks-Pohon Kirchhoff (Matrix-Tree Theorem)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan metode aljabar linear klasik Kirchhoff (1847) untuk menghitung banyaknya pohon perentang pada graf sembarang melalui determinan submatriks Laplacian tereduksi (Klee & Stamps, 2019; West, 2001).</p>

  <details>
  <summary><h3>A. Konstruksi Matriks Laplacian L(G)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan matriks Laplacian $L(G)=D(G)-A(G)$ berukuran $n\times n$ beserta sifat baris dan kolomnya yang selalu berjumlah nol. Rujukan: Kirchhoff (1847); Klee &amp; Stamps (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Entri diagonal = derajat simpul; entri luar-diagonal = $-1$ jika bertetangga (atau $-\mu$ jika $\mu$ sisi paralel) dan $0$ lainnya; sifat simetris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$L_{ii}=d(v_i)$, $L_{ij}=-\mu(v_i,v_j)$ untuk $i\neq j$, dan $\sum_{j=1}^n L_{ij}=0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat matriks derajat diagonal $D$, kurangi dengan matriks ketetanggaan $A$, lalu periksa bahwa jumlah setiap baris dan setiap kolom sama persis dengan $0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $C_4$, matriks $L(C_4)$ memiliki diagonal utama $(2,2,2,2)$ dan entri $-1$ pada posisi bertetangga; jumlah tiap baris $2-1-1=0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi graf sederhana tak berarah tanpa gelung; untuk graf berarah digunakan versi *in-degree/out-degree* di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan representasi matriks dari Buku 18 langsung ke pencacahan pohon perentang.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa meletakkan tanda negatif pada entri luar-diagonal (menulis $D+A$ alih-alih $D-A$).</p>

  </details>

  <details>
  <summary><h3>B. Pernyataan Resmi Teorema Matriks-Pohon Kirchhoff</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan bahwa nilai $\tau(G)$ sama dengan kofaktor mana pun $(-1)^{i+j}\det(L_{ij})$ dari matriks Laplacian $L(G)$. Rujukan: Klee & Stamps (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Penghapusan satu baris $i$ dan satu kolom $j$ (umumnya $i=j=n$); ketidaktergantungan terhadap pilihan baris/kolom; hasil $0$ otomatis untuk graf tak terhubung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\tau(G)=(-1)^{i+j}\det(L(G)_{i,j})$ untuk sebarang $1\le i,j\le n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih indeks paling mudah (biasanya baris dan kolom dari simpul berderajat tertinggi agar sisa matriks lebih sederhana), hapus keduanya, lalu hitung determinan matriks $(n-1)\times (n-1)$ yang tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $K_4-e$ (derajat simpul $3,2,3,2$), hapus baris dan kolom ke-1 (derajat $3$); determinan matriks $3\times 3$ sisa bernilai tepat $8$, cocok dengan hasil hapus-kontraksi Bab 7B.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti menggunakan rumus Cauchy-Binet hanya dijelaskan secara konseptual (dirujuk ke Klee & Stamps, 2019).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan algoritme waktu polinomial ($O(n^3)$) yang jauh lebih cepat dari hapus-kontraksi eksponensial.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung determinan matriks $L(G)$ *penuh* ($n\times n$) yang pasti selalu bernilai $0$.</p>

  </details>

  <details>
  <summary><h3>C. Uji Validasi pada K_4 dan K_{2,3}</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan perhitungan determinan Laplacian tereduksi secara lengkap langkah demi langkah untuk memverifikasi rumus Cayley dan $K_{m,n}$. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Operasi baris elementer; pemanfaatan simetri blok matriks; pencocokan angka dengan Bab 6A dan Bab 7A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Determinan tereduksi $L(K_4)_{4,4}=\det\begin{pmatrix}3&-1&-1\\-1&3&-1\\-1&-1&3\end{pmatrix}=16$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ekspansi kofaktor atau eliminasi Gauss (ingat: menambah kelipatan baris ke baris lain tidak mengubah determinan) hingga berbentuk segitiga atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $L(K_4)_{4,4}$: jumlahkan baris $2$ dan $3$ ke baris $1$ menjadi $(1,1,1)$; eliminasi entri di bawah kolom $1$ untuk memperoleh determinan $1\cdot 4\cdot 4=16$.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh aritmetika dipilih menggunakan bilangan bulat kecil agar mudah diikuti manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung teorema aljabar linear dengan rumus kombinatorik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor pengali atau tanda minus saat menukar dua baris dalam eliminasi Gauss.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Graf Rumah dan Verifikasi Silang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan Kirchhoff pada graf rumah ($5$ simpul, $6$ sisi) sebagai uji silang terhadap rumus $pq-1=11$ dari Bab 7D. Rujukan: Klee & Stamps (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Pembentukan $L(\text{rumah})$ berukuran $5\times 5$; pemangkasan menjadi $4\times 4$; perhitungan determinan bertahap.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai akhir $\tau(\text{rumah})=11$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun simpul terurut sehingga blok segitiga berada berdekatan, hapus baris-kolom simpul berderajat $3$, lalu hitung determinan $4\times 4$ dengan ekspansi baris paling banyak nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil determinan $11$ cocok tepat dengan $\tau(\text{rumah})=4\cdot 3-1=11$ dari Bab 7D.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan langkah; untuk $n\ge 6$ pengguna disarankan memakai alat hitung matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kepercayaan pembaca melalui konsistensi dua jalur independen.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan tanda $-1$ pada satu entri matriks sehingga menghasilkan angka negatif atau jauh melenceng.</p>

  </details>

  <details>
  <summary><h3>E. Kelebihan dan Keterbatasan Praktis Teorema Kirchhoff</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kapan sebaiknya memakai rumus khusus, hapus-kontraksi, atau Kirchhoff sesuai ukuran dan bentuk graf. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Tabel keputusan: pohon/siklus/lengkap (rumus langsung), $n\le 5$ jarang (hapus-kontraksi), $n\ge 5$ padat atau umum (Kirchhoff).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kirchhoff: kompleksitas $O(n^3)$ melalui eliminasi Gauss; hapus-kontraksi naif: eksponensial dalam $|E|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dulu keberadaan simpul potong/jembatan untuk memecah blok, lalu pilih metode termurah untuk tiap blok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung $\tau(K_{10})=10^8$, tidak ada yang sanggup menjalankan hapus-kontraksi manual, tetapi Kirchhoff langsung memberi jawaban pasti.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penghitungan determinan berbobot atau metode *all-minors*.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok pencacahan pohon perentang (Bab 1–8) dan membuka blok penelusuran pohon berakar (Bab 9–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyusun determinan $7\times 7$ saat graf sebenarnya terdiri atas beberapa blok segitiga sederhana.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pohon Perentang Berakar, Aras, dan Orientasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjadi jembatan antara pohon perentang tak berarah dan algoritme penelusuran pohon (Bab 10–15) dengan menetapkan satu simpul sebagai akar sehingga muncul hierarki induk, anak, subpohon, aras, dan urutan anak kiri-kanan (Rosen, 2019; Knuth, 1997).</p>

  <details>
  <summary><h3>A. Mengakar Pohon Perentang pada Satu Simpul r</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana memilih satu simpul $r\in V(T)$ secara otomatis mengarahkan seluruh sisi pohon menjauh dari akar berdasarkan jarak unik. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Induksi orientasi dari $r$; perbedaan antara pohon bebas dan pohon berakar; banyaknya pilihan akar ($n$ pilihan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap sisi $uv\in E(T)$, orientasikan $u\to v$ jika $d_T(r,u)+1=d_T(r,v)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih simpul akar $r$, tempatkan di aras $0$, letakkan tetangga langsungnya di aras $1$, dan seterusnya mengikuti jarak unik $d_T(r,v)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pohon lintasan $1-2-3-4-5$ bila diakar pada simpul $3$ memiliki tinggi $2$ (dua cabang kiri-kanan), sedangkan bila diakar pada simpul $1$ memiliki tinggi $4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat dasar pohon berakar telah diperkenalkan di Buku 24; di sini fokusnya adalah penyiapan urutan traversal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat mutlak sebelum menjalankan praorder, in-order, atau pascaorder.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menjalankan *in-order* pada pohon bebas tanpa menetapkan akar dan urutan anak terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Induk, Anak, Saudara, Daun, dan Subpohon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyegarkan terminologi struktural yang dipakai berulang pada spesifikasi rekursif penelusuran pohon. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Induk (*parent*), anak (*child*), saudara (*sibling*), simpul dalam (*internal node*), daun (*leaf*), subpohon berakar di $u$ ($T_u$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap simpul $v\neq r$ mempunyai tepat satu induk; simpul tanpa anak adalah daun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca struktur hierarki dari atas ke bawah: $u$ disebut induk $v$ jika ada busur terarah $u\to v$; subpohon $T_u$ memuat $u$ dan seluruh keturunannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pohon biner `A(B(D,E), C(-,F))`: `A` akar, `B` dan `C` anak `A`, `D,E,F` daun, serta subpohon $T_B$ berisi `{B,D,E}`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang latihan hitung tinggi/kedalaman umum milik Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan seluruh pseudokode dan penjelasan rekursif Bab 10–13 bebas ambiguitas istilah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut akar berderajat $1$ pada pohon lintasan sebagai daun meski ia sedang dipilih sebagai akar.</p>

  </details>

  <details>
  <summary><h3>C. Pohon Terurut (Ordered Tree) dan Pohon Biner</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa urutan anak kiri ke kanan mutlak diperlukan agar hasil penelusuran bersifat unik dan dapat direkonstruksi. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Pohon terurut umum vs pohon biner (*left child*, *right child*); kasus satu anak pada pohon biner (anak kiri $\neq$ anak kanan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pohon biner, setiap simpul $u$ memiliki pasangan terurut $(\text{kiri}(u), \text{kanan}(u))$ dengan tiap komponen boleh kosong (`None`).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bedakan apakah satu anak tunggal berada di posisi kiri atau kanan saat menggambar pohon biner dan menyusun tabel anak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `A(B(D,E), C(-,F))`, simpul `C` tidak memiliki anak kiri tetapi memiliki anak kanan `F`; perbedaannya krusial bagi hasil *in-order*.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pohon penyeimbang (AVL/Red-Black) yang merupakan materi Struktur Data lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat khusus bagi Bab 11 (*in-order*) dan Bab 13 (rekonstruksi).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar anak tunggal tepat di tengah bawah induk sehingga tidak jelas kiri atau kanan.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Kebingungan dengan Graf Umum Berarah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempertegas bahwa tidak mungkin terdapat siklus kembali atau sisi silang di dalam sebuah pohon berakar. Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Ketiadaan sisi belakang (*back edge*) dan sisi silang (*cross edge*); akibatnya tidak diperlukan tanda `visited[]` saat menelusuri pohon murni.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap simpul dikunjungi masuk dan keluar tepat dari satu jalur unik dari akar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menelusuri *pohon*, cukup bergerak dari induk ke anak secara rekursif; hanya pada graf umum bersiklus (Buku 28) array penanda kunjungan menjadi wajib.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kita menambahkan satu sisi $D\text{–}F$ ke pohon `A(B(D,E), C(-,F))`, graf itu tidak lagi berupa pohon sehingga penelusuran rekursif polos dapat berputar selamanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengecualian struktur pohon dengan pointer balik ke induk (*parent pointer*) tetap bebas siklus jika hanya turun ke anak.</p>

  <h4>Keterkaitan</h4>
  <p>Mempertegas batas cakupan antara penelusuran pohon (Buku 25) dan BFS/DFS graf umum (Buku 28).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis aturan penelusuran pohon yang rumit dengan asumsi ada siklus.</p>

  </details>

  <details>
  <summary><h3>E. Representasi Tabel Anak untuk Audit Manual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan format tabel baku (`Simpul | Kiri | Kanan` atau `Simpul | Daftar Anak`) guna memverifikasi penelusuran tanpa salah baca gambar. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Daftar anak berurut; penanda `-` untuk posisi kosong; kemudahan pemetaan langsung ke rekursi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel `T[u] = (left, right)` untuk pohon biner.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menjalankan penelusuran pada gambar pohon besar, salin terlebih dahulu seluruh hubungan ke tabel anak agar tidak ada cabang miring yang tertukar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel pohon uji: `A:(B,C), B:(D,E), C:(-,F), D:(-,-), E:(-,-), F:(-,-)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Format difokuskan untuk keterbacaan manual dan audit akademik.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan konsisten pada seluruh contoh penelusuran di Bab 10–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda `-` pada posisi kosong `C:(-,F)` sehingga `F` salah terbaca sebagai anak kiri.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Mengakar Ulang Satu Pohon Perentang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan mengambil satu pohon perentang dari graf $C_5$ atau graf rumah, lalu mengakarnya pada dua simpul berbeda untuk membandingkan bentuk subpohon. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Penggambaran pohon berakar dari jarak $d(r,v)$; identifikasi induk-anak; pengamatan perubahan tinggi pohon.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Output berupa dua tabel anak berurut dari pohon bebas yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak dari akar baru ke semua simpul, urutkan per aras $0,1,2,\dots$, lalu hubungkan setiap simpul ke tetangga uniknya pada aras sebelumnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengakar pohon rumah pada simpul tengah `c` menghasilkan tinggi lebih kecil dibanding mengakarnya pada sudut jauh `a`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengoptimalkan pencarian *center* pohon secara algoritmik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup persiapan sebelum masuk tiga bab utama traversal (praorder, in-order, pascaorder).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah himpunan sisi pohon perentang saat melakukan proses pengakaran ulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Penelusuran Praorder (Preorder Traversal)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tuntas penelusuran praorder (Akar → Kiri → Kanan), struktur rekursifnya, maknanya bagi struktur hierarki dan daftar isi, serta contoh penelusuran terverifikasi (Knuth, 1997; Rosen, 2019).</p>

  <details>
  <summary><h3>A. Aturan Kunjungan Praorder: Akar-Kiri-Kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan praorder sebagai prosedur mengunjungi simpul akar terlebih dahulu, lalu menelusuri seluruh subpohon anak secara berurutan dari kiri ke kanan. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Urutan `Akar → Kiri → Kanan` (biner) atau `Akar → Anak_1 → Anak_2 → ... → Anak_k` (pohon terurut umum); sifat simpul pertama selalu akar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`Pre(T) = [r] + Pre(T_1) + Pre(T_2) + ... + Pre(T_k)`; basis `Pre(∅) = []`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Begitu memasuki simpul $u$, segera cetak/catat $u$. Selanjutnya panggil `Pre` untuk anak kiri hingga tuntas seluruh subpohonnya sebelum berpindah ke anak kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pohon biner `A(B(D,E), C(-,F))`, praorder menghasilkan urutan: `A, B, D, E, C, F`.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada urutan kunjungan simpul; penerapan tumpukan iteratif dibahas terpadu di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pola pertama dari tiga penelusuran klasik (bersama in-order Bab 11 dan pascaorder Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat ke `C` setelah `B` (mengunjungi per aras/BFS) alih-alih menuntaskan subpohon `D` dan `E` lebih dulu.</p>

  </details>

  <details>
  <summary><h3>B. Penelusuran Praorder pada Pohon Terurut Umum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas definisi praorder ke pohon berakar dengan jumlah anak tak terbatas (*rooted ordered tree*) seperti struktur folder dan menu aplikasi. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Loop atas seluruh daftar anak berurut; penulisan indentasi bertingkat (outline); kesesuaian dengan struktur daftar isi buku.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $u$ memiliki anak berurut $(v_1,\dots,v_d)$, maka `Pre(u) = [u] + Pre(v_1) + ... + Pre(v_d)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cetak nama simpul dengan indentasi sebesar kedalamannya, lalu lakukan rekursi pada anak pertama hingga anak terakhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Struktur menu `Beranda -> (Produk -> (Buku, Modul), Kontak)` dicetak dalam praorder menjadi: `Beranda, Produk, Buku, Modul, Kontak`.</p>

  <h4>Batas Cakupan</h4>
  <p>Berbeda dari in-order, praorder berlaku alami untuk pohon dengan derajat anak sembarang.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada kajian kasus struktur menu aplikasi di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira praorder hanya berlaku pada pohon biner.</p>

  </details>

  <details>
  <summary><h3>C. Ciri Khas dan Invarian Hasil Praorder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sifat struktural utama barisan praorder: setiap subpohon $T_u$ menempati satu blok bersambung (*contiguous subarray*) yang diawali oleh $u$. Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Posisi akar di indeks pertama; blok bersambung anak-anak; kegunaan untuk menyalin (*cloning*) pohon.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam `Pre(T)`, elemen pertama adalah $r$, diikuti utuh seluruh `Pre(T_kiri)`, lalu utuh seluruh `Pre(T_kanan)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memeriksa kebenaran hasil praorder, pastikan tidak ada simpul di luar subpohon `B` yang terselip di antara anggota `{B, D, E}`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `A, B, D, E, C, F`: blok `A` = seluruhnya; blok `B` = `[B, D, E]`; blok `C` = `[C, F]`.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak cukup sendirian untuk merekonstruksi pohon biner tanpa batas struktur atau in-order (Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemotongan indeks pada algoritme rekonstruksi Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap elemen terakhir praorder selalu daun paling kanan (benar bila ada simpul, tetapi daun tersebut bisa berasal dari subpohon kiri bila anak kanan kosong).</p>

  </details>

  <details>
  <summary><h3>D. Waktu Jalan dan Biaya Ruang Rekursi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kompleksitas waktu $O(n)$ dan ruang tumpukan panggilan $O(h)$ pada penelusuran praorder pohon berorde $n$ dan tinggi $h$. Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Setiap simpul dikunjungi tepat sekali; setiap sisi dilewati paling banyak dua kali (turun dan kembali); kasus terburuk $h=n-1$ (lintasan) vs terbaik $h=\lfloor\log_2 n\rfloor$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu: $\Theta(n)$; Ruang tumpukan rekursi: $O(h)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung banyak pemanggilan fungsi rekursif (tepat $n$ panggilan untuk simpul nyata) dan kedalaman maksimum tumpukan panggilan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pohon biner miring kanan $1000$ simpul, kedalaman rekursi mencapai $1000$; pada pohon seimbang $1023$ simpul, kedalaman hanya $10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kompleksitas serupa juga berlaku bagi in-order dan pascaorder.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi alasan efisiensi sebelum masuk variasi iteratif Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut kompleksitas waktu penelusuran pohon adalah $O(n^2)$ karena bingung dengan pemanggilan berulang subpohon.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Pelacakan Praorder dan Penulisan Indentasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan mengubah tiga pohon terurut/biner menjadi barisan praorder sekaligus representasi daftar bertingkat (*outline*). Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Pohon biner tidak lengkap; pohon folder $8$ simpul; pemeriksaan blok kontigu tiap subpohon.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Output berupa daftar urutan simpul dan versi berindentasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tandai batas subpohon dengan tanda kurung `[B D E]` saat memeriksa ulang hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan praorder dari pohon `R(A(X,Y), B(Z), C)` dan verifikasi blok `A`, `B`, `C` tidak saling bertumpang tindih.</p>

  <h4>Batas Cakupan</h4>
  <p>Semua latihan tetap pada pohon berakar bebas siklus.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup penelusuran praorder sebelum beralih ke penelusuran in-order di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan simpul dalam yang hanya punya satu anak ke hasil keluaran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Penelusuran In-order (Inorder Traversal)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas penelusuran in-order (Kiri → Akar → Kanan) yang secara khas didefinisikan untuk pohon biner, perannya pada pohon pencarian biner (BST) untuk menghasilkan urutan terurut, serta konvensi perluasannya ke pohon terurut umum (Knuth, 1997; Cormen et al., 2022).</p>

  <details>
  <summary><h3>A. Aturan Kunjungan In-order: Kiri-Akar-Kanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan in-order pada pohon biner: telusuri subpohon kiri sampai tuntas, kunjungi akar, lalu telusuri subpohon kanan sampai tuntas. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Urutan `Kiri → Akar → Kanan`; keharusan membedakan anak kiri dan anak kanan; perilaku saat salah satu anak kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`In(T) = In(T_kiri) + [r] + In(T_kanan)`; basis `In(∅) = []`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan mencetak simpul $u$ saat pertama kali tiba. Turun terlebih dahulu sejauh mungkin ke anak kiri; cetak $u$ tepat setelah kembali dari subpohon kiri, lalu turun ke subpohon kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pohon biner `A(B(D,E), C(-,F))`, in-order menghasilkan urutan: `D, B, E, A, C, F`. Perhatikan `C` dicetak sebelum `F` karena `F` adalah anak *kanan* `C`.</p>

  <h4>Batas Cakupan</h4>
  <p>Utamanya didefinisikan untuk pohon biner; konvensi pohon $k$-er umum disebut singkat di Bab 11C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi praorder Bab 10 sebelum masuk pascaorder Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak `F` sebelum `C` karena lupa memeriksa apakah `F` terletak di cabang kiri atau kanan dari `C`.</p>

  </details>

  <details>
  <summary><h3>B. Properti Pengurutan pada Pohon Pencarian Biner (BST)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa penelusuran in-order pada *Binary Search Tree* selalu menghasilkan barisan kunci terurut menaik tanpa pengurutan tambahan. Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Invarian BST (kunci kiri lebih kecil dari akar, kunci kanan lebih besar dari akar); bukti induktif terurutnya hasil `In(T)`; waktu linear $O(n)$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap simpul memenuhi $\text{kunci}(T_{\text{kiri}})\le \text{kunci}(r)\le \text{kunci}(T_{\text{kanan}})$, maka `In(T)` terurut tak menurun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memvalidasi apakah suatu pohon biner adalah BST sah, jalankan in-order dan periksa apakah seluruh barisan keluaran strictly/non-decreasing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>BST dengan akar `50`, kiri `30(20,40)`, kanan `70(60,80)` menghasilkan in-order `20, 30, 40, 50, 60, 70, 80` (terurut sempurna).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas operasi sisip/hapus/rotasi BST yang merupakan materi Struktur Data.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan aplikasi paling populer penelusuran in-order dalam ilmu komputer.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira praorder atau pascaorder pada BST juga menghasilkan urutan terurut.</p>

  </details>

  <details>
  <summary><h3>C. In-order pada Pohon Terurut Umum (Konvensi Anak Pertama)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa in-order tidak sealami praorder/pascaorder pada pohon beranak lebih dari dua, serta konvensi Rosen (2019): anak pertama, akar, lalu sisa anak. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Ketidakambiguan pada pohon biner vs perlunya kesepakatan di pohon umum; konvensi `T_1 → r → T_2 → ... → T_k`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`In(r) = In(T_1) + [r] + In(T_2) + ... + In(T_k)` (bila $r$ mempunyai minimal satu anak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan konvensi yang dipakai di awal jawaban setiap kali soal meminta in-order pada pohon non-biner.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pohon umum `R(A, B, C)` dengan ketiga anak berupa daun, konvensi Rosen menghasilkan `A, R, B, C`.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada sisa buku, fokus in-order tetap pada pohon biner terurut.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah salah tafsir bila pembaca menemui soal konvensi berbeda di buku teks lain.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus biner pada pohon beranak tiga tanpa menuliskan konvensi pemisahan anak kiri dan kanan.</p>

  </details>

  <details>
  <summary><h3>D. Ciri Blok Kontigu dan Posisi Pemisah Akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sifat penting barisan in-order: akar $r$ membagi barisan menjadi dua blok kiri dan kanan yang terpisah penuh. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Semua simpul di sebelah kiri $r$ dalam `In(T)` pasti berasal dari $T_{\text{kiri}}$; semua di sebelah kanan pasti dari $T_{\text{kanan}}$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`In(T) = [seluruh simpul T_kiri] + [r] + [seluruh simpul T_kanan]`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan posisi $r$ dalam `In(T)` sebagai pisau pemotong untuk menghitung jumlah tepat simpul di subpohon kiri dan subpohon kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `D, B, E, A, C, F`, melihat akar `A` langsung membelah subpohon kiri `{D, B, E}` ($3$ simpul) dan subpohon kanan `{C, F}` ($2$ simpul).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat ini mengasumsikan seluruh label simpul pohon bersifat unik (berbeda satu sama lain).</p>

  <h4>Keterkaitan</h4>
  <p>menjadi landasan algoritme rekonstruksi pohon biner di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa label duplikat dapat merusak ketunggalan pemotongan posisi akar pada in-order.</p>

  </details>

  <details>
  <summary><h3>E. Latihan In-order pada Pohon Biner Tak Seimbang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan melacak in-order pada pohon biner miring kiri, miring kanan, dan penuh untuk memantapkan kepekaan arah cabang. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga pohon biner berorde $6$–$8$; verifikasi sifat pemisah akar; pemeriksaan panjang keluaran sama dengan $n$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel hasil memuat pohon, praorder pembanding, dan in-order.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri penanda titik kecil (bayangan) di tengah bawah setiap simpul: in-order mencetak simpul tepat saat garis penelusuran menyentuh sisi *bawah* simpul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pohon biner miring kanan `1(-, 2(-, 3(-, 4)))`, hasil in-order adalah `1, 2, 3, 4` (identik dengan praorder).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan duplikasi label simpul.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan tiga arah bersama pascaorder di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pohon dengan bentuk miring berbeda selalu menghasilkan in-order yang berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Penelusuran Pascaorder (Postorder Traversal)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penelusuran pascaorder (Kiri → Kanan → Akar) yang mengunjungi seluruh keturunan sebelum induknya, menjadikannya pilihan ideal untuk penghitungan agregat dari bawah ke atas, ukuran direktori, dan evaluasi ekspresi (Knuth, 1997; Rosen, 2019).</p>

  <details>
  <summary><h3>A. Aturan Kunjungan Pascaorder: Kiri-Kanan-Akar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan pascaorder sebagai prosedur menyelesaikan seluruh subpohon anak dari kiri ke kanan sebelum mengunjungi simpul akar. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Urutan `Kiri → Kanan → Akar` (biner) atau `Anak_1 → ... → Anak_k → Akar` (pohon umum); sifat simpul terakhir selalu akar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`Post(T) = Post(T_1) + Post(T_2) + ... + Post(T_k) + [r]`; basis `Post(∅) = []`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda pencetakan simpul $u$ hingga seluruh pemanggilan rekursif anak-anaknya selesai dan kembali ke $u$, barulah cetak $u$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pohon biner `A(B(D,E), C(-,F))`, pascaorder menghasilkan urutan: `D, E, B, F, C, A`.</p>

  <h4>Batas Cakupan</h4>
  <p>Penelusuran iteratif pascaorder dua tumpukan dibahas khusus di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup trio penelusuran dasar (Bab 10, 11, 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak `A` di tengah atau lupa memproses anak kanan `F` sebelum induknya `C`.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Pascaorder Alami untuk Operasi Bottom-Up</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kasus penggunaan praktis di mana nilai simpul induk bergantung pada hasil hitung seluruh anak-anaknya. Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung ukuran total folder (*du*); menghapus struktur pohon di memori (*free*); menghitung tinggi dan banyak simpul tiap subpohon.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh agregasi: $\text{ukuran}(u)=\text{size}(u)+\sum_{v\in\text{anak}(u)}\text{ukuran}(v)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat setiap anak selesai dihitung nilainya terlebih dahulu, cukup jumlahkan seluruh nilai anak ke simpul induk tanpa kunjungan ulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Folder `Dokumen` berisi `Tesis(10 MB)` dan `Data(25 MB)`: pascaorder mengunjungi `Tesis`, `Data`, lalu menjumlahkan `Dokumen = 35 MB`.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada logika dependensi urutan kunjungan, bukan sintaks sistem operasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi evaluasi pohon ekspresi aritmetika di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai praorder untuk menghapus simpul induk dari memori terlebih dahulu sehingga kehilangan alamat anak-anaknya.</p>

  </details>

  <details>
  <summary><h3>C. Ciri Khas dan Invarian Hasil Pascaorder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa dalam `Post(T)`, seluruh subpohon $T_u$ menempati blok bersambung yang **diakhiri** oleh $u$, dan elemen paling akhir selalu akar utama $r$. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Posisi akar di ujung kanan; pemisahan blok `Post(T_kiri)` dan `Post(T_kanan)` sebelum $r$; simetri cermin terhadap praorder.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`Post(T) = Post(T_kiri) + Post(T_kanan) + [r]`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang jawaban pascaorder dengan memverifikasi tiga hal: (1) panjang $=n$, (2) simpul terakhir $=r$, (3) setiap induk muncul *setelah* seluruh keturunannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `D, E, B, F, C, A`: `A` paling akhir; blok kiri `[D, E, B]` diakhiri `B`; blok kanan `[F, C]` diakhiri `C`.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengamatan simetri cermin (`Post` adalah kebalikan dari `Akar-Kanan-Kiri`) sangat membantu saat membangun versi iteratif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan utama in-order untuk rekonstruksi pohon biner di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `D, E, F, B, C, A` yang melanggar sifat blok bersambung subpohon `B`.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Ringkas Praorder, In-order, dan Pascaorder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan satu tabel rujukan cepat yang membandingkan posisi akar, urutan anak, posisi blok, dan kegunaan utama ketiga traversal. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Posisi akar (awal / tengah / akhir); contoh seragam pada `A(B(D,E), C(-,F))`; metode titik sentuh (Euler tour: kiri / bawah / kanan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pra: `A B D E C F`; In: `D B E A C F`; Pasca: `D E B F C A`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bayangkan berjalan mengelilingi tepi luar pohon dari akar berlawanan arah jarum jam: cetak saat lewat **kiri** simpul (praorder), **bawah** (in-order), atau **kanan** (pascaorder).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Teknik keliling tepi luar (*Euler tour visual*) pada `A(B(D,E), C(-,F))` dalam satu lintasan langsung mengeluarkan ketiga barisan sekaligus tanpa salah satu pun.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan: metode *Euler tour visual* pada pohon tidak terkait dengan sirkuit Euler graf umum di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan alat verifikasi cepat bagi Bab 13, 14, dan 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara penelusuran pascaorder (`D,E,B,F,C,A`) dengan praorder terbalik (`F,C,E,D,B,A`).</p>

  </details>

  <details>
  <summary><h3>E. Latihan Pascaorder dan Hitung Agregat Subpohon</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan menjalankan pascaorder sambil menghitung dua nilai agregat sekaligus (jumlah daun dan tinggi setiap simpul). Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Pohon folder $7$ simpul; pohon biner $6$ simpul; cek posisi induk selalu di kanan anak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel jejak pascaorder berisi: simpul, tinggi $h(u)$, dan banyak simpul $|T_u|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan nilai agregat daun terlebih dahulu ($h=0$, $|T|=1$), lalu naik satu tingkat mengikuti urutan pascaorder.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `A(B(D,E), C(-,F))`, diperoleh urutan pascaorder dengan ukuran subpohon: `D(1), E(1), B(3), F(1), C(2), A(6)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh label simpul berbeda agar urutan mudah diaudit.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup trio penelusuran sebelum memasuki teknik rekonstruksi pohon biner di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ukuran subpohon hanya dari anak langsung tanpa menyertakan cucu dan simpul itu sendiri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Rekonstruksi Pohon Biner dari Pasangan Penelusuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan algoritme rekursif memulihkan pohon biner unik dari pasangan `Praorder + In-order` maupun `Pascaorder + In-order`, serta membuktikan dengan contoh penyangkal mengapa `Praorder + Pascaorder` saja tidak selalu unik (Knuth, 1997; Rosen, 2019).</p>

  <details>
  <summary><h3>A. Syarat Label Unik dan Mengapa Satu Barisan Tidak Cukup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan dengan contoh sederhana bahwa satu barisan penelusuran saja (misal praorder `A, B`) dapat berasal dari beberapa pohon biner berbeda. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Dua pohon untuk `Pre = [A, B]` (`B` kiri `A` vs `B` kanan `A`); pentingnya label simpul unik untuk pemecahan in-order.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hanya diberikan `Pre(T)` tanpa `In(T)` maupun penanda posisi kosong (`null`), pohon biner berorde $n\ge 2$ tidak tunggal (sebanyak bilangan Catalan $C_n$!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menyangkal ketunggalan, cukup gambar dua pohon biner berlabel berbeda yang sama-sama menghasilkan barisan masukan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Barisan `Pre = [A, B]` dapat berasal dari `A(B, -)` maupun `A(-, B)`; kedua pohon ini memiliki `In` berbeda (`[B, A]` vs `[A, B]`).</p>

  <h4>Batas Cakupan</h4>
  <p>Bilangan Catalan hanya disebut singkat sebagai konteks banyak pohon biner.</p>

  <h4>Keterkaitan</h4>
  <p>Membangun motivasi di balik pasangan penelusuran Bab 13B–13C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira *satu* barisan in-order saja sudah cukup karena sifat pengurutan BST (padahal banyak BST berbeda berbagi in-order yang sama).</p>

  </details>

  <details>
  <summary><h3>B. Algoritme Rekonstruksi dari Praorder + In-order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan langkah rekursif memulihkan pohon biner unik dari pasangan `Pre` dan `In` dengan label unik. Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Elemen pertama `Pre` = akar $r$; cari $r$ di `In` untuk membelah `In_kiri` ($s$ elemen) dan `In_kanan`; potong $s$ elemen berikutnya di `Pre` sebagai `Pre_kiri`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $|\text{In}_{\text{kiri}}|=s$, maka `Pre_kiri = Pre[1 : 1+s]` dan `Pre_kanan = Pre[1+s :]`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil elemen pertama `Pre` sebagai akar $r$. 2) Temukan indeks $r$ di `In` untuk memisahkan `In_kiri` dan `In_kanan`. 3) Potong `Pre` sesuai panjang `In_kiri`. 4) Rekursi untuk anak kiri dan anak kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari `Pre = [A,B,D,E,C,F]` dan `In = [D,B,E,A,C,F]`: akar `A` membelah `In` menjadi kiri `[D,B,E]` ($3$) dan kanan `[C,F]` ($2$). Maka `Pre_kiri=[B,D,E]` dan `Pre_kanan=[C,F]`, tepat memulihkan `A(B(D,E), C(-,F))`.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pohon biner dengan seluruh label simpul berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi algoritme rekonstruksi paling populer dalam teori pohon dan wawancara algoritme.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah memotong panjang `Pre_kiri` (mengira pembagian di `Pre` dilakukan dengan mencari nilai `A` alih-alih menghitung panjang `In_kiri`).</p>

  </details>

  <details>
  <summary><h3>C. Algoritme Rekonstruksi dari Pascaorder + In-order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengadaptasi teknik yang sama untuk pasangan `Post` dan `In`: elemen *terakhir* `Post` adalah akar $r$. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Elemen terakhir `Post` = akar $r$; belah `In` di $r$ menjadi `In_kiri` ($s$ elemen) dan `In_kanan`; ambil $s$ elemen pertama `Post` sebagai `Post_kiri`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`Post_kiri = Post[0 : s]` dan `Post_kanan = Post[s : -1]`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil elemen terakhir `Post` sebagai akar $r$. 2) Belah `In` di $r$ menjadi kiri ($s$) dan kanan. 3) Potong $s$ elemen pertama `Post` untuk kiri, sisanya (kecuali $r$) untuk kanan. 4) Rekursi hingga kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari `Post = [D,E,B,F,C,A]` dan `In = [D,B,E,A,C,F]`: akar `A` membelah `In` menjadi $3$ kiri (`[D,B,E]`) dan $2$ kanan (`[C,F]`). Potong `Post`: kiri `[D,E,B]`, kanan `[F,C]`.</p>

  <h4>Batas Cakupan</h4>
  <p>Selalu lakukan uji balik dengan menjalankan `Post` dan `In` pada pohon hasil rekonstruksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi simetri cermin dengan Bab 13B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuang elemen terakhir (akar $r$) dari `Post_kanan` sehingga memicu rekursi tak berujung.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa Praorder + Pascaorder Tidak Selalu Unik?</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pasangan `Pre + Post` gagal membedakan anak tunggal kiri versus anak tunggal kanan pada pohon biner umum. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Contoh penyangkal terkecil `Pre = [A, B]`, `Post = [B, A]`; pengecualian unik ketika pohon bersifat **penuh/murni** (*full binary tree*, setiap simpul punya $0$ atau $2$ anak).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua pohon berbeda `A(B, -)` dan `A(-, B)` sama-sama menghasilkan `Pre=[A,B]` dan `Post=[B,A]`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika soal meminta pohon *biner penuh*, `Pre[1]` adalah akar subpohon kiri yang pasti ada, sehingga lokasinya di `Post` memisahkan blok kiri dan kanan secara unik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `Pre = [A, B, C]` dan `Post = [B, C, A]`, jika disyaratkan pohon biner penuh, `A` wajib punya dua anak `B` dan `C` sehingga pohonnya tunggal.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan secara jernih syarat tambahan 'full binary tree' agar pembaca tidak terjebak klaim terlalu kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Menajamkan pemahaman mengapa peran in-order sangat istimewa.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan `Pre + Post` selalu unik atau sebaliknya selalu gagal tanpa menyebut pengecualian pohon biner penuh.</p>

  </details>

  <details>
  <summary><h3>E. Validasi Pasangan Barisan yang Tidak Konsisten</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajarkan cara mendeteksi pasangan `Pre + In` palsu (tidak ada pohon biner mana pun yang menghasilkan kedua barisan sekaligus). Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Ketidakcocokan himpunan simpul antara `Pre_kiri` dan `In_kiri`; perbedaan panjang barisan; elemen duplikat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat konsistensi rekursif: himpunan elemen `Pre_kiri` wajib persis sama dengan himpunan elemen `In_kiri`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Di setiap langkah pemotongan rekursif, bandingkan `set(Pre_kiri) == set(In_kiri)` dan `set(Pre_kanan) == set(In_kanan)`. Bila tidak sama, segera laporkan pasangan tidak valid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pasangan `Pre = [A, B, C]` dan `In = [C, B, A]` sah (`A(B(C,-),-)`), tetapi `Pre = [A, B, C]` dan `In = [B, C, A]`? Cek: akar `A`, kiri `[B,C]`, valid (`A(B(-,C),-)`). Sementara `Pre = [A, B, C]` dan `In = [C, A, B]` gagal karena `Pre_kiri=[B]` berbeda dengan `In_kiri=[C]`.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada verifikasi konsistensi manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindarkan pembaca memaksa menggambar pohon dari data soal yang salah ketik.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa kesesuaian himpunan anggota `Pre_kiri` dan `In_kiri` saat memotong barisan.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Rekonstruksi Berdampingan dan Uji Balik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan dua kasus `Pre+In`, dua kasus `Post+In`, dan satu kasus audit pasangan tak valid beserta verifikasi akhir. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Pohon $6$–$8$ simpul; langkah pemotongan tertulis eksplisit; gambar/tabel anak hasil; uji balik seluruh barisan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format langkah: `Akar | In_kiri / In_kanan | Pre_kiri / Pre_kanan`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tutup setiap latihan rekonstruksi dengan membaca ulang `Pre`/`In`/`Post` dari pohon hasil Anda dan mencocokkannya satu per satu dengan soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rekonstruksi pohon dari `Pre = [M, N, P, Q, R, S]` dan `In = [P, N, Q, M, R, S]`, lalu verifikasi hasilnya dengan pascaorder `[P, Q, N, S, R, M]`.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh label berupa huruf berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan penerapan pada pohon ekspresi di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan tabel anak tanpa melakukan uji balik ke barisan soal asal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Penelusuran pada Pohon Ekspresi dan Notasi Aritmetika</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaitkan ketiga penelusuran pohon secara langsung dengan tiga notasi ekspresi aritmetika klasik: praorder → prefiks (Polandia), in-order → infiks (berkurung penuh), dan pascaorder → posfiks (Polandia terbalik / RPN) (Rosen, 2019; Knuth, 1997).</p>

  <details>
  <summary><h3>A. Membangun Pohon Ekspresi dari Rumus Aritmetika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengajarkan cara mengubah ekspresi biner berkurung menjadi pohon berakar dengan operator pada simpul dalam dan operan (angka/variabel) pada daun. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Simpul dalam = operator (`+`, `-`, `*`, `/`, `^`); daun = operan; prioritas operator menentukan siapa yang lebih dekat ke daun.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operator dievaluasi paling akhir menjadi akar utama; operator berprioritas tinggi turun lebih dalam ke bawah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Temukan operator terakhir yang dievaluasi (paling luar dan prioritas terendah) sebagai akar, letakkan ekspresi kirinya sebagai subpohon kiri, ekspresi kanannya sebagai subpohon kanan, dan ulangi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ekspresi `(3 + 4) * (5 - 2)` memiliki akar `*`, anak kiri `+(3, 4)`, dan anak kanan `-(5, 2)`.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada operator biner standar tanpa fungsi majemuk atau operator uner rumit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penerjemahan tiga notasi di Bab 14B–14D.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan tanda `+` sebagai akar untuk `(3 + 4) * (5 - 2)` padahal tanda kurung memaksa `*` dievaluasi terakhir.</p>

  </details>

  <details>
  <summary><h3>B. Praorder -> Notasi Prefiks (Polandia)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa membaca pohon ekspresi dalam praorder menghasilkan notasi prefiks yang bebas tanda kurung dan tidak ambigu. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Operator mendahului kedua operannya; cara mengevaluasi prefiks dari kanan ke kiri memakai tumpukan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk `(3 + 4) * (5 - 2)`: prefiks adalah `* + 3 4 - 5 2`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan praorder pada pohon ekspresi tanpa menulis tanda kurung apa pun; untuk evaluasi manual, pindai dari kanan ke kiri sambil menyimpan angka ke tumpukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi `* + 3 4 - 5 2` dari kanan: push `2`, push `5`, `-` → `5 - 2 = 3`; push `4`, push `3`, `+` → `3 + 4 = 7`; `*` → `7 * 3 = 21`.</p>

  <h4>Batas Cakupan</h4>
  <p>Ingat urutan pengurangan/pembagian saat memindai dari kanan: elemen *pertama* yang di-pop menjadi operan kiri.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan nyata praorder pada perancangan bahasa seperti Lisp.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik urutan operan pada pengurangan (`2 - 5 = -3`) saat mengevaluasi prefiks dari kanan.</p>

  </details>

  <details>
  <summary><h3>C. Pascaorder -> Notasi Posfiks (RPN)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa membaca pohon ekspresi dalam pascaorder menghasilkan notasi posfiks (*Reverse Polish Notation*) yang menjadi dasar kalkulator HP dan mesin tumpukan. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Operator mengikuti kedua operannya; evaluasi kiri ke kanan memakai tumpukan; ketiadaan kebutuhan tanda kurung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk `(3 + 4) * (5 - 2)`: posfiks adalah `3 4 + 5 2 - *`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pindai ekspresi posfiks dari kiri ke kanan: jika angka, dorong ke tumpukan; jika operator, ambil dua angka teratas (`kanan = pop()`, `kiri = pop()`), hitung `kiri op kanan`, lalu dorong kembali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi `3 4 + 5 2 - *`: `3,4,+ → 7`; `5,2,- → 3`; `7,3,* → 21`. Latihan: evaluasi `8 2 3 * + 4 -`.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi semua operator bersifat biner sehingga aritas selalu $2$.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan aplikasi paling klasik dari penelusuran pascaorder Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis `kiri = pop()` lebih dulu lalu `kanan = pop()`, yang membalik hasil pada operator tak komutatif `-` dan `/`.</p>

  </details>

  <details>
  <summary><h3>D. In-order -> Notasi Infiks dan Perlunya Tanda Kurung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa in-order polos tanpa tanda kurung dapat menjadi ambigu serta aturan mencetak tanda kurung penuh (*fully parenthesized infix*). Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>In-order polos dari `(3 + 4) * (5 - 2)` tampak seperti `3 + 4 * 5 - 2` (nilai $21$ vs $3 + 20 - 2 = 21$ kebetulan sama, tetapi `(3 + 4) * 5` vs `3 + 4 * 5` berbeda: $35$ vs $23$!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan cetak: sebelum `In(T_kiri)` cetak `(`, dan sesudah `In(T_kanan)` cetak `)` untuk setiap simpul operator dalam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sisipkan tanda kurung buka saat turun ke subpohon kiri simpul operator dan tanda kurung tutup tepat setelah kembali dari subpohon kanannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan aturan berkurung penuh, pohon ekspresi dari `(3 + 4) * (5 - 2)` menghasilkan `((3 + 4) * (5 - 2))` yang mempertahankan struktur asli.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas penyederhanaan tanda kurung minimal berbasis tabel prioritas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keterkaitan tiga traversal terhadap notasi ekspresi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda kurung saat membaca kembali in-order sehingga mengubah makna perhitungan operator.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Konversi Tiga Notasi dan Evaluasi Tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan mengubah ekspresi infiks ke pohon, menuliskan prefiks/posfiks, lalu mengevaluasi keduanya menggunakan tabel tumpukan. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga ekspresi aritmetika dengan kombinasi `+`, `-`, `*`, `/`; verifikasi nilai ketiga bentuk selalu identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel evaluasi: `Token | Aksi | Isi Tumpukan`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cocokkan hasil evaluasi prefiks dan posfiks terhadap nilai asli ekspresi infiks untuk menangkap kesalahan urutan operan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konversikan `((9 - 3) / 2) + (4 * 5)` ke pohon ekspresi, prefiks `+ / - 9 3 2 * 4 5`, posfiks `9 3 - 2 / 4 5 * +`, dan pastikan ketiganya bernilai $23$.</p>

  <h4>Batas Cakupan</h4>
  <p>Operan dibatasi bilangan bulat sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan penelusuran berbasis tumpukan eksplisit di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak menjaga urutan operan `kiri / kanan` saat mengevaluasi pembagian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Penelusuran Iteratif Berbasis Tumpukan dan Tabel Jejak</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah rekursi penelusuran pohon menjadi algoritme iteratif eksplisit memakai struktur data tumpukan (stack) serta mengajarkan format tabel jejak agar pembaca dapat menelusuri pohon besar secara akurat tanpa salah lompat (Knuth, 1997; Cormen et al., 2022).</p>

  <details>
  <summary><h3>A. Mengapa Perlu Versi Iteratif (Tumpukan Eksplisit)?</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan satu-ke-satu antara tumpukan panggilan sistem pada rekursi dan struktur data tumpukan manual saat mencegah *stack overflow*. Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Keterbatasan kedalaman rekursi sistem pada pohon miring dalam; prinsip LIFO (*Last-In, First-Out*); simulasi status kunjungan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Memori tetap $O(h)$ namun dialokasikan di memori heap (bukan call stack sistem terbatas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali algoritme rekursif memanggil dirinya sendiri untuk anak kanan atau kiri, kita cukup mendorong pointer simpul tersebut ke tumpukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pohon lintasan $100.000$ simpul, rekursi bawaan banyak bahasa gagal (*RecursionError*), sedangkan loop iteratif bertumpukan selesai mulus.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konsep algoritme independen bahasa pemrograman.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan implementasi iteratif Bab 15B–15D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan antrean FIFO (queue) alih-alih tumpukan LIFO (stack) yang justru mengubah traversal menjadi penelusuran per aras (BFS).</p>

  </details>

  <details>
  <summary><h3>B. Praorder Iteratif (Dorong Kanan Lebih Dulu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan prosedur praorder iteratif ringkas satu tumpukan dengan trik mendorong anak kanan lebih dulu agar anak kiri keluar pertama. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Inisialisasi `stack = [root]`; pop simpul $u$; cetak $u$; dorong `kanan(u)` lalu `kiri(u)` jika tidak kosong.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan LIFO menjamin anak kiri berada di puncak tumpukan dan langsung diproses berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selama tumpukan tidak kosong: ambil puncak $u$, catat $u$ ke keluaran, dorong `kanan(u)` (jika ada), lalu dorong `kiri(u)` (jika ada).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `A(B(D,E), C(-,F))`: pop `A` (push `C, B`) → pop `B` (push `E, D`) → pop `D` → pop `E` → pop `C` (push `F`) → pop `F`. Hasil: `A, B, D, E, C, F`.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika `root` kosong, kembalikan daftar kosong tanpa memproses.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi hasil praorder Bab 10 melalui tabel jejak deterministik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendorong anak kiri terlebih dahulu lalu anak kanan, yang justru menghasilkan urutan `Akar-Kanan-Kiri`.</p>

  </details>

  <details>
  <summary><h3>C. In-order Iteratif dengan Penunjuk Berjalan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan algoritme in-order iteratif memakai satu tumpukan dan satu penunjuk `curr` yang selalu menyelam ke cabang paling kiri terlebih dahulu. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Loop dalam menyelam kiri sambil mendorong ke tumpukan; pop dan cetak; geser `curr` ke anak kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi lanjut: `while curr is not None or stack:`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selama `curr` tidak kosong, dorong `curr` ke tumpukan dan set `curr = kiri(curr)`. Jika `curr` kosong, pop puncak $u$, cetak $u$, lalu set `curr = kanan(u)`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `A(B(D,E), C(-,F))`: selam `A,B,D` → pop `D` → pop `B` (ke `E`) → push/pop `E` → pop `A` (ke `C`) → push/pop `C` (ke `F`) → push/pop `F`. Hasil: `D, B, E, A, C, F`.</p>

  <h4>Batas Cakupan</h4>
  <p>Jauh lebih tahan salah daripada menandai simpul secara manual di gambar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara operasional bagaimana mesin mengeksekusi penelusuran kiri-akar-kanan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan loop saat tumpukan kosong padahal `curr` masih menunjuk ke subpohon kanan akar.</p>

  </details>

  <details>
  <summary><h3>D. Pascaorder Iteratif dengan Dua Tumpukan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan trik paling bersih untuk pascaorder iteratif: jalankan modifikasi praorder (`Akar-Kanan-Kiri`) ke tumpukan kedua `S2`, lalu keluarkan seluruh isi `S2`. Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Pengamatan bahwa kebalikan dari `Akar-Kanan-Kiri` persis sama dengan `Kiri-Kanan-Akar`; perbandingan dengan metode satu tumpukan + penanda `last_visited`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`Post(T) = reverse([Akar, Kanan, Kiri])`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan `S1` (dorong `kiri` dulu lalu `kanan`): tiap kali pop $u$ dari `S1`, dorong $u$ ke `S2`. Setelah `S1` kosong, pop semua elemen dari `S2` sebagai urutan pascaorder akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada `A(B(D,E), C(-,F))`: `S2` terisi `[A, C, F, B, E, D]`; membalik `S2` memberi `[D, E, B, F, C, A]` (tepat sama dengan Bab 12A).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode dua tumpukan memerlukan ruang $O(n)$ (bukan $O(h)$), tetapi sangat minim risiko salah logika saat penelusuran manual.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ketiga traversal iteratif dengan cara yang mudah dihafal dan diaudit.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan keluaran `S2` sehingga yang tertulis adalah `Akar-Kanan-Kiri`.</p>

  </details>

  <details>
  <summary><h3>E. Format Tabel Jejak dan Latihan Audit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberi format baku tabel penelusuran tumpukan (`Langkah | Pop | Keluaran | Isi Tumpukan`) untuk mengaudit hasil eksekusi manual maupun kode program. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Pencatatan puncak tumpukan konsisten (kiri=bawah, kanan=puncak); pemeriksaan panjang akhir keluaran $=n$; satu soal pelacakan tiap jenis traversal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan konsistensi: setiap simpul di pohon harus masuk ke tumpukan tepat sekali dan keluar tepat sekali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kondisi awal tumpukan di baris $0$, perbarui kolom keluaran dan tumpukan di setiap iterasi, dan hitung banyak baris pop wajib sama dengan $n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan: buat tabel jejak in-order iteratif pada pohon `M(K(J,L), N(-,P))` dan verifikasi hasilnya terurut `[J, K, L, M, N, P]`.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada audit penelusuran pohon tanpa memasuki kode spesifik bahasa.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok teori penelusuran sebelum memasuki bab kesalahan umum di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus elemen dari bagian *bawah* tumpukan saat tidak sengaja menggambar tumpukan sebagai antrean.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Pohon Perentang dan Penelusuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghimpun seluruh kekeliruan yang paling sering muncul baik pada pohon perentang (pencacahan, kontraksi, siklus dasar) maupun pada penelusuran pohon (arah anak, rekonstruksi, tumpukan) dalam format pasangan salah versus perbaikan.</p>

  <details>
  <summary><h3>A. Salah Mengenali Pohon Perentang dan Hutan Perentang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit klaim keliru seperti menganggap subgraf $n-1$ sisi otomatis pohon perentang tanpa mengecek siklus atau keterhubungan. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Sisi terhubung vs terputus; menyertakan siklus kecil + simpul terisolasi; lupa mengurangkan jumlah komponen $c$ pada graf tak terhubung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat wajib terverifikasi dua buah dari tiga (rentang + terhubung + $|E|=n-1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji satu contoh penyangkal sederhana ($C_3\sqcup K_1$ yang memiliki $4$ simpul dan $3$ sisi namun bukan pohon perentang!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengerjaan salah: 'Subgraf $G$ ini memiliki $n-1=3$ sisi, jadi pasti pohon perentang.' Perbaikan: periksa apakah ada siklus ($C_3$) yang mengisolasi simpul ke-4.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada audit definisi dasar dari Bab 1 dan Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan paling awal saat siswa menghadapi soal verifikasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima subgraf pohon yang hanya menyentuh sebagian simpul sebagai pohon perentang.</p>

  </details>

  <details>
  <summary><h3>B. Menghapus Sisi Ganda Saat Kontraksi Hapus-Kontraksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyoroti kesalahan klasik yang membuat nilai $\tau(G)$ selalu terlalu kecil saat menghitung dengan rekurensi $\tau(G-e)+\tau(G/e)$. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan kontrak pencacahan pohon perentang (simpan sisi paralel) vs kontrak pewarnaan graf Buku 23 (buang sisi paralel).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Di $G/e$: gelung dibuang, sisi paralel **tetap dihitung sesuai multiplisitas**.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat mengontraksikan sisi $e$, beri label indeks unik pada setiap sisi asli sehingga dua sisi yang menjadi sejajar tetap terbaca sebagai dua pilihan berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $C_3$, mengontraksikan satu sisi menghasilkan $2$ simpul dengan $2$ sisi paralel ($\tau=2$), bukan $K_2$ sederhana ($\tau=1$). Jika disederhanakan, didapat $1+1=2\neq 3$ (salah).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menyangkut kontraksi pada pencacahan pohon perentang.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan peringatan utama dari Bab 7B dan Bab 7E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan kebiasaan penyederhanaan graf sederhana secara otomatis di tengah rekursi $\tau(G/e)$.</p>

  </details>

  <details>
  <summary><h3>C. Kekeliruan Enkoding dan Dekoding Kode Prüfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit tiga salah langkah tersering pada kode Prüfer: salah mencatat daun (bukan tetangga), salah memilih daun label *terbesar*, dan lupa menyambungkan dua simpul terakhir. Rujukan: Prüfer (1918).</p>

  <h4>Poin bahasan</h4>
  <p>Uji cek cepat panjang kode ($n-2$), jumlah frekuensi ($\sum(d_i-1)=n-2$), dan jumlah sisi hasil ($n-1$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang kode tepat $n-2$; selalu pilih daun berlabel **terkecil**.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah selesai mendekoding, selalu hitung ulang derajat setiap simpul pada pohon hasil dan bandingkan dengan frekuensi kemunculan $+1$ di kode awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila kode $[4,4,4,5]$ salah didekoding dengan melupakan sisi penutup $(5,6)$, hasilnya hanya $4$ sisi (hutan dua komponen), bukan pohon $6$ simpul.</p>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pohon berlabel $\{1,\dots,n\}$.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus daun berderajat $1$ saat masih ada daun berlabel lebih kecil yang belum diproses.</p>

  </details>

  <details>
  <summary><h3>D. Salah Posisi Anak dan Rekonstruksi Tanpa In-order</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan kekeliruan visual dan logika pada traversal: mengabaikan anak tunggal kiri/kanan, memotong `Pre_kiri` secara keliru, serta mengklaim `Pre+Post` selalu unik. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Posisi kosong `-` pada tabel anak; pemotongan panjang $s=|\text{In}_{\text{kiri}}|$; contoh penyangkal `Pre=[A,B], Post=[B,A]`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kali muncul simpul beranak satu, wajib tentukan kiri atau kanan secara tegas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit hasil rekonstruksi dengan selalu menjalankan ulang `Pre`, `In`, dan `Post` pada gambar pohon hasil untuk mencocokkan dengan soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaim keliru: 'Dari `Pre=[A,B]` dan `Post=[B,A]`, pohonnya pasti `A(B,-)`.' Perbaikan: `A(-,B)` juga menghasilkan kedua barisan yang identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan pohon biner terurut.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan peringatan utama Bab 11–13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai posisi simpul pada gambar miring secara kira-kira tanpa memeriksa tabel anak.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Audit Gabungan Dua Lembar Solusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan dua lembar pengerjaan simulasi yang masing-masing memuat tiga kesalahan halus (satu di Kirchhoff/hapus-kontraksi, satu di Prüfer, satu di traversal). Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Identifikasi baris pertama yang menyimpang; klasifikasi jenis kesalahan; penulisan langkah koreksi dan verifikasi ulang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format audit: `Lokasi | Kesalahan | Dampak | Koreksi terverifikasi`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan pemeriksaan satu per satu: cek ukuran matriks/baris terhapus, cek sisi ganda di $G/e$, cek derajat kode Prüfer, dan uji balik traversal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada lembar simulasi Kirchhoff $4\times 4$, temukan satu baris matriks $L(G)$ yang jumlah entri barisnya tidak bernilai $0$ karena lupa satu tanda minus.</p>

  <h4>Batas Cakupan</h4>
  <p>Mandiri dan langsung siap dipakai sebagai bahan evaluasi akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi latihan komprehensif di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti angka jawaban akhir tanpa memperbaiki sumber kesalahan di langkah tengah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terstruktur Pohon Perentang, Prüfer, dan Penelusuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan bank soal terpadu yang dirancang berjenjang—mulai dari pemutusan siklus dasar hingga rekonstruksi pohon dan evaluasi ekspresi—lengkap dengan strategi pemeriksaan mandiri pada tiap kelompok soal.</p>

  <details>
  <summary><h3>A. Latihan Konstruksi dan Siklus Dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Seri soal membentuk beberapa pohon perentang berbeda dari satu graf, menentukan siklus dasar $C(T,e)$, serta memeriksa pertukaran sisi $T+e-f$. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Graf roda $W_4$; graf prisma $C_3\square K_2$; verifikasi jumlah tali $=m-n+1$ dan cabang $=n-1$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pohon wajib diuji $|V|=n$, $|E|=n-1$, dan terhubung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua pohon perentang berbeda $T_1, T_2$ lalu temukan barisan pertukaran sisi tunggal yang membawa $T_1$ ke $T_2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $W_4$ ($5$ simpul, $8$ sisi), setiap pohon perentang mempunyai $4$ cabang dan $4$ tali (jadi selalu ada tepat $4$ siklus dasar).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh soal tanpa bobot sisi (bobot minimum menjadi milik Buku 26).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Bab 1–5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung siklus dasar tanpa memastikan $e$ benar-benar berada di luar pohon $T$.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Hapus-Kontraksi dan Kirchhoff</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Seri soal menghitung $\tau(G)$ pada graf $4$–$6$ simpul menggunakan dua metode berbeda untuk uji silang. Rujukan: Klee & Stamps (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Uji silang `hapus-kontraksi == det(L_{n,n})`; graf kipas; dua siklus berbagi sisi; graf dengan satu sisi ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat tuntas: nilai dari kedua metode tepat sama dan tidak melebihi $\binom{m}{n-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan soal pertama dengan rumus blok/hapus-kontraksi, lalu tulis matriks $L(G)$ dan verifikasi ulang dengan determinan tereduksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung $\tau(K_4-e)=8$, $\tau(\text{rumah})=11$, dan $\tau(\text{jaringan pipa 6 simpul})=15$ menggunakan kedua metode secara berdampingan.</p>

  <h4>Batas Cakupan</h4>
  <p>Graf dibatasi berorde $\le 6$ agar determinan masih nyaman dihitung tangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Bab 7–8.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat mempertahankan sisi paralel saat membandingkan dengan determinan Kirchhoff.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Kode Prüfer dan Deret Derajat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Seri soal enkoding, dekoding, dan penghitungan pohon berlabel dengan syarat derajat khusus memakai rumus multinomial. Rujukan: Prüfer (1918).</p>

  <h4>Poin bahasan</h4>
  <p>Konversi bolak-balik $n=5,6,7$; syarat $\sum d_i = 2n-2$; verifikasi jumlah pohon bintang vs lintasan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus kontrol: $\sum_{d} \frac{(n-2)!}{\prod(d_i-1)!} = n^{n-2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghitung seluruh pohon berlabel $n=5$ menurut bentuknya, kelompokkan berdasarkan partisi derajat: $(4,1,1,1,1)$, $(3,2,1,1,1)$, dan $(2,2,2,1,1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $n=5$: bintang $(4,1,1,1,1)$ ada $5$ buah; tipe $(3,2,1,1,1)$ ada $60$ buah; lintasan $(2,2,2,1,1)$ ada $60$ buah; total $5+60+60=125=5^3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pohon tak berlabel (isomorfik).</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengalikan permutasi label simpul saat menghitung banyak pohon untuk satu pola derajat.</p>

  </details>

  <details>
  <summary><h3>D. Latihan Trio Penelusuran pada Pohon Biner Beragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Seri soal melacak praorder, in-order, dan pascaorder pada pohon penuh, pohon miring, dan pohon tidak seimbang. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Pemeriksaan tiga invarian cepat: akar awal (pra), akar akhir (pasca), pemisah kiri-kanan (in).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran berupa tiga baris urutan lengkap sepanjang $n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode keliling tepi luar (*Euler tour visual*) untuk memperoleh ketiganya sekaligus, lalu cocokkan dengan definisi rekursif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan ketiga barisan pada pohon biner penuh $7$ simpul berlabel `1..7` yang tersusun terurut level demi level.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh simpul diberi label berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Bab 9–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan spasi atau salah menyalin urutan dua daun yang bersebelahan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Rekonstruksi dan Pohon Ekspresi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Seri soal membangun pohon unik dari pasangan `Pre+In` / `Post+In`, ditambah konversi dan evaluasi ekspresi prefiks serta posfiks. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Rekonstruksi pohon $7$ simpul; deteksi satu pasangan palsu; konversi infiks berkurung ke prefiks/posfiks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji balik wajib: hasil penelusuran pohon yang dibangun harus sama persis dengan masukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan langkah rekonstruksi (indeks pemotongan) dari langkah evaluasi tumpukan agar mudah diaudit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari `Post = [4, 2, +, 3, 5, -, *]` (contoh ekspresi), rekonstruksi pohonnya dan evaluasi menjadi $6\cdot(-2)=-12$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada operator biner standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan bilangan negatif saat mengevaluasi selisih `3 - 5`.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Iteratif Tumpukan dan Uji Waktu Mental</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Seri soal mengisi tabel jejak kosong untuk praorder, in-order, dan pascaorder dua tumpukan tanpa melihat kode rekursif. Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Pelacakan isi tumpukan tiap langkah; perbandingan kedalaman maksimum tumpukan pada pohon seimbang vs pohon miring.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik: kedalaman maksimum `max_stack_size` yang harus selalu $\le h+1$ (atau $\le n$ untuk dua tumpukan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat ukuran tumpukan di akhir tiap langkah untuk memastikan pohon seimbang memakai ruang jauh lebih hemat daripada pohon miring.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan `max_stack_size` in-order iteratif pada lintasan $7$ simpul miring kiri ($7$) terhadap pohon biner penuh $7$ simpul ($3$).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan tanpa keharusan menulis kode dalam bahasa tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Bab 15 sebelum memasuki dua bab aplikasi (Bab 18 dan 19).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin isi tumpukan secara terbalik sehingga lupa posisi puncak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pemodelan Jaringan Pipa dan Perbandingan Jumlah Perentang</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan konsep pohon perentang pada persoalan cerita jaringan pipa air (tanpa bobot biaya) untuk menilai keandalan koneksi, menghitung jumlah alternatif pohon perentang, serta membandingkan pengaruh penambahan satu pipa cadangan terhadap nilai $\tau(G)$.</p>

  <details>
  <summary><h3>A. Memodelkan Jaringan Pipa sebagai Graf Terhubung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah denah simpul distribusi air (reservoir, pompa, rumah warga) dan pipa penghubung menjadi graf sederhana tak berarah. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Simpul = titik persimpangan/reservoir; sisi = ruas pipa; pohon perentang = konfigurasi katup terbuka minimal yang tetap melayani seluruh titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah pipa minimal terbuka adalah $n-1$; jumlah pipa cadangan tertutup adalah $m-n+1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar simpul untuk setiap titik distribusi, tarik sisi untuk setiap pipa aktif, abaikan panjang/diameter untuk analisis topologis dasar (bobot biaya dibahas di Buku 26).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan pipa $6$ simpul ($0,1,2,3,4,5$) dengan $7$ pipa `{0-1, 1-2, 2-3, 3-0, 1-4, 4-5, 5-2}` memiliki $5$ pipa aktif dan $2$ pipa cadangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tekanan hidrolik, debit, dan biaya pipa minimum berada di luar cakupan Buku 25 (rujuk Buku 26 untuk biaya minimum).</p>

  <h4>Keterkaitan</h4>
  <p>Memenuhi langsung skenario soal cerita jaringan pipa dari rancangan awal Buku 25.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyertakan katup penutup sehingga sebagian simpul kehilangan pasokan air dari reservoir.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Banyak Alternatif Konfigurasi Pohon Perentang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung $\tau(G)$ pada jaringan pipa $6$ simpul di atas dengan dua metode (dua siklus berbagi sisi dan Kirchhoff) untuk mengukur fleksibilitas jaringan. Rujukan: Klee & Stamps (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Dua siklus $C_4$ berbagi sisi `1-2`; rumus Bab 7D ($4\cdot 4-1=15$); validasi dengan determinan matriks Laplacian $5\times 5$.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>$\tau(\text{pipa6})=15$ konfigurasi pohon perentang berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila satu pipa di dalam siklus rusak, jaringan masih dapat dialihkan ke salah satu konfigurasi alternatif dari daftar $15$ pohon tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sisi `1-2` muncul di sebagian besar konfigurasi? Uji langsung: membuang `1-2` menyisakan satu siklus luar $C_6$ yang memiliki $6$ pohon perentang (jadi $15-6=9$ konfigurasi memakai `1-2`).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung bobot biaya pembukaan katup.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan arti praktis perbandingan nilai $\tau(G)$ untuk keandalan (reliabilitas) topologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh $7$ pipa memiliki tingkat kekritisan yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Sensitivitas: Menambah Satu Pipa Cadangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kenaikan jumlah pohon perentang $\tau(G+e)$ ketika satu pipa penghubung baru ditambahkan di lokasi berbeda. Rujukan: West (2001).</p>

  <h4>Poin bahasan</h4>
  <p>Menambah sisi paralel vs menambah sisi lintas dua siklus; efek jauh lebih besar bila pipa menutup siklus panjang atau menghubungkan titik terjauh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tambahan nilai $\tau(G+e)-\tau(G)=\tau((G+e)/e)$ mengikuti rekurensi hapus-kontraksi Bab 7B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengevaluasi di mana pipa cadangan paling meningkatkan redundansi, hitung $\tau(G/e)$ untuk tiap kandidat posisi $e$ tanpa harus membangun ulang graf dari nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan $C_4$ ($\tau=4$), menambah satu diagonal mengubahnya menjadi $K_4-e$ ($\tau=8$, naik $+4$ atau $+100\%$!).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menilai redundansi topologis ($\tau$), belum mempertimbangkan anggaran biaya pemasangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana teori hapus-kontraksi langsung menjawab pertanyaan rekayasa jaringan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan pipa baru pada area yang sudah padat dan mengira dampaknya sama dengan menghubungkan dua titik terjauh.</p>

  </details>

  <details>
  <summary><h3>D. Membandingkan Dua Topologi Jaringan Berjumlah Sisi Sama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan nilai $\tau(G)$ pada dua graf terhubung berbeda yang memiliki jumlah simpul $n$ dan jumlah sisi $m$ persis sama. Rujukan: Bondy & Murty (2008).</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan dua siklus terpisah di satu simpul (kupu-kupu, $n=5, m=6, \tau=9$) vs dua siklus berbagi sisi (graf rumah, $n=5, m=6, \tau=11$).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $n=5, m=6$ yang sama: $\tau(\text{rumah})=11$ lebih tinggi dari $\tau(\text{kupu-kupu})=9$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel pembanding: nama topologi, ada/tidaknya simpul potong, panjang siklus, nilai $\tau(G)$, dan persentase dari batas $\binom{m}{n-1}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun sama-sama memakai $6$ pipa untuk $5$ titik, struktur graf rumah memberi $2$ alternatif cadangan lebih banyak dibanding struktur kupu-kupu.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada topologi kecil agar perbandingan mudah divisualisasikan.</p>

  <h4>Keterkaitan</h4>
  <p>Memenuhi pokok perbandingan banyak perentang antar-topologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap graf dengan jumlah simpul dan sisi sama pasti memiliki banyak pohon perentang sama.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Perbandingan Keandalan dan Pemulihan Jaringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan mengambil jaringan pipa sederhana, mendeteksi sisi paling kritis (paling banyak muncul di pohon perentang), dan mengusulkan satu sisi pemulihan berbasis himpunan potong dasar. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Hitung proporsi kehadiran tiap pipa; identifikasi pipa jembatan bila ada; rekomendasi satu perbaikan topologi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan singkat memuat $\tau(G)$, daftar sisi jembatan, dan rasio $\tau(G)/\binom{m}{n-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan himpunan potong dasar (Bab 5D) untuk memastikan pipa pengganti yang Anda usulkan benar-benar menyeberangi komponen yang terputus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf jaringan $6$ simpul dengan $7$ sisi, bila pipa `0-1` pecah, hanya ada satu jalur alternatif di siklus kiri (`0-3-2-1`), sehingga `0-3`, `3-2`, dan `1-2` dapat mempertahankan konektivitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tetap berada di dalam ranah graf tak berbobot.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab pemodelan jaringan pipa sebelum kajian kasus penutup struktur menu aplikasi di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengusulkan penambahan pipa di luar himpunan potong yang gagal menyambung kembali titik terputus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Struktur Menu Aplikasi dan Sintesis Buku 25</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menyatukan pohon perentang dan penelusuran pohon dalam satu kajian kasus nyata—perancangan, pencetakan, dan pengauditan struktur menu aplikasi bertingkat—sekaligus merangkum peta jalan menuju Buku 26 (MST) dan Buku 28 (BFS/DFS).</p>

  <details>
  <summary><h3>A. Memodelkan Struktur Menu Aplikasi sebagai Pohon Terurut</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah hierarki navigasi aplikasi (Menu Utama → Submenu → Halaman Akhir) menjadi pohon berakar terurut dengan urutan tampilan kiri-ke-kanan yang bermakna. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Akar = `Beranda/Root`; simpul dalam = kategori menu; daun = halaman aksi; urutan anak = urutan tampil di bilah navigasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pohon terurut umum $T$ dengan daftar anak berurut `anak[u]`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap halaman memiliki tepat satu jalur induk (*breadcrumb*) agar tetap berbentuk pohon; bila satu halaman ditautkan dari dua menu berbeda, catat sebagai pintasan luar-pohon (tali).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh struktur: `Root -> (Profil -> (Data Diri, Keamanan), Produk -> (Buku, Modul), Bantuan -> (FAQ, Kontak))` ($10$ simpul, $9$ sisi hierarki utama).</p>

  <h4>Batas Cakupan</h4>
  <p>Tautan lintas kategori (misal tautan `FAQ` di halaman `Profil`) tidak dimasukkan ke dalam pohon menu utama agar bebas siklus.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep pengakaran pohon (Bab 9) dan batas pohon vs graf umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan dua induk langsung bagi satu simpul menu sehingga merusak keunikan jalur *breadcrumb*.</p>

  </details>

  <details>
  <summary><h3>B. Mencetak Peta Situs (Sitemap) dengan Praorder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan penelusuran praorder untuk menghasilkan peta situs berindentasi dan daftar navigasi yang intuitif bagi pengguna. Rujukan: Knuth (1997).</p>

  <h4>Poin bahasan</h4>
  <p>Mengapa praorder cocok (kategori induk wajib muncul sebelum submenu di bawahnya); keluaran indentasi berdasarkan kedalaman.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran `Pre(Root)`: `Root, Profil, Data Diri, Keamanan, Produk, Buku, Modul, Bantuan, FAQ, Kontak`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan praorder iteratif dengan tumpukan (Bab 15B) untuk mengekspor seluruh menu menjadi berkas teks atau daftar HTML `<ul><li>`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap kali kedalaman bertambah $1$, tambah satu tingkat indentasi; pengguna langsung membaca `Profil` diikuti anaknya `Data Diri` dan `Keamanan`.</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan implementasi praktis langsung dari Bab 10B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur banding terhadap pascaorder di Bab 19C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak halaman `Data Diri` sebelum nama kategori `Profil` muncul (kesalahan akibat memakai pascaorder untuk tampilan menu).</p>

  </details>

  <details>
  <summary><h3>C. Menghitung Notifikasi/Status Menu dari Bawah ke Atas (Pascaorder)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan penelusuran pascaorder untuk mengagregasi jumlah notifikasi belum terbaca atau izin akses aktif dari halaman daun naik ke kategori induk. Rujukan: Cormen et al. (2022).</p>

  <h4>Poin bahasan</h4>
  <p>Setiap halaman daun mempunyai angka notifikasi awal; kategori induk menampilkan jumlah total seluruh submenu di bawahnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`badge(u) = sum(badge(v) for v in anak(u))` untuk setiap simpul dalam $u$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan pascaorder sehingga saat sistem tiba di `Profil`, nilai `Data Diri` dan `Keamanan` sudah terhitung lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika `Data Diri = 1`, `Keamanan = 2`, `Buku = 0`, `Modul = 3`, `FAQ = 0`, `Kontak = 1`, maka pascaorder mengisi `Profil = 3`, `Produk = 3`, `Bantuan = 1`, dan `Root = 7`.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi bersifat murni bottom-up dalam satu lintasan $O(n)$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan manfaat pascaorder Bab 12B dengan kajian kasus akhir.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menjumlahkan badge dengan praorder satu lintasan (nilai anak belum tersedia saat induk dikunjungi).</p>

  </details>

  <details>
  <summary><h3>D. Gabungan Pohon Perentang Tautan Aplikasi dan Penelusuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan kedua separuh buku: dari graf navigasi penuh yang memuat tautan pintasan bersiklus, bangun satu pohon perentang navigasi lalu jalankan penelusuran praorder dan pascaorder di atasnya. Rujukan: Rosen (2019).</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan sisi cabang (hierarki utama) dan tali (tautan pintasan); pengakaran pohon perentang di `Root`; pencegahan putaran saat crawler internal bekerja.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari graf navigasi $(V, E)$ dengan $|E|=m$, dipilih $n-1$ sisi cabang sebagai pohon menu dan $m-n+1$ tautan sisanya diperlakukan sebagai pintasan silang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan pohon perentang menu agar setiap halaman terjangkau dari `Root` tanpa putaran. 2) Jalankan praorder untuk mencetak *sitemap*. 3) Jalankan pascaorder untuk menghitung total metrik per kategori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan $2$ tautan pintasan (`Data Diri ↔ Bantuan` dan `Buku ↔ FAQ`) ke pohon menu $10$ simpul menghasilkan $11$ sisi; memutus kedua tali mengembalikan struktur menu pohon unik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencarian tautan terpendek atau penelusuran seluruh graf bersiklus penuh dirujuk ke Buku 27 dan Buku 28.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis menyeluruh antara separuh pertama buku (Bab 1–8) dan separuh kedua buku (Bab 9–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan penelusuran pohon polos di atas graf yang memuat pintasan tanpa memisahkan sisi tali terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>E. Peta Jalan Kelanjutan: Menuju Buku 26 dan Buku 28</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum capaian inti Buku 25 dan menunjukkan secara jernih langkah belajar berikutnya di rumpun 05. Pohon, Algoritma, dan Optimasi Graf. Rujukan: Diestel (2017).</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan benang merah (pohon perentang, siklus/potong dasar, Cayley/Prüfer, Kirchhoff, praorder/in-order/pascaorder, rekonstruksi, pohon ekspresi); jembatan ke Buku 26 (MST) dan Buku 28 (BFS/DFS graf umum).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan jelas: tak berbobot (Buku 25) → bobot minimum Kruskal/Prim (Buku 26) → penelusuran graf umum BFS/DFS (Buku 28).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar centang penutup untuk memastikan seluruh teknik inti Buku 25 sudah terkuasai sebelum menambahkan bobot biaya pada Buku 26.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketika proyek jaringan pipa di Bab 18 diberi harga rupiah per kilometer pipa dan Anda diminta mencari konfigurasi termurah, buka langsung **Buku 26**.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjaga konsistensi batas cakupan seluruh rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Blueprint Buku 25 secara rapi dan terarah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan aturan penelusuran pohon murni dengan penelusuran graf umum bersiklus tanpa array `visited`.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Bondy, J. A., &amp; Murty, U. S. R. (2008). <em>Graph Theory</em> (GTM 244). Springer. ISBN 978-1-84628-969-9. DOI: 10.1007/978-1-84628-970-5.</li>
  <li>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022). <em>Introduction to Algorithms</em> (4th ed.). MIT Press.</li>
  <li>Diestel, R. (2017). <em>Graph Theory</em> (5th ed.). Springer Berlin Heidelberg. ISBN 978-3-662-53621-6. DOI: 10.1007/978-3-662-53622-3.</li>
  <li>Kirchhoff, G. (1847). Ueber die Auflösung der Gleichungen, auf welche man bei der Untersuchung der linearen Vertheilung galvanischer Ströme geführt wird. <em>Annalen der Physik und Chemie</em>, 72, 497–508.</li>
  <li>Klee, S., &amp; Stamps, M. T. (2019). Linear algebraic techniques for spanning tree enumeration. <em>arXiv:1903.04973</em>.</li>
  <li>Knuth, D. E. (1997). <em>The Art of Computer Programming, Volume 1: Fundamental Algorithms</em> (3rd ed.). Addison-Wesley (Bagian 2.3.1 Traversing Binary Trees &amp; 2.3.2).</li>
  <li>Prüfer, H. (1918). Neuer Beweis eines Satzes über Permutationen. <em>Archiv der Mathematik und Physik</em>, 27, 742–744.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education (Bagian 11.3 Tree Traversal &amp; 11.4 Spanning Trees).</li>
  <li>West, D. B. (2001). <em>Introduction to Graph Theory</em> (2nd ed.). Prentice Hall.</li>
</ul>
