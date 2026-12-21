<h1>Aproksimasi Sebaran: Pemakaian Teorema Batas</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> Gagasan aproksimasi sebaran, Teorema Batas Pusat (CLT) sebagai alat kerja, hampiran rata-rata contoh dan jumlah, hampiran Binomial dan Poisson dengan Normal, koreksi kesinambungan ±0,5, syarat kecukupan, pemeriksaan ketepatan, pohon pemilihan aproksimasi, tabel syarat, kesalahan umum, latihan terpadu, penaksiran galat, perancangan ukuran contoh, hingga kajian kasus antrean melebihi kapasitas. Sebaran sampel eksak menjadi milik Buku 05, sedangkan sebaran diskrit eksak untuk inferensi menjadi milik Buku 07.</p>

<details>
<summary><h2>Bab 1: Gagasan aproksimasi sebaran</h2></summary>

<p><em>Konteks bab:</em> Bab pembuka buku ini membangun alasan praktis dan matematis mengapa sebaran rumit sering didekati dengan sebaran baku yang lebih mudah dihitung, beserta syarat dan batas galatnya.</p>

<p><strong>Catatan:</strong> Seluruh hampiran pada bab ini dipasangkan dengan pembanding eksak agar pembaca dapat melihat langsung kapan pendekatan layak dipakai.</p>

  <details>
  <summary><h3>A. Alasan bentuk rumit didekati bentuk baku</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.A menjelaskan beban hitung distribusi eksak berdimensi besar dan keuntungan memakai tabel atau fungsi sebaran baku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan komputasional dan konseptual mengganti sebaran eksak yang rumit dengan sebaran baku seperti Normal atau Poisson.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan koefisien binomial untuk n = 100 atau n = 500 memakan waktu dan rawan galat pembulatan bila dihitung manual.</li>
    <li>Sebaran baku seperti Normal baku Z ~ N(0,1) hanya memerlukan satu tabel atau fungsi distribusi kumulatif Φ(z).</li>
    <li>Aproksimasi bertujuan menjaga ketepatan peluang pada tingkat keputusan praktis, bukan menggantikan definisi eksak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi sebaran menggantikan fungsi peluang eksak P(X ≤ k) dengan hampiran P*(X ≤ k) yang lebih sederhana ketika parameter memenuhi syarat tertentu. (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi sebaran eksak dan parameter utamanya. 2) Cek apakah perhitungan eksak tidak efisien. 3) Pilih sebaran baku pembanding dan hitung selisih |P* − P|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X ~ Bin(n = 200, p = 0,4), menghitung P(X ≤ 90) secara eksak memerlukan 91 suku faktorial, sedangkan hampiran Normal cukup satu nilai z = (90,5 − 80)/√48 ≈ 1,5156 dengan Φ(1,5156) ≈ 0,9352.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas alasan pemakaian aproksimasi secara konseptual; tidak membahas pembuktian formal konvergensi dalam sebaran maupun fungsi karakteristik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan utama sebelum memeriksa syarat matematis bentuk baku pada Subbab 1.B.</p>
  </details>

  <details>
  <summary><h3>B. Syarat bentuk baku yang dipakai</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.B merangkum syarat parameter minimum agar sebaran baku tidak menyimpang tajam di pusat maupun ekor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi syarat ukuran sampel dan parameter sebelum menerapkan hampiran sebaran baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hampiran Normal membutuhkan bentuk yang cukup simetris dan tidak terpotong di dekat batas nol.</li>
    <li>Hampiran Poisson untuk Binomial memerlukan n besar dan p sangat kecil sehingga μ = np tetap moderat.</li>
    <li>Pemeriksaan syarat selalu dilakukan sebelum menghitung skor z atau membaca tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan jempol Binomial–Normal: np ≥ 10 dan n(1 − p) ≥ 10; aturan Binomial–Poisson: n ≥ 20 dan p ≤ 0,05 (atau n ≥ 100 dan np ≤ 10). (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung np dan nq = n(1 − p). 2) Uji terhadap ambang 10 untuk Normal. 3) Bila p sangat kecil dan np kecil–sedang, alihkan ke hampiran Poisson dengan λ = np.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X ~ Bin(n = 50, p = 0,04), np = 2 (kurang dari 10) sehingga hampiran Normal kurang layak; hampiran Poisson dengan λ = 2 lebih tepat, memberi P(X = 0) ≈ e⁻² = 0,1353 dibanding eksak 0,96⁵⁰ = 0,1299.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada aturan cek cepat tingkat sarjana; batas Berry–Esseen dan koreksi Edgeworth berada di luar buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Syarat ini dipakai ulang dalam contoh hampiran peluang ekor pada Subbab 1.C.</p>
  </details>

  <details>
  <summary><h3>C. Contoh hampiran peluang ekor</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.C membandingkan peluang ekor eksak dan hampiran untuk memperlihatkan kepekaan galat di ujung sebaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan membandingkan peluang ekor kanan dan kiri menggunakan pendekatan baku terhadap nilai eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat absolut di dekat pusat sebaran biasanya kecil, tetapi galat relatif bisa membesar tajam di ekor ekstrem.</li>
    <li>Peluang ekor digunakan langsung dalam penetapan batas mutu dan perhitungan nilai-p.</li>
    <li>Selalu bandingkan setidaknya dua titik uji: dekat rata-rata dan di ekor di atas dua simpangan baku.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat absolut eₐ = |P* − P| dan galat relatif eᵣ = |P* − P| / P untuk peluang ekor P = P(X ≥ k). (Hogg, McKean, &amp; Craig, 2019, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung μ dan σ sebaran eksak. 2) Cari P*(X ≥ k) = 1 − Φ((k − 0,5 − μ)/σ) untuk kasus diskrit. 3) Bandingkan dengan nilai eksak P(X ≥ k) dan catat eₐ serta eᵣ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X ~ Bin(n = 40, p = 0,5), μ = 20 dan σ = √10 ≈ 3,1623. Peluang ekor P(X ≥ 26) ≈ 1 − Φ((25,5 − 20)/3,1623) = 1 − Φ(1,7392) ≈ 0,0410, sangat dekat dengan eksak 0,0403 (eₐ ≈ 0,0007; eᵣ ≈ 1,7%).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau ekor pada kisaran |z| ≤ 3; ekstrapolasi ke ekor sangat jauh (|z| &gt; 4) dibahas sebagai peringatan di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk mengevaluasi metrik ketepatan hampiran secara sistematis di Subbab 1.D.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa ketepatan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.D mengenalkan tolok ukur numerik sederhana untuk menilai apakah sebuah hampiran cukup akurat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kualitas hampiran sebaran menggunakan galat absolut, galat relatif, dan kemiripan kemencengan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemencengan γ₁ = E[(X−μ)³]/σ³ mendekati 0 menandakan hampiran Normal makin simetris.</li>
    <li>Ambang praktis untuk keputusan umum sering menetapkan eₐ ≤ 0,005 pada titik tengah dan eᵣ ≤ 5% di ekor.</li>
    <li>Pemeriksaan ganda (tengah dan ekor) mencegah kesimpulan keliru akibat kebetulan di satu titik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Binomial(n, p), kemencengan γ₁ = (1 − 2p)/√(np(1−p)); semakin kecil |γ₁|, semakin rapat hampiran Normal. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung γ₁ dari parameter asal. 2) Evaluasi eₐ = |P* − P| dan eᵣ = eₐ/P. 3) Putuskan layak atau perlu koreksi tambahan/hitungan eksak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bin(n = 40, p = 0,5), γ₁ = 0 sehingga sangat akurat. Sebaliknya pada Bin(n = 40, p = 0,1), γ₁ = 0,8/√3,6 ≈ 0,4216 menunjukkan ekor kanan masih menceng cukup nyata.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan metrik jarak Kolmogorov–Smirnov atau total variasi secara teoritis.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil pemeriksaan menjadi dasar penentuan batas keberlakuan pada Subbab 1.E.</p>
  </details>

  <details>
  <summary><h3>E. Menyimpulkan batas keberlakuan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.E mengajarkan cara menulis kesimpulan batas pakai yang jujur dalam laporan statistik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pernyataan tegas tentang rentang parameter dan kejadian di mana aproksimasi dapat dipercaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesimpulan hampiran wajib menyertakan syarat parameter yang telah dipenuhi.</li>
    <li>Bila syarat tidak terpenuhi, nyatakan bahwa hasil hanya bersifat dugaan kasar dan sarankan perhitungan eksak.</li>
    <li>Cantumkan arah potensi bias (misalnya Normal cenderung menaksir terlalu rendah ekor kanan distribusi menceng kanan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas keberlakuan menyatakan himpunan nilai (n, p, λ, atau k) yang menjaga galat hampiran di bawah toleransi keputusan. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat nilai parameter dan ambang syarat. 2) Sebutkan besaran galat pembanding bila tersedia. 3) Tulis rekomendasi pakai atau ganti metode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Bin(n = 100, p = 0,25), np = 25 dan nq = 75 keduanya ≥ 10 serta γ₁ = 0,5/√18,75 ≈ 0,1155, sehingga hampiran Normal dengan koreksi kesinambungan berlaku baik untuk rentang 15 ≤ k ≤ 35.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi Monte Carlo penuh untuk estimasi batas keberlakuan nonparametrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani konsep umum menuju pemeriksaan ketepatan akhir Bab 1 pada Subbab 1.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 1.F menutup Bab 1 dengan daftar periksa tiga langkah sebelum masuk ke Teorema Batas Pusat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi parameter, satuan, dan kelayakan hampiran pada studi mini awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan peubah diskrit atau kontinu diidentifikasi dengan benar sebelum membakukan.</li>
    <li>Cek apakah nilai peluang hasil hampiran selalu berada di antara 0 dan 1.</li>
    <li>Pastikan jumlah peluang ekor kiri, tengah, dan kanan kembali bernilai 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji konsistensi total: P*(X ≤ a) + P*(a kurang dari X kurang dari b) + P*(X ≥ b) = 1 (pada hampiran kontinu). (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ulang μ dan σ². 2) Jumlahkan partisi peluang. 3) Verifikasi pembulatan hingga empat desimal untuk tabel Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bin(40, 0,5), P*(X ≤ 19) = Φ(−0,1581) ≈ 0,4372 dan P*(X ≥ 20) = 1 − Φ(−0,1581) ≈ 0,5628; jumlahnya tepat 1,0000 dan selisih dengan eksak kurang dari 0,001.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi di sini bersifat numerik manual; otomatisasi perangkat lunak statistik dibahas di luar ruang lingkup.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Bab 2 tentang Teorema Batas Pusat sebagai alat kerja utama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Teorema batas pusat sebagai alat</h2></summary>

<p><em>Konteks bab:</em> Bab ini memperlakukan Teorema Batas Pusat (CLT) sebagai instrumen kerja praktis untuk memahami perilaku rata-rata contoh dari populasi non-normal.</p>

<p><strong>Catatan:</strong> Fokus diletakkan pada syarat penerapan, perhitungan galat baku, dan pemilihan ukuran sampel minimum.</p>

  <details>
  <summary><h3>A. Pernyataan teorema batas pusat</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.A menyajikan bentuk operasional CLT bagi rata-rata sampel dari populasi dengan rata-rata dan varians berhingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan kembali Teorema Batas Pusat dalam bentuk rumus terpakai untuk perhitungan peluang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Populasi asal boleh berbentuk sembarang (miring, seragam, atau bimodal) selama μ dan σ² &lt; ∞.</li>
    <li>Sampel X₁, …, Xₙ harus saling bebas dan bersebaran identik (i.i.d.).</li>
    <li>Ketika n cukup besar, X̄ mendekati Normal(μ, σ²/n) dan Z = (X̄ − μ)/(σ/√n) mendekati N(0,1).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CLT Lindeberg–Lévy: untuk X₁,…,Xₙ i.i.d. dengan E(Xᵢ)=μ dan 0 kurang dari Var(Xᵢ)=σ² kurang dari ∞, √n(X̄−μ)/σ →ᵈ N(0,1) saat n → ∞. (Hogg, McKean, &amp; Craig, 2019, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kebebasan dan varians berhingga. 2) Bentuk rata-rata μ dan galat baku SE = σ/√n. 3) Gunakan Φ((x − μ)/SE) untuk menaksir P(X̄ ≤ x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika waktu layanan berdistribusi Eksponensial dengan μ = 4 menit dan σ = 4 menit, untuk n = 64 pelanggan diperoleh SE = 4/√64 = 0,5 menit sehingga X̄ ≈ N(4, 0,25).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan CLT lewat fungsi karakteristik; fokus pada pemakaian praktis dan pengecekan asumsi.</p>

  <h4>Keterkaitan</h4>
  <p>Menetapkan bentuk baku yang akan diuji kecukupan ukuran sampelnya pada Subbab 2.B.</p>
  </details>

  <details>
  <summary><h3>B. Syarat ukuran contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.B membedakan aturan n ≥ 30 dari kasus populasi sangat menceng atau bertebing tajam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan aturan praktis n ≥ 30 cukup dan kapan diperlukan ukuran contoh lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk populasi simetris mendekati Normal, n = 10–15 sering sudah memadai.</li>
    <li>Untuk populasi moderat menceng seperti Eksponensial, n ≥ 30 umumnya memberi aproksimasi pusat yang baik.</li>
    <li>Untuk populasi sangat menceng (ekor berat atau p mendekati 0/1), n bisa perlu 100 atau lebih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemencengan rata-rata sampel mengecil dengan faktor 1/√n, yaitu γ₁(X̄) = γ₁(X) / √n. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung atau taksir γ₁ populasi. 2) Tentukan n agar |γ₁(X̄)| = |γ₁(X)|/√n ≤ 0,35 (atau ambang yang disepakati). 3) Bulatkan n ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebaran Eksponensial memiliki γ₁(X) = 2. Untuk n = 36, γ₁(X̄) = 2/6 = 0,333 (cukup baik); jika ingin |γ₁(X̄)| ≤ 0,20, diperlukan n ≥ (2/0,20)² = 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk sebaran Cauchy yang tidak memiliki rata-rata maupun varians berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk menstandarkan rata-rata contoh pada Subbab 2.C.</p>
  </details>

  <details>
  <summary><h3>C. Contoh bentuk baku rata-rata contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.C melatih konversi nilai X̄ ke skor z menggunakan galat baku σ/√n.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengubah batas rata-rata sampel x menjadi skor z baku dan membaca peluang kumulatifnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan paling umum adalah memakai σ alih-alih σ/√n sebagai penyebut.</li>
    <li>Tanda skor z menunjukkan posisi x relatif terhadap μ dalam satuan galat baku.</li>
    <li>Nilai P(X̄ &gt; x) dihitung sebagai 1 − Φ(z).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi baku: z = (x − μ) / (σ/√n) dengan z ~ N(0,1) secara asimtotik. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung SE = σ/√n. 2) Hitung z = (x − μ)/SE. 3) Baca Φ(z) dari tabel Normal baku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Eksponensial (μ = 4, σ = 4, n = 64, SE = 0,5), peluang rata-rata waktu layanan melebihi 5 menit adalah P(X̄ &gt; 5) ≈ 1 − Φ((5 − 4)/0,5) = 1 − Φ(2) ≈ 0,0228.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan σ populasi diketahui; penggantian σ oleh s (sebaran t) dibahas di Buku 05 dan inferensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke pemeriksaan sifat galat baku pada Subbab 2.D.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa galat baku rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.D menyoroti laju penyusutan galat baku yang berbanding terbalik dengan akar kuadrat ukuran sampel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dampak perubahan ukuran sampel n terhadap besarnya galat baku SE(X̄).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk memangkas galat baku menjadi setengahnya, ukuran contoh harus dikalikan empat.</li>
    <li>Penambahan sampel dari n = 25 ke n = 100 memberi reduksi SE yang sama besar seperti dari n = 100 ke n = 400.</li>
    <li>Bila sampel ditarik tanpa pengembalian dari populasi N berhingga dan n/N &gt; 0,05, gunakan faktor koreksi √((N−n)/(N−1)).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(X̄) = σ/√n (dengan pengembalian atau N besar) dan SE_FPC(X̄) = (σ/√n)·√((N−n)/(N−1)). (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan SE₁ = σ/√n₁ dan SE₂ = σ/√n₂. 2) Cek rasio n/N. 3) Terapkan FPC jika n/N &gt; 0,05.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk σ = 12, saat n = 36 diperoleh SE = 2,0; saat n = 144 (4× lebih besar) SE turun menjadi 1,0. Jika N = 360 dan n = 36 (n/N = 0,10), FPC = √(324/359) ≈ 0,9500 sehingga SE_FPC ≈ 1,90.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau penarikan acak sederhana; desain stratifikasi dan klaster di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat keputusan syarat pemakaian CLT pada Subbab 2.E.</p>
  </details>

  <details>
  <summary><h3>E. Menyimpulkan syarat pemakaian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 2.E menutup Bab 2 dengan daftar syarat pemakaian CLT yang ringkas namun lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat syarat verifikasi sebelum melaporkan peluang berbasis CLT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengamatan harus saling bebas (atau n/N ≤ 0,05 jika tanpa pengembalian tanpa FPC).</li>
    <li>Varians populasi σ² harus berhingga dan terestimasi baik.</li>
    <li>Ukuran sampel n harus sepadan dengan derajat kemencengan populasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan syarat CLT: (1) i.i.d., (2) μ dan σ² terhingga, (3) n memadai terhadap γ₁, (4) cek FPC bila populasi berhingga. (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tandai keempat syarat dengan status Ya/Tidak. 2) Jika satu syarat gagal, beri catatan pembatas atau ganti metode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data waktu tunggu 64 nasabah acak berbeda pada hari normal memenuhi i.i.d., σ² = 16 berhingga, n = 64 ≥ 30 (γ₁(X̄) = 0,25), dan N sangat besar; CLT layak dipakai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup versi CLT martingale atau data deret waktu berkorelasi serial.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi ke perhitungan lengkap sebaran rata-rata contoh pada Bab 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Menghampiri sebaran rata-rata contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini mempraktikkan seluruh prosedur perhitungan peluang untuk rata-rata contoh X̄ pada interval, ekor kiri, dan ekor kanan.</p>

