<h1>Otomata: DFA, NFA, dan Regex</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> Otomata (DFA, NFA, epsilon-NFA, equivalence, regex hingga DFA); aplikasi (compiler lexical analysis, pattern matching). TIDAK membahas CFG (dibahas di Buku 13).</p>

<details>
<summary><h2>Bab 1: Fondasi Bahasa Formal, Alfabet, dan Posisi Otomata Berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka tentang alfabet, string, bahasa formal, hierarki Chomsky pada aras Tipe-3, dan batas Buku 12 terhadap Buku 13–15.</p>
<details>
<summary><h3>A. Alfabet (Σ), String (w), String Kosong (ε), dan Panjang String</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan satuan dasar bahasa formal dan otomata berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan alfabet Σ, simbol, string w, string kosong ε, serta menghitung Σ^k dan Σ*.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alfabet adalah himpunan berhingga tak kosong dari simbol abstrak (Σ ≠ ∅).</li>
<li>String berhingga, panjang |w|, prefiks, sufiks, dan substring.</li>
<li>String kosong ε (|ε| = 0) berbeda dari bahasa kosong ∅ (|∅| = 0).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Introduction to Automata Theory, Languages, and Computation, Ed. 3, ISBN 978-0321455369) Bab 1 §1.5; Sipser (2012, Introduction to the Theory of Computation, Ed. 3, ISBN 978-1133187790) Bab 0 §0.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alfabet Σ ialah himpunan berhingga tak kosong (misalnya Σ = {0, 1}). String w atas Σ adalah barisan berhingga simbol Σ dengan panjang |w|. String kosong ε panjangnya 0; Σ^k ialah himpunan string sepanjang k, Σ* = ⋃_{k≥0} Σ^k, dan Σ^+ = ⋃_{k≥1} Σ^k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan Σ = {a₁, a₂, ..., a_m}, dengan m = |Σ|. 2) Banyak string sepanjang k: |Σ^k| = m^k. 3) Σ⁰ = {ε}, sehingga |Σ⁰| = 1. 4) Banyak string berpanjang ≤ n: ∑_{k=0}^n m^k = (m^{n+1} − 1)/(m − 1), untuk m ≥ 2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Σ = {0, 1} (m = 2): Σ⁰ = {ε} (1 string), Σ¹ = {0, 1} (2 string), Σ² = {00, 01, 10, 11} (4 string), dan Σ³ memiliki 2³ = 8 string. Total string berpanjang ≤ 3 ialah 1 + 2 + 4 + 8 = 15. Latihan: Untuk Σ = {a, b, c}, hitung |Σ⁴| dan jumlah string berpanjang ≤ 4 (kunci: 81 dan 121).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada string berhingga; string tak berhingga (ω-string dan otomata Büchi) di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat notasi Bab 1–18 Buku 12 dan Rumpun Teori Komputasi (Buku 13–15).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan {ε} (bahasa berisi satu string kosong) dengan ∅ (bahasa tanpa string).</p>
</details>
<details>
<summary><h3>B. Operasi Bahasa Formal: Konkatenasi, Pembalikan, dan Kleene Star</h3></summary>
<p><strong>Catatan:</strong> Membahas operasi aljabar pada himpunan string sebelum mesin pengenalnya dibangun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung gabungan, irisan, komplemen, konkatenasi L₁L₂, pembalikan L^R, dan Kleene star L* pada bahasa berhingga maupun tak berhingga.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bahasa L atas Σ adalah himpunan bagian L ⊆ Σ*.</li>
<li>Konkatenasi L₁L₂ = {xy | x ∈ L₁, y ∈ L₂} tidak selalu komutatif.</li>
<li>Kleene star L* = ⋃_{i≥0} L^i dan penutupan positif L^+ = ⋃_{i≥1} L^i.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 1 §1.5 &amp; Bab 3 §3.1; Linz (2016, An Introduction to Formal Languages and Automata, Ed. 6, ISBN 978-1284077247) Bab 1 §1.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk L₁, L₂ ⊆ Σ*, konkatenasi L₁L₂ memenuhi |L₁L₂| ≤ |L₁|·|L₂| (sama jika tak ada dekomposisi ganda). Pembalikan w^R membalik urutan simbol, dan L^R = {w^R | w ∈ L}. Pangkat rekursif: L⁰ = {ε} dan L^{i+1} = L^i L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gabungkan pasangan (x, y) ∈ L₁ × L₂ menjadi xy. 2) Hilangkan duplikat jika pasangan berbeda menghasilkan string sama. 3) L∅ = ∅L = ∅, sedangkan ∅* = {ε}. 4) Untuk pembalikan konkatenasi, (xy)^R = y^R x^R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan L₁ = {0, 01} dan L₂ = {1, 10}. Konkatenasinya: 0·1 = 01, 0·10 = 010, 01·1 = 011, 01·10 = 0110, sehingga |L₁L₂| = 4. Jika L₃ = {a, aa} dan L₄ = {a, aa}, L₃L₄ = {aa, aaa, aaaa} berukuran 3 (&lt; 2×2 = 4), sebab 'aaa' terbentuk dari a·aa dan aa·a. Latihan: Tentukan L₁^R dan (L₁L₂)^R untuk L₁, L₂ di atas.</p>
<h4>Batas Cakupan</h4>
<p>Membahas operasi bahasa umum; ketertutupan khusus bahasa reguler dibuktikan dengan konstruksi mesin di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Mendahului bahasa yang diterima DFA (Bab 2) dan ekspresi reguler (Bab 6).</p>
<h4>Kesalahan umum</h4>
<p>Mengira L∅ = L atau L^+ selalu tidak mengandung ε (padahal jika ε ∈ L, maka ε ∈ L^+).</p>
</details>
<details>
<summary><h3>C. Masalah Keputusan (Decision Problems) dan Bahasa sebagai Pengenal</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan persoalan komputasi Ya/Tidak dengan keanggotaan string w ∈ L.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengodekan masalah komputasi sederhana, seperti keterbagian bilangan biner atau validasi token, sebagai bahasa formal L.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masalah keputusan (*decision problem*) menghasilkan Ya/Tidak.</li>
<li>Masalah direpresentasikan sebagai bahasa: instans x dikodekan menjadi w ∈ Σ*, jawaban Ya ↔ w ∈ L.</li>
<li>Pengenal bahasa (*acceptor*) berbeda dari penghitung fungsi (*transducer*).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 1 §1.5; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa L ⊆ Σ* merepresentasikan masalah 'Apakah w ∈ L?'. Mesin pengenal M menerima masukan w ∈ Σ* dan berhenti dengan putusan Terima (*Accept*) atau Tolak (*Reject*); bahasa mesin ialah L(M) = {w ∈ Σ* | M menerima w}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih alfabet masukan Σ untuk mengodekan instans. 2) Tetapkan penyandian kanonik (misalnya biner MSB-first tanpa nol di depan atau mengizinkan leading zero). 3) Rumuskan syarat w ∈ L secara matematis. 4) Uji kasus batas seperti ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>Masalah 'Apakah bilangan bulat tak-negatif biner n habis dibagi 3?' dikodekan atas Σ = {0, 1} sebagai L_div3 = {w ∈ {0, 1}+ | val₂(w) ≡ 0 (mod 3)}. String '110' (6₁₀) ∈ L_div3 karena 6 mod 3 = 0, sedangkan '101' (5₁₀) ∉ L_div3. Latihan: Kodekan masalah 'Apakah jumlah angka 1 genap?' dan uji '01101' (kunci: 3 buah angka 1 → Tolak).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada masalah keputusan yang dapat dikenali dengan memori berhingga O(1); masalah tak terputuskan (*undecidable*) dibahas di Buku 14.</p>
<h4>Keterkaitan</h4>
<p>Landasan perancangan DFA di Bab 2 dan sifat keputusan di Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menetapkan konvensi penyandian ε atau nol di depan (misalnya apakah ε bernilai 0 atau tidak valid).</p>
</details>
<details>
<summary><h3>D. Hierarki Chomsky dan Posisi Bahasa Reguler terhadap Buku 13–15</h3></summary>
<p><strong>Catatan:</strong> Memetakan bahasa reguler (Tipe-3) terhadap bahasa bebas konteks (Tipe-2) dan bahasa rekursif/RE (Tipe-0/1).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menempatkan bahasa reguler dalam Hierarki Chomsky dan membedakan kemampuan memorinya dari PDA dan Mesin Turing.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Empat aras Hierarki Chomsky: Reguler (Tipe-3) ⊂ Bebas Konteks (Tipe-2) ⊂ Peka Konteks (Tipe-1) ⊂ Rekursif Enumerable (Tipe-0).</li>
<li>Memori tiap kelas: Otomata Berhingga (O(1)), PDA (1 tumpukan), Mesin Turing (pita tak terbatas).</li>
<li>Contoh pemisah: (01)* reguler, {0^n 1^n} bebas konteks non-reguler, {0^n 1^n 2^n} peka konteks.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1–3; Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 1 §1.3 &amp; Bab 11.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kelas bahasa reguler REG ialah kelas terkecil yang bermakna dalam Hierarki Chomsky: setiap bahasa berhingga pasti reguler, dan setiap bahasa reguler pasti bebas konteks (REG ⊂ CFL ⊂ CSL ⊂ RE). Semua inklusi ini sejati (*proper subset*).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa apakah pengenalan cukup memakai status (*state*) berhingga tanpa penghitung tak terbatas. 2) Jika perlu mencocokkan dua bagian sepanjang n sebarang (seperti a^n b^n), bahasa keluar dari REG menuju CFL (Buku 13). 3) Jika perlu menyeimbangkan tiga bagian atau melakukan komputasi umum, masuk ke Buku 14–15.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bandingkan tiga bahasa atas {0, 1, 2}: L₁ = {w | jumlah 0 mod 2 = 0} ∈ REG (butuh 2 state); L₂ = {0^n 1^n | n ≥ 0} ∈ CFL \ REG (butuh stack tak terbatas); L₃ = {0^n 1^n 2^n | n ≥ 0} ∈ CSL \ CFL. Latihan: Klasifikasikan L₄ = {0^n 1^m | 0 ≤ n, m ≤ 5} (kunci: berhingga, sehingga ∈ REG!).</p>
<h4>Batas Cakupan</h4>
<p>Memperkenalkan posisi REG; tata bahasa bebas konteks dan parsing LL/LR dibahas di Buku 13, Mesin Turing di Buku 14, dan NP-Completeness di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menetapkan batas cakupan Buku 12 terhadap Buku 13–15.</p>
<h4>Kesalahan umum</h4>
<p>Mengira bahasa yang definisinya memuat pangkat n (seperti {0^n 1^m | n, m ≥ 0} atau himpunan berhingga) otomatis non-reguler.</p>
</details>
<details>
<summary><h3>E. Peta Jalan Buku 12: Dari Model Teoretis hingga Lexer dan Mesin Regex</h3></summary>
<p><strong>Catatan:</strong> Menguraikan alur 18 bab Buku 12 dari fondasi DFA/NFA hingga aplikasi kompilator dan keamanan perangkat lunak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan hubungan model mesin (DFA, NFA, ε-NFA), ekspresi reguler, teori batas (Pumping/Myhill–Nerode), dan aplikasi nyata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur Teori Mesin (Bab 2–5): DFA → NFA → ε-NFA → Ekuivalensi Rabin–Scott.</li>
<li>Alur Ekspresi &amp; Aljabar (Bab 6–10): Regex → Thompson NFA → GNFA → Pohon Sintaks/Brzozowski → Tata Bahasa Reguler.</li>
<li>Alur Sifat &amp; Batas (Bab 11–15): Ketertutupan → Pumping Lemma → Myhill–Nerode → Minimisasi Hopcroft → Moore/Mealy.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2–4; Aho, Lam, Sethi &amp; Ullman (2006, Compilers: Principles, Techniques, and Tools, Ed. 2, ISBN 978-0321486813) Bab 3 §3.1 &amp; §3.6–3.9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Kleene (1956) dan Rabin–Scott (1959) menyatakan DFA, NFA, ε-NFA, ekspresi reguler, dan tata bahasa reguler mendefinisikan kelas bahasa yang sama persis (REG), tetapi berbeda dalam trade-off ukuran ruang state dan waktu simulasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih NFA/Regex untuk spesifikasi manusia yang ringkas (ukuran O(|R|)). 2) Konversi ke DFA minimal untuk pemindaian O(1) per karakter (lexer/firewall). 3) Simulasikan NFA Thompson paralel dalam O(n·m) untuk menghindari ledakan state 2^m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pola pencari karakter '1' pada posisi ke-k dari belakang membutuhkan NFA berukuran k + 1 state, tetapi DFA minimalnya 2^k state: untuk k = 20, NFA butuh 21 state, sedangkan DFA menjadi 2²⁰ = 1.048.576 state! Latihan: Hitung selisih jumlah state NFA vs DFA minimal untuk k = 10 (kunci: 11 vs 1.024 state).</p>
<h4>Batas Cakupan</h4>
<p>Peta navigasi Buku 12; implementasi parser CFG dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 1 dengan bagian utama buku (Bab 2–18).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap konversi NFA ke DFA selalu cepat dan hemat memori untuk semua ukuran pola.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Deterministic Finite Automaton (DFA): Model Formal dan Eksekusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi DFA sebagai 5-tupel, fungsi transisi pada string, state perangkap, dan teknik perancangan DFA.</p>
<details>
<summary><h3>A. Tupel Formal 5-Komponen DFA: (Q, Σ, δ, q₀, F)</h3></summary>
<p><strong>Catatan:</strong> Menetapkan definisi matematis Deterministic Finite Automaton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan dan memverifikasi lima komponen DFA serta memeriksa determinisme dan totalitas δ.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lima komponen DFA: himpunan state berhingga Q, alfabet masukan Σ, fungsi transisi total δ: Q × Σ → Q, state awal q₀ ∈ Q, dan state terima F ⊆ Q.</li>
<li>Deterministik berarti setiap state q dan simbol a ∈ Σ memiliki tepat satu state tujuan δ(q, a).</li>
<li>Representasi visual: diagram transisi berpana berlabel dan lingkaran ganda; alternatifnya tabel transisi.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.1 (Definisi 1.5); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.2.1–2.2.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>DFA adalah 5-tupel M = (Q, Σ, δ, q₀, F), dengan Q dan Σ berhingga, Q ≠ ∅, Σ ≠ ∅, δ: Q × Σ → Q fungsi total, q₀ ∈ Q, dan F ⊆ Q. Tabel transisi memiliki tepat |Q| × |Σ| entri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Daftarkan Q dan Σ. 2) Definisikan tabel δ berukuran |Q| × |Σ| tanpa sel kosong. 3) Tandai satu q₀ ∈ Q. 4) Tetapkan F ⊆ Q (F = ∅ atau F = Q diperbolehkan).</p>
<h4>Contoh &amp; latihan</h4>
<p>DFA M₁ dengan Q = {q₀, q₁}, Σ = {0, 1}, F = {q₁}, serta δ(q₀, 0)=q₀, δ(q₀, 1)=q₁, δ(q₁, 0)=q₀, δ(q₁, 1)=q₁ memiliki tabel 2 × 2 = 4 entri dan menerima semua string berakhiran '1'. Latihan: Jika |Q| = 6 dan |Σ| = 3, berapa transisi keluar yang harus didefinisikan pada DFA lengkap? (kunci: 18 transisi).</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas DFA deterministik lengkap; transisi bercabang dan transisi-ε dibahas di Bab 3 dan Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Menerjemahkan konsep pengenal bahasa (Bab 1.C) menjadi mesin formal pertama.</p>
<h4>Kesalahan umum</h4>
<p>Menggambar dua panah keluar dari state dengan simbol sama atau lupa menggambar transisi untuk simbol tertentu.</p>
</details>
<details>
<summary><h3>B. Fungsi Transisi Diperluas (δ*) dan Pembuktian Induktif</h3></summary>
<p><strong>Catatan:</strong> Memperluas transisi dari satu simbol ke string sebarang melalui definisi rekursif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung δ*(q, w) dan membuktikan sifat komposisi δ*(q, xy) = δ*(δ*(q, x), y) dengan induksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Basis string kosong: δ*(q, ε) = q.</li>
<li>Langkah rekursif (cara Hopcroft): δ*(q, xa) = δ(δ*(q, x), a), untuk x ∈ Σ* dan a ∈ Σ.</li>
<li>Bukti kesetaraan pemecahan string sebarang: δ*(q, xy) = δ*(δ*(q, x), y).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.2.4; Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 2 §2.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi transisi diperluas δ*: Q × Σ* → Q memetakan state awal dan string masukan ke state setelah seluruh simbol dibaca dari kiri ke kanan. Untuk string kosong, mesin tidak bergerak: δ*(q, ε) = q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk w = a₁a₂...a_n, mulai dari q₀. 2) Evaluasi s₀ = q₀, lalu s_i = δ(s_{i-1}, a_i) untuk i = 1..n. 3) Buktikan δ*(q, xy) = δ*(δ*(q, x), y) dengan induksi pada |y| ≥ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada DFA M₁ (Subbab A), untuk w = '101': δ*(q₀, ε) = q₀, δ*(q₀, 1) = δ(q₀, 1) = q₁, δ*(q₀, 10) = δ(q₁, 0) = q₀, δ*(q₀, 101) = δ(q₀, 1) = q₁ ∈ F. Jika x = '10' dan y = '1', maka δ*(δ*(q₀, 10), 1) = δ*(q₀, 1) = q₁. Latihan: Buktikan δ*(q, aw) = δ*(δ(q, a), w) dengan induksi pada |w|.</p>
<h4>Batas Cakupan</h4>
<p>Hanya berlaku untuk transisi deterministik bernilai tunggal; perluasan ke himpunan state NFA dibahas di Bab 3.B.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pembuktian kebenaran L(M) dan ekuivalensi NFA–DFA di Bab 5.D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira δ*(q, ε) menghasilkan state terima atau membaca string dari kanan ke kiri.</p>
</details>
<details>
<summary><h3>C. Bahasa yang Diterima L(M) dan Kasus Batas (F = ∅, q₀ ∈ F)</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan L(M) secara formal dan menganalisis kasus batas himpunan terima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan L(M) dari diagram/tabel DFA dan memprediksi penerimaan string kosong ε.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi L(M) = {w ∈ Σ* | δ*(q₀, w) ∈ F}.</li>
<li>ε ∈ L(M) jika dan hanya jika q₀ ∈ F.</li>
<li>Kasus batas: F = ∅ menghasilkan L(M) = ∅; jika semua state dalam F (tanpa jalan keluar), L(M) = Σ*.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.1; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.2.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa DFA M = (Q, Σ, δ, q₀, F) adalah himpunan string yang membawa mesin dari q₀ ke state F: L(M) = {w ∈ Σ* | δ*(q₀, w) ∈ F}. Komplemen diperoleh dengan mengganti F menjadi Q \ F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa q₀ ∈ F untuk menentukan ε ∈ L(M). 2) Telusuri siklus dan jalur dari q₀ ke F untuk merumuskan pola string. 3) Untuk membuktikan L(M) = L, tunjukkan bahwa setiap w ∈ L diterima dan setiap w ∉ L berakhir di Q \ F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan DFA M₂ memiliki Q = {q₀, q₁}, Σ = {0, 1}, F = {q₀} (lingkaran ganda di state awal), dan setiap transisi membalik state: δ(q₀, a)=q₁, δ(q₁, a)=q₀ untuk semua a ∈ {0, 1}. Maka ε ∈ L(M₂) (panjang 0 genap), '01' → q₀ ∈ F, dan L(M₂) = {w ∈ {0,1}* | |w| genap}. Latihan: Tentukan L(M₂') jika F diubah menjadi Q \ F = {q₁}.</p>
<h4>Batas Cakupan</h4>
<p>Komplemen langsung F → Q \ F hanya sah pada DFA lengkap, bukan NFA (lihat Bab 11.A).</p>
<h4>Keterkaitan</h4>
<p>Menjadi tolok ukur kebenaran perancangan DFA pada Subbab D–E.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa ε saat menentukan apakah q₀ harus masuk F.</p>
</details>
<details>
<summary><h3>D. State Perangkap (Trap/Dead State) dan Kelengkapan Tabel Transisi</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan peran state penolak permanen dalam memenuhi totalitas δ pada DFA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menambahkan trap state agar DFA deterministik lengkap tanpa mengubah L(M).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Trap state (dead state) adalah state non-terima q_dead ∉ F dengan δ(q_dead, a) = q_dead untuk semua a ∈ Σ.</li>
<li>Diagram ringkas kadang menyembunyikan trap state; state ini perlu ditulis eksplisit, misalnya saat menghitung komplemen.</li>
<li>Dampak melupakan trap state saat membalik F menjadi Q \ F.</li>
<li>Rujukan: Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 2 §2.1; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.2.2 &amp; Bab 4 §4.2.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Trap state q_dead adalah state bukan-terima dengan semua transisi keluar kembali ke dirinya (self-loop untuk setiap a ∈ Σ). Setelah masuk q_dead, string pasti ditolak, apa pun sisa simbolnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa setiap pasangan (q, a) ∈ Q × Σ pada diagram DFA parsial. 2) Arahkan setiap δ(q, a) yang belum terdefinisi ke state baru q_dead ∉ F. 3) Tambahkan δ(q_dead, a) = q_dead untuk semua a ∈ Σ. 4) Lakukan komplemen F_komp = (Q ∪ {q_dead}) \ F jika diperlukan.</p>
<h4>Contoh &amp; latihan</h4>
<p>DFA untuk L = {01} atas Σ = {0, 1} memerlukan jalur q₀ —0→ q₁ —1→ q₂ (F = {q₂}). Tanpa trap state, ada 5 transisi tak terdefinisi: δ(q₀,1), δ(q₁,0), δ(q₂,0), δ(q₂,1), plus loop di q_dead. Dengan q_dead, DFA lengkap memiliki 4 state dan 4 × 2 = 8 transisi; komplemennya L̄ = Σ* \ {01} dengan F̄ = {q₀, q₁, q_dead}. Latihan: Bangun DFA lengkap untuk L = {aa, ab} atas {a, b}.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kelengkapan DFA; trap state tidak dihapus dari DFA formal, kecuali saat optimasi tabel lexer (Bab 16).</p>
<h4>Keterkaitan</h4>
<p>Krusial sebelum konstruksi komplemen dan produk DFA di Bab 11.A serta minimisasi di Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Membalik F menjadi Q \ F pada diagram DFA tanpa trap state eksplisit sehingga komplemen salah.</p>
</details>
<details>
<summary><h3>E. Teknik Perancangan DFA: Substring, Penghitungan Modulo, dan Divisibilitas</h3></summary>
<p><strong>Catatan:</strong> Melatih perancangan DFA dengan memaknai state sebagai memori sisa atau kemajuan pola.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang DFA optimal dengan menafsirkan state sebagai invarian informasi minimum yang perlu diingat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Metode invarian state: petakan setiap state ke sisa pembagian (modulo m) atau panjang prefiks pola yang cocok.</li>
<li>Desain DFA untuk divisibilitas biner oleh m dengan aturan pergeseran bit: nilai_baru = (2·r + bit) mod m.</li>
<li>Desain DFA untuk pencarian substring tertentu (misalnya memuat '010') dan penghitung kemunculan simbol mod k.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.1 (Contoh 1.7–1.13); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.2.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena memori DFA berhingga, setiap state q ∈ Q merepresentasikan kelas ekuivalensi riwayat masukan yang relevan bagi masa depan. Untuk divisibilitas biner oleh m, Q = {r₀, r₁, ..., r_{m-1}} menyimpan sisa bagi r ∈ {0, ..., m−1}, dengan transisi δ(r_i, b) = r_{(2i + b) mod m}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi informasi minimum yang membedakan dua prefiks. 2) Untuk divisibilitas m, buat m state dan hitung δ(r_i, b) = (2i + b) mod m. 3) Untuk substring w sepanjang k, buat k + 1 state q₀..q_k (q_k state terima dengan self-loop untuk semua simbol) dan tentukan transisi mundur berdasarkan prefiks terpanjang yang masih cocok.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk DFA pembagi 5 biner (m = 5, F = {r₀}): δ(r₀,0)=r₀, δ(r₀,1)=r₁, δ(r₁,0)=r₂, δ(r₁,1)=r₃, δ(r₂,0)=r₄, δ(r₂,1)=r₀, δ(r₃,0)=r₁, δ(r₃,1)=r₂, δ(r₄,0)=r₃, δ(r₄,1)=r₄. Uji string '1010' (10₁₀): r₀ —1→ r₁ —0→ r₂ —1→ r₀ —0→ r₀ ∈ F (habis dibagi 5). Latihan: Rancang DFA 4 state yang menerima string biner yang memuat substring '101'.</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pola yang memerlukan memori berhingga; pola perbandingan jumlah tak terbatas (seperti jumlah 0 = jumlah 1) tidak dapat dirancang dengan DFA (Bab 12).</p>
<h4>Keterkaitan</h4>
<p>Membangun intuisi invarian state sebelum Teorema Myhill–Nerode (Bab 13) dan perbandingan kemudahan desain NFA (Bab 3).</p>
<h4>Kesalahan umum</h4>
<p>Mengembalikan state ke q₀ secara naif saat substring tidak cocok, padahal sebagian akhiran yang dibaca bisa menjadi awal pola baru.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Nondeterministic Finite Automaton (NFA) dan Non-Determinisme</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model NFA, komputasi bercabang, perluasan fungsi transisi pada himpunan state, dan keunggulan ringkasnya dibanding DFA.</p>
<details>
<summary><h3>A. Intuisi Komputasi Paralel dan Tupel Formal NFA (Q, Σ, δ, q₀, F)</h3></summary>
<p><strong>Catatan:</strong> Mengenalkan non-determinisme sebagai penebakan jalur benar atau percabangan komputasi paralel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan kodomain transisi NFA δ: Q × Σ → P(Q) dari DFA dan menafsirkan kriteria penerimaan eksistensial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kodomain DFA adalah satu state Q, sedangkan NFA memetakan ke himpunan kuasa P(Q) = 2^Q.</li>
<li>Tiga sudut pandang non-determinisme: percabangan paralel (*cloning*), penebakan orakel yang beruntung, dan pohon komputasi.</li>
<li>NFA menerima w jika ADA PALING TIDAK SATU jalur komputasi berakhir di F.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.2 (Definisi 1.37); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.3.1–2.3.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>NFA (tanpa transisi-ε) adalah 5-tupel N = (Q, Σ, δ, q₀, F), dengan fungsi transisi δ: Q × Σ → P(Q). Nilai δ(q, a) dapat berupa himpunan kosong ∅ (cabang mati), satu state {p}, atau banyak state {p₁, p₂, ...}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan 5-tupel N; setiap sel tabel δ(q, a) harus berupa himpunan bagian Q (termasuk ∅). 2) Uji string w dengan melacak semua jalur paralel dari q₀. 3) Terima jika irisan himpunan state akhir dengan F tidak kosong.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan NFA N₁ memiliki Q = {q₀, q₁, q₂}, Σ = {0, 1}, F = {q₂}, dengan δ(q₀, 0) = {q₀}, δ(q₀, 1) = {q₀, q₁}, δ(q₁, 0) = {q₂}, δ(q₁, 1) = ∅, dan δ(q₂, 0) = δ(q₂, 1) = ∅. Saat membaca '10' dari q₀: cabang 1 tetap di q₀ lalu ke q₀ (tolak); cabang 2 ke q₁ lalu ke q₂ ∈ F (terima!). Jadi '10' diterima. Latihan: Tentukan L(N₁) dan uji apakah '101' diterima (kunci: ditolak karena di q₂ tidak ada transisi untuk '1').</p>
<h4>Batas Cakupan</h4>
<p>Bab ini membahas NFA tanpa transisi-ε; transisi-ε dibahas di Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Membangun fondasi dari Bab 2 (DFA) menuju fleksibilitas pola sebelum ekuivalensi di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira NFA menolak string jika satu cabang mati (δ = ∅) atau berakhir di luar F; cukup ada satu cabang lain mencapai F.</p>
</details>
<details>
<summary><h3>B. Fungsi Transisi Diperluas (δ*) pada Himpunan Bagian State</h3></summary>
<p><strong>Catatan:</strong> Merumuskan pelacakan state aktif NFA secara matematis dengan operasi gabungan himpunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengevaluasi δ*(q₀, w) dan mendefinisikan bahasa L(N) tanpa menggambar seluruh pohon cabang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Basis induksi: δ*(q, ε) = {q}.</li>
<li>Langkah rekursif: jika δ*(q, x) = P ⊆ Q, maka δ*(q, xa) = ⋃_{p ∈ P} δ(p, a).</li>
<li>Definisi bahasa NFA: L(N) = {w ∈ Σ* | δ*(q₀, w) ∩ F ≠ ∅}.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.3.3–2.3.4; Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 2 §2.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dari DFA yang menghasilkan satu state, δ*(q, w) pada NFA menghasilkan himpunan bagian P ⊆ Q berisi semua state yang dapat dicapai dari q setelah membaca w. String w diterima jika dan hanya jika δ*(q₀, w) ∩ F ≠ ∅.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Inisialisasi himpunan aktif S₀ = {q₀}. 2) Untuk setiap simbol a_i dalam w = a₁a₂...a_n, hitung S_i = ⋃_{p ∈ S_{i-1}} δ(p, a_i). 3) Jika S_i = ∅, semua jalur mati dan langkah berikutnya menghasilkan ∅. 4) Setelah simbol terakhir, periksa apakah S_n ∩ F ≠ ∅.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada NFA N₁ (Subbab A) dengan masukan w = '0110': S₀ = {q₀}; baca '0' → S₁ = δ(q₀, 0) = {q₀}; baca '1' → S₂ = δ(q₀, 1) = {q₀, q₁}; baca '1' → S₃ = δ(q₀, 1) ∪ δ(q₁, 1) = {q₀, q₁} ∪ ∅ = {q₀, q₁}; baca '0' → S₄ = δ(q₀, 0) ∪ δ(q₁, 0) = {q₀, q₂}. Karena {q₀, q₂} ∩ {q₂} = {q₂} ≠ ∅, string '0110' diterima! Latihan: Lacak S₀..S₄ untuk masukan '0101'.</p>
<h4>Batas Cakupan</h4>
<p>Khusus NFA tanpa transisi-ε; perluasan δ* dengan ε-closure dibahas di Bab 4.C.</p>
<h4>Keterkaitan</h4>
<p>Rumus S_i = ⋃_{p ∈ S_{i-1}} δ(p, a_i) menjadi inti algoritma konstruksi himpunan bagian (Bab 5.B) dan simulasi NFA (Bab 17.D).</p>
<h4>Kesalahan umum</h4>
<p>Lupa menggabungkan hasil transisi dari SEMUA state dalam S_{i-1} saat menghitung S_i.</p>
</details>
<details>
<summary><h3>C. Desain NFA Ringkas untuk Pola Akhiran dan Pencarian Banyak Kata Kunci</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan non-determinisme untuk merancang pengenal pola yang lebih mudah dan ringkas dibanding DFA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang NFA untuk pola akhiran dan gabungan kata kunci tanpa memikirkan transisi mundur parsial seperti pada DFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola klasik 'mulai tebak kapan akhiran dimulai': self-loop penuh di q₀ untuk semua Σ, lalu rantai linier pola target.</li>
<li>Pencarian beberapa kata kunci sekaligus (misal {'web', 'ebay'}) melalui cabang paralel dari q₀.</li>
<li>NFA lebih jelas daripada DFA untuk pola bercabang atau tumpang tindih.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.4 (*Text Search*); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk mencari himpunan kata kunci W = {w₁, ..., w_k} di mana saja dalam teks atas Σ, NFA memasang self-loop δ(q₀, a) ⊇ {q₀} untuk semua a ∈ Σ, lalu satu jalur linier sepanjang |w_i| untuk setiap kata kunci w_i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat state awal q₀ dengan transisi kembali ke q₀ untuk setiap simbol di Σ. 2) Untuk setiap kata kunci w_i = c₁...c_m, tambahkan jalur q₀ —c₁→ p_{i,1} —c₂→ ... —c_m→ p_{i,m} ∈ F. 3) (Opsional) Jika kemunculan dicari di mana saja, termasuk sebelum akhir teks, beri self-loop semua simbol di p_{i,m}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk mengenali string atas {a..z} yang memuat 'web' atau 'ebay': q₀ memiliki self-loop untuk seluruh 26 huruf; cabang 1: q₀ —w→ q₁ —e→ q₂ —b→ q₃ ∈ F (self-loop {a..z}); cabang 2: q₀ —e→ q₄ —b→ q₅ —a→ q₆ —y→ q₇ ∈ F (self-loop {a..z}). Total hanya 1 + 3 + 4 = 8 state, tanpa menghitung transisi mundur saat membaca 'weweb' atau 'webay'! Latihan: Rancang NFA 5 state untuk string biner yang diakhiri '010' atau '11'.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada desain NFA untuk pencarian teks sederhana; konstruksi otomata pencocokan multi-pola deterministik Aho-Corasick dibahas sekilas di Bab 17.A.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan alasan praktis pemrogram menulis spesifikasi sebagai NFA/Regex (Bab 6–7), lalu mesin mengompilasinya ke DFA (Bab 5).</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan self-loop semua simbol di state terima jika pola boleh muncul sebagai substring di tengah string, bukan hanya sebagai akhiran.</p>
</details>
<details>
<summary><h3>D. Pohon Komputasi NFA dan Kompleksitas Simulasi Langsung</h3></summary>
<p><strong>Catatan:</strong> Menganalisis dua cara mengeksekusi NFA: penelusuran DFS (*backtracking*) dan pelacakan himpunan state (*BFS/simulation*).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan biaya eksponensial backtracking naif dengan biaya polinomial simulasi himpunan state aktif O(|w|·|Q|²).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pohon komputasi NFA berakar di q₀, berkedalaman |w|, dengan jumlah daun hingga |Q|^{|w|}.</li>
<li>Bahaya *backtracking* naif (DFS tanpa memo) pada pola dengan banyak cabang mati.</li>
<li>Simulasi NFA (Thompson/himpunan aktif) menjaga larik/bitset state berukuran |Q| pada tiap karakter masukan.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.2; Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.7 (Algoritma 3.22).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika NFA dengan m = |Q| state memiliki derajat cabang rata-rata b ≥ 2, pohon komputasi untuk string panjang n dapat memiliki hingga b^n jalur. Namun, jumlah state berbeda pada satu langkah dibatasi m; pelacakan himpunan aktif S_i membuang jalur duplikat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat dua himpunan (atau bit-vector) S_cur dan S_next berkapasitas m. 2) Set S_cur = {q₀}. 3) Untuk setiap karakter c dalam w (sebanyak n langkah): kosongkan S_next; untuk setiap q ∈ S_cur, masukkan semua p ∈ δ(q, c) ke S_next; tukar S_cur ← S_next. 4) Kompleksitas waktu kasus terburuk: O(n · m²) (atau O(n · |δ|) dengan daftar ketetanggaan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada NFA bermutu 5 state (m = 5) dengan rata-rata 2 cabang keluar dan string sepanjang n = 30: pohon komputasi mentah memiliki hingga 2³⁰ = 1.073.741.824 jalur, sedangkan simulasi himpunan aktif hanya melakukan paling banyak 30 × 25 = 750 operasi transisi! Latihan: Hitung batas atas langkah simulasi himpunan aktif untuk m = 20 dan n = 1.000 jika setiap state punya maks 3 transisi keluar.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada simulasi NFA tanpa transisi-ε; simulasi lengkap dengan ε-closure dan perbandingan mesin regex nyata dibahas di Bab 7.E dan Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan menuju masalah ReDoS pada mesin regex backtracking di Bab 17.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira simulasi NFA selalu membutuhkan waktu eksponensial jika belum dikonversi ke DFA.</p>
</details>
<details>
<summary><h3>E. Kasus Batas NFA vs DFA: Ledakan State 2^n untuk Simbol ke-n dari Belakang</h3></summary>
<p><strong>Catatan:</strong> Membuktikan secara konstruktif bahwa NFA dapat lebih ringkas secara eksponensial daripada DFA untuk bahasa yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan batas bawah 2^k state pada DFA untuk bahasa L_k = {w ∈ {0,1}* | simbol ke-k dari belakang adalah 1}.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konstruksi NFA untuk L_k hanya memerlukan k + 1 state.</li>
<li>Bukti batas bawah 2^k state untuk DFA mana pun (prinsip sarang merpati pada 2^k string panjang k).</li>
<li>Implikasi praktis: tidak semua pola kecil aman dikompilasi penuh menjadi DFA statis.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.3.6 (*A Bad Case for the Subset Construction*); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa L_k = {w ∈ {0, 1}* | simbol ke-k dari belakang adalah 1} dikenali NFA dengan tepat k + 1 state. Sebaliknya, setiap DFA D yang mengenali L_k memerlukan paling sedikit 2^k state.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil semua 2^k string biner berpanjang k. 2) Ambil sembarang dua string berbeda u ≠ v; keduanya berbeda pada posisi j (1 ≤ j ≤ k) dari kiri. 3) Tambahkan akhiran z = 0^{j-1}: posisi ke-k dari belakang pada uz dan vz tepat merupakan posisi ke-j dari kiri pada u dan v! 4) Karena u[j] ≠ v[j], satu diterima dan satu ditolak; menurut prinsip sarang merpati, δ*(q₀, u) ≠ δ*(q₀, v), sehingga |Q_D| ≥ 2^k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk k = 3 (L₃: simbol ke-3 dari belakang adalah 1): NFA butuh 3 + 1 = 4 state. Ambil u = '100' dan v = '000' (berbeda di posisi j = 1). Tambahkan z = 0^{1-1} = ε: '100' ∈ L₃, sedangkan '000' ∉ L₃. Ambil u' = '010' dan v' = '000' (berbeda di j = 2), tambah z = '0': '0100' ∈ L₃, '0000' ∉ L₃. Semua 2³ = 8 string panjang 3 harus berakhir di 8 state DFA berbeda! Latihan: Tunjukkan string pemisah z untuk u = '1010' dan v = '1000' pada L₄.</p>
<h4>Batas Cakupan</h4>
<p>Membahas batas ukuran DFA vs NFA; formulasi umum jumlah state minimum melalui kelas ekuivalensi dibahas di Bab 13 (Teorema Myhill–Nerode).</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pembaca menghadapi kasus terburuk konstruksi himpunan bagian pada Bab 5.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira DFA minimal selalu lebih kecil atau sebanding ukurannya dengan NFA asal.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: ε-NFA (Transisi Epsilon) dan Penutupan Epsilon (ε-closure)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ε-NFA, algoritma ε-closure, dan eliminasi transisi-ε menjadi NFA murni.</p>
<details>
<summary><h3>A. Definisi Formal ε-NFA dan Transisi Tanpa Konsumsi Masukan</h3></summary>
<p><strong>Catatan:</strong> Memperluas NFA agar dapat berpindah state tanpa membaca masukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan 5-tupel ε-NFA dengan domain fungsi transisi Q × (Σ ∪ {ε}) dan memahami transisi spontan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tupel formal ε-NFA: E = (Q, Σ, δ, q₀, F), dengan δ: Q × (Σ ∪ {ε}) → P(Q).</li>
<li>Bedakan ε yang bukan anggota alfabet masukan Σ dengan label transisi ε.</li>
<li>Transisi-ε berperan sebagai lem modular untuk menggabungkan sub-otomata.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.5.1–2.5.2; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ε-NFA adalah 5-tupel E = (Q, Σ, δ, q₀, F), dengan ε ∉ Σ dan fungsi transisi δ: Q × (Σ ∪ {ε}) → P(Q). Jika p ∈ δ(q, ε), mesin dapat berpindah dari q ke p tanpa mengonsumsi masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan ε ∉ Σ agar tidak rancu dengan simbol masukan. 2) Tambahkan kolom ε pada tabel transisi. 3) Transisi-ε tiap state membentuk graf berarah yang dapat memiliki siklus-ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>ε-NFA E₁ mengenali bilangan desimal bertanda ('+', '-', atau tanpa tanda) yang diikuti ≥ 1 digit: q₀ —'+','−',ε→ q₁ —0..9→ q₂ (F={q₂}), dengan self-loop 0..9 di q₂. Tanpa '+’ atau '−', cabang ε melompat dari q₀ ke q₁. Latihan: Gambarkan tabel transisi lengkap E₁ untuk Σ = {'+', '−', 'd'} (d = digit).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi ε-NFA; konstruksi otomatis regex dengan transisi-ε dibahas di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan NFA (Bab 3) dengan komposisi modular sistem dan konstruksi Thompson (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ε sebagai karakter masukan atau melarang siklus transisi-ε. Siklus-ε sah dan ditangani oleh ε-closure.</p>
</details>
<details>
<summary><h3>B. Algoritma Komputasi ε-closure(q) dan ε-closure(S)</h3></summary>
<p><strong>Catatan:</strong> Menelusuri graf untuk menemukan semua state yang terjangkau melalui nol atau lebih transisi-ε.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung ε-closure(q) dan ε-closure(S) secara sistematis dengan BFS/DFS berbasis tumpukan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi induktif: q ∈ ε-closure(q); jika p ∈ ε-closure(q) dan r ∈ δ(p, ε), maka r ∈ ε-closure(q).</li>
<li>Untuk himpunan state: ε-closure(S) = ⋃_{q ∈ S} ε-closure(q).</li>
<li>Algoritma tumpukan/antrean (BFS/DFS) memakai `visited` untuk menangani siklus-ε dalam waktu O(|Q| + |E_ε|).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.5.3; Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.7 (Algoritma 3.20).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>ε-closure(q) adalah himpunan state yang dapat dicapai dari q melalui nol atau lebih panah ε. Karena nol langkah diperbolehkan, q selalu menjadi anggota ε-closure(q).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Inisialisasi `T = S` dan dorong semua elemen S ke tumpukan. 2) Selama tumpukan tidak kosong, keluarkan state t. 3) Untuk setiap u ∈ δ(t, ε), jika u ∉ T, tambahkan u ke T dan dorong ke tumpukan. 4) Kembalikan T.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan transisi-ε: δ(q₀, ε)={q₁, q₂}, δ(q₁, ε)={q₃}, δ(q₂, ε)={q₁}, dan δ(q₃, ε)={q₀} (mengandung siklus!). Mulai dari q₀: T = {q₀}; pop q₀ → tambah q₁, q₂; pop q₂ → q₁ sudah di T; pop q₁ → tambah q₃; pop q₃ → q₀ sudah di T. Hasil: ε-closure(q₀) = {q₀, q₁, q₂, q₃}. Latihan: Hitung ε-closure({q₁}) jika panah q₃ → q₀ dihapus (kunci: {q₁, q₃}).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada algoritma graf transisi-ε; penerapannya untuk konversi ke DFA dibahas di Bab 5.C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi subrutin fungsi transisi diperluas (Subbab C) dan Subset Construction (Bab 5).</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyertakan state asal q dalam ε-closure(q) atau tidak mencatat state yang dikunjungi sehingga terjebak pada siklus-ε.</p>
</details>
<details>
<summary><h3>C. Fungsi Transisi Diperluas (δ*) dengan ε-closure dan Bahasa L(E)</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan eksekusi string pada ε-NFA dengan ε-closure di setiap langkah pembacaan simbol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung δ*(q₀, w) pada ε-NFA dan menentukan apakah w ∈ L(E).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Basis induksi: δ*(q, ε) = ε-closure(q), berbeda dari NFA murni yang hanya {q}.</li>
<li>Langkah induksi untuk string xa: jika P = δ*(q, x), maka R = ⋃_{p ∈ P} δ(p, a), dan δ*(q, xa) = ε-closure(R).</li>
<li>Bahasa yang diterima: L(E) = {w ∈ Σ* | δ*(q₀, w) ∩ F ≠ ∅}.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.5.4; Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 2 §2.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada ε-NFA, mesin dapat mengikuti jalur-ε sebelum simbol pertama, di antara simbol, atau setelah simbol terakhir. Maka δ*(q₀, ε) = ε-closure(q₀); setelah membaca simbol a dari himpunan state P, hasilnya ditutup kembali dengan ε-closure.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung S₀ = ε-closure(q₀). 2) Untuk setiap a_i dalam w = a₁...a_n, hitung R_i = ⋃_{p ∈ S_{i-1}} δ(p, a_i), lalu S_i = ε-closure(R_i). 3) Terima w jika S_n ∩ F ≠ ∅.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan E₂ memiliki δ(q₀, ε)={q₁}, δ(q₁, 0)={q₁}, δ(q₁, ε)={q₂}, δ(q₂, 1)={q₂}, F={q₂}. Untuk w = '0': S₀ = ε-closure(q₀) = {q₀, q₁, q₂}. Baca '0': R₁ = δ(q₀,0)∪δ(q₁,0)∪δ(q₂,0) = {q₁}. Tutup kembali: S₁ = ε-closure({q₁}) = {q₁, q₂}. Karena {q₁, q₂} ∩ {q₂} ≠ ∅, '0' diterima! Latihan: Lacak S₀ dan S₁ untuk masukan '1' dan '10'.</p>
<h4>Batas Cakupan</h4>
<p>Membahas semantik eksekusi ε-NFA; optimasi bitset dan simulasi mesin regex dibahas di Bab 7.E dan Bab 17.D.</p>
<h4>Keterkaitan</h4>
<p>Memperluas rumus δ* dari Bab 3.B untuk mendukung transisi-ε.</p>
<h4>Kesalahan umum</h4>
<p>Lupa melakukan ε-closure setelah simbol terakhir a_n, sehingga berhenti di R_n dan melewatkan state terima yang terhubung melalui panah ε.</p>
</details>
<details>
<summary><h3>D. Eliminasi Transisi-ε Langsung Menjadi NFA Murni</h3></summary>
<p><strong>Catatan:</strong> Mengonversi ε-NFA menjadi NFA tanpa transisi-ε dengan jumlah state tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengubah ε-NFA E = (Q, Σ, δ, q₀, F) secara eksak menjadi NFA murni N = (Q, Σ, δ_N, q₀, F_N).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi transisi baru: δ_N(q, a) = ε-closure(⋃_{p ∈ ε-closure(q)} δ(p, a)) untuk setiap q ∈ Q, a ∈ Σ.</li>
<li>Penyesuaian state terima: F_N = F ∪ {q₀} jika ε-closure(q₀) ∩ F ≠ ∅; selain itu F_N = F.</li>
<li>Bukti induksi menunjukkan δ_N*(q₀, w) = δ*(q₀, w) untuk semua string tak kosong |w| ≥ 1.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.5.5 (Teorema 2.22); Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 2 §2.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap ε-NFA dengan m state dapat diubah menjadi NFA murni dengan m state, mengganti lompatan ε+simbol+ε dengan satu transisi simbol δ_N(q, a). Masukkan q₀ ke F_N bila ε ∈ L(E).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung ε-closure(q) untuk setiap q ∈ Q. 2) Untuk setiap q ∈ Q dan a ∈ Σ, hitung R = ⋃_{p ∈ ε-closure(q)} δ(p, a), lalu set δ_N(q, a) = ε-closure(R). 3) Jika ε-closure(q₀) memuat anggota F, set F_N = F ∪ {q₀}; jika tidak, F_N = F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada E₂ (Subbab C), Q={q₀,q₁,q₂}, F={q₂}: ε-closure(q₀)={q₀,q₁,q₂} memuat q₂, maka F_N = {q₀, q₂}. Untuk q₀ dan '0': R = δ(q₀,0)∪δ(q₁,0)∪δ(q₂,0) = {q₁}, sehingga δ_N(q₀, 0) = ε-closure({q₁}) = {q₁, q₂}. Untuk q₀ dan '1': R = {q₂}, sehingga δ_N(q₀, 1) = {q₂}. Latihan: Lengkapi tabel δ_N untuk q₁ dan q₂ pada E₂.</p>
<h4>Batas Cakupan</h4>
<p>Menghasilkan NFA murni, bukan DFA; Subset Construction (Bab 5.C) lebih efisien untuk mengubah ε-NFA langsung menjadi DFA.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan langkah awal ekuivalensi ε-NFA ≡ NFA sebelum ekuivalensi dengan DFA di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memasukkan q₀ ke F_N ketika ε-closure(q₀) ∩ F ≠ ∅, sehingga string kosong ε hilang dari L(N).</p>
</details>
<details>
<summary><h3>E. Komposisi Modular Sistem dengan Transisi-ε</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan cara merakit bahasa kompleks dari blok kecil menggunakan transisi-ε.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun ε-NFA gabungan (L₁ ∪ L₂), konkatenasi (L₁L₂), dan pengulangan (L₁*) dari dua otomata yang ada.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gabungan L₁ ∪ L₂: tambahkan state awal q_new dengan panah ε menuju q₀₁ dan q₀₂.</li>
<li>Konkatenasi L₁L₂: hubungkan tiap state terima f ∈ F₁ dengan panah ε ke q₀₂, lalu hapus status terima F₁.</li>
<li>Penutupan Kleene L₁*: tambahkan state awal q_new ∈ F_new dengan ε → q₀₁, serta panah ε dari F₁ kembali ke q₀₁.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.2 (Teorema 1.45, 1.47, 1.49); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.2.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstruksi modular memakai transisi-ε sebagai sambungan tanpa mengubah sub-mesin. Jika N₁ memiliki m₁ state dan N₂ memiliki m₂ state, gabungan memerlukan m₁ + m₂ + 1 state, konkatenasi m₁ + m₂ state, dan Kleene star m₁ + 1 state.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan Q₁ dan Q₂ saling lepas (ganti nama jika bentrok). 2) Untuk L₁ ∪ L₂: buat q_s dengan δ(q_s, ε) = {q₀₁, q₀₂}, F = F₁ ∪ F₂. 3) Untuk L₁L₂: buat δ(f, ε) ∋ q₀₂ untuk semua f ∈ F₁, set q₀ = q₀₁, F = F₂. 4) Untuk L₁*: buat q_s dengan δ(q_s, ε) = {q₀₁}, δ(f, ε) ∋ q₀₁ untuk semua f ∈ F₁, F = {q_s} ∪ F₁.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan N₁ mengenali 'ab' (3 state) dan N₂ mengenali 'c' (2 state). Gabungan L(N₁) ∪ L(N₂) memiliki 3 + 2 + 1 = 6 state. Untuk L(N₁)*, tambahkan 1 state awal-terima q_s dengan ε ke q₀₁ dan ε dari state akhir N₁ ke q₀₁, sehingga diperoleh 4 state (menerima ε, 'ab', 'abab', ...). Latihan: Mengapa konstruksi L₁* di Sipser wajib menambah q_s baru, bukan cukup menjadikan q₀₁ state terima?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada komposisi berbasis ε-NFA; irisan dan komplemen dengan DFA dibahas di Bab 11.A.</p>
<h4>Keterkaitan</h4>
<p>Menjadi prasyarat pembuktian ketertutupan reguler (Bab 11) dan konstruksi Thompson (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Langsung menjadikan q₀₁ state terima pada konstruksi L₁* tanpa q_s baru. Jika q₀₁ memiliki panah masuk dari dalam N₁, string di luar L₁* bisa diterima.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Ekuivalensi DFA, NFA, dan ε-NFA: Konstruksi Himpunan Bagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan Teorema Rabin–Scott: DFA dan NFA setara daya ekspresinya, melalui Subset Construction dan analisis kompleksitasnya.</p>
<details>
<summary><h3>A. Teorema Rabin–Scott (1959) dan Makna Ekuivalensi Kekuatan Ekspresi</h3></summary>
<p><strong>Catatan:</strong> Teorema fundamental: non-determinisme tidak menambah kelas bahasa yang dikenali otomata berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan Teorema Rabin–Scott dan implikasinya terhadap daya komputasi DFA vs NFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema Rabin–Scott (1959): Untuk setiap NFA N, ada DFA D dengan L(D) = L(N).</li>
<li>Arah sebaliknya trivial: setiap DFA adalah NFA khusus dengan |δ(q, a)| = 1.</li>
<li>Makna teoretis: non-determinisme hanya mempercepat atau memperkecil representasi, bukan memperluas kelas bahasa REG.</li>
<li>Rujukan: Rabin &amp; Scott (1959, Finite Automata and Their Decision Problems, IBM J. Res. Dev. 3(2):114–125) Teorema 11; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.2 (Teorema 1.39).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin M₁ dan M₂ ekuivalen jika L(M₁) = L(M₂). Teorema Rabin–Scott membuktikan setiap NFA N dengan m state dapat disimulasikan DFA D dengan paling banyak 2^m state (subset Q_N), sehingga kelas bahasa NFA dan DFA sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pasangkan satu state DFA D dengan himpunan state aktif S ⊆ Q_N. 2) Definisikan δ_D(S, a) = ⋃_{p ∈ S} δ_N(p, a). 3) Tetapkan F_D = {S ⊆ Q_N | S ∩ F_N ≠ ∅}. 4) Buktikan L(D) = L(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika NFA N memiliki |Q_N| = 4, batas atas state DFA hasil konversi 2⁴ = 16 (termasuk ∅ sebagai trap state). Untuk pola biasa, sering hanya 4–7 state terjangkau dari q₀_D = {q₀}. Latihan: Berapa batas atas state DFA untuk NFA 6 state (kunci: 64 state)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas ekuivalensi pada otomata berhingga; pada Pushdown Automaton (Buku 13), NPDA dan DPDA TIDAK ekuivalen!</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 3–4 (NFA/ε-NFA) dengan konversi konkret di Subbab B–C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ekuivalensi NFA ≡ DFA berlaku untuk semua model mesin, termasuk Pushdown Automaton (Buku 13).</p>
</details>
<details>
<summary><h3>B. Algoritma Subset Construction dengan Eksplorasi Reachable States</h3></summary>
<p><strong>Catatan:</strong> Subset Construction secara malas (*lazy/on-the-fly*) hanya membangun state terjangkau.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi NFA murni N menjadi DFA D secara manual atau terprogram, hanya untuk himpunan state terjangkau.</p>
<h4>Poin bahasan</h4>
<ul>
<li>State DFA direpresentasikan sebagai Q_D ⊆ P(Q_N), dimulai dari D = {q₀}.</li>
<li>Eksplorasi BFS/antrean (*worklist*) menghindari pembuatan seluruh 2^{|Q_N|} baris tabel.</li>
<li>Himpunan kosong ∅ otomatis ditangani sebagai trap state DFA.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.3.5; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Subset Construction membangun DFA D = (Q_D, Σ, δ_D, {q₀}, F_D) bertahap dari S₀ = {q₀}. Setiap subset baru masuk antrean kerja untuk dihitung transisinya pada setiap a ∈ Σ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Inisialisasi Q_D = {{q₀}}, W = [{q₀}]. 2) Selama W tak kosong, keluarkan S. 3) Untuk setiap a ∈ Σ, hitung T = ⋃_{p ∈ S} δ_N(p, a). 4) Tetapkan δ_D(S, a) = T; jika T ∉ Q_D, tambahkan T ke Q_D dan W. 5) Set F_D = {S ∈ Q_D | S ∩ F_N ≠ ∅}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Konversi NFA N₁ (Bab 3.A: Q={q₀,q₁,q₂}, F={q₂}, δ(q₀,0)={q₀}, δ(q₀,1)={q₀,q₁}, δ(q₁,0)={q₂}, δ(q₁,1)=∅, δ(q₂,*)=∅): Mulai A={q₀}. δ_D(A,0)=A, δ_D(A,1)={q₀,q₁}=B. Dari B: δ_D(B,0)={q₀,q₂}=C, δ_D(B,1)={q₀,q₁}=B. Dari C: δ_D(C,0)={q₀}=A, δ_D(C,1)={q₀,q₁}=B. Hasilnya hanya 3 state {A, B, C} (dari 2³ = 8!), dengan F_D = {C}. Latihan: Jalankan Subset Construction pada NFA untuk string biner berakhiran '11'.</p>
<h4>Batas Cakupan</h4>
<p>Khusus NFA tanpa transisi-ε; konversi ε-NFA langsung dibahas di Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Inti konversi otomatis spesifikasi NFA (Bab 3) menjadi eksekutor deterministik.</p>
<h4>Kesalahan umum</h4>
<p>Membangun seluruh 2^n state meski banyak yang tak terjangkau dari {q₀}, atau melupakan ∅ saat transisi NFA kosong.</p>
</details>
<details>
<summary><h3>C. Subset Construction dari ε-NFA ke DFA (move + ε-closure)</h3></summary>
<p><strong>Catatan:</strong> Operasi `move` dan `ε-closure` mengonversi ε-NFA langsung ke DFA tanpa tahap NFA murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjalankan Algoritma Dstates (Aho et al.) untuk mengubah ε-NFA langsung menjadi DFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>`move(T, a)` = ⋃_{p ∈ T} δ(p, a), untuk T himpunan state dan a ∈ Σ.</li>
<li>State awal DFA: S₀ = ε-closure(q₀).</li>
<li>Transisi DFA: δ_D(T, a) = ε-closure(move(T, a)).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.7.1 (Algoritma 3.20); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.5.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ε-NFA E = (Q, Σ, δ, q₀, F), setiap state DFA berupa himpunan tertutup-ε (*ε-closed set*). State awal S₀ = ε-closure(q₀), transisi δ_D(T, a) = ε-closure(move(T, a)), dan S ∈ F_D jika S ∩ F ≠ ∅.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung S₀ = ε-closure(q₀), masukkan ke Dstates &amp; worklist. 2) Pop T; untuk setiap a ∈ Σ, hitung U = ε-closure(move(T, a)). 3) Jika U ∉ Dstates, tambahkan ke Dstates &amp; worklist. 4) Tetapkan Dtran[T, a] = U. 5) Ulangi hingga worklist kosong.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada ε-NFA E₂ (Bab 4.C: δ(q₀,ε)={q₁}, δ(q₁,0)={q₁}, δ(q₁,ε)={q₂}, δ(q₂,1)={q₂}, F={q₂}): A = ε-closure(q₀) = {q₀, q₁, q₂} ∈ F_D. Dari A: move(A,0)={q₁} → B = ε-closure({q₁}) = {q₁, q₂} ∈ F_D; move(A,1)={q₂} → C = ε-closure({q₂}) = {q₂} ∈ F_D. Dari B: pada '0'→B, pada '1'→C. Dari C: pada '0'→∅=D (trap), pada '1'→C. Hasil: 4 state {A, B, C, D}. Latihan: Mengapa ε-closure tidak perlu dipanggil di tengah `move` sebelum semua simbol habis?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada konversi ε-NFA → DFA; minimisasi state DFA dibahas di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Algoritma standar pembangkit lexer (Bab 16) setelah konstruksi Thompson (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Melupakan `ε-closure(...)` pada `move(T, a)`, atau menghitung `ε-closure(q₀)` sebagai `{q₀}` sehingga state awal lewat ε terlewat.</p>
</details>
<details>
<summary><h3>D. Bukti Kebenaran Induktif Ekuivalensi: L(D) = L(N)</h3></summary>
<p><strong>Catatan:</strong> Bukti matematis bahwa DFA hasil Subset Construction menerima bahasa yang sama dengan NFA asal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun bukti induksi struktural pada panjang string |w| untuk menunjukkan δ_D*({q₀}, w) = δ_N*(q₀, w).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Invarian induksi: untuk setiap w ∈ Σ*, δ_D*({q₀}, w) = δ_N*(q₀, w).</li>
<li>Basis |w| = 0 (w = ε): δ_D*({q₀}, ε) = {q₀} = δ_N*(q₀, ε).</li>
<li>Langkah induksi w = xa: hubungkan δ_D(S, a) = ⋃_{p ∈ S} δ_N(p, a) dengan perluasan δ_N*.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.3.5 (Teorema 2.11); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bukti Subset Construction bertumpu pada kesamaan state tunggal yang dicapai DFA D dan himpunan state aktif NFA N setelah membaca w: δ_D*({q₀}, w) = δ_N*(q₀, w).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Basis (|w| = 0): δ_D*({q₀}, ε) = {q₀} dan δ_N*(q₀, ε) = {q₀}. 2) Hipotesis induksi: anggap δ_D*({q₀}, x) = δ_N*(q₀, x) = S untuk semua x dengan |x| = k. 3) Langkah induksi (w = xa): δ_D*({q₀}, xa) = δ_D(δ_D*({q₀}, x), a) = δ_D(S, a) = ⋃_{p ∈ S} δ_N(p, a) = δ_N*(q₀, xa). 4) Penutup: w ∈ L(D) ↔ δ_D*({q₀}, w) ∈ F_D ↔ δ_N*(q₀, w) ∩ F_N ≠ ∅ ↔ w ∈ L(N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Verifikasi string w = '0110' pada N₁ dan D₁ (Subbab B): pada N₁, S₄ = δ_N*(q₀, '0110') = {q₀, q₂}. Jalur D₁: A({q₀}) —0→ A —1→ B({q₀,q₁}) —1→ B —0→ C({q₀,q₂}). Hasilnya sama: {q₀, q₂} = C ∈ F_D! Latihan: Sesuaikan bukti induksi di atas untuk ε-NFA dengan basis ε-closure(q₀).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada bukti konversi; bukti keunikan DFA minimal dibahas di Bab 14.D.</p>
<h4>Keterkaitan</h4>
<p>Melatih pembuktian formal dengan definisi δ* dari Bab 2.B dan Bab 3.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengklaim L(D) = L(N) karena 'state-nya mirip' tanpa membuktikan invarian δ_D*({q₀}, w) = δ_N*(q₀, w) untuk semua panjang string.</p>
</details>
<details>
<summary><h3>E. Optimasi Implementasi Subset Construction dan Analisis Kasus Terburuk</h3></summary>
<p><strong>Catatan:</strong> Struktur data efisien untuk Subset Construction dan kondisi saat determinisasi perlu dihindari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih representasi himpunan state (bitset/hash) serta menganalisis kompleksitas waktu dan memori kasus terburuk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Representasikan himpunan state dengan bit-vector / integer 64-bit dan tabel hash untuk pengecekan keanggotaan O(1).</li>
<li>Prekomputasi `ε-closure(q)` tiap state q agar `ε-closure(T)` cukup dengan operasi OR bitwise.</li>
<li>Kompleksitas kasus terburuk O(|Σ|·2^{|Q_N|}); gunakan lazy DFA dengan cache transisi saat runtime.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.7; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.3.6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada kompilator/mesin regex, Subset Construction dipercepat dengan bitmask sepanjang |Q_N| untuk setiap T ⊆ Q_N. Jika |Q_D| berpotensi mendekati 2^{|Q_N|}, mesin modern (seperti RE2) memakai *lazy DFA*, menghitung Dtran[T, a] dinamis dan membuang cache saat penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Prekomputasi array `eps[q]` bertipe bitmask untuk setiap q ∈ Q_N. 2) Hitung `ε-closure(S)` dengan bitwise OR atas `eps[q]` untuk semua bit aktif q ∈ S. 3) Simpan Dstates dalam hash map `bitmask → id_state`. 4) Tetapkan batas anggaran state (misal maks 4096 state); jika terlampaui, fallback ke simulasi NFA (Bab 7.E).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan NFA memiliki |Q_N| = 32 state dan |Σ| = 128 ASCII. Satu state DFA hanya 4 byte (uint32 bitmask). Untuk 500 state terjangkau, tabel Dtran berukuran 500 × 128 × 2 byte = 128 KB; pola simetris kasus buruk (Bab 3.E) dengan k = 25 menghasilkan 2²⁵ = 33,5 juta state × 128 = 4,29 miliar entri (&gt; 8 GB RAM!), sehingga lazy DFA atau simulasi NFA mutlak diperlukan. Latihan: Hitung ukuran memori tabel transisi (byte per entri 2 byte) untuk |Q_D| = 1.000 dan |Σ| = 256.</p>
<h4>Batas Cakupan</h4>
<p>Membahas efisiensi konversi offline/lazy; kompresi tabel default-next dibahas di Bab 16.E.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan batas teoretis Bab 3.E dengan rekayasa mesin regex di Bab 17.D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap konversi NFA → DFA pasti muat di memori hanya karena NFA awal kecil.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Ekspresi Reguler (Regex): Sintaks, Semantik, dan Hukum Aljabar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan ekspresi reguler secara induktif, menetapkan prioritas operator, dan merangkum hukum aljabar untuk penyederhanaan.</p>
<details>
<summary><h3>A. Definisi Induktif Ekspresi Reguler (R) dan Bahasa L(R)</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan ekspresi reguler sebagai rumus pembangkit bahasa reguler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan sintaks R secara induktif dan memetakan maknanya ke L(R) dengan jelas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga basis: ∅ dengan L(∅) = ∅; ε dengan L(ε) = {ε}; dan simbol a ∈ Σ dengan L(a) = {a}.</li>
<li>Tiga operator: gabungan L(R₁ + R₂) = L(R₁) ∪ L(R₂), konkatenasi L(R₁R₂) = L(R₁)L(R₂), dan Kleene star L(R₁*) = (L(R₁))* .</li>
<li>Sintaks adalah ekspresi R; semantiknya adalah bahasa L(R).</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.3 (Definisi 1.52); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.1.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ekspresi reguler atas alfabet Σ dibentuk secara rekursif dari atom ∅, ε, a ∈ Σ dan operator + atau | (gabungan), · atau jukstaposisi (konkatenasi), serta * (penutupan Kleene). Setiap R mendefinisikan tepat satu bahasa L(R) ⊆ Σ*.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun pohon sintaks R dari daun (∅, ε, a). 2) Evaluasi dari bawah: gunakan L(R₁ + R₂) = L(R₁) ∪ L(R₂), L(R₁R₂) = L(R₁)L(R₂), dan L(R₁*) = ⋃_{k≥0} L(R₁)^k. 3) Kasus khusus: L(∅*) = {ε}, sedangkan L(∅a) = ∅.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk R = (0 + 1)*01 atas Σ = {0, 1}: L(0 + 1) = {0, 1}, sehingga L((0 + 1)*) = {0, 1}* = Σ*. L(01) = {01}, maka L(R) = Σ*{01}, yakni semua string biner yang diakhiri '01'. Untuk R₂ = (a + ε)b*: L(a + ε) = {a, ε}, L(b*) = {ε, b, bb, ...}, sehingga L(R₂) = {b^n, ab^n | n ≥ 0}. Latihan: Tuliskan L(R₃) untuk R₃ = ∅* + a∅ (kunci: {ε} ∪ ∅ = {ε}).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada ekspresi reguler teoretis; ekstensi PCRE seperti backreference dan lookahead dibahas di Bab 17.B.</p>
<h4>Keterkaitan</h4>
<p>Memindahkan representasi bahasa dari mesin (Bab 2–5) ke notasi deklaratif masukan Thompson (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan R = ∅ dengan R = ε: L(∅) tidak memiliki string (0 elemen), sedangkan L(ε) memiliki 1 string ({ε}).</p>
</details>
<details>
<summary><h3>B. Prioritas Operator, Konkatenasi Implisit, dan Shorthand (+, ?, [a-z])</h3></summary>
<p><strong>Catatan:</strong> Menetapkan aturan penguraian agar regex konsisten tanpa kurung berlebih.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengurai regex tanpa kurung penuh dan mengekspansi shorthand menjadi 3 operator inti.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prioritas tertinggi ke terendah: Kurung (...) &gt; Kleene Star (*) &gt; Konkatenasi (·) &gt; Gabungan (+ atau |).</li>
<li>Konkatenasi dan gabungan bersifat asosiatif kiri.</li>
<li>Ekspansi shorthand: R^+ = RR*, R? = R + ε, kelas karakter [0-9] = 0 + 1 + ... + 9.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.1.2–3.1.3; Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.3.3–3.3.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Agar mudah dibaca tanpa banyak kurung, Kleene star (*) mengikat paling erat, disusul konkatenasi dan gabungan (+ atau |). Shorthand seperti R^+ dan R? dapat diekspansi ke operator dasar, tanpa menambah daya ekspresi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kurung sub-ekspresi ber-operator `*` terlebih dahulu. 2) Kelompokkan konkatenasi berdekatan. 3) Kelompokkan operator `+` atau `|` terakhir. 4) Ubah R^+ → RR*, R? → (R + ε), dan [a-c] → (a + b + c).</p>
<h4>Contoh &amp; latihan</h4>
<p>Ekspresi `01* + 10*` diurai sebagai `(0(1*)) + (1(0*))` — bukan `(01)* + (10)*` dan bukan `0(1* + 1)0*`! Shorthand bilangan bulat bertanda opsional: `[+-]?[0-9]+` diekspansi menjadi `(+ + − + ε)(0 + 1 + ... + 9)(0 + 1 + ... + 9)*`. Latihan: Sisipkan kurung eksplisit pada `a + bc* + d` dan ekspansikan `(ab)?c+`.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas operator pembentuk bahasa reguler; operator non-reguler seperti `\1` (*backreference*) dibahas di Bab 17.B.</p>
<h4>Keterkaitan</h4>
<p>Prasyarat untuk membangun pohon sintaks regex pada Bab 7 dan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `ab*` berarti `(ab)*` (artinya `a(b*)`), atau R^+ berarti R diulang ≥ 0 kali.</p>
</details>
<details>
<summary><h3>C. Hukum Aljabar Ekspresi Reguler: Asosiatif, Distributif, Identitas, dan Idempoten</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan aksioma aljabar (Kleene Algebra) untuk menyederhanakan regex secara simbolik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyederhanakan regex kompleks dengan hukum aljabar tanpa lebih dahulu mengonversinya ke DFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gabungan asosiatif dan komutatif: R + S = S + R; konkatenasi asosiatif (RS)T = R(ST), tetapi TIDAK komutatif.</li>
<li>Identitas dan pemusnah (*annihilator*): R + ∅ = R, Rε = εR = R, R∅ = ∅R = ∅.</li>
<li>Distributif kiri/kanan: R(S + T) = RS + RT dan (S + T)R = SR + TR.</li>
<li>Idempoten: R + R = R.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.4.1–3.4.4; Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 3 §3.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>R dan S setara secara aljabar (R = S) jika L(R) = L(S). Hukum aljabar regex membentuk semiring idempoten terhadap (+, ·), dengan elemen nol ∅ dan satuan ε.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan distributivitas untuk memfaktorkan prefiks atau sufiks. 2) Gunakan R + R = R untuk menghapus cabang identik. 3) Pangkas cabang mati dengan R∅ = ∅ dan R + ∅ = R. 4) Jangan ubah RS menjadi SR kecuali identik atau komutatif khusus.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sederhanakan R = ab + ac + b∅ + ab: langkah 1 (pemusnah) b∅ = ∅; langkah 2 (identitas) R = ab + ac + ab; langkah 3 (komutatif &amp; idempoten) ab + ab = ab, sehingga R = ab + ac; langkah 4 (distributif kiri) R = a(b + c). Dari 10 simbol menjadi 6 simbol! Latihan: Sederhanakan `(a + b)c + (a + b)ε + ∅c` (kunci: `(a + b)(c + ε)`).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada hukum penjumlahan dan perkalian; hukum khusus operator Kleene star (*) dibahas di Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Dipakai untuk menyederhanakan hasil eliminasi state (Bab 8.C) dan membandingkan turunan Brzozowski (Bab 9.D).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan komutatif pada konkatenasi (mengira `ab = ba`), atau menyederhanakan `R + ε` menjadi `R`.</p>
</details>
<details>
<summary><h3>D. Identitas Kleene-Star dan Aturan Uji Kesetaraan Aljabar</h3></summary>
<p><strong>Catatan:</strong> Membahas identitas khusus bintang (*) dan pengujian identitas aljabar umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan identitas Kleene-Star serta membuktikan atau membantah kesetaraan dengan substitusi bahasa konkret.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identitas bintang: (R*)* = R*, ∅* = ε, ε* = ε, R^+ = RR* = R*R.</li>
<li>Dekomposisi bintang: (R + S)* = (R*S*)* = (R* + S*)*.</li>
<li>Aturan geser (*sliding rule*): R(SR)* = (RS)*R.</li>
<li>Uji hukum aljabar Hopcroft dengan mengganti variabel dengan simbol berbeda.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.4.5–3.4.7; Kleene (1956, Representation of Events in Nerve Nets and Finite Automata, Automata Studies, hlm. 3–41).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Identitas bintang kadang tidak intuitif: (R + S)* = (R*S*)* berlaku karena pengulangan campuran R dan S dapat dipecah menjadi blok R* diikuti S*, sedangkan (RS)* tidak sama dengan R*S*. Untuk menguji R(E₁,...,E_k) = S(E₁,...,E_k), periksa apakah L(R(a₁,...,a_k)) = L(S(a₁,...,a_k)) saat tiap variabel diganti simbol tunggal berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan (R*)* → R* dan ε + RR* → R*. 2) Untuk menggabungkan pola berulang, periksa (R + S)* = (R*S*)*. 3) Uji dugaan identitas dengan mengganti setiap peubah memakai simbol unik a, b, ... lalu memeriksa kesamaan bahasanya (misal via DFA minimal).</p>
<h4>Contoh &amp; latihan</h4>
<p>Buktikan (0*1*)* = (0 + 1)*: substitusikan '0' dan '1'. Setiap string di (0 + 1)* adalah barisan 0 dan 1; setiap '0' masuk ke 0*1* (dengan 1⁰ = ε) dan setiap '1' masuk ke 0*1* (dengan 0⁰ = ε), sehingga L((0*1*)*) = {0, 1}* = L((0 + 1)*). Uji klaim keliru `(R + S)* = R* + S*`: ganti R=a, S=b; 'ab' ∈ L((a + b)*) tetapi 'ab' ∉ L(a* + b*), jadi klaim salah! Latihan: Buktikan atau bantah `(a*b)*a* = (a + b)*`.</p>
<h4>Batas Cakupan</h4>
<p>Uji substitusi berlaku untuk kesamaan ekspresi reguler berpeubah bebas (homomorfisma simbol unik); algoritma uji kesamaan dua ekspresi konkret dibahas di Bab 14.D.</p>
<h4>Keterkaitan</h4>
<p>Sering dipakai untuk merapikan hasil eliminasi state yang panjang pada Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Mengira `(R + S)* = R* + S*` atau `(RS)* = R*S*`.</p>
</details>
<details>
<summary><h3>E. Kesetaraan Dua Ekspresi Reguler vs Ekspresi Non-Reguler</h3></summary>
<p><strong>Catatan:</strong> Membedakan regex setara, regex yang tampak berbeda, dan pola yang tak dapat ditulis dengan regex murni.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang regex untuk spesifikasi kompleks (seperti jumlah genap/tanpa substring terlarang) dan mengenali batasnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Merancang regex tanpa negasi langsung dengan pola berulang positif yang menghindari substring terlarang.</li>
<li>Contoh klasik: string biner tanpa '00' → (1 + 01)*(ε + 0) atau (ε + 0)(1 + 10)*.</li>
<li>Operator komplemen dan irisan tidak ada di regex dasar (meski bahasanya tetap reguler, Bab 11).</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.3; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Satu bahasa reguler dapat memiliki tak hingga banyak ekspresi reguler setara. Karena regex dasar hanya memakai (+, ·, *), syarat negasi seperti 'tidak memuat 00' harus dijabarkan sebagai pola yang diizinkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk 'tidak memuat pola terlarang 00', setiap '0' (kecuali di akhir) wajib diikuti satu atau lebih '1'. 2) Tulis blok berulang (1 + 01)* atau (1*01+)*, lalu tambahkan '0' opsional di akhir: (1 + 01)*(ε + 0). 3) Uji string ε, '0', '1', '01010', '00' (harus ditolak!).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bandingkan R₁ = (1 + 01)*(ε + 0) dan R₂ = (ε + 0)(1 + 10)*: keduanya menerima ε, '0', '1', '010', '101', serta menolak '00', '1001'. Untuk '010': R₁ memecahnya sebagai (01)(0), R₂ sebagai (0)(10). Keduanya setara! Latihan: Tuliskan regex untuk string atas {a, b} dengan jumlah 'a' genap (kunci: b*(ab*ab*)*).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada perancangan manual; konversi mekanis dari DFA (untuk negasi rumit) dibahas di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan intuisi untuk konversi dua arah Regex ↔ Otomata pada Bab 7 dan Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Menulis `(1 + 01)*0?` secara keliru sebagai `(1 + 01)*0`, sehingga string berakhir '1' seperti '01' dan string kosong ε hilang.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Konversi Ekspresi Reguler ke Otomata: Konstruksi McNaughton–Yamada–Thompson</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi Thompson, invarian strukturnya, kompleksitas ukuran O(|R|), dan simulasi NFA linear.</p>
<details>
<summary><h3>A. Konversi Atom Dasar (∅, ε, a) ke ε-NFA</h3></summary>
<p><strong>Catatan:</strong> Mengenalkan blok dasar konstruksi McNaughton–Yamada–Thompson.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membangun ε-NFA dua state untuk atom ∅, ε, dan a ∈ Σ.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Atom ε: dua state i (awal) dan f (terima), dihubungkan panah berlabel ε.</li>
<li>Atom a ∈ Σ: dua state i dan f, dihubungkan panah berlabel a.</li>
<li>Atom ∅: dua state i dan f tanpa panah penghubung (L = ∅).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.7.4 (Algoritma 3.23); Thompson (1968, Regular expression search algorithm, Comm. ACM 11(6):419–422).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstruksi Thompson menerjemahkan pohon sintaks ekspresi reguler secara bottom-up. Setiap sub-ekspresi direpresentasikan oleh fragmen ε-NFA N(r) dengan tepat satu state awal i dan satu state terima f yang terpisah (i ≠ f).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) r = ε: buat i, f, dan transisi δ(i, ε) = {f}. 2) r = a: buat i, f, dan δ(i, a) = {f}. 3) r = ∅: buat i, f tanpa transisi dari i.</p>
<h4>Contoh &amp; latihan</h4>
<p>Fragmen N(a) memiliki 2 state {i₁, f₁} dan 1 transisi a; N(b) memiliki 2 state {i₂, f₂} dan 1 transisi b. String 'a' diterima N(a) karena δ*(i₁, 'a') = {f₁}. Latihan: Gambarkan N(∅) dan verifikasi δ*(i, w) = {i} untuk w = ε dan ∅ untuk |w| ≥ 1 (sehingga f ∉ δ*(i, w)).</p>
<h4>Batas Cakupan</h4>
<p>Khusus fragmen atom; operator komposit (+, ·, *) dibahas pada Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kasus dasar induksi konstruksi Thompson dan melengkapi Bab 6.A.</p>
<h4>Kesalahan umum</h4>
<p>Menyatukan state awal i dan state terima f pada atom ε sehingga melanggar invarian Thompson.</p>
</details>
<details>
<summary><h3>B. Konstruksi Gabungan (R₁ + R₂), Konkatenasi (R₁R₂), dan Kleene Star (R₁*)</h3></summary>
<p><strong>Catatan:</strong> Merangkai fragmen sub-ekspresi secara rekursif menjadi ε-NFA utuh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi ekspresi reguler, seperti (a|b)*abb, menjadi ε-NFA Thompson.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gabungan N(R₁ + R₂): tambah state awal i dan terima f; hubungkan i —ε→ i₁, i₂ dan f₁, f₂ —ε→ f.</li>
<li>Konkatenasi N(R₁R₂): lebur state terima f₁ dengan state awal i₂ (hemat 1 state!).</li>
<li>Kleene Star N(R₁*): tambah i dan f; i —ε→ i₁ dan i —ε→ f; f₁ —ε→ i₁ dan f₁ —ε→ f.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.7.4 (Gambar 3.40–3.43); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.2.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada konstruksi Thompson: (1) Gabungan menambah 2 state dan 4 transisi-ε; (2) Konkatenasi melebur f₁ dan i₂ tanpa menambah state atau transisi-ε; (3) Kleene Star menambah 2 state dan 4 transisi-ε, termasuk jalur pintas ε dari i ke f untuk menerima string kosong.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ubah R menjadi pohon sintaks (Bab 6.B). 2) Bangun N(atom) untuk setiap daun. 3) Terapkan N(R₁ + R₂), N(R₁R₂), atau N(R₁*) sesuai operator simpul induk. 4) State terima akhir adalah f dari simpul akar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Konversi R = (a + b)*a: N(a) (2 state) + N(b) (2 state) → N(a+b) tambah 2 state = 6 state; N((a+b)*) tambah 2 state = 8 state; konkatenasi dengan N(a) (2 state, dilebur 1 state) menghasilkan 8 + 2 − 1 = 9 state dan 11 transisi! Latihan: Hitung jumlah state ε-NFA Thompson untuk R = (a + b)*abb (kunci: 9 + 2 + 2 − 2 = 11 state).</p>
<h4>Batas Cakupan</h4>
<p>Hanya memakai tiga operator dasar; shorthand R^+ dan R? perlu diekspansi atau diberi templat khusus.</p>
<h4>Keterkaitan</h4>
<p>Menghasilkan ε-NFA terstruktur untuk simulasi (Subbab E) atau konversi ke DFA (Bab 5.C).</p>
<h4>Kesalahan umum</h4>
<p>Menghapus panah pintas i —ε→ f pada Kleene star sehingga ε gagal diterima, atau tidak memisahkan i dan f sehingga panah balik f₁ → i₁ bocor ke cabang lain.</p>
</details>
<details>
<summary><h3>C. Invarian Struktural Thompson: Satu Awal, Satu Terima, Derajat Keluar ≤ 2</h3></summary>
<p><strong>Catatan:</strong> Membahas properti graf ε-NFA Thompson yang mendukung simulasi efisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memverifikasi keempat invarian graf Thompson dan menjelaskan pencegahan kebocoran jalur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Invarian 1: N(R) memiliki tepat satu state awal (tanpa panah masuk) dan satu state terima (tanpa panah keluar).</li>
<li>Invarian 2: Setiap state memiliki paling banyak 2 transisi keluar (1 simbol, 1 ε, atau 2 ε).</li>
<li>Invarian 3: Tidak ada state dengan transisi keluar simbol sekaligus transisi keluar ε.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.7.4; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.2.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dari ε-NFA bebas, hasil Thompson memiliki derajat keluar ≤ 2 dan keterpisahan arah (state awal berderajat masuk 0, state terima berderajat keluar 0). Sifat ini membuat peleburan f₁ = i₂ pada konkatenasi aman dan tidak menciptakan lintasan ilegal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan ketiga atom dasar memenuhi seluruh invarian. 2) Buktikan operator +, ·, * memelihara derajat masuk i = 0, derajat keluar f = 0, dan derajat keluar tiap state ≤ 2. 3) Gunakan sifat ini untuk menjamin jumlah tepi graf linear terhadap |Q|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada N((a+b)*) (8 state): state awal i₀ punya 0 panah masuk dan 2 panah keluar ε; state i₁ punya 2 panah keluar ε; state pengakhir f₀ punya 2 panah masuk ε dan 0 panah keluar. Jika dirangkai dengan N(c), peleburan f₀ = i_c tidak mengembalikan aliran dari N(c) ke loop (a+b)* karena f₀ tidak punya panah masuk dari luar sebelum dilebur! Latihan: Berikan contoh tandingan mengapa peleburan f₁=i₂ bisa salah jika i₂ memiliki panah masuk lain.</p>
<h4>Batas Cakupan</h4>
<p>Khusus konstruksi Thompson (McNaughton–Yamada–Thompson); konstruksi Glushkov atau pohon sintaks (Bab 9) berbeda.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan secara matematis mengapa jumlah transisi selalu ≤ 2|Q| pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Mengira setiap ε-NFA otomatis memenuhi derajat keluar ≤ 2.</p>
</details>
<details>
<summary><h3>D. Analisis Kompleksitas Ukuran: O(|R|) State dan Transisi</h3></summary>
<p><strong>Catatan:</strong> Membuktikan batas linear jumlah state dan transisi Thompson terhadap panjang ekspresi reguler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung batas atas eksak jumlah state (≤ 2r) dan transisi berdasarkan panjang R.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Misalkan R memiliki r simbol/operator (panjang ekspresi tanpa tanda kurung).</li>
<li>Setiap operator/atom menambah paling banyak 2 state baru (konkatenasi menambah 0 atau −1 state).</li>
<li>Jumlah state |Q| ≤ 2|R| dan transisi |δ| ≤ 4|R| (karena derajat keluar ≤ 2).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.7.4; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstruksi Thompson linear dalam ruang dan waktu: untuk ekspresi R sepanjang m = |R| (menghitung atom dan operator), ε-NFA memiliki paling banyak 2m state dan 4m transisi, serta dibangun dalam waktu O(m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung jumlah atom a (misal k_a), operator `+` (k_+), `*` (k_*), dan `·` (k_·). 2) Jumlah state eksak: |Q| = 2·k_a + 2·k_+ + 2·k_* − k_·. 3) Karena k_a + k_+ + k_* + k_· = m, maka |Q| ≤ 2m.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk R = (a + b)*abb: terdapat k_a = 5 (a, b, a, b, b), k_+ = 1, k_* = 1, k_· = 3 (antara * dan a, a dan b, b dan b). Jumlah state eksak: 2(5) + 2(1) + 2(1) − 3 = 10 + 2 + 2 − 3 = 11 state (di bawah batas 2 × 10 = 20). Latihan: Hitung jumlah state eksak Thompson untuk R = (0 + 1)*01(0 + 1) (kunci: 6 atom, 2 `+`, 1 `*`, 3 `·` → 15 state).</p>
<h4>Batas Cakupan</h4>
<p>Menghitung ukuran ε-NFA sebelum eliminasi ε atau determinisasi; DFA dapat membesar hingga 2^{|Q|} (Bab 5.E).</p>
<h4>Keterkaitan</h4>
<p>Membuktikan efisiensi langkah awal kompilasi regex sebelum simulasi (Subbab E) atau Subset Construction.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ε-NFA Thompson bisa berukuran eksponensial; yang eksponensial adalah hasil konversi ke DFA.</p>
</details>
<details>
<summary><h3>E. Simulasi NFA Thompson vs Backtracking Eksponensial (Russ Cox)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan simulasi ε-NFA Thompson O(n·m) dengan backtracking pada pola patologis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan simulasi ε-NFA Thompson dan mengapa pola seperti a?^n a^n memicu waktu O(2^n) pada backtracking.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pola patologis `a?^n a^n` pada string `a^n` (n = 30): backtracking mencoba 2^n kombinasi pencocokan opsional.</li>
<li>Simulasi NFA Thompson (Algoritma 3.22 Aho + ε-closure) melacak himpunan state aktif berukuran ≤ m sepanjang masukan.</li>
<li>Waktu simulasi Thompson terjamin O(n·m), tanpa ledakan eksponensial.</li>
<li>Rujukan: Cox (2007, Regular Expression Matching Can Be Simple And Fast, swtch.com/~rsc/regexp/regexp1.html); Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.7.3 (Algoritma 3.22).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin regex *backtracking* (Perl, Python, Java, PCRE) menelusuri pohon komputasi NFA secara DFS dan dapat memerlukan Ω(2^n) pada pola ambigu. Simulasi NFA Thompson memakai penanda *generation counter* agar ε-closure memakan O(m) per karakter, sehingga totalnya ketat O(n·m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun ε-NFA Thompson berukuran m state. 2) Inisialisasi `S = ε-closure({i})` dengan larik `alreadyOn[m]` dan ID langkah `step_id` agar tak perlu mengosongkan larik O(m) berulang. 3) Untuk tiap karakter c dari n karakter string, hitung `move(S, c)` lalu `ε-closure`. 4) Terima jika `f ∈ S`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji pola `a?^n a^n` pada masukan `a^n` untuk n = 25: pada backtracking, tiap pilihan `a?` bercabang 2 (ambil vs lewati) sebelum gagal di ekor `a^n`, memicu sekitar 2²⁵ ≈ 3,35 × 10⁷ langkah rekursi (puluhan detik hingga menit pada n = 30+); pada simulasi NFA Thompson (m ≈ 4n = 100 state), tiap karakter memproses paling banyak 100 state, total ≤ 25 × 100 = 2.500 operasi (mikrodetik!). Latihan: Hitung perkiraan jumlah langkah untuk n = 20 pada kedua pendekatan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pencocokan keanggotaan regex reguler murni; backreference dan kerentanan ReDoS produksi dibahas di Bab 17.B–C.</p>
<h4>Keterkaitan</h4>
<p>Menutup jalur Regex → NFA dan menjadi dasar arsitektur mesin regex aman RE2 (Bab 17.D).</p>
<h4>Kesalahan umum</h4>
<p>Mengira regex yang lambat di Python/JavaScript berarti bahasanya tidak reguler; masalahnya hanya strategi eksekusi DFS backtracking.</p>
</details>
</details>

