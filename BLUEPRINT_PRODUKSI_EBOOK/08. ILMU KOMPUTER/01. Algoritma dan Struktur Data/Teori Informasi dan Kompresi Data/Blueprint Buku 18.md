<h1>Kode Prefix: Huffman dan Arithmetic Coding</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Kode prefix (Huffman, arithmetic coding, Lempel-Ziv: LZ77, LZW); aplikasi (ZIP, gzip, PNG, video compression). TIDAK membahas entropi (dibahas di Buku 17).</p>

<details>
<summary><h2>Bab 1: Peta Kode Sumber, Taksonomi Pengkodean, dan Pemisahan dari Buku 17</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka menetapkan arsitektur pemodelan vs pengkodean, metrik kinerja pengkode, dan batas tegas terhadap teori entropi di Buku 17.</p>
<details>
<summary><h3>A. Kedudukan Buku 18 dalam Arsitektur Kompresi Data Nirlaba (Lossless)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kedudukan Buku 18 dalam Arsitektur Kompresi Data Nirlaba (Lossless).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan alur kompresi nirlaba dari transformasi data mentah hingga pembentukan bitstream.</p>
<h4>Poin bahasan</h4>
<ul><li>Posisi Buku 18: konstruksi kode praktis setelah ukuran informasi ditetapkan di Buku 17</li><li>Syarat keterbalikan mutlak: Decode(Encode(x)) = x untuk setiap masukan x</li><li>Alur tiga tahap: pra-pemrosesan/kamus, model probabilitas, dan pengkode bit</li><li>Pemetaan standar industri (ZIP, gzip, PNG, H.264/HEVC) ke algoritma inti Buku 18</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kompresi nirlaba memetakan barisan simbol x ∈ A* ke barisan bit b ∈ {0, 1}* melalui fungsi injektif E dengan inversi tepat D sehingga D(E(x)) = x pada alfabet A berukuran n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi korelasi sumber (frekuensi miring, pengulangan string, atau struktur 2D). 2. Pilih pra-pemroses (LZ77 atau filter PNG). 3. Terapkan pengkode entropi (Huffman atau aritmetik) untuk membentuk bitstream rapat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pesan 1.000 karakter ASCII (8.000 bit) dikodekan menjadi 4.200 bit payload + 180 bit header = 4.380 bit, menghemat 3.620 bit (45,25%) secara nirlaba. Latihan: Jika berkas 2.400 byte dikompresi menjadi 1.560 byte (termasuk header 60 byte), hitung penghematan absolut dan persentasenya.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas kerangka konstruksi kode dan bitstream; aksioma entropi dan kapasitas kanal tidak dibahas (lihat Buku 17).</p>
<h4>Keterkaitan</h4>
<p>Berpijak pada batas bawah H(X) di Buku 17 Bab 14 dan mengarah ke Bab 4 (Huffman), Bab 7 (Aritmetik), serta Bab 10–14 (LZ/aplikasi). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §1.1–§1.2; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §1.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kompresi nirlaba dapat memperpendek semua berkas sekaligus (melanggar prinsip lubang merpati), serta mencampuradukkan model statistik dengan pembangkit bit.</p>
</details>
<details>
<summary><h3>B. Pemodelan vs Pengkodean: Pemisahan Model Probabilitas dan Pembuat Bitstream</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pemodelan vs Pengkodean: Pemisahan Model Probabilitas dan Pembuat Bitstream.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memisahkan tanggung jawab komponen model statistik dan komponen pengkode (coder) secara modular.</p>
<h4>Poin bahasan</h4>
<ul><li>Model: menaksir distribusi peluang P(s | konteks) bagi simbol berikutnya</li><li>Pengkode: mengubah pasangan (simbol, peluang) menjadi fragmen bit keluaran</li><li>Tiga kelas model: statis (tetap), semi-adaptif (dua lintasan), dan adaptif (satu lintasan)</li><li>Keunggulan modularitas: satu pengkode aritmetik dapat dipasangkan dengan berbagai model</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Model M memetakan konteks c_t ke distribusi P_M(· | c_t) di atas alfabet A. Pengkode C menerima (s_t, P_M(· | c_t)) dan menghasilkan fragmen bit sepanjang mendekati -log2 P_M(s_t | c_t).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Model statis: kirim tabel frekuensi/panjang di header (overhead B_hdr). 2. Model adaptif: mulai dengan hitungan seragam, sandikan simbol memakai tabel saat ini, lalu perbarui tabel secara sinkron di kedua sisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada teks 500 simbol beralfabet 4 huruf, model semi-adaptif mengirim header 32 bit + rata-rata 1,72 bit/simbol = 892 bit. Model adaptif tanpa header memulai dari hitungan seragam dan konvergen menghasilkan 885 bit. Latihan: Bandingkan total bit pesan 200 simbol antara model statis (header 48 bit, 1,60 bit/simbol) dan adaptif (tanpa header, 1,78 bit/simbol).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada antarmuka model-pengkode; teori estimasi entropi sampel kecil dibahas di Buku 17 Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan bagi Bab 6 (Huffman adaptif), Bab 9 (aritmetik adaptif/CABAC), dan Bab 14 (video). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §1.2 &amp; §2.3; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim header tabel yang lebih besar dari penghematan pada pesan pendek, atau memperbarui model adaptif sebelum dekoder membaca simbol sehingga sinkronisasi putus.</p>
</details>
<details>
<summary><h3>C. Klasifikasi Kode: Blok Tetap, Panjang Variabel, dan Aliran (Stream Codes)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Klasifikasi Kode: Blok Tetap, Panjang Variabel, dan Aliran (Stream Codes).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kode panjang-tetap, kode panjang-variabel (VLC), dan kode aliran (stream codes).</p>
<h4>Poin bahasan</h4>
<ul><li>Kode tetap: l(s) = ceil(log2 |A|) untuk semua s ∈ A</li><li>Kode panjang-variabel (VLC): panjang kata kode l(s) menyesuaikan peluang P(s)</li><li>Hierarki kode simbol: non-singular ⊃ unik terdekode (UD) ⊃ bebas-awalan (prefix-free)</li><li>Kode aliran: memetakan seluruh barisan simbol ke satu aliran bit kontinu tanpa batas kata per simbol</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kode simbol C: A → {0, 1}+ disebut kode tetap jika |C(s)| konstan, dan VLC jika bervariasi. Ekstensi C*: A* → {0, 1}* memetakan barisan simbol lewat konkatenasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Uji non-singular: C injektif. 2. Uji unik terdekode: C* injektif. 3. Uji prefix-free: tak ada C(u) yang menjadi awalan sejati C(v) untuk u ≠ v.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada {A, B, C, D}, kode tetap memakai 2 bit/simbol. Kode prefix {0, 10, 110, 111} berpanjang [1, 2, 3, 3] dengan P = [0,6; 0,2; 0,1; 0,1] memberi L = 0,6(1) + 0,2(2) + 0,1(3) + 0,1(3) = 1,6 bit/simbol (hemat 0,4 bit). Latihan: Uji apakah kode {0, 01, 11} bersifat non-singular dan apakah bersifat prefix-free.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pengkodean sumber nirlaba; kode koreksi galat (ECC) di luar cakupan Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Memperkenalkan klasifikasi kode yang diformalisasi dengan Kraft-McMillan di Bab 2 dan stream codes di Bab 7. Rujukan: Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.1; David J. C. MacKay (2003), Information Theory, Inference, and Learning Algorithms, §5.1–§5.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kode non-singular otomatis unik terdekode; contohnya {0, 01, 10} non-singular tetapi '010' ambigu antara '0'+'10' dan '01'+'0'.</p>
</details>
<details>
<summary><h3>D. Metrik Kinerja Pengkode: Panjang Rata-Rata L, Redundansi R, dan Rasio Kompresi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Metrik Kinerja Pengkode: Panjang Rata-Rata L, Redundansi R, dan Rasio Kompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung panjang rata-rata L(C), redundansi R terhadap patokan eksternal H, serta rasio kompresi.</p>
<h4>Poin bahasan</h4>
<ul><li>Panjang rata-rata: L(C) = Σ P(s) · l(s) bit/simbol</li><li>Redundansi pengkodean: R(C) = L(C) - H(X) dengan patokan H(X) dari Buku 17</li><li>Efisiensi pengkode: η = H(X) / L(C)</li><li>Rasio kompresi (CR = ukuran_asli / ukuran_terkompresi) termasuk overhead header</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan P = (p_1, ..., p_n) dan panjang l = (l_1, ..., l_n), panjang rata-rata L = Σ p_i l_i. Dengan patokan eksternal H = H(X) dari Buku 17, redundansi R = L - H dan efisiensi η = H / L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung L = Σ p_i l_i. 2. Hitung R = L - H dan η = H / L. 3. Untuk N simbol ber-header B_hdr bit, hitung B_tot = B_hdr + N · L dan CR = (N · b_raw) / B_tot.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk P = [0,7; 0,2; 0,1] (patokan H ≈ 1,157 bit/simbol) dengan panjang [1, 2, 2]: L = 0,7(1) + 0,2(2) + 0,1(2) = 1,300 bit/simbol. Redundansi R = 1,300 - 1,157 = 0,143 bit/simbol dan η = 1,157 / 1,300 = 89,0%. Latihan: Hitung L, R, dan η untuk P = [0,5; 0,3; 0,2] (H ≈ 1,485 bit/simbol) dengan panjang [1, 2, 2].</p>
<h4>Batas Cakupan</h4>
<p>Nilai H(X) dipakai sebagai patokan numerik dari Buku 17 tanpa menurunkan ulang sifat entropi.</p>
<h4>Keterkaitan</h4>
<p>Digunakan di seluruh buku untuk mengevaluasi Huffman (Bab 4–5), aritmetik (Bab 7–9), dan benchmark (Bab 17). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §2.4; Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.3–§5.4.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan bit header saat menghitung rasio kompresi berkas kecil, atau membalik definisi CR tanpa menuliskan satuan.</p>
</details>
<details>
<summary><h3>E. Batas Tegas terhadap Buku 17: Entropi sebagai Patokan Eksternal, Bukan Materi Derivasi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Batas Tegas terhadap Buku 17: Entropi sebagai Patokan Eksternal, Bukan Materi Derivasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan masalah teori informasi (Buku 17) dari masalah konstruksi algoritma kode (Buku 18).</p>
<h4>Poin bahasan</h4>
<ul><li>Buku 17: ukuran informasi (surprisal, entropi, KL divergence, kapasitas kanal)</li><li>Buku 18: konstruksi kode (Huffman, Shannon-Fano, aritmetik, LZ77, LZW) dan format industri</li><li>Pemakaian H(X) secara operasional sebagai target laju bit pengkode</li><li>Topik yang dikecualikan: AEP, ketaksamaan Fano, dan hukum kapasitas Gaussian</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam Buku 18, H(X) diperlakukan sebagai konstanta target eksternal dari Teorema Pengkodean Sumber (Buku 17 Bab 14). Fokus Buku 18 ialah merancang struktur data dan algoritma berwaktu polinomial yang mendekati batas tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil patokan H dari Buku 17. 2. Verifikasi L ≥ H dan L &lt; H + 1 untuk kode prefix tunggal. 3. Jika celah L - H besar akibat simbol dominan, beralih ke pengkodean blok (Bab 4.F) atau aritmetik (Bab 7).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk sumber Bernoulli P(0) = 0,9, P(1) = 0,1 (patokan H ≈ 0,469 bit/simbol), Huffman per simbol terpaksa memakai panjang [1, 1] sehingga L = 1,000 bit/simbol (celah 0,531 bit). Solusi konstruktif Buku 18 adalah menggabungkan blok m-simbol atau memakai pengkodean aritmetik agar L mendekati 0,47 bit/simbol. Latihan: Jelaskan mengapa blok 3-simbol menekan batas atas celah per simbol menjadi paling banyak 1/3 bit.</p>
<h4>Batas Cakupan</h4>
<p>Tidak mengulang pembuktian aksioma Shannon 1948, rantai Markov entropi, maupun estimasi Miller-Madow (lihat Buku 17).</p>
<h4>Keterkaitan</h4>
<p>Menjadi kontrak cakupan antara Buku 17 dan seluruh bab implementasi di Buku 18. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §2.2 &amp; §3.1; Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.4.</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan derivasi entropi diferensial atau mutual information yang tidak membantu konstruksi kode maupun algoritma kamus.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Ketaksamaan Kraft-McMillan dan Pohon Kode Prefix</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan syarat perlu dan cukup keberadaan kode prefix serta kode unik terdekode melalui pohon biner dan ketaksamaan Kraft-McMillan.</p>
<details>
<summary><h3>A. Dekodabilitas Unik vs Sifat Bebas-Awalan (Prefix-Free / Instantaneous)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Dekodabilitas Unik vs Sifat Bebas-Awalan (Prefix-Free / Instantaneous).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kode bebas-awalan (instantaneous) dari kode unik terdekode umum yang butuh lookahead.</p>
<h4>Poin bahasan</h4>
<ul><li>Kode bebas-awalan: tak ada kata kode yang menjadi prefiks kata kode lain</li><li>Sifat seketika: dekoder memutus kata kode tepat saat bit terakhir terbaca</li><li>Kode UD non-prefix (mis. suffix-free): sah secara teoretis namun butuh buffer lookahead</li><li>Alasan standar industri (Deflate, JPEG, H.264) memilih kode prefix-free</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kode C adalah bebas-awalan jika untuk setiap i ≠ j, C(s_i) bukan prefiks dari C(s_j). Kode C adalah unik terdekode (UD) jika ekstensi C*: A* → {0, 1}* bersifat injektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Uji prefix-free via trie: tolak jika jalur berakhir di simpul internal atau melewati daun. 2. Bandingkan tunda dekode: O(1) bit untuk prefix-free vs berpotensi O(|pesan|) untuk UD non-prefix.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bandingkan C1 = {0, 10, 11} (prefix-free) dengan C2 = {0, 01, 011} (suffix-free UD). Pada aliran '010101...', dekoder C2 yang membaca '01' harus menunggu bit berikutnya untuk memastikan bukan '011', sedangkan C1 langsung memutus '0', '10', '10' seketika. Latihan: Tunjukkan satu-satunya pemecahan aliran '010101' memakai C2 = {0, 01, 011}.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sifat struktural kata kode; sinkronisasi fisik lapis tautan tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat bagi pohon kode (2.B) dan algoritma Huffman (Bab 4). Rujukan: Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.1; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap kode unik terdekode otomatis bebas-awalan, atau mengira {0, 01, 10} unik terdekode padahal '010' memiliki dua tafsiran.</p>
</details>
<details>
<summary><h3>B. Representasi Pohon Biner Penuh dan Daun sebagai Kata Kode</h3></summary>
<p><strong>Catatan:</strong> Fokus: Representasi Pohon Biner Penuh dan Daun sebagai Kata Kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun pohon biner berakar dari himpunan kata kode prefix dan memetakan kembali daun menjadi kata kode.</p>
<h4>Poin bahasan</h4>
<ul><li>Konvensi cabang biner: kiri = '0', kanan = '1'</li><li>Pemetaan satu-ke-satu antara kata kode prefix dan daun pohon biner</li><li>Pohon penuh: setiap simpul internal beranak 2 sehingga tidak ada bit terbuang</li><li>Porsi ruang daun pada kedalaman l: 2^(-l)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap kata kode sepanjang l berkorespondensi dengan tepat satu daun pada kedalaman l di pohon biner, yang memblokir subpohon berpeluang daun 2^(-l) di bawahnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Mulai dari akar (kedalaman 0); gerak kiri ('0') atau kanan ('1') per bit. 2. Tandai simpul akhir sebagai daun tanpa keturunan. 3. Periksa simpul internal beranak tunggal yang menandakan kode masih bisa diperpendek.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kode {0, 100, 101, 11} membentuk pohon penuh dengan daun di kedalaman [1, 3, 3, 2]; setiap simpul internal beranak 2 dan jumlah porsi daun = 2^(-1) + 2^(-2) + 2^(-3) + 2^(-3) = 1. Latihan: Gambar secara tekstual pohon kode {00, 01, 10} lalu tunjukkan kata kode mana yang dapat diperpendek.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pohon kode statis/kanonik; pohon dinamis dibahas di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan geometri pohon dengan ketaksamaan Kraft (2.C) dan penggabungan Huffman (Bab 4). Rujukan: Thomas H. Cormen dkk. (2022), Introduction to Algorithms Ed. 4, §15.3; Robert Sedgewick &amp; Kevin Wayne (2011), Algorithms Ed. 4, §5.5.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan simpul internal beranak tunggal pada kode optimal, atau menaruh kata kode pada simpul internal.</p>
</details>
<details>
<summary><h3>C. Ketaksamaan Kraft untuk Kode Prefix Biner dan q-ary</h3></summary>
<p><strong>Catatan:</strong> Fokus: Ketaksamaan Kraft untuk Kode Prefix Biner dan q-ary.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji kelayakan vektor panjang (l_1, ..., l_n) dengan ketaksamaan Kraft biner maupun D-ary.</p>
<h4>Poin bahasan</h4>
<ul><li>Rumus Kraft biner: Σ 2^(-l_i) ≤ 1</li><li>Generalisasi D-ary (D ≥ 2): Σ D^(-l_i) ≤ 1</li><li>Ekuivalensi konstruktif: ada kode prefix ↔ panjang memenuhi Kraft</li><li>Makna K &lt; 1 (masih ada daun sisa) vs K = 1 (pohon penuh rapat)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk alfabet kode berukuran D (biner D = 2), terdapat kode bebas-awalan berpanjang l_1, ..., l_n jika dan hanya jika K = Σ_{i=1}^n D^(-l_i) ≤ 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung K = Σ D^(-l_i). 2. Jika K &gt; 1, mustahil ada kode prefix. 3. Jika K ≤ 1, urutkan l_1 ≤ ... ≤ l_n dan alokasikan cabang leksikografis dari kiri ke kanan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Vektor biner [1, 2, 3, 3] memberi K = 0,5 + 0,25 + 0,125 + 0,125 = 1,0 ≤ 1 (valid rapat). Vektor [1, 2, 2, 3] memberi K = 1,125 &gt; 1 (mustahil). Untuk terner (D = 3) dengan panjang [1, 1, 2, 2, 2]: K = 2/3 + 3/9 = 1,0 ≤ 1 (valid). Latihan: Tentukan nilai minimal l_4 agar vektor biner [2, 2, 3, l_4] memenuhi Kraft.</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk kode simbol diskret; batas panjang kode aritmetik dibahas di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kendala optimasi di Bab 3.A dan konstruksi kanonik di Bab 5.B. Rujukan: Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.2; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira K = 1 otomatis menjamin kode optimal terhadap distribusi peluang tertentu (K = 1 hanya menjamin pohon penuh).</p>
</details>
<details>
<summary><h3>D. Teorema McMillan untuk Kode Unik Terdekode dan Konsekuensi Konstruktifnya</h3></summary>
<p><strong>Catatan:</strong> Fokus: Teorema McMillan untuk Kode Unik Terdekode dan Konsekuensi Konstruktifnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Teorema McMillan untuk menyimpulkan bahwa kode UD tidak pernah mengalahkan batas panjang kode prefix.</p>
<h4>Poin bahasan</h4>
<ul><li>Teorema McMillan: setiap kode unik terdekode memenuhi Σ D^(-l_i) ≤ 1</li><li>Ide bukti Karush: ekspansi (Σ D^(-l_i))^k ≤ k · l_max untuk k → ∞</li><li>Akibat praktis: tiap kode UD punya kode prefix berpanjang vektor identik</li><li>Pencarian kode optimal cukup dibatasi pada kelas kode prefix</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika C unik terdekode atas alfabet D-ary dengan panjang l_1, ..., l_n, maka Σ D^(-l_i) ≤ 1. Karenanya himpunan panjang yang dicapai kode UD identik dengan kode prefix.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Misalkan K = Σ D^(-l_i); ekspansikan K^k = Σ N(m) D^(-m). 2. Karena C UD, N(m) ≤ D^m sehingga K^k ≤ k · l_max. 3. Ambil akar pangkat-k saat k → ∞, didapat K ≤ 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kode suffix-free UD {0, 01, 011} berpanjang [1, 2, 3] dengan K = 0,875 ≤ 1. Berdasarkan Kraft-McMillan, ia dapat diganti kode prefix {0, 10, 110} berpanjang sama [1, 2, 3] tanpa tunda dekode. Latihan: Periksa apakah kode UD berpanjang [2, 2, 2, 3, 3] memenuhi Kraft dan tuliskan satu kode prefix padanannya.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi pembuktian pada aljabar kombinatorial tanpa mengulang ketaksamaan informasi Buku 17.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 2.C dan menjadi dasar pembatasan kelas kode di Bab 3–4. Rujukan: Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.5; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kode UD non-prefix dapat menembus batas Kraft agar lebih pendek rata-ratanya daripada kode Huffman.</p>
</details>
<details>
<summary><h3>E. Uji Sardinas-Patterson dan Konstruksi Kata Kode dari Panjang yang Diberikan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Uji Sardinas-Patterson dan Konstruksi Kata Kode dari Panjang yang Diberikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan uji Sardinas-Patterson serta membangun kata kode prefix dari vektor panjang yang memenuhi Kraft.</p>
<h4>Poin bahasan</h4>
<ul><li>Himpunan akhiran menggantung S_k pada algoritma Sardinas-Patterson</li><li>Kriteria berhenti: gagal UD jika S_k ∩ C ≠ ∅; lulus UD jika S_k = ∅ atau berulang</li><li>Konstruksi kata kode dari panjang terurut l_1 ≤ ... ≤ l_n memakai pergeseran bit</li><li>Peralihan langsung menuju penomoran kode Huffman kanonik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada uji Sardinas-Patterson, S_1 = {w ≠ ε | ∃ u,v ∈ C : u·w = v} dan S_{k+1} = {w ≠ ε | ∃ u ∈ C, v ∈ S_k : u·w = v atau v·w = u}. C unik terdekode ↔ (∪_{k≥1} S_k) ∩ C = ∅.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung S_1, S_2, ... hingga ditemukan anggota C (tidak UD), himpunan kosong (UD), atau siklus tanpa irisan C (UD). 2. Untuk konstruksi dari l_1 ≤ ... ≤ l_n: code = 0; keluarkan biner(code, l_i), lalu perbarui code = (code + 1) &lt;&lt; (l_{i+1} - l_i).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji C = {0, 01, 10}: S_1 = {1}, S_2 = {0} ∈ C → tidak UD! Konstruksi prefix dari [1, 2, 3, 3]: i=1: 0 → '0', next=(0+1)&lt;&lt;1=2; i=2: '10', next=(2+1)&lt;&lt;1=6; i=3: '110', next=7; i=4: '111'. Latihan: Jalankan uji Sardinas-Patterson pada kode {0, 10, 110, 11} dan tentukan apakah kode tersebut UD.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada uji algoritmik dan pembangkitan kata kode; efisiensi tabel dekode dibahas di Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 2 dan menjadi rumus persis bagi Huffman kanonik di Bab 5.B. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.1; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa kedua arah pemotongan awalan pada S_{k+1}, atau lupa mendeteksi siklus S_k yang berulang agar loop berhenti.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Kode Optimal, Batas Panjang Rata-Rata, dan Pengkodean Shannon-Fano</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan optimasi panjang kata kode di bawah kendala Kraft, meninjau batas panjang rata-rata, serta membandingkan metode Shannon, Shannon-Fano, dan Shannon-Fano-Elias.</p>
<details>
<summary><h3>A. Masalah Optimasi Panjang Kata Kode di Bawah Kendala Kraft</h3></summary>
<p><strong>Catatan:</strong> Fokus: Masalah Optimasi Panjang Kata Kode di Bawah Kendala Kraft.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan optimasi panjang kata kode sebagai persoalan minimasi berkendala.</p>
<h4>Poin bahasan</h4>
<ul><li>Objektif: minimalkan L = Σ p_i l_i terhadap bilangan bulat l_i ≥ 1</li><li>Kendala pertidaksamaan Kraft: Σ D^(-l_i) ≤ 1</li><li>Relaksasi kontinu Lagrange menghasilkan panjang ideal l_i* = -log_D(p_i)</li><li>Celah akibat pembulatan ke bilangan bulat positif l_i ∈ Z+</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Masalah kode prefix optimal mencari l ∈ (Z+)^n yang meminimalkan L(l) = Σ p_i l_i dengan syarat Σ D^(-l_i) ≤ 1. Relaksasi kontinu mencapai minimum pada l_i* = -log_D(p_i).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung l_i* = -log2(p_i). 2. Periksa apakah semua l_i* bulat (distribusi diadik). 3. Bila tidak diadik, pembulatan naik murni ceil(-log2 p_i) sering kalah dari kombinasi beberapa panjang lebih pendek dan lebih panjang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk P = [0,5; 0,25; 0,25], l* = [1, 2, 2] bulat semua dan K = 1, sehingga L = 1,500 bit/simbol optimal mutlak. Untuk P = [0,7; 0,2; 0,1], l* = [0,515; 2,322; 3,322] sehingga pilihan bulat optimal ialah [1, 2, 2] dengan L = 1,300 bit/simbol. Latihan: Hitung l* untuk P = [0,4; 0,4; 0,2] dan uji apakah round(l*) memenuhi Kraft.</p>
<h4>Batas Cakupan</h4>
<p>Memakai logaritma sebagai alat optimasi panjang kode; tidak menurunkan ulang sifat entropi Buku 17.</p>
<h4>Keterkaitan</h4>
<p>Menjadi motivasi bagi batas pengkodean (3.B) dan algoritma eksak Huffman (Bab 4). Rujukan: Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.3; David J. C. MacKay (2003), Information Theory, Inference, and Learning Algorithms, §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Membulatkan l_i* ke bilangan bulat terdekat (round) yang dapat melanggar Kraft (contoh P=[0,4;0,4;0,2] → [1,1,2] memberi K = 1,25 &gt; 1).</p>
</details>
<details>
<summary><h3>B. Batas Bawah dan Atas Panjang Kode Optimal (L_opt vs Patokan Buku 17)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Batas Bawah dan Atas Panjang Kode Optimal (L_opt vs Patokan Buku 17).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan teorema batas L_opt terhadap patokan eksternal H(X) untuk kode tunggal dan kode blok.</p>
<h4>Poin bahasan</h4>
<ul><li>Teorema Sandwich Kode Optimal: H_D(X) ≤ L_opt &lt; H_D(X) + 1</li><li>Kesamaan L_opt = H_D(X) tercapai pada distribusi D-adik</li><li>Pengkodean blok m-simbol: H_D(X) ≤ L_m / m &lt; H_D(X) + 1/m</li><li>Implikasi praktis: celah per simbol menyusut sebanding 1/m</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap kode prefix optimal atas alfabet D-ary dengan patokan eksternal H_D(X) memenuhi H_D(X) ≤ L_opt &lt; H_D(X) + 1. Untuk blok m simbol independen, H_D(X) ≤ L_m / m &lt; H_D(X) + 1/m.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil patokan H(X) dari Buku 17. 2. Evaluasi rentang [H(X), H(X) + 1). 3. Untuk menekan celah di bawah ε bit/simbol, pilih ukuran blok m ≥ ceil(1/ε) lalu cek ukuran alfabet |A|^m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan patokan H = 0,469 bit/simbol (p = 0,9), kode tunggal memenuhi 0,469 ≤ L_opt &lt; 1,469 (faktanya L_opt = 1,000). Blok m = 4 (16 blok) menekan batas atas menjadi L_4 / 4 &lt; 0,469 + 0,25 = 0,719 bit/simbol. Latihan: Berapa ukuran blok m minimal agar celah redundansi per simbol dijamin &lt; 0,05 bit/simbol?</p>
<h4>Batas Cakupan</h4>
<p>Mengambil nilai H(X) sebagai konstanta terberi dari Buku 17.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan keterbatasan Huffman tunggal (Bab 4.F) dan perlunya kode aliran aritmetik (Bab 7.E). Rujukan: Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.4; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengharapkan panjang rata-rata kode simbol tunggal selalu mendekati H pada distribusi sangat miring seperti p_1 = 0,99.</p>
</details>
<details>
<summary><h3>C. Algoritma Pengkodean Shannon dan Pembulatan Panjang Diadik</h3></summary>
<p><strong>Catatan:</strong> Fokus: Algoritma Pengkodean Shannon dan Pembulatan Panjang Diadik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun kode Shannon memakai l_i = ceil(-log2 p_i) dan ekspansi biner peluang kumulatif F_i.</p>
<h4>Poin bahasan</h4>
<ul><li>Urutkan peluang menurun p_1 ≥ p_2 ≥ ... ≥ p_n</li><li>Tetapkan l_i = ceil(-log2 p_i) sehingga Σ 2^(-l_i) ≤ 1</li><li>Hitung kumulatif F_1 = 0, F_i = Σ_{j &lt; i} p_j</li><li>Ambil l_i bit pertama pecahan biner F_i sebagai kata kode</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kode Shannon memakai panjang l_i = ceil(-log2 p_i) dan kata kode sepanjang l_i bit pertama dari ekspansi biner F_i = Σ_{j=1}^{i-1} p_j, yang menjamin interval [F_i, F_i + 2^(-l_i)) saling terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Urutkan p_1 ≥ ... ≥ p_n. 2. Hitung l_i = ceil(-log2 p_i). 3. Hitung F_i dan konversi ke biner pecahan hingga l_i bit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk P = [0,5; 0,25; 0,15; 0,10]: l = [1, 2, 3, 4] dan F = [0; 0,5; 0,75; 0,90]. Ekspansi biner: F_1=0 → '0', F_2=0,10 → '10', F_3=0,110 → '110', F_4=0,111001... → '1110'. Didapat L = 1,850 bit/simbol (Huffman: [1, 2, 3, 3] dengan L = 1,750). Latihan: Bangun kode Shannon untuk P = [0,4; 0,3; 0,2; 0,1] dan hitung L.</p>
<h4>Batas Cakupan</h4>
<p>Membahas metode historis Shannon 1948 sebagai pembanding sebelum algoritma Huffman optimal.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan konstruksi langsung pembulatan diadik sebelum Shannon-Fano (3.D) dan Huffman (Bab 4). Rujukan: Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.4 &amp; §5.9; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pembulatan ceil(-log2 p_i) menghasilkan kode optimal; K sering &lt; 1 sehingga ada daun sisa yang terbuang.</p>
</details>
<details>
<summary><h3>D. Algoritma Shannon-Fano Klasik dan Contoh Ketakoptimalannya</h3></summary>
<p><strong>Catatan:</strong> Fokus: Algoritma Shannon-Fano Klasik dan Contoh Ketakoptimalannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun kode Shannon-Fano secara top-down serta membuktikan secara numerik kapan hasilnya kalah dari Huffman.</p>
<h4>Poin bahasan</h4>
<ul><li>Partisi top-down daftar peluang terurut menjadi dua sub-daftar berjumlah hampir sama</li><li>Penambahan prefiks '0' untuk bagian atas dan '1' untuk bagian bawah secara rekursif</li><li>Berhenti saat setiap sub-daftar hanya berisi 1 simbol</li><li>Bukti ketakoptimalan: partisi rakus top-down dapat memberi L &gt; L_Huffman</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Metode Shannon-Fano mempartisi daftar peluang terurut {p_1, ..., p_n} di indeks k yang meminimalkan |(Σ_{i=1}^k p_i) - (Σ_{i=k+1}^n p_i)| lalu melabeli cabang kiri '0' dan kanan '1' secara rekursif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Urutkan simbol dari peluang terbesar. 2. Belah pada indeks k dengan selisih jumlah peluang terkecil. 3. Beri '0'/'1' dan rekursi ke tiap sub-daftar hingga berukuran 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk P = [0,38; 0,17; 0,17; 0,14; 0,14]: Shannon-Fano membelah [0,38; 0,17] (0,55) vs [0,17; 0,14; 0,14] (0,45), menghasilkan panjang [2, 2, 2, 3, 3] dengan L_SF = 0,38(2) + 0,17(2) + 0,17(2) + 0,14(3) + 0,14(3) = 2,280 bit/simbol. Sebaliknya, Huffman menghasilkan panjang [1, 3, 3, 3, 3] dengan L_Huff = 0,38(1) + 0,62(3) = 2,240 bit/simbol — Huffman lebih hemat 0,040 bit/simbol! Latihan: Verifikasi pohon Shannon-Fano dan Huffman untuk P = [0,38; 0,17; 0,17; 0,14; 0,14] beserta selisih 0,040 bit tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pengkodean simbol historis; tidak digunakan pada format modern.</p>
<h4>Keterkaitan</h4>
<p>Menjadi batu loncatan historis menuju penggabungan bawah-atas Huffman di Bab 4. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.4; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menyebut Shannon-Fano dan Huffman secara bergantian seolah identik, padahal keduanya berbeda arah konstruksi dan optimalitas.</p>
</details>
<details>
<summary><h3>E. Pengkodean Shannon-Fano-Elias sebagai Jembatan Menuju Kode Aritmetik</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengkodean Shannon-Fano-Elias sebagai Jembatan Menuju Kode Aritmetik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun kode Shannon-Fano-Elias dari titik tengah CDF dan memahami perannya menuju pengkodean aritmetik.</p>
<h4>Poin bahasan</h4>
<ul><li>CDF termodifikasi: F_bar(s_i) = F(s_i) - p_i / 2 (titik tengah subinterval)</li><li>Panjang kata kode: l_i = ceil(-log2 p_i) + 1 bit</li><li>Jaminan prefix-free: interval pembulatan biner berlebar ≤ p_i / 2 termuat penuh dalam [F_{i-1}, F_i)</li><li>Gagasan titik tengah subinterval sebagai cikal bakal pengkodean aritmetik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk simbol s_i berpeluang p_i &gt; 0, didefinisikan F_bar(s_i) = F_{i-1} + p_i / 2 dan l_i = ceil(-log2 p_i) + 1. Pemotongan l_i bit pertama dari ekspansi biner F_bar(s_i) menjamin sifat bebas-awalan tanpa perlu mengurutkan simbol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung F_bar(s_i) = F_{i-1} + p_i / 2. 2. Tetapkan l_i = ceil(-log2 p_i) + 1. 3. Ambil l_i bit pertama setelah tanda koma dari ekspansi biner F_bar(s_i).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk P = [0,5; 0,25; 0,25]: F_bar = [0,25 (0,01_2), 0,625 (0,101_2), 0,875 (0,111_2)] dan l = [2, 3, 3]. Kata kode menjadi '01', '101', '111' (L = 2,500 bit/simbol). Meski lebih panjang 1 bit pada simbol tunggal, idenya langsung diperluas ke barisan simbol panjang pada pengkodean aritmetik. Latihan: Hitung kata kode Shannon-Fano-Elias untuk P = [0,6; 0,4] dan uji sifat prefix-free-nya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas versi simbol tunggal; perluasan ke aliran kontinu dibahas di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan langsung dari kode prefix (Bab 2–3) menuju pengkodean aritmetik (Bab 7). Rujukan: Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.9; David J. C. MacKay (2003), Information Theory, Inference, and Learning Algorithms, §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan '+ 1' pada l_i = ceil(-log2 p_i) + 1, sehingga interval pembulatan meluber keluar batas [F_{i-1}, F_i) dan merusak sifat prefix-free.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Algoritma Huffman Biner Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi rakus Huffman biner, antrean prioritas O(n log n) dan dua-antrean O(n), penanganan seri, bukti optimalitas, serta pengkodean blok.</p>
<details>
<summary><h3>A. Penggabungan Dua Simbol Berpeluang Terkecil secara Rakus (Greedy)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penggabungan Dua Simbol Berpeluang Terkecil secara Rakus (Greedy).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun pohon kode Huffman biner secara terstruktur dari daftar peluang atau frekuensi simbol.</p>
<h4>Poin bahasan</h4>
<ul><li>Langkah inti Huffman 1952: pilih dua simpul aktif berbobot terkecil</li><li>Gabungkan menjadi induk baru berbobot w(x) + w(y)</li><li>Pelabelan cabang (kiri = 0, kanan = 1) hingga tersisa 1 akar</li><li>Pembacaan kata kode dari akar ke masing-masing daun</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan n simbol berbobot positif w_1, ..., w_n, algoritma Huffman berulang n - 1 kali: mengambil dua simpul minimum x, y dan menggabungkannya di bawah induk z berbobot w(x) + w(y).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Buat n daun (simbol, bobot). 2. Ulangi n - 1 kali: ambil dua simpul terkecil x, y; buat induk z berbobot w(x) + w(y) dengan anak kiri x ('0') dan kanan y ('1'). 3. Telusuri jalur akar-ke-daun untuk kata kode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk {A:0,40; B:0,20; C:0,20; D:0,10; E:0,10}: gabung D+E=0,20; gabung B+C=0,40; gabung DE+BC=0,60; gabung A+BCDE=1,00. Didapat panjang [1, 3, 3, 3, 3] dengan L = 0,40(1) + 0,60(3) = 2,200 bit/simbol. Latihan: Bangun pohon Huffman untuk frekuensi {A:45, B:13, C:12, D:16, E:9, F:5} dan hitung total bit untuk 100 simbol tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Huffman biner statis dasar; varian kanonik dan adaptif dibahas di Bab 5 dan 6.</p>
<h4>Keterkaitan</h4>
<p>Menjadi inti praktis Bab 2–3 dan dasar implementasi kanonik di Bab 5. Rujukan: Thomas H. Cormen dkk. (2022), Introduction to Algorithms Ed. 4, §15.3; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan simbol terbesar lebih dahulu, atau lupa memasukkan simpul induk z kembali ke himpunan simpul aktif.</p>
</details>
<details>
<summary><h3>B. Struktur Data Antrean Prioritas (Min-Heap) dan Kompleksitas O(n log n)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Struktur Data Antrean Prioritas (Min-Heap) dan Kompleksitas O(n log n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan pembangun pohon Huffman berbasis min-heap beserta analisis kompleksitas waktu dan ruangnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Operasi min-heap: BUILD-MIN-HEAP O(n), EXTRACT-MIN O(log n), INSERT O(log n)</li><li>Total operasi: 2(n - 1) ekstraksi dan (n - 1) penyisipan</li><li>Kompleksitas total Θ(n log n) waktu dan O(n) ruang untuk 2n - 1 simpul</li><li>Representasi larik indeks untuk efisiensi cache CPU</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan min-heap Q berukuran awal n, HUFFMAN(C) menjalankan 2(n - 1) EXTRACT-MIN dan n - 1 INSERT (masing-masing O(log n)), menghasilkan kompleksitas waktu Θ(n log n) dan ruang O(n) untuk 2n - 1 simpul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Bangun min-heap Q dari n daun (O(n)). 2. Ulangi n - 1 kali: x = EXTRACT-MIN(Q); y = EXTRACT-MIN(Q); buat z dengan freq[z] = freq[x] + freq[y]; INSERT(Q, z). 3. Kembalikan EXTRACT-MIN(Q).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk alfabet 256 byte (n = 256), pohon penuh memiliki 2(256) - 1 = 511 simpul (256 daun, 255 internal). Min-heap melakukan paling banyak 510 EXTRACT-MIN dan 255 INSERT (≤ 8 perbandingan per operasi), atau &lt; 4.000 perbandingan. Latihan: Hitung jumlah simpul internal dan total operasi heap bila n = 1.024 simbol.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada min-heap biner standar; detail heap lanjutan merujuk ke Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Buku 05 (Heap) dengan kompresi data di Bab 4–5. Rujukan: Thomas H. Cormen dkk. (2022), Introduction to Algorithms Ed. 4, §15.3; Robert Sedgewick &amp; Kevin Wayne (2011), Algorithms Ed. 4, §5.5.</p>
<h4>Kesalahan umum</h4>
<p>Mengurutkan ulang seluruh larik setiap iterasi sehingga waktu merosot menjadi O(n²).</p>
</details>
<details>
<summary><h3>C. Penyusunan Kode dari Dua Antrean untuk Masukan Terurut O(n)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penyusunan Kode dari Dua Antrean untuk Masukan Terurut O(n).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan metode dua antrean (two-queue) untuk membangun pohon Huffman dalam waktu O(n) jika masukan sudah terurut.</p>
<h4>Poin bahasan</h4>
<ul><li>Sifat monotonik: bobot simpul internal baru selalu tak menurun</li><li>Antrean Q1 (daun terurut menaik) dan Q2 (simpul internal baru)</li><li>Pemilihan minimum dari kepala Q1 dan Q2 dalam O(1) per langkah</li><li>Keunggulan O(n) setelah counting/radix sort pada blok data</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika daun terurut w_1 ≤ ... ≤ w_n dimasukkan ke antrean FIFO Q1 dan simpul internal baru ke Q2, kedua antrean tetap terurut menaik. Memilih dua nilai minimum cukup memeriksa kepala Q1 dan Q2 dalam O(1), sehingga total waktu Θ(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Isi Q1 dengan daun terurut menaik; kosongkan Q2. 2. Selama |Q1| + |Q2| &gt; 1: ambil 2 elemen terkecil dari kepala Q1/Q2, buat induk z, masukkan ke ekor Q2. 3. Elemen tersisa di Q2 adalah akar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Q1 = [5, 9, 12, 13, 16, 45] dan Q2 = []: (1) 5+9=14 → Q2=[14]; (2) 12+13=25 → Q2=[14, 25]; (3) 14(Q2)+16(Q1)=30 → Q2=[25, 30]; (4) 25+30=55 → Q2=[55]; (5) 45+55=100. Tidak ada operasi heapify. Latihan: Lacak isi Q1 dan Q2 tiap langkah untuk masukan [2, 3, 5, 7, 11].</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan daun sudah terurut; jika belum, pengurutan tetap butuh O(n log n) atau O(n + U).</p>
<h4>Keterkaitan</h4>
<p>Melengkapi 4.B dan berguna pada kompresi blok cepat di Bab 12. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.8; Thomas H. Cormen dkk. (2022), Introduction to Algorithms Ed. 4, §15.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai dua antrean pada masukan yang belum terurut, yang langsung merusak invarian monotonisitas Q2.</p>
</details>
<details>
<summary><h3>D. Penanganan Kasus Seri (Tie-Breaking) dan Kode Huffman Bervariansi Minimum</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penanganan Kasus Seri (Tie-Breaking) dan Kode Huffman Bervariansi Minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih aturan tie-breaking untuk menghasilkan pohon Huffman bervariansi panjang minimum dan l_max terkecil.</p>
<h4>Poin bahasan</h4>
<ul><li>Bobot seri dapat menghasilkan tinggi pohon maksimum l_max berbeda walau L identik</li><li>Minimum-Variance Huffman: prioritaskan daun atau simpul berkedalaman subpohon lebih kecil saat bobot sama</li><li>Manfaat l_max kecil: tabel dekoder ringkas dan risiko overflow panjang berkurang</li><li>Kunci pembanding ganda pada min-heap: (bobot, kedalaman_subpohon)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat dua simpul memiliki bobot sama, memprioritaskan daun (atau simpul dengan kedalaman subpohon terkecil) menghasilkan pohon Huffman bervariansi minimum dengan panjang maksimum l_max terkecil, tanpa mengubah panjang rata-rata L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pakai pasangan kunci (bobot, tinggi_subpohon) pada min-heap atau dua antrean. 2. Saat bobot seri, pilih simpul dengan tinggi_subpohon lebih kecil agar simpul gabungan tidak terdorong makin dalam.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk P = [0,40; 0,20; 0,20; 0,10; 0,10]: setelah D+E=0,20, menggabungkan B+C=0,40 lebih dulu (keduanya daun) lalu DE+A=0,60 menghasilkan panjang [2, 2, 2, 3, 3] (l_max = 3). Menggabungkan DE dengan B lalu C memberi [1, 3, 2, 4, 4] (l_max = 4). Keduanya L = 2,200 bit, tetapi variansi [2,2,2,3,3] jauh lebih kecil. Latihan: Hitung variansi Σ p_i (l_i - L)² untuk [2, 2, 2, 3, 3] vs [1, 3, 2, 4, 4] pada distribusi di atas.</p>
<h4>Batas Cakupan</h4>
<p>Membahas tie-breaking konstruksi pohon; batas keras L_max dibahas lewat Package-Merge di Bab 5.D.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan penyimpanan vektor panjang (5.A) dan pembatasan panjang (5.D). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2.1; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira tie-breaking tak berdampak praktis, padahal l_max memengaruhi ukuran buffer bit dekoder.</p>
</details>
<details>
<summary><h3>E. Pembuktian Optimalitas Huffman: Sifat Pilihan Rakus dan Substruktur Optimal</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pembuktian Optimalitas Huffman: Sifat Pilihan Rakus dan Substruktur Optimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kebenaran algoritma Huffman melalui argumen pertukaran (exchange argument) dan induksi.</p>
<h4>Poin bahasan</h4>
<ul><li>Lema Pilihan Rakus: ada pohon optimal di mana dua simbol terkecil bersaudara di kedalaman maksimum</li><li>Argumen pertukaran: menukar daun terdalam dengan dua simbol terkecil tidak memperbesar biaya B(T)</li><li>Lema Substruktur Optimal: B(T) = B(T') + x.freq + y.freq</li><li>Induksi atas jumlah simbol n</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan biaya pohon B(T) = Σ c.freq · d_T(c), Lema Pilihan Rakus menjamin ada pohon optimal yang menempatkan dua simbol terkecil x, y sebagai saudara terdalam. Lema Substruktur Optimal mereduksi masalah ke n - 1 simbol lewat B(T) = B(T') + x.freq + y.freq.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil pohon optimal T dan dua saudara terdalam b, c. 2. Tukar x↔b dan y↔c; selisih biaya (b.freq - x.freq)(d(b) - d(x)) ≥ 0 sehingga T_tukar tetap optimal. 3. Gabungkan x, y menjadi daun induk z dan terapkan induksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika T menempatkan A(40) di kedalaman 3 dan E(10) di kedalaman 1, kontribusinya 40(3)+10(1)=130. Menukar keduanya memberi 40(1)+10(3)=70, menghemat (40-10)(3-1)=60 satuan biaya. Latihan: Tunjukkan penghematan biaya bila dua simbol berfrekuensi 25 dan 10 ditukar dari kedalaman 4 dan 1.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pembuktian induktif biner; kasus q-ary memerlukan simbol semu (5.E).</p>
<h4>Keterkaitan</h4>
<p>Memberikan jaminan teoretis kode prefix sebelum dibandingkan dengan pengkodean aritmetik (Bab 7.E). Rujukan: Thomas H. Cormen dkk. (2022), Introduction to Algorithms Ed. 4, §15.3; Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira optimalitas ini berlaku otomatis saat panjang maksimum l_i dibatasi secara paksa (mis. ≤ 15 bit).</p>
</details>
<details>
<summary><h3>F. Penalti Redundansi Huffman pada Simbol Dominan dan Pengkodean Blok (Extended Huffman)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penalti Redundansi Huffman pada Simbol Dominan dan Pengkodean Blok (Extended Huffman).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi ketakefisienan Huffman pada p_max &gt; 0,5 dan mengatasinya dengan pengkodean blok.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas Gallager (1978): redundansi R &lt; p_max + 0,0861 jika p_max ≥ 0,5</li><li>Penyebab: setiap kata kode minimal 1 bit walau p_max = 0,95</li><li>Extended Huffman: kelompokkan m simbol menjadi |A|^m blok</li><li>Ledakan ukuran tabel |A|^m sebagai batas praktis dibanding kode aritmetik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena setiap kata kode prefix biner ≥ 1 bit, L_Huffman ≥ 1. Dengan pengkodean blok m simbol (Extended Huffman), rata-rata per simbol L_m / m memenuhi H ≤ L_m / m &lt; H + 1/m, dengan ukuran alfabet tumbuh eksponensial |A|^m.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika p_max &gt; 0,5 dan celah L - H besar, bentuk blok A^m berpeluang p(s_1)...p(s_m). 2. Jalankan Huffman pada |A|^m blok dan hitung L_m / m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk P(0)=0,9, P(1)=0,1 (patokan H ≈ 0,469 bit/simbol): L_1 = 1,000 bit/simbol. Untuk blok m = 2 ({00:0,81; 01:0,09; 10:0,09; 11:0,01}), Huffman memberi panjang [1, 2, 3, 3] → L_2 = 1,290 bit/2 simbol atau L_2 / 2 = 0,645 bit/simbol. Untuk m = 3, turun ke 0,533 bit/simbol. Latihan: Hitung L_2 / 2 untuk sumber biner P(0) = 0,8 dan P(1) = 0,2.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan sumber i.i.d.; pemodelan Markov tidak dibahas (lihat Buku 17).</p>
<h4>Keterkaitan</h4>
<p>Menjadi transisi langsung menuju pengkodean aritmetik (Bab 7) yang bebas ledakan tabel |A|^m. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2.4; Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.4.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba Extended Huffman m = 8 pada alfabet 256 byte yang membutuhkan 256^8 entri tabel.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Kode Huffman Kanonik, Terbatas-Panjang, dan Non-Biner</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Huffman kanonik untuk header ringkas dan dekode cepat, algoritma Package-Merge untuk batas panjang L_max, serta Huffman q-ary.</p>
<details>
<summary><h3>A. Masalah Penyimpanan Pohon Eksplisit dan Representasi Panjang Kata Kode</h3></summary>
<p><strong>Catatan:</strong> Fokus: Masalah Penyimpanan Pohon Eksplisit dan Representasi Panjang Kata Kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung penghematan header saat pohon Huffman eksplisit digantikan oleh vektor panjang kata kode.</p>
<h4>Poin bahasan</h4>
<ul><li>Pohon eksplisit 256 simbol memakan ~2n - 1 bit struktur + n byte label (~320 byte)</li><li>Vektor panjang l_1..l_256 hanya memakai 4 bit/simbol = 128 byte</li><li>Kompresi lanjutan vektor panjang memakai RLE (seperti di Deflate)</li><li>Syarat kanonik: rekonstruksi pohon tunggal dari vektor panjang saja</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Mengirim vektor panjang kata kode l(s) untuk setiap simbol dalam urutan alfabet menghilangkan kebutuhan menyimpan struktur cabang pohon secara eksplisit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Bandingkan (2n - 1) + n·ceil(log2 n) bit pohon eksplisit vs n·ceil(log2(l_max+1)) bit vektor panjang. 2. Sepakati aturan penomoran kanonik di kedua sisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 256 dan l_max = 15 (4 bit): pohon eksplisit butuh 511 + 2.048 = 2.559 bit (320 byte), sedangkan vektor panjang butuh 256 × 4 = 1.024 bit (128 byte), hemat 192 byte per blok. Latihan: Jika hanya 64 simbol aktif dari 256 (l_max = 12), bandingkan ukuran vektor panjang penuh 4-bit vs daftar pasangan (indeks 8-bit, panjang 4-bit).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada representasi vektor panjang; RLE khusus Deflate dibahas di Bab 12.C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi motivasi langsung bagi konstruksi kanonik di Subbab 5.B. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.9; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim vektor panjang saja tanpa menyepakati konvensi urutan leksikografis kanonik.</p>
</details>
<details>
<summary><h3>B. Konstruksi Kode Huffman Kanonik dari Vektor Panjang</h3></summary>
<p><strong>Catatan:</strong> Fokus: Konstruksi Kode Huffman Kanonik dari Vektor Panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi vektor panjang kata kode menjadi tabel kode Huffman kanonik secara deterministik.</p>
<h4>Poin bahasan</h4>
<ul><li>Aturan kanonik: panjang menaik, lalu urutan simbol alfabetis</li><li>Penghitungan bl_count[l]: jumlah kata kode berpanjang l</li><li>Rumus awal blok panjang: next_code[l] = (next_code[l - 1] + bl_count[l - 1]) &lt;&lt; 1</li><li>Kata kode berpanjang sama bertambah 1 secara berurutan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kode Huffman kanonik menetapkan bilangan bulat berlebar l(s) bit melalui next_code[l] = (next_code[l-1] + bl_count[l-1]) &lt;&lt; 1, lalu memberi simbol berurutan alfabetis nilai next_code[l(s)] yang dinaikkan 1 tiap pemakaian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung bl_count[1..l_max]. 2. Hitung next_code[1..l_max] dengan pergeseran kiri 1 bit. 3. Iterasi simbol sesuai urutan alfabet: jika l(s) &gt; 0, tetapkan next_code[l(s)] dan inkremen +1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk {A, B, C, D} berpanjang [2, 1, 3, 3] (K = 1): bl_count[1]=1 (B), bl_count[2]=1 (A), bl_count[3]=2 (C, D). Didapat next_code[1]=0 ('0'), next_code[2]=(0+1)&lt;&lt;1=2 ('10'), next_code[3]=(2+1)&lt;&lt;1=6 ('110'). Hasil: A='10', B='0', C='110', D='111'. Latihan: Bangun kode kanonik untuk {P, Q, R, S} berpanjang [3, 1, 3, 2].</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada algoritma kanonik standar RFC 1951.</p>
<h4>Keterkaitan</h4>
<p>Dipakai pada Deflate (Bab 12) dan dekoder FirstCode (5.C). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.9 &amp; §6.25; Thomas H. Cormen dkk. (2022), Introduction to Algorithms Ed. 4, §15.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengurutkan simbol berdasarkan frekuensi alih-alih urutan alfabet sebelum menetapkan kode kanonik.</p>
</details>
<details>
<summary><h3>C. Dekode Cepat Huffman Kanonik Menggunakan Tabel Pencarian dan FirstCode</h3></summary>
<p><strong>Catatan:</strong> Fokus: Dekode Cepat Huffman Kanonik Menggunakan Tabel Pencarian dan FirstCode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan algoritma dekode kanonik berbasis FirstCode[l] tanpa penelusuran pohon berpointer.</p>
<h4>Poin bahasan</h4>
<ul><li>Semua kata kode berpanjang l merupakan bilangan bulat berurutan rapat</li><li>Tiga larik ringkas: FirstCode[l], NumCodes[l], FirstSymbolIndex[l]</li><li>Uji kecocokan dalam O(1) per panjang bit</li><li>Percepatan lanjutan lewat tabel pencarian langsung k-bit</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada kode kanonik, prefiks v sepanjang l bit merupakan kata kode sah jika v &lt; FirstCode[l] + NumCodes[l], dengan indeks simbolnya FirstSymbolIndex[l] + (v - FirstCode[l]).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Mulai len = 1, code = ambil_1_bit(). 2. Selama code ≥ FirstCode[len] + NumCodes[len]: code = (code &lt;&lt; 1) | ambil_1_bit(); len += 1. 3. Ambil Symbols[FirstSymbolIndex[len] + code - FirstCode[len]].</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan B='0', A='10', C='110', D='111': FirstCode=[0,2,6], NumCodes=[1,1,2], FirstSym=[0,1,2], Symbols=[B,A,C,D]. Aliran '1100': len=1, code=1 ≥ 1; len=2, code=3 ≥ 3; len=3, code=6 &lt; 8 → indeks 2 + (6-6) = 'C'. Bit '0' berikut memberi 'B'. Latihan: Dekode aliran '101110' memakai tabel yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Membahas mekanisme FirstCode murni; tabel dua-tingkat cepat dibahas di Bab 17.A.</p>
<h4>Keterkaitan</h4>
<p>Menjadi inti dekoder zlib/Deflate (Bab 12) dan PNG (Bab 13). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.9; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2.2.</p>
<h4>Kesalahan umum</h4>
<p>Salah arah penggeseran bit (LSB vs MSB) saat membaca bit ke variabel code.</p>
</details>
<details>
<summary><h3>D. Kode Huffman Terbatas-Panjang (Package-Merge) untuk Format Standar</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kode Huffman Terbatas-Panjang (Package-Merge) untuk Format Standar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun kode prefix optimal dengan batas panjang maksimum L_max memakai algoritma Package-Merge.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas keras format standar: L_max = 15 (Deflate) dan L_max = 16 (JPEG)</li><li>Pemotongan pohon naif merusak ketaksamaan Kraft</li><li>Package-Merge (Larmore &amp; Hirschberg 1990): reduksi ke Coin Collector</li><li>Kompleksitas O(n · L_max) dengan jaminan optimalitas eksak</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Length-Limited Huffman meminimalkan Σ p_i l_i dengan syarat l_i ≤ L_max (layak ↔ n ≤ 2^(L_max)). Package-Merge memasangkan item termurah dari tingkat L_max ke atas dan mengambil 2n - 2 item pertama di tingkat akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan n ≤ 2^(L_max) dan urutkan n simbol menaik. 2. Ulangi L_max kali: pasangkan item bersebelahan dari daftar sebelumnya menjadi paket, lalu merge terurut dengan daftar simbol dasar. 3. Ambil 2n - 2 item pertama; panjang l_i = jumlah kemunculan simbol i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk [1, 1, 2, 4] dengan L_max = 2 (butuh 2(4)-2 = 6 item): Tingkat 1 = [1, 1, 2, 4]. Pasangkan (1+1)=2, (2+4)=6; merge dengan [1,1,2,4] → Tingkat 2 = [1, 1, pkg(1,1)=2, 2, 4, pkg(2,4)=6]. Ambil 6 item: tiap simbol muncul tepat 2 kali → panjang [2, 2, 2, 2] (K=1, optimal untuk L_max=2!). Latihan: Uji kelayakan 5 simbol [1, 1, 1, 2, 5] untuk L_max = 3 dan cari panjangnya dengan Package-Merge.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada algoritma Package-Merge eksak.</p>
<h4>Keterkaitan</h4>
<p>Menjamin batas 15-bit pada Deflate (Bab 12.A) dan proyek akhir (18.B). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.10; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Memotong paksa kata kode &gt; 15 bit tanpa menyeimbangkan ulang pohon, yang memicu benturan prefiks.</p>
</details>
<details>
<summary><h3>E. Kode Huffman q-ary (Non-Biner) dan Simbol Semu (Dummy Symbols)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kode Huffman q-ary (Non-Biner) dan Simbol Semu (Dummy Symbols).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonstruksi kode Huffman D-ary (D ≥ 3) beserta jumlah simbol semu berpeluang nol yang diperlukan.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap penggabungan D-ary menyusutkan simpul aktif sebanyak D - 1</li><li>Syarat pohon D-ary penuh: (n - 1) mod (D - 1) = 0</li><li>Jumlah simbol semu k = (D - 1 - ((n - 1) mod (D - 1))) mod (D - 1)</li><li>Simbol semu hanya boleh digabung pada langkah pertama</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk alfabet D-ary dan n simbol, tambahkan k = (D - 1 - ((n - 1) mod (D - 1))) mod (D - 1) simbol semu berbobot 0 sebelum penggabungan pertama agar (n + k - 1) habis dibagi (D - 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung k dari sisa pembagian (n - 1) oleh (D - 1). 2. Tambahkan k daun berbobot 0. 3. Gabungkan D simpul terkecil secara berulang hingga tersisa 1 akar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 6 simbol [0,30; 0,25; 0,15; 0,12; 0,10; 0,08] dengan D = 3: (6-1) mod 2 = 1 → perlu k = 1 simbol semu (0,00). Langkah 1: gabung (0,00; 0,08; 0,10)=0,18. Langkah 2: gabung (0,12; 0,15; 0,18)=0,45. Langkah 3: gabung (0,25; 0,30; 0,45)=1,00. Panjang [1, 1, 2, 2, 3, 3] (simbol semu juga di kedalaman 3), L_3 = 1,63 trit/simbol. Latihan: Tentukan k untuk n = 10, D = 4 lalu bangun pohonnya untuk [0,20; 0,15; 0,12; 0,10; 0,10; 0,09; 0,08; 0,07; 0,05; 0,04].</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada kode simbol D-ary; modulasi kanal fisik tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi algoritma Bab 4 ke basis D-ary dan ketaksamaan Kraft Bab 2.C. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.3; Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Menambahkan simbol semu di penggabungan akhir alih-alih langkah pertama, yang menaruh daun kosong di kedalaman 1.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Kode Huffman Adaptif dan Varian Terstruktur (Golomb, Rice, Tunstall)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas Huffman satu-lintasan (FGK dan Vitter) dengan sifat saudara, serta kode terstruktur Golomb, Rice, dan Tunstall.</p>
<details>
<summary><h3>A. Motivasi Pengkodean Satu-Lintasan dan Pemeliharaan Sifat Saudara (Sibling Property)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Motivasi Pengkodean Satu-Lintasan dan Pemeliharaan Sifat Saudara (Sibling Property).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan syarat perlu dan cukup pohon Huffman dinamis melalui sifat saudara Gallager.</p>
<h4>Poin bahasan</h4>
<ul><li>Pengkodean satu-lintasan (streaming) tanpa mengirim tabel header</li><li>Penomoran implisit kanan-ke-kiri, bawah-ke-atas (daun terdalam = 1, akar = 2n - 1)</li><li>Sifat Saudara: bobot tak-menurun menurut nomor dan tiap pasangan (2k-1, 2k) bersaudara</li><li>Teorema Gallager: pohon adalah Huffman ↔ memenuhi sifat saudara</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pohon biner penuh memenuhi Sifat Saudara jika simpul-simpulnya dapat dinomori 1..2n-1 sehingga w(1) ≤ ... ≤ w(2n-1) dan setiap pasangan (2k-1, 2k) merupakan saudara kandung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Beri nomor simpul bawah-atas, kanan-kiri. 2. Periksa invarian bobot tak-menurun. 3. Sebelum menaikkan bobot simpul p, tukar p dengan simpul bernomor tertinggi di blok bobot yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon {A:2, B:1, C:1}: #1=C(1), #2=B(1), #3=BC(2), #4=A(2), #5=akar(4). Bobot [1,1,2,2,4] tak-menurun dan (#1,#2), (#3,#4) bersaudara. Saat C muncul lagi, #1 bertukar dulu dengan #2 sebelum bobotnya naik ke 2. Latihan: Uji sifat saudara pada pohon #1=D(1), #2=C(2), #3=B(2), #4=CD(3), #5=A(3), #6=BCD(5), #7=akar(8).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada invarian Gallager sebagai landasan FGK dan Vitter.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mesin konseptual di balik FGK (6.B) dan Vitter (6.C). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.4; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.11.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan bobot simpul sebelum menukarnya ke kepala blok bobot sama, yang merusak urutan bobot.</p>
</details>
<details>
<summary><h3>B. Algoritma FGK (Faller-Gallager-Knuth) dan Pembaruan Pohon Dinamis</h3></summary>
<p><strong>Catatan:</strong> Fokus: Algoritma FGK (Faller-Gallager-Knuth) dan Pembaruan Pohon Dinamis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melacak prosedur enkoder dan dekoder Huffman adaptif FGK menggunakan simpul NYT.</p>
<h4>Poin bahasan</h4>
<ul><li>Simpul NYT (Not Yet Transmitted) berbobot 0 untuk simbol baru</li><li>Simbol baru disandikan sebagai path(NYT) + kode tetap simbol</li><li>Prosedur UPDATE(p): tukar dengan kepala blok bobot sama, naikkan bobot, naik ke induk</li><li>Sinkronisasi: enkoder dan dekoder memanggil UPDATE sesudah simbol diproses</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>FGK memulai pohon dari satu simpul NYT(0). Simbol baru memecah NYT menjadi NYT baru(0) dan daun simbol(0), lalu UPDATE menukar tiap simpul dengan pemimpin blok bobotnya sebelum menaikkan bobot menuju akar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jika simbol s baru: kirim path(NYT) + kode tetap(s), pecah NYT. 2. Jika s ada: kirim path(s). 3. Jalankan UPDATE(daun_s): tukar dengan q bernomor tertinggi berbobot sama (bila q bukan induk), inkremen bobot, naik ke parent.</p>
<h4>Contoh &amp; latihan</h4>
<p>Alfabet {a=00, b=01, c=10}, masukan 'ab': (1) 'a' baru → kirim '' + '00', pecah NYT jadi NYT(0) &amp; a(1), akar(1); (2) 'b' baru → kirim path(NYT)='0' + '01', pecah NYT jadi NYT(0) &amp; b(1), induk(1), akar(2). Total keluaran = '00001'. Latihan: Lanjutkan pelacakan FGK jika simbol ke-3 adalah 'a'.</p>
<h4>Batas Cakupan</h4>
<p>Membahas mekanisme FGK klasik tanpa optimasi penghitungan Vitter.</p>
<h4>Keterkaitan</h4>
<p>Disempurnakan oleh algoritma Vitter (6.C) dan dibandingkan dengan aritmetik adaptif (9.A). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.4.1; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.11.</p>
<h4>Kesalahan umum</h4>
<p>Menukar simpul p dengan induknya sendiri saat keduanya berbobot sama.</p>
</details>
<details>
<summary><h3>C. Algoritma Vitter dan Minimisasi Jumlah Pergeseran Node</h3></summary>
<p><strong>Catatan:</strong> Fokus: Algoritma Vitter dan Minimisasi Jumlah Pergeseran Node.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan aturan penomoran dan operasi SlideAndIncrement pada algoritma Vitter dari FGK.</p>
<h4>Poin bahasan</h4>
<ul><li>Kelemahan FGK: panjang keluaran bisa melebihi kode statis hingga ~2 bit/simbol</li><li>Invarian Vitter: pada bobot sama, semua daun bernomor lebih kecil dari simpul internal</li><li>Operasi SlideAndIncrement menggeser blok secara berantai</li><li>Batas Vitter (1987): keluaran adaptif ≤ statis + 1 bit per simbol</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma Vitter memisahkan blok daun dan simpul internal pada setiap bobot serta menggeser simpul secara berantai (SlideAndIncrement), menjamin biaya paling banyak +1 bit/simbol di atas pohon Huffman statis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jaga blok terpisah untuk daun dan simpul internal per bobot. 2. Saat bobot daun naik, geser melewati simpul internal berbobot sama, naikkan bobot, lalu naik ke induk lama. 3. Saat bobot internal naik, geser melewati daun berbobot w+1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika pesan N simbol butuh B_statis bit pada Huffman statis (tanpa header), algoritma Vitter menjamin ukuran bit adaptifnya ≤ B_statis + N bit (di luar kode tetap pertama kali simbol muncul) dan pohon tetap lebih seimbang daripada FGK. Latihan: Jelaskan perbedaan aturan urutan simpul berbobot sama pada Vitter vs FGK ketika ada daun dan simpul internal berbobot 4.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada invarian penomoran dan jaminan batas atas Vitter.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan Huffman adaptif sebelum beralih ke Golomb/Rice/Tunstall (6.D–6.E). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.4.2; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.12.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Huffman adaptif lebih cepat dari dua-lintasan; pembaruan pohon per simbol jauh lebih lambat dari dekode tabel kanonik.</p>
</details>
<details>
<summary><h3>D. Kode Golomb dan Kode Rice untuk Distribusi Geometrik dan Sisa Prediksi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kode Golomb dan Kode Rice untuk Distribusi Geometrik dan Sisa Prediksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun dan mendekode kode Golomb parameter m serta kode Rice (m = 2^k) untuk bilangan bulat n ≥ 0.</p>
<h4>Poin bahasan</h4>
<ul><li>Optimal untuk distribusi geometrik P(n) = (1 - p) p^n</li><li>Pembagian: q = floor(n / m) dalam unary (q buah '1' + '0') dan sisa r = n mod m</li><li>Biner terpotong untuk r pada Golomb umum</li><li>Kode Rice (m = 2^k): r selalu k bit langsung tanpa pembagian</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kode Golomb G_m(n) menyandikan kuosien q = floor(n / m) secara unary (q bit '1' + '0') dan sisa r = n mod m dalam biner terpotong sepanjang (b-1) bit jika r &lt; 2^b - m atau b bit untuk (r + 2^b - m) jika r ≥ 2^b - m (b = ceil(log2 m)). Bila m = 2^k, itu disebut kode Rice.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung q = n // m dan r = n % m. 2. Tulis q bit '1' + '0'. 3. Untuk Rice (m=2^k), tulis r dalam k bit; untuk Golomb umum, pakai b = ceil(log2 m) dan ambang c = 2^b - m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 11, Golomb m = 5: q = 2 ('110'), r = 1. Karena b = 3, c = 8 - 5 = 3, dan r = 1 &lt; 3, tulis r dalam 2 bit ('01') → G_5(11) = '11001'. Untuk Rice m = 4 (k = 2): q = 2 ('110'), r = 3 ('11') → Rice_4(11) = '11011'. Latihan: Kodekan n = 9 dengan Golomb m = 3 dan Rice m = 4 (k = 2).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada bilangan bulat tak-negatif; pemetaan ZigZag untuk bilangan bertanda dipakai di FLAC/JPEG-LS.</p>
<h4>Keterkaitan</h4>
<p>Dipakai pada audio FLAC, citra JPEG-LS, dan inspirasi Exp-Golomb di H.264 (Bab 9.B &amp; 14). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.5–§3.6; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai k bit tetap pada nilai m yang bukan pangkat dua, yang memboroskan bit atau merusak dekodabilitas.</p>
</details>
<details>
<summary><h3>E. Kode Tunstall (Panjang-Variabel ke Panjang-Tetap) dan Aplikasi Penyandian Blok</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kode Tunstall (Panjang-Variabel ke Panjang-Tetap) dan Aplikasi Penyandian Blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun pohon pengurai Tunstall yang memetakan string masukan berpanjang variabel ke indeks tetap k-bit.</p>
<h4>Poin bahasan</h4>
<ul><li>Paradigma variable-to-fixed: bebas propagasi galat antar-kata kode tetap</li><li>Algoritma Tunstall: pecah daun berpeluang maksimum menjadi n anak secara berulang</li><li>Jumlah ekspansi maksimum M = floor((2^k - n) / (n - 1))</li><li>Penomoran daun akhir dalam k bit</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk alfabet ukuran n dan lebar kode tetap k bit, algoritma Tunstall memulai dengan n daun lalu melakukan hingga M = floor((2^k - n)/(n - 1)) ekspansi dengan selalu memecah daun berpeluang tertinggi menjadi n anak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung M = floor((2^k - n)/(n - 1)). 2. Mulai dengan n daun awal. 3. Ulangi M kali: pilih daun berpeluang terbesar dan jadikan induk dengan n anak. 4. Beri indeks 0..jumlah_daun-1 dalam k bit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk {A:0,8; B:0,2} (n = 2) dan k = 2 bit: M = (4-2)/1 = 2 ekspansi. Awal {A:0,8; B:0,2} → pecah A: {AA:0,64; AB:0,16; B:0,20} → pecah AA: {AAA:0,512; AAB:0,128; AB:0,160; B:0,200}. Kode: AAA='00', AAB='01', AB='10', B='11'. Rata-rata simbol/kata = 2,44 → 2 / 2,44 = 0,820 bit/simbol! Latihan: Lakukan 1 ekspansi Tunstall lagi (k = 3 bit, 5 daun) untuk {A:0,8; B:0,2} dan hitung rasio bit/simbolnya.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pengurai Tunstall untuk sumber i.i.d.; kamus adaptif dibahas di Bab 10–11.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi kode prefix variable-to-fixed sebelum masuk ke stream codes (Bab 7). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.7; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.14.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa jumlah daun tepat 2^k ketika n &gt; 2 padahal kelipatan daun hanya bertambah n - 1 setiap ekspansi.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Dasar Pengkodean Aritmetik (Arithmetic Coding)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pergeseran ke pengkodean aliran berbasis penyempitan subinterval pada [0, 1), penentuan tag biner terpendek, dan dekode berbasis CDF.</p>
<details>
<summary><h3>A. Keterbatasan Kode Simbol-per-Simbol dan Gagasan Subinterval [0, 1)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Keterbatasan Kode Simbol-per-Simbol dan Gagasan Subinterval [0, 1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa pengkodean aritmetik memetakan keseluruhan barisan simbol ke satu subinterval di dalam [0, 1).</p>
<h4>Poin bahasan</h4>
<ul><li>Penalti pembulatan minimal 1 bit/simbol pada kode Huffman</li><li>Representasi pesan s_1...s_N sebagai satu pecahan di [0, 1)</li><li>Partisi rekursif [0, 1) proporsional terhadap peluang simbol</li><li>Lebar interval akhir sama dengan peluang gabungan P(s_1, ..., s_N)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengkodean aritmetik merepresentasikan seluruh barisan masukan (s_1, ..., s_N) sebagai satu subinterval setengah-terbuka [low_N, high_N) ⊂ [0, 1) dengan lebar high_N - low_N = Π_{t=1}^N P(s_t | konteks_t).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Mulai dari [0, 1). 2. Bagi interval saat ini sebanding dengan P(s) untuk tiap s ∈ A. 3. Pilih subinterval milik s_t sebagai interval baru [low_t, high_t). 4. Ulangi hingga pesan selesai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada {A:0,8; B:0,2} dan pesan 'AAB': awal [0; 1) → 'A': [0; 0,8) → 'A': [0; 0,64) → 'B' (20% teratas dari [0; 0,64)): low = 0,64(0,8) = 0,512; high = 0,64. Interval akhir = [0,512; 0,640) berlebar 0,128 = 0,8×0,8×0,2! Latihan: Tentukan [low_3, high_3) untuk pesan 'ABA' pada distribusi yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan bilangan riil ideal terlebih dahulu sebelum aritmetika integer di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menjawab masalah redundansi Huffman (Bab 4.F) dan memperluas Shannon-Fano-Elias (Bab 3.E). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.2–§4.3; David J. C. MacKay (2003), Information Theory, Inference, and Learning Algorithms, §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai interval tertutup [low, high] alih-alih setengah-terbuka [low, high), yang menumpuk batas antar-simbol.</p>
</details>
<details>
<summary><h3>B. Pemetaan Barisan Simbol ke Interval [low, high) Berbasis CDF</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pemetaan Barisan Simbol ke Interval [low, high) Berbasis CDF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung pembaruan batas low dan high secara berurutan memakai tabel distribusi kumulatif (CDF).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi CDF: F_low(s_i) = Σ_{j &lt; i} P(s_j) dan F_high(s_i) = F_low(s_i) + P(s_i)</li><li>Rumus pembaruan: range = high - low; high = low + range · F_high(s); low = low + range · F_low(s)</li><li>Wajib memperbarui high sebelum low agar nilai low lama terjaga</li><li>Sifat urutan leksikografis pada subinterval</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan batas kumulatif [F_low(s), F_high(s)), setiap langkah memperbarui range ← high - low; high ← low + range · F_high(s); low ← low + range · F_low(s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Susun tabel [F_low(s), F_high(s)). 2. Set low = 0, high = 1. 3. Untuk tiap simbol: hitung range = high - low; perbarui high dulu memakai low lama, lalu perbarui low.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada {a:[0;0,5), b:[0,5;0,8), c:[0,8;1,0)} untuk 'bca': (1) 'b' → [0,5; 0,8); (2) 'c' (range=0,3) → [0,5+0,24; 0,5+0,30) = [0,74; 0,80); (3) 'a' (range=0,06) → [0,74; 0,77). Lebar = 0,03 = 0,3×0,2×0,5. Latihan: Hitung [low, high) untuk pesan 'cab' dengan tabel yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada CDF statis; pembaruan dinamis dibahas di Bab 9.A.</p>
<h4>Keterkaitan</h4>
<p>Menjadi rumus inti yang diterjemahkan ke aritmetika integer di Bab 8.B. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.3; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.2.</p>
<h4>Kesalahan umum</h4>
<p>Menimpa low terlebih dahulu sebelum menghitung high = low + range · F_high(s).</p>
</details>
<details>
<summary><h3>C. Ketunggalan Interval dan Penentuan Panjang Bit Terpendek pada Interval</h3></summary>
<p><strong>Catatan:</strong> Fokus: Ketunggalan Interval dan Penentuan Panjang Bit Terpendek pada Interval.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih pecahan diadik p / 2^k terpendek di dalam [low_N, high_N) dan membuktikan batas panjang bitnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Kriteria tag valid: interval diadik [m/2^k, (m+1)/2^k) ⊆ [low, high)</li><li>Jaminan prefix-free antar-pesan berpanjang sama</li><li>Batas atas panjang bit: k ≤ ceil(-log2(high - low)) + 1</li><li>Konvergensi laju bit per simbol ke batas optimal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk interval akhir berlebar Δ = high - low, terdapat pecahan diadik k-bit [m/2^k, (m+1)/2^k) ⊆ [low, high) dengan k ≤ ceil(-log2 Δ) + 1. Representasi biner m menjadi kata kode pesan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung Δ = high - low dan k_maks = ceil(-log2 Δ) + 1. 2. Cari k terkecil dan bilangan bulat m dengan low ≤ m/2^k dan (m+1)/2^k ≤ high. 3. Tulis m dalam k bit biner.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk [0,74; 0,77) dari 'bca' (Δ = 0,03): pada k = 6 (1/64 = 0,015625), m = 48 memberi [48/64, 49/64) = [0,75; 0,765625) ⊆ [0,74; 0,77), sehingga cukup 6 bit '110000' (tag = 0,75). Latihan: Cari pecahan diadik terpendek [m/2^k, (m+1)/2^k) yang termuat penuh di dalam [0,512; 0,640) dari pesan 'AAB'.</p>
<h4>Batas Cakupan</h4>
<p>Membatasi bahasan pada penentuan tag akhir; pengeluaran bit bertahap dibahas di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Membuktikan keefisienan pengkodean aritmetik dibanding kode blok (Bab 4.F). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.3–§4.4; Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §5.9.</p>
<h4>Kesalahan umum</h4>
<p>Mengambil titik sembarang di [low, high) tanpa memastikan seluruh subinterval pembulatannya termuat di dalam [low, high).</p>
</details>
<details>
<summary><h3>D. Prosedur Dekode Berbasis Perbandingan Nilai Tag terhadap CDF</h3></summary>
<p><strong>Catatan:</strong> Fokus: Prosedur Dekode Berbasis Perbandingan Nilai Tag terhadap CDF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendekode nilai tag t ∈ [0, 1) kembali menjadi barisan simbol asli secara deterministik.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencarian simbol: F_low(s) ≤ (t - low)/(high - low) &lt; F_high(s)</li><li>Pembaruan [low, high) dekoder persis mengikuti enkoder</li><li>Syarat terminasi: panjang pesan N atau simbol EOF khusus</li><li>Ekuivalensi dengan pencarian biner pada tabel CDF</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dekoder memulai [low, high) = [0, 1). Pada tiap langkah, ia menghitung u = (t - low)/(high - low), memilih s dengan F_low(s) ≤ u &lt; F_high(s), mengeluarkan s, dan memperbarui [low, high).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Set low = 0, high = 1. 2. Hitung u = (tag - low)/(high - low). 3. Temukan s dengan F_low(s) ≤ u &lt; F_high(s). 4. Keluarkan s, perbarui [low, high), ulangi N kali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dekode t = 0,75 (N = 3) pada {a:[0;0,5), b:[0,5;0,8), c:[0,8;1,0)}: (1) u=0,75 → 'b', [0,5;0,8); (2) u=(0,75-0,5)/0,3=0,833 → 'c', [0,74;0,80); (3) u=(0,75-0,74)/0,06=0,167 → 'a'. Keluaran: 'bca'. Latihan: Dekode tag t = 0,5625 dengan N = 3 pada model {A:0,8; B:0,2}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas dekode tag pecahan tunggal; dekode streaming integer dibahas di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 7.B dan menjadi acuan uji kebenaran Bab 8. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.3; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.2.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan batas setengah-terbuka (≤ u &lt;) sehingga nilai tepat di perbatasan terpetakan ke simbol yang salah.</p>
</details>
<details>
<summary><h3>E. Mengapa Pengkodean Aritmetik Melampaui Efisiensi Huffman per Simbol</h3></summary>
<p><strong>Catatan:</strong> Fokus: Mengapa Pengkodean Aritmetik Melampaui Efisiensi Huffman per Simbol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan efisiensi laju bit pengkodean aritmetik terhadap Huffman tunggal dan Extended Huffman.</p>
<h4>Poin bahasan</h4>
<ul><li>Peluang pecahan menghasilkan panjang efektif tak-bulat per simbol</li><li>Overhead pembulatan ≤ 2 bit diamortisasi ke seluruh N simbol</li><li>Keunggulan dramatis pada distribusi biner sangat miring (P(0) = 0,95)</li><li>Kapan selisihnya tipis (alfabet besar, distribusi landai)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk barisan panjang N simbol berpatokan H(X), panjang per simbol aritmetik memenuhi H(X) ≤ L_aritmetik / N ≤ H(X) + 2/N, sehingga overhead ≤ 2 bit terbagi rata ke seluruh pesan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung L_Huffman tunggal. 2. Bandingkan dengan patokan H(X) dan H(X) + 2/N. 3. Hitung selisih total bit pada N simbol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada N = 1.000 simbol biner dengan P(0) = 0,95, P(1) = 0,05 (patokan H ≈ 0,2864 bit/simbol): Huffman tunggal memakan 1.000 bit, sedangkan aritmetik hanya ~289 bit — hemat 711 bit (71,1%)! Pada alfabet 256 byte yang landai, selisihnya sering &lt; 1%. Latihan: Untuk 500 simbol P(0)=0,9, P(1)=0,1 (H ≈ 0,469), bandingkan total bit Huffman tunggal, Extended Huffman m=2 (0,645 bit/simbol), dan aritmetik.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada perbandingan laju bit; kecepatan CPU dibahas di Bab 9.E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 4.F dan Bab 7.C serta memotivasi implementasi cepat di Bab 8–9. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.7; David J. C. MacKay (2003), Information Theory, Inference, and Learning Algorithms, §6.2–§6.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pengkodean aritmetik selalu jauh lebih hemat di semua data, padahal pada alfabet besar yang landai keuntungannya tipis.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Implementasi Pengkodean Aritmetik Integer dan Rescaling (E1, E2, E3)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan pengkodean aritmetik ke algoritma integer 16/32-bit lengkap dengan rescaling E1, E2, E3, flushing EOF, dan analisis latensi.</p>
<details>
<summary><h3>A. Kegagalan Titik Mengambang (Floating-Point Underflow) pada Pesan Panjang</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kegagalan Titik Mengambang (Floating-Point Underflow) pada Pesan Panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kapan presisi IEEE-754 double (53-bit mantissa) habis saat menyandikan pesan tanpa rescaling.</p>
<h4>Poin bahasan</h4>
<ul><li>Penyusutan eksponensial lebar interval Δ_t = Π P(s_i)</li><li>Batas mantissa IEEE-754 float64 (53 bit) dan float32 (24 bit)</li><li>Kolaps low == high saat Δ_t &lt; 2^(-53)</li><li>Ketakdeterminan pembulatan floating-point lintas arsitektur CPU</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Barisan N simbol menyusutkan lebar interval ke ~2^(-N·H). Pada float64 (53 bit mantissa), low dan high runtuh menjadi tak terbedakan setelah puluhan simbol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Taksir informasi kumulatif I = -Σ log2 P(s_i). 2. Bandingkan dengan bit mantissa M (24 atau 53). 3. Bila I &gt; M - log2|A|, interval runtuh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sumber seragam 16-simbol (4 bit/simbol) pada float64 (53 bit) runtuh pada simbol ke-14 karena 14 × 4 = 56 bit &gt; 53 bit. Latihan: Berapa jumlah simbol maksimum yang aman pada float32 (24 bit mantissa) untuk sumber 8-simbol seragam (3 bit/simbol)?</p>
<h4>Batas Cakupan</h4>
<p>Menunjukkan kegagalan floating-point sebagai alasan pemakaian register integer.</p>
<h4>Keterkaitan</h4>
<p>Menjadi motivasi langsung bagi arsitektur integer di Subbab 8.B–8.D. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.4; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Menguji prototipe floating-point pada string pendek lalu mengira algoritma siap untuk berkas nyata.</p>
</details>
<details>
<summary><h3>B. Aritmetika Integer Presisi Terbatas (16-bit / 32-bit) dan Lebar Interval</h3></summary>
<p><strong>Catatan:</strong> Fokus: Aritmetika Integer Presisi Terbatas (16-bit / 32-bit) dan Lebar Interval.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan interval integer [low, high] inklusif pada register B-bit serta batas frekuensi total T_max.</p>
<h4>Poin bahasan</h4>
<ul><li>Interval inklusif [low, high] dari 0 hingga 2^B - 1</li><li>Patokan: QUARTER = 2^(B-2), HALF = 2^(B-1), THREE_QUARTERS = 3·2^(B-2)</li><li>Pembaruan: rng = high - low + 1; high = low + (rng * cum_h)//T - 1; low = low + (rng * cum_l)//T</li><li>Syarat anti-kolaps: T ≤ 2^(B-2) dan perkalian 64-bit (untuk B = 32)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada register B-bit (B=16: Top=65535, HALF=32768, QUARTER=16384), interval [low, high] mewakili [low/2^B, (high+1)/2^B). Dengan T ≤ 2^(B-2), setiap simbol berfrekuensi ≥ 1 dijamin mendapat subinterval berlebar ≥ 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan B (16 atau 32) dan T ≤ 2^(B-2). 2. Hitung rng = (high - low) + 1. 3. Perbarui high dulu lalu low memakai pembagian integer lantai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk B = 16 ([0, 65535], rng=65536) dan {A:40, B:10} (T=50): menyandikan 'B' memberi high = 0 + (65536×50)//50 - 1 = 65535; low = 0 + (65536×40)//50 = 52428 → [52428, 65535]. Latihan: Hitung [low, high] baru pada langkah pertama untuk simbol 'A' pada konfigurasi yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konvensi interval tertutup [low, high] gaya Witten-Neal-Cleary 1987.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar rescaling E1, E2, E3 di Subbab 8.C–8.D. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.4.1; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa '+ 1' pada rng, lupa '- 1' pada high baru, atau memakai perkalian 32-bit yang meluap.</p>
</details>
<details>
<summary><h3>C. Rescaling E1 (Setengah Bawah) dan E2 (Setengah Atas) dengan Emisi Bit Langsung</h3></summary>
<p><strong>Catatan:</strong> Fokus: Rescaling E1 (Setengah Bawah) dan E2 (Setengah Atas) dengan Emisi Bit Langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melacak kondisi rescaling E1 dan E2 untuk mengeluarkan bit pasti dan menggandakan lebar interval.</p>
<h4>Poin bahasan</h4>
<ul><li>E1: high &lt; HALF → bit pasti '0'</li><li>E2: low ≥ HALF → bit pasti '1'</li><li>Operasi E1: tulis '0', low &lt;&lt;= 1, high = (high &lt;&lt; 1) | 1</li><li>Operasi E2: tulis '1', low = (low - HALF) &lt;&lt; 1, high = ((high - HALF) &lt;&lt; 1) | 1</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketika seluruh [low, high] berada di setengah bawah (high &lt; HALF, E1) atau setengah atas (low ≥ HALF, E2), bit terdepan sudah pasti dan digeser keluar sambil menggandakan lebar interval.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Loop: jika high &lt; HALF keluarkan 0 (+ pending) dan geser kiri; jika low &gt;= HALF keluarkan 1 (+ pending), kurangi HALF, dan geser kiri. 2. Berhenti bila E1, E2, dan E3 tidak terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada B=16 dengan [52428, 65535] (HALF=32768): low ≥ 32768 (E2) → tulis '1', [low, high] menjadi [39320, 65535]. E2 lagi → tulis '1', menjadi [13104, 65535]. Loop E1/E2 berhenti dan bit '11' sudah keluar! Latihan: Lakukan rescaling E1/E2 pada [2000, 15000] (B = 16) dan catat bit keluar serta interval akhirnya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada E1 dan E2; kasus straddle HALF (E3) dibahas di Subbab 8.D.</p>
<h4>Keterkaitan</h4>
<p>Menjalankan emisi bit streaming sebelum menangani underflow E3 di 8.D. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.4.1; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Menulis high = 2 * high tanpa '+ 1' saat rescaling, yang menyusutkan tepi atas interval.</p>
</details>
<details>
<summary><h3>D. Rescaling E3 (Underflow / Straddle) dan Penghitung Pending Bits (Follow Bits)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Rescaling E3 (Underflow / Straddle) dan Penghitung Pending Bits (Follow Bits).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menangani kondisi straddle E3 memakai pending_bits agar interval tidak pernah menyempit di bawah QUARTER.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah straddle: interval melintasi HALF (mis. [32767, 32768]) sehingga E1/E2 tak terpicu</li><li>Kondisi E3: low ≥ QUARTER dan high &lt; THREE_QUARTERS</li><li>Operasi E3: pending_bits += 1; kurangi QUARTER lalu geser kiri 1 bit</li><li>Pelepasan pending bits saat E1 ('0' + '1'*pending) atau E2 ('1' + '0'*pending)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat low ≥ QUARTER dan high &lt; THREE_QUARTERS (E3), interval terkurung di [0,25, 0,75). Enkoder menggeser interval di sekitar QUARTER dan menaikkan pending_bits, lalu memancarkan komplemennya begitu E1 atau E2 terpicu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pada loop rescaling: jika E3 berlaku, pending_bits += 1; low = (low - QUARTER) &lt;&lt; 1; high = ((high - QUARTER) &lt;&lt; 1) | 1. 2. Fungsi output_bit_plus_follow(b) menulis b lalu pending_bits buah (1 - b). 3. Dekoder juga menggeser `val = ((val - QUARTER) &lt;&lt; 1) | read_bit()`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada B=16 (Q1=16384, H=32768, Q3=49152), [28000, 35000] memicu E3: pending=1, [23232, 37233]. E3 lagi: pending=2, [13696, 41699]. Bila berikutnya terpicu E2 ('1'), keluaran menjadi '1' + '00' = '100'. Latihan: Lacak low, high, dan pending_bits untuk [20000, 45000] dengan B = 16.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada E3 Witten-Neal-Cleary; carry-propagation range coder tidak dibahas detail.</p>
<h4>Keterkaitan</h4>
<p>Menjamin lebar interval selalu &gt; QUARTER setelah loop rescaling selesai. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.4.1; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyertakan pergeseran E3 pada register `val` di sisi dekoder.</p>
</details>
<details>
<summary><h3>E. Terminasi Aliran Bit (Flushing), Simbol EOF, dan Sinkronisasi Dekoder</h3></summary>
<p><strong>Catatan:</strong> Fokus: Terminasi Aliran Bit (Flushing), Simbol EOF, dan Sinkronisasi Dekoder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang penutupan bitstream (flushing) dan sinkronisasi akhir pesan pada pengkode dan dekoder aritmetik.</p>
<h4>Poin bahasan</h4>
<ul><li>Tujuan flushing: memilih bit penutup yang menempatkan nilai akhir di dalam [low, high]</li><li>Aturan standar: pending_bits += 1; keluarkan_plus_follow(0 jika low &lt; Q1 else 1)</li><li>Kebutuhan panjang N atau simbol EOF agar dekoder berhenti tepat</li><li>Inisialisasi register `val` dekoder dengan B bit awal aliran</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setelah simbol terakhir, salah satu dari [QUARTER, HALF) atau [HALF, THREE_QUARTERS) pasti termuat penuh di [low, high]. Menaikkan pending_bits += 1 lalu memanggil output_bit_plus_follow(0 if low &lt; QUARTER else 1) menjamin tag berada di dalam [low, high].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Selesai simbol terakhir (atau EOF): pending_bits += 1; output_bit_plus_follow(0 if low &lt; QUARTER else 1). 2. Pad sisa byte dengan nol. 3. Dekoder membaca B bit ke `val` dan berhenti setelah N simbol atau EOF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk B=16, [10000, 40000] dengan pending=1: low &lt; 16384 → pending=2, output_bit_plus_follow(0) menulis '011' (0,375 ∈ [0,1526; 0,6104)). Latihan: Tentukan bit flushing jika di akhir pesan [low, high] = [20000, 55000] dengan pending_bits = 0.</p>
<h4>Batas Cakupan</h4>
<p>Membahas terminasi register B-bit; pembingkaian blok luar dibahas di Bab 16.C.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi siklus enkoder-dekoder integer untuk proyek akhir Bab 18.C. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.4.1; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memanggil flushing di akhir pesan atau membaca bit melampaui EOF tanpa pengecekan panjang.</p>
</details>
<details>
<summary><h3>F. Analisis Latensi, Kompleksitas Waktu, dan Masalah Paten Klasik vs Modern</h3></summary>
<p><strong>Catatan:</strong> Fokus: Analisis Latensi, Kompleksitas Waktu, dan Masalah Paten Klasik vs Modern.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi biaya komputasi aritmetik integer dan dampak historis paten pada adopsi format standar.</p>
<h4>Poin bahasan</h4>
<ul><li>Kompleksitas: O(1) perkalian/pembagian per simbol (enkoder) dan O(log |A|) pencarian CDF (dekoder)</li><li>Bottleneck CPU: instruksi pembagian integer (~10–40 siklus) dibanding lookup table Huffman</li><li>Latar historis: paten era 1980-an–2000-an mendorong Deflate/JPEG-baseline memilih Huffman</li><li>Era modern: CABAC bebas-perkalian pada video dan kebangkitan ANS/rANS bebas paten</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengkodean aritmetik integer menelan 1 perkalian dan 1 pembagian per simbol plus pencarian CDF. Secara historis, batasan paten dan biaya pembagian mendorong adopsi Huffman di ZIP/PNG, sebelum CABAC dan ANS mempopulerkannya kembali di era modern.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung jumlah pembagian integer per byte. 2. Evaluasi apakah latensi pembagian dan dependensi serial melanggar target throughput. 3. Pilih CABAC (9.C) atau tANS (9.D) bila butuh bebas pembagian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 10^7 simbol/detik di CPU 3 GHz, 1 pembagian 64-bit berlatensi 20 siklus per simbol menyita 2×10^8 siklus sebelum menghitung cache miss CDF. Itulah sebabnya CABAC menghilangkan pembagian dan rANS menggantinya dengan pergeseran bit. Latihan: Bandingkan jumlah perkalian dan pembagian per byte antara Huffman kanonik dan pengkodean aritmetik alfabet 256-simbol.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada analisis komputasi dan konteks historis, bukan nasihat hukum.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 8 dengan optimasi CABAC (9.C), rANS (9.D), dan pilihan Deflate (12.A). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.6–§4.8; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.4–§5.12.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pengkodean aritmetik lambat karena konsepnya, padahal bottleneck utamanya adalah instruksi pembagian integer per simbol.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Pengkodean Aritmetik Biner, Adaptif, dan Varian Industri (CABAC &amp; rANS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aritmetik adaptif dengan penskalaan ulang, binarisasi, pengkode biner bebas-perkalian (M-Coder CABAC), serta sistem bilangan asimetris (rANS/tANS).</p>
<details>
<summary><h3>A. Pengkodean Aritmetik Adaptif dengan Tabel Frekuensi Kumulatif Dinamis</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengkodean Aritmetik Adaptif dengan Tabel Frekuensi Kumulatif Dinamis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tabel frekuensi dinamis (termasuk Fenwick tree) beserta penskalaan ulang agar tidak melewati T_max.</p>
<h4>Poin bahasan</h4>
<ul><li>Inisialisasi freq[s] = 1 (menghindari peluang nol)</li><li>Pembaruan sinkron: sandikan dulu, baru naikkan freq[s] += 1</li><li>Penskalaan ulang: bila T &gt;= T_max, bagi dua semua frekuensi (minimal 1)</li><li>Fenwick tree (BIT) untuk memperbarui dan mencari CDF dalam O(log n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Frekuensi f_i dimulai dari 1. Setelah simbol s disandikan/didekode, f_s += 1. Bila total T mencapai T_max, seluruh frekuensi dibagi dua dengan batas bawah 1: f_i ← max(1, f_i // 2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Inisialisasi Fenwick tree dengan f[i] = 1. 2. Sandikan/dekode s memakai kumulatif saat ini. 3. Tambah f[s] += 1. 4. Jika T &gt;= T_max, halving semua f[i] (min 1) dan bangun ulang total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan T_max = 16 dan frekuensi [7, 5, 2, 1] (T = 15): simbol masuk menaikkan T ke 16 → rescaling memberi [max(1,3), max(1,2), max(1,1), max(1,0)] = [3, 2, 1, 1] (total T = 7). Simbol langka tetap ≥ 1. Latihan: Hitung vektor frekuensi baru setelah rescaling jika sebelum halving adalah [10, 4, 1, 1] (T_max = 16).</p>
<h4>Batas Cakupan</h4>
<p>Membahas tabel adaptif orde-0; model konteks video/PPM dibahas di Bab 14 dan 15.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 8 dengan Fenwick tree dan model adaptif CABAC (9.C). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.5; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Membulatkan f_i // 2 menjadi 0 saat rescaling, yang membuat simbol tersebut tak bisa lagi disandikan.</p>
</details>
<details>
<summary><h3>B. Dekomposisi Alfabet ke Pohon Biner (Binarization) untuk Pengkode Biner</h3></summary>
<p><strong>Catatan:</strong> Fokus: Dekomposisi Alfabet ke Pohon Biner (Binarization) untuk Pengkode Biner.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah simbol non-biner menjadi barisan bin (bin string) prefix-free untuk pengkode aritmetik biner.</p>
<h4>Poin bahasan</h4>
<ul><li>Keuntungan pengkode biner: cukup 1 peluang LPS/MPS per bin tanpa pencarian CDF</li><li>Skema baku: Unary, Truncated Unary, Fixed-Length, dan Exp-Golomb</li><li>Pemetaan konteks per posisi bin P(bin=1 | posisi, tetangga)</li><li>Syarat mutlak: bin string hasil binarisasi harus prefix-free</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Binarisasi memetakan setiap nilai sintaks s ke barisan bit prefix-free B(s) ∈ {0, 1}+. Setiap posisi bin dipasangkan dengan model konteks biner terpisah sehingga pengkode hanya menangani alfabet biner.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih skema sesuai sebaran nilai. 2. Untuk Exp-Golomb orde-0 bilangan u ≥ 0: tulis (u + 1) dalam L bit biner, awali dengan (L - 1) bit '0'. 3. Umpankan tiap bin ke pengkode aritmetik biner.</p>
<h4>Contoh &amp; latihan</h4>
<p>Exp-Golomb orde-0 untuk u = 5: u + 1 = 6 = '110'_2 (L = 3) → tambah 2 nol di depan = '00110'. Untuk u = 0 → '1'; u = 2 → '011'. Seluruhnya dijamin prefix-free! Latihan: Tentukan binarisasi Exp-Golomb orde-0 untuk u = 1, u = 3, dan u = 7.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada proses binarisasi; sintaks video spesifik dibahas di Bab 14.D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi tahap pertama arsitektur CABAC (9.C dan Bab 14.D). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.6; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.15.</p>
<h4>Kesalahan umum</h4>
<p>Memakai pemetaan bin yang tidak prefix-free sehingga dekoder gagal memisahkan batas antar-simbol.</p>
</details>
<details>
<summary><h3>C. Pengkodean Aritmetik Biner Tanpa Perkalian (QM-Coder dan M-Coder pada CABAC)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengkodean Aritmetik Biner Tanpa Perkalian (QM-Coder dan M-Coder pada CABAC).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan pengkode biner bebas-perkalian memakai MPS/LPS, kuantisasi range, dan tabel pencarian (M-Coder).</p>
<h4>Poin bahasan</h4>
<ul><li>MPS (Most Probable Symbol, p ≥ 0,5) dan LPS (Least Probable Symbol, p ≤ 0,5)</li><li>QM-Coder: aproksimasi range ≈ 1 sehingga lebar LPS ≈ Qe</li><li>M-Coder CABAC: kuantisasi range 9-bit ke 4 indeks (qRangeIdx = (range &gt;&gt; 6) &amp; 3) × 64 state</li><li>Tabel rLPS 256 entri menggantikan seluruh perkalian dan pembagian</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>M-Coder CABAC mengkuantisasi range (256 ≤ range &lt; 512) melalui qRangeIdx = (range &gt;&gt; 6) &amp; 3 dan membaca lebar LPS langsung dari TabRangeLPS[pStateIdx][qRangeIdx], sehingga rMPS = range - rLPS tanpa perkalian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil qRangeIdx = (range &gt;&gt; 6) &amp; 3 dan rLPS = TabRangeLPS[state][qRangeIdx]; rMPS = range - rLPS. 2. Jika MPS: range = rMPS; jika LPS: low += rMPS, range = rLPS. 3. Perbarui state via FSM dan renormalisasi geser-kiri hingga range &gt;= 256.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan range = 340, low = 100, rLPS = 58: rMPS = 282. Bila bin == LPS: low = 382, range = 58 (&lt; 256 → geser kiri 3×: 58→116→232→464 sambil keluarkan 3 bit). Tanpa perkalian! Latihan: Jika bin == MPS pada kondisi sama (range=340, low=100, rLPS=58), hitung low baru, range baru, dan apakah renormalisasi diperlukan.</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip M-Coder dan QM-coder; tabel konstanta lengkap merujuk Bab 14.D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mesin inti pengkodean video H.264/HEVC di Bab 14.D. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.6; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.14–§5.15.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kuantisasi range 4-level merusak rasio kompresi secara signifikan; kerugiannya hanya ~0,5–1%.</p>
</details>
<details>
<summary><h3>D. Asymmetric Numeral Systems (tANS dan rANS) sebagai Alternatif Modern Berbasis State</h3></summary>
<p><strong>Catatan:</strong> Fokus: Asymmetric Numeral Systems (tANS dan rANS) sebagai Alternatif Modern Berbasis State.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prinsip rANS dan tANS yang menyatukan rasio aritmetik dengan kecepatan mendekati Huffman.</p>
<h4>Poin bahasan</h4>
<ul><li>Ide Jarek Duda (2009): seluruh informasi disimpan dalam 1 integer state x</li><li>Transisi rANS (M = 2^k): x' = (x // f_s) * M + (x % f_s) + c_s</li><li>Renormalisasi LIFO: enkoder berjalan mundur agar dekoder membaca FIFO</li><li>tANS (FSE): kompilasi transisi state ke tabel FSM tanpa perkalian</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada rANS dengan M = 2^k dan frekuensi f_s (kumulatif c_s), penyandian memetakan x → x' = floor(x/f_s)·M + c_s + (x mod f_s). Dekoder membaca r = x' &amp; (M - 1), mencari s dengan c_s ≤ r &lt; c_s + f_s, lalu memulihkan x = f_s·(x' &gt;&gt; k) + (r - c_s).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Normalkan Σ f_s = M = 2^k. 2. Enkoder (dari belakang): renormalisasi jika perlu, lalu x' = (x // f_s)*M + c_s + (x % f_s). 3. Dekoder: r = x' &amp; (M-1), temukan s, pulihkan x = f_s*(x' &gt;&gt; k) + (r - c_s).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk M = 8 (k=3), {A:5 (c=0), B:3 (c=5)}, dan x = 10: sandikan 'B' → x' = (10//3)×8 + 5 + (10%3) = 30. Dekode: r = 30 &amp; 7 = 6 ∈ [5, 8) → 'B'; x = 3×(30&gt;&gt;3) + (6-5) = 10! Latihan: Sandikan 'A' (f_A=5, c_A=0) dari x = 12 pada model yang sama (M=8) dan verifikasi dekodenya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada transisi state rANS dan konsep tANS; integrasi Zstandard dibahas di Bab 15.D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alternatif modern pengkodean aritmetik (Bab 8) pada Zstandard dan AV1 (Bab 14–15). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.1–§5.3; Jarek Duda (2014), Asymmetric Numeral Systems (arXiv:1311.2540).</p>
<h4>Kesalahan umum</h4>
<p>Lupa sifat LIFO ANS dan menyandikan dari depan ke belakang tanpa membalik urutan, yang menghasilkan urutan simbol terbalik saat didekode.</p>
</details>
<details>
<summary><h3>E. Perbandingan Komprehensif: Huffman vs Arithmetic Coding vs rANS</h3></summary>
<p><strong>Catatan:</strong> Fokus: Perbandingan Komprehensif: Huffman vs Arithmetic Coding vs rANS.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih pengkode entropi yang tepat berdasarkan kebutuhan rasio, throughput, memori, dan adaptivitas.</p>
<h4>Poin bahasan</h4>
<ul><li>Rasio: Arithmetic ≈ rANS mengungguli Huffman terutama pada simbol dominan</li><li>Kecepatan dekode: Huffman kanonik &amp; tANS tercepat (tanpa pembagian); Arithmetic umum paling lambat</li><li>Adaptivitas per simbol: Arithmetic/CABAC paling mudah adaptif daring</li><li>Paralelisme: interleaved rANS dan multi-stream Huffman mendukung eksekusi paralel</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemilihan pengkode bergantung pada empat metrik: efisiensi laju bit (Arithmetic/ANS unggul pada p_max besar), throughput CPU (Huffman/tANS unggul berkat tabel), adaptivitas daring (CABAC unggul), dan paralelisme SIMD.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Alfabet besar + dekode ultra-cepat (ZIP/PNG): pilih Huffman Kanonik. 2. Konteks biner berubah tiap bit (video): pilih CABAC. 3. Rasio setara aritmetik + kecepatan tinggi modern (zstd): pilih tANS/rANS.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tolok ukur korpus teks 10 MB: Huffman kanonik mencapai ~2,1× pada &gt; 800 MB/s dekode; tANS (FSE) mencapai ~2,2× pada &gt; 700 MB/s; aritmetik orde-0 biasa mencapai ~2,2× pada ~120–200 MB/s. Latihan: Pilih pengkode paling tepat untuk (a) kompresi respon JSON 4 KB di server web, dan (b) encoder video 4K real-time dengan model konteks biner adaptif.</p>
<h4>Batas Cakupan</h4>
<p>Merangkum perbandingan antar-pengkode sebelum beralih ke teknik kamus Lempel-Ziv di Bab 10–11.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan keputusan arsitektural untuk Bab 12–15 dan Bab 18. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.7; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.1–§5.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai pengkode aritmetik adaptif pada pesan 200 byte yang butuh latensi mikrodetik, atau Huffman 1-simbol pada sumber biner p = 0,98.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Pengkodean Kamus Jendela Geser: LZ77 dan LZSS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kamus implisit jendela geser LZ77, token tripel, kecocokan tumpang-tindih (RLE implisit), LZSS, serta pencarian cepat dengan hash chains.</p>
<details>
<summary><h3>A. Paradigma Kamus Implisit dan Jendela Geser (Search Buffer + Lookahead Buffer)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Paradigma Kamus Implisit dan Jendela Geser (Search Buffer + Lookahead Buffer).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan cara kerja jendela geser LZ77 sebagai kamus implisit tanpa perlu mengirim tabel kamus.</p>
<h4>Poin bahasan</h4>
<ul><li>Jendela geser: Search Buffer (S byte lampau) + Lookahead Buffer (L_buf byte mendatang)</li><li>Ukuran standar Deflate: S = 32 KiB (32.768 byte), L_buf = 258 byte</li><li>Mengapa tanpa kamus eksplisit: dekoder menyalin dari S byte keluarannya sendiri</li><li>Pemanfaatan lokalitas temporal frasa berulang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jendela geser membagi aliran di sekitar kursor i menjadi Search Buffer [i - S, i - 1] (kamus implisit) dan Lookahead Buffer [i, i + L_buf - 1].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Tetapkan kapasitas S dan L_buf. 2. Cari awalan terpanjang Lookahead yang cocok di Search Buffer. 3. Geser jendela sejauh jumlah simbol yang baru disandikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 'abracadabra' (S=8, L_buf=6) dengan kursor di 'abra' kedua (indeks 7), Search Buffer memuat 'abracad' dan Lookahead 'abra'. Frasa 'abra' cocok pada jarak mundur offset = 7 sepanjang 4 karakter. Latihan: Untuk 'BANANA_BAN' dengan kursor di 'B' kedua (indeks 7, S=8, L_buf=5), tuliskan isi Search Buffer, Lookahead Buffer, serta offset dan panjang kecocokan terpanjang.</p>
<h4>Batas Cakupan</h4>
<p>Membahas kamus jendela geser; kamus trie eksplisit (LZ78/LZW) dibahas di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat bagi token tripel (10.B) dan mesin pencari Deflate (Bab 12.A). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4.1; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.2.</p>
<h4>Kesalahan umum</h4>
<p>Memperbesar S terlalu ekstrem tanpa memperhitungkan biaya bit ekstra untuk menyandikan offset yang lebih besar.</p>
</details>
<details>
<summary><h3>B. Format Token Tripel (Offset, Panjang, Simbol Berikutnya) pada LZ77 Asli</h3></summary>
<p><strong>Catatan:</strong> Fokus: Format Token Tripel (Offset, Panjang, Simbol Berikutnya) pada LZ77 Asli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengodekan dan mendekode barisan simbol memakai format tripel LZ77 (o, l, c).</p>
<h4>Poin bahasan</h4>
<ul><li>Komponen tripel (o, l, c): offset mundur o, panjang l, dan simbol pengikut c</li><li>Tidak ada kecocokan: keluarkan (0, 0, c)</li><li>Kursor selalu maju tepat l + 1 posisi setelah setiap tripel</li><li>Pemborosan tripel tetap pada string tanpa pengulangan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada LZ77 asli, setiap langkah mencari kecocokan terpanjang l (0 ≤ l &lt; L_buf) pada jarak o dari kursor lalu mengeluarkan tripel (o, l, Lookahead[l]) dan menggeser kursor sejauh l + 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Cari kecocokan terpanjang (o, l) di Search Buffer. 2. Keluarkan (o, l, Lookahead[l]). 3. Geser jendela l + 1 posisi. 4. Dekoder menyalin l byte dari out[-o] lalu menambah c.</p>
<h4>Contoh &amp; latihan</h4>
<p>String 'CABRACADABRA' (S=16, L_buf=8): (0,0,'C'), (0,0,'A'), (0,0,'B'), (0,0,'R'), (3,1,'C') [cocok 'A' mundur 3 + 'C'], (2,1,'D') [cocok 'A' mundur 2 + 'D'], lalu sisa 'ABRA' cocok mundur 7 ke indeks 1 panjang 4 → jika ada simbol akhir atau cukup (7,3,'A'). Latihan: Dekode urutan tripel LZ77: (0,0,'A'), (0,0,'B'), (2,2,'C'), (4,2,'A').</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada skema asli Ziv-Lempel 1977; pemisahan flag bit dibahas di LZSS (10.D).</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar matematis kamus jendela geser sebelum optimasi 10.C–10.E. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4.1; Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Menggeser jendela hanya sejauh l alih-alih l + 1, sehingga simbol c terkodekan dua kali.</p>
</details>
<details>
<summary><h3>C. Penanganan Kecocokan Tumpang-Tindih (Overlapping Match / RLE) dan Batas Buffer</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penanganan Kecocokan Tumpang-Tindih (Overlapping Match / RLE) dan Batas Buffer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melacak penyalinan tumpang-tindih saat l &gt; o sebagai run-length encoding (RLE) implisit.</p>
<h4>Poin bahasan</h4>
<ul><li>Kondisi l &gt; o: akhir kecocokan melampaui kursor awal</li><li>RLE otomatis: o = 1, l = 10 mengulang karakter terakhir 10 kali</li><li>Syarat mutlak dekoder: salin byte demi byte secara berurutan, BUKAN memcpy</li><li>Pola periodik berulang berperiode o (mis. 'ABABAB...')</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LZ77/LZSS mengizinkan l &gt; o. Saat dekoder menyalin byte demi byte `out.append(out[-o])` sebanyak l kali, byte yang baru ditulis langsung terbaca kembali dengan periode o.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Enkoder mengizinkan perbandingan Search[pos + k] == Lookahead[k] saat pos + k &gt;= kursor. 2. Dekoder menjalankan loop `for _ in range(l): out.append(out[-o])` satu byte per iterasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika buffer saat ini 'AB' dan token LZ77 berikutnya (o=2, l=5, c='X'): k=0 salin 'A'→'ABA'; k=1 salin 'B'→'ABAB'; ... k=4 salin 'A'→'ABABABA'; tambah 'X' → 'ABABABAX'. Latihan: Tentukan keluaran dekoder jika buffer awal 'XYZ' dan token LZ77 berikutnya adalah (o = 1, l = 4, c = 'Z').</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada semantik salin tumpang-tindih byte-per-byte.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan mengapa Deflate tidak butuh token RLE terpisah di Bab 12.A. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.2 &amp; §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai memcpy blok di dekoder untuk kasus l &gt; o, yang gagal mengulang periode o dan dapat membaca data salah.</p>
</details>
<details>
<summary><h3>D. Penyempurnaan LZSS: Bit Penanda (Flag Bit) dan Panjang Kecocokan Minimum</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penyempurnaan LZSS: Bit Penanda (Flag Bit) dan Panjang Kecocokan Minimum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung titik impas panjang kecocokan minimum l_min pada skema LZSS.</p>
<h4>Poin bahasan</h4>
<ul><li>Flag bit '0' + literal (1 + b_char bit) vs '1' + pasangan (o, l - l_min)</li><li>Menghilangkan kewajiban simbol literal setelah setiap kecocokan</li><li>Syarat impas: (1 + b_off + b_len) &lt; l_min · (1 + b_char)</li><li>Pergeseran panjang l - l_min untuk menghemat rentang bit panjang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LZSS (Storer &amp; Szymanski 1982) memisahkan token dengan 1 bit flag: (0, c) dan (1, o, l - l_min). Panjang minimum l_min ialah bilangan bulat terkecil dengan 1 + b_off + b_len &lt; l_min · (1 + b_char).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung B_ref = 1 + b_off + b_len dan B_lit = 1 + b_char. 2. Cari l_min terkecil dengan l_min · B_lit &gt; B_ref. 3. Keluarkan literal jika l &lt; l_min, atau rujukan jika l ≥ l_min.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk b_char=8 (B_lit=9), b_off=12 (S=4096), b_len=4: B_ref = 1 + 12 + 4 = 17 bit. Karena l=1 (9 &lt; 17) rugi dan l=2 (18 &gt; 17) hemat, l_min = 2 (umumnya dipakai l_min = 3 agar hemat ≥ 10 bit). Latihan: Jika b_off = 15, b_len = 8, dan b_char = 8, hitung l_min terkecil agar rujukan LZSS lebih hemat dari deretan literal.</p>
<h4>Batas Cakupan</h4>
<p>Membahas LZSS berbit-penanda tetap; pengkodean entropi atas keluaran LZSS dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari LZ77 murni (10.B) ke Deflate/ZIP (Bab 12). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.4; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengeluarkan token rujukan untuk panjang 1–2 byte padahal biaya tokennya lebih besar daripada literal.</p>
</details>
<details>
<summary><h3>E. Pencarian String Cepat: Tabel Hash Berantai (Hash Chains) dan Binary Search Tree</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pencarian String Cepat: Tabel Hash Berantai (Hash Chains) dan Binary Search Tree.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang indeks hash berantai (hash chains) untuk mempercepat pencarian kecocokan LZ77/LZSS.</p>
<h4>Poin bahasan</h4>
<ul><li>Pencarian naif O(S · L_buf) per byte terlalu lambat</li><li>Hash trigram 3-byte: h(buf[i..i+2]) memetakan ke kepala rantai</li><li>Dua larik ringkas: head[H_size] dan prev[S]</li><li>Kontrol kecepatan vs rasio lewat max_chain dan lazy matching</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap posisi i diindeks dengan hash 3-byte h_i. Larik head[h_i] menunjuk posisi terbaru, sedangkan prev[i mod S] menautkan posisi-posisi lama ber-hash sama. Penelusuran dibatasi max_chain kandidat di dalam jendela S.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung h = HASH(buf[i..i+2]); set prev[i &amp; (S-1)] = head[h]; head[h] = i. 2. Telusuri rantai hingga batas jendela atau max_chain untuk mencari (offset, len) terbaik. 3. (Opsional) Cek posisi i + 1 (lazy matching) sebelum memilih match di i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan S = 32 KiB dan H_size = 32 KiB (16-bit per entri), head + prev hanya memakai 64 KiB + 64 KiB = 128 KiB RAM (muat di cache L2). Dengan max_chain = 16, pencarian ~1.000× lebih cepat dari pemindaian penuh 32.768 byte. Latihan: Jelaskan perilaku lazy matching jika di posisi i ditemukan panjang 4 lalu di posisi i + 1 ditemukan panjang 7.</p>
<h4>Batas Cakupan</h4>
<p>Membahas hash chains standar zlib/Deflate.</p>
<h4>Keterkaitan</h4>
<p>Dipakai pada level kompresi 1–9 Deflate (Bab 12.B &amp; Bab 17.B). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memperbarui head dan prev pada posisi-posisi tengah yang dilewati sesudah match panjang ditemukan.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Pengkodean Kamus Eksplisit: LZ78 dan LZW</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kamus eksplisit bertambah pada LZ78, trie kamus, algoritma LZW, kasus tepi dekoder cScSc, dan manajemen kapasitas kamus pada GIF/TIFF.</p>
<details>
<summary><h3>A. Paradigma Kamus Eksplisit Bertambah (Incremental Dictionary) pada LZ78</h3></summary>
<p><strong>Catatan:</strong> Fokus: Paradigma Kamus Eksplisit Bertambah (Incremental Dictionary) pada LZ78.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan dan menyusun token pasangan (indeks, simbol) menurut algoritma LZ78.</p>
<h4>Poin bahasan</h4>
<ul><li>Kamus eksplisit menyimpan frasa yang pernah dijumpai (bukan jendela geser)</li><li>Inisialisasi kamus: indeks 0 = string kosong ε</li><li>Parsing tamak: frasa terpanjang w ∈ D diikuti simbol baru c → token (idx(w), c)</li><li>Penambahan entri baru w·c ke kamus di enkoder dan dekoder secara sinkron</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LZ78 memulai kamus D = {0: ε}. Enkoder mencari awalan terpanjang w ∈ D dari sisa masukan diikuti c, memancarkan (idx(w), c), dan mendaftarkan D[next_id] = w · c.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Set D = {0: ''}, next_id = 1, w = ''. 2. Jika w + c ∈ D: w = w + c. 3. Jika tidak: keluarkan (D.index(w), c), daftar D[next_id] = w + c, next_id += 1, reset w = ''.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk 'ABBCBCAB': (1) 'A' → (0,'A'), D[1]='A'; (2) 'B' → (0,'B'), D[2]='B'; (3) 'BC' → (2,'C'), D[3]='BC'; (4) 'BCA' → (3,'A'), D[4]='BCA'; (5) sisa 'B' → akhir. Latihan: Lacak tabel kamus D[1..] dan token LZ78 untuk string 'WABBAWABBAWABBA'.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada LZ78 murni sebelum penyempurnaan LZW di Subbab 11.C.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan transisi dari LZ77 (Bab 10) ke trie kamus LZW (11.B–11.C). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4.2; Thomas M. Cover &amp; Joy A. Thomas (2006), Elements of Information Theory Ed. 2, §13.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengira indeks 0 adalah karakter pertama alih-alih string kosong ε.</p>
</details>
<details>
<summary><h3>B. Struktur Trie Kamus dan Format Pasangan (Indeks, Simbol Baru)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Struktur Trie Kamus dan Format Pasangan (Indeks, Simbol Baru).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merepresentasikan kamus LZ78/LZW sebagai trie untuk transisi O(1) per karakter.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap simpul trie adalah entri kamus; himpunan frasa bersifat prefix-closed</li><li>Transisi (current_node, char) → child_node dalam O(1)</li><li>Dekoder cukup menyimpan dua larik pendek: parent_id[k] dan last_char[k]</li><li>Lebar bit indeks tumbuh secara logaritmik: ceil(log2 next_id)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena setiap entri D[k] = w · c memperpanjang D[i] = w dengan 1 karakter, kamus membentuk trie berakar di D[0] = ε. Dekoder memulihkan string dari parent_id[k] dan last_char[k] memakai stack tanpa menyimpan salinan string penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Di enkoder: petakan (node, char) → child lewat hash/array. 2. Di dekoder: simpan parent[k] dan char[k]; pulihkan entri k dengan menelusuri parent hingga 0 lalu balikkan hasilnya lewat stack.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk kamus 4.096 entri (12-bit), parent[4096] (16-bit) + char[4096] (8-bit) hanya memakan 12 KiB RAM! Jika (1:0,'A'), (2:0,'B'), (3:1,'B'), (4:3,'C'), dekode kode 4 menelusuri 4('C')→3('B')→1('A')→0 dan membalikkan menjadi 'ABC'. Latihan: Lacak isi stack untuk mendekode kode 5 bila ditambah entri (5:4,'D').</p>
<h4>Batas Cakupan</h4>
<p>Membahas trie kamus LZ78/LZW; hash chains LZ77 dibahas di Bab 10.E.</p>
<h4>Keterkaitan</h4>
<p>Dipakai langsung oleh enkoder dan dekoder LZW (11.C–11.E). Rujukan: Robert Sedgewick &amp; Kevin Wayne (2011), Algorithms Ed. 4, §5.5; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.6–§6.7.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpan salinan string utuh di tiap entri kamus dekoder yang memboroskan memori O(N²).</p>
</details>
<details>
<summary><h3>C. Algoritma LZW (Lempel-Ziv-Welch): Inisialisasi Alfabet dan Emisi Indeks Murni</h3></summary>
<p><strong>Catatan:</strong> Fokus: Algoritma LZW (Lempel-Ziv-Welch): Inisialisasi Alfabet dan Emisi Indeks Murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan enkoder LZW dari inisialisasi seluruh alfabet dasar hingga emisi barisan indeks tanpa literal eksplisit.</p>
<h4>Poin bahasan</h4>
<ul><li>Inisialisasi kamus dengan seluruh |A| simbol tunggal (0..255 untuk byte)</li><li>Enkoder hanya mengirim indeks kamus tanpa simbol literal tambahan</li><li>Aturan: jika w + c ∈ D → w = w + c; selainnya keluarkan D[w], daftar w + c, reset w = c</li><li>Emisi akhir D[w] saat masukan habis</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LZW mengisi D[0..|A|-1] dengan semua simbol tunggal. Untuk tiap karakter c: jika w+c ∈ D maka w ← w+c; jika tidak, keluarkan D[w], daftarkan D[w+c] = next_code++, dan set w ← c.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Isi D dengan simbol 0..|A|-1; w = char_pertama. 2. Untuk tiap c: jika (w+c) ∈ D: w = w+c; selainnya: keluarkan D[w], daftar w+c, w = c. 3. Keluarkan D[w] di akhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan {A:0, B:1, C:2} (next=3) pada 'ABABABA': w='A', +B tidak ada → keluar 0, D['AB']=3, w='B'; +A tidak ada → keluar 1, D['BA']=4, w='A'; +B ada(3), +A tidak ada → keluar 3, D['ABA']=5, w='A'; +B ada(3), +A ada(5), habis → keluar 5! Keluaran = [0, 1, 3, 5]. Latihan: Jalankan LZW pada 'BABAABAAA' dengan {A:0, B:1}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas LZW standar; kasus tepi dekoder cScSc dibahas di Subbab 11.D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi LZ78 (11.A) menuju format GIF/TIFF (11.E). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4.2; Robert Sedgewick &amp; Kevin Wayne (2011), Algorithms Ed. 4, §5.5.</p>
<h4>Kesalahan umum</h4>
<p>Mereset w = '' alih-alih w = c setelah mengeluarkan D[w], yang menghilangkan karakter c dari aliran.</p>
</details>
<details>
<summary><h3>D. Kasus Tepi Dekoder LZW (Pola cScSc) dan Mengapa Tidak Perlu Kamus Disertakan</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kasus Tepi Dekoder LZW (Pola cScSc) dan Mengapa Tidak Perlu Kamus Disertakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan dan menangani kasus khusus dekoder LZW ketika kode yang diterima belum ada di kamus (code == next_code).</p>
<h4>Poin bahasan</h4>
<ul><li>Dekoder LZW tertinggal 1 langkah pendaftaran entri dibanding enkoder</li><li>Kondisi code == next_code muncul tepat pada pola masukan cScSc</li><li>Solusi deterministik: entry = prev_str + prev_str[0]</li><li>Kondisi code &gt; next_code menandakan aliran korup</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bila masukan memuat pola cScSc, enkoder mendaftarkan cSc di indeks next_code lalu langsung memancarkan next_code pada langkah berikutnya sebelum dekoder sempat mendaftarkannya. Saat menerima code == next_code, stringnya pasti prev_str + prev_str[0].</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Baca prev_code, keluarkan prev_str = D[prev_code]. 2. Untuk tiap code: jika code ∈ D: entry = D[code]; elif code == next_code: entry = prev_str + prev_str[0]; else: error! 3. Keluarkan entry; daftar D[next_code++] = prev_str + entry[0]; prev_str = entry.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dekode [0, 1, 3, 5] dengan {0:'A', 1:'B', 2:'C'} (next=3): baca 0→'A'; baca 1→'B' (daftar D[3]='AB'); baca 3→'AB' (daftar D[4]='BA'); baca 5 (padahal next_code=5, belum ada di D!): entry = prev_str + prev_str[0] = 'AB'+'A' = 'ABA'! Keluaran: 'ABABABA'. Latihan: Dekode [1, 0, 2, 4, 3] dengan {0:'A', 1:'B'} (next_code=2) dan tunjukkan kapan kasus cScSc muncul.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada sinkronisasi dekoder LZW.</p>
<h4>Keterkaitan</h4>
<p>Menjamin kebenaran dekoder LZW (11.C) sebelum membahas batas kapasitas kamus di 11.E. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4.2; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap code == next_code sebagai galat aliran korup, padahal itu perilaku sah pada pengulangan seperti 'AAAA'.</p>
</details>
<details>
<summary><h3>E. Manajemen Kapasitas Kamus: Lebar Kode Variabel, Reset (Clear Code), dan GIF/TIFF</h3></summary>
<p><strong>Catatan:</strong> Fokus: Manajemen Kapasitas Kamus: Lebar Kode Variabel, Reset (Clear Code), dan GIF/TIFF.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pertumbuhan lebar bit kode dinamis (9→12 bit), Clear Code, dan EOI Code pada LZW di GIF/TIFF.</p>
<h4>Poin bahasan</h4>
<ul><li>Pertumbuhan lebar kode: 9 bit → 10 bit → 11 bit → maks 12 bit (4.096 entri)</li><li>Kode kendali: Clear Code (2^L) untuk reset kamus dan EOI (2^L + 1)</li><li>Kebijakan kamus penuh: freeze vs reset Clear Code saat rasio menurun</li><li>Perbedaan kenaikan lebar bit: standard-change (GIF) vs early-change (TIFF)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada GIF (lebar warna L bit), Clear = 2^L, EOI = 2^L + 1, entri baru dimulai di 2^L + 2 dengan lebar kode awal L + 1 bit. Setiap next_code mencapai 2^w, lebar bit naik 1 hingga maksimum 12 bit (4.096 entri).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Kirim Clear Code di awal. 2. Naikkan lebar bit w += 1 saat next_code == 2^w (hingga w = 12). 3. Saat kamus penuh (4096): pantau rasio; kirim Clear Code untuk reset bila perlu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada GIF 256-warna (L=8): lebar awal 9 bit (0..511), Clear=256, EOI=257, entri baru mulai 258. Lebar naik ke 10 bit di entri 512, ke 11 bit di 1024, dan ke 12 bit di 2048 (maks 4095). Latihan: Untuk GIF 16-warna (L=4), tentukan Clear Code, EOI Code, lebar bit awal, dan indeks kenaikan lebar bit pertama.</p>
<h4>Batas Cakupan</h4>
<p>Membahas manajemen kamus LZW pada GIF/TIFF; arsitektur Deflate dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan aplikasi klasik LZW sebelum keluarga LZ77 di industri (Bab 12–13). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.6 &amp; §7.7.2; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.7.</p>
<h4>Kesalahan umum</h4>
<p>Menggeser kenaikan lebar bit dekoder berbeda 1 token dari enkoder antara mode GIF dan TIFF early-change.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Arsitektur Deflate dan Format ZIP serta gzip</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah standar Deflate (RFC 1951) yang memadukan LZ77 dan Huffman kanonik, tiga tipe blok, RLE panjang kode, serta kontainer gzip dan ZIP.</p>
<details>
<summary><h3>A. Sinergi LZ77 dan Kode Huffman Kanonik pada Standar Deflate (RFC 1951)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Sinergi LZ77 dan Kode Huffman Kanonik pada Standar Deflate (RFC 1951).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan keluaran LZ77 ke dua alfabet Huffman kanonik (LitLen dan Distance) sesuai RFC 1951.</p>
<h4>Poin bahasan</h4>
<ul><li>Alfabet LitLen (286 simbol): 0..255 literal, 256 EOB, 257..285 kode panjang + 0–5 extra bits</li><li>Alfabet Distance (30 simbol): kode 0..29 + 0–13 extra bits (jarak 1..32.768 byte)</li><li>Extra bits ditulis mentah tanpa Huffman tepat sesudah kode dasarnya</li><li>Batas RFC 1951: jendela 32 KiB, panjang 3..258 byte, panjang kata kode Huffman ≤ 15 bit</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Deflate (RFC 1951) menyandikan keluaran LZ77 memakai dua pohon Huffman kanonik (L_max = 15): pohon LitLen (0..285) untuk literal/EOB/panjang match dan pohon Distance (0..29) untuk jarak, masing-masing diikuti extra bits mentah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Literal b → Huffman(LitLen[b]). 2. Match (len, dist) → Huffman(kode_L) + extra_L + Huffman(kode_D) + extra_D. 3. Tutup blok dengan Huffman(256).</p>
<h4>Contoh &amp; latihan</h4>
<p>Kode panjang 265 mewakili 11–12 (1 extra bit) dan kode jarak 4 mewakili 5–6 (1 extra bit). Untuk match (12, 6): tulis Huffman(265) + '1' + Huffman(4) + '1'. Jika panjang Huffman masing-masing 7 dan 5 bit, 12 byte tersandikan dalam 14 bit! Latihan: Jika match memiliki length=258 (kode 285, 0 extra bits) dan distance=1 (kode 0, 0 extra bits), dengan panjang Huffman(285)=9 dan Huffman(0)=4, berapa total bit yang ditulis?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pengkodean blok RFC 1951; filter PNG di atas Deflate dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 5 (Huffman Kanonik) dan Bab 10 (LZ77/LZSS). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Menulis extra bits dengan urutan bit terbalik seperti kata kode Huffman, padahal extra bits selalu LSB-first.</p>
</details>
<details>
<summary><h3>B. Struktur Blok Deflate: Uncompressed, Fixed Huffman, dan Dynamic Huffman</h3></summary>
<p><strong>Catatan:</strong> Fokus: Struktur Blok Deflate: Uncompressed, Fixed Huffman, dan Dynamic Huffman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan tiga tipe blok Deflate (BFINAL + BTYPE) serta kriteria pemilihannya.</p>
<h4>Poin bahasan</h4>
<ul><li>Header blok 3 bit: BFINAL (1 bit) + BTYPE (2 bit)</li><li>BTYPE=00 (Stored): rata byte + LEN (2B) + NLEN (2B komplemen-1) + byte mentah</li><li>BTYPE=01 (Fixed Huffman): tabel panjang bawaan RFC 1951 tanpa header pohon</li><li>BTYPE=10 (Dynamic Huffman): mengirim definisi pohon khusus blok secara kompak</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Aliran Deflate tersusun atas blok-blok berheader (BFINAL, BTYPE): Stored (00) untuk data tak-terkompresi hingga 65.535 byte, Fixed Huffman (01) untuk blok sangat pendek, dan Dynamic Huffman (10) untuk blok umum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Kumpulkan token satu blok. 2. Bandingkan perkiraan bit untuk Stored, Fixed, dan Dynamic. 3. Pilih BTYPE terkecil dan set BFINAL=1 pada blok penutup.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada data acak 1.000 byte, Fixed Huffman membengkak jadi ~1.125 byte, sedangkan Stored (BTYPE=00) hanya menambah 5 byte header = 1.005 byte (ekspansi 0,5%). Pada teks 100 byte, Fixed Huffman lebih hemat dari Dynamic karena bebas overhead header pohon. Latihan: Untuk BTYPE=00 dengan LEN = 1.000 (0x03E8), hitung nilai heksadesimal NLEN.</p>
<h4>Batas Cakupan</h4>
<p>Membahas format dan pemilihan blok RFC 1951.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi 12.A dan menyiapkan pengkodean header Dynamic di 12.C. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Lupa meratakan kursor ke batas byte sebelum membaca LEN/NLEN pada BTYPE=00.</p>
</details>
<details>
<summary><h3>C. Pengkodean RLE atas Panjang Kode Huffman (Kode 0–18) dan Tabel Distance/Length</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengkodean RLE atas Panjang Kode Huffman (Kode 0–18) dan Tabel Distance/Length.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan kompresi header Dynamic Huffman memakai alfabet panjang kode 0–18.</p>
<h4>Poin bahasan</h4>
<ul><li>Alfabet Code-Length (CL) 0..18 untuk menyandikan panjang LitLen dan Distance</li><li>Kode 0..15: panjang langsung; 16: ulangi sebelumnya 3–6× (2 extra bits)</li><li>Kode 17: nol 3–10× (3 extra bits); Kode 18: nol 11–138× (7 extra bits)</li><li>Pengiriman panjang pohon CL (≤ 7 bit) dalam urutan permutasi RFC 1951</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Header BTYPE=10 mengirim HLIT, HDIST, dan HCLEN, lalu menyandikan panjang kode gabungan LitLen + Distance memakai pohon CL (0..18, max_len=7) yang mendukung RLE nol panjang (17, 18) dan pengulangan panjang (16).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Gabungkan vektor panjang LitLen dan Distance. 2. Kompres dengan kode RLE 16, 17, 18. 3. Bangun pohon CL (≤ 7 bit) dan tulis panjangnya sesuai urutan permutasi standar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Deretan 30 buah angka 0 di vektor panjang LitLen dikodekan sebagai satu simbol 18 + 7 extra bits bernilai 30 - 11 = 19 ('0010011') — hanya ~10–11 bit untuk 30 entri! Latihan: Kodekan barisan panjang [8, 8, 8, 8, 0, 0, 0, 0, 0, 5] memakai alfabet CL (0..18) dan extra bits-nya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas header Dynamic Huffman RFC 1951 secara spesifik.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan kompresi tiga-lapis Deflate sebelum pembungkusan oleh gzip (12.D) dan ZIP (12.E). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai simbol 16 di awal vektor sebelum ada nilai panjang sebelumnya, atau lupa bahwa RLE 16–18 boleh melintasi batas tabel LitLen-Distance.</p>
</details>
<details>
<summary><h3>D. Format Berkas gzip (RFC 1952): Header, Footer CRC-32, dan ISIZE</h3></summary>
<p><strong>Catatan:</strong> Fokus: Format Berkas gzip (RFC 1952): Header, Footer CRC-32, dan ISIZE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedah struktur biner kontainer berkas tunggal gzip beserta verifikasi integritasnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Header 10 byte: ID1=0x1F, ID2=0x8B, CM=8 (Deflate), FLG, MTIME (4B), XFL, OS</li><li>Bidang opsional berdasarkan FLG: FEXTRA, FNAME, FCOMMENT, FHCRC</li><li>Payload: tepat satu aliran Deflate RFC 1951</li><li>Footer 8 byte (little-endian): CRC-32 (4B) dan ISIZE = ukuran_asli mod 2^32 (4B)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Format gzip (RFC 1952) membungkus satu aliran Deflate dengan header ≥ 10 byte (magic `1F 8B 08`) dan trailer 8 byte little-endian berisi CRC-32 data asli serta ISIZE (ukuran asli modulo 2^32).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Verifikasi magic `1F 8B 08` dan lewati bidang opsional sesuai FLG. 2. Dekompresi payload Deflate. 3. Cocokkan CRC-32 dan total_byte % 2^32 dengan 8 byte trailer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Berkas 5.000.000.000 byte (4,66 GiB) memiliki ISIZE = 5.000.000.000 mod 2^32 = 705.032.704 (0x2A05F200, disimpan `00 F2 05 2A`). Dekoder tetap mengekstrak seluruh 5 miliar byte berkat penanda BFINAL Deflate. Latihan: Dari 10 byte awal gzip `1F 8B 08 08 00 00 00 00 02 03`, identifikasi metode, flag aktif (0x08), dan data apa yang muncul sesudah byte ke-10.</p>
<h4>Batas Cakupan</h4>
<p>Membahas format gzip RFC 1952; zlib untuk PNG dibahas di Bab 13.D.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan gzip dengan kontainer multi-berkas ZIP (12.E) dan zlib (13.D). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ISIZE membatasi berkas gzip maksimal 4 GiB, atau mengira gzip mendukung arsip multi-berkas tanpa tar.</p>
</details>
<details>
<summary><h3>E. Format Kontainer ZIP: Local File Header, Central Directory, dan Strategi Kompresi</h3></summary>
<p><strong>Catatan:</strong> Fokus: Format Kontainer ZIP: Local File Header, Central Directory, dan Strategi Kompresi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arsitektur multi-berkas ZIP serta perbedaan kompresi per-berkas dibanding arsip solid (.tar.gz / .7z).</p>
<h4>Poin bahasan</h4>
<ul><li>Struktur ZIP: [Local File Header (0x04034b50) + Data] berulang + Central Directory di akhir</li><li>End of Central Directory (EOCD, 0x06054b50) untuk indeks akses acak O(1) seek</li><li>Kompresi per-berkas (metode 0=Stored, 8=Deflate): mendukung akses acak independen</li><li>Trade-off vs solid archive: akses acak cepat tetapi gagal berbagi kamus antar-berkas kecil</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Format ZIP mengompresi tiap berkas terpisah di balik Local File Header dan mengindeks offsetnya di Central Directory di akhir arsip (ditunjuk EOCD), berbeda dari .tar.gz yang mengompresi satu aliran padat gabungan (solid).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Kompres tiap berkas terpisah (Stored untuk media terkompresi, Deflate untuk teks/biner), catat CRC-32 dan offset. 2. Tulis Central Directory + EOCD di akhir. 3. Untuk ekstraksi tunggal, baca EOCD → Central Directory → lompat langsung ke offset berkas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 1.000 berkas JSON identik 90% berukuran masing-masing 1 KiB (total 1 MiB): ZIP (non-solid) menyusut ke ~400 KiB karena tak berbagi kamus lintas berkas, sedangkan .tar.gz (solid) menyusut ke ~45 KiB (~9× lebih kecil) namun kehilangan akses acak! Latihan: Mengapa parser ZIP tepercaya wajib membaca daftar berkas dari Central Directory di akhir arsip alih-alih hanya memindai Local File Header dari depan?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kontainer ZIP standar; enkripsi arsip tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi studi kasus Deflate Bab 12 dan menjadi latar mitigasi zip bomb di Bab 16.E. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengompresi ulang berkas PNG/JPEG/MP4 dengan metode 8 (Deflate) di dalam ZIP alih-alih metode 0 (Stored).</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kompresi Citra Nirlaba: PNG dan Strategi Filtering</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kompresi citra nirlaba PNG melalui lima filter prediktif scanline (termasuk Paeth), heuristik pemilihan filter, pembungkusan zlib (Adler-32), serta struktur chunk dan rekompresi.</p>
<details>
<summary><h3>A. Mengapa Piksel 2D Sulit Dikompresi Langsung oleh LZ77/Huffman</h3></summary>
<p><strong>Catatan:</strong> Fokus: Mengapa Piksel 2D Sulit Dikompresi Langsung oleh LZ77/Huffman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan kendala korelasi 2D dan interleave kanal warna RGB terhadap pengkode kamus 1D seperti LZ77.</p>
<h4>Poin bahasan</h4>
<ul><li>Gradasi nilai piksel (100, 102, 104, ...) jarang mengulang substring identik bagi LZ77</li><li>Korelasi spasial tetangga kiri (a), atas (b), dan kiri-atas (c)</li><li>Efek interleave kanal RGB: piksel berjarak bpp = 3 byte, bukan 1 byte</li><li>Pra-pemrosesan prediktif mengubah piksel menjadi residual dekat nol mod 256</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pra-pemrosesan prediktif mengganti nilai piksel x dengan residual r = (x - Pred(a, b, c)) mod 256, memusatkan distribusi di sekitar 0 (dan 255 untuk -1) agar Huffman dan LZ77 bekerja jauh lebih rapat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Ambil tetangga kiri a (x - bpp), atas b, kiri-atas c. 2. Enkoder: r = (x - Pred(a, b, c)) &amp; 0xFF. 3. Dekoder: x = (r + Pred(a, b, c)) &amp; 0xFF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Gradien [10, 12, 14, 16, 18, 20, 22, 24] (1 bpp) gagal dicocokkan LZ77. Setelah filter Sub (Pred = a), baris menjadi [10, 2, 2, 2, 2, 2, 2, 2] yang langsung terkompresi oleh LZ77! Latihan: Untuk baris RGB (bpp=3) [100, 50, 20, 103, 52, 21, 106, 54, 22], hitung hasil filter Sub.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pra-pemrosesan nirlaba PNG; transformasi DCT/kuantisasi rugi (JPEG) di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sifat citra 2D dengan lima filter PNG (13.B) dan Deflate (Bab 12). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §7.7.1; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.27.</p>
<h4>Kesalahan umum</h4>
<p>Mengurangkan piksel RGB dengan 1 byte di kirinya (kanal berbeda!) alih-alih mundur sejauh bpp.</p>
</details>
<details>
<summary><h3>B. Lima Filter Prediktif Scanline PNG: None, Sub, Up, Average, dan Paeth</h3></summary>
<p><strong>Catatan:</strong> Fokus: Lima Filter Prediktif Scanline PNG: None, Sub, Up, Average, dan Paeth.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung keluaran dan rekonstruksi kelima tipe filter scanline PNG (0–4), khususnya prediktor Paeth.</p>
<h4>Poin bahasan</h4>
<ul><li>Byte filter per scanline: 0=None, 1=Sub, 2=Up, 3=Average, 4=Paeth</li><li>Rumus prediksi: None=0; Sub=a; Up=b; Average=floor((a+b)/2)</li><li>Prediktor Paeth: p = a + b - c; pilih a, b, atau c terdekat ke p (seri: a, b, c)</li><li>Batas tepi: nilai di luar tepi kiri atau baris atas dianggap 0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap byte x dengan tetangga a, b, c, PNG mendefinisikan prediksi mod 256: 0 (None), a (Sub), b (Up), floor((a+b)/2) (Average), dan Paeth yang memilih kandidat terdekat ke p = a + b - c dari {a, b, c}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung p = a + b - c dalam integer bertanda. 2. Hitung pa=|p-a|, pb=|p-b|, pc=|p-c|. 3. Pilih a jika pa&lt;=pb dan pa&lt;=pc, elif pb&lt;=pc pilih b, else c. 4. Tulis (x - pred) &amp; 0xFF.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk x = 152 dengan a = 150, b = 140, c = 138: p = 150 + 140 - 138 = 152. Jarak: pa=2, pb=12, pc=14 → Paeth memilih a = 150, residual = 2. Latihan: Hitung prediksi Paeth dan byte terfilter (mod 256) untuk x = 90 dengan a = 100, b = 85, c = 95.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada filter standar PNG (ISO/IEC 15948).</p>
<h4>Keterkaitan</h4>
<p>Menjadi inti pra-pemrosesan PNG sebelum pemilihan filter (13.C) dan zlib (13.D). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.27; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §7.7.1.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan modulo 256 pada p = a + b - c sebelum menghitung jarak pa, pb, pc.</p>
</details>
<details>
<summary><h3>C. Heuristik Pemilihan Filter per Scanline (Minimum Sum of Absolute Differences)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Heuristik Pemilihan Filter per Scanline (Minimum Sum of Absolute Differences).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan heuristik pemilihan filter terbaik per baris tanpa menjalankan Deflate lima kali setiap baris.</p>
<h4>Poin bahasan</h4>
<ul><li>Setiap scanline bebas memilih tipe filter 0..4 secara independen</li><li>Heuristik resmi PNG: minimalkan Sum of Absolute Differences (SAD)</li><li>Pemetaan residual ke nilai bertanda [-128, 127] sebelum dijumlahkan mutlaknya</li><li>Citra berpalet (indexed color) sebaiknya selalu memakai filter None (0)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Heuristik PNG memetakan tiap byte terfilter r ∈ [0, 255] ke s(r) = r (r &lt; 128) atau r - 256 (r ≥ 128), lalu memilih tipe filter dengan skor SAD = Σ |s(r_j)| terkecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk citra indexed-palette, pilih filter 0 (None). 2. Untuk truecolor/grayscale, jalankan ke-5 filter pada scanline, konversi ke [-128, 127], jumlahkan |s(r)|, dan pilih skor terkecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Baris [10, 255, 1, 254] dipetakan ke [10, -1, 1, -2] sehingga SAD = 10 + 1 + 1 + 2 = 14. Bandingkan dengan [5, 120, 130, 4] → [5, 120, -126, 4] dengan SAD = 255; filter pertama dipilih! Latihan: Hitung skor SAD untuk baris terfilter [2, 253, 0, 255, 3].</p>
<h4>Batas Cakupan</h4>
<p>Membahas heuristik standar; pencarian optimasi tingkat lanjut dibahas di 13.E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pemilihan filter cepat dengan rasio Deflate di Bab 12 dan 13.D. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.27; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §7.7.1.</p>
<h4>Kesalahan umum</h4>
<p>Menjumlahkan byte tak-bertanda 0..255 untuk skor filter sehingga residual -1 (byte 255) dianggap galat terbesar.</p>
</details>
<details>
<summary><h3>D. Pembungkusan Aliran zlib (RFC 1950): Header CMF/FLG dan Checksum Adler-32</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pembungkusan Aliran zlib (RFC 1950): Header CMF/FLG dan Checksum Adler-32.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedah struktur pembungkus aliran zlib (RFC 1950) pada PNG serta menghitung checksum Adler-32.</p>
<h4>Poin bahasan</h4>
<ul><li>Header zlib 2 byte: CMF (mis. 0x78 untuk Deflate 32 KiB) dan FLG</li><li>Syarat validitas: (CMF * 256 + FLG) mod 31 == 0</li><li>Payload: tepat satu aliran Deflate RFC 1951</li><li>Trailer 4 byte big-endian: Adler-32 (s1 dan s2 mod 65521)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Format zlib (RFC 1950) membungkus aliran Deflate dengan 2 byte CMF/FLG ((CMF·256 + FLG) ≡ 0 mod 31) dan 4 byte trailer Adler-32 big-endian: A = (1 + Σ D_i) mod 65521, B = (Σ A_i) mod 65521, dikemas (B &lt;&lt; 16) | A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Verifikasi (CMF*256 + FLG) % 31 == 0. 2. Dekompresi payload Deflate. 3. Hitung A = (A + d) % 65521 dan B = (B + A) % 65521 untuk tiap byte keluaran, cocokkan (B &lt;&lt; 16) | A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Header `78 9C` (120, 156): 120×256 + 156 = 30.876 = 31 × 996 (valid!). Adler-32 untuk 'ABC' (65, 66, 67): A=1, B=0 → 'A': A=66, B=66 → 'B': A=132, B=198 → 'C': A=199, B=397 → (397 &lt;&lt; 16) | 199 = 0x018D00C7. Latihan: Periksa apakah `78 DA` memenuhi kelipatan 31, lalu hitung Adler-32 untuk 'Hi' (72, 105).</p>
<h4>Batas Cakupan</h4>
<p>Membahas pembungkus zlib RFC 1950; perbandingan Adler-32 vs CRC-32 dibahas di Bab 16.D.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi keluarga pembungkus Deflate bersama gzip (12.D) dan ZIP (12.E). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25 &amp; §6.27.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan pembungkus zlib (`78 9C` + Adler-32) dengan gzip (`1F 8B` + CRC-32) atau Deflate mentah.</p>
</details>
<details>
<summary><h3>E. Struktur Chunk PNG (IHDR, IDAT, IEND) dan Teknik Optimasi Rekompresi (Zopfli/OptiPNG)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Struktur Chunk PNG (IHDR, IDAT, IEND) dan Teknik Optimasi Rekompresi (Zopfli/OptiPNG).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan anatomi chunk PNG dan cara alat rekompresi nirlaba (OptiPNG, ZopfliPNG) memperkecil ukuran berkas.</p>
<h4>Poin bahasan</h4>
<ul><li>Signature PNG 8 byte: 89 50 4E 47 0D 0A 1A 0A</li><li>Format chunk: Length (4B) + Type (4B) + Data + CRC-32 (4B atas Type+Data)</li><li>Chunk wajib: IHDR (metadata citra), IDAT (aliran zlib), IEND (penutup)</li><li>Optimasi nirlaba: reduksi tipe warna, pencarian filter, dan Zopfli Deflate</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>PNG menyusun berkas dari signature 8 byte dan deretan chunk (Length, Type, Data, CRC-32 atas Type+Data). Aliran zlib hasil penyaringan terdistribusi di satu atau lebih chunk IDAT. OptiPNG/ZopfliPNG mengecilkan berkas tanpa rugi lewat reduksi palet, uji filter, dan Deflate iteratif Zopfli.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Validasi signature 8 byte dan gabungkan seluruh chunk IDAT. 2. Dekompresi zlib lalu terapkan invers filter per baris. 3. Untuk optimasi ukuran: reduksi kanal alpha tak terpakai/palet ≤ 256 warna, lalu rekompresi dengan Zopfli.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ikon RGBA 128×128 (4 bpp) berdata mentah 128×(1+512) = 65.664 byte, bila ber-alpha 255 penuh dan hanya 42 warna unik, dapat diubah ke Indexed Palette (1 bpp + PLTE 126 byte) menjadi 16.512 byte (~4× lebih kecil sebelum Deflate), plus penghematan 5–10% lagi dari Zopfli. Latihan: Jika chunk PLTE menyimpan 16 warna RGB (3 byte/warna), berapa nilai Length-nya dan bagian mana yang dihitung CRC-32-nya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada struktur chunk PNG dan optimasi nirlaba; animasi APNG di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup studi kasus citra PNG sebelum pengujian integritas sistem di Bab 16. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.27; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §7.7.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung CRC-32 chunk PNG atas bagian Data saja tanpa menyertakan 4 byte Type.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Pengkodean Entropi dalam Kompresi Video (MPEG, H.264/AVC, HEVC, VVC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tahap pengkodean entropi nirlaba pada video: zigzag scan + run-level VLC, CAVLC, CABAC pada H.264/HEVC, serta multi-symbol arithmetic coding di AV1/VVC.</p>
<details>
<summary><h3>A. Peran Tahap Pengkodean Simbol Akhir Setelah Prediksi dan Transformasi Video</h3></summary>
<p><strong>Catatan:</strong> Fokus: Peran Tahap Pengkodean Simbol Akhir Setelah Prediksi dan Transformasi Video.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memposisikan pengkodean entropi sebagai tahap nirlaba terakhir sesudah prediksi dan kuantisasi rugi pada codec video.</p>
<h4>Poin bahasan</h4>
<ul><li>Rantai codec video: Prediksi → Transformasi → Kuantisasi (rugi) → Pengkodean Entropi (nirlaba)</li><li>Blok residual terkuantisasi didominasi angka nol di frekuensi tinggi</li><li>Kontribusi pengkodean entropi: 10–20% penghematan bitrate tanpa mengurangi PSNR</li><li>Sintaks yang disandikan: mode blok, vektor gerak (MVD), bendera, dan koefisien</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam codec video hibrida, kehilangan informasi hanya terjadi saat kuantisasi. Pengkode entropi memampatkan elemen sintaks diskret secara nirlaba mutlak agar rekonstruksi dekoder identik bit-demi-bit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pisahkan sintaks seragam (bypass) dari sintaks berkonteks miring. 2. Urutkan koefisien 2D ke 1D agar angka nol mengelompok di ekor. 3. Sandikan via VLC atau CABAC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Blok DCT 8×8 terkuantisasi sering hanya punya 4 koefisien tak-nol dan 60 nol. Alih-alih 64×12 = 768 bit mentah, zigzag + run-level + CABAC menyandikannya dalam ~18–25 bit (&gt; 96% hemat). Latihan: Mengapa kesalahan 1 bit pada tahap pengkodean entropi video merusak seluruh sisa slice meskipun tahap kuantisasi benar?</p>
<h4>Batas Cakupan</h4>
<p>Membahas pengkodean entropi nirlaba; matematika DCT, estimasi gerak, dan kuantisasi rugi di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kode prefix dan aritmetik (Bab 4–9) ke standar video (14.B–14.E). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §9.1–§9.4; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.8 &amp; §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengira CABAC atau CAVLC bersifat rugi (lossy); tahap ini 100% nirlaba atas koefisien terkuantisasi.</p>
</details>
<details>
<summary><h3>B. Run-Level Coding, Zigzag Scan, dan Tabel VLC Klasik pada MPEG-2/H.263</h3></summary>
<p><strong>Catatan:</strong> Fokus: Run-Level Coding, Zigzag Scan, dan Tabel VLC Klasik pada MPEG-2/H.263.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan pemindaian zigzag pada blok 4×4/8×8 dan menyandikan pasangan (Run, Level) dengan tabel VLC + EOB.</p>
<h4>Poin bahasan</h4>
<ul><li>Zigzag scan: memindai diagonal dari frekuensi rendah (kiri-atas) ke tinggi (kanan-bawah)</li><li>Pasangan (Run, Level): Run = jumlah nol mendahului; Level = nilai tak-nol</li><li>End-of-Block (EOB): memutus seluruh sisa nol hingga akhir blok</li><li>Tabel VLC 2D statis dan kode Escape untuk pasangan langka</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemindaian zigzag mengubah blok 2D menjadi vektor 1D, lalu menyandikan deretan pasangan (Run, Level) memakai tabel Huffman 2D statis (plus Escape bila di luar tabel) dan menutupnya dengan EOB.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pindai matriks menurut urutan zigzag. 2. Hitung nol sebelum tiap koefisien tak-nol untuk pasangan (Run, Level). 3. Tutup dengan EOB. 4. Petakan ke tabel VLC (+ 1 bit tanda).</p>
<h4>Contoh &amp; latihan</h4>
<p>Blok 4×4 dengan baris atas [12, -3, 0, 0], baris kedua [4, 0, 0, 0], sisanya 0: urutan zigzag awal adalah 12, -3, 4, 0, 0, ... → pasangan (0, 12), (0, -3), (0, 4), EOB! Latihan: Ubah matriks 4×4 yang hanya bernilai tak-nol di (0,0)=9, (0,1)=-2, dan (1,1)=1 menjadi urutan zigzag dan daftar (Run, Level) + EOB.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada run-level VLC klasik MPEG-2/H.263.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar historis sebelum CAVLC dan CABAC (14.C–14.D). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §9.4–§9.6; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.8.</p>
<h4>Kesalahan umum</h4>
<p>Menyandikan nol di ekor blok sebagai (Run, 0) alih-alih langsung menutup dengan EOB.</p>
</details>
<details>
<summary><h3>C. CAVLC (Context-Adaptive Variable-Length Coding) pada H.264/AVC Baseline</h3></summary>
<p><strong>Catatan:</strong> Fokus: CAVLC (Context-Adaptive Variable-Length Coding) pada H.264/AVC Baseline.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguraikan CAVLC yang memilih tabel VLC secara adaptif berdasarkan konteks blok tetangga.</p>
<h4>Poin bahasan</h4>
<ul><li>Lima elemen CAVLC: coeff_token, tanda TrailingOnes, Level (mundur), total_zeros, dan run_before</li><li>Pemilihan 1 dari 4 tabel coeff_token dari konteks nC = rata-rata tetangga atas &amp; kiri</li><li>TrailingOnes: maksimal 3 nilai ±1 terakhir pada urutan zigzag</li><li>Pengkodean mundur Level dengan ukuran tabel sufiks adaptif</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>CAVLC H.264/AVC menyandikan blok 4×4 lewat coeff_token (TotalCoeffs, TrailingOnes) memakai tabel VLC yang dipilih oleh konteks nC tetangga, diikuti tanda TrailingOnes, Level sisa secara mundur, total_zeros, dan run_before.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung nC dari blok kiri &amp; atas untuk pilih tabel coeff_token. 2. Hitung TotalCoeffs dan TrailingOnes (maks 3). 3. Sandikan tanda TrailingOnes, lalu Level mundur, total_zeros, dan run_before.</p>
<h4>Contoh &amp; latihan</h4>
<p>Blok zigzag [0, 3, -1, 0, 1, 0, -1, 0, ...]: TotalCoeffs = 4, tiga nilai terakhir ±1 sehingga TrailingOnes = 3, dan total_zeros sebelum indeks 6 = 3 (indeks 0, 3, 5). Diproses mundur: run_before = [1, 1, 0] (sisa 1 nol untuk koefisien pertama tersirat). Latihan: Tentukan TotalCoeffs, TrailingOnes, dan total_zeros untuk [5, -2, 0, 1, 1, 0, 0, ...].</p>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur CAVLC H.264/AVC.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan dari VLC statis (14.B) ke CABAC (14.D). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §9.10; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.8.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung TrailingOnes lebih dari 3; pada H.264 batas maksimal TrailingOnes ialah 3.</p>
</details>
<details>
<summary><h3>D. CABAC pada H.264/AVC dan H.265/HEVC: Binarisasi, Model Konteks, dan M-Coder</h3></summary>
<p><strong>Catatan:</strong> Fokus: CABAC pada H.264/AVC dan H.265/HEVC: Binarisasi, Model Konteks, dan M-Coder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melacak tiga tahap CABAC serta optimasi pengelompokan bypass bins pada H.265/HEVC.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga tahap CABAC: Binarisasi → Pemodelan Konteks → M-Coder bebas-perkalian</li><li>Bypass mode (p = 0,5 tetap): untuk tanda ± dan sufiks Exp-Golomb tanpa akses konteks</li><li>Optimasi HEVC: memindai seluruh regular bins dulu baru seluruh bypass bins per sub-blok</li><li>Penghematan 9–14% bitrate dibanding CAVLC pada kualitas setara</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>CABAC menggabungkan binarisasi (Bab 9.B), ratusan model konteks biner adaptif, dan M-Coder (Bab 9.C). HEVC meningkatkan throughput perangkat keras dengan mengelompokkan bypass bins (tanda dan sisa Exp-Golomb) di akhir sub-blok 4×4.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Binarisasi sintaks. 2. Untuk regular bin: pilih ctxIdx, jalankan EncodeBin(bin, ctxIdx). 3. Untuk bypass bin: jalankan EncodeBypass(bin) (cukup geser low tanpa pembaruan konteks).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada HEVC, alih-alih mencampur regular bin dan bypass bin per koefisien, semua bendera signifikansi dan greater-than-1 diproses dulu, lalu semua tanda ± dan sisa Exp-Golomb diproses sebagai blok bypass berurutan agar dekoder memproses banyak bypass bin per siklus. Latihan: Mengapa pengelompokan bypass bins mempercepat dekoder CABAC perangkat keras?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pipa entropi CABAC H.264/HEVC; struktur partisi video di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan langsung Bab 9.B–9.C ke standar video industri. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.15 &amp; §9.10; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.6 &amp; §4.8.</p>
<h4>Kesalahan umum</h4>
<p>Memakai regular context-coded bin untuk tanda positif/negatif koefisien DCT yang berpeluang seimbang 50:50.</p>
</details>
<details>
<summary><h3>E. Evolusi Kompresi Video Modern (VVC/AV1): Multi-Symbol Arithmetic Coding</h3></summary>
<p><strong>Catatan:</strong> Fokus: Evolusi Kompresi Video Modern (VVC/AV1): Multi-Symbol Arithmetic Coding.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan CABAC biner pada H.266/VVC dengan Multi-Symbol Arithmetic Coding (hingga 16 simbol) pada AV1.</p>
<h4>Poin bahasan</h4>
<ul><li>H.266/VVC: CABAC biner dengan pembatasan ketat regular bins per blok untuk 8K</li><li>AV1: beralih ke pengkode aritmetik multi-simbol hingga 16 simbol dengan CDF 15-bit</li><li>Pemangkasan rantai dependensi serial: 1 simbol 8-kandidat = 1 langkah (bukan 3 bin)</li><li>Pembaruan CDF adaptif cepat (ECDF) tanpa perkalian penuh</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>VVC membatasi anggaran regular bins CABAC biner, sedangkan AV1 memakai pengkode aritmetik multi-simbol (≤ 16 simbol, CDF 15-bit) agar satu siklus aritmetik langsung menyandikan keputusan multi-nilai dan memangkas dependensi serial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Identifikasi batas siklus dekoder pada resolusi 4K/8K. 2. Pada VVC: batasi regular bins dan arahkan sisanya ke bypass. 3. Pada AV1: gabungkan 2–4 bit keputusan ke satu alfabet CDF ≤ 16.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk mode prediksi 8-kandidat (3 bit), CABAC biner butuh 3 langkah M-Coder berantai, sedangkan multi-symbol arithmetic coding AV1 menyelesaikannya dalam 1 pembaruan CDF 15-bit (~3× lebih sedikit dependensi serial). Latihan: Jelaskan kompromi ukuran tabel konteks dan kecepatan antara pengkode biner (alfabet 2) dan multi-simbol (alfabet 16).</p>
<h4>Batas Cakupan</h4>
<p>Membahas arsitektur pengkode entropi VVC/AV1; transformasi dan filter loop tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 14 dan menyambung ke desain throughput dekoder di Bab 17.A. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.6–§4.8; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.15.</p>
<h4>Kesalahan umum</h4>
<p>Memakai alfabet multi-simbol terlalu besar (mis. 256) di hardware video, yang memperlambat pembaruan CDF per siklus.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Kompresi Berbasis Konteks, BWT, dan Format Modern (bzip2, LZMA, Zstandard)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas BWT + MTF pada bzip2, LZMA (7-Zip) dengan range coder, Zstandard (LZ77 + tANS/FSE), serta pengantar PPM.</p>
<details>
<summary><h3>A. Transformasi Burrows-Wheeler (BWT) dan Pembalikan Reversibel tanpa Kamus</h3></summary>
<p><strong>Catatan:</strong> Fokus: Transformasi Burrows-Wheeler (BWT) dan Pembalikan Reversibel tanpa Kamus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan transformasi maju dan invers BWT pada blok teks serta memahami pembalikan lewat LF-mapping.</p>
<h4>Poin bahasan</h4>
<ul><li>BWT memermutasi blok agar huruf ber-konteks kanan serupa berkumpul berdampingan</li><li>Langkah maju: urutkan N rotasi siklis, keluarkan kolom terakhir L dan indeks asli I</li><li>Invers BWT via LF-mapping: kemunculan ke-k di L cocok dengan kemunculan ke-k di F = sort(L)</li><li>Kompleksitas O(N) menggunakan Suffix Array di implementasi nyata</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>BWT mengurutkan N rotasi siklis S secara leksikografis dan menghasilkan kolom terakhir L serta indeks baris asli I. Karena F = sort(L), pemetaan LF[j] menghubungkan tiap elemen L[j] ke posisinya di F sehingga S pulih dalam O(N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Urutkan N rotasi siklis S; simpan L dan indeks I. 2. Invers: hitung F = sort(L) dan bangun vektor LF-mapping T. 3. Mulai idx = I, ulangi N kali: ambil L[idx], perbarui idx = T[idx], lalu balik urutan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk S = 'BANANA' (N=6), rotasi terurut: (0) ABANAN, (1) ANABAN, (2) ANANAB, (3) BANANA [I=3], (4) NABANA, (5) NANABA → L = 'NNBAAA', I = 3; F = 'AAABNN'. Vektor T = [4, 5, 3, 0, 1, 2]. Mulai idx=3: A→N→A→N→A→B → dibalik menjadi 'BANANA'! Latihan: Hitung keluaran BWT (L, I) untuk S = 'MISSIS' dan verifikasi inversinya memakai LF-mapping.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada mekanika BWT; konstruksi Suffix Array O(N) merujuk literatur algoritma string.</p>
<h4>Keterkaitan</h4>
<p>Menjadi tahap pertama rantai bzip2 pada Subbab 15.B. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §6.4; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.19.</p>
<h4>Kesalahan umum</h4>
<p>Mengira BWT sendiri sudah memperkecil ukuran data; BWT hanya mengurutkan ulang blok berukuran tetap N + 1 indeks I.</p>
</details>
<details>
<summary><h3>B. Move-to-Front (MTF), Zero-Run-Length, dan Rantai bzip2</h3></summary>
<p><strong>Catatan:</strong> Fokus: Move-to-Front (MTF), Zero-Run-Length, dan Rantai bzip2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melacak transformasi Move-to-Front (MTF) dan pengkodean RUNA/RUNB yang melengkapi BWT pada format bzip2.</p>
<h4>Poin bahasan</h4>
<ul><li>MTF: keluarkan indeks posisi simbol di daftar alfabet lalu geser simbol ke indeks 0</li><li>Sinergi BWT + MTF: run huruf di L berubah menjadi deretan panjang angka 0</li><li>RLE0 bzip2: menyandikan run angka 0 dalam bijective base-2 memakai RUNA (1) dan RUNB (2)</li><li>Tahap akhir bzip2: multi-table Canonical Huffman</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>MTF mengubah lokalitas karakter hasil BWT menjadi indeks kecil yang didominasi 0. Format bzip2 menyandikan deretan angka 0 memakai bijective base-2 (RUNA=1, RUNB=2) lalu mengompresinya dengan beberapa tabel Huffman kanonik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Inisialisasi daftar alfabet MTF. 2. Untuk tiap karakter c: keluarkan indeks pos(c), geser c ke indeks 0. 3. Ganti run angka 0 dengan kode RUNA/RUNB, lalu kompres dengan Huffman kanonik.</p>
<h4>Contoh &amp; latihan</h4>
<p>MTF pada L = 'NNBAAA' dengan daftar awal ['A', 'B', 'N']: 'N'→2 ['N','A','B']; 'N'→0; 'B'→2 ['B','N','A']; 'A'→2 ['A','B','N']; 'A'→0; 'A'→0. Hasil = [2, 0, 2, 2, 0, 0]. Run 5 nol dalam RUNA(1)/RUNB(2) (5 = 1·1 + 2·2) ditulis 'RUNA, RUNB'. Latihan: Terapkan MTF pada 'AAABBBCCC' dengan daftar awal ['A', 'B', 'C'].</p>
<h4>Batas Cakupan</h4>
<p>Membahas rantai BWT → MTF → RLE0 → Huffman di bzip2.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 15.A dan membandingkan bzip2 dengan LZMA (15.C) serta zstd (15.D). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §6.4; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.19.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bzip2 memakai pengkodean aritmetik karena rasionya tinggi; bzip2 murni memakai Huffman kanonik multi-tabel.</p>
</details>
<details>
<summary><h3>C. LZMA (7-Zip): Pencocokan Jarak Jauh, Slot Konteks, dan Range Coder</h3></summary>
<p><strong>Catatan:</strong> Fokus: LZMA (7-Zip): Pencocokan Jarak Jauh, Slot Konteks, dan Range Coder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan arsitektur LZMA yang memadukan kamus LZ77 berukuran megabita dengan range coder berkonteks.</p>
<h4>Poin bahasan</h4>
<ul><li>Jendela kamus raksasa (4 MiB hingga ratusan MiB) dibanding 32 KiB Deflate</li><li>4 register jarak berulang (rep0..rep3) dan state mesin tipe token</li><li>Konteks posisi (posState) untuk prediksi slot panjang/jarak dan literal</li><li>Pengkode akhir: Range Coder biner berescaling tingkat-byte</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>LZMA memadukan LZ77 berjendela besar dengan Range Coder biner berkonteks (state, posState) serta 4 register jarak berulang (rep0..rep3) yang sangat efisien menyandikan struktur berjarak tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Cari kecocokan dalam jendela besar atau periksa rep0..rep3. 2. Sandikan tipe token dan slot via model konteks biner. 3. Keluarkan byte via Range Coder.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada tabel biner ber-record 16-byte atau kode mesin, offset pengulangan sering &gt; 32 KiB (gagal di Deflate) dengan jarak relatif berulang. Register rep0 LZMA menyandikan jarak ulang hanya dalam 2–4 bit, menghemat 25–40% ukuran dibanding Deflate. Latihan: Mengapa register rep0..rep3 sangat efektif pada data tabel atau struct berukuran tetap?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada arsitektur LZMA secara konseptual.</p>
<h4>Keterkaitan</h4>
<p>Membandingkan kompresor berat-rasio (LZMA) dengan kompresor cepat modern zstd (15.D). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.26; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4–§5.6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai jendela LZMA 64 MiB pada perangkat RAM terbatas tanpa menyadari dekoder wajib mengalokasikan seluruh jendela tersebut.</p>
</details>
<details>
<summary><h3>D. Zstandard (zstd): LZ77 Cepat + Finite State Entropy (tANS) + Kamus Terlatih</h3></summary>
<p><strong>Catatan:</strong> Fokus: Zstandard (zstd): LZ77 Cepat + Finite State Entropy (tANS) + Kamus Terlatih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan desain Zstandard (RFC 8878) yang memadukan LZ77 cepat, tANS/FSE, dan kamus terlatih.</p>
<h4>Poin bahasan</h4>
<ul><li>Pemisahan aliran: Literal (Huffman paralel 4-aliran) dan Sequences (FSE/tANS)</li><li>FSE (Finite State Entropy): implementasi tANS bebas perkalian/pembagian di dekoder</li><li>3 repeat offsets + dukungan jendela besar</li><li>Dictionary Mode: kamus terlatih eksternal untuk memampatkan ribuan pesan kecil (&lt; 1 KiB)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Zstandard (RFC 8878) memisahkan keluaran LZ77 menjadi blok Literal (Huffman) dan aliran Sequence (LitLen, Offset, MatchLen via FSE/tANS), serta mendukung kamus eksternal terlatih untuk pesan-pesan kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jalankan LZ77 pada blok ≤ 128 KiB menjadi literal dan sequence. 2. Kompres literal dengan Huffman dan 3 komponen sequence dengan FSE/tANS. 3. Latih kamus eksternal (64–112 KiB) bila mengompresi pesan kecil sejenis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pesan JSON 250 byte dikompresi gzip hanya turun ke ~180 byte. Dengan kamus terlatih zstd (memuat kunci JSON umum dan tabel FSE bawaan), pesan yang sama menyusut ke ~45–65 byte sejak byte pertama! Latihan: Mengapa zstd memilih Huffman untuk aliran literal tetapi FSE/tANS untuk aliran sequence?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada arsitektur pengkodean entropi zstd RFC 8878.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan tANS/rANS (Bab 9.D) ke standar industri modern penerus Deflate (Bab 12). Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4–§5.6; RFC 8878 (Zstandard Compression and the 'application/zstd' Media Type).</p>
<h4>Kesalahan umum</h4>
<p>Memakai kamus terlatih zstd tanpa menyamakan versi dan ID kamus antara enkoder dan dekoder.</p>
</details>
<details>
<summary><h3>E. Pengenalan Singkat Prediction by Partial Matching (PPM) dan Kompleksitas Memori</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengenalan Singkat Prediction by Partial Matching (PPM) dan Kompleksitas Memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan prediksi konteks orde-k pada PPM beserta mekanisme escape dan exclusion.</p>
<h4>Poin bahasan</h4>
<ul><li>PPM: memprediksi simbol dari konteks k karakter sebelumnya memakai pengkode aritmetik</li><li>Mekanisme escape: jika simbol belum muncul di orde-k, kirim Escape lalu turun ke orde k-1 (hingga orde -1)</li><li>Prinsip Exclusion: kecualikan simbol yang sudah ada di orde lebih tinggi agar peluang orde bawah rapat</li><li>Trade-off: rasio teks sangat tinggi namun trie konteks boros RAM dan lambat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>PPM memadukan model Markov orde terbatas (k turun ke 0 lalu -1) dengan pengkode aritmetik. Simbol baru memicu Escape ke orde lebih rendah sambil mengecualikan (exclusion) simbol yang sudah muncul di orde atas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Cek konteks orde-k: jika simbol ada, sandikan via aritmetik. 2. Jika tidak ada, sandikan Escape, aktifkan exclusion, dan turun ke k - 1 (hingga orde -1 seragam). 3. Perbarui hitungan konteks k..0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di konteks orde-2 'th' dengan {'e':3, 'a':1, 'Escape':1}, peluang 'e' ialah 3/5 = 0,60. Jika muncul 'i', enkoder mengirim Escape (1/5 = 0,20) lalu turun ke orde-1 'h' sambil mengecualikan 'e' dan 'a' dari penyebut! Latihan: Jika di konteks 'in' terdapat {'g':4, 't':2, 'Escape':1} dan simbol berikutnya 'g', berapa peluang yang dipakai pengkode aritmetik?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan ringkas mekanisme PPM dan trade-off memorinya.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi teknik berbasis konteks bersama BWT (15.A–15.B) sebelum aspek sistem di Bab 16–18. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §6.3; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.17.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan exclusion saat turun orde sehingga ruang probabilitas terbuang untuk simbol yang mustahil muncul.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Arsitektur Bitstream, Portabilitas, dan Integritas Data Terkompresi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas lapisan bit dan byte pada berkas terkompresi: pengemasan bit LSB-first vs MSB-first, byte-stuffing, framing akses acak, checksum deteksi galat, serta keamanan kompresi.</p>
<details>
<summary><h3>A. Pengemasan Bit (Bit-Packing): Urutan Bit LSB-First (Deflate) vs MSB-First (JPEG/Video)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengemasan Bit (Bit-Packing): Urutan Bit LSB-First (Deflate) vs MSB-First (JPEG/Video).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis dan membaca aliran bit secara portabel antar-arsitektur dengan membedakan konvensi LSB-first dan MSB-first.</p>
<h4>Poin bahasan</h4>
<ul><li>LSB-first (Deflate/ZIP): bit baru masuk ke bit rendah byte; MSB-first (JPEG/MPEG/bzip2): masuk dari MSB</li><li>Aturan Deflate RFC 1951: header/extra bits LSB-first, kata kode Huffman kanonik MSB-first</li><li>Implementasi BitWriter dan BitReader dengan akumulator 64-bit</li><li>Flush akhir dengan padding nol pada sisa bit byte terakhir</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>BitWriter menampung bit di akumulator `bit_buf` bersama `bit_cnt`. Pada LSB-first, `bit_buf |= val &lt;&lt; bit_cnt` dan tiap 8 bit terbawah dikeluarkan ke aliran byte; pada MSB-first, bit terdepan menempati posisi tertinggi terlebih dulu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. LSB-first: `bit_buf |= (val &amp; mask) &lt;&lt; bit_cnt; bit_cnt += n`; keluarkan `bit_buf &amp; 0xFF` tiap `bit_cnt &gt;= 8`. 2. Untuk kata kode Huffman di Deflate, balik urutan l bit sebelum memanggil write_bits LSB-first. 3. Flush sisa bit dengan padding 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Deflate (LSB-first): tulis BFINAL=1 (1 bit '1'), BTYPE=01 (2 bit, nilai 1), lalu kata kode Huffman '0110' (ditulis bit '0','1','1','0' berurutan dari posisi 3..6). Bit 6..0 = `0b0110011` = `0x33` (dengan bit ke-7 = 0). Latihan: Tentukan nilai byte pertama (hex) pada konvensi MSB-first jika bit berurutan adalah '1', '01', '0110' + 1 bit padding '0'.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada lapisan pengemasan bit di memori/berkas; protokol jaringan fisik di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen dasar wajib bagi Huffman, Deflate, dan proyek akhir (Bab 5, 12, 18). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2 &amp; §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan urutan bit kata kode Huffman dengan extra bits di Deflate.</p>
</details>
<details>
<summary><h3>B. Penyisipan Byte (Byte-Stuffing) dan Penghindaran Kode Penanda (Marker Emulation)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penyisipan Byte (Byte-Stuffing) dan Penghindaran Kode Penanda (Marker Emulation).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan byte-stuffing atau emulation prevention untuk mencegah payload terkompresi menyerupai marker sinkronisasi.</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah marker emulation: bitstream acak membentuk `0xFF 0xD9` (JPEG) atau `0x000001` (H.264)</li><li>JPEG: sisipkan `0x00` setelah setiap `0xFF` dalam aliran entropi</li><li>H.264/HEVC NAL: sisipkan `0x03` sebelum byte ketiga pada `0x00 0x00 0x00/01/02/03`</li><li>Overhead sangat kecil (~1/256 pada JPEG, jauh lebih kecil pada 3-byte H.264)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat marker blok disisipkan langsung di aliran byte, byte-stuffing menyisipkan byte pelarian (`0x00` setelah `0xFF` di JPEG; `0x03` setelah `0x00 0x00` di H.264/HEVC) di enkoder dan menghapusnya di dekoder sebelum dekode entropi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pindai aliran byte entropi; sisipkan byte pelarian setiap pola pemicu muncul. 2. Di dekoder, hapus byte pelarian tepat sebelum mengumpan bitstream ke dekoder entropi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aliran CABAC `4A 00 00 01 7F 00 00 03 9B` di-stuff menjadi `4A 00 00 03 01 7F 00 00 03 03 9B` — perhatikan `00 00 03` asli juga disisipi `03` agar tidak terhapus dekoder! Latihan: Lakukan byte-stuffing gaya JPEG pada `12 FF 34 FF FF 00` dan tunjukkan pemulihannya.</p>
<h4>Batas Cakupan</h4>
<p>Membahas byte-stuffing JPEG dan video NAL; framing panjang eksplisit (PNG) tidak memerlukannya.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi aliran bit video (Bab 14) dan dibandingkan dengan framing panjang (16.C). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §9.10 &amp; §7.3; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.8.</p>
<h4>Kesalahan umum</h4>
<p>Lupa men-stuff byte pelarian itu sendiri (seperti `00 00 03` atau `FF 00`), yang membuat dekoder menghapus data sah.</p>
</details>
<details>
<summary><h3>C. Pembingkaian Blok (Framing), Sinkronisasi Ulang, dan Akses Acak Terindeks</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pembingkaian Blok (Framing), Sinkronisasi Ulang, dan Akses Acak Terindeks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pembingkaian blok independen beserta seek table untuk mendukung dekompresi paralel dan akses acak.</p>
<h4>Poin bahasan</h4>
<ul><li>Kendala aliran tunggal (.gz): membaca offset akhir butuh dekompresi dari awal</li><li>BGZF &amp; zstd seekable format: pecah ke blok independen (mis. 64 KiB–1 MiB)</li><li>Trade-off ukuran blok: akses acak/paralelisme vs kehilangan riwayat LZ77 di batas blok</li><li>Seek table di akhir arsip untuk lompatan O(log N_blok)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan membungkus potongan B_blok ke frame kompresi mandiri dan mencatat pasangan (compressed_offset, uncompressed_offset) di seek table, dekoder dapat melompat ke posisi mana pun dan mendekompresi paralel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Reset kamus/entropi setiap batas B_blok. 2. Catat offset terkompresi dan asli tiap blok ke seek table. 3. Untuk akses posisi P, cari bloknya via binary search dan dekompresi blok itu saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Berkas 1 GiB dibagi menjadi 1.024 blok @ 1 MiB (~200 KiB terkompresi/blok): seek table 1.024 entri (8 byte) hanya memakan 8 KiB! Membaca posisi 750 MB cukup mendekompresi 1 MiB (~2 ms) alih-alih 715 MiB (~1,5 s). Latihan: Hitung jumlah entri dan ukuran seek table (16 byte/entri) untuk berkas 512 MiB yang dipecah per 256 KiB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada framing tingkat format arsip.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kontainer ZIP/gzip (Bab 12) dan zstd (15.D) dengan performa paralel di Bab 17. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Memecah blok terlalu kecil (mis. 512 byte) tanpa kamus bersama, yang merusak rasio LZ77.</p>
</details>
<details>
<summary><h3>D. Deteksi Galat Aliran Terkompresi: CRC-32 vs Adler-32 dan Dampak Propagasi Galat</h3></summary>
<p><strong>Catatan:</strong> Fokus: Deteksi Galat Aliran Terkompresi: CRC-32 vs Adler-32 dan Dampak Propagasi Galat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis propagasi galat pada aliran terkompresi serta membandingkan kekuatan deteksi CRC-32 dan Adler-32.</p>
<h4>Poin bahasan</h4>
<ul><li>Propagasi galat masif: 1 bit rusak menggeser batas VLC/Aritmetik atau offset salinan LZ77</li><li>CRC-32 (gzip/ZIP/PNG): pembagian polinomial GF(2), kuat untuk burst error &amp; pesan pendek</li><li>Adler-32 (zlib): penjumlahan cepat mod 65521, tetapi lemah pada pesan pendek (&lt; 100 byte)</li><li>Wajib memverifikasi checksum atas data hasil dekompresi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Galat bit tunggal pada aliran terkompresi merusak seluruh sisa blok akibat pergeseran batas bit dan salinan LZ77. Karenanya standar menambahkan CRC-32 (kuat pada semua panjang) atau Adler-32 (cepat namun entropi bit atasnya rendah pada pesan sangat pendek).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Verifikasi checksum pada data hasil dekompresi. 2. Hindari Adler-32 sendirian untuk payload &lt; 100 byte; gunakan CRC-32.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 'AAAA' vs 'AAAB' (4 byte): Adler-32 hanya mengubah A dari 261 ke 262 sehingga separuh bit atas tetap nol. Sebaliknya, CRC-32 membalik ~16 dari 32 bit secara merata! Latihan: Mengapa 1 bit rusak di awal blok Deflate jauh lebih fatal dibanding 1 bit rusak di data mentah tak-terkompresi?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada checksum integritas; ECC saluran (LDPC) di luar cakupan Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan pilihan checksum gzip/ZIP (12.D–12.E) dan zlib/PNG (13.D–13.E). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25 &amp; §6.27; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2 &amp; §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap aliran gagal checksum masih aman dipakai sebagian tanpa menandai korup.</p>
</details>
<details>
<summary><h3>E. Keamanan Kompresi: Serangan Bom Kompresi (Zip Bomb) dan Kebocoran Panjang (CRIME/BREACH)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Keamanan Kompresi: Serangan Bom Kompresi (Zip Bomb) dan Kebocoran Panjang (CRIME/BREACH).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memitigasi kerentanan zip bomb (DoS memori/disk) dan saluran samping panjang terkompresi (CRIME/BREACH).</p>
<h4>Poin bahasan</h4>
<ul><li>Zip Bomb: berkas kecil membengkak hingga ~1032:1 per lapis Deflate (atau jauh lebih besar bila berlapis)</li><li>CRIME/BREACH: mencuri rahasia (token CSRF) dengan menyandingkan tebakan penyerang di jendela LZ77 lalu mengamati ukuran terkompresi</li><li>Mitigasi Zip Bomb: batasi byte keluaran aktual, rasio maks, dan kedalaman rekursi arsip</li><li>Mitigasi CRIME/BREACH: jangan kompresi rahasia bersama input penyerang dalam satu aliran</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Zip Bomb memanfaatkan RLE tumpang-tindih LZ77 untuk menghabiskan RAM/disk saat dekompresi, sementara CRIME/BREACH memanfaatkan fakta bahwa kecocokan LZ77 antara tebakan penyerang dan rahasia memperkecil ukuran payload terenkripsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Terapkan batas keras `max_uncompressed_bytes` dan batas rasio saat streaming dekompresi (jangan percaya ukuran header). 2. Nonaktifkan kompresi HTTP/TLS pada halaman yang menggabungkan rahasia dan parameter pengguna.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika respons memuat `token=x9K2m` dan URL penyerang `q=token=x9`, LZ77 mencocokkan `token=x9` (ukuran menyusut beberapa byte) vs `q=token=x8` (lebih besar), membocorkan rahasia satu huruf per permintaan! Latihan: Mengapa memeriksa ukuran berkas unggahan gzip (100 KB) tidak cukup mencegah habisnya RAM saat `gzip.decompress()`?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada ancaman keamanan yang berakar pada algoritma kompresi.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan mekanika LZ77 (Bab 10.C, 12) dengan pengujian aman di Bab 17.E. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; RFC 8878 §8 (Security Considerations).</p>
<h4>Kesalahan umum</h4>
<p>Mempercayai bidang `uncompressed_size` pada header ZIP/gzip untuk validasi kuota sebelum ekstraksi.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Perancangan Sistem, Tolok Ukur Kinerja, dan Rekayasa Implementasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas optimasi dekoder tabel cepat, penyetelan level kompresi, penanganan data tak-terkompresi, benchmarking korpus Silesia, serta uji properti dan fuzzing.</p>
<details>
<summary><h3>A. Desain Struktur Data Dekoder Cepat: Lookup Table Bertingkat dan SIMD/Branchless</h3></summary>
<p><strong>Catatan:</strong> Fokus: Desain Struktur Data Dekoder Cepat: Lookup Table Bertingkat dan SIMD/Branchless.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang dekoder Huffman kanonik cepat memakai tabel pencarian dua tingkat (two-level lookup table).</p>
<h4>Poin bahasan</h4>
<ul><li>Loop FirstCode bit-demi-bit memicu salah prediksi cabang CPU</li><li>Tabel utama 2^W_root (mis. W_root = 9 atau 10 bit, muat di L1 cache)</li><li>Kata kode l ≤ W_root langsung selesai dalam 1 akses O(1) tanpa cabang</li><li>Kata kode l &gt; W_root diarahkan ke sub-tabel tingkat kedua</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dekoder tabel membaca W_root bit terdepan dari register 64-bit untuk mengindeks `table[peek]`. Jika l ≤ W_root, entri langsung mengembalikan `(simbol, l)`; jika l &gt; W_root, entri menunjuk ke sub-tabel kecil berindeks sisa bit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pilih W_root = 9–10 bit; replikasi tiap simbol berpanjang l ≤ W_root ke 2^(W_root - l) slot. 2. Buat sub-tabel untuk l &gt; W_root. 3. Refill akumulator 64-bit dan akses array tanpa cabang per bit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada W_root = 4 bit (16 slot) untuk {A:'0'(1), B:'10'(2), C:'110'(3), D:'111'(3)}: slot 0000..0111 (8 slot) → (A,1); 1000..1011 (4 slot) → (B,2); 1100..1101 → (C,3); 1110..1111 → (D,3). Satu akses array mendekode langsung! Latihan: Jika W_root = 9 bit (512 slot) dan suatu simbol berpanjang l = 4 bit, berapa slot berurutan yang menunjuk ke simbol itu?</p>
<h4>Batas Cakupan</h4>
<p>Membahas struktur tabel pencarian Huffman; SIMD AVX2/NEON hanya dirujuk prinsipnya.</p>
<h4>Keterkaitan</h4>
<p>Mempercepat dekoder FirstCode (5.C) untuk target throughput Bab 17.D. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.9; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2.2.</p>
<h4>Kesalahan umum</h4>
<p>Membuat tabel datar 2^15 = 32.768 entri per blok Dinamis Deflate yang lambat dibangun ulang.</p>
</details>
<details>
<summary><h3>B. Penyetelan Trade-off Kecepatan vs Rasio (Level Kompresi 1–9 dan Parameter Jendela)</h3></summary>
<p><strong>Catatan:</strong> Fokus: Penyetelan Trade-off Kecepatan vs Rasio (Level Kompresi 1–9 dan Parameter Jendela).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyetel parameter enkoder (max_chain, lazy_match, strategi) untuk menyeimbangkan kecepatan dan rasio.</p>
<h4>Poin bahasan</h4>
<ul><li>Asimetri komputasi: level kompresi terutama memengaruhi enkoder, bukan dekoder</li><li>Parameter kendali LZ77: max_chain_length, good_length, nice_length, dan lazy matching</li><li>Level 1 (rantai pendek, tanpa lazy) vs level 6 (seimbang) vs level 9 (rantai panjang)</li><li>Strategi khusus: Z_FILTERED, Z_RLE (untuk PNG scanline), dan Z_HUFFMAN_ONLY</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Level kompresi mengendalikan usaha pencarian kecocokan LZ77 di enkoder (mis. zlib level 1 memakai max_chain=4 tanpa lazy match, level 6 memakai 128 dengan lazy match, level 9 memakai 4096).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Untuk streaming real-time, pilih level 1–4 atau Z_RLE. 2. Untuk distribusi aset statis sekali tulis, pilih level 9 atau Zopfli. 3. Ukur selisih rasio vs waktu pada data target.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada korpus 100 MB, gzip -1 memberi ~37 MB (sangat cepat); gzip -6 memberi ~31 MB (hemat 6 MB); gzip -9 hanya turun ke ~30,6 MB (hemat ekstra 1,3%) namun waktu melonjak &gt; 3×! Latihan: Mengapa mode `Z_HUFFMAN_ONLY` (menonaktifkan LZ77) berguna pada data tertentu dan untuk data apa ia layak dipilih?</p>
<h4>Batas Cakupan</h4>
<p>Membahas penyetelan parameter enkoder Deflate/zstd.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi hash chains (10.E) dan pemilihan blok Deflate (12.B). Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4–§5.6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai level -9 secara default pada pipeline real-time padahal level -3 s.d. -6 memberi &gt; 95% penghematan jauh lebih cepat.</p>
</details>
<details>
<summary><h3>C. Kasus Data Tak Terkompresi (Incompressible Data) dan Mekanisme Stored Block / Bypass</h3></summary>
<p><strong>Catatan:</strong> Fokus: Kasus Data Tak Terkompresi (Incompressible Data) dan Mekanisme Stored Block / Bypass.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendeteksi data tak-terkompresi (acak, terenkripsi, atau sudah terkompresi) dan menerapkan Stored Block agar ukuran tidak membengkak.</p>
<h4>Poin bahasan</h4>
<ul><li>Prinsip lubang merpati: mustahil semua berkas mengecil secara nirlaba</li><li>Data tak-terkompresi: ciphertext AES/ChaCha20, JPEG/MP4/PNG, white noise</li><li>Deteksi cepat lewat magic bytes atau uji B_comp ≥ B_raw per blok</li><li>Fallback Stored/Raw Block menjaga overhead &lt; 0,01–0,5%</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk mencegah pembengkakan akibat memaksa data berentropi penuh melewati Huffman/LZ77, enkoder membandingkan ukuran hasil blok B_comp terhadap B_raw dan mengeluarkan Stored/Raw Block bila B_comp ≥ B_raw.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Lewati berkas ber-magic JPEG/PNG/MP4/ZIP di lapis aplikasi. 2. Di enkoder blok: jika ukuran terkompresi ≥ ukuran asli, batalkan dan tulis Stored/Raw Block.</p>
<h4>Contoh &amp; latihan</h4>
<p>Memaksa video MP4 10 MB melewati Huffman statis tanpa Stored Block membengkakkan ukuran ~50 KB. Dengan Deflate Stored Block (5 byte per 65.535 byte), ekspansi maksimal hanyalah 153 × 5 = 765 byte (&lt; 0,008%). Latihan: Hitung persentase overhead maksimum satu blok Stored Deflate penuh 65.535 byte dengan 5 byte header.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada mekanisme bypass di enkoder; ketakterkompresian Kolmogorov di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan BTYPE=00 Deflate (12.B) dengan hukum dasar Bab 1.A. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §1.1 &amp; §2.5; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §1.1 &amp; §6.25.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba mengompresi ciphertext AES-GCM atau ChaCha20 yang secara statistik seragam tak terkompresi.</p>
</details>
<details>
<summary><h3>D. Metodologi Benchmarking: Corpus Silesia/Calgary, Throughput MB/s, dan Jejak Memori</h3></summary>
<p><strong>Catatan:</strong> Fokus: Metodologi Benchmarking: Corpus Silesia/Calgary, Throughput MB/s, dan Jejak Memori.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang tolok ukur kompresor yang adil memakai korpus standar dan empat metrik utama.</p>
<h4>Poin bahasan</h4>
<ul><li>Korpus standar: Calgary, Canterbury, dan Silesia (~211 MB data heterogen)</li><li>Empat metrik wajib: Rasio Kompresi, MB/s Kompresi, MB/s Dekompresi, Peak RAM</li><li>Hindari bias I/O disk: ukur dari RAM disk (/dev/shm) setelah warm-up</li><li>Pemetaan kurva Pareto (LZ4 vs zstd vs gzip vs LZMA)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Tolok ukur adil mengukur rasio, kecepatan enkode (MB/s), kecepatan dekode (MB/s), dan puncak memori di seluruh korpus heterogen seperti Silesia (~211,9 MB) dari RAM, lalu memetakan hasilnya pada kurva Pareto.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Muat korpus Silesia ke RAM. 2. Ambil median beberapa kali uji untuk tiap level. 3. Verifikasi `sha256(Decode(Encode(x))) == sha256(x)` di luar timer. 4. Laporkan ke-4 metrik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Silesia (~211,9 MB): LZ4 → 100,8 MB (750 / 4.000 MB/s); zstd -3 → 66,7 MB (450 / 1.500 MB/s); gzip -6 → 68,2 MB (35 / 350 MB/s); xz -6 → 52,4 MB (6 / 90 MB/s). Latihan: Hitung total waktu CPU agregat (1× enkode + 100× dekode) untuk 211,9 MB memakai gzip -6 vs zstd -3.</p>
<h4>Batas Cakupan</h4>
<p>Membahas metodologi eksperimental benchmarking kompresor nirlaba.</p>
<h4>Keterkaitan</h4>
<p>Menjadi panduan evaluasi proyek akhir Bab 18.E. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §1.1 &amp; §5.8; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §1.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur kecepatan LZ4 atau zstd pada I/O disk lambat sehingga kecepatan algoritma tertutupi bottleneck disk.</p>
</details>
<details>
<summary><h3>E. Pengujian Properti (Round-Trip Decode(Encode(x)) == x) dan Fuzzing Dekoder</h3></summary>
<p><strong>Catatan:</strong> Fokus: Pengujian Properti (Round-Trip Decode(Encode(x)) == x) dan Fuzzing Dekoder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun uji properti (property-based testing) dan fuzzing untuk menjamin kebenaran serta keamanan dekoder.</p>
<h4>Poin bahasan</h4>
<ul><li>Uji round-trip pada kasus tepi: kosong, 1 byte, 1 simbol berulang, acak, batas blok</li><li>Kasus tepi spesifik: panjang 15 di Huffman, E3/EOF di Aritmetik, l &gt; o di LZ77, cScSc di LZW</li><li>Fuzzing mutasi bitstream (AFL++/libFuzzer): menangkap out-of-bounds read &amp; infinite loop</li><li>Jaminan terminasi aman pada aliran terpotong (truncated stream)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Implementasi kompresor wajib memenuhi (1) `Decode(Encode(x)) == x` untuk semua input sah, dan (2) dekoder berhenti aman dalam waktu berhingga tanpa crash atau pembacaan di luar batas untuk sembarang bitstream rusak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Uji unit kasus tepi (`b''`, `b'A'`, `b'A'*100000`, `os.urandom`). 2. Jalankan property-based testing acak. 3. Fuzz dekoder dengan pembalikan bit dan pemotongan aliran untuk memverifikasi pengecualian aman.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bug klasik dekoder LZ77 saat difuzzing ialah menerima offset &gt; len(out_buffer) dari aliran rusak: tanpa cek `if offset == 0 or offset &gt; len(out): raise Error`, dekoder membaca memori di luar batas! Latihan: Sebutkan 4 kasus uji paling kritis bagi dekoder pengkodean aritmetik integer (Bab 8).</p>
<h4>Batas Cakupan</h4>
<p>Membahas verifikasi kebenaran dan keamanan implementasi kompresor.</p>
<h4>Keterkaitan</h4>
<p>Menjadi syarat lulus uji sebelum merakit proyek integrasi Bab 18. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3–§5; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25.</p>
<h4>Kesalahan umum</h4>
<p>Hanya menguji enkoder-dekoder pada satu berkas teks normal tanpa menguji data biner, berkas kosong, atau input rusak.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Proyek Integrasi Akhir: Merakit Pengkode Hibrida dan Audit Kode Prefix</h2></summary>
<p><strong>Catatan:</strong> Bab penutup memandu perancangan proyek akhir: protokol arsip mini, implementasi Huffman kanonik dan aritmetik 32-bit dari nol, integrasi LZ77, serta evaluasi komparatifnya.</p>
<details>
<summary><h3>A. Perancangan Protokol Arsip Mini: Header, Tabel Kanonik, dan Aliran Data</h3></summary>
<p><strong>Catatan:</strong> Fokus: Perancangan Protokol Arsip Mini: Header, Tabel Kanonik, dan Aliran Data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang spesifikasi format berkas terkompresi mandiri lengkap dengan magic bytes, OrigSize, mode, dan CRC-32.</p>
<h4>Poin bahasan</h4>
<ul><li>Header tetap: Magic ('CMP1', 4B), Mode (1B: Raw/Huff/Arith/LZ77+Huff), Flags (1B), OrigSize (8B), CRC32 (4B)</li><li>Serialisasi tabel: vektor panjang 4-bit (128B) untuk Huffman atau frekuensi terkuantisasi untuk Aritmetik</li><li>Fallback otomatis ke Mode 0 (Raw) bila hasil kompresi ≥ OrigSize</li><li>Menghilangkan ambiguitas padding bit akhir lewat OrigSize di header</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Protokol arsip mini memisahkan header tetap (Magic, Mode, OrigSize, CRC-32) dari payload pengkode. Menyimpan OrigSize memberi batas berhenti eksak bagi dekoder tanpa terpengaruh bit padding nol di byte terakhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Definisikan struct header (`&lt;4sBBQ I`). 2. Hitung CRC-32 data asli. 3. Jalankan pengkode; pakai Mode 0 jika tidak mengecil. 4. Dekoder memvalidasi Magic, mendekode tepat OrigSize byte, dan memverifikasi CRC-32.</p>
<h4>Contoh &amp; latihan</h4>
<p>Data 1.000 byte dengan Mode 1 (Huffman): 18 byte header + 128 byte tabel panjang + ~520 byte payload = 666 byte (hemat 33,4%). Dekoder membaca tepat 1.000 byte lalu mengabaikan sisa padding byte terakhir. Latihan: Tentukan struktur header biner minimal (dalam byte) bila arsip mendukung data hingga 4 GiB, 4 mode, dan CRC-32.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada spesifikasi proyek berkas tunggal di akhir Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan BitWriter (16.A), CRC-32 (16.D), dan Stored fallback (17.C) bagi Subbab 18.B–18.D. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.8 &amp; §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan EOF berkas OS alih-alih OrigSize sehingga bit padding nol ikut terdekode menjadi byte tambahan.</p>
</details>
<details>
<summary><h3>B. Implementasi Pengkode &amp; Dekoder Huffman Kanonik Mandiri dari Nol</h3></summary>
<p><strong>Catatan:</strong> Fokus: Implementasi Pengkode &amp; Dekoder Huffman Kanonik Mandiri dari Nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun modul Huffman kanonik lengkap (termasuk batas L_max = 15 dan dekoder FirstCode) dari nol.</p>
<h4>Poin bahasan</h4>
<ul><li>Penanganan kasus tepi: masukan kosong (0 byte) dan masukan bersimbol tunggal (panjang paksa 1 bit)</li><li>Konstruksi panjang ≤ 15 bit memakai Package-Merge</li><li>Kanonisasi bl_count, next_code, dan tabel FirstCode/FirstSymbol</li><li>Enkode MSB-first per kata kode dan dekode FirstCode atau lookup table</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Implementasi Huffman kanonik mandiri harus menangani masukan kosong serta masukan bersimbol tunggal (memaksa panjang 1 bit agar dekoder tidak terjebak loop panjang 0), membatasi panjang ≤ 15 bit via Package-Merge, dan menyandikan secara kanonik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung freq[0..255]; tangani jumlah simbol aktif ≤ 1 secara khusus. 2. Jalankan Package-Merge (L_max=15). 3. Bangun kode kanonik dan tabel FirstCode. 4. Enkode dan dekode dengan verifikasi round-trip.</p>
<h4>Contoh &amp; latihan</h4>
<p>Masukan 500 byte huruf 'Z' semua dengan panjang paksa 1 bit ('0') menghasilkan 500 bit = 63 byte payload dan mendekode persis 500 byte tanpa infinite loop. Teks 10.000 byte (~75 simbol aktif, L ≈ 4,45) menghasilkan ~5.563 byte payload + 128 byte tabel. Latihan: Tulis pseudocode `build_canonical_table(lengths)` yang menerima 256 panjang dan menghasilkan `codes[256]` serta `first_code[16]`.</p>
<h4>Batas Cakupan</h4>
<p>Merakit implementasi penuh dari algoritma Bab 4, 5, dan 16.A.</p>
<h4>Keterkaitan</h4>
<p>Menjadi baseline pengkode entropi proyek akhir dan backend Subbab 18.D. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2.9–§2.10; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan kata kode bersimbol tunggal berpanjang 0 bit sehingga loop dekoder tidak pernah mengonsumsi bit.</p>
</details>
<details>
<summary><h3>C. Implementasi Pengkode &amp; Dekoder Aritmetik Integer 32-bit Mandiri dari Nol</h3></summary>
<p><strong>Catatan:</strong> Fokus: Implementasi Pengkode &amp; Dekoder Aritmetik Integer 32-bit Mandiri dari Nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengimplementasikan pengkode dan dekoder aritmetik integer 32-bit lengkap dengan rescaling E1/E2/E3 dan flushing.</p>
<h4>Poin bahasan</h4>
<ul><li>Konstanta 32-bit: TOP = 0xFFFFFFFF, HALF = 0x80000000, Q1 = 0x40000000, Q3 = 0xC0000000</li><li>Batas frekuensi total aman T_max ≤ 16.384 agar bebas overflow</li><li>Sinkronisasi loop E1/E2/E3 di enkoder dan dekoder</li><li>Uji keunggulan efisiensi pada data biner miring (95:5)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan register 32-bit dan total frekuensi T ≤ 16.384, pengkode aritmetik menyandikan aliran byte dengan pembagian 64-bit yang aman. Dekoder mencari simbol dari `scaled = ((val - low + 1) * total - 1) // rng` lalu menjalankan E1/E2/E3 identik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Enkoder: perbarui `high`, `low`, jalankan E1/E2/E3 + `output_bit_plus_follow`, tutup dengan flushing. 2. Dekoder: baca 32 bit ke `val`; hitung `scaled`, cari simbol, perbarui `high`/`low`, jalankan E1/E2/E3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 10.000 karakter (9.500 'A', 500 'B'): Huffman 1-simbol memakan ~10.000 bit (1.250 byte), sedangkan pengkode aritmetik 32-bit hanya memakan ~2.870 bit (359 byte, ~0,287 bit/simbol) — hampir 3,5× lebih rapat! Latihan: Verifikasi rumus dekoder `scaled = ((val - low + 1) * total - 1) // rng` pada B=16 (`low=0, high=65535, total=50, cum_A=[0,40], cum_B=[40,50]`) untuk `val = 52428` dan `val = 52427`.</p>
<h4>Batas Cakupan</h4>
<p>Merakit implementasi penuh algoritma Bab 8–9.</p>
<h4>Keterkaitan</h4>
<p>Mengintegrasikan integer rescaling (Bab 8) dan model adaptif (Bab 9.A) untuk dibandingkan dengan 18.B. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §4.4–§4.5; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §5.3.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan `+ 1` dan `- 1` pada rumus `scaled` dekoder yang memicu selisih simbol tepat di batas interval.</p>
</details>
<details>
<summary><h3>D. Integrasi Pra-Pemroses LZ77 Sederhana dengan Pengkode Entropi Belakang</h3></summary>
<p><strong>Catatan:</strong> Fokus: Integrasi Pra-Pemroses LZ77 Sederhana dengan Pengkode Entropi Belakang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan pra-pemroses kamus LZ77/LZSS (jendela 32 KiB + hash chain) dengan pengkode Huffman kanonik atau aritmetik.</p>
<h4>Poin bahasan</h4>
<ul><li>Pipa dua tahap: Raw → [LZ77 + Hash Chain] → Token (LitLen, Distance) → [Huffman / Aritmetik]</li><li>Pengkodean token gaya Deflate (0..255 literal, 256..285 panjang + extra, 0..29 jarak + extra)</li><li>Lompatan rasio dari orde-0 menuju kompresi kamus + entropi</li><li>Verifikasi round-trip pipa penuh</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Memasang pra-pemroses LZ77 di depan pengkode entropi (Huffman kanonik atau aritmetik) menangkap pengulangan frasa multi-byte sebelum pengkode entropi memampatkan bias distribusi literal, panjang, dan jarak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jalankan hash chain LZ77 (S=32 KiB, min_match=3) menjadi daftar token. 2. Petakan ke simbol LitLen + extra bits dan Distance + extra bits. 3. Sandikan kedua aliran simbol memakai modul 18.B atau 18.C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kode sumber Python 50.000 byte: Huffman orde-0 memberi ~30.500 byte dan Aritmetik orde-0 ~30.300 byte. Begitu LZ77 dipasang di depan Huffman kanonik, ukuran turun drastis menjadi ~13.200 byte (2,11 bit/byte, &gt; 2,3× lebih rapat)! Latihan: Jelaskan mengapa LZ77 + Huffman jauh mengungguli Aritmetik orde-0 pada teks dan kode sumber.</p>
<h4>Batas Cakupan</h4>
<p>Merakit pipa hibrida LZ77 + pengkode entropi sebagai inti proyek akhir Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 10 (LZ77), Bab 12 (Deflate), serta Bab 18.B–18.C. Rujukan: David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §6.25; Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §5.4 &amp; §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Menyandikan pasangan (offset, length) mentah dengan lebar tetap tanpa mengumpankannya ke pengkode entropi.</p>
</details>
<details>
<summary><h3>E. Evaluasi Komparatif Menyeluruh pada Data Teks, Biner, dan Citra Scanline</h3></summary>
<p><strong>Catatan:</strong> Fokus: Evaluasi Komparatif Menyeluruh pada Data Teks, Biner, dan Citra Scanline.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi dan menafsirkan kinerja seluruh pengkode pada data teks, biner miring, citra scanline terfilter, dan data acak.</p>
<h4>Poin bahasan</h4>
<ul><li>Matriks uji: Huffman Kanonik, Aritmetik 32-bit, LZ77+Huffman, dan Filter Paeth + LZ77+Huffman</li><li>Analisis peran pra-pemroses (LZ77 untuk teks/biner, Paeth untuk citra 2D)</li><li>Verifikasi round-trip 100%, CRC-32, dan fallback Stored pada data acak</li><li>Langkah lanjutan: membaca RFC 1951, RFC 8878, dan spesifikasi CABAC</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Evaluasi akhir menguji seluruh mode pada sumber biner miring, teks, biner terstruktur, citra 2D (mentah vs filter Paeth), dan data acak, dengan verifikasi round-trip dan CRC-32 wajib lulus 100%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Jalankan benchmark pada ke-5 profil data (≥ 50 KiB/profil). 2. Catat ukuran, bit/byte, waktu enkode/dekode. 3. Bandingkan citra mentah vs filter Paeth + LZ77+Huffman. 4. Pastikan data acak jatuh ke Mode 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada citra gradien 256×256 (65.536 byte): LZ77+Huffman mentah menghasilkan ~42.000 byte (5,13 bit/piksel); sesudah filter Paeth PNG, hasilnya anjlok ke ~14.500 byte (1,77 bit/piksel, hemat 65%!). Data acak otomatis mundur ke Mode 0 (65.550 byte) dan lulus CRC-32. Latihan: Susun tabel keputusan pemilihan algoritma untuk penyimpanan log, respon API JSON kecil, dan penyimpanan citra layar nirlaba.</p>
<h4>Batas Cakupan</h4>
<p>Menutup seluruh rangkaian Buku 18 secara eksperimental tanpa mengulang teori entropi Buku 17.</p>
<h4>Keterkaitan</h4>
<p>Merangkum perjalanan Buku 18 dari Bab 1 hingga Bab 18 dan metodologi benchmark Bab 17.D–17.E. Rujukan: Khalid Sayood (2017), Introduction to Data Compression Ed. 5, §1.1–§7.7; David Salomon &amp; Giovanni Motta (2010), Handbook of Data Compression Ed. 5, §2–§6.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan performa kompresor hanya dari satu jenis korpus teks tanpa menguji data biner, citra terfilter, dan data acak.</p>
</details>
</details>
