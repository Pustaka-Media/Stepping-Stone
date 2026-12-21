<h1>Hukum Bilangan Besar: Lemah dan Kuat</h1>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Hukum Bilangan Besar Lemah (WLLN) dan Kuat (SLLN), bukti Chebyshev serta momen keempat/Borel-Cantelli, syarat varian berhingga dan WLLN Khinchin, kegagalan pada distribusi Cauchy, laju ketelitian 1/√n, batas bias sistematis, latihan ukuran sampel, soal cerita penaksiran panen, simulasi Monte Carlo, dan kajian kasus pengukuran berulang alat; mode konvergensi umum menjadi milik Buku 18, dan Teorema Batas Pusat serta hampiran Normal menjadi milik Buku 20.</p>

<details>
<summary><h2>Bab 1: Gagasan hukum bilangan besar</h2></summary>

<p><em>Konteks bab:</em> Bab 1 (<em>Gagasan hukum bilangan besar</em>) berfokus pada membangun intuisi Hukum Bilangan Besar, asumsi i.i.d., dan pengenceran deviasi awal dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Dari Frekuensi Empiris ke Rata-rata Teoretis</h3></summary>

  <p><strong>Catatan:</strong> Bab pembuka menghubungkan intuisi sehari-hari 'semakin banyak diulang semakin dekat ke rata-rata' dengan pernyataan matematis formal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan inti Hukum Bilangan Besar (LLN) sebagai pembenaran ilmiah bagi stabilitas rata-rata jangka panjang.</p>

  <h4>Poin bahasan</h4>
  <p>Barisan i.i.d. X₁, X₂, ...; rata-rata sampel X̄_n = (X₁ + ... + X_n)/n; pemusatan menuju E[X] = μ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X̄_n = (1/n) Σ_{i=1}^n X_i → μ saat n → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai X̄_n pada n = 10, 100, dan 10.000; amati bagaimana penyimpangan relatif |X̄_n − μ| mengecil secara bertahap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat melempar koin adil (μ = 0,50), proporsi Angka dalam 10 lemparan mudah meleset menjadi 0,30 atau 0,70; namun dalam 1.000 lemparan hampir selalu berada di kisaran 0,47 hingga 0,53. Latihan: taksir rata-rata sampel lemparan dadu adil pada n = 60 dan n = 6.000 (μ = 3,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; pembedaan formal Lemah vs. Kuat dimulai di Bab 2–4.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung Buku 18 (Mode Konvergensi) di rumpun 04 Probabilitas. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira LLN menjamin selisih absolut |S_n − nμ| mengecil ke 0 (padahal justru yang mengecil adalah selisih rata-rata |S_n/n − μ|!).</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Asumsi Identik dan Saling Bebas (i.i.d.) Penting?</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dua pilar standar LLN: setiap pengamatan berasal dari distribusi sama (identically distributed) dan tidak saling memengaruhi (independent).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali situasi lapangan yang memenuhi i.i.d. dan yang melanggarnya (misal tren musiman atau autokorelasi).</p>

  <h4>Poin bahasan</h4>
  <p>Pengertian independent and identically distributed (i.i.d.); contoh kegagalan bila rata-rata berubah atau semua salinan identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>i.i.d.: X₁, ..., X_n saling bebas dan memiliki F_{X_i} = F sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan dua hal pada tiap masalah: 'Apakah peluang tiap percobaan sama?' dan 'Apakah hasil hari ini memengaruhi besok?'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika X₁ ~ N(0, 1) dan seluruh X_2 = X_3 = ... = X_1 (tidak bebas!), maka X̄_n = X₁ selamanya dan sama sekali tidak menuju 0! Latihan: periksa apakah suhu harian selama 30 hari berurutan memenuhi asumsi i.i.d.</p>

  <h4>Batas Cakupan</h4>
  <p>Varian non-i.i.d. (seperti Markov chain ergodic) berada di rumpun 05–06.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat baku bagi Bab 2, 3, dan 5. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan LLN mentah-mentah pada sampel yang sangat bias atau berkorelasi kuat seolah n besar otomatis menyelamatkan segalanya.</p>

  </details>

  <details>
  <summary><h3>C. Hukum Rata-rata yang Benar vs. Kesalahan Penjudi</h3></summary>

  <p><strong>Catatan:</strong> Membongkar salah tafsir paling terkenal: mengira koin 'berutang' Angka setelah keluar 5 Gambar berturut-turut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa LLN bekerja melalui pengenceran (dilution), bukan melalui pembalasan (compensation).</p>

  <h4>Poin bahasan</h4>
  <p>Mekanisme pengenceran: deviasi awal +5 dibagi n menjadi +5/n → 0 tanpa perlu ada kompensasi negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S_n/n = (S_5 + S_{n−5}) / n = S_5/n + ((n−5)/n)·(S_{n−5}/(n−5)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kontribusi 5 lemparan awal yang buruk saat n bertambah menjadi 100 dan 1.000.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah 5 Angka berturut-turut (kelebihan +5), jika 995 lemparan berikutnya tepat seimbang (rata-rata 0,5), proporsi totalnya adalah (5 + 497,5)/1000 = 0,5025 — sangat dekat 0,50 tanpa harus 'membalas' dengan 5 Gambar ekstra! Latihan: hitung proporsi total bila 500 lemparan berikutnya tepat 250 Angka.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan literasi probabilitas lintas buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 (Paradoks) dan Bab 12 (kesalahan umum LLN). Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lemparan ke-6 memiliki peluang Gambar lebih dari 50% setelah 5 Angka berturut-turut.</p>

  </details>

  <details>
  <summary><h3>D. Peran LLN pada Asuransi dan Kasino</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana perusahaan asuransi mengubah risiko individu yang liar menjadi arus kas agregat yang sangat dapat diprediksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bagaimana rata-rata klaim per polis menyempit saat jumlah nasabah N membesar.</p>

  <h4>Poin bahasan</h4>
  <p>Pengumpulan risiko independen (risk pooling); SD rata-rata klaim = σ / √N.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SD(X̄_N) = σ / √N → 0 saat N → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketidakpastian rata-rata klaim untuk N = 10, N = 1.000, dan N = 100.000 polis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tiap polis memiliki rata-rata klaim Rp1 juta dan SD Rp5 juta, pada N = 100 polis SD rata-ratanya masih Rp500 ribu; namun pada N = 10.000 polis, SD rata-ratanya menyusut menjadi Rp50 ribu saja! Latihan: hitung SD rata-rata klaim untuk N = 250.000 polis independen.</p>

  <h4>Batas Cakupan</h4>
  <p>Mensyaratkan risiko antar polis relatif independen (bukan bencana massal serentak).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan tema manajemen risiko Buku 07 Bab 16 dan Buku 08 Bab 15. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira asuransi kebal terhadap risiko sistemik (seperti gempa besar) yang melanggar independensi.</p>

  </details>

  <details>
  <summary><h3>E. Peta Jalan Buku 19 dan Batas Cakupan</h3></summary>

  <p><strong>Catatan:</strong> Memetakan alur 18 bab dari definisi Lemah &amp; Kuat, syarat momen, hingga simulasi dan kajian kasus pengukuran berulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbedaan peran Buku 19 (LLN: menuju titik μ) dibanding Buku 20 (CLT: bentuk kurva Normal di sekitar μ).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga blok: teori &amp; bukti (Bab 1–7), kekonvergenan &amp; ketelitian (Bab 8–12), latihan, simulasi &amp; kajian kasus (Bab 13–18).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>WLLN: X̄_n →^P μ; SLLN: X̄_n →^{a.s.} μ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Bab 2–5 untuk memahami bukti, Bab 6–7 untuk syarat batas varian, dan Bab 13–18 untuk aplikasi nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kajian kasus pengukuran berulang alat (Bab 18), pembaca akan menghitung berapa banyak ulangan ukur yang diperlukan agar rata-rata bacaan terjamin berada dalam toleransi alat. Latihan: sebutkan dua teorema konvergensi dari Buku 18 yang langsung digunakan di Buku 19.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Batas Pusat penuh (milik Buku 20) maupun hukum logaritma berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menautkan Buku 19 di antara Buku 18 dan Buku 20. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira LLN memberi tahu bentuk distribusi galat (padahal itu tugas CLT di Buku 20).</p>

  </details>


  <details>
  <summary><h3>F. Catatan Sejarah: Bernoulli, Chebyshev, dan Kolmogorov</h3></summary>

  <p><strong>Catatan:</strong> Memberikan konteks sejarah tiga tonggak utama yang membentuk wajah modern Hukum Bilangan Besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perkembangan bertahap LLN dari Teorema Bernoulli (1713) hingga SLLN Kolmogorov (1933).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga tonggak: Jacob Bernoulli (Ars Conjectandi, 1713) untuk koin biner; Pafnuty Chebyshev (1867) untuk bukti ringkas bervarian berhingga; Andrey Kolmogorov (1933) untuk SLLN umum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Evolusi syarat: Bernoulli (p tetap) → Chebyshev (σ² &lt; ∞) → Khinchin/Kolmogorov (E[|X|] &lt; ∞).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati bagaimana setiap generasi matematikawan memangkas asumsi berlebih sambil memperkuat jenis konvergensinya (dari WLLN ke SLLN).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bernoulli membuktikan proporsi koin adil meleset &gt; 0,02 dengan peluang ≤ 0,001 membutuhkan n &gt; 25.000 lemparan; lebih dari 150 tahun kemudian Chebyshev memperpendek buktinya menjadi hanya 3 baris. Latihan: sebutkan syarat tunggal pada teorema Kolmogorov 1933.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan sejarah ringkas tanpa membahas bukti asli Bernoulli yang sangat panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dengan konteks historis sebelum memasuki perumusan formal WLLN (Bab 2) dan SLLN (Bab 3). Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh versi LLN ditemukan sekaligus oleh satu tokoh saja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Hukum lemah</h2></summary>

<p><em>Konteks bab:</em> Bab 2 (<em>Hukum lemah</em>) berfokus pada merumuskan Hukum Bilangan Besar Lemah (WLLN), Teorema Bernoulli, dan makna sampel besar dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Pernyataan Formal Hukum Bilangan Besar Lemah (WLLN)</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan versi paling mudah dipahami dari LLN menggunakan konvergensi dalam peluang dari Buku 18.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan pernyataan resmi WLLN beserta seluruh asumsi dan arti kuantornya.</p>

  <h4>Poin bahasan</h4>
  <p>Asumsi X₁, X₂, ... i.i.d. dengan E[X_i] = μ (dan Var(X_i) = σ² < ∞ pada versi Chebyshev, atau E[|X_i|] < ∞ pada versi Khinchin).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∀ε > 0, lim_{n→∞} P(|X̄_n − μ| > ε) = 0 (ditulis X̄_n →^P μ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi asumsi i.i.d. dan eksistensi μ; pilih toleransi ε > 0; nyatakan bahwa peluang meleset lebih dari ε menuju 0 saat n membesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk dadu adil (μ = 3,5), WLLN menyatakan P(|X̄_n − 3,5| > 0,1) → 0 saat n → ∞. Artinya pada n sangat besar, kemungkinan rata-rata meleset lebih dari 0,1 hampir nol. Latihan: tuliskan pernyataan WLLN untuk proporsi sukses Bernoulli(0,3).</p>

  <h4>Batas Cakupan</h4>
  <p>Versi klasik Chebyshev (varian berhingga); versi Khinchin (cukup mean berhingga) dicatat di Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung definisi →^P Buku 18 Bab 3A. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'P(lim X̄_n = μ) = 1' saat sebenarnya sedang merumuskan Hukum Lemah.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Bernoulli untuk Proporsi Sukses</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan kasus sejarah tertua LLN (Jacob Bernoulli, 1713): frekuensi relatif sukses S_n/n mendekati peluang p.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan WLLN khusus untuk variabel Bernoulli(p) guna menghitung batas ukuran sampel survei.</p>

  <h4>Poin bahasan</h4>
  <p>X_i ~ Bernoulli(p); μ = p; σ² = p(1 − p) ≤ 0,25.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap ε > 0: P(|S_n/n − p| > ε) ≤ p(1 − p) / (n ε²) ≤ 1 / (4 n ε²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila p belum diketahui, gunakan batas terburuk p(1 − p) ≤ 0,25 untuk menentukan ukuran sampel aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memastikan proporsi koin adil meleset > 0,05 dengan peluang ≤ 0,05, batas Chebyshev memberi n ≥ 0,25/(0,05×0,0025) = 2.000 lemparan. Latihan: hitung n minimum bila toleransi diperketat ke ε = 0,02 (hasil 12.500).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas sangat aman/konservatif (pada CLT Buku 20 hanya butuh ~384 untuk ε = 0,05, α = 0,05!).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 17 (Chebyshev) dengan survei opini. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan p = 0,5 hanya karena 'tampak tengah' tanpa menyadari itu memang titik maksimum p(1 − p) = 0,25.</p>

  </details>

  <details>
  <summary><h3>C. Makna Praktis Konvergensi dalam Peluang pada Satu Sampel Besar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan arti WLLN dari sudut pandang peneliti yang hanya mengambil satu sampel berukuran n besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan P(|X̄_n − μ| ≤ ε) ≥ 1 − δ dengan tepat tanpa menjanjikan kepastian mutlak 100%.</p>

  <h4>Poin bahasan</h4>
  <p>Tingkat kepercayaan (1 − δ) dan margin galat ε; perbandingan satu waktu n vs. seluruh lintasan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>WLLN menjamin untuk tiap n cukup besar, hampir seluruh sampel berukuran n jatuh di [μ − ε, μ + ε].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pasangkan margin galat ε dengan probabilitas kegagalan kecil δ (misal 5% atau 1%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada survei n = 2.000 responden (p tak diketahui), Chebyshev menjamin minimal 95% survei serupa menghasilkan selisih |p̂ − p| ≤ 0,05. Latihan: jelaskan mengapa masih ada peluang kecil (≤ 5%) satu survei tertentu meleset lebih dari 0,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar intuitif menuju konsep selang kepercayaan di Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2A dengan Bab 10 (tafsiran hukum besar). Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira WLLN memastikan setiap sampel berukuran 2.000 pasti meleset ≤ 0,05 tanpa pernah meleset sedikit pun.</p>

  </details>

  <details>
  <summary><h3>D. WLLN untuk Rata-rata Berpasangan Tidak Bebas (Korelasi Terbatas)</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bahwa asumsi independen bahkan dapat dilonggarkan menjadi 'tidak berkorelasi' (Cov(X_i, X_j) = 0 untuk i ≠ j).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan WLLN tetap berlaku untuk barisan tak berkorelasi bervarian terbatas seragam.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti memakai Var(Σ X_i) = Σ Var(X_i) = nσ²; syarat cukup lebih ringan dari independen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Cov(X_i, X_j) = 0 (i ≠ j) dan Var(X_i) ≤ M, maka X̄_n →^P μ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah seluruh kovariansi silang bernilai 0 (atau meluruh cepat ke 0 saat |i − j| besar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada barisan gerak acak berlangkah tak berkorelasi bervarian ≤ 9, tetap diperoleh Var(X̄_n) ≤ 9/n → 0 sehingga X̄_n →^P μ. Latihan: periksa apakah Cov(X_i, X_{i+1}) = 0,5 dan Cov(X_i, X_j) = 0 untuk |i−j| ≥ 2 masih membuat Var(X̄_n) → 0 (ya, suku silang ≈ n/n² → 0!).</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan ringan tanpa teori proses stasioner penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 08 Bab 10C dengan WLLN. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira WLLN mutlak hancur begitu ada korelasi kecil antar dua pengamatan bertetangga.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Numerik Penurunan Peluang Meleset</h3></summary>

  <p><strong>Catatan:</strong> Melacak angka konkret P(|X̄_n − μ| > ε) saat n naik dari 10 ke 100 ke 1.000.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan batas atas Chebyshev σ²/(nε²) pada beberapa ukuran sampel berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Hukum penurunan 1/n pada batas Chebyshev.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk σ = 2, ε = 0,5: batas = 16/n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi 16/n untuk n = 100, 400, 1.600, 6.400 dan catat rasio penurunannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: n = 100 → ≤ 0,16; n = 400 → ≤ 0,04; n = 1.600 → ≤ 0,01; n = 6.400 → ≤ 0,0025. Setiap kali n dikali 4, batas atas peluang salah turun menjadi seperempat! Latihan: hitung batas untuk n = 1.000 dan ε = 1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Ilustrasi numerik sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 sebelum masuk ke Hukum Kuat (Bab 3). Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan batas Chebyshev turun secara eksponensial seperti e^{−n}.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Hukum kuat</h2></summary>

<p><em>Konteks bab:</em> Bab 3 (<em>Hukum kuat</em>) berfokus pada menyajikan Hukum Bilangan Besar Kuat (SLLN), bukti momen keempat, dan kaitan Monte Carlo dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Pernyataan Formal Hukum Bilangan Besar Kuat (SLLN)</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan versi paling kuat dan dalam dari LLN menggunakan konvergensi hampir pasti.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan pernyataan resmi SLLN Kolmogorov (1933) dan syarat tunggalnya E[|X₁|] < ∞.</p>

  <h4>Poin bahasan</h4>
  <p>Barisan i.i.d.; syarat integrabilitas mutlak E[|X₁|] < ∞ (tidak wajib punya varian berhingga!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(lim_{n→∞} X̄_n = μ) = 1 (ditulis X̄_n →^{a.s.} μ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan X_i i.i.d. dan E[|X₁|] < ∞; simpulkan bahwa dengan peluang 1, seluruh barisan lintasan rata-rata sampel menetap di μ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lempar dadu adil, SLLN menjamin hampir setiap orang yang melempar dadu tanpa henti akan melihat rata-rata pribadinya benar-benar menuju tepat 3,5 dan tidak pernah meninggalkan pita [3,49; 3,51] selamanya! Latihan: jelaskan mengapa E[|X₁|] < ∞ terpenuhi otomatis pada semua variabel terbatas.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat Kolmogorov bersifat perlu dan cukup (bila E[|X₁|] = ∞, rata-rata sampel gagal konvergen a.s. ke konstanta mana pun).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung definisi →^{a.s.} Buku 18 Bab 4A. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira SLLN wajib membutuhkan varian berhingga σ² < ∞ (itu hanya syarat untuk bukti cepat momen ke-4!).</p>

  </details>

  <details>
  <summary><h3>B. Sketsa Bukti SLLN dengan Momen Keempat dan Borel-Cantelli</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan bukti lengkap paling ramah mahasiswa S1 memakai E[(X_i − μ)^4] < ∞.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengikuti ekspansi E[(S_n − nμ)^4] = O(n²) dan menutup bukti dengan Lemma Borel-Cantelli.</p>

  <h4>Poin bahasan</h4>
  <p>Hilangnya suku ganjil akibat mean 0 dan independensi; hanya suku i⁴ (n buah) dan i²j² (3n(n−1) buah) yang bertahan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[(X̄_n − μ)^4] ≤ C / n² ⇒ Σ P(|X̄_n − μ| > ε) ≤ Σ C/(n² ε⁴) < ∞ ⇒ X̄_n →^{a.s.} μ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Asumsikan tanpa kehilangan keumuman μ = 0; jabarkan (Σ X_i)^4; hitung banyak suku tak nol; bagi n^4; terapkan Markov dan Borel-Cantelli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk koin simetris X_i ∈ {−1, +1} (E[X_i²] = 1, E[X_i^4] = 1), diperoleh E[S_n^4] = n + 3n(n − 1) = 3n² − 2n ≤ 3n², sehingga E[X̄_n^4] ≤ 3/n²! Latihan: gunakan hasil ini untuk menghitung batas atas P(|X̄_{100}| > 0,5) (≤ 3/(10000×0,0625) = 0,0048).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti elegan dan utuh tanpa perlu teknik pemotongan (truncation) Kolmogorov yang panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 18 Bab 4C langsung ke bukti SLLN. Sumber: Ross (2019, Bab 8); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 3 pada pasangan indeks (i, i, j, j) (ada C(4,2)/2 = 3 cara memasangkan dua indeks sama).</p>

  </details>

  <details>
  <summary><h3>C. Hukum Kuat untuk Simulasi Monte Carlo</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa SLLN adalah fondasi teori yang menjamin estimasi integral atau peluang lewat simulasi komputer akan menuju nilai sejati.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan bagaimana satu lintasan simulasi panjang komputer memberikan hampiran makin akurat.</p>

  <h4>Poin bahasan</h4>
  <p>Estimator Monte Carlo Î_n = (1/n) Σ g(U_i) →^{a.s.} ∫_0^1 g(u) du.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ∫_0^1 |g(u)| du < ∞, maka SLLN menjamin konvergensi hampir pasti ke nilai integral.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah integral [a, b] menjadi harapan E[(b−a)g(U)] dengan U ~ Uniform(a, b); jalankan rata-rata n titik acak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menaksir nilai π menggunakan kuadran lingkaran (peluang titik acak jatuh di x² + y² ≤ 1 adalah π/4), SLLN menjamin 4 × (proporsi titik di dalam) →^{a.s.} π! Latihan: tuliskan batas aman estimator Monte Carlo untuk ∫_0^1 e^{−u²} du.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar teoretis menuju Bab 17 (hukum besar dan simulasi).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3A dengan aplikasi komputasi modern. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Monte Carlo menjamin galat menurun cepat seperti 1/n (padahal laju tipikalnya hanya 1/√n).</p>

  </details>

  <details>
  <summary><h3>D. Peran Teorema Borel Normal Numbers (Contoh Ikonik)</h3></summary>

  <p><strong>Catatan:</strong> Menampilkan hasil matematika murni paling memukau dari SLLN: hampir setiap bilangan real di [0, 1] memuat angka desimal 0–9 dengan proporsi tepat 1/10!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat bahwa digit biner 0 dan 1 pada U ~ Uniform(0, 1) merupakan barisan i.i.d. Bernoulli(0,5).</p>

  <h4>Poin bahasan</h4>
  <p>Representasi biner U = Σ D_n / 2^n; SLLN pada D_n memberi proporsi digit 1 →^{a.s.} 0,5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hampir semua bilangan di [0, 1] bersifat 'normal' dalam basis 2 (dan basis 10).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tafsirkan U sebagai pelemparan koin tak hingga kali; terapkan SLLN langsung pada barisan digitnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan bilangan rasional seperti 0,333... atau 0,1010... memiliki proporsi digit tak seimbang, tetapi total peluang mengambilnya dari [0, 1] tepat 0! Latihan: sebutkan mengapa 0,1111... tidak bertentangan dengan SLLN.</p>

  <h4>Batas Cakupan</h4>
  <p>Satu contoh pengayaan yang memperjelas arti 'hampir pasti' (berpeluang 1).</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam apresiasi terhadap kekuatan SLLN dibanding WLLN. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka SLLN salah karena bilangan seperti 1/3 tidak memiliki proporsi digit 0,1 yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Syarat dan Implikasi SLLN</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 3 dengan penegasan bahwa SLLN otomatis mengandung WLLN.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan rantai implikasi SLLN ⇒ WLLN dan syarat batas E[|X₁|] < ∞.</p>

  <h4>Poin bahasan</h4>
  <p>Kondisi i.i.d. + E[|X₁|] < ∞ ⇒ X̄_n →^{a.s.} μ ⇒ X̄_n →^P μ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam buku S1, SLLN sering menjadi teorema puncak kekonvergenan rata-rata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan SLLN saat bicara tentang satu lintasan panjang; gunakan WLLN saat bicara tentang peluang meleset di ukuran sampel n tertentu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila seorang peneliti memeriksa satu urutan panjang hasil mesin dari waktu ke waktu dan ingin memastikan rata-ratanya menetap, gunakan SLLN. Latihan: sebutkan apakah X̄_n untuk X_i ~ Eksponensial(2) memenuhi SLLN (ya, E[|X|] = 0,5 < ∞).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 3 sebelum perbandingan tajam di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan langsung di Bab 4 dan Bab 11. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira SLLN gagal untuk distribusi menceng seperti Eksponensial atau Pareto dengan α = 1,5 (selama E[|X|] < ∞, SLLN tetap berlaku!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Perbedaan lemah dan kuat</h2></summary>

<p><em>Konteks bab:</em> Bab 4 (<em>Perbedaan lemah dan kuat</em>) berfokus pada membedakan secara tajam posisi kuantor, lintasan, dan syarat antara WLLN dan SLLN dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Beda Posisi Kuantor 'lim' dan 'P'</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan kedua pernyataan secara berdampingan untuk menyoroti perbedaan logis yang menentukan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan lim_{n→∞} P(|X̄_n − μ| > ε) = 0 (WLLN) vs. P(lim_{n→∞} X̄_n = μ) = 1 (SLLN).</p>

  <h4>Poin bahasan</h4>
  <p>Satu nilai n besar (WLLN) vs. serentak semua n ≥ N(ω) (SLLN).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SLLN melarang penyimpangan besar terjadi berulang tak hingga kali; WLLN hanya mengecilkan peluangnya di tiap n tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua kalimat bahasa Indonesia: 'peluang gagal pada hari ke-n menuju 0' (Lemah) vs. 'pasti berhenti gagal selamanya setelah suatu hari' (Kuat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bayangkan uji lampu harian; WLLN mengizinkan lampu mati sesekali selamanya asal makin jarang; SLLN menjamin hampir pasti ada hari N ketika lampu menyala di dalam toleransi selamanya! Latihan: identifikasi apakah kalimat '99% survei 1.000 orang akurat ±3%' merujuk ke WLLN atau SLLN.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan konseptual yang membedah inti Bab 2–3.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali perbedaan →^P dan →^{a.s.} dari Buku 18 Bab 3D &amp; 4D. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira WLLN hanya berlaku untuk n kecil sedangkan SLLN untuk n besar.</p>

  </details>

  <details>
  <summary><h3>B. Analogi Satu Lintasan Panjang vs. Banyak Percobaan Terpisah</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan ilustrasi visual dua dimensi: baris (percobaan ke-ω) dan kolom (ukuran sampel ke-n).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca perbedaan WLLN (persentase per kolom n) vs. SLLN (kelulusan per baris ω).</p>

  <h4>Poin bahasan</h4>
  <p>Kolom n = irisan peluang pada n tetap; baris ω = lintasan waktu satu eksperimen panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>WLLN: proporsi baris 'baik' di kolom n menuju 100%; SLLN: 100% baris akhirnya 'baik' untuk seluruh kolom kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar kisi 5 baris × 5 kolom dan tunjukkan arah pemeriksaan kedua hukum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika di tiap kolom n hanya 1 dari n baris yang gagal (baris gagal berpindah-pindah terus), maka proporsi gagal per kolom adalah 1/n → 0 (WLLN lulus!), tetapi setiap baris bisa saja gagal tak hingga kali (SLLN gagal!). Latihan: jelaskan mengapa dalam praktik satu sampel tunggal, ilmuwan sering lebih nyaman menalar dengan WLLN.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi klasik untuk kelas sarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4A sebelum perbandingan di Bab 11. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 'banyak baris lulus' di n = 1.000 otomatis berarti baris-baris itu tidak akan gagal lagi di n = 2.000.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa dalam Praktik Statistik Perbedaan Keduanya Halus?</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara jujur bahwa untuk data i.i.d. ber-mean hingga, KEDUA hukum sama-sama berlaku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa di statistika dasar orang cukup menyebut 'Hukum Bilangan Besar' saja, sedangkan di teori lanjut perbedaannya krusial.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk i.i.d. dengan E[|X|] < ∞: SLLN dan WLLN sama-sama berlaku; perbedaan besar muncul pada barisan dependen/tak identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kasus i.i.d. dengan mean ada, tidak ada celah antara keduanya kecuali pada bukti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketahui kapan cukup menyebut LLN umum dan kapan harus tegas memilih SLLN (misal konvergensi MCMC atau algoritma stokastik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam algoritma optimasi stokastik yang hanya dijalankan sekali, kita butuh jaminan SLLN agar lintasan parameter benar-benar menetap di titik optimum. Latihan: sebutkan satu kasus praktis ketika WLLN sudah memadai (survei pemilu sekali jalan).</p>

  <h4>Batas Cakupan</h4>
  <p>Perspektif praktis seimbang antara teori murni dan aplikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Buku 18–19 ke penggunaan nyata. Sumber: Durrett (2019, Bab 2); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan WLLN tidak berguna sama sekali hanya karena SLLN lebih kuat.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Syarat: WLLN Khinchin vs. SLLN Kolmogorov</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan fakta unik yang jarang diketahui pemula: untuk kasus i.i.d., WLLN sebenarnya bisa berlaku tanpa E[|X|] < ∞!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali syarat ekor tipis t·P(|X| > t) → 0 sebagai syarat cukup WLLN tanpa E[|X|] < ∞.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh klasik 'permainan St. Petersburg versi WLLN' (X̄_n / log₂ n →^P 1) dan batas Feller.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SLLN mewajibkan E[|X|] < ∞ (mutlak perlu &amp; cukup); WLLN memiliki sedikit ruang lebih longgar jika t·P(|X| > t) → 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati perbedaan kecil ini sebagai batas teoretis kedua hukum pada distribusi berekor sangat berat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika distribusi simetris memiliki P(|X| > t) = c / (t ln t), maka E[|X|] = ∞ sehingga SLLN gagal total, namun t·P(|X| > t) = c/ln t → 0 sehingga WLLN tetap berlaku menuju 0! Latihan: cek apakah distribusi Cauchy memenuhi syarat t·P(|X| > t) → 0 (tidak, nilainya menuju 2/π ≠ 0!).</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan teoretis ringkas sebagai jembatan ke Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan khusus Bab 7. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 'WLLN dan SLLN selalu punya syarat E[|X|] < ∞ yang persis sama'.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Cepat Tiga Perbedaan Kunci</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 4 dengan tiga baris kontras paling mudah diingat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan notasi, kekuatan implikasi, dan bukti utama antara WLLN dan SLLN.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga dimensi: (1) mode konvergensi (P vs. a.s.), (2) alat bukti (Chebyshev vs. momen ke-4/Kolmogorov), (3) arti lintasan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SLLN ⇒ WLLN selalu berlaku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ketiga baris ini sebelum melangkah ke pembuktian Chebyshev di Bab 5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seorang pengajar meminta bukti cepat bahwa proporsi dadu genap menuju 0,5, bukti Chebyshev (WLLN) cukup 3 baris; jika meminta bukti hampir pasti, naikkan ke momen ke-4 (SLLN). Latihan: sebutkan mengapa kedua hukum akan diuji bersama pada tabel Bab 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 4 sebelum fokus ke bukti Chebyshev di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 5 dan Bab 11. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bukti SLLN lebih pendek daripada bukti Chebyshev WLLN.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bukti hukum lemah lewat Chebyshev</h2></summary>

<p><em>Konteks bab:</em> Bab 5 (<em>Bukti hukum lemah lewat Chebyshev</em>) berfokus pada membuktikan WLLN dalam tiga baris lewat ketidaksamaan Chebyshev dan rumus ukuran sampel dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Mengingat Kembali Ketidaksamaan Chebyshev</h3></summary>

  <p><strong>Catatan:</strong> Menyegarkan kembali senjata pembuktian utama dari Buku 17 sebelum menerapkannya pada X̄_n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan ketidaksamaan Chebyshev untuk sembarang peubah acak Y ber-mean μ_Y dan varian σ_Y².</p>

  <h4>Poin bahasan</h4>
  <p>P(|Y − μ_Y| ≥ a) ≤ Var(Y) / a² untuk setiap a > 0; bukti singkat dari Markov.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(|Y − μ_Y| > ε) ≤ Var(Y) / ε².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi Y = X̄_n, μ_Y = μ, dan a = ε; substitusikan langsung ke ketidaksamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila Y memiliki mean 10 dan varian 4, peluang |Y − 10| > 4 paling besar 4/16 = 0,25 (25%). Latihan: hitung batas atas peluang |Y − 10| > 6 (≤ 4/36 ≈ 11,1%).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan varian berhingga σ² < ∞.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 17 langsung ke bukti Bab 5B. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan simpangan baku σ di pembilang alih-alih varian σ².</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Mean dan Varian Rata-rata Sampel X̄_n</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan dua langkah aljabar bersih: E[X̄_n] = μ dan Var(X̄_n) = σ² / n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kedua rumus memakai kelinieran harapan dan sifat varian jumlah peubah bebas.</p>

  <h4>Poin bahasan</h4>
  <p>E[(1/n) Σ X_i] = (1/n)(nμ) = μ; Var((1/n) Σ X_i) = (1/n²)(nσ²) = σ²/n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X̄_n] = μ dan Var(X̄_n) = σ² / n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Keluarkan konstanta 1/n sebagai 1/n pada E[·] dan sebagai 1/n² pada Var(·); kalikan n untuk suku yang identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk lemparan dadu adil (μ = 3,5, σ² = 35/12 ≈ 2,917), pada n = 100 diperoleh E[X̄_{100}] = 3,5 dan Var(X̄_{100}) = 0,02917 (SD ≈ 0,171). Latihan: hitung Var(X̄_n) dan SD(X̄_n) untuk n = 1.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat dasar yang juga menjadi inti Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Buku 07 Bab 8–9 dan Buku 08 Bab 10C. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis Var(X̄_n) = σ² / √n karena tertukar dengan SD(X̄_n) = σ / √n.</p>

  </details>

  <details>
  <summary><h3>C. Tiga Baris Lengkap Bukti WLLN</h3></summary>

  <p><strong>Catatan:</strong> Merangkai subbab A dan B menjadi bukti paling ikonik dan ringkas dalam seluruh teori probabilitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis bukti formal WLLN (versi Chebyshev) tanpa satu langkah pun yang terlewat.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah 1: E[X̄_n] = μ; Langkah 2: Var(X̄_n) = σ²/n; Langkah 3: P(|X̄_n − μ| > ε) ≤ σ²/(nε²) → 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>lim_{n→∞} σ² / (n ε²) = 0 untuk setiap ε > 0 tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sembarang ε > 0; terapkan Chebyshev pada X̄_n; ambil limit n → ∞ dan gunakan teorema apit (0 ≤ P ≤ σ²/(nε²) → 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dadu adil (σ² = 35/12), P(|X̄_n − 3,5| > 0,2) ≤ (35/12)/(0,04n) ≈ 72,92/n. Pada n = 1.000 nilainya ≤ 0,0729; pada n = 10.000 nilainya ≤ 0,0073! Latihan: tulis ulang 3 baris bukti tersebut untuk proporsi koin adil (p = 0,5, σ² = 0,25).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membutuhkan tiga baris aljabar bersih.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bukti utama WLLN di seluruh buku teks S1. Sumber: Ross (2019, Bab 8); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan batas bawah 0 ≤ P(...) saat menyimpulkan limitnya sama dengan 0 (teorema apit).</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Ukuran Sampel Konservatif dari Bukti Chebyshev</h3></summary>

  <p><strong>Catatan:</strong> Mengubah bukti teoritis menjadi rumus perencanaan lapangan n ≥ σ²/(α ε²).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung n minimum untuk menjamin akurasi ±ε pada tingkat keyakinan minimal (1 − α).</p>

  <h4>Poin bahasan</h4>
  <p>Pembalikan σ²/(nε²) ≤ α menjadi n ≥ σ²/(α ε²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n_min = ⌈ σ² / (α ε²) ⌉.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan σ², margin galat ε, dan risiko gagal α; bulatkan ke bilangan bulat di atasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada taksiran panen dengan σ = 4 ton/ha, ε = 0,5 ton/ha, dan α = 0,05, diperoleh n ≥ 16/(0,05×0,25) = 1.280 petak! Latihan: hitung n minimum bila kita cukup yakin pada tingkat 90% (α = 0,10).</p>

  <h4>Batas Cakupan</h4>
  <p>Batas sangat aman karena berlaku untuk SEMUA distribusi bervarian σ² (tidak harus Normal).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 15 (panen) dan Bab 16 (banyak ulangan). Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan α = 0,95 alih-alih α = 0,05 untuk tingkat kepercayaan 95%.</p>

  </details>

  <details>
  <summary><h3>E. Kelebihan dan Kekurangan Bukti Chebyshev</h3></summary>

  <p><strong>Catatan:</strong> Menilai secara objektif mengapa bukti Chebyshev indah namun batas numeriknya terlalu longgar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi ukuran sampel Chebyshev (1.280) vs. hampiran Normal CLT (≈ 246).</p>

  <h4>Poin bahasan</h4>
  <p>Berlaku universal (bebas bentuk distribusi) namun longgar karena tidak memanfaatkan kelicinan ekor Normal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ε = 0,5, σ = 4, α = 0,05: Chebyshev butuh 1.280 sampel; CLT butuh ≈ 246 sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Chebyshev sebagai jaminan terburuk tanpa asumsi bentuk distribusi; gunakan CLT saat n cukup besar untuk efisiensi biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam survei mahal, memotong sampel dari 2.000 (Chebyshev) menjadi 384 (CLT) menghemat lebih dari 80% biaya wawancara! Latihan: hitung rasio efisiensi n_Chebyshev / n_CLT untuk α = 0,05 (≈ 5,2×).</p>

  <h4>Batas Cakupan</h4>
  <p>Menyiapkan perbandingan tajam dengan Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum membahas syarat varian berhingga di Bab 6. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira angka n = 1.280 dari Chebyshev adalah ukuran sampel minimum mutlak yang tidak bisa diperkecil lagi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Syarat varian berhingga</h2></summary>

<p><em>Konteks bab:</em> Bab 6 (<em>Syarat varian berhingga</em>) berfokus pada membahas syarat varian berhingga, distribusi ekor berat, dan gagasan pemotongan dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Mengapa Bukti Chebyshev Memerlukan σ² < ∞?</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan titik pasti tempat bukti 3 baris Bab 5 runtuh bila varian bernilai tak hingga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbedaan antara 'bukti Chebyshev butuh σ² < ∞' dan 'WLLN sendiri tetap berlaku tanpa σ² < ∞'.</p>

  <h4>Poin bahasan</h4>
  <p>Runtuhnya batas σ²/(nε²) = ∞/n = ∞; analogi jembatan sementara vs. fondasi sejati.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila Var(X_i) = ∞, maka ketaksamaan Chebyshev tidak memberi informasi apa pun (P ≤ ∞).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bedakan syarat cukup milik suatu bukti (σ² < ∞) dari syarat perlu milik teoremanya (E[|X|] < ∞).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah distribusi Pareto dengan α = 1,5 memiliki mean berhingga (μ = 3) namun varian tak berhingga (σ² = ∞). Bukti Chebyshev gagal total, tetapi LLN sendiri tetap berlaku karena E[|X|] < ∞! Latihan: cek eksistensi mean dan varian untuk distribusi t-Student dengan df = 2 (mean ada, varian ∞!).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengamatan penting bagi pemodelan data berekor berat (keuangan, bencana).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 dengan Bab 7 (LLN tanpa varian). Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan LLN tidak berlaku pada distribusi t_2 hanya karena variannya tak berhingga.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa Keberadaan Varian pada Distribusi Kontinu Ekor Berat</h3></summary>

  <p><strong>Catatan:</strong> Melatih cek cepat konvergensi integral ∫ x² f(x) dx untuk distribusi Pareto dan t-Student.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas parameter α pada distribusi Pareto agar mean dan varian berhingga.</p>

  <h4>Poin bahasan</h4>
  <p>f(x) = α / x^{α+1} untuk x ≥ 1; syarat mean α > 1; syarat varian α > 2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X] = α/(α − 1) (α > 1); Var(X) < ∞ ⇔ α > 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati pangkat penyebut pada integral ekor ∫_1^∞ x^k / x^{α+1} dx = ∫_1^∞ x^{k−α−1} dx: konvergen jika dan hanya jika α > k.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Pareto α = 1,5, integral mean konvergen (α > 1, μ = 3), tetapi integral varian divergen (α ≤ 2, σ² = ∞). Pada α = 3, keduanya berhingga (μ = 1,5, σ² = 0,75). Latihan: uji keberadaan mean dan varian untuk Pareto α = 2,5 dan α = 0,8.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar analisis ekor berat yang sangat relevan di ilmu data dan ekonomi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan panggung langsung bagi Bab 7. Sumber: Blitzstein &amp; Hwang (2019, Bab 4 &amp; 10); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira distribusi dengan nilai maksimum tak terbatas pasti memiliki varian tak berhingga (padahal Eksponensial dan Normal bervarian berhingga!).</p>

  </details>

  <details>
  <summary><h3>C. Dampak Varian Besar (walau Berhingga) pada Kecepatan Konvergensi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa sekalipun σ² < ∞, jika σ sangat besar maka n yang dibutuhkan untuk konvergensi tetap raksasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kecepatan menyempitnya rata-rata pada σ = 1 vs. σ = 100.</p>

  <h4>Poin bahasan</h4>
  <p>Proporsionalitas langsung Var(X̄_n) = σ² / n; kebutuhan n naik 10.000× bila σ naik 100×.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menjaga SE = σ/√n tetap sama, jika σ digandakan maka n harus dinaikkan 4×.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n yang diperlukan agar SD(X̄_n) ≤ 0,1 untuk beberapa nilai σ berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk σ = 1, cukup n = 100 agar SE = 0,1; untuk σ = 10, butuh n = 10.000; untuk σ = 100, butuh n = 1.000.000! Latihan: hitung n agar SE ≤ 0,5 untuk σ = 5 vs. σ = 20.</p>

  <h4>Batas Cakupan</h4>
  <p>Insight operasional penting bagi praktisi simulasi dan survei.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali Bab 5D dengan realitas anggaran penelitian. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka ukuran sampel n = 100 selalu akurat pada data ber-simpangan baku raksasa.</p>

  </details>

  <details>
  <summary><h3>D. Ide Pemotongan (Truncation) Sebagai Pengantar Bukti Umum</h3></summary>

  <p><strong>Catatan:</strong> Memberi gambaran intuitif bagaimana matematikawan membuktikan LLN ketika varian tak ada: potong sementara nilai ekstrem di atas ambang M!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami gagasan memisahkan X_i menjadi bagian terbatas X_i · I(|X_i| ≤ M) dan ekor langka.</p>

  <h4>Poin bahasan</h4>
  <p>Peubah terpotong Y_i selalu terbatas sehingga variannya selalu berhingga; kontrol peluang ekor saat M → ∞.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_i = X_i I(|X_i| ≤ M) + X_i I(|X_i| > M).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati bahwa bagian pertama dapat dibuktikan memakai Chebyshev/momen ke-4, sedangkan bagian kedua berpeluang sangat kecil bila E[|X_i|] < ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada data klaim asuransi, memotong klaim di atas M = Rp1 miliar memungkinkan kita menganalisis rata-rata 'bagian normal' dengan varian terbatas sambil memantau frekuensi klaim di atas M secara terpisah. Latihan: sebutkan mengapa teknik ini gagal bila ekor terlalu tebal sehingga mean tak ada (Cauchy).</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi tingkat tinggi tanpa pembuktian teknis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan langsung mengantar ke Bab 7 (LLN tanpa varian). Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira membuang nilai ekstrem di atas M tidak pernah mengubah nilai rata-rata batas (perlu M membesar menuju ∞!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Status Tiga Rezim Ekor Distribusi</h3></summary>

  <p><strong>Catatan:</strong> Menyimpulkan perilaku LLN di tiga kategori ekor: σ² < ∞, (μ < ∞ tetapi σ² = ∞), dan E[|X|] = ∞.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan cepat apakah LLN berlaku, bagaimana buktinya, dan seberapa stabil rata-ratanya.</p>

  <h4>Poin bahasan</h4>
  <p>Rezim 1: Normal, Binomial, Exp (WLLN Chebyshev + SLLN + CLT!). Rezim 2: t_2, Pareto(1,5) (WLLN + SLLN berlaku, CLT standar gagal!). Rezim 3: Cauchy (SLLN gagal total!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kategori ekor memisahkan berlaku tidaknya Chebyshev, LLN, dan CLT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa keberadaan E[|X|] dan Var(X) pada distribusi baru sebelum menerapkan teorema limit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada distribusi Pareto(1,5), rata-rata sampel memang konvergen ke 3 (LLN berlaku), namun lonjakan besar sesekali masih merusak bentuk lonceng Normal. Latihan: klasifikasikan distribusi t_1, t_2, dan t_5 ke dalam ketiga rezim tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 6 sebelum studi khusus Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan panggung bagi Bab 7 dan Buku 20. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap distribusi yang lulus LLN otomatis lulus CLT standar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Hukum besar tanpa varian berhingga</h2></summary>

<p><em>Konteks bab:</em> Bab 7 (<em>Hukum besar tanpa varian berhingga</em>) berfokus pada menguraikan WLLN Khinchin tanpa varian serta kegagalan dramatis pada distribusi Cauchy dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. WLLN Khinchin: Cukup Mean Berhingga E[|X|] < ∞</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan teorema kuat Khinchin (1929) yang menghapus syarat varian berhingga pada WLLN i.i.d.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan WLLN Khinchin dan menjelaskannya melalui fungsi karakteristik (tanpa Chebyshev).</p>

  <h4>Poin bahasan</h4>
  <p>Asumsi i.i.d. dengan E[|X₁|] < ∞; bukti elegan memakai ekspansi φ_X(t) = 1 + iμt + o(t).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>φ_{X̄_n}(t) = [φ_X(t/n)]^n = [1 + iμt/n + o(1/n)]^n → e^{iμt} ⇒ X̄_n →^d μ ⇒ X̄_n →^P μ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Teorema Kontinuitas Lévy (Buku 18 Bab 8B) pada φ_{X̄_n}(t) untuk melihat munculnya CF konstanta μ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk X_i ~ t-Student(df = 2) yang variannya ∞ namun mean-nya ada (μ = 0), WLLN Khinchin langsung menjamin X̄_n →^P 0! Latihan: tulis ekspansi φ_X(t/n) untuk sebarang distribusi ber-mean μ = 5.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti sangat indah yang hanya memanfaatkan eksistensi turunan pertama φ_X'(0) = iμ.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung Buku 18 Bab 8B dengan LLN. Sumber: Grimmett &amp; Stirzaker (2020, Bab 5 &amp; 7); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi karakteristik membutuhkan varian berhingga agar terdiferensialkan sekali (cukup mean berhingga!).</p>

  </details>

  <details>
  <summary><h3>B. Kegagalan Dramatis pada Distribusi Cauchy</h3></summary>

  <p><strong>Catatan:</strong> Menampilkan contoh paling terkenal ketika LLN benar-benar hancur total: rata-rata 1.000.000 variabel Cauchy sama liarnya dengan 1 variabel Cauchy!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan X̄_n ~ Cauchy(0, 1) untuk semua n menggunakan fungsi karakteristik e^{−|t|}.</p>

  <h4>Poin bahasan</h4>
  <p>Ketiadaan E[|X|] (integral divergen logaritmik); stabilitas mutlak φ_{X̄_n}(t) = e^{−|t|}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X₁, ..., X_n i.i.d. Cauchy(0, 1), maka X̄_n ~ Cauchy(0, 1) untuk setiap n ≥ 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung [φ_X(t/n)]^n = [e^{−|t|/n}]^n = e^{−|t|}; simpulkan rata-rata sampel tidak pernah menyempit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang |X̄_{1.000.000}| > 10 pada sampel satu juta angka Cauchy tetap tepat sama dengan peluang |X₁| > 10, yaitu sekitar 6,35% — tak ada perbaikan sedikit pun! Latihan: jelaskan mengapa median sampel justru tetap konvergen ke 0 pada distribusi Cauchy.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh klasik wajib dalam setiap mata kuliah probabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 18 Bab 8B ke kegagalan LLN. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengestimasi pusat distribusi Cauchy dengan merata-ratakan makin banyak data (seharusnya pakai median!).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Lonjakan Tunggal Menggagalkan Rata-rata?</h3></summary>

  <p><strong>Catatan:</strong> Memberi intuisi visual: pada ekor sangat berat, satu nilai terbesar max(X₁, ..., X_n) dapat mendominasi seluruh jumlah S_n!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kontribusi satu nilai maksimum terhadap total jumlah pada Normal vs. Cauchy.</p>

  <h4>Poin bahasan</h4>
  <p>Dominasi outlier tunggal pada ekor power-law α ≤ 1; ketidakstabilan grafik jalanan X̄_n terhadap n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Cauchy, E[|X|] = ∞ memicu lompatan vertikal mendadak pada grafik X̄_n bahkan pada n = 100.000.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan grafik X̄_n koin/Normal (mulus mendatar) dengan grafik X̄_n Cauchy (melompat liar tanpa henti).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila dalam 10.000 angka Cauchy muncul satu angka sebesar −50.000, rata-rata sampel seketika jatuh sebesar −5 poin sekaligus! Latihan: hitung dampak satu outlier bernilai 100.000 terhadap rata-rata 1.000 pengamatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan intuitif tentang kerapuhan rata-rata sampel terhadap outlier ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan apresiasi terhadap statistik robust (median) di bidang Statistika. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lompatan besar pada simulasi Cauchy hanyalah bug komputer atau kesalahan kode acak.</p>

  </details>

  <details>
  <summary><h3>D. Alternatif Tangguh: Median Sampel Tetap Konvergen!</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan jalan keluar cerah ketika rata-rata gagal: median sampel X̃_n hanya memedulikan urutan, bukan besarnya outlier!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa median sampel dari distribusi Cauchy(0, 1) tetap konvergen ke pusat 0.</p>

  <h4>Poin bahasan</h4>
  <p>Ketahanan (robustness) median; kegunaan median pada data kekayaan atau waktu respons berekor berat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Cauchy(0, 1): rata-rata X̄_n gagal konvergen, tetapi median sampel X̃_n →^{a.s.} 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan sampel dan ambil titik tengahnya; satu angka raksasa di ujung sama sekali tidak menggeser nilai tengah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sampel 5 angka Cauchy {−1, 0, 0,5, 2, 50.000}, rata-ratanya meledak ke 10.000,3 sementara mediannya tetap tenang di 0,5! Latihan: sebutkan satu data dunia nyata (misal pendapatan tahunan) di mana median jauh lebih informatif daripada rata-rata.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual statistik robust.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 14 (Statistik Urutan) dengan LLN. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai rata-rata sampel saat memodelkan fenomena berekor berat tanpa memeriksa eksistensi E[|X|].</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Batas Berlakunya Hukum Bilangan Besar</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 7 dengan satu aturan emas sederhana untuk seluruh kasus i.i.d.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan syarat wajib dan cukup E[|X₁|] < ∞ untuk SLLN beserta contoh perbatasan.</p>

  <h4>Poin bahasan</h4>
  <p>Pengecekan E[|X|] < ∞ sebelum memakai LLN.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SLLN Kolmogorov berlaku ⇔ E[|X₁|] < ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu apakah E[|X₁|] berhingga; bila tak berhingga, jangan mengharapkan X̄_n stabil di suatu titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada distribusi Pareto α = 1,2, mean ada (μ = 6) sehingga SLLN tetap berlaku; pada α = 1,0, mean tak ada sehingga SLLN gagal. Latihan: tentukan nasib SLLN pada X ~ 1/U dengan U ~ Uniform(0, 1) (gagal karena ∫_0^1 u⁻¹ du = ∞!).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup blok teori &amp; bukti (Bab 1–7) dan membuka blok kekonvergenan &amp; ketelitian (Bab 8–12).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori bagi Bab 8 (kekonvergenan rata-rata contoh). Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira E[|X|] < ∞ otomatis terpenuhi untuk semua distribusi simetris di sekitar 0 (Cauchy simetris di 0 namun E[|X|] = ∞!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kekonvergenan rata-rata contoh</h2></summary>

<p><em>Konteks bab:</em> Bab 8 (<em>Kekonvergenan rata-rata contoh</em>) berfokus pada menelaah sifat tak bias, konvergensi varian sampel, CDF empiris, dan galat baku SE dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Sifat Tak Bias (Unbiasedness) dari X̄_n</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan sifat harapan Buku 07 ke konsep statistika utama: rata-rata sampel tepat menargetkan rata-rata populasi μ untuk setiap n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan E[X̄_n] = μ dan membedakannya dari sifat asimptotik konsistensi.</p>

  <h4>Poin bahasan</h4>
  <p>Tak bias = tepat di sasaran secara rata-rata untuk n = 1, 2, ...; konsisten = menyempit ke sasaran saat n → ∞.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X̄_n] = μ untuk semua n ≥ 1 (selama μ ada).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bedakan pertanyaan 'apakah rata-rata estimatornya tepat μ?' (tak bias) dari 'apakah peluang melesetnya menuju 0?' (konsisten).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu pengamatan tunggal X₁ juga tak bias (E[X₁] = μ), tetapi sama sekali tidak konsisten karena variannya σ² tetap besar! Sebaliknya X̄_n tak bias sekaligus konsisten. Latihan: cek apakah estimator Y_n = X̄_n + 1/n tak bias atau hanya konsisten (bias 1/n → 0, konsisten!).</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan langsung menuju cabang Statistika (Pendugaan Parameter).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5B dengan sifat L² Buku 18 Bab 5B. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan sifat tak bias dengan konsistensi.</p>

  </details>

  <details>
  <summary><h3>B. Konvergensi Momen Sampel: Varian Sampel s_n² →^{a.s.} σ²</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bahwa LLN tidak hanya berlaku untuk rata-rata X̄_n, melainkan juga untuk rata-rata kuadrat (1/n)Σ X_i² dan varian sampel!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan s_n² →^{a.s.} σ² menggunakan SLLN pada X_i dan X_i² sekaligus CMT.</p>

  <h4>Poin bahasan</h4>
  <p>Dekomposisi s_n² = [n/(n−1)]·[(1/n)Σ X_i² − X̄_n²]; syarat E[X²] < ∞.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika E[X₁²] < ∞, maka s_n² →^{a.s.} σ² dan s_n →^{a.s.} σ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan SLLN ke rata-rata X_i² (→ E[X²]) dan ke X̄_n (→ μ); gabungkan dengan CMT x² dan √x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila data memiliki σ = 2 (σ² = 4), seiring n membesar s_n² pasti mendekati 4 dan s_n mendekati 2 — inilah alasan kita sah mengganti σ tak diketahui dengan s_n di dalam CLT/t-Student! Latihan: tunjukkan bahwa momen sampel ke-3 (1/n)Σ X_i³ juga konvergen a.s. ke E[X³] bila E[|X|³] < ∞.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan teoretis mengapa statistik t bekerja (Slutsky + LLN).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Buku 18 Bab 9 dengan Buku 19. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira faktor n/(n−1) mengubah limit asimptotik (n/(n−1) → 1 saat n → ∞).</p>

  </details>

  <details>
  <summary><h3>C. Konvergensi Frekuensi Empiris (Pratinjau Glivenko-Cantelli)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan perluasan menawan dari satu titik p = P(X ≤ x) ke seluruh kurva CDF empiris F̂_n(x)!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung CDF empiris F̂_n(x) dan memahami bahwa sup_x |F̂_n(x) − F(x)| →^{a.s.} 0.</p>

  <h4>Poin bahasan</h4>
  <p>F̂_n(x) = (1/n) Σ I(X_i ≤ x); teorema fundamental statistika Glivenko-Cantelli.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiap x tetap, SLLN memberi F̂_n(x) →^{a.s.} F(x); Glivenko-Cantelli memperkuatnya menjadi seragam di seluruh ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung proporsi data sampel yang ≤ x untuk membentuk kurva tangga empiris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari sampel 5 data {2, 4, 4, 7, 9}, F̂_5(4) = 3/5 = 0,60; saat n naik ke 10.000, seluruh kurva tangga F̂_n hampir berimpit sempurna dengan CDF populasi sejati F. Latihan: hitung F̂_5(1), F̂_5(6), dan F̂_5(10) untuk sampel tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Satu subbab pengayaan yang memperjelas fondasi statistika nonparametrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan jarak Kolmogorov Buku 18 Bab 16A dengan SLLN. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira konvergensi titik per titik di tiap x otomatis berarti konvergensi seragam tanpa teorema tambahan.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir Galat Rata-rata Sampel Melalui Galat Baku (SE)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan ukuran praktis penyimpangan khas X̄_n dari μ berupa SD(X̄_n) = σ / √n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung estimasi SE = s_n / √n dan menggunakannya untuk menilai kestabilan rata-rata sampel.</p>

  <h4>Poin bahasan</h4>
  <p>SE = σ / √n; perkiraan praktis SE ≈ s_n / √n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk σ = 10: n = 25 ⇒ SE = 2; n = 100 ⇒ SE = 1; n = 400 ⇒ SE = 0,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan s_n dari sampel; bagi dengan √n untuk membaca ukuran fluktuasi khas rata-rata sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika rata-rata sampel tinggi badan dari n = 100 siswa adalah 168 cm dengan s = 6 cm, maka SE = 6/10 = 0,6 cm (rata-rata sampel cukup stabil di sekitar 168 ± 1,2 cm). Latihan: hitung SE jika sampel ditambah menjadi n = 900 siswa (0,2 cm).</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan teori varian ke pelaporan ilmiah standar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan Bab 9 (pengaruh banyak pengamatan). Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan simpangan baku data s (6 cm, lebar sebaran siswa) dengan galat baku rata-rata SE (0,6 cm).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Sifat Baik Rata-rata Sampel</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 8 dengan daftar sifat unggulan X̄_n yang menjadikannya estimator paling populer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum sifat tak bias, konsisten (WLLN &amp; SLLN), L²-konvergen, dan SE = σ/√n.</p>

  <h4>Poin bahasan</h4>
  <p>Empat sifat inti: E[X̄_n] = μ; Var(X̄_n) = σ²/n; X̄_n →^{a.s./P/L²} μ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua sifat ini hanya mensyaratkan i.i.d. dan varian berhingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan empat sifat tersebut untuk mengecek apakah suatu statistik baru (misal rata-rata terpotong atau median) juga layak dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski X̄_n sangat efisien untuk Normal, pada data Cauchy ia kehilangan sifat tak bias maupun konsistensinya. Latihan: sebutkan syarat minimum agar X̄_n konsisten dalam peluang.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 sebelum fokus ke hukum akar kuadrat n di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 9 (pengaruh banyak pengamatan). Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semakin banyak data pasti menghilangkan bias sistematis alat ukur (bias alat tak pernah hilang oleh LLN!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pengaruh banyak pengamatan pada ketelitian</h2></summary>

<p><em>Konteks bab:</em> Bab 9 (<em>Pengaruh banyak pengamatan pada ketelitian</em>) berfokus pada menjelaskan hukum pengurangan galat 1/√n, imbal hasil menurun, dan batas bias sistematis dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Hukum Pengurangan Galat 1/√n (Aturan 4× Lipat)</h3></summary>

  <p><strong>Catatan:</strong> Menanamkan intuisi kuantitatif terpenting dalam desain survei dan eksperimen: memangkas galat separuh menuntut 4× lipat data!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio ukuran sampel yang dibutuhkan untuk memperkecil margin galat ε sebesar faktor k.</p>

  <h4>Poin bahasan</h4>
  <p>SE ∝ 1/√n ⇒ n ∝ 1/ε².</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memperkecil galat menjadi ε/k, jumlah pengamatan n harus dikalikan k².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kuadratkan faktor peningkatan ketelitian yang diinginkan untuk memperoleh pengali ukuran sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika survei 400 orang memberi margin galat ±5%, maka untuk memperoleh margin galat ±2,5% dibutuhkan 4 × 400 = 1.600 orang; untuk ±1% (5× lebih tajam) dibutuhkan 25 × 400 = 10.000 orang! Latihan: hitung ukuran sampel bila margin galat ingin diperkecil dari ±4% menjadi ±2%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hukum skala fundamental di seluruh sains eksperimental.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8D dan menjadi dasar Bab 16. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka menggandakan jumlah responden akan memotong margin galat tepat separuh.</p>

  </details>

  <details>
  <summary><h3>B. Imbal Hasil yang Menurun (Diminishing Returns) pada n Besar</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa menambah 100 sampel pertama jauh lebih berharga daripada menambah 100 sampel dari 10.000 ke 10.100.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan penurunan SE saat n naik dari 10→110 vs. dari 10.000→10.100.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk kurva cembung 1/√n yang sangat curam di awal lalu sangat landai di kanan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔSE ≈ −σ / (2 n^{3/2}) · Δn.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung persentase penurunan SE dari dua kenaikan ukuran sampel Δn yang sama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan σ = 10, naik dari n = 25 (SE = 2,00) ke n = 100 (SE = 1,00) memangkas galat sebesar 1,00 unit hanya dengan +75 sampel! Namun naik dari n = 10.000 (SE = 0,10) ke n = 10.075 (SE = 0,0996) hanya memangkas 0,0004 unit! Latihan: bandingkan penurunan SE dari n = 100 ke n = 200 vs. n = 400 ke n = 500.</p>

  <h4>Batas Cakupan</h4>
  <p>Dasar ekonomika ukuran sampel optimal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori probabilitas dengan efisiensi biaya penelitian. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Terus memboroskan anggaran memperbesar sampel tanpa mempertimbangkan apakah tambahan ketelitian 0,01% masih bermakna secara praktis.</p>

  </details>

  <details>
  <summary><h3>C. Ketelitian Proporsi pada Berbagai Nilai p</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan mengapa margin galat paling lebar terjadi tepat di p = 0,5 dan menyempit di dekat p = 0 atau p = 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung SE(p̂) = √[p(1 − p)/n] untuk p = 0,5, p = 0,2, dan p = 0,05.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi p(1 − p) mencapai puncak 0,25 di p = 0,5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SE_maks = 0,5 / √n (terjadi saat p = 0,5).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan p = 0,5 saat p belum diketahui sebagai patokan aman ukuran sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 1.000, jika p = 0,50 maka SE = 0,0158; jika p = 0,10 maka SE = 0,0095; jika p = 0,01 maka SE = 0,0031. Latihan: hitung rasio SE saat p = 0,50 vs. p = 0,20 pada ukuran sampel n sama (1,25×).</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup proporsi Bernoulli i.i.d.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2B dengan desain survei nyata. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan margin galat maksimum p = 0,50 tanpa sadar bahwa kejadian sangat langka memiliki SE mutlak jauh lebih kecil (meski SE relatifnya besar!).</p>

  </details>

  <details>
  <summary><h3>D. Galat Acak vs. Galat Sistematis (Bias Pengukuran)</h3></summary>

  <p><strong>Catatan:</strong> Memperingatkan batas paling keras dari LLN: memperbanyak pengamatan hanya membunuh galat acak, TIDAK PERNAH membunuh bias!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan X̄_n → μ + b (b = bias alat/survei) dari X̄_n → μ.</p>

  <h4>Poin bahasan</h4>
  <p>Misal timbangan meleset +20 gram atau survei hanya mewawancarai responden yang antusias.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MSE(X̄_n) = b² + σ²/n → b² (tidak menuju 0 bila b ≠ 0!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi sumber bias terlebih dahulu (kalibrasi alat, sampling acak) sebelum memperbesar n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila sebuah timbangan selalu membaca 0,5 kg terlalu berat (b = +0,5), menimbang benda yang sama 1.000.000 kali hanya membuat rata-ratanya sangat presisi di angka yang SALAH (m + 0,5 kg)! Latihan: hitung MSE bila b = 0,5, σ = 1, dan n = 100 vs. n = 10.000 (keduanya didominasi b² = 0,25!).</p>

  <h4>Batas Cakupan</h4>
  <p>Pelajaran etika dan kualitas data terpenting dalam riset kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar analisis Bab 18 (pengukuran berulang alat). Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Meyakini 'big data' otomatis bebas bias karena jumlah barisnya jutaan.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perhitungan Cepat Ukuran Sampel</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 9 dengan perbandingan ringkas jumlah n pada beberapa nilai target SE dan margin galat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca cepat berapa n yang dibutuhkan dari target ketelitian praktis.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel n untuk SE = 0,5; 0,2; 0,1; 0,05 pada σ = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n = (σ / SE)².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi σ dengan target SE lalu kuadratkan untuk mendapatkan ukuran sampel langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila σ = 1, target SE = 0,1 → n = 100; target SE = 0,05 → n = 400; target SE = 0,02 → n = 2.500. Latihan: hitung n untuk target SE = 0,25 ketika σ = 3 (hasil 144).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 sebelum tafsiran filosofis/praktis Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 16 (menaksir banyak ulangan yang perlu). Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan (σ / SE) sehingga ukuran sampel terlalu kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tafsiran hukum besar</h2></summary>

<p><em>Konteks bab:</em> Bab 10 (<em>Tafsiran hukum besar</em>) berfokus pada menafsirkan LLN bagi definisi peluang frekuentis, bisnis asuransi, dan hal di luar jangkauannya dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Tafsiran Frekuentis Peluang Melalui LLN</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan kembali definisi peluang sebagai frekuensi jangka panjang dengan bukti matematis SLLN.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rasio kemunculan peristiwa A dalam n ulangan independen konvergen ke P(A).</p>

  <h4>Poin bahasan</h4>
  <p>Indikator I_i = I(A terjadi di percobaan ke-i); penerapan SLLN pada I_i.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>N_n(A) / n = (1/n) Σ_{i=1}^n I_i →^{a.s.} E[I_1] = P(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan setiap peristiwa berpeluang p menjadi peubah indikator 0/1 lalu terapkan SLLN.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluang jumlah dua dadu sama dengan 7 adalah 6/36 = 1/6 ≈ 0,1667; SLLN membuktikan secara tegas bahwa proporsi keluarnya jumlah 7 dalam jutaan lemparan akan benar-benar menetap di 1/6. Latihan: tuliskan tafsiran frekuentis untuk peluang tepat 2 Angka dalam 3 lempar koin adil (3/8).</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan definisi aksiomatik Kolmogorov dengan pengamatan laboratorium nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 01 (aksioma peluang) dengan Buku 19. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi relatif 50% pada n = 10 membuktikan peluang sejati tepat 0,50.</p>

  </details>

  <details>
  <summary><h3>B. Menjelaskan Stabilitas Pendapatan Bisnis dan Asuransi</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan rumus LLN menjadi alasan ekonomis mengapa portofolio besar lebih aman daripada taruhan tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bagaimana koefisien variasi rata-rata CV(X̄_n) = CV(X) / √n menyusut saat bisnis diperluas.</p>

  <h4>Poin bahasan</h4>
  <p>Risiko relatif menyusut sebesar 1/√n ketika unit independen digabung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CV(X̄_n) = (σ / √n) / μ = CV(X) / √n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan CV satu proyek tunggal dengan CV rata-rata 100 proyek independen sejenis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu gerai ritel memiliki laba rata-rata Rp50 juta/bulan dengan SD Rp25 juta (CV = 50% — sangat berisiko). Jaringan 25 gerai independen memiliki rata-rata laba per gerai Rp50 juta dengan SD Rp5 juta (CV hanya 10%!). Latihan: hitung berapa gerai independen agar CV turun menjadi 5% (100 gerai).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi independensi antar unit (mengabaikan resesi ekonomi serentak).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 07 Bab 16 dan Buku 08 Bab 15 dengan tafsiran LLN. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan korelasi sistemik antar gerai/polis saat memproyeksikan penurunan risiko.</p>

  </details>

  <details>
  <summary><h3>C. Keterkaitan LLN dengan Taksiran Rata-rata Hidup dan Aktuaria</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa tabel harapan hidup sangat akurat untuk populasi jutaan orang namun tidak bisa meramal umur satu individu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan prediksi agregat populasi (stabil oleh LLN) dari prediksi satu individu (tetap acak penuh).</p>

  <h4>Poin bahasan</h4>
  <p>Variabilitas individual σ tetap sama besar meski n membesar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>LLN hanya meredam fluktuasi rata-rata X̄_n, tidak meredam fluktuasi satu orang X_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jelaskan apakah angka ramalan ditujukan untuk rata-rata kelompok besar atau satu kasus perorangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengetahui harapan hidup rata-rata kelompok tertentu adalah 74 tahun memungkinkan dana pensiun menghitung anggaran jutaan peserta dengan presisi sangat tinggi, tetapi tidak berarti satu peserta tertentu pasti hidup tepat 74 tahun. Latihan: jelaskan fenomena serupa pada klaim garansi produk elektronik.</p>

  <h4>Batas Cakupan</h4>
  <p>Literasi risiko untuk pengambil kebijakan dan masyarakat umum.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas kembali makna E[X] Buku 07 Bab 5B. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai ramalan aktuaria 'gagal' hanya karena satu individu menyimpang jauh dari rata-rata.</p>

  </details>

  <details>
  <summary><h3>D. Apa yang Tidak Dijanjikan oleh Hukum Bilangan Besar?</h3></summary>

  <p><strong>Catatan:</strong> Membatasi ekspektasi berlebihan dengan mendaftar tiga hal yang berada di luar jangkauan LLN.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan apa yang dijamin LLN (rata-rata → μ) dari yang tidak dijamin (jumlah absolut, bentuk distribusi, penghapusan bias).</p>

  <h4>Poin bahasan</h4>
  <p>1. |S_n − nμ| tidak menuju 0 (justru membesar ~√n!); 2. tidak menyebut bentuk kurva galat (tugas CLT); 3. tidak menghapus bias sistematis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SD(S_n − nμ) = √n · σ → ∞ saat n → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu apakah sebuah klaim sedang membicarakan rata-rata (S_n/n) atau jumlah total absolut (S_n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam 100 lemparan koin, SD jumlah Angka adalah 5; dalam 10.000 lemparan, SD jumlah Angka justru membesar 10× menjadi 50 — sementara proporsinya menyusut dari 0,05 menjadi 0,005! Latihan: hitung SD jumlah dan SD proporsi untuk n = 1.000.000 lemparan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan salah tafsir paling umum terhadap LLN.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan daftar kesalahan umum Bab 12 dan transisi CLT Buku 20. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semakin banyak melempar koin maka selisih absolut |Angka − Gambar| pasti makin dekat ke nol.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Bahasa Sederhana Hukum Bilangan Besar</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 10 dengan satu kalimat tafsiran yang jernih dan bebas ambiguitas matematis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyampaikan makna LLN kepada pembaca non-teknis tanpa kehilangan ketepatan ilmiah.</p>

  <h4>Poin bahasan</h4>
  <p>Kalimat baku: 'Pada percobaan independen berulang yang memiliki rata-rata sejati, proporsi dan rata-rata sampel cenderung menempel makin rapat pada nilai sejatinya seiring bertambahnya pengamatan.'</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ciri wajib kalimat: sebut 'independen', 'rata-rata/proporsi', dan 'cenderung makin dekat' (bukan 'pasti tepat').</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap kalimat penjelasan populer terhadap tiga ciri wajib di atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kalimat 'jika saya sudah kalah 10 kali, pasti sebentar lagi menang' salah besar; kalimat yang benar adalah 'pengaruh 10 kekalahan awal itu akan makin terencerkan jika ribuan percobaan independen berikutnya berlangsung normal'. Latihan: koreksi dua kalimat populer yang keliru tentang hukum rata-rata.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup Bab 10 sebelum tabel perbandingan Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 11–12. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan LLN menjadi 'semua kejadian pasti kembali seimbang dalam waktu dekat'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel perbandingan dua hukum</h2></summary>

<p><em>Konteks bab:</em> Bab 11 (<em>Tabel perbandingan dua hukum</em>) berfokus pada merangkum perbandingan WLLN vs. SLLN, syarat momen, penghematan sampel, dan daftar periksa dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Tabel Perbandingan Komprehensif WLLN vs. SLLN</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan seluruh atribut penting Hukum Lemah dan Hukum Kuat dalam satu tabel acuan bersih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan simbol, kuantor, syarat cukup, syarat perlu, bukti standar, dan implikasi antara WLLN dan SLLN.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom: Aspek, Hukum Lemah (WLLN), Hukum Kuat (SLLN).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>WLLN: lim P(|X̄_n − μ|>ε)=0; SLLN: P(lim X̄_n=μ)=1; SLLN ⇒ WLLN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini untuk menjawab cepat soal perbandingan teoretis maupun konseptual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk alat bukti S1, WLLN cukup memakai Chebyshev (3 baris, butuh σ² < ∞), sedangkan SLLN memakai momen keempat + Borel-Cantelli (butuh E[X⁴] < ∞) atau pemotongan Kolmogorov (cukup E[|X|] < ∞). Latihan: sebutkan satu kondisi i.i.d. di mana WLLN berlaku namun SLLN gagal (Bab 4D).</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkuman referensi dari Bab 2–7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan saku utama seluruh Buku 19. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar posisi kuantor 'lim' dan 'P' di antara kedua baris tabel.</p>

  </details>

  <details>
  <summary><h3>B. Tabel Perbandingan Syarat Momen dan Alat Bukti</h3></summary>

  <p><strong>Catatan:</strong> Merangkum empat kombinasi syarat momen (E[|X|], σ², E[X⁴], tanpa E[|X|]) beserta metode buktinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan metode pembuktian paling sederhana yang cocok untuk distribusi tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>E[X⁴] < ∞ (momen ke-4 + Borel-Cantelli); σ² < ∞ (Chebyshev); E[|X|] < ∞ (Khinchin CF / Kolmogorov); E[|X|] = ∞ (gagal SLLN).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin tinggi momen yang tersedia, semakin sederhana bukti yang dapat dipakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa momen tertinggi yang mudah dihitung dari distribusi di soal sebelum memilih jalur pembuktian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk distribusi terbatas seperti Bernoulli atau Uniform(0, 1), semua momen ada sehingga baik Chebyshev maupun momen ke-4 bekerja mulus. Untuk t-Student(df = 2), hanya E[|X|] < ∞ yang ada sehingga wajib memakai Khinchin/Kolmogorov. Latihan: pilih alat bukti terpendek untuk membuktikan WLLN pada Eksponensial(λ).</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan metode bukti.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5–7. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai bukti momen keempat pada distribusi t_3 yang momen keempatnya tidak berhingga.</p>

  </details>

  <details>
  <summary><h3>C. Tabel Perbandingan Laju Penurunan Ukuran Sampel</h3></summary>

  <p><strong>Catatan:</strong> Menghimpun angka batas Chebyshev vs. Normal (CLT) untuk berbagai kombinasi ε dan α.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara langsung biaya ukuran sampel n_Chebyshev vs. n_CLT.</p>

  <h4>Poin bahasan</h4>
  <p>Kolom: α (10%, 5%, 1%), pengali Chebyshev (1/α), pengali CLT (z_{α/2}²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penghematan n_Cheb / n_CLT: pada α = 10% (10 vs. 2,71 ≈ 3,7×); α = 5% (20 vs. 3,84 ≈ 5,2×); α = 1% (100 vs. 6,63 ≈ 15,1×).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor pengali tersebut untuk memperkirakan seberapa besar penghematan sampel bila distribusi cukup dekat dengan Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada α = 1%, batas Chebyshev menuntut 15× lebih banyak data dibanding CLT karena ekor Normal meluruh sangat cepat e^{−z²/2}! Latihan: hitung rasio penghematan n_Cheb / n_CLT untuk α = 0,05 ketika σ = 2 dan ε = 0,4.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan perbandingan langsung menuju Buku 20 (CLT).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 5E dan Bab 16. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas Chebyshev dan CLT memiliki rasio pengali tetap 5× untuk semua nilai α.</p>

  </details>

  <details>
  <summary><h3>D. Tabel Kasus Khusus Distribusi Populer</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan status LLN dan rumus batas Chebyshev untuk lima distribusi paling sering dipakai (Bernoulli, Poisson, Exp, Uniform, Cauchy).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengakses μ, σ², dan status WLLN/SLLN kelima distribusi dalam satu pandangan.</p>

  <h4>Poin bahasan</h4>
  <p>Bernoulli(p), Poisson(λ), Eksponensial(λ), Uniform(a, b), dan Cauchy(0, 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat distribusi pertama lulus WLLN &amp; SLLN penuh; Cauchy gagal total pada keduanya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keberadaan μ dan σ² dari baris distribusi sebelum menghitung batas ukuran sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk Poisson(λ), μ = λ dan σ² = λ, sehingga batas Chebyshev menjadi P(|X̄_n − λ| > ε) ≤ λ/(nε²). Latihan: tuliskan batas Chebyshev khusus untuk Uniform(0, 10) (σ² = 100/12 ≈ 8,33).</p>

  <h4>Batas Cakupan</h4>
  <p>Referensi cepat untuk latihan Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 07–13 dengan Buku 19. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus σ² = 1/λ alih-alih 1/λ² pada Eksponensial(λ) (terbalik dengan mean!).</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Penerapan LLN di Soal Nyata</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan 4 cek cepat sebelum menyimpulkan rata-rata sampel akan mendekati μ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi asumsi i.i.d., eksistensi E[|X|], ketiadaan bias alat, dan apakah target adalah rata-rata bukan jumlah.</p>

  <h4>Poin bahasan</h4>
  <p>Empat cek: (1) bebas &amp; identik; (2) E[|X|] < ∞; (3) bebas bias sistematis; (4) target = X̄_n (bukan S_n).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan satu saja dari keempat cek dapat membuat kesimpulan LLN meleset jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca ulang keempat cek pada setiap soal cerita di Bab 15 dan Bab 18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada data pengamatan hujan harian berurutan, cek (1) perlu dicermati karena musim dan hari berurutan tidak sepenuhnya bebas. Latihan: gunakan 4 cek untuk mengevaluasi rencana pengambilan sampel 500 ulasan bintang di situs belanja daring.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 tepat sebelum daftar kesalahan umum Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pengaman sebelum Bab 12–16. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan 'pasti berlaku LLN karena n = 1.000' tanpa memeriksa bias dan ketergantungan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum hukum besar</h2></summary>

<p><em>Konteks bab:</em> Bab 12 (<em>Kesalahan umum hukum besar</em>) berfokus pada mencegah kesalahan klasik seperti kesalahan penjudi, bias data besar, dan Cauchy dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Jebakan Kesalahan Penjudi (Gambler's Fallacy)</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan keyakinan salah bahwa koin atau dadu punya 'memori' untuk membalas rentetan hasil sebelumnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membantah klaim 'sudah 7 kali merah, berikutnya pasti hitam' memakai sifat independensi dan pengenceran LLN.</p>

  <h4>Poin bahasan</h4>
  <p>Distingsi tegas antara independensi satu percobaan ke percobaan berikutnya vs. rasio jangka panjang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(A_{n+1} | A_1, ..., A_n) = P(A_{n+1}) tetap sama persis pada percobaan i.i.d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan selalu bagaimana penyimpangan awal +7 dinetralkan oleh pembagian n yang makin besar, bukan oleh pembalikan peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada rolet Eropa adil (merah 18/37), setelah 10 kali merah berturut-turut, peluang hitam pada putaran ke-11 tetap tepat 18/37 ≈ 48,65% — sama sekali tidak naik! Latihan: hitung rasio total merah jika setelah 10 merah awal terjadi 1.000 putaran normal (~486 merah → 496/1010 ≈ 49,1%).</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan utama literasi probabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 1C dan Buku 06. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira LLN memaksa hasil jangka pendek segera berbalik arah menyeimbangkan diri.</p>

  </details>

  <details>
  <summary><h3>B. Mengira Selisih Absolut |S_n − nμ| Mengecil ke Nol</h3></summary>

  <p><strong>Catatan:</strong> Mengoreksi kebingungan paling umum antara jumlah total S_n dan rata-rata sampel S_n/n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan laju pertumbuhan SD(S_n − nμ) = σ√n (tumbuh!) vs. SD(S_n/n − μ) = σ/√n (menyusut!).</p>

  <h4>Poin bahasan</h4>
  <p>S_n/n → μ sementara S_n − nμ justru berfluktuasi makin lebar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Var(S_n − nμ) = n σ² → ∞, sedangkan Var(S_n/n − μ) = σ² / n → 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali membaca soal tentang penyimpangan, periksa apakah yang ditanya selisih rata-rata (dibagi n) atau selisih jumlah total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lempar koin adil, selisih |Angka − Gambar| biasanya sekitar √n: untuk n = 100 sekitar 10, untuk n = 10.000 sekitar 100! Jadi selisih absolut justru makin BESAR sementara persentasenya (10/100 = 10% vs. 100/10.000 = 1%) makin KECIL. Latihan: hitung SD selisih |Angka − n/2| untuk n = 400 vs. n = 40.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Titik pembeda paling penting antara LLN dan gerak acak (random walk).</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 10D. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dalam 10.000 lemparan koin selisih jumlah Angka dan Gambar hampir pasti ≤ 2.</p>

  </details>

  <details>
  <summary><h3>C. Menganggap LLN Menghapus Bias Pengukuran atau Sampel</h3></summary>

  <p><strong>Catatan:</strong> Memperingatkan bahaya 'presisi tinggi pada angka yang salah' akibat sampel tak representatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung MSE akhir = b² + σ²/n dan menunjukkan suku bias b² tak pernah turun saat n membesar.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh timbangan tak terkalibrasi dan survei online sukarela.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat n → ∞, X̄_n → μ + b (bukan μ!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu perbaiki sumber bias desain pengumpulan data sebelum menambah anggaran ukuran sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada survei pemilu terkenal tahun 1936 (Literary Digest), sampel 2,4 juta orang tetap gagal total karena bias daftar responden! Menambah ukuran sampel hanya memperkokoh kesalahan. Latihan: hitung MSE bila b = 2, σ = 4, dan n = 100 vs. n = 10.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan fundamental statistika dan ilmu data.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 9D. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 'n = 1 juta pasti benar' meskipun data diambil dari populasi yang salah.</p>

  </details>

  <details>
  <summary><h3>D. Menerapkan LLN pada Distribusi Tanpa Mean (Cauchy)</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan bahwa asumsi E[|X|] < ∞ tidak boleh dilewati pada data berekor sangat berat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ciri kegagalan LLN ketika rata-rata terus melompat tak menentu saat simulasi diperpanjang.</p>

  <h4>Poin bahasan</h4>
  <p>Uji visual grafik X̄_n vs. n; rujukan ulang stabilitas Cauchy.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa E[|X|] < ∞, tidak ada konstanta c sehingga X̄_n →^{a.s.} c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan median atau rata-rata terpotong (trimmed mean) jika data menunjukkan outlier ekstrem tak terkendali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika seorang analis mencoba menghitung rata-rata sampel dari 10.000 rasio Z₁/Z₂ (dua Normal baku bebas → Cauchy!), hasilnya tidak akan pernah stabil di 0. Latihan: jelaskan mengapa rasio dua Normal baku independen gagal memenuhi LLN.</p>

  <h4>Batas Cakupan</h4>
  <p>Menegaskan ulang Bab 7B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 6–7. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Terus memperbesar simulasi Cauchy sambil mengira 'mungkin baru stabil di n = 100 juta'.</p>

  </details>

  <details>
  <summary><h3>E. Salah Memakai Hukum Bilangan Besar untuk Sampel Kecil</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa LLN adalah teorema asimptotik (n → ∞), bukan jaminan bahwa n = 15 sudah cukup stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung SE = σ/√n pada sampel kecil untuk menunjukkan betapa lebarnya fluktuasi aktual.</p>

  <h4>Poin bahasan</h4>
  <p>Kesalahan 'law of small numbers' (Tversky &amp; Kahneman); fluktuasi besar di klinik/sekolah kecil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada n kecil, SE = σ/√n masih sangat besar dibanding σ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung SE = σ/√n sebelum menarik kesimpulan dari sampel n < 30.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah desa kecil dengan 50 penduduk jauh lebih mudah mencatat persentase kelahiran bayi laki-laki 64% dibanding kota besar 500.000 penduduk (di mana SE ≈ 0,07% saja!). Latihan: bandingkan SE proporsi 0,5 pada desa n = 50 vs. kota n = 50.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 tepat sebelum latihan Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 (Paradoks) dengan LLN. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sampel n = 10 dari sebuah mesin sudah pasti mencerminkan rata-rata sejati jangka panjangnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan rata-rata contoh</h2></summary>

<p><em>Konteks bab:</em> Bab 13 (<em>Latihan rata-rata contoh</em>) berfokus pada melatih perhitungan SE, batas Chebyshev, korelasi seragam, dan konvergensi momen sampel dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Latihan Menghitung E[X̄_n], Var(X̄_n), dan SD(X̄_n)</h3></summary>

  <p><strong>Catatan:</strong> Melatih otomatisasi ketiga rumus dasar rata-rata sampel untuk berbagai distribusi (Diskrit dan Kontinu).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pusat dan lebar sebaran X̄_n untuk n = 16, 100, dan 400.</p>

  <h4>Poin bahasan</h4>
  <p>E[X̄_n] = μ; Var(X̄_n) = σ²/n; SD(X̄_n) = σ/√n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan σ² asli satu pengamatan lalu bagi dengan n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung μ dan σ² dari satu peubah terlebih dahulu; kemudian skalakan ke ukuran sampel n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk X_i ~ Eksponensial(0,5) (μ = 2, σ² = 4, σ = 2): pada n = 16, E = 2, Var = 0,25, SD = 0,5; pada n = 100, E = 2, Var = 0,04, SD = 0,2; pada n = 400, SD = 0,1. Latihan mandiri: ulangi untuk X_i ~ Poisson(9) pada n = 9 dan n = 81.</p>

  <h4>Batas Cakupan</h4>
  <p>Dasar perhitungan seluruh soal LLN dan CLT.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5B dan Bab 8D. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi simpangan baku σ dengan n alih-alih √n.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Batas Peluang Chebyshev untuk X̄_n</h3></summary>

  <p><strong>Catatan:</strong> Mengasah penerapan P(|X̄_n − μ| > ε) ≤ σ²/(nε²) pada beberapa variasi nilai ε.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas atas peluang meleset dan batas bawah peluang akurat P(|X̄_n − μ| ≤ ε).</p>

  <h4>Poin bahasan</h4>
  <p>Batas bawah: P(|X̄_n − μ| ≤ ε) ≥ 1 − σ²/(nε²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu periksa bahwa 0 ≤ batas ≤ 1 (bila σ²/(nε²) > 1, batas menjadi tidak informatif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan σ², n, dan ε²; hitung pecahan; kurangkan dari 1 bila soal menanyakan peluang berada di dalam pita.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk X_i ber-mean 50 dan SD 10 (σ² = 100) dengan n = 250, peluang P(48 ≤ X̄_{250} ≤ 52) (ε = 2) memenuhi ≥ 1 − 100/(250×4) = 1 − 0,10 = 0,90 (minimal 90%!). Latihan mandiri: hitung batas bawah untuk pita [49; 51] bila n = 1.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan standar WLLN kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5C. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan dari 1 saat soal menanyakan 'minimal peluang berada DI DALAM selang'.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Pembuktian Konsistensi Rata-rata Tak Homogen</h3></summary>

  <p><strong>Catatan:</strong> Melatih perluasan WLLN ketika tiap pengamatan memiliki varian berbeda σ_i².</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan X̄_n →^P μ memakai Chebyshev saat Var(X_i) = σ_i² ≤ M.</p>

  <h4>Poin bahasan</h4>
  <p>Var(X̄_n) = (1/n²) Σ_{i=1}^n σ_i² ≤ M/n → 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cukup tunjukkan (1/n²) Σ σ_i² → 0 (bahkan boleh σ_i² tumbuh lambat seperti √i!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan seluruh varian σ_i²; bagi dengan n²; uji limit n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: bila X_i bebas ber-mean μ dan Var(X_i) = i, maka Var(X̄_n) = [n(n+1)/2] / n² ≈ 1/2 (TIDAK menuju 0 ⇒ WLLN Chebyshev gagal!). Namun bila Var(X_i) = √i, maka Var(X̄_n) ~ n^{3/2}/n² = n^{−1/2} → 0 (WLLN tetap berlaku!). Latihan mandiri: uji kasus Var(X_i) = i^{0,8}.</p>

  <h4>Batas Cakupan</h4>
  <p>Melatih pemahaman inti syarat penyusutan varian.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji kembali Bab 2D dan Bab 5B. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap barisan bebas ber-mean sama otomatis memenuhi WLLN meskipun variannya tumbuh sebesar n².</p>

  </details>

  <details>
  <summary><h3>D. Latihan Rata-rata dengan Korelasi Seragam</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan dengan angka mengapa korelasi konstan ρ > 0 di antara semua pasangan membuat LLN gagal!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Var(X̄_n) saat Cov(X_i, X_j) = ρ σ² untuk semua i ≠ j.</p>

  <h4>Poin bahasan</h4>
  <p>Var(X̄_n) = (σ²/n) + ((n−1)/n) ρ σ² → ρ σ² > 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat ρ > 0 tetap, rata-rata sampel tidak pernah menyempit menjadi satu titik!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan n suku varian dan n(n−1) suku kovariansi; bagi dengan n²; ambil limit n → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: bila σ² = 4 dan setiap pasangan memiliki korelasi ρ = 0,25, maka Var(X̄_n) → 0,25 × 4 = 1,0 (bukan 0!) sebesar apa pun ukuran sampel n! Latihan mandiri: hitung limit SD(X̄_n) bila σ = 10 dan ρ = 0,04 (SD → 2,0 selamanya!).</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat penting bagi analisis risiko sistemik dan keuangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 08 Bab 11D dengan kegagalan LLN. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira korelasi kecil ρ = 0,04 akan menghilang saat n = 10.000 (justru mendominasi penuh!).</p>

  </details>

  <details>
  <summary><h3>E. Latihan Konvergensi Varian dan Momen Sampel</h3></summary>

  <p><strong>Catatan:</strong> Mengasah aplikasi SLLN pada rata-rata fungsi g(X_i) seperti X_i² dan e^{−X_i}.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan limit hampir pasti dari (1/n) Σ g(X_i) untuk X_i i.i.d. dari distribusi dikenal.</p>

  <h4>Poin bahasan</h4>
  <p>Jika E[|g(X_1)|] < ∞, maka (1/n) Σ g(X_i) →^{a.s.} E[g(X_1)].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi langsung E[g(X_1)] sebagai limit hampir pasti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa integrabilitas E[|g(X_1)|] < ∞ lalu hitung nilai harapan g(X_1) memakai rumus distribusi yang diberikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk X_i ~ Uniform(0, 1) i.i.d., (1/n) Σ X_i³ →^{a.s.} ∫_0^1 x³ dx = 1/4 = 0,25. Latihan mandiri: tentukan limit hampir pasti (1/n) Σ e^{−X_i} untuk X_i ~ Eksponensial(1) (hasil ∫_0^∞ e^{−2x} dx = 0,5).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 dan membuka latihan banyak ulangan Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3C dan Bab 8B. Sumber: Durrett (2019, Bab 2); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi E[|g(X_1)|] < ∞ sebelum menulis limit hampir pasti.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan banyak ulangan</h2></summary>

<p><em>Konteks bab:</em> Bab 14 (<em>Latihan banyak ulangan</em>) berfokus pada mengasah penentuan jumlah ulangan n untuk proporsi, penghematan p kecil, dan momen ke-4 dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Latihan Menentukan n Lempar Koin (Chebyshev)</h3></summary>

  <p><strong>Catatan:</strong> Melatih perhitungan ukuran sampel n pada kasus proporsi Bernoulli paling klasik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung n minimum untuk P(|p̂_n − p| ≤ ε) ≥ 1 − α tanpa mengetahui nilai p.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus aman: n ≥ 1 / (4 α ε²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ε = 0,04 dan α = 0,05: n ≥ 1 / (4 × 0,05 × 0,0016) = 3.125.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan batas terburuk σ² = p(1−p) ≤ 0,25; hitung dan bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: bila diinginkan |p̂_n − p| ≤ 0,05 dengan keyakinan ≥ 90% (α = 0,10), cukup n ≥ 1/(4×0,10×0,0025) = 1.000 lemparan. Latihan mandiri: hitung ulang bila diinginkan keyakinan ≥ 99% (α = 0,01 → 10.000 lemparan).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan aman bebas asumsi Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2B dan Bab 5D. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan 0,5 sebagai p(1−p) alih-alih 0,25.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Menghitung Penghematan Jika p Diketahui Dekat 0</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa jika kita yakin p ≤ 0,1, ukuran sampel Chebyshev dapat dipangkas lebih dari separuh!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan n minimum untuk batas p(1−p) ≤ 0,25 vs. p(1−p) ≤ 0,09.</p>

  <h4>Poin bahasan</h4>
  <p>0,09 / 0,25 = 0,36 (hemat 64% sampel!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ε = 0,02, α = 0,05, p ≤ 0,1: n ≥ 0,09 / (0,05 × 0,0004) = 4.500 (vs. 12.500 tanpa info p!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan informasi batas atas p untuk memperkecil σ² = p(1−p) secara sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada audit tingkat cacat yang diketahui tidak melebihi 10%, kita memangkas kebutuhan sampel dari 12.500 menjadi 4.500 saja! Latihan mandiri: hitung penghematan jika p diketahui tidak melebihi 5% (p(1−p) ≤ 0,0475).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis efisiensi desain survei.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9C dengan Bab 14A. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira p ≤ 0,1 berarti σ² = 0,1 (lupa mengalikan dengan 1 − p = 0,9).</p>

  </details>

  <details>
  <summary><h3>C. Latihan Memperbanyak Ulangan untuk Memangkas SE</h3></summary>

  <p><strong>Catatan:</strong> Melatih refleks aturan kuadrat: target SE turun menjadi SE/k membutuhkan k²·n pengamatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan tambahan sampel Δn = (k² − 1)n yang harus diambil untuk meningkatkan ketelitian.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan 'total n baru' vs. 'tambahan Δn yang masih harus dikumpulkan'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Δn = n_baru − n_lama = (k² − 1) n_lama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n_baru = k² · n_lama; jangan lupa kurangkan n_lama bila soal menanyakan tambahan pengamatan!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: tim sudah mengukur n = 50 kali dan ingin memangkas SE menjadi sepertiganya (k = 3). Total yang dibutuhkan adalah 9 × 50 = 450, sehingga TAMBAHAN ulangan yang perlu dilakukan adalah 450 − 50 = 400 kali! Latihan mandiri: hitung tambahan ulangan bila tim ingin memangkas SE separuh dari n = 120.</p>

  <h4>Batas Cakupan</h4>
  <p>Menghindari jebakan kalimat soal cerita.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9A. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab 450 sebagai tambahan ulangan padahal 50 sampel pertama sudah selesai dikumpulkan.</p>

  </details>

  <details>
  <summary><h3>D. Latihan Ulangan dengan Pengukuran Ganda Tidak Sempurna</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa bila galat acak ber-SD σ, merata-ratakan k bacaan menurunkan SD menjadi σ/√k.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang bacaan rata-rata meleset > δ pada k = 4, 16, dan 64 pengukuran ulang.</p>

  <h4>Poin bahasan</h4>
  <p>Chebyshev: P(|X̄_k − μ| > δ) ≤ σ² / (k δ²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: σ = 0,8, δ = 0,4 ⇒ batas = 4 / k.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi 4/k untuk k = 16 (≤ 0,25) dan k = 64 (≤ 0,0625).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: jika alat ukur memiliki σ = 0,8 mm, 1 kali ukur bisa sering meleset > 0,4 mm; namun merata-ratakan 64 kali ukur menekan batas atas peluang meleset > 0,4 mm menjadi paling besar 6,25%! Latihan mandiri: berapa k minimum agar batas tersebut ≤ 0,05 (k = 80)?</p>

  <h4>Batas Cakupan</h4>
  <p>Persiapan langsung untuk kajian kasus alat ukur Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5D dengan aplikasi metrologi. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira merata-ratakan 64 kali ukur menghilangkan galat kalibrasi tetap pada alat.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Perbandingan Batas Chebyshev vs. Momen Keempat</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan betapa jauh lebih ketatnya batas momen keempat dibanding Chebyshev pada ekor yang ringan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan σ²/(nε²) terhadap E[(X̄_n − μ)^4]/ε⁴ untuk koin simetris ±1.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk koin ±1: Chebyshev = 1/(nε²); momen ke-4 ≤ 3/(n² ε⁴).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Momen ke-4 menang begitu n > 3 / ε².</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua batas untuk n = 100 dan ε = 0,3 lalu bandingkan angkanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada n = 100, ε = 0,3: Chebyshev memberi 1/(100×0,09) ≈ 0,1111 (11,1%), sedangkan momen ke-4 memberi 3/(10.000×0,0081) ≈ 0,0370 (3,7% — 3× lebih tajam!). Latihan mandiri: hitung kedua batas untuk n = 400 dan ε = 0,2.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum soal cerita penaksiran panen Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 3B dan Bab 5C. Sumber: Durrett (2019, Bab 2); Grimmett &amp; Stirzaker (2020, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas momen keempat selalu lebih ketat bahkan untuk n sangat kecil seperti n = 2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita penaksiran panen</h2></summary>

<p><em>Konteks bab:</em> Bab 15 (<em>Soal cerita penaksiran panen</em>) berfokus pada menerapkan batas Chebyshev dan peringatan korelasi kluster pada survei penaksiran panen dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Merumuskan Masalah Penaksiran Rata-rata Panen per Hektare</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan data survei pertanian menjadi model rata-rata sampel X̄_n dengan batas Chebyshev.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi μ (rata-rata sejati tak diketahui), σ (taksiran variabilitas antar-petak), ε (toleransi), dan α (risiko gagal).</p>

  <h4>Poin bahasan</h4>
  <p>Variabilitas antar petak σ = 4 ton/ha; toleransi ε = 0,5 ton/ha; target keyakinan 95% (α = 0,05).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(|X̄_n − μ| ≤ 0,5) ≥ 0,95.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ekstrak ketiga parameter lapangan (σ, ε, α); pilih apakah memakai batas aman Chebyshev atau pendekatan sampel besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: koperasi tani ingin menaksir rata-rata panen padi di 500 desa tanpa memanen seluruh lahan lebih dulu; dengan sampel petak acak yang memenuhi i.i.d., LLN menjamin rata-rata sampel makin dekat dengan rata-rata sejati. Latihan: identifikasi potensi bias bila koperasi hanya mengambil sampel dari petak di pinggir jalan raya.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintetis edukasional bidang pertanian.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 1B, Bab 5D, dan Bab 9D. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bias lokasi sampel pinggir jalan saat merumuskan model i.i.d.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Ukuran Sampel Aman dengan Chebyshev</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan batas bebas distribusi Chebyshev untuk menjamin ketelitian panen tanpa mengasumsikan bentuk sebaran Normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung n_min = 1.280 petak dan mengecek pengaruh perubahan ε menjadi 1,0 ton/ha.</p>

  <h4>Poin bahasan</h4>
  <p>n_min = σ² / (α ε²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ε = 0,5 ⇒ n ≥ 16/(0,05×0,25) = 1.280; ε = 1,0 ⇒ n ≥ 16/(0,05×1) = 320.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan data lapangan ke rumus; bandingkan biaya survei untuk dua tingkat toleransi berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melonggarkan toleransi dari ±0,5 ton/ha ke ±1,0 ton/ha langsung memangkas jumlah petak yang harus disurvei dari 1.280 menjadi 320 petak (hemat 75% biaya survei!). Latihan: hitung n_min jika toleransi ±0,5 ton/ha tetapi tingkat keyakinan diturunkan menjadi 90% (α = 0,10 → 640 petak).</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 5D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori ketaksamaan dengan penghematan anggaran lapangan. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan biaya turun hanya 50% ketika toleransi digandakan (nyatanya turun 75% karena faktor ε²!).</p>

  </details>

  <details>
  <summary><h3>C. Mengevaluasi Risiko Jika Hanya Mampu Mengambil 200 Petak</h3></summary>

  <p><strong>Catatan:</strong> Menjawab pertanyaan balik dari manajer proyek: 'anggaran kami hanya cukup untuk n = 200 petak; seberapa besar jaminannya?'</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas keyakinan Chebyshev dan margin galat ε pada n = 200.</p>

  <h4>Poin bahasan</h4>
  <p>P(|X̄_{200} − μ| ≤ 0,5) ≥ 1 − 16/(200×0,25) = 1 − 0,32 = 68%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk keyakinan 95% pada n = 200: ε = σ / √(n α) = 4 / √10 ≈ 1,26 ton/ha.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan batas Chebyshev untuk ε (atau untuk α) ketika n dikunci oleh anggaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 200 petak, kita hanya dapat menjamin (via Chebyshev) keyakinan 68% untuk margin ±0,5 ton/ha, atau keyakinan 95% untuk margin lebih lebar ±1,26 ton/ha. Latihan: hitung margin galat ε pada keyakinan 95% jika anggaran dinaikkan ke n = 500 petak.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kendala anggaran nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan Bab 5D dengan kebutuhan pelaporan praktis. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap mengklaim margin ±0,5 ton/ha dengan keyakinan 95% padahal sampel dipangkas dari 1.280 menjadi 200.</p>

  </details>

  <details>
  <summary><h3>D. Waspada Terhadap Korelasi Cuaca Antar-Petak</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dampak nyata bila seluruh petak sampel diambil dari satu desa saja yang terkena curah hujan identik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa sampel terkluster memiliki korelasi ρ > 0 sehingga menurunkan ukuran sampel efektif.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus ukuran sampel efektif n_eff = n / [1 + (n − 1)ρ] untuk korelasi intra-kluster.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ρ = 0,05 dan n = 200: n_eff = 200 / (1 + 9,95) ≈ 18,3 petak independen!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebar petak sampel secara acak merata lintas desa dan kecamatan agar korelasi cuaca tetap mendekati 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengambil 200 petak dari satu hamparan ber-korelasi 0,05 hanya memberi ketelitian setara ~18 petak acak independen! Inilah sebabnya pengambilan sampel acak terstratifikasi sangat vital. Latihan: hitung n_eff untuk n = 100 dan ρ = 0,01 (≈ 50 petak).</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan langsung terhadap pelanggaran i.i.d.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 13D (korelasi seragam) dengan praktik lapangan. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 200 petak dari satu ladang sama baiknya dengan 200 petak acak dari seluruh provinsi.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Rekomendasi Survei Panen</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 15 dengan satu ringkasan tindakan berbasis LLN untuk koperasi tani.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun laporan ringkas 3 angka: target n, toleransi ε, dan strategi sampling acak bebas bias.</p>

  <h4>Poin bahasan</h4>
  <p>Template laporan lapangan sederhana.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil akhir = n sampel + ε toleransi + (1 − α) keyakinan + jaminan acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan format ini untuk setiap soal cerita penaksiran rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Ambil 320 petak acak lintas desa (bukan satu kluster) untuk menjamin rata-rata sampel berada dalam ±1,0 ton/ha dari rata-rata sejati pada keyakinan ≥ 95% (batas Chebyshev).' Latihan: ubah rekomendasi tersebut untuk target ±0,8 ton/ha.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 sebelum penaksiran umum jumlah ulangan Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 15 ke Bab 16–18. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan syarat pengambilan acak saat melaporkan ukuran sampel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir banyak ulangan yang perlu</h2></summary>

<p><em>Konteks bab:</em> Bab 16 (<em>Menaksir banyak ulangan yang perlu</em>) berfokus pada menyusun prosedur penentuan ukuran sampel melalui studi pilot, Popoviciu, dan analisis biaya dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Formula Umum Ukuran Sampel (Chebyshev vs. Pendekatan Normal)</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan dua rumus perencanaan paling penting: n_Cheb = σ²/(α ε²) dan n_CLT = (z_{α/2} σ / ε)².</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih rumus yang tepat berdasarkan apakah bentuk distribusi diketahui dan apakah n cukup besar.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan n_Cheb (bebas asumsi) vs. n_CLT (lebih hemat 4×–15×).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n_Cheb = ⌈σ² / (α ε²)⌉; n_CLT = ⌈(z_{α/2} σ / ε)²⌉.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan n_Cheb untuk jaminan mutlak bebas distribusi; gunakan n_CLT bila data tidak terlalu menceng (dibahas tuntas di Buku 20).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk σ = 10, ε = 2, α = 0,05 (z = 1,96): n_Cheb = 100/(0,05×4) = 500; n_CLT = (1,96×10/2)² = 96,04 → 97 sampel! Latihan: hitung keduanya untuk σ = 10, ε = 1, α = 0,05 (Cheb = 2.000, CLT = 385).</p>

  <h4>Batas Cakupan</h4>
  <p>Menyiapkan jembatan kuantitatif menuju Buku 20 (CLT).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5E dan Bab 11C. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan n_CLT = 97 untuk distribusi sangat menceng atau berekor sangat berat tanpa kehati-hatian.</p>

  </details>

  <details>
  <summary><h3>B. Penentuan n Ketika Varian σ² Belum Diketahui (Sampel Pilot)</h3></summary>

  <p><strong>Catatan:</strong> Memecahkan masalah lingkaran setan praktis: bagaimana menghitung n jika kita belum tahu σ?</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan studi pilot kecil (n₀ = 20–30) untuk menaksir s₀ dan menyisakan faktor aman sebelum menghitung n total.</p>

  <h4>Poin bahasan</h4>
  <p>Tahap 1: sampel pilot → hitung s₀; Tahap 2: substitusi s₀ (sering dikali 1,1–1,2 untuk aman) ke rumus n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n_total ≈ ⌈ (s₀² / (α ε²)) ⌉ (atau dengan z_{α/2} pada CLT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu kurangi n₀ sampel pilot yang sudah diambil untuk mengetahui sisa pengamatan baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sampel pilot 25 unit memberi simpangan baku awal s₀ = 3,2. Memakai faktor aman ×1,1 (σ_rencana ≈ 3,52), target ε = 0,5 dan α = 0,05 memberi n_Cheb ≈ 992 unit. Latihan: hitung ulang bila kita memakai batas terburuk historis σ_maks = 4,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur lapangan paling standar dalam desain penelitian.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 15 dan Bab 18. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaksir σ = 0 hanya dari 3 data pertama yang kebetulan sama.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan Batas Popoviciu Jika Rentang [a, b] Diketahui</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan trik jenius ketika kita hanya tahu nilai minimum a dan maksimum b tanpa tahu σ sama sekali!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan batas atas universal σ ≤ (b − a) / 2 untuk memperoleh ukuran sampel terjamin aman.</p>

  <h4>Poin bahasan</h4>
  <p>Ketaksamaan Popoviciu: Var(X) ≤ (b − a)² / 4 untuk semua distribusi pada [a, b].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n_aman = ⌈ (b − a)² / (4 α ε²) ⌉.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan rentang terluas yang mungkin [a, b]; masukkan (b − a)/2 sebagai pengganti σ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: skor kepuasan pelanggan berada di rentang [0, 10] (jadi b − a = 10 ⇒ σ ≤ 5). Untuk target ε = 0,5 dan α = 0,05 (Chebyshev), cukup n ≤ 25/(0,05×0,25) = 2.000 responden tanpa perlu survei pilot! Latihan: hitung batas aman untuk nilai ujian pada rentang [0, 100] dengan ε = 5 dan α = 0,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Jaminan paling konservatif dan serbaguna dari batas rentang.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya aplikasi ketaksamaan Buku 17 ke desain sampel. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan (b − a)/4 sebagai σ tanpa sadar itu hanya hampiran Normal (untuk batas mutlak Popoviciu, pembaginya 2!).</p>

  </details>

  <details>
  <summary><h3>D. Analisis Sensitivitas Biaya terhadap Toleransi ε</h3></summary>

  <p><strong>Catatan:</strong> Membantu pengambil keputusan memilih nilai toleransi ε terbaik dengan memetakan kurva biaya ∝ 1/ε².</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat tabel biaya untuk tiga pilihan toleransi (longgar, sedang, ketat) guna menghindari pengeluaran tak masuk akal.</p>

  <h4>Poin bahasan</h4>
  <p>Biaya total = Biaya Tetap + c · n(ε).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Memperkecil ε dari 2% menjadi 1% menaikkan biaya variabel tepat 4× lipat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan minimal tiga skenario ε agar pimpinan dapat menimbang manfaat ketelitian ekstra terhadap lonjakan biaya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan biaya Rp100 ribu per wawancara (σ = 10, α = 0,05, Chebyshev): ε = 2 → 500 orang (Rp50 juta); ε = 1 → 2.000 orang (Rp200 juta); ε = 0,5 → 8.000 orang (Rp800 juta!). Latihan: hitung biaya tambahan untuk menaikkan ketelitian dari ε = 2 ke ε = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis ekonomi dasar desain sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori matematis dengan pengambilan keputusan nyata. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan target toleransi ε = 0,1% secara sembarang sebelum menghitung biaya sampelnya.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Protokol Perencanaan Ukuran Sampel</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 16 dengan alur 4 langkah baku yang dapat langsung dipakai di penelitian maupun industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rencana pengambilan sampel lengkap dari penentuan ε dan α hingga cek independensi.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah: (1) tetapkan ε dan α; (2) peroleh σ (data lama, pilot, atau Popoviciu); (3) hitung n_Cheb / n_CLT; (4) pastikan acak &amp; bebas bias.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat langkah menjamin ukuran sampel dapat dipertanggungjawabkan secara ilmiah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat langkah tersebut pada kajian kasus Bab 18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: protokol 4 langkah ini siap dipakai ulang pada survei mutu produk, pengujian alat ukur, maupun simulasi komputer. Latihan: susun rencana 4 langkah untuk menaksir rata-rata waktu tunggu antrean dengan toleransi ±1 menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum pembahasan simulasi Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 17–18. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah (4) memastikan sampel benar-benar acak setelah menghitung angka n dengan tepat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Hukum besar dan simulasi</h2></summary>

<p><em>Konteks bab:</em> Bab 17 (<em>Hukum besar dan simulasi</em>) berfokus pada memanfaatkan simulasi Monte Carlo untuk mengamati konvergensi SLLN dan mendeteksi ekor berat dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Mendesain Eksperimen Simulasi Konvergensi Rata-rata</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara mengamati LLN secara langsung di layar komputer dengan memplot rata-rata berjalan X̄_n terhadap n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang simulasi satu lintasan panjang dan banyak lintasan sejajar untuk melihat perbedaan SLLN dan WLLN.</p>

  <h4>Poin bahasan</h4>
  <p>Plot konvergensi (running mean plot); pita mendatar μ ± ε; perbandingan 5–10 lintasan paralel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan SLLN, seluruh kurva akhirnya masuk dan menetap di dalam pita μ ± ε.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangkitkan n = 1.000 atau 10.000 angka acak i.i.d.; hitung rata-rata kumulatif S_k/k untuk setiap k = 1..n; amati penyempitannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulasi lempar koin adil menunjukkan X̄_k berayun liar antara 0,2 dan 0,8 pada k < 20, lalu mulai tenang di [0,45; 0,55] saat k > 200, dan menempel rapat di 0,50 saat k = 10.000. Latihan: rancang eksperimen serupa untuk membandingkan lintasan Normal(0, 1) vs. Cauchy(0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual simulasi tanpa bergantung pada satu bahasa pemrograman.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan secara visual Bab 3C dan Bab 4B. Sumber: Ross (2019, Bab 10); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan dari satu simulasi pendek (n = 50) seolah perilaku asimptotiknya sudah terlihat penuh.</p>

  </details>

  <details>
  <summary><h3>B. Estimasi Integral dan Nilai π dengan Monte Carlo</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan salah satu penerapan komputasi paling populer dari SLLN dalam sains dan rekayasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung galat baku estimator Monte Carlo dan menaksir berapa titik acak yang diperlukan untuk 2 atau 3 angka desimal.</p>

  <h4>Poin bahasan</h4>
  <p>Estimasi π ≈ 4 · (proporsi titik di x² + y² ≤ 1); varian Bernoulli p = π/4 ⇒ p(1−p) ≈ 0,1685.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(π̂_n) = 4 √[p(1−p)/n] ≈ 1,642 / √n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus SE = 1,642/√n untuk melihat berapa banyak titik acak yang diperlukan untuk setiap tambahan 1 digit presisi (100× lebih banyak!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 100 titik, SE(π̂) ≈ 0,164 (masih kasar!); pada n = 10.000 titik, SE(π̂) ≈ 0,0164 (baru akurat ~2 digit); untuk 3 digit akurat (SE ≈ 0,0016), dibutuhkan ~1.000.000 titik acak! Latihan: hitung SE(π̂) pada n = 40.000 titik (≈ 0,0082).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjelaskan secara tajam keterbatasan laju 1/√n Monte Carlo.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3C dengan Bab 9A. Sumber: Ross (2019, Bab 10); Grimmett &amp; Stirzaker (2020, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menambah 10× lebih banyak iterasi Monte Carlo akan memberi tambahan 1 digit desimal penuh (butuh 100×!).</p>

  </details>

  <details>
  <summary><h3>C. Mengamati Kegagalan Simulasi pada Ekor Berat (Cauchy)</h3></summary>

  <p><strong>Catatan:</strong> Menjadikan simulasi bukti mata yang tak terlupakan: grafik running mean Cauchy tidak pernah mendatar bahkan pada n = 100.000!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan visual grafik Normal (rata &amp; tenang) dari grafik Cauchy (terjadi tebing loncatan mendadak).</p>

  <h4>Poin bahasan</h4>
  <p>Visualisasi outlier ekstrem; pemeriksaan apakah rata-rata simulasi stabil ketika n digandakan 10×.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek kestabilan simulasi: bandingkan hasil pada n dan 10n; bila masih berubah tajam, curigai ekor berat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan dua lintasan Cauchy independen dan perhatikan bahwa keduanya tidak pernah bertemu di satu angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada satu simulasi Cauchy, rata-rata mungkin terlihat tenang di angka 0,4 sampai iterasi ke-5.000, lalu mendadak jatuh ke −3,2 akibat satu angka −18.000 di iterasi ke-5.001! Latihan: sebutkan mengapa metode median jauh lebih cepat konvergen pada simulasi Cauchy.</p>

  <h4>Batas Cakupan</h4>
  <p>Menguatkan kembali pelajaran Bab 7B–7C.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan simulasi dengan deteksi risiko ekor. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Durrett (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan simulasi distribusi berekor berat terlalu cepat karena mengira bagian datar sementara menandakan konvergensi.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir Galat Baku Simulasi dan Kriteria Berhenti</h3></summary>

  <p><strong>Catatan:</strong> Memberi aturan praktis kapan sebuah simulasi komputer boleh dihentikan dengan yakin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan SE_sim = s_sim / √n sebagai kriteria berhenti (stopping rule) otomatis.</p>

  <h4>Poin bahasan</h4>
  <p>Berhenti simulasi begitu SE_sim ≤ toleransi target (misal 0,001).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SE_sim = s_n / √n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau s_n dan SE_sim setiap kelipatan 1.000 iterasi; hentikan begitu toleransi terpenuhi secara konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila simulasi biaya proyek memberi rata-rata Rp520 juta dan SD Rp80 juta, pada n = 10.000 iterasi SE_sim = 80/100 = Rp0,8 juta (sangat stabil, aman dihentikan!). Latihan: hitung berapa iterasi yang masih diperlukan bila target SE_sim adalah Rp0,4 juta (40.000 iterasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip komputasi praktis untuk analisis risiko.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8D dan Bab 16B ke simulasi komputer. Sumber: Ross (2019, Bab 10); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih angka tetap '1.000 iterasi' untuk semua masalah tanpa pernah memeriksa besar SE_sim.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Simulasi Sebagai Laboratorium Probabilitas</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 17 dengan pesan seimbang: simulasi menguji intuisi dan memvalidasi rumus, bukan menggantikan pembuktian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyintesis peran simulasi dalam memeriksa WLLN, SLLN, dan kegagalan ekor berat.</p>

  <h4>Poin bahasan</h4>
  <p>Pasangan kuat: teori matematis (bukti) + simulasi (intuisi visual).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Teori memberi kepastian umum; simulasi memberi kepekaan laju konvergensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan simulasi setiap kali mempelajari teorema limit baru di Buku 19 dan Buku 20.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebelum melangkah ke CLT (Buku 20), cobalah bayangkan histogram dari 5.000 kali nilai X̄_{30} untuk distribusi Eksponensial — di sana kurva lonceng Normal langsung tampak nyata! Latihan: sebutkan perbedaan antara histogram data mentah X_i dan histogram rata-rata sampel X̄_n.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 tepat sebelum kajian kasus penutup Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi visual ke Buku 20 (CLT). Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim simulasi 10.000 kali sudah menjadi 'bukti matematis mutlak' suatu teorema.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pengukuran berulang alat</h2></summary>

<p><em>Konteks bab:</em> Bab 18 (<em>Kajian kasus pengukuran berulang alat</em>) berfokus pada mengintegrasikan seluruh konsep pada kajian kasus pengukuran berulang alat mikrometer dalam buku <em>Hukum Bilangan Besar: Lemah dan Kuat</em>.</p>

  <details>
  <summary><h3>A. Deskripsi Masalah Kalibrasi Alat Ukur Mikrometer</h3></summary>

  <p><strong>Catatan:</strong> Membuka studi kasus penutup komprehensif: mengukur panjang komponen presisi L = 50,00 mm menggunakan sensor berderau acak σ = 0,20 mm.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan model X_i = L + b + ε_i dengan galat acak ε_i i.i.d. ber-mean 0 dan SD 0,20 mm.</p>

  <h4>Poin bahasan</h4>
  <p>Pemisahan galat acak (ε_i, diredam LLN) dan galat bias sistematis (b, tidak diredam LLN); target toleransi ε = 0,05 mm.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[X̄_n] = L + b; Var(X̄_n) = σ² / n = 0,04 / n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Asumsikan tahap pertama alat sudah terkalibrasi (b = 0) lalu analisis pengurangan galat acak lewat pengukuran berulang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu kali ukur (n = 1) memiliki SD = 0,20 mm, sehingga peluang meleset lebih dari 0,05 mm sangat besar. Dengan merata-ratakan banyak bacaan independen, SLLN menjamin X̄_n →^{a.s.} L = 50,00 mm. Latihan: hitung SD(X̄_n) untuk n = 4, n = 16, dan n = 64 bacaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintetis edukasional metrologi industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1–17 dalam satu aplikasi rekayasa presisi. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil 100 kali bacaan tanpa lebih dulu mengkalibrasi titik nol alat (b ≠ 0).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Jumlah Bacaan Minimum (Chebyshev vs. CLT)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan secara langsung rekomendasi jumlah pengukuran berulang dari batas Chebyshev dan hampiran Normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung n_Cheb = 320 bacaan dan n_CLT = 62 bacaan untuk target |X̄_n − 50,00| ≤ 0,05 mm pada keyakinan 95%.</p>

  <h4>Poin bahasan</h4>
  <p>n_Cheb = 0,04 / (0,05 × 0,0025) = 320; n_CLT = (1,96 × 0,20 / 0,05)² ≈ 61,47 → 62.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan 5,2× waktu pengukuran bila galat sensor diketahui berdistribusi Normal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua batas secara berdampingan lalu jelaskan asumsi yang dibutuhkan masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila satu kali pengukuran sensor memakan waktu 1 detik, jaminan mutlak Chebyshev butuh 320 detik (>5 menit/komponen), sedangkan jika galat sensor Normal cukup 62 detik (~1 menit/komponen)! Latihan: hitung n_Cheb dan n_CLT bila toleransi diperketat ke 0,025 mm (4× lebih banyak!).</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 5D dan Bab 16A.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan manfaat ekonomis nyata memahami batas teori vs. CLT. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membulatkan 61,47 ke atas menjadi 62.</p>

  </details>

  <details>
  <summary><h3>C. Menguji Dampak Jika Alat Memiliki Bias Tetap b = +0,04 mm</h3></summary>

  <p><strong>Catatan:</strong> Mendemonstrasikan secara numerik bahaya terbesar dalam metrologi: bias kecil yang mendekati batas toleransi!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung MSE(X̄_n) = b² + σ²/n dan menunjukkan mengapa sebanyak apa pun ulangan tidak pernah menyelamatkan alat bias.</p>

  <h4>Poin bahasan</h4>
  <p>b = +0,04 mm ⇒ b² = 0,0016 mm²; sisa ruang toleransi tinggal 0,05 − 0,04 = 0,01 mm!</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MSE(X̄_{320}) = 0,0016 + 0,04/320 = 0,001725 (92,8% galat berasal dari bias b², bukan galat acak!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan porsi b² terhadap total MSE untuk melihat kapan harus berhenti menambah n dan mulai mengkalibrasi ulang alat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 320 bacaan, akar MSE hanya turun dari 0,0415 mm ke 0,0400 mm meski n ditambah menjadi 1.000.000! Mengkalibrasi alat jauh lebih efektif daripada mengulang pengukuran ribuan kali. Latihan: hitung porsi bias² pada total MSE saat n = 16 vs. n = 320.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 9D dan Bab 12C.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan batas fundamental LLN pada rekayasa nyata. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menambah jumlah ulangan pengukuran ketika hampir seluruh galat berasal dari bias sistematis.</p>

  </details>

  <details>
  <summary><h3>D. Validasi dengan Simulasi Pengukuran dan Pemeriksaan SD Sampel</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan cara memeriksa di tempat apakah asumsi σ = 0,20 mm dan kebebasan antar bacaan benar-benar terpenuhi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan SLLN varian (s_n →^{a.s.} σ) untuk memantau kinerja sensor dari waktu ke waktu.</p>

  <h4>Poin bahasan</h4>
  <p>Pengamatan s_n dari 62 bacaan; alarm bila s_n melompat jauh di atas 0,20 mm.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila s_n = 0,35 mm, maka SE sebenarnya adalah 0,35/√62 ≈ 0,044 mm (jauh lebih buruk dari target!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung s_n bersama X̄_n pada tiap batch pengukuran; perbarui jumlah ulangan n bila s_n meningkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat suhu ruang naik, derau elektronik sensor meningkat sehingga s_n naik ke 0,30 mm; tim mutu segera mengetahui dari SLLN bahwa jumlah ulangan perlu dinaikkan dari 62 menjadi (1,96×0,30/0,05)² ≈ 139 bacaan. Latihan: hitung berapa ulangan tambahan yang diperlukan jika n = 62 sudah dilakukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi Bab 8B (konvergensi varian sampel) ke kendali mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan teori LLN dengan praktik laboratorium nyata. Sumber: Durrett (2019, Bab 2); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mencatat rata-rata X̄_n tanpa pernah memantau simpangan baku s_n bacaan ulangan.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pelajaran Kasus dan Transisi ke Buku 20 (CLT)</h3></summary>

  <p><strong>Catatan:</strong> Menutup Buku 19 dengan menyintesis seluruh kekuatan serta batas LLN dan membuka pintu ke Teorema Batas Pusat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum mengapa LLN menjawab 'ke mana rata-rata menuju' dan Buku 20 menjawab 'bagaimana bentuk kurva sebarannya'.</p>

  <h4>Poin bahasan</h4>
  <p>Alur lengkap Buku 19: WLLN → SLLN → Syarat E[|X|] < ∞ → Hukum 1/√n → Waspada Bias → Perencanaan n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Estafet ke Buku 20 (CLT): √n (X̄_n − μ) / σ →^d N(0, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Buku 19 sebagai pijakan saat memasuki hampiran Normal dan De Moivre-Laplace di Buku 20.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di kasus alat ukur tadi, mengapa kita bisa memangkas 320 bacaan (Chebyshev) menjadi 62 bacaan saja? Jawabannya adalah Teorema Batas Pusat di Buku 20! Latihan: sebutkan perbedaan antara informasi yang diberikan oleh X̄_n →^{a.s.} 50,00 dan √n(X̄_n − 50,00)/0,20 →^d N(0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku; tidak membahas detail koreksi kesinambungan atau tabel Z (milik Buku 20).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 19 dan menyerahkan estafet langsung ke Buku 20 (Teorema Batas Pusat). Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira LLN dan CLT adalah dua metode bersaing; keduanya justru saling melengkapi.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (Edisi ke-2). Boca Raton, FL: CRC Press.</li>
  <li>Durrett, R. (2019). <em>Probability: Theory and Examples</em> (Edisi ke-5). Cambridge: Cambridge University Press.</li>
  <li>Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (Edisi ke-4). Oxford: Oxford University Press.</li>
  <li>Ross, S. M. (2019). <em>A First Course in Probability</em> (Edisi ke-10, Global Edition). Hoboken, NJ: Pearson.</li>
</ul>