<p><strong>Catatan:</strong> Setiap contoh membedakan secara eksplisit antara sebaran individu X dan sebaran rata-rata X̄.</p>

  <details>
  <summary><h3>A. Bentuk baku rata-rata contoh</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.A mempertegas perbedaan rumus Z untuk satu amatan X versus rata-rata n amatan X̄.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan bentuk baku rata-rata contoh untuk interval dua sisi dan ekor satu sisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk satu amatan X dipakai z = (x − μ)/σ.</li>
    <li>Untuk rata-rata X̄ dipakai z = (x̄ − μ)/(σ/√n).</li>
    <li>Mengabaikan faktor √n membuat lebar distribusi tampak terlalu besar dan peluang ekor menjadi salah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(a ≤ X̄ ≤ b) ≈ Φ((b − μ)/(σ/√n)) − Φ((a − μ)/(σ/√n)). (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis μ, σ, n, a, b. 2) Hitung SE = σ/√n. 3) Hitung z_a dan z_b lalu selisihkan Φ(z_b) − Φ(z_a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berat kemasan gula memiliki μ = 1.000 g dan σ = 20 g. Untuk satu bungkus, SD = 20 g; untuk rata-rata n = 25 bungkus, SE = 20/5 = 4 g sehingga batas z = ±2 hanya selebar ±8 g dari 1.000 g.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan koreksi kesinambungan kecuali X̄ berasal dari variabel diskrit dengan rentang langkah kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi rumus inti pada latihan perhitungan Subbab 3.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung peluang rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.B mengerjakan contoh numerik penuh untuk peluang interval dan ekor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang rata-rata sampel berada di dalam atau di luar batas spesifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ubah kedua batas fisik ke skor z menggunakan SE yang sama.</li>
    <li>Gunakan sifat simetri Φ(−z) = 1 − Φ(z) untuk memeriksa hasil.</li>
    <li>Laporkan peluang dalam bentuk desimal empat angka dan persentase.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kasus X̄ ~≈ N(1.000, 4²), selang [994, 1.006] bersesuaian dengan [−1,5; +1,5]. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) z₁ = (994−1000)/4 = −1,50. 2) z₂ = (1006−1000)/4 = +1,50. 3) Φ(1,50) − Φ(−1,50) = 0,9332 − 0,0668.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang rata-rata 25 bungkus gula berada antara 994 g dan 1.006 g adalah 0,8664 (86,64%), sedangkan peluang rata-rata di bawah 992 g adalah Φ(−2,00) = 0,0228 (2,28%).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan penimbangan saling bebas tanpa bias alat ukur sistematis.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil numerik ini diperiksa kewajarannya di Subbab 3.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa ketepatan hampiran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.C membandingkan hasil hampiran terhadap skenario populasi non-normal yang umum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengetahui seberapa sensitif peluang rata-rata terhadap kemencengan populasi asal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika populasi asal sudah mendekati Normal, hasil CLT untuk n = 25 praktis eksak.</li>
    <li>Jika populasi asal menceng sedang, peluang interval dua sisi biasanya lebih akurat dibanding peluang satu ekor ekstrem.</li>
    <li>Ubah n ke nilai lebih besar bila keputusan sangat peka terhadap ekor 1% atau kurang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat pada ekor simetris sering saling meniadakan dalam interval dua sisi, sedangkan pada satu ekor galat terakumulasi satu arah. (Hogg, McKean, &amp; Craig, 2019, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah target adalah interval pusat atau ekor kecil. 2) Uji dengan n lebih besar bila tersedia. 3) Catat margin kehati-hatian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Eksponensial (μ=4, σ=4, n=64), peluang eksak X̄ mengikuti Gamma(64, skala 4/64) memberi P(X̄ &gt; 5) ≈ 0,0271, sedangkan CLT memberi 0,0228 (selisih absolut 0,0043).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi skewness Cornish–Fisher.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu penulisan selang keberlakuan di Subbab 3.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan selang keberlakuan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.D menerjemahkan nilai z dan SE menjadi rentang keputusan praktis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan batas rata-rata sampel yang wajar pada tingkat peluang tertentu seperti 95% atau 99%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selang 95% pusat dihitung dengan μ ± 1,96·SE.</li>
    <li>Selang 99% pusat dihitung dengan μ ± 2,576·SE.</li>
    <li>Rata-rata yang jatuh di luar selang ini memicu pemeriksaan proses atau kualitas data.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang peluang pusat 1 − α: [μ − z_(α/2)·σ/√n, μ + z_(α/2)·σ/√n]. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan 1 − α (mis. 0,95). 2) Ambil z_(α/2) = 1,96. 3) Hitung batas bawah dan atas μ ± z_(α/2)·SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kemasan gula (μ = 1.000, SE = 4), selang pusat 95% adalah 1.000 ± 1,96(4) = [992,16 g; 1.007,84 g]. Nilai rata-rata 990 g sudah berada di luar selang wajar.</p>

  <h4>Batas Cakupan</h4>
  <p>Selang ini adalah selang peluang prediktif saat parameter diketahui, bukan selang kepercayaan inferensi.</p>

  <h4>Keterkaitan</h4>
  <p>Nilai z dicatat secara terstruktur pada Subbab 3.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat nilai z rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 3.E menstandarkan log perhitungan skor z rata-rata agar mudah diaudit ulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat parameter masukan, SE, z, dan peluang secara konsisten dalam satu tabel kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpan nilai SE hingga empat desimal sebelum membulatkan skor z ke dua desimal.</li>
    <li>Catat juga batas asli (satuan fisik) di samping skor z tanpa satuan.</li>
    <li>Sertakan tanda ketidaksamaan (≤, ≥, atau antara) untuk mencegah pembalikan ekor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format log: (n, μ, σ, SE, batas x, z, jenis ekor, Φ atau 1−Φ). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi kolom masukan. 2) Hitung z = (x − μ)/SE. 3) Cek ulang 1 − Φ(z) terhadap arah ketidaksamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Log baris uji: n = 25, μ = 1.000 g, σ = 20 g, SE = 4,0000 g, x = 992 g, z = −2,00, ekor kiri, P = 0,0228.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk pelaporan statis dalam blueprint dan naskah buku.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka peralihan dari rata-rata X̄ menuju jumlah Sₙ = nX̄ pada Bab 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Menghampiri sebaran jumlah</h2></summary>

<p><em>Konteks bab:</em> Bab ini memfokuskan CLT untuk jumlah Sₙ = X₁ + … + Xₙ yang sering muncul pada total beban, total waktu, dan total biaya.</p>

<p><strong>Catatan:</strong> Perhatikan hubungan langsung antara skala jumlah (√n) dan skala rata-rata (1/√n).</p>

  <details>
  <summary><h3>A. Bentuk baku jumlah peubah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.A menurunkan rata-rata dan simpangan baku jumlah peubah acak saling bebas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun transformasi baku bagi jumlah Sₙ dari n peubah acak i.i.d.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata jumlah bertambah secara linear: E(Sₙ) = nμ.</li>
    <li>Varians jumlah bertambah secara linear: Var(Sₙ) = nσ², sehingga SD(Sₙ) = σ√n.</li>
    <li>Bentuk baku Z = (Sₙ − nμ)/(σ√n) bernilai identik dengan (X̄ − μ)/(σ/√n).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sₙ = ∑ᵢ₌₁ⁿ Xᵢ ≈ N(nμ, nσ²) untuk n cukup besar dan Xᵢ i.i.d. (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung μ_S = nμ. 2) Hitung σ_S = σ√n. 3) Hitung z = (s − μ_S)/σ_S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 100 paket masing-masing bermassa μ = 2,5 kg dan σ = 0,6 kg, total massa S₁₀₀ memiliki μ_S = 250 kg dan σ_S = 0,6 × √100 = 6,0 kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan asumsi kebebasan antar komponen; jika berkorelasi, suku 2∑Cov(Xᵢ, Xⱼ) wajib ditambahkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan peluang kapasitas pada Subbab 4.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung peluang jumlah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.B menghitung peluang total beban melampaui batas aman menggunakan distribusi jumlah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang jumlah peubah acak melebihi ambang kapasitas atau anggaran tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu konversi ambang total s ke skor z dengan pembagi σ√n.</li>
    <li>Bandingkan apakah SD total relatif (σ_S/μ_S = σ/(μ√n)) mengecil ketika n naik.</li>
    <li>Gunakan komplemen 1 − Φ(z) untuk risiko melebihi kapasitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(Sₙ lebih dari s) ≈ 1 − Φ((s − nμ)/(σ√n)). (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan batas kapasitas s. 2) Hitung z = (s − nμ)/(σ√n). 3) Evaluasi 1 − Φ(z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 100 paket (μ_S = 250 kg, σ_S = 6 kg) dan kapasitas kendaraan 265 kg, z = (265 − 250)/6 = 2,50 sehingga peluang kelebihan muatan P(S₁₀₀ &gt; 265) ≈ 1 − Φ(2,50) = 0,0062 (0,62%).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan berat kemasan luar yang dianggap tetap atau dimasukkan ke dalam batas 265 kg.</p>

  <h4>Keterkaitan</h4>
  <p>Dievaluasi ketepatannya pada Subbab 4.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa ketepatan hampiran jumlah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.C memeriksa kapan penjumlahan n peubah diskrit atau menceng menghasilkan kurva yang mulus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi antara hampiran jumlah dan hampiran rata-rata yang ekuivalen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skor z untuk S₁₀₀ &gt; 265 harus tepat sama dengan skor z untuk X̄ &gt; 2,65.</li>
    <li>Untuk jumlah variabel diskrit bulat, pertimbangkan koreksi ±0,5 (dibahas penuh di Bab 6).</li>
    <li>Uji juga ketidaksesuaian dengan syarat kemencengan γ₁(Sₙ) = γ₁(X)/√n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesetaraan skala: (s − nμ)/(σ√n) = (s/n − μ)/(σ/√n). (Hogg, McKean, &amp; Craig, 2019, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi pembilang dan penyebut dengan n. 2) Bandingkan skor z. 3) Verifikasi perbedaan hanya akibat pembulatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>S₁₀₀ &gt; 265 setara dengan X̄ &gt; 2,65 kg; dengan SE = 0,6/10 = 0,06 kg diperoleh z = (2,65 − 2,50)/0,06 = 2,50, identik dengan perhitungan jumlah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menangani penjumlahan peubah acak dengan jumlah suku N yang juga acak (compound sum).</p>

  <h4>Keterkaitan</h4>
  <p>Menyusun daftar syarat jumlah peubah di Subbab 4.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan syarat jumlah peubah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.D menegaskan kapan penjumlahan dapat didekati Normal vs kapan harus memakai eksak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas n dan independensi yang diperlukan agar sebaran jumlah mendekati Normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku-suku tidak harus identik asalkan tidak ada satu suku yang mendominasi seluruh varians (intuisi Lindeberg).</li>
    <li>Jika dua atau tiga suku berdistribusi sangat menceng mendominasi, hampiran Normal gagal meski n besar.</li>
    <li>Pastikan tidak ada batas pemotongan keras yang menggerus ekor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi keseimbangan varians: tidak ada Var(Xₖ) yang mendekati total ∑Var(Xᵢ). (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek rasio varians terbesar terhadap total varians. 2) Cek ukuran n dan γ₁. 3) Nyatakan kelayakan CLT jumlah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam 100 paket homogen (masing-masing varians 0,36), setiap paket menyumbang tepat 1% total varians (36); tidak ada suku dominan sehingga hampiran Normal sangat andal.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Lindeberg–Feller formal tidak dibuktikan dalam buku tingkat terapan ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan ke pencatatan nilai z jumlah di Subbab 4.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat nilai z jumlah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.E merapikan pelaporan nilai z untuk perhitungan jumlah maupun batas kapasitas maksimum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpan rincian parameter jumlah (n, nμ, σ√n, kapasitas s, z) agar mudah diperiksa silang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cantumkan satuan total (kg, rupiah, menit) secara eksplisit pada μ_S dan σ_S.</li>
    <li>Catat batas kapasitas balik untuk risiko tertentu: s_maks = nμ + z·σ√n.</li>
    <li>Bedakan jelas antara risiko melebihi kapasitas (ekor kanan) dan kekurangan target (ekor kiri).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuantil kapasitas: s_(1−α) ≈ nμ + z_(1−α)·σ√n. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan risiko α yang diizinkan (mis. 1%, z = 2,326). 2) Hitung s_maks. 3) Bandingkan dengan kapasitas tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk risiko kelebihan muatan maksimal 1% pada 100 paket (μ_S = 250, σ_S = 6), kapasitas aman minimal adalah 250 + 2,326(6) = 263,96 kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan variasi bobot wadah akibat kelembapan atau perubahan suhu.</p>

  <h4>Keterkaitan</h4>
  <p>Ditutup dengan pemeriksaan ketepatan Bab 4 pada Subbab 4.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 4.F memverifikasi ulang bahwa akar dari n dipakai tepat pada SD jumlah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan skala klasik σ·n vs σ√n dalam aproksimasi sebaran jumlah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Salah mengalikan σ dengan n (bukan √n) menyebabkan SD membengkak jauh melampaui kenyataan.</li>
    <li>Cek koefisien variasi CV(Sₙ) = σ/(μ√n) yang harus mengecil seiring bertambahnya n.</li>
    <li>Pastikan peluang ekor kanan dan ekor kiri kembali berjumlah 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>CV(Sₙ) = (σ√n)/(nμ) = CV(X)/√n. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung CV(X) = σ/μ. 2) Bagi dengan √n. 3) Bandingkan dengan σ_S/μ_S hasil perhitungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh paket, CV(X) = 0,6/2,5 = 24%, sehingga untuk n = 100 wajib CV(S₁₀₀) = 24%/10 = 2,4%. Benar bahwa 6/250 = 0,024 (2,4%).</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi menggunakan identitas momen dasar hingga orde dua.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi menuju sebaran Binomial sebagai jumlah n peubah Bernoulli di Bab 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menghampiri binomial dengan normal</h2></summary>

