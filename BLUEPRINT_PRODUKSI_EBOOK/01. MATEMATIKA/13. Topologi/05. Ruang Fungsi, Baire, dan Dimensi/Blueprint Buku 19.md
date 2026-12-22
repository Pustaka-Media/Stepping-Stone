<h1>Ruang Fungsi: Konvergensi Titik-demi-Titik dan Teorema Ascoli</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika — Cabang 13. Topologi — Kelompok 05. Ruang Fungsi, Baire, dan Dimensi — Blueprint Buku 19 (18 bab, 91 subbab).</p>

<p><strong>Batas Cakupan:</strong> topologi konvergensi titik-demi-titik dan kompak pada ruang pemetaan, serta teorema Ascoli melalui keluarga ekuikontinu; konvergensi seragam serta ruang fungsi analisis menjadi milik cabang Calculus Buku 39, dan pemetaan kontraktif menjadi milik Buku 20.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Folland, G. B. (1999). <em>Real Analysis: Modern Techniques and Their Applications</em> (Ed. 2). Wiley.</li>
<li>Munkres, J. R. (2000). <em>Topology</em> (Ed. 2). Prentice Hall.</li>
<li>Rudin, W. (1976). <em>Principles of Mathematical Analysis</em> (Ed. 3). McGraw-Hill.</li>
<li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (Ed. 2). Oxford University Press.</li>
<li>Willard, S. (2004). <em>General Topology</em>. Dover Publications.</li>
</ul>

<h2>Daftar Bab Buku 19</h2>

