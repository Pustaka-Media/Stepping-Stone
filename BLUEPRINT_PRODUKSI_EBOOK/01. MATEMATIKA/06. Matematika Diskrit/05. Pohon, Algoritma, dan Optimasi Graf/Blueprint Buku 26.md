<h1>Pohon Perentang Minimum</h1>

<h2>Identitas Buku dan Batas Cakupan</h2>
<ul>
  <li><strong>Bidang:</strong> 01. MATEMATIKA</li>
  <li><strong>Cabang:</strong> Matematika Diskrit</li>
  <li><strong>Rumpun:</strong> 05. Pohon, Algoritma, dan Optimasi Graf</li>
  <li><strong>Berkas:</strong> Blueprint Buku 26.md</li>
  <li><strong>Struktur:</strong> 18 bab, 92 subbab (seluruh subbab memuat 7 label wajib dan 1 label opsional <em>Kesalahan umum</em> di posisi terakhir)</li>
</ul>
<p><strong>Batas Cakupan:</strong> pohon perentang minimum (<em>Minimum Spanning Tree</em>, MST) pada graf tak berarah berbobot — formulasi bobot subgraf dan perbandingan MST terhadap pohon lintasan terpendek (SPT), sifat potongan (<em>cut property</em>) dan sisi ringan, sifat siklus (<em>cycle property</em>) dan sisi terberat, kriteria ketunggalan serta kasus bobot kembar, kerangka <em>Generic-MST</em>, algoritma Kruskal (1956) beserta bukti kebenaran dan konsep Disjoint Set Union (Union-Find), algoritma Prim (1957) beserta bukti kebenaran dan analisis sensitivitas pemilihan akar, perbandingan Kruskal terhadap Prim pada graf jarang maupun padat, algoritma Borůvka dan Reverse-Delete, bobot negatif, bobot nol, serta transformasi skala dan geser, hutan perentang minimum (MSF) untuk graf tak terhubung, variasi optimasi (<em>Maximum Spanning Tree</em>, kendala sisi wajib/terlarang, <em>bottleneck</em>, dan biaya simpul), <em>second-best MST</em> serta uji sensitivitas bobot, dan aplikasi desain jaringan fisik, pengelompokan <em>single-linkage</em>, serta aproksimasi faktor-2 <em>Metric TSP</em>. Sifat dasar pohon, pohon berakar, dan pohon biner menjadi milik <strong>Buku 24</strong>; definisi pohon perentang tak berbobot dan penelusuran pohon menjadi milik <strong>Buku 25</strong>; lintasan terpendek dan algoritma Dijkstra menjadi milik <strong>Buku 27</strong> (<em>Lintasan Terpendek: Dijkstra dan Jarak Graf</em>); penelusuran graf umum BFS dan DFS menjadi milik <strong>Buku 28</strong>; serta implementasi kode produksi maupun analisis teramortisasi penuh <em>Fibonacci heap</em> menjadi milik cabang <strong>Ilmu Komputer</strong>.</p>