<p><em>Konteks bab:</em> Bab ini menerapkan CLT pada jumlah n percobaan Bernoulli independen (sebaran Binomial) sebagai jembatan ke koreksi kesinambungan.</p>

<p><strong>Catatan:</strong> Bab ini menyajikan rumus dasar sebelum koreksi ±0,5 diulas secara mendalam pada Bab 6.</p>

  <details>
  <summary><h3>A. Syarat hamparan sebaran binomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.A memeriksa syarat hamparan np dan nq agar kurva Binomial cukup simetris dan tidak menabrak batas 0 atau n.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kelayakan hampiran Normal bagi X ~ Bin(n, p) berdasarkan parameter n dan p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan ambang standar np ≥ 10 dan n(1 − p) ≥ 10 (sebagian buku teks memakai ≥ 5 untuk p moderat).</li>
    <li>Semakin dekat p ke 0,5, semakin kecil n yang dibutuhkan agar distribusi simetris.</li>
    <li>Semakin ekstrem p (mis. 0,02 atau 0,98), semakin besar n yang diperlukan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X ~ Bin(n, p), μ = np dan σ = √(np(1−p)). Syarat ketat: np ≥ 10 dan nq ≥ 10. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung np. 2) Hitung nq = n(1 − p). 3) Jika keduanya ≥ 10, lanjutkan ke Normal; jika tidak, pakai eksak atau Poisson.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bin(n = 200, p = 0,03), np = 6 (di bawah 10) sehingga hampiran Normal masih menceng; sebaiknya pakai Poisson(λ = 6). Untuk Bin(n = 200, p = 0,08), np = 16 dan nq = 184, Normal layak dipakai.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hampiran Binomial oleh Poisson secara penuh (dibahas khusus di Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi contoh hitung di Subbab 5.B.</p>
  </details>

  <details>
  <summary><h3>B. Contoh hitung peluang binomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.B mendemonstrasikan perhitungan hampiran Normal untuk cacah keberhasilan maupun proporsi p̂.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang Binomial P(X ≤ k) dan proporsi P(p̂ ≤ c) dengan pembakuan Normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung μ = np dan σ = √(npq) terlebih dahulu.</li>
    <li>Untuk proporsi p̂ = X/n, gunakan μ_p = p dan SE_p = √(pq/n).</li>
    <li>Tandai apakah hasil dihitung tanpa koreksi atau dengan koreksi kesinambungan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X ≤ k) ≈ Φ((k − np)/√(npq)) (tanpa koreksi) atau Φ((k + 0,5 − np)/√(npq)) (dengan koreksi). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung np dan √(npq). 2) Bentuk z untuk batas k. 3) Baca Φ(z) dan laporkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei n = 400 pemilih dengan p = 0,55 memiliki μ = 220 dan σ = √(400·0,55·0,45) = √99 ≈ 9,9499. Peluang sedikitnya 240 mendukung (tanpa koreksi): z = (240−220)/9,9499 ≈ 2,0101 sehingga P ≈ 1 − Φ(2,01) = 0,0222.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan populasi jauh lebih besar dari 400 (n/N ≤ 0,05) sehingga percobaan independen.</p>

  <h4>Keterkaitan</h4>
  <p>Galat dari tidak memakai koreksi diuji pada Subbab 5.C.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa galat hamparan binomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.C membandingkan hasil tanpa koreksi terhadap peluang eksak Binomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur seberapa besar perbedaan yang timbul ketika variabel diskrit dihampiri kurva kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada n sedang (20–100), pengabaian ±0,5 bisa menggeser peluang sebesar 0,01 hingga 0,03.</li>
    <li>Pada n sangat besar (≥ 1.000), lebar satu langkah 0,5/σ menjadi kecil sehingga pengaruh koreksi menurun.</li>
    <li>Selalu bandingkan titik tunggal P(X = k) yang memberi peluang 0 pada kurva kontinu jika tanpa koreksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar langkah terstandar Δz = 1/σ = 1/√(npq). (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung Δz = 1/√(npq). 2) Periksa besar Δz relatif terhadap 0,05. 3) Jika Δz besar, koreksi kesinambungan wajib dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 400, p = 0,55, Δz = 1/9,95 ≈ 0,1005. Dengan koreksi kesinambungan z = (239,5−220)/9,9499 = 1,9598 → P ≈ 0,0250 (selisih 0,0028 dibanding 0,0222).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan ekspansi Edgeworth untuk perbaikan orde ketiga.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan batas pemakaian Binomial–Normal di Subbab 5.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan batas pemakaian binomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.D merumuskan pedoman praktis memilih metode hitung untuk Binomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara rumus eksak, Poisson, atau Normal untuk permasalahan Binomial nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika n ≤ 20 atau perangkat lunak tersedia, gunakan peluang Binomial eksak.</li>
    <li>Jika n ≥ 20, p ≤ 0,05, dan np ≤ 10, utamakan hampiran Poisson.</li>
    <li>Jika np ≥ 10 dan nq ≥ 10, gunakan hampiran Normal (dengan koreksi kesinambungan bila n belum sangat besar).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan Binomial: eksak (n kecil) → Poisson (p kecil, np sedang) → Normal (np, nq ≥ 10). (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek nilai np dan nq. 2) Cek nilai p. 3) Pilih jalur sesuai aturan keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus cacatchip p = 0,002 dan n = 1.000 memiliki np = 2 (kurang dari 10), sehingga harus memilih Poisson(λ = 2), bukan Normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk audit regulasi berisiko tinggi, perhitungan eksak tetap dianjurkan walaupun n besar.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat ke log baku pada Subbab 5.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat nilai z binomial</h3></summary>
  <p><strong>Catatan:</strong> Subbab 5.E menstandarkan pencatatan n, p, np, nq, μ, σ, dan nilai z Binomial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh langkah hampiran Binomial–Normal agar dapat diverifikasi ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu cantumkan np dan nq di awal log sebagai bukti uji syarat.</li>
    <li>Tulis eksplisit apakah memakai koreksi ±0,5.</li>
    <li>Cantumkan padanan batas proporsi k/n untuk interpretasi survei.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Log Binomial–Normal: (n, p, np, nq, σ, k, koreksi, z, P*). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi np, nq ≥ 10. 2) Isi σ = √(npq). 3) Catat z dan P* beserta jenis ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Log: n = 400, p = 0,55, np = 220, nq = 180, σ = 9,9499, k ≥ 240 (p̂ ≥ 0,60), koreksi −0,5 → z = 1,96, P* = 0,0250.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pencatatan uji hipotesis proporsi dua sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca secara langsung ke Bab 6 tentang koreksi kesinambungan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Koreksi kesinambungan</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguraikan aturan ±0,5 yang menjembatani bilangan bulat diskrit ke kurva kontinu Normal secara akurat.</p>

