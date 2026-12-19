<h1>Model Pertumbuhan, Peluruhan, dan Laju Perubahan</h1>

<h2>Identitas Buku dan Batas Cakupan</h2>
<ul>
  <li><strong>Bidang:</strong> 01. MATEMATIKA</li>
  <li><strong>Cabang:</strong> Matematika Terapan</li>
  <li><strong>Rumpun:</strong> 02. Model Pertumbuhan, Populasi, dan Perubahan</li>
  <li><strong>Berkas:</strong> Blueprint Buku 09.md</li>
  <li><strong>Struktur:</strong> 18 bab, 90 subbab (seluruh subbab memuat 7 label wajib dan 1 label opsional <em>Kesalahan umum</em> di posisi terakhir)</li>
</ul>
<p><strong>Batas Cakupan:</strong> pertumbuhan, peluruhan, dan laju perubahan sebagai <em>output model</em> terapan — gagasan laju proporsional, perbandingan model linear terhadap multiplikatif, model pertumbuhan eksponensial kontinu dan diskrit, peluruhan eksponensial dan konstanta waktu rata-rata, waktu-paruh dan waktu-ganda (beserta Aturan 70 dan waktu-paruh efektif), laju perubahan absolut versus relatif, daya dukung lingkungan dan model pertumbuhan terbatas, model pertumbuhan logistik Verhulst serta titik belok, peluruhan menuju nilai latar (Hukum Pendinginan Newton dan pencampuran kadar), pembacaan tabel laju dan grafik semi-log/log-log, estimasi parameter dari data observasi dan audit residual, kesalahan umum pemodelan laju, studi latihan pertumbuhan biologis/digital, peluruhan radioaktif/farmakokinetika, penyebaran informasi dan kurva adopsi, penanggalan Karbon-14, proyeksi kapasitas dan pemanenan lestari, sistem gabungan tumbuh–luruh satu/dua kompartemen dasar, serta kajian kasus terpadu susut hasil panen. Formulasi dan teknik penyelesaian formal persamaan diferensial biasa (ODE) menjadi milik cabang <strong>Calculus Buku 35–37</strong> dan cabang <strong>Persamaan Diferensial</strong>; bunga majemuk dan instrumen finansial menjadi milik cabang <strong>Matematika Keuangan Buku 03</strong>.</p>

