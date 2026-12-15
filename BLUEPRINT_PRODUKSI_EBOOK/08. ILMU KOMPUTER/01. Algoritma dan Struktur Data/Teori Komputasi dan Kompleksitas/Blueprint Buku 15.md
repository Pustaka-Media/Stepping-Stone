<h1>NP-Completeness: SAT, Clique, dan Reduction</h1>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> NP-completeness (P, NP, NP-complete, NP-hard; SAT, k-clique, independent set, TSP; Cook-Levin theorem; reduksi); aplikasi (optimasi, cryptography sekilas). TIDAK membahas mesin Turing (dibahas di Buku 14)</p>

<details>
<summary><h2>Bab 1: Taksonomi Masalah Komputasi, Ukuran Masukan, dan Kompleksitas Waktu</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan jenis masalah komputasi, konvensi ukuran masukan biner, dan fungsi pertumbuhan waktu sebagai landasan kelas kompleksitas. Ruang lingkupnya berhenti pada klasifikasi efisiensi asimtotik sebelum memasuki definisi formal kelas P di Bab 2.</p>

  <details>
  <summary><h3>A. Masalah Keputusan, Pencarian, dan Optimasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Masalah Keputusan, Pencarian, dan Optimasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan keluaran ya atau tidak pada masalah keputusan dari keluaran nilai ekstrem pada masalah optimasi serta merumuskan cara mengubah optimasi menjadi versi keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi masalah keputusan sebagai pemetaan himpunan string masukan ke himpunan nilai Boolean {0, 1}.</li>
    <li>Perbedaan masalah pencarian (menemukan struktur solusi) dan masalah optimasi (meminimalkan atau memaksimalkan fungsi objektif).</li>
    <li>Teknik transformasi masalah optimasi ke keputusan dengan menambahkan parameter ambang batas k atau B.</li>
    <li>Hubungan kompleksitas waktu antara versi keputusan dan optimasi melalui pencarian biner.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu bahasa L atas alfabet biner Sigma = {0, 1} merepresentasikan masalah keputusan di mana masukan x diterima jika dan hanya jika x anggota L (Sipser, 2012, Bab 7.1). Masalah optimasi memetakan instans I ke solusi layak s dengan nilai biaya c(s) minimum atau maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk masalah minimasi f(I) dengan rentang bilangan bulat [0, M], versi keputusan bertanya apakah terdapat solusi s dengan c(s) ≤ B. Jika versi keputusan dapat dijawab dalam waktu T(n), maka nilai optimal ditemukan dalam O(log M * T(n)) langkah melalui pencarian biner (Cormen et al., 2022, Bab 34.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan graf G dengan bobot sisi bulat positif dan total bobot 64. Pertanyaan optimasi mencari tur terpendek, sedangkan versi keputusan menanyakan apakah terdapat tur dengan panjang total paling banyak B = 28. Jika B = 28 dijawab ya dan B = 27 dijawab tidak, nilai optimal adalah 28. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman linear atau metode simpleks; fokus terbatas pada taksonomi formal masalah komputasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi seluruh teori NP-completeness yang secara baku didefinisikan atas bahasa keputusan sebelum diperluas ke masalah optimasi di Bab 14 dan Bab 17. Sumber: Sipser (2012, Bab 7.1); Cormen et al. (2022, Bab 34.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap versi optimasi lebih mudah daripada versi keputusan, padahal jika versi keputusan saja sukar diselesaikan, versi optimasi tidak mungkin lebih cepat.</p>

  </details>

  <details>
  <summary><h3>B. Pengkodean Biner dan Ukuran Masukan n</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pengkodean Biner dan Ukuran Masukan n.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung panjang representasi biner dari struktur diskrit seperti bilangan bulat, graf, dan formula logika secara presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi pengkodean standar &lt;O&gt; untuk objek matematika menjadi untai biner.</li>
    <li>Panjang pengkodean bilangan bulat N dalam basis 2 sebesar floor(log2(N)) + 1 bit.</li>
    <li>Perbandingan representasi graf: matriks ketetanggaan berukuran O(|V|^2) versus daftar ketetanggaan O(|V| + |E|).</li>
    <li>Dampak perubahan pengkodean biner ke unari terhadap fungsi kompleksitas waktu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran masukan n = |&lt;I&gt;| adalah jumlah bit dalam representasi biner wajar dari instans I (Garey & Johnson, 1979, Bab 2.1). Pengkodean disebut wajar (reasonable) apabila panjang antar-representasi berbeda paling banyak faktor polinomial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bilangan bulat positif N ≥ 2, panjang biner adalah L(N) = ceil(log2(N + 1)), sedangkan pengkodean unari membutuhkan N bit. Akibatnya, algoritma berwaktu O(N) memakan waktu O(2^{L(N)}) terhadap panjang masukan biner L(N) (Arora & Barak, 2009, Bab 1.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah graf berarah dengan 12 simpul dan 20 sisi membutuhkan 144 bit pada matriks ketetanggaan biner, atau sekitar 20 * 2 * 4 = 160 bit pada daftar ketetanggaan. Sebaliknya, bilangan bulat N = 1.048.576 hanya memakan 21 bit dalam biner, bukan 1.048.576 bit. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengkodean bilangan titik mengambang IEEE 754 maupun kompresi data entropi.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan arti kata polinomial pada seluruh definisi P dan NP, serta menjadi kunci untuk memahami pseudopolynomial time pada Bab 15. Sumber: Garey & Johnson (1979, Bab 2.1); Arora & Barak (2009, Bab 1.2).</p>

  </details>

  <details>
  <summary><h3>C. Pertumbuhan Asimtotik Polinomial vs Eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pertumbuhan Asimtotik Polinomial vs Eksponensial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan laju pertumbuhan fungsi waktu polinomial n^k terhadap fungsi eksponensial c^n untuk menentukan kelayakan komputasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi asimtotik Big-O, Omega, dan Theta untuk mengukur batas atas dan batas bawah langkah eksekusi.</li>
    <li>Perbandingan numerik antara n^3, n^5, 2^n, dan n! pada ukuran masukan n = 20 hingga n = 100.</li>
    <li>Ketahanan fungsi polinomial terhadap operasi penjumlahan, perkalian, dan komposisi fungsi.</li>
    <li>Mengapa peningkatan kecepatan perangkat keras seribu kali lipat hanya menambah konstanta kecil pada ukuran masukan algoritma eksponensial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi T(n) tumbuh secara polinomial jika terdapat konstanta c, k > 0 sehingga T(n) ≤ c * n^k untuk semua n ≥ n0 (Cormen et al., 2022, Bab 3.2). Pertumbuhan eksponensial berarti T(n) ≥ a^n untuk suatu konstanta a > 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika komputer melakukan 10^9 operasi per detik dan waktu eksekusi dibatasi 3.600 detik (3,6 * 10^12 operasi), ukuran maksimum n untuk T(n) = 2^n memenuhi 2^n ≤ 3,6 * 10^12, yakni n ≤ 41. Jika kecepatan naik 1.000 kali, batas hanya naik sebesar log2(1000) sekitar 10 menjadi n ≤ 51 (Garey & Johnson, 1979, Bab 1.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 50, algoritma O(n^3) memerlukan 125.000 langkah (kurang dari 1 milidetik), sedangkan algoritma O(2^n) memerlukan 1,125 * 10^15 langkah (sekitar 13 hari pada kecepatan 10^9 operasi per detik). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleksitas kasus rata-rata atau analisis teramortisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi kuantitatif mengapa masalah di kelas P dianggap layak diselesaikan secara praktis dibanding masalah eksponensial. Sumber: Garey & Johnson (1979, Bab 1.2); Cormen et al. (2022, Bab 3.2).</p>

  </details>

  <details>
  <summary><h3>D. Kelas Waktu Deterministik DTIME(f(n))</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Kelas Waktu Deterministik DTIME(f(n)).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan definisi kelas waktu deterministik DTIME(f(n)) dan posisi kelas P sebagai gabungan seluruh kelas waktu polinomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian fungsi waktu terkonstruksi (time-constructible function) t(n).</li>
    <li>Definisi DTIME(t(n)) sebagai himpunan bahasa yang diputuskan dalam O(t(n)) langkah.</li>
    <li>Invariansi polinomial antar model komputasi deterministik standar (RAM, multitaip, pita tunggal).</li>
    <li>Teorema Hierarki Waktu secara ringkas untuk menunjukkan adanya pemisahan kelas waktu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DTIME(t(n)) adalah himpunan seluruh bahasa keputusan L yang memiliki algoritma deterministik yang berhenti dalam paling banyak O(t(n)) langkah untuk setiap masukan berpanjang n (Sipser, 2012, Bab 7.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelas P didefinisikan sebagai gabungan terhitung P = union_{k ≥ 1} DTIME(n^k). Simulasi antar model deterministik standar memicu perlambatan paling banyak kuadratik atau kubik, yaitu dari T(n) menjadi O(T(n)^2) atau O(T(n)^3) (Arora & Barak, 2009, Bab 1.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada masukan berpanjang n = 1.000, Merge Sort melakukan sekitar 1.000 * 10 = 10.000 perbandingan (DTIME(n log n) ⊆ P), sedangkan pengecekan seluruh himpunan bagian atas 30 elemen membutuhkan 2^30 = 1.073.741.824 langkah (DTIME(2^n)). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi detail pita dan head mekanis model abstrak (dibahas pada Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka formal sebelum kita mendefinisikan kelas nondeterministik NTIME(t(n)) dan kelas NP pada Bab 3. Sumber: Sipser (2012, Bab 7.1); Arora & Barak (2009, Bab 1.4).</p>

  </details>

  <details>
  <summary><h3>E. Tesis Cobham-Edmonds dan Batas Kepraktisan</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Tesis Cobham-Edmonds dan Batas Kepraktisan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi Tesis Cobham-Edmonds sebagai konvensi ilmiah untuk menyamakan masalah efisien dengan kelas P beserta pengecualian praktisnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latar belakang historis Alan Cobham (1965) dan Jack Edmonds (1965) tentang komputasi yang layak.</li>
    <li>Alasan kelas P dipilih sebagai model matematika untuk masalah yang dapat diselesaikan secara efisien.</li>
    <li>Pengecualian praktis: algoritma O(n^{100}) secara teknis masuk P namun tidak layak dijalankan.</li>
    <li>Pengecualian sebaliknya: algoritma eksponensial pada kasus terburuk yang cepat di dunia nyata (seperti pemecah SAT).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tesis Cobham-Edmonds menyatakan bahwa sebuah masalah dapat diselesaikan secara layak (tractable) jika dan hanya jika terdapat algoritma berwaktu polinomial yang memutuskannya, yakni masalah tersebut berada di dalam kelas P (Kleinberg & Tardos, 2005, Bab 8.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria polinomial menjamin ketertutupan terhadap komposisi subrutin: memanggil prosedur O(n^a) sebanyak O(n^b) kali dengan masukan membesar maksimal O(n^c) tetap menghasilkan waktu total O(n^{b + a*c}), yang masih polinomial (Sipser, 2012, Bab 7.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bilangan 512-bit, AKS dengan batas teoretis n^6 membutuhkan sekitar 512^6 sekitar 1,8 * 10^16 operasi, sedangkan Miller-Rabin k = 40 iterasi dalam O(k * n^3) hanya butuh 40 * 512^3 sekitar 5,4 * 10^9 operasi. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleksitas kuantum (BQP) atau model komputasi analog.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan motivasi di balik pencarian pembuktian apakah suatu masalah berada di P atau NP-Complete. Sumber: Kleinberg & Tardos (2005, Bab 8.1); Sipser (2012, Bab 7.2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua anggota kelas P dengan kode yang pasti cepat di produksi tanpa memeriksa derajat polinomial dan konstanta tersembunyinya.</p>

  </details>

  <details>
  <summary><h3>F. Peta Relasi Kelas P, NP, dan NP-Complete</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Peta Relasi Kelas P, NP, dan NP-Complete.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan hubungan himpunan antara kelas P, NP, co-NP, NP-Complete, dan NP-Hard di bawah asumsi P != NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram Euler hubungan kelas kompleksitas pada skenario P != NP versus skenario P = NP.</li>
    <li>Kedudukan masalah NP-Complete sebagai masalah paling sukar di dalam NP.</li>
    <li>Posisi kelas NP-Hard yang meluas keluar dari batas NP.</li>
    <li>Keberadaan kandidat masalah NP-Intermediate jika P != NP.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam teori kompleksitas waktu, P adalah himpunan masalah yang dapat diselesaikan cepat, NP adalah himpunan masalah yang solusinya dapat diverifikasi cepat, dan NP-Complete adalah himpunan masalah di NP yang menjadi tujuan reduksi seluruh masalah NP lainnya (Cormen et al., 2022, Bab 34.0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan inklusi dasar yang telah terbukti tanpa syarat adalah P ⊆ NP ⊆ EXP dan P ⊆ co-NP ⊆ EXP, di mana EXP = union_{k ≥ 1} DTIME(2^{n^k}). Jika terdapat satu saja bahasa L di NP-Complete yang juga anggota P, maka P = NP = co-NP (Arora & Barak, 2009, Bab 2.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk graf 6 simpul, Dijkstra mencari jalur terpendek dalam ≤ 36 operasi (kelas P), 3-SAT dengan 4 variabel diverifikasi dalam ≤ 12 evaluasi literal (NPC), dan optimasi biaya tur terpendek bernilai integer 23 berada di NP-Hard. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelas kompleksitas ruang seperti PSPACE atau L.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta navigasi utama bagi pembaca sebelum mempelajari setiap kelas secara mendalam pada Bab 2 hingga Bab 16. Sumber: Cormen et al. (2022, Bab 34.0); Arora & Barak (2009, Bab 2.2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kelas Kompleksitas P dan Algoritma Waktu Polinomial</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas struktur aljabar kelas P serta studi kasus algoritma polinomial klasik sebagai pembanding langsung terhadap masalah NP-Complete. Pembahasan difokuskan pada bukti keanggotaan dalam P tanpa masuk ke optimasi lanjut.</p>

  <details>
  <summary><h3>A. Definisi Formal dan Sifat Ketertutupan Kelas P</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Definisi Formal dan Sifat Ketertutupan Kelas P.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kelas P tertutup terhadap operasi gabungan, irisan, komplemen, dan konkatenasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian L1 union L2 dan L1 intersect L2 berada di P jika L1, L2 anggota P.</li>
    <li>Pembuktian komplemen L_bar berada di P melalui pembalikan keputusan ya dan tidak.</li>
    <li>Pembuktian konkatenasi L1 . L2 berada di P dengan teknik pemrograman dinamis atas titik potong string.</li>
    <li>Pembuktian bintang Kleene L* berada di P dengan memelihara tabel keterjangkauan prefiks.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas P tertutup terhadap operasi biner maupun uner apabila hasil operasi atas bahasa di P tetap dapat diputuskan dalam waktu polinomial terhadap panjang masukan n (Sipser, 2012, Bab 7.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji apakah w = w1...wn berada di L1 . L2, uji seluruh n + 1 kemungkinan pemisahan i in [0, n]. Total waktu adalah sum_{i=0}^n (T1(i) + T2(n - i)) = O(n * (T1(n) + T2(n))), yang tetap polinomial (Sipser, 2012, Teorema 7.14). Untuk L*, bangun tabel Boolean T[i] (apakah prefiks w[1..i] in L*) dengan T[0] = True dan T[i] = OR_{j=0}^{i-1} (T[j] AND w[j+1..i] in L), memakan waktu O(n^2 * T_L(n)) yang tetap polinomial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan L1 = {x | jumlah digit mod 3 = 0} dan L2 = {x | berakhir '0'}. Untuk string w = '1230' (n = 4), pemisahan i = 3 memberi x = '123' (jumlah 6 mod 3 = 0, di L1) dan y = '0' (di L2), sehingga w in L1 . L2 terverifikasi pada pemisahan ke-4 dari 5 pemisahan. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketertutupan terhadap homomorfisme umum karena tidak selalu menjaga keanggotaan di P.</p>

  <h4>Keterkaitan</h4>
  <p>Sifat komplemen pada kelas P kontras langsung dengan ketidakpastian NP = co-NP yang akan dibahas pada Bab 4. Sumber: Sipser (2012, Bab 7.2).</p>

  </details>

  <details>
  <summary><h3>B. Jalur Terpendek dan Pohon Merentang Minimum dalam P</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Jalur Terpendek dan Pohon Merentang Minimum dalam P.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan masalah jalur terpendek dan MST dapat diselesaikan dalam waktu polinomial meskipun jumlah jalurnya eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa jumlah total jalur sederhana antara dua simpul bisa mencapai O(n!) namun tetap dapat dicari efisien.</li>
    <li>Prinsip substruktur optimal pada algoritma Dijkstra dan Bellman-Ford.</li>
    <li>Sifat potongan (cut property) pada algoritma Kruskal dan Prim untuk Minimum Spanning Tree.</li>
    <li>Perbandingan kompleksitas PATH terhadap masalah Longest Path yang bersifat NP-Hard.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah PATH = {&lt;G, s, t&gt; | graf G memiliki lintasan dari simpul s ke t} dan masalah MST keputusan = {&lt;G, B&gt; | G memiliki pohon merentang dengan total bobot ≤ B} keduanya merupakan anggota kelas P (Cormen et al., 2022, Bab 34.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pencarian BFS menyelesaikan PATH dalam O(|V| + |E|). Algoritma Kruskal menyelesaikan MST dalam O(|E| log |E|) menggunakan struktur disjoint-set, jauh lebih kecil dari batas polinomial berderajat tinggi (Cormen et al., 2022, Bab 21 & 22).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan graf 4 simpul {A,B,C,D} dengan 5 sisi: (A,B)=2, (B,C)=3, (A,C)=4, (C,D)=1, (B,D)=5. Kruskal mengurutkan sisi menjadi (C,D)=1, (A,B)=2, (B,C)=3, lalu memilih ketiganya sehingga diperoleh MST berbiaya total 1 + 2 + 3 = 6. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma jarak terpendek semua pasangan dengan bobot negatif secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding kontras terhadap Hamiltonian Path (Bab 13) dan Traveling Salesperson Problem (Bab 14) yang keduanya NP-Complete. Sumber: Cormen et al. (2022, Bab 21, 22, 34.1).</p>

  </details>

  <details>
  <summary><h3>C. Pemrograman Dinamis Polinomial dan Batasnya</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pemrograman Dinamis Polinomial dan Batasnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan masalah pemrograman dinamis yang benar-benar polinomial seperti CYK dari yang berwaktu pseudopolynomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat utama agar tabel DP berukuran polinomial terhadap panjang bit masukan n.</li>
    <li>Contoh masalah DP polinomial murni: rantai perkalian matriks dan Edit Distance.</li>
    <li>Mengapa tabel DP berukuran n * W pada Knapsack tidak selalu masuk kelas P.</li>
    <li>Indikasi adanya tumpangan submasalah yang menjaga ruang keadaan tetap polinomial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu algoritma pemrograman dinamis berada di kelas P jika jumlah submasalah berbeda dan waktu transisi tiap submasalah keduanya dibatasi polinomial dalam panjang bit masukan n (Kleinberg & Tardos, 2005, Bab 6 & 8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada algoritma Edit Distance dua string berpanjang m dan k, ukuran tabel adalah (m + 1) * (k + 1) dan waktu per sel O(1), menghasilkan waktu total O(m * k) ≤ O(n^2) di mana n = m + k (Kleinberg & Tardos, 2005, Bab 6.6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung Edit Distance antara dua kata berpanjang 100 membutuhkan sekitar 10.000 sel. Sebaliknya, tabel DP Subset Sum dengan target T = 10^18 dan 50 elemen memerlukan 50 * 10^18 sel walaupun panjang masukan hanya beberapa ratus bit. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi ruang memori DP atau metode Knuth-Yao.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara awal mengapa Knapsack dan Subset Sum tetap NP-Complete di Bab 15 meskipun memiliki solusi DP. Sumber: Kleinberg & Tardos (2005, Bab 6 & 8).</p>

  </details>

  <details>
  <summary><h3>D. Masalah RELPRIME dan Pengujian Keprimaan dalam P</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Masalah RELPRIME dan Pengujian Keprimaan dalam P.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keanggotaan algoritma teori bilangan seperti Euklides dan AKS di kelas P berdasarkan panjang bit masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran waktu algoritma Euklides untuk FPB(a, b) terhadap log2(a) + log2(b).</li>
    <li>Pembuktian penurunan nilai sisa pembagian setiap dua iterasi pada algoritma Euklides.</li>
    <li>Status keanggotaan PRIMES = {p | p bilangan prima} sebelum dan sesudah terobosan AKS (2002).</li>
    <li>Perbedaan status PRIMES (di dalam P) dengan COMPOSITE/FACTORING (belum diketahui di P).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah RELPRIME = {&lt;x, y&gt; | FPB(x, y) = 1} dan PRIMES = {&lt;p&gt; | p prima} berada di kelas P karena dapat diputuskan dalam waktu polinomial terhadap jumlah bit representasi angkanya (Sipser, 2012, Bab 7.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada algoritma Euklides, nilai argumen kedua b menyusut sekurang-kurangnya setengahnya setiap dua langkah: b_{k+2} < b_k / 2. Oleh karena itu jumlah iterasi maksimal adalah 2 * log2(b) = O(n), dengan setiap modulo memakan O(n^2) operasi bit, total O(n^3) (Sipser, 2012, Teorema 7.15).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menguji apakah 1.000.000.007 dan 1.000.000.009 relatif prima hanya butuh kurang dari 5 langkah pembagian Euklides, bukan 10^9 kali pengecekan pembagi. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema polinomial siklotomik pada algoritma AKS secara aljabar penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting untuk memahami asimetri antara keprimaan (mudah) dan pemfaktoran bilangan besar pada kriptografi RSA di Bab 18. Sumber: Sipser (2012, Bab 7.2); Arora & Barak (2009, Bab 1.6).</p>

  </details>

  <details>
  <summary><h3>E. Batas Kemampuan P pada Masalah Pencarian Kombinatorial</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Batas Kemampuan P pada Masalah Pencarian Kombinatorial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi tanda struktural yang membuat suatu masalah graf atau logika melampaui kemampuan algoritma serakah dan DP polinomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan Shortest Path (di P) vs Longest Simple Path (NP-Hard).</li>
    <li>Perbandingan Minimum Cut (di P) vs Maximum Cut (NP-Hard).</li>
    <li>Pengantar singkat batas syarat lokal (misal Eulerian vs Hamiltonian, dibahas rinci di Bab 13.E).</li>
    <li>Fenomena ledakan kombinatorial ketika kendala lokal bertumpuk menjadi kendala global.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan kelas P terhenti ketika struktur masalah tidak lagi mengizinkan dekomposisi lokal bebas konflik, sehingga setiap keputusan variabel di satu lokasi memengaruhi syarat kelayakan di seluruh bagian masukan (Garey & Johnson, 1979, Bab 1.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada Min-Cut, Teorema Max-Flow Min-Cut menyelesaikannya dalam O(|V| * |E|^2) anggota P. Sebaliknya, pada Longest Simple Path dan Max-Cut, tidak ada substruktur optimal lokal bebas siklus sehingga pencarian memaksa pelacakan himpunan simpul yang telah dikunjungi (Garey & Johnson, 1979, Bab 1.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf 4 simpul {1,2,3,4} dengan bobot sisi seragam 1 pada semua 6 pasang sisi (K_4), Min-Cut bernilai 3 sisi, sedangkan mencari Max-Cut (mempartisi simpul agar sisi lintas potongan maksimal) menghasilkan 4 sisi lintas partisi {1,2} vs {3,4}. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma heuristik atau metaheuristik untuk masalah kombinatorial.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi kebutuhan akan kelas NP untuk menampung masalah-masalah kombinatorial yang jawabannya mudah dicek meski sukar dicari. Sumber: Garey & Johnson (1979, Bab 1.1-1.2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira masalah yang bunyinya mirip (seperti jalur terpendek dan jalur terpanjang) selalu berada di kelas kompleksitas yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kelas NP, Verifikator Polinomial, dan Sertifikat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan kelas NP dari dua sudut pandang yang setara: verifikator polinomial atas sertifikat dan komputasi nondeterministik berwaktu polinomial.</p>

  <details>
  <summary><h3>A. Verifikator Waktu Polinomial dan Sertifikat</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Verifikator Waktu Polinomial dan Sertifikat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan definisi formal kelas NP menggunakan verifikator deterministik V(x, c) dan sertifikat c berpanjang polinomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran masukan x dan bukti tambahan (sertifikat atau witness) c pada verifikator V.</li>
    <li>Syarat panjang sertifikat |c| ≤ p(|x|) untuk suatu polinomial p.</li>
    <li>Syarat waktu eksekusi V(x, c) harus polinomial terhadap |x|.</li>
    <li>Makna kuantor eksistensial: x anggota L jika dan hanya jika ada minimal satu sertifikat c yang diterima V.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahasa L berada dalam NP jika terdapat algoritma verifikator deterministik V berwaktu polinomial dan polinomial p sehingga L = {x | terdapat c dengan |c| ≤ p(|x|) dan V(x, c) menerima} (Arora & Barak, 2009, Definisi 2.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika panjang masukan adalah n = |x|, maka batas panjang sertifikat adalah |c| ≤ c1 * n^{k1} dan waktu verifikasi T_V(|x| + |c|) ≤ c2 * n^{k2}. Perhatikan bahwa jika x bukan anggota L, V wajib menolak untuk semua kemungkinan sertifikat c (Sipser, 2012, Definisi 7.18).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk masalah COMPOSITE(N), bilangan N = 221 memiliki panjang 8 bit. Sertifikatnya adalah faktor c = 13 (4 bit). Verifikator cukup membagi 221 dengan 13 dan mengecek 1 < 13 < 221 serta sisa pembagian 0, selesai dalam beberapa operasi bit. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas verifikator probabilistik (PCP) atau bukti interaktif (IP).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi definisi kerja standar yang selalu dipakai pada langkah pertama pembuktian NP-Completeness di Bab 6 hingga Bab 15. Sumber: Arora & Barak (2009, Bab 2.1); Sipser (2012, Bab 7.3).</p>

  </details>

  <details>
  <summary><h3>B. Kesetaraan Verifikator Polinomial dan Nondeterminisme</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Kesetaraan Verifikator Polinomial dan Nondeterminisme.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kesetaraan antara kelas bahasa berverifikator polinomial dengan gabungan kelas waktu nondeterministik NTIME(n^k).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep cabang komputasi nondeterministik dan penerimaan jika ada minimal satu cabang yang menerima.</li>
    <li>Arah pertama: dari verifikator V ke prosedur nondeterministik yang menebak sertifikat c.</li>
    <li>Arah kedua: dari jejak pilihan nondeterministik menjadi sertifikat c untuk verifikator V.</li>
    <li>Alasan akronim NP berasal dari Nondeterministic Polynomial-Time, bukan Non-Polynomial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NTIME(t(n)) adalah himpunan bahasa yang diputuskan oleh komputasi nondeterministik dalam paling banyak O(t(n)) langkah pada setiap cabangnya. Teorema kesetaraan menyatakan NP = union_{k ≥ 1} NTIME(n^k) (Sipser, 2012, Teorema 7.20).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika verifikator V berjalan dalam waktu n^k atas masukan (x, c) dengan |c| ≤ n^m, prosedur nondeterministik menebak c dalam n^m langkah lalu mensimulasikan V dalam O((n + n^m)^k) langkah. Sebaliknya, deretan pilihan cabang biner sepanjang t(n) menjadi sertifikat c bagi V (Arora & Barak, 2009, Teorema 2.6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan penebak nondeterministik memilih urutan 6 simpul dalam graf untuk diuji sebagai siklus Hamiltonian. Pilihan 6 simpul tersebut persis sama dengan sertifikat c sepanjang 6 * 3 = 18 bit yang diberikan ke verifikator deterministik. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram transisi formal mesin nondeterministik multi-pita.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal-usul istilah NP sekaligus menjembatani model sertifikat dengan pengkodean tableau di Teorema Cook-Levin pada Bab 8. Sumber: Sipser (2012, Bab 7.3); Arora & Barak (2009, Bab 2.1.2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengartikan NP sebagai Non-Polynomial; sebenarnya semua masalah di P juga termasuk anggota NP.</p>

  </details>

  <details>
  <summary><h3>C. Contoh Sertifikat pada Masalah Graf dan Logika</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Contoh Sertifikat pada Masalah Graf dan Logika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun verifikator berwaktu polinomial beserta analisis kompleksitasnya untuk masalah Hamiltonian Path, 3-Coloring, dan SAT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format sertifikat dan langkah verifikasi O(|V| + |E|) untuk Hamiltonian Path.</li>
    <li>Format sertifikat pewarnaan 3 warna dan verifikasi sisi untuk 3-Coloring.</li>
    <li>Format sertifikat penugasan nilai Boolean untuk SAT dan evaluasi klausa.</li>
    <li>Pentingnya memvalidasi keabsahan format sertifikat sebelum menerima masukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi polinomial mensyaratkan verifikator mengecek dua hal: keabsahan struktural sertifikat c terhadap instans x dan terpenuhinya syarat solusi oleh c (Cormen et al., 2022, Bab 34.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 3-Coloring pada graf G = (V, E), sertifikat berupa fungsi warna c: V → {1, 2, 3} sepanjang O(|V| log 3) bit. Verifikator memeriksa setiap (u, v) in E apakah c(u) != c(v) dalam waktu O(|V| + |E|) (Kleinberg & Tardos, 2005, Bab 8.3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk graf 4 simpul {1,2,3,4} dengan sisi {(1,2),(2,3),(3,4),(1,3)}, sertifikat 3-Coloring [1,2,3,1] lolos 4 cek sisi (1!=2, 2!=3, 3!=1, 1!=1 salah → ditolak; ganti simpul 4 jadi warna 2 → [1,2,3,2] lolos). Untuk SAT (x1 OR x2) AND (NOT x1 OR x3), sertifikat [1,0,1] lolos kedua klausa. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian NP-Hardness dari masalah-masalah tersebut pada subbab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan menyusun bagian pembuktian keanggotaan NP yang wajib ada di Bab 9 hingga Bab 16. Sumber: Cormen et al. (2022, Bab 34.2); Kleinberg & Tardos (2005, Bab 8.3).</p>

  </details>

  <details>
  <summary><h3>D. Inklusi P <= NP <= EXP dan Simulasi Brute Force</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Inklusi P <= NP <= EXP dan Simulasi Brute Force.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan rantai inklusi P ⊆ NP ⊆ EXP dengan mengonstruksi simulasi enumerasi sertifikat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti P ≤ NP dengan mengambil sertifikat kosong c = epsilon.</li>
    <li>Bukti NP ≤ EXP dengan mengenumerasi seluruh 2^{p(n)} kandidat sertifikat.</li>
    <li>Analisis mengapa simulasi brute force membutuhkan waktu O(2^{p(n)} * q(n)).</li>
    <li>Mengapa belum ada yang berhasil membuktikan apakah inklusi P ≤ NP bersifat sejati (proper) atau sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai inklusi dasar menyatakan bahwa setiap masalah di P otomatis berada di NP, dan setiap masalah di NP dapat diselesaikan deterministik dalam waktu eksponensial, yakni NP ⊆ EXP = union_{k ≥ 1} DTIME(2^{n^k}) (Arora & Barak, 2009, Klaim 2.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika L in NP memiliki verifikator V berwaktu O(n^a) dan panjang sertifikat p(n) = O(n^b), algoritma deterministik dapat mencoba seluruh 2^{c * n^b} string biner sebagai sertifikat, memakan waktu O(2^{c * n^b} * n^a) = O(2^{n^{b+1}}) yang masuk EXP (Arora & Barak, 2009, Bab 2.1.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika panjang sertifikat dibatasi p(n) = n^2 dan n = 10, algoritma enumerasi mencoba maksimal 2^100 kemungkinan sertifikat. Jumlah ini masih tergolong eksponensial tunggal, bukan tak terputuskan. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Hierarki Waktu untuk membuktikan P != EXP.</p>

  <h4>Keterkaitan</h4>
  <p>Menempatkan kelas NP secara tepat di antara P dan EXP sebelum mengeksplorasi simetrinya dengan co-NP di Bab 4. Sumber: Arora & Barak (2009, Bab 2.1.1); Sipser (2012, Bab 7.3).</p>

  </details>

  <details>
  <summary><h3>E. Sifat Ketertutupan Kelas NP</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Sifat Ketertutupan Kelas NP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan ketertutupan NP terhadap gabungan, irisan, dan konkatenasi serta menjelaskan mengapa ketertutupan terhadap komplemen belum terbukti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti NP tertutup terhadap gabungan L1 union L2 dengan memilih salah satu verifikator.</li>
    <li>Bukti NP tertutup terhadap irisan L1 intersect L2 dengan menyertakan pasangan sertifikat (c1, c2).</li>
    <li>Bukti NP tertutup terhadap konkatenasi dan bintang Kleene menggunakan indeks pemisah dalam sertifikat.</li>
    <li>Hambatan mendasar saat mencoba membalik keluaran verifikator untuk komplemen L_bar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas NP tertutup terhadap gabungan, irisan, konkatenasi, dan bintang Kleene, tetapi belum diketahui apakah NP tertutup terhadap operasi komplemen (Sipser, 2012, Soal 7.8 & 7.12).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk L1 intersect L2, sertifikat baru adalah pasangan c = (c1, c2) dengan panjang |c1| + |c2| ≤ p1(n) + p2(n). Verifikator V menerima jika dan hanya jika V1(x, c1) menerima DAN V2(x, c2) menerima (Sipser, 2012, Bab 7.3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan L1 = SAT dan phi1 = (x1 OR NOT x2) dengan sertifikat (1,1), serta L2 = 3-Coloring pada K_3 dengan sertifikat [1,2,3]. Pasangan sertifikat ((1,1), [1,2,3]) langsung diterima untuk L1 ∩ L2. Namun untuk UNSAT, penugasan (0,0) yang gagal pada (x1 OR x2) tidak membuktikan semua 4 penugasan gagal. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelas kompleksitas di atas NP seperti Sigma_2^P dalam Polynomial Hierarchy.</p>

  <h4>Keterkaitan</h4>
  <p>Kegagalan membalik verifikator secara langsung menjadi pintu masuk definisi kelas co-NP pada Bab 4. Sumber: Sipser (2012, Bab 7.3); Arora & Barak (2009, Bab 2.6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka komplemen dari masalah di NP otomatis berada di NP hanya dengan menukar perintah terima dan tolak pada verifikator.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Masalah Keputusan co-NP, Asimetri Sertifikat, dan Pertanyaan P vs NP</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas simetri dan asimetri verifikasi melalui kelas co-NP serta merangkum makna ilmiah pertanyaan terbuka P versus NP.</p>

  <details>
  <summary><h3>A. Definisi Formal co-NP dan Penyangkal Polinomial</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Definisi Formal co-NP dan Penyangkal Polinomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan kelas co-NP sebagai komplemen dari bahasa-bahasa di NP beserta representasi sertifikat penyangkalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi co-NP = {L | komplemen L_bar adalah anggota NP}.</li>
    <li>Makna kuantor universal (untuk semua c) pada keanggotaan bahasa di co-NP.</li>
    <li>Konsep counterexample (penyangkal) berpanjang polinomial untuk menolak masukan yang salah.</li>
    <li>Contoh alami masalah co-NP: UNSAT, TAUTOLOGY, dan NO-HAMILTONIAN-CYCLE.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu bahasa L berada di kelas co-NP apabila komplemennya L_bar berada di NP. Secara setara, x in L jika dan hanya jika untuk semua sertifikat c dengan |c| ≤ p(|x|), verifikator V(x, c) menerima (Arora & Barak, 2009, Bab 2.6).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk formula Boolean phi, phi in TAUTOLOGY jika dan hanya jika untuk setiap penugasan kebenaran a in {0, 1}^m, nilai phi(a) = 1. Jika phi bukan tautologi, cukup satu penugasan a dengan phi(a) = 0 sebagai sertifikat keanggotaan di NON-TAUTOLOGY in NP (Cormen et al., 2022, Bab 34.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Formula (x1 OR NOT x1) AND (x2 OR NOT x2) adalah tautologi. Namun membuktikan bahwa formula berjumlah 200 variabel tidak memiliki satu pun penugasan yang membuatnya bernilai 0 jauh lebih sulit dibanding menunjukkan satu baris tabel kebenaran yang bernilai 0. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian sistem deduksi logika seperti sistem Frege.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa UNSAT tidak serta-merta mudah diverifikasi dengan satu contoh tunggal seperti SAT di Bab 7. Sumber: Arora & Barak (2009, Bab 2.6); Cormen et al. (2022, Bab 34.2).</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan NP = co-NP dan Asimetri Bukti</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Perbandingan NP = co-NP dan Asimetri Bukti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis dampak teoretis apabila suatu masalah NP-Complete ternyata berada di dalam kelas co-NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konjektur kuat para ahli bahwa NP != co-NP.</li>
    <li>Teorema: jika terdapat satu masalah NP-Complete L dengan L in co-NP, maka NP = co-NP.</li>
    <li>Hubungan antara P = NP dengan NP = co-NP (P = NP mengimplikasikan NP = co-NP, bukan sebaliknya).</li>
    <li>Asimetri antara bukti keberadaan (NP) dan bukti ketidakberadaan (co-NP).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan NP =? co-NP menanyakan apakah setiap pernyataan matematika yang memiliki bukti pendek juga memiliki sangkalan pendek apabila pernyataan itu salah (Sipser, 2012, Bab 7.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan L adalah NP-Complete dan L in co-NP. Untuk sembarang A in NP, terdapat reduksi A ≤_P L, yang berarti A_bar ≤_P L_bar. Karena L in co-NP maka L_bar in NP; sebab NP tertutup terhadap reduksi polinomial, A_bar in NP sehingga A in co-NP, membuktikan NP = co-NP (Arora & Barak, 2009, Bab 2.6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Andaikan terdapat sertifikat berpanjang ≤ 2m bit yang membuktikan UNSAT atas m variabel. Karena SAT adalah NP-Complete, setiap instans graf Hamiltonian berjumlah 10 simpul dapat direduksi ke SAT, sehingga ketidakberadaan siklus Hamiltonian juga memiliki sertifikat berpanjang polinomial. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hierarki polinomial PH secara penuh melampaui tingkat pertama.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan pentingnya posisi irisan NP ∩ co-NP pada subbab berikutnya. Sumber: Sipser (2012, Bab 7.4); Arora & Barak (2009, Bab 2.6).</p>

  </details>

  <details>
  <summary><h3>C. Irisan Kelas P, NP, dan co-NP</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Irisan Kelas P, NP, dan co-NP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi masalah penting yang berada di irisan NP ∩ co-NP namun belum tentu terbukti berada di P.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan P ⊆ NP ∩ co-NP berlaku tanpa syarat.</li>
    <li>Mengapa masalah dengan karakterisasi ganda (seperti Faktorisasi Prima) berada di NP ∩ co-NP.</li>
    <li>Sejarah Linear Programming dan PRIMES yang berpindah dari NP ∩ co-NP ke dalam P.</li>
    <li>Signifikansi masalah di NP ∩ co-NP: sangat kecil kemungkinannya menjadi NP-Complete.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan NP ∩ co-NP memuat masalah yang baik instans ya maupun instans tidak keduanya memiliki sertifikat verifikasi berwaktu polinomial (Garey & Johnson, 1979, Bab 7.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk versi keputusan pemfaktoran FACT = {&lt;N, K&gt; | N memiliki faktor prima ≤ K}, sertifikat untuk instans ya adalah daftar faktor prima N beserta sertifikat keprimaan Pratt-nya. Sertifikat untuk instans tidak adalah faktorisasi prima lengkap N di mana seluruh faktor > K (Arora & Barak, 2009, Bab 2.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan N = 91 dengan batas K = 10 memiliki sertifikat ya berupa faktor 7 ≤ 10 (karena 91 = 7 * 13). Untuk K = 5, sertifikat tidak berupa pasangan prima {7, 13} yang hasil kalinya 91 dan keduanya > 5. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan detail teknis sertifikat keprimaan Pratt secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar mengapa pemfaktoran prima dipilih sebagai fondasi kriptografi publik di Bab 18 dan bukan masalah NP-Complete. Sumber: Garey & Johnson (1979, Bab 7.1); Arora & Barak (2009, Bab 2.1).</p>

  </details>

  <details>
  <summary><h3>D. Masalah Terbuka P versus NP dan Maknanya</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Masalah Terbuka P versus NP dan Maknanya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan formulasi resmi masalah P vs NP sebagai salah satu Masalah Hadiah Milenium dan konsekuensi filosofisnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latar belakang surat Kurt Godel ke John von Neumann (1956) tentang otomatisasi penemuan bukti.</li>
    <li>Pengakuan resmi oleh Clay Mathematics Institute (2000) dengan hadiah satu juta dolar AS.</li>
    <li>Perbedaan menemukan solusi kreatif vs memeriksa kebenaran solusi yang sudah jadi.</li>
    <li>Mengapa mayoritas ilmuwan komputer meyakini P != NP meski belum ada bukti formal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah P versus NP menanyakan apakah setiap bahasa yang solusinya dapat diverifikasi dalam waktu polinomial juga dapat diputuskan dalam waktu polinomial tanpa bantuan sertifikat (Cook, 2000; Sipser, 2012, Bab 7.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Secara matematis, P = NP berarti untuk setiap verifikator polinomial V dan polinomial p, terdapat algoritma deterministik A berwaktu n^c yang memutuskan {x | exists c, |c| ≤ p(|x|), V(x, c) = 1} tanpa menerima c sebagai masukan (Arora & Barak, 2009, Bab 2.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memeriksa papan Sudoku 25 x 25 yang sudah terisi penuh (625 sel) cukup mengecek 75 grup (25 baris, 25 kolom, dan 25 sub-kotak) masing-masing 25 elemen, atau tepat 3 * 625 = 1.875 pemeriksaan keanggotaan himpunan {1..25}, sedangkan menyelesaikannya dari papan kosong memicu pencabangan eksponensial. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hambatan teknis pembuktian seperti relativisasi (Baker-Gill-Solovay) atau bukti natural (Razborov-Rudich).</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan konteks mengapa seluruh teori reduksi di Bab 5 hingga Bab 16 bekerja dengan syarat kondisional P != NP. Sumber: Sipser (2012, Bab 7.3); Arora & Barak (2009, Bab 2.1).</p>

  </details>

  <details>
  <summary><h3>E. Konsekuensi Jika P = NP bagi Sains dan Industri</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Konsekuensi Jika P = NP bagi Sains dan Industri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis dampak langsung jika suatu hari ditemukan algoritma polinomial berderajat rendah untuk salah satu masalah NP-Complete.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Otomatisasi pembuktian teorema matematika berpanjang wajar.</li>
    <li>Optimalisasi sempurna jaringan logistik, pelipatan protein, dan desain sirkuit VLSI.</li>
    <li>Runtuhnya seluruh sistem kriptografi kunci publik dan enkripsi simetris praktis.</li>
    <li>Perbedaan skenario eksistensi algoritma O(n^2) vs algoritma O(n^{1000}) yang tetap tidak praktis.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika P = NP terwujud secara konstruktif dengan eksponen dan konstanta kecil, maka setiap tugas optimasi, verifikasi, dan pencarian sertifikat di NP dapat diselesaikan secara deterministik dalam waktu layak (Arora & Barak, 2009, Bab 2.7).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Melalui reduksi mandiri (self-reducibility), jika SAT in P dalam waktu T(n), maka penugasan pemuas berpanjang m variabel dapat direkonstruksi dalam paling banyak m + 1 panggilan ke pemecah keputusan SAT, yaitu O(m * T(n)) (Kleinberg & Tardos, 2005, Bab 8.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menguji keberadaan bukti teorema berpanjang maksimal 5.000 karakter, masalah tersebut dapat dikodekan sebagai instans SAT lalu dicari sertifikatnya bit demi bit dalam 5.000 langkah pemanggilan. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skenario Algorithmica vs Impagliazzo's Five Worlds secara menyeluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian fondasi kelas kompleksitas dan menyiapkan pembaca masuk ke mesin utama pembuktian kekerasan masalah: reduksi di Bab 5. Sumber: Arora & Barak (2009, Bab 2.7); Kleinberg & Tardos (2005, Bab 8.1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Reduksi Waktu Polinomial (Karp Reduction) dan Sifat Transitivitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan mekanisme reduksi waktu polinomial (many-one/Karp reduction) beserta sifat aljabarnya sebagai alat pembuktian utama kekerasan masalah.</p>

  <details>
  <summary><h3>A. Fungsi Komputabel Waktu Polinomial dan Notasi <=_P</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Fungsi Komputabel Waktu Polinomial dan Notasi <=_P.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan fungsi transformasi waktu polinomial dan arti hubungan A ≤_P B secara presisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian fungsi f: Sigma* → Sigma* yang dapat dihitung dalam waktu polinomial terhadap |x|.</li>
    <li>Definisi formal reduksi Karp: x in A jika dan hanya jika f(x) in B.</li>
    <li>Mengapa fungsi f dilarang memanggil pemecah bahasa B di tengah proses transformasi.</li>
    <li>Batas pertumbuhan panjang keluaran |f(x)| yang otomatis terbatas polinomial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahasa A tereduksi secara polinomial (polynomial-time Karp reducible) ke bahasa B, ditulis A ≤_P B, jika terdapat fungsi komputabel waktu polinomial f: Sigma* → Sigma* sehingga untuk setiap string x, berlaku x in A jika dan hanya jika f(x) in B (Sipser, 2012, Definisi 7.29).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena f dihitung dalam waktu O(n^k) pada masukan x berpanjang n, maka panjang keluaran |f(x)| paling besar adalah c * n^k. Perhatikan dua arah biimplikasi wajib: (1) jika x in A maka f(x) in B (kelengkapan), dan (2) jika f(x) in B maka x in A (keabsahan/soundness) (Cormen et al., 2022, Bab 34.3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah instans 2-pewarnaan graf G menjadi instans 2-SAT f(G) dengan membuat variabel x_v untuk setiap simpul v dan klausa (x_u OR x_v) AND (NOT x_u OR NOT x_v) untuk setiap sisi (u, v). Transformasi selesai dalam O(|V| + |E|). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reduksi log-space (≤_L) untuk kelas P-complete.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi definisi inti yang dipakai terus-menerus pada Bab 6 hingga Bab 16. Sumber: Sipser (2012, Bab 7.4); Cormen et al. (2022, Bab 34.3).</p>

  </details>

  <details>
  <summary><h3>B. Teorema Transfer Kemudahan dan Kekerasan</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Teorema Transfer Kemudahan dan Kekerasan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dua implikasi utama dari relasi A ≤_P B untuk menyimpulkan keanggotaan P maupun ketidakberadaan di P.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti kontraposisi: jika A ≤_P B dan B in P, maka A in P.</li>
    <li>Bentuk negatifnya: jika A ≤_P B dan A tidak di P, maka B tidak di P.</li>
    <li>Komposisi waktu eksekusi p(|f(x)|) yang tetap polinomial dalam |x|.</li>
    <li>Analogi urutan kesulitan relatif: A ≤_P B berarti B paling tidak sama sukarnya dengan A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema transfer menyatakan bahwa jika A ≤_P B dan B in P, maka A in P. Sebaliknya, jika A diketahui atau diduga berada di luar P, maka B juga mewarisi kekerasan tersebut (Sipser, 2012, Teorema 7.31).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan f dihitung dalam O(n^a) sehingga |f(x)| ≤ c * n^a, dan B diputuskan oleh algoritma M_B dalam O(m^b) untuk masukan berpanjang m. Algoritma untuk A menjalankan f(x) lalu M_B(f(x)) dengan waktu total O(n^a + (c * n^a)^b) = O(n^{a*b}), yang tetap polinomial (Kleinberg & Tardos, 2005, Bab 8.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika reduksi f memetakan instans n = 100 bit menjadi formula SAT berukuran m = 500 bit dalam waktu n^2 = 10.000 langkah dan pemecah SAT berjalan dalam m^2 = 250.000 langkah, total waktu gabungan adalah 260.000 langkah (masih di orde O(n^4)). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transfer kompleksitas eksponensial halus seperti Exponential Time Hypothesis (ETH).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan logis mengapa pembuktian satu arah A ≤_P B sudah cukup untuk mentransfer label NP-Hard dari A ke B di Bab 6. Sumber: Sipser (2012, Bab 7.4); Kleinberg & Tardos (2005, Bab 8.1).</p>

  </details>

  <details>
  <summary><h3>C. Sifat Refleksif dan Transitif Reduksi Polinomial</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Sifat Refleksif dan Transitif Reduksi Polinomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa relasi ≤_P bersifat refleksif dan transitif sehingga membentuk preorder atas bahasa keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti refleksivitas A ≤_P A melalui fungsi identitas f(x) = x.</li>
    <li>Bukti transitivitas: jika A ≤_P B dan B ≤_P C, maka A ≤_P C melalui komposisi g(f(x)).</li>
    <li>Mengapa komposisi dua fungsi polinomial tidak meledak menjadi eksponensial.</li>
    <li>Pembentukan rantai reduksi berjenjang dalam teori NP-Completeness.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi reduksi polinomial ≤_P memenuhi sifat refleksif (A ≤_P A) dan transitif (A ≤_P B dan B ≤_P C mengimplikasikan A ≤_P C), meskipun tidak bersifat antisimetris atau simetris secara umum (Cormen et al., 2022, Lema 34.5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f1 berjalan dalam O(n^a) dengan keluaran ≤ c1 * n^a, dan f2 berjalan dalam O(m^b), maka f(x) = f2(f1(x)) berjalan dalam waktu O(n^a + (c1 * n^a)^b) = O(n^{a*b}), dan x in A ⇔ f1(x) in B ⇔ f2(f1(x)) in C (Arora & Barak, 2009, Klaim 2.8).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika reduksi f1 dari 3-SAT ke CLIQUE memetakan 10 klausa menjadi 30 simpul (O(n^2)) dan f2 ke VERTEX-COVER memetakan 30 simpul menjadi target k' = 30 - 10 = 20 (O(n)), komposisi f2(f1(x)) memetakan 10 klausa langsung ke target 20 dalam waktu O(n^2). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derajat ekuivalensi reduksi (NP-degree) atau struktur parsial antar bahasa.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan pembangunan seluruh pohon reduksi dari Teorema Cook-Levin di Bab 8 hingga 21 masalah Karp di Bab 16. Sumber: Cormen et al. (2022, Bab 34.3); Arora & Barak (2009, Bab 2.2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rantai reduksi sepanjang 5 langkah bisa mengakumulasi waktu eksponensial 2^{5}, padahal komposisi sejumlah konstan polinomial selalu tetap polinomial.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Reduksi Karp dan Reduksi Cook</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Perbandingan Reduksi Karp dan Reduksi Cook.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan reduksi many-one (Karp) yang hanya memanggil target sekali dengan reduksi Turing (Cook) yang boleh memanggil oracle berulang kali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi reduksi Cook (polynomial-time Turing reduction) A ≤_T^P B.</li>
    <li>Mengapa A ≤_P B selalu mengimplikasikan A ≤_T^P B, tetapi kebalikannya belum tentu.</li>
    <li>Kelemahan reduksi Cook untuk membedakan NP dan co-NP (karena A ≤_T^P A_bar selalu benar).</li>
    <li>Alasan standar definisi NP-Complete memakai reduksi Karp.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi Cook A ≤_T^P B mengizinkan algoritma polinomial untuk A mengajukan banyak pertanyaan adaptif ke oracle B dan membalik jawabannya, sedangkan reduksi Karp A ≤_P B hanya melakukan satu pemetaan f(x) tanpa negasi keluaran (Garey & Johnson, 1979, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan reduksi Cook, TAUTOLOGY ≤_T^P SAT berlaku mudah lewat pemanggilan SAT(NOT phi) lalu membalik ya menjadi tidak. Namun dengan reduksi Karp, SAT ≤_P TAUTOLOGY akan memaksa NP = co-NP (Garey & Johnson, 1979, Bab 5.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencari panjang tur TSP optimal pada batas biaya B in [0, 64], reduksi Cook memanggil oracle TSP-DEC maksimal ceil(log2(65)) = 7 kali (misalnya uji B = 32 → ya, B = 16 → tidak, dst.), sedangkan reduksi Karp memetakan instans sekali saja tanpa pemanggilan berulang. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reduksi acak atau reduksi non-adaptif (truth-table reduction).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa masalah optimasi di Bab 14 disebut NP-Hard dengan reduksi Cook, bukan NP-Complete. Sumber: Garey & Johnson (1979, Bab 5.1).</p>

  </details>

  <details>
  <summary><h3>E. Anatomi Konstruksi Gadget pada Reduksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Anatomi Konstruksi Gadget pada Reduksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan pola umum perancangan gadget (komponen tiruan lokal) untuk menyandikan variabel, kendala, dan pilihan dalam pembuktian reduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep gadget sebagai blok bangunan kecil di masalah target B yang meniru perilaku variabel atau klausa di masalah sumber A.</li>
    <li>Tiga tipe gadget utama: gadget variabel (pilihan biner), gadget klausa (syarat terpuaskan), dan gadget pengait (propagasi nilai).</li>
    <li>Syarat wajib: ukuran dan jumlah gadget harus polinomial terhadap ukuran masukan.</li>
    <li>Cara menguji kebenaran gadget pada kasus kecil sebelum membuktikan dua arah biimplikasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gadget adalah sub-struktur berukuran terbatas (graf, matriks angka, atau himpunan bagian) yang dirancang untuk memaksakan kendala logis masalah sumber di dalam kerangka masalah target (Kleinberg & Tardos, 2005, Bab 8.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam pembuktian berbasis gadget, total simpul atau elemen keluaran f(x) harus memenuhi |V(f(x))| = O(|x|^k), dan pembuktian kebenaran dibagi menjadi: (1) solusi di A menginduksi pilihan valid pada tiap gadget di f(x), dan (2) setiap solusi valid di f(x) dipaksa oleh struktur gadget untuk merepresentasikan solusi di A (Kleinberg & Tardos, 2005, Bab 8.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada gadget variabel Vertex Cover, dua simpul (x_1, NOT x_1) dihubungkan 1 sisi dengan anggaran 1 simpul. Jika dipilih x_1, sisi terpenuhi dan x_1 = 1; memilih keduanya akan memboroskan anggaran dan gagal memenuhi sisi klausa lainnya. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan gadget terotomatisasi berbasis pemrograman bilangan bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan kerangka praktis sebelum kita merancang gadget konkret pada 3-SAT, Clique, Hamiltonian Cycle, dan Subset Sum di Bab 9 hingga Bab 15. Sumber: Kleinberg & Tardos (2005, Bab 8.2).</p>

  </details>

  <details>
  <summary><h3>F. Dua Arah Pembuktian Kebenaran Reduksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Dua Arah Pembuktian Kebenaran Reduksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari jebakan pembuktian satu arah dengan menyusun argumen formal kelengkapan dan keabsahan pada setiap reduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Verifikasi waktu polinomial dari algoritma pembentuk f(x).</li>
    <li>Langkah 2 (Arah maju / completeness): Jika x in A, konstruksikan bukti bahwa f(x) in B.</li>
    <li>Langkah 3 (Arah balik / soundness): Jika f(x) in B, pulihkan solusi valid bagi x di A.</li>
    <li>Mengapa kegagalan di arah balik sering terjadi akibat adanya solusi liar (spurious solution) pada gadget.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian x in A ⇔ f(x) in B tidak boleh hanya menunjukkan pemetaan solusi valid A ke B, melainkan juga wajib membuktikan tidak ada instans salah di A yang kebetulan menghasilkan instans ya di B (Cormen et al., 2022, Bab 34.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Secara logika, membuktikan biimplikasi P ⇔ Q setara dengan membuktikan dua implikasi terpisah: (P ⇒ Q) dan (Q ⇒ P), atau kontraposisinya (NOT P ⇒ NOT Q). Pada reduksi kombinatorial, Q ⇒ P biasanya dibuktikan secara konstruktif dengan mengekstrak sertifikat A dari sertifikat B (Sipser, 2012, Bab 7.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada formula tak terpuaskan (x1) AND (NOT x1) (2 klausa, 6 simpul), jika sisi dilarang antar x1 dan NOT x1, tidak ada pasangan simpul dari V1 dan V2 yang terhubung sehingga klik maksimum berukuran 1 < 2. Jika lupa melarang sisi internal di V1, terbentuk klik liar berukuran 3. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas verifikasi formal reduksi menggunakan pembantu bukti seperti Coq atau Lean.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi daftar periksa mutu yang akan diterapkan pada seluruh pembuktian reduksi di bab-bab selanjutnya. Sumber: Cormen et al. (2022, Bab 34.3); Sipser (2012, Bab 7.4).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Konsep NP-Hard, NP-Complete, dan Strategi Pembuktian Lengkap</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas definisi NP-Hard dan NP-Complete serta menetapkan protokol baku pembuktian NP-Completeness yang bebas dari kesalahan arah reduksi.</p>

  <details>
  <summary><h3>A. Definisi Formal Masalah NP-Hard</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Definisi Formal Masalah NP-Hard.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan syarat keanggotaan suatu masalah dalam kelas NP-Hard tanpa mengharuskan masalah tersebut berada di NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi NP-Hard melalui reduksi universal: untuk setiap L in NP, L ≤_P H.</li>
    <li>Mengapa masalah NP-Hard tidak wajib berupa masalah keputusan atau memiliki verifikator polinomial.</li>
    <li>Contoh masalah NP-Hard di luar NP: Halting Problem, versi optimasi TSP, dan pemenang permainan catur umum.</li>
    <li>Implikasi jika ditemukan algoritma polinomial untuk sembarang masalah NP-Hard.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu masalah H disebut NP-Hard apabila setiap bahasa L di dalam kelas NP dapat direduksi secara waktu polinomial ke H (Arora & Barak, 2009, Definisi 2.7; Garey & Johnson, 1979, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Secara formal: H in NP-Hard jika dan hanya jika forall L in NP, L ≤_P H (atau memakai reduksi Cook ≤_T^P untuk masalah non-keputusan). Jika H in P, maka untuk setiap L in NP berlaku L in P, sehingga P = NP (Cormen et al., 2022, Bab 34.3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Masalah HALT bersifat tak terputuskan sehingga di luar NP. Namun instans 3-SAT berjumlah 4 variabel dapat dikodekan menjadi program P yang menguji semua 2^4 = 16 penugasan: berhenti jika ketemu, atau masuk loop 'while True' jika gagal; sehingga 3-SAT ≤_P HALT dan HALT berstatus NP-Hard. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tingkat ketakterputusan di atas Halting Problem dalam hierarki aritmetika.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan kelas masalah paling sulit secara umum (NP-Hard) dari kelas masalah tersulit di dalam NP (NP-Complete). Sumber: Arora & Barak (2009, Bab 2.2); Garey & Johnson (1979, Bab 5.1).</p>

  </details>

  <details>
  <summary><h3>B. Definisi Formal Masalah NP-Complete (NPC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Definisi Formal Masalah NP-Complete (NPC).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dua syarat kumulatif kelas NP-Complete dan maknanya sebagai kelas ekuivalensi kesulitan tertinggi di NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua syarat mutlak: (1) B in NP, dan (2) B in NP-Hard.</li>
    <li>Mengapa seluruh masalah NP-Complete saling tereduksi satu sama lain dalam waktu polinomial.</li>
    <li>Peran masalah NP-Complete sebagai batas atas kesulitan di dalam NP.</li>
    <li>Mengapa pembuktian NPC lebih informatif daripada sekadar NP-Hard.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahasa B disebut NP-Complete (disingkat NPC) jika memenuhi dua syarat: (1) B in NP, dan (2) untuk setiap A in NP berlaku A ≤_P B (Sipser, 2012, Definisi 7.34).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena setiap A in NP tereduksi ke B, dan setiap masalah NPC lain C berada di NP, maka berlaku A ≤_P B ≤_P C dan C ≤_P B secara simetris. Akibatnya, seluruh kelas NPC membentuk satu kelas ekuivalensi tunggal: B in P ⇔ P = NP (Cormen et al., 2022, Teorema 34.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ditemukan algoritma O(n^3) untuk 3-SAT, maka instans CLIQUE 30 simpul dapat direduksi ke 3-SAT berukuran m sekitar 900 klausa lalu diselesaikan dalam sekitar 900^3 = 7,29 * 10^8 langkah, menarik seluruh kelas NPC masuk ke P. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah PSPACE-complete seperti QBF.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi definisi target yang akan dibuktikan eksistensinya pertama kali lewat Teorema Cook-Levin di Bab 8. Sumber: Sipser (2012, Bab 7.4); Cormen et al. (2022, Bab 34.3).</p>

  </details>

  <details>
  <summary><h3>C. Protokol Empat Langkah Pembuktian NP-Complete</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Protokol Empat Langkah Pembuktian NP-Complete.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan prosedur standar empat langkah untuk membuktikan suatu masalah baru X bersifat NP-Complete.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Buktikan X in NP dengan merancang verifikator berwaktu polinomial.</li>
    <li>Langkah 2: Pilih satu masalah NP-Complete K yang strukturnya paling dekat dengan X.</li>
    <li>Langkah 3: Konstruksikan fungsi reduksi f dari K ke X yang berjalan dalam waktu polinomial.</li>
    <li>Langkah 4: Buktikan dua arah x in K ⇔ f(x) in X secara lengkap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah ada minimal satu masalah NP-Complete yang terbukti secara langsung (yaitu SAT), pembuktian NP-Completeness masalah baru X tidak lagi memerlukan reduksi dari seluruh NP, cukup satu reduksi dari satu masalah NP-Complete yang sudah dikenal (Cormen et al., 2022, Lema 34.8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika K in NPC dan K ≤_P X, maka untuk setiap A in NP berlaku A ≤_P K (karena K NP-Hard) dan K ≤_P X; berdasarkan sifat transitif, A ≤_P X sehingga X in NP-Hard. Digabung dengan X in NP, disimpulkan X in NPC (Sipser, 2012, Teorema 7.36).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan 3-COLORING NP-Complete: (1) pewarnaan graf 6 simpul, 9 sisi diverifikasi dalam 9 cek sisi (in NP); (2) pilih 3-SAT; (3) petakan 2 klausa ke graf ~20 simpul dalam O(n); (4) buktikan 3-SAT terpuaskan ⇔ graf terwarnai 3 warna. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian berbasis reduksi acak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi templat kerja standar yang digunakan pada seluruh pembuktian graf dan aritmetika dari Bab 9 hingga Bab 16. Sumber: Cormen et al. (2022, Bab 34.3); Sipser (2012, Bab 7.4).</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan Fatal Membalik Arah Reduksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Kesalahan Fatal Membalik Arah Reduksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis kesalahan paling sering dalam pembuktian NP-Hardness, yakni mereduksi masalah baru ke masalah NP-Complete yang sudah ada.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa mereduksi X ≤_P 3-SAT hanya membuktikan X berada di NP, bukan X NP-Hard.</li>
    <li>Perbedaan kalimat 'masalah baru X dapat diterjemahkan ke SAT' vs 'SAT dapat diterjemahkan ke X'.</li>
    <li>Contoh nyata masalah mudah di P yang bisa direduksi ke 3-SAT (seperti 2-SAT ≤_P 3-SAT).</li>
    <li>Cara cepat mengecek arah reduksi menggunakan analogi batas bawah dan batas atas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan arah terjadi apabila pembuktian membangun fungsi f: X → K alih-alih f: K → X. Pemetaan X ≤_P K hanya memberi batas atas bahwa X tidak lebih sukar daripada K, bukan batas bawah bahwa X sama sukarnya dengan K (Kleinberg & Tardos, 2005, Bab 8.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat aturan arah: [Masalah NP-Complete Lama] ≤_P [Masalah Baru]. Jika Anda membuktikan X ≤_P SAT, maka bila SAT in P berakibat X in P, tetapi jika X in P tidak memberi informasi apa pun mengenai SAT (Garey & Johnson, 1979, Bab 3.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Instans 2-SAT (x1 OR x2) AND (NOT x1 OR x2) mudah diselesaikan dalam 4 langkah di graf implikasi (kelas P), dan dapat dipad menjadi instans 3-SAT (x1 OR x2 OR p) AND (x1 OR x2 OR NOT p) dst. Membuktikan 2-SAT ≤_P 3-SAT tidak menjadikan 2-SAT NP-Complete. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reduksi antar masalah mudah di dalam kelas P.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah cacat logika paling fatal sebelum mahasiswa atau penulis buku mulai menyusun bukti reduksi sendiri di bab-bab berikutnya. Sumber: Kleinberg & Tardos (2005, Bab 8.2); Garey & Johnson (1979, Bab 3.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan masalah yang ingin dibuktikan sukar ke pemecah SAT yang sudah ada, lalu mengklaim hal itu membuktikan NP-Completeness.</p>

  </details>

  <details>
  <summary><h3>E. Strategi Memilih Masalah Sumber dan Kasus Khusus</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Strategi Memilih Masalah Sumber dan Kasus Khusus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan masalah sumber NP-Complete yang tepat dan memahami jebakan pembuktian melalui penyempitan instans.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan praktis memilih sumber: gunakan 3-SAT untuk kendala logika, Vertex Cover/Clique untuk graf padat, Hamiltonian Cycle untuk urutan, dan Subset Sum untuk angka.</li>
    <li>Teknik pembuktian lewat pembatasan (restriction): tunjukkan bahwa instans X mengandung K sebagai kasus khusus.</li>
    <li>Peringatan terhadap generalisasi terbalik: jika versi khusus K dari X mudah, X masih mungkin sukar; jika versi umum mudah, versi khusus pasti mudah.</li>
    <li>Peran struktur data masukan agar parameter angka tidak mengecilkan ukuran masalah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Strategi pembatasan membuktikan masalah baru X NP-Hard dengan menunjukkan bahwa suatu himpunan bagian dari instans X isomorfik langsung dengan masalah NP-Complete K yang sudah diketahui (Garey & Johnson, 1979, Bab 3.2.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika terdapat pembatasan polinomial atas instans X yang identik dengan K, maka fungsi identitas atau penyisipan sederhana f: K → X memenuhi x in K ⇔ f(x) in X dalam O(n) waktu (Garey & Johnson, 1979, Bab 3.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan Subgraph Isomorphism NP-Complete lewat Restriction, tetapkan graf kecil G2 = K_4 (4 simpul, 6 sisi) dan G1 graf 10 simpul; mencari salinan G2 di dalam G1 persis sama dengan menguji 4-CLIQUE pada G1. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik reduksi berantai lebih dari dua langkah untuk masalah penjadwalan kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk masuk ke keluarga masalah logika Boolean (SAT dan 3-SAT) pada Bab 7 dan Bab 8. Sumber: Garey & Johnson (1979, Bab 3.2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Logika Proposisional, Bentuk Normal Konjungtif (CNF), dan Masalah SAT</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan sintaks formula Boolean, bentuk normal konjungtif (CNF), serta kontras tajam antara kemudahan 2-SAT dan kekerasan 3-SAT.</p>

  <details>
  <summary><h3>A. Variabel Boolean, Literal, Klausa, dan Formula</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Variabel Boolean, Literal, Klausa, dan Formula.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan definisi formal formula proposisional, penugasan kebenaran, dan evaluasi nilai kebenaran secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi variabel Boolean x_i in {0, 1} dan dua jenis literal (positif x_i dan negatif NOT x_i).</li>
    <li>Struktur klausa sebagai disjungsi (OR) dari sejumlah literal.</li>
    <li>Definisi penugasan kebenaran (truth assignment) dan arti formula terpuaskan (satisfiable).</li>
    <li>Perbedaan antara formula terpuaskan, kontradiksi (unsatisfiable), dan tautologi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu formula Boolean phi dibangun atas himpunan variabel X = {x1, ..., xm} menggunakan operator negasi (NOT), konjungsi (AND), dan disjungsi (OR). Formula phi dikatakan terpuaskan (satisfiable) apabila terdapat penugasan sigma: X → {0, 1} sehingga phi(sigma) = 1 (Sipser, 2012, Bab 7.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebuah formula atas m variabel memiliki tepat 2^m kemungkinan penugasan kebenaran. Untuk mengevaluasi satu penugasan sigma pada formula berukuran s operator, pohon sintaksnya dapat dievaluasi dari bawah ke atas dalam waktu O(s) (Cormen et al., 2022, Bab 34.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Formula phi = (x1 OR NOT x2) AND (NOT x1 OR x3) memiliki 3 variabel dan 8 kombinasi penugasan. Penugasan (x1=1, x2=0, x3=1) membuat kedua klausa bernilai 1, sehingga phi terpuaskan. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika predikat orde pertama atau kuantor universal pada QBF.</p>

  <h4>Keterkaitan</h4>
  <p>Menetapkan kosakata logika yang diperlukan untuk mendefinisikan CNF, SAT, dan Teorema Cook-Levin. Sumber: Sipser (2012, Bab 7.4); Cormen et al. (2022, Bab 34.4).</p>

  </details>

  <details>
  <summary><h3>B. Bentuk Normal Konjungtif (CNF) dan Transformasi Tseitin</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Bentuk Normal Konjungtif (CNF) dan Transformasi Tseitin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah formula Boolean sembarang maupun sirkuit logika menjadi bentuk CNF tanpa ledakan ukuran eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Bentuk Normal Konjungtif (CNF) sebagai konjungsi dari klausa-klausa disjungsi.</li>
    <li>Mengapa konversi naif memakai hukum distributif dapat menggandakan ukuran formula secara eksponensial.</li>
    <li>Prinsip Transformasi Tseitin dengan memperkenalkan satu variabel bantu per gerbang.</li>
    <li>Sifat equisatisfiability (kesetaraan kepuasan) versus kesetaraan logis penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Formula berada dalam Bentuk Normal Konjungtif (CNF) apabila berbentuk C1 AND C2 AND ... AND Cr dengan setiap klausa Cj berupa disjungsi literal. Transformasi Tseitin (1968) mengonversi sirkuit berukuran s menjadi CNF berukuran O(s) dengan mempertahankan sifat equisatisfiability (Arora & Barak, 2009, Bab 2.3.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk satu gerbang z = x AND y, kesetaraan z ⇔ (x AND y) dikodekan sebagai tiga klausa CNF: (NOT z OR x) AND (NOT z OR y) AND (z OR NOT x OR NOT y). Setiap gerbang OR atau NOT juga hanya memakan maksimal 3 klausa berpanjang paling banyak 3 literal (Arora & Barak, 2009, Bab 2.3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Formula (a AND b) OR (c AND d) jika didistribusikan langsung menjadi 4 klausa; untuk n suku serupa, distribusi menghasilkan 2^n klausa. Dengan variabel bantu g1 = a AND b, g2 = c AND d, dan g3 = g1 OR g2, ukuran CNF tetap linear 9 klausa. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas normalisasi bentuk disjungtif (DNF) untuk pencacahan model.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa masalah Circuit-SAT dan SAT umum dapat direduksi langsung ke CNF-SAT dan 3-SAT di Bab 9. Sumber: Arora & Barak (2009, Bab 2.3).</p>

  </details>

  <details>
  <summary><h3>C. Formulasi Masalah SAT dan k-SAT</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Formulasi Masalah SAT dan k-SAT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan bahasa keputusan SAT dan k-SAT serta membuktikan keanggotaannya di dalam kelas NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi formal bahasa SAT = {&lt;phi&gt; | phi adalah formula Boolean yang terpuaskan}.</li>
    <li>Definisi k-SAT dengan setiap klausa berisi tepat (atau maksimal) k literal.</li>
    <li>Bukti langsung bahwa SAT dan k-SAT berada di NP melalui verifikator evaluasi penugasan.</li>
    <li>Pengecekan batas sertifikat |sigma| ≤ |&lt;phi&gt;|.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah Boolean Satisfiability (SAT) menanyakan apakah formula CNF masukan memiliki penugasan kebenaran yang bernilai benar. Pada varian k-SAT, setiap klausa dibatasi memiliki maksimal k literal (Cormen et al., 2022, Bab 34.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan phi memiliki m variabel dan r klausa dengan panjang pengkodean n. Sertifikat berupa vektor biner sigma sepanjang m ≤ n bit. Verifikator mengganti tiap literal dan memeriksa setiap klausa dalam waktu O(n), membuktikan SAT in NP (Sipser, 2012, Bab 7.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada formula (x1 OR x2 OR NOT x3) AND (NOT x1 OR x3 OR x4) AND (NOT x2 OR NOT x3 OR NOT x4), terdapat m = 4 variabel dan r = 3 klausa (instans 3-SAT). Penugasan x1=1, x2=0, x3=1, x4=0 memuaskan ketiga klausa. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah Max-SAT atau #SAT (penghitungan jumlah solusi) secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menetapkan objek utama yang akan dibuktikan NP-Complete lewat Teorema Cook-Levin pada Bab 8. Sumber: Cormen et al. (2022, Bab 34.4); Sipser (2012, Bab 7.4).</p>

  </details>

  <details>
  <summary><h3>D. Algoritma Linear untuk 2-SAT Melalui Graf Implikasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Algoritma Linear untuk 2-SAT Melalui Graf Implikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa 2-SAT berada di kelas P dengan mereduksi klausa berpanjang dua menjadi graf implikasi berarah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekuivalensi klausa (a OR b) dengan dua implikasi logis: (NOT a → b) dan (NOT b → a).</li>
    <li>Konstruksi graf implikasi berarah beranggotakan 2m simpul literal dan 2r sisi berarah.</li>
    <li>Kriteria kepuasan: formula 2-SAT terpuaskan jika dan hanya jika tidak ada variabel x di mana x dan NOT x berada pada komponen terhubung kuat (SCC) yang sama.</li>
    <li>Ekstraksi penugasan valid dalam waktu linear O(m + r) memakai algoritma Tarjan atau Kosaraju.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah 2-SAT membatasi panjang setiap klausa paling banyak dua literal dan termasuk anggota kelas P karena seluruh implikasi antar literal membentuk graf berarah yang dapat dianalisis komponen terhubung kuatnya (Kleinberg & Tardos, 2005, Bab 8.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk r klausa atas m variabel, graf implikasi memiliki 2m simpul dan 2r sisi. Pencarian Strongly Connected Components (SCC) berjalan dalam waktu O(m + r), diikuti penetapan nilai benar untuk komponen secara urutan topologis terbalik (Kleinberg & Tardos, 2005, Bab 8.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Formula (x1 OR x2) AND (NOT x1 OR x2) AND (x1 OR NOT x2) AND (NOT x1 OR NOT x2) membentuk siklus implikasi x1 → x2 → NOT x1 → NOT x2 → x1. Karena x1 dan NOT x1 berada dalam satu SCC, formula langsung terbukti tidak terpuaskan. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus 2-SAT berbatas bobot (Weighted Max-2-SAT yang bersifat NP-Hard).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi kontras penting terhadap 3-SAT: penambahan satu literal saja per klausa mengubah masalah linear menjadi NP-Complete. Sumber: Kleinberg & Tardos (2005, Bab 8.2).</p>

  </details>

  <details>
  <summary><h3>E. Batas Transisi Kompleksitas antara 2-SAT dan 3-SAT</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Batas Transisi Kompleksitas antara 2-SAT dan 3-SAT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara struktural mengapa graf implikasi biner gagal diperluas ke klausa dengan tiga literal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa klausa (a OR b OR c) menghasilkan implikasi bersyarat (NOT a AND NOT b → c) bukan implikasi tunggal.</li>
    <li>Hilangnya sifat penentuan nilai berantai tunggal pada klausa 3-literal.</li>
    <li>Perbedaan sifat ketertutupan 2-SAT (polinomial) terhadap rasio klausa-variabel pada 3-SAT acak.</li>
    <li>Mengapa 3-SAT sudah cukup kuat untuk menyandikan sembarang gerbang logika dan masalah kombinatorial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transisi dari 2-SAT ke 3-SAT menandai lompatan mendasar dari kendala implikasi biner yang membentuk graf deterministik ke kendala disjungsi terner yang memicu percabangan eksponensial (Garey & Johnson, 1979, Bab 3.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada 2-SAT, nilai salah pada satu literal memaksa nilai literal pasangannya secara unik. Pada 3-SAT, nilai salah pada satu literal hanya menyisakan disjungsi dua literal (b OR c), yang memberi dua pilihan cabang bebas sehingga struktur kendala tidak lagi dapat direpresentasikan sebagai graf implikasi sederhana (Arora & Barak, 2009, Bab 2.3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 2-SAT (x1 OR x2) AND (NOT x1 OR x3), menetapkan x1 = 0 memaksa x2 = 1 secara tunggal (1 cabang). Pada 3-SAT (x1 OR x2 OR x3), menetapkan x1 = 0 menyisakan 3 kombinasi sah untuk (x2, x3) yaitu {(0,1), (1,0), (1,1)} sehingga pencarian harus bercabang. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fenomena transisi fase probabilistik pada ambang rasio r/m sekitar 4,26 secara statistik mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk membuktikan bahwa SAT umum (dan segera setelahnya 3-SAT) adalah masalah tersulit di kelas NP pada Bab 8 dan Bab 9. Sumber: Garey & Johnson (1979, Bab 3.1); Arora & Barak (2009, Bab 2.3).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teorema Cook-Levin: SAT adalah Masalah NP-Complete Pertama</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan inti pembuktian Teorema Cook-Levin secara konseptual melalui tabel eksekusi komputasi polinomial dan jendela lokal 2x3 tanpa mendalami konstruksi mekanis pita mesin abstrak.</p>

  <details>
  <summary><h3>A. Konteks Sejarah Penemuan Cook (1971) dan Levin (1973)</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Konteks Sejarah Penemuan Cook (1971) dan Levin (1973).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kontribusi independen Stephen Cook dan Leonid Levin dalam menemukan masalah universal pertama di kelas NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makalah Stephen Cook (STOC 1971) berjudul 'The Complexity of Theorem-Proving Procedures'.</li>
    <li>Makalah Leonid Levin (1973) di Uni Soviet tentang masalah pencarian universal ('perebor').</li>
    <li>Kontribusi Richard Karp (1972) yang langsung memetakan 21 masalah kombinatorial dari hasil Cook.</li>
    <li>Perbedaan fokus awal: Cook membuktikan DNF-tautology co-NP-Complete (atau SAT NP-Complete), sedangkan Levin merumuskan versi pencarian.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Cook-Levin menyatakan bahwa masalah Boolean Satisfiability (SAT) bersifat NP-Complete: SAT berada di NP dan setiap bahasa L di NP dapat direduksi ke SAT dalam waktu polinomial (Cook, 1971, hal. 151-158; Levin, 1973, hal. 115-116).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum 1971, untuk membuktikan masalah X sulit di NP orang harus mereduksi setiap L in NP satu per satu. Setelah Cook membuktikan forall L in NP, L ≤_P SAT, pembuktian baru cukup menunjukkan SAT ≤_P X (Sipser, 2012, Teorema 7.37).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada makalah 1971 hanya sepanjang 8 halaman, Cook mengkodekan langkah komputasi berbatas polinomial n^k menjadi formula logika, lalu langsung mereduksi SAT ke masalah subgraph klik dan 3-SAT dalam naskah yang sama. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biografi pribadi tokoh di luar konteks kronologi penemuan ilmiahnya.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi landasan historis sebelum membedah konstruksi tabel eksekusi komputasi pada subbab berikutnya. Sumber: Cook (1971, hal. 151-158); Levin (1973, hal. 115-116); Sipser (2012, Bab 7.4).</p>

  </details>

  <details>
  <summary><h3>B. Representasi Komputasi Polinomial sebagai Tableau p(n) x p(n)</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Representasi Komputasi Polinomial sebagai Tableau p(n) x p(n).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan riwayat eksekusi komputasi nondeterministik berwaktu polinomial ke dalam kisi matriks dua dimensi berukuran polinomial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi bahasa sembarang L in NP diputuskan dalam waktu paling banyak p(n) = n^k.</li>
    <li>Struktur baris ke-i pada tableau sebagai potret lengkap konfigurasi komputasi pada langkah waktu ke-i.</li>
    <li>Mengapa lebar setiap konfigurasi juga dibatasi oleh p(n) sel memori.</li>
    <li>Penggunaan variabel Boolean x_{i, j, s} yang bernilai 1 jika sel baris i kolom j berisi simbol s.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tableau adalah matriks berukuran N x N dengan N = p(n) yang merekam seluruh deretan konfigurasi suatu komputasi nondeterministik sejak langkah awal i = 1 hingga langkah terakhir i = N (Sipser, 2012, Bab 7.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika himpunan simbol konfigurasi (gabungan alfabet memori dan tanda status kontrol) berukuran tetap c, maka jumlah total variabel Boolean yang dibutuhkan untuk menyandikan seluruh tableau adalah c * N^2 = O(p(n)^2), yang bersifat polinomial terhadap ukuran masukan n (Sipser, 2012, Bab 7.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk masukan berpanjang n = 4 dengan batas waktu p(n) = 16 dan 10 simbol konfigurasi, tableau memiliki 16 x 16 = 256 sel, sehingga dibutuhkan paling banyak 2.560 variabel Boolean x_{i, j, s}. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail transisi pita tunggal atau alfabet pita khusus secara mekanis (dibahas di Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan papan variabel Boolean yang siap dikunci oleh empat kelompok klausa logika pada subbab berikutnya. Sumber: Sipser (2012, Bab 7.4).</p>

  </details>

  <details>
  <summary><h3>C. Empat Kelompok Klausa Pengkodean Eksekusi</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Empat Kelompok Klausa Pengkodean Eksekusi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkai formula phi_{M, w} = phi_cell AND phi_start AND phi_accept AND phi_move untuk menjamin keabsahan tableau.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok phi_cell: setiap sel (i, j) berisi tepat satu simbol (minimal satu dan maksimal satu).</li>
    <li>Kelompok phi_start: baris pertama tableau wajib memuat konfigurasi awal dengan masukan w.</li>
    <li>Kelompok phi_accept: terdapat minimal satu sel pada tableau yang memuat simbol status terima.</li>
    <li>Kelompok phi_move: setiap baris ke-(i+1) mengikuti aturan transisi sah dari baris ke-i.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi Cook-Levin membentuk konjungsi empat sub-formula phi = phi_cell AND phi_start AND phi_accept AND phi_move sehingga penugasan yang memuaskan phi berkorespondensi satu-satu dengan cabang komputasi yang menerima masukan w (Sipser, 2012, Bab 7.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menjamin setiap sel (i, j) memuat tepat satu simbol dari himpunan C, phi_cell menyertakan klausa eksistensi OR_{s in C} x_{i, j, s} dan klausa keunikan AND_{s != t} (NOT x_{i, j, s} OR NOT x_{i, j, t}). Total klausa phi_cell berorde O(|C|^2 * N^2) (Sipser, 2012, Bab 7.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika himpunan simbol C memiliki 8 elemen, setiap sel menghasilkan 1 klausa OR berpanjang 8 dan 8*7/2 = 28 klausa keunikan berpanjang 2, memastikan tidak ada sel yang kosong ataupun berisi dua simbol sekaligus. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan variasi pembuktian alternatif berbasis sirkuit Boolean secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Fokus selanjutnya adalah memahami bagaimana phi_move cukup memeriksa jendela lokal kecil alih-alih membandingkan seluruh baris sekaligus. Sumber: Sipser (2012, Bab 7.4).</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi Transisi Lokal Menggunakan Jendela 2 x 3</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Verifikasi Transisi Lokal Menggunakan Jendela 2 x 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara phi_move memvalidasi keabsahan langkah komputasi secara lokal melalui jendela berukuran 2 baris x 3 kolom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa perubahan isi konfigurasi dari baris i ke i+1 hanya terjadi di sekitar posisi kontrol aktif.</li>
    <li>Definisi jendela 2 x 3 (tiga sel berturutan pada baris i dan tiga sel tepat di bawahnya pada baris i+1).</li>
    <li>Pendaftaran seluruh kombinasi 6 sel jendela 2 x 3 yang legal menurut aturan transisi.</li>
    <li>Pengkodean syarat setiap jendela 2 x 3 legal ke dalam bentuk CNF berukuran tetap.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jendela 2 x 3 adalah sub-matriks enam sel bersebelahan pada baris i dan i+1; suatu langkah komputasi sah secara global apabila seluruh jendela 2 x 3 dalam tableau merupakan jendela legal (Sipser, 2012, Bab 7.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tableau N x N, terdapat (N - 1) * (N - 2) jendela 2 x 3. Karena jumlah kombinasi simbol 6-tupel legal adalah konstanta tetap bergantung pada |C|, penyandian hukum tiap jendela memakan ukuran O(1) klausa, sehingga phi_move berukuran O(N^2) (Sipser, 2012, Bab 7.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tiga sel atas pada jendela 2 x 3 tidak mengandung penanda posisi kontrol aktif, maka tiga sel tepat di bawahnya wajib identik simbolnya. Jika ada penanda posisi kontrol di tengah, jendela bawah wajib mencerminkan pembaruan simbol dan pergeseran posisi kontrol satu langkah ke kiri atau kanan. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas trik optimasi ukuran formula menjadi O(t log t) dengan algoritma pengurutan jaringan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pembuktian bahwa total ukuran phi_{M, w} dan waktu pembentukannya benar-benar polinomial. Sumber: Sipser (2012, Bab 7.4); Arora & Barak (2009, Bab 2.3).</p>

  </details>

  <details>
  <summary><h3>E. Analisis Kompleksitas Pembuktian dan Dampaknya bagi Teori</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Analisis Kompleksitas Pembuktian dan Dampaknya bagi Teori.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kompleksitas waktu pembentukan formula Cook-Levin serta menyimpulkan status SAT sebagai akar reduksi NP-Complete.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan ukuran keempat komponen formula: O(p(n)^2).</li>
    <li>Pembuktian waktu polinomial O(p(n)^2) untuk mencetak formula dari masukan w.</li>
    <li>Pembuktian dua arah: w in L ⇔ phi_{M, w} terpuaskan.</li>
    <li>Ringkasan pendekatan alternatif Arora-Barak memakai gerbang sirkuit Boolean.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh reduksi f(w) = &lt;phi_{M, w}&gt; dapat dibangun dalam waktu O(p(n)^2) dengan jumlah variabel dan klausa sebanding kuadrat batas waktu komputasi p(n), mengukuhkan SAT sebagai masalah NP-Complete pertama (Arora & Barak, 2009, Teorema 2.10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ukuran total keluaran adalah |phi_cell| + |phi_start| + |phi_accept| + |phi_move| = O(N^2) + O(N) + O(N^2) + O(N^2) = O(p(n)^2), dengan derajat eksponen polinomial bergantung hanya pada verifikator L dan bebas dari w (Cormen et al., 2022, Bab 34.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika bahasa L memiliki verifikator berwaktu n^2, maka masukan w sepanjang n = 10 menghasilkan N = 100 dan formula CNF berukuran sekitar puluhan ribu literal, yang dibangun secara deterministik dalam waktu O(n^4). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian Teorema Cook-Levin versi paralel (NC) atau versi probabilistik (PCP Theorem).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik tolak langsung untuk mereduksi SAT ke 3-SAT pada Bab 9, lalu ke masalah graf di Bab 10 sampai Bab 14. Sumber: Arora & Barak (2009, Bab 2.3); Cormen et al. (2022, Bab 34.4).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Reduksi SAT ke 3-SAT dan Variasi Formula Boolean</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan reduksi resmi dari SAT ke 3-SAT melalui pemecahan klausa dan padding literal, lalu mengulas varian terstruktur seperti NAE-3SAT, 1-in-3 SAT, dan Horn-SAT.</p>

  <details>
  <summary><h3>A. Pemecahan Klausa Panjang k > 3 dengan Variabel Bantu</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pemecahan Klausa Panjang k > 3 dengan Variabel Bantu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi pemecahan klausa berpanjang k ≥ 4 menjadi konjungsi k - 2 klausa berpanjang tepat 3 menggunakan k - 3 variabel bantu baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pengenalan variabel bantu z1, z2, ..., z_{k-3} yang unik per klausa panjang.</li>
    <li>Pola rantai klausa 3-literal: (l1 OR l2 OR z1) AND (NOT z1 OR l3 OR z2) ... AND (NOT z_{k-3} OR l_{k-1} OR l_k).</li>
    <li>Pembuktian mengapa bila semua literal l_1..l_k bernilai 0, rantai klausa pasti memaksa kontradiksi pada z.</li>
    <li>Pembuktian mengapa bila minimal satu l_j bernilai 1, selalu ada penugasan valid untuk seluruh z.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemecahan klausa mengubah klausa umum C = (l1 OR l2 OR ... OR lk) dengan k ≥ 4 menjadi rantai k - 2 klausa 3-CNF yang saling terikat oleh k - 3 variabel bantu baru z1, ..., z_{k-3} (Cormen et al., 2022, Bab 34.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk klausa berpanjang k ≥ 4, jumlah klausa 3-literal yang dihasilkan adalah k - 2 dan jumlah variabel tambahan adalah k - 3. Apabila l_j = 1, tetapkan z1 = ... = z_{j-2} = 1 (jika j ≥ 3) dan z_{j-1} = ... = z_{k-3} = 0 sehingga seluruh k - 2 klausa bernilai 1 (Sipser, 2012, Bab 7.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klausa berpanjang 5: (x1 OR NOT x2 OR x3 OR NOT x4 OR x5) dipecah memakai 2 variabel bantu z1, z2 menjadi 3 klausa: (x1 OR NOT x2 OR z1) AND (NOT z1 OR x3 OR z2) AND (NOT z2 OR NOT x4 OR x5). Jika hanya x3 = 1, pilih z1 = 1 dan z2 = 0 sehingga ketiga klausa bernilai 1. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyederhanaan klausa duplikat atau penghapusan literal murni pada pre-processing pemecah SAT.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan separuh pekerjaan reduksi SAT ≤_P 3-SAT sebelum menangani klausa pendek berpanjang 1 dan 2. Sumber: Cormen et al. (2022, Bab 34.4); Sipser (2012, Bab 7.4).</p>

  </details>

  <details>
  <summary><h3>B. Penanganan Klausa Pendek Berpanjang 1 dan 2</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Penanganan Klausa Pendek Berpanjang 1 dan 2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeragamkan klausa berpanjang 1 dan 2 menjadi klausa berpanjang tepat 3 literal tanpa mengubah kepuasan formula.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan definisi 3-SAT 'maksimal 3 literal' versus 'tepat 3 literal berbeda'.</li>
    <li>Teknik padding dengan 1 variabel bantu p untuk klausa berpanjang 2: (l1 OR l2 OR p) AND (l1 OR l2 OR NOT p).</li>
    <li>Teknik padding dengan 2 variabel bantu p, q untuk klausa berpanjang 1: 4 klausa kombinasi tanda p dan q.</li>
    <li>Mengapa duplikasi literal seperti (l1 OR l1 OR l1) ditolak pada definisi ketat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memenuhi definisi ketat 3-SAT di mana setiap klausa berisi tepat tiga literal dari variabel berbeda, klausa pendek berpanjang 1 dan 2 diperluas menggunakan variabel bantu p dan q dengan mencantumkan seluruh kombinasi polaritasnya (Cormen et al., 2022, Bab 34.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klausa (l1 OR l2) diganti menjadi (l1 OR l2 OR p) AND (l1 OR l2 OR NOT p), yang bernilai 1 jika dan hanya jika (l1 OR l2) = 1. Klausa (l1) diganti dengan konjungsi 4 klausa (l1 OR p OR q) AND (l1 OR p OR NOT q) AND (l1 OR NOT p OR q) AND (l1 OR NOT p OR NOT q) (Cormen et al., 2022, Bab 34.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klausa tunggal (x1) dengan variabel bantu p, q menjadi 4 klausa berpanjang 3. Jika x1 = 0, apa pun nilai (p, q) yang dipilih di {0,1}^2, tepat satu dari empat klausa itu menjadi (0 OR 0 OR 0) = 0, memaksa x1 wajib bernilai 1. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik reduksi unit propagation sebagai algoritma heuristik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin setiap klausa hasil reduksi berukuran tepat 3 literal sehingga aman dipakai pada konstruksi gadget Clique dan Subset Sum. Sumber: Cormen et al. (2022, Bab 34.4).</p>

  </details>

  <details>
  <summary><h3>C. Bukti Lengkap Kesetaraan SAT ke 3-SAT</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Bukti Lengkap Kesetaraan SAT ke 3-SAT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pembuktian lengkap dua arah dan analisis kompleksitas polinomial untuk reduksi SAT ≤_P 3-SAT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan total klausa baru yang paling banyak 4 kali jumlah literal asal.</li>
    <li>Langkah 1: 3-SAT in NP lewat verifikator evaluasi 3 literal per klausa.</li>
    <li>Langkah 2: Arah maju jika phi terpuaskan maka hasil transformasi 3-CNF terpuaskan.</li>
    <li>Langkah 3: Arah balik memproyeksikan penugasan 3-CNF kembali ke variabel asal phi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi pemecahan klausa panjang dan padding klausa pendek membentuk reduksi waktu linear SAT ≤_P 3-SAT, membuktikan bahwa 3-SAT bersifat NP-Complete (Arora & Barak, 2009, Teorema 2.10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika formula CNF awal memiliki L total kemunculan literal pada r klausa, transformasi menghasilkan paling banyak 4 * L klausa 3-literal dan maksimal L variabel tambahan, dengan waktu konstruksi O(L) (Cormen et al., 2022, Teorema 34.10).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Formula SAT dengan 3 klausa berpanjang masing-masing 1, 2, dan 5 literal (total 8 literal) diubah menjadi 4 + 2 + 3 = 9 klausa 3-SAT menggunakan 2 + 1 + 2 = 5 variabel bantu baru. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi jumlah klausa memakai bentuk Tseitin bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadikan 3-SAT sebagai titik berangkat standar bagi seluruh bab pembuktian kombinatorial selanjutnya. Sumber: Arora & Barak (2009, Bab 2.3); Cormen et al. (2022, Bab 34.4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kembali variabel bantu z yang sama di dua klausa berbeda sehingga kedua klausa saling mengunci nilai z secara keliru.</p>

  </details>

  <details>
  <summary><h3>D. Varian NAE-3SAT dan 1-in-3 SAT</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Varian NAE-3SAT dan 1-in-3 SAT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mereduksi 3-SAT ke varian terstruktur Not-All-Equal 3-SAT (NAE-3SAT) dan 1-in-3 SAT sebagai alat bantu reduksi graf.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi NAE-3SAT: setiap klausa 3-literal harus memuat minimal satu literal bernilai 1 dan minimal satu bernilai 0.</li>
    <li>Definisi 1-in-3 SAT: setiap klausa 3-literal harus memuat tepat satu literal bernilai 1.</li>
    <li>Reduksi 3-SAT ≤_P NAE-4SAT ≤_P NAE-3SAT dengan satu variabel acuan global s.</li>
    <li>Mengapa NAE-3SAT sangat berguna untuk membuktikan NP-Completeness masalah pewarnaan graf dan Max-Cut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NAE-3SAT menuntut setiap klausa 3-literal tidak seluruhnya bernilai 1 dan tidak seluruhnya bernilai 0, sedangkan 1-in-3 SAT menuntut tepat satu dari tiga literal bernilai 1. Keduanya terbukti NP-Complete lewat reduksi dari 3-SAT (Garey & Johnson, 1979, Bab 3.1.3 & Appendix LO3/LO4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mereduksi 3-SAT ke NAE-4SAT, tambahkan variabel global s ke setiap klausa: (l1 OR l2 OR l3 OR s). Karena penugasan komplementer sigma_bar juga sah pada NAE, salah satu dari sigma atau sigma_bar menetapkan s = 0, memaksa (l1 OR l2 OR l3) punya minimal satu literal 1 (Garey & Johnson, 1979, Bab 3.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada NAE-3SAT, klausa (1, 1, 0) diterima karena ada nilai 1 dan 0, sedangkan (1, 1, 1) ditolak. Pada 1-in-3 SAT, klausa (1, 0, 0) diterima sedangkan (1, 1, 0) ditolak. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian Planar 3-SAT atau Monotone SAT secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan jembatan reduksi yang bersih menuju masalah 3-Coloring dan pemisahan himpunan pada Bab 16. Sumber: Garey & Johnson (1979, Bab 3.1).</p>

  </details>

  <details>
  <summary><h3>E. Horn-SAT sebagai Fragmen Polinomial</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Horn-SAT sebagai Fragmen Polinomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan definisi klausa Horn dan algoritma propagasi unit berwaktu linear untuk memutuskan Horn-SAT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi klausa Horn: klausa CNF yang memuat paling banyak satu literal positif.</li>
    <li>Bentuk implikasi klausa Horn: (p1 AND p2 AND ... AND pk) → q, atau fakta tunggal (q), atau klausa negatif murni.</li>
    <li>Algoritma serakah propagasi satuan (unit propagation) mulai dari seluruh fakta positif tunggal.</li>
    <li>Alasan Horn-SAT menjadi dasar pemrograman logika seperti Prolog dan tetap berada di kelas P.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Horn-SAT adalah pembatasan masalah SAT di mana setiap klausa memiliki paling banyak satu literal tak ternegasikan (positif); masalah ini dapat diputuskan dalam waktu linear (Cormen et al., 2022, Bab 34.4; Kleinberg & Tardos, 2005, Bab 8).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dengan seluruh variabel bernilai 0. Selama masih ada klausa implikasi (p1 AND ... AND pk → q) dengan semua p_i = 1 dan q = 0, ubah q menjadi 1. Terakhir periksa seluruh klausa negatif murni (NOT p1 OR ... OR NOT pk); waktu total O(L) dengan L total literal (Arora & Barak, 2009, Soal 2.13).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan fakta (x1) dan aturan (x1 → x2), (x1 AND x2 → x3), serta syarat negatif (NOT x2 OR NOT x3). Propagasi memaksa x1=1, lalu x2=1, lalu x3=1, sehingga syarat negatif (0 OR 0) dilanggar dan instans dinyatakan tak terpuaskan. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mesin inferensi SLD-resolution pada bahasa Prolog.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi peta fragmen logika: 2-SAT dan Horn-SAT berada di kelas P, sedangkan 3-SAT dan NAE-3SAT adalah NP-Complete. Sumber: Cormen et al. (2022, Soal 34-3 / Bab 34.4); Arora & Barak (2009, Soal 2.13).</p>

  </details>

  <details>
  <summary><h3>F. Reduksi Circuit-SAT ke 3-SAT</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Reduksi Circuit-SAT ke 3-SAT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan sembarang sirkuit Boolean asiklik langsung menjadi instans 3-SAT melalui penyandian tiap gerbang AND, OR, dan NOT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi masalah Circuit-SAT: menentukan apakah sirkuit kombinasi asiklik memiliki masukan yang menghasilkan keluaran 1.</li>
    <li>Penambahan satu variabel keluaran untuk setiap kabel keluaran gerbang.</li>
    <li>Tabel klausa 3-CNF penyandi gerbang NOT, AND, OR, dan kabel keluaran akhir (w_out).</li>
    <li>Keuntungan memulai reduksi dari Circuit-SAT dibanding formula CNF umum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Circuit-SAT menanyakan apakah terdapat vektor masukan biner bagi sirkuit logika asiklik C sehingga gerbang keluarannya bernilai 1; reduksi langsung Circuit-SAT ≤_P 3-SAT membuktikan kesetaraan kedua masalah (Cormen et al., 2022, Bab 34.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sirkuit C memiliki g gerbang, tiap gerbang dikodekan menjadi maksimal 4 klausa berpanjang paling banyak 3 literal (setelah padding), ditambah satu klausa tunggal (w_out) yang dipad menjadi 4 klausa. Total klausa 3-SAT paling banyak 4g + 4 = O(g) (Cormen et al., 2022, Bab 34.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sirkuit kecil dengan masukan x1, x2, gerbang g1 = NOT x1, gerbang g2 = g1 AND x2, dan keluaran g2 = 1 menghasilkan variabel {x1, x2, g1, g2} dengan 2 klausa untuk NOT, 3 klausa untuk AND, dan syarat g2 = 1, yang terpuaskan oleh (x1=0, x2=1, g1=1, g2=1). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian langsung NP-Hardness Circuit-SAT dari komputasi polinomial.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan keluarga logika dan membuka rangkaian reduksi ke masalah teori graf mulai Bab 10. Sumber: Cormen et al. (2022, Bab 34.4).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Masalah k-Clique dan Reduksi dari 3-SAT</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan reduksi klasik pertama dari domain logika ke domain graf: membuktikan masalah k-Clique bersifat NP-Complete melalui reduksi langsung dari 3-SAT.</p>

  <details>
  <summary><h3>A. Definisi Formal Masalah k-Clique dan Keanggotaannya di NP</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Definisi Formal Masalah k-Clique dan Keanggotaannya di NP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan masalah keputusan CLIQUE pada graf tak berarah serta membuktikan keanggotaannya di dalam kelas NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian klik (clique) sebagai subgraf lengkap di mana setiap pasang simpul terhubung langsung oleh sisi.</li>
    <li>Definisi bahasa CLIQUE = {&lt;G, k&gt; | graf G memuat klik berukuran k}.</li>
    <li>Peran parameter k sebagai bagian dari masukan (bukan konstanta tetap).</li>
    <li>Verifikator polinomial O(k^2) yang memeriksa ketetanggaan seluruh pasangan simpul dalam sertifikat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf tak berarah G = (V, E), suatu klik berukuran k adalah himpunan bagian S ⊆ V dengan |S| = k sedemikian rupa sehingga untuk setiap pasangan simpul berbeda u, v in S berlaku (u, v) in E (Sipser, 2012, Bab 7.5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji apakah CLIQUE in NP, gunakan himpunan S berisi k simpul sebagai sertifikat. Verifikator memeriksa |S| = k, keunikan elemen S, dan keberadaan k*(k-1)/2 sisi di E dalam waktu O(k^2 * |E|) ≤ O(|V|^4), yang bersifat polinomial terhadap ukuran masukan (Cormen et al., 2022, Bab 34.5.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf 5 simpul {1,2,3,4,5} dengan 7 sisi, untuk menguji sertifikat S = {1,2,4} (k = 3), verifikator memeriksa tepat 3*2/2 = 3 pasang sisi: (1,2), (1,4), dan (2,4). Jika ketiganya ada di E, sertifikat diterima. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pencarian klik maksimal seperti algoritma Bron-Kerbosch.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat pertama (CLIQUE in NP) sebelum kita merancang reduksi dari 3-SAT pada subbab berikutnya. Sumber: Sipser (2012, Bab 7.5); Cormen et al. (2022, Bab 34.5.1).</p>

  </details>

  <details>
  <summary><h3>B. Pengkodean Klausa 3-SAT Menjadi Kelompok Tiga Simpul</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pengkodean Klausa 3-SAT Menjadi Kelompok Tiga Simpul.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi himpunan simpul graf G pada reduksi 3-SAT ≤_P CLIQUE dengan memetakan setiap klausa menjadi satu kelompok tiga simpul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan k kelompok (triple) simpul V_1, V_2, ..., V_k untuk k klausa formula 3-CNF.</li>
    <li>Penamaan setiap simpul v_{i, j} mewakili kemunculan literal ke-j pada klausa ke-i.</li>
    <li>Penetapan target ukuran klik sama dengan jumlah klausa k.</li>
    <li>Alasan mengapa tidak boleh ada sisi di dalam kelompok V_i yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam konstruksi Sipser dan CLRS, sebuah formula 3-CNF phi dengan k klausa C_1, ..., C_k dipetakan ke graf dengan tepat 3k simpul yang terbagi ke dalam k kelompok terpisah V_1, ..., V_k, masing-masing beranggotakan tiga simpul literal (Sipser, 2012, Teorema 7.32; Cormen et al., 2022, Teorema 34.11).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah simpul total adalah |V| = 3k. Karena tidak ada sisi di dalam kelompok V_i yang sama, setiap k-clique yang mungkin terbentuk di graf G wajib memilih tepat satu simpul dari setiap kelompok V_i (untuk i = 1, ..., k) melalui prinsip rumah merpati (pigeonhole principle) (Sipser, 2012, Bab 7.5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika formula 3-SAT memiliki k = 4 klausa, graf hasil reduksi memiliki 12 simpul yang terpartisi ke dalam 4 kolom masing-masing 3 simpul, dengan target ukuran klik k = 4. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian reduksi jika formula memiliki klausa berpanjang tidak seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan struktur dasar simpul graf sebelum menetapkan aturan pemasangan sisi antarkelompok. Sumber: Sipser (2012, Bab 7.5); Cormen et al. (2022, Bab 34.5.1).</p>

  </details>

  <details>
  <summary><h3>C. Aturan Pemasangan Sisi Antarkelompok dan Konsistensi Literal</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Aturan Pemasangan Sisi Antarkelompok dan Konsistensi Literal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan syarat tepat kapan dua simpul dari kelompok klausa berbeda dihubungkan oleh sisi agar tidak memicu kontradiksi variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat 1: Kedua simpul harus berasal dari kelompok klausa yang berbeda (i != r).</li>
    <li>Syarat 2: Kedua literal tidak boleh saling menegasikan (bukan pasangan x_m dan NOT x_m).</li>
    <li>Mengapa dua kemunculan literal yang sama (x_m dan x_m) tetap boleh dihubungkan.</li>
    <li>Batas jumlah sisi maksimal O(k^2) yang menjaga waktu konstruksi tetap polinomial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua simpul v_{i, a} in V_i dan v_{r, b} in V_r dihubungkan oleh sisi pada graf G jika dan hanya jika i != r dan literal milik keduanya tidak saling bertentangan (yaitu bukan l_a = NOT l_b) (Cormen et al., 2022, Bab 34.5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Graf G memiliki maksimal (3k * (3k - 3)) / 2 = O(k^2) sisi. Pengecekan apakah dua literal saling menegasikan memakan O(log m) waktu, sehingga total waktu konstruksi graf &lt;G, k&gt; adalah O(k^2 * log m), yang jelas polinomial terhadap panjang formula phi (Sipser, 2012, Bab 7.5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Simpul bernilai x1 di klausa 1 dihubungkan ke simpul x1 dan simpul x2 di klausa 2, tetapi tidak dihubungkan ke simpul NOT x1 di klausa 2. Dengan demikian, klik berukuran k tidak pernah dapat memilih x1 dan NOT x1 secara bersamaan. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas representasi matriks ketetanggaan terkompresi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mekanisme kunci yang mengikat logika kepuasan klausa dengan geometri graf klik pada pembuktian subbab berikutnya. Sumber: Cormen et al. (2022, Bab 34.5.1); Sipser (2012, Bab 7.5).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melarang sisi antara x_m dan NOT x_m, atau malah melarang sisi antara dua simpul yang sama-sama x_m.</p>

  </details>

  <details>
  <summary><h3>D. Pembuktian Biimplikasi Penugasan Benar dan k-Clique</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pembuktian Biimplikasi Penugasan Benar dan k-Clique.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dua arah kesetaraan antara keterpuasan formula 3-SAT dengan keberadaan klik berukuran k pada graf G.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah maju: dari penugasan kebenaran sigma yang memuaskan phi, pilih satu literal bernilai 1 dari tiap klausa.</li>
    <li>Bukti bahwa k simpul terpilih membentuk klik lengkap karena tidak ada kontradiksi nilai.</li>
    <li>Arah balik: dari himpunan S berisi k-clique, buktikan tiap kelompok V_i menyumbang tepat satu simpul.</li>
    <li>Konstruksi penugasan sigma yang konsisten dari S dan penetapan nilai bebas bagi variabel tak terpilih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi 3-SAT ≤_P CLIQUE sah karena formula phi terpuaskan jika dan hanya jika graf hasil konstruksi G memuat klik berukuran k = jumlah klausa phi (Sipser, 2012, Teorema 7.32).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arah balik: misalkan S adalah klik berukuran k di G. Karena setiap kelompok V_i adalah himpunan bebas (tanpa sisi internal), |S intersect V_i| ≤ 1 untuk semua i, memaksa |S intersect V_i| = 1. Setiap simpul di S menentukan nilai literalnya menjadi 1; karena tidak ada pasangan bertentangan yang terhubung sisi, penugasan ke variabel bersifat konsisten (Cormen et al., 2022, Bab 34.5.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf 3 kelompok V1={x1, x2, NOT x3}, V2={NOT x1, x2, x3}, V3={x1, NOT x2, x3}, memilih klik S = {x1 di V1, x2 di V2, x1 di V3} memulihkan penugasan konsisten x1 = 1, x2 = 1, dan x3 = 0 (bebas). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jumlah klik yang terbentuk dari jumlah penugasan pemuas yang berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan bukti NP-Completeness CLIQUE yang langsung dipakai untuk membuktikan Independent Set di Bab 11. Sumber: Sipser (2012, Bab 7.5); Cormen et al. (2022, Bab 34.5.1).</p>

  </details>

  <details>
  <summary><h3>E. Simulasi Numerik Reduksi 3 Klausa Menjadi Graf 9 Simpul</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Simulasi Numerik Reduksi 3 Klausa Menjadi Graf 9 Simpul.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak langkah demi langkah reduksi sebuah formula 3-SAT konkret berjumlah 3 klausa menjadi graf 9 simpul beserta pengecekan kliknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Instans uji: phi = (x1 OR NOT x2 OR x3) AND (NOT x1 OR x2 OR x3) AND (x1 OR x2 OR NOT x3).</li>
    <li>Pemetaan 9 simpul ke dalam kelompok V_1, V_2, V_3 dan daftar sisi yang terbentuk.</li>
    <li>Identifikasi 3-clique yang terbentuk serta pemulihan penugasan pemuasnya.</li>
    <li>Uji coba instans tak terpuaskan (misalnya tambahan klausa yang memicu kontradiksi) untuk melihat hilangnya 3-clique.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simulasi konkret pada graf kecil memastikan pemahaman operasional tentang bagaimana kendala antarklausa diterjemahkan menjadi ketiadaan sisi antar simpul bertentangan (Cormen et al., 2022, Gambar 34.14).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada instans 3 klausa dengan 9 simpul, jumlah pasangan antarkelompok maksimal adalah 3 * (3 * 3) = 27 pasang sisi potensial. Setelah membuang pasangan kontradiktif (seperti x1 di V_1 dengan NOT x1 di V_2), tersisa sisi-sisi konsisten yang dapat diperiksa langsung untuk menemukan segitiga (3-clique) (Cormen et al., 2022, Bab 34.5.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memilih x1 dari V_1, x2 dari V_2, dan x1 dari V_3 membentuk segitiga karena tidak ada pasangan yang bertentangan. Penugasan x1 = 1, x2 = 1 (dan x3 = 0) memuaskan ketiga klausa: (1 OR 0 OR 0)=1, (0 OR 1 OR 0)=1, (1 OR 1 OR 1)=1. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas visualisasi graf skala besar dengan ratusan klausa.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk membalik sisi graf guna memperoleh reduksi ke Independent Set di Bab 11. Sumber: Cormen et al. (2022, Bab 34.5.1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Independent Set dan Reduksi Komplemen Graf</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan NP-Completeness masalah Independent Set lewat transformasi komplemen graf dari k-Clique serta alternatif reduksi langsung dari 3-SAT.</p>

  <details>
  <summary><h3>A. Definisi Himpunan Bebas (Independent Set) dan Keanggotaan NP</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Definisi Himpunan Bebas (Independent Set) dan Keanggotaan NP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan masalah keputusan INDEPENDENT-SET pada graf tak berarah dan merancang verifikator waktu polinomialnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian independent set S ⊆ V: tidak ada dua simpul di S yang terhubung oleh sisi di E.</li>
    <li>Definisi bahasa INDEPENDENT-SET = {&lt;G, k&gt; | G memiliki himpunan bebas berukuran k}.</li>
    <li>Verifikator polinomial O(k^2 + |E|) untuk memeriksa ketiadaan sisi internal pada sertifikat S.</li>
    <li>Perbedaan himpunan bebas maksimal (maximal) versus maksimum (maximum).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf tak berarah G = (V, E), himpunan simpul S ⊆ V disebut independent set apabila untuk setiap pasangan simpul u, v in S, sisi (u, v) tidak terdapat di dalam E (Kleinberg & Tardos, 2005, Bab 8.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertifikat keanggotaan INDEPENDENT-SET adalah daftar k simpul S. Verifikator memastikan |S| = k dan mengecek setiap pasang u, v in S bahwa (u, v) not in E dalam waktu O(k^2) menggunakan matriks ketetanggaan atau O(|V| + |E|) dengan penandaan array, membuktikan INDEPENDENT-SET in NP (Kleinberg & Tardos, 2005, Bab 8.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf siklus C_6 (6 simpul membentuk lingkaran), himpunan simpul bernomor ganjil {1, 3, 5} adalah independent set berukuran 3 karena tidak ada sisi yang menghubungkan 1-3, 3-5, maupun 1-5. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah Weighted Independent Set pada pohon yang dapat diselesaikan dengan DP linear.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal sebelum kita mereduksi CLIQUE ke INDEPENDENT-SET lewat graf komplemen. Sumber: Kleinberg & Tardos (2005, Bab 8.1).</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi Graf Komplemen dan Waktu Transformasinya</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Konstruksi Graf Komplemen dan Waktu Transformasinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan graf komplemen G_bar dan menganalisis kompleksitas waktu serta ruang transformasi dari graf asal G.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi graf komplemen G_bar = (V, E_bar) dengan E_bar = {(u, v) | u != v dan (u, v) not in E}.</li>
    <li>Konstruksi G_bar dari matriks ketetanggaan G dalam waktu O(|V|^2) dengan membalik bit 0 dan 1 di luar diagonal.</li>
    <li>Penjagaan parameter k tetap sama: &lt;G, k&gt; dipetakan ke &lt;G_bar, k&gt;.</li>
    <li>Mengapa graf jarang (sparse) berjumlah |E| = O(|V|) tetap menghasilkan graf komplemen padat O(|V|^2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf komplemen G_bar memiliki himpunan simpul yang identik dengan G, tetapi himpunan sisinya tepat merupakan kebalikan dari sisi non-diri di G: sepasang simpul bertetangga di G_bar jika dan hanya jika keduanya tidak bertetangga di G (Arora & Barak, 2009, Bab 2.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n = |V| simpul, jumlah total pasangan tak terurut adalah n*(n-1)/2. Membangun E_bar memakan waktu O(n^2), yang masih kuadratik dan sepenuhnya polinomial terhadap ukuran masukan pengkodean graf G (Kleinberg & Tardos, 2005, Bab 8.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf lintasan P_4 (4 simpul: 1-2-3-4) memiliki 3 sisi. Graf komplemennya P_4_bar memiliki 6 - 3 = 3 sisi yaitu (1,3), (1,4), dan (2,4), yang membentuk graf lintasan isomorfik 3-1-4-2. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah pengenalan graf self-complementary.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan fungsi transformasi f(&lt;G, k&gt;) = &lt;G_bar, k&gt; yang siap dibuktikan biimplikasinya pada subbab berikut. Sumber: Arora & Barak (2009, Bab 2.2); Kleinberg & Tardos (2005, Bab 8.1).</p>

  </details>

  <details>
  <summary><h3>C. Bukti Kesetaraan k-Clique di G dengan k-Independent Set di G_bar</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Bukti Kesetaraan k-Clique di G dengan k-Independent Set di G_bar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan biimplikasi dua arah bahwa himpunan S adalah klik di G jika dan hanya jika S adalah independent set di G_bar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah maju: jika S klik di G, maka seluruh pasangan (u, v) in S ada di E sehingga tidak ada di E_bar.</li>
    <li>Arah balik: jika S himpunan bebas di G_bar, maka tidak ada pasangan (u, v) in S di E_bar sehingga semuanya ada di E.</li>
    <li>Kesimpulan langsung: CLIQUE ≤_P INDEPENDENT-SET dalam waktu O(|V|^2).</li>
    <li>Simetri penuh: INDEPENDENT-SET ≤_P CLIQUE juga berlaku dengan fungsi komplemen yang sama.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan dualitas ketiadaan sisi, sebuah himpunan bagian simpul S ⊆ V membentuk klik berukuran k pada graf G jika dan hanya jika himpunan S yang sama membentuk independent set berukuran k pada graf komplemen G_bar (Kleinberg & Tardos, 2005, Teorema 8.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Secara kuantor logika: (forall u != v in S, (u, v) in E) ⇔ (forall u != v in S, (u, v) not in E_bar). Karena kedua pernyataan ekuivalen identik dan transformasi berjalan dalam O(|V|^2), maka CLIQUE ≤_P INDEPENDENT-SET terbukti lengkap (Arora & Barak, 2009, Bab 2.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf bintang K_{1,3} dengan pusat 0 dan daun {1, 2, 3}, himpunan {1, 2, 3} adalah independent set berukuran 3. Di graf komplemennya, pusat 0 terisolasi dan {1, 2, 3} terhubung penuh membentuk segitiga (3-clique). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah Independent Dominating Set.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bukti NP-Completeness INDEPENDENT-SET sebelum melihat metode reduksi langsung dan aplikasi praktisnya. Sumber: Kleinberg & Tardos (2005, Bab 8.1); Arora & Barak (2009, Bab 2.2).</p>

  </details>

  <details>
  <summary><h3>D. Reduksi Langsung Alternatif dari 3-SAT ke Independent Set</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Reduksi Langsung Alternatif dari 3-SAT ke Independent Set.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi reduksi langsung 3-SAT ≤_P INDEPENDENT-SET menggunakan segitiga klausa dan sisi konflik literal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuatan k buah segitiga (3-clique) mewakili k klausa di formula 3-SAT.</li>
    <li>Penambahan sisi konflik langsung antara setiap simpul x_i dengan simpul NOT x_i di seluruh segitiga.</li>
    <li>Penetapan target ukuran himpunan bebas sama dengan jumlah klausa k.</li>
    <li>Perbandingan kepraktisan metode segitiga konflik dengan metode komplemen dari CLIQUE.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode reduksi langsung Kleinberg & Tardos (2005, Bab 8.2) memetakan setiap klausa 3-SAT menjadi subgraf segitiga (K_3) dan menghubungkan pasangan literal yang saling bertentangan oleh sisi konflik, menghasilkan instans INDEPENDENT-SET dengan target k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena setiap segitiga hanya mengizinkan maksimal satu simpul terpilih ke dalam independent set, memilih k simpul memaksa tepat satu simpul dipilih per segitiga. Adanya sisi konflik antara x_m dan NOT x_m memastikan tidak ada variabel yang diberi nilai ganda 1 dan 0 sekaligus (Kleinberg & Tardos, 2005, Teorema 8.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 2 klausa (x1 OR x2 OR x3) AND (NOT x1 OR NOT x2 OR x3), terbentuk dua segitiga (total 6 simpul, 6 sisi segitiga) ditambah 2 sisi konflik (x1-NOT x1 dan x2-NOT x2). Memilih x1 di segitiga pertama dan NOT x2 di segitiga kedua membentuk independent set berukuran 2. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reduksi ke planar independent set.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kesetaraan konseptual antara graf konflik pada Independent Set dan graf kecocokan pada Clique. Sumber: Kleinberg & Tardos (2005, Bab 8.2).</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi Graf Interferensi dan Penjadwalan Bebas Konflik</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Aplikasi Graf Interferensi dan Penjadwalan Bebas Konflik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan teori Independent Set dengan masalah nyata seperti alokasi frekuensi radio dan penjadwalan tugas yang saling bertabrakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan menara pemancar atau tugas rapat sebagai simpul graf.</li>
    <li>Pemodelan konflik interferensi sinyal atau tumpang tindih waktu sebagai sisi graf.</li>
    <li>Mengapa memilih jumlah maksimum tugas bebas konflik identik dengan Maximum Independent Set.</li>
    <li>Kapan masalah penjadwalan tetap mudah (graf interval di P) versus umum (NP-Complete).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam rekayasa jaringan dan riset operasi, masalah memilih himpunan terbesar aktivitas yang tidak saling bertabrakan pada graf konflik umum merupakan realisasi langsung dari Maximum Independent Set (Garey & Johnson, 1979, Bab 1.2 & Appendix GT20).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika konflik antar tugas hanya berasal dari irisan selang waktu pada satu garis lurus (interval graph), algoritma serakah Earliest Finish Time menyelesaikannya dalam O(n log n) anggota P. Namun jika konflik melibatkan kendala ganda (ruangan dan instruktur sekaligus), graf konflik bersifat umum sehingga mencari k tugas bebas konflik menjadi NP-Complete (Kleinberg & Tardos, 2005, Bab 4.1 & 8.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan 5 menara {A,B,C,D,E} dengan konflik jarak dekat {(A,B), (B,C), (C,D), (D,E), (A,E)}. Memilih {A, C} adalah independent set berukuran 2 (valid), sedangkan menambah E melanggar sisi konflik (A, E), sehingga maksimum menara berkanal sama adalah 2. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pewarnaan graf untuk multi-kanal secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca ke masalah Vertex Cover di Bab 12 yang merupakan komplemen himpunan simpul dari Independent Set. Sumber: Kleinberg & Tardos (2005, Bab 4.1 & 8.1); Garey & Johnson (1979, Appendix GT20).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Vertex Cover dan Dualitas Struktural dengan Independent Set</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan NP-Completeness masalah Vertex Cover melalui relasi komplemen himpunan simpul terhadap Independent Set serta mengaitkannya dengan Set Cover.</p>

  <details>
  <summary><h3>A. Definisi Penutup Simpul (Vertex Cover) dan Keanggotaan NP</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Definisi Penutup Simpul (Vertex Cover) dan Keanggotaan NP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan masalah keputusan VERTEX-COVER pada graf tak berarah dan membuktikan keanggotaannya di dalam kelas NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi vertex cover C ⊆ V: setiap sisi (u, v) in E memiliki minimal satu ujung di dalam C.</li>
    <li>Definisi bahasa VERTEX-COVER = {&lt;G, k&gt; | G memiliki vertex cover berukuran paling banyak k}.</li>
    <li>Alasan syarat 'paling banyak k' setara dengan 'tepat k' untuk k ≤ |V|.</li>
    <li>Verifikator polinomial O(|V| + |E|) yang mengecek cakupan seluruh sisi graf.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada graf tak berarah G = (V, E), suatu vertex cover berukuran k adalah himpunan bagian simpul C ⊆ V dengan |C| ≤ k sehingga untuk setiap sisi (u, v) in E berlaku u in C atau v in C (Cormen et al., 2022, Bab 34.5.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan sertifikat himpunan C, verifikator menandai simpul anggota C dalam array Boolean berukuran |V| dalam O(|V|), memastikan |C| ≤ k, lalu memindai setiap sisi (u, v) in E untuk memeriksa apakah tanda[u] OR tanda[v] bernilai benar. Total waktu O(|V| + |E|) membuktikan VERTEX-COVER in NP (Cormen et al., 2022, Bab 34.5.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf bintang K_{1,4} dengan pusat 0 dan 4 daun {1, 2, 3, 4}, himpunan {0} saja sudah merupakan vertex cover berukuran 1 karena keempat sisi graf semuanya menyentuh simpul 0. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah Edge Cover (yang dapat diselesaikan dalam waktu polinomial lewat pencocokan maksimum).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat pertama NP sebelum membuktikan dualitas langsung antara Vertex Cover dan Independent Set. Sumber: Cormen et al. (2022, Bab 34.5.2).</p>

  </details>

  <details>
  <summary><h3>B. Lema Fundamental: Komplemen Himpunan Simpul</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Lema Fundamental: Komplemen Himpunan Simpul.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan lema bahwa himpunan S adalah independent set di G jika dan hanya jika V \ S adalah vertex cover di G.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna himpunan komplemen simpul V \ S pada graf G tetap (berbeda dengan graf komplemen G_bar).</li>
    <li>Bukti arah maju: jika S bebas sisi internal, maka setiap sisi di E wajib punya minimal satu ujung di luar S.</li>
    <li>Bukti arah balik: jika V \ S menyentuh semua sisi, maka tidak ada sisi yang kedua ujungnya berada di S.</li>
    <li>Hubungan kuantitatif: alpha(G) + tau(G) = |V| (teorema Gallai bagian pertama).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang graf G = (V, E) dan himpunan bagian S ⊆ V, himpunan S merupakan independent set jika dan hanya jika komplemennya V \ S merupakan vertex cover pada graf G yang sama (Kleinberg & Tardos, 2005, Lema 8.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pernyataan 'tidak ada sisi (u, v) in E dengan u in S dan v in S' secara logika ekuivalen dengan kontraposisinya 'untuk semua (u, v) in E, berlaku u not in S atau v not in S', yang persis berarti u in (V \ S) atau v in (V \ S). Akibatnya ukuran himpunan bebas maksimum alpha(G) dan penutup simpul minimum tau(G) memenuhi alpha(G) + tau(G) = |V| (Kleinberg & Tardos, 2005, Bab 8.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf persegi C_4 dengan simpul {1, 2, 3, 4} dan sisi {1-2, 2-3, 3-4, 4-1}, himpunan {1, 3} adalah independent set berukuran 2, dan komplemennya {2, 4} adalah vertex cover berukuran 4 - 2 = 2. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Gallai bagian kedua tentang edge cover dan matching.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan lema langsung untuk mereduksi INDEPENDENT-SET ke VERTEX-COVER dalam waktu linear. Sumber: Kleinberg & Tardos (2005, Bab 8.1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar konsep komplemen simpul V \ S pada graf G yang sama dengan graf komplemen G_bar yang membalik sisi.</p>

  </details>

  <details>
  <summary><h3>C. Reduksi Linear Independent Set ke Vertex Cover</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Reduksi Linear Independent Set ke Vertex Cover.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun reduksi INDEPENDENT-SET ≤_P VERTEX-COVER dengan mempertahankan graf G dan mengubah batas ukuran menjadi |V| - k.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi transformasi sederhana: f(&lt;G, k&gt;) = &lt;G, |V| - k&gt;.</li>
    <li>Penanganan kasus tepi apabila k > |V| atau k < 0 pada masukan.</li>
    <li>Waktu transformasi O(|V| + |E|) yang hanya menghitung ulang parameter angka target.</li>
    <li>Rantai reduksi lengkap: 3-SAT ≤_P CLIQUE ≤_P INDEPENDENT-SET ≤_P VERTEX-COVER.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena G memiliki independent set berukuran k jika dan hanya jika G memiliki vertex cover berukuran |V| - k, pemetaan &lt;G, k&gt; → &lt;G, |V| - k&gt; merupakan reduksi waktu polinomial dari INDEPENDENT-SET ke VERTEX-COVER (Kleinberg & Tardos, 2005, Teorema 8.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika 0 ≤ k ≤ |V|, keluaran reduksi adalah &lt;G, |V| - k&gt;; jika k > |V|, petakan ke instans penolakan tetap berukuran O(1). Karena graf G tidak berubah dan pengurangan |V| - k memakan waktu O(log |V|), seluruh reduksi berjalan dalam waktu linear O(|&lt;G, k&gt;|) (Cormen et al., 2022, Bab 34.5.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengetahui apakah sebuah graf dengan 15 simpul memiliki independent set berukuran k = 6, cukup ajukan pertanyaan ke pemecah VERTEX-COVER apakah graf tersebut memiliki vertex cover berukuran paling banyak 15 - 6 = 9. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reduksi langsung dari 3-SAT ke VERTEX-COVER memakai gadget sisi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengukuhkan VERTEX-COVER sebagai masalah NP-Complete yang siap dipakai untuk mereduksi Set Cover dan masalah jaringan lainnya. Sumber: Kleinberg & Tardos (2005, Bab 8.1); Cormen et al. (2022, Bab 34.5.2).</p>

  </details>

  <details>
  <summary><h3>D. Vertex Cover pada Graf Bipartit vs Graf Umum</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Vertex Cover pada Graf Bipartit vs Graf Umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kompleksitas Vertex Cover pada graf umum (NP-Complete) dengan graf bipartit (di kelas P melalui Teorema Konig).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Teorema Konig: pada graf bipartit, ukuran minimum vertex cover sama dengan ukuran maximum matching.</li>
    <li>Mengapa algoritma Hopcroft-Karp menyelesaikan Vertex Cover pada graf bipartit dalam O(|E| * sqrt(|V|)).</li>
    <li>Mengapa Teorema Konig gagal pada graf umum yang mengandung siklus ganjil (seperti segitiga K_3).</li>
    <li>Pelajaran penting: sifat struktural graf dapat memindahkan masalah dari NPC kembali ke P.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun VERTEX-COVER bersifat NP-Complete pada graf umum, pembatasannya pada graf bipartit berada di dalam kelas P berdasarkan Teorema Konig (1931) yang menyamakan penutup simpul minimum dengan pencocokan maksimum (Kleinberg & Tardos, 2005, Bab 7.5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada segitiga K_3 (graf non-bipartit), ukuran maximum matching adalah 1 sisi, sedangkan minimum vertex cover berukuran 2 simpul (tau(K_3) = 2 > 1). Sebaliknya pada graf bipartit manapun, selalu berlaku tau(G) = nu(G) dan solusinya dikonstruksi dari arus maksimum atau lintasan penambah (Kleinberg & Tardos, 2005, Bab 7.5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah graf bipartit 6 simpul dengan 3 pasang sisi terpisah memiliki maximum matching berukuran 3 dan minimum vertex cover berukuran 3, yang dapat ditemukan dalam milidetik tanpa pencarian eksponensial. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pencocokan Edmonds Blossom pada graf non-bipartit.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan batas halus kekerasan masalah kombinatorial sebelum mereduksi Vertex Cover ke Set Cover. Sumber: Kleinberg & Tardos (2005, Bab 7.5).</p>

  </details>

  <details>
  <summary><h3>E. Reduksi Lanjutan Vertex Cover ke Set Cover</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Reduksi Lanjutan Vertex Cover ke Set Cover.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan NP-Completeness masalah Set Cover lewat pemetaan langsung simpul graf menjadi himpunan bagian dari himpunan sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi masalah SET-COVER: semesta U, koleksi himpunan bagian S_1..S_m, dan anggaran k himpunan.</li>
    <li>Pemetaan graf G = (V, E): tetapkan semesta U = E (seluruh sisi graf).</li>
    <li>Untuk tiap simpul v in V, bentuk himpunan S_v berisi seluruh sisi yang menempel pada v.</li>
    <li>Pembuktian bahwa k himpunan menutup U jika dan hanya jika k simpul menutup semua sisi E.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah SET-COVER menanyakan apakah terdapat paling banyak k himpunan bagian dari koleksi F = {S_1, ..., S_m} yang gabungannya sama dengan semesta U; masalah ini dibuktikan NP-Complete lewat reduksi langsung VERTEX-COVER ≤_P SET-COVER (Kleinberg & Tardos, 2005, Teorema 8.5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan &lt;G, k&gt;, tetapkan U = E dan F = {S_v | v in V} di mana S_v = {e in E | e menempel pada v}. Ukuran masukan reduksi adalah O(|V| + |E|), dan C ⊆ V adalah vertex cover berukuran ≤ k jika dan hanya jika union_{v in C} S_v = E (Kleinberg & Tardos, 2005, Bab 8.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf dengan 4 simpul {A, B, C, D} dan 4 sisi {e1=(A,B), e2=(B,C), e3=(C,D), e4=(A,D)}, terbentuk S_A={e1,e4}, S_B={e1,e2}, S_C={e2,e3}, S_D={e3,e4}. Memilih {S_A, S_C} menutup seluruh semesta {e1, e2, e3, e4} sama seperti vertex cover {A, C}. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas inaproksimabilitas ln(n) pada Set Cover.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rumpun masalah penutupan dan membuka rumpun masalah lintasan/urutan (Hamiltonian Cycle) di Bab 13. Sumber: Kleinberg & Tardos (2005, Bab 8.1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Hamiltonian Cycle, Hamiltonian Path, dan Gadget Graf Berarah</h2></summary>

<p><strong>Catatan:</strong> Bab ini memaparkan pembuktian NP-Completeness masalah Hamiltonian Cycle melalui konstruksi gadget berlian dan gadget klausa dari 3-SAT, serta konversinya ke graf tak berarah.</p>

  <details>
  <summary><h3>A. Definisi Hamiltonian Cycle dan Path serta Keanggotaan NP</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Definisi Hamiltonian Cycle dan Path serta Keanggotaan NP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan masalah keputusan HAM-CYCLE dan HAM-PATH beserta verifikator waktu polinomialnya pada graf berarah maupun tak berarah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi siklus Hamiltonian sebagai siklus sederhana yang mengunjungi setiap simpul tepat satu kali.</li>
    <li>Definisi lintasan Hamiltonian dari simpul s ke simpul t yang mengunjungi semua simpul.</li>
    <li>Verifikator polinomial O(|V| + |E|): memeriksa permutasi simpul unik dan keberadaan sisi berturutan.</li>
    <li>Kesalahan umum menganggap sekadar daftar |V| sisi sudah menjamin siklus tunggal (bisa terpecah menjadi dua sub-siklus).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahasa HAM-CYCLE = {&lt;G&gt; | graf G memuat siklus sederhana yang melalui seluruh simpul di V tepat satu kali}, sedangkan HAM-PATH menanyakan keberadaan lintasan sederhana dari s ke t yang mengunjungi seluruh simpul V (Sipser, 2012, Bab 7.5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertifikat berupa barisan n = |V| simpul (v_1, v_2, ..., v_n). Verifikator memeriksa: (1) setiap simpul di V muncul tepat sekali dalam daftar, (2) untuk i = 1..n-1 berlaku (v_i, v_{i+1}) in E, dan (3) (v_n, v_1) in E. Seluruh pemeriksaan memakan waktu O(|V| + |E|), membuktikan HAM-CYCLE in NP (Cormen et al., 2022, Bab 34.5.3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf lengkap K_5, urutan (1, 2, 3, 4, 5, 1) adalah siklus Hamiltonian valid. Sebaliknya, gabungan dua segitiga terpisah (1, 2, 3, 1) dan (4, 5, 6, 4) mencakup seluruh 6 simpul tetapi bukan siklus Hamiltonian karena tidak membentuk satu siklus tunggal. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syarat derajat cukup seperti Teorema Dirac atau Teorema Ore.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pertama sebelum merancang reduksi rumit dari 3-SAT ke graf berarah pada subbab berikut. Sumber: Sipser (2012, Bab 7.5); Cormen et al. (2022, Bab 34.5.3).</p>

  </details>

  <details>
  <summary><h3>B. Gadget Pemilih Nilai Variabel (Diamond Gadget)</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Gadget Pemilih Nilai Variabel (Diamond Gadget).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang subgraf dua arah berbentuk tangga berlian (diamond/ladder gadget) untuk memodelkan penetapan nilai Boolean 0 atau 1 pada setiap variabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur baris simpul mendatar dengan 3k + 3 simpul per variabel x_i (untuk k klausa).</li>
    <li>Dua arah penjelajahan wajib: kiri ke kanan berarti x_i = 1 (Benar), kanan ke kiri berarti x_i = 0 (Salah).</li>
    <li>Mengapa simpul di dalam gadget variabel hanya dapat dikunjungi dengan melintasi baris dari satu ujung ke ujung lain.</li>
    <li>Penyambungan berurutan antar gadget variabel i dan i + 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gadget berlian untuk variabel x_i adalah deretan simpul horizontal berpasangan dua arah yang memaksa setiap siklus Hamiltonian melewati seluruh baris tersebut secara utuh dari kiri ke kanan (x_i = 1) atau dari kanan ke kiri (x_i = 0) (Sipser, 2012, Teorema 7.46; Kleinberg & Tardos, 2005, Bab 8.5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk formula dengan m variabel dan k klausa, setiap gadget variabel i memuat 3k + 3 simpul (atau 2k + 2 tergantung konvensi penyisipan pemisah). Jumlah total simpul variabel adalah m * (3k + 3) = O(m * k), dengan pintu masuk atas dan pintu keluar bawah yang merangkai semua m gadget secara berurutan (Sipser, 2012, Bab 7.5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ada m = 3 variabel dan k = 2 klausa, setiap variabel memiliki baris 9 simpul berarah dua arah. Siklus yang masuk dari ujung kiri atas wajib berjalan ke ujung kanan lalu turun ke gadget variabel kedua, yang menyandikan x1 = 1. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi gadget berarah tanpa sisi dua arah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan tulang punggung lintasan variabel sebelum ditempeli simpul klausa pada subbab berikutnya. Sumber: Sipser (2012, Bab 7.5); Kleinberg & Tardos (2005, Bab 8.5).</p>

  </details>

  <details>
  <summary><h3>C. Gadget Klausa dan Penguncian Lintasan Wajib</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Gadget Klausa dan Penguncian Lintasan Wajib.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan simpul klausa dan jalur belokan (bypass) untuk memaksa minimal satu literal pada tiap klausa bernilai benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan satu simpul c_j untuk setiap klausa ke-j di formula 3-SAT.</li>
    <li>Pemasangan sepasang sisi berarah dari dua simpul bertetangga pada baris x_i ke c_j lalu kembali: kiri ke kanan jika x_i muncul positif, kanan ke kiri jika NOT x_i.</li>
    <li>Pembuktian bahwa tanpa membelok ke c_j, lintasan tetap sah pada gadget variabel; tetapi c_j wajib dikunjungi tepat sekali oleh minimal satu literal bernilai benar.</li>
    <li>Analisis mengapa arah lintasan yang berlawanan tidak mungkin mengunjungi c_j tanpa memutus kelangsungan baris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gadget klausa berupa satu simpul c_j per klausa C_j yang disisipkan sebagai jalan memutar pada pasangan simpul berdekatan di baris gadget variabel sesuai arah kebenaran literalnya, dilengkapi dua simpul gerbang global (simpul awal s dan simpul akhir t dengan sisi balik t → s) (Sipser, 2012, Bab 7.5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan pasangan simpul pada baris x_i adalah (u, v) dengan selang satu simpul pemisah antarklausa. Jika literal positif x_i ada di C_j, pasang sisi berarah u → c_j dan c_j → v; jika literal negatif NOT x_i ada di C_j, pasang v → c_j dan c_j → u. Ditambah 2 simpul gerbang s (masuk ke gadget x_1) dan t (keluar dari gadget x_m dengan sisi t → s), total simpul graf adalah m*(3k + 3) + k + 2 = O(m * k) (Sipser, 2012, Bab 7.5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika C_1 = (x1 OR NOT x2 OR x3) terpuaskan oleh x2 = 0, maka saat siklus berjalan dari kanan ke kiri di baris x2, siklus membelok v → c_1 → u tepat sekali untuk mengunjungi c_1 lalu melanjutkan langkah ke kiri sampai ujung baris x2. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyederhanaan gadget bila satu variabel muncul dua kali dalam klausa yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan bukti NP-Completeness untuk Directed Hamiltonian Cycle sebelum dikonversi ke graf tak berarah. Sumber: Sipser (2012, Bab 7.5); Kleinberg & Tardos (2005, Bab 8.5).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyisipkan simpul pemisah di antara dua titik belok klausa pada baris variabel yang sama, yang berisiko memicu lompatan ilegal antarklausa.</p>

  </details>

  <details>
  <summary><h3>D. Reduksi Directed ke Undirected Hamiltonian Cycle</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Reduksi Directed ke Undirected Hamiltonian Cycle.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah graf berarah menjadi graf tak berarah menggunakan penggantian setiap simpul menjadi tiga simpul berantai (triplet).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian setiap simpul berarah v menjadi tiga simpul tak berarah: v_in, v_mid, dan v_out.</li>
    <li>Pemasangan sisi internal wajib (v_in, v_mid) dan (v_mid, v_out).</li>
    <li>Pemindahan setiap sisi masuk (u → v) menjadi (u_out, v_in) dan sisi keluar (v → w) menjadi (v_out, w_in).</li>
    <li>Pembuktian mengapa derajat 2 pada simpul v_mid memaksa urutan kunjungan v_in - v_mid - v_out atau kebalikannya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan Undirected HAM-CYCLE bersifat NP-Complete melalui reduksi DIR-HAM-CYCLE ≤_P HAM-CYCLE, setiap simpul v pada graf berarah G dipecah menjadi triplet {v_in, v_mid, v_out} pada graf tak berarah G' (Cormen et al., 2022, Teorema 34.13).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Graf G' memiliki |V'| = 3 * |V| simpul dan |E'| = 2 * |V| + |E| sisi. Karena setiap v_mid hanya bertetangga dengan v_in dan v_out, setiap siklus Hamiltonian di G' wajib melintasi triplet dalam urutan (v_in, v_mid, v_out) seragam untuk seluruh simpul atau terbalik seragam (v_out, v_mid, v_in), yang setara dengan orientasi graf berarah G (Cormen et al., 2022, Bab 34.5.3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah graf berarah beranggotakan 4 simpul dan 6 sisi berarah diubah menjadi graf tak berarah beranggotakan 12 simpul dan 8 + 6 = 14 sisi dalam waktu linear. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reduksi tambahan dari HAM-CYCLE ke HAM-PATH tanpa simpul awal-akhir tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan Undirected HAM-CYCLE sebagai bahan baku langsung untuk mereduksi ke Traveling Salesperson Problem pada Bab 14. Sumber: Cormen et al. (2022, Bab 34.5.3).</p>

  </details>

  <details>
  <summary><h3>E. Kontras Sirkuit Euler (di P) vs Siklus Hamiltonian (NPC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Kontras Sirkuit Euler (di P) vs Siklus Hamiltonian (NPC).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan mendasar mengapa mengunjungi semua sisi tepat satu kali jauh lebih mudah daripada mengunjungi semua simpul tepat satu kali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat lokal Sirkuit Euler: setiap simpul berderajat genap dan graf terhubung.</li>
    <li>Algoritma Hierholzer yang menemukan Sirkuit Euler dalam waktu O(|E|).</li>
    <li>Mengapa mengunjungi semua simpul tidak memiliki karakterisasi lokal berdasar derajat simpul.</li>
    <li>Contoh graf sederhana yang memiliki Sirkuit Euler tetapi tidak memiliki Siklus Hamiltonian (dan sebaliknya).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sirkuit Euler (melintasi setiap sisi tepat sekali) diputuskan dan dikonstruksi dalam waktu linear O(|V| + |E|) anggota P melalui Teorema Euler (1736), sedangkan Siklus Hamiltonian (melintasi setiap simpul tepat sekali) bersifat NP-Complete (Garey & Johnson, 1979, Bab 1.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada Sirkuit Euler, dua sub-siklus yang berpotongan di satu simpul selalu dapat digabung (spliced) menjadi satu siklus tunggal dalam O(1). Pada Siklus Hamiltonian, menggabung dua sub-siklus gagal karena simpul persimpangan akan dikunjungi dua kali, melanggar syarat kesederhanaan (Garey & Johnson, 1979, Bab 1.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf lengkap K_4 (4 simpul, semua berderajat 3 ganjil) memiliki Siklus Hamiltonian (1-2-3-4-1) tetapi tidak memiliki Sirkuit Euler. Sebaliknya, dua segitiga yang bertemu di satu simpul pusat (graf kupu-kupu 5 simpul) memiliki Sirkuit Euler tetapi mustahil memiliki Siklus Hamiltonian. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah Chinese Postman (yang juga berada di P).</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa sedikit perbedaan antara syarat sisi dan syarat simpul membawa kita dari P ke NP-Complete di TSP Bab 14. Sumber: Garey & Johnson (1979, Bab 1.2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Traveling Salesperson Problem (TSP) Versi Keputusan dan Optimasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan NP-Completeness versi keputusan Traveling Salesperson Problem melalui reduksi dari Hamiltonian Cycle serta membedakan versi optimasinya yang berstatus NP-Hard.</p>

  <details>
  <summary><h3>A. Formulasi Keputusan TSP-DEC dengan Batas Biaya B</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Formulasi Keputusan TSP-DEC dengan Batas Biaya B.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan bahasa keputusan TSP-DEC pada graf lengkap berbobot dan membuktikan keanggotaannya di kelas NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan TSP-DEC: graf lengkap tak berarah K_n, matriks jarak bulat non-negatif d(u, v), dan batas biaya B.</li>
    <li>Pertanyaan keputusan: apakah terdapat tur (siklus Hamiltonian) dengan total bobot ≤ B.</li>
    <li>Alasan matriks jarak dibatasi bilangan bulat atau rasional non-negatif berpanjang bit terbatas.</li>
    <li>Verifikator polinomial O(n * log B) untuk menjumlahkan bobot tur sertifikat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah keputusan Traveling Salesperson (TSP-DEC) didefinisikan sebagai {&lt;G, c, B&gt; | G graf lengkap berbobot non-negatif c, dan terdapat siklus Hamiltonian pada G dengan total bobot paling banyak B} (Cormen et al., 2022, Bab 34.5.4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan sertifikat permutasi (v_1, v_2, ..., v_n), verifikator memeriksa keunikan n simpul lalu menghitung S = c(v_n, v_1) + sum_{i=1}^{n-1} c(v_i, v_{i+1}) dan menguji S ≤ B dalam O(n) operasi aritmetika berpanjang O(log B) bit, membuktikan TSP-DEC in NP (Cormen et al., 2022, Bab 34.5.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf 4 kota dengan matriks jarak simetris dan batas B = 25, tur (A, B, D, C, A) berbiaya 5 + 8 + 6 + 4 = 23 ≤ 25 merupakan sertifikat valid yang langsung diterima. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian Asymmetric TSP (ATSP) pada graf berarah secara khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan tahap kedua pembuktian NP-Completeness TSP-DEC lewat reduksi langsung dari HAM-CYCLE. Sumber: Cormen et al. (2022, Bab 34.5.4).</p>

  </details>

  <details>
  <summary><h3>B. Reduksi Hamiltonian Cycle ke TSP Bobot {1, 2}</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Reduksi Hamiltonian Cycle ke TSP Bobot {1, 2}.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi reduksi HAM-CYCLE ≤_P TSP-DEC dengan membentuk graf lengkap berbobot 1 untuk sisi asli dan bobot 2 untuk sisi buatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan graf G = (V, E) menjadi graf lengkap G' = (V, E') atas himpunan simpul yang sama.</li>
    <li>Aturan fungsi biaya: c(u, v) = 1 jika (u, v) in E, dan c(u, v) = 2 jika (u, v) not in E.</li>
    <li>Penetapan batas anggaran biaya tepat sebesar B = |V|.</li>
    <li>Pembuktian bahwa tur berbiaya ≤ |V| hanya mungkin terjadi jika seluruh |V| sisi berbiaya 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi HAM-CYCLE ≤_P TSP-DEC melengkapi graf G menjadi graf lengkap K_{|V|} dengan bobot biner {1, 2} dan menetapkan batas biaya B = |V|, sehingga siklus Hamiltonian di G bersesuaian tepat dengan tur berbiaya |V| di K_{|V|} (Cormen et al., 2022, Teorema 34.14).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap tur melalui n = |V| simpul menggunakan tepat n sisi dengan bobot masing-masing minimal 1. Oleh karena itu, total bobot tur S ≥ n. Kesamaan S ≤ n tercapai jika dan hanya jika setiap sisi pada tur memiliki bobot 1, yaitu seluruh sisi tur berada di E (Kleinberg & Tardos, 2005, Bab 8.5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika graf G memiliki 6 simpul, semua sisi yang ada diberi jarak 1 dan sisi yang tidak ada diberi jarak 2, dengan batas B = 6. Tur yang memakai satu saja sisi non-E akan berbiaya minimal 5*1 + 1*2 = 7 > 6, sehingga otomatis ditolak. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi bobot {0, 1} (keduanya sah, namun bobot {1, 2} langsung memenuhi ketidaksamaan segitiga).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara langsung keistimewaan bobot {1, 2} yang sekaligus membuktikan Metric TSP tetap NP-Complete pada subbab berikutnya. Sumber: Cormen et al. (2022, Bab 34.5.4); Kleinberg & Tardos (2005, Bab 8.5).</p>

  </details>

  <details>
  <summary><h3>C. Metric TSP dan Ketidaksamaan Segitiga</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Metric TSP dan Ketidaksamaan Segitiga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pembatasan jarak TSP agar memenuhi ketidaksamaan segitiga (Metric TSP) tidak menghilangkan sifat NP-Completeness-nya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi syarat metrik (ketidaksamaan segitiga): c(u, w) ≤ c(u, v) + c(v, w) untuk semua u, v, w.</li>
    <li>Verifikasi mengapa bobot {1, 2} dari reduksi HAM-CYCLE sudah otomatis memenuhi ketidaksamaan segitiga (2 ≤ 1 + 1).</li>
    <li>Perbedaan drastis pada aproksimabilitas: TSP umum tidak dapat diaproksimasi dengan rasio konstan (kecuali P = NP), sedangkan Metric TSP memiliki rasio aproksimasi 1,5 (Christofides).</li>
    <li>Varian Euclidean TSP di bidang 2D yang juga tetap NP-Hard (meski memiliki skema aproksimasi PTAS).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metric TSP adalah kasus khusus TSP di mana fungsi jarak memenuhi ketidaksamaan segitiga. Karena reduksi bobot {1, 2} selalu memenuhi 2 ≤ 1 + 1, versi keputusan Metric TSP tetap bersifat NP-Complete (Cormen et al., 2022, Bab 34.5.4 & 35.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiga simpul berbeda u, v, w pada graf bobot {1, 2}, nilai c(u, w) paling besar 2, sedangkan c(u, v) + c(v, w) paling kecil 1 + 1 = 2; sehingga c(u, w) ≤ c(u, v) + c(v, w) selalu terpenuhi tanpa syarat tambahan (Cormen et al., 2022, Bab 34.5.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf 5 simpul dengan jarak antar kota memenuhi {1, 2}, tur terpendek jika ada siklus Hamiltonian adalah 5, atau 6 jika satu lompatan jarak-2 diperlukan; sifat metrik menjamin tidak ada jalan pintas yang menghemat jarak di bawah batas tersebut. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Arora atau Mitchell untuk PTAS pada Euclidean TSP secara detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori untuk algoritma aproksimasi MST dan Christofides bagi Metric TSP di Bab 17. Sumber: Cormen et al. (2022, Bab 34.5.4 & 35.2).</p>

  </details>

  <details>
  <summary><h3>D. Status Versi Keputusan (NPC) vs Versi Optimasi (NP-Hard)</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Status Versi Keputusan (NPC) vs Versi Optimasi (NP-Hard).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan mengapa masalah optimasi TSP-OPT digolongkan sebagai NP-Hard dan bukan NP-Complete secara teknis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat formal NP-Complete hanya berlaku bagi bahasa keputusan (keluaran ya/tidak).</li>
    <li>Mengapa TSP-OPT tidak memiliki verifikator polinomial untuk memastikan suatu tur benar-benar yang paling minimum di antara (n-1)!/2 tur.</li>
    <li>Bukti TSP-OPT bersifat NP-Hard: TSP-DEC ≤_P TSP-OPT (atau via reduksi Cook).</li>
    <li>Kaitan dengan kelas co-NP: membuktikan tidak ada tur lebih pendek dari B adalah masalah di co-NP.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Versi optimasi Traveling Salesperson (TSP-OPT), yang meminta tur dengan biaya total terkecil, bukan masalah keputusan sehingga tidak berada di kelas NP (kecuali jika NP = co-NP); statusnya adalah NP-Hard (Garey & Johnson, 1979, Bab 5.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika tersedia algoritma polinomial A_opt untuk TSP-OPT, kita dapat memutuskan TSP-DEC(&lt;G, c, B&gt;) dengan memanggil A_opt(G, c) untuk mendapat tur terbaik T* lalu menguji apakah biaya(T*) ≤ B. Jadi TSP-DEC ≤_T^P TSP-OPT, menjadikan TSP-OPT NP-Hard (Garey & Johnson, 1979, Bab 5.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seseorang memberi tur berbiaya 42 dan mengklaimnya sebagai tur terpendek di graf 30 kota, verifikator dapat mengonfirmasi biayanya memang 42 dalam beberapa puluh langkah, namun tidak dapat memverifikasi dalam waktu polinomial bahwa mustahil ada tur berbiaya 41. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelas fungsi FNP dan FP secara formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali perbedaan NP-Hard dan NP-Complete dari Bab 6 melalui contoh optimasi paling nyata. Sumber: Garey & Johnson (1979, Bab 5.1).</p>

  </details>

  <details>
  <summary><h3>E. Pencarian Biner Nilai Optimal dan Pemulihan Tur</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pencarian Biner Nilai Optimal dan Pemulihan Tur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan pemecah keputusan TSP-DEC untuk menemukan biaya tur terpendek dan merekonstruksi urutan kotanya dalam waktu polinomial relatif terhadap pemecah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan batas atas biaya total tur C_max = sum_{(u,v)} c(u, v) dengan panjang bit O(log C_max).</li>
    <li>Pencarian biner pada rentang [0, C_max] dalam O(log C_max) panggilan ke oracle TSP-DEC untuk menemukan biaya optimal B*.</li>
    <li>Rekonstruksi himpunan sisi tur optimal dengan menguji penghapusan satu per satu sisi (menaikkan bobot ke B* + 1).</li>
    <li>Sifat self-reducibility pada masalah NP-Complete.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Melalui reduksi Cook (self-reducibility), jika TSP-DEC dapat diputuskan dalam waktu polinomial T(n), maka baik biaya minimum B* maupun tur optimalnya dapat ditemukan dalam waktu polinomial terhadap n dan log C_max (Arora & Barak, 2009, Bab 2.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pencarian biner menemukan B* dalam ceil(log2(C_max + 1)) panggilan oracle. Selanjutnya untuk setiap sisi e dari n*(n-1)/2 sisi graf, naikkan sementara bobot e menjadi B* + 1 dan panggil TSP-DEC(&lt;G, c', B*&gt;). Jika jawabannya tidak, sisi e wajib dipertahankan sebagai bagian tur optimal (Arora & Barak, 2009, Bab 2.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf 5 kota (10 sisi) dengan jumlah semua bobot 100, pencarian biner memakan 7 panggilan untuk mengunci B* = 22, lalu paling banyak 10 panggilan lagi untuk mengeliminasi 5 sisi yang tidak diperlukan sehingga tersisa 5 sisi pembentuk tur optimal. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemrograman dinamis Held-Karp berwaktu O(n^2 * 2^n) untuk menyelesaikan TSP eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rumpun masalah graf jalur dan mengantarkan pembaca ke masalah aritmetika bilangan bulat (Subset Sum) di Bab 15. Sumber: Arora & Barak (2009, Bab 2.2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Subset Sum, Knapsack, dan NP-Completeness Lemah vs Kuat</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan NP-Completeness masalah Subset Sum dari 3-SAT menggunakan penyandian digit desimal bebas bawaan serta membedakan NP-Completeness lemah dan kuat.</p>

  <details>
  <summary><h3>A. Definisi SUBSET-SUM dan Pengkodean Bilangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Definisi SUBSET-SUM dan Pengkodean Bilangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan masalah keputusan SUBSET-SUM dan 0/1-KNAPSACK serta membuktikan keanggotaannya di kelas NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan SUBSET-SUM: himpunan (atau multihimpunan) bilangan bulat positif S = {a_1, ..., a_n} dan target T.</li>
    <li>Pertanyaan keputusan: apakah ada himpunan bagian S' ≤ S dengan sum_{a in S'} a = T.</li>
    <li>Pengukuran panjang masukan dalam bit: sum log2(a_i) + log2(T).</li>
    <li>Verifikator polinomial yang menjumlahkan elemen sertifikat S' dan membandingkan dengan T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah SUBSET-SUM = {&lt;S, T&gt; | S adalah multihimpunan bilangan bulat positif yang memuat subhimpunan S' dengan jumlah tepat T}, di mana seluruh angka dikodekan dalam basis biner (Cormen et al., 2022, Bab 34.5.5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika masukan terdiri dari n bilangan yang masing-masing maksimal bernilai M, panjang masukan adalah B = O(n * log M). Sertifikat S' berpanjang ≤ n bit (vektor pilihan biner) diverifikasi dalam O(n * log M) waktu bit, membuktikan SUBSET-SUM in NP (Cormen et al., 2022, Bab 34.5.5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk S = {3, 7, 12, 19, 25} dan target T = 34, subhimpunan S' = {3, 12, 19} berjumlah 3 + 12 + 19 = 34. Dalam 0/1-Knapsack keputusan, tiap elemen juga membawa nilai v_i dengan syarat berat ≤ W dan nilai ≥ V. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Fractional Knapsack (yang berada di kelas P lewat algoritma serakah).</p>

  <h4>Keterkaitan</h4>
  <p>Menetapkan format bilangan besar yang dipakai untuk menyandikan variabel dan klausa 3-SAT pada subbab berikutnya. Sumber: Cormen et al. (2022, Bab 34.5.5).</p>

  </details>

  <details>
  <summary><h3>B. Reduksi 3-SAT ke Subset Sum dengan Tabel Digit Bebas Bawaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Reduksi 3-SAT ke Subset Sum dengan Tabel Digit Bebas Bawaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi bilangan bulat berdigit m + k dalam basis 10 untuk mereduksi 3-SAT ke SUBSET-SUM tanpa memicu bawaan (carry) antar kolom.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur tabel angka dengan m kolom variabel di kiri dan k kolom klausa di kanan.</li>
    <li>Pembuatan dua angka v_i dan v'_i untuk tiap variabel x_i (menyandikan x_i = 1 dan x_i = 0) dengan digit 1 pada kolom i.</li>
    <li>Pembuatan dua angka penyangga (slack) s_j dan s'_j bernilai 1 dan 2 pada tiap kolom klausa C_j.</li>
    <li>Penetapan angka target T: digit 1 pada semua m kolom variabel dan digit 4 (atau 3) pada semua k kolom klausa.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi Sipser dan CLRS mereduksi 3-SAT (dengan m variabel dan k klausa) ke SUBSET-SUM dalam basis 10 dengan menyusun 2m + 2k bilangan bulat masing-masing sepanjang m + k digit desimal sedemikian rupa sehingga penjumlahan per kolom tidak pernah mencapai 10 (carry-free) (Cormen et al., 2022, Teorema 34.15; Sipser, 2012, Teorema 7.56).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kolom variabel i, hanya v_i dan v'_i yang memiliki digit 1 (total maksimal 2 < 10), memaksa tepat satu dari keduanya terpilih untuk mencapai digit 1 di target T. Pada kolom klausa j, maksimal 3 angka literal menyumbang digit 1 dan maksimal 2 angka slack menyumbang digit 1 + 2 = 3 (total maksimal 6 < 10). Target digit 4 di kolom klausa j memaksa minimal satu literal klausa j terpilih agar jumlahnya bisa mencapai 4 dengan bantuan slack {0, 1, 2, 3} (Cormen et al., 2022, Bab 34.5.5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan m = 2 variabel, k = 1 klausa C1 = (x1 OR NOT x2 OR x1). Kolom angka memiliki 3 digit. Target T = 114. Angka v1 = 101, v'1 = 100, v2 = 010, v'2 = 011, slack s1 = 001, s'1 = 002. Memilih v1 (x1=1), v2 (x2=1), dan s1 + s'1 menghasilkan 101 + 010 + 001 + 002 = 114. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas reduksi berbasis basis 2 atau basis 4 yang lebih ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan secara langsung mengapa bilangan dalam reduksi ini harus berukuran eksponensial 10^{m+k} (berpanjang polinomial m+k digit), yang memengaruhi status pemrograman dinamis di subbab berikutnya. Sumber: Cormen et al. (2022, Bab 34.5.5); Sipser (2012, Bab 7.5).</p>

  </details>

  <details>
  <summary><h3>C. Pemrograman Dinamis Pseudopolynomial O(n * T)</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pemrograman Dinamis Pseudopolynomial O(n * T).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan algoritma DP O(n * T) untuk Subset Sum beserta alasan mengapa algoritma tersebut tetap tergolong eksponensial terhadap ukuran bit masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekurensi DP boolean: DP[i][s] = DP[i-1][s] OR DP[i-1][s - a_i].</li>
    <li>Kompleksitas waktu O(n * T) yang cepat jika T kecil (misalnya T ≤ 10.000).</li>
    <li>Hubungan T terhadap panjang bit b = log2(T): T = 2^b, sehingga O(n * T) = O(n * 2^b).</li>
    <li>Mengapa angka hasil reduksi 3-SAT memiliki T sekitar 10^{m+k} sehingga mematahkan efisiensi DP.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma dikatakan berwaktu pseudopolynomial apabila kompleksitas waktunya dibatasi polinomial terhadap nilai numerik masukan, tetapi eksponensial terhadap panjang pengkodean biner masukan (Garey & Johnson, 1979, Bab 4.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel DP berukuran (n + 1) x (T + 1) berjalan dalam O(n * T) operasi. Jika T dikodekan dalam b = ceil(log2(T + 1)) bit, maka T ≥ 2^{b-1}, sehingga waktu eksekusi sebenarnya adalah Omega(n * 2^b). Pada instans hasil reduksi 3-SAT, m + k = 50 menghasilkan T sekitar 10^{50} yang mustahil ditampung memori (Kleinberg & Tardos, 2005, Bab 8.8).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika n = 20 dan T = 1.000, tabel DP hanya 20.000 sel (selesai < 1 ms). Namun jika tiap bilangan berukuran 64 bit (T sekitar 10^{19}), tabel DP membutuhkan 2 * 10^{20} sel meskipun ukuran file masukan hanya sekitar 160 byte. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik meet-in-the-middle O(2^{n/2}) untuk Subset Sum.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi pemisahan Weakly NP-Complete dan Strongly NP-Complete pada subbab berikutnya. Sumber: Garey & Johnson (1979, Bab 4.2); Kleinberg & Tardos (2005, Bab 8.8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut Subset Sum berada di P karena melihat kompleksitas O(n * T) tampak seperti perkalian dua variabel tanpa menyadari T bernilai eksponensial terhadap panjang bitnya.</p>

  </details>

  <details>
  <summary><h3>D. Weakly NP-Complete vs Strongly NP-Complete</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Weakly NP-Complete vs Strongly NP-Complete.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan masalah Weakly NP-Complete (Knapsack, Partition) dari Strongly NP-Complete (3-Partition, TSP, CLIQUE).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Weakly NP-Complete: NP-Complete pada pengkodean biner, tetapi memiliki algoritma pseudopolynomial.</li>
    <li>Definisi Strongly NP-Complete: tetap NP-Complete bahkan jika seluruh nilai numerik dibatasi polinomial terhadap panjang masukan (atau dikodekan secara unari).</li>
    <li>Mengapa masalah graf seperti CLIQUE, Vertex Cover, dan TSP bobot {1, 2} bersifat Strongly NP-Complete.</li>
    <li>Contoh masalah aritmetika Strongly NP-Complete: 3-PARTITION.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu masalah disebut Strongly NP-Complete apabila masalah tersebut tetap bersifat NP-Complete walaupun dibatasi pada instans yang seluruh parameter angkanya bernilai paling banyak p(n) untuk suatu polinomial p; masalah semacam ini tidak mungkin memiliki algoritma pseudopolynomial kecuali P = NP (Garey & Johnson, 1979, Bab 4.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk 3-PARTITION (mempartisi 3m bilangan bulat ke dalam m kelompok berjumlah sama B di mana B/4 < a_i < B/2), pembuktian reduksi dari 3-Dimensional Matching menggunakan angka yang hanya berorde polinomial terhadap m, sehingga 3-PARTITION tetap NP-Complete meski seluruh angkanya kecil (Garey & Johnson, 1979, Bab 4.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>PARTITION (membagi himpunan menjadi 2 bagian berjumlah sama) bersifat Weakly NP-Complete karena dapat diselesaikan DP dalam O(n * sum), sedangkan 3-PARTITION bersifat Strongly NP-Complete karena tidak ada algoritma DP polinomial terhadap m dan B sekalipun B dibatasi m^4. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian reduksi lengkap 3-DM ke 3-PARTITION.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan masalah mana yang masih bisa mendapatkan skema aproksimasi FPTAS di Bab 17 (hanya masalah Weakly NP-Complete). Sumber: Garey & Johnson (1979, Bab 4.2).</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Pengkodean Unari vs Biner pada Kompleksitas</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pengaruh Pengkodean Unari vs Biner pada Kompleksitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis perubahan kelas kompleksitas suatu masalah aritmetika apabila masukan angka diubah dari basis biner ke representasi unari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengkodean unari angka T sebagai untai '1'^T sepanjang T karakter.</li>
    <li>Mengapa SUBSET-SUM versi unari berpindah dari NP-Complete ke dalam kelas P.</li>
    <li>Mengapa 3-PARTITION versi unari dan CLIQUE tetap NP-Complete meskipun angka ditulis secara unari.</li>
    <li>Aturan konsistensi: pengkodean baku teori kompleksitas selalu menggunakan basis ≥ 2 (biner/desimal).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengkodean unari memperpanjang ukuran masukan angka T dari log2(T) bit menjadi T simbol, sehingga setiap algoritma berwaktu polinomial dalam T otomatis menjadi polinomial terhadap panjang masukan unari (Garey & Johnson, 1979, Bab 4.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika instans &lt;S, T&gt; dikodekan secara unari, panjang masukan menjadi N_unari ≥ T + sum_{a in S} a. Algoritma DP O(n * T) kini dibatasi oleh O(N_unari^2), yang berada di kelas P! Sebaliknya, pada masalah Strongly NP-Complete, nilai numerik awal sudah polinomial sehingga konversi unari hanya memperbesar ukuran masukan secara polinomial dan mempertahankan NP-Completeness (Arora & Barak, 2009, Bab 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bilangan T = 1.000 dalam biner berpanjang 10 bit, sedangkan dalam unari berpanjang 1.000 karakter. Pengkodean unari secara prinsip menggelembungkan ukuran masukan secara eksponensial untuk menyembunyikan biaya algoritma DP. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelas kompleksitas log-space pada masukan unari.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan reduksi aritmetika dan melengkapi katalog masalah utama sebelum meninjau peta Karp 21 dan Teorema Ladner di Bab 16. Sumber: Garey & Johnson (1979, Bab 4.2); Arora & Barak (2009, Bab 2.1-2.2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pohon Reduksi Karp 21 Masalah dan Teorema Ladner</h2></summary>

<p><strong>Catatan:</strong> Bab ini mensintesis peta 21 masalah NP-Complete klasik Richard Karp (1972), teknik pewarnaan graf 3-Coloring, serta Teorema Ladner mengenai keberadaan masalah NP-Intermediate.</p>

  <details>
  <summary><h3>A. Peta 21 Masalah NP-Complete Klasik Karp (1972)</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Peta 21 Masalah NP-Complete Klasik Karp (1972).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan struktur pohon reduksi pada makalah bersejarah Richard Karp tahun 1972 yang meluncurkan teori NP-Completeness ke berbagai disiplin ilmu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar pohon: SAT → 0-1 Integer Programming, Clique, dan 3-SAT.</li>
    <li>Cabang graf dari Clique/Node Cover: Set Packing, Vertex Cover, Feedback Vertex Set, Directed/Undirected Hamiltonian Cycle, dan Graph Coloring.</li>
    <li>Cabang himpunan dari 3-SAT: Chromatic Number, Exact Cover, Hitting Set, dan Steiner Tree.</li>
    <li>Cabang aritmetika dari Exact Cover: Knapsack (Subset Sum), Job Sequencing, Partition, dan Max-Cut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam makalah 'Reducibility Among Combinatorial Problems' (1972), Richard Karp membuktikan 21 masalah fundamental dari logika, teori graf, penjadwalan, himpunan, dan pemrograman bilangan bulat berada di satu kelas ekuivalensi NP-Complete melalui pohon reduksi dari SAT (Karp, 1972, hal. 85-103).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karp menyusun rantai transitif terarah mulai dari SAT ≤_P CLIQUE ≤_P VERTEX-COVER ≤_P SET-COVER, serta 3-SAT ≤_P 3-COLORING dan Exact Cover ≤_P KNAPSACK ≤_P PARTITION, menunjukkan bahwa ribuan variasi masalah optimasi memiliki akar kesulitan tunggal (Karp, 1972, hal. 94).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Masalah 0-1 Integer Programming mudah direduksi dari SAT: tiap klausa (x1 OR NOT x2 OR x3) cukup ditulis sebagai pertidaksamaan linear x1 + (1 - x2) + x3 ≥ 1 dengan x_i in {0, 1}. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ratusan masalah tambahan pada lampiran buku Garey & Johnson secara satu per satu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyusun kerangka besar tempat seluruh masalah dari Bab 7 hingga Bab 15 saling terhubung. Sumber: Karp (1972, hal. 85-103); Garey & Johnson (1979, Bab 3.1-3.2).</p>

  </details>

  <details>
  <summary><h3>B. Teknik Reduksi Pembatasan (Restriction) dan Penggantian Lokal</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Teknik Reduksi Pembatasan (Restriction) dan Penggantian Lokal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai dua teknik desain reduksi cepat dari taksonomi Garey & Johnson: pembatasan kasus dan penggantian komponen lokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik Restriction: menunjukkan kasus khusus masalah target identik dengan masalah sumber NP-Complete.</li>
    <li>Teknik Local Replacement: mengganti setiap klausa atau sisi secara independen dengan gadget seragam berukuran tetap.</li>
    <li>Teknik Component Design: merancang komponen global terpadu (seperti pada Hamiltonian Cycle).</li>
    <li>Contoh penerapan Local Replacement pada reduksi NAE-3SAT ke Max-Cut.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garey & Johnson (1979, Bab 3.2) mengklasifikasikan pembuktian reduksi NP-Completeness ke dalam tiga taktik utama: pembatasan (restriction), penggantian lokal (local replacement), dan perancangan komponen (component design).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada teknik Restriction, misalnya 0-1 Integer Programming ke General Integer Programming atau Hitting Set ke Set Cover, fungsi transformasi cukup menyalin instans asal apa adanya atau menyetel batas tambahan konstan dalam waktu O(n) (Garey & Johnson, 1979, Bab 3.2.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Masalah Minimum Spanning Tree dengan Batas Derajat ≤ 2 (Degree-Constrained Spanning Tree dengan k = 2) terbukti NP-Complete lewat teknik Restriction: merentang semua simpul dengan derajat tiap simpul maksimal 2 pada graf tak berbobot tidak lain adalah Hamiltonian Path. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian berbasis reduksi parsimonious untuk pencacahan solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan pola desain sistematis saat pembaca menghadapi masalah kombinatorial baru di luar daftar standar. Sumber: Garey & Johnson (1979, Bab 3.2).</p>

  </details>

  <details>
  <summary><h3>C. Masalah Pewarnaan Graf (3-Coloring) Lewat Gadget Segitiga</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Masalah Pewarnaan Graf (3-Coloring) Lewat Gadget Segitiga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan NP-Completeness masalah 3-COLORING melalui reduksi dari 3-SAT dengan memanfaatkan tiga warna acuan {True, False, Base}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi palet global: satu segitiga pusat beranggotakan simpul T (True), F (False), dan B (Base).</li>
    <li>Gadget variabel: setiap variabel x_i memiliki pasangan simpul x_i dan NOT x_i terhubung satu sama lain dan keduanya terhubung ke B.</li>
    <li>Gadget klausa OR: subgraf 6 simpul berstruktur segitiga yang hanya dapat diwarnai 3 warna jika minimal satu masukan berwarna T.</li>
    <li>Perbandingan 2-COLORING (uji graf bipartit di kelas P) versus 3-COLORING (NP-Complete).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah 3-COLORING menanyakan apakah simpul-simpul graf G dapat diwarnai dengan paling banyak 3 warna sehingga tidak ada dua simpul bertetangga berwarna sama; masalah ini dibuktikan NP-Complete lewat reduksi dari 3-SAT memakai palet segitiga acuan {T, F, B} (Kleinberg & Tardos, 2005, Bab 8.7).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena x_i dan NOT x_i terhubung satu sama lain dan keduanya bertetangga dengan B, maka keduanya wajib mengambil warna berbeda dari {T, F}. Gadget klausa OR dirancang sehingga jika ketiga literal masukannya berwarna F, simpul keluaran klausa dipaksa berwarna F, namun keluaran tersebut dihubungkan ke B dan F sehingga memicu kontradiksi warna (Kleinberg & Tardos, 2005, Bab 8.7).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf segitiga pusat {T, F, B}, tetapkan warna T=Merah, F=Biru, B=Hijau. Jika variabel x1=Merah dan NOT x1=Biru, lalu sebuah gadget klausa memiliki masukan seluruhnya Biru (F), simpul keluaran dipaksa berwarna Biru yang bentrok dengan sisi ke simpul F. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema 4 Warna pada graf planar.</p>

  <h4>Keterkaitan</h4>
  <p>Masalah 3-Coloring ini akan muncul kembali pada Bab 18 sebagai contoh klasik bukti Zero-Knowledge Proof. Sumber: Kleinberg & Tardos (2005, Bab 8.7).</p>

  </details>

  <details>
  <summary><h3>D. Teorema Ladner dan Keberadaan Masalah NP-Intermediate</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Teorema Ladner dan Keberadaan Masalah NP-Intermediate.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan pernyataan dan makna Teorema Ladner (1975) bahwa jika P != NP, maka terdapat masalah di NP yang tidak berada di P maupun NP-Complete.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dikotomi palsu bahwa setiap masalah di NP pasti masuk P atau NP-Complete.</li>
    <li>Pernyataan Teorema Ladner (1975): jika P != NP, kelas NPI = NP \ (P union NPC) tidak kosong.</li>
    <li>Intuisi konstruksi diagonalisasi lambat (padding) pada bukti Ladner untuk memperlambat SAT sebagian.</li>
    <li>Struktur padat (dense) tingkat kesulitan di antara P dan NP-Complete.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Ladner (1975) menyatakan bahwa apabila P != NP, maka terdapat bahasa di dalam kelas NP yang tidak dapat diputuskan dalam waktu polinomial (bukan anggota P) sekaligus tidak bersifat NP-Complete (Arora & Barak, 2009, Teorema 3.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti Ladner mendefinisikan fungsi lambat H(n) yang mengimbangi simulasi enumerasi algoritma polinomial atas SAT dengan padding nol berpanjang n^{H(n)}. Bahasa buatan SAT_H berada di NP, namun jika SAT_H in P atau SAT_H in NPC, konstruksi H(n) memicu kontradiksi terhadap asumsi P != NP (Arora & Barak, 2009, Bab 3.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika SAT_H memperlambat reduksi dengan padding nol sepanjang n^{H(n)} di mana H(n) tumbuh lambat (misal H(n) = 2 saat n = 100), instans 100-bit dipad menjadi 100^2 = 10.000 bit, memutus kekuatan reduksi polinomial dari SAT tanpa menurunkan masalah menjadi mudah. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan fungsi definisi rekursif H(n) secara teknis baris demi baris.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka pembahasan mengenai kandidat masalah alami dunia nyata yang diduga mengisi ruang NP-Intermediate pada subbab berikut. Sumber: Arora & Barak (2009, Bab 3.2).</p>

  </details>

  <details>
  <summary><h3>E. Kandidat NP-Intermediate: Graph Isomorphism dan Factoring</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Kandidat NP-Intermediate: Graph Isomorphism dan Factoring.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengulas masalah alami di NP yang belum terbukti berada di P namun juga memiliki bukti kuat tidak berada di NP-Complete.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah Graph Isomorphism (apakah G1 isomorfik dengan G2) beserta terobosan algoritma quasi-polinomial Babai (2015).</li>
    <li>Masalah Discrete Logarithm (logaritma diskrit pada grup berhingga) sebagai tulang punggung Diffie-Hellman.</li>
    <li>Posisi Integer Factorization yang keanggotaannya di NP ∩ co-NP telah dibuktikan pada Bab 4.C.</li>
    <li>Mengapa masalah dengan struktur aljabar simetris diduga mengisi ruang NP-Intermediate.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kandidat NP-Intermediate alami adalah masalah keputusan di NP yang belum memiliki algoritma polinomial namun juga sangat kecil kemungkinannya bersifat NP-Complete karena struktur aljabarnya atau keanggotaannya di NP ∩ co-NP (Garey & Johnson, 1979, Bab 7.1; Arora & Barak, 2009, Bab 2.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk Graph Isomorphism, algoritma Laszlo Babai (2015) mencapai kompleksitas waktu quasi-polinomial exp(O((log n)^c)), jauh lebih cepat dari eksponensial penuh tetapi belum polinomial. Sementara Factoring dapat diselesaikan dalam waktu polinomial pada model kuantum (algoritma Shor), namun tetap sulit pada model klasik (Arora & Barak, 2009, Bab 2.1 & 10).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk dua graf 5 simpul G1 (siklus 1-2-3-4-5-1) dan G2 (siklus 1-3-5-2-4-1), permutasi pi = (1, 3, 5, 2, 4) membuktikan keduanya isomorfik dalam 5 cek sisi, tetapi untuk graf reguler kuat berukuran besar belum ditemukan algoritma polinomial penuh. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail algoritma grup permutasi Babai ataupun sirkuit kuantum Shor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori kompleksitas menuju strategi penyelesaian praktis di Bab 17 dan penggunaan masalah di NP ∩ co-NP pada kriptografi di Bab 18. Sumber: Garey & Johnson (1979, Bab 7.1); Arora & Barak (2009, Bab 2.1).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Strategi Menghadapi Masalah NP-Complete dalam Optimasi Praktis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas bagaimana insinyur dan ilmuwan menyiasati tembok NP-Completeness dalam praktik melalui algoritma aproksimasi, FPT, pemecah SAT modern, dan ILP.</p>

  <details>
  <summary><h3>A. Algoritma Aproksimasi Rasio 2 untuk Vertex Cover</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Algoritma Aproksimasi Rasio 2 untuk Vertex Cover.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang algoritma aproksimasi serakah berwaktu polinomial untuk Minimum Vertex Cover dan membuktikan jaminan rasio aproksimasi 2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio aproksimasi rho(n) untuk masalah minimasi: biaya solusi algoritma ≤ rho(n) * OPT.</li>
    <li>Algoritma pencocokan maksimal (maximal matching) untuk Vertex Cover: pilih sembarang sisi (u, v), masukkan KEDUA simpul u dan v ke penutup, lalu hapus seluruh sisi yang menyentuh u atau v.</li>
    <li>Pembuktian batas bawah: setiap sisi dalam pencocokan wajib menyumbang minimal 1 simpul ke solusi optimal OPT.</li>
    <li>Pembuktian rasio 2: |C| = 2 * |M| ≤ 2 * OPT dalam waktu O(|V| + |E|).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma aproksimasi berfaktor-rho berjalan dalam waktu polinomial dan menjamin untuk setiap instans bahwa nilai keluaran A(I) memenuhi A(I) ≤ rho * OPT(I) pada masalah minimasi (Cormen et al., 2022, Bab 35.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan M adalah himpunan sisi yang dipilih algoritma (membentuk maximal matching). Karena tidak ada dua sisi di M yang berbagi ujung, setiap vertex cover optimal C* harus memuat sekurang-kurangnya satu ujung dari setiap sisi di M, sehingga |C*| ≥ |M|. Algoritma memilih kedua ujung setiap sisi di M sehingga |C| = 2 * |M| ≤ 2 * |C*| (Cormen et al., 2022, Teorema 35.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf bintang K_{1, 5}, sisi pertama yang dipilih (0, 1) memasukkan {0, 1} ke C dan langsung menutup semua 5 sisi. Ukuran solusi adalah 2, sedangkan OPT = |{0}| = 1, tepat memenuhi rasio 2 ≤ 2 * 1. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konjektur Unique Games untuk ketidakmungkinan rasio di bawah 2 - epsilon.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi contoh pembuka yang elegan tentang bagaimana struktur NP-Complete masih bisa ditaklukkan secara teoretis dengan jaminan kinerja ketat. Sumber: Cormen et al. (2022, Bab 35.1).</p>

  </details>

  <details>
  <summary><h3>B. Aproksimasi Metric TSP Berbasis MST dan Christofides</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Aproksimasi Metric TSP Berbasis MST dan Christofides.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi algoritma aproksimasi rasio 2 (berbasis MST) dan rasio 1,5 (algoritma Christofides) untuk Metric TSP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah MST: bobot Minimum Spanning Tree selalu ≤ biaya tur TSP optimal OPT.</li>
    <li>Algoritma 2-aproksimasi: bangun MST, gandakan sisi menjadi tur Euler, lalu lakukan jalan pintas (shortcutting) simpul berulang.</li>
    <li>Mengapa ketidaksamaan segitiga menjamin shortcutting tidak pernah memperbesar total biaya tur.</li>
    <li>Peningkatan rasio menjadi 1,5 oleh Nicos Christofides (1976) memakai pencocokan berbobot minimum pada simpul berderajat ganjil.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Metric TSP, algoritma penelusuran preorder MST menjamin rasio aproksimasi 2 dalam waktu O(|V|^2), sedangkan algoritma Christofides (1976) memperketat rasio menjadi 3/2 = 1,5 dengan memadukan MST dan Minimum-Weight Perfect Matching atas simpul berderajat ganjil (Cormen et al., 2022, Bab 35.2.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menghapus satu sisi dari tur TSP optimal menghasilkan sebuah spanning tree sehingga c(MST) ≤ OPT. Penggandaan sisi memberi tur Euler berbiaya 2 * c(MST) ≤ 2 * OPT, dan lewat ketidaksamaan segitiga, biaya hasil shortcutting ≤ 2 * OPT. Pada Christofides, biaya matching M pada simpul ganjil ≤ OPT / 2, menghasilkan total ≤ c(MST) + OPT/2 ≤ 1,5 * OPT (Cormen et al., 2022, Bab 35.2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya MST jaringan 6 kota adalah 40, kita langsung tahu tur optimal tidak mungkin lebih murah dari 40, dan tur hasil shortcutting MST pasti memiliki biaya paling banyak 80. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hasil mutakhir algoritma aproksimasi Metric TSP berasio 1,5 - 10^{-36}.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung hasil ketidaksamaan segitiga TSP dari Bab 14 dengan jaminan aproksimasi praktis. Sumber: Cormen et al. (2022, Bab 35.2).</p>

  </details>

  <details>
  <summary><h3>C. Skema Aproksimasi PTAS, FPTAS, dan Batas Inaproksimabilitas</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Skema Aproksimasi PTAS, FPTAS, dan Batas Inaproksimabilitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami skema aproksimasi (1 + epsilon) pada 0/1-Knapsack serta batas keras inaproksimabilitas pada masalah seperti Clique dan Set Cover.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi PTAS (Polynomial-Time Approximation Scheme) dengan waktu polinomial untuk tiap epsilon tetap.</li>
    <li>Definisi FPTAS (Fully PTAS) dengan waktu polinomial terhadap n sekaligus 1/epsilon.</li>
    <li>Teknik pembulatan nilai (value scaling) pada DP Knapsack untuk memperoleh FPTAS berwaktu O(n^3 / epsilon).</li>
    <li>Masalah yang tidak punya PTAS kecuali P = NP: TSP umum (rasio konstan pun mustahil) dan Clique (inaproksimabel dalam n^{1-epsilon}).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skema FPTAS adalah algoritma yang untuk setiap epsilon > 0 menghasilkan solusi dalam rentang faktor (1 + epsilon) dari optimal dalam waktu polinomial terhadap ukuran masukan n dan 1/epsilon; 0/1-Knapsack memiliki FPTAS, sedangkan TSP umum tidak memiliki aproksimasi rasio konstan apa pun kecuali P = NP (Kleinberg & Tardos, 2005, Bab 11.8; Garey & Johnson, 1979, Bab 6.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada FPTAS Knapsack, setiap nilai barang v_i diskalakan menjadi v'_i = floor(v_i / K) dengan K = (epsilon * v_max) / n. DP atas nilai terskala berjalan dalam O(n^2 * floor(n / epsilon)) = O(n^3 / epsilon) untuk tabel 2D (atau O(n^2 / epsilon) memori 1D) dan menjamin nilai total ≥ (1 - epsilon) * OPT (Kleinberg & Tardos, 2005, Bab 11.8).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 3 barang bernilai (v1=105, v2=210, v3=300) dengan epsilon = 0,3, skala K = (0,3 * 300)/3 = 30 menghasilkan nilai terskala (3, 7, 10) yang mudah ditabulasi. Untuk n = 50 dan epsilon = 0,01, tabel DP 2D berukuran sekitar 50 * (50^2 / 0,01) = 12.500.000 sel (atau 250.000 sel pada array 1D). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian Teorema PCP (Probabilistically Checkable Proofs) untuk batas bawah Max-3SAT.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan bahwa tidak semua masalah NP-Complete sama kerasnya saat diturunkan menjadi versi aproksimasi. Sumber: Kleinberg & Tardos (2005, Bab 11.8); Garey & Johnson (1979, Bab 6.2).</p>

  </details>

  <details>
  <summary><h3>D. Parameterized Complexity (FPT) dan Kernelisasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Parameterized Complexity (FPT) dan Kernelisasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengisolasi ledakan eksponensial pada parameter kecil k menggunakan algoritma Fixed-Parameter Tractable (FPT) berwaktu f(k) * n^{O(1)}.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kelas FPT: waktu eksekusi f(k) * n^c di mana eksponen c bebas dari parameter k.</li>
    <li>Perbandingan algoritma O(n^k) (bukan FPT, misal Clique naif) dengan O(2^k * n) (FPT, misal Vertex Cover).</li>
    <li>Algoritma pencabangan berbatas (bounded search tree) untuk Vertex Cover berukuran k.</li>
    <li>Teknik kernelisasi: aturan reduksi polinomial (aturan Buss) yang menyusutkan graf menjadi kernel berukuran O(k^2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masalah berparameter berada dalam kelas Fixed-Parameter Tractable (FPT) apabila dapat diselesaikan dalam waktu f(k) * n^c untuk suatu fungsi terhitung f yang hanya bergantung pada parameter k dan konstanta c yang tidak bergantung pada k (Kleinberg & Tardos, 2005, Bab 10.1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada k-Vertex Cover, ambil sembarang sisi (u, v): solusi wajib memilih u atau v, menghasilkan pohon biner pencabangan berkedalaman maksimal k (jumlah simpul pohon ≤ 2^{k+1}) dengan waktu total O(2^k * (|V| + |E|)). Melalui kernelisasi Buss, simpul berderajat > k wajib dipilih sehingga graf sisa memiliki maksimal k^2 sisi (Kleinberg & Tardos, 2005, Bab 10.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jaringan berisi n = 100.000 simpul namun hanya membutuhkan k = 12 titik pengawas (Vertex Cover), algoritma O(n^k) butuh 10^{60} langkah, sedangkan algoritma FPT O(2^k * n) hanya butuh sekitar 4.096 * 100.000 = 4 * 10^8 operasi (selesai dalam kurang dari 1 detik). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hierarki W[1] dan W[2] untuk membuktikan k-Clique diduga bukan FPT.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan paradigma kedua selain aproksimasi ketika solusi eksak wajib ditemukan pada parameter berukuran kecil. Sumber: Kleinberg & Tardos (2005, Bab 10.1).</p>

  </details>

  <details>
  <summary><h3>E. Pemecah SAT Modern (CDCL) dan Pemrograman Bilangan Bulat (ILP)</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pemecah SAT Modern (CDCL) dan Pemrograman Bilangan Bulat (ILP).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan cara pemecah SAT berbasis CDCL dan pemecah ILP berbasis Branch-and-Bound menangani instans industri berjuta variabel secara efektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evolusi dari algoritma DPLL (Davis-Putnam-Logemann-Loveland) ke CDCL (Conflict-Driven Clause Learning).</li>
    <li>Mekanisme unit propagation, backjumping non-kronologis, dan pembelajaran klausa konflik baru.</li>
    <li>Formulasi masalah NP-Complete ke dalam Integer Linear Programming (ILP) dan relaksasi LP.</li>
    <li>Mengapa instans terstruktur industri sering selesai cepat meski kasus terburuknya tetap eksponensial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemecah SAT modern berbasis Conflict-Driven Clause Learning (CDCL) dan pemecah Integer Linear Programming (ILP) menggabungkan pencarian cabang dengan pembelajaran kendala otomatis dan relaksasi linear untuk menyelesaikan instans nyata berjuta klausa (Arora & Barak, 2009, Bab 2; Cormen et al., 2022, Bab 29).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alih-alih mencoba seluruh 2^m penugasan, ketika cabang memicu kontradiksi, CDCL menganalisis graf implikasi konflik untuk menyimpulkan satu klausa baru berpanjang pendek yang langsung memangkas seluruh sub-pohon pencabangan yang gagal dengan alasan serupa (Arora & Barak, 2009, Bab 2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan 3 klausa (x1 OR x2) AND (NOT x1 OR x3) AND (NOT x2 OR NOT x3). Jika CDCL mencoba x1 = 1 dan x2 = 1, unit propagation memaksa x3 = 1 pada klausa 2 sehingga klausa 3 (0 OR 0) konflik; CDCL mempelajari klausa baru (NOT x1 OR NOT x2) agar kombinasi itu tak dicoba lagi. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode implementasi struktur data watched literals pada pemecah SAT.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca ke bab penutup tentang mengapa kekerasan kasus rata-rata dan aplikasi kriptografi memerlukan syarat lebih ketat daripada sekadar NP-Completeness. Sumber: Kleinberg & Tardos (2005, Bab 10); Cormen et al. (2022, Bab 29).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sekilas Aplikasi NP-Completeness pada Kriptografi Modern</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengulas hubungan dan perbedaan mendasar antara NP-Completeness (kekerasan kasus terburuk) dan kriptografi modern (kekerasan kasus rata-rata), lengkap dengan pelajaran dari Knapsack dan bukti Zero-Knowledge.</p>

  <details>
  <summary><h3>A. Kekerasan Kasus Terburuk vs Kekerasan Kasus Rata-Rata</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Kekerasan Kasus Terburuk vs Kekerasan Kasus Rata-Rata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tuntutan teori NP-Completeness (ada instans sukar di kasus terburuk) dari tuntutan kriptografi (hampir semua instans acak harus sukar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna NP-Completeness: tidak ada algoritma polinomial yang benar pada SEMUA masukan sekaligus.</li>
    <li>Mengapa banyak instans acak masalah NP-Complete (seperti 3-SAT dengan rasio klausa rendah atau tinggi) justru sangat mudah dipecahkan.</li>
    <li>Syarat kriptografi: pembangkit kunci acak harus menghasilkan masalah sukar dengan probabilitas mendekati 1.</li>
    <li>Implikasi: P != NP adalah syarat perlu untuk kriptografi modern, tetapi belum merupakan syarat cukup.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>NP-Completeness menjamin kesulitan pada kasus terburuk (worst-case hardness), sedangkan keamanan kriptografi menuntut kesulitan pada kasus rata-rata (average-case hardness) terhadap distribusi pembangkitan kunci acak (Arora & Barak, 2009, Bab 9.1 & 18).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika suatu algoritma pemecah memecahkan 99,9% instans acak suatu skema enkripsi dalam waktu O(n^2) dan hanya gagal pada 0,1% instans patologis, masalah tersebut mungkin tetap NP-Hard secara teoretis, namun sistem enkripsinya hancur total secara praktis (Arora & Barak, 2009, Bab 9.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah graf acak beranggotakan 100 simpul dibangkitkan dengan peluang sisi p = 0,5, peluang munculnya subgraf lengkap K_4 sangat tinggi sehingga algoritma sederhana bisa langsung menolak 3-Coloring dalam O(1) waktu rata-rata, meski 3-Coloring tetap NP-Complete. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi reduksi worst-case to average-case pada kriptografi kisi (lattice-based cryptography) secara matematis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan fundamental mengapa kriptografi modern tidak langsung memakai SAT atau Clique sebagai primitif enkripsi. Sumber: Arora & Barak (2009, Bab 9.1).</p>

  </details>

  <details>
  <summary><h3>B. Fungsi Satu Arah (One-Way Functions) dan P != NP</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Fungsi Satu Arah (One-Way Functions) dan P != NP.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan fungsi satu arah secara formal serta menjelaskan mengapa eksistensi fungsi satu arah lebih kuat daripada sekadar P != NP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi One-Way Function (OWF): mudah dihitung f(x) dalam O(n^c), tetapi sukar dibalikkan f^{-1}(y) oleh algoritma acak berwaktu polinomial.</li>
    <li>Mengapa keberadaan OWF otomatis membuktikan P != NP.</li>
    <li>Mengapa sebaliknya, P != NP belum tentu menjamin adanya OWF (dunia Pessiland).</li>
    <li>Peran OWF sebagai batu fondasi fungsi hash kriptografis, enkripsi simetris, dan tanda tangan digital.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f: {0, 1}* → {0, 1}* disebut fungsi satu arah (one-way function) jika f dapat dihitung dalam waktu polinomial, tetapi untuk masukan acak x, peluang sembarang algoritma probabilistik berwaktu polinomial menemukan x' dengan f(x') = f(x) bersifat dapat diabaikan (negligible) (Arora & Barak, 2009, Definisi 9.2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap polinomial p(n) dan setiap algoritma probabilistik polinomial A, berlaku Pr_{x <- {0,1}^n}[f(A(f(x))) = f(x)] < 1 / p(n) untuk n cukup besar. Jika P = NP, pembalik A dapat mencari x' memakai mesin NP sehingga OWF tidak mungkin ada (Arora & Barak, 2009, Bab 9.1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan p = 61 dan q = 53, maka f(p, q) = 61 * 53 = 3.233 dihitung dalam satu perkalian. Pada skala 2.048-bit, perkalian selesai dalam mikrodetik, sedangkan membalikkan N menjadi p dan q membutuhkan operasi sub-eksponensial. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian pembangkit bilangan acak semu (PRG) dari fungsi satu arah (Håstad et al.).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani konsep verifikasi cepat vs inversi sukar dengan kegagalan historis sistem kriptografi berbasis Knapsack. Sumber: Arora & Barak (2009, Bab 9.1).</p>

  </details>

  <details>
  <summary><h3>C. Pelajaran Historis dari Sistem Kriptografi Merkle-Hellman Knapsack</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Pelajaran Historis dari Sistem Kriptografi Merkle-Hellman Knapsack.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis alasan sistem kriptografi kunci publik Merkle-Hellman (1978) yang berbasis Subset Sum NP-Complete dapat dipecahkan oleh Adi Shamir (1982).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ide awal Merkle-Hellman: menyembunyikan barisan superincreasing mudah ke dalam instans Subset Sum umum memakai perkalian modular.</li>
    <li>Mengapa barisan superincreasing a_i > sum_{j < i} a_j dapat dipecahkan dalam waktu O(n) secara serakah.</li>
    <li>Serangan Adi Shamir (1982) memakai algoritma reduksi kisi LLL untuk membongkar struktur tersembunyi tanpa memecahkan Subset Sum umum.</li>
    <li>Pelajaran abadi: menyamarkan instans mudah dari masalah NP-Complete tidak menghasilkan masalah NP-Complete pada distribusi kunci.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem kriptografi Merkle-Hellman (1978) mendasarkan kunci publiknya pada masalah Subset Sum, tetapi runtuh oleh serangan polinomial Adi Shamir (1982) karena instans yang dibangkitkan memiliki struktur aljabar tersembunyi (trapdoor) yang dapat dieksploitasi algoritma kisi (Shamir, 1982; Arora & Barak, 2009, Bab 9).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada barisan superincreasing seperti {2, 5, 11, 23, 49}, penentuan apakah target T = 65 terbentuk cukup membandingkan dari terbesar (65 ≥ 49 → ambil 49, sisa 16; 16 < 23 → lewati; 16 ≥ 11 → ambil 11, sisa 5; ambil 5 → tepat 0) dalam O(n) langkah. Transformasi modular W * a_i mod M yang tampak acak ternyata meninggalkan vektor pendek yang ditemukan oleh algoritma LLL dalam waktu polinomial (Arora & Barak, 2009, Bab 9).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun Subset Sum secara umum adalah NP-Complete, hanya kurang dari 1% instans acak dengan kepadatan rendah yang memiliki struktur trapdoor seperti Merkle-Hellman, dan himpunan bagian kecil itulah yang diserang oleh kriptanalis. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan detail matematis algoritma reduksi basis kisi Lenstra-Lenstra-Lovasz (LLL).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa kriptografi kunci publik klasik beralih ke masalah aljabar di NP ∩ co-NP seperti Factoring. Sumber: Shamir (1982); Arora & Barak (2009, Bab 9).</p>

  </details>

  <details>
  <summary><h3>D. Kriptografi Berbasis Masalah di NP intersect co-NP: RSA dan Factoring</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Kriptografi Berbasis Masalah di NP intersect co-NP: RSA dan Factoring.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan mengapa masalah di NP ∩ co-NP seperti pemfaktoran prima dan logaritma diskrit lebih cocok sebagai fondasi kriptografi kunci publik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan struktur aljabar (grup siklik dan aritmetika modular) untuk membangun fungsi trapdoor yang bersih.</li>
    <li>Kemudahan membangkitkan pasangan kunci acak dari bilangan prima besar dengan distribusi seragam yang tetap sukar dipecahkan.</li>
    <li>Sifat random self-reducibility pada masalah aljabar (yang keanggotaannya di NP ∩ co-NP telah dibahas pada Bab 4.C).</li>
    <li>Konsekuensi terhadap RSA apabila suatu hari P = NP atau algoritma pemfaktoran polinomial ditemukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriptografi kunci publik klasik seperti RSA bertumpu pada masalah bilangan di irisan NP ∩ co-NP (Factoring dan RSA problem) yang diduga berada di ruang NP-Intermediate dan memiliki sifat acak yang seragam (Arora & Barak, 2009, Bab 9.3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada RSA dengan modulus N = p * q dan eksponen publik e, enkripsi menghitung c = m^e mod N dan dekripsi memakai d = e^{-1} mod (p-1)(q-1). Menemukan pesan m dari c dan (N, e) tanpa faktor p, q berada di NP ∩ co-NP; namun jika P = NP, masalah keputusan keanggotaan bit pesan ke-i langsung dapat dipecahkan dalam waktu polinomial (Arora & Barak, 2009, Bab 9.3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada RSA kecil dengan p = 11, q = 13 (N = 143, phi(N) = 120), pilih e = 7 sehingga d = 103 (7 * 103 = 721 mod 120 = 1). Pesan m = 9 dienkripsi menjadi c = 9^7 mod 143 = 48, dan didekripsi balik 48^{103} mod 143 = 9. Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ancaman komputer kuantum atau kriptografi pasca-kuantum berbasis kisi (LWE) secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali bahasan irisian NP ∩ co-NP dari Bab 4 dengan praktik keamanan digital masa kini. Sumber: Arora & Barak (2009, Bab 9.3).</p>

  </details>

  <details>
  <summary><h3>E. Bukti Zero-Knowledge untuk Masalah NP-Complete (3-Coloring)</h3></summary>

  <p><strong>Catatan:</strong> Fokus: Bukti Zero-Knowledge untuk Masalah NP-Complete (3-Coloring).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan protokol Zero-Knowledge Proof untuk 3-Coloring sebagai aplikasi langsung NP-Completeness dalam protokol kriptografi interaktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat protokol Zero-Knowledge: Completeness, Soundness, dan Zero-Knowledge (tidak membocorkan rahasia sertifikat).</li>
    <li>Protokol Goldreich-Micali-Wigderson (1991) untuk graf 3-Coloring menggunakan komitmen kriptografis (locked boxes).</li>
    <li>Langkah acak permutasi 3 warna pada tiap ronde dan pembukaan tepat satu sisi acak (u, v).</li>
    <li>Mengapa status NP-Complete pada 3-Coloring membuat SEMUA bahasa di NP otomatis memiliki bukti Zero-Knowledge.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukti Zero-Knowledge interaktif memungkinkan pembukti (Prover) meyakinkan penguji (Verifier) bahwa ia mengetahui sertifikat suatu instans NP tanpa membocorkan satu bit pun informasi mengenai sertifikat tersebut; karena 3-Coloring adalah NP-Complete, hasil ini berlaku bagi seluruh bahasa di NP (Arora & Barak, 2009, Teorema 9.19).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada setiap ronde protokol untuk graf G dengan |E| sisi: Prover mengacak permutasi pi dari 3 warna, mengunci warna tiap simpul ke dalam komitmen tertutup, lalu Verifier memilih satu sisi acak (u, v) in E untuk dibuka. Jika G tidak bisa diwarnai 3 warna, minimal ada satu sisi cacat sehingga Prover gagal dengan peluang ≥ 1/|E|. Pengulangan t = k * |E| ronde menurunkan peluang kecurangan menjadi ≤ (1 - 1/|E|)^{k*|E|} ≤ e^{-k} (Arora & Barak, 2009, Bab 9.4).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada graf dengan |E| = 100 sisi, setiap ronde yang jujur gagal ditipu dengan peluang maksimal 1 - 1/100 = 0,99. Jika protokol diulang t = 500 ronde, peluang penipu lolos seluruh ronde turun drastis menjadi (0,99)^500 sekitar 0,00657 (< 0,7%). Latihan: Uji ulang langkah di atas dengan mengubah satu parameter atau kendala masukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas varian non-interaktif zk-SNARKs atau sistem pembuktian modern pada blockchain secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup buku dengan memperlihatkan bagaimana reduksi NP-Completeness justru menjadi perkakas aktif bagi privasi dan kriptografi modern. Sumber: Arora & Barak (2009, Bab 9.4).</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Arora, S., &amp; Barak, B. (2009). <em>Computational Complexity: A Modern Approach</em>. Cambridge University Press.</li>
  <li>Cook, S. A. (1971). The complexity of theorem-proving procedures. <em>Proceedings of the 3rd Annual ACM Symposium on Theory of Computing (STOC)</em>, 151-158.</li>
  <li>Cook, S. A. (2000). <em>The P versus NP Problem</em>. Clay Mathematics Institute Millennium Prize Problems.</li>
  <li>Cormen, T. H., Leiserson, C. E., Rivest, R. L., &amp; Stein, C. (2022). <em>Introduction to Algorithms</em> (4th ed.). MIT Press.</li>
  <li>Garey, M. R., &amp; Johnson, D. S. (1979). <em>Computers and Intractability: A Guide to the Theory of NP-Completeness</em>. W. H. Freeman.</li>
  <li>Karp, R. M. (1972). Reducibility among combinatorial problems. Dalam R. E. Miller &amp; J. W. Thatcher (Eds.), <em>Complexity of Computer Computations</em> (hal. 85-103). Plenum Press.</li>
  <li>Kleinberg, J., &amp; Tardos, E. (2005). <em>Algorithm Design</em> (1st ed.). Pearson / Addison-Wesley.</li>
  <li>Levin, L. A. (1973). Universal sequential search problems. <em>Problemy Peredachi Informatsii</em>, 9(3), 115-116.</li>
  <li>Shamir, A. (1982). A polynomial time algorithm for breaking the basic Merkle-Hellman cryptosystem. <em>Proceedings of the 23rd Annual Symposium on Foundations of Computer Science (FOCS)</em>, 145-152.</li>
  <li>Sipser, M. (2012). <em>Introduction to the Theory of Computation</em> (3rd ed.). Cengage Learning.</li>
</ul>