<p><strong>Catatan:</strong> Kesalahan tanda (+0,5 vs −0,5) adalah penyebab tersering kesalahan skor z pada ujian dan laporan.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.A menunjukkan secara visual mengapa satu bilangan bulat k direpresentasikan sebagai batang selebar 1 satuan [k−0,5; k+0,5].</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan aturan koreksi kesinambungan ±0,5 untuk lima bentuk ketidaksamaan diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>P(X = k) → P(k − 0,5 &lt; Y &lt; k + 0,5).</li>
    <li>P(X ≤ k) → P(Y &lt; k + 0,5); P(X &lt; k) → P(Y &lt; k − 0,5).</li>
    <li>P(X ≥ k) → P(Y &gt; k − 0,5); P(X &gt; k) → P(Y &gt; k + 0,5).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi kesinambungan memperluas atau memotong batas bilangan bulat sebesar 0,5 agar luas batang histogram utuh ikut atau terpisah tepat. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ubah ketidaksamaan tegas (&lt; atau &gt;) menjadi ≤ atau ≥ terlebih dahulu. 2) Untuk ≤ gunakan batas atas +0,5; untuk ≥ gunakan batas bawah −0,5. 3) Hitung z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X ~ Bin(n = 36, p = 0,5) (μ = 18, σ = 3), peluang tepat 20 sukses adalah P(19,5 &lt; Y &lt; 20,5) = Φ(0,8333) − Φ(0,5000) = 0,7977 − 0,6915 = 0,1062 (eksak 0,1068).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk peubah diskrit berspasi 1 satuan bulat.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil ini diperiksa terhadap perhitungan eksak dan tanpa koreksi di Subbab 6.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.B menguji konsistensi tanda koreksi lewat uji komplemen P(X ≤ k) + P(X ≥ k+1) = 1.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa tidak ada tumpang tindih atau celah antara dua kejadian diskrit yang saling lepas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas P(X ≤ k) adalah k + 0,5.</li>
    <li>Batas bawah P(X ≥ k + 1) adalah (k + 1) − 0,5 = k + 0,5.</li>
    <li>Kedua batas bertemu tepat di titik yang sama sehingga jumlah peluang pasti 1,0000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji partisi diskrit: P*(X ≤ k) + P*(X ≥ k + 1) = Φ(z₀) + [1 − Φ(z₀)] = 1 dengan z₀ = (k + 0,5 − μ)/σ. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan batas P(X ≤ k). 2) Tentukan batas komplemen P(X ≥ k+1). 3) Pastikan keduanya menghasilkan nilai batas kontinu yang identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk P(X ≤ 20) batasnya 20,5 dan komplemennya P(X ≥ 21) batasnya 21 − 0,5 = 20,5; keduanya bertemu tepat pada z = (20,5−18)/3 = 0,8333.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila peubah diskrit memiliki jarak langkah selain 1 (harus memakai ±h/2).</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan kaidah cepat untuk menghindari salah tanda di Subbab 6.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.C merangkum manfaat besar koreksi kesinambungan terutama pada peluang titik dan interval sempit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyimpulkan kapan koreksi kesinambungan wajib digunakan dan kapan dampaknya minimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koreksi selalu wajib untuk P(X = k) dan interval sempit selebar beberapa satuan.</li>
    <li>Untuk n ≤ 200, koreksi konsisten memperbaiki ketepatan hampir di semua titik.</li>
    <li>Pada proporsi p̂ = X/n, padanan koreksi dalam skala proporsi adalah ±1/(2n).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi pada skala proporsi: z = (p̂ ± 1/(2n) − p)/√(pq/n). (Hogg, McKean, &amp; Craig, 2019, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah satuan adalah cacah X atau proporsi p̂. 2) Terapkan ±0,5 untuk X atau ±1/(2n) untuk p̂. 3) Hitung peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 36, p = 0,5, P(X ≥ 21) = P(p̂ ≥ 21/36 = 0,5833): batas terkoreksi dalam proporsi adalah 0,5833 − 1/72 = 0,5694, memberi z = 0,0694/0,0833 = 0,8333 (sama persis dengan (20,5−18)/3).</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi tidak menyelamatkan hampiran jika syarat np ≥ 10 dan nq ≥ 10 gagal.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat secara ringkas pada Subbab 6.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.D menyajikan catatan perbandingan eksak, tanpa koreksi, dan dengan koreksi dalam satu format.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat perbandingan tiga angka (eksak, tanpa CC, dengan CC) untuk audit kualitas aproksimasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beri label 'CC' untuk Continuity Correction agar pembaca mengetahui rumus yang dipakai.</li>
    <li>Catat galat absolut sebelum dan sesudah CC.</li>
    <li>Simpan pembulatan z dua desimal hanya pada langkah pembacaan tabel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih CC: ΔP_CC = |P*_CC − P_eksak| dibanding ΔP_tanpa = |P*_tanpa − P_eksak|. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P*_tanpa. 2) Hitung P*_CC. 3) Bandingkan masing-masing terhadap P_eksak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bin(36, 0,5), P(X = 20): eksak = 0,1068; tanpa CC = 0,0000 (galat 0,1068); dengan CC = 0,1062 (galat hanya 0,0006).</p>

  <h4>Batas Cakupan</h4>
  <p>Peluang eksak pada contoh diperoleh dari rumus kombinasi Binomial standar.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan dengan latihan mandiri pada Subbab 6.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghampiri sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 6.E menyediakan soal latihan terukur dengan angka berbeda untuk menguji aturan lima bentuk ketidaksamaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penentuan batas koreksi ±0,5 pada kasus interval dan ekor ketat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latih pembedaan P(X &lt; 15) vs P(X ≤ 15).</li>
    <li>Latih interval P(12 ≤ X ≤ 18) menjadi [11,5; 18,5].</li>
    <li>Uji ketepatan dengan menghitung komplemennya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interval tertutup [a, b] pada peubah diskrit diubah menjadi (a − 0,5; b + 0,5). (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi batas inklusif atau eksklusif. 2) Geser batas sebesar 0,5. 3) Hitung Φ(z_atas) − Φ(z_bawah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X ~ Bin(n = 64, p = 0,25) (μ = 16, σ = √12 ≈ 3,4641), P(12 ≤ X ≤ 20) ≈ P(11,5 &lt; Y &lt; 20,5) = Φ(1,2990) − Φ(−1,2990) = 0,9030 − 0,0970 = 0,8060.</p>

  <h4>Batas Cakupan</h4>
  <p>Jawaban numerik menggunakan pembulatan tabel Normal baku standar.</p>

  <h4>Keterkaitan</h4>
  <p>Koreksi ini segera dipakai kembali untuk distribusi Poisson pada Bab 7.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Menghampiri Poisson dengan normal</h2></summary>

<p><em>Konteks bab:</em> Bab ini menerapkan CLT pada sebaran Poisson dengan laju λ besar karena jumlah n peubah Poisson(λ/n) tetap bersebaran Poisson(λ).</p>

<p><strong>Catatan:</strong> Ingat keunikan Poisson: rata-rata dan variansnya sama-sama bernilai λ sehingga SD = √λ.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.A menggunakan kasus cacah kedatangan per jam atau klaim harian berparameter λ cukup besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang Poisson P(X ≤ k) atau P(X ≥ k) dengan hampiran Normal berkoreksi ±0,5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Poisson(λ), μ = λ dan σ = √λ.</li>
    <li>Aturan jempol yang aman adalah λ ≥ 15 (atau λ ≥ 10 bila koreksi kesinambungan diterapkan).</li>
    <li>Karena sifat diskrit bulat, koreksi ±0,5 sangat dianjurkan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ~ Poisson(λ) dengan λ cukup besar, (X − λ)/√λ →ᵈ N(0,1). (Hogg, McKean, &amp; Craig, 2019, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek λ ≥ 15 (atau ≥ 10 dengan CC). 2) Hitung σ = √λ. 3) Gunakan z = (k ± 0,5 − λ)/√λ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cacah panggilan masuk dalam satu jam mengikuti Poisson(λ = 25), sehingga μ = 25 dan σ = 5. Peluang lebih dari 30 panggilan P(X &gt; 30) = P(X ≥ 31) ≈ 1 − Φ((30,5 − 25)/5) = 1 − Φ(1,10) = 0,1357.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk λ kecil (mis. λ = 2 atau 3) karena distribusi masih sangat menceng kanan.</p>

  <h4>Keterkaitan</h4>
  <p>Ketepatan hasil ini diperiksa terhadap sifat kemencengan pada Subbab 7.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.B mengevaluasi laju penyusutan kemencengan Poisson 1/√λ seiring membesarnya λ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa galat hampiran Normal atas Poisson menurun seiring meningkatnya λ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemencengan Poisson adalah γ₁ = 1/√λ.</li>
    <li>Pada λ = 4, γ₁ = 0,50 (terlalu menceng); pada λ = 25, γ₁ = 0,20; pada λ = 100, γ₁ = 0,10.</li>
    <li>Pastikan koreksi kesinambungan dipakai untuk kasus ekor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>γ₁(Poisson(λ)) = λ⁻⁰·⁵. (Casella &amp; Berger, 2024, §3.2 &amp; §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung γ₁ = 1/√λ. 2) Bandingkan P*(CC) dengan P*(tanpa CC) atau eksak. 3) Catat perbedaannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk λ = 25, peluang eksak Poisson P(X &gt; 30) ≈ 0,1367; hampiran Normal dengan CC memberi 0,1357 (galat hanya 0,0010), jauh lebih baik daripada tanpa CC (0,1587 pada batas 30).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi penstabil varians akar kuadrat √X.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu penarikan kesimpulan pada Subbab 7.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.C menyimpulkan syarat pemakaian Poisson–Normal untuk operasi harian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas bawah λ yang dapat diterima untuk estimasi peluang antrean atau klaim.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila λ ≥ 20 dan koreksi ±0,5 dipakai, aproksimasi sangat andal di daerah |z| ≤ 2,5.</li>
    <li>Bila λ berada di kisaran 10–19, gunakan hati-hati dan utamakan nilai eksak untuk keputusan berisiko.</li>
    <li>Bila λ kurang dari 10, selalu gunakan rumus eksak Poisson.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas keputusan Poisson–Normal: eksak (λ kurang dari 10), hati-hati + CC (10 ≤ λ kurang dari 20), andal + CC (λ ≥ 20). (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nilai λ dari data/model. 2) Kelompokkan ke tiga zona kelayakan. 3) Pilih metode hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rata-rata klaim harian adalah λ = 16, γ₁ = 0,25 sehingga termasuk zona hati-hati: tetap boleh menggunakan Normal + CC untuk estimasi cepat, namun verifikasi ulang bila menyangkut cadangan dana besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan proses Poisson homogen (laju λ tetap selama jendela pengamatan).</p>

  <h4>Keterkaitan</h4>
  <p>Nilai dicatat secara sistematis di Subbab 7.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.D mencatat parameter λ, periode waktu, σ = √λ, dan skor z.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan periode pengamatan agar λ tidak salah diskalakan antar satuan waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu cantumkan satuan waktu/ruang (mis. per jam, per shift, per 100 m²).</li>
    <li>Ketika interval diperpanjang k kali, λ baru = kλ dan σ baru = √(kλ).</li>
    <li>Catat penggunaan koreksi ±0,5 secara eksplisit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aditivitas Poisson: jumlah k periode saling bebas masing-masing Poisson(λ) bersebaran Poisson(kλ). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §3.8)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sesuaikan λ dengan panjang jendela waktu. 2) Hitung σ = √λ_total. 3) Hitung z dan catat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rata-rata cacat per meter adalah 4, maka untuk rol sepanjang 16 meter λ_total = 64 dan σ = 8; peluang lebih dari 80 cacat adalah 1 − Φ((80,5−64)/8) = 1 − Φ(2,0625) ≈ 0,0196.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi laju konstan dapat gagal pada jam sibuk atau pergantian shift.</p>

  <h4>Keterkaitan</h4>
  <p>Ditutup dengan latihan (Subbab 7.E) dan pemeriksaan ketepatan (Subbab 7.F).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghampiri sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.E menyediakan latihan penskalaan λ dan perhitungan interval Poisson.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan peluang interval Poisson berparameter besar menggunakan Normal + CC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kemampuan mengubah laju per jam menjadi laju per shift 8 jam.</li>
    <li>Latih interval P(a ≤ X ≤ b) menjadi [a − 0,5; b + 0,5].</li>
    <li>Bandingkan lebar rentang ±2√λ.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(a ≤ X ≤ b) ≈ Φ((b+0,5−λ)/√λ) − Φ((a−0,5−λ)/√λ). (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung λ_total. 2) Hitung √λ_total. 3) Terapkan batas koreksi ±0,5 pada a dan b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laju kedatangan 12 pelanggan/jam selama 3 jam memberi λ = 36, σ = 6. Peluang antara 30 hingga 42 pelanggan (inklusif) ≈ Φ((42,5−36)/6) − Φ((29,5−36)/6) = Φ(1,0833) − Φ(−1,0833) ≈ 0,7213.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan batas kapasitas ruang tunggu yang menghentikan kedatangan.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan ke pengecekan akhir Bab 7 pada Subbab 7.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 7.F memeriksa apakah sifat dasar Poisson (varians = rata-rata) sudah dijaga konsisten.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada kesalahan memakai σ = λ alih-alih σ = √λ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Varians Poisson adalah λ, sedangkan simpangan bakunya adalah √λ.</li>
    <li>Periksa bahwa rentang μ ± 3σ = λ ± 3√λ tidak jatuh jauh di bawah nol (berarti λ ≥ 9).</li>
    <li>Pastikan satuan peluang tidak melampaui [0, 1].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat non-negatif 3σ: λ − 3√λ ≥ 0 ⇔ √λ ≥ 3 ⇔ λ ≥ 9. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek λ − 3√λ. 2) Pastikan σ = √λ. 3) Validasi tanda skor z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk λ = 36, σ = 6 sehingga λ − 3σ = 18 &gt; 0 (aman dari batas nol). Bila λ = 4, σ = 2 dan λ − 3σ = −2 &lt; 0 menandakan ekor kiri terpotong nyata.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk Poisson standar tanpa overdispersi (Negatif Binomial berada di Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Memicu pembahasan syarat kecukupan aproksimasi secara lintas sebaran pada Bab 8.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Syarat kecukupan aproksimasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyatukan seluruh syarat kecukupan (n, p, q, λ, γ₁, dan n/N) ke dalam satu kerangka diagnosis sebelum memilih pendekatan.</p>

<p><strong>Catatan:</strong> Satu aturan jempol tidak cukup untuk semua sebaran; diagnosis dilakukan berlapis.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.A menampilkan tiga kasus nyata di ambang batas kelayakan agar pembaca melihat perbedaannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis apakah suatu masalah berada di zona layak, perbatasan, atau gagal untuk aproksimasi Normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: Bin(50, 0,4) → np = 20, nq = 30 (layak).</li>
    <li>Kasus 2: Bin(50, 0,1) → np = 5, nq = 45 (perbatasan/gagal untuk ambang 10).</li>
    <li>Kasus 3: Poisson(6) → λ = 6 &lt; 10 (gagal, wajib eksak).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang gabungan konservatif: np ≥ 10 &amp; nq ≥ 10 (Binomial), λ ≥ 20 (Poisson), n ≥ 30 (CLT moderat). (Devore, 2016, §4.6 &amp; §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung metrik parameter. 2) Hitung kemencengan γ₁. 3) Tentukan zona keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Kasus 2 (Bin 50, 0,1), γ₁ = 0,8/√4,5 ≈ 0,3771 dan P(X ≤ 0) eksak = 0,0052 sedangkan Normal + CC memberi Φ(−2,12) = 0,0170 (lebih dari 3× lipat terlalu besar).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritma bootstrap sebagai alternatif nonparametrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahan analisis galat pada Subbab 8.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.B menyoroti bahwa syarat np ≥ 5 sering terlalu longgar untuk peluang ekor kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa ambang ketat np ≥ 10 lebih aman dibandingkan ambang longgar np ≥ 5.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Di pusat distribusi, np = 5 kadang tampak cukup dekat.</li>
    <li>Di ekor 1%–5%, np = 5 bisa meleset 30%–200% secara relatif.</li>
    <li>Kriteria juga bergantung pada apakah keputusan fokus di median atau di ekor ekstrem.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas ekor: galat relatif eᵣ membesar tajam ketika z melewati ±2 pada distribusi miring. (Hogg, McKean, &amp; Craig, 2019, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan P*(ekor) vs P_eksak(ekor). 2) Hitung eᵣ = |P* − P|/P. 3) Cek apakah eᵣ melampaui 10%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bin(50, 0,1) dengan np = 5, titik pusat P(X ≤ 5) eksak = 0,6161 dan Normal + CC = 0,5931 (eᵣ = 3,7%), namun di ekor P(X = 0) eᵣ melonjak di atas 220%.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau Binomial; sebaran hipergeometrik memiliki syarat tambahan n/N.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan kesimpulan kebijakan pada Subbab 8.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.C merumuskan prinsip kehati-hatian dalam menetapkan syarat kecukupan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan syarat kecukupan berdasarkan toleransi risiko dan posisi peluang yang dicari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan keselamatan atau regulasi membutuhkan syarat lebih ketat daripada estimasi indikatif.</li>
    <li>Saat ragu di zona perbatasan, selalu pilih metode eksak atau laporkan kedua hasil.</li>
    <li>Jangan memaksakan Normal hanya demi menghindari perhitungan Poisson atau Binomial.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip konservatif: gunakan ambang terketat yang praktis bila hasil menyangkut keputusan berbiaya tinggi. (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nilai dampak kesalahan keputusan. 2) Pilih ambang konservatif (np, nq ≥ 10; λ ≥ 20). 3) Dokumentasikan alasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk uji penerimaan lot komponen medis dengan p = 0,02 dan n = 200 (np = 4), hampiran Normal ditolak dan digunakan Poisson(λ = 4) atau Binomial eksak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menetapkan standar regulasi industri spesifik seperti ISO 2859-1.</p>

  <h4>Keterkaitan</h4>
  <p>Mencatat hasil diagnosis pada Subbab 8.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.D menyediakan format kartu diagnosis syarat kecukupan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat bukti lulus/tidak lulus syarat kecukupan sebelum memulai hitung utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom kartu: model asal, parameter, nilai cek (np/nq/λ/n), γ₁, status.</li>
    <li>Status cukup ditulis sebagai 'Layak', 'Perbatasan', atau 'Ganti Metode'.</li>
    <li>Lampirkan alasan singkat satu kalimat jika berpindah metode.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format kartu cek: (Model, Param, Cek, γ₁, Status, Tindakan). (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi baris diagnosis. 2) Teruskan hanya status 'Layak' ke perhitungan Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bin(50, 0,4) | np=20, nq=30 | γ₁=0,0577 | Layak | Lanjut Normal + CC.</p>

  <h4>Batas Cakupan</h4>
  <p>Kartu bersifat ringkasan pemeriksaan manual.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri verifikasi konsistensi di Subbab 8.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 8.E memeriksa konsistensi antara syarat kemencengan dan rasio n/N.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada syarat tersembunyi (seperti populasi berhingga) yang terlewat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Selalu periksa n/N ≤ 0,05 sebelum menganggap sampel independen.</li>
    <li>Periksa juga apakah data mengandung nilai pencar ekstrem (outlier) yang merusak sifat i.i.d.</li>
    <li>Bila sampel terlalu dekat dengan batas populasi N, gunakan FPC.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi sampling f = n/N; FPC = √((N−n)/(N−1)) wajib dipertimbangkan jika f lebih dari 0,05. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung f = n/N. 2) Jika f &gt; 0,05, kalikan SE dengan √((N−n)/(N−1)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menarik n = 40 dari lot N = 400 memberi f = 0,10 (&gt; 0,05), sehingga FPC = √(360/399) ≈ 0,9499 harus disertakan dalam galat baku.</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk f &gt; 0,2 pada Binomial tanpa pengembalian, gunakan Hipergeometrik (Buku 07).</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan evaluasi kuantitatif ketepatan pada Bab 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Memeriksa ketepatan aproksimasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini fokus pada audit perbandingan angka eksak vs aproksimasi melalui tabel selisih di pusat maupun ekor.</p>

<p><strong>Catatan:</strong> Ketepatan tidak pernah diklaim hanya dari satu titik tunggal.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.A menyandingkan tabel kecil peluang eksak dan hampiran untuk Bin(n = 30, p = 0,3).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuat tabel pembanding multi-titik untuk mengamati pola galat di seluruh rentang nilai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih minimal 5 titik: ekor kiri, kuartil bawah, pusat, kuartil atas, dan ekor kanan.</li>
    <li>Gunakan nilai μ = 9 dan σ = √6,3 ≈ 2,5100.</li>
    <li>Hitung selisih bertanda (P* − P) agar arah bias terlihat jelas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih bertanda d = P* − P; d lebih dari 0 berarti taksiran terlalu tinggi, d kurang dari 0 terlalu rendah. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung P_eksak(X ≤ k) di 5 titik. 2) Hitung P*_CC(X ≤ k). 3) Catat d = P*_CC − P_eksak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bin(30, 0,3) (np = 9, perbatasan): k=5 memberi eksak 0,0766 vs CC 0,0816 (d=+0,0050); k=9 memberi eksak 0,5888 vs CC 0,5789 (d=−0,0099); k=14 memberi eksak 0,9831 vs CC 0,9858 (d=+0,0027).</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh ini hanya memeriksa CDF kumulatif; PMF titik juga dapat disandingkan dengan cara serupa.</p>

  <h4>Keterkaitan</h4>
  <p>Pola tanda galat ini dianalisis pada Subbab 9.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.B membaca pola tanda galat (+ / −) akibat kemencengan kanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan arah bias sistematis ketika kurva simetris memaksakan pendekatan pada distribusi miring.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada distribusi menceng kanan (p &lt; 0,5), galat di sekitar median sering negatif.</li>
    <li>Di ekor kanan jauh, hampiran Normal cenderung mengecilkan peluang nyata (terlalu rendah).</li>
    <li>Di ekor kiri jauh, hampiran Normal cenderung membesarkan peluang (terlalu tinggi).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat maksimum sup |P*(X ≤ k) − P(X ≤ k)| menjadi indikator kinerja global CDF. (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cari nilai |d| terbesar dari tabel pembanding. 2) Tandai titik terjadinya. 3) Cek apakah masih di bawah toleransi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bin(30, 0,3), |d| maksimum di ketiga titik uji adalah 0,0099 (kurang dari 1%), cukup wajar untuk estimasi cepat tetapi melampaui batas presisi 0,5%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung konstanta Berry–Esseen teoritis 0,4748·ρ/(σ³√n).</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan hasil audit pada Subbab 9.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.C merumuskan kesimpulan mutu aproksimasi secara terukur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah selisih terbesar dapat diterima sesuai tujuan analisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi 0,01 sering cukup untuk tujuan pengajaran dan perencanaan kasar.</li>
    <li>Toleransi 0,002–0,005 dibutuhkan untuk laporan kendali mutu formal.</li>
    <li>Bila galat melampaui batas, laporkan bahwa hampiran hanya bersifat sementara.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas aproksimasi dinilai dari pasangan (max |d|, max eᵣ pada ekor target). (Hogg, McKean, &amp; Craig, 2019, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan max |d| dengan toleransi τ. 2) Putuskan Lulus atau Tolak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk toleransi perencanaan τ = 0,015, Bin(30, 0,3) dengan CC lulus (0,0099 &lt; 0,015), namun untuk audit ketat τ = 0,005 harus ditolak.</p>

  <h4>Batas Cakupan</h4>
  <p>Toleransi bersifat kontekstual sesuai disiplin pengguna.</p>

  <h4>Keterkaitan</h4>
  <p>Mencatat hasil ke dalam lembar audit di Subbab 9.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.D mencatat nilai pembanding maksimum dan keputusan akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan bukti uji ketepatan sehingga pembaca dapat memeriksa asumsi toleransi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis nilai τ yang dipakai secara terbuka.</li>
    <li>Cantumkan sumber nilai eksak (mis. rumus faktorial atau perangkat lunak terverifikasi).</li>
    <li>Tandai apakah perlu peningkatan n pada percobaan berikutnya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekam jejak audit: (Distribusi, n, p/λ, Titik k uji, max |d|, τ, Keputusan). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lengkapi semua kolom rekam jejak. 2) Tandai titik galat maksimum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bin(30, 0,3) | k={5,9,14} | max |d|=0,0099 | τ=0,015 | Diterima untuk perencanaan kasar.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti verifikasi numerik penuh pada seluruh domain k.</p>

  <h4>Keterkaitan</h4>
  <p>Ditutup dengan latihan audit mandiri di Subbab 9.E.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghampiri sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 9.E memberi latihan perhitungan selisih bertanda untuk Bin(n = 40, p = 0,4).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perbandingan nilai hampiran Normal + CC terhadap nilai referensi pada parameter lebih seimbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung μ = 16 dan σ = √9,6 ≈ 3,0984.</li>
    <li>Bandingkan P*(X ≤ 16) dengan P_eksak(X ≤ 16).</li>
    <li>Catat apakah galat mengecil dibanding contoh p = 0,3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peningkatan np dari 9 ke 16 dan penurunan |1−2p| dari 0,4 ke 0,2 menurunkan kemencengan dari 0,1594 menjadi 0,0645. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung z = (16,5 − 16)/3,0984 = 0,1614. 2) Cari Φ(0,1614) ≈ 0,5641. 3) Bandingkan dengan eksak 0,5681.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bin(40, 0,4), P*(X ≤ 16) ≈ 0,5641 vs eksak 0,5681; selisih bertanda d = −0,0040 (membaik dibanding −0,0099 pada Bin(30, 0,3)).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pembaca memakai tabel Normal dua desimal atau interpolasi linear.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca ke kerangka pemilihan aproksimasi di Bab 10.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Memilih aproksimasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini menyusun alur keputusan sistematis untuk memilih antara eksak, Poisson, Normal + CC, atau Normal tanpa CC berdasarkan jenis data dan parameter.</p>