<h2>Daftar Bab Buku 09</h2>
<ol>
  <li>Bab 1: Gagasan Model Pertumbuhan dan Laju Perubahan (5 subbab)</li>
  <li>Bab 2: Model Pertumbuhan Eksponensial (y(t) = y₀ eʳᵗ) (5 subbab)</li>
  <li>Bab 3: Model Peluruhan Eksponensial (y(t) = y₀ e⁻ᵏᵗ) (5 subbab)</li>
  <li>Bab 4: Waktu-Paruh (T₁/₂) dan Waktu-Ganda (T_d) (5 subbab)</li>
  <li>Bab 5: Laju Perubahan Absolut versus Laju Pertumbuhan Relatif (5 subbab)</li>
  <li>Bab 6: Pertumbuhan dengan Batas dan Daya Dukung Lingkungan (5 subbab)</li>
  <li>Bab 7: Model Pertumbuhan Logistik dan Titik Belok (5 subbab)</li>
  <li>Bab 8: Peluruhan Menuju Nilai Latar dan Hukum Pendinginan Newton (5 subbab)</li>
  <li>Bab 9: Membaca Tabel Laju, Grafik Semi-Log, dan Tren Nilai (5 subbab)</li>
  <li>Bab 10: Menaksir Parameter Model dari Data Observasi (5 subbab)</li>
  <li>Bab 11: Kesalahan Umum dan Jebakan Pemodelan Laju (5 subbab)</li>
  <li>Bab 12: Studi Latihan Pertumbuhan Biologis dan Digital (5 subbab)</li>
  <li>Bab 13: Studi Latihan Peluruhan Radioaktif dan Farmakokinetika (5 subbab)</li>
  <li>Bab 14: Pemodelan Penyebaran Informasi dan Kurva Adopsi (5 subbab)</li>
  <li>Bab 15: Estimasi Waktu-Paruh dan Penanggalan Karbon-14 (5 subbab)</li>
  <li>Bab 16: Proyeksi Pertumbuhan untuk Perencanaan Kapasitas (5 subbab)</li>
  <li>Bab 17: Sistem Gabungan Tumbuh dan Luruh (Kompartemen Dasar) (5 subbab)</li>
  <li>Bab 18: Kajian Kasus Terpadu: Susut Hasil Panen dan Pengawetan (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan Model Pertumbuhan dan Laju Perubahan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka meletakkan kerangka berpikir pemodelan terapan untuk besaran yang berubah terhadap waktu: hubungan antara nilai saat ini, laju perubahan, nilai awal, dan verifikasi kewajaran keluaran model.</p>

  <details>
  <summary><h3>A. Laju perubahan yang sebanding dengan ukuran populasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan intuisi fisis dan biologis di balik asumsi bahwa laju perubahan suatu besaran sebanding dengan ukurannya saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan intuisi fisis dan biologis di balik asumsi bahwa laju perubahan suatu besaran sebanding dengan ukurannya saat ini.</p>
  <h4>Poin bahasan</h4><p>Pada banyak sistem alam, semakin besar populasi atau massa awal, semakin banyak individu yang bereproduksi atau meluruh per satuan waktu; Asumsi proporsionalitas menyatakan bahwa rasio antara laju perubahan dan ukuran populasi bernilai konstan sepanjang waktu; Jika konstanta proporsionalitas positif, besaran tumbuh; jika negatif, besaran meluruh; jika nol, besaran tetap; Buku ini fokus membaca makna keluaran model tersebut tanpa mengulang teknik penyelesaian formal ODE.</p>
  <h4>Definisi &amp; notasi</h4><p>Besaran $y(t)$ sebagai fungsi waktu $t \ge 0$, laju perubahan sesaat $\frac{dy}{dt}$, dan konstanta laju proporsional $r \in \mathbb{R}$ (Giordano, Fox, & Horton, 2014, Bab 1.1; Edelstein-Keshet, 2005, Bab 1.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum proporsionalitas dasar: $\frac{dy}{dt} = r\,y(t)$, dengan $r \gt 0$ menyatakan pertumbuhan dan $r \lt 0$ menyatakan peluruhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: koloni bakteri berukuran $1\,000$ sel dengan $r = 0{,}2\text{ jam}^{-1}$ bertumbuh dengan laju awal $0{,}2 \times 1\,000 = 200\text{ sel/jam}$. Latihan: bila ukuran koloni berlipat menjadi $2\,000$ sel dengan nilai $r$ yang sama, berapakah laju pertumbuhan sesaatnya? (jawab: $400\text{ sel/jam}$).</p>
  <h4>Batas Cakupan</h4><p>Teknik integrasi pemisahan variabel untuk menyelesaikan persamaan diferensial dibahas di Calculus Buku 35–37 dan cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi konseptual untuk seluruh model pertumbuhan eksponensial (Bab 2), peluruhan (Bab 3), dan modifikasi batas daya dukung (Bab 6–7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju pertumbuhan $dy/dt$ selalu konstan (seperti garis lurus) padahal hanya laju <em>relatif</em> $r$ yang konstan.</p>
  </details>

  <details>
  <summary><h3>B. Peran nilai awal dan domain waktu pada keluaran model</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi arti fisik kondisi awal $y(0) = y_0$ dan menentukan domain waktu yang masuk akal bagi penerapan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi arti fisik kondisi awal $y(0) = y_0$ dan menentukan domain waktu yang masuk akal bagi penerapan model.</p>
  <h4>Poin bahasan</h4><p>Model perubahan yang sama dapat menghasilkan lintasan angka sangat berbeda bila titik awalnya berbeda; Nilai awal $y_0$ berfungsi sebagai jangkar skala pada $t = 0$, misalnya jumlah mikroba awal atau massa zat radioaktif mula-mula; Domain waktu $t$ dalam model terapan umumnya dibatasi pada $t \ge 0$ dan hanya berlaku hingga horizon prediksi yang divalidasi; Pemilihan titik acuan $t = 0$ dapat digeser ke tahun atau jam pengamatan pertama agar perhitungan lebih sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi awal $y(0) = y_0$ dengan $y_0 \gt 0$ untuk besaran populasi atau massa positif, serta domain $t \in [0, T_{\max}]$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penggeseran acuan waktu: jika pengamatan dimulai pada tahun $t_{\text{ref}}$, gunakan variabel waktu relatif $\tau = t - t_{\text{ref}}$ sehingga $y(\tau = 0) = y(t_{\text{ref}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika data penduduk dicatat sejak tahun $2020$ sebesar $120\,000$ jiwa, tetapkan $t = 0$ untuk tahun $2020$ sehingga $y_0 = 120\,000$ dan tahun $2026$ bersesuaian dengan $t = 6$. Latihan: apa makna nilai $y(t)$ untuk $t = -5$ pada model yang baru mulai diamati saat reaktor dinyalakan pada $t = 0$? (jawab: tidak bermakna secara fisis karena sistem belum beroperasi sebelum $t = 0$).</p>
  <h4>Batas Cakupan</h4><p>Kajian eksistensi dan ketunggalan solusi masalah nilai awal (Teorema Picard–Lindelöf) berada pada cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4><p>Memastikan pembaca selalu menyertakan definisi $t = 0$ dan satuan sebelum membaca grafik atau tabel laju (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tahun kalender mentah seperti $t = 2025$ ke dalam rumus yang dibangun dengan acuan $t = 0$ sebagai tahun $2020$.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan model pertumbuhan aditif (linear) dan multiplikatif (eksponensial)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan pola pertambahan tetap per satuan waktu dengan pola persentase tetap per satuan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pola pertambahan tetap per satuan waktu dengan pola persentase tetap per satuan waktu.</p>
  <h4>Poin bahasan</h4><p>Model aditif menambahkan jumlah mutlak konstan $\Delta y = m$ di setiap langkah waktu yang sama; Model multiplikatif mengalikan nilai saat ini dengan faktor tetap $(1 + g)$ atau faktor kontinu $e^{rt}$ di setiap selang waktu; Dalam jangka pendek, kurva eksponensial dengan laju kecil dapat terlihat hampir menyerupai garis lurus; Dalam jangka panjang, pertumbuhan multiplikatif selalu melampaui pertumbuhan aditif sebesar apa pun kemiringan garis lurusnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pertumbuhan linear $y(t) = y_0 + m t$ vs pertumbuhan multiplikatif diskrit $y_n = y_0 (1+g)^n$ (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio dua suku berurutan: pada linear selisih $y_{n+1} - y_n = m$ konstan; pada multiplikatif rasio $\frac{y_{n+1}}{y_n} = 1 + g$ konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mulai dari $100$ unit, model aditif $+20$/jam menghasilkan $100, 120, 140, 160$; model multiplikatif $+20\%$/jam menghasilkan $100, 120, 144, 172{,}8$. Latihan: pada langkah ke-4, berapakah selisih antara kedua model tersebut? (jawab: $207{,}36 - 180 = 27{,}36$ unit).</p>
  <h4>Batas Cakupan</h4><p>Aplikasi bunga tunggal dan bunga majemuk pada instrumen keuangan menjadi milik cabang Matematika Keuangan Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembeda mendasar sebelum memasuki formulasi eksponensial kontinu di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi data multiplikatif dengan garis lurus sehingga hasil proyeksi jangka panjang meleset jauh terlalu rendah.</p>
  </details>

  <details>
  <summary><h3>D. Satuan, analisis dimensi, dan konsistensi skala waktu</h3></summary>

  <p><strong>Catatan:</strong> Memastikan satuan waktu pada parameter laju $r$ selalu selaras dengan satuan variabel waktu $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan satuan waktu pada parameter laju $r$ selalu selaras dengan satuan variabel waktu $t$.</p>
  <h4>Poin bahasan</h4><p>Perkalian $r \cdot t$ di dalam eksponen $e^{rt}$ wajib tidak berdimensi (<em>dimensionless</em>); Jika $t$ dinyatakan dalam hari, maka $r$ harus bersatuan $\text{hari}^{-1}$; jika $t$ dalam tahun, maka $r$ bersatuan $\text{tahun}^{-1}$; Konversi laju antar-satuan waktu dilakukan melalui perkalian atau pembagian faktor waktu pada laju kontinu; Pemeriksaan dimensi adalah cara tercepat menangkap kesalahan input sebelum menafsirkan prediksi model.</p>
  <h4>Definisi &amp; notasi</h4><p>Dimensi $[y] = \text{unit populasi/massa}$, $[t] = T$, sehingga $[r] = T^{-1}$ dan $[r\,t] = 1$ (Murray, 2002, Bab 1.1; Giordano, Fox, & Horton, 2014, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi laju kontinu dari per jam ke per hari: $r_{\text{hari}} = 24 \cdot r_{\text{jam}}$ (sehingga $r_{\text{hari}} \cdot 1\text{ hari} = r_{\text{jam}} \cdot 24\text{ jam}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laju peluruhan $k = 0{,}01\text{ menit}^{-1}$ setara dengan $k = 0{,}60\text{ jam}^{-1}$ pada model kontinu $e^{-kt}$. Latihan: jika seseorang memasukkan $r = 0{,}1\text{ bulan}^{-1}$ dengan $t = 2$ (tahun) ke dalam $e^{rt}$, apakah hasilnya sah? (jawab: tidak sah; $t = 2$ tahun harus diubah menjadi $t = 24$ bulan sehingga eksponennya $0{,}1 \times 24 = 2{,}4$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode Buckingham-$\Pi$ penuh untuk fisika fluida (berada di luar cakupan buku terapan ini).</p>
  <h4>Keterkaitan</h4><p>Menjadi pagar pemeriksaan wajib pada semua soal cerita dan estimasi parameter di Bab 4, Bab 10, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi persentase diskrit $2\%$/bulan langsung menjadi $24\%$/tahun tanpa membedakan laju kontinu dan majemuk diskrit.</p>
  </details>

  <details>
  <summary><h3>E. Pemeriksaan kewajaran keluaran model dan batas validitas</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan daftar periksa singkat untuk menguji apakah output model masuk akal secara fisis maupun numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan daftar periksa singkat untuk menguji apakah output model masuk akal secara fisis maupun numerik.</p>
  <h4>Poin bahasan</h4><p>Uji batas ekstrem: periksa perilaku model saat $t = 0$ (harus kembali ke $y_0$) dan saat $t \to \infty$; Uji tanda: pastikan populasi, massa, atau konsentrasi hasil model tidak bernilai negatif secara tidak sengaja; Uji monotonisitas: pada model pertumbuhan murni nilai tidak boleh turun; pada peluruhan murni nilai tidak boleh naik; Validasi terhadap data nyata selalu mendahului penggunaan model untuk pengambilan keputusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria kelayakan keluaran model: $y(0) = y_0$, $y(t) \ge 0$, serta kesesuaian arah tren $\text{sgn}(dy/dt)$ (Giordano, Fox, & Horton, 2014, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi 3 tahap: (1) cek $y(0)$, (2) cek satuan $r\,t$, (3) bandingkan minimal satu prediksi di dalam rentang data observasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: model pertumbuhan penduduk kota yang memprediksi $50$ miliar jiwa dalam $100$ tahun jelas melanggar daya dukung bumi sehingga batas validitas model eksponensial sudah terlampaui. Latihan: bila model peluruhan obat memberi hasil $-2\text{ mg}$ pada $t = 12$ jam, tanda kesalahan apa yang terjadi? (jawab: model linear dipakai alih-alih peluruhan eksponensial, atau terjadi kesalahan tanda minus).</p>
  <h4>Batas Cakupan</h4><p>Metode statistik uji kecocokan formal (<em>goodness-of-fit</em>) dibahas secara mendalam pada cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pola pikir kritis yang akan diperdalam pada Bab 11 (Kesalahan Umum Model Laju).</p>
  <h4>Kesalahan umum</h4><p>Mempercayai angka desimal panjang keluaran kalkulator tanpa memeriksa apakah angkanya masuk akal di dunia nyata.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Model Pertumbuhan Eksponensial (y(t) = y₀ eʳᵗ)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan bentuk keluaran model pertumbuhan eksponensial kontinu (model Malthusian), sifat-sifat kurvanya, perbandingan dengan bentuk diskrit, serta batas asumsi sumber daya tak terbatas.</p>

  <details>
  <summary><h3>A. Bentuk baku dan makna setiap komponen rumus eksponensial kontinu</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan peran nilai awal $y_0$, konstanta Euler $e$, laju pertumbuhan kontinu $r$, dan waktu $t$ dalam keluaran model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan peran nilai awal $y_0$, konstanta Euler $e$, laju pertumbuhan kontinu $r$, dan waktu $t$ dalam keluaran model.</p>
  <h4>Poin bahasan</h4><p>Bentuk standar model pertumbuhan eksponensial kontinu adalah $y(t) = y_0 e^{rt}$ dengan $y_0 \gt 0$ dan $r \gt 0$; Nilai $y_0$ menentukan tinggi kurva saat memotong sumbu vertikal ($t = 0$); Konstanta $r$ mengendalikan seberapa cepat kurva menanjak; perubahan kecil pada $r$ menghasilkan perbedaan besar pada $t$ panjang; Model ini sering disebut model Malthusian ketika diterapkan pada populasi organisme tanpa hambatan lingkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi eksponensial $y(t) = y_0 e^{rt}$, $e \approx 2{,}71828$, $y_0 = y(0) \gt 0$, dan $r \gt 0$ (Braun, 1993, Bab 1.5; Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ke depan: $y(t) = y_0 e^{rt}$; penyelesaian waktu mencapai target $y^*$: $t = \frac{1}{r}\ln\!\left(\frac{y^*}{y_0}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: populasi $y_0 = 500$ dengan $r = 0{,}15\text{ tahun}^{-1}$ pada $t = 10$ tahun menjadi $y(10) = 500 e^{1{,}5} \approx 500 \times 4{,}4817 \approx 2\,241$ individu. Latihan: kapan populasi tersebut mencapai $1\,500$ individu? (jawab: $t = \frac{\ln 3}{0{,}15} \approx \frac{1{,}0986}{0{,}15} \approx 7{,}32$ tahun).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian bahwa $y(t) = y_0 e^{rt}$ merupakan satu-satunya solusi ODE $y' = ry$ diserahkan ke Calculus Buku 35–37.</p>
  <h4>Keterkaitan</h4><p>Menjadi model acuan utama sebelum dibandingkan dengan model berbatas (Bab 6) dan logistik (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $e^{rt}$ sebagai $(e \cdot r)^t$ atau menggunakan logaritma basis 10 (<code>log</code>) alih-alih logaritma natural (<code>ln</code>).</p>
  </details>

  <details>
  <summary><h3>B. Bentuk diskrit yₙ = y₀(1+g)ⁿ versus bentuk kontinu y₀eʳᵗ</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan laju pertumbuhan kontinu $r$ dengan laju pertumbuhan diskrit per periode $g$ agar keduanya memberikan hasil identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan laju pertumbuhan kontinu $r$ dengan laju pertumbuhan diskrit per periode $g$ agar keduanya memberikan hasil identik.</p>
  <h4>Poin bahasan</h4><p>Data sensus, laporan tahunan, atau pertumbuhan per generasi serangga sering disajikan sebagai faktor diskrit $(1 + g)$ per periode; Dua model memberikan nilai tepat sama di setiap bilangan bulat $t = n$ jika dan hanya jika $1 + g = e^r$; Dari kesetaraan tersebut diperoleh hubungan $r = \ln(1 + g)$ dan $g = e^r - 1$; Untuk laju kecil ($|g| \ll 1$), nilai $r$ dan $g$ hampir sama, tetapi selisihnya membesar tajam pada laju tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju diskrit $g \gt 0$ per periode vs laju kontinu sesaat $r = \ln(1+g)$ (Edelstein-Keshet, 2005, Bab 1.2; Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus konversi eksak: $y_0 (1 + g)^t = y_0 e^{t\ln(1+g)}$, sehingga $r = \ln(1+g)$ dan $g = e^r - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pertumbuhan diskrit $g = 10\%$ per tahun ($0{,}10$) setara dengan laju kontinu $r = \ln(1{,}10) \approx 0{,}09531\text{ tahun}^{-1}$. Untuk $g = 50\%$ ($0{,}50$), $r = \ln(1{,}50) \approx 0{,}40547\text{ tahun}^{-1}$ (beda hampir $0{,}10$!). Latihan: jika suatu bakteri tumbuh kontinu dengan $r = 0{,}20\text{ jam}^{-1}$, berapakah persentase kenaikannya dalam tepat $1$ jam? (jawab: $e^{0{,}20} - 1 \approx 0{,}2214 = 22{,}14\%$).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan rumus bunga majemuk nominal vs efektif dalam perbankan dibahas di Matematika Keuangan Buku 03.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan konversi data tahunan saat membangun parameter dari tabel di Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pertumbuhan kontinu $20\%$ per jam sama persis dengan kenaikan $20\%$ pada akhir jam pertama.</p>
  </details>

  <details>
  <summary><h3>C. Sifat kelipatan konstan dan ketidaktergantungan terhadap titik awal</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa rasio pertumbuhan pada selang waktu sama panjang $\Delta t$ selalu tetap, di mana pun selang itu dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa rasio pertumbuhan pada selang waktu sama panjang $\Delta t$ selalu tetap, di mana pun selang itu dimulai.</p>
  <h4>Poin bahasan</h4><p>Pada model eksponensial, jika waktu bergeser sebesar $\Delta t$, nilai populasi selalu dikalikan faktor tetap $e^{r\Delta t}$; Faktor pengali ini sama sekali tidak bergantung pada nilai saat ini $y(t)$ maupun waktu awal $t$; Akibatnya, kurva eksponensial memiliki sifat <em>swaserupa secara skala vertikal</em>: menggeser kurva ke kanan hanya sama dengan memperkecil $y_0$; Sifat ini mendasari konsep waktu-ganda konstan yang dibahas khusus pada Bab 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat semigrup eksponensial: $\frac{y(t + \Delta t)}{y(t)} = e^{r\Delta t}$ untuk seluruh $t \ge 0$ dan $\Delta t \gt 0$ (Strogatz, 2015, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $y(t_1)$ diketahui, nilai pada $t_2$ langsung dihitung tanpa perlu mencari $y_0$: $y(t_2) = y(t_1) e^{r(t_2 - t_1)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika jumlah mikroba bertambah dari $300$ menjadi $450$ (faktor $1{,}5$) dalam $2$ jam, maka $2$ jam berikutnya menjadi $450 \times 1{,}5 = 675$, dan $2$ jam setelahnya menjadi $1\,012{,}5$. Latihan: tanpa mencari $r$, berapa nilai $y(10)$ bila $y(2)=80$ dan $y(6)=240$? (jawab: selang waktu $\Delta t = 4$ mengalikan nilai dengan $240/80 = 3$, sehingga $y(10) = 240 \times 3 = 720$).</p>
  <h4>Batas Cakupan</h4><p>Sifat faktor konstan ini gugur segera setelah hambatan daya dukung muncul (lihat Bab 6–7).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke perhitungan cepat waktu-ganda (Bab 4) dan uji data tabel (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mencari selisih $y(t+\Delta t) - y(t)$ lalu mengharapkannya konstan di setiap interval waktu.</p>
  </details>

  <details>
  <summary><h3>D. Sensitivitas proyeksi terhadap galat kecil pada parameter r</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan efek pembesaran galat akibat letak parameter $r$ di dalam eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan efek pembesaran galat akibat letak parameter $r$ di dalam eksponen.</p>
  <h4>Poin bahasan</h4><p>Kesalahan kecil $\Delta r$ dalam menaksir laju pertumbuhan menghasilkan faktor pengali galat sebesar $e^{t\Delta r}$ pada prediksi; Pada horizon pendek, $e^{t\Delta r} \approx 1 + t\Delta r$ sehingga galat relatif masih moderat; Pada horizon panjang ($t$ besar), galat relatif tumbuh secara eksponensial pula dan dapat melampaui $100\%$; Oleh karena itu, ketelitian pengukuran data awal sangat menentukan keandalan proyeksi jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio prediksi terdistorsi terhadap prediksi benar: $\frac{\tilde{y}(t)}{y(t)} = \frac{y_0 e^{(r+\Delta r)t}}{y_0 e^{rt}} = e^{t\Delta r}$ (Giordano, Fox, & Horton, 2014, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $t\Delta r$ kecil, galat relatif kira-kira $t\Delta r \times 100\%$; untuk nilai besar wajib dihitung tepat sebagai $(e^{t\Delta r} - 1) \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: taksiran $r = 0{,}04$ meleset menjadi $0{,}05$ ($\Delta r = 0{,}01$). Pada $t = 5$ tahun, rasio $e^{0{,}05} \approx 1{,}051$ (galat $5{,}1\%$); namun pada $t = 100$ tahun, rasio $e^{1} \approx 2{,}718$ (galat $+171{,}8\%$!). Latihan: jika $\Delta r = 0{,}005\text{ tahun}^{-1}$, kira-kira pada tahun ke berapa prediksi akan meleset dua kali lipat? (jawab: saat $e^{0{,}005 t} = 2 \implies t = \frac{\ln 2}{0{,}005} \approx 138{,}6$ tahun).</p>
  <h4>Batas Cakupan</h4><p>Teori perambatan galat multivariat penuh dibahas di cabang Statistika dan Analisis Numerik.</p>
  <h4>Keterkaitan</h4><p>Memberi landasan kuantitatif saat melakukan estimasi parameter dari data berderau di Bab 10 dan perencanaan di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa kesalahan $0{,}5\%$ pada laju pertumbuhan hanya akan menyebabkan kesalahan $0{,}5\%$ pada hasil proyeksi 50 tahun.</p>
  </details>

  <details>
  <summary><h3>E. Batas realistis model Malthusian dan tanda runtuhnya asumsi</h3></summary>

  <p><strong>Catatan:</strong> Mengenali situasi dunia nyata ketika pertumbuhan eksponensial tidak lagi dapat dipertahankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali situasi dunia nyata ketika pertumbuhan eksponensial tidak lagi dapat dipertahankan.</p>
  <h4>Poin bahasan</h4><p>Model eksponensial mengasumsikan ketersediaan ruang, energi, makanan, dan sumber daya yang tak terbatas; Pada dunia nyata, tidak ada populasi biologis atau pangsa pasar yang dapat tumbuh eksponensial selamanya; Tanda awal runtuhnya asumsi adalah turunnya rasio $y(t+\Delta t)/y(t)$ seiring membesarnya $y(t)$; Meskipun terbatas di jangka panjang, model ini sangat akurat pada fase awal ekspansi atau ledakan mikroba.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas divergen model Malthusian: $\lim_{t \to \infty} y_0 e^{rt} = +\infty$ untuk $r \gt 0$ (Murray, 2002, Bab 1.1; Braun, 1993, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator diagnostik: hitung laju relatif empiris $r_k = \frac{1}{\Delta t}\ln\!\left(\frac{y_{k+1}}{y_k}\right)$; jika $r_k$ turun sistematis, model eksponensial mulai tidak cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: populasi bakteri dalam cawan Petri tumbuh eksponensial selama 6 jam pertama, tetapi melambat drastis saat nutrisi mulai habis dan limbah menumpuk. Latihan: jika rasio populasi per dekade turun berturut-turut dari $1{,}30$ menjadi $1{,}21$ lalu $1{,}12$, model lanjutan apa yang lebih tepat dipertimbangkan? (jawab: model pertumbuhan dengan batas / logistik pada Bab 6–7).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan rinci mekanisme keterbatasan lingkungan akan dikupas penuh di Bab 6 dan Bab 7.</p>
  <h4>Keterkaitan</h4><p>Membangun jembatan logis dari fase bebas hambatan menuju fase saturasi.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva pertumbuhan eksponensial fase awal melampaui kapasitas fisik ruang atau pasar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Model Peluruhan Eksponensial (y(t) = y₀ e⁻ᵏᵗ)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah model peluruhan eksponensial untuk besaran yang menyusut sebanding dengan jumlah sisanya, seperti zat radioaktif, eliminasi obat, dan redaman intensitas cahaya.</p>

  <details>
  <summary><h3>A. Bentuk baku peluruhan eksponensial dan konstanta laju k</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi struktur keluaran peluruhan $y(t) = y_0 e^{-kt}$ beserta tanda positif konvensi untuk konstanta peluruhan $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi struktur keluaran peluruhan $y(t) = y_0 e^{-kt}$ beserta tanda positif konvensi untuk konstanta peluruhan $k$.</p>
  <h4>Poin bahasan</h4><p>Pada model peluruhan, laju berkurangnya suatu zat sebanding dengan jumlah zat yang masih tersisa: $dy/dt = -k y$; Konvensi standar menulis tanda negatif secara eksplisit sehingga konstanta peluruhan $k \gt 0$; Nilai $y(t)$ selalu positif dan turun secara monoton menuju nol sebagai asimtot mendatar; Semakin besar nilai $k$, semakin curam penurunan kurva di dekat $t = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi peluruhan $y(t) = y_0 e^{-kt}$ dengan $y_0 \gt 0$ dan konstanta peluruhan $k \gt 0$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3; Braun, 1993, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisa fraksi setelah waktu $t$: $f(t) = \frac{y(t)}{y_0} = e^{-kt} \in (0, 1]$; fraksi yang telah hilang: $1 - e^{-kt}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sampel obat $y_0 = 200\text{ mg}$ dalam darah dengan $k = 0{,}25\text{ jam}^{-1}$ setelah $t = 4$ jam tersisa $200 e^{-1} \approx 73{,}58\text{ mg}$ (sekitar $36{,}79\%$ tersisa, $63{,}21\%$ tereliminasi). Latihan: kapan fraksi tersisa tepat mencapai $10\%$? (jawab: $e^{-0{,}25 t} = 0{,}10 \implies t = \frac{\ln 10}{0{,}25} \approx 9{,}21$ jam).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme kimia-fisika di balik konstanta peluruhan radioaktif nuklir bukan cakupan matematika terapan ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi kembaran simetris dari Bab 2 dan prasyarat utama penentuan waktu-paruh (Bab 4 & Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $k$ bertanda negatif lagi ke dalam rumus $e^{-kt}$ sehingga berubah menjadi pertumbuhan eksponensial $e^{+|k|t}$.</p>
  </details>

  <details>
  <summary><h3>B. Konsep asimtot nol: mengapa secara matematis tidak pernah benar-benar nol</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan makna matematis $\lim_{t \to \infty} e^{-kt} = 0$ sekaligus membedakannya dari batas deteksi alat ukur nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan makna matematis $\lim_{t \to \infty} e^{-kt} = 0$ sekaligus membedakannya dari batas deteksi alat ukur nyata.</p>
  <h4>Poin bahasan</h4><p>Karena $e^{-kt} \gt 0$ untuk semua bilangan riil terhingga $t$, fungsi peluruhan murni tidak pernah menyentuh sumbu waktu; Setiap selang waktu tertentu mengurangi sisa menjadi suatu fraksi tetap, bukan menguranginya dengan jumlah konstan hingga habis; Dalam praktik laboratorium, sebuah zat dianggap "habis" ketika nilainya turun di bawah ambang deteksi instrumen atau batas klinis; Konsep asimtot ini berbeda tajam dari model pengurangan linear yang memotong nol pada waktu tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Limit asimtotik $\lim_{t \to \infty} y_0 e^{-kt} = 0^+$ untuk $k \gt 0$ (Braun, 1993, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu mencapai ambang batas praktis $\varepsilon \gt 0$: $t_{\varepsilon} = \frac{1}{k}\ln\!\left(\frac{y_0}{\varepsilon}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila zat awal $1\,000\text{ Bq}$ memiliki $k = 0{,}5\text{ hari}^{-1}$ dan batas deteksi alat adalah $1\text{ Bq}$, maka zat tampak habis pada $t = \frac{\ln 1000}{0{,}5} \approx 13{,}82$ hari. Latihan: menurut rumus murni, apakah nilai $y(100)$ sudah sama dengan $0$? (jawab: tidak, $y(100) = 1000 e^{-50} \gt 0$, meski sangat kecil secara fisik).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan diskrit jumlah atom saat populasi sangat kecil memerlukan proses stokastik Poisson di cabang Probabilitas.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah tafsir saat menjawab soal kapan "seluruh zat habis" pada Bab 13 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan persamaan $y_0 e^{-kt} = 0$ dengan aljabar seolah-olah memiliki solusi waktu $t$ berhingga.</p>
  </details>

  <details>
  <summary><h3>C. Konstanta waktu rata-rata (τ = 1/k) sebagai ukuran laju</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan parameter waktu-karakteristik $\tau = 1/k$ (<em>mean lifetime</em>) dan hubungannya dengan fraksi $1/e$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan parameter waktu-karakteristik $\tau = 1/k$ (<em>mean lifetime</em>) dan hubungannya dengan fraksi $1/e$.</p>
  <h4>Poin bahasan</h4><p>Kebalikan dari konstanta peluruhan $k$ memiliki satuan waktu dan disebut konstanta waktu atau umur rata-rata $\tau = 1/k$; Tepat setelah satu konstanta waktu ($t = \tau$), nilai besaran menyusut menjadi $e^{-1} \approx 36{,}79\%$ dari nilai awal; Setelah $t = 5\tau$, sisa tinggal $e^{-5} \approx 0{,}67\%$, yang sering dipakai insinyur sebagai patokan proses hampir tuntas; Hubungan antara konstanta waktu $\tau$ dan waktu-paruh $T_{1/2}$ adalah $T_{1/2} = \tau \ln 2 \approx 0{,}6931\,\tau$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu $\tau = \frac{1}{k}$ dengan satuan waktu $[\tau] = T$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk alternatif peluruhan: $y(t) = y_0 e^{-t/\tau}$; pada $t = \tau$, $y(\tau) = y_0 / e \approx 0{,}3679\,y_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah sistem memiliki $k = 0{,}2\text{ detik}^{-1}$, maka $\tau = 5$ detik. Pada $t = 5$ detik tersisa $36{,}79\%$, pada $t = 10$ detik ($2\tau$) tersisa $e^{-2} \approx 13{,}53\%$. Latihan: jika suatu isotop punya $\tau = 10$ hari, berapa persen yang tersisa setelah $30$ hari? (jawab: $e^{-3} \approx 4{,}98\%$).</p>
  <h4>Batas Cakupan</h4><p>Konsep konstanta waktu $RC$ dalam rangkaian listrik dibahas lebih lanjut di Bidang 04 Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman parameter sebelum membandingkannya dengan waktu-paruh di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap umur rata-rata $\tau = 1/k$ sama nilainya dengan waktu-paruh $T_{1/2}$ (padahal $\tau \approx 1{,}443\,T_{1/2}$).</p>
  </details>

  <details>
  <summary><h3>D. Peluruhan diskrit per tahap yₙ = y₀(1−d)ⁿ vs kontinu y₀e⁻ᵏᵗ</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan penyusutan persentase tetap per langkah diskrit (seperti penyusutan nilai atau pantulan) dengan peluruhan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penyusutan persentase tetap per langkah diskrit (seperti penyusutan nilai atau pantulan) dengan peluruhan kontinu.</p>
  <h4>Poin bahasan</h4><p>Pada proses bertahap, setiap langkah mengurangi nilai sebesar fraksi tetap $d \in (0, 1)$, menghasilkan $y_n = y_0 (1 - d)^n$; Konversi ke model kontinu dilakukan melalui penyamaan faktor peluruhan: $1 - d = e^{-k}$, sehingga $k = -\ln(1 - d)$; Perhatikan bahwa untuk $d$ mendekati $1$, $k$ membesar menuju $+\infty$; Sebagai contoh, penyusutan $50\%$ per langkah setara dengan $k = -\ln(0{,}5) = \ln 2 \approx 0{,}6931$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi penyusutan diskrit $d \in (0, 1)$ vs konstanta kontinu $k = -\ln(1-d) \gt 0$ (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus konversi: $d = 1 - e^{-k}$ dan $k = -\ln(1-d)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah filter menyaring $30\%$ intensitas cahaya per lembar ($d = 0{,}30$), maka $3$ lembar menyisakan $(0{,}70)^3 = 0{,}343 = 34{,}3\%$, yang setara dengan $k = -\ln(0{,}70) \approx 0{,}3567\text{ lembar}^{-1}$. Latihan: jika suatu zat meluruh kontinu sebesar $k = 0{,}10\text{ hari}^{-1}$, berapa persenkah penurunannya dalam $1$ hari penuh? (jawab: $1 - e^{-0{,}10} \approx 9{,}52\%$, sedikit lebih kecil dari $10\%$).</p>
  <h4>Batas Cakupan</h4><p>Masalah depresiasi akuntansi garis lurus maupun saldo menurun berada pada cabang Matematika Keuangan.</p>
  <h4>Keterkaitan</h4><p>Berpasangan simetris dengan konversi pertumbuhan Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluruhan kontinu $k = 50\%$ per jam akan menyisakan tepat $50\%$ setelah 1 jam (nyatanya tersisa $e^{-0{,}5} \approx 60{,}65\%$).</p>
  </details>

  <details>
  <summary><h3>E. Membedakan peluruhan menuju nol dari peluruhan menuju nilai latar</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan fenomena yang menyusut ke nol (radioaktivitas) dari fenomena yang menyusut menuju suhu atau kadar lingkungan ($y_{\text{env}} \gt 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan fenomena yang menyusut ke nol (radioaktivitas) dari fenomena yang menyusut menuju suhu atau kadar lingkungan ($y_{\text{env}} \gt 0$).</p>
  <h4>Poin bahasan</h4><p>Model $y_0 e^{-kt}$ selalu memiliki asimtot mendatar $y = 0$; Banyak proses pendinginan, pengeringan, atau pencampuran justru berhenti pada suatu nilai latar non-nol $y_{\text{env}}$; Bila model $y_0 e^{-kt}$ dipaksakan pada data yang menuju nilai latar positif, prediksi jangka panjang akan selalu terlalu rendah; Solusinya adalah menerapkan model peluruhan pada <em>selisih</em> terhadap nilai latar: $y(t) - y_{\text{env}}$ (lihat Bab 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran asimtot: $y(t) \to 0$ (peluruhan murni) vs $y(t) \to y_{\text{env}} \neq 0$ (peluruhan bergeser) (Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji visual cepat: pada skala semi-log ($\ln y$ vs $t$), peluruhan murni membentuk garis lurus; peluruhan menuju nilai latar positif akan melengkung mendatar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: secangkir kopi panas $90^\circ\text{C}$ di ruang bersuhu $25^\circ\text{C}$ akan meluruh menuju $25^\circ\text{C}$, bukan $0^\circ\text{C}$. Latihan: jika kadar oksigen kolam diukur meluruh menuju ambang keseimbangan $6\text{ mg/L}$, besaran apakah yang meluruh eksponensial menuju nol? (jawab: selisih $y(t) - 6$).</p>
  <h4>Batas Cakupan</h4><p>Penjabaran lengkap Hukum Pendinginan Newton disajikan pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk tidak memaksakan satu pola rumus pada seluruh kasus peluruhan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $y(t) = 90 e^{-kt}$ untuk memprediksi suhu kopi sehingga dalam waktu lama suhu kopi diprediksi membeku di $0^\circ\text{C}$ di dalam ruangan hangat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Waktu-Paruh (T₁/₂) dan Waktu-Ganda (T_d)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dua indikator waktu paling intuitif dalam model eksponensial—waktu-ganda untuk pertumbuhan dan waktu-paruh untuk peluruhan—beserta rumus konversi langsung dan penggunaannya dalam perhitungan cepat.</p>

  <details>
  <summary><h3>A. Rumus waktu-ganda (doubling time) dan sifat konstannya</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan dan menafsirkan rumus waktu-ganda $T_d = \frac{\ln 2}{r}$ dari model pertumbuhan eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menafsirkan rumus waktu-ganda $T_d = \frac{\ln 2}{r}$ dari model pertumbuhan eksponensial.</p>
  <h4>Poin bahasan</h4><p>Waktu-ganda $T_d$ adalah selang waktu yang dibutuhkan oleh besaran bertumbuh eksponensial untuk menjadi tepat dua kali lipat ukuran awalnya; Karena faktor $y_0$ saling menghapus di kedua ruas persamaan $2 y_0 = y_0 e^{r T_d}$, waktu-ganda tidak bergantung pada ukuran populasi awal; Nilai numerik $\ln 2 \approx 0{,}6931$ melahirkan aturan praktis "Aturan 70" dalam literatur demografi; Setiap kali waktu bertambah $T_d$, populasi menjadi $2, 4, 8, 16, \dots$ kali lipat.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu-ganda $T_d = \frac{\ln 2}{r} \approx \frac{0{,}6931}{r}$ dengan $r \gt 0$ (Edelstein-Keshet, 2005, Bab 1.1; Braun, 1993, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penulisan model langsung dalam basis 2: $y(t) = y_0 \cdot 2^{t / T_d}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: populasi dengan laju kontinu $r = 0{,}035\text{ tahun}^{-1}$ ($3{,}5\%$) memiliki waktu-ganda $T_d = \frac{0{,}6931}{0{,}035} \approx 19{,}80$ tahun. Latihan: bila waktu-ganda suatu koloni ragi adalah $3$ jam dan awalnya ada $250$ sel, berapa jumlahnya setelah $12$ jam? (jawab: $12/3 = 4$ kali penggandaan, sehingga $250 \times 2^4 = 4\,000$ sel).</p>
  <h4>Batas Cakupan</h4><p>Aturan 70 hanya aproksimasi cepat untuk laju tahunan kecil; untuk perhitungan eksak selalu gunakan $\ln 2$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan parameter abstrak $r$ di Bab 2 dengan ukuran waktu yang mudah dibayangkan pembaca awam.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa menggandakan $y_0$ akan memperpanjang atau memperpendek waktu-ganda $T_d$.</p>
  </details>

  <details>
  <summary><h3>B. Rumus waktu-paruh (half-life) pada peluruhan eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan dan menggunakan rumus waktu-paruh $T_{1/2} = \frac{\ln 2}{k}$ untuk menghitung sisa zat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menggunakan rumus waktu-paruh $T_{1/2} = \frac{\ln 2}{k}$ untuk menghitung sisa zat.</p>
  <h4>Poin bahasan</h4><p>Waktu-paruh $T_{1/2}$ adalah selang waktu yang dibutuhkan agar suatu besaran menyusut menjadi tepat separuh ($50\%$) dari nilai awalnya; Secara matematis identik dengan waktu-ganda: $T_{1/2} = \frac{\ln 2}{k}$ tidak bergantung pada massa awal $y_0$; Setelah $n$ kali waktu-paruh, sisa fraksi zat tepat $\left(\frac{1}{2}\right)^n = 2^{-n}$; Indikator ini menjadi standar pelaporan pada fisika nuklir (isotop radioaktif) dan farmakokinetika (eliminasi obat).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu-paruh $T_{1/2} = \frac{\ln 2}{k} \approx \frac{0{,}6931}{k}$ dengan $k \gt 0$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3; Braun, 1993, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk alternatif basis 2: $y(t) = y_0 \left(\frac{1}{2}\right)^{t / T_{1/2}} = y_0 \cdot 2^{-t / T_{1/2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: isotop Iodin-131 memiliki $T_{1/2} \approx 8$ hari. Dari sampel $80\text{ mg}$, setelah $24$ hari ($3$ waktu-paruh) tersisa $80 \times (1/2)^3 = 10\text{ mg}$. Latihan: berapa persentase awal yang <em>telah meluruh</em> setelah tepat $4$ waktu-paruh? (jawab: tersisa $1/16 = 6{,}25\%$, sehingga yang telah meluruh $93{,}75\%$!).</p>
  <h4>Batas Cakupan</h4><p>Metode penaksiran waktu-paruh dari data berderau dan penanggalan Karbon-14 dikembangkan penuh di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Melengkapi model peluruhan Bab 3 agar perhitungan kelipatan separuh dapat dilakukan tanpa kalkulator logaritma.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa dua kali waktu-paruh berarti zat habis $100\%$ (nyatanya tersisa $25\%$).</p>
  </details>

  <details>
  <summary><h3>C. Konversi dua arah antara (r, k) dan (T_d, T₁/₂) serta kelipatan lain</h3></summary>

  <p><strong>Catatan:</strong> Mengonversi parameter laju kontinu ke waktu-lipat sembarang $m$ (seperti waktu tiga kali lipat atau waktu tersisa 10%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi parameter laju kontinu ke waktu-lipat sembarang $m$ (seperti waktu tiga kali lipat atau waktu tersisa 10%).</p>
  <h4>Poin bahasan</h4><p>Dari $T_d$ atau $T_{1/2}$, konstanta laju kontinu selalu dapat dipulihkan dengan $r = \frac{\ln 2}{T_d}$ atau $k = \frac{\ln 2}{T_{1/2}}$; Konsep yang sama berlaku untuk kelipatan apa pun $m \gt 1$: waktu menjadi $m$ kali lipat adalah $T_m = \frac{\ln m}{r}$; Perhatikan bahwa waktu menjadi 4 kali lipat adalah tepat $2 T_d$, dan waktu menjadi 8 kali lipat adalah $3 T_d$; Namun waktu menjadi 3 kali lipat <em>bukan</em> $1{,}5 T_d$, melainkan $\frac{\ln 3}{\ln 2} T_d \approx 1{,}585\,T_d$.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu kelipatan $m$: $T_m = \frac{\ln m}{r} = (\log_2 m)\,T_d$ untuk $m \gt 1$ (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu menyusut hingga fraksi $p \in (0,1)$: $T_p = \frac{-\ln p}{k} = (-\log_2 p)\,T_{1/2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: waktu untuk turun ke $10\%$ ($p = 0{,}1$) sama dengan $-\log_2(0{,}1)\,T_{1/2} \approx 3{,}322\,T_{1/2}$. Jika $T_{1/2} = 6$ jam, maka zat tersisa $10\%$ setelah $3{,}322 \times 6 \approx 19{,}93$ jam. Latihan: jika waktu-ganda bakteri adalah $20$ menit, berapa menit untuk menjadi $3$ kali lipat? (jawab: $20 \times \log_2 3 \approx 20 \times 1{,}585 = 31{,}7$ menit).</p>
  <h4>Batas Cakupan</h4><p>Batas ketepatan aritmetika mengikuti angka penting data masukan.</p>
  <h4>Keterkaitan</h4><p>Memberikan alat serbaguna untuk menjawab soal target waktu pada Bab 12, Bab 13, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menginterpolasi secara linear bahwa waktu mencapai $3\times$ lipat adalah rata-rata dari waktu $2\times$ dan $4\times$ lipat ($1{,}5\,T_d$).</p>
  </details>

  <details>
  <summary><h3>D. Aproksimasi Aturan 70 / 72 dan batas ketelitiannya</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan asal-usul Aturan 70 dari $\ln 2 \approx 0{,}6931$ dan kapan aproksimasi ini menyimpang jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal-usul Aturan 70 dari $\ln 2 \approx 0{,}6931$ dan kapan aproksimasi ini menyimpang jauh.</p>
  <h4>Poin bahasan</h4><p>Jika laju pertumbuhan tahunan diskrit $g$ dinyatakan dalam persen $G = 100g$, maka $T_d = \frac{\ln 2}{\ln(1 + G/100)}$; Untuk $G$ kecil, $\ln(1 + G/100) \approx G/100$, sehingga $T_d \approx \frac{69{,}31}{G}$, yang sering dibulatkan menjadi $70/G$ (atau $72/G$ karena banyak pembaginya); Semakin besar nilai $G$, semakin buruk ketelitian Aturan 70 karena galat pendekatan $\ln(1+g) \approx g$ membesar; Pada $G = 20\%$, rumus eksak memberi $3{,}80$ tahun sementara $70/20 = 3{,}50$ tahun (melenceng hampir $8\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi <em>Rule of 70</em>: $T_d \approx \frac{70}{G}$ vs nilai eksak $T_d = \frac{\ln 2}{\ln(1 + G/100)}$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel pembanding cepat: $G=1\% \implies 69{,}7$ vs $70$; $G=5\% \implies 14{,}2$ vs $14$; $G=10\% \implies 7{,}27$ vs $7$; $G=20\% \implies 3{,}80$ vs $3{,}5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: populasi bertumbuh $2\%$ per tahun ($G=2$); Aturan 70 memperkirakan $T_d \approx 35$ tahun, sedangkan nilai eksak $\frac{\ln 2}{\ln 1{,}02} \approx 35{,}003$ tahun (sangat akurat!). Latihan: apakah Aturan 70 akurat untuk menaksir waktu-ganda pertumbuhan $50\%$ per tahun? (jawab: tidak; eksak $\approx 1{,}71$ tahun vs Aturan 70 $1{,}40$ tahun, galat sekitar $18\%$).</p>
  <h4>Batas Cakupan</h4><p>Pemakaian Aturan 72 dalam konteks suku bunga perbankan dibahas pada Matematika Keuangan Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali konversi diskrit–kontinu Bab 2B dengan perhitungan mental cepat.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus $70/G$ pada laju pertumbuhan sangat tinggi tanpa menyadari bahwa pendekatan itu mengasumsikan $G \ll 100$.</p>
  </details>

  <details>
  <summary><h3>E. Waktu-paruh efektif pada proses peluruhan ganda yang berjalan bersamaan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung konstanta peluruhan total dan waktu-paruh efektif ketika dua mekanisme peluruhan berlangsung serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konstanta peluruhan total dan waktu-paruh efektif ketika dua mekanisme peluruhan berlangsung serentak.</p>
  <h4>Poin bahasan</h4><p>Dalam sistem nyata, satu besaran sering menyusut akibat dua penyebab bebas secara bersamaan—misalnya peluruhan fisik radioaktif dan pembuangan biologis dari tubuh; Masing-masing mekanisme menyumbang laju kontinu $k_1$ dan $k_2$, sehingga laju totalnya adalah penjumlahan: $k_{\text{eff}} = k_1 + k_2$; Karena $T_{1/2} = \ln 2 / k$, waktu-paruh efektif mengikuti rumus kebalikan harmonik, bukan penjumlahan langsung; Waktu-paruh efektif selalu lebih pendek daripada waktu-paruh terpendek dari masing-masing mekanisme tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluruhan gabungan: $k_{\text{eff}} = k_1 + k_2$ dan $\frac{1}{T_{\text{eff}}} = \frac{1}{T_1} + \frac{1}{T_2}$ (Braun, 1993, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk cepat dua proses: $T_{\text{eff}} = \frac{T_1 T_2}{T_1 + T_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: isotop medis memiliki waktu-paruh fisik $T_1 = 6$ jam dan waktu-paruh biologis pembuangan ginjal $T_2 = 3$ jam. Maka $T_{\text{eff}} = \frac{6 \times 3}{6 + 3} = 2$ jam (lebih cepat dari 3 jam maupun 6 jam!). Latihan: jika suatu bahan menyusut karena penguapan ($T_1 = 10$ hari) dan degradasi cahaya ($T_2 = 10$ hari), berapakah waktu-paruh efektifnya? (jawab: $5$ hari).</p>
  <h4>Batas Cakupan</h4><p>Interaksi dua kompartemen bertingkat (seri) yang saling mengisi dibahas terpisah pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis peluruhan farmakokinetika dan studi kasus susut hasil panen di Bab 13 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan atau merata-ratakan waktu-paruh ($T_1 + T_2$ atau $(T_1+T_2)/2$) alih-alih menjumlahkan laju kontinu $k_1 + k_2$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Laju Perubahan Absolut versus Laju Pertumbuhan Relatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas laju perubahan absolut ($dy/dt$ atau $\Delta y/\Delta t$) dari laju perubahan relatif ($\frac{1}{y}\frac{dy}{dt}$ atau persentase perubahan) agar pembaca tidak salah membandingkan tren antar-kelompok berukuran berbeda.</p>

  <details>
  <summary><h3>A. Definisi laju perubahan rata-rata dan laju perubahan sesaat</h3></summary>

  <p><strong>Catatan:</strong> Membedakan selisih terukur antar dua titik waktu diskrit dengan kemiringan garis singgung pada satu titik waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan selisih terukur antar dua titik waktu diskrit dengan kemiringan garis singgung pada satu titik waktu.</p>
  <h4>Poin bahasan</h4><p>Laju perubahan rata-rata pada selang $[t_1, t_2]$ adalah $\frac{y(t_2) - y(t_1)}{t_2 - t_1}$, bersatuan unit per waktu; Laju perubahan sesaat di titik $t$ adalah $y'(t) = \frac{dy}{dt}$, yang menggambarkan kecepatan perubahan tepat di saat itu; Pada model eksponensial yang melengkung ke atas, laju rata-rata pada $[t_1, t_2]$ selalu lebih besar daripada laju sesaat di $t_1$ dan lebih kecil daripada laju sesaat di $t_2$; Pengukuran lapangan selalu menghasilkan laju rata-rata, sedangkan model kontinu menghasilkan laju sesaat.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju rata-rata $\bar{v} = \frac{\Delta y}{\Delta t}$ dan laju sesaat $y'(t) = \lim_{\Delta t \to 0} \frac{y(t+\Delta t)-y(t)}{\Delta t}$ (Boyce, DiPrima, & Meade, 2017, Bab 1.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $y(t) = y_0 e^{rt}$, laju sesaat di titik $t$ adalah $y'(t) = r\,y(t) = r y_0 e^{rt}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: populasi naik dari $1\,000$ ($t=0$) menjadi $1\,221$ ($t=2$) dengan $r=0{,}10$. Laju rata-rata pada $[0,2]$ adalah $(1221 - 1000)/2 = 110{,}5$/tahun; laju sesaat di $t=0$ adalah $100$/tahun; laju sesaat di $t=2$ adalah $122{,}1$/tahun. Latihan: mengapa laju rata-rata $110{,}5$ berada di antara $100$ dan $122{,}1$? (jawab: sesuai Teorema Nilai Rata-Rata, kemiringan tali busur selalu sama dengan kemiringan sesaat di suatu titik antara $t=0$ dan $t=2$).</p>
  <h4>Batas Cakupan</h4><p>Definisi formal limit dan aturan diferensiasi lengkap menjadi materi utama cabang Calculus.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk menafsirkan kolom selisih pada tabel laju di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai laju rata-rata satu dekade penuh dengan laju sesaat di awal dekade.</p>
  </details>

  <details>
  <summary><h3>B. Laju pertumbuhan relatif (per kapita) dan satuannya</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan laju pertumbuhan relatif $r(t) = \frac{y'(t)}{y(t)}$ sebagai indikator efisiensi pertumbuhan yang bebas skala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan laju pertumbuhan relatif $r(t) = \frac{y'(t)}{y(t)}$ sebagai indikator efisiensi pertumbuhan yang bebas skala.</p>
  <h4>Poin bahasan</h4><p>Laju perubahan absolut sulit dipakai membandingkan dua kota atau dua negara yang ukuran populasinya sangat timpang; Laju pertumbuhan relatif (per kapita) membagi laju perubahan absolut dengan ukuran saat ini: $\frac{1}{y}\frac{dy}{dt}$; Pada model eksponensial, laju relatif bernilai konstan $r$; pada model logistik (Bab 7), laju relatif justru turun linear seiring membesarnya $y$; Laju relatif dapat dinyatakan dalam bentuk desimal per waktu (mis. $0{,}02\text{ tahun}^{-1}$) maupun persen per waktu ($2\%/\text{tahun}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pertumbuhan relatif $r(t) = \frac{1}{y(t)}\frac{dy}{dt} = \frac{d}{dt}[\ln y(t)]$ (Edelstein-Keshet, 2005, Bab 1.1; Murray, 2002, Bab 1.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi diskrit dari dua pengamatan berurutan: $r_{\text{rel}} \approx \frac{y_2 - y_1}{y_1 (t_2 - t_1)}$ atau nilai kontinu eksak $r = \frac{\ln(y_2/y_1)}{t_2 - t_1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kota A ($100\,000$ jiwa) bertambah $5\,000$ jiwa/tahun ($r = 5\%/\text{tahun}$); Kota B ($1\,000\,000$ jiwa) bertambah $20\,000$ jiwa/tahun ($r = 2\%/\text{tahun}$). Kota B tumbuh lebih besar secara absolut, tetapi Kota A tumbuh lebih cepat secara relatif! Latihan: berapa laju relatif sesaat dari kurva $y(t) = 400 e^{-0{,}08t}$? (jawab: selalu konstan $-0{,}08\text{ satuan waktu}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan laju relatif dalam pertumbuhan ekonomi makro (PDB) dibahas terpisah di luar bidang Matematika.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci utama membedakan kurva eksponensial (laju relatif konstan) dari logistik (laju relatif menurun) pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menghimpulkan sebuah wilayah berkembang lebih pesat hanya karena pertambahan angka kepalanya besar tanpa membagi dengan ukuran awalnya.</p>
  </details>

  <details>
  <summary><h3>C. Efek basis (base effect) dan jebakan perbandingan persentase</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana ukuran penyebut awal yang kecil atau besar mendistorsi interpretasi lonjakan persentase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana ukuran penyebut awal yang kecil atau besar mendistorsi interpretasi lonjakan persentase.</p>
  <h4>Poin bahasan</h4><p>Kenaikan dari $2$ kasus menjadi $4$ kasus bernilai $+100\%$, sementara kenaikan dari $1\,000$ menjadi $1\,200$ kasus hanya $+20\%$; Fenomena ini disebut efek basis (<em>base effect</em>): nilai awal kecil membuat perubahan absolut kecil tampak dramatis dalam persentase; Sebaliknya, saat basis sudah sangat besar, laju relatif kecil (misal $2\%$) dapat menghasilkan tambahan absolut masif; Pelaporan perubahan yang jujur selalu menyajikan kedua ukuran sekaligus: angka absolut dan persentase relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas persentase terhadap basis awal: $\Delta\% = \frac{y_2 - y_1}{y_1} \times 100\%$ (Giordano, Fox, & Horton, 2014, Bab 1.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji asimetri persentase: kenaikan $+p\%$ diikuti penurunan $-p\%$ selalu berakhir di bawah nilai awal: $y_0(1+p)(1-p) = y_0(1-p^2) \lt y_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stok turun $50\%$ dari $100$ ke $50$, lalu naik kembali $50\%$ menjadi $75$ (bukan $100$!). Untuk kembali ke $100$ dari $50$, dibutuhkan kenaikan $+100\%$. Latihan: pada persentase kontinu, jika $r = +0{,}20$ selama 1 tahun lalu $r = -0{,}20$ selama 1 tahun berikutnya, berapakah nilai akhirnya? (jawab: tepat kembali ke $y_0$ karena $e^{0{,}20} e^{-0{,}20} = 1$!).</p>
  <h4>Batas Cakupan</h4><p>Kajian efek basis dalam indeks harga dan inflasi merupakan ranah Ekonomi dan Statistika.</p>
  <h4>Keterkaitan</h4><p>Menegaskan keunggulan simetri logaritmik pada laju kontinu dibandingkan persentase diskrit.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase diskrit $+20\%$ dan $-20\%$ lalu mengira efek bersihnya nol.</p>
  </details>

  <details>
  <summary><h3>D. Selisih titik persen (percentage points) vs perubahan persen relatif</h3></summary>

  <p><strong>Catatan:</strong> Membedakan perubahan aditif pada indikator berbentuk persen (titik persen) dari perubahan multiplikatif (persen relatif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perubahan aditif pada indikator berbentuk persen (titik persen) dari perubahan multiplikatif (persen relatif).</p>
  <h4>Poin bahasan</h4><p>Jika tingkat pertumbuhan berubah dari $2\%$ menjadi $3\%$, kenaikannya adalah $1$ <em>titik persen</em> (<em>percentage point</em>); Secara relatif, perubahan dari $2\%$ ke $3\%$ adalah kenaikan sebesar $\frac{3-2}{2} = 50\%$; Mencampuradukkan keduanya sering menimbulkan salah kutip berita, laporan kebijakan, maupun soal cerita; Biasakan menulis satuan eksplisit "pp" (<em>percentage point</em>) untuk selisih langsung antar-persentase.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih aditif $\Delta p = p_2 - p_1$ (titik persen) vs perubahan relatif $\frac{p_2 - p_1}{p_1} \times 100\%$ (Giordano, Fox, & Horton, 2014, Bab 1.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $p_1 = 4\%$ dan $p_2 = 6\%$: selisih = $+2$ titik persen; perubahan relatif = $+50\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tingkat susut panen turun dari $10\%$ menjadi $8\%$. Penurunannya adalah $2$ titik persen, yang setara dengan penurunan relatif sebesar $20\%$ terhadap tingkat susut sebelumnya. Latihan: bila pangsa pasar naik dari $5\%$ menjadi $6\%$, berapakah kenaikannya dalam titik persen dan dalam persen relatif? (jawab: $+1$ titik persen, atau $+20\%$ secara relatif).</p>
  <h4>Batas Cakupan</h4><p>Standar penulisan statistik resmi lembaga survei tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Menjaga presisi bahasa kuantitatif pada studi kasus Bab 14 (penyebaran informasi) dan Bab 18 (susut panen).</p>
  <h4>Kesalahan umum</h4><p>Menyebut penurunan laju dari $8\%$ menjadi $4\%$ sebagai "turun $4\%$" alih-alih "turun $4$ titik persen (atau $50\%$ relatif)".</p>
  </details>

  <details>
  <summary><h3>E. Membaca dinamika kecepatan dan percepatan perubahan (turunan kedua)</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan tanda $y'$ (naik/turun) dengan tanda $y''$ (melaju/melambat) untuk mendeskripsikan bentuk kurva pertumbuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan tanda $y'$ (naik/turun) dengan tanda $y''$ (melaju/melambat) untuk mendeskripsikan bentuk kurva pertumbuhan.</p>
  <h4>Poin bahasan</h4><p>Tanda $y' \gt 0$ berarti nilai sedang naik, sedangkan $y' \lt 0$ berarti nilai sedang turun; Tanda $y'' \gt 0$ (cekung ke atas) berarti laju sedang <em>meningkat</em> (percepatan positif); tanda $y'' \lt 0$ (cekung ke bawah) berarti laju sedang <em>melambat</em>; Pada pertumbuhan eksponensial ($y' = ry$), $y'' = r^2 y \gt 0$ selalu cekung ke atas (naik makin cepat); Pada peluruhan eksponensial ($y' = -ky$), $y'' = k^2 y \gt 0$ juga cekung ke atas (turun makin lambat).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi empat kuadran bentuk kurva berdasarkan kombinasi $(\text{sgn}(y'), \text{sgn}(y''))$ (Strogatz, 2015, Bab 2.1–2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik tempat tanda $y''$ berubah disebut titik belok (<em>inflection point</em>), tempat laju perubahan absolut mencapai maksimum atau minimum lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kurva pertumbuhan logistik (Bab 7), pada awalnya $y' \gt 0, y'' \gt 0$ (naik makin cepat), melewati titik belok $y = K/2$, lalu berubah menjadi $y' \gt 0, y'' \lt 0$ (masih naik, tetapi makin lambat!). Latihan: kurva peluruhan suhu kopi $T(t) = 25 + 65 e^{-0{,}1 t}$ memiliki tanda $T'$ dan $T''$ apa? (jawab: $T' \lt 0$ dan $T'' \gt 0$, yakni turun makin lambat).</p>
  <h4>Batas Cakupan</h4><p>Analisis konkavitas umum fungsi polinomial dipelajari lengkap di cabang Calculus.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju pemahaman titik belok pada kurva S logistik di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira ketika laju pertumbuhan mulai melambat ($y'' \lt 0$), berarti total populasi ($y$) ikut menurun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pertumbuhan dengan Batas dan Daya Dukung Lingkungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan mekanisme pengereman alami yang membatasi pertumbuhan tak terkendali, mulai dari konsep kapasitas maksimum (daya dukung $K$) hingga model pertumbuhan terbatas (<em>bounded exponential</em>) sebelum memasuki model logistik.</p>

  <details>
  <summary><h3>A. Gagasan daya dukung lingkungan (carrying capacity K)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan kapasitas maksimum $K$ yang dapat ditopang lingkungan secara berkelanjutan dan sifat kestabilannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan kapasitas maksimum $K$ yang dapat ditopang lingkungan secara berkelanjutan dan sifat kestabilannya.</p>
  <h4>Poin bahasan</h4><p>Setiap sistem nyata memiliki keterbatasan sumber daya: makanan, lahan, oksigen, bandwidth jaringan, atau ukuran pasar; Daya dukung $K \gt 0$ adalah tingkat populasi atau adopsi kesetimbangan tempat laju pertumbuhan bersih bernilai nol; Jika populasi berada di bawah $K$, sumber daya berlebih mendorong pertumbuhan menuju $K$; Jika populasi terlanjur melampaui $K$ ($y_0 \gt K$), keterbatasan memicu penurunan menuju $K$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya dukung (<em>carrying capacity</em>) $K \gt 0$ sebagai titik kesetimbangan stabil pada model berbatas (Murray, 2002, Bab 1.1; Edelstein-Keshet, 2005, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi kesetimbangan: $\left.\frac{dy}{dt}\right|_{y = K} = 0$, dengan $\frac{dy}{dt} \gt 0$ untuk $0 \lt y \lt K$ dan $\frac{dy}{dt} \lt 0$ untuk $y \gt K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kolam ikan berkapasitas oksigen maksimum $K = 2\,000$ ekor. Jika ditebar $400$ ekor, populasi akan naik menuju $2\,000$; jika ditebar $2\,600$ ekor, populasi akan menyusut menuju $2\,000$. Latihan: apa yang terjadi jika pada suatu model daya dukung $K$ meningkat akibat perbaikan teknologi pangan? (jawab: titik kesetimbangan naik ke $K_{\text{baru}}$ sehingga populasi yang tadinya jenuh dapat tumbuh kembali).</p>
  <h4>Batas Cakupan</h4><p>Model kapasitas berosilasi atau bergantung waktu $K(t)$ berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi model pertumbuhan terbatas (Bab 6B) dan model logistik (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya dukung $K$ adalah batas fisik yang selalu tidak pernah bisa dilewati oleh nilai awal $y_0$.</p>
  </details>

  <details>
  <summary><h3>B. Model pertumbuhan terbatas (von Bertalanffy / monomolekular)</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan model pertumbuhan dengan laju sebanding <em>sisa kapasitas</em> $K - y$, menghasilkan kurva cekung ke bawah sejak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan model pertumbuhan dengan laju sebanding <em>sisa kapasitas</em> $K - y$, menghasilkan kurva cekung ke bawah sejak awal.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari logistik, model pertumbuhan terbatas mengasumsikan laju perubahan sebanding langsung dengan ruang kosong tersisa $(K - y)$; Bentuk keluaran modelnya adalah $y(t) = K - (K - y_0)e^{-kt}$ dengan $k \gt 0$; Laju pertumbuhan paling tinggi justru terjadi tepat di awal ($t = 0$), lalu melambat terus secara monoton menuju nol; Model ini sangat cocok untuk proses belajar keterampilan awal, pemanasan benda, atau penyebaran informasi dari siaran massal.</p>
  <h4>Definisi &amp; notasi</h4><p>Model <em>bounded exponential</em> (monomolekular): $y(t) = K - (K - y_0)e^{-kt}$ dengan $\frac{dy}{dt} = k(K - y)$ (Giordano, Fox, & Horton, 2014, Bab 1.2; Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih jarak ke batas atas meluruh secara eksponensial: $K - y(t) = (K - y_0) e^{-kt}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kapasitas maksimum $K = 100$ kata baru/minggu, penguasaan awal $y_0 = 20$, laju $k = 0{,}5\text{ minggu}^{-1}$. Setelah $2$ minggu, $y(2) = 100 - 80 e^{-1} \approx 100 - 29{,}43 = 70{,}57$ kata. Latihan: kapan ia mencapai $80\%$ dari sisa kapasitas ($y = 84$ kata)? (jawab: $e^{-0{,}5 t} = 16/80 = 0{,}2 \implies t = \frac{\ln 5}{0{,}5} \approx 3{,}22$ minggu).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dengan model Gompertz hanya disinggung sekilas sebagai konteks pada Bab 6E.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan simetris ke hukum pendinginan Newton (Bab 8) karena keduanya dikendalikan selisih $(K - y)$.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kurva pertumbuhan terbatas $K - (K-y_0)e^{-kt}$ berbentuk huruf S (padahal kurvanya tidak memiliki titik belok!).</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan kurva eksponensial murni, terbatas, dan kurva-S</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan tiga bentuk dasar pertumbuhan berdasarkan perilaku di awal ($t$ kecil) dan di akhir ($t$ besar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tiga bentuk dasar pertumbuhan berdasarkan perilaku di awal ($t$ kecil) dan di akhir ($t$ besar).</p>
  <h4>Poin bahasan</h4><p>Eksponensial murni: tumbuh makin cepat selamanya tanpa batas atas ($y'' \gt 0$, tidak pernah jenuh); Pertumbuhan terbatas (<em>monomolekular</em>): tumbuh paling cepat di awal lalu langsung melambat ($y'' \lt 0$, menuju asimtot $K$); Kurva-S (logistik): awalnya lambat dan mempercepat ($y'' \gt 0$), melewati titik belok, lalu melambat ($y'' \lt 0$) menuju asimtot $K$; Mengamati <em>kapan</em> laju pertumbuhan maksimum tercapai adalah cara tercepat memilih di antara ketiga model ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pemilihan bentuk kurva berdasarkan posisi maksimum $y'(t)$ (Edelstein-Keshet, 2005, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan: $y'$ naik terus $\to$ eksponensial; $y'$ maksimum di $t=0$ $\to$ terbatas; $y'$ maksimum di $t \gt 0$ $\to$ logistik (kurva-S).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: adopsi produk baru lewat mulut ke mulut lambat di awal (sedikit pengguna), cepat di tengah, lalu jenuh saat hampir semua pasar punya $\to$ cocok kurva-S logistik. Iklan TV nasional ke publik luas paling efektif di hari pertama lalu menurun $\to$ cocok model terbatas. Latihan: jika suatu grafik populasi tidak menunjukkan tanda perlambatan sama sekali, model mana yang tidak cocok? (jawab: model terbatas maupun logistik pada bagian atasnya).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan lanjutan pertumbuhan kurva-S berbasis logistik dikupas tuntas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca membedakan model adopsi di Bab 14 (Bass diffusion) yang menggabungkan kedua mekanisme ini.</p>
  <h4>Kesalahan umum</h4><p>Memilih model logistik semata-mata karena ada batas atas $K$ padahal data nyata menunjukkan laju tertinggi terjadi tepat di $t = 0$.</p>
  </details>

  <details>
  <summary><h3>D. Stabilitas kualitatif menggunakan garis fase satu dimensi</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan sketsa tanda $dy/dt$ terhadap $y$ (<em>phase line</em>) untuk membaca arah gerak populasi tanpa menyelesaikan persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sketsa tanda $dy/dt$ terhadap $y$ (<em>phase line</em>) untuk membaca arah gerak populasi tanpa menyelesaikan persamaan.</p>
  <h4>Poin bahasan</h4><p>Garis fase meletakkan nilai $y$ pada satu sumbu dan memberi panah ke kanan bila $dy/dt \gt 0$ atau ke kiri bila $dy/dt \lt 0$; Titik tempat $dy/dt = 0$ adalah titik kesetimbangan (<em>fixed point</em>); Jika panah dari kedua sisi menunjuk <em>menuju</em> titik kesetimbangan, titik itu stabil (<em>attractor</em>); Jika panah menjauh, titik itu tak stabil (<em>repeller</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Garis fase (<em>phase line</em>) $\dot{y} = f(y)$, titik tetap $y^*$ dengan $f(y^*) = 0$, dan uji tanda $f'(y^*)$ (Strogatz, 2015, Bab 2.1–2.2; Hirsch, Smale, & Devaney, 2012, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria stabilitas linear: $f'(y^*) \lt 0 \implies$ stabil; $f'(y^*) \gt 0 \implies$ tak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\dot{y} = k(K - y)$ dengan $k \gt 0$, turunan terhadap $y$ adalah $-k \lt 0$, sehingga $y^* = K$ stabil global (semua nilai awal $y_0$ akan bergerak menuju $K$). Latihan: pada model logistik $\dot{y} = ry(1 - y/K)$, titik tetap mana saja yang muncul dan mana yang stabil? (jawab: $y^* = 0$ tak stabil dan $y^* = K$ stabil).</p>
  <h4>Batas Cakupan</h4><p>Analisis bifurkasi dan sistem dua dimensi berada pada cabang Persamaan Diferensial / Sistem Dinamik.</p>
  <h4>Keterkaitan</h4><p>Memberikan alat visual sederhana untuk mengecek perilaku jangka panjang model logistik (Bab 7) dan pemanenan (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menentukan kestabilan titik tetap dengan mengecek nilai $f(y^*)$ alih-alih tanda $f(y)$ di kiri dan kanan $y^*$.</p>
  </details>

  <details>
  <summary><h3>E. Ambang batas bawah (Efek Allee) sebagai catatan keterbatasan model dasar</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan secara konseptual gagasan populasi minimum lestari (<em>Allee effect</em>) ketika laju pertumbuhan menjadi negatif pada populasi sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan secara konseptual gagasan populasi minimum lestari (<em>Allee effect</em>) ketika laju pertumbuhan menjadi negatif pada populasi sangat kecil.</p>
  <h4>Poin bahasan</h4><p>Model eksponensial dan logistik klasik mengasumsikan populasi yang sangat kecil (misal 2 individu) tetap bisa bertumbuh menuju $K$; Dalam ekologi nyata, spesies yang terlalu jarang mungkin sulit menemukan pasangan atau mempertahankan diri—dikenal sebagai <em>Efek Allee</em>; Hal ini memunculkan ambang batas bawah $A$ ($0 \lt A \lt K$): jika $y_0 \lt A$, populasi justru punah menuju nol; Memahami batas ini mengingatkan pemodel agar tidak menganggap semua populasi kecil pasti pulih sendiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang kepunahan $A$ dengan $0 \lt A \lt K$: $y' \lt 0$ pada $0 \lt y \lt A$, $y' \gt 0$ pada $A \lt y \lt K$, dan $y' \lt 0$ pada $y \gt K$ (Murray, 2002, Bab 1.1; Edelstein-Keshet, 2005, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk skematis kubik: $\frac{dy}{dt} = r y \left(1 - \frac{y}{K}\right)\left(\frac{y}{A} - 1\right)$ dengan tiga kesetimbangan: $0$ (stabil), $A$ (tak stabil), dan $K$ (stabil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila ambang minimum koloni lebah adalah $A = 500$ ekor dan daya dukung $K = 20\,000$ ekor, koloni berisi $300$ ekor akan menyusut hingga punah, sedangkan koloni berisi $800$ ekor akan pulih menuju $20\,000$. Latihan: apa status kestabilan titik $y = A$ pada garis fase? (jawab: tak stabil, karena nilai sedikit di bawahnya turun ke $0$ dan sedikit di atasnya naik ke $K$).</p>
  <h4>Batas Cakupan</h4><p>Penurunan solusi analitik persamaan kubik tidak dibahas dalam buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perspektif batas model sebelum memasuki analisis mendalam model logistik klasik pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa menaruh berapapun kecilnya populasi ($y_0 \gt 0$) selalu menjamin pemulihan menuju daya dukung $K$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Model Pertumbuhan Logistik dan Titik Belok</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara mendalam model pertumbuhan logistik Verhulst (kurva-S): bentuk keluaran eksplisitnya, perilaku laju relatif yang menurun linear, lokasi titik belok $y = K/2$, serta batas asimtotiknya.</p>

  <details>
  <summary><h3>A. Bentuk keluaran model logistik dan faktor pengereman (1 − y/K)</h3></summary>

  <p><strong>Catatan:</strong> Menafsirkan suku pengereman $(1 - y/K)$ dalam persamaan Verhulst serta membaca bentuk eksplisit solusinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan suku pengereman $(1 - y/K)$ dalam persamaan Verhulst serta membaca bentuk eksplisit solusinya.</p>
  <h4>Poin bahasan</h4><p>Model logistik mengalikan laju pertumbuhan eksponensial $ry$ dengan faktor ketersediaan ruang $(1 - y/K)$; Saat $y$ sangat kecil dibanding $K$ ($y \ll K$), faktor pengereman mendekati $1$, sehingga kurva awal tampak eksponensial; Saat $y$ mendekati $K$, faktor pengereman mendekati $0$, sehingga pertumbuhan berhenti mulus; Bentuk eksplisit keluaran model adalah $y(t) = \frac{K}{1 + A e^{-rt}}$ dengan $A = \frac{K - y_0}{y_0}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model logistik Verhulst: $\frac{dy}{dt} = ry\left(1 - \frac{y}{K}\right)$ dan solusi $y(t) = \frac{K}{1 + \left(\frac{K-y_0}{y_0}\right)e^{-rt}}$ (Hirsch, Smale, & Devaney, 2012, Bab 1.2; Murray, 2002, Bab 1.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi pemeriksaan batas: saat $t = 0$, $y(0) = \frac{K}{1 + (K-y_0)/y_0} = y_0$; saat $t \to \infty$, $e^{-rt} \to 0 \implies y(t) \to K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $K = 1\,000$, $y_0 = 100$, $r = 0{,}5\text{ bulan}^{-1}$. Diperoleh $A = (1000 - 100)/100 = 9$. Pada $t = 2$ bulan, $y(2) = \frac{1000}{1 + 9 e^{-1}} \approx \frac{1000}{1 + 3{,}3109} \approx 232$ individu. Latihan: berapakah nilai $A$ bila populasi awal justru di atas daya dukung, yakni $y_0 = 1\,250$? (jawab: $A = (1000 - 1250)/1250 = -0{,}2$, dan kurva akan meluruh turun menuju $1\,000$).</p>
  <h4>Batas Cakupan</h4><p>Penurunan aljabar pecahan parsial untuk mendapatkan rumus eksplisit diserahkan ke Calculus Buku 37 / Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4><p>Menjadi model utama untuk penyebaran informasi (Bab 14) dan perencanaan kapasitas jenuh (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan konstanta $A$ sebagai $K / y_0$ tanpa menguranginya dengan $1$ ($A = K/y_0 - 1$).</p>
  </details>

  <details>
  <summary><h3>B. Penurunan linear laju pertumbuhan relatif terhadap populasi</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa dalam model logistik, rasio $y'/y$ membentuk garis lurus menurun terhadap $y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa dalam model logistik, rasio $y'/y$ membentuk garis lurus menurun terhadap $y$.</p>
  <h4>Poin bahasan</h4><p>Membagi persamaan logistik dengan $y$ menghasilkan laju pertumbuhan relatif $\frac{1}{y}\frac{dy}{dt} = r - \frac{r}{K}y$; Persamaan ini berbentuk garis lurus $y_{\text{rel}} = a + b y$ dengan intersep vertikal $r$ dan gradien negatif $-r/K$; Titik potong sumbu horizontalnya tepat berada di $y = K$ (saat laju pertumbuhan relatif jatuh ke nol); Hubungan linear inilah yang menjadi uji diagnostik terbaik untuk memeriksa apakah data nyata cocok dengan model logistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju relatif logistik: $g(y) = \frac{y'}{y} = r\left(1 - \frac{y}{K}\right) = r - \frac{r}{K}y$ (Edelstein-Keshet, 2005, Bab 1.2; Strogatz, 2015, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika plot $(y, \frac{1}{y}\frac{dy}{dt})$ membentuk garis lurus $g = a + by$ ($a \gt 0, b \lt 0$), maka $r = a$ dan $K = -a/b$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila dari data teramati hubungan linear $g(y) = 0{,}4 - 0{,}0008 y$, maka laju intrinsiknya $r = 0{,}4$ dan daya dukungnya $K = 0{,}4 / 0{,}0008 = 500$. Latihan: berapakah laju pertumbuhan relatif saat populasi tepat berada di setengah daya dukung ($y = K/2$)? (jawab: tepat setengah dari laju intrinsik, yakni $r/2$).</p>
  <h4>Batas Cakupan</h4><p>Pencocokan regresi kuadrat terkecil dari data berderau diulas singkat pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep laju relatif Bab 5B dengan estimasi parameter logistik Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju pertumbuhan <em>intrinsik</em> $r$ pada model logistik sama nilainya dengan laju relatif aktual saat populasi sudah mendekati $K$.</p>
  </details>

  <details>
  <summary><h3>C. Titik belok (y = K/2) dan laju pertumbuhan absolut maksimum</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan letak puncak laju pertumbuhan absolut di setengah daya dukung beserta waktu terjadinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan letak puncak laju pertumbuhan absolut di setengah daya dukung beserta waktu terjadinya.</p>
  <h4>Poin bahasan</h4><p>Fungsi parabola $f(y) = ry(1 - y/K)$ mencapai nilai maksimum tepat di tengah kedua akarnya ($0$ dan $K$), yakni pada $y = K/2$; Nilai laju pertumbuhan absolut maksimum tersebut adalah $y'_{\max} = \frac{rK}{4}$; Untuk kasus awal $y_0 \lt K/2$, waktu terjadinya titik belok adalah $t_{\text{inf}} = \frac{1}{r}\ln\!\left(\frac{K - y_0}{y_0}\right) = \frac{\ln A}{r}$; Setelah melewati $y = K/2$, populasi masih bertambah, tetapi kecepatan pertambahannya makin melambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik belok logistik: $y(t_{\text{inf}}) = \frac{K}{2}$, $y'_{\max} = \frac{rK}{4}$, dan $t_{\text{inf}} = \frac{1}{r}\ln\!\left(\frac{K-y_0}{y_0}\right)$ (Braun, 1993, Bab 1.5; Hirsch, Smale, & Devaney, 2012, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simetri waktu: $y(t_{\text{inf}} + s) + y(t_{\text{inf}} - s) = K$ untuk setiap pergeseran waktu $s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus Bab 7A ($K=1000, y_0=100, r=0{,}5, A=9$), titik belok terjadi saat $y = 500$ pada $t_{\text{inf}} = \frac{\ln 9}{0{,}5} \approx 4{,}39$ bulan, dengan laju puncak $y'_{\max} = \frac{0{,}5 \times 1000}{4} = 125$ individu/bulan. Latihan: jika $y_0 = 600$ dan $K = 1\,000$, apakah kurva logistik memiliki titik belok pada $t \gt 0$? (jawab: tidak, karena sudah berada di atas $K/2 = 500$, sehingga sejak awal melambat menuju $1\,000$).</p>
  <h4>Batas Cakupan</h4><p>Konsep <em>Maximum Sustainable Yield</em> (MSY) dalam pemanenan yang bersandar pada titik $y = K/2$ diulas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi informasi paling strategis dalam perencanaan sumber daya (Bab 16) dan puncak laju penyebaran informasi (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju pertumbuhan maksimum tercapai saat populasi mencapai $K$ (padahal di $y = K$ lajunya justru nol!).</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan tiga rezim nilai awal: y₀ &lt; K/2, K/2 ≤ y₀ &lt; K, dan y₀ &gt; K</h3></summary>

  <p><strong>Catatan:</strong> Mengklasifikasikan bentuk geometris kurva logistik bergantung pada posisi nilai awal terhadap $K/2$ dan $K$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan bentuk geometris kurva logistik bergantung pada posisi nilai awal terhadap $K/2$ dan $K$.</p>
  <h4>Poin bahasan</h4><p>Rezim 1 ($0 \lt y_0 \lt K/2$): kurva berbentuk huruf S lengkap dengan titik belok positif pada $y = K/2$; Rezim 2 ($K/2 \le y_0 \lt K$): kurva naik monoton namun langsung cekung ke bawah sejak $t = 0$ (tidak ada percepatan lagi); Rezim 3 ($y_0 \gt K$): kurva turun monoton cekung ke atas menuju asimtot $K$ dari arah atas (kelebihan populasi); Rezim khusus ($y_0 = K$): kurva mendatar konstan di sepanjang waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi trayektori logistik berdasarkan interval posisi $y_0$ terhadap $\{0, K/2, K\}$ (Boyce, DiPrima, & Meade, 2017, Bab 2.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catatan aljabar Rezim 3: karena $A = (K-y_0)/y_0 \in (-1, 0)$, penyebut $1 + A e^{-rt}$ tetap positif untuk seluruh $t \ge 0$ sehingga solusi tidak meledak di $t \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada danau berdaya dukung $K = 400$ ekor, pelepasan $50$ ekor memberi kurva-S; pelepasan $300$ ekor memberi kurva melambat naik; pelepasan $500$ ekor memberi kurva meluruh turun ke $400$. Latihan: pada $y_0 = 500, K = 400$, berapa nilai $A$? (jawab: $A = (400 - 500)/500 = -0{,}2$).</p>
  <h4>Batas Cakupan</h4><p>Model logistik diskrit ($x_{n+1} = r x_n (1-x_n)$) yang dapat memunculkan osilasi dan <em>chaos</em> berada pada kajian Sistem Dinamik Lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman garis fase Bab 6D dengan bentuk kurva waktu aktual.</p>
  <h4>Kesalahan umum</h4><p>Mengira kurva logistik tidak dapat digunakan ketika populasi awal sudah melebihi daya dukung $K$.</p>
  </details>

  <details>
  <summary><h3>E. Asumsi tersembunyi model logistik dan perbandingannya dengan peta logistik diskrit</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi batasan asumsi <em>penyesuaian instan</em> tanpa jeda waktu serta membedakannya dari iterasi logistik diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi batasan asumsi <em>penyesuaian instan</em> tanpa jeda waktu serta membedakannya dari iterasi logistik diskrit.</p>
  <h4>Poin bahasan</h4><p>Model logistik kontinu mengasumsikan efek kepadatan langsung terasa tanpa jeda waktu (<em>no time lag</em>); Asumsi lain adalah populasi homogen (tidak dibedakan umur, jenis kelamin, atau wilayah) dan $K$ tetap konstan; Pada model logistik kontinu satu dimensi, solusi <em>tidak pernah</em> berosilasi atau melampaui $K$ bila dimulai di bawah $K$; Sebaliknya, versi diskrit (generasi tak tumpang tindih) dapat melampaui $K$, berosilasi, bahkan menjadi kacau (<em>chaotic</em>) untuk laju tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiadaan osilasi pada ODE otonom 1D kontinu vs kemungkinan osilasi pada peta diskrit $x_{n+1} = \mu x_n(1-x_n)$ (Strogatz, 2015, Bab 2.3 & Bab 10.2; Hirsch, Smale, & Devaney, 2012, Bab 15.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sifat monoton kontinu: untuk $\dot{y} = f(y)$, setiap solusi bernilai riil bergerak monoton menuju satu titik tetap atau menuju $\pm\infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: populasi serangga musiman dengan generasi terpisah dapat melonjak melebihi kapasitas makanan lalu anjlok drastis pada musim berikutnya—pola yang tidak dapat ditiru model logistik kontinu murni. Latihan: mengapa solusi model logistik kontinu dari $y_0 \lt K$ tidak pernah melewati $K$? (jawab: karena berdasarkan ketunggalan solusi, ia tidak dapat memotong garis kesetimbangan $y(t) \equiv K$).</p>
  <h4>Batas Cakupan</h4><p>Teori bifurkasi period-doubling dan <em>chaos</em> pada peta logistik diskrit berada di luar cakupan buku terapan ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca agar bijak memilih model kontinu saat menganalisis data pada Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai model logistik kontinu untuk mencoba menangkap data siklus predator-mangsa yang berosilasi naik-turun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Peluruhan Menuju Nilai Latar dan Hukum Pendinginan Newton</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas model peluruhan eksponensial (Bab 3) ke situasi nyata ketika suhu, kadar, atau konsentrasi meluruh menuju nilai kesetimbangan lingkungan $T_{\text{env}} \neq 0$.</p>

  <details>
  <summary><h3>A. Formulasi keluaran Hukum Pendinginan Newton</h3></summary>

  <p><strong>Catatan:</strong> Menuliskan dan menafsirkan rumus suhu sebagai fungsi waktu berdasarkan selisih terhadap suhu lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dan menafsirkan rumus suhu sebagai fungsi waktu berdasarkan selisih terhadap suhu lingkungan.</p>
  <h4>Poin bahasan</h4><p>Hukum Pendinginan Newton menyatakan bahwa laju perubahan suhu benda sebanding dengan selisih suhu benda dan suhu ruang sekitarnya; Model ini juga bekerja simetris untuk <em>pemanasan</em> benda dingin di ruang hangat ($T_0 \lt T_{\text{env}}$); Bentuk keluaran eksplisitnya adalah $T(t) = T_{\text{env}} + (T_0 - T_{\text{env}}) e^{-kt}$ dengan $k \gt 0$; Konstanta $k$ merangkum sifat fisis benda dan medium (luas permukaan, konveksi, kapasitas kalor).</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Pendinginan Newton: $\frac{dT}{dt} = -k(T - T_{\text{env}})$, solusi $T(t) = T_{\text{env}} + (T_0 - T_{\text{env}})e^{-kt}$ (Braun, 1993, Bab 1.3; Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi variabel selisih: $u(t) = T(t) - T_{\text{env}}$ memenuhi peluruhan eksponensial murni $u(t) = u_0 e^{-kt}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air panas $T_0 = 90^\circ\text{C}$ diletakkan di ruang $T_{\text{env}} = 20^\circ\text{C}$ dengan $k = 0{,}05\text{ menit}^{-1}$. Pada $t = 20$ menit, $T(20) = 20 + (90-20)e^{-1} \approx 20 + 25{,}75 = 45{,}75^\circ\text{C}$. Latihan: jika es batu $T_0 = -4^\circ\text{C}$ diletakkan di ruang $20^\circ\text{C}$ (sebelum mencair), apakah tanda koefisien $(T_0 - T_{\text{env}})$ negatif? (jawab: ya, $-24$, sehingga suhu naik menuju $20^\circ\text{C}$).</p>
  <h4>Batas Cakupan</h4><p>Asumsi suhu seragam di seluruh bagian benda (<em>lumped capacitance</em>) dan tidak ada perubahan fasa (seperti membeku/mendidih).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali struktur matematika yang sama persis dengan model pertumbuhan terbatas (Bab 6B).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $T(t) = T_0 e^{-kt}$ tanpa mengurangkan dan menambahkan kembali suhu lingkungan $T_{\text{env}}$.</p>
  </details>

  <details>
  <summary><h3>B. Penentuan konstanta k dari dua titik pengamatan suhu</h3></summary>

  <p><strong>Catatan:</strong> Menghitung nilai konstanta $k$ dari data suhu awal, suhu ruang, dan satu pengukuran tambahan pada waktu $t_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai konstanta $k$ dari data suhu awal, suhu ruang, dan satu pengukuran tambahan pada waktu $t_1$.</p>
  <h4>Poin bahasan</h4><p>Langkah pertama: hitung selisih awal $u_0 = T_0 - T_{\text{env}}$ dan selisih pada $t_1$, yakni $u_1 = T(t_1) - T_{\text{env}}$; Langkah kedua: bentuk rasio selisih $u_1 / u_0 = e^{-k t_1}$; Langkah ketiga: ambil logaritma natural kedua ruas untuk memperoleh $k = -\frac{1}{t_1}\ln\!\left(\frac{u_1}{u_0}\right) = \frac{1}{t_1}\ln\!\left(\frac{u_0}{u_1}\right)$; Perhatikan bahwa $T_0 - T_{\text{env}}$ dan $T_1 - T_{\text{env}}$ harus memiliki tanda sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus estimasi dua titik: $k = \frac{1}{t_1}\ln\!\left(\frac{T_0 - T_{\text{env}}}{T(t_1) - T_{\text{env}}}\right)$ (Braun, 1993, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memprediksi waktu $t$ mencapai suhu target $T^*$: $t = \frac{1}{k}\ln\!\left(\frac{T_0 - T_{\text{env}}}{T^* - T_{\text{env}}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sup panas $95^\circ\text{C}$ di ruang $25^\circ\text{C}$ turun menjadi $60^\circ\text{C}$ dalam $10$ menit. Selisihnya turun dari $70$ ke $35$ (tepat separuh!), sehingga $k = \frac{\ln 2}{10} \approx 0{,}0693\text{ menit}^{-1}$. Kapan suhunya menjadi $42{,}5^\circ\text{C}$ (selisih $17{,}5 = 70/4$)? (jawab: tepat $20$ menit!). Latihan: jika suhu turun dari $80^\circ\text{C}$ ke $60^\circ\text{C}$ dalam $5$ menit di ruang $20^\circ\text{C}$, hitung nilai $k$! (jawab: $k = \frac{1}{5}\ln(60/40) = \frac{\ln 1{,}5}{5} \approx 0{,}0811\text{ menit}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Estimasi dengan banyak titik data berderau dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode penyelesaian soal cerita forensik dan pendinginan industri.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rasio mentah $\ln(T_0 / T_1)$ alih-alih rasio selisih terhadap lingkungan $\ln((T_0 - T_{\text{env}})/(T_1 - T_{\text{env}}))$.</p>
  </details>

  <details>
  <summary><h3>C. Aplikasi waktu pendinginan dan taksiran waktu kematian (forensik)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan Hukum Pendinginan Newton secara mundur untuk menaksir kapan suatu sistem meninggalkan suhu awalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Hukum Pendinginan Newton secara mundur untuk menaksir kapan suatu sistem meninggalkan suhu awalnya.</p>
  <h4>Poin bahasan</h4><p>Jika suhu awal yang diketahui adalah suhu tubuh normal ($37^\circ\text{C}$) dan suhu lingkungan konstan diketahui, dua pengukuran suhu berjarak $\Delta t$ cukup untuk menaksir waktu kejadian; Selisih kedua pengukuran menentukan konstanta $k$ tanpa harus mengetahui saat awal $t = 0$; Setelah $k$ diketahui, selang waktu mundur ke $T_0$ dihitung memakai rumus waktu target; Dalam praktik nyata, hasil ini selalu merupakan taksiran kasar karena suhu ruang dapat berubah dan kondisi pakaian/aliran udara berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus waktu mundur: $\Delta t_{\text{lampau}} = \frac{1}{k}\ln\!\left(\frac{T_{\text{awal}} - T_{\text{env}}}{T_1 - T_{\text{env}}}\right)$ (Braun, 1993, Bab 1.3; Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $k$ dari pasangan $(t_1, T_1)$ dan $(t_2, T_2)$; (2) hitung jarak waktu mundur dari $T_1$ ke $T_{\text{awal}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ruang bersuhu tetap $20^\circ\text{C}$. Pengukuran pertama pukul $22{:}00$ menunjukkan $30^\circ\text{C}$ (selisih $10$), pukul $23{:}00$ menunjukkan $25^\circ\text{C}$ (selisih $5$). Maka $k = \ln 2\text{ jam}^{-1}$. Menelusuri mundur ke $T_{\text{awal}} = 37^\circ\text{C}$ (selisih $17$) memberi $\frac{\ln(17/10)}{\ln 2} \approx 0{,}766$ jam ($pprox 46$ menit sebelum $22{:}00$, sekitar pukul $21{:}14$). Latihan: mengapa dua pengukuran pada suhu yang sama persis dengan $T_{\text{env}}$ gagal dipakai? (jawab: karena selisihnya nol sehingga informasi waktu awal telah hilang seluruhnya).</p>
  <h4>Batas Cakupan</h4><p>Contoh forensik ini bersifat ilustratif matematis; penentuan waktu kematian medis asli mengikuti protokol kedokteran forensik.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan sifat <em>swaserupa</em> eksponensial untuk melacak waktu mundur maupun maju.</p>
  <h4>Kesalahan umum</h4><p>Menganggap taksiran mundur akurat jika suhu ruangan ternyata baru saja berubah tajam sebelumnya.</p>
  </details>

  <details>
  <summary><h3>D. Peluruhan kadar polutan atau obat menuju kadar latar aman</h3></summary>

  <p><strong>Catatan:</strong> Memperluas konsep nilai latar dari suhu ke konsentrasi zat kimia dalam air, udara, atau ruang tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas konsep nilai latar dari suhu ke konsentrasi zat kimia dalam air, udara, atau ruang tertutup.</p>
  <h4>Poin bahasan</h4><p>Jika air tercemar terus-menerus diganti air masuk berkadar latar $C_{\text{in}} \gt 0$, konsentrasi dalam tangki meluruh menuju $C_{\text{in}}$, bukan nol; Rumusnya identik dengan pendinginan Newton: $C(t) = C_{\text{in}} + (C_0 - C_{\text{in}}) e^{-kt}$, dengan $k = Q/V$ (debit aliran dibagi volume); Jika $C_0 \gt C_{\text{in}}$, kadar berkurang (pembersihan); jika $C_0 \lt C_{\text{in}}$, kadar meningkat (pencemaran); Waktu tinggal rata-rata air di tangki adalah $\tau = V/Q = 1/k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model tangki pencampuran sempurna (<em>CSTR</em>): $C(t) = C_{\text{in}} + (C_0 - C_{\text{in}})e^{-(Q/V)t}$ (Braun, 1993, Bab 1.3; Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah kadar turun di bawah ambang aman $C_{\text{aman}} \gt C_{\text{in}}$: $t = \frac{V}{Q}\ln\!\left(\frac{C_0 - C_{\text{in}}}{C_{\text{aman}} - C_{\text{in}}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kolam $V = 100\text{ m}^3$ berkadar awal $C_0 = 50\text{ mg/L}$ dialiri air bersih berkadar latar $C_{\text{in}} = 10\text{ mg/L}$ dengan debit $Q = 20\text{ m}^3/\text{jam}$ ($k = 0{,}2\text{ jam}^{-1}$). Setelah $5$ jam, $C(5) = 10 + 40 e^{-1} \approx 24{,}72\text{ mg/L}$. Latihan: mungkinkah kadar dalam kolam turun di bawah $10\text{ mg/L}$ dengan metode ini? (jawab: tidak mungkin, karena nilai latar air masuk adalah $10\text{ mg/L}$).</p>
  <h4>Batas Cakupan</h4><p>Reaksi kimia orde lanjut atau pencampuran tidak sempurna dibahas di cabang Kimia dan Ilmu Lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi aliran masuk–keluar untuk sistem dua kompartemen pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $C(t) = C_0 e^{-(Q/V)t}$ saat air masuk ternyata masih mengandung kadar latar $C_{\text{in}} \gt 0$.</p>
  </details>

  <details>
  <summary><h3>E. Batas validitas Hukum Pendinginan Newton dan efek radiasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kondisi saat asumsi pendinginan Newton mulai melenceng, terutama pada selisih suhu sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi saat asumsi pendinginan Newton mulai melenceng, terutama pada selisih suhu sangat besar.</p>
  <h4>Poin bahasan</h4><p>Hukum Newton berlaku baik untuk perbedaan suhu sedang yang didominasi konveksi; Pada benda sangat panas (ratusan hingga ribuan derajat), perpindahan panas didominasi <em>radiasi</em> yang sebanding $T^4 - T_{\text{env}}^4$ (Hukum Stefan–Boltzmann); Jika suhu ruang $T_{\text{env}}$ berfluktuasi mengikuti siklus siang–malam, parameter nilai latar tidak lagi konstan; Perubahan fasa (air mendidih atau membeku) menahan suhu tetap datar meskipun panas terus berpindah.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas konveksi linear vs radiasi Stefan–Boltzmann ($\propto T^4 - T_{\text{env}}^4$) dalam skala Kelvin (Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal diagnostik: pada plot $\ln|T(t) - T_{\text{env}}|$ terhadap $t$, kemiringan yang melengkung tajam di awal menandakan efek radiasi atau kehilangan panas tidak linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memodelkan pendinginan baja cair $1\,500^\circ\text{C}$ dengan model eksponensial linear akan meleset jauh di menit-menit awal karena energi radiasi sangat besar. Latihan: mengapa kopi yang sudah dekat suhu ruang tetap sesuai dengan model Newton? (jawab: karena selisih suhu kecil membuat suku linear dominan).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan perpindahan kalor radiasi dan konduksi spasial dibahas di Bidang 02 Teknik Mesin dan Bidang 03 Fisika.</p>
  <h4>Keterkaitan</h4><p>Menutup bab peluruhan bergeser dengan kewaspadaan ilmiah mengenai batas model.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan skala Celsius atau Fahrenheit langsung pada hukum radiasi Stefan–Boltzmann (padahal wajib memakai Kelvin!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Membaca Tabel Laju, Grafik Semi-Log, dan Tren Nilai</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih keterampilan praktis membaca tabel pengamatan berkala dan menguji secara visual menggunakan skala semi-logaritmik maupun log-log apakah data mengikuti pertumbuhan eksponensial, linear, atau pangkat.</p>

  <details>
  <summary><h3>A. Uji tabel cepat: beda pertama konstan vs rasio konstan</h3></summary>

  <p><strong>Catatan:</strong> Mengenali pola linear atau eksponensial langsung dari tabel pasangan $(t, y)$ berjarak waktu seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola linear atau eksponensial langsung dari tabel pasangan $(t, y)$ berjarak waktu seragam.</p>
  <h4>Poin bahasan</h4><p>Jika selang waktu $\Delta t$ antar baris tabel sama besar, hitung kolom selisih $\Delta y_i = y_{i+1} - y_i$ dan kolom rasio $q_i = y_{i+1} / y_i$; Jika kolom $\Delta y_i$ hampir konstan, data mengikuti model linear $y = y_0 + mt$; Jika kolom $q_i$ hampir konstan, data mengikuti model eksponensial $y = y_0 e^{rt}$ (dengan $r = \frac{\ln q}{\Delta t}$); Jika $\Delta y_i$ naik lalu mulai turun, periksa kemungkinan kurva-S logistik (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji beda pertama $\Delta y_i = y_{i+1} - y_i$ dan uji rasio $q_i = y_{i+1}/y_i$ pada grid seragam $\Delta t$ (Giordano, Fox, & Horton, 2014, Bab 1.2 & Bab 3.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi laju kontinu cepat dari rasio rata-rata $\bar{q}$: $\hat{r} = \frac{\ln \bar{q}}{\Delta t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $t = 0, 2, 4, 6$ dan $y = 50, 75, 112{,}5, 168{,}75$: beda pertamanya $25; 37{,}5; 56{,}25$ (naik), sedangkan rasionya $1{,}5; 1{,}5; 1{,}5$ (konstan!). Jadi data pasti eksponensial dengan $r = \frac{\ln 1{,}5}{2} \approx 0{,}2027$. Latihan: jika rasio tiga baris berurutan bernilai $1{,}8; 1{,}5; 1{,}2$, apakah model eksponensial masih tepat? (jawab: tidak, laju relatif sedang melambat sehingga mengarah ke model berbatas/logistik).</p>
  <h4>Batas Cakupan</h4><p>Uji ini mengharuskan jarak waktu $\Delta t$ antar baris seragam; untuk data tak seragam gunakan Bab 9B.</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah awal paling praktis sebelum melakukan regresi formal di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio $y_{i+1}/y_i$ pada tabel yang jarak waktunya melompat tidak seragam (misal $t = 0, 1, 5, 6$).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung laju perubahan rata-rata pada tabel berjarak waktu tak seragam</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan rumus beda dan laju relatif ketika pencatatan waktu pengamatan dilakukan tidak berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan rumus beda dan laju relatif ketika pencatatan waktu pengamatan dilakukan tidak berkala.</p>
  <h4>Poin bahasan</h4><p>Bila pencatatan tidak teratur (misal hari ke-0, ke-3, ke-4, ke-10), gunakan kemiringan antar dua titik $\frac{y_{i+1}-y_i}{t_{i+1}-t_i}$; Untuk menguji sifat eksponensial, hitung laju kontinu segmen $r_i = \frac{\ln(y_{i+1}/y_i)}{t_{i+1}-t_i}$ di tiap interval; Jika nilai $r_i$ antar-interval hampir konstan meski $\Delta t_i$ berbeda-beda, data tersebut eksponensial; Cara ini jauh lebih akurat daripada sekadar membandingkan selisih mentah tanpa membagi $\Delta t_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kontinu per segmen: $r_i = \frac{\ln y_{i+1} - \ln y_i}{t_{i+1} - t_i}$ untuk $t_{i+1} \gt t_i$ dan $y_i, y_{i+1} \gt 0$ (Giordano, Fox, & Horton, 2014, Bab 3.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi ke rasio per 1 satuan waktu setara: $q_{\text{1 unit}} = e^{r_i}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengamatan $(t=0, y=100)$, $(t=2, y=144)$, $(t=5, y=248{,}83)$. Interval 1: $r_1 = \frac{\ln(1{,}44)}{2} \approx 0{,}1823$. Interval 2: $r_2 = \frac{\ln(248{,}83/144)}{3} = \frac{\ln(1{,}728)}{3} \approx 0{,}1823$. Keduanya tepat sama! Latihan: berapa faktor pertumbuhan per $1$ satuan waktu pada contoh tersebut? (jawab: $e^{0{,}1823} = 1{,}20$, yakni naik $20\%$ per satuan waktu).</p>
  <h4>Batas Cakupan</h4><p>Interpolasi polinomial atau spline untuk mengisi baris kosong berada pada cabang Analisis Numerik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterampilan membaca data nyata di Bab 10 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi $\ln(y_{i+1}/y_i)$ dengan $(t_{i+1} - t_i)$ pada tabel dengan jeda pencatatan bervariasi.</p>
  </details>

  <details>
  <summary><h3>C. Transformasi grafik semi-log (ln y terhadap t)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah kurva eksponensial menjadi garis lurus pada sumbu semi-logaritmik agar parameter $(y_0, r)$ terbaca langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah kurva eksponensial menjadi garis lurus pada sumbu semi-logaritmik agar parameter $(y_0, r)$ terbaca langsung.</p>
  <h4>Poin bahasan</h4><p>Mengambil logaritma natural kedua ruas pada $y = y_0 e^{rt}$ menghasilkan persamaan garis lurus $\ln y = \ln y_0 + r\,t$; Sumbu horizontal tetap waktu $t$ biasa, sedangkan sumbu vertikal berupa $\ln y$ (atau skala logaritmik); Gradien garis lurusnya tepat merupakan laju kontinu $r$ (atau $-k$ jika turun); Intersep vertikalnya adalah $\ln y_0$, sehingga $y_0 = e^{\text{intersep}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi semi-log: $Y = a + b t$ dengan $Y = \ln y$, $a = \ln y_0$, dan $b = r$ (Edelstein-Keshet, 2005, Bab 1.1; Giordano, Fox, & Horton, 2014, Bab 3.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila memakai log basis 10 ($\log_{10} y = \log_{10} y_0 + m\,t$), hubungan ke laju kontinu adalah $r = m \ln 10 \approx 2{,}3026\,m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada grafik $\ln y$ terhadap $t$, titik $(0, 2{,}30)$ dan $(5, 4{,}80)$ membentuk garis lurus. Gradiennya $r = (4{,}80 - 2{,}30)/5 = 0{,}50$ dan $y_0 = e^{2{,}30} \approx 9{,}97 \approx 10$. Latihan: apa makna jika plot semi-log justru melengkung <em>ke bawah</em> seiring bertambahnya $t$? (jawab: laju pertumbuhan relatif melambat, tidak lagi eksponensial murni).</p>
  <h4>Batas Cakupan</h4><p>Transformasi ini hanya berlaku bila seluruh nilai $y \gt 0$; data bernilai nol atau negatif tidak dapat dilogaritmakan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama penaksiran parameter dengan regresi linear pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membaca gradien garis lurus pada plot $\log_{10} y$ langsung sebagai nilai $r$ tanpa mengalikannya dengan $\ln 10 \approx 2{,}3026$.</p>
  </details>

  <details>
  <summary><h3>D. Membedakan grafik semi-log (eksponensial) dari grafik log-log (hukum pangkat)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah salah identifikasi antara pola eksponensial $y = c e^{rt}$ dan pola hukum pangkat $y = c t^p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah salah identifikasi antara pola eksponensial $y = c e^{rt}$ dan pola hukum pangkat $y = c t^p$.</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan eksponensial menjadi garis lurus pada grafik <em>semi-log</em> ($\ln y$ vs $t$); Hukum pangkat $y = c t^p$ menjadi garis lurus pada grafik <em>log-log</em> ($\ln y$ vs $\ln t$); Keduanya sering tampak sangat mirip pada grafik biasa (linear–linear) di rentang sempit; Menguji kedua jenis grafik secara berdampingan memastikan bentuk model tidak keliru.</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi hukum pangkat: $\ln y = \ln c + p \ln t$ (plot log-log) vs linearisasi eksponensial: $\ln y = \ln y_0 + r t$ (plot semi-log) (Giordano, Fox, & Horton, 2014, Bab 3.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi visual: lurus di semi-log $\implies$ eksponensial; lurus di log-log $\implies$ pangkat; lurus di linear–linear $\implies$ linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hubungan massa dan panjang organisme sering mengikuti hukum pangkat $M = c L^3$ (lurus di grafik $\ln M$ vs $\ln L$ dengan gradien $3$), bukan eksponensial. Sebaliknya, peluruhan radioaktif lurus di grafik $\ln N$ vs $t$. Latihan: bila grafik $\ln y$ vs $t$ melengkung cekung ke bawah sedangkan $\ln y$ vs $\ln t$ berupa garis lurus dengan gradien $2$, fungsi apa yang cocok? (jawab: hukum pangkat kuadratik $y = c t^2$).</p>
  <h4>Batas Cakupan</h4><p>Identifikasi model melalui uji residual kuadrat terkecil diulas singkat pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah spesifikasi model yang sering menjadi kesalahan fatal pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua kurva yang tampak menanjak tajam di grafik biasa pasti merupakan fungsi eksponensial.</p>
  </details>

  <details>
  <summary><h3>E. Membaca grafik perubahan laju (y' terhadap y) dari data tabel</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan plot fase empiris dengan memetakan taksiran laju terhadap ukuran populasi saat itu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan plot fase empiris dengan memetakan taksiran laju terhadap ukuran populasi saat itu.</p>
  <h4>Poin bahasan</h4><p>Untuk mengenali hukum pertumbuhan dari data, hitung taksiran laju titik tengah $v_i = \Delta y_i / \Delta t_i$ dan pasangkan dengan ukuran rata-rata $\bar{y}_i = (y_i + y_{i+1})/2$; Plot $(v_i \text{ vs } \bar{y}_i)$: garis lurus melewati titik asal menandakan model eksponensial; Garis lurus miring ke bawah yang memotong sumbu horizontal di $K$ menandakan model terbatas (Bab 6B); Kurva parabola menghadap ke bawah dengan puncak di $K/2$ menandakan model logistik (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Plot fase empiris $(\bar{y}_i, v_i)$ dengan $\bar{y}_i = \frac{y_i+y_{i+1}}{2}$ dan $v_i = \frac{y_{i+1}-y_i}{t_{i+1}-t_i}$ (Edelstein-Keshet, 2005, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi bentuk: $v = r y$ (eksponensial), $v = k(K-y)$ (terbatas), $v = ry(1-y/K)$ (logistik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pada $\bar{y} = 100, 250, 400$ diperoleh laju $v = 16, 25, 16$, bentuk simetris dengan puncak di $\bar{y} = 250$ ini langsung menunjuk model logistik dengan $K \approx 500$ dan $r \approx 4 \times 25 / 500 = 0{,}20$! Latihan: pada grafik $v$ vs $\bar{y}$, bila $v$ selalu bernilai negatif dan makin mendekati nol saat $\bar{y}$ makin kecil, proses apakah yang sedang diamati? (jawab: peluruhan eksponensial menuju nol).</p>
  <h4>Batas Cakupan</h4><p>Pada data berderau besar, beda hingga memperbesar galat acak sehingga penghalusan data (<em>smoothing</em>) diperlukan di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan analisis langsung menuju Bab 10 (estimasi parameter) dan Bab 11 (kesalahan umum model laju).</p>
  <h4>Kesalahan umum</h4><p>Langsung menafsirkan plot $(v, \bar{y})$ yang sangat bergerigi akibat derau pengukuran sebagai osilasi biologis nyata.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Menaksir Parameter Model dari Data Observasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prosedur sistematis menaksir parameter model pertumbuhan dan peluruhan ($y_0, r, k, K$) dari data pengamatan nyata, mulai dari metode dua titik hingga linearisasi regresi dan pemeriksaan residual.</p>

  <details>
  <summary><h3>A. Estimasi dua titik untuk model eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Menghitung parameter $(y_0, r)$ atau $(y_0, k)$ secara eksak dari tepat dua pasangan data $(t_1, y_1)$ dan $(t_2, y_2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter $(y_0, r)$ atau $(y_0, k)$ secara eksak dari tepat dua pasangan data $(t_1, y_1)$ dan $(t_2, y_2)$.</p>
  <h4>Poin bahasan</h4><p>Jika kedua titik data dianggap bebas derau, sistem dua persamaan $y_1 = y_0 e^{r t_1}$ dan $y_2 = y_0 e^{r t_2}$ memiliki solusi tunggal; Membagi persamaan kedua dengan pertama meniadakan $y_0$: $y_2 / y_1 = e^{r(t_2 - t_1)}$; Diperoleh $r = \frac{\ln(y_2/y_1)}{t_2 - t_1}$, lalu $y_0 = y_1 e^{-r t_1}$; Kelemahan metode dua titik adalah sangat peka terhadap galat ukur pada salah satu titik yang dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimator dua titik eksponensial: $\hat{r} = \frac{\ln(y_2/y_1)}{t_2 - t_1}$ dan $\hat{y}_0 = y_1 e^{-\hat{r} t_1}$ dengan $t_2 \neq t_1,\; y_1, y_2 \gt 0$ (Giordano, Fox, & Horton, 2014, Bab 3.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika salah satu titik adalah $t_1 = 0$, maka $\hat{y}_0 = y_1$ langsung tanpa substitusi balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengamatan $(t_1=2, y_1=120)$ dan $(t_2=5, y_2=240)$. Diperoleh $\hat{r} = \frac{\ln 2}{3} \approx 0{,}2310$ dan $\hat{y}_0 = 120 e^{-2(0{,}2310)} \approx 75{,}60$. Latihan: pada model yang sama, bila titik $(2, 120)$ keliru tercatat $(2, 132)$ (+10%), ke arah mana nilai $\hat{r}$ berubah? (jawab: $\hat{r}$ menjadi lebih <em>kecil</em>, karena rasio $240/132$ mengecil).</p>
  <h4>Batas Cakupan</h4><p>Metode kuadrat terkecil untuk banyak titik dibahas pada Bab 10B.</p>
  <h4>Keterkaitan</h4><p>Menjadi prosedur paling ringkas untuk soal cerita dengan dua pengukuran awal dan akhir.</p>
  <h4>Kesalahan umum</h4><p>Memilih dua titik yang terlalu berdekatan waktunya pada data berderau sehingga galat pembagian $(t_2 - t_1)$ membengkak.</p>
  </details>

  <details>
  <summary><h3>B. Estimasi banyak titik melalui linearisasi logaritmik dan kuadrat terkecil</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan seluruh titik pengamatan sekaligus agar derau acak saling meredam saat menaksir $(y_0, r)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan seluruh titik pengamatan sekaligus agar derau acak saling meredam saat menaksir $(y_0, r)$.</p>
  <h4>Poin bahasan</h4><p>Ubah setiap nilai pengamatan menjadi $Y_i = \ln y_i$ untuk memperoleh pasangan $(t_i, Y_i)$; Cari garis lurus terbaik $\hat{Y} = a + b\,t$ menggunakan rumus regresi linear kuadrat terkecil; Kembalikan parameter ke skala asli: $\hat{r} = b$ dan $\hat{y}_0 = e^a$; Penggunaan seluruh titik menghasilkan taksiran jauh lebih stabil dibanding memilih dua titik secara manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Regresi linear pada skala semi-log: $b = \frac{\sum (t_i - \bar{t})(Y_i - \bar{Y})}{\sum (t_i - \bar{t})^2}$, $a = \bar{Y} - b\bar{t}$ dengan $Y_i = \ln y_i$ (Giordano, Fox, & Horton, 2014, Bab 3.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi balik: $\hat{y}_0 = e^a$ dan $\hat{r} = b$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari empat titik data $(0, 10), (1, 16{,}5), (2, 27{,}2), (3, 44{,}8)$ diperoleh $Y = \ln y \approx 2{,}303; 2{,}803; 3{,}303; 3{,}802$. Garis lurus memiliki $a \approx 2{,}303$ dan $b \approx 0{,}500$, sehingga $\hat{y}_0 \approx 10$ dan $\hat{r} \approx 0{,}50$. Latihan: apa kelemahan linearisasi logaritmik bila derau pengukuran berskala <em>aditif</em> konstan di nilai $y$ kecil? (jawab: mengambil $\ln$ memperbesar bobot relatif galat pada nilai $y$ yang kecil).</p>
  <h4>Batas Cakupan</h4><p>Regresi nonlinear langsung tanpa transformasi logaritmik dipelajari di cabang Statistika dan Analisis Numerik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan grafik semi-log Bab 9C dengan prosedur numerik formal.</p>
  <h4>Kesalahan umum</h4><p>Menghitung koefisien korelasi $R^2$ tinggi pada skala log lalu menganggap model pasti sempurna tanpa memeriksa pola residual.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir daya dukung K dan laju intrinsik r pada model logistik</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan dua cara praktis menaksir parameter $(r, K)$ model logistik dari deret waktu observasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan dua cara praktis menaksir parameter $(r, K)$ model logistik dari deret waktu observasi.</p>
  <h4>Poin bahasan</h4><p>Cara 1 (regresi laju relatif): hitung $g_i = \frac{\Delta y_i}{\bar{y}_i \Delta t_i}$ dan regresi terhadap $\bar{y}_i$: garis $g = r - \frac{r}{K}y$ langsung memberi $r$ (intersep) dan $K = -\text{intersep}/\text{gradien}$; Cara 2 (tiga titik berjarak seragam): jika $y_0, y_1, y_2$ diamati pada $t = 0, \Delta t, 2\Delta t$, terdapat rumus aljabar tertutup untuk menaksir $K$!; Rumus tiga titik: $K = \frac{y_1(y_0 y_1 + y_1 y_2 - 2 y_0 y_2)}{y_1^2 - y_0 y_2}$ (sah bila $y_1^2 \gt y_0 y_2$ dan penyebut positif); Jika daya dukung $K$ sudah diketahui dari informasi fisik/pasar, estimasi $r$ cukup memakai linearisasi $\ln\!\left(\frac{K - y}{y}\right) = \ln A - r\,t$.</p>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi logit ketika $K$ diketahui: $\ln\!\left(\frac{K - y(t)}{y(t)}\right) = \ln A - r\,t$ (Braun, 1993, Bab 1.5; Murray, 2002, Bab 1.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat validitas logaritma logit: seluruh data yang dilineariskan harus memenuhi $0 \lt y(t) \lt K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $K = 1\,000$, data $(t=0, y=100)$ dan $(t=2, y=232)$ memberi $\ln((1000-100)/100) = \ln 9 \approx 2{,}197$ dan $\ln((1000-232)/232) = \ln(3{,}310) \approx 1{,}197$. Gradiennya $-r = (1{,}197 - 2{,}197)/2 = -0{,}50$, sehingga $r = 0{,}50$! Latihan: mengapa data yang sudah sangat dekat ke $K$ kurang stabil dipakai pada linearisasi logit? (jawab: karena selisih $K - y$ menjadi sangat kecil dan rentan terdominasi derau ukur).</p>
  <h4>Batas Cakupan</h4><p>Estimasi simultan $(K, r, y_0)$ menggunakan <em>nonlinear least squares</em> (mis. Levenberg–Marquardt) menjadi cakupan Statistika / Komputasi Numerik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali sifat linear laju relatif logistik yang diturunkan di Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $y \ge K$ ke dalam $\ln((K-y)/y)$ yang menyebabkan argumen logaritma nol atau negatif.</p>
  </details>

  <details>
  <summary><h3>D. Pemeriksaan residual untuk menguji kecocokan model</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan selisih prediksi terhadap observasi ($e_i = y_i - \hat{y}_i$) untuk mendeteksi apakah bentuk model sudah tepat atau masih bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan selisih prediksi terhadap observasi ($e_i = y_i - \hat{y}_i$) untuk mendeteksi apakah bentuk model sudah tepat atau masih bias.</p>
  <h4>Poin bahasan</h4><p>Residual didefinisikan sebagai $e_i = y_i - \hat{y}_i$ (data aktual dikurangi hasil model); Jika model sudah tepat, grafik residual terhadap waktu tampak acak di sekitar garis nol tanpa pola lengkungan sistematis; Jika residual membentuk pola U terbalik (negatif–positif–negatif) atau pola U, maka bentuk fungsional model masih salah; Kesalahan relatif rata-rata (MAPE) atau RMSE dipakai untuk membandingkan dua model berbeda pada data yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Residual $e_i = y_i - \hat{y}_i$, jumlah kuadrat galat $\text{SSE} = \sum_{i=1}^n e_i^2$, dan $\text{RMSE} = \sqrt{\text{SSE}/n}$ (Giordano, Fox, & Horton, 2014, Bab 3.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria banding: model dengan residual acak dan RMSE lebih kecil umumnya lebih representatif (selama jumlah parameternya tidak berlebihan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencocokkan garis lurus ke data eksponensial menghasilkan residual yang positif di awal, negatif di tengah, lalu positif besar di akhir—pola U klasik yang membuktikan kelengkungan belum tertangkap! Latihan: bila dua model memiliki RMSE hampir sama ($12{,}1$ vs $12{,}0$), namun model kedua memakai $5$ parameter sementara model pertama hanya $2$, mana yang lebih disukai? (jawab: model pertama berdasarkan prinsip kesederhanaan/<em>parsimony</em>).</p>
  <h4>Batas Cakupan</h4><p>Kriteria informasi formal seperti AIC dan BIC dibahas di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat validasi objektif bagi pemilihan model di Bab 11 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan prediksi pada satu titik terakhir sambil mengabaikan penyimpangan sistematis di bagian tengah data.</p>
  </details>

  <details>
  <summary><h3>E. Bahaya ekstrapolasi jauh di luar rentang data observasi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa ketepatan tinggi di dalam rentang data (<em>interpolasi</em>) tidak menjamin akurasi prediksi jauh ke depan (<em>ekstrapolasi</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa ketepatan tinggi di dalam rentang data (<em>interpolasi</em>) tidak menjamin akurasi prediksi jauh ke depan (<em>ekstrapolasi</em>).</p>
  <h4>Poin bahasan</h4><p>Di dalam selang pengamatan $[t_{\min}, t_{\max}]$, model eksponensial dan logistik dapat terlihat sama-sama akurat; Namun jauh di luar $t_{\max}$, prediksi kedua model tersebut bercabang secara drastis; Selain itu, parameter lingkungan ($r, k, K$) bisa berubah karena faktor baru yang belum ada selama masa pengamatan; Ekstrapolasi yang bertanggung jawab selalu menyertakan rentang ketidakpastian atau skenario optimis–pesimis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembedaan domain interpolasi $t \in [t_{\min}, t_{\max}]$ vs ekstrapolasi $t \gt t_{\max}$ (Giordano, Fox, & Horton, 2014, Bab 2.1 & Bab 3.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji skenario sensitivitas: hitung keluaran pada $(\hat{r} - \delta, \hat{r}, \hat{r} + \delta)$ untuk melihat pelebaran pita prediksi terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selama 10 hari pertama suatu wabah, kurva eksponensial dan logistik tampak identik; namun pada hari ke-60, eksponensial memprediksi jutaan kasus sementara logistik sudah melandai dekat $K$. Latihan: mengapa proyeksi $50$ tahun dari data $2$ tahun sangat berisiko? (jawab: galat kecil parameter membesar eksponensial dan struktur lingkungan bisa berubah).</p>
  <h4>Batas Cakupan</h4><p>Selang prediksi probabilistik formal dipelajari di cabang Statistika (Regresi).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan prinsip kehati-hatian sebelum masuk ke Bab 11 dan perencanaan kapasitas Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan prediksi satu angka tunggal untuk $30$ tahun ke depan dari $3$ titik data tanpa catatan asumsi maupun rentang galat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum dan Jebakan Pemodelan Laju</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengompilasi kesalahan konseptual, aljabar, dan interpretatif yang paling sering muncul dalam pemodelan pertumbuhan, peluruhan, dan laju perubahan beserta cara cepat mendeteksi dan memperbaikinya.</p>

  <details>
  <summary><h3>A. Salah menyamakan laju kontinu dengan persentase diskrit</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi dampak pencampuran $e^{rt}$ dan $(1+g)^t$ serta cara memperbaikinya seketika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dampak pencampuran $e^{rt}$ dan $(1+g)^t$ serta cara memperbaikinya seketika.</p>
  <h4>Poin bahasan</h4><p>Kesalahan paling umum: membaca kalimat "tumbuh $10\%$ per tahun" lalu langsung menulis $y_0 e^{0{,}10 t}$ tanpa konversi; Padahal $y_0 e^{0{,}10 t}$ memberikan kenaikan aktual $e^{0{,}10} - 1 \approx 10{,}52\%$ pada akhir tahun pertama; Perbedaannya tampak kecil di tahun pertama, tetapi menumpuk menjadi besar setelah puluhan tahun; Tanyakan selalu apakah angka persen tersebut merupakan laju sesaat kontinu ($r$) atau kenaikan efektif per periode ($g$).</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi konversi: $g = e^r - 1$ dan $r = \ln(1 + g)$ (Edelstein-Keshet, 2005, Bab 1.2; Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh penyimpangan pada $g = 10\%$ selama $20$ tahun: $(1{,}10)^{20} \approx 6{,}727$ vs $e^{0{,}10 \times 20} = e^2 \approx 7{,}389$ (meleset hampir $+9{,}8\%$!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sebuah populasi bakteria meningkat tepat $50\%$ setiap jam, konstanta kontinu yang benar adalah $r = \ln(1{,}5) \approx 0{,}4055\text{ jam}^{-1}$, bukan $0{,}50$. Latihan: pada $t = 4$ jam, berapa besar rasio salah antara $e^{0{,}5 \times 4}$ dan $(1{,}5)^4$? (jawab: $e^2 \approx 7{,}389$ vs $5{,}0625$, salah lebih dari $45\%$!).</p>
  <h4>Batas Cakupan</h4><p>Topik suku bunga nominal majemuk $m$ kali per tahun berada di Matematika Keuangan Buku 03.</p>
  <h4>Keterkaitan</h4><p>Merangkum kembali peringatan Bab 2B dan Bab 3D dalam satu daftar periksa kesalahan.</p>
  <h4>Kesalahan umum</h4><p>Langsung menempelkan angka persentase per periode ke dalam eksponen $e^{rt}$ tanpa mengambil $\ln(1+g)$.</p>
  </details>

  <details>
  <summary><h3>B. Jebakan pembagian nol dan salah tanda pada logaritma</h3></summary>

  <p><strong>Catatan:</strong> Mencegah kesalahan aljabar saat menyelesaikan waktu $t$ atau konstanta laju $(r, k)$ menggunakan logaritma natural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan aljabar saat menyelesaikan waktu $t$ atau konstanta laju $(r, k)$ menggunakan logaritma natural.</p>
  <h4>Poin bahasan</h4><p>Argumen logaritma natural $\ln(x)$ wajib positif ketat ($x \gt 0$); Kesalahan tanda sering terjadi pada peluruhan: menukar $\ln(y_0/y)$ dengan $\ln(y/y_0)$ menghasilkan nilai waktu $t$ atau konstanta $k$ bertanda negatif; Aturan ingat cepat: waktu $t \ge 0$ dan konstanta $(r, k) \gt 0$; jika keluar angka negatif, periksa apakah pecahan di dalam $\ln$ terbalik; Juga pastikan tidak mengacaukan $\ln(y/y_0)$ dengan $\ln(y)/\ln(y_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas logaritma: $\ln(a/b) = -\ln(b/a) = \ln a - \ln b \neq \frac{\ln a}{\ln b}$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada peluruhan $y = y_0 e^{-kt}$: $k = \frac{1}{t}\ln\!\left(\frac{y_0}{y}\right) \gt 0$ karena $y_0 \gt y$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat mencari waktu agar $100$ meluruh ke $25$ dengan $k = 0{,}2$, rumus benar memberi $t = \frac{1}{0{,}2}\ln(100/25) = 5\ln 4 \approx 6{,}93$. Jika pecahan terbalik menjadi $\ln(25/100)$, hasilnya $-6{,}93$ (tanda bahaya!). Latihan: apakah $\ln(80/20)$ sama dengan $\ln 80 / \ln 20$? (jawab: tidak; $\ln 4 \approx 1{,}386$, sedangkan $\ln 80 / \ln 20 \approx 4{,}382 / 2{,}996 \approx 1{,}463$).</p>
  <h4>Batas Cakupan</h4><p>Sifat-sifat dasar fungsi logaritma dibahas lebih awal pada cabang Aljabar.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketelitian aljabar pada Bab 4, Bab 8, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menekan tombol <code>log</code> (basis 10) di kalkulator saat rumus menuntut <code>ln</code> (basis $e$).</p>
  </details>

  <details>
  <summary><h3>C. Salah mengira laju rata-rata dua periode sama dengan rata-rata aritmetika laju</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa rata-rata laju pertumbuhan beruntun harus dihitung secara <em>geometris</em> (atau penjumlahan pada laju kontinu), bukan rata-rata biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa rata-rata laju pertumbuhan beruntun harus dihitung secara <em>geometris</em> (atau penjumlahan pada laju kontinu), bukan rata-rata biasa.</p>
  <h4>Poin bahasan</h4><p>Jika besaran naik $+100\%$ di periode pertama lalu turun $-50\%$ di periode kedua, rata-rata aritmetika $+25\%$ menyesatkan; Nilai aktualnya adalah $y_0 \times 2 \times 0{,}5 = y_0$ (pertumbuhan bersih $0\%$!); Untuk faktor pertumbuhan diskrit, gunakan <em>rata-rata geometris</em>: $(1 + \bar{g}) = \sqrt[n]{\prod (1+g_i)}$; Untuk laju kontinu $r_i$ pada durasi yang sama, rata-rata aritmetika $\bar{r} = \frac{1}{n}\sum r_i$ **justru tepat**, karena $e^{r_1} e^{r_2} = e^{r_1 + r_2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>CAGR / rata-rata geometris diskrit: $\bar{g} = \left(\prod_{i=1}^n (1+g_i)\right)^{1/n} - 1$ vs rata-rata waktu kontinu $\bar{r} = \frac{\sum r_i \Delta t_i}{\sum \Delta t_i}$ (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Relasi keduanya: $\bar{r} = \ln(1 + \bar{g})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: populasi naik $+50\%$ ($1{,}5$) di tahun 1 dan turun $-20\%$ ($0{,}8$) di tahun 2. Faktor total $1{,}5 \times 0{,}8 = 1{,}20$, sehingga $\bar{g} = \sqrt{1{,}20} - 1 \approx 9{,}54\%$/tahun (bukan $(50-20)/2 = 15\%$!). Latihan: bila laju kontinu adalah $r_1 = 0{,}30$ selama 2 jam dan $r_2 = 0{,}10$ selama 4 jam, berapa laju kontinu rata-ratanya? (jawab: $(0{,}30 \times 2 + 0{,}10 \times 4)/6 = 1{,}0/6 \approx 0{,}1667\text{ jam}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan return tahunan portofolio dibahas di cabang Matematika Keuangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali efek asimetri persentase Bab 5C dengan rata-rata multi-periode.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika dari beberapa persentase naik–turun diskrit secara berurutan.</p>
  </details>

  <details>
  <summary><h3>D. Salah mengabaikan nilai latar dan daya dukung</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan dua kesalahan struktural terberat: memaksa $y \to 0$ pada pendinginan dan memaksa $y \to \infty$ pada pertumbuhan berbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingatkan dua kesalahan struktural terberat: memaksa $y \to 0$ pada pendinginan dan memaksa $y \to \infty$ pada pertumbuhan berbatas.</p>
  <h4>Poin bahasan</h4><p>Kesalahan tipe 1 (batas atas): memakai eksponensial murni pada populasi yang mendekati kapasitas $K$ menyebabkan prediksi melambung tidak masuk akal; Kesalahan tipe 2 (batas bawah): memakai peluruhan murni $y_0 e^{-kt}$ pada pendinginan benda di ruang bersuhu $T_{\text{env}} \gt 0$ menyebabkan prediksi menembus di bawah suhu ruang; Keduanya terjadi karena pemodel langsung menerapkan rumus pertama yang dihafal tanpa memeriksa batas asimtotik $t \to \infty$; Selalu tulis nilai $\lim_{t \to \infty} y(t)$ di awal sebelum memilih rumus.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji batas asimtotik wajib: $\lim_{t \to \infty} y(t) \in \{0,\; y_{\text{env}},\; K,\; +\infty\}$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3; Braun, 1993, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan cepat: menuju $+\infty \to y_0 e^{rt}$; menuju $0 \to y_0 e^{-kt}$; menuju $y_{\text{env}} \to y_{\text{env}} + (y_0 - y_{\text{env}})e^{-kt}$; menuju $K$ berbentuk S $\to$ logistik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memprediksi suhu logam $100^\circ\text{C}$ di ruang $30^\circ\text{C}$ memakai $100 e^{-0{,}1 t}$ pada $t = 30$ menit memberi $4{,}98^\circ\text{C}$—jauh di bawah suhu ruangan! Dengan model Newton $30 + 70 e^{-0{,}1 t}$ diperoleh nilai realistis $33{,}48^\circ\text{C}$. Latihan: jika suatu besaran tumbuh cepat lalu mulai melambat menuju plafon tetap, dua model mana yang layak diuji? (jawab: model pertumbuhan terbatas Bab 6B atau logistik Bab 7).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan sistem gabungan dua arah yang memiliki batas keseimbangan non-nol dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi sintesis pemeriksaan konseptual atas seluruh Bab 2, 3, 6, 7, dan 8.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghafal satu rumus $y = y_0 e^{kt}$ untuk setiap soal yang menyebut kata "laju".</p>
  </details>

  <details>
  <summary><h3>E. Salah menafsirkan korelasi kurva pertumbuhan dengan kausalitas</h3></summary>

  <p><strong>Catatan:</strong> Menekankan bahwa kecocokan angka sebuah model pada data deret waktu tidak membuktikan mekanisme penyebab di baliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan bahwa kecocokan angka sebuah model pada data deret waktu tidak membuktikan mekanisme penyebab di baliknya.</p>
  <h4>Poin bahasan</h4><p>Dua fenomena berbeda (misal penjualan es krim dan kasus tenggelam) sama-sama bisa tumbuh eksponensial di musim panas karena faktor pengganggu (<em>confounding</em>); Kecocokan matematis sebuah kurva hanya mendeskripsikan <em>pola perubahan</em>, bukan membuktikan sebab-akibat; Pemodelan terapan wajib mengaitkan parameter model dengan mekanisme ilmiah nyata (kelahiran, kematian, konveksi, difusi); Tanpa landasan mekanistik, model rentan gagal total ketika intervensi kebijakan mengubah kondisi sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembedaan model fenomenologis (sekadar cocok kurva) vs model mekanistik (berdasarkan hukum alam/laju masuk–keluar) (Murray, 2002, Bab 1.1; Giordano, Fox, & Horton, 2014, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kausalitas sederhana: periksa apakah mengubah parameter fisik sistem (misal menurunkan $T_{\text{env}}$) mengubah parameter model sesuai teori.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurva jumlah pengguna internet dan suhu rata-rata global mungkin menunjukkan tren naik bersama dalam satu dekade, tetapi mencocokkan model pertumbuhan satu sama lain tidak berarti internet memicu pemanasan secara langsung. Latihan: mengapa model hukum pendinginan Newton disebut model mekanistik? (jawab: karena parameter $k$ berasal dari hukum perpindahan kalor konveksi, bukan sekadar pencocokan kurva sembarang).</p>
  <h4>Batas Cakupan</h4><p>Metodologi inferensi kausal statistik berada pada cabang Statistika dan Epidemiologi.</p>
  <h4>Keterkaitan</h4><p>Melatih sikap ilmiah kritis sebelum menerapkan model ke studi kasus nyata di Bab 12–18.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim mekanisme biologis tertentu pasti benar semata-mata karena kurva logistik menghasilkan $R^2 = 0{,}99$ pada 5 titik data.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Studi Latihan Pertumbuhan Biologis dan Digital</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi kumpulan latihan terapan terstruktur untuk pertumbuhan eksponensial maupun logistik di bidang mikrobiologi, ekologi, dan adopsi pengguna digital.</p>

  <details>
  <summary><h3>A. Pertumbuhan koloni bakteri: fase lag, eksponensial, dan stasioner</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan fase eksponensial koloni bakteri dan menafsirkan batas berlakunya terhadap kurva pertumbuhan biologis lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan fase eksponensial koloni bakteri dan menafsirkan batas berlakunya terhadap kurva pertumbuhan biologis lengkap.</p>
  <h4>Poin bahasan</h4><p>Kurva pertumbuhan bakteri di laboratorium umumnya terdiri atas fase adaptasi (<em>lag</em>), fase eksponensial (<em>log</em>), fase stasioner, dan fase kematian; Model $N(t) = N_0 e^{rt}$ hanya berlaku akurat pada fase eksponensial ketika nutrisi masih melimpah; Waktu generasi bakteri ($T_d$) dihitung langsung dari dua pengukuran kerapatan sel pada fase log; Setelah nutrisi habis, laju melambat dan memasuki fase stasioner yang lebih tepat didekati oleh daya dukung $K$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kultur bakteri fase log: $N(t) = N_0 2^{t/g} = N_0 e^{(\ln 2 / g) t}$ dengan $g$ waktu generasi (Edelstein-Keshet, 2005, Bab 1.1; Murray, 2002, Bab 1.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Menghitung banyaknya generasi $n$ antara $N_1$ dan $N_2$: $n = \log_2(N_2/N_1) = \frac{\ln(N_2/N_1)}{\ln 2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kultur <em>E. coli</em> mulai dengan $N_0 = 10^3$ sel/mL dan waktu generasi $g = 20$ menit. Setelah $3$ jam ($180$ menit = $9$ generasi), jumlahnya mencapai $10^3 \times 2^9 = 512\,000$ sel/mL. Latihan: bila dalam $2$ jam populasi naik dari $5\,000$ menjadi $40\,000$ sel/mL, berapakah waktu generasinya? (jawab: $40000/5000 = 8 = 2^3$, sehingga $3$ generasi dalam $120$ menit $\implies g = 40$ menit).</p>
  <h4>Batas Cakupan</h4><p>Model kematian mikroba pasca-stasioner karena akumulasi toksin berada di luar lingkup model eksponensial sederhana.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus waktu-ganda Bab 4A langsung ke konteks mikrobiologi nyata.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik data dari fase <em>lag</em> (saat sel belum membelah) ke dalam perhitungan laju pertumbuhan fase <em>log</em>.</p>
  </details>

  <details>
  <summary><h3>B. Proyeksi pertumbuhan populasi alga dan batas oksigen terlarut</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan latihan pertumbuhan alga di danau dengan batas daya dukung $K$ menggunakan model logistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan latihan pertumbuhan alga di danau dengan batas daya dukung $K$ menggunakan model logistik.</p>
  <h4>Poin bahasan</h4><p>Alga di permukaan danau dapat berkembang biak sangat cepat saat nutrien berlebih (<em>eutrofikasi</em>); Kepadatan alga dibatasi oleh ketersediaan cahaya dan nutrien sehingga mengikuti model logistik menuju daya dukung $K$; Pertanyaan praktis biasanya berfokus pada kapan kepadatan alga melewati ambang peringatan kualitas air ($y_{\text{warn}} \lt K$); Solusi waktu dicari dengan membalik rumus eksplisit logistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus waktu balik logistik: $t = \frac{1}{r}\ln\!\left(A \cdot \frac{y^*}{K - y^*}\right)$ dengan $A = \frac{K - y_0}{y_0}$ (Braun, 1993, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat nilai ambang: $0 \lt y^* \lt K$; untuk $y^* = K/2$, rumus menyederhana menjadi $t = \frac{\ln A}{r}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kolam memiliki $K = 2\,000\text{ mg/L}$, kepadatan awal $y_0 = 50\text{ mg/L}$ ($A = 39$), dan $r = 0{,}4\text{ hari}^{-1}$. Ambang bahaya ditetapkan di $y^* = 1\,000\text{ mg/L}$ ($K/2$). Waktu mencapai ambang tersebut adalah $t = \frac{\ln 39}{0{,}4} \approx \frac{3{,}6636}{0{,}4} \approx 9{,}16$ hari. Latihan: kapan kepadatan mencapai $1\,600\text{ mg/L}$ ($80\%$ dari $K$)? (jawab: $t = \frac{1}{0{,}4}\ln(39 \times 4) = \frac{\ln 156}{0{,}4} \approx 12{,}62$ hari).</p>
  <h4>Batas Cakupan</h4><p>Interaksi alga dengan kadar oksigen terlarut secara simultan merupakan sistem dua variabel (Persamaan Diferensial).</p>
  <h4>Keterkaitan</h4><p>Memperkuat kemampuan inversi aljabar model logistik dari Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan rasio $\frac{y^*}{K-y^*}$ dengan $A$ ketika menghitung waktu mencapai target $y^*$.</p>
  </details>

  <details>
  <summary><h3>C. Pertumbuhan lalu lintas data atau pengguna aplikasi pada fase awal</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan soal pertumbuhan pengguna aktif platform digital menggunakan konversi faktor harian/bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal pertumbuhan pengguna aktif platform digital menggunakan konversi faktor harian/bulanan.</p>
  <h4>Poin bahasan</h4><p>Startup digital sering melacak pertumbuhan pengguna dengan metrik mingguan (<em>WoW</em>) atau bulanan (<em>MoM</em>); Jika pertumbuhan bulanan konstan sebesar $g = 15\%$, proyeksi tahunan (<em>compounded</em>) bukan $12 \times 15\% = 180\%$; Faktor pertumbuhan setahun penuhnya adalah $(1{,}15)^{12} \approx 5{,}350$ (kenaikan $+435\%$!); Uji batas pasar potensial wajib dilakukan agar proyeksi tidak melampaui jumlah penduduk berakses internet.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pertumbuhan majemuk tahunan dari laju bulanan $g_b$: $G_{\text{tahunan}} = (1 + g_b)^{12} - 1$ (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu mencapai target pengguna $U^*$: $n = \frac{\ln(U^* / U_0)}{\ln(1 + g_b)}$ bulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aplikasi memiliki $U_0 = 10\,000$ pengguna dan tumbuh $g_b = 20\%$/bulan. Untuk menembus $U^* = 100\,000$ pengguna dibutuhkan $n = \frac{\ln 10}{\ln 1{,}20} \approx \frac{2{,}3026}{0{,}1823} \approx 12{,}63$ bulan ($pprox 13$ bulan). Latihan: jika pasar potensial maksimum adalah $2$ juta pengguna, apakah pertumbuhan $20\%$/bulan dapat bertahan selama $3$ tahun? (jawab: tidak; $10\,000 \times 1{,}2^{36} \approx 7{,}09$ juta, jauh melampaui pasar potensial).</p>
  <h4>Batas Cakupan</h4><p>Metrik akuisisi pelanggan, <em>churn rate</em>, dan nilai seumur hidup (LTV) adalah bahasan bisnis/keuangan di luar matematika terapan dasar.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perbedaan aditif vs multiplikatif (Bab 1C & Bab 2B) dalam konteks modern.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pertumbuhan $20\%$/bulan selama $12$ bulan sebagai $+240\%$ alih-alih $(1{,}2)^{12} - 1 \approx +791{,}6\%$.</p>
  </details>

  <details>
  <summary><h3>D. Hukum Moore sebagai studi kasus pertumbuhan eksponensial teknologi</h3></summary>

  <p><strong>Catatan:</strong> Menelaah pernyataan historis Hukum Moore (pelipatan jumlah transistor tiap $\approx 2$ tahun) sebagai model eksponensial basis 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelaah pernyataan historis Hukum Moore (pelipatan jumlah transistor tiap $\approx 2$ tahun) sebagai model eksponensial basis 2.</p>
  <h4>Poin bahasan</h4><p>Hukum Moore mengamati secara empiris bahwa jumlah transistor pada cip komputer berlipat dua kira-kira setiap $2$ tahun ($T_d \approx 2$ tahun); Sebagai model matematis, ini ditulis $N(t) = N_0 \cdot 2^{t/2}$, setara dengan laju tahunan diskrit $g = 2^{1/2} - 1 \approx 41{,}4\%$/tahun; Laju kontinu ekuivalennya adalah $r = \frac{\ln 2}{2} \approx 0{,}3466\text{ tahun}^{-1}$; Contoh ini juga memperlihatkan batas fisik model: ukuran atom dan disipasi panas akhirnya memperlambat laju ekspansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Model basis-2 periodik: $N(t) = N_0 \cdot 2^{t / 2}$ dengan $T_d = 2$ tahun dan $r = \frac{\ln 2}{2} \approx 0{,}3466\text{ tahun}^{-1}$ (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelipatan pertumbuhan setelah $10$ tahun: $2^{10/2} = 2^5 = 32$ kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam $20$ tahun ($10$ kali penggandaan), kerapatan transistor teoretis meningkat $2^{10} = 1\,024$ kali lipat. Latihan: bila seorang analis memakai laju <em>triwulanan</em> untuk waktu-ganda $2$ tahun ($8$ triwulan), berapakah persentase pertumbuhan diskrit per triwulan? (jawab: $2^{1/8} - 1 \approx 0{,}0905 = 9{,}05\%$/triwulan).</p>
  <h4>Batas Cakupan</h4><p>Hukum Moore adalah pengamatan empiris industri, bukan hukum fisika tetap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan waktu-ganda Bab 4A dengan tren data historis nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kelipatan selama $20$ tahun adalah $10 \times 2 = 20$ kali lipat alih-alih $2^{10} = 1\,024$ kali lipat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan sintesis: memilih model dari tiga skenario pertumbuhan</h3></summary>

  <p><strong>Catatan:</strong> Melatih ketepatan memilih antara model linear, eksponensial, pertumbuhan terbatas, dan logistik dari deskripsi soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih ketepatan memilih antara model linear, eksponensial, pertumbuhan terbatas, dan logistik dari deskripsi soal cerita.</p>
  <h4>Poin bahasan</h4><p>Skenario 1: laju penambahan tetap $+50$ unit/bulan $\to$ model linear; Skenario 2: pertumbuhan $+6\%$/tahun tanpa kendala ruang disebut $\to$ eksponensial; Skenario 3: kecepatan belajar paling tinggi di hari pertama lalu melambat menuju batas $100\%$ $\to$ pertumbuhan terbatas; Skenario 4: penyebaran inovasi di komunitas tertutup, lambat di awal, memuncak di $50\%$ populasi, lalu jenuh $\to$ logistik.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta keputusan pemilihan model berdasarkan perilaku $y'(t)$ dan keberadaan batas atas $K$ (Giordano, Fox, & Horton, 2014, Bab 2.1; Edelstein-Keshet, 2005, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) apakah ada batas atas? (2) jika tidak, konstan $y'$ (linear) atau konstan $y'/y$ (eksponensial)? (3) jika ya, maksimum $y'$ di $t=0$ (terbatas) atau di $t \gt 0$ (logistik)?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: populasi ikan yang baru dilepas di danau besar awalnya tumbuh cepat lalu melambat di sekitar kapasitas $5\,000$ ekor setelah melewati $2\,500$ ekor $\to$ model logistik. Latihan: jika mesin pendingin memanaskan ruangan dari $10^\circ\text{C}$ menuju target termostat $24^\circ\text{C}$ dengan laju tercepat tepat saat selisih suhu terbesar di $t=0$, model mana yang paling cocok? (jawab: model pertumbuhan terbatas / pemanasan Newton).</p>
  <h4>Batas Cakupan</h4><p>Pengambilan keputusan model dari data tabel berderau dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup komprehensif blok latihan pertumbuhan sebelum memasuki latihan peluruhan di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung menuliskan rumus tanpa terlebih dahulu menentukan bentuk kurva dan batas asimtotiknya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Studi Latihan Peluruhan Radioaktif dan Farmakokinetika</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengolah soal terapan peluruhan eksponensial pada isotop radioaktif, eliminasi dosis obat di dalam darah, serta redaman intensitas cahaya melewati medium penyerap.</p>

  <details>
  <summary><h3>A. Peluruhan isotop radioaktif dan aktivitas peluruhan (Becquerel)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sisa massa dan laju peluruhan (aktivitas) sampel radioaktif dari waktu-paruh yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sisa massa dan laju peluruhan (aktivitas) sampel radioaktif dari waktu-paruh yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Aktivitas radioaktif $A(t) = k\,N(t)$ menyatakan banyaknya peluruhan inti per detik (satuan Becquerel, Bq); Karena $A(t)$ sebanding langsung dengan $N(t)$, aktivitas ikut meluruh dengan waktu-paruh yang sama persis: $A(t) = A_0 e^{-kt}$; Contoh isotop medis umum: Teknesium-99m ($T_{1/2} \approx 6$ jam) dan Iodin-131 ($T_{1/2} \approx 8$ hari); Perhitungan keselamatan penyimpanan limbah menguji kapan aktivitas turun di bawah ambang aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Aktivitas radioaktif $A(t) = -\frac{dN}{dt} = k N(t) = A_0 e^{-kt} = A_0 2^{-t/T_{1/2}}$ (Braun, 1993, Bab 1.3; Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu tunggu penyimpanan limbah hingga aktivitas aman $A_{\text{aman}}$: $t = T_{1/2}\,\log_2\!\left(\frac{A_0}{A_{\text{aman}}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sampel Tc-99m beraktivitas awal $800\text{ MBq}$ ($T_{1/2} = 6$ jam). Setelah $18$ jam ($3$ waktu-paruh), aktivitasnya tinggal $800 / 8 = 100\text{ MBq}$. Latihan: berapa jam waktu yang dibutuhkan agar aktivitasnya turun menjadi $50\text{ MBq}$? (jawab: $800/50 = 16 = 2^4$, sehingga $4 \times 6 = 24$ jam).</p>
  <h4>Batas Cakupan</h4><p>Aspek proteksi radiasi dan regulasi penanganan limbah nuklir mengikuti standar otoritas nuklir resmi di luar buku matematika ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi penanggalan Karbon-14 di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju aktivitas peluruhan tetap konstan seiring waktu padahal aktivitas ikut menyusut eksponensial.</p>
  </details>

  <details>
  <summary><h3>B. Eliminasi dosis tunggal obat dalam aliran darah</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan penurunan konsentrasi plasma obat setelah pemberian satu dosis awal menggunakan waktu-paruh biologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan penurunan konsentrasi plasma obat setelah pemberian satu dosis awal menggunakan waktu-paruh biologis.</p>
  <h4>Poin bahasan</h4><p>Pada farmakokinetika orde pertama, tubuh membuang fraksi tetap obat dari darah per satuan waktu; Setelah dosis awal menghasilkan konsentrasi puncak $C_0$, kadar obat meluruh mengikuti $C(t) = C_0 e^{-kt}$ dengan $k = \frac{\ln 2}{T_{1/2}}$; Jendela terapeutik terletak antara konsentrasi efektif minimum ($C_{\text{min}}$) dan batas toksik ($C_{\text{max}}$); Durasi kerja satu dosis dihitung sebagai waktu saat $C(t)$ turun tepat mencapai $C_{\text{min}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model satu kompartemen orde pertama: $C(t) = C_0 e^{-k_e t}$, durasi efektif $t_{\text{dur}} = \frac{1}{k_e}\ln\!\left(\frac{C_0}{C_{\text{min}}}\right)$ (Braun, 1993, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis klinis: setelah sekitar $5$ waktu-paruh, sisa obat di tubuh hanya $(1/2)^5 = 3{,}125\%$, sehingga obat dianggap hampir bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: obat berwaktu-paruh $T_{1/2} = 4$ jam memberi kadar awal $C_0 = 20\text{ mg/L}$, dan ambang efektif minimumnya $C_{\text{min}} = 5\text{ mg/L}$. Karena $5/20 = 1/4 = (1/2)^2$, obat tetap efektif selama tepat $2 \times 4 = 8$ jam. Latihan: jika dosis digandakan sehingga $C_0 = 40\text{ mg/L}$, bertambah berapa jam durasi efektifnya? (jawab: hanya bertambah <em>satu</em> waktu-paruh = $+4$ jam menjadi $12$ jam, <em>bukan</em> dua kali lipat menjadi $16$ jam!).</p>
  <h4>Batas Cakupan</h4><p>Model ini bersifat edukatif matematis; penentuan dosis obat sesungguhnya merupakan wewenang klinis dokter dan apoteker.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis pemberian dosis berulang pada Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menggandakan dosis awal obat akan menggandakan durasi kerja obat (padahal hanya menambah tepat $1 \times T_{1/2}$!).</p>
  </details>

  <details>
  <summary><h3>C. Dosis berulang berkala dan konsentrasi tunak (steady-state)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sisa akumulasi obat ketika dosis $D$ yang sama diberikan berulang kali setiap selang waktu $\Delta t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sisa akumulasi obat ketika dosis $D$ yang sama diberikan berulang kali setiap selang waktu $\Delta t$.</p>
  <h4>Poin bahasan</h4><p>Setiap kali dosis baru diberikan sebesar $\Delta C$, ia ditambahkan di atas sisa dosis sebelumnya yang belum habis meluruh; Misalkan faktor sisa per interval adalah $\alpha = e^{-k\Delta t} \in (0, 1)$. Setelah $n$ dosis, kadar tepat sesudah dosis ke-$n$ membentuk deret geometri: $\Delta C (1 + \alpha + \alpha^2 + \dots + \alpha^{n-1})$; Jumlah deret geometri tersebut adalah $\Delta C \frac{1 - \alpha^n}{1 - \alpha}$; Saat $n \to \infty$, kadar maksimum konvergen menuju <em>keadaan tunak</em> (<em>steady-state</em>): $C_{\text{maks},\infty} = \frac{\Delta C}{1 - \alpha}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Akumulasi deret geometri: $C_n^+ = \Delta C\,\frac{1 - \alpha^n}{1 - \alpha}$, batas tunak $C_{\infty}^+ = \frac{\Delta C}{1 - e^{-k\Delta t}}$ dan $C_{\infty}^- = \frac{\Delta C\,\alpha}{1 - \alpha}$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3; Edelstein-Keshet, 2005, Bab 1.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kasus khusus interval sama dengan waktu-paruh ($\Delta t = T_{1/2} \implies \alpha = 1/2$): kadar puncak tunak tepat $2\,\Delta C$ dan kadar lembah tunak tepat $\Delta C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: obat berwaktu-paruh $6$ jam diberikan tiap $6$ jam ($\alpha = 0{,}5$) dengan lonjakan $\Delta C = 10\text{ mg/L}$. Urutan puncak sesudah dosis: $10 \to 15 \to 17{,}5 \to 18{,}75 \to \dots \to 20\text{ mg/L}$! Latihan: berapakah kadar terendah (<em>trough</em>) tepat sebelum dosis berikutnya pada keadaan tunak tersebut? (jawab: $20 \times 0{,}5 = 10\text{ mg/L}$).</p>
  <h4>Batas Cakupan</h4><p>Konsep <em>loading dose</em> klinis di luar cakupan ilustratif matematis ini.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan perpaduan indah antara peluruhan eksponensial dan deret geometri.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tubuh akan terus menumpuk obat menuju tak hingga jika dosis rutin diminum terus-menerus.</p>
  </details>

  <details>
  <summary><h3>D. Hukum Beer–Lambert: redaman intensitas cahaya dalam medium</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan bentuk eksponensial peluruhan terhadap jarak tempuh (ketebalan) $x$, bukan terhadap waktu $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan bentuk eksponensial peluruhan terhadap jarak tempuh (ketebalan) $x$, bukan terhadap waktu $t$.</p>
  <h4>Poin bahasan</h4><p>Bentuk matematika peluruhan eksponensial juga berlaku ketika variabel bebasnya adalah jarak atau kedalaman $x$; Saat cahaya melewati air keruh atau kaca berwarna, setiap lapisan tipis menyerap fraksi tetap intensitas cahaya yang melewatinya; Rumusnya adalah Hukum Beer–Lambert: $I(x) = I_0 e^{-\mu x}$, dengan $\mu \gt 0$ koefisien atenuasi medium; Kedalaman paruh ($x_{1/2} = \ln 2 / \mu$) adalah ketebalan yang memangkas intensitas cahaya menjadi tepat separuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum Beer–Lambert: $I(x) = I_0 e^{-\mu x}$ dengan $I_0$ intensitas masuk dan $\mu$ bersatuan $\text{m}^{-1}$ (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fraksi transmisi $T = I(x)/I_0 = e^{-\mu x}$; absorbansi optik $A = -\log_{10}(I/I_0) = \frac{\mu x}{\ln 10}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: air danau memiliki $\mu = 0{,}20\text{ m}^{-1}$. Pada kedalaman $x = 5$ m, intensitas cahaya matahari tinggal $e^{-1} \approx 36{,}79\%$. Kedalaman paruhnya $x_{1/2} = \frac{0{,}6931}{0{,}20} \approx 3{,}47$ m. Latihan: berapa meter kedalaman agar hanya tersisa $1\%$ cahaya? (jawab: $x = \frac{\ln 100}{0{,}20} \approx \frac{4{,}605}{0{,}20} \approx 23{,}03$ m).</p>
  <h4>Batas Cakupan</h4><p>Spektrofotometri kimia analitik dan hukum absorpsi panjang gelombang dibahas di Bidang 07 Kimia.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan pembaca bahwa variabel bebas model peluruhan tidak selalu harus berupa waktu $t$.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua lapisan kaca yang masing-masing menyerap $50\%$ cahaya akan menyerap total $100\%$ cahaya (nyatanya $25\%$ masih lolos!).</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan kecepatan peluruhan dua isotop dan titik silang</h3></summary>

  <p><strong>Catatan:</strong> Menghitung kapan dua zat dengan jumlah awal berbeda dan waktu-paruh berbeda memiliki jumlah tersisa tepat sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapan dua zat dengan jumlah awal berbeda dan waktu-paruh berbeda memiliki jumlah tersisa tepat sama.</p>
  <h4>Poin bahasan</h4><p>Misalkan zat A memiliki jumlah awal lebih besar ($A_0 \gt B_0$) tetapi meluruh lebih cepat ($k_A \gt k_B$); Kurva A dimulai lebih tinggi namun lebih curam turun, sehingga keduanya pasti berpotongan pada tepat satu waktu $t^* \gt 0$; Dengan menyamakan $A_0 e^{-k_A t^*} = B_0 e^{-k_B t^*}$ diperoleh $t^* = \frac{\ln(A_0 / B_0)}{k_A - k_B}$; Jika zat yang lebih sedikit justru meluruh lebih cepat ($A_0 \lt B_0$ dan $k_A \gt k_B$), keduanya tidak akan pernah berpotongan pada $t \ge 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik silang dua peluruhan: $t^* = \frac{\ln(A_0/B_0)}{k_A - k_B}$ (sah selama hasilnya $t^* \gt 0$) (Braun, 1993, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat perpotongan di $t \gt 0$: pembilang dan penyebut harus memiliki tanda sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Zat A dimulai $400\text{ mg}$ dengan $T_{1/2,A} = 3$ hari ($k_A = \ln 2 / 3$) dan Zat B dimulai $100\text{ mg}$ dengan $T_{1/2,B} = 6$ hari ($k_B = \ln 2 / 6$). Selisih laju $k_A - k_B = \ln 2 / 6$. Maka $t^* = \frac{\ln 4}{\ln 2 / 6} = 2 \times 6 = 12$ hari! Uji: pada $t=12$, A tersisa $400 / 2^4 = 25\text{ mg}$ dan B tersisa $100 / 2^2 = 25\text{ mg}$. Latihan: setelah hari ke-12, zat mana yang lebih banyak tersisa? (jawab: Zat B, karena meluruh lebih lambat).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus campuran tiga isotop dalam satu rantai peluruhan berantai (dibahas singkat pada Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan keterampilan manipulasi aljabar dua persamaan eksponensial sebelum masuk ke model penyebaran informasi (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Salah mengurangkan $(k_B - k_A)$ di penyebut sehingga memperoleh waktu perpotongan negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pemodelan Penyebaran Informasi dan Kurva Adopsi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan konsep pertumbuhan logistik dan terbatas ke dalam soal cerita penyebaran berita, rumor, serta adopsi inovasi di dalam populasi tertutup berukuran $N$.</p>

  <details>
  <summary><h3>A. Model rumor murni dari mulut ke mulut (logistik)</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan jumlah orang yang telah mendengar rumor $y(t)$ sebagai hasil kontak antara yang sudah tahu ($y$) dan yang belum tahu ($N - y$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan jumlah orang yang telah mendengar rumor $y(t)$ sebagai hasil kontak antara yang sudah tahu ($y$) dan yang belum tahu ($N - y$).</p>
  <h4>Poin bahasan</h4><p>Dalam komunitas tertutup berjumlah $N$ orang, penyebaran rumor terjadi saat seseorang yang <em>sudah tahu</em> ($y$) bertemu dengan seseorang yang <em>belum tahu</em> ($N - y$); Asumsi pencampuran merata menyatakan jumlah pertemuan baru sebanding dengan hasil kali $y(N - y)$; Hal ini menghasilkan persamaan logistik persis dengan daya dukung $K = N$: $dy/dt = \beta\,y(N - y)$; Perhatikan hubungan parameter terhadap bentuk standar logistik: $r = \beta N$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model rumor logistik: $\frac{dy}{dt} = \beta y(N - y)$ dengan $\beta \gt 0$ laju kontak efektif dan $r = \beta N$ (Giordano, Fox, & Horton, 2014, Bab 1.2; Braun, 1993, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi eksplisit: $y(t) = \frac{N}{1 + \frac{N - y_0}{y_0} e^{-\beta N t}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kampus berisi $N = 1\,000$ mahasiswa; mula-mula $10$ orang tahu rumor ($A = 99$). Jika laju puncak terjadi saat $500$ orang tahu ($t_{\text{inf}}$) pada jam ke-5, maka $r = \beta N = \frac{\ln 99}{5} \approx \frac{4{,}595}{5} \approx 0{,}919\text{ jam}^{-1}$. Latihan: berapa orang yang tahu rumor tersebut pada jam ke-10? (jawab: karena simetri titik belok Bab 7C, $y(10) = 1000 - y(0) = 990$ orang!).</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke penyebaran penyakit menular (model SIR dengan pemulihan) berada pada cabang Persamaan Diferensial / Epidemiologi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali simetri titik belok logistik (Bab 7C) ke dalam soal cerita klasik yang sangat intuitif.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien kontak $\beta$ sama dengan laju intrinsik $r$ (lupa mengalikan $\beta$ dengan $N$).</p>
  </details>

  <details>
  <summary><h3>B. Model penyebaran melalui siaran massal (pertumbuhan terbatas)</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan penyebaran berita yang semata-mata dipicu oleh media satu arah (TV, radio, siaran pesan resmi) tanpa efek mulut ke mulut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan penyebaran berita yang semata-mata dipicu oleh media satu arah (TV, radio, siaran pesan resmi) tanpa efek mulut ke mulut.</p>
  <h4>Poin bahasan</h4><p>Jika informasi hanya disiarkan oleh pusat ke seluruh populasi tanpa saling meneruskan, laju orang baru yang mengetahui sebanding hanya dengan jumlah yang <em>belum tahu</em>: $N - y$; Persamaannya adalah $dy/dt = p(N - y)$ dengan $p \gt 0$ koefisien efektivitas siaran; Model ini tepat merupakan pertumbuhan terbatas (Bab 6B) dengan $y(t) = N - (N - y_0)e^{-pt}$; Pertambahan tercepat terjadi di hari pertama ($t = 0$) lalu melambat terus seiring menyusutnya audiens yang belum terjangkau.</p>
  <h4>Definisi &amp; notasi</h4><p>Model siaran massal (<em>external influence</em>): $\frac{dy}{dt} = p(N - y)$, solusi $y(t) = N - (N - y_0)e^{-pt}$ (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu menjangkau $90\%$ populasi (dari $y_0 = 0$): $t_{90\%} = \frac{\ln 10}{p} \approx \frac{2{,}3026}{p}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengumuman darurat disiarkan ke $N = 10\,000$ warga ($y_0 = 0$) dengan $p = 0{,}5\text{ jam}^{-1}$. Dalam $2$ jam, yang sudah tahu $10\,000(1 - e^{-1}) \approx 6\,321$ warga. Latihan: kapan $95\%$ warga sudah menerima pengumuman? (jawab: $e^{-0{,}5 t} = 0{,}05 \implies t = \frac{\ln 20}{0{,}5} \approx 5{,}99$ jam).</p>
  <h4>Batas Cakupan</h4><p>Model ini mengasumsikan semua warga yang belum tahu memiliki peluang sama dijangkau siaran setiap saat.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung terhadap model mulut ke mulut (Bab 14A) dan gabungan keduanya (Bab 14C).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kurva-S logistik pada kasus siaran satu arah dengan $y_0 = 0$ (padahal pada logistik, $y_0 = 0$ menyebabkan $y(t) \equiv 0$ selamanya!).</p>
  </details>

  <details>
  <summary><h3>C. Gambaran konseptual model difusi Bass (siaran + mulut ke mulut)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan secara intuitif bagaimana gabungan pengaruh media eksternal ($p$) dan pengaruh sosial internal ($q$) mengatasi kebuntuan awal $y_0 = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan secara intuitif bagaimana gabungan pengaruh media eksternal ($p$) dan pengaruh sosial internal ($q$) mengatasi kebuntuan awal $y_0 = 0$.</p>
  <h4>Poin bahasan</h4><p>Pada produk baru, saat $y_0 = 0$ (belum ada satu pun pembeli), model logistik murni macet di nol karena belum ada yang bercerita; Model difusi Bass menggabungkan kedua mekanisme: laju adopsi baru $= (p + q\,F)(1 - F)$, dengan $F = y/N$ fraksi adopter; Koefisien inovasi $p$ memicu pembeli pertama lewat iklan; koefisien imitasi $q$ memicu gelombang pertumbuhan lewat ulasan sosial; Jika $q \gt p$, kurva adopsi baru memiliki puncak berbentuk lonceng di masa tengah sebelum melandai ke jenuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi adopsi kumulatif $F(t) = y(t)/N$, koefisien inovasi $p \gt 0$, dan koefisien imitasi $q \gt 0$ dalam kerangka difusi Bass konseptual (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju adopsi baru: $\frac{dF}{dt} = (p + qF)(1 - F)$; saat $F = 0$, laju awal tetap positif bernilai $p$ (tidak macet).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sebuah produk memiliki $p = 0{,}02$ (iklan) dan $q = 0{,}40$ (mulut ke mulut) per bulan, maka pada bulan awal laju adopsi adalah $2\%$ pasar; ketika $50\%$ pasar sudah memakai, lajunya melonjak menjadi $(0{,}02 + 0{,}20)(0{,}50) = 11\%$ pasar per bulan! Latihan: kondisi apa yang membuat puncak adopsi terjadi tepat di $t = 0$? (jawab: ketika $p \ge q$, artinya efek iklan mendominasi dibanding mulut ke mulut).</p>
  <h4>Batas Cakupan</h4><p>Derivasi rumus solusi tertutup penuh model Bass berada di ranah Pemodelan Pemasaran / Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 14A dan Bab 14B dalam satu kerangka adopsi realistis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua produk baru yang viral selalu punya kurva simetris di sekitar $50\%$ pasar (padahal pada model Bass, puncaknya sering terjadi <em>sebelum</em> $50\%$).</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan waktu mencapai 10%, 50%, dan 90% populasi pada model rumor</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan sifat simetri kurva logistik untuk menghitung cepat tonggak penyebaran berita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan sifat simetri kurva logistik untuk menghitung cepat tonggak penyebaran berita.</p>
  <h4>Poin bahasan</h4><p>Pada model logistik murni dengan $y_0 \lt 0{,}1 N$, selang waktu dari $10\%$ ke $50\%$ tepat sama dengan selang waktu dari $50\%$ ke $90\%$; Selisih waktu dari $10\%$ ke $90\%$ adalah $\Delta t_{10\to 90} = \frac{2\ln 9}{r} \approx \frac{4{,}394}{r}$; Dengan mengamati waktu yang dibutuhkan untuk menanjak dari $10\%$ ke $50\%$, kita langsung dapat meramal kapan $90\%$ populasi akan tersaturasi; Aturan ini juga menyingkap betapa cepatnya fase tengah dibanding fase awal merangkak dari $1\%$ ke $10\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus rentang waktu logistik: $\Delta t_{p_1 \to p_2} = \frac{1}{r}\ln\!\left(\frac{p_2(1-p_1)}{p_1(1-p_2)}\right)$ (Braun, 1993, Bab 1.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $p_1 = 0{,}1$ ke $p_2 = 0{,}5$: $\Delta t = \frac{\ln 9}{r} \approx \frac{2{,}197}{r}$; untuk $p_1 = 0{,}5$ ke $p_2 = 0{,}9$: $\Delta t = \frac{\ln 9}{r} \approx \frac{2{,}197}{r}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rumor butuh $3$ jam untuk berkembang dari $10\%$ ke $50\%$ populasi kampus. Berkat simetri, rumor akan mencapai $90\%$ populasi tepat $3$ jam berikutnya (total $6$ jam sejak titik $10\%$). Latihan: berapa lama pula untuk naik dari $1\%$ ke $10\%$ pada model yang sama? (jawab: $\ln(\frac{0{,}1 \times 0{,}99}{0{,}01 \times 0{,}9}) / r = \ln 11 / r \approx \frac{2{,}398}{2{,}197} \times 3 \approx 3{,}27$ jam).</p>
  <h4>Batas Cakupan</h4><p>Aturan simetri ini hanya berlaku untuk logistik murni, tidak berlaku bagi model terbatas maupun model Bass dengan $p \gt 0$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penerapan praktis rumus waktu balik logistik Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Mengira waktu naik dari $50\%$ ke $100\%$ sama dengan waktu dari $10\%$ ke $50\%$ (nyatanya $100\%$ adalah asimtot yang tak pernah tercapai dalam waktu berhingga!).</p>
  </details>

  <details>
  <summary><h3>E. Batas realistis penyebaran rumor: efek kejenuhan, lupa, dan pemulihan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa tidak semua berita akhirnya menyebar ke $100\%$ populasi serta kapan asumsi logistik murni gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa tidak semua berita akhirnya menyebar ke $100\%$ populasi serta kapan asumsi logistik murni gagal.</p>
  <h4>Poin bahasan</h4><p>Model logistik berasumsi sekali seseorang tahu rumor, ia terus menyebarkannya tanpa henti selamanya; Pada dunia nyata, orang berhenti meneruskan berita karena bosan, lupa, atau menganggapnya sudah basi; Akibatnya, puncak penyebaran berhenti di bawah $100\%$ populasi bahkan sebelum semua orang sempat mendengar; Selain itu, jejaring sosial nyata bersifat terklaster (<em>non-uniform</em>), bukan pencampuran acak merata.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas asumsi pencampuran homogen (<em>homogeneous mixing</em>) dan ketiadaan laju berhenti (<em>stifling/recovery rate</em>) (Edelstein-Keshet, 2005, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola diagnostik: jika angka orang <em>aktif menyebarkan</em> turun drastis sebelum mendekati $N$, diperlukan model kompartemen lanjutan (seperti model SIR).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berita viral di media sosial biasanya memuncak dalam hitungan hari lalu mereda tajam meskipun masih banyak pengguna yang belum pernah membacanya. Latihan: asumsi model rumor manakah yang paling jelas dilanggar oleh kelompok pengguna media sosial yang hanya membaca tanpa pernah membagikan? (jawab: asumsi bahwa seluruh individu yang sudah tahu memiliki laju kontak penyebaran $\beta$ yang seragam).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan jaringan sosial berbasis graf dibahas di cabang Matematika Diskrit.</p>
  <h4>Keterkaitan</h4><p>Mengantarkan pembaca pada kesadaran transisi menuju model pertumbuhan-dan-peluruhan gabungan pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka $K$ yang teramati dari puncak kejenuhan berita otomatis sama dengan jumlah seluruh penduduk kota.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Estimasi Waktu-Paruh dan Penanggalan Karbon-14</h2></summary>

<p><strong>Catatan:</strong> Bab ini mempraktikkan penaksiran waktu-paruh dari pengukuran laboratorium serta penerapan ikonik peluruhan eksponensial dalam penanggalan radiokarbon ($^{14}\text{C}$) untuk artefak organik purba.</p>

  <details>
  <summary><h3>A. Menaksir waktu-paruh dari dua pengukuran berjarak waktu Δt</h3></summary>

  <p><strong>Catatan:</strong> Menghitung nilai $T_{1/2}$ suatu isotop atau bahan kimia langsung dari perbandingan dua hasil pengukuran massa/aktivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai $T_{1/2}$ suatu isotop atau bahan kimia langsung dari perbandingan dua hasil pengukuran massa/aktivitas.</p>
  <h4>Poin bahasan</h4><p>Bila pada waktu $t_1$ terbaca nilai $y_1$ dan pada waktu $t_2$ terbaca $y_2 \lt y_1$, konstanta peluruhannya adalah $k = \frac{\ln(y_1/y_2)}{t_2 - t_1}$; Substitusi ke rumus waktu-paruh menghasilkan $T_{1/2} = (t_2 - t_1)\,\frac{\ln 2}{\ln(y_1/y_2)}$; Keuntungan rumus ini: nilai awal mutlak $y_0$ pada $t = 0$ sama sekali tidak perlu diketahui; Semakin besar rasio $y_1 / y_2$ yang diamati, semakin kecil sensitivitas terhadap galat pembulatan alat ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimator dua titik waktu-paruh: $\hat{T}_{1/2} = (t_2 - t_1)\,\frac{\ln 2}{\ln(y_1/y_2)} = \frac{t_2 - t_1}{\log_2(y_1/y_2)}$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dalam waktu $\Delta t$ zat menyusut menjadi $p\%$ tersisa, maka $T_{1/2} = \Delta t\,\frac{\ln 2}{-\ln(p/100)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sampel zat turun dari $120\text{ mg}$ menjadi $90\text{ mg}$ ($75\%$ tersisa) dalam $10$ hari. Maka $T_{1/2} = 10 \times \frac{\ln 2}{\ln(120/90)} = 10 \times \frac{0{,}6931}{0{,}2877} \approx 24{,}09$ hari. Latihan: bila dalam $6$ jam kadar obat turun dari $80\text{ mg/L}$ ke $20\text{ mg/L}$, berapa jam waktu-paruhnya? (jawab: $80/20 = 4 = 2^2$, sehingga $T_{1/2} = 6/2 = 3$ jam).</p>
  <h4>Batas Cakupan</h4><p>Untuk banyak titik pengukuran berderau, gunakan gradien garis semi-log Bab 15B.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus konversi Bab 4C dan estimator dua titik Bab 10A pada kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan proporsi linear: misalnya mengira turun $25\%$ dalam $10$ hari berarti turun $50\%$ dalam $20$ hari (nyatanya $24{,}09$ hari!).</p>
  </details>

  <details>
  <summary><h3>B. Menaksir waktu-paruh dari banyak titik menggunakan grafik semi-log</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan kemiringan garis lurus pada plot $\ln y$ terhadap $t$ untuk menghasilkan taksiran $T_{1/2}$ yang tahan derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kemiringan garis lurus pada plot $\ln y$ terhadap $t$ untuk menghasilkan taksiran $T_{1/2}$ yang tahan derau.</p>
  <h4>Poin bahasan</h4><p>Dari $n$ pengukuran $(t_i, y_i)$, ubah menjadi $(t_i, \ln y_i)$ dan hitung gradien regresi linear $b \lt 0$; Konstanta peluruhan adalah $\hat{k} = -b \gt 0$; Waktu-paruh dihitung sebagai $\hat{T}_{1/2} = \frac{\ln 2}{-b}$; Jangan lupa memeriksa bahwa residual pada grafik semi-log tersebar acak tanpa lengkungan sistematis.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimator regresi semi-log: $\hat{k} = -b$ dan $\hat{T}_{1/2} = \frac{\ln 2}{\hat{k}}$ dengan $b$ gradien garis regresi $(t_i, \ln y_i)$ (Giordano, Fox, & Horton, 2014, Bab 3.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika plot melengkung mendatar di bagian ekor, periksa kemungkinan adanya <em>radiasi latar</em> (<em>background count</em>) yang belum dikurangkan!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukuran $(0, 100), (2, 70{,}5), (4, 50{,}2), (6, 35{,}1)$ menghasilkan $\ln y \approx 4{,}605; 4{,}256; 3{,}916; 3{,}558$ dengan gradien $b \approx -0{,}174\text{ jam}^{-1}$. Diperoleh $\hat{k} = 0{,}174$ dan $\hat{T}_{1/2} = 0{,}6931 / 0{,}174 \approx 3{,}98 \approx 4{,}0$ jam. Latihan: bila seorang analis lupa mengurangkan radiasi latar konstan sebelum memplot $\ln y$, apakah taksiran $T_{1/2}$ cenderung terlalu <em>panjang</em> atau terlalu <em>pendek</em>? (jawab: terlalu panjang, karena ekor kurva tampak melambat turun).</p>
  <h4>Batas Cakupan</h4><p>Regresi nonlinear dengan parameter latar eksplisit $y_0 e^{-kt} + B$ berada pada cabang Statistika / Komputasi Numerik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknik Bab 9C dan Bab 10B langsung ke analisis data laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengambil titik pertama dan terakhir saja saat titik tengah sudah tercemar oleh derau latar.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip penanggalan Karbon-14 (radiokarbon)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan asumsi dasar dan perhitungan umur artefak organik menggunakan isotop $^{14}\text{C}$ berwaktu-paruh $5\,730$ tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asumsi dasar dan perhitungan umur artefak organik menggunakan isotop $^{14}\text{C}$ berwaktu-paruh $5\,730$ tahun.</p>
  <h4>Poin bahasan</h4><p>Selama organisme masih hidup, ia terus bertukar karbon dengan atmosfer sehingga rasio $^{14}\text{C}/^{12}\text{C}$ di tubuhnya hampir sama dengan rasio atmosfer; Begitu organisme mati, asupan $^{14}\text{C}$ berhenti total dan $^{14}\text{C}$ yang tersisa mulai meluruh eksponensial dengan waktu-paruh $T_{1/2} \approx 5\,730$ tahun; Konstanta peluruhan $^{14}\text{C}$ adalah $k = \frac{\ln 2}{5730} \approx 1{,}2097 \times 10^{-4}\text{ tahun}^{-1}$; Jika fraksi sisa yang terukur saat ini adalah $f = N(t)/N_0$, umur sampel adalah $t = -\frac{5730}{\ln 2}\ln f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus umur radiokarbon: $t = \frac{1}{k}\ln\!\left(\frac{1}{f}\right) = 5\,730\,\log_2\!\left(\frac{1}{f}\right)$ dengan $f = N(t)/N_0 \in (0,1]$ (Braun, 1993, Bab 1.3; Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai rujukan cepat: $f=50\% \to 5\,730$ thn; $f=25\% \to 11\,460$ thn; $f=12{,}5\% \to 17\,190$ thn; $f=10\% \to 19\,035$ thn.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fosil kayu mengandung $30\%$ $^{14}\text{C}$ dibanding kayu hidup ($f = 0{,}30$). Umurnya adalah $t = 5\,730 \times \frac{\ln(1/0{,}30)}{\ln 2} \approx 5\,730 \times \frac{1{,}2040}{0{,}6931} \approx 9\,953$ tahun. Latihan: jika sebuah sampel tulang hanya menyisakan $20\%$ $^{14}\text{C}$, berapakah taksiran umurnya? (jawab: $5\,730 \times \frac{\ln 5}{\ln 2} \approx 5\,730 \times 2{,}3219 \approx 13\,305$ tahun).</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi kurva radiokarbon aktual (mis. IntCal) untuk mengoreksi fluktuasi $^{14}\text{C}$ atmosfer historis merupakan ranah Arkeologi dan Fisika Nuklir.</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi paling ikonik dari peluruhan eksponensial Bab 3 dan Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Salah menggunakan rumus untuk batuan vulkanik jutaan tahun (karena $^{14}\text{C}$ hanya cocok untuk bahan <em>organik</em> hingga $\approx 50\,000$ tahun).</p>
  </details>

  <details>
  <summary><h3>D. Batas jangkauan penanggalan Karbon-14 dan pemilihan isotop lain</h3></summary>

  <p><strong>Catatan:</strong> Menghitung mengapa $^{14}\text{C}$ tidak efektif untuk umur jutaan tahun dan menjelaskan prinsip memilih isotop berwaktu-paruh sepadan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung mengapa $^{14}\text{C}$ tidak efektif untuk umur jutaan tahun dan menjelaskan prinsip memilih isotop berwaktu-paruh sepadan.</p>
  <h4>Poin bahasan</h4><p>Setelah sekitar $10$ waktu-paruh ($\approx 57\,300$ tahun), sisa $^{14}\text{C}$ tinggal $(1/2)^{10} \approx 0{,}098\%$—hampir mustahil dibedakan dari derau latar; Sebaliknya, untuk sampel yang sangat muda (misal $20$ tahun), fraksi yang hilang baru $1 - e^{-20/8267} \approx 0{,}24\%$ sehingga sulit diukur akurat; Prinsip emas penanggalan radiometrik: pilih isotop dengan $T_{1/2}$ yang kira-kira seorde dengan umur objek yang ingin ditaksir; Untuk batuan purba miliaran tahun, geologi memakai isotop seperti Kalium–Argon ($T_{1/2} \approx 1{,}25$ miliar tahun) atau Uranium–Timbal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang efektif radiometrik praktis umumnya sekitar $0{,}05\,T_{1/2} \lesssim t \lesssim 10\,T_{1/2}$ (Braun, 1993, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisa fraksi pada $t = 10\,T_{1/2}$ adalah $2^{-10} = 1/1024 \approx 0{,}000977$ ($< 0{,}1\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sampel berusia $1$ juta tahun, sisa $^{14}\text{C}$ teoretis adalah $2^{-174{,}5} \approx 3 \times 10^{-53}$ (nol secara eksperimental). Latihan: jika ingin menaksir umur benda berusia sekitar $300$ juta tahun, lebih tepat memakai $^{14}\text{C}$ ($5\,730$ thn) atau $^{40}\text{K}$ ($1{,}25 \times 10^9$ thn)? (jawab: $^{40}\text{K}$, karena $300$ juta tahun sekitar $0{,}24\,T_{1/2}$ dari $^{40}\text{K}$).</p>
  <h4>Batas Cakupan</h4><p>Rincian metode spektrometri massa akselerator (AMS) berada di ranah Fisika Eksperimental.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas deteksi Bab 3B dengan aplikasi ilmiah nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua benda kuno dapat ditanggal dengan Karbon-14 tanpa memandang asal organik maupun rentang umurnya.</p>
  </details>

  <details>
  <summary><h3>E. Perambatan galat ukur fraksi sisa ke ketidakpastian umur sampel</h3></summary>

  <p><strong>Catatan:</strong> Menaksir seberapa besar kesalahan pengukuran persentase $^{14}\text{C}$ memengaruhi ketidakpastian umur dalam tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir seberapa besar kesalahan pengukuran persentase $^{14}\text{C}$ memengaruhi ketidakpastian umur dalam tahun.</p>
  <h4>Poin bahasan</h4><p>Dari $t = -\frac{1}{k}\ln f$, turunan terhadap $f$ adalah $\frac{dt}{df} = -\frac{1}{kf}$; Akibatnya, galat relatif kecil $\frac{\Delta f}{f}$ pada pengukuran fraksi menghasilkan galat absolut umur $\Delta t \approx \frac{1}{k}\left|\frac{\Delta f}{f}\right| \approx 8\,267\left|\frac{\Delta f}{f}\right|$ tahun!; Perhatikan bahwa galat absolut dalam tahun bergantung pada <em>galat relatif</em> rasio sisa $f$, bukan langsung pada $\Delta f$ saja; Saat $f$ semakin kecil (sampel sangat tua), selisih kecil $\Delta f$ tetap menghasilkan lonjakan ketidakpastian ratusan hingga ribuan tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas umur radiokarbon: $|\Delta t| \approx \tau\,\frac{|\Delta f|}{f}$ dengan $\tau = \frac{T_{1/2}}{\ln 2} \approx 8\,267$ tahun (Braun, 1993, Bab 1.3; Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk galat relatif $\pm 1\%$ pada $f$, ketidakpastian umur sekitar $\pm 83$ tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pengukuran menghasilkan $f = 0{,}50 \pm 0{,}01$ (galat relatif $2\%$), maka taksiran umurnya $5\,730 \pm 165$ tahun. Bila pengukuran pada sampel jauh lebih tua juga memiliki $\Delta f = 0{,}01$ namun $f = 0{,}05$ (galat relatif $20\%$), ketidakpastian melonjak menjadi $\approx \pm 1\,653$ tahun! Latihan: berapa tahun perubahan umur jika fraksi $^{14}\text{C}$ salah baca dari $0{,}25$ menjadi $0{,}26$ ($4\%$ relatif)? (jawab: sekitar $8\,267 \times \ln(0{,}26/0{,}25) \approx 324$ tahun lebih muda).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan selang kepercayaan statistik penuh dari cacah radiasi Poisson menjadi topik cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis sensitivitas parameter dari Bab 2D ke arah perhitungan mundur.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan umur hasil radiokarbon hingga ketelitian satuan tahun (mis. "9.953,4 tahun") seolah tidak ada ketidakpastian pengukuran.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Proyeksi Pertumbuhan untuk Perencanaan Kapasitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan model pertumbuhan ke dalam pengambilan keputusan nyata: menghitung kapan fasilitas mencapai batas kapasitas, perbandingan skenario pertumbuhan, serta prinsip pemanenan berkelanjutan.</p>

  <details>
  <summary><h3>A. Menentukan waktu jenuh (capacity breach time) dan waktu tunggu pembangunan</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sisa waktu sebelum kebutuhan ($y(t)$) melampaui kapasitas terpasang ($C_{\text{max}}$) dengan memperhitungkan waktu pembangunan (<em>lead time</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sisa waktu sebelum kebutuhan ($y(t)$) melampaui kapasitas terpasang ($C_{\text{max}}$) dengan memperhitungkan waktu pembangunan (<em>lead time</em>).</p>
  <h4>Poin bahasan</h4><p>Fasilitas seperti server, gudang, jaringan listrik, atau instalasi air membutuhkan waktu pembangunan $L$ sebelum dapat beroperasi; Jika kapasitas saat ini $C_{\text{max}}$ akan tertembus pada $t_{\text{penuh}}$, maka proyek ekspansi wajib dimulai paling lambat pada $t_{\text{mulai}} = t_{\text{penuh}} - L$; Untuk pertumbuhan eksponensial, $t_{\text{penuh}} = \frac{1}{r}\ln\!\left(\frac{C_{\text{max}}}{y_0}\right)$; Keputusan paling fatal dalam perencanaan kapasitas adalah lupa mengurangkan <em>lead time</em> $L$ dari $t_{\text{penuh}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu jenuh $t_{\text{penuh}} = \frac{1}{r}\ln\!\left(\frac{C_{\text{max}}}{y_0}\right)$ dan titik pemicu ekspansi $t_{\text{mulai}} = t_{\text{penuh}} - L$ (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila $t_{\text{mulai}} \le 0$, ekspansi harus dimulai segera karena kapasitas akan penuh sebelum pembangunan selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: trafik server saat ini $y_0 = 200$ GB/hari dengan $r = 0{,}08\text{ bulan}^{-1}$, kapasitas maksimal $C_{\text{max}} = 800$ GB/hari, dan waktu pengadaan <em>lead time</em> $L = 6$ bulan. Maka $t_{\text{penuh}} = \frac{\ln 4}{0{,}08} \approx 17{,}33$ bulan, sehingga pemesanan server baru harus dimulai pada bulan ke-$(17{,}33 - 6) \approx 11{,}33$ (sekitar bulan ke-11). Latihan: berapa persentase utilisasi kapasitas tepat saat pemesanan dilakukan pada bulan ke-$11{,}33$? (jawab: $800 e^{-0{,}08 \times 6} = 800 e^{-0{,}48} \approx 495$ GB/hari, yakni sekitar $61{,}9\%$!).</p>
  <h4>Batas Cakupan</h4><p>Analisis antrean server (model M/M/1) berada di luar cakupan buku ini (bagian Riset Operasi).</p>
  <h4>Keterkaitan</h4><p>Menerapkan perhitungan waktu balik eksponensial Bab 2A ke keputusan operasional nyata.</p>
  <h4>Kesalahan umum</h4><p>Menunggu utilisasi mencapai $90\%$ baru mulai membangun fasilitas yang membutuhkan waktu konstruksi $6$ bulan.</p>
  </details>

  <details>
  <summary><h3>B. Skenario ganda: membandingkan proyeksi konservatif, dasar, dan agresif</h3></summary>

  <p><strong>Catatan:</strong> Menyusun rentang proyeksi dari tiga asumsi laju pertumbuhan untuk mengantisipasi ketidakpastian masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rentang proyeksi dari tiga asumsi laju pertumbuhan untuk mengantisipasi ketidakpastian masa depan.</p>
  <h4>Poin bahasan</h4><p>Karena parameter $r$ hasil taksiran selalu mengandung ketidakpastian, perencanaan profesional tidak pernah bertumpu pada satu angka tunggal; Buat tiga skenario: konservatif ($r_{\text{rendah}}$), dasar ($\hat{r}$), dan agresif ($r_{\text{tinggi}}$); Perhatikan bahwa lebar pita antara skenario agresif dan konservatif membesar secara eksponensial terhadap horizon waktu; Strategi kapasitas modular (membangun bertahap) mengurangi risiko <em>overbuilding</em> pada skenario rendah sekaligus menghindari kemacetan pada skenario tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga lintasan skenario $y_j(t) = y_0 e^{r_j t}$ untuk $r_j \in \{r_{\text{rendah}}, \hat{r}, r_{\text{tinggi}}\}$ (Giordano, Fox, & Horton, 2014, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio skenario agresif terhadap konservatif pada tahun ke-$t$: $\frac{y_{\text{tinggi}}(t)}{y_{\text{rendah}}(t)} = e^{(r_{\text{tinggi}} - r_{\text{rendah}})t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $y_0 = 1\,000$ unit dengan tiga skenario $r = 0{,}03, 0{,}05, 0{,}07$ per tahun. Pada tahun ke-20: konservatif $1\,822$, dasar $2\,718$, agresif $4\,055$ unit (rasio tinggi/rendah mencapai $e^{0{,}8} \approx 2{,}23\times$). Latihan: pada tahun ke-10, berapakah selisih antara skenario agresif dan konservatif? (jawab: $1000(e^{0{,}7} - e^{0{,}3}) \approx 2014 - 1350 = 664$ unit).</p>
  <h4>Batas Cakupan</h4><p>Simulasi probabilistik Monte Carlo penuh menjadi materi cabang Probabilitas dan Komputasi.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan hasil analisis sensitivitas Bab 2D menjadi alat perencanaan strategis.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan rata-rata ketiga angka proyeksi lalu menganggapnya sebagai jaminan hasil pasti.</p>
  </details>

  <details>
  <summary><h3>C. Memodelkan pemanenan konstan pada populasi logistik</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis secara kualitatif bagaimana laju pemanenan tetap $H$ menggeser kesetimbangan populasi logistik hingga batas kepunahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis secara kualitatif bagaimana laju pemanenan tetap $H$ menggeser kesetimbangan populasi logistik hingga batas kepunahan.</p>
  <h4>Poin bahasan</h4><p>Jika populasi logistik dipanen dengan laju konstan $H$ unit/waktu, persamaannya menjadi $dy/dt = ry(1 - y/K) - H$; Secara grafis, kurva parabola $ry(1 - y/K)$ digeser turun sejauh $H$; Selama $0 \lt H \lt \frac{rK}{4}$, terdapat dua titik kesetimbangan positif: atas (stabil) dan bawah (ambang bahaya tak stabil); Tepat ketika $H = \frac{rK}{4}$ (<em>Maximum Sustainable Yield</em>, MSY), kedua titik bertemu di $y = K/2$; bila $H \gt \frac{rK}{4}$, populasi pasti runtuh menuju nol!.</p>
  <h4>Definisi &amp; notasi</h4><p>Model logistik dengan pemanenan konstan: $\frac{dy}{dt} = ry\left(1 - \frac{y}{K}\right) - H$, batas <em>MSY</em> $H_{\max} = \frac{rK}{4}$ (Braun, 1993, Bab 1.5; Strogatz, 2015, Bab 3.1; Hirsch, Smale, & Devaney, 2012, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Titik kesetimbangan untuk $H \le rK/4$: $y_{\pm} = \frac{K}{2}\left(1 \pm \sqrt{1 - \frac{4H}{rK}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: populasi ikan memiliki $K = 4\,000$ ekor dan $r = 0{,}5\text{ tahun}^{-1}$. Hasil panen lestari maksimum adalah $H_{\max} = \frac{0{,}5 \times 4000}{4} = 500$ ekor/tahun (dipertahankan pada populasi $2\,000$ ekor). Jika nelayan memanen $H = 600$ ekor/tahun, laju bersih menjadi negatif di semua level sehingga stok pasti kolaps! Latihan: jika $H = 375$ ekor/tahun, berapakah kedua titik kesetimbangannya? (jawab: $1 - 4(375)/2000 = 0{,}25$, $\sqrt{0{,}25} = 0{,}5$, sehingga $y_- = 1\,000$ tak stabil dan $y_+ = 3\,000$ stabil).</p>
  <h4>Batas Cakupan</h4><p>Konsep ini merupakan ilustrasi teoretis <em>bifurkasi lipatan</em> (<em>saddle-node</em>); pengelolaan perikanan nyata wajib mempertimbangkan ketidakpastian lingkungan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil puncak parabola Bab 7C ke pengelolaan sumber daya terbarukan.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kuota panen tepat di $H_{\max} = rK/4$ tanpa margin keamanan (karena sedikit gangguan ke bawah $K/2$ langsung memicu kehancuran stok!).</p>
  </details>

  <details>
  <summary><h3>D. Strategi ekspansi bertahap: menyandingkan pertumbuhan dengan kapasitas tangga</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan efisiensi penambahan kapasitas sekaligus di awal dengan penambahan bertahap (<em>step capacity</em>) pada pertumbuhan eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi penambahan kapasitas sekaligus di awal dengan penambahan bertahap (<em>step capacity</em>) pada pertumbuhan eksponensial.</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan permintaan berlangsung kontinu, sedangkan kapasitas fisik biasanya bertambah secara diskrit (berbentuk fungsi tangga); Jika kapasitas $C$ digandakan setiap kali penuh pada model eksponensial, selang waktu antar-ekspansi selalu tepat sama dengan waktu-ganda $T_d$!; Sebaliknya, jika kapasitas ditambah dengan jumlah <em>tetap</em> $+\Delta C$ setiap kali penuh, jarak waktu antar-ekspansi justru makin pendek secara drastis; Kesadaran ini membantu perencana memahami mengapa proyek yang dulu "aman untuk 5 tahun" kini penuh hanya dalam 1 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Selang ekspansi pada penambahan tetap $+\Delta C$ dari kapasitas $C_n$: $\Delta t_n = \frac{1}{r}\ln\!\left(1 + \frac{\Delta C}{C_n}\right)$ (Giordano, Fox, & Horton, 2014, Bab 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $\Delta C$ konstan dan $C_n \to \infty$, maka $\Delta t_n \approx \frac{\Delta C}{r C_n} \to 0$ (ekspansi makin sering!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: daya listrik tumbuh $r = 0{,}10\text{ tahun}^{-1}$. Menambah gardu tetap $+100$ MW dari kapasitas $100$ MW tahan $\frac{\ln 2}{0{,}10} = 6{,}93$ tahun; dari $200$ MW ke $300$ MW hanya tahan $\frac{\ln 1{,}5}{0{,}10} = 4{,}05$ tahun; dari $500$ MW ke $600$ MW hanya tahan $\frac{\ln 1{,}2}{0{,}10} = 1{,}82$ tahun! Latihan: berapa kali kapasitas harus ditambah agar selang ekspansinya kembali sepanjang $6{,}93$ tahun pada $C = 500$ MW? (jawab: harus digandakan menjadi $1\,000$ MW, yakni menambah $+500$ MW).</p>
  <h4>Batas Cakupan</h4><p>Optimasi biaya diskonto (<em>NPV</em>) ekspansi kapasitas merupakan ranah Ekonomi Teknik dan Matematika Keuangan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep aditif vs multiplikatif (Bab 1C) dengan perencanaan kapasitas Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa karena tambahan $+100$ MW dulu cukup untuk $7$ tahun, tambahan $+100$ MW lagi pasti juga cukup untuk $7$ tahun ke depan.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit proyeksi perencanaan sebelum pengambilan keputusan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun panduan ringkas lima pertanyaan uji untuk menilai kelayakan sebuah dokumen proyeksi pertumbuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan ringkas lima pertanyaan uji untuk menilai kelayakan sebuah dokumen proyeksi pertumbuhan.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan 1: apakah satuan laju dan acuan $t = 0$ tertulis jelas dan konsisten?; Pertanyaan 2: apakah ada batas kapasitas $K$ atau nilai latar $T_{\text{env}}$ yang diabaikan?; Pertanyaan 3: apakah laju kontinu dibedakan secara tegas dari persentase majemuk diskrit?; Pertanyaan 4: apakah proyeksi menyertakan rentang skenario dan <em>lead time</em> $L$?; Pertanyaan 5: apakah model sudah diuji residualnya terhadap data historis yang tersedia?.</p>
  <h4>Definisi &amp; notasi</h4><p>Lima gerbang audit proyeksi: dimensi, asimtot, konversi laju, sensitivitas/<em>lead time</em>, dan validasi residual (Giordano, Fox, & Horton, 2014, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Proyeksi tanpa minimal tiga dari lima elemen ini hanya berupa tebakan angka, bukan keluaran model yang dapat dipertanggungjawabkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memeriksa laporan yang menyatakan "permintaan naik $10\%$/tahun sehingga dalam $10$ tahun naik $100\%$" langsung gagal di gerbang konversi laju (seharusnya $(1{,}1)^{10} - 1 \approx 159{,}4\%$). Latihan: gerbang mana yang gagal bila proyeksi memakai data 2 bulan pandemi untuk meramal permintaan 10 tahun ke depan tanpa skenario alternatif? (jawab: gerbang sensitivitas/skenario dan batas validitas ekstrapolasi).</p>
  <h4>Batas Cakupan</h4><p>Checklist ini berfokus pada evaluasi matematis model, bukan audit keuangan proyek.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup praktis blok perencanaan sebelum memasuki sistem dua arah (tumbuh sekaligus luruh) di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyetujui tabel proyeksi rapi tanpa menguji asumsi tersembunyi di baliknya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Sistem Gabungan Tumbuh dan Luruh (Kompartemen Dasar)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas model ketika proses pemasukan (tumbuh) dan pengeluaran (luruh) berlangsung secara bersamaan—baik dalam satu kompartemen (produksi + degradasi) maupun dua kompartemen berurutan (peluruhan berantai).</p>

  <details>
  <summary><h3>A. Laju masuk konstan disertai peluruhan proporsional (y' = I − k y)</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan sistem yang terus menerima pasokan tetap $I$ sambil meluruh sebesar $k y$, beserta titik keseimbangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan sistem yang terus menerima pasokan tetap $I$ sambil meluruh sebesar $k y$, beserta titik keseimbangannya.</p>
  <h4>Poin bahasan</h4><p>Banyak sistem nyata menggabungkan pemasukan konstan $I$ (produksi harian, infus kontinu, pencemaran tetap) dan peluruhan proporsional $-k y$; Bentuk keluaran modelnya adalah $y(t) = y^* + (y_0 - y^*)e^{-kt}$ dengan kesetimbangan $y^* = \frac{I}{k}$; Secara matematis strukturnya identik dengan model terbatas (Bab 6B) dan pendinginan Newton (Bab 8A); Jika $y_0 \lt I/k$, besaran naik menuju $I/k$; jika $y_0 \gt I/k$, besaran turun menuju $I/k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model satu kompartemen dengan input konstan: $\frac{dy}{dt} = I - k y$, titik tunak $y^* = \frac{I}{k}$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3; Braun, 1993, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi eksplisit: $y(t) = \frac{I}{k} + \left(y_0 - \frac{I}{k}\right)e^{-kt}$; bila $y_0 = 0$, maka $y(t) = \frac{I}{k}(1 - e^{-kt})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: obat diinfuskan terus-menerus dengan laju $I = 20\text{ mg/jam}$ dan laju eliminasi tubuh $k = 0{,}25\text{ jam}^{-1}$. Kadar tunak akhirnya adalah $y^* = 20 / 0{,}25 = 80\text{ mg}$. Dari kondisi awal $y_0 = 0$, setelah $4$ jam tersimpan $80(1 - e^{-1}) \approx 50{,}57\text{ mg}$ ($63{,}2\%$ dari kadar tunak). Latihan: jika laju infus dinaikkan dua kali lipat menjadi $40\text{ mg/jam}$, apakah waktu mencapai $63{,}2\%$ kadar tunak ikut berubah? (jawab: tidak; tetap $1/k = 4$ jam, meski kadar tunaknya naik menjadi $160\text{ mg}$!).</p>
  <h4>Batas Cakupan</h4><p>Asumsi <em>well-mixed</em> satu kompartemen tunggal; variasi laju masuk bergantung waktu $I(t)$ dibahas pada cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara struktural model Bab 6B (terbatas), Bab 8A (Newton), dan Bab 17A (satu kompartemen).</p>
  <h4>Kesalahan umum</h4><p>Menganggap menaikkan laju infus $I$ dapat mempercepat waktu untuk mencapai fraksi $90\%$ dari keadaan tunak (padahal waktu hanya dikendalikan oleh $k$!).</p>
  </details>

  <details>
  <summary><h3>B. Konsep waktu tinggal (residence time) dan hubungan keseimbangan massa</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan rumus sederhana $y^* = I \cdot \tau$ untuk memverifikasi keseimbangan jangka panjang antara laju masuk, stok, dan laju keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus sederhana $y^* = I \cdot \tau$ untuk memverifikasi keseimbangan jangka panjang antara laju masuk, stok, dan laju keluar.</p>
  <h4>Poin bahasan</h4><p>Pada keadaan tunak (<em>steady-state</em>), laju masuk sama persis dengan laju keluar: $I = k\,y^*$; Karena $\tau = 1/k$ adalah waktu tinggal rata-rata di dalam kompartemen, berlaku hubungan fundamental $y^* = I \cdot \tau$; Rumus ini bekerja lintas disiplin: waduk air, karbon atmosfer, persediaan gudang, maupun kadar obat; Perubahan laju masuk $I$ menggeser stok tunak secara proporsional tanpa mengubah waktu tinggal $\tau$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas stok–aliran tunak: $y^* = I \cdot \tau = \frac{I}{k}$ dengan satuan $[I] = \text{unit}/T$ dan $[\tau] = T$ (Giordano, Fox, & Horton, 2014, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara memeriksa konsistensi tabel keseimbangan: pastikan $I_{\text{masuk}} / y^* \approx 1 / \tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: danau memiliki volume $10^6\text{ m}^3$ dan aliran masuk/keluar seimbang sebesar $2\,000\text{ m}^3/\text{hari}$. Waktu tinggal rata-rata airnya adalah $\tau = 10^6 / 2000 = 500$ hari. Latihan: bila seorang insinyur mendapati waktu tinggal polutan $10$ hari dengan laju pembuangan $I = 50\text{ kg/hari}$, berapa kg polutan yang stabil bertahan di danau saat kondisi tunak? (jawab: $y^* = 50 \times 10 = 500\text{ kg}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penundaan waktu tetap (<em>FIFO plug-flow delay</em>).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali konstanta waktu $\tau = 1/k$ dari Bab 3C dengan dinamika kompartemen.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan stok total $y^*$ dengan laju aliran masuk $I$ tanpa memperhatikan lamanya zat tertahan ($\tau$).</p>
  </details>

  <details>
  <summary><h3>C. Pertumbuhan bersih dari selisih laju lahir dan laju mati (r = b − d)</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan sistem biologis atau pelanggan dengan menggabungkan laju pertumbuhan proporsional $+b\,y$ dan laju kehilangan proporsional $-d\,y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan sistem biologis atau pelanggan dengan menggabungkan laju pertumbuhan proporsional $+b\,y$ dan laju kehilangan proporsional $-d\,y$.</p>
  <h4>Poin bahasan</h4><p>Pada populasi yang sekaligus melahirkan/bertambah ($b\,y$) dan mati/keluar ($d\,y$), laju bersihnya adalah $dy/dt = (b - d) y = r_{\text{net}} y$; Jika $b \gt d$, sistem bertumbuh eksponensial dengan $r_{\text{net}} = b - d \gt 0$; Jika $b \lt d$, sistem meluruh eksponensial dengan $k_{\text{net}} = d - b \gt 0$; Jika $b = d$, laju masuk tepat mengimbangi laju keluar sehingga populasi berada dalam keseimbangan netral.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju bersih proporsional: $r_{\text{net}} = b - d$ dengan solusi $y(t) = y_0 e^{(b - d)t}$ (Edelstein-Keshet, 2005, Bab 1.1; Murray, 2002, Bab 1.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sensitivitas tinggi di dekat titik impas $b \approx d$: perubahan kecil pada $b$ atau $d$ mampu membalik arah kurva dari tumbuh menjadi punah!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: basis pelanggan suatu layanan bertumbuh lewat akuisisi organik $b = 0{,}08\text{ bulan}^{-1}$ namun kehilangan pelanggan (<em>churn</em>) $d = 0{,}05\text{ bulan}^{-1}$. Laju bersihnya $r_{\text{net}} = 0{,}03\text{ bulan}^{-1}$ (waktu-ganda $\approx 23{,}1$ bulan). Bila <em>churn</em> naik sedikit saja menjadi $d = 0{,}09$, laju bersih berbalik menjadi $-0{,}01$ (penyusutan!). Latihan: jika $b = 0{,}12$ dan waktu-ganda populasi bersih adalah $13{,}86$ bulan, berapakah laju kematian $d$? (jawab: $r_{\text{net}} = \frac{0{,}6931}{13{,}86} = 0{,}05$, sehingga $d = 0{,}12 - 0{,}05 = 0{,}07\text{ bulan}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Jika laju akuisisi bersifat <em>konstan</em> $I$ (bukan proporsional $b y$), gunakan model Bab 17A.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara mulus blok pertumbuhan (Bab 2) dan blok peluruhan (Bab 3) dalam satu persamaan.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan suku akuisisi konstan $I$ dan suku <em>churn</em> proporsional $-dy$ menjadi $(I - d)y$ (padahal seharusnya $I - dy$).</p>
  </details>

  <details>
  <summary><h3>D. Peluruhan berantai dua tahap (model Bateman sederhana: A → B → stabil)</h3></summary>

  <p><strong>Catatan:</strong> Membaca bentuk kurva zat antara $B(t)$ yang <em>tumbuh</em> dari peluruhan $A$ sekaligus <em>meluruh</em> menjadi produk akhir stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca bentuk kurva zat antara $B(t)$ yang <em>tumbuh</em> dari peluruhan $A$ sekaligus <em>meluruh</em> menjadi produk akhir stabil.</p>
  <h4>Poin bahasan</h4><p>Pada reaksi berurutan atau rantai peluruhan $A \xrightarrow{k_1} B \xrightarrow{k_2} C$, jumlah $A$ selalu meluruh eksponensial $A_0 e^{-k_1 t}$; Zat antara $B$ awalnya naik dari nol karena diisi oleh $A$, mencapai satu **nilai puncak maksimum**, lalu turun menuju nol saat pasokan dari $A$ mulai habis; Untuk $k_1 \neq k_2$, solusinya adalah $B(t) = \frac{k_1 A_0}{k_2 - k_1}(e^{-k_1 t} - e^{-k_2 t})$; Pola kurva "naik–puncak–turun" ini khas pada absorpsi obat oral ke darah sekaligus eliminasi dari darah!.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Bateman 2-tahap (dengan $B(0) = 0, k_1 \neq k_2$): $B(t) = \frac{k_1 A_0}{k_2 - k_1}\left(e^{-k_1 t} - e^{-k_2 t}\right)$ (Braun, 1993, Bab 3.1; Boyce, DiPrima, & Meade, 2017, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu terjadinya puncak maksimum $B(t)$: $t_{\max} = \frac{\ln(k_1 / k_2)}{k_1 - k_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dosis obat ditelan ($A_0 = 100\text{ mg}$) diserap lambung dengan $k_1 = 0{,}5\text{ jam}^{-1}$ dan dibuang darah dengan $k_2 = 0{,}25\text{ jam}^{-1}$. Puncak konsentrasi di darah terjadi pada $t_{\max} = \frac{\ln(0{,}5/0{,}25)}{0{,}5 - 0{,}25} = \frac{\ln 2}{0{,}25} \approx 2{,}77$ jam! Pada $t_{\max}$, $B(2{,}77) = \frac{0{,}5 \times 100}{-0{,}25}(0{,}25 - 0{,}50) = 50\text{ mg}$. Latihan: jika $k_1$ dipercepat (absorpsi lebih cepat), apakah puncak $t_{\max}$ terjadi lebih awal? (jawab: ya, bergeser ke kiri).</p>
  <h4>Batas Cakupan</h4><p>Kasus khusus $k_1 = k_2$ memiliki bentuk solusi berbeda ($k_1 A_0 t e^{-k_1 t}$) dan analisis sistem umum $n$-kompartemen masuk cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan model farmakokinetika Bab 13B dengan dinamika masuk–keluar dua tahap.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan penyebut $(k_2 - k_1)$ tanpa memperhatikan urutan eksponen $(e^{-k_1 t} - e^{-k_2 t})$ sehingga menghasilkan nilai negatif.</p>
  </details>

  <details>
  <summary><h3>E. Membedakan perilaku fase sementara (transien) dari keadaan tunak (steady-state)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan cara memisahkan bagian solusi yang cepat hilang ($e^{-kt}$) dari perilaku jangka panjang yang bertahan ($y^*$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara memisahkan bagian solusi yang cepat hilang ($e^{-kt}$) dari perilaku jangka panjang yang bertahan ($y^*$).</p>
  <h4>Poin bahasan</h4><p>Pada model gabungan $y(t) = y^* + (y_0 - y^*)e^{-kt}$, suku $y^*$ adalah <em>keadaan tunak</em> (<em>steady-state</em>); Suku $(y_0 - y^*)e^{-kt}$ disebut <em>bagian transien</em> karena meluruh menuju nol seiring bertambahnya waktu; Setelah $t \approx 3\tau$, bagian transien tinggal $5\%$; setelah $t \approx 5\tau$, tinggal kurang dari $0{,}7\%$ sehingga sistem dianggap sudah berada di keadaan tunak; Pemisahan ini membuat perencana dapat fokus pada $y^*$ untuk desain jangka panjang, dan pada $\tau$ untuk durasi masa penyesuaian.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi solusi: $y(t) = y_{\text{steady-state}} + y_{\text{transien}}(t)$ dengan $\lim_{t \to \infty} y_{\text{transien}}(t) = 0$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu mencapai $95\%$ penyesuaian menuju tunak: $t_{95\%} = \frac{\ln 20}{k} \approx 2{,}996\,\tau \approx 3\tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kasus infus Bab 17A ($y^* = 80\text{ mg}, \tau = 4$ jam), kadar obat mencapai $95\%$ keadaan tunak ($76\text{ mg}$) setelah $3 \times 4 = 12$ jam, dan mencapai $99\%$ setelah $\ln 100 \times 4 \approx 18{,}4$ jam. Latihan: jika dosis infus dihentikan mendadak setelah tunak tercapai, menjadi berapa waktu yang dibutuhkan untuk turun kembali ke $5\%$? (jawab: tetap sekitar $3\tau = 12$ jam, karena waktu penyesuaian ditentukan oleh $k$ saja).</p>
  <h4>Batas Cakupan</h4><p>Konsep respons transien listrik ($RC/RL$) dan mekanik pegas-peredam dibahas lebih lanjut di Bidang 02 dan 04.</p>
  <h4>Keterkaitan</h4><p>Memberikan kerangka analisis penutup sebelum memasuki studi kasus terpadu Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa mengganti nilai awal $y_0$ akan mengubah nilai keadaan tunak jangka panjang $y^*$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu: Susut Hasil Panen dan Pengawetan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh keterampilan buku—estimasi parameter, model peluruhan eksponensial, pengaruh suhu latar, waktu-paruh efektif, evaluasi residual, dan rekomendasi perencanaan—ke dalam satu kajian kasus terpadu susut hasil panen pascapanen.</p>

  <details>
  <summary><h3>A. Perumusan masalah susut hasil panen dan variabel utama</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan model kehilangan bobot/mutu hasil panen pascapanen sebagai fungsi waktu simpan, suhu, dan metode pengawetan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan model kehilangan bobot/mutu hasil panen pascapanen sebagai fungsi waktu simpan, suhu, dan metode pengawetan.</p>
  <h4>Poin bahasan</h4><p>Hasil panen segar (misal sayuran atau buah) mengalami penurunan massa layak jual $M(t)$ akibat respirasi, penguapan air, dan pembusukan mikroba; Model paling sederhana mengasumsikan laju susut proporsional terhadap massa layak tersisa: $M(t) = M_0 e^{-kt}$; Konstanta susut $k$ sangat dipengaruhi oleh suhu penyimpanan (pendinginan menurunkan $k$) dan kelembapan; Ambang mutu komersial ditetapkan pada fraksi minimum tertentu, misalnya $M_{\text{min}} = 0{,}85\,M_0$ (susut maksimum $15\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Model mutu pascapanen: $M(t) = M_0 e^{-k(T) t}$ dengan batas masa simpan (<em>shelf-life</em>) $t_{\text{simpan}} = \frac{1}{k(T)}\ln\!\left(\frac{M_0}{M_{\text{min}}}\right)$ (Giordano, Fox, & Horton, 2014, Bab 1.2 & Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika batas susut maksimum adalah $15\%$ ($M_{\text{min}}/M_0 = 0{,}85$), maka $t_{\text{simpan}} = \frac{-\ln(0{,}85)}{k} \approx \frac{0{,}1625}{k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hasil panen $M_0 = 1\,000\text{ kg}$ disimpan pada suhu ruang dengan $k = 0{,}05\text{ hari}^{-1}$. Masa simpan sebelum susut melewati $15\%$ adalah $t_{\text{simpan}} = \frac{0{,}1625}{0{,}05} \approx 3{,}25$ hari! Latihan: berapa kilogram hasil panen yang masih layak jual pada hari ke-5? (jawab: $1000 e^{-0{,}25} \approx 778{,}8\text{ kg}$, sehingga susut sekitar $22{,}1\%$).</p>
  <h4>Batas Cakupan</h4><p>Reaksi kinetika biokimia kompleks buah dan standar keamanan pangan resmi berada di luar cakupan pengantar matematika terapan ini.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan formulasi awal Bab 1 dan peluruhan Bab 3 ke dalam masalah agrikultur nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghitung susut $5\%$/hari selama $5$ hari sebagai $25\%$ linear tanpa memakai eksponensial (atau memeriksa perbedaan di rentang besar).</p>
  </details>

  <details>
  <summary><h3>B. Pengaruh dua jalur susut serentak: penguapan air dan pembusukan mikroba</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan model waktu-paruh efektif (Bab 4E) untuk memisahkan kontribusi susut fisik dari susut biologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan model waktu-paruh efektif (Bab 4E) untuk memisahkan kontribusi susut fisik dari susut biologis.</p>
  <h4>Poin bahasan</h4><p>Susut hasil panen jarang disebabkan satu faktor tunggal: kehilangan air ($k_1$) dan pembusukan mikroba ($k_2$) berjalan bersamaan; Laju susut totalnya adalah $k_{\text{eff}} = k_1 + k_2$; Membungkus produk dengan kemasan kedap menekan $k_1$, sementara pendinginan menekan $k_2$; Dekomposisi ini memberi arahan jelas: intervensi mana yang paling besar memperpanjang masa simpan.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju susut gabungan: $k_{\text{eff}} = k_{\text{penguapan}} + k_{\text{mikroba}}$ dan masa simpan $t_{\text{simpan}} = \frac{-\ln(0{,}85)}{k_{\text{penguapan}} + k_{\text{mikroba}}}$ (Braun, 1993, Bab 1.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan skenario: jika $k_1 = 0{,}01$ dan $k_2 = 0{,}04$, memangkas $k_2$ menjadi separuh ($0{,}02$) menurunkan $k_{\text{eff}}$ dari $0{,}05$ ke $0{,}03$ (memperpanjang masa simpan $+67\%$!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada data awal $k_1 = 0{,}01\text{ hari}^{-1}$ (penguapan) dan $k_2 = 0{,}04\text{ hari}^{-1}$ (pembusukan), masa simpan batas $15\%$ adalah $3{,}25$ hari. Jika kemasan hanya menurunkan $k_1$ menjadi $0$ ($k_{\text{eff}} = 0{,}04$), masa simpan hanya naik menjadi $4{,}06$ hari. Namun bila pendingin menurunkan $k_2$ menjadi $0{,}01$ ($k_{\text{eff}} = 0{,}02$), masa simpan melonjak menjadi $8{,}13$ hari! Latihan: mengapa menghilangkan penguapan saja tidak cukup pada contoh ini? (jawab: karena $80\%$ dari laju susut berasal dari pembusukan mikroba $k_2$).</p>
  <h4>Batas Cakupan</h4><p>Interaksi tidak linear antara kelembapan tinggi dan pertumbuhan jamur tidak dicakup dalam model aditif sederhana ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali prinsip penjumlahan laju Bab 4E ke keputusan investasi pascapanen.</p>
  <h4>Kesalahan umum</h4><p>Berinvestasi besar-besaran pada kemasan penahan air tanpa memantau terlebih dahulu laju mana yang mendominasi $k_{\text{eff}}$.</p>
  </details>

  <details>
  <summary><h3>C. Pengestimasian laju susut dari data timbangan berkala dan uji residual</h3></summary>

  <p><strong>Catatan:</strong> Menjalankan prosedur linearisasi semi-log pada data penimbangan lapangan serta mengecek apakah laju susut konstan atau justru meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan prosedur linearisasi semi-log pada data penimbangan lapangan serta mengecek apakah laju susut konstan atau justru meningkat.</p>
  <h4>Poin bahasan</h4><p>Dari pencatatan massa harian $(t_i, M_i)$, buat plot $\ln M_i$ terhadap $t_i$ untuk menaksir $\hat{k}$ dari negatif gradien; Periksa pola residual: jika $\ln M_i$ membentuk garis lurus, model eksponensial dengan $k$ konstan memadai; Jika $\ln M_i$ justru makin <em>curam ke bawah</em> di hari-hari terakhir, artinya kerusakan bersifat mempercepat (<em>autocatalytic spoilage</em> akibat penularan mikroba); Deteksi dini penyimpangan model ini menentukan kapan komoditas harus segera didistribusikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Regresi semi-log data panen: $\ln M_i = \ln M_0 - k\,t_i$ dan residual $e_i = M_i - \hat{M}_i$ (Giordano, Fox, & Horton, 2014, Bab 3.3–3.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator kerusakan mempercepat: laju segmen $k_i = -\frac{\ln(M_{i+1}/M_i)}{t_{i+1}-t_i}$ naik signifikan terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila hari ke-0 hingga ke-2 diperoleh $k = 0{,}04\text{ hari}^{-1}$, tetapi hari ke-3 hingga ke-5 melonjak ke $k = 0{,}12\text{ hari}^{-1}$, maka model peluruhan konstan gagal memprediksi hari ke-6 (akan terlalu optimis!). Latihan: pola apakah yang tampak pada residual $e_i = M_i - \hat{M}_i$ pada hari-hari terakhir bila laju susut ternyata mempercepat? (jawab: residual bernilai <em>negatif</em> makin besar karena massa aktual turun jauh lebih cepat dari ramalan model).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan pertumbuhan mikroba logistik di dalam kemasan merupakan gabungan dua bab (Bab 7 dan Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknik pengujian data Bab 9 dan Bab 10 langsung ke audit data lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu angka $k$ rata-rata awal padahal grafik semi-log jelas melengkung curam turun di hari ke-4 ke atas.</p>
  </details>

  <details>
  <summary><h3>D. Efek pendinginan awal produk (menggabungkan Hukum Newton dan laju susut)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan hubungan kualitatif antara kecepatan pendinginan produk pascapanen (Bab 8) dan pengurangan total susut sebelum mencapai suhu simpan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan kualitatif antara kecepatan pendinginan produk pascapanen (Bab 8) dan pengurangan total susut sebelum mencapai suhu simpan.</p>
  <h4>Poin bahasan</h4><p>Produk baru dipanen masih membawa <em>panas lapangan</em> ($T_0 \approx 30^\circ\text{C}$) sebelum dimasukkan ke ruang dingin ($T_{\text{env}} \approx 4^\circ\text{C}$); Suhu produk turun mengikuti Hukum Pendinginan Newton: $T(t) = 4 + 26 e^{-k_T t}$; Selama produk masih hangat, laju pembusukan $k_2(T)$ masih sangat tinggi; menunda <em>precooling</em> beberapa jam saja dapat memangkas masa simpan berhari-hari; Semakin cepat konstanta pendinginan $k_T$, semakin kecil akumulasi susut selama fase transien.</p>
  <h4>Definisi &amp; notasi</h4><p>Koneksi dua model: suhu transien $T(t) = T_{\text{env}} + (T_0 - T_{\text{env}})e^{-k_T t}$ mengendalikan laju susut $k(T)$ (Boyce, DiPrima, & Meade, 2017, Bab 2.3; Giordano, Fox, & Horton, 2014, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip operasional: memperkecil waktu transien $3/k_T$ menurunkan suhu ke dekat $T_{\text{env}}$ sehingga laju susut turun dari $k(T_0)$ ke $k(T_{\text{env}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pendinginan pasif di gudang memiliki $k_T = 0{,}1\text{ jam}^{-1}$ ($\tau = 10$ jam), produk baru mencapai $95\%$ suhu dingin setelah $30$ jam! Dengan pendinginan paksa udara (<em>forced-air precooling</em>, $k_T = 1{,}0\text{ jam}^{-1}$), suhu $95\%$ tercapai hanya dalam $3$ jam. Latihan: menurut Bab 17E, bagian manakah yang dipercepat oleh pendinginan paksa—keadaan tunak suhu $4^\circ\text{C}$ atau fase transiennya? (jawab: fase transiennya yang dipangkas dari $30$ jam menjadi $3$ jam).</p>
  <h4>Batas Cakupan</h4><p>Hubungan Arrhenius eksplisit $k(T) = A e^{-E_a/(RT)}$ berada di cabang Kimia Fisik / Teknik Pangan.</p>
  <h4>Keterkaitan</h4><p>Merajut kembali Bab 8 (Newton) dan Bab 17E (transien) ke dalam satu kajian terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menaruh produk hangat di ruang $4^\circ\text{C}$ membuat laju pembusukan langsung seketika turun ke laju suhu $4^\circ\text{C}$ pada menit pertama.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi akhir: merangkum keterbatasan model dan rekomendasi berbasis data</h3></summary>

  <p><strong>Catatan:</strong> Menyusun laporan ringkas keluaran model lengkap dengan asumsi, sensitivitas skenario, batas validitas, dan langkah lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laporan ringkas keluaran model lengkap dengan asumsi, sensitivitas skenario, batas validitas, dan langkah lanjutan.</p>
  <h4>Poin bahasan</h4><p>Setiap analisis matematika terapan berakhir pada kesimpulan operasional yang menyebutkan angka prediksi sekaligus batas berlakunya; Sajikan tiga skenario masa simpan (suhu ruang, kemasan saja, dan pendingin + kemasan) dalam bentuk perbandingan kuantitatif jelas; Nyatakan asumsi kunci: suhu ruang stabil, tidak ada cedera mekanis buah, dan laju susut seragam sepanjang <em>batch</em>; Berikan jembatan ke cabang lanjutan: apabila mekanisme pertumbuhan/peluruhan mulai memerlukan penurunan formal persamaan diferensial, lanjutkan ke **Calculus Buku 35–37** atau cabang **Persamaan Diferensial**.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan akhir studi kasus: perbandingan $(\hat{k}_{\text{eff}}, T_{1/2}, t_{\text{simpan}})$ beserta asumsi dan batas model (Giordano, Fox, & Horton, 2014, Bab 2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Formula evaluasi efisiensi biaya: bandingkan penghematan nilai massa yang diselamatkan $M_0(e^{-k_{\text{baru}} t} - e^{-k_{\text{lama}} t}) \times \text{harga/kg}$ terhadap biaya intervensi pengawetan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada panen $1\,000\text{ kg}$ selama $4$ hari, menurunkan $k$ dari $0{,}05$ ($818{,}7\text{ kg}$ tersisa) ke $0{,}02$ ($923{,}1\text{ kg}$ tersisa) menyelamatkan $104{,}4\text{ kg}$ hasil panen layak jual! Latihan: sebutkan satu faktor lapangan yang dapat membuat hasil pengamatan berbeda dari prediksi $923{,}1\text{ kg}$ meskipun rumus benar! (jawab: misalnya pemadaman listrik pendingin yang menaikkan $T_{\text{env}}$, atau adanya buah memar di awal yang memicu pembusukan mempercepat).</p>
  <h4>Batas Cakupan</h4><p>Buku ini menutup pembahasan keluaran model pertumbuhan, peluruhan, dan laju perubahan; materi penurunan ODE formal berada di Calculus Buku 35–37 dan cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab **Blueprint Buku 09** secara utuh dan menyiapkan transisi ke **Blueprint Buku 10** di rumpun yang sama.</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan rekomendasi pengawetan hanya berdasarkan satu angka keluaran rumus tanpa mencantumkan asumsi, batas data, maupun perbandingan alternatif.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). Wiley. ISBN 978-1-119-16978-9.</li>
  <li>Braun, M. (1993). <em>Differential Equations and Their Applications: An Introduction to Applied Mathematics</em> (4th ed., Texts in Applied Mathematics 11). Springer. ISBN 978-0-387-94330-5. DOI: https://doi.org/10.1007/978-1-4612-4360-1.</li>
  <li>Edelstein-Keshet, L. (2005). <em>Mathematical Models in Biology</em> (Classics in Applied Mathematics 46). Society for Industrial and Applied Mathematics (SIAM). ISBN 978-0-89871-554-5. DOI: https://doi.org/10.1137/1.9780898719147.</li>
  <li>Giordano, F. R., Fox, W. P., &amp; Horton, S. B. (2014). <em>A First Course in Mathematical Modeling</em> (5th ed.). Cengage Learning. ISBN 978-1-285-05090-4.</li>
  <li>Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2012). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (3rd ed.). Academic Press / Elsevier. ISBN 978-0-12-382010-5.</li>
  <li>Murray, J. D. (2002). <em>Mathematical Biology: I. An Introduction</em> (3rd ed.). Springer. ISBN 978-0-387-95223-3.</li>
  <li>Strogatz, S. H. (2015). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (2nd ed.). Westview Press. ISBN 978-0-8133-4910-7.</li>
</ol>
