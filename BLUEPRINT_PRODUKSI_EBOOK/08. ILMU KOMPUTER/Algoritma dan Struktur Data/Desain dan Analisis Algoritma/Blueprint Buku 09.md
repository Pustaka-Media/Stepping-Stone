<h1>Greedy: Huffman hingga Activity Selection</h1>
<h2>Daftar Bab Buku 09</h2>
<p><strong>Batas Cakupan:</strong> Paradigma desain algoritma Greedy (sifat pilihan rakus, substruktur optimal, teknik pembuktian Greedy Stays Ahead dan Exchange Argument, Activity Selection, penjadwalan batas waktu dan kelambatan, Fractional Knapsack, Optimal Caching Belady, pengkodean Huffman dan batas entropi, kompresi LZW/Merge Pattern, Cut &amp; Cycle Property pada MST Kruskal/Prim/Borůvka, clustering, formula Horn, Set Cover harmonik, teori Matroid Rado-Edmonds, Greedy leksikografis, load balancing, serta desain hibrida dengan struktur data). TIDAK membahas bukti formal Teorema Master (Buku 06), Divide and Conquer umum (Buku 07), tabel rekurensi Dynamic Programming (Buku 08), Backtracking/Branch-and-Bound (Buku 10), atau implementasi algoritma graf lengkap dan Max-Flow di Buku 11.</p>
<details>
<summary><h2>Bab 1: Fondasi Paradigma Greedy: Sifat Pilihan Lokal dan Substruktur Optimal</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan filosofi algoritma Greedy yang mengambil keputusan terbaik lokal tanpa peninjauan ulang, syarat pembuktian kebenarannya, serta perbedaannya dengan Dynamic Programming dan Backtracking.</p>
<details>
<summary><h3>A. Anatomi Algoritma Greedy dan Siklus Keputusan Sekali Jalan</h3></summary>
<p><strong>Catatan:</strong> Menguraikan lima komponen Greedy: himpunan kandidat, fungsi seleksi, uji kelayakan, fungsi objektif, dan solusi akhir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan persoalan optimasi ke lima komponen kanonik Greedy dan memahami sifat keputusan permanennya.</p>
<h4>Poin bahasan</h4><ul><li>Greedy membangun solusi bertahap dengan memilih kandidat terbaik saat itu.</li><li>Keputusan yang diambil bersifat final, tanpa pembatalan atau backtracking.</li><li>Lima komponen baku: kandidat C, fungsi seleksi, kelayakan, objektif, dan uji selesai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Greedy adalah paradigma desain yang pada setiap iterasi memilih elemen x ∈ C dengan skor lokal paling menguntungkan menurut fungsi seleksi s(x), lalu memasukkannya ke himpunan solusi S jika S ∪ {x} tetap layak.</p>
<h4>Rumus &amp; prosedur</h4><p>Skema umum: S ← ∅; urutkan C menurut kriteria s(x); untuk setiap x ∈ C: jika Layak(S ∪ {x}) maka S ← S ∪ {x}; kembalikan S jika Solusi(S) terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Penukaran koin sistem kanonik C = {25, 10, 5, 1} untuk target T = 41: pilih koin terbesar ≤ sisa yang masih layak. Langkah 1: ambil 25 (sisa 16); langkah 2: ambil 10 (sisa 6); langkah 3: ambil 5 (sisa 1); langkah 4: ambil 1 (sisa 0). Solusi: {25, 10, 5, 1} berjumlah tepat 4 koin, sama dengan solusi optimal global. Latihan: Telusuri lima komponen Greedy untuk masalah penukaran koin T = 68.</p>
<h4>Batas Cakupan</h4><p>Fokus pada anatomi dan eksekusi Greedy; bukti formal Stays Ahead dan Exchange Argument dibahas di Bab 2 dan Bab 3.</p>
<h4>Keterkaitan</h4><p>Menyambung transisi penutup Buku 08 Bab 18.E menuju paradigma Greedy, sebelum menguji syarat formal kebenarannya di 1.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.2; Neapolitan, Foundations of Algorithms Ed. 5 (2015) Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menganggap pengurutan input lalu satu pemindaian pasti optimal tanpa membuktikan sifat pilihan rakus.</p>
</details>
<details>
<summary><h3>B. Greedy-Choice Property vs Optimal Substructure (CLRS §15.2)</h3></summary>
<p><strong>Catatan:</strong> Membedakan dua pilar teoretis yang menjamin pilihan lokal Greedy menuju optimum global.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara matematis Greedy-Choice Property dan Optimal Substructure.</p>
<h4>Poin bahasan</h4><ul><li>Greedy-Choice Property: pilihan lokal terbaik termasuk dalam setidaknya satu solusi optimal global.</li><li>Optimal Substructure: sisa masalah setelah pilihan rakus tetap berbentuk sama dengan masalah asal.</li><li>Berbeda dari DP (Buku 08) yang menghitung semua cabang submasalah dari bawah, Greedy memilih satu cabang aman dari atas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Suatu masalah memiliki Greedy-Choice Property jika ada solusi optimal global yang memuat pilihan lokal pertama x*, dan memiliki Optimal Substructure jika solusi optimal S untuk masalah P menghasilkan S \ {x*} yang optimal bagi submasalah P'.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembuktian top-down: (1) Tunjukkan x* termuat dalam suatu solusi optimal S_opt; (2) Gabungkan x* dengan solusi optimal submasalah sisa P' untuk membuktikan total nilai OPT(P) = nilai(x*) + OPT(P').</p>
<h4>Contoh &amp; latihan</h4><p>Pada Fractional Knapsack dengan barang [(w=10, v=60), (w=20, v=100), (w=30, v=120)] dan kapasitas W = 50: rasio nilai/berat adalah [6, 5, 4]. Greedy memilih penuh barang 1 (rasio 6, sisa W=40), penuh barang 2 (rasio 5, sisa W=20), dan 20/30 bagian barang 3 (nilai 80) → total 60 + 100 + 80 = 240. Submasalah sisa selalu optimal dengan rasio tertinggi berikutnya. Latihan: Buktikan mengapa nilai 240 tidak mungkin dilampaui jika 1 kg barang 1 ditukar dengan 1 kg barang 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kerangka bukti dua pilar; varian Knapsack dan bukti rasio dibahas di Bab 5.A.</p>
<h4>Keterkaitan</h4><p>Memperdalam fondasi 1.A memakai terminologi CLRS §15.2, lalu membandingkan langsung strukturnya terhadap DP dan Backtracking di 1.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.2; Kleinberg & Tardos, Algorithm Design (2005) §4.1.</p>
<h4>Kesalahan umum</h4><p>Membuktikan Optimal Substructure saja lalu menyimpulkan Greedy benar, padahal 0/1 Knapsack memiliki sifat itu tetapi gagal pada Greedy-Choice Property.</p>
</details>
<details>
<summary><h3>C. Struktur Keputusan Greedy vs Dynamic Programming (Buku 08) dan Backtracking (Buku 10)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan arsitektur pilihan tunggal Greedy, tabel tumpang tindih DP, dan penjelajahan pohon Backtracking.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan masalah yang cukup diselesaikan dengan Greedy dari yang memerlukan tabel DP atau pencarian bercabang.</p>
<h4>Poin bahasan</h4><ul><li>Greedy mengambil satu keputusan per langkah tanpa menunggu hasil submasalah, umumnya berkompleksitas O(n log n) atau O(n).</li><li>Dynamic Programming (Buku 08) memilih argmax/argmin setelah menghitung nilai semua submasalah anak.</li><li>Backtracking (Buku 10) menjelajahi pohon keputusan lengkap dan memangkas cabang tanpa jaminan pilihan lokal atau substruktur polinomial.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Spektrum paradigma optimasi menempatkan Greedy sebagai reduksi pohon keputusan berderajat percabangan 1, DP sebagai evaluasi DAG terkompresi, dan Backtracking sebagai penelusuran DFS pohon pencarian penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Perbandingan aturan: Greedy mengevaluasi f(pilih(P)) dalam 1 cabang; DP mengevaluasi opt_{c ∈ C} (biaya(c) + OPT(sub(P, c))) atas seluruh cabang; Backtracking menguji seluruh lintasan hingga daun.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 0/1 Knapsack diskret dengan barang [(w=10, v=60), (w=20, v=100), (w=30, v=120)] dan W = 50: aturan rasio Greedy (6, 5, 4) mengambil barang 1 (10 kg) dan barang 2 (20 kg) sehingga total berat 30 kg, sisa 20 kg tidak muat barang 3, total nilai hanya 160. Sebaliknya, DP Buku 08 memilih barang 2 + barang 3 (berat 50 kg) dengan nilai optimal 220! Latihan: Mengapa peninjauan balik pada DP tidak dapat dihindari pada 0/1 Knapsack?</p>
<h4>Batas Cakupan</h4><p>Fokus pada komparasi struktural; DP dibahas lengkap di Buku 08 dan pemangkasan Backtracking di Buku 10.</p>
<h4>Keterkaitan</h4><p>Menyambung perbandingan 1.B ke garis batas antar-buku (08 dan 10), sebelum mengkaji kasus kegagalan lokal di 1.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3 &amp; §15.2; Erickson, Algorithms (2019) Bab 4.</p>
<h4>Kesalahan umum</h4><p>Menggunakan Greedy pada 0/1 Knapsack hanya karena berhasil pada Fractional Knapsack.</p>
</details>
<details>
<summary><h3>D. Anomali Pilihan Lokal: Kapan Solusi Greedy Menjebak di Optimum Lokal</h3></summary>
<p><strong>Catatan:</strong> Mengenali jebakan klasik yang menggagalkan Greedy: horizon pendek, pecahan tak-kanonik, dan keterkaitan langkah masa depan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuat counterexample 3–5 elemen untuk menggugurkan hipotesis Greedy yang salah.</p>
<h4>Poin bahasan</h4><ul><li>Counterexample minimal cukup memuat 2–4 elemen untuk menunjukkan aturan seleksi lokal tidak aman.</li><li>Tiga jebakan utama: kapasitas tersisa terbuang (0/1 Knapsack), denominasi non-kanonik (Coin Change), dan bobot interval tak seragam.</li><li>Pada TSP Nearest Neighbor, sisi awal terpendek dapat memaksa sisi pengembalian sangat mahal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jebakan optimum lokal terjadi ketika keputusan Greedy x_1 memaksimalkan perolehan jangka pendek namun menutup ruang solusi layak S \ {x_1} sehingga total nilai jauh di bawah OPT.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji penolakan hipotesis: temukan instans I kecil sehingga Skor(Greedy(I)) &lt; Skor(Solusi_Sah(I)) (untuk maksimasi) atau Skor(Greedy(I)) &gt; Skor(Solusi_Sah(I)) (untuk minimasi).</p>
<h4>Contoh &amp; latihan</h4><p>Sistem koin non-kanonik C = {1, 3, 4} dengan target T = 6: aturan Greedy (koin terbesar) memilih 4 (sisa 2), lalu 1, lalu 1 → 3 koin (4+1+1). Solusi optimal sebenarnya adalah 3+3 → 2 koin. Contoh lain pada Weighted Interval Scheduling: jika J1=(0, 3, w=2), J2=(2, 5, w=10), J3=(4, 7, w=2), aturan Greedy earliest-finish-time mengambil J1+J3 = 4, kalah dari J2 bernilai 10! Latihan: Buat counterexample 3 simpul untuk aturan Greedy 'pilih simpul berderajat terkecil' pada Vertex Cover.</p>
<h4>Batas Cakupan</h4><p>Fokus pada counterexample untuk menyaring aturan Greedy; koreksi via DP dibahas di Buku 08 dan katalog kegagalan Greedy di Bab 17.A.</p>
<h4>Keterkaitan</h4><p>Melengkapi batas keputusan 1.C dengan alat uji cepat berbasis counterexample, sebelum masuk ke kerangka analisis kompleksitas di 1.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Kleinberg &amp; Tardos, Algorithm Design (2005) §4.1.</p>
<h4>Kesalahan umum</h4><p>Menguji Greedy hanya pada 2–3 contoh acak yang berhasil lalu menganggapnya benar untuk semua input.</p>
</details>
<details>
<summary><h3>E. Kerangka Analisis Kompleksitas O(n log n) Berbasis Pengurutan dan Heap</h3></summary>
<p><strong>Catatan:</strong> Mengukur biaya waktu dan ruang Greedy, yang umumnya didominasi pengurutan awal atau pemeliharaan antrean prioritas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan kompleksitas waktu ketat dan mengenali kapan O(n log n) dapat diturunkan menjadi O(n).</p>
<h4>Poin bahasan</h4><ul><li>Pola Static Sorting: urutkan n kandidat dalam O(n log n), lalu sapu linear O(n), sehingga total O(n log n).</li><li>Pola Dynamic Priority Queue: n operasi insert dan extract-min/max pada Binary Heap berbiaya total O(n log n).</li><li>Kompleksitas dapat menjadi O(n) jika input terurut, domain kunci kecil (Counting/Bucket Sort), atau hanya perlu mencari ekstremum.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kompleksitas algoritma Greedy T(n) = T_pre(n) + ∑_{i=1}^n T_select(i), di mana T_pre(n) adalah biaya penyusunan struktur awal (biasanya pengurutan) dan T_select adalah biaya pemilihan kandidat terbaik berikutnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pengurutan pembanding umum: T(n) = Θ(n log n) + Θ(n) = Θ(n log n). Jika struktur memakai heap berukuran k (seperti k ruangan atau cache k): T(n) = O(n log k).</p>
<h4>Contoh &amp; latihan</h4><p>Menjadwalkan n = 10^5 aktivitas: pengurutan waktu selesai butuh ~1,7·10^6 perbandingan (O(n log n)), sedangkan pemindaian seleksi hanya 10^5 langkah (O(n)). Bila rentang waktu aktivitas adalah bilangan bulat kecil [0, 10^5], Counting Sort menurunkan total waktu menjadi O(n + T) ≈ 2·10^5 operasi! Latihan: Hitung kompleksitas algoritma Greedy yang memakai balanced BST berukuran k untuk n = 10^6 item dengan k = 100.</p>
<h4>Batas Cakupan</h4><p>Fokus pada analisis biaya langkah Greedy; batas bawah pengurutan perbandingan Ω(n log n) dibahas di Buku 06/07.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dengan kerangka biaya komputasi yang akan langsung diterapkan pada teknik pembuktian pertama di Bab 2. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Sedgewick &amp; Wayne, Algorithms Ed. 4 (2011) §2.4.</p>
<h4>Kesalahan umum</h4><p>Menyebut kompleksitas Greedy selalu O(n) dan melupakan biaya pengurutan awal O(n log n).</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Teknik Pembuktian 1 — Metode Greedy Stays Ahead</h2></summary>
<p><strong>Catatan:</strong> Menguasai teknik pembuktian induksi matematika 'Greedy Stays Ahead' (Kleinberg & Tardos §4.1) pada masalah penjadwalan interval, partisi kelas, dan penutupan titik.</p>
<details>
<summary><h3>A. Prinsip Induksi Greedy Stays Ahead (Kleinberg & Tardos §4.1)</h3></summary>
<p><strong>Catatan:</strong> Merumuskan invarian kemajuan parsial: pada setiap langkah r, solusi Greedy menyamai atau mendahului solusi optimal sembarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun bukti Stays Ahead dalam tiga bagian: basis, langkah induksi, dan kontradiksi panjang.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan barisan keputusan Greedy G = (i_1, ..., i_k) dengan solusi optimal sembarang O = (j_1, ..., j_m).</li><li>Tentukan metrik kemajuan M(r), misalnya waktu selesai paling awal, lalu buktikan M(i_r) ≤ M(j_r) untuk setiap r ≤ k.</li><li>Penutup: jika m &gt; k, posisi G yang lebih unggul pada langkah k membuat j_{k+1} tersedia bagi Greedy, sehingga muncul kontradiksi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Metode Greedy Stays Ahead membuktikan optimalitas solusi Greedy G terhadap solusi optimal O dengan menunjukkan melalui induksi bahwa untuk setiap indeks r ≥ 1, komponen ke-r milik G berada pada posisi yang setidaknya sama baiknya dengan komponen ke-r milik O.</p>
<h4>Rumus &amp; prosedur</h4><p>Basis r = 1: buktikan M(i_1) ≤ M(j_1) langsung dari definisi aturan pilihan pertama. Langkah induksi r-1 → r: asumsikan M(i_{r-1}) ≤ M(j_{r-1}); karena j_r kompatibel setelah j_{r-1}, ia juga kompatibel setelah i_{r-1}, sehingga pilihan rakus i_r memenuhi M(i_r) ≤ M(j_r).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan dua pelari membangun jadwal dari titik 0: Greedy memilih tugas selesai pada t = 3 lalu t = 7 (M_G = [3, 7]), sementara solusi O memilih t = 4 lalu t = 8 (M_O = [4, 8]). Karena pada langkah 2 Greedy selesai pada 7 ≤ 8, semua tugas mulai ≥ 8 yang bisa diambil O setelah langkah 2 pasti juga bisa diambil Greedy! Jika O bisa menambah tugas ke-3 [8, 10], Greedy pasti juga bisa mengambilnya sehingga Greedy tidak mungkin berhenti di k = 2. Latihan: Mengapa metrik M harus bersifat monoton terhadap kelayakan langkah berikutnya?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pola bukti Stays Ahead; Exchange Argument dibahas di Bab 3.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 2 dengan memformalkan teknik pembuktian pertama, yang langsung diterapkan pada Activity Selection pada 2.B. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.1; Erickson, Algorithms (2019) §4.2.</p>
<h4>Kesalahan umum</h4><p>Membuktikan basis r = 1 lalu menganggap r &gt; 1 otomatis berlaku tanpa menunjukkan j_r tetap layak setelah i_{r-1}.</p>
</details>
<details>
<summary><h3>B. Activity Selection / Unweighted Interval Scheduling (CLRS §15.1)</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan pemilihan maksimum interval tak-tumpang-tindih dengan Earliest Finish Time (waktu selesai paling awal).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan Activity Selection dalam O(n log n) dan menolak aturan salah: durasi terpendek, mulai paling awal, atau konflik tersedikit.</p>
<h4>Poin bahasan</h4><ul><li>Urutkan n aktivitas menurut waktu selesai f_1 ≤ f_2 ≤ ... ≤ f_n.</li><li>Pilih aktivitas pertama, lalu aktivitas berikutnya dengan waktu mulai s_j ≥ f_terakhir.</li><li>Heuristik mulai paling awal, durasi terpendek, dan tumpang tindih tersedikit tidak selalu optimal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan n interval tertutup-terbuka [s_i, f_i), Activity Selection mencari subhimpunan S ⊆ {1..n} berpasangan saling lepas (f_a ≤ s_b atau f_b ≤ s_a) dengan kardinalitas |S| maksimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah diurutkan f_1 ≤ ... ≤ f_n: S ← {1}; last_f ← f_1; untuk j = 2..n: jika s_j ≥ last_f maka S ← S ∪ {j}, last_f ← f_j. Kompleksitas O(n log n) untuk sorting dan O(n) seleksi.</p>
<h4>Contoh &amp; latihan</h4><p>Delapan aktivitas: A=(1,4), B=(3,5), C=(0,6), D=(5,7), E=(3,9), F=(5,9), G=(6,10), H=(8,11). Urutkan menurut f_i (sudah terurut): pilih A(1,4) (last_f=4). B(3<4) tolak; C(0<4) tolak; D(5≥4) pilih (last_f=7); E(3<7), F(5<7), G(6<7) tolak; H(8≥7) pilih (last_f=11). Hasil: {A, D, H} berjumlah 3 aktivitas. Uji aturan salah 'durasi terpendek' pada [(1,5), (4,6), (5,9)]: durasi terpendek (4,6) hanya memberi 1 aktivitas, kalah dari {(1,5), (5,9)} berjumlah 2! Latihan: Hitung hasil pada [(0,3), (1,2), (2,4), (3,5)].</p>
<h4>Batas Cakupan</h4><p>Fokus pada aktivitas berbobot seragam (= 1); bobot berbeda memerlukan DP Weighted Interval Scheduling (Buku 08 Bab 4.A).</p>
<h4>Keterkaitan</h4><p>Menerapkan prinsip 2.A pada persoalan paling klasik dari CLRS §15.1, lalu membuktikan kebenarannya secara induktif di 2.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.1; Kleinberg &amp; Tardos, Algorithm Design (2005) §4.1.</p>
<h4>Kesalahan umum</h4><p>Mengurutkan menurut waktu mulai s_i gagal, misalnya aktivitas [0, 100] menutupi banyak aktivitas pendek [1, 2], [2, 3], dan seterusnya.</p>
</details>
<details>
<summary><h3>C. Bukti Induksi f(i_r) ≤ f(j_r) dan Kontradiksi Kardinalitas</h3></summary>
<p><strong>Catatan:</strong> Membedah bukti formal Activity Selection dan mekanisme aljabar ketidaksamaan waktu selesai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis bukti lengkap optimalitas Earliest Finish Time tanpa celah logika.</p>
<h4>Poin bahasan</h4><ul><li>Basis r = 1: karena i_1 memiliki f terendah, f(i_1) ≤ f(j_1).</li><li>Induksi: jika f(i_{r-1}) ≤ f(j_{r-1}) dan j_r kompatibel dengan j_{r-1}, maka s(j_r) ≥ f(j_{r-1}) ≥ f(i_{r-1}).</li><li>Kontradiksi: jika m &gt; k, s(j_{k+1}) ≥ f(j_k) ≥ f(i_k), sehingga j_{k+1} tersedia dan Greedy tidak mungkin berhenti di k.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bukti formal Stays Ahead pada Activity Selection menetapkan bahwa barisan i_1, ..., i_k dari Greedy memenuhi f(i_r) ≤ f(j_r) untuk seluruh 1 ≤ r ≤ k terhadap sembarang solusi optimal j_1, ..., j_m, dan berakhir dengan k = m.</p>
<h4>Rumus &amp; prosedur</h4><p>Rantai ketidaksamaan induksi: f(i_{r-1}) ≤ f(j_{r-1}) ≤ s(j_r) ⇒ j_r ∈ Kandidat_Layak(i_{r-1}) ⇒ f(i_r) = min_{x ∈ Layak(i_{r-1})} f(x) ≤ f(j_r).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan Greedy menghasilkan i_1=(2,5), i_2=(6,9) (f_G = [5, 9]), sedangkan suatu solusi O memilih j_1=(1,6), j_2=(7,10) (f_O = [6, 10]). Basis: f(i_1)=5 ≤ f(j_1)=6. Pada r=2: karena s(j_2)=7 ≥ f(j_1)=6 ≥ f(i_1)=5, maka j_2=(7,10) termasuk kandidat yang dipertimbangkan Greedy saat memilih i_2! Karena Greedy memilih finish minimum dari kandidat layak, pasti f(i_2)=9 ≤ f(j_2)=10. Andaikan O punya j_3=(10,12), maka s(j_3)=10 ≥ 9=f(i_2), sehingga Greedy juga bisa mengambil j_3. Latihan: Adaptasikan bukti ini jika interval bersifat tertutup [s_i, f_i] (tidak boleh bersinggungan di titik ujung).</p>
<h4>Batas Cakupan</h4><p>Fokus pada bukti induktif Activity Selection; penjadwalan multi-sumber daya dibahas di 2.D.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan algoritma 2.B dengan bukti matematis penuh, lalu beralih ke masalah penjadwalan semua interval ke ruang minimum di 2.D. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.1.</p>
<h4>Kesalahan umum</h4><p>Mengklaim sisa interval solusi O tetap identik setelah i_1 tanpa membuktikan s(j_r) ≥ f(i_{r-1}).</p>
</details>
<details>
<summary><h3>D. Interval Partitioning (Minimum Classrooms) dan Kedalaman Interval</h3></summary>
<p><strong>Catatan:</strong> Menjadwalkan seluruh n kuliah dengan jumlah ruang kelas minimum, bukan membuang kuliah seperti pada Activity Selection.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan Interval Scheduling dari Interval Partitioning dan membuktikan jumlah kelas minimum sama dengan kedalaman maksimum interval.</p>
<h4>Poin bahasan</h4><ul><li>Interval Partitioning menempatkan semua n interval ke ruang kelas sesedikit mungkin tanpa konflik dalam ruang yang sama.</li><li>Aturannya Earliest Start Time, yakni urut s_1 ≤ s_2 ≤ ... ≤ s_n, bukan Earliest Finish Time.</li><li>Jika d interval saling tumpang tindih pada waktu t (kedalaman d), dibutuhkan minimal d ruang kelas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kedalaman (depth) dari himpunan interval I adalah jumlah maksimum interval yang saling beririsan pada satu titik waktu t ∈ ℝ; Interval Partitioning mempartisi I ke jumlah minimum d* subhimpunan saling lepas.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan interval menurut waktu mulai s_i. Gunakan Min-Heap berisi waktu selesai terakhir tiap kelas. Untuk tiap interval [s_i, f_i): jika s_i ≥ heap.min(), perbarui waktu selesai kelas tersebut menjadi f_i; selain itu buka kelas baru dengan f_i. Jumlah kelas = ukuran akhir heap = depth(I) dalam O(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Empat kuliah: K1=(9:00, 10:30), K2=(9:00, 12:30), K3=(9:30, 11:00), K4=(11:00, 12:00). Urut start: K1 masuk Ruang 1 (heap=[10:30]). K2 (mulai 9:00 &lt; 10:30) masuk Ruang 2 (heap=[10:30, 12:30]). K3 (mulai 9:30 &lt; 10:30) masuk Ruang 3 (heap=[10:30, 11:00, 12:30]). K4 (mulai 11:00 ≥ 10:30) pakai Ruang 1 (heap=[11:00, 12:00, 12:30]). Total = 3 ruang, tepat sama dengan kedalaman pada pukul 9:30 (K1, K2, K3 aktif bersamaan). Latihan: Tunjukkan bahwa mengurutkan menurut finish time justru gagal pada masalah partisi kelas.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penjadwalan ruang kelas statis; variasi kapasitas atau biaya ruang tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Membalik aturan pengurutan dari 2.B–C saat seluruh tugas wajib dijadwalkan, sebelum beralih ke masalah penutupan titik di 2.E. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.1; Erickson, Algorithms (2019) §4.2.</p>
<h4>Kesalahan umum</h4><p>Memakai Earliest Finish Time pada Interval Partitioning dapat membuka ruang baru tanpa perlu karena interval pendek di akhir diproses lebih dahulu.</p>
</details>
<details>
<summary><h3>E. Minimum Point Cover of Intervals (Stabbing Set)</h3></summary>
<p><strong>Catatan:</strong> Menentukan himpunan titik minimum yang memotong seluruh interval pada garis bilangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan dualitas Activity Selection untuk mencari himpunan titik penusuk minimum dalam O(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Setiap interval tertutup [s_i, f_i] harus memuat sedikitnya satu titik p ∈ P.</li><li>Urutkan menurut ujung kanan f_1 ≤ f_2 ≤ ... ≤ f_n dan letakkan titik di f_i jika interval ke-i belum tertusuk titik terakhir.</li><li>Dualitas: Minimum Point Cover berukuran tepat sama dengan jumlah maksimum interval saling lepas (Activity Selection).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk himpunan interval tertutup I = {[s_i, f_i]}, Stabbing Set P ⊂ ℝ adalah himpunan titik sehingga ∀i, ∃p ∈ P dengan s_i ≤ p ≤ f_i, dengan tujuan meminimalkan |P|.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan menurut ujung kanan f_i menaik. Inisialisasi P ← ∅, last_p ← -∞. Untuk setiap [s_i, f_i]: jika s_i &gt; last_p, tambahkan last_p ← f_i ke P. Kompleksitas O(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Empat interval: [1, 4], [2, 5], [6, 8], [7, 9] (sudah terurut ujung kanan). Mulai last_p = -∞. [1, 4]: 1 &gt; -∞ → taruh titik di 4 (last_p=4). [2, 5]: 2 ≤ 4 (sudah tertusuk oleh 4, lewati). [6, 8]: 6 &gt; 4 → taruh titik di 8 (last_p=8). [7, 9]: 7 ≤ 8 (sudah tertusuk oleh 8, lewati). Himpunan titik minimum P = {4, 8} berukuran 2. Latihan: Verifikasi dualitas pada himpunan interval {[1,3], [2,4], [3,6], [5,7]}.</p>
<h4>Batas Cakupan</h4><p>Fokus pada interval 1D; penutupan titik oleh persegi atau cakram 2D (Geometric Set Cover) termasuk NP-hard.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dengan memperlihatkan dualitas Activity Selection 2.B dalam bentuk penusukan titik, sebelum masuk ke teknik Exchange Argument pada Bab 3. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.1.</p>
<h4>Kesalahan umum</h4><p>Mengurutkan menurut s_i lalu memilih titik di s_i atau f_i tanpa urutan ujung kanan gagal saat interval pendek berada di dalam interval panjang.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Teknik Pembuktian 2 — Metode Exchange Argument (Pertukaran Keputusan)</h2></summary>
<p><strong>Catatan:</strong> Menguasai metode pembuktian Exchange Argument (Kleinberg & Tardos §4.2) untuk optimasi urutan penjadwalan: Minimizing Lateness, Smith's Rule, Tape Storage, dan Johnson's Rule.</p>
<details>
<summary><h3>A. Konsep Exchange Argument dan Eliminasi Inversi Berdampingan</h3></summary>
<p><strong>Catatan:</strong> Membuktikan optimalitas urutan dengan menukar pasangan elemen berinversi dalam solusi optimal sembarang tanpa memperburuk fungsi objektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memformalkan inversi jadwal dan membuktikan setiap solusi tanpa waktu menganggur dapat diubah menjadi jadwal Greedy.</p>
<h4>Poin bahasan</h4><ul><li>Inversi terjadi saat pasangan (i, j) dalam O berurutan terbalik dari aturan Greedy, misalnya d_i &gt; d_j tetapi i dikerjakan sebelum j.</li><li>Setiap jadwal O dengan inversi memiliki setidaknya satu inversi bersebelahan (adjacent inversion).</li><li>Menukar dua elemen bersebelahan hanya memengaruhi keduanya dan mengurangi inversi tepat 1 hingga O menjadi jadwal Greedy.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Exchange Argument adalah skema bukti di mana sembarang solusi optimal O yang berbeda dari solusi Greedy G ditransformasikan secara bertahap (lewat pertukaran berulang) menjadi G dengan jaminan Biaya(O_{k+1}) ≤ Biaya(O_k).</p>
<h4>Rumus &amp; prosedur</h4><p>Misal Inv(O) = |{(i, j) : i mendahului j di O tetapi key(i) &gt; key(j)}|. Jika Inv(O) &gt; 0, ada indeks r sehingga key(O[r]) &gt; key(O[r+1]). Tukar O[r] ↔ O[r+1], maka Inv(O') = Inv(O) - 1 dan nilai objektif tidak memburuk. Ulangi ≤ n(n-1)/2 kali hingga Inv = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada jadwal 3 tugas dengan aturan urut d_1 ≤ d_2 ≤ d_3, misalkan O = (T3, T1, T2) memiliki 2 inversi: (T3, T1) dan (T3, T2). Karena (T3, T1) bersebelahan, tukar keduanya menjadi O' = (T1, T3, T2) (inversi berkurang menjadi 1, yaitu (T3, T2)). Tukar lagi (T3, T2) menjadi G = (T1, T2, T3) dengan 0 inversi. Jika tiap pertukaran tidak menaikkan biaya, maka Biaya(G) ≤ Biaya(O). Latihan: Mengapa penting membuktikan keberadaan pasangan inversi yang bersebelahan?</p>
<h4>Batas Cakupan</h4><p>Fokus pada eliminasi inversi urutan; penerapan pada Lateness dan rata-rata waktu selesai dibahas di 3.B–D.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 dengan memperkenalkan teknik pembuktian kedua setelah Stays Ahead Bab 2, siap dipakai untuk Minimizing Lateness di 3.B. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.2; Erickson, Algorithms (2019) §4.1.</p>
<h4>Kesalahan umum</h4><p>Menukar elemen yang tidak bersebelahan tanpa memeriksa dampaknya pada semua elemen di antaranya.</p>
</details>
<details>
<summary><h3>B. Minimizing Maximum Lateness (Earliest Deadline First)</h3></summary>
<p><strong>Catatan:</strong> Menjadwalkan tugas berdurasi t_i dan tenggat d_i pada satu mesin agar keterlambatan maksimum L_max minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan Earliest Deadline First (EDF) dan membuktikannya melalui pertukaran inversi tenggat.</p>
<h4>Poin bahasan</h4><ul><li>Tugas i membutuhkan t_i, bertenggat d_i, dan jika selesai pada f_i memiliki keterlambatan l_i = max(0, f_i - d_i).</li><li>Urutkan menurut tenggat menaik d_1 ≤ d_2 ≤ ... ≤ d_n, tanpa mempertimbangkan t_i dan tanpa waktu menganggur.</li><li>Menukar pasangan bersebelahan (i, j) dengan d_i &gt; d_j membuat waktu selesai baru j tidak lebih lambat dari waktu lama i, sehingga max(l'_i, l'_j) ≤ max(l_i, l_j).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah Minimizing Maximum Lateness menjadwalkan n tugas berurutan pada satu prosesor mulai t = 0 tanpa jeda dan tanpa preempsi untuk meminimalkan L_max = max_{1≤i≤n} max(0, f_i - d_i).</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan menurut d_i menaik. Mulai t = 0: untuk tiap tugas i, start_i = t, f_i = t + t_i, l_i = max(0, f_i - d_i), t ← f_i. Kompleksitas O(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Empat tugas: J1=(t=3, d=6), J2=(t=2, d=8), J3=(t=1, d=9), J4=(t=4, d=9). Sudah terurut menurut d_i: J1 berjalan [0..3] (l_1=0), J2 berjalan [3..5] (l_2=0), J3 berjalan [5..6] (l_3=0), J4 berjalan [6..10] (l_4 = 10-9 = 1). Lateness maksimum L_max = 1! Jika mencoba aturan 'durasi terpendek' (J3, J2, J1, J4), hasilnya J4 tetap selesai di 10 (l=1), tetapi pada [(t=1, d=100), (t=10, d=10)], durasi terpendek memberi L_max = 11-10 = 1, sedangkan EDF memberi L_max = 0! Latihan: Buktikan dengan Exchange Argument mengapa d_i = d_j aman ditempatkan dalam urutan apa pun.</p>
<h4>Batas Cakupan</h4><p>Fokus pada satu mesin tanpa waktu rilis (release time = 0); kasus release time berbeda (1 | r_j | L_max) bersifat NP-hard.</p>
<h4>Keterkaitan</h4><p>Menerapkan teknik pertukaran 3.A secara langsung sesuai K&amp;T §4.2, lalu beralih dari fungsi max ke fungsi penjumlahan berbobot di 3.C. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.2; Pinedo, Scheduling: Theory, Algorithms, and Systems Ed. 6 (2022) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Mengurutkan menurut slack time (d_i - t_i) terkecil atau durasi t_i terkecil; keduanya gagal pada instans dua tugas sederhana.</p>
</details>
<details>
<summary><h3>C. Minimizing Weighted Sum of Completion Times (Smith's Rule)</h3></summary>
<p><strong>Catatan:</strong> Meminimalkan jumlah tertimbang waktu selesai ∑ w_i·C_i dengan mengurutkan tugas menurut rasio w_i / t_i menurun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan aturan rasio w_i / t_i dari pertidaksamaan pertukaran dua tugas bersebelahan.</p>
<h4>Poin bahasan</h4><ul><li>Jika tugas i (w_i, t_i) dan j (w_j, t_j) bertukar posisi, perubahan biaya total ialah Δ = w_j·t_i - w_i·t_j.</li><li>Agar urutan i lalu j tidak lebih buruk daripada j lalu i, berlaku w_i·t_j ≥ w_j·t_i atau w_i / t_i ≥ w_j / t_j.</li><li>Untuk bobot seragam (w_i = 1), aturan ini menjadi Shortest Processing Time (SPT).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Smith's Rule menjadwalkan n tugas dengan bobot prioritas w_i &gt; 0 dan durasi t_i &gt; 0 pada satu mesin untuk meminimalkan ∑_{i=1}^n w_i·C_i, di mana C_i adalah waktu selesai tugas i.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan tugas menurut rasio w_i / t_i menurun (atau pakai perkalian silang w_i·t_j &gt; w_j·t_i untuk menghindari presisi float). Total waktu O(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Tiga tugas: J1=(t=3, w=10), J2=(t=2, w=8), J3=(t=1, w=2). Hitung rasio w/t: J1 = 10/3 ≈ 3,33; J2 = 8/2 = 4,00; J3 = 2/1 = 2,00. Urutan optimal adalah J2, J1, J3: C_2=2, C_1=2+3=5, C_3=5+1=6. Total biaya tertimbang = 8(2) + 10(5) + 2(6) = 16 + 50 + 12 = 78. Bandingkan jika memakai bobot terbesar dulu (J1, J2, J3): 10(3) + 8(5) + 2(6) = 82 &gt; 78! Latihan: Hitung biaya untuk urutan durasi terpendek (J3, J2, J1) dan pastikan nilainya lebih besar dari 78.</p>
<h4>Batas Cakupan</h4><p>Fokus pada satu mesin tanpa dependensi pohon; kendala precedences pohon dibahas dalam literatur lanjutan.</p>
<h4>Keterkaitan</h4><p>Memperluas fungsi objektif 3.B ke jumlah tertimbang ala Smith (1956), yang kemudian diaplikasikan pada penyimpanan pita magnetik di 3.D. Sumber: Erickson, Algorithms (2019) §4.1; Smith (1956), Naval Research Logistics Quarterly 3(1-2).</p>
<h4>Kesalahan umum</h4><p>Mengurutkan hanya menurut w_i menurun atau t_i menaik tanpa menggunakan rasio w_i / t_i.</p>
</details>
<details>
<summary><h3>D. Optimal File Storage on Magnetic Tape (Erickson §4.1)</h3></summary>
<p><strong>Catatan:</strong> Menata n berkas panjang L_i dan frekuensi akses f_i pada pita sekuensial untuk meminimalkan ekspektasi waktu baca rata-rata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan akses pita magnetik dengan Smith's Rule dan menghitung waktu akses kumulatif.</p>
<h4>Poin bahasan</h4><ul><li>Membaca berkas pada posisi k mengharuskan kepala baca melewati berkas 1..k, dengan biaya ∑_{j=1}^k L_j.</li><li>Untuk frekuensi akses seragam, masalah setara dengan mengurutkan L_i menaik (Shortest File First).</li><li>Untuk frekuensi berbeda f_i, biaya rata-rata minimum diperoleh dengan mengurutkan f_i / L_i menurun (Smith's Rule).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Optimal Tape Storage menempatkan n berkas berpanjang L_i dan probabilitas/frekuensi akses f_i pada urutan π untuk meminimalkan ∑_{k=1}^n f_{π(k)} · ∑_{j=1}^k L_{π(j)}.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan berkas sehingga f_{π(1)}/L_{π(1)} ≥ f_{π(2)}/L_{π(2)} ≥ ... ≥ f_{π(n)}/L_{π(n)}. Jika semua f_i = 1, cukup urutkan L_i menaik dalam O(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Tiga berkas dengan panjang L = [5, 10, 3] dan frekuensi akses seragam f = [1, 1, 1]. Urutkan L menaik → [3, 5, 10]. Waktu baca kumulatif: berkas pertama = 3, kedua = 3+5 = 8, ketiga = 3+5+10 = 18 → total = 3 + 8 + 18 = 29 (rata-rata 29/3 ≈ 9,67). Sebaliknya, urutan menurun [10, 5, 3] memberi 10 + 15 + 18 = 43. Latihan: Tentukan urutan optimal jika L = [5, 10, 3] disertai frekuensi akses f = [10, 30, 3].</p>
<h4>Batas Cakupan</h4><p>Fokus pada pita sekuensial 1D; beberapa pita paralel (multi-tape) dengan frekuensi tak-seragam menggunakan partisi beban Bab 16.</p>
<h4>Keterkaitan</h4><p>Menyajikan aplikasi klasik Erickson §4.1 dari Smith's Rule 3.C, sebelum mempelajari penjadwalan dua mesin berurutan di 3.E. Sumber: Erickson, Algorithms (2019) §4.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.2.</p>
<h4>Kesalahan umum</h4><p>Tidak memasukkan panjang berkas L_{π(k)} sendiri dalam biaya pembacaan ke-k.</p>
</details>
<details>
<summary><h3>E. Penjadwalan Dua Mesin Flow Shop (Johnson's Rule)</h3></summary>
<p><strong>Catatan:</strong> Meminimalkan total waktu selesai (makespan) pekerjaan yang berurutan melalui Mesin A lalu Mesin B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan Johnson's Rule dua-ujung dalam O(n log n) dan memverifikasi makespan pada diagram Gantt.</p>
<h4>Poin bahasan</h4><ul><li>Setiap pekerjaan i berdurasi A_i di Mesin 1 dan B_i di Mesin 2, dengan urutan sama pada kedua mesin (permutation schedule).</li><li>Letakkan pekerjaan dengan A_i kecil di awal untuk mempercepat suplai ke Mesin B, dan yang B_i kecil di akhir.</li><li>Johnson: ambil min(A_i, B_i) terkecil; jika dari Mesin A, letakkan paling kiri, jika dari Mesin B, paling kanan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Johnson's Rule menyelesaikan masalah Two-Machine Flow Shop (F2 || C_max) dengan menaruh pekerjaan berdasarkan min(A_i, B_i) ke dua ujung daftar untuk meminimalkan makespan C_max.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pasangan i dan j bersebelahan, i mendahului j jika min(A_i, B_j) ≤ min(A_j, B_i). Urutkan seluruh tugas menurut min(A_i, B_i) menaik: jika A_i ≤ B_i isi dari kiri ke kanan, selain itu isi dari kanan ke kiri.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga pekerjaan: J1=(A=3, B=6), J2=(A=5, B=2), J3=(A=4, B=7). Terkecil ialah B2=2 (dari Mesin B) → taruh J2 di paling kanan [_, _, J2]. Berikutnya terkecil ialah A1=3 (dari Mesin A) → taruh J1 di paling kiri [J1, _, J2]. Sisa J3 di tengah → urutan [J1, J3, J2]. Simulasi: Mesin A: J1[0..3], J3[3..7], J2[7..12]; Mesin B: J1[3..9], J3[9..16], J2[16..18]. Makespan minimum = 18! Latihan: Cek makespan untuk urutan [J3, J1, J2] dan [J2, J1, J3].</p>
<h4>Batas Cakupan</h4><p>Fokus pada dua mesin (F2 || C_max), yang polinomial; Flow Shop tiga mesin atau lebih (F3 || C_max) bersifat NP-hard.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dengan Exchange Argument multi-mesin ala Johnson (1954), sebelum masuk ke penggunaan heap Greedy pada Bab 4. Sumber: Johnson (1954), Naval Research Logistics Quarterly 1(1); Pinedo, Scheduling: Theory, Algorithms, and Systems Ed. 6 (2022) Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menganggap masalah 3 mesin dapat diselesaikan langsung dengan Johnson's Rule tanpa syarat dominasi khusus.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Penjadwalan Lanjut dan Antrean Prioritas Greedy</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan penyortiran Greedy dengan antrean prioritas (Min-Heap/Max-Heap) dan Union-Find slot waktu pada variasi penjadwalan tenggat, keuntungan, serta kursus.</p>
<details>
<summary><h3>A. Job Sequencing with Deadlines and Profits</h3></summary>
<p><strong>Catatan:</strong> Memilih tugas berdurasi 1 unit berprofit p_i agar total profit maksimum tanpa melampaui tenggat d_i.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan Job Sequencing dengan slot mundur O(n²) atau DSU O(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Berbeda dari Bab 3.B, tugas boleh ditolak dan tugas yang ditolak tidak memberi profit.</li><li>Urutkan menurut profit p_i menurun dan tempatkan tiap tugas pada slot kosong paling akhir yang ≤ d_i.</li><li>Slot paling akhir menjaga slot awal tetap tersedia bagi tugas dengan tenggat lebih sempit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk n tugas berdurasi 1 dengan tenggat d_i ∈ ℤ^+ dan profit p_i &gt; 0, Job Sequencing mencari himpunan tugas layak (masing-masing selesai ≤ d_i pada slot berbeda) dengan total profit ∑ p_i maksimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan p_1 ≥ ... ≥ p_n. Buat larik slot[1..D_max] kosong. Untuk tiap tugas i: cari t terbesar ≤ min(d_i, D_max) yang kosong; jika ketemu, isi slot[t] = i dan tambahkan p_i (pencarian slot dapat dipercepat dengan Disjoint Set Union).</p>
<h4>Contoh &amp; latihan</h4><p>Lima tugas: J1=(d=2, p=100), J2=(d=1, p=19), J3=(d=2, p=27), J4=(d=1, p=25), J5=(d=3, p=15). Urut profit: J1(100), J3(27), J4(25), J2(19), J5(15). J1 (d=2) masuk slot 2. J3 (d=2): slot 2 terisi, masuk slot 1. J4 (d=1): slot 1 terisi, tolak. J2 (d=1): slot 1 terisi, tolak. J5 (d=3): masuk slot 3. Jadwal optimal: [J3, J1, J5] dengan total profit 27 + 100 + 15 = 142. Latihan: Hitung total profit untuk J1=(d=4, p=20), J2=(d=1, p=10), J3=(d=1, p=40), J4=(d=1, p=30).</p>
<h4>Batas Cakupan</h4><p>Fokus pada durasi seragam t_i = 1; durasi berbeda dengan tugas wajib dipilih memerlukan DP Bab 6 atau Moore-Hodgson di 4.C.</p>
<h4>Keterkaitan</h4><p>Menyambung model penjadwalan Bab 3 ke pemilihan subset berprofit, lalu ditunjukkan bentuk dual minimasi dendanya di 4.B. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) Bab 4; Cormen dkk., Intro. Algorithms Ed. 3 (2009) §16.5.</p>
<h4>Kesalahan umum</h4><p>Menempatkan tugas di slot kosong paling awal, bukan paling akhir ≤ d_i, sehingga slot untuk tenggat d=1 dapat tersumbat.</p>
</details>
<details>
<summary><h3>B. Task Scheduling with Unit Time and Penalties (CLRS Ed. 3 §16.5)</h3></summary>
<p><strong>Catatan:</strong> Meminimalkan total denda keterlambatan w_i untuk n tugas berdurasi 1 unit, sebagai dual komplementer Job Sequencing.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengubah minimasi denda menjadi maksimasi profit tugas tepat waktu dan memeriksanya dengan syarat kemandirian N_t(A) ≤ t.</p>
<h4>Poin bahasan</h4><ul><li>Total denda = ∑_semua w_i - ∑_tepat_waktu w_i, sehingga meminimalkan denda setara dengan memaksimalkan bobot tugas tepat waktu.</li><li>Himpunan tugas tepat waktu A layak jika untuk setiap t = 1..n, jumlah tugas bertenggat ≤ t memenuhi N_t(A) ≤ t.</li><li>Tugas terlambat selalu dapat ditempatkan di bagian akhir jadwal tanpa urutan khusus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan n tugas berdurasi 1 dengan tenggat d_i dan denda w_i ≥ 0 jika selesai lewat d_i, Task Scheduling meminimalkan ∑_{i ∈ Terlambat} w_i.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan tugas menurut w_i menurun. Himpunan awal A ← ∅. Untuk tiap tugas a_i: uji apakah A ∪ {a_i} memenuhi N_t(A ∪ {a_i}) ≤ t untuk semua t = 1..n; jika ya, A ← A ∪ {a_i}, jika tidak masukkan a_i ke daftar terlambat.</p>
<h4>Contoh &amp; latihan</h4><p>Empat tugas dengan d = [2, 1, 2, 1] dan denda w = [70, 60, 50, 40] (sudah urut denda). T1(d=2, 70): N_2({T1})=1 ≤ 2 → terima. T2(d=1, 60): N_1=1 ≤ 1, N_2=2 ≤ 2 → terima. T3(d=2, 50): jika masuk, N_2 = 3 &gt; 2 → tolak (kena denda 50). T4(d=1, 40): N_1 = 2 &gt; 1 → tolak (kena denda 40). Tugas tepat waktu [T2, T1], terlambat [T3, T4], denda minimum = 50 + 40 = 90. Latihan: Buktikan bahwa N_t(A) ≤ t untuk semua t menjamin adanya jadwal valid bagi A.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penjadwalan denda berdurasi satuan; struktur Matroid abstrak dibahas formal di Bab 14.E.</p>
<h4>Keterkaitan</h4><p>Menyajikan dualitas matematis dari 4.A sekaligus jembatan menuju Matroid penjadwalan di Bab 14, sebelum melonggarkan durasi menjadi sebarang di 4.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 3 (2009) §16.5; Lawler, Combinatorial Optimization (1976).</p>
<h4>Kesalahan umum</h4><p>Mengurutkan tugas berdurasi unit menurut tenggat sebelum denda, sehingga tugas berdenda kecil mengambil slot tugas berdenda besar.</p>
</details>
<details>
<summary><h3>C. Course Schedule III (Algoritma Moore-Hodgson dengan Max-Heap)</h3></summary>
<p><strong>Catatan:</strong> Memaksimalkan jumlah kursus berdurasi t_i berbeda dengan tenggat d_i melalui strategi undo-terbesar berbasis Max-Heap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan Moore-Hodgson O(n log n) dan menjelaskan keamanan menghapus kursus terlama di heap.</p>
<h4>Poin bahasan</h4><ul><li>Urutkan kursus menurut batas akhir d_i menaik (EDF).</li><li>Tambahkan t_i ke t_now dan masukkan ke Max-Heap; jika t_now &gt; d_i, keluarkan kursus berdurasi terlama.</li><li>Karena kursus baru bertenggat tidak lebih awal dari kursus lain di heap, mengeluarkan durasi terlama meminimalkan t_now tanpa mengurangi jumlah kursus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Moore-Hodgson (1968) memaksimalkan jumlah tugas (atau meminimalkan jumlah tugas terlambat) dengan durasi beragam t_i dan tenggat d_i pada satu mesin dalam waktu O(n log n).</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan menurut d_i menaik. time = 0, max_heap = []. Untuk tiap (t_i, d_i): time += t_i; push(max_heap, t_i); jika time &gt; d_i maka time -= pop_max(max_heap). Jumlah maksimum tugas = len(max_heap).</p>
<h4>Contoh &amp; latihan</h4><p>Empat kursus: K1=(t=100, d=200), K2=(t=200, d=1300), K3=(t=1000, d=1250), K4=(t=2000, d=3200). Urutkan d_i: K1(100,200), K3(1000,1250), K2(200,1300), K4(2000,3200). Proses K1: time=100 ≤ 200, heap=[100]. K3: time=1100 ≤ 1250, heap=[1000, 100]. K2: time=1300 ≤ 1300, heap=[1000, 200, 100]. K4: time=3300 &gt; 3200 → keluarkan max(heap)=2000 (K4 sendiri dibuang!), time=1300. Total akhir = 3 kursus. Jika ada K5=(t=150, d=1400) setelah K2 dan sebelum K4, K5 akan menggantikan K3(1000) dan menurunkan time jadi 450! Latihan: Simulasikan [(5,5), (4,6), (2,7), (3,8)] dengan Moore-Hodgson.</p>
<h4>Batas Cakupan</h4><p>Fokus pada maksimasi jumlah tugas berdurasi beragam; profit berbeda menjadikan masalah NP-hard (gunakan DP).</p>
<h4>Keterkaitan</h4><p>Melonggarkan kendala durasi unit dari 4.B menjadi durasi sebarang memakai teknik Max-Heap, lalu berlanjut ke sweep-line ruang rapat di 4.D. Sumber: Moore (1968), Management Science 15(1); Pinedo, Scheduling Ed. 6 (2022) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Menolak kursus baru tanpa memasukkannya dahulu ke Max-Heap, sehingga gagal mengganti kursus lama yang jauh lebih panjang.</p>
</details>
<details>
<summary><h3>D. Meeting Rooms II dan Teknik Sweep-Line Event Greedy</h3></summary>
<p><strong>Catatan:</strong> Menghitung puncak sumber daya serentak dengan memproses titik awal dan akhir sebagai kejadian berurutan pada garis waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kebutuhan dinamis melalui Min-Heap waktu selesai atau Sweep-Line dua pointer O(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Metode Min-Heap setara dengan Interval Partitioning (2.D): heap melacak ruang yang paling cepat kosong.</li><li>Metode Sweep-Line mengurutkan n waktu mulai (+1) dan n waktu selesai (-1), lalu menggeser dua pointer.</li><li>Sweep-Line menghitung jumlah ruang aktif di setiap waktu tanpa struktur heap.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sweep-Line Event Greedy memodelkan setiap interval [s_i, f_i) sebagai kejadian +1 pada t = s_i dan -1 pada t = f_i, lalu menghitung nilai maksimum jumlah prefiks sepanjang sumbu waktu.</p>
<h4>Rumus &amp; prosedur</h4><p>Pisahkan larik starts terurut dan ends terurut. Pointer j = 0, rooms = 0, max_rooms = 0. Untuk i = 0..n-1: jika starts[i] &lt; ends[j] maka rooms += 1; selain itu j += 1 (satu ruang lama selesai dipakai ulang); max_rooms = max(max_rooms, rooms).</p>
<h4>Contoh &amp; latihan</h4><p>Rapat: [(0, 30), (5, 10), (15, 20)]. starts = [0, 5, 15], ends = [10, 20, 30]. i=0 (s=0 &lt; e[0]=10): rooms=1, max=1. i=1 (s=5 &lt; e[0]=10): rooms=2, max=2. i=2 (s=15 ≥ e[0]=10): satu rapat selesai (j=1), tidak perlu tambah ruang baru (rooms tetap 2). Total maksimum ruang = 2. Latihan: Apa yang harus diubah jika rapat (0, 10) dan (10, 20) TIDAK boleh memakai ruang yang sama?</p>
<h4>Batas Cakupan</h4><p>Fokus pada kapasitas puncak seragam; bobot pengguna atau tipe ruang berbeda tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menyederhanakan implementasi Interval Partitioning 2.D memakai Sweep-Line dua pointer, sebelum mengkaji penutupan rentang kontinu di 4.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Kleinberg &amp; Tardos, Algorithm Design (2005) §4.1.</p>
<h4>Kesalahan umum</h4><p>Memproses +1 sebelum -1 saat waktu mulai dan selesai sama pada t, sehingga jumlah ruang bertambah palsu.</p>
</details>
<details>
<summary><h3>E. Interval Covering: Minimum Intervals to Cover [0, T]</h3></summary>
<p><strong>Catatan:</strong> Menutup seluruh rentang [0, T] dengan segmen minimum, memperluas jangkauan terjauh (farthest reach) dari batas kanan saat ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan Interval Covering dari Activity Selection dan menulis pemindaian dua tingkat O(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Urutkan semua klip/segmen menurut ujung kiri s_i menaik.</li><li>Dari cakupan cur (mulai 0), periksa segmen dengan s_i ≤ cur dan pilih f_i terjauh.</li><li>Jika tidak ada segmen yang memperluas cakupan (next_reach ≤ cur), [0, T] tidak dapat ditutup penuh dan hasilnya -1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Interval Covering mencari subhimpunan minimum S ⊆ I sehingga gabungan interval ⋃_{[s, f] ∈ S} [s, f] mencakup seluruh selang target [0, T].</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan menurut s_i menaik. cur = 0, idx = 0, count = 0. Selama cur &lt; T: next_reach = cur; selama idx &lt; n dan s[idx] ≤ cur: next_reach = max(next_reach, f[idx]), idx += 1; jika next_reach == cur kembalikan -1; cur = next_reach; count += 1.</p>
<h4>Contoh &amp; latihan</h4><p>Target T = 10 dengan klip [(0,2), (4,6), (8,10), (1,9), (1,5), (5,9)]. Urut start: (0,2), (1,5), (1,9), (4,6), (5,9), (8,10). Langkah 1 (cur=0): hanya (0,2) punya s ≤ 0 → cur=2, count=1. Langkah 2 (cur=2): klip dengan s ≤ 2 adalah (1,5) dan (1,9) → max_f = 9 → cur=9, count=2. Langkah 3 (cur=9): klip dengan s ≤ 9 adalah (4,6), (5,9), (8,10) → max_f = 10 ≥ T → cur=10, count=3! Hasil minimum: 3 klip. Latihan: Uji algoritma jika klip (1,9) dihapus (cek mengapa jawabannya jadi -1).</p>
<h4>Batas Cakupan</h4><p>Fokus pada penutupan garis 1D tak-berbobot; biaya segmen berbeda memerlukan DP atau Shortest Path.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dengan pola jangkauan terjauh yang menjadi cikal bakal Jump Game di Bab 5.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Erickson, Algorithms (2019) §4.2.</p>
<h4>Kesalahan umum</h4><p>Memilih segmen terpanjang tanpa memastikan ujung kirinya tersambung ke cur, yaitu s_i ≤ cur.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Masalah Pencarian Kontinu dan Pemilahan Rasio (Fractional Knapsack & Varian)</h2></summary>
<p><strong>Catatan:</strong> Mempelajari masalah optimasi di mana pemotongan kontinu, statistik median, akumulasi tangki sirkular, serta dua pointer menghasilkan solusi Greedy berkecepatan O(n) atau O(n log n).</p>
<details>
<summary><h3>A. Fractional Knapsack O(n log n) dan Varian Linear O(n)</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan muatan ransel dengan barang yang dapat dipecah dan mencapai O(n) melalui seleksi median tertimbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan Fractional Knapsack O(n log n) dan menjelaskan seleksi partisi O(n) tanpa pengurutan penuh.</p>
<h4>Poin bahasan</h4><ul><li>Greedy mengurutkan barang menurut nilai per satuan berat v_i / w_i menurun.</li><li>Ambil barang utuh selama kapasitas cukup, lalu ambil pecahan W_sisa / w_k dari barang pertama yang terlalu berat.</li><li>Varian O(n) memakai Median-of-Medians pada rasio v_i/w_i untuk mempartisi barang terhadap pivot hingga kapasitas terisi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fractional Knapsack mencari fraksi x_i ∈ [0, 1] untuk setiap barang i = 1..n agar ∑ x_i·w_i ≤ W dan total nilai ∑ x_i·v_i maksimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan v_1/w_1 ≥ ... ≥ v_n/w_n. Untuk i = 1..n: ambil a_i = min(w_i, W_sisa); total += a_i · (v_i / w_i); W_sisa -= a_i. Pada versi O(n), setiap partisi median membuang minimal seperempat elemen dengan total kerja T(n) = T(n/2) + O(n) = O(n).</p>
<h4>Contoh &amp; latihan</h4><p>Barang [(w=5, v=30), (w=10, v=50), (w=15, v=60)], kapasitas W = 20. Rasio: [6, 5, 4]. Ambil penuh (5, 30) → sisa W=15, nilai=30. Ambil penuh (10, 50) → sisa W=5, nilai=80. Barang ketiga (w=15, v=60) hanya muat 5 kg (fraksi 1/3) → tambah 5·4 = 20. Total nilai maksimum = 100. Latihan: Jelaskan langkah partisi O(n) bila pivot rasio = 5 menghasilkan total berat sisi kanan + pivot = 15 &lt; 20.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Knapsack kontinu; 0/1 Knapsack diskret dibahas di Buku 08 Bab 6, sedangkan kompleksitas Median-of-Medians di Buku 07.</p>
<h4>Keterkaitan</h4><p>Memperdalam masalah rasio dari 1.B dengan varian waktu linear, sebelum beralih ke minimasi jarak pada garis bilangan di 5.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.2; Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) Bab 4.</p>
<h4>Kesalahan umum</h4><p>Memilih nilai absolut v_i tertinggi atau berat w_i terkecil tanpa menghitung rasio v_i / w_i.</p>
</details>
<details>
<summary><h3>B. Minimizing Sums (L1 Median vs L2 Mean) pada Garis Bilangan</h3></summary>
<p><strong>Catatan:</strong> Mencari pusat x yang meminimalkan ∑ |a_i - x| (median) atau ∑ (a_i - x)² (rata-rata).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan median meminimalkan norma L1 melalui Balancing Argument (pergeseran seimbang).</p>
<h4>Poin bahasan</h4><ul><li>Untuk c = 1, ∑ |a_i - x| minimum saat jumlah elemen di kiri dan kanan x seimbang, yakni x = median.</li><li>Jika x digeser ke kanan sebesar δ dari sebelum median, jarak ke k elemen kanan berkurang k·δ, sedangkan jarak ke n-k elemen kiri bertambah (n-k)·δ.</li><li>Untuk c = 2, turunan pertama dari ∑ (a_i - x)² yang disamakan dengan 0 menghasilkan x = rata-rata (mean).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah Minimizing Sums mencari skalar x ∈ ℝ yang meminimalkan fungsi biaya F_p(x) = ∑_{i=1}^n |a_i - x|^p untuk p = 1 (L1) dan p = 2 (L2).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk p = 1: urutkan a_1 ≤ a_2 ≤ ... ≤ a_n, nilai optimal ialah x* = a_{⌊(n+1)/2⌋} (atau sembarang nilai di antara dua median tengah bila n genap). Untuk p = 2: x* = (1/n)·∑ a_i.</p>
<h4>Contoh &amp; latihan</h4><p>Larik a = [1, 2, 9, 2, 6]. Urutkan → [1, 2, 2, 6, 9]. Median adalah elemen ke-3 yaitu x* = 2. Total jarak L1 pada x=2: |1-2| + |2-2| + |2-2| + |6-2| + |9-2| = 1 + 0 + 0 + 4 + 7 = 12. Bandingkan dengan rata-rata x = (1+2+2+6+9)/5 = 4: total L1 = 3 + 2 + 2 + 2 + 5 = 14 &gt; 12! Latihan: Hitung rentang nilai x yang memberi nilai L1 minimum pada [1, 3, 7, 10] (n genap).</p>
<h4>Batas Cakupan</h4><p>Fokus pada titik optimal 1D untuk L1 dan L2; pusat L1 2D (Fermat-Weber / Geometric Median) memakai optimasi konveks iteratif (Weiszfeld).</p>
<h4>Keterkaitan</h4><p>Melanjutkan optimasi kontinu 5.A ke masalah lokasi titik pusat, sebelum beralih ke akumulasi tangki sirkular di 5.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Boyd &amp; Vandenberghe, Convex Optimization (2004) Bab 1.</p>
<h4>Kesalahan umum</h4><p>Menggunakan mean untuk meminimalkan jarak total (L1), padahal mean rentan tertarik oleh outlier ekstrem.</p>
</details>
<details>
<summary><h3>C. Gas Station / Circular Tour Greedy dalam O(n)</h3></summary>
<p><strong>Catatan:</strong> Menemukan stasiun awal pada rute melingkar agar mobil bertangki tak terbatas dapat mengunjungi semua stasiun tanpa kehabisan bahan bakar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan kegagalan mencapai stasiun j dari i menggugurkan semua stasiun di antaranya.</p>
<h4>Poin bahasan</h4><ul><li>Tur tersedia jika dan hanya jika total bahan bakar ∑ gas[i] ≥ ∑ cost[i].</li><li>Jika mulai dari start kehabisan bahan bakar di k (tank &lt; 0), setiap stasiun p ∈ [start, k] juga gagal melewati k karena masuk ke p dengan sisa bahan bakar ≥ 0.</li><li>Maka kandidat awal dapat langsung dilompatkan ke k + 1 dalam satu sapuan O(n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada rute melingkar n stasiun dengan suplai gas[i] dan biaya cost[i] menuju (i+1) mod n, Circular Tour mencari indeks awal s sehingga jumlah prefiks siklik ∑_{t=0}^m (gas[(s+t)%n] - cost[(s+t)%n]) ≥ 0 untuk semua m ∈ [0..n-1].</p>
<h4>Rumus &amp; prosedur</h4><p>total_surplus = 0, cur_tank = 0, start = 0. Untuk i = 0..n-1: diff = gas[i] - cost[i]; total_surplus += diff; cur_tank += diff; jika cur_tank &lt; 0 maka start = i + 1, cur_tank = 0. Kembalikan start jika total_surplus ≥ 0 selain itu -1.</p>
<h4>Contoh &amp; latihan</h4><p>gas = [1, 2, 3, 4, 5], cost = [3, 4, 5, 1, 2] → diff = [-2, -2, -2, +3, +3], total_surplus = 0 ≥ 0 (solusi pasti ada). i=0: cur=-2 &lt; 0 → start=1, cur=0. i=1: cur=-2 &lt; 0 → start=2, cur=0. i=2: cur=-2 &lt; 0 → start=3, cur=0. i=3: cur=+3 ≥ 0. i=4: cur=+6 ≥ 0. Hasil: mulai dari indeks 3 (dari 3→4→0→1→2→3: tangki [0, +3, +6, +4, +2, 0] tidak pernah negatif). Latihan: Verifikasi kasus gas=[2,3,4], cost=[3,4,3].</p>
<h4>Batas Cakupan</h4><p>Fokus pada tangki tak terbatas; kapasitas C terbatas dengan biaya bahan bakar berbeda memerlukan Antrean Monoton atau Graf.</p>
<h4>Keterkaitan</h4><p>Menerapkan sifat eliminasi blok kegagalan dalam satu sapuan O(n), yang serupa prinsipnya dengan pelacakan jangkauan di 5.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Skiena, Algorithm Design Manual Ed. 3 (2020) Bab 1.</p>
<h4>Kesalahan umum</h4><p>Menguji tiap titik awal secara brute force O(n²), padahal sifat jumlah prefiks memungkinkan reset langsung ke k + 1.</p>
</details>
<details>
<summary><h3>D. Jump Game I dan II (Farthest Reachable Greedy O(n))</h3></summary>
<p><strong>Catatan:</strong> Menentukan ketercapaian ujung larik dan jumlah lompatan minimum dengan melacak jangkauan lapisan ala BFS implisit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan lompatan minimum lewat batas [cur_end] dan [farthest], tanpa tabel DP O(n²).</p>
<h4>Poin bahasan</h4><ul><li>Jump Game I (kelayakan) melacak max_reach = max(max_reach, i + nums[i]) dan gagal jika i &gt; max_reach.</li><li>Jump Game II (lompatan minimum) menambah 1 lompatan saat i mencapai batas cur_end, lalu memperbarui cur_end = farthest.</li><li>Dibanding DP (Buku 08) berkompleksitas O(n²), Greedy membutuhkan O(n) waktu dan O(1) ruang.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada larik panjang lompatan maksimal nums[0..n-1], Jump Game II menentukan jumlah lompatan minimum dari indeks 0 ke indeks n-1, di mana dari indeks i pemain boleh melompat ke i + k untuk 1 ≤ k ≤ nums[i].</p>
<h4>Rumus &amp; prosedur</h4><p>jumps = 0, cur_end = 0, farthest = 0. Untuk i = 0..n-2: farthest = max(farthest, i + nums[i]); jika i == cur_end maka jumps += 1, cur_end = farthest (dan hentikan awal jika cur_end ≥ n - 1).</p>
<h4>Contoh &amp; latihan</h4><p>nums = [2, 3, 1, 1, 4] (n = 5, target indeks 4). i=0: farthest = max(0, 0+2) = 2; karena i == cur_end (0 == 0), jumps=1, cur_end=2. i=1: farthest = max(2, 1+3) = 4. i=2: farthest = max(4, 2+1) = 4; karena i == cur_end (2 == 2), jumps=2, cur_end=4 ≥ 4 → berhenti! Minimum 2 lompatan (0 → 1 → 4). Latihan: Telusuri nums = [2, 3, 0, 1, 4] dan cek kapan i == n-1 tidak boleh memicu lompatan ekstra.</p>
<h4>Batas Cakupan</h4><p>Fokus pada lompatan maju 1D tak-berbobot; biaya indeks berbeda atau lompatan mundur memerlukan Dijkstra/BFS atau DP.</p>
<h4>Keterkaitan</h4><p>Menyederhanakan pola Interval Covering 4.E menjadi sapuan jangkauan O(n), sebelum melihat teknik dua pointer pada 5.E. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Erickson, Algorithms (2019) §4.2.</p>
<h4>Kesalahan umum</h4><p>Mengiterasi hingga n-1, bukan n-2, sehingga jumps bertambah palsu saat cur_end tepat n-1.</p>
</details>
<details>
<summary><h3>E. Container With Most Water dan Two-Pointer Greedy O(n)</h3></summary>
<p><strong>Catatan:</strong> Memaksimalkan luas wadah air di antara dua tiang dengan aman menggeser pointer pada tiang lebih pendek ke dalam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa menggeser tiang lebih tinggi tidak pernah meningkatkan luas wadah.</p>
<h4>Poin bahasan</h4><ul><li>Luas antara L dan R ialah (R - L) · min(h[L], h[R]).</li><li>Jika h[L] ≤ h[R], setiap pasangan (L, R') dengan R' &lt; R memiliki lebar lebih kecil dan tinggi ≤ h[L], sehingga luasnya lebih kecil.</li><li>Karena itu, membuang L dengan menggeser L += 1 tidak menghilangkan solusi optimal global.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk larik tinggi tiang h[0..n-1] ≥ 0, Container With Most Water mencari pasangan indeks (L, R) dengan 0 ≤ L &lt; R &lt; n yang memaksimalkan luas Area(L, R) = (R - L) · min(h[L], h[R]).</p>
<h4>Rumus &amp; prosedur</h4><p>L = 0, R = n - 1, ans = 0. Selama L &lt; R: ans = max(ans, (R - L) · min(h[L], h[R])); jika h[L] &lt; h[R] maka L += 1 selain itu R -= 1. Kompleksitas O(n) waktu, O(1) ruang.</p>
<h4>Contoh &amp; latihan</h4><p>h = [1, 8, 6, 2, 5, 4, 8, 3, 7] (n = 9). L=0, R=8: min(1,7)·8 = 8; h[0]&lt;h[8] → L=1. L=1, R=8: min(8,7)·7 = 49 (maks sementara); h[8]&lt;h[1] → R=7. L=1, R=7: min(8,3)·6 = 18 → R=6. L=1, R=6: min(8,8)·5 = 40 → R=5, dst. Luas maksimum tetap 49 antara indeks 1 (tinggi 8) dan indeks 8 (tinggi 7). Latihan: Buktikan kasus ketika h[L] == h[R] aman menggeser salah satu maupun keduanya sekaligus.</p>
<h4>Batas Cakupan</h4><p>Fokus pada wadah dua tiang; Trapping Rain Water (akumulasi cekungan) memakai prefix-suffix max atau monotonic stack.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dengan teknik eliminasi ruang pencarian dua-pointer O(n), sebelum memasuki manajemen memori cache di Bab 6. Sumber: Halim dkk., Competitive Programming 4 (2020) Bab 2; Skiena, Algorithm Design Manual Ed. 3 (2020) Bab 1.</p>
<h4>Kesalahan umum</h4><p>Menggeser pointer yang lebih tinggi dahulu atau membandingkan h[L+1] dengan h[R-1] sebelum menentukan arah.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Optimal Offline Caching (Algoritma Belady / Farthest-in-Future)</h2></summary>
<p><strong>Catatan:</strong> Membahas masalah manajemen cache offline di mana seluruh urutan permintaan masa depan diketahui, mencakup algoritma Belady, bukti Exchange Argument K&T §4.3, dan analisis kompetitif.</p>
<details>
<summary><h3>A. Formulasi Offline Caching dan Penghitungan Page Fault</h3></summary>
<p><strong>Catatan:</strong> Memodelkan cache berkapasitas k yang melayani n permintaan halaman untuk meminimalkan total cache miss.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung cache hit dan cache miss pada eviction schedule yang diberikan.</p>
<h4>Poin bahasan</h4><ul><li>Permintaan d_i yang sudah di cache menghasilkan cache hit (biaya 0); jika tidak, terjadi cache miss (page fault).</li><li>Saat cache penuh dengan k item lalu terjadi miss, satu item harus dikeluarkan (evict).</li><li>Dalam model offline (K&T §4.3; CLRS §15.4), seluruh permintaan d_1, d_2, ..., d_n diketahui sejak awal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Diberikan kapasitas cache k ≥ 1, isi cache awal C_0 (|C_0| ≤ k), dan barisan permintaan D = (d_1, ..., d_n), Offline Caching mencari jadwal eviction yang meminimalkan jumlah total cache miss.</p>
<h4>Rumus &amp; prosedur</h4><p>Biaya jadwal S adalah Miss(S) = ∑_{i=1}^n 𝕀[d_i ∉ C_{i-1}]. Setiap miss menaikkan biaya sebesar 1 dan memperbolehkan perubahan |C_i \ C_{i-1}| ≤ 1 jika |C_{i-1}| = k.</p>
<h4>Contoh &amp; latihan</h4><p>Kapasitas k = 2, cache awal kosong, permintaan D = [A, B, C, A, B]. Langkah 1 (A): miss #1, cache {A}. Langkah 2 (B): miss #2, cache {A, B}. Langkah 3 (C): penuh, terjadi miss #3! Jika evict B → cache {A, C}; langkah 4 (A) hit; langkah 5 (B) miss #4 (total 4 miss). Jika pada langkah 3 justru evict A → cache {B, C}; langkah 4 (A) miss #4 dan bisa memaksa evict B sehingga langkah 5 (B) juga miss #5! Latihan: Hitung jumlah miss minimum untuk k = 2 pada D = [A, B, C, B, A, C].</p>
<h4>Batas Cakupan</h4><p>Fokus pada kapasitas seragam (1 unit per item, biaya miss seragam); caching berbobot variabel memerlukan algoritma LP/Primal-Dual.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 dengan formulasi masalah klasik caching, lalu memperkenalkan aturan optimal Belady pada 6.B. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.4.</p>
<h4>Kesalahan umum</h4><p>Memasukkan item baru tanpa mengeluarkan item lama saat |C| = k atau menghitung permintaan item yang sudah tersimpan sebagai miss.</p>
</details>
<details>
<summary><h3>B. Algoritma Farthest-in-Future (Belady 1966)</h3></summary>
<p><strong>Catatan:</strong> Mengeluarkan item cache dengan pemakaian berikutnya paling jauh di masa depan, atau yang tak dipakai lagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan Farthest-in-Future dan membuktikan keunggulannya atas LRU/FIFO.</p>
<h4>Poin bahasan</h4><ul><li>Farthest-in-Future: saat miss pada langkah i, hitung next_use(x) = min{j &gt; i : d_j = x} untuk setiap x ∈ C, atau ∞ jika tak muncul lagi.</li><li>Keluarkan x* = argmax_{x ∈ C} next_use(x).</li><li>Aturan ini menunda miss berikutnya sejauh mungkin dan menjaga item yang segera diperlukan di cache.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Farthest-in-Future (Belady's Optimal Algorithm) adalah strategi Greedy offline yang pada setiap cache miss mengeluarkan halaman di dalam cache yang waktu permintaan berikutnya paling jauh.</p>
<h4>Rumus &amp; prosedur</h4><p>Saat d_i ∉ C dan |C| == k: x* = argmax_{x ∈ C} next_use(x, i); C ← (C \ {x*}) ∪ {d_i}.</p>
<h4>Contoh &amp; latihan</h4><p>Kapasitas k = 3, cache awal {A, B, C}, sisa permintaan D = [D, A, B, E, A, B, C] (indeks 1..7). i=1 (D): miss #1! Lihat masa depan: next_use(A)=2, next_use(B)=3, next_use(C)=7 → evict C (paling jauh!), cache {A, B, D}. i=2 (A): hit; i=3 (B): hit. i=4 (E): miss #2! Lihat sisa [A, B, C]: next_use(A)=5, next_use(B)=6, next_use(D)=∞ → evict D, cache {A, B, E}. i=5 (A): hit; i=6 (B): hit; i=7 (C): miss #3 (evict A/B/E). Total hanya 3 miss! Latihan: Bandingkan jumlah miss pada barisan yang sama memakai LRU (Least Recently Used).</p>
<h4>Batas Cakupan</h4><p>Fokus pada aturan eviction; bukti formal Exchange Argument dibahas di 6.C.</p>
<h4>Keterkaitan</h4><p>Menerapkan aturan seleksi optimal pada formulasi 6.A sesuai Belady (1966) dan CLRS §15.4, sebelum membuktikannya secara ketat di 6.C. Sumber: Belady (1966), IBM Systems Journal 5(2); Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.4.</p>
<h4>Kesalahan umum</h4><p>Mengeluarkan item dengan kemunculan total paling jarang (LFU), bukan yang kemunculan berikutnya paling jauh.</p>
</details>
<details>
<summary><h3>C. Bukti Exchange Argument Kompleks dengan Invarian Eviction Schedule</h3></summary>
<p><strong>Catatan:</strong> Membuktikan optimalitas Farthest-in-Future melalui Reduced Schedule dan transformasi bertahap dari jadwal optimal sembarang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua gagasan bukti K&amp;T §4.3: Reduced Schedule (evict hanya saat miss) dan pencocokan keputusan pada langkah ke-i.</p>
<h4>Poin bahasan</h4><ul><li>Reduced Schedule: jadwal non-reduced yang mengeluarkan item sebelum miss dapat diubah menjadi reduced schedule tanpa menambah miss.</li><li>Invarian induksi: ada jadwal optimal S_i yang keputusannya sama dengan Farthest-in-Future S_FF pada langkah 1..i.</li><li>Jika pada langkah i+1 terjadi miss d dan S_FF mengeluarkan e sedangkan S_i mengeluarkan f ≠ e, buat S'_i dengan mengeluarkan e lalu selaraskan cache saat f atau e diminta lagi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Reduced Schedule adalah jadwal manajemen cache yang hanya melakukan pengeluaran (eviction) tepat pada saat item yang diminta tidak berada dalam cache.</p>
<h4>Rumus &amp; prosedur</h4><p>Transformasi S_i → S'_i pada miss d: S'_i mengeluarkan e (sama dengan S_FF), sehingga cache S'_i adalah (C \ {e}) ∪ {d} dan S_i adalah (C \ {f}) ∪ {d}. Karena next_use(e) ≥ next_use(f), item f muncul lebih dulu di j ≤ next_use(e) pada S_i sehingga S'_i tetap hit di j dan dapat mengeluarkan f di titik penyelarasan tanpa menambah total miss.</p>
<h4>Contoh &amp; latihan</h4><p>Misal cache {A, B}, permintaan berikut [C, A, B]. S_FF evict B (cache {A, C}); andaikan S_i evict A (cache {B, C}). Saat permintaan A tiba berikutnya, S_i mengalami miss (harus memuat A) sementara S'_i langsung hit! Pada saat itu S'_i dapat menyamakan isi cache dengan S_i tanpa pernah memiliki jumlah miss lebih banyak daripada S_i. Ulangi induksi dari i = 0 hingga i = n untuk membuktikan Miss(S_FF) ≤ Miss(S_opt). Latihan: Mengapa jadwal yang mengeluarkan item pada saat cache hit tidak pernah diperlukan?</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur Exchange Argument untuk caching; struktur data efisien dibahas di 6.D.</p>
<h4>Keterkaitan</h4><p>Menyajikan bukti formal paling mendalam di Bagian I buku ini menurut K&amp;T §4.3, sebelum implementasi struktur datanya di 6.D. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.4.</p>
<h4>Kesalahan umum</h4><p>Membuktikan Farthest-in-Future dengan Stays Ahead langsung gagal karena himpunan isi cache bukan skalar yang terurut linear.</p>
</details>
<details>
<summary><h3>D. Implementasi O(n log k) dengan Next-Occurrence dan Max-Heap</h3></summary>
<p><strong>Catatan:</strong> Menghindari pemindaian linear O(k) atau O(n) tiap miss dengan pra-komputasi indeks kemunculan berikutnya dan antrean prioritas berukuran k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang Belady O(n log k) dengan tabel indeks mundur dan Max-Heap atau TreeSet.</p>
<h4>Poin bahasan</h4><ul><li>Pra-komputasi O(n): pindai permintaan dari n-1 ke 0 dan gunakan hash map last_pos untuk mengisi next_use[i].</li><li>Simpan cache berukuran ≤ k dalam Hash Set dan pasangan (next_use, item) dalam Max-Heap atau Balanced BST.</li><li>Saat item x terkena hit pada langkah i, perbarui prioritasnya menjadi next_use[i]; lazy deletion pada heap menjaga biaya O(n log k).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Implementasi efisien Farthest-in-Future memadukan pra-komputasi array next_use[0..n-1] dengan antrean prioritas maksimum untuk memilih argmax next_use dalam O(log k) per permintaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pra-komputasi: untuk i = n-1 turun ke 0: next_use[i] = last_pos.get(D[i], ∞); last_pos[D[i]] = i. Saat memproses i: untuk tiap item di heap dengan indeks kedaluwarsa (&lt; i) lakukan lazy-pop dari puncak heap sebelum mengambil item terjauh. Total waktu O(n log n) atau O(n log k) dengan penghapusan BST.</p>
<h4>Contoh &amp; latihan</h4><p>Pada D = [A, B, C, A, B] (indeks 0..4), scan mundur mengisi next_use = [3, 4, ∞, ∞, ∞]. Dengan k = 2: i=0 (A, next=3) masuk cache, heap=[(3, A)]. i=1 (B, next=4) masuk cache, heap=[(4, B), (3, A)]. i=2 (C, next=∞): penuh! Pop puncak heap → (4, B) keluar, cache={A, C}, push (∞, C). i=3 (A, next=∞): hit! Push (∞, A) ke heap (entri lama (3, A) diabaikan bila nanti muncul atau langsung ditimpa di BST). Total operasi per langkah O(log k). Latihan: Mengapa entri lama di heap tidak mengganggu kebenaran saat lazy deletion diterapkan?</p>
<h4>Batas Cakupan</h4><p>Fokus pada implementasi offline Belady; algoritma online seperti LRU (Hash Map + Doubly Linked List O(1)) dibahas di 6.E.</p>
<h4>Keterkaitan</h4><p>Menjembatani teori bukti 6.C ke kode berkinerja O(n log k), sebelum membandingkannya dengan algoritma online di 6.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.4; Laaksonen, Competitive Programmer's Handbook (2018) Bab 6.</p>
<h4>Kesalahan umum</h4><p>Tidak memperbarui next_use item di struktur prioritas saat cache hit, sehingga nilai lama yang sudah lewat dipakai saat evict.</p>
</details>
<details>
<summary><h3>E. Offline Belady vs Online LRU/FIFO (Anomali Belady dan Analisis Kompetitif)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan batas ideal offline Farthest-in-Future dengan strategi online LRU dan FIFO serta menjelaskan Anomali Belady.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendemonstrasikan Anomali Belady pada FIFO dan memahami rasio kompetitif k pada algoritma penandaan online.</p>
<h4>Poin bahasan</h4><ul><li>Algoritma online tidak mengetahui masa depan: FIFO mengeluarkan item tertua, sedangkan LRU mengeluarkan item yang paling lama tak dipakai.</li><li>Anomali Belady (1969) menunjukkan bahwa penambahan kapasitas cache FIFO dapat menaikkan jumlah page fault.</li><li>LRU dan Belady memiliki sifat inklusi (stack property), C(k) ⊆ C(k+1), sehingga bebas anomali; LRU k-kompetitif terhadap Belady.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma caching online A disebut c-kompetitif jika untuk setiap barisan permintaan D berlaku Miss_A(D) ≤ c · Miss_OPT(D) + b, di mana OPT adalah algoritma offline Farthest-in-Future.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk cache berkapasitas k, setiap algoritma deterministik online (termasuk LRU dan FIFO) memiliki rasio kompetitif ketat c = k (tidak ada algoritma deterministik online yang bisa lebih baik dari k-kompetitif pada kasus terburuk).</p>
<h4>Contoh &amp; latihan</h4><p>Uji Anomali Belady pada D = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5] dengan FIFO: untuk k = 3, simulasi FIFO menghasilkan tepat 9 page fault; namun saat kapasitas dinaikkan menjadi k = 4, FIFO justru menghasilkan 10 page fault! Sebaliknya, Farthest-in-Future (k=3) hanya menghasilkan 7 page fault dan selalu turun atau tetap jika k dinaikkan. Latihan: Simulasikan 12 langkah D di atas dengan FIFO untuk k=3 dan k=4 guna memverifikasi angka 9 vs 10.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan offline-online dan anomali FIFO; analisis kompetitif teracak (Randomized Marking Algorithm H_k-kompetitif) dibahas di buku algoritma acak.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dengan menempatkan Belady sebagai tolok ukur teoritis sistem operasi, sebelum beralih ke kompresi data Huffman pada Bab 7. Sumber: Belady dkk. (1969), CACM 12(6); Borodin &amp; El-Yaniv, Online Computation and Competitive Analysis (1998) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Mengira LRU mengalami Anomali Belady seperti FIFO, padahal LRU memenuhi sifat inklusi himpunan halaman (stack algorithm).</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Kode Prefiks, Entropi, dan Algoritma Huffman</h2></summary>
<p><strong>Catatan:</strong> Mempelajari kompresi data lossless berbasis kode prefiks variabel-panjang, batas bawah entropi Shannon, konstruksi pohon Huffman, bukti kebenaran sibling lemma, varian k-ary, dan optimasi O(n).</p>
<details>
<summary><h3>A. Representasi Kode Biner Variabel-Panjang dan Syarat Bebas-Prefiks</h3></summary>
<p><strong>Catatan:</strong> Menghapus pemisah antar-simbol pada aliran bit dengan memastikan tak ada kata kode yang menjadi awalan kata lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kode panjang tetap, ambigu, dan bebas-prefiks, serta memodelkannya sebagai daun pohon biner.</p>
<h4>Poin bahasan</h4><ul><li>Karakter berfrekuensi tinggi mendapat kode bit pendek, yang jarang kode panjang.</li><li>Prefix-free code (kode prefiks): tidak ada codeword c_i yang menjadi prefiks c_j (i ≠ j).</li><li>Kode prefiks berkorespondensi 1-ke-1 dengan pohon biner penuh: simbol hanya di daun, sisi kiri = 0 dan kanan = 1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kode prefiks C atas alfabet Σ memetakan setiap σ ∈ Σ ke string biner c(σ) ∈ {0, 1}^+ sehingga ∀σ ≠ τ, c(σ) bukan awalan c(τ); dekode berjalan unik secara sekuensial O(|bitstream|).</p>
<h4>Rumus &amp; prosedur</h4><p>Total panjang terkompresi: B(T) = ∑_{σ ∈ Σ} f(σ) · d_T(σ), dengan f(σ) frekuensi kemunculan dan d_T(σ) kedalaman daun σ pada pohon biner T.</p>
<h4>Contoh &amp; latihan</h4><p>Empat simbol dengan frekuensi [45, 13, 12, 16] (total 86). Kode tetap 2-bit butuh 86 × 2 = 172 bit. Kode prefiks {A:0, D:10, B:110, C:111} butuh 45(1) + 16(2) + 13(3) + 12(3) = 45 + 32 + 39 + 36 = 152 bit (hemat 11,6%). Dekode '011010' langsung terbaca unik sebagai 'ADB'. Latihan: Tunjukkan bahwa kode {A:0, B:1, C:01} menghasilkan dekode ambigu pada '01'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengkodean simbol statis; kompresi kamus berbasis frasa seperti LZW dibahas di Bab 8.B.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 7 dengan struktur pohon kode prefiks setelah penutupan caching Bab 6, lalu membatasi panjang kata kode melalui Kraft-McMillan di 7.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.3; Kleinberg &amp; Tardos, Algorithm Design (2005) §4.8.</p>
<h4>Kesalahan umum</h4><p>Menaruh simbol di simpul internal pohon biner merusak sifat bebas-prefiks.</p>
</details>
<details>
<summary><h3>B. Pertidaksamaan Kraft-McMillan dan Batas Bawah Entropi Shannon</h3></summary>
<p><strong>Catatan:</strong> Menetapkan syarat perlu dan cukup panjang kata kode biner serta batas fundamental kompresi lossless menurut teori informasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji kelayakan panjang bit dengan Kraft-McMillan dan menghitung efisiensi kode terhadap entropi H(X).</p>
<h4>Poin bahasan</h4><ul><li>Pertidaksamaan Kraft-McMillan: panjang bit (l_1, ..., l_n) membentuk kode prefiks biner jika dan hanya jika ∑ 2^{-l_i} ≤ 1.</li><li>Entropi Shannon H(X) = -∑ p_i log_2(p_i) adalah batas bawah rata-rata bit per simbol.</li><li>Kode Huffman menghasilkan rata-rata panjang L dengan H(X) ≤ L &lt; H(X) + 1.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk distribusi peluang (p_1, ..., p_n), entropi Shannon H(X) mengukur rata-rata informasi minimum per simbol, dan selisih L - H(X) menyatakan redundansi pengkodean.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat Kraft: ∑_{i=1}^n 2^{-l_i} ≤ 1. Entropi: H(X) = -∑_{i=1}^n p_i log_2(p_i). Kesamaan L = H(X) tercapai tepat bila seluruh p_i berbentuk pangkat negatif dari 2 (2^{-k}).</p>
<h4>Contoh &amp; latihan</h4><p>Simbol dengan peluang p = [0,5; 0,25; 0,125; 0,125]. Entropi H(X) = 0,5(1) + 0,25(2) + 0,125(3) + 0,125(3) = 1,75 bit/simbol. Panjang kode l = [1, 2, 3, 3] memenuhi Kraft: 2^{-1} + 2^{-2} + 2^{-3} + 2^{-3} = 0,5 + 0,25 + 0,125 + 0,125 = 1 ≤ 1, dengan rata-rata L = 1,75 = H(X)! Latihan: Cek apakah panjang [1, 2, 2, 3] memenuhi syarat Kraft.</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas entropi simbol tunggal tanpa memori; sumber Markov dan Arithmetic Coding di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Memberikan tolok ukur teoretis bagi kode prefiks 7.A sebelum membangun algoritma konstruksi pohon optimalnya di 7.C. Sumber: Cover &amp; Thomas, Elements of Information Theory Ed. 2 (2006) Bab 5; Kleinberg &amp; Tardos, Algorithm Design (2005) §4.8.</p>
<h4>Kesalahan umum</h4><p>Menghitung Kraft dengan basis ln, bukan 2, atau menghitung entropi sebelum memastikan ∑ p_i = 1.</p>
</details>
<details>
<summary><h3>C. Konstruksi Pohon Huffman dengan Min-Heap O(n log n) (CLRS §15.3)</h3></summary>
<p><strong>Catatan:</strong> Membangun pohon kode prefiks optimal secara bottom-up dengan berulang kali menggabungkan dua simpul berfrekuensi terkecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan algoritma Huffman dengan Min-Heap dan menghitung total bit keluaran B(T).</p>
<h4>Poin bahasan</h4><ul><li>Masukkan n simbol dan frekuensinya ke Min-Heap Q.</li><li>Ulangi n - 1 kali: ekstrak dua simpul berfrekuensi terkecil x, y; buat simpul internal z dengan f(z) = f(x) + f(y), lalu masukkan z ke Q.</li><li>Kompleksitas waktu O(n log n), dari 2(n-1) extract-min dan (n-1) insert pada Binary Min-Heap.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Huffman (1952) mengonstruksi pohon biner penuh T yang meminimalkan B(T) = ∑ f(c)·d_T(c) melalui penggabungan serakah dua komponen frekuensi terkecil pada setiap langkah.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi Q ← C. Untuk i = 1..n-1: x = ExtractMin(Q); y = ExtractMin(Q); z = Node(left=x, right=y, freq=x.freq+y.freq); Insert(Q, z). Kembalikan ExtractMin(Q).</p>
<h4>Contoh &amp; latihan</h4><p>Enam huruf [a:45, b:13, c:12, d:16, e:9, f:5] (total 100). Langkah 1: gabung f(5)+e(9)→14. Langkah 2: gabung c(12)+b(13)→25. Langkah 3: gabung 14+d(16)→30. Langkah 4: gabung 25+30→55. Langkah 5: gabung a(45)+55→100. Kedalaman akhir: a:1, b:3, c:3, d:3, e:4, f:4. Total bit = 45(1)+13(3)+12(3)+16(3)+9(4)+5(4) = 224 bit (hemat 76 bit dari kode tetap 3-bit = 300 bit). Latihan: Bangun pohon Huffman untuk frekuensi Fibonacci [1, 1, 2, 3, 5, 8].</p>
<h4>Batas Cakupan</h4><p>Fokus pada Huffman statis biner berbasis Min-Heap; varian k-ary dibahas di 7.E, percepatan O(n) di 7.F.</p>
<h4>Keterkaitan</h4><p>Mengonstruksi kode optimal yang memenuhi batas 7.B menurut CLRS §15.3, lalu dibuktikan kebenarannya secara formal di 7.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.3; Huffman (1952), Proc. IRE 40(9).</p>
<h4>Kesalahan umum</h4><p>Pendekatan top-down yang membagi frekuensi menjadi dua kelompok hampir seimbang (Shannon-Fano) tidak selalu optimal pada distribusi miring.</p>
</details>
<details>
<summary><h3>D. Bukti Kebenaran Huffman: Lemma Daun Terdalam dan Induksi Penggabungan</h3></summary>
<p><strong>Catatan:</strong> Membuktikan Greedy-Choice dan Optimal Substructure pohon Huffman melalui pertukaran daun terdalam bersaudara (CLRS Lemma 15.2 & 15.3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun argumen pertukaran daun berfrekuensi minimum dan induksi yang mengurangi jumlah simbol dari n menjadi n-1.</p>
<h4>Poin bahasan</h4><ul><li>Greedy-Choice (Sibling Lemma): suatu pohon optimal T memiliki dua simbol terkecil x, y sebagai daun bersaudara di kedalaman maksimum.</li><li>Jika x, y tidak berada bersama b, c di kedalaman maksimum, pertukaran (x↔b, y↔c) mengubah biaya sebesar (f(b)-f(x))(d(b)-d(x)) + (f(c)-f(y))(d(c)-d(y)) ≥ 0, sehingga T tetap optimal.</li><li>Optimal Substructure: menggabungkan x, y menjadi z (f(z)=f(x)+f(y)) menurunkan biaya pohon sebesar f(x) + f(y).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Identitas biaya penggabungan menyatakan bahwa jika T' diperoleh dari pohon T dengan mengganti daun bersaudara x, y oleh induknya z berfrekuensi f(z) = f(x) + f(y), maka B(T) = B(T') + f(x) + f(y).</p>
<h4>Rumus &amp; prosedur</h4><p>Bukti induksi atas |C| = n: basis n=2 trivial (panjang 1, 1). Untuk n &gt; 2, misal T' optimal pada C \ {x, y} ∪ {z}. Jika T hasil Huffman tidak optimal, maka ada T_opt (dengan x, y bersaudara) memiliki B(T_opt) &lt; B(T), yang menurunkan B(T'_opt) = B(T_opt) - f(x) - f(y) &lt; B(T') (kontradiksi).</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh 7.C, f(5) dan e(9) memiliki frekuensi terkecil. Andaikan suatu pohon T menaruh f di kedalaman 3 dan b(13) di kedalaman 4 bersama simpul lain. Menukar f(5) dengan b(13) mengubah biaya sebesar (13 - 5)·(3 - 4) = -8 bit (berkurang 8 bit!). Oleh karena itu f dan e pasti aman digabung di dasar pohon. Setelah digabung menjadi z(14), sisa 5 simbol merupakan instans Huffman baru yang lebih kecil. Latihan: Tunjukkan bahwa setiap pohon prefiks optimal harus berupa pohon biner penuh (full binary tree).</p>
<h4>Batas Cakupan</h4><p>Fokus pada bukti optimalitas Huffman biner; perluasan Huffman k-ary dibahas di 7.E.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan algoritma 7.C dengan bukti matematis CLRS §15.3, sebelum menggeneralisasi basis alfabet ke k-ary di 7.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.3; Kleinberg &amp; Tardos, Algorithm Design (2005) §4.8.</p>
<h4>Kesalahan umum</h4><p>Tidak membuktikan langkah induksi B(T) = B(T') + f(x) + f(y) setelah Sibling Lemma.</p>
</details>
<details>
<summary><h3>E. Huffman k-ary: Generalisasi ke Alfabet Berbasis-k dengan Dummy Nodes</h3></summary>
<p><strong>Catatan:</strong> Mengadaptasi Huffman untuk alfabet k simbol (misalnya ternari k=3) dengan menambah simpul kosong agar akar penuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung simpul dummy berfrekuensi 0 yang diperlukan agar penggabungan k-simpul berakhir pada satu akar penuh.</p>
<h4>Poin bahasan</h4><ul><li>Setiap penggabungan k-ary mengganti k simpul dengan 1, sehingga jumlah simpul turun k - 1 per langkah.</li><li>Pohon k-ary penuh tanpa cabang internal yang kekurangan anak di akar mensyaratkan (n - 1) ≡ 0 (mod k - 1).</li><li>Sebelum penggabungan, tambahkan d simpul dummy berfrekuensi 0, dengan d = (k - 1 - ((n - 1) mod (k - 1))) mod (k - 1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kode Huffman k-ary memetakan simbol ke string atas alfabet berukuran k ≥ 2 dengan meminimalkan total panjang trit/simbol ∑ f(σ)·d_T(σ) pada pohon k-ary penuh.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlah dummy berfrekuensi 0: d = (-(n - 1)) mod (k - 1), sehingga n' = n + d memenuhi n' ≡ 1 (mod k - 1). Setiap langkah mengekstrak k elemen terkecil dari Min-Heap dan memasukkan jumlahnya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk k = 3 (alfabet {0, 1, 2}) dan n = 4 simbol berfrekuensi [10, 8, 5, 2]: syarat n' ≡ 1 (mod 2) memberi d = 1 dummy bernilai 0 → daftar [10, 8, 5, 2, 0] (5 simpul). Langkah 1: gabung 3 terkecil (0 + 2 + 5 = 7) → sisa [10, 8, 7]. Langkah 2: gabung (7 + 8 + 10 = 25). Total biaya = 7 + 25 = 32 trit. Jika dummy tidak ditambahkan di awal dan sisa akhir hanya 2 simpul yang digabung, simbol 10 mendapat kode panjang 1 dan simbol [8, 5, 2] terpaksa berada di kedalaman lebih dalam! Latihan: Hitung jumlah dummy dan total biaya untuk k = 4, n = 6 dengan frekuensi [1, 2, 3, 4, 5, 6].</p>
<h4>Batas Cakupan</h4><p>Fokus pada Huffman k-ary dengan biaya huruf seragam; biaya tak-seragam, seperti titik-garis kode Morse, memakai pemrograman dinamis.</p>
<h4>Keterkaitan</h4><p>Menggeneralisasi bukti 7.D ke basis alfabet k ≥ 2, sebelum membahas percepatan O(n) dan bentuk kanonik di 7.F. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) Soal 15-1; Cover &amp; Thomas, Elements of Information Theory Ed. 2 (2006) Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menambahkan simpul dummy setelah penggabungan dimulai gagal menjaga simpul berfrekuensi tertinggi tetap dangkal.</p>
</details>
<details>
<summary><h3>F. Implementasi O(n) Dual-Queue pada Frekuensi Terurut dan Canonical Huffman</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan faktor log n dari heap saat frekuensi masukan terurut dan menstandarkan tabel kode cukup dengan panjang bit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun algoritma dual-queue O(n) dan merekonstruksi Canonical Huffman dari daftar panjang bit.</p>
<h4>Poin bahasan</h4><ul><li>Jika n simbol terurut menaik di Q1, masukkan simpul internal hasil penggabungan ke antrean Q2 yang juga terurut menaik.</li><li>Setiap langkah memilih 2 elemen terkecil dari kepala Q1 dan Q2 dalam O(1), sehingga total waktu O(n).</li><li>Canonical Huffman mengurutkan simbol menurut (panjang_bit, leksikografis), lalu memberi kode inkremental (code = (code + 1) << Δlen) untuk meringkas header berkas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Dual-Queue Huffman (van Leeuwen 1976) membangun pohon Huffman dalam O(n) pada input terurut, sedangkan Canonical Huffman menyandikan kode prefiks deterministik hanya dari larik panjang kode L[1..n].</p>
<h4>Rumus &amp; prosedur</h4><p>Rekonstruksi Canonical: urutkan simbol menurut (len_i, symbol_i). Mulai code = 0, prev_len = len_0. Untuk tiap simbol i: code = (code + 1) &lt;&lt; (len_i - prev_len) (untuk i &gt; 0); kode(i) = biner sepanjang len_i dari code; prev_len = len_i.</p>
<h4>Contoh &amp; latihan</h4><p>Dari panjang kode [1, 3, 3, 3, 4, 4] pada simbol {a:1, b:3, c:3, d:3, e:4, f:4}: a(len=1) → 0. b(len=3): code=(0+1)&lt;&lt;2 = 4 (100). c(len=3): 4+1 = 5 (101). d(len=3): 5+1 = 6 (110). e(len=4): (6+1)&lt;&lt;1 = 14 (1110). f(len=4): 14+1 = 15 (1111). Cukup simpan [1,3,3,3,4,4] di header berkas untuk merekonstruksi pohon lengkap! Latihan: Simulasikan Dual-Queue Q1=[5,9,12,13,16,45] dan Q2=[] hingga seluruh simpul habis.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konstruksi O(n) dan representasi kanonik; format bit-stream DEFLATE/ZIP dibahas di Bab 8.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dengan optimasi produksi nyata untuk pohon Huffman, sebelum memasuki algoritma kompresi kamus dan penggabungan di Bab 8. Sumber: van Leeuwen (1976), Information Processing Letters 5(3); Moffat &amp; Turpin, Compression and Coding Algorithms (2002) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Memeriksa Q1.front() dan Q2.front() sekali untuk pasangan (x, y), tanpa mengecek apakah elemen kedua terbaik berasal dari antrean yang sama.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Kompresi Data Praktis dan Penggabungan Berurutan</h2></summary>
<p><strong>Catatan:</strong> Memperluas prinsip Greedy pada penggabungan tali/berkas (Optimal Merge Pattern), kompresi kamus Lempel-Ziv-Welch (LZW), RLE, serta strategi adaptif dan k-way merge eksternal.</p>
<details>
<summary><h3>A. Optimal Merge Pattern (Minimum Cost to Connect Sticks)</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan n berkas terurut (atau tali) berpasangan dengan biaya sebesar jumlah ukuran keduanya hingga tersisa satu berkas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan isomorfisme Optimal Merge Pattern dengan pohon Huffman dan menghitung biaya penggabungan minimum.</p>
<h4>Poin bahasan</h4><ul><li>Berkas i sepanjang L_i yang digabung pada kedalaman d_i dibaca atau dipindahkan d_i kali.</li><li>Biaya total tepat ∑ L_i·d_i, sama dengan fungsi objektif panjang pohon Huffman.</li><li>Gabungkan dua berkas terkecil setiap kali dengan Min-Heap dalam O(n log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Optimal Merge Pattern mencari urutan penggabungan biner berpasangan atas n berkas berukuran L_1, ..., L_n untuk meminimalkan total biaya ∑_{k=1}^{n-1} (ukuran_a + ukuran_b).</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan semua L_i ke Min-Heap Q. Selama |Q| &gt; 1: a = ExtractMin(Q), b = ExtractMin(Q); cost += a + b; Insert(Q, a + b). Total waktu O(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Empat berkas berukuran [2, 4, 3, 6]. Min-Heap awal [2, 3, 4, 6]. Gabung 2+3 = 5 (biaya=5), heap [4, 5, 6]. Gabung 4+5 = 9 (biaya=5+9=14), heap [6, 9]. Gabung 6+9 = 15 (biaya=14+15=29). Bandingkan bila menggabung dari terbesar [6+4=10, 10+3=13, 13+2=15] → 38 &gt; 29. Latihan: Hitung biaya minimum penggabungan [5, 8, 12, 14, 20].</p>
<h4>Batas Cakupan</h4><p>Fokus pada penggabungan biner berbiaya penjumlahan ukuran; Matrix-Chain memakai perkalian dimensi sehingga memerlukan Interval DP (Buku 08 Bab 12.A).</p>
<h4>Keterkaitan</h4><p>Menerapkan struktur pohon Huffman Bab 7.C ke masalah penggabungan berkas dan tali, sebelum masuk ke kompresi berbasis kamus di 8.B. Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) Bab 4; Laaksonen, Competitive Programmer's Handbook (2018) Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menggabungkan berkas berurutan dari kiri ke kanan tanpa Min-Heap atau menyamakan masalah ini dengan Matrix-Chain Multiplication.</p>
</details>
<details>
<summary><h3>B. Lempel-Ziv-Welch (LZW) sebagai Kompresi Kamus Greedy</h3></summary>
<p><strong>Catatan:</strong> Membangun kamus string dinamis melalui pencocokan frasa terpanjang secara serakah (longest match), tanpa mengirim kamus dalam berkas terkompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyimulasikan pengkodean dan pendekodean LZW serta memahami kasus tepi kode KwKwK.</p>
<h4>Poin bahasan</h4><ul><li>Kamus awal berisi semua karakter tunggal (misalnya ASCII 0..255); encoder mencari string w terpanjang yang sudah ada saat membaca input.</li><li>Jika w + c tidak ada di kamus, encoder memancarkan kode(w), mendaftarkan w + c dengan kode baru, lalu mengatur w = c.</li><li>Decoder membangun kamus yang sama secara sinkron dari aliran kode tanpa tabel eksplisit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>LZW (Welch 1984) adalah algoritma kompresi kamus berbasis LZ78 yang melakukan pemindaian Greedy atas substring terpanjang terindeks dan menerjemahkan tiap frasa ke bilangan bulat tetap/bertambah.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi kamus D. w = ''. Untuk setiap karakter c: jika w+c ∈ D maka w = w+c; selain itu keluarkan D[w], tambahkan D[w+c] = next_code++, dan set w = c. Di akhir keluarkan D[w].</p>
<h4>Contoh &amp; latihan</h4><p>Kompres string 'ABABABA' dengan kamus awal {A:0, B:1}, next=2. Baca A → w='A'. Baca B ('AB'∉D): keluarkan 0, tambah AB:2, w='B'. Baca A ('BA'∉D): keluarkan 1, tambah BA:3, w='A'. Baca B ('AB'∈D) → w='AB'; baca A ('ABA'∉D): keluarkan 2, tambah ABA:4, w='A'. Baca B ('AB'∈D) → w='AB'; baca A ('ABA'∈D) → w='ABA'. Selesai! Keluarkan D['ABA']=4. Hasil terkompresi: [0, 1, 2, 4] (4 kode dari 7 karakter). Latihan: Dekode [0, 1, 2, 4] kembali ke 'ABABABA'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme Greedy LZW; jendela geser LZ77 dan kompresi statistik BWT hanya disinggung.</p>
<h4>Keterkaitan</h4><p>Menyajikan paradigma kompresi adaptif berbasis kamus sebagai pelengkap pengkodean simbol statis 8.A, sebelum membahas RLE di 8.C. Sumber: Welch (1984), IEEE Computer 17(6); Sayood, Introduction to Data Compression Ed. 5 (2017) Bab 5.</p>
<h4>Kesalahan umum</h4><p>Decoder harus menangani kode yang belum terdaftar (pola KwKwK) dengan entry = prev + prev[0].</p>
</details>
<details>
<summary><h3>C. Run-Length Encoding (RLE) dan Batas Kompresibilitas Data</h3></summary>
<p><strong>Catatan:</strong> Mengompresi karakter identik berurutan secara Greedy dan memahami Teorema Ketakkompresian (Pigeonhole Principle).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan RLE dalam O(n) dan membuktikan tak ada algoritma lossless yang memperkecil semua input.</p>
<h4>Poin bahasan</h4><ul><li>RLE mengganti run maksimal k karakter identik dengan pasangan (k, karakter).</li><li>RLE efektif pada data berulang tinggi (citra biner, piksel latar), tetapi dapat menggandakan ukuran data acak.</li><li>Pigeonhole Principle: string biner panjang &lt; N lebih sedikit daripada string panjang ≤ N, sehingga fungsi bijektif lossless tak dapat memperpendek semua input.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Run-Length Encoding mempartisi string S menjadi jumlah minimal blok maksimal karakter seragam S = c_1^{k_1} c_2^{k_2} ... c_m^{k_m} dan menyandikannya sebagai daftar (k_i, c_i).</p>
<h4>Rumus &amp; prosedur</h4><p>Banyaknya string biner panjang &lt; L ialah ∑_{i=0}^{L-1} 2^i = 2^L - 1 &lt; 2^L. Jadi untuk setiap pengkodean lossless, jika ada berkas yang menyusut, pasti ada berkas lain yang ukurannya tetap atau bertambah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada S = 'AAAABBBCCDAA' (12 karakter), RLE menghasilkan '4A3B2C1D2A' (10 karakter, hemat 2 karakter). Sebaliknya, pada S = 'ABCDEF' (6 karakter tanpa pengulangan), RLE menghasilkan '1A1B1C1D1E1F' (12 karakter — membengkak 2× lipat!). Latihan: Buktikan mengapa RLE selalu memberi rasio kompresi terbaik pada citra scanline monokrom bergaris lebar.</p>
<h4>Batas Cakupan</h4><p>Fokus pada RLE dasar dan argumen kombinatorial Pigeonhole; kompresi lossy JPEG/MP3 di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi spektrum teknik kompresi dari LZW 8.B ke pengkodean run sederhana serta batas fundamentalnya, sebelum membandingkan varian Huffman di 8.D. Sumber: Salomon, Data Compression Ed. 4 (2007) Bab 1; Cover &amp; Thomas, Elements of Information Theory Ed. 2 (2006) Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menerapkan RLE mentah pada teks atau biner berentropi tinggi tanpa memeriksa rasio pembengkakan (expansion fallback).</p>
</details>
<details>
<summary><h3>D. Pengkodean Panjang Tetap vs Huffman Statis vs Adaptif (FGK / Vitter)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan Huffman Statis dua-lintasan dengan Huffman Adaptif satu-lintasan yang memperbarui pohon secara dinamis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menimbang overhead tabel frekuensi pada Huffman Statis terhadap kompleksitas pembaruan pohon pada Huffman Adaptif.</p>
<h4>Poin bahasan</h4><ul><li>Huffman Statis memerlukan 2 lintasan (hitung frekuensi, lalu encode) dan tabel kode di header.</li><li>Huffman Adaptif (FGK / Vitter) memerlukan 1 lintasan: pohon awal berisi simpul NYT (Not Yet Transmitted), dengan frekuensi diperbarui real-time.</li><li>Invarian Sibling Property: pohon adaptif tetap valid jika simpul terurut menurut frekuensi menaik dan pasangan saudara bersebelahan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Adaptive Huffman Coding mempertahankan pohon prefiks optimal secara inkremental sepanjang aliran data d_1..d_n dengan menukar simpul berfrekuensi sama pada tingkat tertinggi sebelum menaikkan bobotnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pesan pendek berukuran N dengan alfabet |Σ| besar, biaya total statis = B(T) + Header(Σ), sedangkan biaya adaptif tidak membayar header tetapi membayar sedikit kelebihan panjang bit di awal aliran.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan aliran streaming 'AAB' datang tanpa diketahui panjang totalnya. Pada Statis, sistem harus menunggu seluruh berkas selesai untuk menghitung f(A)=2, f(B)=1. Pada Adaptif, A pertama dikirim sebagai kode NYT + ASCII(A), bobot A menjadi 1; A kedua dikirim dengan kode pendek 1-bit ('1'), bobot A menjadi 2; lalu B dikirim lewat NYT + ASCII(B). Latihan: Kapan Huffman Statis (Canonical) lebih disukai daripada Adaptif pada berkas statis berukuran megabita?</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan konseptual statis dan adaptif serta Sibling Property; detail implementasi pointer blok Vitter tidak diuraikan penuh.</p>
<h4>Keterkaitan</h4><p>Menyandingkan metode kompresi Bab 7 dengan skenario aliran data real-time, lalu menutup Bab 8 dengan penggabungan multi-arah eksternal di 8.E. Sumber: Vitter (1987), J. ACM 34(4); Sayood, Introduction to Data Compression Ed. 5 (2017) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Huffman Adaptif tidak selalu lebih hemat bit daripada Huffman Statis; pada data panjang dengan distribusi stasioner, statis sedikit lebih hemat karena penalti awal NYT.</p>
</details>
<details>
<summary><h3>E. Penggabungan k-Way Files pada Memori Eksternal</h3></summary>
<p><strong>Catatan:</strong> Memperluas Optimal Merge Pattern dari 2-arah ke k-arah dengan k-ary Huffman untuk meminimalkan pembacaan blok disk (I/O).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang pohon penggabungan k-arah berbiaya minimum dengan menyisipkan berkas dummy berukuran 0.</p>
<h4>Poin bahasan</h4><ul><li>Dalam penyimpanan eksternal, penggabungan k run terurut sekaligus menurunkan putaran baca/tulis disk dari log_2(n) menjadi log_k(n).</li><li>Seperti Huffman k-ary (7.E), tambahkan berkas dummy berukuran 0 jika (n - 1) mod (k - 1) ≠ 0.</li><li>Setiap langkah menggabungkan k berkas terkecil dari Min-Heap dalam O(n log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>External k-Way Optimal Merge menggabungkan n run terurut menjadi satu run tunggal memakai operasi merge berderajat maksimal k untuk meminimalkan total transfer halaman disk.</p>
<h4>Rumus &amp; prosedur</h4><p>Tambahkan d = (-(n - 1)) mod (k - 1) berkas ukuran 0. Ulangi hingga heap berukuran 1: ambil k berkas terkecil, jumlahkan ukurannya ke biaya total, lalu masukkan hasil penjumlahan ke Min-Heap.</p>
<h4>Contoh &amp; latihan</h4><p>Gabung 4 berkas [10, 20, 30, 40] MB menggunakan 3-way merge (k = 3). Karena (4 - 1) mod (3 - 1) = 3 mod 2 = 1 ≠ 0, tambah 1 dummy ukuran 0 → [0, 10, 20, 30, 40]. Langkah 1: gabung 3 terkecil (0 + 10 + 20 = 30 MB). Sisa [30, 30, 40]. Langkah 2: gabung (30 + 30 + 40 = 100 MB). Total transfer disk = 30 + 100 = 130 MB (bandingkan tanpa dummy di awal: gabung [10+20+30=60], lalu [60+40=100] → 160 MB!). Latihan: Hitung total transfer untuk [5, 10, 15, 20, 25, 30] dengan k = 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penjadwalan k-way merge; detail buffer I/O dan B-Tree basis data dibahas di buku sistem basis data.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dengan menyatukan 7.E dan 8.A pada konteks berkas eksternal, sebelum memasuki algoritma Greedy pada graf (MST) di Bab 9. Sumber: Knuth, The Art of Computer Programming Vol. 3 Ed. 2 (1998) §5.4.4; Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) Bab 4.</p>
<h4>Kesalahan umum</h4><p>Tanpa berkas dummy 0 saat n tidak kongruen 1 mod (k-1), berkas terbesar terpaksa tergabung dua kali.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Properti Potongan (Cut Property) dan Fondasi Greedy pada Graf</h2></summary>
<p><strong>Catatan:</strong> Membangun fondasi matematis Minimum Spanning Tree (MST) lewat Cut Property, Cycle Property, dan kerangka Generic-MST, dengan batas tegas terhadap implementasi graf di Buku 11.</p>
<details>
<summary><h3>A. Definisi Spanning Tree dan Cut Property pada Graf Berbobot (DPV §5.1.2)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan sisi berbobot minimum yang melintasi sembarang potongan graf selalu aman bagi Minimum Spanning Tree.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memformalkan Cut Property dan membuktikannya dengan Exchange Argument satu sisi.</p>
<h4>Poin bahasan</h4><ul><li>Potongan (cut) (S, V \ S) membagi simpul V menjadi dua kelompok tak kosong.</li><li>Sisi (u, v) melintasi potongan jika u ∈ S dan v ∈ V \ S; sisi lintas dengan bobot minimum disebut ringan.</li><li>Cut Property: jika A subset dari suatu MST dan tak ada sisi A melintasi (S, V \ S), sisi ringan e yang melintasinya aman ditambahkan ke A.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk graf tak-berarah terhubung berbobot G = (V, E, w), Cut Property menjamin bahwa sisi e* = argmin_{e ∈ δ(S)} w(e) melintasi potongan (S, V \ S) yang dihormati A pasti termuat dalam suatu MST T* ⊇ A.</p>
<h4>Rumus &amp; prosedur</h4><p>Bukti pertukaran: andaikan T adalah MST yang memuat A namun tidak memuat e*. Penambahan e* ke T membentuk tepat satu siklus C. Karena e* melintasi (S, V \ S), siklus C wajib memiliki minimal satu sisi lain e' ≠ e* yang juga melintasi (S, V \ S). Karena w(e*) ≤ w(e'), T' = (T \ {e'}) ∪ {e*} tetap pohon rentang dengan w(T') ≤ w(T).</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul {A, B, C, D}, potongan S = {A, B} dan V\S = {C, D}. Sisi lintas potongan: (A, C)=4, (B, C)=2, (B, D)=5. Sisi ringan melintasi potongan adalah (B, C) berbobot 2. Andaikan suatu pohon rentang memakai (A, C)=4 tanpa (B, C); menukar (A, C) dengan (B, C) mempertahankan konektivitas sekaligus menghemat biaya 4 - 2 = 2! Latihan: Jika ada dua sisi lintas potongan berbobot sama-sama 2, apakah keduanya bisa berada di MST yang sama?</p>
<h4>Batas Cakupan</h4><p>Fokus pada Cut Property untuk MST tak-berarah; implementasi Kruskal/Prim lengkap ada di Buku 11.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 dengan fondasi Greedy pada graf menurut DPV §5.1.2 dan K&amp;T §4.5, lalu dikontraskan dengan sifat siklus di 9.B. Sumber: Dasgupta dkk., Algorithms (2008) §5.1.2; Kleinberg &amp; Tardos, Algorithm Design (2005) §4.5.</p>
<h4>Kesalahan umum</h4><p>Cut Property hanya berlaku pada potongan yang menghormati A; jika sisi A melintasinya, penambahan dapat membentuk siklus.</p>
</details>
<details>
<summary><h3>B. Cycle Property: Sisi Terberat pada Siklus Tak Pernah di MST Unik</h3></summary>
<p><strong>Catatan:</strong> Memakai dualitas potongan-siklus untuk membuktikan sisi termahal pada sembarang siklus aman dibuang, sebagai dasar Reverse-Delete.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan Cycle Property dan menggunakannya merancang algoritma Reverse-Delete MST.</p>
<h4>Poin bahasan</h4><ul><li>Cycle Property: jika semua bobot sisi berbeda, sisi terberat e_max pada siklus C tidak termasuk MST mana pun.</li><li>Bukti pertukaran: jika T memuat e_max, penghapusannya membagi T menjadi (S, V \ S); siklus C memiliki sisi lain f ∈ C \ {e_max} yang melintasi potongan dengan w(f) &lt; w(e_max).</li><li>Mengganti e_max dengan f menghasilkan pohon rentang T' = (T \ {e_max}) ∪ {f} yang lebih murah.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cycle Property menyatakan bahwa untuk setiap siklus sederhana C dalam graf berbobot G, terdapat suatu MST yang tidak memuat sisi berbobot maksimum e_max ∈ C (dan jika bobot unik, tidak ada MST yang memuat e_max).</p>
<h4>Rumus &amp; prosedur</h4><p>Algoritma Reverse-Delete: urutkan sisi menurut w(e) menurun; untuk setiap sisi e, hapus e dari G jika penghapusan tidak memutus konektivitas G. Sisa sisi membentuk MST.</p>
<h4>Contoh &amp; latihan</h4><p>Siklus 3 simpul A-B(2), B-C(3), C-A(5). Sisi terberat pada siklus ini adalah (C, A) berbobot 5. Jika suatu pohon rentang memakai (C, A)=5 dan (A, B)=2 (total 7), membuang (C, A) lalu menggantinya dengan (B, C)=3 menurunkan total bobot menjadi 2 + 3 = 5. Oleh karena itu sisi (C, A)=5 pasti dibuang oleh Reverse-Delete! Latihan: Mengapa syarat bobot berbeda diperlukan agar tidak ada MST mana pun yang memuat e_max?</p>
<h4>Batas Cakupan</h4><p>Fokus pada teori Cycle Property dan konsep Reverse-Delete; pengujian Dynamic Connectivity cepat tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menyandingkan dualitas siklus terhadap Cut Property 9.A menurut K&amp;T §4.5, sebelum merangkum keduanya ke dalam Generic-MST di 9.C. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.5; Tarjan, Data Structures and Network Algorithms (1983) Bab 6.</p>
<h4>Kesalahan umum</h4><p>Membuang sisi terberat tanpa memastikan sisi itu berada pada siklus; menghapus bridge memutus graf.</p>
</details>
<details>
<summary><h3>C. Kerangka Umum Generic-MST dan Konsep Safe Edge (CLRS §21.1)</h3></summary>
<p><strong>Catatan:</strong> Menyatukan Kruskal, Prim, dan Borůvka dalam satu invarian loop berbasis himpunan sisi aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca pseudokode Generic-MST dan membuktikan Kruskal serta Prim berbeda dalam pemilihan Safe Edge saja.</p>
<h4>Poin bahasan</h4><ul><li>Invarian loop: sebelum tiap iterasi, A subset dari suatu Minimum Spanning Tree.</li><li>Sisi (u, v) aman bagi A jika A ∪ {(u, v)} tetap subset dari suatu MST.</li><li>Teorema 21.1 (CLRS): pada potongan (S, V \ S) yang menghormati A, sisi ringan lintas potongan adalah Safe Edge.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Generic-MST menumbuhkan hutan asiklik A dari ∅ hingga menjadi pohon rentang penuh (|A| = |V| - 1) dengan menambahkan tepat satu Safe Edge pada setiap iterasi.</p>
<h4>Rumus &amp; prosedur</h4><p>A ← ∅; selama A belum membentuk spanning tree: temukan sisi (u, v) yang aman bagi A; A ← A ∪ {(u, v)}; kembalikan A.</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf 4 simpul dengan A = {(A, B)} berbobot 1: dua potongan yang menghormati A adalah S_1 = {A, B} dan S_2 = {C}. Prim memilih potongan S_1 (komponen yang tumbuh dari akar) sehingga mengambil sisi ringan keluar dari {A, B}; Kruskal memilih potongan di antara komponen-komponen hutan A yang ujungnya dihubungkan oleh sisi global teringan berikutnya. Keduanya memelihara invarian A ⊆ T* yang sama! Latihan: Berapa banyak iterasi tepat yang dijalankan loop Generic-MST untuk graf terhubung berorde |V| = 100?</p>
<h4>Batas Cakupan</h4><p>Fokus pada unifikasi Safe Edge CLRS §21.1; struktur data dan bukti kompleksitas dibahas di Bab 10 dan Buku 11.</p>
<h4>Keterkaitan</h4><p>Menyatukan 9.A dan 9.B ke dalam abstraksi CLRS §21.1, lalu memperjelas batas wewenang terhadap Buku 11 di 9.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §21.1; Dasgupta dkk., Algorithms (2008) §5.1.</p>
<h4>Kesalahan umum</h4><p>Graf dengan sisi berbobot sama dapat memiliki beberapa MST; Generic-MST tetap benar.</p>
</details>
<details>
<summary><h3>D. Pemisahan Konsep Greedy MST (Buku 09) vs Rekayasa Graf Lengkap (Buku 11)</h3></summary>
<p><strong>Catatan:</strong> Menjaga fokus Buku 09 pada prinsip pilihan Greedy dan bukti Cut/Cycle Property, sementara rekayasa graf lanjut tetap di Buku 11.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan desain Greedy (mengapa aman) dari rekayasa struktur data graf (cara mencapai waktu optimal).</p>
<h4>Poin bahasan</h4><ul><li>Buku 09 (Paradigma Greedy): bukti pilihan lokal MST lewat Cut/Cycle Property, Matroid Grafis, dan aplikasi Clustering.</li><li>Buku 11 (Algoritma Graf): representasi graf (Adjacency List/CSR), BFS/DFS, Topological Sort, SCC, Fibonacci Heap, Disjoint Set Union (Union-by-Rank & Path Compression), dan Max-Flow/Min-Cut.</li><li>Pembagian ini menghindari pengulangan implementasi tingkat lanjut antar-buku dalam Rumpun Desain dan Analisis Algoritma.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemisahan wewenang antara Buku 09 dan Buku 11 menempatkan pembuktian sifat pilihan lokal rakus pada graf di Buku 09, sementara optimasi struktur data dan aliran jaringan di Buku 11.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan pembagian: bukti kebenaran (Cut Property, Rado-Edmonds, Exchange Argument) ∈ Buku 09; analisis kompleksitas α(V) Union-Find (CLRS §19.4) dan aliran jaringan (CLRS §24) ∈ Buku 11.</p>
<h4>Contoh &amp; latihan</h4><p>Saat membahas Kruskal pada Bab 10.A, Buku 09 menekankan mengapa mengurutkan sisi menurut bobot lalu menghindari siklus selalu aman oleh Cut Property (dan Graphic Matroid di Bab 14.B), menggunakan cek siklus konseptual Union-Find tanpa menurunkan fungsi Ackermann terbalik α(V) yang dibahas tuntas di Buku 11. Latihan: Kelompokkan topik berikut ke Buku 09 vs Buku 11: (a) Bukti Cut Property; (b) Tarjan SCC; (c) Dinic Max-Flow; (d) Single-Linkage Clustering.</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas arsitektur antar-buku; implementasi lengkap Union-Find dan Max-Flow ada di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menjelaskan garis pembatas terhadap Buku 11 setelah abstraksi 9.C, sebelum mempelajari properti Bottleneck Spanning Tree di 9.E. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §19.4 &amp; §21.1; Kleinberg &amp; Tardos, Algorithm Design (2005) §4.5–§4.6.</p>
<h4>Kesalahan umum</h4><p>Analisis amortisasi fungsi Ackermann Union-Find berbeda dari bukti kebenaran Greedy MST.</p>
</details>
<details>
<summary><h3>E. Hubungan Greedy MST dengan Bottleneck Spanning Tree</h3></summary>
<p><strong>Catatan:</strong> Membuktikan setiap Minimum Spanning Tree meminimalkan bobot sisi maksimum (bottleneck) di antara semua pohon rentang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan MST ⇒ MBST dan memberi contoh penyangkal bahwa MBST ⇒ MST tidak selalu berlaku.</p>
<h4>Poin bahasan</h4><ul><li>Minimum Bottleneck Spanning Tree (MBST) meminimalkan max_{e ∈ T} w(e), bukan ∑_{e ∈ T} w(e).</li><li>MST ⇒ MBST: jika T' memiliki sisi terberat lebih kecil dari e_max pada MST T, semua sisi T' lebih ringan daripada sisi lintas potongan setelah e_max dihapus, bertentangan dengan Cut Property.</li><li>MBST belum tentu MST: sisi non-bottleneck dapat lebih mahal selama bobotnya ≤ w(e_max).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bottleneck Spanning Tree adalah pohon rentang T yang meminimalkan nilai sisi terbesarnya B(T) = max_{e ∈ T} w(e) di antara semua pohon rentang graf G.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk sembarang MST T*: max_{e ∈ T*} w(e) = min_{T} max_{e ∈ T} w(e). Namun ∑_{e ∈ T_MBST} w(e) ≥ ∑_{e ∈ T*} w(e).</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul dengan sisi: (A,B)=1, (B,C)=1, (C,D)=5, (A,D)=5, (B,D)=5, (A,C)=4. MST mengambil (A,B)=1, (B,C)=1, (C,D)=5 dengan total bobot 7 dan bottleneck 5. Pohon rentang lain mengambil (A,C)=4, (B,C)=1, (C,D)=5 punya bottleneck sama-sama 5 (jadi sah sebagai MBST!), tetapi total bobotnya 4+1+5 = 10 &gt; 7 sehingga bukan MST! Latihan: Mengapa algoritma pencarian MBST sebenarnya dapat berjalan dalam O(V + E) memakai median-finding + DFS tanpa mengurutkan semua sisi?</p>
<h4>Batas Cakupan</h4><p>Fokus pada relasi teoretis MST dan MBST; algoritma linear O(V + E) Camerini (1978) untuk MBST hanya dirujuk secara konseptual.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dengan aplikasi langsung Cut Property 9.A pada optimasi min-max, sebelum membedah Kruskal, Prim, dan Borůvka di Bab 10. Sumber: Camerini (1978), Information Processing Letters 7(1); Kleinberg &amp; Tardos, Algorithm Design (2005) Bab 4 Soal.</p>
<h4>Kesalahan umum</h4><p>Sisi maksimum yang sama dengan MST tidak menjamin pohon rentang memiliki total bobot minimum.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Algoritma Kruskal, Prim, dan Clustering Berbasis MST</h2></summary>
<p><strong>Catatan:</strong> Membahas tiga algoritma Greedy pembangun MST (Kruskal, Prim, Borůvka) beserta dua perluasan langsungnya: Single-Linkage k-Clustering dan Minimum-Cost Arborescence.</p>
<details>
<summary><h3>A. Algoritma Kruskal: Urut Sisi dan Deteksi Siklus (CLRS §21.2)</h3></summary>
<p><strong>Catatan:</strong> Membangun MST global dengan mengurutkan sisi dari bobot terkecil dan menerima sisi yang menghubungkan dua komponen berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyimulasikan Kruskal dan memverifikasi keamanannya melalui Cut Property.</p>
<h4>Poin bahasan</h4><ul><li>Urutkan E sisi menurut bobot menaik dalam O(E log E).</li><li>Untuk tiap sisi (u, v), jika Find(u) ≠ Find(v), tambahkan ke MST dan lakukan Union(u, v).</li><li>Keamanan (u, v): saat diperiksa, komponen u membentuk sisi S dari potongan (S, V \ S), sehingga (u, v) sisi teringan lintas potongan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Kruskal (1956) menumbuhkan hutan himpunan sisi aman A dalam O(E log E) dengan memproses sisi berbobot terurut menaik dan menolak sisi yang ujungnya sudah satu komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan E menurut w menaik. Untuk tiap (u, v) ∈ E: jika Find(u) ≠ Find(v) maka A ← A ∪ {(u, v)}, Union(u, v); hentikan saat |A| == |V| - 1.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul {A,B,C,D} dengan sisi: A-B(1), B-C(2), A-C(3), C-D(4), B-D(5). Urut bobot: (1) A-B(1) → terima, komponen {A,B},{C},{D}. (2) B-C(2) → terima, {A,B,C},{D}. (3) A-C(3) → A dan C satu komponen, TOLAK (siklus)! (4) C-D(4) → terima, {A,B,C,D} (3 sisi tercapai, selesai). Total bobot MST = 1 + 2 + 4 = 7. Latihan: Simulasikan Kruskal jika bobot A-C diubah menjadi 2 dan B-C menjadi 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada logika Greedy Kruskal dan bukti Cut Property; Union-Find dibahas mendalam di Buku 11.</p>
<h4>Keterkaitan</h4><p>Mengonkritkan kerangka Generic-MST 9.C ke algoritma berbasis sisi, lalu dibandingkan dengan algoritma berbasis simpul (Prim) pada 10.B. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §21.2; Kruskal (1956), Proc. AMS 7(1).</p>
<h4>Kesalahan umum</h4><p>Tidak memeriksa Find(u) ≠ Find(v) sebelum Union, atau berhenti sebelum |A| = |V| - 1 pada graf jarang.</p>
</details>
<details>
<summary><h3>B. Algoritma Prim: Ekspansi Simpul Terdekat dari Akar</h3></summary>
<p><strong>Catatan:</strong> Menumbuhkan satu pohon dari akar r dengan menambahkan simpul luar melalui sisi terpendek ke pohon saat ini.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pertumbuhan pohon tunggal Prim dari hutan Kruskal dan memilihnya berdasarkan kepadatan graf.</p>
<h4>Poin bahasan</h4><ul><li>Pohon A selalu terhubung, dimulai dari akar r, dan bertambah satu simpul per langkah.</li><li>Potongan (V_A, V \ V_A) menghubungkan simpul luar melalui sisi ringan, yaitu sisi dengan key[v] minimum.</li><li>Binary Min-Heap memberi O(E log V); pada graf padat (E ≈ V²), array O(V²) atau Fibonacci Heap O(E + V log V) dapat mengungguli Kruskal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Prim (1957; Jarník 1930) mempertahankan satu komponen pohon tunggal T dan pada setiap langkah menambahkan sisi berbobot minimum antara V(T) dan V \ V(T).</p>
<h4>Rumus &amp; prosedur</h4><p>key[r]=0, key[v]=∞ (v≠r). Selama Min-Heap Q tak kosong: u = ExtractMin(Q); untuk tiap tetangga v ∈ Adj[u]: jika v ∈ Q dan w(u, v) &lt; key[v] maka parent[v]=u, key[v]=w(u, v).</p>
<h4>Contoh &amp; latihan</h4><p>Graf sama dari 10.A (A-B:1, B-C:2, A-C:3, C-D:4, B-D:5), mulai akar A: key=[A:0, B:∞, C:∞, D:∞]. Ekstrak A: perbarui B=1, C=3. Ekstrak B(1): perbarui C=min(3,2)=2, D=5. Ekstrak C(2): perbarui D=min(5,4)=4. Ekstrak D(4): selesai! Sisi terpilih: A-B(1), B-C(2), C-D(4) berjumlah total 7. Latihan: Mengapa syarat 'v ∈ Q' wajib diperiksa sebelum memperbarui key[v] pada Prim?</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme Greedy Prim serta pemilihan graf padat atau jarang; decrease-key Fibonacci Heap dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menyandingkan pendekatan berpusat simpul terhadap Kruskal 10.A, lalu diperluas ke algoritma paralel Borůvka pada 10.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §21.2; Dasgupta dkk., Algorithms (2008) §5.1.5.</p>
<h4>Kesalahan umum</h4><p>Prim membandingkan bobot sisi tunggal w(u, v), bukan jarak kumulatif d[u] + w(u, v) seperti Dijkstra.</p>
</details>
<details>
<summary><h3>C. Algoritma Borůvka (Sollin) untuk Paralelisasi MST</h3></summary>
<p><strong>Catatan:</strong> Memilih serentak sisi teringan keluar dari tiap komponen hingga semua menyatu dalam O(log V) fase.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan kontraksi Borůvka, membuktikan waktu O(E log V), dan menjelaskan kesesuaiannya untuk komputasi paralel.</p>
<h4>Poin bahasan</h4><ul><li>Pada tiap fase, setiap komponen terhubung memilih secara independen satu sisi termurah yang keluar.</li><li>Tie-breaking konsisten, misalnya menurut indeks sisi, mencegah siklus saat bobot sisi sama.</li><li>Setiap fase menggabungkan minimal sepasang komponen, sehingga jumlahnya turun minimal setengah dan fase paling banyak ⌈log_2 V⌉.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Borůvka (1926) membangun MST melalui putaran serentak di mana tiap komponen menambahkan sisi keluar teringan menuju komponen lain, berjalan dalam O(E log V).</p>
<h4>Rumus &amp; prosedur</h4><p>Selama jumlah komponen &gt; 1: untuk tiap komponen C_k cari e_k = argmin_{e ∈ δ(C_k)} w(e) (dengan tie-break indeks sisi); tambahkan seluruh e_k ke MST dan gabungkan komponen yang terhubung. Jumlah putaran ≤ ⌊log_2 |V|⌋.</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul (1, 2, 3, 4) dengan sisi: (1,2)=1, (3,4)=2, (2,3)=3, (1,4)=4. Fase 1: tiap simpul adalah komponen tunggal. Komp {1} pilih (1,2)=1; komp {2} pilih (1,2)=1; komp {3} pilih (3,4)=2; komp {4} pilih (3,4)=2. Setelah penggabungan tersisa 2 komponen: {1,2} dan {3,4}. Fase 2: komp {1,2} pilih sisi keluar termurah (2,3)=3; komp {3,4} juga pilih (2,3)=3. Menyatu menjadi 1 komponen! Total MST = 1 + 2 + 3 = 6 dalam 2 fase. Latihan: Beri contoh 3 simpul berbobot sama (1, 1, 1) di mana tanpa tie-breaking akan terbentuk siklus pada Fase 1.</p>
<h4>Batas Cakupan</h4><p>Fokus pada fase paralel Borůvka; MST teracak linear O(V+E) Karger-Klein-Tarjan di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Melengkapi trio algoritma MST klasik bersama 10.A–B, sebelum menerapkan Kruskal pada klasterisasi data di 10.D. Sumber: Borůvka (1926); Nešetřil dkk. (2001), Discrete Mathematics 233.</p>
<h4>Kesalahan umum</h4><p>Tanpa tie-breaking unik, komponen A dapat memilih B, B memilih C, dan C memilih A sehingga terbentuk siklus.</p>
</details>
<details>
<summary><h3>D. Single-Linkage k-Clustering via Kruskal (Maksimasi Spacing, K&T §4.7)</h3></summary>
<p><strong>Catatan:</strong> Menghentikan Kruskal saat tersisa k komponen untuk memaksimalkan jarak pemisah antarklaster.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan penghentian Kruskal pada k komponen menghasilkan klaster dengan spacing maksimum.</p>
<h4>Poin bahasan</h4><ul><li>Spacing k-partisi adalah jarak minimum d(p_i, p_j) antara titik di klaster berbeda.</li><li>Jalankan Kruskal pada graf lengkap berbobot d(p_i, p_j) hingga tersisa k komponen; ini setara menghapus k - 1 sisi terpanjang dari MST.</li><li>Partisi k lain pasti memotong sisi MST pilihan Kruskal, sehingga spacing-nya ≤ sisi ke-(n - k + 1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Single-Linkage k-Clustering mempartisi n objek berjarak metrik d(u, v) menjadi k klaster C_1, ..., C_k yang memaksimalkan spacing(C) = min_{u ∈ C_a, v ∈ C_b, a ≠ b} d(u, v).</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan Kruskal hingga |A| = n - k (atau bangun MST penuh lalu buang k - 1 sisi terberat). Spacing optimal tepat sama dengan bobot sisi ke-(n - k + 1) yang akan dipilih Kruskal berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Lima titik pada garis: p1=1, p2=2, p3=6, p4=7, p5=15, cari k = 2 klaster. Jarak berurutan terkecil: (p1,p2)=1, (p3,p4)=1, (p2,p3)=4, (p4,p5)=8. Kruskal (berhenti di n-k = 3 sisi): ambil (p1,p2)=1, (p3,p4)=1, (p2,p3)=4! Tersisa 2 komponen: {p1, p2, p3, p4} dan {p5} dengan spacing = 8 (jarak p4 ke p5). Untuk k = 3 klaster, cukup 2 sisi → {p1,p2}, {p3,p4}, {p5} dengan spacing = 4! Latihan: Buktikan mengapa tidak ada 2-clustering atas 5 titik itu yang memiliki spacing &gt; 8.</p>
<h4>Batas Cakupan</h4><p>Fokus pada klasterisasi berbasis MST (single-linkage); k-Means (NP-hard) dan k-Medians tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menunjukkan aplikasi tak terduga Kruskal 10.A pada pembelajaran tak-terawasi sesuai K&amp;T §4.7, lalu menutup Bab 10 dengan versi berarah MST di 10.E. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.7; Dasgupta dkk., Algorithms (2008) §5.1.</p>
<h4>Kesalahan umum</h4><p>Single-Linkage k-Clustering bukan k-Means: yang pertama memaksimalkan jarak antarklaster, sedangkan yang kedua meminimalkan jarak kuadrat ke centroid.</p>
</details>
<details>
<summary><h3>E. Minimum-Cost Arborescence: Konsep Chu-Liu/Edmonds untuk Graf Berarah (K&amp;T §4.9)</h3></summary>
<p><strong>Catatan:</strong> Memperluas MST ke graf berarah berakar (Directed MST) dengan mengurangi sisi masuk minimum tiap simpul dan mengontraksi siklus berbiaya nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan kegagalan langsung Kruskal/Prim pada graf berarah dan menyimulasikan satu tahap kontraksi Chu-Liu/Edmonds.</p>
<h4>Poin bahasan</h4><ul><li>Pada arborescence berakar r, setiap v ≠ r memiliki tepat satu sisi masuk (in-degree = 1) dan tidak ada siklus.</li><li>Awalnya, untuk tiap v ≠ r pilih sisi masuk termurah y_v = min_{(u, v)} w(u, v), lalu kurangi w'(u, v) = w(u, v) - y_v.</li><li>Jika sisi berbobot nol tidak membentuk siklus, hasilnya optimal; jika ada siklus berarah C, kontraksikan C menjadi simpul super dan ulangi secara rekursif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Minimum-Cost Arborescence pada graf berarah G = (V, E) berakar r mencari subgraf berarah T mencakup seluruh V di mana setiap v ≠ r dapat dicapai dari r dengan total bobot minimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Transformasi bobot: y_v = min_{e=(u,v)} w(e) untuk v ≠ r; w'(u, v) = w(u, v) - y_v mempertahankan selisih biaya antar semua arborescence, lalu kontraksi siklus nol C menurunkan |V| minimal 1 per rekursi.</p>
<h4>Contoh &amp; latihan</h4><p>Graf berarah berakar r=0, simpul {1, 2}, sisi: 0→1(10), 0→2(10), 1→2(1), 2→1(2). Pilih sisi masuk termurah tiap simpul ≠ 0: untuk 1 pilih 2→1(2), untuk 2 pilih 1→2(1). Keduanya membentuk siklus 1↔2! Kurangkan bobot masuk: y_1=2, y_2=1 → w'(0→1)=8, w'(0→2)=9, w'(1→2)=0, w'(2→1)=0. Kontraksi {1,2} menjadi simpul S: sisi termurah masuk S adalah 0→1(w'=8). Ekspansi ulang: ambil 0→1(10) dan 1→2(1) → total biaya = 11! Latihan: Mengapa Prim langsung pada graf di atas bisa terjebak atau gagal?</p>
<h4>Batas Cakupan</h4><p>Fokus pada gagasan utama multi-fase Chu-Liu/Edmonds; implementasi efisien O(E log V) dengan Skew Heap di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dengan generalisasi MST berarah K&amp;T §4.9, sebelum mengkaji algoritma jalur terpendek Greedy (Dijkstra) di Bab 11. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.9; Edmonds (1967), J. Res. NBS 71B(4).</p>
<h4>Kesalahan umum</h4><p>Memilih sisi masuk termurah tiap simpul tanpa memeriksa dan mengontraksi siklus berarah yang terbentuk.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Jalur Terpendek Greedy vs DP dan Batas Wewenang Graf</h2></summary>
<p><strong>Catatan:</strong> Membedah prinsip pilihan Greedy pada algoritma Dijkstra, alasan kegagalannya pada bobot negatif (kontras Bellman-Ford Buku 08), spesialisasi antrean 0-1 BFS/Dial, serta batas tegas dengan Buku 11.</p>
<details>
<summary><h3>A. Prinsip Pilihan Greedy pada Algoritma Dijkstra (K&amp;T §4.4)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bahwa memilih simpul belum-final dengan d[u] terkecil aman jika semua bobot sisi tak-negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan invarian d[u] = δ(s, u) saat u diekstrak dari antrean prioritas pada graf berbobot w ≥ 0.</p>
<h4>Poin bahasan</h4><ul><li>Dijkstra memelihara himpunan simpul final S dengan jarak eksak yang terkunci.</li><li>Tiap langkah memilih u ∉ S dengan d[u] minimum.</li><li>Keamanan: jalur lain dari s ke u yang keluar dari S melalui x ∉ S sudah berjarak d[x] ≥ d[u]; sisa jalur berbobot ≥ 0, sehingga tak lebih pendek dari d[u].</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Dijkstra (1959) menyelesaikan Single-Source Shortest Paths pada graf berarah/tak-berarah dengan bobot w(e) ≥ 0 melalui relaksasi Greedy dalam urutan jarak non-menurun dari sumber s.</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi d[s]=0, d[v]=∞ (v≠s). Selama Q tak kosong: u = ExtractMin(Q); untuk tiap (u, v): jika d[u] + w(u, v) &lt; d[v] maka d[v] = d[u] + w(u, v). Kompleksitas O((V + E) log V) memakai Binary Heap.</p>
<h4>Contoh &amp; latihan</h4><p>Graf berarah dari S: S→A(4), S→B(2), B→A(1), A→C(3), B→C(6). Awal d=[S:0, A:∞, B:∞, C:∞]. Ekstrak S(0): d[A]=4, d[B]=2. Ekstrak B(2) (terkecil!): relaksasi B→A memberi d[A]=min(4, 2+1)=3, B→C memberi d[C]=8. Ekstrak A(3): relaksasi A→C memberi d[C]=min(8, 3+3)=6. Ekstrak C(6): selesai! Jarak akhir [0, 3, 2, 6]. Latihan: Buktikan mengapa simpul yang sudah diekstrak tidak pernah perlu dimasukkan lagi ke Q saat w ≥ 0.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bukti pilihan Greedy Dijkstra menurut K&T §4.4; rekayasa implementasi graf lanjut dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 dengan memandang Dijkstra sebagai algoritma Greedy berbasis invarian himpunan S, lalu langsung menguji batas bobot negatifnya di 11.B. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.4; Dasgupta dkk., Algorithms (2008) §4.4.</p>
<h4>Kesalahan umum</h4><p>Dijkstra tidak berlaku pada sisi berjarak negatif; membuka kembali simpul final juga merusak batas O((V+E) log V).</p>
</details>
<details>
<summary><h3>B. Mengapa Pilihan Lokal Dijkstra Gagal pada Sisi Negatif (Kontras Buku 08)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan runtuhnya asumsi monotonitas jalur akibat sisi negatif dan membandingkannya dengan Bellman-Ford DP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun graf 3-simpul yang menggagalkan Dijkstra dan menjelaskan perlunya DP berlapis (Buku 08 Bab 16.B).</p>
<h4>Poin bahasan</h4><ul><li>Asumsi Dijkstra: penambahan sisi di ujung jalur tak memperpendek jarak (w(e) ≥ 0).</li><li>Jika w(e) &lt; 0, v yang dikunci 'final' mungkin memiliki jalur memutar yang lebih pendek.</li><li>Membuka kembali simpul final (seperti SPFA) merusak jaminan waktu polinomial heap atau memerlukan relaksasi DP O(VE) ala Bellman-Ford.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kegagalan Dijkstra pada sisi negatif terjadi ketika suatu simpul u ∈ S telah ditetapkan final dengan nilai d[u], padahal terdapat jalur s ⇝ x → u dengan d[x] ≥ d[u] dan w(x, u) &lt; 0 sehingga d[x] + w(x, u) &lt; d[u].</p>
<h4>Rumus &amp; prosedur</h4><p>Kontra-contoh minimal 3 simpul {S, A, B}: d[S]=0; w(S, B)=2, w(S, A)=5, w(A, B)=-4. Dijkstra mengunci B pada jarak 2 sebelum mengekstrak A pada jarak 5; padahal δ(S, B) = 5 + (-4) = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf 3 simpul S→B(2), S→A(5), A→B(-4): Langkah 1 ekstrak S(0) → d[B]=2, d[A]=5. Langkah 2 ekstrak B(2) → B ditandai FINAL dengan d[B]=2! Langkah 3 ekstrak A(5) → meskipun 5 + (-4) = 1 &lt; 2, Dijkstra standar mengabaikan B karena B sudah final (atau bila diizinkan memperbarui, graf berantai berlian dapat memicu waktu eksponensial!). Bellman-Ford (Buku 08 Bab 16.B) dengan aman menghasilkan d[B]=1. Latihan: Rancang graf 4 simpul di mana membolehkan re-insert pada Dijkstra tetap memberi hasil benar namun lambat jika diulang dalam rantai.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kontras Greedy dan DP untuk bobot negatif; Bellman-Ford serta deteksi siklus negatif dibahas di Buku 08 Bab 16.B–C.</p>
<h4>Keterkaitan</h4><p>Menyambung perbandingan paradigma dengan Buku 08 Bab 16.E setelah membuktikan kasus positif 11.A, sebelum membahas pertidaksamaan segitiga di 11.C. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.1 &amp; §22.3; Dasgupta dkk., Algorithms (2008) §4.6.</p>
<h4>Kesalahan umum</h4><p>Menambah konstanta positif C ke semua sisi agar bobot negatif hilang mengubah bobot jalur dengan jumlah sisi berbeda secara tak proporsional.</p>
</details>
<details>
<summary><h3>C. Invarian Relaksasi dan Pertidaksamaan Segitiga (Triangle Inequality)</h3></summary>
<p><strong>Catatan:</strong> Memformalkan optimalitas jalur terpendek melalui relaksasi sisi dan pertidaksamaan segitiga δ(s, v) ≤ δ(s, u) + w(u, v).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat Upper-Bound dan Convergence dalam prosedur relaksasi jalur terpendek.</p>
<h4>Poin bahasan</h4><ul><li>Upper-Bound Property: selama eksekusi d[v] ≥ δ(s, v), dan setelah d[v] = δ(s, v), nilainya tak berubah.</li><li>Triangle Inequality: setiap sisi (u, v) ∈ E memenuhi δ(s, v) ≤ δ(s, u) + w(u, v).</li><li>Dijkstra memfinalisasi saat relaksasi semua sisi keluar dari S memenuhi kondisi optimalitas global.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Operasi relaksasi pada sisi (u, v) menguji apakah jarak terpendek ke v yang ditemukan sejauh ini dapat diperbaiki lewat u dengan membandingkan d[v] terhadap d[u] + w(u, v).</p>
<h4>Rumus &amp; prosedur</h4><p>Invarian: ∀v ∈ V, d[v] ≥ δ(s, v). Kondisi berhenti optimal (no-path-shortening): ∀(u, v) ∈ E, d[v] ≤ d[u] + w(u, v).</p>
<h4>Contoh &amp; latihan</h4><p>Jika diketahui δ(S, A) = 3, δ(S, C) = 6, dan terdapat sisi (A, C) berbobot 2, maka pertidaksamaan segitiga dilanggar (6 &gt; 3 + 2 = 5), bukti bahwa nilai 6 bukanlah jarak terpendek sejati dan sisi (A, C) wajib direlaksasi menjadi d[C] = 5! Setelah d[C] = 5, seluruh sisi memenuhi d[v] ≤ d[u] + w(u, v). Latihan: Sebutkan kapan suatu simpul v tetap memiliki d[v] = ∞ setelah algoritma selesai.</p>
<h4>Batas Cakupan</h4><p>Fokus pada properti aljabar relaksasi; konstruksi lengkap Shortest-Path Tree dan jalur Johnson dibahas di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menjelaskan fondasi formal relaksasi di balik 11.A–B, yang dimanfaatkan oleh struktur antrean spesialisasi pada 11.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §22.0 &amp; §22.3; Kleinberg &amp; Tardos, Algorithm Design (2005) §4.4.</p>
<h4>Kesalahan umum</h4><p>Jarak terpendek Dijkstra tidak selalu unik; beberapa jalur dapat memiliki total bobot minimum yang sama.</p>
</details>
<details>
<summary><h3>D. Dial's Algorithm dan 0-1 BFS sebagai Spesialisasi Antrean Greedy</h3></summary>
<p><strong>Catatan:</strong> Menghilangkan faktor log V pada Dijkstra untuk bobot {0, 1} dengan Deque O(V + E), atau bilangan bulat kecil [0..C] dengan Bucket.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan 0-1 BFS dengan Deque dan menjelaskan penggantian Min-Heap oleh bucket array pada Dial's Algorithm.</p>
<h4>Poin bahasan</h4><ul><li>0-1 BFS: untuk bobot {0, 1}, Deque tetap terurut dengan push_front saat w = 0 dan push_back saat w = 1, dalam O(V + E).</li><li>Dial's Algorithm: untuk bobot bulat non-negatif ≤ C, gunakan bucket berukuran C·V + 1 (atau melingkar C + 1) dan geser pointer jarak monoton.</li><li>Keduanya mempertahankan pilihan Greedy jarak terkecil tanpa biaya O(log V) dari heap.</li></ul>
<h4>Definisi &amp; notasi</h4><p>0-1 BFS adalah spesialisasi algoritma Dijkstra pada graf berbobot {0, 1} yang mengganti Min-Heap dengan double-ended queue (deque) untuk mencapai kompleksitas linear O(V + E).</p>
<h4>Rumus &amp; prosedur</h4><p>Pada 0-1 BFS: saat relaksasi (u, v) berhasil (d[u] + w &lt; d[v]), perbarui d[v] = d[u] + w; jika w == 0 lakukan deque.push_front(v), jika w == 1 lakukan deque.push_back(v). Pada Dial: waktu O(V·C + E).</p>
<h4>Contoh &amp; latihan</h4><p>Graf 4 simpul S→A(0), S→B(1), A→C(1), B→C(0) mencari jarak dari S: mulai deque=[S], d[S]=0. Pop S(0): w(S,A)=0 → push_front(A), d[A]=0; w(S,B)=1 → push_back(B), d[B]=1; deque kini [A(0), B(1)]. Pop A(0): w(A,C)=1 → push_back(C), d[C]=1; deque [B(1), C(1)]. Pop B(1): B→C(0) memberi 1+0=1 tidak memperbaiki d[C]. Hasil [0, 0, 1, 1] dalam waktu linear O(V+E)! Latihan: Mengapa deque pada 0-1 BFS selalu memuat paling banyak dua nilai jarak berbeda (d dan d+1) sekaligus?</p>
<h4>Batas Cakupan</h4><p>Fokus pada antrean Greedy khusus bobot diskret kecil; graf umum dengan jarak besar tetap memakai Dijkstra heap di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menyajikan optimasi antrean langsung atas pola relaksasi 11.C, sebelum menutup Bab 11 dengan peta batas wewenang terhadap Buku 11 pada 11.E. Sumber: Dial (1969), CACM 12(11); Laaksonen, Competitive Programmer's Handbook (2018) Bab 13.</p>
<h4>Kesalahan umum</h4><p>Queue BFS biasa yang selalu push_back salah untuk bobot {0, 1}, karena simpul berjarak sama dapat diproses dalam urutan keliru.</p>
</details>
<details>
<summary><h3>E. Peta Batas Tegas antara Buku 09 (Paradigma Greedy) dan Buku 11 (Rekayasa Graf)</h3></summary>
<p><strong>Catatan:</strong> Merangkum cakupan graf agar pembuktian paradigma Greedy (Buku 09) tidak tumpang tindih dengan implementasi algoritma lengkap (Buku 11).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih buku berdasarkan kebutuhan: bukti paradigma atau rekayasa struktur graf.</p>
<h4>Poin bahasan</h4><ul><li>Buku 09: sifat pilihan rakus, Cut/Cycle Property, Kruskal/Prim/Borůvka, Single-Linkage Clustering, Greedy Dijkstra, dan batasnya.</li><li>Buku 11: BFS/DFS, Topological Sort, Kosaraju/Tarjan SCC, Union-Find dan Fibonacci Heap, Johnson's APSP, Max-Flow/Min-Cut (Ford-Fulkerson, Dinic), serta Bipartite Matching.</li><li>Pembagian ini memungkinkan Buku 09 beralih ke logika (Horn) dan kombinatorial (Set Cover, Matroid) pada Bab 12–14.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks batas Buku 09 vs Buku 11 memisahkan analisis paradigma pilihan lokal pada graf dari teknik dekomposisi konektivitas, aliran jaringan, dan implementasi struktur data graf berkinerja tinggi.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan rujukan silang: bukti keamanan lokal (Greedy-Choice / Cut Property) ⇒ Buku 09 Bab 9–11; eksekusi jaringan berkapasitas &amp; komponen terhubung kuat ⇒ Buku 11.</p>
<h4>Contoh &amp; latihan</h4><p>Tiga kebutuhan berbeda: (1) Membuktikan mengapa pengurutan sisi menaik memberi pohon rentang termurah → Bab 9–10 Buku 09. (2) Menemukan jalur dengan kapasitas aliran maksimum di jaringan pipa → Max-Flow Buku 11. (3) Menemukan rute biaya minimum dengan bobot negatif dan batas 3 transit → Bellman-Ford DP Buku 08 Bab 16.C. Latihan: Di buku manakah algoritma Kruskal dibuktikan kebenarannya vs dibuktikan kompleksitas amortisasi α(V) DSU-nya?</p>
<h4>Batas Cakupan</h4><p>Fokus pada klasifikasi topik lintas buku; detail implementasi algoritma Buku 11 tidak diulang.</p>
<h4>Keterkaitan</h4><p>Menutup bahasan Greedy pada graf (Bab 9–11) dengan rujukan bersih ke Buku 11, sebelum masuk ke logika proposisional Horn pada Bab 12. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) Bab 20–24; Dasgupta dkk., Algorithms (2008) Bab 3–5.</p>
<h4>Kesalahan umum</h4><p>Tarjan Strongly Connected Components dan Max-Flow bukan Greedy murni; keduanya bergantung pada DFS atau Augmenting Paths.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Logika Proposisional Greedy: Formula Horn (DPV §5.3)</h2></summary>
<p><strong>Catatan:</strong> Mempelajari bagaimana masalah satisfiabilitas logika khusus (Horn-SAT) diselesaikan secara eksak dan linear oleh algoritma Greedy Unit-Propagation.</p>
<details>
<summary><h3>A. Sintaks Klausa Horn: Implikasi dan Klausa Negatif Murni</h3></summary>
<p><strong>Catatan:</strong> Mengelompokkan klausa logika dengan paling banyak satu literal positif menjadi implikasi atau larangan murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali formula Horn dan mengubah disjungsi literal menjadi implikasi terarah.</p>
<h4>Poin bahasan</h4><ul><li>Klausa Horn adalah disjungsi literal dengan maksimal satu literal positif.</li><li>Jenisnya: (1) implikasi (x_1 ∧ x_2 ∧ ... ∧ x_k ⇒ y), termasuk fakta (⇒ y) saat k = 0; (2) klausa negatif murni (¬x_1 ∨ ... ∨ ¬x_m), yang melarang semua x_i True bersamaan.</li><li>Contoh: (¬A ∨ ¬B ∨ C) ekivalen dengan (A ∧ B ⇒ C).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Formula Horn F = C_1 ∧ C_2 ∧ ... ∧ C_m adalah konjungsi dari m klausa di mana setiap klausa C_j memuat paling banyak satu variabel tak-ternegasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Bentuk ekuivalen: (¬x_1 ∨ ... ∨ ¬x_k ∨ y) ≡ ((x_1 ∧ ... ∧ x_k) ⇒ y); klausa tanpa literal positif (¬x_1 ∨ ... ∨ ¬x_k) ekivalen dengan ((x_1 ∧ ... ∧ x_k) ⇒ False).</p>
<h4>Contoh &amp; latihan</h4><p>Periksa 4 klausa atas {x, y, z, w}: C1: (⇒ x) [fakta: x harus True]; C2: (x ⇒ y) [ekuivalen ¬x ∨ y]; C3: (x ∧ y ⇒ z); C4: (¬x ∨ ¬z ∨ ¬w) [klausa negatif murni: x, z, w tidak boleh semuanya True]. Seluruh 4 klausa adalah klausa Horn! Sebaliknya, klausa (x ∨ y) memuat 2 literal positif sehingga BUKAN klausa Horn. Latihan: Ubah klausa (¬p ∨ q ∨ ¬r) menjadi bentuk implikasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada sintaks proposisional Horn-SAT; pemrograman logika Prolog dengan variabel predikat tingkat pertama di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 dengan aplikasi Greedy di luar angka/graf menurut DPV §5.3, sebelum merancang algoritma pemecahannya pada 12.B. Sumber: Dasgupta dkk., Algorithms (2008) §5.3; Dowling &amp; Gallier (1984), J. Logic Programming 1(3).</p>
<h4>Kesalahan umum</h4><p>Klausa (x ∨ y) bukan Horn karena memiliki dua literal positif.</p>
</details>
<details>
<summary><h3>B. Algoritma Greedy Unit-Propagation untuk Horn-SAT (DPV §5.3)</h3></summary>
<p><strong>Catatan:</strong> Memulai semua variabel dari False lalu secara Greedy mengubahnya menjadi True hanya jika dipaksa implikasi yang premisnya seluruhnya True.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan Greedy Horn-SAT pada sistem implikasi dan klausa negatif murni untuk menentukan SAT atau UNSAT.</p>
<h4>Poin bahasan</h4><ul><li>Strategi Greedy: mulai dengan semua variabel = False.</li><li>Selama premis x_1 ∧ ... ∧ x_k suatu implikasi True dan konsekuen y masih False, tetapkan y = True.</li><li>Setelah mencapai titik tetap, periksa klausa negatif murni; jika semua variabel dalam salah satunya True, formula UNSAT.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Greedy Horn-SAT mencari penugasan kebenaran minimal (minimum number of True variables) dengan menyalakan variabel hanya ketika dipicu oleh rantai implikasi dari fakta awal.</p>
<h4>Rumus &amp; prosedur</h4><p>Set semua v = False. Ulangi: jika ada implikasi (premis ⇒ y) dengan semua premis == True dan y == False, set y = True. Setelah berhenti, kembalikan SAT jika semua klausa negatif murni memiliki minimal satu variabel False, selain itu UNSAT.</p>
<h4>Contoh &amp; latihan</h4><p>Formula F: (⇒ w), (⇒ y), (w ∧ y ∧ z ⇒ x), (x ∧ z ⇒ w), (¬w ∨ ¬y ∨ ¬z), (¬x ∨ ¬y). Awal: w=F, x=F, y=F, z=F. Fakta (⇒ w) dan (⇒ y) memaksa w=T, y=T. Cek implikasi lain: (w ∧ y ∧ z ⇒ x) belum terpicu karena z=F! Berhenti. Sekarang cek klausa negatif murni: (¬w ∨ ¬y ∨ ¬z) bernilai True karena z=F; (¬x ∨ ¬y) bernilai True karena x=F. Hasil: SAT dengan penugasan (w=T, y=T, x=F, z=F)! Latihan: Apa hasilnya bila ditambahkan fakta baru (⇒ z)?</p>
<h4>Batas Cakupan</h4><p>Fokus pada algoritma Greedy DPV §5.3 untuk Horn-SAT; solver DPLL/CDCL bagi SAT umum dibahas di topik Backtracking (Buku 10).</p>
<h4>Keterkaitan</h4><p>Mengonstruksi pemecah logika dari definisi 12.A, lalu membuktikan mengapa penugasan minimal ini selalu aman di 12.C. Sumber: Dasgupta dkk., Algorithms (2008) §5.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §34.4 (kontras 3-SAT).</p>
<h4>Kesalahan umum</h4><p>Menetapkan z = True tanpa implikasi yang memaksanya dapat memicu pelanggaran klausa negatif murni secara palsu.</p>
</details>
<details>
<summary><h3>C. Bukti Kebenaran: Minimal Model dan Monotonitas Penetapan True</h3></summary>
<p><strong>Catatan:</strong> Membuktikan setiap variabel yang dibuat True oleh algoritma Greedy harus True dalam setiap model valid.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan dengan induksi iterasi bahwa tak ada solusi sah dengan himpunan variabel True lebih kecil daripada keluaran Greedy.</p>
<h4>Poin bahasan</h4><ul><li>Monoton: variabel yang telah True tidak kembali menjadi False.</li><li>Induksi pada langkah k: semua variabel yang diset True hingga langkah k wajib True dalam setiap satisfying assignment formula F.</li><li>Karena setiap model lain memuat superset variabel True model minimal, pelanggaran klausa negatif murni oleh model minimal berarti UNSAT.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Minimal Model M* dari sekumpulan klausa implikasi Horn adalah himpunan variabel True terkecil terhadap relasi inklusi himpunan (M* ⊆ M untuk setiap model valid M dari klausa implikasi).</p>
<h4>Rumus &amp; prosedur</h4><p>Basis: semua fakta (⇒ y) wajib True di setiap M. Induksi: jika premis x_1..x_k ∈ M* ⊆ M, maka agar (x_1 ∧ ... ∧ x_k ⇒ y) bernilai benar di M, wajib y ∈ M. Jadi M* ⊆ M untuk setiap M yang memuaskan implikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada implikasi (⇒ a), (a ⇒ b), (b ⇒ c) dan klausa negatif (¬a ∨ ¬c): algoritma Greedy menghasilkan M* = {a, b, c}. Karena setiap model valid wajib memuat a, lalu wajib memuat b, lalu wajib memuat c, maka himpunan True apa pun yang memenuhi implikasi pasti mengandung {a, b, c}. Karena {a, b, c} melanggar (¬a ∨ ¬c), dapat dipastikan tidak ada solusi sama sekali (UNSAT). Latihan: Buktikan bahwa irisan dari dua model valid Horn selalu merupakan model valid pula.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bukti minimal model Horn-SAT; struktur aljabar semilattice Horn tidak diperdalam.</p>
<h4>Keterkaitan</h4><p>Memberikan bukti keabsahan formal untuk algoritma 12.B, sebelum mengoptimalkan kompleksitas waktunya ke linear O(L) di 12.D. Sumber: Dasgupta dkk., Algorithms (2008) §5.3; Horn (1951), J. Symbolic Logic 16(1).</p>
<h4>Kesalahan umum</h4><p>Horn-SAT tidak memiliki dua model minimal yang tak sebanding; sifat inklusi menjamin model minimal tunggal.</p>
</details>
<details>
<summary><h3>D. Kompleksitas Linear O(L) Berbasis Penghitung Premis</h3></summary>
<p><strong>Catatan:</strong> Mempercepat pemeriksaan implikasi berulang dari O(m²) menjadi O(L) dengan antrean dan penghitung premis yang belum terpenuhi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengimplementasikan Horn-SAT O(L) ala Dowling-Gallier, dengan L sebagai total panjang literal.</p>
<h4>Poin bahasan</h4><ul><li>Untuk tiap klausa implikasi j, simpan count[j] = jumlah premis yang masih False.</li><li>Simpan adj[x], yaitu indeks klausa implikasi yang memuat x sebagai premis.</li><li>Saat x menjadi True, untuk setiap j ∈ adj[x] kurangi count[j] -= 1; jika count[j] == 0 dan konsekuen y belum True, masukkan y ke antrean.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Dowling-Gallier (1984) menjalankan Horn-SAT dalam waktu O(L), di mana L adalah jumlah total kemunculan literal di seluruh klausa dalam formula F.</p>
<h4>Rumus &amp; prosedur</h4><p>Setiap variabel masuk antrean paling banyak 1 kali, dan setiap kemunculan premis pada adj[x] diperiksa tepat 1 kali, menghasilkan batas waktu ketat Θ(L).</p>
<h4>Contoh &amp; latihan</h4><p>Dua implikasi: C1: (a ∧ b ⇒ c) dengan count[1]=2, dan C2: (a ⇒ b) dengan count[2]=1, plus fakta (⇒ a). Antrean awal Q = [a]. Pop a: periksa adj[a] = [C1, C2]. count[1] turun 2→1; count[2] turun 1→0 → picu b masuk Q! Pop b: periksa adj[b] = [C1]. count[1] turun 1→0 → picu c masuk Q! Setiap sisi variabel-ke-klausa hanya dilewati satu kali. Latihan: Hitung biaya total untuk formula dengan n variabel dan total L = 10^6 literal.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemrosesan linear batch statis; pemeliharaan dinamis saat klausa ditambahkan bertahap di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan algoritma 12.B ke kinerja optimal O(L), lalu menutup Bab 12 dengan batas mengapa SAT umum tidak bisa Greedy di 12.E. Sumber: Dowling &amp; Gallier (1984), J. Logic Programming 1(3); Dasgupta dkk., Algorithms (2008) §5.3.</p>
<h4>Kesalahan umum</h4><p>Memindai ulang semua klausa setiap variabel menjadi True meningkatkan waktu dari O(L) menjadi O(n·L).</p>
</details>
<details>
<summary><h3>E. Batas Ekspresivitas: Mengapa 2-SAT dan 3-SAT Gagal dengan Greedy Sederhana</h3></summary>
<p><strong>Catatan:</strong> Membedakan P dengan struktur implikasi tunggal (Horn-SAT), P dengan graf implikasi (2-SAT), dan NP-Complete (3-SAT).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa dua pilihan positif dalam klausa (x ∨ y) merusak keberadaan model minimal tunggal yang diperlukan Greedy.</p>
<h4>Poin bahasan</h4><ul><li>Pada klausa (x ∨ y), menetapkan x atau y True sama-sama layak tanpa ada yang dipaksa lebih dulu.</li><li>2-SAT dapat diselesaikan dalam O(V+E) memakai Strongly Connected Components (Tarjan/Kosaraju di Buku 11) pada graf implikasi, bukan Greedy penugasan minimal.</li><li>3-SAT NP-Complete (Buku 10 memakai DPLL/Backtracking) dan tak memiliki algoritma Greedy polinomial kecuali P = NP.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kegagalan Greedy pada non-Horn SAT berakar pada hilangnya sifat monotonitas model minimal ketika sebuah klausa memuat dua atau lebih literal positif yang saling bercabang.</p>
<h4>Rumus &amp; prosedur</h4><p>Klasifikasi SAT (Teorema Dikotomi Schaefer): Horn-SAT (maks 1 positif) ∈ P via Greedy O(L); 2-SAT ∈ P via SCC O(V+E); 3-SAT ∈ NP-Complete.</p>
<h4>Contoh &amp; latihan</h4><p>Formula 2-SAT: (x ∨ y) ∧ (¬x ∨ z) ∧ (¬y ∨ ¬z). Jika hanya mengandalkan logika 'tetapkan semua False sampai dipaksa implikasi', tidak ada fakta tunggal maupun implikasi terpicu sehingga (x ∨ y) tidak tersentuh! Sementara jika mencoba menyalakan x = True, maka z dipaksa True (via ¬x ∨ z) dan (¬y ∨ ¬z) memaksa y = False — penentuan arah cabang membutuhkan uji implikasi dua arah (graf implikasi Buku 11). Latihan: Periksa apakah formula contoh di atas SAT dengan memetakan kedua kemungkinan x = True vs y = True.</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas Greedy dalam logika; graf implikasi 2-SAT ada di Buku 11 dan 3-SAT Backtracking di Buku 10.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dengan menempatkan Horn-SAT di antara kelas masalah logika lainnya, sebelum masuk ke algoritma aproksimasi Set Cover di Bab 13. Sumber: Dasgupta dkk., Algorithms (2008) §5.3; Schaefer (1978), Proc. 10th STOC.</p>
<h4>Kesalahan umum</h4><p>Unit-Propagation Horn-SAT tidak dapat digeneralisasi ke 2-SAT atau 3-SAT umum dengan harapan selalu menemukan hasil tanpa konflik.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Masalah Penutup Himpunan (Set Cover) dan Algoritma Aproksimasi Greedy</h2></summary>
<p><strong>Catatan:</strong> Membahas penggunaan strategi Greedy sebagai algoritma aproksimasi polinomial pada masalah NP-Hard Set Cover beserta analisis rasio harmonik H_n dan batas ketatnya.</p>
<details>
<summary><h3>A. Formulasi Unweighted dan Weighted Set Cover (DPV §5.4)</h3></summary>
<p><strong>Catatan:</strong> Memilih himpunan bagian berjumlah minimum atau berbiaya total minimum untuk menutupi seluruh semesta U.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan cakupan sumber daya sebagai Set Cover dan membedakannya dari Vertex Cover.</p>
<h4>Poin bahasan</h4><ul><li>Semesta U berukuran n dan keluarga F = {S_1, ..., S_m} memiliki biaya c(S_i) &gt; 0.</li><li>Masalah keputusan Set Cover NP-Complete, melalui reduksi langsung dari Vertex Cover.</li><li>Minimalkan ∑_{S_i ∈ C} c(S_i) dengan syarat ⋃_{S_i ∈ C} S_i = U.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Set Cover atas (U, F, c) mencari subkeluarga C ⊆ F sehingga setiap x ∈ U termuat di minimal satu S_i ∈ C dengan total biaya ∑ c(S_i) minimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Versi tak-berbobot menetapkan c(S_i) = 1 untuk seluruh i, sehingga objektif menyederhana menjadi meminimalkan kardinalitas |C|.</p>
<h4>Contoh &amp; latihan</h4><p>Semesta U = {1, 2, 3, 4, 5, 6} dengan himpunan berbiaya 1: S1={1,2,3}, S2={4,5,6}, S3={1,2,4,5}, S4={3}, S5={6}. Solusi optimal adalah {S1, S2} dengan total biaya 2. Namun himpunan tunggal terbesar S3 menutup 4 elemen di awal, yang dapat memancing algoritma rakus mengambil S3, S4, S5 (biaya 3). Latihan: Modelkan masalah penempatan menara pemancar di 5 desa sebagai Set Cover.</p>
<h4>Batas Cakupan</h4><p>Fokus pada formulasi Set Cover diskret; aproksimasi berbasis pembulatan LP (Linear Programming Rounding) di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 13 dengan beralih dari masalah P (Bab 12) ke masalah aproksimasi NP-Hard menurut DPV §5.4, sebelum merumuskan algoritma Greedy-nya di 13.B. Sumber: Dasgupta dkk., Algorithms (2008) §5.4; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §35.3.</p>
<h4>Kesalahan umum</h4><p>Mengira Greedy selalu menyelesaikan Set Cover secara eksak pada input kecil.</p>
</details>
<details>
<summary><h3>B. Algoritma Greedy Pemilihan Rasio Biaya per Elemen Baru Terkecil</h3></summary>
<p><strong>Catatan:</strong> Memilih berulang kali himpunan S_i dengan biaya rata-rata minimum per elemen baru yang tercakup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan Greedy Set Cover berbobot dan tak-berbobot dalam O(m·n).</p>
<h4>Poin bahasan</h4><ul><li>Tanpa bobot, pilih S_i yang memaksimalkan |S_i ∩ U_sisa|.</li><li>Dengan bobot, pilih S_i yang meminimalkan rasio biaya efektif c(S_i) / |S_i ∩ U_sisa|.</li><li>Hapus elemen S_i dari U_sisa dan ulangi hingga U_sisa = ∅.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Greedy Set Cover (Chvátal 1979) membangun penutup C secara iteratif dengan memilih himpunan berbiaya per elemen baru paling hemat di setiap langkah.</p>
<h4>Rumus &amp; prosedur</h4><p>Selama U_sisa ≠ ∅: pilih S* = argmin_{S_i ∈ F} (c(S_i) / |S_i ∩ U_sisa|); masukkan S* ke C; perbarui U_sisa ← U_sisa \ S*.</p>
<h4>Contoh &amp; latihan</h4><p>U = {1..6}, himpunan: S1={1,2,3} (c=2), S2={4,5,6} (c=2), S3={1,2,4,5} (c=3), S4={3,6} (c=3). Langkah 1: rasio S1=2/3≈0,67, S2=0,67, S3=3/4=0,75, S4=1,5 → pilih S1 (sisa {4,5,6}). Langkah 2: rasio S2=2/3≈0,67, S3=3/2=1,5, S4=3/1=3 → pilih S2 (sisa ∅). Total biaya = 4! Latihan: Hitung hasil Greedy jika biaya S3 diubah menjadi 2.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Greedy dasar O(∑|S_i|); struktur bucket O(∑|S_i|) untuk kasus tak-berbobot cukup dirujuk.</p>
<h4>Keterkaitan</h4><p>Mengimplementasikan solusi aproksimasi atas 13.A, lalu membuktikan batas jaminan rasionya di 13.C. Sumber: Chvátal (1979), Mathematics of Operations Research 4(3); Cormen dkk., Intro. Algorithms Ed. 4 (2022) §35.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan |S_i| awal sebagai penyebut, bukan |S_i ∩ U_sisa|, sehingga elemen lama terhitung ulang.</p>
</details>
<details>
<summary><h3>C. Bukti Batas Aproksimasi Harmonik H_n lewat Amortisasi Harga Elemen</h3></summary>
<p><strong>Catatan:</strong> Membuktikan rasio H_n = 1 + 1/2 + ... + 1/n ≤ ln n + 1 dengan membagi rata biaya himpunan terpilih kepada elemen baru yang ditutup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan batas H_n pada Set Cover melalui amortisasi harga elemen price(e).</p>
<h4>Poin bahasan</h4><ul><li>Jika S* menutup k elemen baru, tetapkan price(e) = c(S*) / k bagi setiap elemen baru e.</li><li>Biaya Greedy sama dengan ∑_{e ∈ U} price(e).</li><li>Untuk himpunan optimal S_opt, elemen ke-j terakhir yang tersisa membayar paling banyak c(S_opt) / j, sehingga ∑_{e ∈ S_opt} price(e) ≤ H_{|S_opt|} · c(S_opt).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fungsi Harmonik ke-n adalah H_n = ∑_{k=1}^n (1/k), yang memenuhi ln(n + 1) ≤ H_n ≤ ln n + 1 dan menjadi rasio aproksimasi ketat bagi Greedy Set Cover.</p>
<h4>Rumus &amp; prosedur</h4><p>Biaya(Greedy) = ∑_{e ∈ U} price(e) ≤ ∑_{S ∈ OPT} ∑_{e ∈ S} price(e) ≤ ∑_{S ∈ OPT} H_{|S|}·c(S) ≤ H_n · OPT.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan suatu himpunan optimal S_opt berbiaya c = 6 menutupi 3 elemen {e1, e2, e3}. Jika sebelum S_opt habis, Greedy menutup e1 lebih dulu, rasio Greedy tidak boleh lebih mahal dari S_opt sehingga price(e1) ≤ 6/3 = 2. Saat tersisa 2 elemen, price(e2) ≤ 6/2 = 3. Saat tersisa 1 elemen, price(e3) ≤ 6/1 = 6. Total harga pada S_opt ≤ 2 + 3 + 6 = 11 = 6·(1 + 1/2 + 1/3) = H_3 · c(S_opt)! Latihan: Hitung batas atas H_4 untuk |S_opt| = 4 dengan biaya 12.</p>
<h4>Batas Cakupan</h4><p>Fokus pada bukti rasio H_n (CLRS §35.3); ketidakmungkinan aproksimasi lebih baik dari (1-o(1)) ln n (Teorema PCP / Feige) hanya disinggung.</p>
<h4>Keterkaitan</h4><p>Menyajikan pembuktian matematis atas algoritma 13.B, sebelum menguji contoh batas ketatnya di 13.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §35.3; Vazirani, Approximation Algorithms (2001) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Membagi biaya S* kepada semua anggotanya, termasuk elemen yang telah ditutup sebelumnya.</p>
</details>
<details>
<summary><h3>D. Contoh Tightness Rasio ln n (Chvátal 1979)</h3></summary>
<p><strong>Catatan:</strong> Membangun keluarga instans tempat Greedy mencapai biaya mendekati H_n · OPT, sehingga analisis harmonik terbukti tidak terlalu longgar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun contoh penyangkal berukuran n = 2^k - 1 atau n = 2^k yang memaksa Greedy memilih log_2 n himpunan, sementara OPT = 2.</p>
<h4>Poin bahasan</h4><ul><li>Partisi U berukuran n = 2^k menjadi dua himpunan optimal A dan B, masing-masing berukuran n/2, dengan OPT = 2.</li><li>Tambahkan G_1, G_2, ..., G_k yang masing-masing mengambil separuh elemen tersisa dari A dan B secara serentak.</li><li>Greedy mengambil G_1 (n/2), G_2 (n/4), ..., G_k (1), sehingga biayanya k = log_2 n = Θ(ln n) kali OPT.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tightness example adalah instans terstruktur yang menunjukkan batas atas aproksimasi H_n tidak dapat diperbaiki secara signifikan hanya dengan analisis lebih tajam pada algoritma yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk versi berbobot dengan n elemen: beri elemen e_i himpunan tunggal {e_i} berbiaya 1/(n - i + 1) dan satu himpunan raksasa U berbiaya 1 + ε. Greedy memilih semua himpunan tunggal dengan total H_n, sedangkan OPT = 1 + ε.</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh berbobot dengan n = 4 elemen {e1, e2, e3, e4}: himpunan tunggal {e1} (c=1/4), {e2} (c=1/3), {e3} (c=1/2), {e4} (c=1), dan himpunan penuh U (c=1,01). Langkah 1: rasio {e1}=0,25 &lt; U=1,01/4=0,2525 → pilih {e1}. Langkah 2: {e2}=0,333 &lt; U=1,01/3=0,336 → pilih {e2}. Langkah 3: {e3}=0,5 &lt; U=1,01/2=0,505 → pilih {e3}. Langkah 4: {e4}=1 &lt; 1,01 → pilih {e4}. Biaya Greedy = 1/4+1/3+1/2+1 = 2,083 = H_4, sedangkan OPT = 1,01! Latihan: Ulangi konstruksi berbobot ini untuk n = 5.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konstruksi batas ketat rasio Set Cover; hardness of approximation dibahas dalam teori kompleksitas.</p>
<h4>Keterkaitan</h4><p>Membuktikan ketajaman batas 13.C, lalu menutup Bab 13 dengan varian Maximum Coverage dan Vertex Cover di 13.E. Sumber: Chvátal (1979), Math. Oper. Res. 4(3); Dasgupta dkk., Algorithms (2008) §5.4.</p>
<h4>Kesalahan umum</h4><p>Membuat rasio biaya himpunan penuh U lebih kecil dari 1/(n-i+1), sehingga Greedy memilih U lebih awal dan batas H_n gagal.</p>
</details>
<details>
<summary><h3>E. Greedy untuk Maximum Coverage dan Kegagalan pada Vertex Cover</h3></summary>
<p><strong>Catatan:</strong> Membedakan keberhasilan Greedy (1 - 1/e) pada cakupan berkendala k himpunan dari kegagalan memilih simpul berderajat tertinggi pada Vertex Cover.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan batas (1 - 1/e) pada Maximum Coverage dan menyusun graf penyangkal bagi Greedy Vertex Cover berbasis derajat.</p>
<h4>Poin bahasan</h4><ul><li>Maximum k-Coverage memilih maksimal k himpunan untuk memaksimalkan |⋃ S_i|; Greedy mencapai minimal (1 - (1 - 1/k)^k) &gt; (1 - 1/e) ≈ 63,2% OPT.</li><li>Pada Vertex Cover, memilih simpul berderajat tertinggi dapat menghasilkan rasio buruk Ω(log n) terhadap OPT, seperti pada Set Cover.</li><li>Algoritma 2-aproksimasi Vertex Cover secara serakah mengambil kedua ujung sisi dari maximal matching.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Maximum k-Coverage memaksimumkan banyaknya elemen tercakup dengan anggaran maksimal k himpunan; Greedy meraih rasio aproksimasi konstan 1 - 1/e ≈ 0,632.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah i langkah Greedy pada Maximum Coverage, sisa elemen tak tercakup memenuhi R_i ≤ (1 - 1/k)^i · OPT, sehingga setelah k langkah tertutup ≥ (1 - (1 - 1/k)^k) · OPT &gt; (1 - 1/e) · OPT.</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf bipartit dengan sisi kiri L berukuran k = 6 dan sisi kanan R terdiri atas R_6 (1 simpul berderajat 6), R_3 (2 simpul berderajat 3 yang mempartisi L), R_2 (3 simpul berderajat 2 yang mempartisi L), dan R_1 (6 simpul berderajat 1) — total 12 simpul di R. Setiap simpul di L awalnya berderajat 4. Pada langkah awal, Greedy memilih R_6 (derajat 6 &gt; 4); setelah sisinya dihapus, derajat tiap simpul di L turun ke 3 (sama dengan R_3), lalu 2 (sama dengan R_2), dan 1 (sama dengan R_1). Dengan tie-breaking buruk, Greedy memilih seluruh 12 simpul R, padahal L cukup 6 simpul! Latihan: Uji Maximum 2-Coverage pada S1={1,2,3}, S2={3,4}, S3={1,5} dan cek rasionya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan rasio aproksimasi Greedy; algoritma Primal-Dual untuk Vertex Cover dibahas dalam teori aproksimasi lanjut.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dengan memetakan batas aproksimasi Greedy, sebelum masuk ke landasan aljabar Matroid di Bab 14. Sumber: Hochbaum, Approximation Algorithms for NP-Hard Problems (1997) Bab 3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §35.1.</p>
<h4>Kesalahan umum</h4><p>Mengira memilih simpul berderajat tertinggi memberi 2-aproksimasi Vertex Cover; jaminan itu berlaku untuk pengambilan kedua ujung sisi.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Teori Matroid: Abstraksi Matematis Algoritma Greedy</h2></summary>
<p><strong>Catatan:</strong> Memformalkan teori Matroid sebagai struktur kombinatorial yang menjawab secara tuntas kapan algoritma Greedy dijamin menghasilkan solusi optimal untuk semua fungsi bobot non-negatif.</p>
<details>
<summary><h3>A. Aksioma Matroid (S, I): Sifat Turunan dan Pertukaran</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan sistem himpunan bebas (independent sets) melalui tiga aksioma: tak-kosong, tertutup terhadap subset, dan pertukaran kardinalitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji apakah keluarga himpunan bagian I atas semesta S membentuk Matroid.</p>
<h4>Poin bahasan</h4><ul><li>Non-empty: ∅ ∈ I.</li><li>Hereditary Property (sifat turunan): B ∈ I dan A ⊆ B mengakibatkan A ∈ I.</li><li>Exchange Property (sifat pertukaran): jika A, B ∈ I dan |A| &lt; |B|, terdapat x ∈ B \ A sehingga A ∪ {x} ∈ I.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matroid adalah pasangan terurut M = (S, I) dengan S himpunan berhingga dan I ⊆ 2^S keluarga himpunan independen yang memenuhi aksioma tak-kosong, hereditary, dan exchange.</p>
<h4>Rumus &amp; prosedur</h4><p>Konsekuensi Exchange Property: semua himpunan independen maksimal (basis) pada matroid M memiliki kardinalitas tepat sama (disebut rank(M)).</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan S = {1, 2, 3} dan I = {A ⊆ S : |A| ≤ 2} (Uniform Matroid U_{2,3}). (1) ∅ ∈ I; (2) subset dari himpunan berukuran ≤ 2 pasti berukuran ≤ 2; (3) jika |A| &lt; |B| ≤ 2, ambil sembarang x ∈ B \ A maka |A ∪ {x}| = |A| + 1 ≤ |B| ≤ 2 → A ∪ {x} ∈ I. Jadi (S, I) adalah Matroid! Sebaliknya, bila I = {∅, {1}, {2}, {1,2}, {3}} tanpa {1,3} dan {2,3}: untuk A={3} (|A|=1) dan B={1,2} (|B|=2), baik {1,3} maupun {2,3} tidak ada di I → gagal Exchange Property! Latihan: Uji apakah I = semua himpunan bagian dari {a,b,c} yang tidak memuat {a,b} sekaligus membentuk Matroid.</p>
<h4>Batas Cakupan</h4><p>Fokus pada aksioma himpunan independen Matroid berhingga; formulasi ekuivalen melalui fungsi rank atau sirkuit hanya dirujuk.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 dengan fondasi kombinatorial abstrak, lalu mengenalkan contoh-contoh Matroid klasik pada 14.B. Sumber: Oxley, Matroid Theory Ed. 2 (2011) Bab 1; Cormen dkk., Intro. Algorithms Ed. 3 (2009) §16.4.</p>
<h4>Kesalahan umum</h4><p>Hanya menguji sifat hereditary tanpa memeriksa Exchange Property untuk setiap pasangan A, B dengan |A| &lt; |B|.</p>
</details>
<details>
<summary><h3>B. Matroid Klasik: Uniform, Partition, dan Graphic Matroid</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan struktur Matroid abstrak dengan tiga model: batas kardinalitas, kuota kelompok, dan hutan asiklik graf.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali Graphic Matroid pada algoritma MST Kruskal dan Partition Matroid pada penjadwalan.</p>
<h4>Poin bahasan</h4><ul><li>Uniform Matroid U_{k,n}: semua himpunan bagian berukuran ≤ k.</li><li>Partition Matroid: S dipartisi menjadi blok B_1..B_m; A ∈ I jika |A ∩ B_i| ≤ k_i untuk setiap blok.</li><li>Graphic Matroid M(G) = (E, I): A ∈ I jika dan hanya jika subgraf (V, A) asiklik, yakni berupa hutan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Graphic Matroid M(G) pada graf tak-berarah G = (V, E) mendefinisikan himpunan sisi independen sebagai himpunan sisi yang tidak membentuk siklus; basisnya tepat berupa Spanning Forest G.</p>
<h4>Rumus &amp; prosedur</h4><p>Bukti Exchange Property pada Graphic Matroid: jika hutan F_1 memiliki lebih sedikit sisi daripada hutan F_2 (|F_1| &lt; |F_2|), maka F_1 memiliki lebih banyak komponen terhubung daripada F_2, sehingga pasti ada sisi e ∈ F_2 yang menghubungkan dua komponen berbeda di F_1 dan F_1 ∪ {e} tetap asiklik.</p>
<h4>Contoh &amp; latihan</h4><p>Graf segitiga G = (V={1,2,3}, E={a=(1,2), b=(2,3), c=(1,3)}). Keluarga independen M(G) adalah {∅, {a}, {b}, {c}, {a,b}, {b,c}, {a,c}}. Semua basis memiliki ukuran rank = |V| - 1 = 2 (spanning tree). Untuk Partition Matroid dengan blok B1={x1,x2} (kuota 1) dan B2={y1,y2} (kuota 1), himpunan {x1, y2} independen sedangkan {x1, x2} dependen. Latihan: Tunjukkan bahwa Linear Matroid (himpunan kolom vektor bebas linear atas lapangan ℝ) memenuhi Exchange Property.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Matroid berhingga yang mendasari Greedy; representasi matriks Matroid atas medan hingga tidak diperdalam.</p>
<h4>Keterkaitan</h4><p>Menghubungkan aksioma 14.A ke graf MST Bab 9–10, sebelum merumuskan algoritma Greedy umum di atas Matroid pada 14.C. Sumber: Oxley, Matroid Theory Ed. 2 (2011) Bab 1; Schrijver, Combinatorial Optimization (2003) Bab 39.</p>
<h4>Kesalahan umum</h4><p>Mengira himpunan DAG pada graf berarah membentuk Matroid, padahal DAG tidak memenuhi Exchange Property.</p>
</details>
<details>
<summary><h3>C. Sistem Bobot pada Matroid dan Algoritma Greedy-Matroid</h3></summary>
<p><strong>Catatan:</strong> Menyusun algoritma universal Greedy(M, w) untuk seluruh struktur Matroid berbobot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjalankan Greedy(M, w) pada himpunan berbobot positif dan menganalisis kompleksitas berdasarkan fungsi uji independensi.</p>
<h4>Poin bahasan</h4><ul><li>Diberikan Matroid M = (S, I) dan fungsi bobot positif w: S → ℝ^+.</li><li>Algoritma Greedy(M, w) mengurutkan S menurut w(x) menurun, mulai dari A ← ∅, lalu memasukkan x jika A ∪ {x} ∈ I.</li><li>Jika uji independensi memerlukan f(|S|), kompleksitas algoritma O(|S| log |S| + |S|·f(|S|)).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma Greedy-Matroid mencari basis berbobot maksimum A ∈ I pada Matroid berbobot (M, w) dengan memproses elemen dari bobot terbesar ke terkecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk masalah minimasi bobot pada basis (seperti MST Kruskal), cukup definisikan bobot baru w'(e) = W_max - w(e) agar ekivalen dengan maksimasi pada basis yang sama.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Graphic Matroid graf 4 simpul dengan sisi berbobot w: e1(10), e2(8), e3(6), e4(5), e5(4). Urut bobot menurun: pilih e1(10) → hutan; pilih e2(8) → hutan; misal e3(6) menutup siklus dengan {e1, e2} → tolak; pilih e4(5) → hutan berukuran 3 (basis tercapai). Total bobot maksimum = 10 + 8 + 5 = 23! Jika ingin MST (minimum), balik bobot menjadi w' = 11 - w → memilih sisi terkecil terlebih dahulu. Latihan: Jalankan Greedy(M, w) pada Partition Matroid dengan B1={a:5, b:8} (k1=1) dan B2={c:3, d:7} (k2=1).</p>
<h4>Batas Cakupan</h4><p>Fokus pada maksimasi bobot positif atas himpunan independen; bobot negatif dapat dibuang dari S di awal karena sifat hereditary.</p>
<h4>Keterkaitan</h4><p>Menyajikan algoritma umum bagi kelas 14.B, yang optimalitasnya dijamin mutlak oleh Teorema Rado-Edmonds di 14.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 3 (2009) §16.4; Edmonds (1971), Mathematical Programming 1(1).</p>
<h4>Kesalahan umum</h4><p>Memasukkan elemen berbobot negatif saat maksimasi, alih-alih mengabaikannya.</p>
</details>
<details>
<summary><h3>D. Teorema Rado-Edmonds: Karakterisasi Tepat Optimalitas Greedy</h3></summary>
<p><strong>Catatan:</strong> Membuktikan teorema utama Matroid: Greedy optimal untuk semua fungsi bobot non-negatif jika dan hanya jika sistem himpunan adalah Matroid.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan dua arah Teorema Rado-Edmonds: Matroid → Greedy optimal; bukan Matroid → ada bobot yang menggagalkan Greedy.</p>
<h4>Poin bahasan</h4><ul><li>Arah (⇒): Exchange Property menjamin pilihan terberat x_1 masuk suatu basis optimal (Greedy-Choice), sedangkan kontraksi menghasilkan Matroid sisa (Optimal Substructure).</li><li>Arah (⇐): jika sistem turunan (S, I) melanggar Exchange Property untuk A, B dengan |A| &lt; |B|, bangun bobot yang memberi nilai besar pada A, sedang pada B \ A, dan 0 pada elemen lain.</li><li>Dengan bobot tersebut, Greedy terkunci memilih A, padahal B adalah solusi optimal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Teorema Rado-Edmonds (Rado 1957; Edmonds 1971) menyatakan bahwa untuk sistem himpunan turunan (S, I), algoritma Greedy(M, w) menghasilkan himpunan independen berbobot maksimum bagi setiap w: S → ℝ_{≥ 0} jika dan hanya jika (S, I) adalah Matroid.</p>
<h4>Rumus &amp; prosedur</h4><p>Konstruksi penyangkal arah (⇐): misal |A|=k &lt; |B| dan ∀x ∈ B \ A, A ∪ {x} ∉ I. Set w(x) = k + 2 untuk x ∈ A, w(x) = k + 1 untuk x ∈ B \ A, dan w(x) = 0 di luar A ∪ B. Maka Greedy meraih total w(A) = k(k+2) = k² + 2k, kalah dari w(B) ≥ (k+1)(k+1) = k² + 2k + 1!</p>
<h4>Contoh &amp; latihan</h4><p>Uji pada Matching Graf (himpunan sisi tak-bersentuhan) pada lintasan P_4: sisi e1=(1,2), e2=(2,3), e3=(3,4). Ini BUKAN Matroid karena A={e2} (|A|=1) dan B={e1, e3} (|B|=2), tetapi {e2, e1} maupun {e2, e3} bukan matching! Pakai rumus konstruksi k = 1: beri w(e2) = 1+2 = 3, w(e1) = w(e3) = 1+1 = 2. Greedy mengambil e2 bernilai 3, kalah dari B = {e1, e3} bernilai 2 + 2 = 4! Latihan: Uji konstruksi bobot yang sama untuk sistem {∅, {a}, {b}, {c}, {a,b}}.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Matroid dengan bobot aditif; perluasan ke Greedoid untuk urutan berarah (seperti Dijkstra/Prim) hanya disinggung secara konseptual.</p>
<h4>Keterkaitan</h4><p>Menjawab pertanyaan mendasar sejak Bab 1 tentang kapan Greedy pasti bekerja, lalu ditutup dengan Matroid penjadwalan dan irisan dua matroid di 14.E. Sumber: Edmonds (1971), Math. Programming 1(1); Oxley, Matroid Theory Ed. 2 (2011) Bab 1.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan struktur bukan Matroid hanya karena gagal pada bobot tertentu, tanpa membuktikan pelanggaran Exchange Property.</p>
</details>
<details>
<summary><h3>E. Task Scheduling sebagai Matroid dan Pengantar Matroid Intersection</h3></summary>
<p><strong>Catatan:</strong> Membuktikan penjadwalan tugas unit bertenggat (Bab 4.B) sebagai Matroid serta membatasi kompleksitas irisan dua dan tiga matroid.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi Exchange Property pada himpunan tugas layak N_t(A) ≤ t dan memahami bahwa Maximum Bipartite Matching merupakan irisan dua matroid.</p>
<h4>Poin bahasan</h4><ul><li>Himpunan tugas independen I pada Task Scheduling (4.B) memenuhi N_t(A) ≤ t untuk t = 1..n dan terbukti merupakan Matroid.</li><li>Irisan Dua Matroid (M_1 ∩ M_2), seperti Bipartite Matching = irisan dua Partition Matroid, tetap polinomial, tetapi bukan Greedy sederhana.</li><li>Irisan Tiga Matroid (M_1 ∩ M_2 ∩ M_3) NP-Hard; contohnya Hamiltonian Path pada graf berarah = Graphic Matroid ∩ dua Partition Matroid.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matroid Intersection untuk dua matroid M_1 = (S, I_1) dan M_2 = (S, I_2) mencari A ∈ I_1 ∩ I_2 dengan kardinalitas atau bobot maksimum dalam waktu polinomial.</p>
<h4>Rumus &amp; prosedur</h4><p>Bukti pertukaran Task Scheduling: jika |A| &lt; |B| keduanya layak, cari t terbesar di mana N_t(A) = N_t(B) (atau t=0); pada selang (t, n] pasti ada tugas x ∈ B \ A bertenggat &gt; t sehingga N_s(A ∪ {x}) ≤ s tetap aman.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Maximum Bipartite Matching graf bipartit (L, R, E): M_1 membatasi derajat tiap simpul di L ≤ 1 (Partition Matroid kiri), dan M_2 membatasi derajat tiap simpul di R ≤ 1 (Partition Matroid kanan). Irisan M_1 ∩ M_2 tepat adalah himpunan semua matching valid! Karena irisan dua matroid bukan matroid tunggal, Greedy gagal (lihat contoh P_4 di 14.D) sehingga Buku 11 menyelesaikannya lewat Augmenting Paths. Latihan: Nyatakan Arborescence (10.E) sebagai irisan dua Matroid.</p>
<h4>Batas Cakupan</h4><p>Fokus pada identifikasi Matroid penjadwalan dan batas 2 vs 3 matroid; algoritma augmenting path Matroid Intersection dibahas dalam optimasi kombinatorial lanjut.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dengan menghubungkan kembali Bab 4.B dan batas Bipartite Matching Buku 11, sebelum masuk ke pola Greedy leksikografis Bab 15. Sumber: Cormen dkk., Intro. Algorithms Ed. 3 (2009) §16.5; Lawler, Combinatorial Optimization (1976) Bab 8.</p>
<h4>Kesalahan umum</h4><p>Mengira irisan dua Matroid selalu membentuk Matroid baru sehingga cukup diselesaikan dengan Greedy.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Masalah Pemilihan Angka dan String (Lexicographic Greedy)</h2></summary>
<p><strong>Catatan:</strong> Mempelajari pola Greedy pada manipulasi digit dan string: urutan komparator konkatensi, monotonic stack pada penghapusan digit, pengaturan ulang frekuensi dengan heap, dan pelacakan kemunculan terakhir.</p>
<details>
<summary><h3>A. Largest Number dari Array String: Komparator a+b vs b+a</h3></summary>
<p><strong>Catatan:</strong> Menyusun bilangan bulat non-negatif menjadi angka terbesar melalui relasi urutan total pada konkatenasi dua string.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merumuskan komparator string a + b &gt; b + a dan memverifikasi transitivitasnya.</p>
<h4>Poin bahasan</h4><ul><li>Urutan leksikografis gagal: '3' harus sebelum '30' karena '330' &gt; '303', meskipun '30' &gt; '3' menurut urutan string biasa.</li><li>Definisikan a mendahului b jika konkatenasi (a + b) &gt; (b + a).</li><li>Relasi ini transitif (a+b ≥ b+a dan b+c ≥ c+b mengakibatkan a+c ≥ c+a), sehingga aman untuk sort() standar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah Largest Number mengurutkan n string bilangan bulat non-negatif sedemikian hingga penggabungan berurutan seluruh string membentuk nilai desimal terbesar.</p>
<h4>Rumus &amp; prosedur</h4><p>Komparator: cmp(a, b) mengembalikan True jika (a + b) &gt; (b + a). Kasus tepi: jika seluruh elemen bernilai '0', kembalikan '0' tunggal (bukan '00...0'). Kompleksitas O(n log n · L_avg).</p>
<h4>Contoh &amp; latihan</h4><p>Masukan [3, 30, 34, 5, 9]. Bandingkan '3' dan '30': '330' &gt; '303' → '3' sebelum '30'. Bandingkan '34' dan '3': '343' &gt; '334' → '34' sebelum '3'. Urutan hasil komparator: ['9', '5', '34', '3', '30'], menghasilkan angka terbesar '9534330'. Latihan: Buktikan transitivitas relasi a+b ≥ b+a dengan memodelkan nilai numerik a·10^{len(b)} + b ≥ b·10^{len(a)} + a.</p>
<h4>Batas Cakupan</h4><p>Fokus pada komparator konkatenasi statis; perbandingan string panjang tak seragam dengan batas jumlah digit menggunakan DP/BFS di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 dengan Exchange Argument pada domain string setelah Matroid Bab 14, sebelum memadukannya dengan Monotonic Stack di 15.B. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 3; Halim dkk., Competitive Programming 4 (2020) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menggunakan urutan leksikografis atau padding nol kanan tanpa menangani array semua nol, misalnya [0, 0] → '00'.</p>
</details>
<details>
<summary><h3>B. Remove K Digits untuk Angka Terkecil (Monotonic Stack Greedy)</h3></summary>
<p><strong>Catatan:</strong> Menghapus tepat k digit dari representasi string bilangan bulat agar nilainya minimum, dengan urutan digit tersisa tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memakai Monotonic Increasing Stack dalam O(n) untuk menghapus puncak digit paling kiri.</p>
<h4>Poin bahasan</h4><ul><li>Untuk memperoleh bilangan terkecil, minimalkan digit paling signifikan di kiri.</li><li>Saat membaca digit d dari kiri, selama stack tidak kosong, k &gt; 0, dan puncaknya &gt; d, pop puncak dan kurangi k.</li><li>Jika k &gt; 0 setelah pemindaian, buang k digit terakhir dari stack dan hapus nol di depan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Remove K Digits mencari subsekuens sepanjang n - k dari string angka S[0..n-1] yang membentuk bilangan non-negatif bernilai minimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap karakter c di S: selama stack dan k &gt; 0 dan stack[-1] &gt; c: stack.pop(), k -= 1; stack.append(c). Jika k &gt; 0: stack = stack[:-k]. Hapus '0' di awal; kembalikan '0' jika kosong.</p>
<h4>Contoh &amp; latihan</h4><p>num = '1432219', k = 3. Baca '1': stack=['1']. Baca '4': stack=['1','4']. Baca '3' (&lt; '4'): pop '4' (k=2), stack=['1','3']. Baca '2' (&lt; '3'): pop '3' (k=1), stack=['1','2']. Baca '2': stack=['1','2','2']. Baca '1' (&lt; '2'): pop '2' (k=0), stack=['1','2','1']. Baca '9': k=0, stack=['1','2','1','9']. Hasil akhir: '1219'! Latihan: Simulasikan num = '10200', k = 1 dan pastikan nol di awal terhapus menghasilkan '200'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penghapusan digit untuk menghasilkan angka minimum; pemilihan k digit terbesar dari dua array (Create Maximum Number) merupakan perluasan langsung.</p>
<h4>Keterkaitan</h4><p>Mengombinasikan prinsip Greedy paling-kiri dengan Monotonic Stack, lalu beralih ke penataan ulang karakter berbasis Max-Heap di 15.C. Sumber: Halim dkk., Competitive Programming 4 (2020) Bab 2; Skiena, Algorithm Design Manual Ed. 3 (2020) Bab 3.</p>
<h4>Kesalahan umum</h4><p>Lupa membuang sisa k digit ketika string menaik, seperti '12345' dengan k=2, atau membiarkan nol di depan seperti '0200'.</p>
</details>
<details>
<summary><h3>C. Reorganize String dengan Max-Heap Frekuensi</h3></summary>
<p><strong>Catatan:</strong> Menyusun ulang string agar huruf identik tidak bersebelahan, dengan memprioritaskan huruf berfrekuensi sisa tertinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan syarat kelayakan max_freq ≤ ⌈n/2⌉ dan menjadwalkan huruf paling sering dengan jeda satu langkah.</p>
<h4>Poin bahasan</h4><ul><li>Jika huruf berfrekuensi f_max &gt; ⌈n/2⌉, pemisahan semua salinannya mustahil menurut Prinsip Pigeonhole.</li><li>Dengan Max-Heap (freq, char), ambil huruf teratas tiap langkah, tahan sebagai prev agar tak langsung dipakai lagi, lalu kembalikan prev jika masih tersisa.</li><li>Alternatif O(n): tempatkan huruf terbanyak pada indeks genap 0, 2, 4, ..., lalu isi indeks genap dan ganjil yang tersisa dengan huruf lain.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Reorganize String memermutasikan string S sepanjang n sehingga ∀i ∈ [0..n-2], S'[i] ≠ S'[i+1], atau melaporkan mustahil jika syarat kelayakan dilanggar.</p>
<h4>Rumus &amp; prosedur</h4><p>Syarat layak: max_c freq(c) ≤ (n + 1) // 2. Kompleksitas memakai Max-Heap atas alfabet konstan |Σ| ≤ 26 adalah O(n log |Σ|) = O(n).</p>
<h4>Contoh &amp; latihan</h4><p>S = 'aabbc' (n = 5, f_max = 2 ≤ 3). Heap: [(2,'a'), (2,'b'), (1,'c')]. Ambil (2,'a') → hasil='a', tahan prev=(1,'a'). Ambil (2,'b') → hasil='ab', kembalikan (1,'a') ke heap, tahan prev=(1,'b'). Ambil (1,'a') → hasil='aba', kembalikan (1,'b'), tahan prev=(0). Ambil (1,'c') → hasil='abac', tahan prev=(0). Ambil (1,'b') → hasil='abacb'! Pada S = 'aaab' (n=4), f_max=3 &gt; 2 → mustahil. Latihan: Generalisasikan syarat kelayakan bila dua huruf sama wajib berjarak minimal d posisi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada penjadwalan karakter berjarak 2 atau d dengan Max-Heap; penjadwalan tugas bercooldown CPU berpola sama.</p>
<h4>Keterkaitan</h4><p>Menerapkan teknik penundaan satu langkah pada Max-Heap, sebelum memadukan Monotonic Stack dengan pelacakan posisi akhir di 15.D. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Halim dkk., Competitive Programming 4 (2020) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Mengembalikan huruf ke Max-Heap sebelum mengambil huruf berikutnya, sehingga huruf yang sama dapat terpilih berurutan.</p>
</details>
<details>
<summary><h3>D. Smallest Subsequence of Distinct Characters (Greedy + Last Occurrence)</h3></summary>
<p><strong>Catatan:</strong> Memilih subsekuens terkecil secara leksikografis yang memuat setiap huruf unik dari string S tepat satu kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memadukan Monotonic Stack, Set keanggotaan, dan tabel kemunculan terakhir last_occ dalam O(n).</p>
<h4>Poin bahasan</h4><ul><li>Hitung last_occ[c], yaitu indeks terakhir kemunculan setiap huruf c dalam S.</li><li>Jika c sudah ada di stack (visited set), lewati.</li><li>Sebelum mendorong c, selama top &gt; c dan last_occ[top] &gt; i, pop top dan hapus dari visited.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Smallest Subsequence of Distinct Characters (Remove Duplicate Letters) mencari subsekuens S' dari S yang memuat himpunan karakter unik Set(S) tepat sekali dengan urutan leksikografis minimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk i = 0..n-1, c = S[i]: jika c ∈ visited lanjut; selama stack dan stack[-1] &gt; c dan last_occ[stack[-1]] &gt; i: visited.remove(stack.pop()); stack.append(c); visited.add(c).</p>
<h4>Contoh &amp; latihan</h4><p>S = 'cbacdcbc' (last_occ: a=2, b=6, c=7, d=4). i=0('c'): stack=['c']. i=1('b'): 'c'&gt;'b' dan last['c']=7&gt;1 → pop 'c', stack=['b']. i=2('a'): 'b'&gt;'a' dan last['b']=6&gt;2 → pop 'b', stack=['a']. i=3('c'): stack=['a','c']. i=4('d'): stack=['a','c','d']. i=5('c'): 'c' sudah di visited → lewati. i=6('b'): 'd'&gt;'b' tapi last['d']=4 &lt; 6 (d tidak muncul lagi!), jadi d tidak boleh di-pop → stack=['a','c','d','b']. i=7('c'): lewati. Hasil: 'acdb'! Latihan: Telusuri S = 'bcabc' dan verifikasi hasilnya 'abc'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada subsekuens unik yang mempertahankan urutan; mengurutkan string bebas tanpa mempertahankan indeks bukan masalah subsekuens.</p>
<h4>Keterkaitan</h4><p>Menyempurnakan pola Monotonic Stack 15.B dengan kendala keanggotaan global, lalu menutup Bab 15 dengan pemartisian label di 15.E. Sumber: Halim dkk., Competitive Programming 4 (2020) Bab 2; Laaksonen, Competitive Programmer's Handbook (2018) Bab 6.</p>
<h4>Kesalahan umum</h4><p>Mem-pop top &gt; c tanpa memeriksa last_occ[top] &gt; i sehingga satu-satunya salinan top terhapus.</p>
</details>
<details>
<summary><h3>E. Partition Labels (Interval Terjauh Karakter)</h3></summary>
<p><strong>Catatan:</strong> Membagi string menjadi sebanyak mungkin bagian sehingga setiap huruf hanya muncul di satu bagian, dengan memperluas batas akhir secara Greedy.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan Partition Labels sebagai interval karakter [first[c], last[c]] yang digabungkan dalam satu sapuan O(n).</p>
<h4>Poin bahasan</h4><ul><li>Catat last_idx[c], indeks terakhir kemunculan tiap karakter c di S.</li><li>Pada indeks i, perbarui batas kanan partisi end = max(end, last_idx[S[i]]).</li><li>Saat i == end, semua karakter pada blok [start..end] tak muncul lagi setelahnya, sehingga partisi aman dipotong.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Partition Labels mempartisi string S sepanjang n menjadi jumlah maksimum blok berurutan B_1, ..., B_k sehingga untuk setiap huruf c, seluruh kemunculan c berada pada satu blok B_j yang sama.</p>
<h4>Rumus &amp; prosedur</h4><p>start = 0, end = 0. Untuk i = 0..n-1: end = max(end, last_idx[S[i]]); jika i == end maka catat panjang (end - start + 1), start = i + 1. Kompleksitas O(n) waktu, O(1) ruang (26 huruf).</p>
<h4>Contoh &amp; latihan</h4><p>S = 'ababcbacadefegdehijhklij'. Indeks terakhir: a=8, b=5, c=7, d=14, e=15, f=11, g=13, h=19, i=22, j=23, k=20, l=21. i=0('a'): end=8. Sepanjang i=1..8 ('babcbaca'), nilai max last_idx tidak pernah melebihi 8. Pada i == 8 == end: potong blok 1 sepanjang 9 ('ababcbaca'), start=9! Berikutnya i=9('d'): end=14, i=10('e'): end=15 → potong di i=15 sepanjang 7 ('defegde'). Blok terakhir panjang 8 ('hijhklij'). Hasil: [9, 7, 8]. Latihan: Partisi string 'eccbbbbdec'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada partisi maksimal blok terputus; partisi string menjadi blok palindrom minimum memakai DP (Buku 08 Bab 11.D).</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dengan pemanfaatan last_idx ala 15.D dalam satu sapuan linier, sebelum masuk ke alokasi beban mesin dan sumber daya di Bab 16. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.2.</p>
<h4>Kesalahan umum</h4><p>Memotong partisi saat satu huruf mencapai last_idx-nya tanpa menunggu huruf lain dalam blok yang sama.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Greedy pada Aliran Sumber Daya, Load Balancing, dan Jaringan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan strategi Greedy pada penyeimbangan beban m mesin identik (List Scheduling & LPT), penjatahan dua arah (Candy), penembakan balon interval, serta pemasangan dua pointer berbatas.</p>
<details>
<summary><h3>A. Load Balancing m Mesin Identik: List Scheduling (2) vs LPT (4/3)</h3></summary>
<p><strong>Catatan:</strong> Membagi n pekerjaan ke m mesin identik untuk meminimalkan waktu selesai maksimum (makespan) dengan aproksimasi terjamin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan batas aproksimasi List Scheduling (2 - 1/m) dan Longest Processing Time First (4/3 - 1/(3m)).</p>
<h4>Poin bahasan</h4><ul><li>List Scheduling (Graham 1966) menugaskan tiap pekerjaan secara online ke mesin dengan beban terkecil saat itu, dengan jaminan ≤ (2 - 1/m)·OPT.</li><li>LPT / Longest Processing Time (Graham 1969) mengurutkan durasi menurun sebelum List Scheduling, sehingga jaminannya membaik menjadi ≤ (4/3 - 1/(3m))·OPT.</li><li>LPT lebih baik karena pekerjaan kecil di akhir mengisi celah dan meratakan beban.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah Identical Machines Scheduling (P || C_max) mempartisi n pekerjaan berdurasi t_1..t_n ke m mesin identik untuk meminimalkan beban mesin maksimum T = max_{1≤k≤m} L_k.</p>
<h4>Rumus &amp; prosedur</h4><p>Masukkan m mesin berbeban 0 ke Min-Heap. Pada LPT: urutkan t_i menurun; untuk tiap t_i, ekstrak beban terkecil L_min, tambah menjadi L_min + t_i, lalu masukkan kembali ke Min-Heap dalam O(n log m + n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Dua mesin (m = 2) dengan pekerjaan [2, 3, 4, 4, 5] (total 18, batas bawah ideal 9). Urutan asli tanpa LPT (List Scheduling): M1←2, M2←3, M1←4 (6), M2←4 (7), M1←5 (11) → makespan = 11! Dengan LPT urut menurun [5, 4, 4, 3, 2]: M1←5, M2←4, M2←4 (8), M1←3 (8), M1←2 (10) — atau bila tie-break M2←2 (10) memberi makespan 10 (bandingkan pada [4, 4, 3, 3, 2]: LPT menghasilkan {4, 3, 2} = 9 dan {4, 3} = 7 sehingga makespan = 9, sedangkan solusi optimalnya {4, 4} = 8 dan {3, 3, 2} = 8 dengan makespan OPT = 8). Latihan: Buktikan batas atas List Scheduling ≤ 2·OPT memakai rata-rata beban sebelum pekerjaan terakhir.</p>
<h4>Batas Cakupan</h4><p>Fokus pada aproksimasi Greedy P || C_max (NP-Hard); solusi eksak dengan DP/Backtracking dibahas di Buku 08/10.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 dengan optimasi sumber daya paralel klasik Graham (1966; 1969), sebelum membahas penjatahan dua-lintasan di 16.B. Sumber: Graham (1969), SIAM J. Applied Mathematics 17(2); Kleinberg &amp; Tardos, Algorithm Design (2005) §11.1.</p>
<h4>Kesalahan umum</h4><p>Menganggap LPT selalu optimal; untuk m=2 dan [3, 3, 2, 2, 2], LPT menghasilkan {3,2,2}=7 dan {3,2}=5, sedangkan optimum {3,3}=6 dan {2,2,2}=6.</p>
</details>
<details>
<summary><h3>B. Candy Distribution (Two-Pass Greedy Kiri-Kanan)</h3></summary>
<p><strong>Catatan:</strong> Memenuhi kendala ketetanggaan dua arah pada larik nilai peringkat melalui dua lintasan Greedy, dari kiri dan kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memecah kendala simetris (kiri dan kanan) menjadi dua kendala satu arah yang diselesaikan dalam O(n).</p>
<h4>Poin bahasan</h4><ul><li>Setiap anak mendapat minimal 1 permen; rating yang lebih tinggi dari tetangga mewajibkan jumlah permen lebih banyak.</li><li>Lintasan kiri → kanan memenuhi syarat terhadap tetangga kiri: jika r[i] &gt; r[i-1], candy[i] = candy[i-1] + 1.</li><li>Lintasan kanan → kiri memenuhi syarat tetangga kanan tanpa merusak lintasan pertama dengan max(candy[i], candy[i+1] + 1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Candy Distribution mencari alokasi bilangan bulat c[0..n-1] ≥ 1 dengan total ∑ c[i] minimum sehingga r[i] &gt; r[i-1] ⇒ c[i] &gt; c[i-1] dan r[i] &gt; r[i+1] ⇒ c[i] &gt; c[i+1].</p>
<h4>Rumus &amp; prosedur</h4><p>Inisialisasi c = [1]*n. Untuk i = 1..n-1: jika r[i] &gt; r[i-1], c[i] = c[i-1] + 1. Untuk i = n-2 turun ke 0: jika r[i] &gt; r[i+1], c[i] = max(c[i], c[i+1] + 1). Total = sum(c).</p>
<h4>Contoh &amp; latihan</h4><p>ratings = [1, 0, 2, 1, 0]. Awal c = [1, 1, 1, 1, 1]. Lintasan kiri→kanan: hanya i=2 (2 &gt; 0) naik → c = [1, 1, 2, 1, 1]. Lintasan kanan→kiri: i=3 (1 &gt; 0) → c[3] = max(1, 1+1) = 2; i=2 (2 &gt; 1) → c[2] = max(2, 2+1) = 3; i=1 (0 &lt; 2) tetap 1; i=0 (1 &gt; 0) → c[0] = max(1, 1+1) = 2. Alokasi akhir [2, 1, 3, 2, 1] dengan total minimum = 9 permen! Latihan: Uji pada ratings = [1, 2, 2] dan jelaskan mengapa anak berperingkat sama (2 dan 2) boleh mendapat permen berbeda.</p>
<h4>Batas Cakupan</h4><p>Fokus pada alokasi 1D dua lintasan O(n); kendala ketetanggaan pada graf umum memerlukan Topological Sort atau pemrograman linier.</p>
<h4>Keterkaitan</h4><p>Menunjukkan dekomposisi kendala dua-arah menjadi dua sapuan linier, sebelum beralih ke ketersediaan sumber daya waktu nyata di 16.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Halim dkk., Competitive Programming 4 (2020) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Menetapkan c[i] = c[i+1] + 1 pada lintasan kedua tanpa max(), sehingga syarat tetangga kiri rusak.</p>
</details>
<details>
<summary><h3>C. Lemonade Change dan Minimum Platforms Kereta</h3></summary>
<p><strong>Catatan:</strong> Memodelkan ketersediaan uang kembalian (denominasi besar didahulukan) dan kebutuhan puncak peron stasiun berdasarkan urutan waktu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan uang $10 wajib diprioritaskan saat memberi kembalian $15 serta menghubungkan Minimum Platforms dengan Sweep-Line.</p>
<h4>Poin bahasan</h4><ul><li>Lemonade Change: harga $5 dan pembayaran $5, $10, atau $20; untuk kembalian $15 dari $20, dahulukan 1×$10 + 1×$5 daripada 3×$5.</li><li>Greedy benar karena lembar $5 dapat memberi kembalian $10 maupun $20, sedangkan $10 hanya berguna untuk kembalian $20.</li><li>Minimum Platforms menghitung kedalaman maksimum interval kedatangan-keberangkatan dengan Sweep-Line dalam O(n log n) (Bab 4.D).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Greedy Ketersediaan Sumber Daya mempertahankan inventaris sumber daya paling fleksibel (denominasi terkecil atau peron cepat kosong) untuk memaksimalkan kemampuan melayani permintaan mendatang.</p>
<h4>Rumus &amp; prosedur</h4><p>Lemonade Change: terima $20 → jika (ten &gt; 0 dan five &gt; 0): ten--, five--; else if five ≥ 3: five -= 3; else return False.</p>
<h4>Contoh &amp; latihan</h4><p>Antrean Lemonade: [5, 5, 10, 10, 20]. Pembeli 1 ($5): five=1, ten=0. Pembeli 2 ($5): five=2. Pembeli 3 ($10): five=1, ten=1. Pembeli 4 ($10): five=0, ten=2. Pembeli 5 ($20): butuh $15 → tetapi five=0 sehingga gagal (False)! Jika antreannya [5, 5, 5, 10, 20]: setelah $10 → five=2, ten=1; saat $20 tiba → ambil 1×$10 + 1×$5 (sisa five=1, ten=0) → sukses (True)! Pada kereta arr=[900, 940, 950], dep=[910, 1200, 1120]: pada 950 ada 2 kereta (940-1200 dan 950-1120) → 2 platform. Latihan: Mengapa tiga lembar $5 lebih berharga daripada kombinasi 1×$10 + 1×$5?</p>
<h4>Batas Cakupan</h4><p>Fokus pada inventaris uang kembalian tetap {5, 10, 20}; Coin Change umum memakai DP Buku 08 Bab 3.</p>
<h4>Keterkaitan</h4><p>Menghubungkan fleksibilitas sumber daya ke Sweep-Line 4.D, sebelum mengulas variasi interval panah balon di 16.D. Sumber: Erickson, Algorithms (2019) Bab 4; Laaksonen, Competitive Programmer's Handbook (2018) Bab 6.</p>
<h4>Kesalahan umum</h4><p>Mendahulukan 3×$5 daripada 1×$10 + 1×$5 untuk kembalian $20.</p>
</details>
<details>
<summary><h3>D. Minimum Arrows to Burst Balloons dan Non-overlapping Intervals</h3></summary>
<p><strong>Catatan:</strong> Menyatukan dua masalah pengurutan ujung kanan: jumlah minimum panah untuk menembus seluruh balon dan jumlah minimum interval yang dibuang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan aturan interval yang boleh bersinggungan di titik ujung (balon) dari aturan pada penghapusan interval, yang dapat melarang atau mengizinkannya.</p>
<h4>Poin bahasan</h4><ul><li>Minimum Arrows menembakkan panah vertikal pada ujung kanan paling awal (x_end) untuk mengenai balon beririsan (Stabbing Set 2.E).</li><li>Non-overlapping Intervals memilih interval tak-bertumpuk terbanyak (Activity Selection 2.B), lalu menghapus n dikurangi jumlahnya.</li><li>Perhatikan batas tertutup/terbuka: balon [1, 6] dan [6, 8] dapat ditembus satu panah di x = 6, tetapi interval rapat [1, 6] dan [6, 8] tidak tumpang tindih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Minimum Arrows mencari banyaknya titik minimum untuk menembus seluruh interval tertutup [x_start, x_end]; Non-overlapping Intervals meminimalkan penghapusan agar interval tersisa saling lepas.</p>
<h4>Rumus &amp; prosedur</h4><p>Minimum Arrows: urutkan menurut x_end menaik; arrows=1, pos=B[0][1]; untuk tiap [s, e]: jika s &gt; pos maka arrows += 1, pos = e.</p>
<h4>Contoh &amp; latihan</h4><p>Balon: [[10,16], [2,8], [1,6], [7,12]]. Urut ujung kanan: [1,6], [2,8], [7,12], [10,16]. Tembak panah 1 di x = 6 (pos=6): [2,8] punya start 2 ≤ 6 → ikut pecah! [7,12] punya start 7 &gt; 6 → tidak kena! Tembak panah 2 di x = 12 (pos=12): [10,16] punya start 10 ≤ 12 → ikut pecah! Total minimum = 2 panah. Latihan: Hitung jumlah interval yang harus dihapus jika daftar yang sama dianggap soal Non-overlapping Intervals.</p>
<h4>Batas Cakupan</h4><p>Fokus pada variasi batas ujung interval 1D; pemotongan poligon 2D di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Menyambung dualitas Bab 2.B dan 2.E pada implementasi produksi modern, sebelum menutup Bab 16 dengan pemasangan dua pointer berbatas di 16.E. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.1; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.1.</p>
<h4>Kesalahan umum</h4><p>Mengurutkan balon menurut x_start lalu mengiris tanpa memperbarui batas kanan minimum, atau keliru memakai syarat s ≥ pos.</p>
</details>
<details>
<summary><h3>E. Assigning Cookies dan Boats to Save People (Two-Pointer Pairing)</h3></summary>
<p><strong>Catatan:</strong> Memasangkan dua daftar atau dua ujung populasi berkapasitas terbatas secara optimal dalam O(n log n) melalui pengurutan dan dua pointer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan pemasangan satu arah (Assign Cookies) dari pemasangan berpasangan dengan batas kapasitas (Boats to Save People).</p>
<h4>Poin bahasan</h4><ul><li>Assign Cookies mengurutkan anak g[i] dan kue s[j] menaik, lalu memberi kue terkecil yang mencukupi anak paling tidak serakah (g[i] ≤ s[j]).</li><li>Boats to Save People (maksimal 2 orang per perahu, berat ≤ limit) mengurutkan berat menaik dan memasangkan orang terberat R dengan teringan L jika people[L] + people[R] ≤ limit.</li><li>Jika keduanya tak muat, R wajib naik sendiri (R -= 1), sebab tak ada orang lebih ringan daripada L.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Two-Pointer Pairing Greedy menyelesaikan masalah pemasangan optimal antara dua himpunan terurut atau di dalam satu himpunan berkapasitas dua-slot per wadah dalam waktu O(n log n).</p>
<h4>Rumus &amp; prosedur</h4><p>Boats: urutkan P; L = 0, R = n - 1, boats = 0. Selama L ≤ R: jika P[L] + P[R] ≤ limit maka L += 1; R -= 1; boats += 1.</p>
<h4>Contoh &amp; latihan</h4><p>Boats dengan people = [3, 2, 2, 1], limit = 3. Urut menaik: [1, 2, 2, 3]. L=0(1), R=3(3): 1+3=4 &gt; 3 → 3 naik sendiri, R=2, boats=1. L=0(1), R=2(2): 1+2=3 ≤ 3 → naik berdua, L=1, R=1, boats=2. L=1(2), R=1(2): naik sendiri, R=0, boats=3. Total minimum = 3 perahu! Latihan: Hitung jumlah anak puas pada g=[1, 2, 3] dan s=[1, 1] dengan Assign Cookies.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kapasitas maksimum 2 orang per perahu; tanpa batas jumlah orang per wadah (Bin Packing Problem), masalah menjadi NP-Hard.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dengan teknik pemasangan dua pointer, sebelum mengkaji kegagalan Greedy serta kombinasi struktur data dinamis di Bab 17. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 6; Halim dkk., Competitive Programming 4 (2020) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Memasangkan dua orang teringan lebih dahulu pada Boats to Save People, sehingga orang berat tersisa harus naik sendiri.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Strategi Hybrid: Greedy + Struktur Data Dinamis dan Kapan Greedy Gagal</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan katalog lengkap kasus kontra kegagalan Greedy, teknik penguatan Greedy dengan struktur data dinamis (DSU, Segment Tree, Regret Heap), serta batas aproksimasi.</p>
<details>
<summary><h3>A. Katalog Kasus Kontra Klasik: 0/1 Knapsack, Coin Change, dan TSP Nearest Neighbor</h3></summary>
<p><strong>Catatan:</strong> Menyusun referensi instans kecil minimal yang menunjukkan kegagalan aturan Greedy pada tiga masalah NP-Hard atau DP klasik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu cepat menguji dan menggugurkan heuristik Greedy yang keliru sebelum mengimplementasikannya.</p>
<h4>Poin bahasan</h4><ul><li>0/1 Knapsack: (w=6,v=60), (w=5,v=45), (w=5,v=45), W=10 → Greedy rasio ambil (6,60) = 60, kalah dari {5,5} = 90 (rujuk juga 1.C).</li><li>Coin Change Non-Kanonik: {1, 5, 6, 9}, target 11 → Greedy (9+1+1 = 3 koin) kalah dari {5, 6} = 2 koin (rujuk juga 1.D).</li><li>TSP Nearest Neighbor pada A,B,C,D dengan A-B=1, B-C=2, C-D=1, D-A=100, A-C=3, B-D=3 menghasilkan A→B→C→D→A berbiaya 104, sedangkan A→B→D→C→A berbiaya 8.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Katalog Kasus Kontra adalah himpunan instans minimal (3–5 elemen) yang menunjukkan selisih kinerja tak terbatas antara heuristik Greedy naif dan solusi optimal sejati.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio kegagalan TSP Nearest Neighbor pada graf metrik dengan n kota dapat tumbuh hingga Θ(log n) pada kasus terburuk, dan tak terbatas pada graf non-metrik.</p>
<h4>Contoh &amp; latihan</h4><p>Pada graf 4 kota non-lengkap/berbobot: A-B=1, B-C=2, C-D=1, A-C=3, B-D=3, A-D=100. Mulai dari kota A, sisi terpendek ialah A→B(1), lalu B→C(2), lalu C→D(1); dari D hanya tersisa A sehingga terpaksa membayar sisi raksasa D→A(100) dengan total tur 104! Padahal tur A→B(1)→D(3)→C(1)→A(3) hanya berbiaya 8. Latihan: Buat kasus kontra 3 koin di mana Greedy bukan hanya kalah 1 koin, melainkan kalah k kali lipat.</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis kegagalan heuristik Greedy; DP eksak TSP Held-Karp ada di Buku 08 Bab 14.B, sedangkan Branch-and-Bound TSP ada di Buku 10.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 dengan memperluas pengantar 1.D menjadi katalog lengkap lintas masalah, sebelum membahas penguatan Greedy lewat struktur data di 17.B. Sumber: Skiena, Algorithm Design Manual Ed. 3 (2020) Bab 1; Rosenkrantz dkk. (1977), SIAM J. Comput. 6(3).</p>
<h4>Kesalahan umum</h4><p>Mengandalkan TSP Nearest Neighbor pada bobot tak seragam tanpa 2-opt atau aproksimasi MST (Christofides).</p>
</details>
<details>
<summary><h3>B. Greedy yang Membutuhkan Struktur Data Dinamis (DSU dan Segment Tree)</h3></summary>
<p><strong>Catatan:</strong> Mempercepat pemeriksaan kelayakan atau pencarian kandidat Greedy dari O(n²) menjadi O(n log n) dengan Disjoint Set Union atau Segment Tree.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggabungkan Job Sequencing dengan DSU kompresi jalur serta Activity Selection dinamis dengan Segment Tree.</p>
<h4>Poin bahasan</h4><ul><li>Pada Job Sequencing (Bab 4.A), DSU mempercepat pencarian mundur slot kosong dari O(n) per tugas menjadi hampir O(1) amortisasi; parent[t] menunjuk slot kosong terbesar ≤ t.</li><li>Saat slot t terisi, lakukan Union(t, t - 1) agar permintaan berikutnya melompat ke slot kosong di kirinya.</li><li>Untuk interval berbobot atau kueri rentang Greedy berulang, Segment Tree mencari posisi aktif paling kiri/kanan dalam O(log n).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Struktur Data Dinamis dalam Greedy berfungsi mempercepat operasi Layak(S ∪ {x}) dan pembaruan kandidat tanpa mengubah urutan keputusan rakus itu sendiri.</p>
<h4>Rumus &amp; prosedur</h4><p>DSU Job Sequencing: inisialisasi parent[0..D_max] = [0..D_max]. Fungsi find_slot(t) mengembalikan akar komponen; saat dipakai, set parent[slot] = find_slot(slot - 1). Jika hasil == 0 berarti seluruh slot ≤ d_i penuh. Kompleksitas O(n log n).</p>
<h4>Contoh &amp; latihan</h4><p>Pada contoh Job Sequencing 4.A (d_max = 3): parent=[0, 1, 2, 3]. Tugas J1(d=2, p=100): find(2)=2 → isi slot 2, gabung parent[2] = find(1) = 1. Tugas J3(d=2, p=27): find(2) langsung melompat ke 1 → isi slot 1, gabung parent[1] = find(0) = 0! Tugas J4(d=1, p=25): find(1) mengembalikan 0 → langsung ditolak dalam O(1)! Latihan: Terapkan DSU yang sama untuk masalah 'penempatan mobil di parkiran melingkar'.</p>
<h4>Batas Cakupan</h4><p>Fokus pada DSU dan Segment Tree sebagai akselerator Greedy; bukti kompleksitas α(n) DSU ada di Buku 11.</p>
<h4>Keterkaitan</h4><p>Menyambung kembali Bab 4.A dan membuka teknik optimasi antrean dinamis, sebelum mempelajari konsep pembatalan keputusan (Regret Heap) di 17.C. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 9 &amp; 15; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §19.3.</p>
<h4>Kesalahan umum</h4><p>Menggunakan DSU tanpa simpul sentinel 0 untuk menandai habisnya seluruh slot waktu [1..t].</p>
</details>
<details>
<summary><h3>C. Regret-Based (Undoable) Greedy dengan Priority Queue</h3></summary>
<p><strong>Catatan:</strong> Memungkinkan Greedy membatalkan keputusan terburuk sebelumnya secara efisien dengan Min/Max-Heap, seperti pada Stock Trading dan Moore-Hodgson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memodelkan transaksi atau pilihan berantai sebagai operasi pertukaran selisih (regret delta) pada heap dalam O(n log n).</p>
<h4>Poin bahasan</h4><ul><li>Jika keputusan pada langkah i dapat menghalangi keuntungan lebih besar pada j &gt; i, simpan opsi pembatalan di heap.</li><li>Pada Buy/Sell Stock Unlimited (atau Buy Low Sell High dengan selisih), jika harga p melebihi harga terendah h_min di Min-Heap, tambah profit p - h_min dan masukkan p DUA kali (atau satu nilai pengganti) sebagai opsi batal jual jika harga naik lagi.</li><li>Pola ini menggeneralisasi Moore-Hodgson (4.C) dan mengarah secara konseptual ke Slope Trick.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Regret-Based Greedy adalah pola algoritma serakah yang menunda komitmen permanen dengan memasukkan biaya penyesuaian ke dalam heap sehingga langkah masa depan dapat membatalkan transaksi lama berbiaya O(log n).</p>
<h4>Rumus &amp; prosedur</h4><p>Buy Low Sell High pada tiap harga p: jika heap tak kosong dan heap.min() &lt; p: ans += p - heap.pop(); heap.push(p); heap.push(p) (entri pertama mewakili pembelian baru di p, entri kedua mewakili pembatalan penjualan sebelumnya di p).</p>
<h4>Contoh &amp; latihan</h4><p>Harga saham P = [1, 5, 3, 8], boleh beli/jual maksimal 1 saham per hari agar untung maksimum (atau 1 transaksi per saham). p=1: heap=[1]. p=5 (&gt; 1): jual 1 di 5 (untung += 4), push 5 dua kali → heap=[5, 5]. p=3 (&lt; 5): push 3 → heap=[3, 5, 5]. p=8 (&gt; 3): pop 3, untung += 8-3 = 5 (total = 9), push 8, 8! Perhatikan: bila urutannya [1, 5, 8], pada p=8 ia membatalkan penjualan di 5 dan langsung memetakan (8-5)+(5-1) = 8-1 = 7! Latihan: Telusuri P = [2, 1, 4, 9] dan verifikasi mengapa entri ganda di heap diperlukan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada Regret Heap O(n log n) untuk fungsi biaya linier; Slope Trick penuh pada fungsi konveks dan WQS Binary Search di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Memperluas ide undo Max-Heap dari Bab 4.C ke masalah keuangan dan penjadwalan umum, sebelum membandingkan aproksimasi vs eksak di 17.D. Sumber: Halim dkk., Competitive Programming 4 (2020) Bab 9; Laaksonen, Competitive Programmer's Handbook (2018) Bab 6.</p>
<h4>Kesalahan umum</h4><p>Memasukkan p ke Min-Heap sekali saja setelah menjual, sehingga hilang opsi membeli saham pada hari itu.</p>
</details>
<details>
<summary><h3>D. Aproksimasi Greedy pada Masalah NP-Hard vs Solusi Eksak</h3></summary>
<p><strong>Catatan:</strong> Memetakan kapan aproksimasi Greedy (Set Cover H_n, LPT 4/3, Vertex Cover 2) memadai di dunia nyata dan kapan metode eksak diperlukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menimbang kecepatan polinomial Greedy terhadap jaminan optimalitas eksak pada sistem berskala besar.</p>
<h4>Poin bahasan</h4><ul><li>Untuk n jutaan pada masalah NP-Hard, metode eksak O(2^n) tak layak dijalankan real-time.</li><li>Aproksimasi Greedy memberi batas terburuk matematis, misalnya LPT menjamin makespan ≤ 1,333·OPT dalam O(n log n).</li><li>Untuk rasio aproksimasi tanpa batas konstan, seperti pewarnaan graf atau TSP umum non-metrik, hindari Greedy murni atau gabungkan dengan pencarian lokal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Algoritma α-aproksimasi Greedy menjamin dalam waktu polinomial bahwa rasio Biaya(Greedy) / OPT ≤ α (minimasi) atau Nilai(Greedy) / OPT ≥ 1/α (maksimasi) untuk seluruh input valid.</p>
<h4>Rumus &amp; prosedur</h4><p>Peta rasio klasik: Load Balancing LPT (4/3), Maximum k-Coverage (1 - 1/e), Set Cover (ln n + 1), Christofides Metric TSP (3/2, memakai MST Greedy + Matching).</p>
<h4>Contoh &amp; latihan</h4><p>Sebuah pusat data menjadwalkan n = 100.000 tugas ke m = 64 server setiap menit. Solusi DP/ILP eksak memakan waktu berjam-jam (eksponensial), sedangkan algoritma Greedy LPT berjalan dalam &lt; 0,05 detik dan dijamin secara matematis tidak pernah lebih lambat dari 4/3 kali jadwal terbaik yang mungkin ada di alam semesta! Latihan: Sebutkan satu masalah NP-Hard di mana Greedy memiliki rasio konstan dan satu di mana rasionya bergantung pada n.</p>
<h4>Batas Cakupan</h4><p>Fokus pada perbandingan rekayasa aproksimasi dan metode eksak; teknik PTAS/FPTAS untuk Knapsack tidak dibahas mendetail.</p>
<h4>Keterkaitan</h4><p>Menyandingkan Bab 13 dan Bab 16.A dari sudut pandang rekayasa sistem, sebelum studi kasus pemilihan struktur data di 17.E. Sumber: Vazirani, Approximation Algorithms (2001) Bab 1–2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) Bab 35.</p>
<h4>Kesalahan umum</h4><p>Menggunakan aproksimasi Greedy tanpa mengetahui apakah masalah memiliki bounded approximation ratio.</p>
</details>
<details>
<summary><h3>E. Studi Kasus Pemilihan Struktur Data Optimal pada Algoritma Greedy</h3></summary>
<p><strong>Catatan:</strong> Menyusun panduan memilih pengurutan statis, Min/Max-Heap, Deque, DSU, atau Balanced BST agar kompleksitas Greedy tetap optimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih struktur data pendukung yang ringkas dan cepat berdasarkan pola akses kandidat pada soal Greedy.</p>
<h4>Poin bahasan</h4><ul><li>Kandidat statis: cukup Sort O(n log n) dan satu loop linear (Activity Selection, Fractional Knapsack, Lateness).</li><li>Nilai terbaik dinamis: gunakan Min/Max-Heap O(n log n) (Huffman, Prim, Moore-Hodgson, Regret Greedy).</li><li>Kandidat biner/kecil: gunakan Deque (0-1 BFS) atau dua Queue terurut O(n) (Dual-Queue Huffman); slot/komponen dinamis: DSU (Kruskal, Job Sequencing).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pemilihan struktur data Greedy memetakan operasi dominan algoritma (urutan statis, ekstraksi ekstremum dinamis, atau penyatuan slot) ke struktur berbiaya per operasi paling rendah.</p>
<h4>Rumus &amp; prosedur</h4><p>Biaya total = T_init + n · (T_query_max/min + T_update). Hindari Balanced BST (TreeSet) bila Min-Heap dengan lazy deletion sudah mencukupi karena faktor konstanta heap jauh lebih kecil.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan 3 masalah: (1) Partition Labels (15.E) hanya membaca last_idx statis → cukup array berukuran 26 dalam O(n). (2) Course Schedule III (4.C) perlu membuang kursus terlama yang sudah masuk secara dinamis → wajib Max-Heap O(n log n). (3) Huffman pada data teks terkompresi yang frekuensinya sudah diurutkan → Dual-Queue (7.F) memangkas O(n log n) menjadi O(n)! Latihan: Pilih struktur data paling optimal untuk Dijkstra pada graf grid dengan bobot sisi hanya {0, 1}.</p>
<h4>Batas Cakupan</h4><p>Fokus pada struktur data standar; struktur eksotik seperti Van Emde Boas Tree (O(log log U)) tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dengan ringkasan taktis rekayasa kode Greedy, sebelum memasuki sintesis metodologi desain dan transisi ke Backtracking di Bab 18. Sumber: Laaksonen, Competitive Programmer's Handbook (2018) Bab 4 &amp; 6; Sedgewick &amp; Wayne, Algorithms Ed. 4 (2011) Bab 2.</p>
<h4>Kesalahan umum</h4><p>Mengurutkan ulang dengan sort() pada tiap iterasi (O(n² log n)), padahal Priority Queue memberi O(n log n).</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Sintesis Desain Greedy dan Transisi Menuju Backtracking (Buku 10)</h2></summary>
<p><strong>Catatan:</strong> Merangkum metodologi sistematis merancang dan membuktikan algoritma Greedy, uji cepat pemilihan kunci urut, matriks perbandingan D&C vs DP vs Greedy, serta transisi menuju Backtracking di Buku 10.</p>
<details>
<summary><h3>A. Kerangka 5-Langkah Merancang dan Membuktikan Algoritma Greedy</h3></summary>
<p><strong>Catatan:</strong> Menyusun alur kerja dari perumusan kriteria rakus, pengujian kasus penyangkal kecil, hingga pembuktian formal dan pemilihan struktur data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengikuti protokol baku 5 langkah untuk merancang solusi Greedy bagi masalah optimasi baru.</p>
<h4>Poin bahasan</h4><ul><li>Langkah 1: Kenali pilihan sekuensial yang mungkin memiliki keputusan lokal aman.</li><li>Langkah 2: Ajukan 2–3 kandidat kunci urutan/seleksi, seperti ujung kanan, rasio v/w, atau profit.</li><li>Langkah 3: Uji setiap kandidat dengan counterexample kecil (n = 3..4) untuk menggugurkan hipotesis salah.</li><li>Langkah 4: Buktikan kandidat terbaik dengan Stays Ahead, Exchange Argument, atau aksioma Matroid.</li><li>Langkah 5: Pilih struktur data paling ringan (Sort, Heap, Deque, atau DSU) dan periksa kasus tepi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kerangka 5-Langkah Desain Greedy adalah prosedur terstandar untuk memvalidasi keamanan pilihan lokal sebelum menulis kode implementasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Aturan emas validasi: Jangan pernah menulis kode Greedy sebelum melewati uji (Counterexample n ≤ 4) + (Sketsa Bukti Stays Ahead / Exchange / Matroid).</p>
<h4>Contoh &amp; latihan</h4><p>Terapkan pada masalah Minimum Number of Taps to Open to Water a Garden (rentang [0, n], tiap keran i menyiram [i-r[i], i+r[i]]): (1) Penutupan sekuensial [0, n]; (2) Kandidat kunci: panjang jangkauan terlebar vs batas kanan terjauh dari titik sambung; (3) Jangkauan terlebar gagal jika tidak menyambung dari 0; (4) Batas kanan terjauh dari cur terjamin oleh Stays Ahead (identik Interval Covering 4.E); (5) Ubah tiap keran menjadi max_reach[start] dalam O(n) sehingga total waktu menjadi O(n)! Latihan: Terapkan 5 langkah pada masalah Assign Mice to Holes.</p>
<h4>Batas Cakupan</h4><p>Fokus pada metodologi desain Greedy; kerangka desain rekurensi DP ada di Buku 08 Bab 18.A.</p>
<h4>Keterkaitan</h4><p>Menyintesis seluruh metode Bab 1–17 menjadi alur kerja praktis, sebelum memperdalam teknik penemuan kunci urut di 18.B. Sumber: Kleinberg &amp; Tardos, Algorithm Design (2005) §4.1–§4.2; Erickson, Algorithms (2019) §4.3.</p>
<h4>Kesalahan umum</h4><p>Langsung menerapkan ide Greedy pertama tanpa mengujinya dengan minimal 3 kasus penyangkal kecil.</p>
</details>
<details>
<summary><h3>B. Uji Cepat Pemilihan Aturan Urut (Sort Key Discovery)</h3></summary>
<p><strong>Catatan:</strong> Mengenali pola penentuan kunci pengurutan berdasarkan tujuan: maksimasi jumlah, minimasi keterlambatan, atau minimasi jumlah tertimbang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan fungsi objektif ke kandidat kunci pengurutan (f_i, s_i, d_i, w_i/t_i, a+b).</p>
<h4>Poin bahasan</h4><ul><li>Maksimasi interval tak-bertumpuk atau titik penusuk: urutkan ujung kanan f_i menaik.</li><li>Menampung semua interval dalam ruang minimum atau menutupi [0, T]: urutkan ujung kiri s_i menaik.</li><li>Minimasi keterlambatan maksimum L_max: urutkan tenggat d_i menaik; minimasi ∑ w_i·C_i: urutkan rasio w_i/t_i menurun.</li><li>Konkatenasi string terbesar: komparator (a+b) &gt; (b+a); transaksi berbiaya tetap: urutkan selisih atau profit menurun.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sort Key Discovery adalah teknik menurunkan aturan pengurutan optimal dari pertidaksamaan Exchange Argument pada dua elemen bersebelahan (i, j).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk masalah penjadwalan/pengurutan umum, tulis biaya urutan (i, j) vs (j, i), sederhanakan suku yang saling menghilangkan, lalu pisahkan variabel i ke kiri dan j ke kanan tanda pertidaksamaan untuk menemukan kunci pengurutan eksak!</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan dua monster dalam permainan memberi kerusakan d_i tiap detik dan butuh t_i pukulan untuk dikalahkan. Jika melawan i lalu j, total kerusakan = d_i·t_i + d_j·(t_i + t_j); melawan j lalu i = d_j·t_j + d_i·(t_j + t_i). Selisih menunjukkan (i lalu j) lebih kecil jika d_j·t_i ≤ d_i·t_j ⇒ d_i/t_i ≥ d_j/t_j! Latihan: Turunkan kunci pengurutan untuk masalah menara balok di mana balok ke-i punya berat w_i dan kekuatan topang s_i.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pencarian kunci urut 1D; optimasi tanpa sifat urutan total (total order) tidak dapat diselesaikan dengan satu pengurutan.</p>
<h4>Keterkaitan</h4><p>Menyediakan alat aljabar cepat dari Langkah 2 kerangka 18.A, sebelum menyandingkan D&amp;C, DP, dan Greedy di 18.C. Sumber: Erickson, Algorithms (2019) §4.1–§4.3; Laaksonen, Competitive Programmer's Handbook (2018) Bab 6.</p>
<h4>Kesalahan umum</h4><p>Menebak kunci urutan secara intuitif, misalnya berdasarkan s_i - w_i, tanpa menurunkan pertidaksamaan pertukaran dua elemen.</p>
</details>
<details>
<summary><h3>C. Matriks Perbandingan Paradigma: D&amp;C (Buku 07) vs DP (Buku 08) vs Greedy (Buku 09)</h3></summary>
<p><strong>Catatan:</strong> Merangkum perbedaan struktural tiga paradigma utama pada Rumpun Desain dan Analisis Algoritma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih D&C, DP, atau Greedy berdasarkan struktur submasalahnya.</p>
<h4>Poin bahasan</h4><ul><li>Divide and Conquer (Buku 07): submasalah saling lepas (disjoint), diselesaikan top-down lalu digabung (Merge Sort, Closest Pair, FFT).</li><li>Dynamic Programming (Buku 08): submasalah tumpang tindih (overlapping); evaluasi semua cabang dan simpan hasilnya dalam tabel (0/1 Knapsack, LCS, Edit Distance).</li><li>Greedy (Buku 09): satu pilihan lokal aman menyusutkan submasalah tanpa mengevaluasi cabang lain (Fractional Knapsack, Activity Selection, Huffman, MST).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks Perbandingan Paradigma mengklasifikasikan algoritma polinomial berdasarkan ketergantungan antar-submasalah dan jumlah cabang keputusan yang wajib dieksplorasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kompleksitas tipikal: D&amp;C O(n log n) via Teorema Master (Buku 06); DP O(n²) atau O(nW); Greedy O(n log n) atau O(n).</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan 3 varian masalah jalur/pemilihan: (1) Mencari pasangan titik terdekat di bidang 2D → D&amp;C (submasalah belahan kiri/kanan lepas, Buku 07). (2) Activity Selection tak-berbobot → Greedy O(n log n) (pilihan finish terawal aman, Buku 09 Bab 2.B). (3) Weighted Interval Scheduling berbobot sebarang → DP O(n log n) (pilihan lokal tidak aman, harus bandingkan ambil vs lewati di Buku 08 Bab 4.A). Latihan: Klasifikasikan masalah Huffman Coding vs Optimal Binary Search Tree ke dalam matriks ini.</p>
<h4>Batas Cakupan</h4><p>Fokus pada klasifikasi tiga paradigma polinomial utama; ruang pencarian eksponensial dibahas di 18.D–E dan Buku 10.</p>
<h4>Keterkaitan</h4><p>Menyambungkan Buku 07, Buku 08, dan Buku 09 dalam satu peta terpadu, lalu menjelaskan batas di mana ketiganya gagal di 18.D. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §14.3 &amp; §15.2; Kleinberg &amp; Tardos, Algorithm Design (2005) Bab 4–6.</p>
<h4>Kesalahan umum</h4><p>Memakai DP O(n²) pada masalah yang terbukti memiliki Greedy O(n log n), atau Greedy pada varian berbobot yang memerlukan DP.</p>
</details>
<details>
<summary><h3>D. Kapan Tidak Ada Pilihan Lokal Aman maupun Substruktur Polinomial</h3></summary>
<p><strong>Catatan:</strong> Mengenali masalah kombinatorial keras (N-Queens, Sudoku, Graph Coloring, Subset Sum besar) tanpa sifat pilihan Greedy atau ruang state DP polinomial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali masalah yang menuntut eksplorasi penuh ruang pencarian beserta pemangkasan (pruning).</p>
<h4>Poin bahasan</h4><ul><li>Tanpa Greedy-Choice Property, pilihan posisi ratu pertama di N-Queens dapat menggagalkan penempatan berikutnya.</li><li>Tanpa state DP polinomial, kendala siklik penuh pada Sudoku atau Graph Coloring melampaui state berdimensi kecil.</li><li>Kegagalan kedua paradigma menandai batas algoritma konstruktif sekali jalan dan menuntut pencarian sistematis (systematic search).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Masalah Pencarian Kombinatorial Penuh terjadi ketika keputusan di langkah awal berinteraksi non-lokal dengan kendala global sehingga validitas hanya dapat dipastikan dengan mencoba dan membatalkan (undo) cabang yang gagal.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika ruang keadaan berorde O(b^d) tanpa pengurangan state polinomial dan tanpa sifat Matroid/Stays Ahead, biaya terburuk tetap eksponensial dan optimasi bergeser ke teknik pemangkasan (Constraint Propagation / Bounding).</p>
<h4>Contoh &amp; latihan</h4><p>Pada teka-teki N-Queens berukuran 4×4: jika algoritma rakus menempatkan ratu baris 0 di kolom 0 (pojok kiri atas), maka baris 1 hanya bisa di kolom 2 atau 3. Taruh di kolom 2 → baris 2 langsung BUNTU (semua kolom 0..3 terancam)! Tanpa mekanisme mundur (backtrack) untuk mencoba kolom 1 di baris 0, algoritma Greedy langsung gagal menemukan solusi valid [(0,1), (1,3), (2,0), (3,2)]. Latihan: Jelaskan mengapa tabel DP tidak praktis untuk menyusun papan Sudoku 9×9.</p>
<h4>Batas Cakupan</h4><p>Fokus pada batas kemampuan Greedy dan DP; algoritma pemecahan lengkap menjadi materi utama Buku 10.</p>
<h4>Keterkaitan</h4><p>Menjembatani batas paradigma konstruktif (Buku 08–09) menuju paradigma pencarian dan pemangkasan pada penutup 18.E dan Buku 10. Sumber: Russell &amp; Norvig, Artificial Intelligence Ed. 4 (2020) Bab 6; Skiena, Algorithm Design Manual Ed. 3 (2020) Bab 9.</p>
<h4>Kesalahan umum</h4><p>Mencari aturan Greedy ajaib untuk masalah NP-Complete seperti Graph 3-Coloring atau N-Queens.</p>
</details>
<details>
<summary><h3>E. Transisi Menuju Eksplorasi Ruang Pencarian dan Pemangkasan di Buku 10 (Backtracking)</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan undo eksplisit, State Space Tree, Constraint Satisfaction, dan Branch-and-Bound di Buku 10 sebagai penutup paradigma Greedy.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan keputusan permanen Greedy (tanpa undo) dari Backtracking (dengan undo) dan pemangkasan cabang.</p>
<h4>Poin bahasan</h4><ul><li>Greedy melarang pembatalan (no-undo), sedangkan Backtracking (Buku 10) menjadikan choose-explore-unchoose inti algoritma.</li><li>Jelajahi Pohon Ruang Keadaan (State Space Tree) dengan DFS dan pangkas dini memakai batas kelayakan (Constraint Propagation) atau batas nilai optimal (Branch-and-Bound).</li><li>Heuristik Greedy tetap berguna di Buku 10 untuk membentuk batas awal (upper/lower bound) dan mengurutkan cabang (MRV / heuristic ordering).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transisi Greedy ke Backtracking menandai pergeseran dari pengambilan satu lintasan tunggal pada pohon keputusan ke penelusuran sistematis seluruh lintasan layak yang dipangkas secara cerdas.</p>
<h4>Rumus &amp; prosedur</h4><p>Kerangka Backtracking (Buku 10): backtrack(state): jika is_goal(state) catat solusi; untuk tiap pilihan c di candidates(state): jika is_valid(state, c): apply(c); backtrack(state); undo(c).</p>
<h4>Contoh &amp; latihan</h4><p>Pada 0/1 Knapsack berukuran n = 40 dengan bobot besar W = 10^12 (di mana DP O(nW) mustahil dan Greedy rasio hanya memberi batas bawah), Fractional Knapsack Greedy dari Bab 5.A dipakai di setiap simpul pohon pencarian Branch-and-Bound sebagai batas atas (upper bound) optimistik! Misal barang [(w=4,v=40), (w=7,v=42), (w=5,v=25), (w=3,v=12)] dengan kapasitas W=10 dan rasio nilai/bobot [10, 6, 5, 4]: saat mengambil barang 1 (v=40, sisa W=6), batas atas Fractional = 40 + 6·6 = 76; jika cabang tanpa barang 1 mengambil barang 2 (w=7, v=42, sisa W=3) lalu pecahan barang 3, batas atasnya 42 + 3·5 = 57 &lt; 65 (misal solusi sah yang sudah ditemukan pada cabang kiri yaitu barang 1 + barang 3 = 40 + 25 = 65), sehingga seluruh subpohon kanan langsung dipangkas! Teknik lengkap ini dibahas tuntas di Buku 10. Latihan: Mengapa batas atas Fractional Knapsack selalu ≥ nilai 0/1 Knapsack pada subpohon yang sama?</p>
<h4>Batas Cakupan</h4><p>Fokus pada pengantar konseptual menuju Buku 10; implementasi N-Queens, Sudoku, Permutasi, dan Branch-and-Bound dibahas di Buku 10.</p>
<h4>Keterkaitan</h4><p>Menutup Buku 09 dengan menghubungkan seluruh fondasi Greedy langsung menuju pembukaan Buku 10 (Backtracking: N-Queens dan Sudoku). Sumber: Horowitz dkk., Fundamentals of Computer Algorithms Ed. 2 (2008) Bab 7–8; Skiena, Algorithm Design Manual Ed. 3 (2020) Bab 9.</p>
<h4>Kesalahan umum</h4><p>Menganggap Greedy tak berguna pada NP-Hard, padahal batas atas/bawah Greedy menjadi alat pemangkasan utama Branch-and-Bound Buku 10.</p>
</details>
</details>