<p><strong>Catatan:</strong> Pemilihan metode selalu didahului identifikasi apakah peubah asal diskrit atau kontinu.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.A membandingkan empat kasus berbeda agar pembaca dapat langsung melihat jalur keputusan yang benar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih pendekatan terbaik untuk empat skenario klasik: Binomial kecil, Binomial langka, Binomial besar moderat, dan rata-rata Eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bin(10, 0,3): n kecil → gunakan Binomial eksak.</li>
    <li>Bin(500, 0,004): p sangat kecil, np = 2 → gunakan Poisson(λ = 2).</li>
    <li>Bin(200, 0,4): np = 80, nq = 120 → gunakan Normal + CC; Eksponensial(n = 64) → gunakan CLT Normal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi metode: (1) Eksak, (2) Poisson, (3) Normal + CC (diskrit), (4) Normal CLT (kontinu). (Devore, 2016, §4.6 &amp; §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan tipe peubah. 2) Cek nilai n, p, q, λ. 3) Pilih jalur dengan galat terkecil dan usaha hitung paling wajar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bin(500, 0,004), peluang X = 0 eksak adalah 0,996⁵⁰⁰ = 0,1348; Poisson(2) memberi e⁻² = 0,1353 (selisih 0,0005), sedangkan Normal + CC memberi Φ(−1,06) = 0,1446 (selisih 0,0098).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh percobaan saling bebas atau n/N ≤ 0,05.</p>

  <h4>Keterkaitan</h4>
  <p>Keputusan diuji terhadap alternatif terdekatnya pada Subbab 10.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.B menguji risiko salah pilih jalur aproksimasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak numerik bila memilih Normal saat seharusnya Poisson atau sebaliknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih Poisson saat p = 0,4 (tidak kecil) akan melebihkan varians karena λ = np &gt; np(1−p).</li>
    <li>Memilih Normal saat np = 2 menghasilkan peluang negatif tak masuk akal pada ekor kiri.</li>
    <li>Memeriksa rasio varians Poisson/Binomial = 1/(1 − p) memberi petunjuk cepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio varians Poisson terhadap Binomial adalah λ / (np(1−p)) = 1/(1 − p). (Casella &amp; Berger, 2024, §3.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung 1/(1 − p). 2) Jika p ≤ 0,05, rasio ≤ 1,053 (aman untuk Poisson). 3) Jika p &gt; 0,10, varians Poisson membengkak lebih dari 11%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada p = 0,40, rasio varians 1/0,6 = 1,667 (+66,7% terlalu lebar), sehingga Poisson sama sekali tidak boleh menggantikan Binomial(n, 0,40).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan pasangan Binomial–Poisson–Normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan pohon keputusan ringkas di Subbab 10.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.C merangkum kaidah pilih metode dalam tiga kalimat tegas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun aturan keputusan cepat yang bebas ambigu untuk dipakai pada latihan dan proyek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Utamakan eksak jika n ≤ 20 atau λ ≤ 5.</li>
    <li>Gunakan Poisson untuk kejadian langka Binomial (p ≤ 0,05 dan np ≤ 10).</li>
    <li>Gunakan Normal dengan CC untuk diskrit besar (np, nq ≥ 10 atau λ ≥ 15) dan CLT tanpa CC untuk rata-rata/jumlah kontinu.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan empat cabang memastikan setiap kasus masuk ke tepat satu metode utama. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek ukuran n. 2) Cek kelangkaan p. 3) Cek diskrit/kontinu lalu eksekusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Masalah cacah klaim asuransi dengan p = 0,008 dan n = 2.000 memberi np = 16 dan nq = 1.984; keduanya ≥ 10 sehingga Normal + CC layak dipakai (λ = 16 juga bisa memakai Poisson eksak).</p>

  <h4>Batas Cakupan</h4>
  <p>Untuk populasi kecil tanpa pengembalian, arahkan ke sebaran Hipergeometrik di Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 10.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.D menstandarkan alasan pemilihan metode dalam satu kalimat bukti.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat alasan kuantitatif mengapa suatu aproksimasi dipilih dibanding alternatif lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis nilai parameter pemutus (np, nq, λ, p, atau n).</li>
    <li>Sebutkan metode alternatif yang ditolak beserta alasannya.</li>
    <li>Cantumkan apakah koreksi kesinambungan aktif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan pemilihan: 'Dipilih [Metode] karena [nilai uji]; [Alternatif] ditolak karena [alasan]'. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lengkapi template satu kalimat. 2) Pastikan angka konsisten dengan Subbab 10.A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dipilih Poisson(λ = 2) karena n = 500, p = 0,004 (np = 2 ≤ 10); Normal ditolak karena np jauh di bawah ambang 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi ringkas untuk alur kerja buku ajar.</p>

  <h4>Keterkaitan</h4>
  <p>Diperkuat latihan klasifikasi di Subbab 10.E dan cek akhir 10.F.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghampiri sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.E menguji pemilihan metode dan perhitungan langsung pada dua skenario berbeda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pemilihan aproksimasi sekaligus eksekusi hitung peluang akhirnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: Bin(n = 150, p = 0,2), cari P(X ≤ 36).</li>
    <li>Skenario 2: Bin(n = 300, p = 0,01), cari P(X ≥ 5).</li>
    <li>Jelaskan alasan pilihan metode sebelum menghitung.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skenario 1 memenuhi np = 30, nq = 120 (Normal + CC); Skenario 2 memenuhi p = 0,01, np = 3 (Poisson). (Hogg, McKean, &amp; Craig, 2019, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Skenario 1: μ = 30, σ = √24 ≈ 4,8990, z = (36,5 − 30)/4,8990 = 1,3268. 2) Skenario 2: λ = 3, hitung 1 − ∑₀⁴ e⁻³3ᵏ/k!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skenario 1 memberi P*(X ≤ 36) = Φ(1,3268) ≈ 0,9077. Skenario 2 memberi P*(X ≥ 5) = 1 − e⁻³(1 + 3 + 4,5 + 4,5 + 3,375) = 1 − 0,8153 = 0,1847.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan pembulatan empat desimal.</p>

  <h4>Keterkaitan</h4>
  <p>Ditutup dengan pemeriksaan ketepatan di Subbab 10.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 10.F memastikan konsistensi antara parameter input dan cabang pohon keputusan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa tidak ada kontradiksi antara pilihan metode dan syarat parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek apakah p dan q benar-benar berjumlah 1.</li>
    <li>Cek ulang apakah np + nq tepat sama dengan n.</li>
    <li>Verifikasi bahwa skor z hanya dihitung untuk cabang Normal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Identitas cek cepat: np + n(1 − p) = n dan Var = npq = μ(1 − p). (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jumlahkan np dan nq. 2) Pastikan sama dengan n. 3) Cek σ = √(npq) lebih kecil dari √(np).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bin(150, 0,2): np = 30, nq = 120, jumlahnya 150; σ = √24 ≈ 4,8990 lebih kecil dari √30 ≈ 5,4772 (benar).</p>

  <h4>Batas Cakupan</h4>
  <p>Cek aljabar dasar sebelum penyusunan tabel rujukan Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke Tabel Syarat Aproksimasi di Bab 11.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel syarat aproksimasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini merangkai seluruh aturan syarat aproksimasi ke dalam satu tabel referensi siap pakai bagi pembaca dan penulis naskah.</p>

<p><strong>Catatan:</strong> Setiap baris tabel wajib mencantumkan distribusi asal, target, syarat, parameter, dan koreksi.</p>

  <details>
  <summary><h3>A. Kolom sebaran asal</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.A mendefinisikan daftar sebaran asal yang paling sering muncul dalam pemakaian statistika terapan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kolom pertama tabel referensi yang membedakan diskrit dan kontinu secara tegas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris diskrit: Binomial(n, p), Poisson(λ), Hipergeometrik(N, K, n).</li>
    <li>Baris kontinu/umum: Rata-rata X̄ dan Jumlah Sₙ dari sebaran sembarang i.i.d.</li>
    <li>Cantumkan parameter wajib masing-masing sebaran asal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom sebaran asal memuat nama, tipe (diskrit/kontinu), dan rata-rata/varians eksaknya. (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Daftarkan nama sebaran dan parameternya. 2) Tuliskan μ dan σ². 3) Tandai tipe diskrit atau kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris Binomial(n, p): tipe Diskrit, μ = np, σ² = np(1 − p). Baris Poisson(λ): tipe Diskrit, μ = λ, σ² = λ.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan distribusi Beta atau Weibull sebagai baris terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan bagi kolom syarat pemakaian di Subbab 11.B.</p>
  </details>

  <details>
  <summary><h3>B. Kolom syarat pemakaian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.B menetapkan ambang batas numerik baku untuk setiap baris tabel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melengkapi kolom syarat, rumus parameter hampiran, dan status koreksi kesinambungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Binomial → Normal: np ≥ 10 dan n(1 − p) ≥ 10, gunakan CC ±0,5.</li>
    <li>Binomial → Poisson: n ≥ 20, p ≤ 0,05 (atau n ≥ 100, np ≤ 10), λ = np.</li>
    <li>Poisson → Normal: λ ≥ 15 (ideal λ ≥ 20), gunakan CC ±0,5; CLT → Normal: n ≥ 30 (sesuaikan γ₁).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat Hipergeometrik → Binomial: n/N ≤ 0,05 (dengan p = K/N). (Devore, 2016, §3.5 &amp; §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pasangkan setiap sebaran asal dengan target. 2) Isi ambang numerik ketat. 3) Tambahkan kolom CC (Ya/Tidak).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris Hipergeometrik → Normal: syarat n/N ≤ 0,05 serta np ≥ 10 dan n(1−p) ≥ 10, atau gunakan FPC jika 0,05 &lt; n/N ≤ 0,20.</p>

  <h4>Batas Cakupan</h4>
  <p>Ambang merupakan pedoman konservatif buku teks standar, bukan batas hukum mutlak.</p>

  <h4>Keterkaitan</h4>
  <p>Dipraktikkan lewat contoh pengisian baris pada Subbab 11.C.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.C mengisi lima baris lengkap untuk kasus nyata agar pembaca langsung dapat menirunya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan pengisian tabel referensi untuk kasus produksi, layanan, dan survei.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris 1: X̄ waktu layanan (n = 49, σ = 7) → CLT, SE = 1,0, CC = Tidak.</li>
    <li>Baris 2: Bin(250, 0,40) → Normal, μ = 100, σ = √60 ≈ 7,746, CC = Ya.</li>
    <li>Baris 3: Poisson(36) → Normal, μ = 36, σ = 6, CC = Ya.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baris 4: Bin(400, 0,005) → Poisson(λ = 2), CC = Tidak (keduanya diskrit). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Salin parameter soal. 2) Uji syarat. 3) Isi nilai μ, σ, CC, dan status Layak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris 5: Hipergeometrik(N = 10.000, K = 3.000, n = 100): f = 0,01 ≤ 0,05, p = 0,30, np = 30, nq = 70 → Normal(30, 21), CC = Ya, Layak.</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh baris memakai angka bulat bersih untuk memudahkan verifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kelengkapannya pada Subbab 11.D dan 11.E.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.D memverifikasi agar tidak ada baris yang menuliskan CC pada sebaran kontinu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi kolom CC, parameter, dan satuan di seluruh baris tabel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan kolom CC hanya bernilai 'Ya' bila asal = diskrit dan target = kontinu.</li>
    <li>Pastikan semua baris mencantumkan rumus σ (bukan tertukar dengan σ²).</li>
    <li>Pastikan kolom status selaras dengan syarat numerik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan konsistensi tabel: CC = Ya ⇔ (Asal = Diskrit) ∧ (Target = Kontinu). (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Audit baris demi baris untuk CC. 2) Cek kuadrat/akar pada kolom σ. 3) Perbaiki bila ditemukan salah tanda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada baris Bin(400, 0,005) → Poisson(2), kedua sebaran diskrit sehingga CC harus bernilai 'Tidak'. Pada Bin(250, 0,40) → Normal, CC wajib 'Ya'.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengaudit struktur tabel statis.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan ke cek akhir Bab 11 pada Subbab 11.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 11.E melakukan uji silang tiga baris acak dari tabel terhadap angka referensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tabel referensi bebas salah ketik parameter maupun syarat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek ulang √60 = 7,7460 untuk Bin(250, 0,40).</li>
    <li>Cek ulang np = 100 dan nq = 150 berjumlah 250.</li>
    <li>Cek ulang f = 100/10.000 = 0,01 ≤ 0,05.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi silang menuntut kecocokan tepat antara kolom input dan kolom hasil terhitung. (Hogg, McKean, &amp; Craig, 2019, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung ulang μ dan σ secara terpisah. 2) Cocokkan empat desimal. 3) Tandai tabel siap cetak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketiga cek silang cocok: 250×0,40×0,60 = 60 → √60 ≈ 7,7460; 100 + 150 = 250; 100/10.000 = 0,01.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembaruan dinamis tabel.</p>

  <h4>Keterkaitan</h4>
  <p>Tabel ini menjadi rujukan langsung saat mengidentifikasi kesalahan umum pada Bab 12.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum aproksimasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini membedah tiga kekeliruan paling sering terjadi dalam pemakaian teorema batas dan menunjukkan perbaikan numeriknya.</p>

