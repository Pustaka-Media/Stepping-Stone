<h1>Teorema Batas Poisson dan Konvolusi Hasil Jumlah</h1>
<p>Cetak biru ini merancang buku <strong>Teorema Batas Poisson dan Konvolusi Hasil Jumlah</strong> (Buku 21, Cabang 10. Probabilitas, Rumpun 04. Ketidaksetaraan, Teorema Batas, dan Peluang Klasik). Fokus buku ini adalah dua pilar distribusi hasil jumlah peubah acak independen: (1) hampiran asimtotik kejadian jarang melalui teorema batas Poisson dan ketidaksetaraan Le Cam, serta (2) perhitungan eksak distribusi jumlah peubah acak diskrit dan kontinu melalui operator konvolusi, fungsi pembangkit peluang (PGF), fungsi pembangkit momen (MGF), dan pengantar fungsi karakteristik.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Hampiran normal dan teorema De Moivre-Laplace untuk <em>np</em> dan <em>n</em>(1−<em>p</em>) besar berada pada Buku 20. Peluang geometris, paradoks Bertrand, dan eksperimen tak berhingga pada bidang/garis berada pada Buku 22. Buku 21 menjaga batas ketat hanya pada teorema batas Poisson, batas galat Le Cam, konvolusi eksak hasil jumlah, dan kajian kasus terhitungnya.</p>
<h2>Daftar Bab Buku 21</h2>
<ol>
<li>Bab 1: Gagasan teorema batas Poisson (6 subbab)</li>
<li>Bab 2: Pernyataan teorema batas Poisson (5 subbab)</li>
<li>Bab 3: Ketepatan hampiran (5 subbab)</li>
<li>Bab 4: Gagasan konvolusi (5 subbab)</li>
<li>Bab 5: Konvolusi dua sebaran diskrit (5 subbab)</li>
<li>Bab 6: Konvolusi sebaran binomial (5 subbab)</li>
<li>Bab 7: Konvolusi sebaran Poisson (5 subbab)</li>
<li>Bab 8: Konvolusi sebaran kontinu (5 subbab)</li>
<li>Bab 9: Jumlah peubah seragam (5 subbab)</li>
<li>Bab 10: Jumlah peubah eksponensial (5 subbab)</li>
<li>Bab 11: Tabel hasil konvolusi (5 subbab)</li>
<li>Bab 12: Kesalahan umum konvolusi (5 subbab)</li>
<li>Bab 13: Latihan batas Poisson (5 subbab)</li>
<li>Bab 14: Latihan konvolusi (5 subbab)</li>
<li>Bab 15: Soal cerita jumlah klaim kecil (5 subbab)</li>
<li>Bab 16: Menaksir parameter hasil jumlah (5 subbab)</li>
<li>Bab 17: Konvolusi dan fungsi pembangkit (5 subbab)</li>
<li>Bab 18: Kajian kasus jumlah kerusakan dua lini (5 subbab)</li>
</ol>
<details>
<summary><h2>Bab 1: Gagasan teorema batas Poisson</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan motivasi fisika dan industri di balik hukum kejadian jarang (law of rare events): kapan jumlah banyak percobaan Bernoulli berpeluang kecil dapat dimodelkan sebagai sebaran Poisson tanpa menghitung koefisien binomial yang sangat besar.</p>
  <details>
  <summary><h3>A. Kejadian jarang pada banyak percobaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan intuisi mengapa peluang sukses kecil p yang diulang sangat sering n kali menghasilkan rata-rata λ = np yang stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali situasi nyata yang memenuhi pola banyak percobaan dengan peluang kejadian tunggal sangat kecil dan merumuskan parameter rata-rata λ = np.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan dua skala parameter: n besar dan p kecil dengan produk λ = np tetap sedang.</li><li>Contoh klasik: cacat chip pada wafer berisi ribuan transistor, klaim asuransi per polis per hari, dan kesalahan ketik per halaman.</li><li>Mengapa aproksimasi normal (Buku 20) meleset ketika np kecil sementara aproksimasi Poisson tetap tajam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n = banyaknya percobaan Bernoulli independen; p ∈ (0, 1) = peluang sukses tiap percobaan; λ = np &gt; 0 = laju rata-rata kejadian; X ~ Bin(n, p) = jumlah kejadian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi awal: (1) pastikan jumlah percobaan n besar (umumnya n ≥ 20); (2) pastikan tiap peluang p kecil (umumnya p ≤ 0,05); (3) hitung λ = np dan periksa independensi antarpercobaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1.000 polis dengan peluang klaim harian p = 0,003, rata-rata λ = 1.000 × 0,003 = 3 klaim. Peluang nol klaim eksak Bin(1000, 0,003) adalah 0,997^1000 ≈ 0,049563, sangat dekat dengan e^(−3) ≈ 0,049787 (selisih hanya 0,000224). Latihan: hitung λ dan perbandingan P(X = 0) untuk n = 500, p = 0,004.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membangun intuisi dan prasyarat kualitatif; pembuktian limit formal e^(−λ)λ^k/k! disajikan pada Bab 2, sedangkan batas galat Le Cam dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemetaan teorema batas dari Buku 20 (kapan hampiran normal ditinggalkan), menuju Bab 1.B (keterbatasan normal saat np kecil), Bab 2.A (bunyi formal limit Poisson), dan Bab 3.A (batas galat Le Cam). Sumber: Ross (2019/2023) §4.7 &amp; §8.5; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Memakai aproksimasi Poisson untuk n besar dan p sedang (misalnya n = 100, p = 0,4; varians 24 jauh lebih kecil dari rata-rata 40 sehingga wajib memakai aproksimasi normal Buku 20), atau menganggap p kecil saja cukup tanpa memeriksa ukuran n (jika n = 5 dan p = 0,001 maka λ = 0,005 terlalu kecil).</p>
  </details>
  <details>
  <summary><h3>B. Batasan praktis hampiran normal untuk kejadian langka</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku tepi kiri (k = 0, 1, 2) antara aproksimasi normal dan Poisson saat np kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan secara numerik mengapa hampiran normal gagal mempertahankan kemencengan positif dan batas dukungan tak negatif ketika λ kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Gejala peluang negatif pada ekor kiri kurva normal bila μ &lt; 3σ.</li><li>Perbedaan bentuk distribusi: binomial dengan p kecil menceng kanan kuat, simetris baru tercapai saat np dan n(1−p) keduanya besar.</li><li>Posisi Buku 21 sebagai komplemen Buku 20 dalam peta teorema batas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>μ = np; σ = √(np(1−p)); kemencengan (skewness) Bin(n,p) adalah γ₁ = (1 − 2p)/√(np(1−p)); kemencengan Pois(λ) adalah 1/√λ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan normal vs Poisson: hitung np dan n(1−p). Bila np &lt; 10 dan p ≤ 0,05, gunakan Poisson; bila np ≥ 10 dan n(1−p) ≥ 10, gunakan normal dengan koreksi kontinuitas (Buku 20).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Bin(100, 0,02), μ = 2 dan σ = √(1,96) = 1,4, sehingga μ − 2σ = −0,8 &lt; 0 (normal memberi massa tak bermakna di bawah nol). Sebaliknya, kemencengan binomial γ₁ = 0,96/1,4 ≈ 0,6857 hampir sama dengan kemencengan Pois(2) yaitu 1/√2 ≈ 0,7071. Latihan: hitung γ₁ untuk Bin(500, 0,004) dan bandingkan dengan 1/√2.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang derivasi koreksi kontinuitas maupun teorema De Moivre-Laplace yang telah dibahas lengkap pada Buku 20.</p>
  <h4>Keterkaitan</h4><p>Bab 1.A (motivasi), Buku 20 (hampiran normal). Sumber: Ross (2019/2023) §4.7 &amp; §8.5; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan baku n ≥ 30 tanpa memeriksa apakah np ≥ 10; untuk n = 100 dan p = 0,02, n sudah besar namun np = 2 tetap tidak cocok untuk normal.</p>
  </details>
  <details>
  <summary><h3>C. Ragam binomial terhadap ragam Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis selisih varians np(1−p) dan λ = np sebagai indikator awal ketepatan hampiran Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengukur nisbah varians Var(Bin)/Var(Pois) = 1 − p untuk menilai seberapa dekat sebaran binomial terhadap Poisson.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat equidispersi Poisson: E[Y] = Var(Y) = λ.</li><li>Pengurangan ragam sebesar faktor (1 − p) pada model binomial akibat batas maksimum n percobaan.</li><li>Dampak p = 0,10 terhadap lebar sebaran dibandingkan p = 0,004 pada λ yang sama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Var(X) = np(1 − p) = λ(1 − p); Var(Y) = λ; nisbah ragam R = Var(X)/Var(Y) = 1 − p; dispersi berlebih (overdispersion) bila Var(data) &gt; E[data].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus selisih ragam relatif: |Var(Y) − Var(X)| / Var(Y) = p. Makin kecil p, makin kecil kesenjangan antara sebaran binomial dan Poisson pada skala orde kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan tiga model berataan λ = 2: (i) Bin(20, 0,1) punya Var = 1,80 (selisih 10%); (ii) Bin(100, 0,02) punya Var = 1,96 (selisih 2%); (iii) Bin(500, 0,004) punya Var = 1,992 (selisih 0,4%). Latihan: tentukan nilai p terbesar agar selisih ragam relatif tidak melebihi 1%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian statistik formal overdispersion seperti uji rasio dispersi Pearson ataupun regresi Poisson negatif-binomial.</p>
  <h4>Keterkaitan</h4><p>Bab 1.A (λ = np), Bab 3.A (batas galat Le Cam). Sumber: Ross (2019/2023) §4.7 &amp; §8.5; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ukuran n besar sebagai satu-satunya syarat konvergensi ragam; padahal faktor p sendiri yang langsung menentukan nisbah 1 − p.</p>
  </details>
  <details>
  <summary><h3>D. Paradigma Poisson untuk percobaan tidak identik</h3></summary>
  <p><strong>Catatan:</strong> Memperluas intuisi kejadian jarang dari Bernoulli identik ke jumlah Bernoulli independen dengan peluang pᵢ yang bervariasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan jumlah kejadian dari sumber-sumber berbeda dengan peluang kecil pᵢ memakai parameter total λ = Σpᵢ.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi paradigma Poisson: banyak indikator independen Iᵢ ~ Bernoulli(pᵢ) dengan masing-masing pᵢ kecil.</li><li>Contoh praktis: total orang berulang tahun hari ini, total kesalahan dari beberapa jenis cacat dengan laju berbeda.</li><li>Perbedaan antara syarat peluang sama (Binomial) dan peluang bervariasi (Poisson Binomial).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Iᵢ ~ Bernoulli(pᵢ) saling independen untuk i = 1, …, n; S = Σᵢ Iᵢ (sebaran Poisson Binomial); λ = Σᵢ pᵢ; maxᵢ pᵢ kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan: (1) periksa independensi antarindikator Iᵢ; (2) jumlahkan ekspektasi λ = p₁ + p₂ + … + pₙ; (3) gunakan Pois(λ) sebagai hampiran awal dan cek batas galat Σpᵢ² pada Bab 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan tiga modul memiliki peluang gagal harian p₁ = 0,01, p₂ = 0,02, dan p₃ = 0,03 yang independen. Maka λ = 0,06. Peluang eksak nol gagal adalah 0,99 × 0,98 × 0,97 = 0,941094, sedangkan hampiran Pois(0,06) memberi e^(−0,06) ≈ 0,941765 (selisih 0,000671). Latihan: hitung peluang tepat satu gagal eksak vs Pois(0,06).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas indikator independen; perluasan metode Stein-Chen untuk indikator bergantung lemah di luar cakupan buku S1 ini.</p>
  <h4>Keterkaitan</h4><p>Bab 1.A, Bab 3.C (ketidaksetaraan Le Cam untuk pᵢ berbeda). Sumber: Ross (2019/2023) §4.7 &amp; §8.5; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peluang pᵢ harus persis sama agar hampiran Poisson berlaku; kenyataannya variabilitas pᵢ justru sedikit memperbaiki hampiran untuk λ yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Sejarah ringkas Bortkiewicz dan data tendangan kuda</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori abstrak dengan studi empiris klasik Ladislaus von Bortkiewicz (1898) tentang kematian prajurit akibat tendangan kuda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan kesesuaian data frekuensi empiris kejadian langka dengan model teoretis Poisson.</p>
  <h4>Poin bahasan</h4><ul><li>Struktur data 200 korps-tahun (10 korps × 20 tahun) dengan rata-rata empiris λ ≈ 0,61.</li><li>Mengapa distribusi ruang-waktu dengan peluang per individu sangat kecil menyerupai Poisson.</li><li>Peran model awal ini dalam analisis risiko asuransi dan keandalan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>N = 200 korps-tahun; total kejadian = 122; λ̂ = 122/200 = 0,61 kejadian per korps-tahun; frekuensi harapan = N · P(Y = k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan cepat kecocokan: (1) hitung rata-rata sampel x̄; (2) hitung peluang teoretis P(Y = k) = e^(−x̄) x̄^k / k!; (3) kalikan dengan N untuk memperoleh frekuensi harapan dan bandingkan dengan frekuensi amatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan λ̂ = 0,61, peluang k = 0 adalah e^(−0,61) ≈ 0,5434, sehingga harapan korps-tahun tanpa kejadian adalah 200 × 0,5434 ≈ 108,7 (sangat dekat dengan data historis 109). Untuk k = 1, P(Y = 1) = 0,61 × 0,5434 ≈ 0,3314, harapan 66,3 (data historis 65). Latihan: hitung harapan untuk k = 2 dan k = 3.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji chi-kuadrat kecocokan formal (dibahas pada cabang Statistika) maupun verifikasi independen arsip militer abad ke-19.</p>
  <h4>Keterkaitan</h4><p>Bab 1.A, Bab 16 (penaksiran parameter hasil jumlah). Sumber: Ross (2019/2023) §4.7 &amp; §8.5; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap data pengelompokan otomatis selalu Poisson tanpa memeriksa apakah laju kejadian berubah drastis antar-tahun atau antar-unit.</p>
  </details>
  <details>
  <summary><h3>F. Peta keterkaitan teorema batas Poisson dan konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa teorema batas Poisson dan konvolusi hasil jumlah diletakkan bersama dalam satu buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan dua tema besar buku: hampiran distribusi jumlah (Bab 1–3) dan distribusi eksak jumlah peubah independen (Bab 4–18).</p>
  <h4>Poin bahasan</h4><ul><li>Dua jalur memahami S = X₁ + … + Xₙ: eksak (konvolusi, fungsi pembangkit) dan asimtotik (batas Poisson).</li><li>Keterkaitan konvolusi dengan sifat aditif Poisson: jika Xᵢ ~ Pois(λᵢ), maka ΣXᵢ ~ Pois(Σλᵢ).</li><li>Navigasi modul: teori (Bab 1–10), tabel &amp; jebakan (Bab 11–12), latihan &amp; kajian kasus (Bab 13–18).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sₙ = X₁ + X₂ + … + Xₙ; f_S = f_X₁ * f_X₂ * … * f_Xₙ (simbol * menyatakan operator konvolusi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta keputusan cepat: jika Sₙ terdiri atas banyak Bernoulli sangat jarang, pakai batas Poisson (Bab 2–3); jika Sₙ terdiri atas sedikit peubah diskrit/kontinu baku atau peubah Poisson/Gamma, hitung distribusi eksak via konvolusi atau fungsi pembangkit (Bab 4–10, 17).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua lini produksi independen dengan cacat X₁ ~ Pois(1,5) dan X₂ ~ Pois(2,5), kita tidak perlu hampiran karena sifat konvolusi memberi X₁ + X₂ ~ Pois(4,0) secara eksak. Latihan: klasifikasikan 3 soal berikut ke jalur batas Poisson atau konvolusi eksak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konvolusi pada ruang fungsi umum maupun transformasi Fourier untuk fungsi karakteristik lanjut.</p>
  <h4>Keterkaitan</h4><p>Bab 4 (gagasan konvolusi), Bab 7 (konvolusi Poisson), Bab 17 (fungsi pembangkit). Sumber: Ross (2019/2023) §4.7 &amp; §8.5; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hampiran Poisson untuk menjumlahkan dua peubah Poisson padahal hasilnya sudah eksak Poisson; atau sebaliknya menghitung konvolusi n = 500 Bernoulli secara manual.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Pernyataan teorema batas Poisson</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pernyataan formal teorema batas Poisson, pembuktian langsung melalui limit binomial, serta pembacaan asumsi matematis agar teorema dipakai secara sah.</p>
  <details>
  <summary><h3>A. Bunyi formal dan syarat konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kondisi n → ∞, pₙ → 0, dan n pₙ → λ ∈ (0, ∞) yang menjamin konvergensi massa peluang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan pernyataan teorema batas Poisson lengkap beserta setiap syarat dan arti simbol limitnya.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan urutan pₙ yang berubah terhadap n versus p tetap.</li><li>Bentuk limit titik demi titik (pointwise convergence) pada bilangan cacah k = 0, 1, 2, ….</li><li>Kasus khusus λ = np tetap dibandingkan λ = lim npₙ.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Xₙ ~ Bin(n, pₙ); λ = lim_{n→∞} npₙ ∈ (0, ∞); P(Xₙ = k) → e^(−λ) λ^k / k! untuk setiap k ∈ {0, 1, 2, …}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan syarat: (1) tuliskan pₙ sebagai fungsi eksplisit dari n; (2) periksa lim pₙ = 0; (3) periksa lim npₙ = λ berhingga positif; (4) simpulkan konvergensi PMF untuk setiap k tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pₙ = 3/(n + 2), maka lim pₙ = 0 dan lim npₙ = lim 3n/(n+2) = 3. Jadi Xₙ ~ Bin(n, pₙ) konvergen dalam distribusi ke Pois(3). Latihan: uji barisan pₙ = 2/√n dan pₙ = 5/n² apakah memenuhi syarat teorema.</p>
  <h4>Batas Cakupan</h4><p>Hanya membuktikan kasus binomial; konvergensi pada ruang ukuran umum tidak termasuk.</p>
  <h4>Keterkaitan</h4><p>Bab 1.A, Bab 2.B (pembuktian aljabar). Sumber: Ross (2019/2023) §8.5; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lim pₙ = 0 saja sudah cukup; contoh tandingan pₙ = 1/√n membuat npₙ = √n → ∞ sehingga tidak konvergen ke Poisson.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian aljabar langsung dari PMF binomial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan e^(−λ) λ^k / k! dari C(n,k) pₙ^k (1 − pₙ)^(n−k) dengan langkah yang transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi seluruh empat langkah manipulasi aljabar limit dari PMF binomial ke PMF Poisson.</p>
  <h4>Poin bahasan</h4><ul><li>Penguraian C(n,k) pₙ^k menjadi [(npₙ)^k / k!] · ∏_{j=0}^{k−1} (1 − j/n).</li><li>Pemisahan (1 − pₙ)^(n−k) menjadi (1 − npₙ/n)^n · (1 − pₙ)^(−k).</li><li>Evaluasi tiga limit faktor terpisah saat n → ∞ dan k tetap.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>C(n,k) = n(n−1)…(n−k+1)/k!; lim_{n→∞} (1 − λ/n)^n = e^(−λ); lim_{n→∞} (1 − j/n) = 1 untuk j &lt; k tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan bukti: (1) substitusi pₙ = λₙ/n dengan λₙ → λ; (2) kelompokkan λₙ^k / k!; (3) tunjukkan faktor rasio turun → 1; (4) tunjukkan (1 − λₙ/n)^n → e^(−λ) dan (1 − λₙ/n)^(−k) → 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 2 dan λₙ = 2 konstan, P(Xₙ = 2) = [4/2!] · (1 − 1/n) · (1 − 2/n)^n · (1 − 2/n)^(−2). Saat n = 100 hasilnya 2 · 0,99 · 0,132620 · 1,04123 = 0,273414, mendekati limit 2 · e^(−2) = 0,270671. Latihan: tuliskan faktorisasi serupa untuk k = 3.</p>
  <h4>Batas Cakupan</h4><p>Bukti menggunakan konvergensi fungsi pembangkit momen disajikan sebagai alternatif di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Bab 2.A (pernyataan formal), Bab 17 (bukti via MGF). Sumber: Ross (2019/2023) §8.5; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan k ikut membesar bersama n dalam evaluasi limit (1 − j/n); limit ini hanya sah untuk k bilangan cacah tetap.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian alternatif melalui sifat limit kumulatif</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konvergensi PMF titik demi titik dengan konvergensi CDF Fₙ(x) → F(x) (teorema Scheffé diskrit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa konvergensi P(Xₙ = k) → P(Y = k) untuk semua k juga menjamin konvergensi peluang selang P(a ≤ Xₙ ≤ b).</p>
  <h4>Poin bahasan</h4><ul><li>Untuk selang berhingga [a, b], jumlah terbatas dari limit sama dengan limit dari jumlah.</li><li>Penggunaan lemma Fatou / identitas Σ|pₙ(k) − p(k)| = 2 Σ(p(k) − pₙ(k))_+ untuk konvergensi variasi total.</li><li>Makna praktis: aproksimasi Poisson berlaku merata untuk setiap kejadian A ⊆ {0, 1, 2, …}.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d_TV(Xₙ, Y) = ½ Σ_{k=0}^∞ |P(Xₙ = k) − P(Y = k)| = max_{A ⊆ ℤ≥0} |P(Xₙ ∈ A) − P(Y ∈ A)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi ke variasi total: karena Σ pₙ(k) = Σ p(k) = 1, jumlah selisih positif sama dengan jumlah selisih negatif; akibatnya konvergensi titik demi titik pada ℤ≥0 otomatis menyiratkan d_TV(Xₙ, Y) → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Bin(100, 0,02) vs Pois(2), selisih maksimum atas seluruh k tunggal adalah 0,002743 (di k = 2), sedangkan jarak variasi total d_TV = 0,004572 sehingga untuk kejadian himpunan sembarang A berlaku |P(X ∈ A) − P(Y ∈ A)| ≤ 0,004572. Latihan: hitung |P(X ≤ 2) − P(Y ≤ 2)| untuk Bin(100, 0,02) dan bandingkan dengan d_TV.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teori ruang metrik Prokhorov ataupun konvergensi lemah umum pada ℝ.</p>
  <h4>Keterkaitan</h4><p>Bab 2.B (konvergensi PMF), Bab 3.A (batas atas d_TV lewat Le Cam). Sumber: Ross (2019/2023) §8.5; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Menyangka d_TV sama dengan selisih maksimum di satu titik saja; d_TV menjumlahkan setengah dari seluruh selisih mutlak sehingga selalu ≥ max_k |pₙ(k) − p(k)|.</p>
  </details>
  <details>
  <summary><h3>D. Sifat konvergensi momen pada batas Poisson</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah rata-rata, ragam, dan momen lebih tinggi Bin(n, pₙ) turut mendekati momen Pois(λ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa E[Xₙ] → λ, Var(Xₙ) → λ, dan menghitung batas galat momen faktorial ke-r.</p>
  <h4>Poin bahasan</h4><ul><li>Momen faktorial r-th binomial: E[(Xₙ)_r] = (n)_r pₙ^r.</li><li>Momen faktorial r-th Poisson: E[(Y)_r] = λ^r.</li><li>Aplikasi cepat pada perhitungan E[X(X−1)] tanpa menjumlahkan deret.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>(x)_r = x(x−1)…(x−r+1) = faktorial turun; E[(Xₙ)_r] = n(n−1)…(n−r+1)pₙ^r → λ^r = E[(Y)_r].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi momen: (1) untuk r = 1, E[Xₙ] = npₙ → λ; (2) untuk r = 2, Var(Xₙ) = npₙ(1−pₙ) → λ; (3) untuk r umum, bandingkan (n)_r/n^r terhadap 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Bin(100, 0,02), momen faktorial kedua adalah 100 × 99 × (0,02)² = 3,96, mendekati λ² = 4 (galat relatif 1%). Untuk r = 3, nilainya 100 × 99 × 98 × (0,02)³ = 7,7616, mendekati λ³ = 8 (galat relatif 2,98%). Latihan: hitung rasio momen faktorial kedua dan ketiga untuk Bin(500, 0,004).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah momen Hamburger/Stieltjes untuk ketunggalan distribusi secara umum.</p>
  <h4>Keterkaitan</h4><p>Bab 1.C (ragam), Bab 2.B, Bab 17 (MGF). Sumber: Ross (2019/2023) §8.5; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan momen faktorial E[X(X−1)] dengan momen biasa E[X²]; untuk Poisson, E[Y²] = λ² + λ bukan λ².</p>
  </details>
  <details>
  <summary><h3>E. Kondisi kegagalan teorema dan contoh tandingan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh eksplisit saat salah satu syarat teorema dilanggar sehingga limit bukan Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis kegagalan hampiran Poisson akibat p tidak menuju nol, np → 0, np → ∞, atau ketergantungan kuat.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus pₙ = 0,5 tetap: konvergensi menuju normal setelah pembakuan, bukan Poisson.</li><li>Kasus pₙ = 1/n²: npₙ → 0 sehingga limit degenerasi di 0 (P(Y = 0) = 1).</li><li>Kasus indikator saling bergantung identik (I₁ = I₂ = … = Iₙ): distribusi hanya mengambil nilai 0 dan n.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Barisan degenerasi: P(Xₙ = 0) → 1 saat npₙ → 0; divergensi skala saat npₙ → ∞.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek diagnostik: (1) periksa apakah pₙ → 0; (2) cek apakah npₙ berhingga dan bukan 0; (3) periksa apakah ada korelasi atau klastering antarpercobaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 100 indikator Iᵢ seluruhnya identik bernilai 1 dengan peluang 0,02 (dependensi penuh), maka λ = 2 namun P(S = 0) = 0,98 dan P(S = 100) = 0,02, sangat berbeda dari Pois(2) yang memberi P(Y = 0) = 0,135335. Latihan: tentukan perilaku limit Bin(n, pₙ) untuk pₙ = ln(n)/n.</p>
  <h4>Batas Cakupan</h4><p>Ketergantungan lemah (mis. hypergeometric dengan N sangat besar dibanding n) dapat diuji secara kuantitatif namun tidak dianalisis dengan metode Stein-Chen di sini.</p>
  <h4>Keterkaitan</h4><p>Bab 2.A (syarat), Bab 12 (kesalahan umum). Sumber: Ross (2019/2023) §8.5; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap λ = np = 2 selalu menjamin kedekatan ke Pois(2) tanpa memeriksa apakah percobaan independen dan p kecil.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Ketepatan hampiran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengganti aturan kira-kira dengan batas galat kuantitatif yang tegas melalui ketidaksetaraan Le Cam dan perbandingan langsung jarak variasi total pada beberapa kombinasi (n, p).</p>
  <details>
  <summary><h3>A. Ketidaksetaraan Le Cam untuk Bernoulli identik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menafsirkan batas atas jarak variasi total antara Bin(n, p) dan Pois(np).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas galat Le Cam versi dasar maupun versi diperhalus dan memaknainya untuk setiap kejadian A.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan ketidaksetaraan Le Cam (1960): d_TV(Bin(n,p), Pois(np)) ≤ np².</li><li>Versi diperhalus (Barbour-Hall / Steele): d_TV ≤ [(1 − e^(−λ))/λ] · np².</li><li>Interpretasi praktis: galat peluang maksimum dijamin tidak melampaui λp.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>d_TV(X, Y) = ½ Σ|P(X = k) − P(Y = k)|; batas dasar B₁ = np² = λp; batas halus B₂ = [(1 − e^(−λ))/λ] · np².</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan batas galat: (1) hitung λ = np; (2) hitung B₁ = λp; (3) jika B₁ terlalu longgar untuk λ &gt; 1, hitung B₂ = ((1 − e^(−λ))/λ) · λp = (1 − e^(−λ))p.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Bin(100, 0,02) dengan λ = 2: B₁ = 100 × 0,0004 = 0,040000; B₂ = ((1 − e^(−2))/2) × 0,04 ≈ 0,017293; sedangkan galat variasi total eksak TV = 0,004572. Terlihat B₂ lebih dari dua kali lebih ketat dibanding B₁. Latihan: hitung B₁ dan B₂ untuk Bin(500, 0,004).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan bukti kopling Stein-Chen di balik konstanta (1 − e^(−λ))/λ; bukti kopling dasar tersedia pada subbab 3.B.</p>
  <h4>Keterkaitan</h4><p>Bab 2.C (variasi total), Bab 3.B (bukti kopling). Sumber: Ross (2019/2023) §8.6; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Membaca batas atas Le Cam sebagai taksiran galat persis; batas ini adalah jaminan terburuk sehingga galat eksak sering kali jauh lebih kecil.</p>
  </details>
  <details>
  <summary><h3>B. Metode kopling sederhana untuk batas galat</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan ide bukti satu langkah Le Cam dengan memasangkan I ~ Bernoulli(p) dan J ~ Pois(p) pada ruang peluang yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan P(I ≠ J) ≤ p² dan menjumlahkannya lewat ketidaksetaraan union bound untuk memperoleh np².</p>
  <h4>Poin bahasan</h4><ul><li>Konstruksi kopling maksimal antara Bernoulli(p) dan Pois(p) melalui peubah seragam U ~ U(0,1).</li><li>Perhitungan eksak P(I ≠ J) = p(1 − e^(−p)) ≤ p².</li><li>Penggunaan subaditivitas: P(ΣIᵢ ≠ ΣJᵢ) ≤ ΣP(Iᵢ ≠ Jᵢ).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>I = 1 jika U &gt; 1−p, 0 jika sebaliknya; J = k jika F_Pois(k−1) &lt; U ≤ F_Pois(k); P(I ≠ J) = ½ Σ|p_I(k) − p_J(k)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: (1) periksa 1 − p ≤ e^(−p) untuk semua p ≥ 0; (2) tunjukkan pada selang U ∈ (1−p, e^(−p)] nilai I = 1 tetapi J = 0, serta pada U &gt; e^(−p)+pe^(−p) nilai J ≥ 2 tetapi I = 1; (3) total panjang daerah ketidaksamaan tepat p(1 − e^(−p)) ≤ p²; (4) jumlahkan n pasang independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 0,02, e^(−0,02) ≈ 0,980199. Panjang selang I ≠ J adalah 0,02 × (1 − 0,980199) ≈ 0,000396, sedikit di bawah batas atas p² = 0,000400. Untuk n = 100, jumlahnya 0,039602 ≤ 0,040000. Latihan: hitung P(I ≠ J) eksak untuk p = 0,10 dan bandingkan dengan p².</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai kopling independen antarpasang; kopling bersyarat untuk peubah dependen tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Bab 3.A, Bab 3.C (generalisasi pᵢ berbeda). Sumber: Ross (2019/2023) §8.6; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Mengira P(ΣIᵢ ≠ ΣJᵢ) sama dengan d_TV; menurut lemma kopling, d_TV ≤ P(ΣIᵢ ≠ ΣJᵢ) (pertidaksamaan satu arah).</p>
  </details>
  <details>
  <summary><h3>C. Ketidaksetaraan Le Cam untuk peluang tidak identik</h3></summary>
  <p><strong>Catatan:</strong> Memperluas batas galat ke jumlah indikator independen Bernoulli(pᵢ) dengan peluang berbeda-beda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas Σpᵢ² dan versi diperhalus untuk masalah Poisson Binomial.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus d_TV(ΣIᵢ, Pois(λ)) ≤ Σpᵢ² dengan λ = Σpᵢ.</li><li>Versi diperhalus: d_TV ≤ [(1 − e^(−λ))/λ] · Σpᵢ².</li><li>Implikasi desain: pada λ tetap, membagi peluang menjadi banyak pᵢ kecil menurunkan batas galat secara drastis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S = Σᵢ₌₁ⁿ Iᵢ, Iᵢ ~ Bernoulli(pᵢ); λ = Σpᵢ; batas dasar = Σpᵢ²; batas halus = [(1 − e^(−λ))/λ] Σpᵢ².</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung λ = Σpᵢ; (2) hitung Σpᵢ²; (3) periksa batas dasar Σpᵢ² dan bandingkan dengan kasus identik n(λ/n)² = λ²/n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tiga modul independen p = (0,01, 0,02, 0,03), λ = 0,06 dan Σpᵢ² = 0,0001 + 0,0004 + 0,0009 = 0,0014. Galat variasi total eksak terhadap Pois(0,06) adalah TV = 0,001312 ≤ 0,0014. Latihan: bandingkan Σpᵢ² untuk p = (0,01, 0,01, 0,04) yang memiliki λ sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma DFT/FFT atau rekursi cepat untuk menghitung PMF eksak Poisson Binomial berukuran besar.</p>
  <h4>Keterkaitan</h4><p>Bab 1.D (paradigma Poisson), Bab 3.B (kopling). Sumber: Ross (2019/2023) §8.6; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata p̄ = λ/n lalu menulis n p̄² sebagai batas Le Cam; menurut Cauchy-Schwarz, n p̄² ≤ Σpᵢ² sehingga memakai p̄ meremehkan batas atas.</p>
  </details>
  <details>
  <summary><h3>D. Galat titik demi titik pada badan dan ekor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan selisih mutlak |P(Bin = k) − P(Pois = k)| dan galat relatif pada nilai k kecil, sedang, dan ekor kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan mana yang lebih besar antara galat mutlak dan galat relatif di ekor kanan distribusi.</p>
  <h4>Poin bahasan</h4><ul><li>Pola tanda selisih: pada ekor kiri dan kanan Poisson sedikit lebih tinggi, sedangkan di sekitar modus binomial sedikit lebih tinggi.</li><li>Galat relatif |P(Pois) − P(Bin)| / P(Bin) bisa membesar di ekor kanan k &gt;&gt; λ.</li><li>Kapan galat ekor menjadi penting dalam rekayasa keandalan dan batas risiko ekstrem.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Galat mutlak ε(k) = |P(X=k) − P(Y=k)|; galat relatif δ(k) = ε(k) / P(X=k) untuk P(X=k) &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit ekor: (1) hitung P(X = k) dan P(Y = k) pada modus dan beberapa nilai k ≥ λ + 2√λ; (2) periksa rasio P(Y = k) / P(X = k); (3) bila rasio melenceng jauh di batas kritis desain, hitung probabilitas binomial eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Bin(100, 0,02) vs Pois(2): di k = 2 galat mutlak 0,002743 (relatif 1,00%); di k = 9 galat mutlak sangat kecil yaitu 0,000036, tetapi karena P(Bin=9) = 0,000155 dan P(Pois=9) = 0,000191, galat relatif mencapai 23,2%! Latihan: hitung galat mutlak dan relatif di k = 6 dan k = 7.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aproksimasi deviasi besar (large deviations / Chernoff) untuk ekor sangat ekstrem.</p>
  <h4>Keterkaitan</h4><p>Bab 3.A (galat total), Bab 15 (soal klaim kecil). Sumber: Ross (2019/2023) §8.6; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat variasi total TV = 0,0046 berarti semua galat relatif pasti di bawah 0,5%; di ekor langka galat relatif bisa melampaui 20%.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan ukuran n minimum untuk target ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Membalik ketidaksetaraan Le Cam untuk merancang simulasi atau eksperimen dengan galat hampiran ≤ ε.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran sampel n minimum agar d_TV(Bin(n, λ/n), Pois(λ)) ≤ ε untuk λ dan toleransi ε tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus balik batas dasar: λ²/n ≤ ε ⇒ n ≥ ⌈λ²/ε⌉.</li><li>Rumus balik batas diperhalus: n ≥ ⌈λ(1 − e^(−λ))/ε⌉.</li><li>Perbandingan efisiensi terhadap kebutuhan ukuran sampel n aktual dari evaluasi TV.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ε = toleransi maksimum d_TV; n_dasar = ⌈λ² / ε⌉; n_halus = ⌈λ(1 − e^(−λ)) / ε⌉.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain: (1) tetapkan λ dan toleransi galat variasi total ε; (2) hitung n_halus; (3) jika ingin penghematan lebih lanjut, cek TV numerik untuk nilai n yang lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 2 dan toleransi ε = 0,01: n_dasar = ⌈4/0,01⌉ = 400; n_halus = ⌈2(1−e^(−2))/0,01⌉ = ⌈172,93⌉ = 173. Padahal pada Bin(100, 0,02), TV eksak sudah 0,004572 &lt; 0,01! Latihan: hitung n_dasar dan n_halus untuk λ = 3 dan ε = 0,005.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak n minimum menggunakan bisection numerik di luar hitungan tangan singkat, hanya memakai rumus tertutup Le Cam.</p>
  <h4>Keterkaitan</h4><p>Bab 3.A, Bab 13 (latihan batas Poisson). Sumber: Ross (2019/2023) §8.6; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan ε dengan λ alih-alih membaginya; rumus benar menempatkan ε di penyebut sehingga toleransi makin ketat menghasilkan n makin besar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Gagasan konvolusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun fondasi umum distribusi eksak jumlah dua peubah acak independen Z = X + Y, baik secara kombinatorial, geometris pada bidang (x, y), maupun melalui sifat aljabar operator konvolusi.</p>
  <details>
  <summary><h3>A. Mengapa jumlah peubah acak bukan penjumlahan PMF/PDF</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan intuitif paling umum saat siswa menambahkan f_X(z) + f_Y(z) alih-alih menjumlahkan peluang seluruh pasangan (x, y) dengan x + y = z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa f_X(z) + f_Y(z) tidak valid sebagai sebaran peluang dan menjelaskan definisi benar Z = X + Y.</p>
  <h4>Poin bahasan</h4><ul><li>Pelanggaran normalisasi: integral dari f_X + f_Y bernilai 2, bukan 1.</li><li>Perbedaan peristiwa penjumlahan peubah {X + Y = z} dengan gabungan peristiwa.</li><li>Visualisasi garis diagonal x + y = z pada bidang Cartesian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Z = X + Y; peristiwa {X + Y = z} = ⋃_x {X = x, Y = z − x}; dukungan Z berada pada {x + y : x ∈ supp(X), y ∈ supp(Y)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah awal menghitung distribusi Z: (1) pastikan X dan Y independen (bila tidak, pakai PMF/PDF gabungan p_{X,Y}(x, y)); (2) identifikasi seluruh pasangan (x, y) dengan x + y = z; (3) jumlahkan atau integralkan peluangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua dadu seimbang, f_X(z) + f_Y(z) untuk z = 2 memberi 1/6 + 1/6 = 1/3, padahal P(X + Y = 2) = P(X=1, Y=1) = 1/36. Untuk z = 7, pasangan (1,6),(2,5),(3,4),(4,3),(5,2),(6,1) memberi 6/36 = 1/6. Latihan: tentukan dukungan Z = X + Y jika X ∈ {0, 2} dan Y ∈ {1, 3, 5}.</p>
  <h4>Batas Cakupan</h4><p>Penanganan peubah dependen memerlukan distribusi gabungan umum yang bukan fokus utama operator konvolusi.</p>
  <h4>Keterkaitan</h4><p>Bab 1.F (peta buku), Bab 5 (konvolusi diskrit). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §3.8.</p>
  <h4>Kesalahan umum</h4><p>Mengira rata-rata tidak aditif; sebaliknya E[X + Y] = E[X] + E[Y] selalu benar walau distribusinya bukan jumlah PMF/PDF.</p>
  </details>
  <details>
  <summary><h3>B. Peran independensi dalam memfaktorkan peluang gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana asumsi X ⊥ Y mengubah rumus umum Σ p_{X,Y}(x, z−x) menjadi produk p_X(x) p_Y(z−x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan pemfaktoran peluang gabungan dan mengenali kapan konvolusi gagal akibat korelasi.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus umum tanpa independensi: p_Z(z) = Σ_x p_{X,Y}(x, z − x).</li><li>Penyederhanaan dengan independensi: p_Z(z) = Σ_x p_X(x) p_Y(z − x) = (p_X * p_Y)(z).</li><li>Contoh dua peubah dengan marginal identik tetapi korelasi berbeda menghasilkan sebaran jumlah berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X ⊥ Y ⇔ p_{X,Y}(x, y) = p_X(x) p_Y(y) (diskrit) atau f_{X,Y}(x, y) = f_X(x) f_Y(y) (kontinu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan independensi sebelum konvolusi: pastikan eksperimen fisik memisahkan kedua sumber acak (tidak berbagi beban, batas kapasitas, atau faktor lingkungan yang sama).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan X, Y ~ Bernoulli(0,5). Jika independen, P(X + Y = 1) = 0,5. Jika Y = 1 − X (korelasi −1), maka X + Y ≡ 1 dengan peluang 1. Jika Y = X (korelasi +1), maka P(X + Y = 1) = 0. Latihan: hitung Var(X + Y) untuk ketiga kasus korelasi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kopula maupun model dependensi nonlinier.</p>
  <h4>Keterkaitan</h4><p>Bab 4.A, Bab 12 (kesalahan umum konvolusi). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §3.8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus konvolusi saat sampel diambil tanpa pengembalian dari populasi kecil sehingga indikator saling bergantung negatif.</p>
  </details>
  <details>
  <summary><h3>C. Sifat aljabar operator konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa hukum komutatif, asosiatif, distributif, dan elemen identitas untuk operator konvolusi (*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan sifat komutatif dan asosiatif untuk memilih urutan konvolusi paling mudah saat menjumlahkan 3 peubah atau lebih.</p>
  <h4>Poin bahasan</h4><ul><li>Komutatif: (f * g)(z) = (g * f)(z) melalui substitusi u = z − x.</li><li>Asosiatif: ((f * g) * h)(z) = (f * (g * h))(z).</li><li>Elemen identitas: konvolusi dengan massa titik δ₀ (peubah konstan 0) mempertahankan distribusi semula.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>(f * g)(z) = (g * f)(z); ((f * g) * h) = (f * (g * h)); (f * δ₀) = f; Var(X + Y) = Var(X) + Var(Y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi urutan: saat menghitung X + Y + Z, konvolusikan terlebih dahulu dua peubah yang paling sederhana (misalnya dua peubah yang sekeluarga seperti dua Poisson atau dua Binomial berpeluang sama).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S = X₁ + X₂ + X₃ dengan X₁ ~ Pois(1), X₂ ~ Exp(1), dan X₃ ~ Pois(2), gunakan komutatif dan asosiatif untuk menggabungkan X₁ + X₃ ~ Pois(3) terlebih dahulu, baru dicampur dengan X₂. Latihan: buktikan secara substitusi bahwa ∫ f_X(x) f_Y(z−x) dx = ∫ f_Y(u) f_X(z−u) du.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas struktur aljabar Banach L¹(ℝ) atas operator konvolusi.</p>
  <h4>Keterkaitan</h4><p>Bab 4.B, Bab 17 (transformasi perkalian MGF). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §3.8.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan tanda kurang saat mendefinisikan selisih: X − Y = X + (−Y) bersifat tidak komutatif terhadap pengurangan (f_X * f_{−Y} ≠ f_Y * f_{−X} bila tidak simetris).</p>
  </details>
  <details>
  <summary><h3>D. Konvolusi untuk selisih dua peubah acak</h3></summary>
  <p><strong>Catatan:</strong> Mengadaptasi rumus penjumlahan Z = X + Y menjadi distribusi selisih D = X − Y lewat pencerminan peubah kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan rumus PMF/PDF selisih D = X − Y dan menentukan batas dukungan barunya.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi D = X + (−Y) dengan p_{−Y}(w) = p_Y(−w) atau f_{−Y}(w) = f_Y(−w).</li><li>Rumus langsung: p_D(d) = Σ_x p_X(x) p_Y(x − d) dan f_D(d) = ∫ f_X(x) f_Y(x − d) dx.</li><li>Perubahan tanda: kedua indeks kini bertanda sama (+x dan +x − d), bukan berlawanan tanda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>D = X − Y; supp(D) = {x − y : x ∈ supp(X), y ∈ supp(Y)}; E[D] = E[X] − E[Y]; Var(D) = Var(X) + Var(Y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan selisih: (1) tuliskan p_{X−Y}(d) = Σ_x p_X(x) p_Y(x − d); (2) tentukan batas x agar x ∈ supp(X) dan x − d ∈ supp(Y); (3) periksa jumlah seluruh peluang sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua dadu independen, selisih D = X − Y ∈ {−5, …, 5}. P(D = 0) = Σ_{x=1}^6 (1/6)² = 6/36 = 1/6; P(D = 4) = P(5,1) + P(6,2) = 2/36 = 1/18. Latihan: hitung f_D(d) untuk dua peubah seragam independen U(0, 1).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas selisih dua peubah; distribusi Skellam (selisih dua Poisson) diperkenalkan sepintas tanpa tabel fungsi Bessel termodifikasi.</p>
  <h4>Keterkaitan</h4><p>Bab 4.C, Bab 8 (konvolusi kontinu). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §3.8.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi ragam pada selisih: Var(X − Y) adalah Var(X) + Var(Y), bukan Var(X) − Var(Y), untuk X ⊥ Y.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi geser-kali-jumlah pada konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi mekanis flip-shift-multiply-sum (balik, geser, kalikan, jumlahkan) agar pembaca memahami perubahan bentuk kurva hasil jumlah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan secara kualitatif bagaimana konvolusi menghaluskan kurva dan menyatukan bentuk menuju simetris.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah geometris 4 tahap: balik grafik p_Y(y) menjadi p_Y(−y), geser sejauh z, kalikan titik demi titik dengan p_X(x), lalu jumlahkan/integralkan.</li><li>Efek penghalusan (smoothing): konvolusi dua kotak seragam menjadi segitiga, tiga kotak menjadi kuadratik mulus (spline).</li><li>Jembatan visual ke teorema batas pusat (Buku 20): konvolusi berulang selalu melebarkan dan menghaluskan puncak.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks geser z; luas/jumlah irisan tumpang tindih pada setiap posisi z.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan sketsa: (1) gambar f_X(x) tetap; (2) gambar f_Y(−x) terbalik di sekitar sumbu vertikal; (3) geser f_Y(z − x) ke kanan sejauh z; (4) hitung luas/jumlah tumpang tindih tiap interval z yang berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mengonvolusi dua fungsi indikator persegi [0, 1] * [0, 1], saat z ∈ [0, 1] tumpang tindihnya adalah [0, z] sepanjang z; saat z ∈ [1, 2] tumpang tindihnya adalah [z−1, 1] sepanjang 2 − z, membentuk segitiga simetris dengan puncak di z = 1 setinggi 1. Latihan: sketsakan bentuk irisan untuk U(0, 1) * U(0, 2).</p>
  <h4>Batas Cakupan</h4><p>Penjelasan grafis bukan pengganti verifikasi batas integral eksak pada Bab 8–10.</p>
  <h4>Keterkaitan</h4><p>Bab 4.A, Bab 9 (jumlah peubah seragam). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §3.8.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik fungsi kedua saat menggeser sehingga menghitung korelasi silang f_X(x) f_Y(x + z) bukan konvolusi f_X(x) f_Y(z − x).</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Konvolusi dua sebaran diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih teknik tabel, batas penjumlahan, dan verifikasi normalisasi untuk menghitung PMF eksak hasil jumlah dua peubah acak diskrit independen.</p>
  <details>
  <summary><h3>A. Metode tabel kisi untuk dukungan berhingga</h3></summary>
  <p><strong>Catatan:</strong> Mengorganisasi pasangan (x, y) dan peluang p_X(x) p_Y(y) dalam kisi dua dimensi lalu menjumlahkan diagonal z = x + y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun tabel konvolusi lengkap dan mengekstrak PMF Z = X + Y tanpa ada pasangan yang terlewat.</p>
  <h4>Poin bahasan</h4><ul><li>Penempatan nilai x di baris dan y di kolom serta peluang gabungan di sel interior.</li><li>Penjumlahan sepanjang anti-diagonal x + y = z.</li><li>Pemeriksaan ganda: jumlah baris/kolom sama dengan marginal, jumlah seluruh sel PMF baru sama dengan 1.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel ukuran m × n; elemen sel (i, j) adalah p_X(xᵢ) p_Y(yⱼ); nilai diagonal ke-z adalah p_Z(z) = Σ_{xᵢ+yⱼ=z} p_X(xᵢ) p_Y(yⱼ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kisi: (1) tulis dukungan dan peluang X serta Y; (2) isi matriks m × n hasil kali marginal; (3) kelompokkan sel dengan xᵢ + yⱼ sama; (4) verifikasi Σ p_Z(z) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal X ∈ {0, 1} dengan p_X = (0,4; 0,6) dan Y ∈ {0, 1, 2} dengan p_Y = (0,2; 0,5; 0,3). Hasil diagonal: p_Z(0) = 0,08; p_Z(1) = 0,20 + 0,12 = 0,32; p_Z(2) = 0,12 + 0,30 = 0,42; p_Z(3) = 0,18. Cek jumlah: 0,08 + 0,32 + 0,42 + 0,18 = 1,00. Latihan: cek E[Z] = 1,70 = E[X] + E[Y].</p>
  <h4>Batas Cakupan</h4><p>Praktis hanya untuk dukungan kecil (m, n ≤ 10); dukungan besar atau tak berhingga memakai rumus indeks Bab 5.B.</p>
  <h4>Keterkaitan</h4><p>Bab 4.B, Bab 5.B (rumus indeks). Sumber: Grimmett &amp; Stirzaker (2020) §3.8; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap diagonal selalu bergerak dari kiri atas ke kanan bawah tanpa mengecek apakah urutan baris/kolom terurut menaik.</p>
  </details>
  <details>
  <summary><h3>B. Batas penjumlahan eksak pada dukungan diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas bawah dan atas indeks x dalam rumus p_Z(z) = Σ_x p_X(x) p_Y(z − x) secara aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan pertidaksamaan batas indeks x untuk dua peubah berhingga maupun tak berhingga.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat dukungan simultan: a ≤ x ≤ b dan c ≤ z − x ≤ d.</li><li>Penjabaran batas efektif: max(a, z − d) ≤ x ≤ min(b, z − c).</li><li>Kasus khusus bilangan cacah ℤ≥0: 0 ≤ x ≤ z.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>supp(X) = {a, …, b}; supp(Y) = {c, …, d}; batas indeks: x ∈ [max(a, z − d), min(b, z − c)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aljabar: (1) tulis dua pertidaksamaan dukungan; (2) ubah c ≤ z − x ≤ d menjadi z − d ≤ x ≤ z − c; (3) ambil irisan kedua selang dengan max untuk batas bawah dan min untuk batas atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua dadu (a = c = 1, b = d = 6), pada z = 4 batasnya adalah max(1, −2) = 1 hingga min(6, 3) = 3 (tiga suku: x = 1, 2, 3). Pada z = 10 batasnya max(1, 4) = 4 hingga min(6, 9) = 6 (tiga suku: x = 4, 5, 6). Latihan: tentukan batas x untuk X ∈ {2, …, 5} dan Y ∈ {1, …, 4} pada z = 6.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dukungan diskrit non-bilangan bulat tak beraturan (seperti {0, 0,5, 1,2}) yang lebih efisien ditangani metode tabel Bab 5.A.</p>
  <h4>Keterkaitan</h4><p>Bab 5.A, Bab 5.C (konvolusi geometrik). Sumber: Grimmett &amp; Stirzaker (2020) §3.8; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan x dari 0 hingga z secara otomatis padahal dukungan Y memiliki batas atas atau batas bawah bukan nol.</p>
  </details>
  <details>
  <summary><h3>C. Konvolusi dua sebaran geometrik menjadi binomial negatif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah dua peubah geometrik independen dengan peluang sukses sama p sebagai contoh konvolusi diskrit tak berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara langsung bahwa jumlah dua peubah Geometrik(p) menghasilkan sebaran Binomial Negatif(2, p).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi konvensi geometrik pada {1, 2, …}: P(X = x) = (1−p)^(x−1) p.</li><li>Penghitungan Σ_{x=1}^{z−1} (1−p)^(x−1)p · (1−p)^(z−x−1)p = (z−1) p² (1−p)^(z−2).</li><li>Perluasan intuisi: jumlah r peubah geometrik identik adalah waktu tunggu sukses ke-r.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X, Y ~ Geom(p) pada {1, 2, …}; Z = X + Y ~ NegBin(r=2, p) pada {2, 3, …}; P(Z = z) = (z − 1) p² (1 − p)^(z−2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konvolusi: (1) pastikan konvensi dukungan (mulai 1 vs mulai 0); (2) terapkan batas x = 1 sampai z − 1; (3) keluarkan suku konstan p²(1−p)^(z−2) dari tanda sigma; (4) hitung banyaknya suku tepat z − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 0,25 dan z = 4: x ∈ {1, 2, 3}, sehingga P(Z = 4) = 3 × (0,25)² × (0,75)² = 3 × 0,0625 × 0,5625 = 0,105469. Cek E[Z] = 2/0,25 = 8 dan Var(Z) = 2(0,75)/0,0625 = 24. Latihan: turunkan rumus serupa untuk konvensi dukungan mulai 0.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas peluang sukses p yang sama; jika p₁ ≠ p₂ gunakan rumus deret geometri berasio (1−p₂)/(1−p₁).</p>
  <h4>Keterkaitan</h4><p>Bab 5.B, Bab 10 (padanan kontinu: jumlah eksponensial). Sumber: Grimmett &amp; Stirzaker (2020) §3.8; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konvensi Geometrik mulai 0 dan mulai 1 sehingga hasil akhir meleset satu satuan pada indeks dan eksponen.</p>
  </details>
  <details>
  <summary><h3>D. Konvolusi dua sebaran seragam diskrit berbeda rentang</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil trapesium yang muncul ketika dua dadu atau dua seragam diskrit berpanjang sisi tak sama dijumlahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan PMF segitiga-mendatar-segitiga untuk jumlah dua seragam diskrit {1, …, m} dan {1, …, n}.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan bentuk jumlah rentang sama (segitiga) vs rentang berbeda (trapesium simetris).</li><li>Tiga zona nilai z: naik linier, datar (plateau) sepanjang |m − n| + 1 nilai, dan turun linier.</li><li>Verifikasi titik tengah dan simetri distribusi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X ~ Unif{1, …, m}; Y ~ Unif{1, …, n} dengan m ≤ n; P(Z = z) = min(z−1, m, m+n+1−z) / (mn) untuk z ∈ {2, …, m+n}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) urutkan m ≤ n; (2) bagi dukungan z ke tiga interval: [2, m], [m+1, n+1], dan [n+2, m+n]; (3) hitung cacah pasangan pada tiap zona lalu bagi mn.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dadu 4-sisi (m = 4) dan dadu 6-sisi (n = 6), total 24 pasangan. P(Z = z) adalah: 1/24 (z=2), 2/24 (z=3), 3/24 (z=4), plateau 4/24 (z=5, 6, 7), 3/24 (z=8), 2/24 (z=9), 1/24 (z=10). Cek jumlah: (1+2+3+4+4+4+3+2+1)/24 = 24/24 = 1. Latihan: tentukan PMF untuk m = 3 dan n = 5.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sebaran seragam kontinu dilakukan secara terpisah di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Bab 5.B, Bab 9 (seragam kontinu). Sumber: Grimmett &amp; Stirzaker (2020) §3.8; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah dua dadu berbeda ukuran tetap punya satu modus tunggal; sebenarnya selalu ada plateau selebar n − m + 1 titik.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan validitas hasil konvolusi diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan empat uji cepat (normalisasi, simetri/batas, rata-rata, dan ragam) untuk menangkap kesalahan hitung konvolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit setiap PMF hasil konvolusi diskrit sebelum dipakai pada perhitungan lanjutan.</p>
  <h4>Poin bahasan</h4><ul><li>Uji 1: non-negatif p_Z(z) ≥ 0 dan normalisasi Σ p_Z(z) = 1.</li><li>Uji 2: kesesuaian nilai minimum/maksimum dukungan.</li><li>Uji 3 &amp; 4: cocokkan E[Z] = E[X] + E[Y] dan Var(Z) = Var(X) + Var(Y).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>E[Z] = Σ z p_Z(z) = E[X] + E[Y]; Var(Z) = Σ z² p_Z(z) − (E[Z])² = Var(X) + Var(Y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan audit 60 detik: (1) jumlahkan seluruh peluang harus tepat 1; (2) cek ujung terkecil dan terbesar; (3) hitung E[Z] dan Var(Z) dari tabel baru dan cocokkan dengan jumlah parameter asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Bab 5.A (p_Z = 0,08; 0,32; 0,42; 0,18), E[Z] = 0(0,08)+1(0,32)+2(0,42)+3(0,18) = 1,70, cocok dengan E[X] + E[Y] = 0,60 + 1,10 = 1,70. Cek Var(Z) = 3,62 − 2,89 = 0,73, cocok dengan Var(X) + Var(Y) = 0,24 + 0,49 = 0,73. Latihan: lakukan audit 4 uji pada hasil dadu 4-sisi dan 6-sisi.</p>
  <h4>Batas Cakupan</h4><p>Uji momen pertama dan kedua adalah syarat perlu tetapi bukan syarat cukup untuk menjamin setiap titik PMF benar.</p>
  <h4>Keterkaitan</h4><p>Bab 5.A, Bab 11 (tabel hasil konvolusi). Sumber: Grimmett &amp; Stirzaker (2020) §3.8; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa Σp_Z(z) = 1 tanpa memeriksa momen; kesalahan salah tempat indeks sering tetap berjumlah 1 tetapi melanggar E[Z] = E[X] + E[Y].</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Konvolusi sebaran binomial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan sifat reproduktif sebaran binomial ketika peluang sukses sama serta menjelaskan mengapa konvolusi binomial dengan peluang berbeda tidak lagi menghasilkan binomial murni.</p>
  <details>
  <summary><h3>A. Sifat aditif Bin(n₁, p) + Bin(n₂, p)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lewat identitas Vandermonde bahwa jumlah dua binomial independen berpeluang p sama tetap binomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menerapkan teorema X₁ + X₂ ~ Bin(n₁ + n₂, p) untuk p identik.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti kombinatorial (story proof) dengan menggabungkan dua blok percobaan Bernoulli.</li><li>Bukti aljabar konvolusi memakai identitas Vandermonde Σ C(n₁, x) C(n₂, z−x) = C(n₁ + n₂, z).</li><li>Perluasan ke k peubah: Σ Bin(nᵢ, p) ~ Bin(Σ nᵢ, p).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X₁ ~ Bin(n₁, p), X₂ ~ Bin(n₂, p), X₁ ⊥ X₂ ⇒ Z = X₁ + X₂ ~ Bin(n₁ + n₂, p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian aljabar: (1) tulis konvolusi Σ C(n₁, x)p^x(1−p)^(n₁−x) C(n₂, z−x)p^(z−x)(1−p)^(n₂−z+x); (2) faktorkan p^z(1−p)^(n₁+n₂−z) ke luar tanda sigma; (3) terapkan identitas Vandermonde.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan X₁ ~ Bin(3, 0,4) dan X₂ ~ Bin(2, 0,4) independen. Maka Z ~ Bin(5, 0,4). Peluang Z = 2 adalah C(5,2)(0,4)²(0,6)³ = 10 × 0,16 × 0,216 = 0,3456. Cek manual via konvolusi: C(3,0)C(2,2) + C(3,1)C(2,1) + C(3,2)C(2,0) = 1 + 6 + 3 = 10, dikali 0,03456 = 0,3456. Latihan: hitung P(Z = 3).</p>
  <h4>Batas Cakupan</h4><p>Sifat tertutup ini mutlak menuntut nilai p₁ = p₂ serta independensi antara X₁ dan X₂.</p>
  <h4>Keterkaitan</h4><p>Bab 5.B, Bab 6.B (peluang berbeda). Sumber: Ross (2019/2023) §6.3; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jumlah dua binomial selalu binomial tanpa memeriksa apakah p₁ sama dengan p₂.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Bin(n₁, p₁) + Bin(n₂, p₂) bukan binomial saat p₁ ≠ p₂</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan melalui perbandingan varians bahwa distribusi jumlah dengan peluang berbeda menjadi sebaran Poisson Binomial yang lebih sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa Var(X₁ + X₂) &lt; Var(Bin(n₁ + n₂, p̄)).</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan rata-rata gabungan tetap sama: n₁p₁ + n₂p₂ = (n₁ + n₂)p̄.</li><li>Perhitungan varians memakai ketidaksetaraan Jensen / penguraian selisih kuadrat.</li><li>Implikasi praktis: memakai p̄ rata-rata menghasilkan taksiran ragam yang terlalu besar (overestimation).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>p̄ = (n₁p₁ + n₂p₂)/(n₁ + n₂); Var(Bin(n₁+n₂, p̄)) − Var(X₁+X₂) = [n₁n₂/(n₁+n₂)] (p₁ − p₂)² ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian selisih ragam: jabarkan (n₁+n₂)p̄(1−p̄) − [n₁p₁(1−p₁) + n₂p₂(1−p₂)] dan faktorkan menjadi [n₁n₂/(n₁+n₂)](p₁ − p₂)².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X₁ ~ Bin(10, 0,1) dan X₂ ~ Bin(10, 0,9), E[Z] = 1 + 9 = 10 sama dengan Bin(20, 0,5). Namun Var(X₁+X₂) = 0,9 + 0,9 = 1,80, sedangkan Var(Bin(20, 0,5)) = 5,00 (selisih = [100/20](−0,8)² = 3,20). Latihan: hitung selisih ragam untuk Bin(20, 0,2) + Bin(30, 0,4).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas galat khusus Binomial-Poisson Binomial di luar Le Cam (Bab 3.C).</p>
  <h4>Keterkaitan</h4><p>Bab 6.A, Bab 3.C (Poisson Binomial). Sumber: Ross (2019/2023) §6.3; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata sederhana (p₁ + p₂)/2 lalu memasukkannya ke Bin(n₁ + n₂, p̄); selain salah secara distribusi, ragamnya juga membengkak.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi bersyarat dan hubungan dengan hipergeometrik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sebaran bersyarat X₁ | (X₁ + X₂ = z) pada p₁ = p₂ membentuk sebaran Hipergeometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan P(X₁ = x | X₁ + X₂ = z) dan memaknainya dalam desain uji perbandingan dua proporsi.</p>
  <h4>Poin bahasan</h4><ul><li>Penerapan definisi peluang bersyarat P(X₁=x, X₂=z−x) / P(Z=z).</li><li>Pembatalan sempurna faktor p^z (1−p)^(n₁+n₂−z) sehingga bebas parameter p.</li><li>Kaitan langsung dengan dasar uji eksak Fisher.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P(X₁ = x | X₁ + X₂ = z) = C(n₁, x) C(n₂, z − x) / C(n₁ + n₂, z), x ∈ [max(0, z−n₂), min(n₁, z)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) tulis pembilang sebagai hasil kali PMF dua binomial independen; (2) tulis penyebut sebagai PMF Bin(n₁+n₂, p); (3) coret seluruh faktor p dan (1−p) sehingga tersisa rumus hipergeometrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh Bab 6.A (n₁ = 3, n₂ = 2, p = 0,4), jika diketahui total sukses Z = 2, maka P(X₁ = 1 | Z = 2) = C(3,1)C(2,1)/C(5,2) = 6/10 = 0,60 (bebas dari nilai p = 0,4). Latihan: hitung P(X₁ = 2 | Z = 2) dan verifikasi jumlah peluang sama dengan 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kasus p₁ = p₂; bila p₁ ≠ p₂ muncul distribusi hipergeometrik tak terpusat Fisher (di luar cakupan).</p>
  <h4>Keterkaitan</h4><p>Bab 6.A, Bab 7.C (bandingkan dengan binomial bersyarat pada Poisson). Sumber: Ross (2019/2023) §6.3; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai p tetap memengaruhi peluang bersyarat X₁ | (X₁+X₂ = z) pada hipotesis p₁ = p₂.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung konvolusi langsung untuk p₁ ≠ p₂ kecil</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan PMF eksak jumlah dua binomial independen berbeda peluang ketika n₁ dan n₂ kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun distribusi eksak X₁ + X₂ untuk p₁ ≠ p₂ dengan batas penjumlahan yang benar.</p>
  <h4>Poin bahasan</h4><ul><li>Pemfaktoran suku yang dapat disederhanakan tanpa menggabungkan basis p₁ dan p₂.</li><li>Perbandingan nilai eksak terhadap hampiran Poisson (bila p₁, p₂ kecil).</li><li>Cek momen pertama dan kedua sebagai kontrol ketepatan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P(Z = z) = Σ_{x=max(0, z−n₂)}^{min(n₁, z)} C(n₁, x) p₁^x (1−p₁)^(n₁−x) C(n₂, z−x) p₂^(z−x) (1−p₂)^(n₂−z+x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tentukan tabel PMF masing-masing binomial; (2) terapkan batas x efektif; (3) kalikan dan jumlahkan suku demi suku; (4) audit Σ p_Z(z) = 1 dan Var(Z) = n₁p₁(1−p₁) + n₂p₂(1−p₂).</p>
  <h4>Contoh &amp; latihan</h4><p>Misal X₁ ~ Bin(2, 0,1) dan X₂ ~ Bin(2, 0,3). Untuk z = 1: P(Z=1) = P(X₁=0)P(X₂=1) + P(X₁=1)P(X₂=0) = (0,81)(0,42) + (0,18)(0,49) = 0,3402 + 0,0882 = 0,4284. Bandingkan dengan Pois(λ = 0,8): P(Y=1) = 0,8e^(−0,8) ≈ 0,3595 (selisih besar karena p₂ = 0,3 tidak kecil!). Latihan: hitung P(Z = 0) dan P(Z = 2).</p>
  <h4>Batas Cakupan</h4><p>Untuk n₁, n₂ besar dan p kecil, lebih efisien menggunakan hampiran Poisson (Bab 3.C) atau rekursi numerik.</p>
  <h4>Keterkaitan</h4><p>Bab 6.B, Bab 3.C. Sumber: Ross (2019/2023) §6.3; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus Vandermonde pada p₁ ≠ p₂ sehingga menghasilkan nilai peluang salah.</p>
  </details>
  <details>
  <summary><h3>E. Pemodelan batch produksi dengan dua mesin identik</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konvolusi binomial pada kendali mutu lini paralel berpeluang cacat sama atau berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang total unit cacat melewati ambang inspeksi pada dua mesin paralel.</p>
  <h4>Poin bahasan</h4><ul><li>Skenario peluang cacat sama: gabungan menjadi satu Bin(n₁ + n₂, p).</li><li>Skenario peluang cacat berbeda: perbandingan eksak konvolusi vs hampiran Poisson gabungan.</li><li>Pengambilan keputusan batas tolak (acceptance threshold).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Total cacat D = D₁ + D₂; ambang inspeksi k*; peluang tolak lot = P(D &gt; k*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pemodelan: (1) uji apakah kedua mesin punya p identik; (2) bila sama, pakai Bin(n₁+n₂, p); (3) bila berbeda dan pᵢ ≤ 0,05, gunakan Pois(n₁p₁ + n₂p₂) disertai batas Le Cam n₁p₁² + n₂p₂².</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin A memproduksi 50 unit (p_A = 0,02) dan mesin B memproduksi 50 unit (p_B = 0,02). Total cacat D ~ Bin(100, 0,02). Peluang D = 0 adalah 0,132620, dan batas Le Cam terhadap Pois(2) adalah 0,04 (TV eksak 0,004572). Latihan: jika mesin B naik ke p_B = 0,04, hitung λ total dan batas Le Cam n₁p₁² + n₂p₂².</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan cacat antar-unit di dalam batch saling independen (tanpa cacat serentak akibat bahan baku).</p>
  <h4>Keterkaitan</h4><p>Bab 6.A, Bab 18 (kajian kasus dua lini Poisson). Sumber: Ross (2019/2023) §6.3; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase cacat dua mesin (misal 2% + 4% = 6%) alih-alih menjumlahkan rata-rata jumlah cacat (1 + 2 = 3 unit).</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Konvolusi sebaran Poisson</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan sifat reproduktif penuh sebaran Poisson untuk laju λ₁, λ₂ yang sama maupun berbeda, serta sifat kebalikannya (thinning) dan distribusi bersyarat binomial.</p>
  <details>
  <summary><h3>A. Sifat aditif Pois(λ₁) + Pois(λ₂) = Pois(λ₁ + λ₂)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan langsung melalui ekspansi binomial bahwa jumlah dua peubah Poisson independen selalu berdistribusi Poisson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan PMF Pois(λ₁ + λ₂) dari deret konvolusi diskrit dengan bantuan teorema binomial Newton.</p>
  <h4>Poin bahasan</h4><ul><li>Tidak seperti binomial, parameter λ₁ dan λ₂ boleh berbeda sembarang.</li><li>Penarikan faktor e^(−(λ₁+λ₂))/z! ke luar tanda sigma.</li><li>Penggunaan identitas Σ_{x=0}^z C(z, x) λ₁^x λ₂^(z−x) = (λ₁ + λ₂)^z.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X₁ ~ Pois(λ₁), X₂ ~ Pois(λ₂), X₁ ⊥ X₂ ⇒ Z = X₁ + X₂ ~ Pois(λ₁ + λ₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian: (1) tulis P(Z = z) = Σ_{x=0}^z [e^(−λ₁) λ₁^x / x!] [e^(−λ₂) λ₂^(z−x) / (z−x)!]; (2) kalikan dan bagi dengan z! sehingga muncul C(z, x); (3) terapkan teorema binomial.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika cacat lini 1 adalah X₁ ~ Pois(1,5) dan lini 2 adalah X₂ ~ Pois(2,5) yang independen, maka total Z = X₁ + X₂ ~ Pois(4,0). Peluang Z = 3 adalah e^(−4) · 4³/3! ≈ 0,195367, dan peluang Z = 4 juga 0,195367. Latihan: buktikan secara induksi bahwa Σᵢ₌₁ᵐ Xᵢ ~ Pois(Σ λᵢ).</p>
  <h4>Batas Cakupan</h4><p>Sifat aditif hanya berlaku bila X₁ dan X₂ independen; jika berkorelasi positif, ragam jumlah akan melampaui λ₁ + λ₂.</p>
  <h4>Keterkaitan</h4><p>Bab 5.B, Bab 7.B (evaluasi manual konvolusi). Sumber: Ross (2019/2023) §4.7 &amp; §6.3; Grimmett &amp; Stirzaker (2020) §3.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih X₁ − X₂ juga berdistribusi Poisson; selisih dua Poisson dapat bernilai negatif (sebaran Skellam).</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi numerik suku demi suku konvolusi Poisson</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kesamaan antara jumlah suku konvolusi langsung dan rumus tertutup Pois(λ₁ + λ₂).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan kontribusi tiap pasangan (x₁, x₂) terhadap P(Z = z) untuk menafsirkan skenario sumber kejadian.</p>
  <h4>Poin bahasan</h4><ul><li>Dekomposisi peluang total P(Z = 4) ke semua pasangan (0,4), (1,3), (2,2), (3,1), dan (4,0).</li><li>Kontribusi terbesar jatuh di sekitar proporsi λ₁/(λ₁ + λ₂).</li><li>Manfaat audit numerik dalam mengecek konsistensi pemodelan multi-sumber.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P(X₁ = x, X₂ = z − x) = P(Z = z) · C(z, x) q^x (1 − q)^(z−x) dengan q = λ₁ / (λ₁ + λ₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) hitung P(X₁ = x) untuk x = 0, …, z; (2) hitung P(X₂ = z − x); (3) jumlahkan seluruh produk dan cocokkan dengan P(Pois(λ₁ + λ₂) = z).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ₁ = 1,5, λ₂ = 2,5, dan z = 2: suku (0,2) = 0,22313 × 0,25652 = 0,05724; suku (1,1) = 0,33470 × 0,20521 = 0,06868; suku (2,0) = 0,25102 × 0,08209 = 0,02061. Jumlahnya 0,14653, tepat sama dengan e^(−4) · 4²/2! ≈ 0,146525. Latihan: uraikan lima suku untuk z = 4.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai verifikasi komputasi kecil; untuk z besar langsung gunakan teorema aditif Bab 7.A.</p>
  <h4>Keterkaitan</h4><p>Bab 7.A, Bab 7.C (distribusi bersyarat). Sumber: Ross (2019/2023) §4.7 &amp; §6.3; Grimmett &amp; Stirzaker (2020) §3.8.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan suku antara terlalu dini (2 desimal) sehingga jumlah total melenceng dari nilai rumus tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi bersyarat X₁ | (X₁ + X₂ = z) bersifat binomial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hasil klasik bahwa ketika total kejadian Poisson diketahui bernilai z, pembagian ke sumber pertama mengikuti Binomial(z, λ₁/(λ₁ + λ₂)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang bersyarat asal kejadian di antara beberapa aliran Poisson independen.</p>
  <h4>Poin bahasan</h4><ul><li>Pembatalan faktor e^(−(λ₁+λ₂))/z! saat membagi peluang gabungan dengan PMF total.</li><li>Proporsi laju q = λ₁ / (λ₁ + λ₂) sebagai peluang sukses setiap kejadian berasal dari sumber 1.</li><li>Kaitan langsung dengan alokasi sumber daya dan pelacakan akar masalah (root cause).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X₁ | (X₁ + X₂ = z) ~ Bin(z, q), q = λ₁ / (λ₁ + λ₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) tulis P(X₁ = x, X₂ = z − x) / P(X₁ + X₂ = z); (2) sederhanakan faktorial menjadi C(z, x); (3) bentuk pangkat menjadi q^x (1 − q)^(z−x).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dua lini cacat X₁ ~ Pois(1,5) dan X₂ ~ Pois(2,5), jika inspeksi menemukan total Z = 4 unit cacat, peluang tepat 2 unit berasal dari lini 1 adalah P(X₁ = 2 | Z = 4) = C(4, 2) (1,5/4)² (2,5/4)² = 6 × 0,140625 × 0,390625 = 0,329590. Latihan: hitung E[X₁ | Z = 4] dan Var(X₁ | Z = 4).</p>
  <h4>Batas Cakupan</h4><p>Bila terdapat m &gt; 2 sumber Poisson independen, sebaran bersyaratnya menjadi Multinomial(z; q₁, …, qₘ).</p>
  <h4>Keterkaitan</h4><p>Bab 7.A, Bab 6.C (bandingkan dengan hipergeometrik pada binomial). Sumber: Ross (2019/2023) §4.7 &amp; §6.3; Grimmett &amp; Stirzaker (2020) §3.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap X₁ tetap Poisson(1,5) setelah diketahui X₁ + X₂ = 4; pengkondisian membatasi dukungan X₁ ke {0, 1, 2, 3, 4}.</p>
  </details>
  <details>
  <summary><h3>D. Penipisan (thinning) sebagai kebalikan konvolusi Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemisahan satu aliran Poisson(λ) menjadi dua aliran independen Poisson(λp) dan Poisson(λ(1−p)) lewat seleksi acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan independensi antara jumlah kejadian tipe 1 dan tipe 2 setelah proses thinning.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi thinning: setiap kejadian dari Z ~ Pois(λ) diklasifikasikan ke tipe 1 dengan peluang p secara independen.</li><li>Bukti cepat: P(X₁ = a, X₂ = b) terfaktorkan sempurna menjadi PMF Pois(λp) × PMF Pois(λ(1−p)).</li><li>Kontras mengejutkan dengan binomial: pada Z tetap, X₁ dan X₂ berkorelasi −1; pada Z Poisson, X₁ dan X₂ justru independen!</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Z ~ Pois(λ); X₁ | Z ~ Bin(Z, p); X₂ = Z − X₁ ⇒ X₁ ~ Pois(λp), X₂ ~ Pois(λ(1−p)), X₁ ⊥ X₂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: tulis P(X₁ = a, X₂ = b) = P(Z = a+b) · C(a+b, a) p^a (1−p)^b, lalu pisahkan e^(−λ) menjadi e^(−λp) · e^(−λ(1−p)) dan faktorial (a+b)! dicoret.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah situs menerima pengunjung sesuai Pois(100) per jam; 30% di antaranya melakukan klik beli. Maka pembeli X₁ ~ Pois(30) dan non-pembeli X₂ ~ Pois(70) bersifat saling independen! Peluang tidak ada pembeli sekaligus ada tepat 70 non-pembeli cukup dikalikan langsung. Latihan: terapkan thinning 3 kategori dengan peluang (0,2; 0,5; 0,3).</p>
  <h4>Batas Cakupan</h4><p>Independensi thinning gugur jika peluang seleksi p bergantung pada total Z atau saling memengaruhi antar-kejadian.</p>
  <h4>Keterkaitan</h4><p>Bab 7.C, Bab 18 (kajian kasus dua lini). Sumber: Ross (2019/2023) §4.7 &amp; §6.3; Grimmett &amp; Stirzaker (2020) §3.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mengetahui X₂ = 70 menurunkan ekspektasi X₁ pada aliran Poisson; karena sifat thinning, E[X₁ | X₂ = 70] tetap 30.</p>
  </details>
  <details>
  <summary><h3>E. Superposisi laju konstan dan perbedaan skala waktu</h3></summary>
  <p><strong>Catatan:</strong> Menangani penjumlahan dua peubah Poisson yang diamati pada durasi waktu berbeda t₁ dan t₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyamakan satuan waktu pengamatan sebelum menjumlahkan parameter laju λ.</p>
  <h4>Poin bahasan</h4><ul><li>Skala Poisson terhadap panjang selang: jika laju per jam adalah r, maka jumlah dalam t jam adalah Pois(rt).</li><li>Superposisi aliran dengan satuan berbeda (per menit vs per jam).</li><li>Peringatan terhadap penjumlahan laju r₁ + r₂ sebelum menyamakan durasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X₁ ~ Pois(r₁ t₁); X₂ ~ Pois(r₂ t₂); Z = X₁ + X₂ ~ Pois(r₁ t₁ + r₂ t₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyamaan satuan: (1) identifikasi laju rᵢ dan satuan waktu masing-masing; (2) konversi ke satuan bersama; (3) kalikan dengan durasi pengamatan tᵢ; (4) jumlahkan λ_total = r₁t₁ + r₂t₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Server A menerima rata-rata 0,2 galat/menit selama 15 menit (λ₁ = 3), dan server B menerima 6 galat/jam selama 30 menit (λ₂ = 3). Maka total galat Z ~ Pois(6), bukan Pois(6,2). Latihan: hitung P(Z ≤ 2) untuk sistem tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk laju homogen (konstan sepanjang selang); proses Poisson tak homogen memerlukan integral ∫ r(t) dt.</p>
  <h4>Keterkaitan</h4><p>Bab 7.A, Bab 15 (soal klaim kecil). Sumber: Ross (2019/2023) §4.7 &amp; §6.3; Grimmett &amp; Stirzaker (2020) §3.8.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan angka laju berbeda satuan waktu secara langsung tanpa konversi terlebih dahulu.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Konvolusi sebaran kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan formula integral konvolusi untuk peubah acak kontinu independen dan melatih ketelitian penentuan batas integrasi kasus per kasus (piecewise).</p>
  <details>
  <summary><h3>A. Derivasi integral konvolusi dari CDF gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus f_Z(z) = ∫_{−∞}^{∞} f_X(x) f_Y(z − x) dx dengan mendiferensiasi P(X + Y ≤ z).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan PDF hasil jumlah dua peubah kontinu independen melalui integral lipat dua dan teorema dasar kalkulus.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan CDF: F_Z(z) = ∫_{−∞}^{∞} [∫_{−∞}^{z−x} f_Y(y) dy] f_X(x) dx = ∫_{−∞}^{∞} F_Y(z − x) f_X(x) dx.</li><li>Diferensiasi terhadap z di bawah tanda integral (aturan Leibniz).</li><li>Bentuk setara komutatif: ∫ f_Y(y) f_X(z − y) dy.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>F_Z(z) = ∫_{−∞}^{∞} f_X(x) F_Y(z − x) dx; f_Z(z) = (f_X * f_Y)(z) = ∫_{−∞}^{∞} f_X(x) f_Y(z − x) dx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah derivasi: (1) gambarkan setengah bidang {x + y ≤ z}; (2) integralkan y dari −∞ hingga z − x; (3) turunkan terhadap z untuk memperoleh d/dz F_Y(z − x) = f_Y(z − x).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika X, Y ~ Exp(1) independen, f_X(x) = e^(−x) (x ≥ 0) dan F_Y(y) = 1 − e^(−y) (y ≥ 0). Maka F_Z(z) = ∫_0^z e^(−x)(1 − e^(−(z−x))) dx = 1 − e^(−z) − z e^(−z). Turunannya memberi f_Z(z) = z e^(−z) untuk z ≥ 0. Latihan: turunkan kembali f_Z(z) memakai bentuk integral f_Z(z) langsung.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengasumsikan X dan Y memiliki PDF kontinu bagian demi bagian; untuk campuran diskrit-kontinu perlu pemisahan kasus.</p>
  <h4>Keterkaitan</h4><p>Bab 4.B, Bab 8.B (batas integral fungsi indikator). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §4.8.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan f_X(x) f_Y(z − x) terhadap z alih-alih terhadap x; variabel dummy integrasi harus selalu x (atau y), bukan z.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan batas integral dengan fungsi indikator</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metode pertidaksamaan ganda dan fungsi indikator 𝟙(a ≤ x ≤ b) untuk mencegah kesalahan batas integral kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan batas integrasi akurat [max(a, z−d), min(b, z−c)] dan memisahkannya ke interval kasus z.</p>
  <h4>Poin bahasan</h4><ul><li>Penulisan f_X(x) = g(x) 𝟙(a ≤ x ≤ b) dan f_Y(z−x) = h(z−x) 𝟙(c ≤ z−x ≤ d).</li><li>Pemecahan kasus berdasarkan pergeseran z − d terhadap a dan z − c terhadap b.</li><li>Sketsa segmen garis atau irisan persegi panjang pada bidang (x, z).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>𝟙(A) = 1 jika A benar, 0 jika salah; batas aktif: max(a, z − d) ≤ x ≤ min(b, z − c), hanya tak kosong bila max ≤ min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur 4 langkah: (1) tulis dua pertidaksamaan dukungan dalam x; (2) gambar daerah dukungan pada bidang (x, z) dengan sumbu z horizontal dan x vertikal; (3) tarik garis vertikal pada tiap titik sudut untuk membagi interval z; (4) integralkan pada tiap interval.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X ~ U(0, 1) dan Y ~ U(0, 2): syaratnya 0 ≤ x ≤ 1 dan z − 2 ≤ x ≤ z. Garis sudut terjadi pada z = 0, 1, 2, 3. Interval aktif: (i) 0 ≤ z ≤ 1 memberi ∫_0^z ½ dx = z/2; (ii) 1 &lt; z ≤ 2 memberi ∫_0^1 ½ dx = ½; (iii) 2 &lt; z ≤ 3 memberi ∫_{z−2}^1 ½ dx = (3−z)/2. Latihan: cek luas total trapesium sama dengan 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik Jacobian umum untuk transformasi tak linier dua dimensi (U, V) = g(X, Y).</p>
  <h4>Keterkaitan</h4><p>Bab 8.A, Bab 9 (jumlah peubah seragam). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §4.8.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kapan batas bawah melebihi batas atas sehingga menghasilkan nilai PDF negatif pada interval z di luar dukungan.</p>
  </details>
  <details>
  <summary><h3>C. Konvolusi dua fungsi kepadatan sepotong-sepotong</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemecahan integral ketika salah satu atau kedua PDF asal berbentuk piecewise (misalnya segitiga atau eksponensial terpotong).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kekontinuan dan batas integral di titik pergantian rumus.</p>
  <h4>Poin bahasan</h4><ul><li>Pemisahan dukungan f_X dan f_Y menjadi beberapa sub-interval.</li><li>Sifat penghalusan: bila f_X dan f_Y memiliki lompatan diskontinu, hasil konvolusi f_X * f_Y selalu kontinu.</li><li>Pengecekan batas kiri dan kanan di titik sambung z.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>lim_{z→z₀⁻} f_Z(z) = lim_{z→z₀⁺} f_Z(z) sebagai uji sambungan wajib.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) bagi bidang (x, y) menjadi petak-petak persegi panjang sesuai potongan rumus; (2) identifikasi petak yang dilewati garis x + y = z; (3) integralkan terpisah per petak lalu jumlahkan; (4) uji nilai di titik sambung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh U(0,1) * U(0,2) di Bab 8.B, cek sambungan: di z = 1, dari kiri z/2 = 0,5 dan dari kanan 0,5; di z = 2, dari kiri 0,5 dan dari kanan (3−2)/2 = 0,5. Keduanya kontinu mulus. Latihan: periksa apakah turunan f_Z'(z) ikut kontinu di z = 1 dan z = 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas kasus 2–3 potongan sederhana agar tetap dapat dihitung analitik.</p>
  <h4>Keterkaitan</h4><p>Bab 8.B, Bab 9.C (Irwin-Hall orde 3). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §4.8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan titik sambung saat menyusun rumus piecewise; ketidakcocokan limit kiri dan kanan langsung menandakan salah batas integral.</p>
  </details>
  <details>
  <summary><h3>D. Uji kewajaran dan normalisasi pada PDF hasil konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan empat uji analitis untuk memverifikasi keabsahan PDF kontinu hasil konvolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa non-negativitas, integral total sama dengan 1, rata-rata, dan ragam dari PDF hasil konvolusi.</p>
  <h4>Poin bahasan</h4><ul><li>Uji non-negatif f_Z(z) ≥ 0 di seluruh dukungan.</li><li>Uji normalisasi ∫ f_Z(z) dz = 1.</li><li>Uji kekontinuan di titik sambung serta E[Z] = E[X] + E[Y] dan Var(Z) = Var(X) + Var(Y).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>∫_{supp(Z)} f_Z(z) dz = 1; E[Z] = ∫ z f_Z(z) dz; Var(Z) = ∫ (z − E[Z])² f_Z(z) dz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan audit: (1) cek f_Z(z) = 0 di batas luar dukungan bila asal terbatas; (2) cek nilai sambungan; (3) integralkan tiap potongan dan jumlahkan; (4) hitung E[Z] dan bandingkan dengan E[X] + E[Y].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada U(0,1) * U(0,2): integral = ∫_0^1 (z/2) dz + ∫_1^2 (1/2) dz + ∫_2^3 ((3−z)/2) dz = 1/4 + 1/2 + 1/4 = 1. Karena simetris di z = 1,5, E[Z] = 1,5 = 0,5 + 1,0. Latihan: hitung Var(Z) secara langsung dan cocokkan dengan 1/12 + 4/12 = 5/12.</p>
  <h4>Batas Cakupan</h4><p>Hanya uji konsistensi; tidak menggantikan verifikasi langkah integrasi tiap interval.</p>
  <h4>Keterkaitan</h4><p>Bab 8.C, Bab 11 (tabel hasil konvolusi). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §4.8.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi satu rumus integral saja untuk seluruh dukungan lalu menyimpulkan normalisasi gagal karena lupa potongan kedua.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan metode konvolusi langsung vs transformasi Jacobian</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca memilih alat tercepat antara integral konvolusi, metode CDF langsung, atau fungsi pembangkit momen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan teknik hitung paling hemat untuk tiap pasangan sebaran kontinu.</p>
  <h4>Poin bahasan</h4><ul><li>Kapan integral konvolusi paling cepat: dua peubah berbeda keluarga dengan dukungan terbatas.</li><li>Kapan MGF/fungsi pembangkit paling cepat: penjumlahan n ≥ 3 peubah sekeluarga (Normal, Gamma, Poisson, Binomial).</li><li>Kapan metode Jacobian berguna: ketika perlu distribusi gabungan (X + Y, X/(X+Y)).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan: 2 peubah sederhana → konvolusi; n peubah aditif → MGF (Bab 17); rasio dan jumlah → Jacobian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pilih praktis: mulai dari sifat reproduktif yang sudah diketahui; jika bukan keluarga aditif, cek MGF; jika bentuk dukungan terbatas seperti seragam, gunakan integral konvolusi atau sketsa CDF.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menjumlahkan 4 peubah independen Exp(2), integral konvolusi langsung butuh 3 kali integrasi berulang, sedangkan MGF langsung memberi (2/(2−t))⁴ yang dikenal sebagai Gamma(4, 2) dalam satu baris! Latihan: pilih metode tercepat untuk (a) U(0,1)+U(0,1), (b) N(1,4)+N(3,5), (c) Exp(1)+U(0,1).</p>
  <h4>Batas Cakupan</h4><p>Metode Jacobian lengkap tidak diturunkan di sini dan hanya dijadikan pembanding pemilihan alat.</p>
  <h4>Keterkaitan</h4><p>Bab 8.A, Bab 17 (fungsi pembangkit). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §4.8.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan integral konvolusi lipat banyak untuk jumlah 5 peubah Gamma atau Normal sehingga membuang waktu dan rawan salah tanda.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Jumlah peubah seragam</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji secara mendalam konvolusi peubah acak seragam kontinu: sebaran segitiga (n = 2), trapesium (rentang berbeda), dan sebaran Irwin-Hall (n = 3) sebagai ilustrasi visual nyata teorema batas pusat.</p>
  <details>
  <summary><h3>A. Konvolusi dua seragam identik U(0,1) + U(0,1)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDF dan CDF distribusi segitiga (Irwin-Hall orde 2) pada selang [0, 2].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung peluang selang untuk jumlah dua peubah U(0, 1) independen.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus PDF segitiga: f(z) = z untuk 0 ≤ z ≤ 1, dan 2 − z untuk 1 &lt; z ≤ 2.</li><li>Rumus CDF: F(z) = z²/2 untuk 0 ≤ z ≤ 1, dan 1 − (2−z)²/2 untuk 1 &lt; z ≤ 2.</li><li>Nilai momen: E[Z] = 1 dan Var(Z) = 1/6 ≈ 0,166667.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X, Y ~ U(0, 1) independen; Z = X + Y ~ Segitiga(0, 2, 1); f_Z(z) = 1 − |z − 1| untuk z ∈ [0, 2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan peluang: (1) periksa apakah selang [a, b] melintasi titik puncak z = 1; (2) jika tidak, pakai rumus CDF satu sisi; (3) jika ya, pecah di z = 1 atau gunakan komplemen 1 − F(a) − (1 − F(b)).</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang P(Z ≤ 0,5) = (0,5)²/2 = 0,125. Karena simetris, P(Z ≥ 1,5) = 0,125, sehingga P(0,5 ≤ Z ≤ 1,5) = 1 − 0,25 = 0,75. Bandingkan dengan dua seragam pada [0, 2]: luas tengahnya juga 75%. Latihan: hitung P(0,2 ≤ Z ≤ 0,8) dan P(Z &gt; 1,2).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk rentang identik [0, 1]; penskalaan ke [a, b] mengikuti transformasi linier Z_baru = 2a + (b−a)Z.</p>
  <h4>Keterkaitan</h4><p>Bab 8.B, Bab 9.B (rentang berbeda). Sumber: Grimmett &amp; Stirzaker (2020) §4.8; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap P(0,5 ≤ Z ≤ 1,5) sama dengan 0,5 seperti sebaran seragam; karena memuncak di 1, peluang di setengah interval tengah jauh lebih besar (0,75).</p>
  </details>
  <details>
  <summary><h3>B. Konvolusi dua seragam berbeda rentang (trapesium)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rumus umum jumlah U(0, a) + U(0, b) dengan 0 &lt; a ≤ b dan menganalisis daerah plateau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan tinggi puncak 1/b dan tiga zona trapesium untuk sembarang 0 &lt; a ≤ b.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk naik linier pada [0, a]: f(z) = z/(ab).</li><li>Plateau mendatar pada [a, b]: f(z) = 1/b.</li><li>Bentuk turun linier pada [b, a + b]: f(z) = (a + b − z)/(ab).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X ~ U(0, a), Y ~ U(0, b), 0 &lt; a ≤ b; dukungan Z = [0, a + b]; tinggi plateau h = 1/b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: (1) pastikan urutan a ≤ b; (2) tentukan tiga interval [0, a], [a, b], [b, a+b]; (3) cek luas total = ½ah + (b−a)h + ½ah = bh = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk U(0, 1) + U(0, 3) (a = 1, b = 3): tinggi plateau h = 1/3; pada [0, 1], f(z) = z/3; pada [1, 3], f(z) = 1/3; pada [3, 4], f(z) = (4−z)/3. Peluang jatuh di daerah plateau adalah 2 × 1/3 = 2/3. Latihan: hitung P(Z ≤ 0,5) dan P(Z ≥ 3,2).</p>
  <h4>Batas Cakupan</h4><p>Jika salah satu ujung bukan nol, mis. U(c, c+a) + U(d, d+b), cukup geser z sebesar c + d.</p>
  <h4>Keterkaitan</h4><p>Bab 9.A, Bab 5.D (analogi diskrit trapesium). Sumber: Grimmett &amp; Stirzaker (2020) §4.8; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Memakai tinggi 1/a alih-alih 1/b untuk daerah plateau; luas akan melebihi 1 bila a &lt; b.</p>
  </details>
  <details>
  <summary><h3>C. Jumlah tiga peubah seragam (Irwin-Hall orde 3)</h3></summary>
  <p><strong>Catatan:</strong> Mengonvolusi hasil segitiga Bab 9.A dengan satu peubah U(0, 1) lagi untuk membentuk kurva lonceng kuadratik sepotong-sepotong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan mengevaluasi tiga cabang PDF Irwin-Hall untuk n = 3 pada [0, 3].</p>
  <h4>Poin bahasan</h4><ul><li>Cabang 1 (0 ≤ z ≤ 1): f₃(z) = z²/2.</li><li>Cabang 2 (1 &lt; z ≤ 2): f₃(z) = (3 − 2(z − 1,5)²)/2 = −z² + 3z − 3/2.</li><li>Cabang 3 (2 &lt; z ≤ 3): f₃(z) = (3 − z)²/2.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S₃ = U₁ + U₂ + U₃; dukungan [0, 3]; E[S₃] = 1,5; Var(S₃) = 3/12 = 0,25; σ = 0,5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) bagi [0, 3] menjadi tiga interval satuan; (2) periksa titik sambung z = 1 dan z = 2 (nilai f₃(1) = f₃(2) = 0,5); (3) cek puncak di z = 1,5 (f₃(1,5) = 0,75).</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang P(S₃ ≤ 1) = ∫_0^1 (z²/2) dz = 1/6 ≈ 0,166667. Secara simetris P(S₃ ≥ 2) = 1/6, sehingga P(1 ≤ S₃ ≤ 2) = 4/6 ≈ 0,666667. Bandingkan dengan hampiran normal N(1,5; 0,25): P(1 ≤ Z ≤ 2) = P(|N| ≤ 1) ≈ 0,6827 (selisih hanya 0,016!). Latihan: buktikan f₃'(z) kontinu di z = 1 dan z = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus inklusi-eksklusi umum Irwin-Hall untuk n ≥ 4.</p>
  <h4>Keterkaitan</h4><p>Bab 9.A, Bab 9.D (jembatan ke CLT). Sumber: Grimmett &amp; Stirzaker (2020) §4.8; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menulis −(z−1,5)² + 0,75 tanpa mengecek koefisien; uji cepat di z = 1 memberi −0,25 + 0,75 = 0,50 (benar), sedangkan puncak di z = 1,5 memberi 0,75.</p>
  </details>
  <details>
  <summary><h3>D. Konvergensi cepat jumlah seragam menuju kurva normal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara kuantitatif PDF dan peluang ekor Irwin-Hall n = 2, 3, 4 terhadap hampiran normal baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan seberapa cepat kemulusan dan ketepatan hampiran normal meningkat hanya dengan sedikit penjumlahan seragam.</p>
  <h4>Poin bahasan</h4><ul><li>Perkembangan derajat kelancaran: n = 1 (diskontinu), n = 2 (kontinu C⁰), n = 3 (halus C¹), n = 4 (C²).</li><li>Perbandingan kurtosis berlebih: n = 1 (−1,2), n = 2 (−0,6), n = 3 (−0,4), n = 12 (−0,1).</li><li>Asal-usul trik klasik pembangkitan angka normal hampiran: jumlah 12 peubah U(0,1) dikurangi 6.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Z_n = (S_n − n/2) / √(n/12); untuk n = 12, Var(S₁₂) = 12/12 = 1 dan E[S₁₂] = 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) hitung E[S_n] = n/2 dan σ_n = √(n/12); (2) bandingkan P(S_n ≤ x) dengan Φ((x − n/2)/σ_n); (3) perhatikan bahwa pada ekor |z| &gt; √(3n) nilai eksak tepat nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12, S₁₂ − 6 memiliki rata-rata 0 dan varians 1, tetapi dukungannya terbatas pada [−6, 6] sehingga peluang ekor ekstrem di luar ±6 selalu nol (tidak cocok untuk simulasi ekor 7σ). Pada n = 3, selisih P(|S₃−1,5| ≤ 0,5) terhadap normal hanya 0,0160. Latihan: hitung kurtosis berlebih −1,2/n untuk n = 6 dan n = 12.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan umum CLT dan koreksi normal berada di Buku 20; di sini hanya ditunjukkan dari sisi konvolusi.</p>
  <h4>Keterkaitan</h4><p>Bab 9.C, Buku 20 (CLT). Sumber: Grimmett &amp; Stirzaker (2020) §4.8; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Memakai trik Σ₁₂ Uᵢ − 6 untuk simulasi risiko ekstrem 6σ; dukungan terbatas memotong ekor distribusi secara artifisial.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi toleransi perakitan komponen mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan jumlah peubah seragam pada penumpukan toleransi dimensi (stack-up tolerance) dari 2–3 komponen independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan analisis batas terburuk (worst-case) terhadap peluang melewati toleransi memakai distribusi konvolusi.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan toleransi terburuk ±(t₁ + t₂) vs peluang aktual melewati batas desain.</li><li>Contoh dua atau tiga poros/bushing dengan kesalahan potong seragam independen.</li><li>Penghematan biaya manufaktur dengan memahami peluang ekor segitiga/Irwin-Hall.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>L_tot = L₁ + L₂; deviasi Δ = (L₁ − μ₁) + (L₂ − μ₂) ∈ [−(t₁+t₂), t₁+t₂].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) geser pusat ke 0 dengan Δᵢ ~ U(−tᵢ, tᵢ); (2) hitung batas kritis toleransi c; (3) gunakan CDF segitiga (2 komponen) atau Irwin-Hall (3 komponen) untuk memperoleh P(|Δ| &gt; c).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua komponen masing-masing bertoleransi seragam ±1 mm (jadi Δᵢ ~ U(−1, 1), rentang total ±2 mm). Bila batas rakitan ketat adalah ±1,5 mm, analisis terburuk menganggap bisa gagal, padahal peluang aktual P(|Δ| &gt; 1,5) = 2 × [(2 − 1,5)² / (2 × 2)] = 2 × 0,0625 = 0,125 (12,5% gagal, 87,5% lolos). Latihan: hitung peluang gagal jika batas dilonggarkan ke ±1,8 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila kesalahan potong tiap komponen saling independen dan berdistribusi seragam.</p>
  <h4>Keterkaitan</h4><p>Bab 9.A, Bab 9.C. Sumber: Grimmett &amp; Stirzaker (2020) §4.8; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang deviasi melampaui 75% dari batas terburuk adalah 25%; pada segitiga, peluang di luar 75% batas hanya (0,25)² = 6,25% per sisi (total 12,5%).</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Jumlah peubah eksponensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konvolusi waktu tunggu kontinu: jumlah peubah eksponensial berlaju sama yang membentuk sebaran Erlang/Gamma serta kasus laju berbeda (hipoeksponensial).</p>
  <details>
  <summary><h3>A. Konvolusi dua eksponensial berlaju sama menjadi Erlang(2, λ)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDF dan CDF jumlah dua waktu tunggu independen T₁, T₂ ~ Exp(λ) secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kepadatan dan peluang kumulatif Erlang(2, λ) serta menafsirkan hubungannya dengan proses Poisson.</p>
  <h4>Poin bahasan</h4><ul><li>PDF Erlang(2, λ): f_S(s) = λ² s e^(−λs) untuk s ≥ 0.</li><li>CDF Erlang(2, λ): F_S(s) = 1 − e^(−λs)(1 + λs).</li><li>Kaitan langsung: P(T₁ + T₂ &gt; s) = P(N(s) ≤ 1) = e^(−λs) + λs e^(−λs).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T₁, T₂ ~ Exp(λ) independen; S = T₁ + T₂ ~ Erlang(2, λ) = Gamma(2, λ); E[S] = 2/λ; Var(S) = 2/λ².</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung f_S(s) = ∫_0^s λe^(−λx) · λe^(−λ(s−x)) dx = λ² e^(−λs) ∫_0^s dx = λ² s e^(−λs); (2) gunakan rumus survival tertutup e^(−λs)(1 + λs) untuk menghindari integrasi parsial berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 0,5 per jam (rata-rata tiap komponen 2 jam), S = T₁ + T₂ punya E[S] = 4 jam dan σ = √8 ≈ 2,8284 jam. Pada s = 2 jam: f_S(2) = 0,25 × 2 × e^(−1) ≈ 0,183940, F_S(2) = 1 − 2e^(−1) ≈ 0,264241, dan P(S &gt; 2) ≈ 0,735759. Pada s = 6 jam: P(S &gt; 6) = 4e^(−3) ≈ 0,199148. Latihan: hitung f_S(4) dan P(S &gt; 4).</p>
  <h4>Batas Cakupan</h4><p>Pastikan konvensi parameter λ (laju, rata-rata 1/λ) tidak tertukar dengan parameter skala θ = 1/λ.</p>
  <h4>Keterkaitan</h4><p>Bab 8.A, Bab 10.B (perluasan ke n peubah). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §4.8.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan jumlah dua Exp(λ) dengan Exp(λ/2); meskipun rata-ratanya sama-sama 2/λ, varians Exp(λ/2) adalah 4/λ² (dua kali terlalu besar!).</p>
  </details>
  <details>
  <summary><h3>B. Perluasan ke n peubah: sebaran Erlang(n, λ) dan Gamma(n, λ)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara induksi matematika bahwa jumlah n peubah Exp(λ) independen berdistribusi Erlang(n, λ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus PDF dan survival Erlang(n, λ) untuk menghitung keandalan sistem cadangan dingin (cold standby).</p>
  <h4>Poin bahasan</h4><ul><li>Langkah induksi: konvolusi Erlang(k, λ) dengan Exp(λ) menghasilkan faktor s^k/k!.</li><li>Rumus survival via jumlah Poisson: P(S_n &gt; s) = e^(−λs) Σ_{j=0}^{n−1} (λs)^j / j!.</li><li>Perbedaan bentuk: Erlang memiliki parameter bentuk bilangan bulat positif n, Gamma memperluasnya ke α &gt; 0 real.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S_n = Σᵢ₌₁ⁿ Tᵢ ~ Erlang(n, λ); f(s) = λ^n s^(n−1) e^(−λs) / (n−1)!; E[S_n] = n/λ; Var(S_n) = n/λ².</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi sistem cold standby n komponen: (1) identifikasi laju gagal λ; (2) tentukan waktu misi s; (3) gunakan deret Poisson e^(−λs) Σ_{j=0}^{n−1} (λs)^j/j! untuk peluang sistem tetap hidup melewati s.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga pompa cadangan dingin (n = 3) masing-masing memiliki Tᵢ ~ Exp(0,5) per tahun (rata-rata hidup 2 tahun). Peluang sistem bertahan lebih dari s = 4 tahun (λs = 2) adalah e^(−2)(1 + 2 + 2²/2!) = 5e^(−2) ≈ 0,676676. Latihan: hitung peluang bertahan &gt; 6 tahun untuk n = 3.</p>
  <h4>Batas Cakupan</h4><p>Model cold standby mengasumsikan komponen cadangan tidak mengalami degradasi sebelum diaktifkan.</p>
  <h4>Keterkaitan</h4><p>Bab 10.A, Bab 10.C (laju berbeda). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §4.8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktorial n! di penyebut PDF Erlang(n, λ); penyebut yang benar adalah (n−1)! = Γ(n).</p>
  </details>
  <details>
  <summary><h3>C. Jumlah dua eksponensial berbeda laju (hipoeksponensial)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDF dan CDF T₁ + T₂ ketika T₁ ~ Exp(λ₁) dan T₂ ~ Exp(λ₂) dengan λ₁ ≠ λ₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung distribusi hipoeksponensial dua tahap dan memeriksa limitnya saat λ₂ → λ₁.</p>
  <h4>Poin bahasan</h4><ul><li>Integrasi eksponensial: f_S(s) = [λ₁λ₂/(λ₂ − λ₁)] (e^(−λ₁s) − e^(−λ₂s)).</li><li>CDF tertutup: F_S(s) = 1 − [λ₂ e^(−λ₁s) − λ₁ e^(−λ₂s)] / (λ₂ − λ₁).</li><li>Pemeriksaan konsistensi: dengan aturan L'Hôpital saat λ₂ → λ₁, rumus kembali menjadi Erlang(2, λ₁).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>T₁ ~ Exp(λ₁), T₂ ~ Exp(λ₂), λ₁ ≠ λ₂; S = T₁ + T₂; E[S] = 1/λ₁ + 1/λ₂; Var(S) = 1/λ₁² + 1/λ₂².</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) urutkan λ₁ &lt; λ₂ agar penyebut (λ₂ − λ₁) positif; (2) periksa di s = 0 harus f_S(0) = 0; (3) substitusi nilai s ke rumus PDF/CDF.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ₁ = 1 dan λ₂ = 2: f_S(s) = 2(e^(−s) − e^(−2s)) dan F_S(s) = 1 − 2e^(−s) + e^(−2s). Pada s = 0,5: f_S(0,5) ≈ 0,477302 dan F_S(0,5) ≈ 0,154818. Pada s = 1,0: f_S(1) ≈ 0,465088 dan F_S(1) ≈ 0,399576. Pada s = 2,0: f_S(2) ≈ 0,234039 dan F_S(2) ≈ 0,747645. Latihan: cari nilai puncak (modus) f_S(s).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas 2 tahap; perluasan n tahap berbeda laju memakai pecahan parsial (partial fractions).</p>
  <h4>Keterkaitan</h4><p>Bab 10.A, Bab 10.D (sifat tanpa memori). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §4.8.</p>
  <h4>Kesalahan umum</h4><p>Membagi nol saat λ₁ = λ₂; selalu cek apakah kedua laju sama sebelum menerapkan rumus hipoeksponensial.</p>
  </details>
  <details>
  <summary><h3>D. Hilangnya sifat tanpa memori pada hasil jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa Erlang(2, λ) memiliki laju bahaya (hazard rate) yang menaik, berbeda dari eksponensial yang konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara matematis bahwa sifat tanpa memori hanya dimiliki eksponensial tunggal dan tidak bertahan setelah konvolusi.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi laju bahaya h(s) = f_S(s) / (1 − F_S(s)).</li><li>Untuk Erlang(2, λ): h(s) = λ²s / (1 + λs), mulai dari 0 lalu naik monoton mendekati λ.</li><li>Interpretasi fisik: sistem cadangan memiliki mekanisme peringatan satu tahap sehingga umur panjang yang sudah dilewati meningkatkan risiko komponen terakhir sedang berjalan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>h_Exp(s) = λ (konstan); h_Erlang2(s) = λ²s / (1 + λs) (naik monoton menuju λ saat s → ∞).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian tak memiliki memori: bandingkan P(S &gt; s + t | S &gt; s) terhadap P(S &gt; t); untuk s &gt; 0, ketidaksamaan menunjukkan distribusi bergantung pada usia s.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Erlang(2, 0,5): h(0) = 0; h(2) = 0,25 × 2 / (1 + 1) = 0,25 per jam; h(6) = 0,25 × 6 / (1 + 3) = 0,375 per jam; limit asimtotiknya 0,5 per jam. Latihan: hitung P(S &gt; 4 | S &gt; 2) dan bandingkan dengan P(S &gt; 2).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fungsi hazard umum dan pemodelan Weibull masuk ranah keandalan teknik (Bidang 02/04).</p>
  <h4>Keterkaitan</h4><p>Bab 10.A, Bab 12 (kesalahan umum konvolusi). Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §4.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap S = T₁ + T₂ tetap tanpa memori hanya karena kedua komponen pembentuknya masing-masing tanpa memori.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan waktu tunggu seri vs paralel (min/maks)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dengan tegas distribusi jumlah T₁ + T₂ (sistem cadangan dingin) dari min(T₁, T₂) (sistem seri) dan max(T₁, T₂) (sistem paralel aktif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan tiga arsitektur keandalan dasar dan menghitung rata-rata umur hidup masing-masing.</p>
  <h4>Poin bahasan</h4><ul><li>Sistem seri: T_seri = min(T₁, T₂) ~ Exp(λ₁ + λ₂), E = 1/(λ₁ + λ₂).</li><li>Sistem paralel aktif: T_par = max(T₁, T₂), E = 1/λ₁ + 1/λ₂ − 1/(λ₁ + λ₂).</li><li>Sistem cadangan dingin (konvolusi): T_standby = T₁ + T₂, E = 1/λ₁ + 1/λ₂.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Urutan pasti: T_seri ≤ T_par ≤ T_standby untuk semua realisasi T₁, T₂ ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah memilih model: tanyakan apakah kedua komponen bekerja bersamaan hingga keduanya gagal (maksimum), berhenti saat salah satu gagal (minimum), atau komponen kedua baru menyala setelah yang pertama gagal (konvolusi/jumlah).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua komponen identik Exp(0,5) (rata-rata 2 jam masing-masing): E[min] = 1 jam, E[max] = 3 jam, dan E[T₁ + T₂] = 4 jam! Terlihat cadangan dingin memberi tambahan 1 jam umur harapan dibanding paralel aktif. Latihan: hitung ketiganya untuk λ₁ = 1 dan λ₂ = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas waktu alih (switchover failure probability) saat mengaktifkan unit cadangan dingin.</p>
  <h4>Keterkaitan</h4><p>Bab 10.A, Bab 10.C. Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §4.8.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus konvolusi T₁ + T₂ untuk sistem paralel aktif (redundant); kedua komponen paralel menua bersama sehingga rumusnya max, bukan jumlah.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Tabel hasil konvolusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum peta referensi cepat seluruh keluarga konvolusi baku agar pembaca memiliki panduan cek cepat antara bentuk tertutup, syarat berlaku, rata-rata, dan ragam.</p>
  <details>
  <summary><h3>A. Tabel konvolusi sebaran diskrit baku</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan sifat tertutup/hasil konvolusi untuk Bernoulli, Binomial, Poisson, Geometrik, Binomial Negatif, dan Seragam Diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi hasil konvolusi diskrit beserta syarat parameter identiknya secara cepat.</p>
  <h4>Poin bahasan</h4><ul><li>Keluarga tertutup tanpa syarat parameter sama: Poisson(λ₁) + Poisson(λ₂) = Poisson(λ₁ + λ₂).</li><li>Keluarga tertutup bersyarat parameter sama: Binomial (p sama), Binomial Negatif (p sama), Geometrik (p sama).</li><li>Keluarga tak tertutup: Binomial dengan p berbeda (Poisson Binomial), Seragam Diskrit (segitiga/trapesium).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat independensi X₁ ⊥ X₂ wajib pada seluruh baris tabel; kolom memuat: Asal, Syarat, Hasil, E[Z], Var(Z).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca tabel: (1) cek independensi; (2) cocokkan keluarga asal; (3) periksa kolom syarat kesamaan parameter; (4) jika syarat gagal, tandai sebagai tak tertutup dan pilih konvolusi manual atau hampiran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pembacaan cepat: Geom(0,2) + Geom(0,2) → NegBin(2, 0,2) dengan E = 10, Var = 40; sedangkan Bin(5, 0,2) + Bin(5, 0,3) → bukan binomial (Poisson Binomial) dengan E = 2,5 dan Var = 0,80 + 1,05 = 1,85. Latihan: lengkapi baris untuk NegBin(r₁, p) + NegBin(r₂, p).</p>
  <h4>Batas Cakupan</h4><p>Tabel hanya mencakup peubah diskrit standar kurikulum S1; tidak memuat sebaran diskrit lanjut seperti Zeta atau Logaritmik.</p>
  <h4>Keterkaitan</h4><p>Bab 5, Bab 6, Bab 7. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kolom syarat kesamaan parameter sehingga salah menyimpulkan jumlah dua Bin(nᵢ, pᵢ) sebagai Bin(n₁+n₂, p̄).</p>
  </details>
  <details>
  <summary><h3>B. Tabel konvolusi sebaran kontinu baku</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hasil konvolusi untuk Normal, Eksponensial, Gamma/Erlang, Chi-kuadrat, Seragam, dan Cauchy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keluarga kontinu stabil/reproduktif dari keluarga yang berubah bentuk setelah dijumlahkan.</p>
  <h4>Poin bahasan</h4><ul><li>Normal(μ₁, σ₁²) + Normal(μ₂, σ₂²) = Normal(μ₁+μ₂, σ₁²+σ₂²) (tanpa syarat sama).</li><li>Gamma(α₁, λ) + Gamma(α₂, λ) = Gamma(α₁+α₂, λ) (wajib laju λ sama).</li><li>Chi-kuadrat(ν₁) + Chi-kuadrat(ν₂) = Chi-kuadrat(ν₁+ν₂) (kasus khusus Gamma dengan λ = ½).</li><li>Cauchy(x₀, γ₁) + Cauchy(x₁, γ₂) = Cauchy(x₀+x₁, γ₁+γ₂) (rata-rata tidak terdefinisi).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konvensi Gamma(α, λ) memakai parameter laju λ (E = α/λ, Var = α/λ²); skala Cauchy bersifat aditif langsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi sebelum pakai: (1) pastikan konvensi parameter Gamma (laju vs skala); (2) cek apakah skala/laju harus sama; (3) periksa eksistensi momen (Cauchy tak punya E dan Var).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baca: Gamma(2, 0,5) + Gamma(3, 0,5) = Gamma(5, 0,5) dengan E = 10, Var = 20. Untuk X₁ ~ Exp(1) dan X₂ ~ Exp(2), karena λ₁ ≠ λ₂ maka hasilnya hipoeksponensial (bukan Gamma!). Latihan: tentukan hasil χ²(4) + χ²(6) dan rata-rata serta variansnya.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal untuk Normal, Chi-kuadrat, dan Cauchy menggunakan MGF atau fungsi karakteristik (Bab 17).</p>
  <h4>Keterkaitan</h4><p>Bab 8, Bab 9, Bab 10, Bab 17. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.8.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan simpangan baku σ₁ + σ₂ pada sebaran Normal alih-alih menjumlahkan varians σ₁² + σ₂².</p>
  </details>
  <details>
  <summary><h3>C. Daftar pasangan peubah campuran dan non-tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas beberapa penjumlahan lintas keluarga yang sering muncul namun tidak menghasilkan nama baku tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pasangan campuran (seperti Normal + Seragam atau Eksponensial + Seragam) dan mengetahui strategi evaluasi terbaik.</p>
  <h4>Poin bahasan</h4><ul><li>Poisson + Binomial: bukan Poisson dan bukan Binomial.</li><li>Eksponensial + Seragam: memerlukan integral sepotong-sepotong dua cabang.</li><li>Distribusi jumlah nol-bobot (point mass + kontinu): muncul pada pemodelan klaim dengan deductible.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S = X + Y; bila X, Y berbeda keluarga tanpa sifat stabilitas bersama, evaluasi lewat integral konvolusi atau transformasi numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penanganan pasangan campuran: (1) identifikasi dukungan; (2) bila salah satu diskrit (mis. X ∈ {0, 1}), pakai hukum probabilitas total f_S(s) = Σ P(X = x) f_Y(s − x); (3) bila keduanya kontinu, gunakan batas Bab 8.B.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X ~ Bernoulli(0,3) dan Y ~ Exp(1) independen: f_S(s) = 0,7 e^(−s) untuk s ≥ 0 ditambah 0,3 e^(−(s−1)) untuk s ≥ 1 (ada lompatan tepat di s = 1!). Latihan: hitung P(S ≤ 0,5) dan P(S ≤ 1,5).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pustaka FFT numerik atau metode Panjer recursion lanjutan.</p>
  <h4>Keterkaitan</h4><p>Bab 8.C, Bab 11.A, Bab 11.B. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.8.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan setiap penjumlahan peubah acak selalu memiliki nama distribusi klasik.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan batas hampiran Poisson untuk tabel kerja</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel keputusan numerik cepat untuk nilai n, p, λ, d_TV eksak, dan batas Le Cam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menilai ketepatan hampiran Poisson dari nilai p dan λ tanpa selalu menghitung deret binomial penuh.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan terstruktur pada λ = 2 untuk n = 20, 100, 500.</li><li>Perbandingan pada klaim kecil n = 1.000, p = 0,003 (λ = 3).</li><li>Tiga tingkat batas: TV eksak, Le Cam diperhalus, dan Le Cam dasar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kolom tabel: (n, p, λ), TV eksak, Le Cam halus (1−e^(−λ))p, Le Cam dasar λp, dan rasio penghematan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pakai: cari baris (n, p) paling mendekati masalah Anda; jika p lebih kecil dan λ sebanding, galat variasi total Anda dijamin lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Data terverifikasi untuk λ = 2: (i) n=20, p=0,1 → TV=0,024182, LeCam dasar=0,200000; (ii) n=100, p=0,02 → TV=0,004572, LeCam halus=0,017293, dasar=0,040000; (iii) n=500, p=0,004 → TV=0,000905, LeCam dasar=0,008000. Untuk n=1000, p=0,003 (λ=3) → TV=0,000752. Latihan: interpolasi perkiraan TV untuk Bin(200, 0,01).</p>
  <h4>Batas Cakupan</h4><p>Nilai TV eksak hanya sah untuk Bernoulli identik independen; untuk peluang berbeda pakai rumus Σpᵢ².</p>
  <h4>Keterkaitan</h4><p>Bab 3.A, Bab 3.D. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tabel berlaku untuk pengambilan sampel tanpa pengembalian dari populasi kecil.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa notasi konvolusi dan parameter</h3></summary>
  <p><strong>Catatan:</strong> Menghindari ambiguitas notasi buku teks yang berbeda (terutama parameterisasi eksponensial, Gamma, dan binomial negatif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan rumus antara buku Ross, Grimmett-Stirzaker, dan Blitzstein-Hwang tanpa salah faktor.</p>
  <h4>Poin bahasan</h4><ul><li>Eksponensial/Gamma: laju λ (rata-rata 1/λ) vs skala θ (rata-rata θ).</li><li>Binomial Negatif: banyaknya percobaan hingga r sukses {r, r+1, …} vs banyaknya gagal sebelum r sukses {0, 1, …}.</li><li>Geometrik: dukungan {1, 2, …} vs {0, 1, …}.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konvensi Buku 21: Exp(λ) berarti rata-rata 1/λ; Geom(p) pada {1, 2, …}; NegBin(r, p) pada {r, r+1, …}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur translasi: setiap kali membuka referensi lain, periksa dulu rumus E[X] pada tabel ringkasan buku tersebut untuk mengunci konvensi parameter sebelum memakai rumus konvolusinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika referensi menulis f(x) = (1/θ)e^(−x/θ) dengan θ = 4, maka dalam konvensi buku ini λ = 1/4 = 0,25. E[T₁+T₂] = 2θ = 8 = 2/λ. Latihan: ubah rumus NegBin mulai-0 P(X=k) = C(k+r−1, k) p^r (1−p)^k menjadi versi mulai-r.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konvensi perangkat lunak tertentu (R/Python/SciPy) secara menyeluruh selain prinsip translasi.</p>
  <h4>Keterkaitan</h4><p>Bab 5.C, Bab 10.A, Bab 11.B. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.8.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan rumus skala θ dengan rumus laju λ saat menghitung peluang eksponensial atau Gamma.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum konvolusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkodifikasi enam pola kesalahan paling sering ditemui dalam tugas dan ujian terkait teorema batas Poisson serta konvolusi agar pembaca dapat mendeteksi dan mencegahnya secara sistematis.</p>
  <details>
  <summary><h3>A. Menjumlahkan kepadatan atau massa peluang secara langsung</h3></summary>
  <p><strong>Catatan:</strong> Menelaah sebab dan akibat kesalahan f_Z(z) = f_X(z) + f_Y(z) baik secara matematis maupun contoh tandingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menolak argumen f_X + f_Y dengan uji integral/jumlah bernilai 2.</p>
  <h4>Poin bahasan</h4><ul><li>Gejala kesalahan: lupa perbedaan antara gabungan kejadian lepas (penjumlahan peluang) dan penjumlahan peubah acak.</li><li>Bukti cepat salah: ∫ (f_X + f_Y) dz = 2 ≠ 1.</li><li>Perbaikan: gunakan operator konvolusi (f_X * f_Y)(z).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P(A ∪ B) = P(A) + P(B) (untuk A ∩ B = ∅) vs p_{X+Y}(z) = Σ p_X(x) p_Y(z−x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kewajaran instan: cek total luas atau jumlah; jika bernilai 2, berarti terjadi kesalahan penjumlahan PDF/PMF.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seseorang mengklaim kepadatan jumlah dua U(0, 1) adalah 2 pada [0, 1], luas totalnya 2 dan ia bahkan memberi peluang 0 pada [1, 2] padahal jumlah bisa mencapai 2. Latihan: berikan koreksi lengkap untuk klaim keliru pada dua peubah Bernoulli(0,5).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas campuran (mixture distribution) w f_X + (1−w) f_Y yang sah karena bobot berjumlah 1.</p>
  <h4>Keterkaitan</h4><p>Bab 4.A, Bab 8.A. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira rata-rata penjumlahan dua PDF sama dengan E[X + Y]; justru rata-rata campuran ½(f_X + f_Y) adalah ½(E[X] + E[Y]).</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan syarat independensi pada konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana korelasi positif maupun negatif merusak rumus konvolusi dan ragam hasil jumlah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber ketergantungan tersembunyi dalam soal cerita dan menolak penggunaan konvolusi langsung.</p>
  <h4>Poin bahasan</h4><ul><li>Korelasi positif (mis. dua komponen berbagi catu daya atau suhu yang sama) memperbesar ekor ekstrem.</li><li>Korelasi negatif (mis. pengambilan tanpa pengembalian) mempersempit ragam.</li><li>Rumus ragam umum yang benar: Var(X + Y) = Var(X) + Var(Y) + 2 Cov(X, Y).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Cov(X, Y) = E[XY] − E[X]E[Y]; bila Cov ≠ 0 maka X, Y tidak independen sehingga konvolusi gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit soal: tanyakan apakah kejadian pada X mengubah peluang kejadian pada Y (variabel pembaur bersama seperti cuaca, operator, atau stok tetap).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua polis asuransi banjir di jalan yang sama punya p₁ = p₂ = 0,02, tetapi jika banjir terjadi keduanya hampir selalu klaim bersamaan (korelasi positif kuat). Memakai Pois(0,04) akan meremehkan peluang kedua rumah klaim serentak (P ≈ 0,02, bukan 0,0004!). Latihan: hitung Var(X + Y) bila Cov(X, Y) = 0,0196.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai deteksi kegagalan; pemodelan dependensi lanjut memakai kopula di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Bab 4.B, Bab 2.E. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Cov(X, Y) = 0 otomatis menjamin independensi; dua peubah bisa tak berkorelasi namun tetap bergantung.</p>
  </details>
  <details>
  <summary><h3>C. Lupa membatasi domain dan titik potong kasus</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis kesalahan klasik batas integral dari −∞ sampai +∞ atau 0 sampai z tanpa memperhatikan ujung atas dukungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kapan PDF bernilai negatif atau melebihi 1 akibat batas integral terlalu lebar.</p>
  <h4>Poin bahasan</h4><ul><li>Contoh kesalahan: mengintegralkan ∫_0^z 1 dx = z untuk seluruh z ∈ [0, 2] pada U(0,1) + U(0,1).</li><li>Akibat: pada z = 2 nilai PDF menjadi 2 dan luas total menjadi 2 (bukan segitiga!).</li><li>Penggunaan pertidaksamaan ganda dan diagram petak untuk mengunci batas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas aman: x ∈ [max(a, z−d), min(b, z−c)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan cepat: substitusikan nilai z di tengah dan ujung dukungan ke rumus akhir; pastikan f_Z(z) ≥ 0 dan f_Z di ujung luar mendekati nol bila dukungan asal terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada U(0,1) * U(0,1), kesalahan umum pada cabang kedua [1, 2] adalah tetap menulis batas bawah 0 sehingga mendapat f(z) = z (luas 2). Dengan batas bawah max(0, z−1) = z−1, diperoleh ∫_{z−1}^1 1 dx = 2 − z (benar). Latihan: temukan kesalahan batas untuk z ∈ [2, 3] pada U(0,1) * U(0,2).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada peubah kontinu berdukungan terbatas; dukungan [0, ∞) tetap butuh batas atas x = z.</p>
  <h4>Keterkaitan</h4><p>Bab 8.B, Bab 9.A. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi konvolusi selalu cukup satu rumus tunggal untuk seluruh garis real.</p>
  </details>
  <details>
  <summary><h3>D. Memakai hampiran Poisson saat p terlalu besar atau n terlalu kecil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh numerik deviasi besar saat hampiran Poisson diterapkan di luar rezim kejadian jarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kelayakan memakai batas Le Cam sebelum menyetujui aproksimasi Poisson.</p>
  <h4>Poin bahasan</h4><ul><li>Pelanggaran p besar: mis. Bin(10, 0,5) vs Pois(5) menghasilkan dukungan tak terbatas dan ragam ganda (5 vs 2,5).</li><li>Pelanggaran ekor kanan: pada Bin(10, 0,5), P(X = 11) = 0 sedangkan P(Pois(5) = 11) = 0,0082.</li><li>Kriteria koreksi: ganti ke distribusi binomial eksak atau hampiran normal (Buku 20).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada Bin(n, p), rasio ragam Var(Pois)/Var(Bin) = 1/(1 − p); saat p = 0,5 rasio membengkak menjadi 200%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur saring awal: (1) hitung np dan p; (2) bila p &gt; 0,05 cek batas Le Cam λp; (3) bila λp terlalu besar dibanding toleransi, jangan pakai hampiran Poisson.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Bin(10, 0,5), λ = 5, namun Le Cam dasar memberi 5 × 0,5 = 2,5 (sama sekali tidak informatif!). Di k = 5, P(Bin=5) = 0,2461 sedangkan P(Pois=5) = 0,1755 (selisih 0,0706!). Latihan: bandingkan Bin(10, 0,4) dengan Pois(4) pada k = 0 dan k = 4.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi batas galat pada rezim p sedang memakai Berry-Esseen (di luar cakupan Buku 21).</p>
  <h4>Keterkaitan</h4><p>Bab 1.B, Bab 3.A. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hampiran Poisson semata karena tidak membawa kalkulator kombinasi, walau p = 0,3.</p>
  </details>
  <details>
  <summary><h3>E. Salah menghitung ragam dan tanda pada selisih peubah acak</h3></summary>
  <p><strong>Catatan:</strong> Membetulkan kesalahan Var(X − Y) = Var(X) − Var(Y) dan kesalahan arah geser pada konvolusi selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pengurangan dua peubah independen justru menambah ketidakpastian.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti satu baris: Var(X − Y) = Var(X + (−1)Y) = Var(X) + (−1)² Var(Y) = Var(X) + Var(Y).</li><li>Contoh ekstrem: jika X dan Y independen berdistribusi sama, Var(X − Y) = 2 Var(X), bukan 0!</li><li>Batas dukungan selisih D = X − Y adalah [a − d, b − c].</li></ul>
  <h4>Definisi &amp; notasi</h4><p>D = X − Y; E[D] = E[X] − E[Y]; Var(D) = Var(X) + Var(Y) (untuk X ⊥ Y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit selisih: (1) pastikan tanda ragam tetap tambah (+); (2) pastikan dukungan ujung kiri = min(X) − max(Y) dan ujung kanan = max(X) − min(Y).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pengukuran suhu independen masing-masing punya simpangan baku 0,3°C. Selisihnya punya varians 0,09 + 0,09 = 0,18, jadi simpangan baku 0,424°C (bukan 0°C!). Latihan: hitung E[D], Var(D), dan dukungan D = X − Y untuk X ~ U(2, 5) dan Y ~ U(1, 3).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk peubah independen; jika X = Y persis, baru Var(X − Y) = 0.</p>
  <h4>Keterkaitan</h4><p>Bab 4.D, Bab 8.A. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Blitzstein &amp; Hwang (2019) §8.2 &amp; §8.4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Var(X − X) = 2 Var(X); aturan penjumlahan ragam hanya berlaku untuk dua peubah independen berbeda.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan batas Poisson</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan rangkaian soal bertingkat tentang teorema batas Poisson, mulai dari verifikasi syarat limit, perhitungan peluang titik dan kumulatif, hingga desain batas galat Le Cam.</p>
  <details>
  <summary><h3>A. Latihan verifikasi syarat dan nilai limit</h3></summary>
  <p><strong>Catatan:</strong> Menguji barisan Bin(n, pₙ) untuk memastikan pembaca fasih memisahkan kasus konvergen ke Poisson dari kasus degenerasi atau divergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi limit npₙ dan pₙ secara tepat pada lima variasi fungsi pₙ.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus konvergen standar: pₙ = c/n dan pₙ = c/(n + d).</li><li>Kasus degenerasi: pₙ = c/n² dan pₙ = c/n^(1,5).</li><li>Kasus divergen/normal: pₙ = c/√n dan pₙ = 1/ln(n).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat perlu dan cukup: pₙ → 0 dan npₙ → λ ∈ (0, ∞).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: hitung (1) lim_{n→∞} pₙ; (2) lim_{n→∞} npₙ; (3) tulis kesimpulan (Pois(λ), degenerasi di 0, atau divergen).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pₙ = 4/(n + 5): lim pₙ = 0 dan lim npₙ = 4, sehingga Xₙ → Pois(4) dalam distribusi. Untuk pₙ = 4/n^(3/2): lim npₙ = lim 4/√n = 0 sehingga limit degenerasi di 0. Latihan: uji pₙ = 1 − e^(−2/n), pₙ = 3 sin(1/n), dan pₙ = 2/ln(n).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembuktian Berry-Esseen untuk kasus pₙ = c/√n.</p>
  <h4>Keterkaitan</h4><p>Bab 2.A, Bab 2.E. Sumber: Ross (2019/2023) §8.5 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dalil L'Hôpital secara tidak tepat saat menguji 1 − e^(−2/n); deret Taylor langsung memberi 2/n + O(1/n²).</p>
  </details>
  <details>
  <summary><h3>B. Latihan hitung peluang titik dan kumulatif</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian numerik menghitung P(X = k) dan P(X ≥ k) dengan hampiran Poisson serta membandingkannya dengan nilai binomial eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang ekor memakai aturan komplemen dan memvalidasi selisihnya terhadap binomial eksak.</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan berurutan P(Y = k) = (λ/k) P(Y = k−1) untuk menghemat waktu.</li><li>Aturan komplemen P(Y ≥ k) = 1 − Σ_{j=0}^{k−1} P(Y = j).</li><li>Perbandingan langsung terhadap Bin(400, 0,006) dengan λ = 2,4 dan variasi λ = 3.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rekursi Poisson: P(Y = 0) = e^(−λ); P(Y = k) = (λ/k) P(Y = k − 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja: (1) hitung λ = np; (2) hitung P(Y = 0) = e^(−λ); (3) gunakan rekursi hingga batas atas yang diperlukan; (4) gunakan komplemen untuk ekor kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Bin(400, 0,006) (λ = 2,4): P(Y=0) = e^(−2,4) ≈ 0,090718; P(Y=1) = 0,217723; P(Y=2) = 0,261268; P(Y=3) = 0,209014; sehingga P(Y ≥ 4) = 1 − 0,778723 = 0,221277. Nilai eksak Bin(400, 0,006) memberi P(X = 0) ≈ 0,090065 (selisih hanya 0,000653). Latihan: hitung P(Y ≥ 5) untuk λ = 2,4 dan λ = 3.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada λ ≤ 10 agar rekursi tangan tetap singkat dan akurat.</p>
  <h4>Keterkaitan</h4><p>Bab 1.A, Bab 3.A. Sumber: Ross (2019/2023) §8.5 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku j = 0 dalam komplemen P(Y ≥ k) = 1 − Σ_{j=0}^{k−1} P(Y = j).</p>
  </details>
  <details>
  <summary><h3>C. Latihan desain batas galat Le Cam</h3></summary>
  <p><strong>Catatan:</strong> Menantang pembaca menentukan ukuran n minimum atau nilai p maksimum untuk memenuhi spesifikasi galat d_TV ≤ ε.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kedua versi ketidaksetaraan Le Cam untuk merancang eksperimen/model.</p>
  <h4>Poin bahasan</h4><ul><li>Mencari n minimum pada λ tetap dan ε tertentu.</li><li>Mencari p maksimum pada n tetap dan ε tertentu: p ≤ √(ε/n).</li><li>Membandingkan efisiensi n_dasar vs n_halus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>n_dasar = ⌈λ²/ε⌉; n_halus = ⌈λ(1−e^(−λ))/ε⌉; p_maks = √(ε/n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: tulis pertidaksamaan Le Cam, isolasi variabel target (n atau p), lakukan pembulatan ke atas untuk n dan ke bawah untuk p.</p>
  <h4>Contoh &amp; latihan</h4><p>Agar d_TV(Bin(n, 3/n), Pois(3)) ≤ 0,01: n_dasar = ⌈9/0,01⌉ = 900; n_halus = ⌈3(1−e^(−3))/0,01⌉ = ⌈285,06⌉ = 286. Bila n = 1.000 tetap, syarat batas dasar memberi p ≤ √(0,01/1000) ≈ 0,00316. Latihan: cari n_dasar dan n_halus untuk λ = 1,5 dan ε = 0,005.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai batas tertutup Le Cam; pencarian bisection eksak dibantu perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Bab 3.A, Bab 3.E. Sumber: Ross (2019/2023) §8.5 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan n ke bawah atau p ke atas sehingga batas galat sedikit terlanggar.</p>
  </details>
  <details>
  <summary><h3>D. Latihan paradigma Poisson dengan peluang berbeda</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan λ = Σpᵢ dan batas Σpᵢ² pada sistem dengan beberapa kelompok komponen berbeda laju gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung hampiran Poisson dan batas Le Cam untuk masalah multi-kelompok.</p>
  <h4>Poin bahasan</h4><ul><li>Pengelompokan komponen: n₁ dengan p₁, n₂ dengan p₂, dst.</li><li>Rumus λ = Σ nⱼ pⱼ dan batas Le Cam = Σ nⱼ pⱼ².</li><li>Membandingkan hasil terhadap satu kelompok seragam dengan rata-rata p̄.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>λ = Σⱼ nⱼ pⱼ; B₁ = Σⱼ nⱼ pⱼ²; B₂ = [(1 − e^(−λ))/λ] · Σⱼ nⱼ pⱼ².</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) tabulasikan nⱼ dan pⱼ tiap kelompok; (2) jumlahkan kolom nⱼpⱼ untuk λ; (3) jumlahkan kolom nⱼpⱼ² untuk B₁; (4) evaluasi peluang Poisson yang diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem memiliki 100 sensor tipe A (p_A = 0,005) dan 200 sensor tipe B (p_B = 0,01). Maka λ = 0,5 + 2,0 = 2,5 dan B₁ = 100(0,000025) + 200(0,0001) = 0,0025 + 0,0200 = 0,0225. Peluang tidak ada sensor gagal ≈ e^(−2,5) ≈ 0,082085. Latihan: hitung B₂ dan peluang ≥ 5 sensor gagal.</p>
  <h4>Batas Cakupan</h4><p>Asumsikan kegagalan antar-sensor independen tanpa kegagalan catu daya bersama.</p>
  <h4>Keterkaitan</h4><p>Bab 1.D, Bab 3.C. Sumber: Ross (2019/2023) §8.5 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Mengkuadratkan Σpⱼ menjadi (Σpⱼ)² alih-alih menjumlahkan kuadrat Σpⱼ².</p>
  </details>
  <details>
  <summary><h3>E. Latihan soal diagnostik: kapan wajib menolak hampiran Poisson</h3></summary>
  <p><strong>Catatan:</strong> Memberi skenario jebakan yang meminta pembaca memutuskan apakah hampiran Poisson layak atau harus ditolak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun argumen penolakan ringkas berbasis p, λ, dependensi, atau batas Le Cam.</p>
  <h4>Poin bahasan</h4><ul><li>Skenario A: n = 15, p = 0,4 (tolak, gunakan Binomial eksak).</li><li>Skenario B: n = 1.000, p = 0,2 (tolak, gunakan Normal, Buku 20).</li><li>Skenario C: n = 200, p = 0,01 independen (terima, TV &lt; 0,005).</li><li>Skenario D: n = 500, p = 0,004 tetapi kegagalan berkelompok (tolak, dependensi).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar cek 3 syarat: n besar &amp; p kecil, λ sedang, dan independensi terjaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: uji ketiga syarat satu per satu; jika satu saja gagal secara signifikan, tuliskan alasannya dan rekomendasikan model pengganti.</p>
  <h4>Contoh &amp; latihan</h4><p>Skenario D pada 500 lampu jalan dengan p = 0,004 namun tiap 10 lampu berbagi satu sekering membuat kegagalan terjadi dalam blok 10 lampu. Model Pois(2) akan memprediksi P(X = 1) ≈ 0,271, padahal kenyataannya P(X = 1) ≈ 0! Latihan: diagnosis 3 skenario baru dari data pabrik dan pemesanan tiket.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai latihan diagnostik konseptual; pengujian statistik empiris dari data mentah berada di Statistika.</p>
  <h4>Keterkaitan</h4><p>Bab 2.E, Bab 12.D. Sumber: Ross (2019/2023) §8.5 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §4.12.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek nilai λ = np = 2 tanpa memeriksa struktur dependensi fisik di balik soal cerita.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan konvolusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan latihan konvolusi diskrit dan kontinu secara berjenjang untuk memantapkan penguasaan batas indeks, batas integrasi, serta audit empat uji validitas.</p>
  <details>
  <summary><h3>A. Latihan konvolusi diskrit berdukungan tak simetris</h3></summary>
  <p><strong>Catatan:</strong> Melatih tabel kisi dan rumus indeks untuk dua peubah diskrit dengan nilai negatif, nol, dan lompatan tak beraturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PMF eksak X + Y dan X − Y pada dukungan diskrit non-standar.</p>
  <h4>Poin bahasan</h4><ul><li>Peubah dengan nilai negatif, mis. X ∈ {−1, 0, 2}.</li><li>Penggunaan tabel kisi untuk mencegah indeks lompat terlewat.</li><li>Verifikasi empat uji (normalisasi, batas, E, Var).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>p_Z(z) = Σ_x p_X(x) p_Y(z − x); dukungan {x + y : x ∈ supp(X), y ∈ supp(Y)}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: susun baris untuk supp(X) dan kolom untuk supp(Y), isi jumlah x + y dan hasil kali p_X p_Y, kelompokkan nilai z sama, lalu jalankan audit 4 uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal X ∈ {−1, 1} dengan p_X = (0,3; 0,7) dan Y ∈ {0, 2, 3} dengan p_Y = (0,2; 0,5; 0,3). Dukungan Z ∈ {−1, 1, 2, 3, 4}. Hasil: p_Z(−1) = 0,06; p_Z(1) = 0,14 + 0,15 = 0,29; p_Z(2) = 0,09; p_Z(3) = 0,35; p_Z(4) = 0,21. Jumlah = 1,00 dan E[Z] = 2,20 = 0,40 + 1,80. Latihan: hitung PMF selisih X − Y.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dukungan kecil berhingga untuk latihan ketelitian tangan.</p>
  <h4>Keterkaitan</h4><p>Bab 5.A, Bab 4.D. Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua nilai x+y yang berbeda tidak mungkin menghasilkan nilai sama saat ada lompatan dukungan (mis. −1 + 2 = 1 + 0 = 1).</p>
  </details>
  <details>
  <summary><h3>B. Latihan sifat aditif binomial, Poisson, dan geometrik</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengenalan cepat kapan rumus tertutup berlaku dan kapan konvolusi manual wajib dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan mengevaluasi rumus eksak untuk jumlah dua peubah diskrit baku.</p>
  <h4>Poin bahasan</h4><ul><li>Uji syarat parameter sama pada Binomial dan Geometrik.</li><li>Uji kebebasan parameter pada Poisson.</li><li>Perhitungan peluang bersyarat X₁ | (X₁ + X₂ = z).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bin(n₁,p)+Bin(n₂,p); Pois(λ₁)+Pois(λ₂); Geom(p)+Geom(p) = NegBin(2,p).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) identifikasi keluarga; (2) verifikasi independensi dan kesamaan parameter jika wajib; (3) terapkan rumus tertutup; (4) jika tak tertutup, hitung manual atau pakai hampiran.</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan P(X₁ + X₂ = 3) untuk (a) Bin(2, 0,3) + Bin(3, 0,3) = Bin(5, 0,3) → 0,1323; (b) Pois(1) + Pois(2) = Pois(3) → 0,224042; (c) Geom(0,5) + Geom(0,5) = NegBin(2, 0,5) → 2(0,5)²(0,5) = 0,25. Latihan: hitung P(X₁ = 1 | X₁ + X₂ = 3) untuk ketiga kasus.</p>
  <h4>Batas Cakupan</h4><p>Hanya melibatkan penjumlahan dua peubah independen.</p>
  <h4>Keterkaitan</h4><p>Bab 6, Bab 7, Bab 5.C. Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.8.</p>
  <h4>Kesalahan umum</h4><p>Salah memakai binomial bersyarat untuk jumlah dua Binomial (yang seharusnya hipergeometrik).</p>
  </details>
  <details>
  <summary><h3>C. Latihan konvolusi seragam dan trapesium</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemecahan batas integrasi dan perhitungan peluang pada jumlah dua peubah seragam kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ketiga potongan PDF dan mengevaluasi peluang selang lintas potongan.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus rentang sama dan berbeda dengan pergeseran pusat.</li><li>Sketsa daerah trapesium untuk cek luas secara geometri cepat.</li><li>Verifikasi titik sambung dan momen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X ~ U(a, b), Y ~ U(c, d); dukungan Z = [a + c, b + d].</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi geser: ubah X' = X − a ~ U(0, b−a) dan Y' = Y − c ~ U(0, d−c), terapkan rumus trapesium Bab 9.B, lalu geser hasil kembali sebesar a + c.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X ~ U(1, 3) dan Y ~ U(2, 5): geser menjadi X' ~ U(0, 2) dan Y' ~ U(0, 3) sehingga dukungan awal [0, 5] digeser +3 ke [3, 8]. Tinggi plateau h = 1/3 terjadi pada z ∈ [5, 6]. Peluang P(4 ≤ Z ≤ 7) = P(1 ≤ Z' ≤ 4) = 1 − ½(1)(1/6) − ½(1)(1/6) = 5/6 ≈ 0,833333. Latihan: hitung P(Z ≤ 4,5) dan Var(Z).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jumlah dua peubah seragam yang berkorelasi.</p>
  <h4>Keterkaitan</h4><p>Bab 9.A, Bab 9.B. Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.8.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser kembali batas interval setelah melakukan transformasi pusat ke nol.</p>
  </details>
  <details>
  <summary><h3>D. Latihan konvolusi eksponensial dan hipoeksponensial</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan waktu tunggu dua tahap dengan laju gagal sama maupun berbeda serta perbandingannya dengan sistem seri/paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung F_S(t), P(S &gt; t), dan rata-rata umur hidup untuk sistem dua komponen.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus laju sama Erlang(2, λ) memakai rumus survival tertutup.</li><li>Kasus laju berbeda hipoeksponensial memakai selisih dua eksponensial.</li><li>Cek konsistensi saat t = 0 dan t → ∞.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Erlang(2, λ): P(S &gt; t) = e^(−λt)(1+λt); Hipoeksponensial: P(S &gt; t) = [λ₂e^(−λ₁t) − λ₁e^(−λ₂t)]/(λ₂−λ₁).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) pastikan apakah λ₁ = λ₂; (2) pilih rumus survival yang sesuai; (3) periksa P(S &gt; 0) = 1 dan P(S &gt; ∞) = 0; (4) evaluasi nilai numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua tahap proses server punya waktu layanan independen T₁ ~ Exp(1) dan T₂ ~ Exp(2) (menit). Peluang total selesai dalam ≤ 1 menit adalah F_S(1) = 1 − 2e^(−1) + e^(−2) ≈ 0,399576. Jika kedua tahap sama-sama Exp(1,5), maka Erlang(2, 1,5) memberi F_S(1) = 1 − 2,5 e^(−1,5) ≈ 0,442175. Latihan: hitung median (pendekatan iterasi) untuk Erlang(2, 0,5).</p>
  <h4>Batas Cakupan</h4><p>Batas perhitungan dua sampai tiga tahap analitik; jaringan antrean kompleks di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Bab 10.A, Bab 10.C, Bab 10.E. Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua tahap Exp(1) + Exp(2) punya distribusi sama dengan Erlang(2, 1,5); rata-ratanya berbeda (1,5 vs 1,333).</p>
  </details>
  <details>
  <summary><h3>E. Latihan campuran: eksponensial ditambah seragam</h3></summary>
  <p><strong>Catatan:</strong> Melatih konvolusi dua peubah kontinu berbeda keluarga dengan batas dukungan setengah terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dua potongan PDF untuk S = X + Y dengan X ~ Exp(λ) dan Y ~ U(0, a).</p>
  <h4>Poin bahasan</h4><ul><li>Syarat dukungan simultan: x ≥ 0 dan 0 ≤ s − x ≤ a ⇒ max(0, s − a) ≤ x ≤ s.</li><li>Cabang 1 (0 ≤ s ≤ a): f_S(s) = (1/a)(1 − e^(−λs)).</li><li>Cabang 2 (s &gt; a): f_S(s) = (1/a)(e^(−λ(s−a)) − e^(−λs)).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X ~ Exp(λ), Y ~ U(0, a), X ⊥ Y; E[S] = 1/λ + a/2; Var(S) = 1/λ² + a²/12.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah integrasi: (1) tulis f_S(s) = (1/a) ∫_{max(0, s−a)}^s λ e^(−λx) dx; (2) evaluasi untuk 0 ≤ s ≤ a dan s &gt; a; (3) periksa kekontinuan di s = a (kedua cabang memberi (1/a)(1 − e^(−λa))).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 1 dan a = 2: di s = 1, f_S(1) = 0,5(1 − e^(−1)) ≈ 0,316060; di s = 2 (titik sambung), f_S(2) = 0,5(1 − e^(−2)) ≈ 0,432332; di s = 3, f_S(3) = 0,5(e^(−1) − e^(−3)) ≈ 0,159046. Latihan: integralkan kedua cabang dari 0 hingga ∞ untuk memastikan luas total sama dengan 1.</p>
  <h4>Batas Cakupan</h4><p>Kasus kontinu campuran berbeda keluarga; tidak diperluas ke konvolusi tiga keluarga berbeda.</p>
  <h4>Keterkaitan</h4><p>Bab 8.B, Bab 11.C. Sumber: Ross (2019/2023) §6.3; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.8.</p>
  <h4>Kesalahan umum</h4><p>Mengambil batas bawah selalu 0 sehingga gagal pada s &gt; a dan menghasilkan integral tak bernilai 1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita jumlah klaim kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teorema batas Poisson dan sifat konvolusi pada satu studi masalah aktuaria sederhana: portofolio polis berpeluang klaim kecil independen.</p>
  <details>
  <summary><h3>A. Perumusan model frekuensi klaim harian</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan deskripsi portofolio 1.000 polis berpeluang klaim harian 0,003 ke dalam model Binomial dan hampiran Poisson(3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan asumsi independensi, parameter λ, dan memvalidasi kelayakan aproksimasi Poisson.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi n = 1.000 polis, p = 0,003, λ = np = 3 klaim/hari.</li><li>Pengujian syarat independensi (bukan klaim bencana serentak).</li><li>Pemeriksaan batas galat Le Cam: dasar = 0,009, halus ≈ 0,008552, TV eksak = 0,000752.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X ~ Bin(1000, 0,003) ≈ Pois(3); B₁ = np² = 0,009; B₂ = (1−e^(−3))p ≈ 0,008552.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) catat jumlah eksposur n dan frekuensi klaim p; (2) periksa kemungkinan risiko serentak/bencana; (3) hitung λ dan batas Le Cam sebelum menyetujui model Pois(λ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada portofolio 1.000 polis (λ = 3): peluang nol klaim eksak 0,049563 vs Poisson 0,049787 (selisih 0,000224). Peluang tepat 3 klaim eksak 0,224379 vs Poisson 0,224042 (selisih 0,000337). Latihan: hitung peluang tepat 1 dan 2 klaim.</p>
  <h4>Batas Cakupan</h4><p>Model ini hanya memodelkan frekuensi (jumlah) klaim, belum memasukkan severitas (besar nilai rupiah klaim).</p>
  <h4>Keterkaitan</h4><p>Bab 1.A, Bab 3.A. Sumber: Ross (2019/2023) §8.5 &amp; §8.6; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung λ dari total klaim tahunan lalu lupa membagi 365 hari saat menghitung peluang klaim harian.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung peluang lonjakan klaim di atas kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi risiko operasional ketika jumlah klaim harian melebihi kapasitas penanganan klaim (misalnya ≥ 6 klaim/hari).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang ekor kanan P(X ≥ 6) dan menaksir jumlah hari lonjakan dalam setahun.</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan komplemen: P(X ≥ 6) = 1 − Σ_{k=0}^5 P(X = k).</li><li>Perbandingan nilai eksak Bin(1000, 0,003) vs Pois(3).</li><li>Konversi peluang harian menjadi ekspektasi hari sibuk per 365 hari.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P(X ≥ 6) = 1 − [P(0) + P(1) + P(2) + P(3) + P(4) + P(5)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: hitung suku k = 0 sampai 5 dengan rekursi Poisson, kurangkan dari 1, lalu kalikan 365 untuk estimasi tahunan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Pois(3): jumlah P(0..5) = 0,049787 + 0,149361 + 0,224042 + 0,224042 + 0,168031 + 0,100819 = 0,916082, sehingga P(X ≥ 6) = 0,083918 (sekitar 30,6 hari per tahun). Nilai binomial eksak memberi 0,083615 (selisih hanya 0,000303!). Latihan: cari kapasitas minimum k* agar P(X &gt; k*) ≤ 0,02.</p>
  <h4>Batas Cakupan</h4><p>Estimasi hari per tahun mengasumsikan laju klaim konstan tanpa efek musiman (libur/cuaca).</p>
  <h4>Keterkaitan</h4><p>Bab 15.A, Bab 13.B. Sumber: Ross (2019/2023) §8.5 &amp; §8.6; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan klaim karena rata-ratanya hanya 3; sekitar 8,4% hari tetap mengalami 6 klaim atau lebih.</p>
  </details>
  <details>
  <summary><h3>C. Penggabungan dua portofolio klaim berbeda risiko</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat aditif Poisson untuk menggabungkan klaim paket standar dan paket premium ke satu anggaran klaim harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan dua segmen polis dengan jumlah eksposur dan peluang klaim berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Segmen 1: n₁ = 1.000, p₁ = 0,003 (λ₁ = 3,0).</li><li>Segmen 2: n₂ = 400, p₂ = 0,003 (λ₂ = 1,2).</li><li>Total S = X₁ + X₂ ≈ Pois(4,2) dengan batas Le Cam gabungan B₁ = n₁p₁² + n₂p₂².</li></ul>
  <h4>Definisi &amp; notasi</h4><p>λ_total = n₁p₁ + n₂p₂; B₁ = n₁p₁² + n₂p₂²; peluang bersyarat X₁ | (S = s) ~ Bin(s, λ₁/λ_total).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah agregasi: (1) pastikan independensi antar-segmen; (2) jumlahkan λ_total; (3) hitung B₁ gabungan; (4) gunakan distribusi bersyarat binomial bila perlu alokasi beban analis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua segmen di atas, λ_total = 4,2 dan B₁ = 0,009 + 0,0036 = 0,0126. Peluang S ≥ 7 dalam Pois(4,2) adalah 0,132536. Bila suatu hari masuk 4 klaim total, dengan q = 3,0/4,2 ≈ 0,714286, peluang tepat 3 berasal dari segmen standar adalah C(4,3)q³(1−q) ≈ 0,416493. Latihan: hitung P(S = 0) dan E[X₂ | S = 4].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korelasi klaim antar-segmen akibat kejadian makro/bencana.</p>
  <h4>Keterkaitan</h4><p>Bab 7.A, Bab 7.C, Bab 15.A. Sumber: Ross (2019/2023) §8.5 &amp; §8.6; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bobot sama (½ dan ½) alih-alih proporsi eksposur n₁/(n₁+n₂) = 1.000/1.400 saat menggabungkan dua segmen polis.</p>
  </details>
  <details>
  <summary><h3>D. Distribusi klaim mingguan dan efek skala waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengakumulasi klaim harian selama 7 hari kerja independen untuk merencanakan likuiditas kas mingguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan distribusi jumlah klaim mingguan dengan sifat konvolusi Poisson serta membandingkannya dengan hampiran normal.</p>
  <h4>Poin bahasan</h4><ul><li>Jumlah 7 hari independen Pois(3) menghasilkan W ~ Pois(21).</li><li>Pada λ = 21, hampiran normal N(21, 21) (Buku 20) sudah sangat baik.</li><li>Penggunaan koreksi kontinuitas ±0,5 saat menghitung P(W ≥ 28).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>W = Σ_{d=1}^7 X_d ~ Pois(7λ) = Pois(21); E[W] = 21; σ_W = √21 ≈ 4,5826.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah transisi skala: (1) kalikan laju harian dengan jumlah hari; (2) periksa apakah λ baru ≥ 15–20; (3) jika ya, Anda dapat memakai hampiran normal dengan koreksi kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk W ~ Pois(21), peluang W ≥ 28 dihampiri N(21, 21) dengan koreksi kontinuitas: Z = (27,5 − 21)/√21 ≈ 1,4184, memberi P(Z ≥ 1,4184) ≈ 0,0780. Latihan: bandingkan simpangan baku harian √3 ≈ 1,732 terhadap simpangan baku mingguan √21 ≈ 4,583 (naik faktor √7, bukan 7!).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas agregasi frekuensi; total nilai rupiah klaim (compound Poisson) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Bab 7.E, Buku 20 (hampiran normal). Sumber: Ross (2019/2023) §8.5 &amp; §8.6; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan simpangan baku harian dengan 7 alih-alih √7 saat berpindah ke horizon mingguan.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas cadangan klaim terhadap kenaikan p</h3></summary>
  <p><strong>Catatan:</strong> Menguji bagaimana kenaikan kecil peluang klaim (mis. dari 0,003 ke 0,004) menggeser peluang lonjakan ekor secara tidak linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan analisis sensitivitas satu arah pada parameter p dalam model klaim kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Kenaikan p sebesar 33% (0,003 → 0,004) menaikkan λ dari 3 ke 4.</li><li>Lonjakan ekor P(X ≥ 6) naik jauh lebih tajam dari sekadar 33%!</li><li>Pentingnya margin keselamatan pada laju λ.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio perubahan ekor = P(Pois(λ₂) ≥ k) / P(Pois(λ₁) ≥ k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji sensitivitas: (1) tetapkan skenario dasar λ₁ dan skenario stres λ₂; (2) hitung ulang peluang ekor P(X ≥ k); (3) laporkan kenaikan absolut dan relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat λ naik 33,3% dari 3 ke 4, P(X ≥ 6) melonjak dari 0,083918 menjadi 0,214870 (naik lebih dari 2,5 kali lipat!). Hal ini menunjukkan mengapa error kecil dalam menaksir p sangat berdampak pada perencanaan kapasitas ekor. Latihan: hitung P(X ≥ 6) untuk λ = 3,5.</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas deterministik satu parameter; tidak memasukkan distribusi prior Bayesian atas λ.</p>
  <h4>Keterkaitan</h4><p>Bab 15.B, Bab 16 (penaksiran parameter). Sumber: Ross (2019/2023) §8.5 &amp; §8.6; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan 33% rata-rata klaim hanya menaikkan frekuensi hari sibuk sebesar 33% juga.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Menaksir parameter hasil jumlah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani probabilitas ke inferensi dasar: bagaimana menaksir parameter λ₁, λ₂, dan total λ = λ₁ + λ₂ dari pengamatan data hasil jumlah tanpa membahas uji hipotesis formal.</p>
  <details>
  <summary><h3>A. Menaksir λ total dari data sampel hasil jumlah</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rata-rata sampel x̄ sebagai penaksir tak bias dan konsisten bagi parameter λ dari S = X₁ + X₂ ~ Pois(λ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran titik λ̂ = x̄ dan galat bakunya SE = √(λ̂/m) dari m pengamatan independen.</p>
  <h4>Poin bahasan</h4><ul><li>Penaksir momen/MLE untuk Poisson: λ̂ = (1/m) Σ sᵢ = s̄.</li><li>Sifat tak bias E[λ̂] = λ dan varians Var(λ̂) = λ/m.</li><li>Peningkatan presisi dengan memperbanyak periode amatan m.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>s₁, …, sₘ ~ Pois(λ) i.i.d.; λ̂ = s̄; SE(λ̂) = √(λ̂/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi: (1) kumpulkan m periode amatan dengan durasi sama; (2) hitung total kejadian Σ sᵢ; (3) bagi m untuk memperoleh λ̂; (4) hitung galat baku √(λ̂/m).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam m = 25 hari, tercatat total 100 klaim dari dua lini gabungan. Maka λ̂ = 100/25 = 4,0 klaim/hari dengan SE(λ̂) = √(4/25) = 0,4 klaim/hari. Jika diperpanjang ke m = 100 hari dengan λ̂ sama, SE turun menjadi 0,2 (setengahnya). Latihan: berapa hari m dibutuhkan agar SE ≤ 0,1 bila λ ≈ 4?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi selang kepercayaan eksak Clopper-Pearson/Garwood ataupun uji hipotesis formal (masuk Statistika).</p>
  <h4>Keterkaitan</h4><p>Bab 1.E, Bab 7.A. Sumber: Ross (2019/2023) §4.7 &amp; §6.3; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Membagi total kejadian dengan m−1 seperti rumus varians sampel; penaksir λ selalu membagi tepat dengan m.</p>
  </details>
  <details>
  <summary><h3>B. Memisahkan taksiran λ₁ dan λ₂ dari total dan proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana jika hanya total Sᵢ dan jumlah sub-kelompok X₁ᵢ diketahui, kita dapat menaksir λ₁, λ₂, dan proporsi q = λ₁/λ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan sifat thinning untuk menghitung λ̂₁ = q̂ · λ̂ dan λ̂₂ = (1 − q̂) · λ̂.</p>
  <h4>Poin bahasan</h4><ul><li>Penaksir proporsi q̂ = Σ X₁ᵢ / Σ Sᵢ.</li><li>Ekuivalensi dengan rata-rata terpisah: λ̂₁ = q̂ λ̂ = X̄₁.</li><li>Kegunaan praktis saat audit rinci hanya dilakukan pada subsampel hari tertentu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>q = λ₁ / (λ₁ + λ₂); q̂ = (Σ X₁ᵢ) / (Σ Sᵢ); λ̂₁ = q̂ λ̂; λ̂₂ = (1 − q̂) λ̂.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) taksir λ̂ dari seluruh m hari total; (2) taksir q̂ dari subsampel k hari yang dirinci sumbernya; (3) kalikan untuk mengestimasi λ̂₁ dan λ̂₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari m = 25 hari total diperoleh λ̂ = 4,0 klaim/hari. Dari subsampel 5 hari yang diaudit lengkap terdapat 20 klaim dengan 8 berasal dari lini 1, sehingga q̂ = 8/20 = 0,40. Maka λ̂₁ = 0,40 × 4,0 = 1,6 dan λ̂₂ = 0,60 × 4,0 = 2,4. Latihan: hitung ulang jika dari 20 klaim ada 11 berasal dari lini 1.</p>
  <h4>Batas Cakupan</h4><p>Menyaratkan subsampel k hari bersifat representatif acak dan tidak bias terhadap hari sibuk.</p>
  <h4>Keterkaitan</h4><p>Bab 7.C, Bab 7.D. Sumber: Ross (2019/2023) §4.7 &amp; §6.3; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata tak terbobot dari rasio harian (1/k) Σ (X₁ᵢ/Sᵢ) yang mengabaikan bobot jumlah klaim Sᵢ (serta gagal saat Sᵢ = 0).</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan equidispersi sebagai uji kelayakan model</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rata-rata sampel s̄ dengan ragam sampel s² untuk mendeteksi apakah model Poisson cocok untuk data hasil jumlah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung indeks dispersi s²/s̄ dan menafsirkan deviasi jauh dari 1 (overdispersion atau underdispersion).</p>
  <h4>Poin bahasan</h4><ul><li>Ciri khas Poisson: indeks dispersi teoretis D = Var(S)/E[S] = 1.</li><li>Jika s²/s̄ &gt;&gt; 1 (overdispersion): kemungkinan ada klastering, dependensi positif, atau laju berubah antar-hari.</li><li>Jika s²/s̄ &lt;&lt; 1 (underdispersion): lebih dekat ke binomial dengan p besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>s² = [1/(m−1)] Σ (sᵢ − s̄)²; indeks dispersi ID = s² / s̄.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur saring cepat: (1) hitung s̄ dan s²; (2) hitung ID = s²/s̄; (3) bila ID mendekati 1 (mis. 0,7–1,3 pada sampel sedang), model Poisson layak dipertahankan; bila jauh melampaui 1, tinjau ulang asumsi independensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 5 hari data jumlah cacat [2, 4, 3, 5, 6]: s̄ = 4,0 dan s² = [(4+0+1+1+4)/4] = 2,5, sehingga ID = 2,5/4,0 = 0,625 (wajar untuk sampel kecil). Bandingkan bila datanya [0, 0, 1, 9, 10]: s̄ = 4,0 tetap sama, tetapi s² = 24,5 dan ID = 6,125 (overdispersion berat, tolak Poisson!). Latihan: hitung ID untuk data [1, 2, 2, 3, 2].</p>
  <h4>Batas Cakupan</h4><p>Aturan praktis ID bukan uji hipotesis formal; nilai p uji chi-kuadrat dispersi dipelajari di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Bab 1.C, Bab 12.B. Sumber: Ross (2019/2023) §4.7 &amp; §6.3; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui model Poisson hanya karena s̄ = 4 tanpa pernah menghitung s² untuk mengecek klastering.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir parameter laju dari jumlah waktu tunggu Erlang</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan konvolusi eksponensial Sₙ = T₁ + … + Tₙ ~ Erlang(n, λ) untuk menaksir laju λ dari total waktu tunggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung λ̂ = n / Sₙ dan mengetahui mengapa E[1/Sₙ] sedikit bias untuk n kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Total waktu T_tot = Σ Tᵢ cukup (sufficient) untuk parameter λ.</li><li>Penaksir rata-rata waktu antar-kejadian μ̂ = T_tot / n (tak bias bagi 1/λ).</li><li>Penaksir laju λ̂ = n / T_tot (bias positif faktor n/(n−1) untuk n ≥ 2).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sₙ ~ Erlang(n, λ); μ̂ = Sₙ / n (E[μ̂] = 1/λ); λ̂ = n / Sₙ; E[λ̂] = [n/(n−1)] λ untuk n ≥ 2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) jumlahkan seluruh waktu tunggu hingga kejadian ke-n; (2) bagi n untuk μ̂ = rata-rata durasi; (3) balikkan untuk λ̂ = n/Sₙ (gunakan versi koreksi (n−1)/Sₙ bila ingin tak bias untuk n ≥ 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 5 kegagalan pompa terjadi pada total waktu operasi S₅ = 20 jam, maka μ̂ = 4 jam/gagal, λ̂ = 5/20 = 0,25 gagal/jam, dan versi tak biasnya (5−1)/20 = 0,20 gagal/jam. Latihan: hitung kedua penaksir jika n = 10 dan S₁₀ = 40 jam.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila selang pengamatan berakhir tepat pada kejadian ke-n (bukan batas waktu tetap).</p>
  <h4>Keterkaitan</h4><p>Bab 10.B, Bab 16.A. Sumber: Ross (2019/2023) §4.7 &amp; §6.3; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 1/μ̂ otomatis tak bias karena μ̂ tak bias; menurut ketidaksetaraan Jensen pada fungsi cembung 1/x, E[n/Sₙ] &gt; λ.</p>
  </details>
  <details>
  <summary><h3>E. Dampak kesalahan taksiran parameter pada peluang ekor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif bagaimana ketidakpastian ±SE pada λ̂ menerjemah menjadi rentang lebar peluang ekor P(S ≥ k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi skenario batas bawah dan batas atas (λ̂ ± 2 SE) untuk pelaporan risiko yang jujur.</p>
  <h4>Poin bahasan</h4><ul><li>Perambatan ketidakpastian dari parameter ke peluang.</li><li>Asimetri rentang peluang ekor: kenaikan λ lebih besar efeknya daripada penurunan λ sebesar sama.</li><li>Praktik pelaporan rentang risiko alih-alih satu angka tunggal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skenario rendah λ₋ = max(0, λ̂ − 2 SE); skenario tinggi λ₊ = λ̂ + 2 SE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelaporan: hitung P(S ≥ k) pada tiga titik (λ₋, λ̂, λ₊) lalu laporkan nilai tengah beserta rentangnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Bab 16.A (λ̂ = 4,0, SE = 0,4), rentang ±2 SE adalah [3,2; 4,8]. Peluang lonjakan P(S ≥ 7) pada λ = 4 adalah 0,1107, namun pada λ = 3,2 hanya 0,0446 sedangkan pada λ = 4,8 melonjak ke 0,2042! Latihan: hitung rentang serupa untuk m = 100 hari (SE = 0,2).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan skenario deterministik sederhana; bukan interval prediksi formal prediktif Poisson.</p>
  <h4>Keterkaitan</h4><p>Bab 15.E, Bab 16.A. Sumber: Ross (2019/2023) §4.7 &amp; §6.3; Blitzstein &amp; Hwang (2019) §4.7.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan P(S ≥ 7) = 0,1107 sebagai kepastian absolut padahal λ̂ sendiri hanya estimasi dari sampel 25 hari.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Konvolusi dan fungsi pembangkit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan senjata aljabar paling elegan untuk jumlah peubah independen: mengubah operasi konvolusi yang rumit menjadi perkalian biasa melalui PGF, MGF, dan fungsi karakteristik.</p>
  <details>
  <summary><h3>A. Teorema perkalian fungsi pembangkit peluang (PGF)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan G_{X+Y}(s) = G_X(s) · G_Y(s) untuk peubah acak diskrit bernilai bilangan cacah independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan PGF untuk membuktikan sifat aditif Poisson dan Binomial dalam dua baris aljabar.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi PGF: G_X(s) = E[s^X] = Σ_{k=0}^∞ p_X(k) s^k (konvergen minimal untuk |s| ≤ 1).</li><li>Bukti satu baris: G_{X+Y}(s) = E[s^(X+Y)] = E[s^X] E[s^Y] = G_X(s) G_Y(s).</li><li>Konvolusi k-kali menjadi pangkat k: G_{S_n}(s) = [G_X(s)]^n.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>G_Bin(n,p)(s) = (1 − p + ps)^n; G_Pois(λ)(s) = e^(λ(s−1)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian sifat aditif: (1) tulis PGF masing-masing peubah; (2) kalikan kedua PGF; (3) kenali hasil perkalian sebagai PGF keluarga tertentu berdasarkan ketunggalan PGF.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X₁ ~ Pois(λ₁) dan X₂ ~ Pois(λ₂): G_{X₁+X₂}(s) = e^(λ₁(s−1)) · e^(λ₂(s−1)) = e^((λ₁+λ₂)(s−1)), yang persis PGF Pois(λ₁ + λ₂). Untuk Bin(n₁, p) + Bin(n₂, p): (1−p+ps)^(n₁) · (1−p+ps)^(n₂) = (1−p+ps)^(n₁+n₂). Latihan: kalikan PGF untuk p₁ ≠ p₂ dan tunjukkan tidak dapat difaktorkan menjadi bentuk Bin.</p>
  <h4>Batas Cakupan</h4><p>PGF hanya praktis untuk peubah diskrit bernilai ℤ≥0; untuk peubah kontinu gunakan MGF (Bab 17.B).</p>
  <h4>Keterkaitan</h4><p>Bab 6.A, Bab 7.A. Sumber: Ross (2019/2023) §7.7; Grimmett &amp; Stirzaker (2020) §5.1 &amp; §5.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap G_{X+Y}(s) = G_X(s) + G_Y(s); operator konvolusi berubah menjadi perkalian, bukan penjumlahan.</p>
  </details>
  <details>
  <summary><h3>B. Teorema perkalian fungsi pembangkit momen (MGF)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas sifat perkalian ke peubah kontinu (Eksponensial, Gamma, Normal, Chi-kuadrat) dengan M_X(t) = E[e^(tX)].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat aditif Gamma dan Normal menggunakan MGF beserta verifikasi domain t.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi MGF: M_X(t) = E[e^(tX)] yang harus ada pada selang terbuka di sekitar t = 0.</li><li>M_Exp(λ)(t) = λ/(λ − t) untuk t &lt; λ; M_Gamma(α, λ)(t) = [λ/(λ − t)]^α untuk t &lt; λ.</li><li>M_Normal(μ, σ²)(t) = exp(μt + ½σ²t²) untuk semua t ∈ ℝ.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X ⊥ Y ⇒ M_{X+Y}(t) = M_X(t) · M_Y(t) pada irisan domain t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: (1) tuliskan MGF masing-masing beserta syarat domain t; (2) kalikan dan sederhanakan eksponen/pangkat; (3) identifikasi distribusi dari teorema ketunggalan MGF.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n peubah independen Exp(λ): M_{S_n}(t) = [λ/(λ−t)]^n (t &lt; λ), langsung mengidentifikasi S_n ~ Erlang(n, λ) = Gamma(n, λ) tanpa integrasi berulang! Untuk X₁ ~ N(μ₁, σ₁²) dan X₂ ~ N(μ₂, σ₂²): eksponennya menjadi (μ₁+μ₂)t + ½(σ₁²+σ₂²)t², membuktikan N(μ₁+μ₂, σ₁²+σ₂²). Latihan: buktikan χ²(ν₁) + χ²(ν₂) ~ χ²(ν₁+ν₂).</p>
  <h4>Batas Cakupan</h4><p>MGF tidak ada untuk beberapa sebaran berekor berat seperti Cauchy atau log-normal (gunakan fungsi karakteristik).</p>
  <h4>Keterkaitan</h4><p>Bab 8.E, Bab 10.B, Bab 11.B. Sumber: Ross (2019/2023) §7.7; Grimmett &amp; Stirzaker (2020) §5.1 &amp; §5.7.</p>
  <h4>Kesalahan umum</h4><p>Menulis perkalian MGF tanpa memeriksa irisan domain t; misalnya untuk Exp(1) dan Exp(2), domain bersama adalah t &lt; 1 (minimum keduanya).</p>
  </details>
  <details>
  <summary><h3>C. Bukti kedua teorema batas Poisson via PGF/MGF</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan betapa singkatnya pembuktian teorema batas Poisson memakai limit PGF binomial saat n → ∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi bukti limit (1 + λ(s−1)/n)^n → e^(λ(s−1)) dan mengaitkannya dengan konvergensi distribusi.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi pₙ = λₙ/n ke PGF binomial: G_{Xₙ}(s) = [1 + λₙ(s−1)/n]^n.</li><li>Penggunaan limit baku lim_{n→∞} (1 + x/n)^n = e^x untuk setiap bilangan real x.</li><li>Keterkaitan dengan teorema kontinuitas Lévy.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>G_{Xₙ}(s) = (1 − pₙ + pₙs)^n = (1 + (npₙ)(s−1)/n)^n → e^(λ(s−1)) = G_{Pois(λ)}(s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: (1) tulis PGF Bin(n, pₙ); (2) faktorkan pₙ(s−1) = (npₙ)(s−1)/n; (3) ambil limit n → ∞ dengan npₙ → λ; (4) simpulkan konvergensi distribusi berdasarkan teorema kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pₙ = 2/n dan s = 0: G_{Xₙ}(0) = (1 − 2/n)^n → e^(−2) ≈ 0,135335, tepat sama dengan P(Pois(2) = 0). Untuk n = 100, (0,98)^100 ≈ 0,132620. Latihan: ulangi bukti serupa memakai MGF M_{Xₙ}(t) = (1 + (npₙ)(e^t−1)/n)^n.</p>
  <h4>Batas Cakupan</h4><p>Teorema kontinuitas Lévy dikutip sebagai fakta baku tanpa bukti analisis fungsional.</p>
  <h4>Keterkaitan</h4><p>Bab 2.B (bukti langsung), Bab 17.A. Sumber: Ross (2019/2023) §7.7; Grimmett &amp; Stirzaker (2020) §5.1 &amp; §5.7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat λₙ → λ berhingga; jika λₙ → ∞ maka limit e^(λₙ(s−1)) tidak membentuk PGF yang sah.</p>
  </details>
  <details>
  <summary><h3>D. Ekstraksi PMF diskrit dari koefisien deret PGF</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara membaca kembali peluang p_Z(z) dari koefisien s^z dalam ekspansi polinomial perkalian PGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung konvolusi dua peubah diskrit berhingga hanya dengan mengalikan dua polinomial.</p>
  <h4>Poin bahasan</h4><ul><li>Setiap peubah diskrit berhingga dipetakan ke polinomial p_X(0) + p_X(1)s + p_X(2)s² + ….</li><li>Perkalian polinomial secara otomatis melakukan seluruh operasi konvolusi!</li><li>Ekstraksi nilai: p_Z(z) = koefisien dari s^z = G_Z^(z)(0) / z!.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>G_X(s) = Σ p_X(k) s^k; p_Z(z) = [s^z] (G_X(s) · G_Y(s)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah polinomial: (1) tulis G_X(s) dan G_Y(s) sebagai polinomial dalam s; (2) kalikan secara distributif; (3) kumpulkan suku sejenis s^z; (4) baca koefisiennya sebagai p_Z(z).</p>
  <h4>Contoh &amp; latihan</h4><p>Ulangi contoh Bab 5.A: G_X(s) = 0,4 + 0,6s dan G_Y(s) = 0,2 + 0,5s + 0,3s². Hasil kali: (0,4+0,6s)(0,2+0,5s+0,3s²) = 0,08 + (0,20+0,12)s + (0,12+0,30)s² + 0,18s³ = 0,08 + 0,32s + 0,42s² + 0,18s³. Sama persis dengan hasil tabel kisi! Latihan: hitung P(S = 5) untuk tiga dadu 4-sisi dengan polinomial.</p>
  <h4>Batas Cakupan</h4><p>Untuk derajat sangat tinggi, gunakan algoritma FFT (Fast Fourier Transform) di komputer.</p>
  <h4>Keterkaitan</h4><p>Bab 5.A, Bab 17.A. Sumber: Ross (2019/2023) §7.7; Grimmett &amp; Stirzaker (2020) §5.1 &amp; §5.7.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa evaluasi G_Z(1) = 1 setelah mengalikan polinomial untuk menangkap salah hitung aritmatika.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar singkat fungsi karakteristik untuk sebaran berekor berat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan φ_X(t) = E[e^(itX)] sebagai solusi ketika MGF gagal eksis (contoh klasik: sebaran Cauchy).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan alasan mengapa φ_X(t) selalu ada untuk semua peubah acak dan sifat perkaliannya pada konvolusi.</p>
  <h4>Poin bahasan</h4><ul><li>Karena |e^(itX)| = 1, ekspektasi φ_X(t) selalu eksis untuk semua t ∈ ℝ dan semua distribusi.</li><li>Sifat konvolusi tetap berlaku: φ_{X+Y}(t) = φ_X(t) φ_Y(t).</li><li>Contoh ikonik: Cauchy(0, γ₁) * Cauchy(0, γ₂) = Cauchy(0, γ₁ + γ₂) via e^(−γ₁|t|) e^(−γ₂|t|) = e^(−(γ₁+γ₂)|t|).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>φ_X(t) = E[e^(itX)] = E[cos(tX)] + i E[sin(tX)]; |φ_X(t)| ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur konsep: gunakan MGF bila eksis karena bebas bilangan imajiner i; beralih ke fungsi karakteristik bila MGF divergen (mis. Cauchy, Student-t).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua peubah independen X₁, X₂ ~ Cauchy(0, 1), rata-ratanya (X₁ + X₂)/2 memiliki fungsi karakteristik φ(t) = φ_{X₁}(t/2) φ_{X₂}(t/2) = e^(−|t|/2) · e^(−|t|/2) = e^(−|t|), sehingga rata-rata dua Cauchy tetap Cauchy(0, 1) (tidak mengerucut!). Latihan: buktikan rata-rata n peubah Cauchy(0,1) tetap Cauchy(0,1).</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar konseptual; rumus inversi Fourier dan teori ukuran probabilitas tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Bab 11.B, Bab 17.B. Sumber: Ross (2019/2023) §7.7; Grimmett &amp; Stirzaker (2020) §5.1 &amp; §5.7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rata-rata sampel besar selalu menyusut variansnya; untuk Cauchy, hukum bilangan besar gagal berlaku.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus jumlah kerusakan dua lini</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh perangkat buku (aproksimasi Poisson, batas Le Cam, konvolusi Poisson, distribusi bersyarat binomial, thinning, dan estimasi parameter) dalam satu kajian kasus industri utuh.</p>
  <details>
  <summary><h3>A. Deskripsi dua lini produksi dan formulasi model</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter operasional dua lini manufaktur paralel independen: Lini 1 (laju λ₁ = 1,5 kerusakan/jam) dan Lini 2 (laju λ₂ = 2,5 kerusakan/jam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelayakan model Poisson dari data mesin dan merumuskan peubah total S = X₁ + X₂.</p>
  <h4>Poin bahasan</h4><ul><li>Lini 1: 300 unit/jam dengan peluang cacat p₁ = 0,005 → λ₁ = 1,5.</li><li>Lini 2: 500 unit/jam dengan peluang cacat p₂ = 0,005 → λ₂ = 2,5.</li><li>Verifikasi batas Le Cam awal: B₁ = 800 × (0,005)² = 0,0200 (sangat layak).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X₁ ~ Pois(1,5); X₂ ~ Pois(2,5); X₁ ⊥ X₂; S = X₁ + X₂ ~ Pois(4,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah formulasi: (1) periksa independensi fisik dua lini (suplai bahan baku &amp; operator terpisah); (2) hitung λ₁ dan λ₂ dari nᵢpᵢ; (3) periksa batas Le Cam sebelum menggabungkan menjadi Pois(4,0).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada skala 1 jam, total produksi 800 unit dengan p = 0,005 menghasilkan λ = 4,0. Peluang nol cacat di Lini 1 adalah e^(−1,5) ≈ 0,223130, di Lini 2 adalah e^(−2,5) ≈ 0,082085, dan hasil kalinya e^(−4,0) ≈ 0,018316 (cocok dengan P(S = 0)). Latihan: hitung ulang jika Lini 2 mengalami kenaikan p₂ menjadi 0,006.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan tidak ada cacat sistemik akibat listrik padam atau satu batch bahan baku bersama.</p>
  <h4>Keterkaitan</h4><p>Bab 1.D, Bab 3.C, Bab 7.A. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.12.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase cacat (0,5% + 0,5% = 1,0%) alih-alih menjumlahkan laju cacat (1,5 + 2,5 = 4,0 unit/jam).</p>
  </details>
  <details>
  <summary><h3>B. Distribusi eksak total kerusakan dan ambang peringatan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi tabel PMF S ~ Pois(4,0) dari s = 0 hingga s = 6 dan menentukan ambang kapasitas inspeksi ulang (rework).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang total kerusakan S ≥ 7 untuk menetapkan protokol peringatan dini.</p>
  <h4>Poin bahasan</h4><ul><li>Tabel lengkap P(S = s) untuk s = 0, 1, 2, 3, 4, 5, 6.</li><li>Perhatikan modus ganda Pois(4) yang jatuh pada s = 3 dan s = 4 (keduanya 0,195367).</li><li>Peluang melebihi kapasitas 6 unit/jam: P(S ≥ 7) = 0,110674.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>P(S = s) = e^(−4) 4^s / s!; P(S ≥ 7) = 1 − Σ_{s=0}^6 P(S = s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: hitung berurutan dengan rekursi P(S = s) = (4/s) P(S = s−1), jumlahkan 0..6, lalu kurangkan dari 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai eksak Pois(4,0): P(0)=0,018316; P(1)=0,073263; P(2)=0,146525; P(3)=0,195367; P(4)=0,195367; P(5)=0,156293; P(6)=0,104196. Jumlah = 0,889326, sehingga P(S ≥ 7) = 0,110674 (~11,1% jam kerja melampaui kapasitas 6 unit). Latihan: cari kapasitas minimum k* agar P(S &gt; k*) ≤ 0,05.</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan jumlah kerusakan per jam tanpa mempertimbangkan variasi waktu perbaikan tiap unit (dibahas di teori antrean).</p>
  <h4>Keterkaitan</h4><p>Bab 18.A, Bab 7.B. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap modus Pois(4) hanya satu titik di s = 4; untuk setiap bilangan bulat λ, Pois(λ) selalu bermodus ganda di λ−1 dan λ.</p>
  </details>
  <details>
  <summary><h3>C. Pelacakan asal kerusakan menggunakan distribusi bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat binomial bersyarat X₁ | (S = 4) ~ Bin(4, 0,375) untuk mengarahkan tim teknisi saat alarm berbunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang mayoritas cacat berasal dari Lini 1 maupun Lini 2 ketika total kerusakan diketahui.</p>
  <h4>Poin bahasan</h4><ul><li>Rasio laju q = 1,5 / 4,0 = 0,375 (Lini 1) dan 1 − q = 0,625 (Lini 2).</li><li>Peluang tepat 2 cacat dari Lini 1 saat total 4: P(X₁ = 2 | S = 4) = 0,329590.</li><li>Ekspektasi bersyarat E[X₁ | S = 4] = 4 × 0,375 = 1,5 unit.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>X₁ | (S = s) ~ Bin(s, 0,375); X₂ | (S = s) ~ Bin(s, 0,625).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah alokasi investigasi: (1) saat S = s diamati, gunakan Bin(s, q) untuk menghitung P(X₁ ≥ k | S = s); (2) bila Lini 2 memiliki proporsi 62,5%, prioritaskan pemeriksaan awal di Lini 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat total S = 4 diamati: P(X₁ = 2 | S = 4) = C(4,2)(0,375)²(0,625)² = 0,329590. Peluang seluruh 4 cacat berasal dari Lini 2 (X₁ = 0) adalah (0,625)⁴ ≈ 0,152588, jauh lebih besar daripada peluang seluruhnya dari Lini 1 yaitu (0,375)⁴ ≈ 0,019775. Latihan: hitung P(X₁ ≥ 3 | S = 4).</p>
  <h4>Batas Cakupan</h4><p>Peluang bersyarat mengasumsikan kerusakan pada kedua lini sama-sama mudah terdeteksi di pos inspeksi akhir.</p>
  <h4>Keterkaitan</h4><p>Bab 7.C, Bab 18.B. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika S = 4 dan X₁ = 2 maka kedua lini sama-sama menyimpang; justru bagi Lini 1, angka 2 masih sangat dekat dengan rata-ratanya 1,5.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan cacat minor vs mayor melalui thinning</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan aliran total S ~ Pois(4,0) menjadi cacat minor yang dapat diperbaiki (80%) dan cacat mayor buang (20%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara independen peluang lonjakan cacat mayor dan minor per jam.</p>
  <h4>Poin bahasan</h4><ul><li>S_minor ~ Pois(4,0 × 0,8) = Pois(3,2).</li><li>S_mayor ~ Pois(4,0 × 0,2) = Pois(0,8).</li><li>Kedua aliran bersifat saling independen secara eksak!</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S = S_minor + S_mayor; S_minor ⊥ S_mayor; E[S_minor] = 3,2; E[S_mayor] = 0,8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah thinning: (1) kalikan λ_total dengan proporsi jenis cacat; (2) perlakukan kedua aliran sebagai dua peubah Poisson independen terpisah; (3) hitung peluang bersama dengan mengalikan peluang masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Peluang dalam satu jam tidak ada cacat mayor sama sekali sekaligus ada tepat 3 cacat minor adalah P(S_mayor = 0) · P(S_minor = 3) = e^(−0,8) · [e^(−3,2)(3,2)³/3!] ≈ 0,449329 × 0,222616 ≈ 0,100028. Latihan: hitung peluang terjadi ≥ 2 cacat mayor dalam satu jam.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan peluang cacat berstatus mayor sama pada kedua lini; bila berbeda, lakukan thinning terpisah lalu jumlahkan.</p>
  <h4>Keterkaitan</h4><p>Bab 7.D, Bab 18.B. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.12.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan peluang bersyarat yang salah karena mengira S_minor dan S_mayor selalu berkorelasi negatif.</p>
  </details>
  <details>
  <summary><h3>E. Rekapitulasi jadwal pemantauan dan evaluasi model</h3></summary>
  <p><strong>Catatan:</strong> Menutup kajian kasus dengan rencana pemantauan mingguan (estimasi λ̂, uji indeks dispersi, dan pengecekan ulang batas Le Cam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang protokol audit model probabilitas berkelanjutan di lingkungan produksi nyata.</p>
  <h4>Poin bahasan</h4><ul><li>Pengumpulan data shift 8 jam: λ_shift = 8 × 4 = 32 (mulai layak dihampiri Normal dengan koreksi kontinuitas).</li><li>Cek indeks dispersi ID = s²/s̄ setiap akhir minggu untuk mendeteksi cacat klaster.</li><li>Peninjauan ulang bila salah satu lini menambah kecepatan atau berubah peluang cacat pᵢ.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>λ_shift = 32; σ_shift = √32 ≈ 5,6569; ID = s²/s̄.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus audit 4 langkah: (1) catat total cacat dan rincian lini per shift; (2) perbarui λ̂₁, λ̂₂, λ̂; (3) uji ID mendekati 1; (4) sesuaikan ambang kapasitas rework jika λ̂ bergeser signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu shift 8 jam (λ = 32, σ ≈ 5,657), rentang normal ±2σ adalah sekitar [21, 43] unit cacat. Jika dalam satu shift muncul 50 unit cacat (lebih dari +3σ di atas rata-rata), tim mutu wajib langsung menyelidiki anomali bahan baku atau kalibrasi mesin. Latihan: rancang ringkasan 1 paragraf rekomendasi kapasitas rework untuk manajer operasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup diagram kendali statistik formal (c-chart / u-chart Shewhart) yang dibahas lengkap pada Statistika Industri.</p>
  <h4>Keterkaitan</h4><p>Bab 16, Bab 18.A–18.D. Sumber: Ross (2019/2023) §6.3 &amp; §8.6; Grimmett &amp; Stirzaker (2020) §3.8 &amp; §4.12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan parameter awal λ₁ = 1,5 dan λ₂ = 2,5 dipakai selamanya tanpa audit periodik saat volume produksi berubah.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>Ross, S. M. (2019/2023).</strong> <em>A First Course in Probability</em> (Ed. 10). Pearson. ISBN 978-0-13-475311-9 (eText 2023: 978-0-13-802788-9). <a href="https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138027889">Pearson</a>. Bagian rujukan: §4.7 (Poisson), §6.3 (Jumlah Peubah Acak Independen), §7.7 (MGF), §8.5 (Teorema Batas Poisson), dan §8.6 (Batas Galat Le Cam).</li>
<li><strong>Grimmett, G. R., &amp; Stirzaker, D. R. (2020).</strong> <em>Probability and Random Processes</em> (Ed. 4). Oxford University Press. ISBN 978-0-19-884760-1 (pbk: 978-0-19-884759-5). <a href="https://global.oup.com/academic/product/probability-and-random-processes-9780198847601">Oxford University Press</a>. Bagian rujukan: §3.8 (Jumlah Peubah Diskrit), §4.8 (Jumlah Peubah Kontinu), §4.12 (Kopling dan Hampiran Poisson), §5.1 (PGF), dan §5.7 (Fungsi Karakteristik).</li>
<li><strong>Blitzstein, J. K., &amp; Hwang, J. (2019).</strong> <em>Introduction to Probability</em> (Ed. 2). CRC Press / Chapman &amp; Hall. ISBN 978-1-138-36991-7. <a href="https://books.google.com/books/about/Introduction_to_Probability_Second_Editi.html?id=XrcwzgEACAAJ">Google Books</a>. Bagian rujukan: §4.7 (Poisson), §8.2 (Convolutions), dan §8.4 (Gamma/Erlang).</li>
</ol>
