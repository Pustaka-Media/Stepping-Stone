<h1>Mode Konvergensi dan Teorema Penghubung</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> empat mode konvergensi barisan peubah acak (dalam sebaran, dalam peluang, hampir pasti, dan rata-rata ke-r), diagram implikasi dan contoh tandingan klasik, teorema penghubung fungsi pembangkit (PGF, MGF, dan fungsi karakteristik Lévy), pemetaan kontinu dan Teorema Slutsky, contoh sebaran khusus, jarak Kolmogorov dan batas Le Cam, latihan bertahap, serta kajian kasus barisan diskrit menuju kontinu; ketidaksamaan dasar menjadi milik Buku 17, pembuktian dan aplikasi penuh Hukum Bilangan Besar menjadi milik Buku 19, dan Teorema Batas Pusat menjadi milik Buku 20.</p>

<details>
<summary><h2>Bab 1: Gagasan barisan peubah acak</h2></summary>

<p><em>Konteks bab:</em> Bab 1 (<em>Gagasan barisan peubah acak</em>) berfokus pada memperkenalkan barisan peubah acak, variasi skala, dan alasan lahirnya empat mode konvergensi dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Dari Satu Variabel Acak ke Barisan X_1, X_2, ..., X_n</h3></summary>

  <p><strong>Catatan:</strong> Bab pembuka memperluas cara pandang dari satu peubah acak tunggal menjadi barisan peubah acak berindeks n yang berevolusi saat ukuran sampel bertambah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami definisi barisan peubah acak {X_n}_{n≥1} pada satu ruang peluang (Ω, F, P) dan contoh utamanya.</p>

  <h4>Poin bahasan</h4>
  <p>Indeks n sebagai ukuran sampel atau langkah waktu; barisan rata-rata sampel X̄_n; barisan frekuensi relatif S_n/n; perbedaan dengan barisan bilangan real biasa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n : Ω → ℝ untuk n = 1, 2, 3, ...; untuk setiap ω ∈ Ω tetap, {X_n(ω)} adalah barisan bilangan real biasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apa yang berubah ketika n naik: apakah bentuk distribusinya, lebar sebarannya, atau nilai realisasi tiap ω.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila Z₁, Z₂, ... adalah lemparan koin adil (0/1), maka X_n = (Z₁ + ... + Z_n)/n adalah barisan rata-rata proporsi Angka. Pada n = 4, X_4 ∈ {0; 0,25; 0,50; 0,75; 1}; pada n = 100, nilai berkumpul rapat di sekitar 0,50. Latihan: definisikan barisan maksimum M_n = max(U₁, ..., U_n) untuk U_i ~ Uniform(0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; tidak membahas teori ukuran σ-aljabar abstrak secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Buku 17 (Ketidaksetaraan) sebagai gerbang menuju Hukum Bilangan Besar (Buku 19) dan Teorema Batas Pusat (Buku 20). Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap barisan peubah acak harus mempunyai distribusi yang sama, padahal yang biasa berubah justru variannya (makin sempit saat n membesar).</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Limit Barisan Acak Memiliki Banyak Arti?</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara intuitif mengapa kalimat 'X_n menuju X' dalam probabilitas tidak sesederhana limit kalkulus a_n → a.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyebutkan empat mode konvergensi utama dan alasan mengapa masing-masing dibutuhkan dalam teori maupun aplikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Empat mode: dalam sebaran (d), dalam peluang (P), hampir pasti (a.s.), dan dalam rata-rata ke-r (L^r).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n →^d X (distribusi), X_n →^P X (peluang), X_n →^{a.s.} X (hampir pasti), X_n →^{L^r} X (momen ke-r).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah kita hanya peduli bentuk CDF akhirnya (sebaran), peluang meleset di satu n besar (peluang), perilaku lintasan penuh (a.s.), atau rata-rata kuadrat galat (L²).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam Teorema Batas Pusat kita cukup butuh konvergensi dalam sebaran Z_n →^d N(0, 1) (tidak mungkin konvergen ke satu angka!). Sebaliknya dalam Hukum Bilangan Besar Kuat, kita ingin satu lintasan ω hampir pasti menetap di μ. Latihan: pasangkan kalimat 'rata-rata galat kuadrat menuju 0' ke mode konvergensi yang tepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta orientasi sebelum masuk ke definisi formal di Bab 2–5.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi benang merah seluruh Bab 2–11 Buku 18. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua jenis limit probabilitas saling setara sehingga bebas menukar simbol →^d dengan →^P.</p>

  </details>

  <details>
  <summary><h3>C. Limit Deterministik vs. Limit Acak</h3></summary>

  <p><strong>Catatan:</strong> Membedakan kasus ketika limit X merupakan bilangan konstanta c (misal rata-rata sampel → μ) dari kasus ketika X sendiri adalah peubah acak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan notasi X_n → c dengan tepat untuk peubah acak konstan P(X = c) = 1.</p>

  <h4>Poin bahasan</h4>
  <p>Peubah acak degenerat c; contoh M_n = max(U₁, ..., U_n) → 1 vs. X_n = −X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta c dipandang sebagai peubah acak dengan F_c(x) = 0 (x < c) dan F_c(x) = 1 (x ≥ c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah seluruh massa peluang X_n mengerucut ke satu titik c atau menyebar mengikuti suatu kurva limit non-degenerat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk U_i ~ Uniform(0, 1), M_n = max(U₁, ..., U_n) memiliki P(M_n ≤ 0,99) = 0,99^n → 0 saat n → ∞, sehingga M_n mengerucut ke konstanta 1. Sebaliknya n(1 − M_n) menuju distribusi non-degenerat Eksponensial(1). Latihan: uji P(M_n ≤ 0,9) untuk n = 10 dan n = 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada intuisi skala normalisasi sebelum membahas Bab 2–5.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan panggung bagi hampiran skala di Bab 10 dan Bab 18. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka konvergensi menuju sebuah distribusi Normal berarti nilai X_n berhenti berfluktuasi (padahal tetap acak!).</p>

  </details>

  <details>
  <summary><h3>D. Peran Barisan Fungsi Sebaran F_n(x)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan sudut pandang grafis: melacak bagaimana grafik CDF F_n(x) bergerak mendekati grafik CDF limit F(x).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan nilai F_n(x) untuk beberapa nilai n yang semakin besar.</p>

  <h4>Poin bahasan</h4>
  <p>Barisan fungsi real F_1(x), F_2(x), ...; titik kontinuitas F; ilustrasi CDF menuju kurva lonceng atau fungsi tangga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F_n(x) = P(X_n ≤ x) untuk setiap x ∈ ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi F_n(x) secara eksplisit pada beberapa nilai x tetap dan ambil limit kalkulus n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n = 1/n (deterministik), F_n(x) = 0 jika x < 1/n dan 1 jika x ≥ 1/n. Saat n → ∞, untuk setiap x > 0 nilai F_n(x) → 1, untuk x < 0 nilai F_n(x) → 0, namun tepat di x = 0 nilai F_n(0) = 0 ≠ F_0(0) = 1! Latihan: gambarkan grafik F_n(x) untuk n = 1, 2, 5 dan limit F_0(x).</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi mengapa titik diskontinuitas dikecualikan pada definisi konvergensi dalam sebaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung CDF Buku 07/12 ke definisi Bab 2. Sumber: Durrett (2019, Bab 3); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuntut F_n(x) → F(x) di titik lompatan x = 0 pada contoh X_n = 1/n.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Awal: Menangkap Skala Fluktuasi dengan Akar n</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa mengalikan galat (X̄_n − μ) dengan n terlalu besar, dengan 1 terlalu kecil, dan tepat dengan √n menghasilkan limit bermakna.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan perilaku sebaran X̄_n − μ, √n(X̄_n − μ), dan n(X̄_n − μ) saat n membesar.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga rezim skala: menyusut ke 0, stabil (non-degenerat), dan meledak tak terbatas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Var(X_i) = σ², maka Var(X̄_n) = σ²/n, Var(√n(X̄_n − μ)) = σ², dan Var(n(X̄_n − μ)) = nσ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung varian dari ketiga versi ter-skala untuk menemukan faktor pengali yang membuat varian konstan positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk lemparan koin adil (μ = 0,5, σ = 0,5), pada n = 100: SD(X̄_{100}) = 0,05 (menyusut), SD(√100(X̄_{100} − 0,5)) = 0,5 (stabil!), dan SD(100(X̄_{100} − 0,5)) = 5 (membesar terus). Latihan: hitung ketiga SD tersebut untuk n = 10.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi aljabar varian sederhana sebagai pengantar Teorema Batas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju Buku 19 (LLN) dan Buku 20 (CLT). Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap barisan rata-rata harus dikalikan n agar tidak menyusut ke nol.</p>

  </details>

  <details>
  <summary><h3>F. Peta Jalan Buku 18 dan Batas Cakupan</h3></summary>

  <p><strong>Catatan:</strong> Merangkum susunan 18 bab agar pembaca dapat menavigasi definisi empat mode, teorema penghubung, latihan, dan kajian kasus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran Buku 18 sebagai fondasi konseptual sebelum LLN (Buku 19) dan CLT (Buku 20).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga blok: empat mode konvergensi (Bab 1–5), hubungan &amp; teorema penghubung (Bab 6–11), kesalahan umum, latihan &amp; kajian kasus (Bab 12–18).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sasaran akhir: menguasai hirarki implikasi antar mode konvergensi beserta contoh tandingannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pahami definisi dan 1 contoh kunci di tiap bab 2–5, hafalkan diagram implikasi Bab 6, lalu latih di Bab 13–18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kajian kasus Bab 18 akan menunjukkan barisan Binomial(n, λ/n) yang berevolusi secara mulus menjadi Poisson(λ) dalam distribusi. Latihan: sebutkan mengapa Buku 18 diletakkan sebelum Buku 19 dan Buku 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Buku ini menyajikan kerangka S1 terapan tanpa pembuktian panjang teorema Radon-Nikodym atau ruang L^p abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan memposisikan Buku 18 di rumpun 04 Probabilitas. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghafal diagram panah implikasi tanpa memahami contoh tandingan tiap panah balik yang gagal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Konvergensi dalam sebaran</h2></summary>

<p><em>Konteks bab:</em> Bab 2 (<em>Konvergensi dalam sebaran</em>) berfokus pada merumuskan konvergensi dalam sebaran, limit PMF diskrit, dan pengecualian titik lompatan dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Definisi Formal Konvergensi dalam Sebaran (X_n →^d X)</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan mode konvergensi paling lemah yang hanya membandingkan fungsi sebaran kumulatif F_n(x) dan F(x).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan definisi X_n →^d X dan menjelaskan alasan syarat 'di setiap titik kontinuitas F'.</p>

  <h4>Poin bahasan</h4>
  <p>Notasi →^d atau →^L (dalam hukum/distribusi); pengecualian titik lompatan F; ketidaktergantungan pada ruang peluang bersama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n →^d X ⇔ lim_{n→∞} F_n(x) = F(x) untuk setiap x ∈ ℝ di mana F kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan rumus F_n(x) = P(X_n ≤ x); cari semua titik tempat kandidat limit F(x) kontinu; ambil limit n → ∞ di setiap titik tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n = −1/n, F_n(x) = 0 (x < −1/n) dan 1 (x ≥ −1/n). Di x = 0, F_n(0) = 1 = F_0(0); untuk x ≠ 0, F_n(x) → F_0(x). Sedangkan untuk X_n = +1/n, F_n(0) = 0 ≠ F_0(0) = 1, tetapi tetap X_n →^d 0 karena x = 0 adalah titik diskontinuitas F_0! Latihan: periksa apakah X_n = (−1)^n / n konvergen dalam sebaran ke 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan bentuk distribusi; X_n dan X bahkan boleh didefinisikan pada ruang peluang berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi Teorema Batas Pusat (Buku 20) dan Bab 13. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan X_n = 1/n gagal konvergen dalam sebaran ke 0 hanya karena F_n(0) ≠ F_0(0).</p>

  </details>

  <details>
  <summary><h3>B. Konvergensi Diskrit: Limit PMF p_n(k) → p(k)</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan kriteria praktis khusus untuk barisan peubah acak bernilai bilangan bulat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan X_n →^d X untuk peubah bernilai ℕ₀ cukup dengan menunjukkan lim_{n→∞} P(X_n = k) = P(X = k) untuk setiap k.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema Scheffé versi diskrit; aplikasi utama limit Binomial ke Poisson.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X_n, X ∈ {0, 1, 2, ...}: X_n →^d X ⇔ lim_{n→∞} P(X_n = k) = P(X = k) untuk semua k ∈ ℕ₀.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung limit p_n(k) pada tiap bilangan bulat tetap k = 0, 1, 2, ...; pastikan jumlah seluruh p(k) tetap tepat 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n ~ Binomial(n, 2/n), pada k = 0 diperoleh P(X_n = 0) = (1 − 2/n)^n. Pada n = 10 bernilai 0,1074; n = 50 bernilai 0,1299; n = 200 bernilai 0,1340; menuju e^{−2} ≈ 0,1353 = P(Poisson(2) = 0)! Latihan: hitung P(X_n = 1) untuk n = 10 dan n = 50 dan bandingkan dengan 2e^{−2} ≈ 0,2707.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila total massa limit Σ p(k) = 1 (tidak ada massa yang 'kabur ke tak hingga').</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan kembali secara lengkap pada Bab 10 dan kajian kasus Bab 18. Sumber: Blitzstein &amp; Hwang (2019, Bab 4 &amp; 10); Ross (2019, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira X_n = n (peluang 1) memiliki limit dalam sebaran 0 karena untuk tiap k tetap, P(X_n = k) = 0 → 0 (jumlah massa limit 0 ≠ 1!).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa X_n →^d X Tidak Berarti X_n Dekat dengan X?</h3></summary>

  <p><strong>Catatan:</strong> Membongkar salah paham terbesar tentang konvergensi dalam sebaran menggunakan contoh dua variabel berlawanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa X_n dan X bisa selalu berjauhan namun tetap memenuhi X_n →^d X.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh X ~ N(0, 1) dan X_n = −X untuk semua n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi X_n dan −X identik (keduanya N(0, 1)), namun |X_n − X| = 2|X| tidak pernah menuju 0!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan contoh tandingan X_n = −X (atau dua koin bebas adil X_n dan X) untuk membuktikan X_n →^d X ⇏ X_n →^P X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila Z ∈ {−1, 1} sama mungkin dan X_n = −Z untuk semua n, maka F_{X_n}(x) = F_Z(x) persis (jadi X_n →^d Z), tetapi |X_n − Z| = 2 selalu (peluang 1)! Latihan: berikan contoh tandingan memakai dua lempar koin adil yang saling bebas X_n dan X.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengecualian penting: bila limitnya adalah konstanta c, maka →^d dan →^P menjadi setara (Bab 6D).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pembedaan tajam di Bab 6 dan Bab 12. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira X_n →^d X menjamin selisih |X_n − X| mengecil saat n besar.</p>

  </details>

  <details>
  <summary><h3>D. Perubahan Skala untuk Melihat Distribusi Limit</h3></summary>

  <p><strong>Catatan:</strong> Melatih teknik memilih transformasi linier atau tak linier agar CDF F_n(x) memiliki limit yang tak sepele.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung limit distribusi barisan minimum/maksimum distribusi Seragam dan Eksponensial.</p>

  <h4>Poin bahasan</h4>
  <p>Barisan maksimum M_n = max(U₁, ..., U_n) pada (0, 1); barisan minimum m_n = min(E₁, ..., E_n) pada Eksponensial(λ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(n(1 − M_n) ≤ x) = 1 − (1 − x/n)^n → 1 − e^{−x} (Eksponensial(1)) untuk x > 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kejadian {a_n(M_n − b_n) ≤ x} sebagai irisan {U_i ≤ ...}; pangkatkan CDF tunggal sebanyak n; pakai limit (1 − t/n)^n → e^{−t}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada U₁, ..., U_n ~ Uniform(0, 1), P(n(1 − M_n) ≤ 1) = 1 − (1 − 1/n)^n. Pada n = 10 bernilai 0,6513; n = 100 bernilai 0,6340; menuju 1 − e^{−1} ≈ 0,6321. Latihan: tentukan distribusi limit n·min(U₁, ..., U_n) untuk U_i ~ Uniform(0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar ekstrem sederhana tanpa teori Generalized Extreme Value penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan statistik urutan Buku 14 dengan konvergensi sebaran. Sumber: Ross (2019, Bab 6); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda ketaksamaan saat mengubah 1 − M_n ≤ x/n menjadi M_n ≥ 1 − x/n.</p>

  </details>

  <details>
  <summary><h3>E. Kekonvergenan Harapan Fungsi Terbatas Kontinu (Portmanteau)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan karakterisasi ekuivalen konvergensi dalam sebaran melalui E[g(X_n)] → E[g(X)].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan syarat 'g terbatas dan kontinu' untuk membedakan konvergensi sebaran dari konvergensi momen.</p>

  <h4>Poin bahasan</h4>
  <p>E[g(X_n)] → E[g(X)] untuk setiap g kontinu dan terbatas; mengapa g(x) = x² (tak terbatas) tidak selalu ikut konvergen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n →^d X ⇔ lim E[g(X_n)] = E[g(X)] untuk semua g ∈ C_b(ℝ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah fungsi g yang ditanyakan terbatas di seluruh ℝ (misal sin(x), cos(x), e^{−x²}); jika tak terbatas (x, x²), waspadai ekor distribusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk g(x) = cos(x) yang terbatas di [−1, 1], jika X_n →^d X maka pasti E[cos(X_n)] → E[cos(X)]. Sebaliknya untuk X_n = n (peluang 1/n) dan 0 (1 − 1/n), X_n →^d 0 tetapi E[X_n] = 1 ≠ 0! Latihan: uji apakah g(x) = arctan(x) memenuhi syarat terbatas dan kontinu.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya satu arah konseptual teorema Portmanteau tanpa bukti lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk alami menuju fungsi karakteristik (Bab 7–8). Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan X_n →^d X otomatis menjamin E[X_n] → E[X] dan Var(X_n) → Var(X).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Konvergensi dalam peluang</h2></summary>

<p><em>Konteks bab:</em> Bab 3 (<em>Konvergensi dalam peluang</em>) berfokus pada membahas konvergensi dalam peluang beserta bukti cepat memakai Markov dan Chebyshev dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Definisi Formal Konvergensi dalam Peluang (X_n →^P X)</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan gagasan bahwa untuk setiap toleransi kecil ε > 0, peluang X_n meleset lebih dari ε dari X menuju nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan dan memverifikasi definisi lim_{n→∞} P(|X_n − X| > ε) = 0.</p>

  <h4>Poin bahasan</h4>
  <p>Notasi →^P; arti toleransi ε > 0; fokus pada irisan satu nilai n besar pada satu waktu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n →^P X ⇔ ∀ε > 0, lim_{n→∞} P(|X_n − X| > ε) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sembarang ε > 0 tetap; hitung atau batasi P(|X_n − X| > ε) sebagai fungsi dari n; tunjukkan limitnya 0 saat n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila X_n bernilai 0 (peluang 1 − 1/n) dan 10 (peluang 1/n), untuk setiap ε ∈ (0, 10) diperoleh P(|X_n − 0| > ε) = 1/n → 0, sehingga X_n →^P 0! Latihan: uji apakah X_n ~ Uniform(−1/n, 1/n) konvergen dalam peluang ke 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan X_n dan X terdefinisi pada ruang peluang yang sama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa utama Hukum Bilangan Besar Lemah (Buku 19). Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji hanya satu angka toleransi tertentu seperti ε = 1 alih-alih sembarang ε > 0.</p>

  </details>

  <details>
  <summary><h3>B. Membuktikan X_n →^P c dengan Ketidaksamaan Markov dan Chebyshev</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan dua senjata pembuktian paling ampuh untuk konvergensi dalam peluang tanpa perlu mengetahui PMF/PDF eksak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan batas Markov (untuk |X_n − c|) dan Chebyshev (untuk varian) guna membuktikan X_n →^P c.</p>

  <h4>Poin bahasan</h4>
  <p>Batas Markov P(|X_n − c| > ε) ≤ E[|X_n − c|]/ε; batas Chebyshev P(|X_n − c| > ε) ≤ Var(X_n)/ε².</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika E[X_n] → c dan Var(X_n) → 0, maka X_n →^P c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan rata-rata menuju c (tak bias secara asimptotik) dan variannya menyusut ke 0; gunakan ketidaksamaan Chebyshev untuk menyelesaikan bukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk rata-rata sampel X̄_n dari n pengamatan bebas ber-mean μ dan varian σ², diperoleh E[X̄_n] = μ dan Var(X̄_n) = σ²/n → 0. Dengan Chebyshev, P(|X̄_n − μ| > ε) ≤ σ²/(nε²) → 0, sehingga X̄_n →^P μ! Latihan: hitung batas atas P(|X̄_{400} − μ| > 0,5) bila σ = 2 (hasil ≤ 0,04).</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat cukup (bukan syarat perlu; ada barisan X_n →^P 0 yang variannya tak menuju 0).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 17 (Markov &amp; Chebyshev) langsung ke Buku 19 (WLLN). Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kuadrat pada ε² di penyebut batas Chebyshev.</p>

  </details>

  <details>
  <summary><h3>C. Aljabar Sederhana Konvergensi dalam Peluang</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa jumlah, selisih, dan hasil kali dua barisan yang konvergen dalam peluang ikut konvergen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan sifat penjumlahan dan perkalian pada barisan X_n →^P X dan Y_n →^P Y.</p>

  <h4>Poin bahasan</h4>
  <p>X_n + Y_n →^P X + Y; a X_n →^P a X; X_n Y_n →^P X Y; X_n / Y_n →^P X / Y (jika Y ≠ 0).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bukti penjumlahan memakai pertidaksamaan segitiga: {|X_n+Y_n−X−Y| > ε} ⊂ {|X_n−X| > ε/2} ∪ {|Y_n−Y| > ε/2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah batas toleransi ε menjadi ε/2 untuk tiap suku lalu gunakan batas gabungan P(A ∪ B) ≤ P(A) + P(B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila X̄_n →^P μ dan Ȳ_n →^P ν, maka langsung terjamin 3X̄_n − 2Ȳ_n →^P 3μ − 2ν tanpa perlu menghitung varian gabungan. Latihan: gunakan aturan pembagian untuk menunjukkan limit peluang rasio X̄_n / Ȳ_n bila ν = 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan independensi antara X_n dan Y_n.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi Teorema Slutsky di Bab 9. Sumber: Durrett (2019, Bab 2); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuntut X_n dan Y_n saling bebas agar X_n + Y_n →^P X + Y berlaku.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan 'Berhasil pada Sebagian Besar n' vs. 'Selamanya'</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan intuisi mengapa konvergensi dalam peluang masih mengizinkan lonjakan langka terjadi berulang tanpa henti.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa 'peluang salah di waktu n kecil' berbeda dari 'hampir tak pernah salah untuk semua n besar'.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh barisan 'mesin ketik / typewriter sequence'; irisan selang yang menyapu [0, 1] tanpa henti.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada barisan typewriter, tiap ω ∈ [0, 1] mengalami nilai 1 tak hingga kali, namun lebar selang = 1/k → 0 sehingga X_n →^P 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bayangkan satu blok lonjakan lebar 1/k yang bergeser melintasi [0, 1] lalu menyusut menjadi 1/(k+1) di putaran berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika U ~ Uniform(0, 1) dan X_n adalah indikator subinterval yang makin sempit (panjang 1/2, 1/2, 1/3, 1/3, 1/3, ...), maka P(X_n ≠ 0) → 0 (jadi X_n →^P 0!), tetapi untuk setiap ω ∈ [0, 1], X_n(ω) melompat ke 1 tak hingga banyak kali! Latihan: periksa apakah X_n konvergen hampir pasti (tidak!).</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi klasik paling terkenal pemisah →^P dan →^{a.s.}.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan panggung langsung bagi Bab 4 (konvergensi hampir pasti). Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan X_n →^P 0 berarti lonjakan ke 1 akhirnya berhenti selamanya untuk setiap ω.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Cepat Uji P(|X_n − c| > ε)</h3></summary>

  <p><strong>Catatan:</strong> Melatih evaluasi langsung batas peluang dari tiga contoh sederhana (Bernoulli, Uniform, Eksponensial).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(|X_n| > ε) secara eksak dan memverifikasi apakah limitnya tepat 0.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi eksplisit menggunakan CDF masing-masing distribusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n ~ Exp(n) ⇒ P(X_n > ε) = e^{−nε} → 0 untuk setiap ε > 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus ekor kanan dari distribusi yang diketahui; substitusi parameter n; ambil limit n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n ~ Exp(n) dan ε = 0,1, pada n = 10 diperoleh e^{−1} ≈ 0,368; pada n = 50 diperoleh e^{−5} ≈ 0,0067; menuju 0 → X_n →^P 0. Latihan: uji X_n ~ Uniform(0, 1/√n) untuk ε = 0,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan singkat sebelum memasuki Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka konvergensi hampir pasti (Bab 4). Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis ekor Eksponensial(n) sebagai e^{−ε/n} (yang menuju 1 bukan 0!) karena tertukar antara parameter laju dan rata-rata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Konvergensi hampir pasti</h2></summary>

<p><em>Konteks bab:</em> Bab 4 (<em>Konvergensi hampir pasti</em>) berfokus pada menguraikan konvergensi hampir pasti berbasis lintasan dan Lemma Borel-Cantelli pertama dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Definisi Formal Konvergensi Hampir Pasti (X_n →^{a.s.} X)</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan mode konvergensi terkuat berbasis lintasan (pointwise): dengan peluang 1, barisan angka X_n(ω) benar-benar menuju X(ω).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan definisi P(lim_{n→∞} X_n = X) = 1 dan membedakannya dari posisi limit pada konvergensi dalam peluang.</p>

  <h4>Poin bahasan</h4>
  <p>Posisi 'lim' di DALAM P(·) vs. di LUAR P(·); istilah 'with probability 1' (w.p.1) atau 'almost surely' (a.s.).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n →^{a.s.} X ⇔ P({ω ∈ Ω : lim_{n→∞} X_n(ω) = X(ω)}) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati perilaku satu lintasan utuh X_1(ω), X_2(ω), X_3(ω), ...; tentukan himpunan ω yang gagal konvergen dan tunjukkan peluangnya tepat 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada U ~ Uniform(0, 1), definisikan X_n(ω) = ω^n. Untuk semua ω ∈ [0, 1), ω^n → 0; hanya ω = 1 yang menuju 1. Karena P({1}) = 0, maka X_n →^{a.s.} 0! Latihan: uji apakah Y_n(ω) = n·ω^n konvergen hampir pasti ke 0 pada Uniform(0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Mode konvergensi utama untuk Hukum Bilangan Besar Kuat (Buku 19).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan kontras langsung terhadap Bab 3A. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira konvergensi hampir pasti mewajibkan 100% semua ω ∈ Ω konvergen tanpa boleh ada himpunan pengecualian berpeluang 0.</p>

  </details>

  <details>
  <summary><h3>B. Syarat Jumlah Peluang Terbatas: Lemma Borel-Cantelli Pertama</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan alat bukti paling praktis untuk menunjukkan X_n →^{a.s.} X tanpa harus melacak tiap ω secara manual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kriteria Σ_{n=1}^∞ P(|X_n − X| > ε) < ∞ untuk membuktikan konvergensi hampir pasti.</p>

  <h4>Poin bahasan</h4>
  <p>Pernyataan Lemma Borel-Cantelli Pertama: jika Σ P(A_n) < ∞, maka P(A_n terjadi tak hingga kali) = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∀ε > 0, Σ_{n=1}^∞ P(|X_n − X| > ε) < ∞, maka X_n →^{a.s.} X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung atau batasi P(|X_n − X| > ε); uji apakah deret Σ P(...) konvergen (misal deret-p dengan p > 1 atau geometri).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n bernilai 1 (peluang 1/n²) dan 0 (1 − 1/n²), karena Σ 1/n² = π²/6 < ∞, Lemma Borel-Cantelli menjamin X_n = 1 hanya terjadi berhingga kali dengan peluang 1, jadi X_n →^{a.s.} 0! Latihan: uji konvergensi hampir pasti bila peluang X_n = 1 adalah 2^{−n}.</p>

  <h4>Batas Cakupan</h4>
  <p>Lemma Borel-Cantelli kedua (untuk peristiwa independen) disinggung ringkas sebagai pembanding.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membuktikan versi cepat SLLN dengan momen ke-4 (Buku 19). Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira syarat Σ P(|X_n − X| > ε) < ∞ adalah syarat wajib (padahal hanya syarat cukup; deret divergen 1/n pun tetap bisa a.s. jika dependen!).</p>

  </details>

  <details>
  <summary><h3>C. Uji Konvergensi dengan Momen Keempat (E[X_n^4] = O(1/n²))</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan mengapa batas Chebyshev biasa (1/n) gagal memenuhi Borel-Cantelli sedangkan momen keempat (1/n²) langsung lolos!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ketidaksamaan Markov orde empat P(|X_n| > ε) ≤ E[X_n^4]/ε⁴ untuk membuktikan →^{a.s.}.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan deret harmonik Σ 1/n = ∞ (gagal) vs. Σ 1/n² < ∞ (lolos).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Σ E[(X_n − c)^4] < ∞, maka X_n →^{a.s.} c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari batas atas E[(X_n − c)^4]; bagi dengan ε⁴; periksa apakah hasil jumlahnya berhingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila E[(X̄_n − μ)^4] ≤ C/n², maka P(|X̄_n − μ| > ε) ≤ C/(n² ε⁴). Karena Σ 1/n² < ∞, langsung terbukti X̄_n →^{a.s.} μ! Latihan: hitung mengapa E[(X̄_n − μ)²] = σ²/n belum cukup untuk langsung memakai Borel-Cantelli.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik pembuktian klasik SLLN ringan (tanpa teknik pemotongan Kolmogorov).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 17 dan Bab 4B langsung ke Buku 19. Sumber: Durrett (2019, Bab 2); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menerapkan Borel-Cantelli langsung pada batas Chebyshev σ²/(nε²) padahal deret harmonik Σ 1/n divergen!</p>

  </details>

  <details>
  <summary><h3>D. Menjelaskan Konvergensi Hampir Pasti untuk Orang Awam</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan analogi grafis lintasan tunggal agar makna konvergensi hampir pasti tidak terasa abstrak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perilaku lintasan tunggal yang menetap di dalam pita [c − ε, c + ε] dari lonjakan berulang.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep waktu acak N(ω) setelah itu |X_n(ω) − c| ≤ ε untuk SEMUA n ≥ N(ω).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekuivalen: ∀ε > 0, P(∃N : ∀n ≥ N, |X_n − c| ≤ ε) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar beberapa lintasan acak sebagai kurva waktu; tandai pita mendatar c ± ε; konvergensi a.s. berarti hampir setiap kurva akhirnya tinggal permanen di dalam pita.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lempar koin adil, hampir setiap rangkaian panjang lemparan memiliki proporsi Angka yang akhirnya masuk permanen ke pita [0,49; 0,51] dan tak pernah keluar lagi setelah suatu lemparan ke-N. Latihan: tafsirkan mengapa N(ω) bisa berbeda-beda antar dua orang yang sama-sama melempar koin.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi visual tanpa notasi lim sup / lim inf rumit.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas perbedaan LLN Lemah vs. Kuat di Buku 19. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ada satu bilangan tetap N yang berlaku serentak untuk semua ω (itu bukan a.s., tetapi konvergensi seragam).</p>

  </details>

  <details>
  <summary><h3>E. Aljabar Lintasan: Jumlah, Perkalian, dan Fungsi Kontinu</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa karena hampir pasti hanyalah limit kalkulus biasa di tiap ω, seluruh aturan limit kalkulus berlaku langsung!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan jumlah, hasil kali, dan komposisi kontinu pada barisan X_n →^{a.s.} X.</p>

  <h4>Poin bahasan</h4>
  <p>g(X_n) →^{a.s.} g(X) untuk g kontinu; X_n + Y_n →^{a.s.} X + Y.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan dua himpunan berpeluang 1 tetap berpeluang 1 (P(A ∩ B) = 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan teorema limit kalkulus biasa pada himpunan ω tempat kedua barisan sama-sama konvergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila X̄_n →^{a.s.} μ dan s_n² →^{a.s.} σ² > 0, maka otomatis X̄_n / s_n →^{a.s.} μ/σ. Latihan: jelaskan mengapa aturan ini tetap berlaku untuk g(x) = e^x atau g(x) = √|x|.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 4 sebelum masuk ke mode rata-rata L^r di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pemetaan kontinu di Bab 9. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat penyebut X ≠ 0 saat mengambil limit hampir pasti dari 1/X_n.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Konvergensi dalam rata-rata</h2></summary>

<p><em>Konteks bab:</em> Bab 5 (<em>Konvergensi dalam rata-rata</em>) berfokus pada mengenalkan konvergensi rata-rata L^r, dekomposisi bias-varian, serta contoh tandingan dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Definisi Konvergensi dalam L^r (E[|X_n − X|^r] → 0)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan mode konvergensi berbasis besar galat rata-rata yang sangat populer dalam statistika (MSE) dan pemrosesan sinyal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan definisi L¹ (mean absolute) dan L² (mean square) serta menghitungnya pada contoh sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>Kasus utama r = 1 (L¹) dan r = 2 (L²); hubungan MSE = Bias² + Varian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n →^{L^r} X ⇔ lim_{n→∞} E[|X_n − X|^r] = 0 (untuk r ≥ 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih X_n − X; pangkatkan nilai mutlaknya dengan r; ambil nilai harapan dan uji limit n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk rata-rata sampel X̄_n, E[(X̄_n − μ)²] = Var(X̄_n) = σ²/n → 0, sehingga X̄_n →^{L²} μ! Latihan: uji apakah X_n = 1/n dengan peluang 1 dan X_n = 1/√n berpeluang 1 sama-sama konvergen L² ke 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada r = 1 dan r = 2 untuk mahasiswa S1.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat momen Buku 07/17 ke mode konvergensi. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira konvergensi L² hanya memeriksa apakah rata-ratanya menuju μ (lupa memeriksa penyusutan variannya!).</p>

  </details>

  <details>
  <summary><h3>B. Dekomposisi Bias-Varian untuk Konvergensi L²</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan jalan pintas luar biasa: X_n →^{L²} c jika dan hanya jika Bias menuju 0 DAN Varian menuju 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan E[(X_n − c)²] = (E[X_n] − c)² + Var(X_n) dan menggunakannya untuk uji L².</p>

  <h4>Poin bahasan</h4>
  <p>MSE(X_n) = Bias(X_n)² + Var(X_n); syarat perlu dan cukup menuju 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n →^{L²} c ⇔ E[X_n] → c DAN Var(X_n) → 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bias E[X_n] − c dan varian Var(X_n) secara terpisah; jumlahkan kuadrat bias dan varian untuk mendapatkan MSE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: estimator varian sampel bias s_b² memiliki E[s_b²] = ((n − 1)/n)σ² → σ² (bias → 0) dan varian → 0, sehingga s_b² →^{L²} σ². Latihan: hitung MSE X_n = X̄_n + 1/n terhadap μ dan uji apakah menuju 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat analisis estimator paling penting menuju cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan langsung dari uji Chebyshev Bab 3B. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku bias² ketika mengevaluasi E[(X_n − c)²] pada barisan yang belum tak bias.</p>

  </details>

  <details>
  <summary><h3>C. Hirarki Dalam L^r: L² Lebih Kuat dari L¹</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika E[|X_n − X|²] → 0, maka E[|X_n − X|] juga pasti menuju 0 (dan bukan sebaliknya!).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ketidaksamaan Cauchy-Schwarz/Jensen E[|Z|] ≤ √E[Z²] dan membuat contoh tandingan L¹ ⇏ L².</p>

  <h4>Poin bahasan</h4>
  <p>Untuk s > r ≥ 1: X_n →^{L^s} X ⇒ X_n →^{L^r} X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[|X_n − X|] ≤ (E[|X_n − X|²])^{1/2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan L² ⇒ L¹, terapkan Jensen pada fungsi cembung z²; untuk menolak kebalikannya, buat nilai besar berpeluang 1/n².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh tandingan L¹ ⇏ L²: definisikan X_n = n (peluang 1/n²) dan 0 (1 − 1/n²). Diperoleh E[|X_n|] = n/n² = 1/n → 0 (L¹ lulus!), tetapi E[X_n²] = n²/n² = 1 ≠ 0 (L² gagal!). Latihan: buktikan bahwa jika X_n = n (peluang 1/n^{3/2}), maka L¹ lulus tetapi L² gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringkat L^r dasar untuk r = 1, 2.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi peta implikasi Bab 6. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semakin besar r semakin mudah dipenuhi (padahal semakin besar r semakin ketat syarat ekornya!).</p>

  </details>

  <details>
  <summary><h3>D. Contoh Tandingan: Hampir Pasti Tidak Menjamin L¹ maupun L²</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan mengapa lonjakan sangat tinggi dengan peluang sangat kecil mampu merusak rata-rata meski hampir pasti menuju 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis X_n = n (peluang 1/n²) dan X_n = 2^n (peluang 1/n²) sebagai contoh a.s. namun tidak L².</p>

  <h4>Poin bahasan</h4>
  <p>Peran ekor ekstrem terhadap momen; pemisahan antara lintasan ω dan ekspektasi rata-rata.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n = n (p = 1/n²), 0 (1 − 1/n²): X_n →^{a.s.} 0 (Borel-Cantelli), namun E[X_n²] = 1 ↛ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan a.s. memakai Borel-Cantelli Σ 1/n² < ∞; hitung E[X_n²] untuk menunjukkan nilainya tidak menuju 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n = n dengan peluang 1/n², 99,99% orang pada n = 100 mendapat tepat 0 dan lonjakan akhirnya berhenti selamanya — namun ekspektasi kuadratnya tetap 1! Latihan: cari peluang p_n = 1/n² dengan nilai X_n = n² dan hitung E[X_n] serta E[X_n²].</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh tandingan utama untuk peta implikasi Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjawab salah kaprah paling umum bahwa →^{a.s.} selalu lebih kuat daripada semua mode lain. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan X_n →^{a.s.} X otomatis menjamin E[X_n] → E[X].</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Empat Mode dan Notasinya</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan kotak ringkas definisi keempat mode sebelum membandingkan seluruh hubungan implikasinya di Bab 6.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis keempat definisi matematis secara presisi beserta satu contoh khas masing-masing.</p>

  <h4>Poin bahasan</h4>
  <p>Sebaran (→^d), Peluang (→^P), Hampir pasti (→^{a.s.}), Rata-rata ke-r (→^{L^r}).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan 4 baris: F_n(x)→F(x); P(|X_n−X|>ε)→0; P(lim X_n=X)=1; E[|X_n−X|^r]→0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kotak ringkas ini sebagai acuan ketika masuk ke diagram panah Bab 6.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji X_n = 0 (1 − 1/n) dan √n (1/n): →^d 0, →^P 0, →^{L¹} 0 (E = 1/√n → 0), tetapi E[X_n²] = 1 (tidak →^{L²} 0!). Latihan: tentukan mode mana saja yang dipenuhi oleh X_n = n (peluang 1/n) dan 0 (1 − 1/n).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 5 tepat sebelum menyatukan seluruh panah implikasi di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2–5 menuju Bab 6 (hubungan antar mode). Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simbol lim di dalam P(·) untuk konvergensi dalam peluang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Hubungan antar mode</h2></summary>

<p><em>Konteks bab:</em> Bab 6 (<em>Hubungan antar mode</em>) berfokus pada memetakan seluruh diagram panah implikasi antar mode beserta contoh tandingan pembaliknya dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Diagram Panah Utama: Implikasi yang Selalu Berlaku</h3></summary>

  <p><strong>Catatan:</strong> Menggambar peta utama seluruh hubungan konvergensi agar pembaca bisa langsung membacanya sekali lihat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dan membuktikan tiga implikasi dasar: L^r ⇒ P, a.s. ⇒ P, dan P ⇒ d.</p>

  <h4>Poin bahasan</h4>
  <p>Rantai utama: (a.s. dan L^r) ⇒ P ⇒ d; ketidakadaan hubungan umum antara a.s. dan L^r.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a.s. ⇒ P; L^r ⇒ P; P ⇒ d; L² ⇒ L¹.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hafalkan satu kalimat kunci: 'Hampir pasti dan L^r sama-sama mengalahkan Peluang, dan Peluang mengalahkan Sebaran; namun a.s. dan L^r tidak saling mengalahkan.'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: begitu berhasil membuktikan X̄_n →^{L²} μ (cukup dari σ²/n → 0!), secara otomatis Anda sudah membuktikan X̄_n →^{L¹} μ, X̄_n →^P μ, DAN X̄_n →^d μ sekaligus! Latihan: gambarkan kembali diagram 5 simpul (L², L¹, a.s., P, d) beserta semua panah sahnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta implikasi tanpa syarat tambahan; arah sebaliknya dibahas di subbab B–D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pusat gravitasi seluruh Buku 18. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar panah dari a.s. menuju L¹ atau dari L² menuju a.s. tanpa syarat tambahan.</p>

  </details>

  <details>
  <summary><h3>B. Ringkasan Bukti L^r ⇒ P dan a.s. ⇒ P</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa kedua mode kuat selalu mendorong konvergensi dalam peluang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan bukti 2 baris L^r ⇒ P memakai Markov dan memahami intuisi a.s. ⇒ P.</p>

  <h4>Poin bahasan</h4>
  <p>Markov: P(|X_n − X| > ε) ≤ E[|X_n − X|^r] / ε^r → 0; kontinuitas peluang dari atas untuk a.s. ⇒ P.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∀ε > 0: P(|X_n − X| > ε) ≤ E[|X_n − X|^r] / ε^r.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk L^r ⇒ P, langsung bagi momen ke-r dengan ε^r; untuk a.s. ⇒ P, amati bahwa kejadian '|X_n − X| > ε' adalah bagian dari '∃k ≥ n : |X_k − X| > ε' yang mengecil ke 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila E[(X_n − 5)²] = 4/n, maka P(|X_n − 5| > 0,2) ≤ 4/(0,04n) = 100/n → 0. Latihan: tuliskan batas serupa untuk konvergensi L¹ dengan E[|X_n − 5|] = 2/√n.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti intuitif dan aljabar singkat tingkat S1.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat hubungan Bab 3–5. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pangkat r pada ε^r saat menerapkan Markov untuk L^r ⇒ P.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa a.s. dan L² Tidak Saling Mengimplikasikan?</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan dua contoh tandingan klasik yang membuktikan kedua cabang ini berdiri sejajar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan contoh typewriter (a.s. gagal, L² lulus) dari contoh lonjakan 1/n² (a.s. lulus, L² gagal).</p>

  <h4>Poin bahasan</h4>
  <p>Dua arah panah yang putus: L² ⇏ a.s. dan a.s. ⇏ L².</p>

  <h4>Definisi &amp; notasi</h4>
  <p>L² gagal ⇒ a.s.: X_n = indikator typewriter (p = 1/k → 0, E[X_n²] = 1/k → 0, tetapi tak berhenti). a.s. gagal ⇒ L²: X_n = n (p = 1/n²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menghadapi soal Benar/Salah tentang panah balik, segera panggil salah satu dari dua contoh tandingan ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada typewriter, E[X_n²] = 1/k → 0 sehingga L² lulus, tetapi hampir pasti gagal; pada lonjakan X_n = n (p = 1/n²), hampir pasti lulus (Borel-Cantelli), tetapi E[X_n²] = 1 sehingga L² gagal. Latihan: klasifikasikan status kelulusan ke-4 mode untuk X_n = √n (p = 1/n).</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci menjawab soal konseptual tersulit di ujian teori probabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3D dan Bab 5D dalam satu perbandingan tajam. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira L² adalah mode paling kuat yang mengalahkan segalanya termasuk hampir pasti.</p>

  </details>

  <details>
  <summary><h3>D. Kapan Konvergensi Lemah Berbalik Menjadi Kuat?</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan tiga jembatan balik terkenal: limit konstanta (d ⇒ P), batas seragam/terdominasi (P ⇒ L^r), dan subbarisan (P ⇒ a.s.).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan syarat tambahan yang membalik arah panah diagram Bab 6A.</p>

  <h4>Poin bahasan</h4>
  <p>1. X_n →^d c ⇒ X_n →^P c; 2. |X_n| ≤ M (terbatas seragam) + P ⇒ L^r; 3. P ⇒ terdapat subbarisan n_k dengan a.s.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika limit c adalah bilangan konstanta: X_n →^d c ⇔ X_n →^P c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah limit berupa angka tetap c atau apakah variabel terbatas |X_n| ≤ M (misal proporsi di [0, 1]) sebelum membalik panah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proporsi sampel X̄_n dari koin selalu berada di dalam [0, 1] (terbatas M = 1), sehingga bukti X̄_n →^P 0,5 langsung menjamin X̄_n →^{L²} 0,5 dan X̄_n →^{L¹} 0,5! Latihan: jelaskan mengapa contoh tandingan X_n = n (p = 1/n²) tidak bisa dicegah oleh syarat X_n →^P 0 saja.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema balik versi ringkas tanpa pengantar uniform integrability penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2C dengan tabel ringkas Bab 11. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai X_n →^d X ⇒ X_n →^P X padahal X adalah peubah acak non-konstan seperti N(0, 1).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pengujian Empat Mode Sekaligus</h3></summary>

  <p><strong>Catatan:</strong> Melatih evaluasi satu contoh barisan lengkap terhadap keempat mode konvergensi sekaligus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel cek ✓/✗ untuk {d, P, a.s., L¹, L²} pada barisan tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Format jawaban cepat 5 kolom; verifikasi konsistensi terhadap diagram panah Bab 6A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan konsistensi: tidak mungkin ✓ di a.s. tetapi ✗ di P, atau ✓ di P tetapi ✗ di d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari mode termudah (biasanya P atau L²), isi panah turunannya otomatis, lalu uji mode teratas yang tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n = 2^n dengan peluang 1/n² dan 0 sisanya: Σ 1/n² < ∞ ⇒ a.s. ✓ (otomatis P ✓ dan d ✓), tetapi E[X_n] = 2^n/n² → ∞ ⇒ L¹ ✗ dan L² ✗. Latihan: lengkapi 5 kolom untuk X_n = 1/n (p = 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 6 sebelum masuk ke metode fungsi pembangkit (Bab 7–8).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca ke tabel mode konvergensi Bab 11. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hasil tabel yang melanggar panah implikasi (misal L² ✓ tetapi P ✗).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Teorema penghubung dengan fungsi pembangkit</h2></summary>

<p><em>Konteks bab:</em> Bab 7 (<em>Teorema penghubung dengan fungsi pembangkit</em>) berfokus pada memanfaatkan fungsi pembangkit momen (MGF) dan peluang (PGF) untuk membuktikan limit sebaran dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Fungsi Pembangkit Momen (MGF) dan Perannya</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan MGF M_X(t) = E[e^{tX}] sebagai 'sidik jari' distribusi yang sangat mudah dipakai untuk penjumlahan peubah bebas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengingat definisi dan sifat utama MGF untuk menghubungkan barisan jumlah dengan limit distribusi.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi M_X(t) = E[e^{tX}]; sifat faktorisasi M_{X+Y}(t) = M_X(t) M_Y(t) bila bebas; MGF standar Normal e^{t²/2} dan Poisson e^{λ(e^t−1)}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M_X(t) = E[e^{tX}] (terdefinisi di suatu selang |t| < h).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta M_{aX+b}(t) = e^{bt} M_X(at) dan M_{Σ X_i}(t) = [M_X(t)]^n untuk menghitung MGF barisan jumlah dengan sangat cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n ~ Poisson(λ), M_{X_n}(t) = exp(λ(e^t − 1)). Untuk Z ~ N(0, 1), M_Z(t) = exp(t²/2). Latihan: hitung MGF untuk X ~ Binomial(n, λ/n) yaitu (1 + (λ/n)(e^t − 1))^n dan perhatikan bentuknya!</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan: MGF tidak selalu ada di sekitar 0 (misal distribusi Cauchy); fungsi karakteristik Bab 8 selalu ada.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat bukti utama CLT (Buku 20) versi S1. Sumber: Ross (2019, Bab 7 &amp; 8); Blitzstein &amp; Hwang (2019, Bab 6 &amp; 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira MGF ada untuk semua distribusi tanpa memeriksa syarat konvergensi ekspektasi.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Konvergensi MGF: M_n(t) → M(t) ⇒ X_n →^d X</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan teorema jembatan hebat yang memungkinkan membuktikan limit distribusi cukup dengan mengambil limit kalkulus fungsi satu peubah t!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan teorema konvergensi MGF untuk membuktikan limit Binomial → Poisson dan dasar CLT.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat terdefinisi di suatu selang terbuka (−h, h) di sekitar 0; identifikasi distribusi limit dari bentuk M(t).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika M_{X_n}(t) → M_X(t) untuk semua |t| < h, maka X_n →^d X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis M_{X_n}(t); ambil limit n → ∞ dengan t tetap; kenali bentuk M_X(t) yang muncul dari daftar MGF baku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n ~ Binomial(n, λ/n), M_{X_n}(t) = [1 + λ(e^t − 1)/n]^n → exp(λ(e^t − 1)), yang merupakan MGF tepat dari Poisson(λ)! Latihan: hitung limit MGF dari X_n = S_n/n untuk S_n ~ Gamma(n, 1) (menuju e^t ⇒ degenerat 1!).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian penuh sifat ketunggalan MGF tidak diulas (domain analisis kompleks/Fourier).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung Bab 2B dengan Bab 10 dan Buku 20. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek limit di satu titik t = 0 (di mana M_n(0) selalu bernilai 1 untuk semua distribusi!).</p>

  </details>

  <details>
  <summary><h3>C. Fungsi Pembangkit Peluang (PGF) untuk Peubah Diskrit</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan padanan lebih sederhana khusus untuk peubah bernilai ℕ₀: G_X(s) = E[s^X].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan limit G_{X_n}(s) → G_X(s) untuk membuktikan konvergensi dalam sebaran diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi G_X(s) = Σ_{k=0}^∞ p_k s^k untuk |s| ≤ 1; selalu ada karena |s| ≤ 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>G_{X_n}(s) → G_X(s) untuk s ∈ [0, 1] ⇒ X_n →^d X (untuk X_n, X ∈ ℕ₀).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung [1 − p_n + p_n s]^n; substitusikan p_n = λ/n lalu ambil limit n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk Binomial(n, λ/n), G_{X_n}(s) = [1 + λ(s − 1)/n]^n → e^{λ(s−1)}, langsung dikenali sebagai PGF Poisson(λ). Latihan: uji limit PGF dari Geometrik(p = λ/n) yang diskalakan n^{-1}·X_n.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk variabel bernilai bilangan bulat tak negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan ringan MGF pada Bab 18. Sumber: Grimmett &amp; Stirzaker (2020, Bab 5); Ross (2019, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan G_X(s) untuk peubah bernilai negatif atau kontinu (gunakan MGF atau CF).</p>

  </details>

  <details>
  <summary><h3>D. Metode Momen (Sekilas): Kapan Momen Menentukan Distribusi?</h3></summary>

  <p><strong>Catatan:</strong> Memberi wawasan bahwa pada banyak distribusi klasik, bila E[X_n^k] → E[X^k] untuk semua k = 1, 2, ..., maka X_n →^d X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami prinsip umum metode momen dan syarat ketunggalan momen Carleman.</p>

  <h4>Poin bahasan</h4>
  <p>E[X_n^k] → E[X^k] ∀k ≥ 1; kaitan dengan deret Taylor MGF.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada distribusi baku (Normal, Poisson, Eksponensial), konvergensi seluruh momen menjamin X_n →^d X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sebagai intuisi tambahan: tidak perlu menghitung seluruh CDF bila seluruh momen cocok dengan Normal (0, 1, 0, 3, ...).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: momen ganjil N(0, 1) semuanya 0 dan momen genap ke-2m adalah (2m−1)!! (1, 3, 15, ...); bila seluruh momen Z_n menuju barisan ini, maka Z_n →^d N(0, 1). Latihan: hitung momen faktorial ke-k Binomial(n, λ/n) dan lihat limitnya menuju λ^k (momen faktorial Poisson(λ)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; kasus patologis (lognormal) tidak ditentukan unik oleh momennya.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum versi paling umum (fungsi karakteristik) di Bab 8. Sumber: Durrett (2019, Bab 3); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira konvergensi mean dan varian saja (k = 1, 2) sudah cukup memastikan konvergensi ke Normal.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pemilihan Alat Pembangkit</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan PGF (diskrit ℕ₀), MGF (hampir semua distribusi baku), dan CF (semua distribusi tanpa kecuali).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih fungsi pembangkit paling sederhana yang selalu eksis untuk masalah yang sedang dihadapi.</p>

  <h4>Poin bahasan</h4>
  <p>PGF (|s| ≤ 1), MGF (|t| < h), CF (t ∈ ℝ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu ada: PGF (untuk ℕ₀) dan CF (untuk semua ℝ); mungkin tidak ada: MGF (misal Cauchy).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk peubah diskrit ℕ₀ pilih PGF; untuk CLT Normal/Gamma pilih MGF; untuk kasus umum tanpa momen pilih CF (Bab 8).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk membuktikan rata-rata n peubah Cauchy tetap berdistribusi Cauchy, MGF gagal total (tak terhingga!), sehingga wajib memakai fungsi karakteristik e^{−|t|} di Bab 8! Latihan: pilih alat terbaik untuk membuktikan limit Binomial(n, p) menuju Normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan strategi pembuktian.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 7 langsung ke Bab 8 (Teorema Kontinuitas Lévy). Sumber: Grimmett &amp; Stirzaker (2020, Bab 5); Durrett (2019, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan MGF pada distribusi berekor berat seperti Cauchy atau t-Student.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teorema kontinuitas</h2></summary>

<p><em>Konteks bab:</em> Bab 8 (<em>Teorema kontinuitas</em>) berfokus pada menyajikan fungsi karakteristik dan Teorema Kontinuitas Lévy beserta sketsa bukti CLT dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Fungsi Karakteristik φ_X(t) = E[e^{itX}]</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan versi bilangan kompleks dari MGF yang selalu ada dan bernilai terbatas |φ_X(t)| ≤ 1 untuk seluruh distribusi!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung atau mengenali fungsi karakteristik baku dari Normal, Poisson, dan Cauchy.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus Euler e^{itX} = cos(tX) + i sin(tX); sifat |φ_X(t)| ≤ 1 dan φ_X(0) = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>φ_X(t) = E[e^{itX}] = E[cos(tX)] + i E[sin(tX)] untuk semua t ∈ ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat φ_{aX+b}(t) = e^{ibt} φ_X(at) dan φ_{X+Y}(t) = φ_X(t)φ_Y(t) bila bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Normal(0, 1) memiliki φ(t) = e^{−t²/2}; Poisson(λ) memiliki φ(t) = exp(λ(e^{it} − 1)); Cauchy(0, 1) memiliki φ(t) = e^{−|t|}. Latihan: periksa φ_X(0) = 1 dan |φ_X(t)| ≤ 1 pada ketiga rumus tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan operasional tanpa pembuktian inversi Fourier.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7E dengan alat analisis paling universal di teori probabilitas. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan tanda pangkat MGF Normal (+t²/2) dengan CF Normal (−t²/2).</p>

  </details>

  <details>
  <summary><h3>B. Pernyataan Teorema Kontinuitas Lévy</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan teorema penghubung paling agung antara konvergensi dalam sebaran dan limit titik fungsi karakteristik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan kedua arah (⇔) Teorema Kontinuitas Lévy beserta syarat 'kontinu di t = 0'.</p>

  <h4>Poin bahasan</h4>
  <p>Arah maju (d ⇒ φ pointwise); arah balik (φ_n(t) → φ(t) dan φ kontinu di 0 ⇒ X_n →^d X).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n →^d X ⇔ ∀t ∈ ℝ, φ_{X_n}(t) → φ_X(t) (dengan φ kontinu di t = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil limit n → ∞ pada φ_{X_n}(t) untuk t tetap; periksa apakah fungsi limitnya kontinu di t = 0; simpulkan distribusi limitnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk rata-rata n variabel Cauchy(0, 1) bebas, φ_{X̄_n}(t) = [φ(t/n)]^n = [e^{−|t|/n}]^n = e^{−|t|} (konstan terhadap n dan kontinu di 0!). Jadi X̄_n selalu tetap berdistribusi Cauchy(0, 1) dan TIDAK menyusut ke satu titik! Latihan: uji limit φ(t) = e^{−t²/(2n)} saat n → ∞ (menuju 1, kontinu di 0 → degenerat 0!).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan secara tajam mengapa LLN gagal pada distribusi Cauchy.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi Bab 7 Buku 19 (LLN tanpa varian) dan bukti CLT Buku 20. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kontinuitas fungsi limit φ(t) di t = 0 (bila φ(t) = 1 di 0 dan 0 di luar 0, massa kabur ke tak hingga!).</p>

  </details>

  <details>
  <summary><h3>C. Sketsa Bukti CLT Memakai Ekspansi Taylor φ_X(t)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kekuatan dramatis Teorema Kontinuitas Lévy dengan menurunkan kurva lonceng e^{−t²/2} dalam 4 baris.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengikuti ekspansi φ_X(t) = 1 − (t²/2) + o(t²) untuk memperoleh limit (1 − t²/(2n))^n → e^{−t²/2}.</p>

  <h4>Poin bahasan</h4>
  <p>Mean 0 dan varian 1; substitusi t/√n; limit eksponensial klasik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>φ_{Z_n}(t) = [φ_X(t/√n)]^n = [1 − t²/(2n) + o(1/n)]^n → e^{−t²/2}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan asumsi E[X] = 0 (hilangkan suku it) dan E[X²] = 1 (suku −t²/2); pangkatkan n lalu ambil limit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lempar koin simetris ±1, φ(t) = cos(t). Substitusi t/√n memberi [cos(t/√n)]^n ≈ [1 − t²/(2n)]^n. Pada n = 20 dan t = 1: (1 − 1/40)^{20} ≈ 0,6027, cos(1/√20)^{20} ≈ 0,6040, vs. e^{−0,5} ≈ 0,6065! Latihan: hitung untuk n = 100 dan t = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Sketsa bukti elegan; pembahasan aplikasi CLT penuh ada di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 18 secara mulus ke Buku 20. Sumber: Durrett (2019, Bab 3); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis suku kedua sebagai +t²/2 alih-alih −t²/2 karena lupa sifat i² = −1.</p>

  </details>

  <details>
  <summary><h3>D. Menghindari Jebakan 'Massa Kabur ke Tak Hingga'</h3></summary>

  <p><strong>Catatan:</strong> Memberi satu contoh konkret fungsi limit φ(t) yang tidak kontinu di 0 sehingga tidak ada distribusi limit yang sah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri kegagalan tightness pada barisan X_n ~ N(0, n).</p>

  <h4>Poin bahasan</h4>
  <p>Untuk X_n ~ N(0, n), φ_n(t) = e^{−n t²/2} → 1 (jika t = 0) dan 0 (jika t ≠ 0).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Limit tersebut lompat di t = 0 sehingga melanggar syarat Lévy.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa limit φ_n(t) tepat di t = 0 vs. di dekat t = 0; bila muncul loncatan, simpulkan distribusi tidak konvergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n ~ N(0, n), lebar kurva lonceng √n terus meledak tak terbatas; peluang jatuh di [−10, 10] menyusut ke 0 sehingga tidak ada distribusi limit pada ℝ. Latihan: uji apa yang terjadi pada φ_n(t) untuk X_n ~ Uniform(−n, n).</p>

  <h4>Batas Cakupan</h4>
  <p>Penguatan konseptual syarat kontinuitas di 0.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman Bab 8B dan Bab 2B. Sumber: Grimmett &amp; Stirzaker (2020, Bab 5); Durrett (2019, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap limit titik fungsi karakteristik otomatis adalah fungsi karakteristik suatu distribusi.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Tiga Fungsi Jembatan</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 8 dengan daftar periksa kapan memakai PGF, MGF, atau CF untuk konvergensi distribusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan domain, eksistensi, dan contoh limit favorit dari ketiga fungsi.</p>

  <h4>Poin bahasan</h4>
  <p>PGF (s ∈ [0,1]), MGF (t ∈ (−h,h)), CF (t ∈ ℝ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CF adalah satu-satunya alat yang bekerja untuk SEMUA distribusi tanpa syarat momen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan CF saat menangani Cauchy atau pembuktian teorema umum; gunakan MGF/PGF saat mengerjakan soal cepat S1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan Binomial(n, λ/n) → Poisson(λ) sama bersihnya dengan PGF, MGF, maupun CF. Latihan: sebutkan satu keunggulan utama CF atas MGF dan satu keunggulan praktis MGF atas CF.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup blok fungsi pembangkit sebelum masuk ke pemetaan kontinu Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7–8 ke Bab 9 (Continuous Mapping Theorem). Sumber: Grimmett &amp; Stirzaker (2020, Bab 5 &amp; 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka teorema kontinuitas hanya berlaku pada bilangan real karena terbiasa dengan MGF.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teorema pemetaan kontinu</h2></summary>

<p><em>Konteks bab:</em> Bab 9 (<em>Teorema pemetaan kontinu</em>) berfokus pada menerapkan Continuous Mapping Theorem dan Teorema Slutsky pada ekspresi statistik dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Pernyataan Continuous Mapping Theorem (CMT)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan teorema super praktis: jika X_n konvergen ke X dan g kontinu, maka g(X_n) ikut konvergen ke g(X)!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan CMT pada ketiga mode sekaligus: dalam sebaran, dalam peluang, dan hampir pasti.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat himpunan titik diskontinuitas D_g berpeluang nol P(X ∈ D_g) = 0; fungsi kontinu x², |x|, e^x, sin(x).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika g kontinu pada support X: X_n →^{d/P/a.s.} X ⇒ g(X_n) →^{d/P/a.s.} g(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek mode konvergensi asal; cek apakah fungsi g kontinu di seluruh nilai yang mungkin diambil X; terapkan g langsung ke kedua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika Z_n →^d N(0, 1), maka dengan g(x) = x² (kontinu!) langsung diperoleh Z_n² →^d χ²₁ (khi-kuadrat 1 derajat bebas)! Begitu juga jika X̄_n →^P μ, maka e^{X̄_n} →^P e^μ. Latihan: tentukan distribusi limit |Z_n| dan 1/(1 + Z_n²) bila Z_n →^d N(0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup d, P, dan a.s. (TIDAK otomatis berlaku untuk L^r tanpa syarat tambahan!).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat kerja utama statistika asimptotik. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan CMT pada fungsi tak kontinu seperti indikator I(x > 0) ketika X memiliki massa tepat di x = 0.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Slutsky untuk Penjumlahan dan Perkalian</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan pasangan paling berguna bagi CMT saat satu barisan menuju distribusi X dan barisan lain menuju KONSTANTA c.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan X_n + Y_n →^d X + c dan X_n Y_n →^d cX ketika X_n →^d X dan Y_n →^P c.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat krusial: salah satu barisan HARUS menuju konstanta c (tidak cukup X_n →^d X dan Y_n →^d Y!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X_n →^d X dan Y_n →^P c, maka: X_n + Y_n →^d X + c; X_n Y_n →^d cX; X_n / Y_n →^d X / c (c ≠ 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan salah satu suku konvergen dalam peluang ke angka tetap c; substitusi angka c tersebut ke posisi Y_n di limit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam statistik t-Student, Z_n = √n(X̄_n − μ)/σ →^d N(0, 1) dan s_n/σ →^P 1. Menurut Slutsky, t_n = Z_n / (s_n/σ) →^d N(0, 1)/1 = N(0, 1)! Latihan: tentukan limit distribusi (X_n / Y_n) + W_n bila X_n →^d N(0, 1), Y_n →^P 2, dan W_n →^P 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Salah satu teorema terpenting yang menjembatani probabilitas ke inferensi statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3C ke konvergensi dalam sebaran. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Slutsky ketika kedua barisan sama-sama konvergen dalam sebaran ke peubah acak non-konstan.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa X_n →^d X dan Y_n →^d Y Tidak Menjamin X_n + Y_n →^d X + Y?</h3></summary>

  <p><strong>Catatan:</strong> Memberi contoh tandingan dua baris yang menghancurkan salah kaprah paling sering tentang jumlah distribusi limit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran ketergantungan bersama antara X_n dan Y_n saat dijumlahkan.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh X_n = Z ~ N(0, 1) dan Y_n = −Z ~ N(0, 1) memberi X_n + Y_n = 0 selalu (bukan N(0, 2)!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan distribusi limit membutuhkan konvergensi bersama (X_n, Y_n) →^d (X, Y) atau independensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah soal menyatakan independensi atau salah satu limitnya adalah konstanta (Slutsky).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila X_n ~ N(0, 1) dan Y_n = X_n ~ N(0, 1), maka X_n + Y_n = 2X_n ~ N(0, 4); bila Y_n = −X_n, hasilnya tepat 0; bila bebas, hasilnya N(0, 2). Ketiganya punya marjinal identik! Latihan: jelaskan mengapa Slutsky aman dari jebakan ini (konstanta c selalu bebas dari X!).</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan langsung terhadap Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali pelajaran Buku 08 Bab 3C (marjinal tak menentukan bersama). Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua limit distribusi begitu saja tanpa memeriksa independensi atau konvergensi ke konstanta.</p>

  </details>

  <details>
  <summary><h3>D. Menangani Titik Diskontinuitas Berpeluang Nol</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa fungsi indikator seperti g(x) = I(x > 0) masih boleh memakai CMT asalkan P(X = 0) = 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah himpunan titik lompat D_g memiliki peluang nol di bawah distribusi limit X.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk X kontinu (misal N(0, 1)), P(X = 0) = 0 sehingga I(X_n > 0) →^d Bernoulli(0,5).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X ∈ D_g) = 0 adalah syarat penuh CMT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari semua titik tempat g melompat (D_g); hitung peluang limit X jatuh tepat di D_g.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika Z_n →^d N(0, 1), maka I(Z_n > 0) →^d Bernoulli(0,5) karena P(N(0,1) = 0) = 0. Sebaliknya bila X_n = −1/n →^d 0, maka I(X_n > 0) = 0 selalu ≠ I(0) atau loncatan di 0. Latihan: uji apakah g(x) = 1/x aman untuk Z_n →^d N(0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Penguatan batas penggunaan CMT.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman Bab 9A. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan CMT untuk fungsi 1/X_n pada limit yang memberi peluang positif di X = 0.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Singkat Kombinasi CMT dan Slutsky</h3></summary>

  <p><strong>Catatan:</strong> Melatih merangkai beberapa langkah CMT dan Slutsky secara berurutan pada satu ekspresi statistik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan limit distribusi √n(X̄_n² − μ²) secara cepat (pratinjau Metode Delta!).</p>

  <h4>Poin bahasan</h4>
  <p>Faktorisasi aljabar √n(X̄_n² − μ²) = √n(X̄_n − μ) · (X̄_n + μ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan CLT (→^d N(0, σ²)) dan LLN (→^P 2μ), Slutsky memberi √n(X̄_n² − μ²) →^d N(0, 4μ² σ²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan selisih kuadrat; pisahkan faktor ter-skala √n yang menuju Normal dari faktor sisa yang menuju konstanta 2μ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila μ = 3 dan σ = 2, maka √n(X̄_n² − 9) →^d N(0, 4×9×4) = N(0, 144) (SD = 12). Latihan: gunakan trik yang sama untuk mencari limit distribusi √n(1/X̄_n − 1/μ) dengan μ ≠ 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau ringan metode Delta yang banyak dipakai di Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan menyiapkan penerapan konkret pada Bab 10. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan faktor (X̄_n + μ) sehingga tidak bisa menerapkan Slutsky.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh penerapan pada sebaran khusus</h2></summary>

<p><em>Konteks bab:</em> Bab 10 (<em>Contoh penerapan pada sebaran khusus</em>) berfokus pada membahas contoh klasik Binomial → Poisson, Geometrik → Eksponensial, t → Normal, dan lainnya dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Binomial(n, λ/n) Menuju Poisson(λ) (Hukum Peristiwa Langka)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan contoh konvergensi dalam sebaran paling terkenal dalam seluruh probabilitas terapan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara langsung p_n(k) → e^{−λ} λ^k / k! ketika n → ∞ dan p_n = λ/n.</p>

  <h4>Poin bahasan</h4>
  <p>Limit (1 − λ/n)^n → e^{−λ}; syarat n besar dan p kecil dengan produk np = λ stabil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X_n ~ Binomial(n, p_n) dengan n p_n → λ > 0, maka X_n →^d Poisson(λ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis C(n, k) p_n^k (1 − p_n)^{n−k}; kelompokkan faktor n(n−1)...(n−k+1)/n^k → 1 dan (1 − λ/n)^{n−k} → e^{−λ}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 100, p = 0,02 (λ = 2): P(X = 0) = 0,1326 vs. Poisson 0,1353; P(X = 1) = 0,2707 vs. 0,2707; P(X = 2) = 0,2734 vs. 0,2707! Hampiran sudah sangat rapat. Latihan: bandingkan P(X = 0) dan P(X = 1) untuk Binomial(200; 0,005) vs. Poisson(1).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvergensi dalam sebaran (bukan a.s. karena hanya distribusi yang sama).</p>

  <h4>Keterkaitan</h4>
  <p>Diulas lebih mendalam sebagai studi kasus penutup di Bab 18. Sumber: Blitzstein &amp; Hwang (2019, Bab 4); Ross (2019, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran Poisson untuk Binomial(100; 0,5) di mana p = 0,5 tidak kecil sehingga λ = 50 jauh meleset.</p>

  </details>

  <details>
  <summary><h3>B. Geometrik(λ/n) yang Diskalakan Menuju Eksponensial(λ)</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana waktu tunggu diskrit dalam langkah kecil berevolusi menjadi waktu tunggu kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika X_n ~ Geometrik(λ/n), maka T_n = X_n / n →^d Eksponensial(λ).</p>

  <h4>Poin bahasan</h4>
  <p>P(X_n / n > t) = (1 − λ/n)^{⌊nt⌋} → e^{−λt}; hubungan diskrit-kontinu tanpa memori.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>T_n = X_n / n →^d Exp(λ) untuk λ > 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung fungsi ekor P(T_n > t) = P(X_n > nt) menggunakan rumus ekor Geometrik (1 − p)^k lalu ambil limit n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila dalam 1 menit ada n = 60 detik dan tiap detik peluang telepon masuk adalah 2/60, maka peluang belum ada telepon selama t = 1 menit adalah (1 − 2/60)^{60} ≈ 0,1308, mendekati e^{−2} ≈ 0,1353! Latihan: hitung untuk n = 600 dan bandingkan lagi dengan e^{−2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh sangat mulus tentang konvergensi barisan diskrit menuju variabel kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung proses Bernoulli diskrit dan proses Poisson kontinu. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Blitzstein &amp; Hwang (2019, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi X_n dengan n sehingga variabel tak ter-skala kabur ke +∞.</p>

  </details>

  <details>
  <summary><h3>C. Distribusi t-Student Menuju Normal Baku N(0, 1)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara matematis mengapa tabel t pada derajat bebas df ≥ 30 tampak hampir sama dengan tabel Z.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mekanisme konvergensi t_n →^d N(0, 1) menggunakan Slutsky dan LLN.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi t_n = Z / √(V_n / n) dengan V_n ~ χ²_n; V_n/n →^P 1; varian df/(df − 2) → 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(t_n) = n / (n − 2) → 1 saat n → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis penyebut t_n sebagai rata-rata n kuadrat Normal baku; pakai LLN agar penyebut →^P 1; pakai Slutsky agar t_n →^d Z ~ N(0, 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: varian t_n pada n = 10 adalah 10/8 = 1,250; n = 30 adalah 30/28 = 1,071; n = 100 adalah 100/98 = 1,020 (mendekati 1 milik N(0, 1)). Latihan: hitung rasio SD(t_n)/SD(Z) untuk n = 20 dan n = 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Menjembatani probabilitas teoretis ke penggunaan tabel t di cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Teorema Slutsky Bab 9B. Sumber: Ross (2019, Bab 6 &amp; 8); Durrett (2019, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira distribusi t_1 (Cauchy!) sudah cukup dekat dengan Normal baku karena bentuknya sama-sama lonceng simetris.</p>

  </details>

  <details>
  <summary><h3>D. Hipergeometrik Menuju Binomial Saat Populasi N → ∞</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa pengambilan tanpa pengembalian dari populasi sangat besar berperilaku hampir sama dengan dengan pengembalian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan syarat praktis n/N ≤ 0,05 (aturan 5%) dari konvergensi Hipergeometrik(N, K, n) →^d Binomial(n, p).</p>

  <h4>Poin bahasan</h4>
  <p>K/N → p tetap saat N → ∞ sementara n tetap; penyusutan faktor koreksi populasi hingga (N−n)/(N−1) → 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat N → ∞, K/N → p, maka Hipergeometrik(N, K, n) →^d Binomial(n, p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis peluang tiap tarikan k = 1..n sebagai (K−j)/(N−j) dan lihat limitnya menuju p saat N → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengambil n = 5 bola dari 1.000 bola (400 merah, p = 0,4): faktor koreksi varian adalah (1000 − 5)/999 = 0,996 (hampir tepat 1!). Sebaliknya bila N = 10, faktornya 5/9 = 0,556 (jauh berbeda dari Binomial). Latihan: hitung faktor koreksi varian bila n = 20 dan N = 400 (0,952).</p>

  <h4>Batas Cakupan</h4>
  <p>Alasan teoritis mengapa survei nasional cukup dimodelkan dengan Binomial.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 11 (Hipergeometrik) dengan konsep konvergensi sebaran. Sumber: Blitzstein &amp; Hwang (2019, Bab 3); Ross (2019, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran Binomial ketika sampel n mencakup lebih dari 10% populasi N.</p>

  </details>

  <details>
  <summary><h3>E. Poisson(λ) yang Dibakukan Menuju Normal Baku</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 10 dengan jembatan menuju CLT (Buku 20): saat λ membesar, distribusi Poisson menjadi semakin simetris menyerupai lonceng.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membakukan Z_λ = (X_λ − λ)/√λ dan mengamati limit MGF-nya menuju e^{t²/2}.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat penjumlahan Poisson independen; pembakuan mean λ dan SD √λ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X_λ ~ Poisson(λ), maka (X_λ − λ)/√λ →^d N(0, 1) saat λ → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan M_{Z_λ}(t) = exp(−t√λ + λ(e^{t/√λ} − 1)); gunakan deret Taylor e^u − 1 ≈ u + u²/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk λ = 25 (mean 25, SD = 5), skewness Poisson adalah 1/√25 = 0,20 (cukup simetris); untuk λ = 100, skewness turun menjadi 0,10. Latihan: hitung skewness Poisson untuk λ = 4 dan λ = 400.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau langsung menuju Buku 20 Bab 9 (hampiran Poisson dengan Normal).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum tabel ringkasan Bab 11. Sumber: Ross (2019, Bab 8); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hampiran Normal untuk Poisson(λ) dengan λ sangat kecil seperti λ = 1 (skewness = 1,0 masih sangat menceng!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel mode konvergensi</h2></summary>

<p><em>Konteks bab:</em> Bab 11 (<em>Tabel mode konvergensi</em>) berfokus pada merangkum definisi, matriks implikasi 5×5, bank contoh tandingan, dan daftar periksa dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Tabel Definisi dan Syarat Keempat Mode</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan satu tabel referensi saku berisi simbol, definisi eksak, dan syarat ruang peluang bersama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara berdampingan keempat mode (d, P, a.s., L^r) dalam 4 baris.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom: Mode, Notasi, Definisi Matematis, Ruang Peluang Bersama (Wajib/Tidak).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hanya konvergensi dalam sebaran (→^d) yang tidak mewajibkan X_n dan X berada pada satu ruang peluang yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini untuk memastikan penulisan definisi dan kuantor (∀ε > 0, lim) selalu akurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketika membandingkan X_n ~ Binomial(n, λ/n) dengan X ~ Poisson(λ), keduanya tidak perlu hidup di ruang Ω sama sehingga hanya mode →^d yang relevan. Latihan: tandai mana di antara keempat mode yang memakai lim di dalam P(·).</p>

  <h4>Batas Cakupan</h4>
  <p>Ringkasan referensi tanpa derivasi baru.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 2–5 ke satu pandangan. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simbol →^{a.s.} pada barisan yang bahkan tidak didefinisikan pada ruang peluang bersama.</p>

  </details>

  <details>
  <summary><h3>B. Matriks Implikasi Antar Mode (✓ vs. ✗)</h3></summary>

  <p><strong>Catatan:</strong> Menghimpun seluruh 20 pasangan implikasi (dari → ke) dalam matriks bersih 5×5 untuk {a.s., L², L¹, P, d}.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca sel matriks untuk langsung mengetahui apakah mode baris otomatis menjamin mode kolom.</p>

  <h4>Poin bahasan</h4>
  <p>Baris = diketahui, Kolom = disimpulkan; penanda ✓ (selalu berlaku) dan ✗ (ada contoh tandingan).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagonal selalu ✓; kolom d seluruhnya ✓; baris a.s. hanya ✓ di {a.s., P, d}; baris L² ✓ di {L², L¹, P, d}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap sel bertanda ✗, siapkan satu contoh tandingan standar di tabel subbab C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sel (L², a.s.) bertanda ✗ karena contoh typewriter; sel (a.s., L¹) bertanda ✗ karena lonjakan X_n = n berpeluang 1/n². Latihan: sebutkan isi seluruh baris P pada matriks 5×5 tersebut (hanya ✓ di P dan d).</p>

  <h4>Batas Cakupan</h4>
  <p>Alat rujukan cepat terbaik di seluruh Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan diagram Bab 6A dalam bentuk matriks. Sumber: Durrett (2019, Bab 2); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira matriks implikasi bersifat simetris (padahal sangat tidak simetris!).</p>

  </details>

  <details>
  <summary><h3>C. Tabel Bank Contoh Tandingan Klasik</h3></summary>

  <p><strong>Catatan:</strong> Mengumpulkan 4 contoh tandingan ringkas yang mematahkan seluruh panah balik yang salah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih contoh tandingan paling pendek untuk menolak klaim konvergensi keliru.</p>

  <h4>Poin bahasan</h4>
  <p>1. X_n = −X (d ⇏ P); 2. Typewriter (L^r &amp; P ⇏ a.s.); 3. n berpeluang 1/n² (a.s. &amp; L¹ ⇏ L²); 4. n berpeluang 1/n (a.s./P ⇏ L¹).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat contoh ini sudah cukup membuktikan ketidakabsahan semua panah balik utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat keempat contoh beserta nilai P(|X_n|>ε), E[|X_n|], dan E[X_n²] masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_n = n² (p = 1/n²) dan 0 sisanya, Σ 1/n² < ∞ (a.s. ✓, P ✓, d ✓), namun E[X_n] = 1 (L¹ ✗, L² ✗)! Latihan: uji status L¹ untuk X_n = n (p = 1/n^{1,5}).</p>

  <h4>Batas Cakupan</h4>
  <p>Bank contoh tandingan siap hafal dan siap pakai.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan langsung matriks Bab 11B. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai contoh deterministik seperti X_n = 1/n untuk mematahkan implikasi balik (deterministik lulus semua mode!).</p>

  </details>

  <details>
  <summary><h3>D. Tabel Syarat Tambahan Pembalik Panah</h3></summary>

  <p><strong>Catatan:</strong> Merangkum kondisi khusus yang menghidupkan kembali panah balik yang tadinya bertanda ✗.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kapan d → P, P → L^r, atau P → a.s. menjadi benar.</p>

  <h4>Poin bahasan</h4>
  <p>Limit konstanta c (d ⇒ P); terbatas seragam |X_n| ≤ M (P ⇒ L^r); monoton naik/turun (P ⇒ a.s.); Σ P(|X_n − X|>ε) < ∞ (a.s.).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat khusus sering kali terpenuhi secara otomatis dalam soal terapan (misal proporsi di [0, 1]).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum mengatakan 'tidak berlaku', cek apakah ada informasi tambahan di soal seperti |X_n| ≤ M atau limit berupa angka tetap c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk barisan proporsi X̄_n ∈ [0, 1], sifat terbatas M = 1 membuat konvergensi dalam peluang langsung memulihkan L¹ dan L²! Latihan: sebutkan syarat tambahan agar X_n →^{a.s.} X menjamin E[X_n] → E[X] (terdominasi oleh Y dengan E[Y] < ∞).</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan teori lanjut (DCT) secara intuitif tanpa pembuktian ukuran penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 6D. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat 'terbatas' saat membalik konvergensi peluang ke L².</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Sebelum Menyimpulkan Mode Konvergensi</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan 4 pertanyaan cepat sebelum menulis jawaban akhir pada soal konvergensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan umum notasi, syarat ruang peluang, dan batas kuantor.</p>

  <h4>Poin bahasan</h4>
  <p>Cek 1: Apakah limit berupa konstanta? Cek 2: Apakah P(X_n ≠ X) mudah dijumlah (Borel-Cantelli)? Cek 3: Apakah E[X_n^r] terhingga? Cek 4: Apakah semua titik diskontinuitas dikecualikan?</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat langkah audit cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan cek 1–4 pada setiap soal latihan di Bab 13–14.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika melihat soal barisan proporsi X_n ∈ {0, 1}, langsung sadar L¹ = L² = P karena semuanya terbatas 1. Latihan: gunakan 4 cek untuk membedah X_n ~ Exp(n).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 sebelum daftar kesalahan umum Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengaman sebelum masuk ke Bab 12–14. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menjawab 'semua mode berlaku' karena hanya menguji konvergensi dalam peluang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum mode konvergensi</h2></summary>

<p><em>Konteks bab:</em> Bab 12 (<em>Kesalahan umum mode konvergensi</em>) berfokus pada mencegah kesalahan klasik mode konvergensi seperti menyamakan →^d dengan →^P dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Mengira Konvergensi dalam Sebaran Menjamin X_n →^P X</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi kesalahan nomor satu pada Bab 2 dan Bab 6: menyamakan 'distribusi sama' dengan 'nilai saling dekat'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari jebakan ketika limitnya berupa peubah acak non-konstan X.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan F_n(x) → F(x) vs. P(|X_n − X| > ε) → 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d ⇒ P hanya berlaku jika limit berupa konstanta c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah limit di ruas kanan adalah angka tetap (misal 0 atau μ) atau distribusi acak (misal N(0, 1)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari CLT kita tahu Z_n →^d N(0, 1), tetapi tidak ada variabel acak Z tunggal sehingga Z_n →^P Z! Latihan: jelaskan mengapa dua lemparan dadu adil bebas D₁ dan D₂ punya distribusi sama namun tidak konvergen dalam peluang satu sama lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan langsung terhadap kesalahpahaman CLT.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 2C dan Bab 6D. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Durrett (2019, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hasil CLT sebagai 'Z_n →^P N(0, 1)' (secara notasi dan konsep tidak tepat).</p>

  </details>

  <details>
  <summary><h3>B. Mengira X_n →^d X Menjamin E[X_n] → E[X]</h3></summary>

  <p><strong>Catatan:</strong> Memperingatkan bahaya ekor tak terbatas yang bisa menggeser nilai harapan meski distribusi sudah sangat dekat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan contoh tandingan cepat untuk membantah klaim E[X_n] → E[X] dari X_n →^d X.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh X_n = n berpeluang 1/n: hampir semua massa di 0 namun rata-ratanya selalu 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d ⇒ E[g(X_n)] → E[g(X)] hanya dijamin jika g terbatas dan kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah fungsi g(x) = x atau x² terbatas; jika tidak, periksa ekor distribusi terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada distribusi X_n = 100n (peluang 1/n) dan 0 (1 − 1/n), X_n →^d 0 dan →^P 0, tetapi E[X_n] = 100 selamanya! Latihan: hitung E[X_n] untuk X_n = n² (peluang 1/n) dan 0 (peluang 1 − 1/n) yang tetap →^d 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan bagi pemakai Portmanteau Bab 2E.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2E dan Bab 5D. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil kesimpulan varian limit selalu sama dengan limit varian tanpa syarat tambahan.</p>

  </details>

  <details>
  <summary><h3>C. Menerapkan Slutsky Saat Kedua Suku Menuju Distribusi Acak</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan kekeliruan memakai Teorema Slutsky pada X_n + Y_n ketika baik X maupun Y keduanya non-konstan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tepat satu suku menuju konstanta c sebelum memakai Slutsky.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan kasus aman (Y_n →^P c) vs. kasus gagal (Y_n →^d Y tak bebas).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mutlak Slutsky: salah satu barisan harus konvergen dalam peluang ke KONSTANTA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis limit kedua barisan secara eksplisit; bila keduanya distribusi acak, cek apakah soal menjamin independensi bersama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila X_n →^d N(0, 1) dan Y_n →^d N(0, 1) tanpa info independensi, X_n + Y_n bisa bernilai 0 (bila Y_n = −X_n) atau N(0, 4) (bila Y_n = X_n)! Latihan: periksa apakah Slutsky sah untuk X_n · Y_n saat X_n →^d Exp(1) dan Y_n →^P 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesalahan tersering saat memakai Bab 9B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 9B–9C. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan dua statistik t-Student dependen seolah keduanya bebas memakai Slutsky.</p>

  </details>

  <details>
  <summary><h3>D. Menuntut F_n(x) → F(x) di Titik Lompatan Diskontinuitas</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi kesalahan menggagalkan konvergensi dalam sebaran hanya karena nilai CDF berbeda tepat di titik lompat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan titik kontinuitas dari titik diskontinuitas pada limit diskrit maupun degenerat.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh klasik X_n = 1/n →^d 0 dengan F_n(0) = 0 ≠ F_0(0) = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik lompatan F tidak perlu diuji dalam definisi →^d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai semua titik tempat grafik F(x) melonjak; uji limit F_n(x) hanya di luar titik-titik tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada X_n = 2 + 1/n, F_n(2) = 0 sedangkan F_2(2) = 1. Meski begitu, untuk semua x < 2 nilainya 0 dan semua x > 2 limitnya 1, sehingga X_n →^d 2 sah! Latihan: periksa limit F_n(x) di x = 1,99 dan x = 2,01 untuk n = 1.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan ulang definisi Bab 2A.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan teknis pada latihan Bab 13. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira X_n = 2 − 1/n konvergen sementara X_n = 2 + 1/n tidak konvergen.</p>

  </details>

  <details>
  <summary><h3>E. Menggunakan Borel-Cantelli pada Deret Divergen</h3></summary>

  <p><strong>Catatan:</strong> Memperingatkan kesalahan menyimpulkan a.s. dari batas Chebyshev σ²/(nε²) yang deretnya divergen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan deret konvergen (Σ 1/n² < ∞) dari deret harmonik divergen (Σ 1/n = ∞).</p>

  <h4>Poin bahasan</h4>
  <p>Uji deret-p: Σ 1/n^p konvergen ⇔ p > 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Borel-Cantelli Pertama hanya bekerja bila Σ_{n=1}^∞ P(A_n) < ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah memperoleh batas peluang P(|X_n − c| > ε) ≤ f(n), cek dahulu apakah Σ f(n) benar-benar konvergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas P(|X̄_n − μ| > ε) ≤ σ²/(nε²) hanya membuktikan →^P μ karena Σ 1/n = ∞; untuk →^{a.s.} perlu momen keempat (O(1/n²)) atau teknik Kolmogorov. Latihan: uji apakah P(A_n) = 1/(n√n) lolos Borel-Cantelli (ya, p = 1,5 > 1!).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 tepat sebelum latihan intensif Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 4B–4C. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira P(A_n) → 0 saja sudah cukup untuk menjamin Σ P(A_n) < ∞.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan konvergensi sebaran</h2></summary>

<p><em>Konteks bab:</em> Bab 13 (<em>Latihan konvergensi sebaran</em>) berfokus pada melatih pembuktian konvergensi dalam sebaran melalui CDF, PMF, MGF, CMT, dan Slutsky dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Latihan CDF Langsung: Minimum Barisan Eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Melatih perhitungan limit CDF F_n(x) secara aljabar untuk menemukan distribusi limit ekstrem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan n·min(E₁, ..., E_n) →^d Exp(λ) dan menentukan nilai P(m_n > t).</p>

  <h4>Poin bahasan</h4>
  <p>Ekor minimum P(min > t) = ∏ P(E_i > t) = e^{−nλt}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m_n = min(E₁, ..., E_n): n m_n memiliki distribusi tepat Exp(λ) untuk setiap n!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan P(n m_n ≤ x) = 1 − [P(E_1 > x/n)]^n; sederhanakan pangkat n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: bila E_i ~ Exp(2), maka P(n m_n > 0,5) = (e^{−2(0,5)/n})^n = e^{−1} ≈ 0,3679 (tepat sama untuk semua n!). Latihan mandiri: cari limit distribusi n·min(U₁, ..., U_n) untuk U_i ~ Uniform(0, 2) (hasil Exp(0,5)).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dasar CDF ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2D. Sumber: Ross (2019, Bab 6 &amp; 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membalik 1 − P(min > t) menjadi CDF F(t).</p>

  </details>

  <details>
  <summary><h3>B. Latihan Maksimum Barisan Uniform dan Power-Law</h3></summary>

  <p><strong>Catatan:</strong> Menguji keterampilan mengubah skala maksimum M_n = max(X₁, ..., X_n) agar tidak degenerat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung limit F_{n(1−M_n)}(x) dan P(n(1 − M_n) ≤ 2).</p>

  <h4>Poin bahasan</h4>
  <p>P(M_n ≤ t) = [F(t)]^n; limit (1 − x/n)^n → e^{−x}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk U_i ~ Uniform(0, 1): n(1 − M_n) →^d Exp(1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang peristiwa n(1 − M_n) ≤ x menjadi M_n ≥ 1 − x/n; gunakan komplemen 1 − P(M_n < 1 − x/n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada n = 50, P(50(1 − M_{50}) ≤ 2) = 1 − (1 − 2/50)^{50} = 1 − 0,96^{50} ≈ 0,8701, dekat sekali dengan 1 − e^{−2} ≈ 0,8647. Latihan mandiri: ulangi untuk n = 100 dan hitung galatnya terhadap 1 − e^{−2}.</p>

  <h4>Batas Cakupan</h4>
  <p>Meningkatkan kepekaan numerik laju konvergensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 2D. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor skala √n alih-alih n pada maksimum Uniform.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Limit PMF Diskrit (Binomial ke Poisson)</h3></summary>

  <p><strong>Catatan:</strong> Melatih evaluasi titik demi titik p_n(k) → p(k) untuk beberapa nilai n dan k.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan PMF Binomial(n, λ/n) terhadap Poisson(λ) untuk k = 0, 1, 2, 3.</p>

  <h4>Poin bahasan</h4>
  <p>Perhitungan rasio p_n(k) / p(k) yang mendekati 1 saat n membesar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Binomial(n, p): p_n(k) = C(n, k) p^k (1 − p)^{n−k}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih λ = 3; hitung p_n(k) untuk n = 20 dan n = 100; cocokkan dengan e^{−3} 3^k / k!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk λ = 3, k = 0: e^{−3} ≈ 0,0498; Binomial(20; 0,15) memberi 0,85^{20} ≈ 0,0388 (galat 0,0110); Binomial(100; 0,03) memberi 0,97^{100} ≈ 0,0476 (galat turun ke 0,0022!). Latihan mandiri: hitung perbandingan yang sama untuk k = 2.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi langsung teorema Scheffé diskrit Bab 2B.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar Bab 18. Sumber: Ross (2019, Bab 4); Blitzstein &amp; Hwang (2019, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan jumlah seluruh limit p(k) tetap sama dengan 1.</p>

  </details>

  <details>
  <summary><h3>D. Latihan MGF dan Fungsi Karakteristik</h3></summary>

  <p><strong>Catatan:</strong> Menguji penerapan Teorema Kontinuitas pada barisan jumlah peubah independen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali distribusi limit dari limit MGF M_n(t) atau CF φ_n(t).</p>

  <h4>Poin bahasan</h4>
  <p>M_n(t) = (1 − 2t/n)^{−n/2} → e^t atau (1 + t²/n)^n → e^{t²}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Normal(μ, σ²) memiliki MGF exp(μt + ½σ²t²) dan CF exp(iμt − ½σ²t²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan limit (1 + a/n)^n → e^a untuk menyederhanakan M_n(t) atau φ_n(t), lalu cocokkan ke kamus baku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: bila M_n(t) = [1 + 3(e^t − 1)/n]^n, langsung kenali limitnya exp(3(e^t − 1)) yaitu Poisson(3). Bila φ_n(t) = e^{2it − 4t²/(2n)}, limitnya e^{2it} yaitu konstanta 2. Latihan mandiri: identifikasi distribusi limit dari M_n(t) = (e^{t/n} + e^{−t/n})^n / 2^n = [cosh(t/n)]^n (menuju 1 → konstanta 0!).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pengenalan pola fungsi pembangkit.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 7B dan Bab 8B. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mengenali MGF e^{t²} sebagai N(0, 1) padahal variannya adalah σ² = 2 (N(0, 2)!).</p>

  </details>

  <details>
  <summary><h3>E. Latihan Kombinasi CMT dan Slutsky</h3></summary>

  <p><strong>Catatan:</strong> Melatih merakit distribusi limit akhir untuk ekspresi statistik gabungan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan distribusi limit dari 2Z_n² + Y_n dan Z_n / (1 + W_n) saat Z_n →^d N(0, 1), Y_n →^P 4, W_n →^P 1.</p>

  <h4>Poin bahasan</h4>
  <p>Aplikasi berurutan CMT dulu baru Slutsky.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z_n² →^d χ²₁ dengan Y_n →^P 4 ⇒ 2Z_n² + Y_n →^d 2χ²₁ + 4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sederhanakan tiap suku kontinu terlebih dahulu (CMT); lalu ganti setiap suku yang menuju konstanta (Slutsky).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk Z_n / (1 + W_n), penyebut menuju 1 + 1 = 2 (≠ 0), sehingga limitnya adalah Z/2 ~ N(0; 0,25) (SD = 0,5). Latihan mandiri: tentukan limit distribusi (Z_n + W_n)² apabila Z_n →^d N(0, 1) dan W_n →^P 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 dan mengantar ke latihan konvergensi peluang Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 9A–9B. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Slutsky untuk mengganti penyebut W_n ketika W_n →^P 0 (pembagian dengan nol!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan konvergensi peluang</h2></summary>

<p><em>Konteks bab:</em> Bab 14 (<em>Latihan konvergensi peluang</em>) berfokus pada mengasah pembuktian konvergensi dalam peluang, L², dan hampir pasti memakai Borel-Cantelli dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Latihan Uji Langsung P(|X_n − c| > ε) → 0</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembuktian konvergensi dalam peluang langsung dari definisi tanpa alat bantu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan X_n →^P c untuk tiga barisan berbeda dan menghitung nilai N agar peluang salah < 0,01.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi eksak P(|X_n − c| > ε) sebagai fungsi n dan ε.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_n ~ Uniform(2 − 1/n, 2 + 1/n) ⇒ P(|X_n − 2| > ε) = max(0, 1 − nε).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis himpunan nilai X_n yang berjarak lebih dari ε dari c; hitung peluangnya; perhatikan kapan nilainya tepat 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk X_n ~ Uniform(2 − 1/n, 2 + 1/n) dan ε = 0,05, begitu n ≥ 20 seluruh interval sudah berada di dalam [1,95; 2,05] sehingga P(|X_n − 2| > 0,05) = 0! Latihan mandiri: cari n minimum agar P(X_n > 0,1) < 0,01 untuk X_n ~ Exp(n).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan pemahaman definisi kuantitatif ε dan n.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 3A dan Bab 3E. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan kasus n < 1/ε dan n ≥ 1/ε pada distribusi Uniform.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Chebyshev untuk Barisan Rata-rata Sampel</h3></summary>

  <p><strong>Catatan:</strong> Mengasah pemakaian varian σ²/n untuk membuktikan X̄_n →^P μ sekaligus menentukan ukuran sampel n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas Chebyshev dan menemukan n minimum agar P(|X̄_n − μ| > ε) ≤ α.</p>

  <h4>Poin bahasan</h4>
  <p>n ≥ σ² / (α ε²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(|X̄_n − μ| > ε) ≤ σ² / (n ε²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan σ, ε, dan batas galat α ke ketaksamaan; bulatkan nilai n ke atas (ceiling).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: jika σ = 4, toleransi ε = 0,5, dan α = 0,05, maka n ≥ 16 / (0,05 × 0,25) = 1.280 pengamatan. Latihan mandiri: hitung n minimum bila toleransi diperketat separuh menjadi ε = 0,25 (naik 4× menjadi 5.120!).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas konservatif (jumlah sampel aktual untuk Normal jauh lebih kecil).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan langsung materi Buku 19 Bab 5. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan n ke bawah alih-alih ke atas sehingga syarat ≤ α sedikit terlampaui.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Uji L² dengan Dekomposisi Bias-Varian</h3></summary>

  <p><strong>Catatan:</strong> Melatih membuktikan X_n →^{L²} c (sekaligus otomatis L¹, P, dan d!) memakai MSE = Bias² + Varian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung MSE(X_n) secara eksplisit dan memeriksa limitnya.</p>

  <h4>Poin bahasan</h4>
  <p>MSE(X_n) = (E[X_n] − c)² + Var(X_n).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: X_n = ((n − 1)/n) X̄_n + 5/n untuk X_i ber-mean μ dan varian σ².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E[X_n] dan kurangkan c untuk memperoleh Bias; hitung Var(X_n); pastikan keduanya menuju 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk X_n = X̄_n + 2/√n (mean μ, varian σ²), Bias = 2/√n → 0 dan Var = σ²/n → 0, jadi MSE = (4 + σ²)/n → 0 ⇒ L², L¹, P, dan d semua lulus! Latihan mandiri: uji apakah Y_n = X̄_n + 1/10 konvergen dalam peluang ke μ (gagal karena bias konstan 0,1!).</p>

  <h4>Batas Cakupan</h4>
  <p>Menyiapkan jembatan ke sifat konsistensi estimator di cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5B dan Bab 6A. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bias yang meluruh lambat 1/√n menggagalkan konvergensi L² (padahal kuadratnya 1/n → 0!).</p>

  </details>

  <details>
  <summary><h3>D. Latihan Membedakan →^P dan →^{a.s.} Memakai Borel-Cantelli</h3></summary>

  <p><strong>Catatan:</strong> Melatih pemilahan barisan yang hanya lulus peluang vs. yang juga lulus hampir pasti.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji deret Σ P(|X_n| > ε) untuk dua barisan Bernoulli independen berpeluang p_n.</p>

  <h4>Poin bahasan</h4>
  <p>p_n = 1/n² (a.s. ✓) vs. p_n = 1/n independen (a.s. ✗, hanya P ✓).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peristiwa independen, Borel-Cantelli 1 &amp; 2 berlaku dua arah: a.s. ⇔ Σ p_n < ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kejadian independen dan uji kekonvergenan deret Σ p_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk X_n ~ Bernoulli(p_n) independen, jika p_n = 1/n^{1,2} maka Σ p_n < ∞ ⇒ X_n →^{a.s.} 0. Jika p_n = 1/√n, Σ p_n = ∞ ⇒ P ✓ namun a.s. ✗! Latihan mandiri: uji kasus p_n = 1/(n ln² n) (konvergen!) vs. p_n = 1/(n ln n) (divergen!).</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi tajam batas Borel-Cantelli pertama dan kedua.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan Bab 4B. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan p_n = 1/n gagal hampir pasti tanpa mengecek asumsi independensi.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Aljabar Rasio Barisan Konsisten</h3></summary>

  <p><strong>Catatan:</strong> Melatih penggunaan aturan aljabar konvergensi dalam peluang untuk ekspresi majemuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan limit dalam peluang dari (2X̄_n² + 1) / (Ȳ_n + 3) saat X̄_n →^P 2 dan Ȳ_n →^P 5.</p>

  <h4>Poin bahasan</h4>
  <p>Gabungan aturan tambah, kali, bagi, dan pangkat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Limit peluang fungsi kontinu f(X̄_n, Ȳ_n) = f(μ, ν) selama penyebut ≠ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan penyebut di titik limit tak nol lalu substitusikan langsung nilai limit kedua barisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: penyebut menuju 5 + 3 = 8 ≠ 0, pembilang menuju 2(4) + 1 = 9, jadi rasio →^P 9/8 = 1,125! Latihan mandiri: tentukan limit peluang √(X̄_n + Ȳ_n) − X̄_n untuk data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum soal cerita hampiran sebaran Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3C dan Bab 9A. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menguji syarat penyebut ≠ 0 sebelum mensubstitusikan limit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita hampiran sebaran</h2></summary>

<p><em>Konteks bab:</em> Bab 15 (<em>Soal cerita hampiran sebaran</em>) berfokus pada menerapkan hampiran sebaran pada kasus asuransi, cacat pabrik, server, dan audit sampel dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Kasus 1: Jumlah Klaim Asuransi Kecil (Binomial → Poisson)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan konvergensi dalam sebaran untuk menghitung peluang klaim dari ribuan polis berisiko kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan hampiran Poisson(λ) untuk menggantikan perhitungan Binomial(2.000; 0,0015).</p>

  <h4>Poin bahasan</h4>
  <p>n = 2.000 polis, p = 0,0015 ⇒ λ = np = 3 klaim per bulan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = 0) ≈ e^{−3} ≈ 0,0498; P(X ≤ 2) ≈ e^{−3}(1 + 3 + 4,5) = 8,5 e^{−3} ≈ 0,4232.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung λ = np; cek n besar (≥ 100) dan p kecil (≤ 0,05); evaluasi peluang memakai rumus Poisson yang jauh lebih ringkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perusahaan asuransi menghitung peluang tidak ada klaim (≈ 4,98%) dan peluang ≤ 2 klaim (≈ 42,32%) tanpa menghitung kombinasi C(2000, k)! Latihan: hitung peluang ≥ 4 klaim memakai komplemen 1 − P(X ≤ 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Hampiran praktis berbasis Bab 10A.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konvergensi abstrak dengan manajemen risiko nyata. Sumber: Ross (2019, Bab 4); Blitzstein &amp; Hwang (2019, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran Poisson ketika nilai n kecil (misal n = 10, p = 0,3).</p>

  </details>

  <details>
  <summary><h3>B. Kasus 2: Cacat Produk Sangat Jarang di Pabrik Besar</h3></summary>

  <p><strong>Catatan:</strong> Menaksir jumlah unit cacat dalam satu batch 5.000 komponen dengan tingkat cacat p = 0,0004.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ekspektasi dan peluang nol cacat memakai hampiran Poisson(λ = 2).</p>

  <h4>Poin bahasan</h4>
  <p>Batch N = 5.000, p = 0,0004 ⇒ λ = 2 cacat/batch.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(nol cacat) ≈ e^{−2} ≈ 0,1353; P(tepat 1 cacat) ≈ 2e^{−2} ≈ 0,2707.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung λ = Np; gunakan batas atas P(X ≥ 5) untuk memicu audit mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena peluang batch sempurna hanya 13,5% dan peluang ≥ 2 cacat adalah 1 − 3e^{−2} ≈ 59,4%, tim mutu sebaiknya memasang inspeksi sampel rutin. Latihan: berapa batch cacat per 100 batch yang diperkirakan tepat memiliki 2 cacat?</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi cacat antar unit independen.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan tema mutu dari Buku 07–08 ke skala industri besar. Sumber: Blitzstein &amp; Hwang (2019, Bab 4); Ross (2019, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peluang nol cacat sangat tinggi (misal 99%) hanya karena p = 0,0004, padahal N = 5.000 membuat λ = 2.</p>

  </details>

  <details>
  <summary><h3>C. Kasus 3: Waktu Tunggu Antara Gangguan Server</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan konvergensi Geometrik(λ/n) → Eksponensial(λ) pada pemantauan sistem TI.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan model Eksponensial kontinu untuk mempermudah perhitungan peluang waktu tunggu lintas satuan waktu.</p>

  <h4>Poin bahasan</h4>
  <p>Pemeriksaan tiap detik (n = 3.600 detik/jam), peluang gangguan 1/3.600 per detik ⇒ λ = 1 gangguan/jam.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(bebas gangguan > 2 jam) ≈ e^{−2} ≈ 0,1353.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah satuan waktu ke jam/menit dengan laju λ tetap; hitung ekor Eksponensial e^{−λt}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang server berjalan lancar selama lebih dari 30 menit (t = 0,5 jam) adalah e^{−0,5} ≈ 0,6065, hampir tepat sama dengan (1 − 1/3600)^{1800} ≈ 0,6065! Latihan: hitung peluang gangguan terjadi dalam 15 menit pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 10B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani proses diskrit ke proses Poisson kontinu (rumpun 06). Sumber: Grimmett &amp; Stirzaker (2020, Bab 6 &amp; 7); Ross (2019, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyamakan parameter laju λ (per jam) dengan rata-rata waktu tunggu 1/λ.</p>

  </details>

  <details>
  <summary><h3>D. Kasus 4: Pengambilan Sampel Audit dari Gudang Raksasa</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan konvergensi Hipergeometrik → Binomial ketika ukuran populasi jauh melampaui ukuran sampel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan perhitungan tanpa pengembalian boleh diganti rumus Binomial yang sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>Gudang berisi N = 20.000 paket (5% rusak), diambil n = 25 paket tanpa pengembalian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio n/N = 25/20.000 = 0,125% ≪ 5% ⇒ sangat aman memakai Binomial(25; 0,05).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio sampling n/N; bila ≤ 0,05, gunakan rumus Binomial(n, p) = C(n, k)p^k(1−p)^{n−k}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang tidak ada paket rusak dari 25 sampel adalah 0,95^{25} ≈ 0,2774 (sangat dekat dengan nilai eksak Hipergeometrik ≈ 0,2772!). Latihan: cek apakah aturan 5% masih terpenuhi bila ukuran gudang hanya N = 200 paket.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 10D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori konvergensi ke praktik survei dan audit. Sumber: Blitzstein &amp; Hwang (2019, Bab 3); Ross (2019, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menghitung kombinasi faktorial raksasa C(20.000; 25) secara manual ketika hampiran Binomial sudah akurat 4 desimal.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pemilihan Hampiran Berdasarkan Parameter</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 15 dengan panduan keputusan satu menit memilih antara Poisson, Binomial, Eksponensial, dan Normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi hampiran yang paling tepat dari nilai (n, p, N, λ).</p>

  <h4>Poin bahasan</h4>
  <p>Pohon keputusan ringkas: n/N ≤ 0,05 → Binomial; n besar &amp; p kecil → Poisson; λ besar → Normal; waktu tunggu kecil → Eksponensial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu periksa syarat batas sebelum memakai hampiran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan parameter soal di baris pertama lalu cocokkan dengan aturan pohon keputusan di atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 1.000, p = 0,002 → λ = 2 (Poisson, bukan Normal!); n = 1.000, p = 0,5 → Normal (bukan Poisson!). Latihan: tentukan hampiran terbaik untuk N = 50.000, K = 500, n = 40.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 sebelum pembahasan penaksiran kedekatan Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi praktis bagi Bab 16–18. Sumber: Ross (2019, Bab 4 &amp; 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghampiri Binomial(1.000; 0,002) dengan Normal tanpa koreksi meski λ = 2 masih sangat menceng.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir kedekatan sebaran</h2></summary>

<p><em>Konteks bab:</em> Bab 16 (<em>Menaksir kedekatan sebaran</em>) berfokus pada menaksir kedekatan dua sebaran memakai jarak Kolmogorov dan batas variasi total Le Cam dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Selisih Titik Maksimum CDF (Jarak Kolmogorov)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan cara kuantitatif paling intuitif mengukur seberapa dekat dua grafik CDF: jarak vertikal terbesar di antara keduanya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung taksiran d_KS(F_n, F) = sup_x |F_n(x) − F(x)| pada titik uji diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi jarak Kolmogorov sup_x |F_n(x) − F(x)|; arti angka d_KS = 0,02 (galat maksimum 2 poin persentase).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_KS(X_n, X) = sup_{x ∈ ℝ} |F_n(x) − F(x)|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi selisih |F_n(x) − F(x)| pada beberapa titik x kunci termasuk titik lompat; ambil selisih terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Binomial(100; 0,02) vs. Poisson(2): di k = 0, |0,1326 − 0,1353| = 0,0027; di k = 1, |0,4033 − 0,4060| = 0,0027; di k = 2, |0,6767 − 0,6767| = 0,0000. Selisih kumulatifnya sangat kecil (< 0,003)! Latihan: hitung selisih kumulatif yang sama untuk Binomial(20; 0,10) vs. Poisson(2).</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran deskriptif praktis tanpa uji statistik Kolmogorov-Smirnov.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi Bab 2A dengan angka galat konkret. Sumber: Grimmett &amp; Stirzaker (2020, Bab 4 &amp; 7); Durrett (2019, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Melihat selisih di satu titik x saja lalu mengklaim jarak Kolmogorov seluruh garis real sudah nol.</p>

  </details>

  <details>
  <summary><h3>B. Jarak Variasi Total untuk Hampiran Binomial → Poisson (Le Cam)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan batas klasik indah Le Cam: galat total hampiran Poisson selalu dibatasi oleh Σ p_i² (= n p²).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan ketaksamaan d_TV(Bin(n, p), Pois(np)) ≤ n p² untuk menilai kualitas hampiran sebelum menghitung!</p>

  <h4>Poin bahasan</h4>
  <p>Definisi d_TV = ½ Σ |p_n(k) − p(k)|; rumus praktis batas atas n p² = λ·p.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_TV(Bin(n, p), Pois(np)) ≤ n p² = λ p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan λ dengan p; jika hasilnya < 0,05, maka hampiran Poisson pasti akurat dalam batas 5 poin persentase untuk SEMUA kejadian sekaligus!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Binomial(100; 0,02), batas Le Cam memberi n p² = 100 × 0,0004 = 0,04 (maks 4%, nyatanya galatnya jauh lebih kecil!). Pada Binomial(2.000; 0,0015), batasnya 2000 × 2,25×10⁻⁶ = 0,0045 (sangat akurat!). Latihan: hitung batas Le Cam untuk Binomial(10; 0,2) (hasil 0,40 — terlalu besar, jangan dipakai!).</p>

  <h4>Batas Cakupan</h4>
  <p>Salah satu ketaksamaan terapan paling berharga dari teori konvergensi modern.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman Bab 10A dan Bab 15A. Sumber: Grimmett &amp; Stirzaker (2020, Bab 4); Durrett (2019, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melihat nilai λ = 2 tanpa memeriksa nilai p; padahal batas galatnya λ·p dikendalikan langsung oleh p!</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan Rasio Mean, Varian, dan Skewness</h3></summary>

  <p><strong>Catatan:</strong> Mengajarkan cek cepat tiga angka untuk menilai apakah distribusi saat ini sudah cukup mirip dengan limitnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rasio Var(Bin)/Var(Pois) = 1 − p dan skewness untuk mendiagnosis kedekatan sebaran.</p>

  <h4>Poin bahasan</h4>
  <p>Binomial vs. Poisson: mean sama (λ), rasio varian = 1 − p → 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin kecil p, semakin dekat 1 − p ke 1 (dan semakin dekat bentuk Binomial ke Poisson).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio varian dan selisih skewness antara distribusi asli dan kandidat limitnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Binomial(100; 0,02), rasio varian adalah 1 − 0,02 = 0,98 (hanya meleset 2%). Pada Binomial(10; 0,20), rasio varian 0,80 (meleset 20%!). Latihan: bandingkan rasio varian t_n terhadap N(0, 1) (n/(n−2)) untuk n = 10 vs. n = 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik diagnosis cepat yang melengkapi batas eksak subbab B.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan momen Buku 07 Bab 10 dengan konvergensi Buku 18. Sumber: Blitzstein &amp; Hwang (2019, Bab 4); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kesamaan rata-rata saja sudah menjamin bentuk distribusi serupa.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir Berapa Besar n yang Diperlukan agar Galat Kecil</h3></summary>

  <p><strong>Catatan:</strong> Membalik rumus batas Le Cam dan rasio varian untuk merancang ukuran sampel n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung n minimum agar galat total hampiran tetap di bawah batas target δ.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk λ tetap: n ≥ λ² / δ (dari batas λ²/n ≤ δ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari n p² = λ²/n ≤ δ ⇒ n ≥ λ² / δ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan target galat δ (misal 0,02) dan nilai λ; hitung λ²/δ lalu bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: agar hampiran Binomial(n, 2/n) ke Poisson(2) dijamin memiliki d_TV ≤ 0,02, cukup n ≥ 4/0,02 = 200! Latihan: hitung n minimum agar d_TV ≤ 0,05 untuk λ = 3 (hasil 180).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran laju konvergensi O(1/n) untuk Poisson vs. O(1/√n) untuk CLT.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan laju konvergensi dengan Buku 20. Sumber: Grimmett &amp; Stirzaker (2020, Bab 4); Durrett (2019, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua hampiran probabilitas sama-sama meluruh dengan kecepatan 1/√n.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Cara Melaporkan Kualitas Hampiran</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 16 dengan kebiasaan pelaporan yang jujur: cantumkan selalu jenis hampiran beserta taksiran galatnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kalimat singkat pelaporan hampiran yang transparan.</p>

  <h4>Poin bahasan</h4>
  <p>Format 3 unsur: distribusi asli, distribusi hampiran, dan batas galat (misal d_TV ≤ 0,005).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Transparansi kualitas hampiran melindungi pengambil keputusan dari kesalahan ekor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu baris catatan batas galat di bawah setiap hasil perhitungan hampiran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Binomial(2000; 0,0015) dihampiri Poisson(3) dengan batas jarak variasi total ≤ 0,0045.' Latihan: tulis kalimat pelaporan serupa untuk Binomial(100; 0,02).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum panduan pemakaian hampiran Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 15–16 ke Bab 17–18. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka hampiran sebagai nilai eksak tanpa pernah menyebutkan bahwa itu adalah pendekatan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Konvergensi dan pemakaian hampiran</h2></summary>

<p><em>Konteks bab:</em> Bab 17 (<em>Konvergensi dan pemakaian hampiran</em>) berfokus pada mengevaluasi batas praktis pemakaian hasil asimptotik pada sampel berhingga dan ekor ekstrem dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Konvergensi Asimptotik vs. Ukuran Sampel Berhingga</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan perbedaan besar antara kalimat matematika 'n → ∞' dan realitas lapangan di mana n hanya 20 atau 50.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah sebuah teorema limit sudah cukup layak dipakai pada ukuran sampel tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Risiko memakai hasil asimptotik pada n kecil; peran skewness dan ekor berat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema limit tidak menyebut satu angka n ajaib yang selalu cukup untuk semua distribusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ciri distribusi awal (simetri, ekor, parameter p) alih-alih sekadar berpegang pada aturan kasar n ≥ 30.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk rata-rata distribusi Uniform, n = 10 sudah sangat dekat ke Normal; sebaliknya untuk distribusi sangat menceng seperti Exp(1) atau Bernoulli(0,01), n = 30 masih belum cukup! Latihan: jelaskan mengapa aturan 'n ≥ 30' tidak berlaku untuk Binomial(30; 0,01).</p>

  <h4>Batas Cakupan</h4>
  <p>Pesan kewaspadaan praktis menuju Buku 19 dan Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh teori Buku 18 dengan realitas statistika terapan. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal aturan 'n ≥ 30 selalu cukup untuk semua distribusi' secara membuta.</p>

  </details>

  <details>
  <summary><h3>B. Kapan Memilih Perhitungan Eksak vs. Hampiran?</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa di era komputer, perhitungan eksak sering kali semudah hampiran, tetapi hampiran tetap unggul untuk intuisi analitis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat keputusan cerdas antara menghitung eksak (komputer/rumus) dan memakai distribusi limit.</p>

  <h4>Poin bahasan</h4>
  <p>Peran hampiran dalam perumusan rumus ukuran sampel tertutup dan analisis cepat tanpa komputer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Komputer cepat menghitung eksak untuk satu (n, p), sedangkan limit menjelaskan hukum skala umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus eksak untuk pelaporan akhir yang penting; gunakan hampiran limit untuk analisis awal, desain sampel, dan pemahaman perilaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumus limit P(nol cacat) ≈ e^{−np} langsung memperlihatkan secara mental bahwa menggandakan produksi akan mengkuadratkan peluang nol cacat (0,135² ≈ 0,018)! Latihan: sebutkan satu situasi di mana komputer sulit menghitung eksak tetapi hampiran limit langsung berhasil.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan metodologis praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup celah antara teori buku teks klasik dan komputasi modern. Sumber: Ross (2019, Bab 8 &amp; 10); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan makna rumus limit hanya karena komputer sudah bisa menghitung angka eksak.</p>

  </details>

  <details>
  <summary><h3>C. Uji Ketahanan Hampiran di Bagian Ekor Ekstrem</h3></summary>

  <p><strong>Catatan:</strong> Memperingatkan bahwa hampiran distribusi sering kali akurat di tengah (sekitar mean) tetapi meleset tajam di ekor jauh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan galat mutlak vs. galat relatif pada peluang kecil seperti P(X ≥ 10).</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan |p_n − p| (kecil) vs. |p_n − p|/p (bisa sangat besar di ekor!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang ekor ekstrem seperti 10⁻⁶ tidak aman dihitung hanya dari hampiran limit sederhana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa rasio p_n(k) / p(k) bila keputusan Anda bergantung pada kejadian sangat langka di ujung ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Binomial(100; 0,02) vs. Poisson(2), di k = 0 rasionya 0,980 (meleset 2%); namun di k = 8 rasionya mulai menyimpang lebih tajam karena Binomial memiliki batas atas mutlak 100 sedangkan Poisson tak terbatas! Latihan: jelaskan mengapa hampiran Binomial → Poisson memiliki galat relatif tak terhingga untuk k > n.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesadaran risiko ekor (tail risk).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori penyimpangan besar (large deviations) tingkat lanjut. Sumber: Grimmett &amp; Stirzaker (2020, Bab 5); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hampiran Normal untuk menaksir peluang kejadian 6-sigma pada data non-Normal tanpa verifikasi ekor.</p>

  </details>

  <details>
  <summary><h3>D. Peran Simulasi Monte Carlo sebagai Verifikasi Visual</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan cara modern memeriksa teorema konvergensi secara langsung dengan membangkitkan 10.000 ulangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana membandingkan histogram empiris hasil simulasi terhadap kurva CDF/PMF limit.</p>

  <h4>Poin bahasan</h4>
  <p>Simulasi ribuan sampel; perbandingan visual dan jarak d_KS empiris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Simulasi bukan bukti matematis, tetapi alat verifikasi intuisi yang sangat kuat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangkitkan ulangan untuk n = 10, 50, 200; plot bersama kurva limit teoritis untuk melihat kecepatan konvergensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulasi 5.000 nilai Binomial(100; 0,02) akan menghasilkan histogram batang yang hampir berimpit sempurna dengan titik-titik PMF Poisson(2). Latihan: rancang langkah simulasi 3 baris untuk memverifikasi konvergensi t_n →^d N(0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; tidak membahas kode pemrograman spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 17 dengan pembahasan simulasi Buku 19 Bab 17. Sumber: Ross (2019, Bab 10); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 100 kali simulasi saja sudah cukup untuk menilai peluang ekor 0,001.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Jembatan ke Hukum Bilangan Besar dan CLT</h3></summary>

  <p><strong>Catatan:</strong> Merangkum bagaimana seluruh alat Buku 18 langsung dipakai pada dua buku puncak rumpun 04.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan →^P dan →^{a.s.} dengan Buku 19 serta →^d dan CF/MGF dengan Buku 20.</p>

  <h4>Poin bahasan</h4>
  <p>Buku 19 (LLN): X̄_n →^P μ (lemah) dan X̄_n →^{a.s.} μ (kuat). Buku 20 (CLT): √n(X̄_n − μ)/σ →^d N(0, 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua teorema besar adalah puncak aplikasi langsung seluruh bahasa konvergensi Buku 18.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau kembali diagram panah Bab 6A sebelum membuka Buku 19.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa membedakan →^P, →^{a.s.}, dan →^d, pembaca akan bingung mengapa rata-rata sampel bisa 'menuju μ' di Buku 19 sekaligus 'menuju kurva Normal' di Buku 20! Latihan: tulis perbedaan faktor skala pada LLN vs. CLT.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 tepat sebelum kajian kasus penutup Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi mulus ke Buku 19 dan Buku 20. Sumber: Durrett (2019, Bab 2–3); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung mengira LLN dan CLT saling bertentangan karena yang satu menuju titik μ dan yang satu menuju Normal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus barisan sebaran diskret menuju kontinu</h2></summary>

<p><em>Konteks bab:</em> Bab 18 (<em>Kajian kasus barisan sebaran diskret menuju kontinu</em>) berfokus pada menyajikan kajian kasus lengkap evolusi barisan Seragam diskrit menuju Uniform kontinu dalam buku <em>Mode Konvergensi dan Teorema Penghubung</em>.</p>

  <details>
  <summary><h3>A. Merumuskan Barisan Diskret yang Menuju Distribusi Kontinu</h3></summary>

  <p><strong>Catatan:</strong> Membuka studi kasus penutup yang menampilkan evolusi nyata dari fungsi tangga diskrit menuju kurva halus kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun barisan X_n = U_n / n (Seragam diskrit pada {1/n, 2/n, ..., n/n}) dan menganalisis CDF-nya.</p>

  <h4>Poin bahasan</h4>
  <p>D_n ~ Seragam Diskrit {1, 2, ..., n}; Y_n = D_n / n ∈ (0, 1].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F_{Y_n}(x) = ⌊nx⌋ / n untuk x ∈ [0, 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi F_{Y_n}(x) = ⌊nx⌋ / n untuk n = 5, 20, dan 100 pada beberapa titik x seperti 0,25 dan 0,73.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = 0,73, n = 5 memberi 3/5 = 0,60; n = 20 memberi 14/20 = 0,70; n = 100 memberi 73/100 = 0,73 — makin rapat menempel ke garis lurus F(x) = x milik Uniform(0, 1)! Latihan: hitung F_{Y_n}(0,37) untuk n = 10 dan n = 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus murni yang sangat jernih untuk memvisualisasikan →^d dari diskrit ke kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep Bab 1D, Bab 2A, dan Bab 16A. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi diskrit tidak pernah bisa konvergen dalam sebaran ke fungsi kontinu karena titik massanya terpisah.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Jarak Kolmogorov Eksak d_KS(Y_n, U) = 1/n</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara tepat bahwa jarak vertikal maksimum antara tangga ⌊nx⌋/n dan garis lurus x adalah tepat 1/n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur kecepatan konvergensi Y_n →^d Uniform(0, 1) secara eksak untuk setiap n.</p>

  <h4>Poin bahasan</h4>
  <p>Karena x − 1/n < ⌊nx⌋/n ≤ x, diperoleh |F_{Y_n}(x) − x| < 1/n di seluruh [0, 1].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>d_KS(Y_n, Uniform(0, 1)) = 1 / n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan n agar jarak maksimum tangga dari garis kontinu kurang dari toleransi δ (cukup n > 1/δ).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 100, tinggi setiap anak tangga tepat 0,01 sehingga di seluruh garis bilangan tidak ada satu pun peluang kumulatif yang meleset lebih dari 1%! Latihan: berapa n minimum agar d_KS ≤ 0,002?</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti sangat singkat yang menunjukkan makna laju konvergensi O(1/n).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 16A. Sumber: Grimmett &amp; Stirzaker (2020, Bab 4 &amp; 7); Durrett (2019, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka d_KS hanya bernilai 0 pada titik-titik ujung x = k/n dan tidak memeriksa tepat sebelum loncatan.</p>

  </details>

  <details>
  <summary><h3>C. Verifikasi Silang Melalui Limit MGF dan Momen</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan ulang Y_n →^d Uniform(0, 1) menggunakan fungsi pembangkit momen dan membandingkan momen pertama–keduanya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa E[Y_n] → 1/2, Var(Y_n) → 1/12, dan M_{Y_n}(t) → (e^t − 1)/t.</p>

  <h4>Poin bahasan</h4>
  <p>E[Y_n] = (n + 1)/(2n) → 1/2; Var(Y_n) = (n² − 1)/(12n²) → 1/12.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M_{Y_n}(t) = (1/n) Σ_{k=1}^n e^{tk/n} (jumlah Riemann!) → ∫_0^1 e^{tx} dx = (e^t − 1)/t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati bahwa M_{Y_n}(t) secara harfiah adalah jumlah Riemann kanan untuk integral MGF Uniform(0, 1)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 10, E[Y_{10}] = 0,550 dan Var(Y_{10}) = 0,0825; pada n = 100, E[Y_{100}] = 0,505 dan Var(Y_{100}) = 0,083325 (nyaris tepat 1/12 ≈ 0,083333!). Latihan: hitung galat mutlak Var(Y_{50}) terhadap 1/12.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan secara indah kalkulus jumlah Riemann dengan teori probabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 7B dengan kajian kasus Bab 18. Sumber: Ross (2019, Bab 7 &amp; 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi varian Seragam Diskrit (n² − 1)/12 dengan n² saat menskalakan Y_n = D_n / n.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Peluang Selang dan Membandingkan Galat</h3></summary>

  <p><strong>Catatan:</strong> Menguji kegunaan praktis hampiran kontinu pada satu selang nyata seperti P(0,25 < Y_n ≤ 0,75).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang selang eksak diskrit vs. hampiran kontinu Uniform(0, 1) untuk n = 10, 20, dan 100.</p>

  <h4>Poin bahasan</h4>
  <p>Peluang kontinu tepat 0,50; evaluasi diskrit (⌊0,75n⌋ − ⌊0,25n⌋)/n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada n genap kelipatan 4, hasilnya sudah tepat 0,50 tanpa galat!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai untuk n = 10 dan n = 14 (bukan kelipatan 4) untuk melihat galat kecil yang menghilang saat n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 10, ⌊7,5⌋ − ⌊2,5⌋ = 7 − 2 = 5 ⇒ P = 0,50. Untuk n = 14, ⌊10,5⌋ − ⌊3,5⌋ = 10 − 3 = 7 ⇒ 0,50. Untuk n = 15, ⌊11,25⌋ − ⌊3,75⌋ = 11 − 3 = 8 ⇒ 8/15 ≈ 0,5333 (galat +0,0333 < 1/15). Latihan: uji untuk n = 101.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi konkret bahwa galat selalu terbatasi oleh 1/n.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup aspek komputasi kajian kasus. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selang yang sama akan selalu meleset bila n ganjil tanpa mengecek batas atas 1/n.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pelajaran Studi Kasus dan Transisi ke Buku 19</h3></summary>

  <p><strong>Catatan:</strong> Menutup Buku 18 dengan menyintesis bahwa barisan diskrit dapat konvergen mulus ke kontinu dan menyerahkan estafet ke Hukum Bilangan Besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh kompetensi Buku 18 dan memperkenalkan pertanyaan inti Buku 19.</p>

  <h4>Poin bahasan</h4>
  <p>Penguasaan 4 mode, matriks implikasi, bank contoh tandingan, MGF/CF, CMT/Slutsky, dan jarak Kolmogorov.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Estafet ke Buku 19: membuktikan secara formal bahwa X̄_n →^P μ (WLLN) dan X̄_n →^{a.s.} μ (SLLN).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks implikasi Bab 11B sebagai rujukan saat memasuki pembuktian formal Buku 19 dan Buku 20.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila di Buku 18 kita melihat bagaimana Y_n = D_n/n mendekati Uniform(0, 1) dalam sebaran, di Buku 19 kita akan membuktikan bagaimana rata-rata sampel X̄_n mendekati angka tetap μ baik dalam peluang maupun hampir pasti. Latihan: sebutkan satu contoh lain barisan diskrit yang menuju distribusi kontinu (Bab 10B!).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku; tidak membahas bukti formal LLN (milik Buku 19).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 18 dan mengantar langsung ke Buku 19 (Hukum Bilangan Besar: Lemah dan Kuat). Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan konvergensi rata-rata sampel (menuju konstanta μ) dengan konvergensi distribusi ter-skala (menuju kurva kontinu).</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (Edisi ke-2). Boca Raton, FL: CRC Press.</li>
  <li>Durrett, R. (2019). <em>Probability: Theory and Examples</em> (Edisi ke-5). Cambridge: Cambridge University Press.</li>
  <li>Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (Edisi ke-4). Oxford: Oxford University Press.</li>
  <li>Ross, S. M. (2019). <em>A First Course in Probability</em> (Edisi ke-10, Global Edition). Hoboken, NJ: Pearson.</li>
</ul>