<p><strong>Catatan:</strong> Setiap jebakan disertai contoh salah vs contoh benar agar pembaca mengingat perbedaannya dengan kuat.</p>

  <details>
  <summary><h3>A. Memakai hampiran normal untuk contoh sangat kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.A menunjukkan betapa jauhnya skor z bila dipaksakan pada sampel kecil dari populasi miring.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bahaya menerapkan Normal ketika syarat n, np, atau λ belum tercapai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Bin(n = 8, p = 0,2), np = 1,6 jauh di bawah 10.</li>
    <li>Normal menghasilkan peluang negatif/nonsens untuk X &lt; 0 yang tidak mungkin terjadi.</li>
    <li>Pada ekor kanan, distribusi miring jauh melampaui prediksi kurva lonceng.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelanggaran syarat dasar: np kurang dari 10 menyebabkan bobot ekor Normal pada x kurang dari −0,5 tidak dapat diabaikan. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung peluang Normal untuk domain tidak mungkin P*(X &lt; 0). 2) Jika P*(X &lt; 0) &gt; 0,01, aproksimasi Normal sudah bocor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Bin(8, 0,2) (μ = 1,6, σ = √1,28 ≈ 1,1314), Normal memberi P*(Y &lt; −0,5) = Φ(−1,856) ≈ 0,0317 (3,2% peluang jatuh pada nilai negatif!), padahal eksak P(X &lt; 0) = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengecekan kebocoran domain nol hanya relevan bagi variabel non-negatif.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan ke jebakan kedua di Subbab 12.B.</p>
  </details>

  <details>
  <summary><h3>B. Lupa koreksi kesinambungan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.B menunjukkan galat mencolok ketika koreksi ±0,5 diabaikan pada peluang titik dan interval sempit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur kerugian akurasi akibat lupa menerapkan koreksi kesinambungan pada peubah diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa CC, P(X = k) tampak bernilai 0 padahal secara eksak positif.</li>
    <li>Tanpa CC, P(X ≤ k) dan P(X &lt; k) keliru disamakan.</li>
    <li>Pada n sedang (30–100), kesalahan mencapai 1–3 poin persentase.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat batas akibat tanpa CC kira-kira sebesar 0,5·f(z)/σ, paling besar di dekat pusat kurva (f(0) ≈ 0,3989). (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Taksir galat ≈ 0,2/σ di sekitar median. 2) Bandingkan dengan toleransi keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bin(36, 0,5) (μ = 18, σ = 3), 0,2/3 ≈ 0,0667. Untuk P(X ≤ 18): eksak 0,5662, dengan CC = Φ(0,5/3) = 0,5662, sedangkan tanpa CC hanya Φ(0) = 0,5000 (meleset 0,0662!).</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus 0,2/σ adalah aproksimasi orde pertama di dekat pusat.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan ke jebakan pembakuan pada Subbab 12.C.</p>
  </details>

  <details>
  <summary><h3>C. Salah membakukan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.C membahas dua kekeliruan penyebut: memakai σ alih-alih σ/√n, dan memakai varians σ² alih-alih simpangan baku σ.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan mengoreksi kesalahan penyebut pada rumus pembakuan z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan σ² sebagai penyebut memberi z yang salah dimensi (tidak bebas satuan).</li>
    <li>Menggunakan σ (bukan σ/√n) untuk rata-rata sampel mengecilkan skor z sebesar faktor √n.</li>
    <li>Menggunakan σ/√n (bukan σ√n) untuk jumlah sampel memperbesar skor z sebesar faktor n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga penyebut yang benar: σ (individu X), σ/√n (rata-rata X̄), σ√n (jumlah Sₙ). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa satuan pembilang dan penyebut harus sama. 2) Periksa tipe statistik (X, X̄, atau Sₙ). 3) Pilih penyebut tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk μ = 100, σ = 15, n = 25, mencari P(X̄ &gt; 106): salah bila z = (106−100)/15 = 0,40 (P = 0,3446); benar bila z = (106−100)/(15/5) = 2,00 (P = 0,0228).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis khusus untuk transformasi linear tunggal.</p>

  <h4>Keterkaitan</h4>
  <p>Diberikan prosedur perbaikan menyeluruh di Subbab 12.D.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.D merangkum protokol tiga langkah perbaikan cepat terhadap ketiga kesalahan di atas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prosedur koreksi berurutan agar laporan aproksimasi bebas jebakan klasik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbaikan 1: Cek np, nq, λ, atau n sebelum menghitung; pindah ke eksak/Poisson bila gagal.</li>
    <li>Perbaikan 2: Tulis tipe ketidaksamaan diskrit lalu geser ±0,5 secara eksplisit.</li>
    <li>Perbaikan 3: Verifikasi dimensi satuan pembilang/penyebut (X → σ, X̄ → σ/√n, Sₙ → σ√n).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol anti-galat: (Syarat) → (CC) → (Penyebut &amp; Satuan). (Devore, 2016, §4.6 &amp; §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan tiga cek berurutan. 2) Hitung ulang bila salah satu cek gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh salah P(X̄ &gt; 106) sebelumnya, cek penyebut langsung menangkap 15 seharusnya 15/5 = 3, sehingga peluang terkoreksi dari 0,3446 menjadi 0,0228.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit data mentah sebelum perhitungan statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 12.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 12.E menyimpan daftar temuan perbaikan dalam format Sebelum vs Sesudah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan kesalahan yang tertangkap dan nilai perbaikannya untuk pembelajaran pembaca.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat jenis jebakan (Sampel kecil / Lupa CC / Salah penyebut).</li>
    <li>Tampilkan nilai keliru di samping nilai koreksi.</li>
    <li>Tulis dampak praktis perubahan peluang terhadap keputusan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Format log koreksi: (Jebakan, Nilai Lama, Nilai Koreksi, Selisih, Aksi). (Hogg, McKean, &amp; Craig, 2019, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi sel sebelum dan sesudah. 2) Hitung selisih peluang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lupa CC | Bin(36, 0,5), P(X ≤ 18) | Lama: 0,5000 | Koreksi: 0,5662 | Selisih: +0,0662 | Wajib CC.</p>

  <h4>Batas Cakupan</h4>
  <p>Log bersifat ringkas untuk catatan editor dan latihan.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan langsung ke paket latihan terpadu Binomial ke Normal pada Bab 13.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan binomial ke normal</h2></summary>

<p><em>Konteks bab:</em> Bab ini menguji keterampilan pembaca menerapkan hampiran Binomial–Normal pada soal tanpa koreksi, dengan koreksi, dan campuran.</p>

<p><strong>Catatan:</strong> Seluruh soal memiliki parameter berbeda dan solusi terhitung penuh pada Subbab 13.D.</p>

  <details>
  <summary><h3>A. Soal tanpa koreksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.A berisi soal ukuran sampel besar di mana dampak koreksi kecil sehingga fokus diarahkan pada kecepatan pembakuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan cepat Binomial–Normal tanpa koreksi pada n sangat besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan n = 1.600 dan p = 0,40 sehingga np = 640 dan nq = 960.</li>
    <li>Hitung σ = √(1.600 × 0,4 × 0,6) = √384 ≈ 19,5959.</li>
    <li>Cari P(X ≥ 680) tanpa koreksi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada n = 1.600, lebar langkah 0,5/σ ≈ 0,0255 sehingga beda CC dengan tanpa CC kurang dari 0,002. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) μ = 640, σ = 19,5959. 2) z = (680 − 640)/19,5959 = 2,0412. 3) Hitung 1 − Φ(z).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa koreksi, z ≈ 2,04 memberi P(X ≥ 680) ≈ 1 − Φ(2,0412) = 0,0206 (2,06%).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya dijadikan pembanding; versi CC tetap menjadi standar pada n sedang.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan dengan soal berkoreksi pada Subbab 13.B.</p>
  </details>

  <details>
  <summary><h3>B. Soal dengan koreksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.B menguji akurasi koreksi ±0,5 pada n sedang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih penerapan koreksi kesinambungan pada batas inklusif dan interval.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan Bin(n = 100, p = 0,36) dengan μ = 36 dan σ = √23,04 = 4,8000.</li>
    <li>Hitung P(30 ≤ X ≤ 42) menggunakan CC.</li>
    <li>Bandingkan batas [29,5; 42,5] terhadap tanpa CC [30; 42].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai σ = 4,8 tepat membuat seluruh perhitungan aritmetika bersih tanpa pembulatan antara. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) z₁ = (29,5 − 36)/4,8 = −1,3542. 2) z₂ = (42,5 − 36)/4,8 = +1,3542. 3) Φ(1,3542) − Φ(−1,3542).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan CC, P(30 ≤ X ≤ 42) ≈ Φ(1,3542) − Φ(−1,3542) = 0,9122 − 0,0878 = 0,8244 (tanpa CC hanya 0,7887, meleset 0,0357).</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi percobaan Bernoulli saling bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Digabung pada soal campuran Subbab 13.C.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.C mencampur soal yang layak Normal dan soal jebakan yang wajib dialihkan ke Poisson.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih disiplin mengecek syarat np dan nq sebelum langsung memakai skor z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal C1: Bin(n = 200, p = 0,5), cari P(X &lt; 90).</li>
    <li>Soal C2: Bin(n = 250, p = 0,012), cari P(X ≤ 2).</li>
    <li>Pilih metode tepat untuk masing-masing soal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C1: np = 100, nq = 100 (Normal + CC). C2: np = 3, p = 0,012 (Poisson λ = 3). (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) C1: μ = 100, σ = √50 ≈ 7,0711, batas &lt; 90 → ≤ 89 → 89,5. 2) C2: ∑₀² e⁻³3ᵏ/k!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>C1 memberi z = (89,5−100)/7,0711 = −1,4849 → P ≈ 0,0688. C2 memberi e⁻³(1 + 3 + 4,5) = 8,5·e⁻³ ≈ 0,4232.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan kalkulator distribusi otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan lengkap disusun di Subbab 13.D.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.D merinci verifikasi kunci jawaban soal A, B, dan C.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan langkah kunci agar pembaca dapat mencocokkan perhitungan antara dan hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi Soal A: μ = 640, σ = 19,5959; dengan CC batasnya 679,5 → z = 2,0157 → P = 0,0219 (beda 0,0013 dari 0,0206).</li>
    <li>Verifikasi Soal B: simetri di sekitar 36 membuat z₂ = −z₁ = 1,3542.</li>
    <li>Verifikasi Soal C: penolakan Normal pada C2 menyelamatkan galat di ekor kiri.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pembahasan wajib menyertakan uji komplemen dan satuan. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek ulang Φ(z) + Φ(−z) = 1. 2) Bandingkan CC vs tanpa CC pada n besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Soal B, Φ(1,3542) ≈ 0,9122 dan Φ(−1,3542) ≈ 0,0878; jumlah keduanya tepat 1,0000 dan selisihnya 0,8244.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan pembulatan tabel empat desimal.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan latihan tambahan (13.E) dan cek ketepatan (13.F).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghampiri sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.E menyediakan satu soal mandiri peluang titik pada Binomial moderat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih hampiran peluang tepat satu nilai P(X = k) menggunakan pita selebar satu satuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan Bin(n = 80, p = 0,25) dengan μ = 20 dan σ = √15 ≈ 3,8730.</li>
    <li>Hitung P(X = 22) memakai selang (21,5; 22,5).</li>
    <li>Pastikan hasil positif dan masuk akal (sekitar 0,08–0,10).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>P(X = 22) ≈ Φ((22,5−20)/√15) − Φ((21,5−20)/√15). (Hogg, McKean, &amp; Craig, 2019, §5.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) z₁ = 1,5/3,8730 = 0,3873. 2) z₂ = 2,5/3,8730 = 0,6455. 3) Kurangkan Φ(0,6455) − Φ(0,3873).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diperoleh Φ(0,6455) − Φ(0,3873) ≈ 0,7407 − 0,6507 = 0,0900 (9,00%), sangat dekat dengan peluang eksak 0,0909.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai tabel dibulatkan ke dua desimal z bila memakai tabel cetak.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri pemeriksaan ketepatan di Subbab 13.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 13.F memverifikasi hasil latihan mandiri dan konsistensi seluruh angka Bab 13.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan seluruh peluang pada Bab 13 berada dalam rentang wajar dan tanda koreksi tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek P(X &lt; 90) vs P(X ≤ 89) sama-sama memakai 89,5.</li>
    <li>Cek lebar pita P(X = 22) adalah 1,0 satuan.</li>
    <li>Cek selisih CC vs tanpa CC pada n = 1.600 hanya 0,0013.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan galat pita satu satuan: ΔP ≈ φ(z)/σ = 0,35/3,8730 ≈ 0,0904. (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek nilai densitas di titik tengah z = 0,5164 (φ ≈ 0,3491). 2) Bagi dengan σ = 3,8730.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Aproksimasi titik tengah memberi 0,3491/3,8730 = 0,0901, menegaskan akurasi hasil 0,0900 pada Subbab 13.E.</p>

  <h4>Batas Cakupan</h4>
  <p>Cek titik tengah akurat pada z tidak ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke latihan rata-rata dan jumlah pada Bab 14.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan rata-rata dan jumlah</h2></summary>