<details>
<summary><h2>Bab 8: Konversi Otomata ke Ekspresi Reguler: Eliminasi State dan GNFA</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konversi DFA/NFA menjadi ekspresi reguler melalui aljabar (Lemma Arden) dan graf (GNFA serta eliminasi state).</p>
<details>
<summary><h3>A. Metode Persamaan Bahasa dan Lemma Arden (X = AX + B)</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan sistem persamaan bahasa reguler dengan Lemma Arden.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membentuk sistem persamaan dari tabel transisi DFA dan menyelesaikannya dengan Lemma Arden.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lemma Arden: Jika A, B ⊆ Σ* dan ε ∉ A, persamaan X = AX + B memiliki solusi tunggal X = A*B (atau X = XA + B → X = BA*).</li>
<li>Syarat penting ε ∉ A: jika ε ∈ A, solusi tidak tunggal (A*(B + C) untuk sembarang C).</li>
<li>Gunakan substitusi balik pada sistem persamaan linear setiap state q ∈ Q.</li>
<li>Rujukan: Arden (1961, Delayed Logic and Finite State Machines, Proc. 2nd Annual Symp. Switching Circuit Theory and Logical Design, AIEE, hlm. 133–151); Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 3 §3.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap state q_i dalam DFA dinyatakan sebagai persamaan bahasa R_i untuk string yang membawa q_i ke state terima (atau q₀ ke q_i). Dengan syarat ε ∉ A, Lemma Arden menyelesaikan rekursi X = AX + B menjadi X = A*B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis persamaan tiap state q_i: q_i = ∑_{(q_j, a)→q_i} q_j·a (tambahkan `+ ε` pada state awal q₀). 2) Terapkan Lemma Arden (X = XA + B → X = BA*) untuk menghilangkan rekursi diri. 3) Substitusikan ke persamaan lain hingga diperoleh ekspresi ∑_{f ∈ F} q_f.</p>
<h4>Contoh &amp; latihan</h4>
<p>DFA 2 state: q₀ (awal &amp; terima), q₁; δ(q₀, a)=q₀, δ(q₀, b)=q₁, δ(q₁, a)=q₁, δ(q₁, b)=q₀. Persamaan: q₀ = q₀a + q₁b + ε; q₁ = q₀b + q₁a. Dari q₁: X = q₁, A = a (ε ∉ {a}), B = q₀b → q₁ = q₀b a*. Substitusi ke q₀: q₀ = q₀a + q₀(ba*b) + ε = q₀(a + ba*b) + ε. Arden memberi q₀ = (a + ba*b)*. Karena F = {q₀}, L = (a + ba*b)* (jumlah b genap!). Latihan: Gunakan Lemma Arden untuk DFA 2 state penerima string berakhiran '1'.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada persamaan aljabar; eliminasi graf dibahas di Subbab B–C.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aljabar Bab 6.C–D dengan graf DFA Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan Lemma Arden saat koefisien A mengandung ε (misal siklus transisi-ε), sehingga solusi tidak tunggal.</p>
</details>
<details>
<summary><h3>B. Generalized NFA (GNFA) Sipser dan Syarat Batas Start/Accept Unik</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan GNFA berlabel ekspresi reguler sebagai struktur untuk eliminasi state.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menormalisasi DFA/NFA menjadi GNFA dengan syarat batas ketat Sipser.</p>
<h4>Poin bahasan</h4>
<ul>
<li>GNFA adalah NFA dengan label transisi ekspresi reguler R ∈ RE, bukan hanya simbol tunggal.</li>
<li>Syarat batas Sipser: (1) State awal q_start hanya punya panah keluar (derajat masuk 0); (2) state terima tunggal q_accept hanya punya panah masuk (derajat keluar 0), dan q_start ≠ q_accept.</li>
<li>Setiap pasangan (q_i, q_j) memiliki tepat satu panah berlabel regex; gunakan ∅ jika tak ada transisi dan gabungkan panah paralel dengan `+`.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.3 (Lemma 1.60); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.2.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>GNFA mengurangi state satu per satu tanpa mengubah keadaan awal atau akhir. Tambahkan q_start (panah ε ke q₀ lama) dan q_accept (panah ε dari semua f ∈ F lama) agar keduanya tak tereliminasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tambahkan q_start dengan transisi q_start —ε→ q₀. 2) Tambahkan q_accept dengan transisi f —ε→ q_accept untuk semua f ∈ F lama. 3) Gabungkan panah paralel (misal '0', '1') dari p ke q menjadi '0 + 1'. 4) Pastikan tak ada panah masuk ke q_start atau keluar dari q_accept.</p>
<h4>Contoh &amp; latihan</h4>
<p>DFA M₁ (Bab 2.A: q₀, q₁, F={q₁}) menjadi GNFA 4 state {q_start, q₀, q₁, q_accept}: q_start —ε→ q₀, q₀ —0→ q₀, q₀ —1→ q₁, q₁ —0→ q₀, q₁ —1→ q₁, q₁ —ε→ q_accept. State bertambah dari 2 menjadi 4, siap direduksi menjadi 2 state. Latihan: Normalisasikan DFA 2 state dengan q₀ ∈ F dan q₁ ∈ F menjadi GNFA 4 state.</p>
<h4>Batas Cakupan</h4>
<p>Normalisasi menyiapkan graf sebelum eliminasi state di Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Langkah praproses wajib Teorema Kleene versi Sipser.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambah q_start dan q_accept saat q₀ memiliki panah masuk atau F memiliki lebih dari satu state, sehingga syarat awal/akhir rusak saat eliminasi.</p>
</details>
<details>
<summary><h3>C. Algoritma Eliminasi State: R_ij' = R_ij + R_ik (R_kk)* R_kj</h3></summary>
<p><strong>Catatan:</strong> Menetapkan aturan pembaruan label panah saat state perantara q_rip dihapus dari GNFA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjalankan eliminasi state hingga tersisa satu panah dari q_start ke q_accept.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilih state q_rip ∈ Q \ {q_start, q_accept} untuk dihapus.</li>
<li>Untuk setiap pasangan (q_i, q_j), q_i ≠ q_accept dan q_j ≠ q_start: R_ij' = R_ij + R_ik (R_kk)* R_kj.</li>
<li>Kasus khusus: R_kk = ∅ → (∅)* = ε; R_ik = ∅ atau R_kj = ∅ → jalur melalui q_rip bernilai ∅.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.3 (Bukti Lemma 1.60); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.2.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat q_rip (= q_k) dihapus, gabungkan jalur q_i → q_k → q_j, termasuk pengulangan self-loop R_kk, ke panah q_i → q_j dengan rumus R_ij' = R_ij + R_ik (R_kk)* R_kj. Ulangi hingga tersisa q_start dan q_accept.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Selama |Q| &gt; 2, pilih q_k ∉ {q_start, q_accept}. 2) Untuk tiap q_i yang menuju q_k (label R_ik) dan q_j yang menerima panah dari q_k (label R_kj), perbarui R_ij ← R_ij + R_ik (R_kk)* R_kj (abaikan R_kk* jika R_kk = ∅). 3) Hapus q_k dan panahnya. 4) Kembalikan label panah (q_start, q_accept).</p>
<h4>Contoh &amp; latihan</h4>
<p>Lanjutkan GNFA Subbab B (q_start —ε→ q₀, q₀—0→q₀, q₀—1→q₁, q₁—0→q₀, q₁—1→q₁, q₁—ε→q_accept). Eliminasi q₀: jalur masuk hanya q_start(ε) dan q₁(0); self-loop R₀₀ = 0; jalur keluar hanya q₁(1). Maka (q_start, q₁) = ∅ + ε·0*·1 = 0*1; (q₁, q₁) = 1 + 0·0*·1 = 1 + 00*1. Hapus q₁: (q_start, q_accept) = ∅ + (0*1)(1 + 00*1)*ε = 0*1(1 + 00*1)* = (0 + 1)*1! Latihan: Verifikasi bahwa '1', '01', dan '101' cocok dengan 0*1(1 + 00*1)*.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada eliminasi graf; urutan q_k dan dampaknya pada panjang hasil dibahas di Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Metode intuitif untuk mengonversi DFA kembali menjadi ekspresi reguler.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan self-loop R_kk* pada q_rip atau menghapus q_rip sebelum memperbarui self-loop state tetangganya (R_ii' untuk i = j).</p>
</details>
<details>
<summary><h3>D. Pengaruh Urutan Eliminasi State terhadap Panjang Ekspresi Reguler</h3></summary>
<p><strong>Catatan:</strong> Menganalisis pengaruh urutan q_rip terhadap panjang ekspresi reguler yang dihasilkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih urutan eliminasi berderajat minimum untuk menghindari ledakan panjang ekspresi reguler O(4^n).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kebenaran tak bergantung pada urutan: semua urutan eliminasi menghasilkan bahasa setara.</li>
<li>Kasus terburuk: eliminasi naif pada graf rapat menghasilkan ekspresi sepanjang Ω(4^n) atau 2^{O(n)}.</li>
<li>Heuristik: dahulukan state dengan derajat masuk × keluar terkecil.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.2.2; Ehrenfeucht &amp; Zeiger (1976, Complexity measures for regular expressions, J. Comput. Syst. Sci. 12(2):134–146).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Urutan eliminasi tidak mengubah L(R), tetapi tiap langkah dapat menggandakan sub-ekspresi hingga faktor 4 pada graf penuh. Untuk DFA n state, ekspresi reguler terpendek yang setara dapat berukuran 2^{Ω(n)}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung skor beban tiap kandidat q_k: bobot = deg_in(q_k) × deg_out(q_k). 2) Pilih skor terkecil; hindari state hub berderajat tinggi hingga akhir. 3) Sederhanakan aljabar (Bab 6.C–D) pada setiap pembaruan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada DFA 3 state {q₀, q₁, q₂}, q₀ terhubung ke q₁ dan q₂, sedangkan q₁ hanya terhubung linear q₀ → q₁ → q₂: skor q₁ = 1 × 1 = 1, sedangkan skor q₀ = 2 × 2 = 4. Menghapus q₁ lebih dulu memperbarui 1 panah; menghapus q₀ lebih dulu memperbarui 4 panah dan menggandakan ekspresi! Latihan: Hitung skor deg_in × deg_out setiap state perantara pada GNFA Subbab C.</p>
<h4>Batas Cakupan</h4>
<p>Membahas heuristik praktis pada graf berhingga; kompleksitas panjang ekspresi minimum termasuk riset lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan trade-off ukuran representasi: DFA kecil belum tentu menghasilkan regex kecil.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ada urutan yang selalu menjamin ekspresi reguler berukuran polinomial untuk semua DFA.</p>
</details>
<details>
<summary><h3>E. Metode Jalur R_ij^(k) (McNaughton–Yamada) dan Teorema Kleene Lengkap</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan rumus pemrograman dinamis R_ij^(k), setara Floyd–Warshall, untuk melengkapi Teorema Kleene.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung R_ij^(k) untuk DFA kecil dan merangkum Teorema Kleene (1956).</p>
<h4>Poin bahasan</h4>
<ul>
<li>R_ij^(k): string yang membawa state i ke j tanpa melewati state bernomor &gt; k di tengah jalur.</li>
<li>Basis (k = 0): R_ii^(0) = ε + ∑ a (transisi langsung), R_ij^(0) = ∑ a (i ≠ j).</li>
<li>Rekurensi (k ≥ 1): R_ij^(k) = R_ij^(k-1) + R_ik^(k-1) (R_kk^(k-1))* R_kj^(k-1).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.2.1 (Teorema 3.4); Kleene (1956, Automata Studies, hlm. 3–41).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metode jalur McNaughton–Yamada (Hopcroft §3.2.1) membangun ekspresi reguler secara deterministik tanpa mengubah topologi graf, dengan indeks k = 0..n. Ekspresi akhir ∑_{j ∈ F} R_{1,j}^(n). Bersama Bab 5 dan Bab 7, metode ini melengkapi Teorema Kleene: DFA ≡ NFA ≡ ε-NFA ≡ Regex.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Nomori state 1..n (state awal = 1). 2) Isi basis R_ij^(0) untuk semua pasangan (i, j). 3) Hitung R_ij^(k) untuk k = 1, 2, ..., n dengan rekurensi. 4) Gabungkan R_{1,j}^(n) untuk semua j ∈ F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada DFA 2 state (1 = awal, 2 = terima; 1—0→1, 1—1→2, 2—0→2, 2—1→2): R₁₁^(0) = ε + 0, R₁₂^(0) = 1, R₂₁^(0) = ∅, R₂₂^(0) = ε + 0 + 1. Untuk k = 1: R₁₂^(1) = 1 + (ε+0)(ε+0)*1 = 0*1. Untuk k = 2: R₁₂^(2) = 0*1 + 0*1(0+1)*(0+1)* = 0*1(0+1)*. Latihan: Hitung R₁₁^(1) dan R₂₂^(1) untuk DFA yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Membahas Teorema 3.4 Hopcroft secara formal; konversi manual lebih ringkas dengan eliminasi GNFA (Subbab C).</p>
<h4>Keterkaitan</h4>
<p>Menutup konversi dua arah Otomata ↔ Regex sebelum kompilasi DFA langsung (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyertakan `ε` pada diagonal basis R_ii^(0) dalam metode jalur R_ij^(k).</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Konstruksi DFA Langsung dari Ekspresi Reguler (Pohon Sintaks &amp; Turunan Brzozowski)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kompilasi Regex → DFA tanpa NFA Thompson melalui pohon sintaks (Aho et al. §3.9) dan turunan Brzozowski.</p>
<details>
<summary><h3>A. Pohon Sintaks Diperluas (R#) dan Konsep Posisi Penting (Important States)</h3></summary>
<p><strong>Catatan:</strong> Menyiapkan ekspresi reguler dengan penanda akhir `#` dan memberi nomor pada setiap daun simbol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membangun pohon sintaks diperluas `(R)#` dan menandai semua posisi daun secara unik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tambahkan penanda akhir unik `#` (tidak muncul di Σ): ekspresi diperluas `(R)#`.</li>
<li>Setiap kemunculan simbol alfabet (termasuk `#`, kecuali ε) di daun diberi nomor bulat 1, 2, ..., p.</li>
<li>Daun simbol adalah *important states* NFA yang menentukan transisi DFA.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.9.1–3.9.2; McNaughton &amp; Yamada (1960, IRE Trans. Electron. Comput. 9(1):39–47).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metode McNaughton–Yamada–Glushkov (Aho §3.9) menghindari transisi-ε. Dengan simpul konkatenasi akhir `#` pada `(R)#`, state DFA merepresentasikan himpunan posisi simbol yang siap dicocokkan; state terima memuat posisi `#`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bungkus ekspresi menjadi `(R)#`. 2) Bangun pohon sintaks biner dengan simpul dalam `|` (cat/union), `·` (konkatenasi), `*` (star). 3) Nomori daun simbol a ∈ Σ ∪ {#} dari kiri ke kanan dengan 1, 2, ..., p (daun ε tidak diberi nomor posisi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk R = (a + b)*abb, bentuk diperluasnya ((a | b)* · a · b · b) · #. Daun: pos 1 = 'a', pos 2 = 'b', pos 3 = 'a', pos 4 = 'b', pos 5 = 'b', pos 6 = '#'. Total 6 posisi penting (bandingkan 11+ state pada NFA Thompson!). Latihan: Beri nomor posisi daun untuk ekspresi diperluas `(0 + 1)*01` (kunci: pos 1='0', pos 2='1', pos 3='0', pos 4='1', pos 5='#').</p>
<h4>Batas Cakupan</h4>
<p>Khusus ekspresi reguler dasar; ekspansi R^+ atau R? dilakukan di pohon sintaks (R? = R | ε).</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan komputasi `nullable`, `firstpos`, `lastpos`, dan `followpos` pada Subbab B–C.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan `#` di ujung ekspresi atau memberi nomor posisi pada daun `ε`.</p>
</details>
<details>
<summary><h3>B. Komputasi Rekursif nullable(n), firstpos(n), dan lastpos(n)</h3></summary>
<p><strong>Catatan:</strong> Menentukan apakah sub-ekspresi menghasilkan ε serta posisi awal dan akhir yang mungkin dicocokkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung `nullable`, `firstpos`, dan `lastpos` pada setiap simpul pohon secara bottom-up.</p>
<h4>Poin bahasan</h4>
<ul>
<li>`nullable(n)` bernilai True jika sub-pohon n menghasilkan string kosong ε.</li>
<li>`firstpos(n)`: posisi di sub-pohon n yang dapat mencocokkan simbol pertama string dari L(n).</li>
<li>`lastpos(n)`: posisi di sub-pohon n yang dapat mencocokkan simbol terakhir string dari L(n).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.9.3 (Gambar 3.58); McNaughton &amp; Yamada (1960, Regular Expressions and State Graphs for Automata, IRE Trans. Electron. Comput. 9(1):39–47).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Secara rekursif: daun ε memiliki nullable=True, firstpos=lastpos=∅; daun berposisi i memiliki nullable=False, firstpos=lastpos={i}. Untuk star c₁*: nullable=True, firstpos=firstpos(c₁), lastpos=lastpos(c₁). Untuk c₁ | c₂: nullable = nullable(c₁) OR nullable(c₂), firstpos = firstpos(c₁) ∪ firstpos(c₂). Untuk c₁ · c₂: nullable = nullable(c₁) AND nullable(c₂); firstpos = firstpos(c₁) ∪ firstpos(c₂) jika nullable(c₁), selain itu firstpos(c₁); aturan lastpos simetris, memakai nullable(c₂).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi daun. 2) Telusuri post-order (anak kiri, anak kanan, induk) untuk mengisi nullable, firstpos, dan lastpos tiap simpul dalam. 3) Verifikasi `firstpos(akar)` sebagai calon posisi awal DFA.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada `((a₁ | b₂)* · a₃ · b₄ · b₅) · #₆`: simpul `a₁|b₂` memiliki nullable=False, firstpos={1,2}, lastpos={1,2}; `(a₁|b₂)*` memiliki nullable=True, firstpos={1,2}, lastpos={1,2}. Untuk `(a₁|b₂)*·a₃`, karena anak kiri nullable, firstpos = {1,2} ∪ {3} = {1,2,3}; karena anak kanan (`a₃`) tidak nullable, lastpos = {3}. Hingga akar: `firstpos(akar) = {1, 2, 3}`, `lastpos(akar) = {6}`. Latihan: Hitung `firstpos` dan `lastpos` akar untuk `(0₁ | 1₂)* · 0₃ · 1₄ · #₅`.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengisi tabel simpul pohon; transisi antar-posisi dibahas pada Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi masukan untuk menghitung `followpos` pada Subbab C.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menggabungkan `firstpos(c₂)` ke `firstpos(c₁ · c₂)` saat `nullable(c₁)` bernilai True.</p>
</details>
<details>
<summary><h3>C. Komputasi followpos(p) dan Pembentukan State DFA Langsung</h3></summary>
<p><strong>Catatan:</strong> Menghitung `followpos` dan membangun tabel transisi DFA langsung dari akar pohon.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung `followpos(p)` untuk setiap posisi dan membangun DFA lengkap tanpa ε-NFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Hanya simpul konkatenasi `c₁ · c₂` dan star `c₁*` yang menghasilkan `followpos`.</li>
<li>Konkatenasi `c₁ · c₂`: untuk setiap i ∈ lastpos(c₁), tambahkan firstpos(c₂) ke followpos(i).</li>
<li>Star `c₁*`: untuk setiap i ∈ lastpos(c₁*), tambahkan firstpos(c₁*) ke followpos(i).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.9.4–3.9.5 (Algoritma 3.36); McNaughton &amp; Yamada (1960, IRE Trans. Electron. Comput. 9(1):39–47).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>`followpos(p)` adalah himpunan posisi yang dapat mengikuti p dalam string yang cocok. State awal DFA ialah `S₀ = firstpos(akar)`. Untuk state S dan simbol a ∈ Σ, state tujuan `U` merupakan gabungan `followpos(p)` bagi posisi p ∈ S berlabel a.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Inisialisasi `followpos(i) = ∅` untuk semua i. 2) Kunjungi simpul `·` dan `*` untuk mengisi `followpos`. 3) Mulai Dstates = {firstpos(akar)}. 4) Untuk setiap S dan a ∈ Σ, hitung U = ⋃_{p ∈ S, label(p)=a} followpos(p), lalu tambahkan jika U baru. 5) S ∈ F jika memuat posisi `#`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Lanjutkan `((a₁|b₂)* · a₃ · b₄ · b₅) · #₆`: dari `(a₁|b₂)*`, lastpos={1,2}, firstpos={1,2} → followpos(1) dan followpos(2) mendapat {1,2}. Dari `(a₁|b₂)* · a₃`, lastpos={1,2}, firstpos={3} → followpos(1)=followpos(2)={1,2,3}. Dari `· b₄`, followpos(3)={4}; `· b₅`, followpos(4)={5}; `· #₆`, followpos(5)={6}. State awal A = firstpos(akar) = {1,2,3}. Dari A pada 'a' (pos 1,3): followpos(1)∪followpos(3) = {1,2,3,4} = B; pada 'b' (pos 2): followpos(2) = {1,2,3} = A. Dari B pada 'b' (pos 2,4) → {1,2,3,5} = C; dari C pada 'b' (pos 2,5) → {1,2,3,6} = D ∈ F. Hanya 4 state DFA langsung! Latihan: Lengkapi transisi pada 'a' untuk state B, C, dan D.</p>
<h4>Batas Cakupan</h4>
<p>Khusus DFA langsung berbasis pohon sintaks; minimisasi tetap dapat dilakukan (Bab 14).</p>
<h4>Keterkaitan</h4>
<p>Teknik inti pembangkit lexer komersial dan akademis (Bab 16.D–E).</p>
<h4>Kesalahan umum</h4>
<p>Lupa memeriksa posisi `#` pada state terima F, atau memanggil `followpos` untuk `#` (sebenarnya `followpos(#) = ∅`).</p>
</details>
<details>
<summary><h3>D. Turunan Brzozowski (D_a(R)): Definisi Aljabar dan Ketertutupan hingga ACI</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan metode Janusz Brzozowski (1964), yang membangun DFA langsung secara aljabar dengan mendiferensiasi regex.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung turunan Brzozowski D_a(R) secara rekursif dan membangun DFA dari himpunan ekspresi turunan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Turunan bahasa: D_a(L) = {w ∈ Σ* | aw ∈ L} (sisa bahasa setelah mengonsumsi awalan a).</li>
<li>Aturan struktural: D_a(∅)=∅, D_a(ε)=∅, D_a(b)=ε jika b=a (atau ∅ jika b≠a), D_a(R+S)=D_a(R)+D_a(S).</li>
<li>Produk dan bintang: D_a(RS) = D_a(R)S + ν(R)D_a(S), dengan ν(R)=ε jika ε∈L(R) (dan ∅ jika tidak); D_a(R*) = D_a(R)R*.</li>
<li>Rujukan: Brzozowski (1964, Derivatives of Regular Expressions, J. ACM 11(4):481–494); Owens, Reppy &amp; Turon (2009, Regular-expression derivatives reexamined, J. Funct. Program. 19(2):173–190).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Turunan Brzozowski D_a(R) menghasilkan regex yang bahasanya tepat sisa string setelah simbol `a` dibaca. Brzozowski (1964) membuktikan bahwa semua turunan berulang D_w(R) berjumlah BERHINGGA jika disederhanakan modulo hukum Asosiatif, Komutatif, dan Idempoten (ACI) pada `+`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan `nullable` ν(R) ∈ {ε, ∅}. 2) State awal DFA ialah ekspresi R. 3) Untuk setiap state S dan a ∈ Σ, hitung S' = D_a(S), lalu sederhanakan dengan ACI dan identitas ∅/ε. 4) S menjadi state terima jika ν(S) = ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk R = a*b atas Σ = {a, b}: ν(R) = ∅ (bukan terima). Turunan terhadap 'a': D_a(a*b) = D_a(a*)b + ν(a*)D_a(b) = (εa*)b + ε·∅ = a*b = R! Turunan terhadap 'b': D_b(a*b) = D_b(a*)b + ε·D_b(b) = ∅·b + ε = ε (state baru S₁, ν(ε) = ε ∈ F!). Dari S₁ = ε: D_a(ε) = ∅, D_b(ε) = ∅ (state trap S₂). Selesai: 3 state {a*b, ε, ∅}! Latihan: Hitung D_a(ab + ac) dan D_b(ab + ac) lalu periksa kesamaan faktornya.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada regex standar (mendukung komplemen/irisan secara alami!); implementasi produksi penuh tidak dibahas rinci.</p>
<h4>Keterkaitan</h4>
<p>Alternatif modern bagi konstruksi Thompson dan Pohon Sintaks, populer pada kompilator fungsional.</p>
<h4>Kesalahan umum</h4>
<p>Lupa suku `ν(R)D_a(S)` pada turunan konkatenasi, atau tidak menormalisasi ACI sehingga jumlah state turunan membengkak tak berujung.</p>
</details>
<details>
<summary><h3>E. Perbandingan Empiris: Thompson+Subset vs Pohon Sintaks vs Brzozowski</h3></summary>
<p><strong>Catatan:</strong> Membandingkan tiga jalur utama kompilasi Regex → DFA berdasarkan jumlah state perantara, waktu kompilasi, dan kemudahan ekstensi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih algoritma konversi Regex → DFA sesuai kebutuhan sistem (lexer, firewall, atau mesin regex).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Thompson + Subset Construction: memakai ε-NFA berukuran O(|R|), cocok jika memerlukan opsi jatuh balik (*fallback*) ke simulasi NFA.</li>
<li>Pohon Sintaks (`followpos`): langsung membangun DFA tanpa ε-NFA, umumnya dengan lebih sedikit state sebelum minimisasi.</li>
<li>Turunan Brzozowski: mendukung operator perluasan (irisan `&amp;` dan komplemen `¬` di dalam regex) tanpa konstruksi produk terpisah.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.9; Owens, Reppy &amp; Turon (2009, J. Funct. Program. 19(2):173–190).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketiga metode menghasilkan DFA dengan bahasa persis sama (setelah diminimisasi di Bab 14 akan isomorfik!). Bedanya pada representasi perantara: Thompson menghasilkan graf NFA yang dapat disimulasikan tanpa determinisasi, Pohon Sintaks menyingkat kompilasi DFA untuk lexer, dan Brzozowski unggul untuk regex berekstensi Boolean.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika pola berisiko ledakan state 2^k, pilih Thompson + simulasi NFA. 2) Untuk pembangkit lexer konvensional (+, ·, *), pilih Pohon Sintaks (`followpos`). 3) Jika spesifikasi memakai irisan/negasi (seperti validasi protokol), pilih Brzozowski.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk R = (a + b)*abb: Thompson membuat 11 state ε-NFA sebelum Subset Construction menghasilkan 4 state DFA; Pohon Sintaks langsung membuat 4 state DFA dengan 6 posisi daun; Brzozowski langsung menghasilkan 4 kelas turunan {(a+b)*abb, (a+b)*abb + bb, (a+b)*abb + b, (a+b)*abb + ε}. Latihan: Bandingkan jumlah state perantara pada R = (0 + 1)*01 antara Thompson (10 state ε-NFA) dan Pohon Sintaks (5 posisi daun).</p>
<h4>Batas Cakupan</h4>
<p>Membahas komparasi arsitektural algoritma kompilasi; benchmark perangkat keras spesifik di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Merangkum Bab 7 dan Bab 9 sebelum Tata Bahasa Reguler (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Mengira DFA hasil Pohon Sintaks atau Brzozowski pasti minimal; minimisasi Bab 14 mungkin masih diperlukan untuk menggabungkan state ekuivalen.</p>
</details>
</details>

<details>
<summary><h2>Bab 10: Tata Bahasa Reguler (Regular Grammars) dan Jembatan ke CFG</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas tata bahasa kanan/kiri-linear, konversi dua arah dengan NFA/DFA, dan batasnya terhadap CFG (Buku 13).</p>
<details>
<summary><h3>A. Tata Bahasa Kanan-Linear (Right-Linear) dan Kiri-Linear (Left-Linear)</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan tata bahasa Tipe-3 dengan posisi non-terminal terbatas pada aturan produksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan produksi kanan-linear, kiri-linear, dan campuran yang tidak reguler.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tupel G = (V, T, S, P): non-terminal V, terminal T, simbol awal S, aturan produksi P.</li>
<li>Kanan-linear: A → xB atau A → x (A, B ∈ V; x ∈ T*); paling banyak satu non-terminal di ujung kanan.</li>
<li>Kiri-linear: A → Bx atau A → x; mencampur produksi kiri dan kanan-linear berbahaya!</li>
<li>Rujukan: Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 3 §3.3 (Definisi 3.3–3.4); Hopcroft &amp; Ullman (1979, Ed. 1, ISBN 978-0201029888) Bab 9 §9.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tata bahasa reguler G = (V, T, S, P) memiliki produksi yang seluruhnya kanan-linear (A → xB | x) atau seluruhnya kiri-linear (A → Bx | x). Campuran keduanya (misal S → aSb atau S → aA dan A → Sb) dapat keluar dari kelas reguler menjadi bebas konteks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa α → β ∈ P. 2) Pastikan α tepat satu non-terminal A ∈ V. 3) Jika non-terminal pada β selalu di ujung kanan, G kanan-linear; jika selalu di ujung kiri, G kiri-linear; jika di tengah atau arahnya bercampur, G bukan reguler.</p>
<h4>Contoh &amp; latihan</h4>
<p>G₁: S → aS | bA | ε, A → aA | bS hanya menaruh non-terminal di ujung kanan, jadi kanan-linear (string dengan jumlah 'b' genap). G₂: S → aSb | ε bukan kanan/kiri-linear karena S di tengah (menghasilkan {a^n b^n}, non-reguler!). G₃: S → aA, A → Sb mencampur arah (menghasilkan {a^n b^n}). Latihan: Apakah S → abS | ba | ε reguler? (kunci: Ya, kanan-linear).</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada tata bahasa Tipe-3; CFG dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan tata bahasa sebagai pembangkit dengan otomata sebagai pengenal (Bab 2–5).</p>
<h4>Kesalahan umum</h4>
<p>Mengira campuran aturan kiri dan kanan-linear tetap menghasilkan bahasa reguler.</p>
</details>
<details>
<summary><h3>B. Konversi DFA/NFA ke Tata Bahasa Kanan-Linear dan Sebaliknya</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kesetaraan bahasa tata bahasa kanan-linear dan bahasa reguler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi DFA menjadi tata bahasa kanan-linear dan tata bahasa kanan-linear menjadi NFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>DFA → kanan-linear: tiap state q_i menjadi non-terminal V_i; δ(q_i, a) = q_j menjadi V_i → aV_j; tiap f ∈ F menambah f → ε.</li>
<li>Kanan-linear → NFA: normalkan produksi menjadi A → aB atau A → a (pecah x sepanjang &gt; 1 dengan state perantara).</li>
<li>State awal DFA q₀ menjadi simbol awal S.</li>
<li>Rujukan: Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 3 §3.3 (Teorema 3.3–3.4); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 3 §3.2 &amp; Bab 5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk DFA M = (Q, Σ, δ, q₀, F), tata bahasa kanan-linear G = (Q, Σ, q₀, P), dengan P = {q → aq' | δ(q, a) = q'} ∪ {f → ε | f ∈ F}, menghasilkan L(G) = L(M). Produksi A → aB menjadi transisi NFA B ∈ δ(A, a).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) DFA → G: tiap q ∈ Q menjadi non-terminal; tulis q → ap untuk δ(q, a) = p; tambahkan f → ε untuk semua f ∈ F. 2) G → NFA: tiap A ∈ V menjadi state dan tambahkan state terima tunggal q_f; A → aB menjadi B ∈ δ(A, a), A → a menjadi q_f ∈ δ(A, a), dan A → ε menjadi q_f ∈ δ(A, ε).</p>
<h4>Contoh &amp; latihan</h4>
<p>DFA 2 state penerima jumlah '1' ganjil (Q={q₀, q₁}, F={q₁}): q₀ —0→ q₀, q₀ —1→ q₁, q₁ —0→ q₁, q₁ —1→ q₀. Tata bahasa: q₀ → 0q₀ | 1q₁, q₁ → 0q₁ | 1q₀ | ε. Uji '101': q₀ ⇒ 1q₁ ⇒ 10q₁ ⇒ 101q₀ (gagal); '100': q₀ ⇒ 1q₁ ⇒ 10q₁ ⇒ 100q₁ ⇒ 100 (diterima!). Latihan: Konversikan S → 0A | 1S, A → 1B | ε, B → 0S menjadi NFA 4 state.</p>
<h4>Batas Cakupan</h4>
<p>Khusus tata bahasa kanan-linear; kiri-linear dibahas di Subbab C.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi ekuivalensi mesin, ekspresi, dan tata bahasa reguler sebelum rangkuman Bab 18.A.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menambahkan f → ε untuk setiap state terima f ∈ F saat mengubah DFA menjadi tata bahasa kanan-linear.</p>
</details>
<details>
<summary><h3>C. Konversi Tata Bahasa Kiri-Linear melalui Pembalikan (Reversal)</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa tata bahasa kiri-linear menghasilkan bahasa reguler melalui pembalikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi tata bahasa kiri-linear menjadi kanan-linear (dan NFA) tanpa mengubah bahasanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembalikan: membalik ruas kanan tiap produksi G kiri-linear menghasilkan tata bahasa kanan-linear G^R.</li>
<li>L(G^R) = (L(G))^R; karena REG tertutup terhadap pembalikan (Bab 11.C), L(G) juga reguler.</li>
<li>NFA langsung dapat dibangun dengan membalik arah panah transisi.</li>
<li>Rujukan: Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 3 §3.3 (Teorema 3.5); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.2.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Produksi kiri-linear A → Bx menghasilkan string dari kanan ke kiri. Membalik ruas kanan menjadi A → x^R B menghasilkan tata bahasa kanan-linear G^R dengan L(G^R) = (L(G))^R. Membalik NFA G^R menghasilkan NFA untuk L(G).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil G = (V, T, S, P) kiri-linear. 2) Balik ruas kanan: A → Bx menjadi A → x^R B, dan A → x menjadi A → x^R. 3) Bangun NFA N_R untuk G^R. 4) Balik panah N_R dan tukar state awal-terima (tambahkan state awal baru jika F &gt; 1).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji G: S → S0 | A1, A → A0 | ε. Pembalikan memberi G^R: S → 0S | 1A, A → 0A | ε (kanan-linear, L(G^R) = 0*10*). Maka L(G) = (0*10*)^R = 0*10*! Untuk G₂: S → Sab | a menjadi G₂^R: S → baS | a (L = (ba)*a), sehingga L(G₂) = a(ab)*. Latihan: Tentukan L(G) untuk S → Sa | Bb, B → Bb | ε.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku hanya jika seluruh produksi kiri-linear.</p>
<h4>Keterkaitan</h4>
<p>Memakai ketertutupan terhadap pembalikan yang dibahas di Bab 11.C.</p>
<h4>Kesalahan umum</h4>
<p>Lupa membalik urutan x menjadi x^R pada A → Bx (misal menulis A → xB).</p>
</details>
<details>
<summary><h3>D. Perbandingan Kekuatan: Tata Bahasa Reguler vs CFG Sederhana</h3></summary>
<p><strong>Catatan:</strong> Membandingkan kemampuan tata bahasa reguler dan CFG untuk pola bersarang atau berpasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali sintaksis yang cukup memakai tata bahasa reguler (token) dan yang memerlukan CFG (ekspresi bersarang).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Token leksikal (identifier, angka, komentar tak bersarang) cukup memakai tata bahasa reguler.</li>
<li>Struktur bersarang seimbang seperti tanda kurung `( ...)`, blok `begin ... end`, dan ekspresi aritmetika memerlukan CFG non-reguler.</li>
<li>Tata bahasa kanan-linear selalu dapat dibuat tidak ambigu lewat DFA.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.1.1 &amp; Bab 4 §4.2; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Spesifikasi leksikal memakai tata bahasa reguler/regex; pemindaian berwaktu linear O(n) dan bermemori O(1). Struktur tak terbatas seperti S → (S) | SS | ε memerlukan kemampuan menghitung tak terbatas (tumpukan PDA), yang dimiliki CFG.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa apakah kedalaman bersarang dibatasi konstanta k (jika ya, masih reguler!). 2) Kedalaman tak terbatas dengan sisi kiri-kanan simetris/seimbang menunjukkan CFG. 3) Pisahkan spesifikasi token (lexer) dan sintaks (parser).</p>
<h4>Contoh &amp; latihan</h4>
<p>L_maks2 = tanda kurung seimbang dengan kedalaman ≤ 2 (misal `(())`, `()()`): cukup 3 state DFA ({d=0, d=1, d=2}) dan kanan-linear. L_seimbang dengan kedalaman tak terbatas bukan reguler dan memerlukan CFG S → (S)S | ε. Latihan: Mengapa komentar C `/* ... */` (tak bersarang) reguler, sedangkan komentar bersarang OCaml `(* ... *)` tidak reguler?</p>
<h4>Batas Cakupan</h4>
<p>Teknik parsing CFG (FIRST/FOLLOW, LL(1), LR(0), SLR, LALR) dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan batas Bab 16 (Lexer) Buku 12 dan parser Buku 13.</p>
<h4>Kesalahan umum</h4>
<p>Mengira komentar tak bersarang `/* ... */` memerlukan CFG hanya karena memiliki pembuka dan penutup.</p>
</details>
<details>
<summary><h3>E. Batas Cakupan Tata Bahasa Reguler terhadap Buku 13 (CFG dan Parsing)</h3></summary>
<p><strong>Catatan:</strong> Menegaskan batas materi Buku 12 dan Buku 13 pada Rumpun Teori Komputasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan peralihan dari tata bahasa reguler ke CFG, PDA, dan parsing LL/LR di Buku 13.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Buku 12 mencakup tata bahasa Tipe-3 (kanan- dan kiri-linear).</li>
<li>Buku 13 mencakup CFG umum (A → α dengan α ∈ (V ∪ T)*), pohon parse, penghapusan ambiguitas, CNF, PDA, serta parser LL dan LR.</li>
<li>Alur kompilator: Aliran karakter → Lexer (Buku 12: DFA/Regex) → Aliran token → Parser (Buku 13: CFG/LL/LR).</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.1 &amp; Bab 4 §4.1; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5 §5.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam kompilator, Buku 12 menangani analisis leksikal: mengubah teks sumber menjadi token dengan DFA/NFA/Regex. Buku 13 menerima token untuk membangun pohon sintaks dengan CFG dan parser LL/LR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pola datar/berhingga ditangani di Buku 12. 2) Derivasi CFG umum, penghapusan rekursi kiri untuk LL(1), atau tabel aksi-goto LR(1) dirujuk ke Buku 13. 3) Jaga batas ini konsisten dalam desain sistem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `x1 + 23 * (y - 4)`: Lexer Buku 12 memecahnya menjadi 9 token (`ID(x1)`, `PLUS`, `NUM(23)`, `MUL`, `LPAREN`, `ID(y)`, `MINUS`, `NUM(4)`, `RPAREN`) memakai DFA token; Parser Buku 13 menyusun pohon ekspresi berdasarkan prioritas `*` atas `+`. Latihan: Hitung jumlah token lexer untuk `if (a &lt;= 10) b = a + 1;`.</p>
<h4>Batas Cakupan</h4>
<p>Tidak membahas konstruksi CFG atau parsing LL/LR.</p>
<h4>Keterkaitan</h4>
<p>Menetapkan batas Buku 12 dan Buku 13 sebelum sifat ketertutupan (Bab 11) dan Pumping Lemma (Bab 12).</p>
<h4>Kesalahan umum</h4>
<p>Mencampur tata bahasa reguler dengan parsing top-down LL(k) dalam desain lexer.</p>
</details>
</details>

