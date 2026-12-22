<h1>Ruang Metrik Lengkap dan Penyempurnaan</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> kelengkapan abstrak pada ruang metrik (X, d) — barisan Cauchy, teorema perpotongan tertutup-mengecil (Cantor), pewarisan sifat lengkap ke subruang dan hasil kali, isometri serta non-topologisitas kelengkapan, konstruksi dan ketunggalan penyempurnaan ruang metrik, perluasan pemetaan kontinu seragam, dan kajian kasus ruang fungsi serta bilangan p-adik; aksioma kelengkapan serta konstruksi bilangan real menjadi milik cabang Calculus Buku 39, dan teorema titik tetap pemetaan kontraktif Banach menjadi milik Buku 20.</p>

<ol>
  <li><strong>Bab 1: Gagasan Kelengkapan dalam Ruang Metrik</strong> (5 subbab)</li>
  <li><strong>Bab 2: Barisan Cauchy dan Sifat Aljabar-Metrik Dasarnya</strong> (6 subbab)</li>
  <li><strong>Bab 3: Perbedaan Konvergensi dan Sifat Cauchy serta Subbarisan</strong> (5 subbab)</li>
  <li><strong>Bab 4: Katalog Ruang Metrik Lengkap Klasik</strong> (6 subbab)</li>
  <li><strong>Bab 5: Katalog Ruang Metrik Tak Lengkap dan Fenomena Celah</strong> (5 subbab)</li>
  <li><strong>Bab 6: Teorema Perpotongan Tertutup-Mengecil (Cantor)</strong> (6 subbab)</li>
  <li><strong>Bab 7: Pewarisan Sifat Lengkap ke Subruang Tertutup dan Rapat</strong> (5 subbab)</li>
  <li><strong>Bab 8: Kelengkapan Ruang Hasil Kali Berhingga dan Terhitung</strong> (6 subbab)</li>
  <li><strong>Bab 9: Isometri, Ekuivalensi Metrik, dan Non-Topologisitas Kelengkapan</strong> (5 subbab)</li>
  <li><strong>Bab 10: Gagasan dan Spesifikasi Universal Penyempurnaan Ruang Metrik</strong> (6 subbab)</li>
  <li><strong>Bab 11: Konstruksi Penyempurnaan via Kelas Ekuivalensi Barisan Cauchy</strong> (5 subbab)</li>
  <li><strong>Bab 12: Ketunggalan Penyempurnaan dan Perluasan Pemetaan Kontinu Seragam</strong> (6 subbab)</li>
  <li><strong>Bab 13: Ruang Fungsi Kontinu dan Konvergensi Seragam dalam Kelengkapan</strong> (5 subbab)</li>
  <li><strong>Bab 14: Ilustrasi Penyempurnaan: Ruang Bilangan p-Adik dan Ruang L¹</strong> (6 subbab)</li>
  <li><strong>Bab 15: Tabel Perbandingan Ruang dan Status Kelengkapannya</strong> (5 subbab)</li>
  <li><strong>Bab 16: Kesalahan Umum, Miskonsepsi, dan Contoh Tandingan</strong> (5 subbab)</li>
  <li><strong>Bab 17: Latihan Terstruktur Barisan Cauchy dan Uji Kelengkapan</strong> (6 subbab)</li>
  <li><strong>Bab 18: Latihan Terstruktur Teorema Cantor dan Penyempurnaan</strong> (5 subbab)</li>
  <li><strong>Bab 19: Kajian Kasus Penyempurnaan Ruang Fungsi dan Jembatan Analisis</strong> (6 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan Kelengkapan dalam Ruang Metrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membingkai konsep kelengkapan secara abstrak pada ruang metrik (X, d) tanpa mengulang konstruksi aksioma bilangan real. Fokus utamanya adalah intuisi ketiadaan 'celah' limit, peran metrik dalam mendefinisikan kedekatan internal, serta peta batas buku terhadap Calculus Buku 39 dan Analisis Buku 20.</p>

  <details>
  <summary><h3>A. Motivasi 'celah limit' pada ruang metrik abstrak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa konvergensi internal tidak otomatis menjamin keberadaan titik limit di dalam ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami celah limit melalui contoh barisan pendekatan tanpa titik tujuan di dalam ruang asal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fenomena barisan yang sukunya saling merapat tetapi tidak memiliki limit di dalam X</li>
    <li>Perbedaan intuisi lubang geometris pada (0, 1) dan lubang aljabar pada ℚ</li>
    <li>Kaitan celah limit dengan kebutuhan analisis di ruang berdimensi tak hingga (Kreyszig, 1978)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang metrik (X, d) dengan fungsi jarak d: X × X → [0, ∞) yang memenuhi non-negativitas, identitas tak terbedakan, simetri, dan ketaksamaan segitiga. Barisan (xₙ) di X disebut konvergen ke x ∈ X bila ∀ε lebih dari 0, ∃N ∈ ℕ sehingga n ≥ N mengakibatkan d(xₙ, x) kurang dari ε.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur deteksi celah awal: (1) Bangun barisan (xₙ) di X; (2) Ukur selisih antarsuku d(xₙ, xₘ) untuk n, m besar; (3) Periksa apakah kandidat limit x* berada di X atau di luar X. Bila d(xₙ, xₘ) → 0 namun tidak ada x ∈ X dengan d(xₙ, x) → 0, maka X memiliki celah limit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = (0, 2) dengan d(x, y) = |x − y|, barisan xₙ = 1/(n+1) mempunyai jarak d(xₙ, xₘ) = |1/(n+1) − 1/(m+1)| ≤ 1/min(n+1, m+1) → 0, namun kandidat limit x* = 0 ∉ (0, 2). Jawaban: (0, 2) memiliki celah di 0 sehingga tidak lengkap. Latihan: Tunjukkan bahwa barisan yₙ = 2 − 1/(n+2) di X = (0, 2) juga membentuk celah di batas kanan ruang.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menurunkan sifat umum barisan Cauchy atau membuktikan ketunggalan penyempurnaan; konstruksi Dedekind/supremum ℝ berada di Calculus Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: definisi dasar ruang metrik dan bola terbuka pada Buku 01–03. Berlanjut ke Subbab B untuk definisi formal kelengkapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap ruang yang memiliki batas atas otomatis bebas dari celah limit, padahal himpunan terbatas seperti (0, 1) tetap kehilangan titik batasnya.</p>
  </details>

  <details>
  <summary><h3>B. Definisi formal ruang metrik lengkap</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat tepat agar suatu pasangan (X, d) disebut ruang metrik lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai definisi formal kelengkapan serta membedakan peran X dan metrik d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumusan kuantor definisi kelengkapan (Munkres, 2000; Sutherland, 2009)</li>
    <li>Penekanan bahwa kelengkapan adalah sifat pasangan (X, d), bukan himpunan X semata</li>
    <li>Hubungan langsung antara definisi lengkap dan ketiadaan barisan Cauchy yang gagal konvergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan (X, d) disebut ruang metrik lengkap apabila setiap barisan Cauchy (xₙ) di X konvergen ke suatu titik x ∈ X. Artinya, bila ∀ε lebih dari 0 ∃N ∈ ℕ dengan ∀m, n ≥ N berlaku d(xₙ, xₘ) kurang dari ε, maka ∃x ∈ X sehingga ∀ε lebih dari 0 ∃M ∈ ℕ dengan ∀n ≥ M berlaku d(xₙ, x) kurang dari ε.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi kelengkapan langsung: (1) Ambil sembarang barisan Cauchy (xₙ) di X; (2) Gunakan sifat khusus ruang (X, d) untuk mengonstruksi kandidat limit x*; (3) Buktikan keanggotaan x* ∈ X; (4) Buktikan lim_{n→∞} d(xₙ, x*) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang himpunan satu titik X = {a} dengan d(a, a) = 0, setiap barisan berbentuk xₙ = a dan d(xₙ, a) = 0 kurang dari ε untuk semua n ≥ 1. Jawaban: ({a}, d) lengkap secara trivial. Latihan: Periksa apakah ruang dua titik X = {0, 1} dengan metrik diskrit d(x, y) = 1 untuk x ≠ y bersifat lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menetapkan definisi kerja; contoh-contoh besar ruang fungsi dan ruang urutan dikaji khusus pada Bab 4 dan Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas intuisi Subbab A; menjadi fondasi seluruh Bab 2–19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kuantor '∃x ∈ X' sebelum syarat 'untuk setiap barisan Cauchy', sehingga maknanya keliru menjadi satu titik untuk semua barisan.</p>
  </details>

  <details>
  <summary><h3>C. Ketergantungan kelengkapan pada metrik d</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu himpunan dasar yang sama dapat lengkap terhadap satu metrik tetapi tak lengkap terhadap metrik lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dua metrik pada himpunan yang sama dari sisi sifat kelengkapannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua metrik topologis setara dapat memiliki status kelengkapan berbeda</li>
    <li>Contoh klasik ℝ dengan metrik Euclidean vs metrik arctan</li>
    <li>Konsekuensi bahwa kelengkapan adalah invarian metrik seragam, bukan topologis (Carothers, 2000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan dua metrik d₁ dan d₂ pada X. Keduanya disebut setara secara topologis jika menghasilkan koleksi himpunan terbuka yang sama. Metrik terbatas standar pada ℝ dapat didefinisikan oleh d_arctan(x, y) = |arctan(x) − arctan(y)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembandingan: (1) Buktikan d₁ dan d₂ menginduksi topologi yang sama; (2) Bangun barisan (xₙ) yang memenuhi syarat Cauchy di d₂; (3) Uji apakah (xₙ) memiliki limit di X. Jika tidak, (X, d₂) tak lengkap meski (X, d₁) lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℝ, bandingkan d₁(x, y) = |x − y| dan d₂(x, y) = |arctan(x) − arctan(y)|. Ambil xₙ = n. Di d₂, d₂(n, m) = |arctan(n) − arctan(m)| → |π/2 − π/2| = 0 sehingga (n) Cauchy di d₂, namun tidak ada x ∈ ℝ dengan arctan(n) → arctan(x). Jawaban: (ℝ, d₁) lengkap, sedangkan (ℝ, d₂) tak lengkap. Latihan: Uji kelengkapan (ℝ, d₃) dengan d₃(x, y) = |e⁻ˣ − e⁻ʸ| memakai barisan xₙ = n.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi menyeluruh tentang ekuivalensi Lipschitz dan isometri dibahas mendalam di Bab 9; di sini cukup bukti pemisahan konsep dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Subbab B dengan contoh nyata; menjadi jembatan menuju Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa karena d₁ dan d₂ menghasilkan himpunan terbuka yang identik, maka kelengkapan otomatis ikut sama.</p>
  </details>

  <details>
  <summary><h3>D. Peran kelengkapan dalam analisis dan topologi modern</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi strategis ruang lengkap dalam teorema fundamental analisis tanpa mengambil alih bukti teorema di luar cakupan buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi tiga pilar besar yang bertumpu pada sifat kelengkapan suatu ruang metrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelengkapan sebagai jembatan menuju ruang Banach dan Hilbert (Kreyszig, 1978)</li>
    <li>Keterkaitan dengan teorema kategori Baire dan keberadaan solusi limit</li>
    <li>Penegasan batas buku: titik tetap pemetaan kontraktif Banach milik Buku 20</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang bernorma lengkap disebut ruang Banach; ruang hasil kali dalam lengkap disebut ruang Hilbert. Sifat kelengkapan menjamin barisan aproksimasi yang jaraknya mengecil secara geometris memiliki limit di ruang tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerangka pemetaan kebutuhan: (1) Identifikasi apakah masalah membutuhkan eksistensi limit suatu proses iterasi atau deret; (2) Periksa apakah ruang kerja lengkap; (3) Jika tidak lengkap, beralih ke penyempurnaan atau subruang tertutup yang lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam ruang polinom P([0,1]) dengan norma sup ‖f‖∞ = sup_{t∈[0,1]} |f(t)|, barisan jumlah parsial Taylor Sₙ(t) = ∑_{k=0}ⁿ tᵏ/k! memenuhi ‖Sₙ − Sₘ‖∞ ≤ ∑_{k=m+1}ⁿ 1/k! → 0 (untuk n lebih dari m), namun limitnya f(t) = eᵗ bukan polinom. Jawaban: agar eᵗ tersedia sebagai limit, ruang perlu disempurnakan menjadi C([0,1]). Latihan: Sebutkan satu alasan mengapa ketiadaan kelengkapan menghambat penjumlahan deret mutlak di ruang bernorma.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema titik tetap kontraktif (Banach, 1922) hanya disinggung sebagai motivasi dan sepenuhnya menjadi cakupan Buku 20; aksioma kelengkapan ℝ menjadi cakupan Calculus Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Topologi ruang metrik dengan cabang Analisis Fungsional di buku lanjut.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan kelengkapan dengan kekompakan sekuensial, padahal ℝ lengkap tetapi tidak kompak.</p>
  </details>

  <details>
  <summary><h3>E. Peta cakupan buku dan prasyarat pembaca</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prasyarat minimal, tujuan akhir, dan alur kerja Bab 1–19 secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kontrak belajar antara teori abstrak, contoh konkret, dan latihan terstruktur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan tiga blok besar buku: teori Cauchy (Bab 1–8), penyempurnaan (Bab 9–14), evaluasi & kasus (Bab 15–19)</li>
    <li>Notasi baku yang dipertahankan di seluruh buku</li>
    <li>Rujukan lintas buku dalam rumpun 01. Ruang Metrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi konsisten: (X, d) ruang metrik, B(x, r) = {y ∈ X : d(x, y) kurang dari r} bola terbuka, B̄(x, r) atau D(x, r) bola tertutup, diam(A) = sup{d(x, y) : x, y ∈ A}, cl(A) atau Ā penutupan himpunan A, dan (X̂, d̂) penyempurnaan ruang (X, d) (Sutherland, 2009).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pembacaan yang disarankan: kuasai definisi dan bukti ketaksamaan di Bab 1–3, bangun intuisi lewat contoh lengkap/tak lengkap di Bab 4–5, pahami teorema struktural di Bab 6–8, lalu kuasai konstruksi universal penyempurnaan di Bab 10–12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang C([0,1]) dengan d∞(f, g) = max_{t∈[0,1]} |f(t) − g(t)|, diameter bola B(0, 2) tepat sama dengan diam(B(0, 2)) = 4 karena fungsi konstan f(t) = 1,9 dan g(t) = −1,9 memberi jarak 3,8 dan batas atas 4 tercapai dalam supremum. Jawaban: diam(B(0, 2)) = 4. Latihan: Tentukan diameter bola terbuka B(0, 2) pada ruang diskrit dengan tiga elemen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian aksioma ruang metrik dari Buku 01 maupun sifat kekompakan dasar dari Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengarahkan pembaca langsung ke definisi teknis barisan Cauchy pada Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan Bab 4–5 dan langsung melompat ke konstruksi kuosien penyempurnaan tanpa repertoar contoh ruang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Barisan Cauchy dan Sifat Aljabar-Metrik Dasarnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah definisi barisan Cauchy, karakterisasi ekuivalen menggunakan diameter ekor barisan, sifat keterbatasan, serta kestabilan barisan Cauchy terhadap manipulasi indeks dan pemetaan Lipschitz/kontinu seragam.</p>

  <details>
  <summary><h3>A. Definisi formal barisan Cauchy dan makna kuantor</h3></summary>
  <p><strong>Catatan:</strong> Membedah struktur logika ε–N pada definisi barisan Cauchy dan menuliskan negasinya secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan definisi Cauchy untuk membuktikan atau menyangkal suatu barisan bersifat Cauchy.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumusan formal ε–N dengan dua indeks n dan m (Rudin, 1976)</li>
    <li>Negasi logis: tidak Cauchy berarti terdapat ε₀ lebih dari 0 dan pasangan indeks besar berjarak ≥ ε₀</li>
    <li>Mengapa kondisi d(xₙ, xₙ₊₁) → 0 tidak cukup sebagai pengganti Cauchy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (xₙ) di (X, d) disebut Cauchy jika ∀ε lebih dari 0, ∃N ∈ ℕ sehingga ∀m, n ≥ N berlaku d(xₙ, xₘ) kurang dari ε. Negasinya: ∃ε₀ lebih dari 0 sehingga ∀N ∈ ℕ, ∃m, n ≥ N dengan d(xₙ, xₘ) ≥ ε₀.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji positif Cauchy: (1) Tetapkan ε lebih dari 0; (2) Cari batas atas d(xₙ, xₘ) dalam bentuk φ(min(n, m)) yang menuju 0; (3) Pilih N sehingga φ(N) kurang dari ε. Uji negatif: tunjukkan pasangan indeks spesifik (n_k, m_k) → ∞ dengan d(x_{n_k}, x_{m_k}) ≥ ε₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ dengan metrik biasa, tinjau barisan harmonik Hₙ = ∑_{k=1}ⁿ 1/k. Walaupun d(Hₙ, Hₙ₊₁) = 1/(n+1) → 0, ambil m = 2n: H_{2n} − Hₙ = ∑_{k=n+1}^{2n} 1/k ≥ n · (1/(2n)) = 1/2. Jawaban: (Hₙ) bukan barisan Cauchy dengan saksi ε₀ = 1/2. Latihan: Tunjukkan bahwa xₙ = √n juga memenuhi |xₙ₊₁ − xₙ| → 0 tetapi bukan barisan Cauchy (gunakan m = 4n).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas konvergensi barisan Cauchy di ruang lengkap; fokus pada sifat intrinsik barisan di sembarang ruang metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan notasi Bab 1; menjadi prasyarat langsung bagi Subbab B–F dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat 'd(xₙ, xₙ₊₁) kurang dari ε untuk semua n ≥ N' setara dengan syarat Cauchy.</p>
  </details>

  <details>
  <summary><h3>B. Karakterisasi ekor barisan menggunakan diameter</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan sifat Cauchy melalui diameter himpunan ekor Eₙ = {x_k : k ≥ n}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan syarat dua indeks pada barisan Cauchy dengan barisan diameter yang monoton turun ke nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan ekor Eₙ = {xₙ, xₙ₊₁, xₙ₊₂, …}</li>
    <li>Teorema: (xₙ) Cauchy ⇔ lim_{n→∞} diam(Eₙ) = 0 (Carothers, 2000)</li>
    <li>Keuntungan perspektif ekor dalam membuktikan teorema perpotongan Cantor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan tak kosong A ⊂ X, diam(A) = sup{d(x, y) : x, y ∈ A}. Ekor ke-N adalah E_N = {x_k : k ≥ N}, yang membentuk rantai mengecil E₁ ⊃ E₂ ⊃ E₃ ⊃ …</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti dua arah: (⇒) Jika (xₙ) Cauchy, untuk ε lebih dari 0 pilih N sehingga d(xₙ, xₘ) kurang dari ε/2 bagi n, m ≥ N; maka diam(E_N) ≤ ε/2 kurang dari ε. (⇐) Jika diam(E_N) → 0, pilih N dengan diam(E_N) kurang dari ε; maka ∀n, m ≥ N berlaku d(xₙ, xₘ) ≤ diam(E_N) kurang dari ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk xₙ = (−1)ⁿ / n² di ℝ, elemen E_N seluruhnya terletak dalam [−1/N², 1/N²]. Maka diam(E_N) ≤ 2/N² → 0 (untuk N = 10, diam(E₁₀) ≤ 0,02). Jawaban: (xₙ) Cauchy karena diameter ekornya menuju 0. Latihan: Hitung nilai eksak diam(E_N) untuk barisan xₙ = 1/n di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat penutupan cl(E_N) dan kesamaan diam(cl(E_N)) = diam(E_N) disiapkan untuk Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani definisi titik Subbab A ke teori himpunan Cantor pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan diam(A) kurang dari ε menyiratkan seluruh elemen memiliki jarak lebih ketat tanpa memperhatikan supremum (batas ≤ ε, bukan selalu kurang dari ε).</p>
  </details>

  <details>
  <summary><h3>C. Keterbatasan setiap barisan Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap barisan Cauchy di sembarang ruang metrik pasti terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan jari-jari bola yang memuat seluruh suku barisan Cauchy dengan konstruksi eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan terbatas pada ruang metrik (Sutherland, 2009)</li>
    <li>Bukti pemilihan ε = 1 dan penjumlahan maksimum jarak hingga</li>
    <li>Catatan bahwa kebalikannya gagal di ℝ maupun ruang metrik diskrit/tak terbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (xₙ) disebut terbatas apabila ∃x₀ ∈ X dan ∃R lebih dari 0 sehingga xₙ ∈ B(x₀, R) untuk semua n ∈ ℕ (setara dengan diam({xₙ : n ∈ ℕ}) kurang dari ∞).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Ambil ε = 1 dalam definisi Cauchy untuk memperoleh N ∈ ℕ; (2) Untuk semua n ≥ N, berlaku d(xₙ, x_N) kurang dari 1; (3) Tetapkan R = 1 + max{d(x₁, x_N), d(x₂, x_N), …, d(x_{N−1}, x_N)}; (4) Maka d(xₙ, x_N) kurang dari R untuk seluruh n ∈ ℕ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ dengan xₙ = 3 + 1/n, pilih ε = 1 sehingga N = 2 memberi |xₙ − x₂| = |1/n − 1/2| kurang dari 1 untuk semua n ≥ 2. Jarak suku awal |x₁ − x₂| = |4 − 3,5| = 0,5. Jadi R = 1 + 0,5 = 1,5 menjamin seluruh suku termuat di B(3,5; 1,5). Jawaban: barisan terbatas dalam (2; 5). Latihan: Tunjukkan bahwa barisan terbatas yₙ = (−1)ⁿ di ℝ tidak bersifat Cauchy.</p>
  <h4>Batas Cakupan</h4>
  <p>Keterbatasan total (totally bounded) dipisahkan untuk materi kekompakan di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Sifat dasar yang langsung dipakai saat membuktikan ketak-kosongan limit subbarisan dan ketiadaan lari ke tak hingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ε = 1 tetapi lupa memperhitungkan suku awal x₁, …, x_{N−1} saat menentukan jari-jari R.</p>
  </details>

  <details>
  <summary><h3>D. Ketunggalan kondisi Cauchy terhadap perubahan hingga suku</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa sifat Cauchy hanya bergantung pada ekor barisan, tidak pada sejumlah berhingga suku pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis invariansi Cauchy di bawah pergeseran indeks dan modifikasi berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Modifikasi pada himpunan indeks berhingga tidak mengubah status Cauchy</li>
    <li>Pergeseran indeks (x_{n+k}) Cauchy ⇔ (xₙ) Cauchy</li>
    <li>Penyatuan dua barisan Cauchy berselang-seling: syarat perlu dan cukup d(xₙ, yₙ) → 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (yₙ) disebut ekor-identik dengan (xₙ) bila ∃K ∈ ℕ sehingga yₙ = xₙ untuk semua n ≥ K. Barisan selang-seling (zₙ) didefinisikan oleh z_{2k−1} = x_k dan z_{2k} = y_k (Carothers, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti: jika yₙ = xₙ untuk n ≥ K dan (xₙ) Cauchy dengan ambang N₁(ε), maka ambil N = max(K, N₁(ε)) sehingga untuk m, n ≥ N berlaku d(yₙ, yₘ) = d(xₙ, xₘ) kurang dari ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan xₙ = 1/n dan yₙ = 1000 untuk n ≤ 50 lalu yₙ = 1/n untuk n lebih dari 50. Untuk ε = 0,01, ambil N = max(51, 101) = 101; maka untuk m, n ≥ 101, |yₙ − yₘ| = |1/n − 1/m| kurang dari 1/101 kurang dari 0,01. Jawaban: (yₙ) Cauchy meski memiliki 50 suku awal besar. Latihan: Jika xₙ = 1/n dan yₙ = 1 + 1/n, buktikan bahwa barisan selang-seling (zₙ) bukan Cauchy.</p>
  <h4>Batas Cakupan</h4>
  <p>Relasi ekuivalensi d(xₙ, yₙ) → 0 untuk konstruksi ruang penyempurnaan dibahas penuh pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi relasi ekuivalensi barisan Cauchy pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa jika (xₙ) dan (yₙ) masing-masing Cauchy, maka barisan selang-seling (x₁, y₁, x₂, y₂, …) otomatis Cauchy.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria deret jarak yang konvergen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika ∑_{n=1}^∞ d(xₙ, xₙ₊₁) konvergen, maka (xₙ) pasti merupakan barisan Cauchy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai ketaksamaan segitiga berulang untuk membatasi d(xₙ, xₘ) oleh ekor deret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan ketaksamaan segitiga teleskopik</li>
    <li>Kondisi cukup praktis: rasio geometris d(xₙ₊₁, xₙ₊₂) ≤ r · d(xₙ, xₙ₊₁) dengan 0 ≤ r kurang dari 1</li>
    <li>Peringatan bahwa kondisi ini cukup, bukan perlu (Kreyszig, 1978)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan m lebih dari n ≥ 1, ketaksamaan segitiga memberi d(xₙ, xₘ) ≤ ∑_{k=n}^{m−1} d(x_k, x_{k+1}). Bila deret S = ∑_{k=1}^∞ d(x_k, x_{k+1}) konvergen, maka ekor deret ∑_{k=n}^∞ d(x_k, x_{k+1}) → 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aplikasi: (1) Hitung batas atas d(x_k, x_{k+1}) ≤ a_k; (2) Buktikan ∑ a_k konvergen (misalnya uji rasio atau deret geometri); (3) Pilih N sehingga ∑_{k=N}^∞ a_k kurang dari ε; (4) Simpulkan d(xₙ, xₘ) kurang dari ε bagi m, n ≥ N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suatu ruang metrik, misalkan d(xₙ, xₙ₊₁) ≤ (1/3)ⁿ. Untuk m lebih dari n ≥ N, berlaku d(xₙ, xₘ) ≤ ∑_{k=n}^{m−1} (1/3)ᵏ ≤ (1/3)ⁿ / (1 − 1/3) = (3/2)(1/3)ⁿ = 1/(2 · 3^{n−1}). Untuk ε = 0,01, cukup pilih N = 5 karena 1/(2 · 3⁴) = 1/162 ≈ 0,00617 kurang dari 0,01. Jawaban: (xₙ) pasti Cauchy. Latihan: Berikan contoh barisan Cauchy di ℝ sehingga ∑ |xₙ − xₙ₊₁| divergen (petunjuk: xₙ = (−1)ⁿ / n).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan sifat Cauchy dari deret jarak; aplikasi ke iterasi kontraktif Banach dibatasi ke Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada bukti kelengkapan ruang fungsi/norma (Bab 4) dan uji numerik (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua barisan Cauchy harus memiliki deret jarak ∑ d(xₙ, xₙ₊₁) yang konvergen.</p>
  </details>

  <details>
  <summary><h3>F. Citra barisan Cauchy di bawah pemetaan kontinu seragam</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa pemetaan kontinu seragam dan Lipschitz selalu memetakan barisan Cauchy ke barisan Cauchy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan perilaku pemetaan kontinu biasa versus kontinu seragam terhadap barisan Cauchy.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kontinu seragam (Munkres, 2000)</li>
    <li>Bukti singkat komposisi δ–ε dengan definisi Cauchy</li>
    <li>Contoh tandingan pemetaan kontinu f(x) = 1/x pada (0, 1) yang merusak sifat Cauchy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f: (X, d_X) → (Y, d_Y) disebut kontinu seragam jika ∀ε lebih dari 0, ∃δ lebih dari 0 sehingga ∀x, x′ ∈ X, d_X(x, x′) kurang dari δ ⇒ d_Y(f(x), f(x′)) kurang dari ε. Kasus khusus: pemetaan L-Lipschitz memenuhi d_Y(f(x), f(x′)) ≤ L · d_X(x, x′).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: Ambil ε lebih dari 0. Dari kekontinuan seragam f diperoleh δ lebih dari 0. Karena (xₙ) Cauchy di X, ada N sehingga d_X(xₙ, xₘ) kurang dari δ untuk m, n ≥ N. Maka d_Y(f(xₙ), f(xₘ)) kurang dari ε untuk m, n ≥ N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = (0, 1), fungsi f(x) = 1/x kontinu tetapi tidak kontinu seragam. Barisan xₙ = 1/n bersifat Cauchy di (0, 1), tetapi f(xₙ) = n tidak terbatas sehingga bukan Cauchy di ℝ. Sebaliknya, g(x) = 3x + 2 adalah 3-Lipschitz sehingga g(1/n) = 3/n + 2 tetap Cauchy. Jawaban: kekontinuan biasa gagal menjaga Cauchy. Latihan: Buktikan bahwa f(x) = x² pada [0, 5] adalah kontinu seragam (L = 10) sehingga menjaga semua barisan Cauchy di [0, 5].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema perluasan pemetaan kontinu seragam ke penyempurnaan X̂ ditunda hingga Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama pada Bab 9 (invariansi metrik) dan Bab 12 (perluasan ke penyempurnaan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi kontinu atau homeomorfisme pasti memetakan barisan Cauchy ke barisan Cauchy.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Perbedaan Konvergensi dan Sifat Cauchy serta Subbarisan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengklarifikasi asimetri logis antara 'konvergen' dan 'Cauchy', membuktikan lemma emas subbarisan konvergen, serta menunjukkan kondisi tambahan apa yang menjamin kebalikan implikasi.</p>

  <details>
  <summary><h3>A. Bukti setiap barisan konvergen adalah Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan arah mudah implikasi Konvergen ⇒ Cauchy menggunakan ketaksamaan segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan teknik pembagian ε/2 untuk membuktikan jarak antarsuku mengecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur bukti ε/2 melalui titik limit x</li>
    <li>Mengapa sifat ini berlaku di SEMUA ruang metrik tanpa syarat kelengkapan</li>
    <li>Interpretasi geometris bola B(x, ε/2) yang berdiameter paling besar ε</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika xₙ → x dalam (X, d), maka ∀ε lebih dari 0, ∃N ∈ ℕ sehingga ∀k ≥ N berlaku d(x_k, x) kurang dari ε/2. Dengan ketaksamaan segitiga: d(xₙ, xₘ) ≤ d(xₙ, x) + d(x, xₘ) kurang dari ε/2 + ε/2 = ε (Rudin, 1976).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi numerik: (1) Hitung batas d(xₙ, x) ≤ ψ(n); (2) Selesaikan ψ(N) kurang dari ε/2; (3) Pastikan untuk m, n ≥ N berlaku d(xₙ, xₘ) ≤ 2ψ(N) kurang dari ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ, barisan xₙ = (2n+1)/n = 2 + 1/n konvergen ke x = 2. Untuk ε = 0,04, kita perlukan |x_k − 2| = 1/k kurang dari ε/2 = 0,02, sehingga pilih N = 51. Maka untuk m, n ≥ 51 berlaku |xₙ − xₘ| ≤ 1/51 + 1/51 = 2/51 ≈ 0,0392 kurang dari 0,04. Jawaban: N = 51 menjamin syarat Cauchy dengan ε = 0,04. Latihan: Tentukan N yang memenuhi d(xₙ, xₘ) kurang dari 0,01 untuk xₙ = 1/(n² + 1) di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan keunikan limit ulang (sudah dibahas pada Buku 01–02), cukup memakainya langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi definisi Bab 2 dengan relasi satu arah terhadap konvergensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih batas ε alih-alih ε/2 sehingga ketaksamaan akhir menghasilkan 2ε.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa arah sebaliknya gagal pada ruang tak lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membedah kontras logis antara syarat 'konvergen' (membutuhkan x ∈ X) dan 'Cauchy' (hanya membandingkan sesama suku).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun argumen contoh tandingan yang rapi untuk menggugurkan implikasi Cauchy ⇒ Konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan keberadaan eksternal (titik limit x) vs kondisi internal (jarak d(xₙ, xₘ))</li>
    <li>Tiga mekanisme kegagalan: batas terbuka hilang, lubang titik tunggal terbuang, bilangan irasional hilang</li>
    <li>Pengujian melalui pembenaman ke ruang yang lebih besar (Rudin, 1976)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang X tak lengkap bila ∃(xₙ) Cauchy di X sedemikian sehingga ¬∃x ∈ X dengan xₙ → x. Apabila X ⊂ Y dan xₙ → y ∈ Y dengan y ∉ X, maka ketunggalan limit di Y memastikan (xₙ) tidak mungkin konvergen di X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti gagal konvergen: (1) Bangun (xₙ) di X; (2) Buktikan (xₙ) konvergen ke y di ruang induk Y (sehingga otomatis Cauchy di Y dan di X); (3) Buktikan y ∉ X; (4) Gunakan ketunggalan limit di Y untuk menyimpulkan (xₙ) tidak konvergen di X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = (1, 3] ⊂ ℝ, ambil xₙ = 1 + 1/n. Di ruang induk ℝ, xₙ → 1, sehingga (xₙ) Cauchy di ℝ dan juga Cauchy di X. Namun karena 1 ∉ (1, 3] dan limit di ℝ tunggal, tidak ada x ∈ (1, 3] dengan xₙ → x. Jawaban: (xₙ) Cauchy di (1, 3] namun divergen di (1, 3]. Latihan: Gunakan metode ruang induk Y = ℝ untuk membuktikan bahwa X = ℝ \ {5} memuat barisan Cauchy yang tidak konvergen di X.</p>
  <h4>Batas Cakupan</h4>
  <p>Katalog lengkap ruang tak lengkap termasuk ruang fungsi dibahas terpisah pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas motivasi mengapa definisi kelengkapan di Bab 1 tidak redundan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatakan 'xₙ = 1 + 1/n tidak konvergen' tanpa menyebut ruang asalnya (1, 3].</p>
  </details>

  <details>
  <summary><h3>C. Lemma emas: barisan Cauchy dengan subbarisan konvergen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika satu saja subbarisan dari barisan Cauchy konvergen ke x ∈ X, maka seluruh barisan ikut konvergen ke x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai teknik penting yang menjadi tulang punggung pembuktian kelengkapan di hampir semua ruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi subbarisan (x_{n_k}) dengan n₁ kurang dari n₂ kurang dari … (sehingga n_k ≥ k)</li>
    <li>Bukti ε/2 dengan memadukan indeks Cauchy N₁ dan indeks subbarisan K</li>
    <li>Implikasi langsung pada ruang kompak sekuensial (Sutherland, 2009)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema: Misalkan (xₙ) adalah barisan Cauchy di (X, d). Jika terdapat subbarisan (x_{n_k}) dan titik x ∈ X sehingga lim_{k→∞} x_{n_k} = x, maka lim_{n→∞} xₙ = x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Ambil ε lebih dari 0; (2) Pilih N₁ dari sifat Cauchy agar d(xₙ, xₘ) kurang dari ε/2 untuk m, n ≥ N₁; (3) Pilih K sehingga d(x_{n_k}, x) kurang dari ε/2 untuk k ≥ K; (4) Tetapkan satu k₀ ≥ max(K, N₁), maka n_{k₀} ≥ k₀ ≥ N₁; (5) Untuk semua n ≥ N₁, d(xₙ, x) ≤ d(xₙ, x_{n_{k₀}}) + d(x_{n_{k₀}}, x) kurang dari ε/2 + ε/2 = ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui suatu barisan Cauchy (xₙ) di ℝ memenuhi x_{2k} = 4 − 1/k. Subbarisan genap konvergen ke x = 4. Untuk ε = 0,1, pilih k₀ sehingga 1/k₀ kurang dari 0,05 (yakni k₀ = 21, sehingga n_{21} = 42). Jika N₁ adalah ambang Cauchy untuk ε/2 = 0,05, maka untuk semua n ≥ max(N₁, 42) berlaku |xₙ − 4| kurang dari 0,1. Jawaban: seluruh barisan (xₙ) pasti konvergen ke 4. Latihan: Tunjukkan mengapa asumsi '(xₙ) Cauchy' tidak dapat dihapus dengan memberi contoh barisan (xₙ) yang memiliki subbarisan konvergen ke 0 tetapi gagal konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema kekompakan Bolzano–Weierstrass diasumsikan sudah dikenal dari Buku 03; di sini hanya fokus pada lemma subbarisan.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam bukti kelengkapan ℝⁿ (Bab 4), ruang kompak (Bab 4), dan teorema Cantor (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan bahwa indeks n_{k₀} cukup besar (n_{k₀} ≥ N₁) sebelum menerapkan ketaksamaan Cauchy.</p>
  </details>

  <details>
  <summary><h3>D. Subbarisan dari barisan Cauchy dan ketunggalan titik klaster</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap subbarisan dari barisan Cauchy tetap Cauchy dan sebuah barisan Cauchy memiliki paling banyak satu titik limit (klaster).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis himpunan titik klaster barisan Cauchy dalam konteks kelengkapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti setiap subbarisan dari barisan Cauchy tetap Cauchy</li>
    <li>Titik klaster z: setiap bola B(z, ε) memuat suku xₙ untuk tak hingga banyak n</li>
    <li>Ketunggalan: jika z₁ dan z₂ titik klaster barisan Cauchy, maka d(z₁, z₂) = 0 sehingga z₁ = z₂</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan titik klaster suatu barisan (xₙ) didefinisikan sebagai {z ∈ X : ∀ε lebih dari 0, ∀N ∈ ℕ, ∃n ≥ N dengan d(xₙ, z) kurang dari ε} (Rudin, 1976).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti ketunggalan: Andaikan z₁, z₂ keduanya titik klaster barisan Cauchy (xₙ). Untuk ε lebih dari 0, pilih N sehingga d(xₙ, xₘ) kurang dari ε/3 untuk m, n ≥ N. Pilih n ≥ N dengan d(xₙ, z₁) kurang dari ε/3 dan m ≥ N dengan d(xₘ, z₂) kurang dari ε/3. Maka d(z₁, z₂) ≤ ε/3 + ε/3 + ε/3 = ε. Karena ε sembarang, z₁ = z₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ, barisan xₙ = (−1)ⁿ memiliki dua titik klaster {−1, 1} dengan jarak d(−1, 1) = 2 lebih dari 0. Jawaban: karena memiliki lebih dari satu titik klaster, (xₙ) mustahil bersifat Cauchy. Latihan: Jika suatu barisan (xₙ) di ruang metrik diskrit memiliki titik klaster z, buktikan bahwa xₙ konstan sama dengan z untuk n cukup besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas limit atas/bawah lim sup dan lim inf yang hanya berlaku pada ruang terurut ℝ.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab C dengan perspektif titik klaster; berguna pada Bab 6 (titik limit barisan wakil).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap memiliki tepat satu titik klaster otomatis membuat suatu barisan konvergen di ruang tak kompak (contoh tandingan di ℝ: xₙ = 0 untuk n genap dan xₙ = n untuk n ganjil).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan kriteria setara konvergensi di ruang lengkap</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kondisi operasional kapan seorang matematikawan dapat menyimpulkan suatu barisan konvergen di ruang lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel alur keputusan antara uji definisi, uji Cauchy, uji deret jarak, dan uji subbarisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan: pada ruang lengkap, Konvergen ⇔ Cauchy</li>
    <li>Peta tiga jalan pembuktian konvergensi tanpa mengetahui kandidat limit</li>
    <li>Perbandingan beban komputasi dan bukti pada tiap kriteria</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang metrik lengkap (X, d), pernyataan berikut setara bagi barisan (xₙ): (i) (xₙ) konvergen di X; (ii) (xₙ) Cauchy; (iii) lim_{n→∞} diam(Eₙ) = 0; (iv) terdapat subbarisan (x_{n_k}) yang konvergen dan (xₙ) Cauchy (Rudin, 1976).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pilih uji: gunakan (ii) bila rumus jarak |xₙ − xₘ| mudah difaktorkan; gunakan (iii) pada masalah geometri/himpunan; gunakan kriteria deret ∑ d(xₙ, xₙ₊₁) kurang dari ∞ bila jarak antarsuku berurutan meluruh cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan apakah xₙ = ∑_{k=1}ⁿ (−1)ᵏ / k! konvergen di ℝ tanpa menghitung nilainya (e⁻¹). Kita punya d(xₙ, xₙ₊₁) = 1/(n+1)!, dan ∑ 1/(n+1)! ≤ ∑ (1/2)ⁿ⁻¹ = 2 kurang dari ∞. Jawaban: karena ℝ lengkap dan deret jarak konvergen, (xₙ) Cauchy sehingga pasti konvergen di ℝ. Latihan: Pilih kriteria terbaik untuk membuktikan konvergensi yₙ = ∑_{k=1}ⁿ sin(k)/k² di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh lanjutan dengan tingkat kesulitan tinggi ditempatkan pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok teori dasar (Bab 1–3) sebelum masuk ke katalog ruang pada Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kriteria Cauchy untuk membuktikan konvergensi di ruang yang belum terbukti lengkap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Katalog Ruang Metrik Lengkap Klasik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun repertoar ruang metrik lengkap utama yang wajib dikuasai: ruang Euclidean ℝⁿ, ruang diskrit, ruang barisan terbatas ℓ^∞, ruang barisan ℓ^p, ruang fungsi kontinu terbatas C_b(X), serta ruang kompak sekuensial.</p>

  <details>
  <summary><h3>A. Kelengkapan ruang Euclidean ℝⁿ dan ℂⁿ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kelengkapan ℝⁿ dan ℂⁿ dengan memanfaatkan sifat kelengkapan ℝ secara koordinat demi koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan sifat Cauchy vektor di ℝⁿ dengan sifat Cauchy setiap komponen realnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan |xₙ^(j) − xₘ^(j)| ≤ ‖xₙ − xₘ‖₂ ≤ √n · max_j |xₙ^(j) − xₘ^(j)|</li>
    <li>Penerapan sifat kelengkapan ℝ per koordinat (Rudin, 1976)</li>
    <li>Perluasan langsung ke ℂⁿ melalui bagian real dan imajiner</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x = (x^(1), …, x^(k)) ∈ ℝᵏ, metrik Euclidean adalah d₂(x, y) = √(∑_{j=1}ᵏ (x^(j) − y^(j))²). Karena setiap suku kuadrat tak negatif, berlaku |x^(j) − y^(j)| ≤ d₂(x, y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti kelengkapan: (1) Ambil (xₙ) Cauchy di ℝᵏ; (2) Untuk tiap j = 1, …, k, |xₙ^(j) − xₘ^(j)| ≤ d₂(xₙ, xₘ) menunjukkan (xₙ^(j)) Cauchy di ℝ; (3) Karena ℝ lengkap, ada y^(j) ∈ ℝ dengan xₙ^(j) → y^(j); (4) Tetapkan y = (y^(1), …, y^(k)) ∈ ℝᵏ dan buktikan d₂(xₙ, y) → 0 memakai batas √k · (ε/√k) = ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ², tinjau xₙ = (1 + 1/n, 3 − 2/n²). Koordinat 1 menuju 1 dan koordinat 2 menuju 3, maka kandidat y = (1, 3) ∈ ℝ². Jarak d₂(xₙ, y) = √(1/n² + 4/n⁴). Untuk n = 10, d₂(x₁₀, y) = √(0,01 + 0,0004) ≈ 0,102. Jawaban: ℝ² lengkap dan limitnya (1, 3). Latihan: Buktikan kelengkapan ℝᵏ terhadap metrik maksimum d∞(x, y) = max_j |x^(j) − y^(j)|.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat kelengkapan ℝ diterima sebagai prasyarat dari Calculus Buku 39 dan tidak dikonstruksi ulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi ruang hasil kali berhingga pada Bab 8 dan pembenaman ruang dimensi hingga.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan tiap koordinat konvergen tetapi lupa menunjukkan bahwa vektor limit konvergen dalam metrik d₂.</p>
  </details>

  <details>
  <summary><h3>B. Kelengkapan ruang metrik diskrit</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap himpunan tak kosong X dengan metrik diskrit bersifat lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis karakter barisan Cauchy pada metrik bernilai biner {0, 1}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan Cauchy di ruang diskrit wajib akhirnya konstan (eventually constant)</li>
    <li>Tidak bergantung pada kardinalitas X (berhingga, terhitung, maupun tak terhitung)</li>
    <li>Bukti hanya membutuhkan pemilihan ε = 1/2 (Munkres, 2000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik diskrit pada himpunan X didefinisikan oleh d(x, y) = 0 jika x = y, dan d(x, y) = 1 jika x ≠ y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Ambil sembarang barisan Cauchy (xₙ) di (X, d); (2) Pilih ε = 1/2 untuk mendapatkan N ∈ ℕ; (3) Untuk semua m, n ≥ N, d(xₙ, xₘ) kurang dari 1/2 memaksa d(xₙ, xₘ) = 0, artinya xₙ = x_N; (4) Dengan demikian d(xₙ, x_N) = 0 kurang dari ε untuk seluruh ε lebih dari 0 dan n ≥ N, sehingga xₙ → x_N ∈ X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℚ dengan metrik diskrit d_disc, barisan xₙ = 1 + 1/n TIDAK Cauchy karena untuk m ≠ n, d_disc(xₙ, xₘ) = 1. Hanya barisan seperti yₙ = 1/n (n ≤ 5) dan yₙ = 3/7 (n lebih dari 5) yang Cauchy, dan ia langsung konvergen ke 3/7 ∈ ℚ. Jawaban: (ℚ, d_disc) lengkap meskipun (ℚ, |·|) tak lengkap. Latihan: Apakah ruang diskrit tak terhitung (ℝ, d_disc) lengkap? Beri bukti singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat tidak terpisahkan (non-separable) ruang diskrit tak terhitung tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh ekstrem yang menegaskan Subbab 1.C bahwa kelengkapan bergantung pada metrik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan ruang diskrit lengkap hanya jika himpunan X berhingga.</p>
  </details>

  <details>
  <summary><h3>C. Kelengkapan ruang barisan terbatas ℓ^∞ dan B(A)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kelengkapan ruang fungsi terbatas B(A) dan kasus khususnya ℓ^∞ = B(ℕ) dengan metrik supremum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai pola baku bukti kelengkapan tiga tahap: titik-demi-titik, keterbatasan limit, dan konvergensi seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola tiga tahap (pointwise limit → boundedness → uniform convergence)</li>
    <li>Pembuktian untuk B(A) sekaligus menurunkan kelengkapan ℓ^∞ (Kreyszig, 1978)</li>
    <li>Keunggulan metrik supremum dalam menahan celah limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>B(A) adalah himpunan semua fungsi terbatas f: A → ℝ dengan metrik d∞(f, g) = sup_{t∈A} |f(t) − g(t)|. Ruang ℓ^∞ adalah himpunan barisan real terbatas x = (ξ_j) dengan d∞(x, y) = sup_{j∈ℕ} |ξ_j − η_j|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola 3 tahap: (1) Untuk tiap t ∈ A, |fₙ(t) − fₘ(t)| ≤ d∞(fₙ, fₘ) menunjukkan (fₙ(t)) Cauchy di ℝ, sehingga f(t) = lim_{n→∞} fₙ(t) ada; (2) Ambil m → ∞ dalam |fₙ(t) − fₘ(t)| kurang dari ε untuk mendapat |fₙ(t) − f(t)| ≤ ε bagi semua t ∈ A (n ≥ N); (3) Gunakan |f(t)| ≤ |f(t) − f_N(t)| + |f_N(t)| ≤ ε + sup|f_N| untuk memastikan f ∈ B(A), dan d∞(fₙ, f) ≤ ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℓ^∞, tinjau barisan vektor x⁽ⁿ⁾ = (1, 1/2, …, 1/n, 0, 0, …). Untuk m lebih dari n, d∞(x⁽ⁿ⁾, x⁽ᵐ⁾) = max_{n+1≤j≤m} 1/j = 1/(n+1) → 0, sehingga (x⁽ⁿ⁾) Cauchy. Limit titik-demi-titiknya adalah x = (1, 1/2, 1/3, …) yang terbatas (‖x‖∞ = 1), dan d∞(x⁽ⁿ⁾, x) = 1/(n+1) → 0. Jawaban: x ∈ ℓ^∞ dan x⁽ⁿ⁾ → x dalam ℓ^∞. Latihan: Tunjukkan bahwa c₀ (barisan yang menuju 0) juga merupakan subruang lengkap dari ℓ^∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan antara ℓ^∞ dan subruang c₀ hanya dicontohkan ringkas; struktur subruang tertutup umum dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi utama bukti kelengkapan C([a, b]) pada Bab 4.D dan C_b(X) pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tahap (2) untuk membuktikan bahwa fungsi limit f tetap terbatas sehingga benar-benar berada di B(A).</p>
  </details>

  <details>
  <summary><h3>D. Kelengkapan ruang fungsi kontinu C([a, b]) dengan metrik sup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa batas seragam dari barisan fungsi kontinu pada interval kompak [a, b] tetap kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan trik ε/3 untuk menjamin kekontinuan fungsi limit f.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan d∞ pada C([a, b]) dengan max_{t∈[a,b]} |f(t) − g(t)|</li>
    <li>Pengurutan logika: eksistensi limit seragam → kekontinuan limit (Rudin, 1976)</li>
    <li>Penjelasan mengapa kelengkapan gagal jika metrik diganti dengan L¹ (dibahas di Bab 5)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C([a, b]) adalah ruang semua fungsi kontinu f: [a, b] → ℝ dengan metrik supremum d∞(f, g) = sup_{t∈[a,b]} |f(t) − g(t)| = max_{t∈[a,b]} |f(t) − g(t)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Trik ε/3 membuktikan kekontinuan f di t₀ ∈ [a, b]: (1) Pilih N sehingga d∞(f_N, f) kurang dari ε/3; (2) Karena f_N kontinu di t₀, pilih δ lebih dari 0 sehingga |t − t₀| kurang dari δ ⇒ |f_N(t) − f_N(t₀)| kurang dari ε/3; (3) Maka |f(t) − f(t₀)| ≤ |f(t) − f_N(t)| + |f_N(t) − f_N(t₀)| + |f_N(t₀) − f(t₀)| kurang dari ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C([0, 1]), ambil fₙ(t) = t + (1/n)sin(nt). Untuk m, n lebih dari 0, d∞(fₙ, fₘ) ≤ 1/n + 1/m → 0. Limit seragamnya f(t) = t tetap kontinu pada [0, 1], dengan d∞(fₙ, f) = 1/n → 0. Untuk ε = 0,05, cukup n = 21. Jawaban: (C([0,1]), d∞) lengkap. Latihan: Tunjukkan apakah barisan gₙ(t) = √(t² + 1/n) Cauchy di C([−1, 1]) dan tentukan limit seragamnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus fungsi kontinu terbatas pada ruang tak kompak C_b(X) diperdalam di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kontras langsung terhadap C([a, b]) dengan metrik integral pada Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ketaksamaan ε/3 dengan nilai N yang bergantung pada t (membuatnya hanya titik-demi-titik, bukan seragam).</p>
  </details>

  <details>
  <summary><h3>E. Kelengkapan ruang barisan ℓ^p (1 ≤ p kurang dari ∞)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kelengkapan ruang barisan terjumlahkan p-kuadrat ℓ^p dengan pola batas ekor jumlah parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai ketaksamaan Minkowski dan pengambilan limit M → ∞ pada jumlah berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ruang ℓ^p dan norma ‖x‖_p = (∑_{j=1}^∞ |ξ_j|^p)^{1/p} (Kreyszig, 1978)</li>
    <li>Bukti ketertutupan limit x ∈ ℓ^p via jumlah parsial berhingga M</li>
    <li>Catatan kasus khusus ruang Hilbert ℓ² (p = 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ℓ^p adalah himpunan barisan real (ξ_j) dengan ∑_{j=1}^∞ |ξ_j|^p kurang dari ∞, diberi metrik d_p(x, y) = (∑_{j=1}^∞ |ξ_j − η_j|^p)^{1/p} untuk 1 ≤ p kurang dari ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Untuk tiap j, |ξ_j⁽ⁿ⁾ − ξ_j⁽ᵐ⁾| ≤ d_p(x⁽ⁿ⁾, x⁽ᵐ⁾) sehingga ξ_j⁽ⁿ⁾ → ξ_j di ℝ; (2) Untuk sembarang M ∈ ℕ dan m, n ≥ N, ∑_{j=1}^M |ξ_j⁽ⁿ⁾ − ξ_j⁽ᵐ⁾|^p kurang dari ε^p; (3) Ambil m → ∞ lalu M → ∞ untuk memperoleh d_p(x⁽ⁿ⁾, x) ≤ ε; (4) Dengan ketaksamaan Minkowski, x = (x − x⁽ᴺ⁾) + x⁽ᴺ⁾ ∈ ℓ^p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℓ², ambil x⁽ⁿ⁾ = (1, 1/2, …, 1/n, 0, …). Untuk m lebih dari n, d₂(x⁽ⁿ⁾, x⁽ᵐ⁾)² = ∑_{j=n+1}^m 1/j² ≤ ∑_{j=n+1}^∞ 1/(j(j−1)) = 1/n → 0. Limit koordinatnya x = (1, 1/2, 1/3, …) memenuhi ‖x‖₂² = π²/6 kurang dari ∞, jadi x ∈ ℓ² dan d₂(x⁽ⁿ⁾, x) ≤ 1/√n. Jawaban: (x⁽ⁿ⁾) konvergen ke x di ℓ². Latihan: Periksa apakah barisan yang sama (1, 1/2, …, 1/n, 0, …) merupakan barisan Cauchy di ℓ¹.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian ketaksamaan Hölder dan Minkowski diasumsikan sudah dikuasai pada Analisis; di sini hanya digunakan sebagai alat bukti kelengkapan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan varian kelengkapan berbeda dari ℓ^∞ (Subbab C) dan menyiapkan kajian ruang L¹ di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil limit m → ∞ di dalam deret tak hingga tanpa memotong menjadi jumlah berhingga M lebih dulu.</p>
  </details>

  <details>
  <summary><h3>F. Setiap ruang metrik kompak adalah lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa sifat kompak sekuensial otomatis mengimplikasikan kelengkapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan kekompakan dengan sifat Cauchy melalui lemma emas subbarisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai implikasi: Kompak ⇒ Kompak sekuensial ⇒ Lengkap (Munkres, 2000; Sutherland, 2009)</li>
    <li>Mengapa kebalikannya salah (contoh ℝ dan ruang diskrit tak terhingga)</li>
    <li>Keterkaitan dengan sifat terbatas total (sekilas sebagai jembatan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang metrik (X, d) kompak sekuensial bila setiap barisan di X memiliki subbarisan yang konvergen ke suatu titik di X. Pada ruang metrik, kompak ⇔ kompak sekuensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Ambil sembarang barisan Cauchy (xₙ) di ruang kompak (X, d); (2) Karena X kompak sekuensial, terdapat subbarisan (x_{n_k}) yang konvergen ke suatu x ∈ X; (3) Menurut Lemma Emas (Bab 3.C), seluruh barisan (xₙ) ikut konvergen ke x ∈ X; (4) Maka (X, d) lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Interval tertutup [−2, 5] ⊂ ℝ kompak (Heine–Borel) sehingga setiap barisan Cauchy di [−2, 5] pasti konvergen ke titik di [−2, 5]. Sebaliknya, ruang diskrit (ℕ, d_disc) lengkap tetapi tidak kompak karena barisan (1, 2, 3, …) tidak memiliki subbarisan konvergen. Jawaban: Kompak ⇒ Lengkap, tetapi Lengkap tidak mengimplikasikan Kompak. Latihan: Tunjukkan bahwa himpunan Cantor standar C ⊂ [0, 1] adalah ruang metrik lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Karakterisasi penuh 'Kompak ⇔ Lengkap dan Terbatas Total' masuk ke cabang Kekompakan Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi paling elegan dari Lemma Emas Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan ruang lengkap dan tertutup otomatis kompak (gagal di ℝ karena tidak terbatas, dan gagal di bola tertutup ℓ² karena tidak terbatas total).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Katalog Ruang Metrik Tak Lengkap dan Fenomena Celah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginventarisasi contoh-contoh ruang tak lengkap yang penting untuk menguji intuisi dan memotivasi konstruksi penyempurnaan. Setiap ruang disajikan bersama satu saksi barisan Cauchy yang gagal konvergen.</p>

  <details>
  <summary><h3>A. Ketak-lengkapan himpunan bilangan rasional ℚ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara langsung bahwa (ℚ, |·|) tidak lengkap dengan membangun barisan Cauchy rasional yang menuju bilangan irasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan konstruksi saksi barisan rasional tanpa bergantung pada sifat desimal informal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan Newton rasional untuk √2: q₁ = 1, q_{n+1} = (qₙ + 2/qₙ)/2</li>
    <li>Pemotongan desimal sebagai alternatif saksi (Rudin, 1976)</li>
    <li>Fakta bahwa ℚ tetap rapat di ℝ meski tak lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ℚ = {p/q : p ∈ ℤ, q ∈ ℕ} dengan metrik Euclidean d(r, s) = |r − s|. Barisan Newton: q₁ = 1, q_{n+1} = qₙ/2 + 1/qₙ ∈ ℚ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Induksi menunjukkan qₙ ∈ ℚ dan qₙ ≥ 1; (2) Hitung q_{n+1}² − 2 = (qₙ² − 2)²/(4qₙ²) ≥ 0 sehingga qₙ ≥ √2 untuk n ≥ 2; (3) Barisan turun dan terbatas di bawah oleh √2 sehingga konvergen di ℝ ke √2; (4) Karena √2 ∉ ℚ, (qₙ) Cauchy di ℚ namun gagal konvergen di ℚ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat suku pertama barisan Newton: q₁ = 1; q₂ = 3/2 = 1,5; q₃ = 17/12 ≈ 1,41667; q₄ = 577/408 ≈ 1,4142157 (galat terhadap √2 kurang dari 2,2 × 10⁻⁶). Jawaban: (qₙ) adalah barisan Cauchy di ℚ tanpa limit di ℚ. Latihan: Konstruksi barisan Cauchy rasional dengan metode Newton yang menuju √3 dan hitung suku q₃.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti irasionalitas √2 diasumsikan dasar aljabar; fokus pada status ketak-lengkapan ℚ sebagai ruang metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prototipe utama untuk penyempurnaan ℚ menjadi ℝ dan ℚ_p (Bab 14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap barisan pemotongan desimal qₙ bukan barisan Cauchy hanya karena nilainya terus bertambah.</p>
  </details>

  <details>
  <summary><h3>B. Ketak-lengkapan interval terbuka dan setengah terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pembuangan titik batas tunggal langsung merusak kelengkapan subruang ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun barisan saksi yang mendekati titik batas yang terbuang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interval (a, b), [a, b), (a, b], serta ℝ \ {c}</li>
    <li>Fakta bahwa secara topologis (0, 1) homeomorfik dengan ℝ tetapi berbeda status kelengkapan (Munkres, 2000)</li>
    <li>Implikasi terhadap sifat ketertutupan di ruang induk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval terbuka terbatas (a, b) = {x ∈ ℝ : a kurang dari x kurang dari b} dengan metrik d(x, y) = |x − y|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi saksi standar: untuk titik batas a yang tidak termuat di X, definisikan xₙ = a + (b − a)/(n + 1) ∈ (a, b). Karena xₙ → a di ℝ dan a ∉ (a, b), (xₙ) Cauchy di (a, b) tanpa limit di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = (2, 7], pilih titik batas hilang a = 2 dan barisan xₙ = 2 + 5/(n + 1). Maka x₁ = 4,5; x₂ ≈ 3,667; x₁₀ ≈ 2,455. Untuk m, n ≥ N, |xₙ − xₘ| ≤ 5/(N+1) → 0, tetapi limitnya 2 ∉ (2, 7]. Jawaban: (2, 7] tak lengkap. Latihan: Tunjukkan bahwa himpunan A = {1/n : n ∈ ℕ} dengan metrik biasa tak lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum pewarisan kelengkapan pada subruang tertutup disajikan di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Ilustrasi geometris paling langsung dari Subbab 1.C dan 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira interval setengah tak hingga (0, ∞) lengkap karena tak terbatas.</p>
  </details>

  <details>
  <summary><h3>C. Ketak-lengkapan C([a, b]) dengan metrik integral L¹</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa perubahan metrik dari supremum d∞ ke integral d₁ membuat C([a, b]) kehilangan kelengkapannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun barisan fungsi kontinu potongan-linear yang mendekati fungsi tangga tak kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi metrik integral d₁(f, g) = ∫_a^b |f(t) − g(t)| dt (Carothers, 2000; Kreyszig, 1978)</li>
    <li>Bukti barisan fungsi kontinu fₙ Cauchy di d₁</li>
    <li>Bukti tidak ada fungsi kontinu g ∈ C([a, b]) dengan d₁(fₙ, g) → 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada C([−1, 1]), metrik L¹ adalah d₁(f, g) = ∫_{−1}^{1} |f(t) − g(t)| dt. Definisikan fₙ(t) = 0 untuk t ≤ 0, fₙ(t) = nt untuk 0 kurang dari t kurang dari 1/n, dan fₙ(t) = 1 untuk t ≥ 1/n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Untuk m lebih dari n ≥ 1, |fₙ(t) − fₘ(t)| membentuk segitiga di [0, 1/n] dengan luas d₁(fₙ, fₘ) = (1/2)(1/n − 1/m) ≤ 1/(2n) → 0; (2) Andaikan ∃g ∈ C([−1,1]) dengan d₁(fₙ, g) → 0; (3) Maka ∫_{−1}^0 |g(t)| dt = 0 dan ∫_0^1 |g(t) − 1| dt = 0; (4) Karena g kontinu, g(t) = 0 untuk t ≤ 0 dan g(t) = 1 untuk t lebih dari 0, kontradiksi dengan kekontinuan g di t = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung tepat d₁(f₂, f₄) untuk barisan di atas: pada [0, 1/4], f₄(t) − f₂(t) = 2t (luas 1/16); pada [1/4, 1/2], 1 − 2t (luas 1/16); total d₁(f₂, f₄) = 1/8 = (1/2)(1/2 − 1/4). Jawaban: (fₙ) Cauchy di (C([−1, 1]), d₁) tanpa limit kontinu. Latihan: Modifikasi barisan fₙ untuk menunjukkan (C([0, 2]), d₁) tak lengkap dengan loncatan di t = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyempurnaan (C([a, b]), d₁) menjadi ruang L¹([a, b]) hanya diringkas sebagai ilustrasi di Bab 14 tanpa membangun teori integral Lebesgue penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan bahwa kelengkapan ruang fungsi sangat peka terhadap pilihan metrik; menjadi jembatan ke Bab 14 dan 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dari '∫_a^b |h(t)| dt = 0' bahwa h(t) = 0 untuk semua t tanpa memakai syarat kekontinuan h.</p>
  </details>

  <details>
  <summary><h3>D. Ketak-lengkapan ruang polinom P([0, 1]) dan barisan c₀₀</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ruang barisan berhingga nol c₀₀ dan ruang polinom P([0, 1]) tidak lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi batas dari jumlah parsial polinom dan vektor basis tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan c₀₀ (hanya berhingga banyak suku tak nol) sebagai subruang tak lengkap ℓ^p dan ℓ^∞</li>
    <li>Ruang polinom P([0, 1]) dengan metrik sup</li>
    <li>Mengapa sifat aljabar ruang vektor tak menjamin ketertutupan limit (Kreyszig, 1978)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>c₀₀ = {(ξ_j) : ∃K, ξ_j = 0 untuk semua j lebih dari K}. P([0, 1]) adalah himpunan semua polinom real pada [0, 1] dengan d∞(p, q) = max_{t∈[0,1]} |p(t) − q(t)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti untuk c₀₀ di norma d∞: ambil x⁽ⁿ⁾ = (1, 1/2, …, 1/n, 0, …) ∈ c₀₀. Limitnya di ℓ^∞ adalah x = (1, 1/2, 1/3, …) yang memiliki tak hingga banyak suku tak nol, sehingga x ∉ c₀₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada P([0, 1]), barisan pₙ(t) = ∑_{k=0}ⁿ tᵏ/k! Cauchy di d∞ karena d∞(pₙ, pₘ) ≤ ∑_{k=n+1}^m 1/k! → 0. Limitnya adalah eᵗ yang tidak berderajat hingga (turunan ke-k di 0 selalu 1 ≠ 0). Jawaban: P([0, 1]) tak lengkap. Latihan: Buktikan bahwa c₀₀ juga tidak lengkap terhadap metrik d₁(x, y) = ∑ |ξ_j − η_j| memakai x⁽ⁿ⁾ = (1, 1/2², …, 1/n², 0, …).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema aproksimasi Weierstrass (kerapatan P([0, 1]) dalam C([0, 1])) disebut sebagai fakta pendukung tanpa pembuktian panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan subruang rapat tak tertutup pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kombinasi linear berhingga dari elemen ruang lengkap otomatis membentuk subruang lengkap.</p>
  </details>

  <details>
  <summary><h3>E. Ketak-lengkapan ruang fungsi terdiferensialkan C¹([0, 1]) di d∞</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa norm/metrik supremum tidak cukup kuat untuk menjaga sifat keterdiferensialan di limit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun barisan fungsi mulus yang menghampiri fungsi bernilai mutlak yang berujung lancip.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan fₙ(t) = √((t − 1/2)² + 1/n²) ∈ C¹([0, 1])</li>
    <li>Estimasi seragam d∞(fₙ, |t − 1/2|) ≤ 1/n</li>
    <li>Mengapa C¹([0, 1]) menjadi lengkap jika metrik diganti dengan d_{C¹}(f, g) = d∞(f, g) + d∞(f′, g′)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>C¹([0, 1]) adalah ruang fungsi yang terdiferensialkan kontinu pada [0, 1]. Limit kandidat f(t) = |t − 1/2| gagal terdiferensialkan di t = 1/2 (Carothers, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Hitung selisih |fₙ(t) − |t − 1/2|| = (1/n²) / (√((t−1/2)² + 1/n²) + |t − 1/2|) ≤ 1/n; (2) Oleh ketaksamaan segitiga, d∞(fₙ, fₘ) ≤ 1/n + 1/m → 0; (3) Karena limit seragamnya |t − 1/2| ∉ C¹([0, 1]), ruang tak lengkap di bawah d∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 10, f₁₀(t) = √((t − 1/2)² + 0,01). Selisih maksimum terhadap |t − 1/2| terjadi di t = 1/2, bernilai 0,1 = 1/10. Jawaban: (C¹([0, 1]), d∞) tidak lengkap. Latihan: Verifikasi bahwa turunan fₙ′(t) = (t − 1/2)/√((t−1/2)² + 1/n²) tidak konvergen seragam di sekitar t = 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian penuh kelengkapan norma C¹ masuk kajian kasus Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh penting bahwa 'kehalusan' fungsi dapat hilang akibat pemilihan metrik yang terlalu lemah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap limit seragam dari barisan fungsi mulus selalu tetap mulus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Teorema Perpotongan Tertutup-Mengecil (Cantor)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas karakterisasi geometris paling terkenal bagi kelengkapan ruang metrik, yakni Teorema Perpotongan Cantor untuk barisan himpunan tertutup bersarang yang diameternya menuju nol, beserta tiga contoh tandingan bila salah satu hipotesis dicabut.</p>

  <details>
  <summary><h3>A. Pernyataan formal Teorema Perpotongan Cantor</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tiga syarat mutlak dalam Teorema Perpotongan Cantor beserta kesimpulan eksistensi dan ketunggalannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan sebuah barisan himpunan F₁ ⊃ F₂ ⊃ … terhadap hipotesis teorema.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat: tertutup, tak kosong dan bersarang (F_{n+1} ⊂ Fₙ), serta diam(Fₙ) → 0</li>
    <li>Kesimpulan: ⋂_{n=1}^∞ Fₙ memuat tepat satu titik {x*}</li>
    <li>Catatan bahwa syarat keterbatasan sudah terkandung dalam diam(Fₙ) → 0 (Kreyszig, 1978; Sutherland, 2009)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema (Cantor): Ruang metrik (X, d) lengkap jika dan hanya jika untuk setiap barisan bersarang F₁ ⊃ F₂ ⊃ F₃ ⊃ … dari himpunan tertutup tak kosong di X dengan lim_{n→∞} diam(Fₙ) = 0, perpotongan ⋂_{n=1}^∞ Fₙ berisi tepat satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa aplikasi: (1) Apakah X lengkap? (2) Apakah setiap Fₙ tertutup di X? (3) Apakah Fₙ ≠ ∅ dan F_{n+1} ⊂ Fₙ untuk semua n? (4) Apakah lim_{n→∞} diam(Fₙ) = 0?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ, tinjau Fₙ = [1 − 1/n, 1 + 1/n]. Setiap Fₙ tertutup tak kosong, F_{n+1} ⊂ Fₙ, dan diam(Fₙ) = 2/n → 0. Jawaban: ⋂_{n=1}^∞ Fₙ = {1} (tepat satu titik). Latihan: Periksa semua empat syarat teorema untuk Fₙ = [−1/n², 1/n²] di ℝ dan tentukan perpotongannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Arah 'jika' (pembuktian kelengkapan dari Cantor) dipisahkan khusus pada Subbab C agar bobot bukti seimbang.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun di atas konsep diameter ekor Bab 2.B; mengarah ke bukti dua arah di Subbab B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap teorema Cantor hanya berlaku untuk interval tertutup di ℝ dan bukan untuk ruang metrik umum.</p>
  </details>

  <details>
  <summary><h3>B. Bukti arah perlu: lengkap mengimplikasikan sifat Cantor</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara rinci eksistensi dan ketunggalan titik x* di perpotongan ⋂ Fₙ ketika ruang X lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi barisan Cauchy dari pemilihan satu titik per himpunan bersarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan xₙ ∈ Fₙ untuk setiap n ∈ ℕ</li>
    <li>Estimasi d(xₙ, xₘ) ≤ diam(F_N) untuk m, n ≥ N</li>
    <li>Penggunaan sifat tertutup F_k untuk memastikan limit x* ∈ F_k (Carothers, 2000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena Fₙ ≠ ∅, aksioma pemilihan terhitung memungkinkan pemilihan satu titik xₙ ∈ Fₙ. Sifat bersarang menjamin ∀n ≥ k, xₙ ∈ F_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Ambil ε lebih dari 0, pilih N dengan diam(F_N) kurang dari ε; (2) Bagi m, n ≥ N, keduanya di F_N sehingga d(xₙ, xₘ) ≤ diam(F_N) kurang dari ε ⇒ (xₙ) Cauchy; (3) Karena X lengkap, xₙ → x* ∈ X; (4) Untuk tiap k, ekor (xₙ)_{n≥k} berada di F_k yang tertutup sehingga x* ∈ F_k; (5) Ketunggalan: jika x*, y* ∈ ⋂ Fₙ, maka d(x*, y*) ≤ diam(Fₙ) → 0 ⇒ x* = y*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℓ^∞, misalkan Fₙ = {x ∈ ℓ^∞ : x₁ = 1, |x_j| ≤ 1/n untuk j ≥ 2}. Maka diam(Fₙ) = 2/n → 0. Pilih x⁽ⁿ⁾ = (1, 1/n, 0, …) ∈ Fₙ. Limitnya adalah x* = (1, 0, 0, …) yang berada di setiap F_k. Jawaban: ⋂ Fₙ = {(1, 0, 0, …)}. Latihan: Buktikan ketunggalan titik perpotongan tanpa menggunakan ketaksamaan d(x*, y*) ≤ diam(Fₙ) langsung (misal via kontradiksi ε = d(x*, y*)/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji versi himpunan kompak (Finite Intersection Property) karena diam → 0 tak diperlukan di versi kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Pembuktian langsung kelengkapan → Cantor; melengkapi arah sebaliknya pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan x* adalah limit barisan tetapi gagal memakai sifat tertutup F_k untuk menyimpulkan x* ∈ ⋂ Fₙ.</p>
  </details>

  <details>
  <summary><h3>C. Bukti arah cukup: sifat Cantor mengimplikasikan lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika setiap rantai tertutup-mengecil memiliki perpotongan tak kosong, maka ruang X wajib lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah sembarang barisan Cauchy menjadi rantai himpunan tertutup Fₙ = cl(Eₙ).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ekor Eₙ = {x_k : k ≥ n} dan penutupannya Fₙ = cl(Eₙ)</li>
    <li>Lemma penting: diam(cl(A)) = diam(A) di setiap ruang metrik</li>
    <li>Bukti x* ∈ ⋂ Fₙ menjadi limit barisan (xₙ)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan barisan Cauchy (xₙ), definisikan Eₙ = {x_k : k ≥ n} dan Fₙ = cl(Eₙ). Maka Fₙ tertutup, tak kosong (memuat xₙ), dan bersarang F_{n+1} ⊂ Fₙ (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Buktikan diam(cl(A)) = diam(A) memakai ketaksamaan segitiga dan titik aproksimasi dalam A; (2) Karena (xₙ) Cauchy, diam(Fₙ) = diam(Eₙ) → 0; (3) Berdasarkan hipotesis Cantor, ∃x* ∈ ⋂_{n=1}^∞ Fₙ; (4) Untuk semua n, baik xₙ maupun x* berada di Fₙ sehingga d(xₙ, x*) ≤ diam(Fₙ) → 0; (5) Jadi xₙ → x* ∈ X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang (ℝ, |·|), untuk barisan xₙ = (−1)ⁿ/n, ekor Eₙ memiliki diameter diam(Eₙ) = 1/n + 1/(n+1) (untuk n ganjil). Penutupannya Fₙ = cl(Eₙ) = Eₙ ∪ {0} memiliki diameter yang persis sama. Jawaban: diam(cl(Eₙ)) = diam(Eₙ) → 0, dan ⋂ Fₙ = {0}. Latihan: Buktikan secara formal bahwa diam(cl(A)) ≤ diam(A) untuk sembarang himpunan tak kosong A ⊂ X.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas karakterisasi kelengkapan via sifat Baire pada bagian ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan kesetaraan penuh Teorema Perpotongan Cantor.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Eₙ sendiri sudah tertutup sehingga lupa mengambil closure Fₙ = cl(Eₙ).</p>
  </details>

  <details>
  <summary><h3>D. Contoh tandingan jika syarat 'diam(Fₙ) → 0' dicabut</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa tanpa penyusutan diameter menuju nol, perpotongan tertutup bersarang bisa kosong meskipun ruang lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun rantai himpunan tertutup tak terbatas yang melarikan diri ke tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai Fₙ = [n, ∞) di ruang lengkap ℝ</li>
    <li>Versi terbatas pada ruang berdimensi tak hingga (misal bola satuan tertutup di ℓ² atau c₀)</li>
    <li>Mengapa kekompakan mengeliminasi kebutuhan diam → 0 sedangkan kelengkapan tidak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang lengkap ℝ, definisikan Fₙ = [n, ∞) untuk n ∈ ℕ. Setiap Fₙ tertutup, tak kosong, dan F_{n+1} ⊂ Fₙ, namun diam(Fₙ) = ∞ (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi perpotongan kosong: Andaikan ∃x ∈ ⋂_{n=1}^∞ [n, ∞). Berdasarkan sifat Archimedean ℝ, ada N ∈ ℕ dengan N lebih dari x, sehingga x ∉ [N, ∞), kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ, Fₙ = [n, ∞) memiliki diam(Fₙ) = ∞ dan ⋂ Fₙ = ∅. Bahkan dengan diameter berhingga pun masih bisa gagal: di ℓ², ambil Fₙ = {e_k : k ≥ n} yang tertutup, tak kosong, bersarang, diam(Fₙ) = √2, namun ⋂ Fₙ = ∅. Jawaban: syarat diam(Fₙ) → 0 mutlak diperlukan. Latihan: Tunjukkan bahwa di ℓ^∞, Fₙ = {x : ‖x‖∞ = 1, x₁ = … = xₙ = 0} memiliki diameter 2 dan perpotongan kosong.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema perpotongan himpunan kompak berpusat di Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertajam batas keberlakuan Teorema Cantor terhadap asumsi diam(Fₙ) → 0.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'setiap Fₙ tertutup dan terbatas' saja sudah menjamin perpotongan tak kosong di semua ruang metrik lengkap.</p>
  </details>

  <details>
  <summary><h3>E. Contoh tandingan jika syarat 'tertutup' atau 'lengkap' dicabut</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan saksi kegagalan ketika himpunan Fₙ terbuka atau ruang induk X tidak lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan secara tegas peran sifat tertutup dan peran kelengkapan ruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saksi tanpa sifat tertutup: Fₙ = (0, 1/n) di ruang lengkap ℝ</li>
    <li>Saksi tanpa kelengkapan ruang: Fₙ = (√2 − 1/n, √2 + 1/n) ∩ ℚ di ℚ</li>
    <li>Saksi non-ketunggalan saat diam(Fₙ) → c lebih dari 0 (misal [−1 − 1/n, 1 + 1/n])</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada X = ℝ, Fₙ = (0, 1/n) tak kosong, bersarang, dan diam(Fₙ) = 1/n → 0, tetapi Fₙ tidak tertutup. Pada X = ℚ, Fₙ = {q ∈ ℚ : |q − √2| ≤ 1/n} tertutup di ℚ, tak kosong, bersarang, dan diam(Fₙ) ≤ 2/n → 0, tetapi ℚ tak lengkap (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kekosongan: Untuk Fₙ = (0, 1/n), setiap x lebih dari 0 melampaui 1/N untuk N lebih dari 1/x sehingga x ∉ F_N. Untuk Fₙ di ℚ, satu-satunya kandidat di ℝ adalah √2 yang tidak berada di ℚ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Fₙ = (0, 1/n), diam(F₁₀) = 0,1 tetapi ⋂ Fₙ = ∅. Sementara untuk Fₙ = [−1 − 1/n, 1 + 1/n] di ℝ, semua syarat terpenuhi kecuali diam(Fₙ) → 2 ≠ 0, menghasilkan ⋂ Fₙ = [−1, 1] (tidak tunggal). Jawaban: kehilangan satu syarat meruntuhkan eksistensi atau ketunggalan. Latihan: Beri satu contoh himpunan tertutup bersarang berdiameter menuju 0 di X = (0, 1) yang perpotongannya kosong.</p>
  <h4>Batas Cakupan</h4>
  <p>Kombinasi contoh tandingan lintas bab dirangkum lebih lanjut pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pemahaman logis setiap kata kunci pada pernyataan Subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa himpunan Fₙ = [a, b] ∩ ℚ dengan batas irasional justru tertutup sekaligus terbuka (clopen) di ℚ.</p>
  </details>

  <details>
  <summary><h3>F. Aplikasi singkat: Teorema Kategori Baire sebagai akibat Cantor</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan Teorema Kategori Baire secara ringkas sebagai konsekuensi langsung dari Teorema Perpotongan Cantor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat bagaimana rantai bola tertutup mengecil mengonstruksi titik yang menghindari koleksi rapat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan rapat (dense), tak pernah rapat (nowhere dense), dan kategori (Munkres, 2000)</li>
    <li>Bukti konstruktif irisan terhitung himpunan terbuka rapat tetap rapat</li>
    <li>Batas cakupan: aplikasi mendalam ke Analisis Fungsional (Uniform Boundedness) milik cabang lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang metrik lengkap (X, d) bersifat ruang Baire: jika {Uₙ}_{n=1}^∞ adalah koleksi terhitung himpunan terbuka rapat di X, maka ⋂_{n=1}^∞ Uₙ tetap rapat di X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Skema bukti: (1) Ambil bola terbuka tak kosong V₀ = B(x₀, r₀); (2) Karena U₁ terbuka rapat, U₁ ∩ V₀ ≠ ∅, pilih bola tertutup D₁ = D(x₁, r₁) ⊂ U₁ ∩ V₀ dengan r₁ kurang dari 1/2; (3) Induktif pilih Dₙ ⊂ Uₙ ∩ B(x_{n−1}, r_{n−1}) dengan rₙ kurang dari 1/n; (4) Cantor memberi x* ∈ ⋂ Dₙ ⊂ V₀ ∩ ⋂ Uₙ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ (lengkap), U_q = ℝ \ {q} untuk q ∈ ℚ adalah koleksi terhitung himpunan terbuka rapat. Menurut Teorema Baire, himpunan irasional ℝ \ ℚ = ⋂_{q∈ℚ} U_q rapat di ℝ dan tak mungkin ditulis sebagai gabungan terhitung himpunan tertutup berinterior kosong. Jawaban: ℝ tak terhitung sebagai akibat cepat Baire. Latihan: Gunakan Baire untuk membuktikan ℚ tidak dapat ditulis sebagai irisan terhitung himpunan terbuka di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema pemetaan terbuka, grafik tertutup, atau fungsi kontinu tak terdiferensialkan secara panjang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan memperlihatkan daya jangkau Teorema Cantor ke topologi kategori.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan terhitung himpunan tertutup berinterior kosong harus kosong, padahal contohnya adalah ℚ.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pewarisan Sifat Lengkap ke Subruang Tertutup dan Rapat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjawab pertanyaan struktural: kapan sebuah bagian (subruang) A dari ruang metrik X mewarisi kelengkapan? Jawabannya mengunci kesetaraan mutlak antara sifat tertutup di ruang lengkap dan kelengkapan subruang.</p>

  <details>
  <summary><h3>A. Subruang tertutup dari ruang lengkap adalah lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan arah pertama teorema pewarisan: tertutup dalam ruang lengkap menjamin kelengkapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai definisi penutupan sekuensial untuk menangkap limit barisan Cauchy di dalam subruang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan Cauchy di (A, d|_A) tetap Cauchy di (X, d)</li>
    <li>Sifat tertutup menjamin x = lim xₙ berada di A</li>
    <li>Contoh klasik bola tertutup, bidang hiper, dan c₀ ⊂ ℓ^∞ (Kreyszig, 1978)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan subruang (A, d_A) dengan d_A(x, y) = d(x, y) untuk x, y ∈ A. A tertutup di X berarti setiap barisan di A yang konvergen ke x ∈ X memenuhi x ∈ A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Ambil sembarang barisan Cauchy (xₙ) di A; (2) Karena d_A = d|_A, (xₙ) juga Cauchy di X; (3) Karena X lengkap, ada x ∈ X dengan xₙ → x; (4) Karena A tertutup di X, x ∈ A; (5) Maka xₙ → x di A, sehingga A lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan A = {(x, y) ∈ ℝ² : x² + y² ≤ 9} adalah bola tertutup di ruang lengkap ℝ². Karena fungsi g(x, y) = x² + y² kontinu, A = g⁻¹((−∞, 9]) tertutup, sehingga (A, d₂) otomatis lengkap. Jawaban: cakram tertutup berjari-jari 3 lengkap. Latihan: Buktikan bahwa himpunan C([0, 1]) merupakan subruang tertutup dari B([0, 1]) di bawah metrik supremum.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan sifat tertutup pra-peta fungsi kontinu hanya sebagai alat verifikasi cepat.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai konsep dasar Bab 4 dan menjadi separuh teorema karakterisasi utama Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap subruang terbuka di ruang lengkap juga bisa lengkap (gagal untuk (0, 1) di ℝ, namun hati-hati dengan himpunan clopen seperti ℝ di ℝ atau {0} di ruang diskrit).</p>
  </details>

  <details>
  <summary><h3>B. Subruang lengkap di sembarang ruang metrik adalah tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan arah kedua teorema pewarisan yang tidak memerlukan kelengkapan ruang induk X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai fakta bahwa setiap titik closure dapat dihampiri oleh barisan dari A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karakterisasi x ∈ cl(A) ⇔ ∃(xₙ) di A dengan xₙ → x</li>
    <li>Ketiadaan kebutuhan agar X sendiri lengkap (Munkres, 2000; Sutherland, 2009)</li>
    <li>Contoh: [0, 1] ∩ ℚ tak lengkap, sedangkan {1, 2, 3} lengkap sehingga tertutup di ℚ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan (A, d|_A) lengkap dan A ⊂ (X, d). Untuk setiap x ∈ cl(A), terdapat barisan (xₙ) di A sedemikian sehingga lim_{n→∞} d(xₙ, x) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Ambil sembarang x ∈ cl(A); (2) Bangun barisan (xₙ) ⊂ A dengan xₙ → x di X; (3) Karena konvergen di X, (xₙ) Cauchy di X dan oleh sebab itu Cauchy di A; (4) Karena A lengkap, ∃y ∈ A dengan xₙ → y; (5) Ketunggalan limit di X memberi x = y ∈ A, sehingga cl(A) = A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang tak lengkap X = ℚ dengan metrik biasa, himpunan berhingga A = {1/2, 3/4, 5/6} bersifat lengkap sehingga pasti tertutup di ℚ. Sebaliknya, B = (0, 1) ∩ ℚ tidak tertutup di ℚ sehingga langsung terdeteksi tak lengkap di ℚ. Jawaban: kelengkapan subruang memaksa ketertutupan di ruang induk mana pun. Latihan: Buktikan bahwa himpunan A = {0} ∪ {1/n : n ∈ ℕ} tertutup dan lengkap di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila A mewarisi metrik pembatasan d|_A dari X, bukan metrik lain yang tidak sebanding.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab A membentuk ekuivalensi 'dalam ruang lengkap X: A lengkap ⇔ A tertutup di X'.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukti arah ini masih memerlukan asumsi bahwa ruang induk X lengkap.</p>
  </details>

  <details>
  <summary><h3>C. Uji cepat kelengkapan melalui ketertutupan dan himpunan clopen</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan karakterisasi dua arah untuk menentukan kelengkapan subruang kompleks dengan ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari pembuktian Cauchy dari nol dengan memanfaatkan pra-peta kontinu atau gabungan/irisan tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Irisan sebarang koleksi subruang lengkap adalah lengkap</li>
    <li>Gabungan berhingga subruang lengkap adalah lengkap</li>
    <li>Pra-peta f⁻¹(F) untuk f kontinu dan F tertutup di ruang lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X lengkap dan {A_i}_{i∈I} adalah keluarga subruang lengkap dari X, maka ⋂_{i∈I} A_i tetap lengkap karena irisan sebarang himpunan tertutup adalah tertutup (Sutherland, 2009).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji cepat: (1) Tanamkan ruang A ke ruang induk lengkap yang dikenal (ℝⁿ, ℓ^p, ℓ^∞, C([a, b])); (2) Periksa apakah A dapat ditulis sebagai pra-peta himpunan tertutup oleh fungsi kontinu; (3) Jika ya, simpulkan A lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tinjau A = {f ∈ C([0, 1]) : ∫_0^1 f(t) dt = 5} dengan metrik d∞. Fungsional L(f) = ∫_0^1 f(t) dt kontinu pada (C([0,1]), d∞) karena |L(f) − L(g)| ≤ d∞(f, g). Maka A = L⁻¹({5}) tertutup di ruang lengkap C([0,1]). Jawaban: A lengkap. Latihan: Buktikan bahwa B = {f ∈ C([0, 1]) : f(0) = f(1) = 0} lengkap terhadap d∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Gabungan terhitung subruang lengkap belum tentu lengkap (misal ℚ = ⋃_{q∈ℚ} {q} di ℝ).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat praktis bagi Bab 15 (tabel klasifikasi) dan Bab 17 (latihan).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan tak hingga terhitung dari himpunan lengkap otomatis tetap lengkap.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria kelengkapan menggunakan subruang rapat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema kunci: ruang X lengkap jika setiap barisan Cauchy di subruang rapat D konvergen di X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai pendekatan diagonal/aproksimasi suku-demi-suku dari subruang rapat D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi subruang rapat D: cl(D) = X</li>
    <li>Bukti bahwa menguji konvergensi barisan Cauchy dari D di X sudah cukup untuk menjamin kelengkapan X (Carothers, 2000)</li>
    <li>Peran sentral teorema ini dalam verifikasi penyempurnaan (Bab 11)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan D ⊂ X disebut rapat di X jika ∀x ∈ X dan ∀ε lebih dari 0, ∃y ∈ D dengan d(x, y) kurang dari ε.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Ambil sembarang barisan Cauchy (xₙ) di X; (2) Untuk tiap n ∈ ℕ, pilih yₙ ∈ D dengan d(xₙ, yₙ) kurang dari 1/n; (3) Ketaksamaan segitiga memberi d(yₙ, yₘ) ≤ 1/n + d(xₙ, xₘ) + 1/m → 0 sehingga (yₙ) Cauchy di D; (4) Dengan hipotesis, yₙ → x ∈ X; (5) Maka d(xₙ, x) ≤ d(xₙ, yₙ) + d(yₙ, x) kurang dari 1/n + d(yₙ, x) → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: D = ℚ rapat di ℝ. Untuk menguji kelengkapan ℝ, cukup memastikan setiap barisan Cauchy rasional memiliki limit di ℝ; untuk barisan real sembarang xₙ = √2 + 1/n, cukup pilih yₙ ∈ ℚ dengan |xₙ − yₙ| kurang dari 1/n. Jawaban: (yₙ) tetap Cauchy di ℚ dan limitnya sama dengan limit (xₙ). Latihan: Terapkan teorema ini untuk membuktikan bahwa bila setiap barisan Cauchy di c₀₀ konvergen di ℓ², maka ℓ² lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mengenai kerapatan ruang bagian berhingga pada penyempurnaan diperluas pada Bab 10–12.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung bagi konstruksi penyempurnaan (Bab 11) dan ketunggalannya (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menunjukkan bahwa barisan aproksimasi (yₙ) yang dipilih dari D juga bersifat Cauchy.</p>
  </details>

  <details>
  <summary><h3>E. Penutupan subruang sebagai penyempurnaan praktis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jika ruang tak lengkap A sudah berada di dalam ruang lengkap X, maka cl_X(A) adalah penyempurnaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan teori subruang tertutup dan rapat menjadi model konkret penyempurnaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi Subbab A (cl(A) lengkap) dan sifat rapat A ⊂ cl(A)</li>
    <li>Contoh: cl_ℝ(ℚ) = ℝ, cl_ℝ((0,1)) = [0,1], cl_{C([0,1])}(P([0,1])) = C([0,1])</li>
    <li>Mengapa konstruksi abstrak Bab 11 tetap dibutuhkan saat X belum tersedia</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila (A, d|_A) adalah subruang dari ruang lengkap (X, d), maka penutupan cl_X(A) bersama pembatasan metrik d adalah ruang lengkap yang memuat A sebagai subruang rapat isometris (Sutherland, 2009).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi penyempurnaan konkret: (1) Cari ruang lengkap induk X yang memuat A secara isometris; (2) Hitung himpunan seluruh titik limit barisan dari A di X, yaitu cl_X(A); (3) Verifikasi tidak ada titik asing di luar limit barisan A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk A = c₀₀ ⊂ ℓ^∞, titik limit seluruh barisan dari c₀₀ di norma supremum tepat adalah ruang c₀ = {(ξ_j) : lim_{j→∞} ξ_j = 0}, bukan seluruh ℓ^∞. Jawaban: cl_{ℓ^∞}(c₀₀) = c₀. Latihan: Tentukan cl_{ℝ}({1/n : n ∈ ℕ}) dan cl_{ℓ²}(c₀₀).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema keunikan hingga isometri baru dibuktikan penuh pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan konseptual mulus dari Bab 7 ke Bab 10–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penyempurnaan c₀₀ di bawah norma sup adalah seluruh ℓ^∞ (faktanya c₀₀ tidak rapat di ℓ^∞).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Kelengkapan Ruang Hasil Kali Berhingga dan Terhitung</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji bagaimana sifat kelengkapan diturunkan ke hasil kali Kartesius berhingga X₁ × … × X_k dan hasil kali terhitung ∏_{n=1}^∞ Xₙ menggunakan metrik produk baku.</p>

  <details>
  <summary><h3>A. Pilihan metrik pada ruang hasil kali berhingga</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan tiga metrik produk standar (d₁, d₂, d∞) pada X₁ × … × X_k dan membuktikan ekuivalensi ketaksamaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan batas bawah dan atas antar-metrik produk berhingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus d₁, d₂, dan d∞ pada X₁ × … × X_k (Sutherland, 2009)</li>
    <li>Ketaksamaan rantai d∞ ≤ d₂ ≤ d₁ ≤ k · d∞</li>
    <li>Pembuktian sifat Cauchy berlaku serentak pada ketiga metrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x = (x₁, …, x_k) dan y = (y₁, …, y_k) di ∏_{j=1}^k X_j, definisikan d∞(x, y) = max_j d_j(x_j, y_j), d₁(x, y) = ∑_{j=1}^k d_j(x_j, y_j), dan d₂(x, y) = √(∑_{j=1}^k d_j(x_j, y_j)²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbandingan: (1) Untuk setiap indeks r, d_r(x_r, y_r) ≤ d₂(x, y) ≤ d₁(x, y); (2) Sebaliknya d₁(x, y) ≤ k · d∞(x, y); (3) Oleh sebab itu, barisan Cauchy pada salah satu metrik otomatis Cauchy pada keduanya yang lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ² dengan x = (0, 0) dan y = (3, 4), diperoleh d∞(x, y) = 4, d₂(x, y) = 5, dan d₁(x, y) = 7. Jelas 4 ≤ 5 ≤ 7 ≤ 2 · 4 = 8. Jawaban: ketaksamaan rantai terpenuhi tepat. Latihan: Tentukan nilai konstanta terbaik pada d₂(x, y) ≤ C · d∞(x, y) untuk hasil kali k ruang metrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ekuivalensi metrik umum dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan alat metrik untuk bukti kelengkapan produk berhingga di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketaksamaan d₁ ≤ k · d∞ tetap berlaku jika jumlah faktor k tak hingga.</p>
  </details>

  <details>
  <summary><h3>B. Teorema kelengkapan hasil kali berhingga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ∏_{j=1}^k X_j lengkap jika dan hanya jika setiap faktor X_j lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengerjakan kedua arah implikasi: dari faktor ke produk dan dari produk ke masing-masing faktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah (⇐): proyeksi π_j tidak memperbesar jarak sehingga menjaga sifat Cauchy</li>
    <li>Arah (⇒): penyematan tetap (a₁, …, x_j, …, a_k) mengisometrikan X_j ke dalam produk</li>
    <li>Syarat tak kosong agar arah (⇒) tidak gagal secara vakum (Munkres, 2000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema: Misalkan X₁, …, X_k adalah ruang metrik tak kosong. Hasil kali (∏_{j=1}^k X_j, d∞) lengkap ⇔ setiap (X_j, d_j) lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti (⇒): Fix satu titik tetap a_i ∈ X_i untuk i ≠ j. Diberikan (xₙ^(j)) Cauchy di X_j, bentuk barisan zₙ dengan koordinat ke-j adalah xₙ^(j) dan lainnya a_i. Jarak d∞(zₙ, zₘ) = d_j(xₙ^(j), xₘ^(j)) → 0. Karena produk lengkap, zₙ → z, dan koordinat ke-j memberi xₙ^(j) → z^(j) ∈ X_j.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tinjau hasil kali X = ℝ × [0, 1] × ℚ. Karena faktor ketiga ℚ tak lengkap, ambil barisan zₙ = (0, 0, qₙ) dengan qₙ adalah barisan Newton menuju √2. Barisan ini Cauchy di X tetapi tidak memiliki limit di X. Jawaban: ℝ × [0, 1] × ℚ tidak lengkap. Latihan: Buktikan bahwa silinder S¹ × ℝ dengan metrik produk d₂ lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Peringatan penting tentang faktor kosong: jika salah satu X_j = ∅, maka produknya ∅ yang lengkap secara vakum meskipun faktor lain tak lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kelengkapan ℝⁿ (Bab 4.A) ke hasil kali sembarang ruang metrik abstrak.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan syarat 'semua X_j tak kosong' ketika membuktikan arah sebaliknya (produk lengkap ⇒ tiap faktor lengkap).</p>
  </details>

  <details>
  <summary><h3>C. Konstruksi metrik baku pada hasil kali terhitung ∏_{n=1}^∞ Xₙ</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metrik berbobot yang menginduksi topologi produk pada hasil kali terhitung ruang metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa aksioma metrik dan pemotongan jarak d̄_n = min(d_n, 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus D(x, y) = ∑_{n=1}^∞ 2⁻ⁿ · min(dₙ(xₙ, yₙ), 1) (Munkres, 2000; Carothers, 2000)</li>
    <li>Bukti bahwa D menginduksi konvergensi koordinat-demi-koordinat</li>
    <li>Alternatif metrik sup berbobot D'(x, y) = sup_n min(dₙ(xₙ, yₙ), 1)/n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x = (xₙ), y = (yₙ) ∈ ∏_{n=1}^∞ Xₙ, metrik terhitung didefinisikan oleh D(x, y) = ∑_{n=1}^∞ 2⁻ⁿ d̄ₙ(xₙ, yₙ) dengan d̄ₙ(a, b) = min(dₙ(a, b), 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Relasi koordinat: (1) Untuk tiap k ∈ ℕ, d̄_k(x_k, y_k) ≤ 2^k · D(x, y); (2) Untuk ε lebih dari 0, pilih K sehingga ∑_{n=K+1}^∞ 2⁻ⁿ = 2⁻ᴷ kurang dari ε/2; (3) Maka cukup kontrol d̄_k(x_k, y_k) kurang dari ε/2 untuk k = 1, …, K agar D(x, y) kurang dari ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ∏_{n=1}^∞ ℝ, misalkan x = (0, 0, …) dan y = (1, 1, 1, …). Nilai D(x, y) = ∑_{n=1}^∞ 2⁻ⁿ · 1 = 1. Jika hanya koordinat ke-3 yang berbeda sebesar 5, d̄₃(0, 5) = 1 sehingga D(x, y) = 2⁻³ = 0,125. Jawaban: jarak selalu terletak di [0, 1]. Latihan: Hitung nilai batas atas D(x, y) jika x_k = y_k untuk seluruh k ≤ 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Hasil kali tak terhitung tidak dapat dimetrisasi secara umum sehingga berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi bukti kelengkapan ruang barisan ℝ^ℕ pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ∑ 2⁻ⁿ dₙ(xₙ, yₙ) tanpa memotong dₙ menjadi min(dₙ, 1), sehingga deret bisa divergen.</p>
  </details>

  <details>
  <summary><h3>D. Bukti kelengkapan hasil kali terhitung</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ruang produk terhitung (∏_{n=1}^∞ Xₙ, D) lengkap jika dan hanya jika setiap (Xₙ, dₙ) lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan teknik koordinat-demi-koordinat bersama pemotongan ekor deret geometris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian sifat Cauchy setiap koordinat memakai batas d̄_k ≤ 2^k D</li>
    <li>Pemilihan K sehingga ekor ∑_{n=K+1}^∞ 2⁻ⁿ kurang dari ε/2</li>
    <li>Aplikasi langsung pada ruang semua barisan real ℝ^ℕ (Fréchet)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema: Diberikan barisan ruang metrik tak kosong (Xₙ, dₙ). Ruang produk terhitung (∏_{n=1}^∞ Xₙ, D) lengkap ⇔ setiap (Xₙ, dₙ) lengkap (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti (⇐): (1) Ambil (x⁽ᵐ⁾) Cauchy di D; (2) Untuk tiap k, d̄_k(x_k⁽ᵐ⁾, x_k⁽ʳ⁾) ≤ 2^k D(x⁽ᵐ⁾, x⁽ʳ⁾) → 0, maka bagi ε lebih dari 0 kurang dari 1 diperoleh d_k(x_k⁽ᵐ⁾, x_k⁽ʳ⁾) = d̄_k → 0; (3) Karena X_k lengkap, ada y_k ∈ X_k dengan x_k⁽ᵐ⁾ → y_k; (4) Tetapkan y = (y_k) dan pilih K sehingga 2⁻ᴷ kurang dari ε/2; (5) Pilih M sehingga ∀k ≤ K, d̄_k(x_k⁽ᵐ⁾, y_k) kurang dari ε/2 bagi m ≥ M; (6) Maka D(x⁽ᵐ⁾, y) kurang dari (ε/2)∑_{k=1}^K 2⁻ᵏ + 2⁻ᴷ kurang dari ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ℝ^ℕ = ∏_{n=1}^∞ ℝ, tinjau x⁽ᵐ⁾ = (1, 2, …, m, 0, 0, …). Meski tidak terbatas dalam norma sup, untuk r lebih dari m, D(x⁽ᵐ⁾, x⁽ʳ⁾) ≤ ∑_{n=m+1}^∞ 2⁻ⁿ = 2⁻ᵐ → 0! Limitnya adalah y = (1, 2, 3, 4, …) ∈ ℝ^ℕ. Jawaban: (ℝ^ℕ, D) lengkap dan x⁽ᵐ⁾ → (1, 2, 3, …). Latihan: Buktikan bahwa ruang Cantor {0, 1}^ℕ dengan metrik D (memakai dₙ diskrit) lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur ruang Fréchet bervektor (seminorma terhitung) hanya disinggung sebagai motivasi lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan produk berhingga (Subbab B) ke ruang barisan umum tak terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pemotongan ε kurang dari 1 tidak diperlukan saat menyimpulkan d_k = min(d_k, 1).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan konvergensi di ℝ^ℕ versus ℓ^∞</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa barisan yang gagal Cauchy di ℓ^∞ dapat Cauchy dan konvergen di ℝ^ℕ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan topologi produk (koordinat-demi-koordinat) dengan topologi seragam (supremum).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fakta bahwa identitas id: (ℓ^∞, d∞) → (ℓ^∞, D) kontinu tetapi inversnya tidak</li>
    <li>Ilustrasi barisan vektor basis standar eₙ di kedua ruang</li>
    <li>Implikasi terhadap sifat kelengkapan subruang ℓ^∞ di dalam ℝ^ℕ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada barisan basis standar eₙ = (0, …, 0, 1, 0, …) (angka 1 di posisi ke-n): di ℓ^∞ berlaku d∞(eₙ, eₘ) = 1 untuk n ≠ m, sedangkan di (ℝ^ℕ, D) berlaku D(eₙ, 0) = 2⁻ⁿ → 0 (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis perbandingan: untuk mengevaluasi barisan dalam subruang X ⊂ ℝ^ℕ, periksa apakah bobot 2⁻ⁿ menyamarkan pertumbuhan koordinat jauh. Jika ya, sifat Cauchy di D tidak menjamin sifat Cauchy di d∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada eₙ di ℓ^∞, eₙ → 0 di (ℝ^ℕ, D), sehingga eₙ Cauchy di D namun tidak Cauchy di d∞. Selain itu, ℓ^∞ tidak tertutup di (ℝ^ℕ, D) karena (1, 2, …, n, 0, …) ∈ ℓ^∞ menuju (1, 2, 3, …) ∉ ℓ^∞. Jawaban: (ℓ^∞, D) tidak lengkap meski (ℓ^∞, d∞) lengkap. Latihan: Tunjukkan bahwa D(eₙ, eₘ) ≤ 2⁻ⁿ + 2⁻ᵐ dan tentukan nilai eksaknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan topologi kotak (box topology) berada di luar cakupan ruang metrik buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke analisis ekuivalensi metrik di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua ruang lengkap yang satu termuat dalam yang lain otomatis memiliki hubungan ketertutupan.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan sifat pewarisan kelengkapan pada konstruksi ruang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta lengkap operasi himpunan dan ruang yang menjaga atau merusak sifat kelengkapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan untuk subruang, irisan, gabungan, produk berhingga, dan produk terhitung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel ringkas ya/tidak untuk 6 operasi dasar ruang metrik</li>
    <li>Penegasan bahwa hasil kuosien (quotient) belum tentu lengkap tanpa syarat tambahan</li>
    <li>Rujukan silang ke konstruksi penyempurnaan di Bab 11</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar operasi: (1) Subruang tertutup: Ya; (2) Subruang terbuka: Tidak selalu; (3) Irisan sebarang: Ya; (4) Gabungan berhingga: Ya; (5) Produk berhingga & terhitung: Ya; (6) Citra kontinu: Tidak selalu (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit ruang gabungan: pecah ruang kompleks menjadi blok penyusun (misal produk/irisan/penutupan), verifikasi kelengkapan tiap blok, lalu terapkan teorema pewarisan yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ruang A = {(x, y, z) ∈ ℝ³ : x ≥ 0, y² + z² = 1} × ℚ^ℕ dapat dilihat sebagai produk subruang tertutup ℝ³ dengan ℚ^ℕ. Karena faktor ℚ tidak lengkap, produk terhitungnya tidak lengkap. Jawaban: A tak lengkap. Latihan: Beri contoh citra kontinu f(X) dari ruang lengkap X yang tidak lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang kuosien barisan Cauchy merupakan topik khusus Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok teori struktural (Bab 6–8) sebelum beralih ke isometri dan penyempurnaan (Bab 9–12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa semua citra fungsi kontinu dari ruang lengkap (misal ℝ) harus lengkap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Isometri, Ekuivalensi Metrik, dan Non-Topologisitas Kelengkapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan tiga tingkat kesamaan antar-ruang metrik: isometri, ekuivalensi Lipschitz (seragam), dan ekuivalensi topologis (homeomorfisme). Ditekankan mana yang melestarikan kelengkapan dan mana yang tidak.</p>

  <details>
  <summary><h3>A. Isometri dan pelestarian kelengkapan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan pemetaan isometri dan membuktikan bahwa isometri surjektif menjaga sifat lengkap secara penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi barisan Cauchy antar-ruang isometris tanpa kehilangan informasi jarak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi isometri f: (X, d_X) → (Y, d_Y) dengan d_Y(f(x), f(y)) = d_X(x, y)</li>
    <li>Setiap isometri otomatis injektif dan kontinu seragam</li>
    <li>Bukti X lengkap ⇔ f(X) lengkap (Kreyszig, 1978; Sutherland, 2009)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan f: (X, d_X) → (Y, d_Y) disebut isometri bila ∀x, y ∈ X berlaku d_Y(f(x), f(y)) = d_X(x, y). Bila f surjektif, X dan Y disebut isometris (ditulis X ≅ Y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: Jika X ≅ Y melalui isometri bijektif f, maka (xₙ) Cauchy di X ⇔ (f(xₙ)) Cauchy di Y, dan xₙ → x ⇔ f(xₙ) → f(x). Jadi X lengkap ⇔ Y lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemetaan f: ℝ → ℝ oleh f(x) = −x + 5 adalah isometri surjektif karena |f(x) − f(y)| = |y − x| = |x − y|. Sementara g: (0, ∞) → (1, ∞) oleh g(x) = x + 1 juga isometri surjektif antar-ruang tak lengkap. Jawaban: keduanya melestarikan status kelengkapan. Latihan: Tunjukkan bahwa pemetaan φ: ℂ → ℝ² dengan φ(a + bi) = (a, b) adalah isometri surjektif antara (ℂ, |·|) dan (ℝ², d₂).</p>
  <h4>Batas Cakupan</h4>
  <p>Isometri belum tentu linear pada ruang bernorma (pergeseran f(x) = x + c juga isometri); aspek linear tidak diperlukan di ruang metrik umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa utama untuk menyatakan ketunggalan penyempurnaan 'hingga isometri' pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pemetaan isometri yang tidak surjektif selalu memetakan X lengkap ke seluruh Y lengkap (faktanya f(X) tertutup dan lengkap di Y).</p>
  </details>

  <details>
  <summary><h3>B. Ekuivalensi metrik kuat (Lipschitz / bi-Lipschitz)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika dua metrik d₁ dan d₂ sebanding secara bi-Lipschitz, keduanya pasti memiliki status kelengkapan identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai ketaksamaan c·d₁ ≤ d₂ ≤ C·d₁ untuk memindahkan barisan Cauchy dan konvergensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi ekuivalensi bi-Lipschitz: ∃c, C lebih dari 0 sehingga c·d₁(x, y) ≤ d₂(x, y) ≤ C·d₁(x, y)</li>
    <li>Setiap norma pada ℝⁿ saling ekuivalen bi-Lipschitz</li>
    <li>Bukti kelengkapan invarian di bawah bi-Lipschitz (Carothers, 2000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua metrik d₁, d₂ pada X disebut ekuivalen kuat (bi-Lipschitz) bila terdapat konstanta 0 kurang dari c ≤ C kurang dari ∞ sehingga ∀x, y ∈ X, c · d₁(x, y) ≤ d₂(x, y) ≤ C · d₁(x, y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: (1) Jika (xₙ) Cauchy di d₂, maka d₁(xₙ, xₘ) ≤ (1/c) d₂(xₙ, xₘ) → 0 sehingga (xₙ) Cauchy di d₁; (2) Jika (X, d₁) lengkap, ada x ∈ X dengan d₁(xₙ, x) → 0; (3) Maka d₂(xₙ, x) ≤ C · d₁(xₙ, x) → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℝ², d∞ ≤ d₂ ≤ √2 · d∞. Ambil c = 1, C = √2. Karena (ℝ², d∞) lengkap, (ℝ², d₂) otomatis lengkap. Sebaliknya, pada X = C([0, 1]), d₁(f, g) ≤ d∞(f, g) tetapi tidak ada c lebih dari 0 dengan c · d∞ ≤ d₁. Jawaban: bi-Lipschitz menjaga kelengkapan, sedangkan batas satu arah tidak. Latihan: Buktikan bahwa metrik d_b(x, y) = 5|x − y| pada ℝ ekuivalen bi-Lipschitz dengan metrik standar.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep ekuivalensi seragam yang lebih umum (tanpa konstanta linear) dibahas ringkas di Subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembahasan norma pada ℝⁿ di Bab 4.A dan hasil kali berhingga Bab 8.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka ketaksamaan satu arah d₁(x, y) ≤ C · d₂(x, y) saja sudah cukup untuk memastikan kelengkapan kedua metrik sama.</p>
  </details>

  <details>
  <summary><h3>C. Homeomorfisme seragam dan pelestarian kelengkapan</h3></summary>
  <p><strong>Catatan:</strong> Memperluas Subbab B ke homeomorfisme yang kontinu seragam di kedua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi mengapa homeomorfisme seragam melestarikan barisan Cauchy tanpa syarat Lipschitz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi isomorfisme seragam (uniform homeomorphism)</li>
    <li>Metrik terbatas baku d_std(x, y) = d(x, y)/(1 + d(x, y)) sebagai contoh non-Lipschitz yang melestarikan kelengkapan</li>
    <li>Bukti bahwa d_std lengkap ⇔ d lengkap (Munkres, 2000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan sembarang metrik d pada X, metrik terbatas baku adalah d_std(x, y) = d(x, y) / (1 + d(x, y)). Ia bersifat naik monoton sebagai fungsi t ↦ t/(1 + t) pada [0, ∞).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi Cauchy: Untuk 0 ≤ ε kurang dari 1, berlaku d_std(x, y) kurang dari ε ⇔ d(x, y) kurang dari ε/(1 − ε). Karena konversi ε ↔ δ bersifat universal (tidak tergantung titik), identitas id: (X, d) → (X, d_std) adalah homeomorfisme seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℝ, ambil d(x, y) = |x − y| dan d_std(x, y) = |x − y|/(1 + |x − y|). Barisan xₙ = n memiliki d_std(n, 2n) = n/(1 + n) → 1 ≠ 0 sehingga tidak Cauchy di d_std. Jawaban: (ℝ, d_std) tetap lengkap meski metriknya terbatas oleh 1! Latihan: Tunjukkan bahwa d_min(x, y) = min(d(x, y), 1) juga menghasilkan ruang lengkap jika dan hanya jika (X, d) lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Kajian mendalam ruang seragam (uniform spaces) berada di luar ruang lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab paradoks klasik: mengapa ℝ terbatas di d_arctan menjadi tak lengkap tetapi terbatas di d_std tetap lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap metrik terbatas pada ℝ otomatis merusak kelengkapan seperti d_arctan.</p>
  </details>

  <details>
  <summary><h3>D. Bukti kelengkapan bukan sifat topologis</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bukti kontras bahwa ruang metrik lengkap dan ruang metrik tak lengkap dapat bersifat homeomorfik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun homeomorfisme eksplisit antara (−π/2, π/2) dan ℝ serta menganalisis kegagalan kekontinuan seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Homeomorfisme f: (−π/2, π/2) → ℝ oleh f(x) = tan(x)</li>
    <li>Definisi konsep 'ruang dapat dilengkapkan' (completely metrizable) (Munkres, 2000)</li>
    <li>Contoh klasik bilangan irasional ℝ \ ℚ yang homeomorfik dengan ruang lengkap ℕ^ℕ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua ruang (X, d_X) dan (Y, d_Y) disebut homeomorfik bila ada bijeksi kontinu f: X → Y yang inversnya f⁻¹ juga kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti non-topologisitas: (1) Bangun f(x) = tan(x) dari (−π/2, π/2) ke ℝ dengan invers arctan; (2) Verifikasi kedua arah kontinu; (3) Tunjukkan (−π/2, π/2) tak lengkap (saksi xₙ = π/2 − 1/n); (4) Tunjukkan ℝ lengkap. Kesimpulan: kelengkapan tidak dilestarikan oleh homeomorfisme.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f(x) = tan(x), barisan xₙ = π/2 − 1/n Cauchy di (−π/2, π/2), tetapi f(xₙ) = cot(1/n) ≈ n → ∞ tidak Cauchy di ℝ. Jawaban: sifat lengkap bukan invarian topologi. Latihan: Gunakan f(x) = (2x − 1)/(x(1 − x)) atau g(x) = tan(π(x − 1/2)) untuk menunjukkan (0, 1) homeomorfik dengan ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Alexandrov (subruang G_δ dari ruang lengkap dapat dimetrisasi lengkap) cukup dikutip sebagai wawasan penutup.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi penjelasan awal Bab 1.C secara tuntas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa karena ℝ \ ℚ tak lengkap pada metrik biasa, maka topologinya tidak mungkin menerima metrik lengkap apa pun (salah besar: ℝ \ ℚ ≅ ℕ^ℕ lengkap!).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan hierarki invarian dan tabel perbandingan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh hubungan antara isometri, bi-Lipschitz, homeomorfisme seragam, dan homeomorfisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan transformasi ruang menurut apakah ia menjaga sifat Cauchy, keterbatasan, dan kelengkapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram alur implikasi 4 tingkat kesetaraan ruang metrik</li>
    <li>Tabel pengujian sifat: Cauchy, terbatas, lengkap, terbuka/tertutup</li>
    <li>Panduan cepat memilih kelas transformasi pada Bab 10–12</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hierarki: Isometri ⇒ Bi-Lipschitz ⇒ Homeomorfisme seragam ⇒ Homeomorfisme topologis. Tiga yang pertama menjaga kelengkapan; yang keempat hanya menjaga keterbukaan dan konvergensi (Sutherland, 2009).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi: ketika memindahkan status kelengkapan antar-ruang lewat peta bijektif f, periksa apakah f dan f⁻¹ keduanya kontinu seragam. Jika hanya kontinu, tolak pemindahan kelengkapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tinjau bijeksi f: ℝ → ℝ oleh f(x) = x³. Ia adalah homeomorfisme dan bahkan ℝ tetap lengkap di kedua sisi, tetapi f tidak kontinu seragam: ambil xₙ = n dan yₙ = n + 1/n, maka |xₙ − yₙ| = 1/n → 0 sedangkan |xₙ³ − yₙ³| = 3n + 3/n + 1/n³ → ∞. Jawaban: bijeksi menjaga kelengkapan secara kebetulan pada contoh ini, namun bukan karena f menjaga sifat Cauchy. Latihan: Klasifikasikan f(x) = x/(1 + |x|) dari ℝ ke (−1, 1) ke dalam 4 tingkat hierarki tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan panggung formal bagi definisi penyempurnaan di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian transformasi dan menghubungkan langsung ke blok penyempurnaan (Bab 10–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jika f menjaga kelengkapan antara dua ruang, maka f pasti merupakan isometri atau kontinu seragam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Gagasan dan Spesifikasi Universal Penyempurnaan Ruang Metrik</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan secara presisi apa yang dimaksud dengan 'penyempurnaan' (completion) suatu ruang metrik (X, d), bagaimana membedakannya dari sekadar memuat X secara isometris, serta sifat universal yang mengikat perluasan pemetaan.</p>

  <details>
  <summary><h3>A. Definisi formal penyempurnaan ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tiga syarat mutlak yang mendefinisikan sebuah penyempurnaan (X̂, d̂) bagi (X, d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah sebuah ruang kandidat memenuhi semua syarat penyempurnaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat: (1) (X̂, d̂) lengkap; (2) ada isometri i: X → X̂; (3) citra i(X) rapat di X̂ (Kreyszig, 1978; Munkres, 2000)</li>
    <li>Alasan teknis mengapa syarat 'rapat' mutlak diperlukan</li>
    <li>Penegasan bahwa X yang sudah lengkap adalah penyempurnaan bagi dirinya sendiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyempurnaan dari ruang metrik (X, d) adalah pasangan ((X̂, d̂), i) sedemikian sehingga: (i) (X̂, d̂) adalah ruang metrik lengkap; (ii) i: X → X̂ adalah isometri; dan (iii) i(X) rapat di X̂, yakni cl_{X̂}(i(X)) = X̂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa 3 langkah: (1) Pastikan ruang target lengkap; (2) Pastikan d̂(i(x), i(y)) = d(x, y) untuk semua x, y ∈ X; (3) Pastikan setiap z ∈ X̂ merupakan limit dari suatu barisan (i(xₙ)) dengan xₙ ∈ X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apakah ℝ adalah penyempurnaan dari (0, 1)? Syarat (1) ℝ lengkap (Ya); syarat (2) penyematan inklusi i adalah isometri (Ya); syarat (3) apakah (0, 1) rapat di ℝ? Tidak, karena 2 ∈ ℝ tidak bisa didekati dari (0, 1). Jawaban: penyempurnaan (0, 1) adalah [0, 1], bukan ℝ. Latihan: Verifikasi bahwa [a, b] adalah penyempurnaan dari (a, b) dan [a, b).</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi eksistensi (membuktikan bahwa SETIAP ruang metrik punya penyempurnaan) dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas intuisi penutupan konkret Bab 7.E menjadi spesifikasi aksiomatis.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa syarat kerapatan sehingga menerima ruang yang terlalu besar (seperti ℝ untuk ℤ atau ℓ^∞ untuk c₀₀).</p>
  </details>

  <details>
  <summary><h3>B. Mengapa penyempurnaan tidak mengubah jarak lama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan makna geometris isometri i: X → X̂ yang mempertahankan seluruh struktur metrik asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis hubungan metrik antara salinan i(X) di dalam X̂ dan ruang asal X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi praktis X sebagai subruang i(X) ⊂ X̂</li>
    <li>Konsekuensi bahwa titik limit yang ditambahkan berada di himpunan sisa X̂ \ i(X)</li>
    <li>Contoh perbandingan ℚ ⊂ ℝ dan titik-titik irasional sebagai 'tambalan celah'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan titik baru yang ditambahkan untuk menutup celah disebut batas penyempurnaan (corona/remainder) R = X̂ \ i(X). Karena i(X) rapat di X̂, setiap r ∈ R adalah titik limit dari i(X) (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis struktur: jika X sudah lengkap, maka karena i(X) ≅ X lengkap, Subbab 7.B memastikan i(X) tertutup di X̂. Bersama kerapatan cl(i(X)) = X̂, diperoleh i(X) = X̂ sehingga R = ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk X = {1/n : n ∈ ℕ} dengan metrik Euclidean, ruang X̂ = {0} ∪ {1/n : n ∈ ℕ} memenuhi semua syarat penyempurnaan. Himpunan tambahan R = X̂ \ X = {0} tepat hanya berisi satu titik. Jawaban: R = {0}. Latihan: Tentukan himpunan titik tambahan R untuk X = ℝ \ {−3, 4} dengan metrik biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mengklasifikasikan kardinalitas R pada ruang fungsi umum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas geometri sebelum masuk ke konstruksi formal kelas ekuivalensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua penyempurnaan harus menambahkan tak hingga banyak titik.</p>
  </details>

  <details>
  <summary><h3>C. Intuisi penamaan 'titik imajiner' oleh barisan Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ide besar Cantor dan Hausdorff: bila titik limit belum ada, jadikan barisan Cauchy itu sendiri sebagai objek pengganti limit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan mengapa dua barisan Cauchy berbeda dapat mewakili titik celah yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analogi dari konstruksi ℝ: 3, 3.1, 3.14, … dan barisan Newton untuk π/√2</li>
    <li>Masalah kelebihan perwakilan: barisan (xₙ) dan (yₙ) dengan d(xₙ, yₙ) → 0 menunjuk ke 'lubang' yang sama</li>
    <li>Solusi elegan: pembentukan kelas ekuivalensi (Sutherland, 2009)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua barisan Cauchy (xₙ) dan (yₙ) di (X, d) dirasakan menuju 'titik tujuan virtual yang sama' jika lim_{n→∞} d(xₙ, yₙ) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ilustrasi pemetaan: setiap titik lama x ∈ X otomatis diwakili oleh barisan konstan c_x = (x, x, x, …) yang jelas Cauchy. Titik celah baru diwakili oleh barisan Cauchy non-konvergen seperti qₙ = (1; 1,5; 1,4167; …) di ℚ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di ℚ, tinjau xₙ = 3 + 1/n dan yₙ = 3 − 1/n². Jarak suku ke-n adalah |xₙ − yₙ| = |1/n + 1/n²| → 0. Keduanya menunjuk ke titik 3 ∈ ℚ yang sama. Untuk titik baru √2, barisan pemotongan desimal (1,4; 1,41; 1,414; …) dan barisan Newton qₙ juga memenuhi |dₙ − qₙ| → 0. Jawaban: kedua barisan berbeda tersebut harus disatukan dalam satu kelas ekuivalensi. Latihan: Tunjukkan bahwa xₙ = 1 + 1/n dan yₙ = 1 + 2/n di (1, 2) menunjuk ke lubang yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal aksioma relasi ekuivalensi dan metrik kuosien dikerjakan di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Motivasi intuitif langsung untuk konstruksi teknis Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan himpunan semua barisan Cauchy C(X) langsung sebagai penyempurnaan tanpa melakukan kuosien (akan gagal aksioma d(a, b) = 0 ⇒ a = b).</p>
  </details>

  <details>
  <summary><h3>D. Sifat universal penyempurnaan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat universal yang menjadikan penyempurnaan unik hingga isometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami diagram komutatif antara i: X → X̂, f: X → Y (lengkap), dan perluasan tunggal f̂: X̂ → Y.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan sifat universal untuk sembarang pemetaan kontinu seragam f: X → Y dengan Y lengkap</li>
    <li>Ketunggalan perluasan f̂ sebagai konsekuensi kerapatan i(X) (Carothers, 2000)</li>
    <li>Implikasi terhadap isometri bila f sendiri adalah isometri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat Universal: Misalkan (X̂, d̂, i) penyempurnaan dari X. Untuk setiap ruang metrik lengkap (Y, d_Y) dan setiap pemetaan kontinu seragam f: X → Y, terdapat tepat satu pemetaan kontinu seragam f̂: X̂ → Y sedemikian sehingga f̂ ∘ i = f.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Makna praktis: (1) Jika Anda sudah tahu cara mendefinisikan fungsi kontinu seragam pada ruang sederhana (seperti polinom atau ℚ), sifat universal menjamin fungsi itu meluas secara tunggal ke seluruh ruang lengkap (C([a, b]) atau ℝ); (2) Setiap dua objek yang memenuhi sifat universal pasti saling isometris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi f: ℚ → ℝ oleh f(q) = 2q + 1 adalah 2-Lipschitz (kontinu seragam) dan kodomain ℝ lengkap. Perluasan tunggalnya ke penyempurnaan X̂ = ℝ adalah f̂(x) = 2x + 1. Sebaliknya, jika f: ℚ → ℚ oleh f(q) = q², kodomain tak lengkap dan f tak kontinu seragam global sehingga sifat universal tidak berlaku langsung. Jawaban: f̂(x) = 2x + 1 tunggal pada ℝ. Latihan: Tentukan perluasan tunggal f̂: [0, 1] → ℝ dari fungsi f: (0, 1) → ℝ yang diberikan oleh f(x) = sin(πx).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian eksistensi dan ketunggalan f̂ ditempatkan lengkap pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan kerangka besar bagi Bab 11 (eksistensi) dan Bab 12 (ketunggalan & perluasan).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat universal berlaku untuk semua fungsi kontinu f: X → Y tanpa syarat kontinu seragam.</p>
  </details>

  <details>
  <summary><h3>E. Contoh-contoh penyempurnaan yang sudah dikenal</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan lima pasangan (X, X̂) konkret sebelum melakukan konstruksi abstrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi ketiga syarat definisi pada setiap pasangan ruang klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan (1): (0, 1) → [0, 1]</li>
    <li>Pasangan (2): ℚ → ℝ</li>
    <li>Pasangan (3): c₀₀ → c₀ (di d∞) dan c₀₀ → ℓ² (di d₂)</li>
    <li>Pasangan (4): P([a, b]) → C([a, b]) (di d∞) berkat Weierstrass</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel pasangan: untuk setiap (X, d), identifikasi X̂ dan periksa kelengkapan X̂, isometri penyematan, dan kerapatan X di X̂ (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ringkas: untuk pasangan (P([a, b]), d∞) dan (C([a, b]), d∞), C([a, b]) lengkap (Bab 4.D), metrik sama sehingga inklusi adalah isometri, dan teorema Weierstrass menjamin setiap fungsi kontinu dapat didekati secara seragam oleh polinom.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = P([0, 1]) dengan d∞, fungsi f(t) = |t − 1/2| bukan polinom, namun dapat didekati seragam oleh polinom Bernstein Bₙ(f; t) dengan d∞(Bₙ(f), f) → 0. Jawaban: penyempurnaan (P([0, 1]), d∞) adalah (C([0, 1]), d∞). Latihan: Sebutkan ruang penyempurnaan dari X = c₀₀ terhadap metrik d₁(x, y) = ∑_{j=1}^∞ |ξ_j − η_j|.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus khusus (ℚ, |·|_p) → ℚ_p dan (C([a, b]), d₁) → L¹([a, b]) dibahas tersendiri di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan gambaran nyata dari hasil abstrak Bab 11–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan penyempurnaan P([0, 1]) di bawah norma d∞ adalah B([0, 1]), padahal B([0, 1]) memuat fungsi tak kontinu.</p>
  </details>

  <details>
  <summary><h3>F. Batas cakupan penyempurnaan pada buku ini</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas antara penyempurnaan ruang metrik murni versus penyempurnaan ruang bernorma/Banach dan ruang Hilbert.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjaga fokus buku tetap pada struktur jarak d tanpa memaksakan operasi aljabar vektor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penegasan bahwa Bab 11–12 hanya mengonstruksi metrik d̂ tanpa memerlukan penjumlahan vektor</li>
    <li>Penyinggungan singkat bahwa jika X ruang bernorma, operasi vektor juga meluas kontinu seragam</li>
    <li>Rujukan ke buku lanjut Analisis Fungsional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang bernorma, operasi (x, y) ↦ x + y memenuhi ‖(x + y) − (x′ + y′)‖ ≤ ‖x − x′‖ + ‖y − y′‖ (kontinu seragam), sehingga struktur aljabar ikut terbawa ke penyempurnaan (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemisahan cakupan: pada buku ini, uji cukup berhenti pada (X̂, d̂) sebagai ruang metrik lengkap dan isometri i: X → X̂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ruang metrik X = {1, 2, 3, …} tanpa struktur vektor, penyempurnaan abstrak tetap dapat dibangun dan kebetulan menghasilkan X̂ = X karena d biasa membuat ℕ lengkap. Jawaban: penyempurnaan tidak mensyaratkan struktur ruang vektor. Latihan: Jelaskan satu perbedaan antara penyempurnaan ruang metrik umum dan penyempurnaan ruang bernorma.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Hahn–Banach atau pembenaman kanonik X ↪ X**.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan mempersiapkan masuknya pembaca ke konstruksi formal penuh di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap penyempurnaan ruang metrik otomatis memiliki struktur ruang Banach.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Konstruksi Penyempurnaan via Kelas Ekuivalensi Barisan Cauchy</h2></summary>

<p><strong>Catatan:</strong> Bab ini merupakan jantung konstruktif buku: membuktikan bahwa SETIAP ruang metrik (X, d) memiliki penyempurnaan (X̂, d̂) menggunakan lima langkah klasik: relasi ekuivalensi pada barisan Cauchy, definisi metrik limit, verifikasi aksioma, isometri penyematan rapat, dan bukti kelengkapan X̂ via argumen diagonal.</p>

  <details>
  <summary><h3>A. Himpunan barisan Cauchy dan relasi ekuivalensi ~</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan relasi ekuivalensi ~ pada himpunan semua barisan Cauchy C(X) dan membuktikan sifat refleksif, simetris, serta transitifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguasai verifikasi tiga aksioma relasi ekuivalensi pada C(X).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi C(X) = {(xₙ) : (xₙ) barisan Cauchy di (X, d)}</li>
    <li>Relasi (xₙ) ~ (yₙ) ⇔ lim_{n→∞} d(xₙ, yₙ) = 0 (Kreyszig, 1978; Munkres, 2000)</li>
    <li>Himpunan kuosien X̂ = C(X)/~ berisi kelas ekuivalensi [(xₙ)]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x = (xₙ) dan y = (yₙ) di C(X), tulis x ~ y jika lim_{n→∞} d(xₙ, yₙ) = 0. Kelas ekuivalensi dari x dinyatakan sebagai [x] = {y ∈ C(X) : y ~ x}, dan ruang kandidat didefinisikan sebagai X̂ = {[x] : x ∈ C(X)}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti 3 aksioma: (1) Refleksif: d(xₙ, xₙ) = 0 → 0; (2) Simetris: d(yₙ, xₙ) = d(xₙ, yₙ) → 0; (3) Transitif: d(xₙ, zₙ) ≤ d(xₙ, yₙ) + d(yₙ, zₙ) → 0 + 0 = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = (0, 1), tinjau tiga barisan Cauchy: aₙ = 1/(n+1), bₙ = 1/(2n+2), dan cₙ = 1 − 1/(n+1). Diperoleh d(aₙ, bₙ) = 1/(2n+2) → 0 sehingga [a] = [b]. Sedangkan d(aₙ, cₙ) = |1 − 2/(n+1)| → 1 ≠ 0 sehingga [a] ≠ [c]. Jawaban: [a] = [b] ≠ [c] di X̂. Latihan: Periksa apakah xₙ = (n)/(n+1) dan yₙ = (n+2)/(n+3) berada pada kelas ekuivalensi yang sama di ℚ.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan: konstruksi ini mengasumsikan sifat kelengkapan ℝ hanya untuk mengambil limit barisan jarak real d(xₙ, yₙ) ∈ [0, ∞).</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan intuisi Bab 10.C menjadi objek himpunan yang sah.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bukti transitivitas memakai ketaksamaan segitiga atau mencampurkan dua barisan yang sama-sama tidak Cauchy.</p>
  </details>

  <details>
  <summary><h3>B. Definisi metrik d̂ dan pembuktian well-defined</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan jarak d̂([x], [y]) = lim_{n→∞} d(xₙ, yₙ) dan membuktikan limitnya selalu ada serta bebas dari pemilihan wakil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan ketaksamaan segitiga segi empat |d(xₙ, yₙ) − d(xₘ, yₘ)| ≤ d(xₙ, xₘ) + d(yₙ, yₘ).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bahwa barisan bilangan real aₙ = d(xₙ, yₙ) selalu Cauchy di ℝ</li>
    <li>Bukti bebas wakil (well-defined): bila x ~ x′ dan y ~ y′, maka lim d(xₙ, yₙ) = lim d(xₙ′, yₙ′)</li>
    <li>Verifikasi keutuhan batas di ℝ (Rudin, 1976; Sutherland, 2009)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Didefinisikan d̂: X̂ × X̂ → [0, ∞) dengan d̂([(xₙ)], [(yₙ)]) = lim_{n→∞} d(xₙ, yₙ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Eksistensi limit: |d(xₙ, yₙ) − d(xₘ, yₘ)| ≤ d(xₙ, xₘ) + d(yₙ, yₘ) → 0 sehingga (d(xₙ, yₙ)) Cauchy di ℝ dan pasti punya limit di ℝ; (2) Bebas wakil: |d(xₙ, yₙ) − d(xₙ′, yₙ′)| ≤ d(xₙ, xₙ′) + d(yₙ, yₙ′) → 0 + 0 = 0, sehingga kedua limit tepat sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = (0, 2), ambil xₙ = 1/(n+1), xₙ′ = 1/(n²+1), dan yₙ = 2 − 1/(n+1). Jarak d(xₙ, yₙ) = 2 − 2/(n+1) → 2, dan d(xₙ′, yₙ) = 2 − 1/(n²+1) − 1/(n+1) → 2. Jawaban: d̂([x], [y]) = d̂([x′], [y]) = 2. Latihan: Buktikan ketaksamaan segi empat |d(x, y) − d(u, v)| ≤ d(x, u) + d(y, v) hanya dari aksioma segitiga dan simetri.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi ini sengaja memakai kelengkapan ℝ sebagai fakta yang sudah mapan dari Calculus Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung sebelum memverifikasi keempat aksioma ruang metrik di Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menuliskan lim d(xₙ, yₙ) tanpa terlebih dahulu membuktikan bahwa barisan real tersebut konvergen.</p>
  </details>

  <details>
  <summary><h3>C. Verifikasi aksioma ruang metrik untuk (X̂, d̂)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa d̂ memenuhi seluruh aksioma metrik: non-negativitas, identitas tak terbedakan, simetri, dan ketaksamaan segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan keempat aksioma d̂ dari sifat limit barisan real dan aksioma metrik d asal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Non-negativitas d̂([x], [y]) ≥ 0 dari d(xₙ, yₙ) ≥ 0</li>
    <li>Identitas: d̂([x], [y]) = 0 ⇔ lim d(xₙ, yₙ) = 0 ⇔ x ~ y ⇔ [x] = [y]</li>
    <li>Simetri dan ketaksamaan segitiga lewat sifat limit (Carothers, 2000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan (X̂, d̂) adalah ruang metrik bila ∀[x], [y], [z] ∈ X̂ berlaku: d̂([x], [y]) ≥ 0; d̂([x], [y]) = 0 ⇔ [x] = [y]; d̂([x], [y]) = d̂([y], [x]); dan d̂([x], [z]) ≤ d̂([x], [y]) + d̂([y], [z]).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur bukti segitiga: untuk setiap n ∈ ℕ, d(xₙ, zₙ) ≤ d(xₙ, yₙ) + d(yₙ, zₙ). Mengambil limit n → ∞ di kedua ruas (menggunakan sifat monotonitas limit di ℝ) memberikan d̂([x], [z]) ≤ d̂([x], [y]) + d̂([y], [z]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℚ dengan xₙ = 0, yₙ = 1 + 1/n, zₙ = 3 − 1/n, diperoleh d̂([x], [y]) = 1, d̂([y], [z]) = 2, dan d̂([x], [z]) = 3, sehingga d̂([x], [z]) ≤ d̂([x], [y]) + d̂([y], [z]) terpenuhi tepat (3 ≤ 1 + 2). Jawaban: seluruh aksioma metrik berlaku pada (X̂, d̂). Latihan: Jelaskan bagian aksioma mana yang gagal bila X̂ didefinisikan langsung sebagai C(X) tanpa membagi oleh relasi ~.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian aksioma ruang metrik dari buku dasar untuk (X, d).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin (X̂, d̂) sah menjadi ruang metrik sebelum dibuktikan isometri penyematan dan kelengkapannya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatakan d̂([x], [y]) = 0 berarti xₙ = yₙ untuk setiap n (sebenarnya hanya x ~ y, yakni selisihnya menuju 0).</p>
  </details>

  <details>
  <summary><h3>D. Isometri penyematan i: X → X̂ dan kerapatan i(X)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan pemetaan kanonik i(x) = [(x, x, x, …)], membuktikan i adalah isometri, dan membuktikan i(X) rapat di X̂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghampiri sembarang kelas [x] ∈ X̂ oleh titik-titik dari salinan isometris i(X).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan barisan konstan c_x = (x, x, …) dan i(x) = [c_x]</li>
    <li>Bukti isometri d̂(i(x), i(y)) = lim d(x, y) = d(x, y)</li>
    <li>Bukti kerapatan: untuk [x] = [(xₙ)], d̂(i(xₙ), [x]) → 0 (Kreyszig, 1978)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan i: X → X̂ oleh i(x) = [(x, x, x, …)]. Barisan konstan jelas Cauchy karena d(x, x) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti kerapatan: (1) Ambil sembarang [x] = [(xₙ)] ∈ X̂ dan ε lebih dari 0; (2) Karena (xₙ) Cauchy di X, ∃N ∈ ℕ sehingga ∀m, n ≥ N berlaku d(xₙ, xₘ) kurang dari ε/2; (3) Fix n = N, maka d̂(i(x_N), [x]) = lim_{m→∞} d(x_N, xₘ) ≤ ε/2 kurang dari ε; (4) Jadi i(x_N) ∈ B_{X̂}([x], ε) ∩ i(X).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℚ, ambil kelas [q] yang diwakili barisan Newton q₁ = 1, q₂ = 1,5, q₃ = 17/12 ≈ 1,41667, q₄ = 577/408 ≈ 1,4142157. Titik rasional i(q₄) ∈ i(ℚ) memiliki jarak d̂(i(q₄), [q]) = |q₄ − √2| ≈ 2,12 × 10⁻⁶ terhadap [q]. Jawaban: setiap bola terbuka sekitar [q] selalu memuat titik dari i(ℚ), membuktikan kerapatan. Latihan: Buktikan bahwa untuk setiap barisan Cauchy (xₙ) di X, berlaku lim_{n→∞} i(xₙ) = [(xₙ)] di X̂.</p>
  <h4>Batas Cakupan</h4>
  <p>Identifikasi notasi X ⊂ X̂ setelah Bab 11 selalu merujuk pada isometri i ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan syarat (ii) dan (iii) dari definisi penyempurnaan Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka d̂(i(x_N), [x]) = lim_{m→∞} d(x_N, xₘ) masih ketat kurang dari ε/2 padahal pengambilan limit mengubah 'kurang dari' menjadi '≤'.</p>
  </details>

  <details>
  <summary><h3>E. Bukti kelengkapan (X̂, d̂) melalui barisan diagonal</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan teorema eksistensi penyempurnaan dengan membuktikan bahwa setiap barisan Cauchy di X̂ konvergen di X̂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan hasil Bab 7.D (uji kelengkapan lewat subruang rapat) atau konstruksi barisan wakil diagonal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua jalur bukti: jalur langsung (diagonal dari wakil) vs jalur ringkas Bab 7.D (cukup uji Cauchy di i(X))</li>
    <li>Detail jalur langsung: pilih aₙ ∈ X dengan d̂(ξ⁽ⁿ⁾, i(aₙ)) kurang dari 1/n</li>
    <li>Pembuktian ξ⁽ⁿ⁾ → [(aₙ)] di X̂ (Munkres, 2000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan (ξ⁽ⁿ⁾) adalah barisan Cauchy di X̂. Karena i(X) rapat di X̂, untuk tiap n ∈ ℕ terdapat aₙ ∈ X sehingga d̂(ξ⁽ⁿ⁾, i(aₙ)) kurang dari 1/n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Tunjukkan a = (aₙ) Cauchy di X melalui d(aₙ, aₘ) = d̂(i(aₙ), i(aₘ)) ≤ d̂(i(aₙ), ξ⁽ⁿ⁾) + d̂(ξ⁽ⁿ⁾, ξ⁽ᵐ⁾) + d̂(ξ⁽ᵐ⁾, i(aₘ)) kurang dari 1/n + d̂(ξ⁽ⁿ⁾, ξ⁽ᵐ⁾) + 1/m → 0; (2) Tetapkan ξ = [a] ∈ X̂; (3) Oleh Subbab D, i(aₙ) → ξ; (4) Maka d̂(ξ⁽ⁿ⁾, ξ) ≤ d̂(ξ⁽ⁿ⁾, i(aₙ)) + d̂(i(aₙ), ξ) kurang dari 1/n + d̂(i(aₙ), ξ) → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = (0, 1), ambil ξ⁽ⁿ⁾ ∈ X̂ yang berada pada jarak 1/n dari titik tambahan 0, yaitu d̂(ξ⁽ⁿ⁾, 0) = 1/(n+1). Pilih aₙ = 1/(2n+2) ∈ (0, 1) sehingga d̂(ξ⁽ⁿ⁾, i(aₙ)) kurang dari 1/n. Barisan (aₙ) Cauchy di (0, 1) menuju kelas ξ = [(aₙ)] = 0 ∈ X̂. Jawaban: (X̂, d̂) lengkap. Latihan: Tulis ulang bukti kelengkapan X̂ secara lebih singkat menggunakan Teorema Subruang Rapat dari Bab 7.D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tuntasnya eksistensi penyempurnaan ini belum membuktikan ketunggalan (dibahas langsung di Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Puncak konstruktif buku: menyatukan Bab 2, 3, 7, 10, dan 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukti kelengkapan X̂ hanya cukup mengonstruksi aₙ tanpa memverifikasi bahwa barisan (aₙ) benar-benar Cauchy di X.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Ketunggalan Penyempurnaan dan Perluasan Pemetaan Kontinu Seragam</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan teorema perluasan pemetaan kontinu seragam dari subruang rapat ke ruang lengkap, kemudian memakainya untuk membuktikan bahwa penyempurnaan (X̂, d̂) tunggal hingga isometri surjektif yang mempertahankan titik-titik X.</p>

  <details>
  <summary><h3>A. Teorema perluasan pemetaan kontinu seragam dari subruang rapat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap fungsi kontinu seragam f: D → Y dari subruang rapat D ⊂ X ke ruang lengkap Y meluas secara tunggal menjadi f̄: X → Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan f̄(x) = lim_{n→∞} f(xₙ) dan membuktikan sifat bebas barisan serta kekontinuan seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga tahap bukti: eksistensi limit di Y, bebas pemilihan barisan xₙ → x, dan pelestarian sifat kontinu seragam</li>
    <li>Bukti ketunggalan memakai kerapatan D dan sifat Hausdorff/metrik Y</li>
    <li>Aplikasi saat f adalah isometri (Carothers, 2000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema: Misalkan D rapat di (X, d_X), (Y, d_Y) lengkap, dan f: D → Y kontinu seragam. Maka terdapat tepat satu pemetaan kontinu f̄: X → Y dengan f̄|_D = f. Lebih lanjut, f̄ tetap kontinu seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur bukti: (1) Untuk x ∈ X, pilih (xₙ) ⊂ D dengan xₙ → x. Karena (xₙ) Cauchy dan f kontinu seragam, (f(xₙ)) Cauchy di Y lengkap sehingga limit y = lim f(xₙ) ∈ Y ada; (2) Jika xₙ′ → x juga di D, maka d_X(xₙ, xₙ′) → 0 ⇒ d_Y(f(xₙ), f(xₙ′)) → 0 sehingga limit sama; (3) Untuk x, z ∈ X, pilih xₙ → x dan zₙ → z di D; bila d_X(x, z) kurang dari δ/2, untuk n besar d_X(xₙ, zₙ) kurang dari δ ⇒ d_Y(f(xₙ), f(zₙ)) kurang dari ε ⇒ d_Y(f̄(x), f̄(z)) ≤ ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = (0, 1) yang rapat di X = [0, 1], fungsi f(x) = x sin(1/x) kontinu seragam pada (0, 1) karena |f(x)| ≤ x → 0 saat x → 0⁺. Dengan f̄(0) = lim_{n→∞} f(1/n) = 0 dan f̄(1) = sin(1) ≈ 0,8415, diperoleh perluasan kontinu seragam tunggal pada [0, 1]. Jawaban: f̄(0) = 0, f̄(1) = sin(1). Latihan: Buktikan bahwa f(x) = sin(1/x) pada (0, 1) tidak memiliki perluasan kontinu ke [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas penting: kodomain Y WAJIB lengkap; tanpa kelengkapan Y, limit lim f(xₙ) dapat gagal berada di Y.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi mesin pembuktian utama bagi seluruh sisa Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memperluas fungsi kontinu biasa (seperti f(x) = 1/x di (0, 1)) menggunakan teorema ini tanpa memeriksa kekontinuan seragam.</p>
  </details>

  <details>
  <summary><h3>B. Perluasan isometri dari subruang rapat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika f: D → Y pada Subbab A adalah sebuah isometri, maka perluasan tunggalnya f̄: X → Y juga merupakan isometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memindahkan kesamaan jarak dari barisan aproksimasi di D ke titik limit di X melalui limit real.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti d_Y(f̄(x), f̄(z)) = lim d_Y(f(xₙ), f(zₙ)) = lim d_X(xₙ, zₙ) = d_X(x, z)</li>
    <li>Penggabungan sifat tertutup f̄(X) bila X lengkap</li>
    <li>Kondisi cukup agar f̄ surjektif (ketika f(D) rapat di Y)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: D → Y isometri, D rapat di X, dan Y lengkap, maka perluasan tunggal f̄: X → Y memenuhi d_Y(f̄(x), f̄(z)) = d_X(x, z) untuk seluruh x, z ∈ X (Carothers, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti surjektivitas saat X lengkap dan f(D) rapat di Y: karena f̄ isometri dan X lengkap, citra f̄(X) lengkap sehingga tertutup di Y (Bab 7.B). Karena f(D) ⊂ f̄(X) ⊂ Y dan f(D) rapat di Y, maka Y = cl(f(D)) ⊂ f̄(X) ⊂ Y, sehingga f̄(X) = Y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = ℚ yang rapat di X = ℝ, fungsi inklusi f: ℚ → ℝ adalah isometri dengan citra rapat di ℝ. Perluasan tunggalnya f̄: ℝ → ℝ wajib merupakan identitas f̄(x) = x. Jika g: ℚ → ℝ diberikan oleh g(q) = −q, perluasan isometri surjektif tunggalnya adalah ḡ(x) = −x. Jawaban: ḡ(x) = −x. Latihan: Tunjukkan bahwa jika f: (0, 1) → [0, 1] oleh f(x) = 1 − x diperluas ke [0, 1], maka f̄ adalah isometri surjektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isometri nonlinear antara ruang Banach (Teorema Mazur–Ulam berada di luar ruang lingkup).</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk membuktikan ketunggalan penyempurnaan di Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perluasan isometri f̄ otomatis surjektif meskipun f(D) tidak rapat di Y.</p>
  </details>

  <details>
  <summary><h3>C. Teorema ketunggalan penyempurnaan hingga isometri</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika (X₁, d₁, i₁) dan (X₂, d₂, i₂) keduanya penyempurnaan dari (X, d), maka terdapat tepat satu isometri bijektif Φ: X₁ → X₂ dengan Φ ∘ i₁ = i₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai Subbab B pada pemetaan komposisi f = i₂ ∘ i₁⁻¹ dari i₁(X) ke X₂.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi Φ: X₁ → X₂ dan kebalikannya Ψ: X₂ → X₁</li>
    <li>Pembuktian Ψ ∘ Φ = id_{X₁} memakai sifat ketunggalan pada subruang rapat i₁(X)</li>
    <li>Arti filosofis 'unik hingga isometri kanonik' (Kreyszig, 1978; Munkres, 2000)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Ketunggalan: Misalkan (X₁, d₁, i₁) dan (X₂, d₂, i₂) dua penyempurnaan bagi (X, d). Ada tepat satu isometri surjektif Φ: X₁ → X₂ sehingga Φ(i₁(x)) = i₂(x) untuk seluruh x ∈ X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Definisikan f: i₁(X) → X₂ oleh f(i₁(x)) = i₂(x), jelas isometri dengan domain dan citra rapat; (2) Berdasarkan Subbab B, f meluas tunggal menjadi isometri surjektif Φ: X₁ → X₂; (3) Setiap isometri lain Φ′ yang memenuhi Φ′ ∘ i₁ = i₂ berhimpit dengan Φ di subruang rapat i₁(X), sehingga Φ′ = Φ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua konstruksi berbeda untuk ℝ—potongan Dedekind (X₁) dan kelas ekuivalensi barisan Cauchy rasional (X₂)—keduanya adalah penyempurnaan dari (ℚ, |·|). Teorema ketunggalan langsung menjamin ada tepat satu isometri bijektif Φ: X₁ → X₂ yang memetakan tiap q ∈ ℚ ke dirinya sendiri. Jawaban: secara metrik keduanya identik. Latihan: Gunakan teorema ketunggalan untuk membuktikan bahwa penyempurnaan dari ruang yang sudah lengkap (X, d) pasti isometris dengan (X, d).</p>
  <h4>Batas Cakupan</h4>
  <p>Isometri bijektif Φ di sini hanya mempertahankan jarak metrik; tidak perlu dibahas keterpeliharaan struktur aljabar lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan tujuan besar Bab 10–12: eksistensi sekaligus ketunggalan penyempurnaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatakan penyempurnaan 'unik sebagai himpunan' (sebenarnya unik hingga isometri kanonik, bukan identik secara elemen himpunan).</p>
  </details>

  <details>
  <summary><h3>D. Perluasan pemetaan Lipschitz dan operator terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat universal Subbab A pada kasus khusus pemetaan L-Lipschitz dan menunjukkan konstanta Lipschitz tidak berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengestimasi batas ‖f̄(x) − f̄(z)‖ ≤ L · d(x, z) melalui pengambilan limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian L-Lipschitz di D tetap L-Lipschitz di X̂ dengan konstanta L yang sama</li>
    <li>Kasus khusus operator linear terbatas T: D → Y pada ruang bernorma (Kreyszig, 1978)</li>
    <li>Pelestarian norma operator ‖T̄‖ = ‖T‖</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila f: D → Y memenuhi d_Y(f(x), f(z)) ≤ L · d_X(x, z) untuk semua x, z ∈ D, maka f̄: X̂ → Y memenuhi d_Y(f̄(x), f̄(z)) ≤ L · d_X(x, z) untuk semua x, z ∈ X̂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: Ambil xₙ → x dan zₙ → z di D. Ketaksamaan d_Y(f(xₙ), f(zₙ)) ≤ L · d_X(xₙ, zₙ) tetap berlaku saat n → ∞, menghasilkan d_Y(f̄(x), f̄(z)) ≤ L · d_X(x, z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada D = ℚ dengan fungsi f(q) = 3q − 4 menuju Y = ℝ, f adalah 3-Lipschitz (L = 3). Perluasan tunggalnya f̄: ℝ → ℝ adalah f̄(x) = 3x − 4 dan tetap memiliki konstanta Lipschitz L = 3. Jawaban: konstanta Lipschitz tidak membesar. Latihan: Jika f: (0, 2) → ℝ adalah f(x) = x², tentukan konstanta Lipschitz terkecil L pada (0, 2) dan perluasan tunggalnya ke [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mendalam teori operator linear terbatas masuk pada buku Analisis Fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Subbab A yang paling sering dipakai dalam analisis numerik dan PDE.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konstanta Lipschitz bisa membesar atau berubah tak hingga saat diperluas ke titik batas penutupan.</p>
  </details>

  <details>
  <summary><h3>E. Contoh perluasan fungsional integral dari polinom ke C([a, b])</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan kekuatan Subbab D pada fungsional nyata: perluasan integral Riemann dari P([0, 1]) ke C([0, 1]).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konstanta Lipschitz fungsional integral terhadap norma d∞.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi I(p) = ∫_0^1 p(t) dt untuk p ∈ P([0, 1])</li>
    <li>Estimasi |I(p) − I(q)| ≤ d∞(p, q) (1-Lipschitz)</li>
    <li>Keterpaduan dengan teorema ketunggalan penyempurnaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsional I: (P([0, 1]), d∞) → ℝ oleh I(p) = ∫_0^1 p(t) dt. Kerapatan P([0, 1]) di C([0, 1]) dijamin teorema Weierstrass (Carothers, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perluasan: (1) Hitung |I(p) − I(q)| = |∫_0^1 (p(t) − q(t)) dt| ≤ ∫_0^1 |p(t) − q(t)| dt ≤ d∞(p, q); (2) Karena ℝ lengkap dan I 1-Lipschitz, I meluas tunggal menjadi Ī: C([0, 1]) → ℝ yang tetap 1-Lipschitz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(t) = eᵗ ∈ C([0, 1]), ambil polinom Taylor pₙ(t) = ∑_{k=0}ⁿ tᵏ/k!. Untuk n = 4, I(p₄) = 1 + 1/2 + 1/6 + 1/24 + 1/120 = 206/120 ≈ 1,71667, mendekati nilai eksak Ī(eᵗ) = e − 1 ≈ 1,71828 (galat 0,00161). Jawaban: Ī(f) = lim I(pₙ) terdefinisi tunggal. Latihan: Tunjukkan bahwa fungsional evaluasi δ_{1/2}(p) = p(1/2) juga 1-Lipschitz pada (P([0, 1]), d∞) dan tentukan perluasannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini tidak menggantikan definisi integral Lebesgue pada ruang L¹.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori penyempurnaan Bab 10–12 dengan kajian kasus ruang fungsi pada Bab 13 dan 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan norma d₁ tanpa mengecek bahwa integral tetap 1-Lipschitz (meski kebetulan juga 1-Lipschitz di d₁).</p>
  </details>

  <details>
  <summary><h3>F. Batas kegagalan perluasan jika fungsi hanya kontinu biasa</h3></summary>
  <p><strong>Catatan:</strong> Mengulas mengapa syarat kontinu seragam tidak dapat digantikan oleh syarat kontinu biasa pada teorema perluasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dua saksi klasik: f(x) = 1/x dan f(x) = sin(1/x) di (0, 1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua modus kegagalan: lari ke tak hingga (1/x) dan osilasi tanpa limit (sin(1/x))</li>
    <li>Mengapa sifat kontinu pada ruang kompak [a, b] menolong menghindari masalah ini</li>
    <li>Tabel ringkas 'bisa diperluas vs tidak bisa diperluas' pada (0, 1) → [0, 1]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi f: (0, 1) → ℝ tidak bisa diperluas kontinu ke x = 0 jika lim_{x→0⁺} f(x) tidak ada di ℝ (tak hingga atau berosilasi) (Carothers, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji diagnostik perluasan ke titik batas x₀: (1) Ambil dua barisan xₙ → x₀ dan yₙ → x₀ di D; (2) Jika f(xₙ) tidak terbatas atau lim f(xₙ) ≠ lim f(yₙ), tolak perluasan kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada f(x) = sin(1/x) di (0, 1), ambil xₙ = 1/(2nπ + π/2) → 0 sehingga f(xₙ) = 1, dan yₙ = 1/(2nπ) → 0 sehingga f(yₙ) = 0. Karena 1 ≠ 0, limit di 0 tidak ada. Jawaban: f tidak dapat diperluas kontinu ke [0, 1]. Latihan: Uji apakah g(x) = cos(x)/x dapat diperluas kontinu dari (0, 1) ke [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi titik diskontinuitas loncat atau dapat dihapus dari kalkulus tidak dibahas ulang secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Penegas batas yang menutup Bab 12 secara kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap fungsi terbatas dan kontinu pada (0, 1) pasti memiliki perluasan kontinu ke [0, 1] (terbantahkan oleh sin(1/x)).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Ruang Fungsi Kontinu dan Konvergensi Seragam dalam Kelengkapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas pembahasan C([a, b]) dari Bab 4.D ke ruang fungsi kontinu terbatas C_b(X) pada sembarang ruang metrik X, membahas sifat konvergensi seragam, uji-M Weierstrass, dan kasus ruang C¹([a, b]) yang lengkap di bawah norma yang tepat.</p>

  <details>
  <summary><h3>A. Kelengkapan ruang fungsi kontinu terbatas C_b(X)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa untuk sembarang ruang metrik (X, d), ruang C_b(X) lengkap di bawah metrik supremum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan bukti kelengkapan B(X) (Bab 4.C) dan ketertutupan C_b(X) di dalam B(X).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi C_b(X) = {f: X → ℝ : f kontinu dan terbatas} (Munkres, 2000; Carothers, 2000)</li>
    <li>Pembuktian C_b(X) tertutup dalam ruang lengkap B(X)</li>
    <li>Mengapa syarat 'terbatas' tak dapat dibuang pada X tak kompak seperti ℝ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang ruang metrik X, C_b(X) adalah subruang B(X) dengan metrik d∞(f, g) = sup_{x∈X} |f(x) − g(x)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) B(X) lengkap (Bab 4.C); (2) Ambil barisan (fₙ) ⊂ C_b(X) yang konvergen seragam ke f ∈ B(X); (3) Trik ε/3 di titik x₀ ∈ X membuktikan f kontinu di x₀; (4) Maka C_b(X) tertutup di B(X), sehingga lengkap oleh Bab 7.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada X = ℝ, fungsi fₙ(x) = arctan(x) + sin(x)/n semuanya kontinu dan terbatas (|fₙ(x)| ≤ π/2 + 1). Jarak d∞(fₙ, fₘ) ≤ 1/n + 1/m → 0, dan limit seragamnya f(x) = arctan(x) ∈ C_b(ℝ). Jawaban: (C_b(ℝ), d∞) lengkap. Latihan: Tunjukkan bahwa C_0(ℝ) (fungsi kontinu yang menuju 0 saat |x| → ∞) adalah subruang tertutup dan lengkap dari C_b(ℝ).</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang fungsi kontinu tak terbatas C(ℝ) tidak bisa diberi metrik d∞ karena nilainya bisa ∞; ia butuh topologi konvergensi kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Memperumum Bab 4.D tanpa membatasi domain pada interval kompak [a, b].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira d∞(f, g) selalu terdefinisi sebagai bilangan real pada semua fungsi kontinu di ℝ.</p>
  </details>

  <details>
  <summary><h3>B. Konvergensi titik-demi-titik versus seragam dalam sifat Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tajam kriteria Cauchy titik-demi-titik dan kriteria Cauchy seragam pada barisan fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun contoh barisan fungsi kontinu yang Cauchy titik-demi-titik tetapi gagal Cauchy seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan fₙ(t) = tⁿ pada [0, 1] sebagai contoh kanonik</li>
    <li>Hitungan eksplisit d∞(fₙ, f₂ₙ) → 1/4 ≠ 0 (Rudin, 1976)</li>
    <li>Penjelasan mengapa kelengkapan ruang fungsi menuntut konvergensi seragam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan (fₙ) Cauchy titik-demi-titik jika ∀t, ∀ε lebih dari 0, ∃N(t, ε). Ia Cauchy seragam jika ∃N(ε) yang tidak bergantung pada t.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti gagal Cauchy seragam: cari barisan titik tₙ ∈ [a, b] dan pasangan indeks (n, m) besar sehingga |fₙ(tₙ) − fₘ(tₙ)| ≥ c lebih dari 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C([0, 1]), tinjau fₙ(t) = tⁿ. Untuk tiap t ∈ [0, 1], fₙ(t) konvergen ke f(t) = 0 (t kurang dari 1) dan 1 (t = 1), sehingga Cauchy titik-demi-titik. Namun untuk tₙ = (1/2)^{1/n} ∈ (0, 1), berlaku |fₙ(tₙ) − f_{2n}(tₙ)| = |1/2 − 1/4| = 1/4 untuk semua n. Jawaban: (tⁿ) tidak Cauchy dalam d∞. Latihan: Tunjukkan bahwa gₙ(t) = t²/(t² + (1/n)) pada [0, 1] konvergen titik-demi-titik ke fungsi tak kontinu dan hitung sup |gₙ − g_{2n}|.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Dini (konvergensi monoton ke fungsi kontinu di ruang kompak menjadi seragam) hanya disinggung sebagai bacaan tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas kembali mengapa 'metrik yang tepat' adalah kunci kelengkapan ruang fungsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap konvergensi titik-demi-titik ke suatu fungsi kontinu sudah menjamin konvergensi di C([a, b]).</p>
  </details>

  <details>
  <summary><h3>C. Uji-M Weierstrass sebagai kriteria Cauchy seragam pada deret fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan Uji-M Weierstrass langsung dari kelengkapan C_b(X) dan kriteria deret jarak (Bab 2.E).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan konvergensi seragam dan kekontinuan jumlah deret fungsi tanpa menghitung rumus tertutupnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Uji-M Weierstrass: |u_k(x)| ≤ M_k dan ∑ M_k kurang dari ∞</li>
    <li>Pembuktian barisan jumlah parsial Sₙ(x) = ∑_{k=1}ⁿ u_k(x) Cauchy di d∞</li>
    <li>Contoh deret klasik yang mendefinisikan fungsi kontinu baru (Rudin, 1976)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika u_k ∈ C_b(X) memenuhi d∞(u_k, 0) ≤ M_k untuk setiap k ∈ ℕ dan ∑_{k=1}^∞ M_k kurang dari ∞, maka deret ∑_{k=1}^∞ u_k konvergen seragam di C_b(X).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Untuk m lebih dari n, d∞(Sₙ, Sₘ) = sup |∑_{k=n+1}^m u_k(x)| ≤ ∑_{k=n+1}^m M_k; (2) Karena ∑ M_k konvergen, ekor deret menuju 0 sehingga (Sₙ) Cauchy di C_b(X); (3) Karena C_b(X) lengkap, Sₙ → S ∈ C_b(X).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tinjau deret fungsi S(t) = ∑_{k=1}^∞ cos(k²t) / k² pada X = ℝ. Diperoleh |u_k(t)| ≤ 1/k² = M_k, dan ∑_{k=1}^∞ 1/k² = π²/6 kurang dari ∞. Untuk N = 100, galat ekor memenuhi d∞(S₁₀₀, S) ≤ ∑_{k=101}^∞ 1/k² ≤ 1/100 = 0,01. Jawaban: deret konvergen seragam ke fungsi kontinu terbatas di ℝ. Latihan: Terapkan Uji-M Weierstrass pada deret ∑_{k=0}^∞ tᵏ / 2ᵏ di interval [−1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan ketidakterdiferensialan fungsi Weierstrass secara penuh di sini (hanya contoh aplikasi Uji-M).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi paling produktif dari Bab 2.E dan Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Uji-M Weierstrass untuk deret yang tidak mutlak konvergen (misal deret selang-seling).</p>
  </details>

  <details>
  <summary><h3>D. Kelengkapan ruang C¹([a, b]) dengan norma/metrik C¹</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika metrik pada C¹([a, b]) diperkuat untuk mengontrol fungsi sekaligus turunannya, maka C¹([a, b]) menjadi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan kelengkapan C([a, b]) untuk (fₙ) dan (fₙ′) bersama Teorema Dasar Kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik d_{C¹}(f, g) = d∞(f, g) + d∞(f′, g′) (Kreyszig, 1978)</li>
    <li>Bukti f′ = g (limit seragam turunan adalah turunan dari limit seragam)</li>
    <li>Kontras langsung terhadap kegagalan C¹([0, 1]) di bawah d∞ pada Bab 5.E</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada C¹([a, b]), definisikan d_{C¹}(f, g) = max_{t∈[a,b]} |f(t) − g(t)| + max_{t∈[a,b]} |f′(t) − g′(t)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Jika (fₙ) Cauchy di d_{C¹}, maka (fₙ) Cauchy di d∞ dan (fₙ′) Cauchy di d∞; (2) Karena C([a, b]) lengkap, ∃f, g ∈ C([a, b]) dengan fₙ → f dan fₙ′ → g seragam; (3) Berdasarkan Teorema Dasar Kalkulus, fₙ(t) − fₙ(a) = ∫_a^t fₙ′(s) ds; (4) Ambil limit seragam n → ∞ sehingga f(t) − f(a) = ∫_a^t g(s) ds; (5) Jadi f terdiferensialkan kontinu dengan f′ = g, sehingga f ∈ C¹([a, b]) dan d_{C¹}(fₙ, f) → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada C¹([0, 1]), tinjau fₙ(t) = eᵗ + t²/n. Diperoleh fₙ′(t) = eᵗ + 2t/n. Jarak d_{C¹}(fₙ, eᵗ) = 1/n + 2/n = 3/n → 0. Limitnya adalah eᵗ ∈ C¹([0, 1]). Jawaban: (C¹([0, 1]), d_{C¹}) lengkap. Latihan: Tunjukkan bahwa d_{C¹} juga setara bi-Lipschitz dengan max(d∞(f, g), d∞(f′, g′)).</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang Sobolev H¹ dan turunan lemah tidak masuk cakupan ruang metrik dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan tanda tanya dari Bab 5.E sekaligus mendemonstrasikan prinsip 'perkuat metrik untuk menutup celah'.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan fₙ → f dan fₙ′ → g tanpa memakai integral/teorema turunan untuk memastikan f′ = g.</p>
  </details>

  <details>
  <summary><h3>E. Ruang fungsi Lipschitz Lip([a, b]) dan sifat kelengkapannya</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ruang fungsi Lipschitz terbatas dengan metrik komposit dan membuktikan kelengkapannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan ketertutupan limit seragam konstanta Lipschitz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi konstanta Lipschitz seminaorm [f]_{Lip} = sup_{x≠y} |f(x) − f(y)| / |x − y|</li>
    <li>Metrik d_{Lip}(f, g) = d∞(f, g) + [f − g]_{Lip}</li>
    <li>Kestabilan batas Lipschitz di bawah limit titik-demi-titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f ∈ Lip([a, b]), definisikan |f|_{Lip} = sup_{x≠y} |f(x) − f(y)| / |x − y|. Metrik penuhnya d_{Lip}(f, g) = d∞(f, g) + |f − g|_{Lip} (Rudin, 1976).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti: (1) Ambil (fₙ) Cauchy di d_{Lip}, maka (fₙ) Cauchy di d∞ sehingga fₙ → f seragam; (2) Untuk tiap x ≠ y dan m, n ≥ N, |((fₙ(x)−fₘ(x)) − (fₙ(y)−fₘ(y)))/(x−y)| kurang dari ε; (3) Ambil m → ∞ sehingga |fₙ − f|_{Lip} ≤ ε; (4) Dengan ketaksamaan segitiga seminorma, f ∈ Lip([a, b]) dan d_{Lip}(fₙ, f) → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada [0, 1], misalkan fₙ(t) = (1 + 1/n)t. Maka fₙ(t) − fₘ(t) = (1/n − 1/m)t, sehingga d∞(fₙ, fₘ) = |1/n − 1/m| dan |fₙ − fₘ|_{Lip} = |1/n − 1/m|. Total d_{Lip}(fₙ, fₘ) = 2|1/n − 1/m| → 0 menuju f(t) = t ∈ Lip([0, 1]). Jawaban: Lip([0, 1]) lengkap di bawah d_{Lip}. Latihan: Tunjukkan bahwa himpunan {f ∈ C([0,1]) : |f|_{Lip} ≤ 3} tertutup di (C([0,1]), d∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Hölder C^{0,α} secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menambah variasi ruang fungsi lengkap non-klasik sebelum kajian kasus Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa |f|_{Lip} sendiri tidak boleh dipakai sebagai metrik karena |f − g|_{Lip} = 0 hanya berarti f − g konstan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Ilustrasi Penyempurnaan: Ruang Bilangan p-Adik dan Ruang L¹</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperlihatkan keajaiban teori penyempurnaan: satu ruang asal yang sama (ℚ atau C([a, b])) bila diberi metrik berbeda akan menghasilkan penyempurnaan yang sama sekali berbeda — ℚ_p alih-alih ℝ, dan L¹([a, b]) alih-alih C([a, b]).</p>

  <details>
  <summary><h3>A. Nilai mutlak p-adik pada ℚ dan ketaksamaan ultrametrik</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan metrik p-adik d_p pada ℚ untuk bilangan prima p dan membuktikan ketaksamaan segitiga kuat (ultrametrik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak p-adik antara dua bilangan rasional dari faktorisasi prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi valuasi v_p(r) dan nilai mutlak |r|_p = p^{−v_p(r)}</li>
    <li>Ketaksamaan ultrametrik: |x + y|_p ≤ max(|x|_p, |y|_p)</li>
    <li>Ciri unik: setiap segitiga di (ℚ, d_p) adalah sama kaki</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk prima p dan r ∈ ℚ \ {0}, tulis r = p^k · (a/b) dengan k ∈ ℤ serta p ∤ a dan p ∤ b. Definisikan |r|_p = p^{−k} dan |0|_p = 0, serta metrik d_p(x, y) = |x − y|_p (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung jarak: (1) Hitung selisih r = x − y sebagai pecahan tereduksi; (2) Keluarkan pangkat tertinggi p^k dari pembilang (positif) atau penyebut (negatif); (3) Nilai jaraknya adalah p^{−k}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada p = 5, hitung d₅(1, 26). Selisihnya 26 − 1 = 25 = 5², maka v₅(25) = 2 dan d₅(1, 26) = 5⁻² = 1/25 = 0,04! Sementara d₅(1, 2) = |−1|₅ = 5⁰ = 1. Jawaban: di metrik 5-adik, 26 jauh lebih dekat ke 1 daripada 2 ke 1. Latihan: Hitung d₃(7, 34) dan d₃(1/9, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori bilangan aljabar lanjut di atas ℚ_p tidak masuk cakupan; di sini hanya fokus sebagai ilustrasi metrik non-Archimedean.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan contoh paling dramatis dari klaim Bab 1.C bahwa metrik menentukan geometri dan kelengkapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa semakin besar |x − y| secara Euclidean, semakin besar pula d_p(x, y).</p>
  </details>

  <details>
  <summary><h3>B. Barisan Cauchy p-adik dan kriteria suku menuju nol</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keunikan ultrametrik: sebuah barisan (xₙ) bersifat Cauchy di d_p jika dan hanya jika d_p(xₙ, xₙ₊₁) → 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan ketaksamaan segitiga kuat untuk menyederhanakan uji Cauchy menjadi satu langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti cepat: d_p(xₙ, xₘ) ≤ max_{n≤k≤m−1} d_p(x_k, x_{k+1})</li>
    <li>Konsekuensi bahwa deret ∑ aₙ di ℚ_p konvergen ⇔ |aₙ|_p → 0</li>
    <li>Contoh barisan Cauchy 5-adik: 1 + 5 + 5² + … + 5ⁿ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang ultrametrik, d(x, z) ≤ max(d(x, y), d(y, z)). Untuk m lebih dari n, d(xₙ, xₘ) ≤ max{d(xₙ, xₙ₊₁), …, d(x_{m−1}, xₘ)} (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji Cauchy ultrametrik: cukup periksa lim_{n→∞} d_p(xₙ, xₙ₊₁) = 0; tidak perlu membandingkan dua indeks jauh m dan n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada p = 5, tinjau barisan jumlah parsial sₙ = ∑_{k=0}ⁿ 5ᵏ = (5^{n+1} − 1)/4. Selisih berurutan d₅(sₙ, s_{n+1}) = |5^{n+1}|₅ = 5^{−(n+1)} → 0. Barisan ini Cauchy 5-adik dan menuju −1/4 karena sₙ − (−1/4) = 5^{n+1}/4 sehingga d₅(sₙ, −1/4) = 5^{−(n+1)} → 0! Jawaban: ∑_{k=0}^∞ 5ᵏ = −1/4 di (ℚ, d₅). Latihan: Buktikan bahwa barisan tₙ = ∑_{k=0}ⁿ 2ᵏ Cauchy di d₂ dan tentukan limit rasionalnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Ingat bahwa uji d(xₙ, xₙ₊₁) → 0 ini HANYA sah di ruang ultrametrik, tidak sah di metrik Euclidean ℝ!</p>
  <h4>Keterkaitan</h4>
  <p>Kontras tajam terhadap Bab 2.A (di mana deret harmonik menggagalkan d(xₙ, xₙ₊₁) → 0 di ℝ).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus 'Cauchy ⇔ d(xₙ, xₙ₊₁) → 0' pada ruang Euclidean biasa karena terbawa sifat ultrametrik.</p>
  </details>

  <details>
  <summary><h3>C. Ketak-lengkapan (ℚ, d_p) dan definisi ℚ_p sebagai penyempurnaan</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa (ℚ, d_p) tidak lengkap dan penyempurnaan abstraknya (Bab 11) menghasilkan lapangan bilangan p-adik ℚ_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan bilangan p-adik dengan ekspansi deret pangkat p ke arah tak hingga positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan p-adik yang divergen di ℚ (contoh solusi x² = −1 pada p = 5)</li>
    <li>Penggabungan teori penyempurnaan Bab 11 pada (ℚ, d_p) → ℚ_p</li>
    <li>Perbandingan langsung: (ℚ, d_∞)̂ = ℝ sedangkan (ℚ, d_p)̂ = ℚ_p</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyempurnaan dari ruang metrik (ℚ, d_p) adalah ruang bilangan p-adik (ℚ_p, |·|_p). Setiap elemen tak nolnya dapat ditulis tunggal sebagai deret ∑_{k=m}^∞ c_k p^k dengan c_k ∈ {0, 1, …, p − 1} dan c_m ≠ 0 (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh konstruksi Hensel (ilustrasi 5-adik): cari xₙ ∈ ℤ dengan xₙ² ≡ −1 (mod 5ⁿ). Dimulai dari x₁ = 2 (2² = 4 ≡ −1 mod 5), langkah berikutnya x₂ = 7 (49 ≡ −1 mod 25), x₃ = 57 (3249 ≡ −1 mod 125). Karena x_{n+1} − xₙ habis dibagi 5ⁿ, d₅(xₙ, x_{n+1}) ≤ 5⁻ⁿ → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga suku pertama x₁ = 2, x₂ = 7, x₃ = 57 memenuhi d₅(x₁, x₂) = |5|₅ = 1/5 dan d₅(x₂, x₃) = |50|₅ = 1/25. Limitnya i di ℚ₅ bukan bilangan rasional (karena tidak ada rasional yang kuadratnya −1). Jawaban: (ℚ, d₅) tak lengkap dan i ∈ ℚ₅. Latihan: Tunjukkan bahwa d₅(57², −1) = 1/125.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian lemma Hensel penuh berada di luar cakupan Topologi; cukup disajikan sebagai bukti ketak-lengkapan (ℚ, d₅).</p>
  <h4>Keterkaitan</h4>
  <p>Menghidupkan kembali Teorema Eksistensi Penyempurnaan Bab 11 pada kasus bilangan yang non-trivial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka ℚ memiliki hanya satu penyempurnaan alami (yaitu ℝ).</p>
  </details>

  <details>
  <summary><h3>D. Penyempurnaan (C([a, b]), d₁) menuju ruang fungsi L¹([a, b])</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bahwa ruang Lebesgue L¹([a, b]) adalah penyempurnaan abstrak dari (C([a, b]), d₁).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi makna elemen baru kelas ekuivalensi barisan Cauchy fungsi kontinu di metrik integral.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekoleksi ketak-lengkapan (C([a, b]), d₁) dari Bab 5.C</li>
    <li>Makna relasi ekuivalensi fₙ ~ gₙ ⇔ ∫_a^b |fₙ(t) − gₙ(t)| dt → 0</li>
    <li>Identifikasi kelas ekuivalensi dengan fungsi terintegralkan Lebesgue hingga 'hampir di mana-mana' (Carothers, 2000; Kreyszig, 1978)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>L¹([a, b]) adalah penyempurnaan (C([a, b]), d₁) di mana d₁(f, g) = ∫_a^b |f(t) − g(t)| dt. Dalam penyempurnaan ini, dua fungsi dianggap sama bila berbeda hanya pada himpunan berukuran nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ilustrasi makna: barisan fungsi kontinu fₙ pada [−1, 1] dari Bab 5.C tidak punya limit kontinu, tetapi di L¹([−1, 1]) kelas ekuivalensinya direpresentasikan oleh fungsi tangga H(t) = 0 (t ≤ 0) dan 1 (t lebih dari 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada [0, 1], misalkan g(t) = 0 di seluruh [0, 1] kecuali g(1/2) = 100. Jarak integralnya terhadap fungsi nol z(t) ≡ 0 adalah ∫_0^1 |g(t) − 0| dt = 0. Oleh karena itu dalam ruang hasil penyempurnaan L¹([0, 1]), keduanya berada pada kelas ekuivalensi yang sama [g] = [z]. Jawaban: d₁([g], [z]) = 0. Latihan: Jelaskan mengapa fungsi tangga H pada [−1, 1] memiliki nilai d₁(fₙ, H) = 1/(2n) → 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi ukuran Lebesgue dan Teorema Konvergensi Terdominasi merupakan cakupan Analisis Real lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan tanda tanya dari Bab 5.C melalui mesin penyempurnaan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap titik dalam penyempurnaan L¹([a, b]) adalah sebuah fungsi tunggal di setiap titik t (faktanya ia adalah kelas ekuivalensi).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan tiga penyempurnaan: C([a,b]) vs L¹([a,b]) vs L²([a,b])</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil penyempurnaan ruang fungsi C([a, b]) ketika diberi tiga metrik berbeda: d∞, d₁, dan d₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ketajaman batas jarak antar-metrik pada ruang yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan Cauchy–Schwarz: d₁ ≤ √(b − a) · d₂ ≤ (b − a) · d∞</li>
    <li>Perbandingan kelonggaran kelas limit: C([a, b]) ⊂ L²([a, b]) ⊂ L¹([a, b])</li>
    <li>Ilustrasi bahwa metrik lebih kuat menghasilkan penyempurnaan lebih kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada C([a, b]), definisikan d∞(f, g) = sup|f − g|, d₂(f, g) = (∫_a^b |f − g|² dt)^{1/2}, dan d₁(f, g) = ∫_a^b |f − g| dt (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip hierarki metrik: bila d₁ ≤ C · d₂, setiap barisan Cauchy di d₂ pasti Cauchy di d₁, sehingga lebih banyak barisan yang perlu 'ditambal' oleh d₁. Akibatnya ruang hasil penyempurnaan L¹ lebih besar daripada L², dan L² lebih besar daripada C([a, b]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada [0, 1], tinjau fungsi f(t) = t^{−1/2}. Integralnya ∫_0^1 t^{−1/2} dt = 2 kurang dari ∞ sehingga f ∈ L¹([0, 1]). Namun ∫_0^1 (t^{−1/2})² dt = ∫_0^1 t⁻¹ dt = ∞ sehingga f ∉ L²([0, 1]) dan jelas f ∉ C([0, 1]). Jawaban: t^{−1/2} berada di penyempurnaan d₁ tetapi tidak di d₂ maupun d∞. Latihan: Periksa keanggotaan h(t) = t^{−1/3} di C([0, 1]), L²([0, 1]), dan L¹([0, 1]).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan ruang L^p untuk p umum (1 ≤ p ≤ ∞) hanya dicantumkan sebagai konteks perbandingan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kesatuan ide antara Bab 4, Bab 5, dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua metrik pada C([a, b]) menghasilkan ruang fungsi lengkap yang sama besar.</p>
  </details>

  <details>
  <summary><h3>F. Penyempurnaan ruang metrik hingga dan diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan kasus-kasus degenerasi di mana penyempurnaan tidak menambahkan satu titik pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi secara cepat ruang-ruang yang sudah tertutup penuh terhadap barisan Cauchy.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang metrik berhingga (kardinalitas |X| kurang dari ∞)</li>
    <li>Ruang metrik diskrit berapapun kardinalitasnya</li>
    <li>Ruang lengkap secara umum (i(X) = X̂)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang (X, d) bersifat 'sudah sempurna' (self-complete) bila penyematan isometri i: X → X̂ surjektif (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: hitung apakah setiap barisan Cauchy pada X akhirnya konstan atau memiliki limit di X; jika ya, X̂ ≅ X tanpa titik tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk himpunan X = {−5, 0, 7} dengan d(x, y) = |x − y|, jarak positif terkecilnya δ_min = 5. Setiap barisan Cauchy (xₙ) untuk ε = 1 akhirnya konstan, sehingga konvergen di X. Jawaban: X̂ ≅ X (himpunan tambahan R = ∅). Latihan: Buktikan bahwa setiap ruang metrik berhingga pasti lengkap tanpa memakai sifat kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum beralih ke sintesis tabel klasifikasi di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci kembali fakta Bab 4.B dan 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengonstruksi 'celah baru' pada himpunan berhingga karena mengira selalu ada titik limit tambahan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Tabel Perbandingan Ruang dan Status Kelengkapannya</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun rujukan cepat terpadu yang merangkum puluhan pasangan (X, d), status kelengkapan, status kekompakan, saksi barisan Cauchy bila tak lengkap, dan ruang penyempurnaannya.</p>

  <details>
  <summary><h3>A. Tabel ruang bilangan dan subruang ℝⁿ</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan seluruh subruang dasar bilangan real, rasional, irasional, dan Euclidean dalam satu perbandingan sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelengkapan, kekompakan, dan penyempurnaan pada 8 ruang bilangan klasik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ℝ, ℂ, ℤ, ℕ, [a, b] (semua lengkap)</li>
    <li>ℚ, ℝ \ ℚ, (a, b), ℝ \ {0} (semua tak lengkap pada metrik biasa)</li>
    <li>Catatan penting: (ℝ, d_arctan) tak lengkap meski homeomorfik ℝ</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format tabel perbandingan 4 atribut: Ruang (X, d) | Lengkap? | Saksi Cauchy bila tidak | Penyempurnaan X̂ (Sutherland, 2009).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara baca: gunakan kolom 'Saksi Cauchy' sebagai argumen cepat dalam pembuktian atau ujian; gunakan kolom 'X̂' untuk melihat ruang penutup terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris untuk X = ℝ \ {0} dengan d(x, y) = |x − y|: Lengkap? Tidak; Saksi: xₙ = 1/n; Penyempurnaan: ℝ. Baris untuk X = ℤ dengan d biasa: Lengkap? Ya (barisan Cauchy akhirnya konstan); Saksi: tidak ada; Penyempurnaan: ℤ. Jawaban: perbedaan status mudah diverifikasi dari jarak terkecil atau titik batas hilang. Latihan: Lengkapi baris tabel untuk X = (0, ∞) ∩ ℚ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel tidak mencantumkan metrik eksotis selain d biasa, d_arctan, d_std, dan d_p.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 4, 5, 7, 9, dan 14 menjadi alat referensi tunggal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin status 'lengkap' milik ℝ ke subruangnya seperti ℝ \ ℚ atau (0, 1) tanpa memeriksa ketertutupan.</p>
  </details>

  <details>
  <summary><h3>B. Tabel ruang barisan (sequence spaces)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan status kelengkapan ruang barisan c₀₀, c₀, c, ℓ¹, ℓ², ℓ^∞, dan ℝ^ℕ di bawah metrik yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan peran metrik d∞, d₁, d₂, dan metrik produk terhitung D.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang lengkap: ℓ¹, ℓ², ℓ^∞, c₀, c, dan (ℝ^ℕ, D)</li>
    <li>Ruang tak lengkap: c₀₀ pada d₁/d₂/d∞, serta ℓ^∞ pada D</li>
    <li>Penyempurnaan c₀₀ berubah mengikuti metrik yang dipakai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi singkat c = {(ξ_j) : lim_{j→∞} ξ_j ada di ℝ} dan c₀ = {(ξ_j) : lim_{j→∞} ξ_j = 0}, keduanya subruang tertutup ℓ^∞ (Sutherland, 2009).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi cepat: untuk c₀₀ ⊂ X, penyempurnaan di d₁ adalah ℓ¹, di d₂ adalah ℓ², dan di d∞ adalah c₀ (bukan ℓ^∞!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil x⁽ⁿ⁾ = (1, 1/2, …, 1/n, 0, …) ∈ c₀₀. Di d∞ ia menuju x ∈ c₀; di d₂ ia menuju x ∈ ℓ²; namun di d₁ ia TIDAK Cauchy karena deret harmonik divergen (d₁(x⁽ⁿ⁾, x⁽²ⁿ⁾) ≥ 1/2). Jawaban: status Cauchy satu barisan bergantung penuh pada metrik ruang barisan. Latihan: Tentukan apakah (c, d∞) lengkap dan berikan bukti ringkas bahwa c tertutup di ℓ^∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Orlicz atau ruang barisan Lorentz.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum hasil Bab 4.C, 4.E, 5.D, 7.E, dan 8.D–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap c₀₀ rapat di (ℓ^∞, d∞).</p>
  </details>

  <details>
  <summary><h3>C. Tabel ruang fungsi pada [a, b] dan domain tak kompak</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan status kelengkapan C([a, b]), C_b(X), P([a, b]), C¹([a, b]), dan Lip([a, b]) pada metrik d∞, d₁, d₂, d_{C¹}, dan d_{Lip}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan pasangan 'ruang + metrik' mana yang aman dipakai untuk limit analisis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan lengkap: (C([a, b]), d∞), (C_b(X), d∞), (C¹([a, b]), d_{C¹}), (Lip([a, b]), d_{Lip}), (B(A), d∞)</li>
    <li>Pasangan tak lengkap: (C([a, b]), d₁), (C([a, b]), d₂), (P([a, b]), d∞), (C¹([a, b]), d∞)</li>
    <li>Penyempurnaan yang dihasilkan: L¹, L², C([a, b])</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan pasangan ruang-metrik dengan fokus pada alasan kegagalan bila tak lengkap: 'hilang kekontinuan', 'hilang keterdiferensialan', atau 'hilang sifat polinom' (Sutherland, 2009).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur keputusan memilih ruang kerja: bila limit perlu tetap kontinu, pakai d∞; bila limit perlu tetap mulus C¹, pakai d_{C¹}; bila limit boleh terputus tetapi tetap terintegralkan, beralih ke penyempurnaan L¹.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fₙ(t) = √((t − 1/2)² + 1/n²), di (C¹([0, 1]), d∞) ia Cauchy tetapi tak konvergen; di (C([0, 1]), d∞) ia konvergen ke |t − 1/2|; di (C¹([0, 1]), d_{C¹}) ia TIDAK Cauchy karena turunan fₙ′ tidak konvergen seragam. Jawaban: status berubah drastis antar-baris tabel. Latihan: Tentukan pasangan mana di tabel yang cocok untuk menguji konvergensi deret Fourier secara energi kuadrat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang distribusi Schwartz atau ruang Hölder.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil Bab 4.D, 5.C–E, 13, dan 14.D–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap (C([0, 1]), d₂) lengkap karena C([0, 1]) adalah ruang hasil kali dalam.</p>
  </details>

  <details>
  <summary><h3>D. Tabel sifat pelestarian di bawah operasi dan transformasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks 2 dimensi antara operasi/transformasi ruang dan sifat metrik yang dijaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat yang bertahan pada homeomorfisme, homeomorfisme seragam, bi-Lipschitz, dan isometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris operasi: subruang tertutup, terbuka, rapat, irisan, gabungan berhingga, produk berhingga, produk terhitung</li>
    <li>Kolom transformasi: kontinu, kontinu seragam, homeomorfisme, bi-Lipschitz, isometri</li>
    <li>Fokus khusus pada kolom 'Menjaga Lengkap?' dan 'Menjaga Cauchy?'</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks kebenaran Ya/Tidak berdasarkan pembuktian Bab 6–9 dan Bab 12 (Sutherland, 2009).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara pakai: saat membuktikan ruang baru lengkap, periksa apakah ada jalur 'Ya' dari ruang lengkap yang sudah diketahui menuju ruang baru tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil X = (ℝ, d_std) × ℓ². Karena id: (ℝ, |·|) → (ℝ, d_std) adalah homeomorfisme seragam (kolom: Ya menjaga lengkap), faktor pertama lengkap; ℓ² lengkap; produk berhingga menjaga lengkap (baris: Ya). Jawaban: X pasti lengkap. Latihan: Isi status 'Ya/Tidak' untuk gabungan tak hingga terhitung ruang lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Operasi ruang kuosien umum oleh relasi ekuivalensi arbitrer tidak masuk dalam matriks.</p>
  <h4>Keterkaitan</h4>
  <p>Konsolidasi cepat Bab 7, 8, dan 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap peta kontinu bijektif dari ruang lengkap ke ruang lain selalu membuat ruang target lengkap.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa cepat penentuan kelengkapan satu ruang baru</h3></summary>
  <p><strong>Catatan:</strong> Menyusun algoritma 5 langkah praktis saat menghadapi ruang metrik (X, d) yang belum pernah ditemui sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode terpendek dan teraman untuk menentukan status kelengkapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cek jarak terkecil δ_min lebih dari 0 (otomatis diskrit/lengkap)</li>
    <li>Langkah 2: cek kekompakan (otomatis lengkap)</li>
    <li>Langkah 3: cek apakah X subruang tertutup/terbuka dari ruang lengkap yang dikenal</li>
    <li>Langkah 4: uji saksi barisan Cauchy atau buktikan langsung dari definisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan berurut: Diskrit? → Kompak? → Subruang tertutup dari ruang lengkap? → Isometris/bi-Lipschitz ke ruang lengkap? → Bukti langsung / Cari saksi gagal (Sutherland, 2009).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan dari langkah paling murah ke paling mahal: bila gagal membuktikan tertutup, langsung coba bangun barisan di X yang konvergen ke titik batas di luar X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji X = {A ∈ M₂(ℝ) : det(A) = 1} (SL₂(ℝ)) dengan metrik Frobenius. Bukan diskrit dan bukan kompak (matriks [[n, 0], [0, 1/n]] tak terbatas). Namun det: M₂(ℝ) → ℝ kontinu dan {1} tertutup di ℝ, sehingga X = det⁻¹({1}) tertutup di ruang lengkap ℝ⁴. Jawaban: X lengkap (Langkah 3). Latihan: Gunakan pohon keputusan untuk menguji Y = {A ∈ M₂(ℝ) : det(A) ≠ 0} (GL₂(ℝ)).</p>
  <h4>Batas Cakupan</h4>
  <p>Strategi heuristik ini tidak menggantikan bukti formal; tiap cabang tetap harus ditutup dengan argumen tepat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani tabel referensi Bab 15 ke latihan terstruktur Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencoba membuktikan definisi ε–N dari nol padahal himpunan jelas berupa pra-peta tertutup.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum, Miskonsepsi, dan Contoh Tandingan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara khusus kesalahan konseptual dan kesalahan teknis pembuktian yang paling sering muncul ketika mempelajari ruang metrik lengkap dan penyempurnaan, masing-masing disertai contoh tandingan tajam.</p>

  <details>
  <summary><h3>A. Miskonsepsi 1: d(xₙ, xₙ₊₁) → 0 sudah cukup untuk Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kekeliruan paling populer dalam mengenali barisan Cauchy di ruang metrik non-ultrametrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan deret harmonik, √n, dan ln(n) terhadap syarat Cauchy sejati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal kekeliruan: tertukar dengan syarat ruang ultrametrik (Bab 14.B) atau deret geometri</li>
    <li>Tiga contoh tandingan sederhana di ℝ: Hₙ, √n, ln(n)</li>
    <li>Mengapa melompat dari n ke 2n membongkar akumulasi jarak kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi lim_{n→∞} d(xₙ, xₙ₊₁) = 0 adalah syarat PERLU bagi barisan Cauchy, bukan syarat CUKUP (Carothers, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sanggahan: ambil selisih d(xₙ, x_{2n}) atau d(xₙ, x_{4n}) dan tunjukkan batas bawah konstanta positif c lebih dari 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk xₙ = ln(n) di ℝ, d(xₙ, xₙ₊₁) = ln(1 + 1/n) → 0, namun d(xₙ, x_{2n}) = ln(2n) − ln(n) = ln(2) ≈ 0,693 lebih dari 0 untuk setiap n ∈ ℕ. Jawaban: xₙ = ln(n) bukan barisan Cauchy. Latihan: Tunjukkan bahwa yₙ = sin(√n) juga memenuhi |yₙ₊₁ − yₙ| → 0 tetapi tidak bersifat Cauchy di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang kembali bukti ultrametrik Bab 14.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali peringatan pada Bab 2.A dengan kumpulan contoh tandingan baru.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jika suatu barisan bertambah lambat (sublinear), ia pasti akhirnya mengerucut ke suatu titik.</p>
  </details>

  <details>
  <summary><h3>B. Miskonsepsi 2: Lengkap disamakan dengan tertutup atau kompak</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan secara tegas tiga konsep fundamental: tertutup (sifat relatif terhadap ruang induk), lengkap (sifat intrinsik pasangan (X, d)), dan kompak (lebih kuat dari lengkap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan contoh yang membedakan ketiga sifat satu per satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tertutup tapi tak lengkap: ℚ tertutup di dirinya sendiri tetapi tak lengkap</li>
    <li>Lengkap tapi tak kompak: ℝ dan (ℕ, d_disc)</li>
    <li>Kompak ⇒ Lengkap dan Tertutup di ruang induk (Sutherland, 2009)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta kebenaran: Tertutup bergantung pada ruang induk Y ⊃ X; Lengkap bergantung pada metrik d; Kompak tidak bergantung pada ruang induk dan otomatis menjamin keduanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diagnostik: selalu tanyakan 'tertutup di mana?' ketika menyebut sebuah himpunan tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan X = (0, 1) tertutup di ruang induk Y = (0, 1) (karena setiap ruang tertutup di dirinya sendiri!), namun X tidak lengkap dan tidak tertutup di ℝ. Sebaliknya, X = [0, ∞) tertutup di ℝ dan lengkap, tetapi tidak kompak. Jawaban: ketiganya adalah sifat berbeda. Latihan: Beri contoh himpunan yang lengkap dan terbatas di ℓ² tetapi tidak kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian mendalam sifat terbatas total tidak dibahas ulang di luar rujukan Buku 03.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas Bab 4.F dan Bab 7.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kalimat ambigu 'himpunan A tertutup' tanpa menyebut ruang induknya.</p>
  </details>

  <details>
  <summary><h3>C. Miskonsepsi 3: Kelengkapan dianggap sifat topologis</h3></summary>
  <p><strong>Catatan:</strong> Membongkar anggapan salah bahwa ruang homeomorfik pasti memiliki status kelengkapan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menekankan kembali peran metrik seragam versus keterbukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontras homeomorfisme (−1, 1) ≅ ℝ (tak lengkap vs lengkap)</li>
    <li>Kontras (ℝ, |·|) vs (ℝ, d_arctan)</li>
    <li>Pembedaan 'lengkap' versus 'dapat dilengkapkan' (completely metrizable)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang topologis disebut dapat dilengkapkan (completely metrizable) bila terdapat setidaknya SATU metrik kompatibel yang membuatnya lengkap (Carothers, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara menguji argumen kelengkapan: jika sebuah bukti hanya menggunakan kata 'himpunan terbuka' tanpa pernah menyebut 'jarak d(x, y)', 'ε', atau 'kontinu seragam', hampir pasti bukti itu memiliki celah fatal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan irasional ℝ \ ℚ tidak lengkap pada metrik biasa |x − y| (saksi: barisan rasional yang didekati irasional menuju 0). Namun secara topologis ia homeomorfik dengan ruang lengkap ℕ^ℕ sehingga tetap dapat dilengkapkan. Jawaban: 'tak lengkap' adalah sifat metrik tertentu, bukan kutukan topologis. Latihan: Buktikan bahwa (0, 1) dapat diberi metrik kompatibel sehingga menjadi ruang lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Alexandrov hanya dikutip sebagai latar belakang.</p>
  <h4>Keterkaitan</h4>
  <p>Menekankan ulang pelajaran inti Bab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena d₁ dan d₂ menghasilkan barisan konvergen yang sama, maka keduanya juga menghasilkan barisan Cauchy yang sama.</p>
  </details>

  <details>
  <summary><h3>D. Miskonsepsi 4: Kekeliruan kuantifikasi ε–N dan batas limit</h3></summary>
  <p><strong>Catatan:</strong> Mendaftar kesalahan logika klasik dalam penulisan bukti ε–N untuk barisan Cauchy dan ruang fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki empat potongan bukti yang tampak benar tetapi cacat secara formal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan kuantor salah: memilih N bergantung pada t pada konvergensi seragam</li>
    <li>Salah batas ε: menghasilkan 2ε alih-alih ε tanpa penjelasan</li>
    <li>Lupa memverifikasi keanggotaan titik limit di ruang target X (misal batas f ∈ C([a, b]) atau x ∈ ℓ^p)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling sering di bukti ruang lengkap: membuktikan d(xₙ, x*) → 0 untuk suatu kandidat x*, lalu langsung berhenti tanpa membuktikan x* ∈ X (Carothers, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit bukti mandiri: (1) Apakah ε diperkenalkan sebelum N? (2) Apakah N bebas dari m, n, dan t? (3) Apakah batas akhir benar-benar ≤ ε atau kurang dari ε? (4) Apakah keanggotaan limit di X dibuktikan eksplisit?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Potongan bukti cacat pada B([0,1]): 'Misal f(t) = lim fₙ(t). Karena d∞(fₙ, f) ≤ ε, maka B([0,1]) lengkap.' Cacatnya: belum dibuktikan f terbatas (|f(t)| ≤ |f(t) − f_N(t)| + |f_N(t)| ≤ ε + ‖f_N‖∞). Jawaban: wajib tambahkan 1 baris pembuktian keterbatasan f ∈ B([0,1]). Latihan: Temukan cacat kuantor dalam pernyataan '∀N ∃ε lebih dari 0 ∀m, n ≥ N, d(xₙ, xₘ) kurang dari ε'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesalahan khusus pada pembuktian teorema titik tetap Banach (Buku 20).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna sebagai pedoman koreksi saat mengerjakan Bab 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'd(xₙ, x*) kurang dari 2ε' tidak salah karena ε sembarang tanpa menyatakan pembagian ε/2 dari awal.</p>
  </details>

  <details>
  <summary><h3>E. Miskonsepsi 5: Mengacaukan penyempurnaan dengan penutupan sembarang</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kesalahan ketika menganggap sembarang ruang lengkap yang memuat X otomatis adalah penyempurnaan X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji syarat kerapatan dan keunikan pada contoh konkret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan 1: ℝ memuat (0, 1) namun bukan penyempurnaan (0, 1)</li>
    <li>Kesalahan 2: ℓ^∞ memuat c₀₀ namun bukan penyempurnaan c₀₀</li>
    <li>Kesalahan 3: menganggap himpunan penyempurnaan tunggal secara elemen (bukan hingga isometri)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyempurnaan X̂ harus 'minimal': ia tepat adalah cl_Y(X) di dalam sembarang ruang lengkap Y yang memuat X secara isometris (Carothers, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji minimalitas: bila ada titik y ∈ Y yang berjarak lebih dari r lebih dari 0 dari seluruh titik X, maka Y terlalu besar untuk menjadi penyempurnaan X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di dalam Y = ℓ^∞, elemen y = (1, 1, 1, …) memiliki jarak d∞(y, x) ≥ 1 untuk setiap x ∈ c₀₀ (karena x hanya punya berhingga suku tak nol). Jadi c₀₀ tidak rapat di ℓ^∞. Jawaban: penyempurnaan c₀₀ di d∞ adalah c₀, bukan ℓ^∞. Latihan: Tunjukkan bahwa bola B(y, 1/2) di ℓ^∞ kosong dari elemen c₀₀ untuk y = (1, 1, 1, …).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum masuk ke dua bab latihan berjenjang (Bab 17 dan 18).</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci definisi penyempurnaan Bab 10.A dan Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa 'X ⊂ Y dan Y lengkap' lalu langsung mengklaim Y adalah penyempurnaan X.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terstruktur Barisan Cauchy dan Uji Kelengkapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi rangkaian soal terstruktur dari tingkat dasar hingga analitis untuk menguji penguasaan definisi barisan Cauchy, subbarisan, deret jarak, kelengkapan ruang bilangan/barisan/fungsi, dan produk ruang.</p>

  <details>
  <summary><h3>A. Latihan penentuan N pada definisi Cauchy dan penyangkalan</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan eksplisit nilai N(ε) dan konstruksi saksi (n_k, m_k) untuk menyangkal sifat Cauchy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi argumen ketaksamaan menjadi angka konkret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan pecahan rasional dan alternating di ℝ</li>
    <li>Barisan divergen dengan selisih berurutan menuju 0</li>
    <li>Evaluasi batas ketat versus batas longgar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan (xₙ), targetnya adalah menemukan fungsi eksplisit N(ε) sehingga ∀m, n ≥ N(ε) berlaku d(xₙ, xₘ) kurang dari ε, atau konstanta ε₀ lebih dari 0 penyangkal (Rudin, 1976).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi: jika xₙ monoton menuju L, gunakan |xₙ − xₘ| ≤ |x_N − L|; jika berosilasi, gunakan |xₙ − xₘ| ≤ |xₙ − L| + |xₘ − L|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Tentukan N eksplisit untuk xₙ = 3n/(n + 2) di ℝ pada ε = 0,05. Tulis xₙ = 3 − 6/(n + 2). Untuk m, n ≥ N, |xₙ − xₘ| ≤ 6/(N + 2) (karena monoton naik menuju 3). Selesaikan 6/(N + 2) kurang dari 0,05 ⇒ N + 2 lebih dari 120 ⇒ N = 119. Jawaban: N = 119. Latihan: Tentukan N(0,01) untuk yₙ = (2n − 1)/(n + 1) dan buktikan zₙ = cos(nπ/3) bukan barisan Cauchy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan khusus barisan p-adik dipisahkan di Bab 14 dan 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 2.A–C dan 3.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus |xₙ − xₘ| ≤ |xₙ − L| + |xₘ − L| padahal pada barisan monoton cukup satu suku |x_N − L|.</p>
  </details>

  <details>
  <summary><h3>B. Latihan kriteria deret jarak dan diameter ekor</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan ∑ d(xₙ, xₙ₊₁) kurang dari ∞ dan lim diam(Eₙ) = 0 pada barisan rekursif serta ruang metrik abstrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan estimasi ekor geometris untuk barisan iterasi sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan rekursif x_{n+1} = g(xₙ) dengan kontraksi numerik eksplisit</li>
    <li>Perhitungan diameter ekor Eₙ</li>
    <li>Batas galat aproksimasi terhadap limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila d(x_{k+1}, x_{k+2}) ≤ r · d(x_k, x_{k+1}) dengan 0 ≤ r kurang dari 1, maka d(xₙ, xₘ) ≤ (rⁿ / (1 − r)) · d(x₀, x₁) untuk m lebih dari n (Rudin, 1976).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengerjaan: (1) Hitung d(x₀, x₁) dan rasio r; (2) Terapkan rumus batas deret geometri; (3) Selesaikan pertidaksamaan untuk mendapatkan N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Pada suatu ruang metrik lengkap, misalkan d(x₀, x₁) = 4 dan d(x_{k+1}, x_{k+2}) ≤ (1/2) d(x_k, x_{k+1}). Hitung batas atas d(xₙ, x*) terhadap limitnya x* untuk n = 10. Diperoleh d(x₁₀, x*) ≤ ((1/2)¹⁰ / (1 − 1/2)) · 4 = (1/512) · 4 = 1/128 ≈ 0,00781. Jawaban: galat paling besar 1/128. Latihan: Tentukan n terkecil agar d(xₙ, x*) kurang dari 10⁻⁴ untuk d(x₀, x₁) = 1 dan r = 1/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan ini hanya menghitung batas deret Cauchy geometris; tidak mengklaim atau membuktikan teorema titik tetap Banach (Buku 20).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penerapan praktis Bab 2.B dan Bab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 1/(1 − r) saat menjumlahkan ekor deret geometri.</p>
  </details>

  <details>
  <summary><h3>C. Latihan kelengkapan subruang dan pra-peta kontinu</h3></summary>
  <p><strong>Catatan:</strong> Melatih uji cepat kelengkapan menggunakan teorema pewarisan Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali struktur tertutup di dalam ruang lengkap ℝⁿ, ℓ^p, dan C([a, b]).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Subruang aljabar dan bola tertutup/terbuka di ℝⁿ</li>
    <li>Subruang fungsi yang ditentukan syarat batas atau integral</li>
    <li>Subruang barisan yang memenuhi kendala limit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi Bab 7: tanamkan himpunan A ke ruang lengkap induk X; periksa apakah A tertutup di X memakai sifat kontinu atau definisi barisan (Rudin, 1976).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika diduga tak lengkap, cukup bangun satu barisan di A yang limitnya di X melanggar syarat keanggotaan A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Uji kelengkapan S = {f ∈ C([0, 1]) : f(t) ≥ 0 untuk semua t, dan f(0) = 1} di d∞. Tulis S = (⋂_{t∈[0,1]} δ_t⁻¹([0, ∞))) ∩ δ₀⁻¹({1}). Karena tiap fungsional evaluasi δ_t kontinu di d∞, S adalah irisan himpunan tertutup sehingga tertutup di C([0, 1]). Jawaban: (S, d∞) lengkap. Latihan: Uji kelengkapan T = {f ∈ C([0, 1]) : f(t) lebih dari 0 untuk semua t ∈ [0, 1]} di d∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji sifat manifold diferensial atau topologi kuat lainnya.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan seluruh perangkat Bab 7.A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat ketat f(t) lebih dari 0 tetap terjaga di bawah limit seragam (gagal untuk fₙ(t) = t + 1/n → t).</p>
  </details>

  <details>
  <summary><h3>D. Latihan kelengkapan ruang barisan ℓ^p dan c₀</h3></summary>
  <p><strong>Catatan:</strong> Menguji keterampilan membuktikan sifat Cauchy, menentukan limit koordinat, dan memverifikasi keanggotaan limit pada ℓ¹, ℓ², ℓ^∞, dan c₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung norma selisih dan membedakan ruang barisan berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji keanggotaan vektor limit pada ℓ¹, ℓ², dan c₀</li>
    <li>Contoh barisan yang Cauchy di ℓ² tetapi tidak di ℓ¹</li>
    <li>Bukti subruang tertutup w = {(ξ_j) ∈ ℓ^∞ : ξ_{2k} = 0}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk barisan vektor x⁽ⁿ⁾ = (ξ_j⁽ⁿ⁾), selalu selesaikan dalam 3 langkah: Cauchy → kandidat koordinat ξ_j → bukti d(x⁽ⁿ⁾, x) → 0 dan x ∈ ruang (Rudin, 1976).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan laju peluruhan pangkat p: deret ∑ 1/j^α konvergen ⇔ α lebih dari 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Tinjau x⁽ⁿ⁾ = (1, 1/2^{3/4}, …, 1/n^{3/4}, 0, …). Pada ℓ², jumlah kuadrat sukunya adalah ∑ 1/j^{3/2} yang konvergen (3/2 lebih dari 1), sehingga x⁽ⁿ⁾ Cauchy dan konvergen di ℓ². Namun pada ℓ¹, jumlah mutlaknya ∑ 1/j^{3/4} divergen (3/4 ≤ 1), sehingga x⁽ⁿ⁾ TIDAK Cauchy di ℓ¹. Jawaban: Cauchy di ℓ², bukan di ℓ¹. Latihan: Buktikan bahwa ruang c₀ (barisan menuju 0) merupakan subruang tertutup dari (ℓ^∞, d∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dualitas (ℓ¹)* ≅ ℓ^∞.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 4.C, 4.E, dan 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah deret ‖x‖_p^p benar-benar berhingga sebelum mengklaim limitnya berada di ℓ^p.</p>
  </details>

  <details>
  <summary><h3>E. Latihan kelengkapan ruang hasil kali dan ekuivalensi metrik</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan kelengkapan produk Kartesius berhingga/terhitung dan metrik modifikasi pada ℝ atau ruang umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa ekuivalensi bi-Lipschitz, homeomorfisme seragam, dan saksi kegagalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Produk X = [0, 1] × (0, 1) dan Y = ℤ^ℕ</li>
    <li>Metrik modifikasi d(x, y) = |x³ − y³| atau |e^x − e^y| pada ℝ</li>
    <li>Penggunaan metrik terbatas baku d/(1 + d)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk metrik yang diinduksi injeksi φ: X → ℝ yakni d_φ(x, y) = |φ(x) − φ(y)|, ruang (X, d_φ) isometris dengan citra φ(X) ⊂ ℝ, sehingga lengkap ⇔ φ(X) tertutup di ℝ! (Rudin, 1976).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Trik emas d_φ: (1) Hitung citra φ(X) di ℝ; (2) Periksa apakah φ(X) tertutup di ℝ; (3) Simpulkan kelengkapan seketika.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Uji kelengkapan (ℝ, d_φ) untuk d_φ(x, y) = |e^x − e^y|. Pemetaan φ(x) = e^x memetakan ℝ secara isometris ke citra φ(ℝ) = (0, ∞) ⊂ ℝ. Karena (0, ∞) tidak tertutup di ℝ (celah di 0), ruang tak lengkap (saksi xₙ = −n). Jawaban: (ℝ, d_φ) tak lengkap. Latihan: Gunakan trik emas yang sama untuk menguji d_ψ(x, y) = |x³ − y³| pada ℝ (citra ψ(ℝ) = ℝ tertutup!).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk metrik berbentuk |φ(x) − φ(y)| dengan φ: X → ℝ injektif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 8 dan Bab 9 secara kreatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan d_φ(x, y) = |e^x − e^y| lengkap hanya karena x ↦ e^x kontinu dan ℝ lengkap.</p>
  </details>

  <details>
  <summary><h3>F. Latihan barisan fungsi dan uji konvergensi seragam</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembedaan Cauchy seragam versus titik-demi-titik serta aplikasi Uji-M Weierstrass dan norma C¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai supremum selisih dan mengevaluasi ruang limit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi d∞(fₙ, f) lewat turunan atau batas analitik</li>
    <li>Evaluasi deret fungsi trigonometri/pangkat memakai Uji-M</li>
    <li>Evaluasi sifat C¹ pada barisan fungsi halus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mencari supremum |fₙ(t) − f(t)| pada [a, b], tentukan titik kritis melalui turunan pertama dan periksa kedua ujung interval (Rudin, 1976).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada deret ∑ u_k(t), cari konstanta M_k = sup |u_k(t)| yang bebas dari t lalu periksa konvergensi ∑ M_k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Tentukan apakah fₙ(t) = t e^{−nt} konvergen seragam ke 0 pada [0, ∞). Turunan fₙ′(t) = (1 − nt)e^{−nt} = 0 di t = 1/n. Nilai maksimumnya fₙ(1/n) = (1/n)e⁻¹ → 0. Jawaban: konvergen seragam (sehingga Cauchy di C_b([0, ∞))), dengan d∞(fₙ, 0) = 1/(en). Latihan: Gunakan metode titik kritis yang sama untuk menguji gₙ(t) = n t e^{−nt} pada [0, ∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvergensi seragam pada domain kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dengan penguasaan penuh atas Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung batas titik-demi-titik lalu langsung menganggap supremum ikut menuju 0 (gagal pada gₙ(t) = nte^{−nt} karena max = e⁻¹).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Terstruktur Teorema Cantor dan Penyempurnaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan latihan pada pembuktian dan aplikasi Teorema Perpotongan Cantor, konstruksi penyempurnaan kelas ekuivalensi barisan Cauchy, perluasan pemetaan kontinu seragam, dan identifikasi ruang penyempurnaan.</p>

  <details>
  <summary><h3>A. Latihan penerapan dan penyangkalan Teorema Cantor</h3></summary>
  <p><strong>Catatan:</strong> Melatih verifikasi empat syarat Cantor serta identifikasi syarat mana yang dilanggar pada rantai himpunan gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung diameter dan perpotongan rantai tertutup bersarang di ℝ, ℝ², dan ℓ^∞.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai bola tertutup bersarang di ℝ²</li>
    <li>Rantai interval di ℚ dan (0, 1)</li>
    <li>Rantai tertutup terbatas di c₀ dengan diameter tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bola tertutup D(xₙ, rₙ), syarat Cantor terpenuhi jika D(x_{n+1}, r_{n+1}) ⊂ D(xₙ, rₙ) dan rₙ → 0 (karena diam(D(x, r)) ≤ 2r) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Strategi cepat: periksa ketertutupan, tak kosong, inklusi bersarang (d(xₙ, x_{n+1}) + r_{n+1} ≤ rₙ), dan rₙ → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Di ℝ, tinjau Fₙ = [2 − 1/n, 2 + 1/n²]. Setiap Fₙ tertutup tak kosong. Untuk n ≥ 1, 2 − 1/(n+1) ≥ 2 − 1/n dan 2 + 1/(n+1)² ≤ 2 + 1/n², sehingga F_{n+1} ⊂ Fₙ. Diameter diam(Fₙ) = 1/n + 1/n² → 0. Jawaban: ⋂_{n=1}^∞ Fₙ = {2}. Latihan: Di ℝ, buktikan apakah Gₙ = [0, 1/n) memenuhi Cantor dan tentukan ⋂ Gₙ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema perpotongan Cantor pada ruang topologis non-metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kembali seluruh rincian Bab 6.A–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa rₙ → 0 saja sudah cukup tanpa memeriksa apakah D(x_{n+1}, r_{n+1}) benar-benar termuat di dalam D(xₙ, rₙ).</p>
  </details>

  <details>
  <summary><h3>B. Latihan bukti konstruktif kelas ekuivalensi [x] dan d̂</h3></summary>
  <p><strong>Catatan:</strong> Melatih manipulasi aljabar dan limit pada konstruksi penyempurnaan X̂ = C(X)/~.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah dua barisan Cauchy berada dalam kelas yang sama dan menghitung jarak d̂([x], [y]).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji ekuivalensi (xₙ) ~ (yₙ) di (0, 1), ℚ, dan (ℚ, d₅)</li>
    <li>Perhitungan langsung d̂([(xₙ)], [(yₙ)])</li>
    <li>Verifikasi bahwa kelas barisan konstan i(x) tunggal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ingat rumus operasional: [(xₙ)] = [(yₙ)] ⇔ lim_{n→∞} d(xₙ, yₙ) = 0, dan d̂([(xₙ)], [(yₙ)]) = lim_{n→∞} d(xₙ, yₙ) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan limit jarak terlebih dulu di ℝ (atau ℚ_p), lalu tafsirkan apakah nilainya nol (sama kelas) atau positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Di X = (0, 5) dengan d biasa, misalkan xₙ = (n + 1)/(n + 2), yₙ = 1 − 1/n², dan zₙ = 5 − 1/√n. Hitung d̂([x], [y]) dan d̂([x], [z]). Karena lim xₙ = 1 dan lim yₙ = 1, maka d̂([x], [y]) = |1 − 1| = 0 sehingga [x] = [y]. Sedangkan lim zₙ = 5 sehingga d̂([x], [z]) = |1 − 5| = 4. Jawaban: [x] = [y] dan d̂([x], [z]) = 4. Latihan: Hitung d̂([a], [b]) di (ℚ, d₃) untuk aₙ = 1 + 3ⁿ dan bₙ = 1 + 2 · 3ⁿ.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan dilakukan dalam batas metrik biasa dan p-adik sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan langsung definisi Bab 11.A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap (xₙ) ~ (yₙ) hanya bila xₙ = yₙ untuk n cukup besar (terlalu ketat!).</p>
  </details>

  <details>
  <summary><h3>C. Latihan identifikasi ruang penyempurnaan X̂ untuk subruang</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan Bab 7.E dan Bab 12.C untuk menemukan penyempurnaan tanpa harus mengulang konstruksi kuosien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari ruang lengkap induk Y dan menghitung cl_Y(X).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan diskrit tak terbatas dan barisan di ℝ</li>
    <li>Subruang ℝ² seperti cakram terbuka dan irisan kuadran</li>
    <li>Subruang ruang fungsi/barisan seperti polinom genap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ⊂ Y (Y lengkap), maka penyempurnaan X isometris dengan cl_Y(X) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pilih ruang induk lengkap Y yang paling alamiah; (2) Temukan seluruh titik batas yang bisa didekati dari X; (3) Pastikan tidak ada titik berlebih di luar cl_Y(X).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Tentukan penyempurnaan dari X = {m/2ⁿ : m ∈ ℤ, n ∈ ℕ} (bilangan diadik) dengan metrik Euclidean. Himpunan X termuat di ruang lengkap ℝ dan rapat di ℝ (untuk tiap x ∈ ℝ dan n ∈ ℕ, ada m = ⌊2ⁿ x⌋ sehingga |x − m/2ⁿ| kurang dari 1/2ⁿ). Jawaban: penyempurnaan X adalah (ℝ, |·|). Latihan: Tentukan penyempurnaan dari Y = {(x, y) ∈ ℝ² : x² + y² kurang dari 1, y lebih dari 0} dengan metrik d₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan teorema ketunggalan menjamin hasil cl_Y(X) isometris dengan konstruksi kuosien Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 7.E, 10.A, dan 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan garis batas datar y = 0 saat menghitung penutupan setengah cakram terbuka.</p>
  </details>

  <details>
  <summary><h3>D. Latihan perluasan fungsi kontinu seragam ke penyempurnaan</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan Teorema Perluasan Bab 12.A untuk mendefinisikan fungsi di titik batas atau ruang lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa syarat kontinu seragam, menghitung nilai perluasan f̄(x), dan menguji ketunggalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi rasional/trigonometri pada domain berlubang</li>
    <li>Operator pergeseran pada c₀₀ → ℓ²</li>
    <li>Uji ketunggalan dua perluasan yang berhimpit di subruang rapat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus praktis: untuk menghitung f̄(x*) di titik batas x*, cukup ambil satu barisan sederhana xₙ ∈ D dengan xₙ → x* lalu hitung lim_{n→∞} f(xₙ) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib verifikasi terlebih dulu bahwa f kontinu seragam di D (misal lewat batas turunan |f′| ≤ L atau definisi ε–δ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Fungsi f: (0, 2) \ {1} → ℝ diberikan oleh f(x) = (x² − 1)/(x − 1). Untuk x ≠ 1, f(x) = x + 1 yang merupakan 1-Lipschitz sehingga kontinu seragam. Perluasan tunggalnya ke penyempurnaan [0, 2] adalah f̄(x) = x + 1, dengan f̄(0) = 1, f̄(1) = 2, dan f̄(2) = 3. Jawaban: f̄(x) = x + 1 pada [0, 2]. Latihan: Tentukan perluasan tunggal ke ℝ dari f: ℚ → ℝ oleh f(q) = |q|/(1 + |q|) dan buktikan f adalah 1-Lipschitz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan fungsi analitik kompleks (domain di luar metrik real).</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan langsung Bab 12.A–B dan 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung lim_{x→x*} f(x) tanpa memeriksa bahwa f kontinu seragam secara global pada D (bisa gagal di titik batas lain).</p>
  </details>

  <details>
  <summary><h3>E. Latihan konseptual sifat universal dan ketunggalan</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan merangkai argumen abstrak dari sifat universal penyempurnaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan akibat-akibat langsung dari eksistensi dan ketunggalan penyempurnaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti jika X̂ penyempurnaan X dan f: X → Y isometri ke ruang lengkap, maka X̂ isometris ke cl_Y(f(X))</li>
    <li>Bukti penyempurnaan hasil kali: (X × Y)̂ ≅ X̂ × Ŷ</li>
    <li>Refleksi: mengapa X̂̂ ≅ X̂</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema penyempurnaan hasil kali: karena X̂ × Ŷ lengkap (Bab 8.B), i_X × i_Y: X × Y → X̂ × Ŷ adalah isometri (pada d∞), dan i_X(X) × i_Y(Y) rapat di X̂ × Ŷ, maka oleh ketunggalan (X × Y)̂ ≅ X̂ × Ŷ (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pola bukti ketunggalan: jangan membangun isometri dengan tangan jika Anda cukup menunjukkan suatu kandidat ruang memenuhi 3 syarat definisi Bab 10.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh selesai: Buktikan bahwa penyempurnaan dari X × Y dengan metrik d∞ isometris dengan (X̂ × Ŷ, d∞). (1) X̂ × Ŷ lengkap oleh Bab 8.B; (2) d∞((i_X(x₁), i_Y(y₁)), (i_X(x₂), i_Y(y₂))) = max(d_X(x₁, x₂), d_Y(y₁, y₂)) = d∞((x₁, y₁), (x₂, y₂)); (3) Untuk (a, b) ∈ X̂ × Ŷ, pilih xₙ → a dan yₙ → b maka (i_X(xₙ), i_Y(yₙ)) → (a, b). Jawaban: terbukti (X × Y)̂ ≅ X̂ × Ŷ. Latihan: Buktikan bahwa penyempurnaan dari (X̂, d̂) isometris dengan (X̂, d̂) sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti untuk produk terhitung dapat dijadikan pengayaan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan menghubungkan seluruh konstruksi abstrak ke kajian kasus akhir Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan (X × Y)̂ ≅ X̂ × Ŷ lewat manipulasi kelas ekuivalensi panjang padahal definisi universal menyelesaikannya dalam 4 baris.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Penyempurnaan Ruang Fungsi dan Jembatan Analisis</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan kajian kasus terpadu yang menunjukkan bagaimana seluruh teori buku — barisan Cauchy, kelengkapan, metrik sup vs integral, penyempurnaan, dan perluasan kontinu seragam — bekerja serempak dalam masalah nyata analisis ruang fungsi, sekaligus memetakan jembatan ke buku lanjut.</p>

  <details>
  <summary><h3>A. Kajian kasus 1: Mendekati eᵗ dan fungsi tak mulus di C([0, 1])</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri secara utuh bagaimana P([0, 1]) disempurnakan menjadi C([0, 1]) melalui polinom Bernstein dan Taylor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan laju konvergensi barisan aproksimasi polinom dalam metrik d∞.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan polinom Taylor untuk eᵗ (konvergensi cepat) vs polinom Bernstein untuk |t − 1/2| (konvergensi O(1/√n))</li>
    <li>Mengapa kedua barisan ini Cauchy di (P([0, 1]), d∞) tetapi hanya konvergen di penyempurnaan C([0, 1])</li>
    <li>Perhitungan galat numerik eksplisit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinom Bernstein ke-n dari fungsi f ∈ C([0, 1]) adalah Bₙ(f; t) = ∑_{k=0}ⁿ f(k/n) C(n, k) tᵏ (1 − t)^{n−k} (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Analisis kasus: untuk f(t) = |t − 1/2|, galat terbesar d∞(Bₙ(f), f) terjadi di titik lancip t = 1/2 dengan nilai ≈ 1/√(2πn) → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 4 pada f(t) = |t − 1/2|, nilai f(k/4) adalah 1/2, 1/4, 0, 1/4, 1/2. Di t = 1/2, B₄(f; 1/2) = (1/16)(1·1/2 + 4·1/4 + 6·0 + 4·1/4 + 1·1/2) = 3/16 = 0,1875, sedangkan nilai eksak f(1/2) = 0. Galatnya 0,1875 → 0 saat n → ∞. Jawaban: Bₙ(f) Cauchy di P([0, 1]) dan menuju |t − 1/2| di penyempurnaan C([0, 1]). Latihan: Hitung B₂(f; 1/2) untuk f(t) = |t − 1/2| dan bandingkan dengan B₄(f; 1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian penuh Teorema Weierstrass tidak diulang; kasus ini hanya memakai hasil eksplisit untuk demonstrasi kelengkapan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghidupkan kembali Bab 5.D dan Bab 10.E dalam satu kajian kasus terhitung.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua fungsi kontinu di C([0, 1]) dapat didekati oleh deret Taylornya (gagal untuk fungsi tak terdiferensialkan seperti |t − 1/2|).</p>
  </details>

  <details>
  <summary><h3>B. Kajian kasus 2: Kegagalan C([0, 1]) di d₁ dan jembatan ke L¹</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji kasus pendekatan fungsi tangga dan fungsi diskontinu terisolasi memakai barisan fungsi kontinu di metrik L¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan perilaku d∞ dan d₁ secara berdampingan pada satu barisan fungsi yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Barisan fₙ(t) kontinu potongan-linear mendekati fungsi karakteristik χ_{[1/2, 1]}</li>
    <li>Bukti bahwa d∞(fₙ, f_{2n}) = 1/2 (gagal Cauchy di d∞) tetapi d₁(fₙ, f_{2n}) = 1/(8n) → 0 (Cauchy di d₁)</li>
    <li>Makna praktis penyelesaian numerik dan pengolahan sinyal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan pada [0, 1]: fₙ(t) = 0 untuk t ≤ 1/2 − 1/n, fₙ(t) = n(t − 1/2 + 1/n) untuk 1/2 − 1/n kurang dari t kurang dari 1/2, dan fₙ(t) = 1 untuk t ≥ 1/2 (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan serentak: di metrik sup, tinggi segitiga selalu memuncak di 1/2 pada t = 1/2 − 1/(2n); di metrik integral, luas segitiga menyusut seiring lebar alas 1/n → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung tepat d∞(f₁₀, f₂₀) dan d₁(f₁₀, f₂₀). Pada t = 0,45 = 1/2 − 1/20, f₁₀(0,45) = 0,5 sedangkan f₂₀(0,45) = 0, sehingga d∞(f₁₀, f₂₀) = 0,5. Luas segitiga selisihnya ber-alas 0,1 dan tinggi 0,5, memberi d₁(f₁₀, f₂₀) = (1/2)(0,1)(0,5) = 0,025. Jawaban: barisan tidak Cauchy di d∞ tetapi Cauchy di d₁ menuju χ_{[1/2, 1]} ∈ L¹([0, 1]). Latihan: Hitung nilai eksak d₂(f₁₀, f₂₀) untuk barisan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membangun teori integral Lebesgue penuh di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis Bab 5.C, 14.D, dan 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghakimi suatu barisan sinyal gagal konvergen hanya karena osilasi tajam di satu titik padahal energinya (L¹/L²) menuju nol.</p>
  </details>

  <details>
  <summary><h3>C. Kajian kasus 3: Perluasan integral dan transformasi pada ruang fungsi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alur lengkap: definisi operator sederhana pada P([a, b]) → bukti Lipschitz → perluasan tunggal ke C([a, b]) atau L¹([a, b]).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan Teorema Perluasan Bab 12.D pada operator linear nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Operator integral Volterra (Vf)(t) = ∫_0^t f(s) ds pada P([0, 1]) → C([0, 1])</li>
    <li>Estimasi 1-Lipschitz d∞(Vf, Vg) ≤ d∞(f, g)</li>
    <li>Verifikasi bahwa perluasan V̄ tetap sama dengan rumus integral pada fungsi kontinu umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator V: (P([0, 1]), d∞) → (C([0, 1]), d∞) didefinisikan oleh (Vf)(t) = ∫_0^t f(s) ds (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi: |((Vf)(t) − (Vg)(t))| ≤ ∫_0^t |f(s) − g(s)| ds ≤ t · d∞(f, g) ≤ d∞(f, g), sehingga V adalah 1-Lipschitz. Karena C([0, 1]) lengkap dan P([0, 1]) rapat di C([0, 1]), V meluas tunggal ke V̄.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk f(t) = √t ∈ C([0, 1]) (bukan polinom), nilai eksaknya (V̄f)(t) = (2/3)t^{3/2}. Pada t = 1, (V̄f)(1) = 2/3 ≈ 0,6667. Dengan mengaproksimasi √t secara seragam oleh polinom pₙ, diperoleh lim_{n→∞} ∫_0^1 pₙ(s) ds = 2/3. Jawaban: V̄ adalah operator integral yang sama dengan konstanta Lipschitz L = 1. Latihan: Tunjukkan bahwa operator diferensiasi D(p) = p′ pada (P([0, 1]), d∞) TIDAK kontinu seragam sehingga gagal diperluas ke C([0, 1]) (gunakan pₙ(t) = tⁿ).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat spektral dan kekompakan operator Volterra dibahas pada buku Analisis Fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 12.D–E dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira operator diferensiasi D dapat diperluas ke seluruh C([0, 1]) hanya karena ia linear dan terdefinisi pada subruang rapat P([0, 1]).</p>
  </details>

  <details>
  <summary><h3>D. Kajian kasus 4: Mengapa C¹([0, 1]) menyelamatkan operator diferensiasi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan solusi dari kegagalan operator diferensiasi di Subbab C: mengganti domain dengan ruang lengkap (C¹([0, 1]), d_{C¹}).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konstanta Lipschitz operator D: (C¹([0, 1]), d_{C¹}) → (C([0, 1]), d∞).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi d∞(Df, Dg) = d∞(f′, g′) ≤ d∞(f, g) + d∞(f′, g′) = d_{C¹}(f, g)</li>
    <li>Perbandingan langsung L = ∞ (di d∞) vs L = 1 (di d_{C¹})</li>
    <li>Pelajaran metodologis: pilih metrik sesuai kebutuhan operator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memindahkan domain ke ruang lengkap (C¹([0, 1]), d_{C¹}), operator D(f) = f′ memenuhi d∞(Df, Dg) ≤ 1 · d_{C¹}(f, g) (Kreyszig, 1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) Domain (C¹([0, 1]), d_{C¹}) lengkap (Bab 13.D); (2) Kodomain (C([0, 1]), d∞) lengkap (Bab 4.D); (3) Operator D bersifat 1-Lipschitz; (4) Konsekuensinya bila fₙ → f di C¹ maka fₙ′ → f′ seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada fₙ(t) = (1/n) sin(nt) ∈ C¹([0, 1]), di d∞ berlaku d∞(fₙ, 0) = 1/n → 0, tetapi d∞(Dfₙ, 0) = d∞(cos(nt), 0) = 1 (tidak menuju 0!). Sebaliknya di d_{C¹}, d_{C¹}(fₙ, 0) = 1/n + 1 → 1 ≠ 0, sehingga fₙ tidak dianggap dekat dengan 0. Jawaban: norma C¹ memaksa turunan ikut terkendali sehingga D menjadi 1-Lipschitz. Latihan: Hitung d_{C¹}(gₙ, 0) untuk gₙ(t) = (1/n²) sin(nt) dan tentukan apakah Dgₙ → 0 seragam.</p>
  <h4>Batas Cakupan</h4>
  <p>Ruang Sobolev dan turunan distribusi dibahas di luar cakupan buku Topologi ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 13.D dan kajian kasus Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyalahkan teorema perluasan saat operator D gagal, padahal masalahnya adalah pilihan metrik domain yang terlalu lemah.</p>
  </details>

  <details>
  <summary><h3>E. Jembatan ke Buku 20 (Titik Tetap Kontraktif Banach)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara ringkas bagaimana seluruh fondasi kelengkapan buku ini menjadi syarat wajib pada buku lanjut tentang titik tetap kontraktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan keterkaitan batas cakupan tanpa mengambil alih bukti teorema milik Buku 20.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekoleksi definisi pemetaan kontraktif d(Tx, Ty) ≤ c · d(x, y) dengan 0 ≤ c kurang dari 1 (Banach, 1922)</li>
    <li>Peran eksklusif buku ini: membuktikan barisan iterasi xₙ₊₁ = T(xₙ) bersifat Cauchy (Bab 2.E)</li>
    <li>Mengapa ketiadaan kelengkapan menggugurkan eksistensi titik tetap (contoh T(x) = x/2 pada (0, 1))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang metrik (X, d), T: X → X disebut kontraktif jika ∃c ∈ [0, 1) sehingga d(Tx, Ty) ≤ c · d(x, y) untuk semua x, y ∈ X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kaitan batas: di buku ini kita sudah tahu (Bab 2.E & 17.B) bahwa barisan iterasi xₙ = Tⁿ(x₀) pasti Cauchy. Buku 20 mengambil alih dari titik tersebut untuk membuktikan eksistensi dan ketunggalan titik tetap x* serta aplikasinya pada persamaan diferensial/integral.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh batas: Pada ruang tak lengkap X = (0, 1), pemetaan T(x) = x/2 bersifat kontraktif dengan c = 1/2. Barisan iterasi xₙ = 1/2ⁿ⁺¹ bersifat Cauchy, namun kandidat titik tetapnya x* = 0 ∉ (0, 1). Jawaban: sifat lengkap adalah jembatan mutlak menuju teori Buku 20. Latihan: Tunjukkan bahwa T(x) = x/2 memiliki titik tetap tunggal di penyempurnaan X̂ = [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema titik tetap Banach beserta aplikasinya ke Picard–Lindelöf dan sistem persamaan linear tetap menjadi milik Buku 20, bukan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memenuhi kontrak batas cakupan pada halaman judul buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyertakan bukti penuh eksistensi/ketunggalan titik tetap kontraktif yang seharusnya berada di Buku 20.</p>
  </details>

  <details>
  <summary><h3>F. Peta lanjutan ke Ruang Banach, Hilbert, dan Topologi Umum</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jalur studi berikutnya setelah pembaca menuntaskan seluruh 19 bab Ruang Metrik Lengkap dan Penyempurnaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan bagaimana konsep kelengkapan bercabang ke Analisis Fungsional, Teori Ukuran, dan Topologi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang Banach = ruang bernorma lengkap (Kreyszig, 1978)</li>
    <li>Ruang Hilbert = ruang hasil kali dalam lengkap (ℓ², L²)</li>
    <li>Keterhubungan ke Calculus Buku 39 (kelengkapan ℝ) dan Buku 03 (kekompakan + terbatas total)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keterkaitan lintas bidang: (ℝ, |·|) dari Calculus Buku 39 → Ruang Metrik Lengkap & Penyempurnaan (Buku 04) → Titik Tetap Banach (Buku 20) & Analisis Fungsional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rekomendasi urutan belajar selanjutnya: (1) Gabungkan kelengkapan (Buku 04) dengan terbatas total (Buku 03) untuk memahami karakterisasi penuh kekompakan; (2) Pelajari teorema titik tetap kontraktif (Buku 20); (3) Lanjutkan ke teori operator ruang Banach/Hilbert.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh orientasi: Ruang ℓ² yang kita buktikan lengkap di Bab 4.E otomatis merupakan ruang Hilbert jika dilengkapi hasil kali dalam ⟨x, y⟩ = ∑ ξ_j η_j. Untuk x = (1, 1/2, 0, …) dan y = (1, −1, 0, …), diperoleh ⟨x, y⟩ = 1 − 1/2 = 1/2 dan ‖x‖₂ = √(5/4) = √5/2 ≈ 1,118. Jawaban: struktur ruang metrik lengkap adalah fondasi geometris analisis modern. Latihan: Sebutkan satu alasan mengapa kelengkapan ℝ pada Calculus Buku 39 berbeda pendekatannya (aksioma supremum) dibanding kelengkapan abstrak Buku 04 (barisan Cauchy).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teori ruang Hilbert atau teorema spektral secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Buku 04 secara utuh dan terhubung rapi dengan seri Matematika Stepping-Stone.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selesainya konstruksi penyempurnaan berarti seluruh sifat analisis (seperti kekompakan) sudah otomatis dimiliki ruang hasil.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Banach, S. (1922). Sur les opérations dans les ensembles abstraits et leur application aux équations intégrales. <em>Fundamenta Mathematicae</em>, 3, 133–181. (Dirujuk khusus untuk penegasan batas cakupan ke Buku 20.)</li>
  <li>Carothers, N. L. (2000). <em>Real Analysis</em>. Cambridge University Press. ISBN 978-0-521-49756-5.</li>
  <li>Kreyszig, E. (1978). <em>Introductory Functional Analysis with Applications</em>. John Wiley &amp; Sons. ISBN 978-0-471-50731-8.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall. ISBN 978-0-13-181629-9.</li>
  <li>Rudin, W. (1976). <em>Principles of Mathematical Analysis</em> (3rd ed.). McGraw-Hill. ISBN 978-0-07-054235-8.</li>
  <li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (2nd ed.). Oxford University Press. ISBN 978-0-19-956308-1.</li>
</ul>