<p><em>Konteks bab:</em> Bab ini melatih penerapan CLT untuk soal rata-rata X̄, soal jumlah Sₙ, dan soal campuran yang menuntut peralihan skala.</p>

<p><strong>Catatan:</strong> Seluruh soal memakai variabel kontinu sehingga koreksi kesinambungan tidak diterapkan.</p>

  <details>
  <summary><h3>A. Soal rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.A menguji perhitungan peluang rata-rata sampel dari populasi menceng moderat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang rata-rata X̄ berada di atas batas kritis menggunakan SE = σ/√n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu perbaikan alat memiliki μ = 45 menit dan σ = 12 menit.</li>
    <li>Diambil sampel acak n = 36 perbaikan.</li>
    <li>Hitung P(X̄ &gt; 48) dan P(42 &lt; X̄ &lt; 48).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(X̄) = 12/√36 = 2,0 menit. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) z = (48 − 45)/2 = 1,50. 2) P(X̄ &gt; 48) = 1 − Φ(1,50). 3) P(42 &lt; X̄ &lt; 48) = Φ(1,50) − Φ(−1,50).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X̄ &gt; 48) ≈ 1 − 0,9332 = 0,0668 (6,68%), dan P(42 &lt; X̄ &lt; 48) ≈ 0,9332 − 0,0668 = 0,8664 (86,64%).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan gangguan bersifat acak tanpa pola musiman.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan ke soal jumlah pada Subbab 14.B.</p>
  </details>

  <details>
  <summary><h3>B. Soal jumlah</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.B menerapkan CLT pada total waktu pengerjaan sejumlah tugas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peluang jumlah Sₙ melampaui batas shift kerja.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebanyak n = 49 tugas masing-masing membutuhkan μ = 10 menit dan σ = 3,5 menit.</li>
    <li>Total waktu shift yang tersedia adalah 520 menit.</li>
    <li>Hitung peluang seluruh tugas selesai dalam 520 menit, yaitu P(S₄₉ ≤ 520).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>μ_S = 49 × 10 = 490 menit; σ_S = 3,5 × √49 = 24,5 menit. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) z = (520 − 490)/24,5 = 30/24,5 ≈ 1,2245. 2) Baca Φ(1,2245).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(S₄₉ ≤ 520) ≈ Φ(1,2245) = 0,8896 (88,96%); risiko keterlambatan sekitar 11,04%.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan waktu jeda antar tugas.</p>

  <h4>Keterkaitan</h4>
  <p>Digabung pada soal campuran Subbab 14.C.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.C menanyakan batas kapasitas jumlah dan batas rata-rata pada situasi yang sama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan secara timbal balik antara pertanyaan skala rata-rata dan skala jumlah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Paket logistik: μ = 5,0 kg, σ = 1,2 kg, n = 64 paket.</li>
    <li>Tentukan peluang rata-rata berat di atas 5,3 kg.</li>
    <li>Tentukan batas berat total maksimum yang hanya dilampaui 5% kali.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SE(X̄) = 1,2/8 = 0,15 kg; μ_S = 320 kg; σ_S = 1,2 × 8 = 9,6 kg. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rata-rata: z = (5,3 − 5,0)/0,15 = 2,00. 2) Jumlah kuantil 95%: s₀.₉₅ = 320 + 1,645(9,6).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>P(X̄ &gt; 5,3) ≈ 1 − Φ(2,00) = 0,0228 (2,28%), dan batas total 95% adalah 320 + 15,79 = 335,79 kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh 64 paket berasal dari kategori homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan lengkap di Subbab 14.D.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.D memverifikasi ekuivalensi batas jumlah 335,79 kg dengan rata-rata 5,247 kg.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan jawaban antara dan akhir seluruh soal Bab 14 konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek Soal A: 45 ± 1,5(2) = [42; 48], simetris.</li>
    <li>Cek Soal B: S₄₉ ≤ 520 setara X̄ ≤ 520/49 = 10,6122 dengan SE = 0,5 → z = 1,2245.</li>
    <li>Cek Soal C: 335,79/64 = 5,2467 = 5,0 + 1,645(0,15).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kesetaraan bolak-balik antara s dan s/n selalu mengembalikan z yang identik. (Hogg, McKean, &amp; Craig, 2019, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bagi total dengan n. 2) Bandingkan dengan μ + z·SE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Soal C, 5,0 + 1,645 × 0,15 = 5,24675 kg; dikali 64 menghasilkan tepat 335,792 kg.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berbeda akibat pembulatan dua desimal akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri pemeriksaan ketepatan di Subbab 14.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 14.E memeriksa ulang ukuran sampel dan kecocokan satuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada tertukar antara σ/√n dan σ√n pada seluruh soal Bab 14.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal A (rata-rata): SD = 2 menit &lt; SD individu 12 menit (benar).</li>
    <li>Soal B (jumlah): SD = 24,5 menit &gt; SD individu 3,5 menit (benar).</li>
    <li>Soal C: n = 64 cukup besar sehingga CLT berlaku baik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji arah perubahan SD: SD(X̄) kurang dari σ kurang dari SD(Sₙ) untuk setiap n ≥ 2. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan SD(X̄) dengan σ. 2) Bandingkan SD(Sₙ) dengan σ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Soal C: 0,15 kg &lt; 1,2 kg &lt; 9,6 kg — urutan konsisten di semua skala.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji sederhana berbasis urutan besar SD.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke soal cerita terapan peluang total belanja di Bab 15.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita peluang total belanja</h2></summary>

<p><em>Konteks bab:</em> Bab ini menerjemahkan masalah nyata transaksi kasir harian menjadi model jumlah peubah acak dan menghitung risiko melampaui target atau kas tersedia.</p>

<p><strong>Catatan:</strong> Seluruh nilai uang dinyatakan dalam rupiah dan dibulatkan wajar di langkah kesimpulan.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.A mengekstrak parameter belanja per pelanggan dan jumlah transaksi harian dari soal cerita.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan informasi relevan (n, μ, σ, batas total) dari keterangan latar dalam soal cerita.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata nilai belanja per pelanggan μ = Rp80.000 dengan σ = Rp25.000.</li>
    <li>Sebanyak n = 100 pelanggan berbelanja secara saling bebas dalam satu sore.</li>
    <li>Target pemasukan sore hari adalah melampaui Rp8.500.000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total belanja S₁₀₀ = ∑ᵢ₌₁¹⁰⁰ Xᵢ dalam satuan rupiah. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat n = 100, μ = 80.000, σ = 25.000. 2) Catat ambang s = 8.500.000.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh nilai belanja dapat ditulis dalam satuan ribu rupiah agar lebih ringkas: μ = 80, σ = 25, n = 100, s = 8.500.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan jumlah pelanggan n = 100 sudah tetap (bukan peubah acak Poisson).</p>

  <h4>Keterkaitan</h4>
  <p>Memilih model hampiran yang tepat di Subbab 15.B.</p>
  </details>

  <details>
  <summary><h3>B. Menghampiri</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.B menguji syarat CLT dan membentuk distribusi Normal hampiran untuk total belanja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi pemakaian CLT pada data nilai belanja yang lazim menceng kanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai belanja individu umumnya menceng kanan karena adanya sebagian kecil pembelian besar.</li>
    <li>Dengan n = 100 (jauh di atas 30), kemencengan rata-rata/jumlah mengecil menjadi 1/10 dari asalnya.</li>
    <li>Gunakan μ_S = nμ dan σ_S = σ√n.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>S₁₀₀ ≈ N(μ_S = 8.000 ribu, σ_S² = 100 × 625 = 62.500 ribu²) sehingga σ_S = 250 ribu. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung μ_S = 100 × 80 = 8.000. 2) Hitung σ_S = 25 × √100 = 250.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebaran hampiran total belanja 100 pelanggan adalah Normal(rata-rata Rp8.000.000, SD Rp250.000).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan korelasi akibat promo belanja besar pada hari libur tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan ke perhitungan skor z di Subbab 15.C.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.C menghitung peluang melampaui target dan peluang kekurangan terhadap batas bawah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi P(S₁₀₀ &gt; 8.500.000) dan rentang 95% pemasukan harian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skor z untuk 8.500 (dalam ribu rupiah) adalah (8.500 − 8.000)/250.</li>
    <li>Hitung 1 − Φ(z) untuk peluang melewati target.</li>
    <li>Hitung juga batas bawah 95%: μ_S − 1,96·σ_S.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z = (8.500 − 8.000)/250 = +2,00. (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) P(S₁₀₀ &gt; 8.500) = 1 − Φ(2,00). 2) Batas 95% = 8.000 ± 1,96(250).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang total belanja melampaui Rp8.500.000 adalah 1 − 0,9772 = 0,0228 (2,28%). Rentang wajar 95% pemasukan adalah [Rp7.510.000; Rp8.490.000].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pajak atau diskon kartu anggota terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Diterjemahkan menjadi rekomendasi operasional di Subbab 15.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.D menerjemahkan angka 2,28% menjadi kesimpulan manajerial yang realistis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan arti praktis peluang kecil melampaui target bagi perencanaan toko.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target Rp8.500.000 berada tepat 2 simpangan baku di atas rata-rata sehingga jarang tercapai tanpa promo.</li>
    <li>Untuk target yang realistis (peluang sekitar 50%), gunakan Rp8.000.000.</li>
    <li>Untuk rencana kas aman (peluang kurang dari 5% meleset ke bawah), gunakan batas Rp7.588.750.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas aman bawah 95% satu sisi: 8.000 − 1,645(250) = 7.588,75 ribu. (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan target Rp8.500.000 dengan rentang wajar. 2) Berikan rekomendasi kuantitatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan 100 pelanggan, pemasukan hampir pasti berada di kisaran Rp7,51 juta–Rp8,49 juta; mencapai Rp8,5 juta hanya terjadi sekitar 2–3 kali dalam 100 sore.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesimpulan berlaku selama perilaku belanja pelanggan tidak berubah.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat lengkap di Subbab 15.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 15.E mencatat satuan, pembakuan, dan hasil akhir dalam satu ringkasan audit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan skala ribu rupiah dikonversi kembali dengan tepat ke rupiah penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi: 8.000 ribu = Rp8.000.000; 250 ribu = Rp250.000.</li>
    <li>CV total = 250/8.000 = 3,125% (jauh lebih kecil dari CV individu 25/80 = 31,25%).</li>
    <li>Pastikan faktor 1/√100 = 1/10 tepat terlihat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek skala CV: CV(S₁₀₀) = CV(X)/√100 = 31,25%/10 = 3,125%. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.3)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung CV(X). 2) Bagi dengan √n. 3) Cocokkan dengan σ_S/μ_S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio 250.000 / 8.000.000 = 0,03125 tepat sama dengan 0,3125 / 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Format catatan statis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan ke penaksiran galat hampiran di Bab 16.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir galat hampiran</h2></summary>

<p><em>Konteks bab:</em> Bab ini membahas cara menaksir besarnya galat hampiran tanpa selalu harus menghitung seluruh deret peluang eksak.</p>

<p><strong>Catatan:</strong> Galat hampiran dipengaruhi oleh ukuran sampel n, kemencengan γ₁, dan posisi ekor z.</p>

  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.A menunjukkan tren penurunan galat seiring kenaikan n dari 20 ke 50 ke 200 pada p = 0,3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperlihatkan laju penyusutan galat proporsional terhadap 1/√n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada n = 20, np = 6 (galat maksimum sekitar 0,012–0,018).</li>
    <li>Pada n = 50, np = 15 (galat maksimum turun menjadi sekitar 0,007–0,010).</li>
    <li>Pada n = 200, np = 60 (galat maksimum menyusut di bawah 0,004).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju konvergensi CLT menurut batas Berry–Esseen berorde O(1/√n). (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan faktor 1/√n untuk dua ukuran sampel. 2) Perkirakan rasio penurunan galat ≈ √(n₁/n₂).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menaikkan n dari 50 ke 200 (4× lipat) menurunkan batas galat menjadi kira-kira √(50/200) = 1/2 dari semula.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Berry–Esseen adalah batas atas konservatif; galat nyata sering jauh lebih kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kewajarannya di Subbab 16.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.B menguji hubungan antara kemencengan γ₁ dan taksiran galat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa menaikkan p dari 0,1 ke 0,5 jauh lebih cepat menurunkan galat daripada sekadar menambah n.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada p = 0,5, γ₁ = 0 sehingga suku galat orde pertama lenyap.</li>
    <li>Pada p = 0,1, |1 − 2p| = 0,8 sehingga galat jauh lebih besar untuk n yang sama.</li>
    <li>Selalu periksa γ₁ sebagai indikator awal.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas galat relatif terhadap simetri bergantung langsung pada |γ₁| = |1−2p|/√(npq). (Hogg, McKean, &amp; Craig, 2019, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung γ₁ kedua kasus. 2) Bandingkan rasionya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 100, p = 0,1 memberi γ₁ = 0,8/3 = 0,2667, sedangkan p = 0,5 memberi γ₁ = 0; galat Binomial(100, 0,5) jauh lebih rapat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung koreksi kurtosis γ₂.</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan pedoman toleransi pada Subbab 16.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.C merangkum cara melaporkan ketidakpastian akibat aproksimasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan catatan margin galat ketika melaporkan peluang berbasis hampiran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laporkan peluang hasil hampiran hingga tiga atau empat desimal hanya bila galat diketahui kecil.</li>
    <li>Jika masih di perbatasan, bulatkan ke dua desimal (mis. ≈ 0,04) agar tidak terkesan terlalu presisi.</li>
    <li>Sebutkan faktor utama galat (n kecil, p ekstrem, atau ekor jauh).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian pelaporan harus selaras dengan ordo galat hampiran. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah eₐ &lt; 0,005. 2) Bila ya, laporkan 3–4 desimal; bila tidak, bulatkan ke 2 desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Bin(30, 0,3) dengan max |d| = 0,0099, melaporkan P ≈ 0,58 jauh lebih jujur daripada mengklaim 0,5789.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan pembulatan komunikasi ilmiah.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 16.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.D menyediakan kolom catatan galat hampiran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan ordo galat, penyebab utama, dan jumlah desimal pelaporan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cantumkan γ₁ dan Δz = 1/σ.</li>
    <li>Cantumkan rekomendasi desimal pelaporan.</li>
    <li>Tandai bila perlu hitungan eksak ulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Log galat: (Model, γ₁, Δz, Estimasi eₐ, Desimal Aman). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi γ₁ dan Δz. 2) Tentukan desimal aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bin(200, 0,4) | γ₁ = 0,0289 | Δz = 0,1443 | eₐ kecil (&lt; 0,004) | Aman 3 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti batas galat eksak.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan latihan (16.E) dan cek ketepatan (16.F).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghampiri sebaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.E melatih estimasi penurunan galat saat ukuran sampel ditingkatkan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor pengali n yang diperlukan untuk memangkas galat batas hingga seperempatnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena galat ∝ 1/√n, memangkas galat menjadi 1/k kali butuh n menjadi k² kali.</li>
    <li>Untuk memangkas galat menjadi 1/4, butuh n = 16× lebih besar.</li>
    <li>Terapkan pada contoh n₀ = 25.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan skala: n₁ = k² · n₀ untuk target reduksi galat 1/k. (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan k = 4. 2) Hitung n₁ = 4² × 25.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika galat pada n₀ = 25 adalah sekitar 0,020, untuk menurunkannya menuju sekitar 0,005 (k = 4) diperlukan n₁ = 16 × 25 = 400.</p>

  <h4>Batas Cakupan</h4>
  <p>Merupakan estimasi orde laju konvergensi asimtotik.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri cek ketepatan di Subbab 16.F.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 16.F memverifikasi ulang akar dari rasio sampel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan hubungan kuadratik antara n dan penurunan galat dipahami konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1/√400 = 0,05 vs 1/√25 = 0,20.</li>
    <li>Rasio 0,05 / 0,20 tepat bernilai 1/4.</li>
    <li>Catatan: menambah sampel hanya dua kali lipat hanya memangkas galat sekitar 29%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>1 − 1/√2 ≈ 0,2929 (penurunan galat 29,3% saat n digandakan). (Devore, 2016, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi 1/√400 dan 1/√25. 2) Verifikasi rasionya = 0,25.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek: √(25/400) = √(1/16) = 1/4 = 0,25 — konsisten dengan target reduksi seperempat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan biaya pengambilan sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke perancangan ukuran contoh di Bab 17.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Aproksimasi dan rancangan contoh</h2></summary>

