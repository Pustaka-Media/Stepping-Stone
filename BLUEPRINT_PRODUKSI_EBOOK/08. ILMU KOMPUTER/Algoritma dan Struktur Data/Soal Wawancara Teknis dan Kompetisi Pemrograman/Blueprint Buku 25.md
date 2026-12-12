<h1>Kompetisi Pemrograman: ICPC dan Codeforces</h1>
<h2>Daftar Bab Buku 25</h2>
<p><strong>Batas Cakupan:</strong> Strategi, lingkungan implementasi C++, dan algoritma khas kompetisi pemrograman (ICPC, Codeforces, AtCoder) serta penerapannya bagi mahasiswa Indonesia (INC, ICPC Asia Jakarta, Gemastik): fast I/O, template &amp; aritmetika 64-bit, strategi tim 3 orang, debugging &amp; stress testing, pemetaan batas N, STL lanjutan &amp; PBDS, complete search &amp; meet-in-the-middle, binary/ternary search, greedy &amp; exchange argument, prefix sum &amp; coordinate compression, Sparse Table &amp; Fenwick Tree, Segment Tree &amp; Lazy Propagation, teori bilangan kompetitif, kombinatorika &amp; matrix exponentiation, graf lanjutan (DSU rollback, Binary Lifting LCA, Euler Tour, Tarjan SCC/2-SAT), Network Flow (Dinic) &amp; Bipartite Matching, string hashing/Z/KMP &amp; Game Theory (Nim/Sprague-Grundy), serta SQRT decomposition, Mo's algorithm, constructive, dan interactive problems. TIDAK membahas pembuktian teori algoritma formal (Buku 06–11) maupun pola wawancara teknis 45 menit (Buku 22–24).</p>
<details>
<summary><h2>Bab 1: Ekosistem & Anatomi Soal Kompetisi (ICPC, Codeforces, AtCoder)</h2></summary>
<p><strong>Catatan:</strong> Memahami aturan main, sistem penilaian, verdict hakim daring, serta perbedaan mendasar kompetisi pemrograman dengan wawancara teknis.</p>
<details>
<summary><h3>A. Format Kontes ICPC, Codeforces, & AtCoder (Divisi, Penalti, Rating)</h3></summary>
<p><strong>Catatan:</strong> Setiap platform kompetisi memiliki aturan skor, penalti waktu, dan struktur divisi yang memengaruhi strategi pengerjaan soal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan mekanisme penilaian ICPC (tim 3 orang, penalti 20 menit), Codeforces (skor menyusut + hacking), dan AtCoder (ABC/ARC/AGC).</p>
<h4>Poin bahasan</h4>
<ul><li>ICPC: 1 komputer untuk 3 orang, 5 jam, penalti = waktu AC + 20 menit × jumlah submission WA/TLE sebelum AC</li><li>Codeforces: skor awal soal (misal 500–2500) menyusut per menit (misal 0,4%/menit) ditambah penalti -50 per salah sebelum AC dan +100/-50 dari hacking</li><li>AtCoder: format ABC (Beginner, 100 menit), ARC (Regular), AGC (Grand) dengan sistem penalti 5 menit (tanpa penyusutan skor waktu)</li><li>Sistem rating Elo/MMR Codeforces: Newbie (&lt;1200), Pupil (1200–1399), Specialist (1400–1599), Expert (1600–1899), Candidate Master (≥1900)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Penalti waktu total ICPC ialah Σ (t_i + 20 · w_i) untuk semua soal i yang berstatus Accepted (AC), dengan t_i menit sejak mulai dan w_i jumlah percobaan ditolak sebelum AC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skor soal Codeforces pada menit t setelah k kali resubmission: max(0.3 · S, S - r · t - 50 · k), dengan S skor maksimum dan r laju penyusutan per menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada ICPC, tim A memecahkan 3 soal di menit 15, 45 (1 WA), dan 110 (2 WA). Total penalti = 15 + (45 + 20) + (110 + 40) = 230 menit. Tim B memecahkan 3 soal di menit 30, 60, dan 100 tanpa WA: penalti = 190 menit, hingga Tim B unggul peringkat. Latihan: Hitung skor Codeforces soal B (S = 1000, r = 4 poin/menit) jika AC di menit ke-25 setelah 1 kali salah tadi.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: aturan resmi kontes algoritma; CTF keamanan siber dan Kaggle di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi sebelum menyusun strategi tim dan pembagian peran pada Bab 3. Sumber: Halim dkk., CP4 Book 1 (2020) §1.2; Laaksonen, Guide to CP (2017) §1.1.</p>
<h4>Kesalahan umum</h4>
<p>Mengira submission tak pernah AC ikut menambah penalti ICPC (padahal di ICPC hanya soal yang akhirnya AC yang dihitung penaltinya).</p>
</details>
<details>
<summary><h3>B. Anatomi Soal Kompetitif: Input/Output, Batas Waktu, & Memori</h3></summary>
<p><strong>Catatan:</strong> Membaca spesifikasi input, multi-testcase, serta batasan Time Limit (TL) dan Memory Limit (ML) teliti sebelum menulis satu baris kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengurai struktur soal kontes (pernyataan, batasan variabel, format I/O, sample test) untuk menentukan model data dan biaya target.</p>
<h4>Poin bahasan</h4>
<ul><li>Anatomi standar: Latar cerita → Spesifikasi Input (T test case atau EOF) → Spesifikasi Output → Batasan (Constraints) → Contoh I/O & Catatan</li><li>Identifikasi pola multi-test case: nilai T ≤ 10^4 dengan jaminan Σ N ≤ 2·10^5 berarti biaya harus linear pada Σ N, bukan O(T·N)</li><li>Batas Time Limit umum: 1–2 detik di Codeforces/AtCoder, 1–5 detik di ICPC; Memory Limit umum: 256 MB (kadang 512 MB atau 1024 MB)</li><li>Membaca spesifikasi output presisi: 'modulo 10^9 + 7', 'modulo 998244353', atau toleransi galat mutlak/relatif 10^-6 / 10^-9</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Jaminan jumlah masukan (Σ N ≤ M) ialah kontrak soal yang membatasi total elemen di semua test case dalam satu berkas uji tak melampaui M.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika T = 10^4 dan N per kasus hingga 10^5 tetapi Σ N ≤ 2·10^5, maka O(Σ N log N) ≈ 2·10^5 × 18 ≈ 3,6·10^6 operasi (aman), sementara menginisialisasi array ukuran 10^5 di tiap kasus memakan T × 10^5 = 10^9 operasi (TLE).</p>
<h4>Contoh &amp; latihan</h4>
<p>Soal memberi T ≤ 10^4 dan N ≤ 10^5 dengan catatan 'sum of N over all test cases does not exceed 2·10^5'. Mengisi ulang vector&lt;int&gt; adj(N+1) memakan O(N) per kasus hingga aman, sementara memset(dp, 0, sizeof(dp)) pada array statis 10^5 memakan 10^4 × 10^5 = 10^9 byte write (TLE). Latihan: Jika suatu soal memberi T = 1000 dan N ≤ 500 tanpa jaminan Σ N, apakah solusi O(N^2) per kasus aman dalam batas 1 detik?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: spesifikasi soal stdin/stdout; soal interaktif dibahas pada Subbab 18.D.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pembaca untuk merancang template Fast I/O di 2.A dan tabel batas N di 5.A. Sumber: Halim dkk., CP4 Book 1 (2020) §1.4.1; Laaksonen, CP Handbook (2018) §1.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai memset pada semua ukuran maksimal array global dalam loop T test case padahal hanya N elemen pertama yang dipakai.</p>
</details>
<details>
<summary><h3>C. Verdict Hakim Daring (AC, WA, TLE, MLE, RE, OLE) & Diagnosis Awal</h3></summary>
<p><strong>Catatan:</strong> Setiap pesan penolakan dari Online Judge ialah petunjuk diagnostik spesifik untuk melacak jenis bug dalam kode.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendiagnosis penyebab teknis dari setiap verdict (WA, TLE, MLE, RE, Idleness Limit Exceeded) sistematis di tengah tekanan waktu kontes.</p>
<h4>Poin bahasan</h4>
<ul><li>WA (Wrong Answer): logika salah, integer overflow (int vs long long), kurang reset variabel global antar-testcase, atau edge case N=1</li><li>TLE (Time Limit Exceeded): biaya terlalu tinggi, infinite loop, atau penggunaan endl yang memaksa flush di setiap baris</li><li>MLE (Memory Limit Exceeded): alokasi array &gt; 256 MB (misal 10^8 int = 400 MB) atau rekursi terlalu dalam di stack</li><li>RE (Runtime Error): akses indeks di luar batas (out-of-bounds), pembagian dengan nol, dereferensi pointer null, atau stack overflow rekursi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Verdict Online Judge ialah status eksekusi program terhadap berkas uji tersembunyi (hidden tests) berbasis kebenaran keluaran, waktu CPU, dan puncak pemakaian memori.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran memori array statis/vector = jumlah_elemen × sizeof(tipe_data). Untuk int (4 byte), batas 256 MB ≈ 6,7×10^7 elemen; untuk long long (8 byte), batas 256 MB ≈ 3,3×10^7 elemen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah matriks dp[5005][5005] bertipe long long memerlukan 5005 × 5005 × 8 byte ≈ 200,4 MB (aman di batas 256 MB). Jika diubah menjadi dp[6005][6005] bertipe long long, kebutuhannya menjadi 6005² × 8 ≈ 288,5 MB dan langsung memicu MLE. Latihan: Hitung pemakaian memori array bool[10000][10000] dalam MB dan tentukan apakah lolos batas 64 MB.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: diagnosis verdict hakim daring; sanitizer dan stress testing dibahas di Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan tanda gejala verdict dengan analisis estimasi memori di 5.D dan daftar periksa edge case di 4.E. Sumber: Halim dkk., CP4 Book 1 (2020) §1.4.4; Laaksonen, Guide to CP (2017) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menganggap algoritma salah saat mendapat TLE padahal penyebabnya hanya lupa fast I/O atau memakai std::endl dalam loop 10^5 kali.</p>
</details>
<details>
<summary><h3>D. Model Operasi 10^8 per Detik & Pemilihan Bahasa (C++ vs Python/Java)</h3></summary>
<p><strong>Catatan:</strong> Kecepatan eksekusi bahasa tentukan apakah solusi O(N log N) dengan konstanta besar bisa diterima atau ditolak TLE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan throughput eksekusi C++, Java, dan Python/PyPy serta memilih bahasa yang tepat sesuai karakteristik soal kontes.</p>
<h4>Poin bahasan</h4>
<ul><li>Aturan praktis C++ (-O2): ~10^8 hingga 3·10^8 operasi sederhana per detik (bit/array lokal lebih cepat; modulo/map lebih lambat)</li><li>Python (CPython): ~10^6–3·10^6 operasi/detik (30–100× lebih lambat dari C++), cocok hanya untuk soal Big Integer atau N kecil</li><li>PyPy3 dan Java: ~3·10^7–8·10^7 operasi/detik setelah warm-up JIT, namun memakan overhead memori lebih besar (~30–60 MB dasar)</li><li>Mengapa C++17/20 menjadi standar utama ICPC & Codeforces: kontrol memori eksplisit, STL cepat, dan dukungan __int128</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Anggaran operasi per detik ialah estimasi batas atas jumlah instruksi iterasi terdalam yang dapat diselesaikan prosesor hakim daring dalam batas 1 detik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Estimasi waktu C++ ≈ (jumlah_operasi_terdalam × faktor_konstanta) / (2 × 10^8) detik. Operasi modulo (%) atau hash map memiliki faktor konstanta 5–15× lebih tinggi daripada penjumlahan array biasa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada N = 2·10^5, algoritma O(N log^2 N) memerlukan sekitar 2·10^5 × 18^2 ≈ 6,48·10^7 iterasi. Di C++ dengan operasi array sederhana, ini berjalan ~0,3–0,6 detik (AC pada TL 2s). Di CPython, iterasi yang sama memakan &gt;15 detik (TLE). Latihan: Jika suatu soal memiliki TL = 1 detik dan solusi Anda melakukan 4·10^7 panggilan map&lt;int,int&gt;::operator[], apakah aman di C++?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pemilihan bahasa kontes algoritma; sintaks dasar C++ tidak diulang.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alasan pemilihan C++ pada Bab 2 dan penghitungan anggaran biaya pada Bab 5. Sumber: Laaksonen, CP Handbook (2018) §2.1; Halim dkk., CP4 Book 1 (2020) §1.3.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Python untuk soal O(N log N) dengan N = 5·10^5 dan TL = 1 detik lalu bingung mengapa algoritma benar tetap TLE.</p>
</details>
<details>
<summary><h3>E. Peta Batas Cakupan Buku 25 vs Buku 06–11 dan Buku 22–24</h3></summary>
<p><strong>Catatan:</strong> Menempatkan kompetisi pemrograman dalam ekosistem seri buku Ilmu Komputer agar pembaca tak mengulang materi yang sudah dikuasai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan perbedaan fokus antara teori algoritma formal (Buku 06–11), wawancara teknis (Buku 22–24), dan kompetisi pemrograman (Buku 25).</p>
<h4>Poin bahasan</h4>
<ul><li>Buku 06–11 fokus pada pembuktian formal (loop invariant, reduksi NP-complete, Master Theorem mendalam)</li><li>Buku 22–24 fokus pada komunikasi wawancara 45 menit, kode bersih Python, dan pola interview standar (LeetCode Medium/Hard)</li><li>Buku 25 fokus pada kecepatan kode C++, struktur data kueri rentang (Fenwick, SegTree), teori bilangan, flow, string, dan strategi kontes</li><li>Standar penulisan: tiada pembuktian panjang kecuali intuisi cepat (seperti exchange argument) yang langsung dipakai menyusun kode AC</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Orientasi kompetisi pemrograman mengutamakan kebenaran konstruktif, kepastian biaya terburuk (worst-case), dan efisiensi penulisan kode dalam hitungan menit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Metrik keberhasilan wawancara = kejelasan komunikasi + kode bersih + biaya optimal; metrik kontes = AC pada percobaan pertama dalam sesingkat mungkin tanpa kasus pojok terlewat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk mencari shortest path dengan bobot positif di wawancara (Buku 23), cukup menulis Dijkstra standar. Di kontes (Buku 25), soal sering menuntut variasi seperti Dijkstra pada graf implisit, state-space Dijkstra dengan bitmask, atau memeriksa apakah batas N=500 lebih cepat ditulis dengan Floyd-Warshall 10 baris. Latihan: Sebutkan 2 perbedaan utama antara penulisan solusi DP untuk wawancara 45 menit dan untuk kontes Codeforces.</p>
<h4>Batas Cakupan</h4>
<p>Peta navigasi antar-buku; teori dasar rekurensi dan traversal pohon tidak diulang.</p>
<h4>Keterkaitan</h4>
<p>Menyambungkan estafet dari Buku 24 menuju fokus khusus kontes di Bab 2–18 buku ini. Sumber: Halim dkk., CP4 Book 1 (2020) §1.1; Laaksonen, CP Handbook (2018) §1.1.</p>
<h4>Kesalahan umum</h4>
<p>Menghabiskan 30 menit di tengah kontes untuk membuktikan formal sesuatu yang sudah bisa diverifikasi lewat stress testing dalam 3 menit.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Lingkungan Kerja, Fast I/O, & Template C++ Kompetitif</h2></summary>
<p><strong>Catatan:</strong> Membangun fondasi kode C++ yang cepat, ringkas, aman dari integer overflow, dan siap dipakai di setiap kontes.</p>
<details>
<summary><h3>A. Fast I/O (sync_with_stdio(false), cin.tie(nullptr), '\n' vs endl)</h3></summary>
<p><strong>Catatan:</strong> Keterlambatan I/O sering kali menjadi penyebab TLE paling konyol pada soal dengan 10^5–10^6 baris masukan atau keluaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi stdin/stdout C++ agar mampu membaca dan mencetak 10^6 integer di bawah 0,15 detik.</p>
<h4>Poin bahasan</h4>
<ul><li>ios::sync_with_stdio(false): memutus sinkronisasi buffer C++ (cin/cout) dengan C (scanf/printf)</li><li>cin.tie(nullptr): mencegah cin memaksa cout melakukan flush otomatis sebelum setiap operasi baca</li><li>Memakai '\n' alih-alih std::endl agar tak memicu flush sistem operasi pada setiap baris keluaran</li><li>Larangan keras mencampur cin/cout dengan scanf/printf setelah sync_with_stdio(false) dimatikan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Flushing buffer ialah proses memaksa sistem operasi menulis semua isi penyangga keluaran ke stream tujuan segera, yang memakan biaya syscall mahal jika diulang 10^5 kali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Dengan Fast I/O, membaca 10^6 integer memakan ~0,08–0,15 detik; tanpa Fast I/O atau memakai std::endl 10^5 kali, waktu dapat melonjak hingga &gt;1,5–3 detik (TLE).</p>
<h4>Contoh &amp; latihan</h4>
<p>Mencetak N = 2·10^5 jawaban dengan cout &lt;&lt; ans &lt;&lt; endl memicu 2·10^5 system call flush (total ~1,8 detik di judge Linux). Mengganti endl dengan '\n' memangkas waktu cetak menjadi ~0,02 detik. Latihan: Mengapa pada soal interaktif (Bab 18.D) kita justru wajib memakai endl atau cout.flush()?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk C++17/20; fastread getchar_unlocked dicatat untuk kasus &gt; 5·10^6 angka.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti diagnosis TLE dari 1.C dan dipakai pada template utama 2.B. Sumber: Laaksonen, CP Handbook (2018) §1.2; Halim dkk., CP4 Book 1 (2020) §1.4.2.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil scanf setelah menuliskan ios::sync_with_stdio(false) hingga urutan pembacaan masukan menjadi acak di mesin judge.</p>
</details>
<details>
<summary><h3>B. Template Kompetitif C++ (bits/stdc++.h, using ll, Macro Aman)</h3></summary>
<p><strong>Catatan:</strong> Template yang ringkas mengurangi waktu mengetik boilerplate dan mencegah kesalahan ketik tipe data selama kontes.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun template C++ standar ICPC/Codeforces yang bersih, mudah dibaca oleh rekan tim, dan bebas dari jebakan macro berbahaya.</p>
<h4>Poin bahasan</h4>
<ul><li>#include &lt;bits/stdc++.h&gt; untuk memuat semua pustaka standar sekaligus di GCC (hakim daring berbasis Linux)</li><li>Alias tipe ringkas: using ll = long long; using pii = pair&lt;int,int&gt;; using vi = vector&lt;int&gt;; using vll = vector&lt;ll&gt;;</li><li>Macro #define all(x) (x).begin(), (x).end() dan #define pb push_back untuk mempercepat penulisan sort/unique</li><li>Bahaya #define int long long: memicu MLE diam-diam pada array besar dan merusak tanda tangan int main()</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Template kompetitif ialah kerangka awal berkas .cpp berisi header, alias tipe, Fast I/O, dan fungsi solve() untuk menangani multi-test case seragam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Struktur multi-test case aman: int t = 1; cin &gt;&gt; t; while (t--) solve(); dengan semua variabel per kasus dideklarasikan lokal dalam solve() agar tak bocor antar-kasus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Memakai vector&lt;int&gt; a(n); sort(all(a)); jauh lebih ringkas dan mengurangi risiko typo dibanding sort(a.begin(), a.end()). Jika memakai #define int long long pada array dp[10000][10000], memori membengkak 2× lipat dari 400 MB menjadi 800 MB dan gagal MLE. Latihan: Tuliskan fungsi solve() kerangka standar dengan pembacaan n dan vector&lt;ll&gt; a(n).</p>
<h4>Batas Cakupan</h4>
<p>Fokus: GCC kompetitif; kompatibilitas MSVC/Clang ditangani lewat header lokal.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar penulisan kode di semua bab dan bersinergi dengan macro debug di 4.A. Sumber: Laaksonen, CP Handbook (2018) §1.2; Halim dkk., CP4 Book 1 (2020) §1.3.1.</p>
<h4>Kesalahan umum</h4>
<p>Mendeklarasikan array/vector di ruang global lalu lupa membersihkannya di awal solve() pada soal multi-test case.</p>
</details>
<details>
<summary><h3>C. Aritmetika Integer 64-Bit (long long), Overflow 1LL, & __int128</h3></summary>
<p><strong>Catatan:</strong> Integer overflow ialah penyumbang WA nomor satu pada soal tingkat pemula hingga menengah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mencegah signed integer overflow pada operasi perkalian, bitmask, dan modulo dengan long long dan __int128.</p>
<h4>Poin bahasan</h4>
<ul><li>Batas int 32-bit bertanda: [-2^31, 2^31 - 1] ≈ ±2,14 × 10^9; batas long long 64-bit: ±9,22 × 10^18</li><li>Jebakan ekspresi: int a = 10^5, b = 10^5; long long c = a * b; tetap overflow karena a * b dihitung sebagai int sebelum dikonversi</li><li>Solusi aman: 1LL * a * b atau casting (long long)a * b; serta 1LL &lt;&lt; k untuk pergeseran bit k ≥ 31</li><li>__int128 (GCC 64-bit): rentang ±1,7 × 10^38 untuk perkalian dua bilangan 10^18 sebelum di-modulo (misal Miller-Rabin)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Signed integer overflow ialah kondisi hasil operasi aritmetika melampaui 2^31 - 1 (untuk int) atau 2^63 - 1 (untuk long long), yang ialah Undefined Behavior di C++.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk (a * b) % mod dengan a, b &lt; 10^18 dan mod ≤ 10^18: gunakan (__int128)a * b % mod agar hasil kali antara ≤ 10^36 tak meluap.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal a = 1000000000 (10^9) dan b = 1000000000 (10^9), tipe int. Operasi a * b memberi 10^18 &gt; 2,14·10^9, hingga jika ditulis ll ans = a * b % 1000000007, hasil perkalian a * b di 32-bit meluap menjadi -1486618624, sehingga a * b % 1000000007 menghasilkan angka negatif -486618617. Dengan ll ans = 1LL * a * b % 1000000007, hasilnya tepat 49. Latihan: Hitung nilai bitmask 1 &lt;&lt; 40 vs 1LL &lt;&lt; 40 pada sistem C++ 64-bit.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: tipe integer standar; BigInteger array/string (CP4 2.2.4) hanya dicatat.</p>
<h4>Keterkaitan</h4>
<p>Menopang aritmetika modulo pada Teori Bilangan Bab 13 dan Kombinatorika Bab 14. Sumber: Laaksonen, CP Handbook (2018) §1.3; Halim dkk., CP4 Book 1 (2020) §2.2.4.</p>
<h4>Kesalahan umum</h4>
<p>Menulis (1 &lt;&lt; k) saat k ≥ 31 atau memakai std::accumulate(v.begin(), v.end(), 0) dengan nilai awal 0 bertipe int (seharusnya 0LL) untuk menjumlahkan array long long.</p>
</details>
<details>
<summary><h3>D. Presisi Floating-Point (double vs long double), Epsilon, & Hindari Float</h3></summary>
<p><strong>Catatan:</strong> Bilangan desimal biner (IEEE 754) tak dapat merepresentasikan pecahan seperti 0,1 eksak, hingga perbandingan langsung == sering gagal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengelola ketelitian floating-point memakai long double, toleransi epsilon, cetak fixed setprecision, atau mengubah operasi ke integer eksak.</p>
<h4>Poin bahasan</h4>
<ul><li>Presisi IEEE 754: float (~7 digit signifikan), double (~15–17 digit, 64-bit), long double di x86_64 (~19 digit, 80-bit)</li><li>Perbandingan aman dengan toleransi eps = 1e-9: abs(a - b) &lt; eps dan a ≤ b + eps</li><li>Format cetak wajib: cout &lt;&lt; fixed &lt;&lt; setprecision(10) &lt;&lt; ans &lt;&lt; '\n'; (tanpa fixed, C++ hanya mencetak 6 digit signifikan)</li><li>Aturan emas kontes: sebisa mungkin ubah perbandingan pecahan a/b &lt; c/d menjadi perkalian silang integer a * d &lt; c * b (memakai __int128 jika perlu)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Galat pembulatan floating-point ialah selisih kecil akibat keterbatasan jumlah bit mantissa (53 bit pada double) dalam merepresentasikan bilangan real.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk bandingkan dua rasio p/q dan r/s dengan q, s &gt; 0: p/q ≤ r/s ⇔ (__int128)p * s ≤ (__int128)r * q, bebas galat presisi 100%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada koordinat hingga 10^9, hitung luas segitiga memakai double bisa kehilangan presisi di digit satuan karena hasil kali mencapai 10^18 (&gt; 2^53 ≈ 9·10^15). Memakai formula integer dua kali luas |x1(y2-y3) + x2(y3-y1) + x3(y1-y2)| bertipe long long lalu membagi 2 di akhir memberi hasil eksak (.0 atau .5). Latihan: Mengapa pow(10, 18) yang disimpan ke long long di C++ bisa memberi 999999999999999999 atau nilai meleset?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: ketelitian numerik dasar kontes; geometri komputasi lanjutan di CP4 §7.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan langsung dengan Binary Search bilangan real di Bab 8 dan geometri kontes di Bab 18. Sumber: Laaksonen, CP Handbook (2018) §1.3; Halim dkk., CP4 Book 2 (2020) §7.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai sqrt() atau pow() pada integer besar (misal 10^18) lalu langsung membandingkannya tanpa koreksi ±1 memakai integer.</p>
</details>
<details>
<summary><h3>E. Operasi Bitwise Dasar dalam Kontes (__builtin_popcountll, __builtin_clz, Bitmask)</h3></summary>
<p><strong>Catatan:</strong> Operasi bitwise memampatkan himpunan kecil hingga 64 elemen ke satu integer dan berjalan dalam 1 siklus CPU.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan operator bitwise dan fungsi intrinsik GCC untuk memanipulasi himpunan, mengecek pangkat dua, serta optimalkan konstanta.</p>
<h4>Poin bahasan</h4>
<ul><li>Operasi dasar pada bit ke-i: cek (mask &gt;&gt; i) & 1, nyalakan mask | (1LL &lt;&lt; i), matikan mask & ~(1LL &lt;&lt; i), balik mask ^ (1LL &lt;&lt; i)</li><li>Intrinsik GCC 64-bit (pakai akhiran ll): __builtin_popcountll(x) hitung bit 1, __builtin_ctzll(x) jumlah nol di kanan, __builtin_clzll(x) jumlah nol di kiri</li><li>Trik cepat: x & -x mengambil bit-1 paling kanan (dipakai di Fenwick Tree), x &gt; 0 && (x & (x - 1)) == 0 mengecek pangkat dua</li><li>Prioritas operator di C++: operator == dan &lt; lebih tinggi dari &, |, ^, hingga wajib menulis (mask & (1 &lt;&lt; i)) != 0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bitmask ialah representasi subhimpunan dari {0, 1, ..., n-1} sebagai integer tak-negatif di mana bit ke-i nilai 1 jika dan hanya jika elemen i termasuk dalam himpunan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Logaritma basis 2 lantai untuk x &gt; 0 (64-bit): floor(log2(x)) = 63 - __builtin_clzll(x). Jumlah subhimpunan tak kosong dari mask m: iterasi sub = m; while (sub) { ...; sub = (sub - 1) & m; }.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal mask = 22 (biner 10110). __builtin_popcountll(22) = 3 (elemen {1, 2, 4}), __builtin_ctzll(22) = 1 (bit 1 terendah di indeks 1), dan 22 & -22 = 2 (2^1). Iterasi semua subhimpunan dari 22 memberi 22, 20, 18, 16, 6, 4, 2 (total 2^3 - 1 = 7 subhimpunan). Latihan: Jika x = 40 (biner 101000), tentukan hasil 63 - __builtin_clzll(40) dan x & (x - 1).</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: manipulasi bit C++; Bitmask DP pada Buku 24 Bab 11 dan SOS DP pada Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen langsung pada Fenwick Tree (x & -x) di Bab 11 dan Complete Search subhimpunan di Bab 7. Sumber: Laaksonen, CP Handbook (2018) §10.1–10.2; Halim dkk., CP4 Book 1 (2020) §2.2.3.</p>
<h4>Kesalahan umum</h4>
<p>Memanggil __builtin_popcount(x) (tanpa akhiran ll) pada variabel long long hingga 32 bit teratas terpotong diam-diam, atau lupa tanda kurung pada (a & b) == 0.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Strategi Kontes Tim ICPC 3 Orang & Taktik Codeforces</h2></summary>
<p><strong>Catatan:</strong> Kemampuan algoritma saja tak cukup tanpa strategi manajemen waktu, komputer tunggal, dan komunikasi tim.</p>
<details>
<summary><h3>A. Manajemen 1 Komputer 3 Orang pada ICPC (Coder, Thinker, Debugger)</h3></summary>
<p><strong>Catatan:</strong> Pada kontes ICPC, komputer ialah sumber daya paling langka: hanya 1 mesin untuk 3 orang selama 300 menit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengoptimalkan throughput tim dengan membagi peran Coder, Thinker, dan Debugger serta aturan antrean keyboard yang disiplin.</p>
<h4>Poin bahasan</h4>
<ul><li>Aturan Emas ICPC: jangan pernah berpikir di depan keyboard; hanya mengetik ketika algoritma sudah dirancang matang di atas kertas</li><li>Pembagian peran dinamis: 1 orang mengetik solusi siap (Coder), 1 orang membaca/memecahkan soal lanjut di kertas (Thinker), 1 orang memeriksa cetak kode WA (Debugger)</li><li>Penggunaan kertas cetak (printing) untuk melakukan dry-run & desk-checking agar komputer segera bebas bagi rekan tim</li><li>Template & notebook cetak (Team Reference Document / TRD maksimal 25 halaman) untuk menyalin algoritma kompleks bebas typo</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Idle keyboard time dan wasted keyboard time ialah metrik efisiensi tim ICPC: waktu komputer tak digunakan atau dipakai untuk merancang ide yang belum siap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika tim memakan rata-rata 25 menit keyboard per soal karena debugging langsung di layar, maksimal hanya 12 soal tergarap; jika desain dilakukan di kertas dan keyboard hanya dipakai 10 menit per soal, kapasitas meningkat hingga 2× lipat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menit ke-40: Anggota A sedang mengetik solusi soal D (estimasi 12 menit). Anggota B baru mendapat WA pada soal C; alih-alih merebut keyboard untuk mencoba-coba ubahan, B mencetak kode C, meninggalkan keyboard untuk A, dan melakukan penelusuran manual di kertas bersama C hingga menemukan bug overflow di baris 28, lalu baru mengambil alih komputer selama 2 menit untuk perbaiki dan submit AC. Latihan: Susun protokol serah-terima keyboard 4 langkah ketika seorang anggota mendapat verdict TLE.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: dinamika kontes ICPC tim 3 orang di tempat (onsite); kontes individu Codeforces dibahas pada 3.C.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan pemahaman format kontes ICPC dari 1.A menuju pembacaan scoreboard di 3.B. Sumber: Halim dkk., CP4 Book 1 (2020) §1.3.7; Laaksonen, Guide to CP (2017) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Ketiga anggota berkumpul di depan satu layar sambil menatap kode yang sama saat kena WA, membuat dua orang lainnya berhenti berpikir pada soal lain.</p>
</details>
<details>
<summary><h3>B. Membaca Scoreboard & Pemilihan Urutan Soal (Penalty vs Problem Difficulty)</h3></summary>
<p><strong>Catatan:</strong> Di kontes ICPC/Codeforces, urutan soal di berkas soal jarang diurutkan dari yang termudah hingga tersulit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memakai scoreboard langsung untuk mendeteksi soal termudah cepat dan meminimalkan total penalti tim.</p>
<h4>Poin bahasan</h4>
<ul><li>Strategi 10 menit pertama ICPC: bagi berkas soal (misal 12 soal dibagi 4 soal per anggota) mencari soal paling mudah (balloon pertama)</li><li>Membaca scoreboard sebagai sinyal: rasio AC/attempt tinggi menandakan soal mudah atau bebas jebakan; rasio AC/attempt rendah menandakan jebakan edge case</li><li>Prioritas pengerjaan: kerjakan soal yang paling cepat diselesaikan lebih dulu (Shortest Job First) untuk menekan akumulasi penalti</li><li>Freeze scoreboard (1 jam terakhir di ICPC): tim harus mengandalkan keyakinan sendiri dan uji kasus mandiri tanpa melihat status tim lain</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Shortest Job First (SJF) dalam penalti ICPC menyatakan bahwa jika soal X memerlukan 15 menit dan soal Y memerlukan 45 menit, mengerjakan X lalu Y memberi penalti 15 + 60 = 75 menit, lebih kecil dari Y lalu X (45 + 60 = 105 menit).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selisih penalti = (t_Y + (t_Y + t_X)) - (t_X + (t_X + t_Y)) = t_Y - t_X menit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Di menit ke-20, scoreboard memperlihatkan Soal A memiliki 45 AC dari 50 percobaan, sementara Soal B memiliki 12 AC dari 90 percobaan (indikasi jebakan corner case), dan Soal F baru memiliki 30 AC dari 35 percobaan. Tim yang cerdas langsung memprioritaskan Soal A dan F lebih dulu sebelum menyentuh Soal B yang berisiko tinggi WA berkali-kali. Latihan: Tim memecahkan 2 soal berdurasi 10 menit dan 50 menit. Berapa menit penalti yang dihemat jika memilih urutan 10 → 50 dibanding 50 → 10?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: strategi pemilihan soal pada kontes dengan scoreboard terbuka; tak membahas strategi kontes tanpa scoreboard.</p>
<h4>Keterkaitan</h4>
<p>Berkaitan dengan manajemen waktu pindah soal pada 3.D dan dinamika kontes lokal Indonesia pada 3.E. Sumber: Halim dkk., CP4 Book 1 (2020) §1.3.2 & §1.3.7; Laaksonen, CP Handbook (2018) §1.1.</p>
<h4>Kesalahan umum</h4>
<p>Ngoyo mengerjakan soal bernomor urut A tanpa melihat scoreboard padahal panitia menaruh soal tersulit di huruf A dan soal termudah di huruf G atau M.</p>
</details>
<details>
<summary><h3>C. Taktik Codeforces: Pretests, System Tests, & Sistem Hacking</h3></summary>
<p><strong>Catatan:</strong> Mendapat status 'Pretests Passed' di Codeforces bukan jaminan AC; banyak peserta jatuh saat System Tests.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengantisipasi perbedaan Pretests vs System Tests, fitur Lock & Hack, serta menghindari perangkap umum soal Div. 2 / Div. 3.</p>
<h4>Poin bahasan</h4>
<ul><li>Pretests (kontes reguler): hanya berisi sebagian kecil kasus uji; System Tests dijalankan setelah kontes berakhir dengan kasus ekstrem & anti-solusi-salah</li><li>Sistem Lock & Hack (Codeforces standar): mengunci solusi melarang resubmission tetapi membuka kesempatan +100 poin per hack berhasil (-50 per hack gagal)</li><li>Target hacking populer: int overflow (10^9), unordered_map collision (test anti-hash), sudut kasus N=1/2, dan asumsi greedy palsu</li><li>Educational Rounds (ICPC-style): tiada penyusutan skor waktu, tetapi sistem penalti +10 menit per salah dan fase open hacking 12 jam</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hacking ialah mekanisme di Codeforces di mana peserta mengirimkan kasus uji valid ke solusi peserta lain yang sudah dikunci untuk memicu WA, TLE, atau RE.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Keuntungan bersih melakukan hack: +100 poin jika sukses, -50 poin jika gagal. Mengunci soal yang belum yakin 100% berisiko kehilangan semua skor soal itu jika berhasil di-hack atau gagal di System Tests.</p>
<h4>Contoh &amp; latihan</h4>
<p>Peserta melihat solusi soal C memakai unordered_map&lt;int, int&gt; tanpa custom hash di Codeforces Round biasa. Dengan mengirimkan daftar bilangan kelipatan prima pembentuk bucket hash GCC (misal 107897 atau 126271), solusi itu kena O(N^2) collision → TLE, memberi +100 poin hack bagi penantang. Latihan: Kapan waktu yang aman untuk melakukan 'Lock' pada soal A dan B di Codeforces Div. 2?</p>
<h4>Batas Cakupan</h4>
<p>Khusus format Codeforces reguler dan Educational; kontes AtCoder tak memiliki fitur hacking.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan mengapa anti-hash-blowup di 6.C dan daftar edge case di 4.E wajib diterapkan sebelum submit. Sumber: Halim dkk., CP4 Book 1 (2020) §1.2.3; Laaksonen, Guide to CP (2017) §1.2.</p>
<h4>Kesalahan umum</h4>
<p>Langsung mengunci soal A/B setelah 'Pretests Passed' padahal baru sadar ada kasus batas overflow pada perkalian.</p>
</details>
<details>
<summary><h3>D. Manajemen Waktu 120 Menit (Codeforces) vs 300 Menit (ICPC) & Kapan Pindah Soal</h3></summary>
<p><strong>Catatan:</strong> Terjebak terlalu lama di satu soal yang buntu menghancurkan peluang memecahkan dua soal lain yang sebenarnya lebih mudah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menetapkan aturan batas waktu (time-boxing) untuk beralih soal, melakukan upsolving pascakontes, dan memaksimalkan total AC.</p>
<h4>Poin bahasan</h4>
<ul><li>Aturan 20–30 menit di Codeforces (2 jam): jika setelah 25 menit tiada ide transisi atau solusi baru, segera baca soal lanjut</li><li>Aturan 45–60 menit di ICPC (5 jam): jika satu soal buntu di kertas selama 45 menit, tukar soal dengan rekan tim agar mendapat sudut pandang segar</li><li>Pembagian fase kontes: fase pembukaan (soal mudah), fase pertengahan (soal inti DP/graf/struktur data), fase akhir (push 1 soal lagi atau cek edge case)</li><li>Upsolving: aturan wajib memecahkan minimal +1 hingga +2 soal di atas level kontes dalam 48 jam setelah kontes usai</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Time-boxing dalam kontes ialah batas waktu maksimum yang ditetapkan di muka untuk mengeksplorasi satu soal sebelum mengganti strategi atau beralih ke soal lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Di Codeforces 120 menit, memecahkan A (8 mnt) + B (18 mnt) + C (35 mnt) memberi skor jauh lebih tinggi daripada A (8 mnt) + 90 menit buntu di B lalu gagal C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kontes Div. 2 120 menit, seorang peserta menghabiskan 10 menit di A (AC), lalu menemui soal B yang menuntut observasi teori bilangan. Setelah 25 menit di kertas tanpa pola, ia beralih ke soal C (berbasis DFS pohon standar yang sudah dikuasainya) dan menyelesaikannya dalam 22 menit (AC di menit ke-57), lalu kembali ke B dengan pikiran segar dan AC di menit ke-90. Latihan: Mengapa upsolving satu soal di atas batas kemampuan kontes lebih efektif untuk menaikkan rating daripada mengulang 10 soal mudah?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: manajemen waktu selama dan sesudah kontes; teknik stress testing memecahkan kebuntuan WA dibahas di Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan strategi scoreboard dari 3.B dan menjadi pengantar persiapan kontes nasional di 3.E. Sumber: Halim dkk., CP4 Book 1 (2020) §1.3.6; Laaksonen, Guide to CP (2017) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Mempertahankan ego pada satu soal yang sudah ditolak WA 4 kali tanpa mencetak/menulis ulang ide atau mengganti soal.</p>
</details>
<details>
<summary><h3>E. Strategi Tim Mahasiswa Indonesia: INC, ICPC Asia Jakarta, & Gemastik</h3></summary>
<p><strong>Catatan:</strong> Memetakan jalur kompetisi resmi mahasiswa di Indonesia mulai dari tingkat nasional hingga regional Asia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mempersiapkan tim mahasiswa Indonesia menghadapi karakteristik soal dan format Indonesia National Contest (INC), ICPC Asia Jakarta, serta Gemastik Divisi Pemrograman.</p>
<h4>Poin bahasan</h4>
<ul><li>INC (Indonesia National Contest): babak penyisihan nasional menuju ICPC Asia Jakarta Regional; format 10–13 soal dalam 5 jam</li><li>ICPC Asia Jakarta Regional: standar tingkat kesulitan bervariasi dari Codeforces 1000 hingga 2600+, sering menguji kode rapi, graf, DP, dan math</li><li>Gemastik Divisi Pemrograman (Kemendikbudristek): terdiri dari babak penyisihan daring dan final luring, menuntut kekuatan algoritma dasar hingga menengah</li><li>Persiapan dokumen cetak TRD (Team Reference Document) berbahasa C++ berisi snippet teruji (Dinic, SegTree, NTT/FFT, Kosaraju, Miller-Rabin)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>INC (Indonesia National Contest) ialah kontes pemrograman tingkat nasional tahunan yang diselenggarakan sebagai seleksi resmi tim universitas Indonesia menuju ICPC Regional Jakarta.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Target kelolosan zona tengah-atas ICPC Asia Jakarta umumnya menuntut 4–6 soal AC cepat dalam 3 jam pertama dengan penalti minimal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tim universitas Indonesia yang menargetkan medali/lolos di INC menyiapkan TRD maksimal 25 halaman dengan 1 anggota spesialis Data Structure & Graph (Bab 11–16), 1 anggota spesialis Math & DP (Bab 13–14), dan 1 anggota spesialis Greedy, Ad Hoc, & Kode Cepat (Bab 6–9). Dengan pembagian ini, soal pembuka selesai dalam 20 menit dan soal menengah tak saling berebut komputer. Latihan: Susun daftar 8 algoritma yang wajib masuk ke halaman pertama TRD tim ICPC Anda.</p>
<h4>Batas Cakupan</h4>
<p>Kontekstualisasi ekosistem kompetisi mahasiswa di Indonesia; aturan teknis pendaftaran mengikuti pengumuman resmi penyelenggara tahun berjalan.</p>
<h4>Keterkaitan</h4>
<p>Menutup rangkaian strategi Bab 3 sebelum memasuki teknik debugging dan verifikasi kode di Bab 4. Sumber: Halim dkk., CP4 Book 1 (2020) §1.2.2 & §1.3.7; Laaksonen, CP Handbook (2018) §1.1.</p>
<h4>Kesalahan umum</h4>
<p>Membawa TRD berisi kode yang disalin dari internet tanpa pernah diuji kompilasi dan diuji di hakim daring oleh anggota tim sendiri.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Debugging Cepat, Stress Testing, & Generator Kasus Uji</h2></summary>
<p><strong>Catatan:</strong> Menemukan bug tersembunyi dalam hitungan detik memakai sanitizer, generator acak, dan perbandingan terhadap brute force.</p>
<details>
<summary><h3>A. Debugging Tanpa IDE Berat: Macro dbg(...) ke cerr & assert</h3></summary>
<p><strong>Catatan:</strong> Saat kontes onsite ICPC, debugger grafis sering tak praktis; output diagnostik terarah ke stderr jauh lebih cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis macro debug lokal yang mencetak nama variabel beserta nilainya ke cerr tanpa mengotori stdout dan memicu WA.</p>
<h4>Poin bahasan</h4>
<ul><li>Memanfaatkan stream cerr (stderr) karena hakim daring hanya memeriksa stdout (cout), meski tetap memperlambat eksekusi (TLE) jika dipanggil 10^6 kali</li><li>Kompilasi bersyarat #ifdef LOCAL ... #endif agar macro dbg() otomatis hilang total (nol overhead) saat dikirim ke judge</li><li>Penggunaan assert(kondisi) untuk memverifikasi asumsi (misal 0 ≤ idx && idx &lt; n) hingga pelanggaran langsung memicu RE yang jelas alih-alih WA misterius</li><li>Pencetakan kontainer STL (vector, pair, map) rekursif dengan template variadic C++</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kompilasi bersyarat (#ifdef LOCAL) ialah direktif praprosesor C++ yang hanya menyertakan kode debug jika flag -DLOCAL diberi saat kompilasi lokal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompilasi lokal: g++ -std=c++20 -O2 -DLOCAL sol.cpp -o sol. Di server hakim daring, flag -DLOCAL tiada hingga #define dbg(...) ((void)0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Saat menguji array a = {3, 7, 2}, pemanggilan dbg(i, a[i]) mencetak [i, a[i]] = [1, 7] ke layar terminal tanpa masuk ke berkas keluaran uji. Jika assert(sum ≥ 0) gagal pada kasus i = 4, program langsung berhenti di baris itu alih-alih mencetak angka negatif yang membingungkan. Latihan: Mengapa meninggalkan cerr dalam loop 10^5 kali tanpa #ifdef LOCAL bisa memicu TLE di Codeforces?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: debugging ringan berbasis terminal untuk C++ kontes; penggunaan GDB step-by-step hanya untuk kasus pointer/segfault rumit.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi template C++ dari 2.B dan bersinergi dengan flag sanitizer pada 4.B. Sumber: Halim dkk., CP4 Book 1 (2020) §1.3.5; Laaksonen, Guide to CP (2017) §2.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membungkus cerr dengan #ifdef LOCAL hingga solusi yang sebenarnya cepat terkena TLE di server karena mencetak jutaan karakter ke stderr.</p>
</details>
<details>
<summary><h3>B. Sanitizer & Flag Kompilasi (-Wall -Wextra -fsanitize=address,undefined)</h3></summary>
<p><strong>Catatan:</strong> Compiler modern GCC mampu menangkap akses out-of-bounds, use-after-free, dan signed overflow otomatis di mesin lokal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonfigurasi flag peringatan dan sanitizer GCC untuk mendeteksi bug memori serta Undefined Behavior sebelum melakukan submit.</p>
<h4>Poin bahasan</h4>
<ul><li>-Wall -Wextra -Wshadow: menangkap variabel tak terpakai, perbandingan signed/unsigned, dan variabel lokal yang menutupi variabel luar</li><li>-fsanitize=address (ASan): menghentikan program seketika beserta nomor baris jika terjadi array out-of-bounds atau stack overflow</li><li>-fsanitize=undefined (UBSan): mendeteksi signed integer overflow, pembagian nol, dan shift bit melebihi lebar tipe</li><li>Penting: jangan gunakan -fsanitize saat mengukur kecepatan runtime (benchmark), karena sanitizer memperlambat eksekusi 2–4×</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>AddressSanitizer (ASan) dan UndefinedBehaviorSanitizer (UBSan) ialah instrumen kompilator GCC/Clang yang menyisipkan pemeriksaan batas memori dan validitas aritmetika saat runtime.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perintah kompilasi debug lokal standar: g++ -std=c++20 -g -O2 -Wall -Wextra -Wshadow -fsanitize=address,undefined sol.cpp -o sol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada array int dp[100], akses dp[100] sering tak langsung crash tanpa sanitizer dan malah menimpa variabel di sebelahnya (memberi WA acak). Dengan -fsanitize=address, eksekusi langsung berhenti dengan pesan 'ERROR: AddressSanitizer: stack-buffer-overflow on line 42'. Latihan: Flag kompilasi mana yang mampu mendeteksi bug ketika kita menulis int x = 1 &lt;&lt; 31?</p>
<h4>Batas Cakupan</h4>
<p>Khusus lingkungan GCC/Clang di Linux/WSL/macOS; catatan bahwa hakim daring menjalankan kompilasi tanpa sanitizer.</p>
<h4>Keterkaitan</h4>
<p>Mengamankan kode aritmetika 64-bit dari 2.C dan menjadi komponen inti skrip stress testing 4.D. Sumber: Laaksonen, CP Handbook (2018) §1.2; Halim dkk., CP4 Book 1 (2020) §1.3.5.</p>
<h4>Kesalahan umum</h4>
<p>Menjalankan benchmark waktu untuk mengecek apakah solusi TLE memakai biner yang masih dikompilasi dengan -fsanitize=address.</p>
</details>
<details>
<summary><h3>C. Generator Kasus Uji Acak dengan mt19937_64 (Array, Pohon, Graf Terhubung)</h3></summary>
<p><strong>Catatan:</strong> Kasus uji acak berkualitas tinggi harus mencakup struktur valid (pohon bebas siklus, graf tanpa self-loop/multi-edge) dan ukuran kecil agar bug mudah dibaca.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis program gen.cpp berbasis mt19937_64 untuk membangkitkan array, permutasi, string, pohon acak, dan graf terhubung sederhana.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa mt19937_64 lebih unggul dari rand(): periode 2^19937-1, distribusi seragam 64-bit, dan tak terbatas 32767 seperti rand() di Windows</li><li>Seed deterministik dari argumen CLI atau chrono::steady_clock::now().time_since_epoch().count()</li><li>Membangkitkan pohon acak N simpul: untuk i = 2..N, hubungkan simpul i ke rnd(1, i-1), lalu acak ulang label simpul (shuffle)</li><li>Membangkitkan graf terhubung sederhana M sisi: buat pohon N-1 sisi dulu, lalu tambah M-(N-1) sisi sambil mengecek duplikat di set&lt;pair&lt;int,int&gt;&gt;</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Mersenne Twister 64-bit (mt19937_64) ialah pembangkit bilangan acak semu (PRNG) standar C++11 yang memberi integer acak 64-bit dengan distribusi merata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi bantu rentang [l, r]: ll rnd(ll l, ll r) { return uniform_int_distribution&lt;ll&gt;(l, r)(rng); }. Untuk pohon berbintang atau rantai ekstrem, tambahkan parameter probabilitas atau mode khusus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk menguji solusi Tree DP dengan N = 6, generator membuat sisi (2,1), (3,1), (4,2), (5,4), (6,3), lalu melakukan shuffle pada label {1..6} agar akar tak selalu simpul 1. Hasilnya langsung memicu bug pada kode yang salah mengasumsikan simpul induk selalu memiliki indeks lebih kecil dari anak. Latihan: Bagaimana cara membangkitkan permutasi acak dari 1..N dengan tepat memakai C++ STL?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: pembangkitan kasus uji acak untuk stress testing; pembangkitan kasus anti-hash khusus dibahas pada 6.C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi penyedia input otomatis bagi skrip stress testing di 4.D. Sumber: Laaksonen, Guide to CP (2017) §2.3; Halim dkk., CP4 Book 1 (2020) §1.3.5.</p>
<h4>Kesalahan umum</h4>
<p>Membuat pohon acak hanya dengan menghubungkan i ke i-1 (selalu membentuk garis lurus) hingga gagal menguji kasus pohon bercabang banyak.</p>
</details>
<details>
<summary><h3>D. Stress Testing Otomatis: Membandingkan Brute Force vs Solusi Optimal</h3></summary>
<p><strong>Catatan:</strong> Ketika mendapat WA di kontes dan tak menemukan kesalahan dengan mata telanjang, stress testing ialah senjata paling andal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun loop otomatis (bash/Python) yang bandingkan keluaran solusi optimal (sol.cpp) terhadap solusi brute force sederhana (brute.cpp) pada ribuan kasus kecil.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga komponen stress test: gen.cpp (kasus kecil N = 2..10), brute.cpp (O(2^N) atau O(N^3) yang dijamin benar), dan sol.cpp (optimal yang dicurigai)</li><li>Loop shell: jalankan ./gen $i &gt; in; ./sol &lt; in &gt; out1; ./brute &lt; in &gt; out2; diff -w out1 out2 || break</li><li>Untuk soal dengan banyak jawaban valid (misal konstruktif), ganti diff dengan checker.cpp yang memverifikasi validitas keluaran</li><li>Minimalkan ukuran N pada gen.cpp agar kasus penangkal (counterexample) yang ditemukan mudah ditelusuri dengan tangan dalam 1 menit</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Stress testing ialah metode pengujian diferensial otomatis yang mencari input terkecil di mana solusi cepat memberi keluaran berbeda dari solusi brute force yang terbukti benar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skrip bash 5 baris: for ((i=1; ; i++)); do ./gen $i &gt; in; ./sol &lt; in &gt; o1; ./brute &lt; in &gt; o2; diff -w o1 o2 || { echo "Fail on $i"; break; }; done.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada soal greedy interval dengan N ≤ 2·10^5, solusi optimal kena WA. Tim menulis brute.cpp O(2^N) dalam 12 baris dan gen.cpp dengan N = 5. Pada iterasi ke-17 (dalam &lt; 0,5 detik), skrip berhenti dan menemukan input 5 interval di mana greedy memilih interval terpendek alih-alih yang selesai paling awal. Bug langsung ketemu dan diperbaiki menjadi AC. Latihan: Kapan Anda perlu menulis program checker khusus alih-alih memakai diff -w?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: stress testing mencari bug logika WA; pengujian performa/TLE dibahas pada 5.E.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan generator 4.C dengan solusi Complete Search Bab 7 untuk memvalidasi algoritma Greedy Bab 9 atau DP. Sumber: Halim dkk., CP4 Book 1 (2020) §1.3.5; Laaksonen, CP Handbook (2018) §1.2.</p>
<h4>Kesalahan umum</h4>
<p>Membuat N = 1000 di generator saat stress test hingga brute force lambat dan counterexample yang ditemukan terlalu besar untuk didebug manual.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Edge Cases Kontes (N = 1, N = 0, Array Homogen, Overflow)</h3></summary>
<p><strong>Catatan:</strong> Sebagian besar bug di akhir kontes berasal dari kasus pojok (corner cases) yang jarang muncul di sample test.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan daftar periksa sistematis terhadap kasus batas sebelum menekan tombol Submit.</p>
<h4>Poin bahasan</h4>
<ul><li>Ukuran minimum: N = 0, N = 1, M = 0 (graf tanpa sisi), pohon hanya 1 simpul tanpa anak</li><li>Nilai ekstrem & homogen: semua elemen sama, sudah terurut menaik/menurun, semua nilai 0 atau negatif, atau semua elemen nilai 10^9</li><li>Graf khusus: graf tak terhubung (beberapa komponen), self-loop, multi-edge, graf bipartit atau siklus panjang ganjil</li><li>Operasi modulo negatif di C++: (-3) % 5 == -3 di C++, wajib dinormalisasi dengan ((x % mod) + mod) % mod</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Edge case (kasus pojok) ialah konfigurasi masukan sah di batas ekstrem domain soal yang sering melanggar asumsi implisit dalam logika program.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Normalisasi modulo aman untuk x bertanda apa pun (termasuk negatif): ll norm(ll x, ll mod) { x %= mod; if (x &lt; 0) x += mod; return x; }.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada perhitungan selisih prefix sum modulo 10^9 + 7: (pref[r] - pref[l-1]) % MOD. Jika pref[r] = 200 dan pref[l-1] = 500, hasil langsung di C++ ialah -300 (WA!). Dengan ((pref[r] - pref[l-1]) % MOD + MOD) % MOD, hasilnya tepat 1000000007 - 300 = 999999707. Latihan: Sebutkan 3 edge case yang wajib diuji untuk soal yang meminta 'jarak terpendek pada graf tak berarah berbobot'.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku sebagai prosedur final sebelum submit di semua soal kompetisi; tak menggantikan verifikasi biaya pada Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan diagnosis WA pada 1.C dan bersinergi dengan ketelitian aritmetika 2.C. Sumber: Halim dkk., CP4 Book 1 (2020) §1.4.4; Laaksonen, Guide to CP (2017) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap jika semua Sample Test sudah cocok berarti semua edge case telah aman, lalu langsung mengirim kode tanpa mengecek N = 1 atau overflow.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Analisis Batas Masukan & Pemilihan Kompleksitas</h2></summary>
<p><strong>Catatan:</strong> Batas N yang tertera di bagian Constraints ialah petunjuk terkuat mengenai algoritma apa yang diharapkan oleh pembuat soal.</p>
<details>
<summary><h3>A. Tabel Pemetaan Batas N ke Biaya Target (N ≤ 10 hingga N ≤ 10^18)</h3></summary>
<p><strong>Catatan:</strong> Sebelum memikirkan cara penyelesaian, baca batasan N dulu untuk menyaring kandidat algoritma yang mungkin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan batas N pada soal ke waktu maksimum yang masih lolos batas 1–2 detik di C++.</p>
<h4>Poin bahasan</h4>
<ul><li>N ≤ 10–11: O(N!) (next_permutation, backtracking penuh); N ≤ 18–20: O(2^N) atau O(N · 2^N) (Bitmask DP)</li><li>N ≤ 40: O(2^(N/2)) (Meet-in-the-Middle); N ≤ 100–500: O(N^3) (Floyd-Warshall, Interval DP, Matriks)</li><li>N ≤ 2000–5000: O(N^2) (DP 2D, dua loop bersarang); N ≤ 10^5–2·10^5: O(N log N) atau O(N √N)</li><li>N ≤ 10^6–10^7: O(N) atau O(N log log N) (Linear Sieve, Two Pointers); N ≤ 10^18: O(log N) atau O(1) (Binary Search, Matrix Expo, Math)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan batas N ialah teknik inferensi balik dari batasan ukuran input soal menuju kelas waktu yang jumlah operasinya tak melebihi ~10^8.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika batas soal ialah N ≤ 5000 dengan TL = 2 detik, maka N^2 = 2,5·10^7 operasi (aman), sementara N^2 log N ≈ 3,2·10^8 operasi (berisiko TLE kecuali konstanta kecil).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah soal graf memberi N ≤ 35 dan meminta mencari subset simpul terbesar dengan syarat tertentu. Karena N = 35 terlalu besar untuk 2^35 ≈ 3,4·10^10 namun 2^(35/2) ≈ 2^18 = 262.144 kecil, pemetaan batas N langsung mengarah pada teknik Meet-in-the-Middle (Bab 7.D). Latihan: Jika soal memberi N ≤ 10^5 dengan Q ≤ 10^5 query rentang dan TL = 2 detik, biaya mana tak layak: O(N · Q), O((N + Q) √N), atau O((N + Q) log N)?</p>
<h4>Batas Cakupan</h4>
<p>Sebagai panduan heuristik C++ dengan TL 1–2 detik; variasi faktor konstanta dibahas pada 5.B.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani model operasi 1.D menuju pemilihan teknik di Bab 7–18. Sumber: Laaksonen, CP Handbook (2018) §2.3; Halim dkk., CP4 Book 1 (2020) §1.3.3.</p>
<h4>Kesalahan umum</h4>
<p>Memaksakan solusi O(N log N) yang rumit dengan Segment Tree ketika N ≤ 500 padahal solusi O(N^2) 10 baris sudah AC instan.</p>
</details>
<details>
<summary><h3>B. Faktor Konstanta, Cache Locality, & Mengapa O(N log N) Bisa Kalah/Menang</h3></summary>
<p><strong>Catatan:</strong> Notasi Big-O menyembunyikan faktor konstanta; di kontes, konstanta 20× bisa tentukan antara AC dan TLE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami pengaruh cache locality, alokasi heap dinamis, dan bitset/array statis terhadap kecepatan riil program C++.</p>
<h4>Poin bahasan</h4>
<ul><li>Array statis kontinu (a[N]) jauh lebih ramah cache L1/L2 daripada pointer-chasing pada std::set, std::map, atau linked list</li><li>Mengakses matriks baris-per-baris a[i][j] jauh lebih cepat daripada kolom-per-kolom a[j][i] akibat spatial locality cache line 64-byte</li><li>Operasi std::bitset&lt;N&gt;: memampatkan 64 operasi bit ke 1 instruksi kata mesin hingga O(N^2 / 64) untuk N = 50000 hanya ~3,9·10^7 operasi</li><li>Menghindari pembuatan vector dalam loop terdalam dan memakai vector::reserve atau array statis global</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Cache locality ialah sifat pola akses memori yang berdekatan fisik (spatial) atau sering diakses ulang (temporal) hingga data tetap berada di cache CPU cepat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya efektif bitset 64-bit: T_eff(N) = O(N^2 / w) dengan w = 64. Untuk N = 40.000, N^2 / 64 = 2,5·10^7 operasi kata mesin (~0,05 detik di C++).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada N = 5·10^5, mengurutkan dengan std::sort pada vector&lt;int&gt; (O(N log N), memori kontinu) memakan ~0,04 detik, sementara memasukkan 5·10^5 elemen ke std::set&lt;int&gt; (juga O(N log N), tetapi mengalokasi 5·10^5 node heap terpisah) memakan ~0,45 detik (10× lebih lambat!). Latihan: Jelaskan mengapa floyd_warshall atau DP dengan urutan loop (k, i, j) lebih cepat di CPU daripada urutan tak berurutan cache.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: optimasi tingkat data/cache yang sering muncul di Codeforces/ICPC; optimasi SIMD intrinsik di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi tabel pemetaan 5.A dan menjadi dasar pemilihan struktur array datar pada Segment Tree Bab 12. Sumber: Laaksonen, Guide to CP (2017) §3.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §3.1.</p>
<h4>Kesalahan umum</h4>
<p>Membuat vector&lt;set&lt;int&gt;&gt; ukuran 2·10^5 di setiap iterasi atau memakai map&lt;pair&lt;int,int&gt;, int&gt; dalam loop 10^6 kali padahal bisa memakai vector terurut + lower_bound.</p>
</details>
<details>
<summary><h3>C. Biaya Teramortisasi (stack, queue, Two Pointers, DSU)</h3></summary>
<p><strong>Catatan:</strong> Loop bersarang while dalam for tak otomatis berarti O(N^2) jika pointer atau tumpukan hanya bergerak maju.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis biaya rata-rata per operasi (amortized analysis) hingga kandidat yakin bahwa loop while bersarang tetap berjalan di O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Metode agregat: hitung total eksekusi baris terdalam selama semua program, bukan perkalian batas terburuk tiap iterasi</li><li>Monotonic Stack / Sliding Window Deque: setiap elemen masuk (push) tepat 1 kali dan keluar (pop) maksimal 1 kali → total ≤ 2N operasi</li><li>Two Pointers: pointer kanan r bergerak dari 0 ke N-1 tak pernah mundur; total langkah l dan r maksimal 2N</li><li>Disjoint Set Union (DSU) dengan union by rank + path compression: O(α(N)) per operasi (α(N) ≤ 4 untuk N ≤ 10^80)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Biaya teramortisasi ialah batas atas rata-rata biaya per operasi pada barisan terburuk M operasi, meskipun satu operasi tunggal sesekali bisa memerlukan O(N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika setiap elemen masuk dan keluar dari struktur data maksimal 1 kali selama N iterasi luar, total pekerjaan T(N) ≤ 2N = O(N), hingga biaya teramortisasi per iterasi ialah O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada algoritma Two Pointers mencari subarray terpanjang dengan jumlah ≤ K pada array positif N = 10^5: loop luar menggeser r N kali, dan loop while (sum &gt; K) menggeser l. Meskipun pada satu iterasi r loop while bisa berputar 50.000 kali, selama semua eksekusi l hanya bertambah maksimal N kali. Total langkah l + r ≤ 2·10^5 (O(N), jauh &lt; 1 detik). Latihan: Buktikan dengan argumen total push/pop mengapa Next Greater Element memakai monotonic stack berjalan di O(N).</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: analisis amortisasi praktis untuk pola kontes; metode potensial formal dibahas pada Buku 06 / CLRS §16.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar keyakinan biaya Two Pointers Bab 8.E dan DSU Bab 15.A. Sumber: Laaksonen, CP Handbook (2018) §8.1–8.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §16.1.</p>
<h4>Kesalahan umum</h4>
<p>Menolak ide Two Pointers atau Monotonic Stack karena salah mengira adanya while dalam for membuat biaya menjadi O(N^2).</p>
</details>
<details>
<summary><h3>D. Estimasi Memori (MLE): Array 64-Bit, vector&lt;vector&lt;int&gt;&gt;, & Batas 256 MB</h3></summary>
<p><strong>Catatan:</strong> Setiap kontainer STL memiliki overhead pointer dan kapasitas; hitung byte sebelum coding mencegah MLE.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung kebutuhan memori total struktur data (array statis, vector bersarang, graf, Segment Tree) agar aman &lt; 256 MB atau 64 MB.</p>
<h4>Poin bahasan</h4>
<ul><li>Ukuran tipe dasar: bool/char = 1 B, int = 4 B, long long/double = 8 B, pair&lt;ll,ll&gt; = 16 B</li><li>Overhead STL: std::vector kosong = 24 B; std::set/map node = ~48 B per elemen; vector&lt;vector&lt;int&gt;&gt; jumlah N memakan ≥ 24·N byte dasar</li><li>Segment Tree ukuran 4·N bertipe long long: untuk N = 2·10^5 memakan 8·10^5 × 8 B ≈ 6,4 MB (aman)</li><li>Teknik hemat memori: ganti vector&lt;vector&lt;int&gt;&gt; graf statis dengan CSR/Forward-Star jika N = 10^6, dan kompresi 2D DP ke 1D rolling array</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Memory Limit (ML) ialah batas puncak RAM (resident set size + stack) yang diizinkan hakim daring selama proses eksekusi berlangsung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total Memori (MB) ≈ Σ (jumlah_elemen_i × (ukuran_data_i + overhead_node_i)) / 1024^2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada N = 10^6 dengan graf M = 10^6 sisi, memakai set&lt;int&gt; adj[10^6] memakan ~24–48 MB untuk array header set plus ~48 B × 2·10^6 ≈ 96 MB untuk node, ditambah fragmentasi heap yang rawan melampaui batas 128 MB. Memakai vector&lt;int&gt; adj[N] yang telah di-reserve atau CSR memakan hanya ~16–24 MB. Latihan: Hitung total memori Sparse Table int st[20][200005] dalam MB.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: estimasi kapasitas RAM untuk struktur data kontes; alokasi memori dinamis sistem operasi di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menindaklanjuti verdict MLE dari 1.C dan menjadi pedoman saat rancang Sparse Table (Bab 11) dan Dynamic SegTree (Bab 12). Sumber: Halim dkk., CP4 Book 1 (2020) §2.2–2.4; Laaksonen, CP Handbook (2018) §2.1.</p>
<h4>Kesalahan umum</h4>
<p>Membuat Segment Tree atau tabel DP ukuran 2·10^7 bertipe long long global hingga langsung meledak MLE sebelum main() dijalankan.</p>
</details>
<details>
<summary><h3>E. Pengukuran Waktu Eksekusi Lokal & Antisipasi Worst-Case Input</h3></summary>
<p><strong>Catatan:</strong> Menguji solusi hanya pada contoh kecil tak membuktikan solusi lolos batas waktu 1–2 detik di server.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengukur waktu pada kasus batas maksimal (worst-case input) lokal dengan -O2 dan chrono::steady_clock.</p>
<h4>Poin bahasan</h4>
<ul><li>Selalu uji waktu dengan flag -O2 (bukan -O0 dan bukan -fsanitize)</li><li>Bangkitkan 1 kasus uji batas maksimal (misal N = 2·10^5, T = 10^4 dengan Σ N = 2·10^5) lewat generator untuk mengukur waktu riil</li><li>Mengukur waktu di C++ memakai chrono::steady_clock::now() dan duration_cast&lt;milliseconds&gt;</li><li>Waspadai worst-case khusus: graf bintang (derajat N-1) pada iterasi tetangga, atau input sudah terurut pada struktur tak seimbang</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Worst-case benchmark ialah pengujian program pada masukan ukuran maksimum pemicu jalur eksekusi terpanjang dari algoritma yang ditulis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Target keamanan lokal: jika TL soal = 1,0 detik, usahakan waktu lokal pada kasus maksimal berada di bawah 0,4–0,5 detik untuk memberi margin perbedaan CPU hakim daring.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah solusi Mo's Algorithm (Bab 18.B) untuk N = 10^5, Q = 10^5 diuji pada generator maksimal dengan blok B = 320 dan kompilasi -O2. Pengukuran lokal memperlihatkan 0,68 detik. Mengubah pengurutan query menjadi pola zig-zag (Hilbert/odd-even block) memangkas waktu menjadi 0,34 detik hingga aman pada TL 1 detik. Latihan: Mengapa pengujian performa pada kasus N = 10^5 dengan graf acak belum tentu cukup untuk menguji solusi graf yang sensitif terhadap derajat simpul?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: pengukuran waktu mikro lokal sebelum submit; profiling level instruksi tak diperlukan di kontes.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan alur uji dari Bab 4 sebelum mengirim solusi ke server. Sumber: Laaksonen, Guide to CP (2017) §3.1–3.2; Halim dkk., CP4 Book 1 (2020) §1.3.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur waktu program dengan mengompilasi tanpa -O2 lalu panik mengoptimasi kode padahal di server hakim daring -O2 aktif dan kode sudah cukup cepat.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Teknik Kode Ad Hoc, Simulasi, & STL C++ Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Mengubah ide menjadi kode bersih bebas bug dengan manfaatkan kontainer STL C++ dan struktur Policy-Based.</p>
<details>
<summary><h3>A. Simulasi & Ad Hoc Tanpa Bug (Grid Arah dx/dy, State Transition, Periodisitas)</h3></summary>
<p><strong>Catatan:</strong> Soal pembuka di ICPC dan AtCoder sering berupa simulasi murni yang menguji kerapian indeks dan deteksi siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan simulasi grid, pergeseran arah, serta deteksi siklus state (periodisitas) untuk langkah K hingga 10^18.</p>
<h4>Poin bahasan</h4>
<ul><li>Array arah grid standar: const int dx[] = {-1, 0, 1, 0}, dy[] = {0, 1, 0, -1}; (putar kanan: d = (d + 1) % 4, putar kiri: d = (d + 3) % 4)</li><li>Pengecekan batas grid rapi lewat fungsi lambda: auto valid = [&](int x, int y) { return x ≥ 0 && x &lt; n && y ≥ 0 && y &lt; m; };</li><li>Simulasi K langkah besar (K ≤ 10^18) pada ruang state terbatas S ≤ 10^5: deteksi siklus (ekor panjang μ dan periode λ) lalu lompat dengan modulo</li><li>Memisahkan fungsi transisi state agar mudah didebug dan diuji per langkah</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Periodisitas state ialah fenomena di mana urutan transisi deterministik pada himpunan state berhingga S pasti mengulang state yang pernah dikunjungi setelah maksimal |S| + 1 langkah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika state mengulang pada langkah t_2 (pertama kali di t_1 &lt; t_2), maka ekor μ = t_1 dan panjang siklus λ = t_2 - t_1. Untuk K ≥ μ, posisi akhir identik dengan langkah ke μ + ((K - μ) % λ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah robot bergerak pada state ukuran 100 dengan K = 10^12 langkah. Pencatatan waktu kunjungan pertama vis[state] menemukan state berulang di langkah t_2 = 14 dengan kunjungan pertama di t_1 = 6 (μ = 6, λ = 8). Posisi pada K = 10^12 sama dengan posisi pada langkah 6 + ((10^12 - 6) % 8) = 6 + (999999999994 % 8) = 6 + 2 = 8. Latihan: Diberi array arah {N, E, S, W} searah jarum jam; jika arah awal ialah S (indeks 2), ke indeks arah mana robot menghadap setelah 7 kali putar kiri 90 derajat?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: simulasi deterministik dan deteksi siklus sederhana; algoritma cycle-finding Floyd Tortoise-Hare memori O(1) dicatat sebagai alternatif.</p>
<h4>Keterkaitan</h4>
<p>Menyambung dasar Ad Hoc dengan struktur data STL pada 6.B. Sumber: Halim dkk., CP4 Book 1 (2020) §1.6; Halim dkk., CP4 Book 2 (2020) §5.6.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan modulo K % λ langsung tanpa mengurangi ekor μ dulu ketika K ≥ μ, hingga state mendarat di bagian ekor sebelum siklus.</p>
</details>
<details>
<summary><h3>B. STL Kontainer Urutan & Asosiatif (vector, deque, set, multiset, map)</h3></summary>
<p><strong>Catatan:</strong> Memilih kontainer STL yang tepat langsung memangkas puluhan baris kode struktur data manual.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memakai vector, deque, set, multiset, dan map beserta metode pencarian O(log N) tepat guna.</p>
<h4>Poin bahasan</h4>
<ul><li>std::multiset: menyimpan elemen duplikat terurut; perangkap fatal: ms.erase(x) menghapus SEMUA kemunculan x, sementara ms.erase(ms.find(x)) menghapus tepat 1 buah</li><li>Lower/upper bound pada set/map: wajib pakai s.lower_bound(x) (O(log N)), BUKAN std::lower_bound(s.begin(), s.end(), x) yang berjalan O(N)!</li><li>std::deque: push/pop di kedua ujung di O(1) teramortisasi untuk Sliding Window Minimum dan 0-1 BFS</li><li>Menghindari pembuatan entri liar di std::map: pakai mp.count(k) atau mp.find(k) alih-alih if (mp[k] == 0) agar tak menyisipkan kunci baru</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Iterator non-random-access (bidirectional iterator pada std::set/std::map) tak mendukung aritmetika loncat O(1), hingga algoritma std::lower_bound umum harus melangkah satu per satu di O(N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya s.lower_bound(x) = O(log N) memakai struktur Red-Black Tree internal; std::lower_bound(s.begin(), s.end(), x) = O(N) langkah advance() (TLE pada N = 10^5!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada multiset&lt;int&gt; ms = {5, 5, 8}, memanggil ms.erase(5) menyisakan {8} (kedua angka 5 hilang). Untuk menghapus tepat satu angka 5, periksa auto it = ms.find(5); if (it != ms.end()) ms.erase(it); hingga tersisa {5, 8}. Latihan: Mengapa memanggil distance(s.begin(), it) pada std::set ukuran 10^5 dalam loop memicu TLE?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penggunaan STL asosiatif dan urutan yang sering salah dipakai di kontes; tak mengulang fungsi dasar vector.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat untuk anti-hash-blowup di 6.C dan Ordered Set di 6.E. Sumber: Halim dkk., CP4 Book 1 (2020) §2.3.3; Laaksonen, CP Handbook (2018) §4.2–4.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai ms.erase(val) dalam loop multiset saat ingin menghapus satu kemunculan saja, atau memanggil std::lower_bound pada std::set.</p>
</details>
<details>
<summary><h3>C. Anti-Hash-Blowup unordered_map (custom_hash SplitMix64) & gp_hash_table</h3></summary>
<p><strong>Catatan:</strong> Di Codeforces, solusi yang memakai std::unordered_map standar hampir pasti di-hack menjadi TLE O(N^2).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengamankan tabel hash C++ dari serangan anti-hash test memakai custom_hash berbasis SplitMix64 atau beralih ke gp_hash_table.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa std::unordered_map rawan: fungsi hash identitas di libstdc++ memetakan integer ke dirinya sendiri modulo ukuran bucket prima tetap</li><li>Hack klasik: mengirimkan N = 2·10^5 kelipatan prima internal GCC (misal 107897) membuat semua kunci menumpuk di 1 bucket</li><li>Solusi custom_hash: menggabungkan x dengan waktu steady_clock saat runtime melalui fungsi pengacak SplitMix64</li><li>Alternatif cepat: __gnu_pbds::gp_hash_table&lt;ll, int, custom_hash&gt; (open addressing, 2–3× lebih cepat daripada unordered_map)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Hash collision blowup ialah kondisi di mana himpunan kunci masukan dirancang adversarial untuk jatuh ke bucket tabel hash yang sama hingga waktu pencarian turun dari O(1) menjadi O(N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Fungsi pengacak SplitMix64: x += 0x9e3779b97f4a7c15; x = (x ^ (x &gt;&gt; 30)) * 0xbf58476d1ce4e5b9; x = (x ^ (x &gt;&gt; 27)) * 0x94d049bb133111eb; kembalikan x ^ (x &gt;&gt; 31) dengan offset acak FIXED_RANDOM.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kode DP/frekuensi di Codeforces memakai unordered_map&lt;long long, int&gt; cnt untuk N = 2·10^5. Tanpa custom_hash, test anti-hash memicu 2·10^10 perbandingan (TLE &gt; 2 detik). Setelah mengganti deklarasi menjadi unordered_map&lt;long long, int, custom_hash&gt; cnt (atau gp_hash_table), waktu turun menjadi 0,06 detik (AC). Latihan: Mengapa menambahkan konstanta acak FIXED_RANDOM yang diambil dari steady_clock::now() membuat test statis dari hacker tak dapat memprediksi tabrakan bucket?</p>
<h4>Batas Cakupan</h4>
<p>Khusus lingkungan GCC di kontes (Codeforces/ICPC/AtCoder); untuk N elemen terbatas, Coordinate Compression (10.D) sering kali lebih cepat lagi.</p>
<h4>Keterkaitan</h4>
<p>Menangkal skenario hacking yang dijelaskan pada 3.C dan melengkapi opsi peta cepat selain std::map di 6.B. Sumber: Laaksonen, CP Handbook (2018) §4.2; Halim dkk., CP4 Book 1 (2020) §2.3.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai std::unordered_map standar tanpa custom_hash di Codeforces hanya karena mengira rata-rata O(1) selalu aman.</p>
</details>
<details>
<summary><h3>D. Custom Comparator pada sort & priority_queue (Strict Weak Ordering)</h3></summary>
<p><strong>Catatan:</strong> Komparator yang mengembalikan true saat dua elemen nilai sama melanggar Strict Weak Ordering dan memicu segfault pada std::sort.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis fungsi pembanding (lambda atau struct) yang sah untuk std::sort dan std::priority_queue tanpa bug Runtime Error.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat Strict Weak Ordering: irreflexive (comp(a, a) == false), asymmetric (jika comp(a, b) maka !comp(b, a)), dan transitive</li><li>Bahaya menulis return a.val ≤ b.val: jika ada elemen sama dalam array, introsort GCC bisa membaca di luar batas array dan crash</li><li>Inversi arah priority_queue: priority_queue&lt;T, vector&lt;T&gt;, greater&lt;T&gt;&gt; memberi Min-Heap, kebalikan dari std::sort</li><li>Tips bersih: ubah struct menjadi tuple / tie(a.x, a.y) atau kembalikan a.x != b.x ? a.x &lt; b.x : a.y &gt; b.y</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Strict Weak Ordering ialah relasi urutan parsial ketat (&lt;) di mana dua elemen tak saling mendahului membentuk kelas ekuivalensi yang konsisten.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk struct P { int a, b; } yang diurutkan menaik pada a lalu menurun pada b: [](const P& x, const P& y) { if (x.a != y.a) return x.a &lt; y.a; return x.b &gt; y.b; }.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika 20 elemen nilai sama diurutkan dengan lambda [](int a, int b) { return a ≤ b; }, std::sort GCC menggeser pointer melewati batas awal array (RE/Segfault). Memperbaiki ≤ menjadi &lt; langsung memastikan comp(x, x) == false dan mengurutkan dengan aman. Latihan: Tuliskan deklarasi priority_queue untuk menyimpan pair&lt;long long, int&gt; agar elemen dengan first TERKECIL selalu berada di puncak (top).</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: mekanika komparator C++ STL; penentuan kriteria pengurutan untuk algoritma Greedy dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen krusial pada Exchange Argument Greedy (Bab 9) dan Mo's Algorithm (Bab 18.B). Sumber: Halim dkk., CP4 Book 1 (2020) §2.2.2 & §2.3.1; Laaksonen, CP Handbook (2018) §3.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan kata kunci const & pada parameter lambda di priority_queue atau keliru memakai ≤ di komparator std::sort.</p>
</details>
<details>
<summary><h3>E. Policy-Based Data Structure (tree / Ordered Set) untuk order_of_key & find_by_order</h3></summary>
<p><strong>Catatan:</strong> Ordered Set dari ekstensi pb_ds memberi kemampuan mencari elemen ke-k terbesar dan hitung jumlah elemen &lt; x di O(log N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memakai __gnu_pbds::tree sebagai Order Statistics Tree di C++ memecahkan soal kueri peringkat dinamis tanpa menulis Fenwick/SegTree.</p>
<h4>Poin bahasan</h4>
<ul><li>Header khusus GCC: #include &lt;ext/pb_ds/assoc_container.hpp&gt; dan #include &lt;ext/pb_ds/tree_policy.hpp&gt;</li><li>order_of_key(k): mengembalikan jumlah elemen dalam set yang nilainya mutlak lebih kecil dari k di O(log N)</li><li>find_by_order(k): mengembalikan iterator ke elemen ke-k (berbasis 0) di O(log N)</li><li>Mendukung multiset dengan menyimpan pair&lt;T, int&gt; (nilai, id_unik) karena tree standar hanya menyimpan kunci unik</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Order Statistics Tree ialah pohon pencarian biner seimbang yang setiap simpulnya menyimpan ukuran sub-pohonnya hingga operasi peringkat (rank) dan seleksi (select) berjalan di O(log N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Deklarasi: template&lt;typename T&gt; using ordered_set = tree&lt;T, null_type, less&lt;T&gt;, rb_tree_tag, tree_order_statistics_node_update&gt;;. Jumlah elemen di rentang [L, R] = os.order_of_key(R + 1) - os.order_of_key(L).</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi ordered_set S = {10, 20, 35, 50}. Pemanggilan S.order_of_key(35) mengembalikan 2 (ada 2 elemen &lt; 35, yaitu 10 dan 20), sementara *S.find_by_order(2) mengembalikan 35. Untuk hitung jumlah elemen di rentang [15, 40]: S.order_of_key(41) - S.order_of_key(15) = 3 - 1 = 2 ({20, 35}). Latihan: Bagaimana cara memakai ordered_set hitung jumlah inversi pada array A selama N dalam 10 baris kode?</p>
<h4>Batas Cakupan</h4>
<p>Khusus compiler GCC (standar ICPC/Codeforces/AtCoder); bila nilai berada di rentang kecil atau memerlukan update range, gunakan Fenwick/SegTree (Bab 11–12).</p>
<h4>Keterkaitan</h4>
<p>Menyediakan alternatif instan Order Statistics sebelum mempelajari struktur data rentang manual di Bab 11–12. Sumber: Halim dkk., CP4 Book 1 (2020) §2.3.4; Laaksonen, CP Handbook (2018) §4.5.</p>
<h4>Kesalahan umum</h4>
<p>Memakai less_equal&lt;T&gt; langsung pada ordered_set lalu memanggil erase(x) (tak bekerja semestinya karena lower_bound berubah makna); solusi aman ialah memakai pair&lt;T, int&gt; dengan less&lt;pair&lt;T, int&gt;&gt;.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Complete Search, Backtracking, Pruning, & Meet-in-the-Middle</h2></summary>
<p><strong>Catatan:</strong> Untuk batasan N ≤ 20 hingga N ≤ 40, pencarian menyeluruh yang dipangkas atau dibelah dua menjadi senjata paling bersih dan bebas asumsi.</p>
<details>
<summary><h3>A. Iterasi Subhimpunan & Permutasi (Bitmask & next_permutation)</h3></summary>
<p><strong>Catatan:</strong> Menghasilkan semua 2^N subhimpunan atau N! permutasi dengan kode 5 baris di C++.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan enumerasi subhimpunan iteratif berbasis bitmask dan enumerasi permutasi dengan std::next_permutation.</p>
<h4>Poin bahasan</h4>
<ul><li>Loop subhimpunan: for (int mask = 0; mask &lt; (1 &lt;&lt; n); mask++) dengan pengujian bit (mask &gt;&gt; i) & 1</li><li>Permutasi: wajib memanggil sort(all(p)) dulu sebelum loop do { ... } while (next_permutation(all(p)));</li><li>Batas aman 1 detik: 2^N untuk N ≤ 20 (≈10^6), dan N! untuk N ≤ 10 (3.628.800) atau N ≤ 11 dengan kerja minimal</li><li>Penghindaran rekursi tak perlu: loop bitmask iteratif lebih cepat dan bebas overhead call stack</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Complete search iteratif ialah teknik mencoba semua ruang kandidat solusi terstruktur memakai iterasi integer atau leksikografis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah kandidat: 2^N untuk subhimpunan dari N elemen; N! untuk semua permutasi N elemen berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi N = 3 elemen {2, 5, 9}. Iterasi mask = 0..7 memberi 8 subhimpunan: {} (000), {2} (001), {5} (010), {2,5} (011), {9} (100), {2,9} (101), {5,9} (110), {2,5,9} (111). Jika dicari jumlah terdekat ke 10, kandidat {2,9} = 11 dan {9} = 9 diuji langsung. Latihan: Jika array p = {3, 1, 2} TIDAK diurutkan sebelum do..while(next_permutation), berapa banyak permutasi yang akan terlewat?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: enumerasi penuh tanpa percabangan rumit; pemangkasan cabang dibahas pada 7.B.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan manipulasi bit dari 2.E dan menjadi pembangun brute force untuk stress testing 4.D. Sumber: Laaksonen, CP Handbook (2018) §5.1–5.2; Halim dkk., CP4 Book 1 (2020) §3.2.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memanggil sort(all(p)) sebelum memakai next_permutation hingga hanya mengecek permutasi yang lebih besar leksikografis dari posisi awal.</p>
</details>
<details>
<summary><h3>B. Backtracking & Pruning Agresif pada Ruang Pencarian Kontes</h3></summary>
<p><strong>Catatan:</strong> Dengan pemangkasan simetri dan batas bawah/atas yang tepat, pencarian eksponensial bisa berjalan ribuan kali lebih cepat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan teknik pruning (pemangkasan awal, pengurutan kandidat, pemecahan simetri) untuk menaklukkan soal N-Queens, Sudoku, atau Grid Path.</p>
<h4>Poin bahasan</h4>
<ul><li>Feasibility pruning: hentikan rekursi seketika saat syarat soal sudah dilanggar (misal jumlah saat ini sudah &gt; target pada angka positif)</li><li>Optimality pruning (Branch & Bound): hentikan jika skor saat ini + batas atas sisa potensi tetap lebih buruk dari best_ans</li><li>Symmetry breaking: kunci pilihan pertama (misal hanya setengah papan untuk simetri cermin) untuk memangkas ruang 2×–8×</li><li>Bitmask tracking pada grid/N-Queens: ganti array boolean visited kolom/diagonal dengan integer bitmask O(1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Pruning ialah penghentian cabang pohon pencarian rekursif lebih awal ketika dapat dibuktikan bahwa tiada turunan cabang itu yang dapat memberi solusi sah atau optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada N-Queens, diagonal utama (r - c + n - 1) dan diagonal sekunder (r + c) dilacak dengan dua integer 32-bit d1, d2 serta kolom col di O(1) per langkah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menghitung jumlah jalur pada grid 7×7 dari (0,0) ke (6,6) yang mengunjungi semua 49 sel tepat satu kali (CSES Grid Paths): tanpa pruning, cabang &gt; 10^12 (TLE). Dengan menambahkan 3 pruning (sudut kanan-bawah dicapai sebelum langkah 48, menabrak dinding sambil kiri-kanan kosong membelah grid jadi dua komponen terputus), jumlah panggilan turun menjadi ~2,0·10^5 (&lt; 0,01 detik). Latihan: Mengapa menabrak batas atas sambil kiri dan kanan belum dikunjungi pasti membuat jalur tak dapat mengunjungi semua sel grid?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: teknik pruning praktis dalam kontes; analisis teoretis CSP tak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan Complete Search 7.A dan menjadi persiapan menuju Meet-in-the-Middle 7.D. Sumber: Laaksonen, CP Handbook (2018) §5.3–5.4; Halim dkk., CP4 Book 1 (2020) §3.2.2.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan pengecekan keterhubungan komponen dengan BFS/DFS penuh di setiap langkah backtracking (terlalu lambat) alih-alih cek pola lokal 4-tetangga O(1).</p>
</details>
<details>
<summary><h3>C. Enumerasi Subhimpunan Mask O(3^N) & Pengenalan SOS DP</h3></summary>
<p><strong>Catatan:</strong> Trik loop sub = (sub - 1) & mask menghemat faktor konstanta besar untuk soal N ≤ 15, sementara SOS DP menembus N ≤ 20.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan iterasi semua pasangan (mask, submask) di O(3^N) dan pahami prinsip Sum over Subsets (SOS) DP di O(N · 2^N).</p>
<h4>Poin bahasan</h4>
<ul><li>Bukti jumlah pasangan (mask, submask): tiap elemen i punya 3 status (tak di mask, di mask tapi tak di sub, di keduanya) → total tepat 3^N</li><li>Kode C++: for (int sub = mask; sub; sub = (sub - 1) & mask) { ... } plus penanganan sub = 0</li><li>Batas praktis O(3^N): cepat untuk N ≤ 14 (3^14 = 4,78·10^6), masih lolos untuk N = 15 (1,43·10^7) atau N = 16 dengan operasi sederhana</li><li>SOS DP (Sum over Subsets): hitung F[mask] = Σ_{sub ⊆ mask} A[sub] di O(N · 2^N) melalui transisi per dimensi bit i = 0..N-1</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>SOS DP ialah teknik pemrograman dinamis berbasis dimensi bit yang mengakumulasi nilai semua subhimpunan di O(N · 2^N), jauh lebih cepat dari O(3^N) saat N = 20.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Inisialisasi dp[mask] = A[mask]; untuk i = 0..N-1: untuk mask = 0..(2^N)-1: jika (mask &gt;&gt; i) & 1: dp[mask] += dp[mask ^ (1 &lt;&lt; i)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk N = 20, iterasi submask O(3^20) = 3,48·10^9 operasi (TLE!). Dengan SOS DP, jumlah operasi hanyalah 20 × 2^20 = 20 × 1.048.576 ≈ 2,1·10^7 operasi (~0,03 detik di C++, AC). Pada N = 2 dengan A = [1, 2, 3, 4], setelah i = 0: [1, 3, 3, 7]; setelah i = 1: [1, 3, 4, 10] (dp[3] = 1+2+3+4 = 10). Latihan: Hitung jumlah iterasi total 3^N vs N · 2^N untuk N = 16.</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan SOS DP untuk kontes Codeforces Div. 1/2; variasi Bitmask DP wawancara dasar sudah dibahas di Buku 24 Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Memperluas trik bitmask dari 2.E dan melengkapi teknik eksponensial sebelum pembelahan ruang di 7.D. Sumber: Laaksonen, CP Handbook (2018) §10.3–10.5; Halim dkk., CP4 Book 2 (2020) §8.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada SOS DP, menukar urutan loop (menaruh loop mask di luar dan loop bit i di dalam) hingga hasil penjumlahan antar-dimensi menjadi salah hitung berkali-kali.</p>
</details>
<details>
<summary><h3>D. Meet-in-the-Middle (N ≤ 40): Membelah Ruang Eksponensial Menjadi O(2^(N/2))</h3></summary>
<p><strong>Catatan:</strong> Ketika N = 40 terlalu besar untuk 2^40, membelah input menjadi dua bagian ukuran 20 mengubah masalah mustahil menjadi 10^6.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan teknik Meet-in-the-Middle dengan pemisahan dua himpunan (N/2), pengurutan/hashing separuh pertama, dan pencarian biner/two-pointer pada separuh kedua.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembagian input: A_left berisi N/2 elemen pertama (maksimal 2^20 ≈ 10^6 kombinasi), A_right berisi sisanya</li><li>Bangkitkan semua hasil bagian kiri ke vector L, urutkan L (O(2^(N/2) log 2^(N/2)))</li><li>Untuk tiap hasil r dari bagian kanan, cari nilai komplementer di L memakai upper_bound / lower_bound atau Two Pointers</li><li>Aplikasi klasik: Subset Sum N ≤ 40 dengan nilai hingga 10^15 (di mana DP knapsack O(N·W) tak muat)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Meet-in-the-Middle ialah paradigma membagi masalah ukuran N menjadi dua submasalah independen ukuran N/2, lalu menggabungkan hasil keduanya efisien.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu turun dari O(2^N) menjadi O(2^(N/2) · (N/2)) atau O(2^(N/2)) jika memakai penggabungan Two Pointers pada dua daftar terurut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi array {1, 3, 5, 7} dan target X = 10 (N = 4). Kiri {1, 3} memberi L = {0, 1, 3, 4} (terurut). Kanan {5, 7} memberi R = {0, 5, 7, 12}. Untuk r = 7 ∈ R, kita cari X - r = 3 di L → ditemukan (1 cara: {3, 7}). Untuk N = 40, 2^20 = 1.048.576 elemen per sisi berjalan &lt; 0,2 detik di C++. Latihan: Berapa ukuran vektor L dan R untuk N = 36?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: Meet-in-the-Middle untuk subhimpunan dan pencarian berarah dua sisi (bidirectional BFS); BSGS teori bilangan dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menjawab petunjuk batas N ≤ 40 dari tabel 5.A memakai pengurutan/binary search Bab 8. Sumber: Laaksonen, CP Handbook (2018) §5.5; Halim dkk., CP4 Book 2 (2020) §8.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai std::map&lt;ll, ll&gt; atau unordered_map tanpa custom_hash untuk menyimpan 2^20 elemen L hingga terkena MLE atau TLE, padahal vector&lt;ll&gt; + sort jauh lebih cepat dan hemat RAM.</p>
</details>
<details>
<summary><h3>E. Iterative Deepening (IDA*) & Bidirectional Search pada State Space Kontes</h3></summary>
<p><strong>Catatan:</strong> Untuk teka-teki seperti 15-Puzzle atau graf transformasi string dengan faktor cabang kecil, pencarian dua arah memangkas ruang kuadratik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memakai Bidirectional BFS dan Iterative Deepening DFS (IDDFS / IDA*) ketika batas kedalaman solusi kecil namun ruang state meledak.</p>
<h4>Poin bahasan</h4>
<ul><li>Bidirectional BFS: jalankan BFS serentak dari start dan target, selalu ekspansi sisi dengan antrean lebih kecil, berhenti saat bertemu</li><li>Pengurangan state: jika faktor cabang b = 4 dan kedalaman d = 14, BFS satu arah mengunjungi ~4^14 ≈ 2,6·10^8 state, sementara dua arah hanya 2 × 4^7 ≈ 32.768 state</li><li>IDDFS: menjalankan DFS dengan batas kedalaman maks 1, 2, 3, ... untuk menghemat memori O(d) alih-alih O(b^d) milik BFS</li><li>IDA*: menambahkan fungsi heuristik h(state) yang admissible (tak melebihi jarak nyata) untuk memangkas cabang dengan g + h &gt; limit</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Heuristik admissible ialah fungsi taksiran jarak sisa h(s) yang selalu memenuhi h(s) ≤ jarak_sebenarnya(s, target) hingga pemangkasan g(s) + h(s) &gt; limit tak pernah membuang solusi optimal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya state Bidirectional BFS untuk jarak d dan faktor cabang b ialah O(b^(d/2)) dibanding O(b^d) pada BFS standar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada transformasi kubus Rubik 2×2 atau string panjang 8 dengan 4 operasi per langkah dan jarak maksimal d = 12: BFS satu arah memakan 4^12 = 16.777.216 state (berisiko MLE/TLE), sementara Bidirectional BFS hanya mengunjungi sekitar 2 × 4^6 = 8.192 state (&lt; 0,02 detik). Latihan: Mengapa pada IDA* kita wajib memastikan fungsi h(s) tak pernah melebihi jarak sebenarnya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: penerapan kontes ICPC untuk state-space puzzle; A* untuk pathfinding game dibahas di cabang AI/Game.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi teknik pembelahan ruang Meet-in-the-Middle dari 7.D dalam konteks graf state. Sumber: Halim dkk., CP4 Book 1 (2020) §3.2.2; Skiena, Algorithm Design Manual Ed. 3 (2020) §9.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada Bidirectional BFS dengan bobot sisi tak seragam, langsung berhenti saat simpul pertama bertemu tanpa mengecek kemungkinan jalur lain yang lebih pendek.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Binary Search on Answer, Ternary Search, & Two-Pointer Kontes</h2></summary>
<p><strong>Catatan:</strong> Mengubah masalah optimasi menjadi masalah keputusan ya/tak yang monotonik ialah salah satu teknik paling sering muncul di Codeforces.</p>
<details>
<summary><h3>A. Binary Search on Answer (Monotonik Predikat can(x))</h3></summary>
<p><strong>Catatan:</strong> Kapan pun soal berbunyi 'maksimumkan nilai minimum' atau 'minimumkan nilai maksimum', curigai Binary Search on Answer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan fungsi predikat monotonik can(mid) dan menulis loop binary search bebas bug infinite loop serta off-by-one.</p>
<h4>Poin bahasan</h4>
<ul><li>Ciri khas soal: jawaban berada di rentang [L, R] (hingga 10^18) dan jika nilai x valid maka semua x' &gt; x (atau x' &lt; x) juga valid</li><li>Template aman berbasis variabel ans: while (lo ≤ hi) { ll mid = lo + (hi - lo) / 2; if (can(mid)) { ans = mid; lo = mid + 1; } else hi = mid - 1; }</li><li>Menghindari overflow penjumlahan (lo + hi) / 2 saat lo dan hi mendekati 10^18 dengan lo + (hi - lo) / 2 atau std::midpoint</li><li>Biaya total: O(T_can · log(R - L)), di mana log2(10^18) ≈ 60 iterasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi predikat monotonik P(x) ialah fungsi nilai boolean yang pada domain terurut hanya berubah nilai tepat satu kali (dari false ke true atau dari true ke false).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencari nilai MINIMUM yang valid: jika can(mid) benar, simpan ans = mid dan geser hi = mid - 1; jika salah, geser lo = mid + 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Membagi array [7, 2, 5, 10, 8] menjadi K = 2 subarray kontigu dengan jumlah maksimal per subarray seminimal mungkin. Rentang [lo, hi] = [10, 32]. mid = 21 → can(21): [7,2,5] (14) + [10,8] (18) → 2 bagian (valid, ans=21, hi=20). mid = 15 → [7,2,5] (14), [10] (10), [8] (8) → 3 bagian (gagal, lo=16). Pencarian berlanjut hingga konvergen ke ans = 18 (partisi [7, 2, 5] = 14 dan [10, 8] = 18). Latihan: Berapa iterasi maksimum Binary Search untuk rentang jawaban [1, 10^18]?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: pencarian biner pada domain integer; pencarian bilangan real dibahas di 8.B.</p>
<h4>Keterkaitan</h4>
<p>Berpasangan dengan algoritma Greedy pada fungsi can(mid) dari Bab 9. Sumber: Laaksonen, CP Handbook (2018) §3.3; Halim dkk., CP4 Book 1 (2020) §3.3.1.</p>
<h4>Kesalahan umum</h4>
<p>Salah memilih batas bawah lo = 0 alih-alih max(a[i]) pada masalah partisi, atau membuat infinite loop ketika menulis lo = mid saat selisih hi - lo = 1.</p>
</details>
<details>
<summary><h3>B. Binary Search Bilangan Real (100 Iterasi Tetap vs Toleransi Epsilon)</h3></summary>
<p><strong>Catatan:</strong> Memakai while (hi - lo &gt; 1e-9) pada nilai besar (misal 10^9) sering memicu infinite loop karena presisi double habis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan binary search pada bilangan real memakai jumlah iterasi tetap (fixed 80–100 iterasi) yang aman dari batas presisi IEEE 754.</p>
<h4>Poin bahasan</h4>
<ul><li>Mengapa while (hi - lo &gt; 1e-9) berbahaya: jika jawaban ~10^9, selisih dua double berdekatan sudah ~10^-7 hingga hi - lo &gt; 1e-9 tak pernah berhenti</li><li>Solusi standar kontes: for (int it = 0; it &lt; 100; it++) { long double mid = (lo + hi) / 2.0; ... }</li><li>Ketelitian setelah 100 iterasi pada rentang awal 10^9: panjang interval tersisa 10^9 / 2^100 ≈ 7,9 × 10^-22 (jauh melampaui presisi long double!)</li><li>Pastikan tetap mencetak hasil dengan cout &lt;&lt; fixed &lt;&lt; setprecision(10) &lt;&lt; lo &lt;&lt; '\n';</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fixed-iteration binary search ialah pencarian biner kontinu yang mengeksekusi tepat K iterasi pembelahan interval hingga biaya waktunya O(K · T_can) dan dijamin berhenti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Setelah K iterasi pada interval awal [L, R], lebar interval akhir ialah (R - L) / 2^K. Untuk R - L = 10^12 dan K = 100, galat ≤ 10^12 / 1,26·10^30 &lt; 10^-18.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mencari jari-jari minimum R agar N lingkaran berpusat di titik (x_i, 0) mencakup segmen [0, L] dengan L = 10^9. Dengan 80 iterasi, interval [0, 10^9] menyusut menjadi lebar 10^9 / 2^80 ≈ 8,2 × 10^-16 dalam 80 · O(N) tanpa risiko infinite loop. Latihan: Jika rentang awal [0, 10^6] dan kita hanya memerlukan galat &lt; 10^-7, berapa minimal iterasi K yang diperlukan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pencarian kontinu 1D; optimasi multivariabel dengan gradien bukan topik CP dasar.</p>
<h4>Keterkaitan</h4>
<p>Terapkan manajemen presisi floating-point dari 2.D pada kerangka 8.A. Sumber: Halim dkk., CP4 Book 1 (2020) §3.3.2; Laaksonen, Guide to CP (2017) §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai while (hi - lo &gt; 1e-12) dengan tipe double ketika rentang awal 10^9, memicu program hang (TLE) akibat pembulatan mantissa.</p>
</details>
<details>
<summary><h3>C. Ternary Search pada Fungsi Unimodal (Diskret & Kontinu)</h3></summary>
<p><strong>Catatan:</strong> Ketika fungsi objektif berbentuk cekung atau cembung sempurna (unimodal), kita tak bisa memakai binary search biasa kecuali dengan turunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Ternary Search kontinu maupun diskret mencari titik ekstremum (minimum/maksimum) fungsi unimodal.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi fungsi unimodal pada [L, R]: turun ketat hingga titik puncak/lembah x*, lalu naik ketat (atau sebaliknya)</li><li>Kontinu (100 iterasi): m1 = lo + (hi - lo) / 3, m2 = hi - (hi - lo) / 3; jika f(m1) &lt; f(m2) (cari min), hi = m2; else lo = m1</li><li>Diskret (integer): lakukan ternary search hingga (hi - lo) ≤ 3, lalu periksa semua titik [lo..hi] dengan loop for menghindari bug pembulatan</li><li>Peringatan: fungsi yang punya daerah datar (plateau) panjang TIDAK unimodal ketat dan dapat menggagalkan ternary search!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Ternary search ialah metode pembagian interval menjadi tiga bagian memakai dua titik uji m1 &lt; m2 untuk memangkas sepertiga domain per iterasi pada fungsi unimodal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktor penyusutan per iterasi ialah 2/3, hingga setelah 100 iterasi lebar interval menyusut menjadi (R - L) · (2/3)^100 ≈ (R - L) · 2,46 × 10^-18.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi N titik pada garis lurus {1, 2, 4, 9} dan ingin meminimalkan Σ |x_i - p|^2 sebagai latihan fungsi cembung pada [1, 9]. Iterasi 1: m1 = 3,67 (f ≈ 38,44), m2 = 6,33 (f ≈ 59,78). Karena f(m1) &lt; f(m2), bagian [6,33, 9] dibuang (hi = 6,33), menyusut menuju titik optimal x* = 4,0 (f = 38). Latihan: Mengapa pada Ternary Search diskret disarankan berhenti saat hi - lo ≤ 3 lalu mengecek sisanya linear?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: Ternary Search 1D unimodal; teknik Golden Section Search hanya sebagai catatan efisiensi pemanggilan fungsi f().</p>
<h4>Keterkaitan</h4>
<p>Menjadi perluasan alami dari Binary Search kontinu 8.B dan sering muncul pada soal geometri jarak minimum. Sumber: Laaksonen, CP Handbook (2018) §3.3; Halim dkk., CP4 Book 1 (2020) §3.3.3.</p>
<h4>Kesalahan umum</h4>
<p>Terapkan Ternary Search pada fungsi berdataran datar (f(x) nilai sama di rentang lebar) hingga f(m1) == f(m2) salah membuang sisi tempat optimum berada.</p>
</details>
<details>
<summary><h3>D. Parallel Binary Search (Offline Binary Search untuk Q Query Serentak)</h3></summary>
<p><strong>Catatan:</strong> Jika ada Q = 10^5 query dan tiap memerlukan Binary Search pada struktur data yang di-rebuild dari awal, lakukan ketiganya paralel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggabungkan Q buah binary search independen menjadi log2(M) sapuan global terhadap semua peristiwa pembaruan.</p>
<h4>Poin bahasan</h4>
<ul><li>Motivasi: jika tiap query memerlukan binary search terpisah pada DSU/Fenwick yang dibangun bertahap dari waktu 1..M, biayanya Q · M log M (TLE)</li><li>Gagasan Parallel Binary Search: simpan [lo_q, hi_q] untuk tiap query q; pada setiap level rekursi/iterasi (total ⌈log2 M⌉ level), kelompokkan query berbasis mid_q</li><li>Sapuan tunggal per level: reset struktur data, jalankan event t = 1..M berurutan, dan cek semua query bermid_q == t</li><li>Total kompleksitas: O((M · T_upd + Q · T_qry) log M)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Parallel Binary Search ialah teknik memproses banyak kueri pencarian biner serentak per tingkat kedalaman pohon pencarian biner agar struktur data berkeadaan (stateful) cukup dibangun sekali per tingkat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kedalaman iterasi paralel maksimal ⌈log2(M)⌉ ≈ 18 untuk M = 2·10^5 event; tiap level hanya melewati semua event 1..M tepat 1 kali.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi M = 10^5 penambahan sisi ke graf dan Q = 10^5 pertanyaan 'pada langkah ke berapa simpul u_q dan v_q pertama kali terhubung?'. Alih-alih menjalankan 10^5 kali DSU dari awal (10^10 ops), Parallel Binary Search menjalankan sapuan 18 level: di setiap level, DSU dibangun 1 kali sambil menjawab semua query yang jatuh di mid_q = t. Total operasi ~18 × 10^5 α(N) (&lt; 0,2 detik). Latihan: Kapan sebuah soal lebih cocok diselesaikan dengan DSU Rollback dibanding Parallel Binary Search?</p>
<h4>Batas Cakupan</h4>
<p>Khusus kueri offline yang monotonik terhadap waktu event; kueri online wajib memakai Persistent Data Structure.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Binary Search 8.A dengan struktur data DSU (Bab 15.A) dan Fenwick Tree (Bab 11). Sumber: Halim dkk., CP4 Book 2 (2020) §8.7; Laaksonen, CP Handbook (2018) §9.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mereset struktur data (DSU/BIT) ke keadaan awal pada setiap level iterasi paralel.</p>
</details>
<details>
<summary><h3>E. Two Pointers & Sliding Window Kontes (Subarray & 3SUM/KSUM)</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan sifat monotonik rentang [L, R] untuk menurunkan biaya O(N^2) menjadi O(N) tanpa tambahan struktur data.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi dan terapkan pola Two Pointers di soal kontes (jumlah subarray, maksimal K elemen berbeda, penggabungan terurut).</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat mutlak Two Pointers segmen [l, r]: jika [l, r] valid, maka [l+1, r] juga valid (atau sebaliknya); HATI-HATI jika ada bilangan negatif!</li><li>Pola loop bersih: for (int l = 0, r = 0; r &lt; n; r++) { tambah(a[r]); while (!valid()) { hapus(a[l]); l++; } update_ans(r - l + 1); }</li><li>Sliding Window Minimum/Maximum di O(N) memakai monotonic deque: buang elemen belakang yang kalah sebelum push, buang depan yang &lt; l</li><li>Kombinasi dengan pengurutan mencari pasangan/tripel dengan jumlah atau selisih tertentu di O(N^2)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Two Pointers pada rentang ialah teknik memelihara jendela kontigu [l, r] di mana kedua ujung hanya bergerak maju (monoton) selama array hingga total perpindahan tak melampaui 2N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total iterasi pointer l dan r selama eksekusi ≤ 2N, hingga waktu = O(N · T_update), dengan T_update umumnya O(1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Mencari panjang subarray terpanjang dengan maksimal K = 2 angka berbeda pada [1, 2, 1, 3, 2, 2]. r=0..2: [1,2,1] (2 unik, panjang 3). r=3: tambah 3 → 3 unik, geser l ke 1 (buang 1 → masih {2,1,3}), geser l ke 2 (buang 2 → tersisa {1,3}, 2 unik). r=4: tambah 2 → geser l ke 3 (tersisa {3,2}). r=5: [3,2,2] (2 unik, panjang 3). Hasil maksimal = 3. Latihan: Berikan contoh array yang mengandung bilangan negatif di mana Two Pointers untuk 'subarray jumlah ≤ K' gagal.</p>
<h4>Batas Cakupan</h4>
<p>Fokus: pola kompetisi C++; pola dasar wawancara sudah dicakup pada Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Terapkan analisis teramortisasi dari 5.C langsung. Sumber: Laaksonen, CP Handbook (2018) §8.1–8.3; Halim dkk., CP4 Book 1 (2020) §2.2.6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Two Pointers mencari subarray jumlah ≤ K ketika elemen array boleh nilai negatif (karena menambah elemen negatif bisa menurunkan jumlah kembali).</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Greedy Kompetitif & Exchange Argument</h2></summary>
<p><strong>Catatan:</strong> Di kontes Codeforces, soal Greedy yang terlihat mudah sering menjebak jika dipilih hanya berbasis firasat tanpa uji Exchange Argument.</p>
<details>
<summary><h3>A. Pembuktian Cepat: Exchange Argument & Stay-Ahead dalam 2 Menit</h3></summary>
<p><strong>Catatan:</strong> Exchange Argument memberi kepastian apakah kriteria pengurutan greedy yang dipilih optimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan kebenaran aturan pengurutan Greedy di atas kertas dengan bandingkan dua elemen bersebelahan i dan j yang ditukar.</p>
<h4>Poin bahasan</h4>
<ul><li>Metode Exchange Argument: andaikan solusi optimal O tak mengikuti urutan greedy, pasti ada dua item bersebelahan (A, B) yang posisinya terbalik</li><li>Tunjukkan bahwa menukar (B, A) menjadi (A, B) tak memperburuk fungsi objektif (biaya baru ≤ biaya lama)</li><li>Contoh klasik: pekerjaan dengan durasi t_i dan penalti d_i per detik keterlambatan → urutkan berbasis t_i / d_i menaik (t_A · d_B &lt; t_B · d_A)</li><li>Metode Stay-Ahead: tunjukkan pada setiap langkah k, hasil greedy selalu ≥ hasil solusi optimal lain</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Exchange Argument ialah teknik pembuktian keoptimalan algoritma greedy dengan memperlihatkan bahwa setiap solusi optimal dapat ditransformasikan bertahap menjadi solusi greedy tanpa menurunkan kualitasnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk dua item berdekatan A dan B dengan skor selisih saat ditukar Δ = Cost(A, B) - Cost(B, A): aturan pengurutan greedy yang sah ialah menempatkan A sebelum B jika Δ ≤ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi 2 tugas: Tugas 1 (durasi t1 = 2, bobot d1 = 10) dan Tugas 2 (t2 = 5, d2 = 15). Jika urutan (1, 2): biaya = 2×10 + (2+5)×15 = 20 + 105 = 125. Jika urutan (2, 1): biaya = 5×15 + (5+2)×10 = 75 + 70 = 145. Selisih biaya bergantung pada t1·d2 vs t2·d1: 2×15 = 30 &lt; 5×10 = 50, hingga urutan (1, 2) pasti lebih hemat. Latihan: Turunkan kriteria pengurutan greedy untuk menggabungkan string A dan B agar hasil konkatenasi AB leksikografis sekecil mungkin.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: pembuktian ringkas untuk keperluan validasi ide kontes; teori matroid formal dibahas di Buku 07.</p>
<h4>Keterkaitan</h4>
<p>Memakai custom comparator 6.D untuk menerapkan aturan urutan hasil Exchange Argument. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §4.2; Laaksonen, CP Handbook (2018) §6.2–6.3.</p>
<h4>Kesalahan umum</h4>
<p>Mengurutkan berbasis satu atribut saja (misal t_i saja atau d_i saja) padahal pertukaran dua item bergantung pada kombinasi silang t_A·d_B vs t_B·d_A.</p>
</details>
<details>
<summary><h3>B. Penjadwalan Interval, Tugas, & Deadline (Moore's Algorithm)</h3></summary>
<p><strong>Catatan:</strong> Memaksimalkan jumlah interval tanpa tumpang tindih atau memaksimalkan jumlah tugas selesai sebelum deadline.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecahkan variasi masalah penjadwalan interval, titik penutup minimum, dan penjadwalan deadline dengan bukti greedy tepat.</p>
<h4>Poin bahasan</h4>
<ul><li>Interval Scheduling (maks jumlah interval): urutkan berbasis waktu selesai r_i menaik, pilih yang l_i ≥ waktu_selesai_terakhir</li><li>Minimum Points to Cover Intervals: urutkan berbasis r_i menaik, pasang titik di r_i setiap kali interval saat ini belum tercakup</li><li>Interval Partitioning (jumlah ruang/mesin minimum): sama dengan kedalaman maksimum titik potong → sweep line +1 di l_i, -1 di r_i</li><li>Moore's Algorithm (maks jumlah tugas selesai tepat waktu): urutkan deadline d_i menaik; masukkan durasi t_i ke max-heap; jika total_waktu &gt; d_i, buang tugas dengan durasi terbesar di heap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Moore's Algorithm (Earliest Deadline First dengan Regret) ialah algoritma O(N log N) yang memaksimalkan jumlah tugas selesai sebelum tenggat tiap dengan membuang tugas terlama saat batas waktu terlampaui.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Interval Scheduling, setiap kali interval [l_i, r_i] dipilih, waktu tersedia diperbarui cur_end = r_i. Biaya O(N log N) didominasi std::sort.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tugas (durasi, deadline): T1(4, 5), T2(3, 6), T3(2, 6). Urutkan deadline: T1, T2, T3. Ambil T1 (total=4 ≤ 5, heap={4}). Ambil T2 (total=7 &gt; 6 → buang max heap=4! total=3, heap={3}). Ambil T3 (total=3+2=5 ≤ 6, heap={3,2}). Hasil maksimal: 2 tugas (T2 dan T3). Latihan: Mengapa pada Interval Scheduling mengurutkan berbasis durasi terpendek (r_i - l_i) bisa memberi jawaban salah?</p>
<h4>Batas Cakupan</h4>
<p>Khusus tugas berbobot seragam (unit weight); penjadwalan interval berbobot (Weighted Interval Scheduling) wajib memakai DP (Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Memakai priority_queue dari 6.D dan teknik penyesalan (regret) yang diperluas pada 9.C. Sumber: Kleinberg & Tardos, Algorithm Design (2006) §4.1–4.2; Halim dkk., CP4 Book 1 (2020) §3.4.1.</p>
<h4>Kesalahan umum</h4>
<p>Memakai greedy Interval Scheduling pada soal berbobot nilai berbeda per interval (seharusnya DP + Binary Search).</p>
</details>
<details>
<summary><h3>C. Greedy dengan Priority Queue (Huffman Merging & Regret Greedy)</h3></summary>
<p><strong>Catatan:</strong> Ketika keputusan terbaik bisa berubah setelah melihat elemen masa depan, priority queue membuat kita membatalkan pilihan tadi (regret).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Min-Heap untuk penggabungan berbiaya minimum (Huffman) serta Max-Heap/Min-Heap untuk pola Regret Greedy.</p>
<h4>Poin bahasan</h4>
<ul><li>Pola Huffman / Penggabungan Pita: gabungkan dua nilai terkecil berulang kali memakai Min-Heap di O(N log N)</li><li>Pola Regret Greedy (Slope Trick / Undo Choice): ambil pilihan yang menguntungkan sementara, simpan di heap, dan tukar bila ada kandidat baru yang lebih baik</li><li>Contoh klasik Regret Greedy (Stock / Buy-Sell tanpa batas transaksi dengan biaya): simpan harga beli di Min-Heap; jika harga hari ini p &gt; top(), untung p - top(), lalu masukkan p dua kali ke heap</li><li>Analisis kompleksitas: setiap elemen masuk dan keluar heap maksimal konstan kali → O(N log N)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Regret Greedy (Lazy Undo) ialah strategi greedy dinamis yang mengizinkan algoritma mengganti keputusan tadi di tengah sapuan dengan manfaatkan struktur heap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk penggabungan K elemen per langkah (k-ary Huffman): jika (N - 1) % (K - 1) != 0, tambahkan elemen nilai 0 sebagai padding sebelum mulai mengambil K elemen terkecil per langkah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menggabungkan file ukuran {4, 3, 2, 6} dengan biaya = jumlah ukuran dua file yang digabung. Min-Heap awal {2, 3, 4, 6}. Langkah 1: gabung 2+3=5 (biaya 5), heap={4, 5, 6}. Langkah 2: gabung 4+5=9 (biaya 9), heap={6, 9}. Langkah 3: gabung 6+9=15 (biaya 15). Total biaya minimum = 5 + 9 + 15 = 29. Latihan: Mengapa pada penggabungan 3 file sekaligus (K=3) untuk 4 file {1, 2, 3, 4}, kita harus menambahkan satu file dummy nilai 0?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: greedy berbasis heap untuk kontes; pengkodean biner Huffman lengkap dibahas pada kompresi data.</p>
<h4>Keterkaitan</h4>
<p>Menyambung mekanisme Min-Heap dari 6.D dan Regret pada Moore's Algorithm 9.B. Sumber: Laaksonen, CP Handbook (2018) §6.4; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §15.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada K-ary merging, lupa menambahkan dummy nol hingga di langkah terakhir tersisa kurang dari K elemen dan elemen terbesar digabung lebih awal tak optimal.</p>
</details>
<details>
<summary><h3>D. Greedy pada Operasi Array, Median, & Pengurutan Nilai</h3></summary>
<p><strong>Catatan:</strong> Banyak soal Codeforces Div. 2 B/C menguji properti sederhana seperti median meminimalkan jumlah jarak mutlak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memanfaatkan properti statistik (median, mean, paritas) dan pengurutan memecahkan soal transformasi array greedy.</p>
<h4>Poin bahasan</h4>
<ul><li>Teorema Median: nilai x yang meminimalkan Σ |a_i - x| ialah median dari array a (bukan rata-rata!)</li><li>Teorema Mean: nilai x yang meminimalkan Σ (a_i - x)^2 ialah rata-rata (mean) dari array a</li><li>Pairing Greedy (Rearrangement Inequality): untuk memaksimalkan Σ a_i · b_i, pasangkan elemen terbesar dengan terbesar; untuk meminimalkan, pasangkan terbesar dengan terkecil</li><li>Penyeimbangan elemen dengan pergeseran indeks: mengubah Σ |a_i - (x + i)| menjadi Σ |(a_i - i) - x| hingga kembali ke masalah median!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Rearrangement Inequality menyatakan bahwa untuk dua barisan terurut menaik a_1 ≤ ... ≤ a_n dan b_1 ≤ ... ≤ b_n, hasil kali dalam terbesar dicapai saat keduanya searah dan terkecil saat berlawanan arah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>min_x Σ |a_i - x| tercapai pada x = a_sorted[⌊N/2⌋], dengan nilai minimum = Σ_{i=0..N-1} |a_sorted[i] - a_sorted[⌊N/2⌋]|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi array posisi {1, 2, 10}. Jika memilih rata-rata x = (1+2+10)/3 ≈ 4, biaya jarak |1-4| + |2-4| + |10-4| = 3 + 2 + 6 = 11. Jika memilih median x = 2, biaya = |1-2| + |2-2| + |10-2| = 1 + 0 + 8 = 9 (lebih optimal!). Latihan: Diberi {1, 4, 8} dan {2, 5, 10}, berapa nilai minimum yang mungkin dari Σ a_i · b_i setelah mengacak urutan b?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: properti greedy aljabar untuk array; soal probabilitas/ekspektasi dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan observasi aljabar yang sering dipakai bersama Binary Search 8.A dan Prefix Sum 10.A. Sumber: Laaksonen, CP Handbook (2018) §6.1; Halim dkk., CP4 Book 1 (2020) §3.4.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rata-rata (mean) untuk meminimalkan jumlah jarak L1 (|a_i - x|), yang sensitif terhadap satu outlier besar.</p>
</details>
<details>
<summary><h3>E. Menemukan Counterexample Greedy dengan Stress Test Sebelum Submit</h3></summary>
<p><strong>Catatan:</strong> Di kontes, aturan greedy yang tampak meyakinkan bisa salah pada satu konfigurasi kecil N = 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun kebiasaan menguji dugaan greedy pada kasus uji kecil (N ≤ 6) dengan brute force sebelum menghabiskan waktu menulis kode panjang.</p>
<h4>Poin bahasan</h4>
<ul><li>Kapan wajib curiga pada ide greedy: jika ada dua kriteria bersaing (misal nilai vs ukuran) atau efek keputusan berantai ke langkah berikut</li><li>Uji cepat dengan tangan pada N = 3 atau N = 4 berangka berdekatan dan simetris</li><li>Jika masih ragu, jalankan stress test 4.D selama 5 detik (menguji 5.000 kasus acak kecil) sebelum mengirim ke Codeforces</li><li>Jika ditemukan counterexample: periksa apakah cukup mengubah kriteria sort (Exchange Argument) atau harus beralih ke DP/Flow</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Counterexample (contoh penangkal) ialah satu masukan valid terkecil di mana strategi greedy memberi nilai lebih buruk daripada solusi optimal sejati.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Contoh klasik kegagalan Greedy Coin Change pada koin {1, 3, 4} untuk target X = 6: Greedy mengambil 4 + 1 + 1 (3 koin), sementara optimal ialah 3 + 3 (2 koin).</p>
<h4>Contoh &amp; latihan</h4>
<p>Peserta menduga soal pemilihan pasangan maksimum dengan selisih ≤ D dapat diselesaikan dengan memilih pasangan paling rapat dulu. Stress test dengan N = 4 menemukan array [1, 3, 4, 6] dengan D = 2: memilih (3, 4) lebih dulu menyisakan 1 dan 6 (total 1 pasangan), sementara memilih (1, 3) dan (4, 6) memberi 2 pasangan! Ide langsung diperbaiki menjadi memasangkan dari ujung kiri terurut. Latihan: Buatlah satu counterexample untuk greedy 'pilih simpul berderajat terkecil dulu' pada masalah Minimum Vertex Cover di pohon.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: validasi empiris ide greedy dalam kontes; pembuktian formal ketidaklayakan greedy di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan semua teknik Greedy Bab 9 dengan skrip stress testing 4.D. Sumber: Halim dkk., CP4 Book 1 (2020) §3.4.3; Laaksonen, Guide to CP (2017) §6.1.</p>
<h4>Kesalahan umum</h4>
<p>Terlalu percaya diri pada firasat greedy lalu langsung submit tanpa menguji 1–2 kasus kecil di kertas, berujung WA berkali-kali.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Prefix Sum 1D/2D, Difference Array, & Coordinate Compression</h2></summary>
<p><strong>Catatan:</strong> Teknik prapemrosesan O(N) untuk menjawab kueri jumlah rentang statis, pembaruan rentang offline, dan pemampatan koordinat besar.</p>
<details>
<summary><h3>A. Prefix Sum 1D, Prefix XOR, & Subarray Jumlah K</h3></summary>
<p><strong>Catatan:</strong> Mengubah kueri penjumlahan/XOR rentang dari O(N) menjadi O(1) dengan array 1-indexed agar bebas cek batas l == 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Prefix Sum dan Prefix XOR 1-indexed serta hitung jumlah subarray nilai K atau habis dibagi M di O(N).</p>
<h4>Poin bahasan</h4>
<ul><li>Gunakan 1-indexed (pref[0] = 0): pref[i] = pref[i-1] + a[i], hingga sum(l, r) = pref[r] - pref[l-1] tanpa cabang if (l == 0)</li><li>Prefix XOR: px[i] = px[i-1] ^ a[i], maka xor(l, r) = px[r] ^ px[l-1] karena sifat x ^ x = 0</li><li>Menghitung subarray jumlah K pada array berunsur negatif: lacak frekuensi pref[i] di map/gp_hash_table dan tambahkan cnt[pref[i] - K]</li><li>Subarray habis dibagi M: gunakan sisa bagi positif ((pref[i] % M) + M) % M sebagai kunci frekuensi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Prefix Sum ialah array tambahan P di mana P[i] menyimpan hasil operasi asosiatif berinvers (seperti + atau XOR) dari elemen indeks 1 hingga i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>sum(l, r) = P[r] - P[l - 1]; jumlah pasangan (l, r) dengan sum(l, r) = K sama dengan jumlah l - 1 &lt; r yang memenuhi P[l - 1] = P[r] - K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi array 1-indexed a = [0, 3, -1, 4, -2], P = [0, 3, 2, 6, 4]. Untuk K = 3, kita cek: i=1 (P=3, memerlukan 0 → +1); i=2 (P=2, memerlukan -1 → 0); i=3 (P=6, memerlukan 3 → +1); i=4 (P=4, memerlukan 1 → 0). Total ada 2 subarray berjumlah 3, yaitu [3] (l=1, r=1) dan [-1, 4] (l=2, r=3). Latihan: Hitung jumlah subarray yang habis dibagi M = 3 pada array [1, 2, 3, 4].</p>
<h4>Batas Cakupan</h4>
<p>Khusus array statis tanpa update di tengah kueri; jika ada update poin dinamis, gunakan Fenwick/Segment Tree (Bab 11–12).</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat untuk Prefix Sum 2D (10.B) dan trik normalisasi modulo negatif (4.E). Sumber: Laaksonen, CP Handbook (2018) §9.1; Halim dkk., CP4 Book 1 (2020) §2.4.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai tipe int untuk array Prefix Sum padahal N = 10^5 dan a[i] = 10^9 hingga jumlah mencapai 10^14 (overflow!).</p>
</details>
<details>
<summary><h3>B. Prefix Sum 2D (Inclusion-Exclusion Matriks)</h3></summary>
<p><strong>Catatan:</strong> Menghitung jumlah submatriks persegi panjang apa pun di O(1) setelah prapemrosesan O(R · C).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun tabel Prefix Sum 2D 1-indexed dan menjawab Q kueri jumlah submatriks [r1..r2, c1..c2] memakai prinsip inklusi-eksklusi.</p>
<h4>Poin bahasan</h4>
<ul><li>Pembangunan 1-indexed: P[i][j] = A[i][j] + P[i-1][j] + P[i][j-1] - P[i-1][j-1]</li><li>Kueri persegi panjang (r1, c1) hingga (r2, c2): sum = P[r2][c2] - P[r1-1][c2] - P[r2][c1-1] + P[r1-1][c1-1]</li><li>Aplikasi kontes: mencari submatriks nilai maksimum di O(R^2 · C) dengan mengompresi baris dan menjalankan Kadane 1D pada kolom</li><li>Perhatian memori: untuk matriks 2000×2000 bertipe long long, ukuran 32 MB (aman); untuk 5000×5000, gunakan int jika jumlah ≤ 2·10^9</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Prefix Sum 2D ialah perluasan dua dimensi di mana P[i][j] menyimpan jumlah semua elemen pada submatriks dari sudut kiri-atas (1,1) hingga (i,j).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Query(r1, c1, r2, c2) = P[r2][c2] - P[r1 - 1][c2] - P[r2][c1 - 1] + P[r1 - 1][c1 - 1].</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi matriks 2×2: [[1, 2], [3, 4]]. Tabel P 1-indexed (baris/kolom 0 nilai 0): P[1][1]=1, P[1][2]=3, P[2][1]=4, P[2][2] = 4 + 4 + 3 - 1 = 10. Kueri (2,2) hingga (2,2) = P[2][2] - P[1][2] - P[2][1] + P[1][1] = 10 - 3 - 4 + 1 = 4. Latihan: Berapa waktu untuk membangun dan menjawab 10^5 kueri pada matriks 1000×1000?</p>
<h4>Batas Cakupan</h4>
<p>Khusus operasi yang punya invers (penjumlahan, XOR); untuk RMQ 2D statis (minimum/maksimum), diperlukan 2D Sparse Table atau 2D Segment Tree.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Prefix Sum 1D (10.A) dan bersinergi dengan Difference Array 2D (10.C). Sumber: Laaksonen, CP Handbook (2018) §9.1; Halim dkk., CP4 Book 1 (2020) §3.5.3.</p>
<h4>Kesalahan umum</h4>
<p>Salah tanda pada suku sudut kiri-atas (+ P[r1-1][c1-1]) saat kueri atau (- P[i-1][j-1]) saat pembangunan tabel.</p>
</details>
<details>
<summary><h3>C. Difference Array 1D/2D (Imos Method) untuk Range Add Offline</h3></summary>
<p><strong>Catatan:</strong> Jika ada 10^5 operasi penambahan nilai pada rentang [l, r] yang semuanya dilakukan sebelum pembacaan akhir, tak perlu Segment Tree.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memakai Difference Array 1D dan 2D (Imos Method) untuk mengeksekusi Q pembaruan rentang di O(Q + N) total.</p>
<h4>Poin bahasan</h4>
<ul><li>Difference Array 1D: untuk menambah +v pada [l, r], cukup lakukan diff[l] += v; diff[r + 1] -= v; (alokasikan ukuran N + 2)</li><li>Rekonstruksi akhir: lakukan satu kali prefix sum dari i = 1..N agar semua nilai array terpulihkan</li><li>Difference Array 2D (menambah +v pada submatriks [r1..r2, c1..c2]): d[r1][c1] += v; d[r1][c2+1] -= v; d[r2+1][c1] -= v; d[r2+1][c2+1] += v;</li><li>Variasi Arithmetic Progression: menambah +k, +2k, +3k pada [l, r] memakai dua lapis difference array</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Difference Array (Imos Method) ialah teknik merekam hanya perubahan turunan diskret di titik batas rentang, lalu mengintegralkannya kembali melalui prefix sum di akhir.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1D Update(l, r, v): D[l] += v, D[r+1] -= v. Nilai akhir A[i] = A_awal[i] + Σ_{k=1..i} D[k].</p>
<h4>Contoh &amp; latihan</h4>
<p>Array awal [0, 0, 0, 0, 0] (N=5). Operasi: +3 pada [1, 3], +2 pada [2, 5]. D[1]+=3, D[4]-=3; D[2]+=2, D[6]-=2. Array D[1..5] = [3, 2, 0, -3, 0]. Prefix sum memberi [3, 5, 5, 2, 2], tepat sesuai hasil akhir! Latihan: Tuliskan 4 baris operasi Difference Array 2D untuk menambahkan +5 pada persegi panjang (2,2) hingga (4,5).</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku jika semua update selesai sebelum kueri pembacaan (offline); jika update dan query berselang-seling, gunakan Fenwick Tree (11.C).</p>
<h4>Keterkaitan</h4>
<p>Kebalikan langsung dari Prefix Sum 10.A–10.B dan digabungkan dengan pemampatan koordinat pada 10.D. Sumber: Laaksonen, Guide to CP (2017) §9.1; Halim dkk., CP4 Book 1 (2020) §2.4.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengalokasikan ukuran array N + 2 hingga diff[r + 1] ketika r = N menulis keluar batas array (UB/RE).</p>
</details>
<details>
<summary><h3>D. Coordinate Compression (Pemampatan Koordinat hingga 10^9)</h3></summary>
<p><strong>Catatan:</strong> Banyak soal memberi koordinat hingga 10^9 tetapi hanya ada N ≤ 2·10^5 nilai berbeda; pemampatan mengizinkan kita memakai array biasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah nilai integer besar (hingga 10^9 atau 10^18) menjadi indeks padat {0, 1, ..., K-1} sambil menjaga urutan relatifnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Tiga langkah standar C++: masukkan semua nilai ke vector&lt;ll&gt; vals; sort(all(vals)); vals.erase(unique(all(vals)), vals.end());</li><li>Fungsi pemetaan O(log N): int get_id(ll x) { return lower_bound(all(vals), x) - vals.begin(); } (atau + 1 jika memerlukan 1-indexed)</li><li>Rekonstruksi nilai asli atau panjang selisih segmen: nilai asli indeks id ialah vals[id], dan jarak antar dua titik terkompresi ialah vals[id+1] - vals[id]</li><li>Kapan harus ikut memasukkan x + 1 atau x - 1 ke vals: ketika melakukan Difference Array / Sweep Line pada interval tertutup [L, R]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Coordinate Compression ialah pemetaan bijektif mempertahankan-urutan (order-preserving) dari himpunan nilai berjarak lebar ukuran K ke integer kontinu {0, 1, ..., K - 1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya prapemrosesan: O(M log M) dengan M total koordinat yang dikumpulkan; ukuran struktur data turun dari 10^9 menjadi ≤ M.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi koordinat {1000000000, -50, 42, -50, 100}. Setelah sort + unique: vals = {-50, 42, 100, 1000000000}. Pemetaan memberi indeks: 1000000000 → 3, -50 → 0, 42 → 1, 100 → 2. Sekarang array/Fenwick cukup ukuran 4 alih-alih 10^9! Latihan: Jika ada interval [1, 5] dan [6, 10] pada Difference Array terkompresi, mengapa kita perlu mengompresi L dan R+1 (bukan hanya L dan R)?</p>
<h4>Batas Cakupan</h4>
<p>Hanya menjaga urutan (&lt;, ==) dan selisih lewat tabel vals; tak berlaku jika soal menuntut operasi aritmetika langsung pada nilai setelah kompresi.</p>
<h4>Keterkaitan</h4>
<p>Menjadikan Fenwick Tree (Bab 11) dan Segment Tree (Bab 12) mampu menangani koordinat hingga 10^18. Sumber: Laaksonen, CP Handbook (2018) §9.4; Halim dkk., CP4 Book 1 (2020) §2.4.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memanggil vals.erase(unique(all(vals)), vals.end()) setelah sort, atau lupa memasukkan nilai query tak muncul di array awal ke vektor vals.</p>
</details>
<details>
<summary><h3>E. Sweep Line Dasar: Event Sorting & Penggabungan Interval</h3></summary>
<p><strong>Catatan:</strong> Mengubah masalah 2D atau himpunan segmen menjadi deretan kejadian (event) yang disapu dari kiri ke kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecahkan masalah gabungan panjang interval, jumlah tumpang tindih maksimum, dan perpotongan segmen horizontal-vertikal memakai Sweep Line.</p>
<h4>Poin bahasan</h4>
<ul><li>Representasi event: pasangan (koordinat_x, tipe_event, data) yang diurutkan menaik pada x</li><li>Aturan tie-breaking krusial saat x sama: tentukan apakah event 'masuk' (+1) diproses sebelum atau sesudah event 'keluar' (-1) sesuai interval terbuka/tertutup</li><li>Menghitung panjang gabungan (union) N interval di O(N log N): lacak active_count; tambahkan (x - prev_x) setiap kali active_count &gt; 0</li><li>Gabungan Sweep Line + Fenwick Tree hitung perpotongan segmen horizontal & vertikal di O((N + K) log N)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sweep Line ialah paradigma algoritma geometris yang membayangkan sebuah garis vertikal bergerak melintasi bidang dari kiri ke kanan, hanya memperbarui struktur status pada titik-titik event diskret.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk interval tertutup [L_i, R_i] saat mencari jumlah tumpang tindih maksimum: gunakan event (L_i, +1) dan (R_i + 1, -1) atau urutkan tipe +1 sebelum -1 pada x yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi 3 interval: [1, 4], [2, 6], [8, 10]. Event (x, delta): (1,+1), (2,+1), (4,-1), (6,-1), (8,+1), (10,-1). Saat menyapu: x=1..2 (active=1, +1), x=2..4 (active=2, +2), x=4..6 (active=1, +2), x=6..8 (active=0, +0), x=8..10 (active=1, +2). Total panjang gabungan = 1 + 2 + 2 + 2 = 7, dan tumpang tindih maksimum = 2. Latihan: Bagaimana urutan tie-breaking event pada x yang sama jika intervalnya setengah-terbuka [L, R) dan kita ingin hitung tumpang tindih maksimum?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: Sweep Line 1D dan ortogonal 2D; algoritma garis miring (Bentley-Ottmann / Convex Hull) dicatat sebagai topik lanjutan CP4 §7.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani pengurutan event di Bab 9/10 menuju kombinasi Sweep Line + Fenwick Tree pada Bab 11. Sumber: Laaksonen, CP Handbook (2018) §30.1; Halim dkk., CP4 Book 2 (2020) §7.3.</p>
<h4>Kesalahan umum</h4>
<p>Salah urutan tie-breaking pada x yang sama (misal memproses -1 sebelum +1 padahal soal menganggap ujung yang bersentuhan bertumpang tindih).</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Range Queries I: Sparse Table & Fenwick Tree (BIT)</h2></summary>
<p><strong>Catatan:</strong> Dua struktur data paling ringkas (&lt; 20 baris kode) di kompetisi pemrograman untuk menjawab kueri rentang dengan cepat.</p>
<details>
<summary><h3>A. Sparse Table untuk Static RMQ O(1) & GCD Rentang</h3></summary>
<p><strong>Catatan:</strong> Untuk operasi idempoten (min, max, gcd, bitwise AND/OR) pada array statis, Sparse Table menjawab kueri di O(1) sejati.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Sparse Table 2D st[K][N] untuk prapemrosesan O(N log N) dan kueri RMQ/GCD rentang di O(1).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi tabel: st[k][i] menyimpan hasil operasi pada rentang [i, i + 2^k - 1] selama 2^k</li><li>Prapemrosesan: st[0][i] = a[i]; st[k][i] = op(st[k-1][i], st[k-1][i + (1 &lt;&lt; (k-1))]) untuk k = 1..LOG</li><li>Kueri O(1) idempoten: k = lg[r - l + 1]; kembalikan op(st[k][l], st[k][r - (1 &lt;&lt; k) + 1]) — dua segmen boleh bertumpang tindih!</li><li>Precompute array lg[i] = lg[i/2] + 1 agar kueri bebas fungsi log2() floating-point</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Operasi idempoten ialah operasi biner f yang memenuhi f(x, x) = x (seperti min, max, gcd, &, |), hingga menggabungkan dua segmen yang tumpang tindih tak mengubah hasil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Membangun: O(N log N) waktu & memori; Query idempoten: O(1); Query non-idempoten (misal sum): O(log N) dengan memecah menjadi blok pangkat 2 terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Array a = [4, 2, 7, 1, 5, 3] (indeks 0..5). st[0] = [4,2,7,1,5,3]; st[1] (panjang 2) = [2,2,1,1,3]; st[2] (panjang 4) = [1,1,1]. Query min(1, 5) (panjang 5, k = floor(log2 5) = 2): min(st[2][1], st[2][5 - 4 + 1]) = min(st[2][1], st[2][2]) = min(1, 1) = 1. Latihan: Mengapa Sparse Table O(1) TIDAK bisa dipakai hitung penjumlahan (sum) rentang [l, r] dengan dua segmen bertumpang tindih?</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk array statis (tak mendukung pembaruan nilai elemen); untuk array dinamis, gunakan Segment Tree (Bab 12).</p>
<h4>Keterkaitan</h4>
<p>Menjadi tulang punggung algoritma LCA berbasis Euler Tour + RMQ O(1) dan melengkapi Bitwise log2 di 2.E. Sumber: Laaksonen, CP Handbook (2018) §9.1; Halim dkk., CP4 Book 1 (2020) §2.4.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Sparse Table O(1) pada operasi penjumlahan atau XOR (keduanya tak idempoten), atau salah dimensi indeks [N][LOG] vs [LOG][N] yang memperburuk cache.</p>
</details>
<details>
<summary><h3>B. Fenwick Tree (Binary Indexed Tree) Dasar: Point Update & Prefix Sum</h3></summary>
<p><strong>Catatan:</strong> Hanya memerlukan 8 baris kode, memori N + 1, dan konstanta tercepat di kelas O(log N) untuk prefix sum/XOR dinamis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Fenwick Tree (BIT) 1-indexed untuk point update dan prefix sum/range sum di O(log N).</p>
<h4>Poin bahasan</h4>
<ul><li>Wajib 1-indexed (i = 1..N): karena operasi bit paling kanan x & -x akan macet (infinite loop) jika i == 0!</li><li>Makna bit[i]: menyimpan jumlah dari rentang (i - (i & -i) + 1) hingga i</li><li>Point add(i, delta): for (; i ≤ n; i += i & -i) bit[i] += delta;</li><li>Prefix sum(i): ll res = 0; for (; i &gt; 0; i -= i & -i) res += bit[i]; return res; dan range sum(l, r) = sum(r) - sum(l - 1)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Fenwick Tree (Binary Indexed Tree) ialah struktur array implisit 1-indexed yang manfaatkan representasi biner indeks (LSB = i & -i) untuk melakukan pembaruan titik dan kueri prefiks di O(log N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>add(i, Δ): lompat ke induk i + (i & -i) ≤ N; query(i): lompat ke blok kiri i - (i & -i) &gt; 0. Pembangunan awal O(N) bisa dilakukan dengan meneruskan bit[i] ke j = i + (i & -i).</p>
<h4>Contoh &amp; latihan</h4>
<p>N = 8, semua bit awal 0. Panggil add(3, 5): memperbarui bit[3] (+5), bit[4] (+5), bit[8] (+5). Panggil add(6, 2): memperbarui bit[6] (+2), bit[8] (+2). Kueri sum(6) menjumlahkan bit[6] (2) + bit[4] (5) = 7. Kueri range(4, 6) = sum(6) - sum(3) = 7 - 5 = 2. Latihan: Indeks bit[] mana saja yang diperbarui oleh add(5, 10) jika N = 16?</p>
<h4>Batas Cakupan</h4>
<p>Hanya mendukung operasi dengan invers (penjumlahan, XOR, perkalian modulo prima); tak mendukung point-update + range-min langsung.</p>
<h4>Keterkaitan</h4>
<p>Terapkan trik x & -x dari 2.E dan diperluas ke Range Update pada 11.C. Sumber: Laaksonen, CP Handbook (2018) §9.2; Halim dkk., CP4 Book 1 (2020) §2.4.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai indeks 0 pada loop update BIT hingga i += (0 & -0) = 0 memicu infinite loop (TLE).</p>
</details>
<details>
<summary><h3>C. Range Update & Point Query / Range Update & Range Query pada BIT</h3></summary>
<p><strong>Catatan:</strong> Dengan memadukan Difference Array dan dua buah Fenwick Tree, pembaruan rentang +V sekaligus kueri jumlah rentang berjalan di O(log N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Range Add + Point Query (1 BIT) serta Range Add + Range Sum Query (2 BIT) tanpa menulis Segment Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>Range Add + Point Query: simpan Difference Array D pada 1 BIT; add_range(l, r, v) memanggil add(l, v) dan add(r + 1, -v); point_query(i) = prefix_sum(i)</li><li>Range Add + Range Sum Query: turunkan rumus Σ_{k=1..x} Σ_{j=1..k} D[j] = (x + 1) · Σ_{j=1..x} D[j] - Σ_{j=1..x} (j · D[j])</li><li>Kode 2 BIT (B1 untuk D[j], B2 untuk j · D[j]): tiap range_add(l, r, v) melakukan 4 panggilan point update BIT</li><li>Keunggulan dibanding Lazy SegTree: kode jauh lebih singkat (~18 baris) dan konstanta waktu 3× lebih cepat</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Kombinasi BIT + Difference Array memetakan penambahan nilai konstan pada rentang [l, r] menjadi pembaruan dua titik batas hingga kueri titik atau prefiks tetap O(log N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prefix_Sum(x) = (x + 1) · query(B1, x) - query(B2, x), dengan B1 mencatat +v di l dan -v di r+1, sementara B2 mencatat +v·l di l dan -v·(r+1) di r+1.</p>
<h4>Contoh &amp; latihan</h4>
<p>N = 5, awal semua 0. Lakukan range_add(2, 4, +3): B1.add(2, 3), B1.add(5, -3); B2.add(2, 6), B2.add(5, -15). Cek Prefix_Sum(4) = (4+1)·B1.sum(4) - B2.sum(4) = 5×3 - 6 = 9 (benar, elemen indeks 2,3,4 nilai 3+3+3=9). Cek Prefix_Sum(5) = 6×0 - (-9) = 9. Latihan: Dengan 1 BIT (Range Add + Point Query), apa hasil point_query(3) setelah range_add(1, 4, 5) dan range_add(3, 5, -2)?</p>
<h4>Batas Cakupan</h4>
<p>Khusus Range Add + Range Sum; untuk operasi Range Assign (= V) atau Range Min/Max, tetap diperlukan Lazy Segment Tree (12.C).</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Difference Array 10.C dengan Fenwick Tree 11.B. Sumber: Laaksonen, CP Handbook (2018) §9.2; Halim dkk., CP4 Book 1 (2020) §2.4.3.</p>
<h4>Kesalahan umum</h4>
<p>Pada 2-BIT Range Sum, salah memasukkan pengali (l - 1) vs l di B2 hingga rumus (x + 1)·B1 - B2 menghasilkan nilai yang meleset sebesar B1.</p>
</details>
<details>
<summary><h3>D. Binary Lifting pada Fenwick Tree (Mencari K-th Element di O(log N))</h3></summary>
<p><strong>Catatan:</strong> Mencari elemen ke-k terkecil pada BIT tanpa memakai Binary Search luar menghemat faktor log N dari O(log^2 N) menjadi O(log N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan fungsi lower_bound pada Fenwick Tree memakai Binary Lifting dari bit tertinggi ke terendah di O(log N).</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah: mencari indeks p terkecil hingga prefix_sum(p) ≥ k (dengan syarat semua frekuensi a[i] ≥ 0)</li><li>Pendekatan naif Binary Search + BIT memakan O(log^2 N); Binary Lifting manfaatkan struktur pangkat-2 internal BIT</li><li>Algoritma: mulai pos = 0, sum = 0; untuk b = LOG..0: jika pos + (1 &lt;&lt; b) ≤ N dan sum + bit[pos + (1 &lt;&lt; b)] &lt; k, geser pos += (1 &lt;&lt; b) dan sum += bit[pos]</li><li>Jawaban akhir ialah pos + 1 (indeks pertama yang mencapai ≥ k)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Binary Lifting pada Fenwick Tree ialah pencarian biner implisit yang menuruni blok-blok pangkat dua yang sudah terhitung dalam array bit[] langsung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya O(log N) pasti (hanya 1 loop LOG langkah, sekitar 18 iterasi untuk N = 2·10^5), mengalahkan Ordered Set PBDS 5–10× lebih cepat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal frekuensi pada indeks 1..8 ialah [0, 2, 0, 1, 3, 0, 1, 0], maka nilai bit[1..8] = [0, 2, 0, 3, 3, 3, 1, 7]. Cari indeks ke-4 (k = 4): b=2 (step=4): sum+bit[4] = 0+3 = 3 &lt; 4 → pos=4, sum=3. b=1 (step=2): 4+2=6, 3+bit[6] = 3+3 = 6 ≥ 4 (jangan ambil!). b=0 (step=1): 4+1=5, 3+bit[5] = 3+3 = 6 ≥ 4 (jangan ambil!). Jawaban = pos + 1 = 5 (prefix_sum(5) = 6 ≥ 4). Latihan: Mengapa teknik ini mensyaratkan semua elemen frekuensi nilai ≥ 0?</p>
<h4>Batas Cakupan</h4>
<p>Hanya sah bila semua nilai di BIT tak-negatif agar prefix sum bersifat monoton tak-menurun.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alternatif super cepat dari PBDS find_by_order (6.E) dan setara dengan Segment Tree Walk (12.E). Sumber: Halim dkk., CP4 Book 1 (2020) §2.4.3; Laaksonen, CP Handbook (2018) §9.2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai syarat sum + bit[...] ≤ k (bukan &lt; k) saat mencari indeks terkecil yang mencapai ≥ k, memicu nilai melampaui elemen yang dicari.</p>
</details>
<details>
<summary><h3>E. Fenwick Tree 2D & Offline Inversions / Distinct Elements</h3></summary>
<p><strong>Catatan:</strong> Banyak soal kueri rentang statis (seperti jumlah elemen unik di [l, r]) menjadi mudah ketika disapu offline dengan 1 BIT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecahkan kueri jumlah inversi, Fenwick 2D untuk grid kecil, dan jumlah elemen berbeda di rentang [l, r] offline di O((N+Q) log N).</p>
<h4>Poin bahasan</h4>
<ul><li>Menghitung inversi array: kompresi koordinat, sapu dari kanan ke kiri (atau kiri ke kanan), tambahkan query(a[i] - 1) lalu add(a[i], 1)</li><li>Kueri elemen berbeda (Distinct Elements in [l, r]) offline: urutkan kueri berbasis r menaik; simpan last_pos[val]</li><li>Saat menyapu i = 1..N: jika last_pos[a[i]] != 0, hapus kontribusi lama dengan add(last_pos[a[i]], -1); lalu add(i, +1) dan perbarui last_pos[a[i]] = i</li><li>Fenwick 2D (N, M ≤ 1000): dua loop bersarang x += x & -x dan y += y & -y dengan waktu O(log N · log M) per operasi</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Sapuan offline dengan Fenwick Tree ialah teknik mengurutkan kueri berbasis batas kanan r agar setiap indeks hanya menyimpan representasi aktif terbaru hingga posisi r.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Distinct Elements [l, r] saat posisi sapuan berada di r: jawabannya ialah sum(r) - sum(l - 1) karena setiap nilai unik hanya menyumbang +1 pada kemunculan terakhirnya ≤ r.</p>
<h4>Contoh &amp; latihan</h4>
<p>Array a = [1, 2, 1, 3] (1-indexed), query [2, 4]. Sapu i=1 (1): BIT=[1,0,0,0]. i=2 (2): BIT=[1,1,0,0]. i=3 (1, last=1): matikan idx 1, nyalakan idx 3 → [0,1,1,0]. i=4 (3): [0,1,1,1]. Jawab [2,4] = sum(4) - sum(1) = 3 - 0 = 3 ({2,1,3}). Latihan: Bagaimana cara hitung jumlah inversi jika elemen array hingga 10^9 dan N = 2·10^5?</p>
<h4>Batas Cakupan</h4>
<p>Untuk Distinct Elements online (tanpa boleh mengurutkan query), diperlukan Persistent Segment Tree (12.F) atau Mo's Algorithm (18.B).</p>
<h4>Keterkaitan</h4>
<p>Memadukan Coordinate Compression 10.D dengan BIT 11.B dan dibanding dengan Mo's Algorithm di 18.B. Sumber: Laaksonen, CP Handbook (2018) §9.4; Halim dkk., CP4 Book 1 (2020) §2.4.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Fenwick 2D penuh pada grid 10^5 × 10^5 (langsung MLE 40 GB) alih-alih offline sweep line + 1D BIT.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Range Queries II: Segment Tree & Lazy Propagation</h2></summary>
<p><strong>Catatan:</strong> struktur data serba bisa di kompetisi pemrograman untuk menangani segala operasi asosiatif pada rentang dinamis.</p>
<details>
<summary><h3>A. Segment Tree Standar: Build, Point Update, & Range Query O(log N)</h3></summary>
<p><strong>Catatan:</strong> Setiap simpul pohon biner penuh merepresentasikan segmen [l, r] dan menggabungkan hasil dari anak kiri dan anak kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Segment Tree rekursif ukuran 4·N untuk operasi asosiatif apa pun (min, max, sum, gcd) di O(log N).</p>
<h4>Poin bahasan</h4>
<ul><li>Ukuran array aman: 4 * N elemen (karena ukuran pohon biner penuh terbesar ialah 2^(⌈log2 N⌉ + 1) &lt; 4·N)</li><li>Pengindeksan simpul: akar = 1, anak kiri = 2*node, anak kanan = 2*node + 1, titik tengah mid = (l + r) / 2</li><li>Build O(N): rekursif hingga l == r (daun), lalu pull/merge(tree[2*node], tree[2*node+1])</li><li>Query [ql, qr] O(log N): jika terpisah di luar [l, r] kembalikan elemen identitas; jika tercakup penuh kembalikan tree[node]; selainnya gabungkan query kiri dan kanan</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Segment Tree ialah pohon biner seimbang di mana setiap simpul internal menyimpan hasil penggabungan operasi asosiatif (monoid) dari kedua anak segmennya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Build: O(N); Point Update & Range Query: O(log N) karena di setiap level kedalaman paling banyak ada 4 simpul yang dikunjungi sebagian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada array [5, 8, 6, 3] (1..4) untuk Range Min Query: akar [1..4]=3, anak [1..2]=5, [3..4]=3. Query min(2, 3): [1..4] pecah ke [1..2] (ambil [2..2]=8) dan [3..4] (ambil [3..3]=6) → min(8, 6) = 6. Jika indeks 3 diperbarui menjadi 2, [3..4] menjadi 2 dan akar menjadi 2. Latihan: Mengapa ukuran array Segment Tree rekursif disarankan 4 * N, bukan 2 * N?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: Segment Tree dasar tanpa pembaruan rentang; pembaruan rentang dibahas pada 12.C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pelengkap Fenwick Tree (Bab 11) untuk operasi non-invertible (min/max) dan dasar 12.B–12.F. Sumber: Laaksonen, CP Handbook (2018) §9.3; Halim dkk., CP4 Book 1 (2020) §2.4.4.</p>
<h4>Kesalahan umum</h4>
<p>Mengalokasi ukuran array 2*N pada Segment Tree rekursif 1-indexed hingga untuk N = 10^5+1 indeks simpul melampaui 2,6·10^5 dan crash RE.</p>
</details>
<details>
<summary><h3>B. Iterative Segment Tree (Bottom-Up 2N) untuk Konstanta Super Cepat</h3></summary>
<p><strong>Catatan:</strong> Segment Tree iteratif (Al.Cash) hanya memakai memori tepat 2·N, tanpa rekursi, dan 3–5× lebih cepat dari versi rekursif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Bottom-Up Iterative Segment Tree ukuran 2·N untuk point update dan range query pada N hingga 10^6.</p>
<h4>Poin bahasan</h4>
<ul><li>Tata letak memori: daun berada di indeks N..2N-1 (0-indexed), sementara simpul internal di 1..N-1</li><li>Point update p: set t[p += n] = val; lalu naik ke akar for (; p &gt; 1; p &gt;&gt;= 1) t[p &gt;&gt; 1] = merge(t[p], t[p ^ 1]);</li><li>Query setengah-terbuka [l, r): geser l += n, r += n; selama l &lt; r: jika l&1 ambil t[l++], jika r&1 ambil t[--r], lalu l &gt;&gt;= 1, r &gt;&gt;= 1</li><li>Perhatian operasi non-komutatif (misal matriks/subarray max): jaga urutan penggabungan sisi kiri (resL) dan sisi kanan (resR) terpisah!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Iterative Segment Tree ialah representasi bottom-up 2·N elemen yang menggantikan panggilan fungsi rekursif dengan pergeseran bit indeks (p &gt;&gt; 1 dan p ^ 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Memori = tepat 2 · N elemen; tinggi iterasi update & query maksimal ⌊log2 N⌋ langkah tanpa overhead stack.</p>
<h4>Contoh &amp; latihan</h4>
<p>N = 4, array [3, 1, 4, 2] disimpan di t[4..7]. Build: t[3]=min(4,2)=2, t[2]=min(3,1)=1, t[1]=min(1,2)=1. Query [1, 3) (elemen indeks 1 dan 2): l=5, r=7. l ganjil → ambil t[5]=1, l=6; r ganjil → r=6, ambil t[6]=4. l=3, r=3 → berhenti! Hasil = min(1, 4) = 1. Latihan: Apa bug yang terjadi pada query [l, r) Iterative Segment Tree jika operasi merge tak komutatif (misal perkalian matriks) dan kita langsung menggabungkan ke satu variabel res?</p>
<h4>Batas Cakupan</h4>
<p>Khusus point update + range query; versi iteratif dengan lazy propagation rumit hingga untuk lazy tetap disarankan versi rekursif 12.C.</p>
<h4>Keterkaitan</h4>
<p>Menjawab masalah faktor konstanta (5.B) ketika versi rekursif 12.A terlalu lambat untuk N = 10^6. Sumber: Laaksonen, CP Handbook (2018) §9.3; Halim dkk., CP4 Book 1 (2020) §2.4.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa query pada versi iteratif memakai interval setengah-terbuka [l, r) (r tak inklusif), bukan [l, r].</p>
</details>
<details>
<summary><h3>C. Lazy Propagation: Range Add & Range Assign tanpa Konflik</h3></summary>
<p><strong>Catatan:</strong> Menunda pembaruan ke anak simpul hingga simpul itu dikunjungi menjaga biaya range update tetap O(log N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan fungsi push() pada Segment Tree untuk menangani Range Add, Range Assign, maupun kombinasi keduanya (Set + Add).</p>
<h4>Poin bahasan</h4>
<ul><li>Prinsip Lazy Tag: jika segmen [l, r] tercakup penuh oleh update, perbarui tree[node] dan simpan tunda di lazy[node] tanpa turun ke anak</li><li>Fungsi push(node, l, r): sebelum turun ke anak di update atau query, dorong lazy[node] ke anak kiri & kanan, lalu reset lazy[node] ke nilai netral</li><li>Kombinasi dua operasi (Range Assign = v dan Range Add += d): prioritas Assign menimpa Add lama; urutan push ialah terapkan Assign dulu baru Add</li><li>Hati-hati nilai netral: jika 0 atau -1 bisa menjadi nilai assign yang sah, gunakan flag boolean has_assign[node]!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Lazy Propagation ialah teknik penundaan penjalaran pembaruan ke sub-pohon anak hingga kunjungan lanjut menyentuh simpul induk tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Range Add +v pada segmen panjang len = r - l + 1 dengan operasi Range Sum: tree[node] += v * len dan lazy[node] += v.</p>
<h4>Contoh &amp; latihan</h4>
<p>Segmen [1..4] jumlah 10 mendapat Range Add +3: tree[1] langsung menjadi 10 + 3×4 = 22 dan lazy[1] = 3 (anak [1..2] dan [3..4] belum diubah). Ketika ada query [1..2], push(1) mendorong +3 ke [1..2] (+6) dan [3..4] (+6), mereset lazy[1] = 0, lalu mengembalikan [1..2] yang sudah mutakhir. Latihan: Jika ada Range Assign(v) sekaligus Range Add(d), mengapa memanggil Range Assign(v) harus mereset lazy_add[node] = 0?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: Lazy Propagation standar; teknik Segment Tree Beats (range chmin/chmax) ialah topik spesialisasi lanjut.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Segment Tree dasar 12.A dan menjadi alternatif serbaguna untuk 2-BIT di 11.C. Sumber: Laaksonen, CP Handbook (2018) §28.1; Halim dkk., CP4 Book 1 (2020) §2.4.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengalikan nilai lazy dengan panjang segmen (r - l + 1) pada operasi Range Sum, atau lupa memanggil push() dalam fungsi query().</p>
</details>
<details>
<summary><h3>D. Segment Tree dengan Node Gabungan (Max Subarray Sum / Merge Nodes)</h3></summary>
<p><strong>Catatan:</strong> Kekuatan sejati Segment Tree terletak pada kemampuannya menyimpan struct berisi beberapa nilai per simpul agar operasi non-trivial menjadi asosiatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang struct Node khusus dengan fungsi merge(L, R) untuk menjawab kueri Maximum Subarray Sum dinamis dan jumlah nilai minimum dalam rentang.</p>
<h4>Poin bahasan</h4>
<ul><li>Prinsip desain Node: tanyakan informasi tambahan apa yang dibutuhkan agar jawaban pada [l, r] dapat dihitung hanya dari anak kiri [l, m] dan kanan [m+1, r]</li><li>Node Max Subarray Sum: simpan 4 field (total_sum, max_pref, max_suff, best_sub)</li><li>Aturan merge(L, R): total = L.total + R.total; pref = max(L.pref, L.total + R.pref); suff = max(R.suff, R.total + L.suff); best = max({L.best, R.best, L.suff + R.pref})</li><li>Node (min_val, count_min): melacak nilai terkecil sekaligus frekuensinya dalam rentang [l, r]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Custom Monoid Node ialah struktur simpul Segment Tree yang memperkaya data segmen agar operasi penggabungan antara segmen kiri dan kanan tetap tertutup dan asosiatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Subarray maksimum yang melintasi batas tengah antara L dan R pasti dibentuk oleh L.max_suff + R.max_pref.</p>
<h4>Contoh &amp; latihan</h4>
<p>Array [-2, 5, -1, 4]. Daun: (-2), (5), (-1), (4). Gabung [-2, 5]: total=3, pref=max(-2, 3)=3, suff=max(5, 3)=5, best=5. Gabung [-1, 4]: total=3, pref=3, suff=4, best=4. Gabung akar: best = max(5, 4, L.suff(5) + R.pref(3)) = 8 (yakni [5, -1, 4]). Latihan: Rancang struct Node untuk mengecek apakah substring kurung s[l..r] membentuk barisan kurung seimbang (valid parentheses) beserta aturan merge-nya.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: simpul ukuran O(1) per simpul; Merge Sort Tree (simpul berisi vector terurut ukuran O(r-l+1)) dibahas singkat sebagai catatan O(log^2 N).</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan fleksibilitas desain simpul di atas kerangka 12.A. Sumber: Laaksonen, CP Handbook (2018) §28.3; Halim dkk., CP4 Book 1 (2020) §2.4.4.</p>
<h4>Kesalahan umum</h4>
<p>Salah memilih nilai elemen identitas (netral) saat query keluar segmen (misal memakai 0 alih-alih -inf untuk max_pref ketika semua angka di segmen bisa negatif).</p>
</details>
<details>
<summary><h3>E. Segment Tree Walk (Mencari Indeks Pertama ≥ X di O(log N))</h3></summary>
<p><strong>Catatan:</strong> Seperti Binary Lifting pada BIT, menelusuri pohon Segment Tree langsung menghindari biaya O(log^2 N) menjadi O(log N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Segment Tree Walk untuk menemukan indeks pertama di rentang [ql, qr] yang nilainya ≥ X di O(log N).</p>
<h4>Poin bahasan</h4>
<ul><li>Masalah umum: hotel/kursi dengan kapasitas a[i], cari indeks terkecil i ≥ ql hingga a[i] ≥ X (lalu kurangi a[i] -= X)</li><li>Pencarian biner di luar SegTree memakan O(log^2 N) (sering mepet TL pada N = 2·10^5); Segment Tree Walk hanya O(log N)</li><li>Logika turun pohon: jika segmen di luar [ql, qr] atau tree[node] &lt; X, kembalikan -1; jika l == r, kembalikan l</li><li>Coba anak kiri dulu; jika hasilnya != -1 langsung kembalikan; baru coba anak kanan jika anak kiri gagal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Segment Tree Walk (Descending on Segment Tree) ialah pencarian biner terintegrasi pada struktur simpul Segment Tree yang memangkas cabang tak memenuhi syarat tanpa mengulang query dari akar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah kunjungan simpul paling banyak 2 · ⌈log2 N⌉ (karena pada cabang penuh, keputusan kiri vs kanan nilai O(1) dan turun hanya ke 1 anak).</p>
<h4>Contoh &amp; latihan</h4>
<p>Array kapasitas [3, 2, 4, 1, 5], X = 4, cari di [1, 5]. Akar max=5 ≥ 4. Kiri [1..3] punya max=4 ≥ 4 → turun ke kiri! Di [1..3], kiri [1..2] punya max=3 &lt; 4 (pangkas!), turun ke kanan [3..3] (nilai 4 ≥ 4) → kembalikan indeks 3! Latihan: Mengapa saat ql &gt; 1 (bukan pencarian dari indeks 1), kita tetap harus memeriksa kondisi tumpang tindih [l, r] dengan [ql, qr]?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk predikat monoton yang dapat diputuskan dari ringkasan simpul (misal max ≥ X atau sum ≥ K).</p>
<h4>Keterkaitan</h4>
<p>Menjadi padanan Segment Tree untuk Binary Lifting BIT (11.D). Sumber: Laaksonen, CP Handbook (2018) §9.3; Halim dkk., CP4 Book 1 (2020) §2.4.4.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengecek tree[node] &lt; X sebelum turun rekursif hingga fungsi menelusuri terlalu banyak simpul dan merusak biaya O(log N).</p>
</details>
<details>
<summary><h3>F. Dynamic (Sparse) Segment Tree & Pengenalan Persistent Segment Tree</h3></summary>
<p><strong>Catatan:</strong> Ketika koordinat hingga 10^9 dan kueri bersifat online (tak bisa dikompresi di muka), simpul pohon hanya dibuat saat diakses.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami alokasi pointer/indeks simpul dinamis untuk rentang [1, 10^9] serta konsep Copy-on-Write pada Persistent Segment Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>Dynamic/Sparse Segment Tree: alih-alih mengalokasi 4·10^9, alokasikan simpul baru dari pool array hanya ketika jalur update melewatinya</li><li>Kebutuhan memori per update: paling banyak ⌈log2(10^9)⌉ ≈ 30 simpul baru → untuk Q = 10^5 update, total simpul ~3·10^6 (~48–72 MB)</li><li>Persistent Segment Tree: menyimpan semua versi array selama waktu; setiap point update membuat satu jalur baru selama O(log N) dan mewarisi anak tak berubah</li><li>Aplikasi Persistent SegTree: menjawab kueri K-th smallest number pada rentang statis [l, r] online di O(log N) per query</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Persistent Segment Tree ialah Segment Tree bersifat immutable yang menciptakan akar baru pada setiap pembaruan dengan hanya menggandakan O(log N) simpul selama lintasan dari akar ke daun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Total simpul Persistent SegTree setelah N elemen/update pada rentang M ialah O(N log M). Untuk kueri K-th smallest di [l, r], bandingkan selisih count_kiri(root[r]) - count_kiri(root[l-1]) terhadap K.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada rentang [1, 10^9], melakukan 10^5 point update dengan Dynamic Segment Tree membuat maksimal 10^5 × 30 = 3·10^6 simpul. Dengan struct Node { int l, r; ll val; } (16 byte/simpul), total RAM hanyalah 48 MB, lolos jauh &lt; 256 MB! Latihan: Mengapa pada Persistent Segment Tree kita tak boleh mengubah nilai node lama in-place saat membuat versi baru?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan konseptual dan arsitektur memori untuk soal kontes lanjut (Div. 1 / ICPC Regional); kombinasi Persistent + Lazy di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menutup bahasan Range Queries (Bab 11–12) sekaligus menjadi alternatif online dari 10.D dan 11.E. Sumber: Laaksonen, CP Handbook (2018) §28.2; Halim dkk., CP4 Book 2 (2020) §8.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai new Node() dinamis di heap C++ alih-alih pool array statis hingga terkena overhead malloc dan berisiko TLE/MLE.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Teori Bilangan Kompetitif</h2></summary>
<p><strong>Catatan:</strong> Menguasai operasi prima, faktorisasi cepat, GCD, modulo invers, dan kongruensi yang menjadi tulang punggung soal Math Codeforces.</p>
<details>
<summary><h3>A. Sieve of Eratosthenes & Linear Sieve (Smallest Prime Factor)</h3></summary>
<p><strong>Catatan:</strong> Sieve klasik membangkitkan semua prima hingga 10^7 dalam 0,05 detik; Linear Sieve sekaligus menyimpan faktor prima terkecil (SPF).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Sieve of Eratosthenes (mulai i*i) serta Linear Sieve O(N) untuk tabel SPF hingga N = 10^7.</p>
<h4>Poin bahasan</h4>
<ul><li>Sieve of Eratosthenes: mulai tandai kelipatan dari j = i*i (pakai 1LL*i*i atau batas i*i ≤ N), berjalan di O(N log log N)</li><li>Optimasi memori: std::bitset&lt;10000001&gt; atau hanya menyimpan bilangan ganjil untuk menghemat RAM 2×–8×</li><li>Linear Sieve (Euler Sieve): tiap bilangan komposit dicoret tepat 1 kali oleh faktor prima terkecilnya (SPF)</li><li>Segmented Sieve: mencari prima pada rentang [L, R] dengan R ≤ 10^12 dan R - L ≤ 10^6 memakai prima hingga √R</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Smallest Prime Factor (SPF[x]) ialah prima terkecil yang membagi habis integer x &gt; 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya Sieve of Eratosthenes = O(N log log N) ≈ 3·N operasi untuk N = 10^7; Linear Sieve = O(N) eksak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Linear Sieve untuk N = 12: primes = [2, 3, 5, 7, 11]. Saat i = 4 (primes[0] = 2 membagi 4), loop berhenti setelah menandai 4×2 = 8 (SPF[8] = 2) dan TIDAK menandai 4×3 = 12 (karena 12 akan ditandai saat i = 6 dengan p = 2, hingga SPF[12] = 2, bukan 3). Latihan: Mengapa Sieve of Eratosthenes dapat memulai pencoretan kelipatan p langsung dari p^2 alih-alih 2p?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: saringan prima hingga N ≈ 10^7; uji keprimaan untuk N hingga 10^18 memakai Miller-Rabin pada 13.E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat faktorisasi cepat O(log N) pada 13.B. Sumber: Laaksonen, CP Handbook (2018) §21.1; Halim dkk., CP4 Book 2 (2020) §5.3.1.</p>
<h4>Kesalahan umum</h4>
<p>Menulis j = i * i dengan tipe int ketika i = 50000 hingga i * i overflow menjadi negatif dan memicu Segmentation Fault.</p>
</details>
<details>
<summary><h3>B. Faktorisasi Cepat O(√N) & O(log N) serta Banyak/Jumlah Pembagi</h3></summary>
<p><strong>Catatan:</strong> Memilih faktorisasi trial division untuk satu bilangan besar hingga 10^14 atau tabel SPF untuk jutaan bilangan kecil ≤ 10^7.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memfaktorkan bilangan tunggal di O(√N), memfaktorkan Q = 10^6 bilangan di O(log N) per bilangan via SPF, dan hitung τ(n) serta σ(n).</p>
<h4>Poin bahasan</h4>
<ul><li>Trial division O(√N): bagi n dengan d = 2, 3, ... hingga d*d ≤ n; jika sisa n &gt; 1 setelah loop, sisa n itu ialah faktor prima terakhir</li><li>Faktorisasi O(log N) via SPF (setelah Sieve): selama x &gt; 1: p = spf[x]; hitung pangkat p, x /= spf[x] (maksimal log2(N) langkah)</li><li>Banyak pembagi τ(n) = Π (e_i + 1) dan jumlah pembagi σ(n) = Π (p_i^(e_i+1) - 1) / (p_i - 1)</li><li>Batas atas τ(n) (anti-TLE): untuk n ≤ 10^9, τ(n) ≤ 1.344; untuk n ≤ 10^18, τ(n) ≤ 103.680 (sekitar ∛n)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Faktorisasi prima ialah penguraian tunggal integer positif n &gt; 1 menjadi hasil kali pangkat prima n = Π p_i^{e_i}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika n = p_1^{e_1} · ... · p_k^{e_k}, maka τ(n) = Π_{i=1..k} (e_i + 1) dan σ(n) = Π_{i=1..k} (p_i^{e_i + 1} - 1) / (p_i - 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 360 = 2^3 · 3^2 · 5^1: banyak pembagi τ(360) = (3+1)(2+1)(1+1) = 4 × 3 × 2 = 24 pembagi. Jumlah pembaginya σ(360) = ((2^4 - 1)/1) × ((3^3 - 1)/2) × ((5^2 - 1)/4) = 15 × 13 × 6 = 1170. Latihan: Jika ada Q = 2·10^5 bilangan dengan nilai ≤ 10^6 yang semuanya harus difaktorkan, mengapa trial division O(√N) TLE sementara SPF O(log N) AC?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: faktorisasi deterministik hingga N ≤ 10^14 atau tabel ≤ 10^7; algoritma Pollard's Rho untuk N = 10^18 hanya catatan lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Memakai tabel SPF dari 13.A dan dipakai bersama prinsip Inklusi-Eksklusi pada 14.C. Sumber: Laaksonen, CP Handbook (2018) §21.1; Halim dkk., CP4 Book 2 (2020) §5.3.2–5.3.3.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa if (n &gt; 1) setelah loop d*d ≤ n selesai, hingga faktor prima yang lebih besar dari √n awal terlewat.</p>
</details>
<details>
<summary><h3>C. Euclidean GCD, Extended GCD, & Persamaan Diophantine Linear</h3></summary>
<p><strong>Catatan:</strong> Memecahkan ax + by = c sekaligus mencari invers modular ketika modulus M bukan prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan std::gcd / Euclidean GCD, Extended Euclidean Algorithm (exgcd), serta tentukan solusi integer ax + by = c.</p>
<h4>Poin bahasan</h4>
<ul><li>Euclidean GCD: gcd(a, b) = gcd(b, a % b) di O(log min(a, b)); di C++17 tersedia std::gcd dan std::lcm (hati-hati overflow a / gcd(a,b) * b!)</li><li>Extended GCD: menemukan (x, y) hingga a·x + b·y = gcd(a, b)</li><li>Teorema Bézout: persamaan ax + by = c punya solusi bulat jika dan hanya jika g = gcd(a, b) membagi habis c</li><li>Keluarga solusi umum Diophantine: x = x_0 + k · (b/g), y = y_0 - k · (a/g) untuk sembarang integer k</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan Diophantine Linear ialah persamaan ax + by = c dengan koefisien bulat a, b, c yang hanya menerima penyelesaian (x, y) ∈ ℤ × ℤ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Basis exgcd(a, 0) → (g=a, x=1, y=0). Langkah rekursif dari (g, x1, y1) = exgcd(b, a % b): x = y1, y = x1 - (a / b) * y1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari solusi bulat 6x + 10y = 14. g = gcd(6, 10) = 2. Karena 2 | 14, solusi ada! exgcd(6, 10) menghasilkan x0 = 2, y0 = -1 karena 6(2) + 10(-1) = 2. Kalikan dengan c/g = 14/2 = 7: solusi dasar x = 14, y = -7 (cek: 6(14) + 10(-7) = 84 - 70 = 14). Solusi umum: x = 14 + 5k, y = -7 - 3k. Latihan: Tentukan apakah 12x + 18y = 25 memiliki solusi integer.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: persamaan Diophantine dua peubah linear; kasus kuadratik (Pell's Equation) tak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar Chinese Remainder Theorem (13.E) dan Modular Inverse umum (13.D). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §31.2; Laaksonen, CP Handbook (2018) §21.3.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung lcm(a, b) sebagai (a * b) / gcd(a, b) pemicu overflow sebelum dibagi, alih-alih (a / gcd(a, b)) * b.</p>
</details>
<details>
<summary><h3>D. Aritmetika Modular, Binary Exponentiation, & Modular Inverse</h3></summary>
<p><strong>Catatan:</strong> Pembagian (a / b) mod M tak sama dengan (a mod M) / (b mod M); wajib dikalikan dengan invers modular b^(-1) mod M.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan binpow(a, b, mod) di O(log b) serta hitung invers modular memakai Fermat's Little Theorem dan Extended GCD.</p>
<h4>Poin bahasan</h4>
<ul><li>Binary Exponentiation (modpow): hitung a^b mod m dengan membagi pangkat b menjadi dua di setiap langkah di O(log b)</li><li>Fermat's Little Theorem: jika P prima dan P ∤ a, maka a^(P-1) ≡ 1 (mod P), hingga a^(-1) ≡ a^(P-2) (mod P)</li><li>Jika modulus M bukan prima tetapi gcd(a, M) == 1: gunakan exgcd(a, M) untuk mendapat ax + My = 1, maka x mod M ialah inversnya</li><li>Precompute invers 1..N di O(N) untuk modulus prima P: inv[i] = (P - (P / i) * inv[P % i] % P) % P</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Invers modular dari a modulo m ialah integer x ∈ [0, m-1] hingga a · x ≡ 1 (mod m), yang ada jika dan hanya jika gcd(a, m) = 1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>binpow(a, b, m): res = 1; a %= m; selama b &gt; 0: jika b & 1: res = res * a % m; a = a * a % m; b &gt;&gt;= 1; kembalikan res.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung (12 / 4) mod 7 dengan invers modular: 4^(-1) ≡ 4^(7-2) = 4^5 = 1024 ≡ 2 (mod 7) (cek: 4 × 2 = 8 ≡ 1 mod 7). Maka (12 × 2) mod 7 = 24 mod 7 = 3. Latihan: Mengapa Fermat's Little Theorem TIDAK bisa digunakan mencari invers dari 3 modulo 10, dan metode mana yang seharusnya dipakai?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: eksponensiasi skalar dan invers modular; eksponensiasi matriks dibahas pada 14.D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi komponen wajib precompute faktorial nCr mod P di Bab 14.A dan string hashing Bab 17.A. Sumber: Laaksonen, CP Handbook (2018) §21.2; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §31.4 & §31.6.</p>
<h4>Kesalahan umum</h4>
<p>Lupa melakukan a %= m di awal binpow hingga pada langkah pertama saat b genap dan m = 1, atau jika a ≥ m dan b == 0, hasil salah (0^0 mod 1 harus 0).</p>
</details>
<details>
<summary><h3>E. Chinese Remainder Theorem (CRT), Euler Totient, & Miller-Rabin</h3></summary>
<p><strong>Catatan:</strong> Menyatukan sistem kongruensi modulo yang berbeda serta menguji keprimaan bilangan hingga 10^18 dalam mikrodetik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memakai fungsi Euler Totient φ(n), Chinese Remainder Theorem (CRT), dan uji keprimaan deterministik Miller-Rabin 64-bit.</p>
<h4>Poin bahasan</h4>
<ul><li>Euler Totient φ(n) = n · Π_{p | n} (1 - 1/p): jumlah bilangan di [1, n] yang koprima dengan n; Teorema Euler: a^φ(m) ≡ 1 (mod m) jika gcd(a, m) = 1</li><li>Generalisasi pangkat besar (Euler's Reduction): untuk b ≥ φ(m), a^b ≡ a^(b mod φ(m) + φ(m)) (mod m) meski gcd(a, m) ≠ 1</li><li>CRT (dua persamaan x ≡ a1 (mod m1), x ≡ a2 (mod m2)): gabungkan via Extended GCD meski m1, m2 tak koprima (syarat: (a2 - a1) habis dibagi gcd(m1, m2))</li><li>Miller-Rabin deterministik untuk 64-bit (n &lt; 2^64): cukup menguji tepat 7 basis {2, 325, 9375, 28178, 450775, 9780504, 1795265022} dengan __int128</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Chinese Remainder Theorem (CRT) menyatakan bahwa sistem kongruensi x ≡ a_i (mod m_i) dengan m_i saling koprima memiliki solusi tunggal modulo M = Π m_i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk n = 12 = 2^2 · 3^1: φ(12) = 12 · (1 - 1/2) · (1 - 1/3) = 4 (yakni {1, 5, 7, 11}).</p>
<h4>Contoh &amp; latihan</h4>
<p>Selesaikan x ≡ 2 (mod 3) dan x ≡ 3 (mod 5). Karena 3 dan 5 koprima, M = 15. Nilai x yang memenuhi mod 5 nilai 3: kandidat {3, 8, 13}. Cek mod 3: 3≡0, 8≡2! Jadi solusi tunggalnya x ≡ 8 (mod 15). Latihan: Hitung φ(30) dan gunakan Teorema Euler hitung 7^100 mod 30.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: CRT dua-persamaan berulang (iterative CRT) dan Miller-Rabin 64-bit; Pollard's Rho dicatat sebagai pelengkap di TRD tim.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Extended GCD (13.C) dan Modular Arithmetic (13.D). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §31.5 & §31.8; Laaksonen, CP Handbook (2018) §21.2–21.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai perkalian long long biasa dalam Miller-Rabin untuk n &gt; 3·10^9 tanpa __int128 hingga memicu overflow saat mengkuadratkan.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Kombinatorika, Eksponensiasi Matriks, & Probabilitas Kontes</h2></summary>
<p><strong>Catatan:</strong> Menghitung jumlah konfigurasi modulo 10^9+7 atau 998244353 dan memecahkan rekurensi linear untuk N = 10^18.</p>
<details>
<summary><h3>A. Koefisien Binomial nCr mod P dengan Precompute Faktorial</h3></summary>
<p><strong>Catatan:</strong> Menghitung ribuan kueri C(n, r) mod P di O(1) per kueri setelah prapemrosesan O(N) atau O(N + log P).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan tabel fact[i] dan inv_fact[i] modulo prima P (10^9+7 atau 998244353) efisien.</p>
<h4>Poin bahasan</h4>
<ul><li>Precompute O(N): fact[0] = 1; fact[i] = fact[i-1] * i % P</li><li>Hitung inv_fact[N] = binpow(fact[N], P - 2, P) hanya 1 kali! Lalu isi mundur inv_fact[i-1] = inv_fact[i] * i % P di O(N)</li><li>Kueri O(1): jika r &lt; 0 atau r &gt; n kembalikan 0; selainnya kembalikan fact[n] * inv_fact[r] % P * inv_fact[n - r] % P</li><li>Bila N besar (10^9) namun r kecil (≤ 10^5): hitung langsung Π_{i=0..r-1} (n - i) * inv_fact[r] % P di O(r)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Koefisien binomial C(n, r) ialah jumlah cara memilih r objek tak berurutan dari n objek berbeda, yaitu n! / (r! · (n - r)!).</p>
<h4>Rumus &amp; prosedur</h4>
<p>inv_fact[i - 1] = (inv_fact[i] * i) % P, menghemat N panggilan binpow menjadi tepat 1 panggilan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan P = 10^9 + 7 dan batas N = 5: fact = [1, 1, 2, 6, 24, 120]. inv_fact[5] = 120^(P-2) mod P. Kemudian inv_fact[4] = inv_fact[5] × 5 mod P = 41666667 (verifikasi: 24 × 41666667 = 1.000.000.008 ≡ 1 mod 10^9+7). Maka C(5, 2) = 120 × inv_fact[2] × inv_fact[3] mod P = 10. Latihan: Mengapa inv_fact[0] harus nilai 1 dan apa akibatnya jika fact[0] lupa diinisialisasi ke 1?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk modulus prima P &gt; N; untuk P ≤ N, gunakan Teorema Lucas (14.B).</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan Binary Exponentiation dari 13.D sebagai dasar semua subbab Bab 14. Sumber: Laaksonen, CP Handbook (2018) §22.1; Halim dkk., CP4 Book 2 (2020) §5.4.1.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa if (r &lt; 0 || r &gt; n) return 0; hingga mengakses inv_fact[n - r] berindeks negatif (RE).</p>
</details>
<details>
<summary><h3>B. Stars and Bars, Bilangan Catalan, & Teorema Lucas</h3></summary>
<p><strong>Catatan:</strong> Tiga rumus kombinatorika sering muncul sebagai inti soal Codeforces Div. 2 C/D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan persamaan penjumlahan non-negatif/positif dengan Stars and Bars, mengenali Bilangan Catalan, dan terapkan Teorema Lucas.</p>
<h4>Poin bahasan</h4>
<ul><li>Stars and Bars (x_1 + ... + x_k = n, x_i ≥ 0): jumlah solusi bulat tak-negatif ialah C(n + k - 1, k - 1)</li><li>Jika x_i ≥ 1: substitusi y_i = x_i - 1 ≥ 0 memberi C(n - 1, k - 1); jika x_i ≥ c_i: kurangi n dengan Σ c_i dulu</li><li>Bilangan Catalan ke-n: C_n = C(2n, n) / (n + 1) = C(2n, n) - C(2n, n - 1) (hitung valid bracket sequences, pohon biner n simpul, jalur grid tak melewati diagonal)</li><li>Teorema Lucas (saat n, r ≤ 10^18 tetapi modulus prima P kecil, misal P ≤ 10^5): C(n, r) ≡ Π C(n_i, r_i) (mod P) dalam basis P</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bilangan Catalan C_n ialah barisan bilangan kombinatorial yang mencacah struktur rekursif seimbang berpasangan n elemen, seperti 2n tanda kurung valid.</p>
<h4>Rumus &amp; prosedur</h4>
<p>C_n = (1 / (n + 1)) · C(2n, n) mod P. Dengan P &gt; n+1, C_n = C(2n, n) * inv(n + 1) % P.</p>
<h4>Contoh &amp; latihan</h4>
<p>Berapa banyak cara membagikan 7 permen identik kepada 3 anak hingga tiap anak mendapat minimal 1 permen? Beri 1 permen ke tiap anak dulu (sisa n' = 7 - 3 = 4 permen untuk k = 3 anak dengan syarat ≥ 0). Stars and Bars: C(4 + 3 - 1, 3 - 1) = C(6, 2) = 15 cara. Latihan: Hitung Bilangan Catalan C_4 (jumlah susunan 4 pasang tanda kurung seimbang).</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: identitas kombinatorika kontes standar; pembuktian fungsi pembangkit (generating functions) dicatat sebagai lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Terapkan C(n, r) mod P dari 14.A dan menjadi bahan untuk Inklusi-Eksklusi pada 14.C. Sumber: Laaksonen, CP Handbook (2018) §22.1–22.2; Halim dkk., CP4 Book 2 (2020) §5.4.2–5.4.3.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara C(n + k - 1, k - 1) (boleh nol) dan C(n - 1, k - 1) (wajib ≥ 1), atau memakai Stars and Bars saat objek/permennya berbeda-beda (seharusnya k^n).</p>
</details>
<details>
<summary><h3>C. Prinsip Inklusi-Eksklusi pada Kontes & Derangement</h3></summary>
<p><strong>Catatan:</strong> Ketika hitung 'minimal satu syarat terpenuhi' sulit, hitung 'semua kemungkinan dikurangi himpunan yang melanggar syarat' dengan Inklusi-Eksklusi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Prinsip Inklusi-Eksklusi (PIE) pada himpunan berhingga (misal koprima di rentang, batasan atas variabel Stars and Bars, dan Derangement).</p>
<h4>Poin bahasan</h4>
<ul><li>Formula umum PIE: |⋃ A_i| = Σ |A_i| - Σ |A_i ∩ A_j| + Σ |A_i ∩ A_j ∩ A_k| - ... (tanda bergantian sesuai paritas ukuran irisan)</li><li>Aplikasi kontes dengan bitmask (K ≤ 20 kondisi): iterasi mask = 1..(1&lt;&lt;K)-1, tambah jika popcount ganjil, kurang jika genap</li><li>Kombinasi Stars and Bars dengan batas atas x_i ≤ B_i: anggap A_i ialah kasus melanggar x_i ≥ B_i + 1, lalu jalankan PIE</li><li>Derangement D_n (permutasi tanpa titik tetap p_i ≠ i): D_0 = 1, D_1 = 0, D_n = (n - 1)(D_{n-1} + D_{n-2}) = n! Σ_{k=0..n} (-1)^k / k!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Derangement (D_n) ialah permutasi dari n elemen di mana tiada satu pun elemen di posisi aslinya (p_i ≠ i untuk semua i).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah bilangan di [1, N] yang habis dibagi oleh minimal satu prima dalam himpunan P = {p_1, ..., p_k}: Σ_{mask ≠ 0} (-1)^(|mask|-1) · ⌊N / Π_{i ∈ mask} p_i⌋.</p>
<h4>Contoh &amp; latihan</h4>
<p>Berapa banyak bilangan di [1, 100] yang TIDAK habis dibagi 2, 3, maupun 5? Hitung yang habis dibagi minimal satu: +⌊100/2⌋ + ⌊100/3⌋ + ⌊100/5⌋ - ⌊100/6⌋ - ⌊100/10⌋ - ⌊100/15⌋ + ⌊100/30⌋ = 50 + 33 + 20 - 16 - 10 - 6 + 3 = 74. Maka tak habis dibagi ketiganya = 100 - 74 = 26 bilangan. Latihan: Hitung nilai D_4 (jumlah permutasi panjang 4 tanpa titik tetap).</p>
<h4>Batas Cakupan</h4>
<p>Fokus: PIE ukuran kecil K ≤ 20 atau fungsi Möbius μ(n) sederhana; Inversi Möbius lanjutan hanya dicatat.</p>
<h4>Keterkaitan</h4>
<p>Memadukan operasi bitmask 2.E dengan Stars and Bars 14.B. Sumber: Laaksonen, CP Handbook (2018) §22.3; Halim dkk., CP4 Book 2 (2020) §5.4.4.</p>
<h4>Kesalahan umum</h4>
<p>Pada PIE kelipatan bilangan, lupa mengalikan dengan LCM bukan produk langsung jika pembagi tak saling koprima, atau produk pembagi melebihi N hingga overflow sebelum membagi.</p>
</details>
<details>
<summary><h3>D. Matrix Exponentiation untuk Rekurensi Linear & Jumlah Jalur Graf</h3></summary>
<p><strong>Catatan:</strong> Mengubah DP berdimensi state kecil K ≤ 100 yang berulang hingga N = 10^18 langkah menjadi O(K^3 log N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun matriks transisi K×K dan terapkan Matrix Exponentiation hitung suku ke-N rekurensi linear dan jumlah jalur panjang K di graf.</p>
<h4>Poin bahasan</h4>
<ul><li>Bentuk rekurensi linear: f(n) = c_1 f(n-1) + c_2 f(n-2) + ... + c_k f(n-k) ditulis sebagai perkalian matriks T · V_n = V_{n+1}</li><li>Kompleksitas: O(K^3 log N), cepat untuk K ≤ 50 (50^3 × 60 ≈ 7,5·10^6) bahkan K ≤ 100 dengan modulo di akhir baris (mengurangi %)</li><li>Aplikasi graf berarah: jika A ialah matriks ketetanggaan (adjacency matrix), entri (A^K)[u][v] ialah jumlah jalur tepat K sisi dari u ke v</li><li>Optimasi konstanta perkalian matriks: urutkan loop i, k, j agar akses memori B[k][j] berurutan cache, serta skip jika A[i][k] == 0</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Matrix Exponentiation ialah penerapan Binary Exponentiation pada perkalian matriks asosiatif M^N modulo P untuk melompati N transisi linear di O(K^3 log N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Fibonacci f(n) = f(n-1) + f(n-2): T = [[1, 1], [1, 0]], hingga T^n · [f(1), f(0)]^T memberi [f(n+1), f(n)]^T.</p>
<h4>Contoh &amp; latihan</h4>
<p>Menghitung f(n) = 2·f(n-1) + 3·f(n-2) untuk n = 4 dengan f(0) = 1, f(1) = 1. Matriks transisi T = [[2, 3], [1, 0]]. T^2 = [[7, 6], [2, 3]]. T^3 = [[20, 21], [7, 6]]. Kalikan T^3 dengan [f(1), f(0)]^T = [1, 1]^T → f(4) = 20(1) + 21(1) = 41 (cek manual: f(2)=5, f(3)=13, f(4)=2(13)+3(5)=41). Latihan: Susun matriks transisi 3×3 untuk f(n) = f(n-1) + 2·f(n-3) + 5.</p>
<h4>Batas Cakupan</h4>
<p>Khusus transisi linear dengan koefisien konstan dan ukuran state K ≤ 150; optimasi Berlekamp-Massey / Kitamasa O(K^2 log N) dicatat sebagai topik lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Terapkan Binary Exponentiation 13.D pada matriks dan mempertimbangkan urutan loop cache-friendly 5.B. Sumber: Laaksonen, CP Handbook (2018) §23.1–23.3; Halim dkk., CP4 Book 2 (2020) §5.8.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan operasi modulo % dalam loop terdalam j pada K = 100 10^8 kali hingga terkena TLE, padahal dengan unsigned long long penjumlahan produk mod 10^9+7 bisa ditunda.</p>
</details>
<details>
<summary><h3>E. Probabilitas & Linearity of Expectation pada Soal Kontes</h3></summary>
<p><strong>Catatan:</strong> Linearity of Expectation E[X + Y] = E[X] + E[Y] berlaku bahkan ketika X dan Y TIDAK saling bebas!</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung nilai ekspektasi variabel acak kompleks modulo P memakai Linearity of Expectation dan variabel indikator.</p>
<h4>Poin bahasan</h4>
<ul><li>Linearity of Expectation: E[Σ X_i] = Σ E[X_i] selalu sah tanpa perlu syarat independensi antar-kejadian</li><li>Teknik Variabel Indikator: pecah besaran (misal jumlah inversi, jumlah simpul terpilih) menjadi Σ I_k dengan E[I_k] = P(kejadian k terjadi)</li><li>Soal kontes 'Expected Value modulo 10^9 + 7': representasikan pecahan p/q sebagai p · inv(q) % P</li><li>Soal proses acak berulang (expected steps): sistem persamaan linear kecil atau DP mundur E[state] = 1 + Σ p_i E[next_i]</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Linearity of Expectation ialah sifat aditif nilai harapan matematika di mana nilai harapan dari jumlah variabel acak sama dengan jumlah dari tiap nilai harapannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk variabel indikator I_k ∈ {0, 1}: E[I_k] = 1 · P(I_k = 1) + 0 · P(I_k = 0) = P(I_k = 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung nilai ekspektasi jumlah titik tetap (p_i == i) dalam permutasi acak seragam panjang N = 100. Definisikan I_i = 1 jika p_i == i. Untuk setiap indeks i, peluang p_i == i ialah 1/N. Dengan Linearity of Expectation (meski antar-indeks tak independen!), E[total] = Σ_{i=1..N} (1/N) = N · (1/N) = 1 untuk N berapa pun! Latihan: Berapa nilai ekspektasi jumlah inversi pada permutasi acak seragam panjang N = 5?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: probabilitas diskret dan ekspektasi untuk kompetisi; rantai Markov kontinu di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memakai modular inverse dari 13.D untuk mencetak p/q mod P. Sumber: Laaksonen, CP Handbook (2018) §24.1–24.3; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §5.2 & §C.3.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba hitung distribusi peluang penuh P(X = k) padahal yang diminta soal hanya nilai ekspektasi E[X] yang bisa langsung dipecah dengan Linearity of Expectation.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Graf Lanjutan I: DSU Rollback, LCA (Binary Lifting), & Euler Tour</h2></summary>
<p><strong>Catatan:</strong> Teknik pohon dan graf tingkat kontes untuk menjawab kueri sub-pohon, lintasan, komponen dinamis, dan implikasi logika.</p>
<details>
<summary><h3>A. DSU dengan Rollback & Small-to-Large Merging (DSU on Tree)</h3></summary>
<p><strong>Catatan:</strong> Mempertahankan kemampuan membatalkan operasi union terakhir dan menggabungkan himpunan pada sub-pohon dalam total O(N log N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan DSU dengan Rollback (tanpa path compression!) untuk Dynamic Connectivity offline serta Small-to-Large Merging pada pohon.</p>
<h4>Poin bahasan</h4>
<ul><li>DSU Rollback: WAJIB pakai union by size/rank SAJA dan JANGAN pakai path compression (karena path compression merusak riwayat stack undo)</li><li>Catat perubahan di stack&lt;(int u, int old_parent_or_size)&gt; pada tiap unite(u, v) dan kembalikan via rollback_to(snapshot)</li><li>Small-to-Large Merging: saat menggabungkan std::set/std::map dari anak ke induk di pohon, selalu pindahkan isi kontainer yang lebih kecil ke yang lebih besar (swap jika perlu)</li><li>Bukti O(N log N): setiap elemen hanya berpindah ketika ukuran kontainer tujuannya minimal menjadi 2× lipat (maksimal log2 N kali pindah)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Small-to-Large Merging (Sack / DSU on Tree) ialah teknik menggabungkan himpunan informasi dari semua anak sub-pohon ke induk dengan selalu menyalin elemen dari himpunan ukuran lebih kecil ke yang lebih besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Biaya DSU Rollback per operasi = O(log N) pasti; Small-to-Large pada N simpul dengan std::set/map = O(N log^2 N) (atau O(N log N) jika memakai array + urutan Euler Tour).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon berakar dengan warna di tiap simpul, kita ingin tahu jumlah warna berbeda di tiap sub-pohon. Jika anak A punya 50 warna dan anak B punya 2 warna, Small-to-Large memindahkan 2 elemen B ke set milik A (atau menukar pointer set jika A lebih kecil dari induk). Setiap simpul berpindah maksimal ⌊log2 N⌋ ≤ 17 kali untuk N = 10^5. Latihan: Mengapa path compression pada DSU tak boleh digunakan jika kita memerlukan fitur rollback?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: DSU Rollback sebagai bagian Dynamic Connectivity Divide-and-Conquer waktu dan Small-to-Large pada pohon.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan DSU dasar (Buku 23) dan melengkapi Parallel Binary Search 8.D. Sumber: Laaksonen, CP Handbook (2018) §18.4; CP-Algorithms, Disjoint Set Union / Dynamic Connectivity.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa std::swap(set_a, set_b) pada C++11 berjalan di O(1) dan malah menulis salinan set_a = set_b (O(N)) hingga biaya jatuh menjadi O(N^2).</p>
</details>
<details>
<summary><h3>B. Lowest Common Ancestor (LCA) via Binary Lifting & Jarak di Pohon</h3></summary>
<p><strong>Catatan:</strong> Melompat ke atas pangkat dua 2^k langkah menjawab kueri LCA, k-th ancestor, dan maksimum bobot di lintasan pohon di O(log N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Binary Lifting up[v][k] dalam prapemrosesan O(N log N) dan kueri LCA/path aggregate di O(log N).</p>
<h4>Poin bahasan</h4>
<ul><li>Tabel induk: up[v][0] = parent[v]; up[v][k] = up[up[v][k-1]][k-1] untuk k = 1..LOG (dengan up[root][k] = root)</li><li>Langkah 1 LCA(u, v): samakan kedalaman (depth[u] ≥ depth[v]) dengan melompatkan u ke atas sesuai bit selisih depth[u] - depth[v]</li><li>Langkah 2: jika u == v kembalikan u; selainnya untuk k = LOG..0: jika up[u][k] != up[v][k], lompat u = up[u][k], v = up[v][k]; kembalikan up[u][0]</li><li>Aplikasi langsung: dist(u, v) = depth[u] + depth[v] - 2 * depth[lca(u, v)], serta kueri max/min bobot sisi di lintasan (u, v) tanpa HLD!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Binary Lifting ialah teknik prapemrosesan pohon berakar yang menyimpan leluhur ke-2^k dari setiap simpul untuk membuat navigasi vertikal ke leluhur mana pun di O(log N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran tabel: N × ⌈log2 N⌉ (untuk N = 2·10^5, LOG = 18; memori int up[200005][19] ≈ 15,2 MB). Waktu prapemrosesan O(N log N), kueri O(log N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pohon berakar di 1: jalur 1-2-4-7 dan 2-5. depth[7]=3, depth[5]=2. Cari LCA(7, 5): samakan kedalaman 7 → naik 1 langkah ke up[7][0] = 4 (depth 2). Sekarang u=4, v=5, u ≠ v. Untuk k=0: up[4][0]=2 == up[5][0]=2, jadi tak lompat; kembalikan up[4][0] = 2! Jarak(7, 5) = 3 + 2 - 2(1) = 3 sisi. Latihan: Bagaimana memodifikasi Binary Lifting agar sekaligus menjawab nilai sisi maksimum pada lintasan antara u dan v?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: Binary Lifting untuk LCA dan agregasi lintasan statis; LCA O(1) via Euler Tour + Sparse Table dicatat sebagai alternatif cepat.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan konsep lompatan biner dari Sparse Table 11.A dan berpasangan dengan Euler Tour pada 15.C. Sumber: Laaksonen, CP Handbook (2018) §18.1–18.3; Halim dkk., CP4 Book 2 (2020) §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Salah dimensi array up[LOG][N] vs up[N][LOG] atau lupa mengatur up[root][0] = root hingga lompatan melewati akar mengakses simpul 0 tak valid.</p>
</details>
<details>
<summary><h3>C. Euler Tour Tree Flattening (Subtree & Path Queries dengan BIT/SegTree)</h3></summary>
<p><strong>Catatan:</strong> Meratakan pohon menjadi satu array linear 1D mengubah kueri sub-pohon menjadi kueri rentang [tin[v], tout[v]] yang langsung bisa diselesaikan BIT/SegTree.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memakai DFS entry/exit time (tin[v], tout[v]) untuk melakukan Subtree Sum/Max Update dan Path Sum Query via Fenwick Tree.</p>
<h4>Poin bahasan</h4>
<ul><li>Subtree Flattening: catat tin[v] = ++timer saat masuk DFS, jalankan anak-anak, catat tout[v] = timer saat keluar</li><li>Properti emas: semua simpul di sub-pohon v menempati tepat rentang kontigu [tin[v], tout[v]] dalam array datar!</li><li>Subtree Update + Point/Subtree Query: langsung panggil SegTree/BIT pada rentang [tin[v], tout[v]] di O(log N)</li><li>Path Sum Query dari akar ke v (dengan Point Update nilai simpul): tambahkan +val di tin[v] dan -val di tout[v] + 1 pada BIT, lalu sum(tin[v])!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Euler Tour Tree Flattening ialah pemetaan simpul-simpul pohon berakar ke array linear melalui waktu masuk-keluar DFS hingga setiap sub-pohon menjadi segmen kontigu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran sub-pohon v = tout[v] - tin[v] + 1 (jika timer hanya naik saat masuk). Jarak lintasan umum (u, v) via path-to-root: path_sum(u) + path_sum(v) - 2 · path_sum(lca) + val[lca].</p>
<h4>Contoh &amp; latihan</h4>
<p>Pohon akar 1 dengan anak 2, 3; dan 2 punya anak 4. DFS memberi tin/tout: simpul 1 [1,4], simpul 2 [2,3], simpul 4 [3,3], simpul 3 [4,4]. Jika kita ingin menambah +5 ke semua sub-pohon simpul 2, cukup lakukan range_add(2, 3, +5) pada BIT/SegTree! Jika ingin query jumlah di sub-pohon simpul 1, cukup query rentang [1, 4]. Latihan: Bagaimana cara menjawab 'update nilai satu simpul v, dan query jumlah nilai di lintasan dari simpul u ke v' hanya dengan 1 BIT + LCA?</p>
<h4>Batas Cakupan</h4>
<p>Khusus pohon statis (struktur sisi tak berubah); untuk perubahan topologi pohon dinamis diperlukan Link-Cut Tree.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Fenwick/SegTree (Bab 11–12) dengan LCA (15.B) memecahkan kueri pohon. Sumber: Laaksonen, CP Handbook (2018) §18.2; Halim dkk., CP4 Book 2 (2020) §4.7.</p>
<h4>Kesalahan umum</h4>
<p>Memakai 2*N ukuran timer (naik saat masuk DAN saat keluar) lalu lupa menyesuaikan indeks untuk Path Sum atau salah hitung ukuran sub-pohon.</p>
</details>
<details>
<summary><h3>D. Strongly Connected Components (Tarjan / Kosaraju) & Kondensasi DAG</h3></summary>
<p><strong>Catatan:</strong> Mengompresi setiap siklus kuat dalam graf berarah menjadi satu simpul super mengubah graf berarah sembarang menjadi DAG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan algoritma Kosaraju atau Tarjan untuk menemukan semua SCC di O(V + E) dan membangun Condensation DAG untuk DP.</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi SCC: himpunan maksimal simpul pada graf berarah di mana setiap pasangan (u, v) saling terjangkau dua arah</li><li>Algoritma Kosaraju (2 kali DFS, mudah diingat): DFS 1 catat urutan selesai (post-order) ke stack; DFS 2 pada graf transpos G^T dari atas stack</li><li>Algoritma Tarjan (1 kali DFS): melacak discovery time disc[u] dan low-link low[u] memakai stack aktif</li><li>Kondensasi Graf (Condensation DAG): tiap SCC menjadi 1 simpul super; graf antar-SCC dijamin asiklik (DAG) dan sudah terurut topologis di Kosaraju!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Condensation Graph ialah Directed Acyclic Graph (DAG) yang diperoleh dengan menyusutkan setiap Strongly Connected Component dari graf berarah asli menjadi satu simpul tunggal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Waktu Kosaraju dan Tarjan = O(V + E). Pada Kosaraju, urutan ditemukannya SCC di DFS ke-2 sudah langsung membentuk Topological Order!</p>
<h4>Contoh &amp; latihan</h4>
<p>Graf berarah: 1→2, 2→3, 3→1, dan 3→4, 4→5, 5→4. Terdapat 2 SCC: C1 = {1, 2, 3} dan C2 = {4, 5}. Graf kondensasinya ialah DAG sederhana C1 → C2. Jika tiap simpul punya koin dan kita boleh berjalan bebas di graf, koin maksimal yang dapat dikumpulkan dari C1 ialah koin(C1) + koin(C2) memakai DP DAG! Latihan: Mengapa pada Condensation Graph tak mungkin ada sisi balik C2 → C1 jika tadi sudah ada C1 → C2?</p>
<h4>Batas Cakupan</h4>
<p>Khusus graf berarah untuk SCC; Bridge & Articulation Points (BCC) pada graf tak berarah dicatat sebagai padanan Tarjan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mesin utama memecahkan 2-SAT pada 15.E dan membuat DAG DP pada graf berarah umum. Sumber: Laaksonen, CP Handbook (2018) §17.1–17.2; Halim dkk., CP4 Book 1 (2020) §4.2.9.</p>
<h4>Kesalahan umum</h4>
<p>Saat membangun Condensation Graph, lupa menghapus sisi internal dalam SCC yang sama (comp[u] == comp[v]) hingga menciptakan self-loop pada DAG.</p>
</details>
<details>
<summary><h3>E. Pemodelan 2-SAT dengan Implication Graph & SCC</h3></summary>
<p><strong>Catatan:</strong> Setiap ekspresi logika 2-CNF (seperti 'setidaknya satu dari dua sakelar menyala') dapat diselesaikan eksak dalam linear O(V + E).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan klausa logika boolean menjadi Implication Graph dan tentukan penetapan nilai benar/salah yang valid lewat SCC.</p>
<h4>Poin bahasan</h4>
<ul><li>Bentuk klausa 2-SAT: konjungsi dari klausa (A ∨ B), dengan tiap literal X punya 2 simpul: X (indeks 2i) dan ¬X (indeks 2i + 1)</li><li>Ekuivalensi implikasi: klausa (A ∨ B) setara dengan dua sisi berarah (¬A → B) DAN (¬B → A)</li><li>Syarat satisfiability: solusi ada jika dan hanya jika untuk setiap variabel X, simpul X dan ¬X TIDAK berada pada SCC yang sama</li><li>Penetapan nilai (berbasis urutan topologi Kosaraju): val[X] = (comp[X] &gt; comp[¬X]) — pilih literal yang muncul lebih belakang dalam urutan topologi!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>2-Satisfiability (2-SAT) ialah masalah tentukan apakah ada penugasan nilai benar/salah untuk N variabel boolean yang memenuhi konjungsi klausa ukuran maksimal 2 literal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi syarat lain ke 2-CNF: 'X harus True' = (X ∨ X) ⇔ (¬X → X); 'X == Y' = (¬X ∨ Y) ∧ (X ∨ ¬Y); 'X ≠ Y' = (X ∨ Y) ∧ (¬X ∨ ¬Y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misal 2 variabel x1, x2 dengan klausa (x1 ∨ x2) ∧ (¬x1 ∨ x2) ∧ (¬x2 ∨ ¬x2). Implikasi: ¬x1→x2, ¬x2→x1, x1→x2, ¬x2→¬x1, x2→¬x2. Lintasan x2 → ¬x2 → x1 → x2 membentuk siklus kuat yang memuat x2 dan ¬x2 dalam satu SCC! Karena x2 dan ¬x2 satu SCC, formula TIDAK satisfiable (IMPOSSIBLE). Latihan: Tuliskan sisi-sisi implikasi untuk syarat 'maksimal satu di antara A dan B boleh nilai True'.</p>
<h4>Batas Cakupan</h4>
<p>Khusus 2-SAT (maksimal 2 literal per klausa); 3-SAT bersifat NP-complete.</p>
<h4>Keterkaitan</h4>
<p>Terapkan algoritma SCC Kosaraju/Tarjan dari 15.D langsung. Sumber: Laaksonen, CP Handbook (2018) §17.3; Halim dkk., CP4 Book 1 (2020) §4.2.9.</p>
<h4>Kesalahan umum</h4>
<p>Terbalik arah perbandingan comp[X] &gt; comp[¬X] saat mengekstrak jawaban boolean, hingga memberi penugasan yang melanggar implikasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Graf Lanjutan II: Network Flow (Dinic) & Bipartite Matching</h2></summary>
<p><strong>Catatan:</strong> Di ICPC Regional dan Codeforces Div. 1/2 akhir, mengenali masalah sebagai Max-Flow atau Min-Cut sering kali langsung menyelesaikannya.</p>
<details>
<summary><h3>A. Pemodelan Max-Flow & Teorema Max-Flow Min-Cut</h3></summary>
<p><strong>Catatan:</strong> Nilai aliran maksimum dari Source S ke Sink T tepat sama dengan kapasitas minimum potongan (cut) yang memisahkan S dan T.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami jaringan residu, lintasan peningkat (augmenting path), dan penerapan Teorema Max-Flow Min-Cut pada soal partisi kontes.</p>
<h4>Poin bahasan</h4>
<ul><li>Aturan jaringan aliran: kapasitas c(u, v) ≥ 0, kekekalan aliran di tiap simpul selain S dan T (aliran masuk == aliran keluar)</li><li>Residual graph: setiap sisi (u, v) berkapasitas c memiliki sisi balik (v, u) berkapasitas awal 0 untuk membatalkan aliran (undo)</li><li>Teorema Max-Flow Min-Cut: nilai Max-Flow(S, T) == Min-Cut(S, T)</li><li>Menemukan himpunan sisi Min-Cut: jalankan DFS/BFS pada residual graph dari S; simpul terjangkau = sisi S, tak terjangkau = sisi T</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>s-t Cut ialah partisi himpunan simpul V menjadi (A, B) dengan s ∈ A dan t ∈ B, di mana kapasitas potongannya ialah jumlah kapasitas semua sisi dari A ke B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Max-Flow(s, t) = min_{(A, B)} Σ_{u ∈ A, v ∈ B} c(u, v). Untuk merepresentasikan sisi tak berarah berkapasitas C di flow, pasang dua sisi berarah (u→v, C) dan (v→u, C).</p>
<h4>Contoh &amp; latihan</h4>
<p>Graf dengan S→A (kap 3), S→B (kap 2), A→B (kap 1), A→T (kap 2), B→T (kap 3). Aliran S→A→T (2), S→A→B→T (1), S→B→T (2) memberi total Max-Flow = 5. Potongan minimum {S} vs {A, B, T} berkapasitas 3 + 2 = 5. Keduanya sama persis: 5! Latihan: Dalam jaringan residu setelah Max-Flow selesai, bagaimana cara mencari semua simpul yang masuk ke himpunan A dari Min-Cut?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: konsep dan pemodelan jaringan aliran untuk kompetisi; pembuktian formal di Buku 07 / CLRS §24.</p>
<h4>Keterkaitan</h4>
<p>Menjadi landasan teoretis bagi kode Dinic (16.B) dan pemodelan lanjutan (16.D). Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §24.1–24.2; Kleinberg & Tardos, Algorithm Design (2006) §7.1–7.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan sisi balik (reverse edge) dengan kapasitas awal 0 hingga algoritma terjebak pada aliran sub-optimal lokal.</p>
</details>
<details>
<summary><h3>B. Algoritma Dinic (Level Graph + Blocking Flow) & Kompleksitasnya</h3></summary>
<p><strong>Catatan:</strong> Dinic ialah algoritma Max-Flow standar emas di ICPC/Codeforces: cepat di graf umum dan kencang di graf unit/bipartit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan algoritma Dinic (BFS level graph + DFS blocking flow dengan optimasi pointer ptr[]) dan pahami batas praktisnya.</p>
<h4>Poin bahasan</h4>
<ul><li>Fase 1 (BFS): bangun Level Graph (level[v] = jarak sisi dari S ke v pada sisi residu berkapasitas &gt; 0); berhenti jika T tak terjangkau</li><li>Fase 2 (DFS Blocking Flow): dorong aliran mungkin di sepanjang lintasan di mana level[v] == level[u] + 1</li><li>Optimasi krusial Current-Arc (ptr[u]): simpan indeks sisi terakhir yang dicek di simpul u agar sisi buntu tak pernah dicoba ulang dalam satu fase BFS!</li><li>Kompleksitas: O(V^2 · E) di kasus terburuk umum, namun hanya O(E · √V) pada jaringan bipartit/unit!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Blocking Flow ialah aliran pada Level Graph di mana setiap lintasan dari S ke T yang mematuhi level[v] = level[u] + 1 memuat minimal satu sisi yang sudah jenuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jumlah fase BFS pada Dinic paling banyak V - 1 (karena level[T] selalu naik ketat minimal +1 setiap fase). Dengan Current-Arc ptr[u], satu fase DFS berjalan di O(V · E).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf dengan V = 500 simpul dan E = 5000 sisi berkapasitas hingga 10^9, Ford-Fulkerson bisa memakan 10^9 langkah (TLE), Edmonds-Karp memakan O(V·E^2) ≈ 1,25·10^10 (TLE), sementara Dinic memecahkan Max-Flow dalam &lt; 0,02 detik di C++! Latihan: Apa yang terjadi pada biaya Dinic jika kita lupa mereset array ptr[] sebelum setiap fase DFS dalam satu fase BFS, atau lupa memasukkan optimasi ptr[] sama sekali?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: kode Dinic standar (wajib ada di TRD tim ICPC); algoritma Push-Relabel hanya catatan untuk kasus padat.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan mesin eksekusi cepat untuk Bipartite Matching 16.C dan pemodelan 16.D. Sumber: Laaksonen, CP Handbook (2018) §20.1; Halim dkk., CP4 Book 2 (2020) §4.6.2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mereset array ptr[] ke 0 setelah setiap fase BFS, atau memakai tipe int alih-alih long long untuk kapasitas dan total flow.</p>
</details>
<details>
<summary><h3>C. Maximum Bipartite Matching (Kuhn / Dinic O(E√V)) & Konig's Theorem</h3></summary>
<p><strong>Catatan:</strong> Memakai Dinic pada graf bipartit otomatis memberi biaya Hopcroft-Karp O(E√V) tanpa perlu menghafal algoritma terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecahkan Maximum Bipartite Matching, Minimum Vertex Cover (Teorema König), dan Maximum Independent Set pada graf bipartit.</p>
<h4>Poin bahasan</h4>
<ul><li>Reduksi ke Max-Flow: sambungkan S → L_i (kap 1), L_i → R_j (kap 1), R_j → T (kap 1); Dinic berjalan di O(E√V) (cepat hingga N = 10^5!)</li><li>Algoritma Kuhn (DFS augmenting path): hanya ~15 baris untuk N ≤ 1000, mudah ditulis tanpa template Dinic</li><li>Teorema König (graf bipartit): ukuran Minimum Vertex Cover == ukuran Maximum Matching</li><li>Maximum Independent Set (bipartit): |V| - |Maximum Matching|; serta Minimum Path Cover pada DAG = |V| - |Maximum Matching|!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema König menyatakan bahwa pada graf bipartit mana pun, jumlah minimum simpul yang diperlukan untuk menyentuh setiap sisi (Minimum Vertex Cover) sama persis dengan jumlah sisi maksimum tanpa simpul bersama (Maximum Matching).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk graf bipartit dengan |V| = 10^5 dan |E| = 2·10^5: Dinic O(E√V) ≈ 2·10^5 × 316 ≈ 6·10^7 (kenyataannya jauh lebih cepat, &lt; 0,1 detik).</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberi grid 4×4 berisi rintangan; kita ingin menaruh pion agar tiap baris/kolom yang terpisah tak saling serang. Bangun graf bipartit antara segmen baris (L) dan segmen kolom (R), hubungkan jika bersimpangan pada sel kosong. Jika Dinic memberi Maximum Matching = 5, maka maksimum pion = 5 dan minimum garis untuk menutup semua sel kosong = 5 (Teorema König). Latihan: Bagaimana cara mengubah masalah 'Minimum Disjoint Path Cover' pada DAG ukuran N = 500 menjadi Maximum Bipartite Matching?</p>
<h4>Batas Cakupan</h4>
<p>Khusus graf bipartit; General Graph Matching (Blossom Algorithm) jarang dan di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Terapkan Dinic 16.B dan menghubungkan Teorema Min-Cut 16.A pada graf bipartit. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §25.1–25.2; Laaksonen, CP Handbook (2018) §20.2–20.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai algoritma Kuhn O(V·E) ketika N = 5·10^4 (langsung TLE), padahal Dinic O(E√V) jauh lebih cepat.</p>
</details>
<details>
<summary><h3>D. Variasi Flow Kontes: Kapasitas Simpul, Multi-Source/Sink, & Project Selection</h3></summary>
<p><strong>Catatan:</strong> Keterampilan tersulit pada soal Flow di kontes bukanlah coding Dinic, melainkan mengubah cerita soal menjadi graf aliran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memodelkan kendala kapasitas simpul (vertex splitting), multi-source/sink, serta Project Selection Problem (Minimum Cut Closure) ke Max-Flow.</p>
<h4>Poin bahasan</h4>
<ul><li>Vertex Capacity (simpul v maks dilalui C): pecah simpul v menjadi v_in dan v_out dengan sisi berarah v_in → v_out berkapasitas C</li><li>Multi-Source & Multi-Sink: buat 1 Super-Source S* ke semua sumber (kap ∞ atau batas produksi) dan semua tujuan ke 1 Super-Sink T*</li><li>Project Selection Problem (Closure): proyek berprofit p_i &gt; 0 dihubungkan S → i (kap p_i); proyek berbiaya c_j &lt; 0 dihubungkan j → T (kap |c_j|); prasyarat 'i memerlukan j' dihubungkan i → j (kap ∞)</li><li>Hasil Project Selection: Max_Profit = (Σ p_i positif) - Min_Cut(S, T)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Project Selection (Maximum Weight Closure) ialah masalah memilih himpunan proyek berprofit positif/negatif yang tertutup terhadap relasi ketergantungan prasyarat, yang diselesaikan eksak lewat Min-Cut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sisi prasyarat i → j diberi kapasitas INF (misal 10^18) agar mustahil terpotong oleh Min-Cut, memaksa jika i berada di sisi S (dipilih) maka j juga harus di sisi S.</p>
<h4>Contoh &amp; latihan</h4>
<p>Proyek A (+10) memerlukan Alat X (-4) dan Alat Y (-3); Proyek B (+6) memerlukan Alat Y (-3). Graf: S→A (10), S→B (6); X→T (4), Y→T (3); A→X (INF), A→Y (INF), B→Y (INF). Jumlah profit positif = 16. Min-Cut memotong X→T (4) dan Y→T (3) dengan biaya 7 (memilih A dan B serta membeli X dan Y → untung bersih 16 - 7 = 9, lebih baik daripada tak memilih apa-apa atau memilih B saja = 3). Latihan: Mengapa pada pemodelan Vertex Capacity, semua sisi masuk ke v harus masuk ke v_in dan semua sisi keluar dari v harus keluar dari v_out?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: teknik reduksi pemodelan Max-Flow/Min-Cut kontes; flow dengan batas bawah sisi (lower bound) dicatat sebagai variasi lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Teorema Max-Flow Min-Cut (16.A) dan manfaatkan kode Dinic (16.B). Sumber: Kleinberg & Tardos, Algorithm Design (2006) §7.11; Halim dkk., CP4 Book 2 (2020) §4.6.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai kapasitas INF terlalu kecil (misal 10^9 padahal jumlah profit positif mencapai 10^12) hingga Min-Cut malah memotong sisi prasyarat tak terputuskan.</p>
</details>
<details>
<summary><h3>E. Min-Cost Max-Flow (MCMF) dengan SPFA / Dijkstra Potensial</h3></summary>
<p><strong>Catatan:</strong> Ketika setiap unit aliran memiliki biaya per unit di tiap sisi, kita mencari aliran maksimum dengan total biaya termurah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memahami jaringan residu berbobot biaya (sisi balik berbiaya -cost) serta menjalankan MCMF dengan SPFA atau Johnson's Potentials + Dijkstra.</p>
<h4>Poin bahasan</h4>
<ul><li>Struktur sisi MCMF: (to, rev_idx, cap, flow, cost); sisi balik (reverse edge) memiliki kapasitas awal 0 dan biaya = -cost</li><li>Loop utama: ulangi mencari shortest path berbasis cost dari S ke T pada sisi dengan sisa kapasitas &gt; 0, lalu dorong aliran bottleneck f</li><li>SPFA (Bellman-Ford antrean): mudah ditulis, cepat di graf acak/jarang, namun berisiko O(V·E) per augmentasi pada graf adversarial</li><li>Dijkstra + Potensial Johnson (h[v]): menjaga bobot sisi tetap ≥ 0 setelah augmentasi dengan update h[v] += dist[v] (aman O(F · E log V))</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Min-Cost Max-Flow (MCMF) ialah masalah optimalkan dua tujuan berurutan pada jaringan aliran: mencapai nilai aliran maksimum (atau target K), sambil meminimalkan Σ flow(e) · cost(e).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pada Dijkstra Potensial: bobot sisi tereduksi w'(u, v) = cost(u, v) + h[u] - h[v] ≥ 0. Setelah tiap Dijkstra, perbarui h[v] += dist[v] untuk semua v terjangkau.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tersedia 2 jalur dari S ke T: jalur atas berkapasitas 2 dengan biaya 1/unit; jalur bawah berkapasitas 3 dengan biaya 4/unit. Untuk mengirim target K = 4 unit: iterasi 1 memilih jalur termurah (atas, kirim 2 unit, biaya 2×1 = 2); iterasi 2 memilih jalur bawah (kirim sisa 2 unit, biaya 2×4 = 8). Total biaya minimum = 10. Latihan: Mengapa sisi balik pada MCMF wajib memiliki biaya -cost(u, v)?</p>
<h4>Batas Cakupan</h4>
<p>Untuk ukuran graf kontes standar V ≤ 500–1000; tak membahas Network Simplex.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan semua bahasan Network Flow Bab 16 sebagai algoritma graf berbobot paling umum di ICPC. Sumber: Laaksonen, CP Handbook (2018) §20.4; Halim dkk., CP4 Book 2 (2020) §4.6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Dijkstra langsung pada MCMF tanpa potensial Johnson setelah iterasi pertama (karena sisi balik memiliki biaya negatif!).</p>
</details>
</details>
<details>
<summary><h2>Bab 17: String Kompetitif & Game Theory</h2></summary>
<p><strong>Catatan:</strong> Membandingkan substring di O(1), mencocokkan pola di O(N), dan menaklukkan permainan dua pemain berbasis Nim-Sum.</p>
<details>
<summary><h3>A. Polynomial Rolling Hash & Double Hashing Anti-Hack</h3></summary>
<p><strong>Catatan:</strong> String Hashing membuat pengecekan kesamaan dua substring atau palindrom hanya di O(1) setelah prapemrosesan O(N).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Polynomial Rolling Hash dan Double Hashing (dua pasang base & mod) yang kebal terhadap tabrakan Birthday Paradox dan anti-hash hack.</p>
<h4>Poin bahasan</h4>
<ul><li>Formula prefix hash: H[i] = (H[i-1] · B + s[i]) % M; hash substring [l, r] = (H[r] - H[l-1] · B^(r-l+1)) % M</li><li>Mengapa Single Hash mod 10^9+7 berbahaya di Codeforces: dengan ~10^5 substring, Birthday Paradox (√M ≈ 3,16·10^4) dan tes Thue-Morse mudah memicu tabrakan!</li><li>Solusi aman: Double Hashing dengan dua modulus prima besar berbeda (misal 10^9+7 dan 10^9+9) serta basis B diacak saat runtime dengan steady_clock</li><li>Aplikasi: mencocokkan substring + Binary Search untuk membandingkan urutan leksikografis dua substring di O(log N)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Polynomial Rolling Hash ialah pemetaan string s[0..n-1] menjadi polinomial modulo M di B: Σ s[i] · B^(n-1-i) mod M hingga hash sub-segmen dapat dihitung di O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>hash(l, r) = ((H[r] - H[l - 1] · P[r - l + 1]) % M + M) % M, dengan P[k] = B^k mod M diprakomputasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>String 'abac' dengan pemetaan a=1, b=2, c=3, B=31, M=10^9+7. H[1]=1, H[2]=1·31+2=33, H[3]=33·31+1=1024, H[4]=1024·31+3=31747. Hash 'ba' [2..3] = (1024 - 1·31^2) = 1024 - 961 = 63 (cek langsung: 2·31 + 1 = 63!). Latihan: Mengapa huruf 'a' sebaiknya dipetakan ke 1 (bukan 0) dalam Polynomial Rolling Hash?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: hashing probabilistik cepat untuk kontes; pencocokan deterministik 100% tanpa peluang tabrakan memakai Z/KMP (17.B).</p>
<h4>Keterkaitan</h4>
<p>Memakai normalisasi modulo negatif (4.E) dan basis acak seperti pada 6.C. Sumber: Laaksonen, CP Handbook (2018) §26.3; Halim dkk., CP4 Book 2 (2020) §6.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai Single Hash dengan basis konstan (misal 31 atau 131) mod 2^64 (unsigned long long) yang dapat di-hack deterministik oleh barisan Thue-Morse di Codeforces.</p>
</details>
<details>
<summary><h3>B. Z-Algorithm & KMP Prefix Function (Pencocokan Pola & Periodisitas)</h3></summary>
<p><strong>Catatan:</strong> Dua algoritma pencocokan string linear O(N + M) yang juga mengungkap periode terkecil suatu string.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Z-array dan KMP Prefix Function π[i] mencari semua kemunculan pola, jumlah prefiks-sufiks, dan periode string.</p>
<h4>Poin bahasan</h4>
<ul><li>Z-array z[i]: panjang prefiks terpanjang dari s[i..n-1] yang juga ialah prefiks dari s (dipelihara kotak Z-box [l, r])</li><li>KMP Prefix Function π[i]: panjang proper prefix terpanjang dari s[0..i] yang sekaligus ialah sufiks dari s[0..i]</li><li>Pencocokan pola P di teks T di O(|P| + |T|): bangun string gabungan P + '#' + T, lalu cari posisi dengan z[i] == |P| (atau π[i] == |P|)</li><li>Periode terkecil string panjang N: k = N - π[N-1]; jika N % k == 0 maka k ialah periode ulang eksak terkecil</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Prefix Function (KMP π[i]) dan Z-function (z[i]) ialah tabel struktur diri (self-similarity) berdimensi O(N) yang mencatat tumpang tindih antara prefiks dan sufiks string.</p>
<h4>Rumus &amp; prosedur</h4>
<p>KMP loop: untuk i = 1..n-1: j = pi[i-1]; while (j &gt; 0 && s[i] != s[j]) j = pi[j-1]; if (s[i] == s[j]) j++; pi[i] = j. Total langkah while maksimal 2N.</p>
<h4>Contoh &amp; latihan</h4>
<p>String 'ababab' (N = 6). KMP π = [0, 0, 1, 2, 3, 4]. Panjang periode k = N - π[5] = 6 - 4 = 2. Karena 6 % 2 == 0, string ini tersusun dari pengulangan blok panjang 2 ('ab' diulang 3 kali). Pada Z-algorithm untuk 'aabxaab', z = [0, 1, 0, 0, 3, 1, 0] (z[4] = 3 karena 'aab' cocok di awal). Latihan: Hitung array π dan periode terkecil untuk string 'abcabca'.</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: Z dan KMP pada satu pola; pencocokan banyak pola sekaligus memakai Aho-Corasick (17.C).</p>
<h4>Keterkaitan</h4>
<p>Menyediakan alternatif deterministik O(N) terhadap Rolling Hash 17.A. Sumber: Laaksonen, CP Handbook (2018) §26.4; Cormen dkk., Intro. Algorithms Ed. 4 (2022) §32.4.</p>
<h4>Kesalahan umum</h4>
<p>Memakai karakter pembatas '#' di string gabungan P + '#' + T padahal karakter '#' bisa muncul di input soal (gunakan karakter yang pasti di luar alfabet input).</p>
</details>
<details>
<summary><h3>C. Trie Biner untuk Maximum XOR & Pengenalan Aho-Corasick</h3></summary>
<p><strong>Catatan:</strong> Menyimpan representasi 30-bit bilangan ke Trie Biner menjawab kueri Maximum XOR pair atau subarray di O(30) per bilangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Trie Biner (bitwise dari MSB ke LSB) untuk Maximum XOR serta pahami Failure Link pada Aho-Corasick untuk multi-pattern matching.</p>
<h4>Poin bahasan</h4>
<ul><li>Trie Biner: sisipkan bilangan 30-bit dari bit ke-29 turun ke bit ke-0 (anak 0 dan anak 1)</li><li>Greedy Max XOR(x): pada tiap bit b dari atas ke bawah, selalu pilih cabang (bit_x ^ 1) jika ada & masih punya count &gt; 0; selainnya terpaksa ke cabang bit_x</li><li>Maximum XOR Subarray: gabungkan Prefix XOR (10.A) dengan Trie Biner (masukkan px[0..i-1], cari Max XOR terhadap px[i]) di O(N · 30)</li><li>Aho-Corasick: menyatukan Trie banyak pola dengan Failure Link ala KMP untuk mencocokkan K kamus string terhadap teks panjang M di O(M + Σ|P_i|)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Trie Biner ialah pohon prefiks berderajat 2 yang menyimpan bit-bit bilangan dari Most Significant Bit (MSB) ke Least Significant Bit (LSB) untuk membuat pencarian greedy bit-per-bit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran array Trie untuk N bilangan 30-bit ≤ 30 · N simpul (untuk N = 2·10^5, ~6·10^6 simpul; int nxt[6000005][2] ≈ 48 MB).</p>
<h4>Contoh &amp; latihan</h4>
<p>Himpunan angka 4-bit: {3 (0011), 9 (1001), 5 (0101)}. Untuk mencari angka dengan XOR maksimum terhadap x = 6 (0110): di bit ke-3 (0), kita inginkan 1 → cabang 1 ada (9 = 1001)! Jalur terkunci ke 9, hingga 6 ^ 9 = 15 (1111). Latihan: Berapa ukuran memori array int nxt[MAXN][2] jika N = 10^5 bilangan bertipe 30-bit?</p>
<h4>Batas Cakupan</h4>
<p>Fokus: Trie Biner array statis dan konsep dasar Aho-Corasick; Suffix Automaton dan Suffix Array dicatat sebagai topik lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Memadukan Prefix XOR 10.A dan konsep KMP failure link 17.B. Sumber: Laaksonen, CP Handbook (2018) §26.2; Halim dkk., CP4 Book 2 (2020) §6.6.</p>
<h4>Kesalahan umum</h4>
<p>Menyisipkan bit dari LSB (bit 0) ke MSB (bit 29) pada Trie XOR hingga sifat greedy bit tertinggi gagal total.</p>
</details>
<details>
<summary><h3>D. Game States (Winning/Losing) & Permainan Nim (Nim-Sum)</h3></summary>
<p><strong>Catatan:</strong> Dalam permainan adil (impartial game) dua pemain sempurna, status menang/kalah permainan Nim ditentukan seketika oleh XOR semua tumpukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menganalisis state P (Previous-player win / Kalah) dan state N (Next-player win / Menang) serta terapkan Teorema Bouton (Nim-Sum).</p>
<h4>Poin bahasan</h4>
<ul><li>Definisi state: terminal state tanpa langkah sah ialah Losing (P); state dengan minimal 1 transisi ke P ialah Winning (N); jika semua transisi ke N, maka state itu P</li><li>Permainan Nim: ada K tumpukan batu ukuran a_1, ..., a_K; tiap giliran mengambil ≥ 1 batu dari 1 tumpukan</li><li>Teorema Bouton: Pemain pertama menang jika dan hanya jika Nim-Sum S = a_1 ^ a_2 ^ ... ^ a_K != 0</li><li>Strategi menang saat S != 0: cari tumpukan i berbit tertinggi S menyala (a_i ^ S &lt; a_i), lalu kurangi tumpukan i menjadi a_i ^ S</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Nim-Sum ialah operasi XOR bitwise dari semua ukuran tumpukan pada permainan Nim: S = a_1 ⊕ a_2 ⊕ ... ⊕ a_K.</p>
<h4>Rumus &amp; prosedur</h4>
<p>S = 0 ⇒ Losing state (pemain pertama kalah jika lawan bermain optimal); S ≠ 0 ⇒ Winning state (selalu ada tepat ≥ 1 langkah yang mengembalikan S menjadi 0).</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga tumpukan batu {3, 4, 5}. Hitung Nim-Sum: 3 (011) ^ 4 (100) ^ 5 (101) = 2 (010) ≠ 0 → Pemain pertama MENANG! Untuk membuat Nim-Sum jadi 0, cari tumpukan dengan bit ke-1 menyala: 3 ^ 2 = 1 &lt; 3. Jadi pemain pertama mengambil 2 batu dari tumpukan 3 hingga tersisa {1, 4, 5} (cek: 1 ^ 4 ^ 5 = 0!). Latihan: Pada Misère Nim (pemain yang mengambil batu terakhir KALAH), kapan strategi menangnya berbeda dari Nim biasa?</p>
<h4>Batas Cakupan</h4>
<p>Khusus impartial games; partisan games (seperti catur/Go di mana langkah tiap pemain berbeda) tak memakai Nim-Sum.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar bagi generalisasi Teorema Sprague-Grundy pada 17.E. Sumber: Laaksonen, CP Handbook (2018) §25.1–25.2; Halim dkk., CP4 Book 2 (2020) §5.7.</p>
<h4>Kesalahan umum</h4>
<p>Salah terapkan aturan Nim biasa pada Misère Nim saat semua tumpukan ukuran 1 (di mana paritas jumlah tumpukan justru membalik pemenang).</p>
</details>
<details>
<summary><h3>E. Teorema Sprague-Grundy (Mex & Gabungan Permainan Independen)</h3></summary>
<p><strong>Catatan:</strong> Setiap permainan adil (impartial game) ekuivalen dengan satu tumpukan Nim ukuran g(state) (bilangan Grundy).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung nilai Grundy g(state) memakai fungsi mex dan menggabungkan banyak sub-permainan independen dengan XOR.</p>
<h4>Poin bahasan</h4>
<ul><li>Fungsi mex(S) (Minimum Excluded): integer tak-negatif terkecil (0, 1, 2, ...) tak ada di himpunan S</li><li>Definisi Grundy number: g(state) = mex({ g(next) | state → next }); terminal state memiliki g = 0</li><li>Teorema Sprague-Grundy: permainan gabungan beberapa sub-permainan independen menang bagi pemain pertama jika dan hanya jika XOR semua nilai Grundy-nya != 0</li><li>Trik kontes: hitung nilai g(0..20) dengan brute force DP untuk menemukan pola periodik atau rumus tertutupnya!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Bilangan Grundy (nimber) dari suatu posisi permainan adil ialah mex dari himpunan bilangan Grundy semua posisi lanjut yang dapat dicapai dalam satu langkah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>g(u) = min { k ∈ ℕ_0 : k ∉ { g(v) : (u → v) } }. Status gabungan (u_1, ..., u_m): Menang ⇔ (g(u_1) ⊕ ... ⊕ g(u_m)) ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Permainan mengambil 1, 2, atau 3 batu dari tumpukan ukuran n. g(0)=0, g(1)=mex{0}=1, g(2)=mex{0,1}=2, g(3)=mex{0,1,2}=3, g(4)=mex{1,2,3}=0, g(5)=mex{2,3,0}=1. Terlihat pola g(n) = n % 4! Jika ada 2 tumpukan terpisah ukuran 5 dan 6: g(5)=1, g(6)=2 → 1 ^ 2 = 3 ≠ 0 (Pemain pertama menang). Latihan: Hitung g(0..6) untuk permainan di mana pemain hanya boleh mengambil 1 atau 3 batu.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk permainan berakhir pasti (DAG tanpa siklus); permainan yang mengizinkan seri/siklus tak hingga memerlukan analisis retrograd.</p>
<h4>Keterkaitan</h4>
<p>Menyamaratakan Nim 17.D ke semua permainan adil dan manfaatkan DP DAG dari Buku 24. Sumber: Laaksonen, CP Handbook (2018) §25.3; Halim dkk., CP4 Book 2 (2020) §5.7.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa saat satu langkah membelah 1 tumpukan menjadi 2 sub-tumpukan independen (misal Grundy's Game), nilai Grundy cabang itu ialah g(a) ^ g(b), bukan penjumlahan.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Topik Spesialis Kontes: SQRT, Mo's, Constructive, & Interactive</h2></summary>
<p><strong>Catatan:</strong> Kumpulan teknik khusus Codeforces Div. 1/2 dan ICPC untuk menaklukkan soal non-standar tak cocok dengan pola klasik.</p>
<details>
<summary><h3>A. SQRT Decomposition: Pemecahan Blok √N & Algoritma Heavy-Light</h3></summary>
<p><strong>Catatan:</strong> Ketika operasi rentang terlalu rumit untuk Segment Tree (atau derajat simpul terlalu bervariasi), membagi menjadi blok √N sering langsung AC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan SQRT Decomposition pada array serta memisahkan kasus Heavy (&gt; √M) vs Light (≤ √M) pada graf, string, dan batch update.</p>
<h4>Poin bahasan</h4>
<ul><li>Blok Array B ≈ √N: tiap blok menyimpan ringkasan (sum, min, atau vector terurut); update O(1) atau O(√N), query O(√N)</li><li>Batch Rebuilding: simpan hingga B ≈ √Q update terbaru di buffer O(1); saat query gabungkan struktur utama + buffer; rebuild tiap B update di O(N)</li><li>Heavy-Light Trick (Graf/String): di graf dengan M sisi, simpul berderajat &gt; √(2M) (Heavy) jumlah paling banyak √(2M)! Tangani Heavy terpisah, iterasi Light langsung</li><li>Aplikasi String: jumlah total panjang string unik dalam kamus ukuran Σ|S| ≤ 10^5 memiliki paling banyak √(2·10^5) ≈ 447 panjang string berbeda!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>SQRT Decomposition (Heavy-Light Splitting) ialah teknik menyeimbangkan dua metode berlawanan dengan ambang batas B ≈ √N hingga biaya terburuk kedua sisi sama-sama O(N√N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Optimasi ukuran blok: jika biaya blok penuh B dan jumlah blok N/B dengan biaya kueri/update tiap t_1, t_2, pilih B = √(N · t_2 / t_1) untuk meminimalkan waktu total.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada graf N = 10^5, M = 10^5, kita ingin hitung jumlah segitiga (a-b-c) atau memperbarui tetangga dinamis. Tetapkan ambang B = 450. Simpul Heavy (deg &gt; 450) maksimal ada 2·10^5 / 450 ≈ 444 buah! Saat update simpul Light, perbarui semua tetangganya (≤ 450 langkah); saat update simpul Heavy, cukup catat lazy di dirinya sendiri, dan saat query baca dari ≤ 444 tetangga Heavy. Total O((N+Q)√M). Latihan: Berapa batas maksimum jumlah bilangan berbeda dalam suatu himpunan integer positif yang jumlah semua elemennya tak melebihi 200.000?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: SQRT array dan Heavy-Light Splitting; Mo's Algorithm dibahas terpisah pada 18.B.</p>
<h4>Keterkaitan</h4>
<p>Menjadi alternatif fleksibel dari Segment Tree (Bab 12) dan dasar pemahaman Mo's Algorithm (18.B). Sumber: Laaksonen, CP Handbook (2018) §27.1–27.2; Halim dkk., CP4 Book 2 (2020) §8.6.</p>
<h4>Kesalahan umum</h4>
<p>Memilih ukuran blok B = 10 pada N = 10^5 (membuat jumlah blok N/B = 10^4 terlalu banyak) atau menaruh pembagian modulo / B dalam loop terdalam alih-alih menyimpan block_id[i].</p>
</details>
<details>
<summary><h3>B. Mo's Algorithm (Offline Sorting & Trik Zig-Zag Anti-TLE)</h3></summary>
<p><strong>Catatan:</strong> Menjawab Q = 10^5 kueri frekuensi/unik pada rentang [L, R] statis di O((N + Q)√N) hanya dengan fungsi add(idx) dan remove(idx).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan Mo's Algorithm dengan pengurutan blok √N serta optimasi zig-zag (paritas blok) agar lolos batas waktu ketat.</p>
<h4>Poin bahasan</h4>
<ul><li>Syarat Mo's Algorithm: tiada pembaruan nilai elemen (offline), serta kita bisa memperbarui jawaban saat menggeser ujung L atau R ±1 di O(1)</li><li>Pengurutan Query: blok_l = q.l / B (dengan B ≈ N / √Q); jika blok_l sama, urutkan q.r menaik untuk blok genap dan MENURUN untuk blok ganjil (zig-zag!)</li><li>Total perpindahan pointer: pointer R bergerak maksimal B kali per blok → total O((N/B)·N) = O(N√Q); pointer L bergerak maksimal B per query → O(Q·B)</li><li>Urutan 4 loop while saat menggeser [curL, curR] ke [L, R]: selalu perlebar rentang dulu (curL--, curR++) baru persempit (curL++, curR--) agar curL ≤ curR + 1 terjaga!</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Mo's Algorithm ialah algoritma offline berbasis SQRT Decomposition yang mengurutkan semua kueri rentang [L_i, R_i] untuk meminimalkan total jarak geser kedua pointer ujung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ukuran blok optimal B = max(1, (int)(N / sqrt(Q))). Total langkah geser add/remove ≈ 2 · N · √Q (untuk N = Q = 10^5, ~6,3·10^7 operasi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Menghitung Σ c_v^2 · v (Codeforces 86D Powerful Array) pada Q = 2·10^5 sub-array [L, R] (N = 2·10^5, v ≤ 10^6), dengan c_v ialah frekuensi nilai v di [L, R]. Pakai B = 450, array cnt[1000001], dan ans = 0 (long long). Pada add(i) untuk v = a[i]: ans += (2LL * cnt[v] + 1) * v; cnt[v]++; sedangkan pada remove(i): cnt[v]--; ans -= (2LL * cnt[v] + 1) * v; (karena (c+1)^2 - c^2 = 2c + 1). Dengan pengurutan zig-zag, pointer R tak melompat balik setiap ganti blok, memangkas waktu ~2× lipat. Latihan: Apa bug yang terjadi jika kita menuliskan loop while (curL &lt; L) remove(curL++); SEBELUM memperlebar curR saat kondisi awal curL = 0, curR = -1?</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk kueri offline statis; variasi Mo's with Updates O(N^(5/3)) dan Mo's on Trees (memakai Euler Tour) dicatat sebagai perluasan.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan SQRT 18.A dengan custom comparator 6.D dan teknik pengukuran waktu 5.E. Sumber: Laaksonen, CP Handbook (2018) §27.3; Halim dkk., CP4 Book 2 (2020) §8.6.</p>
<h4>Kesalahan umum</h4>
<p>Menaruh std::map atau std::set dalam fungsi add()/remove() hingga biaya membengkak menjadi O((N+Q)√N log N) yang langsung TLE.</p>
</details>
<details>
<summary><h3>C. Teknik Constructive Problems: Paritas, Invarian, & Kasus Kecil</h3></summary>
<p><strong>Catatan:</strong> Soal Codeforces modern menyukai tipe Constructive ('bangun salah satu array/graf yang memenuhi syarat, atau cetak -1').</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memecahkan soal Constructive memakai analisis syarat perlu (paritas/invarian), pembangunan dari kasus kecil N = 2, 3, 4, dan pola blok berulang.</p>
<h4>Poin bahasan</h4>
<ul><li>Langkah 1 (Cek Mustahil / -1): temukan invarian atau batas ekstrem (paritas jumlah, jumlah derajat genap pada graf, selisih maks/min)</li><li>Langkah 2 (Eksperimen N kecil): tulis semua jawaban valid untuk N = 1, 2, 3, 4, 5 dengan tangan atau skrip brute force untuk melihat pola</li><li>Pola klasik: pengisian selang-seling (ganjil dulu lalu genap), konstruksi matriks/graf simetris, atau mengurangi masalah ukuran N menjadi N - 2 / N - 4</li><li>Selalu uji solusi konstruktif memakai checker otomatis (4.D) terhadap semua N kecil karena jawaban sah tak tunggal</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Constructive Problem ialah soal kompetisi yang meminta peserta membangun satu objek diskret konkret (permutasi, matriks, graf, barisan) yang memenuhi sekumpulan kendala alih-alih hanya mencetak satu angka jawaban.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Invarian paritas umum: jika setiap operasi mengubah dua elemen ±1, maka jumlah total array mod 2 selalu tetap (konstan) selama operasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Susun permutasi panjang N (N ≤ 10^5) hingga selisih mutlak dua elemen bersebelahan selalu ≥ 2. Eksperimen: N=1→[1]; N=2,3→mustahil (-1); N=4→[2,4,1,3] (selisih 2,3,2!). Pola umum: cetak semua bilangan genap 2, 4, 6, ... lalu semua ganjil 1, 3, 5, ...! Untuk N ≥ 4, batas sambungan genap-terbesar ke 1 selalu ≥ 4 - 1 = 3 ≥ 2. Latihan: Tentukan syarat perlu dan cukup agar graf berderajat d_1, ..., d_n mungkin dibangun tanpa self-loop/multi-edge (Handshake Lemma & batas awal).</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: strategi heuristik dan pola konstruksi kontes; tiada satu algoritma tunggal yang mencakup semua soal konstruktif.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan brute force 7.A dan checker stress test 4.D untuk menemukan pola. Sumber: Halim dkk., CP4 Book 1 (2020) §1.6; Laaksonen, Guide to CP (2017) §1.3.</p>
<h4>Kesalahan umum</h4>
<p>Langsung menyerah saat menemukan soal Constructive tanpa mencoba menuliskan semua kemungkinan N = 3, 4, 5 di kertas atau dengan program kecil.</p>
</details>
<details>
<summary><h3>D. Protokol Soal Interactive & Adaptive Judge (Flush & Query Limit)</h3></summary>
<p><strong>Catatan:</strong> Pada soal interaktif, program berkomunikasi dua arah dengan hakim daring melalui stdin/stdout, dan kegagalan flush langsung berujung Idleness Limit Exceeded.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menulis solusi soal interaktif bebas deadlock dengan pembersihan buffer (flush), penanganan kesalahan -1, dan penghormatan batas query terhadap Adaptive Judge.</p>
<h4>Poin bahasan</h4>
<ul><li>Aturan wajib Flush: gunakan cout &lt;&lt; "? " &lt;&lt; x &lt;&lt; endl; atau cout &lt;&lt; '\n' &lt;&lt; flush; setelah SETIAP query sebelum membaca jawaban cin &gt;&gt; resp</li><li>JANGAN pernah memanggil cin.tie(nullptr) jika lupa flush manual, dan wajib cek if (resp == -1) exit(0); agar langsung berhenti saat query tak valid (mendapat WA jelas alih-alih TLE)</li><li>Penggunaan ulang query (Binary Search / Bitwise Query): hitung anggaran query dengan tepat (misal N = 1000 → ⌈log2 1000⌉ = 10 query)</li><li>Adaptive Judge: hakim dapat mengubah jawaban rahasia dinamis selama masih konsisten dengan riwayat query tadi (hindari asumsi input tetap kecuali dijamin non-adaptive)</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Interactive Problem ialah format soal di mana program peserta bertukar pertanyaan dan jawaban bertahap dengan program grader selama runtime berlangsung dalam batas jumlah pertanyaan Q_max.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menebak angka rahasia di [1, N] dengan perbandingan '&lt;' atau '≥': Binary Search memakai tepat ⌈log2(N)⌉ pertanyaan, yang tetap optimal bahkan melawan Adaptive Judge.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tebak angka tersembunyi x ∈ [1, 10^6] dalam maksimal 20 query '? y' (jawaban '&lt;' atau '≥'). Dengan Binary Search lo = 1, hi = 10^6, setiap iterasi mengirim cout &lt;&lt; "? " &lt;&lt; mid &lt;&lt; endl; dan langsung membaca string s; cin &gt;&gt; s;. Karena 2^20 = 1.048.576 &gt; 10^6, loop berhenti paling banyak dalam 20 langkah lalu mencetak cout &lt;&lt; "! " &lt;&lt; ans &lt;&lt; endl;. Latihan: Mengapa solusi yang lupa menambahkan endl atau flush pada soal interaktif selalu berakhir dengan verdict Idleness Limit Exceeded (ILE) atau TLE?</p>
<h4>Batas Cakupan</h4>
<p>Cakupan: protokol I/O interaktif di Codeforces dan ICPC; teknik pengujian lokal dengan named pipe / interactor Python dicatat.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan pengecualian aturan '\n' vs endl dari 2.A dan memadukan Binary Search 8.A. Sumber: Halim dkk., CP4 Book 2 (2020) §8.1; Laaksonen, Guide to CP (2017) §4.3.</p>
<h4>Kesalahan umum</h4>
<p>Memakai '\n' tanpa cout.flush() pada soal interaktif hingga pertanyaan tertahan di buffer dan program saling menunggu selamanya dengan grader (ILE).</p>
</details>
<details>
<summary><h3>E. Peta Persiapan Lanjutan: Convex Hull Trick, HLD, & FFT/NTT</h3></summary>
<p><strong>Catatan:</strong> Setelah menguasai Bab 1–18, tiga teknik tingkat Grandmaster/ICPC World Finals ini membuka pintu ke soal-soal tersulit.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali kapan dan mengapa masalah lanjutan memerlukan Convex Hull Trick (CHT/Li Chao), Heavy-Light Decomposition (HLD), atau Fast Fourier/Number Theoretic Transform (FFT/NTT).</p>
<h4>Poin bahasan</h4>
<ul><li>Convex Hull Trick (CHT) & Li Chao Tree: optimalkan DP transisi dp[i] = min_{j &lt; i} (m_j · x_i + c_j) dari O(N^2) menjadi O(N log N) atau O(N)</li><li>Heavy-Light Decomposition (HLD): memecah pohon menjadi O(log N) rantai berat agar kueri & pembaruan lintasan sembarang (u, v) dapat dijalankan dengan 1 Segment Tree di O(log^2 N)</li><li>FFT & NTT (mod 998244353): mengalikan dua polinomial berderajat N (konvolusi c_k = Σ a_i · b_{k-i}) di O(N log N) alih-alih O(N^2)</li><li>Peta kelanjutan belajar: gunakan CSES Problem Set, Codeforces Edu, dan AtCoder Library (ACL) untuk melatih kode lanjut bertahap</li></ul>
<h4>Definisi &amp; notasi</h4>
<p>Konvolusi polinomial via FFT/NTT ialah transformasi diskret dari representasi koefisien ke evaluasi titik dan sebaliknya hitung semua hasil penjumlahan indeks i + j = k di O(N log N).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kompleksitas: CHT/Li Chao = O(N log N); HLD + SegTree = O(log^2 N) per kueri lintasan (atau O(log N) dengan trik); FFT/NTT = O(N log N) untuk derajat N ≤ 5·10^5.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diketahui dua himpunan angka A, B ⊆ [0, 10^5], tentukan semua nilai jumlah yang mungkin a + b. Dengan merepresentasikan himpunan sebagai polinomial P_A(x) = Σ x^a dan P_B(x) = Σ x^b, koefisien ke-k dari P_A(x) · P_B(x) tepat menyatakan banyak cara membentuk jumlah k. Memakai NTT (mod 998244353), konvolusi untuk 10^5 elemen selesai dalam ~0,05 detik dibanding 10^10 operasi loop biasa! Latihan: Mengapa modulus 998244353 = 119 × 2^23 + 1 sering dipilih oleh pembuat soal Codeforces/AtCoder dibanding 10^9 + 7 ketika soal memerlukan NTT?</p>
<h4>Batas Cakupan</h4>
<p>Sebagai peta penutup dan referensi arah lanjutan di luar cakupan buku; kode penuh CHT/HLD/NTT disiapkan di tahap lanjut.</p>
<h4>Keterkaitan</h4>
<p>Menutup semua rangkaian Buku 25 dan merangkum jembatan menuju topik elit kompetisi pemrograman. Sumber: Cormen dkk., Intro. Algorithms Ed. 4 (2022) §30.1–30.2; Halim dkk., CP4 Book 2 (2020) §8.4 & §8.7.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba memaksakan HLD untuk soal yang sebenarnya hanya memerlukan Euler Tour (15.C) atau Binary Lifting (15.B) yang jauh lebih singkat ditulis.</p>
</details>
</details>