<details>
<summary><h2>Bab 11: Sifat Ketertutupan (Closure Properties) Bahasa Reguler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan ketertutupan REG terhadap operasi Boolean, pembalikan, homomorfisma, dan substitusi.</p>
<details>
<summary><h3>A. Ketertutupan Operasi Boolean: Gabungan, Irisan (Konstruksi Produk), dan Komplemen</h3></summary>
<p><strong>Catatan:</strong> Jika L₁ dan L₂ reguler, L₁ ∪ L₂, L₁ ∩ L₂, dan L̄₁ juga reguler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun DFA produk (Q₁ × Q₂) untuk irisan/gabungan dan DFA komplemen dari dua DFA lengkap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Komplemen L̄ = Σ* \ L: pada DFA lengkap, ganti F dengan Q \ F (δ wajib total!).</li>
<li>Produk DFA: Q = Q₁ × Q₂, q₀ = (q₀₁, q₀₂), δ((p, q), a) = (δ₁(p, a), δ₂(q, a)).</li>
<li>State terima: F_∩ = F₁ × F₂; F_∪ = (F₁ × Q₂) ∪ (Q₁ × F₂).</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.1 (Teorema 1.25) &amp; §1.2; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.2.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstruksi produk menjalankan M₁ dan M₂ sinkron pada masukan yang sama. Jumlah state paling banyak |Q₁| × |Q₂|, tetapi cukup membangun state terjangkau dari (q₀₁, q₀₂). Komplemen mempertahankan |Q| jika trap state sudah eksplisit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan M₁ dan M₂ DFA lengkap atas alfabet Σ yang sama. 2) Untuk komplemen M₁, pertahankan Q, Σ, δ, q₀, dan ganti F₁ dengan Q₁ \ F₁. 3) Untuk irisan/gabungan, mulai dari (q₀₁, q₀₂), hitung δ((p, q), a) = (δ₁(p, a), δ₂(q, a)) untuk tiap a ∈ Σ. Terima (p, q) jika p ∈ F₁ AND q ∈ F₂ (irisan) atau OR (gabungan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan M₁ mengenali jumlah '0' genap (2 state: p₀∈F₁, p₁) dan M₂ jumlah '1' genap (2 state: q₀∈F₂, q₁). Produk M₁∩M₂ punya 2 × 2 = 4 state: {(p₀,q₀), (p₀,q₁), (p₁,q₀), (p₁,q₁)}, dengan F = {(p₀,q₀)}. Baca '0101': (p₀,q₀) —0→ (p₁,q₀) —1→ (p₁,q₁) —0→ (p₀,q₁) —1→ (p₀,q₀) ∈ F! Latihan: Tentukan himpunan F pada produk yang sama untuk L₁ ∪ L₂.</p>
<h4>Batas Cakupan</h4>
<p>Irisan NFA tak dapat dibangun naif hanya dengan F₁ × F₂ tanpa produk keadaan paralel; untuk komplemen, paling aman gunakan DFA lengkap.</p>
<h4>Keterkaitan</h4>
<p>Alat bukti utama untuk menggabungkan syarat reguler pada Bab 12.E dan uji ekuivalensi Bab 14.D.</p>
<h4>Kesalahan umum</h4>
<p>Membalik F menjadi Q \ F pada NFA (salah fatal!) atau DFA tanpa trap state.</p>
</details>
<details>
<summary><h3>B. Ketertutupan Selisih Himpunan (L₁ − L₂) dan Beda Simetris (L₁ ⊕ L₂)</h3></summary>
<p><strong>Catatan:</strong> Ketertutupan selisih dan beda simetris diperoleh dari identitas Boolean pada DFA produk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun pengenal L₁ − L₂ dan L₁ ⊕ L₂ dengan mengubah F pada DFA produk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Identitas selisih: L₁ − L₂ = L₁ ∩ L̄₂.</li>
<li>Identitas beda simetris: L₁ ⊕ L₂ = (L₁ − L₂) ∪ (L₂ − L₁) = (L₁ ∩ L̄₂) ∪ (L̄₁ ∩ L₂).</li>
<li>Pada DFA produk Q₁ × Q₂: F_{−} = F₁ × (Q₂ \ F₂) dan F_{⊕} = {(p, q) | (p ∈ F₁) ≠ (q ∈ F₂)}.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.2.1 (Teorema 4.8); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena REG tertutup terhadap irisan dan komplemen, REG juga tertutup terhadap selisih L₁ − L₂ dan beda simetris L₁ ⊕ L₂. Keduanya cukup dibangun dengan satu DFA produk Q₁ × Q₂ lengkap dan kondisi F yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun DFA produk lengkap M₁ dan M₂ (|Q₁| × |Q₂| state). 2) Untuk L₁ − L₂, terima (p, q) jika p ∈ F₁ dan q ∉ F₂. 3) Untuk L₁ ⊕ L₂, terima (p, q) jika tepat satu dari p ∈ F₁ atau q ∈ F₂ benar (XOR). 4) Uji kekosongan L₁ ⊕ L₂ = ∅ untuk memeriksa L₁ = L₂!</p>
<h4>Contoh &amp; latihan</h4>
<p>Gunakan M₁ (jumlah '0' genap, 2 state) dan M₂ (jumlah '1' genap, 2 state) dari Subbab A. Untuk L₁ − L₂ (jumlah '0' genap TETAPI jumlah '1' ganjil), F_{−} = {(p₀, q₁)}. Untuk L₁ ⊕ L₂ (tepat satu syarat genap terpenuhi), F_{⊕} = {(p₀, q₁), (p₁, q₀)}. String '011' memiliki 1 buah '0' (ganjil) dan 2 buah '1' (genap) → berakhir di (p₁, q₀) ∈ F_{⊕}! Latihan: Tentukan apakah ε ∈ (L₁ − L₂) dan ε ∈ (L₁ ⊕ L₂).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk operasi antarbahasa reguler; CFL pada Buku 13 TIDAK tertutup terhadap komplemen maupun selisih!</p>
<h4>Keterkaitan</h4>
<p>Konstruksi L₁ ⊕ L₂ menjadi dasar uji kesetaraan dua DFA (L₁ = L₂ ↔ L₁ ⊕ L₂ = ∅) di Bab 14.D.</p>
<h4>Kesalahan umum</h4>
<p>Lupa bahwa M₁ dan M₂ harus DFA lengkap sebelum menerapkan kondisi `q ∉ F₂` pada produk.</p>
</details>
<details>
<summary><h3>C. Ketertutupan terhadap Pembalikan (Reversal L^R) pada NFA dan Regex</h3></summary>
<p><strong>Catatan:</strong> Pembalikan string dalam bahasa reguler tetap menghasilkan bahasa reguler, melalui dua metode konstruktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun pengenal L^R dengan membalik regex atau arah transisi otomata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Metode Regex (induktif): a^R = a, ε^R = ε, ∅^R = ∅, (R₁ + R₂)^R = R₁^R + R₂^R, (R₁R₂)^R = R₂^R R₁^R, (R₁*)^R = (R₁^R)*.</li>
<li>Metode Otomata: balik semua panah transisi NFA; jadikan F lama himpunan awal (hubungkan dari state awal baru q_new via ε), dan {q₀} lama state terima tunggal.</li>
<li>Aplikasi klasik: ubah syarat prefiks menjadi sufiks, atau sebaliknya.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.2.2 (Teorema 4.10–4.11); Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 4 §4.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika L dikenali otomata berhingga, L^R = {w^R | w ∈ L} juga dikenali otomata berhingga. Membalik panah DFA umumnya menghasilkan NFA (satu state dapat menerima banyak panah berlabel sama dan F dapat berisi beberapa state), sehingga hasilnya ε-NFA.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pada Regex, balik urutan konkatenasi (R₁R₂)^R = R₂^R R₁^R secara rekursif hingga atom. 2) Pada Otomata, balik setiap panah p —a→ q menjadi q —a→ p; buat state awal baru q_s dengan panah ε ke seluruh state F lama; tetapkan F_baru = {q₀ lama}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitung R^R untuk R = (0 + 1)*01: (R)^R = (01)^R ((0+1)*)^R = 10(0 + 1)*! Pada DFA 3 state untuk 'diakhiri 01' (q₀ —0→ q₁ —1→ q₂∈F), membalik panah dan menukar awal-akhir menghasilkan NFA yang mulai dari q₂ —1→ q₁ —0→ q₀∈F_baru (yaitu 'diawali 10'!). Latihan: Hitung ekspresi reguler untuk L^R jika R = a(ba)* + b.</p>
<h4>Batas Cakupan</h4>
<p>Bahasa reguler tertutup terhadap pembalikan; bahasa simetris terhadap pembalikan (palindrom w = w^R) umumnya bukan reguler (Bab 12.C).</p>
<h4>Keterkaitan</h4>
<p>Dasar pembuktian tata bahasa kiri-linear pada Bab 10.C dan algoritma minimisasi Brzozowski (membalik–determinisasi–membalik–determinisasi).</p>
<h4>Kesalahan umum</h4>
<p>Lupa menukar urutan faktor pada `(R₁R₂)^R = R₂^R R₁^R` atau menambah state awal baru saat |F| &gt; 1.</p>
</details>
<details>
<summary><h3>D. Homomorfisma h(L) dan Homomorfisma Invers h⁻¹(L) sebagai Alat Bukti</h3></summary>
<p><strong>Catatan:</strong> Pemetaan simbol-ke-string dan kebalikannya dapat mentransformasi bahasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung h(L) dan h⁻¹(L), serta membuktikan ketertutupan REG terhadap keduanya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Homomorfisma h: Σ* → Δ* ditentukan oleh h(a) ∈ Δ* untuk tiap a ∈ Σ, dengan h(a₁...a_n) = h(a₁)...h(a_n).</li>
<li>Ketertutupan h(L): ganti setiap simbol daun `a` pada ekspresi reguler R dengan string `h(a)`.</li>
<li>Homomorfisma invers h⁻¹(L) = {w ∈ Σ* | h(w) ∈ L}; buktikan ketertutupan dengan DFA L pada blok h(a): δ'(q, a) = δ*(q, h(a)).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.2.3–4.2.4 (Teorema 4.14 &amp; 4.16); Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 4 §4.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Homomorfisma memperluas h: Σ → Δ* menjadi pemetaan antar-string. Untuk h(L) reguler, substitusikan h(a) ke ekspresi reguler L. Untuk h⁻¹(L) reguler, ambil DFA M untuk L dan definisikan DFA M' atas Σ dengan transisi δ'(q, a) = δ_M*(q, h(a)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk h(L), ambil regex R dari L; ganti tiap a dengan string h(a) (atau ε jika h(a) = ε). 2) Untuk h⁻¹(L), ambil DFA M = (Q, Δ, δ, q₀, F); bangun M' = (Q, Σ, δ', q₀, F), dengan δ'(q, a) = δ*(q, h(a)) untuk setiap q ∈ Q dan a ∈ Σ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan h: {a, b}* → {0, 1}* dengan h(a) = '01' dan h(b) = 'ε'. Jika L₁ = (a + b)*ab, maka h(L₁) = (01 + ε)*01·ε = (01)+. Misalkan L₂ = {w ∈ {0, 1}* | w = (00 + 1)*}; DFA M₂ punya 2 state (q₀ awal/terima, q₁ menunggu '0' kedua; '1' di q₀→q₀, di q₁→q_dead). Untuk M': δ'(q₀, a) = δ*(q₀, '01') = q_dead (karena '0' ke q₁, '1' ke q_dead!), δ'(q₀, b) = δ*(q₀, ε) = q₀. Jadi h⁻¹(L₂) = b*! Latihan: Hitung h⁻¹((01)*) untuk h(a)='01', h(b)='10'.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada homomorfisma string; penerapannya untuk membuktikan bahasa non-reguler bersama Pumping Lemma dibahas di Bab 12.E.</p>
<h4>Keterkaitan</h4>
<p>Teknik pembuktian kuat dalam teori bahasa formal untuk mereduksi bahasa rumit ke bahasa standar.</p>
<h4>Kesalahan umum</h4>
<p>Mengira h⁻¹(L) membalik string atau mensubstitusikan string terbalik di regex; h⁻¹ diuji lewat δ*(q, h(a)) pada DFA!</p>
</details>
<details>
<summary><h3>E. Substitusi Reguler dan Aplikasi Ketertutupan pada Verifikasi Protokol</h3></summary>
<p><strong>Catatan:</strong> Substitusi bahasa dan sifat ketertutupan diterapkan untuk verifikasi sistem.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan substitusi s(L) dan memodelkan verifikasi keamanan/kepatuhan sistem state berhingga memakai irisan dan komplemen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Substitusi s: Σ → REG memetakan tiap a ∈ Σ ke bahasa reguler s(a) (homomorfisma adalah kasus khusus |s(a)| = 1).</li>
<li>Ketertutupan: ganti tiap daun `a` pada regex L dengan regex s(a) untuk membuktikan s(L) reguler.</li>
<li>Verifikasi protokol (model checking sederhana): L_sistem ∩ L_larangan = ∅ berarti sistem bebas dari jejak terlarang.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.2 &amp; §4.3; Baier &amp; Katoen (2008, Principles of Model Checking, ISBN 978-0262026499) Bab 2 &amp; Bab 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Substitusi reguler mengganti tiap simbol string dengan sembarang string dari bahasa reguler s(a). Pada verifikasi perangkat lunak atau protokol komunikasi berhingga, semua jejak eksekusi valid membentuk bahasa reguler L_sys dan jejak pelanggaran membentuk L_bad. Sistem aman jika dan hanya jika L_sys ∩ L_bad = ∅.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk s(L), tulis regex R untuk L, lalu ganti tiap `a` dengan `(R_a)` di mana L(R_a) = s(a). 2) Modelkan perilaku sistem sebagai DFA M_sys dan aturan wajib sebagai DFA M_spec. 3) Hitung produk M_sys ∩ M̄_spec (Bab 11.A–B) dan uji kekosongan grafnya (Bab 14.E).</p>
<h4>Contoh &amp; latihan</h4>
<p>Protokol transaksi memakai alfabet {REQ, ACK, FAIL}. Aturan keamanan melarang dua FAIL berturut-turut tanpa REQ di antaranya (L_bad = Σ*·FAIL·FAIL·Σ*, 3 state). Jika M_sys punya 4 state, DFA produk M_sys ∩ M_bad memiliki paling banyak 4 × 3 = 12 state; jika tak ada state terima terjangkau dari state awal produk, protokol bebas galat ganda! Latihan: Jika s(0) = a+ dan s(1) = b*, tentukan s((01)*) (kunci: (a+ b*)*).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada properti keamanan berjangka waktu berhingga (*safety properties* pada string berhingga); properti keaktifan tak berhingga (*liveness* / LTL) memerlukan otomata Büchi di luar cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sifat ketertutupan (Bab 11) dengan algoritma keputusan kekosongan DFA (Bab 14.E).</p>
<h4>Kesalahan umum</h4>
<p>Menguji L_sys ⊆ L_spec dengan memeriksa M_sys ∩ M_spec ≠ ∅ (salah! Inklusi L_sys ⊆ L_spec ekuivalen dengan L_sys ∩ L̄_spec = ∅).</p>
</details>
</details>

