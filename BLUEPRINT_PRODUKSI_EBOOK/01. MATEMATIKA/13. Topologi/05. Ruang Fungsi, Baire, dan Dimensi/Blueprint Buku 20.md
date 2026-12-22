<h1>Pemetaan Kontraktif dan Teorema Titik Tetap</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika — Cabang 13. Topologi — Kelompok 05. Ruang Fungsi, Baire, dan Dimensi — Blueprint Buku 20 (18 bab, 91 subbab).</p>

<p><strong>Batas Cakupan:</strong> teorema titik tetap Banach pada ruang metrik lengkap beserta bukti iterasi dan penerapannya; kelengkapan yang dipakai menjadi milik Buku 04, dan titik tetap topologis — Brouwer, Borsuk-Ulam, Lefschetz — menjadi milik Buku 28 dan Buku 33.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Burden, R. L., &amp; Faires, J. D. (2011). <em>Numerical Analysis</em> (Ed. 9). Brooks/Cole.</li>
<li>Folland, G. B. (1999). <em>Real Analysis: Modern Techniques and Their Applications</em> (Ed. 2). Wiley.</li>
<li>Kreyszig, E. (1978). <em>Introductory Functional Analysis with Applications</em>. Wiley.</li>
<li>Munkres, J. R. (2000). <em>Topology</em> (Ed. 2). Prentice Hall.</li>
<li>Rudin, W. (1976). <em>Principles of Mathematical Analysis</em> (Ed. 3). McGraw-Hill.</li>
<li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (Ed. 2). Oxford University Press.</li>
</ul>

<h2>Daftar Bab Buku 20</h2>