<details>
<summary><h2>Bab 1: Gagasan ruang fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan himpunan pemetaan Y^X dan C(X, Y) sebagai ruang topologi di mana setiap &#x27;titik&#x27; adalah sebuah fungsi.</p>
  <details>
  <summary><h3>A. Fungsi sebagai titik di dalam sebuah ruang</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — A. Fungsi sebagai titik di dalam sebuah ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan sudut pandang baru: himpunan semua fungsi f: X → Y diperlakukan sebagai satu ruang topologi Y^X.</p>
  <h4>Poin bahasan</h4><p>Notasi Y^X dan C(X, Y); analogi vektor ℝⁿ = ℝ^{1..n}; kebutuhan memilih topologi yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan semua fungsi dari X ke Y dilambangkan Y^X dan identik dengan produk Cartesian Π_{x∈X} Y_x dengan Y_x = Y (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap fungsi f: X → Y, bayangkan nilainya f(x) sebagai koordinat ke-x; dengan demikian memilih topologi pada Y^X sama dengan memutuskan kapan dua fungsi dianggap &#x27;dekat&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang semua barisan bilangan real ℝ^ℕ merupakan contoh Y^X dengan X = ℕ dan Y = ℝ, sedangkan semua fungsi kontinu pada [0, 1] membentuk subhimpunan C([0, 1], ℝ) ⊂ ℝ^[0,1]. Latihan: Jelaskan mengapa fungsi f(x) = x² dan g(x) = x² + 0,01 dianggap &#x27;dekat&#x27; di [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Analisis ruang Banach/Hilbert lanjutan berada di cabang Calculus Buku 39.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan gagasan produk tak terhitung dari Buku 18 Bab 18.C.</p>
  <h4>Kesalahan umum</h4><p>Tetap memperlakukan f dan g sebagai grafik terpisah tanpa melihat keduanya sebagai dua titik di satu ruang.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa ada lebih dari satu topologi pada Y^X</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — B. Mengapa ada lebih dari satu topologi pada Y^X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa satu himpunan fungsi yang sama dapat memikul beberapa topologi berbeda tergantung pada seberapa ketat sifat limit yang ingin dijaga.</p>
  <h4>Poin bahasan</h4><p>Topologi titik-demi-titik, kompak-terbuka, dan seragam; pelestarian kontinuitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang fungsi Y^X, topologi yang lebih halus membuat kekonvergenan lebih sulit dicapai tetapi lebih banyak sifat (seperti kontinuitas) yang lestari (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua pertanyaan kunci: (1) apakah cukup f_n(x) → f(x) di tiap x? (2) apakah perlu f_n → f seragam di seluruh X atau di tiap himpunan kompak K ⊆ X?</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan f_n(x) = xⁿ pada [0, 1] konvergen titik-demi-titik ke fungsi loncat f(x) = 0 (x kurang dari 1), f(1) = 1, tetapi gagal konvergen seragam karena tidak ada fungsi kontinu yang bisa menjadi limit seragam dari f_n! Latihan: Hitung nilai sup_{x∈[0,1]} |f_n(x) − f(x)| untuk sembarang n ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi motivasi tiga topologi utama Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan sistematis di Bab 2–5.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya ada satu cara alami untuk mendefinisikan kedekatan antara dua fungsi.</p>
  </details>
  <details>
  <summary><h3>C. Meninjau kembali subruang fungsi kontinu C(X, Y)</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — C. Meninjau kembali subruang fungsi kontinu C(X, Y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memposisikan C(X, Y) sebagai subruang penting di dalam Y^X serta mencatat peran sifat kekompakan domain X.</p>
  <h4>Poin bahasan</h4><p>Definisi C(X, Y) ⊆ Y^X; perbedaan C([0, 1], ℝ) vs C(ℝ, ℝ); ketertutupan di bawah limit.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Y ruang metrik dan X kompak, setiap fungsi kontinu f: X → Y otomatis terbatas dan kontinu seragam sehingga C(X, Y) dapat dimetrisasi oleh metrik supremum (Rudin, 1976, Bab 7, Teorema 7.15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek terlebih dahulu apakah domain X kompak; bila ya, gunakan d_∞(f, g) = sup_{x∈X} d(f(x), g(x)); bila tidak, batasi perhatian ke himpunan kompak K ⊆ X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada C([0, 1], ℝ), jarak supremum antara f(x) = x dan g(x) = x² adalah max_{x∈[0,1]} |x − x²| = 0,25 (dicapai di x = 0,5). Sebaliknya pada C(ℝ, ℝ), jarak supremum antara f(x) = x dan g(x) = 0 adalah ∞! Latihan: Hitung d_∞(sin x, cos x) pada [0, π/2].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi terukur atau ruang L^p (Calculus Buku 39).</p>
  <h4>Keterkaitan</h4><p>Digunakan berulang pada Bab 3, Bab 5, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira metrik supremum tanpa pemotongan min(·, 1) selalu bernilai hingga pada C(ℝ, ℝ).</p>
  </details>
  <details>
  <summary><h3>D. Tiga pertanyaan utama Buku 19</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — D. Tiga pertanyaan utama Buku 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan alur besar: (1) topologi mana yang cocok, (2) kapan C(X, Y) tertutup, dan (3) kapan keluarga fungsi ℱ ⊆ C(X, Y) bersifat kompak.</p>
  <h4>Poin bahasan</h4><p>Pemilihan topologi; pelestarian kontinuitas; teorema Arzelà-Ascoli.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ruang metrik berdimensi tak hingga seperti C([0, 1], ℝ), sifat tertutup dan terbatas tidak lagi cukup untuk kekompakan; diperlukan syarat tambahan ekuikontinuitas (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan setiap bab Buku 19 ke salah satu dari tiga pertanyaan: Bab 2–5 (topologi), Bab 6–8 (ekuikontinuitas &amp; keterbatasan), Bab 9–18 (Ascoli, latihan, dan aplikasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada C([0, 1], ℝ), bola tertutup {f : ‖f‖_∞ ≤ 1} bersifat tertutup dan terbatas, tetapi barisan f_n(x) = xⁿ di dalamnya tidak memuat satu pun subbarisan yang konvergen seragam! Latihan: Mengapa bola satuan tertutup di ℝⁿ justru kompak sementara di C[0, 1] tidak?</p>
  <h4>Batas Cakupan</h4><p>Orientasi konseptual pembuka Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 18 ke Teorema Ascoli Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai Teorema Heine-Borel (tertutup + terbatas ⇒ kompak) secara langsung pada C[0, 1].</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengenali konvergensi barisan fungsi dasar</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — E. Latihan mengenali konvergensi barisan fungsi dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung limit titik-demi-titik dan jarak supremum untuk tiga barisan fungsi sederhana pada [0, 1].</p>
  <h4>Poin bahasan</h4><p>Limit f(x) = lim f_n(x); perhitungan d_∞(f_n, f); cek apakah limit tetap kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan (f_n) konvergen seragam ke f jika dan hanya jika lim_{n→∞} sup_{x∈X} d(f_n(x), f(x)) = 0 (Rudin, 1976, Bab 7, Definisi 7.7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Tetapkan x dan hitung f(x) = lim f_n(x). Langkah 2: Cari M_n = sup_x |f_n(x) − f(x)|. Langkah 3: Cek apakah M_n → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f_n(x) = x/n pada [0, 1], limitnya f(x) = 0 dan M_n = 1/n → 0 (seragam!). Untuk g_n(x) = x/(1 + nx) pada [0, ∞), limitnya g(x) = 0 dan M_n = 1/n → 0 (seragam!). Latihan: Hitung limit titik-demi-titik dan M_n untuk h_n(x) = nx/(1 + n²x²) pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Contoh berhitung pengantar sebelum topologi abstrak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan konvergensi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan h_n(x) = nx/(1 + n²x²) konvergen seragam ke 0 hanya karena h_n(0) = 0 dan h_n(x) → 0 untuk tiap x positif.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan terhadap Buku 20 dan Calculus Buku 39</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — F. Batas cakupan terhadap Buku 20 dan Calculus Buku 39.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas tegas bahwa Buku 19 fokus pada topologi ruang pemetaan dan teorema Ascoli, bukan teori L^p maupun kontraksi Banach.</p>
  <h4>Poin bahasan</h4><p>Buku 19: topologi titik, kompak-terbuka, Ascoli; Calculus 39: ruang Banach/L^p; Buku 20: titik tetap Banach.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Ascoli merupakan teorema kekompakan topologis pada ruang fungsi kontinu, terpisah dari teori kontraksi metrik lengkap pada Buku 20 (Munkres, 2000, Bab 7, §45–§47).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika soal menanyakan kekompakan relatif keluarga fungsi → gunakan Buku 19; jika menanyakan solusi iterasi f(x) = x → gunakan Buku 20; jika menanyakan konvergensi deret Fourier/L^p → gunakan Calculus Buku 39.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemilahan: membuktikan {sin(nx)/n : n ≥ 1} relatif kompak di C[0, 1] masuk Buku 19; menyelesaikan u(t) = 1 + ∫ u(s) ds lewat iterasi masuk Buku 20. Latihan: Klasifikasikan mana yang masuk Buku 19: (a) metrik pada ruang kompak-terbuka, (b) uji deret M Weierstrass untuk L².</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas antar buku tetap bersih.</p>
  <h4>Keterkaitan</h4><p>Penutup Bab 1 yang menautkan Buku 18 → 19 → 20.</p>
  <h4>Kesalahan umum</h4><p>Mengulang pembuktian ruang Hilbert atau deret Fourier secara penuh di dalam Buku 19.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Topologi konvergensi titik-demi-titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan topologi titik-demi-titik sebagai topologi produk pada Y^X dan membedah sifat basis, konvergensi, serta ketidakmetrisabilitasnya.</p>
  <details>
  <summary><h3>A. Definisi subbasis dan basis titik-demi-titik</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — A. Definisi subbasis dan basis titik-demi-titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk topologi titik-demi-titik pada Y^X memakai evaluasi di satu titik S(x, U) = {f ∈ Y^X : f(x) ∈ U}.</p>
  <h4>Poin bahasan</h4><p>Subbasis S(x, U); basis irisan berhingga ⋂_{i=1}^k S(x_i, U_i); identitas dengan topologi produk.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi konvergensi titik-demi-titik pada Y^X adalah topologi yang dibangkitkan oleh subbasis S(x, U) = {f ∈ Y^X : f(x) ∈ U} untuk tiap x ∈ X dan U terbuka di Y (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membentuk lingkungan dasar di sekitar fungsi f₀, pilih berhingga banyak titik x₁, ..., x_k ∈ X dan lingkungan terbuka U_i dari f₀(x_i) di Y, lalu kumpulkan semua f yang lewat di dalam jendela (x_i, U_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ^[0,1], lingkungan dasar ⋂_{i=1}^2 S(x_i, U_i) dengan x₁ = 0, U₁ = (−0,1; 0,1) dan x₂ = 1, U₂ = (0,9; 1,1) berisi semua fungsi yang melintas di dalam dua gerbang vertikal di x = 0 dan x = 1, dan boleh bernilai bebas di titik lain! Latihan: Tuliskan lingkungan dasar yang memaksa f(0,5) berada di (1, 2) dan f(1) berada di (−1, 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi lemah analisis fungsional (Calculus Buku 39).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung dengan topologi produk dari Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu lingkungan dasar titik-demi-titik dapat membatasi nilai fungsi di seluruh titik [0, 1] sekaligus.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa barisan konvergen di sini tepat konvergen titik-demi-titik</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — B. Mengapa barisan konvergen di sini tepat konvergen titik-demi-titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa f_n → f di topologi titik-demi-titik jika dan hanya jika f_n(x) → f(x) di Y untuk setiap x ∈ X.</p>
  <h4>Poin bahasan</h4><p>Bukti dua arah via proyeksi evaluasi e_x(f) = f(x); sifat kontinu e_x.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu barisan (f_n) konvergen ke f dalam topologi konvergensi titik-demi-titik jika dan hanya jika untuk setiap x ∈ X, barisan (f_n(x)) konvergen ke f(x) di Y (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah (⇒): gunakan kekontinuitasan peta evaluasi e_x(f) = f(x). Arah (⇐): untuk lingkungan dasar ⋂_{i=1}^k S(x_i, U_i), pilih N_i bagi tiap x_i lalu ambil N = max(N₁, ..., N_k).</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan f_n(x) = xⁿ pada [0, 1] konvergen titik-demi-titik ke fungsi indikator {1}: pada gerbang x₁ = 0,5 dan x₂ = 1, kita cukup ambil N besar sehingga (0,5)ⁿ masuk U₁ dan 1ⁿ = 1 masuk U₂! Latihan: Tentukan N = max(N₁, N₂) untuk x₁ = 0,5, x₂ = 0,8, dan ε = 0,05.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sembarang domain X dan ruang topologi Y.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama mengapa topologi ini disebut konvergensi titik-demi-titik.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai N pada bukti (⇐) tidak perlu seragam terhadap k titik gerbang x₁, ..., x_k (ia wajib seragam terhadap k yang berhingga!).</p>
  </details>
  <details>
  <summary><h3>C. Sifat Hausdorff dan ketidakmetrisabilitas saat X tak terhitung</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — C. Sifat Hausdorff dan ketidakmetrisabilitas saat X tak terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa sifat T₂ selalu diwarisi dari Y, namun sifat first-countable dan metrisabilitas runtuh saat X tak terhitung.</p>
  <h4>Poin bahasan</h4><p>T₂ diwarisi dari Y; gagal first-countable saat X tak terhitung dan |Y| ≥ 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi titik-demi-titik pada Y^X bersifat Hausdorff bila Y Hausdorff, tetapi tidak metrisabel apabila X tak terhitung dan Y memuat sedikitnya dua titik (Willard, 2004, Bab 10, §43).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk T₂: bila f ≠ g, ada x₀ ∈ X dengan f(x₀) ≠ g(x₀); pisahkan keduanya di Y oleh U, V lepas lalu gunakan S(x₀, U) dan S(x₀, V). Untuk menolak metrisabilitas: gunakan argumen diagonal Buku 18 Bab 9.C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ^[0,1], dua fungsi f(x) = 0 dan g(x) = x berbeda di x₀ = 1, sehingga S(1, (−0,5; 0,5)) dan S(1, (0,5; 1,5)) memisahkan keduanya. Namun karena [0, 1] tak terhitung, ℝ^[0,1] tidak metrisabel! Latihan: Mengapa pada ℝ^ℕ (X terbilang), topologi titik-demi-titik justru metrisabel?</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan hasil Buku 18 langsung ke ruang fungsi.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perbandingan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang ℝ^[0,1] metrisabel karena memenuhi sifat Hausdorff.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa C(X, Y) tidak tertutup di dalam topologi titik-demi-titik</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — D. Mengapa C(X, Y) tidak tertutup di dalam topologi titik-demi-titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa limit titik-demi-titik dari barisan fungsi kontinu bisa berubah menjadi fungsi diskontinu.</p>
  <h4>Poin bahasan</h4><p>Saksi klasik f_n(x) = xⁿ di [0, 1]; f_n kontinu namun limitnya loncat di x = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam Y^X dengan topologi konvergensi titik-demi-titik, subruang C(X, Y) umumnya tidak tertutup (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil barisan (f_n) di C([0, 1], ℝ) yang semakin curam menuju satu titik ujung atau tengah, hitung limit titik-demi-titiknya f, lalu tunjukkan f gagal kontinu di satu titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Selain f_n(x) = xⁿ, barisan g_n(x) = arctan(nx) pada [−1, 1] semuanya mulus C^∞, tetapi limit titik-demi-titiknya bernilai −π/2 (x negatif), 0 (x = 0), dan π/2 (x positif) — gagal kontinu di x = 0! Latihan: Cari limit titik-demi-titik dari h_n(x) = sinⁿ(x) pada [0, π].</p>
  <h4>Batas Cakupan</h4><p>Sifat kritis pendorong perlunya topologi lebih halus.</p>
  <h4>Keterkaitan</h4><p>Kontras langsung dengan Bab 3 (konvergensi seragam).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan setiap limit barisan fungsi kontinu pasti kembali kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca lingkungan dasar titik-demi-titik</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — E. Latihan membaca lingkungan dasar titik-demi-titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan menguji keanggotaan fungsi-fungsi tertentu dalam irisan berhingga subbasis S(x_i, U_i).</p>
  <h4>Poin bahasan</h4><p>Uji keanggotaan fungsi kuadrat, linear, sinus; pencarian fungsi &#x27;penyelinap&#x27; melalui gerbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap lingkungan dasar ⋂_{i=1}^k S(x_i, U_i) pada ℝ^ℝ hanya membatasi nilai fungsi di himpunan berhingga {x₁, ..., x_k} (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kandidat fungsi f pada tiap titik gerbang x_i, lalu periksa apakah semua nilai f(x_i) jatuh di dalam selang terbuka U_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji apakah f(x) = x² termasuk dalam S(0, (−1, 1)) ∩ S(2, (3, 5)): f(0) = 0 ∈ (−1, 1) dan f(2) = 4 ∈ (3, 5) → Ya! Bahkan fungsi g(x) = 1000·sin(πx/2) + x² pun tetap masuk karena nilainya di 0 dan 2 sama! Latihan: Konstruksikan satu fungsi kontinu f dengan f(0) = 0, f(1) = 0, namun f(0,5) = 100.</p>
  <h4>Batas Cakupan</h4><p>Memperkuat intuisi geometri &#x27;gerbang vertikal&#x27;.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan perbandingan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi yang berada di dalam lingkungan titik-demi-titik f₀ harus memiliki nilai tinggi maksimum dekat dengan f₀.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Topologi konvergensi seragam</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun topologi konvergensi seragam pada Y^X melalui metrik seragam terbatas d̄_∞, membuktikan ketertutupan C(X, Y), dan meninjau sifat kelengkapannya.</p>
  <details>
  <summary><h3>A. Metrik seragam terbatas ρ̄(f, g) = sup d̄(f(x), g(x))</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — A. Metrik seragam terbatas ρ̄(f, g) = sup d̄(f(x), g(x)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan metrik seragam yang selalu bernilai hingga meskipun domain X tidak kompak dan fungsi tak terbatas.</p>
  <h4>Poin bahasan</h4><p>Metrik terbatas d̄(a, b) = min(d(a, b), 1); supremum pada seluruh X; definisi ρ̄(f, g).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika (Y, d) ruang metrik, maka metrik seragam terbatas ρ̄(f, g) = sup_{x∈X} min(d(f(x), g(x)), 1) selalu merupakan metrik pada seluruh Y^X (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Potong jarak di Y dengan min(d, 1) agar pasti ≤ 1. Langkah 2: Ambil supremum atas semua x ∈ X. Langkah 3: Verifikasi bola terbuka B_ρ̄(f₀, ε) untuk 0 kurang dari ε kurang dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ^ℝ, untuk f(x) = x dan g(x) = x + 0,2 diperoleh ρ̄(f, g) = 0,2; sedangkan untuk h(x) = 2x diperoleh ρ̄(f, h) = 1 (karena |x| melampaui 1 saat x lebih besar dari 1). Latihan: Hitung ρ̄(x, x + sin(x)/4) pada seluruh garis ℝ.</p>
  <h4>Batas Cakupan</h4><p>Memakai metrik terpotong agar terdefinisi di seluruh Y^X tanpa batas kekompakan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep metrik terpotong dari Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Menulis d_∞(f, g) = sup_{x∈X} |f(x) − g(x)| pada ℝ tanpa memotong min(·, 1) sehingga jarak bisa bernilai ∞.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa C(X, Y) tertutup dalam topologi seragam</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — B. Mengapa C(X, Y) tertutup dalam topologi seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan Teorema Limit Seragam: limit seragam dari barisan fungsi kontinu selalu kembali kontinu.</p>
  <h4>Poin bahasan</h4><p>Argumen ε/3 yang klasik; peran ketidaktergantungan N terhadap x; ketertutupan C(X, Y).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Limit Seragam: jika (f_n) barisan fungsi kontinu X → (Y, d) yang konvergen seragam ke f, maka f kontinu (Munkres, 2000, Bab 2, Teorema 21.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan ε positif: (1) pilih N sehingga d(f_n(x), f(x)) kurang dari ε/3 bagi semua x; (2) pakai kontinuitas f_N di x₀ untuk memilih lingkungan U dengan d(f_N(x), f_N(x₀)) kurang dari ε/3; (3) gabungkan lewat ketaksamaan segitiga menjadi ε/3 + ε/3 + ε/3 = ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1], f_n(x) = √(x² + 1/n) semuanya kontinu dan memenuhi |f_n(x) − |x|| ≤ 1/√n → 0 seragam; akibatnya f(x) = |x| langsung terjamin kontinu. Latihan: Tunjukkan bahwa pada C([0, 1], ℝ), barisan polinom yang konvergen seragam ke f menjamin f kontinu.</p>
  <h4>Batas Cakupan</h4><p>Bukti ε/3 paling penting dalam analisis dan topologi.</p>
  <h4>Keterkaitan</h4><p>Kontras tajam terhadap Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai argumen ε/3 pada konvergensi titik-demi-titik (gagal karena N bergantung pada x!).</p>
  </details>
  <details>
  <summary><h3>C. Kelengkapan ruang metrik seragam saat Y lengkap</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — C. Kelengkapan ruang metrik seragam saat Y lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa apabila (Y, d) lengkap, maka seluruh Y^X maupun subruang tertutup C(X, Y) juga lengkap dalam metrik seragam.</p>
  <h4>Poin bahasan</h4><p>Barisan Cauchy seragam; limit titik-demi-titik via kelengkapan Y; bukti seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika (Y, d) adalah ruang metrik lengkap, maka (Y^X, ρ̄) dan subruang tertutup (C(X, Y), ρ̄) keduanya lengkap (Munkres, 2000, Bab 7, Teorema 43.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan Cauchy seragam (f_n): (1) untuk tiap x, (f_n(x)) Cauchy di Y sehingga punya limit f(x); (2) pada syarat Cauchy d(f_n(x), f_m(x)) kurang dari ε/2, biarkan m → ∞ untuk memperoleh sup d(f_n(x), f(x)) ≤ ε/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang C([0, 1], ℝ) dengan metrik supremum bersifat lengkap karena ℝ lengkap; sifat ini menjadi landasan utama untuk pembuktian titik tetap Banach pada persamaan integral di Buku 20! Latihan: Mengapa C([0, 1], ℚ) tidak lengkap dalam metrik supremum?</p>
  <h4>Batas Cakupan</h4><p>Kelengkapan dasar metrik sudah dibahas di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 04, Buku 19, dan Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira C([0, 1], ℝ) tetap lengkap bila metrik supremum diganti metrik integral L¹.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan konvergensi seragam pada domain kompak vs tak kompak</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — D. Perbedaan konvergensi seragam pada domain kompak vs tak kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan d_∞ langsung pada [a, b] dengan konvergensi seragam pada himpunan kompak (compact convergence).</p>
  <h4>Poin bahasan</h4><p>Pada X kompak, C(X, ℝ) punya metrik d_∞ tanpa potong; pada ℝ, ρ̄ lebih ketat dari konvergensi pada [−k, k].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi f_n(x) = x/n pada ℝ, f_n konvergen seragam pada setiap selang kompak [−M, M] tetapi tidak konvergen seragam pada seluruh ℝ (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selalu domain X: pada selang terbatas [a, b] uji sup_{[a,b]} |f_n − f|; pada ℝ penuh uji sup_{ℝ} |f_n − f| secara terpisah dari sup_{[−M, M]} |f_n − f|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f_n(x) = x/n: pada [−10, 10], sup |x/n| = 10/n → 0 (seragam di tiap kompak!); pada seluruh ℝ, sup |x/n| = ∞ (gagal seragam di ℝ!). Latihan: Cek apakah g_n(x) = e^{−x²/n} konvergen seragam ke 1 pada seluruh ℝ atau hanya pada tiap [−M, M].</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan transisi halus menuju topologi kompak-terbuka Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menguji konvergensi seragam pada ℝ dengan hanya mengecek satu selang besar [−1000, 1000].</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji konvergensi seragam memakai uji M</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — E. Latihan menguji konvergensi seragam memakai uji M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan jarak supremum ρ̄(f_n, f) dan penggunaan batas atas bebas-x (M_n → 0) pada empat barisan uji.</p>
  <h4>Poin bahasan</h4><p>Uji supremum; titik ekstrem turunan pertama bila perlu; deteksi kegagalan seragam lewat x_n bergerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menolak konvergensi seragam barisan (f_n) ke f, cukup temukan satu barisan titik uji (x_n) di X sedemikian sehingga d(f_n(x_n), f(x_n)) tidak menuju 0 (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika menduga seragam: cari batas atas |f_n(x) − f(x)| ≤ M_n → 0. Jika menduga gagal: cari titik puncak x_n (biasanya 1/n atau 1 − 1/n) dan substitusi ke |f_n(x_n) − f(x_n)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Uji f_n(x) = sin(x/n) pada ℝ. Pilih x_n = nπ/2: maka f_n(x_n) = sin(π/2) = 1 tidak menuju 0, jadi gagal seragam di ℝ! Latihan: Uji apakah g_n(x) = (sin(nx))/√n konvergen seragam ke 0 pada seluruh ℝ.</p>
  <h4>Batas Cakupan</h4><p>Latihan berhitung praktis.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan paket soal Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguji konvergensi seragam dengan hanya mengevaluasi pada titik tetap x = 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Membandingkan dua topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara langsung topologi konvergensi titik-demi-titik (τ_p) dan topologi konvergensi seragam (τ_u) dari sisi kehalusan, keterpisahan, dan sifat barisan.</p>
  <details>
  <summary><h3>A. Bukti inklusi tegas τ_p ⊆ τ_u (dan tegas saat X tak hingga)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — A. Bukti inklusi tegas τ_p ⊆ τ_u (dan tegas saat X tak hingga).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap lingkungan titik-demi-titik selalu memuat bola seragam, namun sebaliknya gagal saat X tak hingga.</p>
  <h4>Poin bahasan</h4><p>Inklusi τ_p ⊆ τ_u; saksi pemisah τ_u \ τ_p pada [0, 1]; kesamaan saat X berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada Y^X (Y metrik), topologi seragam τ_u selalu lebih halus daripada topologi titik-demi-titik τ_p; keduanya berimpit jika X berhingga (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk inklusi τ_p ⊆ τ_u: ambil gerbang S(x₀, U) dan fungsi f ∈ S(x₀, U), pilih ε sehingga B(f(x₀), ε) ⊆ U, lalu tunjukkan bola seragam B_ρ̄(f, ε) ⊆ S(x₀, U). Untuk arah balik saat X tak hingga: tunjukkan setiap gerbang berhingga membiarkan nilai di titik luar gerbang meloncat ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ^[0,1], bola seragam B_ρ̄(0, 0,5) tidak memuat satu pun lingkungan dasar titik-demi-titik karena tiap gerbang berhingga {x₁, ..., x_k} selalu mengizinkan suatu fungsi kontinu bernilai 1 di luar titik tersebut! Latihan: Mengapa pada ℝ^{1,2,3} (X berhingga), τ_p tepat sama dengan τ_u?</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan τ_p dan τ_u; kompak-terbuka masuk Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi tabel perbandingan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergensi titik-demi-titik lebih kuat (lebih halus) daripada konvergensi seragam.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan konvergensi barisan di τ_p vs τ_u</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — B. Perbandingan konvergensi barisan di τ_p vs τ_u.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyandingkan perilaku barisan yang sama di kedua topologi untuk melihat mana yang konvergen di keduanya vs di τ_p saja.</p>
  <h4>Poin bahasan</h4><p>Konvergen di τ_u ⇒ konvergen di τ_p; saksi xⁿ konvergen di τ_p gagal di τ_u.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena τ_p ⊆ τ_u, setiap barisan yang konvergen di τ_u otomatis konvergen di τ_p ke limit yang sama, sedangkan kebalikannya gagal (Willard, 2004, Bab 10, §43).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji barisan (f_n): cek limit titik-demi-titik f lebih dulu; bila ada, barulah hitung sup_x d(f_n(x), f(x)) untuk menilai apakah naik kelas ke τ_u.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan punuk g_n(x) pada [0, 1] dengan puncak 1 di x = 1/n dan 0 di luar (0, 2/n) konvergen titik-demi-titik ke 0, namun ρ̄(g_n, 0) = 1 untuk semua n → gagal di τ_u! Latihan: Beri satu contoh barisan di C([0, 1], ℝ) yang gagal konvergen bahkan di τ_p.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada barisan berindeks ℕ.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.B dan Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan barisan yang konvergen ke 0 di tiap titik pasti akhirnya bernilai kecil di seluruh domain.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan kekompakan dan himpunan tertutup di τ_p vs τ_u</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — C. Perbandingan kekompakan dan himpunan tertutup di τ_p vs τ_u.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip bahwa topologi lebih kasar (τ_p) memiliki lebih banyak himpunan kompak dan lebih sedikit himpunan tertutup.</p>
  <h4>Poin bahasan</h4><p>Kompak di τ_u ⇒ kompak di τ_p; tertutup di τ_p ⇒ tertutup di τ_u; contoh [0, 1]^[0,1].</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan teorema Tychonoff, himpunan [0, 1]^[0,1] kompak dalam topologi titik-demi-titik τ_p, namun gagal kompak dalam topologi seragam τ_u (Munkres, 2000, Bab 5, §37 dan Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat identitas kontinu id: (Y^X, τ_u) → (Y^X, τ_p): citra himpunan kompak tetap kompak, dan prapeta himpunan tertutup tetap tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan f_n(x) = xⁿ di [0, 1]^[0,1] memiliki titik akumulasi di τ_p (fungsi loncat), namun sama sekali tidak memiliki subbarisan konvergen di τ_u! Latihan: Mengapa himpunan C([0, 1], ℝ) tertutup di τ_u tetapi tidak tertutup di τ_p?</p>
  <h4>Batas Cakupan</h4><p>Hanya merujuk hasil Tychonoff tanpa mengulang pembuktiannya.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan tajam mengapa Teorema Ascoli (Bab 9) diperlukan untuk kekompakan di τ_u.</p>
  <h4>Kesalahan umum</h4><p>Mengira kekompakan sebuah keluarga fungsi tidak bergantung pada topologi yang dipilih pada Y^X.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan sifat metrisabel dan keterbilangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — D. Perbandingan sifat metrisabel dan keterbilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat ruang induk Y^X di τ_p (tak metrisabel saat X tak terhitung) vs τ_u (selalu metrisabel!).</p>
  <h4>Poin bahasan</h4><p>τ_u metrisabel oleh ρ̄; τ_u umumnya tidak separabel; kontras dengan τ_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang fungsi (C([0, 1], ℝ), τ_u) bersifat metrisabel dan separabel (via polinom rasional Weierstrass), sedangkan (ℝ^[0,1], τ_u) metrisabel namun tidak separabel (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan dua hal terpisah: sifat metrisabel (selalu Ya untuk τ_u) dan sifat separabel (Ya untuk C[0, 1], Tidak untuk semua fungsi ℝ^[0,1]).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ^[0,1] dengan τ_u, himpunan fungsi indikator {1_{x} : x ∈ [0, 1]} berisi tak terhitung banyak fungsi yang saling berjarak ρ̄ = 1, sehingga tak separabel meski metrisabel! Latihan: Mengapa C([0, 1], ℝ) dengan τ_u justru separabel?</p>
  <h4>Batas Cakupan</h4><p>Pemisahan jelas antara Y^X penuh dan subruang C(X, Y).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 18 dengan Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat &#x27;metrisabel&#x27; selalu otomatis membuat ruang fungsi menjadi separabel.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mencocokkan kebutuhan masalah dengan τ_p atau τ_u</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — E. Latihan mencocokkan kebutuhan masalah dengan τ_p atau τ_u.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah sebuah tuntutan seperti &#x27;limit fungsi kontinu harus kontinu&#x27; atau &#x27;kekompakan otomatis dari Tychonoff&#x27; menuntut τ_p atau τ_u.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan kontinuitas limit/integral → τ_u; kebutuhan kekompakan produk Tychonoff → τ_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan topologi ruang fungsi selalu menyeimbangkan dua hal: kemudahan memperoleh kekompakan (topologi kasar) vs kekokohan sifat limit (topologi halus) (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa target utama soal: bila ingin menukar limit dengan kontinuitas/integral, pilih τ_u; bila ingin memanfaatkan Tychonoff, pilih τ_p.</p>
  <h4>Contoh &amp; latihan</h4><p>Tuntutan: &#x27;Pastikan barisan fungsi kontinu f_n yang konvergen ke f memenuhi ∫f_n → ∫f pada [0, 1].&#x27; Pilih τ_u (seragam)! Latihan: Topologi mana yang menjamin [0, 1]^ℝ otomatis kompak?</p>
  <h4>Batas Cakupan</h4><p>Latihan keputusan konseptual.</p>
  <h4>Keterkaitan</h4><p>Mengantar jalan tengah terbaik: topologi kompak-terbuka Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih τ_p saat membutuhkan teorema penukaran limit dan integral tanpa syarat tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Topologi kompak-terbuka</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan topologi kompak-terbuka (compact-open topology) sebagai jembatan elegan antara titik-demi-titik dan seragam yang bekerja tanpa memerlukan metrik pada Y.</p>
  <details>
  <summary><h3>A. Definisi subbasis S(K, U) untuk K kompak dan U terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — A. Definisi subbasis S(K, U) untuk K kompak dan U terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk topologi kompak-terbuka pada C(X, Y) atau Y^X menggunakan himpunan kompak K ⊆ X sebagai pengganti titik tunggal.</p>
  <h4>Poin bahasan</h4><p>S(K, U) = {f : f(K) ⊆ U}; kasus khusus singleton K = {x}; inklusi τ_p ⊆ τ_co.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi kompak-terbuka τ_co pada C(X, Y) dibangkitkan oleh subbasis S(K, U) = {f ∈ C(X, Y) : f(K) ⊆ U} dengan K kompak di X dan U terbuka di Y (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membentuk lingkungan dasar di sekitar f₀, pilih berhingga banyak himpunan kompak K₁, ..., K_m ⊆ X dan terbuka U_i ⊇ f₀(K_i) di Y, lalu iris seluruh S(K_i, U_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena setiap singleton {x} adalah himpunan kompak, seluruh subbasis titik-demi-titik S({x}, U) otomatis masuk ke subbasis kompak-terbuka → τ_p ⊆ τ_co! Pada C(ℝ, ℝ), S([0, 1], (−1, 1)) memuat semua fungsi kontinu yang grafiknya di atas [0, 1] seluruhnya berada di dalam pita tinggi (−1, 1). Latihan: Tuliskan lingkungan S(K, U) yang mengapit f₀(x) = sin x di atas [0, π] dengan toleransi 0,1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi dasar dan hubungan dengan τ_p dan τ_u.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dan Bab 3 ke Teorema Ascoli Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira S(K, U) dapat didefinisikan dengan sembarang K tertutup (tanpa syarat kompak).</p>
  </details>
  <details>
  <summary><h3>B. Kaitan erat dengan konvergensi seragam pada himpunan kompak</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — B. Kaitan erat dengan konvergensi seragam pada himpunan kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa saat Y ruang metrik, topologi kompak-terbuka pada C(X, Y) tepat sama dengan topologi konvergensi kompak (compact convergence).</p>
  <h4>Poin bahasan</h4><p>Definisi konvergensi kompak; bukti τ_co = τ_cc pada C(X, Y); pengurangan ke τ_u saat X kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika (Y, d) ruang metrik, topologi kompak-terbuka pada C(X, Y) berimpit dengan topologi konvergensi seragam pada himpunan kompak; bila X kompak, keduanya berimpit dengan topologi seragam τ_u (Munkres, 2000, Bab 7, Teorema 46.8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menunjukkan f_n → f di τ_co: cukup ambil sembarang himpunan kompak K ⊆ X dan periksa apakah sup_{x∈K} d(f_n(x), f(x)) → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada C(ℝ, ℝ), barisan f_n(x) = x/n gagal konvergen di τ_u (seluruh ℝ), tetapi berhasil konvergen ke 0 di τ_co karena pada tiap kompak K ⊆ [−M, M], sup_{x∈K} |x/n| ≤ M/n → 0! Latihan: Tentukan apakah f_n(x) = ∑_{k=0}^n x^k/k! (deret eˣ) konvergen ke eˣ di (C(ℝ, ℝ), τ_co).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan kekuatan utama τ_co pada domain tak kompak seperti ℝ.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan rantai τ_p ⊆ τ_co ⊆ τ_u.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergensi di (C(ℝ, ℝ), τ_co) menuntut konvergensi seragam di seluruh ℝ.</p>
  </details>
  <details>
  <summary><h3>C. Kekontinuitasan peta evaluasi e(f, x) = f(x)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — C. Kekontinuitasan peta evaluasi e(f, x) = f(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui peran krusial sifat lokal kompak Hausdorff pada X untuk membuat peta evaluasi e: C(X, Y) × X → Y menjadi kontinu.</p>
  <h4>Poin bahasan</h4><p>Definisi evaluasi e(f, x) = f(x); syarat X lokal kompak Hausdorff; aplikasi pada homotopi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X lokal kompak Hausdorff, maka peta evaluasi e: C(X, Y) × X → Y kontinu saat C(X, Y) memakai topologi kompak-terbuka τ_co (Munkres, 2000, Bab 7, Teorema 46.10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk (f₀, x₀) dan terbuka U ∋ f₀(x₀): pakai kontinuitas f₀ dan lokal kompak X untuk memilih terbuka V memuat x₀ dengan penutup kompak cl(V) sehingga f₀(cl(V)) ⊆ U; maka S(cl(V), U) × V adalah lingkungan yang memetakan ke U.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada C([0, 1], ℝ) × [0, 1], karena [0, 1] kompak Hausdorff, peta (f, t) ↦ f(t) kontinu — sehingga bila f_n → f seragam dan t_n → t di [0, 1], pasti f_n(t_n) → f(t)! Latihan: Mengapa argumen yang sama gagal pada topologi titik-demi-titik τ_p?</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi pengenalan; penerapan homotopi penuh berada di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Alasan utama mengapa τ_co menjadi standar emas topologi aljabar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peta evaluasi e selalu kontinu pada sembarang domain X dan sembarang topologi fungsi.</p>
  </details>
  <details>
  <summary><h3>D. Rantai inklusi τ_p ⊆ τ_co ⊆ τ_u dan posisi tiap ruang</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — D. Rantai inklusi τ_p ⊆ τ_co ⊆ τ_u dan posisi tiap ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan posisi tepat τ_co di antara titik-demi-titik dan seragam pada C(X, Y).</p>
  <h4>Poin bahasan</h4><p>τ_p ⊆ τ_co ⊆ τ_u; τ_co = τ_u bila X kompak; τ_p = τ_co = τ_u bila X berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada C(X, Y) dengan Y metrik, selalu berlaku τ_p ⊆ τ_co ⊆ τ_u; keduanya di kanan menyatu bila X kompak (Willard, 2004, Bab 10, §43).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ukuran domain X: (1) berhingga → ketiganya sama; (2) kompak tak hingga → τ_p ⊂ τ_co = τ_u; (3) lokal kompak tak kompak (seperti ℝ) → τ_p ⊂ τ_co ⊂ τ_u.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada C(ℝ, ℝ): f_n(x) = xⁿ (untuk |x| ≤ 1) tidak dipakai di sini; gunakan g_n(x) = x/n untuk memisahkan τ_co dari τ_u, dan h_n(x) = max(0, 1 − n|x − 1/n|) untuk memisahkan τ_p dari τ_co! Latihan: Tentukan pasangan yang berimpit pada C([0, 1], ℝ).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan tiga topologi utama Buku 19.</p>
  <h4>Keterkaitan</h4><p>Langsung dirangkum di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa membedakan kondisi &#x27;X berhingga&#x27; dari &#x27;X kompak&#x27; saat menyamakan ketiga topologi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji himpunan kompak S(K, U) pada C(ℝ, ℝ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — E. Latihan menguji himpunan kompak S(K, U) pada C(ℝ, ℝ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih verifikasi apakah suatu fungsi dan barisan berada di dalam lingkungan kompak-terbuka S(K, U).</p>
  <h4>Poin bahasan</h4><p>Penentuan rentang sup/inf di atas K; uji konvergensi kompak pada 3 barisan di C(ℝ, ℝ).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f berada di dalam S(K, U) jika dan hanya jika citra f(K) seluruhnya termuat di U; bila U = (a, b), syaratnya adalah a kurang dari min_K f dan max_K f kurang dari b (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai minimum dan maksimum f pada domain kompak K (ingat teorema nilai ekstrem), lalu bandingkan dengan batas ujung terbuka U.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Cek apakah f(x) = x² ∈ S([−1, 2], (−0,5; 4,5)). Di [−1, 2], min f = 0 dan max f = 4, keduanya di dalam (−0,5; 4,5) → Ya! Latihan: Cek apakah g(x) = eˣ ∈ S([−2, 1], (0, 3)).</p>
  <h4>Batas Cakupan</h4><p>Latihan berhitung konkret.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek nilai f di kedua titik ujung K = [−1, 2] lalu lupa nilai minimum f(0) = 0 di tengah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Gagasan keluarga ekuikontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan syarat kunci dalam Teorema Ascoli: ekuikontinuitas (equicontinuity) sebagai keseragaman tingkat kontinuitas bagi satu keluarga fungsi ℱ.</p>
  <details>
  <summary><h3>A. Definisi ekuikontinuitas di satu titik x₀</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — A. Definisi ekuikontinuitas di satu titik x₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan syarat ε–δ di mana satu nilai δ bekerja serentak untuk seluruh fungsi f ∈ ℱ di sekitar titik x₀.</p>
  <h4>Poin bahasan</h4><p>Kuantor ∀ε ∃δ ∀f ∀x; perbedaan dengan kontinuitas biasa; contoh sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga fungsi ℱ dari ruang X ke ruang metrik (Y, d) disebut ekuikontinu di x₀ ∈ X jika untuk tiap ε positif ada lingkungan U dari x₀ sedemikian sehingga d(f(x), f(x₀)) kurang dari ε untuk semua x ∈ U dan semua f ∈ ℱ (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan urutan kuantor secara ketat: &#x27;ε diberi → pilih δ (boleh bergantung pada ε dan x₀, DILARANG bergantung pada f!) → uji semua x dengan d(x, x₀) kurang dari δ dan semua f ∈ ℱ&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluarga ℱ = {f_n(x) = sin(x) + c_n : c_n ∈ ℝ} ekuikontinu di setiap x₀ ∈ ℝ karena |f_n(x) − f_n(x₀)| = |sin x − sin x₀| ≤ |x − x₀|, sehingga δ = ε berlaku bagi semua n! Latihan: Mengapa keluarga {f_n(x) = nx : n ∈ ℕ} gagal ekuikontinu di x₀ = 0?</p>
  <h4>Batas Cakupan</h4><p>Ekuikontinuitas titik vs global dijelaskan berdampingan.</p>
  <h4>Keterkaitan</h4><p>Fondasi mutlak bagi Teorema Ascoli Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengizinkan δ bergantung pada indeks fungsi n saat membuktikan ekuikontinuitas.</p>
  </details>
  <details>
  <summary><h3>B. Ekuikontinuitas seragam dan peran kekompakan domain</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — B. Ekuikontinuitas seragam dan peran kekompakan domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa pada domain kompak X, ekuikontinuitas di setiap titik otomatis menguat menjadi ekuikontinuitas seragam (δ bebas dari x maupun f).</p>
  <h4>Poin bahasan</h4><p>Ekuikontinuitas di tiap x₀ pada K kompak ⇒ ekuikontinu seragam; analogi teorema Heine-Cantor.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ℱ ekuikontinu di setiap titik ruang metrik kompak X, maka ℱ ekuikontinu seragam pada X (Rudin, 1976, Bab 7, Teorema 7.25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap x ∈ X, pilih bola B(x, δ_x) untuk toleransi ε/2; ambil subliputan berhingga B(x_i, δ_{x_i}/2) dari X kompak; lalu tetapkan δ = min δ_{x_i}/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1] yang kompak, keluarga {x^α : α ∈ [1, 2]} ekuikontinu di tiap titik dan langsung ekuikontinu seragam dengan δ = ε/2! Latihan: Beri contoh keluarga di ℝ (tak kompak) yang ekuikontinu di setiap titik tetapi tidak ekuikontinu seragam (misal {x²}).</p>
  <h4>Batas Cakupan</h4><p>Hanya membutuhkan konsep kompak metrik dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira ekuikontinuitas di setiap titik selalu otomatis menghasilkan satu δ seragam pada domain tak kompak ℝ.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa ekuikontinuitas mencegah osilasi liar</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — C. Mengapa ekuikontinuitas mencegah osilasi liar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami secara visual bahwa keluarga ekuikontinu mengurung grafik semua anggota ℱ di dalam koridor seragam sehingga limit tak bisa meloncat.</p>
  <h4>Poin bahasan</h4><p>Intuisi &#x27;tak boleh makin curam&#x27;; kontras f_n(x) = sin(nx) dan xⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan ekuikontinuitas biasanya tampak dari kemiringan grafik atau amplitudo osilasi lokal yang membesar tanpa batas menuju ∞ (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari titik di mana fungsi berubah cepat (puncak/kemiringan curam); bila ada barisan titik x_n → x₀ sehingga |f_n(x_n) − f_n(x₀)| ≥ c positif tetap, simpulkan ℱ tidak ekuikontinu di x₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f_n(x) = sin(nx) di [0, π], untuk x_n = π/(2n) → 0 berlaku |f_n(x_n) − f_n(0)| = 1 untuk setiap n! Jadi {sin(nx)} gagal ekuikontinu di x₀ = 0. Latihan: Gunakan strategi titik x_n bergerak untuk menggagalkan ekuikontinuitas f_n(x) = xⁿ di x₀ = 1.</p>
  <h4>Batas Cakupan</h4><p>Membantu membaca sifat keluarga secara geometris.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam Bab 7 (teknik uji ekuikontinuitas).</p>
  <h4>Kesalahan umum</h4><p>Mengira keluarga yang terbatas seragam seperti {sin(nx)} (|f_n| ≤ 1) pasti bersifat ekuikontinu.</p>
  </details>
  <details>
  <summary><h3>D. Sifat pewarisan ekuikontinuitas ke penutup cl(ℱ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — D. Sifat pewarisan ekuikontinuitas ke penutup cl(ℱ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika keluarga ℱ ekuikontinu, maka penutupnya di dalam topologi titik-demi-titik maupun seragam tetap ekuikontinu.</p>
  <h4>Poin bahasan</h4><p>Batas tidak ketat ≤ ε; menjaga kuantor saat mengambil limit f_n → f; syarat wajib Ascoli.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ℱ ⊆ C(X, Y) ekuikontinu di x₀, maka penutup cl(ℱ) dalam topologi titik-demi-titik maupun kompak-terbuka tetap ekuikontinu di x₀ (Munkres, 2000, Bab 7, Lemma 45.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari d(f(x), f(x₀)) kurang dari ε/3 untuk semua f ∈ ℱ dan x ∈ U, ambil fungsi g ∈ cl(ℱ) dan hampiri g(x) serta g(x₀) dengan satu anggota f ∈ ℱ pada kedua titik tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Penutup dari keluarga ℱ = {f ∈ C[0, 1] : |f(x) − f(y)| ≤ 2|x − y|} tetap memenuhi ketaksamaan Lipschitz ≤ 2 sehingga tetap ekuikontinu! Latihan: Mengapa memakai toleransi ε/3 (bukan ε) penting saat mengambil hampiran untuk g ∈ cl(ℱ)?</p>
  <h4>Batas Cakupan</h4><p>Langkah teknis penting di dalam pembuktian Teorema Ascoli.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bukti Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mengambil limit titik-demi-titik bisa merusak batas Lipschitz ≤ M.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengenali ekuikontinuitas dari keluarga berparameter</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — E. Latihan mengenali ekuikontinuitas dari keluarga berparameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji empat keluarga berparameter pada [0, 1] (seperti {c·x}, {x + c}, {xⁿ}, dan {√(x + c)}) untuk menentukan mana yang ekuikontinu.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi cepat Ya/Tidak; penulisan δ(ε) atau saksi (x_n, f_n).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap keluarga berhingga fungsi kontinu selalu ekuikontinu, namun keluarga tak hingga menuntut kontrol keseragaman parameter (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah parameter masuk secara aditif/terbatas (biasanya Ya) atau memperbesar turunan/eksponen tak terbatas (biasanya Tidak).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1]: {x + c : c ∈ ℝ} ekuikontinu (δ = ε); {cx : |c| ≤ 5} ekuikontinu (δ = ε/5); {cx : c ∈ ℝ} gagal (ambil x_n = 1/n, c_n = n); {xⁿ : n ≥ 1} gagal di x₀ = 1. Latihan: Uji keluarga {√(x + 1/n) : n ≥ 1} pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Latihan pengenalan awal.</p>
  <h4>Keterkaitan</h4><p>Diperdalam oleh metode turunan &amp; integral di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan {x + c : c ∈ ℝ} gagal ekuikontinu hanya karena nilainya tidak terbatas!</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Memeriksa ekuikontinuitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan empat alat kerja utama untuk membuktikan ekuikontinuitas secara cepat: syarat Lipschitz seragam, batas turunan M, ketaksamaan integral, dan penolakan via titik x_n.</p>
  <details>
  <summary><h3>A. Uji syarat Lipschitz seragam</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — A. Uji syarat Lipschitz seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan satu konstanta Lipschitz L yang sama untuk seluruh f ∈ ℱ guna langsung menyimpulkan ekuikontinuitas seragam.</p>
  <h4>Poin bahasan</h4><p>d(f(x), f(y)) ≤ L·d(x, y) seragam; pilihan δ = ε/L; contoh 1-Lipschitz.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat L positif sehingga |f(x) − f(y)| ≤ L|x − y| untuk semua f ∈ ℱ dan semua x, y ∈ X, maka ℱ ekuikontinu seragam dengan δ = ε/L (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |f(x) − f(y)|, faktorkan |x − y| keluar, lalu pastikan konstanta L di depannya bebas dari indeks fungsi f.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluarga fungsi jarak {x ↦ d(x, A) : A ⊆ X tak kosong} semuanya 1-Lipschitz (|d(x, A) − d(y, A)| ≤ d(x, y)), sehingga otomatis ekuikontinu seragam dengan δ = ε! Latihan: Buktikan bahwa {sin(tx) : t ∈ [−3, 3]} ekuikontinu seragam pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Alat pembuktian tercepat di ruang metrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung aplikasi di Bab 10 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis L = |t| sebagai konstanta Lipschitz saat parameter t bebas berjalan menuju ∞.</p>
  </details>
  <details>
  <summary><h3>B. Uji batas turunan seragam |f&#x27;(x)| ≤ M</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — B. Uji batas turunan seragam |f&#x27;(x)| ≤ M.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Teorema Nilai Rata-Rata pada keluarga fungsi terdiferensial agar batas atas |f&#x27;| langsung melahirkan konstanta Lipschitz.</p>
  <h4>Poin bahasan</h4><p>Teorema Nilai Rata-Rata: |f(x) − f(y)| = |f&#x27;(ξ)|·|x − y| ≤ M|x − y|; contoh pada [a, b].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika setiap f ∈ ℱ terdiferensial pada selang I dan |f&#x27;(x)| ≤ M untuk semua x ∈ I dan semua f ∈ ℱ, maka ℱ ekuikontinu seragam pada I (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diferensialkan f ∈ ℱ terhadap x, cari batas atas mutlak M bagi |f&#x27;(x)| yang bebas dari x dan f, lalu tetapkan δ = ε/M.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk keluarga ℱ = {f_n(x) = cos(nx)/n : n ≥ 1} pada ℝ, turunannya f_n&#x27;(x) = −sin(nx) memenuhi |f_n&#x27;(x)| ≤ 1 untuk semua n dan x; akibatnya ℱ ekuikontinu seragam dengan δ = ε! Latihan: Uji ekuikontinuitas {arctan(x/n) : n ≥ 1} pada ℝ memakai turunan.</p>
  <h4>Batas Cakupan</h4><p>Hanya membutuhkan kalkulus satu variabel.</p>
  <h4>Keterkaitan</h4><p>Sangat efektif pada paket soal Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira |f_n&#x27;(x)| terbatas tidak perlu seragam terhadap n.</p>
  </details>
  <details>
  <summary><h3>C. Uji keluarga integral F(x) = ∫_a^x f(t) dt</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — C. Uji keluarga integral F(x) = ∫_a^x f(t) dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa mengintegralkan keluarga fungsi yang terbatas seragam (|f| ≤ M) selalu menghasilkan keluarga antiturunan yang ekuikontinu.</p>
  <h4>Poin bahasan</h4><p>|F(x) − F(y)| ≤ ∫_y^x |f(t)| dt ≤ M|x − y|; kaitan dengan operator integral Volterra/Fredholm.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 𝒢 adalah keluarga fungsi kontinu pada [a, b] dengan sup_{g∈𝒢} ‖g‖_∞ ≤ M, maka keluarga antiturunannya {x ↦ ∫_a^x g(t) dt : g ∈ 𝒢} bersifat M-Lipschitz sehingga ekuikontinu seragam (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua titik x, y ∈ [a, b], tulis selisih F(x) − F(y) sebagai integral dari y ke x, masukkan tanda mutlak ke dalam integral, lalu ganti |g(t)| dengan M.</p>
  <h4>Contoh &amp; latihan</h4><p>Operator T(g)(x) = ∫_0^x K(x, t) g(t) dt dengan |K(x, t)| ≤ 5 pada [0, 1]² mengubah bola satuan ‖g‖_∞ ≤ 1 menjadi keluarga ekuikontinu! Latihan: Berikan batas Lipschitz seragam untuk keluarga {x ↦ ∫_0^x cos(nt) dt : n ≥ 1} pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Jembatan klasik antara Ascoli dan persamaan integral.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung pada Bab 10 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa membatasi |g(t)| secara seragam sebelum menarik konstanta M keluar integral.</p>
  </details>
  <details>
  <summary><h3>D. Menolak ekuikontinuitas dengan barisan titik x_n → x₀</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — D. Menolak ekuikontinuitas dengan barisan titik x_n → x₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan teknik saksi bergerak untuk mematahkan ekuikontinuitas ketika konstanta Lipschitz meledak.</p>
  <h4>Poin bahasan</h4><p>Pemilihan x_n dan y_n dengan |x_n − y_n| → 0 namun |f_n(x_n) − f_n(y_n)| ≥ c positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga ℱ gagal ekuikontinu seragam jika terdapat ε₀ positif dan pasangan titik (x_n, y_n) dengan d(x_n, y_n) → 0 sehingga d(f_n(x_n), f_n(y_n)) ≥ ε₀ (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan tempat kemiringan atau frekuensi f_n membesar, pilih jarak |x_n − y_n| sebanding 1/n, lalu evaluasi selisih f_n untuk memperoleh konstanta bawah positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f_n(x) = xⁿ di [0, 1]: pilih x_n = 1 − 1/n dan y_n = 1. Maka |x_n − y_n| = 1/n → 0, sedangkan f_n(1) − f_n(1 − 1/n) = 1 − (1 − 1/n)ⁿ → 1 − 1/e ≈ 0,632! Jadi gagal ekuikontinu. Latihan: Cari saksi (x_n, y_n) untuk menolak ekuikontinuitas g_n(x) = e^{−nx} pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Teknik penolakan standar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi alat positif 7.A–7.C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek |f_n(x_n) − f_n(y_n)| di titik ujung tetap tanpa membiarkan |x_n − y_n| → 0.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memilih uji ekuikontinuitas paling singkat</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — E. Latihan memilih uji ekuikontinuitas paling singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan secara cepat apakah soal lebih tepat dikerjakan lewat Lipschitz, turunan, integral, atau saksi penolakan.</p>
  <h4>Poin bahasan</h4><p>Empat keluarga uji; pemilihan alat tercepat; bukti ringkas 2 kalimat.</p>
  <h4>Definisi &amp; notasi</h4><p>Memilih metode uji yang sesuai (Lipschitz, MVT, integral, atau saksi x_n) memotong panjang pembuktian hingga setengahnya (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai rumus f_n(x): ada tanda integral → 7.C; fungsi halus mudah diturunkan → 7.B; fungsi mutlak/jarak → 7.A; ada faktor n di dalam argumen atau pangkat → 7.D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: {sin(n²x)/n²} → pakai 7.B (|f_n&#x27;| = |cos(n²x)| ≤ 1!). {sin(nx)} → pakai 7.D (x_n = π/(2n)). {∫_0^x e^{−nt²} dt} → pakai 7.C (integran ≤ 1). Latihan: Pilih alat tercepat untuk {min(|x − c|, 1) : c ∈ ℝ} dan {x^n / n : n ≥ 1} pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis metode.</p>
  <h4>Keterkaitan</h4><p>Siap masuk syarat kedua Ascoli di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendiferensialkan fungsi |x − c| secara langsung padahal ia tak terdiferensial di x = c.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Keluarga terbatas seragam</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas syarat kedua Teorema Ascoli: keterbatasan titik-demi-titik (pointwise boundedness) dan keterbatasan seragam (uniform boundedness) beserta hubungannya melalui ekuikontinuitas.</p>
  <details>
  <summary><h3>A. Definisi terbatas titik-demi-titik vs terbatas seragam</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — A. Definisi terbatas titik-demi-titik vs terbatas seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dua tingkat keterbatasan: batas M_x yang boleh bergantung pada x vs satu batas M seragam untuk semua x.</p>
  <h4>Poin bahasan</h4><p>Pointwise bounded: ∀x ∃M_x ∀f |f(x)| ≤ M_x; uniform bounded: ∃M ∀x ∀f |f(x)| ≤ M.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga ℱ pada X menuju ℝ disebut terbatas titik-demi-titik jika untuk tiap x ∈ X himpunan {f(x) : f ∈ ℱ} terbatas, dan terbatas seragam bila ada satu M sehingga |f(x)| ≤ M bagi semua x dan f (Rudin, 1976, Bab 7, Definisi 7.22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan letak kuantor ∃M dan ∀x: jika M muncul sesudah ∀x maka hanya titik-demi-titik; jika M muncul sebelum ∀x maka seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (0, 1), keluarga {f_n(x) = 1/x : n = 1} (satu fungsi!) terbatas titik-demi-titik (ambil M_x = 1/x) namun tidak terbatas seragam! Latihan: Cek apakah keluarga {f_n(x) = n·xⁿ : n ≥ 1} pada (0, 1) terbatas titik-demi-titik, terbatas seragam, atau keduanya.</p>
  <h4>Batas Cakupan</h4><p>Bisa juga dinyatakan sebagai &#x27;prekompak di tiap x&#x27; untuk ruang metrik Y umum.</p>
  <h4>Keterkaitan</h4><p>Pasangan wajib ekuikontinuitas pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira keterbatasan titik-demi-titik selalu otomatis berarti terbatas seragam.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa ekuikontinuitas + terbatas titik-demi-titik ⇒ terbatas seragam</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — B. Mengapa ekuikontinuitas + terbatas titik-demi-titik ⇒ terbatas seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pada domain kompak, keduanya bergabung memaksa satu batas atas M global.</p>
  <h4>Poin bahasan</h4><p>Liputan berhingga bola B(x_i, δ); batas M = 1 + max M_{x_i}; syarat kompak mutlak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X ruang kompak dan ℱ ⊆ C(X, ℝ) ekuikontinu serta terbatas titik-demi-titik, maka ℱ terbatas seragam pada X (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih δ untuk ε = 1 dari ekuikontinuitas; tutupi X kompak dengan berhingga banyak B(x_1, δ), ..., B(x_k, δ); lalu untuk tiap x ∈ B(x_i, δ) pakai |f(x)| ≤ |f(x_i)| + 1 ≤ max M_{x_i} + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1], jika |f(0)| ≤ 5 dan semua f ∈ ℱ bersifat 2-Lipschitz, maka untuk semua x ∈ [0, 1] berlaku |f(x)| ≤ 5 + 2·1 = 7! Latihan: Tunjukkan mengapa pada domain tak kompak ℝ, keluarga {x + c : |c| ≤ 1} tetap ekuikontinu dan terbatas titik-demi-titik tetapi gagal terbatas seragam.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan mengapa versi Rudin dan versi Munkres dari Teorema Ascoli sama kuatnya.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat kekompakan domain saat menyimpulkan keterbatasan seragam.</p>
  </details>
  <details>
  <summary><h3>C. Generalisasi untuk ruang target metrik Y umum (relatif kompak)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — C. Generalisasi untuk ruang target metrik Y umum (relatif kompak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas syarat &#x27;terbatas&#x27; dari ℝ menjadi &#x27;penutup cl{f(x) : f ∈ ℱ} kompak di Y&#x27;.</p>
  <h4>Poin bahasan</h4><p>Peran Heine-Borel di ℝ; kebutuhan relatif kompak di ruang tak hingga dimensi seperti ℓ².</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang target metrik umum (Y, d), syarat keterbatasan titik-demi-titik diganti dengan syarat bahwa himpunan {f(x) : f ∈ ℱ} memiliki penutup kompak di Y untuk setiap x ∈ X (Munkres, 2000, Bab 7, Teorema 45.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek ruang target Y: bila Y = ℝⁿ cukup cek terbatas; bila Y umum (seperti ℓ² atau C[0, 1]) wajib pastikan cl{f(x)} kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Y = ℓ², barisan fungsi konstan f_n(x) = e_n (vektor basis ke-n) terbatas seragam (‖f_n‖ = 1) dan ekuikontinu (turunan 0!), tetapi tidak punya subbarisan konvergen karena {e_n} tidak relatif kompak di ℓ²! Latihan: Mengapa contoh ini tidak melanggar Teorema Ascoli?</p>
  <h4>Batas Cakupan</h4><p>Penekanan penting agar Ascoli tak salah dipakai pada target berdimensi tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap &#x27;terbatas + ekuikontinu&#x27; tetap menjamin kekompakan ketika ruang target Y adalah ℓ².</p>
  </details>
  <details>
  <summary><h3>D. Menangani keterbatasan seragam pada keluarga dengan konstanta geser</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — D. Menangani keterbatasan seragam pada keluarga dengan konstanta geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati mengapa menambahkan satu titik jangkar f(x₀) = c menyelamatkan kekompakan keluarga fungsi ber-turunan terbatas.</p>
  <h4>Poin bahasan</h4><p>Contoh {f ∈ C¹[0, 1] : f(0) = 0, |f&#x27;| ≤ 1}; pengurungan dalam [−1, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada selang [a, b], batas turunan |f&#x27;| ≤ M dan satu nilai awal terbatas |f(a)| ≤ K langsung menjamin |f(x)| ≤ K + M(b − a) (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Teorema Fundamental Kalkulus atau MVT: |f(x)| ≤ |f(x₀)| + M|x − x₀| untuk memperoleh satu batas M global.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluarga ℱ = {f ∈ C¹[0, 1] : f(0) = 0, |f&#x27;(x)| ≤ 3} terbatas seragam oleh 3 dan 3-Lipschitz, sehingga relatif kompak! Sebaliknya bila syarat f(0) = 0 dihapus, barisan konstan f_n(x) = n tidak punya subbarisan konvergen! Latihan: Tentukan batas seragam untuk {f ∈ C¹[−2, 2] : f(1) = 4, |f&#x27;(x)| ≤ 2}.</p>
  <h4>Batas Cakupan</h4><p>Pola klasik pada soal persamaan diferensial dan kalkulus variasi.</p>
  <h4>Keterkaitan</h4><p>Sering dipakai pada Bab 10 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat nilai awal terbatas |f(x₀)| ≤ K ketika mengklaim himpunan ber-turunan terbatas kompak.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengaudit keterbatasan empat keluarga fungsi</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — E. Latihan mengaudit keterbatasan empat keluarga fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan untuk empat keluarga fungsi apakah memenuhi terbatas titik-demi-titik, terbatas seragam, dan relatif kompak titik-demi-titik.</p>
  <h4>Poin bahasan</h4><p>Tabel 4 keluarga: {sin(nx)}, {n·sin(x/n)}, {x + c}, dan {e_n} di ℓ².</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan keterbatasan yang cermat langsung menyaring keluarga yang gagal sebelum menghabiskan waktu mengecek ekuikontinuitas (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua hal terpisah: (1) batas M_x pada satu titik tetap x₀; (2) supremum global M di seluruh domain X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1]: {n·sin(x/n)} → terbatas seragam oleh 1 (sebab |n·sin(x/n)| ≤ n·(x/n) = x ≤ 1!). {sin(nx)} → terbatas seragam oleh 1 (tetapi gagal ekuikontinu). Latihan: Cek apakah {f_n(x) = 1/(1 + n²x²) : n ≥ 1} terbatas seragam pada ℝ dan apakah ia ekuikontinu.</p>
  <h4>Batas Cakupan</h4><p>Latihan integratif sebelum Teorema Ascoli.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyangka faktor n di depan sin(x/n) otomatis membuat keluarga tidak terbatas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teorema Ascoli</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pernyataan lengkap Teorema Arzelà-Ascoli, alur pembuktian diagonal Cantor, serta varian untuk ruang kompak dan ruang lokal kompak.</p>
  <details>
  <summary><h3>A. Pernyataan resmi Teorema Arzelà-Ascoli (domain kompak)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — A. Pernyataan resmi Teorema Arzelà-Ascoli (domain kompak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan syarat perlu dan cukup bagi sebuah subhimpunan ℱ ⊆ C(X, ℝⁿ) untuk bersifat relatif kompak dalam topologi seragam.</p>
  <h4>Poin bahasan</h4><p>Dua versi ekuivalen: kekompakan ℱ (tertutup + terbatas + ekuikontinu) vs subbarisan konvergen seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Arzelà-Ascoli: Jika X ruang kompak Hausdorff dan ℱ ⊆ C(X, ℝⁿ), maka ℱ mempunyai penutup kompak dalam topologi seragam jika dan hanya jika ℱ terbatas titik-demi-titik (ekuivalen terbatas seragam) dan ekuikontinu (Munkres, 2000, Bab 7, Teorema 45.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan ℱ relatif kompak (atau setiap barisan punya subbarisan konvergen seragam): verifikasi (1) X kompak, (2) ℱ terbatas seragam, (3) ℱ ekuikontinu; untuk kompak penuh, tambahkan (4) ℱ tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluarga ℱ = {f ∈ C[0, 1] : |f(0)| ≤ 1 dan |f(x) − f(y)| ≤ 5|x − y|} tertutup, terbatas seragam oleh 6, dan ekuikontinu → oleh Arzelà-Ascoli, ℱ KOMPAK di C[0, 1]! Latihan: Sebutkan syarat tambahan agar himpunan tersebut tetap kompak bila diubah menjadi ℱ&#x27; = {f : |f(x) − f(y)| kurang dari 5|x − y|}.</p>
  <h4>Batas Cakupan</h4><p>Teorema puncak Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh Bab 3, 6, 7, dan 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah ℱ tertutup ketika diminta membuktikan ℱ kompak (bukan hanya relatif kompak!).</p>
  </details>
  <details>
  <summary><h3>B. Sketsa pembuktian arah (⇐) melalui argumen diagonal Cantor</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — B. Sketsa pembuktian arah (⇐) melalui argumen diagonal Cantor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur konstruksi subbarisan konvergen seragam memakai himpunan padat terhitung D dan proses diagonal.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: pilih D padat terhitung; Tahap 2: diagonalisasi di D; Tahap 3: perluas ke seragam memakai ekuikontinuitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang metrik kompak X, keberadaan subhimpunan padat terhitung D = {x₁, x₂, ...} memungkinkan ekstraksi subbarisan diagonal yang konvergen di setiap x_k, lalu ekuikontinuitas mengangkatnya menjadi konvergen seragam (Rudin, 1976, Bab 7, Teorema 7.25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Ekstrak subbarisan konvergen di x₁, lalu sub-subbarisan di x₂, dst. Langkah 2: Ambil barisan diagonal g_k = f_{k,k}. Langkah 3: Buktikan (g_k) Cauchy seragam memakai liputan berhingga B(x_i, δ) dan toleransi ε/3.</p>
  <h4>Contoh &amp; latihan</h4><p>Di tahap 3, untuk x ∈ B(x_i, δ): |g_n(x) − g_m(x)| ≤ |g_n(x) − g_n(x_i)| + |g_n(x_i) − g_m(x_i)| + |g_m(x_i) − g_m(x)| kurang dari ε/3 + ε/3 + ε/3 = ε! Latihan: Di langkah mana keterbatasan titik-demi-titik (Bolzano-Weierstrass) digunakan?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada ruang metrik kompak (bisa diperluas ke Hausdorff kompak via jaring).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran harmonis tiap hipotesis Ascoli.</p>
  <h4>Kesalahan umum</h4><p>Mengira diagonalisasi di ℚ ∩ [0, 1] saja sudah menjamin konvergensi seragam tanpa memakai ekuikontinuitas.</p>
  </details>
  <details>
  <summary><h3>C. Sketsa pembuktian arah (⇒): kompak ⇒ terbatas dan ekuikontinu</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — C. Sketsa pembuktian arah (⇒): kompak ⇒ terbatas dan ekuikontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa sifat kompak pada ℱ ⊆ C(X, ℝ) memaksa ℱ harus terbatas seragam dan ekuikontinu.</p>
  <h4>Poin bahasan</h4><p>Liputan bola terbuka jari-jari ε/3; subliputan berhingga {B(f_1, ε/3), ..., B(f_k, ε/3)}; δ = min δ_i.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ℱ kompak dalam (C(X, ℝ), τ_u), maka ℱ terbatas dan ekuikontinu karena berhingga banyak bola B(f_i, ε/3) sudah mewakili perilaku seluruh ℱ (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup ℱ dengan bola terbuka B_ρ̄(f, ε/3), ambil subliputan berhingga f₁, ..., f_k, lalu ambil δ = min(δ₁, ..., δ_k) dari kontinuitas masing-masing f_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sembarang f ∈ ℱ, ada f_i dengan ‖f − f_i‖_∞ kurang dari ε/3; akibatnya |f(x) − f(x₀)| ≤ ε/3 + |f_i(x) − f_i(x₀)| + ε/3 kurang dari ε bila d(x, x₀) kurang dari δ! Latihan: Gunakan langkah ini untuk membuktikan langsung bahwa {sin(nx) : n ≥ 1} tidak kompak di C[0, π].</p>
  <h4>Batas Cakupan</h4><p>Melengkapi sifat &#x27;jika dan hanya jika&#x27; dari Teorema Ascoli.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk membantah kekompakan secara cepat.</p>
  <h4>Kesalahan umum</h4><p>Mengira arah (⇒) hanya berlaku untuk domain selang [a, b] saja.</p>
  </details>
  <details>
  <summary><h3>D. Varian Teorema Ascoli pada domain tak kompak (topologi kompak-terbuka)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — D. Varian Teorema Ascoli pada domain tak kompak (topologi kompak-terbuka).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas Teorema Ascoli ke C(X, Y) dengan topologi kompak-terbuka τ_co pada ruang seperti X = ℝ.</p>
  <h4>Poin bahasan</h4><p>X lokal kompak Hausdorff; σ-kompak X = ⋃ K_m; konvergensi seragam pada tiap himpunan kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada C(X, Y) dengan topologi kompak-terbuka (X lokal kompak Hausdorff, Y metrik), ℱ memiliki penutup kompak jika dan hanya jika ℱ ekuikontinu dan {f(x) : f ∈ ℱ} relatif kompak di Y untuk setiap x ∈ X (Munkres, 2000, Bab 7, Teorema 47.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk X = ℝ, terapkan Ascoli biasa pada K_m = [−m, m] secara berturutan lalu jalankan satu langkah diagonalisasi tambahan melintasi indeks m = 1, 2, ...</p>
  <h4>Contoh &amp; latihan</h4><p>Keluarga {f_n(x) = sin(x + c_n) : c_n ∈ ℝ} pada C(ℝ, ℝ) ekuikontinu dan terbatas seragam oleh 1, sehingga relatif kompak di τ_co meskipun tidak terbatas di domain! Latihan: Cek apakah keluarga {f_n(x) = x + sin(x/n)} relatif kompak di (C(ℝ, ℝ), τ_co).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan secara penuh Bab 5 dan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam teorema eksistensi solusi PDB global.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti &#x27;topologi seragam&#x27; menjadi &#x27;topologi kompak-terbuka&#x27; saat memakai Ascoli pada ℝ.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merangkum syarat Ascoli dalam tiga cek</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — E. Latihan merangkum syarat Ascoli dalam tiga cek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan audit cepat tiga syarat (tertutup, terbatas seragam, ekuikontinu) untuk memvonis kompak atau tidak kompak.</p>
  <h4>Poin bahasan</h4><p>Cek 3 kotak: (1) Tertutup? (2) Terbatas? (3) Ekuikontinu?; perbedaan kompak vs relatif kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan satu saja dari tiga syarat (tertutup, terbatas, ekuikontinu) pada X kompak sudah cukup menggagalkan kekompakan ℱ di C(X, ℝ) (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi tiga kotak status (Ya/Tidak): jika semua Ya → kompak; jika (2) dan (3) Ya tetapi (1) Tidak → relatif kompak saja; bila (2) atau (3) Tidak → gagal keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ℱ = {f ∈ C[0, 1] : ‖f‖_∞ ≤ 1, f(0) = 0, |f(x) − f(y)| ≤ |x − y|} → Ya, Ya, Ya → kompak! Bila syarat |f(x) − f(y)| ≤ |x − y| diganti |f&#x27;| ≤ 1 (tanpa tutup di C¹) → tetap relatif kompak di C[0, 1] tetapi gagal kompak di C¹! Latihan: Tentukan status tiga kotak bagi bola terbuka {f ∈ C[0, 1] : ‖f‖_∞ kurang dari 1, |f&#x27;| ≤ 2}.</p>
  <h4>Batas Cakupan</h4><p>Alat kerja praktis sebelum Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pada latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan himpunan &#x27;relatif kompak&#x27; dengan himpunan &#x27;kompak&#x27;.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemakaian teorema Ascoli</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan daya guna Teorema Ascoli pada masalah nyata analisis: eksistensi solusi persamaan diferensial (Peano), operator integral kompak, dan ekstraksi subbarisan.</p>
  <details>
  <summary><h3>A. Aplikasi 1: Teorema eksistensi Peano untuk y&#x27; = f(x, y)</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — A. Aplikasi 1: Teorema eksistensi Peano untuk y&#x27; = f(x, y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana hampiran garis patah Euler membangun keluarga ekuikontinu terbatas sehingga Ascoli melahirkan solusi kontinu.</p>
  <h4>Poin bahasan</h4><p>Hampiran Euler y_n(x); batas |f| ≤ M pada persegi kompak; limit subbarisan memenuhi persamaan integral.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema eksistensi Peano menjamin solusi lokal bagi y&#x27; = f(x, y), y(x₀) = y₀ cukup dengan syarat f kontinu (tanpa Lipschitz!), dibuktikan langsung lewat Teorema Ascoli (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun barisan garis patah Euler y_n dengan kemiringan terbatas |f| ≤ M → tunjukkan terbatas seragam dan M-Lipschitz → ekstrak subbarisan konvergen seragam y_{n_k} → y memakai Ascoli → masukkan ke rumus integral.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika |f(x, y)| ≤ 2 pada persegi [0, 1] × [−2, 2] dengan y(0) = 0, maka seluruh kurva Euler berada di |y_n(x)| ≤ 2x ≤ 2 dan 2-Lipschitz; Ascoli langsung menjamin satu limit kontinu y! Latihan: Mengapa Peano hanya menjamin keberadaan solusi dan bukan ketunggalan (bandingkan y&#x27; = √|y|)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada peran topologis Ascoli, bukan teori lengkap PDB.</p>
  <h4>Keterkaitan</h4><p>Kontras menarik terhadap teorema Picard-Lindelöf (Buku 20).</p>
  <h4>Kesalahan umum</h4><p>Mengira Teorema Peano membutuhkan syarat f Lipschitz terhadap y.</p>
  </details>
  <details>
  <summary><h3>B. Aplikasi 2: Kekompakan citra operator integral Fredholm</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — B. Aplikasi 2: Kekompakan citra operator integral Fredholm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa operator integral T(g)(x) = ∫_a^b K(x, t) g(t) dt memetakan bola satuan menjadi himpunan relatif kompak di C[a, b].</p>
  <h4>Poin bahasan</h4><p>Kernel kontinu K(x, t) pada [a, b]² kompak; kontinuitas seragam K; cek terbatas dan ekuikontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator integral Fredholm dengan kernel kontinu K(x, t) pada [a, b]² adalah operator kompak pada C([a, b], ℝ) sebagai akibat langsung dari Teorema Ascoli (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ‖g‖_∞ ≤ 1: (1) batas |T(g)(x)| ≤ M(b − a) dengan M = max |K|; (2) pakai kontinuitas seragam K pada [a, b]² untuk memperoleh |K(x, t) − K(y, t)| kurang dari ε/(b − a) sehingga |T(g)(x) − T(g)(y)| kurang dari ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1]², kernel K(x, t) = e^{xt} terbatas oleh e dan kontinu seragam; maka {∫_0^1 e^{xt} g(t) dt : ‖g‖_∞ ≤ 1} terbatas oleh e dan ekuikontinu → relatif kompak! Latihan: Hitung batas atas |T(g)(x)| untuk K(x, t) = sin(x + t) pada [0, π] dengan ‖g‖_∞ ≤ 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan kekompakan citra; teori spektral operator kompak di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung Bab 7.C dan Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira operator identitas I(g) = g juga memetakan bola satuan C[0, 1] ke himpunan relatif kompak.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi 3: Mengekstrak subbarisan konvergen dari barisan terbatas di C¹</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — C. Aplikasi 3: Mengekstrak subbarisan konvergen dari barisan terbatas di C¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan batas pada ‖f_n‖_∞ dan ‖f_n&#x27;‖_∞ untuk menjamin adanya subbarisan yang konvergen seragam di C[0, 1].</p>
  <h4>Poin bahasan</h4><p>Penyematan C¹[0, 1] ↪ C[0, 1]; syarat |f_n| ≤ M dan |f_n&#x27;| ≤ L; tidak menjamin konvergen di C¹.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap barisan terbatas di norma C¹([a, b]) memiliki subbarisan yang konvergen seragam di C([a, b]) berdasarkan Teorema Ascoli (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan ‖f_n‖_∞ ≤ M memberi keterbatasan seragam, dan ‖f_n&#x27;‖_∞ ≤ L memberi L-Lipschitz (ekuikontinuitas); simpulkan ada subbarisan konvergen seragam ke fungsi kontinu f.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan f_n(x) = √((x − 0,5)² + 1/n) memenuhi |f_n| ≤ 1 dan |f_n&#x27;| ≤ 1, sehingga memuat subbarisan konvergen seragam ke f(x) = |x − 0,5| (kontinu, namun tidak C¹ di x = 0,5!). Latihan: Jelaskan apakah batas ‖f_n‖_∞ ≤ M dan ‖f_n&#x27;‖_∞ ≤ L menjamin limit f pasti terdiferensial di mana-mana.</p>
  <h4>Batas Cakupan</h4><p>Peringatan halus tentang bedanya konvergen di C⁰ vs C¹.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan kesalahan umum di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan limit seragam dari barisan di C¹ ber-turunan terbatas pasti tetap berada di C¹.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi 4: Masalah nilai ekstrem pada keluarga fungsi</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — D. Aplikasi 4: Masalah nilai ekstrem pada keluarga fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana kekompakan dari Ascoli menjamin suatu fungsional kontinu (seperti panjang kurva atau integral energi) mencapai minimumnya.</p>
  <h4>Poin bahasan</h4><p>Teorema Weierstrass abstrak: fungsional kontinu di ruang kompak mencapai min/max; contoh kurva terpendek.</p>
  <h4>Definisi &amp; notasi</h4><p>Di dalam sembarang ruang topologi, fungsi kontinu bernilai real pada himpunan kompak ℱ selalu mencapai nilai maksimum dan minimumnya (Munkres, 2000, Bab 3, Teorema 27.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk barisan peminimum (f_n) di ℱ, pakai Ascoli untuk mengekstrak subbarisan f_{n_k} → f* ∈ ℱ, lalu pakai kontinuitas fungsional untuk menyimpulkan f* adalah peminimum sejati.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada keluarga ℱ = {f ∈ C[0, 1] : f(0) = 0, f(1) = 1, |f(x) − f(y)| ≤ 2|x − y|} yang kompak, fungsional kontinu J(f) = ∫_0^1 f(x)² dx pasti mencapai minimum global di suatu f* ∈ ℱ! Latihan: Mengapa himpunan ℱ&#x27; tanpa batas Lipschitz bisa gagal mencapai minimum untuk J(f) = ∫_0^1 f(x)² dx dengan f(0) = 0, f(1) = 1?</p>
  <h4>Batas Cakupan</h4><p>Pengantar intuitif kalkulus variasi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan langsung kekompakan Ascoli.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan infimum suatu integral di atas ruang C[0, 1] selalu dicapai oleh sebuah fungsi kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merancang bukti eksistensi 3 langkah memakai Ascoli</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — E. Latihan merancang bukti eksistensi 3 langkah memakai Ascoli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih strukturisasi bukti eksistensi limit atau peminimum dalam tiga langkah baku: konstruksi, Ascoli, dan verifikasi limit.</p>
  <h4>Poin bahasan</h4><p>Kerangka 3 langkah; pengisian syarat terbatas + ekuikontinu; verifikasi akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagian besar bukti eksistensi non-konstruktif dalam analisis klasik mengikuti pola: (1) barisan hampiran, (2) ekstraksi subbarisan via Ascoli, (3) verifikasi sifat limit (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 3 butir singkat: (1) definisikan keluarga/barisan (f_n); (2) buktikan terbatas seragam &amp; ekuikontinu untuk memetik f_{n_k} → f; (3) tunjukkan f memenuhi sifat target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh singkat: untuk barisan f_n(x) = ∫_0^x sin(nt)/t dt yang dibatasi? Pakai g_n(x) = ∫_0^x cos(nt) dt: terbatas oleh 1, 1-Lipschitz → punya subbarisan konvergen seragam (malah konvergen ke 0!). Latihan: Susun kerangka 3 langkah untuk membuktikan adanya subbarisan konvergen seragam dari {f_n(x) = 1/(1 + (x − c_n)²) : c_n ∈ [0, 1]} pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Melatih penulisan argumen tingkat lanjut secara rapi.</p>
  <h4>Keterkaitan</h4><p>Penutup blok teori sebelum tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melompati langkah (3) dengan menganggap limit subbarisan otomatis mewarisi syarat tidak tertutup seperti f&#x27;(x) = 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel topologi pada ruang fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan perbandingan tiga topologi ruang fungsi (titik-demi-titik, kompak-terbuka, dan seragam) dalam satu tabel rujukan lima kolom.</p>
  <details>
  <summary><h3>A. Merumuskan kolom topologi, basis, konvergensi, dan kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — A. Merumuskan kolom topologi, basis, konvergensi, dan kekompakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan lima kolom tabel baku: Topologi, Basis/Subbasis, Arti Konvergensi Barisan, Sifat C(X, Y) Tertutup, dan Kriteria Kompak.</p>
  <h4>Poin bahasan</h4><p>Struktur 5 kolom baku; perbedaan domain kompak vs tak kompak; keterbacaan instan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyajian komparatif tiga topologi fungsi utama mencegah tertukarnya syarat kekompakan dan konvergensi (Munkres, 2000, Bab 7, §46–§47).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis lima judul kolom baku dan cantumkan syarat domain X (kompak vs lokal kompak) di setiap sel yang bergantung padanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris kerangka: Titik-demi-titik (τ_p) | S(x, U) | f_n(x) → f(x) tiap x | Tidak | Tychonoff (produk kompak). Latihan: Susun baris kerangka serupa untuk topologi kompak-terbuka (τ_co).</p>
  <h4>Batas Cakupan</h4><p>Kerangka rujukan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke 11.B–11.C.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan sifat pada domain X kompak dan domain ℝ dalam satu baris tanpa catatan.</p>
  </details>
  <details>
  <summary><h3>B. Mengisi baris τ_p, τ_co, dan τ_u pada domain kompak</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — B. Mengisi baris τ_p, τ_co, dan τ_u pada domain kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi tabel untuk kasus paling umum X = [0, 1] dan Y = ℝ di mana τ_co dan τ_u berimpit.</p>
  <h4>Poin bahasan</h4><p>Inklusi τ_p ⊂ τ_co = τ_u; status metrisabel, C(X, ℝ) tertutup, dan teorema kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada domain kompak metrik X, topologi kompak-terbuka tepat sama dengan topologi seragam, sehingga C(X, ℝ) menjadi ruang metrik lengkap (Munkres, 2000, Bab 7, Teorema 46.8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi kedua baris τ_co dan τ_u secara identik untuk X kompak dengan catatan eksplisit &#x27;(berimpit saat X kompak)&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris τ_u pada [0, 1]: d_∞(f, g) = sup |f − g| | seragam | C tertutup: Ya | Metrisabel: Ya | Kompak: Arzelà-Ascoli (tertutup, terbatas, ekuikontinu). Latihan: Tandai dua kolom yang berubah drastis saat berpindah dari τ_p ke τ_u pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kasus klasik X kompak.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat saat mengerjakan Bab 13 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa τ_p juga menjadikan C([0, 1], ℝ) ruang tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Mengisi baris τ_p, τ_co, dan τ_u pada domain ℝ (tak kompak)</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — C. Mengisi baris τ_p, τ_co, dan τ_u pada domain ℝ (tak kompak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan pemisahan tegas ketiga topologi saat domain diperbesar dari [0, 1] ke seluruh garis ℝ.</p>
  <h4>Poin bahasan</h4><p>Inklusi tegas τ_p ⊂ τ_co ⊂ τ_u; contoh barisan pemisah di tiap celah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada C(ℝ, ℝ), barisan x/n konvergen di τ_co namun gagal di τ_u, sedangkan barisan punuk h_n konvergen di τ_p namun gagal di τ_co (Willard, 2004, Bab 10, §43).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan satu barisan saksi pembeda tepat di antara baris τ_p–τ_co dan antara τ_co–τ_u.</p>
  <h4>Contoh &amp; latihan</h4><p>Saksi τ_p \ τ_co: f_n(x) = n·x·e^{−nx} pada [0, ∞) (titik-demi-titik ke 0, tapi puncak f_n(1/n) = e⁻¹ pada [0, 1]!). Saksi τ_co \ τ_u: g_n(x) = x/n. Latihan: Cek status metrisabilitas bagi ketiga topologi pada C(ℝ, ℝ) (ingat ℝ σ-kompak!).</p>
  <h4>Batas Cakupan</h4><p>Memperjelas keunggulan τ_co pada domain tak kompak.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5.B dan Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira pada C(ℝ, ℝ) topologi τ_co tidak metrisabel (sebenarnya metrisabel karena ℝ σ-kompak!).</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi konsistensi baris terhadap rantai τ_p ⊆ τ_co ⊆ τ_u</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — D. Verifikasi konsistensi baris terhadap rantai τ_p ⊆ τ_co ⊆ τ_u.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa seluruh sel tabel agar mematuhi aturan pewarisan inklusi: semakin halus topologi, semakin sulit konvergen/kompak dan semakin mudah tertutup.</p>
  <h4>Poin bahasan</h4><p>Audit 3 arah: konvergensi turun ke kiri; kompak turun ke kiri; tertutup naik ke kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kali τ₁ ⊆ τ₂, kekompakan dan konvergensi barisan turun dari τ₂ ke τ₁, sedangkan ketertutupan naik dari τ₁ ke τ₂ (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai tabel secara horizontal: pastikan bila kolom Kompak = Ya di τ_u maka pasti Ya di τ_co dan τ_p; bila Tertutup = Ya di τ_p maka pasti Ya di τ_co dan τ_u.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ada baris menulis &#x27;konvergen di τ_u namun tidak konvergen di τ_p&#x27;, audit langsung menandainya kontradiktif karena τ_p ⊆ τ_u! Latihan: Uji aturan yang sama pada klaim &#x27;ℱ kompak di τ_p maka pasti kompak di τ_u&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Disiplin verifikasi tabel.</p>
  <h4>Keterkaitan</h4><p>Menjamin keandalan tabel Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira ketertutupan himpunan turun dari topologi kasar ke halus secara terbalik.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memakai tabel untuk menyangkal klaim salah</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — E. Latihan memakai tabel untuk menyangkal klaim salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan baris tabel untuk menemukan saksi penyangkal instan bagi tiga klaim populer tentang ruang fungsi.</p>
  <h4>Poin bahasan</h4><p>Dugaan &#x27;C[0, 1] tertutup di τ_p&#x27;; &#x27;konvergen di tiap kompak ⇒ seragam di ℝ&#x27;; &#x27;terbatas di C[0, 1] ⇒ relatif kompak&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Pencarian saksi pada tabel sifat adalah metode tercepat untuk menolak pernyataan salah tentang ruang fungsi (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan premis dan konklusi, cocokkan pada baris tabel Bab 11.B–11.C, lalu tulis satu barisan saksi penyangkal.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim: &#x27;Setiap barisan yang konvergen seragam di setiap [−M, M] pasti konvergen seragam di ℝ.&#x27; Ditolak oleh saksi g_n(x) = x/n dari baris τ_co \ τ_u! Latihan: Berikan satu barisan saksi untuk menolak klaim &#x27;Setiap keluarga fungsi kontinu terbatas seragam di [0, 1] mempunyai subbarisan konvergen seragam&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Latihan penalaran cepat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menjawab tanpa mencantumkan barisan penyangkal konkret.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum ruang fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima jebakan konseptual tersering terkait konvergensi titik-demi-titik, ekuikontinuitas, dan penggunaan Teorema Arzelà-Ascoli.</p>
  <details>
  <summary><h3>A. Mengira terbatas + kontinu saja cukup untuk kekompakan (Heine-Borel)</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — A. Mengira terbatas + kontinu saja cukup untuk kekompakan (Heine-Borel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghapus kebiasaan memakai Heine-Borel pada ruang berdimensi tak hingga C[0, 1].</p>
  <h4>Poin bahasan</h4><p>Saksi bola satuan tertutup C[0, 1]; barisan {xⁿ} atau {sin(nx)}; perlunya ekuikontinuitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Bola tertutup {f ∈ C[0, 1] : ‖f‖_∞ ≤ 1} tertutup dan terbatas namun tidak kompak karena memuat barisan {sin(nx)} tanpa subbarisan konvergen seragam (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali ruangnya adalah C(X, ℝ) berdimensi tak hingga, otomatis tambahkan pengecekan &#x27;ekuikontinu&#x27; sebelum menyebut himpunan relatif kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Bahkan di dalam bola tertutup yang lebih kecil ‖f‖_∞ ≤ 1 dan f(0) = 0, barisan f_n(x) = xⁿ tetap tak punya subbarisan konvergen seragam! Latihan: Jelaskan mengapa pada C({1, 2, 3}, ℝ) bola satuan tertutup justru kompak.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan nomor satu dalam pengantar analisis fungsional.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.D dan Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;karena ℱ tertutup dan terbatas di C[0, 1], maka ℱ kompak&#x27;.</p>
  </details>
  <details>
  <summary><h3>B. Mengira limit titik-demi-titik fungsi kontinu pasti kontinu</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — B. Mengira limit titik-demi-titik fungsi kontinu pasti kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan anggapan dengan saksi klasik xⁿ di [0, 1] dan arctan(nx) di [−1, 1].</p>
  <h4>Poin bahasan</h4><p>C(X, ℝ) tak tertutup di τ_p; perlunya konvergensi seragam (atau Dini bila monoton kontinu).</p>
  <h4>Definisi &amp; notasi</h4><p>Limit titik-demi-titik dari barisan fungsi kontinu dapat diskontinu, sehingga pelestarian kontinuitas menuntut konvergensi seragam atau syarat tambahan seperti Teorema Dini (Rudin, 1976, Bab 7, Teorema 7.13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menarik kesimpulan f kontinu, uji dulu apakah sup |f_n − f| → 0 (atau apakah f_n monoton menuju f yang diketahui kontinu pada X kompak).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1], f_n(x) = xⁿ turun monoton dan masing-masing kontinu, namun limitnya tak kontinu → Teorema Dini pun tidak berlaku karena limitnya tidak diketahui kontinu! Latihan: Tunjukkan satu contoh barisan di [0, 1] yang gagal seragam namun limitnya tetap kontinu (saksi punuk!).</p>
  <h4>Batas Cakupan</h4><p>Memperjelas batas teorema limit.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.D dan Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menukar simbol lim_{x→x₀} dan lim_{n→∞} tanpa verifikasi konvergensi seragam.</p>
  </details>
  <details>
  <summary><h3>C. Salah membaca urutan kuantor ekuikontinuitas</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — C. Salah membaca urutan kuantor ekuikontinuitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dampak fatal jika δ diperbolehkan bergantung pada fungsi f ∈ ℱ.</p>
  <h4>Poin bahasan</h4><p>Bandingkan ∀f ∃δ (kontinu biasa) vs ∃δ ∀f (ekuikontinu); saksi {nx}.</p>
  <h4>Definisi &amp; notasi</h4><p>Menukar kuantor &#x27;∀ε ∃δ ∀f&#x27; menjadi &#x27;∀ε ∀f ∃δ&#x27; mereduksi ekuikontinuitas menjadi sekadar &#x27;setiap anggota ℱ kontinu&#x27;, yang langsung gagal pada {xⁿ} (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika membuktikan ekuikontinuitas, tuliskan rumus δ secara eksplisit hanya dari ε (dan x₀ bila lokal) — pastikan tidak ada simbol n atau f di dalam rumus δ!</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk {f_n(x) = nx} di x₀ = 0, menulis δ = ε/n adalah cacat karena n bergantung pada fungsi; tidak ada satu pun δ positif tunggal yang bekerja untuk semua n ∈ ℕ! Latihan: Periksa rumus δ = ε/3 untuk {sin(3x + n) : n ∈ ℕ} — sah atau cacat?</p>
  <h4>Batas Cakupan</h4><p>Disiplin kuantor mutlak pada analisis.</p>
  <h4>Keterkaitan</h4><p>Melindungi seluruh bukti Bab 6–9.</p>
  <h4>Kesalahan umum</h4><p>Memakai δ = ε/n saat diminta membuktikan ekuikontinuitas {nx}.</p>
  </details>
  <details>
  <summary><h3>D. Lupa syarat tertutup saat mengklaim ℱ kompak (bukan relatif kompak)</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — D. Lupa syarat tertutup saat mengklaim ℱ kompak (bukan relatif kompak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kesimpulan &#x27;cl(ℱ) kompak&#x27; dari &#x27;ℱ kompak&#x27; dalam penerapan Arzelà-Ascoli.</p>
  <h4>Poin bahasan</h4><p>Relatif kompak ≠ kompak; saksi bola terbuka dengan batas Lipschitz.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Arzelà-Ascoli menyatakan bahwa terbatas dan ekuikontinu menghasilkan penutup kompak (relatif kompak); untuk kekompakan penuh, ℱ wajib tertutup (Munkres, 2000, Bab 7, Teorema 45.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa dua kemungkinan saat menguji himpunan ℱ: apakah ketaksamaannya non-ketat (≤) sehingga tertutup, atau ketat (kurang dari) sehingga tidak tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan {f ∈ C[0, 1] : |f(0)| ≤ 1, |f(x) − f(y)| ≤ 2|x − y|} tertutup dan kompak; namun {f ∈ C[0, 1] : |f(0)| ≤ 1, |f(x) − f(y)| ≤ 2|x − y|, f(1) positif} tidak tertutup (limit bisa f(1) = 0!) sehingga hanya relatif kompak. Latihan: Tentukan apakah {f ∈ C¹[0, 1] : f(0) = 0, |f&#x27;| ≤ 1} tertutup di C[0, 1].</p>
  <h4>Batas Cakupan</h4><p>Pembedaan halus yang sering muncul di ujian.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Menjawab &#x27;kompak&#x27; pada soal padahal satu syarat himpunan menggunakan ketaksamaan ketat.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan syarat ruang target Y pada Teorema Ascoli umum</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — E. Mengabaikan syarat ruang target Y pada Teorema Ascoli umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan mengapa Ascoli gagal untuk target Y = ℝ^[0,1] atau Y = ℓ² bila hanya diberi syarat terbatas tanpa relatif kompak.</p>
  <h4>Poin bahasan</h4><p>Saksi konstan f_n(x) = e_n ∈ ℓ²; perlunya prekompak titik-demi-titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ruang target tak hingga dimensi seperti ℓ², himpunan terbatas {e_n} tidak relatif kompak sehingga ekuikontinuitas + terbatas gagal memberi subbarisan konvergen (Munkres, 2000, Bab 7, Teorema 45.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kodomain bukan ℝⁿ (misal Y = C[0, 1] atau ℓ²), wajib cek apakah penutup {f(x) : f ∈ ℱ} benar-benar kompak di Y untuk tiap x ∈ X.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan fungsi konstan f_n(t) = e_n (dari [0, 1] ke ℓ²) memenuhi ‖f_n(t)‖ = 1 dan |f_n(t) − f_n(s)| = 0 (sangat ekuikontinu!), namun ‖f_n − f_m‖_∞ = √2 untuk n ≠ m! Latihan: Mengapa syarat ini terpenuhi otomatis bila Y = ℝⁿ?</p>
  <h4>Batas Cakupan</h4><p>Menjaga ketepatan penerapan Ascoli umum.</p>
  <h4>Keterkaitan</h4><p>Menegaskan Bab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan versi ℝⁿ dari Ascoli secara membabi buta pada fungsi bernilai di ruang Hilbert ℓ².</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan konvergensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket soal latihan bertingkat untuk membedakan konvergensi titik-demi-titik, kompak-terbuka, dan seragam pada berbagai domain.</p>
  <details>
  <summary><h3>A. Soal barisan fungsi pada selang kompak [0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — A. Soal barisan fungsi pada selang kompak [0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji perhitungan limit titik-demi-titik f(x) dan jarak supremum M_n = sup |f_n − f| untuk tiga barisan uji.</p>
  <h4>Poin bahasan</h4><p>f_n(x) = xⁿ(1 − x), x/(1 + nx), dan n·x·(1 − x)ⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menentukan apakah barisan f_n konvergen seragam pada [0, 1], cukup cari titik maksimum M_n = max_{[0,1]} |f_n(x) − f(x)| menggunakan turunan pertama (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Hitung limit f(x). Langkah 2: Turunkan |f_n(x) − f(x)| untuk mencari titik kritis x_n ∈ (0, 1). Langkah 3: Evaluasi nilai puncak M_n dan cek lim M_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Uji f_n(x) = xⁿ(1 − x) pada [0, 1]. Limitnya f(x) = 0; turunan 0 memberi x_n = n/(n+1) dengan nilai puncak M_n = (n/(n+1))ⁿ·1/(n+1) ≤ 1/(n+1) → 0 → KONVERGEN SERAGAM! Latihan: Hitung titik puncak dan simpulkan status seragam untuk g_n(x) = n·x·(1 − x)ⁿ pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada selang kompak [0, 1].</p>
  <h4>Keterkaitan</h4><p>Menguji langsung Bab 1.E dan Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Mengecek nilai M_n hanya pada x = 0,5 tanpa mencari titik kritis x_n yang bergerak menuju 1.</p>
  </details>
  <details>
  <summary><h3>B. Soal barisan fungsi pada domain tak kompak ℝ dan [0, ∞)</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — B. Soal barisan fungsi pada domain tak kompak ℝ dan [0, ∞).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan konvergensi pada setiap selang kompak [−M, M] (τ_co) vs seluruh domain tak kompak (τ_u).</p>
  <h4>Poin bahasan</h4><p>Contoh x/(x + n), e^{−nx²}, dan sin(x + 1/n); pembedaan τ_co vs τ_u.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu barisan pada [0, ∞) dapat konvergen seragam pada tiap [0, M] tetapi gagal seragam pada [0, ∞) bila puncak bergerak menuju ∞ (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua kali: pertama batasi x ∈ [−M, M] untuk menguji τ_co; kedua biarkan x bebas di seluruh ℝ (atau pakai x_n = n) untuk menguji τ_u.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Uji f_n(x) = x/(x + n) pada [0, ∞). Limitnya f(x) = 0. Pada [0, M], sup ≤ M/n → 0 (konvergen di τ_co!). Pada [0, ∞), ambil x_n = n memberi f_n(n) = 0,5 → gagal di τ_u! Latihan: Uji status τ_p, τ_co, dan τ_u bagi g_n(x) = sin(x + 1/n) menuju sin(x) pada seluruh ℝ.</p>
  <h4>Batas Cakupan</h4><p>Memperlihatkan beda nyata τ_co vs τ_u.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3.D dan Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira sin(x + 1/n) gagal konvergen seragam di ℝ (padahal |sin(x+1/n) − sin x| ≤ 1/n → 0!).</p>
  </details>
  <details>
  <summary><h3>C. Soal penukaran limit dengan kontinuitas dan integral</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — C. Soal penukaran limit dengan kontinuitas dan integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan lim ∫_a^b f_n(x) dx = ∫_a^b lim f_n(x) dx sah dilakukan dengan memeriksa konvergensi seragam.</p>
  <h4>Poin bahasan</h4><p>Syarat konvergensi seragam pada [a, b]; saksi gagal penukaran (punuk tinggi n).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika (f_n) konvergen seragam ke f pada [a, b] dan tiap f_n kontinu (terintegralkan), maka ∫_a^b f_n(x) dx → ∫_a^b f(x) dx (Rudin, 1976, Bab 7, Teorema 7.16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah sup_{[a,b]} |f_n − f| → 0; bila gagal, hitung langsung kedua nilai ∫ f_n dan ∫ f untuk mengecek apakah keduanya tetap sama atau berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk segitiga punuk f_n pada [0, 1] dengan alas [0, 2/n] dan tinggi n: limit titik-demi-titiknya f = 0 (∫ f = 0), tetapi luas tiap segitiga ∫ f_n = 1/2·(2/n)·n = 1 → gagal ditukar! Latihan: Cek apakah lim_{n→∞} ∫_0^1 cos(x/n) dx dapat langsung ditukar menjadi ∫_0^1 1 dx = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas Teorema Konvergensi Terdominasi Lebesgue (Calculus).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan praktis utama mempelajari konvergensi seragam.</p>
  <h4>Kesalahan umum</h4><p>Menukar limit dan integral hanya karena f_n(x) → 0 di setiap titik.</p>
  </details>
  <details>
  <summary><h3>D. Soal memisahkan τ_p, τ_co, dan τ_u lewat saksi barisan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — D. Soal memisahkan τ_p, τ_co, dan τ_u lewat saksi barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih atau merancang barisan yang memenuhi tepat satu tingkat konvergensi tanpa naik ke tingkat berikutnya.</p>
  <h4>Poin bahasan</h4><p>Target: (1) τ_p saja; (2) τ_co tanpa τ_u; (3) gagal bahkan di τ_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap celah dalam rantai τ_p ⊂ τ_co ⊂ τ_u pada C(ℝ, ℝ) dapat dibedakan secara tegas oleh satu barisan fungsi eksplisit (Willard, 2004, Bab 10, §43).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk τ_p saja: buat punuk tinggi 1 di [0, 1/n] agar gagal di kompak [0, 1]. Untuk τ_co tanpa τ_u: buat punuk tinggi 1 di [n, n + 1] agar melarikan diri ke ∞!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh punuk lari ke ∞: f_n(x) = max(0, 1 − |x − n|) pada ℝ! Untuk tiap [−M, M] dan n lebih besar dari M + 1, f_n ≡ 0 di [−M, M] → konvergen di τ_co! Namun sup_ℝ f_n = f_n(n) = 1 → gagal di τ_u! Latihan: Rancang satu barisan di C(ℝ, ℝ) yang konvergen di τ_p tetapi gagal di τ_co.</p>
  <h4>Batas Cakupan</h4><p>Latihan perancangan contoh penyangkal.</p>
  <h4>Keterkaitan</h4><p>Memantapkan Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira punuk yang bergerak ke ∞ gagal konvergen di τ_co.</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan dan kunci verifikasi lengkap</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — E. Pembahasan dan kunci verifikasi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan format kunci 4 butir agar tiap jawaban uji konvergensi selalu menyertakan limit, M_n, dan putusan tiga topologi.</p>
  <h4>Poin bahasan</h4><p>Limit f; uji titik kritis/saksi x_n; putusan (τ_p, τ_co, τ_u).</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi lengkap sebuah barisan fungsi wajib mencantumkan rumus limit titik-demi-titik serta satu batas atas (untuk lulus) atau satu saksi x_n (untuk gagal) (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dalam format: (1) f(x) = ...; (2) τ_p = Ya/Tidak; (3) τ_co = Ya/Tidak (batas M_n atau saksi K); (4) τ_u = Ya/Tidak (batas M_n atau saksi x_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kunci: &#x27;g_n(x) = x/(1 + n²x²) di ℝ: f(x) = 0; τ_p = Ya; τ_co = Ya; τ_u = Ya karena puncak di x = 1/n bernilai 1/(2n) → 0.&#x27; Latihan: Tulis kunci 4 butir serupa untuk h_n(x) = nx/(1 + n²x²) di ℝ.</p>
  <h4>Batas Cakupan</h4><p>Standar jawaban mandiri.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Ascoli Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya menjawab &#x27;konvergen seragam&#x27; tanpa menuliskan nilai batas atas M_n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Ascoli</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan latihan pada verifikasi syarat ekuikontinuitas, keterbatasan, dan ketertutupan guna memutuskan kekompakan relatif keluarga fungsi.</p>
  <details>
  <summary><h3>A. Soal klasik keluarga berbatas turunan di C[0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — A. Soal klasik keluarga berbatas turunan di C[0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kekompakan relatif berbagai keluarga fungsi C¹[0, 1] dengan syarat nilai awal dan turunan.</p>
  <h4>Poin bahasan</h4><p>Batas |f(0)| ≤ 1, |f&#x27;| ≤ 2; variasi batas integral ∫|f&#x27;| ≤ 1 (hati-hati: gagal ekuikontinu!).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas L¹ pada turunan ∫|f&#x27;| ≤ 1 tidak menjamin ekuikontinuitas, berbeda dari batas seragam |f&#x27;| ≤ M atau batas L² ∫|f&#x27;|² ≤ M (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah batas pada f&#x27; berbentuk sup |f&#x27;| ≤ M (langsung Lipschitz), L² (pakai Cauchy-Schwarz: |f(x)−f(y)| ≤ √M·√|x−y|!), atau L¹ (cari saksi loncat!).</p>
  <h4>Contoh &amp; latihan</h4><p>Keluarga {f ∈ C¹[0, 1] : f(0) = 0, ∫_0^1 |f&#x27;(t)|² dt ≤ 4} memenuhi |f(x) − f(y)| ≤ 2√|x − y| (Hölder-1/2!) sehingga ekuikontinu dan terbatas oleh 2 → relatif kompak di C[0, 1]! Latihan: Beri saksi barisan untuk menunjukkan ∫_0^1 |f_n&#x27;(t)| dt ≤ 1 dan f_n(0) = 0 gagal relatif kompak.</p>
  <h4>Batas Cakupan</h4><p>Membandingkan secara tajam batas L^∞, L², dan L¹.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 7–9.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap batas integral pada |f&#x27;| otomatis menghasilkan ekuikontinuitas.</p>
  </details>
  <details>
  <summary><h3>B. Soal keluarga polinom dan fungsi trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — B. Soal keluarga polinom dan fungsi trigonometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kekompakan relatif keluarga {a_0 + a_1 x + ... + a_d x^d} berderajat terbatas dan keluarga {cos(kx)/k^α}.</p>
  <h4>Poin bahasan</h4><p>Derajat tetap d dengan |a_k| ≤ 1; ketergantungan α pada cos(kx)/k^α (α positif vs α = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk keluarga polinom berderajat ≤ d dengan koefisien terbatas, dimensi berhingga maupun Teorema Ascoli sama-sama menjamin kekompakan di C[0, 1] (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk {cos(kx)/k^α}: cek keterbatasan (butuh α ≥ 0) dan cek ekuikontinuitas (untuk α positif, |f_k(x)−f_k(y)| ≤ k^{1−α} gagal jika α kurang dari 1, namun di mana-mana tetap ekuikontinu karena limit seragamnya 0!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada {f_k(x) = cos(kx)/√k : k ≥ 1} di [0, 1]: meskipun |f_k&#x27;| = √k·|sin(kx)| → ∞, barisan ini konvergen seragam ke 0 sehingga {f_k} ∪ {0} kompak dan ekuikontinu! Latihan: Cek apakah keluarga semua polinom p(x) dengan ‖p‖_∞ ≤ 1 di [0, 1] (derajat bebas!) relatif kompak.</p>
  <h4>Batas Cakupan</h4><p>Contoh halus: |f_k&#x27;| → ∞ tetap bisa ekuikontinu bila amplitudo → 0!</p>
  <h4>Keterkaitan</h4><p>Meluruskan pemahaman syarat cukup vs perlu pada Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menolak ekuikontinuitas {cos(kx)/√k} hanya karena batas turunannya tak terbatas.</p>
  </details>
  <details>
  <summary><h3>C. Soal keluarga operator integral pada C[0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — C. Soal keluarga operator integral pada C[0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Ascoli pada himpunan citra T(B) dari operator integral dengan kernel kontinu atau kernel berbatas.</p>
  <h4>Poin bahasan</h4><p>Kernel K(x, t) = cos(x − t); kernel K(x, t) = min(x, t) (fungsi Green!); batas ‖g‖_∞ ≤ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator integral dengan kernel kontinu min(x, t) pada [0, 1]² memetakan bola satuan ‖g‖_∞ ≤ 1 ke himpunan yang terbatas seragam dan 1-Lipschitz sehingga relatif kompak (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis selisih |T(g)(x) − T(g)(y)| ≤ ∫_0^1 |K(x, t) − K(y, t)|·|g(t)| dt, gunakan |g(t)| ≤ 1, lalu taksir |K(x, t) − K(y, t)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk K(x, t) = min(x, t) dan ‖g‖_∞ ≤ 1: |min(x, t) − min(y, t)| ≤ |x − y|, sehingga |T(g)(x) − T(g)(y)| ≤ |x − y|·1 = |x − y| (1-Lipschitz!) dan |T(g)(x)| ≤ 1 → relatif kompak! Latihan: Tunjukkan bahwa K(x, t) = 1/(1 + x² + t²) pada [0, 1]² juga memetakan bola satuan ke himpunan relatif kompak.</p>
  <h4>Batas Cakupan</h4><p>Latihan standar analisis fungsional pengantar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendiferensialkan fungsi min(x, t) padahal sifat 1-Lipschitz langsung bekerja.</p>
  </details>
  <details>
  <summary><h3>D. Soal membedakan kompak vs relatif kompak pada himpunan ℱ</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — D. Soal membedakan kompak vs relatif kompak pada himpunan ℱ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketertutupan ℱ di dalam C[0, 1] untuk memutuskan apakah penutup wajib ditambahkan.</p>
  <h4>Poin bahasan</h4><p>Cek batas ketat vs tak ketat; cek syarat di dalam C¹ vs di dalam C⁰.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan tertutup di dalam ruang kompak selalu kompak, sedangkan syarat ketat (kurang dari) atau syarat keterdiferensialan umumnya gagal tertutup di C[0, 1] (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil barisan (f_n) di ℱ yang konvergen seragam ke f ∈ C[0, 1], lalu periksa apakah f masih memenuhi setiap syarat pendefinisi ℱ.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan ℱ = {f ∈ C[0, 1] : f(0) = 0, |f(x) − f(y)| ≤ |x − y|} kompak; jika ditambahkan &#x27;f adalah polinom&#x27;, maka ℱ masih relatif kompak namun tidak kompak (sebab fungsi |x − 0,5| bukan polinom!). Latihan: Tentukan apakah {f ∈ C[0, 1] : ‖f‖_∞ ≤ 1, |f(x) − f(y)| ≤ |x − y|, f(0) ≠ 0} kompak.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketelitian definisi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9.E dan Bab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah limit seragam polinom harus tetap berupa polinom.</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit bukti Ascoli yang tidak lengkap</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — E. Latihan audit bukti Ascoli yang tidak lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan celah pada argumen yang mengklaim kekompakan memakai Ascoli tanpa memverifikasi semua syarat.</p>
  <h4>Poin bahasan</h4><p>Domain tak kompak dipakai dengan τ_u; lupa cek terbatas; lupa cek ekuikontinu; lupa cek tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Penerapan sah Teorema Ascoli mewajibkan verifikasi eksplisit empat elemen: domain/topologi, keterbatasan seragam, ekuikontinuitas, dan (bila mengklaim kompak) ketertutupan (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa draf argumen menggunakan daftar periksa 4 butir, beri tanda pada syarat yang hilang, lalu tulis ulang kalimat penutup yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Draf cacat: &#x27;Pada ℝ, keluarga {sin(nx)/n} ekuikontinu dan terbatas sehingga menurut Ascoli relatif kompak di topologi seragam.&#x27; Perbaikan: ℝ tidak kompak! Ia relatif kompak di τ_co (dan kebetulan di τ_u juga karena konvergen seragam ke 0, tapi bukan langsung dari Ascoli pada ℝ!). Latihan: Audit klaim &#x27;{e^{−nx} : n ≥ 1} kompak di C[0, 1]&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Mengasah ketajaman pembuktian.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menerima penggunaan Ascoli pada ℝ untuk τ_u tanpa cek tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita memilih keluarga fungsi rapi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan skenario sinyal, profil suhu, dan kendali sistem menjadi model keluarga fungsi terbatas serta ekuikontinu agar memiliki solusi/limit yang stabil.</p>
  <details>
  <summary><h3>A. Membaca batasan laju perubahan sebagai ekuikontinuitas</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — A. Membaca batasan laju perubahan sebagai ekuikontinuitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan syarat fisik seperti &#x27;kecepatan perubahan suhu maksimal 2 °C per menit&#x27; menjadi syarat Lipschitz seragam.</p>
  <h4>Poin bahasan</h4><p>Laju terbatas → |f&#x27;(t)| ≤ M → ekuikontinu; rentang alat ukur → terbatas seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam pemodelan fisik kontinu, batas maksimum laju perubahan (slew-rate limit) merupakan wujud nyata dari syarat Lipschitz seragam dan ekuikontinuitas (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari dua besaran pada soal cerita: (1) rentang batas nilai (→ terbatas seragam); (2) laju perubahan maksimum per satuan waktu (→ Lipschitz seragam/ekuikontinu).</p>
  <h4>Contoh &amp; latihan</h4><p>Skenario: Sensor suhu pada [0, 60] menit mengukur nilai antara 20–80 °C dengan laju perubahan maks 1,5 °C/menit. Semua kurva suhu yang mungkin berada dalam keluarga kompak di C[0, 60]! Latihan: Sebutkan apa yang hilang jika batas laju perubahan 1,5 °C/menit dicabut.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi fisik dari syarat Ascoli.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 19 dengan pemodelan sinyal.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas rentang sensor 20–80 °C saja sudah mencegah lonjakan suhu makin curam tanpa batas.</p>
  </details>
  <details>
  <summary><h3>B. Memilih domain kompak vs seluruh garis waktu</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — B. Memilih domain kompak vs seluruh garis waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah suatu skenario memerlukan kekompakan seragam di jendela pengamatan [0, T] (τ_u) atau di seluruh [0, ∞) (τ_co).</p>
  <h4>Poin bahasan</h4><p>Jendela terbatas [0, T] → τ_u; seluruh waktu [0, ∞) → τ_co (seragam di tiap kompak).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika proses diamati selama waktu tak terbatas t ∈ [0, ∞), topologi kompak-terbuka menjamin konvergensi seragam pada setiap jendela pengamatan berhingga [0, T] (Munkres, 2000, Bab 7, §46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah cerita menetapkan batas waktu akhir T (pakai τ_u pada [0, T]) atau berjalan terus tanpa batas (pakai τ_co pada [0, ∞)).</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi lintasan satelit pada t ∈ [0, ∞) memakai τ_co agar setiap prediksi untuk 24 jam ke depan [0, 24] konvergen seragam! Latihan: Mengapa prediksi seragam pada seluruh [0, ∞) biasanya terlalu ketat bagi sistem tanpa peredam?</p>
  <h4>Batas Cakupan</h4><p>Penekanan aplikasi τ_co.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 dan Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan analisis τ_u di [0, ∞) padahal aplikasi hanya butuh akurasi pada jendela [0, T].</p>
  </details>
  <details>
  <summary><h3>C. Kasus penyaringan sinyal berfrekuensi makin tinggi</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — C. Kasus penyaringan sinyal berfrekuensi makin tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa gangguan berosilasi sin(nt) merusak ekuikontinuitas dan bagaimana filter integral merapikannya kembali.</p>
  <h4>Poin bahasan</h4><p>Derau sin(nt) gagal ekuikontinu; rata-rata bergerak/integral mengubahnya menjadi ekuikontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Operasi perataan integral meredam komponen frekuensi tinggi dan memetakan keluarga sinyal terbatas menjadi keluarga ekuikontinu yang relatif kompak (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sinyal masukan f_n(t) = sin(nt) (gagal ekuikontinu) dengan sinyal terfilter g_n(t) = ∫_0^t sin(ns) ds (turunan terbatas oleh 1 → ekuikontinu!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1], f_n(t) = sin(nt) punya |f_n(t)| ≤ 1 namun berosilasi liar; setelah melewati integrator g_n(t) = (1 − cos(nt))/n, nilai puncak menyusut 1/n dan |g_n&#x27;| ≤ 1 sehingga keluarga menjadi sangat rapi (relatif kompak)! Latihan: Tunjukkan berapa nilai δ(ε) bagi keluarga sinyal terfilter {g_n} tersebut.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi rekayasa sinyal sederhana.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 7.C dan Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira filter yang hanya memotong amplitudo (clipping) sudah cukup menghasilkan keluarga ekuikontinu.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa kewajaran batas model pada ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — D. Memeriksa kewajaran batas model pada ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah keluarga fungsi pilihan tetap tertutup ketika diambil limit dari kurva-kurva skenario yang diizinkan.</p>
  <h4>Poin bahasan</h4><p>Uji batas kurva halus → kurva bersudut (|t − 0,5|); cek apakah model mengizinkan kurva bersudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Limit seragam dari fungsi ber-laju terbatas |f&#x27;| ≤ M tetap memenuhi sifat M-Lipschitz meskipun bisa kehilangan keterdiferensialan di titik sudut (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah syarat &#x27;ber-laju ≤ M&#x27; dirumuskan sebagai Lipschitz (tertutup → kompak!) atau sebagai C¹ mulus (tak tertutup → hanya relatif kompak!).</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan robot dengan kecepatan maksimum M yang berganti arah seketika membentuk limit posisi berbentuk segitiga bersudut (kontinu dan M-Lipschitz, bukan C¹!). Latihan: Jelaskan apakah ruang solusi tersebut tertutup di C[0, T] bila syarat ditulis |f(t) − f(s)| ≤ M|t − s|.</p>
  <h4>Batas Cakupan</h4><p>Kesadaran pemodelan terhadap titik sudut limit.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 10.C dan Bab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Menuntut semua limit fungsi mulus ber-laju terbatas wajib kembali mulus C¹.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat pilihan topologi dan jaminan Ascoli dalam ringkasan</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — E. Mencatat pilihan topologi dan jaminan Ascoli dalam ringkasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum model ruang fungsi suatu skenario dalam empat baris padat: ruang, topologi, dua syarat Ascoli, dan kesimpulan.</p>
  <h4>Poin bahasan</h4><p>Format 4 baris: Ruang C(X, ℝ), Topologi, Terbatas + Ekuikontinu, Putusan Kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan 4 baris memastikan setiap asumsi pemodelan memiliki pasangan syarat matematis yang terverifikasi jelas (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi empat butir baku: (1) Domain &amp; Ruang; (2) Topologi (τ_u atau τ_co); (3) Bukti Terbatas &amp; Ekuikontinu; (4) Putusan (relatif kompak / kompak penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: C([0, 60], ℝ) | τ_u | 20 ≤ f ≤ 80 &amp; 1,5-Lipschitz | Kompak penuh — setiap barisan skenario suhu punya subbarisan konvergen seragam! Latihan: Tulis ringkasan 4 baris untuk ruang sinyal terfilter g_n(t) = ∫_0^t u_n(s) ds dengan |u_n(s)| ≤ 5 pada [0, 10].</p>
  <h4>Batas Cakupan</h4><p>Format komunikasi pemodelan ringkas.</p>
  <h4>Keterkaitan</h4><p>Penutup bagian pemodelan cerita.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;keluarga fungsi rapi&#x27; tanpa menerjemahkan batas amplitudo dan laju perubahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir kekompakan keluarga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan panduan diagnostik cepat (triage) untuk menaksir apakah suatu keluarga fungsi ℱ pada [a, b] atau ℝ bersifat kompak, relatif kompak, atau gagal.</p>
  <details>
  <summary><h3>A. Uji cepat 1: cek keterbatasan nilai di titik awal dan global</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — A. Uji cepat 1: cek keterbatasan nilai di titik awal dan global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyingkirkan segera keluarga yang meledak ke ±∞ di satu titik maupun pada supremum domain.</p>
  <h4>Poin bahasan</h4><p>Cari titik x₀ dengan |f_n(x₀)| → ∞ atau barisan puncak x_n dengan |f_n(x_n)| → ∞.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga yang tidak terbatas seragam pada domain kompak X langsung gagal relatif kompak dalam topologi seragam (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi titik tepi (0, 1) dan titik kritis x_n; bila ada |f_n(x_n)| → ∞, hentikan uji dan nyatakan GAGAL.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluarga {f_n(x) = n·x(1 − x) : n ≥ 1} pada [0, 1] langsung gugur di Uji 1 karena f_n(0,5) = n/4 → ∞! Latihan: Jalankan Uji 1 pada {f_n(x) = (x + n)²/(1 + n²)} pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Saringan negatif tercepat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Uji 2 dan 3 di Bab 16.B–16.C.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung turunan untuk uji ekuikontinuitas padahal nilai f_n(0) sudah meledak.</p>
  </details>
  <details>
  <summary><h3>B. Uji cepat 2: cek osilasi dan kemiringan ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — B. Uji cepat 2: cek osilasi dan kemiringan ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi secara seketika gejala kegagalan ekuikontinuitas seperti frekuensi tinggi, pangkat n, atau batas curam.</p>
  <h4>Poin bahasan</h4><p>Gejala curam: sin(nx), xⁿ, e^{−nx}, arctan(nx); saksi jarak dekat 1/n.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika terdapat pasangan (x_n, y_n) dengan |x_n − y_n| → 0 dan |f_n(x_n) − f_n(y_n)| ≥ c positif, keluarga gagal ekuikontinu sehingga gagal relatif kompak (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih di sekitar titik kritis pada skala 1/n; bila selisih tetap ≥ c positif, hentikan uji dan nyatakan GAGAL (kecuali amplitudo menyusut ke 0!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada {arctan(nx) : n ≥ 1} di [−1, 1], pilih x_n = 0 dan y_n = 1/n: selisih jarak 1/n → 0 sedangkan nilai berubah sebesar arctan(1) = π/4 ≈ 0,785 → GAGAL ekuikontinu! Latihan: Jalankan Uji 2 pada {sin(nx)/n : n ≥ 1} dan jelaskan mengapa ia LOLOS.</p>
  <h4>Batas Cakupan</h4><p>Menangkap keluarga yang lolos Uji 1 namun gagal Ascoli.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua fungsi dengan argumen nx pasti gagal Uji 2 tanpa memeriksa pembagi 1/n.</p>
  </details>
  <details>
  <summary><h3>C. Uji cepat 3: cek sifat tertutup untuk membedakan kompak vs relatif kompak</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — C. Uji cepat 3: cek sifat tertutup untuk membedakan kompak vs relatif kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah penutup cl(ℱ) sudah berada di dalam ℱ setelah lolos Uji 1 dan Uji 2.</p>
  <h4>Poin bahasan</h4><p>Uji batas ketat (kurang dari), syarat polinom, syarat terdiferensial C¹, syarat nilai di satu titik ≠ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Hanya himpunan ℱ yang tertutup dalam C(X, ℝ) yang melangkah dari status &#x27;relatif kompak&#x27; ke status &#x27;kompak&#x27; (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil sembarang limit seragam f dari barisan di ℱ lalu periksa satu per satu tiap kondisi definisi ℱ; jika satu kondisi berpotensi hilang (seperti lebih dari jadi ≥), nyatakan hanya relatif kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℱ = {f ∈ C[0, 1] : |f| ≤ 1, |f(x) − f(y)| ≤ 2|x − y|, ∫_0^1 f = 0}: karena integral kontinu di τ_u, syarat ∫f = 0 lestari → KOMPAK penuh! Latihan: Bagaimana bila syaratnya diubah menjadi &#x27;∫_0^1 f lebih besar dari 0&#x27;?</p>
  <h4>Batas Cakupan</h4><p>Tahap penentu akhir klasifikasi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9.E dan 14.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira syarat integral ∫_0^1 f = 0 tidak tertutup terhadap limit seragam.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir kasus khusus barisan tunggal {f_n} ∪ {f}</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — D. Menaksir kasus khusus barisan tunggal {f_n} ∪ {f}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat fakta penting bahwa sebuah barisan yang sudah konvergen seragam ke f selalu membuat {f_n} ∪ {f} kompak dan ekuikontinu.</p>
  <h4>Poin bahasan</h4><p>Kekompakan {f_n} ∪ {f}; implikasi balik Ascoli: otomatis ekuikontinu dan terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f_n → f secara seragam pada X kompak, maka himpunan {f_n : n ∈ ℕ} ∪ {f} selalu kompak, sehingga berdasarkan arah (⇒) Teorema Ascoli otomatis terbatas seragam dan ekuikontinu (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika suatu soal menanyakan apakah {f_n} (dengan f_n → f seragam diketahui) relatif kompak atau ekuikontinu, langsung simpulkan Ya tanpa harus menghitung turunan!</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan f_n(x) = x^{1/n}·(1 − x) pada [0, 1] konvergen seragam ke 1 − x (cek puncak? Di x = 0 nilai 0, di sekitar 0 melambat ke 1 − x!); maka langsung relatif kompak dan ekuikontinu! Latihan: Gunakan sifat ini untuk menunjukkan {f_n(x) = sin(n²x)/√n : n ≥ 1} relatif kompak di C[0, 1].</p>
  <h4>Batas Cakupan</h4><p>Trik pemotong jalur yang sangat berguna.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuktikan batas Lipschitz untuk barisan yang sudah jelas konvergen seragam ke 0.</p>
  </details>
  <details>
  <summary><h3>E. Latihan triase enam keluarga campuran pada [0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — E. Latihan triase enam keluarga campuran pada [0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih eksekusi Uji 1–3 secara beruntun untuk mengklasifikasikan enam keluarga sebagai Kompak, Relatif Kompak, atau Gagal.</p>
  <h4>Poin bahasan</h4><p>Enam keluarga uji: {n·x}, {cos(nx)}, {e^{−x}/n}, {f : |f|≤1, |f&#x27;|≤1}, {f : |f|≤1, |f(x)−f(y)|≤|x−y|}, dan {p polinom : |p|≤1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Triase sistematis tiga tahap mengurangi risiko kekeliruan antara gagal batas, gagal ekuikontinu, dan gagal tertutup (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap keluarga, tulis hasil U1/U2/U3 lalu satu label akhir: Gagal, Relatif Kompak, atau Kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci ringkas: {n·x} → Gagal (U1); {cos(nx)} → Gagal (U2); {e^{−x}/n} → Relatif Kompak (limit 0 tak di dalamnya); {f∈C¹ : |f|≤1, |f&#x27;|≤1} → Relatif Kompak (tak tertutup di C⁰); {f∈C : |f|≤1, 1-Lip} → Kompak! Latihan: Tentukan status keluarga {p polinom : |p(0)|≤1, |p&#x27;|≤1}.</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis cepat.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;{f ∈ C¹ : |f| ≤ 1, |f&#x27;| ≤ 1} kompak di C[0, 1]&#x27; (lupa syarat C¹ tak tertutup di C⁰!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ruang fungsi dan analisis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan topologi ruang fungsi dan Teorema Ascoli dengan topik analisis lanjutan serta menyiapkan kajian kasus selang Bab 18.</p>
  <details>
  <summary><h3>A. Posisi Ascoli di samping Teorema Stone-Weierstrass</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — A. Posisi Ascoli di samping Teorema Stone-Weierstrass.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran Stone-Weierstrass (kepadatan hampiran oleh polinom) dari peran Ascoli (kekompakan dan ekstraksi subbarisan).</p>
  <h4>Poin bahasan</h4><p>Stone-Weierstrass: tiap f ∈ C[a, b] dapat dihampiri seragam oleh polinom; Ascoli: keluarga rapi punya subbarisan konvergen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada C([a, b], ℝ), Teorema Weierstrass membuktikan kepadatan himpunan polinom sehingga ruang menjadi separabel, sedangkan Teorema Ascoli mengkarakterisasi subhimpunan kompaknya (Rudin, 1976, Bab 7, Teorema 7.25–7.26).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Stone-Weierstrass bila ingin mengganti fungsi f sembarang dengan polinom sederhana; gunakan Ascoli bila ingin mengekstrak limit dari barisan fungsi tak terbatas derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena setiap polinom dapat didekati lagi oleh polinom berkoefisien rasional, Stone-Weierstrass membuktikan C([0, 1], ℝ) separabel (punya himpunan padat terhitung)! Latihan: Mengapa himpunan padat terhitung dari Stone-Weierstrass itu sendiri tidak kompak di C[0, 1]?</p>
  <h4>Batas Cakupan</h4><p>Hanya memposisikan kedua teorema secara berdampingan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta besar Bab 7 Rudin.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan tujuan kepadatan (Weierstrass) dengan kekompakan (Ascoli).</p>
  </details>
  <details>
  <summary><h3>B. Mengapa ruang C[0, 1] bukan ruang lokal kompak</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — B. Mengapa ruang C[0, 1] bukan ruang lokal kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kegagalan kekompakan bola satuan untuk menyimpulkan bahwa tidak ada satu pun bola tertutup di C[0, 1] yang kompak.</p>
  <h4>Poin bahasan</h4><p>Bola B̄(f, r) tidak kompak untuk semua r positif; gejala umum ruang Banach berdimensi tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang metrik C([0, 1], ℝ) dengan topologi seragam tidak bersifat lokal kompak karena tidak ada bola tertutup berjari-jari r positif yang memenuhi syarat ekuikontinuitas (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bola B̄(f, r) sembarang, bentuk barisan f_n(x) = f(x) + (r/2)·sin(nx) yang seluruhnya berada di dalam bola namun gagal ekuikontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bola mana pun berpusat di 0 berjari-jari r = 0,001, barisan g_n(x) = 0,0005·sin(nx) tetap termuat di dalamnya dan tidak memiliki subbarisan konvergen seragam! Latihan: Mengapa ruang ℝⁿ justru lokal kompak?</p>
  <h4>Batas Cakupan</h4><p>Fakta struktural paling menonjol dalam analisis fungsional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kekompakan Buku 19 dengan Teorema Riesz.</p>
  <h4>Kesalahan umum</h4><p>Mengira bola berjari-jari sangat kecil (r = 10⁻⁶) di C[0, 1] bisa menjadi kompak.</p>
  </details>
  <details>
  <summary><h3>C. Peran Ascoli dalam kekompakan penyematan (pratinjau)</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — C. Peran Ascoli dalam kekompakan penyematan (pratinjau).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa Ascoli adalah prototipe pertama dari teorema penyematan kompak seperti C¹[0, 1] ↪ C[0, 1].</p>
  <h4>Poin bahasan</h4><p>Penyematan kontinu C¹ → C⁰; bola C¹ relatif kompak di C⁰; jembatan ke ruang Sobolev.</p>
  <h4>Definisi &amp; notasi</h4><p>Bola tertutup {f ∈ C¹[0, 1] : ‖f‖_∞ + ‖f&#x27;‖_∞ ≤ 1} memetakan secara kompak ke dalam C([0, 1], ℝ) berdasarkan Teorema Ascoli (Folland, 1999, Bab 4, §4.6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan batas norma kuat (C¹) memaksa baik keterbatasan seragam maupun ekuikontinuitas pada ruang lebih lemah (C⁰).</p>
  <h4>Contoh &amp; latihan</h4><p>Prinsip yang sama muncul kembali pada persamaan diferensial parsial modern saat kita mengekstrak solusi lemah dari batas energi! Latihan: Sebutkan dua sifat dari bola satuan C¹ yang langsung dipakai oleh Ascoli.</p>
  <h4>Batas Cakupan</h4><p>Pratinjau ringan tanpa masuk teori Sobolev.</p>
  <h4>Keterkaitan</h4><p>Memberi makna jauh bagi Bab 10.C dan 14.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira penyematan identitas C¹[0, 1] ↪ C¹[0, 1] juga bersifat kompak.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan menuju ruang metrik lengkap dan titik tetap Buku 20</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — D. Jembatan menuju ruang metrik lengkap dan titik tetap Buku 20.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kelengkapan C([a, b], ℝ) dari Buku 19 dengan teorema titik tetap Banach (Buku 20) dan Schauder.</p>
  <h4>Poin bahasan</h4><p>Banach: kontraksi di ruang lengkap; Schauder: peta kontinu ruang cembung kompak (Ascoli!).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelengkapan C([a, b], ℝ) memungkinkan penerapan titik tetap Banach (Buku 20), sementara kekompakan dari Ascoli memungkinkan penerapan titik tetap Schauder (Munkres, 2000, Bab 7, §43–§45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua mesin pembuktian eksistensi: jika operator bersifat kontraktif → pakai Banach (Buku 20); jika operator memetakan bola ke himpunan relatif kompak → pakai Ascoli + Schauder.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PDB y&#x27; = f(x, y): syarat f Lipschitz melahirkan kontraksi Banach (unik!); syarat f kontinu saja melahirkan keluarga kompak Ascoli (Peano, tak harus unik!). Latihan: Sebutkan satu keuntungan metode Banach dibandingkan Peano.</p>
  <h4>Batas Cakupan</h4><p>Jembatan transisi mulus menuju Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menutup benang merah Bab 10.A ke Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua teorema eksistensi membutuhkan syarat yang sama persis.</p>
  </details>
  <details>
  <summary><h3>E. Menyiapkan kajian kasus keluarga fungsi pada selang Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — E. Menyiapkan kajian kasus keluarga fungsi pada selang Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan empat keluarga fungsi konkret pada [0, 1] yang akan diaudit penuh dalam Bab 18.</p>
  <h4>Poin bahasan</h4><p>Empat keluarga: ℱ₁ = {xⁿ}, ℱ₂ = {sin(nx)/n}, ℱ₃ = {f∈C: |f|≤1, |f(x)−f(y)|≤2|x−y|}, ℱ₄ = {x/n di ℝ}.</p>
  <h4>Definisi &amp; notasi</h4><p>Studi banding keempat keluarga merangkum seluruh perilaku konvergensi τ_p, τ_co, τ_u, ekuikontinuitas, dan kekompakan dalam satu kasus terpadu (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan lima kolom evaluasi: (1) Domain &amp; Topologi; (2) Terbatas seragam?; (3) Ekuikontinu?; (4) Tertutup?; (5) Status kompak / limit.</p>
  <h4>Contoh &amp; latihan</h4><p>Prediksi awal: ℱ₁ gagal ekuikontinu (hanya konvergen τ_p); ℱ₂ relatif kompak di τ_u (konvergen seragam ke 0); ℱ₃ kompak penuh di τ_u; ℱ₄ membedakan τ_co dari τ_u pada ℝ! Latihan: Prediksikan himpunan mana di antara ℱ₁–ℱ₄ yang wajib ditambahkan satu titik limit agar menjadi kompak.</p>
  <h4>Batas Cakupan</h4><p>Transisi langsung ke Bab 18.</p>
  <h4>Keterkaitan</h4><p>Agenda terukur untuk penutup Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Mencampur domain [0, 1] dan domain ℝ tanpa menulis keterangan ruang fungsi masing-masing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus keluarga fungsi pada selang</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengaudit penuh empat keluarga fungsi (ℱ₁, ℱ₂, ℱ₃ di [0, 1] dan ℱ₄ di ℝ) menggunakan seluruh alat Buku 19.</p>
  <details>
  <summary><h3>A. Audit ℱ₁ = {xⁿ : n ≥ 1} pada C([0, 1], ℝ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — A. Audit ℱ₁ = {xⁿ : n ≥ 1} pada C([0, 1], ℝ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan mengapa ℱ₁ terbatas seragam dan konvergen di τ_p, namun gagal ekuikontinu dan gagal relatif kompak di τ_u.</p>
  <h4>Poin bahasan</h4><p>Limit f = 1_{1} (diskontinu); ρ̄(xⁿ, f) = 1; saksi gagal ekuikontinu x_n = 1 − 1/n.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga ℱ₁ = {xⁿ : n ≥ 1} terbatas seragam oleh 1 di [0, 1] namun gagal ekuikontinu di x = 1 sehingga tidak relatif kompak dalam topologi seragam (Munkres, 2000, Bab 7, §45).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung limit titik-demi-titik (0 untuk x kurang dari 1, 1 untuk x = 1), evaluasi x_n = 1 − 1/n → e⁻¹ ≈ 0,368 untuk menolak ekuikontinuitas, lalu simpulkan tak relatif kompak di τ_u.</p>
  <h4>Contoh &amp; latihan</h4><p>Di τ_p, ℱ₁ ∪ {1_{1}} justru kompak di [0, 1]^[0,1], tetapi di (C[0, 1], τ_u) ia gagal total karena limitnya keluar dari C[0, 1]! Latihan: Apa yang terjadi bila domain [0, 1] diperkecil menjadi [0; 0,9]?</p>
  <h4>Batas Cakupan</h4><p>Kasus negatif utama Bab 18.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2.D, 4.B, dan 7.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira kekompakan ℱ₁ ∪ {1_{1}} tetap berlaku saat x = 1 disertakan dalam C[0, 1].</p>
  </details>
  <details>
  <summary><h3>B. Audit ℱ₂ = {sin(nx)/n : n ≥ 1} pada C([0, 1], ℝ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — B. Audit ℱ₂ = {sin(nx)/n : n ≥ 1} pada C([0, 1], ℝ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa ℱ₂ terbatas oleh 1/n, 1-Lipschitz, konvergen seragam ke 0, sehingga relatif kompak di τ_u.</p>
  <h4>Poin bahasan</h4><p>Batas |f_n| ≤ 1/n → 0; turunan |f_n&#x27;| = |cos(nx)| ≤ 1; tidak memuat limit 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga ℱ₂ bersifat terbatas seragam oleh 1 dan 1-Lipschitz sehingga relatif kompak di C([0, 1], ℝ); ia menjadi kompak setelah menambahkan fungsi limit f ≡ 0 (Rudin, 1976, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek (1) |sin(nx)/n| ≤ 1/n ≤ 1; (2) |f_n&#x27;(x)| = |cos(nx)| ≤ 1 → 1-Lipschitz (ekuikontinu); (3) cek ketertutupan: 0 ∈ cl(ℱ₂) \ ℱ₂ sehingga hanya relatif kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Batas atas jarak supremum ke 0 adalah 1/n → 0; akibatnya setiap subbarisan pun konvergen seragam ke 0! Latihan: Tunjukkan berapa nilai δ(ε) bagi ekuikontinuitas ℱ₂.</p>
  <h4>Batas Cakupan</h4><p>Kasus relatif kompak (bukan kompak penuh).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7.B, 9.A, dan 16.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis ℱ₂ &#x27;kompak penuh&#x27; padahal fungsi nol 0 bukan anggota {sin(nx)/n : n ≥ 1}.</p>
  </details>
  <details>
  <summary><h3>C. Audit ℱ₃ = {f ∈ C[0, 1] : |f| ≤ 1, 2-Lipschitz}</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — C. Audit ℱ₃ = {f ∈ C[0, 1] : |f| ≤ 1, 2-Lipschitz}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kekompakan penuh ℱ₃ dalam (C([0, 1], ℝ), τ_u) dengan memverifikasi keempat syarat: domain kompak, terbatas, ekuikontinu, dan tertutup.</p>
  <h4>Poin bahasan</h4><p>Terbatas oleh 1; ekuikontinu dengan δ = ε/2; tertutup terhadap limit seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan ℱ₃ memenuhi seluruh hipotesis Teorema Arzelà-Ascoli sekaligus tertutup di C([0, 1], ℝ), sehingga bersifat kompak penuh (Munkres, 2000, Bab 7, Teorema 45.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: (1) [0, 1] kompak; (2) |f(x)| ≤ 1; (3) |f(x) − f(y)| ≤ 2|x − y| (δ = ε/2); (4) jika f_n → f seragam maka ketaksamaan tak ketat |f(x)| ≤ 1 dan |f(x) − f(y)| ≤ 2|x − y| tetap berlaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh anggota ℱ₃: f(x) = sin(2x), g(x) = |2x − 1| − 0,5, h(x) = x². Seluruh barisan di dalam ℱ₃ pasti memuat subbarisan konvergen seragam ke anggota ℱ₃ lain! Latihan: Apakah fungsi f(x) = sin(3x) termasuk di dalam ℱ₃?</p>
  <h4>Batas Cakupan</h4><p>Kasus positif kompak penuh.</p>
  <h4>Keterkaitan</h4><p>Penerapan utuh Bab 9.A dan 10.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi langkah (4) ketertutupan pada batas |f(x) − f(y)| ≤ 2|x − y|.</p>
  </details>
  <details>
  <summary><h3>D. Audit ℱ₄ = {x/n : n ≥ 1} pada C(ℝ, ℝ) dan tabel akhir</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — D. Audit ℱ₄ = {x/n : n ≥ 1} pada C(ℝ, ℝ) dan tabel akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan perilaku ℱ₄ di τ_p, τ_co, dan τ_u pada domain tak kompak ℝ lalu menyatukan keempat hasil audit ke satu tabel.</p>
  <h4>Poin bahasan</h4><p>ℱ₄ konvergen ke 0 di τ_p dan τ_co, gagal di τ_u; tabel perbandingan akhir 4 baris × 5 kolom.</p>
  <h4>Definisi &amp; notasi</h4><p>Sintesis empat keluarga ℱ₁–ℱ₄ menegaskan perbedaan tajam antara topologi titik-demi-titik, kompak-terbuka, dan seragam (Willard, 2004, Bab 10, §43).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi keenam sel untuk ℱ₄ pada ℝ (pada tiap kompak [−M, M], sup |x/n| ≤ M/n → 0, sedangkan di seluruh ℝ sup = ∞), lalu susun tabel gabungan ℱ₁–ℱ₄.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan akhir: ℱ₁ ([0,1]) → gagal τ_u (hanya τ_p); ℱ₂ ([0,1]) → relatif kompak τ_u (tutup: ∪{0}); ℱ₃ ([0,1]) → kompak penuh τ_u; ℱ₄ (ℝ) → relatif kompak τ_co (gagal τ_u). Latihan: Verifikasi apakah ℱ₄ ∪ {0} kompak di (C(ℝ, ℝ), τ_co).</p>
  <h4>Batas Cakupan</h4><p>Laporan penutup satu halaman kajian kasus.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Menilai ℱ₄ gagal relatif kompak di τ_co karena melihat sup_ℝ |x/n| = ∞.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi akhir dan jembatan ke Buku 20</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — E. Verifikasi akhir dan jembatan ke Buku 20.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan ketiga tujuan besar Buku 19 tercapai serta menyiapkan transisi menuju pemetaan kontraktif dan titik tetap Banach pada Buku 20.</p>
  <h4>Poin bahasan</h4><p>Checklist 3 butir akhir; rangkuman tiga topologi + Ascoli; pratinjau kontraksi pada C[a, b].</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi kelengkapan ruang metrik C([a, b], ℝ) dengan operator yang mengecilkan jarak d_∞ melahirkan Teorema Titik Tetap Banach pada Buku 20 (Sutherland, 2009, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa penutup: (1) bedakan tepat τ_p ⊆ τ_co ⊆ τ_u; (2) kuasai uji ekuikontinuitas &amp; keterbatasan; (3) terapkan Ascoli dengan cek tertutup untuk kompak penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Jembatan ke Buku 20: operator T(f)(x) = 1 + (1/2) ∫_0^x f(t) dt memetakan ruang lengkap C([0, 1], ℝ) ke dirinya sendiri dan memenuhi ‖T(f) − T(g)‖_∞ ≤ (1/2)‖f − g‖_∞ — kontraksi dengan faktor k = 1/2! Latihan: Hitung faktor kontraksi operator S(f)(x) = ∫_0^x (1/3) f(t) dt pada C([0, 1], ℝ).</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 19 langsung ke Buku 20 (Pemetaan Kontraktif dan Teorema Titik Tetap).</p>
  <h4>Kesalahan umum</h4><p>Masuk ke Buku 20 tanpa mengingat mengapa (C([a, b], ℝ), d_∞) bersifat lengkap.</p>
  </details>
</details>
