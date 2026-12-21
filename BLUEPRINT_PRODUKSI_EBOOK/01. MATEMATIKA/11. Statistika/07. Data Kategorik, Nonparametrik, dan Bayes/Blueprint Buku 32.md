<h1>Inferensi Bayes: Pengantar</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> inferensi Bayes tingkat pengantar — pembaruan prior menjadi posterior pada kasus diskret, proporsi (Beta-Binomial), rata-rata (Normal-Normal dengan ragam diketahui), dan beda dua proporsi (simulasi sampel posterior), dilengkapi ringkasan posterior, selang kredibel (ETI/HPDI), prediksi Bayes, analisis sensitivitas prior, serta keputusan berbasis posterior. Aksioma peluang Bayes dasar menjadi milik cabang Probabilitas, pendugaan klasik menjadi milik Buku 10–13, uji hipotesis klasik menjadi milik Buku 14–18, dan komputasi MCMC maupun model hierarkis berada pada tingkat lanjut.</p>

<details>
<summary><h2>Bab 1: Gagasan Inferensi Bayes</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka membedakan pembaruan keyakinan Bayes dari pendekatan klasik serta memperkenalkan tiga komponen pokok: prior, fungsi kemungkinan, dan posterior (Bayes, 1763).</p>

  <details>
  <summary><h3>A. Parameter sebagai variabel acak yang memiliki sebaran peluang</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah parameter sebagai variabel acak yang memiliki sebaran peluang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perubahan cara pandang dari parameter tetap menjadi besaran tak pasti yang dijelaskan lewat sebaran peluang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan paradigma klasik (frekuentis) dan Bayes</li>
    <li>Makna epistemik peluang sebagai derajat keyakinan terukur</li>
    <li>Kapan pemodelan Bayes unggul pada sampel kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ ∈ Θ dipandang sebagai variabel acak; keyakinan awal dirangkum oleh π(θ) dan diperbarui oleh data y menjadi π(θ|y) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan parameter target θ beserta domainnya. 2. Susun sebaran prior π(θ). 3. Amati data y dan hitung likelihood L(θ;y). 4. Normalisasi menjadi posterior π(θ|y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tingkat cacat mesin θ ∈ [0,1] awalnya diduga di sekitar 0,10–0,30; setelah 20 unit diuji, sebaran θ menyempit. Latihan: tuliskan domain θ untuk laju kedatangan pasien per jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian aksioma peluang Kolmogorov menjadi cakupan cabang Probabilitas; di sini fokus pada pembaruan parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual bagi pemilihan prior di Bab 2 dan fungsi kemungkinan di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pendekatan Bayes melarang penggunaan data objektif karena memakai istilah keyakinan.</p>

  </details>

  <details>
  <summary><h3>B. Struktur segitiga prior, kemungkinan, dan posterior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah struktur segitiga prior, kemungkinan, dan posterior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan hubungan perkalian antara prior π(θ) dan kemungkinan p(y|θ) melalui bukti marjinal p(y).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Bayes kontinu dan diskret</li>
    <li>Peran konstanta normalisasi p(y) = ∫ p(y|θ)π(θ)dθ</li>
    <li>Bentuk proporsional π(θ|y) ∝ p(y|θ)π(θ)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>π(θ|y) = p(y|θ)π(θ) / p(y), dengan p(y) = ∫_Θ p(y|θ)π(θ)dθ agar total luas posterior tepat 1 (Bayes, 1763).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis fungsi kepadatan prior. 2. Tulis fungsi likelihood dari data independen. 3. Kalikan keduanya (kernel). 4. Cari konstanta agar integral sama dengan satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus koin dengan prior seragam π(θ)=1 dan hasil 3 angka dari 4 lemparan, kernelnya θ³(1−θ), dan normalisasinya Beta(4,2). Latihan: sebutkan mengapa p(y) tidak bergantung pada θ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sifat integral Lebesgue; fokus pada bentuk operasional proporsi dan normalisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Dipergunakan ulang pada seluruh model sekawan di Bab 5–7. Rujukan utama: (Gelman et al., 2013; McElreath, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi kernel dengan p(y) sehingga menyebut nilai kepadatan posterior melebihi 1 sebagai peluang.</p>

  </details>

  <details>
  <summary><h3>C. Pembaruan berurutan: posterior hari ini menjadi prior esok</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembaruan berurutan: posterior hari ini menjadi prior esok.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan sifat koherensi pembaruan Bayes saat data masuk secara bertahap per gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat asosiatif pengamatan independen</li>
    <li>Kesetaraan pembaruan batch vs pembaruan daring (online)</li>
    <li>Ilustrasi akumulasi informasi pada inspeksi mutu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika y=(y₁,y₂) bersyarat independen diberikan θ, maka π(θ|y₁,y₂) ∝ p(y₂|θ)π(θ|y₁) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung posterior tahap 1 dari prior awal dan data y₁. 2. Gunakan posterior tahap 1 sebagai prior tahap 2. 3. Kalikan dengan likelihood data y₂. 4. Bandingkan dengan perhitungan langsung sekaligus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prior Beta(2,8) mendapat 2 cacat dari 5 unit menjadi Beta(4,11); gelombang kedua 4 cacat dari 15 unit menghasilkan Beta(8,22), identik dengan batch 6 dari 20. Latihan: uji bila urutan gelombang dibalik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model deret waktu dinamis di mana θ berubah terhadap waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar operasional untuk keputusan bertahap pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan data y₁ dua kali dalam likelihood sehingga sebaran posterior tampak terlalu sempit.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung contoh diskret lengkap dengan tabel Bayes</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung contoh diskret lengkap dengan tabel Bayes.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan tangan pembaruan Bayes untuk himpunan hipotesis diskret berhingga (3–4 nilai θ).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom tabel: θ, Prior, Likelihood, Produk, Posterior</li>
    <li>Pemeriksaan jumlah kolom Posterior = 1,000</li>
    <li>Pengaruh bukti kuat terhadap pergeseran massa peluang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Θ = {θ₁,…,θ_m}: π(θᵢ|y) = [π(θᵢ)p(y|θᵢ)] / ∑ⱼ π(θⱼ)p(y|θⱼ) (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat baris untuk setiap nilai kandidat θᵢ. 2. Isi kolom prior dan likelihood. 3. Kalikan baris demi baris menjadi kolom produk. 4. Bagi tiap produk dengan jumlah total kolom produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga kandidat tingkat cacat {0,1; 0,3; 0,5} berprior {0,5; 0,3; 0,2}. Jika 1 dari 2 unit cacat, likelihood = {0,18; 0,42; 0,50}, produk = {0,090; 0,126; 0,100}, total 0,316 → posterior {0,285; 0,399; 0,316}. Latihan: hitung ulang jika 2 dari 2 unit cacat.</p>

  <h4>Batas Cakupan</h4>
  <p>Model diskret dipakai untuk intuisi; model kontinu dibahas mendalam di Bab 5–7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani peluang bersyarat dasar menuju hampiran grid kontinu di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai likelihood langsung sebagai posterior tanpa mengalikan dengan prior terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>E. Posisi Bayes terhadap inferensi klasik pada buku sebelumnya</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah posisi Bayes terhadap inferensi klasik pada buku sebelumnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara adil persamaan, perbedaan interpretasi, dan kapan hasil Bayes maupun klasik saling mendekat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvergensi asimtotik saat n besar (Bernstein-von Mises secara intuitif)</li>
    <li>Kelebihan interpretasi langsung peluang parameter P(θ ∈ [a,b]|y)</li>
    <li>Integrasi informasi historis yang sah secara ilmiah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat n membesar dengan prior non-nol di sekitar θ sebenarnya, informasi data mendominasi prior sehingga posterior mendekati normal di sekitar MLE (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan selang kepercayaan 95% klasik dengan selang kredibel 95% Bayes. 2. Cek apakah prior informatif memang berdasar bukti. 3. Laporkan sensitivitas hasil terhadap prior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan prior datar Beta(1,1) dan k=60 dari n=100, rerata posterior 0,598 sangat dekat dengan MLE klasik 0,600. Latihan: beri satu contoh di mana prior lemah lebih masuk akal daripada MLE mentah 0/5.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus uji hipotesis Z/t/χ² klasik yang sudah selesai pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat transisi dari Buku 14–16 menuju pendekatan probabilistik penuh pada Bab 2–19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan satu pendekatan selalu benar untuk semua masalah tanpa menilai kualitas prior dan ukuran sampel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Prior dan Prinsip Pemilihannya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas jenis-jenis prior (informatif, lemah informatif, tak informatif), cara menerjemahkan pengetahuan pakar menjadi parameter distribusi, serta bahaya prior ekstrem.</p>

  <details>
  <summary><h3>A. Prior informatif versus lemah informatif dan tak informatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah prior informatif versus lemah informatif dan tak informatif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ketiga kategori prior berdasarkan kekuatan informasi yang disuntikkan ke dalam model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prior datar (flat) dan batas kehati-hatiannya</li>
    <li>Prior lemah informatif (weakly informative) untuk regularisasi</li>
    <li>Prior informatif berbasis studi terdahulu atau fisika proses</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan prior pada Beta(α₀,β₀) diukur oleh ukuran sampel ekuivalen n₀ = α₀ + β₀ (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi rentang nilai parameter yang masuk akal secara fisik. 2. Hindari prior seragam yang memberi bobot tinggi pada nilai mustahil. 3. Tetapkan n₀ proporsional terhadap keyakinan historis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Beta(1,1) setara n₀=2 lemah; Beta(2,8) setara n₀=10 (berpusat di 0,20); Beta(20,80) setara n₀=100 sangat kuat. Latihan: pilih kategori prior yang sesuai untuk produk baru tanpa riwayat uji.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi formal prior Jeffreys berbasis informasi Fisher secara kalkulus penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat penetapan parameter prior pada Bab 5–7 dan analisis sensitivitas Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap prior datar seragam pada skala sembarang selalu 'objektif' pada semua transformasi parameter.</p>

  </details>

  <details>
  <summary><h3>B. Menerjemahkan rentang keyakinan pakar ke hyperparameter prior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan rentang keyakinan pakar ke hyperparameter prior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi pernyataan kualitatif (rerata dan selang 95%) menjadi nilai parameter (α₀,β₀) atau (μ₀,τ₀).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode pencocokan momen (method of moments) untuk Beta</li>
    <li>Penentuan simpangan baku prior τ₀ dari rentang 95% normal</li>
    <li>Validasi visual lewat simulasi prediktif prior</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Normal: τ₀ ≈ (batas_atas − batas_bawah)/4. Untuk Beta: jika rerata m₀ dan varians v₀, maka n₀ = m₀(1−m₀)/v₀ − 1, α₀ = m₀·n₀, β₀ = (1−m₀)·n₀ (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Minta kisaran wajar (m₀ dan rentang 95%) sebelum melihat data. 2. Hitung parameter distribusi prior. 3. Plot kepadatan prior untuk memverifikasi apakah ekornya masuk akal. 4. Sesuaikan bila terlalu sempit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pakar menyebut rerata tingkat cacat sekitar 0,20 dengan selang wajar [0,05; 0,45] (s ≈ 0,10, v₀=0,01). Diperoleh n₀ ≈ 0,16/0,01 − 1 = 15 → Beta(3,12). Latihan: hitung hyperparameter untuk m₀=0,50, s=0,15.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode elisitasi formal multi-pakar (Delphi/SHELF) berada di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan input langsung bagi contoh Beta-Binomial (Bab 6) dan Normal-Normal (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan prior setelah mengintip hasil sampel (double dipping) sehingga merusak integritas Bayes.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan prediktif prior (prior predictive check)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemeriksaan prediktif prior (prior predictive check).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji apakah prior yang dipilih menghasilkan prediksi data simulasi yang masuk akal secara domain sebelum melihat data aktual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep distribusi prediktif prior p(y) sebelum pengamatan</li>
    <li>Deteksi prior yang menghasilkan data ekstrem mustahil</li>
    <li>Penyempurnaan prior lemah informatif berbasis simulasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p(y_sim) = ∫ p(y_sim|θ)π(θ)dθ menunjukkan rentang data yang 'diizinkan' oleh model dan prior (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik θ* dari prior π(θ). 2. Simulasikan data y* dari p(y|θ*). 3. Ulangi ratusan kali dan plot sebarannya. 4. Revisi prior jika sebagian besar y* melampaui batas wajar domain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prior N(0, 1000²) untuk tinggi badan manusia (cm) menghasilkan prediksi negatif dan ribuan sentimeter yang mustahil; prior lemah N(165, 25²) jauh lebih masuk akal. Latihan: nilai apakah Beta(0,1; 0,1) masuk akal untuk peluang lulus ujian.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menuliskan kode Stan/PyMC penuh; fokus pada alur logika simulasi prediktif.</p>

  <h4>Keterkaitan</h4>
  <p>Berkebalikan arah dengan pemeriksaan prediktif posterior pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai prior raksasa (variance 10⁶) semata karena dianggap aman tanpa mengecek implikasinya terhadap data simulasi.</p>

  </details>

  <details>
  <summary><h3>D. Prior tak wajar (improper prior) dan risiko posterior gagal ternormalisasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah prior tak wajar (improper prior) dan risiko posterior gagal ternormalisasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali syarat integrabilitas posterior saat memakai prior yang integralnya tak hingga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan prior wajar (∫π=1) dan tak wajar (∫π=∞)</li>
    <li>Contoh prior datar di ℝ atau Beta(0,0) Haldane</li>
    <li>Kapan posterior tetap wajar vs menjadi tak wajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prior Haldane π(θ) ∝ θ⁻¹(1−θ)⁻¹ menghasilkan posterior Beta(k, n−k) yang hanya wajar jika k ≥ 1 dan n−k ≥ 1 (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah ∫π(θ)dθ berhingga. 2. Jika tidak, buktikan secara eksplisit bahwa ∫p(y|θ)π(θ)dθ &lt; ∞ untuk data aktual. 3. Jika ragu, ganti dengan prior wajar lemah informatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika k=0 sukses dari n=10 dengan prior Haldane Beta(0,0), posterior menjadi Beta(0,10) yang tidak memiliki integral hingga — tidak sah dipakai. Latihan: cek kewajaran posterior untuk k=0 dengan prior seragam Beta(1,1).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori ukuran penuh mengenai invariansi prior Jeffreys tidak dicakup di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa buku ini menyarankan prior wajar lemah seperti Beta(1,1) atau N(μ₀, τ₀²).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perangkat lunak MCMC selalu mendeteksi dan memperingatkan ketika posterior bersifat improper.</p>

  </details>

  <details>
  <summary><h3>E. Aturan dokumentasi dan transparansi pelaporan prior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah aturan dokumentasi dan transparansi pelaporan prior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun catatan justifikasi prior yang dapat diaudit pembaca maupun peninjau sejawat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga informasi wajib: bentuk distribusi, hyperparameter, alasan ilmiah</li>
    <li>Pemisahan prior berbasis data lampau vs prior konvensional lemah</li>
    <li>Pengungkapan konflik kepentingan bila prior memengaruhi kesimpulan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transparansi prior mencegah tuduhan manipulasi keyakinan awal demi hasil yang diinginkan (Kass &amp; Raftery, 1995).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan rumus dan parameter prior secara eksplisit. 2. Sebutkan sumber (studi lampau, batas fisik, atau lemah informatif). 3. Siapkan minimal satu prior alternatif untuk analisis sensitivitas di Bab 16.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan teladan: 'Kami memakai prior Beta(2,8) karena laju cacat historis tahun lalu berkisar 15–25% dengan ukuran sampel ekuivalen 10 unit, serta menguji sensitivitas terhadap Beta(1,1).' Latihan: sunting kalimat kabur 'kami memakai prior standar'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas standar praregistrasi jurnal spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kebiasaan pelaporan rapi untuk kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan pilihan prior dari badan laporan atau tidak menguji apakah kesimpulan berubah dengan prior datar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Fungsi Kemungkinan (Likelihood) dalam Kerangka Bayes</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas peran fungsi kemungkinan p(y|θ) sebagai pembawa informasi data ke dalam pembaruan Bayes, termasuk sifat log-likelihood dan prinsip kemungkinan.</p>

  <details>
  <summary><h3>A. Membedakan fungsi peluang data dari fungsi kemungkinan parameter</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan fungsi peluang data dari fungsi kemungkinan parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa p(y|θ) dibaca sebagai fungsi dari θ saat data y telah diamati tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel bebas θ versus data teramati y</li>
    <li>Mengapa luas di bawah kurva likelihood terhadap θ tidak harus 1</li>
    <li>Likelihood bagi pengamatan saling bebas berupa hasil kali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>L(θ; y) = ∏ᵢ₌₁ⁿ p(yᵢ|θ) untuk pengamatan i.i.d.; L(θ; y) bukan distribusi peluang atas θ sebelum dinormalisasi oleh π(θ) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis distribusi sampling satu observasi p(yᵢ|θ). 2. Kalikan untuk seluruh n data independen. 3. Buang konstanta yang tidak mengandung θ saat bekerja secara proporsional. 4. Cek domain θ yang valid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k=6 dari n=20 Bernoulli, likelihood L(θ) = C(20,6)θ⁶(1−θ)¹⁴; faktor C(20,6)=38.760 boleh diabaikan saat menghitung kernel posterior karena tidak memuat θ. Latihan: tulis kernel likelihood untuk 3 observasi Poisson {2, 0, 4}.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model data tersensor atau likelihood parsial survival.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi komponen tengah rumus Bayes Bab 1 dan pasangan langsung prior Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai likelihood pada berbagai θ dan mengharapkan totalnya sama dengan 1.</p>

  </details>

  <details>
  <summary><h3>B. Stabilitas numerik melalui log-likelihood</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah stabilitas numerik melalui log-likelihood.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan logaritma alami ℓ(θ) = ln L(θ;y) guna mencegah underflow numerik pada ukuran sampel besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi hasil kali menjadi penjumlahan</li>
    <li>Pencegahan angka mendekati nol di komputer (underflow)</li>
    <li>Trik log-sum-exp saat menormalisasi grid posterior</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ℓ(θ) = ∑ᵢ₌₁ⁿ ln p(yᵢ|θ); saat normalisasi, kurangi nilai maksimum M = max ℓ(θ) terlebih dahulu agar exp(ℓ−M) ≤ 1 (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil logaritma alami tiap faktor peluang. 2. Jumlahkan seluruh data. 3. Tambahkan log-prior untuk mendapat log-posterior tak ternormalisasi. 4. Kurangi konstanta maksimum sebelum dieksponensialkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 1.000 data koin dengan p=0,5, L(0,5) ≈ 0,5¹⁰⁰⁰ ≈ 10⁻³⁰¹ (mendekati batas bawah float64), sementara ℓ(0,5) = −693,15 sangat aman dihitung. Latihan: tulis bentuk log-likelihood bagi distribusi Normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi numerik Newton-Raphson atau L-BFGS secara kode.</p>

  <h4>Keterkaitan</h4>
  <p>Dipergunakan secara praktis pada hampiran grid posterior Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan ratusan peluang kecil langsung di spreadsheet hingga hasilnya terbulatkan menjadi 0,0000.</p>

  </details>

  <details>
  <summary><h3>C. Statistik cukup (sufficient statistic) dan penyederhanaan data</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah statistik cukup (sufficient statistic) dan penyederhanaan data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali ringkasan data minimal yang menyimpan seluruh informasi likelihood mengenai parameter θ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Binomial: hanya butuh (k, n)</li>
    <li>Normal σ diketahui: hanya butuh (x̄, n)</li>
    <li>Mengapa urutan munculnya data i.i.d. tidak mengubah posterior</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika p(y|θ) = g(T(y),θ)h(y), maka π(θ|y) ∝ g(T(y),θ)π(θ) hanya bergantung pada statistik cukup T(y) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan likelihood ke bagian yang memuat θ dan bagian konstan terhadap θ. 2. Identifikasi ringkasan T(y). 3. Periksa apakah data mentah masih diperlukan untuk memeriksa asumsi model (independen/normal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data 20 lemparan koin [1,0,0,1,…] selalu memberi posterior identik asalkan k=6 dan n=20; namun urutan tetap penting untuk mengecek apakah lemparan tidak saling bebas. Latihan: sebutkan statistik cukup bagi model Poisson(λ).</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema faktorisasi Fisher-Neyman lengkap dipelajari pada buku inferensi teoretis lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan perhitungan langsung pada model sekawan Bab 6 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan pola urutan/pencilan data mentah semata karena posterior hanya memakai statistik cukup.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan kekuatan likelihood dengan ukuran sampel n</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah hubungan kekuatan likelihood dengan ukuran sampel n.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bagaimana ketajaman puncak fungsi kemungkinan mengendalikan laju dominasi data terhadap prior.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyempitan kurva likelihood berbanding 1/√n</li>
    <li>Komparasi n=5 vs n=50 vs n=500 pada prior yang sama</li>
    <li>Kapan likelihood datar dan prior mendominasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sampel kecil, lebar likelihood sebanding dengan prior sehingga posterior merupakan kompromi; pada n besar, likelihood tajam mendominasi (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung presisi data (mis. n/σ² untuk normal). 2. Bandingkan dengan presisi prior (1/τ₀²). 3. Rasio bobot data adalah (n/σ²) / (n/σ² + 1/τ₀²). 4. Tafsirkan arah tarikan rerata posterior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan τ₀=4 dan σ=6, presisi prior = 0,0625. Saat n=4, bobot data 64%; saat n=16, bobot data 88%; saat n=100, bobot data 98%. Latihan: cari n agar bobot data tepat 50%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup informasi Fisher ekspektasi penuh untuk model non-eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan intuitif menuju penaksiran pengaruh prior di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira prior selalu merusak hasil penelitian meskipun ukuran sampel data sudah ratusan atau ribuan.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan spesifikasi likelihood dan dampaknya pada posterior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah kesalahan spesifikasi likelihood dan dampaknya pada posterior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mewaspadai asumsi yang melekat dalam likelihood seperti independensi, normalitas, dan tidak adanya overdispersi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Akibat korelasi antar-pengamatan (pseudo-replication)</li>
    <li>Akibat ekor tebal atau pencilan pada likelihood normal</li>
    <li>Pemeriksaan kesesuaian model secara jujur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Posterior Bayes bersifat kondisional terhadap model p(y|θ); spesifikasi likelihood yang keliru menghasilkan posterior yang presisi namun meleset (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau kembali mekanisme lahirnya data (hitung, biner, waktu, kontinu). 2. Cek apakah observasi benar-benar independen. 3. Uji apakah varians data sesuai asumsi model (mis. Poisson menuntut rerata = varians).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 20 pasien sama diukur 5 kali lalu dianggap 100 data independen, likelihood terlalu tajam sehingga selang kredibel menyempit secara semu. Latihan: sebutkan dampak satu pencilan besar terhadap likelihood normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengembangan model robust Student-t dan model hierarkis berada di luar tingkat pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin diagnostik model menuju prediksi posterior di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Terlalu fokus memperdebatkan pilihan prior sambil membiarkan asumsi likelihood yang jelas melanggar struktur data.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Membentuk dan Menghitung Distribusi Posterior</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara memperoleh distribusi posterior baik secara eksak analitik (model sederhana) maupun numerik lewat hampiran grid saat solusi tertutup tidak tersedia.</p>

  <details>
  <summary><h3>A. Anatomi distribusi posterior sebagai kompromi berbobot</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah anatomi distribusi posterior sebagai kompromi berbobot.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif bagaimana posterior menempatkan pusatnya di antara prior dan bukti sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bobot proporsional terhadap ketepatan (presisi) masing-masing</li>
    <li>Mengapa posterior selalu lebih sempit daripada prior pada model normal</li>
    <li>Visualisasi tiga kurva: prior, likelihood terskala, posterior</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada model sekawan, rerata posterior = w·estimasi_data + (1−w)·rerata_prior dengan 0 &lt; w &lt; 1 (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot prior dan likelihood pada sumbu parameter θ yang sama. 2. Identifikasi wilayah tumpang tindih keduanya. 3. Periksa apakah pusat posterior berada di antara kedua puncak. 4. Hitung ukuran penyusutan (shrinkage) dari data ke prior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kampanye iklan daring, prior Beta(3,12) berpusat di 0,200; data klik 12/40 berpusat di 0,300; posterior Beta(15,40) berpusat di 0,273 — tepat di antara 0,200 dan 0,300. Latihan: hitung bobot data w pada contoh ini (40/(15+40)=0,727).</p>

  <h4>Batas Cakupan</h4>
  <p>Fenomena multi-modal non-konveks hanya disinggung singkat sebagai motivasi komputasi lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2–3 menuju contoh analitik Bab 5–7. Rujukan utama: (Gelman et al., 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rerata posterior harus selalu tepat berada di tengah-tengah antara rerata prior dan proporsi sampel.</p>

  </details>

  <details>
  <summary><h3>B. Metode hampiran grid (grid approximation) satu parameter</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah metode hampiran grid (grid approximation) satu parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun posterior numerik pada kisi berhingga titik θ untuk prior maupun likelihood sembarang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah diskretisasi domain θ menjadi G titik</li>
    <li>Evaluasi prior dan likelihood pada tiap titik kisi</li>
    <li>Normalisasi jumlah menjadi 1 sehingga mudah dihitung selang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>π_grid(θ_g|y) = [π(θ_g)p(y|θ_g)] / ∑_{j=1}^G [π(θ_j)p(y|θ_j)] untuk g = 1, …, G (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rentang dan kerapatan kisi (mis. G=100 titik pada [0,1]). 2. Hitung prior dan likelihood (atau dalam skala log). 3. Normalisasi hingga jumlah = 1. 4. Gunakan bobot diskret untuk menghitung rerata dan kuantil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk k=6, n=20 dengan prior tak sekawan (segitiga atau terpotong [0,05; 0,60]), kisi 100 titik memberi hasil akurat hingga 3 desimal tanpa integral rumit. Latihan: sebutkan batas metode grid saat jumlah parameter d ≥ 4 (kutukan dimensi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritma MCMC (Metropolis-Hastings/HMC) secara pemrograman.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan alat hitung universal saat prior tidak cocok dengan keluarga sekawan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kisi terlalu kasar (mis. hanya 5 titik) sehingga memotong puncak posterior yang sempit.</p>

  </details>

  <details>
  <summary><h3>C. Mengambil sampel acak dari posterior grid untuk meringkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengambil sampel acak dari posterior grid untuk meringkas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah tabel peluang posterior grid menjadi ribuan sampel simulasi θ^(s) yang mudah dianalisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penarikan ulang terbobot sesuai massa peluang posterior</li>
    <li>Menghitung peluang P(θ &gt; c|y) cukup dengan proporsi sampel</li>
    <li>Kemudahan meneruskan sampel θ^(s) ke prediksi data baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(θ &gt; c|y) ≈ (1/S) ∑_{s=1}^S I(θ^(s) &gt; c) untuk S sampel besar dari posterior (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangkitkan S = 10.000 sampel dari titik kisi berbobot posterior. 2. Hitung proporsi sampel yang memenuhi kondisi (mis. θ &gt; 0,25). 3. Hitung rerata, median, dan kuantil 2,5% serta 97,5% langsung dari sampel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari Beta(12,23) (kasus konversi kampanye daring, rerata 0,343), sekitar 88% massa peluang berada di atas 0,25 dan 95% CrI berada di [0,197; 0,506]. Dengan sampel simulasi, menghitung peluang fungsi rumit seperti θ/(1−θ) (odds) sama mudahnya. Latihan: jelaskan sumber galat Monte Carlo saat S hanya 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode diagnosa rantai Markov (R-hat, ESS) tidak diperlukan pada sampel independen grid.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8 (ringkasan posterior) dan Bab 10 (simulasi prediktif).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil sampel tanpa memperhitungkan bobot peluang posterior sehingga hanya meniru rentang kisi.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi kewajaran posterior dan konsistensi batas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah verifikasi kewajaran posterior dan konsistensi batas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan distribusi posterior valid (non-negatif, terintegrasi 1, berada di domain parameter sah).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan batas domain (mis. p ∈ [0,1], σ &gt; 0)</li>
    <li>Pengecekan stabilitas numerik terhadap resolusi grid G</li>
    <li>Perbandingan hasil grid terhadap rumus analitik untuk uji kode</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji resolusi: jika G digandakan dari 100 ke 200, perubahan rerata dan batas 95% CrI harus sangat kecil (&lt; 0,002) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek jumlah bobot posterior ≈ 1,0000. 2. Cek apakah nilai parameter melanggar domain. 3. Bandingkan dengan rumus Beta-Binomial bila prior sekawan dipakai. 4. Tingkatkan G bila kurva tampak patah-patah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji daya tahan baterai dengan prior Beta(2,18) dan temuan gagal awal k=4 dari n=25, hasil grid G=200 memberi rerata 0,133 — tepat cocok dengan rumus eksak 6/45. Latihan: deteksi mengapa kisi θ ∈ [0, 1] dengan G=10 gagal pada n=1000, k=500.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian formal konvergensi kuadratur Gauss.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah audit hitung sebelum merangkum posterior pada Bab 8. Rujukan utama: (Gelman et al., 2013; McElreath, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil grid tanpa pernah mengecek apakah puncak posterior jatuh tepat di ujung batas kisi.</p>

  </details>

  <details>
  <summary><h3>E. Membandingkan solusi eksak sekawan, grid, dan hampiran normal</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan solusi eksak sekawan, grid, dan hampiran normal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode komputasi posterior paling tepat berdasarkan bentuk model dan ketersediaan waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan solusi tertutup sekawan (cepat, eksak, intuitif)</li>
    <li>Kelebihan grid (fleksibel untuk 1–2 parameter)</li>
    <li>Kapan hampiran normal (Laplace) cukup memadai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada satu parameter dengan prior datar dan n besar, π(θ|y) ≈ N(θ_MAP, I_obs(θ_MAP)⁻¹) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah pasangan prior-likelihood bersifat sekawan (Bab 5). 2. Jika tidak dan parameter ≤ 2, gunakan hampiran grid. 3. Jika n sangat besar dan posterior simetris, hampiran Laplace dapat dipakai. 4. Validasi hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Beta(8,22) masih sedikit miring kanan (rerata 0,267 vs modus 0,250), sehingga solusi eksak atau grid lebih akurat daripada hampiran normal simetris. Latihan: tentukan metode terbaik untuk model dua proporsi independen.</p>

  <h4>Batas Cakupan</h4>
  <p>Variational inference dan HMC tidak dibahas di tingkat pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi mulus ke konsep prior sekawan di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hampiran normal pada data Binomial dengan k=0 sehingga selang kredibel menghasilkan peluang negatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Prior Sekawan (Conjugate Priors)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep keluarga prior sekawan di mana posterior tetap berada pada keluarga distribusi yang sama dengan prior, sehingga pembaruan cukup dilakukan dengan memperbarui hyperparameter.</p>

  <details>
  <summary><h3>A. Definisi dan keuntungan matematis keluarga sekawan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah definisi dan keuntungan matematis keluarga sekawan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa pasangan prior-likelihood tertentu menghasilkan bentuk posterior tertutup yang sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti penutupan keluarga distribusi di bawah perkalian likelihood</li>
    <li>Interpretasi hyperparameter prior sebagai pseudo-data</li>
    <li>Penghematan komputasi dan kejernihan intuisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga F sekawan terhadap likelihood L bila π ∈ F ⇒ π(·|y) ∈ F (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kernel prior dan kernel likelihood. 2. Gabungkan pangkat dan eksponen variabel θ yang sama. 3. Kenali keluarga distribusi yang dihasilkan. 4. Baca aturan pembaruan hyperparameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pasangan Beta dan Binomial menghasilkan posterior Beta; pasangan Normal dan Normal (σ diketahui) menghasilkan posterior Normal. Latihan: cek apakah prior Seragam U(0,1) termasuk kasus khusus keluarga Beta.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema umum keluarga eksponensial (Pitman-Koopman-Darmois).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi payung teori untuk Beta-Binomial (Bab 6) dan Normal-Normal (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira prior sekawan dipilih semata demi kemudahan tanpa peduli apakah bentuknya sesuai pengetahuan domain.</p>

  </details>

  <details>
  <summary><h3>B. Katalog empat pasangan sekawan utama tingkat pengantar</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah katalog empat pasangan sekawan utama tingkat pengantar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali peta pasangan prior-likelihood-posterior untuk data biner, cacahan, rerata, dan varians.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beta–Binomial untuk proporsi p</li>
    <li>Gamma–Poisson untuk laju kejadian λ</li>
    <li>Normal–Normal untuk rerata μ (σ diketahui)</li>
    <li>Inverse-Gamma–Normal untuk varians σ² (μ diketahui)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gamma(α,β) + ∑yᵢ (n data Poisson) → Gamma(α + ∑yᵢ, β + n) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali tipe data pengamatan (biner, hitung, kontinu). 2. Pilih baris katalog sekawan yang cocok. 3. Catat konvensi laju (rate) vs skala (scale) pada Gamma sebelum menghitung. 4. Perbarui hyperparameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prior laju keluhan harian λ ~ Gamma(2,1) (rerata 2/hari); selama 5 hari diamati 15 keluhan → posterior Gamma(17, 6) dengan rerata 2,83/hari. Latihan: hitung rerata posterior untuk prior Gamma(4,2) dengan hasil yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Model Dirichlet-Multinomial multivariat tidak dibahas mendalam di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi gambaran menyeluruh sebelum pendalaman khusus Bab 6 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar parameter skala (scale) dan parameter laju (rate) pada distribusi Gamma di perangkat lunak.</p>

  </details>

  <details>
  <summary><h3>C. Mengartikan hyperparameter prior sebagai pengamatan semu</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengartikan hyperparameter prior sebagai pengamatan semu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur besarnya pengaruh prior terhadap posterior dalam satuan jumlah pengamatan equivalen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beta(α,β) setara α−1 sukses dan β−1 gagal (atau α+β total)</li>
    <li>Gamma(α,β) setara α kejadian dalam β unit waktu</li>
    <li>Normal(μ₀, τ₀²) setara σ²/τ₀² pengamatan fiktif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sampel ekuivalen Normal: n₀ = σ² / τ₀²; jika τ₀ = σ, prior hanya bernilai 1 pengamatan (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ukuran sampel ekuivalen n₀ dari hyperparameter prior. 2. Bandingkan n₀ dengan ukuran sampel data aktual n. 3. Evaluasi rasio n₀/(n₀+n) untuk mengetahui persentase bobot prior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus σ=6 dan τ₀=4, n₀ = 36/16 = 2,25 pengamatan; dengan n=16 data aktual, prior menyumbang 2,25/18,25 = 12,3% bobot. Latihan: cari nilai τ₀ agar n₀ tepat bernilai 9 saat σ=6.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi ini khusus untuk model sekawan satu parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca memeriksa kekuatan prior secara kritis di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan prior Beta(50,50) secara ceroboh pada sampel kecil n=10 sehingga prior menguasai 91% keputusan.</p>

  </details>

  <details>
  <summary><h3>D. Fleksibilitas keluarga sekawan dan batasnya</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah fleksibilitas keluarga sekawan dan batasnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui kapan keluarga sekawan terlalu kaku (mis. keyakinan bimodal atau terpotong) sehingga perlu beralih ke grid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh keyakinan dua puncak (bimodal) yang tidak dapat diwakili satu Beta</li>
    <li>Penggunaan campuran prior sekawan (mixture of conjugate priors)</li>
    <li>Peralihan praktis ke grid approximation</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Campuran ∑ wⱼ πⱼ(θ) dari prior sekawan tetap menghasilkan campuran posterior sekawan dengan bobot yang diperbarui oleh bukti marjinal pⱼ(y) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambarkan bentuk keyakinan awal yang sesungguhnya. 2. Jika unimodal halus, gunakan sekawan tunggal. 3. Jika bimodal atau berbatas tegas, gunakan campuran atau grid. 4. Bandingkan kedua hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang teknisi yakin mesin berada di kondisi 'prima' (cacat ≈ 2%) atau 'aus' (cacat ≈ 25%), satu kurva Beta tidak memadai — gunakan campuran dua Beta atau grid. Latihan: beri contoh situasi lain yang memunculkan prior bimodal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan algoritma EM untuk model campuran.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga agar pembaca tidak memaksakan model sekawan secara membabi buta.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong kurva prior dengan angka sembarang tanpa menormalisasi ulang bobot peluangnya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat memodifikasi dan mengenali pasangan sekawan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan cepat memodifikasi dan mengenali pasangan sekawan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kecepatan identifikasi aturan pembaruan parameter dari bentuk aljabar kernel posterior.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyederhanaan kernel Beta(α−1, β−1) × p^k(1−p)^{n−k}</li>
    <li>Penyederhanaan kernel eksponensial kuadrat Normal</li>
    <li>Pemeriksaan cepat dimensi satuan parameter</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus pada bagian yang memuat θ: untuk p, gabungkan eksponen p dan (1−p); untuk λ, gabungkan eksponen λ dan koefisien −λ (Bayes, 1763).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis perkalian kernel prior dan likelihood. 2. Kelompokkan seluruh suku dengan variabel θ. 3. Abaikan konstanta murni. 4. Cocokkan bentuk akhir dengan katalog distribusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kernel λ^{3}e^{−2λ} dikali λ^{5}e^{−4λ} menjadi λ^{8}e^{−6λ} → Gamma(9, 6) karena pangkat Gamma adalah α−1. Latihan: kenali distribusi posterior untuk prior p⁴(1−p)⁴ dengan 3 sukses dari 10 percobaan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup satu parameter skalar; prior konjugat multivariat Normal-Wishart berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan mengantar langsung ke pembahasan penuh Beta-Binomial di Bab 6. Rujukan utama: (Gelman et al., 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan +1 saat membaca parameter α dari pangkat λ^{α−1} pada distribusi Gamma.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Model Posterior Beta-Binomial</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas secara mendalam kasus Bayes paling populer bagi proporsi θ ∈ [0,1]: pembaruan prior Beta(α₀,β₀) dengan data Binomial(n,k) menjadi posterior Beta(α₀+k, β₀+n−k).</p>

  <details>
  <summary><h3>A. Sifat bentuk, rerata, modus, dan varians distribusi Beta</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah sifat bentuk, rerata, modus, dan varians distribusi Beta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguasai karakteristik geometris Beta(α,β) agar dapat memilih prior dan membaca posterior dengan tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rerata α/(α+β) dan modus (α−1)/(α+β−2) untuk α,β &gt; 1</li>
    <li>Varians αβ / [(α+β)²(α+β+1)]</li>
    <li>Bentuk khusus: Beta(1,1) seragam, Beta(0,5; 0,5) Jeffreys</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk θ ~ Beta(α,β): E(θ) = α/(α+β); Mode(θ) = (α−1)/(α+β−2) (α,β&gt;1); Var(θ) = αβ/[(α+β)²(α+β+1)] (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah parameter n_eff = α+β. 2. Hitung rerata dan varians. 3. Periksa kemencengan dengan membandingkan rerata terhadap modus. 4. Pastikan kedua parameter bernilai positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Beta(2,8) memiliki E=0,20, Mode=1/8=0,125, dan SD=√(16/(100×11))=0,121 — jelas miring ke kanan. Latihan: hitung E, Mode, dan SD untuk Beta(8,22).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi Beta B(α,β) = Γ(α)Γ(β)/Γ(α+β) via integral Euler.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar komputasi seluruh contoh proporsi pada Bab 6, 9, 10, 13, dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus modus (α−1)/(α+β−2) ketika α ≤ 1 atau β ≤ 1 (modus justru berada di batas 0 atau 1).</p>

  </details>

  <details>
  <summary><h3>B. Aturan pembaruan Beta(α₀,β₀) + Binomial(n,k) → Beta(α₁,β₁)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah aturan pembaruan Beta(α₀,β₀) + Binomial(n,k) → Beta(α₁,β₁).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung parameter posterior eksak untuk proporsi sukses/cacat beserta ringkasan pusat dan sebaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>α₁ = α₀ + k (sukses) dan β₁ = β₀ + (n − k) (gagal)</li>
    <li>Rerata posterior sebagai rata-rata tertimbang prior dan proporsi sampel</li>
    <li>Penyempitan simpangan baku posterior seiring membesarnya n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E(θ|k,n) = [(α₀+β₀)/(α₀+β₀+n)]·m₀ + [n/(α₀+β₀+n)]·(k/n) (Bayes, 1763; Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan α₀, β₀ dari prior. 2. Hitung k (kejadian target) dan n−k (komplemen). 3. Tambahkan untuk memperoleh α₁ dan β₁. 4. Hitung rerata, modus, simpangan baku, dan 95% selang kredibel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prior Beta(2,8) (E=0,20) mendapat data k=6 cacat dari n=20 unit (p̂=0,30). Posterior: Beta(8,22), E=8/30=0,267, Mode=7/28=0,250, 95% CrI [0,127; 0,435]. Latihan: perbarui lagi jika ditemukan 3 cacat dari 10 unit baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika n percobaan saling bebas dengan peluang θ konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus acuan utama untuk selang kredibel (Bab 9) dan prediksi Beta-Binomial (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan total n (bukan n−k) ke parameter β₀ sehingga menghitung gagal dua kali.</p>

  </details>

  <details>
  <summary><h3>C. Menangani kasus ekstrem nol kejadian (k = 0) atau semua kejadian (k = n)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menangani kasus ekstrem nol kejadian (k = 0) atau semua kejadian (k = n).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan keunggulan pendekatan Bayes dalam memberi estimasi proporsi halus saat proporsi sampel klasik menjadi 0 atau 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan selang Wald klasik saat k=0 (batas [0, 0])</li>
    <li>Peran Beta(1,1) menghasilkan posterior Beta(1, n+1) — aturan suksesi Laplace</li>
    <li>Aturan praktis batas atas 95% saat k=0</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan prior Beta(1,1) dan k=0 dari n uji: θ|y ~ Beta(1, n+1), sehingga E(θ|y) = 1/(n+2) dan P(θ &gt; c|y) = (1−c)^{n+1} (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan prior lemah yang sah (seperti Beta(1,1)). 2. Bentuk posterior Beta(1, n+1). 3. Cari kuantil 95% satu sisi atas U = 1 − 0,05^{1/(n+1)}. 4. Bandingkan dengan pendekatan aturan tiga (3/n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 0 cacat ditemukan pada n=20 uji, prior Beta(1,1) memberi posterior Beta(1,21) dengan rerata 0,045 dan batas atas 95% satu sisi 1 − 0,05^{1/21} = 0,133 (≈ 2,7/20). Latihan: hitung batas atas 95% satu sisi bila n=50 dan k=0.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan eksak dengan selang Clopper-Pearson dibahas ringkas sebagai rujukan.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai praktis Bayes dalam uji keandalan dan kontrol kualitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tingkat cacat populasi 'pasti nol' hanya karena k=0 pada sampel kecil n=20.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung peluang hipotesis arah P(θ &gt; θ₀|y) secara langsung</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung peluang hipotesis arah P(θ &gt; θ₀|y) secara langsung.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan fungsi distribusi kumulatif Beta untuk menjawab pertanyaan keputusan langsung mengenai proporsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara P(θ &gt; θ₀|y) dan nilai-p klasik</li>
    <li>Evaluasi batas ambang risiko (mis. laju cacat melampaui 25%)</li>
    <li>Rasio peluang posterior (posterior odds)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(θ &gt; θ₀|y) = 1 − F_{Beta(α₁,β₁)}(θ₀); Odds_post = P(θ&gt;θ₀|y) / P(θ≤θ₀|y) (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ambang keputusan θ₀ sesuai batas toleransi. 2. Evaluasi luas ekor kanan distribusi Beta posterior di atas θ₀. 3. Hitung pula rasio odds jika dibandingkan dengan prior odds. 4. Laporkan peluang eksaknya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus Beta(8,22), peluang bahwa laju cacat sebenarnya melebihi θ₀=0,30 adalah sekitar 0,324 (32,4%). Bandingkan dengan prior Beta(2,8) yang memiliki P(θ&gt;0,30)≈0,196. Latihan: tafsirkan arti praktis angka 32,4% bagi manajer mutu.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji titik nol presisi H₀: θ = θ₀ membutuhkan Bayes factor (Kass &amp; Raftery, 1995), bukan sekadar ekor Beta.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan tafsiran Bayes vs klasik di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut peluang posterior P(θ &gt; 0,30|y) = 0,324 sebagai nilai-p statistik uji klasik.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan beberapa prior Beta terhadap satu data</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah ringkasan perbandingan beberapa prior Beta terhadap satu data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat secara langsung dampak pilihan prior seragam, Jeffreys, optimistik, dan pesimistik pada data k=6, n=20.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beta(1,1) seragam: posterior Beta(7,15), E=0,318</li>
    <li>Beta(0,5; 0,5) Jeffreys: posterior Beta(6,5; 14,5), E=0,310</li>
    <li>Beta(2,8) informatif: posterior Beta(8,22), E=0,267</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih antar-rerata posterior mengecil cepat begitu n meningkat melampaui ukuran sampel ekuivalen prior (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel 4 baris (Seragam, Jeffreys, Informatif Rendah, Informatif Tinggi). 2. Hitung α₁, β₁, rerata, dan 95% CrI untuk tiap baris. 3. Periksa apakah keputusan operasional tetap konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data k=6, n=20, baik prior seragam (E=0,318) maupun Jeffreys (E=0,310) sangat berdekatan; hanya prior pesimistik kuat yang menarik ke bawah. Latihan: ulangi tabel yang sama untuk data lebih besar k=60, n=200.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas hierarki Beta-Binomial multi-pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembuka konkret analisis sensitivitas prior pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah prior di tengah jalan hanya untuk mendapatkan rerata posterior yang sesuai keinginan.</p>

  </details>


  <details>
  <summary><h3>F. Pemilihan prior Beta berbasis kuantil dan keyakinan pakar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih penerjemahan penilaian kuantil dari pakar domain menjadi parameter bentuk (α, β) distribusi prior Beta sebelum data diamati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan pasangan parameter prior Beta(α, β) yang konsisten dengan median atau persentil atas yang dinyatakan pakar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan pendekatan rerata-konsentrasi versus pencocokan kuantil</li>
    <li>Pemeriksaan peluang ekor atas sebagai uji kewajaran prior (prior predictive check)</li>
    <li>Perbandingan keketatan Beta(2,6), Beta(2.5,7.5), dan Beta(3,9) pada rerata sama 0,25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencocokan kuantil mencari (α, β) sehingga CDF Beta memenuhi F(q₁; α, β) ≈ p₁ dan F(q₂; α, β) ≈ p₂, dengan ukuran contoh efektif n₀ = α + β (Gelman et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan dua target dari pakar: misalnya titik pusat sekitar 0,25 dan peluang di bawah 0,50 di atas 93%. 2. Pilih kandidat awal dengan rasio α/(α+β) = 0,25. 3. Hitung P(p &lt; 0,50) dan simpangan baku σ = √[αβ / ((α+β)²(α+β+1))]. 4. Sesuaikan n₀ hingga sebaran ekor mencerminkan keyakinan pakar tanpa terlalu kaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rerata 0,25: Beta(2,6) memberi σ = 0,1443 dan P(p &lt; 0,50) = 0,9375; Beta(2.5,7.5) memberi σ = 0,1306 dan P(p &lt; 0,50) = 0,9550; Beta(3,9) memberi σ = 0,1201 dan P(p &lt; 0,50) = 0,9673. Latihan: pilih prior paling sesuai jika seorang analis vaksin meyakini peluang kejadian ikutan tidak mungkin melampaui 0,50 (≈96–97% yakin).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada prior Beta tunggal untuk satu proporsi; elisitasi prior multivariat Dirichlet dan model hierarki dibahas pada buku lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemilihan prior pada Bab 2 dan langsung dipakai saat menetapkan sensitivitas prior pada Bab 19 (Gelman et al., 2013; McElreath, 2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih prior Beta terlalu besar (misalnya Beta(50,150)) hanya karena cocok dengan rerata tanpa memeriksa bahwa bobot semunya akan menenggelamkan data lapangan berukuran kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Model Posterior Normal-Normal (Ragam Diketahui)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pembaruan Bayes untuk parameter rerata μ ∈ ℝ ketika simpangan baku data σ diketahui dan prior berdistribusi Normal N(μ₀, τ₀²).</p>

  <details>
  <summary><h3>A. Aturan pembaruan presisi pada model Normal-Normal</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah aturan pembaruan presisi pada model Normal-Normal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hyperparameter posterior (μ₁, τ₁²) memakai penjumlahan presisi prior dan presisi data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi presisi κ = 1/varians</li>
    <li>Presisi posterior adalah jumlah presisi prior dan presisi data</li>
    <li>Rerata posterior sebagai rata-rata tertimbang presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>κ₀ = 1/τ₀², κ_d = n/σ², τ₁² = 1/(κ₀ + κ_d), dan μ₁ = (κ₀μ₀ + κ_d x̄)/(κ₀ + κ_d) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung presisi prior κ₀ = 1/τ₀². 2. Hitung presisi data κ_d = n/σ². 3. Jumlahkan untuk memperoleh κ₁ = κ₀ + κ_d dan τ₁ = 1/√κ₁. 4. Hitung μ₁ dan 95% selang kredibel μ₁ ± 1,96τ₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prior N(50; 4²) (κ₀=0,0625), σ=6, n=16, x̄=53,5 (κ_d=16/36=0,4444). Diperoleh κ₁=0,5069, τ₁=1,40, μ₁=53,07, 95% CrI [50,32; 55,82]. Latihan: hitung ulang jika τ₀=2 (prior lebih ketat).</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus ragam σ² tak diketahui (Normal-Inverse-Gamma / Student-t posterior) hanya dicatat sebagai ekstensi lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Beta-Binomial (Bab 6) sebagai pilar utama parameter kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan simpangan baku langsung alih-alih menjumlahkan kebalikan varians (presisi).</p>

  </details>

  <details>
  <summary><h3>B. Interpretasi penyusutan (shrinkage) rerata posterior ke prior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah interpretasi penyusutan (shrinkage) rerata posterior ke prior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur seberapa besar estimasi rerata ditarik dari x̄ menuju μ₀ berdasarkan kekuatan relatif prior dan sampel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor penyusutan B = κ₀/(κ₀ + κ_d)</li>
    <li>Sifat τ₁ &lt; min(τ₀, σ/√n)</li>
    <li>Mengapa informasi baru selalu mengurangi ketidakpastian di model normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ₁ = (1−B)x̄ + Bμ₀; semakin besar n, B → 0 sehingga μ₁ → x̄ (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung faktor penyusutan B. 2. Hitung jarak tarikan B·(μ₀ − x̄). 3. Verifikasi bahwa τ₁ lebih kecil dari τ₀ maupun SE = σ/√n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus Subbab 7.A, B = 0,0625/0,5069 = 0,123 (penyusutan 12,3% dari 53,5 menuju 50,0 → 53,07). Simpangan baku posterior τ₁=1,40 lebih kecil daripada τ₀=4,0 maupun SE=1,50. Latihan: hitung B bila n=64.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyusutan pada model multilevel (partial pooling) berada di luar tingkat pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara analitis fenomena stabilisasi estimasi sampel kecil.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penambahan data bisa memperlebar τ₁ pada model Normal-Normal σ diketahui (sebenarnya τ₁ selalu menyusut monoton).</p>

  </details>

  <details>
  <summary><h3>C. Selang kredibel Normal dan peluang parameter melewati ambang</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah selang kredibel Normal dan peluang parameter melewati ambang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung selang kredibel dua sisi, batas satu sisi, dan peluang P(μ &gt; c|y) dari distribusi posterior N(μ₁, τ₁²).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang simetris μ₁ ± z_{α/2}τ₁</li>
    <li>Konversi peluang ambang melalui pembakuan Z = (c − μ₁)/τ₁</li>
    <li>Perbandingan dengan selang kepercayaan Z klasik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(μ &gt; c|y) = 1 − Φ((c − μ₁)/τ₁); 95% CrI = [μ₁ − 1,960τ₁; μ₁ + 1,960τ₁] (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ambang keputusan c. 2. Hitung z* = (c − μ₁)/τ₁. 3. Cari luas ekor kanan distribusi normal standar. 4. Laporkan peluang beserta selang kredibel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N(53,07; 1,40²), peluang μ &gt; 52 adalah 1 − Φ((52−53,07)/1,40) = 1 − Φ(−0,764) = 0,778 (77,8%). Latihan: hitung batas bawah 95% satu sisi untuk μ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila σ diduga dari sampel kecil (ekor menjadi lebih tebal seperti Student-t).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan komputasi normal Bab 7 ke penafsiran keputusan Bab 9 dan 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca nilai z* dari tabel normal secara terbalik sehingga peluang 77,8% dilaporkan sebagai 22,2%.</p>

  </details>

  <details>
  <summary><h3>D. Menangani konflik tajam antara prior dan data</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menangani konflik tajam antara prior dan data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis situasi ketika rerata data x̄ terletak jauh di luar ekor prior N(μ₀, τ₀²) sehingga menimbulkan keraguan model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Indikator konflik: |x̄ − μ₀| / √(τ₀² + σ²/n) &gt; 3</li>
    <li>Mengapa posterior berada di tengah kedua puncak yang tak satu pun cocok dengan data</li>
    <li>Langkah investigasi: cek kesalahan ukur, pergeseran proses, atau prior terlalu sempit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi prediktif prior untuk rerata sampel adalah x̄ ~ N(μ₀, τ₀² + σ²/n); z_konflik mengukur kejarangan data di bawah prior (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung SD prediktif prior √(τ₀² + σ²/n). 2. Hitung z_konflik = (x̄ − μ₀)/SD. 3. Bila |z_konflik| ≥ 3, hentikan interpretasi otomatis dan audit data maupun dasar prior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila prior N(50; 1²) sangat ketat namun n=16 memberi x̄=58 (σ=4), maka SD prediktif prior = √(1+1)=1,414 dan z_konflik = +5,66 — sinyal kuat adanya salah kalibrasi atau perubahan rezim! Latihan: hitung z_konflik pada contoh 7.A.</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi robust Cauchy/Student-t prior berada di luar tingkat pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kewaspadaan kritis agar tidak membutakan diri pada angka posterior.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melaporkan rata-rata kompromi μ₁ = 54 padahal baik prior maupun data sama-sama menolak angka 54.</p>

  </details>

  <details>
  <summary><h3>E. Contoh aplikasi kalibrasi timbangan dan pengukuran laboratorium</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah contoh aplikasi kalibrasi timbangan dan pengukuran laboratorium.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan model Normal-Normal pada data pengukuran fisik nyata dengan presisi instrumen terkalibrasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber nilai σ dari manual kalibrasi independen</li>
    <li>Integrasi sertifikat kalibrasi terdahulu sebagai prior</li>
    <li>Pelaporan hasil akhir lengkap dengan satuan fisik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi baku: μ|y ~ N(μ₁, τ₁²), dilengkapi satuan ukur asli (g, mL, mm, °C) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat σ dari sertifikat alat ukur. 2. Susun prior μ₀ dan τ₀ dari riwayat kontrol. 3. Hitung n pengukuran baru dan x̄. 4. Perbarui menjadi posterior dan evaluasi batas spesifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Timbangan dengan σ=0,02 g memiliki prior massa standar N(100,00; 0,03²). Setelah 9 pengukuran didapat x̄=100,035 g → κ₀=1.111, κ_d=22.500, τ₁=0,0065 g, μ₁=100,033 g. Latihan: hitung 95% CrI dan nilai risiko bila batas toleransi 100,05 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis ketidakpastian gabungan tipe A/B GUM ISO penuh berada di luar lingkup bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi dasar latihan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan satuan saat menghitung varians (mis. mencampur gram dengan miligram).</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Ringkasan Titik dan Sebaran Posterior</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pilihan ringkasan numerik tunggal dari posterior yang utuh — rerata, median, modus (MAP), simpangan baku, dan IQR — sesuai bentuk distribusi serta fungsi kerugian keputusan.</p>

  <details>
  <summary><h3>A. Membandingkan rerata, median, dan modus posterior (MAP)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan rerata, median, dan modus posterior (MAP).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih ukuran pusat posterior paling tepat ketika distribusi simetris versus menceng kuat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat optimal tiap ringkasan di bawah fungsi kerugian (kuadrat, mutlak, 0-1)</li>
    <li>Mengapa ketiganya identik pada posterior Normal</li>
    <li>Perbedaan nyata pada Beta miring atau Gamma</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rerata meminimalkan risiko kuadrat E[(θ−a)²|y]; median meminimalkan risiko mutlak E[|θ−a||y]; modus (MAP) memaksimalkan kepadatan (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kemencengan posterior lewat plot. 2. Jika simetris, gunakan rerata. 3. Jika menceng kuat, utamakan median (dan laporkan rentang). 4. Hindari menjadikan MAP satu-satunya ringkasan tanpa ukuran sebaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Beta(1, 11) (k=0, n=10 dengan prior seragam): Modus=0,000, Median=0,061, Rerata=0,083. Melaporkan hanya modus 0 akan menyesatkan! Latihan: bandingkan ketiga ukuran pada Beta(8,22).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian kalkulus optimasi fungsi kerugian Bayes tidak diturunkan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 6–7 sebelum memasuki selang kredibel Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan modus MAP = 0 pada distribusi sangat miring sebagai 'estimasi terbaik tanpa keraguan'.</p>

  </details>

  <details>
  <summary><h3>B. Ukuran ketidakpastian: simpangan baku posterior dan IQR</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah ukuran ketidakpastian: simpangan baku posterior dan IQR.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur lebar sebaran posterior secara konsisten baik dengan SD maupun rentang antarkuartil (IQR).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan SD posterior sesuai (bentuk mendekati lonceng)</li>
    <li>Kapan IQR = Q₃ − Q₁ lebih tahan pada ekor panjang</li>
    <li>Perbandingan SD posterior terhadap galat baku klasik SE</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IQR = F⁻¹(0,75) − F⁻¹(0,25); SD = √Var(θ|y) (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung SD dan IQR dari rumus eksak atau sampel posterior. 2. Bandingkan rasio IQR/SD (mendekati 1,349 bila mendekati normal). 3. Laporkan selalu pasangan pusat + sebaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada distribusi normal posterior N(53,07; 1,40²), SD=1,40 dan IQR=1,349×1,40=1,89. Pada Beta sangat miring, rasio ini dapat menyimpang jauh. Latihan: tafsirkan arti penurunan SD posterior dari 4,0 menjadi 1,40.</p>

  <h4>Batas Cakupan</h4>
  <p>Entropi diferensial sebagai ukuran ketidakpastian berada di luar tingkat pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar interpretasi lebar selang pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan rerata posterior tunggal tanpa pernah mencantumkan SD, IQR, atau selang kredibel.</p>

  </details>

  <details>
  <summary><h3>C. Meringkas posterior dari sampel simulasi (Monte Carlo)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah meringkas posterior dari sampel simulasi (Monte Carlo).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung seluruh statistik ringkasan termasuk fungsi transformasi g(θ) dari himpunan sampel θ^(1),…,θ^(S).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi langsung: odds, risiko relatif, kapasitas produksi</li>
    <li>Estimasi galat baku Monte Carlo (MCSE) bagi rerata</li>
    <li>Jumlah sampel S minimum agar kuantil ekor 2,5%/97,5% stabil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MCSE(rerata) = SD(θ)/√S; untuk ketelitian dua desimal pada ekor 95%, lazim dipakai S ≥ 4.000 sampel independen (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Transformasikan tiap sampel θ^(s) menjadi g(θ^(s)). 2. Hitung rerata, median, SD, dan kuantil langsung dari vektor g. 3. Pastikan S cukup besar agar hasil tidak berubah saat seed diganti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari sampel θ Beta(5,15) (rerata θ = 0,25), transformasi odds = θ/(1−θ) langsung menghasilkan sebaran odds posterior lengkap (rerata odds ≈ 0,357, lebih tinggi daripada odds dari rerata θ yakni 0,333). Latihan: sebutkan mengapa rerata odds ≠ odds dari rerata θ (ketaksamaan Jensen).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagnosa ESS efektif untuk rantai berkorelasi MCMC.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan pengambilan sampel dari Subbab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan rerata posterior θ langsung ke rumus nonlinier g(E[θ]) alih-alih menghitung E[g(θ)].</p>

  </details>

  <details>
  <summary><h3>D. Menghindari jebakan ringkasan tunggal pada posterior bimodal</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghindari jebakan ringkasan tunggal pada posterior bimodal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali mengapa rerata dan selang ekor-sama dapat jatuh di 'lembah peluang rendah' pada posterior dua puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ilustrasi visual posterior dua puncak terpisah</li>
    <li>Kegagalan rerata jatuh di daerah tak mungkin</li>
    <li>Solusi pelaporan bobot mode dan dua interval terpisah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika θ memiliki 50% massa di N(10,1) dan 50% di N(20,1), rerata = 15 terletak tepat di area kepadatan sangat rendah (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu periksa grafik kepadatan posterior sebelum meringkas. 2. Bila terlihat dua puncak jelas, pisahkan laporan menjadi mode 1 (bobot, pusat, lebar) dan mode 2. 3. Jangan memaksa satu angka rerata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model campuran sensor yang terkadang salah kalibrasi menghasilkan posterior bimodal; melaporkan satu rerata akan menyamarkan dua kondisi fisik berbeda. Latihan: sebutkan mengapa HPDI lebih tepat daripada ETI untuk posterior bimodal.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma klastering otomatis puncak multivariat tidak dicakup.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan ETI vs HPDI di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membaca tabel angka keluaran komputer tanpa memeriksa plot kepadatan posterior.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun tabel ringkasan posterior standar yang siap publikasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun tabel ringkasan posterior standar yang siap publikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh besaran utama (rerata, median, SD, 95% CrI, P(θ&gt;θ₀), prior) ke satu tabel rapi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom baku: Parameter, Prior, Rerata, Median, SD, 95% CrI, Peluang Arah</li>
    <li>Aturan pembulatan konsisten 2–3 angka bermakna</li>
    <li>Pencatatan satuan dan jumlah observasi n</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tabel posterior wajib menampilkan spesifikasi prior agar hasil dapat direproduksi (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun satu baris per parameter atau selisih. 2. Masukkan spesifikasi prior secara eksplisit. 3. Isi ukuran pusat, sebaran, dan selang. 4. Tambahkan catatan kaki singkat metode komputasi (analitik/grid/simulasi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris teladan: Proporsi cacat θ | Beta(2,8) | 0,267 | 0,263 | 0,079 | [0,127; 0,435] | P(θ&gt;0,30)=0,324 | n=20, k=6. Latihan: buat baris serupa untuk contoh Normal-Normal Bab 7.A.</p>

  <h4>Batas Cakupan</h4>
  <p>Format visual lanjutan paket Bayesplot/ArviZ berada di luar ruang lingkup.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi templat laporan resmi pada kajian kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang informasi prior dari tabel hasil sehingga pembaca tidak dapat memverifikasi asal angka.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Selang Kredibel dan Perbedaannya dengan Selang Kepercayaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas dua definisi selang kredibel — Equal-Tailed Interval (ETI) dan Highest Posterior Density Interval (HPDI) — serta menjelaskan perbedaan filosofis dan praktisnya dari selang kepercayaan klasik.</p>

  <details>
  <summary><h3>A. Selang berekor sama (ETI / Equal-Tailed Interval)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah selang berekor sama (ETI / Equal-Tailed Interval).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan selang kredibel (1−α) dengan memotong peluang α/2 di masing-masing ekor posterior.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kuantil F⁻¹(α/2) dan F⁻¹(1−α/2)</li>
    <li>Sifat invarian terhadap transformasi monoton (mis. θ ke log(θ))</li>
    <li>Kemudahan komputasi baik dari rumus maupun sampel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ETI_{1−α} = [Q_{α/2}(θ|y), Q_{1−α/2}(θ|y)] sehingga P(Q_{α/2} ≤ θ ≤ Q_{1−α/2}|y) = 1−α (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tingkat kredibilitas (mis. 95% → α = 0,05). 2. Cari kuantil bawah 0,025 dan atas 0,975 dari posterior. 3. Cek bahwa total massa di dalam selang tepat 95%. 4. Tafsirkan langsung sebagai peluang parameter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Beta(8,22), 95% ETI adalah [0,127; 0,435]: ada peluang posterior 95% bahwa laju cacat sebenarnya berada antara 12,7% dan 43,5%. Latihan: hitung batas 89% ETI untuk N(53,07; 1,40²).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pemilihan optimal tingkat α berbasis teori keputusan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan kembali posterior Beta-Binomial (Bab 6) dan Normal-Normal (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut selang 95% ETI pada distribusi sangat miring sebagai 'selang terpendek yang mungkin'.</p>

  </details>

  <details>
  <summary><h3>B. Selang kepadatan posterior tertinggi (HPDI / HPD Interval)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah selang kepadatan posterior tertinggi (HPDI / HPD Interval).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami HPDI sebagai selang terpendek yang memuat (1−α) massa posterior dengan kepadatan di dalam selalu ≥ di luar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi geometris pemotongan garis mendatar pada kurva kepadatan</li>
    <li>Kesamaan ETI dan HPDI pada distribusi simetris unimodal</li>
    <li>Keunggulan HPDI pada posterior miring tajam (mis. k=0)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HPDI_{1−α} = {θ : π(θ|y) ≥ c_α} di mana c_α dipilih agar ∫_{HPDI} π(θ|y)dθ = 1−α (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar kepadatan posterior. 2. Turunkan garis horizontal hingga luas daerah di atas garis mencapai 95%. 3. Untuk posterior miring dengan puncak di batas 0, HPDI selalu dimulai dari 0. 4. Bandingkan lebarnya dengan ETI.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Beta(1,21) (k=0, n=20), 95% ETI = [0,0012; 0,161], sedangkan 95% HPDI = [0,000; 0,133] — lebih pendek dan menyertakan nilai paling mungkin (0)! Latihan: jelaskan mengapa HPDI tidak invarian terhadap transformasi nonlinier.</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma pencarian numerik HPDI pada distribusi multivariat berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konsep ETI (Subbab 9.A) untuk distribusi miring dan bimodal.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai HPDI secara otomatis untuk laporan transformasi rasio tanpa menyadari batasnya berubah setelah dieksponensialkan.</p>

  </details>

  <details>
  <summary><h3>C. Mengontraskan selang kredibel Bayes vs selang kepercayaan klasik</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengontraskan selang kredibel Bayes vs selang kepercayaan klasik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara jernih mengapa hanya selang kredibel yang sah ditafsirkan sebagai peluang parameter berada di dalam rentang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Bayes: parameter acak, data tetap → P(L ≤ θ ≤ U | y) = 0,95</li>
    <li>Pernyataan klasik: parameter tetap, selang acak → 95% prosedur jangka panjang menangkap θ</li>
    <li>Kapan angka keduanya kebetulan hampir identik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang kepercayaan 95% tidak berarti P(θ ∈ [L,U]) = 0,95; hanya selang kredibel Bayes yang memberi probabilitas bersyarat langsung pada data yang telah diamati (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kerangka analisis yang digunakan. 2. Gunakan kalimat interpretasi yang sesuai kerangkanya (jangan dicampur). 3. Bila prior datar dan n besar, jelaskan bahwa kesamaan numerik tidak mengubah arti logis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji rata-rata suhu oven dengan prior datar dan n=100, kedua selang mungkin [178,2; 181,8]°C. Dalam laporan Bayes sah ditulis 'probabilitas posterior 95% bahwa μ berada di rentang itu'. Latihan: perbaiki kalimat klasik yang keliru menafsirkan CI.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kritik filosofis panjang antar-mazhab statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan perbedaan konseptual dari Buku 16 (selang kepercayaan klasik).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis istilah 'selang kepercayaan 95%' ketika sebenarnya memakai prior informatif Beta(2,8).</p>

  </details>

  <details>
  <summary><h3>D. Menggunakan region ekuivalensi praktis (ROPE) bersama selang kredibel</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan region ekuivalensi praktis (ROPE) bersama selang kredibel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan selang kredibel dengan rentang efek praktis dapat diabaikan (ROPE) untuk pengambilan keputusan bermakna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep ROPE [−δ, +δ] di sekitar nilai nol atau target</li>
    <li>Tiga keputusan: terima praktis (seluruh HPDI di dalam ROPE), tolak (seluruh di luar), belum pasti</li>
    <li>Menghindari keputusan biner pada efek sangat kecil namun presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika P(θ ∈ ROPE|y) tinggi (mis. &gt; 95%), bukti mendukung ketiadaan perbedaan praktis yang berarti (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan rentang ROPE berdasarkan kriteria teknis/klinis sebelum analisis. 2. Hitung massa posterior yang jatuh di dalam ROPE. 3. Bandingkan 95% HPDI terhadap batas ROPE. 4. Ambil keputusan tiga arah (bukan sekadar ya/tidak).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila target selisih dua proporsi dianggap setara dalam ROPE [−0,05; +0,05], posterior dengan 95% CrI [−0,061; +0,498] (Bab 19) tidak sepenuhnya berada di dalam maupun di luar ROPE → perlu data tambahan atau pertimbangan risiko. Latihan: tentukan ROPE untuk uji beda waktu siklus mesin.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas uji hipotesis titik presisi dengan Bayes factor secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kerangka keputusan praktis menuju Bab 11 dan Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan batas ROPE terlalu lebar setelah melihat data agar kesimpulan tampak setara.</p>

  </details>

  <details>
  <summary><h3>E. Memilih tingkat selang (80%, 89%, 95%) tanpa terjebak kebiasaan kaku</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih tingkat selang (80%, 89%, 95%) tanpa terjebak kebiasaan kaku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bahwa angka 95% merupakan konvensi historis dan mendorong pelaporan beberapa tingkat selang sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa McElreath (2020) memopulerkan 89% sebagai pengingat konvensi</li>
    <li>Visualisasi pita bertingkat (50% dan 95% CrI)</li>
    <li>Kapan batas 99% dibutuhkan pada keputusan keselamatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kestabilan numerik kuantil ekor lebih tinggi pada tingkat 80%–90% dibanding 95%–99% ketika memakai sampel simulasi terbatas (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih tingkat selang sesuai risiko keputusan (99% untuk keselamatan, 50%+95% untuk eksplorasi). 2. Jelaskan alasan pemilihan secara singkat. 3. Hindari mengubah tingkat selang demi menyembunyikan nilai nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Grafik posterior yang menggambar garis tebal 50% CrI di dalam garis tipis 95% CrI memberi gambaran bentuk kepadatan lebih utuh daripada satu rentang 95% saja. Latihan: hitung 50% dan 95% CrI untuk N(53,07; 1,40²).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kurva fungsi kepercayaan (confidence curves).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mengantar pembaca ke ramalan data baru di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selang 95% memiliki status hukum ilmiah mutlak dibanding 90% atau 99%.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Prediksi Bayes (Distribusi Prediktif Posterior)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara meramalkan data masa depan ỹ dengan mengintegralkan ketidakpastian parameter θ terhadap distribusi posterior — sehingga prediksi lebih realistis dan jujur daripada sekadar memasukkan estimasi titik.</p>

  <details>
  <summary><h3>A. Konsep distribusi prediktif posterior p(ỹ|y)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah konsep distribusi prediktif posterior p(ỹ|y).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa prediksi Bayes lebih lebar daripada prediksi plug-in karena ikut menghitung ketidakpastian parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integral rata-rata peluang data baru atas posterior</li>
    <li>Dua sumber ketidakpastian: acak bawaan (aleatoric) dan ketidakpastian parameter (epistemic)</li>
    <li>Visualisasi perbedaan plug-in vs prediktif posterior</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p(ỹ|y) = ∫ p(ỹ|θ)π(θ|y)dθ (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik θ^(s) dari posterior π(θ|y). 2. Untuk tiap θ^(s), simulasikan data baru ỹ^(s) dari p(ỹ|θ^(s)). 3. Kumpulkan seluruh ỹ^(s) menjadi distribusi prediktif posterior. 4. Hitung peluang dan selang prediksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prediksi nilai tinggi orang baru memiliki varians total σ² + τ₁², bukan sekadar σ²; semakin kecil n sampel awal, semakin besar tambahan τ₁². Latihan: jelaskan kapan prediksi plug-in mendekati prediksi Bayes.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prediksi deret waktu multi-langkah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan posterior parameter (Bab 6–7) ke aplikasi ramalan nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan rerata posterior θ̄ langsung ke rumus peluang data baru lalu menyebutnya distribusi prediktif posterior.</p>

  </details>

  <details>
  <summary><h3>B. Distribusi prediktif Beta-Binomial untuk batch inspeksi baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah distribusi prediktif Beta-Binomial untuk batch inspeksi baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang jumlah cacat ỹ pada m unit produksi berikutnya berdasarkan posterior Beta(α₁,β₁).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus eksak Beta-Binomial p(ỹ|m,α₁,β₁)</li>
    <li>Rerata prediksi m·α₁/(α₁+β₁) dan varians berlebih (overdispersion)</li>
    <li>Perbandingan dengan Binomial murni menggunakan p̂ tetap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>p(ỹ|m,α₁,β₁) = C(m,ỹ) B(α₁+ỹ, β₁+m−ỹ) / B(α₁,β₁); E(ỹ) = m·α₁/(α₁+β₁) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil α₁, β₁ dari posterior Bab 6. 2. Tetapkan ukuran batch baru m. 3. Evaluasi peluang tiap ỹ = 0,…,m (secara eksak atau simulasi). 4. Hitung peluang melampaui batas cacat toleransi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari posterior Beta(8,22) dan batch baru m=10 unit, rerata cacat prediksi adalah 2,67 unit dan peluang tepat 3 cacat adalah P(ỹ=3) = 0,223. Latihan: bandingkan lebar ekor dengan Binomial(10; 0,267).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model overdispersi regresi Beta-Binomial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teknis studi kasus pembaruan peluang cacat lini pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan distribusi Binomial(m, p̂) yang mengabaikan ketidakpastian p̂ sehingga meremehkan risiko batch buruk.</p>

  </details>

  <details>
  <summary><h3>C. Prediksi Normal-Normal untuk satu pengamatan baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah prediksi Normal-Normal untuk satu pengamatan baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rerata, simpangan baku prediktif, dan selang prediksi 95% bagi pengamatan masa depan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rerata prediksi tetap μ₁</li>
    <li>Varians prediksi σ_pred² = σ² + τ₁² (dua komponen terjumlah)</li>
    <li>Perbandingan selang kredibel rerata μ vs selang prediksi ỹ</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ỹ|y ~ N(μ₁, σ² + τ₁²) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil μ₁ dan τ₁ dari posterior Normal-Normal (Bab 7). 2. Tambahkan varians data σ² dan varians posterior τ₁². 3. Tarik akar kuadrat untuk mendapat σ_pred. 4. Hitung selang prediksi μ₁ ± 1,96σ_pred.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus Bab 7.A (μ₁=53,07, τ₁=1,40, σ=6,0): σ_pred = √(36 + 1,96) = 6,16, sehingga 95% selang prediksi satu unit baru adalah [41,00; 65,14] — jauh lebih lebar daripada 95% CrI rerata [50,32; 55,82]! Latihan: hitung batas bawah 95% prediksi satu sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus σ tak diketahui membutuhkan distribusi prediktif Student-t.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7 dan Bab 9 dengan prediksi individu.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan selang kredibel rerata [50,32; 55,82] sebagai rentang yang akan memuat 95% produk individu.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan prediktif posterior (posterior predictive check / PPC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemeriksaan prediktif posterior (posterior predictive check / PPC).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi apakah model yang telah diestimasi mampu mereproduksi fitur penting data yang sebenarnya diamati.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membandingkan data replikasi y_rep terhadap data aktual y</li>
    <li>Pemeriksaan rerata, varians, jumlah nol, dan nilai ekstrem</li>
    <li>Deteksi kegagalan model (mis. overdispersi pada data cacahan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai-p prediktif posterior: p_B = P(T(y_rep) ≥ T(y) | y) di sekitar 0,5 menandakan kecocokan fitur statistik T (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Simulasikan ratusan dataset replikasi y_rep dari p(ỹ|y). 2. Hitung statistik uji diagnostik (mis. maksimum, varians) pada setiap y_rep. 3. Bandingkan nilai aktual T(y) terhadap histogram T(y_rep). 4. Tinjau ulang model bila T(y) jauh di ujung ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika model Binomial meramalkan varians cacat antar-batch sebesar 2,0 tetapi data aktual memiliki varians 7,5, PPC menandai kegagalan asumsi peluang konstan (overdispersi). Latihan: sebutkan dua statistik T yang cocok untuk memeriksa model Normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas skor informasi WAIC atau validasi silang LOO-CV penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus pemodelan Bayes: prior → posterior → prediksi → evaluasi model.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan data yang sama untuk memperkirakan model dan mengklaim model sempurna hanya karena p_B tidak ekstrem.</p>

  </details>

  <details>
  <summary><h3>E. Simulasi keputusan operasional berbasis distribusi prediktif</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah simulasi keputusan operasional berbasis distribusi prediktif.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan probabilitas prediktif untuk menghitung stok pengaman, ambang inspeksi, atau ekspektasi kerugian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung peluang jumlah cacat melampaui batas kontrak c</li>
    <li>Konversi peluang ke ekspektasi biaya penolakan lot</li>
    <li>Menyusun rekomendasi praktis berbasis risiko prediktif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspektasi kerugian: E[L(a)] = ∑_{ỹ} L(a, ỹ) p(ỹ|y) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar pilihan tindakan (mis. rilis batch vs inspeksi 100%). 2. Hitung biaya setiap hasil ỹ pada tiap tindakan. 3. Kalikan dengan p(ỹ|y) dan jumlahkan. 4. Pilih tindakan berbiaya ekspektasi terendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika batch 10 unit ditolak dengan denda bila cacat ≥ 4, peluang prediktif P(ỹ ≥ 4) dari Beta(8,22) dipakai menakar perlu tidaknya inspeksi tambahan. Latihan: uraikan satu contoh keputusan inventori memakai distribusi prediktif.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori utilitas multi-atribut tingkat lanjut tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke keputusan bertahap Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan biner hanya dari rerata prediksi 2,67 tanpa menghitung probabilitas ekor ỹ ≥ 4.</p>

  </details>


  <details>
  <summary><h3>F. Prediksi jumlah kejadian cacahan Poisson dengan posterior Gamma</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan dan menerapkan distribusi prediktif posterior Binomial Negatif untuk memprakirakan jumlah kejadian pada jendela paparan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rerata, simpangan baku, dan peluang jumlah kejadian masa depan Ỹ dari model Gamma-Poisson beserta ketidakpastian parameter laju λ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran ketidakpastian parameter λ dalam melebarkan ragam prediksi</li>
    <li>Bentuk analitik distribusi prediktif Binomial Negatif untuk durasi paparan baru t</li>
    <li>Pengambilan keputusan kapasitas layanan dari peluang ekor atas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika posterior laju adalah λ | y ~ Gamma(α₁, β₁) dengan laju β₁, maka jumlah kejadian masa depan Ỹ pada jendela waktu t mengikuti distribusi Binomial Negatif dengan rerata E[Ỹ] = α₁·t / β₁ dan ragam Var(Ỹ) = α₁·t·(β₁ + t) / β₁² (Gelman et al., 2013).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perbarui prior Gamma(α₀, β₀) dengan total kejadian Σy selama n satuan waktu menjadi Gamma(α₀ + Σy, β₀ + n). 2. Tetapkan panjang jendela prediksi t. 3. Hitung E[Ỹ], Var(Ỹ), dan peluang titik P(Ỹ = k) = C(α₁ + k − 1, k) · [β₁/(β₁ + t)]^α₁ · [t/(β₁ + t)]^k. 4. Bandingkan ragamnya dengan Poisson tunggal agar terlihat kontribusi ketidakpastian λ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Call center menerima Σy = 18 panggilan dalam n = 6 jam dengan prior Gamma(2,1), sehingga posterior λ ~ Gamma(20,7) (rerata 2,8571/jam). Untuk jendela baru t = 2 jam: E[Ỹ] = 5,7143 panggilan, Var(Ỹ) = 7,3469 (σ = 2,7105), dengan P(Ỹ = 0) = 0,0066, P(Ỹ = 5) = 0,1512, P(Ỹ = 6) = 0,1400, dan P(Ỹ = 10) = 0,0386. Latihan: hitung ulang E[Ỹ] dan σ jika jendela pengamatan diperpanjang menjadi t = 4 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk kejadian independen dengan laju konstan (tanpa efek musiman atau lonjakan jam sibuk).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi prediksi Beta-Binomial pada awal Bab 10 serta terhubung dengan pasangan sekawan Gamma-Poisson pada Bab 5 (Gelman et al., 2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan rerata posterior λ̂ ke rumus Poisson secara langsung sehingga mengabaikan ragam estimasi dan menghasilkan rentang prediksi terlalu sempit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Menafsirkan dan Melaporkan Hasil Inferensi Bayes</h2></summary>

<p><strong>Catatan:</strong> Bab ini membantu pembaca mengomunikasikan keluaran Bayes secara jernih kepada audiens akademik maupun non-teknis tanpa mencampuradukkan istilah frekuentis.</p>

  <details>
  <summary><h3>A. Bahasa interpretasi tepat bagi posterior dan peluang parameter</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah bahasa interpretasi tepat bagi posterior dan peluang parameter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kalimat pelaporan akurat mengenai probabilitas parameter θ setelah data diamati.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola kalimat: 'Berdasarkan prior X dan data Y, peluang posterior θ berada di...' </li>
    <li>Menghindari klaim 'probabilitas mutlak di luar asumsi model'</li>
    <li>Penyebutan kondisi asumsi likelihood secara ringkas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua pernyataan peluang Bayes selalu bersifat bersyarat pada model, prior, dan data: P(A | y, M) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sebutkan spesifikasi prior dan ringkasan data. 2. Laporkan ukuran pusat, SD/IQR, dan 95% CrI. 3. Tuliskan peluang arah sesuai pertanyaan riset. 4. Hindari kata 'nilai-p' untuk peluang ekor posterior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kalimat teladan: 'Dengan prior Beta(2,8) dan hasil 6/20 cacat, rerata posterior laju cacat adalah 0,267 (95% CrI [0,127; 0,435]), dengan peluang 32,4% melampaui ambang 0,30.' Latihan: koreksi kalimat 'terbukti 100% laju cacat 0,267'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan naskah lengkap artikel jurnal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil Bab 6–10 ke dalam standar komunikasi yang konsisten.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut selang kredibel sebagai 'selang kepercayaan' atau mengklaim hasil bebas asumsi.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan bukti rasio odds dan pengantar Bayes factor</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan bukti rasio odds dan pengantar Bayes factor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami konsep Bayes factor sebagai rasio dukungan relatif data terhadap dua model atau hipotesis bersaing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posterior odds = Prior odds × Bayes factor</li>
    <li>Skala interpretasi bukti Kass &amp; Raftery (1995)</li>
    <li>Mengapa Bayes factor dapat mendukung H₀ (berbeda dari nilai-p)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BF₁₀ = p(y|M₁) / p(y|M₀) = [P(M₁|y)/P(M₀|y)] / [P(M₁)/P(M₀)] (Kass &amp; Raftery, 1995).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan dua model atau hipotesis M₀ dan M₁. 2. Hitung bukti marjinal p(y|M₀) dan p(y|M₁). 3. Bagi keduanya untuk memperoleh BF₁₀. 4. Tafsirkan kekuatan relatif secara bertahap (lemah, positif, kuat, sangat kuat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada skala Kass &amp; Raftery (1995): BF₁₀ antara 1–3 lemah, 3–20 positif, 20–150 kuat, &gt;150 sangat kuat. Jika BF₁₀ = 0,2, data 5× lebih mendukung M₀! Latihan: hitung posterior odds bila prior odds = 1:3 dan BF₁₀ = 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas komputasi jembatan sampling (bridge sampling) untuk BF kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi peluang arah Subbab 6.D dengan perbandingan model.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan BF₁₀ = 10 sebagai 'peluang M₁ benar adalah 10 kali lebih besar' tanpa memeriksa prior odds.</p>

  </details>

  <details>
  <summary><h3>C. Sensitivitas Bayes factor terhadap pilihan prior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah sensitivitas Bayes factor terhadap pilihan prior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari mengapa Bayes factor jauh lebih peka terhadap lebar prior dibandingkan estimasi posterior parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paradoks Jeffreys-Lindley secara intuitif</li>
    <li>Mengapa prior terlalu lebar menghukum model alternatif M₁</li>
    <li>Kewajiban melaporkan rentang BF di beberapa prior</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat prior M₁ dilebarkan tak hingga, bukti marjinal p(y|M₁) mengecil menuju nol sehingga BF₁₀ → 0 mendukung M₀ (Kass &amp; Raftery, 1995).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hindari prior sangat lebar (flat improper) saat menghitung BF. 2. Uji minimal dua skala prior wajar pada M₁. 3. Laporkan apakah kesimpulan arah bukti konsisten. 4. Gunakan estimasi CrI/ROPE bila hanya ingin menaksir besar efek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika model M₁ menetapkan μ ~ N(0, 100²) padahal data berada di sekitar 2, sebagian besar massa prior M₁ gagal memprediksi data sehingga M₀ tampak unggul secara artifisial. Latihan: bedakan kepekaan prior pada estimasi μ vs BF₁₀.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi prior Cauchy-JZS untuk uji t Bayes berada di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kewaspadaan pemilihan prior Bab 2 ke pengujian model.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerbitkan satu nilai BF tanpa mencantumkan distribusi prior alternatif yang dipakai.</p>

  </details>

  <details>
  <summary><h3>D. Menyajikan hasil Bayes bagi pembaca non-statistika</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyajikan hasil Bayes bagi pembaca non-statistika.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan istilah teknis seperti posterior, CrI, dan prediktif ke bahasa keputusan bisnis yang mudah dicerna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengganti jargon kepadatan peluang dengan 'rentang kemungkinan utama'</li>
    <li>Menekankan angka peluang aksi (mis. 7 dari 10 batch di bawah target)</li>
    <li>Menyertakan satu kalimat risiko ketidakpastian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus komunikasi: (a) angka perkiraan utama, (b) rentang kemungkinan 95%, (c) peluang melanggar ambang kritis (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari jawaban langsung atas pertanyaan bisnis. 2. Terjemahkan peluang ke frekuensi alami (mis. 32 dari 100 kasus). 3. Cantumkan batas data dan asumsi utama di catatan kaki.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih menulis 'P(θ &gt; 0,30|y) = 0,324', tulis 'Dari informasi saat ini, terdapat sekitar 1 banding 3 peluang bahwa laju cacat lini melampaui batas toleransi 30%.' Latihan: tulis ulang 95% CrI [0,127; 0,435] untuk rapat manajer pabrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas desain infografik korporasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pelaporan studi kasus pada Bab 15 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan rumus integral Bayes kepada audiens eksekutif sambil mengaburkan tingkat risiko nyata.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa transparansi laporan Bayes (standar WAMBS ringkas)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah daftar periksa transparansi laporan Bayes (standar WAMBS ringkas).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kelengkapan informasi minimum sebelum mengesahkan laporan inferensi Bayes.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prior eksplisit dan alasannya</li>
    <li>Ringkasan data &amp; asumsi likelihood</li>
    <li>Estimasi pusat, sebaran, CrI, dan prediksi bila relevan</li>
    <li>Uji sensitivitas prior</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan Bayes layak terbit bila pembaca lain mampu mereproduksi ulang seluruh angka posterior dari teks yang tertulis (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek keberadaan rumus/parameter prior. 2. Cek kecocokan data/n/k yang dilaporkan. 3. Cek adanya analisis sensitivitas prior. 4. Cek ketiadaan salah tafsir istilah frekuentis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laporan yang menyebut 'dengan metode Bayes diperoleh rata-rata 0,27' tanpa menyebut Beta(2,8) gagal lulus daftar periksa transparansi. Latihan: audit satu paragraf hasil fiktif memakai 4 butir cek ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar periksa diagnostik rantai MCMC lengkap tidak diperlukan pada tingkat pengantar analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian pelaporan (Bab 11) sebelum mengaudit kesalahan umum (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati uji sensitivitas prior saat sampel masih kecil (n &lt; 20).</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Umum dalam Inferensi Bayes</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah lima jebakan tersering dalam pemodelan Bayes pengantar — mengabaikan base rate, double-dipping prior, mencampuradukkan istilah klasik, mengira prior besar selalu netral, dan mengabaikan prediksi.</p>

  <details>
  <summary><h3>A. Mengabaikan peluang dasar (base rate fallacy) dalam pembaruan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengabaikan peluang dasar (base rate fallacy) dalam pembaruan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali dan memperbaiki kesalahan langsung menyamakan P(data|hipotesis) dengan P(hipotesis|data).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transposed conditional: p(y|θ) ≠ p(θ|y)</li>
    <li>Ilustrasi uji diagnostik penyakit langka (prevalensi 1%)</li>
    <li>Mengapa sensitivitas 95% tetap menghasilkan banyak positif palsu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(H|E) = [P(E|H)P(H)] / [P(E|H)P(H) + P(E|Hᶜ)P(Hᶜ)] (Bayes, 1763).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu catat peluang dasar P(H) sebelum menghitung. 2. Susun pohon frekuensi alami untuk 1.000 kasus. 3. Hitung positif benar dibagi seluruh hasil positif. 4. Bandingkan dengan angka intuisi awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prevalensi cacat komponen 1%, detektor akurasi 95% (TP=95%, FP=5%). Dari 1.000 unit: 10 cacat (≈9,5 terdeteksi) + 990 baik (≈49,5 alarm palsu). Peluang benar-benar cacat saat alarm berbunyi hanya 9,5/59 ≈ 16,1%! Latihan: hitung ulang jika prevalensi naik ke 10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas meta-analisis tes diagnostik multivariat.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali hukum Bayes dasar Bab 1. Rujukan utama: (McElreath, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan produk '95% pasti cacat' hanya karena alat deteksi berakurasi 95% berbunyi.</p>

  </details>

  <details>
  <summary><h3>B. Memakai data yang sama untuk membentuk prior dan likelihood</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah memakai data yang sama untuk membentuk prior dan likelihood.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kesalahan double dipping (menentukan prior dari x̄ atau p̂ sampel kini) yang menciptakan kepastian semu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa informasi sampel tidak boleh dihitung dua kali</li>
    <li>Efek penyempitan selang kredibel palsu</li>
    <li>Perbaikan: pisahkan data historis dari data uji kini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memakai π(θ) yang bergantung pada data y melanggar fondasi kondisionalitas Bayes dan menurunkan cakupan selang kredibel aktual (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit sumber angka prior (apakah berasal dari periode/batch sebelumnya atau dari dataset yang sama). 2. Jika berasal dari dataset sama, ganti segera dengan prior lemah informatif independen. 3. Hitung ulang posterior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peneliti mengambil x̄=53,5 dari 16 data lalu menyusun prior N(53,5; 2²) sebelum memasukkan kembali 16 data yang sama → τ₁ menyusut artifisial! Latihan: identifikasi dua cara benar mengumpulkan informasi prior.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode Empirical Bayes formal (memperkirakan hyperparameter lintas grup besar) berada di luar lingkup bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menegakkan etika independensi prior dari Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 'mengintip rata-rata sampel sedikit' tidak berpengaruh pada keabsahan posterior.</p>

  </details>

  <details>
  <summary><h3>C. Mengira prior seragam raksasa selalu 'tidak informatif'</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengira prior seragam raksasa selalu 'tidak informatif'.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan kasus di mana prior seragam atau bervarians sangat besar justru menjadi informatif secara ekstrem dan merusak skala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dampak transformasi nonlinier (seragam pada p ≠ seragam pada log-odds)</li>
    <li>Masalah prior N(0, 1000²) pada model regresi logistik atau Bayes factor</li>
    <li>Keunggulan prior lemah informatif berskala wajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prior datar pada θ menghasilkan prior tak datar pada g(θ) akibat faktor Jacobian |dθ/dg(θ)| (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa skala parameter (linier, log, logit). 2. Hindari memakai varians raksasa secara membabi buta. 3. Lakukan pemeriksaan prediktif prior (Subbab 2.C) pada skala hasil asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prior N(0, 10²) pada skala log-odds (logit) memusatkan hampir seluruh peluang di dekat 0 atau 1 — ekstrem sekali! Prior N(0, 1,5²) jauh lebih mendekati datar pada skala peluang [0,1]. Latihan: cek bentuk peluang p = 1/(1+e^{−z}) saat z ~ N(0, 10²).</p>

  <h4>Batas Cakupan</h4>
  <p>Derivasi Jacobian multivariat dipelajari pada buku lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pesan pemeriksaan prediktif Bab 2 dan sensitivitas BF Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kalimat 'prior kami sepenuhnya objektif dan bebas pengaruh' tanpa mengecek implikasi skalanya.</p>

  </details>

  <details>
  <summary><h3>D. Mencampuradukkan bahasa Bayes dan frekuentis dalam satu simpulan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mencampuradukkan bahasa Bayes dan frekuentis dalam satu simpulan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengoreksi kalimat rancu yang menyebut nilai-p sebagai peluang posterior atau memanggil CrI sebagai CI klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar pasangan istilah yang tidak boleh tertukar</li>
    <li>Contoh kalimat salah vs kalimat perbaikan yang presisi</li>
    <li>Mengapa kejelasan terminologi penting bagi reproduktibilitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beda inti: Bayes berbicara P(θ|y); klasik berbicara P(y|θ₀) (Kass &amp; Raftery, 1995).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa seluruh kata 'probabilitas', 'signifikan', 'nilai-p', dan 'selang kepercayaan' di draf. 2. Pastikan setiap istilah selaras dengan kerangka analisis yang digunakan. 3. Sunting kalimat ambigu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Salah: 'Posterior menghasilkan p = 0,03 sehingga hipotesis nol ditolak secara Bayes.' Perbaikan: 'Peluang posterior bahwa θ ≤ 0 adalah 0,03 (3%); terdapat bukti 97% bahwa θ &gt; 0.' Latihan: sunting kalimat 'selang kredibel 95% berarti 95 dari 100 sampel acak akan memuat θ'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas polemik sejarah antara Fisher dan Jeffreys.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin terminologi lintas Buku 14–16 dan Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan label 'signifikan (p&lt;0,05)' ke dalam kolom hasil simulasi posterior.</p>

  </details>

  <details>
  <summary><h3>E. Daftar perbaikan cepat (troubleshooting) untuk analisis Bayes awal</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah daftar perbaikan cepat (troubleshooting) untuk analisis Bayes awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan panduan diagnosis ringkas lima gejala cacat umum beserta tindakan perbaikannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala 1: posterior gagal ternormalisasi → cek proper prior</li>
    <li>Gejala 2: konflik prior-data tajam → audit satuan &amp; kalibrasi</li>
    <li>Gejala 3: prediksi terlalu sempit → pakai prediktif posterior, bukan plug-in</li>
    <li>Gejala 4: hasil berubah drastis antar-prior → tambah data / perlebar prior</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip iteratif: setiap gejala kegagalan model adalah sinyal diagnostik untuk memperbaiki desain data atau spesifikasi model (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan gejala pada tabel hasil terhadap keempat pola di atas. 2. Jalankan pemeriksaan akar masalah (data, satuan, prior, atau likelihood). 3. Ulangi perhitungan dan catat revisinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat selang prediksi 95% hanya menangkap 60% data baru uji lapangan, periksa apakah varians parameter τ₁² lupa dijumlahkan atau apakah ada overdispersi yang terlewat di PPC (Subbab 10.D). Latihan: tentukan tindakan koreksi untuk posterior Beta(0, 12).</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosa divergensi Hamiltonian Monte Carlo berada di luar cakupan pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian konseptual (Bab 1–12) sebelum memasuki latihan intensif Bab 13–19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambal hasil yang janggal dengan menaikkan resolusi grid semata padahal akar masalahnya adalah salah spesifikasi likelihood.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Terpadu Posterior Proporsi (Beta-Binomial)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memuat serangkaian latihan bertahap untuk mengasah penguasaan pembaruan Beta-Binomial, perhitungan peluang arah, kasus k=0, serta prediksi batch baru.</p>

  <details>
  <summary><h3>A. Latihan pembaruan satu tahap dengan berbagai prior Beta</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan pembaruan satu tahap dengan berbagai prior Beta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih kecepatan dan ketepatan menghitung α₁, β₁, rerata, modus, dan SD posterior dari data proporsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kombinasi prior: Beta(1,1), Beta(2,8), dan Beta(5,5)</li>
    <li>Data tingkat konversi situs, cacat produksi, dan kelulusan uji</li>
    <li>Verifikasi bahwa rerata posterior selalu terletak antara m₀ dan p̂</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>α₁ = α₀+k; β₁ = β₀+n−k; E = α₁/(α₁+β₁) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat α₀, β₀, k, dan n−k. 2. Hitung α₁ dan β₁. 3. Hitung rerata, modus, dan simpangan baku. 4. Cek posisi rerata terhadap m₀ dan k/n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: prior Beta(5,5) (m₀=0,50), data k=18 sukses dari n=24 (p̂=0,75). Posterior Beta(23,11), E=23/34=0,676, Mode=22/32=0,688, SD=0,079. Latihan: ulangi untuk prior Beta(1,1) dan bandingkan pergeserannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya satu proporsi tunggal; beda dua proporsi ada pada Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan teknis Bab 6 secara berulang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai k=18 langsung ke α₀ dan n=24 ke β₀ tanpa mengurangkan k.</p>

  </details>

  <details>
  <summary><h3>B. Latihan pembaruan berurutan tiga gelombang pengamatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan pembaruan berurutan tiga gelombang pengamatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara numerik kesetaraan pembaruan daring (step-by-step) dan pembaruan gabungan (batch).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang 1 (n=10), Gelombang 2 (n=15), Gelombang 3 (n=25)</li>
    <li>Pencatatan penyusutan SD posterior per gelombang</li>
    <li>Pengecekan hasil akhir identik dengan batch total n=50</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beta(α₀,β₀) + (k₁,n₁) + (k₂,n₂) + (k₃,n₃) = Beta(α₀+∑kᵢ, β₀+∑(nᵢ−kᵢ)) (Bayes, 1763).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perbarui hyperparameter berurutan dari gelombang 1 ke 3. 2. Catat rerata dan SD tiap tahap. 3. Hitung total ∑kᵢ dan ∑nᵢ langsung untuk verifikasi akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mulai Beta(1,3): G1 (2/10)→Beta(3,11); G2 (5/15)→Beta(8,21); G3 (6/25)→Beta(14,40). Batch: total 13/50 → Beta(14,40), E=0,259, SD=0,059. Latihan: balik urutan G3–G1–G2 dan buktikan hasilnya sama persis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan bobot waktu peluruhan (discounting) bagi data lama.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pemahaman sifat koherensi Subbab 1.C. Rujukan utama: (Gelman et al., 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kembali prior awal Beta(1,3) di tiap gelombang alih-alih posterior gelombang sebelumnya.</p>

  </details>

  <details>
  <summary><h3>C. Latihan perhitungan selang kredibel ETI vs HPDI pada k = 0</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan perhitungan selang kredibel ETI vs HPDI pada k = 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan perbedaan nyata antara selang ekor-sama dan HPDI saat kejadian target jarang diamati.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 0 cacat dari n=10, 30, dan 60 uji keandalan</li>
    <li>Perbandingan batas bawah dan batas atas ETI vs HPDI</li>
    <li>Interpretasi praktis bagi klaim mutu maksimum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prior Beta(1,1) + (0,n) → Beta(1, n+1); batas atas 95% HPDI = 1 − 0,05^{1/(n+1)} (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis parameter Beta(1, n+1). 2. Hitung batas atas 95% HPDI memakai rumus pangkat. 3. Hitung rerata 1/(n+2). 4. Evaluasi berapa n diperlukan agar batas atas di bawah 5%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n=30 dengan k=0, posterior Beta(1,31): E=0,031, batas atas 95% HPDI = 1 − 0,05^{1/31} = 0,092 (9,2%). Untuk menekan batas atas di bawah 5%, dibutuhkan n ≈ 58 uji tanpa cacat. Latihan: hitung untuk n=60.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji reliabilitas waktu-ke-gagal eksponensial.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih penerapan Subbab 6.C dan 9.B pada kasus ekstrem.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tingkat cacat populasi 'aman di bawah 1%' hanya dari 0 cacat pada 15 sampel.</p>

  </details>

  <details>
  <summary><h3>D. Latihan prediksi batch baru (Beta-Binomial)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan prediksi batch baru (Beta-Binomial).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai harapan dan peluang kejadian tertentu untuk pengiriman sampel baru berukuran m.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghubungkan posterior Beta(α₁,β₁) ke distribusi Beta-Binomial</li>
    <li>Menaksir peluang nol cacat pada m unit berikutnya</li>
    <li>Perbandingan peluang ekstrem dengan Binomial plug-in</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(ỹ=0|m,α₁,β₁) = B(α₁, β₁+m) / B(α₁,β₁) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil α₁, β₁ posterior. 2. Tulis ukuran batch baru m. 3. Hitung rerata prediksi m·α₁/(α₁+β₁). 4. Evaluasi peluang ỹ = 0 atau ỹ ≥ c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Beta(4,16) (uji lampu LED, rerata 0,20) dan batch baru m=5: rerata cacat prediksi 1,00; peluang semua baik (ỹ=0) adalah (16×17×18×19×20)/(20×21×22×23×24) = 0,365 (lebih tinggi daripada Binomial (1−0,20)⁵ = 0,328), Latihan: hitung P(ỹ=0) untuk m=3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan metode aproksimasi Poisson untuk m besar dan p sangat kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 10 pada latihan numerik konkret.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peluang lima unit berturut-turut baik adalah (1−E[θ])⁵ padahal antar-pengamatan baru terikat ketidakpastian θ bersama.</p>

  </details>

  <details>
  <summary><h3>E. Rubrik pemeriksaan mandiri untuk latihan proporsi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah rubrik pemeriksaan mandiri untuk latihan proporsi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai ketuntasan langkah pengerjaan soal Bayes proporsi menggunakan lima kriteria terukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi prior + alasan (20)</li>
    <li>Akurasi parameter α₁,β₁ (20)</li>
    <li>Ringkasan pusat &amp; SD/CrI (20)</li>
    <li>Peluang arah atau prediksi (20)</li>
    <li>Interpretasi Bahasa Indonesia baku (20)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai akhir ≥ 80 menandakan penguasaan operasional yang siap diterapkan pada studi kasus Bab 18 (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan tiap jawaban Latihan 13.A–13.D terhadap 5 komponen rubrik. 2. Periksa adanya salah istilah frekuentis. 3. Perbaiki bagian yang kurang lengkap sebelum lanjut ke Bab 14.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jawaban yang hanya menulis 'Beta(23,11)' tanpa rerata, selang kredibel, dan tafsir konteks hanya memperoleh 20/100. Latihan: lengkapi jawaban 13.A agar memenuhi skor penuh 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan penilaian otomatis daring.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup latihan proporsi sebelum beralih ke latihan rerata di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencatatan batas asumsi independensi percobaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu Posterior Rata-rata (Normal-Normal)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan latihan berjenjang untuk pembaruan Normal-Normal (σ diketahui), mencakup bobot presisi, selang kredibel, peluang ambang, konflik prior-data, dan selang prediksi.</p>

  <details>
  <summary><h3>A. Latihan penjumlahan presisi dan perhitungan μ₁, τ₁</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan penjumlahan presisi dan perhitungan μ₁, τ₁.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan cepat presisi prior κ₀, presisi data κ_d, serta hyperparameter posterior μ₁ dan τ₁.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi ukuran sampel n = 4, 16, dan 64 pada prior tetap</li>
    <li>Perhitungan faktor penyusutan B dan arah tarikan</li>
    <li>Pencatatan satuan kuadrat pada varians</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>κ₁ = 1/τ₀² + n/σ²; μ₁ = (κ₀μ₀ + κ_d x̄)/κ₁; τ₁ = 1/√κ₁ (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kuadratkan τ₀ dan σ terlebih dahulu. 2. Hitung kebalikan (presisi). 3. Jumlahkan presisi dan tarik akar kebalikannya untuk τ₁. 4. Hitung μ₁.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prior N(100; 5²) (κ₀=0,04), σ=10, n=25, x̄=106 (κ_d=0,25). Didapat κ₁=0,29, τ₁=1,86, μ₁=(4+26,5)/0,29=105,17. Latihan: hitung ulang bila n=4 dan perhatikan besarnya penyusutan.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus σ² tidak diketahui berada di luar cakupan pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan praktis dari Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi n dengan σ (bukan σ²) saat menghitung presisi data.</p>

  </details>

  <details>
  <summary><h3>B. Latihan perhitungan selang kredibel 95% dan peluang melewati target</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan perhitungan selang kredibel 95% dan peluang melewati target.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun selang kredibel dua sisi, batas satu sisi, dan peluang P(μ &gt; c|y) dari posterior Normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan selang kredibel 90%, 95%, dan 99%</li>
    <li>Evaluasi batas kualitas minimum (μ &gt; target)</li>
    <li>Interpretasi langsung peluang parameter</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(μ &gt; c|y) = 1 − Φ((c − μ₁)/τ₁); CrI_{1−α} = μ₁ ± z_{α/2}τ₁ (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil μ₁ dan τ₁ dari hasil 14.A. 2. Kalikan τ₁ dengan z_{α/2} untuk batas selang. 3. Bakukan nilai ambang c menjadi z* dan baca ekor normal standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari N(105,17; 1,86²): 95% CrI = [101,52; 108,82]; peluang μ &gt; 103 adalah 1 − Φ((103−105,17)/1,86) = 1 − Φ(−1,167) = 0,878 (87,8%). Latihan: hitung batas bawah 95% satu sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji Bayes factor titik nol H₀: μ = 100.</p>

  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan Subbab 7.C dan 9.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai z_{0,05}=1,645 untuk selang dua sisi 95%.</p>

  </details>

  <details>
  <summary><h3>C. Latihan selang prediksi satu unit baru versus selang kredibel rerata</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan selang prediksi satu unit baru versus selang kredibel rerata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan lebar selang ketidakpastian parameter rerata μ dengan lebar selang pengamatan individu masa depan ỹ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan varians acak σ² dan varians posterior τ₁²</li>
    <li>Mengapa σ_pred tidak pernah bisa lebih kecil dari σ</li>
    <li>Contoh komunikasi risiko unit tunggal kepada pelanggan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>σ_pred = √(σ² + τ₁²); 95% PI = μ₁ ± 1,96·σ_pred (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung σ_pred dari σ dan τ₁. 2. Bentuk selang prediksi 95%. 3. Bandingkan rasionya terhadap lebar 95% CrI. 4. Jelaskan sumber selisih kedua lebar tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus 14.A (σ=10, τ₁=1,86): σ_pred=√(100+3,46)=10,17; 95% PI [85,24; 125,10], jauh lebih lebar dari 95% CrI [101,52; 108,82]! Latihan: cek apakah menambah n ke 10.000 akan menghilangkan lebar selang prediksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Selang toleransi statistik dua lapis tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih konsep inti Subbab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ukuran sampel raksasa membuat setiap produk individu selalu berada tepat di rerata μ₁.</p>

  </details>

  <details>
  <summary><h3>D. Latihan diagnosis konflik prior-data pada soal rerata</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah latihan diagnosis konflik prior-data pada soal rerata.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kasus di mana x̄ dan μ₀ bertentangan jauh menggunakan skor baku z_konflik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan SD prediktif prior √(τ₀² + σ²/n)</li>
    <li>Interpretasi ambang peringatan |z_konflik| ≥ 3</li>
    <li>Langkah evaluasi data dan prior ketika konflik muncul</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z_konflik = (x̄ − μ₀) / √(τ₀² + σ²/n) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung varians total τ₀² + σ²/n. 2. Tarik akar kuadrat dan bagi (x̄ − μ₀). 3. Bila |z_konflik| besar, tuliskan peringatan analisis sebelum menyimpulkan posterior.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika prior N(20; 1²) dan n=16 memberi x̄=26 (σ=2), maka SD = √(1 + 0,25) = 1,118 → z_konflik = +5,37 (konflik sangat tajam!). Latihan: usulkan dua penyebab lapangan selain salah prior.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode model campuran untuk meredam outlier.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima begitu saja angka posterior rata-rata kompromi 21,2 padahal konflik z=5,37 sangat ekstrem.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan hasil Bayes Normal vs uji Z klasik</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah ringkasan perbandingan hasil Bayes Normal vs uji Z klasik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat secara langsung kesamaan dan perbedaan antara pendekatan Normal-Normal berprior lemah dan selang Z klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan 95% CrI (prior τ₀=50) vs 95% CI Z klasik</li>
    <li>Bandingkan τ₁ terhadap SE = σ/√n</li>
    <li>Kelebihan penafsiran peluang langsung pada Bayes</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat τ₀ → ∞ (κ₀ → 0), μ₁ → x̄ dan τ₁ → σ/√n sehingga angka batas selang berimpit dengan Z klasik (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selang untuk prior lemah τ₀=50 dan prior informatif τ₀=5. 2. Bandingkan keduanya terhadap selang Z klasik x̄ ± 1,96·(σ/√n). 3. Catat pergeseran dan penyempitan yang terjadi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada x̄=106, σ=10, n=25: Z klasik [102,08; 109,92] (SE=2,00); Bayes prior lemah τ₀=50 memberi [102,07; 109,91] (τ₁=2,00) — hampir identik! Latihan: jelaskan kapan prior informatif τ₀=5 justru lebih bermanfaat.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan dengan uji t klasik tidak dibahas karena σ diasumsikan diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup latihan Normal-Normal dan menyambung ke soal cerita Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pendekatan Bayes selalu memberi angka jauh berbeda dari statistika klasik bahkan saat prior sangat lemah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal Cerita Pembaruan Keyakinan Mutu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyuguhkan skenario aplikatif manajemen mutu industri — penerimaan lot pemasok, pengawasan proses harian, dan evaluasi perubahan bahan baku — memakai pembaruan Bayes penuh.</p>

  <details>
  <summary><h3>A. Skenario penerimaan lot pemasok baru dengan sampel uji kecil</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah skenario penerimaan lot pemasok baru dengan sampel uji kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan prior historis kategori industri untuk menilai mutu pemasok baru ketika sampel uji awal terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan prior berdasarkan rata-rata kinerja pemasok sejenis</li>
    <li>Pembaruan setelah inspeksi awal n=15 unit</li>
    <li>Evaluasi risiko menerima lot buruk P(θ &gt; θ_batas|y)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan rilis lot menuntut P(θ &gt; θ_batas|y) &lt; p_risiko (mis. 10%) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rumuskan prior Beta dari data historis pemasok serupa. 2. Perbarui dengan jumlah cacat sampel inspeksi. 3. Hitung peluang laju cacat melebihi batas kontrak. 4. Rekomendasikan rilis atau inspeksi tambahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prior kategori Beta(2,18) (E=0,10); inspeksi 15 unit menemukan 3 cacat → Beta(5,30), E=0,143. Peluang θ &gt; 0,15 adalah sekitar 0,41 — masih terlalu berisiko untuk dirilis tanpa uji lanjut. Latihan: berapa unit baik tambahan diperlukan untuk menurunkan E di bawah 0,10?</p>

  <h4>Batas Cakupan</h4>
  <p>Tabel rencana sampling MIL-STD-105E klasik tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 6 dalam rantai pasok nyata. Rujukan utama: (Gelman et al., 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai pemasok baru hanya dari 3/15=20% mentah tanpa konteks prior atau sebaliknya terlalu percaya pada prior lama.</p>

  </details>

  <details>
  <summary><h3>B. Pembaruan bertahap pengawasan proses selama tiga shift</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembaruan bertahap pengawasan proses selama tiga shift.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak pergeseran keyakinan tingkat cacat lintas shift kerja menggunakan mekanisme pembaruan berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Shift pagi, siang, dan malam sebagai gelombang data terpisah</li>
    <li>Pencatatan lintasan rerata posterior dan 95% CrI</li>
    <li>Penandaan waktu yang tepat untuk menghentikan lini produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengawasan daring memperbarui Beta(α_{t−1}, β_{t−1}) menjadi Beta(α_t, β_t) tiap akhir shift (Bayes, 1763).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dengan prior kestabilan proses. 2. Perbarui posterior tiap akhir shift. 3. Cek apakah batas atas ambang risiko terlampaui. 4. Dokumentasikan pemicu tindakan korektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Awal Beta(1,19) (E=5%). Shift 1: 1/20 → Beta(2,38) (5,0%); Shift 2: 4/20 → Beta(6,54) (10,0%); Shift 3: 5/20 → Beta(11,69) (13,8%). Lonjakan di Shift 2–3 menuntut pemeriksaan mesin. Latihan: hitung ulang jika Shift 2 dan 3 masing-masing hanya mencatat 0 cacat.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti peta kendali EWMA/CUSUM untuk mendeteksi pergeseran mendadak dalam proses non-stasioner.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penerapan Subbab 1.C dan 13.B di lingkungan pabrik. Rujukan utama: (Gelman et al., 2013; McElreath, 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan data shift yang sedang rusak ke rata-rata tahunan besar sehingga menyamarkan lonjakan cacat terbaru.</p>

  </details>

  <details>
  <summary><h3>C. Pembandingan keyakinan atas ketebalan lapisan cat baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembandingan keyakinan atas ketebalan lapisan cat baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan model Normal-Normal untuk memutuskan apakah bahan baku cat baru memenuhi ketebalan target 120 μm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan σ=8 μm dari catatan kestabilan alat ukur ketebalan</li>
    <li>Prior lemah N(120; 10²) dari spesifikasi pemasok</li>
    <li>Perhitungan probabilitas berada dalam zona spesifikasi [115, 125] μm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(115 ≤ μ ≤ 125|y) = Φ((125−μ₁)/τ₁) − Φ((115−μ₁)/τ₁) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung μ₁ dan τ₁ dari n panel uji. 2. Hitung peluang posterior rerata μ jatuh di dalam pita toleransi. 3. Hitung pula peluang prediktif satu panel individu jatuh di dalam pita tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari n=16 panel didapat x̄=121,8 μm → μ₁=121,73, τ₁=1,96 μm. Peluang rerata μ berada di [115, 125] adalah 95,2%, tetapi peluang satu panel individu di [115, 125] lebih rendah karena σ=8 μm! Latihan: hitung peluang satu panel individu tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Indeks kapabilitas Cpk klasik dibahas di Rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 7 dan Bab 10 dalam konteks kontrol kualitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan peluang 95% rerata berada dalam spesifikasi dengan jaminan 95% produk individu lolos spesifikasi.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung ekspektasi jumlah perbaikan dari batch berikutnya</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung ekspektasi jumlah perbaikan dari batch berikutnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan distribusi prediktif Beta-Binomial menjadi estimasi anggaran jam kerja perbaikan teknisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ukuran batch pengiriman berikutnya m = 40 unit</li>
    <li>Biaya perbaikan per unit cacat (mis. Rp150.000)</li>
    <li>Perhitungan nilai tengah dan persentil risiko ke-95</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>E[Biaya] = biaya_unit × m × E[θ|y] (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung distribusi prediktif cacat ỹ pada m unit. 2. Kalikan dengan biaya per unit cacat. 3. Laporkan baik anggaran ekspektasi maupun cadangan risiko pada persentil 95%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan posterior Beta(5,30) (E=0,143) dan m=40, rerata cacat 5,71 unit → ekspektasi biaya Rp857.143; namun batas risiko 95% perlu disiapkan lebih besar untuk mengantisipasi fluktuasi batch. Latihan: hitung cadangan jika diasumsikan 10 cacat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas optimasi rantai pasok multi-eselon.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung logika keputusan Subbab 10.E ke anggaran mutu operasional.</p>

  <h4>Kesalahan umum</h4>
  <p>Merencanakan kapasitas perbaikan hanya berdasarkan rerata ekspektasi tanpa memperhitungkan ekor atas prediksi.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun memo keputusan mutu satu paragraf yang tegas</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun memo keputusan mutu satu paragraf yang tegas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum hasil pembaruan keyakinan mutu ke satu memo eksekutif yang memuat estimasi, risiko, dan rekomendasi aksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan memo: keputusan → angka kunci → batas risiko → tindak lanjut</li>
    <li>Penggunaan bahasa lugas bebas jargon integral</li>
    <li>Kejelasan sumber asumsi prior</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memo mutu efektif menjawab 'tindakan apa yang diambil hari ini' berdasarkan probabilitas posterior (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis rekomendasi di kalimat pertama (tahan/rilis/uji ulang). 2. Sertakan rerata posterior dan 95% CrI. 3. Sebutkan peluang melanggar ambang batas. 4. Tentukan jumlah sampel tindak lanjut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memo teladan: 'Tahan lot pemasok baru untuk inspeksi tambahan 25 unit. Setelah 3/15 cacat awal, perkiraan laju cacat saat ini 14,3% (95% CrI 4,9%–27,4%) dengan peluang 41% melampaui batas kontrak 15%.' Latihan: tulis memo serupa untuk kasus ketebalan cat 15.C.</p>

  <h4>Batas Cakupan</h4>
  <p>Format administrasi ISO internal perusahaan tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup latihan soal cerita mutu menuju analisis sensitivitas prior di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis memo panjang tanpa menyatakan tegas apakah lot ditahan atau dirilis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir Pengaruh Prior dan Analisis Sensitivitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan cara mengukur seberapa kuat kesimpulan posterior bergantung pada pilihan prior menggunakan perbandingan sejajar, ukuran sampel ekuivalen, dan batas kestabilan keputusan.</p>

  <details>
  <summary><h3>A. Merancang kisi uji sensitivitas prior yang adil dan seimbang</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang kisi uji sensitivitas prior yang adil dan seimbang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih minimal tiga prior pembanding (pesimistik, netral/lemah, optimistik) untuk menguji kekokohan hasil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prior utama berdasar bukti terbaik</li>
    <li>Prior lemah informatif netral sebagai tolok ukur data</li>
    <li>Prior skeptis/berlawanan arah sebagai uji ketangguhan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan disebut kokoh (robust) bila arah dan keputusan praktis tidak berubah di seluruh rentang prior masuk akal (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan prior utama, prior netral, dan prior skeptis sebelum melihat hasil. 2. Hitung posterior untuk ketiganya dari data yang sama. 3. Bandingkan rerata, 95% CrI, dan peluang keputusan. 4. Laporkan hasilnya dalam satu tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji proporsi k=14 dari n=40: Beta(1,1)→E=0,357; Beta(2,8)→E=0,320; Beta(8,2)→E=0,440. Walau angka bergeser, ketiga prior sama-sama mendukung laju cacat &gt; 25%. Latihan: rancang 3 prior Normal untuk kasus suhu 15.C.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas prior nonparametrik (ε-contamination class) berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan rekomendasi pelaporan Subbab 2.E dan 11.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan dua prior yang nyaris identik lalu mengklaim kesimpulan sangat tahan prior.</p>

  </details>

  <details>
  <summary><h3>B. Mengukur porsi bobot prior versus data dalam posterior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur porsi bobot prior versus data dalam posterior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase eksak kontribusi prior dan kontribusi data pada estimasi titik posterior.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus w_data = n / (n + n₀) untuk Beta-Binomial</li>
    <li>Rumus w_data = (n/σ²) / (n/σ² + 1/τ₀²) untuk Normal-Normal</li>
    <li>Ambang praktis kapan prior masih terlalu mendominasi (w_prior &gt; 50%)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>w_prior = n₀ / (n₀ + n); jika w_prior &gt; 0,5, kesimpulan lebih banyak mencerminkan keyakinan awal dibanding data baru (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ukuran sampel ekuivalen prior n₀. 2. Hitung rasio w_prior = n₀/(n₀+n). 3. Bila w_prior &gt; 50%, tandai secara eksplisit dalam laporan bahwa data baru masih sangat tipis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prior Beta(10,10) (n₀=20) dengan data baru n=8 memiliki w_prior = 71,4% dan w_data = 28,6%. Pembaca wajib diberi tahu bahwa estimasi masih didominasi prior. Latihan: cari n minimum agar w_data mencapai 80%.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk model non-sekawan, bobot tidak memiliki rumus rasio tertutup sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai kembali konsep sampel ekuivalen Subbab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil dengan w_prior = 80% seolah-olah sepenuhnya merupakan temuan dari eksperimen baru.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung ukuran sampel minimum agar pengaruh prior surut</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung ukuran sampel minimum agar pengaruh prior surut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan berapa tambahan data yang diperlukan supaya posterior ditentukan terutama oleh bukti empiris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target rasio dominasi data (mis. w_data ≥ 0,80 → n ≥ 4n₀)</li>
    <li>Target lebar selang kredibel maksimum E</li>
    <li>Perencanaan biaya pengambilan sampel lapangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Beta-Binomial: w_data ≥ 0,80 ⇔ n ≥ 4·(α₀+β₀). Untuk Normal-Normal: n ≥ 4·(σ²/τ₀²) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ambang dominasi data yang diinginkan (mis. 80% atau 90%). 2. Hitung n_target = 4n₀ (untuk 80%) atau 9n₀ (untuk 90%). 3. Kurangi dengan sampel awal untuk mengetahui kekurangan data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika prior Beta(2,8) (n₀=10) dipakai, dibutuhkan n ≥ 40 data agar bobot data minimal 80% (dan n ≥ 90 agar minimal 90%). Latihan: hitung n untuk bobot data 90% pada model Normal dengan σ=6, τ₀=4.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan sampel penuh berbasis daya uji Bayes (assurance) berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis sensitivitas ke perencanaan eksperimen.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira prior kuat Beta(50,50) akan langsung kalah hanya oleh sampel n=30.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun narasi sensitivitas saat keputusan terbalik antar-prior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun narasi sensitivitas saat keputusan terbalik antar-prior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan kesimpulan jujur dan konstruktif ketika prior skeptis dan prior datar menghasilkan keputusan berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa ketidakcocokan antar-prior justru informasi ilmiah berharga</li>
    <li>Menghindari pemilihan prior pemenang secara sepihak</li>
    <li>Rekomendasi pengambilan data pembeda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakstabilan keputusan antar-prior wajar menandakan bukti data saat ini belum cukup konklusif (Kass &amp; Raftery, 1995).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan kedua skenario prior berdampingan tanpa menyembunyikan salah satunya. 2. Jelaskan mengapa masing-masing pihak bisa memegang prior tersebut. 3. Hitung berapa data tambahan yang dibutuhkan untuk menyatukan kedua pandangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel kecil k=2 dari n=6, prior optimistik Beta(1,9) mendukung cacat &lt; 20% sedangkan prior datar Beta(1,1) ragu-ragu. Simpulan sahih: 'data terlalu sedikit untuk meyakinkan pihak skeptis; diperlukan ≥ 20 sampel lagi.' Latihan: tulis ringkasan serupa untuk beda dua proporsi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konsensus pakar politis atau teori permainan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga integritas ilmiah dalam pelaporan Bayes Bab 11 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan baris prior skeptis dari tabel laporan agar rekomendasi tampak pasti.</p>

  </details>

  <details>
  <summary><h3>E. Visualisasi tumpang tindih kurva posterior lintas prior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah visualisasi tumpang tindih kurva posterior lintas prior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar beberapa kurva kepadatan posterior pada satu sumbu bersama untuk memperlihatkan lebar pengaruh prior secara visual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu horizontal identik untuk seluruh kurva prior dan posterior</li>
    <li>Penggunaan garis solid untuk utama, putus-putus untuk pembanding</li>
    <li>Penandaan garis vertikal ambang keputusan θ₀</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ketiga kurva posterior nyaris berimpit, sensitivitas prior rendah; jika terpisah jauh, sensitivitas prior tinggi (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot 3 kurva posterior pada satu bidang koordinat. 2. Tandai ambang keputusan θ₀. 3. Amati pergeseran pusat dan proporsi luas di kanan θ₀ antar-kurva. 4. Sertakan keterangan jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus n=200, ketiga kurva Beta(1,1), Beta(2,8), dan Beta(8,2) menumpuk hampir satu garis. Pada n=10, ketiganya masih terpencar jelas. Latihan: sketsakan tata letak grafik pembanding sensitivitas untuk kasus 16.A.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan skrip matplotlib/ggplot baris demi baris.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan mengantar ke keputusan bertahap Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan skala sumbu horizontal berbeda antar-grafik sehingga perbedaan posisi kurva tampak tersamarkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Inferensi Bayes dan Keputusan Bertahap</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan pembaruan posterior berurutan dengan kerangka keputusan praktis — memilih kapan berhenti mengumpulkan data, menimbang nilai informasi baru, dan mengelola risiko kesalahan.</p>

  <details>
  <summary><h3>A. Aturan berhenti berbasis probabilitas posterior vs aturan klasik</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah aturan berhenti berbasis probabilitas posterior vs aturan klasik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa pemantauan posterior bertahap memiliki logika koheren sekaligus perlunya memikirkan risiko salah ambil keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemantauan probabilitas P(θ &gt; θ₀|y) seiring masuknya data</li>
    <li>Mengapa berhenti saat bukti melampaui ambang keyakinan tinggi (mis. 95%)</li>
    <li>Kewajiban menyertakan simulasi laju keputusan keliru sebelum eksperimen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berhenti dini saat P(θ_A &gt; θ_B|y) ≥ 0,98 memberi manfaat etis dan efisiensi, tetapi laju positif palsu tetap perlu dikendalikan melalui ambang ketat atau prior skeptis (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ambang keputusan p_stop dan batas maksimum sampel N_maks sebelum uji dimulai. 2. Perbarui posterior tiap batch. 3. Hentikan bila p_stop tercapai atau N_maks habis. 4. Evaluasi efek bias jika berhenti sangat dini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji dua versi halaman web dapat menghentikan percobaan lebih awal bila peluang posterior versi B unggul melampaui 98% setelah minimal n=100 kunjungan per versi. Latihan: jelaskan bahaya berhenti tepat pada n=5 karena lonjakan kebetulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Multi-Armed Bandit Thompson Sampling secara kode penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat pembaruan berurutan Subbab 1.C dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengintip hasil tiap 2 pengunjung baru dan langsung berhenti begitu melihat 95% tanpa batas sampel minimum.</p>

  </details>

  <details>
  <summary><h3>B. Menimbang biaya pengumpulan data terhadap nilai informasi baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menimbang biaya pengumpulan data terhadap nilai informasi baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep nilai informasi sampel (EVSI) secara intuitif untuk memutuskan apakah perlu mengambil data tambahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Trade-off biaya uji tambahan vs penurunan ekspektasi kerugian keputusan</li>
    <li>Kapan keputusan saat ini sudah cukup baik tanpa data baru</li>
    <li>Kapan ketidakpastian terlalu mahal sehingga wajib uji lanjut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tambah data jika penurunan risiko keputusan yang diharapkan (EVSI) melebihi biaya langsung pengambilan sampel (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ekspektasi kerugian keputusan terbaik saat ini. 2. Estimasikan seberapa besar ketidakpastian menyusut bila n ditambah. 3. Bandingkan penghematan risiko dengan biaya uji. 4. Ambil keputusan berhenti atau lanjut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pengujian merusak 1 komponen bernilai Rp2 juta/unit, tetapi selisih risiko keputusan terbaik vs alternatif hanya Rp5 juta, mengambil 10 sampel destruktif baru tidak ekonomis. Latihan: beri satu contoh situasi kebalikan di bidang kesehatan atau teknik sipil.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan analitik eksak integral EVSI tidak diulas di tingkat pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas pengambilan keputusan berbasis kerugian Subbab 10.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menyarankan 'perlu sampel lebih besar' pada setiap laporan tanpa membandingkan manfaat vs biaya pengujian.</p>

  </details>

  <details>
  <summary><h3>C. Mengelola asimetri biaya antara salah rilis dan salah tahan</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengelola asimetri biaya antara salah rilis dan salah tahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan ambang probabilitas posterior yang berbeda saat konsekuensi dua jenis kesalahan tidak seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan ambang keputusan asimetris p* = C_FP / (C_FP + C_FN)</li>
    <li>Mengapa komponen keselamatan tidak boleh memakai ambang simetris 50%</li>
    <li>Penerapan langsung pada inspeksi farmasi dan rekayasa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tindakan menolak/menahan optimal bila P(buruk|y) ≥ C_salah_tahan / (C_salah_tahan + C_salah_rilis) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Taksir biaya relatif salah rilis (meloloskan produk cacat) vs salah tahan (menolak produk baik). 2. Hitung rasio ambang keputusan p*. 3. Bandingkan peluang posterior P(buruk|y) terhadap p*. 4. Dokumentasikan rasionalisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya salah rilis Rp90 juta dan biaya salah tahan Rp10 juta, ambang p* = 10/(10+90) = 0,10 (10%). Begitu peluang cacat melebihi 10%, tahan lot segera! Latihan: hitung p* jika kedua biaya sama besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model utilitas nonlinier penolakan risiko (risk aversion).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan berbasis posterior ke standar keselamatan teknik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ambang keputusan otomatis 50% atau 95% tanpa menimbang rasio biaya kesalahan.</p>

  </details>

  <details>
  <summary><h3>D. Dokumentasi rantai keputusan untuk audit proyek</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah dokumentasi rantai keputusan untuk audit proyek.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan jejak kronologis prior, gelombang data, posterior, ambang, dan keputusan tiap tahap secara transparan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom log: Tahap, Prior, Data baru, Posterior, P(risiko), Ambang p*, Keputusan</li>
    <li>Pencegahan bias ingatan pasca-kejadian (hindsight bias)</li>
    <li>Ketertelusuran alasan perubahan kebijakan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan rasional dinilai dari kualitas proses berbasis informasi pada saat keputusan diambil, bukan semata hasil acak tunggal (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tabel log bertanggal untuk tiap tahap pembaruan. 2. Kunci angka prior sebelum data tahap baru masuk. 3. Catat aksi nyata dan penanggung jawabnya. 4. Tinjau ulang ketepatan asumsi di akhir proyek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Log mutu: Tahap 1 | Beta(2,18) | 3/15 | Beta(5,30) | P(&gt;0,15)=0,41 | p*=0,10 | Tahan &amp; uji 25 unit. Tahap 2 | Beta(5,30) | 1/25 | Beta(6,54) | P(&gt;0,15)=0,08 | p*=0,10 | Rilis lot. Latihan: susun satu baris Tahap 3 jika Tahap 2 menemukan 6/25 cacat.</p>

  <h4>Batas Cakupan</h4>
  <p>Integrasi otomatis dengan sistem ERP pabrik tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin audit untuk kajian kasus penuh Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus log tahap awal setelah keputusan akhir diambil sehingga sejarah pembaruan keyakinan hilang.</p>

  </details>

  <details>
  <summary><h3>E. Transisi dari parameter tunggal ke perbandingan bertahap</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah transisi dari parameter tunggal ke perbandingan bertahap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari bahwa keputusan nyata sering membandingkan dua alternatif sekaligus (A vs B) dan menyiapkan jembatan ke Bab 19.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembaruan paralel dua posterior terpisah</li>
    <li>Pertanyaan kunci P(θ_B &gt; θ_A | data)</li>
    <li>Menghindari asumsi dua kelompok memiliki varians/prior sama tanpa alasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peluang keunggulan relatif P(θ_B &gt; θ_A|y) lebih bermakna bagi keputusan produk dibanding mengecek apakah dua CrI saling tumpang tindih (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perbarui posterior A dan B masing-masing secara independen. 2. Hitung perbedaan Δ = θ_B − θ_A lewat simulasi sampel. 3. Evaluasi P(Δ &gt; 0|y) dan selang kredibel Δ. 4. Bandingkan dengan margin praktis ROPE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjelang penutupan buku, contoh Bab 18 memadukan satu lini cacat sementara Bab 19 memperluas ke dua proporsi independen A vs B. Latihan: tuliskan pertanyaan keputusan praktis dua alternatif di bidang Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail komputasi penuh selisih dua Beta ditempatkan pada Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan mengantar ke dua bab penutup (Bab 18 dan Bab 19).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan B pasti lebih unggul hanya karena titik tengah B lebih besar daripada A tanpa mengecek lebar tumpang tindih posterior.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus — Pembaruan Peluang Cacat Lini Produksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menuntun satu kajian kasus lengkap pengendalian kualitas elektronik dari awal hingga akhir: penetapan prior historis, pembaruan tiga gelombang data cacat, prediksi batch pengiriman, uji sensitivitas prior, dan rekomendasi keputusan.</p>

  <details>
  <summary><h3>A. Merumuskan masalah lini produksi dan menyusun prior historis</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan masalah lini produksi dan menyusun prior historis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah catatan historis pabrik tahun sebelumnya menjadi distribusi prior Beta(α₀,β₀) yang transparan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konteks: lini perakitan modul daya dengan target cacat maksimum 15%</li>
    <li>Riwayat tahun lalu: laju cacat berkisar 8%–22%</li>
    <li>Penerjemahan ke prior Beta(2,8) (E=0,20, lemah moderat) vs Beta(3,17) (E=0,15)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Target kontrak: θ_batas = 0,15. Prior utama ditetapkan Beta(2,8) dengan n₀ = 10 sebagai prior konservatif ringan (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan ringkasan kinerja historis lini. 2. Tentukan rerata dan sebaran prior yang wajar. 3. Cek implikasi prediktif prior (Subbab 2.C). 4. Tetapkan ambang keputusan rilis P(θ &gt; 0,15|y) &lt; 0,10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan Beta(2,8), peluang awal bahwa lini melebihi batas 15% adalah 62,3% — mencerminkan ketidakpastian tinggi sebelum inspeksi baru dijalankan. Latihan: jelaskan alasan memilih n₀=10 alih-alih n₀=100.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memodelkan satu lini tunggal; perbandingan dua lini dibahas pada Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh prosedur Bab 2 dalam kasus industri utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih prior optimistik Beta(1,99) tanpa bukti kuat sehingga menutupi masalah nyata di lini.</p>

  </details>

  <details>
  <summary><h3>B. Pembaruan posterior terhadap data inspeksi baru (k = 6, n = 20)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pembaruan posterior terhadap data inspeksi baru (k = 6, n = 20).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung distribusi posterior eksak, ringkasan pusat/sebaran, 95% CrI, dan peluang melanggar batas 15%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Input inspeksi acak minggu ini: k = 6 cacat dari n = 20 unit</li>
    <li>Posterior eksak Beta(8,22)</li>
    <li>Perhitungan rerata, modus, SD, dan 95% CrI</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beta(2+6, 8+14) = Beta(8,22): E=0,267, Mode=0,250, SD=0,079, 95% CrI [0,127; 0,435] (Bayes, 1763).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa independensi 20 unit sampel lintas shift. 2. Perbarui parameter α₁ dan β₁. 3. Hitung seluruh statistik ringkasan. 4. Evaluasi peluang P(θ &gt; 0,15|y).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah 6 cacat dari 20 unit, peluang bahwa laju cacat sebenarnya melebihi batas 15% melonjak tajam menjadi sekitar 93,8% (dan P(θ&gt;0,30)=32,4%). Latihan: hitung ulang jika data hanya menemukan 2 cacat dari 20 unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas koreksi jika cacat berkelompok dalam satu jam (overdispersi).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kelanjutan angka terverifikasi dari Bab 6 dan Bab 8. Rujukan utama: (Gelman et al., 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'masih aman' hanya karena batas bawah 95% CrI (0,127) sedikit di bawah target 0,15.</p>

  </details>

  <details>
  <summary><h3>C. Prediksi jumlah cacat untuk pengiriman batch berikutnya (m = 10)</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah prediksi jumlah cacat untuk pengiriman batch berikutnya (m = 10).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan distribusi prediktif Beta-Binomial untuk menaksir risiko cacat pengiriman pelanggan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan rerata prediksi cacat pada 10 unit berikutnya</li>
    <li>Peluang tepat 3 cacat dan peluang ≥ 4 cacat</li>
    <li>Implikasi langsung terhadap kebijakan penahanan lot</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada m=10 dengan posterior Beta(8,22): E[ỹ] = 2,67 unit; P(ỹ=3) = 0,223 (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan α₁=8, β₁=22, m=10 ke rumus Beta-Binomial. 2. Hitung peluang tiap ỹ dari 0 hingga 10. 3. Jumlahkan ekor risiko ỹ ≥ 4. 4. Terjemahkan ke jumlah unit cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh ekspektasi 2–3 unit cacat dari setiap 10 unit yang dikirim tanpa sortir — risiko garansi dan reputasi terlalu tinggi untuk dirilis. Latihan: hitung berapa unit baik minimal jika inspeksi 100% tidak dilakukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan biaya pengembalian produk lengkap tidak dimodelkan.</p>

  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Subbab 10.B pada data studi kasus nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung peluang cacat batch baru hanya dengan Binomial(10; 0,267) tanpa memperhitungkan ketidakpastian θ.</p>

  </details>

  <details>
  <summary><h3>D. Analisis sensitivitas prior pada tiga skenario pembanding</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah analisis sensitivitas prior pada tiga skenario pembanding.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan rekomendasi 'tahan lot dan investigasi lini' tidak berubah meski prior diganti menjadi datar atau optimistik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: utama Beta(2,8) → Beta(8,22), E=0,267</li>
    <li>Skenario 2: seragam Beta(1,1) → Beta(7,15), E=0,318</li>
    <li>Skenario 3: optimistik Beta(1,9) → Beta(7,23), E=0,233</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di ketiga skenario (bahkan prior optimistik 10%), P(θ &gt; 0,15|y) tetap sangat tinggi (&gt; 85%) (Kass &amp; Raftery, 1995).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel perbandingan 3 baris prior. 2. Hitung E, 95% CrI, dan P(θ&gt;0,15|y) tiap baris. 3. Verifikasi konsistensi keputusan akhir. 4. Laporkan bobot data w_data = 20/(10+20) = 66,7%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bahkan dengan prior optimistik Beta(1,9) (rerata awal 10%), 6 cacat dari 20 unit menggeser rerata posterior ke 23,3% dan mendukung kuat penghentian rilis. Latihan: uji satu prior sangat optimistik Beta(2,18) dan catat perubahannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus hanya pada keluarga prior Beta.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 16.A secara utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa apakah kesimpulan tetap bertahan di bawah prior datar Beta(1,1).</p>

  </details>

  <details>
  <summary><h3>E. Laporan eksekutif penutup studi kasus lini produksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah laporan eksekutif penutup studi kasus lini produksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan satu halaman yang menyatukan prior, posterior, prediksi, sensitivitas, dan rencana perbaikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel ringkas metrik utama tiga prior</li>
    <li>Paragraf rekomendasi tegas berbasis probabilitas</li>
    <li>Rencana sampel verifikasi pasca-kalibrasi mesin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi final: tahan lot, lakukan inspeksi 100%, audit penyebab cacat, lalu verifikasi ulang dengan minimal n=30 unit baru (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan keputusan di awal laporan. 2. Lampirkan tabel posterior dan sensitivitas. 3. Cantumkan prediksi batch 10 unit. 4. Tetapkan target verifikasi ulang pasca-perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan teladan: 'Tahan lot pengiriman. Data 6/20 cacat menaikkan perkiraan laju cacat menjadi 26,7% (95% CrI 12,7%–43,5%), dengan peluang &gt; 85% melebihi batas kontrak 15% pada ketiga skenario prior.' Latihan: tulis catatan kaki keterbatasan studi kasus ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode root-cause analysis teknik manufaktur (5 Whys/Fishbone).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus satu proporsi sebelum melangkah ke dua proporsi pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakhiri laporan di angka posterior tanpa merumuskan rencana verifikasi pasca-tindakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Inferensi Bayes untuk Beda Dua Proporsi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup memperluas pembaruan Beta-Binomial ke perbandingan dua kelompok independen (θ_A dan θ_B) menggunakan simulasi sampel posterior untuk menghitung sebaran selisih Δ = θ_A − θ_B dan peluang keunggulan langsung.</p>

  <details>
  <summary><h3>A. Pemodelan dua proporsi independen θ_A dan θ_B</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah pemodelan dua proporsi independen θ_A dan θ_B.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun dua model posterior Beta terpisah ketika dua perlakuan atau lini produksi diamati secara saling bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi prior Beta terpisah untuk kelompok A dan B</li>
    <li>Contoh kasus uji A/B halaman daftar produk (n_A=20, k_A=12 vs n_B=20, k_B=7)</li>
    <li>Syarat independensi antar-kelompok dan antar-pengamatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ_A|y_A ~ Beta(1+12, 1+8) = Beta(13,9); θ_B|y_B ~ Beta(1+7, 1+13) = Beta(8,14) dengan prior datar Beta(1,1) (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan dua kelompok tidak berbagi subjek yang sama. 2. Tetapkan prior untuk masing-masing kelompok. 3. Perbarui menjadi dua posterior Beta terpisah. 4. Pastikan urutan pengurangan Δ = θ_A − θ_B konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelompok A (desain baru): 12/20 konversi → Beta(13,9) (E=0,591). Kelompok B (desain lama): 7/20 konversi → Beta(8,14) (E=0,364). Selisih rerata titik = +0,227 (+22,7 poin persen). Latihan: hitung ulang jika dipakai prior Beta(2,2) bagi keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan dua proporsi berpasangan (versi Bayes McNemar) berada di luar lingkup bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas model satu proporsi Bab 6 ke dua populasi independen.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tumpang tindih dua selang 95% CrI individu berarti selisih Δ pasti tidak signifikan.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung sebaran selisih Δ = θ_A − θ_B dengan simulasi posterior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung sebaran selisih Δ = θ_A − θ_B dengan simulasi posterior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil sampel simulasi besar dari masing-masing posterior Beta untuk membentuk distribusi posterior Δ secara akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penarikan S = 200.000 sampel independen θ_A^(s) dan θ_B^(s)</li>
    <li>Pembentukan vektor selisih Δ^(s) = θ_A^(s) − θ_B^(s)</li>
    <li>Perhitungan rerata, 95% CrI, dan P(θ_A &gt; θ_B|y)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(θ_A &gt; θ_B|y) ≈ (1/S) ∑ I(θ_A^(s) &gt; θ_B^(s)); tidak memerlukan rumus integral selisih dua Beta yang rumit (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangkitkan S sampel acak dari Beta(α_A, β_A) dan S sampel dari Beta(α_B, β_B). 2. Kurangkan elemen per elemen menjadi Δ^(s). 3. Hitung proporsi Δ^(s) &gt; 0. 4. Ambil kuantil 2,5% dan 97,5%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil simulasi terverifikasi (seed 42, S=200.000): E[θ_A − θ_B] = +0,228, P(θ_A &gt; θ_B|y) = 0,939 (93,9%), dan 95% CrI = [−0,061; +0,498]. Desain A sangat menjanjikan namun 0 masih sedikit tercakup. Latihan: tafsirkan mengapa 93,9% bukan jaminan pasti.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus eksak integrasi fungsi hipergeometrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip simulasi sampel dari Subbab 4.C dan 8.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menggunakan S=100 sampel simulasi sehingga nilai peluang berubah beberapa persen setiap kali dijalankan ulang.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung risiko relatif (RR) dan rasio odds (OR) posterior</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung risiko relatif (RR) dan rasio odds (OR) posterior.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan sampel posterior yang sama untuk merangkum ukuran efek relatif RR = θ_A/θ_B dan OR.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi langsung tiap pasangan sampel (θ_A^(s), θ_B^(s))</li>
    <li>Mengapa median dan HPDI lebih stabil untuk RR/OR yang menceng kanan</li>
    <li>Kewajiban tetap melaporkan selisih absolut Δ berdampingan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RR^(s) = θ_A^(s) / θ_B^(s); OR^(s) = [θ_A^(s)/(1−θ_A^(s))] / [θ_B^(s)/(1−θ_B^(s))] (Gelman et al., 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan vektor θ_A^(s) dan θ_B^(s) dari Subbab 19.B. 2. Hitung RR^(s) dan OR^(s) untuk tiap baris simulasi. 3. Ringkas dengan median dan 95% CrI. 4. Bandingkan dengan angka absolut Δ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Melaporkan 'konversi meningkat 62% secara relatif' (rasio 0,591/0,364) terdengar berbeda daripada 'naik 22,8 poin persen secara absolut'. Menyajikan keduanya mencegah salah tafsir. Latihan: cek risiko penyebut mendekati nol saat k_B = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Model regresi logistik Bayesian dengan kovariat berada di luar tingkat pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi ukuran selisih absolut Δ dari Subbab 19.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil rasio rerata E[θ_A]/E[θ_B] lalu mengira hasilnya tepat sama dengan E[θ_A/θ_B].</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi keputusan dengan margin ROPE dan nilai kerugian</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah evaluasi keputusan dengan margin ROPE dan nilai kerugian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan sebaran selisih Δ dengan margin praktis minimum δ (mis. +5%) guna memutuskan peluncuran desain A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan P(Δ &gt; 0,05|y) (keunggulan praktis bermakna)</li>
    <li>Perhitungan P(Δ &lt; 0|y) (risiko desain A justru lebih buruk)</li>
    <li>Keputusan: luncurkan, tahan untuk eksperimen lanjutan, atau batalkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi praktis menilai tiga wilayah: Δ &lt; 0 (kerugian), 0 ≤ Δ ≤ δ (trivial), dan Δ &gt; δ (keunggulan bermakna) (McElreath, 2020).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan margin keunggulan minimum δ sebelum analisis. 2. Hitung proporsi sampel Δ^(s) di ketiga wilayah. 3. Timbang biaya perubahan desain terhadap risiko kerugian. 4. Ambil keputusan transparan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus Subbab 19.B (n=20 per versi), P(Δ &gt; 0) = 93,9% tetapi risiko kerugian P(Δ &lt; 0) masih 6,1% dan 95% CrI [−0,061; +0,498] sangat lebar — bijak menambah sampel sebelum peluncuran penuh. Latihan: bandingkan keputusan jika δ = 0,10.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas desain adaptif multi-lengan (A/B/C/D).</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan konsep ROPE Bab 9 dan keputusan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap P(Δ &gt; 0) = 93,9% selalu mewajibkan peluncuran meski biaya salah pilih sangat tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan penutup buku dan perbandingan dengan uji proporsi klasik</h3></summary>

  <p><strong>Catatan:</strong> Fokus subbab ini adalah ringkasan penutup buku dan perbandingan dengan uji proporsi klasik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat keseluruhan pencapaian Buku 32 sekaligus mengaitkannya dengan uji beda dua proporsi klasik pada Buku 17.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan peta belajar Buku 32: prior → likelihood → posterior → prediksi → keputusan</li>
    <li>Perbandingan konseptual hasil 93,9% vs uji Z dua proporsi klasik Buku 17</li>
    <li>Rekomendasi langkah belajar lanjut: MCMC (Stan/PyMC) dan model hierarkis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada n=20 per grup, p_dua_sisi klasik ≈ 0,114 (gagal tolak H₀ pada α=0,05); Bayes tetap memberi informasi kontinu P(θ_A&gt;θ_B)=93,9% tanpa membuang bukti (Kass &amp; Raftery, 1995).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan kejelasan keputusan biner klasik vs sebaran peluang Bayes. 2. Tinjau ulang daftar periksa Bab 11.E pada kasus 19.B. 3. Identifikasi topik lanjutan yang siap dipelajari di luar buku pengantar ini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengetahui bahwa bukti saat ini memberi peluang 93,9% keunggulan (belum cukup untuk kepastian 99%, tetapi jauh dari 'tidak ada beda') membantu tim merencanakan ukuran sampel lanjutan lebih realistis. Latihan: sebutkan satu keunggulan dan satu keterbatasan inferensi Bayes.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup keseluruhan Buku 32; pemodelan multivariat, regresi Bayes, dan MCMC berada pada buku lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Buku 32 dengan rumpun Uji Hipotesis (Buku 17) dan cabang Probabilitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih metode klasik atau Bayes setelah melihat hasil mana yang tampak paling mendukung klaim.</p>

  </details>



  <details>
  <summary><h3>F. Uji sensitivitas prior pada perbandingan dua proporsi pelanggan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji seberapa kokoh keputusan bisnis pada eksperimen dua kelompok ketika asumsi prior digeser dari seragam ke skeptis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kestabilan peluang keunggulan P(p_B &gt; p_A | data) dan selang kredibel 95% selisih proporsi Δ = p_B − p_A di bawah tiga pilihan prior berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan prior seragam, informatif lemah, dan skeptis terhadap konversi</li>
    <li>Cara membedakan kesimpulan yang kokoh dari kesimpulan yang rapuh</li>
    <li>Menyusun laporan sensitivitas ringkas untuk pemangku kepentingan nonteknis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kelompok independen dengan konversi k_A/n_A dan k_B/n_B dimodelkan dengan prior bersama yang setara Beta(α₀, β₀); selisih Δ = p_B − p_A disampel via Monte Carlo (S = 100.000 tarikan, seed = 42) untuk menaksir P(p_B &gt; p_A) dan kuantil 2,5%–97,5% (Gelman et al., 2013; McElreath, 2020).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan tiga prior pembanding: seragam Beta(1,1), informatif lemah Beta(2,2), dan skeptis Beta(2,18). 2. Bentuk posterior masing-masing kelompok Beta(α₀ + k, β₀ + n − k). 3. Ambil sampel acak independen p_A dan p_B lalu hitung Δ. 4. Bandingkan P(Δ &gt; 0) dan selang kredibel 95% antar-skenario untuk menilai ketahanan keputusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Eksperimen retensi: kelompok A = 24/200 (12,0%), kelompok B = 38/200 (19,0%). Hasil simulasi: prior seragam Beta(1,1) memberi P(p_B &gt; p_A) = 0,9725 dan 95% CrI [−0,0014; 0,1402]; prior informatif lemah Beta(2,2) memberi 0,9717 dan [−0,0020; 0,1398]; prior skeptis Beta(2,18) memberi 0,9704 dan [−0,0025; 0,1308]. Karena seluruh skenario memberi peluang keunggulan &gt; 97%, arah kesimpulan sangat kokoh. Latihan: uji ulang apabila ukuran sampel diperkecil menjadi 12/100 dan 19/100.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kedua kelompok independen tanpa korelasi lintas pengguna; analisis klaster atau desain hierarki berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian kasus Bab 19 dengan mengintegrasikan analisis sensitivitas Bab 11 dan interpretasi keputusan berbasis selisih proporsi (Kass &amp; Raftery, 1995; Gelman et al., 2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah prior secara selektif hanya setelah melihat data agar peluang keunggulan melampaui ambang keputusan tertentu.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<ul>
  <li>Bayes, T. (1763). LII. An Essay Towards Solving a Problem in the Doctrine of Chances. <em>Philosophical Transactions of the Royal Society of London</em>, 53, 370–418. https://doi.org/10.1098/rstl.1763.0053</li>
  <li>Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., &amp; Rubin, D. B. (2013). <em>Bayesian Data Analysis</em> (3rd ed.). Chapman &amp; Hall/CRC. ISBN 9781439840955.</li>
  <li>Kass, R. E., &amp; Raftery, A. E. (1995). Bayes Factors. <em>Journal of the American Statistical Association</em>, 90(430), 773–795. https://doi.org/10.1080/01621459.1995.10476572</li>
  <li>McElreath, R. (2020). <em>Statistical Rethinking: A Bayesian Course with Examples in R and Stan</em> (2nd ed.). Chapman &amp; Hall/CRC. ISBN 9780367139919.</li>
</ul>
</details>