<details>
<summary><h2>Bab 1: Gagasan pemetaan kontraktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gagasan titik tetap T(x) = x dan pemetaan kontraktif yang menyusutkan jarak setiap pasangan titik secara seragam.</p>
  <details>
  <summary><h3>A. Apa itu titik tetap dan mengapa penting</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — A. Apa itu titik tetap dan mengapa penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep titik tetap x* = T(x*) dan kaitannya dengan penyelesaian persamaan f(x) = 0.</p>
  <h4>Poin bahasan</h4><p>Definisi T(x*) = x*; transformasi f(x) = 0 menjadi x = x − c·f(x); makna geometris perpotongan grafik y = T(x) dan y = x.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik x* ∈ X disebut titik tetap dari pemetaan T: X → X jika memenuhi persamaan T(x*) = x* (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengubah persamaan f(x) = 0 menjadi masalah titik tetap, nyatakan x di satu sisi sehingga diperoleh T(x) = x lalu cari perpotongan kurva y = T(x) dengan garis y = x.</p>
  <h4>Contoh &amp; latihan</h4><p>Persamaan cos(x) − x = 0 langsung ekuivalen dengan mencari titik tetap T(x) = cos(x), yang terletak di sekitar x* ≈ 0,7391 radian. Latihan: Ubah persamaan x² − x − 2 = 0 menjadi dua bentuk masalah titik tetap T(x) = x yang berbeda.</p>
  <h4>Batas Cakupan</h4><p>Teori kelengkapan ruang metrik tetap merujuk ke Buku 04.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan penggunaan ruang metrik lengkap C[a, b] dari Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap fungsi T: ℝ → ℝ pasti memiliki titik tetap (contoh gagal: T(x) = x + 1).</p>
  </details>
  <details>
  <summary><h3>B. Definisi pemetaan kontraktif dan faktor kontraksi k</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — B. Definisi pemetaan kontraktif dan faktor kontraksi k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat d(T(x), T(y)) ≤ k·d(x, y) dengan konstanta ketat 0 ≤ k kurang dari 1.</p>
  <h4>Poin bahasan</h4><p>Konstanta k ketat di [0, 1); pemetaan ke dirinya sendiri T(X) ⊆ X; perbedaan dari Lipschitz umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan T: (X, d) → (X, d) disebut kontraktif (contraction) bila terdapat konstanta 0 ≤ k kurang dari 1 sedemikian sehingga d(T(x), T(y)) ≤ k·d(x, y) bagi semua x, y ∈ X (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dua syarat secara bersamaan: (1) peta memetakan ruang ke dirinya sendiri T(X) ⊆ X; (2) faktor penyusutan k seragam di seluruh X dan tegas lebih kecil dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, T(x) = (1/2)x + 3 memenuhi |T(x) − T(y)| = (1/2)|x − y| sehingga kontraktif dengan k = 1/2 dan titik tetap x* = 6. Sebaliknya S(x) = x + 1 memenuhi |S(x) − S(y)| = 1·|x − y| (gagal sebab k = 1!). Latihan: Tentukan faktor kontraksi k untuk T(x) = 0,4·sin(x) + 2 pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Beda dari kontraksi lemah d(T(x), T(y)) kurang dari d(x, y) yang tidak cukup tanpa kekompakan.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung bagi Bab 2 dan Teorema Banach Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerima k = 1 atau hanya syarat ketat |T(x) − T(y)| kurang dari |x − y| sebagai kontraksi Banach.</p>
  </details>
  <details>
  <summary><h3>C. Kontinuitas seragam otomatis dari kontraksi</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — C. Kontinuitas seragam otomatis dari kontraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap pemetaan kontraktif selalu Lipschitz sehingga otomatis kontinu seragam.</p>
  <h4>Poin bahasan</h4><p>Pilihan δ = ε/k (untuk k positif); kasus k = 0 (peta konstan); peran dalam pengambilan limit T(x_n) → T(x*).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pemetaan kontraktif dengan faktor 0 ≤ k kurang dari 1 bersifat kontinu seragam pada seluruh ruang metrik X (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk k positif dan ε positif, tetapkan δ = ε/k; dari d(x, y) kurang dari δ diperoleh d(T(x), T(y)) ≤ k·d(x, y) kurang dari ε. Untuk k = 0, T konstan sehingga sebarang δ bekerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena T(x) = cos(x) pada [0, 1] memenuhi |T&#x27;(x)| = |sin x| ≤ sin(1) ≈ 0,8415, T kontraktif sekaligus kontinu seragam dengan δ = ε / 0,8415. Latihan: Jelaskan mengapa sifat kontinu T mutlak diperlukan saat melewatkan limit pada x_{n+1} = T(x_n).</p>
  <h4>Batas Cakupan</h4><p>Hanya membutuhkan definisi ε–δ ruang metrik.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam pembuktian Teorema Banach Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membagi ε/k tanpa memeriksa kemungkinan k = 0.</p>
  </details>
  <details>
  <summary><h3>D. Intuisi penyusutan jarak melalui peta fotokopi diperkecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — D. Intuisi penyusutan jarak melalui peta fotokopi diperkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan iterasi T(x), T²(x), T³(x) sebagai menyalin peta suatu kota berulang kali dengan skala pengecilan 50% di dalam batas kota asli.</p>
  <h4>Poin bahasan</h4><p>Analogi peta skala k; penyusutan diameter diam(Tⁿ(X)) ≤ kⁿ·diam(X); konvergensi ke satu titik unik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X terbatas dan T kontraktif dengan faktor k, maka diameter citra ke-n menyusut secara geometris: diam(Tⁿ(X)) ≤ kⁿ·diam(X) → 0 (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan pertidaksamaan kontraksi sebanyak n kali berturut-turut untuk melihat bahwa jarak antara dua iterasi dari titik awal berbeda menyusut seperti kⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila diameter kota X adalah 10 km dan peta diperkecil dengan faktor k = 0,5, maka setelah 10 iterasi seluruh bayangan peta muat di dalam diameter 10·(0,5)¹⁰ ≈ 0,0098 km (kurang dari 10 meter!). Latihan: Berapa kali fotokopi skala k = 0,8 diperlukan agar diameter 10 cm menyusut di bawah 1 cm?</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi geometris pembuka.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi galat geometris pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira penyusutan hanya berlaku apabila T memetakan ruang ke sebuah bola kecil sejak langkah pertama.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membedakan kontraksi, isometri, dan ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — E. Latihan membedakan kontraksi, isometri, dan ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji lima fungsi real sederhana pada ℝ atau [0, 1] untuk mengklasifikasikannya sebagai kontraksi, non-ekspansif (k = 1), atau ekspansi.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi tiga kelompok; cek rentang T(X) ⊆ X; contoh f(x) = √(x² + 1) − x.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan non-ekspansif memenuhi d(T(x), T(y)) ≤ d(x, y) (k = 1), sedangkan pemetaan ekspansi melanggar batas tersebut (Burden dan Faires, 2011, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio |T(x) − T(y)| / |x − y| (atau batas atas |T&#x27;(x)|) pada seluruh domain X untuk menentukan nilai k terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: T₁(x) = 1/2·arctan(x) di ℝ → k = 1/2 (kontraksi); T₂(x) = x − 1 di ℝ → k = 1 (isometri, tak ada titik tetap!); T₃(x) = 2x di ℝ → ekspansi (hanya punya titik tetap 0 namun iterasi menjauh). Latihan: Klasifikasikan T₄(x) = x + 1/x pada [1, ∞) dan T₅(x) = cos(x)/2 pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Latihan klasifikasi dasar.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan uji kontraksi ketat Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemetaan yang memiliki satu titik tetap (seperti T₃(x) = 2x) otomatis bersifat kontraktif.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan terhadap Buku 04 dan Buku 28/33</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — F. Batas cakupan terhadap Buku 04 dan Buku 28/33.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan ruang lingkup Teorema Titik Tetap Banach (Buku 20) dari teori kelengkapan dasar (Buku 04) dan titik tetap topologis Brouwer/Lefschetz (Buku 28 &amp; 33).</p>
  <h4>Poin bahasan</h4><p>Buku 20: Banach metrik lengkap + iterasi + galat; Buku 04: kelengkapan; Buku 28/33: Brouwer, Borsuk-Ulam, Lefschetz.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Banach bersifat konstruktif (memberi algoritma iterasi dan laju galat), berbeda dari teorema titik tetap topologis Brouwer yang bersifat eksistensial (Munkres, 2000, Bab 9, §55).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek sifat masalah: bila memakai metrik lengkap dan faktor k kurang dari 1 → Buku 20; bila memakai homotopi atau homologi tanpa metrik → Buku 28 atau Buku 33.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuktikan x = cos(x) pada [0, 1] dengan taksiran galat 10⁻⁶ adalah ranah Buku 20; membuktikan bola Dⁿ selalu punya titik tetap untuk setiap peta kontinu (tanpa faktor k!) adalah ranah Buku 28. Latihan: Klasifikasikan mana yang masuk Buku 20: (a) metode Picard untuk PDB, (b) teorema bola berbulu.</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas cakupan lintas buku tetap tegas.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 1 menautkan Buku 19 → 20.</p>
  <h4>Kesalahan umum</h4><p>Mencampur bukti Brouwer memakai homologi ke dalam pembuktian Banach.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Memeriksa syarat kontraksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun alat kerja utama untuk memverifikasi kedua syarat Banach: invariansi domain T(X) ⊆ X dan ketaksamaan kontraksi dengan 0 ≤ k kurang dari 1.</p>
  <details>
  <summary><h3>A. Verifikasi syarat pertama: invariansi domain T(X) ⊆ X</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — A. Verifikasi syarat pertama: invariansi domain T(X) ⊆ X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara teliti bahwa setiap keluaran T(x) tetap jatuh di dalam himpunan tertutup lengkap X.</p>
  <h4>Poin bahasan</h4><p>Uji monoton; uji titik ekstrem; contoh T([a, b]) ⊆ [a, b].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat invariansi T(X) ⊆ X mutlak diperlukan agar seluruh suku barisan iterasi x_{n+1} = T(x_n) terdefinisi di dalam ruang lengkap X (Burden dan Faires, 2011, Bab 2, Teorema 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada selang tutup [a, b], tentukan min_{[a,b]} T(x) dan max_{[a,b]} T(x) (gunakan kemonotonan atau titik kritis), lalu periksa apakah a ≤ min T dan max T ≤ b.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T(x) = (x² + 2)/4 pada [0, 1]: T naik monoton dengan T(0) = 0,5 dan T(1) = 0,75, sehingga T([0, 1]) = [0,5; 0,75] ⊆ [0, 1]! Latihan: Cek apakah S(x) = (x² + 3)/3 memetakan [0, 1] ke dalam [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Sering terlupakan namun wajib dicek lebih dulu.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak Teorema Banach Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Langsung memeriksa |T&#x27;(x)| kurang dari 1 tanpa mengecek apakah T(x) keluar dari selang [a, b].</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi faktor k melalui Teorema Nilai Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — B. Verifikasi faktor k melalui Teorema Nilai Rata-Rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan batas atas turunan pertama |T&#x27;(x)| ≤ k kurang dari 1 pada selang tertutup [a, b] untuk membuktikan kontraksi.</p>
  <h4>Poin bahasan</h4><p>|T(x) − T(y)| = |T&#x27;(ξ)|·|x − y| ≤ k|x − y|; batas tajam k = max_{[a,b]} |T&#x27;(x)|.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika T terdiferensial pada [a, b] dan terdapat k kurang dari 1 sehingga |T&#x27;(x)| ≤ k untuk semua x ∈ [a, b], maka T pemetaan kontraktif dengan faktor k (Burden dan Faires, 2011, Bab 2, Teorema 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan T(x), cari nilai maksimum mutlak |T&#x27;(x)| pada seluruh [a, b] (cek titik ujung dan titik stasioner T&#x27;&#x27; = 0), lalu verifikasi k tegas kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T(x) = e^{−x} pada [0,5; 1]: T&#x27;(x) = −e^{−x}, nilai maksimum |T&#x27;(x)| terjadi di x = 0,5 yaitu k = e^{−0,5} ≈ 0,6065 kurang dari 1! Latihan: Tentukan faktor kontraksi k terkecil bagi T(x) = cos(x) pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Khusus fungsi satu variabel terdiferensial.</p>
  <h4>Keterkaitan</h4><p>Alat pembuktian paling sering digunakan pada Bab 7 dan 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup menunjukkan |T&#x27;(x)| kurang dari 1 di titik ujung tanpa mengecek titik kritis di tengah selang.</p>
  </details>
  <details>
  <summary><h3>C. Kontraksi pada ruang berdimensi tinggi memakai matriks Jacobian</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — C. Kontraksi pada ruang berdimensi tinggi memakai matriks Jacobian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas uji turunan ke sistem T: ℝⁿ → ℝⁿ dengan memakai norma operator matriks Jacobian ‖J_T(x)‖.</p>
  <h4>Poin bahasan</h4><p>‖T(x) − T(y)‖ ≤ sup ‖J_T(z)‖·‖x − y‖; pilihan norma 1, 2, atau ∞.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan cembung tertutup K ⊆ ℝⁿ, jika ‖J_T(z)‖ ≤ k kurang dari 1 untuk semua z ∈ K pada suatu norma matriks terinduksi, maka T kontraktif pada norma vektor pasangannya (Rudin, 1976, Bab 9, §9.23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung matriks Jacobian J_T(x, y), pilih norma matriks paling mudah dihitung (‖·‖_∞ = maks jumlah baris mutlak, atau ‖·‖_1 = maks jumlah kolom mutlak), lalu pastikan batas atas k kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T(x, y) = (0,3·sin(y) + 1, 0,2·cos(x) − 0,5): J_T = [[0, 0,3cos y], [−0,2sin x, 0]], sehingga ‖J_T‖_∞ ≤ max(0,3; 0,2) = 0,3 kurang dari 1 di seluruh ℝ²! Latihan: Hitung batas atas ‖J_T‖_1 untuk sistem yang sama.</p>
  <h4>Batas Cakupan</h4><p>Jembatan menuju pemakaian sistem persamaan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Sangat efektif untuk menguji kontraksi multivariabel.</p>
  <h4>Kesalahan umum</h4><p>Menguji |∂T_i/∂x_j| kurang dari 1 satu per satu tanpa menjumlahkannya dalam baris atau kolom.</p>
  </details>
  <details>
  <summary><h3>D. Kasus halus: kontraksi lemah d(T(x), T(y)) kurang dari d(x, y) gagal tanpa kompak</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — D. Kasus halus: kontraksi lemah d(T(x), T(y)) kurang dari d(x, y) gagal tanpa kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa mengganti konstanta k kurang dari 1 dengan syarat ketat d(T(x), T(y)) kurang dari d(x, y) tidak lagi menjamin titik tetap di ruang lengkap.</p>
  <h4>Poin bahasan</h4><p>Saksi klasik T(x) = √(x² + 1) pada ℝ atau x + e^{−x} pada [0, ∞); peran k seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan T(x) = x + e^{−x} pada ruang lengkap [0, ∞) memenuhi |T(x) − T(y)| kurang dari |x − y| untuk semua x ≠ y namun tidak memiliki titik tetap (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa T&#x27;(x) = 1 − e^{−x} ∈ [0, 1) (jadi selalu kurang dari 1!), namun sup_{[0,∞)} T&#x27;(x) = 1 sehingga tidak ada k ketat kurang dari 1, dan selesaikan x + e^{−x} = x → e^{−x} = 0 (mustahil!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = x + 1/x untuk x ≥ 1, T&#x27;(x) = 1 − 1/x² kurang dari 1 untuk semua x, namun tidak ada titik tetap sebab 1/x ≠ 0! Latihan: Tunjukkan mengapa bila domain diganti kompak [0, 1], syarat ketat |T(x) − T(y)| kurang dari |x − y| justru menjamin titik tetap unik.</p>
  <h4>Batas Cakupan</h4><p>Memperlihatkan mengapa k ketat lebih kecil dari 1 tidak bisa dilonggarkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi saksi favorit pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu peta memiliki titik tetap hanya karena |T&#x27;(x)| kurang dari 1 di setiap titik pada domain tak terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji invariansi dan k pada selang tertutup</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — E. Latihan menguji invariansi dan k pada selang tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah empat pemetaan T(x) memenuhi kedua syarat kontraksi Banach pada selang [a, b] yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Uji T(x) = 1/(2 + x) di [0, 1]; T(x) = x³/4 di [−1, 1]; T(x) = 2 − x/2 di [0, 2]; T(x) = x² di [0, 0,8].</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu pemetaan dapat gagal kontraktif pada selang lebar namun menjadi kontraktif ketika domain dipersempit ke selang tertutup di sekitar akar (Burden dan Faires, 2011, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap fungsi: (1) cari citra T([a, b]) dan cek ⊆ [a, b]; (2) hitung k = max_{[a,b]} |T&#x27;(x)| dan cek k kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = x² di [0; 0,8]: T([0; 0,8]) = [0; 0,64] ⊆ [0; 0,8], namun max |2x| = 1,6 ≥ 1 → gagal kontraktif! Jika dipersempit ke [0; 0,4], maka T([0; 0,4]) ⊆ [0; 0,4] dan k = 0,8 kurang dari 1 → kontraktif! Latihan: Uji T(x) = 1/(2 + x) pada [0, 1] dan hitung faktor k.</p>
  <h4>Batas Cakupan</h4><p>Latihan keterampilan inti Bab 2.</p>
  <h4>Keterkaitan</h4><p>Siap masuk pembuktian penuh Teorema Banach di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira T(x) = x² gagal memiliki titik tetap 0 pada [0; 0,8] hanya karena gagal menjadi kontraksi di sana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teorema titik tetap Banach</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pernyataan lengkap dan pembuktian penuh Teorema Titik Tetap Banach melalui barisan Cauchy iterasi Picard serta taksiran galatnya.</p>
  <details>
  <summary><h3>A. Pernyataan resmi Teorema Titik Tetap Banach</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — A. Pernyataan resmi Teorema Titik Tetap Banach.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan secara utuh ketiga hipotesis dan keempat kesimpulan operasional Teorema Titik Tetap Banach.</p>
  <h4>Poin bahasan</h4><p>Hipotesis: (X, d) lengkap tak kosong, T: X → X kontraktif (0 ≤ k kurang dari 1); kesimpulan: eksistensi, ketunggalan, konvergensi, dan batas galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Titik Tetap Banach: Jika (X, d) ruang metrik lengkap tak kosong dan T: X → X pemetaan kontraktif dengan faktor 0 ≤ k kurang dari 1, maka T memiliki tepat satu titik tetap x* ∈ X, dan iterasi x_{n+1} = T(x_n) konvergen ke x* dari sembarang x₀ ∈ X (Kreyszig, 1978, Bab 5, Teorema 5.1-2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa empat syarat sekaligus sebelum mengutip Banach: (1) X ≠ ∅; (2) X lengkap (atau subruang tertutup ruang lengkap); (3) T(X) ⊆ X; (4) d(T(x), T(y)) ≤ k·d(x, y) dengan k kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = ℝ lengkap dan T(x) = 0,5·x + 2 (k = 0,5), Banach langsung menjamin titik tetap unik x* = 4 dan konvergensi dari tebakan awal berapa pun seperti x₀ = −1000! Latihan: Sebutkan hipotesis mana yang gagal pada T(x) = x/2 bila ruangnya adalah X = (0, 1] (perhatikan 0 ∉ X!).</p>
  <h4>Batas Cakupan</h4><p>Teorema sentral seluruh Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 1–2 dengan Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa X tidak boleh kosong dan wajib lengkap (tertutup di ruang lengkap).</p>
  </details>
  <details>
  <summary><h3>B. Bukti langkah 1: membangun barisan iterasi yang Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — B. Bukti langkah 1: membangun barisan iterasi yang Cauchy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa untuk sembarang x₀ ∈ X, barisan x_n = Tⁿ(x₀) memenuhi ketaksamaan deret geometri dan bersifat Cauchy.</p>
  <h4>Poin bahasan</h4><p>d(x_{n+1}, x_n) ≤ kⁿ·d(x₁, x₀); ketaksamaan segitiga berantai; rumus k^m/(1 − k)·d(x₁, x₀).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan mengulang sifat kontraksi dan ketaksamaan segitiga untuk n lebih besar dari m, diperoleh d(x_n, x_m) ≤ (k^m / (1 − k))·d(x₁, x₀) → 0 sehingga (x_n) Cauchy (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis d(x_n, x_m) ≤ d(x_n, x_{n−1}) + ... + d(x_{m+1}, x_m) ≤ (k^{n−1} + ... + k^m)·d(x₁, x₀), lalu batas atas oleh deret geometri tak hingga k^m/(1 − k).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila k = 0,5 dan d(x₁, x₀) = 4, maka untuk semua n ≥ 10 dan m ≥ 10 berlaku d(x_n, x_m) ≤ ((0,5)¹⁰ / 0,5)·4 = 8·(0,5)¹⁰ ≈ 0,0078! Latihan: Turunkan batas atas d(x_n, x_m) untuk k = 0,2 dan d(x₁, x₀) = 8 pada m = 5.</p>
  <h4>Batas Cakupan</h4><p>Langkah paling teknis namun sangat bersih.</p>
  <h4>Keterkaitan</h4><p>Langsung menghasilkan rumus galat a priori di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat d(x_{n+1}, x_n) → 0 saja sudah membuktikan barisan (x_n) bersifat Cauchy (salah: deret harmonik!).</p>
  </details>
  <details>
  <summary><h3>C. Bukti langkah 2: kelengkapan dan pembuktian T(x*) = x*</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — C. Bukti langkah 2: kelengkapan dan pembuktian T(x*) = x*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kelengkapan X untuk mengambil limit x* = lim x_n lalu memanfaatkan kontinuitas T untuk membuktikan x* titik tetap.</p>
  <h4>Poin bahasan</h4><p>Eksistensi x* dari kelengkapan; T(x*) = T(lim x_n) = lim T(x_n) = lim x_{n+1} = x*.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena (X, d) lengkap, barisan Cauchy (x_n) konvergen ke suatu x* ∈ X; sifat kontinu pemetaan kontraktif T memastikan T(x*) = x* (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil limit di kedua sisi relasi x_{n+1} = T(x_n): sisi kiri menuju x*, sisi kanan menuju T(x*) akibat kontinuitas T, sehingga x* = T(x*).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang tak lengkap X = (0, 1] dengan T(x) = x/2, barisan x_n = 2⁻ⁿ memang Cauchy di (0, 1], namun limitnya 0 berada di luar X sehingga eksistensi gagal! Latihan: Jelaskan mengapa pada subruang tertutup A dari ruang lengkap X, sifat lengkap otomatis diwarisi A.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan peran tak tergantikan dari aksioma kelengkapan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 04 dengan Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena X = ℚ memiliki sifat |x/2 − y/2| = 0,5|x − y|, setiap kontraksi di ℚ punya titik tetap di ℚ (salah untuk √2!).</p>
  </details>
  <details>
  <summary><h3>D. Bukti langkah 3: ketunggalan titik tetap</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — D. Bukti langkah 3: ketunggalan titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan kontradiksi tiga baris bahwa tidak mungkin ada dua titik tetap berbeda x* dan y*.</p>
  <h4>Poin bahasan</h4><p>d(x*, y*) = d(T(x*), T(y*)) ≤ k·d(x*, y*); (1 − k)·d(x*, y*) ≤ 0; kesimpulan x* = y*.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketunggalan titik tetap mengikuti langsung dari ketaksamaan d(x*, y*) ≤ k·d(x*, y*) dengan 0 ≤ k kurang dari 1, memaksa d(x*, y*) = 0 (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Andaikan ada dua titik tetap x* dan y*; tulis d(x*, y*) = d(T(x*), T(y*)) ≤ k·d(x*, y*), pindahkan ke kiri menjadi (1 − k)d(x*, y*) ≤ 0, lalu bagi dengan 1 − k positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika x* = cos(x*) dan y* = cos(y*) di [0, 1] (k ≈ 0,8415), maka |x* − y*| ≤ 0,8415|x* − y*| → 0,1585|x* − y*| ≤ 0 → x* = y*! Latihan: Apakah ketunggalan tetap berlaku bila X tidak lengkap namun kedua titik tetap x*, y* kebetulan ada?</p>
  <h4>Batas Cakupan</h4><p>Bukti ketunggalan tetap sah bahkan di ruang metrik tak lengkap!</p>
  <h4>Keterkaitan</h4><p>Diperdalam lebih lanjut di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa ketunggalan titik tetap memerlukan hipotesis kelengkapan ruang.</p>
  </details>
  <details>
  <summary><h3>E. Varian berguna: teorema kontraksi iterasi T^m</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — E. Varian berguna: teorema kontraksi iterasi T^m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa meskipun T sendiri bukan kontraksi, jika suatu pangkat komposisinya T^m (m ≥ 2) kontraktif, maka T tetap memiliki titik tetap unik!</p>
  <h4>Poin bahasan</h4><p>T^m kontraktif ⇒ titik tetap unik x*; bukti T(x*) = x* memakai ketunggalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika (X, d) lengkap dan ada m ∈ ℕ sedemikian sehingga T^m kontraktif, maka T memiliki tepat satu titik tetap x* ∈ X (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Banach pada T^m untuk memperoleh x* unik dengan T^m(x*) = x*; hitung T^m(T(x*)) = T(T^m(x*)) = T(x*) sehingga T(x*) juga titik tetap T^m → oleh ketunggalan, T(x*) = x*!</p>
  <h4>Contoh &amp; latihan</h4><p>Operator integral Volterra V(f)(x) = ∫_0^x f(t) dt pada C[0, 1] memiliki faktor 1 (bukan kontraksi!), tetapi V²(f) memenuhi faktor 1/2! Jadi V tetap memiliki titik tetap unik (yaitu 0). Latihan: Tunjukkan bahwa untuk T(x) = e^{−x} pada [0, 1], faktor kontraksi T² lebih kecil daripada faktor kontraksi T.</p>
  <h4>Batas Cakupan</h4><p>Perluasan paling penting untuk aplikasi persamaan integral Picard.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menolak menerapkan Banach pada operator Volterra hanya karena langkah pertama T¹ bukan kontraksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Iterasi menuju titik tetap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan Teorema Banach menjadi prosedur hitung konkret (iterasi titik tetap), lengkap dengan pengaruh tebakan awal x₀ dan visualisasi jaring laba-laba.</p>
  <details>
  <summary><h3>A. Algoritma iterasi Picard x_{n+1} = T(x_n)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — A. Algoritma iterasi Picard x_{n+1} = T(x_n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah komputasi berulang yang sederhana untuk menghampiri titik tetap x* dengan presisi yang diinginkan.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi x₀ ∈ X; loop x_{n+1} = T(x_n); kriteria berhenti d(x_{n+1}, x_n) kurang dari τ.</p>
  <h4>Definisi &amp; notasi</h4><p>Iterasi titik tetap membangkitkan barisan x₀, T(x₀), T²(x₀), ... yang pasti konvergen ke titik tetap unik x* dengan kecepatan minimal geometris (Burden dan Faires, 2011, Bab 2, Algoritma 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pilih sembarang x₀ ∈ X. Langkah 2: Hitung x_{n+1} = T(x_n). Langkah 3: Hentikan iterasi ketika perubahan langkah |x_{n+1} − x_n| ≤ ((1 − k)/k)·ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T(x) = cos(x) dari x₀ = 0,5: x₁ = 0,8776, x₂ = 0,6390, x₃ = 0,8027, x₄ = 0,6948, x₅ = 0,7682 — berosilasi menuju x* ≈ 0,7391! Latihan: Hitung 4 iterasi pertama untuk T(x) = 0,5·x + 1 dari x₀ = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi percepatan Aitken/Steffensen secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke taksiran galat kuantitatif di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kriteria berhenti |x_{n+1} − x_n| kurang dari ε langsung tanpa memperhitungkan faktor k/(1 − k) saat k mendekati 1.</p>
  </details>
  <details>
  <summary><h3>B. Mengamati konvergensi monoton vs berosilasi (cobweb)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — B. Mengamati konvergensi monoton vs berosilasi (cobweb).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku iterasi di sekitar x* berdasarkan tanda turunan T&#x27;(x*): positif → monoton; negatif → berosilasi spiral.</p>
  <h4>Poin bahasan</h4><p>Diagram jaring laba-laba (cobweb); T&#x27;(x*) positif (tangga); T&#x27;(x*) negatif (spiral).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada T terdiferensial di sekitar x* dengan |T&#x27;(x*)| kurang dari 1, tanda T&#x27;(x*) positif menghasilkan konvergensi monoton sementara tanda negatif menghasilkan konvergensi berosilasi (Burden dan Faires, 2011, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tanda T&#x27;(x*) (atau T&#x27; pada selang kerja): bila positif gambar tangga monoton menuju (x*, x*); bila negatif gambar spiral persegi menuju (x*, x*).</p>
  <h4>Contoh &amp; latihan</h4><p>T(x) = cos(x) memiliki T&#x27;(0,739) = −sin(0,739) ≈ −0,674 (negatif) sehingga iterasi berosilasi kiri-kanan melewati 0,739; sebaliknya T(x) = (x² + 2)/4 memiliki T&#x27; positif sehingga naik monoton! Latihan: Prediksikan pola (monoton atau berosilasi) untuk T(x) = e^{−x} menuju x* ≈ 0,5671.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi satu dimensi yang memperjelas mekanisme iterasi.</p>
  <h4>Keterkaitan</h4><p>Membantu memahami kriteria berhenti pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira iterasi yang berosilasi naik-turun berarti prosesnya gagal konvergen.</p>
  </details>
  <details>
  <summary><h3>C. Dampak pilihan tebakan awal x₀ terhadap kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — C. Dampak pilihan tebakan awal x₀ terhadap kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa dalam Teorema Banach, tebakan awal x₀ tidak memengaruhi tujuan limit x*, tetapi menentukan jarak awal d(x₁, x₀).</p>
  <h4>Poin bahasan</h4><p>Posisi x₀ di dalam X; jarak d(x₁, x₀) sebagai skala galat awal; konvergensi global.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena faktor kontraksi k bersifat global di X, semua tebakan awal x₀ ∈ X menuju titik tetap unik yang sama dengan batas galat proporsional terhadap d(x₁, x₀) (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua tebakan awal x₀ dan y₀ dengan mengevaluasi langkah pertama d(T(x₀), x₀) vs d(T(y₀), y₀); tebakan dengan langkah pertama lebih kecil menghemat beberapa iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = 0,5·x + 2 (x* = 4): dari x₀ = 3 diperoleh d(x₁, x₀) = 0,5; dari x₀ = 100 diperoleh d(x₁, x₀) = 48 (butuh sekitar 6–7 iterasi lebih banyak untuk ketelitian sama!). Latihan: Hitung selisih jumlah iterasi antara x₀ = 3 dan x₀ = 100 saat k = 0,5.</p>
  <h4>Batas Cakupan</h4><p>Khusus kontraksi global pada seluruh X.</p>
  <h4>Keterkaitan</h4><p>Mengantar Bab 16 (menaksir banyak iterasi).</p>
  <h4>Kesalahan umum</h4><p>Mengira mengubah tebakan awal x₀ pada pemetaan kontraktif global bisa menemukan titik tetap lain.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan konvergensi linear vs kuadratik (Newton)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — D. Perbedaan konvergensi linear vs kuadratik (Newton).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju konvergensi linear Banach (|e_{n+1}| ≈ k|e_n|) dengan metode Newton saat T&#x27;(x*) = 0 (|e_{n+1}| ≈ C|e_n|²).</p>
  <h4>Poin bahasan</h4><p>Kasus istimewa T&#x27;(x*) = 0 (superlinear/kuadratik); metode Heron x_{n+1} = (x_n + a/x_n)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Iterasi Newton g(x) = x − f(x)/f&#x27;(x) merupakan contoh iterasi titik tetap di mana g&#x27;(x*) = 0 sehingga menghasilkan konvergensi kuadratik (Burden dan Faires, 2011, Bab 2, §2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung T&#x27;(x*): bila 0 kurang dari |T&#x27;(x*)| kurang dari 1 maka jumlah digit benar bertambah konstan per iterasi (linear); bila T&#x27;(x*) = 0 maka jumlah digit benar berlipat dua per iterasi (kuadratik).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk akar √2 dengan metode Heron T(x) = 0,5·(x + 2/x): T&#x27;(√2) = 0,5·(1 − 2/2) = 0! Dari x₀ = 1,5 diperoleh x₁ = 1,4167, x₂ = 1,414216 (5 digit benar seketika!). Latihan: Cek apakah T(x) = 0,5·(x + 2/x) bersifat kontraktif pada selang [1, 2].</p>
  <h4>Batas Cakupan</h4><p>Pengenalan hubungan Banach dengan metode Newton.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 7 (pemakaian pada persamaan).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua iterasi titik tetap Banach selalu berjalan lambat linear tanpa memeriksa apakah T&#x27;(x*) = 0.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menjalankan lima iterasi manual dan mengecek tren</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — E. Latihan menjalankan lima iterasi manual dan mengecek tren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan 5 suku pertama barisan iterasi untuk dua persamaan konkret dan memeriksa apakah jarak langkah menyusut dengan rasio ≤ k.</p>
  <h4>Poin bahasan</h4><p>Tabel kolom (n, x_n, T(x_n), |x_{n+1} − x_n|, rasio); uji penyusutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penyusutan langkah |x_{n+1} − x_n| / |x_n − x_{n−1}| selalu dibatasi oleh k dan cenderung mendekati |T&#x27;(x*)| saat n membesar (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 4 kolom (n, x_n, |x_n − x_{n−1}|, rasio) untuk n = 0..5, lalu bandingkan rasio empiris dengan batas teoritis k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = e^{−x} dari x₀ = 0,5: x₁ = 0,6065, x₂ = 0,5452, x₃ = 0,5797, x₄ = 0,5601; selisih menyusut: 0,1065 → 0,0613 → 0,0345 → 0,0196 (rasio ≈ 0,567 ≈ |T&#x27;(x*)|!). Latihan: Buat tabel 4 kolom serupa untuk T(x) = 1/(1 + x) dari x₀ = 1 (menuju rasio emas 0,6180).</p>
  <h4>Batas Cakupan</h4><p>Latihan numerik tangan sederhana.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju rumus galat Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan angka terlalu dini di tengah iterasi (misal 2 desimal) sehingga menutupi rasio penyusutan asli.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Taksiran galat iterasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas secara lengkap tiga rumus taksiran galat Teorema Banach: batas a priori, batas a posteriori, dan batas langsung terhadap x*.</p>
  <details>
  <summary><h3>A. Rumus taksiran galat a priori</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — A. Rumus taksiran galat a priori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan memakai batas galat yang dapat dihitung sebelum iterasi ke-n dijalankan hanya dari k dan d(x₁, x₀).</p>
  <h4>Poin bahasan</h4><p>d(x_n, x*) ≤ (kⁿ / (1 − k))·d(x₁, x₀); fungsi perencana jumlah iterasi n.</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran a priori Teorema Banach menyatakan d(x_n, x*) ≤ (kⁿ / (1 − k))·d(x₁, x₀) untuk setiap n ≥ 0 (Kreyszig, 1978, Bab 5, Teorema 5.1-2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung satu kali d(x₁, x₀) di awal, tentukan nilai k, lalu substitusikan nilai n untuk mengetahui batas atas paling pesimis bagi galat pada iterasi ke-n.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika k = 0,5 dan d(x₁, x₀) = 0,4, maka untuk n = 10 batas a priori adalah ((0,5)¹⁰ / 0,5)·0,4 = 0,8 / 1024 ≈ 7,81 × 10⁻⁴. Latihan: Hitung batas galat a priori pada n = 8 untuk k = 0,4 dan d(x₁, x₀) = 0,6.</p>
  <h4>Batas Cakupan</h4><p>Sangat berguna untuk merancang batas anggaran komputasi.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan di Bab 16 (menaksir banyak iterasi).</p>
  <h4>Kesalahan umum</h4><p>Menulis penyebut sebagai (1 + k) alih-alih (1 − k).</p>
  </details>
  <details>
  <summary><h3>B. Rumus taksiran galat a posteriori</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — B. Rumus taksiran galat a posteriori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai dua iterasi berurutan terakhir (x_n dan x_{n−1}) untuk mendapatkan batas galat yang umumnya jauh lebih tajam daripada a priori.</p>
  <h4>Poin bahasan</h4><p>d(x_n, x*) ≤ (k / (1 − k))·d(x_n, x_{n−1}); kriteria berhenti real-time.</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran a posteriori Teorema Banach menyatakan d(x_n, x*) ≤ (k / (1 − k))·d(x_n, x_{n−1}) untuk setiap n ≥ 1 (Kreyszig, 1978, Bab 5, Teorema 5.1-2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menjalankan iterasi, ukur jarak langkah terakhir d(x_n, x_{n−1}) lalu kalikan dengan pengali k/(1 − k); hentikan iterasi begitu hasil kali tersebut ≤ ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = cos(x) di [0, 1] dengan k = 0,8415, pengali k/(1 − k) ≈ 5,31! Jadi bila |x_n − x_{n−1}| = 10⁻⁴, galat sejati dijamin ≤ 5,31 × 10⁻⁴. Latihan: Berapa pengali k/(1 − k) bila k = 0,95 dan berapa ambang langkah |x_n − x_{n−1}| yang dibutuhkan agar galat sejati ≤ 10⁻³?</p>
  <h4>Batas Cakupan</h4><p>Menjadi dasar kriteria berhenti algoritma numerik.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa k mendekati 1 berbahaya bila mengabaikan pengali k/(1 − k).</p>
  <h4>Kesalahan umum</h4><p>Mengira |x_n − x_{n−1}| ≤ 10⁻³ langsung berarti |x_n − x*| ≤ 10⁻³ saat k = 0,95.</p>
  </details>
  <details>
  <summary><h3>C. Rumus ketiga: batas galat dari jarak awal ke titik tetap</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — C. Rumus ketiga: batas galat dari jarak awal ke titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bentuk sederhana d(x_n, x*) ≤ kⁿ·d(x₀, x*) serta batas praktis d(x_n, x*) ≤ kⁿ·diam(X).</p>
  <h4>Poin bahasan</h4><p>d(x_n, x*) ≤ kⁿ·d(x₀, x*); aplikasi pada selang tutup [a, b] via max(x₀ − a, b − x₀).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena x* = T(x*), penerapan kontraksi secara induktif memberi d(x_n, x*) ≤ kⁿ·d(x₀, x*) (Burden dan Faires, 2011, Bab 2, Akibat 2.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada selang [a, b], karena x* ∈ [a, b] pasti memenuhi |x₀ − x*| ≤ max(x₀ − a, b − x₀), ganti d(x₀, x*) dengan batas atas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T(x) = cos(x) pada [0, 1] dari x₀ = 0,5, jarak ke x* pasti ≤ 0,5; maka |x_n − x*| ≤ (0,8415)ⁿ·0,5. Latihan: Bandingkan batas |x_n − x*| ≤ kⁿ·max(x₀−a, b−x₀) dengan batas a priori untuk n = 5 pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Batas ketiga sangat mudah diingat untuk selang kompak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi 5.A dan 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengevaluasi d(x₀, x*) secara eksak padahal nilai x* sendiri belum diketahui.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan ketajaman a priori vs a posteriori</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — D. Perbandingan ketajaman a priori vs a posteriori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara matematis mengapa batas a posteriori selalu ≤ batas a priori.</p>
  <h4>Poin bahasan</h4><p>Bukti k/(1−k)·d(x_n, x_{n−1}) ≤ kⁿ/(1−k)·d(x₁, x₀); kasus k jauh lebih besar dari |T&#x27;(x*)|.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena d(x_n, x_{n−1}) ≤ k^{n−1}·d(x₁, x₀), taksiran a posteriori selalu setajam atau lebih tajam dibandingkan taksiran a priori (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua batas pada iterasi ke-n yang sama dan hitung rasio antara batas a posteriori terhadap a priori.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila faktor global k = 0,8 namun laju lokal dekat akar hanya 0,3, maka pada n = 10 batas a priori meleset terlalu pesimis (0,8¹⁰ ≈ 0,107), sementara batas a posteriori langsung memanfaatkan langkah kecil (0,3⁹) yang sebenarnya terjadi! Latihan: Tunjukkan secara aljabar bahwa kesamaan kedua batas hanya terjadi saat d(x_j, x_{j−1}) = k·d(x_{j−1}, x_{j−2}) untuk semua j ≤ n.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan mengapa perangkat lunak komputasi memakai batas a posteriori.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4.A dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas a priori lebih akurat karena memakai rumus eksak di awal.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menghitung kedua batas galat pada n = 4</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — E. Latihan menghitung kedua batas galat pada n = 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus a priori dan a posteriori pada barisan iterasi T(x) = 0,5·(cos x + 1) pada [0, 1] dengan x₀ = 0.</p>
  <h4>Poin bahasan</h4><p>Keterangan k = 0,5·sin(1) ≈ 0,4207; hitung x₁..x₄; evaluasi kedua batas galat; bandingkan dengan galat eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembandingan antara batas a priori, batas a posteriori, dan galat sesungguhnya mengonfirmasi keamanan taksiran Banach dalam praktik (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis k = 0,5·sin(1) ≈ 0,4207, hitung |x₁ − x₀| dan |x₄ − x₃|, substitusi ke kedua rumus, lalu bandingkan dengan nilai acuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = 0,5(cos x + 1), k = 0,5·sin(1) ≈ 0,4207; x₀ = 0, x₁ = 1, x₂ = 0,7702, x₃ = 0,8589, x₄ = 0,8266. A priori (n=4): (0,4207⁴ / 0,5793)·1 ≈ 0,0541. A posteriori (n=4): (0,4207 / 0,5793)·0,0323 ≈ 0,0235! Latihan: Lakukan perhitungan kedua batas untuk n = 5 dan cek seberapa cepat batas menyusut.</p>
  <h4>Batas Cakupan</h4><p>Latihan hitung komprehensif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggunakan k = 0,4207 yang sama di kedua rumus saat membandingkan ketajamannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ketunggalan titik tetap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami peran faktor k dan domain X dalam menjamin ketunggalan titik tetap, membedakannya dari kasus dua titik tetap, serta kestabilan titik tetap.</p>
  <details>
  <summary><h3>A. Mengapa ketunggalan hanya butuh sifat kontraksi (tanpa lengkap)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — A. Mengapa ketunggalan hanya butuh sifat kontraksi (tanpa lengkap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan syarat eksistensi (butuh lengkap!) dari syarat ketunggalan (cukup kontraksi saja!).</p>
  <h4>Poin bahasan</h4><p>Kontradiksi d(x*, y*) ≤ k·d(x*, y*); contoh ruang ℚ atau (0, 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah pemetaan kontraktif pada ruang metrik sembarang — bahkan tidak lengkap — tetap mempunyai paling banyak satu titik tetap (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Asumsikan x* dan y* keduanya berada di X dan memenuhi T(x*) = x*, T(y*) = y*; buktikan d(x*, y*) = 0 dalam dua baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = (0, 1) (tak lengkap), T(x) = x/2 punya 0 titik tetap (memenuhi &#x27;paling banyak satu&#x27;!). Pada X = ℝ, T(x) = 0,5x + 1 punya tepat 1 titik tetap. Latihan: Mengapa fungsi T(x) = x² pada [0, 1] bisa punya dua titik tetap (0 dan 1)?</p>
  <h4>Batas Cakupan</h4><p>Memperjelas struktur logika Teorema Banach.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan ruang tak lengkap bisa membuat pemetaan kontraktif memiliki dua titik tetap berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Bagaimana k = 1 memunculkan banyak titik tetap sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — B. Bagaimana k = 1 memunculkan banyak titik tetap sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa begitu faktor kontraksi dinaikkan menjadi k = 1, jumlah titik tetap bisa meloncat dari 1 menjadi tak hingga.</p>
  <h4>Poin bahasan</h4><p>Contoh identitas T(x) = x; refleksi T(x) = −x; rotasi 180°.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pemetaan non-ekspansif (k = 1), titik tetap dapat gagal ada sama sekali (T(x) = x + 1) atau berjumlah tak hingga (T(x) = x) (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan k = 1 tepat berada di batas runtuhnya ketunggalan dengan menguji identitas T(x) = x (semua titik tetap) dan translasi T(x) = x + 1 (nol titik tetap).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ², rotasi 180° terhadap titik asal memiliki 1 titik tetap (k = 1), sedangkan refleksi terhadap sumbu-x memiliki tak hingga banyak titik tetap (seluruh sumbu-x!), dan translasi memiliki 0 titik tetap! Latihan: Tentukan berapa banyak titik tetap yang dimiliki proyeksi P(x, y) = (x, 0) pada ℝ² dan hitung faktor k-nya.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan ketajaman batas k kurang dari 1.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan penyangkal pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap pemetaan non-ekspansif yang punya titik tetap pasti hanya punya satu.</p>
  </details>
  <details>
  <summary><h3>C. Membatasi domain ke dua subruang terpisah untuk akar ganda</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — C. Membatasi domain ke dua subruang terpisah untuk akar ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana persamaan berakar banyak seperti x² − 3x + 2 = 0 dapat ditangani Banach dengan membagi domain ke selang tertutup di sekitar tiap akar.</p>
  <h4>Poin bahasan</h4><p>Dua akar x* = 1 dan x* = 2; dua bentuk T(x) berbeda; syarat |T&#x27;(x*)| kurang dari 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan dengan beberapa akar terisolasi dapat memiliki bentuk T₁(x) = x yang kontraktif di sekitar akar pertama dan bentuk T₂(x) = x lain yang kontraktif di sekitar akar kedua (Burden dan Faires, 2011, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan akar ke dua selang disjoint I₁ dan I₂; bila |T&#x27;(r₁)| kurang dari 1 namun |T&#x27;(r₂)| lebih besar dari 1, rancang rumus balik T⁻¹ atau bentuk T baru untuk menemukan r₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x² − 3x + 2 = 0 (akar 1 dan 2): bentuk T₁(x) = (x² + 2)/3 memiliki T₁&#x27;(1) = 2/3 (menuju 1!), sedangkan T₁&#x27;(2) = 4/3 (menolak 2!). Untuk mencari akar 2, pakai T₂(x) = √(3x − 2) yang memiliki T₂&#x27;(2) = 3/4! Latihan: Uji apakah T₂(x) = √(3x − 2) kontraktif pada selang [1,5; 3].</p>
  <h4>Batas Cakupan</h4><p>Teknik rekayasa rumus sangat berguna di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori lokal dan global.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari akar 2 memakai T₁(x) = (x² + 2)/3 meskipun T₁&#x27;(2) lebih besar dari 1.</p>
  </details>
  <details>
  <summary><h3>D. Kestabilan titik tetap terhadap gangguan parameter kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — D. Kestabilan titik tetap terhadap gangguan parameter kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bila T_ε mendekati T secara seragam (sup d(T_ε, T) ≤ ε) dengan faktor kontraksi seragam k, maka titik tetapnya bergeser paling banyak ε/(1 − k).</p>
  <h4>Poin bahasan</h4><p>Batas d(x_ε*, x*) ≤ ε / (1 − k); makna ketahanan numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika T dan S keduanya kontraktif dengan faktor k ≤ k₀ kurang dari 1 dan d(T(x), S(x)) ≤ ε bagi semua x, maka titik tetap keduanya memenuhi d(x_T*, x_S*) ≤ ε / (1 − k₀) (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis d(x_T*, x_S*) = d(T(x_T*), S(x_S*)) ≤ d(T(x_T*), T(x_S*)) + d(T(x_S*), S(x_S*)) ≤ k₀·d(x_T*, x_S*) + ε, lalu selesaikan untuk d(x_T*, x_S*).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila parameter model berubah sedikit sebesar ε = 0,01 dengan faktor kontraksi k = 0,5, maka titik tetap model bergeser paling banyak 0,01 / 0,5 = 0,02! Latihan: Hitung batas pergeseran titik tetap bila k = 0,9 dan ε = 0,01.</p>
  <h4>Batas Cakupan</h4><p>Sifat ketergantungan kontinu solusi terhadap parameter.</p>
  <h4>Keterkaitan</h4><p>Sangat penting bagi pemodelan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira gangguan kecil ε = 0,01 pada persamaan selalu menggeser solusi paling banyak 0,01 juga (bisa membesar 1/(1−k) kali!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan menganalisis ketunggalan dan sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — E. Latihan menganalisis ketunggalan dan sensitivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji tiga skenario: domain tak lengkap, peta k = 1, dan gangguan parameter ε.</p>
  <h4>Poin bahasan</h4><p>Skenario X = ℝ \ {0}; skenario T(x) = |x|; sensitivitas T_ε(x) = 0,8x + 1 + ε.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis tiga baris (eksistensi, ketunggalan, sensitivitas) memberi gambaran utuh perilaku sebuah model iterasi (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek masing-masing: (1) apakah X lengkap? (2) apakah k tegas kurang dari 1? (3) hitung faktor penguat gangguan 1/(1 − k).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T_ε(x) = 0,8x + 1 + ε: titik tetap eksak adalah x_ε* = 5 + 5ε, sehingga pergeseran titik tetap tepat sama dengan ε/(1 − 0,8) = 5ε (batas Banach tajam!). Latihan: Jelaskan mengapa pada T(x) = |x| di [−1, 1], ketunggalan gagal total.</p>
  <h4>Batas Cakupan</h4><p>Latihan integratif sebelum blok aplikasi Bab 7–9.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi teori Bab 1–6.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas 1/(1 − k) hanya batas atas longgar yang tak pernah tercapai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pemakaian pada persamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan Teorema Titik Tetap Banach untuk menyelesaikan persamaan tak linear satu variabel, termasuk strategi memilih bentuk T(x) = x yang tepat.</p>
  <details>
  <summary><h3>A. Strategi mengubah f(x) = 0 menjadi x = T(x) yang kontraktif</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — A. Strategi mengubah f(x) = 0 menjadi x = T(x) yang kontraktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan parameter relaksasi α pada T(x) = x − α·f(x) guna memaksa |T&#x27;(x)| kurang dari 1 di sekitar akar.</p>
  <h4>Poin bahasan</h4><p>Rumus T(x) = x − α·f(x); T&#x27;(x) = 1 − α·f&#x27;(x); pemilihan tanda dan besar α.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 0 kurang dari m ≤ f&#x27;(x) ≤ M pada selang [a, b] di sekitar akar, maka pemilihan α = 2/(m + M) meminimalkan faktor kontraksi pada T(x) = x − α·f(x) menjadi k = (M − m)/(M + m) kurang dari 1 (Burden dan Faires, 2011, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan batas bawah m dan batas atas M dari f&#x27;(x) (jika f&#x27; negatif, balik tanda α), hitung α = 2/(m + M), lalu verifikasi k = (M − m)/(M + m) kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(x) = x² − 2 pada [1, 2]: f&#x27;(x) = 2x memenuhi m = 2 dan M = 4. Pilih α = 2/(2 + 4) = 1/3 sehingga T(x) = x − (x² − 2)/3 memberi k = (4 − 2)/(4 + 2) = 1/3! Latihan: Hitung α optimal dan faktor k untuk f(x) = x³ − 2 pada [1; 1,5].</p>
  <h4>Batas Cakupan</h4><p>Jembatan praktis menuju metode relaksasi numerik.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih α positif saat turunan f&#x27;(x) bernilai negatif sehingga justru membuat |T&#x27;(x)| lebih besar dari 1.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan beberapa kandidat T(x) untuk satu persamaan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — B. Membandingkan beberapa kandidat T(x) untuk satu persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji tiga penulisan ulang persamaan kubik x³ + 4x² − 10 = 0 untuk melihat mana yang kontraktif pada [1, 2].</p>
  <h4>Poin bahasan</h4><p>T₁ = √(10 − x³)/2; T₂ = x − (x³ + 4x² − 10)/16; T₃ = 10/(x² + 4x).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk persamaan yang sama f(x) = 0, pilihan fungsi iterasi T(x) menentukan apakah iterasi konvergen cepat, lambat, atau divergen (Burden dan Faires, 2011, Bab 2, Contoh 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap kandidat T_i: hitung T_i(1), T_i(2) (cek invariansi [1, 2]) dan max_{[1,2]} |T_i&#x27;(x)| (cek k kurang dari 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x³ + 4x² − 10 = 0 di [1, 2]: kandidat T(x) = x − x³ − 4x² + 10 divergen seketika (T(1) = 6 ∉ [1, 2]); kandidat T₂(x) = x − (x³+4x²−10)/16 kontraktif sangat rapi di [1, 2] (akar ≈ 1,3652)! Latihan: Cek nilai T₁&#x27;(1,365) dan T₂&#x27;(1,365) untuk mengetahui mana yang konvergen lebih cepat.</p>
  <h4>Batas Cakupan</h4><p>Mengajarkan cara menyeleksi rumus iterasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Memilih rumus penulisan ulang T(x) secara acak tanpa menguji besar |T&#x27;(x)|.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung akar ke-p dengan metode Heron/Newton sebagai titik tetap</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — C. Menghitung akar ke-p dengan metode Heron/Newton sebagai titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pemetaan T(x) = ((p − 1)x + a/x^{p−1})/p pada selang [a^{1/p}, b] untuk melihat sifat kontraktif dan laju cepatnya.</p>
  <h4>Poin bahasan</h4><p>Kasus p = 2: Heron; invariansi [√a, b]; faktor k di sekitar akar sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode Heron T(x) = (x + a/x)/2 untuk akar kuadrat √a bersifat kontraktif pada [√a, b] dan memenuhi T&#x27;(√a) = 0 sehingga konvergen kuadratik (Burden dan Faires, 2011, Bab 2, §2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan T(x) ≥ √a memakai ketaksamaan AM-GM untuk invariansi, lalu evaluasi T&#x27;(x) = (1 − a/x²)/2 untuk mencari batas k pada [√a, b].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 3 pada [1,7; 2]: T(1,7) ≈ 1,7324 dan T(2) = 1,75 (masuk [1,7; 2]!), serta max |T&#x27;(x)| = |T&#x27;(2)| = (1 − 3/4)/2 = 0,125 (sangat cepat!). Latihan: Hitung 3 iterasi pertama untuk √5 memakai T(x) = (x + 5/x)/2 dari x₀ = 2.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi klasik perhitungan akar dengan ketelitian tinggi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tebakan awal x₀ = 0 atau negatif pada rumus pembagian a/x.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan transendental cos(x) = x dan e^{−x} = x</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — D. Persamaan transendental cos(x) = x dan e^{−x} = x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi penuh kedua syarat Banach untuk dua persamaan transendental paling populer dalam sains.</p>
  <h4>Poin bahasan</h4><p>cos(x) di [0, 1] (k = sin(1) ≈ 0,8415); e^{−x} di [0,5; 1] (k = e^{−0,5} ≈ 0,6065).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan transendental yang tidak memiliki solusi aljabar tertutup tetap mudah dijamin keberadaan dan ketunggalannya oleh Teorema Banach pada selang kompak yang sesuai (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari selang kompak tempat f(a) dan f(b) mengapit perubahan tanda, buktikan T([a, b]) ⊆ [a, b], dan evaluasi max |T&#x27;(x)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk cos(x) = x pada [0, 1]: cos(1) ≈ 0,5403 dan cos(0) = 1 sehingga T([0, 1]) = [0,5403; 1] ⊆ [0, 1] dengan k = sin(1) ≈ 0,8415. Latihan: Mengapa selang [0, 2] gagal memenuhi syarat kontraksi untuk T(x) = cos(x)?</p>
  <h4>Batas Cakupan</h4><p>Contoh utama analisis persamaan non-aljabar.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih selang terlalu lebar [0, π/2] di mana |sin(π/2)| = 1 sehingga gagal memberi k kurang dari 1.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merancang T(x) sendiri untuk f(x) = eˣ − 3x</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — E. Latihan merancang T(x) sendiri untuk f(x) = eˣ − 3x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembaca merancang dua alternatif T(x) untuk menemukan kedua akar persamaan eˣ = 3x.</p>
  <h4>Poin bahasan</h4><p>Akar kecil dekat 0,619 (pakai T₁ = eˣ/3); akar besar dekat 1,512 (pakai T₂ = ln(3x)).</p>
  <h4>Definisi &amp; notasi</h4><p>Memisahkan akar memakai invers fungsi (eˣ ↔ ln x) menghasilkan dua pemetaan kontraktif yang masing-masing menstabilkan satu akar (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan satu selang di sekitar tiap akar, tulis T₁ = eˣ/3 dan T₂ = ln(3x), lalu verifikasi invariansi serta faktor k masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk akar kecil di [0, 1]: T₁(x) = eˣ/3 memenuhi T₁([0, 1]) = [0,333; 0,906] ⊆ [0, 1] dan k = e/3 ≈ 0,906 kurang dari 1! Untuk akar besar di [1, 2]: T₂(x) = ln(3x) memenuhi T₂([1, 2]) = [1,099; 1,792] ⊆ [1, 2] dan k = 1/1 = 1 (persempit ke [1,2; 2] → k = 1/1,2 ≈ 0,833!). Latihan: Jalankan 3 iterasi untuk T₁ dari x₀ = 0,5 dan T₂ dari x₀ = 1,5.</p>
  <h4>Batas Cakupan</h4><p>Latihan perancangan penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 8 (sistem persamaan).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari akar besar 1,512 memakai T₁(x) = eˣ/3 (gagal karena T₁&#x27;(1,512) ≈ 1,512 lebih besar dari 1!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pemakaian pada sistem persamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas penerapan Teorema Titik Tetap Banach ke ruang vektor ℝⁿ untuk sistem linear (iterasi Jacobi/Gauss-Seidel) dan sistem tak linear.</p>
  <details>
  <summary><h3>A. Iterasi Jacobi untuk sistem linear Ax = b</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — A. Iterasi Jacobi untuk sistem linear Ax = b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah sistem linear Ax = b menjadi iterasi titik tetap x = Bx + c dan membaca syarat kontraksi dari dominansi diagonal baris.</p>
  <h4>Poin bahasan</h4><p>Pemisahan A = D + R; B = −D⁻¹R; syarat dominansi diagonal ketat |a_{ii}| lebih besar dari Σ_{j≠i} |a_{ij}|.</p>
  <h4>Definisi &amp; notasi</h4><p>Iterasi Jacobi x^{(k+1)} = −D⁻¹(A − D)x^{(k)} + D⁻¹b bersifat kontraktif dalam norma supremum ‖·‖_∞ apabila matriks A dominan diagonal ketat secara baris (Kreyszig, 1978, Bab 5, §5.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi setiap persamaan ke-i oleh koefisien diagonal a_{ii}, pindahkan suku lain ke kanan, lalu hitung jumlah mutlak koefisien baris k = max_i Σ_{j≠i} |a_{ij}/a_{ii}|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem 5x − y = 4 dan x + 4y = 9: diperoleh T(x, y) = (0,2y + 0,8; −0,25x + 2,25), sehingga k = max(0,2; 0,25) = 0,25 kurang dari 1 → langsung konvergen ke (25/21, 41/21) ≈ (1,1905; 1,9524)! Latihan: Hitung faktor kontraksi norma-∞ Jacobi untuk sistem 3x − y + z = 5, x + 5y − z = 2, x + y + 4z = 6.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi Banach dari metode Jacobi.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan daya guna pilihan norma ℝⁿ.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan iterasi Jacobi sebelum menyusun ulang baris agar elemen terbesar berada di diagonal.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan norma 1, norma 2, dan norma ∞ pada sistem linear</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — B. Membandingkan norma 1, norma 2, dan norma ∞ pada sistem linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa satu matriks B yang gagal kontraktif di norma ∞ bisa langsung lulus kontraktif di norma 1 (dominansi diagonal kolom).</p>
  <h4>Poin bahasan</h4><p>Norma ∞ = maks jumlah baris; norma 1 = maks jumlah kolom; kebebasan memilih metrik lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena seluruh norma pada ℝⁿ ekuivalen dan lengkap, sebuah matriks B menjamin konvergensi iterasi titik tetap cukup bila ‖B‖ kurang dari 1 pada salah satu norma terinduksi (Kreyszig, 1978, Bab 5, §5.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketiga angka: k_∞ = max_i Σ_j |b_{ij}|, k_1 = max_j Σ_i |b_{ij}|, dan (bila perlu) norma Frobenius k_F = √(Σ b_{ij}²); cukup satu yang tegas kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal B = [[0,5; 0,7], [0,2; 0,1]]: k_∞ = max(1,2; 0,3) = 1,2 (GAGAL di ∞!), tetapi k_1 = max(0,7; 0,8) = 0,8 (LULUS di 1!)! Latihan: Hitung norma Frobenius k_F untuk matriks B = [[0,4; 0,3], [0,2; 0,5]].</p>
  <h4>Batas Cakupan</h4><p>Penerapan langsung kesetaraan metrik dari Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menghindari penolakan palsu terhadap sistem yang sebenarnya konvergen.</p>
  <h4>Kesalahan umum</h4><p>Menolak konvergensi iterasi hanya karena ‖B‖_∞ ≥ 1 tanpa memeriksa ‖B‖_1 atau ‖B‖_F.</p>
  </details>
  <details>
  <summary><h3>C. Sistem persamaan tak linear memakai matriks Jacobian</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — C. Sistem persamaan tak linear memakai matriks Jacobian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan keberadaan dan ketunggalan solusi sistem tak linear dua variabel memakai batas atas norma Jacobian.</p>
  <h4>Poin bahasan</h4><p>T(x, y) = (g₁(x, y), g₂(x, y)); batas atas ‖J_T‖_∞ ≤ k kurang dari 1 pada kotak tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika K ⊆ ℝⁿ tertutup dan cembung dengan T(K) ⊆ K serta sup_{z∈K} ‖J_T(z)‖_∞ ≤ k kurang dari 1, maka sistem x = T(x) mempunyai tepat satu solusi di K (Rudin, 1976, Bab 9, §9.23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung seluruh turunan parsial ∂g_i/∂x_j, jumlahkan nilai mutlak per baris di seluruh kotak K, dan pastikan maksimumnya k kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x, y) = ((cos y + 1)/4, (sin x + 1)/4) di [0, 1]²: semua keluaran di [0; 0,5] ⊆ [0, 1], dan ‖J_T‖_∞ ≤ max(1/4, 1/4) = 0,25 kurang dari 1 → tepat satu solusi! Latihan: Lakukan 2 iterasi dari (0, 0) untuk sistem tersebut.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi langsung Bab 2.C.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembuktian Teorema Fungsi Invers lokal.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi syarat T(K) ⊆ K pada kotak tertutup sebelum memakai batas Jacobian.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar ringan peran Banach pada Teorema Fungsi Invers</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — D. Pengantar ringan peran Banach pada Teorema Fungsi Invers.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa bukti paling bersih dari Teorema Fungsi Invers (f terdiferensial dengan J_f(x₀) terbalikkan) bekerja lewat titik tetap Banach.</p>
  <h4>Poin bahasan</h4><p>T_y(x) = x + [J_f(x₀)]⁻¹(y − f(x)); J_{T_y}(x₀) = 0; kontraksi lokal di bola kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan mendefinisikan T_y(x) = x + A⁻¹(y − f(x)) di mana A = Df(x₀), turunan DT_y(x₀) = 0 sehingga pada bola tertutup kecil T_y menjadi kontraksi berfaktor k = 1/2 (Rudin, 1976, Bab 9, Teorema 9.24).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek A = Df(x₀) terbalikkan, pilih r kecil sehingga ‖I − A⁻¹Df(x)‖ ≤ 1/2 pada B̄(x₀, r), lalu terapkan Banach pada T_y untuk tiap y dekat f(x₀).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fungsi satu variabel f(x) = x³ + x di x₀ = 0 (f&#x27;(0) = 1), T_y(x) = x + (y − x³ − x) = y − x³ yang memenuhi |T_y&#x27;(x)| = 3x² ≤ 1/2 bila |x| ≤ 1/√6 ≈ 0,408! Latihan: Berapa jari-jari r sehingga T_y(x) = y − x² bersifat kontraktif dengan k = 1/2 untuk f(x) = x + x² di x₀ = 0?</p>
  <h4>Batas Cakupan</h4><p>Hanya memperlihatkan inti ide Banach di balik teorema kalkulus lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 20 dengan Analisis Multivariabel.</p>
  <h4>Kesalahan umum</h4><p>Mengira Teorema Fungsi Invers berlaku secara global di seluruh ℝⁿ tanpa batas bola kecil r.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menyelesaikan sistem 2×2 dan taksiran galat</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — E. Latihan menyelesaikan sistem 2×2 dan taksiran galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan 3 langkah iterasi Jacobi pada satu sistem linear 2×2 lalu menghitung batas galat norma-∞ a posteriori.</p>
  <h4>Poin bahasan</h4><p>Perhitungan vektor x⁽ⁿ⁾; jarak ‖x⁽ⁿ⁾ − x⁽ⁿ⁻¹⁾‖_∞; pengali k/(1 − k).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh rumus taksiran galat a priori dan a posteriori Bab 5 berlaku identik pada ℝⁿ setelah mengganti nilai mutlak dengan norma vektor ‖·‖_∞ (Kreyszig, 1978, Bab 5, §5.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis iterasi dalam bentuk pasangan (x⁽ⁿ⁾, y⁽ⁿ⁾), hitung selisih maksimum antar komponen max(|Δx|, |Δy|), lalu kalikan dengan k/(1 − k).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x, y) = (0,2y + 0,8; −0,25x + 2,25) (k = 0,25) dari (0, 0): (0,8; 2,25) → (1,25; 2,05) → (1,21; 1,9375). Langkah terakhir ‖Δ‖_∞ = 0,1125, batas galat ≤ (0,25/0,75)·0,1125 = 0,0375! Latihan: Hitung iterasi ke-4 dan batas galat a posteriori barunya.</p>
  <h4>Batas Cakupan</h4><p>Latihan integratif aljabar linear iteratif.</p>
  <h4>Keterkaitan</h4><p>Siap masuk kontraksi ruang fungsi di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan norma Euclidean ‖Δ‖₂ sementara faktor kontraksi k dihitung memakai norma baris ‖B‖_∞.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kontraksi pada ruang fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa Teorema Titik Tetap Banach ke ruang metrik lengkap berdimensi tak hingga C([a, b], ℝ) untuk membuktikan eksistensi dan ketunggalan solusi persamaan integral serta PDB.</p>
  <details>
  <summary><h3>A. Menyiapkan ruang lengkap C([a, b], ℝ) dengan metrik supremum</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — A. Menyiapkan ruang lengkap C([a, b], ℝ) dengan metrik supremum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat kembali mengapa (C([a, b], ℝ), d_∞) menjadi ruang kerja ideal bagi operator integral.</p>
  <h4>Poin bahasan</h4><p>d_∞(u, v) = max_{[a,b]} |u(t) − v(t)|; sifat lengkap dari Buku 19; penggunaan bola tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang C([a, b], ℝ) dengan metrik supremum bersifat lengkap karena ℝ lengkap dan limit seragam fungsi kontinu tetap kontinu (Kreyszig, 1978, Bab 5, §5.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika operator integral hanya kontraktif pada rentang nilai tertentu (misal |u(t) − u₀| ≤ r), batasi domain operator ke subruang tertutup B̄(u₀, r) ⊆ C([a, b], ℝ) yang tetap lengkap!</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap subruang tertutup {u ∈ C[0, h] : |u(t) − 1| ≤ 2} di dalam ruang lengkap C[0, h] tetap bersifat lengkap sehingga sah dipakai dalam Banach! Latihan: Mengapa himpunan terbuka {u ∈ C[0, 1] : ‖u‖_∞ kurang dari 1} tidak boleh langsung dipakai dalam Banach?</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan langsung Buku 19 ke Buku 20.</p>
  <h4>Keterkaitan</h4><p>Landasan bagi 9.B–9.D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai norma L¹ pada C[0, 1] dalam Teorema Banach (gagal karena (C[0, 1], L¹) tidak lengkap!).</p>
  </details>
  <details>
  <summary><h3>B. Persamaan integral Fredholm jenis kedua</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — B. Persamaan integral Fredholm jenis kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan keberadaan dan ketunggalan solusi u(t) = g(t) + λ ∫_a^b K(t, s) u(s) ds untuk |λ| cukup kecil.</p>
  <h4>Poin bahasan</h4><p>Operator T(u)(t) = g(t) + λ ∫_a^b K(t, s) u(s) ds; faktor k = |λ|·M·(b − a).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada C([a, b], ℝ), operator integral Fredholm bersifat kontraktif apabila |λ| · max |K(t, s)| · (b − a) kurang dari 1 (Kreyszig, 1978, Bab 5, Teorema 5.3-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir |T(u)(t) − T(v)(t)| ≤ |λ| ∫_a^b |K(t, s)|·|u(s) − v(s)| ds ≤ |λ|·M·(b − a)·‖u − v‖_∞; pastikan hasil kali di depan tegas kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk u(t) = t + (1/3) ∫_0^1 t·s·u(s) ds: M = max |ts| = 1, b − a = 1, |λ| = 1/3 → faktor k = 1/3 kurang dari 1! Banach langsung menjamin tepat satu solusi kontinu u(t) (malah eksak: u(t) = (9/8)t!). Latihan: Tentukan rentang nilai λ agar u(t) = 1 + λ ∫_0^2 e^{−ts} u(s) ds dijamin punya solusi unik via Banach.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi klasik ruang fungsi pertama.</p>
  <h4>Keterkaitan</h4><p>Sangat sering muncul dalam analisis fungsional.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor panjang selang (b − a) ketika menghitung faktor kontraksi k.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan integral Volterra (selalu punya solusi unik!)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — C. Persamaan integral Volterra (selalu punya solusi unik!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan keajaiban operator Volterra V(u)(t) = g(t) + λ ∫_a^t K(t, s) u(s) ds yang untuk pangkat ke-n selalu menjadi kontraksi berapa pun besarnya λ!</p>
  <h4>Poin bahasan</h4><p>Rumus berantai |Vⁿ(u) − Vⁿ(v)| ≤ (|λ|M(t − a))ⁿ / n! · ‖u − v‖_∞; peran n! menaklukkan setiap λ.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator integral Volterra jenis kedua selalu mempunyai tepat satu solusi kontinu untuk setiap λ ∈ ℝ karena iterasi ke-n memenuhi faktor kontraksi (|λ|M(b − a))ⁿ / n! → 0 (Kreyszig, 1978, Bab 5, §5.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan secara induksi batas atas berfaktor (t − a)ⁿ / n! pada setiap iterasi Vⁿ, lalu pilih n cukup besar sehingga (|λ|M(b − a))ⁿ / n! kurang dari 1 dan terapkan varian Bab 3.E.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V(u)(t) = 1 + 10 ∫_0^t u(s) ds pada [0, 1]: V¹ memiliki faktor 10 (gagal!), namun dengan rumus faktorial untuk n = 25 berlaku 10²⁵ / 25! ≈ 0,645 kurang dari 1! Latihan: Tentukan nilai n terkecil agar 2ⁿ / n! kurang dari 1 untuk λ = 2, M = 1, b − a = 1.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi indah dari varian kontraksi T^m (Bab 3.E).</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju Teorema Picard-Lindelöf di 9.D.</p>
  <h4>Kesalahan umum</h4><p>Menolak keberadaan solusi Volterra saat |λ|·M·(b − a) ≥ 1 tanpa memeriksa pangkat iterasi Vⁿ.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Picard-Lindelöf untuk PDB y&#x27; = f(t, y)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — D. Teorema Picard-Lindelöf untuk PDB y&#x27; = f(t, y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah masalah nilai awal y&#x27; = f(t, y), y(t₀) = y₀ menjadi persamaan integral lalu membuktikan eksistensi dan ketunggalan lokal melalui Banach.</p>
  <h4>Poin bahasan</h4><p>Bentuk integral y(t) = y₀ + ∫_{t₀}^t f(s, y(s)) ds; syarat f Lipschitz terhadap y; batas selang h.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Picard-Lindelöf menjamin solusi lokal unik pada [t₀ − h, t₀ + h] apabila f kontinu dan Lipschitz terhadap y dengan konstanta L, selama L·h kurang dari 1 dan M·h ≤ r (Kreyszig, 1978, Bab 5, Teorema 5.4-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bentuk kotak |t − t₀| ≤ a, |y − y₀| ≤ b dan hitung M = max |f|. Langkah 2: Pilih h kurang dari min(a, b/M, 1/L). Langkah 3: Terapkan Banach pada bola tertutup C[t₀ − h, t₀ + h].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk y&#x27; = y², y(0) = 1 pada |t| ≤ 1, |y − 1| ≤ 1: M = max y² = 4, L = max |2y| = 4. Pilih h = 0,2 ≤ min(1, 1/4, 1/4) (pakai 0,2 kurang dari 0,25!) → solusi unik terjamin pada [−0,2; 0,2]! (Solusi eksak y = 1/(1 − t) memang meledak di t = 1!). Latihan: Hitung 3 iterasi Picard pertama (y₀, y₁, y₂) untuk y&#x27; = y, y(0) = 1.</p>
  <h4>Batas Cakupan</h4><p>Salah satu teorema paling terkenal di seluruh matematika terapan.</p>
  <h4>Keterkaitan</h4><p>Kontras tajam terhadap Teorema Peano (Buku 19 Bab 10.A).</p>
  <h4>Kesalahan umum</h4><p>Lupa membatasi M·h ≤ b sehingga grafik iterasi Picard keluar dari kotak definisi tempat konstanta L berlaku.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merakit 2 iterasi Picard untuk persamaan integral</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — E. Latihan merakit 2 iterasi Picard untuk persamaan integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan tangan iterasi operator integral T(u)(t) = 1 + (1/2) ∫_0^t u(s) ds dan membandingkan dengan solusi eksak.</p>
  <h4>Poin bahasan</h4><p>u₀(t) = 1; u₁(t) = 1 + t/2; u₂(t) = 1 + t/2 + t²/8; deret menuju e^{t/2}.</p>
  <h4>Definisi &amp; notasi</h4><p>Iterasi Picard pada persamaan integral linear menghasilkan deret pangkat eksak yang konvergen seragam sesuai laju batas Banach (Kreyszig, 1978, Bab 5, §5.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan tebakan awal u₀(t) = 1, hitung u_{n+1} = T(u_n) lewat integrasi langsung, lalu cek jarak supremum ‖u₂ − u₁‖_∞ pada [0, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada u(t) = 1 + (1/2) ∫_0^t u(s) ds: u₀ = 1, u₁ = 1 + t/2, u₂ = 1 + t/2 + t²/8, jelas menuju solusi eksak u(t) = e^{t/2}! Latihan: Hitung u₃(t) dan periksa selisih maksimum |u₃(1) − e^{0,5}|.</p>
  <h4>Batas Cakupan</h4><p>Latihan konkret yang memperlihatkan mekanisme kerja Banach di ruang fungsi.</p>
  <h4>Keterkaitan</h4><p>Menutup blok aplikasi ruang fungsi.</p>
  <h4>Kesalahan umum</h4><p>Mengira iterasi Picard selalu membutuhkan integrasi numerik meski kernelnya berupa polinom sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perbandingan titik tetap topologis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara konseptual Teorema Banach (metrik lengkap + kontraksi) dengan teorema titik tetap topologis seperti Brouwer dan Schauder tanpa masuk bukti homologi.</p>
  <details>
  <summary><h3>A. Membandingkan Banach vs Brouwer (sifat hipotesis dan hasil)</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — A. Membandingkan Banach vs Brouwer (sifat hipotesis dan hasil).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyandingkan perbedaan mendasar: Banach bersifat metrik-konstruktif dengan titik tetap unik, sedangkan Brouwer bersifat topologis-eksistensial.</p>
  <h4>Poin bahasan</h4><p>Banach: lengkap + kontraktif ⇒ unik + algoritma; Brouwer: bola kompak cembung Dⁿ + kontinu ⇒ ≥ 1 titik tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Titik Tetap Brouwer menjamin minimal satu titik tetap bagi setiap peta kontinu Dⁿ → Dⁿ tanpa syarat kontraksi, namun tidak menjamin ketunggalan maupun algoritma iterasi (Munkres, 2000, Bab 9, §55).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan empat atribut: (1) syarat ruang; (2) syarat peta; (3) ketunggalan; (4) jaminan konvergensi iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1], fungsi kontinu T(x) = x tidak kontraktif namun tetap punya titik tetap menurut Brouwer (bahkan tak hingga banyaknya!). Pada [0, 1], T(x) = 1 − x² gagal kontraktif di ujung namun tetap punya titik tetap unik ≈ 0,618 menurut Brouwer/IVT. Latihan: Sebutkan satu sifat yang dimiliki Banach tetapi hilang pada Brouwer.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian Brouwer berada di Buku 28 dan Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali batas cakupan Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira iterasi x_{n+1} = T(x_n) pasti konvergen pada setiap peta kontinu Dⁿ → Dⁿ yang memenuhi Brouwer.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa ketunggalan hilang pada teorema topologis</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — B. Mengapa ketunggalan hilang pada teorema topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan lewat contoh sederhana bahwa peta kontinu pada [−1, 1] dapat menukar, memutar, atau membiarkan banyak titik tetap.</p>
  <h4>Poin bahasan</h4><p>Identitas T(x) = x; T(x) = x³ pada [−1, 1]; tiga titik tetap {−1, 0, 1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanpa konstanta penyusutan jarak k kurang dari 1, sifat topologis kompak dan cembung hanya mengunci eksistensi (≥ 1 titik tetap), bukan ketunggalan (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari fungsi kontinu sederhana pada [−1, 1] yang memotong garis y = x lebih dari satu kali untuk memperlihatkan hilangnya ketunggalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi T(x) = x³ memetakan [−1, 1] ke [−1, 1] secara kontinu, namun memotong garis y = x di tiga titik sekaligus (−1, 0, dan 1) sehingga ketunggalan hilang. Latihan: Beri satu contoh peta kontinu D² → D² yang memiliki tepat seluruh tepi lingkaran S¹ sebagai titik tetap.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan konseptual ringan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap ruang cembung kompak yang punya titik tetap hanya boleh memiliki satu.</p>
  </details>
  <details>
  <summary><h3>C. Peran Banach vs Schauder pada ruang berdimensi tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — C. Peran Banach vs Schauder pada ruang berdimensi tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat hubungan segitiga antara Buku 19 (Ascoli), Buku 20 (Banach), dan Teorema Schauder (generalisasi Brouwer ke C[a, b]).</p>
  <h4>Poin bahasan</h4><p>Banach → Picard-Lindelöf (unik); Ascoli + Schauder → Peano (kontinu saja, tak unik).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Schauder memperluas Brouwer ke ruang Banach dengan syarat peta kontinu memetakan himpunan tertutup cembung ke dalam subhimpunan relatif kompak (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilah bukti eksistensi pada ruang fungsi: bila ada konstanta Lipschitz → Banach; bila hanya ada kontinuitas + kekompakan citra (Ascoli) → Schauder.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PDB y&#x27; = 3y^{2/3}, y(0) = 0, sisi kanan gagal Lipschitz di y = 0 (sehingga Banach gagal!), namun kontinu sehingga Peano/Schauder tetap memberi dua solusi berbeda: y(t) = 0 dan y(t) = t³! Latihan: Jelaskan mengapa pada contoh tersebut syarat Banach gagal.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi konteks besar tanpa bukti Schauder.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 19 Bab 10.A dengan Buku 20 Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira Teorema Brouwer langsung berlaku pada bola satuan C[0, 1] tanpa syarat kekompakan citra.</p>
  </details>
  <details>
  <summary><h3>D. Kaitan singkat dengan ruang proyeksi dan Borsuk-Ulam/Lefschetz</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — D. Kaitan singkat dengan ruang proyeksi dan Borsuk-Ulam/Lefschetz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi orientasi sangat singkat bahwa teorema topologis lain (Borsuk-Ulam, Lefschetz) menjadi kajian lanjutan di Buku 28 dan Buku 33.</p>
  <h4>Poin bahasan</h4><p>Borsuk-Ulam (antipoda pada Sⁿ); Lefschetz (indeks aljabar); batas cakupan tegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Borsuk-Ulam dan Lefschetz memakai invarian topologi aljabar (grup pokok dan homologi), berada di luar pendekatan metrik lengkap Buku 20 (Munkres, 2000, Bab 9, §57).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai rujukan silang saja: simpan seluruh studi homotopi dan homologi ke Buku 28 dan Buku 33.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbedaan: menyatakan &#x27;setiap saat ada dua titik berlawanan di bumi bersuhu sama&#x27; adalah teorema Borsuk-Ulam (Buku 28), bukan akibat kontraksi Banach. Latihan: Tentukan buku mana yang paling cocok untuk mengkaji masalah keberadaan akar persamaan integral Fredholm.</p>
  <h4>Batas Cakupan</h4><p>Penjaga batas cakupan terhadap Buku 28 dan 33.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan Batas Cakupan halaman pembuka.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguraikan angka Lefschetz di dalam buku pemetaan kontraktif.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memilih teorema titik tetap yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — E. Latihan memilih teorema titik tetap yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai empat masalah eksistensi titik tetap untuk memutuskan mana yang dapat diselesaikan Banach, mana yang hanya Brouwer/IVT, dan mana yang gagal keduanya.</p>
  <h4>Poin bahasan</h4><p>T(x) = x/3 + 1; T(x) = cos(x) di [0, π]; T(x) = x + 1 di ℝ; T(x) = 3y^{2/3} (PDB).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi cepat berdasarkan syarat domain (lengkap vs kompak cembung) dan syarat peta (kontraktif vs kontinu) menghemat waktu pembuktian (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji berurutan: (1) lengkap + T(X)⊆X + k kurang dari 1 → Banach; (2) kompak cembung + kontinu → Brouwer/IVT; (3) selainnya → cek langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci ringkas: T(x) = x/3 + 1 → Banach (k = 1/3); T(x) = 1 − x² pada [0, 1] → Brouwer/IVT saja (karena |T&#x27;(1)| = 2 ≥ 1 sehingga gagal kontraktif di [0, 1], namun kontinu dengan citra [0, 1] ⊆ [0, 1] sehingga pasti punya titik tetap x* ≈ 0,6180 menurut Brouwer/IVT); T(x) = x + 1 di ℝ → tidak ada titik tetap! Latihan: Tentukan teorema mana yang tepat untuk membuktikan f(x) = x³ − x − 1 memiliki akar di [1, 2].</p>
  <h4>Batas Cakupan</h4><p>Latihan keputusan konseptual.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tabel perbandingan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan Banach untuk semua fungsi kontinu di selang [a, b].</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel syarat teorema</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh syarat, kesimpulan, dan batas galat Teorema Banach beserta varian dan pembanding topologisnya dalam satu tabel rujukan.</p>
  <details>
  <summary><h3>A. Merumuskan kolom teorema, syarat ruang, syarat peta, dan hasil</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — A. Merumuskan kolom teorema, syarat ruang, syarat peta, dan hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan struktur lima kolom baku: Teorema, Syarat Ruang X, Syarat Peta T, Hasil Titik Tetap, dan Kecepatan/Galat.</p>
  <h4>Poin bahasan</h4><p>Header 5 kolom; pemisahan tegas eksistensi vs ketunggalan; keterangan konstruktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyajian tabular memudahkan verifikasi cepat apakah seluruh hipotesis sudah dipenuhi sebelum mengklaim kesimpulan (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis lima judul kolom baku dan wajibkan setiap baris menyebut apakah eksistensi bersifat unik atau minimal satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris acuan: Banach | Metrik lengkap, X ≠ ∅ | Kontraktif (0 ≤ k kurang dari 1) | Tepat satu (unik) | Geometris (a priori/a posteriori). Latihan: Susun baris kerangka serupa untuk varian Banach T^m.</p>
  <h4>Batas Cakupan</h4><p>Kerangka rujukan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke 11.B–11.C.</p>
  <h4>Kesalahan umum</h4><p>Menyembunyikan syarat X ≠ ∅ atau syarat T(X) ⊆ X dari tabel.</p>
  </details>
  <details>
  <summary><h3>B. Mengisi baris Banach, Banach T^m, dan kontraksi lokal</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — B. Mengisi baris Banach, Banach T^m, dan kontraksi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi tiga baris utama dari keluarga teorema Banach beserta ruang lingkup keberlakuannya.</p>
  <h4>Poin bahasan</h4><p>Banach baku; Banach T^m (m ≥ 2, untuk Volterra); Banach lokal pada bola tertutup B̄(x₀, r).</p>
  <h4>Definisi &amp; notasi</h4><p>Varian Banach pada bola tertutup B̄(x₀, r) memerlukan syarat tambahan d(T(x₀), x₀) ≤ (1 − k)·r agar seluruh iterasi tidak pernah keluar dari bola (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan syarat khusus masing-masing baris secara eksplisit: k kurang dari 1 untuk baku, ada m dengan k_m kurang dari 1 untuk T^m, dan d(T(x₀), x₀) ≤ (1−k)r untuk lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Banach lokal dengan r = 1 dan k = 0,5, jarak langkah pertama d(T(x₀), x₀) cukup ≤ 0,5 agar semua x_n tetap terkunci di dalam B̄(x₀, 1)! Latihan: Hitung radius r minimal agar bola B̄(x₀, r) invarian bila d(T(x₀), x₀) = 0,3 dan k = 0,7.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada variasi operasional Banach.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat saat mengerjakan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat d(T(x₀), x₀) ≤ (1 − k)r ketika menerapkan Banach pada bola tertutup lokal.</p>
  </details>
  <details>
  <summary><h3>C. Mengisi baris pembanding: Brouwer, Schauder, dan non-ekspansif</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — C. Mengisi baris pembanding: Brouwer, Schauder, dan non-ekspansif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keluarga Banach dengan tiga pernyataan non-kontraktif (Brouwer, Schauder, dan non-ekspansif k = 1).</p>
  <h4>Poin bahasan</h4><p>Status ketunggalan; ada/tidaknya batas galat; peran kekompakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan paling tajam antara keluarga Banach dan keluarga Brouwer/Schauder terletak pada ketunggalan titik tetap dan adanya rumus galat iteratif (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi label tegas &#x27;Unik&#x27; vs &#x27;≥ 1 (belum tentu unik)&#x27; dan &#x27;Ya&#x27; vs &#x27;Tidak&#x27; pada kolom batas galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris Brouwer: Kompak cembung Dⁿ | Kontinu | ≥ 1 titik tetap | Tidak ada rumus galat. Baris Non-ekspansif (k = 1): Lengkap tak kompak | k = 1 | Bisa gagal ada! Latihan: Tambahkan baris pembanding untuk kontraksi lemah d(T(x), T(y)) kurang dari d(x, y) pada ruang kompak.</p>
  <h4>Batas Cakupan</h4><p>Rujukan komparatif ringkas.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa Brouwer juga menjamin iterasi x_{n+1} = T(x_n) selalu konvergen.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi konsistensi baris terhadap contoh penyangkal</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — D. Verifikasi konsistensi baris terhadap contoh penyangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji bahwa menghapus satu saja syarat pada baris Banach langsung memunculkan contoh penyangkal nyata.</p>
  <h4>Poin bahasan</h4><p>Hapus lengkap → X = (0, 1], x/2; hapus k kurang dari 1 → x + e^{−x}; hapus T(X)⊆X → x/2 + 2 di [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap hipotesis dalam Teorema Titik Tetap Banach bersifat esensial; penghapusan satu syarat saja meruntuhkan kesimpulan eksistensi atau ketunggalan (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar periksa 4 penghapusan hipotesis: (1) X = ∅; (2) X tak lengkap; (3) T(X) ⊄ X; (4) k = 1 atau hanya kurang dari 1; lalu pasangkan masing-masing dengan 1 saksi gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Hapus T(X) ⊆ X: T(x) = 0,5x + 2 pada [0, 1] memenuhi k = 0,5 tetapi tak punya titik tetap di [0, 1] (titik tetapnya di 4 ∉ [0, 1]!). Latihan: Berikan saksi gagal saat syarat X lengkap dihapus (gunakan ℚ).</p>
  <h4>Batas Cakupan</h4><p>Audit esensialitas seluruh hipotesis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira salah satu syarat Banach hanya bersifat penyederhanaan teknis yang bisa dilewati.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memakai tabel untuk memvalidasi klaim</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — E. Latihan memakai tabel untuk memvalidasi klaim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel 11.B–11.C untuk menerima atau menolak tiga pernyataan umum tentang titik tetap.</p>
  <h4>Poin bahasan</h4><p>Klaim &#x27;k = 1 di ℝ punya titik tetap&#x27;; &#x27;T² kontraktif ⇒ T punya titik tetap unik&#x27;; &#x27;Bola tertutup lokal selalu invarian&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang pernyataan terhadap tabel syarat langsung menangkap celah logika sebelum pembuktian dimulai (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai hipotesis mana dari baris tabel yang hilang atau terpenuhi pada setiap klaim uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim: &#x27;Jika T² kontraktif di ℝ maka T punya tepat satu titik tetap.&#x27; → VALID (baris Banach T^m!). Klaim: &#x27;Setiap T dengan |T&#x27;(x)| kurang dari 1 di ℝ punya titik tetap.&#x27; → DITOLAK (saksi x + e^{−x}!). Latihan: Validasi klaim &#x27;Jika X metrik lengkap dan T(x) = 0,5x + 1 pada ℚ, maka T punya titik tetap unik di ℚ&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Latihan penalaran cepat.</p>
  <h4>Keterkaitan</h4><p>Penutup bagian perbandingan tabular.</p>
  <h4>Kesalahan umum</h4><p>Menilai klaim salah hanya dengan intuisi tanpa mengaitkannya ke satu baris tabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum titik tetap Banach</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengumpulkan lima jebakan paling sering terjadi saat menerapkan Teorema Titik Tetap Banach beserta saksi penyangkal singkatnya.</p>
  <details>
  <summary><h3>A. Menganggap d(T(x), T(y)) kurang dari d(x, y) sudah cukup</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — A. Menganggap d(T(x), T(y)) kurang dari d(x, y) sudah cukup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kekeliruan terbesar: mengabaikan keharusan satu konstanta k seragam yang tegas kurang dari 1.</p>
  <h4>Poin bahasan</h4><p>Saksi x + e^{−x} di [0, ∞); saksi √(x² + 1) di ℝ; peran sup |T&#x27;| = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan T(x) = √(x² + 1) pada ℝ memenuhi |T&#x27;(x)| = |x|/√(x² + 1) kurang dari 1 di seluruh ℝ namun tidak pernah memotong garis y = x (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan Anda menuliskan satu bilangan tetap k ∈ [0, 1) yang bebas dari x dan y, bukan hanya tanda pertidaksamaan ketat tanpa konstanta.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = √(x² + 1), persamaan √(x² + 1) = x menghasilkan x² + 1 = x² → 1 = 0 (mustahil!), walau jarak selalu menyusut ketat! Latihan: Tunjukkan secara singkat bahwa pada T(x) = x + 1/(1 + eˣ) di ℝ juga tak ada titik tetap.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan nomor satu pada soal Banach.</p>
  <h4>Keterkaitan</h4><p>Menegaskan Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;karena |T&#x27;(x)| kurang dari 1 untuk semua x ∈ ℝ, maka oleh Banach ada titik tetap unik&#x27;.</p>
  </details>
  <details>
  <summary><h3>B. Lupa memeriksa kelengkapan ruang metrik X</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — B. Lupa memeriksa kelengkapan ruang metrik X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan contoh ruang metrik tak lengkap seperti (0, 1), ℚ, atau (C[0, 1], L¹) tempat iterasi Cauchy gagal menemukan limit.</p>
  <h4>Poin bahasan</h4><p>Saksi X = (0, 1) dengan T(x) = x/2; saksi ℚ dengan metode Heron √2.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanpa kelengkapan, barisan Cauchy yang dihasilkan kontraksi dapat menuju titik yang hilang di luar ruang X (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu nyatakan secara eksplisit mengapa X lengkap (misal &#x27;[a, b] subruang tertutup dari ℝ yang lengkap&#x27; atau &#x27;C[a, b] dengan norma supremum&#x27;).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = ℚ dengan metode Heron T(x) = 0,5(x + 2/x) dibatasi ke [1, 2] ∩ ℚ: setiap suku x_n adalah bilangan rasional dan kontraktif, tetapi limitnya √2 ∉ ℚ! Latihan: Sebutkan perbaikan satu kata agar contoh tersebut memenuhi seluruh hipotesis Banach.</p>
  <h4>Batas Cakupan</h4><p>Melindungi syarat eksistensi pada Teorema Banach.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3.C dan 9.A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Banach langsung pada selang terbuka (a, b) tanpa menutup ujungnya menjadi [a, b].</p>
  </details>
  <details>
  <summary><h3>C. Lupa memeriksa syarat invariansi T(X) ⊆ X</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — C. Lupa memeriksa syarat invariansi T(X) ⊆ X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan mengapa kontraksi yang memetakan keluar dari X gagal memberi titik tetap di X.</p>
  <h4>Poin bahasan</h4><p>Saksi T(x) = 0,5x + 3 pada [0, 1]; cek titik ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika citra T(X) keluar dari X, barisan iterasi dapat meninggalkan ruang tempat sifat kontraksi maupun kelengkapan diverifikasi (Burden dan Faires, 2011, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai min T dan max T pada X terlebih dahulu sebelum menghitung batas faktor kontraksi k.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T(x) = 0,5x + 3 pada [0, 1]: T(0) = 3 ∉ [0, 1]! Meski faktor k = 0,5 sangat bagus, tak ada titik tetap di [0, 1] (akar sejatinya di x* = 6). Latihan: Periksa invariansi T(x) = 1/(x + 1) pada [0, 1] dan pada [0,5; 1].</p>
  <h4>Batas Cakupan</h4><p>Cek wajib paling awal pada Bab 2.A.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan domain pada soal persamaan dan PDB.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghitung |T&#x27;(x)| ≤ 0,5 pada [0, 1] lalu menyimpulkan akar pasti ada di [0, 1].</p>
  </details>
  <details>
  <summary><h3>D. Salah memakai batas galat saat k mendekati 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — D. Salah memakai batas galat saat k mendekati 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa ketika k = 0,99, faktor penguat k/(1 − k) bernilai 99 sehingga langkah kecil |x_n − x_{n−1}| = 10⁻³ masih bisa menyimpan galat hampir 0,1!</p>
  <h4>Poin bahasan</h4><p>Pengali k/(1 − k) meledak saat k → 1⁻; bahaya kriteria berhenti naif.</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran a posteriori memuat pengali k/(1 − k) yang membesar tanpa batas saat k → 1⁻, sehingga jarak dua iterasi berurutan tidak boleh langsung disamakan dengan galat sejati (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selalu nilai k/(1 − k) dan bagi toleransi target ε oleh angka tersebut untuk memperoleh ambang berhenti |x_n − x_{n−1}| yang aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada k = 0,99 dan target galat ε = 10⁻³, pengali k/(1 − k) = 99 sehingga Anda wajib menunggu sampai |x_n − x_{n−1}| ≤ 10⁻³ / 99 ≈ 1,01 × 10⁻⁵! Latihan: Hitung ambang berhenti |x_n − x_{n−1}| untuk k = 0,9 dan ε = 10⁻⁴.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan numerik paling berbahaya dalam praktik.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan iterasi begitu |x_n − x_{n−1}| kurang dari ε tanpa memperhatikan faktor k.</p>
  </details>
  <details>
  <summary><h3>E. Menganggap gagal kontraksi berarti tak punya titik tetap</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — E. Menganggap gagal kontraksi berarti tak punya titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan logika balik dengan contoh peta tak kontraktif yang tetap punya titik tetap unik atau banyak.</p>
  <h4>Poin bahasan</h4><p>Saksi T(x) = x² di [0, 1] (dua titik tetap!); T(x) = 1 − x² di [0, 1] (punya akar tapi |T&#x27;(1)| = 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kontraksi Banach adalah syarat cukup, bukan syarat perlu; kegagalan kontraksi tidak membatalkan keberadaan titik tetap (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika uji kontraksi gagal, coba tiga jalan keluar: (1) persempit domain X ke sekitar akar; (2) ubah rumus menjadi T_baru(x) = x; (3) uji teorema titik tetap lain (IVT/Brouwer).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T(x) = 1 − x² pada [0, 1], max |T&#x27;(x)| = 2 ≥ 1 sehingga gagal kontraktif di [0, 1], tetapi tetap punya titik tetap unik x* = (−1 + √5)/2 ≈ 0,6180! Latihan: Berikan satu cara menulis ulang persamaan x² + x − 1 = 0 agar kontraktif di sekitar 0,6180.</p>
  <h4>Batas Cakupan</h4><p>Penjaga logika implikasi satu arah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6.C dan 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan persamaan x = T(x) tidak punya solusi hanya karena |T&#x27;(x)| melampaui 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan kontraksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan bertingkat untuk menguji invariansi, faktor kontraksi k, dan modifikasi domain pada fungsi satu maupun dua variabel.</p>
  <details>
  <summary><h3>A. Soal uji kontraksi fungsi polinomial dan rasional</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — A. Soal uji kontraksi fungsi polinomial dan rasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji invariansi dan menghitung konstanta k pada tiga fungsi rasional/polinomial di selang tertutup.</p>
  <h4>Poin bahasan</h4><p>T₁(x) = (x² + 1)/4 di [0, 1]; T₂(x) = 1/(1 + x²) di [0, 1]; T₃(x) = (2x + 3)/5 di [0, 2].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi rasional pada [a, b], nilai ekstrem |T&#x27;(x)| dicari dengan memeriksa titik ujung serta nol dari turunan kedua T&#x27;&#x27;(x) (Burden dan Faires, 2011, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung T([a, b]) untuk invariansi, turunkan T&#x27;(x), lalu evaluasi titik kritis T&#x27;&#x27;(x) = 0 bersama titik ujung a dan b.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: T₂(x) = 1/(1 + x²) di [0, 1]. Invariansi: T₂([0, 1]) = [0,5; 1] ⊆ [0, 1]. Turunan: T₂&#x27;(x) = −2x/(1 + x²)²; T₂&#x27;&#x27; = 0 memberi x = 1/√3 ≈ 0,577 dengan k = |T₂&#x27;(1/√3)| = 3√3/8 ≈ 0,6495 kurang dari 1! Latihan: Tentukan nilai k terkecil untuk T₁(x) = (x² + 1)/4 pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketelitian mencari maksimum |T&#x27;(x)|.</p>
  <h4>Keterkaitan</h4><p>Menguji langsung Bab 2.A–2.B.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek |T&#x27;(0)| = 0 dan |T&#x27;(1)| = 0,5 lalu salah menyimpulkan k = 0,5 (lupa titik kritis 1/√3!).</p>
  </details>
  <details>
  <summary><h3>B. Soal uji kontraksi fungsi trigonometri dan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — B. Soal uji kontraksi fungsi trigonometri dan eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor k pada T(x) = (1/2)sin(x) + 1 dan T(x) = e^{−x²/2} pada seluruh ℝ atau selang tertentu.</p>
  <h4>Poin bahasan</h4><p>Batas |sin&#x27;(x)| = |cos x| ≤ 1; titik balik x = ±1 pada e^{−x²/2}.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi e^{−x²/2} memiliki titik balik turunan di x = ±1 dengan nilai |T&#x27;(±1)| = e^{−0,5} ≈ 0,6065, sehingga kontraktif di seluruh garis real ℝ (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diferensialkan T(x), tentukan titik maksimum global |T&#x27;(x)| pada seluruh ℝ, dan cek apakah k tegas kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = e^{−x²/2}: T&#x27;(x) = −x·e^{−x²/2}; T&#x27;&#x27;(x) = (x² − 1)e^{−x²/2} = 0 memberi x = ±1 dengan k = e^{−0,5} ≈ 0,6065 kurang dari 1 di seluruh ℝ! Latihan: Tentukan faktor kontraksi global bagi T(x) = (2/π)·arctan(x) pada seluruh ℝ.</p>
  <h4>Batas Cakupan</h4><p>Melatih pencarian k pada domain tak terbatas ℝ.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.B dan 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan T(x) = e^{−x²/2} gagal kontraktif hanya karena domainnya seluruh ℝ (tak kompak).</p>
  </details>
  <details>
  <summary><h3>C. Soal mempersempit domain agar menjadi kontraktif</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — C. Soal mempersempit domain agar menjadi kontraktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas selang tertutup [a, b] di sekitar akar agar pemetaan yang awalnya gagal kontraksi berubah menjadi kontraksi Banach.</p>
  <h4>Poin bahasan</h4><p>Contoh T(x) = x² + 0,1; T(x) = ln(x + 2); pencarian b sehingga max |T&#x27;| kurang dari 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kali |T&#x27;(x*)| kurang dari 1 dan T&#x27; kontinu, selalu terdapat selang tertutup [x* − δ, x* + δ] tempat T bersifat kontraktif dan memetakan selang ke dirinya sendiri (Burden dan Faires, 2011, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari syarat pertama dari |T&#x27;(x)| ≤ k kurang dari 1 (misal x ≤ 0,4), lalu periksa titik ujung citra agar T([a, b]) ⊆ [a, b].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = x² + 0,1: |T&#x27;(x)| = 2|x| kurang dari 1 menuntut |x| kurang dari 0,5. Cek [0; 0,4]: T([0; 0,4]) = [0,1; 0,26] ⊆ [0; 0,4] dan k = 0,8! Latihan: Carilah satu selang tertutup [a, b] agar T(x) = √(x + 1) menjadi kontraktif dengan k ≤ 0,5.</p>
  <h4>Batas Cakupan</h4><p>Keterampilan praktis penting untuk akar lokal.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.E dan 6.C.</p>
  <h4>Kesalahan umum</h4><p>Memilih selang hanya dari syarat |T&#x27;| kurang dari 1 tanpa mengecek kembali invariansi T([a, b]) ⊆ [a, b].</p>
  </details>
  <details>
  <summary><h3>D. Soal uji kontraksi pada ruang metrik ℝ² dan ruang barisan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — D. Soal uji kontraksi pada ruang metrik ℝ² dan ruang barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji pemetaan kontraktif multivariabel di ℝ² (norma ∞) dan satu pemetaan geser terbobot di ℓ².</p>
  <h4>Poin bahasan</h4><p>Sistem 2 variabel; pemetaan geser kanan teredam pada ℓ².</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang Hilbert ℓ², operator geser teredam T(x₁, x₂, ...) = (0, (1/2)x₁, (1/3)x₂, ...) memenuhi ‖T(x) − T(y)‖₂ ≤ (1/2)‖x − y‖₂ (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ℝ² gunakan norma matriks Jacobian ‖J_T‖_∞; untuk ℓ² hitung langsung kuadrat jumlah ‖T(x) − T(y)‖₂² dan faktorkan konstanta terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada operator T di ℓ² di atas: ‖T(x) − T(y)‖₂² = Σ (x_n − y_n)²/(n + 1)² ≤ (1/4)Σ (x_n − y_n)² = (1/4)‖x − y‖₂² → faktor k = 1/2! Latihan: Cek faktor kontraksi operator S(x₁, x₂, ...) = (1, (2/3)x₁, (2/3)x₂, ...) di ℓ² dan temukan titik tetap uniknya.</p>
  <h4>Batas Cakupan</h4><p>Memperkenalkan aplikasi Banach di ruang dimensi tak hingga ℓ².</p>
  <h4>Keterkaitan</h4><p>Jembatan tambahan antara Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira operator geser penuh tanpa faktor redaman (0, x₁, x₂, ...) bersifat kontraktif di ℓ².</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan dan kunci verifikasi dua syarat</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — E. Pembahasan dan kunci verifikasi dua syarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan format kunci 3 baris agar setiap uji kontraksi selalu menyertakan bukti invariansi, nilai k, dan putusan.</p>
  <h4>Poin bahasan</h4><p>Invariansi T(X)⊆X; batas k = ...; putusan Ya/Tidak.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi sah pemetaan kontraktif wajib mencantumkan bukti T(X) ⊆ X dan satu angka eksplisit 0 ≤ k kurang dari 1 (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 3 baris baku: (1) Invariansi (min/max citra); (2) Konstanta k (dari turunan/Jacobian/norma); (3) Kesimpulan kontraktif Ya/Tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kunci: &#x27;T(x) = (x² + 1)/4 di [0, 1]: (1) T([0, 1]) = [0,25; 0,5] ⊆ [0, 1]; (2) k = max |x/2| = 0,5 kurang dari 1; (3) Kontraktif (Ya).&#x27; Latihan: Tulis kunci 3 baris untuk T(x) = 1/(2 + sin x) pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Standar jawaban mandiri.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan iterasi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan baris (1) invariansi saat menulis kunci pembuktian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan iterasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan latihan pada perhitungan iterasi titik tetap, evaluasi batas galat a priori dan a posteriori, serta penaksiran jumlah langkah komputasi.</p>
  <details>
  <summary><h3>A. Soal iterasi manual untuk persamaan akar kuadrat dan kubik</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — A. Soal iterasi manual untuk persamaan akar kuadrat dan kubik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lima langkah iterasi dan melacak error terhadap akar acuan untuk ∛2 dan √3.</p>
  <h4>Poin bahasan</h4><p>T(x) = (2x + 2/x²)/3 (Newton ∛2); T(x) = 1 + 1/(1 + x) (√2).</p>
  <h4>Definisi &amp; notasi</h4><p>Iterasi pecahan berlanjut T(x) = 1 + 1/(1 + x) bersifat kontraktif pada [1, 2] dengan k = 1/4 dan konvergen berosilasi ke √2 (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari x₀ = 1, hitung x₁..x₄ secara berurutan, lalu periksa bahwa jarak |x_n − √2| berkurang kurang dari 1/4 kali langkah sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = 1 + 1/(1 + x) dari x₀ = 1: x₁ = 1,5, x₂ = 1,4, x₃ = 1,4167, x₄ = 1,4138 (sangat dekat √2 ≈ 1,41421!). Latihan: Hitung faktor kontraksi k = max_{[1,2]} |T&#x27;(x)| dan taksiran galat a posteriori pada n = 4.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterlacakan hitungan tangan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4–5 dan 7.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa membandingkan x_n − x_{n−1} dengan pengali k/(1 − k) saat menentukan galat akhir.</p>
  </details>
  <details>
  <summary><h3>B. Soal membandingkan batas a priori dan a posteriori</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — B. Soal membandingkan batas a priori dan a posteriori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kedua batas galat untuk kasus nyata dan mencatat berapa besar penghematan iterasi dari batas a posteriori.</p>
  <h4>Poin bahasan</h4><p>Tabel n, x_n, |Δx_n|, batas a priori, batas a posteriori.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kasus di mana laju lokal |T&#x27;(x*)| jauh lebih kecil dari konstanta global k, batas a posteriori jauh lebih ketat daripada a priori (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai k global sekali, jalankan 5 iterasi, lalu evaluasi (kⁿ/(1−k))|x₁ − x₀| berdampingan dengan (k/(1−k))|x_n − x_{n−1}|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = 1 + 1/(1 + x) di [1, 2] (k = 0,25, |x₁ − x₀| = 0,5): di n = 4, a priori = (0,25⁴/0,75)·0,5 ≈ 0,0026; a posteriori = (0,25/0,75)·0,0029 ≈ 0,00097! Latihan: Hitung rasio ketajaman (a posteriori / a priori) pada n = 4 tersebut.</p>
  <h4>Batas Cakupan</h4><p>Menguatkan pemahaman praktis Bab 5.D.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 16 (estimasi n).</p>
  <h4>Kesalahan umum</h4><p>Salah membalik rumus sehingga menulis a priori memakai |x_n − x_{n−1}|.</p>
  </details>
  <details>
  <summary><h3>C. Soal iterasi sistem linear Jacobi 2×2 dan 3×3</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — C. Soal iterasi sistem linear Jacobi 2×2 dan 3×3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan 3 iterasi Jacobi dan memverifikasi penyusutan galat memakai norma supremum.</p>
  <h4>Poin bahasan</h4><p>Sistem 3×3 dominan diagonal; perhitungan k = ‖B‖_∞; estimasi galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sistem linear Ax = b yang dominan diagonal ketat, galat norma-∞ menyusut paling lambat sebesar kⁿ dengan k = ‖−D⁻¹(A − D)‖_∞ (Kreyszig, 1978, Bab 5, §5.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ulang persamaan untuk mengisolasi x, y, z; evaluasi k; mulai dari (0, 0, 0) untuk 3 iterasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem 4x + y = 5 dan x + 4y = 5: k = 0,25. Dari (0, 0) → (1,25; 1,25) → (0,9375; 0,9375) → (1,0156; 1,0156) menuju (1, 1)! Latihan: Hitung batas galat a posteriori norma-∞ setelah iterasi ke-3.</p>
  <h4>Batas Cakupan</h4><p>Latihan aljabar linear komputasional.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8.A dan 8.E.</p>
  <h4>Kesalahan umum</h4><p>Memperbarui nilai x langsung di dalam rumus y (itu Gauss-Seidel, bukan Jacobi murni!).</p>
  </details>
  <details>
  <summary><h3>D. Soal iterasi Picard pada persamaan integral sederhana</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — D. Soal iterasi Picard pada persamaan integral sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung u₁, u₂, u₃ dari persamaan integral Fredholm dan membandingkan faktor k teoritis dengan selisih supremum.</p>
  <h4>Poin bahasan</h4><p>u(t) = 1 + (1/4) ∫_0^1 t·u(s) ds; solusi eksak u(t) = 1 + (2/7)t.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada persamaan integral dengan kernel terpisah K(t, s) = t, iterasi Picard selalu konvergen ke fungsi linear eksak sesuai faktor kontraksi k = |λ|·M·(b − a) (Kreyszig, 1978, Bab 5, §5.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil u₀(t) = 1, hitung integral ∫_0^1 u_n(s) ds (berupa bilangan konstan!), lalu kalikan dengan t/4 dan tambahkan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>u₀ = 1 → u₁ = 1 + t/4 → ∫u₁ = 9/8 → u₂ = 1 + (9/32)t → ∫u₂ = 73/64 → u₃ = 1 + (73/256)t (menuju 1 + (2/7)t ≈ 1 + 0,2857t!). Latihan: Hitung ‖u₃ − u₂‖_∞ pada [0, 1] dan bandingkan dengan k·‖u₂ − u₁‖_∞.</p>
  <h4>Batas Cakupan</h4><p>Contoh tangan yang langsung memberi bentuk solusi eksak.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9.B dan 9.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira variabel integrasi s ikut terbawa keluar saat mengevaluasi hasil fungsi u_n(t).</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca log iterasi dan mendiagnosis divergensi</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — E. Latihan membaca log iterasi dan mendiagnosis divergensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis tiga cuplikan tabel log iterasi (konvergen cepat, konvergen lambat k = 0,95, dan divergen) untuk menyimpulkan penyebabnya.</p>
  <h4>Poin bahasan</h4><p>Rasio langkah |Δx_{n+1}|/|Δx_n|; identifikasi k mendekati 1 atau lebih besar dari 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio langkah empiris r_n = |x_{n+1} − x_n| / |x_n − x_{n−1}| memberi sinyal awal langsung apakah iterasi sedang kontraktif, melambat, atau divergen (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio 3 langkah berurutan: bila r_n → c kurang dari 1 (stabil); bila r_n ≈ 0,98 (sangat lambat, butuh ganti rumus); bila r_n ≥ 1 (divergen, perbaiki T!).</p>
  <h4>Contoh &amp; latihan</h4><p>Log: 1,0 → 2,5 → 0,4 → 4,2 → 12,1 menunjukkan rasio lebih besar dari 1 (divergen!). Log: 1,000 → 0,980 → 0,961 → 0,942 menunjukkan r_n ≈ 0,95 (sangat lambat!). Latihan: Tentukan nilai |T&#x27;(x*)| kira-kira dari log: 0,500 → 0,600 → 0,560 → 0,576 → 0,5696.</p>
  <h4>Batas Cakupan</h4><p>Keterampilan diagnostik komputasi praktis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira log yang melambat di angka 0,980 → 0,961 → 0,942 sudah mengalami divergensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita penyelesaian berulang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan skenario nyata seperti perhitungan bunga efektif, keseimbangan harga pasar, dan aliran jaringan menjadi masalah titik tetap Banach.</p>
  <details>
  <summary><h3>A. Membaca masalah keseimbangan sebagai x = T(x)</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — A. Membaca masalah keseimbangan sebagai x = T(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan variabel tetap (keseimbangan) dan mekanisme pembaruan harian/bulanan yang menjadi fungsi T(x) pada soal cerita.</p>
  <h4>Poin bahasan</h4><p>Posisi keseimbangan pasar; saldo tabungan tetap; tingkat pengembalian internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Model keseimbangan dinamis x_{n+1} = T(x_n) selalu stabil menuju satu titik keseimbangan unik jika laju umpan balik memenuhi faktor kontraksi k kurang dari 1 (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi besaran yang diperbarui tiap siklus (x), tulis rumus nilai siklus berikutnya (T(x)), lalu cek apakah |T&#x27;(x)| kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Skenario: Harga model jaring laba-laba p_{n+1} = 10 − 0,6·p_n! Di sini k = 0,6 kurang dari 1 sehingga harga berosilasi stabil menuju keseimbangan p* = 10/1,6 = 6,25! Latihan: Apa yang terjadi bila koefisien umpan balik dinaikkan dari 0,6 menjadi 1,2?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi ekonomi dan sistem dinamis sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4.B dengan dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan stabilitas k kurang dari 1 dan hanya menyelesaikan p = 10 − 1,2p secara aljabar tanpa mengecek dinamikanya.</p>
  </details>
  <details>
  <summary><h3>B. Kasus penghitungan tingkat suku bunga implisit</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — B. Kasus penghitungan tingkat suku bunga implisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan anuitas/bunga majemuk yang tak dapat diselesaikan aljabar tertutup menjadi iterasi kontraktif.</p>
  <h4>Poin bahasan</h4><p>Persamaan implisit r = T(r); verifikasi invariansi selang suku bunga [0, 0,2].</p>
  <h4>Definisi &amp; notasi</h4><p>Penentuan suku bunga efektif pada cicilan pinjaman umumnya tak memiliki solusi tertutup sehingga diselesaikan melalui iterasi titik tetap atau Newton pada selang suku bunga positif (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isolasi suku r di ruas kiri membentuk T(r), uji apakah citra selang [0,01; 0,2] tetap di dalamnya, lalu cek |T&#x27;(r)| kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model sederhana r = 0,05 + 0,2·r² pada [0; 0,5]: T([0; 0,5]) = [0,05; 0,1] ⊆ [0; 0,5] dan k = max |0,4r| = 0,2 kurang dari 1 → konvergen sangat cepat menuju r* ≈ 0,0505! Latihan: Lakukan 2 iterasi dari r₀ = 0,05 dan hitung batas galat a posteriori.</p>
  <h4>Batas Cakupan</h4><p>Contoh terapan finansial ringan tanpa detail akuntansi penuh.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi apakah suku bunga tetap berada di interval realistis (misal tidak bernilai negatif).</p>
  </details>
  <details>
  <summary><h3>C. Kasus distribusi beban/tegangan pada jaringan dua simpul</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — C. Kasus distribusi beban/tegangan pada jaringan dua simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan keseimbangan tegangan listrik atau arus data dua simpul menggunakan iterasi Jacobi dominan diagonal.</p>
  <h4>Poin bahasan</h4><p>Persamaan keseimbangan tiap simpul; pembuktian dominansi diagonal; interpretasi faktor k.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan keseimbangan linear di mana tiap simpul dipengaruhi lebih kuat oleh dirinya sendiri daripada tetangganya secara alami menghasilkan matriks dominan diagonal yang kontraktif (Kreyszig, 1978, Bab 5, §5.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis hukum keseimbangan per simpul, susun x_i = Σ b_{ij} x_j + c_i, lalu periksa jumlah bobot tetangga kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dua server yang saling membagikan 25% dan 30% beban masuknya: k = max(0,25; 0,30) = 0,30 kurang dari 1 → sistem pasti stabil menuju satu distribusi beban unik dalam beberapa langkah iterasi! Latihan: Hitung pengali galat k/(1 − k) untuk jaringan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi teknik dasar.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira jaringan dengan bobot saling berbagi masing-masing 50% (k = 1) dijamin konvergen cepat oleh Banach.</p>
  </details>
  <details>
  <summary><h3>D. Menafsirkan kriteria berhenti dalam satuan fisik nyata</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — D. Menafsirkan kriteria berhenti dalam satuan fisik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah toleransi nyata (misal &#x27;selisih harga ≤ Rp100&#x27; atau &#x27;galat suhu ≤ 0,01 °C&#x27;) menjadi syarat berhenti iterasi yang aman.</p>
  <h4>Poin bahasan</h4><p>Konversi ε fisik → ambang |x_n − x_{n−1}| ≤ ((1−k)/k)·ε.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria berhenti yang sah secara matematis selalu menyesuaikan toleransi fisik ε dengan faktor pengali (1 − k)/k agar galat sesungguhnya tidak melampaui batas (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan toleransi fisik ε dan faktor kontraksi k, hitung ambang langkah ((1 − k)/k)·ε, lalu jalankan iterasi sampai selisih berurutan jatuh di bawahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk keseimbangan harga p_{n+1} = 10 − 0,6p_n (k = 0,6) dengan toleransi ε = 0,05: ambang berhenti adalah (0,4/0,6)·0,05 ≈ 0,0333! Latihan: Berapa ambang berhenti bila toleransi diperketat menjadi ε = 0,001?</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan batas a posteriori dengan standar rekayasa.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5.B dan 12.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ε langsung sebagai batas selisih dua iterasi berurutan tanpa faktor (1 − k)/k.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat verifikasi model dalam ringkasan empat baris</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — E. Mencatat verifikasi model dalam ringkasan empat baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum keputusan penggunaan iterasi Banach untuk sebuah skenario dalam empat baris padat.</p>
  <h4>Poin bahasan</h4><p>Ruang &amp; Domain, Rumus T(x), Faktor k &amp; Kriteria Berhenti, Hasil &amp; Garansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan empat baris mendokumentasikan secara transparan mengapa algoritma iterasi terjamin konvergen ke satu solusi unik (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis: (1) X dan T(X)⊆X; (2) rumus T(x); (3) nilai k dan ambang berhenti; (4) jaminan unik + estimasi n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X = [0, 10] harga | T(p) = 10 − 0,6p | k = 0,6; berhenti bila |Δp| ≤ 0,033 | Unik p* = 6,25, galat ≤ 0,05. Latihan: Tulis ringkasan 4 baris untuk kasus jaringan dua server pada 15.C dengan ε = 0,01.</p>
  <h4>Batas Cakupan</h4><p>Standar komunikasi teknis ringkas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 16 (estimasi jumlah iterasi).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan jawaban akhir tanpa menyertakan faktor k maupun jaminan ketunggalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir banyak iterasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan logaritma pada batas galat a priori untuk menaksir jumlah iterasi minimal n yang menjamin galat kurang dari toleransi ε.</p>
  <details>
  <summary><h3>A. Menurunkan rumus logaritma untuk jumlah iterasi n</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — A. Menurunkan rumus logaritma untuk jumlah iterasi n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membalik pertidaksamaan a priori (kⁿ/(1 − k))·d(x₁, x₀) ≤ ε menggunakan logaritma guna menyelesaikan nilai n.</p>
  <h4>Poin bahasan</h4><p>n ≥ ln(ε(1 − k) / d(x₁, x₀)) / ln(k); tanda negatif ln(k) membalik arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari taksiran a priori Teorema Banach, jumlah iterasi minimal n yang menjamin d(x_n, x*) ≤ ε memenuhi n ≥ [ln(ε(1 − k)) − ln(d(x₁, x₀))] / ln(k) (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isolasi kⁿ ≤ ε(1 − k)/d(x₁, x₀), ambil ln di kedua sisi, lalu bagi dengan ln(k) (ingat ln(k) negatif sehingga arah pertidaksamaan berbalik menjadi ≥!).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 0,5, d(x₁, x₀) = 1, ε = 10⁻³: kⁿ ≤ 0,0005 → n ≥ ln(0,0005)/ln(0,5) ≈ 10,97 → wajib ambil pembulatan ke atas n = 11! Latihan: Hitung jumlah iterasi minimal n untuk k = 0,2, d(x₁, x₀) = 0,8, dan ε = 10⁻⁵.</p>
  <h4>Batas Cakupan</h4><p>Rumus perencanaan komputasi paling praktis di Buku 20.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda pertidaksamaan saat membagi dengan ln(k) yang bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>B. Mengamati sensitivitas n terhadap besar faktor k</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — B. Mengamati sensitivitas n terhadap besar faktor k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat secara dramatis mengapa menaikkan k dari 0,5 ke 0,9 atau 0,99 melipatgandakan jumlah iterasi hingga puluhan kali lipat.</p>
  <h4>Poin bahasan</h4><p>Tabel pembanding k = 0,1; 0,5; 0,8; 0,9; 0,99 untuk menyusutkan galat 10⁻⁶.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyaknya iterasi yang diperlukan agar kⁿ ≤ 10⁻⁶ berbanding terbalik dengan |ln(k)| ≈ 1 − k saat k mendekati 1 (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai −6·ln(10) / ln(k) ≈ 13,82 / |ln(k)| untuk setiap nilai k agar melihat biaya waktu komputasi per tambahan 6 digit presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menyusutkan kⁿ ≤ 10⁻⁶: k = 0,1 butuh 6 iterasi; k = 0,5 butuh 20; k = 0,8 butuh 62; k = 0,9 butuh 132; k = 0,99 butuh 1.375 iterasi! Latihan: Berapa iterasi yang dibutuhkan agar kⁿ ≤ 10⁻³ bila k = 0,95?</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan alasan kuat untuk mencari rumus T(x) dengan k sekecil mungkin.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan nilai praktis Bab 7.A (optimasi α).</p>
  <h4>Kesalahan umum</h4><p>Mengira beda k = 0,9 vs k = 0,99 hanya selisih sedikit pada jumlah iterasi.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir n memakai batas ruang kompak d(x₀, x*) ≤ diam(X)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — C. Menaksir n memakai batas ruang kompak d(x₀, x*) ≤ diam(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan alternatif lebih cepat n ≥ ln(ε / diam(X)) / ln(k) tanpa harus menghitung langkah pertama x₁.</p>
  <h4>Poin bahasan</h4><p>Batas kⁿ·diam(X) ≤ ε; mudah dihitung di kepala untuk estimasi kasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada selang tertutup [a, b], rumus n ≥ ln(ε / (b − a)) / ln(k) memberi estimasi awal konservatif yang sah tanpa menghitung iterasi pertama (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti d(x₀, x*) dengan panjang selang (b − a), isolasi kⁿ, lalu bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1] (b − a = 1) dengan k = 0,5 dan ε = 10⁻⁴: cukup n ≥ ln(10⁻⁴)/ln(0,5) ≈ 13,29 → n = 14! Latihan: Bandingkan hasil estimasi ini dengan rumus a priori bila ternyata |x₁ − x₀| = 0,25.</p>
  <h4>Batas Cakupan</h4><p>Trik estimasi cepat sebelum iterasi dimulai.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan nilai n = 13,29 ke bawah menjadi 13 sehingga gagal menjamin galat ≤ ε.</p>
  </details>
  <details>
  <summary><h3>D. Kapan n aktual jauh lebih kecil daripada taksiran Banach</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — D. Kapan n aktual jauh lebih kecil daripada taksiran Banach.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa ketika k dihitung dari batas global kasar sementara |T&#x27;(x*)| lokal jauh lebih kecil, iterasi aktual berhenti jauh lebih awal.</p>
  <h4>Poin bahasan</h4><p>Perbedaan k global vs |T&#x27;(x*)| lokal; kombinasi perencanaan a priori + pemutusan a posteriori.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas a priori selalu menjamin keamanan paling pesimis; di dalam eksekusi aktual, batas a posteriori menghentikan perhitungan begitu ketelitian target tercapai (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan n_max dari rumus a priori sebagai batas pengaman loop (mencegah loop tak hingga!), dan gunakan cek a posteriori sebagai syarat keluar lebih awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T(x) = cos(x) di [0, 1], k global = 0,8415 menaksir butuh ~50 iterasi untuk 10⁻⁴; padahal |T&#x27;(x*)| ≈ 0,674 sehingga secara aktual berhenti sekitar iterasi ke-23! Latihan: Mengapa tetap bijak memasang batas atas n_max pada program?</p>
  <h4>Batas Cakupan</h4><p>Praktik rekayasa algoritma numerik yang baik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5.D dan Bab 14.B.</p>
  <h4>Kesalahan umum</h4><p>Memaksa program selalu menjalankan seluruh 50 iterasi walau galat a posteriori sudah ≤ 10⁻⁶ pada langkah ke-23.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merencanakan anggaran iterasi tiga kasus</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — E. Latihan merencanakan anggaran iterasi tiga kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas atas jumlah iterasi n untuk tiga pasangan (k, d(x₁, x₀), ε) menggunakan rumus logaritma.</p>
  <h4>Poin bahasan</h4><p>Kasus cepat (k = 0,25), sedang (k = 0,6), dan lambat (k = 0,9); pembulatan ke atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembulatan ke atas (ceiling) pada n mutlak diperlukan karena jumlah iterasi harus bilangan bulat positif yang memenuhi ketaksamaan (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi tiap pasangan ke n = ⌈ln(ε(1 − k)/d(x₁, x₀)) / ln(k)⌉ lalu periksa ulang nilai kⁿ/(1 − k)·d(x₁, x₀) ≤ ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus 1 (k = 0,25; d₁ = 1; ε = 10⁻³): n = ⌈ln(0,00075)/ln(0,25)⌉ = ⌈5,19⌉ = 6 iterasi. Kasus 2 (k = 0,6; d₁ = 0,5; ε = 10⁻³): n = ⌈ln(0,0008)/ln(0,6)⌉ = ⌈13,96⌉ = 14 iterasi. Latihan: Hitung n untuk Kasus 3 (k = 0,9; d₁ = 0,5; ε = 10⁻³).</p>
  <h4>Batas Cakupan</h4><p>Latihan berhitung praktis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembulatan biasa (misal 13,2 → 13) alih-alih ceiling ⌈13,2⌉ = 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Titik tetap dan model</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau peran besar metode titik tetap Banach dalam sains dan menyiapkan kajian kasus persamaan tak linear terpadu pada Bab 18.</p>
  <details>
  <summary><h3>A. Prinsip &#x27;hampiri dulu, perbaiki kemudian&#x27; di algoritma modern</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — A. Prinsip &#x27;hampiri dulu, perbaiki kemudian&#x27; di algoritma modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan iterasi Banach dengan gagasan besar komputasi berulang: PageRank, metode relaksasi, dan pembelajaran tetap.</p>
  <h4>Poin bahasan</h4><p>Iterasi vektor probabilitas; kontraksi berbobot; konvergensi stabil ke satu distribusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma peringkat jaringan (seperti matriks transisi teredam dengan faktor damping α kurang dari 1) bekerja sebagai pemetaan kontraktif pada simpleks probabilitas dalam norma L¹ (Kreyszig, 1978, Bab 5, §5.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Modelkan pembaruan keadaan sebagai v_{n+1} = α·P·v_n + (1 − α)·u dengan 0 kurang dari α kurang dari 1; cek faktor kontraksi norma-1 tepat sama dengan α!</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan faktor damping α = 0,85, setiap pembaruan vektor peringkat menyusutkan jarak L¹ sebesar 0,85 sehingga selalu konvergen ke satu peringkat unik! Latihan: Mengapa tanpa faktor peredam (α = 1), keunikan dan konvergensi tidak lagi dijamin oleh Banach?</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi modern yang relevan dan mudah dipahami.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan jangkauan luas Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa algoritma PageRank butuh solusi matriks invers eksak untuk jutaan simpul.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa pemetaan dengan k kecil lebih tahan terhadap galat pembulatan</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — B. Mengapa pemetaan dengan k kecil lebih tahan terhadap galat pembulatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis efek galat pembulatan mesin δ di setiap iterasi: galat akumulatif tetap terkurung di dalam batas δ/(1 − k).</p>
  <h4>Poin bahasan</h4><p>x̃_{n+1} = T(x̃_n) + δ_n; batas atas galat akumulatif δ / (1 − k).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pemetaan kontraktif dengan faktor k kurang dari 1 dan galat pembulatan maksimum δ per langkah, galat total iterasi terhadap x* tidak pernah meledak dan dibatasi oleh δ/(1 − k) (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan ketaksamaan segitiga berantai pada |x̃_{n+1} − x*| ≤ k·|x̃_n − x*| + δ untuk memperoleh jumlah deret geometri δ/(1 − k).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika komputer membulatkan hingga δ = 10⁻¹² dan k = 0,5, maka galat pembulatan akhir tetap terkurung di bawah 2 × 10⁻¹² berapa juta kali pun iterasi diulang! Latihan: Hitung batas atas galat pembulatan akhir bila k = 0,99 dan δ = 10⁻¹².</p>
  <h4>Batas Cakupan</h4><p>Jembatan antara Banach murni dan kestabilan numerik.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira galat pembulatan δ selalu bertambah secara linear n·δ hingga merusak hasil iterasi panjang.</p>
  </details>
  <details>
  <summary><h3>C. Kapan beralih dari Banach ke metode Newton murni atau biseksi</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — C. Kapan beralih dari Banach ke metode Newton murni atau biseksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat panduan praktis pemilihan metode akar berdasarkan kemudahan menghitung turunan dan besarnya faktor k.</p>
  <h4>Poin bahasan</h4><p>Biseksi (tanpa turunan, k efektif = 0,5); Banach (sederhana, global); Newton (kuadratik lokal).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika faktor kontraksi Banach mendekati 1, beralih ke metode biseksi (dijamin menyusut 0,5 per langkah) atau Newton-Raphson (kuadratik lokal) memberikan konvergensi jauh lebih cepat (Burden dan Faires, 2011, Bab 2, §2.1–§2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: bila k ≤ 0,6 → Banach langsung bagus; bila k lebih besar dari 0,85 → pertimbangkan relaksasi α, biseksi, atau Newton.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(x) = eˣ − 3x di [0, 1], T₁(x) = eˣ/3 memberi k = 0,906 (lambat: butuh ~70 iterasi untuk 10⁻⁴), sementara biseksi hanya butuh 14 langkah dan Newton hanya ~4 langkah! Latihan: Kapan iterasi Banach tetap unggul dibandingkan metode Newton (sebutkan satu alasan)?</p>
  <h4>Batas Cakupan</h4><p>Keseimbangan pragmatis dalam komputasi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4.D dan Bab 7.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu metode terbaik untuk semua persamaan tanpa melihat nilai k.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpan jembatan menuju ruang Banach dan kalkulus lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — D. Menyimpan jembatan menuju ruang Banach dan kalkulus lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat peran Teorema Banach sebagai gerbang menuju Persamaan Diferensial Parsial, kontrol optimal, dan teori operator.</p>
  <h4>Poin bahasan</h4><p>Titik tetap sebagai inti bukti eksistensi-ketunggalan; generalisasi ruang Banach lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh pembuktian Teorema Titik Tetap Banach berlaku tanpa perubahan sedikit pun ketika ruang metrik lengkap diganti dengan ruang Banach atau ruang Hilbert (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup ganti notasi d(x, y) menjadi norma ‖x − y‖ untuk langsung memakai seluruh rumus Bab 3, 5, dan 16 pada ruang fungsi berdimensi tak hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator integral nonlinear Hammerstein u(t) = g(t) + ∫ K(t, s) f(s, u(s)) ds tetap dijamin punya solusi unik di C[a, b] memakai tepat kerangka yang sama! Latihan: Sebutkan dua sifat ruang (C[a, b], ‖·‖_∞) yang menjadi syarat berlakunya Banach.</p>
  <h4>Batas Cakupan</h4><p>Orientasi penutup menuju studi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup benang merah Buku 04 → 05 → 19 → 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira Teorema Banach hanya bekerja pada bilangan real dan vektor ℝⁿ.</p>
  </details>
  <details>
  <summary><h3>E. Menyiapkan kajian kasus titik tetap persamaan tak linier Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — E. Menyiapkan kajian kasus titik tetap persamaan tak linier Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan persamaan uji f(x) = x − 0,5·cos(x) − 0,3 = 0 pada [0, 1] beserta daftar audit lima langkah penuh untuk Bab 18.</p>
  <h4>Poin bahasan</h4><p>Persamaan x = 0,5·cos(x) + 0,3; lima tahap audit: invariansi, k, iterasi, galat, dan estimasi n.</p>
  <h4>Definisi &amp; notasi</h4><p>Kajian kasus terpadu pada persamaan x = 0,5·cos(x) + 0,3 menyatukan seluruh verifikasi teoritis dan numerik Buku 20 dalam satu contoh utuh (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan lima tahap: (1) uji X lengkap dan T(X)⊆X; (2) hitung k tajam; (3) jalankan 5 iterasi dari x₀ = 0,5; (4) hitung kedua batas galat dan ε = 10⁻⁴; (5) bandingkan dengan versi relaksasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji awal cepat: pada [0, 1], T(0) = 0,8 dan T(1) ≈ 0,5702 sehingga T([0, 1]) ⊆ [0, 1] dan |T&#x27;(x)| ≤ 0,5·sin(1) ≈ 0,4207! Latihan: Prediksikan apakah iterasi dari x₀ = 0,5 akan bergerak monoton atau berosilasi.</p>
  <h4>Batas Cakupan</h4><p>Transisi langsung ke Bab 18.</p>
  <h4>Keterkaitan</h4><p>Agenda penutup terukur Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Mengubah rumus T(x) di tengah kajian kasus tanpa memperbarui nilai k dan estimasi n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus titik tetap persamaan tak linier</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyelesaikan secara tuntas persamaan tak linear x = 0,5·cos(x) + 0,3 pada [0, 1] dari bukti syarat Banach hingga taksiran galat dan verifikasi akhir.</p>
  <details>
  <summary><h3>A. Audit syarat Banach: kelengkapan, invariansi, dan faktor k</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — A. Audit syarat Banach: kelengkapan, invariansi, dan faktor k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan keempat hipotesis Teorema Banach terpenuhi penuh oleh T(x) = 0,5·cos(x) + 0,3 pada X = [0, 1].</p>
  <h4>Poin bahasan</h4><p>X = [0, 1] lengkap; T turun monoton dari 0,8 ke 0,5702; k = 0,5·sin(1) ≈ 0,4207 kurang dari 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena X = [0, 1] adalah subruang tertutup dari ℝ yang lengkap, invariansi T([0, 1]) ⊆ [0, 1] dan k = 0,4207 kurang dari 1 langsung menjamin satu titik tetap unik (Kreyszig, 1978, Bab 5, Teorema 5.1-2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan (1) X tak kosong &amp; lengkap; (2) T&#x27;(x) = −0,5·sin(x) ≤ 0 sehingga T turun monoton dan T([0, 1]) = [T(1), T(0)] = [0,5702; 0,8] ⊆ [0, 1]; (3) k = max_{[0,1]} 0,5·sin(x) = 0,5·sin(1) ≈ 0,4207.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari nilai ujung T(0) = 0,8 dan T(1) ≈ 0,57015, seluruh citra T termuat jauh di dalam [0, 1]! Latihan: Hitung pengali batas galat a posteriori k/(1 − k) untuk k = 0,4207 (sekitar 0,7262).</p>
  <h4>Batas Cakupan</h4><p>Tahap 1 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2.A–2.B dan Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Menulis k = 0,5 alih-alih batas tajam k = 0,5·sin(1) ≈ 0,4207 (keduanya sah, namun 0,4207 lebih tajam!).</p>
  </details>
  <details>
  <summary><h3>B. Menjalankan lima iterasi Picard dari x₀ = 0,5</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — B. Menjalankan lima iterasi Picard dari x₀ = 0,5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung x₁ hingga x₅ serta mencatat penyusutan jarak langkah |x_n − x_{n−1}| dan rasio empirisnya.</p>
  <h4>Poin bahasan</h4><p>x₀ = 0,5; pola berosilasi (sebab T&#x27; negatif); konvergensi cepat ke x* ≈ 0,6867.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena T&#x27;(x*) ≈ −0,3170 negatif, barisan iterasi berosilasi bolak-balik mengapit titik tetap sejati x* dengan rasio penyusutan mendekati 0,317 (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi T(x_n) dengan minimal 5 desimal, hitung Δ_n = |x_n − x_{n−1}|, dan hitung rasio Δ_n / Δ_{n−1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan: x₀ = 0,50000 → x₁ = 0,73879 (Δ₁ = 0,23879) → x₂ = 0,66964 (Δ₂ = 0,06915) → x₃ = 0,69202 (Δ₃ = 0,02238) → x₄ = 0,68498 (Δ₄ = 0,00704) → x₅ = 0,68722 (Δ₅ = 0,00224); rasio Δ₅/Δ₄ ≈ 0,3182! Latihan: Hitung iterasi ke-6 (x₆) dan periksa nilai rasio Δ₆/Δ₅.</p>
  <h4>Batas Cakupan</h4><p>Tahap 2 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4.A–4.B dan Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan cos(x_n) ke 2 angka desimal sehingga merusak ketelitian di iterasi ke-4 dan ke-5.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung batas a priori, a posteriori, dan anggaran n untuk ε = 10⁻⁴</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — C. Menghitung batas a priori, a posteriori, dan anggaran n untuk ε = 10⁻⁴.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kedua batas galat pada n = 5 dan menghitung anggaran iterasi minimal agar galat dijamin ≤ 10⁻⁴.</p>
  <h4>Poin bahasan</h4><p>A priori (n=5); a posteriori (n=5); rumus logaritma n untuk ε = 10⁻⁴.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan menggunakan k = 0,4207 dan Δ₁ = 0,23879, rumus logaritma memberi batas atas pesimis jumlah iterasi sebelum program dijalankan (Kreyszig, 1978, Bab 5, §5.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan k = 0,4207, 1 − k = 0,5793, Δ₁ = 0,23879, dan Δ₅ = 0,00224 ke kedua rumus galat, lalu evaluasi n = ⌈ln(ε(1−k)/Δ₁)/ln(k)⌉.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 5: a priori = (0,4207⁵ / 0,5793)·0,23879 ≈ 0,00543; a posteriori = (0,4207 / 0,5793)·0,00224 ≈ 0,00163! Untuk target ε = 10⁻⁴: n = ⌈ln(0,0001·0,5793 / 0,23879) / ln(0,4207)⌉ = ⌈9,61⌉ = 10 iterasi! Latihan: Cek ulang apakah (0,4207¹⁰/0,5793)·0,23879 memang ≤ 10⁻⁴.</p>
  <h4>Batas Cakupan</h4><p>Tahap 3 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa membulatkan 9,61 ke atas menjadi 10.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan akhir satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — D. Menyusun laporan akhir satu tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh hasil audit, iterasi, galat, dan estimasi n untuk x = 0,5·cos(x) + 0,3 ke dalam satu tabel perbandingan bersih.</p>
  <h4>Poin bahasan</h4><p>Tabel ringkasan: syarat, x₀..x₅, a priori, a posteriori, n untuk 10⁻⁴.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan akhir terpadu memungkinkan seluruh jaminan teoritis dan bukti numerik diperiksa sekilas dalam satu pandangan (Burden dan Faires, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin seluruh angka terverifikasi dari 18.A–18.C ke dalam lima baris atribut (Syarat, Iterasi, Batas n=5, Estimasi ε=10⁻⁴, Kesimpulan).</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan: k = 0,4207 | x₅ = 0,68722 | a priori = 0,00543 | a posteriori = 0,00163 (3,4× lebih tajam!) | n_max(10⁻⁴) = 10 | Galat aktual |x₅ − 0,68668| ≈ 0,00054. Latihan: Verifikasi bahwa galat aktual 0,00054 benar berada di bawah batas a posteriori 0,00163 maupun a priori 0,00543.</p>
  <h4>Batas Cakupan</h4><p>Laporan penutup satu halaman kajian kasus.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai perkiraan x* tanpa mencantumkan batas galat terjaminnya.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi akhir dan jembatan ke Buku 21</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — E. Verifikasi akhir dan jembatan ke Buku 21.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh kompetensi titik tetap Banach tuntas dan memberi pratinjau transisi menuju Teorema Kategori Baire pada Buku 21.</p>
  <h4>Poin bahasan</h4><p>Checklist 3 butir akhir; rangkuman Banach + Picard; pratinjau Baire Category Theorem.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan ruang metrik yang menopang eksistensi titik tetap pada Buku 20 juga melahirkan Teorema Kategori Baire sebagai fondasi analisis fungsional pada Buku 21 (Munkres, 2000, Bab 7, §48).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa akhir: (1) uji lengkap, invariansi, dan k kurang dari 1; (2) jalankan iterasi &amp; rumus galat a priori/a posteriori; (3) bedakan tegas Banach vs Brouwer/Schauder.</p>
  <h4>Contoh &amp; latihan</h4><p>Jembatan ke Buku 21: di dalam ruang metrik lengkap seperti ℝ atau C[0, 1], irisan terhitung himpunan terbuka padat selalu padat (Teorema Baire) — memungkinkan kita membuktikan adanya sangat banyak fungsi kontinu yang tak terdiferensial di mana pun! Latihan: Sebutkan satu kesamaan syarat ruang utama antara Buku 20 (Banach) dan Buku 21 (Baire).</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 20 langsung ke Buku 21 (Teorema Kategori Baire).</p>
  <h4>Kesalahan umum</h4><p>Melangkah ke Buku 21 tanpa menguasai peran esensial kelengkapan ruang metrik.</p>
  </details>
</details>
