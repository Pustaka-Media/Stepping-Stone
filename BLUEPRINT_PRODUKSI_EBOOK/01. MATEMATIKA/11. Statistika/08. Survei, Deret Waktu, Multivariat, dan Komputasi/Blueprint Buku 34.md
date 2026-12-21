<h1>Analisis Deret Waktu dan Peramalan</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 11. Statistika | Rumpun 08. Survei, Deret Waktu, Multivariat, dan Komputasi | Berkas: Blueprint Buku 34.md | Level: Sarjana Awal / Praktisi Analitik | Struktur: 18 Bab, 93 Subbab (variasi 5–6 subbab per bab).</p>

<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan kemampuan konseptual, matematis, dan terapan untuk memvisualisasikan serta mendiagnosis data deret waktu, membedakan pola tren, musiman, siklik, dan white noise, menerapkan perataan bergerak, penghalusan eksponensial (ETS), dekomposisi (klasik dan STL), serta model stokastik Box-Jenkins (AR, MA, ARIMA, SARIMA), mengevaluasi ketepatan ramalan dengan validasi waktu bebas kebocoran, dan menyampaikan ketidakpastian prediksi untuk pengambilan keputusan.</p>

<p><strong>Batas Cakupan:</strong> Analisis deret waktu univariat — tren, musiman, siklus, perataan bergerak, penghalusan eksponensial (ETS), dekomposisi, serta pengantar AR, MA, ARIMA, dan SARIMA — beserta evaluasi ketepatan ramalan dan interval prediksi. Desain survei dibahas pada Buku 33, sedangkan pemodelan multivariat dibahas pada buku lanjutan.</p>

<h2>Daftar Bab Buku 34</h2>

