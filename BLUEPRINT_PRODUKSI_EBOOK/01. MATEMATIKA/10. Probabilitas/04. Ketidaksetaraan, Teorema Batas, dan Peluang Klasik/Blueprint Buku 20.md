<h1>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Teorema Batas Pusat (CLT) klasik Lindeberg-Lévy, pembakuan rata-rata dan jumlah total, prosedur pembacaan kurva Normal baku, Teorema De Moivre-Laplace untuk Binomial, koreksi kesinambungan ±0,5, analisis ketepatan (skewness dan batas Berry-Esseen), hampiran Normal untuk Poisson, pengantar CLT peubah tak sejenis (Lindeberg-Feller/Lyapunov), tabel nilai Normal baku, latihan bertahap, soal cerita beban listrik, perancangan kapasitas, dan kajian kasus antrean muatan gudang; mode konvergensi umum menjadi milik Buku 18, dan Hukum Bilangan Besar menjadi milik Buku 19.</p>

<details>
<summary><h2>Bab 1: Gagasan teorema batas pusat</h2></summary>

<p><em>Konteks bab:</em> Bab 1 (<em>Gagasan teorema batas pusat</em>) berfokus pada membangun intuisi kurva lonceng universal, beda LLN vs. CLT, serta bentuk jumlah dan rata-rata dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Mengapa Kurva Lonceng Muncul di Mana-mana?</h3></summary>

  <p><strong>Catatan:</strong> Bab pembuka menjelaskan fenomena paling terkenal di seluruh matematika terapan: penjumlahan banyak efek acak kecil selalu mendekati kurva Normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami intuisi bahwa CLT bekerja untuk hampir semua bentuk distribusi awal (seragam, menceng, diskrit).</p>

  <h4>Poin bahasan</h4>
  <p>Penjumlahan peubah independen X₁ + ... + X_n; perataan sifat menceng; munculnya lonceng simetris universal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z_n = (S_n − nμ) / (σ√n) →^d N(0, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan histogram jumlah 1 dadu (datar), 2 dadu (segitiga), dan 5 dadu (mulai menyerupai lonceng halus!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu lemparan dadu adil berbentuk kotak datar (peluang 1/6 tiap sisi); jumlah 2 dadu berbentuk segitiga memuncak di 7; jumlah 10 dadu sudah tampak sangat mulus menyerupai kurva lonceng berpusat di 35! Latihan: sketsa bentuk distribusi untuk jumlah 1, 2, dan 3 peubah Uniform(0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; syarat formal disajikan di Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung Buku 19 (LLN) menuju puncak rumpun 04 Probabilitas. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira CLT hanya berlaku bila data asalnya sendiri sudah berdistribusi Normal.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan LLN (Titik μ) vs. CLT (Kurva Lonceng)</h3></summary>

  <p><strong>Catatan:</strong> Menghilangkan kebingungan paling umum antara dua teorema besar di rumpun 04.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan faktor skala X̄_n → μ (LLN) terhadap √n(X̄_n − μ)/σ →^d N(0, 1) (CLT).</p>

  <h4>Poin bahasan</h4>
  <p>LLN mengecilkan lebar menjadi 0; CLT memperbesar kembali dengan √n agar terlihat bentuk kurva galatnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>LLN: Var(X̄_n) = σ²/n → 0; CLT: Var(√n(X̄_n − μ)/σ) = 1 tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan LLN untuk pertanyaan 'ke mana rata-rata menuju?' dan CLT untuk pertanyaan 'berapa peluang rata-rata meleset lebih dari ε?'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada dadu adil n = 100, LLN mengatakan X̄_{100} dekat dengan 3,5; CLT mempertajamnya: X̄_{100} ≈ N(3,5; σ²/100) dengan SD ≈ 0,171 sehingga 95% sampel jatuh di [3,16; 3,84]! Latihan: hitung selang 95% serupa untuk n = 400 dadu.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembeda konseptual utama antara Buku 19 dan Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 18 Bab 1E dan Buku 19 Bab 18E. Sumber: Ross (2019, Bab 8); Durrett (2019, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira LLN dan CLT menghasilkan batas berbeda karena saling bertentangan.</p>

  </details>

  <details>
  <summary><h3>C. Dua Bentuk Setara CLT: Jumlah S_n vs. Rata-rata X̄_n</h3></summary>

  <p><strong>Catatan:</strong> Membiasakan pembaca berpindah mulus antara versi jumlah total dan versi rata-rata sampel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis hampiran distribusi untuk S_n ≈ N(nμ, nσ²) dan X̄_n ≈ N(μ, σ²/n).</p>

  <h4>Poin bahasan</h4>
  <p>Kesetaraan aljabar (S_n − nμ)/(σ√n) = (X̄_n − μ)/(σ/√n).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S_n ≈ N(nμ, nσ²) ⇔ X̄_n ≈ N(μ, σ²/n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih bentuk jumlah bila soal menanyakan total (misal total beban listrik 100 rumah); pilih bentuk rata-rata bila soal menanyakan rata-rata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu paket memiliki μ = 500 g, σ = 20 g. Untuk n = 100 paket: bentuk jumlah memberi total S_{100} ≈ N(50.000; 40.000) (SD = 200 g); bentuk rata-rata memberi X̄_{100} ≈ N(500; 4) (SD = 2 g). Latihan: periksa bahwa Z untuk S_{100} = 50.400 tepat sama dengan Z untuk X̄_{100} = 504 (keduanya Z = +2).</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat penting bagi Bab 3–4 dan Bab 13–15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bentuk kerja utama seluruh Buku 20. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan SD = σ√n untuk rata-rata atau SD = σ/√n untuk jumlah total.</p>

  </details>

  <details>
  <summary><h3>D. Peran Penyelamat CLT pada Inferensi Statistika</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan alasan mengapa distribusi Normal mendominasi selang kepercayaan dan uji hipotesis meski data dunia nyata jarang Normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana X̄_n ≈ N(μ, σ²/n) memungkinkan perhitungan nilai-p dan margin galat.</p>

  <h4>Poin bahasan</h4>
  <p>Selang kepercayaan 95%: X̄_n ± 1,96(σ/√n); margin galat survei.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tingkat kepercayaan 95%, nilai kritis z_{0,025} ≈ 1,96.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan SD(X̄_n) = σ/√n ke batas ±1,96 SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada survei proporsi p ≈ 0,5 dengan n = 1.000, SE = 0,5/√1000 ≈ 0,0158, sehingga margin galat 95% adalah 1,96 × 0,0158 ≈ ±0,031 (±3,1%) — tepat angka yang sering muncul di berita pemilu! Latihan: hitung margin galat 95% untuk n = 400 (≈ ±4,9%).</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan langsung dari cabang Probabilitas ke cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Buku 19 Bab 16A dengan CLT. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira margin galat ±3% pada survei n = 1.000 berlaku pada data mentah individual, padahal hanya berlaku untuk rata-rata/proporsi.</p>

  </details>

  <details>
  <summary><h3>E. Contoh Awal: Menaksir Jumlah 100 Lemparan Koin</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan satu perhitungan kilat CLT untuk menunjukkan betapa akurat dan ringkasnya hampiran Normal dibanding menjumlahkan kombinasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(45 ≤ S_{100} ≤ 55) untuk 100 koin adil memakai kurva Normal baku.</p>

  <h4>Poin bahasan</h4>
  <p>μ = 0,5, σ = 0,5 ⇒ S_{100} ≈ N(50, 25) (SD = 5).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(45 ≤ S_{100} ≤ 55) ≈ Φ(1) − Φ(−1) ≈ 0,6827 (tanpa koreksi kesinambungan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bakukan batas bawah dan atas dengan (x − 50)/5 lalu baca selisih nilai Φ(z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas 45 dan 55 tepat berada pada ±1 SD dari 50, sehingga peluangnya sekitar 68,3% (dengan koreksi kesinambungan 44,5–55,5 di Bab 6 naik menjadi 72,9%, mendekati nilai eksak 72,87%!). Latihan: taksir P(S_{100} ≥ 60) tanpa koreksi (Φ(−2) ≈ 0,0228).</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau langsung menuju De Moivre-Laplace (Bab 5) dan koreksi kesinambungan (Bab 6).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi numerik bagi Bab 2–6. Sumber: Ross (2019, Bab 8); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai varian 5 alih-alih 25 sehingga membagi dengan √5 bukannya 5 saat membakukan Z.</p>

  </details>

  <details>
  <summary><h3>F. Peta Jalan Buku 20 dan Batas Cakupan</h3></summary>

  <p><strong>Catatan:</strong> Memetakan alur 18 bab dari pernyataan formal CLT, De Moivre-Laplace, koreksi kesinambungan, hingga kajian kasus antrean muatan gudang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran Buku 20 sebagai puncak teori limit klasik di rumpun 04.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga blok: pernyataan &amp; prosedur hitung (Bab 1–6), ketepatan &amp; perluasan (Bab 7–12), latihan &amp; kajian kasus (Bab 13–18).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sasaran akhir: mahir menggunakan hampiran Normal, koreksi kesinambungan, dan memeriksa syarat validitasnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kuasai Bab 2–6 untuk prosedur teknis, Bab 7–10 untuk batas berlakunya, lalu latih di Bab 13–18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kajian kasus antrean muatan gudang (Bab 18), pembaca akan menggabungkan CLT, perhitungan peluang melebihi kapasitas truk, dan margin desain aman. Latihan: sebutkan mengapa buku ini ditutup dengan studi kasus perancangan kapasitas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian Lindeberg-Feller tingkat lanjut penuh; hanya pernyataan konseptual di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan memposisikan Buku 20 sesudah Buku 19. Sumber: Durrett (2019, Bab 3); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghafal tabel Z tanpa memeriksa asumsi i.i.d. dan varian berhingga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pernyataan teorema batas pusat</h2></summary>

<p><em>Konteks bab:</em> Bab 2 (<em>Pernyataan teorema batas pusat</em>) berfokus pada merumuskan CLT klasik Lindeberg-Lévy, sketsa bukti MGF, dan makna tanda hampiran dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Syarat Resmi CLT Klasik (Lindeberg-Lévy)</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan secara tegas empat syarat yang wajib diperiksa sebelum menggunakan CLT standar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyebutkan asumsi i.i.d., mean berhingga μ, serta varian positif dan berhingga 0 < σ² < ∞.</p>

  <h4>Poin bahasan</h4>
  <p>1. Saling bebas; 2. Berdistribusi identik; 3. μ = E[X₁] ada; 4. 0 < σ² = Var(X₁) < ∞.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>lim_{n→∞} P( [√n(X̄_n − μ)/σ] ≤ z ) = Φ(z) = (1/√2π) ∫_{−∞}^z e^{−u²/2} du untuk setiap z ∈ ℝ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keempat asumsi secara berurutan pada setiap soal; pastikan σ ≠ 0 (bukan konstan) dan σ < ∞ (bukan Cauchy/t_2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: distribusi Eksponensial(λ = 2) memiliki μ = 0,5 dan σ² = 0,25 ∈ (0, ∞), sehingga meski sangat menceng ke kanan, CLT klasik tetap sah berlaku! Sebaliknya Cauchy(0, 1) gagal karena σ² = ∞. Latihan: cek keempat syarat CLT untuk distribusi Uniform(0, 1) dan t-Student(df = 2).</p>

  <h4>Batas Cakupan</h4>
  <p>Versi klasik Lindeberg-Lévy; versi tak identik disinggung di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung Buku 18 Bab 2A &amp; 8C. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira CLT masih berlaku untuk distribusi dengan varian tak hingga seperti Pareto α = 1,5.</p>

  </details>

  <details>
  <summary><h3>B. Sketsa Bukti CLT Melalui MGF</h3></summary>

  <p><strong>Catatan:</strong> Menampilkan alur bukti elegan tingkat S1 menggunakan ekspansi Taylor fungsi pembangkit momen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengikuti langkah M_{Z_n}(t) = [M_Y(t/√n)]^n → e^{t²/2} untuk peubah baku Y_i = (X_i − μ)/σ.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat M_Y(0) = 1, M_Y'(0) = E[Y] = 0, M_Y''(0) = E[Y²] = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>M_Y(t/√n) = 1 + t²/(2n) + o(1/n) ⇒ [M_Y(t/√n)]^n → e^{t²/2} = M_Z(t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah X_i menjadi peubah baku Y_i; terapkan aturan faktorisasi MGF; ambil limit memakai (1 + a/n)^n → e^a dan Teorema Kontinuitas MGF (Buku 18 Bab 7B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk Y_i ~ N(0, 1) sendiri, M_Y(t/√n) = e^{t²/(2n)} sehingga pangkat n-nya tepat e^{t²/2} untuk SEMUA n (bahkan n = 1!). Latihan: tuliskan dua suku pertama ekspansi M_Y(t/√n) untuk Bernoulli simetris Y_i ∈ {−1, +1} (M_Y(u) = cosh(u) ≈ 1 + u²/2).</p>

  <h4>Batas Cakupan</h4>
  <p>Sketsa tingkat S1; kasus tanpa MGF ditangani fungsi karakteristik (Buku 18 Bab 8C).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 18 Bab 7B ke dalam CLT. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bukti MGF membuktikan CLT untuk semua distribusi bervarian berhingga (padahal ada distribusi bervarian berhingga tanpa MGF, wajib pakai CF!).</p>

  </details>

  <details>
  <summary><h3>C. Makna Tanda '≈' (Mendekati dalam Sebaran) pada n Berhingga</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara tegas bahwa untuk n tertentu seperti n = 40, CLT memberikan hampiran, bukan kesamaan eksak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kalimat limit eksak '→^d N(0, 1)' dari aturan praktis 'X̄_n ≈ N(μ, σ²/n)'.</p>

  <h4>Poin bahasan</h4>
  <p>Tanda →^d (n → ∞) vs. tanda ≈ (n berhingga besar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n besar: P(a ≤ S_n ≤ b) ≈ Φ((b − nμ)/(σ√n)) − Φ((a − nμ)/(σ√n)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gunakan tanda '≈' (hampir sama dengan) saat menulis hasil numerik dari CLT untuk sampel berhingga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila X_i ~ Exp(1), untuk n = 1 nilainya sama sekali bukan Normal (bahkan tak bisa negatif!); untuk n = 30 sudah cukup mendekati N(1; 1/30) di sekitar mean, namun ekor kirinya tetap bernilai 0 di bawah 0. Latihan: sebutkan mengapa kurva Normal selalu memberi peluang positif sangat kecil untuk nilai negatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Disiplin notasi dan interpretasi ilmiah.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan ketepatan hampiran Bab 7. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis P(X̄_{30} ≤ 0) = 0,000001 sebagai hasil eksak padahal X_i ≥ 0 sehingga peluang aslinya tepat 0.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa CLT Tidak Mengubah Distribusi Data Asli?</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan salah paham visual: mengambil banyak sampel membuat histogram RATA-RATA berbentuk lonceng, bukan histogram data mentah!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan distribusi populasi X_i (tetap sama apa pun nilai n!) dari distribusi sampling X̄_n (makin sempit dan makin Normal).</p>

  <h4>Poin bahasan</h4>
  <p>Histogram 1.000 data individu vs. histogram 1.000 rata-rata sampel berukuran n = 30.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X_i ~ F tetap selamanya; hanya X̄_n dan S_n yang menjadi Normal saat n membesar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan selalu: 'Apakah yang diplot ini data satu per satu (X_i) atau hasil penjumlahan/rata-rata banyak data (S_n / X̄_n)?'</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melempar 1.000 dadu tunggal tetap menghasilkan histogram datar 6 batang setinggi ~167 masing-masing (BUKAN lonceng!); hanya jika kita mengelompokkannya menjadi rata-rata 25 dadu lalu mengulangnya barulah muncul lonceng! Latihan: jelaskan hal serupa pada data waktu tunggu pelanggan berdistribusi Eksponensial.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan salah paham visual paling sering di kelas statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 12 (kesalahan umum CLT). Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Berharap histogram 10.000 nilai waktu tunggu individual akan berubah menjadi kurva lonceng Normal.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Empat Fakta Inti CLT</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 2 dengan empat poin ringkas sebelum masuk ke prosedur pembakuan Bab 3.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan konsep (asumsi, bentuk Z, bentuk rata-rata, dan bentuk jumlah).</p>

  <h4>Poin bahasan</h4>
  <p>i.i.d. + 0 < σ² < ∞; Z_n →^d N(0, 1); X̄_n ≈ N(μ, σ²/n); S_n ≈ N(nμ, nσ²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat ekspresi siap digunakan pada seluruh sisa buku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan keempat baris tersebut sebagai cek awal sebelum mengerjakan Bab 3–6.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada data dengan μ = 12, σ = 3, dan n = 36, langsung terbaca X̄_{36} ≈ N(12; 0,25) (SD = 0,5) dan S_{36} ≈ N(432; 324) (SD = 18). Latihan: tulis pasangan hampiran X̄_n dan S_n untuk μ = 4, σ = 2, n = 64.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 2 sebelum prosedur pembakuan Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 3–4. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kuadrat pada varians σ²/n saat menuliskan notasi N(μ, σ²/n).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Membakukan rata-rata contoh</h2></summary>

<p><em>Konteks bab:</em> Bab 3 (<em>Membakukan rata-rata contoh</em>) berfokus pada melatih pembakuan skor Z untuk rata-rata sampel, jumlah total, proporsi, dan denormalisasi dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Rumus Pembakuan (Z-score) Rata-rata Contoh</h3></summary>

  <p><strong>Catatan:</strong> Melatih langkah mekanis paling penting: mengubah rata-rata X̄_n menjadi skor baku Z berpusat 0 dan ber-SD 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung z = (x̄ − μ) / (σ / √n) secara akurat dan menafsirkan tandanya.</p>

  <h4>Poin bahasan</h4>
  <p>Pembilang = selisih terhadap mean populasi; penyebut = galat baku SE = σ/√n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (X̄_n − μ) / (σ / √n) = √n (X̄_n − μ) / σ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung SE = σ/√n dulu sebagai langkah terpisah agar tidak salah membagi; kurangkan μ dari x̄; bagi hasilnya dengan SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila μ = 50, σ = 8, dan n = 64, maka SE = 8/8 = 1,0. Rata-rata sampel x̄ = 52 memiliki Z = (52 − 50)/1,0 = +2,0 (2 galat baku di atas rata-rata). Latihan: hitung Z untuk x̄ = 48,5 dan x̄ = 51,5 pada data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Langkah dasar untuk seluruh pembacaan tabel Normal Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan skor Z satu data (Buku 07 Bab 9C) dengan skor Z rata-rata. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi (x̄ − μ) dengan σ (8) saja alih-alih SE = σ/√n (1,0).</p>

  </details>

  <details>
  <summary><h3>B. Rumus Pembakuan Jumlah Total S_n</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan rumus pasangan saat soal langsung menyebutkan batas jumlah total S_n seperti 'total berat melebihi 1.000 kg'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung z = (s − nμ) / (σ√n) dan membuktikan hasilnya selalu tepat sama dengan versi rata-rata.</p>

  <h4>Poin bahasan</h4>
  <p>Mean total = nμ; SD total = σ√n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (S_n − nμ) / (σ√n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nμ dan σ√n sebagai dua angka terpisah; kurangkan nμ dari s; bagi dengan σ√n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada data subbab A (μ = 50, σ = 8, n = 64), nμ = 3.200 dan σ√n = 64. Total s = 3.328 memberi Z = (3.328 − 3.200)/64 = 128/64 = +2,0 — identik dengan versi rata-rata x̄ = 3.328/64 = 52! Latihan: hitung Z untuk total s = 3.104.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat hitung utama untuk soal beban listrik (Bab 15) dan gudang (Bab 18).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 1C. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan SD total sebagai nσ alih-alih σ√n.</p>

  </details>

  <details>
  <summary><h3>C. Mengubah Batas Z Kembali ke Nilai Asli (Denormalisasi)</h3></summary>

  <p><strong>Catatan:</strong> Melatih arah balik: jika kita tahu Z = 1,645 (batas 5% atas), berapa batas fisik dalam kilogram atau watt?</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung x̄ = μ + z·(σ/√n) dan s = nμ + z·(σ√n).</p>

  <h4>Poin bahasan</h4>
  <p>Nilai kritis baku: z = 1,645 (ekor atas 5%), 1,96 (dua sisi 5%), 2,326 (ekor atas 1%).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x̄_kritis = μ + z (σ / √n); s_kritis = nμ + z (σ√n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca nilai z yang sesuai dengan peluang target dari tabel Bab 11; kalikan dengan SE atau SD total; tambahkan mean.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk muatan n = 100 kotak (μ = 20 kg, σ = 4 kg), nμ = 2.000 kg dan SD total = 40 kg. Batas muatan yang hanya terlampaui 5% waktu (z = 1,645) adalah 2.000 + 1,645(40) = 2.065,8 kg! Latihan: hitung batas kapasitas truk agar peluang kelebihan muatan hanya 1% (z = 2,326).</p>

  <h4>Batas Cakupan</h4>
  <p>Sangat penting bagi Bab 16–18 (perancangan batas aman).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan CLT langsung ke desain rekayasa. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan z = 1,96 untuk batas satu sisi 5% (seharusnya z = 1,645; z = 1,96 untuk dua sisi 5%).</p>

  </details>

  <details>
  <summary><h3>D. Pembakuan pada Proporsi Sampel p̂_n = S_n / n</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan rumus pembakuan khusus untuk data biner ya/tidak dengan μ = p dan σ = √[p(1 − p)].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Z = (p̂_n − p) / √[p(1 − p)/n] secara cepat tanpa salah tanda.</p>

  <h4>Poin bahasan</h4>
  <p>SE proporsi = √[p(1 − p)/n]; syarat praktis np ≥ 10 dan n(1 − p) ≥ 10.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (p̂_n − p) / √[p(1 − p) / n].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung p(1−p)/n terlebih dahulu lalu tarik akarnya untuk SE; baru bagi (p̂ − p) dengan SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada p = 0,40 dan n = 200, SE = √(0,24/200) = √0,0012 ≈ 0,0346. Proporsi sampel p̂ = 0,47 memiliki Z = (0,47 − 0,40)/0,0346 ≈ +2,02. Latihan: hitung Z untuk p̂ = 0,35 pada data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau langsung menuju De Moivre-Laplace Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2B Buku 19 dengan CLT. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi p(1−p) dengan n di dalam tanda akar.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Cek Cepat Tanda dan Besar Skor Z</h3></summary>

  <p><strong>Catatan:</strong> Menumbuhkan kepekaan kewajaran: skor Z = +0,5 sangat biasa, Z = +2 mulai jarang, Z = +5 hampir mustahil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan segera apakah suatu rata-rata sampel wajar atau mencurigakan dari nilai skor Z-nya.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan 68–95–99,7 pada skor Z (|Z| ≤ 1, 2, 3).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(|Z| > 2) ≈ 4,55%; P(|Z| > 3) ≈ 0,27%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai |Z| terhadap patokan 1, 2, dan 3 sebelum membuka tabel rinci.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah pabrik mengklaim berat rata-rata paket 500 g (σ = 10 g), lalu 100 paket sampel memberi x̄ = 496 g, maka SE = 1 g dan Z = −4,0 (peluang < 0,00007!). Klaim pabrik sangat patut dicurigai! Latihan: tafsirkan nilai Z = −1,2 dan Z = +3,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 3 sebelum menghitung peluang penuh di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi uji hipotesis di bidang Statistika. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima hasil hitung Z = +12 tanpa curiga bahwa mungkin lupa membagi dengan √n atau salah satuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Menghitung peluang dengan hampiran normal</h2></summary>

<p><em>Konteks bab:</em> Bab 4 (<em>Menghitung peluang dengan hampiran normal</em>) berfokus pada menyusun prosedur 4 langkah menghitung peluang Normal beserta simetri dan aturan 68–95–99,7 dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Empat Langkah Baku Menghitung Peluang CLT</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan prosedur kerja tunggal yang rapi dan selalu konsisten untuk semua soal peluang rata-rata maupun jumlah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan urutan: (1) identifikasi μ, σ, n; (2) hitung mean &amp; SE; (3) bakukan ke Z; (4) baca Φ(z).</p>

  <h4>Poin bahasan</h4>
  <p>Tiga tipe pertanyaan: ekor kiri P(X ≤ a), ekor kanan P(X ≥ b), dan selang P(a ≤ X ≤ b).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X ≤ a) ≈ Φ(z_a); P(X ≥ b) ≈ 1 − Φ(z_b) = Φ(−z_b); P(a ≤ X ≤ b) ≈ Φ(z_b) − Φ(z_a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gambar sketsa kecil kurva lonceng dan arsir wilayah yang ditanyakan sebelum membuka tabel Φ(z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: waktu layanan rata-rata μ = 4 menit, σ = 2 menit, n = 64 pelanggan (SE = 2/8 = 0,25 menit). Peluang rata-rata waktu layanan > 4,5 menit: z = (4,5 − 4)/0,25 = +2,0 ⇒ P ≈ 1 − Φ(2,0) = 1 − 0,9772 = 0,0228 (2,28%). Latihan: hitung peluang rata-rata berada antara 3,75 dan 4,25 menit (≈ 68,27%).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur inti yang dipakai sepanjang Bab 4–6 dan 13–16.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 dengan tabel Z Bab 11. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca nilai Φ(z) langsung untuk pertanyaan 'lebih besar dari' tanpa mengurangkannya dari 1.</p>

  </details>

  <details>
  <summary><h3>B. Memanfaatkan Simetri Kurva Normal Baku</h3></summary>

  <p><strong>Catatan:</strong> Mempermudah pembacaan tabel Φ(z) untuk nilai z negatif menggunakan identitas Φ(−z) = 1 − Φ(z).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang selang simetris P(|Z| ≤ c) = 2Φ(c) − 1 dan ekor negatif tanpa perlu tabel terpisah.</p>

  <h4>Poin bahasan</h4>
  <p>Φ(0) = 0,5; Φ(−z) = 1 − Φ(z); P(−c ≤ Z ≤ c) = 2Φ(c) − 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(Z ≤ −1,5) = 1 − Φ(1,5) = 1 − 0,9332 = 0,0668.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk selang simetris di sekitar μ, cukup hitung satu sisi z > 0 lalu gunakan 2Φ(z) − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada data subbab A (μ = 4, SE = 0,25), peluang rata-rata berada dalam ±0,375 menit dari 4 (z = 1,5) adalah 2(0,9332) − 1 = 0,8664 (86,64%). Latihan: hitung P(X̄_{64} ≤ 3,625) memakai simetri.</p>

  <h4>Batas Cakupan</h4>
  <p>Efisiensi pembacaan tabel Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar penggunaan tabel satu halaman Bab 11. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis Φ(−z) = −Φ(z) sehingga menghasilkan peluang negatif.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung Peluang Selang Dua Sisi Tak Simetris</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketelitian ketika batas bawah dan batas atas tidak berjarak sama dari mean μ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(a ≤ X̄_n ≤ b) dengan dua skor Z berbeda (termasuk satu negatif dan satu positif).</p>

  <h4>Poin bahasan</h4>
  <p>Φ(z_b) − Φ(z_a); kewaspadaan tanda saat Φ(z_a) negatif? (tidak! selalu 0 < Φ < 1).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(z_a ≤ Z ≤ z_b) = Φ(z_b) − Φ(z_a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bakukan kedua batas menjadi z_a dan z_b secara terpisah; cari kedua nilai Φ; kurangkan yang kecil dari yang besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada data subbab A (μ = 4, SE = 0,25), hitung P(3,75 ≤ X̄_{64} ≤ 4,50). Diperoleh z_a = −1,0 (Φ = 0,1587) dan z_b = +2,0 (Φ = 0,9772), sehingga P ≈ 0,9772 − 0,1587 = 0,8185 (81,85%). Latihan: hitung P(4,25 ≤ X̄_{64} ≤ 4,50) (hasil 0,1359).</p>

  <h4>Batas Cakupan</h4>
  <p>Mencakup seluruh kombinasi tanda batas.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada Bab 13 dan Bab 15. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan skor z (2 − (−1) = 3) dulu baru mencari Φ(3) — kesalahan fatal!</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Peluang dari Distribusi Awal Non-Normal (Eksponensial)</h3></summary>

  <p><strong>Catatan:</strong> Mendemonstrasikan langsung kekuatan CLT pada distribusi sangat menceng ke kanan seperti waktu antar-kedatangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang jumlah 36 waktu tunggu Exp(0,5) melebihi 80 menit.</p>

  <h4>Poin bahasan</h4>
  <p>Exp(0,5): μ = 2, σ = 2; n = 36 ⇒ nμ = 72, SD total = 2√36 = 12.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(S_{36} > 80) ≈ 1 − Φ((80 − 72)/12) = 1 − Φ(0,667) ≈ 0,2525.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung mean dan SD satu pengamatan dulu dari parameter distribusi asal; lalu jalankan 4 langkah baku subbab A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 36 pelanggan berturut-turut, peluang total waktu layanan melampaui 80 menit adalah sekitar 25,3% (meskipun 1 waktu layanan sangat menceng, jumlah 36 waktu sudah cukup baik dihampiri Normal di daerah tengah). Latihan: hitung peluang total waktu layanan 36 pelanggan kurang dari 60 menit (Z = −1,0 → 15,87%).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh konkret CLT pada distribusi kontinu menceng.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan Bab 1A dan Bab 2A. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa untuk Exp(λ), SD sama dengan mean (1/λ), bukan 1/λ².</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi Kewajaran Hasil dengan Aturan 68–95–99,7</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 4 dengan kebiasaan cek cepat tanpa tabel untuk menangkap kesalahan pembakuan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah peluang yang dihitung masuk akal terhadap posisi batas pada kurva lonceng.</p>

  <h4>Poin bahasan</h4>
  <p>1 SD ≈ 68%, 2 SD ≈ 95%, 3 SD ≈ 99,7%; ekor > 3 SD ≈ 0,135%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek tanda: bila batas di atas mean, peluang 'lebih besar dari' wajib < 0,50.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan angka hasil Φ(z) dengan arsir sketsa kurva lonceng Anda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila batas x = 4,5 > μ = 4 dan Anda mendapat P(X̄ > 4,5) = 0,9772 (> 0,50), langsung ketahuan lupa mengurangkan dari 1! Latihan: perkirakan peluang P(X̄ > 4,5) secara mental bila SE = 0,25 (Z = 2 → sekitar 2,5%).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 4 sebelum kasus khusus Binomial (Bab 5).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jaring pengaman bagi Bab 5–6 dan 13–16. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyalin angka kalkulator tanpa mengecek apakah nilainya harus di atas atau di bawah 0,5.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: De Moivre-Laplace</h2></summary>

<p><em>Konteks bab:</em> Bab 5 (<em>De Moivre-Laplace</em>) berfokus pada membahas Teorema De Moivre-Laplace, syarat np ≥ 10, hampiran lokal, dan aplikasi pemilu dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Pernyataan Teorema De Moivre-Laplace</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan versi sejarah paling awal CLT (1733/1812): hampiran Normal untuk distribusi Binomial(n, p).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menulis rumus pembakuan khusus Binomial(n, p) sebagai kasus khusus CLT dengan X_i ~ Bernoulli(p).</p>

  <h4>Poin bahasan</h4>
  <p>S_n ~ Binomial(n, p); μ = np; σ = √[np(1 − p)].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p tetap dan n → ∞: (S_n − np) / √[np(1 − p)] →^d N(0, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan mean np dan SD √[np(1−p)] ke dalam prosedur pembakuan 4 langkah Bab 4A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Binomial(400; 0,4), diperoleh μ = 160 dan σ = √(400×0,4×0,6) = √96 ≈ 9,80. Jadi S_{400} ≈ N(160; 96). Latihan: tentukan μ dan σ untuk Binomial(250; 0,2) (μ = 50, σ = √40 ≈ 6,32).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus khusus CLT untuk jumlah n peubah Bernoulli independen.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 07–08 (Bernoulli/Binomial) langsung ke CLT. Sumber: Ross (2019, Bab 5 &amp; 8); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menarik akar kuadrat dari np(1−p) saat menghitung SD Binomial.</p>

  </details>

  <details>
  <summary><h3>B. Syarat Praktis Validitas: np ≥ 10 dan n(1 − p) ≥ 10</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan aturan praktis agar kurva Binomial cukup simetris dan tidak terpotong dinding 0 atau n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan hampiran De Moivre-Laplace sebelum mulai menghitung Z.</p>

  <h4>Poin bahasan</h4>
  <p>Aturan baku np ≥ 10 dan n(1 − p) ≥ 10 (sebagian buku memakai ≥ 5 untuk estimasi kasar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedua sisi mean (sukses dan gagal) harus masing-masing ≥ 10.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung np dan n(1−p); bila keduanya ≥ 10 lanjutkan Normal; bila salah satunya kecil (misal np = 2), gunakan Poisson!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk Binomial(100; 0,03), np = 3 < 10 → JANGAN pakai Normal, pakai Poisson(3)! Untuk Binomial(100; 0,20), np = 20 ≥ 10 dan n(1−p) = 80 ≥ 10 → aman memakai Normal. Latihan: uji kelayakan untuk Binomial(40; 0,85) (n(1−p) = 6 < 10, hati-hati!).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan keputusan praktis yang mencegah kesalahan paling sering pada Binomial.</p>

  <h4>Keterkaitan</h4>
  <p>Menyandingkan syarat Poisson (Buku 18 Bab 10A) vs. syarat Normal. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek n ≥ 30 tanpa memeriksa apakah np atau n(1−p) terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Hampiran Lokal (Satu Titik P(S_n = k))</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa De Moivre-Laplace bahkan mampu menghampiri peluang tepat satu nilai tunggal k melalui lebar batang 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(S_n = k) ≈ Φ((k + 0,5 − np)/σ) − Φ((k − 0,5 − np)/σ) maupun memakai densitas φ(z)/σ.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan versi integral (selang k ± 0,5) vs. versi lokal (1/σ) φ((k − np)/σ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(S_n = k) ≈ (1 / √[2π np(1−p)]) · exp(−(k − np)² / [2np(1−p)]).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk satu titik tunggal k, selalu gunakan lebar interval [k − 0,5; k + 0,5] atau rumus densitas lokal di atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 100 koin adil (μ = 50, σ = 5), peluang tepat 50 Angka adalah P(S_{100} = 50) ≈ (1/(5√2π)) ≈ 0,0798 (nilai eksak C(100,50)/2^{100} ≈ 0,0796 — sangat akurat!). Latihan: hitung hampiran P(S_{100} = 55) memakai rumus lokal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau langsung pentingnya koreksi kesinambungan (Bab 6).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan panggung langsung bagi Bab 6. Sumber: Feller (1968, Bab 7); Ross (2019, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung P(S_n = 50) dengan Φ(0) − Φ(0) = 0 tanpa memberi lebar batang ±0,5!</p>

  </details>

  <details>
  <summary><h3>D. Asal Usul Sejarah (Stirling dan Pendekatan Eksponensial)</h3></summary>

  <p><strong>Catatan:</strong> Memberi sekilas gambaran bagaimana Abraham de Moivre (1733) membuktikan hasil ini 75 tahun sebelum Gauss mempopulerkan kurva Normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran rumus Stirling n! ≈ √(2πn)(n/e)^n dalam pembuktian langsung Binomial → Normal.</p>

  <h4>Poin bahasan</h4>
  <p>Substitusi Stirling pada C(n, k) p^k (1−p)^{n−k}; perluasan Taylor logaritma di sekitar k = np.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hasil akhir menghasilkan konstanta √(2π) dan fungsi e^{−z²/2} secara eksak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau secara konseptual bagaimana pendekatan faktorial melahirkan densitas Normal sebelum teori MGF/CF ditemukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 100, rumus Stirling pada 100! menghasilkan rasio terhadap nilai eksak yang meleset kurang dari 0,09% saja! Latihan: sebutkan mengapa De Moivre awalnya hanya membuktikan kasus p = 0,5 sebelum diperluas Laplace ke sembarang p ∈ (0, 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengayaan historis singkat satu subbab.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman teori Binomial → Normal. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rumus Stirling hanya akurat untuk n ≥ 1.000.000 (untuk n = 10 saja sudah akurat ~99,2%!).</p>

  </details>

  <details>
  <summary><h3>E. Contoh Aplikasi: Menaksir Peluang Mayoritas dalam Pemungutan Suara</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan De Moivre-Laplace untuk menghitung peluang kandidat ber-dukungan sejati p = 0,52 memenangkan sampel n = 400 pemilih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(S_{400} > 200) memakai hampiran Normal tanpa koreksi dan mencatat artinya.</p>

  <h4>Poin bahasan</h4>
  <p>μ = 208, σ = √(400×0,52×0,48) = √99,84 ≈ 9,99.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (200 − 208) / 9,99 ≈ −0,80 ⇒ P(S_{400} > 200) ≈ Φ(0,80) ≈ 0,7881 (78,8%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung mean np dan SD; bakukan batas 200; baca peluang di kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski kandidat benar-benar unggul 52% di populasi, pada sampel kecil 400 pemilih ia masih punya peluang ~21% terlihat kalah! Latihan: hitung peluang tersebut jika ukuran sampel diperbesar menjadi n = 2.500 (μ = 1.300, σ ≈ 24,98 → Z = −2,00 → 97,7%).</p>

  <h4>Batas Cakupan</h4>
  <p>Menunjukkan kekuatan De Moivre-Laplace pada masalah pemilu nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 sebelum memperhalus ketepatan dengan koreksi kesinambungan Bab 6. Sumber: Ross (2019, Bab 5 &amp; 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sampel n = 400 hampir pasti memprediksi pemenang saat selisih dukungan hanya 52% vs. 48%.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Koreksi kesinambungan</h2></summary>

<p><em>Konteks bab:</em> Bab 6 (<em>Koreksi kesinambungan</em>) berfokus pada menerapkan koreksi kesinambungan ±0,5 pada peubah diskrit dan mengevaluasi akurasinya dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Mengapa Perlu Geseran ±0,5 Saat Menghampiri Diskrit dengan Kontinu?</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara visual menggunakan diagram batang: bilangan bulat k menempati selang kontinu [k − 0,5; k + 0,5].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami asal geometris koreksi kesinambungan (±0,5) agar seluruh luas batang k ikut dihitung atau dikeluarkan dengan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan batas diskrit k vs. batas kontinu k − 0,5 dan k + 0,5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu batang integer k diwakili oleh selang [k − 0,5; k + 0,5] selebar 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sketsa dua atau tiga batang di sekitar batas soal; lihat apakah batang tersebut berada di dalam wilayah yang diarsir atau di luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk P(X ≤ 50), seluruh batang 50 harus masuk → tarik batas kanan sampai 50,5 (P(X_cont ≤ 50,5)). Untuk P(X < 50) = P(X ≤ 49), batang 50 harus keluar → berhenti di 49,5! Latihan: tentukan batas kontinu untuk P(X ≥ 50) dan P(X > 50).</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus dipakai saat menghampiri peubah bernilai bilangan bulat (Binomial, Poisson) dengan Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan ketepatan seluruh hasil Bab 5. Sumber: Ross (2019, Bab 5); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan +0,5 secara buta untuk semua ketaksamaan tanpa memeriksa apakah '<' atau '≤'.</p>

  </details>

  <details>
  <summary><h3>B. Tabel Lima Aturan Koreksi Kesinambungan</h3></summary>

  <p><strong>Catatan:</strong> Menghimpun kelima kasus batas (≤, <, ≥, >, selang [a, b]) dalam satu kotak rujukan anti-salah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan geseran +0,5 atau −0,5 secara akurat untuk setiap bentuk ketaksamaan diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>P(X ≤ k) → ≤ k + 0,5; P(X < k) → ≤ k − 0,5; P(X ≥ k) → ≥ k − 0,5; P(X > k) → ≥ k + 0,5; P(a ≤ X ≤ b) → [a − 0,5; b + 0,5].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = k) → [k − 0,5; k + 0,5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah semua ketaksamaan ketat ('<' atau '>') ke bentuk inklusif ('≤' atau '≥') dulu, baru geser 0,5 keluar untuk menyertakan batas!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk P(45 ≤ S_{100} ≤ 55) pada 100 koin adil (μ = 50, σ = 5): ubah menjadi [44,5; 55,5] → Z ∈ [−1,1; +1,1] → Φ(1,1) − Φ(−1,1) = 0,7287 (eksak Binomial: 0,7287, meleset < 0,001!). Latihan: tuliskan batas kontinu untuk P(10 < X < 20).</p>

  <h4>Batas Cakupan</h4>
  <p>Kamus saku paling praktis untuk Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5C dan Bab 5E. Sumber: Ross (2019, Bab 5); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah P(10 < X < 20) menjadi [9,5; 20,5] alih-alih [10,5; 19,5].</p>

  </details>

  <details>
  <summary><h3>C. Mengukur Besar Peningkatan Akurasi dari Koreksi Kesinambungan</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan angka eksak Binomial, Normal tanpa koreksi, dan Normal dengan koreksi pada n = 20 dan n = 100.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa koreksi ±0,5 memangkas sebagian besar galat pada n kecil-sedang (seperti n = 20–100).</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan pada Binomial(100; 0,5): P(45 ≤ S ≤ 55) eksak = 0,7287; tanpa koreksi = 0,6827 (galat −4,6%!); dengan koreksi = 0,7287 (galat ~0,0%!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek koreksi ≈ 0,5 / σ, sehingga sangat signifikan saat σ kecil dan makin kecil saat n sangat besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih 0,5/σ untuk melihat seberapa besar koreksi mengubah skor Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada σ = 5 (n = 100 koin), geseran ±0,5 menggeser Z sebesar ±0,10 (mengubah peluang ~4,6 poin persentase!). Pada σ = 50 (n = 10.000 koin), geserannya hanya ±0,01 sehingga koreksi hampir tidak terasa lagi. Latihan: hitung besar geseran Z pada Binomial(25; 0,5) (σ = 2,5 → ±0,20!).</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan kapan koreksi wajib dipakai vs. opsional.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis ketepatan Bab 7. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan koreksi kesinambungan pada Binomial kecil seperti n = 20 sehingga jawaban meleset 5–8 poin persentase.</p>

  </details>

  <details>
  <summary><h3>D. Koreksi Kesinambungan pada Variabel Proporsi p̂ = S_n / n</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa jika kita bekerja dalam skala proporsi p̂, geseran ±0,5 untuk S_n berubah menjadi ±0,5 / n!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi koreksi kesinambungan dengan tepat saat soal ditulis dalam persentase proporsi.</p>

  <h4>Poin bahasan</h4>
  <p>Δp̂ = ±1 / (2n).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(p̂ ≤ k/n) = P(S_n ≤ k) ≈ P(S_cont ≤ k + 0,5) = P(p̂_cont ≤ k/n + 1/(2n)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lebih aman mengubah proporsi p̂ menjadi jumlah bulat S_n = n·p̂ dulu sebelum memasang koreksi ±0,5!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 100 koin, P(p̂ ≥ 0,60) = P(S_{100} ≥ 60) → batas kontinu 59,5 → p̂ ≥ 0,595 (geseran −0,005 = −1/200). Latihan: tuliskan koreksi pada skala proporsi untuk P(p̂ ≤ 0,40) saat n = 250.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencegah kekeliruan fatal menggeser proporsi sebesar ±0,5 (50 poin persentase!).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 3D dengan Bab 6A. Sumber: Ross (2019, Bab 5); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan 0,5 langsung dari proporsi 0,60 sehingga mendapat 0,10 alih-alih 0,595!</p>

  </details>

  <details>
  <summary><h3>E. Kapan Koreksi Kesinambungan Tidak Boleh Dipakai?</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa koreksi ±0,5 hanya untuk peubah diskrit bilangan bulat (jarak antar nilai = 1), bukan peubah kontinu!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan jumlah paket/orang (diskrit integer → pakai ±0,5) dari berat/waktu (kontinu → jangan pakai ±0,5).</p>

  <h4>Poin bahasan</h4>
  <p>Peubah diskrit berjarak langkah d → koreksi ±d/2; peubah kontinu → koreksi = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X_i ~ Eksponensial atau Uniform kontinu: TIDAK ADA koreksi kesinambungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa support S_n sebelum menggeser batas: jika berupa bilangan bulat pakai ±0,5, jika kontinu biarkan apa adanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada waktu layanan total S_{36} dari 36 pelanggan Exp(0,5) (Bab 4D), S_{36} bersifat kontinu sehingga P(S_{36} > 80) TIDAK digeser menjadi 80,5! Sebaliknya pada jumlah pelanggan terlambat (integer), wajib digeser. Latihan: sebutkan apakah kita memakai ±0,5 pada (a) jumlah cacat 50 kotak, (b) total massa 50 kotak.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 6 sebelum evaluasi ketepatan hampiran Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4–6 secara jernih. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan koreksi ±0,5 pada soal rata-rata berat atau tinggi badan yang sebenarnya kontinu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Ketepatan hampiran</h2></summary>

<p><em>Konteks bab:</em> Bab 7 (<em>Ketepatan hampiran</em>) berfokus pada menilai ketepatan hampiran melalui skewness awal, batas Berry-Esseen, dan risiko ekor dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Pengaruh Skewness Awal terhadap Kualitas CLT</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa distribusi awal yang simetris sangat cepat menjadi Normal sementara yang sangat menceng membutuhkan n jauh lebih besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan skewness jumlah γ₁(S_n) = γ₁(X₁) / √n dengan kecepatan konvergensi menuju lonceng.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat penurunan skewness: γ₁(S_n) = γ₁(X₁) / √n; kurtosis berlebih: γ₂_excess(S_n) = γ₂_excess(X₁) / n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>γ₁(S_n) = γ₁(X₁) / √n → 0 saat n → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung skewness distribusi asal; bagi dengan √n untuk memeriksa apakah kemencengan sisa sudah cukup kecil (|γ₁| ≤ 0,3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk Uniform(0, 1) (γ₁ = 0), sudah simetris sejak n = 1! Untuk Exp(1) (γ₁ = 2), pada n = 9 sisa skewness = 0,67 (masih miring), pada n = 100 turun menjadi 0,20 (sangat simetris). Latihan: hitung sisa skewness untuk Bernoulli(0,05) (γ₁ ≈ 4,13) pada n = 100 dan n = 400.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis praktis yang sangat lebih tajam dari aturan kasar n ≥ 30.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan momen Buku 07 Bab 10C ke ketepatan CLT. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua distribusi mencapai simetri yang sama cepatnya pada n = 30.</p>

  </details>

  <details>
  <summary><h3>B. Batas Galat Seragam Berry-Esseen (Sekilas)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan teorema indah yang mengkuantifikasi secara eksak kecepatan konvergensi CLT sebesar O(1/√n)!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan batas atas galat CDF sup_x |F_{Z_n}(x) − Φ(x)| ≤ C · ρ / (σ³ √n).</p>

  <h4>Poin bahasan</h4>
  <p>Momen mutlak ketiga ρ = E[|X₁ − μ|³]; konstanta universal C < 0,48 (Shevtsova ≈ 0,4748); laju 1/√n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sup_x |F_{Z_n}(x) − Φ(x)| ≤ 0,4748 · E[|X₁ − μ|³] / (σ³ √n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati dua hal dari rumus: (1) galat meluruh sebagai 1/√n (4× data → setengah galat); (2) ekor berat (ρ/σ³ besar) memperbesar galat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk koin adil (X ∈ {−1, +1}, ρ = 1, σ = 1), pada n = 100 batas Berry-Esseen menjamin selisih CDF terhadap Normal paling besar 0,4748/10 ≈ 0,0475 di seluruh garis real! Latihan: hitung batas Berry-Esseen untuk koin adil pada n = 400 (≈ 0,0237).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan kuantitatif tanpa pembuktian Berry-Esseen.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan jarak Kolmogorov Buku 18 Bab 16A dengan CLT. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira galat CLT meluruh secepat 1/n (padahal laju umumnya 1/√n).</p>

  </details>

  <details>
  <summary><h3>C. Mengapa CLT Lebih Akurat di Tengah daripada di Ekor?</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa untuk n = 30, peluang di dalam [−2, 2] biasanya sudah sangat akurat, tetapi peluang di ekor Z > 4 bisa meleset jauh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan keakuratan galat mutlak (terjamin Berry-Esseen) dari galat relatif pada kejadian sangat langka.</p>

  <h4>Poin bahasan</h4>
  <p>Galat mutlak 0,005 tampak kecil untuk peluang 0,50 (relatif 1%) namun fatal untuk peluang 0,001 (relatif 500%!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Waspadai pemakaian CLT untuk kejadian |Z| > 3 pada n kecil-sedang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah target Z berada di zona tengah (|Z| ≤ 2,5) atau zona ekor jauh (|Z| > 3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Binomial(100; 0,5), di dekat tengah galat relatif hampir 0%, sedangkan di x = 100 (Z = +10) Normal memberi peluang 10⁻²³ padahal Binomial eksak 2⁻¹⁰⁰ ≈ 10⁻³⁰! Latihan: jelaskan mengapa batas atas 6-sigma tidak aman dihitung dari CLT untuk data menceng.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan penting manajemen risiko ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Menggemakan peringatan Buku 18 Bab 17C. Sumber: Durrett (2019, Bab 3); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan P(Z > 4) dari CLT akurat secara relatif pada n = 30.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Eksak vs. CLT pada Jumlah Dadu</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan angka konkret pada jumlah n = 2 dan n = 5 dadu adil untuk memperlihatkan seberapa cepat konvergensi bekerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan peluang eksak vs. Normal pada dadu yang simetris.</p>

  <h4>Poin bahasan</h4>
  <p>Distribusi simetris memiliki γ₁ = 0 sehingga konvergensi jauh lebih cepat (O(1/n) tanpa koreksi skewness!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n = 2 dadu (μ = 7, σ² = 35/6 ≈ 5,833): P(6 ≤ S_2 ≤ 8) eksak = 16/36 ≈ 0,4444; Normal (cc 5,5–8,5) = 0,4648 (meleset 0,02 saja!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati bahwa bahkan untuk n = 2 saja, distribusi simetris sudah cukup dekat dengan lonceng!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada n = 5 dadu (μ = 17,5, SD ≈ 3,82), selisih peluang antara eksak dan Normal dengan koreksi kesinambungan sudah turun di bawah 0,005. Latihan: hitung hampiran Normal P(15 ≤ S_5 ≤ 20) dengan koreksi 14,5–20,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti numerik bahwa aturan 'n ≥ 30' tidak mutlak untuk distribusi simetris.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7A dengan contoh nyata. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak memakai CLT untuk n = 10 dadu dengan alasan 'belum mencapai 30' padahal dadu sangat simetris.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Panduan Praktis Kelayakan n</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 7 dengan tiga patokan cepat menilai apakah n sudah cukup untuk CLT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan kebutuhan n menurut simetri distribusi asal: simetris (n ≥ 10), agak menceng (n ≥ 30), sangat menceng (n ≥ 100+).</p>

  <h4>Poin bahasan</h4>
  <p>Patokan heuristik praktis (bukan hukum kaku).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek tambahan khusus Binomial: np ≥ 10 dan n(1−p) ≥ 10.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan patokan ini bersama pemeriksaan skewness sisa γ₁/√n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk Bernoulli(0,02), patokan np ≥ 10 memaksa n ≥ 500 — jauh di atas 30! Latihan: tentukan kisaran n minimum layak CLT untuk (a) Uniform, (b) Eksponensial, (c) Bernoulli(0,05).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7 sebelum bahasan pengaruh ukuran contoh Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar bagi Bab 8 dan Bab 17. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan n = 30 secara membabi buta pada semua tipe distribusi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pengaruh ukuran contoh</h2></summary>

<p><em>Konteks bab:</em> Bab 8 (<em>Pengaruh ukuran contoh</em>) berfokus pada menganalisis efek ganda ukuran sampel n pada bentuk dan lebar rata-rata maupun jumlah dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Dua Efek Simultan Saat n Memesar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara tajam dua hal berbeda yang terjadi ketika n naik: bentuk kurva X̄_n makin Normal DAN lebarnya makin sempit!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak perubahan distribusi X̄_n = (X₁ + ... + X_n)/n pada n = 10, 40, dan 160.</p>

  <h4>Poin bahasan</h4>
  <p>Efek 1 (CLT): bentuk mendekati lonceng simetris. Efek 2 (LLN): SE = σ/√n menyusut menjadi separuh tiap 4× data.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X̄_n ≈ N(μ, σ² / n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurva densitas X̄_n pada tiga nilai n dalam satu sumbu yang sama: puncak makin tinggi dan ramping di sekitar μ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk μ = 100, σ = 16: n = 16 memberi SD = 4 (95% di [92; 108]); n = 64 memberi SD = 2 (95% di [96; 104]); n = 256 memberi SD = 1 (95% di [98; 102]). Latihan: hitung rentang 95% untuk n = 1.024.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi sangat efektif untuk menyatukan LLN dan CLT.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Buku 19 Bab 9A ke dalam bentuk lonceng Normal. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lebar kurva S_n (jumlah total) ikut menyempit saat n membesar (justru melebar sebesar σ√n!).</p>

  </details>

  <details>
  <summary><h3>B. Perilaku Berlawanan: Rata-rata Menyempit, Jumlah Melebar</h3></summary>

  <p><strong>Catatan:</strong> Menyandingkan grafik X̄_n (makin ramping) vs. S_n (makin lebar) untuk mengunci perbedaan keduanya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio lebar 95% untuk X̄_n dan S_n saat n dinaikkan 4× lipat.</p>

  <h4>Poin bahasan</h4>
  <p>Lebar X̄_n ∝ 1/√n (turun separuh); lebar S_n ∝ √n (naik 2× lipat!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat n dikalikan 4: SD(X̄_n) dibagi 2, sedangkan SD(S_n) dikali 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa sumbu horizontal grafik apakah menampilkan rata-rata atau total jumlah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk μ = 10, σ = 4: dari n = 25 ke n = 100, SD rata-rata turun dari 0,8 menjadi 0,4, sedangkan SD jumlah total naik dari 20 menjadi 40! Latihan: hitung keduanya saat n naik lagi ke 400.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencegah kebingungan skala yang sering muncul pada soal cerita gudang dan listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 1C dan Buku 19 Bab 12B. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan ukuran batch dari 25 ke 100 kotak membuat ketidakpastian total berat pengiriman menjadi lebih kecil.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Peluang Relatif Rata-rata Tetap Mengerucut?</h3></summary>

  <p><strong>Catatan:</strong> Menghitung bagaimana P(|X̄_n − μ| ≤ 0,5) meningkat mendekati 100% saat n naik dari 16 ke 64 ke 256.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengamati skor Z = ε√n/σ yang terus membesar menuju +∞ sehingga Φ(Z) → 1.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk ε tetap: Z_n = ε√n / σ → +∞.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(|X̄_n − μ| ≤ ε) ≈ 2Φ(ε√n / σ) − 1 → 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai Z pada tiap ukuran sampel n lalu baca persentase cakupan pita tetap [μ − ε, μ + ε].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk σ = 2 dan ε = 0,5: pada n = 16, Z = 1,0 (68,3%); pada n = 64, Z = 2,0 (95,5%); pada n = 144, Z = 3,0 (99,7%). Latihan: hitung cakupan pita yang sama pada n = 36 (Z = 1,5 → 86,6%).</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan secara visual konvergensi CLT menuju LLN.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan Bab 13 dan Bab 16. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai Z untuk pita tetap selalu konstan saat n diperbesar.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir Ukuran Sampel n untuk Target Peluang Tertentu</h3></summary>

  <p><strong>Catatan:</strong> Membalik rumus CLT untuk memecahkan n dari target P(|X̄_n − μ| ≤ ε) ≥ 1 − α.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung n = ⌈(z_{α/2} σ / ε)²⌉ secara tepat dan membandingkannya dengan rumus Chebyshev.</p>

  <h4>Poin bahasan</h4>
  <p>z_{0,025} = 1,96 (95%); z_{0,005} = 2,576 (99%); z_{0,05} = 1,645 (90%).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n_CLT = ⌈ (z_{α/2} · σ / ε)² ⌉.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih z_{α/2} sesuai tingkat keyakinan dua sisi; kalikan σ; bagi ε; kuadratkan; bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk σ = 12, ε = 3, dan keyakinan 95% (z = 1,96): n = (1,96 × 12 / 3)² = 7,84² = 61,47 → 62 sampel! Latihan: hitung n untuk keyakinan 99% (z = 2,576 → 107 sampel).</p>

  <h4>Batas Cakupan</h4>
  <p>Salah satu rumus terpakai paling luas di seluruh statistika terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan Buku 19 Bab 16A. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membulatkan ke atas (menjawab 61 padahal baru tercapai 94,9% keyakinan).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pengaruh n pada Empat Besaran Utama</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 8 dengan tabel ringkas laju perubahan E[X̄_n], SD(X̄_n), E[S_n], SD(S_n), dan γ₁(S_n).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca perilaku kelima besaran secara serentak saat n diperbesar.</p>

  <h4>Poin bahasan</h4>
  <p>E[X̄_n] tetap; SD(X̄_n) ∝ 1/√n; E[S_n] ∝ n; SD(S_n) ∝ √n; γ₁(S_n) ∝ 1/√n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua lima laju skala ini menjadi inti analisis sistem acak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tabel ini untuk memastikan tidak ada faktor √n atau n yang tertukar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila n naik 9× lipat, SE rata-rata turun ke 1/3, SD total naik 3×, dan skewness sisa turun ke 1/3. Latihan: sebutkan dampak kenaikan n 16× lipat terhadap kelima besaran tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 sebelum hampiran khusus Poisson Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 9–10. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar laju SD(S_n) (√n) dengan laju E[S_n] (n).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Hampiran untuk sebaran Poisson</h2></summary>

<p><em>Konteks bab:</em> Bab 9 (<em>Hampiran untuk sebaran Poisson</em>) berfokus pada memperluas CLT ke hampiran Normal untuk sebaran Poisson(λ) dan segitiga Binomial–Poisson–Normal dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Poisson(λ) sebagai Jumlah Banyak Poisson Kecil</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan alasan indah mengapa CLT juga berlaku bagi distribusi Poisson(λ) saat λ membesar!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan X ~ Poisson(λ) menjadi jumlah n variabel Poisson(λ/n) independen dan menerapkan CLT.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat aditif Poisson: jika Y_i ~ Poisson(1) i.i.d., maka Y₁ + ... + Y_n ~ Poisson(n).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat λ → ∞: (X_λ − λ) / √λ →^d N(0, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan mean = λ dan SD = √λ pada prosedur pembakuan CLT beserta koreksi kesinambungan ±0,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah kendaraan lewat tol per jam adalah X ~ Poisson(100) (μ = 100, σ = √100 = 10). Peluang lewat ≥ 115 kendaraan (cc: 114,5): Z = (114,5 − 100)/10 = +1,45 ⇒ P ≈ 1 − Φ(1,45) = 0,0735 (7,35%). Latihan: hitung peluang lewat ≤ 85 kendaraan (cc: 85,5 → Z = −1,45 → 7,35%).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup celah antara Poisson (Buku 18 Bab 10E) dan CLT.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 18 Bab 10E langsung ke aplikasi. Sumber: Ross (2019, Bab 4 &amp; 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan SD = λ alih-alih SD = √λ saat membakukan Poisson.</p>

  </details>

  <details>
  <summary><h3>B. Syarat Praktis Validitas Hampiran Poisson → Normal</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan batas λ yang membuat kurva Poisson cukup simetris dan aman dihampiri Normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah λ ≥ 15–20 (sebagian buku ≥ 10) dan melihat nilai skewness 1/√λ.</p>

  <h4>Poin bahasan</h4>
  <p>Skewness Poisson = 1/√λ; pada λ = 25, skewness = 0,20.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika λ ≥ 20, hampiran Normal dengan koreksi kesinambungan sangat akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa λ sebelum menghampiri; bila λ < 10 (misal λ = 2), hitung eksak langsung dari rumus Poisson.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada λ = 4, P(X = 0) eksak adalah e^{−4} ≈ 0,0183 sedangkan Normal (cc ≤ 0,5) memberi Φ(−1,75) ≈ 0,0401 (meleset >2× lipat!). Pada λ = 25, akurasi sudah sangat baik. Latihan: hitung skewness sisa untuk λ = 16 (0,25) dan λ = 100 (0,10).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan keputusan praktis seperti halnya np ≥ 10 pada Binomial.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar perbandingan Poisson vs. Normal di Bab 15–16. Sumber: Blitzstein &amp; Hwang (2019, Bab 4 &amp; 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap parameter λ > 5 sudah aman dihampiri Normal di bagian ekor kiri.</p>

  </details>

  <details>
  <summary><h3>C. Koreksi Kesinambungan pada Poisson</h3></summary>

  <p><strong>Catatan:</strong> Memastikan pembaca tetap menerapkan ±0,5 saat menghampiri Poisson (bilangan bulat) dengan Normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(X ≤ k), P(X ≥ k), dan P(X = k) untuk Poisson(λ) menggunakan tabel koreksi Bab 6B.</p>

  <h4>Poin bahasan</h4>
  <p>P(X = k) ≈ Φ((k + 0,5 − λ)/√λ) − Φ((k − 0,5 − λ)/√λ).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk λ = 36 (SD = 6), P(X = 36) ≈ Φ(0,5/6) − Φ(−0,5/6) ≈ 2Φ(0,0833) − 1 ≈ 0,0664.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu terapkan geseran ±0,5 karena Poisson bernilai bilangan bulat {0, 1, 2, ...}.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada λ = 36, peluang tepat 36 adalah e^{−36} 36^{36}/36! ≈ 0,0664 — tepat sama dengan hampiran Normal berkoreksi! Latihan: hitung hampiran P(30 ≤ X ≤ 42) untuk Poisson(36) memakai koreksi 29,5 dan 42,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Menerapkan Bab 6B ke distribusi Poisson.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6 dan Bab 9 secara konsisten. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan koreksi kesinambungan saat menghitung P(X = k) pada Poisson.</p>

  </details>

  <details>
  <summary><h3>D. Menjumlahkan Banyak Variabel Poisson dalam Jangka Panjang</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa jumlah harian dari toko yang berfluktuasi Poisson(4) selama 30 hari menjadi Poisson(120) ≈ N(120; 120).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang total kejadian selama periode panjang T hari.</p>

  <h4>Poin bahasan</h4>
  <p>Total = Poisson(λ·T); μ = λT; σ = √(λT).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(total ≥ k) ≈ 1 − Φ((k − 0,5 − λT) / √(λT)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan laju harian λ dengan durasi T terlebih dahulu untuk mendapatkan parameter gabungan Λ = λT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pusat layanan menerima rata-rata λ = 4 panggilan/jam. Selama 16 jam kerja, totalnya Poisson(64) (μ = 64, SD = 8). Peluang menerima > 80 panggilan (cc: 80,5) adalah 1 − Φ(16,5/8) = 1 − Φ(2,06) ≈ 0,0197 (~2%). Latihan: hitung peluang menerima antara 56 dan 72 panggilan.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi operasional yang sering ditemui pada staf layanan dan antrean.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju kajian kasus antrean gudang Bab 18. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan 16 SD harian (16 × 2 = 32) alih-alih √(16 × 4) = 8.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Segitiga Hampiran: Binomial–Poisson–Normal</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan peta lengkap kapan berpindah di antara ketiga distribusi paling populer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih dengan tepat antara Binomial (eksak), Poisson (n besar, p kecil), dan Normal (np &amp; n(1−p) ≥ 10 atau λ ≥ 20).</p>

  <h4>Poin bahasan</h4>
  <p>Segitiga hampiran klasik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Binomial(n, p) → Poisson(np) saat p kecil; keduanya → Normal saat mean &amp; varian besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa parameter n, p, dan λ sebelum memutuskan metode hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Binomial(1.000; 0,003) → Poisson(3) (bukan Normal!). Binomial(1.000; 0,03) → Poisson(30) atau Normal(30; 29,1) (keduanya akurat!). Latihan: pilih metode paling tepat untuk Binomial(500; 0,40) dan Binomial(500; 0,004).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 sebelum perluasan ke peubah tak sejenis Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Buku 18 Bab 10A dengan Buku 20 Bab 5 dan Bab 9. Sumber: Ross (2019, Bab 4, 5 &amp; 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Poisson hanya boleh dihampiri Binomial, padahal arah standarnya adalah Binomial → Poisson → Normal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Jumlah peubah tak sejenis</h2></summary>

<p><em>Konteks bab:</em> Bab 10 (<em>Jumlah peubah tak sejenis</em>) berfokus pada mengenalkan CLT untuk peubah tak identik melalui syarat Lindeberg-Feller dan Lyapunov dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Gagasan CLT untuk Peubah Independen Tak Identik</h3></summary>

  <p><strong>Catatan:</strong> Memperluas CLT ke situasi nyata di mana kita menjumlahkan barang, komponen, atau biaya yang distribusinya tidak persis sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami syarat konseptual agar jumlah X₁ + X₂ + ... + X_n yang berbeda distribusi tetap mendekati Normal.</p>

  <h4>Poin bahasan</h4>
  <p>Mean total M_n = Σ μ_i; varian total V_n = Σ σ_i²; ide 'tidak ada satu suku pun yang mendominasi'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z_n = (S_n − M_n) / √V_n →^d N(0, 1) (jika syarat dominasi terpenuhi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung mean total M_n dan varian total V_n; periksa apakah ada satu σ_k² yang terlalu raksasa dibanding total V_n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menjumlahkan berat 100 baut kecil (σ = 1 g) dan 1 mesin berat (σ = 500 g) TIDAK menjadi Normal karena varian mesin (250.000) mendominasi 99,96% total varian! Sebaliknya bila tidak ada satu komponen pun yang dominan, hasilnya tetap Normal. Latihan: cek apakah jumlah 50 barang ber-SD [1..2] didominasi oleh satu barang saja.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual tanpa bukti teknis ruang Hilbert.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat i.i.d. Bab 2A. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira CLT selalu gagal begitu dua suku berbeda distribusi (misal gabungan 50 Normal dan 50 Eksponensial tetap menuju Normal!).</p>

  </details>

  <details>
  <summary><h3>B. Syarat Lindeberg (Tanpa Pembuktian Teknis)</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan secara intuitif aturan emas Lindeberg-Feller: porsi varian terbesar max_i σ_i² / V_n harus menyusut ke 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan kondisi Feller max_{1≤i≤n} (σ_i² / V_n) → 0 sebagai ukuran ketidakdominanan.</p>

  <h4>Poin bahasan</h4>
  <p>Syarat Feller sebagai bagian intuitif dari syarat Lindeberg-Feller.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>max_{1 ≤ i ≤ n} σ_i² / Σ_{j=1}^n σ_j² → 0 saat n → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan varian terbesar di dalam penjumlahan terhadap jumlah seluruh varian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika X_i independen ber-varian 1 untuk i = 1..99 dan X_100 ber-varian 4, rasio terbesarnya 4/103 ≈ 3,9% (cukup kecil). Namun jika X_100 ber-varian 1.000, rasio terbesarnya 1.000/1.099 ≈ 91% (mendominasi penuh → bukan lagi CLT!). Latihan: hitung rasio terbesar untuk 100 komponen dengan varian σ_i² = i (max 100 / 5050 ≈ 2,0%).</p>

  <h4>Batas Cakupan</h4>
  <p>Pernyataan intuitif syarat perlu Feller; bukti penuh tingkat pascasarjana.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tajam batas praktis Bab 10A. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio menggunakan simpangan baku σ alih-alih varian σ².</p>

  </details>

  <details>
  <summary><h3>C. Kondisi Lyapunov (Versi Lebih Mudah Diuji)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan syarat cukup Lyapunov berbasis rasio momen mutlak ketiga yang sering dipakai dalam analisis lanjutan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali bentuk rasio Σ E[|X_i − μ_i|^{2+δ}] / V_n^{1+δ/2} → 0 (biasanya δ = 1).</p>

  <h4>Poin bahasan</h4>
  <p>Rasio momen ketiga terhadap V_n^{3/2}; hubungan Lyapunov ⇒ Lindeberg.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika Σ E[|X_i − μ_i|³] / (Σ σ_i²)^{3/2} → 0, maka CLT berlaku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk peubah ber-momen ketiga terbatas seragam, tunjukkan pembilang ~ n sedangkan penyebut ~ n^{3/2} sehingga rasio ~ n^{−1/2} → 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n peubah Bernoulli(p_i) bebas dengan p_i ∈ [0,1; 0,9], tiap σ_i² ≥ 0,09 sehingga V_n ≥ 0,09n dan momen ketiga ≤ 1. Rasio Lyapunov ≤ n / (0,09n)^{3/2} → 0! Jadi jumlah Bernoulli tak identik (Poisson-Binomial) tetap menuju Normal. Latihan: cek rasio tersebut saat p_i = 1/i² (V_n terbatas → gagal CLT!).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengayaan tingkat menengah satu subbab.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman Bab 10B. Sumber: Durrett (2019, Bab 3); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira syarat Lyapunov diperlukan untuk semua kasus (ia hanya syarat cukup!).</p>

  </details>

  <details>
  <summary><h3>D. Contoh Aplikasi: Jumlah Dua Kategori Beban Berbeda</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan cara menghitung peluang total ketika 40 pesanan datang dari pelanggan tipe A dan 60 pesanan dari tipe B.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung M_tot = n_A μ_A + n_B μ_B dan V_tot = n_A σ_A² + n_B σ_B² lalu membakukan ke Normal.</p>

  <h4>Poin bahasan</h4>
  <p>Penjumlahan dua kelompok independen berbeda parameter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S_tot ≈ N(n_A μ_A + n_B μ_B, n_A σ_A² + n_B σ_B²).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan mean kedua kelompok; jumlahkan varian kedua kelompok; tarik akar varian total untuk SD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pesanan tipe A (40 unit, μ = 5 kg, σ = 1 kg) dan tipe B (60 unit, μ = 10 kg, σ = 2 kg) memberi M_tot = 200 + 600 = 800 kg dan V_tot = 40(1) + 60(4) = 280 (SD ≈ 16,73 kg). Peluang total > 830 kg: Z = 30/16,73 ≈ 1,79 → ≈ 3,67%! Latihan: hitung ulang bila tipe B hanya 30 unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi industri yang sangat sering muncul.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 08 Bab 10C dengan CLT. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan dua SD kelompok alih-alih menjumlahkan variannya.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Kapan CLT Tak Sejenis Tetap Aman</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 10 dengan cek sederhana sebelum menggabungkan peubah tak identik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa independensi, eksistensi varian, dan rasio varian terbesar terhadap total varian.</p>

  <h4>Poin bahasan</h4>
  <p>Cek dominasi: bila max σ_i² / V_n < 0,05, hampiran Normal umumnya sudah baik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga syarat praktis: bebas, bervarian hingga, tak ada satu suku dominan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar cek tiga item tersebut untuk setiap jumlah campuran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menggabungkan 1 komponen berat (σ = 100 kg) dengan 50 komponen ringan (σ = 1 kg), rasio dominasi 99,5% — langsung hentikan pemakaian CLT! Latihan: hitung rasio dominasi untuk 20 barang ber-σ = 5 dan 1 barang ber-σ = 10 (100/600 ≈ 16,7%, cukup besar!).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10 sebelum tabel nilai Normal baku Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 11–12. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pemeriksaan dominasi satu suku saat mencampur dua kelas barang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel nilai normal baku</h2></summary>

<p><em>Konteks bab:</em> Bab 11 (<em>Tabel nilai normal baku</em>) berfokus pada merangkum tabel mini Φ(z), kuantil kritis z_α, peluang ekor jauh, dan daftar periksa dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Nilai Kunci Φ(z) untuk z = 0 sampai z = 3</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan tabel mini nilai CDF Normal baku paling sering dipakai sehingga pembaca tidak perlu selalu bergantung pada kalkulator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca nilai Φ(z) dengan tepat dan menghitung komplemen 1 − Φ(z).</p>

  <h4>Poin bahasan</h4>
  <p>z = 0,0 (0,5000); 0,5 (0,6915); 1,0 (0,8413); 1,5 (0,9332); 2,0 (0,9772); 2,5 (0,9938); 3,0 (0,9987).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Φ(z) = P(Z ≤ z) = 1 − Φ(−z).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk z di antara dua entri, gunakan interpolasi linier sederhana sebagai taksiran awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk menaksir Φ(1,25) antara Φ(1,0) = 0,8413 dan Φ(1,5) = 0,9332, titik tengahnya 0,8873 (nilai eksak 0,8944 — meleset tipis 0,007). Latihan: hitung P(Z > 2,0) dan P(−1,5 ≤ Z ≤ 1,5) memakai tabel mini di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Rujukan saku untuk seluruh latihan Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur Bab 4A–4B. Sumber: Ross (2019, Bab 5 &amp; 8); Blitzstein &amp; Hwang (2019, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selisih Φ(1,5) − Φ(1,0) sama dengan Φ(2,0) − Φ(1,5) (kurva melengkung, bukan garis lurus!).</p>

  </details>

  <details>
  <summary><h3>B. Tabel Kuantil Kritis z_α untuk Desain dan Pengujian</h3></summary>

  <p><strong>Catatan:</strong> Menghimpun angka-angka z sakral yang wajib dikuasai di luar kepala untuk batas 10%, 5%, 1%, dan 0,1%.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kuantil satu sisi z_α dari kuantil dua sisi z_{α/2}.</p>

  <h4>Poin bahasan</h4>
  <p>Satu sisi: 90% (1,282), 95% (1,645), 99% (2,326). Dua sisi: 90% (1,645), 95% (1,960), 99% (2,576).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(Z ≤ z_α) = 1 − α; P(|Z| ≤ z_{α/2}) = 1 − α.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terlebih dahulu apakah soal menanyakan 'ekor atas saja' (satu sisi) atau 'di dalam ±ε' (dua sisi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk merancang kapasitas maksimum gudang agar peluang penuh ≤ 5% (satu sisi!), pakai z = 1,645; untuk margin galat survei ±ε pada keyakinan 95% (dua sisi!), pakai z = 1,960. Latihan: sebutkan nilai z yang tepat untuk batas atas 1% satu sisi (2,326) dan batas dua sisi 99% (2,576).</p>

  <h4>Batas Cakupan</h4>
  <p>Kamus wajib untuk Bab 16–18 dan cabang Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan Bab 3C dan Bab 8D. Sumber: Blitzstein &amp; Hwang (2019, Bab 5 &amp; 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar memakai 1,96 untuk batas satu sisi 5% atau 1,645 untuk selang kepercayaan 95%.</p>

  </details>

  <details>
  <summary><h3>C. Membaca Nilai Ekor Sangat Kecil (z = 3,5 sampai 5)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan betapa cepatnya ekor kurva Normal meluruh mendekati nol di luar 3 simpangan baku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami orde besar 10⁻⁴ hingga 10⁻⁷ pada z = 3,5; 4,0; 4,5; dan 5,0.</p>

  <h4>Poin bahasan</h4>
  <p>P(Z > 3,0) ≈ 0,00135; P(Z > 3,5) ≈ 0,000233; P(Z > 4,0) ≈ 3,17×10⁻⁵; P(Z > 5,0) ≈ 2,87×10⁻⁷.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hampiran ekor Mills: P(Z > z) ≈ φ(z) / z untuk z besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hampiran ini sebagai cek urutan besar saat nilai z melampaui tabel cetak standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lonjakan z dari 3,0 ke 4,0 tidak sekadar mengurangi peluang setengahnya, tetapi memangkasnya lebih dari 40× lipat (dari 1/740 menjadi 1/31.500)! Latihan: hitung perbandingan peluang ekor P(Z > 2,0) vs. P(Z > 3,0) (≈ 17× lipat).</p>

  <h4>Batas Cakupan</h4>
  <p>Menyiapkan apresiasi batas ekstrem di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali peringatan ekor Bab 7C. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan Z = 3 dan Z = 4 kecil karena hanya berbeda 1 satuan.</p>

  </details>

  <details>
  <summary><h3>D. Aturan 68–95–99,7 sebagai Cek Mental Tanpa Tabel</h3></summary>

  <p><strong>Catatan:</strong> Membantu pembaca memperkirakan peluang selang di kepala dalam 2 detik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung proporsi kasar di antara −1, +1, −2, +2, −3, dan +3.</p>

  <h4>Poin bahasan</h4>
  <p>±1 SD: 68,27%; ±2 SD: 95,45%; ±3 SD: 99,73%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(1 < Z < 2) ≈ (95,45% − 68,27%)/2 ≈ 13,59%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah kurva menjadi potongan simetris untuk membaca peluang selang seperti [0, 1] (34,1%) atau [1, 2] (13,6%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah rata-rata sampel ber-mean 100 dan SE 5, maka langsung terbaca ~68% sampel jatuh di [95; 105], ~95% di [90; 110], dan ~13,6% di [105; 110]! Latihan: taksir peluang jatuh di [85; 95] tanpa melihat tabel (13,6% + 2,1% ≈ 15,7%).</p>

  <h4>Batas Cakupan</h4>
  <p>Alat verifikasi cepat anti salah hitung.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 4E. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selang [100; 105] memuat 68% peluang (padahal separuhnya, yaitu 34,1%!).</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Pembacaan Tabel Normal</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 11 dengan 3 cek sederhana sebelum menyalin nilai dari tabel Z.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan arah ekor (kiri vs. kanan), ketepatan tanda z, dan konsistensi dengan sketsa kurva.</p>

  <h4>Poin bahasan</h4>
  <p>Cek 1: apakah tabel menyajikan P(Z ≤ z) atau P(0 ≤ Z ≤ z)? Cek 2: apakah batas di kiri/kanan mean? Cek 3: apakah koreksi ±0,5 sudah dipasang (jika diskrit)?</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan selalu terhadap Φ(0) = 0,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dulu z = 0 pada tabel yang dipakai untuk mengetahui formatnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tabel menunjukkan nilai 0,0000 pada z = 0, berarti tabel tersebut adalah format P(0 ≤ Z ≤ z) — tambahkan 0,5 untuk memperoleh Φ(z). Latihan: ubah nilai 0,4772 pada tabel format [0, z] menjadi nilai P(Z ≤ 2,0) (0,9772).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 sebelum daftar kesalahan umum Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan mekanis pembacaan tabel di Bab 13–14. Sumber: Ross (2019, Bab 5); Blitzstein &amp; Hwang (2019, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan nilai P(0 ≤ Z ≤ z) dan P(Z ≤ z) dari dua buku berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum teorema batas pusat</h2></summary>

<p><em>Konteks bab:</em> Bab 12 (<em>Kesalahan umum teorema batas pusat</em>) berfokus pada mencegah kesalahan klasik CLT seperti salah pembagi √n, lupa koreksi, dan distribusi tanpa varian dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Tertukar Pembagi σ/√n (Rata-rata) dan σ√n (Jumlah Total)</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kekeliruan nomor satu dalam perhitungan CLT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan penyebut Z selalu tepat sesuai apakah variabel yang dibakukan adalah X̄_n atau S_n.</p>

  <h4>Poin bahasan</h4>
  <p>X̄_n memakai σ/√n; S_n memakai σ√n; X_i tunggal memakai σ.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z(X̄_n) = (X̄_n − μ)/(σ/√n); Z(S_n) = (S_n − nμ)/(σ√n).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek satuan dan besaran pembilang: jika x̄ = 52 dan μ = 50, penyebutnya harus kecil (SE = σ/√n); jika s = 3.328 dan nμ = 3.200, penyebutnya harus besar (σ√n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kesalahan membagi (52 − 50) dengan σ√n = 64 menghasilkan Z = 0,03 (terlalu kecil!), sedangkan yang benar adalah dibagi SE = 1 sehingga Z = 2,0. Latihan: identifikasi mana yang benar saat menghitung peluang total beban 100 rumah > 1.280 kWh.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan langsung bagi latihan Bab 13–15.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 1C dan Bab 3A–3B. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi selisih rata-rata sampel dengan simpangan baku populasi σ tanpa akar n.</p>

  </details>

  <details>
  <summary><h3>B. Lupa Koreksi Kesinambungan pada Binomial dan Poisson</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan kembali efek nyata geseran ±0,5 saat n masih kecil-sedang (seperti n = 20–100).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kapan koreksi ±0,5 wajib dipasang vs. kapan tidak relevan.</p>

  <h4>Poin bahasan</h4>
  <p>Diskrit integer → wajib ±0,5; kontinu → jangan dipasang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Binomial(25; 0,5), lupa koreksi bisa meleset 5–8 poin persentase.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah dulu semua ketaksamaan '<' dan '>' menjadi '≤' dan '≥' sebelum menggeser keluar 0,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada P(S_{100} = 50), tanpa koreksi memberi 0 (salah mutlak!), dengan koreksi [49,5; 50,5] memberi 0,0797 (hampir tepat eksak 0,0796!). Latihan: tuliskan koreksi tepat untuk P(S_{50} < 20).</p>

  <h4>Batas Cakupan</h4>
  <p>Menguatkan Bab 6B.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan di Bab 14. Sumber: Ross (2019, Bab 5); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser ke arah yang salah (menulis P(X ≤ 50) ≈ P(X_cont ≤ 49,5)).</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan CLT pada Distribusi Tanpa Varian Berhingga</h3></summary>

  <p><strong>Catatan:</strong> Memperingatkan bahaya menerapkan CLT standar pada Cauchy atau Pareto dengan α ≤ 2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengecek syarat 0 < σ² < ∞ sebelum menghitung Z.</p>

  <h4>Poin bahasan</h4>
  <p>Cauchy(0, 1) dan t_2 gagal memenuhi CLT standar.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat mutlak CLT klasik: σ² = Var(X₁) ∈ (0, ∞).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu verifikasi bahwa distribusi asal memiliki varian berhingga sebelum mempercayai lonceng Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rata-rata 1.000 data Cauchy tetap berdistribusi Cauchy (bukan Normal!). Latihan: periksa apakah CLT berlaku untuk Pareto α = 1,8 (tidak, σ² = ∞).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengacu kembali ke Bab 2A dan Buku 19 Bab 6–7.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas LLN dan CLT. Sumber: Durrett (2019, Bab 3); Grimmett &amp; Stirzaker (2020, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sampel n = 10.000 membuat distribusi apa pun tanpa terkecuali berubah menjadi Normal.</p>

  </details>

  <details>
  <summary><h3>D. Mengira CLT Berlaku untuk Sampel yang Tidak Bebas</h3></summary>

  <p><strong>Catatan:</strong> Menyoroti kegagalan rumus SE = σ/√n saat pengamatan memiliki korelasi positif (misal data deret waktu atau satu kluster).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa ketergantungan meremehkan lebar SE sebenarnya.</p>

  <h4>Poin bahasan</h4>
  <p>Jika ρ > 0 antar pengamatan, Var(S_n) > nσ² sehingga skor Z yang dihitung tampak terlalu ekstrem!</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus σ√n hanya sah jika Cov(X_i, X_j) = 0 (i ≠ j).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit desain pengambilan data: apakah dua sampel diambil berurutan dari kondisi sama atau benar-benar independen?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 100 bacaan suhu diambil tiap 1 detik dari satu ruangan hampir identik (sangat berkorelasi); membagi σ dengan √100 = 10 sangat melebih-lebihkan ketelitian! Latihan: sebutkan dampak korelasi positif terhadap peluang melebihi batas kapasitas gudang.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan langsung bagi kasus nyata di Bab 15 dan Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menggemakan Buku 19 Bab 15D. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan CLT i.i.d. pada data saham harian atau antrean macet tanpa memperhitungkan autokorelasi.</p>

  </details>

  <details>
  <summary><h3>E. Mengabaikan Ketimpangan np < 10 pada Binomial</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan kebiasaan hanya mengecek 'n ≥ 30' pada Binomial ber-p sangat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih Poisson alih-alih Normal ketika np < 10 atau n(1 − p) < 10.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh Binomial(100; 0,02): n = 100 besar tetapi np = 2 kecil → gunakan Poisson(2).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek wajib: np ≥ 10 DAN n(1 − p) ≥ 10.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua nilai tersebut pada baris pertama setiap soal Binomial.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Binomial(50; 0,98), meski n = 50 ≥ 30 dan np = 49 ≥ 10, ternyata n(1−p) = 1 < 10 — kurva menempel dinding kanan 50 sehingga hampiran Normal gagal! Latihan: pilih hampiran terbaik untuk Binomial(200; 0,01) (Poisson(2)).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 tepat sebelum blok latihan Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 5B dan Bab 9E. Sumber: Ross (2019, Bab 5); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hampiran Normal untuk Binomial(50; 0,02) lalu memperoleh peluang negatif yang tak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan rata-rata contoh</h2></summary>

<p><em>Konteks bab:</em> Bab 13 (<em>Latihan rata-rata contoh</em>) berfokus pada melatih perhitungan peluang rata-rata, total berat, ukuran sampel n, dan selisih dua rata-rata dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Latihan Standar: Peluang Ekor dan Selang X̄_n</h3></summary>

  <p><strong>Catatan:</strong> Melatih 4 langkah baku CLT pada satu set data populasi kontinu (μ = 120, σ = 15, n = 25).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(X̄_{25} > 126), P(X̄_{25} < 114), dan P(117 ≤ X̄_{25} ≤ 123).</p>

  <h4>Poin bahasan</h4>
  <p>SE = 15/√25 = 3,0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (x̄ − 120) / 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung SE sekali saja lalu bakukan ketiga batas untuk membaca Φ(z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: P(X̄ > 126) = P(Z > 2) ≈ 0,0228; P(X̄ < 114) = P(Z < −2) ≈ 0,0228; P(117 ≤ X̄ ≤ 123) = P(−1 ≤ Z ≤ 1) ≈ 0,6827. Latihan mandiri: ulangi ketiga peluang bila n dinaikkan menjadi 100 (SE turun menjadi 1,5!).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan ketelitian dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4A–4C. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan σ = 15 langsung sebagai SE.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Jumlah Total Berat Paket (S_n)</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembakuan versi jumlah total dengan μ = 2,5 kg, σ = 0,4 kg, n = 64 paket.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang total berat melebihi batas angkut 165 kg.</p>

  <h4>Poin bahasan</h4>
  <p>nμ = 160 kg; SD total = 0,4 × 8 = 3,2 kg.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (165 − 160) / 3,2 = 1,5625 ⇒ P(S_{64} > 165) ≈ 1 − Φ(1,56) ≈ 0,0594 (5,94%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung mean dan SD total lalu baca ekor kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: dengan batas 165 kg, masih ada sekitar 5,9% kemungkinan total muatan 64 paket melampaui batas. Latihan mandiri: hitung batas berat aman agar peluang melebihi batas hanya 1% (160 + 2,326×3,2 ≈ 167,4 kg).</p>

  <h4>Batas Cakupan</h4>
  <p>Persiapan langsung bagi kasus beban Bab 15 dan gudang Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3B–3C. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan koreksi ±0,5 pada berat paket yang kontinu.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Distribusi Awal Diskrit (Dadu Adil)</h3></summary>

  <p><strong>Catatan:</strong> Melatih CLT pada rata-rata lemparan dadu adil (μ = 3,5, σ² = 35/12 ≈ 2,9167).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(3,3 ≤ X̄_{100} ≤ 3,7) tanpa melupakan perubahan skala.</p>

  <h4>Poin bahasan</h4>
  <p>SE = √(2,9167 / 100) ≈ 0,1708.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = ±0,2 / 0,1708 ≈ ±1,17 ⇒ P ≈ 2Φ(1,17) − 1 ≈ 0,7580 (75,8%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung varian satu dadu dulu, bagi 100, lalu tarik akar untuk SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: dalam 100 lemparan dadu, sekitar 75,8% kemungkinan rata-rata berada antara 3,3 dan 3,7. Latihan mandiri: hitung P(X̄_{100} ≥ 3,8).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penguatan numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 07 Bab 7B dengan CLT. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi 35/12 dengan 100 sebelum menarik akar.</p>

  </details>

  <details>
  <summary><h3>D. Latihan Mencari Ukuran Sampel n dari Target Peluang</h3></summary>

  <p><strong>Catatan:</strong> Melatih membalik CLT untuk menemukan n minimum agar P(|X̄_n − μ| ≤ 2) ≥ 0,95 bila σ = 8.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan n = ⌈(1,96 × σ / ε)²⌉ dan membandingkannya dengan Chebyshev.</p>

  <h4>Poin bahasan</h4>
  <p>n_CLT = (1,96 × 8 / 2)² = 7,84² = 61,47 → 62 sampel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan dengan n_Cheb = 64 / (0,05 × 4) = 320 sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan z = 1,96 untuk 95% dua sisi dan selalu bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: hanya butuh 62 sampel (CLT) dibanding 320 sampel (Chebyshev). Latihan mandiri: hitung n_CLT untuk target P(|X̄_n − μ| ≤ 1) ≥ 0,99 (z = 2,576).</p>

  <h4>Batas Cakupan</h4>
  <p>Keterampilan wajib menuju Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8D. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai z = 1,645 padahal selangnya dua sisi ±2.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Selisih Dua Rata-rata Sampel Bebas (X̄ − Ȳ)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan perluasan praktis CLT ke perbandingan dua kelompok independen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(X̄_{36} > Ȳ_{36}) untuk dua populasi bebas dengan μ_X = 52, μ_Y = 50, σ_X = σ_Y = 6.</p>

  <h4>Poin bahasan</h4>
  <p>E[X̄ − Ȳ] = 2; Var(X̄ − Ȳ) = 36/36 + 36/36 = 2 ⇒ SD = √2 ≈ 1,414.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (0 − 2) / 1,414 ≈ −1,414 ⇒ P(X̄ > Ȳ) ≈ Φ(1,414) ≈ 0,9214 (92,1%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kedua varian rata-rata (ingat selalu DITAMBAH pada selisih!), lalu bakukan nilai 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: meski rata-rata X lebih besar 2 poin, masih ada peluang ~7,9% sampel Y justru mengalahkan X! Latihan mandiri: hitung peluang tersebut jika n dinaikkan menjadi 144 per kelompok (SD = 0,707 → 99,8%).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 dan mengantar ke latihan Binomial Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 08 Bab 10B dengan CLT. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan varian kedua rata-rata sampel sehingga mendapat varian nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan binomial dengan normal</h2></summary>

<p><em>Konteks bab:</em> Bab 14 (<em>Latihan binomial dengan normal</em>) berfokus pada mengasah penerapan De Moivre-Laplace, overbooking, koreksi ±0,5, dan pemilihan Poisson vs. Normal dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Latihan Dasar dengan Koreksi Kesinambungan</h3></summary>

  <p><strong>Catatan:</strong> Melatih seluruh langkah De Moivre-Laplace + koreksi ±0,5 pada Binomial(100; 0,4).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(S ≤ 35), P(S ≥ 48), dan P(35 ≤ S ≤ 45).</p>

  <h4>Poin bahasan</h4>
  <p>μ = 40; σ = √(100×0,4×0,6) = √24 ≈ 4,899.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas cc: ≤ 35,5; ≥ 47,5; [34,5; 45,5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek np = 40 ≥ 10 dan n(1−p) = 60 ≥ 10 dulu; terapkan geseran ±0,5; bakukan ke Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: P(S ≤ 35) ≈ Φ((35,5 − 40)/4,899) = Φ(−0,92) ≈ 0,1788; P(S ≥ 48) ≈ 1 − Φ(7,5/4,899) = 1 − Φ(1,53) ≈ 0,0630. Latihan mandiri: hitung P(35 ≤ S ≤ 45) (Z ∈ [−1,12; +1,12] ≈ 0,737).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan standar wajib De Moivre-Laplace.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5A–5B dan Bab 6B. Sumber: Ross (2019, Bab 5); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggeser 48 ke kiri menjadi 47,5 pada P(S ≥ 48).</p>

  </details>

  <details>
  <summary><h3>B. Latihan Satu Titik Tepat P(S = k)</h3></summary>

  <p><strong>Catatan:</strong> Melatih perhitungan peluang tepat satu angka pada Binomial besar menggunakan selang [k − 0,5; k + 0,5].</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(S = 40) pada Binomial(100; 0,4) dan membandingkannya dengan rumus lokal (1/σ)φ(0).</p>

  <h4>Poin bahasan</h4>
  <p>Selang [39,5; 40,5] ⇒ Z ∈ [−0,102; +0,102].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(S = 40) ≈ 2Φ(0,102) − 1 ≈ 0,0812 (rumus lokal: 0,3989/4,899 ≈ 0,0814!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua metode untuk melihat betapa erat kesesuaiannya di dekat mean.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: untuk k = 40, keduanya sepakat di angka ≈ 8,1%. Latihan mandiri: hitung P(S = 50) pada Binomial(100; 0,4) memakai rumus lokal.</p>

  <h4>Batas Cakupan</h4>
  <p>Memantapkan Bab 5C.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan versi integral dan lokal De Moivre-Laplace. Sumber: Feller (1968, Bab 7); Ross (2019, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis P(S = 40) = 0 karena mengira distribusi sudah kontinu.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Ketaksamaan Ketat '<' dan '>'</h3></summary>

  <p><strong>Catatan:</strong> Menguji ketelitian batas saat soal menulis 'kurang dari 40' atau 'lebih dari 45'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah ketaksamaan ketat menjadi inklusif sebelum menerapkan koreksi ±0,5.</p>

  <h4>Poin bahasan</h4>
  <p>P(S < 40) = P(S ≤ 39) → ≤ 39,5; P(S > 45) = P(S ≥ 46) → ≥ 45,5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Binomial(100; 0,4): P(35 < S < 45) = P(36 ≤ S ≤ 44) → [35,5; 44,5].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang bilangan bulat pertama dan terakhir yang benar-benar masuk sebelum menggeser keluar 0,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: P(35 < S < 45) memakai [35,5; 44,5] memberi Z ∈ [−0,92; +0,92] → ≈ 0,6424. Latihan mandiri: hitung P(S > 45) dan P(S < 35) pada data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Mencegah galat batas tersering pada soal ujian.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji ulang Bab 6B. Sumber: Ross (2019, Bab 5); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser 35 < S menjadi 34,5 (ikut memasukkan 35 padahal dilarang!).</p>

  </details>

  <details>
  <summary><h3>D. Latihan Proporsi Survei (Overbooking Kursi Pesawat)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan Binomial → Normal pada masalah klasik maskapai: menjual 210 tiket untuk 200 kursi jika peluang hadir p = 0,92!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang lebih dari 200 penumpang hadir (overbooking).</p>

  <h4>Poin bahasan</h4>
  <p>n = 210, p = 0,92 ⇒ μ = 193,2; σ = √(210×0,92×0,08) = √15,456 ≈ 3,931.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(S > 200) = P(S ≥ 201) ≈ 1 − Φ((200,5 − 193,2)/3,931) = 1 − Φ(1,86) ≈ 0,0314 (3,14%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek n(1−p) = 16,8 ≥ 10 (aman!); hitung mean dan SD; pakai koreksi 200,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: dengan menjual 210 tiket, maskapai hanya menghadapi risiko overbooking ~3,1% per penerbangan! Latihan mandiri: hitung risiko jika maskapai nekat menjual 215 tiket (μ = 197,8 → melonjak menjadi ~24,5%!).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi bisnis klasik yang sangat disukai pembaca.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju kasus beban listrik Bab 15. Sumber: Ross (2019, Bab 5 &amp; 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek n(1−p) = 16,8 atau memakai batas 200,0 tanpa koreksi.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Memilih Poisson vs. Normal pada Binomial</h3></summary>

  <p><strong>Catatan:</strong> Melatih refleks memilih alat tepat dari tiga pasangan (n, p) berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan syarat np ≥ 10 dan n(1−p) ≥ 10 pada (500; 0,004), (500; 0,05), dan (500; 0,6).</p>

  <h4>Poin bahasan</h4>
  <p>(500; 0,004) → Poisson(2); (500; 0,05) → Normal(25; 23,75); (500; 0,6) → Normal(300; 120).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga profil berbeda dalam satu latihan pemilahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung np dan n(1−p) untuk setiap pasangan lalu tentukan hampiran yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terbimbing: pada (500; 0,004), np = 2 < 10 sehingga Poisson(2) wajib dipakai (P(X = 0) ≈ 0,1353). Pada (500; 0,05), np = 25 ≥ 10 sehingga Normal berkoreksi sudah akurat. Latihan mandiri: tentukan hampiran terbaik untuk (1.000; 0,997) (komplemen gagal Poisson(3)!).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 sebelum soal cerita beban listrik Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mengacu kembali ke Bab 9E. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai Normal pada (1.000; 0,997) tanpa menyadari n(1−p) = 3 terlalu kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita beban listrik harian</h2></summary>

<p><em>Konteks bab:</em> Bab 15 (<em>Soal cerita beban listrik harian</em>) berfokus pada menerapkan CLT pada kasus kapasitas beban listrik harian dan faktor keragaman jaringan dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Merumuskan Model Total Beban Listrik 100 Rumah</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan CLT pada perencanaan kapasitas gardu listrik perumahan yang dihuni 100 rumah independen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun model S_{100} ≈ N(1.200; 1.600) dari konsumsi harian μ = 12 kWh dan σ = 4 kWh per rumah.</p>

  <h4>Poin bahasan</h4>
  <p>n = 100 rumah; μ = 12 kWh; σ = 4 kWh; kapasitas terpasang C = 1.280 kWh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[S_{100}] = 1.200 kWh; SD(S_{100}) = 4 × √100 = 40 kWh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan data konsumsi kontinu sehingga tidak memerlukan koreksi kesinambungan ±0,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: walaupun rata-rata beban 100 rumah tepat 1.200 kWh, total harian tetap berfluktuasi dengan SD = 40 kWh sehingga kapasitas tidak boleh disetel pas di 1.200 kWh (risiko padam 50%!). Latihan: sebutkan mengapa asumsi independensi bisa terganggu pada hari libur atau saat cuaca sangat panas.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintetis edukasional bidang kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 3B dan Bab 4A. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan kapasitas gardu tepat sama dengan beban rata-rata 1.200 kWh.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Peluang Kelebihan Beban (Overload)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung risiko harian gardu melampaui kapasitas C = 1.280 kWh menggunakan CLT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan P(S_{100} > 1.280) = 1 − Φ(2,0) ≈ 2,28% dan menafsirkannya dalam hitungan hari per tahun.</p>

  <h4>Poin bahasan</h4>
  <p>Z = (1.280 − 1.200) / 40 = +2,0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(S_{100} > 1.280) ≈ 0,0228 (~8,3 hari kelebihan beban dalam 1 tahun 365 hari!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bakukan C terhadap nμ dan σ√n; kalikan peluang harian dengan 365 untuk membaca frekuensi tahunan yang nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: angka 2,28% terdengar kecil, tetapi 0,0228 × 365 ≈ 8 hari kelebihan beban setiap tahun jelas terlalu sering bagi layanan listrik! Latihan: hitung jumlah hari kelebihan beban per tahun jika kapasitas dinaikkan menjadi 1.320 kWh (Z = 3,0 → ~0,5 hari/tahun!).</p>

  <h4>Batas Cakupan</h4>
  <p>Penerjemahan peluang menjadi metrik operasional tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4A dengan komunikasi risiko. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 2,28% cukup aman tanpa mengonversinya menjadi rata-rata 8 hari gangguan per tahun.</p>

  </details>

  <details>
  <summary><h3>C. Merancang Kapasitas Gardu untuk Risiko ≤ 0,5% (Aturan Desain)</h3></summary>

  <p><strong>Catatan:</strong> Membalik perhitungan CLT untuk menetapkan kapasitas gardu minimum agar risiko overload ≤ 0,5% per hari.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung C = 1.200 + z_{0,005} × 40 dengan z_{0,005} = 2,576.</p>

  <h4>Poin bahasan</h4>
  <p>Target risiko satu sisi 0,5% ⇒ z = 2,576.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C_min = 1.200 + 2,576 × 40 ≈ 1.303 kWh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan nilai z satu sisi dari tabel kuantil Bab 11B; kalikan SD total; tambahkan mean total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambah cadangan dari 1.280 kWh ke 1.303 kWh (+23 kWh atau +1,8% kapasitas saja!) langsung memangkas risiko gangguan lebih dari 4× lipat (dari ~8 hari/tahun menjadi ~1,8 hari/tahun). Latihan: hitung kapasitas bila risiko target diturunkan menjadi 0,1% (z = 3,090 → ≈ 1.324 kWh).</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 3C pada teknik energi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar pemikiran Bab 17 (CLT dan rancangan). Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan z = 1,96 untuk target risiko satu sisi 0,5%.</p>

  </details>

  <details>
  <summary><h3>D. Efek Penggabungan Area: 100 Rumah vs. 400 Rumah</h3></summary>

  <p><strong>Catatan:</strong> Mendemonstrasikan efisiensi ekonomi penggabungan beban (diversity factor) memakai hukum √n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan persentase cadangan wajib di atas rata-rata pada 100 rumah vs. 400 rumah.</p>

  <h4>Poin bahasan</h4>
  <p>Persentase cadangan = (z · σ√n) / (nμ) = z · (σ/μ) / √n.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada z = 2,576, σ/μ = 1/3: n = 100 ⇒ cadangan 8,6%; n = 400 ⇒ cadangan hanya 4,3%!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati bahwa menggabung jaringan 4× lebih besar memangkas persentase cadangan pengangguran menjadi separuh!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu gardu besar 400 rumah (mean 4.800 kWh, SD 80 kWh) hanya butuh kapasitas 4.800 + 2,576(80) ≈ 5.006 kWh (hemat 206 kWh cadangan dibanding membangun 4 gardu terpisah!). Latihan: hitung persentase cadangan bila area diperluas menjadi 1.600 rumah.</p>

  <h4>Batas Cakupan</h4>
  <p>Alasan matematis fundamental di balik interkoneksi jaringan listrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep skala Bab 8B dengan efisiensi infrastruktur. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cadangan untuk 400 rumah harus 4× cadangan 100 rumah.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Pelajaran Kasus Beban Listrik</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 15 dengan peringatan asumsi cuaca serentak dan langkah mitigasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum rekomendasi kapasitas beserta keterbatasan asumsi independensi.</p>

  <h4>Poin bahasan</h4>
  <p>Catatan risiko cuaca: gelombang panas membuat seluruh AC menyala bersamaan (ρ > 0) sehingga SD aktual > 40 kWh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu tambahkan margin ekstra bila terdapat korelasi musiman antar rumah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kesimpulan desain beserta syarat validitas asumsi independensinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Gardu 100 rumah dengan kapasitas 1.305 kWh memberi risiko < 0,5%/hari di bawah asumsi konsumsi independen; tinjau ulang beban puncak saat musim kemarau.' Latihan: sebutkan mengapa sistem serupa juga berlaku pada kapasitas server internet.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 sebelum penaksiran umum peluang melebihi batas Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 16–18. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan desain independen pada beban puncak serentak tanpa faktor keamanan cuaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir peluang melebihi batas</h2></summary>

<p><em>Konteks bab:</em> Bab 16 (<em>Menaksir peluang melebihi batas</em>) berfokus pada menaksir risiko kelebihan batas, batas Cantelli, sensitivitas μ, dan risiko periode M hari dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Formula Umum Risiko Kelebihan Batas P(S_n > C)</h3></summary>

  <p><strong>Catatan:</strong> Menyatukan semua persoalan risiko kapasitas (listrik, jembatan, server, stok) ke dalam satu rumus tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung P(S_n > C) = 1 − Φ((C − nμ)/(σ√n)) dan menafsirkan jarak keamanan (C − nμ) dalam satuan SD.</p>

  <h4>Poin bahasan</h4>
  <p>Margin keamanan k = (C − nμ) / (σ√n); perbandingan k = 1, 2, 3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Risiko terlampaui ≈ 1 − Φ(k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung margin keamanan k = (kapasitas − rata-rata total) / SD total; baca risiko dari tabel ekor Bab 11.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk jembatan yang dirancang menahan rata-rata lalu lintas 50 ton (SD total = 5 ton) dengan kapasitas 65 ton, marginnya k = (65 − 50)/5 = 3,0 → risiko ~0,135%. Latihan: hitung risiko jika beban rata-rata naik menjadi 55 ton (k = 2,0 → ~2,28%).</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasa universal keandalan dan perencanaan kapasitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Bab 15B ke berbagai domain teknik. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur keamanan dari persentase (C/nμ − 1) tanpa membaginya dengan SD total.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir Risiko Memakai Batas Atas Chebyshev (Saat Non-Normal)</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan batas atas konservatif satu sisi (Cantelli) bila kita ragu apakah CLT sudah cukup akurat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan peluang ekor Normal vs. batas Cantelli P(S_n − nμ ≥ a) ≤ σ_tot² / (σ_tot² + a²).</p>

  <h4>Poin bahasan</h4>
  <p>Ketaksamaan Cantelli (Chebyshev satu sisi): 1 / (1 + k²).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k = 2: Normal ≈ 2,28%, Cantelli ≤ 1/5 = 20%; untuk k = 3: Normal ≈ 0,135%, Cantelli ≤ 1/10 = 10%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Normal untuk estimasi realistis dan Cantelli sebagai pagar pengaman terburuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila margin keamanan adalah k = 3 SD, kita tahu peluang melampaui batas ~0,14% bila Normal, dan tidak mungkin melebihi 10% untuk distribusi apa pun yang bervarian hingga! Latihan: hitung batas Cantelli untuk k = 4 (≤ 5,9%).</p>

  <h4>Batas Cakupan</h4>
  <p>Menghubungkan kembali ketaksamaan Buku 17 ke evaluasi risiko CLT.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7C tentang ketidakpastian ekor. Sumber: Grimmett &amp; Stirzaker (2020, Bab 7); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas Chebyshev satu sisi sama dengan 1/k² (yang lebih kuat adalah 1/(1 + k²) milik Cantelli!).</p>

  </details>

  <details>
  <summary><h3>C. Sensitivitas Risiko terhadap Perubahan Kecil Rata-rata μ</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan betapa tajamnya lonjakan risiko overload ketika rata-rata konsumsi μ bergeser sedikit naik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ulang P(S_{100} > 1.280) pada Bab 15 saat μ rumah naik hanya +0,4 kWh (dari 12 ke 12,4 kWh).</p>

  <h4>Poin bahasan</h4>
  <p>Pergeseran +3,3% pada μ menggandakan risiko overload berkali-kali lipat!</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mean baru = 1.240 kWh ⇒ Z = (1.280 − 1.240)/40 = 1,0 ⇒ P ≈ 15,87% (melonjak 7× lipat dari 2,28%!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan analisis sensitivitas ±5% pada parameter μ dan σ sebelum mengunci desain kapasitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kenaikan kecil konsumsi harian dari 12 menjadi 12,4 kWh menaikkan hari overload tahunan dari ~8 hari menjadi ~58 hari! Latihan: hitung dampak kenaikan σ dari 4 menjadi 5 kWh (μ tetap 12 → Z = 1,6 → ≈ 5,48%).</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan teknik penting untuk perancangan sistem tangguh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan rancangan aman di Bab 17. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi desain kapasitas hanya pada satu nilai μ nominal tanpa uji sensitivitas.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir Peluang Melebihi Batas dalam M Hari Berturut-turut</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan peluang harian p dengan peluang terjadi setidaknya sekali dalam sebulan atau setahun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan komplemen 1 − (1 − p)^M untuk menghitung risiko kumulatif periode M hari.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk M hari independen dan p kecil: 1 − (1 − p)^M ≈ 1 − e^{−Mp}.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p = 0,01/hari, risiko ≥ 1 kali terjadi dalam 30 hari adalah 1 − 0,99^{30} ≈ 26,0%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung peluang harian p dari CLT; masukkan ke 1 − (1 − p)^M untuk masa operasi M hari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: risiko overload harian 0,5% tampak sangat kecil, tetapi dalam setahun (M = 365 hari) peluang terjadinya minimal 1 kali gangguan adalah 1 − 0,995^{365} ≈ 84,0%! Latihan: berapa risiko harian maksimum p agar peluang setahun penuh bebas gangguan ≥ 90% (~0,00029)?</p>

  <h4>Batas Cakupan</h4>
  <p>Menggabungkan CLT dengan probabilitas dasar peristiwa berulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju Bab 18. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peluang harian 0,5% berarti dalam 1 tahun kemungkinan besar tidak pernah terjadi gangguan.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Kartu Evaluasi Risiko Batas</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 16 dengan format 4 angka yang wajib ada pada setiap laporan risiko kapasitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan: k (margin SD), p_harian (CLT), p_tahunan (1 − (1−p)^365), dan catatan sensitivitas μ.</p>

  <h4>Poin bahasan</h4>
  <p>Empat metrik terintegrasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan risiko yang lengkap tidak berhenti pada nilai Z tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kartu evaluasi 4 angka ini pada kajian kasus Bab 18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Kapasitas 1.320 kWh (k = 3,0): p_harian = 0,135%, p_tahunan ≈ 38,9%, bila μ naik 3% risiko melonjak ke 1,8%.' Latihan: buat kartu serupa untuk k = 3,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 sebelum pembahasan rancangan di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 17–18. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan 'aman karena Z = 2,0' tanpa menerjemahkannya ke risiko tahunan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Teorema batas pusat dan rancangan</h2></summary>

<p><em>Konteks bab:</em> Bab 17 (<em>Teorema batas pusat dan rancangan</em>) berfokus pada merangkum pola rancangan berbasis CLT untuk stok pengaman, survei, dan peta kendali mutu dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Prinsip Desain Kapasitas: Rata-rata + k × SD Total</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan kaidah emas rekayasa sistem acak: C = nμ + k·σ√n.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih nilai k (misal 2, 2,58, atau 3) berdasarkan toleransi risiko dan biaya kegagalan.</p>

  <h4>Poin bahasan</h4>
  <p>Kaitan langsung k dengan tingkat layanan (service level = Φ(k)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Service level 95% → k = 1,645; 99% → k = 2,326; 99,9% → k = 3,090.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung mean total nμ dan SD total σ√n; tambahkan safety stock / buffer sebesar k·σ√n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: toko buku menjual rata-rata μ = 20 unit/hari (σ = 5) selama 16 hari waktu tunggu pengiriman. Mean = 320, SD = 5×4 = 20. Untuk tingkat layanan 95% (k = 1,645), stok pemesanan ulang = 320 + 1,645(20) ≈ 353 unit (buffer 33 unit). Latihan: hitung buffer untuk tingkat layanan 99% (47 unit).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung CLT pada manajemen inventaris dan rantai pasok.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar teori bagi kajian kasus gudang Bab 18. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan stok pengaman dengan menambahkan 1,645 × SD harian × 16 hari (berlebihan 4×!).</p>

  </details>

  <details>
  <summary><h3>B. Menaksir Ukuran Sampel Pengujian Mutu (Margin Galat Survei)</h3></summary>

  <p><strong>Catatan:</strong> Memformalkan rumus desain survei paling terkenal: n = ⌈(z_{α/2} σ / ε)²⌉ dan n_proporsi = ⌈z_{α/2}² / (4ε²)⌉.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah responden minimum untuk margin galat ±3% atau ±5% pada kepercayaan 95%.</p>

  <h4>Poin bahasan</h4>
  <p>Untuk kepercayaan 95% (z = 1,96), ε = 0,05 → 385; ε = 0,03 → 1.068; ε = 0,02 → 2.401.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>n_proporsi = ⌈ (1,96 / (2ε))² ⌉ = ⌈ 0,9604 / ε² ⌉ (untuk α = 0,05).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan margin galat ε sebagai desimal (0,03 bukan 3); kuadratkan; bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inilah alasan mengapa survei pemilu nasional hampir selalu mengambil ~1.000 hingga 1.200 responden — karena 0,9604 / 0,03² ≈ 1.067! Tidak peduli apakah jumlah penduduk negaranya 5 juta atau 270 juta (selama acak!). Latihan: hitung n untuk margin galat ±4% pada keyakinan 95% (601 responden).</p>

  <h4>Batas Cakupan</h4>
  <p>Salah satu aplikasi CLT paling berpengaruh di dunia modern.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8D dan Buku 19 Bab 16A. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira negara berpenduduk 270 juta membutuhkan responden 50× lebih banyak dari negara berpenduduk 5 juta.</p>

  </details>

  <details>
  <summary><h3>C. Desain Batas Kendali Mutu (Control Chart ±3σ/√n)</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan CLT langsung dengan peta kendali Shewhart dalam pengendalian mutu industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas kendali atas (UCL) dan bawah (LCL) untuk rata-rata sampel ukuran n.</p>

  <h4>Poin bahasan</h4>
  <p>UCL = μ + 3(σ/√n); LCL = μ − 3(σ/√n); peluang alarm palsu 0,27%.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X̄_n ∉ [LCL, UCL] | proses normal) ≈ 0,0027 (1 dari 370 sampel).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung μ dan SE = σ/√n; letakkan garis tengah di μ dan garis batas di μ ± 3 SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin pengisi botol rata-rata 500 ml (σ = 6 ml) diperiksa tiap batch n = 9 botol (SE = 2 ml). Maka UCL = 506 ml dan LCL = 494 ml. Bila satu batch rata-ratanya 508 ml, alarm langsung berbunyi! Latihan: hitung UCL dan LCL bila ukuran sampel per batch diperbesar ke n = 36 botol.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan indah ke cabang Statistika (Pengendalian Kualitas).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3E dan Bab 8A ke industri. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas μ ± 3σ untuk rata-rata batch sehingga mesin yang melenceng jauh gagal terdeteksi.</p>

  </details>

  <details>
  <summary><h3>D. Trade-off Biaya Buffer vs. Biaya Kegagalan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa perancang tidak selalu memilih k = 5 meski risikonya sangat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan tambahan biaya buffer (linier terhadap k) terhadap penghematan risiko gangguan.</p>

  <h4>Poin bahasan</h4>
  <p>Biaya simpan = c_h · k · SD_total; penurunan risiko makin lambat di atas k = 3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Menaikkan k dari 1,645 ke 2,326 memangkas risiko dari 5% ke 1% (turun 5×); menaikkan ke 3,09 hanya menambah buffer 33% lagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan tabel 3 tingkat layanan (95%, 99%, 99,9%) agar pimpinan bisa memilih keseimbangan biaya terbaik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila stok pengaman 95% adalah 33 unit dan 99% adalah 47 unit (+14 unit), toko cukup membandingkan biaya simpan 14 unit terhadap risiko kehilangan penjualan 4%. Latihan: hitung selisih unit antara layanan 99% dan 99,9% pada data subbab A.</p>

  <h4>Batas Cakupan</h4>
  <p>Perspektif ekonomi praktis dalam perancangan CLT.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan keputusan akhir di kajian kasus Bab 18. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Meminta 'risiko nol persen' dari sistem acak yang tak terbatas (secara matematis membutuhkan buffer tak hingga!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Empat Pola Rancangan Berbasis CLT</h3></summary>

  <p><strong>Catatan:</strong> Menutup Bab 17 dengan ringkasan cepat keempat aplikasi rancangan utama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan masalah (stok, survei, peta kendali, kapasitas) ke rumus CLT yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>1. Kapasitas/Stok: nμ + kσ√n; 2. Survei: (z σ / ε)²; 3. Kendali mutu: μ ± 3σ/√n; 4. Risiko periode M: 1 − (1−p)^M.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat rumus ini mendominasi seluruh aplikasi teknik dan manajemen berbasis CLT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih rumus yang sesuai saat menghadapi kajian kasus Bab 18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kajian kasus antrean muatan gudang Bab 18 langsung menerapkan rumus (1) dan (4). Latihan: sebutkan dua rumus yang dipakai saat merancang kualitas pengisian botol.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 tepat sebelum kajian kasus penutup Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 18. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar rumus ukuran sampel survei dengan rumus kapasitas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus antrean muatan gudang</h2></summary>

<p><em>Konteks bab:</em> Bab 18 (<em>Kajian kasus antrean muatan gudang</em>) berfokus pada mengintegrasikan seluruh alat pada kajian kasus antrean muatan gudang 64 truk per hari dalam buku <em>Teorema Batas Pusat: Aproksimasi Normal dan De Moivre-Laplace</em>.</p>

  <details>
  <summary><h3>A. Deskripsi Kasus: Penerimaan 64 Truk per Hari</h3></summary>

  <p><strong>Catatan:</strong> Membuka studi kasus penutup yang menyatukan CLT, evaluasi risiko, rancangan kapasitas, dan uji sensitivitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan model beban harian S_{64} untuk 64 truk dengan muatan rata-rata μ = 4,5 ton dan SD σ = 1,6 ton.</p>

  <h4>Poin bahasan</h4>
  <p>n = 64 truk/hari; μ = 4,5 ton; σ = 1,6 ton; kapasitas bongkar gudang C = 310 ton/hari.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>E[S_{64}] = 64 × 4,5 = 288 ton; SD(S_{64}) = 1,6 × √64 = 12,8 ton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan muatan antar-truk diasumsikan independen dan satuan (ton) konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: walau kapasitas 310 ton terlihat 22 ton di atas rata-rata 288 ton, fluktuasi acak 12,8 ton membuat gudang tetap berisiko mengalami antrean sisa muatan keesokan harinya. Latihan: hitung E[S_n] dan SD(S_n) bila jumlah truk naik ke n = 100 per hari (450 ton, 16 ton).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintetis edukasional logistik dan pergudangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1–17 dalam satu studi kasus lengkap. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kapasitas 310 ton bebas antrean 100% hanya karena 310 > 288.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Peluang Kelebihan Kapasitas (Antrean Tumpah)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung risiko harian dan bulanan muatan melampaui 310 ton menggunakan CLT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi Z = (310 − 288)/12,8 = +1,7188 dan P(S_{64} > 310) ≈ 4,28%.</p>

  <h4>Poin bahasan</h4>
  <p>Margin keamanan k ≈ 1,72 SD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(S_{64} > 310) = 1 − Φ(1,7188) ≈ 0,0428 (~1,3 hari per bulan 30 hari).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pula peluang minimal terjadi 1 hari antrean tumpah dalam 1 bulan (1 − 0,9572^{30} ≈ 73,1%!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: risiko harian 4,28% berarti hampir 3 dari 4 bulan gudang akan mengalami minimal satu hari antrean menumpuk! Latihan: hitung peluang harian bila kapasitas dinaikkan menjadi 315 ton (Z ≈ 2,11 → ≈ 1,74%).</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 16A dan Bab 16D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4A dengan dampak operasional bulanan. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan 'risiko bulanan aman karena p = 4,3%' tanpa menghitung 1 − (1 − p)^{30}.</p>

  </details>

  <details>
  <summary><h3>C. Merancang Kapasitas Gudang untuk Tingkat Layanan 99%</h3></summary>

  <p><strong>Catatan:</strong> Menentukan kapasitas bongkar baru agar peluang antrean tumpah turun menjadi ≤ 1% per hari.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung C_99 = 288 + 2,326 × 12,8 ≈ 317,8 ton (dibulatkan aman menjadi 318 ton/hari).</p>

  <h4>Poin bahasan</h4>
  <p>Kuantil satu sisi 99%: z = 2,326.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>C_99 = 288 + 29,77 = 317,8 ton/hari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tambahan kapasitas (+8 ton/hari dari 310 ton) terhadap pengurangan hari antrean dari ~1,3 hari/bulan menjadi ~0,3 hari/bulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menambah kapasitas bongkar sebesar hanya 2,6% (dari 310 ke 318 ton) sudah memangkas risiko antrean harian lebih dari 4× lipat! Latihan: hitung kapasitas yang dibutuhkan untuk tingkat layanan 99,9% (z = 3,090 → ≈ 328 ton).</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 17A.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan efisiensi biaya desain berbasis CLT. Sumber: Ross (2019, Bab 8); Blitzstein &amp; Hwang (2019, Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai z = 2,576 (dua sisi) alih-alih z = 2,326 (satu sisi) untuk layanan 99%.</p>

  </details>

  <details>
  <summary><h3>D. Uji Sensitivitas Musim Ramai (+10% Truk per Hari)</h3></summary>

  <p><strong>Catatan:</strong> Menguji ketahanan gudang 318 ton saat musim liburan menambah jumlah truk dari 64 menjadi 70 per hari.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ulang M = 70 × 4,5 = 315 ton, SD = 1,6 × √70 ≈ 13,39 ton, dan risiko baru P(S_{70} > 318).</p>

  <h4>Poin bahasan</h4>
  <p>Z_baru = (318 − 315) / 13,39 ≈ 0,224 ⇒ P ≈ 41,1%!</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan 6 truk/hari (+9,4%) melambungkan risiko antrean dari 1% menjadi >41%!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji rancangan kapasitas pada skenario beban puncak musiman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: desain 318 ton yang sangat nyaman di hari biasa (risiko 1%) langsung lumpuh di musim ramai (4 dari 10 hari macet!). Manajemen harus menyiapkan shift lembur tambahan agar kapasitas musim ramai mencapai minimal 315 + 2,326(13,39) ≈ 346 ton. Latihan: hitung kapasitas minimum untuk musim ramai 80 truk/hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan langsung Bab 16C pada manajemen operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup buku dengan pelajaran ketahanan desain terhadap pergeseran mean. Sumber: Blitzstein &amp; Hwang (2019, Bab 10); Ross (2019, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira margin 1% pada hari normal otomatis aman saat volume naik 10% di musim ramai.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Akhir Rumpun 04 dan Transisi ke Rumpun 05</h3></summary>

  <p><strong>Catatan:</strong> Menutup seluruh Buku 20 dan menyintesis tiga pilar besar Rumpun 04 (Ketidaksetaraan, LLN, CLT).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum kompetensi terpadu dari Buku 17–20 dan memperkenalkan proses stokastik diskret di Rumpun 05.</p>

  <h4>Poin bahasan</h4>
  <p>Alur utuh: Ketidaksamaan (Buku 17) → Mode Konvergensi (Buku 18) → LLN (Buku 19) → CLT &amp; Desain (Buku 20).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah lanjut: Rumpun 05 (Proses Stokastik Diskret — Rantai Markov dan Gerak Acak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan empat buku rumpun 04 sebagai pijakan kuat sebelum memasuki statistika inferensial maupun proses stokastik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada masalah antrean gudang di atas, jika sisa muatan hari ini ikut terbawa menjadi antrean awal besok, jumlah antrean berubah menjadi Rantai Markov yang dipelajari pada Rumpun 05! Latihan: sebutkan perbedaan antara model antrean independen harian Buku 20 dan model antrean berantai Rumpun 05.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku; tidak membahas Rantai Markov (milik Rumpun 05).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 20 dan mengantar estafet ke Buku 21–22 serta Rumpun 05. Sumber: Durrett (2019, Bab 3 &amp; 5); Grimmett &amp; Stirzaker (2020, Bab 6–7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memodelkan antrean berantai yang membawa sisa kemarin dengan CLT independen murni.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (Edisi ke-2). Boca Raton, FL: CRC Press.</li>
  <li>Durrett, R. (2019). <em>Probability: Theory and Examples</em> (Edisi ke-5). Cambridge: Cambridge University Press.</li>
  <li>Feller, W. (1968). <em>An Introduction to Probability Theory and Its Applications</em> (Vol. 1, Edisi ke-3). New York: Wiley.</li>
  <li>Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (Edisi ke-4). Oxford: Oxford University Press.</li>
  <li>Ross, S. M. (2019). <em>A First Course in Probability</em> (Edisi ke-10, Global Edition). Hoboken, NJ: Pearson.</li>
</ul>