<details>
<summary><h2>Bab 12: Bahasa Non-Reguler dan Lema Pemompaan (Pumping Lemma)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas memori O(1) otomata berhingga, bukti Pumping Lemma, pemilihan string uji, dan jebakan kuantor.</p>
<details>
<summary><h3>A. Intuisi Prinsip Sarang Merpati (Pigeonhole Principle) pada State Berhingga</h3></summary>
<p><strong>Catatan:</strong> Secara geometris, DFA ber-state p pasti mengulang state saat membaca string sepanjang ≥ p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan keberadaan siklus pada lintasan DFA untuk string |s| ≥ p.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jumlah state DFA berhingga p = |Q|.</li>
<li>Membaca s sepanjang n ≥ p mengunjungi n + 1 posisi state (q₀ = r₀, r₁, ..., r_n).</li>
<li>Prinsip Sarang Merpati: n + 1 ≥ p + 1 kunjungan ke p state memaksa r_j = r_k untuk 0 ≤ j &lt; k ≤ p (siklus pertama!).</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.4 (Teorema 1.70); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.1.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tanpa memori eksternal selain p state, DFA yang memproses |s| ≥ p mengulang state dalam p + 1 langkah pertama. Substring y di antara kunjungan ke state yang sama membentuk siklus tertutup yang dapat dipompa nol atau berkali-kali.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan p = |Q|. 2) Amati p + 1 state pertama: r₀, r₁, ..., r_p. 3) Dari p state, pasti ada 0 ≤ j &lt; k ≤ p dengan r_j = r_k. 4) Pecah s = xyz, |x| = j, |y| = k − j ≥ 1, sehingga |xy| = k ≤ p.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika DFA memiliki p = 4 state dan menerima s = '00001' (panjang 5 ≥ 4), 5 langkah pertama mengunjungi 5 state (r₀..r₄) dari 4 state. Pasti ada pengulangan (misal r₁ = r₃); substring y (panjang 2, |xy| = 3 ≤ 4) dapat dihapus (i=0 → panjang 3) atau digandakan (i=2 → panjang 7), dan DFA tetap berakhir di state terima yang sama! Latihan: Pada DFA p = 5 state, berapa panjang string minimum yang dijamin memicu siklus?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada intuisi siklus DFA; kuantor formal dibahas di Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan pemahaman visual untuk bukti kontradiksi dengan Pumping Lemma.</p>
<h4>Kesalahan umum</h4>
<p>Mengira siklus baru terjadi di sembarang bagian string |s|; siklus pertama PASTI terjadi dalam p karakter awal (|xy| ≤ p).</p>
</details>
<details>
<summary><h3>B. Pernyataan Formal Lema Pemompaan (|xy| ≤ p, |y| ≥ 1, xy^i z ∈ L) dan Urutan Kuantor</h3></summary>
<p><strong>Catatan:</strong> Merumuskan Lema Pemompaan sebagai permainan kontradiksi dengan urutan kuantor ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan kuantor ∀/∃ Lema Pemompaan dan negasinya untuk membuktikan L non-reguler.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan formal: Jika L reguler, maka ∃p ≥ 1 sehingga ∀s ∈ L dengan |s| ≥ p, ∃x, y, z dengan s = xyz yang memenuhi: (1) |xy| ≤ p, (2) |y| ≥ 1, (3) ∀i ≥ 0, xy^i z ∈ L.</li>
<li>Permainan Adversary (Lawan vs Anda): Lawan memilih p; ANDA memilih s ∈ L (|s| ≥ p); Lawan memilih pemecahan x, y, z; ANDA memilih i ≥ 0 sehingga xy^i z ∉ L.</li>
<li>Tiga syarat harus dipenuhi, terutama |xy| ≤ p yang mengunci y di prefiks!</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.4 (Teorema 1.70); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.1.1 (Teorema 4.1).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lema Pemompaan adalah implikasi satu arah: Reguler ⇒ Dapat Dipompa. Untuk membuktikan L TIDAK reguler, negasikan konsekuennya: untuk SEMUA p ≥ 1, temukan SATU s ∈ L (|s| ≥ p) sehingga untuk SEMUA pemecahan legal xyz (|xy| ≤ p, |y| ≥ 1), terdapat SATU i ≥ 0 dengan xy^i z ∉ L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Asumsikan L reguler dan misalkan p panjang pemompaan. 2) Pilih s ∈ L sepanjang ≥ p sebagai fungsi p (TIDAK boleh angka tetap seperti p = 5!). 3) Analisis semua y dengan |xy| ≤ p dan |y| ≥ 1. 4) Pilih i (sering i = 0 atau i = 2) dan buktikan xy^i z ∉ L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengapa |xy| ≤ p krusial? Untuk L = {0^n 1^n | n ≥ 0}, pilih s = 0^p 1^p (panjang 2p ≥ p). Syarat |xy| ≤ p memaksa x dan y berada di blok '0' awal (y = 0^k, 1 ≤ k ≤ p)! Tanpa syarat ini, lawan bisa memilih y = '01' di tengah sehingga (01)^i tetap berimbang jika jumlahnya cocok—meski urutannya rusak; pada bahasa lain seperti a* ∪ {0^n 1^n}, |xy| ≤ p menentukan keberhasilan bukti. Latihan: Tuliskan negasi logika lengkap Lema Pemompaan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada logika dan kuantor; contoh terperinci dibahas di Subbab C–F.</p>
<h4>Keterkaitan</h4>
<p>Landasan logis bukti ketidakreguleran di Subbab C, E, dan F.</p>
<h4>Kesalahan umum</h4>
<p>Memilih p konkret (misal p = 10) atau memilih x, y, z sendiri, bukan membuktikan untuk SEMUA pemecahan legal yang mungkin dipilih lawan.</p>
</details>
<details>
<summary><h3>C. Strategi Pemilihan String Uji s pada {0^n 1^n} dan Palindrom</h3></summary>
<p><strong>Catatan:</strong> Melatih pemilihan s(p) agar semua kemungkinan y terjebak di zona homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan bahwa {0^n 1^n | n ≥ 0} dan {w ∈ {0,1}* | w = w^R} bukan bahasa reguler.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Untuk L = {0^n 1^n}: pilih s = 0^p 1^p ∈ L; |xy| ≤ p memaksa y = 0^k (k ≥ 1); pompa i = 2 memberi 0^{p+k} 1^p ∉ L (atau i = 0 memberi 0^{p-k} 1^p ∉ L).</li>
<li>Untuk palindrom L_pal = {w | w = w^R}: pilih s = 0^p 1 0^p (bukan 0^{2p}, yang tetap palindrom saat dipompa!).</li>
<li>s = 0^p 1 0^p memaksa y = 0^k di kiri '1', sehingga 0^{p+k} 1 0^p tidak simetris.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.4 (Contoh 1.73–1.74); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.1.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kunci bukti Lema Pemompaan ialah memilih s ∈ L dengan zona homogen sepanjang ≥ p di awal, pada bagian yang harus seimbang dengan akhir. Syarat |xy| ≤ p lalu memaksa y berada di zona awal, sehingga pemompaan merusak keseimbangan atau simetri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan s ∈ L dan |s| ≥ p. 2) Letakkan bagian kritis sepanjang p di awal agar |xy| ≤ p mengunci y. 3) Nyatakan y dengan k = |y| ≥ 1. 4) Uji i = 0 atau i = 2 dan tunjukkan xy^i z melanggar definisi L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Buktikan L_pal = {w ∈ {0,1}* | w = w^R} non-reguler: jika memilih s = 0^p 0^p = 0^{2p}, y = 0^k dipompa menjadi 0^{2p + (i-1)k}, yang SELALU palindrom! Pilih s = 0^p 1 0^p (panjang 2p + 1 ≥ p, jelas palindrom). Karena |xy| ≤ p, xy berada di blok 0^p pertama, maka y = 0^k (k ≥ 1). Ambil i = 2: xy²z = 0^{p+k} 1 0^p. Karena p + k &gt; p, jumlah nol di kiri '1' berbeda dari kanan, sehingga xy²z ∉ L_pal. Kontradiksi! Latihan: Buktikan L = {ww | w ∈ {0,1}*} non-reguler dengan s = 0^p 1 0^p 1.</p>
<h4>Batas Cakupan</h4>
<p>Khusus bahasa dengan satu pemisah atau simetri langsung; bahasa yang sulit dipecah ditangani dengan ketertutupan (Subbab E).</p>
<h4>Keterkaitan</h4>
<p>Memperkuat intuisi batas bahasa reguler dan bebas konteks (Buku 13).</p>
<h4>Kesalahan umum</h4>
<p>Memilih s ∉ L atau s homogen (seperti 0^{2p}) sehingga pemompaan tetap di L.</p>
</details>
<details>
<summary><h3>D. Jebakan Salah Pakai Lema Pemompaan: Syarat Perlu, Bukan Syarat Cukup!</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kekeliruan konvers dan bahasa non-reguler yang tetap lolos Lema Pemompaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan mengapa lolos Lema Pemompaan TIDAK membuktikan bahasa reguler, serta menguji bahasa non-reguler yang dapat dipompa.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kesalahan konvers: (Reguler ⇒ Dapat Dipompa) TIDAK berarti (Dapat Dipompa ⇒ Reguler).</li>
<li>Contoh tandingan klasik (Jaffe / Sipser Soal 1.54): F = {a^i b^j c^k | i, j, k ≥ 0 dan jika i = 1 maka j = k}.</li>
<li>F memenuhi Lema Pemompaan (p = 2), tetapi bukan bahasa reguler!</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.4 (Soal 1.54); Jaffe (1978, A necessary and sufficient pumping lemma for regular languages, SIGACT News 10(2):48–49).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lema Pemompaan hanya syarat perlu, bukan cukup, bagi kereguleran. Bahasa non-reguler F dapat memenuhi seluruh kondisi jika setiap string panjangnya memiliki substring di prefiks yang bisa dipompa tanpa keluar dari F.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jangan menulis 'Karena s bisa dipompa, maka L reguler'—buktikan kereguleran dengan DFA/NFA/Regex/Ketertutupan. 2) Untuk F = {a^i b^j c^k | jika i=1 maka j=k}, p = 2: jika s mulai dengan satu 'a' (i=1, j=k), pilih y = 'a' (i=0 → syarat i=1 gugur; i≥2 → syarat itu juga gugur!). 3) Buktikan F non-reguler dengan memotongnya dengan a b* c* (Subbab E).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada F = {a^i b^j c^k | jika i=1 maka j=k}, ambil s = a b⁵ c⁵ ∈ F. Dengan p = 2, pilih x = ε, y = 'a', z = b⁵c⁵ (|xy| = 1 ≤ 2, |y| = 1). Untuk i_pump = 0: xy⁰z = b⁵c⁵ (i = 0 ≠ 1, masuk F!). Untuk i_pump = 2: xy²z = a²b⁵c⁵ (i = 2 ≠ 1, masuk F!). Jadi s dapat dipompa, tetapi F TIDAK reguler karena F ∩ ab*c* = {a b^n c^n | n ≥ 0} non-reguler! Latihan: Verifikasi kasus s ∈ F yang dimulai dengan a⁰ (i = 0) atau a² (i ≥ 2).</p>
<h4>Batas Cakupan</h4>
<p>Membahas batas Lema Pemompaan standar; karakterisasi perlu-dan-cukup (if and only if) diberikan Teorema Myhill–Nerode (Bab 13).</p>
<h4>Keterkaitan</h4>
<p>Memotivasi teknik ketertutupan (Subbab E) dan Teorema Myhill–Nerode (Bab 13).</p>
<h4>Kesalahan umum</h4>
<p>Memakai Lema Pemompaan untuk membuktikan suatu bahasa ADALAH reguler.</p>
</details>
<details>
<summary><h3>E. Menggabungkan Sifat Ketertutupan dengan Lema Pemompaan</h3></summary>
<p><strong>Catatan:</strong> Memakai irisan, komplemen, dan homomorfisma untuk mereduksi bahasa rumit menjadi bahasa non-reguler sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ketidakreguleran bahasa seperti {a^i b^j | i ≠ j} atau {w | jumlah a = jumlah b} dengan singkat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Andaikan L reguler; maka L' = L ∩ R (atau komplemen L̄, atau h⁻¹(L)) juga reguler (Bab 11).</li>
<li>Jika L' terbukti non-reguler lewat Lema Pemompaan, asumsi L reguler gugur (kontradiksi).</li>
<li>Contoh: {a^i b^j | i ≠ j} lebih mudah dibuktikan lewat komplemen dan irisan dengan a*b* daripada dipompa langsung.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.1.2 &amp; §4.2; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bahasa non-reguler L sering sulit dipompa langsung karena banyak string pengganggu. Ketertutupan REG terhadap komplemen dan irisan dengan bahasa reguler R menyaring L menjadi bentuk kanonik (seperti {a^n b^n}) yang langsung patah oleh Lema Pemompaan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Andaikan L reguler. 2) Pilih bahasa reguler penyaring R (misal a*b*) atau gunakan komplemen/homomorfisma untuk mengisolasi bagian tak seimbang. 3) Ketertutupan REG (Bab 11) menyatakan hasil transformasi L' juga reguler. 4) Buktikan L' non-reguler dengan Lema Pemompaan → kontradiksi!</p>
<h4>Contoh &amp; latihan</h4>
<p>Buktikan L_neq = {a^i b^j | i ≠ j} non-reguler: andaikan L_neq reguler. Karena REG tertutup terhadap komplemen, L̄_neq reguler. Karena a*b* reguler dan REG tertutup terhadap irisan, L' = L̄_neq ∩ a*b* = {a^n b^n | n ≥ 0} wajib reguler! Padahal {a^n b^n} non-reguler (Subbab C). Kontradiksi! Demikian pula L_eq = {w ∈ {a,b}* | #_a(w) = #_b(w)}: L_eq ∩ a*b* = {a^n b^n}! Latihan: Gunakan metode ini untuk membuktikan F (Subbab D) non-reguler.</p>
<h4>Batas Cakupan</h4>
<p>Bahasa reguler penyaring R HARUS sudah terbukti reguler.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 11 (Ketertutupan) dan Bab 12.C (Pumping Lemma).</p>
<h4>Kesalahan umum</h4>
<p>Memotong L dengan bahasa yang belum tentu reguler (misal {a^n b^n}) lalu mengklaim hasilnya harus reguler.</p>
</details>
<details>
<summary><h3>F. Menguji Ketidakreguleran Bilangan Prima (0^p) dan Bahasa Uner</h3></summary>
<p><strong>Catatan:</strong> Menerapkan Lema Pemompaan pada bahasa beralfabet tunggal (bahasa uner), seperti panjang prima atau kuadrat sempurna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan L_prima = {1^q | q bilangan prima} dan L_kuadrat = {0^{n²} | n ≥ 0} non-reguler.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada bahasa uner (Σ = {1}), setiap y = 1^k hanya mengubah panjang string, bukan pola karakter.</li>
<li>Trik aritmetika untuk L_prima: pilih s = 1^q (q prima ≥ p + 2), lalu pompa i = q + 1 (atau i = k + 1)!</li>
<li>Panjang hasil 1^{q + (i-1)k} = q + qk = q(1 + k), pasti komposit!</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.4 (Contoh 1.77); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.1.2 (Contoh 4.2).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada alfabet tunggal Σ = {0}, bahasa reguler pada akhirnya periodik (deret aritmetika panjang). Himpunan bilangan dengan celah terus membesar (seperti kuadrat sempurna n²) atau tidak periodik (seperti prima) mustahil dikenali otomata berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk L_prima = {1^q | q prima}, andaikan reguler dengan panjang pemompaan p. 2) Pilih prima q ≥ p + 2 (prima tak terhingga), set s = 1^q. 3) Maka y = 1^k dengan 1 ≤ k ≤ p. 4) Pilih i = q + 1: |xy^{q+1}z| = |xz| + (q+1)|y| = (q − k) + (q + 1)k = q + qk = q(1 + k). Karena q ≥ 2 dan 1 + k ≥ 2, hasilnya komposit, sehingga xy^{q+1}z ∉ L_prima!</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji i = q + 1 (misal p = 5, ambil prima q = 7 ≥ 5 + 2): jika lawan memecah 1⁷ dengan k = 3 (y = 111, xz = 1111), untuk i = 7 + 1 = 8, panjang xy⁸z = 4 + 8×3 = 28 = 7 × 4 (komposit!). Untuk L_kuadrat = {0^{n²}}: pilih s = 0^{p²}; maka 1 ≤ k ≤ p, pilih i = 2: panjangnya p² + k. Karena p² &lt; p² + k ≤ p² + p &lt; (p + 1)² = p² + 2p + 1, panjang itu di antara dua kuadrat berurutan, jadi bukan kuadrat! Latihan: Buktikan L = {0^{2^n} | n ≥ 0} non-reguler.</p>
<h4>Batas Cakupan</h4>
<p>Membahas bahasa uner non-reguler; setiap bahasa uner reguler pada akhirnya periodik (Teorema Parikh / deret geometri).</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan batas memori O(1) melarang pengenalan aritmetika non-linear seperti prima dan kuadrat.</p>
<h4>Kesalahan umum</h4>
<p>Memilih i = 2 begitu saja pada L_prima (misalnya q = 7, k = 4 → 7 + 4 = 11 yang masih prima!).</p>
</details>
</details>

