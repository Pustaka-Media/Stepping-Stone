<h1>Pendugaan Titik: Metode Momen dan Maksimum Likelihood</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika — Cabang 11. Statistika — Rumpun 03. Pendugaan Parameter — Buku 10. Cetak biru struktur 21 bab, 108 subbab, lengkap dengan Brief 8 label baku untuk setiap subbab.</p>

<p><strong>Fokus dan Batas Cakupan:</strong> Buku ini membahas konstruksi, derivasi, dan perhitungan penduga titik melalui metode substitusi (plug-in), metode momen (MoM), dan kemungkinan maksimum (MLE), termasuk sifat invariansi, kasus batas non-reguler, optimisasi numerik, serta data tersensor dan terpotong. Evaluasi teoritis sifat kualitas penduga (bias, efisiensi, MSE, CRLB, kecukupan, dan ketidakkekaran) diserahkan ke Buku 11, sedangkan konstruksi selang kepercayaan diserahkan ke Buku 12 dan Buku 13.</p>

<h2>Daftar Bab Buku 10</h2>
<ul>
<li>Bab 1: Kerangka Inferensi Parametrik dan Gagasan Pendugaan Titik</li>
<li>Bab 2: Penduga Titik untuk Rata-Rata dan Lokasi Populasi</li>
<li>Bab 3: Penduga Titik untuk Proporsi dan Peluang Kejadian</li>
<li>Bab 4: Penduga Titik untuk Varians, Simpangan Baku, dan Sebaran</li>
<li>Bab 5: Momen Populasi, Momen Sampel, dan Metode Momen Satu Parameter</li>
<li>Bab 6: Metode Momen untuk Dua Parameter dan Keluarga Kontinu</li>
<li>Bab 7: Metode Momen Umum, Momen Logaritmik, dan Kepekaan Pencilan</li>
<li>Bab 8: Fungsi Kemungkinan (Likelihood) dan Fungsi Log-Likelihood</li>
<li>Bab 9: Fungsi Skor, Persamaan Kemungkinan, dan Uji Turunan Kedua</li>
<li>Bab 10: Maksimum Likelihood Satu Parameter — Model Diskrit</li>
<li>Bab 11: Maksimum Likelihood Satu Parameter — Model Kontinu</li>
<li>Bab 12: Maksimum Likelihood Dua Parameter dan Solusi Multivariat</li>
<li>Bab 13: Sifat Invariansi Maksimum Likelihood (Teorema Zehna)</li>
<li>Bab 14: Kasus Batas, Non-Reguler, dan Kemungkinan Tanpa Turunan</li>
<li>Bab 15: Perbandingan Sistematis Metode Momen dan Maksimum Likelihood</li>
<li>Bab 16: Metode Numerik untuk Maksimum Likelihood tanpa Bentuk Tertutup</li>
<li>Bab 17: Likelihood pada Data Tersensor, Terpotong, dan Dikelompokkan</li>
<li>Bab 18: Latihan Terpadu Metode Momen pada Berbagai Distribusi</li>
<li>Bab 19: Latihan Terpadu Maksimum Likelihood dan Studi Komparatif</li>
<li>Bab 20: Soal Cerita Pemodelan Laju Kedatangan, Reliabilitas, dan Proporsi</li>
<li>Bab 21: Studi Kasus End-to-End: Menduga Konsumsi Air Rumah Tangga</li>
</ul>