<details>
<summary><h2>Bab 1: Gagasan deret waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ciri khas data berurutan menurut waktu, ketergantungan lag, serta batas peramalan dibanding regresi potong lintang.</p>
  <details>
  <summary><h3>A. Pengertian deret waktu dan indeks pengamatan berurutan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan data deret waktu dari data potong lintang (cross-section).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi struktur waktu, frekuensi pengamatan, dan panjang seri pada suatu dataset nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks waktu diskret t = 1, 2, ..., T dengan selang teratur</li>
    <li>Frekuensi harian, mingguan, bulanan, dan triwulanan</li>
    <li>Peran urutan dalam membentuk ketergantungan serial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret waktu adalah barisan pengamatan terurut {y_t : t = 1, 2, ..., T} yang dicatat pada selang waktu berurutan (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan jarak antar-titik waktu seragam. 2. Urutkan data dari paling lama ke terbaru. 3. Tandai nilai hilang atau duplikat stempel waktu sebelum memodelkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penjualan listrik bulanan suatu kota dari Januari 2022 sampai Desember 2025 membentuk deret waktu berfrekuensi bulanan dengan T = 48 pengamatan. Latihan: bedakan mana yang termasuk deret waktu di antara lima contoh dataset bisnis.</p>
  <h4>Batas Cakupan</h4>
  <p>Deret waktu berjarak waktu tidak teratur (irregularly spaced) dibahas pada literatur lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembacaan grafik dan pola komponen pada Bab 2–5 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengacak urutan baris data deret waktu seperti saat membagi data uji pada klasifikasi biasa.</p>
  </details>
  <details>
  <summary><h3>B. Autokorelasi dan ketergantungan antar-waktu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pengamatan berdekatan cenderung saling terkait dan melanggar asumsi independensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan makna koefisien autokorelasi lag-k pada pola deret waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi lag y_{t−k} dan kovarians serial</li>
    <li>Arti ρ_k positif, negatif, dan mendekati nol</li>
    <li>Peran fungsi autokorelasi (ACF) dalam diagnosis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Autokorelasi lag-k didefinisikan sebagai ρ_k = Corr(y_t, y_{t−k}) dengan nilai dalam rentang [−1, 1] (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Geser seri sejauh k langkah ke belakang untuk membuat pasangan (y_t, y_{t−k}). 2. Hitung korelasi Pearson pasangan tersebut. 3. Plot ρ_k terhadap k pada korelogram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suhu udara harian di satu kota memiliki autokorelasi lag-1 sangat tinggi (ρ_1 ≈ 0,85) karena cuaca hari ini mirip kemarin. Latihan: perkirakan tanda ρ_12 pada data penjualan payung bulanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan asimtotik Bartlett untuk pita signifikansi penuh berada di buku teori.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat diagnostik utama bagi model AR dan MA pada Bab 9–10 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira autokorelasi rendah pada lag-1 berarti tidak ada pola musiman pada lag-12.</p>
  </details>
  <details>
  <summary><h3>C. Tujuan peramalan: prediksi titik versus prediksi selang</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tujuan deskripsi historis dari peramalan masa depan lengkap dengan ukuran ketidakpastiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan horizon ramalan h dan membedakan ramalan titik ŷ_{T+h|T} dari interval prediksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi horizon ramalan h = 1, 2, ..., H</li>
    <li>Mengapa lebar interval prediksi membesar saat h meningkat</li>
    <li>Kebutuhan bisnis akan batas bawah dan atas risiko</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ramalan h-langkah ke depan ditulis ŷ_{T+h|T} = E[y_{T+h} | y_1, ..., y_T] beserta interval prediksi 95% (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan horizon h yang relevan bagi keputusan (stok minggu depan vs kapasitas tahun depan). 2. Hasilkan nilai titik ŷ. 3. Sertakan selang prediksi untuk menangkap risiko ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peramalan permintaan gudang untuk h = 1 bulan menghasilkan titik 1.200 unit dengan interval 95% [1.050; 1.350]. Latihan: tentukan nilai mana yang tepat untuk menghitung cadangan stok pengaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Peramalan probabilistik nonparametrik dibahas pada topik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tujuan bisnis awal dengan evaluasi ketepatan pada Bab 16 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyampaikan ramalan satu angka pasti tanpa menyebut ketidakpastiannya.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan data deret waktu dari regresi lintas waktu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya menerapkan uji t/F standar regresi ketika galat saling berkorelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep pembagian data latih–uji berurutan waktu (time-based split).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa pembagian acak memicu kebocoran informasi masa depan</li>
    <li>Konsep jendela bergulir (rolling origin) untuk validasi</li>
    <li>Peran variabel lag sebagai prediktor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi deret waktu mewajibkan t_latih &lt; t_uji sehingga model hanya belajar dari masa lalu untuk meramal masa depan (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Potong seri pada titik waktu T_train (misalnya 80% awal). 2. Latih model hanya pada 1..T_train. 3. Uji ramalan pada T_train+1..T. 4. Hitung galat out-of-sample.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data T = 60 bulan, 48 bulan pertama dipakai melatih model dan 12 bulan terakhir dipakai menguji ramalan. Latihan: jelaskan mengapa mengambil 12 bulan acak sebagai data uji memberi kesan akurasi palsu.</p>
  <h4>Batas Cakupan</h4>
  <p>K-fold cross-validation khusus untuk autoregresi non-linier dibahas singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi disiplin evaluasi wajib pada Bab 12, Bab 15, dan Bab 16 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai R² data latih sebagai bukti keandalan ramalan masa depan.</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja sistematis peramalan (forecasting workflow)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tahapan terstruktur dari persiapan data hingga pemantauan kinerja model di produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun peta alur proyek peramalan yang mencakup pembersihan, pemodelan pembanding, dan evaluasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persiapan data dan penyesuaian kalender</li>
    <li>Pemilihan tolok ukur sederhana (naive, seasonal naive)</li>
    <li>Penyetelan model, diagnostik residual, dan pembaruan berkala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur baku terdiri atas: definisi masalah, pengumpulan data, eksplorasi grafis, pemilihan model, estimasi, evaluasi, dan penerapan (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Visualisasikan seri mentah. 2. Tentukan model tolok ukur sederhana. 3. Fit beberapa kandidat model. 4. Bandingkan galat uji dan cek residual white noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tim ritel memulai dari tolok ukur Seasonal Naive (menyamakan ramalan Januari dengan Januari tahun lalu) sebelum menguji model ETS atau ARIMA. Latihan: urutkan enam tahap kerja untuk kasus peramalan kunjungan wisata.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi MLOps otomatis di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kompas besar bagi Bab 2 hingga Bab 18 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan algoritma rumit tanpa membandingkannya dengan ramalan sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Menggambar dan membaca deret</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan diagnostik visual menggunakan plot waktu, plot musiman, korelogram ACF/PACF, dan transformasi stabilisasi ragam.</p>
  <details>
  <summary><h3>A. Plot garis waktu dan identifikasi anomali struktural</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan grafik seri terhadap waktu sebagai langkah inspeksi pertama wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca tren, lonjakan sesaat, perubahan level permanen, serta celah data dari satu plot garis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan skala sumbu y yang proporsional</li>
    <li>Identifikasi perubahan rezim (structural break) dan outlier</li>
    <li>Penandaan tanggal peristiwa penting (hari libur, kebijakan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Plot waktu memetakan pasangan (t, y_t) berurutan sehingga pola makro dan anomali lokal langsung terlihat (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot y_t terhadap t secara utuh tanpa memotong rentang. 2. Tandai puncak/lembah ekstrem beserta tanggalnya. 3. Periksa apakah lebar fluktuasi membesar mengikuti level seri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Plot penjualan daring bulanan menampakkan lonjakan tajam pada bulan Maret setiap tahun sekaligus perubahan level permanen sesudah peluncuran aplikasi baru. Latihan: identifikasi tiga fitur utama dari satu sketsa grafik deret waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Interaktif zooming skala mikro dibahas sebagai alat pendukung.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis terpisah pola tren, musiman, dan siklik pada Bab 3–5 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong sumbu y secara berlebihan sehingga fluktuasi kecil tampak seperti krisis besar.</p>
  </details>
  <details>
  <summary><h3>B. Plot musiman dan sub-seri musiman</h3></summary>
  <p><strong>Catatan:</strong> Mempermudah pembacaan pola berulang tahunan dengan menumpuk kurva setiap tahun pada sumbu bulan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan musiman konsisten dari musiman yang bergeser atau berubah amplitudo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan sumbu x Januari–Desember dengan garis berbeda tiap tahun</li>
    <li>Plot sub-seri untuk melihat rerata tiap bulan lintas tahun</li>
    <li>Mendeteksi pergeseran hari raya (kalender lunar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Plot musiman mengelompokkan pengamatan berdasarkan indeks posisi dalam periode m, yaitu s = (t − 1) mod m + 1 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan panjang periode m (12 untuk bulanan, 4 untuk triwulanan). 2. Gambar satu kurva per siklus tahun. 3. Bandingkan apakah puncak selalu jatuh di bulan yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Grafik musiman permintaan listrik selalu memuncak pada Mei–Juni saat suhu tinggi dan turun pada Desember. Latihan: jelaskan bagaimana pergeseran libur panjang memengaruhi plot musiman.</p>
  <h4>Batas Cakupan</h4>
  <p>Musiman ganda (harian dan mingguan bersamaan) dibahas singkat pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi dekomposisi dan pemodelan musiman pada Bab 4 dan Bab 8 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua puncak tahunan sama tinggi tanpa mengecek perubahan amplitudo.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi Box-Cox dan penyesuaian kalender</h3></summary>
  <p><strong>Catatan:</strong> Menstabilkan ragam yang membesar seiring kenaikan level seri agar model aditif dapat diterapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih transformasi logaritma atau akar kuadrat serta melakukan penyesuaian jumlah hari kerja per bulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan log(y_t) saat ragam proporsional terhadap level</li>
    <li>Koreksi jumlah hari dalam bulan (Februari 28 vs Maret 31)</li>
    <li>Inflasi dan konversi ke nilai riil untuk data ekonomi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi Box-Cox didefinisikan sebagai w_t = log(y_t) untuk λ = 0 dan w_t = (y_t^λ − 1)/λ untuk λ ≠ 0 (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ayunan musiman melebar ketika level naik. 2. Terapkan logaritma bila rasio puncak/lembah tampak stabil. 3. Bagi total penjualan bulanan dengan jumlah hari bila membandingkan antar-bulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penjualan Februari (28 hari) terlihat turun 9,7% dari Januari (31 hari), padahal rata-rata penjualan hariannya justru sama. Latihan: hitung ulang rasio penjualan harian untuk dua bulan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi parameter λ maksimum likelihood diserahkan ke perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan syarat ragam konstan terpenuhi sebelum pemodelan ARIMA Bab 11 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mentransformasikan balik (eksponensial) hasil ramalan sehingga satuan menjadi keliru.</p>
  </details>
  <details>
  <summary><h3>D. Membaca plot ACF (korelogram) dan pita batas signifikan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan bentuk penurunan batang ACF menjadi petunjuk tren, musiman, atau white noise.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi pola peluruhan lambat (nonstasioner), gelombang musiman, dan pemotongan tajam (cut-off).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita batas ±1,96/√T untuk white noise</li>
    <li>Tanda tren: ACF turun sangat lambat</li>
    <li>Tanda musiman: lonjakan pada lag m, 2m, 3m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret white noise sepanjang T, sekitar 95% koefisien autokorelasi sampel r_k diharapkan jatuh dalam rentang ±1,96/√T (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung batas ±1,96/√T. 2. Plot r_k dari k = 1 hingga maksimal min(24, T/4). 3. Periksa apakah batang turun lambat (tren) atau melonjak berulang di kelipatan m (musiman).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk T = 100 bulan, batas pita signifikan white noise adalah ±1,96/10 = ±0,196. Jika r_1 = 0,88, r_2 = 0,77, dan r_3 = 0,68, deret kuat mengandung tren. Latihan: hitung batas pita untuk T = 64.</p>
  <h4>Batas Cakupan</h4>
  <p>Pita koreksi Bartlett khusus MA(q) tidak diturunkan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar identifikasi orde model pada Bab 9–11 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan 1 dari 20 batang yang sedikit melewati pita sebagai bukti pasti adanya pola.</p>
  </details>
  <details>
  <summary><h3>E. Membaca plot PACF dan perbandingannya dengan ACF</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan autokorelasi parsial untuk menyaring hubungan tak langsung melalui lag perantara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan pasangan ACF dan PACF sebagai petunjuk awal membedakan proses AR dari MA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi korelasi parsial φ_{kk} setelah mengontrol lag 1..k−1</li>
    <li>Pola khas AR(p): PACF terpotong setelah lag p</li>
    <li>Pola khas MA(q): ACF terpotong setelah lag q</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Autokorelasi parsial lag-k adalah koefisien terakhir φ_{kk} dalam regresi linear y_t pada y_{t−1}, ..., y_{t−k} (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan ACF dan PACF secara berdampingan. 2. Jika ACF meluruh eksponensial dan PACF berhenti di lag p, kandidat kuat adalah AR(p). 3. Jika kebalikannya, pertimbangkan MA(q).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika PACF hanya signifikan di lag 1 (φ_{11} = 0,72) sementara ACF meluruh 0,72; 0,52; 0,37, data konsisten dengan proses AR(1). Latihan: tentukan kandidat orde bila ACF hanya signifikan di lag 1 dan 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk model campuran ARMA, pola ACF/PACF sama-sama meluruh sehingga perlu AICc.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan visual menuju Bab 9, Bab 10, dan Bab 11 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca PACF lag-1 terpisah tanpa membandingkannya dengan pola ACF.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pola tren</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengenalan, pemodelan tren linier/nonlinier, pembedaan tren deterministik vs stokastik, serta teknik diferensiasi.</p>
  <details>
  <summary><h3>A. Tren linier versus tren nonlinier (polinomial dan log-linier)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arah perubahan jangka panjang baik yang bergerak lurus maupun melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih bentuk fungsi tren sederhana yang sesuai dengan perilaku data tanpa overfitting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan tren linier T_t = a + b·t</li>
    <li>Tren kuadratik dan eksponensial (pertumbuhan persentase konstan)</li>
    <li>Risiko ekstrapolasi liar pada polinomial derajat tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tren linier memenuhi T_t = β₀ + β₁·t dengan laju perubahan konstan β₁ per satuan waktu (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot seri terhadap t. 2. Fit garis lurus atau log-linier bila pertumbuhan berbentuk persentase tetap. 3. Periksa pola residual apakah masih melengkung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pendapatan tahunan tumbuh stabil Rp2 miliar per tahun mengikuti tren linier; sebaliknya pertumbuhan pengguna yang naik 8% per bulan lebih cocok dimodelkan lewat log(y_t). Latihan: hitung proyeksi 3 langkah dari T_t = 50 + 4·t pada t = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Splines dan regresi nonparametrik tidak dibahas di bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi dekomposisi Bab 8 dan penghalusan Holt Bab 7 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang polinomial derajat 5 hanya demi mengejar R² tinggi sehingga ramalan masa depan anjlok tajam.</p>
  </details>
  <details>
  <summary><h3>B. Tren deterministik versus tren stokastik (random walk)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan seri yang selalu kembali ke garis tren dari seri yang guncangannya bersifat permanen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan tren cukup dimodelkan dengan regresi t dan kapan wajib menggunakan diferensiasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri tren deterministik: guncangan bersifat sementara</li>
    <li>Ciri random walk dengan drift: guncangan menumpuk permanen</li>
    <li>Perbedaan lebar interval ramalan jangka panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Random walk dengan drift berbentuk y_t = c + y_{t−1} + ε_t, sehingga ragamnya bertambah linier mengikuti waktu t·σ² (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek perilaku visual terhadap guncangan besar. 2. Bandingkan hasil regresi tren versus diferensiasi pertama. 3. Gunakan uji akar unit sebagai penguat keputusan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Harga saham harian umumnya berperilaku mendekati random walk (guncangan permanen), sedangkan suhu rata-rata harian kembali ke siklus normal. Misalnya untuk random walk dengan σ = 4, setengah lebar interval 95% (±1,96·σ·√h) naik dari ±7,84 pada h = 1 menjadi ±24,79 pada h = 10. Latihan: jelaskan perbedaan perilaku interval ramalan h = 10 pada kedua jenis tren.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan formal distribusi Dickey-Fuller di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat utama penentuan orde d dalam ARIMA Bab 11 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan garis tren linier pada random walk lalu mengira hasilnya sudah stasioner.</p>
  </details>
  <details>
  <summary><h3>C. Operator selisih (differencing) tingkat pertama dan kedua</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan diferensiasi sebagai cara standar menghilangkan tren stokastik dan menstasionerkan rerata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung seri diferensiasi pertama Δy_t dan memantau bahaya over-differencing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi operator mundur B dan selisih Δy_t = y_t − y_{t−1}</li>
    <li>Kapan diferensiasi kedua Δ²y_t diperlukan</li>
    <li>Tanda over-differencing: ACF lag-1 negatif tajam (≈ −0,5)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diferensiasi pertama didefinisikan oleh Δy_t = (1 − B)y_t = y_t − y_{t−1} (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih berurutan y_t − y_{t−1}. 2. Plot ulang dan cek ACF. 3. Berhenti jika seri sudah stasioner; jangan memaksa Δ²y_t tanpa alasan kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari seri [100, 104, 110, 115, 122], seri Δy_t adalah [4, 6, 5, 7] yang berfluktuasi stabil di sekitar rerata 5,5. Latihan: hitung Δy_t dan Δ²y_t untuk seri [10, 13, 18, 25, 34].</p>
  <h4>Batas Cakupan</h4>
  <p>Diferensiasi fraksional berada di literatur lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada penentuan orde d di Bab 11 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan diferensiasi dua kali secara otomatis sehingga justru menggandakan ragam galat.</p>
  </details>
  <details>
  <summary><h3>D. Detrending dan pembacaan pola residual sesudah tren diangkat</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan cara memisahkan arah jangka panjang agar pola musiman dan siklik tampak lebih jernih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung seri bebas tren (detrended series) dan menilai apakah masih tersisa struktur sistematis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan y_t − T̂_t pada model aditif</li>
    <li>Pembagian y_t / T̂_t pada model multiplikatif</li>
    <li>Pemeriksaan fluktuasi di sekitar nol atau satu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen sisa pasca-detrending adalah d_t = y_t − T̂_t (aditif) atau d_t = y_t / T̂_t (multiplikatif) (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Estimasi garis tren T̂_t. 2. Kurangkan (atau bagi) nilai aktual terhadap T̂_t. 3. Plot d_t untuk mencari pola musiman atau siklus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sesudah tren penjualan kuartalan naik diangkat, terlihat jelas pola berulang tiap kuartal IV melonjak +25 unit di atas garis tren. Latihan: tentukan apakah sisa pasca-detrending memakai pengurangan atau pembagian bila amplitudo melebar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyaringan Hodrick-Prescott secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 langsung ke pola musiman Bab 4 dan dekomposisi Bab 8 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa tren hasil sampel pendek sangat peka terhadap satu lonjakan di ujung akhir seri.</p>
  </details>
  <details>
  <summary><h3>E. Tren melandai (damped trend) untuk peramalan jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa proyeksi garis lurus tak terbatas sering tidak realistis dalam perencanaan bisnis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami efek parameter redaman φ (0,8 ≤ φ ≤ 0,98) terhadap kehati-hatian ramalan jangka panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku pasar jenuh dan batas kapasitas fisik</li>
    <li>Persamaan tren teredam dengan penjumlahan geometrik φ</li>
    <li>Keunggulan empiris metode damped trend dalam kompetisi peramalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tren teredam menurunkan kemiringan ramalan setiap langkah oleh faktor 0 &lt; φ &lt; 1 sehingga kurva akhirnya mendatar (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih apakah tren mungkin berlanjut konstan selamanya. 2. Bila tidak, aktifkan parameter redaman φ (misalnya 0,90). 3. Bandingkan galat uji horizon panjang terhadap tren linier murni.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penjualan layanan internet tumbuh pesat 20% setahun di awal, namun proyeksi lima tahun ke depan harus diredam karena jumlah rumah tangga memiliki batas atas. Latihan: bandingkan proyeksi h = 10 untuk b = 5 dengan φ = 1 vs φ = 0,9.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk matematis ETS(A,Ad,N) dirinci lebih lanjut pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan transisi ke penghalusan eksponensial Holt di Bab 7 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi pertumbuhan tinggi dua tahun terakhir menjadi garis lurus sepuluh tahun.</p>
  </details>
  <details>
  <summary><h3>F. Uji keberadaan tren secara sederhana dan hati-hati</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah pemeriksaan awal apakah kemiringan tren nyata secara statistik atau sekadar kebetulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kestabilan arah tren dengan membandingkan paruh awal dan akhir seri serta memeriksa galat baku kemiringan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kemiringan dengan koreksi autokorelasi residual</li>
    <li>Bahaya salah mengira random walk memiliki tren signifikan</li>
    <li>Pemeriksaan arah tren pada jendela berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji signifikansi tren klasik tidak sah apabila residual ε_t saling berkorelasi kuat (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fit garis tren sementara. 2. Periksa ACF residual. 3. Jika residual masih berautokorelasi tinggi, gunakan diferensiasi atau model galat ARIMA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah seri random walk murni sering tampak memiliki kemiringan signifikan bila diuji memakai regresi OLS biasa tanpa mengecek ACF residualnya. Latihan: identifikasi alasan mengapa p-value regresi tren OLS bisa menipu.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji nonparametrik Mann-Kendall disinggung singkat sebagai alternatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebelum memasuki pengamatan pola musiman pada Bab 4 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan adanya tren jangka panjang hanya dari 6–8 pengamatan berurutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pola musiman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengenalan periode musiman m, perbedaan musiman aditif vs multiplikatif, diferensiasi musiman, dan variabel boneka musiman.</p>
  <details>
  <summary><h3>A. Pengertian pola musiman dan panjang periode m</h3></summary>
  <p><strong>Catatan:</strong> Membedakan fluktuasi berulang dengan periode tetap dari pola siklik yang panjangnya berubah-ubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan nilai m yang tepat sesuai frekuensi data (m = 4, 7, 12, 24, 52).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan frekuensi pencatatan dengan m</li>
    <li>Ciri kalender tetap: puncak selalu kembali tiap m langkah</li>
    <li>Perbedaan musiman tetap versus musiman berganda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret bermusim periode m memenuhi pola berulang mendekati s_t ≈ s_{t−m} untuk setiap t (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi frekuensi pencatatan data. 2. Tentukan panjang satu siklus kalender alami m. 3. Konfirmasi melalui lonjakan pada lag m, 2m di plot ACF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penjualan harian kafe memiliki m = 7 (pola akhir pekan), data triwulanan memiliki m = 4, dan data bulanan memiliki m = 12. Latihan: tentukan nilai m untuk data beban listrik per jam selama sebulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Musiman panjang tak bulat (52,18 minggu/tahun) hanya disebut singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemodelan dekomposisi Bab 8 dan Holt-Winters Bab 7 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut lonjakan ekonomi 4 tahunan sebagai pola musiman padahal itu adalah siklus.</p>
  </details>
  <details>
  <summary><h3>B. Musiman aditif versus musiman multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah besar ayunan musiman tetap dalam satuan asli atau tetap dalam persentase terhadap level tren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih model Y = T + S + E (aditif) atau Y = T × S × E (multiplikatif) dari inspeksi grafik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri visual amplitudo konstan vs mengembang</li>
    <li>Indeks musiman jumlah nol (aditif) vs rata-rata satu (multiplikatif)</li>
    <li>Kaitan model multiplikatif dengan transformasi logaritma</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model aditif Σ_{j=1}^m S_j = 0, sedangkan pada model multiplikatif (1/m)Σ_{j=1}^m S_j = 1 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan selisih puncak minus lembah antara awal dan akhir seri. 2. Jika selisih stabil, pilih aditif. 3. Jika rasio puncak/lembah stabil, pilih multiplikatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika penumpang bandara naik dari 1 juta menjadi 4 juta setahun dan lonjakan Desember ikut membesar dari +200 ribu menjadi +800 ribu (+20%), pola tersebut bersifat multiplikatif. Latihan: tentukan jenis musiman untuk tiga contoh grafik penjualan.</p>
  <h4>Batas Cakupan</h4>
  <p>Model campuran aditif-multiplikatif dalam ETS diringkas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada Bab 8 dekomposisi klasik dan STL (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan model aditif pada seri ber-amplitudo melebar sehingga ramalan lembah menjadi negatif.</p>
  </details>
  <details>
  <summary><h3>C. Indeks musiman dan penyesuaian musiman (seasonal adjustment)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menghitung faktor musiman untuk membersihkan data ekonomi dari efek kalender rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung seri yang telah disesuaikan musimannya agar perbandingan antar-bulan menjadi adil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti angka indeks musiman (misalnya 1,25 = 25% di atas rerata)</li>
    <li>Pengurangan S_t (aditif) atau pembagian S_t (multiplikatif)</li>
    <li>Alasan BPS dan bank sentral merilis angka seasonally adjusted</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seri disesuaikan musiman adalah y_t^{SA} = y_t − S_t (aditif) atau y_t^{SA} = y_t / S_t (multiplikatif) (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dapatkan estimasi indeks musiman S_j untuk tiap posisi musim. 2. Sesuaikan nilai aktual tiap bulan. 3. Bandingkan perubahan bulan ke bulan pada seri SA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila penjualan aktual Desember Rp150 juta dan indeks musiman Desember adalah 1,25, maka penjualan disesuaikan musimannya adalah 150/1,25 = Rp120 juta. Latihan: tentukan apakah kenaikan aktual dari November (Rp100 juta, indeks 0,80) ke Desember benar-benar pertumbuhan sejati.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma X-13ARIMA-SEATS tidak diturunkan secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar interpretasi indikator makro pada Bab 15 dan 17 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumumkan 'krisis penjualan' setiap Januari padahal penurunan tersebut memang pola rutin pasca-liburan.</p>
  </details>
  <details>
  <summary><h3>D. Diferensiasi musiman untuk menstasionerkan pola berulang</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan operator selisih berjarak m untuk menghapus komponen musiman sebelum pemodelan SARIMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung Δ_m y_t = y_t − y_{t−m} dan memahami efek gabungannya dengan diferensiasi biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi (1 − B^m)y_t</li>
    <li>Pembandingan seri bulanan terhadap bulan yang sama tahun lalu</li>
    <li>Kapan kombinasi Δ·Δ_m diperlukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diferensiasi musiman periode m adalah Δ_m y_t = (1 − B^m)y_t = y_t − y_{t−m} (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kurangkan setiap pengamatan dengan nilai m langkah sebelumnya. 2. Periksa plot dan ACF hasil selisih musiman. 3. Tambah Δ pertama bila tren masih tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data penjualan Januari 2025 sebesar 420 dikurangi Januari 2024 sebesar 390 menghasilkan Δ_{12} = +30 (pertumbuhan tahun-ke-tahun). Latihan: sebutkan berapa banyak pengamatan awal yang hilang saat melakukan Δ_{12} sekaligus Δ_1.</p>
  <h4>Batas Cakupan</h4>
  <p>Order musiman D umumnya dibatasi 0 atau 1 agar tidak over-differencing.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat pemodelan SARIMA pada Bab 11 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil selisih lag-1 untuk mencoba menghapus siklus tahunan pada data bulanan.</p>
  </details>
  <details>
  <summary><h3>E. Variabel boneka (dummy) musiman dan deret Fourier</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pendekatan regresi untuk menangkap pola musiman yang tetap dan stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun m − 1 variabel dummy musiman tanpa jebakan multikolinearitas sempurna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan memakai m − 1 indikator (bukan m)</li>
    <li>Interpretasi koefisien relatif terhadap kategori acuan</li>
    <li>Pengantar sinus-kosinus (Fourier) untuk m besar seperti harian/jam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model regresi musiman memakai Σ_{j=1}^{m−1} γ_j·D_{j,t} di mana D_{j,t} = 1 jika waktu t jatuh pada musim j (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan satu bulan/hari sebagai kategori acuan. 2. Buat m − 1 kolom indikator biner. 3. Estimasi koefisien γ_j dan periksa ACF residualnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data triwulanan (m = 4), cukup membuat 3 dummy (Q2, Q3, Q4) dengan Q1 sebagai patokan. Jika koefisien Q4 = +35, rata-rata Q4 melampaui Q1 sebesar 35 unit. Latihan: berapa dummy yang dibutuhkan untuk data mingguan m = 52?</p>
  <h4>Batas Cakupan</h4>
  <p>Harmonik Fourier tingkat tinggi hanya dikenalkan secara konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode pembanding regresi terhadap ETS pada Bab 7 dan Bab 18 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan semua m dummy sekaligus bersama intersep sehingga matriks menjadi singular.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pola siklik dan tak beraturan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan komponen siklus berjangka panjang tak tetap, komponen acak tak terduga (noise), serta deteksi guncangan ekstrem.</p>
  <details>
  <summary><h3>A. Membedakan pola siklik dari pola musiman</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerancuan konseptual antara ayunan kalender tetap dan gelombang ekonomi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan pola naik-turun suatu grafik sebagai musiman atau siklik berdasarkan keteraturan periodenya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang periode tetap (musiman) vs berubah-ubah (siklik, umumnya ≥2 tahun)</li>
    <li>Kaitan siklus dengan kondisi makroekonomi dan bisnis</li>
    <li>Mengapa siklus jauh lebih sulit diramal daripada musiman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen siklik adalah naik-turun berdurasi lebih dari satu tahun dengan periode dan amplitudo tidak tetap (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur jarak puncak-ke-puncak dalam satuan waktu. 2. Bila jaraknya konsisten dan terkait kalender, itu musiman. 3. Bila bervariasi 3–7 tahun tanpa jadwal pasti, itu siklik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Siklus ekspansi-resesi ekonomi bisa berlangsung 4 tahun pada satu dekade dan 8 tahun pada dekade berikutnya. Latihan: klasifikasikan lima contoh fluktuasi menjadi tren, musiman, atau siklik.</p>
  <h4>Batas Cakupan</h4>
  <p>Filter siklus frekuensi band-pass berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi komponen Bab 3–4 sebelum pemodelan dekomposisi Bab 8 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan siklus bisnis tak teratur ke dalam parameter musiman m tetap.</p>
  </details>
  <details>
  <summary><h3>B. Komponen tak beraturan (irregular) dan white noise</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan syarat 'derau putih' sebagai tolok ukur ideal bahwa seluruh pola telah berhasil diekstraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah sisa (residual) model berperilaku seperti white noise dengan rerata nol dan tanpa autokorelasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat white noise: E[ε_t] = 0, Var(ε_t) = σ², Corr(ε_t, ε_{t−k}) = 0</li>
    <li>Peran plot residual dan uji Ljung-Box</li>
    <li>Implikasi bila residual belum bersih (informasi tersisa)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret {ε_t} disebut white noise jika tak berkorelasi antar-waktu, ber-rerata nol, dan ber-ragam konstan σ² (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung residual e_t = y_t − ŷ_t. 2. Plot e_t terhadap waktu dan ACF residual. 3. Pastikan hampir seluruh batang ACF berada dalam ±1,96/√T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model penjualan yang meninggalkan autokorelasi residual r_1 = 0,55 menandakan masih ada pola jangka pendek yang belum tertangkap. Latihan: evaluasi dua grafik ACF residual untuk menentukan model mana yang sudah memadai.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji heteroskedastisitas ARCH hanya disebut sebagai batas cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat lulus diagnostik residual pada Bab 9–11 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap model sudah sempurna hanya karena galat rata-ratanya nol padahal autokorelasinya tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Deteksi pencilan (outlier), lonjakan sesaat, dan pergeseran level</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kejadian langka tak terduga (misalnya gangguan pasokan) dari komponen pola rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali jenis-jenis anomali utama dalam seri waktu beserta dampaknya terhadap model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Additive outlier (lonjakan satu titik)</li>
    <li>Level shift (lonjakan permanen ke tingkat baru)</li>
    <li>Temporary change (lonjakan meluruh eksponensial)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Outlier deret waktu dapat mendistorsi estimasi parameter penghalusan serta melebarkan interval prediksi secara buatan (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa titik residual |e_t| &gt; 3·σ. 2. Telusuri penyebab operasional di tanggal tersebut. 3. Jangan menghapus titik sebelum memastikan apakah itu kesalahan catat atau peristiwa nyata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penjualan harian naik 5 kali lipat pada satu tanggal diskon kilat adalah additive outlier yang tidak boleh menggeser proyeksi normal besok. Latihan: klasifikasikan tiga kasus gangguan ritel ke jenis outlier yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis intervensi formal dirujuk ke literatur lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pencegahan distorsi saat melakukan perataan Bab 6–7 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus seluruh lonjakan liburan dari data tanpa mencatatnya dalam analisis risiko.</p>
  </details>
  <details>
  <summary><h3>D. Stasioneritas lemah dan mengapa ia penting</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep rerata, ragam, dan kovarians yang tidak bergantung pada waktu t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai secara intuitif apakah sebuah deret waktu memenuhi kondisi stasioner lemah sebelum memodelkan ARMA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat stasioneritas lemah</li>
    <li>Visualisasi nonstasioneritas (tren, ragam melebar, musiman)</li>
    <li>Hubungan stasioneritas dengan keberlakuan ACF</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret stasioner lemah memiliki E[y_t] = μ konstan, Var(y_t) = γ_0 &lt; ∞ konstan, dan Cov(y_t, y_{t−k}) = γ_k hanya bergantung pada lag k (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kestabilan level rata-rata di awal vs akhir seri. 2. Cek kestabilan lebar fluktuasi. 3. Terapkan log (bila ragam melebar) dan diferensiasi (bila rerata bergeser).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seri perubahan harga harian Δlog(P_t) cenderung berpusat di sekitar nol dengan variasi terbatas sehingga jauh lebih dekat ke stasioner dibanding harga aslinya. Latihan: identifikasi syarat mana yang dilanggar oleh tiga contoh seri.</p>
  <h4>Batas Cakupan</h4>
  <p>Stasioneritas ketat (strict stationarity) tidak diperlukan untuk buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat inti Bab 9, 10, dan 11 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan model ARMA mentah pada seri bertren tajam tanpa stasionerisasi.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan data hilang dan efek hari libur khusus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan langkah praktis membersihkan lubang data sebelum menjalankan metode peramalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih strategi interpolasi sederhana serta penandaan efek kalender tak tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpolasi linier untuk celah pendek (1–2 titik)</li>
    <li>Hindari mengisi nol jika sebenarnya 'tidak tercatat'</li>
    <li>Efek hari raya bergerak dan hari kerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengisi nilai hilang dengan angka nol pada data penjualan akan menciptakan bias penurunan tajam palsu dan mengganggu ACF (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan nilai nol sejati dari data hilang. 2. Untuk celah tunggal, gunakan interpolasi antara tetangga terdekat atau rata-rata musiman. 3. Catat seluruh titik yang diisi ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila data sensor listrik terputus pada jam 03.00 pagi, mengisi dengan rata-rata jam 02.00 dan 04.00 jauh lebih masuk akal daripada angka 0 MW. Latihan: pilih metode pengisian paling wajar untuk tiga skenario data hilang.</p>
  <h4>Batas Cakupan</h4>
  <p>Kalman smoothing untuk data hilang beruntun di luar cakupan bab.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab karakteristik pola sebelum beralih ke metode penghalusan di Bab 6 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kode missing seperti −999 terbaca sebagai angka transaksi sah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Perataan bergerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perataan bergerak sederhana (SMA), berbobot (WMA), dan perataan terpusat untuk ekstraksi tren serta peramalan dasar.</p>
  <details>
  <summary><h3>A. Perataan bergerak sederhana (SMA) untuk peramalan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik penghalusan dasar dengan merata-ratakan k pengamatan terakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ramalan satu langkah ke depan dengan SMA(k) dan memahami efek ukuran jendela k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus rata-rata bergerak maju k periode</li>
    <li>Trade-off responsif (k kecil) vs halus (k besar)</li>
    <li>Ketertinggalan (lag) terhadap tren naik atau turun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ramalan satu langkah dengan SMA(k) adalah ŷ_{T+1|T} = (1/k) Σ_{j=0}^{k−1} y_{T−j} (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih panjang jendela k (misalnya 3 atau 5). 2. Jumlahkan k nilai terbaru. 3. Bagi dengan k sebagai ramalan periode berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari enam angka terakhir [120, 126, 132, 128, 134, 140], SMA(3) = (128 + 134 + 140)/3 = 134,00. Latihan: hitung ulang jika jendela diperlebar menjadi SMA(6).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada peramalan level datar tanpa tren tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembanding bagi WMA di subbab B dan SES di Bab 7 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai SMA pada data bertren naik sehingga ramalan selalu tertinggal di bawah realisasi.</p>
  </details>
  <details>
  <summary><h3>B. Perataan bergerak berbobot (WMA)</h3></summary>
  <p><strong>Catatan:</strong> Memberi bobot lebih besar kepada pengamatan terbaru agar ramalan lebih responsif terhadap perubahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung WMA dengan himpunan bobot yang berjumlah satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat bobot w_j ≥ 0 dan Σ w_j = 1</li>
    <li>Pemilihan bobot menurun linier atau pakar</li>
    <li>Perbandingan ketanggapan terhadap SMA</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>WMA(k) menghitung ŷ_{T+1|T} = Σ_{j=0}^{k−1} w_j·y_{T−j} dengan Σ w_j = 1 (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan bobot dengan nilai terbesar untuk y_T. 2. Pastikan total bobot tepat 1,00. 3. Kalikan tiap nilai dengan bobotnya lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan bobot [0,2; 0,3; 0,5] untuk tiga nilai terbaru [128, 134, 140]: WMA(3) = 0,2(128) + 0,3(134) + 0,5(140) = 135,80 (lebih cepat menangkap kenaikan dibanding SMA 134,00). Latihan: rancang bobot WMA(4) berjumlah 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi bobot penuh mengarah ke penghalusan eksponensial Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani SMA sederhana menuju bobot meluruh eksponensial (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan bobot tidak sama dengan 1 sehingga mengubah skala ramalan.</p>
  </details>
  <details>
  <summary><h3>C. Perataan bergerak terpusat (centered moving average)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pemakaian rata-rata dua arah untuk mengekstrak kurva tren-siklus dalam dekomposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung 2×m-MA untuk periode genap seperti bulanan (m = 12) atau triwulanan (m = 4).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan MA peramalan (mundur) vs MA terpusat (kiri-kanan)</li>
    <li>Mengapa m genap membutuhkan langkah ganda 2×m-MA agar simetris</li>
    <li>Hilangnya m/2 titik di awal dan akhir seri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk m genap, perataan terpusat 2×m-MA merata-ratakan dua m-MA berurutan sehingga tepat sejajar dengan waktu t (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata bergerak sepanjang m. 2. Hitung rata-rata 2 titik berurutan dari hasil pertama. 3. Tempatkan hasilnya sebagai estimasi tren-siklus T̂_t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data triwulanan (m = 4), 2×4-MA memberikan bobot 1/8 pada t−2 dan t+2, serta 1/4 pada t−1, t, dan t+1 sehingga tepat simetris. Latihan: tuliskan bobot efektif untuk 2×12-MA bulanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak digunakan untuk memproyeksikan masa depan secara langsung karena butuh data t+1..t+m/2.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam dekomposisi klasik Bab 8 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan perataan mundur satu sisi dalam dekomposisi sehingga puncak tren bergeser.</p>
  </details>
  <details>
  <summary><h3>D. Memilih panjang jendela k dan evaluasi efek ketertinggalan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak praktis memilih k terlalu kecil (bising) versus k terlalu besar (lamban).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan k optimal dengan menguji beberapa kandidat k terhadap galat out-of-sample.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan antara k dan pengurangan ragam (≈ σ²/k pada white noise)</li>
    <li>Kehilangan titik awal saat k meningkat</li>
    <li>Uji banding RMSE lintas k = 2, 3, 4, 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada deret acak murni ber-ragam σ², rata-rata bergerak k titik menurunkan ragam menjadi σ²/k namun menaikkan bias saat ada tren (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan daftar kandidat k (misalnya 3, 5, 7). 2. Hasilkan ramalan 1-langkah bergulir pada data uji. 3. Pilih k dengan RMSE/MAE terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika k dipilih sama dengan panjang periode musiman (m = 12), fluktuasi musiman saling menghapus sehingga kurva tren menjadi jernih. Latihan: jelaskan mengapa k = 2 pada data harian m = 7 masih berisik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan jendela adaptif nonparametrik berada di luar cakupan bab.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar evaluasi metrik galat Bab 16 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih nilai k semata agar grafik terlihat paling halus tanpa memeriksa galat prediksi.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan, keterbatasan, dan transisi ke metode adaptif</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kapan perataan bergerak cukup memadai dan kapan harus beralih ke penghalusan eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan skenario operasional yang cocok memakai SMA/WMA dibandingkan Holt-Winters.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesederhanaan dan transparansi bagi tim nonteknis</li>
    <li>Kelemahan bobot terputus tiba-tiba pada pengamatan ke-(k+1)</li>
    <li>Kebutuhan menyimpan k nilai masa lalu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SMA dan WMA memotong bobot secara tegas menjadi nol sesudah k periode, sedangkan SES meluruhkan bobot secara mulus tanpa batas potong (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kestabilan level data. 2. Bila tidak ada tren/musiman tajam dan perlu alat sederhana, pakai SMA/WMA. 3. Bila butuh adaptasi halus, pindah ke Bab 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengendalian stok barang bernilai rendah dengan permintaan datar cukup memakai SMA(4), tetapi permintaan listrik berpola tren dan musiman menuntut metode lanjut. Latihan: pilih metode untuk tiga kategori barang ritel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perataan median bergerak (rolling median).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju penghalusan eksponensial di Bab 7 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai SMA untuk horizon ramalan panjang h = 12 pada data ber-musiman kuat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Penghalusan eksponensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan keluarga ETS: Simple Exponential Smoothing (SES), Holt linear trend, tren teredam, serta Holt-Winters musiman.</p>
  <details>
  <summary><h3>A. Penghalusan eksponensial sederhana (SES)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pembaruan rekursif level yang memberi bobot meluruh eksponensial pada seluruh riwayat data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ramalan SES secara berurutan dengan parameter penghalusan 0 &lt; α ≤ 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan rekursif ℓ_t = α·y_t + (1 − α)·ℓ_{t−1}</li>
    <li>Peran α kecil (stabil) vs α besar (cepat bereaksi)</li>
    <li>Ramalan datar untuk seluruh horizon h ≥ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada SES, ℓ_t = α·y_t + (1 − α)·ℓ_{t−1} dan ramalan titik ŷ_{T+h|T} = ℓ_T (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan nilai awal ℓ_0 dan parameter α. 2. Perbarui ℓ_t setiap data baru tiba. 3. Gunakan ℓ_T sebagai ramalan datar ke depan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan α = 0,3 dan ℓ_0 = 50 pada data [50, 56, 54, 62]: pembaruan berurutan menghasilkan ℓ_1 = 50,00; ℓ_2 = 51,80; ℓ_3 = 52,46; ℓ_4 = 55,32. Latihan: hitung ulang ℓ_4 jika α diperbesar menjadi 0,7.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi α via minimum SSE dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penambahan komponen tren pada subbab B (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan SES pada data bertren kuat sehingga ramalan tertinggal terus-menerus.</p>
  </details>
  <details>
  <summary><h3>B. Metode tren linier Holt (double exponential smoothing)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan persamaan kemiringan (slope) b_t agar ramalan mampu mengikuti arah tren naik atau turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan pembaruan level ℓ_t dan kemiringan b_t dengan dua parameter α dan β*.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua persamaan pembaruan rekursif (level dan tren)</li>
    <li>Persamaan ramalan linier ŷ_{T+h|T} = ℓ_T + h·b_T</li>
    <li>Sensitivitas parameter β* terhadap perubahan arah tren</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Holt memperbarui ℓ_t = α·y_t + (1 − α)(ℓ_{t−1} + b_{t−1}) dan b_t = β*(ℓ_t − ℓ_{t−1}) + (1 − β*)b_{t−1} (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inisialisasi ℓ_0 dan b_0. 2. Perbarui ℓ_t dengan data aktual y_t. 3. Perbarui b_t memakai perubahan level terbaru. 4. Hitung ŷ_{T+h} = ℓ_t + h·b_t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan α = 0,4, β* = 0,2, ℓ_0 = 100, b_0 = 5, dan y_1 = 108: ℓ_1 = 0,4(108) + 0,6(105) = 106,20; b_1 = 0,2(6,20) + 0,8(5) = 5,24; sehingga ŷ_{1+2|1} = 106,20 + 2(5,24) = 116,68. Latihan: hitung ramalan untuk h = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Varian multiplicative trend umumnya dihindari karena risiko ledakan ramalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tren Bab 3 dengan komponen musiman pada subbab C (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan β* terlalu besar sehingga kemiringan berayun liar mengikuti noise satu titik.</p>
  </details>
  <details>
  <summary><h3>C. Metode Holt-Winters musiman (aditif dan multiplikatif)</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi level dan tren dengan persamaan musiman s_t untuk memodelkan pola periodik berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih antara Holt-Winters aditif dan multiplikatif berdasarkan kestabilan amplitudo seri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga persamaan: level ℓ_t, tren b_t, dan musiman s_t</li>
    <li>Tiga parameter penghalusan (α, β*, γ)</li>
    <li>Bentuk ramalan h-langkah dengan indeks s_{T+h−m(k+1)}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Holt-Winters aditif memenuhi ŷ_{T+h|T} = ℓ_T + h·b_T + s_{T+h−m(k+1)}, sedangkan versi multiplikatif mengalikan faktor musiman (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah amplitudo musiman stabil (aditif) atau melebar (multiplikatif). 2. Inisialisasi level, tren, dan m indeks musiman awal. 3. Estimasi (α, β*, γ) dengan meminimalkan galat uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada permintaan es krim bulanan yang puncaknya makin lebar tiap tahun, Holt-Winters multiplikatif menangkap lonjakan musim panas jauh lebih akurat daripada versi aditif. Latihan: sebutkan jumlah parameter keadaan awal untuk data bulanan m = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Model TBATS untuk musiman ganda tingkat lanjut di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kandidat model utama pada kajian kasus listrik Bab 18 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih γ besar pada data pendek sehingga satu tahun anomali langsung merusak indeks musiman.</p>
  </details>
  <details>
  <summary><h3>D. Inisialisasi parameter dan optimasi melalui AICc / SSE</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memilih α, β*, dan γ secara objektif menggunakan data, bukan tebakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami prinsip minimasi jumlah kuadrat galat 1-langkah (SSE) dan pemilihan model ETS lewat AICc.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan kuadrat terkecil 1-langkah untuk estimasi</li>
    <li>Konsep penalti kompleksitas pada AICc</li>
    <li>Batas aman parameter antara 0 dan 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>AICc menambahkan penalti terhadap jumlah parameter model sehingga mencegah pemilihan model musiman rumit saat tidak diperlukan (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kandidat bentuk error, tren, dan musiman (ETS). 2. Optimalkan parameter tiap kandidat. 3. Bandingkan AICc dan galat out-of-sample.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Apabila perbandingan menghasilkan ETS(A,N,N) AICc = 412 dan ETS(A,A,N) AICc = 398, penambahan komponen tren jelas memperbaiki model. Latihan: jelaskan mengapa AICc lebih disarankan daripada R².</p>
  <h4>Batas Cakupan</h4>
  <p>Formulasi state-space penuh ETS dijelaskan secara intuitif saja.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan Bab 7 dengan latihan penghalusan Bab 14 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengoptimalkan α, β*, γ hanya dengan melihat grafik akhir tanpa validasi data uji.</p>
  </details>
  <details>
  <summary><h3>E. Interval prediksi pada keluarga penghalusan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana ketidakpastian membesar secara otomatis saat horizon h menjauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan pelebaran selang prediksi 80% dan 95% pada model SES dan Holt.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ragam SES σ_h² = σ²[1 + α²(h − 1)]</li>
    <li>Asumsi galat normal tak berkorelasi</li>
    <li>Kapan simulasi jalur masa depan diperlukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada SES, ragam kesalahan ramalan h-langkah adalah σ_h² = σ²·[1 + α²(h − 1)] (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Estimasi simpangan baku residual 1-langkah σ. 2. Hitung σ_h untuk tiap horizon h. 3. Bangun interval 95% = ŷ ± 1,96·σ_h.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika σ = 10 dan α = 0,4, maka untuk h = 1 diperoleh σ_1 = 10,00, sedangkan untuk h = 10 diperoleh σ_{10} = 10√(1 + 0,16×9) = 15,62. Latihan: hitung lebar interval 95% pada h = 1 vs h = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ragam analitik untuk ETS multiplikatif umumnya dihitung melalui simulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pelaporan ramalan titik pada Bab 1 dan Bab 16 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat interval prediksi selebar sama untuk h = 1 bulan maupun h = 12 bulan.</p>
  </details>
  <details>
  <summary><h3>F. Kerangka notasi ETS (Error, Trend, Seasonal)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh variasi penghalusan eksponensial ke dalam taksonomi baku tiga huruf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca kode seperti ETS(A,Ad,M) atau ETS(M,N,M) dan mengenali metode klasik padanannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kode Error (A/M), Trend (N/A/Ad), Seasonal (N/A/M)</li>
    <li>Padanan ETS(A,N,N) = SES dan ETS(A,A,N) = Holt</li>
    <li>Kombinasi tak stabil yang wajib dihindari</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi ETS menyatukan seluruh metode penghalusan eksponensial di bawah satu kerangka state-space terpadu (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sifat galat (aditif/multiplikatif). 2. Tentukan komponen tren (tanpa/linier/teredam). 3. Tentukan komponen musiman. 4. Cek kesesuaian kode pada hasil perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kode ETS(A,Ad,A) menandakan galat aditif, tren linier teredam, dan musiman aditif. Latihan: terjemahkan kode ETS(M,N,A) dan ETS(A,A,M) ke deskripsi bahasa biasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan otomatis 30 kombinasi model dijalankan melalui perangkat lunak statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum menguraikan komponen seri di Bab 8 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua varian ETS tanpa memeriksa apakah komponen galatnya aditif atau multiplikatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Mengurai deret</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan dekomposisi deret waktu klasik dan modern (STL) untuk memisahkan tren-siklus, musiman, dan komponen sisa.</p>
  <details>
  <summary><h3>A. Dekomposisi klasik aditif dan multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah demi langkah memisahkan deret menjadi T_t, S_t, dan R_t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan prosedur dekomposisi klasik secara manual pada data triwulanan atau bulanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: hitung tren-siklus T̂_t lewat 2×m-MA</li>
    <li>Langkah 2: detrending dan rata-rata per musim</li>
    <li>Langkah 3: normalisasi Ŝ_t dan hitung sisa R̂_t</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada dekomposisi aditif y_t = T_t + S_t + R_t; pada multiplikatif y_t = T_t × S_t × R_t (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung T̂_t dengan perataan terpusat. 2. Kurangkan (atau bagi) y_t terhadap T̂_t. 3. Hitung rerata per musim dan normalisasikan. 4. Hitung sisa R̂_t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data penjualan triwulanan yang stabil amplitudonya, dekomposisi aditif menghasilkan estimasi musiman tetap setiap tahun dan memperlihatkan lonjakan sisa tak terduga saat pandemi. Latihan: verifikasi bahwa Σ Ŝ_j = 0 setelah penyesuaian.</p>
  <h4>Batas Cakupan</h4>
  <p>Dekomposisi klasik tidak memberikan estimasi tren di ujung awal dan akhir seri.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan materi Bab 3, Bab 4, dan Bab 6 ke dalam satu prosedur utuh (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dekomposisi klasik jika pola musiman jelas bergeser dari dekade ke dekade.</p>
  </details>
  <details>
  <summary><h3>B. Kelemahan dekomposisi klasik terhadap outlier dan ujung seri</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keterbatasan praktis metode klasik sehingga pembaca memahami mengapa STL dikembangkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali tiga cacat utama dekomposisi klasik: nilai hilang di ujung, musiman kaku, dan peka outlier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kehilangan m/2 titik tren di awal dan akhir</li>
    <li>Asumsi pola musiman sama persis sepanjang masa</li>
    <li>Distorsi tren akibat satu lonjakan ekstrem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata aritmetika pada dekomposisi klasik tidak kebal (not robust) terhadap pengamatan ekstrem (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa ujung grafik dekomposisi klasik. 2. Amati apakah puncak musiman tampak bergeser antar-tahun. 3. Bandingkan hasil saat satu outlier besar muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika satu bulan mencatat pemesanan 4 kali lipat akibat promosi tunggal, dekomposisi klasik menyeret indeks musiman bulan tersebut naik permanen setiap tahun. Latihan: sebutkan dampak operasional kesalahan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi berbasis LOESS dirinci pada subbab C.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi motivasi langsung bagi dekomposisi modern STL (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua output dekomposisi otomatis pasti akurat tanpa melihat bagian sisa R_t.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar dekomposisi STL (LOESS)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan keunggulan STL yang mampu menangani perubahan musiman bertahap dan tahan terhadap outlier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami dua parameter jendela utama STL: jendela tren dan jendela musiman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemampuan menangani musiman yang berevolusi dari waktu ke waktu</li>
    <li>Opsi robust untuk meredam outlier ke komponen sisa</li>
    <li>Ketersediaan estimasi tren hingga titik terakhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>STL memisahkan deret aditif menggunakan penghalusan lokal berbobot (LOESS) secara iteratif (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan transformasi log terlebih dahulu bila data bersifat multiplikatif. 2. Tentukan jendela musiman (ganjil, ≥7) dan aktifkan mode robust. 3. Evaluasi kelurusan tren dan keacakan sisa R_t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data beban listrik selama 10 tahun, STL menangkap pergeseran puncak penggunaan AC yang kian besar pada musim kemarau tanpa merusak komponen tren. Latihan: jelaskan perbedaan efek jendela musiman kecil vs besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma inner/outer loop LOESS dirujuk ke literatur asli.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab A–B untuk kebutuhan analisis modern (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan STL pada data multiplikatif mentah tanpa mengambil logaritma terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Mengukur kekuatan tren dan kekuatan musiman</h3></summary>
  <p><strong>Catatan:</strong> Memberikan indeks numerik 0 hingga 1 untuk menilai seberapa dominan tren dan musiman dalam sebuah seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung F_T dan F_S dari ragam komponen sisa terhadap ragam gabungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus F_T = max(0, 1 − Var(R_t)/Var(T_t + R_t))</li>
    <li>Rumus F_S = max(0, 1 − Var(R_t)/Var(S_t + R_t))</li>
    <li>Interpretasi praktis nilai mendekati 0 vs 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan tren F_T dan musiman F_S mengukur proporsi ragam yang dijelaskan komponen terkait terhadap sisa (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil komponen T_t, S_t, dan R_t hasil dekomposisi. 2. Hitung ragam masing-masing kombinasi. 3. Evaluasi nilai F_T dan F_S pada rentang [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika Var(R_t) = 25, Var(T_t + R_t) = 250, dan Var(S_t + R_t) = 125, maka F_T = 0,90 (tren sangat kuat) dan F_S = 0,80 (musiman kuat). Latihan: hitung F_T bila Var(R_t) = 180.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dipakai sebagai ringkasan fitur deskriptif, bukan uji hipotesis formal.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pemilihan otomatis model pada Bab 11 dan 18 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira F_S = 0,85 berarti model ramalan pasti memiliki akurasi 85%.</p>
  </details>
  <details>
  <summary><h3>E. Meramal menggunakan dekomposisi (seasonally adjusted forecasting)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alur meramal komponen musiman dan komponen disesuaikan musiman secara terpisah lalu menggabungkannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan strategi re-seasonalization dengan ramalan naive musiman untuk S_t.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ramalan terpisah y^{SA} (ETS/ARIMA) dan S_t (Seasonal Naive)</li>
    <li>Penjumlahan atau perkalian balik menjadi ramalan penuh</li>
    <li>Kelebihan kemudahan interpretasi bisnis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ramalan dekomposisi aditif menggabungkan ŷ_{T+h} = ŷ_{T+h}^{SA} + Ŝ_{T+h−m} (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urai data latih dengan STL. 2. Ramal komponen S_t menggunakan nilai tahun sebelumnya. 3. Ramal komponen T_t + R_t memakai model non-musiman. 4. Jumlahkan kembali keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila ramalan komponen bebas musiman untuk bulan Desember adalah 520 dan indeks musiman STL Desember terakhir adalah +80, maka ramalan penuhnya 600 unit. Latihan: uraikan kapan pendekatan ini kalah dari SARIMA langsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Interval prediksi gabungan dihitung dengan mengabaikan korelasi kecil antar-komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian penghalusan dan dekomposisi sebelum memasuki model stokastik Box-Jenkins Bab 9 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah dekomposisi pada seluruh dataset (termasuk data uji) sebelum memotong train-test split.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Model autoregresif sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan model AR(1) dan AR(p), syarat stasioneritas, pola ACF/PACF teoritis, serta peramalan rekursif.</p>
  <details>
  <summary><h3>A. Struktur model AR(1) dan interpretasi koefisien φ₁</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketergantungan nilai saat ini langsung pada satu langkah sebelumnya ditambah kejutan acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan makna φ₁ positif, negatif, mendekati nol, dan mendekati satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan y_t = c + φ₁·y_{t−1} + ε_t</li>
    <li>Kaitan AR(1) dengan white noise (φ₁=0) dan random walk (φ₁=1)</li>
    <li>Peran konstanta c dalam menentukan rerata jangka panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada AR(1) stasioner, rerata tak bersyarat adalah μ = c / (1 − φ₁) dengan syarat |φ₁| &lt; 1 (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi nilai c dan φ₁. 2. Periksa syarat |φ₁| &lt; 1. 3. Hitung rerata kesetimbangan μ = c/(1 − φ₁).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk model y_t = 12 + 0,7·y_{t−1} + ε_t, rerata jangka panjangnya adalah μ = 12 / (1 − 0,7) = 40,0. Latihan: hitung ulang μ bila c = 12 dan φ₁ = 0,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Proses nonstasioner akar unit (φ₁ = 1) dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan AR(p) pada subbab B–D (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut intersep c sebagai rerata seri padahal c = (1 − φ₁)μ.</p>
  </details>
  <details>
  <summary><h3>B. Syarat stasioneritas dan fungsi ACF/PACF AR(1)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan secara langsung bagaimana autokorelasi AR(1) meluruh secara geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai teoritis ρ_k = φ₁^k dan mengidentifikasinya pada korelogram.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluruhan geometrik ρ_k = φ₁^k untuk φ₁ positif</li>
    <li>Osilasi bolak-balik tanda untuk φ₁ negatif</li>
    <li>Pemotongan PACF tepat pada lag 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk AR(1) stasioner (|φ₁| &lt; 1), ρ_k = φ₁^k dan PACF memenuhi φ_{11} = φ₁ serta φ_{kk} = 0 bagi k ≥ 2 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek |φ₁| &lt; 1. 2. Hitung ρ_1, ρ_2, ρ_3 sebagai pangkat φ₁. 3. Verifikasi bahwa PACF terpotong tajam sesudah lag 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada φ₁ = 0,7 diperoleh ρ_1 = 0,700; ρ_2 = 0,490; ρ_3 = 0,343; dan ρ_4 = 0,240. Latihan: hitung ρ_1 sampai ρ_4 bila φ₁ = −0,6.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat polinomial karakteristik kompleks untuk p ≥ 3 hanya diringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan pembacaan ACF/PACF dari Bab 2 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan pola meluruh AR dengan pola terpotong MA.</p>
  </details>
  <details>
  <summary><h3>C. Perluasan ke model AR(p) dan pemilihan orde p</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ketergantungan pada p langkah masa lalu serta alat pemilih orde optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis persamaan AR(p) dan memilih p menggunakan PACF serta kriteria AICc.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan umum AR(p): y_t = c + Σ_{i=1}^p φ_i·y_{t−i} + ε_t</li>
    <li>Membaca lag terakhir yang menonjol pada PACF</li>
    <li>Menjaga prinsip parsimonia (p kecil)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model AR(p) memuat p koefisien autoregresif dengan seluruh akar polinomial φ(B) = 0 berada di luar lingkaran satuan (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa PACF untuk kandidat p awal. 2. Estimasi model AR(1) sampai AR(p_max). 3. Pilih model ber-AICc terendah dengan residual white noise.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika PACF signifikan pada lag 1 dan 2 lalu seluruh lag ≥ 3 jatuh di dalam pita batas, maka AR(2) menjadi kandidat utama. Latihan: bandingkan jumlah parameter AR(2) vs AR(5).</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi Yule-Walker vs MLE diulas secara singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kombinasi ARMA/ARIMA pada Bab 11 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih p = 12 semata demi menurunkan galat in-sample padahal AICc memburuk.</p>
  </details>
  <details>
  <summary><h3>D. Peramalan rekursif h-langkah pada AR(1)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana ramalan jangka panjang AR(1) secara bertahap kembali menuju rerata jangka panjang μ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ŷ_{T+1}, ŷ_{T+2}, dan ŷ_{T+3} beserta pelebaran ragam ramalannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi rekursif ŷ_{T+h} = c + φ₁·ŷ_{T+h−1}</li>
    <li>Sifat mean-reversion ke μ saat h besar</li>
    <li>Rumus ragam galat ramalan σ_h²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada AR(1), ŷ_{T+h|T} − μ = φ₁^h (y_T − μ) dan Var(e_{T+h}) = σ²·(1 + φ₁² + ... + φ₁^{2(h−1)}) (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ramalan langkah 1 dari nilai aktual y_T. 2. Gunakan hasil langkah 1 untuk menghitung langkah 2, dan seterusnya. 3. Amati konvergensi menuju μ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk y_t = 12 + 0,7·y_{t−1} + ε_t (μ = 40) dengan y_T = 50: ŷ_{T+1} = 47,00; ŷ_{T+2} = 44,90; ŷ_{T+3} = 43,43. Latihan: hitung ŷ_{T+4} dan periksa jaraknya terhadap 40.</p>
  <h4>Batas Cakupan</h4>
  <p>Peramalan AR(p) multi-langkah mengikuti pola rekursif serupa.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan pada evaluasi metrik akurasi Bab 16 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai aktual masa depan yang belum diketahui ke rumus rekursif.</p>
  </details>
  <details>
  <summary><h3>E. Diagnostik residual AR dan batas pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada pola autokorelasi yang tertinggal sebelum memakai ramalan AR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan audit residual berupa plot waktu, histogram, ACF, dan uji Ljung-Box.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi p-value uji Ljung-Box (&gt; 0,05 = bersih)</li>
    <li>Penyesuaian derajat bebas df = K − p</li>
    <li>Tanda bahwa komponen MA atau musiman masih dibutuhkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Statistik Ljung-Box Q = T(T + 2) Σ_{k=1}^K r_k²/(T − k) menguji hipotesis nol bahwa seluruh autokorelasi residual hingga lag K bernilai nol (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil residual e_t. 2. Jalankan uji Ljung-Box dengan K = min(10, T/5) dan df = K − p. 3. Bila ditolak (p &lt; 0,05), pertimbangkan menambah orde p atau suku MA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah memasang AR(1), uji Ljung-Box memberi p-value = 0,42 sehingga tidak ada bukti autokorelasi sisa. Latihan: putuskan tindakan bila p-value justru 0,008.</p>
  <h4>Batas Cakupan</h4>
  <p>Normalitas residual penting untuk interval prediksi, bukan estimasi titik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju model rata-rata bergerak di Bab 10 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan koreksi derajat bebas df = K − p pada uji Ljung-Box.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Model rata-rata bergerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan model MA(1) dan MA(q), perbedaan dengan SMA, syarat invertibilitas, serta memori jangka pendeknya.</p>
  <details>
  <summary><h3>A. Membedakan model MA(q) dari perataan bergerak SMA(k)</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah umum yang menyamakan rata-rata bergerak stokastik dengan rata-rata data masa lalu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa MA(q) memodelkan y_t sebagai fungsi dari kejutan acak (error) masa lalu ε_{t−1}..ε_{t−q}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan MA(1): y_t = μ + ε_t + θ₁·ε_{t−1}</li>
    <li>Mengapa ε_t tidak teramati langsung (latent shocks)</li>
    <li>Perbandingan makna dengan SMA pada Bab 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model MA(q) menyatakan y_t = μ + ε_t + θ₁·ε_{t−1} + ... + θ_q·ε_{t−q} dengan ε_t white noise (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bedakan koefisien pada y masa lalu (AR) dengan koefisien pada galat masa lalu (MA). 2. Ingat bahwa MA selalu stasioner secara otomatis untuk setiap nilai θ terhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada stok barang, lonjakan permintaan mendadak hari ini (ε_t) memicu penyesuaian kecil esok hari (θ₁·ε_t) lalu pengaruhnya lenyap total sesudah satu periode. Latihan: tulis persamaan MA(2) lengkap dengan notasi standar.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan konvensi tanda (+θ vs −θ) di berbagai perangkat lunak wajib dicek.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi AR Bab 9 menuju model gabungan ARIMA Bab 11 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rumus MA(1) memakai y_{t−1} alih-alih ε_{t−1}.</p>
  </details>
  <details>
  <summary><h3>B. ACF terpotong dan pola PACF meluruh pada MA(1)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus autokorelasi MA(1) yang hanya tak nol tepat pada lag 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ρ_1 = θ₁ / (1 + θ₁²) serta mengenali batas ekstrem |ρ_1| ≤ 0,5.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat memori hingga: ρ_k = 0 untuk semua k &gt; q</li>
    <li>Bukti batas maksimum |ρ_1| = 0,5 saat θ₁ = ±1</li>
    <li>PACF meluruh secara geometrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk MA(1), ρ_1 = θ₁ / (1 + θ₁²) dan ρ_k = 0 bagi seluruh k ≥ 2 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan nilai θ₁ ke rumus ρ_1. 2. Konfirmasi ρ_2 = ρ_3 = 0. 3. Cocokkan dengan pola ACF terpotong pada grafik data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk θ₁ = 0,6: ρ_1 = 0,6 / (1 + 0,36) = 0,4412, sedangkan ρ_2 = 0. Latihan: hitung ρ_1 untuk θ₁ = −0,6 dan θ₁ = 1,0.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk MA(2), batas segitiga kelayakan ρ_1 dan ρ_2 hanya dirujuk.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi cermin langsung dari Bab 9 subbab B (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengusulkan MA(1) saat melihat ACF lag-1 sampel mencapai 0,85 (mustahil bagi MA(1)).</p>
  </details>
  <details>
  <summary><h3>C. Konsep invertibilitas dan keunikan parameter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa |θ₁| &lt; 1 diperlukan agar MA(1) dapat ditulis ulang sebagai AR(∞) berboboot meluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa syarat invertibilitas MA(1) dan dampaknya pada stabilitas peramalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan dualitas MA(1) dan AR(∞)</li>
    <li>Pengaruh |θ₁| &lt; 1 terhadap bobot kejutan lama yang mengecil</li>
    <li>Keunikan estimasi parameter MLE</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MA(1) bersifat invertible jika dan hanya jika |θ₁| &lt; 1 sehingga kejutan masa lalu makin kecil bobotnya (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah akar polinomial 1 + θ₁B = 0 berada di luar lingkaran satuan. 2. Jika θ₁ = 2, model ekuivalen dengan θ₁ = 0,5 pada skala ragam berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model θ₁ = 0,5 dapat dibalik menjadi AR tak hingga dengan bobot mengecil 0,5; −0,25; 0,125; sedangkan θ₁ = 2 menghasilkan bobot meledak. Latihan: tentukan nilai invertible padanan dari θ₁ = 2,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji invertibilitas untuk q ≥ 3 dijalankan secara numerik oleh perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi estimasi model ARIMA di Bab 11 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih parameter θ₁ = 1,2 yang melanggar invertibilitas.</p>
  </details>
  <details>
  <summary><h3>D. Peramalan jangka pendek MA(q) dan kembali cepat ke rerata</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan keunikan ramalan MA(q) yang langsung datar di μ untuk seluruh horizon h &gt; q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ramalan h = 1 dan h ≥ 2 pada model MA(1) dengan estimasi ε_T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan ŷ_{T+1} pada kejutan terakhir ε_T = y_T − ŷ_T</li>
    <li>Nilai E[ε_{T+h}] = 0 bagi h ≥ 1</li>
    <li>Ragam galat ramalan stabil untuk h &gt; q</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada MA(1), ŷ_{T+1|T} = μ + θ₁·ε_T dan ŷ_{T+h|T} = μ untuk seluruh h ≥ 2 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung galat terakhir ε_T = y_T − ŷ_T. 2. Hitung ramalan h = 1 memakai θ₁·ε_T. 3. Set ramalan h ≥ 2 tepat ke rerata μ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk y_t = 25 + ε_t + 0,6·ε_{t−1} dengan galat terakhir ε_T = +4: ŷ_{T+1} = 27,40, sedangkan ŷ_{T+2} = ŷ_{T+3} = 25,00. Latihan: hitung ramalan h = 1 dan h = 2 untuk MA(2).</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi iteratif nilai awal ε_0 umumnya memakai pendekatan MLE.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan langsung terhadap sifat mean-reversion bertahap AR di Bab 9 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira model MA(1) mampu memproyeksikan pola tren naik untuk 10 periode ke depan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan cepat AR(p), MA(q), dan ARMA(p,q)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tabel keputusan praktis membaca kombinasi ACF dan PACF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ciri identifikasi AR, MA, dan ARMA sebelum memasuki ARIMA penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>AR(p): ACF meluruh, PACF terpotong di p</li>
    <li>MA(q): ACF terpotong di q, PACF meluruh</li>
    <li>ARMA(p,q): keduanya meluruh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model campuran ARMA(p,q) menggabungkan efisiensi p kecil dan q kecil dengan tetap mempertahankan prinsip parsimonia (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inspeksi grafik ACF dan PACF dari data yang sudah stasioner. 2. Cocokkan dengan aturan pemotongan. 3. Bila keduanya meluruh, coba kombinasi ARMA(1,1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Deret inflasi stasioner yang menunjukkan peluruhan baik pada ACF maupun PACF sering cukup dimodelkan oleh ARMA(1,1) dibanding AR(6). Latihan: petakan tiga deskripsi korelogram ke orde kandidat.</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan orde otomatis berbasis AICc dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebagai jembatan langsung ke kerangka penuh Box-Jenkins Bab 11 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ARMA(4,4) ketika ARMA(1,1) sudah menghasilkan residual bersih.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengantar ARIMA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan diferensiasi, AR, dan MA ke dalam kerangka Box-Jenkins ARIMA(p,d,q) dan SARIMA(p,d,q)(P,D,Q)_m.</p>
  <details>
  <summary><h3>A. Anatomi notasi ARIMA(p,d,q) dan peran tiap orde</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arti tiga bilangan bulat (p, d, q) dan padanannya dengan model-model khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan makna ARIMA(0,1,0), ARIMA(0,1,1), dan ARIMA(1,0,0) dalam bahasa intuitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>p = orde AR, d = jumlah diferensiasi biasa, q = orde MA</li>
    <li>Padanan random walk = ARIMA(0,1,0)</li>
    <li>Padanan SES = ARIMA(0,1,1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ARIMA(p,d,q) menerapkan model ARMA(p,q) pada seri hasil diferensiasi d kali: φ(B)(1 − B)^d y_t = c + θ(B)ε_t (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi apakah seri perlu diferensiasi (nilai d). 2. Periksa ACF/PACF seri stasioner untuk memilih p dan q. 3. Tulis model lengkap beserta apakah menyertakan drift.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>ARIMA(0,1,1) ekuivalen dengan penghalusan eksponensial sederhana (SES) dengan hubungan θ₁ = α − 1. Latihan: identifikasi nama populer dari ARIMA(0,0,0) dan ARIMA(0,1,0) dengan drift.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ARFIMA (d pecahan) tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3, Bab 9, dan Bab 10 menjadi satu keluarga utuh (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai d = 2 secara sembarangan tanpa mengecek apakah d = 1 sudah stasioner.</p>
  </details>
  <details>
  <summary><h3>B. Siklus identifikasi–estimasi–diagnostik Box-Jenkins</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan alur kerja iteratif klasik untuk membangun model ARIMA yang kokoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan empat tahap Box-Jenkins secara berurutan dan dapat dipertanggungjawabkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1: stabilisasi ragam dan stasionerisasi</li>
    <li>Tahap 2: identifikasi kandidat orde (p, d, q)</li>
    <li>Tahap 3–4: estimasi MLE, cek residual, dan peramalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Box-Jenkins menggabungkan diagnosis grafis, kriteria informasi AICc, dan uji Ljung-Box secara berulang (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Transformasikan log bila perlu dan pilih d. 2. Susun 3–5 kandidat model di sekitar pembacaan ACF/PACF. 3. Estimasi MLE dan bandingkan AICc. 4. Cek apakah residual lolos Ljung-Box.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ARIMA(1,1,0) menghasilkan AICc = 310 namun residual lag-1 masih signifikan, analis mencoba ARIMA(1,1,1) dan ARIMA(0,1,1) sebelum memilih yang terbaik. Latihan: buat diagram alur keputusan empat langkah Box-Jenkins.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan otomatis algoritma Hyndman-Khandakar dijelaskan secara konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi protokol standar untuk kajian kasus Bab 18 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerima output pertama perangkat lunak tanpa memeriksa ACF residual.</p>
  </details>
  <details>
  <summary><h3>C. Uji akar unit (ADF dan KPSS) untuk memilih orde d</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan peran uji formal dalam memastikan apakah diferensiasi diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami perbedaan arah hipotesis nol uji ADF versus uji KPSS.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ADF H₀: memiliki akar unit (tidak stasioner)</li>
    <li>KPSS H₀: stasioner (kebalikan ADF)</li>
    <li>Strategi konfirmasi silang kedua uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji KPSS memiliki H₀ stasioner sehingga p-value kecil (&lt; 0,05) mengindikasikan perlunya diferensiasi d ≥ 1 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan uji KPSS dan ADF pada seri asli. 2. Jika KPSS menolak dan ADF gagal menolak, lakukan diferensiasi d = 1. 3. Ulangi pengujian pada Δy_t hingga keduanya sepakat stasioner.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila seri awal memberi KPSS p = 0,01 dan ADF p = 0,48, maka d = 1 diperlukan; sesudah Δy_t diperoleh KPSS p = 0,10 dan ADF p = 0,01 sehingga seri sudah stasioner. Latihan: tafsirkan kasus ketika kedua uji saling bertentangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail tabel nilai kritis MacKinnon tidak diturunkan.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pertimbangan visual Bab 3 subbab B–C (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukarkan tafsir p-value antara ADF dan KPSS sehingga salah menentukan orde d.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar ARIMA musiman: SARIMA(p,d,q)(P,D,Q)_m</h3></summary>
  <p><strong>Catatan:</strong> Memperluas ARIMA agar mampu menangani pola berulang bulanan atau triwulanan secara terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca komponen musiman (P, D, Q)_m dan efeknya pada ACF di lag kelipatan m.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde D = 1 untuk diferensiasi musiman (1 − B^m)</li>
    <li>Makna suku SAR(P) dan SMA(Q) pada lag m</li>
    <li>Aturan parsimonia: jaga P, D, Q ≤ 1 atau 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SARIMA menambahkan polinomial Φ(B^m), (1 − B^m)^D, dan Θ(B^m) pada lag kelipatan m (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek lonjakan lag m, 2m pada ACF. 2. Terapkan D = 1 jika musiman kuat tak stasioner. 3. Tambahkan P = 1 atau Q = 1 sesuai pola ACF/PACF di kelipatan m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model 'airline model' klasik ARIMA(0,1,1)(0,1,1)_{12} mampu memodelkan banyak data penumpang dan ritel bulanan hanya dengan dua parameter θ₁ dan Θ₁. Latihan: uraikan arti setiap angka pada ARIMA(1,1,0)(0,1,1)_4.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus musiman ganda (harian + tahunan) memerlukan regresi harmonik / TBATS.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding utama ETS musiman di Bab 18 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan AICc antar model yang memiliki nilai d atau D berbeda (tidak sah).</p>
  </details>
  <details>
  <summary><h3>E. Larangan membandingkan AICc pada orde diferensiasi berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jebakan statistik ketika analis membandingkan nilai AICc antara d = 0 dan d = 1 secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan prosedur sah untuk membandingkan model beda orde diferensiasi menggunakan validasi uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa fungsi likelihood berubah saat jumlah pengamatan efektif berkurang</li>
    <li>Peran d dan D yang wajib sama dalam perbandingan AICc</li>
    <li>Gunakan RMSE/MASE out-of-sample untuk lintas d/D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>AICc hanya sah membandingkan model-model ARIMA yang memiliki nilai orde diferensiasi (d, D) dan transformasi yang identik (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan (d, D) terlebih dahulu melalui uji KPSS/ACF. 2. Gunakan AICc hanya untuk memilih (p, q, P, Q). 3. Bila membandingkan ETS vs ARIMA atau beda d, gunakan akurasi data uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memilih ARIMA(0,1,1) karena AICc-nya lebih kecil daripada ARIMA(1,0,0) adalah keliru secara matematis; keduanya wajib dibandingkan memakai RMSE/MASE pada data uji. Latihan: jelaskan mengapa hal sama berlaku antara model y_t dan log(y_t).</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi Jacobian untuk perbandingan skala log hanya disebut singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan lintas model yang jujur di Bab 16 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan AICc model skala asli dengan AICc model skala logaritma.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum peramalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum jebakan teknis dan bisnis paling sering merusak kualitas peramalan beserta cara pencegahannya.</p>
  <details>
  <summary><h3>A. Overfitting in-sample dan ilusi R² tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membongkar miskonsepsi bahwa model yang paling pas mengikuti data historis pasti terbaik meramal masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ketepatan fitting masa lalu dari kemampuan generalisasi out-of-sample.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa menambah parameter selalu memperbaiki error data latih</li>
    <li>Risiko menangkap white noise sebagai pola</li>
    <li>Kewajiban evaluasi pada data uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat in-sample selalu menurun monoton saat kompleksitas bertambah, sedangkan galat uji berbentuk huruf U (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan data latih dan data uji berurutan waktu. 2. Bandingkan galat latih vs galat uji. 3. Pilih model paling sederhana dengan galat uji terbaik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model regresi ber-lag 12 menghasilkan R² latih 0,98 namun RMSE uji 2 kali lebih buruk daripada ETS(A,A,M) sederhana. Latihan: identifikasi tanda overfitting dari selisih error latih dan uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori bias-variance tradeoff formal hanya dibahas intuitif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan disiplin pembagian data Bab 1 ke evaluasi Bab 16 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model pemenang semata berdasarkan skor in-sample.</p>
  </details>
  <details>
  <summary><h3>B. Kebocoran data (data leakage) dan salah pakai fitur masa depan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana memasukkan informasi yang belum tersedia saat ramalan dibuat memicu akurasi palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kebocoran pada penskalaan data, dekomposisi, atau variabel prediktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh kebocoran: memakai penjualan aktual besok atau rata-rata seluruh seri</li>
    <li>Menjalankan transformasi/STL sebelum train-test split</li>
    <li>Kewajiban mensimulasikan kondisi nyata saat produksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ramalan sah hanya boleh memakai himpunan informasi F_T yang benar-benar tersedia pada waktu T (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan pemotongan train-test paling awal sebelum proses lain. 2. Fit parameter normalisasi dan dekomposisi hanya pada data latih. 3. Pastikan semua prediktor eksternal tersedia di horizon h.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memakai angka realisasi cuaca besok (bukan ramalan cuaca) saat mengevaluasi model listrik menghasilkan ilusi ketepatan terlalu tinggi. Latihan: audit tiga langkah pra-pemrosesan untuk mendeteksi kebocoran.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis skenario kondisional tetap sah bila diberi label jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi integritas validasi pada Bab 15 dan 18 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan dekomposisi STL pada 100% data lalu menguji model pada 20% terakhir.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan tolok ukur sederhana (benchmark naive)</h3></summary>
  <p><strong>Catatan:</strong> Menekankan kewajiban membandingkan model kompleks terhadap metode paling sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan tolok ukur Naive, Drift, dan Seasonal Naive sebelum melangkah ke ETS atau ARIMA.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Naive (ŷ_{T+h} = y_T) dan Seasonal Naive (y_{T+h−m})</li>
    <li>Mengapa model canggih tidak layak dipakai bila kalah dari Seasonal Naive</li>
    <li>Penggunaan tolok ukur sebagai penyebut MASE</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap model peramalan wajib mengungguli benchmark sederhana (Naive atau Seasonal Naive) pada metrik galat uji (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung galat Seasonal Naive pada data uji terlebih dahulu. 2. Bandingkan setiap model baru terhadap nilai tersebut. 3. Tolak model rumit yang peningkatannya tidak sebanding dengan biaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila Seasonal Naive menghasilkan MAE = 15 dan model rumit menghasilkan MAE = 16, model rumit tersebut tidak menambah nilai sama sekali. Latihan: hitung ramalan Seasonal Naive 4 kuartal dari data tahun terakhir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ensemble multi-model lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan definisi MASE pada Bab 16 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempublikasikan hasil model terbaru tanpa pernah membandingkannya dengan ramalan sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Salah menafsirkan MAPE pada nilai kecil atau nol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa persentase kesalahan meledak ketika angka aktual mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih MAE, RMSE, atau MASE sebagai pengganti MAPE pada data permintaan lambat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian oleh nol atau nilai sangat kecil</li>
    <li>Asimetri MAPE: menghukum ramalan terlalu tinggi lebih berat daripada terlalu rendah</li>
    <li>Alternatif MASE dan sMAPE</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MAPE = (100/H) Σ |e_t / y_t| tidak terdefinisi ketika ada y_t = 0 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah data aktual mengandung angka 0 atau sangat kecil (&lt; 5). 2. Jika ada, ganti MAPE dengan MASE atau MAE/RMSE. 3. Laporkan metrik dalam satuan asli agar mudah dipahami.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aktual = 1 unit dan ramalan = 3 unit menghasilkan APE 200%, padahal selisih fisiknya hanya 2 barang. Latihan: bandingkan hasil MAPE pada dua seri identik yang digeser konstanta.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian rumus perbandingan seluruh metrik disajikan di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peringatan ini ke evaluasi Bab 16–17 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai MAPE sebagai satu-satunya indikator pada data produk baru yang sering kosong terjual.</p>
  </details>
  <details>
  <summary><h3>E. Ekstrapolasi buta dan mengabaikan perubahan struktural</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan batas bahwa model statistik selalu berasumsi pola masa lalu berlanjut ke masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menambahkan tinjauan pakar domain saat terjadi perubahan kebijakan, pesaing baru, atau krisis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi kelanjutan pola (stationarity of mechanism)</li>
    <li>Pemantauan residual kumulatif (tracking signal) pasca-implementasi</li>
    <li>Kapan model harus dilatih ulang dari jendela baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan peramalan besar paling sering dipicu oleh pergeseran struktural eksternal, bukan salah memilih antara p = 1 dan p = 2 (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau bias ramalan aktual setiap bulan. 2. Bila terjadi 4–6 galat bertanda sama berturut-turut, periksa perubahan pasar. 3. Lakukan pemodelan ulang atau tambahkan indikator perubahan rezim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika pesaing besar membuka cabang tepat di sebelah toko, data historis 3 tahun sebelumnya kehilangan daya prediksi tanpa penyesuaian level baru. Latihan: rancang aturan pemicu evaluasi ulang model.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peramalan skenario kualitatif Delphi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab peringatan sebelum rangkaian latihan Bab 13–14 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan model otomatis selama bertahun-tahun tanpa pernah membandingkan ramalan dengan realisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan perataan bergerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan hitung manual bertahap untuk SMA, WMA, perataan terpusat 2×4, dan pembandingan RMSE antar-jendela.</p>
  <details>
  <summary><h3>A. Latihan SMA(3) dan SMA(5) pada data permintaan mingguan</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan berurutan ramalan 1-langkah dan penghitungan galat sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung tabel SMA(3) dan SMA(5) beserta nilai MAE masing-masing pada data uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelarasan indeks ramalan t+1</li>
    <li>Pencatatan error e_t = y_t − ŷ_t</li>
    <li>Perbandingan kehalusan terhadap kecepatan respons</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>SMA(k) pada waktu T+1 memakai rata-rata k pengamatan tepat sebelumnya y_{T−k+1}..y_T (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat kolom ramalan untuk t = k+1..T. 2. Hitung |e_t| untuk setiap titik. 3. Rata-ratakan |e_t| menjadi MAE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada permintaan [40, 44, 42, 48, 50, 52], ramalan SMA(3) untuk minggu ke-4 adalah (40+44+42)/3 = 42,0 (e = +6,0), minggu ke-5 adalah 44,67, dan minggu ke-6 adalah 46,67. Latihan: hitung ramalan minggu ke-7 dan MAE total.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk data tanpa musiman kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan langsung Bab 6 subbab A (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan y_t sendiri ke dalam rata-rata yang seharusnya meramal y_t.</p>
  </details>
  <details>
  <summary><h3>B. Latihan WMA dengan perbandingan dua himpunan bobot</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengaruh pembobotan agresif vs konservatif terhadap kecepatan adaptasi lonjakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ramalan dan galat WMA(3) dengan bobot [0,1; 0,3; 0,6] vs [0,2; 0,3; 0,5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi total bobot = 1</li>
    <li>Urutan pemasangan bobot pada nilai terbaru</li>
    <li>Analisis perubahan MAE saat terjadi pergeseran level</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>WMA(3) = w_1·y_T + w_2·y_{T−1} + w_3·y_{T−2} dengan w_1 ≥ w_2 ≥ w_3 (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun bobot dari paling baru ke paling lama. 2. Hitung ramalan tiap periode. 3. Bandingkan galat saat seri datar vs saat naik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tiga angka terbaru [50, 56, 62], bobot [0,6; 0,3; 0,1] memberi 0,6(62)+0,3(56)+0,1(50) = 59,0 (lebih dekat ke 62 daripada SMA 56,0). Latihan: hitung ulang dengan bobot [0,5; 0,3; 0,2].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi bobot penuh dilanjutkan ke Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6 subbab B (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang bobot terbesar pada nilai terlama karena terbalik membaca urutan vektor.</p>
  </details>
  <details>
  <summary><h3>C. Latihan perataan terpusat 2×4-MA untuk data triwulanan</h3></summary>
  <p><strong>Catatan:</strong> Melatih langkah ganda merata-ratakan seri bermusiman genap untuk mengekstrak garis tren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kolom 4-MA dan 2×4-MA dari 8 pengamatan triwulanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggeseran tengah antara Q2 dan Q3</li>
    <li>Perataan kedua agar tepat sejajar di Q3</li>
    <li>Identifikasi 4 titik kosong (2 awal, 2 akhir)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>2×4-MA menempatkan estimasi tren-siklus simetris di pusat setiap triwulan (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata tiap 4 nilai berurutan. 2. Hitung rata-rata tiap 2 hasil 4-MA berurutan. 3. Kurangkan y_t dengan 2×4-MA untuk melihat sisa musiman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 8 angka [100, 140, 120, 80, 108, 148, 128, 88], 4-MA pertama adalah 110, 4-MA kedua adalah 112, sehingga 2×4-MA pada Q3 tahun 1 adalah 111,0. Latihan: lengkapi sisa kolom hingga Q2 tahun 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku sama untuk 2×12-MA bulanan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi latihan dekomposisi klasik (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan hasil 4-MA pertama langsung sejajar di Q2 tanpa perataan kedua.</p>
  </details>
  <details>
  <summary><h3>D. Latihan membandingkan SMA vs Seasonal Naive pada data bermusim</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara angka mengapa perataan sederhana gagal pada data musiman kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung MAE kedua metode pada satu tahun uji data triwulanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi pada 4 titik uji musiman</li>
    <li>Identifikasi lag besar pada SMA</li>
    <li>Keunggulan sederhana Seasonal Naive</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seasonal Naive menetapkan ŷ_{T+h} = y_{T+h−m} sebagai tolok ukur dasar data musiman (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangkitkan ramalan 4 triwulan dari SMA(4) dan Seasonal Naive. 2. Bandingkan dengan aktual tahun berikutnya. 3. Hitung selisih MAE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila data triwulanan berpola [100, 150, 120, 80], SMA(4) meramal datar 112,5 setiap kuartal sehingga meleset besar di Q2 (+37,5) dan Q4 (−32,5), sedangkan Seasonal Naive mengikuti puncak dan lembah tepat. Latihan: hitung rasio MAE keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Data tanpa tren digunakan agar perbandingan jernih.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 dan Bab 12 subbab C (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih SMA(4) hanya karena terlihat 'lebih matematis' daripada mengambil tahun lalu.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memilih k terbaik dengan jendela validasi bergulir</h3></summary>
  <p><strong>Catatan:</strong> Melatih prosedur pemilihan panjang jendela k secara objektif tanpa bias cherry-picking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan simulasi evaluasi bergulir untuk k = 2, 3, 4.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan 3 titik terakhir sebagai data uji</li>
    <li>Pembaruan tiap langkah saat realisasi masuk</li>
    <li>Pemilihan pemenang berdasar RMSE terkecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan k berbasis RMSE out-of-sample mencegah pemilihan jendela yang hanya cocok secara kebetulan pada masa lalu (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ramalan bergulir untuk setiap k. 2. Hitung kuadrat galat lalu akar rata-ratanya (RMSE). 3. Pilih k terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari pengujian tiga nilai jendela, k = 3 memberi RMSE 4,2, k = 2 memberi 5,1, dan k = 5 memberi 6,4 sehingga k = 3 dipilih. Latihan: cek apakah pemenang berubah bila dinilai dengan MAE.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi manual dataset kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembaca menuju latihan penghalusan Bab 14 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu nilai k tanpa pernah mengujinya terhadap kandidat lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan penghalusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan numerik langkah demi langkah untuk SES, Holt, dan evaluasi sensitivitas parameter penghalusan.</p>
  <details>
  <summary><h3>A. Latihan tabel lengkap SES untuk α = 0,2 dan α = 0,8</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan rekursif dan melihat secara langsung perbedaan kehalusan dua nilai α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel t, y_t, ℓ_t, dan e_t untuk kedua nilai α lalu membandingkan SSE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan nilai awal ℓ_0 = y_1</li>
    <li>Perhitungan baris demi baris rekursif</li>
    <li>Interpretasi SSE sebagai kriteria pemilihan α</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ℓ_t = α·y_t + (1 − α)·ℓ_{t−1} dengan galat 1-langkah e_t = y_t − ℓ_{t−1} (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lengkapi kolom ℓ_t untuk α = 0,2 dan α = 0,8. 2. Hitung e_t² tiap baris. 3. Jumlahkan menjadi SSE masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data [60, 66, 62, 68, 65] dengan ℓ_0 = 60: α = 0,2 meredam ayunan (ℓ_1 = 60,00; ℓ_2 = 61,20; ℓ_3 = 61,36), sedangkan α = 0,8 mengejar tiap lompatan (ℓ_1 = 60,00; ℓ_2 = 64,80; ℓ_3 = 62,56). Latihan: hitung SSE total kedua nilai α dan tentukan pemenangnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi numerik penuh memakai gradien dilakukan di perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7 subbab A secara langsung (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan y_t dan bukan ℓ_{t−1} saat menghitung error e_t.</p>
  </details>
  <details>
  <summary><h3>B. Latihan perhitungan metode Holt dua langkah</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaruan simultan level ℓ_t dan kemiringan b_t pada seri bertren naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ℓ_t, b_t, dan ramalan horizon h = 1..3 secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembaruan level gabungan data baru + proyeksi lama</li>
    <li>Pembaruan tren dari perubahan level</li>
    <li>Perluasan ramalan linier ℓ_t + h·b_t</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>ℓ_t = α·y_t + (1 − α)(ℓ_{t−1} + b_{t−1}); b_t = β*(ℓ_t − ℓ_{t−1}) + (1 − β*)b_{t−1} (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan ℓ_0 dan b_0 sebagai patokan awal. 2. Hitung ℓ_t terlebih dahulu baru b_t. 3. Proyeksikan ŷ_{T+h}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan ℓ_0 = 200, b_0 = 10, α = 0,5, β* = 0,3, dan y_1 = 216: ℓ_1 = 0,5(216)+0,5(210) = 213,00; b_1 = 0,3(13)+0,7(10) = 10,90; ŷ_{1+2|1} = 234,80. Latihan: lanjutkan satu baris lagi bila y_2 = 228.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tren tetap linier tanpa redaman.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 7 subbab B (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan y_t − y_{t−1} mentah pada pembaruan b_t alih-alih ℓ_t − ℓ_{t−1}.</p>
  </details>
  <details>
  <summary><h3>C. Latihan efek redaman φ pada tren jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan proyeksi Holt linier terhadap Holt teredam pada horizon h = 1, 5, dan 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ŷ_{T+h} = ℓ_T + (φ + φ² + ... + φ^h)·b_T dan mengamati perlambatannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus deret geometrik koefisien redaman</li>
    <li>Selisih proyeksi makin lebar di horizon jauh</li>
    <li>Alasan keamanan bisnis memakai φ ≈ 0,90</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah bobot tren teredam untuk horizon h adalah Σ_{j=1}^h φ^j = φ(1 − φ^h)/(1 − φ) (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah geometrik φ untuk h = 1, 5, 10. 2. Kalikan dengan b_T. 3. Tambahkan ke ℓ_T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan ℓ_T = 100, b_T = 10, dan φ = 0,85: untuk h = 1 diperoleh 108,50; h = 5 diperoleh 131,52 (vs 150 linier). Latihan: hitung batas asimtotik saat h → ∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai φ biasanya dibatasi 0,8 ≤ φ ≤ 0,98.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 3 subbab E dan Bab 7 subbab F (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan φ sangat kecil (0,3) yang membunuh tren secara terlalu cepat.</p>
  </details>
  <details>
  <summary><h3>D. Latihan pemilihan model ETS berbasis AICc dan data uji</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan pemenang di antara beberapa kandidat ETS secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan tiga model ETS menurut AICc, RMSE uji, dan uji Ljung-Box residual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca tabel ringkasan model kandidat</li>
    <li>Kewajiban memeriksa autokorelasi residual</li>
    <li>Menentukan model akhir paling parsimoni</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model terbaik memadukan AICc rendah, RMSE uji rendah, dan residual white noise (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buang kandidat yang residualnya masih gagal uji Ljung-Box. 2. Bandingkan AICc dan RMSE uji pada sisa kandidat. 3. Pilih yang paling sederhana bila selisih sangat tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila ETS(A,Ad,A) memiliki RMSE uji 12,4 (AICc = 285) dan ETS(A,A,A) memiliki RMSE uji 12,6 (AICc = 288) serta keduanya lolos Ljung-Box, ETS(A,Ad,A) lebih unggul. Latihan: putuskan bila ternyata p-value Ljung-Box salah satunya 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail penghitungan likelihood internal diserahkan ke perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan kasus penjualan bulanan di Bab 15 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji residual hanya karena AICc tampak paling kecil.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menghitung interval prediksi SES multi-horizon</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan pelebaran pita ketidakpastian 95% dari horizon h = 1 hingga h = 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung σ_h dan batas bawah–atas prediksi pada parameter α dan σ diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi rumus σ_h = σ√[1 + α²(h − 1)]</li>
    <li>Visualisasi bentuk corong melebar</li>
    <li>Arti praktis bagi cadangan stok</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval 95% SES adalah ℓ_T ± 1,96·σ·√[1 + α²(h − 1)] (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung √[1 + α²(h − 1)] untuk tiap h. 2. Kalikan 1,96·σ. 3. Tambah dan kurangkan dari ℓ_T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ℓ_T = 200, σ = 15, dan α = 0,5: pada h = 1 intervalnya [170,6; 229,4], sedangkan pada h = 5 menjadi [158,4; 241,6]. Latihan: hitung ulang lebar interval pada h = 5 bila α = 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku akurat bila residual berdistribusi mendekati normal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup latihan penghalusan menuju soal cerita Bab 15 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat interval ramalan tetap konstan sepanjang horizon h.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita ramalan penjualan bulanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu simulasi naratif lengkap meramal penjualan produk ritel bulanan dari eksplorasi hingga rencana stok.</p>
  <details>
  <summary><h3>A. Latar belakang bisnis dan inspeksi awal data 48 bulan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kebutuhan perencanaan pengadaan barang menjadi tujuan peramalan yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan horizon h = 6 bulan, tingkat kepercayaan risiko, dan pembersihan awal seri penjualan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi data penjualan bersih (dikurangi retur)</li>
    <li>Pengecekan efek jumlah hari dan hari raya bergerak</li>
    <li>Pemotongan 36 bulan latih vs 12 bulan uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perencanaan stok membutuhkan prediksi titik sekaligus batas atas (persentil 90–95%) untuk mencegah kekosongan barang (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot seri 48 bulan beserta plot musiman. 2. Pastikan tidak ada selang kosong atau catatan anomali. 3. Potong 12 bulan terakhir khusus sebagai data uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Toko perlengkapan rumah tangga mencatat kenaikan tahunan dengan puncak konsisten tiap Desember dan Maret, serta amplitudo melebar dari tahun ke tahun. Latihan: tentukan apakah data lebih cocok dimodelkan aditif atau multiplikatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengoptimalan rantai pasok multi-gudang berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, Bab 2, dan Bab 4 ke studi bisnis nyata (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melatih model memakai seluruh 48 bulan tanpa menyisakan satu siklus penuh 12 bulan untuk pengujian.</p>
  </details>
  <details>
  <summary><h3>B. Menetapkan benchmark Seasonal Naive dan dekomposisi STL</h3></summary>
  <p><strong>Catatan:</strong> Membangun titik acuan sederhana serta memahami komposisi tren-musiman sebelum pemodelan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung RMSE/MASE dari Seasonal Naive dan menginterpretasikan F_T serta F_S.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghasilkan ramalan 12 bulan uji dengan Seasonal Naive</li>
    <li>Mengevaluasi kekuatan tren dan musiman dari STL</li>
    <li>Memeriksa sisa R_t untuk outlier</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seasonal Naive menetapkan tolok ukur minimum MASE = 1,0 pada data uji (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan log-STL pada 36 bulan latih. 2. Hitung F_T dan F_S. 3. Hitung RMSE dan MAE dari Seasonal Naive pada 12 bulan uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil STL pada data penjualan log menunjukkan F_T = 0,88 dan F_S = 0,84, sedangkan Seasonal Naive menghasilkan RMSE uji Rp42 juta. Latihan: simpulkan komponen mana yang wajib masuk ke model kandidat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan variabel promosi eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8 dan Bab 12 subbab C (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati langkah tolok ukur sehingga sulit menilai manfaat model baru.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan ETS musiman vs SARIMA pada data uji</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan evaluasi adil lintas keluarga model dengan metrik yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih pemenang berdasarkan RMSE, MASE, dan kebersihan residual Ljung-Box.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat ETS(M,Ad,M) vs ARIMA(0,1,1)(0,1,1)_{12}</li>
    <li>Pengujian residual masing-masing kandidat</li>
    <li>Analisis bulan mana yang paling sering meleset</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua keluarga model berbeda (ETS dan SARIMA) wajib dibandingkan memakai metrik out-of-sample pada skala asli yang sama (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fit kedua model pada 36 bulan latih. 2. Ramal 12 bulan ke depan lalu kembalikan ke skala rupiah. 3. Bandingkan RMSE, MAE, dan MASE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>ETS(M,Ad,M) memberi RMSE uji Rp29 juta (MASE = 0,68) dibanding SARIMA Rp31 juta (MASE = 0,74) dan keduanya lolos Ljung-Box. Latihan: jelaskan mengapa perbedaan Rp2 juta perlu dicek konsistensinya lintas beberapa bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Kombinasi rata-rata bobot kedua model dibahas singkat sebagai opsi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7, Bab 11, dan Bab 16 dalam satu keputusan (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model memakai AICc padahal keduanya berada pada keluarga berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Menerjemahkan interval prediksi ke keputusan stok pengaman</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan manfaat bisnis nyata dari pelaporan batas atas dan bawah ramalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pesanan stok berbasis ramalan titik + cadangan ketidakpastian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko kehabisan stok (stockout) vs biaya simpan berlebih</li>
    <li>Penggunaan batas atas 90% atau 95% sebagai acuan pesan</li>
    <li>Penyesuaian jika biaya kehabisan jauh lebih mahal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantil atas prediksi ŷ_{T+h} + z_q·σ_h menjadi dasar ilmiah menentukan persediaan pengaman (safety stock) (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil ramalan titik bulan depan. 2. Identifikasi simpangan baku prediksi σ_h. 3. Pilih faktor z sesuai target tingkat layanan (misalnya 1,28 untuk 90%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ramalan Desember adalah 1.000 unit dengan σ_1 = 80 unit. Untuk tingkat layanan 90%, stok pengaman sebesar 1,28×80 = 103 unit sehingga total pemesanan 1.103 unit. Latihan: hitung ulang untuk target layanan 95% (z = 1,65).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan EOQ dan lead time stokastik berada pada manajemen operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ramalan titik Bab 1 ke aplikasi nyata inventori (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan tepat sebesar ramalan titik sehingga peluang kehabisan stok mencapai 50%.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan hasil dan pemantauan kinerja bulanan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan eksekutif ringkas beserta protokol pembaruan saat data bulan baru masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan mekanisme tracking error bulanan agar model tetap sehat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyajikan grafik aktual, ramalan titik, dan pita 80%/95%</li>
    <li>Mencatat bias kumulatif tiap bulan</li>
    <li>Jadwal kalibrasi ulang tiap kuartal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tracking signal memantau apakah galat mulai bergeser konsisten ke satu arah (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan penjualan aktual dengan ramalan bulan lalu. 2. Periksa apakah realisasi masih di dalam pita 95%. 3. Latih ulang model setiap akhir triwulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua bulan berturut-turut penjualan aktual jatuh di bawah batas bawah 80%; tim segera mengaudit apakah terjadi perubahan harga pesaing. Latihan: tulis satu paragraf ringkasan rekomendasi bagi manajer gudang.</p>
  <h4>Batas Cakupan</h4>
  <p>Automasi dasbor bisnis tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan sistematis metrik akurasi Bab 16–17 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan ramalan dicetak sekali setahun tanpa pembaruan ketika data baru tersedia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir ketepatan ramalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus metrik galat ramalan (ME, MAE, RMSE, MAPE, sMAPE, MASE) dan prosedur validasi deret waktu.</p>
  <details>
  <summary><h3>A. Galat bergantung skala: ME, MAE, dan RMSE</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arti bias rata-rata, galat absolut rata-rata, dan akar kuadrat galat rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ME, MAE, dan RMSE secara eksak serta memilih di antara MAE dan RMSE sesuai risiko bisnis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ME (bias arah) vs MAE (tidak terpengaruh tanda)</li>
    <li>RMSE memberi penalti lebih besar pada kesalahan ekstrem</li>
    <li>Keunggulan keterbacaan dalam satuan asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MAE = (1/H)Σ|e_t| dan RMSE = √[(1/H)Σ e_t²] dengan e_t = y_t − ŷ_t (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih e_t = aktual − ramalan. 2. Rata-ratakan e_t (ME) dan |e_t| (MAE). 3. Kuadratkan, rata-ratakan, lalu akar kuadratkan (RMSE).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aktual [100, 120, 130, 110] dan ramalan [105, 114, 126, 115], galat e = [−5, +6, +4, −5] memberi MAE = 5,00 dan RMSE = 5,05. Latihan: hitung ulang RMSE bila satu galat membesar menjadi +20.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dapat langsung membandingkan produk bernilai jutaan dengan produk bernilai ribuan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar tabel referensi Bab 17 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan ME = 0 sebagai bukti akurasi padahal galat +50 dan −50 saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>B. Galat persentase: MAPE dan sMAPE</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metrik bebas skala dalam persen beserta keterbatasan aljabarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung MAPE dan sMAPE serta mengidentifikasi kapan keduanya gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus MAPE = (100/H)Σ|e_t/y_t|</li>
    <li>Kegagalan saat y_t = 0 atau sangat kecil</li>
    <li>Perbaikan sebagian lewat symmetric MAPE</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>sMAPE = (200/H)Σ |y_t − ŷ_t| / (|y_t| + |ŷ_t|) berusaha mengatasi asimetri MAPE namun tetap bermasalah dekat nol (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan semua nilai aktual positif dan cukup besar. 2. Hitung persentase galat absolut tiap titik. 3. Rata-ratakan menjadi MAPE.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada aktual [100, 120, 130, 110] dan galat [−5, +6, +4, −5], diperoleh MAPE = 4,41%. Latihan: uji apa yang terjadi pada MAPE bila aktual berubah menjadi 1 pada satu bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Metrik persentase kurang tepat untuk produk intermittent.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat peringatan Bab 12 subbab D (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan MAPE untuk menilai peramalan suku cadang yang sering terjual nol.</p>
  </details>
  <details>
  <summary><h3>C. Galat berskala tolok ukur: MASE</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan Mean Absolute Scaled Error sebagai standar modern lintas skala tanpa risiko pembagian nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan nilai MASE &lt; 1 (lebih baik dari tolok ukur) vs MASE &gt; 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut: MAE in-sample dari Naive atau Seasonal Naive</li>
    <li>Keunggulan bebas skala dan simetris</li>
    <li>Dapat dipakai untuk data bernilai nol maupun negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MASE = MAE_uji / MAE_in-sample(Seasonal Naive), sehingga nilai &lt; 1 berarti mengungguli tolok ukur (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung MAE dari metode Seasonal Naive pada data latih. 2. Hitung MAE dari model kandidat pada data uji. 3. Bagi keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika MAE uji model ETS adalah 18 unit sedangkan MAE in-sample Seasonal Naive adalah 25 unit, maka MASE = 18/25 = 0,72 (jauh lebih baik daripada tolok ukur). Latihan: tafsirkan makna MASE = 1,15.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus data datar konstan di mana penyebut tepat nol tetap memerlukan catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metrik utama pembanding ETS vs SARIMA pada Bab 15 dan 18 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan penyebut MASE pada data musiman memakai lag-1 padahal seharusnya lag-m.</p>
  </details>
  <details>
  <summary><h3>D. Validasi silang deret waktu (rolling origin / expanding window)</h3></summary>
  <p><strong>Catatan:</strong> Menggantikan satu potongan train-test tunggal dengan banyak titik awal pengujian berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang evaluasi expanding window atau sliding window yang lebih stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko satu potongan uji kebetulan jatuh di tahun normal atau krisis</li>
    <li>Expanding window (data latih terus bertambah)</li>
    <li>Sliding window (panjang jendela latih tetap)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Validasi deret waktu merata-ratakan galat ramalan h-langkah dari banyak asal waktu berbeda t = k, k+1, ..., T−h (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan panjang data latih awal minimal. 2. Latih model, ramal h langkah, catat galat. 3. Geser titik potong maju satu periode dan ulangi. 4. Rata-ratakan galat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada T = 60 bulan dengan latih awal 36 bulan, kita bisa melakukan 24 kali uji 1-langkah bergulir sehingga skor RMSE jauh lebih dapat dipercaya daripada satu potongan tunggal. Latihan: bedakan kapan sliding window lebih cocok daripada expanding window.</p>
  <h4>Batas Cakupan</h4>
  <p>Biaya komputasi meningkat sebanding jumlah titik potong.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konsep train-test split Bab 1 subbab D (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan k-fold cross-validation acak yang melanggar urutan waktu.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kualitas interval prediksi (cakupan empiris)</h3></summary>
  <p><strong>Catatan:</strong> Menilai tidak hanya ketepatan titik, melainkan apakah selang 80%/95% benar-benar mencakup realisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung persentase cakupan empiris (empirical coverage) dan mewaspadai selang terlalu sempit atau lebar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian cakupan nominal 95% vs cakupan aktual uji</li>
    <li>Selang terlalu sempit memicu salah keputusan risiko</li>
    <li>Selang terlalu lebar tidak informatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval prediksi 95% yang terkalibrasi baik mencakup sekitar 95% pengamatan uji nyata pada horizon bersangkutan (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung berapa kali y_t uji jatuh di antara batas bawah dan atas. 2. Bagi dengan jumlah titik uji. 3. Bandingkan dengan target nominal (80% atau 95%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dari 20 bulan uji hanya 13 bulan (65%) masuk ke dalam interval prediksi 95%, model terlalu percaya diri dan perlu evaluasi ragam atau transformasi. Latihan: tafsirkan kasus jika 100% masuk karena intervalnya ±500%.</p>
  <h4>Batas Cakupan</h4>
  <p>Skor Winkler dan pinball loss berada pada literatur lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi komprehensif sebelum tabel ringkas Bab 17 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan RMSE titik tanpa pernah mengecek keandalan interval prediksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tabel ketepatan ramalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh metrik evaluasi, karakteristik model, serta panduan cepat pemilihan algoritma peramalan dalam bentuk tabel referensi.</p>
  <details>
  <summary><h3>A. Matriks perbandingan seluruh metrik ketepatan ramalan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan ME, MAE, RMSE, MAPE, sMAPE, dan MASE dalam satu lembar kerja ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metrik evaluasi paling tepat sesuai skala, adanya angka nol, dan tujuan bisnis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat ketergantungan skala dan penanganan nilai nol</li>
    <li>Sensitivitas terhadap outlier</li>
    <li>Kapan masing-masing metrik paling direkomendasikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu metrik tunggal terbaik untuk semua situasi; kombinasi MAE/RMSE dan MASE umumnya paling aman (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah ada nilai 0 atau negatif. 2. Tentukan apakah membandingkan lintas seri berbeda skala. 3. Pilih 1 metrik skala asli dan 1 metrik berskala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk laporan operasional gudang satu produk dipakai MAE (unit), sementara untuk menilai 200 SKU sekaligus dipakai MASE. Latihan: tentukan pasangan metrik terbaik untuk tiga proyek peramalan berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Metrik probabilistik CRPS tidak dimasukkan ke tabel dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan seluruh isi Bab 16 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan MAPE untuk seluruh dashboard tanpa mengecek SKU berpenjualan nol.</p>
  </details>
  <details>
  <summary><h3>B. Tabel perbandingan teknik peramalan dasar hingga lanjut</h3></summary>
  <p><strong>Catatan:</strong> Memetakan SMA, WMA, SES, Holt, Holt-Winters/ETS, STL, AR/MA, dan SARIMA menurut kemampuan menangkap pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kandidat algoritma tercepat berdasarkan ada tidaknya tren dan musiman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan pola: level, tren, musiman, siklik</li>
    <li>Kebutuhan panjang data historis minimal</li>
    <li>Tingkat kesulitan penjelasan ke manajemen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model optimal menyeimbangkan pola yang hadir pada data, panjang riwayat T, dan kemudahan interpretasi (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi F_T dan F_S dari eksplorasi awal. 2. Saring baris tabel yang mendukung pola tersebut. 3. Jalankan 2–3 kandidat teratas pada data uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data pendek T = 10 bulan tidak layak memakai SARIMA musiman penuh; lebih baik memakai Naive atau SES. Latihan: pilih dua kandidat utama untuk data harian listrik T = 365 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma machine learning (gradient boosting, neural network) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6 sampai Bab 11 dalam satu matriks keputusan (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai model paling rumit padahal data hanya sepanjang 12 titik.</p>
  </details>
  <details>
  <summary><h3>C. Panduan cepat diagnosis ACF/PACF untuk pemilihan orde</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lembar referensi singkat identifikasi pola teoritis AR(p), MA(q), ARMA(p,q), dan SARIMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan bentuk korelogram menjadi daftar kandidat orde awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pemotongan vs peluruhan pada lag rendah</li>
    <li>Tanda musiman pada lag m, 2m</li>
    <li>Pengingat uji ulang Ljung-Box sesudah estimasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel identifikasi Box-Jenkins membantu mempersempit ruang pencarian orde sebelum seleksi AICc (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan data sudah stasioner. 2. Cocokkan bentuk ACF dan PACF ke baris tabel. 3. Uji kandidat terdekat dan verifikasi residual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ACF menunjukkan satu batang tinggi di lag 1 dan satu lagi di lag 12 sementara PACF meluruh, ARIMA(0,1,1)(0,1,1)_{12} langsung menjadi kandidat utama. Latihan: cocokkan tiga pola ACF/PACF ke notasi ARIMA.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjadi panduan awal karena ACF sampel mengandung variasi acak.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum kembali Bab 2, Bab 9, Bab 10, dan Bab 11 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan orde secara kaku dari satu batang tipis di batas signifikansi tanpa menguji AICc.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa kualitas proyek peramalan (audit checklist)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa pra-publikasi untuk memastikan laporan ramalan bebas cacat metodis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit kepatuhan alur kerja mulai dari pemotongan data hingga interval prediksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kebersihan data dan efek kalender</li>
    <li>Audit bebas kebocoran data dan pembanding benchmark</li>
    <li>Audit pelaporan interval dan batasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa mencegah kesalahan klasik seperti overfitting, kebocoran data, dan klaim kepastian berlebihan (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa delapan butir mutu sebelum mempresentasikan angka ramalan. 2. Tunda publikasi bila benchmark belum dihitung atau residual belum dicek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Audit tim menemukan ramalan belum menyertakan interval 95% dan masih memakai MAPE pada tiga produk yang pernah kosong terjual. Latihan: lengkapi perbaikan untuk dua temuan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar tata kelola perangkat lunak di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 12 dan Bab 18 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati uji diagnostik ketika tenggat laporan mendesak.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan tanda bahaya residual dan tindakan perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan setiap pola buruk pada residual dengan solusi pemodelan spesifik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan revisi model ketika residual menampilkan tren, musiman, ragam melebar, atau outlier.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ACF lag-1 tersisa → tambah p atau q</li>
    <li>ACF lag-m tersisa → tambah komponen musiman</li>
    <li>Ragam membesar → terapkan Box-Cox/log</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Residual yang menyimpang dari white noise selalu memberi petunjuk spesifik tentang bagian pola yang belum tertangkap (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot residual waktu, histogram, dan ACF. 2. Cari gejala pada kolom kiri tabel. 3. Terapkan satu perubahan sekaligus lalu uji ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Residual yang meluas lebarnya saat level tinggi diatasi dengan mengambil log(y_t) sebelum memasang ulang ARIMA. Latihan: usulkan perbaikan untuk residual yang melonjak hanya tiap bulan Mei.</p>
  <h4>Batas Cakupan</h4>
  <p>Heteroskedastisitas kondisional GARCH dirujuk ke buku ekonometrika lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab referensi sebelum kajian kasus akhir di Bab 18 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah orde p terus-menerus padahal masalah utamanya adalah skala ragam yang belum di-log.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus peramalan permintaan listrik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu proyek akhir peramalan beban listrik bulanan kota dari eksplorasi hingga rencana kapasitas dan pemantauan.</p>
  <details>
  <summary><h3>A. Konteks operasional, data beban listrik, dan penyesuaian kalender</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rumusan masalah peramalan kebutuhan daya (MWh) untuk perencanaan pasokan gardu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membersihkan data beban listrik bulanan 60 bulan serta menyesuaikan efek jumlah hari per bulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah total MWh bulanan menjadi rata-rata harian</li>
    <li>Identifikasi tren pertumbuhan pelanggan baru</li>
    <li>Pemisahan 48 bulan latih vs 12 bulan uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyesuaian hari kalender menghilangkan bias mekanis antara bulan 28, 30, dan 31 hari (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi MWh bulanan dengan jumlah hari bulan terkait. 2. Plot seri dan cek apakah ayunan musiman melebar. 3. Simpan 12 bulan terakhir sebagai data uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data beban listrik menunjukkan tren naik stabil akibat urbanisasi sekaligus dua puncak musiman per tahun (puncak suhu panas dan puncak akhir tahun). Latihan: hitung perubahan nilai Januari ke Februari setelah dibagi jumlah hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Peramalan beban per jam jangka sangat pendek dibahas pada topik spesialis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, Bab 2, dan Bab 4 ke studi energi (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis total MWh bulanan mentah tanpa koreksi jumlah hari.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi STL, transformasi log, dan uji stasioneritas</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan transformasi Box-Cox dan pemeriksaan akar unit sebelum memilih model kandidat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan hasil STL (F_T, F_S) serta memastikan orde diferensiasi (d, D) yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek kestabilan amplitudo sebelum/sesudah log</li>
    <li>Pengukuran F_T dan F_S</li>
    <li>Konfirmasi silang uji KPSS dan ADF</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi logaritma menyamakan lebar variasi relatif agar model aditif bekerja stabil (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil log beban harian. 2. Jalankan STL mode robust dan catat F_T, F_S. 3. Jalankan uji KPSS setelah diferensiasi musiman D = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sesudah D = 1 pada data log, plot ACF tidak lagi memiliki peluruhan panjang dan uji KPSS memberi p &gt; 0,10 sehingga tidak diperlukan diferensiasi berlebih. Latihan: sebutkan dampak bila d = 2 dipaksakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis variabel suhu eksternal (cooling degree days) disebut sebagai pengayaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 dan Bab 11 subbab C (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan transformasi log tanpa mencatat faktor penyesuaian balik saat kembali ke MWh.</p>
  </details>
  <details>
  <summary><h3>C. Membangun tiga kandidat: Seasonal Naive, ETS, dan SARIMA</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tolok ukur dasar melawan dua keluarga peramalan utama pada 12 bulan uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi RMSE, MAE, MAPE, MASE, dan uji Ljung-Box ketiga model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan benchmark Seasonal Naive</li>
    <li>Estimasi ETS(M,A,M) dan SARIMA(0,1,1)(0,1,1)_{12}</li>
    <li>Verifikasi residual bebas autokorelasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan adil menuntut ketiga model dievaluasi pada horizon dan skala asli MWh yang identik (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hasilkan ramalan 12 bulan dari tiap kandidat. 2. Kembalikan ke skala MWh harian lalu kalikan jumlah hari bulan. 3. Susun tabel perbandingan metrik dan p-value Ljung-Box.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seasonal Naive memberi MASE = 1,00 (RMSE 320 MWh); ETS memberi MASE = 0,58 (RMSE 185 MWh); SARIMA memberi MASE = 0,61 (RMSE 195 MWh). Keduanya lolos Ljung-Box. Latihan: pilih pemenang dan jelaskan alasan memilih ETS atau gabungan rata-rata keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Model regresi dinamis dengan suhu cuaca dirujuk sebagai pengembangan tahap lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 7, Bab 11, Bab 16, dan Bab 17 (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung RMSE pemenang pada skala log lalu membandingkannya dengan benchmark skala MWh.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi interval prediksi dan cadangan kapasitas gardu</h3></summary>
  <p><strong>Catatan:</strong> Mengubah ketidakpastian ramalan menjadi rekomendasi margin cadangan pembangkit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung cakupan empiris interval 95% serta menjelaskan risiko kekurangan daya pada bulan puncak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan berapa bulan uji jatuh di dalam pita 95%</li>
    <li>Asimetri biaya pemadaman vs cadangan idle</li>
    <li>Penetapan kapasitas siaga berbasis batas atas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem ketenagalistrikan, batas atas interval prediksi 95% menjadi acuan perencanaan kapasitas siaga saat beban puncak (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung cakupan empiris 12 bulan uji. 2. Identifikasi puncak batas atas di musim panas. 3. Rekomendasikan margin cadangan yang sesuai toleransi risiko.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 12 bulan uji (100%) masuk pita 95% ETS dengan puncak beban proyeksi Mei 4.800 MWh dan batas atas 95% sebesar 5.150 MWh. Operator menyiapkan cadangan minimum 5.150 MWh. Latihan: bandingkan risiko jika operator hanya memakai angka titik 4.800 MWh.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi ekonomi penjadwalan pembangkit berada pada teknik kelistrikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 16 subbab E dengan aplikasi nyata energi (Hyndman &amp; Athanasopoulos, 2021).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ramalan pasti meleset kecil tanpa mengecek lebar batas atas di bulan puncak.</p>
  </details>
  <details>
  <summary><h3>E. Pemantauan anomali cuaca dan evaluasi ulang berkala</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tata kelola model pasca-penerapan agar tetap akurat menghadapi perubahan iklim dan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang protokol audit residual bulanan dan pemicu kalibrasi ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembandingan realisasi bulanan terhadap pita 80%/95%</li>
    <li>Pencatatan peristiwa ekstrem (gelombang panas, gangguan industri)</li>
    <li>Jadwal evaluasi ulang model per kuartal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemantauan berkelanjutan menjaga kinerja model ketika kondisi cuaca atau struktur industri berubah (Box et al., 2015).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan data bulan terbaru ke berkas utama. 2. Hitung galat aktual dan periksa apakah masih dalam pita 80%. 3. Lakukan fit ulang parameter secara berkala dan dokumentasikan perubahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila gelombang panas berkepanjangan mendorong beban dua bulan berurutan di atas pita 95%, tim menandai faktor suhu ekstrem untuk masuk sebagai prediktor regresi dinamis pada siklus berikutnya. Latihan: susun jadwal pemantauan tahunan satu halaman.</p>
  <h4>Batas Cakupan</h4>
  <p>Otomatisasi peringatan waktu nyata berada di luar lingkup blueprint.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan seluruh alur Buku 34 dari gagasan awal Bab 1 hingga operasi nyata Bab 18 (Box et al., 2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan satu model beku tanpa evaluasi ulang selama lebih dari dua tahun.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan kompetensi dan transisi ke analisis multivariat</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan merangkum penguasaan deret waktu univariat dan membuka pintu menuju pemodelan banyak variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan batas ketika satu seri perlu diperkaya oleh banyak seri terkait pada buku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekap kompetensi utama dari grafik hingga SARIMA</li>
    <li>Kapan analisis beralih ke multivariat (VAR/regresi dinamis)</li>
    <li>Pemetaan kesinambungan ke Buku 35</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret waktu univariat memodelkan sejarah satu variabel; interaksi simultan antar-banyak variabel dibahas pada model multivariat (Shumway &amp; Stoffer, 2017).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan masalah cukup diselesaikan oleh riwayat satu seri. 2. Bila ada umpan balik dua arah antar-variabel ekonomi, siapkan pendekatan multivariat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika beban listrik di tiga wilayah saling memengaruhi bersama harga bahan bakar dan suhu, tim beralih dari model univariat ke model multivariat. Latihan: klasifikasikan empat masalah bisnis ke univariat atau multivariat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar singkat ini tidak menurunkan persamaan VAR atau kointegrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 34 dan menjadi jembatan menuju buku multivariat berikutnya di Rumpun 08 (Shumway &amp; Stoffer, 2017).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa satu seri tunggal menjawab hubungan kausal timbal balik antar-lima variabel makro.</p>
  </details>
</details>

<section>
<h2>Daftar Pustaka</h2>
<ul>
  <li>Box, G. E. P., Jenkins, G. M., Reinsel, G. C., &amp; Ljung, G. M. (2015). <em>Time Series Analysis: Forecasting and Control</em> (5th ed.). John Wiley &amp; Sons. ISBN 978-1-118-67502-1. https://www.wiley.com/en-us/shop/general-introductory-statistics/time-series-analysis-forecasting-and-control-5th-edition-p-9781118675021</li>
  <li>Hyndman, R. J., &amp; Athanasopoulos, G. (2021). <em>Forecasting: Principles and Practice</em> (3rd ed.). OTexts. ISBN 978-0-9875071-3-6. https://otexts.com/fpp3/</li>
  <li>Shumway, R. H., &amp; Stoffer, D. S. (2017). <em>Time Series Analysis and Its Applications: With R Examples</em> (4th ed.). Springer. ISBN 978-3-319-52451-1. https://doi.org/10.1007/978-3-319-52452-8</li>
</ul>
</section>