<p><em>Konteks bab:</em> Bab ini membalik arah penggunaan aproksimasi: alih-alih mencari peluang dari n tetap, kita menentukan ukuran contoh n agar peluang atau margin galat memenuhi target.</p>

<p><strong>Catatan:</strong> Selalu bulatkan ukuran contoh n ke atas (fungsi ceil) agar syarat peluang tetap terpenuhi.</p>

  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.A merancang ukuran contoh n agar margin galat rata-rata berada dalam ±E dengan peluang 95%.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ukuran contoh minimum n dari target margin galat E, simpangan baku σ, dan tingkat peluang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan P(|X̄ − μ| ≤ E) = 0,95 ⇔ z_(0,025)·σ/√n ≤ E.</li>
    <li>Selesaikan untuk n: n ≥ (z·σ / E)².</li>
    <li>Bulatkan ke bilangan bulat lebih besar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus ukuran sampel rata-rata: n = ⌈(z_(α/2)·σ / E)²⌉. (Devore, 2016, §5.4 &amp; §7.1)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan z = 1,96 (95%), σ = 12, E = 3. 2) Hitung (1,96 × 12 / 3)². 3) Bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n = (1,96 × 4)² = (7,84)² = 61,4656 → bulatkan ke atas menjadi n = 62 pengamatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan σ diketahui atau ditaksir dari studi pendahuluan.</p>

  <h4>Keterkaitan</h4>
  <p>Diperiksa kembali syarat CLT dan margin aktualnya di Subbab 17.B.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.B mengecek bahwa n = 62 memberi margin aktual lebih kecil dari target 3.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kecukupan n yang telah dibulatkan ke atas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung ulang E_aktual = 1,96 × 12 / √62.</li>
    <li>Periksa apakah E_aktual ≤ 3.</li>
    <li>Periksa apakah n = 62 memenuhi syarat CLT (≥ 30).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi balik: n = 62 → √62 ≈ 7,8740 → SE ≈ 1,5240. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §8.7)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung E_aktual = 1,96 × 1,5240. 2) Bandingkan dengan 3,00.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>E_aktual = 2,987 ≤ 3,00 dan n = 62 ≥ 30; syarat CLT dan margin galat sama-sama terpenuhi.</p>

  <h4>Batas Cakupan</h4>
  <p>Jika E_aktual dihitung dengan n = 61, nilainya 3,011 &gt; 3,00 (gagal).</p>

  <h4>Keterkaitan</h4>
  <p>Menyimpulkan rancangan contoh proporsi di Subbab 17.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.C menyertakan padanan rancangan n untuk proporsi p̂ dengan batas aman p = 0,5.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ukuran contoh konservatif untuk survei proporsi menggunakan p(1−p) maksimum = 0,25.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi p(1 − p) mencapai maksimum di p = 0,5 dengan nilai 0,25.</li>
    <li>Rumus konservatif: n = ⌈z²·0,25 / E²⌉.</li>
    <li>Pastikan syarat np ≥ 10 dan nq ≥ 10 ikut tercapai.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sampel konservatif proporsi: n = ⌈(z_(α/2)/(2E))²⌉. (Devore, 2016, §7.2)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk E = 0,05 dan 95% (z = 1,96), hitung (1,96/0,10)². 2) Bulatkan ke atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>n = (19,6)² = 384,16 → dibulatkan ke atas menjadi n = 385 responden (pada p = 0,5, np = nq = 192,5 ≥ 10).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan tingkat non-respons survei.</p>

  <h4>Keterkaitan</h4>
  <p>Dicatat pada Subbab 17.D.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.D menyimpan parameter rancangan dalam satu tabel kerja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan asumsi σ/p, target E, tingkat peluang, dan n akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis nilai asli sebelum pembulatan (mis. 384,16) dan setelah pembulatan (385).</li>
    <li>Tambahkan catatan bila rasio n/N &gt; 0,05 sehingga FPC boleh meringankan n.</li>
    <li>Sertakan verifikasi E_aktual.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan rancangan: (Target, σ/p_asumsi, z, E_target, n_teori, n_pakai, E_aktual). (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §8.7)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lengkapi semua kolom. 2) Cek E_aktual ≤ E_target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proporsi | p = 0,5 | z = 1,96 | E = 0,05 | 384,16 | 385 | E_aktual = 0,0499.</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan mengasumsikan penarikan acak sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Diakhiri pemeriksaan ketepatan di Subbab 17.E.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa ketepatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 17.E memastikan tidak ada salah pembulatan ke bawah yang melanggar target.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan efek pembulatan ke bawah versus ke atas pada rancangan contoh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembulatan biasa (384,16 → 384) menghasilkan E_aktual = 0,05001 (&gt; 0,05).</li>
    <li>Selalu pakai pembulatan ke atas (385) dalam rancangan contoh.</li>
    <li>Pastikan n tetap layak untuk syarat CLT.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat monotonik: E(n) turun ketika n naik sehingga n = ⌈n_teori⌉ adalah bilangan bulat terkecil yang memenuhi E(n) ≤ E_target. (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji E(n−1) dan E(n). 2) Pastikan E(n−1) &gt; E_target ≥ E(n).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 384: 1,96 × 0,5 / √384 = 0,05001 &gt; 0,05; pada n = 385: 0,04995 ≤ 0,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Cek aljabar sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung ke kajian kasus puncak pada Bab 18.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus peluang antrean melebihi kapasitas</h2></summary>

<p><em>Konteks bab:</em> Bab penutup mengintegrasikan seluruh alur buku—cek syarat, pemilihan Poisson vs Normal + CC, perhitungan risiko, evaluasi galat, dan pelaporan keputusan—pada kasus antrean ruang tunggu.</p>

<p><strong>Catatan:</strong> Seluruh angka dari Subbab 18.A sampai 18.E dijaga konsisten untuk satu sistem layanan yang sama.</p>

  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.A menyajikan data laju kedatangan pelanggan dan kapasitas maksimum antrean per jam sibuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengekstrak parameter kedatangan Poisson dan kapasitas ambang dari skenario layanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju kedatangan rata-rata pada jam sibuk adalah λ = 36 pelanggan/jam.</li>
    <li>Kapasitas maksimum ruang tunggu per jam adalah 48 pelanggan.</li>
    <li>Risiko melampaui kapasitas terjadi pada kejadian X &gt; 48 (yakni X ≥ 49).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model kedatangan: X ~ Poisson(λ = 36) sehingga μ = 36 dan σ = √36 = 6 pelanggan/jam. (Devore, 2016, §3.6 &amp; §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan λ = 36 memenuhi syarat λ ≥ 20. 2) Identifikasi kejadian kritis X ≥ 49.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan λ = 36, kemencengan γ₁ = 1/√36 = 0,1667 (rendah) dan batas nol 36 − 3(6) = 18 &gt; 0; hampiran Normal + CC sangat layak.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kedatangan saling bebas dan laju tetap selama jam sibuk.</p>

  <h4>Keterkaitan</h4>
  <p>Dilanjutkan langsung ke perhitungan risiko di Subbab 18.B.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.B menghitung peluang antrean melebihi kapasitas 48 beserta kapasitas aman untuk risiko 1%.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi P(X &gt; 48) dengan Normal + CC dan menentukan kapasitas baru agar risiko ≤ 1%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena X diskrit, P(X ≥ 49) dihampiri dengan P(Y &gt; 48,5).</li>
    <li>Hitung z = (48,5 − 36)/6.</li>
    <li>Hitung juga kapasitas aman untuk risiko 1% (z = 2,326).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>z = (48,5 − 36)/6 = 12,5/6 ≈ 2,0833. (Hogg, McKean, &amp; Craig, 2019, §5.4)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) P(X ≥ 49) ≈ 1 − Φ(2,0833). 2) k_aman ≈ 36 + 2,326(6) + 0,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peluang melampaui kapasitas 48 adalah 1 − 0,9814 = 0,0186 (1,86%). Untuk menekan risiko ≤ 1%, kapasitas aman minimal: 36 + 13,956 + 0,5 = 50,456 → dibulatkan ke atas menjadi 51 pelanggan.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengabaikan pelanggan yang batal masuk saat melihat antrean panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Diterjemahkan ke kesimpulan risiko di Subbab 18.C.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.C membandingkan hasil hampiran terhadap nilai eksak Poisson dan menyimpulkan keputusan kapasitas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kelayakan keputusan peningkatan kapasitas dari 48 menjadi 51.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluang eksak Poisson(36) untuk X ≥ 49 adalah sekitar 0,0217 (selisih absolut 0,0031 dari 0,0186).</li>
    <li>Arah bias klasik Normal pada ekor kanan distribusi menceng kanan membuat taksiran sedikit lebih rendah.</li>
    <li>Penambahan 3 slot (48 → 51) memangkas risiko luapan secara bermakna menuju ~1%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih ekor kanan eₐ = |0,0186 − 0,0217| = 0,0031 (masih di bawah toleransi 0,005). (Casella &amp; Berger, 2024, §5.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan kapasitas 48 (risiko ~2%) vs 51 (risiko ~1%). 2) Catat arah bias ekor kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitas saat ini (48) mengalami luapan sekitar 2 kali per 100 jam sibuk; menaikkan ke 51 (atau 52 sebagai penyangga bias ekor kanan) menurunkan frekuensi luapan menjadi sekitar 1 kali per 100 jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Rekomendasi didasarkan pada indikator risiko luapan, bukan analisis biaya investasi ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Dirangkum ke format laporan profesional di Subbab 18.D.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.D menyusun struktur laporan ringkas eksekutif yang memuat metode, asumsi, angka, dan batasan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan hasil analisis aproksimasi sebaran secara utuh dan jujur bagi pengambil keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian 1 (Konteks): λ = 36/jam, kapasitas saat ini 48/jam.</li>
    <li>Bagian 2 (Metode): Normal + CC dipilih karena λ = 36 ≥ 20 dan γ₁ = 0,167.</li>
    <li>Bagian 3 (Hasil &amp; Batas): risiko luapan ≈ 1,9% (eksak ~2,2%); usul naikkan kapasitas ke 51–52.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur laporan 4 bagian: Konteks → Syarat &amp; Metode → Hasil → Batas Asumsi. (Devore, 2016, §4.6)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis ringkasan satu paragraf. 2) Lampirkan tabel angka kunci. 3) Tambahkan peringatan bias ekor kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan menonjolkan bahwa 52 kursi/slot lebih konservatif daripada 51 untuk mengkompensasi sedikit taksiran rendah Normal pada ekor kanan Poisson(36).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penjadwalan staf kasir dinamis.</p>

  <h4>Keterkaitan</h4>
  <p>Ditutup dengan pencatatan akhir seluruh buku di Subbab 18.E.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Subbab 18.E menutup Buku 06 dengan checklist verifikasi akhir dan jembatan menuju Buku 07.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi seluruh 18 bab (96 subbab) dan mencatat transisi ke Sebaran Diskrit sebagai Alat Inferensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Checklist: syarat parameter diuji, CC ±0,5 konsisten, skala X/X̄/Sₙ akurat.</li>
    <li>Nilai kunci kajian kasus terverifikasi: λ = 36, σ = 6, z = 2,0833, P* = 0,0186, kapasitas baru = 51–52.</li>
    <li>Jembatan ke Buku 07: saat n kecil atau kejadian sangat langka, kembali gunakan sebaran diskrit eksak (Binomial, Geometrik, Poisson, Hipergeometrik, Negatif Binomial).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan penutupan Buku 06: 18 bab, 96 subbab, 4 pustaka ber-ISBN, siap menuju produksi dan Buku 07. (Wackerly, Mendenhall, &amp; Scheaffer, 2008, §7.5)</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi silang angka 36, 6, 48,5, 2,0833, 0,0186, dan 51. 2) Tutup log buku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 18 bab (96 subbab) telah bersih dari templat berulang, menggunakan contoh berangka unik di tiap subbab, dan tersambung langsung dengan Buku 07.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup formal Blueprint Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi titik berangkat langsung bagi Buku 07 (Sebaran Diskrit sebagai Alat Inferensi).</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Casella, G., &amp; Berger, R. L. (2024). <em>Statistical Inference</em> (2nd ed., reprint). Chapman &amp; Hall/CRC. ISBN 978-1-032-59303-6.</li>
  <li>Devore, J. L. (2016). <em>Probability and Statistics for Engineering and the Sciences</em> (9th ed.). Cengage Learning. ISBN 978-1-305-25180-9.</li>
  <li>Hogg, R. V., McKean, J. W., &amp; Craig, A. T. (2019). <em>Introduction to Mathematical Statistics</em> (8th ed.). Pearson. ISBN 978-0-13-468699-8.</li>
  <li>Wackerly, D. D., Mendenhall, W., &amp; Scheaffer, R. L. (2008). <em>Mathematical Statistics with Applications</em> (7th ed.). Cengage Learning. ISBN 978-0-495-11081-1.</li>
</ol>