<details>
<summary><h2>Bab 13: Relasi Ekuivalensi, Teorema Myhill–Nerode, dan Batas Bawah State</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas relasi indistinguishability ≡_L, pembuktian Teorema Myhill–Nerode sebagai karakterisasi bahasa reguler, dan penentuan jumlah minimum state DFA.</p>
<details>
<summary><h3>A. Relasi Ekuivalensi Indistinguishability ≡_L dan Kelas Ekuivalensi</h3></summary>
<p><strong>Catatan:</strong> Mendefinisikan kapan dua prefiks tidak dapat dibedakan dari keanggotaan bahasa L di masa depan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji x ≡_L y atau menemukan akhiran pemisah (*distinguishing extension*) z sehingga xz ∈ L tetapi yz ∉ L.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi ≡_L: x ≡_L y jika dan hanya jika ∀z ∈ Σ*, (xz ∈ L ↔ yz ∈ L).</li>
<li>Sifat relasi ekuivalensi (refleksif, simetris, transitif) dan kongruensi kanan (x ≡_L y ⇒ xa ≡_L ya).</li>
<li>Indeks relasi (jumlah kelas ekuivalensi [x]_L) mengukur memori intrinsik bahasa L.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.4; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.4 (Soal 1.51–1.52).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>String x dan y *indistinguishable* terhadap L (ditulis x ≡_L y) jika tak ada akhiran z ∈ Σ* yang memisahkan keduanya. Jika ada z sehingga tepat satu dari xz dan yz berada di L, keduanya berada di kelas berbeda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil prefiks uji x, y ∈ Σ*. 2) Cari akhiran z ∈ Σ* yang membuat satu string masuk L dan satu keluar. 3) Jika ada, x ≢_L y; jika tidak ada z demikian untuk semua z ∈ Σ*, x ≡_L y.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk L = {w ∈ {0, 1}* | w diakhiri '01'}: uji x = '0' dan y = '1'. Pilih z = '1': xz = '01' ∈ L, sedangkan yz = '11' ∉ L, maka '0' ≢_L '1'. Untuk x = '10' dan y = '0', akhiran '01' hanya bergantung pada simbol terakhir '0', sehingga '10' ≡_L '0'! Kelas ekuivalensi L hanya 3: [ε], [0], [01]. Latihan: Cari string pemisah z antara x = '01' dan y = '0' pada L yang sama (kunci: z = ε!).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi ≡_L; pembuktian kesetaraan tiga pernyataan Myhill–Nerode ada di Subbab B.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani intuisi state DFA (Bab 2.E) dengan karakterisasi eksak kereguleran.</p>
<h4>Kesalahan umum</h4>
<p>Mengira z pada definisi x ≡_L y harus tidak kosong (padahal z = ε sering menjadi pemisah termudah!).</p>
</details>
<details>
<summary><h3>B. Pernyataan dan Pembuktian Teorema Myhill–Nerode</h3></summary>
<p><strong>Catatan:</strong> Membuktikan tiga pernyataan ekuivalen sebagai syarat perlu dan cukup bagi bahasa reguler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan Teorema Myhill–Nerode dan mengonstruksi DFA kanonik dari kelas ≡_L.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan (1): L adalah bahasa reguler.</li>
<li>Pernyataan (2): L adalah gabungan beberapa kelas ekuivalensi relasi kongruensi kanan berindeks berhingga.</li>
<li>Pernyataan (3): Relasi ≡_L berindeks berhingga (memiliki jumlah kelas ekuivalensi ≡_L berhingga).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.4.4 (Teorema 4.26); Nerode (1958, Linear automaton transformations, Proc. AMS 9(4):541–544).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Myhill–Nerode menyatakan L reguler JIKA DAN HANYA JIKA ≡_L memiliki kelas berhingga. Jika DFA M menerima L, setiap kelas ekuivalensi ≡_M merupakan penghalusan (*refinement*) ≡_L. Jadi, indeks(≡_L) adalah batas bawah mutlak jumlah state DFA.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) (1)⇒(2): pakai relasi x ≡_M y ↔ δ*(q₀, x) = δ*(q₀, y) pada DFA M. 2) (2)⇒(3): setiap kelas kongruensi kanan berada dalam satu kelas ≡_L, sehingga indeks(≡_L) ≤ indeks(≡_R) &lt; ∞. 3) (3)⇒(1): bangun DFA kanonik M_L dengan Q = {[x]_L}, q₀ = [ε]_L, δ([x]_L, a) = [xa]_L, dan F = {[x]_L | x ∈ L}.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk L = {w ∈ {a, b}* | #_a(w) mod 2 = 0}: ada 2 kelas ekuivalensi ≡_L, yakni C₀ = [ε] (jumlah 'a' genap) dan C₁ = [a] (jumlah 'a' ganjil). Konstruksi kanonik: δ(C₀, a) = C₁, δ(C₀, b) = C₀, δ(C₁, a) = C₀, δ(C₁, b) = C₁, F = {C₀}. Indeks = 2 berhingga, maka L reguler dengan tepat 2 state minimum! Latihan: Bangun DFA kanonik dari kelas ≡_L untuk L = {w ∈ {0,1}* | w memuat '11'}.</p>
<h4>Batas Cakupan</h4>
<p>Khusus bahasa reguler; perluasan aljabar ke monoid sintaktik dibahas sekilas di teks lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi keterbatasan Lema Pemompaan (Bab 12.D) dengan syarat perlu DAN cukup.</p>
<h4>Kesalahan umum</h4>
<p>Mengira DFA kanonik dari relasi kongruensi kanan sembarang pasti minimal (yang pasti minimal adalah konstruksi dari ≡_L!).</p>
</details>
<details>
<summary><h3>C. Membuktikan Bahasa Non-Reguler dengan Kelas Ekuivalensi Tak Berhingga</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahasa non-reguler langsung dengan Myhill–Nerode, tanpa Lema Pemompaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menemukan himpunan tak berhingga string yang saling terpisah (*pairwise distinguishable set*) untuk membuktikan bahasa non-reguler.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Metode *fooling set* tak berhingga: temukan himpunan tak hingga S = {s₁, s₂, ...} sehingga s_i ≢_L s_j untuk tiap i ≠ j.</li>
<li>Jika S tak berhingga, indeks(≡_L) = ∞; menurut Myhill–Nerode, L BUKAN bahasa reguler.</li>
<li>Lebih kuat dari Pumping Lemma: dapat membuktikan bahasa yang lolos Pumping Lemma (seperti F di Bab 12.D) non-reguler!</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.4 (Soal 1.52); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk membuktikan L non-reguler via Myhill–Nerode, cukup tunjukkan keluarga tak berhingga {x₁, x₂, x₃, ...} dengan setiap pasangan x_i ≠ x_j memiliki akhiran pemisah z_{ij}, sehingga tepat satu dari x_i z_{ij} dan x_j z_{ij} termasuk L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih himpunan tak berhingga kandidat prefiks S = {x₁, x₂, ...}. 2) Ambil sembarang indeks i ≠ j (misal i &lt; j). 3) Tentukan z sehingga x_i z ∈ L dan x_j z ∉ L (atau sebaliknya). 4) Simpulkan S berada di tak hingga kelas ekuivalensi berbeda → L non-reguler.</p>
<h4>Contoh &amp; latihan</h4>
<p>Buktikan F = {a^i b^j c^k | jika i = 1 maka j = k} (yang lolos Pumping Lemma di Bab 12.D!) non-reguler: pilih S = {a b^n | n ≥ 0}. Untuk sembarang m ≠ n, pilih pemisah z = c^m. Maka (a b^m) c^m = a b^m c^m ∈ F (karena i = 1 dan j = k = m), sedangkan (a b^n) c^m = a b^n c^m ∉ F (karena i = 1 dan n ≠ m). Jadi semua {a b^n} terpisah berpasangan → indeks = ∞ → F non-reguler dalam 3 baris! Latihan: Buktikan L_kuadrat = {0^{n²}} non-reguler via Myhill–Nerode.</p>
<h4>Batas Cakupan</h4>
<p>Hanya membuktikan non-reguler; klasifikasi ke CFL atau bahasa lebih tinggi memerlukan teori Bab 13+ / Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Mengatasi keterbatasan Bab 12.D dengan alat bukti bersih dalam teori otomata.</p>
<h4>Kesalahan umum</h4>
<p>Menunjukkan hanya satu pasangan string terpisah, bukan pemisahan untuk SEMUA pasangan i ≠ j dalam himpunan tak berhingga.</p>
</details>
<details>
<summary><h3>D. Menentukan Jumlah State Minimum DFA secara Eksak dari Indeks ≡_L</h3></summary>
<p><strong>Catatan:</strong> Memakai *fooling set* berhingga untuk membuktikan rancangan DFA optimal dan tak dapat diperkecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan batas bawah |Q_min| ≥ k dengan menemukan k string yang saling terpisah berpasangan terhadap L.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema Batas Bawah: jika k string {w₁, ..., w_k} saling terpisah berpasangan (w_i ≢_L w_j untuk semua i ≠ j), setiap DFA untuk L wajib memiliki ≥ k state.</li>
<li>Jika tersedia DFA valid dengan tepat k state, k adalah jumlah minimum state eksak!</li>
<li>Penerapan pada L_k (simbol ke-k dari belakang = 1): 2^k string panjang k saling terpisah → minimum tepat 2^k state.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.4 (Soal 1.51); Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.4.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk membuktikan DFA dengan k state minimal tanpa menjalankan algoritma minimisasi pada graf raksasa, temukan k string yang saling terpisah berpasangan menurut ≡_L. Ini membuktikan indeks(≡_L) ≥ k; DFA berukuran k memberi indeks(≡_L) ≤ k, jadi jumlahnya tepat k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Rancang DFA M untuk L dan hitung jumlah state-nya, misal k. 2) Pilih k string wakil {w₁, ..., w_k} (satu dari tiap state terjangkau). 3) Untuk tiap pasangan (w_i, w_j) dengan i &lt; j, tunjukkan string pemisah z_{ij}. 4) Simpulkan |Q_min| = k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Buktikan DFA pembagi 3 biner membutuhkan minimal 3 state: ambil S = {'ε' (sisa 0), '1' (sisa 1), '10' (sisa 2)}. Uji pemisah: (ε, 1) dipisah z = ε (0 ∈ L, 1 ∉ L); (ε, 10) dipisah z = ε (0 ∈ L, 2 ∉ L); (1, 10) dipisah z = '1' ('11'=3 ∈ L, '101'=5 ∉ L). Karena ketiga string terpisah berpasangan dan DFA-nya berukuran 3 state, jumlah minimum tepat 3! Latihan: Temukan 4 string pemisah berpasangan untuk bahasa 'memuat substring 101'.</p>
<h4>Batas Cakupan</h4>
<p>Membuktikan batas bawah ukuran DFA; NFA minimal tidak memiliki karakterisasi tunggal sederhana seperti Myhill–Nerode (minimisasi NFA bersifat PSPACE-complete, Buku 15).</p>
<h4>Keterkaitan</h4>
<p>Memberikan bukti teoretis di balik keunikan DFA minimal pada Bab 14.D.</p>
<h4>Kesalahan umum</h4>
<p>Menguji pemisahan hanya terhadap satu string acuan (misal memisahkan semua w_i dari ε), tanpa memastikan setiap pasangan (w_i, w_j) terpisah.</p>
</details>
<details>
<summary><h3>E. Hubungan Myhill–Nerode dengan Minimisasi DFA</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan kelas string ≡_L dengan relasi ekuivalensi state ≡_S pada tabel transisi DFA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan bagaimana penggabungan state ekuivalen pada DFA menghasilkan partisi kelas Myhill–Nerode.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Relasi ekuivalensi state p ≡_S q: ∀z ∈ Σ*, (δ*(p, z) ∈ F ↔ δ*(q, z) ∈ F).</li>
<li>Jika semua state terjangkau dari q₀, maka p ≡_S q ↔ x_p ≡_L x_q (untuk string x_p yang mencapai p).</li>
<li>Meminimalkan DFA berarti mencari partisi kasar terbaik (*coarsest partition*) atas state yang konsisten dengan F dan δ.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.4.1–4.4.4; Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 2 §2.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>State p dan q pada DFA ekuivalen jika tak ada string z yang membedakannya (satu diterima, satu ditolak). Setelah state tak terjangkau dibuang, kelas ekuivalensi state DFA berkorespondensi satu-ke-satu dengan kelas Myhill–Nerode ≡_L.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buang state yang tidak terjangkau dari q₀ (BFS/DFS dari q₀). 2) Kelompokkan state yang berperilaku identik untuk semua z ∈ Σ* (mulai dengan memisahkan F dan Q \ F). 3) Gabungkan tiap kelompok menjadi satu state DFA minimal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada DFA 4 state, q₀(terima) —0→ q₁, —1→ q₂; q₁ —0,1→ q₃(terima); q₂ —0,1→ q₃(terima); q₃ —0,1→ q₃: q₁ dan q₂ memiliki perilaku transisi dan penerimaan identik untuk semua z. Maka q₁ ≡_S q₂ dan dapat dilebur, sehingga DFA menjadi 3 state (sesuai 3 kelas Myhill–Nerode). Latihan: Mengapa minimisasi harus membuang state tak terjangkau sebelum menggabungkan state?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada hubungan konseptual; algoritma *table-filling* dan Hopcroft dibahas rinci di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Pengantar langsung Bab 14 (Minimisasi DFA dan Sifat Keputusan).</p>
<h4>Kesalahan umum</h4>
<p>Lupa membuang state tak terjangkau dari q₀ sehingga state sampah ikut bertahan dalam DFA hasil minimisasi.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Minimisasi DFA dan Sifat Keputusan Bahasa Reguler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas minimisasi DFA (Table-Filling O(n²|Σ|), Hopcroft O(n log n)), keunikan DFA minimal, dan algoritma keputusan bahasa reguler.</p>
<details>
<summary><h3>A. Eliminasi State Tak Terjangkau dan Pengujian Kesetaraan State</h3></summary>
<p><strong>Catatan:</strong> Praproses minimisasi dan definisi rekursif keterpisahan (*distinguishability*) state.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghapus state tak terjangkau dan menentukan pasangan state terpisah pada jarak 0, 1, 2, ...</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah 0: BFS/DFS dari q₀ membuang state yang tak dapat dikunjungi.</li>
<li>Basis (panjang 0): jika tepat satu dari p, q berada di F, keduanya terpisah oleh z = ε.</li>
<li>Induksi: jika untuk suatu a ∈ Σ, (δ(p, a), δ(q, a)) terpisah, maka (p, q) juga terpisah.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.4.1 (Teorema 4.20); Linz (2016, Ed. 6, ISBN 978-1284077247) Bab 2 §2.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada DFA tanpa state tak terjangkau, uji pasangan (p, q) secara bottom-up menurut panjang string pemisah terpendek. Pasangan yang tak tertandai setelah tak ada tanda baru lagi terbukti ekuivalen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) BFS dari q₀ membentuk state terjangkau R; hapus Q \ R. 2) Bagi R menjadi F dan R \ F. 3) Berulang, periksa pasangan (p, q) dalam kelompok sama: jika ada a ∈ Σ sehingga δ(p, a) dan δ(q, a) berada di kelompok berbeda, pisahkan (p, q).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada DFA 5 state {A, B, C, D, E}, q₀=A, F={E}, dan E hanya dapat dicapai dari A lewat D yang juga tak terjangkau: BFS dari A hanya mengunjungi {A, B, C}. D dan E dibuang; tersisa 3 state (F = ∅, semua ekuivalen → 1 state!). Latihan: Jika Q = {q₀..q₄}, q₀ —0→ q₁, q₀ —1→ q₂, dan q₃ —0→ q₄, state mana yang terbuang pada Langkah 0?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada state tak terjangkau dan prinsip partisi; tabel dan Hopcroft dibahas di Subbab B–C.</p>
<h4>Keterkaitan</h4>
<p>Praproses wajib sebelum Table-Filling (Subbab B).</p>
<h4>Kesalahan umum</h4>
<p>Menghapus state trap `q_dead` saat minimisasi (salah! Biasanya `q_dead` terjangkau dari q₀ dan diperlukan agar DFA lengkap).</p>
</details>
<details>
<summary><h3>B. Algoritma Table-Filling (Myhill–Nerode / Moore) Berkompleksitas O(|Q|²|Σ|)</h3></summary>
<p><strong>Catatan:</strong> Meminimalkan DFA secara sistematis dengan matriks segitiga bawah (*table-filling*).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengisi tabel pasangan state hingga konvergen dan menggabungkan blok ekuivalen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tabel segitiga bawah memuat |Q|(|Q|−1)/2 pasangan tak terurut {p, q}, p ≠ q.</li>
<li>Putaran 0: tandai `×` pasangan dengan tepat satu anggota di F.</li>
<li>Putaran berikutnya: tandai `{p, q}` dengan `×` jika ada a ∈ Σ sehingga `{δ(p, a), δ(q, a)}` sudah bertanda `×` (daftar ketergantungan memberi O(|Q|²|Σ|)).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.4.1 &amp; §4.4.3 (Gambar 4.8); Moore (1956, Gedanken-experiments on sequential machines, Automata Studies, hlm. 129–153).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Table-Filling menandai pasangan state yang dapat dibedakan. Jika satu putaran penuh tak memberi tanda baru, pasangan kosong bersifat ekuivalen. Karena ekuivalensi transitif, state yang berpasangan kosong membentuk blok untuk dilebur menjadi satu state.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat tabel {p, q} (p &lt; q) untuk state terjangkau. 2) Tandai `×` jika (p ∈ F) ≠ (q ∈ F). 3) Ulangi hingga stabil: untuk tiap sel kosong {p, q} dan a ∈ Σ, cek {δ(p, a), δ(q, a)}; tandai {p, q} jika pasangan itu bertanda `×`. 4) Gabungkan tiap kelas ekuivalensi menjadi satu state dan petakan ulang q₀, δ, F.</p>
<h4>Contoh &amp; latihan</h4>
<p>Minimalkan DFA 4 state {0, 1, 2, 3} dengan F = {2, 3}, δ(0,a)=1, δ(0,b)=0, δ(1,a)=2, δ(1,b)=0, δ(2,a)=2, δ(2,b)=3, δ(3,a)=2, δ(3,b)=3. Putaran 0: tandai {0,2}, {0,3}, {1,2}, {1,3}. Pasangan kosong: {0,1} dan {2,3}. Putaran 1: untuk {0,1} pada 'a', {δ(0,a), δ(1,a)} = {1,2} sudah bertanda `×`, jadi tandai {0,1}. Untuk {2,3}, 'a' → {2,2} dan 'b' → {3,3}; keduanya sama. Konvergen: 2 dan 3 dilebur, menghasilkan DFA minimal 3 state {0, 1, {2,3}}. Latihan: Uji apakah {0, 1} masih terpisah jika F = {1, 2, 3}.</p>
<h4>Batas Cakupan</h4>
<p>Kompleksitas waktu kuadratik O(|Q|²|Σ|); untuk DFA ribuan state gunakan Hopcroft (Subbab C).</p>
<h4>Keterkaitan</h4>
<p>Metode standar yang mudah diverifikasi manual dalam ujian dan rekayasa skala kecil.</p>
<h4>Kesalahan umum</h4>
<p>Lupa mengulang pemeriksaan setelah menandai pasangan baru, padahal tanda itu dapat memicu penandaan lain pada putaran berikutnya.</p>
</details>
<details>
<summary><h3>C. Algoritma Partisi Hopcroft O(|Q| log |Q|) dan Pemisahan Blok (Splitter)</h3></summary>
<p><strong>Catatan:</strong> Algoritma minimisasi DFA tercepat secara asimtotik dengan prinsip 'smaller half'.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan mekanisme Hopcroft dan dasar kompleksitas O(|Σ|·|Q| log |Q|).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inisialisasi partisi P = {F, Q \ F}; worklist W memuat kelompok yang lebih kecil.</li>
<li>Pemisahan (*refine*): untuk splitter A ∈ W dan simbol c ∈ Σ, hitung X = {q ∈ Q | δ(q, c) ∈ A}.</li>
<li>Untuk tiap blok Y ∈ P yang terbelah oleh X (Y ∩ X ≠ ∅ dan Y \ X ≠ ∅), ganti Y dengan (Y ∩ X, Y \ X). Masukkan blok LEBIH KECIL ke W (aturan *smaller half*!).</li>
<li>Rujukan: Hopcroft (1971, An n log n algorithm for minimizing states in a finite automaton, Theory of Machines and Computations, hlm. 189–196); Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.9.6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Daripada memeriksa semua pasangan state O(n²), Hopcroft memproses splitter A dari W dan tabel transisi terbalik (daftar pre-image δ⁻¹(A, c)). Jika Y terbelah, hanya bagian berukuran ≤ |Y|/2 yang wajib masuk W bila Y belum ada di W. Maka tiap state masuk W paling banyak log₂|Q| kali!</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat indeks balik `inv[s][c]` = daftar state yang menuju s lewat c. 2) Set P = {F, Q \ F}; masukkan blok lebih kecil ke W. 3) Selama W tak kosong, pop A; untuk tiap c ∈ Σ, kumpulkan X = ⋃_{s ∈ A} inv[s][c]. 4) Belah tiap blok Y ∈ P yang terpotong X menjadi Y₁ = Y ∩ X dan Y₂ = Y \ X. 5) Jika Y ∈ W, ganti Y di W dengan Y₁ dan Y₂; jika Y ∉ W, masukkan min(|Y₁|, |Y₂|) ke W.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada DFA 6 state dengan |F| = 2 dan |Q \ F| = 4, W diawali {F} (ukuran 2, bukan 4). Misal splitter F membelah Q \ F (ukuran 4) menjadi Y₁ (ukuran 1) dan Y₂ (ukuran 3). Karena Q \ F ∉ W, masukkan Y₁ (ukuran 1 ≤ 4/2), bukan Y₂. Untuk |Q| = 10.000, n² = 10⁸ langkah, sedangkan n log₂ n ≈ 132.877 langkah (&gt; 750× lebih cepat!). Latihan: Apa yang dilakukan pada langkah 5 jika Y sudah berada di W?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada pemisahan blok dan analisis 'smaller half'; struktur partisi doubly-linked list (*Valmari*) merupakan optimasi implementasi.</p>
<h4>Keterkaitan</h4>
<p>Digunakan kompilator modern dan pembangkit lexer (Bab 16.E) untuk mengecilkan tabel transisi DFA.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan KEDUA pecahan Y₁ dan Y₂ ke W saat Y belum berada di W—ini merusak batas O(n log n) menjadi O(n²).</p>
</details>
<details>
<summary><h3>D. Teorema Keunikan DFA Minimal dan Pengujian Ekuivalensi Dua DFA</h3></summary>
<p><strong>Catatan:</strong> DFA minimal untuk bahasa reguler unik hingga penamaan ulang state (isomorfisma); sifat ini digunakan untuk menguji kesetaraan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji kesamaan bahasa dua DFA, L(M₁) = L(M₂), dengan dua metode standar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema Keunikan: dua DFA minimal untuk bahasa L yang sama isomorfik (jumlah state sama, struktur identik).</li>
<li>Uji Ekuivalensi 1 (Table-Filling Gabungan): gabungkan Q₁ ∪ Q₂ (saling lepas), lalu uji q₀₁ ≡_S q₀₂.</li>
<li>Uji Ekuivalensi 2 (Produk Beda Simetris): L(M₁) = L(M₂) ↔ (L(M₁) ⊕ L(M₂)) = ∅ (uji kekosongan di Subbab E).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.4.2 &amp; §4.4.4 (Teorema 4.24–4.26); Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 4 §4.1 (Teorema 4.5).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tidak seperti NFA atau ekspresi reguler yang bentuk minimalnya dapat beragam, DFA minimal tunggal secara struktural (*unique up to isomorphism*). Karena itu, 'Apakah L(M₁) = L(M₂)?' (*EQ_DFA*) dapat diputuskan secara mekanis dalam waktu polinomial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Table-Filling: anggap M₁ dan M₂ satu mesin dengan state Q₁ ⊔ Q₂; jalankan Table-Filling (Subbab B). L(M₁) = L(M₂) ↔ sel {q₀₁, q₀₂} tetap kosong! 2) Produk: bangun DFA beda simetris M_⊕ (Bab 11.B), lalu cek apakah state terima terjangkau dari (q₀₁, q₀₂).</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji apakah R₁ = a* dan R₂ = ε + aa* mendefinisikan bahasa sama. DFA minimal M₁ untuk R₁ punya 1 state (q₀∈F, self-loop 'a'). DFA M₂ untuk R₂ punya 2 state (p₀∈F —a→ p₁∈F, self-loop 'a' di p₁). Pada Table-Filling gabungan {q₀, p₀, p₁}, {q₀, p₁} tetap kosong (keduanya di F dan transisi 'a' tetap di {q₀, p₁}); {q₀, p₀} juga tetap kosong. Jadi q₀ ≡_S p₀ dan L(M₁) = L(M₂). Latihan: Gunakan metode produk beda simetris untuk M₁ dan M₂ yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Uji ekuivalensi polinomial berlaku untuk DFA; untuk NFA atau Regex, uji ekuivalensi PSPACE-complete (Buku 15) karena konversi ke DFA dapat membesar secara eksponensial.</p>
<h4>Keterkaitan</h4>
<p>Menutup pengujian algoritmik kesamaan ekspresi reguler dari Bab 6.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira dua DFA dengan jumlah state sama pasti bahasanya sama, atau membandingkan teks regex tanpa konversi ke DFA.</p>
</details>
<details>
<summary><h3>E. Algoritma Keputusan: Keanggotaan O(|w|), Kekosongan, dan Ketakberhinggaan</h3></summary>
<p><strong>Catatan:</strong> Merangkum persoalan keputusan fundamental bahasa reguler dan kompleksitas waktu deterministiknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang dan menjalankan uji keanggotaan (*membership*), kekosongan (*emptiness*), dan ketakberhinggaan (*finiteness*) pada DFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keanggotaan (w ∈ L(D)): simulasikan δ*(q₀, w) dalam O(|w|) (tak bergantung pada |Q|!).</li>
<li>Kekosongan (L(D) = ∅): L(D) ≠ ∅ jika dan hanya jika ada jalur di graf DFA dari q₀ ke f ∈ F (BFS/DFS O(|Q|·|Σ|)).</li>
<li>Ketakberhinggaan (|L(D)| = ∞): pada graf tanpa state tak terjangkau dan state mati, L(D) tak berhingga ↔ ada siklus pada jalur q₀ ke F.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.3.1–4.3.3; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 4 §4.1 (Teorema 4.1–4.5).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Persoalan keputusan dasar bahasa reguler (keanggotaan, kekosongan, ketakberhinggaan, kesetaraan, inklusi L₁ ⊆ L₂) bersifat *decidable*. Untuk DFA ber-state n, L(D) tak berhingga iff DFA menerima string berpanjang antara n dan 2n − 1 (atau cukup cek siklus pada state yang bisa mencapai F).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Keanggotaan: ikuti transisi tiap karakter w; cek apakah state akhir ∈ F. 2) Kekosongan: BFS dari q₀; jika menemukan f ∈ F, jawab Tidak Kosong. 3) Ketakberhinggaan: (a) cari state R terjangkau dari q₀; (b) cari state C yang dapat mencapai F; (c) bentuk subgraf R ∩ C. L(D) tak berhingga ↔ subgraf ini bersiklus (cek DFS 3-warna).</p>
<h4>Contoh &amp; latihan</h4>
<p>DFA 4 state memiliki q₀ —a→ q₁(∈F) —b→ q₂ (trap), serta siklus q₃ ↔ q₃ yang tak dapat mencapai F (atau tak terjangkau dari q₀). Subgraf R ∩ C hanya {q₀, q₁}, berupa rantai asiklik, sehingga |L(D)| berhingga (hanya {'a'}). Jika ditambahkan q₁ —a→ q₁, siklus muncul di R ∩ C dan L(D) = a+ (tak berhingga!). Latihan: Bagaimana memutuskan apakah L(D) = Σ* (universality) untuk DFA D?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada algoritma keputusan DFA yang *decidable* dan efisien; masalah *undecidable* Mesin Turing dibahas di Buku 14.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi sifat algoritmik bahasa reguler dan digunakan dalam verifikasi sistem (Bab 11.E).</p>
<h4>Kesalahan umum</h4>
<p>Mengira siklus di mana saja pada graf DFA membuat L(D) tak berhingga. Siklus di `q_dead` atau state yang tak dapat mencapai F tidak memengaruhi L(D)!</p>
</details>
</details>