<details>
<summary><h2>Bab 1: Kerangka Inferensi Parametrik dan Gagasan Pendugaan Titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan landasan formal inferensi parametrik, membedakan parameter populasi dari penduga dan nilai taksiran sampel, serta menggariskan batas cakupan buku terhadap sifat kualitas penduga (Buku 11) dan selang kepercayaan (Buku 12–13).</p>
  <details>
  <summary><h3>A. Model parametrik, ruang parameter, dan sampel acak</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan objek formal yang akan diduga sebelum memasuki rumus penduga spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan model parametrik, ruang parameter Θ, dan asumsi sampel acak i.i.d. untuk kasus data diskrit maupun kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Struktur keluarga distribusi {f(x; θ) : θ ∈ Θ} untuk peubah acak tunggal</li><li>Perbedaan ruang sampel 𝒳 dan ruang parameter Θ</li><li>Asumsi independen dan berdistribusi identik (i.i.d.) pada sampel X₁, …, Xₙ</li><li>Contoh ruang parameter skalar (ℝ, ℝ₊, (0,1)) dan vektor (ℝ × ℝ₊)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model parametrik adalah koleksi distribusi {f(x; θ) : θ ∈ Θ} dengan θ parameter berdimensi hingga k ≥ 1. Sampel acak berukuran n adalah vektor (X₁, …, Xₙ) dengan fungsi massa/kepadatan bersama f(x₁, …, xₙ; θ) = ∏ᵢ₌₁ⁿ f(xᵢ; θ). Realisasi teramati ditulis huruf kecil (x₁, …, xₙ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi model: (1) tentukan tipe dukungan data (diskrit cacahan, proporsi terbatas, kontinu positif, atau seluruh garis riil); (2) pilih keluarga distribusi f(x; θ) yang selaras dengan dukungan tersebut; (3) nyatakan ruang parameter Θ secara eksplisit; (4) periksa kelayakan asumsi i.i.d. dari protokol pengambilan data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data jumlah gangguan jaringan per jam pada 5 server tercatat (2, 0, 3, 1, 4). Karena berupa cacahan tak-negatif tanpa batas atas baku, model kandidat ialah Poisson(λ) dengan 𝒳 = {0, 1, 2, …} dan Θ = (0, ∞). Latihan: tentukan pasangan (𝒳, Θ) untuk waktu pakai baterai (jam) dan status lulus/gagal produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model nonparametrik (estimasi densitas kernel atau CDF empiris bebas parameter) serta tidak menurunkan uji kebaikan suai formal.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Casella &amp; Berger (2002, Bab 6–7) dan Wasserman (2004, Bab 6). Menjadi prasyarat bagi seluruh Bab 2–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan ruang sampel 𝒳 dengan ruang parameter Θ, misalnya menulis λ ∈ {0, 1, 2, …} pada model Poisson padahal λ dapat bernilai desimal positif.</p>
  </details>
  <details>
  <summary><h3>B. Parameter, statistik, penduga, dan nilai taksiran</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan secara tegas empat objek yang sering dicampuradukkan dalam perhitungan pendugaan titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan parameter θ (konstan tak diketahui), statistik T(X), penduga θ̂(X) (peubah acak), dan taksiran θ̂(x) (bilangan real).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Sifat deterministik parameter populasi θ</li><li>Statistik sebagai fungsi terukur sampel yang bebas dari θ</li><li>Penduga sebagai peubah acak dengan distribusi sampling</li><li>Taksiran (estimate) sebagai realisasi numerik pada satu dataset</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>θ ∈ Θ adalah konstanta tak diketahui. Statistik T = T(X₁, …, Xₙ) tidak memuat parameter tak diketahui. Penduga (estimator) adalah statistik θ̂ = T(X₁, …, Xₙ) yang digunakan untuk mendekati θ. Taksiran (estimate) adalah angka θ̂_obs = T(x₁, …, xₙ) sesudah data teramati.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan validitas penduga: (1) pastikan rumus θ̂ hanya bergantung pada X₁, …, Xₙ dan konstanta diketahui; (2) bila θ muncul di sisi kanan rumus θ̂, statistik tersebut bukan penduga yang sah; (3) gunakan notasi huruf kapital untuk sifat teoretis penduga dan huruf kecil untuk hitungan data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel (12, 15, 18, 15), X̄ = (1/4)∑ Xᵢ adalah penduga (peubah acak), sedangkan x̄ = (12+15+18+15)/4 = 15,0 adalah taksiran titik. Jika seseorang menulis θ̂ = X̄ − μ dengan μ tak diketahui, itu bukan statistik yang sah. Latihan: klasifikasikan ∑(Xᵢ − μ₀)²/n (μ₀ diketahui) dan ∑(Xᵢ − μ)²/n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sebaran sampling lengkap X̄ atau S² yang sudah menjadi fokus cabang Distribusi dan Sebaran Sampel.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wackerly, Mendenhall, &amp; Scheaffer (2008, Bab 8.1) dan Rice (2007, Bab 8.1). Mendukung ketepatan notasi di Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut angka x̄ = 15,0 sebagai penduga acak atau menuliskan pernyataan peluang P(14 &lt; μ &lt; 16) seolah parameter tetap bersifat acak.</p>
  </details>
  <details>
  <summary><h3>C. Keteridentifikasian parameter dalam model parametrik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan parameter yang hendak diduga memang dapat dibedakan oleh distribusi data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengenali kondisi teridentifikasi (identifiable) dan menunjukkan contoh model yang gagal diidentifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi formal keteridentifikasian: θ₁ ≠ θ₂ ⇒ P_θ₁ ≠ P_θ₂</li><li>Konsekuensi ketidakteridentifikasian terhadap keunikan penduga</li><li>Contoh overparameterization pada model rata-rata dan selisih</li><li>Cara memulihkan identifiabilitas lewat kendala parameter</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga {P_θ : θ ∈ Θ} teridentifikasi bila pemetaan θ ↦ P_θ bersifat injektif: untuk setiap θ₁, θ₂ ∈ Θ, jika P_θ₁(A) = P_θ₂(A) untuk semua himpunan terukur A, maka θ₁ = θ₂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat identifiabilitas: (1) tuliskan distribusi data dalam fungsi parameter gabungan; (2) cari apakah dua vektor berbeda (θ₁, θ₂) menghasilkan fungsi massa/kepadatan yang persis sama untuk semua x; (3) jika ya, model tak teridentifikasi dan perlu reparameterisasi (mis. definisikan δ = μ + η).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model X ~ Normal(μ + c, σ²) dengan μ dan c sama-sama tak diketahui tidak teridentifikasi: pasangan (μ = 10, c = 2) dan (μ = 7, c = 5) memberi distribusi identik Normal(12, σ²). Solusinya ialah menetapkan satu parameter tunggal θ = μ + c. Latihan: periksa identifiabilitas X ~ Binomial(n, p₁p₂) bila hanya X dan n yang diamati.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identifiabilitas kausal atau sistem persamaan struktural multivariat.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Definisi 11.2.1 &amp; Bab 7.2) dan Wasserman (2004, Bab 9.4). Penting saat membaca Bab 6 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kegagalan menemukan penduga unik selalu disebabkan oleh ukuran sampel n yang terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi metode konstruksi penduga titik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbedaan filosofis antara pendekatan plug-in, metode momen, dan kemungkinan maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pendekatan konstruksi penduga yang sesuai berdasarkan ketersediaan bentuk analitik distribusi dan tujuan perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Penduga plug-in empiris berbasis fungsi distribusi F̂ₙ</li><li>Metode momen (MoM) berbasis kesamaan momen teoritis dan sampel</li><li>Maksimum likelihood (MLE) berbasis pemaksimuman peluang bersama</li><li>Kapan pendekatan ad-hoc gagal dan memerlukan prinsip sistematis</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan plug-in menduga fungsional T(F) dengan T(F̂ₙ). MoM menyelesaikan m_k′ = μ_k′(θ) untuk k = 1, …, d. MLE menyelesaikan θ̂_MLE = arg max_{θ ∈ Θ} L(θ; x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pemetaan metode: (1) bila parameter adalah fungsi sederhana dari ekspektasi/momen dan bentuk densitas rumit, mulai dengan MoM; (2) bila PDF/PMF diketahui penuh dan dukungan data jelas, konstruksikan MLE; (3) pada model tanpa solusi tertutup, gunakan MoM sebagai tebakan awal untuk iterasi MLE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menduga θ pada Uniform(0, θ) dari sampel (2, 7, 4, 9), MoM memberi θ̂_MoM = 2x̄ = 2(5,5) = 11,0, sedangkan MLE memberi θ̂_MLE = max xᵢ = 9,0. Perbedaan konstruksi ini mencerminkan fokus MoM pada rata-rata versus MLE pada batas dukungan. Latihan: tentukan metode tercepat untuk menduga mean distribusi tidak diketahui.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan kualitas optimalitas (UMVUE, batas Cramér–Rao, MSE minimum) karena menjadi materi utama Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.4–8.5) dan Hogg, McKean, &amp; Craig (2019, Bab 6.1). Menjadi peta seluruh Bab 5–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap MoM dan MLE selalu menghasilkan rumus yang berbeda, atau mengira hanya satu rumus yang sah untuk setiap parameter.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan buku terhadap Buku 11, 12, dan 13</h3></summary>
  <p><strong>Catatan:</strong> Menjaga fokus Buku 10 murni pada konstruksi, derivasi, dan perhitungan penduga titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami pembagian peran antara pendugaan titik (Buku 10), evaluasi sifat penduga (Buku 11), dan selang kepercayaan (Buku 12–13).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Fokus Buku 10: merumuskan, menurunkan, dan menghitung penduga titik</li><li>Pengalihan pembuktian bias, efisiensi, MSE, CRLB, dan kecukupan ke Buku 11</li><li>Pengalihan selang kepercayaan rata-rata, proporsi, selisih, dan varians ke Buku 12–13</li><li>Standar pelaporan pendugaan titik yang jujur (satuan, n, asumsi model)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran titik θ̂ = g(x₁, …, xₙ) selalu dilaporkan sebagai pasangan (θ̂, satuan, n, model asumsi). Evaluasi kuadrat galat E[(θ̂ − θ)²] hanya dikutip sebagai catatan orientasi tanpa derivasi teori keputusan penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa pelaporan Buku 10: (1) sebutkan model parametrik dan parameter target; (2) nyatakan metode konstruksi (plug-in/MoM/MLE); (3) tampilkan nilai numerik beserta satuan fisik; (4) cantumkan keterbatasan ukuran sampel dan tidak adanya ukuran ketidakpastian interval.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan survei menulis: rata-rata konsumsi air = 182,4 L/rumah/hari (taksiran MLE Normal, n = 20 rumah tangga). Buku 10 berhenti pada angka 182,4 ini beserta cara perhitungannya; apakah angka tersebut paling efisien dibahas di Buku 11 dan selang 95%-nya dibahas di Buku 12. Latihan: identifikasi klaim yang melampaui cakupan Buku 10 dalam laporan contoh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji hipotesis (Buku 14–18), regresi (Buku 19–23), atau pendugaan Bayesian penuh (Buku 28–32).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.1–7.2). Menjamin batas antarbuku dalam rumpun 03. Pendugaan Parameter tetap bersih.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan taksiran titik tunggal tanpa menyebutkan n dan asumsi distribusi, seolah angka tunggal tersebut bebas dari keragaman sampling.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Penduga Titik untuk Rata-Rata dan Lokasi Populasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi penduga titik parameter lokasi μ menggunakan rata-rata sampel, median sampel, dan rata-rata terpangkas beserta sifat ekuivariansi lokasinya.</p>
  <details>
  <summary><h3>A. Rata-rata sampel sebagai penduga alami nilai tengah</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi dan rumus rata-rata sampel sebagai penduga plug-in momen pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan dan menghitung penduga rata-rata sampel X̄ serta memverifikasi sifat linieritasnya terhadap transformasi skala-lokasi.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Representasi X̄ sebagai integral terhadap distribusi empiris F̂ₙ</li><li>Sifat ekuivariansi afin: aX̄ + b untuk data Yᵢ = aXᵢ + b</li><li>Keterkaitan X̄ dengan minimisasi jumlah kuadrat simpangan ∑(xᵢ − c)²</li><li>Pengaruh nilai ekstrem tunggal terhadap nilai X̄</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>X̄ = (1/n) ∑ᵢ₌₁ⁿ Xᵢ = arg min_{c ∈ ℝ} ∑ᵢ₌₁ⁿ (Xᵢ − c)². Fungsi pengaruh (influence) satu pengamatan baru x_{n+1} menggeser rata-rata sebesar (x_{n+1} − x̄ₙ)/(n + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan dan verifikasi: (1) jumlahkan seluruh nilai x₁, …, xₙ; (2) bagi dengan n; (3) periksa bahwa nilai x̄ selalu terletak di antara min(xᵢ) dan max(xᵢ); (4) verifikasi sifat penyeimbangan ∑(xᵢ − x̄) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data waktu respons server (ms) untuk n = 5 permintaan adalah (42, 45, 39, 44, 40). Jumlah = 210, sehingga x̄ = 210/5 = 42,0 ms. Jika satu permintaan mengalami gangguan hingga 190 ms, rata-rata melonjak ke (210 + 190)/6 = 66,7 ms (bergeser 24,7 ms). Latihan: buktikan bahwa ∑(xᵢ − c)² diminimalkan tepat di c = x̄.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sebaran t-Student atau selang kepercayaan μ.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.2) dan Wackerly et al. (2008, Bab 8.1). Terhubung dengan Bab 5 (MoM) dan Bab 11 (MLE Normal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata sampel tanpa memeriksa apakah satu pencilan data salah ketik mendominasi total jumlah.</p>
  </details>
  <details>
  <summary><h3>B. Median sampel dan statistik orde tengah</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan median sampel sebagai penduga parameter lokasi yang tidak peka terhadap ekor ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan median sampel x̃ dari statistik orde untuk n ganjil maupun genap serta mengaitkannya dengan minimisasi jumlah simpangan mutlak.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Notasi statistik orde X_(1) ≤ X_(2) ≤ … ≤ X_(n)</li><li>Rumus median sampel untuk n ganjil dan n genap</li><li>Minimisasi ∑|xᵢ − c| oleh median sampel</li><li>Ketahanan median terhadap pergeseran satu pengamatan ekstrem</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika n = 2k + 1 ganjil, x̃ = x_(k+1). Jika n = 2k genap, x̃ = (x_(k) + x_(k+1))/2. Median memenuhi x̃ ∈ arg min_{c ∈ ℝ} ∑ᵢ₌₁ⁿ |xᵢ − c|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) urutkan seluruh data dari terkecil ke terbesar; (2) periksa paritas n; (3) ambil nilai tengah tunggal bila n ganjil atau rata-rata dua nilai tengah bila n genap; (4) laporkan satuan fisik yang sama dengan data asli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data waktu respons (39, 40, 42, 44, 45), median adalah x_(3) = 42,0 ms. Ketika nilai ekstrem 190 ms ditambahkan sehingga n = 6, data terurut menjadi (39, 40, 42, 44, 45, 190) dan mediannya menjadi (42 + 44)/2 = 43,0 ms (hanya bergeser 1,0 ms). Latihan: hitung median sampel dan bandingkan dengan x̄ pada data pendapatan (4, 5, 5, 6, 7, 50) juta rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan formal titik patah (breakdown point) 50% secara teoritis diserahkan ke Buku 11 (ketidakkekaran penduga).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Hogg, McKean, &amp; Craig (2019, Bab 4.4) dan Rice (2007, Bab 10.3). Menjadi jembatan menuju MLE Laplace pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung median dari data yang belum diurutkan atau memakai indeks (n+1)/2 tanpa membedakan kasus n genap.</p>
  </details>
  <details>
  <summary><h3>C. Rata-rata terpangkas (trimmed mean) dan kompromi lokasi</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani X̄ dan median sampel untuk distribusi agak berekor berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung rata-rata terpangkas α% dengan benar serta membandingkan perilakunya terhadap X̄ dan median.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi pemangkasan simetris α pada kedua ekor data terurut</li><li>Rumus r = ⌊αn⌋ dan jumlah pengamatan tersisa n − 2r</li><li>Kasus khusus α = 0 (rata-rata sampel) dan batas α → 0,5 (median)</li><li>Penggunaan praktis pada penilaian juri dan pengukuran sensor</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 0 ≤ α &lt; 0,5 dan r = ⌊αn⌋, rata-rata terpangkas adalah x̄_α = (1/(n − 2r)) ∑ᵢ₌ᵣ₊₁ⁿ⁻ʳ x_(i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) urutkan data x_(1) ≤ … ≤ x_(n); (2) hitung r = ⌊αn⌋; (3) buang r nilai terkecil dan r nilai terbesar (total 2r nilai); (4) hitung rata-rata aritmetika dari n − 2r pengamatan tengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data terurut kecepatan aliran air (cm/s) untuk n = 10 adalah (18, 29, 30, 31, 31, 32, 33, 33, 34, 69). Rata-rata penuh x̄ = 340/10 = 34,0 cm/s. Dengan α = 0,10, r = ⌊1,0⌋ = 1, sehingga data tersisa 8 nilai (jumlah 253) dan x̄_{0,10} = 253/8 = 31,625 cm/s. Latihan: hitung x̄_{0,20} dan bandingkan dengan median sampel 31,5 cm/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas M-estimator Huber atau Winsorized mean secara mendalam (dialihkan ke pengayaan ketidakkekaran di Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 10.3). Melengkapi spektrum penduga lokasi selain momen pertama.</p>
  <h4>Kesalahan umum</h4>
  <p>Memangkas hanya dari satu ekor data sehingga menghasilkan estimasi lokasi yang miring secara sistematis.</p>
  </details>
  <details>
  <summary><h3>D. Ekuivariansi lokasi-skala sebagai kriteria kewajaran konstruksi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah rumus penduga lokasi berperilaku konsisten saat satuan ukur diubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat ekuivariansi lokasi-skala untuk X̄, median, dan rata-rata terpangkas.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Transformasi satuan Yᵢ = aXᵢ + b dengan a &gt; 0 (mis. Celsius ke Fahrenheit)</li><li>Persyaratan T(aX + b) = aT(X) + b untuk penduga lokasi</li><li>Perilaku statistik orde di bawah transformasi monoton naik</li><li>Dampak perubahan tanda a &lt; 0 pada pengurutan data</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penduga T disebut ekuivarian lokasi-skala bila untuk setiap a &gt; 0 dan b ∈ ℝ berlaku T(aX₁ + b, …, aXₙ + b) = aT(X₁, …, Xₙ) + b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) substitusikan Yᵢ = aXᵢ + b (a &gt; 0) ke rumus penduga T; (2) faktorkan konstanta a dan pisahkan penjumlahan b; (3) periksa apakah kembali ke bentuk aT(X) + b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu 4 ruangan dalam Celsius (20, 22, 24, 26) memiliki x̄ = 23,0 °C, konversi Fahrenheit Y = 1,8X + 32 menghasilkan (68, 71,6, 75,2, 78,8) dengan ȳ = 1,8(23,0) + 32 = 73,4 °F tanpa perlu mengulang seluruh penjumlahan. Latihan: buktikan median sampel memenuhi T(aX + b) = aT(X) + b untuk a &gt; 0 dan juga untuk a &lt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekuivariansi grup Lie umum atau teorema Hunt–Stein.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 6.4). Digunakan kembali pada Bab 13 (sifat invariansi MLE).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa jika a &lt; 0, urutan statistik orde terbalik sehingga Y_(k) = aX_(n−k+1) + b.</p>
  </details>
  <details>
  <summary><h3>E. Memilih penduga lokasi pada distribusi simetris vs miring</h3></summary>
  <p><strong>Catatan:</strong> Memandu pemilihan awal antara rata-rata, median, dan rata-rata terpangkas sebelum menentukan model parametrik penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan mengapa parameter pusat distribusi miring (mis. Log-Normal atau Eksponensial) menuntut kejelasan apakah targetnya mean atau median.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Perbedaan nilai mean μ dan median m pada distribusi miring kanan</li><li>Relasi eksak pada Eksponensial: median = (ln 2)·mean ≈ 0,693·μ</li><li>Relasi eksak pada Log-Normal: median = e^μ vs mean = e^{μ + σ²/2}</li><li>Bahaya mencampuradukkan target parameter saat membandingkan penduga</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada X ~ Exp(β) (mean β), median populasi adalah m = β ln 2 ≈ 0,693β. Pada X ~ Log-Normal(μ, σ²), E[X] = e^{μ + σ²/2} dan Median(X) = e^μ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan target: (1) tentukan apakah keputusan praktis membutuhkan total agregat (pilih mean E[X]) atau nilai tipikal pelanggan (pilih median); (2) sesuaikan penduga dengan parameter target tersebut; (3) jika memakai distribusi parametrik miring, transformasikan parameter secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu tunggu antrean dimodelkan Exp(β) dengan β = 10 menit. Mean populasi = 10 menit, sedangkan median populasi = 10 ln 2 ≈ 6,93 menit. Menduga mean dengan median sampel secara langsung akan mengarah ke 6,93 menit, bukan 10 menit. Latihan: hitung rasio mean/median untuk Log-Normal dengan σ = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kemencengan (skewness test) formal atau perbandingan MSE asimtotik (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wackerly et al. (2008, Bab 4.6) dan Rice (2007, Bab 10.3). Menjadi pengingat penting saat menafsirkan Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap median sampel selalu menduga parameter yang sama dengan rata-rata sampel untuk semua keluarga distribusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Penduga Titik untuk Proporsi dan Peluang Kejadian</h2></summary>
<p><strong>Catatan:</strong> Bab ini fokus pada pendugaan parameter proporsi populasi p pada percobaan biner, peluang kejadian majemuk, rasio multinomial, serta kasus batas kejadian sangat jarang (X = 0 atau X = n).</p>
  <details>
  <summary><h3>A. Model Bernoulli, Binomial, dan proporsi sampel p̂</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penduga titik standar untuk peluang sukses tunggal p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu merumuskan Xᵢ ~ Bernoulli(p) dan menghitung p̂ = X/n beserta tafsiran frekuensi relatifnya.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Representasi indikator biner Xᵢ ∈ {0, 1}</li><li>Jumlah sukses X = ∑ Xᵢ ~ Binomial(n, p)</li><li>Proporsi sampel p̂ = X/n sebagai kasus khusus rata-rata sampel</li><li>Rentang nilai p̂ ∈ {0, 1/n, 2/n, …, 1}</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X ~ Binomial(n, p) dengan p ∈ [0, 1], penduga titik proporsi adalah p̂ = X/n = (1/n) ∑ᵢ₌₁ⁿ Xᵢ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan setiap percobaan bersifat dikotomis dan independen dengan peluang sukses tetap p; (2) cacah jumlah sukses x dan total percobaan n; (3) hitung p̂ = x/n; (4) nyatakan juga dalam persentase bila relevan namun simpan pecahan eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari n = 80 botol sampel acak, ditemukan x = 6 botol bocor. Taksiran titik proporsi cacat ialah p̂ = 6/80 = 0,075 (atau 7,5%). Latihan: jika n = 250 pelanggan dan 185 menyatakan puas, hitung p̂ beserta komplemennya q̂ = 1 − p̂.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas selang kepercayaan Wald/Wilson/Clopper–Pearson (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wackerly et al. (2008, Bab 8.1) dan Casella &amp; Berger (2002, Bab 7.2). Menjadi dasar MLE diskrit pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan model Binomial pada sampel tanpa pengembalian dari populasi kecil N (seharusnya model Hipergeometrik pada Bab 10).</p>
  </details>
  <details>
  <summary><h3>B. Pendugaan proporsi dengan data terboboti dan strata sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus ketika beberapa kelompok sampel tidak proporsional terhadap populasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penduga proporsi gabungan yang tepat memakai bobot ukuran populasi N_h.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Mengapa rata-rata sederhana dari proporsi kelompok bisa meleset</li><li>Rumus bobot strata W_h = N_h / N</li><li>Penduga proporsi populasi terboboti p̂_st = ∑ W_h p̂_h</li><li>Penerapan pada survei multi-wilayah</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk H strata dengan ukuran populasi N_h (N = ∑ N_h) dan proporsi sampel p̂_h = x_h/n_h, penduga titik gabungan adalah p̂_st = ∑_{h=1}^H (N_h/N) p̂_h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) hitung proporsi sampel masing-masing strata p̂_h; (2) hitung bobot populasi W_h = N_h/N dan pastikan ∑ W_h = 1; (3) kalikan dan jumlahkan ∑ W_h p̂_h; (4) bandingkan dengan p̂ mentah (∑ x_h)/(∑ n_h) untuk mendeteksi bias komposisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Wilayah A (N₁ = 800, W₁ = 0,80) memberi 20/100 sukses (p̂₁ = 0,20). Wilayah B (N₂ = 200, W₂ = 0,20) memberi 60/100 sukses (p̂₂ = 0,60). Rata-rata mentah = 80/200 = 0,40, padahal penduga terboboti adalah p̂_st = 0,80(0,20) + 0,20(0,60) = 0,28. Latihan: hitung ulang bila N₁ = 500 dan N₂ = 500.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus varians optimal alokasi Neyman (dibahas di cabang Survei).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 7.4). Menunjukkan bagaimana struktur sampling mengubah rumus penduga titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan sampel dari strata tak proporsional seolah berasal dari satu sampel acak sederhana.</p>
  </details>
  <details>
  <summary><h3>C. Pendugaan vektor peluang pada model Multinomial</h3></summary>
  <p><strong>Catatan:</strong> Memperluas proporsi tunggal menjadi beberapa kategori saling lepas sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung penduga titik vektor proporsi (p̂₁, …, p̂_k) dengan kendala ∑ p̂_j = 1.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Model Multinomial(n; p₁, …, p_k) dengan k ≥ 3 kategori</li><li>Frekuensi relatif p̂_j = X_j / n</li><li>Kendala jumlah tetap ∑_{j=1}^k X_j = n dan ∑_{j=1}^k p_j = 1</li><li>Pendugaan peluang gabungan beberapa kategori sekaligus</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk (X₁, …, X_k) ~ Multinomial(n; p₁, …, p_k), penduga titiknya adalah p̂_j = X_j / n untuk j = 1, …, k, memenuhi ∑ p̂_j = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan kategori bersifat saling lepas dan menyeluruh; (2) catat cacahan x_j dan verifikasi ∑ x_j = n; (3) bagi tiap x_j dengan n; (4) untuk peluang gabungan kategori A ∪ B, jumlahkan p̂_A + p̂_B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Survei preferensi kemasan pada n = 120 pembeli mencatat kaca = 36, kaleng = 54, dan plastik = 30. Taksiran titiknya adalah (p̂₁, p̂₂, p̂₃) = (36/120, 54/120, 30/120) = (0,30; 0,45; 0,25), dengan jumlah tepat 1,00. Latihan: tentukan taksiran peluang pembeli tidak memilih plastik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji independensi chi-kuadrat tabel kontingensi (Buku 28).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Hogg et al. (2019, Bab 6.1) dan Rice (2007, Bab 8.5). Terkait langsung dengan data histogram Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa kategori terakhir p_k = 1 − ∑_{j=1}^{k−1} p_j tidak bebas secara aljabar.</p>
  </details>
  <details>
  <summary><h3>D. Kasus batas X = 0 atau X = n dan kejadian sangat jarang</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kelemahan tafsiran praktis p̂ = 0 saat sampel belum memuat satupun kejadian sukses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami keterbatasan p̂ = 0 pada sampel kecil serta mengenal pendekatan pemulusan Laplace dan batas atas praktis rule of three.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Mengapa X = 0 tidak membuktikan p = 0 di populasi</li><li>Penduga pemulusan Laplace (add-one): (x + 1)/(n + 2)</li><li>Penduga Agresti–Coull sederhana sebagai catatan perbandingan</li><li>Aturan praktis batas atas rule of three: 3/n untuk 95% saat x = 0</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat x = 0, penduga baku memberi p̂ = 0, sedangkan pemulusan Laplace memberi p̂_Lap = (x + 1)/(n + 2) dan batas atas aproksimasi 95% rule of three adalah p_atas ≈ 3/n (dari (1 − p)^n = 0,05).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) jika x = 0 dan n besar, hitung batas atas kasar 3/n untuk komunikasi risiko; (2) nyatakan dengan jelas bahwa 0/n adalah taksiran titik MLE, bukan jaminan ketiadaan risiko; (3) bila memerlukan penduga positif untuk perhitungan log/odds, laporkan penggunaan pemulusan secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam uji 60 komponen elektronik baru tidak ditemukan kegagalan (x = 0). Taksiran titik baku p̂ = 0/60 = 0,00, tetapi rule of three mengindikasikan tingkat cacat masih mungkin mencapai 3/60 = 0,05 (5%). Sementara itu, pemulusan Laplace memberi (0 + 1)/(60 + 2) ≈ 0,0161. Latihan: turunkan 3/n dari (1 − p)^n = 0,05 memakai pendekatan e^{−np} ≈ 0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendugaan Bayesian Beta-Binomial lengkap sebagai teori formal (Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 6 &amp; 11). Relevan bagi pengendalian mutu dan keamanan produk.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tingkat kegagalan pasti 0% di populasi hanya karena 0 kegagalan muncul pada sampel n = 30.</p>
  </details>
  <details>
  <summary><h3>E. Pendugaan peluang kejadian majemuk dan fungsi dari p</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menduga fungsi nonlinear sederhana dari proporsi seperti odds dan peluang dua kegagalan berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung penduga plug-in untuk odds ω = p/(1−p) dan peluang sistem seri/paralel dari p̂.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Odds kejadian ω = p/(1 − p) dan log-odds logit(p)</li><li>Peluang k kegagalan independen p^k</li><li>Keandalan sistem paralel dua komponen 1 − (1 − p)²</li><li>Masalah pembagian nol pada odds saat p̂ = 1</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penduga substitusi (plug-in) untuk fungsi g(p) adalah g(p̂). Misalnya ω̂ = p̂/(1 − p̂) untuk p̂ &lt; 1 dan R̂_paralel = 1 − (1 − p̂)².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung p̂ = x/n; (2) periksa apakah p̂ berada dalam domain fungsi g (mis. p̂ ≠ 0 dan p̂ ≠ 1 untuk logit); (3) substitusikan p̂ ke g(p); (4) catat bahwa untuk MLE, sifat ini dijamin oleh Teorema Invariansi pada Bab 13.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu jenis pompa bekerja dengan peluang sukses p̂ = 18/20 = 0,90. Odds bekerja ω̂ = 0,90/0,10 = 9,0. Jika dua pompa independen dipasang paralel, taksiran keandalan sistem adalah 1 − (1 − 0,90)² = 1 − 0,01 = 0,99. Latihan: hitung taksiran peluang sedikitnya satu pompa gagal dari 3 pompa identik yang dipasang seri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode delta untuk menghitung galat baku g(p̂) (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Teorema 7.2.10). Menjadi penghubung konkret menuju Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan E[ω̂] = p/(1−p) hanya karena ω̂ = p̂/(1−p̂) (ekspektasi fungsi nonlinear tidak sama dengan fungsi dari ekspektasi).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Penduga Titik untuk Varians, Simpangan Baku, dan Sebaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penduga titik parameter sebaran σ² dan σ — membandingkan pembagi n dan n−1, kasus μ diketahui versus tak diketahui, serta ukuran sebaran alternatif seperti IQR dan koefisien variasi.</p>
  <details>
  <summary><h3>A. Varians sampel dengan pembagi n versus n−1</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua rumus penduga varians yang muncul dari prinsip berbeda (plug-in/MLE vs koreksi derajat bebas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung baik S_n² = (1/n)∑(xᵢ−x̄)² maupun S² = (1/(n−1))∑(xᵢ−x̄)² serta memahami rasio eksaknya.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Rumus S_n² (pembagi n) dari momen pusat kedua sampel</li><li>Rumus S² (pembagi n−1) dan derajat bebas df = n−1</li><li>Relasi eksak S² = [n/(n−1)] S_n²</li><li>Mengapa perbedaan kedua angka mengecil saat n besar</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S_n² = (1/n) ∑ᵢ₌₁ⁿ (Xᵢ − X̄)² dan S² = (1/(n−1)) ∑ᵢ₌₁ⁿ (Xᵢ − X̄)². Berlaku identitas S² = (n/(n−1)) S_n² untuk n ≥ 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung x̄; (2) hitung simpangan kuadrat (xᵢ − x̄)² dan jumlahkan menjadi SS = ∑(xᵢ − x̄)²; (3) bagi SS dengan n untuk S_n² atau dengan n−1 untuk S²; (4) untuk stabilitas numerik, hindari rumus ∑xᵢ² − nx̄² bila angka besar dan varians kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data kadar gula (mg/dL) n = 5 adalah (96, 100, 102, 98, 104). Rata-rata x̄ = 100. Simpangan kuadrat = (16, 0, 4, 4, 16), sehingga SS = 40. Maka s_n² = 40/5 = 8,0 (mg/dL)² dan s² = 40/4 = 10,0 (mg/dL)². Latihan: hitung rasio s²/s_n² untuk n = 5, n = 20, dan n = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal E[S²] = σ² dan E[S_n²] = [(n−1)/n]σ² (bias varians) dibahas tuntas di Buku 11 Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.2) dan Wackerly et al. (2008, Bab 8.2). Menjadi dasar perbandingan MoM vs MLE Normal di Bab 6 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira S_n² selalu salah secara prinsip; pada kenyataannya S_n² justru muncul alami sebagai penduga MoM sekaligus MLE Normal.</p>
  </details>
  <details>
  <summary><h3>B. Varians saat rata-rata populasi μ diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana informasi μ mengubah baik jumlah kuadrat maupun pembaginya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penduga σ̂₀² = (1/n)∑(xᵢ−μ₀)² ketika nilai μ = μ₀ benar-benar diketahui dari desain atau teori.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Perbedaan pusat simpangan: μ₀ diketahui vs x̄ diestimasi</li><li>Dekomposisi ∑(xᵢ − μ₀)² = ∑(xᵢ − x̄)² + n(x̄ − μ₀)²</li><li>Mengapa pembagi tetap n (tidak kehilangan 1 derajat bebas)</li><li>Contoh kalibrasi alat dengan nilai standar baku μ₀</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika μ = μ₀ diketahui, penduga varians standar adalah σ̂₀² = (1/n) ∑ᵢ₌₁ⁿ (Xᵢ − μ₀)².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan μ₀ adalah nilai teoritis eksak yang tidak dihitung dari sampel yang sama; (2) hitung selisih (xᵢ − μ₀)² untuk tiap pengamatan; (3) jumlahkan dan bagi dengan n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengujian timbangan terhadap anak timbangan baku μ₀ = 100,0 g, terbaca (99,6; 100,2; 100,4; 99,8). Simpangan kuadrat terhadap 100,0 = (0,16 + 0,04 + 0,16 + 0,04) = 0,40. Jadi σ̂₀² = 0,40/4 = 0,10 g². Latihan: bandingkan dengan s² jika μ dianggap tak diketahui (di sini x̄ = 100,0, sehingga s² = 0,40/3 ≈ 0,133 g²).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sebaran chi-kuadrat nσ̂₀²/σ² ~ χ²_n (dibahas di cabang Distribusi Sampel).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2). Mendukung Bab 11B (MLE Normal dengan μ diketahui).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai x̄ menggantikan μ₀ tetapi tetap membagi dengan n tanpa sadar bahwa itu merupakan penduga berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Penduga simpangan baku dan akibat ketidaksamaan Jensen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa akar kuadrat dari penduga varians tidak otomatis mempertahankan sifat liniernya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung S = √S² dan S_n = √S_n² serta menyatakan ketidaksamaan E[S] ≤ σ lewat ketidaksamaan Jensen.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Transformasi akar kuadrat untuk mengembalikan satuan asli data</li><li>Konkavitas fungsi g(t) = √t pada t ≥ 0</li><li>Implikasi ketidaksamaan Jensen: E[√S²] ≤ √E[S²] = σ</li><li>Catatan satuan dan kehati-hatian pelaporan</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>S = √S² dan S_n = √S_n². Karena φ(t) = √t cekung ketat, jika Var(S²) &gt; 0 maka E[S] &lt; √E[S²] = σ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung s² (atau s_n²) dengan presisi penuh; (2) tarik akar kuadrat di langkah terakhir; (3) cantumkan satuan asli (mis. g, bukan g²); (4) jangan membulatkan s² sebelum menarik akar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan data kadar gula dengan s² = 10,0 (mg/dL)², diperoleh s = √10,0 ≈ 3,162 mg/dL, sedangkan s_n = √8,0 ≈ 2,828 mg/dL. Perbedaan keduanya sebesar 0,334 mg/dL signifikan saat n = 5. Latihan: hitung selisih s − s_n untuk n = 50 jika s_n = 10,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor koreksi c₄(n) agar E[S/c₄] = σ untuk data Normal diserahkan ke Buku 11 dan Pengendalian Kualitas (Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Hogg et al. (2019, Bab 4.2) dan Casella &amp; Berger (2002, Teorema 4.7.7). Terkait dengan invariansi MLE pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa karena E[S²] = σ², maka pasti E[S] = σ (mengabaikan sifat nonlinear akar kuadrat).</p>
  </details>
  <details>
  <summary><h3>D. Penduga koefisien variasi (CV) untuk sebaran relatif</h3></summary>
  <p><strong>Catatan:</strong> Menduga tingkat penyebaran relatif terhadap rata-rata pada data rasio positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penduga plug-in koefisien variasi CV̂ = S/X̄ dan memeriksa syarat penggunaannya.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi CV = σ/μ untuk data positif (μ &gt; 0)</li><li>Sifat bebas satuan (dimensi hilang)</li><li>Rumus penduga CV̂ = S/X̄ (atau S_n/X̄)</li><li>Larangan penggunaan pada skala interval bertitik nol sembarang (mis. °C)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X bernilai positif dengan μ &gt; 0, CV = σ/μ dan penduga titiknya adalah CV̂ = S/X̄ (sering dinyatakan dalam persen: 100% × S/X̄).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan data berskala rasio dengan titik nol bermakna fisik; (2) hitung x̄ dan s; (3) bagi s/x̄ dan periksa besarannya (CV̂ tinggi dekat x̄ = 0 menandakan ketidakstabilan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diameter baut memiliki x̄ = 12,0 mm dan s = 0,24 mm, sehingga CV̂ = 0,24/12,0 = 0,02 (2,0%). Kabel listrik lain memiliki x̄ = 50,0 cm dan s = 0,50 cm (CV̂ = 1,0%). Walau simpangan baku absolut kabel lebih besar, baut justru lebih bervariasi secara relatif. Latihan: jelaskan mengapa CV suhu dalam Celsius tidak valid secara fisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sebaran asimtotik maupun selang kepercayaan CV.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8). Berguna untuk perbandingan variasi lintas satuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung CV pada data yang dapat bernilai negatif atau mendekati nol sehingga rasio meledak tak bermakna.</p>
  </details>
  <details>
  <summary><h3>E. Rentang antarkuartil (IQR) sebagai penduga sebaran tahan pencilan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alternatif sebaran ketika pencilan merusak S² dan S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung IQR dan penskalaannya IQR/1,349 sebagai penduga σ pada distribusi Normal.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi kuartil Q₁, Q₃, dan IQR = Q₃ − Q₁</li><li>Relasi pada distribusi Normal: IQR = (z_{0,75} − z_{0,25})σ ≈ 1,349σ</li><li>Penduga simpangan baku tahan pencilan σ̂_IQR = IQR / 1,349</li><li>Pembandingan langsung σ̂_IQR vs S untuk deteksi cepat pencilan</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>IQR = Q₃ − Q₁. Untuk X ~ Normal(μ, σ²), Q₃ − Q₁ = 2Φ⁻¹(0,75)σ ≈ 1,34898σ, sehingga σ̂_IQR = IQR / 1,349.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) urutkan data dan tentukan kuartil Q₁ dan Q₃ secara konsisten; (2) hitung IQR = Q₃ − Q₁; (3) bagi dengan 1,349 hanya jika ingin menskalakan ke simpangan baku Normal; (4) bandingkan σ̂_IQR dengan s (jika s jauh lebih besar, curigai ekor berat atau pencilan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu dataset memiliki Q₁ = 46 dan Q₃ = 54, maka IQR = 8, sehingga σ̂_IQR = 8 / 1,349 ≈ 5,93. Jika pada dataset yang sama s = 14,2, selisih mencolok ini memberi indikasi adanya pencilan kuat atau ketidaknormalan. Latihan: verifikasi angka 1,349 dari nilai kuantil Normal baku Φ⁻¹(0,75) ≈ 0,6745.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas MAD (median absolute deviation) secara formal atau teorema efisiensi asimtotiknya (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 10.3) dan Wasserman (2004, Bab 2). Melengkapi toolkit pendugaan sebaran praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan IQR langsung sebagai taksiran σ tanpa membagi konstanta 1,349 pada asumsi Normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Momen Populasi, Momen Sampel, dan Metode Momen Satu Parameter</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan prinsip metode momen (MoM) secara formal untuk kasus satu parameter θ pada keluarga distribusi diskrit dan kontinu standar.</p>
  <details>
  <summary><h3>A. Momen mentah, momen pusat, dan eksistensi momen</h3></summary>
  <p><strong>Catatan:</strong> Membangun definisi momen ke-k teoritis dan empiris beserta syarat keberadaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung momen mentah populasi μ_k′ dan momen sampel m_k′ serta mengenali syarat integrabilitas mutlak E[|X|^k] &lt; ∞.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi momen mentah μ_k′ = E[X^k] dan momen sampel m_k′ = (1/n)∑ Xᵢ^k</li><li>Definisi momen pusat μ_k = E[(X − μ)^k] dan m_k = (1/n)∑(Xᵢ − X̄)^k</li><li>Hubungan aljabar μ₂ = μ₂′ − (μ₁′)²</li><li>Syarat eksistensi momen (ilustrasi Cauchy tanpa E[|X|])</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>μ_k′(θ) = E_θ[X^k] (syarat: E[|X|^k] &lt; ∞); m_k′ = (1/n) ∑ᵢ₌₁ⁿ Xᵢ^k. Momen pusat kedua memenuhi μ₂ = μ₂′ − (μ₁′)² dan m₂ = m₂′ − (m₁′)² = S_n².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) pastikan integral/deret ∑ |x|^k p(x) atau ∫ |x|^k f(x) dx konvergen; (2) nyatakan momen pertama μ₁′ sebagai fungsi θ; (3) hitung m₁′ dari data; (4) samakan m₁′ = μ₁′(θ) dan selesaikan untuk θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel (1, 3, 2, 4), m₁′ = (1+3+2+4)/4 = 2,5 dan m₂′ = (1+9+4+16)/4 = 7,5. Maka momen pusat kedua adalah m₂ = 7,5 − 2,5² = 1,25 (cocok dengan S_n² = 5/4 = 1,25). Latihan: buktikan secara aljabar bahwa (1/n)∑(xᵢ − x̄)² = m₂′ − (m₁′)².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan hukum bilangan besar lemah (konvergensi m_k′ → μ_k′) yang dibahas di cabang Teorema Batas Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2.1) dan Hogg et al. (2019, Bab 6.1). Fondasi Bab 5–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua distribusi memiliki momen hingga atau mencampuradukkan momen mentah m₂′ dengan varians sampel m₂.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip umum dan algoritma metode momen satu parameter</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan resep sistematis menyusun penduga MoM untuk parameter skalar θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan algoritma 4 langkah MoM pada model parametrik satu parameter mana pun yang memiliki momen pertama.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Persamaan momen tunggal μ₁′(θ) = m₁′</li><li>Kasus ketika μ₁′(θ) tidak bergantung pada θ (harus naik ke momen kedua!)</li><li>Penjaminan hasil θ̂_MoM berada di ruang parameter Θ</li><li>Pemisahan simbol μ₁′ (teoretis) dan x̄ (sampel)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika μ₁′(θ) = g(θ) injektif pada Θ, maka θ̂_MoM = g⁻¹(X̄). Bila E_θ[X] konstan bebas θ (mis. Normal(0, σ²)), gunakan persamaan momen kedua μ₂′(θ) = m₂′.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Algoritma MoM 1 parameter: (1) turunkan μ₁′(θ) = E_θ[X]; (2) jika bergantung pada θ, selesaikan μ₁′(θ̂) = X̄; (3) jika bebas θ, turun ke μ₂′(θ) = (1/n)∑ Xᵢ²; (4) periksa bahwa nilai θ̂ jatuh di dalam Θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model X ~ Normal(0, σ²) dengan rata-rata diketahui 0 memiliki E[X] = 0 (tidak memuat σ²). Oleh sebab itu kita memakai momen kedua: E[X²] = σ² = m₂′ ⇒ σ̂²_MoM = (1/n)∑ Xᵢ². Untuk data (−2, 1, 3, −2), σ̂²_MoM = (4+1+9+4)/4 = 4,5. Latihan: turunkan θ̂_MoM untuk f(x; θ) = (θ+1)x^θ pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efisiensi asimtotik MoM (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.4) dan Wackerly et al. (2008, Bab 9.6). Mendasari latihan di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti bingung saat E[X] = 0 dan lupa bahwa metode momen dapat dinaikkan ke momen kedua m₂′.</p>
  </details>
  <details>
  <summary><h3>C. MoM satu parameter pada model diskrit (Bernoulli, Poisson, Geometrik)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan algoritma MoM pada tiga distribusi diskrit yang paling umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan dan menghitung θ̂_MoM untuk Bernoulli(p), Poisson(λ), serta kedua konvensi Geometrik(p).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Bernoulli(p): E[X] = p ⇒ p̂_MoM = X̄</li><li>Poisson(λ): E[X] = λ ⇒ λ̂_MoM = X̄</li><li>Geometrik konvensi percobaan (𝒳 = {1,2,…}): E[X] = 1/p ⇒ p̂_MoM = 1/X̄</li><li>Geometrik konvensi gagal (𝒳 = {0,1,…}): E[X] = (1−p)/p ⇒ p̂_MoM = 1/(1+X̄)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bernoulli: p̂ = X̄. Poisson: λ̂ = X̄. Geometrik(percobaan): p̂ = 1/X̄. Geometrik(gagal): p̂ = 1/(1 + X̄).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) pastikan konvensi dukungan X sebelum menulis E[X]; (2) selesaikan persamaan linier atau rasional untuk parameter; (3) pada Geometrik(gagal), periksa kasus x̄ = 0 (memberi p̂ = 1,00).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jumlah percobaan hingga produk pertama lulus pada 5 jalur uji adalah (3, 1, 4, 2, 5). Karena mendukung {1, 2, …}, x̄ = 15/5 = 3,0, maka p̂_MoM = 1/3 ≈ 0,333. Jika data dicatat sebagai jumlah gagal sebelum lulus pertama yaitu (2, 0, 3, 1, 4), x̄_gagal = 2,0, sehingga p̂_MoM = 1/(1 + 2,0) = 1/3 ≈ 0,333. Latihan: hitung λ̂_MoM untuk cacahan panggilan (4, 2, 5, 3, 6, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan varians penduga MoM untuk distribusi Binomial Negatif (parameter k diketahui).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2) dan Wackerly et al. (2008, Bab 9.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar rumus 1/X̄ dan 1/(1+X̄) akibat tidak mengecek apakah angka 0 termasuk dalam dukungan Geometrik.</p>
  </details>
  <details>
  <summary><h3>D. MoM satu parameter pada model kontinu (Eksponensial, Seragam, Pareto)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penduga MoM untuk tiga distribusi kontinu berparameter tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan θ̂_MoM untuk Eksponensial (laju λ atau skala β), Seragam [0, θ], dan Pareto dengan x_m diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Eksponensial laju λ: E[X] = 1/λ ⇒ λ̂_MoM = 1/X̄ (skala β̂ = X̄)</li><li>Seragam [0, θ]: E[X] = θ/2 ⇒ θ̂_MoM = 2X̄</li><li>Pareto(x_m, α) dengan α &gt; 1: E[X] = αx_m/(α − 1) ⇒ α̂_MoM = X̄/(X̄ − x_m)</li><li>Peringatan domain: θ̂_MoM = 2X̄ bisa lebih kecil dari max(Xᵢ)!</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Exp(λ): λ̂ = 1/X̄. Uniform(0, θ): θ̂ = 2X̄. Pareto(x_m, α), α &gt; 1: α̂ = X̄/(X̄ − x_m) (hanya terdefinisi saat X̄ &gt; x_m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) pastikan parameterisasi (laju vs skala pada Eksponensial); (2) selesaikan μ₁′(θ) = x̄; (3) periksa kelayakan fisik terhadap seluruh titik data (mis. apakah θ̂_MoM ≥ max(xᵢ) untuk Uniform(0, θ)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sampel Uniform(0, θ) adalah (1, 1, 2, 10). Maka x̄ = 14/4 = 3,5, sehingga θ̂_MoM = 2(3,5) = 7,0. Nilai ini secara logis kontradiktif karena pengamatan x₄ = 10 &gt; 7,0 mustahil muncul dari Uniform(0, 7)! Latihan: hitung α̂_MoM untuk Pareto dengan x_m = 5 dan sampel (6, 8, 12, 14).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan MLE untuk Uniform(0, θ) dan Pareto dilakukan pada Bab 11 dan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.4) dan Casella &amp; Berger (2002, Contoh 7.2.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima begitu saja hasil θ̂_MoM = 2x̄ = 7,0 tanpa mengecek apakah seluruh data pengamatan berada di dalam [0, θ̂].</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi cepat kelayakan dan batas nilai MoM satu parameter</h3></summary>
  <p><strong>Catatan:</strong> Menanamkan kebiasaan mengecek apakah hasil aljabar MoM masuk akal di ruang parameter Θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mendeteksi kegagalan domain MoM dan menjelaskan apakah disebabkan oleh ukuran sampel kecil atau salah spesifikasi model.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Contoh hasil tak mungkin: α̂ ≤ 1 pada Pareto jika data berdekatan dengan x_m</li><li>Contoh kontradiksi dukungan: 2x̄ &lt; max(xᵢ) pada Uniform(0, θ)</li><li>Pemeriksaan parameter skala negatif atau proporsi &gt; 1</li><li>Prosedur dokumentasi hasil MoM yang tidak layak</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi layak wajib: θ̂_MoM ∈ Θ dan untuk setiap i = 1, …, n berlaku f(xᵢ; θ̂_MoM) &gt; 0 (konsisten dengan dukungan data).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit 3 poin pascahitung: (1) cek apakah θ̂ ∈ Θ; (2) cek apakah semua data xᵢ berada pada dukungan model dengan parameter θ̂; (3) jika gagal, tandai sebagai ketidaksesuaian MoM dan rekomendasikan pemeriksaan model atau MLE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Binomial(m, p) dengan m diketahui tetapi p diduga, p̂_MoM = x̄/m selalu berada di [0, 1]. Sebaliknya, pada Pareto dengan x_m = 5, jika seluruh data tepat 5, maka x̄ − x_m = 0 dan rumus α̂_MoM = x̄/(x̄ − x_m) mengalami pembagian nol. Latihan: uji kelayakan MoM pada model Uniform(0, θ) untuk data (0,5; 0,6; 0,7; 9,0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyeksi ulang estimator ke batas Θ (constrained GMM).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9.2). Menghubungkan langsung ke perbandingan MoM vs MLE pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai parameter di luar Θ (mis. θ̂ negatif) sebagai jawaban akhir tanpa pemeriksaan batas dukungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Metode Momen untuk Dua Parameter dan Keluarga Kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas metode momen ke sistem dua persamaan simultan untuk keluarga distribusi dua parameter (Normal, Gamma, Beta, Seragam [a, b]) serta mengidentifikasi kasus kegagalan momen (Cauchy).</p>
  <details>
  <summary><h3>A. Sistem dua persamaan momen dan Normal(μ, σ²)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sistem dua persamaan momen paling dasar untuk lokasi dan skala sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan pasangan (μ̂_MoM, σ̂²_MoM) untuk Normal(μ, σ²) dan menghubungkannya dengan momen pusat m₂.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Dua persamaan simultan μ₁′(θ₁, θ₂) = m₁′ dan μ₂′(θ₁, θ₂) = m₂′</li><li>Ekuivalensi penyelesaian lewat pasangan momen (μ₁′, μ₂) = (m₁′, m₂)</li><li>Hasil Normal: μ̂_MoM = X̄ dan σ̂²_MoM = (1/n)∑(Xᵢ − X̄)² = S_n²</li><li>Penerapan langsung pada data pengukuran fisik</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X ~ Normal(μ, σ²): μ₁′ = μ = m₁′ dan μ₂′ = σ² + μ² = m₂′ ⇒ μ̂_MoM = X̄ dan σ̂²_MoM = m₂′ − (m₁′)² = S_n².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung m₁′ = x̄; (2) hitung m₂′ = (1/n)∑ xᵢ² atau langsung m₂ = (1/n)∑(xᵢ − x̄)²; (3) nyatakan pasangan (μ̂_MoM, σ̂²_MoM); (4) tarik akar bila memerlukan simpangan baku σ̂_MoM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data berat bersih kemasan kopi (gram) n = 4 tercatat (248, 250, 254, 248). Rata-rata x̄ = 1000/4 = 250,0 g. Simpangan kuadrat = (4 + 0 + 16 + 4) = 24, sehingga σ̂²_MoM = 24/4 = 6,0 g² dan σ̂_MoM = √6 ≈ 2,449 g. Latihan: verifikasi angka yang sama memakai rumus m₂′ − (m₁′)².</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan bias σ̂²_MoM (pembagi n) terhadap S² (pembagi n−1) dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2.1) dan Rice (2007, Bab 8.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembagi n−1 sambil menyebutnya hasil murni metode momen tanpa catatan koreksi bias.</p>
  </details>
  <details>
  <summary><h3>B. MoM untuk Gamma(α, β) dengan parameter bentuk dan skala/laju</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan penduga bentuk tertutup untuk distribusi kontinu miring kanan dua parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menghitung (α̂_MoM, β̂_MoM) untuk Gamma pada parameterisasi skala maupun laju.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Dua konvensi Gamma: skala β (mean αβ, var αβ²) vs laju r (mean α/r, var α/r²)</li><li>Eliminasi β atau r lewat rasio (μ₁′)²/μ₂</li><li>Solusi: α̂ = x̄²/m₂ dan β̂ = m₂/x̄ (atau r̂ = x̄/m₂)</li><li>Verifikasi syarat positif x̄ &gt; 0 dan m₂ &gt; 0</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi skala β: μ = αβ, σ² = αβ² ⇒ α̂_MoM = X̄²/S_n² dan β̂_MoM = S_n²/X̄. Konvensi laju r = 1/β: r̂_MoM = X̄/S_n².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan konvensi skala atau laju yang dipakai referensi; (2) hitung x̄ dan m₂ = S_n²; (3) pastikan m₂ &gt; 0 (data tidak semua identik); (4) hitung α̂ = x̄²/m₂ dan β̂ = m₂/x̄; (5) uji balik bahwa α̂·β̂ = x̄ dan α̂·β̂² = m₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data lama panggilan layanan (menit) memiliki x̄ = 4,0 dan m₂ = 2,0. Maka α̂_MoM = 4,0²/2,0 = 8,0 dan skala β̂_MoM = 2,0/4,0 = 0,50 menit (laju r̂ = 2,0 per menit). Cek balik: mean = 8,0 × 0,50 = 4,0 dan varians = 8,0 × 0,25 = 2,0. Latihan: hitung (α̂, β̂) bila x̄ = 12 dan m₂ = 36.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan fungsi digamma untuk MLE Gamma (dibahas pada Bab 12 &amp; Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.4) dan Wackerly et al. (2008, Bab 9.6). Nilai ini akan menjadi tebakan awal Newton-Raphson di Bab 16 dan Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus skala β = m₂/x̄ dengan rumus laju r = x̄/m₂ sehingga parameterisasi terbalik.</p>
  </details>
  <details>
  <summary><h3>C. MoM untuk Beta(α, β) pada data proporsi kontinu (0, 1)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penduga dua parameter untuk peubah acak terbatas pada interval satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung (α̂_MoM, β̂_MoM) dari rata-rata x̄ dan varians sampel m₂ serta memeriksa syarat kelayakan m₂ &lt; x̄(1 − x̄).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Momen pertama dan kedua Beta: μ = α/(α+β), σ² = μ(1−μ)/(α+β+1)</li><li>Menyelesaikan jumlah ν = α + β = x̄(1−x̄)/m₂ − 1</li><li>Solusi: α̂ = x̄·ν̂ dan β̂ = (1 − x̄)·ν̂</li><li>Syarat wajib kelayakan domain: 0 &lt; m₂ &lt; x̄(1 − x̄)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X ~ Beta(α, β): ν = α + β. Maka ν̂ = [x̄(1 − x̄)/m₂] − 1, α̂_MoM = x̄·ν̂, dan β̂_MoM = (1 − x̄)·ν̂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan semua data berada dalam (0, 1); (2) hitung x̄ dan m₂ = S_n²; (3) periksa syarat m₂ &lt; x̄(1 − x̄); (4) hitung faktor konsentrasi ν̂ dan pecah ke α̂ dan β̂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tingkat efisiensi mesin harian memiliki x̄ = 0,60 dan m₂ = 0,04. Cek batas: x̄(1 − x̄) = 0,24 &gt; 0,04 (valid). Maka ν̂ = (0,24/0,04) − 1 = 5,0, sehingga α̂_MoM = 0,60 × 5,0 = 3,0 dan β̂_MoM = 0,40 × 5,0 = 2,0. Latihan: cek apa yang terjadi bila m₂ = 0,30 pada x̄ = 0,60.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi Beta untuk data dengan kovariat.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat m₂ &lt; x̄(1−x̄) sehingga menghasilkan α̂ dan β̂ negatif.</p>
  </details>
  <details>
  <summary><h3>D. MoM untuk Seragam pada interval tak diketahui [a, b]</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penduga batas bawah a dan batas atas b menggunakan momen pertama dan kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung (â_MoM, b̂_MoM) serta membandingkannya secara logis terhadap min(xᵢ) dan max(xᵢ).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Momen pertama dan varians Uniform(a, b): μ = (a+b)/2, σ² = (b−a)²/12</li><li>Penyelesaian simultan: â = x̄ − √(3m₂), b̂ = x̄ + √(3m₂)</li><li>Pemeriksaan wajib: apakah â ≤ x_(1) dan b̂ ≥ x_(n)</li><li>Contoh nyata ketika interval MoM terlalu sempit</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari (a+b)/2 = x̄ dan (b−a)²/12 = m₂, diperoleh b − a = 2√(3m₂), sehingga â_MoM = x̄ − √(3m₂) dan b̂_MoM = x̄ + √(3m₂).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung x̄ dan m₂ = S_n²; (2) hitung setengah-lebar h = √(3m₂); (3) bentuk â = x̄ − h dan b̂ = x̄ + h; (4) bandingkan langsung dengan x_(1) dan x_(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sampel Uniform(a, b) tercatat (2, 4, 6, 8). Rata-rata x̄ = 5,0 dan m₂ = (9+1+1+9)/4 = 5,0. Maka h = √15 ≈ 3,873, sehingga â_MoM ≈ 1,127 dan b̂_MoM ≈ 8,873 (di sini mencakup [2, 8]). Latihan: hitung ulang untuk data (1, 5, 5, 5, 9) dan periksa apakah [â_MoM, b̂_MoM] masih mencakup x_(1) dan x_(n).</p>
  <h4>Batas Cakupan</h4>
  <p>Penduga MLE (X_(1), X_(n)) dibahas pada Bab 12 dan Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.4) dan Wackerly et al. (2008, Bab 9.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor 3 di dalam akar √(3m₂) karena salah mengingat varians Uniform sebagai (b−a)²/4.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan eksistensi momen: kasus distribusi Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Memberi contoh tandingan tegas tentang kapan metode momen sama sekali tidak berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan divergensi E[|X|] untuk distribusi Cauchy(θ, 1) dan menunjukkan konsekuensinya bagi MoM.</p>
  <h4>Poin bahasan</h4>
  <ul><li>PDF Cauchy lokasi: f(x; θ) = 1/[π(1 + (x−θ)²)]</li><li>Bukti divergensi integral ∫ |x|/[1+x²] dx = ∞</li><li>Perilaku liar rata-rata sampel X̄ untuk n besar</li><li>Alternatif pendugaan lokasi: median sampel atau MLE numerik</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada X ~ Cauchy(θ, γ), ∫_{−∞}^{∞} |x| · [γ/(π(γ² + (x−θ)²))] dx = ∞. Tidak ada satu pun momen bulat positif k ≥ 1 yang ada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur diagnostik: (1) periksa laju peluruhan ekor f(x) ~ |x|^{−2} saat |x| → ∞; (2) karena |x|·f(x) ~ |x|^{−1} divergen, nyatakan MoM tidak berlaku; (3) beralih ke kuantil (median sampel untuk θ, setengah-IQR untuk γ) atau MLE numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sampel Cauchy menghasilkan (0,2; −0,8; 0,5; 42,0; −0,1). Rata-rata x̄ = 41,8/5 = 8,36 jauh meleset akibat satu lonjakan 42,0, sedangkan median sampel tetap stabil di x_(3) = 0,20. Latihan: tunjukkan untuk distribusi t-Student berderajat bebas ν = 1 (Cauchy) dan ν = 2 bahwa momen kedua μ₂ tidak ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan sebaran asimtotik Cauchy atau metode M-estimator umum.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 2.2 &amp; 5.5) dan Wasserman (2004, Bab 6). Mempersiapkan kajian multiragam puncak likelihood di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menghitung rata-rata sampel untuk menduga pusat distribusi berekor sangat berat seperti Cauchy.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Metode Momen Umum, Momen Logaritmik, dan Kepekaan Pencilan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas prinsip penyamaan momen ke transformasi fungsi g(X) (momen logaritmik, momen faktorial) serta meninjau kerentanan momen orde tinggi terhadap pencilan sebagai jembatan konseptual ke GMM.</p>
  <details>
  <summary><h3>A. Momen logaritmik untuk model Log-Normal(μ, σ²)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efisiensi praktis transformasi logaritma dibanding momen mentah pada data miring kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan penduga (μ̂, σ̂²) untuk Log-Normal baik lewat momen mentah maupun lewat momen logaritmik.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Dua cara MoM pada Log-Normal: momen mentah E[X], E[X²] vs momen log E[ln X], Var(ln X)</li><li>Rumus momen log: μ̂ = (1/n)∑ ln Xᵢ dan σ̂² = (1/n)∑(ln Xᵢ − μ̂)²</li><li>Perbandingan dengan rumus momen mentah yang memakai E[X²]/E[X]²</li><li>Keunggulan stabilitas numerik ruang log</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika Y = ln X ~ Normal(μ, σ²), maka momen logaritmik memberi μ̂ = ȳ dan σ̂² = (1/n)∑(yᵢ − ȳ)². Melalui momen mentah: σ̂² = ln(1 + m₂/x̄²) dan μ̂ = ln x̄ − σ̂²/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung (momen log): (1) pastikan seluruh xᵢ &gt; 0; (2) transformasikan yᵢ = ln xᵢ; (3) hitung rata-rata dan varians m₂ dari yᵢ; (4) jika ingin mean populasi X, gunakan exp(μ̂ + σ̂²/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data konsumsi (ribu) n = 4 adalah (e¹, e², e², e³) ≈ (2,718; 7,389; 7,389; 20,086). Ruang log memberi y = (1, 2, 2, 3), sehingga μ̂ = 2,0 dan σ̂² = 0,50 (eksak dan identik dengan MLE!). Latihan: bandingkan dengan nilai σ̂²_mentah = ln(1 + m₂/x̄²) dari data asli.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan interval prediksi Log-Normal atau koreksi bias transformasi balik.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.4) dan Casella &amp; Berger (2002, Bab 7.2). Digunakan kembali di studi kasus Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata X̄ lalu langsung melogaritmakannya sebagai taksiran μ (mengabaikan suku koreksi −σ²/2).</p>
  </details>
  <details>
  <summary><h3>B. Momen faktorial untuk distribusi diskrit (Binomial Negatif)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat momen faktorial guna menyederhanakan aljabar pada cacahan diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penduga MoM untuk kedua parameter (r, p) pada distribusi Binomial Negatif.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Konvensi cacahan gagal sebelum sukses ke-r: X ~ NB(r, p)</li><li>Momen rata-rata dan varians: μ = r(1−p)/p dan σ² = r(1−p)/p²</li><li>Eliminasi r menghasilkan p̂ = x̄/m₂ dan r̂ = x̄²/(m₂ − x̄)</li><li>Syarat wajib overdispersi: m₂ &gt; x̄</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X ~ NB(r, p) (jumlah gagal): μ = r(1−p)/p, σ² = μ/p. Maka p̂_MoM = x̄/m₂ dan r̂_MoM = x̄²/(m₂ − x̄) (valid bila m₂ &gt; x̄).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung x̄ dan m₂ = S_n² dari data cacahan; (2) periksa apakah m₂ &gt; x̄ (ciri overdispersi dibanding Poisson); (3) hitung p̂ dan r̂; (4) bila m₂ ≤ x̄, model Poisson mungkin lebih sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cacahan jumlah kecelakaan per minggu menghasilkan x̄ = 3,0 dan m₂ = 6,0 (jelas overdispersi karena 6,0 &gt; 3,0). Maka p̂_MoM = 3,0/6,0 = 0,50 dan r̂_MoM = 9,0/3,0 = 3,0. Cek balik: mean = 3(0,5)/0,5 = 3,0; varians = 3,0/0,5 = 6,0. Latihan: tafsirkan apa yang terjadi jika x̄ = 4,0 dan m₂ = 3,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi Binomial Negatif (GLM).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 3.2 &amp; 7.2). Relevan untuk data cacahan berlebih.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan estimasi Binomial Negatif pada data underdispersed (m₂ &lt; x̄) yang memicu r̂ negatif.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan fungsi momen g(X) dan momen orde pecahan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kebebasan memilih momen umum E[g(X)] guna menghindari integral berat atau eksistensi momen terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu merancang persamaan penyamaan momen menggunakan fungsi non-polinomial g(X) (mis. X^{1/2}, 1/X, atau ln X).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Konsep kondisi momen umum E_θ[g_j(X)] = (1/n)∑ g_j(Xᵢ)</li><li>Contoh g(X) = ln X pada Pareto dan Weibull</li><li>Contoh g(X) = X^{−1} pada distribusi Invers-Gamma</li><li>Syarat keteridentifikasian dari sistem kondisi momen</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan fungsi terukur g₁, …, g_k dengan E_θ[|g_j(X)|] &lt; ∞, penduga momen umum menyelesaikan (1/n) ∑ᵢ₌₁ⁿ g_j(Xᵢ) = E_θ[g_j(X)] untuk j = 1, …, k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pilih g(X) yang membuat E_θ[g(X)] berbentukt sederhana dan terdefinisi pada seluruh Θ; (2) pastikan ekspektasi tersebut konvergen; (3) samakan dengan rata-rata sampel g(Xᵢ) lalu selesaikan untuk θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Pareto(x_m = 1, α) bahkan saat α ≤ 1 (ketika E[X] tak ada!), peubah Y = ln X ~ Exp(α) selalu memiliki E[ln X] = 1/α. Maka penduga momen logaritmik α̂ = 1/[(1/n)∑ ln Xᵢ] selalu terdefinisi! Latihan: hitung α̂ untuk data Pareto (1,5; 2,0; 4,0; 10,0) dengan x_m = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus matriks bobot optimal GMM dua langkah (Hansen 1982).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9) dan Casella &amp; Berger (2002, Bab 7.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira metode momen hanya mengizinkan pangkat bilangan bulat positif X¹, X², X³.</p>
  </details>
  <details>
  <summary><h3>D. Kepekaan momen orde tinggi terhadap pencilan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis secara kuantitatif mengapa pemakaian m₃′ dan m₄′ sering menghasilkan penduga tidak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan amplifikasi efek pencilan pada m_k′ ketika k bertambah dari 1 ke 4.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Amplifikasi pangkat k pada satu pengamatan ekstrem x*</li><li>Perbandingan relatif kontribusi x* pada m₁′, m₂′, m₃′, m₄′</li><li>Implikasi pada penduga kemencengan dan kurtosis sampel</li><li>Rekomendasi praktis: batasi pada k ≤ 2 atau gunakan transformasi</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu data berjarak c kali lebih besar dari skala normal, kontribusinya dalam jumlah kuadrat/pangkat tumbuh sebanding c^k (pada k = 4, nilai 10× membesar 10.000×).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sensitivitas cepat: (1) hitung m₁′, m₂′, m₃′ pada seluruh data; (2) hitung ulang tanpa 1 nilai terbesar; (3) hitung persentase perubahan masing-masing momen; (4) jika m₃′ berubah drastis, hindari mengandalkan MoM orde tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sampel (1, 2, 2, 3, 2) memiliki m₁′ = 2,0; m₂′ = 4,4; m₃′ = 10,4. Bila angka terakhir diganti pencilan 12, nilai momen melonjak menjadi m₁′ = 4,0 (2×), m₂′ = 32,4 (7,4×), dan m₃′ = 354,4 (34,1×!). Latihan: hitung persentase lonjakan m₄′ akibat penggantian tunggal tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus kurva pengaruh (influence function) formal secara analitik penuh (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 10.3). Menjadi motivasi beralih ke likelihood pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan penyamaan momen orde ke-3 dan ke-4 secara mekanis pada sampel kecil n &lt; 30 yang rentan pencilan.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan konseptual menuju Generalized Method of Moments (GMM)</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran ringkas saat jumlah kondisi momen melebihi jumlah parameter (overidentified).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami perbedaan sistem tepat-teridentifikasi (k = d) dan teridentifikasi-berlebih (k &gt; d) secara konseptual.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Kasus standar k = d (solusi eksak ḡₙ(θ) = 0)</li><li>Kasus overidentified k &gt; d (tidak ada solusi tepat untuk semua persamaan sekaligus)</li><li>Gagasan meminimalkan bentuk kuadrat ḡₙ(θ)ᵀ W ḡₙ(θ)</li><li>Mengapa GMM populer di ekonometrika dan data terstruktur</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk vektor momen ḡₙ(θ) ∈ ℝ^k dan matriks bobot simetris definit positif W ∈ ℝ^{k×k}, GMM mencari θ̂_GMM = arg min_{θ ∈ Θ} ḡₙ(θ)ᵀ W ḡₙ(θ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konseptual: (1) daftarkan seluruh kondisi momen valid yang diketahui; (2) jika k = d, kembali ke MoM klasik; (3) jika k &gt; d, formulasikan jarak berbobot Q_n(θ) = ḡₙ(θ)ᵀ W ḡₙ(θ) untuk dioptimisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Poisson(λ) tersedia dua kondisi momen sekaligus: E[X] = λ dan E[X²] − (E[X])² = λ. Karena k = 2 &gt; d = 1, pada data nyata x̄ jarang persis sama dengan m₂; GMM akan mencari satu nilai kompromi λ̂ yang meminimalkan gabungan kuadrat selisih keduanya. Latihan: tuliskan Q_n(λ) sederhana dengan matriks bobot identitas W = I₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori asimtotik GMM atau uji Sargan–Hansen (cabang Ekonometrika/Lanjutan).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9) dan Casella &amp; Berger (2002, Bab 7.2). Menutup blok Metode Momen sebelum memasuki Maksimum Likelihood.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketika ada dua momen berbeda untuk satu parameter, kita harus memilih secara acak tanpa dasar optimisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Fungsi Kemungkinan (Likelihood) dan Fungsi Log-Likelihood</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan perubahan sudut pandang fundamental dari distribusi peluang f(x | θ) menjadi fungsi kemungkinan L(θ; x) beserta transformasi log-likelihood ℓ(θ) yang memudahkan optimisasi.</p>
  <details>
  <summary><h3>A. Definisi fungsi kemungkinan sebagai fungsi dari θ</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan peran data tetap x dan argumen berubah θ dalam fungsi likelihood.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan L(θ; x) untuk sampel i.i.d. dan menjelaskan mengapa likelihood bukan fungsi kepadatan peluang atas θ.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Notasi L(θ; x₁, …, xₙ) = ∏ᵢ₌₁ⁿ f(xᵢ | θ)</li><li>Perbedaan PMF/PDF (x berubah, θ tetap) vs Likelihood (θ berubah, x tetap)</li><li>Mengapa ∫ L(θ; x) dθ umumnya ≠ 1</li><li>Tafsiran dukungan relatif antar nilai parameter θ₁ vs θ₂</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sampel acak i.i.d. dengan realisasi x = (x₁, …, xₙ), fungsi kemungkinan didefinisikan pada Θ sebagai L(θ; x) = ∏ᵢ₌₁ⁿ f(xᵢ | θ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konstruksi: (1) tuliskan PMF/PDF satu pengamatan f(xᵢ | θ); (2) bentuk perkalian untuk i = 1, …, n; (3) perlakukan seluruh xᵢ sebagai konstanta tetap dan θ sebagai variabel bebas; (4) nyatakan domain valid θ ∈ Θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melempar koin n = 3 kali menghasilkan (1, 1, 0). Likelihood adalah L(p; 1,1,0) = p²(1−p) pada p ∈ [0, 1]. Integralnya adalah ∫₀¹ p²(1−p) dp = 1/12 ≠ 1, membuktikan L bukan PDF. Rasio L(0,7)/L(0,3) = (0,147)/(0,063) = 2,333 menunjukkan p = 0,7 jauh lebih mendukung data daripada p = 0,3. Latihan: tuliskan L(λ; 2, 0, 1) untuk model Poisson(λ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas likelihood sebagai dasar teori Bayesian posterior (Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 6.3 &amp; 7.2.2) dan Wasserman (2004, Bab 9.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca L(0,7; data) = 0,147 sebagai peluang bahwa parameter populasi bernilai p = 0,7.</p>
  </details>
  <details>
  <summary><h3>B. Likelihood pada data diskrit versus data kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara teliti makna nilai L(θ; x) ketika f berupa PMF dibandingkan PDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami bahwa pada data kontinu nilai L(θ; x) berasal dari perkalian densitas dan dapat melebihi angka 1.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Kasus diskrit: L(θ; x) = P_θ(X₁ = x₁, …, Xₙ = xₙ) ∈ [0, 1]</li><li>Kasus kontinu: L(θ; x) = ∏ f_θ(xᵢ) ≥ 0 (tidak dibatasi oleh 1!)</li><li>Interpretasi aproksimasi peluang pita sempit ∏ f_θ(xᵢ)Δxᵢ</li><li>Mengapa Δxᵢ hilang saat membandingkan θ₁ dan θ₂</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diskrit: 0 ≤ L(θ; x) ≤ 1. Kontinu: L(θ; x) ≥ 0 dengan P_θ(Xᵢ ∈ [xᵢ, xᵢ + Δxᵢ]) ≈ ∏ f(xᵢ | θ)·(Δxᵢ)^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan: (1) identifikasi apakah distribusi diskrit atau kontinu; (2) pada data kontinu, jangan panik bila L(θ) &gt; 1; (3) fokus pada rasio L(θ₁)/L(θ₂) atau lokasi maksimum θ̂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model X ~ Uniform(0, θ) dengan satu data x₁ = 0,2 memberi f(0,2 | θ) = 1/θ untuk θ ≥ 0,2. Pada θ = 0,25, nilai L(0,25; 0,2) = 4,0 &gt; 1, dan pada θ = 0,2 nilainya L(0,2; 0,2) = 5,0. Nilai densitas lebih dari 1 sepenuhnya sah. Latihan: beri contoh nilai μ, σ pada Normal(μ, σ²) sehingga L(μ, σ; x) &gt; 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas likelihood berbasis fungsi distribusi kumulatif untuk data diskrit-kontinu campuran.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ada kesalahan hitung semata-mata karena nilai likelihood kontinu lebih besar dari 1.</p>
  </details>
  <details>
  <summary><h3>C. Faktor proporsionalitas dan penyederhanaan konstanta bebas θ</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan penulisan likelihood dengan membuang faktor yang hanya bergantung pada data x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengidentifikasi dan mencoret faktor konstanta bebas θ tanpa mengubah lokasi maksimum θ̂.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Relasi kesetaraan likelihood: L₁(θ) = c(x)·L₂(θ) dengan c(x) &gt; 0</li><li>Pencoretan koefisien binomial C(n, x) pada Binomial(n, p)</li><li>Pencoretan faktor ∏ (1/xᵢ!) pada Poisson(λ)</li><li>Peringatan: jangan mencoret konstanta jika ingin membandingkan dua model berbeda (AIC/BIC)!</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika L(θ; x) = c(x)·L*(θ; x) dengan c(x) &gt; 0 bebas dari θ, maka arg max L(θ; x) = arg max L*(θ; x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) faktorkan L(θ; x) menjadi bagian yang memuat θ dan bagian yang hanya memuat xᵢ atau konstanta murni; (2) untuk mencari θ̂_MLE, cukup maksimalkan L*(θ; x); (3) simpan faktor penuh bila kelak membandingkan antar-keluarga distribusi (mis. Normal vs Gamma pada Bab 21).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Binomial(n = 10, p) dengan x = 3, faktor C(10, 3) = 120 bebas dari p. Baik L(p) = 120p³(1−p)⁷ maupun L*(p) = p³(1−p)⁷ mencapai maksimum tepat di p̂ = 0,30. Latihan: tentukan konstanta c(x) yang dapat diabaikan saat memaksimalkan likelihood Poisson(λ) dan Normal(μ, σ²).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prinsip likelihood kuat (strong likelihood principle) secara filosofis mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 6.3). Menghemat waktu aljabar di Bab 10–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang faktor konstanta saat membandingkan nilai log-likelihood maksimum dari dua model berbeda seperti Gamma dan Log-Normal.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi log-likelihood ℓ(θ) dan sifat monotonisitas</h3></summary>
  <p><strong>Catatan:</strong> Mengubah perkalian panjang menjadi penjumlahan agar diferensiasi menjadi jauh lebih sederhana dan stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan ℓ(θ) = ln L(θ) dan membuktikan ekuivalensi titik maksimum global keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Sifat monoton naik ketat fungsi ln(u) pada u &gt; 0</li><li>Ekuivalensi arg max_{θ ∈ Θ} L(θ) = arg max_{θ ∈ Θ} ℓ(θ)</li><li>Transformasi produk menjadi penjumlahan ∑ ln f(xᵢ | θ)</li><li>Keuntungan stabilitas numerik (mencegah underflow floating-point)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ℓ(θ; x) = ln L(θ; x) = ∑ᵢ₌₁ⁿ ln f(xᵢ | θ) untuk semua θ ∈ Θ dengan L(θ; x) &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan L(θ; x) &gt; 0 pada subhimpunan Θ yang ditinjau; (2) terapkan sifat ln(ab) = ln a + ln b dan ln(a^b) = b ln a; (3) kumpulkan suku berdasarkan fungsi dari θ; (4) simpan bentuk penuh jika membandingkan antar-model.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika n = 1000 pengamatan independen masing-masing berpeluang 0,5, maka L = 0,5^{1000} ≈ 9,3×10^{−302} yang mudah mengalami underflow komputer, sedangkan ℓ = 1000 ln(0,5) ≈ −693,147 sangat mudah dihitung. Latihan: turunkan ℓ(λ) dari model Eksponensial f(x | λ) = λe^{−λx}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompensasi log-sum-exp untuk model campuran (mixture models).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9.3) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik logaritma dari penjumlahan seolah ln(a + b) = ln a + ln b, atau melupakan batas L(θ) &gt; 0.</p>
  </details>
  <details>
  <summary><h3>E. Likelihood relatif dan profil likelihood satu dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan cara membandingkan secara visual seberapa tajam puncak likelihood di sekitar θ̂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung likelihood relatif R(θ) = L(θ)/L(θ̂) dan menafsirkan bentuk puncak tajam vs datar.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi R(θ) = L(θ)/L(θ̂) ∈ [0, 1]</li><li>Hubungan dengan selisih log-likelihood: ℓ(θ) − ℓ(θ̂) = ln R(θ) ≤ 0</li><li>Puncak tajam (informasi tinggi) vs puncak datar (informasi rendah)</li><li>Pengaruh ukuran sampel n terhadap penyempitan kurva R(θ)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>R(θ) = L(θ; x) / L(θ̂; x) = exp(ℓ(θ) − ℓ(θ̂)), memenuhi R(θ̂) = 1 dan 0 ≤ R(θ) ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) temukan θ̂_MLE dan nilai maksimum ℓ(θ̂); (2) evaluasi ℓ(θ) pada beberapa titik grid di sekitar θ̂; (3) hitung R(θ) = exp(ℓ(θ) − ℓ(θ̂)); (4) identifikasi rentang θ dengan R(θ) ≥ 0,15 sebagai gambaran visual kestabilan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada koin n = 10 dengan x = 7, p̂ = 0,7 dan R(0,5) = (0,5¹⁰)/(0,7⁷·0,3³) ≈ 0,4392 (masih cukup masuk akal). Jika n = 100 dengan x = 70, R(0,5) = (0,5¹⁰⁰)/(0,7⁷⁰·0,3³⁰) ≈ 0,000267 (hampir mustahil!). Latihan: hitung R(0,6) untuk kasus n = 10, x = 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi R(θ) ke selang kepercayaan berbasis uji rasio likelihood (Buku 12–13 &amp; Uji Hipotesis).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan kurva R(θ) yang lebar pada n kecil sebagai kegagalan rumus MLE.</p>
  </details>
  <details>
  <summary><h3>F. Statistik ringkas (kecukupan pengantar) dari bentuk likelihood</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana fungsi likelihood sering hanya bergantung pada beberapa ringkasan data seperti ∑ xᵢ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali statistik ringkas yang menyerap seluruh ketergantungan pada θ dalam L(θ; x).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Pengamatan aljabar: pada Poisson, L hanya memuat x melalui ∑ xᵢ</li><li>Pada Normal(μ, σ²), L hanya memuat data melalui ∑ xᵢ dan ∑ xᵢ²</li><li>Menghemat perhitungan dengan meringkas dataset besar</li><li>Pengalihan pembuktian Teorema Faktorisasi Fisher–Neyman ke Buku 11</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada contoh Poisson(λ): L(λ; x) = (∏ 1/xᵢ!) · e^{−nλ} λ^{∑ xᵢ}. Ketergantungan pada data x yang berinteraksi dengan λ hanya melalui T(x) = ∑ xᵢ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tulis L(θ; x) lengkap; (2) pisahkan suku yang murni bergantung pada x dari suku yang memuat (x, θ); (3) catat besaran ringkas T(x) yang cukup untuk menghitung MLE tanpa menyimpan data mentah berulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua tim mencatat jumlah cacat di 5 kotak: Tim A (0, 2, 1, 3, 4) dan Tim B (2, 2, 2, 2, 2). Keduanya punya n = 5 dan ∑ xᵢ = 10, sehingga kurva likelihood Poisson L(λ) keduanya persis proporsional dan keduanya memberi λ̂ = 2,0. Latihan: sebutkan ringkasan data minimum untuk menghitung MLE Normal(μ, σ²).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori formal statistik cukup (sufficient statistic), minimalitas, dan teorema Rao–Blackwell sepenuhnya menjadi bahasan Buku 11 Bab 7–8.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 6.2 &amp; 7.2.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua dataset berbeda harus selalu menghasilkan kurva likelihood yang berbeda meskipun statistik ringkasnya identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Fungsi Skor, Persamaan Kemungkinan, dan Uji Turunan Kedua</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan alat kalkulus standar untuk menemukan dan memverifikasi maksimum global dari log-likelihood pada model reguler yang terdiferensialkan.</p>
  <details>
  <summary><h3>A. Fungsi skor U(θ) dan persamaan kemungkinan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan turunan pertama log-likelihood sebagai pencari kandidat titik stasioner MLE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan fungsi skor U(θ) = dℓ/dθ dan menyusun persamaan kemungkinan U(θ̂) = 0.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi fungsi skor skalar U(θ) = ∂ℓ(θ; x)/∂θ</li><li>Generalisasi vektor skor U(θ) = ∇ℓ(θ; x) untuk d parameter</li><li>Syarat perlu ekstremum interior: U(θ̂) = 0</li><li>Pengingat bahwa U(θ̂) = 0 tidak menjamin maksimum global!</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>U(θ) = dℓ(θ; x)/dθ (skalar) atau U(θ) = (∂ℓ/∂θ₁, …, ∂ℓ/∂θ_d)ᵀ (vektor). Persamaan kemungkinan (likelihood equation) adalah U(θ̂) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah standar: (1) pastikan ℓ(θ) terdiferensialkan pada interior Θ; (2) diferensialkan terhadap θ sambil memperlakukan xᵢ sebagai konstanta; (3) samakan hasil dengan nol; (4) selesaikan untuk memperoleh kandidat titik kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model Poisson(λ): ℓ(λ) = −nλ + (∑ xᵢ) ln λ − ∑ ln(xᵢ!). Maka fungsi skor adalah U(λ) = −n + (∑ xᵢ)/λ. Persamaan U(λ̂) = 0 langsung memberi λ̂ = (∑ xᵢ)/n = x̄ (untuk x̄ &gt; 0). Latihan: turunkan fungsi skor untuk Bernoulli(p).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian E_θ[U(θ)] = 0 dan teori informasi Fisher populasi dibahas mendalam pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2.2) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan kasus batas (mis. ∑ xᵢ = 0 pada Poisson) yang membuat U(λ) = 0 tak memiliki solusi di (0, ∞).</p>
  </details>
  <details>
  <summary><h3>B. Uji turunan kedua dan syarat kelengkungan cekung</h3></summary>
  <p><strong>Catatan:</strong> Membedakan maksimum lokal dari minimum lokal atau titik belok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ℓ″(θ) dan membuktikan cekung ketat (strictly concave) pada model satu parameter.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Syarat cukup lokal: U(θ̂) = 0 dan ℓ″(θ̂) &lt; 0</li><li>Kondisi cekung global: ℓ″(θ) &lt; 0 untuk semua θ ∈ Θ</li><li>Implikasi cekung ketat: titik stasioner tunggal pasti maksimum global unik</li><li>Contoh uji cekung pada Binomial, Poisson, dan Eksponensial</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika U(θ̂) = 0 dan ℓ″(θ̂) &lt; 0, maka θ̂ maksimum lokal. Jika ℓ″(θ) &lt; 0 di seluruh interval terbuka Θ, maka θ̂ adalah maksimum global unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) turunkan U(θ) sekali lagi menjadi ℓ″(θ); (2) evaluasi tanda ℓ″(θ) di titik kritis θ̂ dan idealnya pada seluruh Θ; (3) bila tanda negatif di seluruh Θ, nyatakan θ̂ sebagai maksimum global unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Poisson(λ) dengan ∑ xᵢ &gt; 0: ℓ″(λ) = −(∑ xᵢ)/λ². Karena ∑ xᵢ &gt; 0 dan λ² &gt; 0, maka ℓ″(λ) &lt; 0 untuk semua λ &gt; 0. Maka λ̂ = x̄ dijamin maksimum global unik! Latihan: tunjukkan bahwa ℓ″(p) &lt; 0 untuk semua p ∈ (0, 1) pada Binomial(n, p) bila 0 &lt; x &lt; n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Karush–Kuhn–Tucker umum untuk kendala pertidaksamaan nonlinear.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Wackerly et al. (2008, Bab 9.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan solusi U(θ̂) = 0 sebagai MLE tanpa pernah memeriksa tanda turunan kedua ℓ″(θ̂) &lt; 0.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Hessian untuk model dua atau lebih parameter</h3></summary>
  <p><strong>Catatan:</strong> Memperluas uji turunan kedua ke kasus multivariat θ = (θ₁, …, θ_d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membentuk matriks Hessian H(θ) berukuran 2×2 dan memeriksa syarat definit negatifnya.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi entri Hessian H_{jk} = ∂²ℓ/(∂θ_j ∂θ_k)</li><li>Uji definit negatif 2×2: H₁₁ &lt; 0 dan det(H) = H₁₁H₂₂ − H₁₂² &gt; 0</li><li>Mengenali titik sadel (det H &lt; 0) dan kasus tak konklusif (det H = 0)</li><li>Penerapan pada Normal(μ, σ²)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>H(θ) = [∂²ℓ/(∂θ_j ∂θ_k)]. Pada dimensi d = 2, titik kritis θ̂ adalah maksimum lokal jika H₁₁(θ̂) &lt; 0 dan H₁₁(θ̂)H₂₂(θ̂) − H₁₂(θ̂)² &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi 2×2: (1) hitung ℓ_{11}, ℓ_{22}, dan ℓ_{12} = ℓ_{21}; (2) substitusikan titik kritis (θ̂₁, θ̂₂); (3) periksa ℓ_{11} &lt; 0; (4) hitung determinan det(H) = ℓ_{11}ℓ_{22} − ℓ_{12}² dan pastikan &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Normal(μ, σ²), turunan campuran di (μ̂ = x̄, σ̂² = s_n²) adalah ℓ_{μ,σ²} = −∑(xᵢ − x̄)/(σ̂²)² = 0! Sementara itu ℓ_{μμ} = −n/σ̂² &lt; 0 dan ℓ_{σ²σ²} = −n/(2σ̂⁴) &lt; 0. Determinan det(H) = n²/(2σ̂⁶) &gt; 0, membuktikan (x̄, s_n²) benar-benar maksimum lokal ketat! Latihan: verifikasi entri ℓ_{σ²σ²} = −n/(2σ̂⁴).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Sylvester dimensi umum d &gt; 3 secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Hogg et al. (2019, Bab 6.4) dan Casella &amp; Berger (2002, Bab 7.2.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memeriksa ℓ_{11} &lt; 0 dan ℓ_{22} &lt; 0 saja sudah cukup untuk membuktikan maksimum tanpa mengecek suku silang ℓ_{12}.</p>
  </details>
  <details>
  <summary><h3>D. Informasi teramati (Observed Fisher Information)</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan kelengkungan negatif log-likelihood di puncak sebagai ketajaman estimasi pada dataset tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung informasi teramati J(θ̂) = −ℓ″(θ̂) dan menafsirkan hubungannya dengan kelengkungan puncak likelihood.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi informasi teramati skalar J(θ̂) = −ℓ″(θ̂)</li><li>Definisi matriks J(θ̂) = −H(θ̂) pada kasus vektor</li><li>Perbedaan antara informasi teramati J(θ̂) (bergantung data) dan informasi Fisher ekspektasi I(θ)</li><li>Intuisi: J(θ̂) besar berarti puncak tajam</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>J(θ̂) = −ℓ″(θ̂; x) &gt; 0 (untuk maksimum interior). Pada vektor parameter, J(θ̂) = −H(θ̂; x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) turunkan ℓ″(θ); (2) beri tanda negatif; (3) substitusikan θ̂_MLE dan data aktual x; (4) bandingkan nilai J(θ̂) saat n bertambah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Poisson(λ) dengan n = 10 dan ∑ xᵢ = 30 (λ̂ = 3,0), ℓ″(λ) = −30/λ², sehingga informasi teramati J(3,0) = 30/9 ≈ 3,333. Jika n = 100 dengan ∑ xᵢ = 300 (λ̂ tetap 3,0), J(3,0) melonjak 10× menjadi 300/9 ≈ 33,333. Latihan: hitung J(p̂) untuk Binomial(n, p) dengan n = 40 dan x = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan 1/√J(θ̂) untuk menyusun selang kepercayaan asimtotik Wald dibahas di Buku 12–13 dan batas Cramér–Rao di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9.5) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan informasi teramati J(θ̂) dengan nilai ekspektasi teoritis I(θ) pada setiap model (keduanya identik hanya pada kondisi khusus).</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan titik batas dan globalitas maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menjamin tidak ada titik batas ruang parameter atau puncak lain yang memiliki nilai likelihood lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyelesaikan pemeriksaan lengkap maksimum global: titik kritis interior ∪ titik batas ∪ titik non-terdiferensialkan.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Tiga lokasi kandidat maksimum global: interior stasioner, batas Θ, titik sudut</li><li>Contoh Binomial dengan x = 0 atau x = n</li><li>Bandingkan nilai ℓ(θ) di semua kandidat (bukan hanya satu!)</li><li>Pemeriksaan perilaku limit ℓ(θ) saat θ → batas terbuka</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>θ̂_MLE = arg max_{θ ∈ C} ℓ(θ; x), di mana C = {titik kritis interior} ∪ {batas tertutup Θ} ∪ {titik tak terdiferensialkan}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur global: (1) daftarkan seluruh titik kritis interior dari U(θ) = 0; (2) tambahkan titik ujung Θ dan titik sudut; (3) periksa limit menuju ujung terbuka (mis. θ → 0⁺ atau ∞); (4) pilih kandidat dengan nilai ℓ(θ) terbesar mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Binomial(n = 8, p) dengan x = 0, L(p) = (1−p)⁸ adalah fungsi turun ketat pada [0, 1]. Persamaan U(p) = −8/(1−p) = 0 tidak punya akar di (0, 1), tetapi titik batas p = 0 menghasilkan L(0) = 1 (maksimum global!). Latihan: lakukan hal serupa untuk x = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan detail likelihood multimodal seperti Cauchy dilakukan di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan MLE tidak ada hanya karena persamaan U(θ) = 0 tidak mempunyai akar di interval terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Maksimum Likelihood Satu Parameter — Model Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan MLE satu parameter pada lima model diskrit klasik: Bernoulli/Binomial, Poisson, Geometrik (dua konvensi), Hipergeometrik, dan Binomial Negatif.</p>
  <details>
  <summary><h3>A. MLE untuk Bernoulli(p) dan Binomial(n, p)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus klasik p̂_MLE = x/n beserta penanganan kasus batas x = 0 dan x = n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan p̂_MLE untuk sampel Bernoulli maupun cacahan tunggal Binomial secara lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Penulisan L(p) dan ℓ(p) untuk sampel i.i.d. Bernoulli</li><li>Penyelesaian skor U(p) = (∑ xᵢ)/p − (n − ∑ xᵢ)/(1 − p) = 0</li><li>Uji cekung ℓ″(p) &lt; 0 pada (0, 1)</li><li>Penanganan batas x = 0 (p̂ = 0) dan x = n (p̂ = 1)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Xᵢ ~ Bernoulli(p) i.i.d., S = ∑ Xᵢ: ℓ(p) = S ln p + (n − S) ln(1 − p). Maka p̂_MLE = S/n = X̄ pada p ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) periksa apakah 0 &lt; s &lt; n; (2) jika ya, selesaikan U(p) = 0 dan periksa ℓ″(p) = −s/p² − (n−s)/(1−p)² &lt; 0; (3) jika s = 0, tetapkan p̂ = 0; jika s = n, tetapkan p̂ = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 25 transaksi diuji, ditemukan 4 transaksi mengalami kesalahan input. Maka ℓ(p) = 4 ln p + 21 ln(1−p), U(p) = 4/p − 21/(1−p) = 0 ⇒ 4(1−p) = 21p ⇒ p̂_MLE = 4/25 = 0,16. Informasi teramati J(0,16) = 4/0,16² + 21/0,84² ≈ 186,01. Latihan: turunkan ulang untuk m sampel independen Y_j ~ Binomial(n_j, p).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi logistik (p bergantung kovariat).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2.2) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan p(1−p) tanpa mengecek apakah x = 0 atau x = n terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. MLE untuk Poisson(λ) pada data cacahan kejadian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan λ̂_MLE = x̄ untuk model kedatangan diskrit berparameter tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menghitung λ̂_MLE untuk pengamatan dengan interval waktu sama maupun interval waktu tᵢ berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Model standar Xᵢ ~ Poisson(λ) i.i.d. ⇒ λ̂ = X̄</li><li>Perluasan interval paparan berbeda: Xᵢ ~ Poisson(λtᵢ) ⇒ λ̂ = (∑ Xᵢ)/(∑ tᵢ)</li><li>Kasus batas semua pengamatan nol (∑ xᵢ = 0 ⇒ λ̂ = 0 bila 0 ∈ Θ)</li><li>Verifikasi ℓ″(λ) = −(∑ xᵢ)/λ² &lt; 0</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Xᵢ ~ Poisson(λ): λ̂_MLE = X̄. Untuk paparan berbeda Xᵢ ~ Poisson(λtᵢ): λ̂_MLE = (∑ᵢ₌₁ⁿ Xᵢ) / (∑ᵢ₌₁ⁿ tᵢ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan apakah tiap pengamatan memakai periode t sama atau berbeda; (2) untuk t sama hitung x̄, untuk t berbeda bagi total kejadian dengan total paparan; (3) cantumkan satuan laju (mis. kejadian/jam).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga loket dipantau selama t₁ = 2 jam (5 antrean), t₂ = 3 jam (9 antrean), dan t₃ = 5 jam (16 antrean). Total kejadian = 30 dan total waktu = 10 jam, sehingga λ̂_MLE = 30/10 = 3,0 kejadian/jam. Latihan: jelaskan mengapa rata-rata biasa dari (5/2, 9/3, 16/5) = 2,90 berbeda dengan MLE.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses Poisson tak homogen λ(t) (cabang Probabilitas Lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wackerly et al. (2008, Bab 9.7) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan laju mentah xᵢ/tᵢ tanpa membobot dengan durasi paparan tᵢ.</p>
  </details>
  <details>
  <summary><h3>C. MLE untuk Geometrik(p) pada dua konvensi dukungan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak terjadi kekeliruan akibat perbedaan definisi distribusi Geometrik antar buku teks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan p̂_MLE baik untuk konvensi jumlah percobaan (𝒳 = {1,2,…}) maupun jumlah gagal (𝒳 = {0,1,…}).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Konvensi A (jumlah percobaan): P(X = x) = (1−p)^{x−1}p ⇒ p̂ = 1/X̄</li><li>Konvensi B (jumlah gagal): P(Y = y) = (1−p)^y p ⇒ p̂ = 1/(1 + Ȳ)</li><li>Bukti bahwa kedua konvensi konsisten karena X = Y + 1</li><li>Uji turunan kedua ℓ″(p) &lt; 0</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi A: ℓ(p) = n ln p + (∑ xᵢ − n) ln(1 − p) ⇒ p̂_MLE = n/(∑ xᵢ) = 1/X̄. Konvensi B: p̂_MLE = n/(n + ∑ yᵢ) = 1/(1 + Ȳ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) selalu nyatakan definisi X sebelum menulis PMF; (2) bila X mulai dari 1 gunakan 1/x̄; (3) bila Y mulai dari 0 gunakan 1/(1 + ȳ); (4) verifikasi dengan substitusi X = Y + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada 4 uji penetrasi sistem, jumlah percobaan hingga sukses pertama adalah (2, 5, 1, 4) sehingga x̄ = 3,0 dan p̂_MLE = 1/3 ≈ 0,333. Dengan konvensi gagal sebelum sukses, datanya (1, 4, 0, 3) sehingga ȳ = 2,0 dan p̂_MLE = 1/(1 + 2,0) = 1/3 ≈ 0,333. Latihan: hitung p̂ jika seluruh 4 uji langsung sukses pada percobaan pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi Geometrik terpotong atas.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Casella &amp; Berger (2002, Bab 3.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus p̂ = 1/x̄ untuk data yang sebenarnya mencacah kegagalan (memungkinkan x̄ &lt; 1 dan p̂ &gt; 1!).</p>
  </details>
  <details>
  <summary><h3>D. MLE untuk ukuran populasi N pada model Hipergeometrik</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan teknik rasio likelihood diskrit ketika parameter N berupa bilangan bulat tak terdiferensialkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan N̂_MLE pada masalah tangkap-tangkap ulang (capture-recapture) memakai syarat L(N)/L(N−1) ≥ 1.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Model Hipergeometrik(N, M, n) dengan M ditandai, n sampel kedua, k teramati bertanda</li><li>Mengapa turunan dℓ/dN tidak sah (N bilangan bulat!)</li><li>Metode rasio likelihood berurutan R(N) = L(N)/L(N−1) = [(N−M)(N−n)] / [N(N−M−n+k)]</li><li>Solusi Lincoln–Petersen: N̂_MLE = ⌊Mn/k⌋ (atau juga ⌊Mn/k⌋ − 1 bila tepat bulat)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat L(N) ≥ L(N−1) ⇔ (N−M)(N−n) ≥ N(N−M−n+k) ⇔ N ≤ Mn/k. Jadi N̂_MLE = ⌊Mn/k⌋ (k ≥ 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan N ≥ M + n − k; (2) periksa kasus k = 0 (likelihood naik terus tanpa maksimum hingga!); (3) hitung rasio Mn/k; (4) ambil bagian bulat bawah ⌊Mn/k⌋; jika Mn/k tepat bilangan bulat, baik Mn/k maupun Mn/k − 1 sama-sama memaksimalkan L(N).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Studi populasi ikan di kolam: M = 40 ikan ditandai lalu dilepas; tangkapan kedua n = 30 menemukan k = 6 ikan bertanda. Maka Mn/k = 1200/6 = 200 (tepat bulat!), sehingga baik N̂ = 199 maupun N̂ = 200 memberi likelihood maksimum identik. Latihan: hitung N̂_MLE jika M = 50, n = 40, dan k = 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model Jolly–Seber untuk populasi terbuka.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Contoh 7.2.7) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan terhadap N secara kontinu padahal N wajib bilangan bulat ≥ max(M, n) dan mengabaikan kasus dua nilai maksimum saat Mn/k bulat.</p>
  </details>
  <details>
  <summary><h3>E. MLE untuk Binomial Negatif(r, p) dengan r diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan MLE peluang sukses p ketika target jumlah sukses r ditentukan sebelumnya oleh rancangan eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan p̂_MLE = nr/(∑ xᵢ) (konvensi percobaan) dan membedakannya dari kasus Binomial.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Perbedaan rancangan sampling: n tetap (Binomial) vs r sukses tetap (Binomial Negatif)</li><li>Konvensi jumlah percobaan: p̂_MLE = nr/(∑ xᵢ)</li><li>Konvensi jumlah gagal: p̂_MLE = nr/(nr + ∑ yᵢ)</li><li>Fakta menarik: rumus angka taksiran p̂ sama persis dengan Binomial!</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m sampel independen Xᵢ ~ NB(r, p) (jumlah percobaan hingga sukses ke-r), p̂_MLE = mr / (∑ᵢ₌₁ᵐ Xᵢ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan r diketahui dan konvensi dukungan (percobaan ≥ r vs gagal ≥ 0); (2) jumlahkan total percobaan T = ∑ xᵢ; (3) hitung p̂ = (total sukses mr)/(total percobaan T).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peneliti merekrut 3 kali gelombang sampai masing-masing memperoleh r = 5 responden setuju. Jumlah orang yang dihubungi berturut-turut (18, 22, 20), total 60 orang untuk 15 responden setuju. Maka p̂_MLE = 15/60 = 0,25. Latihan: hitung ulang bila data ditulis dalam jumlah penolakan (13, 17, 15).</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi simultan dua parameter (r, p) memerlukan metode numerik karena memuat fungsi digamma.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar rumus Binomial dengan Binomial Negatif ketika r tidak diketahui atau melupakan bahwa p̂ hanya bergantung pada rasio total sukses/total percobaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Maksimum Likelihood Satu Parameter — Model Kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan MLE satu parameter pada lima model kontinu penting: Eksponensial, Normal (satu parameter diketahui), Rayleigh, Laplace (non-terdiferensialkan), dan Pareto (x_m diketahui).</p>
  <details>
  <summary><h3>A. MLE untuk Eksponensial (laju λ dan skala β)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan λ̂ = 1/x̄ dan β̂ = x̄ beserta verifikasi kurvatur negatif global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan kedua parameterisasi Eksponensial dan mengonfirmasi bahwa keduanya saling berkebalikan.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Parameterisasi laju f(x | λ) = λe^{−λx}, x &gt; 0 ⇒ λ̂ = 1/X̄</li><li>Parameterisasi skala f(x | β) = (1/β)e^{−x/β}, x &gt; 0 ⇒ β̂ = X̄</li><li>Verifikasi ℓ″(λ) = −n/λ² &lt; 0 di seluruh λ &gt; 0</li><li>Penerapan pada waktu antar-kedatangan dan umur komponen</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ℓ(λ) = n ln λ − λ ∑ᵢ₌₁ⁿ xᵢ ⇒ U(λ) = n/λ − ∑ xᵢ = 0 ⇒ λ̂_MLE = n/(∑ xᵢ) = 1/X̄. Dengan β = 1/λ, β̂_MLE = X̄.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan seluruh xᵢ &gt; 0; (2) nyatakan apakah targetnya laju λ atau rata-rata umur β; (3) hitung x̄; (4) laporkan λ̂ = 1/x̄ (satuan per waktu) atau β̂ = x̄ (satuan waktu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu antar-kegagalan (jam) pada 5 pompa tercatat (120, 80, 150, 90, 60). Total = 500 jam, x̄ = 100 jam. Maka taksiran MLE skala β̂ = 100 jam dan laju kegagalan λ̂ = 0,01 kegagalan/jam. Informasi teramati J(λ̂) = 5/0,01² = 50.000. Latihan: turunkan ℓ″(β) dan tunjukkan nilainya negatif di β = β̂.</p>
  <h4>Batas Cakupan</h4>
  <p>Data waktu kegagalan tersensor kanan dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wackerly et al. (2008, Bab 9.7) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka λ̂ = 100 untuk parameter laju karena tertukar dengan parameter skala β.</p>
  </details>
  <details>
  <summary><h3>B. MLE untuk Normal dengan satu parameter diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menangani dua kasus berbeda: σ diketahui (menduga μ) dan μ diketahui (menduga σ²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan μ̂ = X̄ saat σ diketahui dan σ̂² = (1/n)∑(Xᵢ − μ₀)² saat μ₀ diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Kasus 1 (σ₀ diketahui): ℓ(μ) = −(1/(2σ₀²))∑(xᵢ − μ)² + C ⇒ μ̂ = X̄</li><li>Kasus 2 (μ₀ diketahui): U(σ²) = −n/(2σ²) + ∑(xᵢ−μ₀)²/(2σ⁴) = 0 ⇒ σ̂² = (1/n)∑(xᵢ−μ₀)²</li><li>Verifikasi ℓ″(μ) = −n/σ₀² &lt; 0 dan ℓ″(σ̂²) = −n/(2σ̂⁴) &lt; 0</li><li>Perhatikan perbedaan pembagi dengan S²</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>σ₀ diketahui: μ̂_MLE = X̄. μ₀ diketahui: σ̂²_MLE = (1/n) ∑ᵢ₌₁ⁿ (Xᵢ − μ₀)² (untuk ∑(xᵢ − μ₀)² &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan parameter mana yang diketahui tetap; (2) pada kasus μ₀ diketahui, hitung jumlah kuadrat terhadap μ₀ (bukan terhadap x̄); (3) bagi dengan n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kalibrasi voltase standar μ₀ = 5,00 V menghasilkan (4,95; 5,05; 5,02; 4,98). Simpangan kuadrat terhadap 5,00 adalah 0,0025 + 0,0025 + 0,0004 + 0,0004 = 0,0058. Jadi σ̂²_MLE = 0,0058/4 = 0,00145 V² (σ̂ ≈ 0,0381 V). Latihan: buktikan bahwa pada Normal(μ₀, σ²), ℓ(σ²) cekung hanya di daerah σ² &lt; 2σ̂², tetapi tetap memiliki maksimum global tunggal di σ̂².</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus kedua parameter tak diketahui secara simultan diselesaikan di Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2.2) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan ℓ″(σ²) &lt; 0 untuk semua σ² &gt; 0 padahal pada σ² sangat besar ℓ″(σ²) berubah menjadi positif (titik belok!).</p>
  </details>
  <details>
  <summary><h3>C. MLE untuk distribusi Rayleigh(σ)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan model satu parameter yang banyak dipakai untuk kecepatan angin dan kesalahan posisi dua dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan σ̂_MLE = √[(1/(2n))∑ Xᵢ²] dari PDF Rayleigh.</p>
  <h4>Poin bahasan</h4>
  <ul><li>PDF Rayleigh: f(x | σ) = (x/σ²) exp(−x²/(2σ²)), x &gt; 0</li><li>Fungsi log-likelihood ℓ(σ) = −2n ln σ − (∑ xᵢ²)/(2σ²) + ∑ ln xᵢ</li><li>Penyelesaian skor U(σ) = −2n/σ + (∑ xᵢ²)/σ³ = 0</li><li>Hubungan dengan akar rata-rata kuadrat (RMS)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>σ̂_MLE = √[(1/(2n)) ∑ᵢ₌₁ⁿ Xᵢ²]. (Dengan notasi σ²: σ̂²_MLE = (1/(2n)) ∑ Xᵢ²).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan seluruh xᵢ &gt; 0; (2) hitung jumlah kuadrat ∑ xᵢ²; (3) bagi dengan 2n; (4) tarik akar kuadrat untuk memperoleh σ̂ dalam satuan asli data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kecepatan angin puncak (m/s) pada 4 hari adalah (4, 6, 8, 6). Jumlah kuadrat = 16 + 36 + 64 + 36 = 152. Maka σ̂²_MLE = 152/(2×4) = 19,0 dan σ̂_MLE = √19,0 ≈ 4,359 m/s. Latihan: bandingkan dengan penduga MoM Rayleigh menggunakan fakta E[X] = σ√(π/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi Rice atau Weibull 2 parameter (Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Casella &amp; Berger (2002, Bab 7.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor 2 pada penyebut 2n saat menurunkan −∑ xᵢ²/(2σ²) terhadap σ.</p>
  </details>
  <details>
  <summary><h3>D. MLE untuk Laplace(μ, 1): fungsi nilai mutlak non-terdiferensialkan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh klasik model kontinu di mana fungsi skor gagal di titik data tetapi MLE tetap eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa μ̂_MLE untuk distribusi Laplace(μ, b diketahui) adalah median sampel.</p>
  <h4>Poin bahasan</h4>
  <ul><li>PDF Laplace: f(x | μ, b) = (1/(2b)) exp(−|x − μ|/b)</li><li>Log-likelihood: ℓ(μ) = −(1/b) ∑ |xᵢ − μ| − n ln(2b)</li><li>Maksimisasi ℓ(μ) ekuivalen minimisasi g(μ) = ∑ |xᵢ − μ|</li><li>Mengapa kemiringan g(μ) berubah tanda tepat di median sampel x̃</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>μ̂_MLE = arg min_{μ ∈ ℝ} ∑ᵢ₌₁ⁿ |xᵢ − μ| = x̃ (median sampel). Jika n genap, setiap μ ∈ [x_(n/2), x_(n/2+1)] adalah MLE!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian &amp; hitung: (1) urutkan x_(1) ≤ … ≤ x_(n); (2) perhatikan turunan potongan g′(μ) = (#{xᵢ &lt; μ} − #{xᵢ &gt; μ}); (3) nilai g′(μ) beralih dari negatif ke positif tepat saat separuh data berada di kiri dan separuh di kanan; (4) ambil x_(k+1) untuk n ganjil atau rentang tengah (konvensi titik tengah) untuk n genap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran bias sensor dengan galat Laplace memberikan (10, 12, 11, 45, 13). Urutan = (10, 11, 12, 13, 45). MLE lokasi adalah μ̂_MLE = x_(3) = 12,0 (tidak terseret oleh lonjakan 45!). Latihan: buktikan bahwa jika n = 4 dengan data (1, 2, 5, 6), setiap μ ∈ [2, 5] menghasilkan nilai ∑|xᵢ − μ| = 8 yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>MLE parameter skala b pada Laplace dibahas singkat sebagai latihan b̂ = (1/n)∑|xᵢ − μ̂|.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan MLE tidak ada karena |xᵢ − μ| memiliki sudut tajam (tidak terdiferensialkan) di μ = xᵢ.</p>
  </details>
  <details>
  <summary><h3>E. MLE untuk Pareto(x_m, α) dengan batas bawah x_m diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penduga bentuk ekor berat α̂_MLE tanpa syarat α &gt; 1 sebagaimana MoM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan α̂_MLE = n / ∑ ln(xᵢ/x_m) dan membedakan kelebihannya terhadap MoM.</p>
  <h4>Poin bahasan</h4>
  <ul><li>PDF Pareto: f(x | α) = α x_m^α / x^{α+1} untuk x ≥ x_m</li><li>Log-likelihood: ℓ(α) = n ln α + nα ln x_m − (α + 1) ∑ ln xᵢ</li><li>Penyelesaian skor: α̂_MLE = n / ∑ᵢ₌₁ⁿ ln(xᵢ/x_m)</li><li>Keunggulan: valid untuk semua α &gt; 0 termasuk ekor sangat berat α ≤ 1!</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x_m diketahui dan semua xᵢ &gt; x_m: α̂_MLE = n / ∑ᵢ₌₁ⁿ ln(xᵢ / x_m). Uji cekung: ℓ″(α) = −n/α² &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan seluruh xᵢ &gt; x_m; (2) hitung rasio xᵢ/x_m dan logaritma naturalnya; (3) jumlahkan; (4) bagi n dengan jumlah tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Batas minimum klaim asuransi adalah x_m = 10 juta rupiah. Empat klaim tercatat (12, 20, 35, 80). Rasio = (1,2; 2,0; 3,5; 8,0); ln rasio = (0,1823; 0,6931; 1,2528; 2,0794), jumlah ≈ 4,2077. Maka α̂_MLE = 4 / 4,2077 ≈ 0,951. Perhatikan α̂ &lt; 1 artinya mean teoretis tak hingga — kondisi di mana MoM gagal total! Latihan: hitung ulang jika data keempat naik ke 160 juta rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus x_m juga tidak diketahui (kasus batas X_(1)) dibahas di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9) dan Casella &amp; Berger (2002, Bab 7.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus MoM α̂ = x̄/(x̄ − x_m) saat data berekor sangat berat atau ketika ada xᵢ = x_m.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Maksimum Likelihood Dua Parameter dan Solusi Multivariat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani pemaksimuman likelihood dua parameter secara simultan — mencakup solusi analitik penuh (Normal, Seragam, Log-Normal) maupun sistem skor terkopel tanpa bentuk tertutup (Gamma, Beta, Weibull).</p>
  <details>
  <summary><h3>A. MLE simultan Normal(μ, σ²) dan verifikasi global</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pasangan klasik (μ̂, σ̂²) = (X̄, S_n²) sekaligus membuktikan globalitasnya lewat profil likelihood.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan kedua persamaan skor Normal dan membuktikan bahwa μ̂ tidak bergantung pada σ².</p>
  <h4>Poin bahasan</h4>
  <ul><li>Fungsi log-likelihood ℓ(μ, σ²) = −(n/2) ln(2π) − (n/2) ln(σ²) − [∑(xᵢ − μ)²]/(2σ²)</li><li>Penyelesaian μ̂ = X̄ untuk setiap σ² &gt; 0 tetap</li><li>Substitusi μ̂ ke ℓ memberi profil ℓ_p(σ²) → σ̂² = (1/n)∑(Xᵢ − X̄)²</li><li>Verifikasi bahwa pembagi n adalah ciri MLE, bukan kesalahan hitung</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>μ̂_MLE = X̄ dan σ̂²_MLE = (1/n) ∑ᵢ₌₁ⁿ (Xᵢ − X̄)² = S_n² (memerlukan minimal dua nilai xᵢ berbeda agar σ̂² &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah derivasi: (1) turunkan ∂ℓ/∂μ = 0 ⇒ μ̂ = x̄ (bebas σ²!); (2) masukkan μ = x̄ ke ℓ(μ, σ²) sehingga menjadi fungsi satu variabel σ²; (3) turunkan terhadap σ² dan samakan 0 ⇒ σ̂² = s_n²; (4) verifikasi kurvatur negatif global pada profil σ².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran kadar pH air n = 5 adalah (7,1; 6,9; 7,2; 7,0; 7,3). Rata-rata x̄ = 7,10. Jumlah kuadrat simpangan = 0,00 + 0,04 + 0,01 + 0,01 + 0,04 = 0,10. Maka μ̂_MLE = 7,10 dan σ̂²_MLE = 0,10/5 = 0,020 (σ̂ ≈ 0,141). Latihan: hitung nilai ℓ(μ̂, σ̂²) penuh (termasuk konstanta −(n/2)ln(2π)).</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat bias E[S_n²] = [(n−1)/n]σ² dan perbaikan tak berbiasnya dibahas tuntas di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Contoh 7.2.5) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti σ̂²_MLE menjadi S² (pembagi n−1) tanpa menyadari bahwa nilai ℓ(x̄, S²) lebih kecil daripada ℓ(x̄, S_n²).</p>
  </details>
  <details>
  <summary><h3>B. MLE untuk Seragam pada interval [a, b]</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pemaksimuman dua parameter murni lewat kendala indikator dukungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan (â_MLE, b̂_MLE) = (X_(1), X_(n)) secara ketat tanpa kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Penulisan L(a, b) = (b − a)^{−n} · 𝟙(a ≤ x_(1)) · 𝟙(x_(n) ≤ b)</li><li>Monotonisitas: L membesar bila lebar b − a diperkecil</li><li>Nilai minimum b − a yang tetap mematuhi kendala data</li><li>Perbandingan langsung dengan interval MoM dari Bab 6D</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>â_MLE = X_(1) = min(X₁, …, Xₙ) dan b̂_MLE = X_(n) = max(X₁, …, Xₙ), dengan nilai L maksimum = (X_(n) − X_(1))^{−n} (bila X_(n) &gt; X_(1)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) tulis faktor indikator dukungan seluruh data; (2) perhatikan bahwa L(a, b) bernilai 0 jika a &gt; x_(1) atau b &lt; x_(n); (3) di dalam daerah layak, turunkan nilai b − a sekecil mungkin dengan menaikkan a ke x_(1) dan menurunkan b ke x_(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sampel (2, 4, 6, 8) dari Uniform(a, b) menghasilkan â_MLE = 2,0 dan b̂_MLE = 8,0 (L = 6^{−4} ≈ 7,72×10^{−4}). Bandingkan dengan MoM pada Bab 6D: [1,127; 8,873]. Latihan: jelaskan secara intuitif mengapa MLE selalu menghasilkan interval yang lebih sempit daripada rentang populasi sebenarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan distribusi bersama (X_(1), X_(n)) dan koreksi biasnya diserahkan ke Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan ∂ln[(b−a)^{−n}]/∂a = 0 sehingga salah menyimpulkan MLE tidak ada.</p>
  </details>
  <details>
  <summary><h3>C. MLE untuk Log-Normal(μ, σ²)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan MLE analitik eksak lewat transformasi satu-ke-satu Y = ln X dan suku Jacobian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan (μ̂_MLE, σ̂²_MLE) untuk Log-Normal dan membuktikan mengapa suku Jacobian −∑ ln xᵢ tidak menggeser titik maksimum.</p>
  <h4>Poin bahasan</h4>
  <ul><li>PDF Log-Normal: f(x | μ, σ²) = [1/(xσ√(2π))] exp(−(ln x − μ)²/(2σ²))</li><li>Suku −∑ ln xᵢ bebas dari parameter (μ, σ²)</li><li>Solusi: μ̂ = (1/n)∑ ln Xᵢ dan σ̂² = (1/n)∑(ln Xᵢ − μ̂)²</li><li>Peringatan: saat membandingkan ℓ_max Log-Normal vs Gamma, suku −∑ ln xᵢ WAJIB disertakan!</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk yᵢ = ln xᵢ (xᵢ &gt; 0): μ̂_MLE = ȳ dan σ̂²_MLE = (1/n) ∑ᵢ₌₁ⁿ (yᵢ − ȳ)². Nilai penuh: ℓ_max = −(n/2)[ln(2πσ̂²) + 1] − ∑ ln xᵢ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan xᵢ &gt; 0; (2) transformasikan yᵢ = ln xᵢ; (3) hitung rata-rata dan varians pembagi n dari yᵢ; (4) sertakan suku Jacobian −∑ ln xᵢ ketika membandingkan kecocokan dengan model skala asli (Gamma/Normal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data waktu perbaikan (jam) adalah (2, 4, 8, 16). Maka y = ln x ≈ (0,6931; 1,3863; 2,0794; 2,7726), menghasilkan μ̂ = 1,7329 dan σ̂² = 0,6006. Cek mean populasi Ê[X] = exp(μ̂ + σ̂²/2) ≈ exp(2,0332) ≈ 7,638 jam. Latihan: hitung nilai ℓ_max penuh termasuk −∑ ln xᵢ ≈ −6,9315.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi bias Bradu–Mundlak untuk E[X] pada sampel kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Wasserman (2004, Bab 9). Digunakan kembali di studi kasus Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku −∑ ln xᵢ saat membandingkan log-likelihood maksimum Log-Normal melawan model Gamma atau Normal!</p>
  </details>
  <details>
  <summary><h3>D. MLE untuk Gamma(α, β) dan persamaan digamma</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan contoh pertama sistem dua persamaan MLE yang memerlukan solusi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi sistem dua persamaan Gamma menjadi satu persamaan nonlinear dalam parameter bentuk α menggunakan fungsi digamma ψ(α).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Konvensi skala β: ℓ(α, β) = (α−1)∑ ln xᵢ − (∑ xᵢ)/β − nα ln β − n ln Γ(α)</li><li>Eliminasi β̂(α) = x̄/α dari ∂ℓ/∂β = 0</li><li>Profil persamaan skor untuk α: ln α − ψ(α) = ln x̄ − (1/n)∑ ln xᵢ</li><li>Penggunaan nilai ruas kanan D = ln(AM) − ln(GM) &gt; 0</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>β̂(α) = x̄/α. Parameter bentuk α̂ memenuhi ln α − ψ(α) = ln x̄ − x̄_log, di mana ψ(α) = Γ′(α)/Γ(α) dan x̄_log = (1/n) ∑ ln xᵢ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah reduksi: (1) hitung rata-rata aritmetika x̄ dan rata-rata logaritma x̄_log; (2) hitung selisih positif D = ln x̄ − x̄_log (selalu &gt; 0 bila data tidak seragam via AM–GM!); (3) selesaikan ln α − ψ(α) = D secara numerik (Newton-Raphson pada Bab 16); (4) hitung β̂ = x̄/α̂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan x̄ = 10,0 dan x̄_log = 2,2026, sehingga D = ln(10) − 2,2026 ≈ 0,1000. Memakai aproksimasi awal α₀ ≈ 1/(2D) = 5,0 (karena ln α − ψ(α) ≈ 1/(2α) untuk α besar!), nilai ψ(5) ≈ 1,5061 dan ln(5) ≈ 1,6094 memberi selisih ≈ 0,1033 (sangat dekat ke 0,1000!). Latihan: buktikan bahwa ∂ℓ/∂β = 0 tepat menghasilkan β = x̄/α.</p>
  <h4>Batas Cakupan</h4>
  <p>Iterasi Newton-Raphson langkah demi langkah dibahas pada Bab 16 dan diterapkan di Bab 21.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Casella &amp; Berger (2002, Bab 7.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira persamaan skor Gamma mempunyai solusi aljabar bentuk tertutup seperti MoM.</p>
  </details>
  <details>
  <summary><h3>E. MLE untuk Beta(α, β) dengan sistem skor terkopel</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sistem dua persamaan nonlinear terkopel yang memanfaatkan rata-rata log(X) dan log(1−X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan dua persamaan skor Beta(α, β) memakai fungsi digamma ψ.</p>
  <h4>Poin bahasan</h4>
  <ul><li>PDF Beta: f(x | α, β) = [Γ(α+β)/(Γ(α)Γ(β))] x^{α−1} (1−x)^{β−1}</li><li>Statistik ringkas yang muncul: (1/n)∑ ln xᵢ dan (1/n)∑ ln(1 − xᵢ)</li><li>Sistem skor: ψ(α) − ψ(α+β) = (1/n)∑ ln xᵢ dan ψ(β) − ψ(α+β) = (1/n)∑ ln(1 − xᵢ)</li><li>Keterkaitan kuat dengan tebakan awal MoM Bab 6C</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ψ(α) − ψ(α + β) = (1/n) ∑ ln xᵢ dan ψ(β) − ψ(α + β) = (1/n) ∑ ln(1 − xᵢ), dengan xᵢ ∈ (0, 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan seluruh xᵢ ketat berada di dalam (0, 1) (tidak ada 0 atau 1 tepat!); (2) hitung rata-rata g₁ = (1/n)∑ ln xᵢ dan g₂ = (1/n)∑ ln(1 − xᵢ); (3) hitung tebakan awal (α₀, β₀) via MoM Bab 6C; (4) selesaikan sistem 2D secara numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu dataset proporsi kontinu memuat x₁ = 0, nilai ln(0) = −∞ membuat persamaan skor Beta runtuh. Solusi standar mencakup memodelkan titik massa 0 secara terpisah (zero-inflated) atau memverifikasi apakah data benar berasal dari Beta murni. Latihan: tuliskan matriks Hessian 2×2 Beta menggunakan fungsi trigamma ψ₁(z) = ψ′(z).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma optimisasi penuh BFGS atau regresi Beta.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2) dan Hogg et al. (2019, Bab 6.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai tepat 0 atau 1 ke rumus log-likelihood Beta tanpa penanganan batas.</p>
  </details>
  <details>
  <summary><h3>F. MLE untuk Weibull(k, λ) lewat eliminasi skala λ</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan reduksi profil serupa Gamma pada distribusi keandalan dua parameter yang paling populer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan λ̂(k) secara eksak dan menyusun satu persamaan nonlinear tunggal untuk parameter bentuk k.</p>
  <h4>Poin bahasan</h4>
  <ul><li>PDF Weibull: f(x | k, λ) = (k/λ)(x/λ)^{k−1} exp(−(x/λ)^k), x &gt; 0</li><li>Eliminasi eksak skala: λ̂(k) = [(1/n) ∑ xᵢ^k]^{1/k}</li><li>Persamaan profil bentuk: 1/k + (1/n)∑ ln xᵢ − (∑ xᵢ^k ln xᵢ)/(∑ xᵢ^k) = 0</li><li>Keunggulan reduksi 2D → 1D untuk pencarian akar</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>λ̂(k) = [(1/n) ∑ᵢ₌₁ⁿ xᵢ^k]^{1/k}, dan k̂ memenuhi 1/k + (1/n)∑ ln xᵢ − (∑ xᵢ^k ln xᵢ)/(∑ xᵢ^k) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan semua xᵢ &gt; 0; (2) periksa kasus khusus k = 1 (harus kembali ke Eksponensial λ̂ = x̄!); (3) selesaikan persamaan 1D untuk k̂ memakai bisection atau Newton-Raphson; (4) hitung λ̂ = [(1/n)∑ xᵢ^{k̂}]^{1/k̂}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data umur lampu (jam) (100, 150, 200), jika dicoba k = 1 (Eksponensial), λ̂(1) = 450/3 = 150 jam. Nilai ruas kiri profil di k = 1: 1 + (ln 100 + ln 150 + ln 200)/3 − (100 ln 100 + 150 ln 150 + 200 ln 200)/450 ≈ 1 + 4,9714 − 5,0484 = +0,9230 &gt; 0, mengindikasikan k̂ &gt; 1 (laju kegagalan meningkat seiring umur!). Latihan: verifikasi tanda ruas kiri di k = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Weibull tiga parameter (dengan lokasi t₀) dan sensor kanan dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Casella &amp; Berger (2002, Bab 7.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pencarian grid dua dimensi penuh untuk (k, λ) tanpa memanfaatkan eliminasi eksak λ̂(k).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sifat Invariansi Maksimum Likelihood (Teorema Zehna)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan salah satu sifat paling elegan dari MLE: kemampuan menurunkan MLE untuk transformasi τ(θ) secara langsung dari θ̂_MLE tanpa perlu mereparameterisasi ulang likelihood.</p>
  <details>
  <summary><h3>A. Pernyataan teorema invariansi MLE untuk τ satu-ke-satu</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kasus injektif secara langsung lewat reparameterisasi sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa bila τ bersifat bijektif dan θ̂ adalah MLE bagi θ, maka τ(θ̂) adalah MLE bagi η = τ(θ).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Reparameterisasi η = τ(θ) ⇔ θ = τ⁻¹(η)</li><li>Likelihood terparameterisasi ulang L*(η; x) = L(τ⁻¹(η); x)</li><li>Ekuivalensi titik maksimum global η̂ = τ(θ̂)</li><li>Contoh langsung: σ̂ = √σ̂² pada Normal</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika τ : Θ → Λ bijektif dan θ̂_MLE = arg max_{θ ∈ Θ} L(θ; x), maka η̂_MLE = τ(θ̂_MLE) = arg max_{η ∈ Λ} L(τ⁻¹(η); x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) pastikan θ̂ adalah MLE sah bagi θ; (2) periksa fungsi target τ(θ) dan domainnya; (3) substitusikan langsung θ̂ ke τ(θ); (4) tulis kesimpulan η̂_MLE = τ(θ̂_MLE).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Normal, MLE bagi σ² adalah σ̂² = s_n². Karena τ(v) = √v bijektif pada (0, ∞), maka MLE bagi simpangan baku σ adalah σ̂ = √s_n² tanpa perlu menurunkan ulang terhadap σ. Demikian pula untuk Eksponensial, karena β = 1/λ bijektif, β̂_MLE = 1/λ̂_MLE = x̄. Latihan: buktikan bahwa MLE bagi presisi τ = 1/σ² pada Normal adalah n/∑(xᵢ − x̄)².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas invariansi di bawah transformasi data X ↦ g(X) (kecuali transformasi bijektif yang hanya mengalikan Jacobian bebas θ).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Teorema 7.2.10) dan Wasserman (2004, Teorema 9.14).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira invariansi MLE otomatis menyiratkan ketakberpihakan (mis. E[√S_n²] ≠ σ walau √S_n² adalah MLE bagi σ).</p>
  </details>
  <details>
  <summary><h3>B. Likelihood terinduksi (profile) untuk fungsi τ banyak-ke-satu</h3></summary>
  <p><strong>Catatan:</strong> Memperluas teorema ke fungsi non-injektif seperti peluang ekor atau fungsi kuadratik θ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami definisi likelihood terinduksi Zehna (1966) dan menerapkan invariansi pada τ banyak-ke-satu.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi likelihood terinduksi L*(η; x) = sup_{θ : τ(θ) = η} L(θ; x)</li><li>Mengapa supremum di atas seluruh θ tetap dicapai pada θ = θ̂</li><li>Kasus banyak-ke-satu klasik: η = p(1 − p) pada Bernoulli</li><li>Implikasi praktis untuk parameter fungsional kompleks</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi τ : Θ → Λ sembarang, L*(η; x) = sup_{{θ ∈ Θ : τ(θ) = η}} L(θ; x). Diperoleh η̂_MLE = τ(θ̂_MLE) karena L*(τ(θ̂)) ≥ L(θ̂) ≥ L(θ) untuk semua θ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian ringkas: (1) definisikan serat A_η = {θ ∈ Θ : τ(θ) = η}; (2) tunjukkan L*(η) ≤ sup_{θ ∈ Θ} L(θ) = L(θ̂) untuk semua η; (3) perhatikan bahwa θ̂ ∈ A_{τ(θ̂)} sehingga L*(τ(θ̂)) = L(θ̂); (4) simpulkan τ(θ̂) memaksimalkan L*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bernoulli(p), varians populasi adalah τ(p) = p(1 − p) yang bersifat dua-ke-satu (p dan 1−p memberi varians sama). Berdasarkan teorema Zehna, MLE bagi varians Bernoulli adalah τ̂ = p̂(1 − p̂). Untuk p̂ = 0,30, MLE varians ialah 0,30 × 0,70 = 0,21. Latihan: gunakan argumen yang sama untuk mencari MLE dari |μ| pada Normal(μ, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inferensi selang kepercayaan dari profile likelihood L*(η) (Buku 12–13).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Teorema 7.2.10 &amp; Zehna 1966).</p>
  <h4>Kesalahan umum</h4>
  <p>Membatasi teorema invariansi hanya untuk fungsi monoton atau satu-ke-satu saja.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi invariansi: odds, log-odds, dan peluang ekor</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teorema invariansi pada parameter turunan yang paling sering dipakai dalam praktik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung MLE untuk odds, log-odds, peluang survival P(X &gt; c), dan kuantil populasi.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Odds Bernoulli ω = p/(1−p) dan logit(p) = ln[p/(1−p)]</li><li>Peluang ekor Eksponensial P(X &gt; c) = e^{−λc}</li><li>Peluang ekor Normal P(X &gt; c) = 1 − Φ((c − μ)/σ)</li><li>Kuantil ke-q Normal x_q = μ + z_q σ</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Exp(λ): P̂_MLE(X &gt; c) = exp(−λ̂c). Normal(μ, σ²): x̂_{q,MLE} = x̄ + z_q s_n. Bernoulli(p): ω̂_MLE = p̂/(1 − p̂) (untuk p̂ &lt; 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung seluruh MLE parameter dasar; (2) tuliskan target turunan sebagai fungsi eksak τ(θ); (3) substitusikan MLE dasar langsung ke rumus τ(θ); (4) cantumkan satuan dan syarat domain (mis. p̂ ≠ 0, 1 untuk logit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Umur pompa mengikuti Exp(λ) dengan x̄ = 100 jam (λ̂ = 0,01/jam). Peluang bertahan melampaui c = 150 jam ialah τ̂ = exp(−0,01 × 150) = e^{−1,5} ≈ 0,2231 (22,3%). Latihan: untuk data Normal dengan μ̂ = 50 dan σ̂ = 4, hitung MLE bagi peluang P(X &gt; 56) dan kuantil ke-90 (z_{0,90} ≈ 1,2816).</p>
  <h4>Batas Cakupan</h4>
  <p>Galat baku (delta method) untuk transformasi tersebut dibahas pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9.3) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan P̂(X &gt; c) menggunakan data empiris proporsi langsung tanpa sadar bahwa itu penduga nonparametrik, bukan MLE parametrik model.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan penting: invariansi MLE vs non-invariansi pada fungsi harapan</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah tafsir klasik bahwa semua sifat MLE ikut berpindah di bawah transformasi nonlinear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sifat invariansi titik maksimum MLE dari ketidaksamaan E[τ(θ̂)] ≠ τ(E[θ̂]).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Invariansi MLE berlaku pada level fungsi objektif arg max</li><li>Tidak berlaku pada level ekspektasi: Jensen memisahkan E[τ(θ̂)] dan τ(E[θ̂])</li><li>Ilustrasi pada σ̂² vs σ̂ dan p̂ vs p̂/(1−p̂)</li><li>Menjaga ekspektasi akurat terhadap fungsi nonlinear</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>τ(θ̂_MLE) = (τ(θ))_MLE selalu benar, sedangkan E[τ(θ̂_MLE)] = τ(θ) umumnya salah kecuali τ fungsi afin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan konseptual: (1) pisahkan pertanyaan 'apa rumus MLE bagi τ(θ)?' (gunakan Zehna!) dari 'apakah τ(θ̂) tak berbias?' (bukan domain invariansi!); (2) untuk klaim bias/MSE rujuk Buku 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model Eksponensial dengan n = 3 dan β = 1, β̂ = X̄ tak berbias untuk mean (E[X̄] = 1). Melalui invariansi, λ̂ = 1/X̄ adalah MLE bagi laju λ. Namun karena f(t) = 1/t cembung ketat, E[1/X̄] &gt; 1/E[X̄] = 1 (tepatnya E[λ̂] = n/(n−1) = 1,5!). Latihan: buktikan via ketidaksamaan Jensen bahwa E[p̂(1 − p̂)] &lt; p(1 − p) untuk n ≥ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi bias transformasi nonlinear dibahas mendalam di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2–7.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa karena MLE bersifat invarian, maka transformasi MLE juga bebas dari bias.</p>
  </details>
  <details>
  <summary><h3>E. Kontras invariansi pada MoM versus MLE</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan apakah rumus metode momen juga tetap konsisten di bawah reparameterisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menunjukkan kapan MoM identik di bawah reparameterisasi dan kapan dapat menghasilkan ambiguitas.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Untuk parameterisasi satu-ke-satu murni (mis. β = 1/λ pada Exp), MoM ikut konsisten</li><li>Untuk pilihan fungsi momen berbeda (momen mentah vs momen log pada Log-Normal), MoM menghasilkan angka berbeda!</li><li>MLE tetap unik dan bebas pilihan momen</li><li>Keuntungan teoretis MLE dalam pemodelan parametrik</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada MoM, mengganti persamaan E[X] = μ dengan E[g(X)] = γ dapat menghasilkan dua penduga berbeda untuk parameter yang sama; pada MLE, L(θ) tetap satu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbandingan: (1) uji apakah reparameterisasi hanya mengganti simbol θ ↦ η = τ(θ) (keduanya konsisten); (2) uji apakah formulasi juga mengganti momen X ↦ g(X) (hanya MLE yang kebal terhadap pilihan itu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Log-Normal, MoM momen mentah memakai (x̄, m₂) sedangkan MoM momen log memakai (ȳ, m_{2,log}) — keduanya memberi angka berbeda untuk (μ, σ²). Sebaliknya, MLE hanya mempunyai satu jawaban eksak (ȳ, m_{2,log}) baik diturunkan pada skala X maupun skala ln X. Latihan: cek apakah MoM untuk Pareto(1, α) via E[X] sama dengan MoM via E[ln X].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan efisiensi asimtotik lengkap (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.4–8.5) dan Wasserman (2004, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap metode momen sama sekali tidak berubah saat mengganti jenis momen yang disamakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kasus Batas, Non-Reguler, dan Kemungkinan Tanpa Turunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membongkar kasus di mana aturan kalkulus standar U(θ) = 0 gagal atau menyesatkan: dukungan yang bergantung pada parameter, puncak ganda (multimodal), titik batas, serta ketiadaan MLE.</p>
  <details>
  <summary><h3>A. Dukungan bergantung parameter: Uniform(0, θ) dan Exp bergeser</h3></summary>
  <p><strong>Catatan:</strong> Menangani kelas model non-reguler yang melanggar syarat keterdiferensialan batas dukungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan MLE θ̂ = X_(n) untuk Uniform(0, θ) dan (μ̂, β̂) untuk Eksponensial bergeser.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Uniform(0, θ): L(θ) = θ^{−n} · 𝟙(θ ≥ x_(n)) ⇒ θ̂_MLE = X_(n)</li><li>Eksponensial bergeser f(x | μ, β) = (1/β)e^{−(x−μ)/β}𝟙(x ≥ μ) ⇒ μ̂ = X_(1), β̂ = X̄ − X_(1)</li><li>Pareto(x_m, α) dengan dua parameter tak diketahui ⇒ x̂_m = X_(1)</li><li>Mengapa syarat regularitas Cramér–Rao dilanggar di model ini</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uniform(0, θ): θ̂_MLE = X_(n). Shifted Exp(μ, β): μ̂_MLE = X_(1) dan β̂_MLE = (1/n) ∑ᵢ₌₁ⁿ (Xᵢ − X_(1)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) periksa apakah batas bawah/atas dukungan x memuat parameter θ; (2) tuliskan indikator 𝟙(·) secara eksplisit dalam L(θ); (3) tentukan daerah layak θ dari x_(1) dan x_(n); (4) optimalkan bagian mulus L(θ) di batas daerah layak tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima waktu tunggu (detik) mengikuti Eksponensial bergeser f(x | μ, β): (12, 18, 15, 25, 20). Nilai minimum x_(1) = 12 detik, rata-rata x̄ = 18 detik. Maka μ̂_MLE = 12,0 detik dan β̂_MLE = 18,0 − 12,0 = 6,0 detik. Latihan: turunkan (x̂_m, α̂) secara simultan untuk Pareto dua parameter tak diketahui.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian laju konvergensi super-cepat O(1/n) dibanding O(1/√n) dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Contoh 7.2.8 &amp; Bab 7.3) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan indikator 𝟙(x_(n) ≤ θ) sehingga salah menyimpulkan θ̂ = 0 dari turunan d(θ^{−n})/dθ = −nθ^{−n−1} &lt; 0.</p>
  </details>
  <details>
  <summary><h3>B. Likelihood multimodal: kasus Cauchy lokasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu akar persamaan skor U(θ) = 0 bisa berupa minimum lokal di antara dua puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami bagaimana Cauchy(θ, 1) menghasilkan banyak akar real pada U(θ) = 0 dan cara mencari maksimum global.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Log-likelihood Cauchy: ℓ(θ) = −n ln π − ∑ ln(1 + (xᵢ − θ)²)</li><li>Persamaan skor: U(θ) = ∑ 2(xᵢ − θ)/[1 + (xᵢ − θ)²] = 0</li><li>Munculnya banyak akar real (dapat hingga 2n − 1 akar!)</li><li>Perlunya evaluasi seluruh puncak dengan tebakan awal jamak atau grid</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Cauchy(θ, 1): U(θ) = 2 ∑ᵢ₌₁ⁿ (xᵢ − θ) / [1 + (xᵢ − θ)²] = 0. Titik kritis bisa merupakan puncak lokal maupun lembah lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencarian aman: (1) plot atau evaluasi ℓ(θ) pada grid kasar yang mencakup [x_(1), x_(n)]; (2) jalankan Newton-Raphson dari beberapa titik awal berbeda (termasuk median sampel x̃); (3) pilih kandidat dengan nilai ℓ(θ) terbesar mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua pengamatan Cauchy yang berjauhan x = (−5, 5) memiliki tiga titik kritis: θ = −√24 ≈ −4,899 (puncak lokal!), θ = 0 (lembah lokal!), dan θ = +√24 ≈ +4,899 (puncak lokal identik!). Jika Newton-Raphson dimulai di θ₀ = 0, ia berhenti tepat di minimum lokal! Latihan: verifikasi nilai ℓ(0) vs ℓ(±√24) untuk x = (−5, 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema keunikan asimtotik akar skor konsisten (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan Newton-Raphson satu kali dari x̄ dan langsung menerima akar pertama sebagai maksimum global.</p>
  </details>
  <details>
  <summary><h3>C. Solusi di batas ruang parameter (corner solutions)</h3></summary>
  <p><strong>Catatan:</strong> Menangani situasi ketika puncak analitik jatuh di luar Θ sehingga MLE wajib ditarik ke batas ruang parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyelesaikan optimisasi terkendala Θ sederhana ketika akar tak terkendala melanggar domain.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Contoh Normal(μ, 1) dengan ruang parameter dibatasi μ ≥ 0 (θ̂ = max(0, X̄))</li><li>Contoh Binomial dengan x = 0 atau x = n</li><li>Contoh model selisih parameter dengan kendala θ₁ ≤ θ₂</li><li>Ciri-ciri: U(θ̂) ≠ 0 di titik batas namun MLE tetap sah!</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ~ Normal(μ, 1) dengan Θ = [0, ∞), maka μ̂_MLE = max(0, X̄) = X̄ · 𝟙(X̄ ≥ 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cari akar tak terkendala θ*; (2) jika θ* ∈ Θ dan ℓ cekung, terima θ̂ = θ*; (3) jika θ* ∉ Θ, periksa monotonisitas ℓ menuju batas terdekat Θ dan tetapkan titik batas sebagai θ̂_MLE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lima pengamatan konsentrasi pengotor (harus ≥ 0) dimodelkan Normal(μ, 1) dengan μ ≥ 0, memberi x̄ = −0,35. Karena fungsi ℓ(μ) turun ketat untuk μ &gt; −0,35, nilai tertinggi pada Θ = [0, ∞) tercapai tepat di batas μ̂_MLE = 0,0. Latihan: tentukan θ̂_MLE jika ruang parameter Poisson dibatasi ke λ ∈ [1, 5] dan x̄ = 0,6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji hipotesis rasio likelihood pada batas ruang parameter (distribusi campuran χ̄²).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap solusi di luar domain (mis. μ̂ = −0,35 padahal disyaratkan μ ≥ 0) sebagai MLE yang sah.</p>
  </details>
  <details>
  <summary><h3>D. Ketiadaan MLE dan masalah pemisahan sempurna</h3></summary>
  <p><strong>Catatan:</strong> Memberi contoh tegas ketika arg max L(θ) benar-benar tidak ada dalam ruang parameter terbuka Θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala likelihood yang terus naik tanpa batas saat parameter menuju ±∞ atau 0.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Contoh Hipergeometrik dengan k = 0 bertanda tertangkap (L(N) naik terus saat N → ∞)</li><li>Contoh regresi logistik terpisah sempurna (β̂ → ±∞)</li><li>Contoh model campuran Normal (singularitas varians σ₁ → 0 di satu titik data!)</li><li>Solusi praktis: pembatasan ruang parameter, regularisasi, atau desain ulang</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MLE tidak ada bila supremum sup_{θ ∈ Θ} L(θ; x) tidak pernah dicapai oleh satu pun θ ∈ Θ (mis. dicapai pada limit θ → ∞ atau σ → 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur diagnostik: (1) amati apakah iterasi numerik mengirim θ → ±∞ atau σ → 0⁺ sambil ℓ(θ) terus membesar; (2) periksa kemungkinan data terpisah sempurna atau k = 0; (3) laporkan bahwa MLE murni tak ada dan sarankan model alternatif atau regularisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi tangkap-tangkap ulang (M = 40, n = 30), tidak satu pun ikan bertanda tertangkap kembali (k = 0). Rasio L(N)/L(N−1) = [(N−40)(N−30)]/[N(N−70)] selalu &gt; 1 untuk semua N &gt; 70! Artinya likelihood terus membesar menuju N → ∞ sehingga MLE hingga tidak ada. Latihan: tunjukkan mengapa L(σ₁) → ∞ saat σ₁ → 0 pada campuran Normal 0,5 N(x₁, σ₁²) + 0,5 N(μ₂, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi penalized likelihood (Firth/Ridge) secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan solver numerik berhenti pada iterasi ke-100 lalu melaporkan angka raksasa seperti N̂ = 999.999 sebagai MLE sah.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan daftar periksa diagnostik model non-reguler</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua jebakan Bab 14 dalam satu panduan verifikasi sebelum melaporkan MLE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengaudit sembarang soal MLE dalam 4 langkah untuk memastikan tidak terjebak asumsi regularitas palsu.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Cek 1: Apakah dukungan bergantung pada parameter?</li><li>Cek 2: Apakah fungsi ℓ(θ) terdiferensialkan di seluruh Θ?</li><li>Cek 3: Apakah fungsi ℓ(θ) cekung atau berpotensi multimodal?</li><li>Cek 4: Apakah batas Θ tertutup/terbuka dan mungkinkah supremum tak tercapai?</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat pertanyaan gerbang: (1) ∂(support)/∂θ ≠ 0; (2) sudut |·| atau N ∈ ℤ; (3) ℓ″ berubah tanda; (4) θ̂_tak_terkendala ∉ Θ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat cek berurutan sebelum menulis U(θ) = 0; bila salah satu terpicu, segera pakai metode khusus (indikator statistik orde, rasio diskrit, grid jamak, atau evaluasi batas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan cepat pada empat distribusi sekaligus: Uniform(0, θ) gagal Cek 1; Laplace(μ, 1) gagal Cek 2; Cauchy(θ, 1) gagal Cek 3; Hipergeometrik k = 0 gagal Cek 4. Latihan: klasifikasikan model Normal(μ, σ²) dengan kendala σ ≥ 1 ke dalam keempat cek tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan teori asimtotik non-reguler (Le Cam).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2 &amp; 10.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai U(θ) = 0 sebagai kebiasaan otomatis pada setiap distribusi tanpa memeriksa keempat syarat awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perbandingan Sistematis Metode Momen dan Maksimum Likelihood</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara berdampingan rumus, domain, kemudahan hitung, dan perilaku kedua metode utama — termasuk pemakaian MoM sebagai tebakan awal (warm start) bagi optimisasi numerik MLE.</p>
  <details>
  <summary><h3>A. Tabel perbandingan MoM vs MLE pada tujuh distribusi standar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta ringkas kapan rumus MoM dan MLE identik serta kapan keduanya berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyebutkan rumus MoM dan MLE secara berdampingan untuk Bernoulli, Poisson, Eksponensial, Normal, Gamma, Beta, dan Uniform(0, θ).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Kelompok identik: Bernoulli (x̄), Poisson (x̄), Eksponensial (1/x̄), Normal (x̄, s_n²), Log-Normal (momen log)</li><li>Kelompok berbeda bentuk tertutup: Uniform(0, θ) (2x̄ vs x_(n)), Uniform(a, b)</li><li>Kelompok berbeda analitik vs numerik: Gamma, Beta, Weibull, Pareto (α ≤ 1)</li><li>Ringkasan dukungan domain masing-masing rumus</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identik: Bernoulli (p̂ = X̄), Poisson (λ̂ = X̄), Exp(λ̂ = 1/X̄), Normal (X̄, S_n²). Berbeda: Uniform(0, θ) (2X̄ vs X_(n)); Uniform(a, b) (X̄ ± √(3S_n²) vs (X_(1), X_(n))); Gamma (tertutup vs digamma).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pemeriksaan 2 langkah saat membandingkan model baru: (1) turunkan MoM dan MLE secara terpisah; (2) periksa apakah kedua sistem persamaan menghasilkan statistik ringkas yang identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel Uniform(0, θ) = (1, 3, 2, 10), x̄ = 4,0 sehingga θ̂_MoM = 8,0 (tidak valid karena 10 &gt; 8,0), sedangkan θ̂_MLE = 10,0 selalu valid terhadap seluruh data. Latihan: susun tabel dua kolom (MoM vs MLE) lengkap dengan syarat parameter untuk Geometrik, Rayleigh, dan Pareto.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan efisiensi asimtotik (batas Cramér–Rao, MSE) dibahas formal di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2) dan Rice (2007, Bab 8.4–8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan rumus antara MoM dan MLE berarti salah satu derivasi pasti keliru.</p>
  </details>
  <details>
  <summary><h3>B. Kapan MoM dan MLE menghasilkan penduga yang persis identik</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri aljabar distribusi yang menyamakan persamaan momen dan persamaan skor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami bahwa pada keluarga eksponensial kanonik tertentu (parameterisasi rata-rata), U(θ) = 0 tepat sama dengan m = μ(θ).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Struktur f(x | η) = h(x) exp(ηᵀ T(x) − A(η))</li><li>Turunan log-likelihood: ∇ℓ(η) = ∑ T(xᵢ) − n ∇A(η) = 0</li><li>Fakta ∇A(η) = E_η[T(X)] ⇒ (1/n)∑ T(xᵢ) = E_η[T(X)]</li><li>Kasus konkret: Bernoulli, Poisson, Eksponensial, Normal</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada keluarga eksponensial penuh reguler, U(η) = 0 ⇔ (1/n) ∑ᵢ₌₁ⁿ T(xᵢ) = E_η[T(X)]. Bila T(x) adalah momen (x, x²), maka MLE dan MoM identik!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi: (1) tulis ln f(x | θ) dan cari suku interaksi θ·T(x); (2) bila T(x) berupa pangkat X (seperti X pada Poisson atau (X, X²) pada Normal), persamaan skor otomatis menyamakan momen sampel dengan momen teoritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Gamma(α, β), statistik kanoniknya adalah (X, ln X), bukan (X, X²). Itulah sebabnya MLE Gamma menyamakan rata-rata X dan rata-rata ln X (berbeda dari MoM yang memakai X dan X²!). Latihan: identifikasi statistik kanonik T(x) pada distribusi Rayleigh dan cek mengapa MoM berbeda dengan MLE.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Lehmann–Scheffé atau kelengkapan keluarga eksponensial (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 3.4 &amp; 7.2) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeneralisasi kesamaan MoM = MLE pada Normal ke semua distribusi kontinu termasuk Gamma dan Beta.</p>
  </details>
  <details>
  <summary><h3>C. Pertukaran kemudahan hitung versus pemanfaatan informasi data</h3></summary>
  <p><strong>Catatan:</strong> Menimbang secara praktis kelebihan kecepatan MoM terhadap kedalaman pemanfaatan distribusi oleh MLE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memilih secara beralasan antara MoM dan MLE dalam skenario komputasi terbatas maupun sampel kecil.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Kelebihan MoM: solusi bentuk tertutup cepat, hanya butuh momen rendah</li><li>Kelemahan MoM: dapat melanggar batas dukungan atau mengabaikan ekor/bentuk</li><li>Kelebihan MLE: konsisten dengan seluruh bentuk PDF/PMF, invarian, siap uji rasio likelihood</li><li>Kelemahan MLE: sering butuh iterasi numerik dan sensitif salah spesifikasi model</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan pemilihan menggabungkan tiga kriteria: (1) validitas domain Θ; (2) ketersediaan bentuk tertutup vs biaya numerik; (3) sensitivitas terhadap salah spesifikasi ekor distribusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan: (1) bila solusi tertutup identik (Poisson, Normal, Exp), pakai langsung; (2) bila berbeda dan bentuk PDF diyakini kuat (Gamma, Weibull), utamakan MLE; (3) bila perlu kalkulasi cepat atau nilai awal numerik, hitung MoM terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seorang insinyur keandalan memiliki 500 catatan umur bearing (jam) dan ingin memasang model Weibull. Karena tidak punya akses langsung ke solver numerik saat rapat lapangan, ia menggunakan pendekatan momen kasar sebagai perkiraan awal, lalu menyelesaikan MLE profil di laptop sesudahnya. Latihan: berikan dua situasi di mana MoM lebih praktis daripada MLE.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan perbandingan MSE simulasi Monte Carlo penuh (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9.2–9.3) dan Rice (2007, Bab 8.4–8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap MLE selalu unggul bahkan ketika keluarga distribusi yang diasumsikan salah total.</p>
  </details>
  <details>
  <summary><h3>D. Strategi dua tahap: MoM sebagai nilai awal (warm start) MLE</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan kelemahan aljabar MLE sebagai kekuatan kolaborasi antara kedua metode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai (α̂_MoM, β̂_MoM) sebagai titik awal iterasi θ⁽⁰⁾ bagi Newton-Raphson pada Gamma, Beta, dan Weibull.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Mengapa tebakan awal buruk dapat menyebabkan divergensi Newton-Raphson</li><li>Contoh konkret θ⁽⁰⁾ = α̂_MoM pada Gamma(α, β)</li><li>Contoh konkret (α₀, β₀) = MoM pada Beta(α, β)</li><li>Kasus di mana MoM bukan tebakan awal yang baik (Cauchy → pakai median!)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema dua tahap: Tahap 1 hitung θ⁽⁰⁾ = θ̂_MoM (selama momen ada dan θ⁽⁰⁾ ∈ Θ); Tahap 2 jalankan iterasi θ⁽ᵗ⁺¹⁾ = θ⁽ᵗ⁾ − [H(θ⁽ᵗ⁾)]⁻¹ U(θ⁽ᵗ⁾) hingga konvergen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah eksekusi: (1) hitung θ̂_MoM; (2) verifikasi bahwa θ̂_MoM berada di interior Θ; (3) jika tidak valid (mis. α̂_MoM ≤ 0), ganti dengan fallback aman (mis. kuantil atau aproksimasi asimtotik 1/(2D)); (4) jalankan iterasi MLE hingga |U(θ)| &lt; tol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada studi kasus konsumsi air (Bab 21), Gamma MoM memberi α₀ = 51,2376. Saat dimasukkan ke Newton-Raphson MLE, hanya dalam 2 iterasi ia langsung konvergen ke α̂_MLE = 53,6666 (selisih sisa |f(α)| &lt; 10⁻⁶!). Latihan: jelaskan mengapa untuk Cauchy kita memakai median sampel sebagai θ⁽⁰⁾, bukan MoM.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail penurunan rumus iterasi Newton-Raphson dan Fisher Scoring ada di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Hogg et al. (2019, Bab 6.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai iterasi Newton-Raphson Gamma dari tebakan sembarang seperti α⁽⁰⁾ = 0,01 atau α⁽⁰⁾ = −1.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan kesesuaian asumsi dan risiko salah spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan pembaca bahwa baik MoM maupun MLE mengandaikan keluarga distribusi yang masuk akal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan bagaimana perbedaan mencolok antara θ̂_MoM dan θ̂_MLE menjadi sinyal diagnostik salah model.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Uji kewajaran silang: membandingkan θ̂_MoM dan θ̂_MLE pada satu dataset</li><li>Sinyal bahaya: selisih besar mengindikasikan ekor berat, pencilan, atau multimodalitas</li><li>Peran pemeriksaan visual (histogram/QQ-plot) sebelum mempercayai taksiran tunggal</li><li>Catatan etika pelaporan: tampilkan asumsi distribusi</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih besar |θ̂_MoM − θ̂_MLE| relatif terhadap skala data adalah peringatan dini bahwa data mungkin menyimpang dari model f(x | θ) yang diasumsikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit pascaestimasi: (1) bandingkan MoM dan MLE; (2) jika keduanya meleset jauh (mis. α̂_MoM = 3 vs α̂_MLE = 18), periksa keberadaan pencilan ekstrem atau nilai nol berlebih; (3) uji kandidat distribusi alternatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data waktu layanan (menit), jika Gamma MoM memberi α̂ = 1,2 tetapi MLE memberi α̂ = 8,5, curigai adanya satu dua catatan error (mis. lupa menutup tiket hingga 500 menit) yang menggelembungkan varians m₂ sehingga menekan α̂_MoM = x̄²/m₂. Latihan: sebutkan dampak satu pencilan besar terhadap perbandingan MoM vs MLE pada Uniform(0, θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji kebaikan suai formal Kolmogorov–Smirnov atau chi-kuadrat.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan rumus hitung ketika MoM dan MLE berbeda jauh, tanpa memeriksa kemungkinan pencilan di data mentah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Metode Numerik untuk Maksimum Likelihood tanpa Bentuk Tertutup</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan algoritma optimisasi numerik utama untuk menyelesaikan persamaan skor tak-linear — Newton-Raphson, Fisher Scoring, dan pencarian interval satu dimensi (bisection) — lengkap dengan kriteria konvergensi.</p>
  <details>
  <summary><h3>A. Mengapa banyak persamaan skor tidak punya solusi aljabar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan akar kemunculan fungsi khusus (digamma, trigonometri, rasional tinggi) dalam skor MLE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan suatu sistem U(θ) = 0 memerlukan solver numerik alih-alih manipulasi aljabar.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Contoh Gamma &amp; Beta: memuat fungsi transendental ψ(α) = Γ′(α)/Γ(α)</li><li>Contoh Weibull: memuat suku campuran xᵢ^k ln xᵢ di dalam penjumlahan</li><li>Contoh Cauchy: persamaan polinomial berderajat hingga 2n − 1</li><li>Transisi dari analitik ke iterasi terkendali</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model non-tertutup memenuhi sifat U(θ) = 0 tidak dapat dibalik secara aljabar elementer menjadi θ = h(x₁, …, xₙ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) coba eliminasi salah satu parameter secara analitik terlebih dahulu (profile reduction 2D → 1D); (2) pastikan persamaan 1D/dD tersisa benar-benar tak-elementer; (3) pilih algoritma numerik sesuai keterdiferensialan dan dimensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Gamma(α, β), aljabar berhasil mengeliminasi β menjadi β̂ = x̄/α sehingga hanya tersisa satu persamaan 1D: ln α − ψ(α) = D. Reduksi ini jauh lebih stabil daripada menyelesaikan sistem 2D penuh. Latihan: identifikasi parameter yang dapat dieliminasi secara eksak pada Weibull(k, λ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas EM algorithm (Expectation-Maximization) untuk variabel laten kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Hogg et al. (2019, Bab 6.4) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memaksakan solusi aljabar kasar dengan aproksimasi deret yang dipotong tanpa mengecek galat sisanya.</p>
  </details>
  <details>
  <summary><h3>B. Metode Newton-Raphson satu dan banyak dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus iterasi Newton-Raphson dari deret Taylor orde pertama fungsi skor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan dan menjalankan 2–3 iterasi manual Newton-Raphson untuk memaksimalkan ℓ(θ).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Ekspansi Taylor: U(θ̂) ≈ U(θ⁽ᵗ⁾) + ℓ″(θ⁽ᵗ⁾)(θ̂ − θ⁽ᵗ⁾) = 0</li><li>Rumus 1D: θ⁽ᵗ⁺¹⁾ = θ⁽ᵗ⁾ − U(θ⁽ᵗ⁾)/ℓ″(θ⁽ᵗ⁾)</li><li>Rumus dD: θ⁽ᵗ⁺¹⁾ = θ⁽ᵗ⁾ − [H(θ⁽ᵗ⁾)]⁻¹ U(θ⁽ᵗ⁾)</li><li>Laju konvergensi kuadratik di sekitar puncak cekung</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>1D: θ⁽ᵗ⁺¹⁾ = θ⁽ᵗ⁾ − ℓ′(θ⁽ᵗ⁾)/ℓ″(θ⁽ᵗ⁾). dD: θ⁽ᵗ⁺¹⁾ = θ⁽ᵗ⁾ − [H(θ⁽ᵗ⁾)]⁻¹ ∇ℓ(θ⁽ᵗ⁾).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah eksekusi: (1) pilih θ⁽⁰⁾ yang layak di Θ; (2) hitung U(θ⁽ᵗ⁾) dan ℓ″(θ⁽ᵗ⁾); (3) perbarui θ⁽ᵗ⁺¹⁾; (4) jika langkah meloncat keluar domain (mis. α ≤ 0), lakukan backtracking (setengah langkah) sampai θ⁽ᵗ⁺¹⁾ ∈ Θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika U(θ) = f(θ) = 0 sedang dicari pada θ⁽⁰⁾ = 5,0 dengan f(5,0) = 0,003320 dan f′(5,0) = −0,021323, maka pembaruan pertama adalah θ⁽¹⁾ = 5,0 − (0,003320)/(−0,021323) = 5,1557. Latihan: jalankan satu langkah berikutnya jika diketahui f(5,1557) ≈ 0,000105.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal konvergensi kuadratik Banach/Kantorovich berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Hogg et al. (2019, Bab 6.4) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada rumus θ⁽ᵗ⁾ − U/ℓ″ sehingga iterasi bergerak menjauh dari puncak!</p>
  </details>
  <details>
  <summary><h3>C. Metode Fisher Scoring dan kestabilan kelengkungan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan varian Newton-Raphson yang mengganti turunan kedua teramati −ℓ″ dengan ekspektasinya I(θ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pemakaian J(θ) = −ℓ″(θ) (Newton-Raphson) dari I(θ) = E[−ℓ″(θ)] (Fisher Scoring).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Definisi informasi Fisher ekspektasi I(θ) = E_θ[−ℓ″(θ)] &gt; 0</li><li>Rumus Fisher Scoring: θ⁽ᵗ⁺¹⁾ = θ⁽ᵗ⁾ + [I(θ⁽ᵗ⁾)]⁻¹ U(θ⁽ᵗ⁾)</li><li>Kelebihan: I(θ) selalu positif definit sehingga arah langkah selalu naik (ascent)</li><li>Kaitan dengan keluarga eksponensial kanonik (keduanya identik!)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>θ⁽ᵗ⁺¹⁾ = θ⁽ᵗ⁾ + U(θ⁽ᵗ⁾) / I(θ⁽ᵗ⁾), dengan I(θ) = −E_θ[ℓ″(θ)] ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbandingan: (1) bila ℓ″(θ) mudah dihitung dan negatif di seluruh Θ, pakai Newton-Raphson; (2) bila ℓ″(θ) bisa berubah tanda (seperti Cauchy) tetapi E[−ℓ″(θ)] sederhana, pakai Fisher Scoring.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Cauchy(θ, 1), turunan kedua teramati ℓ″(θ) dapat menjadi positif di antara dua puncak (mengacaukan Newton-Raphson), sedangkan informasi Fisher ekspektasi konstan positif I(θ) = n/2 untuk semua θ! Maka Fisher Scoring menjadi θ⁽ᵗ⁺¹⁾ = θ⁽ᵗ⁾ + (2/n) U(θ⁽ᵗ⁾). Latihan: verifikasi bahwa E[−ℓ″(θ)] = n/2 untuk Cauchy(θ, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan I(θ) untuk batas Cramér–Rao dibahas penuh di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9) dan Casella &amp; Berger (2002, Bab 7.3).</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda plus pada Fisher Scoring (+ U/I) dengan tanda minus pada Newton-Raphson (− U/ℓ″).</p>
  </details>
  <details>
  <summary><h3>D. Metode Bisection dan pencarian grid profil satu dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan metode pencari akar yang lambat tetapi sangat tangguh dan dijamin konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menerapkan metode bagi-dua (bisection) pada interval [a, b] tempat fungsi skor berubah tanda.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Syarat Teorema Nilai Antara: U(a) &gt; 0 dan U(b) &lt; 0 pada interval kontinu</li><li>Titik tengah m = (a + b)/2 dan pembaruan setengah interval</li><li>Jaminan galat setelah t iterasi: ≤ (b − a)/2ᵗ</li><li>Manfaat untuk fungsi skor miring atau tidak mulus sempurna</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan U(a)·U(b) &lt; 0, ulangi m = (a+b)/2; jika U(m) memiliki tanda sama dengan U(a), set a = m, selainnya set b = m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) cari bracket [a, b] di mana U(a) &gt; 0 dan U(b) &lt; 0; (2) hitung titik tengah m; (3) persempit interval menjadi separuh; (4) hentikan saat (b − a)/2 &lt; tol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Weibull (Bab 12F), kita menemukan ruas kiri di k = 1 bernilai +0,9109 (&gt; 0). Jika di k = 4 bernilai negatif, maka bracket [1, 4] menjamin adanya akar k̂ ∈ (1, 4). Dalam 10 iterasi bisection, lebar interval menyusut menjadi 3/2¹⁰ ≈ 0,00293. Latihan: tentukan berapa iterasi bisection minimum agar galat ≤ 0,001 dari interval awal [1, 5].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimisasi Brent atau golden-section search secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan bisection pada interval [a, b] yang keduanya bertanda sama (U(a)·U(b) &gt; 0).</p>
  </details>
  <details>
  <summary><h3>E. Kriteria konvergensi, divergensi, dan verifikasi hasil solver</h3></summary>
  <p><strong>Catatan:</strong> Menjamin output numerik benar-benar mencapai puncak likelihood yang sah dan bukan henti prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan tiga syarat henti standar dan memverifikasi tanda kelengkungan di solusi akhir.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Tiga kriteria henti: perubahan parameter |θ⁽ᵗ⁺¹⁾ − θ⁽ᵗ⁾|, norma skor |U(θ)|, perubahan |ℓ⁽ᵗ⁺¹⁾ − ℓ⁽ᵗ⁾|</li><li>Bahaya berhenti terlalu cepat pada kurva sangat datar</li><li>Uji pascakonvergensi: periksa ℓ″(θ̂) &lt; 0 (atau Hessian definit negatif)</li><li>Uji ulang dari minimal dua tebakan awal berbeda untuk mewaspadai multimodalitas</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat konvergensi gabungan: |θ⁽ᵗ⁺¹⁾ − θ⁽ᵗ⁾| / (1 + |θ⁽ᵗ⁾|) &lt; ε₁ dan |U(θ⁽ᵗ⁺¹⁾)| &lt; ε₂, ditambah pemeriksaan ℓ″(θ̂) &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit solver: (1) pastikan jumlah iterasi belum mencapai batas maksimum; (2) periksa |U(θ̂)| mendekati 0; (3) pastikan θ̂ ∈ Θ; (4) ulangi dari titik awal berbeda dan verifikasi puncak yang sama tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika solver Newton-Raphson berhenti pada t = 2 dengan θ⁽²⁾ = 5,1557 dan θ⁽³⁾ = 5,1560 (perubahan 0,0003), periksa juga |U(5,1560)| ≈ 0 dan pastikan ℓ″(5,1560) &lt; 0 sebelum melaporkannya sebagai MLE Gamma. Latihan: sebutkan satu kasus di mana |θ⁽ᵗ⁺¹⁾ − θ⁽ᵗ⁾| kecil namun |U(θ)| masih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimisasi stokastik SGD untuk big data (cabang Pembelajaran Mesin).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Hogg et al. (2019, Bab 6.4) dan Wasserman (2004, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai angka akhir perangkat lunak tanpa mengecek bendera konvergensi atau mencoba titik awal alternatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Likelihood pada Data Tersensor, Terpotong, dan Dikelompokkan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan fleksibilitas fungsi likelihood melampaui sampel i.i.d. sempurna: mencakup sensor kanan (studi keandalan), distribusi terpotong, dan data dikelompokkan dalam interval histogram.</p>
  <details>
  <summary><h3>A. Sensor kanan (right censoring) pada model Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan likelihood ketika sebagian objek belum gagal hingga akhir masa pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyusun L(λ) = ∏ f(tᵢ) · ∏ S(c_j) dan menghitung λ̂_MLE = r / T_total.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Perbedaan waktu gagal eksak tᵢ (kontribusi densitas f) vs sensor kanan c_j (kontribusi survival S = P(T &gt; c_j))</li><li>Asumsi mekanisme sensor tak-informatif (independent censoring)</li><li>Model Eksponensial: λ̂_MLE = r / (∑ tᵢ + ∑ c_j)</li><li>Dampak kesalahan bila membuang pengamatan tersensor</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan r kegagalan eksak t₁, …, t_r dan m sensor kanan c₁, …, c_m, L(λ) = ∏ᵢ₌₁ʳ f(tᵢ | λ) · ∏ⱼ₌₁ᵐ S(c_j | λ). Untuk Exp(λ): λ̂_MLE = r / T, di mana T = ∑ tᵢ + ∑ c_j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pisahkan indeks kegagalan (jumlah r) dan indeks sensor (jumlah m); (2) hitung total waktu operasional T = jumlah semua tᵢ dan c_j; (3) bagi r dengan T (bukan r + m dengan T!); (4) jika r = 0, catat sebagai kasus batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji 5 motor listrik menghasilkan 3 kegagalan pada (10, 15, 25) jam dan 2 motor masih hidup saat uji dihentikan pada (30, 40) jam. Total waktu operasional T = 10 + 15 + 25 + 30 + 40 = 120 jam, dengan r = 3. Maka λ̂_MLE = 3/120 = 0,025/jam dan rata-rata umur β̂_MLE = 40,0 jam. Latihan: bandingkan dengan estimasi keliru jika dua data tersensor dibuang begitu saja (50/3 ≈ 16,7 jam — bias sangat besar!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimator nonparametrik Kaplan–Meier atau model regresi Cox.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Wasserman (2004, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang data yang belum gagal atau memperlakukan waktu sensor c_j seolah-olah waktu kegagalan eksak.</p>
  </details>
  <details>
  <summary><h3>B. Sensor interval dan data dikelompokkan dalam histogram</h3></summary>
  <p><strong>Catatan:</strong> Menyusun likelihood multinomial dari data yang hanya tercatat dalam kelas interval [a_j, b_j].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan log-likelihood multinomial berbasis peluang interval p_j(θ) = F(b_j | θ) − F(a_j | θ).</p>
  <h4>Poin bahasan</h4>
  <ul><li>Struktur data: cacahan n_j pengamatan jatuh di kelas interval [a_j, b_j]</li><li>Peluang kelas p_j(θ) = F(b_j | θ) − F(a_j | θ)</li><li>Fungsi log-likelihood: ℓ(θ) = ∑ n_j ln p_j(θ)</li><li>Keterkaitan dengan kehilangan informasi dibanding data mentah</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k interval saling lepas dengan frekuensi n₁, …, n_k (∑ n_j = n): L(θ) ∝ ∏ⱼ₌₁ᵏ [F(b_j | θ) − F(a_j | θ)]^{n_j}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) definisikan batas kelas [a_j, b_j] yang menutup seluruh dukungan (biasanya a₁ = −∞ atau 0 dan b_k = ∞); (2) nyatakan p_j(θ) dalam CDF model; (3) maksimalkan ∑ n_j ln p_j(θ) secara numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data waktu tunggu (menit) dikelompokkan menjadi [0, 5): 12 orang, [5, 10): 8 orang, dan [10, ∞): 5 orang. Pada model Exp(λ), peluangnya berturut-turut 1 − e^{−5λ}, e^{−5λ} − e^{−10λ}, dan e^{−10λ}. Maka ℓ(λ) = 12 ln(1−e^{−5λ}) + 8 ln(e^{−5λ}−e^{−10λ}) + 5(−10λ). Latihan: jelaskan mengapa taksiran nilai titik tengah kelas hanya bersifat aproksimasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi Sheppard untuk varians data terkelompok.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Hogg et al. (2019, Bab 6.1) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh data di dalam interval [0, 5) dapat diganti nilai 2,5 tanpa memengaruhi likelihood eksak.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi terpotong (truncated): kasus Poisson nol-terpotong</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pemotongan (data tidak pernah masuk sampel) dari penyensoran (keberadaan objek diketahui).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan likelihood bersyarat f_trunc(x | θ) = f(x | θ) / P(X ∈ A | θ) untuk model nol-terpotong.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Perbedaan sensor (n tetap diketahui, nilai dipotong) vs pemotongan (nilai X = 0 tak pernah tercatat!)</li><li>Normalisasi ulang PMF/PDF dengan faktor 1 − P(X = 0 | θ)</li><li>Poisson nol-terpotong: P(X = x | X ≥ 1) = [e^{−λ}λ^x/x!] / (1 − e^{−λ})</li><li>Persamaan skor implisit: λ̂/(1 − e^{−λ̂}) = x̄</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Poisson nol-terpotong (𝒳 = {1, 2, …}): ℓ(λ) = (∑ xᵢ) ln λ − nλ − n ln(1 − e^{−λ}) − ∑ ln(xᵢ!). Skor: λ̂ / (1 − e^{−λ̂}) = X̄.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pastikan apakah nilai X = 0 memang tidak teramati (mis. jumlah anggota keluarga yang pernah dirawat); (2) normalisasi PMF dengan membagi (1 − e^{−λ}); (3) selesaikan λ/(1 − e^{−λ}) = x̄ secara numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pencatatan jumlah klaim pada nasabah yang minimal pernah mengajukan 1 klaim, teramati x̄ = 2,0. Jika memakai Poisson biasa, λ̂ = 2,0 (salah karena mengabaikan hilangnya nol!). Dari persamaan nol-terpotong λ/(1 − e^{−λ}) = 2,0, dicoba λ = 1,60: 1,60/(1 − e^{−1,60}) ≈ 1,60/0,7981 ≈ 2,005 (sangat dekat ke λ̂ ≈ 1,594!). Latihan: cek nilai ruas kiri pada λ = 1,59.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model hurdle atau zero-inflated Poisson secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 6–7) dan Wackerly et al. (2008, Bab 9.7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata sampel x̄ langsung untuk data cacahan yang tidak pernah mengizinkan nilai nol.</p>
  </details>
  <details>
  <summary><h3>D. Sensor kiri dan batas deteksi alat ukur (LOD)</h3></summary>
  <p><strong>Catatan:</strong> Menangani pengukuran laboratorium yang menghasilkan catatan 'di bawah batas deteksi (&lt; d)'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan kontribusi likelihood F(d | θ) untuk pengamatan tersensor kiri pada model Normal atau Log-Normal.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Contoh sensor kiri: kadar zat pencemar &lt; 0,5 mg/L</li><li>Kontribusi likelihood data tepat xᵢ adalah f(xᵢ | θ)</li><li>Kontribusi data &lt; d adalah CDF F(d | θ) = P_θ(X ≤ d)</li><li>Mengapa mengganti '&lt; d' dengan 0 atau d/2 menimbulkan bias sistematis</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan r nilai terukur x₁, …, x_r ≥ d dan m nilai tersensor kiri (&lt; d): L(θ) = ∏ᵢ₌₁ʳ f(xᵢ | θ) · [F(d | θ)]^m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) catat nilai batas deteksi alat d dan jumlah data tersensor m; (2) tulis produk densitas untuk data terukur dan pangkat CDF [F(d | θ)]^m untuk data di bawah d; (3) optimalkan log-likelihood numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji residu pestisida dengan batas deteksi d = 0,10 ppm menghasilkan 3 bacaan eksak (0,12; 0,18; 0,25) dan 2 bacaan &lt; 0,10 ppm. Log-likelihood Normal penuhnya ialah ℓ(μ, σ) = ∑ᵢ₌₁³ ln φ((xᵢ−μ)/σ) − 3 ln σ + 2 ln Φ((0,10−μ)/σ). Latihan: jelaskan arah bias μ̂ jika dua data '&lt; 0,10' dibuang dari analisis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi Tobit atau imputasi berganda lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Wasserman (2004, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti seluruh bacaan di bawah batas deteksi dengan angka nol lalu menghitung rata-rata biasa.</p>
  </details>
  <details>
  <summary><h3>E. Asumsi sensor tak-informatif dan kewaspadaan pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan syarat sah mengapa rumus likelihood tersensor bekerja valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengenali contoh sensor informatif (melanggar asumsi) versus sensor administratif tak-informatif.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Sensor Tipe I (waktu henti tetap t_0) dan Tipe II (berhenti saat kegagalan ke-r)</li><li>Sensor acak independen: waktu sensor C bebas dari waktu gagal T</li><li>Bahaya sensor informatif (pasien keluar studi karena kondisinya memburuk!)</li><li>Dokumentasi wajib jenis sensor dalam laporan estimasi</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktorisasi L(θ) ∝ ∏ f_T(tᵢ | θ) · ∏ S_T(c_j | θ) sah apabila distribusi waktu sensor C tidak bergantung pada parameter θ dari T (non-informative).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kualitatif: (1) tanyakan mengapa pengamatan berhenti (batas waktu kalender vs gejala memburuk?); (2) bila berhenti karena terkait langsung dengan risiko kejadian, tandai pelanggaran asumsi non-informatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghentikan uji lampu tepat pada jam ke-500 (Tipe I) bersifat tak-informatif sehingga rumus λ̂ = r/T sah. Sebaliknya, jika teknisi mematikan lampu lebih awal hanya pada unit yang mulai berkedip redup, itu sensor informatif yang menyebabkan λ̂ terlalu rendah. Latihan: klasifikasikan pengamatan pelanggan berhenti berlangganan setelah layanan terganggu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan competing risks multivariat.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus r/T secara membabi buta pada data yang penghentiannya terkait langsung dengan probabilitas kegagalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Latihan Terpadu Metode Momen pada Berbagai Distribusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun latihan hitungan bertahap khusus metode momen (1 parameter, 2 parameter, momen logaritmik, serta audit domain) agar pembaca menguasai ketangkasan aljabar dan verifikasi substitusi balik.</p>
  <details>
  <summary><h3>A. Latihan MoM satu parameter (diskrit dan kontinu)</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan konvensi dukungan dan parameterisasi pada soal satu parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyelesaikan dan memverifikasi empat soal MoM satu parameter secara mandiri.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Soal 1: Geometrik (dua konvensi percobaan vs gagal)</li><li>Soal 2: Poisson dengan durasi paparan sama</li><li>Soal 3: Eksponensial laju λ vs skala β</li><li>Soal 4: PDF khusus f(x; θ) = (θ + 1)x^θ pada [0, 1]</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(x; θ) = (θ+1)x^θ pada [0, 1], E[X] = (θ+1)/(θ+2) ⇒ θ̂_MoM = (2X̄ − 1)/(1 − X̄) (valid saat 0,5 &lt; X̄ &lt; 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan secara berurutan: (1) tuliskan ekspektasi E_θ[X] dan syarat konvergensi; (2) selesaikan aljabar untuk θ̂; (3) masukkan angka data; (4) lakukan substitusi balik E_{θ̂}[X] = x̄.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x; θ) = (θ+1)x^θ dengan data (0,6; 0,8; 0,7; 0,9), x̄ = 0,75. Maka θ̂_MoM = (1,50 − 1)/(1 − 0,75) = 0,50/0,25 = 2,0. Cek balik: E[X] = 3/4 = 0,75. Latihan: selesaikan ulang bila X = (0,2; 0,3; 0,4; 0,5) dan jelaskan mengapa θ̂_MoM &lt; 0 tidak sah untuk θ &gt; −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan MLE untuk PDF khusus yang sama disediakan sebagai perbandingan di Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Soal Bab 7) dan Wackerly et al. (2008, Bab 9.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerima hasil aljabar θ̂ tanpa mengecek apakah E_{θ̂}[X] kembali tepat ke x̄.</p>
  </details>
  <details>
  <summary><h3>B. Latihan MoM dua parameter: Gamma dan Beta</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketelitian eliminasi aljabar dan pemeriksaan domain positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memverifikasi angka (α̂, β̂) untuk sampel Gamma dan Beta lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Soal 1: Gamma skala (x̄ = 12, m₂ = 36)</li><li>Soal 2: Gamma laju (x̄ = 5, m₂ = 25/3)</li><li>Soal 3: Beta (x̄ = 0,40, m₂ = 0,04)</li><li>Soal 4: Beta gagal domain (x̄ = 0,50, m₂ = 0,28)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gamma skala: α̂ = x̄²/m₂, β̂ = m₂/x̄. Beta: ν̂ = x̄(1−x̄)/m₂ − 1, α̂ = x̄ν̂, β̂ = (1−x̄)ν̂.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan: (1) pastikan apakah S_n² (pembagi n) sudah dipakai sebagai m₂; (2) cek domain positif; (3) substitusi balik kedua momen teoritis μ dan σ².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Soal 1 (Gamma skala, x̄ = 12, m₂ = 36): α̂ = 144/36 = 4,0 dan β̂ = 36/12 = 3,0 (cek: 4×3 = 12, 4×9 = 36). Pada Soal 3 (Beta, x̄ = 0,40, m₂ = 0,04): x̄(1−x̄) = 0,24 &gt; 0,04, ν̂ = 6 − 1 = 5, α̂ = 2,0, β̂ = 3,0. Latihan: tunjukkan mengapa Soal 4 menghasilkan ν̂ &lt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode momen berbasis fungsi digamma.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan S² (pembagi n−1) tanpa mencatat bahwa itu bukan momen pusat sampel m₂ murni.</p>
  </details>
  <details>
  <summary><h3>C. Latihan MoM Uniform(a, b) dan pemeriksaan cakupan data</h3></summary>
  <p><strong>Catatan:</strong> Mengasah kepekaan terhadap kontradiksi antara batas dugaan MoM dan titik data aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung (â_MoM, b̂_MoM) dan memutuskan apakah interval tersebut konsisten dengan data sampel.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Perhitungan x̄ dan m₂ = S_n²</li><li>Setengah-lebar h = √(3m₂)</li><li>Kasus konsisten: â ≤ x_(1) dan b̂ ≥ x_(n)</li><li>Kasus kontradiksi: x_(1) &lt; â atau b̂ &lt; x_(n)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>â_MoM = x̄ − √(3m₂) dan b̂_MoM = x̄ + √(3m₂). Konsisten dengan sampel jika dan hanya jika â_MoM ≤ x_(1) dan b̂_MoM ≥ x_(n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) urutkan data untuk mencatat x_(1) dan x_(n); (2) hitung x̄ dan m₂; (3) bentuk [â_MoM, b̂_MoM]; (4) periksa secara eksplisit apakah seluruh titik berada di dalamnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data (0, 5, 5, 5, 10) memiliki x̄ = 5,0 dan m₂ = (25 + 0 + 0 + 0 + 25)/5 = 10,0. Setengah-lebar h = √30 ≈ 5,477, sehingga [â, b̂] = [−0,477; 10,477] mencakup [0, 10]. Sebaliknya pada data (0, 4, 4, 4, 4, 4, 4, 4, 4, 4), x̄ = 3,6, m₂ = 1,44, h = √4,32 ≈ 2,078, maka â = 1,522 &gt; 0 (gagal mencakup x_(1) = 0!). Latihan: rancang sendiri satu dataset Uniform(0, θ) dengan θ̂_MoM &lt; x_(n).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi batas Uniform berbasis statistik orde.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Soal Bab 7.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di angka â dan b̂ tanpa membandingkannya dengan x_(1) dan x_(n).</p>
  </details>
  <details>
  <summary><h3>D. Latihan kasus momen tidak ada dan momen alternatif</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan beralih ke momen logaritmik atau kuantil saat momen mentah gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kegagalan momen mentah dan menerapkan g(X) = ln X atau kuantil sebagai solusi.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Kasus 1: Pareto(x_m = 1, α) dengan kemungkinan α ≤ 1</li><li>Kasus 2: Cauchy(θ, γ) dengan lonjakan data ekstrem</li><li>Kasus 3: Log-Normal dengan pencilan kanan besar</li><li>Pemilihan estimator substitusi yang sah secara matematis</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pareto(1, α): α̂_log = n / ∑ ln xᵢ. Cauchy: θ̂_kuantil = x̃ dan γ̂_kuantil = IQR / 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) uji apakah momen orde k yang diminta konvergen; (2) jika gagal atau sangat tidak stabil, pilih fungsi g(X) yang ekspektasinya ada untuk seluruh Θ; (3) laporkan perubahan metode secara transparan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sampel Pareto(x_m = 1) ialah (1,2; 2,5; 5,0; 50,0). Momen mentah memberi x̄ = 14,675 ⇒ α̂_MoM = 14,675/13,675 ≈ 1,073. Momen logaritmik memberi ∑ ln xᵢ ≈ 0,1823 + 0,9163 + 1,6094 + 3,9120 = 6,6200 ⇒ α̂_log = 4/6,6200 ≈ 0,604 (identik dengan MLE!). Latihan: jelaskan mengapa nilai 0,604 jauh lebih konsisten dengan data berekor berat tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori M-estimator umum.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9) dan Casella &amp; Berger (2002, Bab 7.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu distribusi tak bisa diduga sama sekali hanya karena rata-rata populasi E[X] tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Latihan soal cerita aplikasi MoM (kecepatan servis &amp; dimensi)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan deskripsi persoalan teknik dan layanan menjadi model parametrik dan taksiran MoM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu merumuskan model, menghitung taksiran MoM, dan menafsirkan hasilnya lengkap dengan satuan fisik.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Skenario 1: waktu servis antrean bengkel (Eksponensial vs Gamma)</li><li>Skenario 2: diameter poros baut (Normal μ, σ²)</li><li>Skenario 3: jumlah paket data rusak per detik (Poisson)</li><li>Format pelaporan satu paragraf yang akurat dan jujur</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban wajib memuat: (1) model &amp; parameter target; (2) rumus MoM; (3) nilai numerik beserta satuan; (4) catatan asumsi dan keterbatasan sampel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) baca satuan dan dukungan variabel dari soal; (2) pilih distribusi kandidat; (3) hitung momen sampel m₁′ (dan m₂ bila dua parameter); (4) verifikasi kelayakan domain; (5) tulis interpretasi kontekstual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Durasi servis 50 kendaraan memiliki rata-rata x̄ = 18,0 menit dan m₂ = 162,0 menit². Dengan model Gamma(α, β), diperoleh α̂_MoM = 324/162 = 2,0 dan skala β̂_MoM = 162/18 = 9,0 menit. Interpretasi: bentuk α̂ ≈ 2 mengindikasikan distribusi miring kanan moderat (lebih sempit dari Eksponensial murni α = 1). Latihan: tuliskan laporan serupa untuk cacahan kerusakan 30 menit berturut-turut.</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi selang kepercayaan 95% atas hasil tersebut berada di Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wackerly et al. (2008, Bab 9.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil tanpa satuan fisik atau gagal menyebutkan bahwa angka tersebut masih merupakan taksiran titik tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Latihan Terpadu Maksimum Likelihood dan Studi Komparatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun latihan MLE terpadu — mulai dari derivasi model diskrit/kontinu, kasus batas, uji invariansi, hingga dua iterasi manual Newton-Raphson pada distribusi Cauchy.</p>
  <details>
  <summary><h3>A. Latihan MLE diskrit dan kontinu standar</h3></summary>
  <p><strong>Catatan:</strong> Melatih alur penuh dari L(θ) → ℓ(θ) → U(θ) = 0 → uji cekung ℓ″(θ) &lt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menurunkan MLE lengkap beserta bukti cekung global untuk tiga keluarga distribusi berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Soal 1: Poisson dengan paparan waktu tᵢ tak sama</li><li>Soal 2: Rayleigh pada data kecepatan angin</li><li>Soal 3: Binomial Negatif dengan r diketahui</li><li>Wajib melengkapi uji tanda turunan kedua ℓ″(θ) &lt; 0</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Poisson(λtᵢ): λ̂ = (∑ xᵢ)/(∑ tᵢ). Rayleigh(σ): σ̂ = √[(∑ xᵢ²)/(2n)]. NB(r, p): p̂ = nr/(∑ xᵢ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah wajib tiap soal: (1) tulis L(θ); (2) tulis ℓ(θ); (3) hitung U(θ) = 0; (4) verifikasi ℓ″(θ̂) &lt; 0; (5) hitung angka numerik dan informasi teramati J(θ̂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data kecepatan angin (m/s) n = 5 adalah (3, 5, 4, 6, 2). Jumlah kuadrat = 9+25+16+36+4 = 90. Maka σ̂_MLE = √(90/10) = √9,0 = 3,00 m/s. Informasi teramati pada ℓ(σ) = −2n ln σ − ∑ xᵢ²/(2σ²): ℓ″(σ) = 2n/σ² − 3∑ xᵢ²/σ⁴ = 10/9 − 270/81 = −20/9 ≈ −2,222, jadi J(3,0) ≈ 2,222 &gt; 0. Latihan: turunkan MLE dan J(θ̂) untuk f(x; θ) = (θ+1)x^θ pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji hipotesis Wald dari J(θ̂).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Soal Bab 7.2) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pembuktian ℓ″(θ̂) &lt; 0 saat mengerjakan soal derivasi MLE.</p>
  </details>
  <details>
  <summary><h3>B. Latihan MLE kasus batas dan dukungan bergantung parameter</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi dan penyelesaian model non-reguler menggunakan indikator dukungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan MLE untuk Uniform(0, θ), Uniform(a, b), dan Eksponensial bergeser tanpa memakai turunan yang keliru.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Soal 1: Uniform(−θ, θ) ⇒ θ̂_MLE = max(|X₁|, …, |Xₙ|)</li><li>Soal 2: Eksponensial bergeser (μ, β) ⇒ (X_(1), X̄ − X_(1))</li><li>Soal 3: Pareto dua parameter (x_m, α)</li><li>Soal 4: Binomial(12, p) dengan batas p ∈ [0,2; 0,8] dan x = 1</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uniform(−θ, θ): L(θ) = (2θ)^{−n} · 𝟙(θ ≥ max|xᵢ|) ⇒ θ̂_MLE = maxᵢ |Xᵢ|. Pareto(x_m, α): x̂_m = X_(1), α̂ = n / ∑ ln(Xᵢ/X_(1)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis indikator seluruh sampel; (2) sederhanakan menjadi pertidaksamaan terhadap statistik orde X_(1), X_(n), atau max|Xᵢ|; (3) optimalkan fungsi mulus pada daerah layak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sampel Uniform(−θ, θ) adalah (−3,2; 1,5; 2,8; −0,9; 2,1). Nilai mutlak terbesar = |−3,2| = 3,2, sehingga θ̂_MLE = 3,20. Pada Soal 4 (Binomial n = 12, x = 1, p ∈ [0,2; 0,8]), puncak bebas adalah 1/12 ≈ 0,0833 (di luar Θ!), maka MLE terkendala jatuh di batas p̂ = 0,20. Latihan: selesaikan Uniform(θ, 2θ) untuk θ &gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi eksak max|Xᵢ| dibahas pada cabang Distribusi Sampel.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2) dan Hogg et al. (2019, Bab 6.1).</p>
  <h4>Kesalahan umum</h4>
  <p>Pada Uniform(−θ, θ), mengambil max(xᵢ) saja tanpa tanda mutlak sehingga mengabaikan nilai negatif ekstrem −3,2.</p>
  </details>
  <details>
  <summary><h3>C. Latihan penerapan Teorema Invariansi Zehna</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat kemampuan menurunkan MLE besaran turunan secara cepat dan akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung MLE untuk 4 parameter turunan berbeda tanpa reparameterisasi likelihood ulang.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Soal 1: P(X = 0) = e^{−λ} pada Poisson(λ)</li><li>Soal 2: Median Eksponensial m = (ln 2)/λ</li><li>Soal 3: Koefisien variasi CV = σ/μ pada Normal(μ, σ²)</li><li>Soal 4: Peluang P(X &gt; 1) = e^{−1/β} pada Exp(β)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Poisson: P̂(X = 0) = e^{−x̄}. Exp: m̂ = x̄ ln 2. Normal: CṼ = s_n / x̄ (untuk x̄ ≠ 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tiga langkah: (1) pastikan MLE parameter dasar benar; (2) nyatakan target sebagai τ(θ); (3) substitusikan MLE dasar langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada cacahan telepon per menit (0, 2, 1, 3, 2, 4), x̄ = 12/6 = 2,0, sehingga λ̂_MLE = 2,0. Melalui invariansi, taksiran MLE peluang menit sepi (0 panggilan) adalah P̂(X = 0) = e^{−2,0} ≈ 0,1353. Bandingkan dengan proporsi empiris langsung 1/6 ≈ 0,1667. Latihan: hitung MLE bagi P(X ≥ 2) pada dataset Poisson yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung selang kepercayaan bootstrap/delta untuk τ̂.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Teorema 7.2.10).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai S (pembagi n−1) dalam rumus CV̂ sambil mengklaimnya sebagai MLE eksak Normal.</p>
  </details>
  <details>
  <summary><h3>D. Latihan verifikasi informasi teramati dan kurvatur puncak</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aljabar turunan kedua dengan tingkat ketajaman kurva likelihood.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung J(θ̂) pada tiga model dan membandingkan efek penggandaan ukuran sampel 4×.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Perhitungan J(p̂) = n/[p̂(1−p̂)] pada Binomial</li><li>Perhitungan J(λ̂) = n/λ̂² pada Eksponensial</li><li>Efek penskalaan: bila n naik 4× dengan θ̂ tetap, J(θ̂) naik 4×</li><li>Tafsiran kualitatif lebar vs sempitnya puncak likelihood</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Binomial: J(p̂) = n / [p̂(1 − p̂)] (untuk 0 &lt; p̂ &lt; 1). Eksponensial (laju): J(λ̂) = n / λ̂².</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) turunkan ℓ″(θ); (2) negasikan dan substitusikan θ̂; (3) bandingkan rasio J₂/J₁ saat ukuran sampel n₂ = 4n₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Binomial dengan p̂ = 0,25, jika n = 20 maka J(0,25) = 20/0,1875 ≈ 106,67. Jika n diperbesar 4× menjadi n = 80 dengan p̂ tetap 0,25, maka J(0,25) = 80/0,1875 ≈ 426,67 (tepat 4× lebih tajam!). Latihan: buktikan bahwa pada Binomial, J(p̂) mencapai nilai minimum (puncak paling datar) ketika p̂ = 0,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi 1/√J(θ̂) ke galat baku asimtotik dibahas di Buku 11–13.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengira puncak likelihood paling tajam terjadi saat p̂ = 0,50 (justru di p̂ = 0,50 varians p(1−p) maksimum!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan iterasi manual Newton-Raphson pada Cauchy lokasi</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan optimisasi numerik nyata lengkap dengan angka antara dan cek konvergensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjalankan 2 iterasi manual Newton-Raphson untuk Cauchy(θ, 1) dimulai dari median sampel.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Dataset kecil x = (0, 1, 5)</li><li>Rumus skor U(θ) = ∑ 2(xᵢ−θ)/[1+(xᵢ−θ)²]</li><li>Rumus turunan skor U′(θ) = ∑ 2[(xᵢ−θ)²−1]/[1+(xᵢ−θ)²]²</li><li>Pemilihan θ⁽⁰⁾ = median = 1,0 (bukan x̄ = 2,0!)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi Newton-Raphson: θ⁽ᵗ⁺¹⁾ = θ⁽ᵗ⁾ − U(θ⁽ᵗ⁾)/U′(θ⁽ᵗ⁾).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) pada t = 0, evaluasi U(1,0) dan U′(1,0); (2) pastikan U′ &lt; 0 (mendekati puncak); (3) hitung θ⁽¹⁾; (4) ulangi satu langkah lagi hingga perubahan &lt; 0,01.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x = (0, 1, 5) dimulai di θ⁽⁰⁾ = 1,0: U(1,0) = −1,0 + 0 + 8/17 ≈ −0,5294 dan U′(1,0) = 0 − 2 + 30/289 ≈ −1,8962. Maka θ⁽¹⁾ = 1,0 − (−0,5294)/(−1,8962) ≈ 0,7208. Pada iterasi kedua: U(0,7208) ≈ +0,0125 dan U′(0,7208) ≈ −1,9103, memberi θ⁽²⁾ ≈ 0,7273 (konvergen cepat dengan |U| ≈ 0!). Latihan: periksa apakah tebakan awal θ⁽⁰⁾ = 5,0 terjebak di puncak lokal lain atau menuju 0,7273.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan komputer untuk n besar dilakukan pada perangkat lunak statistik (R/Python).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Hogg et al. (2019, Bab 6.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada faktor (xᵢ − θ)² − 1 ketika menurunkan U(θ) terhadap θ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Soal Cerita Pemodelan Laju Kedatangan, Reliabilitas, dan Proporsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan skenario industri dan layanan nyata ke dalam model parametrik yang tepat, menyelesaikan pendugaan titik (MoM/MLE), dan menstandarkan cara pelaporan hasilnya.</p>
  <details>
  <summary><h3>A. Menduga laju kedatangan panggilan layanan λ</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keselarasan antara pencacahan Poisson per jam dan pengukuran waktu antar-kedatangan Eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menduga laju kedatangan λ baik dari data cacahan maupun dari data selang antar-kedatangan.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Skema A (cacahan per jam): Xᵢ ~ Poisson(λ) ⇒ λ̂ = (∑ Xᵢ)/n</li><li>Skema B (waktu antar-kedatangan dalam menit): Tᵢ ~ Exp(λ) ⇒ λ̂ = n/(∑ Tᵢ)</li><li>Konversi satuan konsisten: panggilan/menit × 60 = panggilan/jam</li><li>Pemeriksaan asumsi kedatangan stasioner (jam sibuk vs jam sepi!)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema A: λ̂ = (total panggilan)/(total jam). Skema B: λ̂ = (jumlah selang)/(total durasi waktu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi tipe pencatatan (cacahan vs selang waktu); (2) hitung λ̂ dengan MLE/MoM; (3) seragamkan satuan waktu (mis. per jam); (4) pisahkan periode jam sibuk dan sepi bila laju tidak homogen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama 4 jam pengamatan call center masuk 100 panggilan ⇒ λ̂ = 25,0 panggilan/jam. Pada pengukuran lain dicatat 10 selang antar-panggilan berjumlah total 24 menit ⇒ λ̂ = 10/24 ≈ 0,4167 panggilan/menit = 25,0 panggilan/jam (konsisten!). Latihan: jika jam sibuk mencatat 40 panggilan/jam dan jam sepi 10 panggilan/jam, jelaskan risiko menggabungkannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model antrean M/M/c atau proses Poisson tak-homogen.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wackerly et al. (2008, Bab 9.7) dan Rice (2007, Bab 8.5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan durasi dalam menit dengan cacahan per jam tanpa menyamakan satuan.</p>
  </details>
  <details>
  <summary><h3>B. Menduga umur pakai dan keandalan sensor industri</h3></summary>
  <p><strong>Catatan:</strong> Mengaplikasikan model Eksponensial tersensor dan invariansi peluang bertahan pada masalah teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju kegagalan λ̂, mean time to failure (MTTF), dan taksiran keandalan R̂(t₀) pada uji keandalan.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Pencatatan data uji terhenti waktu (Tipe I right-censored)</li><li>Taksiran λ̂ = r / T_total dan MTTF = 1 / λ̂</li><li>Taksiran keandalan misi R̂(t₀) = exp(−λ̂ t₀) melalui Teorema Invariansi</li><li>Peringatan: asumsi laju kegagalan konstan (memori nol)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>λ̂ = r / T_total, MTTF̂ = T_total / r, dan R̂(t₀) = exp(−λ̂ t₀) untuk t₀ &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) jumlahkan waktu hidup semua unit gagal dan unit tersensor; (2) bagi jumlah kegagalan r dengan total waktu T; (3) hitung MTTF dan keandalan pada durasi garansi t₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak 8 sensor diuji hingga 500 jam. Tiga sensor gagal di (180, 320, 460) jam, sementara 5 lainnya masih bekerja sampai 500 jam. Total waktu T = 180 + 320 + 460 + 5(500) = 3.460 jam. Maka λ̂ = 3/3.460 ≈ 0,000867/jam, MTTF̂ ≈ 1.153,3 jam, dan keandalan bertahan melewati garansi 200 jam ialah R̂(200) = exp(−0,1734) ≈ 0,841 (84,1%). Latihan: hitung ulang jika garansi ditetapkan 1.000 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Model Weibull tersensor penuh (dengan laju kegagalan meningkat k &gt; 1) menjadi perluasan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Casella &amp; Berger (2002, Bab 7.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan MTTF̂ = 1.153 jam seolah tidak ada batas asumsi bahwa unit gagal mengikuti laju konstan.</p>
  </details>
  <details>
  <summary><h3>C. Menduga proporsi cacat produksi termasuk kasus nol cacat</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan estimasi proporsi dan komunikasi risiko jujur ketika sampel inspeksi bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu melaporkan p̂_MLE bersama batas atas praktis rule of three saat x = 0.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Kasus normal x ≥ 1: p̂ = x/n dan taksiran jumlah cacat dalam lot N sebesar Np̂</li><li>Kasus batas x = 0: p̂_MLE = 0 disertai catatan 3/n (batas atas kasar 95%)</li><li>Perbandingan pemakaian sampel Binomial vs Hipergeometrik pada lot kecil</li><li>Implikasi keputusan teknis (tolak/terima/tambah sampel)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>p̂ = x/n. Untuk x = 0, laporkan pasangan: (p̂_MLE = 0, batas atas indikatif rule of three ≈ 3/n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan apakah sampel diambil acak dari lot homogen; (2) hitung p̂ = x/n; (3) bila x = 0, selalu tambahkan penjelasan 3/n agar manajemen tidak salah mengira cacat benar-benar 0%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Inspeksi acak n = 150 komponen PCB tidak menemukan cacat (x = 0). Laporan yang bertanggung jawab menyatakan p̂_MLE = 0,00%, namun pada ukuran sampel n = 150 tingkat cacat populasi hingga 3/150 = 2,0% tetap konsisten dengan data. Latihan: berapa ukuran sampel minimum agar batas atas rule of three turun di bawah 0,5%?</p>
  <h4>Batas Cakupan</h4>
  <p>Rencana sampling penerimaan (AQL/OC curve) dibahas di cabang Pengendalian Kualitas.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 6 &amp; 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjamin lot bebas cacat 100% berdasarkan 0 cacat dari sampel kecil n = 30.</p>
  </details>
  <details>
  <summary><h3>D. Memilih metode pendugaan berdasarkan tujuan dan kendala praktis</h3></summary>
  <p><strong>Catatan:</strong> Membimbing pengambilan keputusan analitik antara MoM, MLE, dan penduga tahan pencilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan rekomendasi metode yang beralasan dalam tiga skenario bisnis/teknik berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Skenario 1: data miring kanan dengan beberapa catatan salah ketik → tahan pencilan/Log-Normal</li><li>Skenario 2: data bersih untuk pelaporan resmi parametrik → MLE (atau identik MoM)</li><li>Skenario 3: estimasi cepat di lapangan tanpa solver → MoM</li><li>Dokumentasi alasan pemilihan metode</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan berdasarkan tiga sumbu: keberadaan pencilan, kepastian keluarga distribusi, dan ketersediaan komputasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa kebersihan data dan keberadaan nilai ekstrem; (2) periksa bentuk distribusi; (3) pilih metode paling sederhana yang tetap valid terhadap dukungan Θ dan tahan terhadap risiko utama dataset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengukuran waktu pengiriman paket, 99% paket tiba dalam 1–3 hari tetapi 1% tertahan banjir hingga 25 hari. Pemakaian MoM Gamma mentah akan terdistorsi parah oleh angka 25; pemakaian median/Log-Normal MLE memberi gambaran jauh lebih realistis. Latihan: pilih metode paling tepat untuk menduga jumlah cacat per meter kain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis biaya kerugian keputusan (loss function Bayes — Buku 11 &amp; 31).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.4–8.5) dan Wasserman (2004, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu metode tunggal untuk semua jenis dataset tanpa memeriksa apakah terdapat pencilan atau sensor.</p>
  </details>
  <details>
  <summary><h3>E. Standar pelaporan hasil pendugaan titik yang transparan</h3></summary>
  <p><strong>Catatan:</strong> Menutup gap antara angka matematis mentah dan laporan profesional siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyusun ringkasan hasil pendugaan titik yang mencakup seluruh elemen wajib.</p>
  <h4>Poin bahasan</h4>
  <ul><li>6 elemen wajib: parameter &amp; satuan, nilai taksiran, ukuran sampel n, model asumsi, metode (MoM/MLE), keterbatasan</li><li>Menghindari klaim palsu tanpa ukuran ketidakpastian interval</li><li>Konsistensi angka desimal dan pembulatan di tahap akhir</li><li>Jembatan transparan menuju kebutuhan selang kepercayaan (Buku 12–13)</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Templat ringkas: [Parameter] = [θ̂] [satuan] (metode [MoM/MLE], model [keluarga], n = [ukuran sampel]; catatan asumsi &amp; batas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa 6 poin sebelum menyerahkan laporan hasil analisis estimasi titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh pelaporan tepat: 'Laju kedatangan panggilan pada jam sibuk diduga λ̂ = 25,0 panggilan/jam (MLE Poisson, n = 4 jam pengamatan; mengasumsikan kedatangan homogen tanpa tren). Karena ini adalah taksiran titik tunggal, ketidakpastian sampling belum terukur (dibahas lewat selang kepercayaan).' Latihan: perbaiki kalimat buruk berikut: 'Rata-rata cacat produk pasti tepat 7,5%.'</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merumuskan selang kepercayaan atau nilai-p (fokus Buku 12–18).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wackerly et al. (2008, Bab 8.1) dan Casella &amp; Berger (2002, Bab 7.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka hasil kalkulator dengan 10 digit desimal semu untuk sampel n = 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Studi Kasus End-to-End: Menduga Konsumsi Air Rumah Tangga</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menjalankan satu alur lengkap pendugaan titik dari data mentah hingga pemilihan kandidat model menggunakan dataset konsumsi air harian n = 20 rumah tangga (satuan L/hari), membandingkan Normal, Gamma, dan Log-Normal secara eksak.</p>
  <details>
  <summary><h3>A. Deskripsi dataset, tujuan analisis, dan pemilihan kandidat model</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan masalah nyata dan alasan pemilihan tiga distribusi kontinu sebagai kandidat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguraikan karakteristik dataset konsumsi air (L/hari, n = 20) dan menetapkan tiga kandidat model berparameter d = 2.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Dataset n = 20 (L/hari): (142, 155, 160, 148, 175, 190, 168, 210, 185, 152, 178, 224, 195, 162, 170, 240, 205, 166, 188, 175)</li><li>Mengapa dukungan positif x &gt; 0 dan sedikit kemencengan kanan memunculkan kandidat Normal, Gamma, dan Log-Normal</li><li>Asumsi sampel acak independen antar-rumah tangga</li><li>Target: menduga parameter masing-masing model dan membandingkan kecocokan ℓ_max</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>n = 20, jumlah ∑ xᵢ = 3.588 L/hari, min = 142 L/hari, maks = 240 L/hari. Seluruh kandidat memiliki tepat k = 2 parameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur awal: (1) pastikan seluruh nilai positif dan bersatuan seragam (L/hari); (2) urutkan untuk melihat rentang dan potensi pencilan; (3) siapkan tiga model parametrik: Normal(μ, σ²), Gamma(α, β), dan Log-Normal(μ, σ²).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 20 angka berada di rentang 142–240 L/hari dengan selisih nilai tengah ke atas (240 − 175 = 65) lebih lebar dibanding ke bawah (175 − 142 = 33), menunjukkan kemencengan kanan ringan. Latihan: hitung median sampel dan rata-rata terpangkas 10% dari dataset tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan pengujian hipotesis normalitas formal (Shapiro–Wilk).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.4–8.5) dan Wasserman (2004, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan model pada data gabungan rumah tangga dan industri tanpa memeriksa homogenitas populasi.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan statistik ringkas dan taksiran MoM ketiga model</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak seluruh momen dasar yang dibutuhkan oleh ketiga kandidat secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung (x̄, m₂, ȳ_log, m_{2,log}) dan seluruh taksiran MoM Normal, Gamma, serta Log-Normal.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Statistik dasar skala asli: x̄ = 179,40 L/hari, m₂ = 628,14 (L/hari)², s_n = 25,06 L/hari</li><li>Statistik dasar skala log: ∑ ln xᵢ = 103,6054, ȳ_log = 5,18027, m_{2,log} = 0,01834</li><li>Normal MoM: μ̂ = 179,40, σ̂² = 628,14</li><li>Gamma MoM: α̂ = 51,2376, β̂ = 3,5013 L/hari</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>x̄ = 3.588/20 = 179,40; m₂ = 628,14; α̂_MoM = x̄²/m₂ = 51,2376; β̂_MoM = m₂/x̄ = 3,5013; D = ln(179,40) − 5,18027 = 0,009346.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung: (1) hitung x̄ dan m₂ = S_n² dengan presisi penuh; (2) transformasikan ln xᵢ dan hitung ȳ_log dan m_{2,log}; (3) hitung parameter MoM untuk Normal, Gamma, dan Log-Normal (momen log).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengecekan balik Gamma MoM: α̂·β̂ = 51,2376 × 3,5013 ≈ 179,40 L/hari dan α̂·β̂² = 51,2376 × (3,5013)² ≈ 628,14 (L/hari)². Kedua momen cocok eksak! Latihan: hitung taksiran mean populasi dari Log-Normal menggunakan exp(ȳ_log + m_{2,log}/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung selang kepercayaan parametrik untuk x̄ (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2.1) dan Wackerly et al. (2008, Bab 9.6).</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan α̂_MoM menjadi 51 terlalu awal sebelum memasukkannya sebagai tebakan awal Newton-Raphson.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan MLE Normal dan Log-Normal (bentuk tertutup)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan dua model analitik beserta nilai penuh log-likelihood maksimumnya (termasuk konstanta dan Jacobian).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung MLE dan nilai ℓ_max penuh untuk model Normal dan Log-Normal secara sebanding.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Normal MLE: μ̂ = 179,40 L/hari, σ̂² = 628,14 (L/hari)²</li><li>Log-likelihood penuh Normal: ℓ_max = −(n/2)[ln(2πσ̂²) + 1] = −92,806</li><li>Log-Normal MLE: μ̂ = 5,18027, σ̂² = 0,01834, Ê[X] = 179,37 L/hari</li><li>Log-likelihood penuh Log-Normal (dengan Jacobian −∑ ln xᵢ = −103,6054): ℓ_max = −91,997</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Normal: ℓ_max = −10[ln(2π×628,14) + 1] = −92,806. Log-Normal: ℓ_max = −10[ln(2π×0,01834) + 1] − 103,6054 = −91,997.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah wajib perbandingan antar-model: (1) pertahankan seluruh konstanta −(n/2)ln(2π) pada Normal dan Log-Normal; (2) WAJIB tambahkan −∑ ln xᵢ pada Log-Normal agar berada pada skala kepadatan X asli!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan jika seorang analis lupa mengurangkan −∑ ln xᵢ = −103,6054 pada Log-Normal, ia akan mendapat angka semu +11,608 dan salah mengira Log-Normal jauh tak tertandingi. Dengan Jacobian penuh, selisih sebenarnya adalah −91,997 vs −92,806 (unggul +0,809 poin log-likelihood). Latihan: verifikasi kembali nilai mean Log-Normal exp(5,18027 + 0,01834/2) ≈ 179,37 L/hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Vuong untuk perbandingan model non-nested.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Wasserman (2004, Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan ℓ_max skala Y = ln X langsung terhadap ℓ_max skala asli X tanpa menyertakan suku Jacobian.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan MLE Gamma dengan iterasi Newton-Raphson</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan secara konkret kolaborasi dua tahap MoM → Newton-Raphson pada dataset nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengikuti 2 iterasi Newton-Raphson Gamma mulai dari α⁽⁰⁾ = 51,2376 hingga konvergen ke (α̂, β̂) MLE.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Persamaan target: f(α) = ln α − ψ(α) − 0,009346 = 0</li><li>Iterasi 0 (warm start MoM): α⁽⁰⁾ = 51,2376 → f(α⁽⁰⁾) = +0,000444 → α⁽¹⁾ = 53,5563</li><li>Iterasi 1: α⁽¹⁾ = 53,5563 → f(α⁽¹⁾) = +0,000019 → α⁽²⁾ = 53,6664</li><li>Hasil konvergen: α̂_MLE = 53,6666, β̂_MLE = 179,40/53,6666 = 3,3429 L/hari, ℓ_max = −92,218</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gamma MLE: α̂ = 53,6666, β̂ = 3,3429 L/hari; ℓ_max = (α̂−1)∑ ln xᵢ − (∑ xᵢ)/β̂ − nα̂ ln β̂ − n ln Γ(α̂) = −92,218.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan urutan: (1) tetapkan α⁽⁰⁾ = α̂_MoM; (2) evaluasi f(α) = ln α − ψ(α) − D dan f′(α) = 1/α − ψ₁(α); (3) perbarui α ← α − f/f′ hingga |f| &lt; 10⁻⁶; (4) hitung β̂ = x̄/α̂ dan evaluasi ℓ_max penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terlihat betapa cepatnya konvergensi dengan warm start MoM: nilai awal 51,24 sudah berada dalam 4,5% dari akar eksak 53,67, dan pada iterasi ke-2 sisa galat |f(α)| turun menjadi 0,000000! Latihan: bandingkan selisih relatif antara α̂_MoM dan α̂_MLE dalam persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas selang kepercayaan profil untuk α̂ dan β̂.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Rice (2007, Bab 8.5) dan Hogg et al. (2019, Bab 6.4).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor −n ln Γ(α̂) ketika menghitung nilai ℓ_max penuh Gamma.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan kecocokan ketiga model dan interpretasi fisik</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan nilai parameter, mean dugaan, dan log-likelihood maksimum seluruh kandidat model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu merangkum tabel komparatif ketiga kandidat dan menafsirkan perbedaannya secara fisik.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Peringkat ℓ_max (semua k = 2 parameter): Log-Normal (−91,997) &gt; Gamma (−92,218) &gt; Normal (−92,806)</li><li>Selisih sangat tipis (rentang 0,81 unit) — wajar untuk n = 20 dengan kemencengan ringan</li><li>Konsistensi taksiran rata-rata: 179,40 (Normal &amp; Gamma) vs 179,37 L/hari (Log-Normal)</li><li>Keunggulan dukungan positif x &gt; 0 pada Log-Normal dan Gamma dibanding Normal</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena jumlah parameter sama (k = 2), peringkat ℓ_max sejalan dengan peringkat AIC = 2k − 2ℓ_max: Log-Normal (187,99) &lt; Gamma (188,44) &lt; Normal (189,61).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah interpretasi: (1) pastikan semua model dibandingkan pada skala X yang sama dengan konstanta lengkap; (2) periksa kedekatan prediksi besaran fisik (mean konsumsi); (3) utamakan model dengan dukungan fisik paling masuk akal (x &gt; 0) ketika nilai ℓ_max bersaing ketat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketiga model menyepakati rata-rata konsumsi harian sekitar 179,4 L/rumah tangga/hari. Meskipun Normal hanya tertinggal 0,81 unit log-likelihood, secara fisik Log-Normal dan Gamma lebih konsisten karena mustahil menghasilkan prediksi konsumsi air negatif. Latihan: gunakan invariansi MLE Log-Normal untuk menghitung median konsumsi air (exp(5,18027) ≈ 177,73 L/hari).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan uji rasio likelihood formal atau validasi silang prediksi (cabang Pemodelan/Statistika Terapan).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Wasserman (2004, Bab 9) dan Casella &amp; Berger (2002, Bab 7.2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim Log-Normal terbukti 'benar mutlak' hanya karena unggul 0,22 unit log-likelihood atas Gamma pada n = 20.</p>
  </details>
  <details>
  <summary><h3>F. Laporan akhir studi kasus dan jembatan ke Buku 11–13</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 10 dengan contoh laporan ringkas berstandar tinggi dan arah pembelajaran selanjutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami apa yang sudah dijawab oleh Buku 10 dan pertanyaan lanjutan apa yang akan dijawab oleh Buku 11, 12, dan 13.</p>
  <h4>Poin bahasan</h4>
  <ul><li>Ringkasan taksiran titik akhir (Log-Normal MLE, n = 20, L/hari)</li><li>Pertanyaan kualitas penduga (bias, efisiensi, MSE, CRLB, kecukupan) → Buku 11</li><li>Pertanyaan ketidakpastian selang (selang kepercayaan 95% untuk μ, σ², dan selisih) → Buku 12–13</li><li>Rangkuman arsitektur keseluruhan rumpun 03. Pendugaan Parameter</li></ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran titik terpilih: Log-Normal MLE (μ̂ = 5,180, σ̂ = 0,135; mean ≈ 179,4 L/hari; median ≈ 177,7 L/hari; ℓ_max = −91,997; n = 20).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penutup: (1) dokumentasikan data mentah, transformasi, dan semua iterasi numerik; (2) sajikan asumsi i.i.d. dan keterbatasan ukuran sampel n = 20; (3) arahkan pembaca ke evaluasi sifat penduga (Buku 11) dan selang kepercayaan (Buku 12–13).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan ringkas eksekutif: 'Berdasarkan sampel acak n = 20 rumah tangga, konsumsi air harian memiliki taksiran mean 179,4 L/hari dan median 177,7 L/hari (MLE Log-Normal, ℓ_max = −91,997, unggul tipis atas Gamma dan Normal). Untuk menilai efisiensi penduga dan batas ketidakpastian interval 95%, analisis dilanjutkan pada Buku 11 dan Buku 12.' Latihan: susun ulang paragraf laporan tersebut apabila pimpinan memilih model Gamma.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat rumus selang kepercayaan t-Student atau uji hipotesis rata-rata.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan: Casella &amp; Berger (2002, Bab 7.2–7.3) dan Wackerly et al. (2008, Bab 8–9).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengakhiri laporan studi kasus tanpa menyebut ukuran sampel n, asumsi model, serta ketiadaan rentang ketidakpastian interval.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (2nd ed.). Duxbury Press / Thomson Learning. ISBN 978-0-534-24312-6. (Rujukan utama Bab 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21).</li>
  <li>Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). <em>Introduction to Mathematical Statistics</em> (8th ed.). Pearson. ISBN 978-0-13-468699-8. (Rujukan utama Bab 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14, 15, 16, 17, 19, 21).</li>
  <li>Rice, J. A. (2007). <em>Mathematical Statistics and Data Analysis</em> (3rd ed.). Thomson/Brooks Cole (Cengage Learning). ISBN 978-0-534-39942-9. (Rujukan utama Bab 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21).</li>
  <li>Wackerly, D. D., Mendenhall, W., &amp; Scheaffer, R. L. (2008). <em>Mathematical Statistics with Applications</em> (7th ed.). Thomson Brooks/Cole (Cengage Learning). ISBN 978-0-495-11081-1. (Rujukan utama Bab 1, 2, 3, 4, 5, 6, 9, 10, 11, 17, 18, 20, 21).</li>
  <li>Wasserman, L. (2004). <em>All of Statistics: A Concise Course in Statistical Inference</em>. Springer. ISBN 978-0-387-40272-7. DOI: 10.1007/978-0-387-21736-9. (Rujukan utama Bab 1, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21).</li>
</ul>