<h2>Daftar Bab Buku 26</h2>
<ol>
  <li>Bab 1: Graf Berbobot dan Masalah Pohon Perentang Minimum (5 subbab)</li>
  <li>Bab 2: Mengapa Jumlah Bobot Minimum Berbeda dari Lintasan Terpendek (5 subbab)</li>
  <li>Bab 3: Sifat Potongan (Cut Property) dan Sisi Ringan (5 subbab)</li>
  <li>Bab 4: Sifat Siklus (Cycle Property) dan Sisi Terberat (5 subbab)</li>
  <li>Bab 5: Ketunggalan MST dan Kasus Bobot Kembar (5 subbab)</li>
  <li>Bab 6: Kerangka Umum Algoritma Serakah (Generic MST) (5 subbab)</li>
  <li>Bab 7: Algoritma Kruskal: Langkah Kerja dan Contoh Terhitung (6 subbab)</li>
  <li>Bab 8: Pembuktian Kebenaran Algoritma Kruskal (5 subbab)</li>
  <li>Bab 9: Konsep Disjoint Set Union (Union-Find) untuk Kruskal (5 subbab)</li>
  <li>Bab 10: Algoritma Prim: Pertumbuhan Satu Pohon dari Akar (6 subbab)</li>
  <li>Bab 11: Pembuktian Kebenaran dan Sensitivitas Pilihan Akar Prim (5 subbab)</li>
  <li>Bab 12: Perbandingan Kruskal vs Prim (Graf Jarang vs Padat) (5 subbab)</li>
  <li>Bab 13: Algoritma Borůvka (Komponen Serentak) dan Reverse-Delete (5 subbab)</li>
  <li>Bab 14: Bobot Negatif, Bobot Nol, dan Transformasi Skala/Geser (5 subbab)</li>
  <li>Bab 15: Hutan Perentang Minimum (MSF) dan Graf Tak Terhubung (5 subbab)</li>
  <li>Bab 16: Variasi Optimasi: Pohon Maksimum dan Kendala Sisi (5 subbab)</li>
  <li>Bab 17: MST Kedua Terbaik (Second-Best MST) dan Uji Sensitivitas (5 subbab)</li>
  <li>Bab 18: Aplikasi Jaringan, Pengelompokan, dan Jembatan ke Buku 27 (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Graf Berbobot dan Masalah Pohon Perentang Minimum</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka merumuskan masalah Pohon Perentang Minimum (Minimum Spanning Tree, MST) pada graf terhubung berbobot serta syarat keberadaan solusinya.</p>

  <details>
  <summary><h3>A. Definisi graf berbobot dan bobot subgraf</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan fungsi bobot pada sisi graf tak berarah dan cara menghitung bobot total subgraf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan fungsi bobot pada sisi graf tak berarah dan cara menghitung bobot total subgraf.</p>
  <h4>Poin bahasan</h4><p>Graf berbobot memasangkan setiap sisi dengan bilangan riil (biaya, jarak, atau kapasitas); Bobot total subgraf adalah jumlah seluruh bobot sisi yang termuat di dalamnya; Pohon perentang mencakup seluruh simpul graf dengan tepat $v - 1$ sisi tanpa siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>$G = (V, E, w)$ dengan $w: E \to \mathbb{R}$; bobot subgraf $w(H) = \sum_{e \in E(H)} w(e)$ (Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus bobot pohon perentang $T$: $w(T) = \sum_{e \in E(T)} w(e)$ dengan $|V(T)| = |V(G)|$ dan $|E(T)| = |V(G)| - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga $C_3$ berbobot $(2, 5, 7)$, tiga pohon perentangnya berbobot $2+5=7$, $2+7=9$, dan $5+7=12$; bobot minimum adalah $7$. Latihan: pada $C_4$ berbobot berurutan $(3, 4, 6, 8)$, hitung bobot seluruh pohon perentangnya dan tentukan nilai minimumnya! (jawab: $21-8=13$, $21-6=15$, $21-4=17$, $21-3=18$; minimum $13$).</p>
  <h4>Batas Cakupan</h4><p>Definisi dan keberadaan pohon perentang tanpa bobot menjadi milik Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi formulasi optimasi di seluruh Bab 2–18 dan prasyarat bacaan Buku 27.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan bobot <em>seluruh</em> sisi graf $G$ alih-alih hanya $v-1$ sisi yang dipilih ke dalam pohon.</p>
  </details>

  <details>
  <summary><h3>B. Formulasi masalah Pohon Perentang Minimum (MST)</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan secara formal tujuan, daerah layak, dan syarat keberadaan MST pada graf terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan secara formal tujuan, daerah layak, dan syarat keberadaan MST pada graf terhubung.</p>
  <h4>Poin bahasan</h4><p>Daerah layak adalah himpunan seluruh pohon perentang $\mathcal{T}(G)$; Fungsi objektif meminimumkan $w(T)$ atas semua $T \in \mathcal{T}(G)$; Karena graf berhingga memiliki banyak pohon perentang hingga, MST selalu ada bila dan hanya bila $G$ terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>$T^* \in \arg\min_{T \in \mathcal{T}(G)} w(T)$; $\text{MST}(G)$ himpunan pohon optimal (CLRS, 2022, Bab 21.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi solusi: (1) pastikan semua simpul tercakup; (2) pastikan bebas siklus dan berjumlah $v-1$ sisi; (3) bandingkan bobot terhadap batas optimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf lengkap $K_4$ terdapat $4^2 = 16$ pohon perentang (Rumus Cayley, Buku 24); MST hanya memilih pohon dengan jumlah bobot terkecil. Latihan: mengapa graf tidak terhubung tidak memiliki MST (melainkan hutan perentang minimum)? (jawab: karena tidak terdapat satu pohon pun yang mencakup seluruh simpulnya).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pencacahan seluruh pohon perentang (Buku 24) maupun hutan MSF penuh (Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat dasar pohon (Buku 24–25) dengan optimasi kombinatorik pada graf.</p>
  <h4>Kesalahan umum</h4><p>Mengira masalah MST memiliki tepat satu solusi tanpa memeriksa kemungkinan bobot sisi kembar.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa pendekatan brute-force gagal secara kombinatorik</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan ledakan jumlah pohon perentang sehingga enumerasi menyeluruh mustahil dilakukan pada graf besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan ledakan jumlah pohon perentang sehingga enumerasi menyeluruh mustahil dilakukan pada graf besar.</p>
  <h4>Poin bahasan</h4><p>Menurut Rumus Cayley, graf lengkap $K_n$ memiliki tepat $n^{n-2}$ pohon perentang berbeda; Pertumbuhan super-eksponensial membuat pengecekan satu per satu tidak layak bahkan untuk $n = 15$; Struktur sifat serakah (cut & cycle) memungkinkan pencarian solusi optimal dalam waktu polinomial.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau(K_n) = n^{n-2}$ pohon perentang (West, 2001, Bab 2.2–2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi cepat: untuk $n=5$ ada $5^3=125$ pohon; untuk $n=10$ ada $10^8 = 100.000.000$ pohon; untuk $n=12$ sudah melebihi $6 \times 10^{10}$ pohon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah jaringan 10 kota saling terhubung penuh ($K_{10}$) memiliki 100 juta pohon perentang berbeda, tetapi Kruskal/Prim hanya memeriksa paling banyak 45 sisi. Latihan: berapa banyak pohon perentang berbeda pada graf lengkap $K_6$? (jawab: $6^4 = 1.296$ pohon).</p>
  <h4>Batas Cakupan</h4><p>Analisis kompleksitas asimtotik formal lengkap berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Memotivasi perlunya sifat potongan (Bab 3) dan algoritma Kruskal/Prim (Bab 7 & 10).</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup memeriksa pohon dengan bobot sisi individu terkecil tanpa membangun metode sistematis.</p>
  </details>

  <details>
  <summary><h3>D. Model jaringan biaya minimum tanpa redundansi</h3></summary>

  <p><strong>Catatan:</strong> Memetakan masalah nyata (kabel serat optik, pipa air, jaringan listrik) ke dalam masalah MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan masalah nyata (kabel serat optik, pipa air, jaringan listrik) ke dalam masalah MST.</p>
  <h4>Poin bahasan</h4><p>Lokasi atau stasiun dimodelkan sebagai simpul $V$; Kandidat koneksi langsung beserta biayanya dimodelkan sebagai sisi berbobot $(u, v, w)$; Tujuan 'seluruh lokasi saling terhubung dengan total biaya kabel terendah' tepat berupa MST.</p>
  <h4>Definisi &amp; notasi</h4><p>Model $(V, E, w)$ dengan biaya konstruksi $w(e) \ge 0$ (Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek pemodelan: (1) pastikan biaya hanya dihitung sekali per tautan; (2) pastikan tautan bersifat dua arah; (3) pastikan tidak ada syarat jalur terpendek per pasangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghubungkan 5 gedung kampus dengan pilihan 7 kabel berbiaya minimum membutuhkan tepat $5 - 1 = 4$ segmen kabel tanpa membentuk lingkaran. Latihan: jika koneksi cadangan (siklus) diwajibkan untuk toleransi gangguan, apakah MST saja masih memadai? (jawab: tidak, karena MST selalu bebas siklus sehingga setiap sisi adalah jembatan).</p>
  <h4>Batas Cakupan</h4><p>Masalah penambahan titik persimpangan baru (<em>Steiner tree</em>) hanya disinggung singkat di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi praktis sebelum membedakan MST dari lintasan terpendek di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan syarat 'waktu tempuh tercepat dari kantor pusat ke tiap cabang' sebagai MST (seharusnya pohon lintasan terpendek / Buku 27).</p>
  </details>

  <details>
  <summary><h3>E. Sisi paralel dan loop pada graf berbobot dalam konteks MST</h3></summary>

  <p><strong>Catatan:</strong> Menangani keberadaan loop dan sisi paralel pada graf input sebelum menjalankan algoritma MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani keberadaan loop dan sisi paralel pada graf input sebelum menjalankan algoritma MST.</p>
  <h4>Poin bahasan</h4><p>Loop tidak pernah dapat masuk ke dalam pohon perentang karena membentuk siklus panjang 1; Di antara beberapa sisi paralel yang menghubungkan pasangan simpul $(u, v)$ yang sama, hanya sisi berbobot <em>minimum</em> yang mungkin berguna untuk MST; Pra-pemrosesan menghapus seluruh loop dan sisi paralel yang lebih mahal tidak mengubah bobot MST.</p>
  <h4>Definisi &amp; notasi</h4><p>Reduksi graf ganda: $w'(uv) = \min \{w(e) : e \text{ menghubungkan } u, v\}$ (West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah reduksi awal: (1) buang semua loop; (2) untuk tiap pasang $(u,v)$ dengan sisi paralel, simpan satu sisi berbobot paling kecil (bila seri, catat alternatifnya untuk menghitung banyak MST).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila antara kota A dan B tersedia tiga rute kabel berbiaya 5, 8, dan 12, hanya rute berbiaya 5 yang disimpan; dua lainnya dibuang tanpa mengubah MST. Latihan: dapatkah sebuah loop berbobot negatif $-10$ dimasukkan ke dalam MST? (jawab: tidak, karena MST wajib bebas siklus).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup graf berarah (<em>minimum spanning arborescence</em> / algoritma Edmonds).</p>
  <h4>Keterkaitan</h4><p>Memastikan input ke seluruh algoritma Bab 7, 10, dan 13 selalu berupa graf sederhana.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan loop berbobot negatif ke dalam MST hanya karena nilainya memperkecil jumlah bobot.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Mengapa Jumlah Bobot Minimum Berbeda dari Lintasan Terpendek</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas antara tujuan global MST (minimasi jumlah bobot seluruh jaringan) dan tujuan lokal lintasan terpendek (minimasi jarak dari satu sumber ke tiap simpul).</p>

  <details>
  <summary><h3>A. Perbandingan fungsi objektif MST vs Shortest-Path Tree (SPT)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara langsung besaran yang diminimumkan pada MST dan pohon lintasan terpendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara langsung besaran yang diminimumkan pada MST dan pohon lintasan terpendek.</p>
  <h4>Poin bahasan</h4><p>MST meminimumkan **total bobot seluruh sisi** pohon: $\sum_{e \in E(T)} w(e)$; SPT dari sumber $s$ meminimumkan **jarak $d_T(s, v)$** untuk setiap simpul $v$ secara terpisah; Pohon dengan total bobot minimum bisa memaksa jarak dari $s$ ke beberapa simpul melewati jalur memutar yang lebih panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>MST: $\min \sum_{e \in T} w(e)$; SPT($s$): $\min d_T(s, v)$ untuk semua $v \in V$ (CLRS, 2022, Bab 21–22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pembanding: hitung (1) total bobot semua sisi pohon; dan (2) daftar jarak dari $s$ ke tiap simpul $v$. Kedua optimasi sering menghasilkan pohon berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: segitiga $s-a-b$ dengan $w(s,a)=1$, $w(a,b)=1$, dan $w(s,b)=1{,}5$ memiliki MST $= \{sa, ab\}$ berbobot total $2{,}0$ dengan jarak $d_T(s,b)=2{,}0$, sedangkan SPT($s$) $= \{sa, sb\}$ berbobot total $2{,}5$ dengan jarak $d_T(s,b)=1{,}5$. Latihan: pada graf tersebut, manakah yang lebih hemat untuk memasang kabel listrik total? (jawab: MST berbobot $2{,}0$, lebih hemat $0{,}5$ dibanding SPT).</p>
  <h4>Batas Cakupan</h4><p>Algoritma pencarian SPT (Dijkstra dan Bellman–Ford) menjadi milik Buku 27.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah kaprah paling sering ketika pembaca berpindah dari Buku 26 ke Buku 27.</p>
  <h4>Kesalahan umum</h4><p>Mengira MST dari simpul $s$ otomatis memuat lintasan terpendek dari $s$ ke seluruh simpul lain.</p>
  </details>

  <details>
  <summary><h3>B. Penyangkal minimal: segitiga dengan tiga bobot berbeda</h3></summary>

  <p><strong>Catatan:</strong> Membangun contoh terkecil ($v=3$) yang membuktikan MST $\ne$ SPT($s$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun contoh terkecil ($v=3$) yang membuktikan MST $\ne$ SPT($s$).</p>
  <h4>Poin bahasan</h4><p>Tiga simpul $\{s, a, b\}$ cukup untuk menunjukkan perbedaan MST dan SPT; Ambil $w(s,a)=3, w(a,b)=3, w(s,b)=5$: MST memakai $\{sa, ab\}$ (bobot 6), sedangkan SPT($s$) memakai $\{sa, sb\}$ (bobot 8); Bahkan rasio jarak $d_{\text{MST}}(s,b) / d_G(s,b)$ dapat menjadi sangat besar pada graf dengan banyak simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh penyangkal $K_3$: $w(s,a)=3, w(a,b)=3, w(s,b)=5$; $d_{\text{MST}}(s,b)=6 > 5 = d_G(s,b)$ (Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Resep konstruksi penyangkal: buat satu sisi langsung $sb$ sedikit lebih mahal dari tiap segmen jalur berantai $s - v_1 - \dots - v_k - b$, tetapi jauh lebih murah dari jumlah seluruh segmen tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rantai $s-v_1-v_2-b$ dengan tiap sisi rantai berbobot $2$ dan pintasan $w(s,b)=2{,}5$, MST $= \{sv_1, v_1v_2, v_2b\}$ berbobot total $2+2+2=6$ sehingga jarak $d_{\text{MST}}(s,b)=6$, jauh lebih panjang daripada jarak terpendek graf $d_G(s,b)=2{,}5$ melalui sisi $sb$ (memasukkan $sb$ ke pohon perentang menghasilkan $\{sv_1, sb, v_2b\}$ atau $\{sb, v_1v_2, v_2b\}$ berbobot $6{,}5$). Latihan: pada $K_3$ dengan $w(s,a)=1$, $w(a,b)=2$, dan $w(s,b)=2{,}5$, tentukan MST dan SPT($s$)! (jawab: MST $= \{sa, ab\}$ berbobot $3$; SPT($s$) $= \{sa, sb\}$ berbobot $3{,}5$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi <em>light approximate shortest-path tree</em> (LAST).</p>
  <h4>Keterkaitan</h4><p>Melatih pembaca merancang contoh penyangkal sederhana sebelum memercayai klaim umum.</p>
  <h4>Kesalahan umum</h4><p>Mengira perbedaan MST dan SPT hanya terjadi pada graf besar dengan minimal 6–10 simpul.</p>
  </details>

  <details>
  <summary><h3>C. Kapan MST dan SPT kebetulan sama?</h3></summary>

  <p><strong>Catatan:</strong> Mengenali kondisi khusus ketika satu pohon sekaligus menjadi MST dan SPT dari simpul tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi khusus ketika satu pohon sekaligus menjadi MST dan SPT dari simpul tertentu.</p>
  <h4>Poin bahasan</h4><p>Jika semua sisi graf berbobot sama (misal semua $w(e) = 1$), setiap pohon BFS dari $s$ sekaligus menjadi MST dan SPT($s$); Jika graf awal sudah berupa pohon, hanya ada satu pohon perentang sehingga MST $=$ SPT($s$) untuk semua $s$; Pada graf bintang berbobot kecil di pusat, kedua pohon juga dapat berimpit.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf tak berbobot ($w \equiv 1$): setiap pohon perentang memiliki bobot $v-1$, dan SPT($s$) otomatis MST (Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengecekan cepat: bila MST menghasilkan $d_T(s, v) = d_G(s, v)$ untuk seluruh $v \in V$, maka kebetulan $T$ juga merupakan SPT($s$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$ dengan seluruh sisi berbobot 1, pohon bintang $K_{1,3}$ berpusat di $s$ memiliki bobot 3 (MST) dan jarak 1 ke semua simpul lain (SPT($s$)). Latihan: jika pada graf berbobot positif suatu pohon $T$ merupakan MST, apakah $T$ masih dapat menjadi SPT($s$) ketika kita mengalikan semua bobot dengan konstanta $c > 0$? (jawab: ya, karena perbandingan jarak maupun jumlah bobot ikut berskala $c$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus bobot negatif pada SPT (yang memicu siklus negatif, Buku 27).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa soal latihan sederhana kadang memberi jawaban MST dan SPT yang identik.</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasi satu kasus kebetulan (graf seragam) menjadi teorema umum bagi semua graf berbobot.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan sifat <em>bottleneck</em> (jarak maksimum minimum) pada MST</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan sifat bonus istimewa MST: setiap lintasan unik di dalam MST otomatis meminimumkan bobot <em>sisi terberat</em> di antara dua simpul mana pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sifat bonus istimewa MST: setiap lintasan unik di dalam MST otomatis meminimumkan bobot <em>sisi terberat</em> di antara dua simpul mana pun.</p>
  <h4>Poin bahasan</h4><p>Bobot <em>bottleneck</em> suatu lintasan adalah nilai bobot maksimum dari sisi-sisi sepanjang lintasan tersebut; Sebuah pohon perentang minimum (MST) **selalu** merupakan <em>minimum bottleneck spanning tree</em> (MBST); Sebaliknya, sebuah MBST belum tentu berupa MST.</p>
  <h4>Definisi &amp; notasi</h4><p>$\max_{e \in P_T(u,v)} w(e) = \min_{P \in \mathcal{P}_G(u,v)} \max_{e \in P} w(e)$ untuk $T$ MST (CLRS, 2022, Bab 21, Soal 21-3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasi minimax: untuk meminimumkan kapasitas puncak atau ketinggian tanjakan maksimum antara dua kota $u$ dan $v$, cukup ambil lintasan tunggal $u$–$v$ di dalam MST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga $w(s,a)=3, w(a,b)=3, w(s,b)=5$, MST $= \{sa, ab\}$ memberi <em>bottleneck</em> dari $s$ ke $b$ sebesar $\max(3,3)=3$, lebih baik dari sisi langsung $5$. Latihan: apakah pohon perentang $\{sa, sb\}$ (bobot 8, <em>bottleneck</em> $s$-$b$ = 5) merupakan MBST untuk segitiga tersebut? (jawab: tidak, karena MST memberi <em>bottleneck</em> 3 yang lebih kecil dari 5).</p>
  <h4>Batas Cakupan</h4><p>Bukti kebalikan (MBST $\not\Rightarrow$ MST) cukup ditunjukkan dengan satu graf berorde 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi sifat penting yang dimanfaatkan langsung pada algoritma <em>clustering</em> jarak tunggal di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyangka MST meminimumkan <em>jumlah</em> bobot jalur $u$–$v$ (padahal yang diminimumkan adalah sisi <em>maksimum</em> pada jalur $u$–$v$).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan keputusan: pilih MST atau SPT?</h3></summary>

  <p><strong>Catatan:</strong> Menentukan model optimasi yang tepat (MST vs SPT) untuk berbagai skenario rekayasa nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan model optimasi yang tepat (MST vs SPT) untuk berbagai skenario rekayasa nyata.</p>
  <h4>Poin bahasan</h4><p>Pilih **MST** bila biaya hanya dibayar untuk <em>keberadaan fisik</em> infrastruktur penghubung (kabel, pipa, jalan desa); Pilih **SPT** bila biaya dibayar <em>setiap kali perjalanan/paket dikirim</em> dari pusat ke tiap tujuan (pengiriman barang, routing paket); Tentukan terlebih dahulu siapa yang menanggung biaya jalur bersama sebelum memilih algoritma.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel keputusan MST (biaya modal satu kali) vs SPT (biaya operasional per tujuan) (Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji satu pertanyaan: 'Apakah kita meminimumkan total panjang seluruh pipa, atau jarak dari tandon ke rumah terjauh?'</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang jaringan listrik antar 20 desa terpencil → MST; menentukan rute ambulans tercepat dari 1 rumah sakit ke 20 desa → SPT (Buku 27). Latihan: sebuah perusahaan logistik ingin memasang jalur rel kereta permanen berbiaya konstruksi termurah yang menghubungkan semua gudang — pilih MST atau SPT? (jawab: MST).</p>
  <h4>Batas Cakupan</h4><p>Masalah <em>trade-off</em> simultan antara keduanya (pohon <em>shallow-light</em>) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup pemisahan konsep terhadap Buku 27 sebelum membangun teori bukti MST di Bab 3–4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan algoritma Prim untuk mencari rute terpendek karena tampilannya mirip dengan algoritma Dijkstra.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat Potongan (Cut Property) dan Sisi Ringan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan teorema kunci pertama dalam teori MST — Sifat Potongan (Cut Property) — yang menjamin bahwa sisi teringan penyeberang suatu potongan selalu aman dimasukkan ke dalam MST.</p>

  <details>
  <summary><h3>A. Definisi potongan (cut) dan sisi penyeberang</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan partisi potongan $(S, V \setminus S)$ dan himpunan sisi yang melintasi batas potongan tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan partisi potongan $(S, V \setminus S)$ dan himpunan sisi yang melintasi batas potongan tersebut.</p>
  <h4>Poin bahasan</h4><p>Sebuah potongan (<em>cut</em>) $(S, V \setminus S)$ membagi himpunan simpul $V$ menjadi dua himpunan bagian tak kosong saling lepas; Sebuah sisi $uv$ disebut <em>melintasi</em> (menyeberangi) potongan bila salah satu ujungnya di $S$ dan ujung lainnya di $V \setminus S$; Himpunan seluruh sisi penyeberang potongan dinotasikan $\delta(S)$ atau $E(S, V \setminus S)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\emptyset \subsetneq S \subsetneq V$; $\delta(S) = \{uv \in E : u \in S,\; v \in V \setminus S\}$ (CLRS, 2022, Bab 21.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat pohon perentang: setiap pohon perentang $T$ pada graf terhubung wajib memuat **sekurang-kurangnya satu** sisi dari setiap potongan $\delta(S)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$ dengan $V=\{a,b,c,d\}$ dan $S=\{a,b\}$, potongan $\delta(S)$ terdiri atas 4 sisi: $ac, ad, bc, bd$. Latihan: pada $K_5$ dengan $|S|=2$, berapa banyak sisi yang melintasi potongan $(S, V \setminus S)$? (jawab: $2 \times 3 = 6$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup masalah potongan minimum berkapasitas (<em>min-cut / max-flow</em>) di cabang Optimasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa dasar untuk membuktikan kebenaran Kruskal, Prim, dan Borůvka secara seragam.</p>
  <h4>Kesalahan umum</h4><p>Mengira sisi yang kedua ujungnya sama-sama di $S$ ikut dihitung sebagai sisi penyeberang potongan.</p>
  </details>

  <details>
  <summary><h3>B. Definisi sisi ringan (light edge) pada suatu potongan</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi sisi berbobot paling kecil di antara seluruh sisi yang melintasi potongan tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sisi berbobot paling kecil di antara seluruh sisi yang melintasi potongan tertentu.</p>
  <h4>Poin bahasan</h4><p>Sisi $e \in \delta(S)$ disebut **sisi ringan (<em>light edge</em>)** bagi potongan $(S, V\setminus S)$ bila $w(e) = \min_{f \in \delta(S)} w(f)$; Jika terdapat beberapa sisi melintasi potongan dengan bobot minimum yang sama, semuanya disebut sisi ringan; Sisi ringan pada suatu potongan belum tentu menjadi sisi ringan global di seluruh graf.</p>
  <h4>Definisi &amp; notasi</h4><p>$w(e) \le w(f)$ untuk semua $f \in \delta(S)$ (CLRS, 2022, Bab 21.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi: (1) tulis semua sisi di $\delta(S)$; (2) bandingkan bobotnya; (3) pilih sisi ber-bobot terkecil sebagai sisi ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $\delta(S) = \{(a,c,7), (a,d,4), (b,d,4), (b,c,9)\}$, maka kedua sisi $(a,d)$ dan $(b,d)$ sama-sama sisi ringan bagi potongan tersebut. Latihan: apakah mungkin sebuah potongan pada graf terhubung tidak memiliki sisi ringan? (jawab: tidak mungkin, karena $\delta(S)$ tak kosong dan berhingga).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sisi ringan <em>terbatas</em> (yang hanya melintasi dua subgraf tertentu).</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai dalam pernyataan Teorema Sifat Potongan di Subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sisi teringan di dalam <em>internal</em> $S$ sebagai sisi ringan potongan $(S, V \setminus S)$.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Sifat Potongan (Cut Property) dan bukti pertukaran (<em>exchange</em>)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika $e$ adalah sisi ringan dari potongan yang dihormati oleh himpunan aman $A$, maka $A \cup \{e\}$ tetap aman untuk MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika $e$ adalah sisi ringan dari potongan yang dihormati oleh himpunan aman $A$, maka $A \cup \{e\}$ tetap aman untuk MST.</p>
  <h4>Poin bahasan</h4><p>Misalkan $A \subseteq E(T^*)$ untuk suatu MST $T^*$, dan potongan $(S, V \setminus S)$ tidak dipotong oleh satu pun sisi di $A$; Jika sisi ringan $e = uv$ sudah ada di $T^*$, bukti selesai; Jika $e \notin T^*$, tambahkan $e$ ke $T^*$ sehingga terbentuk siklus tunggal $C$ yang wajib menyeberangi $(S, V\setminus S)$ di sisi lain $e' \in E(T^*) \setminus A$; tukar $e'$ dengan $e$: $T' = (T^* - e') + e$ adalah pohon perentang dengan $w(T') = w(T^*) - w(e') + w(e) \le w(T^*)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$T' = (T^* \setminus \{e'\}) \cup \{e\}$ dengan $w(e) \le w(e') \implies w(T') \le w(T^*)$ (West, 2001, Bab 2.3; CLRS, 2022, Teorema 21.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $T^*$ sudah minimum, berlaku $w(T') = w(T^*)$, sehingga $T'$ juga merupakan MST yang memuat $A \cup \{e\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $G$, jika $S = \{v_1\}$ memiliki sisi insiden berbobot $(3, 6, 8)$, maka sisi berbobot 3 <em>pasti</em> aman untuk suatu MST. Latihan: mengapa siklus $C = P_{T^*}(u,v) + uv$ pasti memuat minimal satu sisi lain $e'$ yang melintasi potongan $(S, V \setminus S)$? (jawab: karena $u \in S$ dan $v \in V \setminus S$, lintasan $P_{T^*}(u,v)$ harus menyeberang dari $S$ ke $V \setminus S$).</p>
  <h4>Batas Cakupan</h4><p>Perhatikan nuansa penting: bila ada bobot kembar, teorema menjamin <em>ada suatu</em> MST yang memuat $e$ (bukan <em>semua</em> MST).</p>
  <h4>Keterkaitan</h4><p>Merupakan teorema bukti utama yang mendasari Bab 6, 8, 11, dan 13.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan 'setiap sisi ringan wajib masuk di <em>semua</em> MST' tanpa syarat bobot berbeda (bisa gagal saat ada bobot kembar).</p>
  </details>

  <details>
  <summary><h3>D. Versi tegas Sifat Potongan saat sisi ringan bersifat unik</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa bila $e$ adalah <em>satu-satunya</em> sisi berbobot minimum pada potongan $(S, V\setminus S)$, maka $e$ wajib berada di **setiap** MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bila $e$ adalah <em>satu-satunya</em> sisi berbobot minimum pada potongan $(S, V\setminus S)$, maka $e$ wajib berada di **setiap** MST.</p>
  <h4>Poin bahasan</h4><p>Dalam argumen pertukaran Subbab 3C, bila $e$ unik minimum di $\delta(S)$, maka $w(e) \lt w(e')$ secara tegas; Akibatnya $w(T') = w(T^*) - w(e') + w(e) \lt w(T^*)$, bertentangan dengan optimalitas $T^*$; Oleh karena itu tidak ada satu pun MST yang boleh meninggalkan $e$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\forall f \in \delta(S) \setminus \{e\},\; w(e) \lt w(f) \implies e \in \bigcap_{T^* \in \text{MST}(G)} E(T^*)$ (Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sisi wajib: jika suatu sisi adalah sisi teringan <em>tunggal</em> pada minimal satu potongan, sisi tersebut tergolong sisi wajib (<em>mandatory edge</em>) di seluruh MST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setiap jembatan graf ($|\delta(S)| = 1$) otomatis menjadi sisi teringan tunggal sehingga wajib hadir di semua MST. Latihan: pada $K_3$ berbobot $(2, 5, 5)$, sisi berbobot 2 wajib ada di semua MST; bagaimana dengan kedua sisi berbobot 5? (jawab: tidak wajib masing-masing, karena ada dua MST berbeda yang masing-masing memilih satu sisi 5).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup klasifikasi sisi 'mungkin di beberapa MST' yang diulas pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan ketunggalan MST pada Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika satu sisi wajib ada di semua MST, maka seluruh MST pasti tunggal.</p>
  </details>

  <details>
  <summary><h3>E. Sisi minimum global dan sisi minimum lokal di tiap simpul</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan Sifat Potongan untuk membuktikan bahwa sisi teringan global dan sisi teringan insiden pada tiap simpul selalu masuk MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Sifat Potongan untuk membuktikan bahwa sisi teringan global dan sisi teringan insiden pada tiap simpul selalu masuk MST.</p>
  <h4>Poin bahasan</h4><p>Ambil $S = \{u\}$ (satu simpul tunggal): potongan $\delta(\{u\})$ tepat adalah himpunan sisi yang insiden pada $u$; Menurut Sifat Potongan, sisi berbobot terkecil yang menyentuh simpul $u$ selalu aman dimasukkan ke dalam suatu MST; Demikian pula, sisi berbobot minimum global di seluruh graf $G$ selalu aman untuk MST.</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta(\{u\}) = \{uv \in E(G)\}$; diterapkan langsung ke $S = \{u\}$ (Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasi praktis: sebelum menjalankan Kruskal atau Prim pada graf kecil, kita dapat langsung menandai sisi teringan tunggal dari setiap simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $G$ dengan 4 simpul, jika simpul $a$ punya sisi $(2, 5, 7)$, sisi berbobot 2 pasti masuk suatu MST; jika simpul $b$ punya $(2, 4, 9)$, sisi berbobot 2 tersebut juga sisi teringan $b$. Latihan: apakah memilih sisi teringan <em>masing-masing</em> simpul sekaligus dapat membentuk siklus? (jawab: ya bila ada bobot kembar! Jika seluruh bobot berbeda, gabungan sisi teringan tiap simpul dijamin bebas siklus dan membentuk hutan — dasar algoritma Borůvka di Bab 13).</p>
  <h4>Batas Cakupan</h4><p>Pencegahan siklus akibat bobot kembar pada Borůvka dibahas tuntas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti kerja langsung dari algoritma Borůvka dan langkah pertama algoritma Prim.</p>
  <h4>Kesalahan umum</h4><p>Mengambil sisi teringan tiap simpul saat ada bobot kembar tanpa memeriksa kemungkinan siklus berbobot sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Sifat Siklus (Cycle Property) dan Sisi Terberat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan pasangan dual dari Sifat Potongan: Sifat Siklus (Cycle Property), yang membuktikan bahwa sisi terberat pada sebuah siklus aman dibuang dari MST.</p>

  <details>
  <summary><h3>A. Definisi sisi berat (heavy edge) pada sebuah siklus</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi sisi berbobot terbesar di antara seluruh sisi yang membentuk satu siklus sederhana $C$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sisi berbobot terbesar di antara seluruh sisi yang membentuk satu siklus sederhana $C$.</p>
  <h4>Poin bahasan</h4><p>Sebuah sisi $e \in E(C)$ disebut **sisi berat (<em>heavy edge</em>)** pada siklus $C$ bila $w(e) = \max_{f \in E(C)} w(f)$; Jika dua atau lebih sisi pada siklus berbagi bobot maksimum yang sama, semuanya tergolong sisi berat; Berbeda dari potongan, sebuah siklus bisa memotong graf secara lokal tanpa menyentuh seluruh simpul.</p>
  <h4>Definisi &amp; notasi</h4><p>$C$ siklus sederhana di $G$; $w(e) \ge w(f)$ untuk semua $f \in E(C)$ (CLRS, 2022, Bab 21, Soal 21-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi: temukan satu siklus sederhana $C$; bandingkan seluruh bobot sisinya; tandai sisi ber-bobot maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada siklus $C_4$ berbobot $(2, 6, 4, 9)$, sisi berbobot 9 adalah sisi berat unik. Latihan: apakah sebuah jembatan (<em>cut-edge</em>) mungkin menjadi sisi berat dari suatu siklus? (jawab: tidak mungkin, karena jembatan tidak terletak pada siklus mana pun).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma pencari siklus negatif Bellman–Ford (Buku 27).</p>
  <h4>Keterkaitan</h4><p>Berpasangan secara simetris dengan definisi sisi ringan di Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Membuang sisi yang merupakan nilai maksimum <em>global</em> padahal sisi tersebut bukan bagian dari siklus (jembatan).</p>
  </details>

  <details>
  <summary><h3>B. Teorema Sifat Siklus (Cycle Property) dan bukti pertukaran</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa sisi terberat pada sembarang siklus $C$ dapat selalu dikecualikan dari suatu MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa sisi terberat pada sembarang siklus $C$ dapat selalu dikecualikan dari suatu MST.</p>
  <h4>Poin bahasan</h4><p>Andaikan $T^*$ suatu MST yang masih memuat sisi berat $e$ dari siklus $C$; Menghapus $e$ dari $T^*$ memecah $T^*$ menjadi tepat dua komponen terhubung $T_1$ dan $T_2$ (potongan $(V(T_1), V(T_2))$); Karena $C - e$ tetap menghubungkan kedua ujung $e$ yang berada di komponen berbeda, pasti ada sisi lain $e' \in E(C) \setminus \{e\}$ yang menyeberangi potongan tersebut; tukar $e$ dengan $e'$: $T' = (T^* - e) + e'$ adalah pohon perentang dengan $w(T') = w(T^*) - w(e) + w(e') \le w(T^*)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$T' = (T^* \setminus \{e\}) \cup \{e'\}$ dengan $w(e') \le w(e)$ (Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Versi tegas: bila $e$ adalah <em>satu-satunya</em> sisi terberat pada siklus $C$ ($w(e) > w(f)$ untuk semua $f \in C - e$), maka $e$ **tidak boleh** berada di MST mana pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga berbobot $(3, 4, 10)$, sisi berbobot 10 adalah satu-satunya sisi terberat sehingga pasti dibuang dari MST. Latihan: pada $C_4$ berbobot $(2, 5, 5, 3)$, dapatkah salah satu sisi berbobot 5 masuk ke MST? (jawab: ya, karena bobot terberat 5 tidak unik — kedua sisi 5 masing-masing masuk di satu MST berbeda).</p>
  <h4>Batas Cakupan</h4><p>Perhatikan bahwa versi tegas membutuhkan ketidaksamaan ketat ($w(e) > w(f)$).</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti utama bagi algoritma <em>Reverse-Delete</em> (Bab 13) dan uji pembaruan MST kedua terbaik (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Membuang <em>seluruh</em> sisi berbobot maksimum sekaligus pada siklus yang memiliki dua sisi berat kembar.</p>
  </details>

  <details>
  <summary><h3>C. Dualitas antara Sifat Potongan dan Sifat Siklus</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara struktural dua teorema kembar dalam teori MST (inklusi aman vs eksklusi aman).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara struktural dua teorema kembar dalam teori MST (inklusi aman vs eksklusi aman).</p>
  <h4>Poin bahasan</h4><p>Sifat Potongan bersifat **konstruktif (menambah)**: pilih sisi <em>teringan</em> di potongan $\delta(S)$; Sifat Siklus bersifat **eliminatif (menghapus)**: buang sisi <em>terberat</em> di siklus $C$; Kedua sifat juga berkorespondensi langsung dengan dualitas siklus–<em>cutset</em> pada graf planar (Buku 22).</p>
  <h4>Definisi &amp; notasi</h4><p>Potongan $\delta(S) \leftrightarrow$ inklusi $\min w$; Siklus $C \leftrightarrow$ eksklusi $\max w$ (Diestel, 2017, Bab 4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: saat graf <em>jarang</em> atau membangun dari nol, Sifat Potongan (Kruskal/Prim) lebih alami; saat graf hanya memiliki sedikit siklus berlebih, Sifat Siklus (<em>Reverse-Delete</em>) sangat cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $K_4$ dikurangi 1 sisi (5 sisi, 2 siklus segitiga), cukup terapkan Sifat Siklus dua kali — satu per segitiga — untuk langsung memperoleh MST. Latihan: jika graf terhubung memiliki $v=8$ dan $e=9$ (hanya 2 siklus berlebih), mana yang lebih cepat dikerjakan manual: Kruskal atau eliminasi Sifat Siklus? (jawab: Sifat Siklus, karena cukup membuang 2 sisi terberat dari 2 siklus yang ada).</p>
  <h4>Batas Cakupan</h4><p>Teori matroid grafis abstrak yang menyatukan keduanya secara aljabar berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 26 dengan dualitas siklus–<em>cutset</em> pada Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Mengira menghapus sisi terberat <em>selalu</em> boleh dilakukan tanpa memastikan sisi tersebut berada di suatu siklus.</p>
  </details>

  <details>
  <summary><h3>D. Aturan <em>Cycle-Exchange</em> untuk uji optimalitas pohon perentang</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan syarat perlu dan cukup (syarat Tarjan) untuk memverifikasi apakah suatu pohon perentang $T$ adalah MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat perlu dan cukup (syarat Tarjan) untuk memverifikasi apakah suatu pohon perentang $T$ adalah MST.</p>
  <h4>Poin bahasan</h4><p>Suatu pohon perentang $T$ disebut **optimal secara lokal siklus** bila untuk setiap sisi luar $e = uv \notin E(T)$, bobot $w(e) \ge w(f)$ bagi setiap sisi $f$ di lintasan tunggal $P_T(u, v)$; Teorema optimalitas: pohon perentang $T$ adalah MST **bila dan hanya bila** syarat siklus tersebut terpenuhi untuk seluruh sisi $e \notin E(T)$; Ini memungkinkan kita memeriksa keabsahan jawaban MST tanpa menjalankan ulang algoritma dari awal.</p>
  <h4>Definisi &amp; notasi</h4><p>$\forall e = uv \in E(G) \setminus E(T),\; \forall f \in P_T(u,v):\; w(e) \ge w(f)$ (West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji optimalitas: (1) daftar semua sisi yang <em>tidak</em> dipilih ($e - v + 1$ sisi); (2) untuk tiap sisi $e=uv$, cari sisi terberat $f^*$ pada jalur $u$–$v$ di $T$; (3) cek apakah $w(e) \ge w(f^*)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_4$ berbobot $(2, 4, 5, 7)$, misalkan pohon uji membuang sisi 5 (total $2+4+7=13$). Cek sisi luar 5: jalur di pohon memuat sisi 7, dan $5 \lt 7$ → gagal! Ganti 7 dengan 5 untuk memperoleh MST berbobot 11. Latihan: bila semua sisi luar $e$ memenuhi $w(e) \ge \max_{f \in P_T(u,v)} w(f)$, apakah dijamin tidak ada pohon perentang lain yang lebih ringan? (jawab: ya, dijamin!).</p>
  <h4>Batas Cakupan</h4><p>Uji <em>lowest common ancestor</em> berkecepatan $O(1)$ untuk memverifikasi secara komputasional berada di Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi pencarian MST kedua terbaik di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji satu sisi luar yang paling ringan dan mengabaikan sisi luar lainnya.</p>
  </details>

  <details>
  <summary><h3>E. Sertifikat optimalitas berbasis potongan (<em>Cut-Optimality</em>)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan syarat perlu dan cukup kembar yang menguji setiap sisi <em>di dalam</em> pohon $T$ terhadap potongan yang diciptakannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan syarat perlu dan cukup kembar yang menguji setiap sisi <em>di dalam</em> pohon $T$ terhadap potongan yang diciptakannya.</p>
  <h4>Poin bahasan</h4><p>Menghapus satu sisi $e \in E(T)$ membelah $V(T)$ menjadi dua komponen $(S_e, V \setminus S_e)$; Pohon perentang $T$ adalah MST bila dan hanya bila untuk setiap $e \in E(T)$, berlaku $w(e) \le w(f)$ bagi setiap sisi lain $f \in \delta(S_e)$; Jumlah pengujian untuk <em>cut-optimality</em> adalah $v - 1$ (ideal untuk graf padat), dibanding $e - v + 1$ untuk <em>cycle-optimality</em> (ideal untuk graf jarang).</p>
  <h4>Definisi &amp; notasi</h4><p>$\forall e \in E(T),\; \forall f \in \delta(S_e):\; w(e) \le w(f)$ (Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan uji: gunakan <em>cycle-optimality</em> bila $e \approx v$; gunakan <em>cut-optimality</em> bila $e \gg v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_4$ dengan $T = \{ab(1), bc(2), cd(3)\}$, memutus $bc(2)$ memisahkan $\{a,b\}$ dari $\{c,d\}$; pastikan seluruh sisi penyeberang ($ac, ad, bd$) berbobot $\ge 2$. Latihan: mengapa seorang pemeriksa cukup mengecek salah satu dari kedua teorema optimalitas tersebut? (jawab: karena keduanya masing-masing merupakan syarat perlu sekaligus cukup).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian LP (<em>Linear Programming duality</em>) dari kedua sertifikat ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perangkat pembuktian sebelum analisis ketunggalan MST di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan syarat pada potongan sembarang yang tidak dihasilkan oleh penghapusan satu sisi $e \in E(T)$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Ketunggalan MST dan Kasus Bobot Kembar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjawab kapan MST bersifat tunggal (unik), bagaimana menangani bobot sisi yang sama, serta cara menghitung banyaknya MST berbeda.</p>

  <details>
  <summary><h3>A. Teorema ketunggalan MST saat semua bobot sisi berbeda</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika setiap sisi graf terhubung memiliki bobot unik yang berbeda satu sama lain, maka MST dijamin tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika setiap sisi graf terhubung memiliki bobot unik yang berbeda satu sama lain, maka MST dijamin tunggal.</p>
  <h4>Poin bahasan</h4><p>Andaikan terdapat dua MST berbeda $T_1 \ne T_2$ dalam graf dengan seluruh bobot berbeda; Pilih sisi $e$ ber-bobot <em>terkecil</em> yang berada di beda simetris $E(T_1) \triangle E(T_2)$ (tanpa mengurangi keumuman, $e \in T_1 \setminus T_2$); Tambahkan $e$ ke $T_2$: terbentuk siklus $C$ yang wajib memuat sisi $e' \in T_2 \setminus T_1$; karena seluruh bobot berbeda dan $e$ minimum di beda simetris, $w(e) \lt w(e')$, sehingga $(T_2 - e') + e$ berbobot lebih kecil dari $T_2$ (kontradiksi!).</p>
  <h4>Definisi &amp; notasi</h4><p>$\forall e_1 \ne e_2,\; w(e_1) \ne w(e_2) \implies |\text{MST}(G)| = 1$ (CLRS, 2022, Bab 21.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penting: syarat 'semua bobot berbeda' adalah **syarat cukup**, bukan syarat perlu (MST masih bisa unik walau ada bobot kembar!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_4$ berbobot $(1, 2, 3, 4)$, MST tunggalnya adalah $\{1, 2, 3\}$. Pada $K_3$ berbobot $(2, 2, 5)$, meskipun ada bobot kembar, MST tetap tunggal yaitu $\{2, 2\}$. Latihan: jika graf terhubung memiliki 2 sisi berbobot sama, apakah MST pasti tidak tunggal? (jawab: tidak pasti; contohnya $K_3$ dengan bobot $(2, 2, 5)$ tetap punya MST unik).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup enumerasi MST dengan bobot kontinu acak.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dengan Bab 3D dan Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim 'bobot sisi berbeda adalah syarat perlu dan cukup' bagi ketunggalan MST.</p>
  </details>

  <details>
  <summary><h3>B. Syarat perlu dan cukup ketunggalan MST (uji sisi wajib)</h3></summary>

  <p><strong>Catatan:</strong> Menentukan secara eksak kapan suatu graf berbobot umum (boleh ada bobot kembar) memiliki tepat satu MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan secara eksak kapan suatu graf berbobot umum (boleh ada bobot kembar) memiliki tepat satu MST.</p>
  <h4>Poin bahasan</h4><p>MST $T$ unik bila dan hanya bila untuk setiap sisi luar $e = uv \notin E(T)$, berlaku pertidaksamaan **ketat** $w(e) > w(f)$ bagi setiap $f \in P_T(u, v)$; Ekuivalennya: pada setiap sisi $e \in E(T)$, $e$ adalah sisi teringan <em>tunggal</em> pada potongan $\delta(S_e)$; Jika ada satu saja sisi luar $e$ yang sama berat dengan sisi terberat di $P_T(u, v)$, maka kedua sisi itu dapat ditukar menghasilkan MST kedua.</p>
  <h4>Definisi &amp; notasi</h4><p>$\forall e = uv \notin E(T),\; w(e) > \max_{f \in P_T(u,v)} w(f)$ (West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji praktis: jalankan <em>cycle-optimality</em> (Bab 4D), lalu periksa apakah ada satu pun tanda kesamaan '$=$'. Bila tidak ada sama sekali, MST unik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_3$ berbobot $(2, 2, 5)$, $T = \{2, 2\}$ dan sisi luar 5 memenuhi $5 > \max(2, 2) = 2$ (unik!). Sebaliknya, pada $K_3$ berbobot $(2, 5, 5)$, sisi luar 5 sama berat dengan sisi 5 di $T$ (tidak unik, ada 2 MST). Latihan: pada $C_4$ berbobot $(3, 3, 7, 7)$, apakah MST bersifat unik? (jawab: tidak; ada 2 MST berbeda yang sama-sama berbobot $3+3+7=13$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup algoritma pemrosesan <em>edge classification</em> massal dalam graf besar.</p>
  <h4>Keterkaitan</h4><p>Memberi jawaban tegas atas pertanyaan lanjutan dari Subbab 5A.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua MST berbeda dapat memiliki bobot total yang berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi sisi: selalu di MST, kadang di MST, atau tak pernah di MST</h3></summary>

  <p><strong>Catatan:</strong> Mengelompokkan seluruh sisi graf berbobot ke dalam tiga kategori berdasarkan partisipasinya dalam himpunan seluruh MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan seluruh sisi graf berbobot ke dalam tiga kategori berdasarkan partisipasinya dalam himpunan seluruh MST.</p>
  <h4>Poin bahasan</h4><p>**Selalu (any/mandatory):** sisi berada di <em>setiap</em> MST (muncul di semua solusi optimal); **Kadang (at-least-one/optional):** sisi berada di sebagian MST namun tidak di MST lain (selalu terkait bobot kembar); **Tak pernah (none/excluded):** sisi tidak pernah berada di satu pun MST (pasti strictly heaviest di suatu siklus).</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi $E(G) = E_{\text{always}} \cup E_{\text{sometimes}} \cup E_{\text{never}}$ (Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur Kruskal berkelompok: saat memproses blok seluruh sisi berbobot $W$ yang sama, sisi yang sudah menghubungkan komponen sama → <em>tak pernah</em>; sisi yang menjadi jembatan di antara komponen pada blok $W$ → <em>selalu</em>; sisanya → <em>kadang</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $K_3$ berbobot $(1, 4, 4)$, sisi 1 adalah <em>selalu</em>, sedangkan kedua sisi 4 sama-sama <em>kadang</em>. Latihan: jika $e$ merupakan satu-satunya sisi pada suatu graf dengan bobot $W = 10$ dan $e$ terpilih oleh Kruskal, apa kategori $e$? (jawab: <em>selalu</em>, karena tidak ada sisi lain berbobot 10 yang dapat menggantikannya).</p>
  <h4>Batas Cakupan</h4><p>Analisis kode program jembatan Tarjan per kelompok bobot berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Sangat membantu memahami mengapa urutan pemecahan seri (<em>tie-breaking</em>) tidak pernah mengubah total bobot MST.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua sisi dalam satu kelompok bobot kembar otomatis berstatus <em>kadang</em> (padahal sisi jembatan di blok itu berstatus <em>selalu</em>).</p>
  </details>

  <details>
  <summary><h3>D. Mengapa urutan <em>tie-breaking</em> menjaga distribusi bobot MST</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan fakta kuat bahwa <em>semua</em> MST pada graf $G$ memiliki multihimpunan bobot sisi yang tepat sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan fakta kuat bahwa <em>semua</em> MST pada graf $G$ memiliki multihimpunan bobot sisi yang tepat sama.</p>
  <h4>Poin bahasan</h4><p>Misalkan dua MST $T_1$ dan $T_2$ memiliki bobot total sama; Jika keduanya diurutkan dari sisi teringan ke terberat: $w(e_1) \le \dots \le w(e_{v-1})$ dan $w(f_1) \le \dots \le w(f_{v-1})$, maka $w(e_k) = w(f_k)$ untuk setiap indeks $k$; Artinya jumlah sisi berbobot $W$ tertentu selalu identik di semua MST.</p>
  <h4>Definisi &amp; notasi</h4><p>Multihimpunan $\{\!\{w(e) : e \in E(T^*)\}\!\}$ invarian terhadap pemilihan $T^* \in \text{MST}(G)$ (CLRS, 2022, Bab 21, Soal 21-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti cepat via Kruskal: saat seluruh sisi berbobot $\le W$ telah diproses, himpunan komponen terhubung yang terbentuk selalu sama terlepas dari urutan <em>tie-breaking</em> di dalam tiap kelompok bobot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_4$ berbobot $(2, 2, 5, 5)$, kedua MST berbeda masing-masing memiliki multihimpunan bobot $\{2, 2, 5\}$ (selalu dua sisi 2 dan satu sisi 5). Latihan: mungkinkah satu MST memiliki bobot $\{1, 5, 5\}$ dan MST lain pada graf yang sama memiliki bobot $\{3, 4, 4\}$ (keduanya jumlah 11)? (jawab: tidak mungkin!).</p>
  <h4>Batas Cakupan</h4><p>Sifat ini tidak berlaku bagi pohon lintasan terpendek (dua jalur terpendek bisa memiliki jumlah sisi berbeda).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan jumlah seluruh MST menggunakan blok bobot di Subbab 5E.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua MST berbeda dapat menukar dua sisi kecil dengan satu sisi besar yang kebetulan berjumlah sama.</p>
  </details>

  <details>
  <summary><h3>E. Menghitung banyaknya MST pada graf berbobot kecil</h3></summary>

  <p><strong>Catatan:</strong> Menghitung tepat banyaknya MST berbeda ketika terdapat bobot sisi yang sama secara sederhana tanpa mendaftar satu per satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tepat banyaknya MST berbeda ketika terdapat bobot sisi yang sama secara sederhana tanpa mendaftar satu per satu.</p>
  <h4>Poin bahasan</h4><p>Proses kelompok bobot dari terkecil ke terbesar mengikuti prinsip Kruskal berkelompok; Untuk setiap kelompok bobot $W$, bentuk graf kontraksi komponen saat ini dan hitung banyak hutan perentang maksimum dari sisi berbobot $W$; Kalikan cacah pilihan dari seluruh kelompok bobot untuk mendapatkan total $|\text{MST}(G)|$.</p>
  <h4>Definisi &amp; notasi</h4><p>$|\text{MST}(G)| = \prod_W k_W$, dengan $k_W$ banyak pilihan bebas siklus maksimum di blok bobot $W$ (Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat: jika sebuah siklus hanya memiliki $m$ sisi terberat yang semuanya berbobot sama (tidak bertumpuk siklus lain), maka blok tersebut memberi faktor pengali $m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf berlian (<em>diamond</em>) $K_4 - e$ dengan semua bobot sisi sama ($w=1$), terdapat tepat $8$ pohon perentang yang seluruhnya merupakan MST (diperoleh dari rumus Kirchhoff/Matrix-Tree atau simetri $K_4$: $16 - 8 = 8$, karena dari $16$ pohon perentang $K_4$ tepat setengahnya memuat sisi $e$ yang dihapus). Latihan: berapa banyak MST pada graf lengkap $K_4$ berbobot seragam? (jawab: $4^{4-2} = 16$ pohon).</p>
  <h4>Batas Cakupan</h4><p>Teorema Matriks-Pohon Kirchhoff umum untuk graf padat besar berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis ketunggalan sebelum masuk ke konstruksi algoritmik Bab 6–13.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan cacah pilihan tiap blok bobot alih-alih mengalikannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kerangka Umum Algoritma Serakah (Generic MST)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan kerangka penyatu (Generic-MST) berbasis himpunan sisi aman sehingga pembaca melihat bahwa Kruskal, Prim, dan Borůvka hanyalah tiga cara berbeda menerapkan satu prinsip yang sama.</p>

  <details>
  <summary><h3>A. Konsep himpunan sisi aman (safe edge) dan invarian loop</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan invarian bahwa himpunan sisi $A$ yang sedang dibangun selalu merupakan himpunan bagian dari suatu MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan invarian bahwa himpunan sisi $A$ yang sedang dibangun selalu merupakan himpunan bagian dari suatu MST.</p>
  <h4>Poin bahasan</h4><p>Mulai dari himpunan kosong $A = \emptyset$ (jelas himpunan bagian dari semua MST); Di setiap iterasi, tambahkan tepat satu sisi aman $e$ sehingga $A \cup \{e\}$ tetap menjadi himpunan bagian dari suatu MST; Setelah tepat $v - 1$ penambahan, $A$ menjadi sebuah MST penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian loop: $\exists T^* \in \text{MST}(G)$ sedemikian sehingga $A \subseteq E(T^*)$ (CLRS, 2022, Bab 21.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola <code>GENERIC-MST(G, w)</code>: <code>A = ∅</code>; selama <code>|A| &lt; v - 1</code>, temukan sisi aman <code>e</code> untuk <code>A</code>, lalu <code>A = A ∪ {e}</code>; kembalikan <code>A</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $v=5$, algoritma selalu berhenti tepat setelah 4 iterasi penambahan sisi aman. Latihan: mengapa sebelum menambahkan sisi $e$, kita tidak boleh hanya memilih sisi teringan dari sisa sisi tanpa memeriksa potongan? (jawab: karena sisi itu mungkin membentuk siklus dengan $A$, sehingga merusak invarian subset MST).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail struktur data implementasi yang baru diulas pada Bab 9 dan Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menyatukan bukti kebenaran Bab 8 (Kruskal), Bab 11 (Prim), dan Bab 13 (Borůvka).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap iterasi harus memilih <em>MST yang sama</em> sepanjang proses (cukup <em>ada suatu</em> MST yang memuat $A$).</p>
  </details>

  <details>
  <summary><h3>B. Konsep potongan yang menghormati himpunan A (<em>respecting a cut</em>)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan syarat 'tidak memotong $A$' yang menghubungkan himpunan $A$ dengan Teorema Sifat Potongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat 'tidak memotong $A$' yang menghubungkan himpunan $A$ dengan Teorema Sifat Potongan.</p>
  <h4>Poin bahasan</h4><p>Potongan $(S, V \setminus S)$ disebut **menghormati (<em>respect</em>)** himpunan $A$ bila tidak ada satu pun sisi di $A$ yang melintasi potongan tersebut; Dengan kata lain, setiap komponen terhubung dari hutan $(V, A)$ seluruhnya berada di dalam $S$ atau seluruhnya di dalam $V \setminus S$; Bila $(S, V \setminus S)$ menghormati $A$ dan $e$ adalah sisi ringan di $\delta(S)$, maka $e$ dijamin aman bagi $A$.</p>
  <h4>Definisi &amp; notasi</h4><p>$A \cap \delta(S) = \emptyset$ (CLRS, 2022, Bab 21.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur jaminan aman: (1) pastikan tidak ada sisi $A$ yang menyeberangi $(S, V \setminus S)$; (2) pastikan $e$ berbobot minimum di $\delta(S)$; (3) simpulkan $e$ aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $A = \{(a,b)\}$ pada $V=\{a,b,c,d\}$, maka potongan $S=\{a,b\}$ menghormati $A$, sedangkan $S=\{a,c\}$ <em>tidak</em> menghormati $A$ karena $(a,b)$ menyeberanginya. Latihan: berapa banyak cara memilih potongan yang menghormati $A = \emptyset$? (jawab: seluruh $2^{v-1} - 1$ potongan tak trivial pada $V$).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau potongan yang memisahkan komponen terhubung dari $(V, A)$.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan logika langsung dari Sifat Potongan (Bab 3C) ke metode <code>GENERIC-MST</code>.</p>
  <h4>Kesalahan umum</h4><p>Memilih sisi teringan pada potongan yang justru sudah ditembus oleh sisi di $A$.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa pendekatan serakah berhasil di MST namun gagal di TSP</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara intuitif mengapa pilihan lokal terbaik selalu berhasil pada MST tetapi tidak selalu pada masalah optimasi graf lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara intuitif mengapa pilihan lokal terbaik selalu berhasil pada MST tetapi tidak selalu pada masalah optimasi graf lain.</p>
  <h4>Poin bahasan</h4><p>Pada MST, daerah layak (hutan) membentuk struktur **matroid** yang memenuhi sifat pertukaran serakah; Pada masalah <em>Traveling Salesman Problem</em> (TSP), memilih sisi teringan berurutan dapat mengunci simpul dalam siklus tertutup dini yang sub-optimal; Oleh karena itu, tidak semua masalah minimasi bobot graf dapat diselesaikan oleh algoritma serakah.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat pilihan serakah (<em>greedy-choice property</em>) + substruktur optimal (CLRS, 2022, Bab 15 & 21).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catatan kehati-hatian: setiap kali memakai strategi serakah pada variasi masalah baru, wajib buktikan ulang lewat argumen pertukaran (<em>exchange argument</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf 4 kota simetris dengan satu sisi mahal penutup, metode serakah <em>nearest neighbor</em> TSP bisa gagal menghasilkan tur terpendek, sedangkan Kruskal selalu sukses menemukan MST. Latihan: jika ada syarat tambahan 'setiap simpul di pohon perentang berderajat maksimal 2' (jalur Hamilton berbobot minimum), apakah Kruskal masih menjamin optimal? (jawab: tidak!).</p>
  <h4>Batas Cakupan</h4><p>Masalah TSP dibahas pada Buku 29; teori matroid lengkap berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mencegah pembaca menyalahgunakan algoritma Kruskal/Prim pada variasi kendala derajat (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Beranggapan bahwa semua masalah optimasi pada graf berbobot dapat diselesaikan dengan memilih sisi terkecil terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Substruktur optimal MST (reduksi dan pemisahan komponen)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika satu sisi aman $e$ ditambahkan ke MST, masalah sisa tetap berupa masalah MST yang lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika satu sisi aman $e$ ditambahkan ke MST, masalah sisa tetap berupa masalah MST yang lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Mengontraksikan sisi $e = uv$ yang diketahui berada di MST menghasilkan graf $G/e$ berorde $v - 1$; Gabungan sisi $e$ dengan sembarang MST dari $G/e$ selalu menghasilkan MST bagi graf asal $G$; Sifat ini mendasari pembuktian rekursif dan algoritma Borůvka.</p>
  <h4>Definisi &amp; notasi</h4><p>$T^* \text{ MST}(G) \text{ dengan } e \in T^* \iff T^*/e \text{ MST}(G/e)$ (Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kontraksi paralel: bila kontraksi $e = uv$ menghasilkan sisi paralel ke simpul $x$, pertahankan hanya yang berbobot $\min(w(ux), w(vx))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga berbobot $(2, 5, 7)$, kontraksikan sisi 2 menjadi satu simpul gabungan; tersisa dua sisi paralel berbobot 5 dan 7 ke simpul ketiga — pilih 5. Maka MST $= \{2, 5\}$. Latihan: jika graf $G$ punya $v=6$ simpul dan kita mengontraksikan 2 sisi aman berturut-turut, berapa banyak sisi yang tersisa untuk dipilih? (jawab: $(6-2)-1 = 3$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Kontraksi sisi untuk karakterisasi planaritas (Teorema Wagner) telah dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara langsung mengapa penyusutan komponen di Borůvka (Bab 13) menghasilkan MST.</p>
  <h4>Kesalahan umum</h4><p>Lupa memilih bobot minimum saat sisi paralel muncul akibat kontraksi dua simpul.</p>
  </details>

  <details>
  <summary><h3>E. Peta tiga keluarga algoritma klasik MST</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara ringkas strategi pemilihan sisi aman pada Kruskal, Prim, dan Borůvka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara ringkas strategi pemilihan sisi aman pada Kruskal, Prim, dan Borůvka.</p>
  <h4>Poin bahasan</h4><p>**Kruskal (1956):** memindai semua sisi secara global dari teringan ke terberat, menolak sisi pembentuk siklus; **Prim (1957):** menumbuhkan satu pohon terhubung tunggal dari satu simpul awal, selalu memilih sisi teringan keluar dari pohon; **Borůvka (1926):** secara serentak di setiap komponen saat ini, memilih satu sisi teringan keluar dari komponen tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga spesialisasi <code>GENERIC-MST</code> (Kruskal, 1956; Prim, 1957; Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan ketiga metode: seluruhnya berhenti tepat pada $|A| = v - 1$ sisi dan selalu menghasilkan bobot total MST yang identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $G$ dengan bobot berbeda, ketiga algoritma meski memilih sisi dalam urutan berbeda selalu berujung pada himpunan $v-1$ sisi yang persis sama. Latihan: di antara ketiga algoritma klasik tersebut, manakah yang menumbuhkan tepat satu pohon terhubung tunggal di setiap langkah? (jawab: algoritma Prim).</p>
  <h4>Batas Cakupan</h4><p>Analisis detail tiap algoritma dibahas terpisah pada Bab 7–13.</p>
  <h4>Keterkaitan</h4><p>Memberikan gambaran besar yang jernih sebelum menelusuri contoh langkah demi langkah.</p>
  <h4>Kesalahan umum</h4><p>Mengira perbedaan urutan pemilihan sisi berarti hasil akhir MST ketiga algoritma bisa berbeda bobot.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Algoritma Kruskal: Langkah Kerja dan Contoh Terhitung</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan algoritma Kruskal (1956) secara menyeluruh dari pengurutan sisi hingga penelusuran tabel langkah demi langkah pada graf berbobot nyata.</p>

  <details>
  <summary><h3>A. Gagasan inti dan pseudokode algoritma Kruskal</h3></summary>

  <p><strong>Catatan:</strong> Menuliskan alur kerja lengkap algoritma Kruskal mulai dari pengurutan sisi hingga kriteria berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan alur kerja lengkap algoritma Kruskal mulai dari pengurutan sisi hingga kriteria berhenti.</p>
  <h4>Poin bahasan</h4><p>Urutkan seluruh $e$ sisi graf berdasarkan bobot menaik (dari terkecil ke terbesar); Mulai dengan hutan kosong $A = \emptyset$ yang berisi $v$ komponen terisolasi; Untuk tiap sisi $uv$ sesuai urutan: jika $u$ dan $v$ masih berada di komponen berbeda, tambahkan $uv$ ke $A$ (gabungkan kedua komponen); jika sama, lewati.</p>
  <h4>Definisi &amp; notasi</h4><p>Kruskal (1956), <em>Proc. AMS</em> 7(1), 48–50; CLRS (2022), Bab 21.2 (Kruskal, 1956, hlm. 48–50; Cormen dkk., 2022, Bab 21.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Optimasi berhenti dini (<em>early stopping</em>): segera hentikan perulangan begitu $|A| = v - 1$, karena seluruh simpul telah terhubung menjadi satu pohon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $v=6, e=15$, bila sisi ke-8 yang diperiksa melengkapi sisi pohon ke-5 ($|A|=5$), tujuh sisi tersisa tidak perlu diperiksa lagi. Latihan: berapa banyak sisi maksimum yang dapat diterima oleh algoritma Kruskal pada graf terhubung 12 simpul? (jawab: tepat $12 - 1 = 11$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Implementasi cepat struktur himpunan saling lepas (DSU) dibahas terpisah di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Merupakan implementasi langsung pertama dari kerangka <code>GENERIC-MST</code> (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Lupa berhenti saat $|A| = v - 1$ (tidak salah secara hasil, tetapi membuang langkah pemeriksaan).</p>
  </details>

  <details>
  <summary><h3>B. Penelusuran langkah demi langkah pada graf 5 simpul</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan secara penuh tabel eksekusi Kruskal pada graf berbobot 5 simpul 7 sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan secara penuh tabel eksekusi Kruskal pada graf berbobot 5 simpul 7 sisi.</p>
  <h4>Poin bahasan</h4><p>Definisikan $V = \{A, B, C, D, E\}$ dan $E = \{AB:1, BC:3, AD:4, BD:2, BE:5, CD:6, DE:2\}$; Urutkan sisi: $AB(1), BD(2), DE(2), BC(3), AD(4), BE(5), CD(6)$; Catat keputusan (Terima/Tolak) dan alasan (komponen yang bergabung atau siklus yang terbentuk) di tiap baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel telusur: <code>(Langkah, Sisi, Bobot, Status, Alasan)</code> (Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hasil telusur: Terima $AB(1)$ → Terima $BD(2)$ → Terima $DE(2)$ → Terima $BC(3)$ (berhenti karena $|A|=4=v-1$). Total bobot $= 1+2+2+3 = 8$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada langkah berikutnya (seandainya tidak berhenti), $AD(4)$ ditolak karena membentuk siklus $A-B-D-A$, $BE(5)$ ditolak (siklus $B-D-E-B$), dan $CD(6)$ ditolak (siklus $C-B-D-C$). Latihan: pada graf yang sama, jika bobot $AD$ diturunkan dari 4 menjadi 1,5, berapakah bobot MST baru? (jawab: terima $AB(1), AD(1{,}5), DE(2), BC(3)$, total $7{,}5$).</p>
  <h4>Batas Cakupan</h4><p>Penelusuran memakai pemeriksaan komponen manual untuk kejelasan konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola baku pengerjaan soal MST manual untuk ujian dan verifikasi.</p>
  <h4>Kesalahan umum</h4><p>Menerima sisi $AD(4)$ hanya karena simpul $A$ dan $D$ belum pernah terhubung <em>langsung</em> (padahal sudah terhubung via $B$).</p>
  </details>

  <details>
  <summary><h3>C. Penelusuran lengkap pada graf 6 simpul dengan banyak penolakan siklus</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketelitian memantau siklus tak langsung yang lebih panjang (panjang 4 dan 5) pada graf 6 simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih ketelitian memantau siklus tak langsung yang lebih panjang (panjang 4 dan 5) pada graf 6 simpul.</p>
  <h4>Poin bahasan</h4><p>Gunakan $V=\{1,2,3,4,5,6\}$ dan sisi: $12(4), 13(2), 23(1), 24(5), 34(8), 35(10), 45(2), 46(6), 56(3)$; Urutan bobot: $23(1), 13(2), 45(2), 56(3), 12(4), 24(5), 46(6), 34(8), 35(10)$; Sisi $12(4)$ membentuk segitiga $1-2-3-1$ (tolak); sisi $46(6)$ membentuk segitiga $4-5-6-4$ (tolak).</p>
  <h4>Definisi &amp; notasi</h4><p>MST: $\{23(1), 13(2), 45(2), 56(3), 24(5)\}$; total $= 1+2+2+3+5 = 13$ (West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Validasi: 6 simpul, 5 sisi terpilih, tidak ada siklus, dan bobot total terverifikasi lewat <em>cycle-optimality</em> (Bab 4D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji sisi luar $46(6)$ terhadap jalur $4-5-6$ di MST (bobot maksimum 3, dan $6 > 3$ lolos); uji $34(8)$ terhadap $3-2-4$ (maksimum 5, dan $8 > 5$ lolos). Latihan: apakah MST pada graf ini bersifat tunggal? (jawab: ya, karena seluruh sisi luar $12(4), 46(6), 34(8), 35(10)$ strictly lebih berat daripada sisi terberat di lintasan MST-nya).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbandingan jejak langkah dengan Prim pada graf ini (dibahas di Bab 10 & 12).</p>
  <h4>Keterkaitan</h4><p>Memperkuat kemampuan mendeteksi siklus melalui pencatatan kelompok komponen.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan penolakan sisi $46(6)$ karena lupa bahwa 4 dan 6 sudah terhubung lewat 5.</p>
  </details>

  <details>
  <summary><h3>D. Menangani kasus bobot sisi sama (tie-breaking) di Kruskal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dampak pengurutan dua atau lebih sisi berbobot sama terhadap pohon hasil Kruskal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak pengurutan dua atau lebih sisi berbobot sama terhadap pohon hasil Kruskal.</p>
  <h4>Poin bahasan</h4><p>Bila dua sisi memiliki bobot sama, urutan relatif keduanya dapat ditentukan bebas (misal leksikografis <code>(u, v)</code>); Pemilihan urutan berbeda dapat menghasilkan himpunan sisi berbeda, namun selalu dengan bobot total MST yang tepat sama; Untuk melacak <em>semua</em> MST, cukup tinjau semua kemungkinan pemilihan pada blok sisi berbobot sama tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan pengurutan stabil berdasarkan $(w(u,v), u, v)$ (CLRS, 2022, Bab 21.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman: selalu tetapkan aturan <em>tie-breaking</em> eksplisit di awal (misal urutan abjad) agar penelusuran dapat direproduksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_4$ dengan sisi $AB(2), BC(2), CD(5), DA(5)$, urutan abjad memilih $AB(2), BC(2), CD(5)$ (bobot 9); membalik urutan bobot 5 memilih $AB(2), BC(2), DA(5)$ (tetap bobot 9). Latihan: pada $K_4$ dengan semua sisi berbobot 3, berapa banyak sisi yang akan diterima dan ditolak oleh Kruskal? (jawab: 3 sisi diterima, 3 sisi ditolak; total bobot selalu 9).</p>
  <h4>Batas Cakupan</h4><p>Penghitungan eksak jumlah MST mengacu kembali ke Bab 5E.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung Bab 5D dengan praktik pengerjaan Kruskal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil Kruskal salah hanya karena satu sisi berbeda dari kunci jawaban yang memakai urutan <em>tie-breaking</em> lain.</p>
  </details>

  <details>
  <summary><h3>E. Pendeteksian siklus manual secara sistematis</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan teknik pewarnaan komponen atau daftar himpunan untuk mencegah kesalahan manusia saat memeriksa siklus di Kruskal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik pewarnaan komponen atau daftar himpunan untuk mencegah kesalahan manusia saat memeriksa siklus di Kruskal.</p>
  <h4>Poin bahasan</h4><p>Tulis daftar awal komponen: <code>{A}, {B}, {C}, ...</code>; Saat menguji sisi <code>u-v</code>, cek apakah <code>u</code> dan <code>v</code> berada dalam tanda kurung <code>{...}</code> yang sama; Jika berbeda, gabungkan dua kurung menjadi satu dan terima sisi; jika sama, tolak sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi dinamis $V = C_1 \sqcup C_2 \sqcup \dots \sqcup C_k$ (Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Invarian jumlah himpunan: awalnya ada $v$ himpunan; setiap sisi diterima mengurangi jumlah himpunan tepat 1; berhenti saat tinggal 1 himpunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <code>{{A,B}, {C,D}, {E}}</code> — uji <code>A-D</code> (beda himpunan → gabung menjadi <code>{{A,B,C,D}, {E}}</code>); uji <code>B-C</code> (sudah sama-sama di <code>{A,B,C,D}</code> → tolak!). Latihan: jika di tengah proses Kruskal pada graf 8 simpul masih terdapat 4 komponen terpisah, berapa sisi yang sudah diterima? (jawab: $8 - 4 = 4$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Struktur data komputer untuk partisi dinamis ini (<em>Union-Find</em>) dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Membuat penelusuran tangan Kruskal tahan kesalahan meski tanpa melihat gambar graf.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggabungkan <em>seluruh</em> anggota kedua himpunan saat menerima sisi jembatan antar dua subpohon.</p>
  </details>

  <details>
  <summary><h3>F. Analisis kompleksitas waktu dasar algoritma Kruskal</h3></summary>

  <p><strong>Catatan:</strong> Menghitung biaya waktu dominan algoritma Kruskal berdasarkan jumlah simpul $v$ dan sisi $e$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya waktu dominan algoritma Kruskal berdasarkan jumlah simpul $v$ dan sisi $e$.</p>
  <h4>Poin bahasan</h4><p>Tahap pengurutan sisi memerlukan waktu $O(e \log e)$; Karena $e \le v^2$ pada graf sederhana, $\log e = O(\log v)$, sehingga $O(e \log e) = O(e \log v)$; Tahap pemeriksaan dan penggabungan komponen dengan DSU (Bab 9) hanya memakan $O(e \alpha(v))$, jauh lebih kecil dari pengurutan.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{Kruskal}} = O(e \log e) = O(e \log v)$ (CLRS, 2022, Bab 21.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sisi-sisi graf sudah terurut sejak awal (atau bobot berupa bilangan bulat kecil untuk <em>counting sort</em>), bagian DSU menjadi dominan dengan waktu hampir linear $O(e \alpha(v))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf jarang ($e \approx 2v$) dengan $v=10^4$, $e \log_2 v \approx 2 \times 10^4 \times 13 \approx 2{,}6 \times 10^5$ operasi — sangat cepat. Latihan: mengapa mengganti $\log e$ dengan $\log v$ sah pada graf sederhana? (jawab: karena $e \le \binom{v}{2} \lt v^2 \implies \log e \lt 2 \log v$).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian fungsi invers Ackermann $\alpha(v)$ sepenuhnya berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perbandingan efisiensi Kruskal vs Prim di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira waktu total Kruskal adalah $O(v^2 \log v)$ meski grafnya sangat jarang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pembuktian Kebenaran Algoritma Kruskal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan secara ketat bahwa algoritma Kruskal selalu berakhir dengan sebuah pohon perentang yang benar-benar memiliki bobot minimum (optimal).</p>

  <details>
  <summary><h3>A. Bukti kelayakan: keluaran Kruskal pasti pohon perentang</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa himpunan sisi $A$ hasil Kruskal bebas siklus dan mencakup seluruh simpul (untuk graf terhubung).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa himpunan sisi $A$ hasil Kruskal bebas siklus dan mencakup seluruh simpul (untuk graf terhubung).</p>
  <h4>Poin bahasan</h4><p>Ketiadaan siklus dijamin langsung oleh syarat seleksi (sisi yang menghubungkan dua simpul dalam komponen sama selalu ditolak); Andaikan saat selesai graf $(V, A)$ tidak terhubung: maka ada dua komponen berbeda; karena graf asal $G$ terhubung, pasti ada sisi $e \in E(G)$ yang menghubungkan keduanya; Sisi $e$ tidak mungkin ditolak oleh Kruskal karena kedua ujungnya berada di komponen berbeda (kontradiksi!).</p>
  <h4>Definisi &amp; notasi</h4><p>$A$ asiklik dan terhubung $\implies A$ pohon perentang (West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat syarat: graf masukan $G$ harus terhubung. Jika $G$ tak terhubung, Kruskal menghasilkan hutan perentang minimum (Bab 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat seluruh $e$ sisi telah diuji pada graf terhubung 7 simpul, pasti telah diterima tepat 6 sisi. Latihan: pada langkah mana Kruskal bisa berhenti tanpa menemukan $v-1$ sisi? (jawab: hanya jika graf masukan $G$ tidak terhubung).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup graf tak berhingga di mana pengurutan sisi mungkin tidak memiliki elemen terkecil.</p>
  <h4>Keterkaitan</h4><p>Menjadi paruh pertama pembuktian kebenaran (kelayakan + optimalitas).</p>
  <h4>Kesalahan umum</h4><p>Hanya membuktikan bahwa Kruskal optimal sambil melupakan bukti bahwa keluarannya pasti terhubung.</p>
  </details>

  <details>
  <summary><h3>B. Bukti optimalitas 1: lewat Sifat Potongan (Cut Property)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan optimalitas Kruskal sebagai kasus khusus langsung dari kerangka <code>GENERIC-MST</code> dan Sifat Potongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan optimalitas Kruskal sebagai kasus khusus langsung dari kerangka <code>GENERIC-MST</code> dan Sifat Potongan.</p>
  <h4>Poin bahasan</h4><p>Misalkan $e = uv$ adalah sisi yang baru saja diterima oleh Kruskal pada himpunan aman saat ini $A$; Tetapkan $S$ sebagai himpunan simpul komponen terhubung di $(V, A)$ yang memuat $u$; karena $uv$ diterima, $v \in V \setminus S$; Potongan $(S, V \setminus S)$ menghormati $A$, dan <em>tidak ada</em> sisi penyeberang $\delta(S)$ yang lebih ringan dari $e$ (sebab seandainya ada, Kruskal sudah memproses dan menerimanya lebih dulu!); maka $e$ adalah sisi ringan di $\delta(S)$ sehingga aman.</p>
  <h4>Definisi &amp; notasi</h4><p>$S = C_A(u)$; $\forall f \in \delta(S),\; w(f) \ge w(e)$ (CLRS, 2022, Bab 21.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Melalui induksi, setelah setiap langkah $A$ tetap menjadi himpunan bagian dari suatu MST, sehingga di akhir $|A|=v-1$ wajib berupa MST.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada langkah <code>AB(1)</code> diterima, $S=\{A\}$ dan $AB$ jelas teringan di $\delta(\{A\})$. Saat <code>BC(3)</code> diterima pada Bab 7B, $S=\{C\}$, dan sisi lain ke $C$ adalah <code>CD(6)</code> yang lebih berat dari 3. Latihan: mengapa tidak ada sisi penyeberang $\delta(S)$ yang lebih ringan dari $e$ yang pernah <em>ditolak</em> sebelumnya? (jawab: karena jika ia melintasi $(S, V \setminus S)$, kedua ujungnya pasti di komponen berbeda sehingga akan diterima, bukan ditolak!).</p>
  <h4>Batas Cakupan</h4><p>Bukti ini memakai versi non-ketat Sifat Potongan sehingga langsung berlaku pula untuk bobot kembar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung Bab 3C, Bab 6B, dan Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Lupa menjelaskan mengapa sisi penyeberang yang lebih ringan tidak mungkin pernah <em>ditolak</em> pada iterasi sebelumnya.</p>
  </details>

  <details>
  <summary><h3>C. Bukti optimalitas 2: argumen pertukaran langsung (greedy-stays-ahead)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan bukti alternatif klasik oleh Kruskal (1956) yang membandingkan keluaran Kruskal $T$ terhadap sembarang MST $T^*$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan bukti alternatif klasik oleh Kruskal (1956) yang membandingkan keluaran Kruskal $T$ terhadap sembarang MST $T^*$.</p>
  <h4>Poin bahasan</h4><p>Jika $T = T^*$, bukti selesai; bila $T \ne T^*$, pilih sisi pertama $e_k$ yang dipilih Kruskal tetapi tidak ada di $T^*$; Tambahkan $e_k$ ke $T^*$: terbentuk siklus $C$ yang wajib memuat sisi $e' \in T^* \setminus T$; Karena $T$ bebas siklus, tidak semua sisi $C$ bisa berada di $T$; sisi $e'$ belum dipilih Kruskal hingga langkah $k$, sehingga $w(e_k) \le w(e')$.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_1 = (T^* \setminus \{e'\}) \cup \{e_k\}$ dengan $|E(T_1) \cap E(T)| > |E(T^*) \cap E(T)|$ (Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $w(T_1) \le w(T^*)$, maka $T_1$ tetap MST namun lebih mirip dengan $T$; ulangi langkah ini hingga seluruh sisi sama ($T = T_m$), terbukti $w(T) = w(T^*)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $T$ dan $T^*$ berbeda pada 2 pasang sisi, maksimal diperlukan 2 langkah pertukaran untuk mengubah $T^*$ menjadi $T$ tanpa menaikkan bobot. Latihan: mengapa $e'$ tidak mungkin sudah <em>ditolak</em> oleh Kruskal sebelum langkah ke-$k$? (jawab: karena seandainya $e'$ lebih ringan dari $e_k$, $e'$ hanya bisa ditolak jika kedua ujungnya sudah terhubung oleh sisi-sisi $\{e_1, \dots, e_{k-1}\} \subseteq T^*$, yang berarti $T^*$ sendiri memuat siklus — kontradiksi!).</p>
  <h4>Batas Cakupan</h4><p>Teknik <em>exchange argument</em> ini sangat umum dipakai pada pembuktian algoritma serakah lainnya.</p>
  <h4>Keterkaitan</h4><p>Memberi pembaca dua pendekatan bukti lengkap (via <em>Cut Property</em> dan via pertukaran langsung).</p>
  <h4>Kesalahan umum</h4><p>Melupakan kemungkinan bahwa sisi $e'$ di $T^*$ sebenarnya telah diuji dan ditolak sebelum langkah ke-$k$.</p>
  </details>

  <details>
  <summary><h3>D. Kruskal untuk graf ber-bobot negatif: apakah bukti tetap berlaku?</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa seluruh asumsi dalam kedua bukti kebenaran untuk memastikan ketiadaan syarat $w(e) > 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa seluruh asumsi dalam kedua bukti kebenaran untuk memastikan ketiadaan syarat $w(e) > 0$.</p>
  <h4>Poin bahasan</h4><p>Baik bukti <em>Cut Property</em> (Bab 8B) maupun bukti pertukaran (Bab 8C) hanya menggunakan sifat **urutan** bilangan riil ($w(e) \le w(e')$); Tidak ada satu pun langkah bukti yang mengasumsikan bobot bernilai positif atau tak negatif; Oleh karena itu, Kruskal tetap 100% optimal bila sebagian atau seluruh bobot sisi bernilai negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$w: E \to \mathbb{R}$ mencakup negatif, nol, maupun positif (CLRS, 2022, Bab 21.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: pada masalah lintasan terpendek (Buku 27), sisi negatif <em>merusak</em> algoritma Dijkstra; pada MST, sisi negatif sama sekali tidak merusak Kruskal maupun Prim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: segitiga berbobot $(-5, -2, 3)$ — Kruskal memilih $-5$ dan $-2$ dengan bobot total $-7$ (jelas minimum). Latihan: mengapa siklus berbobot negatif tidak merusak masalah MST? (jawab: karena MST melarang masuknya siklus apa pun).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan transformasi pergeseran bobot disajikan lebih rinci pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perbedaan penting MST terhadap Dijkstra (Buku 27).</p>
  <h4>Kesalahan umum</h4><p>Mengira kita wajib menggeser semua bobot negatif menjadi positif sebelum menjalankan Kruskal.</p>
  </details>

  <details>
  <summary><h3>E. Latihan diagnostik: menguji modifikasi rusak pada Kruskal</h3></summary>

  <p><strong>Catatan:</strong> Memahami rapuhnya bukti jika salah satu syarat inti Kruskal dilanggar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami rapuhnya bukti jika salah satu syarat inti Kruskal dilanggar.</p>
  <h4>Poin bahasan</h4><p>Uji varian 1: bagaimana jika Kruskal <em>tidak</em> berhenti dan tetap menerima sisi ber-bobot negatif pembentuk siklus? → gagal karena hasil bukan pohon; Uji varian 2: bagaimana jika Kruskal diurutkan <em>menurun</em> tapi masih meminimumkan bobot? → menghasilkan MST maksimum, bukan minimum; Uji varian 3: bagaimana jika graf memiliki kendala derajat maksimum $\Delta(T) \le k$? → bukti pertukaran rusak karena menukar sisi bisa melanggar batas derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis batas validitas bukti serakah (West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap perubahan aturan seleksi wajib dicek kembali pada langkah: apakah $(T^* - e') + e$ masih tergolong solusi <em>layak</em>?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $K_{1,3}$ ditambah 3 sisi berat antar daun, jika diwajibkan $\Delta(T) \le 2$, menukar sisi ke dalam bisa membuat suatu simpul berderajat 3 sehingga melanggar kendala. Latihan: bila Kruskal dijalankan dengan mengabaikan urutan bobot (urutan acak), apa yang dihasilkan? (jawab: sebuah pohon perentang sembarang, bukan MST — kembali ke ranah Buku 25).</p>
  <h4>Batas Cakupan</h4><p>Strategi penanganan variasi kendala sisi wajib/terlarang diulas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis teoritis Kruskal sebelum beralih ke struktur data <em>Disjoint Set Union</em> di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memodifikasi aturan Kruskal untuk kasus khusus tanpa menguji kembali keabsahan langkah pertukarannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Konsep Disjoint Set Union (Union-Find) untuk Kruskal</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan secara konseptual struktur data Disjoint Set Union (Union-Find) yang memungkinkan Kruskal memeriksa siklus dan menggabungkan komponen secara hampir seketika.</p>

  <details>
  <summary><h3>A. Tiga operasi dasar: Make-Set, Find, dan Union</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan antarmuka konseptual DSU untuk melacak partisi komponen terhubung dalam Kruskal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan antarmuka konseptual DSU untuk melacak partisi komponen terhubung dalam Kruskal.</p>
  <h4>Poin bahasan</h4><p><code>Make-Set(x)</code>: membentuk himpunan tunggal <code>{x}</code> bagi setiap simpul $x \in V$ di awal algoritma; <code>Find(x)</code>: mengembalikan label <em>wakil</em> (<em>representative/root</em>) dari komponen yang saat ini memuat <code>x</code>; <code>Union(x, y)</code>: menggabungkan komponen milik <code>x</code> dan komponen milik <code>y</code> menjadi satu komponen tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam Kruskal: terima <code>uv</code> $\iff \text{Find}(u) \ne \text{Find}(v)$, lalu jalankan <code>Union(u, v)</code> (CLRS, 2022, Bab 19.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan ke tabel manual Bab 7E: <code>Find(u) == Find(v)</code> tepat berarti <code>u</code> dan <code>v</code> berada dalam tanda kurung <code>{...}</code> yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah <code>Make-Set(1..4)</code>, panggil <code>Union(1,2)</code> dan <code>Union(2,3)</code>; maka <code>Find(1) == Find(3)</code> (sama), tetapi <code>Find(1) != Find(4)</code> (beda). Latihan: pada graf terhubung berorde $v$, berapa kali total <code>Union</code> yang sukses dijalankan oleh Kruskal? (jawab: tepat $v - 1$ kali).</p>
  <h4>Batas Cakupan</h4><p>Hanya dibahas secara konseptual matematis; kode produksi C++/Python berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara langsung mengapa pemeriksaan siklus Kruskal dapat dilakukan jauh lebih cepat daripada DFS ulang.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan <code>Union(u, v)</code> tanpa memeriksa <code>Find(u) != Find(v)</code> lebih dulu (dapat menggabungkan simpul dengan dirinya sendiri).</p>
  </details>

  <details>
  <summary><h3>B. Representasi hutan berakar induk (<em>parent pointers</em>)</h3></summary>

  <p><strong>Catatan:</strong> Memvisualisasikan setiap komponen DSU sebagai sebuah pohon berakar terbalik di mana setiap simpul menunjuk ke induknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvisualisasikan setiap komponen DSU sebagai sebuah pohon berakar terbalik di mana setiap simpul menunjuk ke induknya.</p>
  <h4>Poin bahasan</h4><p>Setiap elemen menyimpan satu petunjuk <code>parent[x]</code> menuju atas; akar menunjuk ke dirinya sendiri (<code>parent[r] == r</code>); Operasi <code>Find(x)</code> menelusuri rantai petunjuk <code>parent</code> ke atas hingga mencapai akar wakil; Operasi <code>Union(x, y)</code> cukup mengarahkan akar satu pohon menjadi anak dari akar pohon lainnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon perwakilan DSU (CLRS, 2022, Bab 19.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelemahan versi naif: bila selalu menempelkan pohon besar di bawah pohon kecil, pohon dapat merosot menjadi rantai tinggi $v-1$, membuat <code>Find</code> melambat menjadi $O(v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rantai <code>1 -&gt; 2 -&gt; 3 -&gt; 4</code> (4 sebagai akar) membutuhkan 3 lompatan untuk <code>Find(1)</code>. Latihan: jika dua pohon berakar masing-masing berakar di <code>r1</code> dan <code>r2</code>, berapa banyak perubahan petunjuk <code>parent</code> yang dibutuhkan untuk <code>Union(r1, r2)</code>? (jawab: tepat 1 perubahan petunjuk).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur <em>linked-list</em> DSU alternatif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung konsep pohon berakar dari Buku 24 dengan implementasi algoritma graf.</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan petunjuk <code>parent[u] = v</code> langsung pada simpul non-akar alih-alih pada akarnya <code>Find(u)</code> dan <code>Find(v)</code>.</p>
  </details>

  <details>
  <summary><h3>C. Heuristik <em>Union by Rank</em> (penggabungan pohon pendek ke tinggi)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah pembentukan rantai tinggi saat menggabungkan dua pohon perwakilan DSU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pembentukan rantai tinggi saat menggabungkan dua pohon perwakilan DSU.</p>
  <h4>Poin bahasan</h4><p>Simpan batas atas tinggi pohon tiap akar pada label <code>rank[r]</code>; Saat <code>Union(r1, r2)</code>, selalu jadikan akar ber-<code>rank</code> <em>lebih kecil</em> sebagai anak dari akar ber-<code>rank</code> <em>lebih besar</em>; Nilai <code>rank</code> hanya bertambah $+1$ ketika kedua pohon memiliki <code>rank</code> yang tepat sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Lema batas tinggi: pohon ber-<code>rank</code> $k$ memiliki minimal $2^k$ simpul $\implies \text{height} \le \lfloor \log_2 v \rfloor$ (CLRS, 2022, Bab 19.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dampak: menggabungkan pohon tinggi 2 dengan pohon tinggi 1 menghasilkan pohon tetap bertinggi 2 (bukan 3).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $v = 1.024$ simpul, <em>union by rank</em> menjamin tinggi setiap pohon DSU tidak pernah melebihi $\log_2 1024 = 10$. Latihan: berapakah jumlah simpul minimum yang diperlukan agar sebuah akar dapat mencapai <code>rank = 4</code>? (jawab: $2^4 = 16$ simpul).</p>
  <h4>Batas Cakupan</h4><p>Varian <em>union by size</em> (membandingkan banyak simpul) memiliki jaminan batas tinggi logaritmik yang sama.</p>
  <h4>Keterkaitan</h4><p>Memastikan setiap operasi <code>Find</code> dan <code>Union</code> terjamin paling lambat $O(\log v)$.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan <code>rank</code> sebesar $+1$ setiap kali <code>Union</code> dipanggil, padahal hanya naik bila kedua <code>rank</code> sama.</p>
  </details>

  <details>
  <summary><h3>D. Heuristik <em>Path Compression</em> (pemampatan jalur saat Find)</h3></summary>

  <p><strong>Catatan:</strong> Memahami bagaimana menempelkan langsung simpul yang dilalui ke akar memangkas waktu pencarian berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana menempelkan langsung simpul yang dilalui ke akar memangkas waktu pencarian berikutnya.</p>
  <h4>Poin bahasan</h4><p>Saat <code>Find(x)</code> menelusuri lintasan naik menuju akar <code>r</code>, ubah seluruh <code>parent</code> simpul di lintasan itu agar langsung menunjuk ke <code>r</code>; Tinggi pohon menyusut drastis menjadi hampir datar tanpa memengaruhi keanggotaan himpunan; Operasi ini tidak mengubah nilai <code>rank</code> (sehingga <code>rank</code> tetap menjadi batas atas tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi <em>union by rank</em> + <em>path compression</em>: $m$ operasi pada $v$ simpul membutuhkan $O(m \alpha(v))$ (CLRS, 2022, Bab 19.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catatan nilai $\alpha(v)$: untuk seluruh nilai $v$ praktis di alam semesta ($v \le 10^{80}$), fungsi invers Ackermann $\alpha(v) \le 4$ (praktis konstan!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada rantai <code>1 -&gt; 2 -&gt; 3 -&gt; 4</code>, pemanggilan <code>Find(1)</code> meratakannya menjadi <code>1 -&gt; 4</code>, <code>2 -&gt; 4</code>, <code>3 -&gt; 4</code>, sehingga <code>Find(2)</code> berikutnya hanya butuh 1 langkah. Latihan: apakah <em>path compression</em> mengubah hasil dari <code>Find(x)</code>? (jawab: tidak; akar wakil seluruh simpul tetap persis sama).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal batas $O(m \alpha(v))$ oleh Tarjan (1975) berada di tingkat analisis algoritma lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi gambaran utuh efisiensi Kruskal dari konsep hingga praktik modern.</p>
  <h4>Kesalahan umum</h4><p>Menyangka <em>path compression</em> memperbaiki kompleksitas <em>pengurutan</em> sisi $O(e \log e)$ di Kruskal.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan biaya DSU di dalam Kruskal</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan total waktu DSU terhadap waktu pengurutan sisi untuk mengidentifikasi leher botol (<em>bottleneck</em>) Kruskal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan total waktu DSU terhadap waktu pengurutan sisi untuk mengidentifikasi leher botol (<em>bottleneck</em>) Kruskal.</p>
  <h4>Poin bahasan</h4><p>Dalam Kruskal: $v$ kali <code>Make-Set</code>, paling banyak $2e$ kali <code>Find</code>, dan tepat $v - 1$ kali <code>Union</code> yang sukses; Dengan <em>union by rank</em> + <em>path compression</em>, seluruh operasi DSU hanya menelan $O((v + e) \alpha(v))$; Karena pengurutan sisi memakan $O(e \log e)$, tahap pengurutan tetap menjadi faktor dominan waktu jalan Kruskal.</p>
  <h4>Definisi &amp; notasi</h4><p>Total waktu: $O(e \log e) + O((v + e)\alpha(v)) = O(e \log v)$ (CLRS, 2022, Bab 21.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kesimpulan praktis: jika input sisi sudah terurut sebelumnya, Kruskal dengan DSU berjalan dalam waktu hampir linear terhadap jumlah sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $v=1000, e=5000$, <code>Make-Set</code> $= 1000$, <code>Union</code> sukses $= 999$, dan <code>Find</code> $\le 10000$ panggilan. Latihan: bagian mana dari Kruskal yang menjadi paling lambat ketika sisi-sisi graf sudah diberikan dalam keadaan terurut? (jawab: bagian operasi DSU $O(e \alpha(v))$).</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian Kruskal sebelum memasuki algoritma kedua: Prim (Bab 10–11).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup yang rapi untuk paruh pertama buku.</p>
  <h4>Kesalahan umum</h4><p>Berusaha mempercepat Kruskal pada graf tak terurut dengan hanya mengoptimasi DSU sambil mengabaikan biaya pengurutan sisi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Algoritma Prim: Pertumbuhan Satu Pohon dari Akar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan algoritma Prim (1957) yang menumbuhkan satu pohon tunggal secara bertahap dari satu simpul akar dengan selalu menambahkan sisi ringan yang menyeberangi potongan pohon sementara dan komplemennya.</p>

  <details>
  <summary><h3>A. Gagasan inti dan perbedaan sudut pandang terhadap Kruskal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan strategi pertumbuhan satu komponen tunggal dari simpul akar dan membandingkan sudut pandangnya dengan pendekatan penyatuan komponen pada Kruskal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan strategi pertumbuhan satu komponen tunggal dari simpul akar dan membandingkan sudut pandangnya dengan pendekatan penyatuan komponen pada Kruskal.</p>
  <h4>Poin bahasan</h4><p>Algoritma Prim menjaga tepat satu pohon sementara $A$ yang berakar di simpul awal $r \in V$; Pada setiap langkah, Prim mencari sisi berbobot minimum yang menghubungkan satu simpul di dalam $V(A)$ dengan satu simpul di luar $V(A)$; Berbeda dari Kruskal yang boleh membentuk banyak potongan hutan sekaligus, himpunan sisi $A$ pada Prim selalu terhubung di setiap iterasi; Pendekatan ini meniru prinsip potongan (<em>cut property</em>) secara langsung dengan potongan $(V(A), V \setminus V(A))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon sementara $T_k = (S_k, A_k)$ dengan $S_0 = \{r\}$, $A_0 = \emptyset$, serta potongan aktif $C_k = (S_k, V \setminus S_k)$ (Prim, 1957, hlm. 1389–1391; Cormen dkk., 2022, Bab 21.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan sisi langkah ke-$k$: $e_k = \arg\min\{w(u,v) : u \in S_k,\; v \in V \setminus S_k\}$; pembaruan: $S_{k+1} = S_k \cup \{v\}$, $A_{k+1} = A_k \cup \{e_k\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $S_0 = \{a\}$ dan sisi keluar $a$ adalah $ab$ (4), $ac$ (2), dan $ad$ (7), maka Prim langsung memilih $ac$ sehingga $S_1 = \{a, c\}$. Latihan: setelah $n-1$ langkah pada graf terhubung berorde $n$, berapa banyak simpul di $V \setminus S_{n-1}$? (jawab: tepat $0$ simpul, karena $|S_0|=1$ sehingga $|S_{n-1}|=n$).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal kebenaran Prim dibahas tersendiri pada Bab 11; implementasi kode produksi Fibonacci heap berada di luar cakupan (ranah Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat potongan Bab 3 dan kerangka Generic-MST Bab 6 ke dalam algoritma konkret kedua setelah Kruskal (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengira Prim boleh memilih sisi yang menghubungkan dua simpul yang sama-sama sudah berada di luar $S_k$.</p>
  </details>

  <details>
  <summary><h3>B. Struktur data konseptual: kunci jarak, induk, dan antrean prioritas</h3></summary>

  <p><strong>Catatan:</strong> Merinci variabel status tiap simpul (<code>key</code>, <code>parent</code>, dan keanggotaan antrean $Q$) yang diperlukan untuk melacak sisi termurah menuju pohon sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merinci variabel status tiap simpul (<code>key</code>, <code>parent</code>, dan keanggotaan antrean $Q$) yang diperlukan untuk melacak sisi termurah menuju pohon sementara.</p>
  <h4>Poin bahasan</h4><p>Setiap simpul $v \in V$ menyimpan nilai <code>key[v]</code>, yakni bobot sisi minimum yang diketahui menghubungkan $v$ ke suatu simpul di $S$; Setiap simpul juga menyimpan petunjuk <code>parent[v]</code> yang mencatat ujung sisi di dalam $S$ pemberi bobot <code>key[v]</code> tersebut; Antrean prioritas minimum $Q$ menyimpan seluruh simpul yang belum masuk ke $S$, diurutkan berdasarkan nilai <code>key</code>; Konsep <code>key</code> berbeda dari jarak akumulatif $d[v]$ pada Dijkstra karena hanya mencatat bobot <em>satu</em> sisi tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kunci $\text{key}(v) = \min(\{w(u,v) : u \in S\} \cup \{\infty\})$, petunjuk induk $\pi(v) \in S \cup \{\text{NIL}\}$, dan antrean $Q = V \setminus S$ (Cormen dkk., 2022, Bab 21.2; Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Inisialisasi: untuk semua $v \in V$, $\text{key}[v] \leftarrow \infty$ dan $\pi[v] \leftarrow \text{NIL}$; untuk akar $r$, $\text{key}[r] \leftarrow 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: setelah $r=a$ diekstrak dari $Q$, tetangga $b$ dengan $w(a,b)=4$ diperbarui menjadi $\text{key}[b]=4, \pi[b]=a$. Latihan: apa nilai <code>key[v]</code> bagi simpul $v$ yang belum bertetangga dengan satu pun simpul di $S$? (jawab: $\infty$).</p>
  <h4>Batas Cakupan</h4><p>Detail representasi larik atau biner heap hanya disinggung secara konseptual; kode program lengkap bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembeda utama saat membandingkan Prim dan Dijkstra di Buku 27.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan <code>key[u] + w(u,v)</code> saat pembaruan relaksasi seperti pada Dijkstra alih-alih membandingkan <code>w(u,v)</code> saja.</p>
  </details>

  <details>
  <summary><h3>C. Pseudokode konseptual Prim dan operasi Extract-Min / Decrease-Key</h3></summary>

  <p><strong>Catatan:</strong> Menuliskan alur langkah demi langkah algoritma Prim dalam pseudokode konseptual yang mudah ditelusuri dengan tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan alur langkah demi langkah algoritma Prim dalam pseudokode konseptual yang mudah ditelusuri dengan tangan.</p>
  <h4>Poin bahasan</h4><p>Loop utama berjalan selama antrean $Q$ belum kosong: ambil simpul $u$ dengan nilai <code>key[u]</code> terkecil (<code>Extract-Min</code>); Setelah $u$ masuk ke pohon sementara $S$, periksa setiap tetangga $v$ milik $u$; Jika $v$ masih berada di $Q$ dan $w(u,v) \lt \text{key}[v]$, perbarui $\pi[v] \leftarrow u$ dan turunkan $\text{key}[v] \leftarrow w(u,v)$ (<code>Decrease-Key</code>); Saat $Q$ kosong, himpunan sisi $A = \{(\pi[v], v) : v \in V \setminus \{r\}\}$ membentuk MST.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur $\text{MST-Prim}(G, w, r)$ dengan operasi dasar <code>Extract-Min(Q)</code> dan <code>Decrease-Key(Q, v, w(u,v))</code> (Cormen dkk., 2022, Bab 21.2; Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat pembaruan tetangga $v \in \text{Adj}[u]$: $(v \in Q) \land (w(u,v) \lt \text{key}[v]) \implies \pi[v] \leftarrow u,\; \text{key}[v] \leftarrow w(u,v)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $\text{key}[c]=6$ (dari $b$) lalu $d$ masuk ke $S$ dengan $w(d,c)=3$, karena $3 \lt 6$ dan $c \in Q$, maka $\text{key}[c]$ turun menjadi $3$ dengan $\pi[c]=d$. Latihan: mengapa syarat $v \in Q$ wajib diperiksa? (jawab: agar tidak mengubah induk simpul yang sudah final di pohon $S$).</p>
  <h4>Batas Cakupan</h4><p>Optimasi struktur data heap lanjutan untuk meminimalkan biaya <code>Decrease-Key</code> dibahas secara ringkas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Memperjelas transisi dari teori potongan (Bab 3) menuju eksekusi algoritmik.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah $v$ masih berada di $Q$, sehingga berisiko menimpa <code>parent[v]</code> milik simpul yang sudah dikunci.</p>
  </details>

  <details>
  <summary><h3>D. Contoh terhitung langkah demi langkah pada graf 6 simpul</h3></summary>

  <p><strong>Catatan:</strong> Melatih penelusuran tabel iterasi Prim secara penuh pada graf terhubung berorde 6 dari akar tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penelusuran tabel iterasi Prim secara penuh pada graf terhubung berorde 6 dari akar tertentu.</p>
  <h4>Poin bahasan</h4><p>Gunakan graf 6 simpul $V=\{A,B,C,D,E,F\}$ dengan sisi: $AB=4, AC=2, BC=1, BD=5, CD=8, CE=10, DE=2, DF=6, EF=3$; Mulai dari akar $A$: <code>key[A]=0</code>, sisanya $\infty$. Iterasi 1 mengambil $A$, memperbarui $B(4,A)$ dan $C(2,A)$; Iterasi 2 mengambil $C$ (bobot 2), memperbarui $B(1,C)$, $D(8,C)$, dan $E(10,C)$; Iterasi 3 mengambil $B$ (bobot 1), memperbarui $D(5,B)$; Iterasi 4 mengambil $D$ (bobot 5), memperbarui $E(2,D)$ dan $F(6,D)$; Iterasi 5 mengambil $E$ (bobot 2), memperbarui $F(3,E)$; Iterasi 6 mengambil $F$ (bobot 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan ekstraksi $\langle A, C, B, D, E, F \rangle$ dengan himpunan sisi MST $T = \{AC, CB, BD, DE, EF\}$ (Rosen, 2019, Bab 11.5; Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total bobot MST: $w(T) = w(A,C) + w(C,B) + w(B,D) + w(D,E) + w(E,F) = 2 + 1 + 5 + 2 + 3 = 13$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh verifikasi: tidak ada sisi yang lebih murah di luar $T$ yang dapat menggantikan sisi pada jalurnya ($AB=4 \gt 2$, $CD=8 \gt 5$, $DF=6 \gt 3$, $CE=10 \gt 5$). Latihan: jika sisi $CF$ berbobot $1$ ditambahkan ke graf, sisi mana di $T$ yang tergantikan? (jawab: pada siklus fundamental $C-B-D-E-F-C$, sisi terberat adalah $BD=5$, sehingga $BD$ diganti $CF=1$ dan bobot total baru menjadi $13-5+1=9$).</p>
  <h4>Batas Cakupan</h4><p>Contoh ini mengasumsikan graf sederhana tak berarah dan terhubung.</p>
  <h4>Keterkaitan</h4><p>Memberikan contoh pembanding langsung untuk analisis Kruskal vs Prim pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Keliru mencatat $AB=4$ tetap sebagai sisi MST padahal <code>key[B]</code> sudah diturunkan menjadi $1$ melalui simpul $C$.</p>
  </details>

  <details>
  <summary><h3>E. Penanganan bobot kembar dan determinisme antrean</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis bagaimana aturan pemecah seri pada antrean prioritas memengaruhi bentuk MST ketika terdapat sisi berbobot sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana aturan pemecah seri pada antrean prioritas memengaruhi bentuk MST ketika terdapat sisi berbobot sama.</p>
  <h4>Poin bahasan</h4><p>Jika dua simpul di $Q$ memiliki nilai <code>key</code> minimum yang sama persis, <code>Extract-Min</code> boleh memilih salah satunya; Perubahan urutan pemilihan saat seri dapat menghasilkan MST yang berbeda bentuknya, tetapi total bobotnya selalu identik; Pada kondisi <code>Decrease-Key</code>, penggunaan ketidaksamaan ketat $w(u,v) \lt \text{key}[v]$ menghindari penggantian induk yang tidak perlu saat bobot sama; Untuk keterulangan hasil pada soal ujian atau eksperimen, urutan leksikografis nama simpul umum dipakai sebagai pemecah seri.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pemecah seri (<em>tie-breaking</em>) leksikografis pada $\arg\min_{v \in Q} \text{key}[v]$ dan kondisi pembaruan ketat $w(u,v) \lt \text{key}[v]$ (Cormen dkk., 2022, Bab 21.2; West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $w(u,v) = \text{key}[v]$, mempertahankan $(\text{key}[v], \pi[v])$ lama menjaga invariansi sisi ringan dan menghemat operasi pembaruan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bujur sangkar $C_4$ dengan semua sisi berbobot $3$, dari akar $A$ baik $B$ maupun $D$ memiliki <code>key=3</code>. Memilih $B$ lalu $C$ lalu $D$ menghasilkan jalur $A-B-C-D$ berbobot $9$. Latihan: apa hasil jalur bila $D$ dipilih terlebih dahulu? (jawab: $A-D-C-B$, tetap berbobot $9$).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi umum jumlah MST pada bobot kembar sudah dibahas mendalam di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur Bab 10C agar bebas ambiguitas saat dijalankan pada graf dengan bobot duplikat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa dua hasil MST berbeda akibat bobot kembar berarti salah satu eksekusi Prim keliru.</p>
  </details>

  <details>
  <summary><h3>F. Kompleksitas waktu konseptual berdasarkan representasi antrean</h3></summary>

  <p><strong>Catatan:</strong> Merangkum orde kompleksitas waktu Prim untuk tiga representasi dasar antrean prioritas tanpa menyelami kode implementasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum orde kompleksitas waktu Prim untuk tiga representasi dasar antrean prioritas tanpa menyelami kode implementasi.</p>
  <h4>Poin bahasan</h4><p>Dengan larik sederhana (pencarian minimum linear), <code>Extract-Min</code> berjalan $O(|V|)$ sebanyak $|V|$ kali, total $O(|V|^2)$; Dengan <em>binary heap</em> dan daftar ketetanggaan, tiap <code>Extract-Min</code> dan <code>Decrease-Key</code> membutuhkan $O(\log |V|)$, total $O((|V|+|E|)\log |V|)$; Dengan <em>Fibonacci heap</em> secara teoretis, <code>Decrease-Key</code> bernilai $O(1)$ teramortisasi sehingga total menjadi $O(|E| + |V|\log |V|)$; Pemilihan representasi sangat menentukan apakah Prim unggul atas Kruskal pada graf tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi asimtotik $O(|V|^2)$ (larik), $O((|V|+|E|)\log |V|)$ (<em>binary heap</em>), dan $O(|E| + |V|\log |V|)$ (<em>Fibonacci heap</em>) (Cormen dkk., 2022, Bab 21.2; Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada graf terhubung padat dengan $|E| = \Theta(|V|^2)$: $O(|V|^2)$ dengan larik lebih cepat secara praktis daripada $O(|V|^2 \log |V|)$ dengan <em>binary heap</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk graf lengkap $K_{100}$ ($|V|=100, |E|=4950$), pencarian linear larik melakukan sekitar $100^2 = 10\,000$ operasi dibandingkan $4950 \times \log_2 100 \approx 32\,887$ skala perbandingan heap. Latihan: pada graf pohon dengan $|V|=1000, |E|=999$, mana yang secara teoretis lebih baik antara larik dan <em>binary heap</em>? (jawab: <em>binary heap</em> karena $(1999)\log_2 1000 \ll 10^6$).</p>
  <h4>Batas Cakupan</h4><p>Analisis teramortisasi detail <em>Fibonacci heap</em> berada di ranah buku Struktur Data dan Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke perbandingan kuantitatif Kruskal vs Prim pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasi bahwa <em>binary heap</em> selalu lebih cepat daripada larik biasa bahkan pada graf lengkap yang sangat padat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pembuktian Kebenaran dan Sensitivitas Pilihan Akar Prim</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan kebenaran algoritma Prim menggunakan invarian loop dan sifat potongan, sekaligus menganalisis apakah perubahan simpul akar memengaruhi bobot maupun bentuk MST yang dihasilkan.</p>

  <details>
  <summary><h3>A. Invarian loop Prim sebagai kasus khusus Generic-MST</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan tiga pernyataan invarian loop pada awal setiap iterasi algoritma Prim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan tiga pernyataan invarian loop pada awal setiap iterasi algoritma Prim.</p>
  <h4>Poin bahasan</h4><p>Bagian pertama: himpunan sisi $A = \{(v, \pi[v]) : v \in V \setminus (\{r\} \cup Q)\}$ selalu merupakan subset dari suatu MST; Bagian kedua: simpul yang sudah ditempatkan di dalam pohon sementara tepat $V \setminus Q$; Bagian ketiga: untuk setiap $v \in Q$, jika $\pi[v] \neq \text{NIL}$, maka $\text{key}[v]$ adalah bobot sisi paling ringan yang menghubungkan $v$ ke suatu simpul di $V \setminus Q$; Ketiga pernyataan ini menghubungkan langsung status struktur data dengan teorema sifat potongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian $I(k)$ pada awal iterasi ke-$k$ untuk himpunan sisi $A_k$, himpunan simpul terpasang $S_k = V \setminus Q_k$, dan array $(\text{key}, \pi)$ (Cormen dkk., 2022, Bab 21.2; Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Representasi formal: $A_k = \{(\pi[v], v) : v \in S_k \setminus \{r\}\} \subseteq T^*$ untuk suatu MST $T^*$ dari $G$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada langkah awal sebelum ekstraksi pertama, $S_0 = \emptyset$, $A_0 = \emptyset \subseteq T^*$ untuk semua MST $T^*$, sehingga invarian berlaku secara trivial. Latihan: mengapa $\pi[r] = \text{NIL}$ tidak dimasukkan ke dalam $A_k$? (jawab: karena $r$ adalah akar awal sehingga tidak memiliki sisi induk).</p>
  <h4>Batas Cakupan</h4><p>Bukti menggunakan induksi pada jumlah iterasi loop <code>while</code>, bukan pada bobot sisi.</p>
  <h4>Keterkaitan</h4><p>Menurunkan pembuktian langsung dari kerangka abstrak Generic-MST (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap invarian cukup menyatakan $A_k$ asiklik tanpa memastikan ada MST $T^*$ yang memuat $A_k$.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian induksi langkah pemeliharaan dan terminasi</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan langkah basis, pemeliharaan, dan terminasi dalam bukti kebenaran algoritma Prim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan langkah basis, pemeliharaan, dan terminasi dalam bukti kebenaran algoritma Prim.</p>
  <h4>Poin bahasan</h4><p>Basis: saat $k=0$, $A_0 = \emptyset$, jelas merupakan subset dari setiap MST; Pemeliharaan: ketika simpul $u$ dengan <code>key[u]</code> minimum diekstrak dari $Q$, sisi $e = (\pi[u], u)$ menyeberangi potongan $(V \setminus Q, Q)$ dan merupakan sisi ringan pada potongan tersebut; Berdasarkan <em>cut property</em> (Bab 3), sisi $e$ aman ditambahkan ke $A$ sehingga $A \cup \{e\}$ tetap merupakan subset dari suatu MST; Terminasi: saat $Q = \emptyset$, $A$ memuat $|V|-1$ sisi, membentuk pohon perentang, dan tetap menjadi subset dari suatu MST—sehingga $A$ pasti sebuah MST.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Kebenaran Prim: jika $G$ terhubung berbobot dan $r \in V$, maka $\text{MST-Prim}(G,w,r)$ selalu mengembalikan pohon perentang minimum (Prim, 1957, hlm. 1390–1392; Cormen dkk., 2022, Teorema 21.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembaruan potongan: $e = (\pi[u], u)$ memenuhi $w(e) = \min\{w(x,y) : x \in V \setminus Q,\; y \in Q\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada langkah ke-3 di contoh Bab 10D ($S=\{A,C\}, Q=\{B,D,E,F\}$), potongan memiliki sisi lintas $AB=4, CB=1, CD=8, CE=10$; sisi minimum adalah $CB=1$, sehingga aman masuk ke MST. Latihan: mengapa <code>Decrease-Key</code> tidak merusak invarian bagian pertama? (jawab: karena <code>Decrease-Key</code> hanya memperbarui kandidat sisi untuk simpul yang masih di $Q$, tidak mengubah himpunan $A$).</p>
  <h4>Batas Cakupan</h4><p>Bukti mengandaikan graf terhubung; perilaku pada graf tak terhubung dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan pembuktian Kruskal di Bab 8 sebagai dua pilar pembuktian MST klasik.</p>
  <h4>Kesalahan umum</h4><p>Lupa menunjukkan bahwa pada iterasi berikutnya nilai <code>key[v]</code> bagi semua $v \in Q$ tetap diperbarui dengan benar ketika $u$ pindah ke $S$.</p>
  </details>

  <details>
  <summary><h3>C. Invariansi bobot total terhadap pemilihan simpul akar</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa bobot total MST yang dihasilkan Prim sama persis terlepas dari simpul akar $r$ yang dipilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bobot total MST yang dihasilkan Prim sama persis terlepas dari simpul akar $r$ yang dipilih.</p>
  <h4>Poin bahasan</h4><p>Dari mana pun akar $r \in V$ dimulai, algoritma Prim selalu mengembalikan suatu pohon perentang dengan bobot minimum global $w^*$; Jika semua bobot sisi berbeda, MST bersifat tunggal (Bab 5), sehingga setiap pilihan akar $r$ bahkan menghasilkan himpunan sisi yang identik persis; Perbedaan akar hanya mengubah <em>urutan</em> penambahan sisi dan orientasi induk-anak pada hasil pohon, bukan total bobotnya; Sifat ini membedakan MST Prim secara tajam dari pohon lintasan terpendek Dijkstra yang sangat bergantung pada simpul asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema invariansi akar: untuk setiap $r_1, r_2 \in V$, $w(\text{Prim}(G,w,r_1)) = w(\text{Prim}(G,w,r_2)) = w^*$ (West, 2001, Bab 2.3; Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kasus bobot unik: $E(\text{Prim}(G,w,r_1)) = E(\text{Prim}(G,w,r_2))$ untuk semua $r_1, r_2 \in V$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf Bab 10D, memulai Prim dari $F$ menghasilkan urutan ekstraksi $\langle F, E, D, B, C, A \rangle$ dengan himpunan sisi $\{FE, ED, DB, BC, CA\}$—persis sama dan berbobot $13$. Latihan: pada graf dengan seluruh bobot berbeda, apakah memilih akar berderajat terbesar mempercepat total bobot menjadi lebih kecil? (jawab: tidak, total bobot tetap sama persis).</p>
  <h4>Batas Cakupan</h4><p>Orientasi pohon berakar untuk kebutuhan tampilan hierarki dibahas secara umum di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali kontras MST vs SPT yang telah diletakkan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa simpul berderajat tinggi atau simpul di tengah graf harus dipilih sebagai akar agar MST menjadi lebih ringan.</p>
  </details>

  <details>
  <summary><h3>D. Sensitivitas bentuk MST saat bobot kembar berbeda akar</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa ketika terdapat bobot sisi yang sama, mengganti simpul akar dapat menggeser pemilihan MST ke pohon optimal alternatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa ketika terdapat bobot sisi yang sama, mengganti simpul akar dapat menggeser pemilihan MST ke pohon optimal alternatif.</p>
  <h4>Poin bahasan</h4><p>Pada graf dengan bobot kembar, urutan pertumbuhan potongan $(S, V \setminus S)$ berbeda bergantung pada akar awal $r$; Sisi kembar yang pertama kali menyeberangi potongan dari akar $r_1$ bisa berbeda dari sisi kembar yang ditemui dari akar $r_2$; Meski himpunan sisinya dapat berbeda, kedua pohon tetap memiliki bobot total minimum yang sama; Fenomena ini penting saat menganalisis reprodusibilitas algoritma pada jaringan bernilai bobot bulat seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidaktunggalan bersyarat: jika $\exists e_1 \neq e_2$ dengan $w(e_1)=w(e_2)$, maka mungkin $\text{Prim}(G,w,r_1) \neq \text{Prim}(G,w,r_2)$ meskipun $w(T_1)=w(T_2)$ (Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh klasik: siklus $C_3$ dengan bobot $(2, 2, 2)$—akar $A$ dengan aturan leksikografis menghasilkan $\{AB, AC\}$, sedangkan akar $B$ menghasilkan $\{BA, BC\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: segitiga $A-B-C$ berbobot $w(AB)=w(BC)=w(AC)=2$. Mulai dari $A$: <code>key[B]=2, key[C]=2</code>, ambil $B$ lalu $C$ (dengan kondisi ketat $\lt$, $\pi[C]$ tetap $A$), hasil $\{AB, AC\}$. Mulai dari $B$: hasil $\{BA, BC\}$. Latihan: berapa total bobot kedua hasil tersebut? (jawab: keduanya $4$).</p>
  <h4>Batas Cakupan</h4><p>Kriteria umum apakah bobot kembar menyebabkan lebih dari satu MST berada pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan pemecah seri Bab 10E dengan uji keunikan MST di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa perbedaan himpunan sisi akibat pergantian akar pada graf berbobot kembar adalah tanda bug algoritma.</p>
  </details>

  <details>
  <summary><h3>E. Kondisi kegagalan Prim pada graf tak terhubung dan berarah</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi batas berlaku pembuktian Prim ketika asumsi graf tak berarah dan terhubung dilanggar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi batas berlaku pembuktian Prim ketika asumsi graf tak berarah dan terhubung dilanggar.</p>
  <h4>Poin bahasan</h4><p>Jika graf tidak terhubung, Prim dari akar $r$ hanya menemukan MST bagi komponen terhubung yang memuat $r$; Simpul pada komponen lain akan tetap memiliki <code>key[v]</code> $= \infty$ dan <code>parent[v]</code> $= \text{NIL}$ hingga antrean kosong; Pada graf berarah, konsep MST tidak berlaku langsung melainkan menjadi <em>minimum spanning arborescence</em> (algoritma Edmonds/Chu–Liu); Oleh karena itu, setiap klaim kebenaran Prim wajib menyertakan prasyarat graf tak berarah dan terhubung.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas teorema: konektivitas $G$ menjamin $\forall v \in V \setminus \{r\},\; \text{key}[v] \lt \infty$ saat ekstraksi (Diestel, 2017, Bab 1.5; Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $G$ terdiri atas $c \ge 2$ komponen terhubung, satu kali pemanggilan Prim hanya menghasilkan $|V(K_r)| - 1$ sisi, bukan $|V| - 1$ sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf dua komponen terpisah $\{A-B\}$ (bobot 3) dan $\{C-D\}$ (bobot 5), menjalankan Prim dari $A$ hanya mengembalikan sisi $AB$, sementara $C$ dan $D$ tetap bernilai <code>key</code> $= \infty$. Latihan: berapa sisi yang harus dihasilkan bila ingin mencakup kedua komponen? (jawab: $2$ sisi, yakni hutan perentang minimum berisi $AB$ dan $CD$).</p>
  <h4>Batas Cakupan</h4><p>Modifikasi lengkap untuk menemukan Hutan Perentang Minimum (MSF) dibahas secara menyeluruh pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup pembuktian Prim sekaligus membuka transisi ke varian graf tak terhubung (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan Prim satu kali pada graf tak terhubung lalu menyimpulkan bahwa hasil tersebut adalah pohon perentang seluruh graf.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Perbandingan Kruskal vs Prim (Graf Jarang vs Padat)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan secara sistematis algoritma Kruskal dan Prim dari sudut pandang strategi pertumbuhan, kompleksitas asimtotik, kebutuhan struktur data, serta kecocokan pada graf jarang maupun padat.</p>

  <details>
  <summary><h3>A. Perbedaan paradigma: berpusat pada sisi vs berpusat pada simpul</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan cara pandang global berbasis sisi milik Kruskal dengan cara pandang lokal berbasis simpul milik Prim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan cara pandang global berbasis sisi milik Kruskal dengan cara pandang lokal berbasis simpul milik Prim.</p>
  <h4>Poin bahasan</h4><p>Kruskal bekerja <em>edge-centric</em>: mengurutkan seluruh sisi graf dari yang paling ringan lalu membangun hutan hingga menyatu menjadi satu pohon; Prim bekerja <em>vertex-centric</em>: menjaga satu pohon yang tumbuh terus-menerus dari satu simpul akar dengan menelusuri tetangga; Kruskal tidak memerlukan graf terhubung untuk memproses seluruh komponen secara sekaligus menjadi hutan perentang minimum (MSF); Prim memerlukan titik awal dan secara alami hanya menjelajahi komponen terhubung tempat titik awal tersebut berada.</p>
  <h4>Definisi &amp; notasi</h4><p>Dikotomi strategi: Kruskal (global, hutan $\to$ pohon, berbasis sisi) vs Prim (lokal, satu pohon tumbuh, berbasis simpul) (Kruskal, 1956; Prim, 1957; Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kruskal mengevaluasi urutan $e_1 \le e_2 \le \dots \le e_m$; Prim mengevaluasi potongan $C_k = (S_k, V \setminus S_k)$ untuk $k = 0, \dots, n-2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika graf memiliki dua komponen terpisah, Kruskal otomatis menghasilkan hutan berisi kedua MST komponen dalam satu kali jalan. Latihan: struktur data pendukung utama apakah yang membedakan kedua algoritma? (jawab: DSU/Union-Find pada Kruskal, antrean prioritas minimum pada Prim).</p>
  <h4>Batas Cakupan</h4><p>Strategi alternatif komponen serentak (Borůvka) diperbandingkan pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mensintesis Kruskal (Bab 7–9) dan Prim (Bab 10–11) dalam satu kerangka analisis terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua algoritma selalu memilih sisi dalam urutan yang sama meskipun seluruh bobot graf berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan kompleksitas waktu pada graf jarang vs graf padat</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis ambang kepadatan sisi yang membuat Kruskal atau Prim lebih unggul secara asimtotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis ambang kepadatan sisi yang membuat Kruskal atau Prim lebih unggul secara asimtotik.</p>
  <h4>Poin bahasan</h4><p>Kompleksitas Kruskal didominasi pengurutan sisi: $O(|E| \log |E|)$, yang setara $O(|E| \log |V|)$ pada graf sederhana; Kompleksitas Prim bergantung pada representasi antrean: $O(|V|^2)$ (larik), $O((|V|+|E|)\log |V|)$ (<em>binary heap</em>), atau $O(|E|+|V|\log |V|)$ (<em>Fibonacci heap</em>); Pada graf jarang ($|E| = O(|V|)$), Kruskal dan Prim-<em>binary heap</em> sama-sama $O(|V|\log |V|)$, dan Kruskal sering unggul karena konstanta kecil; Pada graf padat ($|E| = \Theta(|V|^2)$), Prim dengan larik $O(|V|^2)$ mengungguli Kruskal $O(|V|^2 \log |V|)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan graf $\rho = \frac{2|E|}{|V|(|V|-1)}$; perbandingan $O(|E|\log |V|)$ vs $O(|V|^2)$ dan $O(|E|+|V|\log |V|)$ (Cormen dkk., 2022, Bab 21.2; West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik silang teoretis Kruskal vs Prim-larik: $|E|\log_2 |V| \approx |V|^2 \iff |E| \approx \frac{|V|^2}{\log_2 |V|}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $|V|=1024$ ($\log_2 |V|=10$), jika $|E|=2000$ (jarang), Kruskal butuh $\approx 20\,000$ skala operasi jauh di bawah $|V|^2 \approx 1\,048\,576$; jika $|E|=500\,000$ (padat), Prim-larik ($10^6$) lebih hemat dibanding Kruskal ($5 \times 10^6$). Latihan: pada graf grid persegi $k \times k$ dengan $|E| \approx 2|V|$, algoritma mana yang umumnya lebih disukai? (jawab: Kruskal atau Prim-<em>binary heap</em>, karena graf grid sangat jarang).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini bersifat asimtotik teoretis; kinerja aktual perangkat keras dipengaruhi <em>cache locality</em> (ranah Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10F dengan perbandingan kuantitatif langsung terhadap Kruskal (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim Kruskal selalu lebih cepat di semua jenis graf karena hanya memerlukan pengurutan sederhana.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh representasi graf: daftar sisi, daftar ketetanggaan, dan matriks</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan pilihan algoritma dengan format penyimpanan graf yang sudah tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan pilihan algoritma dengan format penyimpanan graf yang sudah tersedia.</p>
  <h4>Poin bahasan</h4><p>Kruskal sangat alami jika data masukan berupa daftar sisi (<em>edge list</em>), karena langsung dapat diurutkan tanpa membangun tabel ketetanggaan; Prim dengan larik bekerja sangat mulus pada matriks ketetanggaan (<em>adjacency matrix</em>) graf padat; Prim dengan <em>heap</em> paling efisien pada daftar ketetanggaan (<em>adjacency list</em>) agar hanya memindai sisi keluar dari simpul yang diekstrak; Biaya konversi format graf kadang lebih mahal dibandingkan waktu menjalankan algoritma MST itu sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian format: daftar sisi $\to$ Kruskal, matriks ketetanggaan $\to$ Prim-larik, daftar ketetanggaan $\to$ Prim-<em>heap</em> (Cormen dkk., 2022, Bab 21.1–21.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kebutuhan memori: daftar sisi dan daftar ketetanggaan memakai $O(|V|+|E|)$, sedangkan matriks ketetanggaan memakai $O(|V|^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika graf jaringan jalan disimpan dalam berkas CSV baris <code>(u, v, jarak)</code>, Kruskal dapat langsung membaca dan mengurutkan baris tersebut tanpa alokasi matriks $|V| \times |V|$. Latihan: untuk graf lengkap dengan $10\,000$ simpul, berapa juta sel yang dibutuhkan matriks ketetanggaan? (jawab: $10^8$ sel).</p>
  <h4>Batas Cakupan</h4><p>Detail teknik penyimpanan kompresi matriks jarang bukan cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca memilih algoritma secara praktis dari bentuk data soal maupun studi kasus.</p>
  <h4>Kesalahan umum</h4><p>Membangun matriks ketetanggaan penuh hanya untuk menjalankan Kruskal pada graf jarang yang sangat besar.</p>
  </details>

  <details>
  <summary><h3>D. Kesesuaian pada graf dengan bobot sudah terurut atau hampir terurut</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kasus khusus ketika input sisi sudah terurut, sehingga keunggulan Kruskal meningkat drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kasus khusus ketika input sisi sudah terurut, sehingga keunggulan Kruskal meningkat drastis.</p>
  <h4>Poin bahasan</h4><p>Bila sisi graf sudah terurut berdasarkan bobot sejak awal, Kruskal tidak lagi membayar biaya pengurutan $O(|E|\log |E|)$; Dalam kasus tersebut, kompleksitas Kruskal turun menjadi $O(|E|\,\alpha(|V|))$ yang nyaris linear; Prim tidak memperoleh percepatan sebesar itu dari daftar sisi terurut karena tetap bergantung pada antrean prioritas simpul; Skenario ini juga muncul saat menjalankan <em>query</em> MST berulang pada graf dengan bobot statis.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus khusus <em>pre-sorted edges</em>: Kruskal berjalan dalam $O(|E|\,\alpha(|V|))$ dengan $\alpha$ fungsi invers Ackermann (Cormen dkk., 2022, Bab 19.4 & 21.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas penghematan: jika biaya DSU diperlakukan nyaris konstan, perbandingan jumlah operasi menjadi $O(|E|)$ vs $O(|E| + |V|\log |V|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $|E|$ pasangan titik pada koordinat sudah disortir sebelumnya menurut jarak, Kruskal langsung melintasi sisi tersebut satu per satu hingga terkumpul $|V|-1$ sisi. Latihan: mengapa Kruskal bisa berhenti lebih dini sebelum memeriksa seluruh sisi graf? (jawab: segera setelah $|V|-1$ sisi diterima, pohon perentang sudah lengkap dan seluruh sisa sisi pasti membentuk siklus).</p>
  <h4>Batas Cakupan</h4><p>Bukti kompleksitas invers Ackermann $\alpha(n)$ pada DSU telah diulas secara konseptual pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Memperkaya wawasan optimasi Kruskal setelah Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksa pengurutan penuh ulang padahal sisi masukan sudah dijamin terurut menaik.</p>
  </details>

  <details>
  <summary><h3>E. Urutan pemilihan sisi vs kesamaan hasil akhir pada contoh graf yang sama</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan jejak langkah Kruskal dan Prim pada satu graf yang sama untuk melihat perbedaan urutan namun kesamaan bobot akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan jejak langkah Kruskal dan Prim pada satu graf yang sama untuk melihat perbedaan urutan namun kesamaan bobot akhir.</p>
  <h4>Poin bahasan</h4><p>Pada graf 6 simpul dari Bab 10D ($AB=4, AC=2, BC=1, BD=5, CD=8, CE=10, DE=2, DF=6, EF=3$), jalankan kedua algoritma secara berdampingan; Kruskal memilih sisi secara meloncat: $BC(1)$, $AC(2)$, $DE(2)$, $EF(3)$, lalu $BD(5)$ (menolak $AB(4)$ karena membentuk siklus $A-B-C$); Prim dari akar $A$ memilih sisi secara menyambung: $AC(2)$, $CB(1)$, $BD(5)$, $DE(2)$, lalu $EF(3)$; Kedua urutan berbeda tajam, namun keduanya bermuara pada himpunan sisi yang persis sama $\{BC, AC, DE, EF, BD\}$ dengan bobot total $13$.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan jejak pada $G$ dari Bab 10D: Kruskal $= \langle BC, AC, DE, EF, BD \rangle$ vs Prim($A$) $= \langle AC, CB, BD, DE, EF \rangle$ (Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total bobot: $w(T_{\text{Kruskal}}) = 1+2+2+3+5 = 13$ dan $w(T_{\text{Prim}}) = 2+1+5+2+3 = 13$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perhatikan sisi $AB(4)$ yang diuji Kruskal setelah $BC(1)$ dan $AC(2)$, namun langsung ditolak karena $A$ dan $B$ sudah satu komponen; di Prim, $AB(4)$ juga gugur ketika <code>key[B]</code> turun dari $4$ ke $1$. Latihan: sisi terberat manakah yang baru dievaluasi Kruskal setelah pohon selesai jika loop tidak dihentikan dini? (jawab: $DF(6)$, $CD(8)$, dan $CE(10)$).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini mengasumsikan semua sisi memiliki bobot yang cukup untuk membedakan MST tunggal.</p>
  <h4>Keterkaitan</h4><p>Memberikan penutup intuitif sebelum beralih ke algoritma klasik ketiga pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan urutan daftar sisi keluaran Kruskal dan Prim harus selalu sama agar dianggap valid.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Algoritma Borůvka (Komponen Serentak) dan Reverse-Delete</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan dua algoritma MST klasik lain: algoritma Borůvka (1926) yang menyatukan komponen secara paralel dan algoritma Reverse-Delete yang menghapus sisi terberat selama tidak memutus graf.</p>

  <details>
  <summary><h3>A. Ide algoritma Borůvka: setiap komponen memilih sisi keluar termurah</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja algoritma MST tertua (Borůvka, 1926) yang tumbuh secara serentak di semua komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja algoritma MST tertua (Borůvka, 1926) yang tumbuh secara serentak di semua komponen.</p>
  <h4>Poin bahasan</h4><p>Awalnya setiap simpul merupakan satu komponen terhubung terpisah (total $|V|$ komponen); Pada setiap putaran (<em>phase</em>), setiap komponen secara serentak mencari satu sisi paling ringan yang keluar menuju komponen lain; Seluruh sisi terpilih dalam satu putaran ditambahkan sekaligus ke hutan sementara $F$, menggabungkan komponen-komponen secara paralel; Proses diulang hingga hanya tersisa satu komponen (atau tidak ada sisi lintas tersisa pada graf tak terhubung).</p>
  <h4>Definisi &amp; notasi</h4><p>Hutan putaran ke-$k$ adalah $F_k$ dengan himpunan komponen $\mathcal{C}_k$; setiap komponen $K \in \mathcal{C}_k$ memilih $e_K = \arg\min\{w(e) : e \in \delta(K)\}$ (Bondy & Murty, 2008, Bab 6.1; Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penggabungan: $E(F_{k+1}) = E(F_k) \cup \{e_K : K \in \mathcal{C}_k\}$ (hindari duplikasi jika dua komponen memilih sisi yang sama).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf 4 simpul dengan $AB=1, BC=3, CD=2, DA=4$: putaran 1 memilih $AB$ (oleh $A$ dan $B$) serta $CD$ (oleh $C$ dan $D$). Putaran 2 menggabungkan komponen $\{A,B\}$ dan $\{C,D\}$ dengan sisi $BC=3$. Total bobot $1+2+3=6$. Latihan: apa yang terjadi jika dua komponen saling memilih satu sama lain pada putaran yang sama? (jawab: sisi penghubung tersebut cukup dimasukkan sekali saja).</p>
  <h4>Batas Cakupan</h4><p>Versi paralel modern terdistribusi berada di luar cakupan buku teks Matematika Diskrit ini.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa ketiga algoritma (Kruskal, Prim, Borůvka) semuanya adalah perwujudan <em>cut property</em> (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menghitung sisi yang dipilih ganda oleh dua ujung komponennya sebagai dua sisi berbeda sehingga menimbulkan sisi paralel atau salah jumlah sisi.</p>
  </details>

  <details>
  <summary><h3>B. Batas jumlah putaran logaritmik dan kompleksitas Borůvka</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jumlah komponen menyusut minimal separuh di setiap putaran sehingga Borůvka selesai dalam $O(\log |V|)$ putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jumlah komponen menyusut minimal separuh di setiap putaran sehingga Borůvka selesai dalam $O(\log |V|)$ putaran.</p>
  <h4>Poin bahasan</h4><p>Setiap komponen pada awal putaran wajib terhubung dengan minimal satu komponen lain selama graf terhubung; Oleh karena itu, setiap komponen baru di akhir putaran terbentuk dari penggabungan <em>minimal dua</em> komponen lama; Akibatnya, $|\mathcal{C}_{k+1}| \le \frac{1}{2}|\mathcal{C}_k|$, sehingga jumlah putaran maksimum adalah $\lfloor \log_2 |V| \rfloor$; Karena setiap putaran dapat memindai seluruh $|E|$ sisi satu kali, kompleksitas totalnya adalah $O(|E| \log |V|)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas penyusutan komponen: $|\mathcal{C}_{k+1}| \le |\mathcal{C}_k|/2$ dengan $|\mathcal{C}_0| = |V|$; total putaran $\le \log_2 |V|$ (Bondy & Murty, 2008, Bab 6.1; West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompleksitas waktu total: $O(\text{jumlah putaran} \times (|V|+|E|)) = O(|E| \log |V|)$ pada graf terhubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk graf terhubung dengan $1\,024$ simpul, Borůvka dijamin selesai paling lama dalam $\log_2 1024 = 10$ putaran! Latihan: berapa batas atas jumlah putaran untuk graf dengan $64$ simpul? (jawab: maksimal $6$ putaran).</p>
  <h4>Batas Cakupan</h4><p>Algoritma MST linear teracak (Karger–Klein–Tarjan) yang menggabungkan langkah Borůvka hanya disebut sekilas di pengayaan.</p>
  <h4>Keterkaitan</h4><p>Menyediakan contoh konkret analisis logaritmik di luar struktur <em>heap</em> dan DSU.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua komponen yang memilih sisi berbeda selalu membentuk satu rantai tunggal sehingga hanya berkurang 1 komponen per putaran.</p>
  </details>

  <details>
  <summary><h3>C. Pencegahan siklus akibat bobot kembar pada Borůvka</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa Borůvka berisiko membentuk siklus jika dua komponen memilih sisi kembar yang berbeda tanpa aturan pemecah seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa Borůvka berisiko membentuk siklus jika dua komponen memilih sisi kembar yang berbeda tanpa aturan pemecah seri.</p>
  <h4>Poin bahasan</h4><p>Jika semua bobot sisi berbeda, pilihan sisi keluar termurah dari setiap komponen dijamin tidak pernah membentuk siklus; Namun bila ada bobot kembar, tiga komponen $K_1, K_2, K_3$ dalam segitiga berbobot sama bisa saling memilih membentuk siklus $K_1 \to K_2 \to K_3 \to K_1$; Solusi standar adalah memberi pengurutan total unik pada sisi menggunakan pasangan <code>(w(e), id(e))</code>; Dengan pengurutan total ketat, setiap siklus akan memiliki satu sisi <em>maksimum</em> menurut aturan <code>(w, id)</code>, yang tidak mungkin dipilih oleh kedua ujungnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan urutan total leksikografis: $e_1 \prec e_2 \iff w(e_1) \lt w(e_2) \text{ atau } (w(e_1)=w(e_2) \land \text{id}(e_1) \lt \text{id}(e_2))$ (Bondy & Murty, 2008, Bab 6.1; Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat anti-siklus: pada setiap siklus tertutup komponen, sisi terbesar berdasarkan $\prec$ tidak pernah dipilih oleh komponen di ujungnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tiga komponen membentuk segitiga dengan semua sisi bernilai $5$ dan ID $(e_1=1, e_2=2, e_3=3)$ di mana $e_1=(K_1,K_2), e_2=(K_2,K_3), e_3=(K_3,K_1)$. Setiap komponen memilih sisi terkecil: $K_1$ pilih $e_1$, $K_2$ pilih $e_1$, $K_3$ pilih $e_2$. Hanya $\{e_1, e_2\}$ yang terpilih—tidak ada siklus! Latihan: mengapa $e_3$ tidak terpilih? (jawab: karena $e_3$ kalah leksikografis baik di $K_1$ maupun di $K_3$).</p>
  <h4>Batas Cakupan</h4><p>Konsep pengurutan total ini serupa dengan yang digunakan pada pembuktian ketunggalan Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali masalah bobot kembar (Bab 5) dengan keamanan penggabungan paralel.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemecah seri ID sisi saat menggabungkan sisi secara serentak pada graf berbobot seragam.</p>
  </details>

  <details>
  <summary><h3>D. Algoritma Reverse-Delete: pemangkasan sisi dari yang terberat</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan algoritma Reverse-Delete yang justru berangkat dari seluruh graf $G$ lalu membuang sisi terberat yang tidak memutus konektivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan algoritma Reverse-Delete yang justru berangkat dari seluruh graf $G$ lalu membuang sisi terberat yang tidak memutus konektivitas.</p>
  <h4>Poin bahasan</h4><p>Berkebalikan dengan Kruskal (yang menambah sisi dari ringan ke berat), Reverse-Delete memulai dari himpunan penuh $F = E(G)$; Urutkan seluruh sisi dari bobot <em>terberat</em> ke <em>teringan</em>; Periksa setiap sisi $e$ dalam urutan tersebut: jika menghapus $e$ tidak memutus graf (artinya $e$ bukan jembatan pada $F$ saat ini), hapus $e$ dari $F$; Jika $e$ adalah jembatan (penghapusannya membuat graf terpecah), pertahankan $e$ di dalam $F$.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur <em>Reverse-Delete</em> (Kruskal, 1956, hlm. 49–50; Diestel, 2017, Bab 1.5): mulai dari $F = E$, iterasi menurun $e_m \ge \dots \ge e_1$, hapus $e$ jika $F \setminus \{e\}$ tetap terhubung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat penghapusan: $e$ dihapus $\iff$ terdapat lintasan lain antara kedua ujung $e$ di $F \setminus \{e\}$ (yakni $e$ terletak pada suatu siklus di $F$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga $C_3$ dengan sisi $(2, 5, 7)$ ditambah satu sisi ekor berbobot $1$ ke simpul ke-4, hanya sisi $7$ yang berada di siklus sehingga dibuang; setelah itu sisi $5$, $2$, dan $1$ seluruhnya menjadi jembatan sehingga dipertahankan dan menghasilkan MST $= \{1, 2, 5\}$ berbobot $8$. Latihan: mengapa Reverse-Delete jarang dipakai dalam praktik dibanding Kruskal? (jawab: memeriksa apakah setiap sisi adalah jembatan secara berulang memakan biaya lebih tinggi daripada DSU pada Kruskal).</p>
  <h4>Batas Cakupan</h4><p>Algoritma pengecekan konektivitas graf umum (BFS/DFS) dibahas penuh pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menjadi perwujudan langsung <em>cycle property</em> (Bab 4), berpasangan simetris dengan Kruskal dan Prim yang memakai <em>cut property</em>.</p>
  <h4>Kesalahan umum</h4><p>Membuang sisi yang saat itu merupakan jembatan karena hanya melihat bobotnya yang besar.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan peta empat algoritma MST: sifat yang dipakai dan kompleksitas</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan peta perbandingan menyeluruh Kruskal, Prim, Borůvka, dan Reverse-Delete berdasarkan prinsip teori graf yang melandasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan peta perbandingan menyeluruh Kruskal, Prim, Borůvka, dan Reverse-Delete berdasarkan prinsip teori graf yang melandasinya.</p>
  <h4>Poin bahasan</h4><p>Kruskal menambah sisi ringan tanpa membentuk siklus (memakai <em>cut property</em>, kompleksitas $O(|E|\log |V|)$); Prim menumbuhkan satu pohon dari akar lewat sisi lintas minimum (memakai <em>cut property</em>, kompleksitas $O(|V|^2)$ atau $O((|V|+|E|)\log |V|)$); Borůvka menyatukan seluruh komponen secara serentak per putaran (memakai <em>cut property</em>, kompleksitas $O(|E|\log |V|)$, sangat ramah paralelisasi); Reverse-Delete membuang sisi terberat di dalam siklus (memakai <em>cycle property</em>, kompleksitas klasik lebih tinggi karena uji jembatan).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi dualitas: algoritma konstruktif (<em>blue rule</em> / <em>cut property</em>) vs algoritma destruktif (<em>red rule</em> / <em>cycle property</em>) (Tarjan/Bondy & Murty, 2008, Bab 6.1; Kruskal, 1956).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada graf terhubung sederhana berorde $n$ dan ukuran $m$: keempat algoritma dijamin berakhir pada suatu pohon perentang berorde $n$, berukuran $n-1$, dan berbobot total minimum $w^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: semua empat algoritma ketika dijalankan pada siklus $C_4$ berbobot $(1, 3, 5, 8)$ akan membuang sisi $8$ dan menyisakan $\{1, 3, 5\}$ berbobot $9$. Latihan: algoritma manakah dari keempatnya yang bekerja langsung menggunakan <em>red rule</em> (<em>cycle property</em>)? (jawab: Reverse-Delete).</p>
  <h4>Batas Cakupan</h4><p>Detail varian hibrida modern (seperti algoritma Chazelle atau Pettie–Ramachandran) berada di luar lingkup buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian algoritma klasik (Bab 6–13) sebelum beralih ke transformasi bobot dan perluasan masalah (Bab 14–18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>Reverse-Delete</em> menghasilkan bobot MST berbeda dari <em>Kruskal</em> atau <em>Prim</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Bobot Negatif, Bobot Nol, dan Transformasi Skala/Geser</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguji ketahanan konsep dan algoritma MST terhadap bobot nol maupun negatif, serta mengklasifikasikan transformasi matematika mana yang mempertahankan himpunan MST dan mana yang merusaknya.</p>

  <details>
  <summary><h3>A. Apakah MST tetap berlaku untuk bobot nol dan bobot negatif?</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa teori sifat potongan, sifat siklus, Kruskal, Prim, Borůvka, dan Reverse-Delete seluruhnya tetap berlaku tanpa modifikasi pada bobot riil sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa teori sifat potongan, sifat siklus, Kruskal, Prim, Borůvka, dan Reverse-Delete seluruhnya tetap berlaku tanpa modifikasi pada bobot riil sembarang.</p>
  <h4>Poin bahasan</h4><p>Seluruh bukti <em>cut property</em> dan <em>cycle property</em> hanya menggunakan operasi perbandingan urutan ($\lt, \le$) dan penjumlahan/pengurangan bobot; Tidak satu pun langkah bukti MST mengasumsikan $w(e) \gt 0$ atau $w(e) \ge 0$; Berbeda dari algoritma Dijkstra (Buku 27) yang runtuh saat bertemu sisi negatif, Kruskal dan Prim bekerja sempurna pada bobot negatif, nol, maupun positif; Contoh makna praktis bobot negatif adalah subsidi pembangunan atau keuntungan bersih pada suatu ruas jaringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi bobot umum $w: E \to \mathbb{R}$; untuk setiap pohon perentang $T$, $w(T) = \sum_{e \in E(T)} w(e) \in \mathbb{R}$ (Cormen dkk., 2022, Bab 21.1; West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada sisi negatif $w(e) \lt 0$, sisi tersebut tidak otomatis selalu masuk MST jika ia adalah sisi <em>paling tidak negatif</em> (terberat) dalam suatu siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga $C_3$ berbobot $(-5, -2, -1)$, ketiga sisi negatif, tetapi MST tetap membuang $-1$ (terberat) dan mengambil $\{-5, -2\}$ dengan bobot total $-7$. Latihan: apakah bobot total MST boleh bernilai negatif atau nol? (jawab: ya, sepenuhnya sah).</p>
  <h4>Batas Cakupan</h4><p>Kontras dengan kegagalan Dijkstra pada sisi negatif akan dikaji lengkap di Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali definisi bobot riil di Bab 1A dengan validitas algoritma di Bab 7–13.</p>
  <h4>Kesalahan umum</h4><p>Menolak atau membuang sisi negatif terlebih dahulu sebelum menjalankan Kruskal/Prim karena salah mengira sama dengan syarat Dijkstra.</p>
  </details>

  <details>
  <summary><h3>B. Transformasi translasi (geser bobot $w'(e) = w(e) + c$)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa menambah konstanta tetap $c \in \mathbb{R}$ ke setiap sisi graf tidak mengubah satu pun pohon perentang minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa menambah konstanta tetap $c \in \mathbb{R}$ ke setiap sisi graf tidak mengubah satu pun pohon perentang minimum.</p>
  <h4>Poin bahasan</h4><p>Setiap pohon perentang $T$ dari graf terhubung berorde $n$ memiliki tepat $n-1$ sisi; Jika semua bobot sisi digeser menjadi $w'(e) = w(e) + c$, bobot total setiap pohon perentang bergeser dengan konstanta yang persis sama: $(n-1)c$; Karena pergeseran $(n-1)c$ tidak bergantung pada pohon $T$ yang dipilih, urutan peringkat semua pohon perentang tetap identik; Sifat ini bahkan berlaku pada graf berbobot negatif untuk menjadikannya seluruhnya positif dengan memilih $c \gt -\min w(e)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi geser $w'(e) = w(e) + c$ dengan $c \in \mathbb{R}$ tetap (West, 2001, Bab 2.3; Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan invarian: $w'(T) = \sum_{e \in E(T)} (w(e)+c) = w(T) + (n-1)c$ untuk setiap pohon perentang $T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga berbobot $(-5, -2, 1)$, geser dengan $c = 6$ menjadi $(1, 4, 7)$. MST baru adalah $\{1, 4\}$ berbobot $5$; dikurangi $(3-1)\times 6 = 12$ diperoleh bobot MST asli $5 - 12 = -7$. Latihan: apakah transformasi geser juga mempertahankan <em>lintasan terpendek</em> (SPT)? (jawab: tidak! Karena jalur dengan lebih banyak sisi terkena penalti $(k)c$ lebih besar dibanding jalur sedikit sisi).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan translasi untuk graf tak terhubung (hutan dengan $n-k$ sisi) mengikuti prinsip sama pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat penting dalam mengonfirmasi mengapa jumlah sisi konstan ($n-1$) membuat MST tahan terhadap translasi bobot.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menggeser bobot sisi tidak mengubah jarak terpendek (padahal hanya MST yang tahan translasi, bukan SPT).</p>
  </details>

  <details>
  <summary><h3>C. Transformasi skala positif ($w'(e) = a \cdot w(e),\; a \gt 0$) dan monoton naik</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa sebarang fungsi transformasi monoton naik ketat $f$ pada bobot sisi mempertahankan himpunan MST secara utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa sebarang fungsi transformasi monoton naik ketat $f$ pada bobot sisi mempertahankan himpunan MST secara utuh.</p>
  <h4>Poin bahasan</h4><p>Algoritma Kruskal dan Prim hanya bergantung pada urutan relatif antar bobot sisi, bukan besar nilai absolutnya; Setiap fungsi $f: \mathbb{R} \to \mathbb{R}$ yang monoton naik ketat ($x \lt y \implies f(x) \lt f(y)$) mempertahankan urutan seluruh sisi graf; Termasuk di dalamnya perkalian skala positif $a \cdot w(e)$ ($a \gt 0$), pengkuadratan pada bobot positif $w(e)^2$, dan logaritma $\ln(w(e))$ pada $w(e) \gt 0$; Sebaliknya, bobot total MST baru $w'(T^*)$ belum tentu sama dengan $f(w(T^*))$ (kecuali untuk fungsi linear $f(x)=ax+c$).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema invariansi monoton: jika $f$ monoton naik ketat, maka $\mathcal{M}(G, f \circ w) = \mathcal{M}(G, w)$ (Bondy & Murty, 2008, Bab 6.1; Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh: untuk $f(x) = x^2$ pada bobot positif, urutan sisi tidak berubah sehingga MST identik, namun $\sum w(e)^2 \neq (\sum w(e))^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ubah segitiga $(2, 3, 4)$ dengan $f(x) = x^2$ menjadi $(4, 9, 16)$. MST tetap memilih dua sisi pertama $\{2, 3\}$ (bobot baru $4+9=13$, bukan $5^2=25$). Latihan: pada jaringan dengan bobot <em>peluang keberhasilan</em> $p(e) \in (0,1]$ yang ingin dimaksimalkan hasil kalinya $\prod p(e)$, fungsi monoton apa yang mengubahnya menjadi masalah MST? (jawab: $w(e) = -\ln p(e)$, karena meminimalkan $\sum (-\ln p(e))$ setara memaksimalkan $\prod p(e)$).</p>
  <h4>Batas Cakupan</h4><p>Transformasi logaritma negatif sangat berguna dalam pemodelan reliabilitas jaringan (Bab 18).</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep translasi (Bab 14B) ke kelas fungsi monoton umum.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan transformasi $f(x) = x^2$ pada bobot yang <em>campuran negatif dan positif</em> sehingga membalik urutan sisi negatif.</p>
  </details>

  <details>
  <summary><h3>D. Transformasi skala negatif ($w'(e) = -w(e)$) dan hubungan ke Pohon Maksimum</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa membalik tanda semua bobot sisi mengubah masalah minimum menjadi maksimum (Maximum Spanning Tree).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa membalik tanda semua bobot sisi mengubah masalah minimum menjadi maksimum (Maximum Spanning Tree).</p>
  <h4>Poin bahasan</h4><p>Jika setiap bobot dikalikan $-1$ menjadi $w'(e) = -w(e)$, maka bobot total setiap pohon perentang menjadi $w'(T) = -w(T)$; Meminimalkan $-w(T)$ secara matematis identik dengan memaksimalkan $w(T)$; Dengan demikian, MST pada graf $(V, E, -w)$ tepat merupakan <em>Maximum Spanning Tree</em> (MaxST) pada graf asli $(V, E, w)$; Sifat ini memungkinkan seluruh perangkat lunak MST standar dipakai untuk mencari jaringan berkapasitas atau berkeuntungan maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Dualitas min–max: $\arg\min_T (-w(T)) = \arg\max_T w(T)$ (Cormen dkk., 2022, Bab 21.1; Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $w'(e) = a \cdot w(e)$ dengan $a \lt 0$, maka urutan seluruh sisi berbalik total dan MST pada $w'$ adalah MaxST pada $w$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga $(2, 5, 7)$, negasikan menjadi $(-2, -5, -7)$. MST pada graf negatif memilih $\{-7, -5\}$ (bobot $-12$), yang sesuai dengan MaxST $\{7, 5\}$ (bobot $12$) pada graf asli. Latihan: bila seorang insinyur ingin memaksimalkan total bandwidth pohon perentang, cukupkah mengurutkan sisi menurun pada Kruskal? (jawab: ya, itu tepat setara dengan menegasikan bobot).</p>
  <h4>Batas Cakupan</h4><p>Kajian aplikasi dan variasi kendala pada Pohon Maksimum dikembangkan lebih lanjut pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Membuka transisi langsung dari bab transformasi bobot ke variasi optimasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa menggeser $w'(e) = -w(e) + c$ diperlukan agar <em>Maximum Spanning Tree</em> dapat dicari dengan Kruskal.</p>
  </details>

  <details>
  <summary><h3>E. Menguji klaim jebakan: transformasi yang merusak urutan MST</h3></summary>

  <p><strong>Catatan:</strong> Mengenali jenis transformasi yang tampak sederhana tetapi dapat mengubah pohon perentang minimum secara diam-diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jenis transformasi yang tampak sederhana tetapi dapat mengubah pohon perentang minimum secara diam-diam.</p>
  <h4>Poin bahasan</h4><p>Transformasi tidak monoton seperti $f(x) = |x|$ pada bobot campuran negatif–positif dapat membalik urutan sisi dan merusak MST; Pembulatan bobot desimal ke bilangan bulat (misalnya <code>round</code> atau <code>floor</code>) dapat menciptakan bobot kembar buatan yang memunculkan MST baru yang tidak optimal pada graf asli; Penambahan konstanta berbeda per simpul atau per sisi tidak menjaga invarian MST; Memeriksa kemonotonan ketat adalah syarat aman sebelum memodifikasi bobot graf.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelanggaran monotonisitas: $\exists e_1, e_2$ dengan $w(e_1) \lt w(e_2)$ namun $f(w(e_1)) \ge f(w(e_2))$ (Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh kegagalan pembulatan: $w(e_1) = 1{,}4$ dan $w(e_2) = 1{,}6$ setelah <code>round</code> keduanya menjadi $1$ dan $2$, sedangkan $w(e_1)=1{,}4$ dan $w(e_3)=1{,}49$ sama-sama menjadi $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga dengan bobot $(-3, -1, 2)$, fungsi $f(x) = |x|$ mengubah bobot menjadi $(3, 1, 2)$. MST asli adalah $\{-3, -1\}$ (bobot $-4$), tetapi MST hasil $f$ menjadi $\{1, 2\}$ yang mewakili sisi asli $\{-1, 2\}$ (bobot $+1$, salah besar!). Latihan: apakah fungsi <code>floor</code> pada graf dengan bobot desimal selalu mempertahankan MST? (jawab: tidak, karena dua sisi berbeda bisa runtuh ke bilangan bulat yang sama).</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas batas perubahan bobot satu sisi spesifik akan dibahas mendalam di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi pagar kewaspadaan penting saat memproses data bobot dunia nyata atau soal numerik.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan bobot pecahan sebelum menjalankan MST lalu menganggap hasilnya pasti optimal pada nilai asli yang presisi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Hutan Perentang Minimum (MSF) dan Graf Tak Terhubung</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas definisi MST ke graf tak terhubung melalui konsep Hutan Perentang Minimum (Minimum Spanning Forest, MSF), lengkap dengan jumlah sisi, adaptasi algoritma, serta aplikasinya pada jaringan terfragmentasi.</p>

  <details>
  <summary><h3>A. Definisi Hutan Perentang Minimum (MSF) dan jumlah sisi</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan Hutan Perentang Minimum untuk graf dengan $k$ komponen terhubung beserta rumus eksak jumlah sisinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan Hutan Perentang Minimum untuk graf dengan $k$ komponen terhubung beserta rumus eksak jumlah sisinya.</p>
  <h4>Poin bahasan</h4><p>Graf tak terhubung dengan $k \ge 2$ komponen terhubung tidak memiliki satu pohon perentang tunggal; Perluasan alaminya adalah Hutan Perentang Minimum (MSF): himpunan saling lepas berisi satu MST untuk setiap komponen terhubung; Jika graf memiliki $n$ simpul dan $k$ komponen terhubung, maka setiap hutan perentang memiliki tepat $n - k$ sisi; Total bobot MSF adalah jumlah dari bobot MST masing-masing komponen: $w(F^*) = \sum_{i=1}^k w(T_i^*)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf $G = (V, E, w)$ dengan komponen terhubung $G_1, \dots, G_k$; MSF $F^* = \bigcup_{i=1}^k T_i^*$ dengan $|E(F^*)| = |V| - k$ (Diestel, 2017, Bab 1.5; Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas jumlah sisi hutan: $|E(F^*)| = \sum_{i=1}^k (|V(G_i)| - 1) = \left(\sum_{i=1}^k |V(G_i)|\right) - k = n - k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: graf berorde $7$ yang terdiri atas segitiga $(1,2,3)$ dan bujur sangkar $(4,5,6,7)$ memiliki $k=2$ komponen terhubung. MST segitiga memakai $2$ sisi dan MST bujur sangkar memakai $3$ sisi, sehingga MSF seluruh graf memuat tepat $2+3=5 = 7-2$ sisi. Latihan: jika sebuah graf berorde $12$ terdiri atas $4$ komponen terhubung (termasuk $1$ simpul terisolasi), berapa banyak sisi pada MSF-nya? (jawab: $12 - 4 = 8$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Sifat dasar hutan dan komponen terhubung tanpa bobot sudah dibahas di Buku 24 dan Buku 25.</p>
  <h4>Keterkaitan</h4><p>Menjadi generalisasi alami dari Bab 1 yang sebelumnya mensyaratkan graf terhubung.</p>
  <h4>Kesalahan umum</h4><p>Menganggap algoritma gagal atau berhenti terlalu cepat ketika jumlah sisi yang terkumpul kurang dari $n-1$ pada graf tak terhubung.</p>
  </details>

  <details>
  <summary><h3>B. Menjalankan Kruskal pada graf tak terhubung tanpa modifikasi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa algoritma Kruskal secara otomatis menghasilkan MSF ketika menerima graf tak terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa algoritma Kruskal secara otomatis menghasilkan MSF ketika menerima graf tak terhubung.</p>
  <h4>Poin bahasan</h4><p>Kruskal menelusuri seluruh sisi dalam urutan bobot menaik dan menerima sisi jika kedua ujungnya berbeda komponen; Pada graf dengan $k$ komponen, sisi antar-komponen memang tidak pernah ada, sehingga Kruskal berhenti saat semua sisi telah dipindai; Hasil akhir Kruskal berisi tepat $n - k$ sisi yang membentuk MST pada tiap-tiap komponen; Satu-satunya penyesuaian yang perlu diperhatikan adalah kondisi berhenti dini: Kruskal tidak akan pernah mencapai $n-1$ sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluaran $\text{MST-Kruskal}(G, w)$ pada graf $k$-komponen selalu memenuhi $|A| = n - k$ dan $A$ adalah MSF (Cormen dkk., 2022, Bab 21.2; Kruskal, 1956).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $|A| \lt n - 1$ setelah seluruh sisi habis dievaluasi, maka banyaknya komponen terhubung graf tepat $k = n - |A|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf 5 simpul dengan sisi $AB=2, BC=4, AC=3, DE=5$ (komponen $\{A,B,C\}$ dan $\{D,E\}$), Kruskal memilih $AB(2), AC(3), DE(5)$ dan menolak $BC(4)$, lalu selesai dengan $3$ sisi ($k = 5-3 = 2$). Latihan: berapa komponen terhubung sebuah graf berorde $20$ bila Kruskal menerima tepat $17$ sisi? (jawab: $20 - 17 = 3$ komponen).</p>
  <h4>Batas Cakupan</h4><p>Optimasi pemberhentian dini di Bab 12D hanya valid apabila graf sudah dijamin terhubung sejak awal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis Kruskal (Bab 7–8) untuk masukan graf umum.</p>
  <h4>Kesalahan umum</h4><p>Memasang syarat berhenti <code>while |A| &lt; n - 1</code> tanpa mengecek apakah daftar sisi sudah habis, sehingga memicu <em>error</em> indeks di graf tak terhubung.</p>
  </details>

  <details>
  <summary><h3>C. Adaptasi Prim dan Borůvka untuk menghasilkan MSF</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan modifikasi ringan agar Prim dan Borůvka tetap dapat mengembalikan seluruh hutan perentang minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan modifikasi ringan agar Prim dan Borůvka tetap dapat mengembalikan seluruh hutan perentang minimum.</p>
  <h4>Poin bahasan</h4><p>Pada Prim, bungkus eksekusi standar dalam loop luar: selama masih ada simpul $v$ yang belum dikunjungi, jalankan Prim dengan akar baru $v$; Setiap pemanggilan Prim akan menuntaskan satu MST lengkap untuk satu komponen terhubung hingga seluruh $n$ simpul tercover; Pada Borůvka, setiap putaran berhenti ketika tidak ada satu pun komponen yang memiliki sisi keluar menuju komponen lain; Dengan modifikasi sederhana tersebut, ketiga algoritma utama tetap memberikan total bobot MSF yang sama persis.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur <em>MSF-Prim</em>: ulangi $\text{Prim}(G, w, v)$ untuk setiap $v \in V$ yang belum berada di komponen hasil sebelumnya (Bondy & Murty, 2008, Bab 6.1; Cormen dkk., 2022, Bab 21.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompleksitas total <em>MSF-Prim</em> tetap $O(|E| \log |V|)$ atau $O((|V|+|E|)\log |V|)$ karena setiap simpul dan sisi hanya diproses pada komponennya sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf dua komponen $\{A-B-C\}$ dan $\{D-E\}$, Prim pertama dari $A$ menuntaskan $\{A,B,C\}$; loop luar menemukan $D$ belum tercover, lalu menjalankan Prim kedua dari $D$ untuk menuntaskan $\{D,E\}$. Latihan: jika ada $1$ simpul terisolasi $Z$, berapa sisi yang ditambahkan Prim ketika $Z$ menjadi akar? (jawab: $0$ sisi).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan BFS/DFS untuk sekadar mendeteksi komponen terhubung dibahas pada Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan catatan batas konektivitas pada Bab 11E dan Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menginisialisasi ulang bobot menjadi nol atau memaksa sisi fiktif berbobot $\infty$ tanpa membuangnya kembali dari hutan akhir.</p>
  </details>

  <details>
  <summary><h3>D. Trik penambahan simpul bantu (<em>super-node</em>) untuk memodelkan MSF</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan teknik pemodelan graf dengan menambahkan satu simpul virtual untuk menghubungkan seluruh komponen yang terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan teknik pemodelan graf dengan menambahkan satu simpul virtual untuk menghubungkan seluruh komponen yang terputus.</p>
  <h4>Poin bahasan</h4><p>Tambahkan satu simpul virtual $s$ yang terhubung ke setiap simpul $v \in V$ dengan sisi berbobot besar $M$ (lebih besar dari seluruh bobot asli); Jalankan algoritma MST standar satu kali pada graf baru $G'$ yang kini pasti terhubung; Setiap komponen asli akan memakai tepat satu sisi virtual berbobot $M$ untuk tersambung ke $s$, sehingga total sisi virtual di MST adalah $k$; Setelah seluruh sisi yang menempel pada $s$ dihapus kembali dari MST, sisa sisinya tepat membentuk MSF dari graf asli $G$.</p>
  <h4>Definisi &amp; notasi</h4><p>Graf bantu $G' = (V \cup \{s\}, E \cup \{sv : v \in V\})$ dengan $w(sv) = M \gt \max_{e \in E} w(e)$ (West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan bobot: $w(T^*(G')) = w(F^*(G)) + k \cdot M$ dengan $k$ banyaknya komponen terhubung $G$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf dua komponen ($AB=2, CD=3$) dengan $M=100$, MST graf bantu $G'$ memilih $\{AB, CD, sA, sC\}$ (bobot $205$). Menghapus sisi virtual $sA$ dan $sC$ menyisakan MSF $= \{AB, CD\}$ berbobot $5$. Latihan: apa risikonya jika $M$ dipilih lebih kecil daripada bobot suatu sisi asli di dalam komponen? (jawab: MST bisa memilih dua sisi virtual ke $s$ untuk menghindari sisi asli mahal tersebut, sehingga merusak MSF).</p>
  <h4>Batas Cakupan</h4><p>Teknik <em>super-node</em> ini juga berguna untuk memodelkan jaringan dengan <em>biaya sambungan ke pusat pasokan</em> berbeda per lokasi (lihat Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori MSF dengan teknik pemodelan masalah jaringan dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sisi virtual dengan bobot $M$ boleh dipilih lebih dari satu kali dalam satu komponen asli tanpa merusak kebenaran MSF.</p>
  </details>

  <details>
  <summary><h3>E. Koneksi MSF dengan pengelompokan (<em>single-linkage clustering</em>)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa menghentikan Kruskal saat tersisa $k$ komponen secara alami mempartisi simpul menjadi $k$ kelompok dengan jarak antar-kelompok maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa menghentikan Kruskal saat tersisa $k$ komponen secara alami mempartisi simpul menjadi $k$ kelompok dengan jarak antar-kelompok maksimum.</p>
  <h4>Poin bahasan</h4><p>Jika Kruskal dijalankan pada graf lengkap berbobot jarak dan dihentikan tepat saat tersisa $k$ komponen (yakni setelah $n - k$ sisi diterima), terbentuk sebuah MSF untuk $k$ klaster; Partisi ini tepat merupakan <em>single-linkage clustering</em> dengan $k$ klaster; Jarak minimum antar dua klaster yang berbeda (<em>spacing</em>) adalah bobot sisi pertama yang akan menghubungkan keduanya jika Kruskal dilanjutkan; Sifat ini membuat algoritma MST sangat penting dalam statistika multivariat dan pembelajaran mesin tanpa supervisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak (<em>spacing</em>) partisi $k$-klaster $\mathcal{P} = (C_1, \dots, C_k)$: $\text{spacing}(\mathcal{P}) = \min\{w(u,v) : u \in C_i,\; v \in C_j,\; i \neq j\}$ (Cormen dkk., 2022, Bab 21.2; Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Teorema <em>k-clustering</em> maksimum: menghentikan Kruskal pada $n - k$ sisi (ekuivalen menghapus $k - 1$ sisi terberat dari MST) memaksimumkan <em>spacing</em> antar-klaster.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 4 titik segaris dengan koordinat $0, 1, 5, 6$, MST memiliki sisi $(0,1)=1$, $(5,6)=1$, dan $(1,5)=4$. Menghapus $1$ sisi terberat $(1,5)=4$ menghasilkan $2$ klaster $\{0,1\}$ dan $\{5,6\}$ dengan <em>spacing</em> maksimum $4$. Latihan: untuk membagi graf berorde $10$ menjadi $3$ klaster, berapa sisi terberat MST yang harus dihapus? (jawab: $3 - 1 = 2$ sisi terberat).</p>
  <h4>Batas Cakupan</h4><p>Detail metode pengelompokan lain (<em>k-means</em>, <em>complete-linkage</em>) berada di luar ranah Matematika Diskrit ini.</p>
  <h4>Keterkaitan</h4><p>Akan dirangkum kembali dalam studi kasus aplikasi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa menghapus $k$ sisi terberat MST menghasilkan $k$ klaster (padahal menghapus $k$ sisi dari pohon menghasilkan $k+1$ komponen!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Variasi Optimasi: Pohon Maksimum dan Kendala Sisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas variasi populer masalah pohon perentang optimal: Pohon Perentang Maksimum (MaxST), sisi wajib masuk/keluar, serta kendala <em>bottleneck</em> (sisi terberat minimum).</p>

  <details>
  <summary><h3>A. Pohon Perentang Maksimum (Maximum Spanning Tree, MaxST)</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan masalah memaksimalkan jumlah bobot pohon perentang dan membuktikan bahwa pembalikan urutan sisi pada Kruskal/Prim menyelesaikannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan masalah memaksimalkan jumlah bobot pohon perentang dan membuktikan bahwa pembalikan urutan sisi pada Kruskal/Prim menyelesaikannya.</p>
  <h4>Poin bahasan</h4><p>Pada aplikasi kapasitas bandwidth, keuntungan, atau reliabilitas, kita ingin memilih pohon perentang dengan <em>jumlah bobot terbesar</em>; Sesuai dualitas tanda pada Bab 14D, MaxST pada $(G, w)$ sama persis dengan MST pada $(G, -w)$; Secara praktis, cukup urutkan sisi dari bobot <em>terbesar ke terkecil</em> pada Kruskal, atau gunakan <code>Extract-Max</code> pada Prim; Seluruh sifat potongan dan siklus berlaku terbalik: sisi <em>terberat</em> pada potongan aman masuk, dan sisi <em>teringan</em> pada siklus aman dibuang.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah MaxST: cari $T^* \in \mathcal{T}(G)$ yang memaksimalkan $w(T) = \sum_{e \in E(T)} w(e)$ (Cormen dkk., 2022, Bab 21.1; Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dualitas: $T^*$ adalah MaxST untuk $w \iff T^*$ adalah MST untuk $w' = -w$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $C_4$ berbobot $(2, 5, 6, 9)$, MaxST membuang sisi teringan $2$ dan mengambil $\{5, 6, 9\}$ dengan bobot maksimum $20$. Latihan: pada jaringan pipa air berkapasitas besar, apakah MaxST menjamin kapasitas jalur antar dua titik selalu besar? (jawab: ya, bahkan MaxST sekaligus memaksimumkan kapasitas leher botol jalur antar setiap pasang simpul!).</p>
  <h4>Batas Cakupan</h4><p>Koneksi kapasitas <em>bottleneck</em> dibahas khusus pada Bab 16D.</p>
  <h4>Keterkaitan</h4><p>Menurunkan langsung konsep transformasi negatif dari Bab 14D menjadi varian optimasi mandiri.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $w'(e) = 1/w(e)$ lalu mengira selalu sama dengan MaxST (padahal $1/x$ hanya mempertahankan urutan relatif, bisa mengubah perbandingan total jumlah bobot antar pohon!).</p>
  </details>

  <details>
  <summary><h3>B. MST dengan kendala sisi wajib masuk (<em>mandatory edges</em>)</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis cara mencari pohon perentang berbobot minimum yang diwajibkan memuat himpunan sisi tertentu $F \subseteq E$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis cara mencari pohon perentang berbobot minimum yang diwajibkan memuat himpunan sisi tertentu $F \subseteq E$.</p>
  <h4>Poin bahasan</h4><p>Misalkan $F \subseteq E$ adalah himpunan sisi yang wajib ada di dalam pohon perentang (misalnya kabel utama yang sudah terpasang); Syarat kelayakan pertama: $F$ harus <em>asiklik</em> (tidak memuat siklus); jika $F$ mengandung siklus, tidak ada pohon perentang yang dapat memuat $F$; Jika $F$ asiklik, inisialisasi algoritma Kruskal dengan langsung memasukkan seluruh sisi $F$ ke dalam himpunan $A$ (dan satukan ujung-ujungnya di DSU); Selanjutnya jalankan iterasi Kruskal normal pada sisa sisi $E \setminus F$ yang diurutkan menaik hingga terbentuk pohon lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah MST berkendala inklusi: $\min\{w(T) : T \in \mathcal{T}(G),\; F \subseteq E(T)\}$ dengan prasyarat $F$ hutan (Cormen dkk., 2022, Bab 21.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah sisi tambahan yang masih harus dipilih dari $E \setminus F$ adalah $(n - 1) - |F|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga $(2, 4, 7)$, jika sisi berbobot $7$ wajib masuk ($F = \{7\}$), Kruskal mengunci sisi $7$ lalu memilih sisi termurah yang tidak membentuk siklus, yakni $2$, sehingga hasil optimal berkendala adalah $\{7, 2\}$ berbobot $9$. Latihan: kapan masalah ini tidak memiliki solusi sama sekali? (jawab: ketika $F$ mengandung minimal satu siklus).</p>
  <h4>Batas Cakupan</h4><p>Kasus khusus jika kendala berupa <em>derajat simpul</em> tertentu (misalnya <em>degree-constrained MST</em>) menjadi NP-hard dan di luar cakupan algoritma serakah.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan fleksibilitas inisialisasi DSU pada Kruskal (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan Kruskal normal terlebih dahulu lalu memaksa menempelkan sisi wajib $F$ secara ad-hoc tanpa membuang sisi terberat di siklus yang terbentuk.</p>
  </details>

  <details>
  <summary><h3>C. MST dengan kendala sisi terlarang (<em>forbidden edges</em>)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan penanganan sisi yang tidak boleh digunakan dalam solusi MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penanganan sisi yang tidak boleh digunakan dalam solusi MST.</p>
  <h4>Poin bahasan</h4><p>Untuk sisi yang dilarang masuk ($X \subseteq E$), cukup hapus seluruh sisi $X$ dari graf sehingga diperoleh subgraf $G' = G - X$; Syarat kelayakan: subgraf $G'$ harus tetap terhubung agar pohon perentang masih ada; Setelah itu, jalankan Kruskal, Prim, atau Borůvka secara biasa pada $G'$; Pendekatan ini sering dipakai untuk menguji <em>kebergantungan</em> jaringan pada satu ruas kritis (lihat analisis sensitivitas Bab 17).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah MST berkendala eksklusi: $\min\{w(T) : T \in \mathcal{T}(G),\; E(T) \cap X = \emptyset\} = \text{MST}(G - X)$ (Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika suatu sisi $e \in X$ merupakan jembatan di $G$, maka $G - X$ terputus sehingga tidak ada pohon perentang yang menghindari $e$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $C_4$ berbobot $(1, 3, 5, 8)$ dengan sisi $1$ terlarang, graf tersisa adalah lintasan $3-5-8$ sehingga MST berkendala berbobot $16$. Latihan: jika kedua kendala (wajib $F$ dan terlarang $X$) digabung sekaligus, apa syarat awal agar masalah layak? (jawab: $F \cap X = \emptyset$, $F$ asiklik, dan $G - X$ terhubung).</p>
  <h4>Batas Cakupan</h4><p>Gabungan sisi terlarang dan jembatan digunakan ulang dalam perhitungan <em>second-best MST</em> (Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan langsung menuju algoritma uji sensitivitas Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah penghapusan sisi terlarang memutus graf menjadi beberapa komponen.</p>
  </details>

  <details>
  <summary><h3>D. Pohon Perentang <em>Bottleneck</em> (Minimax Spanning Tree)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan teorema menakjubkan bahwa setiap MST otomatis meminimumkan bobot sisi <em>terberat</em> di antara seluruh pohon perentang graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema menakjubkan bahwa setiap MST otomatis meminimumkan bobot sisi <em>terberat</em> di antara seluruh pohon perentang graf.</p>
  <h4>Poin bahasan</h4><p>Sebuah <em>Minimum Bottleneck Spanning Tree</em> (MBST) adalah pohon perentang yang meminimumkan nilai $\max_{e \in E(T)} w(e)$; Setiap MST selalu merupakan MBST! Jika ada pohon lain dengan sisi maksimum lebih kecil, <em>cycle property</em> atau <em>cut property</em> menghasilkan kontradiksi; Sebaliknya, tidak setiap MBST merupakan MST: dua pohon bisa memiliki sisi maksimum sama, tetapi jumlah bobot totalnya berbeda; Sifat ini juga berlaku untuk jalur: lintasan unik antara dua simpul $u$ dan $v$ pada MST adalah jalur <em>minimax</em> (sisi terberat paling kecil) di seluruh graf.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema MBST: $\forall T^* \in \text{MST}(G),\; \max_{e \in E(T^*)} w(e) = \min_{T \in \mathcal{T}(G)} \max_{e \in E(T)} w(e)$ (Cormen dkk., 2022, Bab 21, Soal 21-3; Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Implikasi jalur <em>minimax</em>: untuk setiap $u, v \in V$, $\max_{e \in P_{T^*}(u,v)} w(e) = \min_{P: u \rightsquigarrow v} \max_{e \in P} w(e)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf $C_4$ berbobot $(1, 3, 5, 8)$, MST $\{1, 3, 5\}$ memiliki sisi maksimum $5$. Pohon $\{1, 5, 8\}$ memiliki maksimum $8$ (lebih buruk). Bagaimana dengan graf dengan sisi $(1, 2, 5, 5)$? Pohon $\{1, 2, 5_a\}$ dan $\{1, 5_a, 5_b\}$ keduanya memiliki <em>bottleneck</em> $5$ (sama-sama MBST), tetapi hanya $\{1, 2, 5_a\}$ yang merupakan MST (bobot $8$ vs $11$). Latihan: mengapa konvoi truk di jalan berbatas berat selalu cukup melihat jalur pada <em>Maximum Spanning Tree</em> dari batas berat jalan? (jawab: karena MaxST memaksimumkan kapasitas minimum <em>maximin</em> di sepanjang setiap jalur).</p>
  <h4>Batas Cakupan</h4><p>Versi <em>bottleneck</em> tanpa syarat optimasi jumlah total bahkan bisa dicari dalam waktu linear $O(|V|+|E|)$ (algoritma Camerini).</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi favorit teori MST dalam masalah perutean logistik dan jaringan komunikasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa setiap pohon yang memiliki sisi maksimum sama kecilnya dengan MST otomatis juga merupakan MST.</p>
  </details>

  <details>
  <summary><h3>E. Biaya simpul dan biaya sambungan ke pusat: reduksi ke MST</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara mereduksi masalah gabungan biaya simpul (<em>node weight</em> seperti pembangunan genset lokal) dan biaya sisi menjadi masalah MST standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara mereduksi masalah gabungan biaya simpul (<em>node weight</em> seperti pembangunan genset lokal) dan biaya sisi menjadi masalah MST standar.</p>
  <h4>Poin bahasan</h4><p>Dalam desain jaringan nyata, setiap lokasi $v$ kadang boleh memilih: membangun fasilitas mandiri berbiaya $c(v)$ atau menyambung kabel ke lokasi lain berbiaya $w(u,v)$; Masalah ini dapat direduksi menjadi MST murni dengan menambahkan satu simpul virtual <em>sumber</em> $s$; Hubungkan $s$ ke setiap simpul $v \in V$ dengan sisi berbobot $c(v)$; Jalankan Kruskal atau Prim pada graf diperluas tersebut: setiap komponen yang menempel pada $s$ mewakili satu wilayah layanan yang ditenagai oleh fasilitas mandiri termurah di komponen itu.</p>
  <h4>Definisi &amp; notasi</h4><p>Reduksi graf $G' = (V \cup \{s\}, E \cup \{sv : v \in V\})$ dengan $w'(sv) = c(v)$ dan $w'(e) = w(e)$ untuk $e \in E$ (Rosen, 2019, Bab 11.5; Cormen dkk., 2022, Bab 21).</p>
  <h4>Rumus &amp; prosedur</h4><p>Total biaya optimum = $\sum_{v \text{ mandiri}} c(v) + \sum_{e \text{ kabel}} w(e) = w'(T^*(G'))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua desa $A, B$ dengan biaya genset $c(A)=10, c(B)=12$ dan kabel $w(A,B)=5$. Di $G'$, segitiga $s-A-B$ berbobot $(10, 12, 5)$. MST memilih $\{AB(5), sA(10)\}$ berbobot $15$ (artinya bangun genset di $A$, sambung kabel ke $B$). Jika kabel naik menjadi $15$, MST memilih $\{sA(10), sB(12)\}$ berbobot $22$ (bangun genset di masing-masing desa). Latihan: apakah mungkin MST pada $G'$ tidak memuat satu pun sisi yang menempel pada $s$? (jawab: tidak mungkin, karena $s$ harus terhubung ke pohon perentang).</p>
  <h4>Batas Cakupan</h4><p>Bandingkan teknik <em>super-node</em> di sini dengan trik Bab 15D yang memakai bobot $M$ besar untuk memodelkan graf tak terhubung.</p>
  <h4>Keterkaitan</h4><p>Memberikan jembatan praktis antara pemodelan matematika dan aplikasi jaringan nyata di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan simpul virtual $s$ ke dalam graf sehingga kebingungan cara membandingkan biaya lokal dengan biaya kabel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: MST Kedua Terbaik (Second-Best MST) dan Uji Sensitivitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji struktur MST kedua terbaik (<em>second-best spanning tree</em>) dan rentang toleransi perubahan bobot sisi tanpa menggoyahkan keoptimalan MST saat ini.</p>

  <details>
  <summary><h3>A. Definisi Second-Best MST dan sifat perbedaan tepat satu sisi</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan pohon perentang kedua terbaik dan membuktikan bahwa terdapat second-best MST yang berbeda tepat satu sisi dari MST awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan pohon perentang kedua terbaik dan membuktikan bahwa terdapat second-best MST yang berbeda tepat satu sisi dari MST awal.</p>
  <h4>Poin bahasan</h4><p>Jika $T^*$ adalah MST dari graf $G$, maka <em>second-best spanning tree</em> $T_2$ adalah pohon perentang di $\mathcal{T}(G) \setminus \{T^*\}$ dengan bobot total terkecil; Catatan penting: jika MST tidak tunggal, bobot $w(T_2)$ dapat sama dengan $w(T^*)$; beberapa literatur juga mendefinisikan <em>strict second-best</em> dengan syarat $w(T_2) \gt w(T^*)$; Teorema klasik menyatakan selalu terdapat suatu <em>second-best spanning tree</em> $T_2$ yang diperoleh dari $T^*$ dengan tepat satu pertukaran sisi (<em>single edge swap</em>): $T_2 = T^* \cup \{e\} \setminus \{f\}$; Sifat ini memangkas pencarian dari seluruh pohon perentang (yang bisa eksponensial) menjadi cukup menguji $|E| - (|V|-1)$ sisi luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi: $T_2 \in \arg\min\{w(T) : T \in \mathcal{T}(G),\; T \neq T^*\}$ dan syarat <em>strict</em> $w(T_2) \gt w(T^*)$ (Cormen dkk., 2022, Bab 21, Soal 21-1; West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertukaran satu sisi: $T_2 = (T^* \setminus \{f\}) \cup \{e\}$ dengan $e \in E \setminus E(T^*)$ dan $f \in P_{T^*}(u,v)$ di mana $e = uv$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_4$ berbobot $(1, 3, 5, 8)$, MST adalah $\{1, 3, 5\}$ berbobot $9$. Satu-satunya sisi luar adalah $8$; menukarnya dengan sisi terberat di jalurnya ($5$) menghasilkan $\{1, 3, 8\}$ berbobot $12$, yang merupakan <em>second-best MST</em>. Latihan: jika MST tidak tunggal (misal $C_3$ berbobot $(2,2,2)$), berapakah selisih $w(T_2) - w(T^*)$ untuk definisi <em>non-strict</em>? (jawab: $0$).</p>
  <h4>Batas Cakupan</h4><p>Pencarian pohon ke-$k$ terbaik umum (lebih dari 2) berada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadikan pertukaran sisi dari <em>cycle property</em> (Bab 4) sebagai alat pencarian terstruktur.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>second-best MST</em> harus selalu berbeda <em>minimal dua</em> sisi atau mengira kita perlu membuang satu sisi MST secara acak tanpa menguji semua sisi luar.</p>
  </details>

  <details>
  <summary><h3>B. Algoritma mencari Second-Best MST menggunakan bobot maksimum jalur</h3></summary>

  <p><strong>Catatan:</strong> Merancang prosedur sistematis untuk menemukan <em>second-best MST</em> dalam waktu $O(|V|^2)$ atau $O(|E| \log |V|)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang prosedur sistematis untuk menemukan <em>second-best MST</em> dalam waktu $O(|V|^2)$ atau $O(|E| \log |V|)$.</p>
  <h4>Poin bahasan</h4><p>Pertama, hitung satu MST awal $T^*$ (misalnya dengan Kruskal atau Prim); Untuk setiap sisi luar $e = (u, v) \in E \setminus E(T^*)$, perhatikan lintasan unik $P_{T^*}(u, v)$ di dalam $T^*$; Agar selisih kenaikan bobot $w(e) - w(f)$ sekecil mungkin, sisi $f \in P_{T^*}(u, v)$ yang dihapus harus memiliki bobot <em>terbesar</em> (untuk versi <em>strict</em>, bobot terbesar yang masih $\lt w(e)$); Ambil nilai $\min_{e \in E \setminus E(T^*)} (w(e) - w(f_e))$ untuk memperoleh kenaikan minimum menuju $T_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kandidat selisih minimum: $\Delta^* = \min_{e=(u,v) \notin T^*} \left(w(e) - \max_{f \in P_{T^*}(u,v)} w(f)\right)$ (Cormen dkk., 2022, Bab 21, Soal 21-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bobot <em>second-best MST</em>: $w(T_2) = w(T^*) + \Delta^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf 6 simpul Bab 10D ($T^* = \{BC(1), AC(2), DE(2), EF(3), BD(5)\}$, total $13$), sisi luarnya: $AB(4)$ jalur $\{AC(2), CB(1)\}$ maks $2$ ($\Delta=2$); $DF(6)$ jalur $\{DE(2), EF(3)\}$ maks $3$ ($\Delta=3$); $CD(8)$ jalur $\{CB(1), BD(5)\}$ maks $5$ ($\Delta=3$); $CE(10)$ jalur $\{CB(1), BD(5), DE(2)\}$ maks $5$ ($\Delta=5$). Kenaikan terkecil $\Delta^* = 2$ dari menukar $AB(4)$ dengan $AC(2)$, sehingga $w(T_2) = 13 + 2 = 15$! Latihan: pohon baru apa yang dihasilkan? (jawab: $\{BC, AB, DE, EF, BD\}$).</p>
  <h4>Batas Cakupan</h4><p>Untuk graf sangat besar, pencarian maksimum jalur dapat dipercepat dengan <em>binary lifting</em> / LCA (ranah Algoritma Lanjut di Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali contoh terhitung Bab 10D agar pembaca melihat kesinambungan antar-bab.</p>
  <h4>Kesalahan umum</h4><p>Untuk versi <em>strict second-best</em> ketika $w(e) = \max_{f \in P} w(f)$, keliru menghitung $\Delta = 0$ alih-alih mencari bobot terbesar kedua yang ketat lebih kecil dari $w(e)$.</p>
  </details>

  <details>
  <summary><h3>C. Uji sensitivitas perubahan bobot sisi yang berada di dalam MST</h3></summary>

  <p><strong>Catatan:</strong> Menghitung batas maksimum kenaikan bobot sebuah sisi MST $f \in E(T^*)$ sebelum ia tergantikan oleh sisi luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas maksimum kenaikan bobot sebuah sisi MST $f \in E(T^*)$ sebelum ia tergantikan oleh sisi luar.</p>
  <h4>Poin bahasan</h4><p>Jika bobot sisi MST $f \in E(T^*)$ <em>diturunkan</em> (semakin murah), $T^*$ pasti tetap optimal—tidak ada batas bawah perubahan; Sebaliknya, jika bobot $f$ <em>dinaikkan</em>, ia mulai terancam digantikan oleh sisi luar $e \notin E(T^*)$ yang menyeberangi potongan $(V_1, V_2)$ akibat penghapusan $f$ dari $T^*$; Toleransi maksimum kenaikan $w(f)$ adalah selisih hingga mencapai bobot sisi luar paling ringan pada potongan tersebut; Nilai batas atas itu disebut <em>batas stabilitas atas</em> sisi $f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $f \in E(T^*)$, definisikan potongan $C_f$ hasil penghapusan $f$ dari $T^*$; batas atas: $U(f) = \min\{w(e) : e \in \delta(C_f) \setminus \{f\}\}$ (Bondy & Murty, 2008, Bab 6.1; West, 2001, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat $T^*$ tetap MST setelah $w(f)$ diubah menjadi $w'(f)$: $w'(f) \le U(f)$ (jika $\delta(C_f) = \{f\}$ yakni jembatan, maka $U(f) = +\infty$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf Bab 10D, tinjau sisi MST $BD(5)$. Menghapus $BD$ memisah $\{A,B,C\}$ dan $\{D,E,F\}$. Sisi luar lintas potongan itu adalah $CD(8)$ dan $CE(10)$, sehingga $U(BD) = \min(8, 10) = 8$. Selama $w(BD) \le 8$, $T^*$ tetap optimal! Latihan: berapa batas atas untuk sisi $AC(2)$ pada graf yang sama? (jawab: menghapus $AC$ memisah $\{A\}$ dan sisanya; satu-satunya sisi luar lintas adalah $AB(4)$, sehingga $U(AC) = 4$).</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas ini mengasumsikan hanya <em>satu</em> sisi berubah dalam satu waktu (<em>single-edge perturbation</em>).</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung konsep potongan <em>cut property</em> (Bab 3) pada analisis stabilitas keputusan.</p>
  <h4>Kesalahan umum</h4><p>Mengira sisi MST yang sangat ringan tidak pernah bisa tergantikan oleh kenaikan bobotnya.</p>
  </details>

  <details>
  <summary><h3>D. Uji sensitivitas perubahan bobot sisi yang berada di luar MST</h3></summary>

  <p><strong>Catatan:</strong> Menghitung batas minimum penurunan bobot sebuah sisi non-MST $e \notin E(T^*)$ sebelum ia berhasil masuk menggantikan sisi di MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas minimum penurunan bobot sebuah sisi non-MST $e \notin E(T^*)$ sebelum ia berhasil masuk menggantikan sisi di MST.</p>
  <h4>Poin bahasan</h4><p>Jika bobot sisi luar $e \notin E(T^*)$ <em>dinaikkan</em> (semakin mahal), $T^*$ pasti tetap optimal—tidak ada batas atas; Jika bobot $e = (u, v)$ <em>diturunkan</em>, ia mulai mengancam sisi terberat di lintasan unik $P_{T^*}(u, v)$ pada pohon $T^*$; Toleransi minimum penurunan $w(e)$ adalah $L(e) = \max_{f \in P_{T^*}(u,v)} w(f)$; Begitu $w'(e) \lt L(e)$, sisi $e$ wajib masuk ke MST baru menggantikan sisi terberat di jalurnya tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $e = (u,v) \in E \setminus E(T^*)$, batas bawah: $L(e) = \max\{w(f) : f \in P_{T^*}(u,v)\}$ (Bondy & Murty, 2008, Bab 6.1; Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat $T^*$ tetap MST setelah $w(e)$ diubah menjadi $w'(e)$: $w'(e) \ge L(e)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada graf Bab 10D, tinjau sisi luar $DF(6)$. Jalur $P_{T^*}(D,F)$ adalah $D-E(2)-F(3)$, sehingga $L(DF) = \max(2, 3) = 3$. Jadi $DF$ harus turun lebih dari $3$ satuan (menjadi $\lt 3$) agar bisa masuk menggantikan $EF(3)$! Latihan: berapa batas bawah bagi sisi luar $CE(10)$ agar dapat menembus MST? (jawab: jalur $C-B(1)-D(5)-E(2)$, sehingga $L(CE) = 5$).</p>
  <h4>Batas Cakupan</h4><p>Perhatikan dualitas indah: batas sisi dalam ditentukan oleh potongan (<em>cut</em>), batas sisi luar ditentukan oleh siklus (<em>cycle</em>).</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran teori dualitas antara Bab 3 (<em>cut</em>), Bab 4 (<em>cycle</em>), dan aplikasi kestabilan jaringan.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa sisi jembatan di dalam MST memiliki batas atas $+\infty$ dan tidak mungkin digantikan oleh perubahan bobot sebesar apa pun.</p>
  </details>

  <details>
  <summary><h3>E. Pembaruan dinamis lokal saat satu sisi graf berubah bobot atau ditambah</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan aturan cepat memperbarui MST ketika tepat satu sisi baru ditambahkan ke graf tanpa menjalankan ulang Kruskal dari nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan aturan cepat memperbarui MST ketika tepat satu sisi baru ditambahkan ke graf tanpa menjalankan ulang Kruskal dari nol.</p>
  <h4>Poin bahasan</h4><p>Misalkan sebuah MST $T^*$ sudah diketahui, lalu ditambahkan satu sisi baru $e = (u, v)$ berbobot $w(e)$ ke graf; Sisi $e$ membentuk tepat satu siklus fundamental $C = P_{T^*}(u, v) \cup \{e\}$ bersama $T^*$; Cari sisi terberat $f$ di sepanjang siklus $C$: jika $f = e$, maka $T^*$ tidak berubah; jika $f \neq e$, maka MST baru adalah $(T^* \cup \{e\}) \setminus \{f\}$; Operasi pembaruan ini hanya menelusuri satu lintasan pohon sepanjang maksimal $|V| - 1$ sisi ($O(|V|)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema pembaruan <em>single-edge insertion</em>: $T_{\text{baru}} = (T^* \cup \{e\}) \setminus \{\arg\max_{x \in C} w(x)\}$ (Cormen dkk., 2022, Bab 21; Diestel, 2017, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompleksitas pembaruan: $O(|V|)$ (jauh lebih cepat dibanding mengulang Kruskal $O(|E| \log |V|)$ pada graf padat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada MST $T^* = \{BC(1), AC(2), DE(2), EF(3), BD(5)\}$, tambahkan sisi baru $AE$ berbobot $4$. Siklus fundamentalnya adalah $A-C(2)-B(1)-D(5)-E(2)-A(4)$. Sisi terberat pada siklus itu adalah $BD(5) \gt 4$, sehingga $BD(5)$ dibuang dan $AE(4)$ masuk! MST baru berbobot $13 - 5 + 4 = 12$. Latihan: apa yang terjadi bila sisi baru $AF$ ditambahkan dengan bobot $9$? (jawab: $9$ adalah yang terberat di siklus sehingga langsung ditolak, MST tetap berbobot $13$).</p>
  <h4>Batas Cakupan</h4><p>Kasus penghapusan satu sisi MST jauh lebih mahal secara umum karena harus mencari pengganti minimum lintas potongan dari seluruh $E$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung sifat siklus fundamental dari Buku 25 dan <em>cycle property</em> Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan ulang seluruh algoritma pengurutan sisi dari awal padahal hanya terjadi satu penyisipan sisi tunggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Aplikasi Jaringan, Pengelompokan, dan Jembatan ke Buku 27</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum aplikasi nyata MST di bidang infrastruktur jaringan, pengelompokan data, aproksimasi masalah TSP, serta meletakkan jembatan konseptual menuju Buku 27 (Lintasan Terpendek).</p>

  <details>
  <summary><h3>A. Desain jaringan fisik: listrik, serat optik, dan pipa air</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan MST untuk merancang jaringan distribusi berbiaya konstruksi minimum dengan jaminan konektivitas penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan MST untuk merancang jaringan distribusi berbiaya konstruksi minimum dengan jaminan konektivitas penuh.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik pertama MST (Borůvka, 1926) muncul dari persoalan elektrifikasi jaringan listrik di Moravia; Model grafnya menempatkan gardu/kota sebagai simpul, jalur kabel potensial sebagai sisi, dan biaya pemasangan sebagai bobot; MST menjamin seluruh lokasi terhubung dengan total panjang kabel (atau biaya pembangunan) paling kecil tanpa siklus mubazir; Keterbatasan praktisnya: jaringan nyata sering menambahkan sedikit redundansi siklus agar tidak langsung lumpuh bila satu kabel putus (konsep <em>k-connectivity</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Model jaringan infrastruktur: $G = (V, E, w)$ dengan $w(e)$ biaya pemasangan ruas; biaya minimum = $w(T^*)$ (Prim, 1957, hlm. 1389; Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Redundansi cadangan dapat dianalisis melalui <em>second-best MST</em> (Bab 17) atau penambahan sisi lintas termurah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghubungkan 5 menara BTS dengan biaya pemasangan minimum selalu memerlukan tepat $4$ sambungan tautan (<em>backhaul</em>). Latihan: mengapa desainer jaringan listrik kota kadang tetap memasang $1$–$2$ kabel ekstra di atas MST? (jawab: untuk ketahanan terhadap gangguan tunggal agar jika satu kabel putus, arus tetap bisa mengalir melalui jalur alternatif).</p>
  <h4>Batas Cakupan</h4><p>Analisis ketahanan jaringan terhadap kegagalan titik atau sisi lebih mendalam dipelajari pada topik konektivitas graf.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran motivasi praktis yang telah diperkenalkan di Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap MST sebagai solusi akhir jaringan jalan raya antarkota (di mana waktu tempuh tiap pasangan kota sama pentingnya dengan biaya aspal).</p>
  </details>

  <details>
  <summary><h3>B. Aproksimasi faktor-2 untuk Masalah Pedagang Keliling (Metric TSP)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana MST memberikan jaminan batas atas solusi aproksimasi bagi masalah <em>Traveling Salesperson Problem</em> yang bersifat NP-hard.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana MST memberikan jaminan batas atas solusi aproksimasi bagi masalah <em>Traveling Salesperson Problem</em> yang bersifat NP-hard.</p>
  <h4>Poin bahasan</h4><p>Pada TSP metrik (bobot jarak memenuhi ketidaksamaan segitiga $w(u,w) \le w(u,v) + w(v,w)$), mencari tur Hamiltonian terpendek bersifat NP-hard; Namun, bobot MST selalu menjadi batas bawah ketat: $w(T^*) \le w(\text{OPT})$, karena menghapus satu sisi dari tur optimal menghasilkan suatu pohon perentang; Dengan menelusuri <em>preorder walk</em> (keliling ganda sisi MST, total bobot $2\,w(T^*)$) lalu mengambil jalan pintas (<em>shortcutting</em>) melewati simpul yang sudah dikunjungi, diperoleh tur Hamiltonian valid; Berkat ketidaksamaan segitiga, biaya tur tersebut tidak pernah melebihi $2\,w(T^*) \le 2\,w(\text{OPT})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi-2 <em>Metric TSP</em>: $w(T^*) \le \text{OPT}$ dan $w(H) \le 2\,w(T^*) \le 2\,\text{OPT}$ (Cormen dkk., 2022, Bab 35.2; Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat wajib: ketidaksamaan segitiga $d(x, z) \le d(x, y) + d(y, z)$ untuk seluruh $x, y, z \in V$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika MST sebuah kota berbiaya $100$ km, maka tur <em>preorder</em> dengan jalan pintas dijamin memiliki panjang $\le 200$ km, dan tur optimal sejati pasti $\ge 100$ km. Latihan: mengapa langkah mengambil jalan pintas tidak pernah memperpanjang total tur pada TSP metrik? (jawab: karena mengganti jalur dua langkah $x-y-z$ dengan langsung $x-z$ dijamin $\le w(x,y)+w(y,z)$ oleh ketidaksamaan segitiga).</p>
  <h4>Batas Cakupan</h4><p>Perbaikan faktor aproksimasi menjadi $3/2$ (algoritma Christofides) berada pada cabang Algoritma Lanjut dan Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa <em>Kruskal (1956)</em> secara langsung menyebut TSP di dalam judul makalah aslinya.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan algoritma aproksimasi-2 MST pada graf umum yang melanggar ketidaksamaan segitiga lalu mengira batas $2\,\text{OPT}$ tetap berlaku.</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus ringkas: pengelompokan hierarkis dan segmentasi data</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan sintesis penerapan MST/MSF pada pengelompokan titik (<em>clustering</em>) dan segmentasi citra berbasis graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan sintesis penerapan MST/MSF pada pengelompokan titik (<em>clustering</em>) dan segmentasi citra berbasis graf.</p>
  <h4>Poin bahasan</h4><p>Dalam ilmu data, titik-titik fitur dapat direpresentasikan sebagai simpul dengan bobot sisi berupa jarak ketidakmiripan (<em>dissimilarity</em>); Membentuk MST lalu memotong $k-1$ sisi terberat menghasilkan partisi $k$ kelompok <em>single-linkage</em> (Bab 15E); Dalam segmentasi citra, piksel-piksel bertetangga dihubungkan dengan bobot selisih intensitas warna; pemotongan sisi besar memisahkan objek dari latar belakang; Kelebihan MST dalam pengelompokan adalah mampu mendeteksi bentuk klaster yang memanjang atau tidak bulat (<em>non-convex</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Koneksi <em>single-linkage clustering</em> dan graf ketetanggaan piksel (Cormen dkk., 2022, Bab 21.2; Rosen, 2019, Bab 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Memotong sisi di atas ambang batas $\tau$ menghasilkan komponen klaster di mana seluruh pasangan tetangga di dalam klaster berjarak $\le \tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data berbentuk dua bulan sabit terpisah, <em>k-means</em> gagal memisahkan keduanya dengan baik, sedangkan pemotongan sisi jembatan terpanjang di MST langsung memisahkan kedua lengkungan secara tepat. Latihan: apa kelemahan utama <em>single-linkage</em> berbasis MST bila ada satu titik derau (<em>noise</em>) di antara dua klaster? (jawab: titik derau itu dapat menjembatani kedua klaster sehingga keduanya menyatu secara prematur).</p>
  <h4>Batas Cakupan</h4><p>Implementasi pengolahan citra dan algoritme klaster lanjutan masuk ke ranah Ilmu Komputer dan Sains Data.</p>
  <h4>Keterkaitan</h4><p>Merangkum dan menutup aplikasi MSF Bab 15E dalam konteks pemodelan modern.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua titik yang berjauhan namun dihubungkan rantai padat tidak mungkin berada dalam satu klaster MST.</p>
  </details>

  <details>
  <summary><h3>D. Daftar periksa diagnostik masalah MST dan salah kaprah klasik</h3></summary>

  <p><strong>Catatan:</strong> Menyusun panduan ringkas untuk memverifikasi apakah suatu soal atau pohon hasil benar-benar memenuhi seluruh syarat MST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan ringkas untuk memverifikasi apakah suatu soal atau pohon hasil benar-benar memenuhi seluruh syarat MST.</p>
  <h4>Poin bahasan</h4><p>Uji 1 (Struktur): apakah hasilnya memuat tepat $|V| - 1$ sisi (untuk graf terhubung) dan tidak memiliki siklus?; Uji 2 (Sifat potongan): apakah setiap sisi $f$ di pohon merupakan sisi minimum pada potongan $(V_1, V_2)$ yang muncul saat $f$ dihapus?; Uji 3 (Sifat siklus): apakah setiap sisi luar $e$ memiliki bobot $\ge$ semua sisi di jalur unik pohon antara kedua ujungnya?; Uji 4 (Tujuan masalah): pastikan soal memang meminta <em>minimum jumlah seluruh bobot</em>, bukan jarak terpendek dari satu sumber.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga uji ekuivalen optimalitas MST: konektivitas asiklik ($|E|=n-1$), kondisi potongan lokal, dan kondisi siklus lokal (West, 2001, Bab 2.3; Bondy & Murty, 2008, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kebenaran global $\iff$ tidak ada sisi luar $e=(u,v)$ dengan $w(e) \lt \max_{f \in P_T(u,v)} w(f)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menguji cepat hasil jawaban soal MST pada graf 6 simpul (5 sisi pohon) yang punya 4 sisi luar, cukup lakukan 4 kali pemeriksaan jalur di pohon alih-alih mendaftar seluruh pohon perentang. Latihan: jika ada satu saja sisi luar yang lebih ringan daripada satu sisi di jalurnya, apakah pohon tersebut masih mungkin menjadi MST? (jawab: tidak mungkin; tukarkan kedua sisi itu untuk memperoleh pohon lebih ringan).</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini berfokus pada pembuktian dan verifikasi teoretis/manual.</p>
  <h4>Keterkaitan</h4><p>Merangkum keseluruhan teori dari Bab 1 hingga Bab 17 sebagai pegangan praktis pembaca.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek jumlah sisi $|V|-1$ dan bobot kecil secara visual tanpa memverifikasi kondisi siklus untuk seluruh sisi luar.</p>
  </details>

  <details>
  <summary><h3>E. Jembatan konseptual menuju Buku 27: Lintasan Terpendek dan Dijkstra</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan struktur algoritma Prim dengan algoritma Dijkstra sebagai pengantar langsung ke Buku 27.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan struktur algoritma Prim dengan algoritma Dijkstra sebagai pengantar langsung ke Buku 27.</p>
  <h4>Poin bahasan</h4><p>Struktur loop utama Prim dan Dijkstra tampak hampir kembar: keduanya menggunakan antrean prioritas minimum $Q$, <code>Extract-Min</code>, dan pembaruan tetangga; Satu-satunya perbedaan inti terletak pada definisi nilai pembaruan: Prim memakai bobot sisi tunggal $w(u,v)$, sedangkan Dijkstra memakai jarak akumulatif $d[u] + w(u,v)$; Perbedaan satu baris tersebut melahirkan perilaku yang sangat berbeda: Prim tahan bobot negatif dan bebas pilihan akar (untuk total bobot), sedangkan Dijkstra gagal pada bobot negatif dan bergantung penuh pada simpul sumber; Dengan menguasai MST dan sifat potongan–siklus di buku ini, pembaca siap melangkah ke Buku 27 (<em>Lintasan Terpendek: Dijkstra dan Jarak Graf</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan baris pembaruan: Prim (<code>if w(u,v) &lt; key[v]</code>) vs Dijkstra (<code>if d[u] + w(u,v) &lt; d[v]</code>) (Cormen dkk., 2022, Bab 21.2 & 22.3; Rosen, 2019, Bab 10.6 & 11.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Relasi tujuan: Prim meminimalkan $\sum_{e \in T} w(e)$; Dijkstra meminimalkan $d_T(s, v)$ untuk setiap $v \in V$ dari sumber $s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada segitiga $(s, a, b)$ dari Bab 2A ($sa=1, ab=1, sb=1{,}5$), Prim membandingkan $w(a,b)=1 \lt 1{,}5$ sehingga memilih $ab$ (MST total $2{,}0$), sementara Dijkstra membandingkan $d[a]+w(a,b) = 1+1 = 2 \gt 1{,}5$ sehingga tetap memilih $sb$ (SPT jarak $1{,}5$). Latihan: kapan MST dari akar $s$ dan SPT dari sumber $s$ kebetulan sama persis? (jawab: misalnya pada graf pohon atau saat setiap sisi pada jalur terpendek juga merupakan sisi paling ringan menuju tiap simpul).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh algoritma Dijkstra, relaksasi, dan matriks jarak tidak dibahas di sini melainkan menjadi isi utama Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali pembuka di Bab 2 langsung ke pintu masuk Buku 27 dalam seri <em>05. Pohon, Algoritma, dan Optimasi Graf</em>.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan aturan pembaruan <code>key[v] = w(u,v)</code> milik Prim dengan <code>d[v] = d[u] + w(u,v)</code> milik Dijkstra.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Bondy, J. A., &amp; Murty, U. S. R. (2008). <em>Graph Theory</em> (Graduate Texts in Mathematics 244). Springer. ISBN 978-1-84628-969-9. DOI: https://doi.org/10.1007/978-1-84628-970-5.</li>
  <li>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022). <em>Introduction to Algorithms</em> (4th ed.). MIT Press. ISBN 978-0-262-04630-5.</li>
  <li>Diestel, R. (2017). <em>Graph Theory</em> (5th ed., Graduate Texts in Mathematics 173). Springer. ISBN 978-3-662-53621-6. DOI: https://doi.org/10.1007/978-3-662-53622-3.</li>
  <li>Kruskal, J. B. (1956). On the Shortest Spanning Subtree of a Graph and the Traveling Salesman Problem. <em>Proceedings of the American Mathematical Society</em>, 7(1), 48–50. DOI: https://doi.org/10.1090/S0002-9939-1956-0078686-7.</li>
  <li>Prim, R. C. (1957). Shortest Connection Networks and Some Generalizations. <em>Bell System Technical Journal</em>, 36(6), 1389–1401. DOI: https://doi.org/10.1002/j.1538-7305.1957.tb01515.x.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em> (8th ed.). McGraw-Hill Education. ISBN 978-1-259-67651-2.</li>
  <li>West, D. B. (2001). <em>Introduction to Graph Theory</em> (2nd ed.). Prentice Hall. ISBN 978-0-13-014400-3.</li>
</ol>