<details>
<summary><h2>Bab 15: Otomata dengan Keluaran: Mesin Moore dan Mesin Mealy</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transduser berhingga Moore dan Mealy, konversi di antara keduanya, serta aplikasi pada sistem sekuensial.</p>
<details>
<summary><h3>A. Model Transduser Berhingga: Mesin Moore vs Mesin Mealy</h3></summary>
<p><strong>Catatan:</strong> Otomata berhingga ini memetakan string masukan menjadi keluaran, bukan sekadar menerima atau menolaknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan keluaran berbasis state (Moore) dan transisi (Mealy).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Berbeda dari DFA, mesin ini tidak memiliki himpunan state terima F, tetapi memiliki alfabet keluaran Δ dan fungsi keluaran λ.</li>
<li>Moore: keluaran bergantung pada state saat ini (λ: Q → Δ); untuk masukan panjang n, keluaran panjangnya n + 1, termasuk keluaran q₀ pada ε.</li>
<li>Mealy: keluaran bergantung pada state saat ini DAN simbol masukan (λ: Q × Σ → Δ); untuk masukan panjang n, keluaran tepat sepanjang n.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.7 (catatan bibliografis) &amp; Hopcroft &amp; Ullman (1979, Introduction to Automata Theory, Languages, and Computation, Ed. 1, ISBN 978-0201029888) Bab 2 §2.7.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mesin Moore dan Mealy adalah otomata deterministik dengan keluaran (*Finite State Transducers* deterministik sinkron). Moore lebih tahan derau waktu (*glitch-free*) karena keluaran stabil selama siklus state; Mealy bereaksi langsung saat masukan tiba dan biasanya memerlukan lebih sedikit state.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan Moore jika keluaran pada ε perlu didefinisikan; gunakan Mealy jika keluaran hanya muncul per simbol masukan. 2) Diagram Moore menulis keluaran dalam lingkaran state (`q / y`), sedangkan diagram Mealy menulisnya pada label panah (`x / y`).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk membalik bit ('0'→'1', '1'→'0'), Mesin Mealy cukup memakai 1 state q₀ dengan transisi `0/1` dan `1/0`; masukan '011' menghasilkan '100' (panjang 3). Mesin Moore memerlukan 3 state: q₀/ε (atau q₀/0 sebagai dummy awal), q₁/1 (dimasuki lewat '0'), dan q₂/0 (dimasuki lewat '1'). Keluarannya panjang 4 (karakter pertama diabaikan). Latihan: Mengapa Mesin Mealy tidak bisa menghasilkan keluaran tak kosong untuk masukan ε?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada transduser sinkron deterministik (keluaran sepanjang masukan, atau +1 pada Moore); transduser asinkron umum di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Memperluas DFA (Bab 2) ke sistem kontrol dan sirkuit sekuensial.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap keluaran awal q₀ pada Moore sebagai bagian transformasi masukan tanpa menggeser indeks waktu +1.</p>
</details>
<details>
<summary><h3>B. Definisi Formal 6-Tupel Mesin Moore dan Mesin Mealy</h3></summary>
<p><strong>Catatan:</strong> Spesifikasi matematis 6-tupel kedua mesin dan fungsi keluaran untuk string masukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan 6-tupel Moore dan Mealy serta melacak keluaran untuk masukan panjang n.</p>
<h4>Poin bahasan</h4>
<ul>
<li>6-tupel Moore: M_Moore = (Q, Σ, Δ, δ, λ, q₀), dengan δ: Q × Σ → Q dan λ: Q → Δ.</li>
<li>6-tupel Mealy: M_Mealy = (Q, Σ, Δ, δ, λ, q₀), dengan δ: Q × Σ → Q dan λ: Q × Σ → Δ.</li>
<li>Untuk w = a₁...a_n, Moore menghasilkan λ(q₀)λ(q₁)...λ(q_n); Mealy menghasilkan λ(q₀, a₁)λ(q₁, a₂)...λ(q_{n-1}, a_n).</li>
<li>Rujukan: Hopcroft &amp; Ullman (1979, Introduction to Automata Theory, Languages, and Computation, Ed. 1, ISBN 978-0201029888) Bab 2 §2.7; Kohavi &amp; Jha (2010, Switching and Finite Automata Theory, Ed. 3, ISBN 978-0521857482) Bab 9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keduanya memiliki fungsi transisi deterministik lengkap δ: Q × Σ → Q seperti DFA, tetapi mengganti himpunan terima F dengan (Δ, λ). Moore dan Mealy ekuivalen jika simbol keluaran awal λ(q₀) pada string ε diabaikan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan Q, Σ, Δ, q₀, dan tabel δ. 2) Tabel λ Moore berupa vektor berukuran |Q|; λ Mealy berupa matriks berukuran |Q| × |Σ|. 3) Lacak q_i = δ(q_{i-1}, a_i) untuk i = 1..n dan kumpulkan keluaran tiap langkah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mesin Mealy penghitung paritas genap-ganjil biner memiliki Q={q₀, q₁}, Σ={0, 1}, Δ={G, T}, q₀=awal; δ(q₀,0)=q₀ (λ=G), δ(q₀,1)=q₁ (λ=T), δ(q₁,0)=q₁ (λ=T), δ(q₁,1)=q₀ (λ=G). Untuk w = '1011': q₀ —1/T→ q₁ —0/T→ q₁ —1/G→ q₀ —1/T→ q₁. Keluaran tepat sepanjang 4: 'TTGT'. Latihan: Tuliskan 6-tupel Mesin Moore yang mendeteksi kemunculan '01' (keluaran '1' saat tepat selesai membaca '01', selain itu '0').</p>
<h4>Batas Cakupan</h4>
<p>Hanya membahas mesin sinkron deterministik; non-deterministik FST dibahas di literatur pemrosesan bahasa alami lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Menetapkan notasi untuk konversi timbal balik di Subbab C dan D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap λ pada Mesin Moore memetakan Q × Σ → Δ (definisi Mealy).</p>
</details>
<details>
<summary><h3>C. Konversi Eksak Mesin Moore ke Mesin Mealy</h3></summary>
<p><strong>Catatan:</strong> Mengonversi Moore ke Mealy ekuivalen tanpa menambah state.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengubah tabel Moore ber-state n menjadi Mealy ber-state ≤ n secara langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip konversi: pindahkan keluaran state tujuan λ_Moore(δ(q, a)) ke panah transisi (q, a).</li>
<li>Rumus eksak: Q' = Q, q₀' = q₀, δ' = δ, dan λ_Mealy(q, a) = λ_Moore(δ(q, a)).</li>
<li>Jumlah state Mealy tidak pernah melebihi jumlah state Moore asalnya.</li>
<li>Rujukan: Hopcroft &amp; Ullman (1979, Introduction to Automata Theory, Languages, and Computation, Ed. 1, ISBN 978-0201029888) Bab 2 §2.7; Kohavi &amp; Jha (2010, Ed. 3, ISBN 978-0521857482) Bab 9 §9.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap Mesin Moore M = (Q, Σ, Δ, δ, λ, q₀) ekuivalen untuk semua string tak kosong dengan Mesin Mealy M' yang memakai Q dan δ yang sama, serta memberi transisi (q, a) keluaran state tujuan δ(q, a).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Salin Q, Σ, Δ, δ, q₀. 2) Untuk setiap q ∈ Q dan a ∈ Σ, cari p = δ(q, a). 3) Tetapkan λ'(q, a) = λ_Moore(p). 4) (Opsional) Minimalkan Mesin Mealy jika dua state memiliki baris δ dan λ' identik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mesin Moore dengan Q={q₀/0, q₁/0, q₂/1} mendeteksi akhiran '01': δ(q₀,0)=q₁, δ(q₀,1)=q₀, δ(q₁,0)=q₁, δ(q₁,1)=q₂, δ(q₂,0)=q₁, δ(q₂,1)=q₀. Setelah dikonversi, λ'(q₁, 1) = λ(q₂) = 1; transisi lain menuju q₀ atau q₁ sehingga λ' = 0. Kini q₀ dan q₂ memiliki perilaku transisi dan keluaran identik (ke q₁/0 pada '0', ke q₀/0 pada '1'), sehingga Mesin Mealy dapat diminimalkan menjadi 2 state. Latihan: Lakukan konversi Moore → Mealy pada mesin 3 state dengan keluaran {A, B, C}.</p>
<h4>Batas Cakupan</h4>
<p>Membahas konversi Moore → Mealy; arah sebaliknya dibahas di Subbab D.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan bahwa desain Mealy dapat lebih hemat state daripada Moore.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan λ'(q, a) = λ_Moore(q) (keluaran state ASAL), sehingga keluaran terlambat satu langkah.</p>
</details>
<details>
<summary><h3>D. Konversi Mesin Mealy ke Mesin Moore (Pemecahan State Berdasarkan Keluaran Masuk)</h3></summary>
<p><strong>Catatan:</strong> Mengonversi Mealy ke Moore dengan memecah state yang menerima panah berkeluaran berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengonversi Mealy ber-state n menjadi Moore ber-state paling banyak n·|Δ| secara tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Masalah: state q pada Mealy dapat dimasuki transisi dengan keluaran berbeda, misalnya '0' dan '1'.</li>
<li>Solusi: duplikasi q menjadi pasangan `(q, y)` untuk setiap keluaran y ∈ Δ yang benar-benar masuk ke q.</li>
<li>Batas state Moore: |Q_Moore| ≤ |Q_Mealy| × |Δ| (+ 1 jika q₀ memerlukan state awal khusus tanpa keluaran masuk).</li>
<li>Rujukan: Hopcroft &amp; Ullman (1979, Introduction to Automata Theory, Languages, and Computation, Ed. 1, ISBN 978-0201029888) Bab 2 §2.7; Kohavi &amp; Jha (2010, Ed. 3, ISBN 978-0521857482) Bab 9 §9.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Keluaran Mealy dipindahkan dari panah masuk ke state tujuan. Jika q dimasuki panah dengan k keluaran berbeda, pecah menjadi k salinan `(q, y₁), ..., (q, y_k)`, masing-masing mengeluarkan y_i dan mewarisi transisi keluar q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk setiap q ∈ Q_Mealy, catat keluaran y pada transisi masuk. 2) Buat `[q, y]` dengan λ([q, y]) = y; jika q₀ tak punya panah masuk atau perlu keluaran awal khusus, buat `[q₀, y_init]`. 3) Untuk setiap `[q, y]` dan a ∈ Σ, misalkan p = δ(q, a) dan out = λ(q, a); arahkan δ'([q, y], a) = `[p, out]`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Konversi Mealy 2 state pendeteksi '01' (q₀ —0/0→ q₁, q₀ —1/0→ q₀, q₁ —0/0→ q₁, q₁ —1/1→ q₀) ke Moore: q₁ hanya dimasuki dengan keluaran 0, jadi menjadi `[q₁, 0]` (keluaran 0). q₀ dimasuki dengan keluaran 0 (dari q₀) dan 1 (dari q₁), jadi dipecah menjadi `[q₀, 0]` (keluaran 0) dan `[q₀, 1]` (keluaran 1). Transisi: dari `[q₀, 0]` atau `[q₀, 1]` pada '0' → `[q₁, 0]`, pada '1' → `[q₀, 0]`; dari `[q₁, 0]` pada '0' → `[q₁, 0]`, pada '1' → `[q₀, 1]`. Total 3 state Moore! Latihan: Konversikan Mealy 1 state pembalik bit (Subbab A) ke Moore 3 state.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konversi formal; penyederhanaan sirkuit gerbang logika di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi ekuivalensi Moore ↔ Mealy sebelum aplikasi perangkat lunak di Bab 16–17.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyalin seluruh transisi keluar q ke setiap salinan `[q, y₁]` dan `[q, y₂]`.</p>
</details>
<details>
<summary><h3>E. Aplikasi Desain Sirkuit Sekuensial, Pengontrol Protokol, dan Detektor Pola</h3></summary>
<p><strong>Catatan:</strong> Penerapan Moore dan Mealy pada rekayasa digital serta kontrol tertanam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang pengontrol lalu lintas, mesin penjual otomatis (*vending machine*), atau detektor sekuens biner dalam bentuk Moore/Mealy.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Detektor sekuens tumpang tindih (*overlapping sequence detector*), misalnya '1011', pada rangkaian digital.</li>
<li>Mesin penjual otomatis: state menyimpan saldo (0, 500, 1000, ...), keluaran berupa barang dan kembalian.</li>
<li>Pilih Moore untuk sinyal aktuator bebas *glitch*; Mealy untuk respons seketika pada siklus clock.</li>
<li>Rujukan: Kohavi &amp; Jha (2010, Ed. 3, ISBN 978-0521857482) Bab 9–10; Harris &amp; Harris (2012, Digital Design and Computer Architecture, Ed. 2, ISBN 978-0123944245) Bab 3 §3.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam perangkat keras digital (Verilog/VHDL) dan pengontrol protokol komunikasi, Moore/Mealy memperluas DFA: tiap langkah melacak status sekaligus menghasilkan sinyal kontrol, seperti membuka katup, menyalakan lampu, atau mengirim ACK.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan sinyal masukan Σ dan aktuator Δ. 2) Pilih Moore atau Mealy sesuai kebutuhan latensi dan stabilitas sinyal. 3) Definisikan state sebagai memori riwayat minimum. 4) Lengkapi tabel transisi dan verifikasi dengan sekuens uji.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mesin penjual minuman seharga Rp1.500 menerima koin Rp500 dan Rp1.000 (keluaran = barang ∈ {0, 1}, kembalian ∈ {0, 500}): Mealy cukup memakai 3 state {S₀, S₅₀₀, S₁₀₀₀}. Dari S₁₀₀₀, jika masuk Rp1.000, kembali ke S₀ dengan keluaran `(barang=1, kembalian=500)`. Dari S₅₀₀, jika masuk Rp1.000, kembali ke S₀ dengan `(barang=1, kembalian=0)`. Latihan: Berapa state yang dibutuhkan jika sistem yang sama dirancang sebagai Mesin Moore?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada diagram/tabel FSM; sintesis flip-flop D/JK dan peta Karnaugh dibahas di buku teknik digital.</p>
<h4>Keterkaitan</h4>
<p>Menutup model otomata klasik (Bab 2–15) sebelum aplikasi perangkat lunak di Bab 16–17.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan tumpang tindih pada detektor sekuens, misalnya kembali ke state awal setelah '1011' padahal '1' terakhir sudah menjadi awal pola '1011' berikutnya.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi 1: Analisis Leksikal Kompilator (Lexer / Scanner)</h2></summary>
<p><strong>Catatan:</strong> Penerapan DFA, NFA, dan Regex pada analisis leksikal kompilator (Lex/Flex).</p>
<details>
<summary><h3>A. Peran Lexical Analyzer: Token, Pola, Leksem, dan Pemisahan dari Parser</h3></summary>
<p><strong>Catatan:</strong> Membedakan konsep dasar analisis leksikal dan alasan memisahkan lexer (DFA) dari parser (CFG).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan teks sumber menjadi pasangan (nama-token, nilai-atribut) serta membedakan tugas lexer dan parser.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Token adalah kelas terminal abstrak, pola adalah regex pendefinisi, dan leksem adalah deretan karakter yang cocok.</li>
<li>Lexer juga membuang spasi, tab, baris baru, dan komentar, serta melacak nomor baris untuk pesan galat.</li>
<li>Pemisahan membuat kompilator modular, mengisolasi pembacaan I/O karakter, dan memanfaatkan lexer DFA yang jauh lebih cepat daripada CFG.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.1.1–3.1.3; Cooper &amp; Torczon (2011, Engineering a Compiler, Ed. 2, ISBN 978-0120884780) Bab 2 §2.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>*Lexical analyzer* (lexer) membaca karakter mentah, mengelompokkannya menjadi *lexeme* yang cocok dengan *pattern* reguler, lalu menghasilkan *token* bagi parser. Token berupa pasangan `&lt;nama_token, nilai_atribut&gt;`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan regex untuk kata kunci, identifier `[a-zA-Z_][a-zA-Z0-9_]*`, angka, dan operator. 2) Buang *whitespace* dan komentar tanpa mengirim token. 3) Simpan leksem identifier di tabel simbol dan kembalikan indeksnya sebagai atribut token.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kode C `total = harga + 50;`, ada 6 leksem dan token: `total` → `&lt;id, ptr_0&gt;`, `=` → `&lt;assign_op&gt;`, `harga` → `&lt;id, ptr_1&gt;`, `+` → `&lt;plus&gt;`, `50` → `&lt;num, 50&gt;`, `;` → `&lt;semicolon&gt;`. Lexer membuang empat spasi. Latihan: Pecah `while (x &gt;= 10) x--;` menjadi token dan leksem (kunci: 9 token).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada pemindaian leksikal; CFG dan pembangunan pohon parse dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan cakupan Bab 10.E dengan implementasi kompilator.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan *token* (kategori seperti `id`) dengan *lexeme* (teks konkret seperti `total`).</p>
</details>
<details>
<summary><h3>B. Input Buffering: Pasangan Penyangga (Buffer Pairs) dan Sentinel EOF</h3></summary>
<p><strong>Catatan:</strong> Mengoptimalkan pembacaan karakter dari disk dan *lookahead* dengan dua penyangga serta sentinel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang *two-buffer scheme* dengan `lexemeBegin` dan `forward`, serta menghitung penghematan uji batas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>*Lookahead* membedakan `&lt;` dari `&lt;=` atau `if` dari `iffy`; lexer perlu membaca melewati akhir leksem lalu mundur.</li>
<li>Dua penyangga berukuran N (misalnya 4096 byte) mencegah leksem yang melintasi batas blok terpotong.</li>
<li>Sentinel `eof` di akhir tiap separuh penyangga menggabungkan uji batas penyangga dan karakter menjadi SATU perbandingan!</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.2.1–3.2.2 (Gambar 3.3–3.4); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 2 §2.3–2.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tanpa sentinel, setiap pemajuan `forward` memerlukan dua pemeriksaan: apakah pointer mencapai batas penyangga dan karakter apa yang dibaca. Sentinel khusus `eof` di indeks `N` pada ujung tiap penyangga membuat kasus normal cukup satu uji dalam `switch(c)`!</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Alokasikan dua penyangga, masing-masing N byte, dengan sentinel `eof` di indeks akhir. 2) Pertahankan `lexemeBegin` dan `forward`. 3) Majukan `forward`; saat `*forward == eof`, periksa apakah itu akhir penyangga 1 (muat penyangga 2), akhir penyangga 2 (muat penyangga 1), atau EOF asli.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk berkas 1.000.000 karakter dengan N = 4096 byte: tanpa sentinel diperlukan 2 × 10⁶ = 2.000.000 pemeriksaan batas + baca karakter. Dengan sentinel, ada 1.000.000 pembacaan normal + 10⁶/4096 ≈ 244 pengecekan batas penyangga (~50% lebih sedikit instruksi cabang!). Latihan: Apa panjang maksimum satu leksem pada skema dua penyangga berukuran N?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada buffering memori utama; I/O sistem operasi tingkat rendah di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menjadi lapisan I/O di bawah mesin DFA lexer pada Subbab C–E.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan satu penyangga tanpa cadangan, sehingga identifier terpotong di batas blok 4096 byte tidak dapat ditangani.</p>
</details>
<details>
<summary><h3>C. Aturan Disambiguasi: Longest Match (Maximal Munch) dan Prioritas Pola</h3></summary>
<p><strong>Catatan:</strong> Mengatasi ambiguitas saat prefiks masukan cocok dengan beberapa pola token.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan dua aturan disambiguasi Lex/Flex untuk memisahkan kata kunci, identifier, dan operator majemuk.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan 1 — *Longest Match* (*Maximal Munch*): pilih prefiks terpanjang yang cocok dengan pola mana pun.</li>
<li>Aturan 2 — Prioritas Urutan (*Rule Priority*): jika panjangnya sama, pilih pola yang lebih dulu ditulis.</li>
<li>Mekanisme mundur (*rollback*): simpan `(last_accept_pos, last_accept_token)` setiap kali melewati state terima DFA.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.5.2 &amp; §3.8.3; Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 2 §2.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Masukan `then1` cocok dengan `then` (panjang 4) dan `id` (panjang 5), sehingga *Maximal Munch* memilih `id('then1')`. Untuk `then`, kedua pola panjangnya 4; prioritas urutan memilih kata kunci `then` jika aturannya mendahului `id`.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Letakkan kata kunci tetap di atas pola `id` dalam berkas `.l`. 2) Saat DFA berada di state terima F, catat posisi `forward` dan ID token. 3) Lanjutkan hingga dead state/error, lalu kembalikan `forward` ke posisi terima terakhir.</p>
<h4>Contoh &amp; latihan</h4>
<p>Aturan: (1) `if`, (2) `id = [a-z]+`, (3) `==`, (4) `=`. Pada `ifx==1`, DFA membaca `i` (id), `f` (cocok `if` dan `id`, menang `if`!), `x` (hanya cocok `id`, catat pos=3), lalu `=` (error dari id → rollback ke pos=3, hasil `&lt;id, 'ifx'&gt;`). Berikutnya `==` (panjang 2 &gt; 1 → `&lt;eq&gt;`). Latihan: Apa keluaran lexer untuk `===` dan `ifa` dengan aturan sama?</p>
<h4>Batas Cakupan</h4>
<p>Membahas disambiguasi leksikal deterministik; ambiguitas sintaks CFG (*shift-reduce*) dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan perilaku DFA gabungan pada Subbab D.</p>
<h4>Kesalahan umum</h4>
<p>Meletakkan aturan `id` di atas kata kunci `if`/`while`, sehingga kata kunci tidak dikenali sebagai keyword.</p>
</details>
<details>
<summary><h3>D. Cara Kerja Generator Lexer (Lex/Flex): Gabungan NFA Multi-Token</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan penggabungan pola regex menjadi satu mesin DFA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun NFA gabungan dari pola token dan menentukan pemenang pada setiap state terima DFA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bangun NFA individu N(p₁), N(p₂), ..., N(p_k) untuk tiap pola p_i dengan konstruksi Thompson (Bab 7).</li>
<li>Gabungkan dengan state awal baru s₀ yang memiliki transisi-ε ke semua s_{0,i}; setiap f_i tetap terpisah dan berlabel ID aturan i.</li>
<li>Konversi ke DFA dengan Subset Construction (Bab 5.C); jika subset memuat beberapa f_i, pilih indeks aturan i TERKECIL.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.8.1–3.8.3 (Gambar 3.51–3.54); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 2 §2.3–2.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lex/Flex tidak menjalankan k DFA terpisah. Generator menggabungkan k NFA dengan state awal tunggal s₀, lalu mendeterminisasikannya menjadi SATU tabel DFA. State terima DFA dilabeli aturan p_i berindeks terkecil dalam himpunan bagiannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun N(p_i) dengan state terima f_i berlabel token_i untuk i = 1..k. 2) Tambahkan s₀ dengan δ(s₀, ε) = {s_{0,1}, ..., s_{0,k}}. 3) Gunakan Subset Construction (Bab 5.C) untuk membentuk DFA D. 4) Untuk setiap state S di D yang memuat f_i, tandai S menerima dengan pemenang `min(i | f_i ∈ S)`.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga pola: (1) `a` (f₁=2), (2) `abb` (f₂=6), (3) `a*b+` (f₃=8). Pada NFA gabungan, state awal DFA S₀ = ε-closure({0}) = {0,1,3,7}. Setelah 'a', subset memuat f₁ (aturan 1) dan state lanjutan aturan 2 &amp; 3, sehingga S_a menjadi penerima sementara aturan 1. Setelah 'a','b','b', subset memuat f₂ (aturan 2) dan f₃ (aturan 3); karena 2 &lt; 3, pemenangnya aturan 2 (`abb`)! Latihan: Jika urutan pola (2) dan (3) ditukar, apa pemenang untuk string 'abb'?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada NFA gabungan → DFA; metode pohon sintaks `followpos` dibahas di Bab 9.C.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 5.C dan Bab 7.B dalam satu alur otomatis.</p>
<h4>Kesalahan umum</h4>
<p>Menggabungkan semua f_i menjadi state terima anonim, sehingga DFA kehilangan informasi token yang cocok.</p>
</details>
<details>
<summary><h3>E. Kompresi Tabel Transisi DFA dan Penanganan Kesalahan Leksikal</h3></summary>
<p><strong>Catatan:</strong> Menghemat memori tabel transisi DFA dan menangani karakter ilegal dengan *panic mode*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan kompresi tabel (kelas ekuivalensi karakter dan `default/base/next`) serta pemulihan galat leksikal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tabel mentah berukuran |Q| × 128 (ASCII) atau 256 (UTF-8 byte) dapat memakan megabita.</li>
<li>Kelas Ekuivalensi Karakter (*Character Equivalence Classes*): kelompokkan karakter dengan kolom transisi identik (misalnya 'a'..'z' kecuali huruf khusus menjadi 1 kolom).</li>
<li>Gunakan kompresi *Four-Array* (`default`, `base`, `next`, `check`) ala Comb/Aho–Ullman dan pemulihan galat *panic mode*.</li>
<li>Rujukan: Aho, Lam, Sethi &amp; Ullman (2006, Ed. 2, ISBN 978-0321486813) Bab 3 §3.1.4 &amp; §3.9.8 (Gambar 3.65); Cooper &amp; Torczon (2011, Ed. 2, ISBN 978-0120884780) Bab 2 §2.3–2.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tabel transisi DFA jarang terisi penuh: sebagian besar karakter menuju state mati atau memiliki perilaku sama (misalnya huruf 'b'..'z' di luar kata kunci). Pemetaan byte ke kelas karakter dan penyimpanan hanya transisi yang berbeda dari `default[s]` menyusutkan tabel 80–95% tanpa mengurangi kecepatan O(1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gabungkan kolom simbol identik di seluruh state menjadi k kelas karakter (k ≪ |Σ|). 2) Pilih `default[s]` sebagai state tetangga yang paling mirip dengan baris s. 3) Simpan hanya sel `(s, c)` yang berbeda dari `default[s]` ke array padat `next`/`check`. 4) Untuk karakter tak dikenal (tanpa transisi valid dari s₀), laporkan galat dan lewati 1 karakter (*panic mode*).</p>
<h4>Contoh &amp; latihan</h4>
<p>Lexer C dengan 200 state dan 256 byte masukan memiliki tabel mentah 200 × 256 × 2 byte = 102.400 byte (~100 KB). Jika huruf kecil non-keyword, digit, dan spasi dikelompokkan menjadi 32 kelas ekuivalensi karakter, tabel menjadi 200 × 32 × 2 = 12.800 byte (hemat 87,5%!) dan cukup masuk cache L1 CPU. Latihan: Hitung rasio penghematan memori untuk 500 state dari 128 simbol ASCII yang direduksi menjadi 16 kelas.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kompresi tabel DFA untuk pemindaian cepat; pemulihan galat analisis sintaks dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menutup aplikasi pertama Buku 12 sebelum beralih ke mesin pencocokan pola umum dan ReDoS pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menghentikan kompilator pada karakter ilegal pertama, alih-alih melewatinya dengan *panic mode* agar galat lain tetap dapat dilaporkan.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi 2: Mesin Regex Modern, Pencocokan Pola, dan ReDoS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pencocokan pola modern, batas regex teoretis dan PCRE, kerentanan ReDoS, serta arsitektur aman waktu linear.</p>
<details>
<summary><h3>A. Pencocokan Pola Teks: DFA vs KMP dan Aho–Corasick</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan teori DFA dengan algoritma pencocokan string klasik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan DFA umum dengan spesialisasi DFA linier KMP dan Aho–Corasick.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pencocokan substring tunggal w (panjang m) dalam teks T (panjang n): DFA memindai dalam O(n).</li>
<li>KMP: fungsi kegagalan (*failure function*) adalah versi terkompresi O(m) dari tabel transisi DFA untuk w.</li>
<li>Aho–Corasick memperluas KMP menjadi DFA multi-kata-kunci dengan tautan kegagalan; konstruksi O(∑|w_i|), pemindaian O(n + jumlah cocok).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2 §2.4; Cormen et al. (2022, Introduction to Algorithms, Ed. 4, ISBN 978-0262046305) Bab 32 §32.3–32.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk satu kata kunci panjang m atas alfabet besar |Σ|, tabel DFA penuh memerlukan O(m·|Σ|) ruang. KMP dan Aho–Corasick mengompresi transisi mundur menjadi pointer kegagalan `fail[q]` per state, memakai O(m) ruang dan tetap meniru DFA dalam O(n).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangun trie prefiks untuk {w₁, ..., w_k}. 2) Hitung tautan kegagalan dengan BFS (sufiks terpanjang yang juga prefiks di trie). 3) Pindai T sekali, O(n), mengikuti transisi atau tautan kegagalan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk mencari 1.000 kata kunci (total panjang M = 10.000 karakter) pada alfabet ASCII 128: DFA mentah membutuhkan 10.000 × 128 × 4 byte ≈ 5,12 MB. Aho–Corasick dengan daftar ketetanggaan/tautan kegagalan hanya memakai ~10.000 tautan kegagalan + tepi trie, lebih hemat memori dan tetap linear O(n). Latihan: Bandingkan jumlah transisi keluar per state pada DFA penuh vs KMP untuk pola panjang m = 15 atas |Σ| = 26.</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada hubungan konseptual dengan DFA; bukti KMP/Aho–Corasick dibahas di rumpun Desain dan Analisis Algoritma.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pencarian teks NFA (Bab 3.C) dengan mesin pencari string deterministik.</p>
<h4>Kesalahan umum</h4>
<p>KMP dan Aho–Corasick bukan di luar teori otomata: keduanya DFA dengan tabel transisi mundur terkompresi lewat `fail[q]`.</p>
</details>
<details>
<summary><h3>B. Ekspresi Reguler Teoretis vs Regex Praktis (PCRE: Backreference &amp; Lookahead)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan mengapa fitur regex bahasa pemrograman modern melampaui bahasa reguler.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengenali fitur PCRE non-reguler (*backreference*) dan fitur yang tetap reguler (*lookahead* tetap).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fitur non-reguler: *Backreference* (`(a+)\1` atau `^([01]+)\1$`) mengenali bahasa pengulangan `{ww}`, terbukti non-reguler (Bab 12.C)!</li>
<li>Dampak teoretis: pencocokan regex dengan backreference terbukti **NP-complete** (Aho 1990), sehingga tak dapat disimulasikan DFA/NFA.</li>
<li>Fitur tetap reguler: *Anchor* (`^`, `$`), kelas karakter, pengulangan berbatas `a{3,5}`, dan *lookahead* reguler (dapat disimulasikan lewat irisan DFA, meski mahal).</li>
<li>Rujukan: Cox (2007, swtch.com/~rsc/regexp/regexp1.html); Friedl (2006, Mastering Regular Expressions, Ed. 3, ISBN 978-0596528126) Bab 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Istilah 'regex' di PCRE, Perl, Python `re`, dan JavaScript telah bergeser dari ekspresi reguler Kleene. *Backreference* (`\1`, `\2`) membandingkan dua substring identik berpanjang tak terbatas (`{ww}`), sehingga bahasa keluar dari REG (bahkan CFL!) menuju kompleksitas NP-complete.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa pola untuk `\1`, `\2`, atau rekursi `(?R)`. 2) Tanpanya, pola dijamin reguler dan dapat dijalankan DFA/Thompson dalam O(n·m). 3) Dengan backreference, pisahkan validasi atau batasi panjang masukan karena mesin backtracking berisiko hang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pola PCRE `^(.*)\1$` mengenali bahasa duplikasi `{ww | w ∈ Σ*}` (non-reguler di Bab 12.C!). Pola `^(?!(..+)\1+$)..+$` memakai backreference + negative lookahead pada string uner `1^n` untuk menguji apakah n BILANGAN PRIMA (non-reguler di Bab 12.F!). Latihan: Klasifikasikan mana yang tetap reguler: (a) `[a-z]{3,8}`, (b) `([a-z]+)-\1`, (c) `^(?=.*0)(?=.*1)[01]+$`.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas daya PCRE vs Kleene; bukti formal NP-completeness dibahas di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan alasan bahasa pemrograman populer memilih arsitektur backtracking alih-alih NFA Thompson.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengira semua pola di pustaka `re` Python atau JS reguler, atau *bounded repetition* `a{1,50}` tidak reguler.</p>
</details>
<details>
<summary><h3>C. Catastrophic Backtracking (O(2^n)) dan Kerentanan ReDoS</h3></summary>
<p><strong>Catatan:</strong> Menganalisis bagaimana ambiguitas mesin regex backtracking dapat dimanfaatkan untuk melumpuhkan server (Denial of Service).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendeteksi pola regex rentan ReDoS (*star height / overlapping alternatives*) dan menghitung ledakan langkahnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>*Catastrophic Backtracking*: pengulangan bersarang `(a+)+`, `(a|a)+`, atau alternatif tumpang tindih `(a|ab)*` tanpa akhir yang cocok.</li>
<li>Pola klasik rentan: `^(a+)+$` diuji dengan string `'aaaa...aaaa!'` (gagal pada `!`).</li>
<li>Dampak ReDoS (*Regular Expression Denial of Service*): 1 permintaan HTTP jahat sepanjang 30–50 karakter dapat mengunci 1 inti CPU berjam-jam.</li>
<li>Rujukan: Cox (2007, swtch.com/~rsc/regexp/regexp1.html); Davis et al. (2018, The Impact of Regular Expression Denial of Service in Practice, ESEC/FSE, hlm. 246–257).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Saat mesin backtracking gagal di akhir pola seperti `(a+)+b` pada masukan `a^n c`, ia mencoba seluruh 2^{n-1} cara membagi n huruf 'a' menjadi blok tak kosong sebelum menyerah. Ini menimbulkan kerentanan ReDoS.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Audit *quantifier* bersarang `(R+)+` atau `(R*)*`, serta alternatif dengan irisan tak kosong `(A|B)+` dan L(A) ∩ L(B) ≠ ∅. 2) Uji string pembangkit gagal sepanjang n = 25..30. 3) Faktorkan pola agar deterministik, gunakan *atomic grouping* `(?&gt;...)`, atau ganti mesin ke RE2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk `^(a+)+$` dengan masukan `'a'*25 + '!'`, cara mempartisi 25 huruf 'a' menjadi blok berjumlah ≥ 1 adalah 2^{25-1} = 2²⁴ = 16.777.216 jalur gagal! Pada n = 30, jumlahnya 2²⁹ = 536.870.912; pada n = 40 mencapai 2³⁹ ≈ 5,5 × 10¹¹ langkah (CPU 100% berjam-jam!). Latihan: Mengapa `^([a-zA-Z0-9]+)*$` pada validasi email rentan ReDoS jika diakhiri karakter `@` yang hilang?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada kerentanan algoritmik mesin backtracking; mitigasi keamanan aplikasi web secara luas di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan pohon komputasi NFA (Bab 3.D &amp; Bab 7.E) dengan kerentanan dunia nyata.</p>
<h4>Kesalahan umum</h4>
<p>Menghilangkan ambiguitas hanya pada string cocok; ReDoS justru dipicu string yang GAGAL cocok di karakter terakhir!</p>
</details>
<details>
<summary><h3>D. Arsitektur Mesin NFA Thompson Aman Waktu Linear O(n·m) (RE2 / Rust regex)</h3></summary>
<p><strong>Catatan:</strong> Membedah arsitektur regex modern yang menjamin bebas ReDoS lewat simulasi NFA paralel dan *lazy DFA*.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan perpaduan *lazy DFA*, simulasi NFA Thompson, dan *one-pass NFA* di RE2 dan crate `regex` Rust.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Prinsip RE2 (Google) dan Rust `regex`: menolak *backreference* demi batas waktu O(n·m).</li>
<li>Jalur cepat: *Lazy DFA* menghitung entri tabel hanya saat dibutuhkan (*on-demand*) dan menyimpannya di cache berbatas memori.</li>
<li>Jalur cadangan: jika cache penuh (ledakan state seperti Bab 3.E), mesin beralih ke simulasi NFA Thompson (Pike VM), O(n·m).</li>
<li>Rujukan: Cox (2010, Regular Expression Matching: the Virtual Machine Approach, swtch.com/~rsc/regexp/regexp2.html); Cox (2007, swtch.com/~rsc/regexp/regexp1.html).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>RE2 dan Rust `regex` menggabungkan teori otomata secara hibrid: *lazy DFA* memindai pola normal dalam O(n), seperti kode mesin DFA terkompilasi. Untuk pola berisiko ledakan state 2^m, batas cache memicu perpindahan ke simulasi Thompson NFA (Pike VM), dengan memori O(m) dan waktu O(n·m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kompilasi regex ke bytecode NFA Thompson berukuran O(m). 2) Jalankan *lazy DFA* dengan anggaran cache (misal 8 MB); hitung transisi baru via `ε-closure(move(S, c))` saat cache miss. 3) Jika cache meluap (*thrashing*), beralih ke Pike VM (simulasi NFA serentak).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pola `^(a+)+$` dengan `a^40 + '!'` (Subbab C), PCRE memerlukan 2³⁹ ≈ 5,5 × 10¹¹ langkah. RE2 mengompilasinya menjadi ~8 state NFA dan menyelesaikannya via lazy DFA (~41 langkah!) atau Thompson NFA (~41 × 8 = 328 langkah) dalam &lt; 1 mikrodetik! Latihan: Mengapa RE2 tidak mendukung `\1` (*backreference*)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada arsitektur otomata regex linear; rincian *submatch extraction* (grup penangkap) lewat Pike VM diringkas.</p>
<h4>Keterkaitan</h4>
<p>Puncak rekayasa teori NFA (Bab 3–4), Subset Construction (Bab 5), dan Thompson (Bab 7).</p>
<h4>Kesalahan umum</h4>
<p>Simulasi NFA Thompson tidak selalu lebih lambat daripada backtracking: *lazy DFA* secepat C pada kasus umum, dan Thompson jutaan kali lebih cepat pada kasus buruk!</p>
</details>
<details>
<summary><h3>E. Bit-Parallelism (Shift-Or / Myers) untuk Pencocokan Pola Cepat</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan simulasi NFA langsung dengan operasi bitwise register CPU (AND, OR, SHIFT).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjalankan Shift-Or untuk pola m ≤ 64 dalam O(n) dengan integer 64-bit.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ide *Bit-Parallelism* (Baeza-Yates &amp; Gonnet 1992): wakili seluruh vektor state aktif NFA (m ≤ 64 state) dalam SATU register `uint64_t`!</li>
<li>Tabel masker `B[c]` untuk tiap karakter c ∈ Σ menyimpan posisi pola yang cocok dengan c.</li>
<li>Pembaruan semua state NFA per karakter teks hanya 2 instruksi CPU: `R = (R &lt;&lt; 1) | B[c]` (konvensi bit 0 = aktif).</li>
<li>Rujukan: Baeza-Yates &amp; Gonnet (1992, A new approach to text searching, Comm. ACM 35(10):74–82); Navarro &amp; Raffinot (2002, Flexible Pattern Matching in Strings, ISBN 978-0521813075) Bab 2 &amp; Bab 3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk NFA berbentuk rantai atau pola perkiraan (*approximate matching*), himpunan state aktif sepanjang m ≤ w_word (misal 64 bit) dikemas dalam satu kata mesin (*machine word*). Semua posisi bergeser serentak dalam O(1) per karakter masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk P = p₀p₁...p_{m-1}, buat masker `B[c]`: bit ke-j 0 jika P[j] == c (1 jika tidak). 2) Inisialisasi `R = ~0` (semua 1 = tidak aktif). 3) Untuk tiap karakter c: `R = (R &lt;&lt; 1) | B[c]`. 4) Pola cocok jika bit ke-(m−1) pada R 0 (`(R &amp; (1 &lt;&lt; (m-1))) == 0`).</p>
<h4>Contoh &amp; latihan</h4>
<p>Cari `aba` (m = 3) pada `baba`: B['a'] = 010₂ (bit 0 dan 2 bernilai 0), B['b'] = 101₂ (bit 1 bernilai 0). Mulai R = 111₂. Baca 'b': (111&lt;&lt;1)|101 = 111₂. Baca 'a': (110)|010 = 110₂ (bit 0 aktif!). Baca 'b': (100)|101 = 101₂ (bit 1 aktif!). Baca 'a': (010)|010 = 010₂ → bit ke-2 0 → COCOK di akhir `'baba'`! Latihan: Hitung masker B['0'] dan B['1'] untuk pola `0110` (m = 4).</p>
<h4>Batas Cakupan</h4>
<p>Efektif untuk pola ≤ 64 (atau kelipatan kata SIMD) dan pencocokan terstruktur; regex umum kompleks tetap memakai Pike VM/DFA.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan implementasi perangkat keras simulasi himpunan state aktif NFA (Bab 3.B &amp; 3.D).</p>
<h4>Kesalahan umum</h4>
<p>Dalam konvensi Shift-Or, bit `0` menandakan state aktif agar OR dengan `B[c]` mematikan posisi tak cocok tanpa instruksi NOT tambahan.</p>
</details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Otomata Berhingga, Batas Komputasi, dan Jembatan ke Buku 13–15</h2></summary>
<p><strong>Catatan:</strong> Bab penutup: peta ekuivalensi bahasa reguler, kompleksitas algoritma, dan transisi ke Buku 13, 14, dan 15.</p>
<details>
<summary><h3>A. Peta Ekuivalensi Menyeluruh: DFA ↔ NFA ↔ ε-NFA ↔ Regex ↔ Tata Bahasa Reguler</h3></summary>
<p><strong>Catatan:</strong> Menyatukan lima formalisme dalam satu kelas bahasa, REG.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menelusuri konversi dua arah kelima representasi bahasa reguler dan teorema penghubungnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lingkaran mesin: DFA ⊂ NFA ⊂ ε-NFA → DFA (Subset Construction, Rabin–Scott 1959).</li>
<li>Mesin ↔ ekspresi: Regex → ε-NFA (Thompson 1968), DFA → Regex (GNFA/Eliminasi State/Arden, Kleene 1956), dan Regex → DFA langsung (Pohon Sintaks / Brzozowski 1964).</li>
<li>Mesin ↔ tata bahasa: DFA ↔ Tata Bahasa Kanan-Linear ↔ Tata Bahasa Kiri-Linear (via Reversal).</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 2–4; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.1–1.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Lima model—DFA, NFA, ε-NFA, Regex, dan Tata Bahasa Kanan/Kiri-Linear—mendefinisikan kelas bahasa yang sama, REG.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Buat peta 5 simpul (DFA, NFA, ε-NFA, Regex, Reg-Grammar). 2) Cari konversi terpendek tiap pasangan (misal Regex → DFA via Pohon Sintaks atau Thompson + Subset). 3) Verifikasi bahasa tetap sama pada tiap panah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bahasa 'string biner berakhiran 01' memiliki 5 wujud setara: (1) Regex `(0+1)*01`; (2) ε-NFA Thompson (10 state); (3) NFA murni (3 state); (4) DFA minimal (3 state: q₀, q₁, q₂); (5) Tata bahasa kanan-linear `S → 0S|1S|0A, A → 1B, B → ε`. Semuanya menerima string yang sama! Latihan: Tuliskan 5 representasi bahasa 'jumlah 1 genap' atas {0, 1}.</p>
<h4>Batas Cakupan</h4>
<p>Hanya untuk kelas REG; tidak berlaku pada CFL (DPDA ⊂ NPDA secara sejati, Buku 13).</p>
<h4>Keterkaitan</h4>
<p>Menyatukan materi konstruktif Bab 2 hingga Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengira ukuran semua representasi sama, padahal NFA → DFA bisa meledak 2^n dan DFA → Regex 4^n!</p>
</details>
<details>
<summary><h3>B. Perbandingan Kompleksitas Waktu &amp; Ruang Seluruh Algoritma Konversi dan Keputusan</h3></summary>
<p><strong>Catatan:</strong> Rekap kompleksitas algoritma inti Buku 12 sebagai panduan pemilihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan kompleksitas waktu dan ruang operasi standar pada DFA, NFA, dan Regex.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keanggotaan DFA: waktu O(|w|); keanggotaan NFA Thompson: waktu O(|w|·|Q|²), ruang O(|Q|).</li>
<li>Regex → ε-NFA: O(|R|); NFA → DFA: O(|Σ|·2^{|Q|}) kasus terburuk; DFA → Regex: 2^{O(|Q|)}.</li>
<li>Minimisasi DFA: Table-Filling O(|Q|²|Σ|) vs Hopcroft O(|Σ|·|Q| log |Q|); uji kekosongan/ekuivalensi DFA polinomial, sedangkan NFA/Regex PSPACE-complete.</li>
<li>Rujukan: Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.3–4.4; Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 &amp; Bab 4 §4.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>DFA, NFA, dan Regex setara secara teori, tetapi kompleksitasnya berbeda tajam: hampir semua keputusan DFA (keanggotaan, kekosongan, inklusi, ekuivalensi, minimisasi) polinomial, sementara kesetaraan NFA atau Regex PSPACE-complete.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Untuk banyak operasi Boolean/keputusan atau pemindaian cepat, jika |Q_DFA| terkendali, konversi ke DFA minimal via Hopcroft O(n log n). 2) Jika berisiko ledakan 2^n, pertahankan NFA Thompson dan simulasikan dalam O(|w|·m).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk membandingkan R₁ dan R₂, konversi ke DFA minimal lalu uji isomorfisma (Bab 14.D) polinomial terhadap |Q_DFA|. Namun, jika |R| = 20 menghasilkan DFA 2²⁰ = 10⁶ state, waktu total tetap eksponensial terhadap |R|! Pada dua DFA masing-masing 1.000 state, uji ekuivalensi selesai dalam ~10⁶ langkah (&lt; 5 ms). Latihan: Bandingkan kompleksitas uji kekosongan pada DFA vs komplemen DFA.</p>
<h4>Batas Cakupan</h4>
<p>Status PSPACE-complete untuk NFA/Regex disebut sebagai pembanding; bukti reduksi dibahas di Buku 15.</p>
<h4>Keterkaitan</h4>
<p>Merangkum aspek algoritmik Bab 5, Bab 7, Bab 8, dan Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengira EQ_DFA polinomial berarti EQ_NFA dan EQ_Regex juga polinomial.</p>
</details>
<details>
<summary><h3>C. Mengapa Memori Terbatas O(1) Tidak Mampu Mengenali Tanda Kurung Seimbang</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan Pumping Lemma dan Myhill–Nerode dengan batas komputasi tanpa tumpukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan batas otomata berhingga pada persoalan bersarang, penghitungan tak terbatas, dan perkalian bilangan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>DFA dengan k state hanya memiliki ⌈log₂ k⌉ bit memori kerja (O(1) terhadap panjang masukan n).</li>
<li>Untuk mengenali `(^n )^n` atau keseimbangan kurung sebarang, mesin harus mengingat kedalaman kurung buka yang belum ditutup—perlu Ω(log n) atau Ω(n) ruang.</li>
<li>Masalah mustahil bagi DFA/Regex murni: HTML/XML bersarang sebarang, keseimbangan kurung aritmetika, palindrom, dan bilangan prima.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 1 §1.4 &amp; Bab 2; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 4 §4.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Otomata berhingga adalah komputer ber-RAM konstan O(1), membaca masukan sekali dari kiri ke kanan tanpa menulis ulang. Jika informasi pembeda prefiks tumbuh tak terbatas terhadap panjang masukan (misalnya jumlah '(' terbuka), kelas Myhill–Nerode tak berhingga sehingga DFA mustahil dibangun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa apakah masalah perlu mencatat besaran tak terbatas (penghitung, tumpukan, atau perbandingan jarak jauh). 2) Buktikan kelas ≡_L tak berhingga via Myhill–Nerode (Bab 13.C). 3) Tentukan model memori minimal berikutnya (tumpukan LIFO atau pita baca-tulis).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk memvalidasi HTML/JSON bersarang hingga kedalaman D, DFA ber-state D+1 hanya memvalidasi kedalaman ≤ D; ia gagal pada kedalaman D+1. Menurut Myhill–Nerode, prefiks {`(^n` | n ≥ 1} terpisah berpasangan oleh `)^m`, sehingga perlu ∞ state. Karena itu, 'parsing HTML dengan regex' secara umum mustahil! Latihan: Berapa state minimum DFA untuk kurung seimbang dengan kedalaman maks 4?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas memori O(1); solusi dengan 1 tumpukan dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 12–13 dengan motivasi model lebih kuat pada Subbab D–E.</p>
<h4>Kesalahan umum</h4>
<p>Mengakali regex murni untuk mem-parse bahasa bersarang sebarang tanpa parser CFG.</p>
</details>
<details>
<summary><h3>D. Jembatan ke Buku 13: Dari Otomata Berhingga ke Pushdown Automaton (PDA) dan CFG</h3></summary>
<p><strong>Catatan:</strong> Pengantar buku berikutnya: menambahkan satu komponen memori, Stack (Tumpukan).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan bagaimana 1 tumpukan LIFO memperluas DFA/NFA menjadi PDA yang setara dengan CFG (Buku 13).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Evolusi model: DFA/NFA (tanpa memori eksternal) + 1 Tumpukan LIFO = Pushdown Automaton (PDA).</li>
<li>PDA mengenali {0^n 1^n} dan kurung seimbang dengan mendorong `0` ke stack, lalu mengeluarkan tiap simbol saat membaca `1`.</li>
<li>Berbeda dari Buku 12, versi deterministik PDA (DPDA) TIDAK setara dengan non-deterministik (NPDA), dan CFL tidak tertutup terhadap irisan maupun komplemen!</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 2 §2.1–2.2; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 5–7.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Menambahkan tumpukan (*stack*) tak terbatas berakses LIFO (*Last-In First-Out*) ke NFA menghasilkan Pushdown Automaton (PDA), setara daya ekspresinya dengan Tata Bahasa Bebas Konteks (CFG). Pada kompilator, token keluaran Lexer (Buku 12) diserahkan ke Parser LL/LR berbasis CFG/PDA (Buku 13).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi pola yang ditolak Buku 12 (seperti `a^n b^n` atau pohon ekspresi aritmetika). 2) Rancang aturan produksi CFG A → α dan uji dengan parser top-down (LL) atau bottom-up (LR/SLR/LALR) di Buku 13. 3) Jangan anggap ekuivalensi deterministik Buku 12 otomatis berlaku pada PDA.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk {0^n 1^n | n ≥ 1}, DFA gagal karena perlu ∞ state; PDA cukup 3 state dan stack: saat membaca '0', dorong `X`; saat membaca '1', pop `X`; terima jika stack tepat kosong di akhir. Untuk w = '0011', tinggi stack 0 → 1 → 2 → 1 → 0 (terima!). Latihan: Jelaskan mengapa satu tumpukan gagal mengenali {0^n 1^n 2^n}, yang membutuhkan dua tumpukan atau Mesin Turing di Buku 14.</p>
<h4>Batas Cakupan</h4>
<p>Pengantar saja; teori derivasi CFG, pohon parse, ambiguitas, dan parsing LL/LR dibahas di Buku 13.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan penutup Buku 12 dengan pembukaan Buku 13 (*CFG dan Parsing: LL dan LR*).</p>
<h4>Kesalahan umum</h4>
<p>Mengira DPDA = NPDA karena Buku 12 membuktikan DFA = NFA.</p>
</details>
<details>
<summary><h3>E. Jembatan ke Buku 14–15: Dari DFA/Regex ke Mesin Turing, Decidability, dan Kompleksitas</h3></summary>
<p><strong>Catatan:</strong> Memperluas cakrawala dari masalah *decidable* menuju batas komputasi universal dan kompleksitas NP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memetakan persoalan Buku 12 ke hierarki decidability (Buku 14) dan kelas P/NP/PSPACE (Buku 15).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Mesin Turing (Buku 14) memiliki pita baca-tulis dua arah tak terbatas; bahkan 2 tumpukan setara Mesin Turing!</li>
<li>Persoalan `A_DFA`, `E_DFA`, `EQ_DFA` pada Buku 12 semuanya *decidable* (Bab 14.E), berbeda dari *Halting Problem* yang *undecidable* di Buku 14.</li>
<li>Jembatan kompleksitas (Buku 15): `A_DFA ∈ P`, `EQ_NFA ∈ PSPACE-complete`, dan pencocokan regex dengan *backreference* ∈ NP-complete.</li>
<li>Rujukan: Sipser (2012, Ed. 3, ISBN 978-1133187790) Bab 3, Bab 4 §4.1–4.2, &amp; Bab 7–8; Hopcroft, Motwani &amp; Ullman (2006, Ed. 3, ISBN 978-0321455369) Bab 8–10.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pita baca-tulis dua arah tanpa batas menjadikan mesin Mesin Turing (Buku 14), yang mampu menghitung seluruh fungsi algoritmik (Tesis Church–Turing), tetapi tak menjamin keputusan seperti DFA: `EQ_TM` dan *Halting Problem* *undecidable*. Dalam efisiensi (Buku 15), transisi DFA (`P`) ke NFA/Regex (`PSPACE`) dan backreference (`NP`) menjadi kajian kelas kompleksitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan `A_DFA`, `E_DFA`, `EQ_DFA` dari Bab 14 sebagai contoh masalah *decidable* sebelum Bab 4 Sipser / Buku 14. 2) Bandingkan reduksi kesetaraan NFA dan backreference terhadap SAT di Buku 15.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tangga kompleksitas antar-buku: menguji w ∈ L(DFA) perlu O(|w|) (`P`, Buku 12); menguji L(CFG₁) = L(CFG₂) *undecidable* (Buku 13–14); kesetaraan dua NFA `PSPACE-complete` (Buku 15); kecocokan regex PCRE dengan backreference `\1` `NP-complete` (Bab 17.B → Buku 15)! Latihan: Susun tabel decidability untuk `A_DFA`, `E_DFA`, `EQ_DFA`, `EQ_CFG`, dan `A_TM`.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memetakan konsep menuju Buku 14 dan Buku 15; bukti decidability TM dan reduksi NP-complete tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Menutup Buku 12 dan mengarahkan estafet ke Buku 13 (*CFG dan Parsing: LL dan LR*).</p>
<h4>Kesalahan umum</h4>
<p>Mengira `EQ_DFA` yang mudah diputuskan berarti `EQ_CFG` dan `EQ_TM` juga dapat diputuskan.</p>
</details>
</details>
