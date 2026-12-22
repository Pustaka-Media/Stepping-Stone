<h1>Identitas Fundamental dan Teknik Verifikasi</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> identitas trigonometri dasar (kebalikan, hasil bagi, Pythagoras, paritas genap–ganjil, dan kofungsi), teknik penyederhanaan aljabar, pembuktian satu ruas maupun temu tengah, keluarga sekan–tangen serta kosekan–kotangen, audit kesalahan umum, pengujian numerik terkendali, ketelitian notasi, dan kajian kasus verifikasi berantai satu sudut; grafik dasar dan fungsi invers menjadi milik Buku 06–09, identitas jumlah–selisih sudut menjadi milik Buku 11, sudut ganda dan turun pangkat menjadi milik Buku 12, hasil kali dan rumus produktif menjadi milik Buku 13, serta persamaan dan pertidaksamaan trigonometri menjadi milik Buku 14–15.</p>

<details>
<summary><h2>Bab 1: Gagasan Identitas Trigonometri dan Perbedaannya dengan Persamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun pembedaan mendasar antara identitas trigonometri yang berlaku pada seluruh domain terdefinisi dan persamaan bersyarat yang hanya dipenuhi oleh nilai sudut tertentu. Cakupan dibatasi pada kerangka konseptual serta uji domain tanpa menyelesaikan persamaan trigonometri umum yang menjadi ranah Buku 14.</p>
  <details>
  <summary><h3>A. Pengertian identitas trigonometri sebagai kesamaan universal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat bahwa kedua ruas bernilai sama untuk setiap sudut θ di dalam irisan domain kedua ruas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pernyataan identitas trigonometri dari persamaan trigonometri bersyarat beserta syarat domainnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi identitas sebagai persamaan yang selalu benar pada domain bersama.</li>
    <li>Peran simbol kesamaan dan kondisi pengecualian penyebut nol.</li>
    <li>Contoh kontras antara sin²θ + cos²θ = 1 dan sin θ = 1/2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu persamaan trigonometri disebut identitas apabila kedua ruas menghasilkan nilai yang sama untuk setiap nilai variabel di dalam irisan domain kedua ruas. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan domain ruas kiri (D₁) dan ruas kanan (D₂). 2. Bentuk domain bersama D = D₁ ∩ D₂. 3. Uji kesamaan secara aljabar untuk sebarang θ ∈ D, bukan hanya satu atau dua angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin²θ + cos²θ = 1 berlaku untuk semua θ ∈ ℝ, sehingga merupakan identitas. Sebaliknya, cos θ = 1 hanya benar untuk θ = 2kπ (k ∈ ℤ), sehingga merupakan persamaan bersyarat. Latihan: Tentukan apakah tan θ = sin θ / cos θ adalah identitas, dan sebutkan nilai θ yang dikecualikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas himpunan penyelesaian umum persamaan trigonometri yang dipelajari pada Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi logis bagi seluruh teknik verifikasi pada Bab 2 sampai Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua fungsi yang sama pada satu sudut uji pasti merupakan identitas.</p>
  </details>
  <details>
  <summary><h3>B. Irisan domain dan titik diskontinuitas pada identitas</h3></summary>
  <p><strong>Catatan:</strong> Menekankan pentingnya mencatat sudut yang membuat penyebut bernilai nol saat menyatakan identitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan domain valid suatu identitas trigonometri yang memuat tan, cot, sec, dan csc.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecualian cos θ = 0 untuk tan θ dan sec θ.</li>
    <li>Pengecualian sin θ = 0 untuk cot θ dan csc θ.</li>
    <li>Menjaga syarat domain tetap utuh setelah pencoretan faktor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat menyederhanakan ekspresi rasional seperti tan θ cos θ = sin θ, kesamaan identitas tetap dibatasi oleh syarat domain ekspresi awal, yaitu cos θ ≠ 0. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat seluruh pembagi sebelum melakukan substitusi atau pencoretan. 2. Susun syarat θ ≠ kπ atau θ ≠ π/2 + kπ sesuai fungsi. 3. Cantumkan syarat domain tersebut pada simpulan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin θ cot θ = cos θ berlaku hanya untuk sin θ ≠ 0 (θ ≠ kπ, k ∈ ℤ), meskipun ruas kanan cos θ terdefinisi di seluruh ℝ. Latihan: Tuliskan domain valid dari identitas csc θ tan θ = sec θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis limit di sekitar asimtot tegak yang menjadi materi kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan domain saat menyederhanakan bentuk pada Bab 6 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor sin θ/sin θ tanpa menyertakan syarat sin θ ≠ 0.</p>
  </details>
  <details>
  <summary><h3>C. Uji numerik sebagai penyangkal klaim identitas palsu</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan satu contoh penyangkal (counterexample) untuk membuktikan suatu klaim bukan identitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sudut istimewa yang efektif untuk menyangkal klaim identitas yang keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip logika: satu contoh penyangkal cukup menggugurkan klaim universal.</li>
    <li>Pemilihan sudut istimewa seperti 0, π/6, π/4, π/3, dan π/2.</li>
    <li>Keterbatasan uji numerik sebagai bukti positif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian numerik dengan substitusi sudut dapat membuktikan suatu persamaan bukan identitas bila kedua ruas berbeda, tetapi kecocokan pada beberapa sudut belum menjamin kebenaran untuk seluruh domain. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih sudut θ yang mudah dihitung dan berada di domain kedua ruas. 2. Evaluasi nilai eksak ruas kiri dan ruas kanan secara terpisah. 3. Jika berbeda, simpulkan bukan identitas; jika sama, lanjutkan bukti aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim sin(2θ) = 2 sin θ disangkal dengan θ = π/2: ruas kiri sin(π) = 0, ruas kanan 2 sin(π/2) = 2 ≠ 0. Latihan: Sanggah klaim cos(θ + π/4) = cos θ + cos(π/4) menggunakan θ = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian deduktif untuk menyatakan identitas benar secara universal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi langkah pemeriksaan cepat sebelum memulai verifikasi panjang di Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu rumus pasti benar hanya karena cocok pada θ = 0 dan θ = π.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi visual melalui kesimpitan grafik dua fungsi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kurva y = ruas kiri dan y = ruas kanan secara konseptual untuk menilai kesetaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tumpang-tindih dua grafik sebagai indikasi awal kesamaan identitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Plot simultan f(θ) dan g(θ) pada selang [−2π, 2π].</li>
    <li>Pengamatan lubang (removable discontinuity) pada ekspresi rasional.</li>
    <li>Keterbatasan resolusi piksel layar dalam membedakan perbedaan kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara grafis, identitas trigonometri ditunjukkan oleh dua kurva y = f(θ) dan y = g(θ) yang berimpit penuh di seluruh titik domain bersama. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan kedua fungsi f(θ) = LHS dan g(θ) = RHS. 2. Bandingkan nilai puncak, periode, dan titik potong sumbu. 3. Periksa kembali secara aljabar untuk memastikan tidak ada penyimpangan kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Grafik y = (1 − cos²θ)/sin θ berimpit dengan y = sin θ kecuali adanya lubang pada θ = kπ. Latihan: Jelaskan perbedaan visual antara grafik y = tan θ cot θ dan garis konstan y = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan prosedur pembuktian aljabar analitik pada penilaian formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali konsep grafik Buku 06–07 dengan verifikasi aljabar di Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan titik lubang pada grafik hasil penyederhanaan fungsi rasional.</p>
  </details>
  <details>
  <summary><h3>E. Hierarki aturan aljabar dan sifat fungsi trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Merangkum instrumen aljabar yang sah dipakai ketika memanipulasi ekspresi trigonometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih sifat aljabar yang tepat (distributif, pemfaktoran, sekawan) pada ekspresi trigonometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat distributif, komutatif, dan asosiatif pada bilangan real.</li>
    <li>Pola selisih kuadrat a² − b² = (a − b)(a + b).</li>
    <li>Penyamakan penyebut pecahan trigonometri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh identitas aljabar bilangan real tetap berlaku pada nilai-nilai fungsi trigonometri selama setiap ekspresi terdefinisi. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi struktur aljabar (faktor persekutuan, kuadrat sempurna, atau pecahan). 2. Terapkan rumus aljabar tanpa mengubah argumen sudut. 3. Sederhanakan hasil sebelum substitusi identitas lanjut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 − sin²θ = (1 − sin θ)(1 + sin θ) dan sin θ + sin θ cos θ = sin θ(1 + cos θ). Latihan: Faktorkan 4 sec²θ − 9 sebagai hasil kali dua binomial.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memanipulasi argumen di dalam fungsi secara linear seperti menganggap sin(a + b) = sin a + sin b.</p>
  <h4>Keterkaitan</h4>
  <p>Membekali keterampilan manipulasi untuk Bab 6 sampai Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik konstanta keluar dari argumen fungsi trigonometri.</p>
  </details>
  <details>
  <summary><h3>F. Peta jalan identitas fundamental menuju rumus lanjut</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi Buku 10 terhadap Buku 11 (jumlah-selisih), Buku 12 (sudut ganda), dan Buku 13 (hasil kali).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menempatkan delapan identitas dasar sebagai fondasi pembuktian rumus trigonometri lanjutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kelompok identitas dasar: kebalikan, hasil bagi, Pythagoras, dan genap-ganjil.</li>
    <li>Alur ketergantungan menuju identitas jumlah-selisih pada Buku 11.</li>
    <li>Keterkaitan dengan penyederhanaan integral dan persamaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas dasar (fundamental identities) merupakan tulang punggung transformasi ekspresi dalam trigonometri analitik maupun kalkulus. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan identitas ke dalam kebalikan, hasil bagi, Pythagoras, dan paritas. 2. Gunakan identitas dasar untuk menurunkan bentuk ekuivalen baru. 3. Tandai rumus yang menjadi prasyarat buku berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Identitas Pythagoras sin²θ + cos²θ = 1 bersama definisi tan θ = sin θ / cos θ langsung menurunkan 1 + tan²θ = sec²θ. Latihan: Kelompokkan sin(−θ) = −sin θ dan cot θ = 1/tan θ ke kategorinya masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus sudut ganda atau jumlah-selisih yang dibahas lengkap di Buku 11–12.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi kerangka menyeluruh bagi seluruh sisa bab Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal puluhan turunan terpisah tanpa memahami asal-usulnya dari identitas dasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Identitas Pythagoras dan Bentuk-Bentuk Ekuivalennya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan ketiga identitas Pythagoras secara langsung dari lingkaran satuan dan segitiga siku-siku, serta melatih penulisan ulang bentuk kuadrat untuk penyederhanaan dan verifikasi.</p>
  <details>
  <summary><h3>A. Penurunan sin²θ + cos²θ = 1 dari lingkaran satuan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas utama Pythagoras menggunakan persamaan lingkaran satuan x² + y² = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memaknai identitas sin²θ + cos²θ = 1 beserta konvensi penulisan pangkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan koordinat titik terminal (cos θ, sin θ) dengan x² + y² = 1.</li>
    <li>Konvensi notasi: sin²θ berarti (sin θ)², bukan sin(θ²).</li>
    <li>Keberlakuan untuk seluruh sudut real positif, negatif, maupun lebih dari 2π.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bilangan real θ, koordinat titik pada lingkaran satuan memenuhi x = cos θ dan y = sin θ, sehingga x² + y² = 1 menghasilkan cos²θ + sin²θ = 1. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Letakkan titik terminal P(x, y) pada lingkaran satuan. 2. Substitusi x = cos θ dan y = sin θ ke persamaan x² + y² = 1. 3. Gunakan sifat komutatif untuk menulis sin²θ + cos²θ = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk θ = π/6, sin²(π/6) + cos²(π/6) = (1/2)² + (√3/2)² = 1/4 + 3/4 = 1. Latihan: Verifikasi identitas utama pada θ = 2π/3 dan θ = −π/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik non-Euklides atau fungsi hiperbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi induk bagi dua identitas Pythagoras turunan di subbab 2.B dan 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sin²θ + cos²θ = 1 dengan argumen berbeda seperti sin²α + cos²β = 1.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan 1 + tan²θ = sec²θ dan syarat domainnya</h3></summary>
  <p><strong>Catatan:</strong> Membagi identitas utama dengan cos²θ disertai pencatatan syarat cos θ ≠ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan 1 + tan²θ = sec²θ serta menggunakannya pada penulisan ulang ekspresi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah pembagian tiap suku dengan cos²θ.</li>
    <li>Syarat domain: cos θ ≠ 0 atau θ ≠ π/2 + kπ.</li>
    <li>Bentuk ulang sec²θ − tan²θ = 1 dan tan²θ = sec²θ − 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan membagi sin²θ + cos²θ = 1 oleh cos²θ (syarat cos θ ≠ 0), diperoleh tan²θ + 1 = sec²θ atau 1 + tan²θ = sec²θ. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis sin²θ + cos²θ = 1. 2. Bagi seluruh suku dengan cos²θ dengan asumsi cos θ ≠ 0. 3. Substitusi sin θ/cos θ = tan θ dan 1/cos θ = sec θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk θ = π/3, 1 + tan²(π/3) = 1 + (√3)² = 4, dan sec²(π/3) = 2² = 4. Latihan: Nyatakan 5 sec²θ − 5 tan²θ dalam bentuk paling sederhana beserta syarat domainnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada sudut kuadran ganjil π/2 + kπ.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci pembahasan identitas yang melibatkan sekan pada Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda kuadrat atau menulis 1 + tan θ = sec θ.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan 1 + cot²θ = csc²θ dan syarat domainnya</h3></summary>
  <p><strong>Catatan:</strong> Membagi identitas utama dengan sin²θ disertai syarat sin θ ≠ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan 1 + cot²θ = csc²θ serta menghindari kekeliruan tanda saat memindah ruas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian dengan sin²θ untuk memperoleh 1 + cot²θ = csc²θ.</li>
    <li>Syarat domain: sin θ ≠ 0 atau θ ≠ kπ.</li>
    <li>Bentuk selisih kuadrat csc²θ − cot²θ = 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan membagi sin²θ + cos²θ = 1 oleh sin²θ (syarat sin θ ≠ 0), diperoleh 1 + cot²θ = csc²θ. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari sin²θ + cos²θ = 1. 2. Bagi kedua ruas dengan sin²θ (sin θ ≠ 0). 3. Terapkan cos θ/sin θ = cot θ dan 1/sin θ = csc θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = π/4, 1 + cot²(π/4) = 1 + 1 = 2, sama dengan csc²(π/4) = (√2)² = 2. Latihan: Sederhanakan csc²θ − 1 menjadi satu suku trigonometri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk kelipatan bulat dari π.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada penyederhanaan pecahan dan verifikasi di Bab 7 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan pengurangan sehingga menulis cot²θ − csc²θ = 1.</p>
  </details>
  <details>
  <summary><h3>D. Bentuk isolasi dan pemfaktoran selisih kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Mengubah identitas Pythagoras menjadi bentuk terisolasi untuk substitusi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan bentuk 1 − sin²θ, 1 − cos²θ, sec²θ − 1, dan csc²θ − 1 secara luwes.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi sin²θ = 1 − cos²θ = (1 − cos θ)(1 + cos θ).</li>
    <li>Isolasi cos²θ = 1 − sin²θ = (1 − sin θ)(1 + sin θ).</li>
    <li>Kegunaan bentuk selisih kuadrat pada penyederhanaan pecahan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan identitas selisih kuadrat, substitusi Pythagoras memungkinkan pencoretan faktor linear pada pembilang dan penyebut. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isolasi suku kuadrat pada salah satu ruas. 2. Uraikan selisih kuadrat menjadi dua faktor konjugat. 3. Periksa faktor persekutuan yang dapat disederhanakan dengan tetap mencatat syarat pembagi ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin²θ / (1 + cos θ) = (1 − cos²θ) / (1 + cos θ) = 1 − cos θ untuk cos θ ≠ −1. Latihan: Sederhanakan cos²θ / (1 − sin θ) beserta syarat domainnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah nilai bertanda dengan penarikan akar sembarangan tanpa tanda ±.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik konjugat yang diperdalam pada Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyederhanakan 1 − sin²θ menjadi (1 − sin θ)².</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi nilai fungsi lain dengan penentuan tanda kuadran</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan identitas Pythagoras untuk mencari rasio trigonometri lain saat satu rasio dan kuadran diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai eksak lima fungsi trigonometri lain secara konsisten dengan kuadran sudut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan tanda positif atau negatif berdasarkan kuadran.</li>
    <li>Perhitungan berantai dari sin atau cos menuju tan, cot, sec, csc.</li>
    <li>Verifikasi hasil menggunakan identitas kedua.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat menarik akar dari cos²θ = 1 − sin²θ, tanda ± ditentukan secara unik oleh kuadran tempat sisi terminal sudut θ berada. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi nilai rasio yang diketahui ke identitas Pythagoras. 2. Selesaikan untuk kuadrat rasio yang dicari. 3. Ambil akar dengan tanda sesuai kuadran θ, lalu hitung rasio kebalikan dan hasil baginya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sin θ = 3/5 dan θ di Kuadran II, maka cos²θ = 1 − 9/25 = 16/25 sehingga cos θ = −4/5 dan tan θ = −3/4. Latihan: Jika cos θ = −5/13 dan θ di Kuadran III, tentukan sin θ dan cot θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang aturan tanda kuadran dari nol karena telah dibahas di Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep kuadran Buku 04 dengan instrumen aljabar Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil akar positif saja tanpa memeriksa kuadran yang diminta soal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Identitas Kebalikan (Resiprokal) dan Batas Pembagian Nol</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pasangan fungsi kebalikan sin–csc, cos–sec, dan tan–cot, cara mengubah ekspresi resiprokal ke bentuk dasar, serta pencegahan kesalahan konsep antara kebalikan perkalian dan fungsi invers.</p>
  <details>
  <summary><h3>A. Enam rumus identitas kebalikan dan pasangannya</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ketiga pasangan fungsi resiprokal beserta syarat penyebut tidak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan menggunakan keenam identitas resiprokal secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan sin θ = 1/csc θ dan csc θ = 1/sin θ.</li>
    <li>Pasangan cos θ = 1/sec θ dan sec θ = 1/cos θ.</li>
    <li>Pasangan tan θ = 1/cot θ dan cot θ = 1/tan θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas kebalikan menyatakan hubungan resiprokal perkalian antara tiga fungsi utama dan tiga fungsi kebalikannya pada titik-titik yang terdefinisi. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi pasangan resiprokal (sin↔csc, cos↔sec, tan↔cot). 2. Ganti fungsi sekunder dengan bentuk 1/(fungsi utama). 3. Pastikan penyebut tidak bernilai nol pada domain yang diuji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sin θ = 2/7, maka csc θ = 7/2; jika tan θ = −3/4, maka cot θ = −4/3. Latihan: Sederhanakan hasil kali sin θ · cos θ · csc θ · sec θ beserta syarat domainnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat periodisitas atau asimtot grafik resiprokal yang menjadi ranah Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Bekerja beriringan dengan identitas hasil bagi pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasangkan sin dengan sec atau cos dengan csc.</p>
  </details>
  <details>
  <summary><h3>B. Pembedaan tegas antara kebalikan perkalian dan fungsi invers</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah tafsir notasi sin⁻¹θ dengan (sin θ)⁻¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan 1/sin θ (kosekan) dari arcsin θ (invers trigonometri).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna (sin θ)⁻¹ = 1/sin θ = csc θ.</li>
    <li>Makna sin⁻¹(x) = arcsin(x) sebagai sudut yang sinusnya x.</li>
    <li>Uji nilai numerik untuk melihat perbedaan keduanya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi sin⁻¹(x) melambangkan fungsi invers (sudut), bukan kebalikan aljabar 1/sin(x) = csc(x). Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa letak pangkat −1: di luar tanda kurung berarti resiprokal perkalian. 2. Jika pangkat −1 melekat langsung pada nama fungsi, tafsirkan sebagai fungsi invers. 3. Hindari menulis csc θ sebagai sin⁻¹θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk θ = π/6, csc(π/6) = 1/(1/2) = 2, sedangkan arcsin(1/2) = π/6 ≈ 0,5236. Latihan: Hitung nilai (cos(π/3))⁻¹ dan bandingkan dengan arccos(1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas domain dan rentang fungsi invers trigonometri secara mendalam (milik Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan notasi fatal pada verifikasi dan perhitungan kalkulator.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 1/tan θ = tan⁻¹θ.</p>
  </details>
  <details>
  <summary><h3>C. Penyederhanaan hasil kali silang pasangan resiprokal</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan bentuk perkalian sin θ csc θ = 1, cos θ sec θ = 1, dan tan θ cot θ = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali pasangan resiprokal yang langsung mereduksi menjadi 1 dalam ekspresi panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat perkalian resiprokal f(θ) · (1/f(θ)) = 1.</li>
    <li>Aplikasi pada ekspansi binomial seperti (tan θ + cot θ)².</li>
    <li>Pencatatan syarat tidak ada faktor nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selama keduanya terdefinisi, hasil kali setiap fungsi trigonometri dengan kebalikannya selalu bernilai tepat 1. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan faktor-faktor yang saling berkebalikan. 2. Ganti setiap pasangan yang valid dengan angka 1. 3. Catat syarat domain bahwa tidak ada penyebut yang nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (tan θ + cot θ)² = tan²θ + 2 tan θ cot θ + cot²θ = tan²θ + 2 + cot²θ untuk θ ≠ kπ/2. Latihan: Jabarkan dan sederhanakan (sin θ + csc θ)².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada titik tempat salah satu fungsi tidak terdefinisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan jalan pintas efisien saat menjabarkan kuadrat pada Bab 6 dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tan(π/2) · cot(π/2) = 1 padahal tan(π/2) tidak terdefinisi.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi pecahan bertingkat dengan identitas kebalikan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah ekspresi pecahan kompleks yang memuat csc, sec, atau cot menjadi pecahan tunggal sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan pecahan majemuk berisi fungsi kebalikan tanpa kehilangan syarat domain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi seluruh fungsi sekunder ke sin, cos, atau tan.</li>
    <li>Perkalian pembilang dan penyebut dengan KPK penyebut dalam.</li>
    <li>Pemeriksaan faktor yang dapat dicoret.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pecahan majemuk trigonometri dapat disederhanakan dengan mengalikan pembilang dan penyebut oleh kelipatan persekutuan terkecil (KPK) penyebut kecilnya. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti csc θ, sec θ, dan cot θ dengan bentuk pecahannya. 2. Tentukan KPK dari semua penyebut di dalam pembilang dan penyebut. 3. Kalikan pembilang dan penyebut utama dengan KPK tersebut lalu sederhanakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + 1/cos θ) / (1/cos θ) = (cos θ + 1) / 1 = 1 + cos θ untuk cos θ ≠ 0. Latihan: Sederhanakan (csc θ − 1) / (csc θ + 1) menjadi bentuk yang hanya memuat sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pecahan kontinu tak berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung teknik konversi ke sinus-kosinus pada Bab 4 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi hanya sebagian suku saat mengalikan dengan KPK.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi nilai resiprokal mendekati titik pembagian nol</h3></summary>
  <p><strong>Catatan:</strong> Menyadari perilaku nilai besar tak terbatas di sekitar sudut yang membuat penyebut bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi mengapa resiprokal tidak terdefinisi tepat pada nol dari fungsi utamanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perilaku 1/sin θ saat θ mendekati 0 atau π.</li>
    <li>Perilaku 1/cos θ saat θ mendekati π/2 atau 3π/2.</li>
    <li>Hubungan domain resiprokal dengan batas kelayakan identitas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika fungsi utama mendekati nol, kebalikannya membesar tanpa batas sehingga identitas resiprokal kehilangan definisi tepat pada titik nol tersebut. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi nilai θ yang menyebabkan penyebut sama dengan 0. 2. Amati nilai rasio di dekat titik tersebut dari kiri dan kanan. 3. Pastikan titik singular selalu dikeluarkan dari himpunan definisi identitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk θ = 0,01 rad, sin(0,01) ≈ 0,0100 sehingga csc(0,01) ≈ 100,00; tepat di θ = 0, csc(0) tidak terdefinisi. Latihan: Hitung perkiraan sec(1,56) menggunakan cos(1,56) ≈ 0,0108.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan pembuktian limit ε–δ formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian domain ketika menyusun bukti bertahap di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 1/0 = 0 atau memperlakukan tak hingga sebagai bilangan real biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Identitas Hasil Bagi dan Strategi Ubah ke Sinus–Kosinus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan identitas hasil bagi tan θ = sin θ / cos θ dan cot θ = cos θ / sin θ serta strategi universal mengubah seluruh fungsi trigonometri menjadi kombinasi sinus dan kosinus.</p>
  <details>
  <summary><h3>A. Penurunan identitas hasil bagi tan θ dan cot θ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk rasio sinus dan kosinus dari definisi lingkaran satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan tan θ dan cot θ dalam sinus dan kosinus beserta syarat domain masing-masing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi tan θ = y/x = sin θ/cos θ (cos θ ≠ 0).</li>
    <li>Definisi cot θ = x/y = cos θ/sin θ (sin θ ≠ 0).</li>
    <li>Keselarasan dengan identitas resiprokal tan θ = 1/cot θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas hasil bagi menyatakan bahwa tangen adalah rasio sinus terhadap kosinus (cos θ ≠ 0) dan kotangen adalah rasio kosinus terhadap sinus (sin θ ≠ 0). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan koordinat lingkaran satuan x = cos θ dan y = sin θ. 2. Substitusi ke definisi tan θ = y/x dan cot θ = x/y. 3. Cantumkan syarat penyebut tidak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = π/3, tan(π/3) = (√3/2)/(1/2) = √3 dan cot(π/3) = (1/2)/(√3/2) = √3/3. Latihan: Hitung tan(5π/6) dan cot(5π/6) langsung dari nilai sinus dan kosinusnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpretasi kemiringan garis pada bidang kartesius secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat terpenting untuk strategi konversi universal pada subbab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar pembilang dan penyebut dengan menulis tan θ = cos θ / sin θ.</p>
  </details>
  <details>
  <summary><h3>B. Strategi universal konversi ke sinus dan kosinus</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan algoritma aman untuk mengubah ekspresi campuran menjadi hanya memuat sin dan cos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan sebarang ekspresi trigonometri dasar ke dalam bentuk sinus dan kosinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian serentak tan, cot, sec, dan csc.</li>
    <li>Pengurangan jumlah nama fungsi dari enam menjadi dua.</li>
    <li>Kapan strategi ini lebih lambat dibanding identitas Pythagoras langsung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila langkah pemfaktoran atau substitusi identitas langsung belum terlihat, mengubah seluruh suku menjadi sinus dan kosinus merupakan strategi paling andal untuk membuka jalan penyederhanaan. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti tan θ → sin θ/cos θ, cot θ → cos θ/sin θ, sec θ → 1/cos θ, csc θ → 1/sin θ. 2. Sederhanakan hasil kali dan jumlah pecahan. 3. Gunakan sin²θ + cos²θ = 1 bila muncul jumlah kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: csc θ · cos θ · tan θ = (1/sin θ)(cos θ)(sin θ/cos θ) = 1 untuk sin θ ≠ 0 dan cos θ ≠ 0. Latihan: Ubah sec θ − cos θ ke dalam sinus dan kosinus lalu sederhanakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak digunakan secara membuta bila identitas seperti sec²θ − tan²θ = 1 sudah langsung dikenali.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik cadangan utama saat memverifikasi identitas rumit di Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyederhanakan penjumlahan pecahan berbeda penyebut setelah konversi.</p>
  </details>
  <details>
  <summary><h3>C. Penyederhanaan jumlah dan selisih tan θ ± cot θ</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tangen dan kotangen menjadi pecahan tunggal berpenyebut sin θ cos θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan tan θ + cot θ = sec θ csc θ dan menyederhanakan bentuk selisihnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyamakan penyebut menuju sin θ cos θ.</li>
    <li>Penerapan sin²θ + cos²θ = 1 pada pembilang.</li>
    <li>Pengenalan selisih sin²θ − cos²θ pada tan θ − cot θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Melalui identitas hasil bagi dan Pythagoras, jumlah tan θ + cot θ menyatu menjadi 1/(sin θ cos θ) = sec θ csc θ pada domain sin θ cos θ ≠ 0. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis tan θ + cot θ = sin θ/cos θ + cos θ/sin θ. 2. Samakan penyebut menjadi sin θ cos θ sehingga pembilang menjadi sin²θ + cos²θ. 3. Ganti pembilang dengan 1 dan pisahkan menjadi (1/cos θ)(1/sin θ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = π/4, tan(π/4) + cot(π/4) = 1 + 1 = 2, sama dengan sec(π/4)csc(π/4) = √2 · √2 = 2. Latihan: Buktikan bahwa tan θ − cot θ = (sin²θ − cos²θ)/(sin θ cos θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah menjadi sudut ganda (2/sin 2θ) yang dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan penjumlahan pecahan trigonometri untuk Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan pembilang dengan pembilang dan penyebut dengan penyebut.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan efisiensi: jalur langsung vs jalur sinus–kosinus</h3></summary>
  <p><strong>Catatan:</strong> Melatih pertimbangan strategis agar bukti lebih ringkas dan rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara identitas Pythagoras langsung dan konversi ke sinus-kosinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan jalur langsung pada ekspresi berpasangan (sec–tan, csc–cot).</li>
    <li>Keunggulan jalur sinus-kosinus pada campuran fungsi berbeda keluarga.</li>
    <li>Kriteria kesederhanaan dan kejelasan bukti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu identitas sering kali memiliki lebih dari satu jalur pembuktian yang sama sahnya; memilih jalur yang mempertahankan keluarga fungsi yang sama biasanya jauh lebih ringkas. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati apakah kedua ruas berbagi keluarga fungsi (misalnya sec dan tan). 2. Jika ya, dahulukan 1 + tan²θ = sec²θ. 3. Jika campur aduk, ubah ke sinus dan kosinus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (sec²θ − 1)/tan θ langsung menjadi tan²θ/tan θ = tan θ (2 langkah), jauh lebih ringkas daripada konversi ke sin–cos. Latihan: Selesaikan (csc²θ − cot²θ) / sin θ dengan kedua metode dan bandingkan jumlah langkahnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaksakan satu metode tunggal bila metode lain lebih mudah dibaca.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kepekaan pemilihan strategi sebelum masuk ke Bab 7 (verifikasi ruas kiri).</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu mengonversi ekspresi sederhana ke sin–cos sehingga rawan salah hitung pecahan.</p>
  </details>
  <details>
  <summary><h3>E. Kasus rasio sinus dan kosinus dalam bentuk akar dan parameter</h3></summary>
  <p><strong>Catatan:</strong> Menangani ekspresi aljabar yang menyamakan tan θ dengan rasio parameter tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi bentuk homogen derajat sama dalam sin dan cos menggunakan tan θ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik membagi pembilang dan penyebut dengan cos θ.</li>
    <li>Transformasi (a sin θ + b cos θ)/(c sin θ + d cos θ).</li>
    <li>Syarat pembagian cos θ ≠ 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk rasional homogen dalam sinus dan kosinus dapat direduksi langsung menjadi fungsi linear dari tan θ dengan membagi pembilang dan penyebut oleh cos θ. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan setiap suku pada pembilang dan penyebut memiliki derajat sama dalam sin dan cos. 2. Bagi seluruh suku dengan cos θ (syarat cos θ ≠ 0). 3. Substitusi nilai tan θ yang diketahui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tan θ = 2, maka (3 sin θ + cos θ)/(sin θ − cos θ) = (3 tan θ + 1)/(tan θ − 1) = (6 + 1)/(2 − 1) = 7. Latihan: Hitung nilai (sin θ + 4 cos θ)/(2 sin θ − 3 cos θ) bila tan θ = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk ekspresi non-homogen seperti (sin θ + 1)/cos θ.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan praktis identitas hasil bagi pada soal evaluasi cepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi pembilang dengan cos θ tetapi lupa membagi seluruh suku pada penyebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Identitas Negatif (Genap–Ganjil) dan Simetri Lingkaran Satuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sifat paritas keenam fungsi trigonometri terhadap pergantian θ menjadi −θ beserta penerapannya untuk menyederhanakan ekspresi sudut negatif.</p>
  <details>
  <summary><h3>A. Klasifikasi fungsi genap dan ganjil pada trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan cos(−θ) = cos θ dan sin(−θ) = −sin θ dari pencerminan titik terhadap sumbu-x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan keenam fungsi trigonometri ke dalam fungsi genap atau ganjil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi genap: cos(−θ) = cos θ dan sec(−θ) = sec θ.</li>
    <li>Fungsi ganjil: sin(−θ) = −sin θ, csc(−θ) = −csc θ, tan(−θ) = −tan θ, cot(−θ) = −cot θ.</li>
    <li>Simetri grafik terhadap sumbu-y (genap) dan titik asal (ganjil).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena pencerminan titik (cos θ, sin θ) terhadap sumbu-x menghasilkan (cos θ, −sin θ), kosinus dan sekan bersifat genap, sedangkan empat fungsi lainnya bersifat ganjil. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa fungsi yang mengalami input negatif. 2. Untuk cos dan sec, hilangkan tanda minus pada argumen. 3. Untuk sin, csc, tan, dan cot, keluarkan tanda minus ke depan fungsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos(−π/3) = cos(π/3) = 1/2, sedangkan sin(−π/3) = −sin(π/3) = −√3/2. Latihan: Sederhanakan tan(−θ) + cot(−θ) + sec(−θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat simetri pergeseran π atau π/2 (dibahas pada Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi delapan identitas fundamental sebelum masuk ke Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap cos(−θ) = −cos θ karena menyamaratakan aturan fungsi ganjil.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian paritas tan, cot, sec, dan csc secara aljabar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan paritas empat fungsi lain dari paritas sinus dan kosinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat genap-ganjil tan, cot, sec, dan csc memakai identitas hasil bagi dan kebalikan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>tan(−θ) = sin(−θ)/cos(−θ) = −sin θ/cos θ = −tan θ.</li>
    <li>sec(−θ) = 1/cos(−θ) = 1/cos θ = sec θ.</li>
    <li>cot(−θ) = −cot θ dan csc(−θ) = −csc θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat paritas tangen, kotangen, sekan, dan kosekan merupakan konsekuensi langsung dari identitas hasil bagi dan kebalikan terhadap sinus dan kosinus. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis fungsi dengan argumen −θ ke dalam bentuk sinus atau kosinus. 2. Terapkan sin(−θ) = −sin θ dan cos(−θ) = cos θ. 3. Kembalikan ke fungsi asal dan simpulkan paritasnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: csc(−θ) = 1/sin(−θ) = 1/(−sin θ) = −1/sin θ = −csc θ (ganjil). Latihan: Buktikan secara lengkap bahwa cot(−θ) = −cot θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paritas fungsi invers trigonometri (milik Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh pertama pembuktian deduktif singkat berbasis identitas dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan dalil tanpa menurunkan langkah perantara dari sinus dan kosinus.</p>
  </details>
  <details>
  <summary><h3>C. Penyederhanaan ekspresi yang memuat argumen (−θ) dan kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Mengolah kombinasi pangkat genap dan ganjil dari fungsi berargumen negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tanda akhir dari ekspresi seperti sin²(−θ), tan³(−θ), dan sec²(−θ).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh kuadrat: sin²(−θ) = (−sin θ)² = sin²θ.</li>
    <li>Pengaruh pangkat ganjil: tan³(−θ) = (−tan θ)³ = −tan³θ.</li>
    <li>Eliminasi tanda negatif argumen sebagai langkah awal verifikasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi ganjil berpangkat genap, tanda negatif saling meniadakan sehingga f²(−θ) = f²(θ). Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Keluarkan atau hilangkan tanda minus dari dalam argumen terlebih dahulu. 2. Terapkan pangkat di luar tanda kurung. 3. Lanjutkan penyederhanaan dengan identitas Pythagoras bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin²(−θ) + cos²(−θ) = (−sin θ)² + (cos θ)² = sin²θ + cos²θ = 1. Latihan: Sederhanakan csc(−θ) · tan(−θ) · cos(−θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah argumen berbentuk (a − θ) menjadi −θ tanpa menggunakan identitas selisih (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa menghadapi soal verifikasi campuran argumen negatif pada Bab 7 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sin²(−θ) = −sin²θ.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan paritas untuk menguji sifat genap-ganjil fungsi gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah hasil kali atau jumlah fungsi trigonometri bersifat genap, ganjil, atau bukan keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji paritas fungsi gabungan h(θ) dengan mengevaluasi h(−θ).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji genap: h(−θ) = h(θ).</li>
    <li>Uji ganjil: h(−θ) = −h(θ).</li>
    <li>Contoh fungsi yang tidak genap maupun ganjil seperti sin θ + cos θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu fungsi gabungan h(θ) dikatakan genap jika h(−θ) = h(θ) untuk setiap θ di domainnya, dan ganjil jika h(−θ) = −h(θ). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi −θ menggantikan setiap θ pada h(θ). 2. Sederhanakan memakai identitas paritas dasar. 3. Bandingkan hasil akhir dengan h(θ) dan −h(θ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk h(θ) = θ sin θ, h(−θ) = (−θ)(−sin θ) = θ sin θ = h(θ), sehingga h genap. Latihan: Uji apakah g(θ) = tan θ + sin θ genap, ganjil, atau tidak keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi sembarang fungsi menjadi bagian genap dan ganjil secara lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan aljabar identitas dengan sifat simetri grafik Buku 06–07.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan jumlah fungsi genap dan ganjil tetap memiliki salah satu paritas.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi cepat identitas berargumen (−x) pada verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pembersihan tanda negatif argumen sebagai langkah pembuka pembuktian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merapikan ruas berargumen negatif agar seragam dengan ruas berargumen positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyeragaman argumen sebelum operasi pecahan.</li>
    <li>Verifikasi contoh klasik sin(−θ) sec(−θ) cot(−θ) = 1.</li>
    <li>Pengecekan tanda hasil akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyeragamkan semua argumen menjadi positif di awal pembuktian mencegah kesalahan tanda berantai pada langkah-langkah aljabar selanjutnya. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi suku dengan argumen −θ. 2. Terapkan identitas genap-ganjil untuk mengubah semuanya menjadi θ. 3. Baru lakukan konversi hasil bagi atau Pythagoras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(−θ) sec(−θ) cot(−θ) = (−sin θ)(sec θ)(−cot θ) = sin θ · (1/cos θ) · (cos θ/sin θ) = 1. Latihan: Buktikan bahwa (1 − cos(−θ))(1 + cos(−θ)) = sin²(−θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identitas pencerminan (π − θ) yang dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok identitas dasar sebelum beralih ke teknik manipulasi pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencoret fungsi berargumen −θ dengan fungsi berargumen θ secara langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menyederhanakan Bentuk Trigonometri Secara Sistematis</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih alur kerja penyederhanaan ekspresi trigonometri menggunakan pemfaktoran, penyamaan penyebut, perkalian sekawan, dan substitusi identitas fundamental.</p>
  <details>
  <summary><h3>A. Memfaktorkan faktor persekutuan terbesar (FPB) trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Mengeluarkan faktor fungsi yang sama untuk mengungkap identitas Pythagoras atau pembatalan faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan FPB dari suku-suku trigonometri hingga mencapai bentuk paling ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan faktor sama seperti sin θ atau tan θ.</li>
    <li>Contoh bentuk sin θ cos²θ + sin³θ = sin θ.</li>
    <li>Kewaspadaan terhadap tanda negatif saat memfaktorkan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teknik pemfaktoran aljabar seperti mengeluarkan faktor persekutuan sering kali langsung memunculkan identitas Pythagoras yang menyederhanakan ekspresi secara drastis. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari faktor trigonometri yang muncul di seluruh suku. 2. Keluarkan FPB tersebut di depan tanda kurung. 3. Sederhanakan ekspresi di dalam kurung memakai identitas fundamental.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin θ − sin θ cos²θ = sin θ(1 − cos²θ) = sin θ · sin²θ = sin³θ. Latihan: Sederhanakan cos³θ + cos θ sin²θ dengan memfaktorkan cos θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan pemfaktoran untuk mencari akar persamaan (dibahas di Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik pertama dalam kotak perkakas penyederhanaan Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengeluarkan faktor tetapi lupa menyisakan angka 1 pada suku yang identik dengan FPB.</p>
  </details>
  <details>
  <summary><h3>B. Pemfaktoran trinomial kuadrat dalam satu fungsi</h3></summary>
  <p><strong>Catatan:</strong> Memfaktorkan bentuk kuadrat seperti 2 sin²θ − sin θ − 1 atau sec⁴θ − tan⁴θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperlakukan fungsi trigonometri sebagai variabel substitusi sementara u.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi mental u = sin θ atau u = cos θ.</li>
    <li>Pemfaktoran trinomial kuadrat dan selisih pangkat empat.</li>
    <li>Pengembalian variabel u ke fungsi trigonometri awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi trigonometri berstruktur polinomial dapat difaktorkan dengan substitusi aljabar sementara sebelum identitas trigonometri diterapkan. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan substitusi sementara (misalnya u = cos θ). 2. Faktorkan polinomial dalam u. 3. Kembalikan u ke fungsi semula dan periksa apakah faktor dapat disederhanakan lagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (sec⁴θ − tan⁴θ) = (sec²θ − tan²θ)(sec²θ + tan²θ) = 1 · (sec²θ + tan²θ) = sec²θ + tan²θ. Latihan: Sederhanakan (sin²θ − 1)/(sin θ − 1) untuk sin θ ≠ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus kuadrat ABC untuk solusi numerik persamaan (Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa untuk teknik verifikasi pecahan di Bab 7 dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru memfaktorkan sin²θ + cos²θ sebagai (sin θ + cos θ)².</p>
  </details>
  <details>
  <summary><h3>C. Menyamakan penyebut pecahan trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua pecahan berbeda penyebut menjadi satu pecahan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan atau mengurangkan pecahan trigonometri dengan penyebut binomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan KPK penyebut (misalnya (1 + sin θ)(1 − sin θ)).</li>
    <li>Munculnya identitas Pythagoras pada penyebut atau pembilang.</li>
    <li>Penggunaan tanda kurung saat mengurangkan pembilang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menjumlahkan dua pecahan yang penyebutnya berupa sekawan seperti 1 + cos θ dan 1 − cos θ otomatis membentuk identitas Pythagoras 1 − cos²θ = sin²θ di penyebut. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan masing-masing pecahan dengan penyebut lawannya. 2. Gabungkan pembilang di atas satu penyebut bersama. 3. Sederhanakan pembilang dan penyebut menggunakan identitas Pythagoras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(1 + cos θ) + 1/(1 − cos θ) = (1 − cos θ + 1 + cos θ)/(1 − cos²θ) = 2/sin²θ = 2 csc²θ. Latihan: Gabungkan dan sederhanakan cos θ/(1 + sin θ) + tan θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan dekomposisi pecahan parsial kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik sentral pada latihan verifikasi Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mendistribusikan tanda minus ke seluruh suku pembilang kedua.</p>
  </details>
  <details>
  <summary><h3>D. Perkalian dengan bentuk sekawan (konjugat)</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan pembilang dan penyebut dengan sekawan binomial untuk memicu identitas Pythagoras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah bentuk 1/(1 − cos θ) atau sin θ/(1 + cos θ) memakai konjugat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan konjugat (1 + sin θ) ↔ (1 − sin θ) dan (sec θ + 1) ↔ (sec θ − 1).</li>
    <li>Tujuan mengubah penyebut binomial menjadi satu suku kuadrat.</li>
    <li>Penggunaan untuk menghilangkan penyebut binomial pada bukti.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian dengan bentuk konjugat (a + b)(a − b) = a² − b² menghasilkan ekspresi kuadrat yang dapat segera diganti oleh identitas Pythagoras. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi binomial seperti 1 − sin θ. 2. Kalikan pembilang dan penyebut dengan konjugatnya (1 + sin θ)/(1 + sin θ). 3. Ubah penyebut menjadi cos²θ lalu pecah atau sederhanakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos θ/(1 + sin θ) = [cos θ(1 − sin θ)]/(1 − sin²θ) = [cos θ(1 − sin θ)]/cos²θ = (1 − sin θ)/cos θ. Latihan: Buktikan bahwa sin θ/(1 − cos θ) = (1 + cos θ)/sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah nilai ekspresi karena selalu mengalikan dengan pecahan bernilai 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik favorit saat memverifikasi identitas pecahan pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan penyebut dengan sekawan tetapi lupa mengalikan pembilang.</p>
  </details>
  <details>
  <summary><h3>E. Memecah pecahan tunggal menjadi beberapa suku</h3></summary>
  <p><strong>Catatan:</strong> Kebalikan dari penyamaan penyebut: membagi setiap suku pembilang oleh penyebut monomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah (a + b)/c menjadi a/c + b/c untuk memunculkan identitas dasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat pemecahan: penyebut berupa monomial atau dipertahankan utuh.</li>
    <li>Larangan memecah penyebut binomial a/(b + c) ≠ a/b + a/c.</li>
    <li>Aplikasi pada bentuk (1 + sin θ)/cos θ = sec θ + tan θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika penyebut hanya terdiri dari satu suku, memecah pecahan menjadi jumlah pecahan terpisah sering kali langsung menampilkan bentuk kebalikan dan hasil bagi. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan penyebut berupa satu suku (monomial). 2. Pisahkan pembilang menjadi beberapa pecahan berpenyebut sama. 3. Sederhanakan tiap pecahan secara mandiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (cos θ + sin θ)/cos θ = cos θ/cos θ + sin θ/cos θ = 1 + tan θ untuk cos θ ≠ 0. Latihan: Pecah dan sederhanakan (1 − cos²θ)/sin θ serta (csc θ − sin θ)/sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk penjumlahan atau pengurangan di posisi penyebut.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat membantu saat target ruas kanan berbentuk jumlah dua fungsi (misal sec θ + tan θ).</p>
  <h4>Kesalahan umum</h4>
  <p>Memecah sin θ/(1 + cos θ) menjadi sin θ/1 + sin θ/cos θ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Teknik Verifikasi Identitas dari Satu Ruas (Ruas Kiri)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan standar baku verifikasi satu ruas: memulai dari ruas yang lebih kompleks dan memanipulasinya langkah demi langkah hingga tepat sama dengan ruas lainnya tanpa melintasi tanda sama dengan.</p>
  <details>
  <summary><h3>A. Prinsip emas verifikasi satu ruas (tidak memindah suku)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bukti identitas tidak boleh memperlakukan pernyataan yang belum terbukti sebagai benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun bukti identitas satu arah yang sah secara logika deduktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan logis: menghindari penalaran melingkar (circular reasoning).</li>
    <li>Memulai dari ruas yang lebih rumit (biasanya LHS).</li>
    <li>Menjaga format rantai kesamaan vertikal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memverifikasi identitas harus dimulai dari satu ruas dan diubah menggunakan identitas yang sudah sah hingga menghasilkan ruas lainnya, tanpa memindahkan suku melintasi tanda sama dengan. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih ruas yang lebih rumit (LHS atau RHS). 2. Tulis kembali ruas tersebut tanpa menyalin tanda sama dengan ke ruas target. 3. Ubah secara bertahap dengan justifikasi di tiap baris hingga mencapai ruas target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Verifikasi tan θ cos θ = sin θ. Mulai LHS = tan θ cos θ = (sin θ/cos θ)·cos θ = sin θ = RHS (terbukti, cos θ ≠ 0). Latihan: Verifikasi sec θ cot θ = csc θ dengan aturan satu ruas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji kebenaran dengan menguadratkan kedua ruas persamaan awal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aturan disiplin utama bagi Bab 8, Bab 11, dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan silang kedua ruas seolah-olah kesamaan yang sedang dibuktikan sudah pasti benar.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria memilih ruas yang lebih kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah lebih menguntungkan memulai dari ruas kiri atau ruas kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik awal tercepat pada sebarang soal verifikasi identitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruas berisi pecahan majemuk lebih mudah disederhanakan daripada satu fungsi tunggal.</li>
    <li>Ruas berisi fungsi tan, cot, sec, csc memberi lebih banyak pilihan substitusi.</li>
    <li>Boleh memulai dari ruas kanan selama tetap satu arah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Umumnya jauh lebih mudah menyederhanakan ekspresi yang lebih kompleks daripada mengembangkan ekspresi sederhana menjadi bentuk rumit. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan banyaknya suku, pecahan, dan fungsi sekunder pada LHS dan RHS. 2. Pilih ruas yang memiliki lebih banyak struktur aljabar. 3. Tetapkan ruas yang tersisa sebagai kompas target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada cos θ = 1/sec θ, atau pada sin θ = (1 − cos²θ) csc θ, memulai dari ruas kanan (RHS) jauh lebih singkat karena langsung menjadi sin²θ · (1/sin θ) = sin θ = LHS. Latihan: Tentukan ruas awal terbaik untuk membuktikan 2 tan θ sec θ = 2 sin θ/(1 − sin²θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada kewajiban kaku harus selalu mulai dari kiri bila kanan jelas lebih kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat penulisan bukti yang rapi pada Bab 11 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan diri mengembangkan angka 1 atau sin θ menuju pecahan bertingkat.</p>
  </details>
  <details>
  <summary><h3>C. Membaca target ruas lain sebagai kompas strategi</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan pilihan substitusi berdasarkan fungsi apa yang ada di ruas tujuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih identitas perantara yang tepat agar mengarah langsung ke fungsi target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika target hanya memuat sin θ, ubah cos²θ menjadi 1 − sin²θ.</li>
    <li>Jika target berupa jumlah dua suku, pertimbangkan memecah pecahan.</li>
    <li>Jika target berupa pecahan tunggal, pertimbangkan menyamakan penyebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu perhatikan fungsi dan struktur yang muncul pada ekspresi tujuan agar setiap substitusi yang dipilih mendekatkan bentuk ke hasil akhir. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati jenis fungsi di ruas target (misal hanya cos θ). 2. Eliminasi fungsi yang tidak muncul di target menggunakan identitas dasar. 3. Sesuaikan bentuk pecahan dengan target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuktikan sec²θ − 1 = sin²θ/cos²θ, ganti sec²θ − 1 dengan tan²θ lalu (sin θ/cos θ)² = sin²θ/cos²θ = RHS. Latihan: Verifikasi (1 − sin²θ)/cos θ = cos θ sambil mengarahkan semua ke cos.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaksakan substitusi yang menambah fungsi baru yang tidak diminta target.</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi langkah buntu pada soal verifikasi tingkat menengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah ekspresi secara acak tanpa mengecek bentuk ruas tujuan.</p>
  </details>
  <details>
  <summary><h3>D. Format penulisan bukti vertikal yang terbaca dan ketat</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan penyajian langkah bukti lengkap dengan alasan di samping kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bukti identitas yang jernih, terstruktur, dan mudah diaudit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu transformasi utama per baris.</li>
    <li>Label justifikasi: (Identitas Pythagoras), (Hasil Bagi), (Pemfaktoran).</li>
    <li>Penutup tegas 'terbukti' beserta syarat domain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menuliskan satu perubahan jelas pada setiap baris beserta alasan identitasnya memudahkan pelacakan kesalahan dan memenuhi standar penulisan bukti matematis. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis baris pertama 'LHS = ...'. 2. Di setiap baris baru, tulis '=' sejajar vertikal dan cantumkan identitas yang dipakai. 3. Akhiri dengan '= RHS (terbukti untuk ...)' sesuai domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LHS = cot θ / csc θ = (cos θ/sin θ) / (1/sin θ) [Hasil bagi &amp; kebalikan] = (cos θ/sin θ)·(sin θ/1) [Pembagian pecahan] = cos θ [Penyederhanaan, sin θ ≠ 0] = RHS. Latihan: Tulis ulang bukti cos²θ(1 + tan²θ) = 1 dalam format vertikal berjustifikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggabungkan tiga langkah tersembunyi ke dalam satu baris.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi format resmi untuk penyusunan bukti bertahap di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis panah implikasi (⇒) sembarangan di tempat tanda sama dengan (=).</p>
  </details>
  <details>
  <summary><h3>E. Contoh lengkap verifikasi bertingkat dengan kombinasi teknik</h3></summary>
  <p><strong>Catatan:</strong> Memadukan konversi, penyamaan penyebut, dan Pythagoras dalam satu bukti satu ruas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan verifikasi identitas yang memerlukan 4–6 langkah berurutan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan strategi pada ekspresi bertingkat.</li>
    <li>Pemeriksaan syarat domain di setiap langkah pembagian.</li>
    <li>Pengecekan balik dengan sudut uji θ = π/4.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal verifikasi yang kompleks umumnya terselesaikan dengan menggabungkan secara berurutan dua atau tiga teknik dasar seperti pemfaktoran, konversi ke sin–cos, dan identitas Pythagoras. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari LHS. 2. Gunakan teknik pertama yang paling jelas (misal samakan penyebut atau konjugat). 3. Terapkan Pythagoras lalu sederhanakan ke RHS dan cek satu sudut uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Verifikasi (sin θ)/(1 + cos θ) + (1 + cos θ)/(sin θ) = 2 csc θ. LHS = [sin²θ + (1 + cos θ)²] / [sin θ(1 + cos θ)] = [sin²θ + 1 + 2 cos θ + cos²θ] / [sin θ(1 + cos θ)] = [2(1 + cos θ)] / [sin θ(1 + cos θ)] = 2/sin θ = 2 csc θ = RHS. Latihan: Buktikan (cos θ)/(1 − sin θ) − (cos θ)/(1 + sin θ) = 2 tan θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan manipulasi dua ruas bila satu ruas sudah tuntas secara rapi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke teknik dua ruas pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat 1 + cos θ ≠ 0 dan sin θ ≠ 0 saat mencoret faktor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Teknik Verifikasi dari Dua Ruas Menuju Bentuk Perantara</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode dua ruas yang sah (meet in the middle): menyederhanakan LHS dan RHS secara terpisah ke satu ekspresi perantara M yang sama, lalu menghubungkannya kembali secara logis.</p>
  <details>
  <summary><h3>A. Syarat sah metode temu tengah (meet in the middle)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan besar antara menyederhanakan dua ruas secara terpisah vs memindahkan suku melintasi '='.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan metode dua ruas tanpa jatuh ke dalam penalaran melingkar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bekerja pada dua kolom atau dua blok terpisah (LHS → M dan RHS → M).</li>
    <li>Tidak pernah memindahkan suku dari kiri ke kanan.</li>
    <li>Menggunakan sifat transitif kesamaan: jika A = M dan B = M, maka A = B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila kedua ruas sama-sama rumit, masing-masing dapat disederhanakan secara terpisah hingga bertemu pada ekspresi perantara M yang sama; sifat transitif kesamaan menjamin LHS = RHS. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kerjakan LHS secara mandiri sampai diperoleh ekspresi sederhana M. 2. Kerjakan RHS secara mandiri sampai diperoleh ekspresi M yang identik. 3. Simpulkan LHS = M = RHS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Verifikasi tan θ + cot θ = sec θ csc θ. LHS = sin θ/cos θ + cos θ/sin θ = 1/(sin θ cos θ) = M. RHS = (1/cos θ)(1/sin θ) = 1/(sin θ cos θ) = M. Karena LHS = M = RHS, identitas terbukti. Latihan: Terapkan metode temu tengah pada (sec θ − cos θ) = tan θ sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencampurkan kedua ruas dalam satu persamaan saat proses penyederhanaan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi opsi fleksibel untuk soal verifikasi kompleks di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tanda sama dengan di antara kedua ruas yang belum terbukti sama.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun ulang bukti temu tengah menjadi bukti satu ruas</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hasil dua jalur (LHS → M dan RHS → M) menjadi satu rantai lurus (LHS → M → RHS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik langkah dari M ke RHS agar memenuhi syarat bukti satu ruas ketat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap langkah aljabar ekuivalen dapat dibaca mundur.</li>
    <li>Penggabungan LHS = ... = M = ... = RHS.</li>
    <li>Keuntungan estetika dan keabsahan formal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah bertemu pada ekspresi perantara M, langkah-langkah pada ruas kanan cukup dibaca terbalik dari M menuju RHS untuk menghasilkan bukti satu ruas yang mulus. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Temukan M lewat pengerjaan terpisah LHS → M dan RHS → M. 2. Tulis rantai LHS → M. 3. Sambungkan dengan langkah terbalik M → RHS dan pastikan setiap langkah reversibel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari contoh 8.A, rantai satu ruas menjadi LHS = sin θ/cos θ + cos θ/sin θ = 1/(sin θ cos θ) = (1/cos θ)(1/sin θ) = sec θ csc θ = RHS. Latihan: Balikkan bukti temu tengah untuk (1 − sin²θ)/cos θ = cos θ tan θ / tan θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membalik langkah yang tidak reversibel seperti pencoretan nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin bukti diterima baik oleh penilai satu ruas maupun dua ruas.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membalik operasi saat langkah mengandung pembagian variabel yang mungkin nol.</p>
  </details>
  <details>
  <summary><h3>C. Contoh identitas simetris dua ruas</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan verifikasi yang menampilkan struktur pecahan mirip di kedua sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengolah kedua ruas secara seimbang menuju bentuk perantara berbasis sinus dan kosinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi ekspresi perantara M yang paling netral.</li>
    <li>Pemanfaatan sifat sekawan pada masing-masing sisi.</li>
    <li>Pemeriksaan syarat domain dari kedua ruas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada identitas yang kedua sisinya sama-sama memuat kombinasi fungsi sekunder berbeda, bentuk dalam sinus dan kosinus sering menjadi titik temu M yang paling alami. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi LHS ke sinus dan kosinus lalu sederhanakan menjadi M. 2. Konversi RHS ke sinus dan kosinus lalu sederhanakan. 3. Gabungkan syarat domain dari kedua ruas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Verifikasi (1 + sec θ)/sec θ = sin²θ/(1 − cos θ). LHS = (1/sec θ) + (sec θ/sec θ) = cos θ + 1. RHS = (1 − cos²θ)/(1 − cos θ) = 1 + cos θ. Keduanya bertemu di M = 1 + cos θ. Latihan: Buktikan (csc θ − 1)/cot θ = cot θ/(csc θ + 1) dengan temu tengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melupakan penyertaan syarat penyebut dari LHS maupun RHS sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya strategi untuk soal verifikasi berantai di Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua bentuk seperti 1/(1 − cos θ) dan (1 + cos θ)/sin²θ berbeda padahal keduanya ekuivalen.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi menggunakan rasio LHS/RHS = 1 atau selisih LHS − RHS = 0</h3></summary>
  <p><strong>Catatan:</strong> Mengenal varian alternatif bukti identitas dengan syarat pembagi tidak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan teknik selisih nol bila pengurangan dua ruas langsung menyederhanakan ekspresi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik selisih: hitung LHS − RHS dan tunjukkan hasilnya 0.</li>
    <li>Teknik rasio: hitung LHS/RHS (khusus bila RHS ≠ 0) dan tunjukkan hasilnya 1.</li>
    <li>Perbedaan dengan menyimpulkan dari asumsi awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menunjukkan bahwa selisih LHS − RHS = 0 secara aljabar untuk seluruh domain bersama setara secara logis dengan membuktikan LHS = RHS. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk ekspresi baru D = LHS − RHS tanpa menulis '= 0'. 2. Sederhanakan D menggunakan identitas sah. 3. Jika diperoleh D = 0, simpulkan LHS = RHS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuktikan sec²θ − tan²θ = 1, hitung D = (sec²θ − tan²θ) − 1 = (1 + tan²θ − tan²θ) − 1 = 0, sehingga terbukti. Latihan: Buktikan (sin θ + cos θ)² − 2 sin θ cos θ = 1 dengan metode selisih.</p>
  <h4>Batas Cakupan</h4>
  <p>Hindari metode rasio LHS/RHS bila penyebut RHS berpotensi bernilai nol di banyak titik domain.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi alat bantu tambahan untuk pembuktian klaim di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis LHS − RHS = 0 di baris pertama seolah sudah terbukti.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi keabsahan langkah temu tengah</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit draf bukti dua ruas agar bebas dari manipulasi ilegal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi dan memperbaiki kesalahan penalaran dalam bukti dua ruas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek apakah ada tanda pengali melintasi '='.</li>
    <li>Cek apakah ada penarikan akar atau penguadratan yang menambah akar palsu.</li>
    <li>Cek kecocokan domain di awal dan akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap langkah dalam pembuktian temu tengah harus berupa kesamaan identitas yang sah secara mandiri pada masing-masing ruas. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tutup kolom RHS dan periksa apakah rantai LHS → M benar-benar sah. 2. Tutup kolom LHS dan periksa apakah rantai RHS → M sah. 3. Pastikan ekspresi akhir M identik secara simbolik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang siswa menguadratkan kedua ruas untuk membuktikan sin θ = √(1 − cos²θ), langkah tersebut cacat karena gagal saat sin θ negatif (Kuadran III–IV). Latihan: Identifikasi cacat logika pada klaim pembuktian tan θ + 1 = sec θ lewat penguadratan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut penilaian ulang teori kuadran Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan mentalitas kritis untuk Bab 13 (kesalahan umum verifikasi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sin θ = √(1 − cos²θ) berlaku untuk semua θ padahal hanya benar bila sin θ ≥ 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Identitas yang Melibatkan Sekan, Kosekan, Tangen, dan Kotangen</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami keluarga identitas sekunder (sec–tan dan csc–cot) beserta berbagai pola pecahan, faktorisasi, dan substitusi kuadratnya.</p>
  <details>
  <summary><h3>A. Keluarga identitas pasangan sekan–tangen</h3></summary>
  <p><strong>Catatan:</strong> Menguasai segala variasi bentuk dari 1 + tan²θ = sec²θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah ekspresi yang memuat sec²θ dan tan²θ ke satu bentuk tunggal dengan cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk sec²θ − tan²θ = 1 dan (sec θ − tan θ)(sec θ + tan θ) = 1.</li>
    <li>Penggantian tan²θ = sec²θ − 1.</li>
    <li>Syarat domain cos θ ≠ 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas sec²θ − tan²θ = 1 memiliki pemfaktoran istimewa (sec θ − tan θ)(sec θ + tan θ) = 1 yang menunjukkan bahwa kedua faktor saling berkebalikan. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah terdapat selisih kuadrat sec²θ − tan²θ atau kombinasi penjumlahan sec θ ± tan θ. 2. Gunakan sifat (sec θ + tan θ) = 1/(sec θ − tan θ). 3. Catat syarat cos θ ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika sec θ + tan θ = 4, maka sec θ − tan θ = 1/4, sehingga 2 sec θ = 4 + 1/4 = 17/4 dan sec θ = 17/8. Latihan: Jika sec θ − tan θ = 1/3, tentukan nilai sec θ dan tan θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku saat cos θ = 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik unggulan untuk identitas aljabar lanjut pada soal olimpiade maupun kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru menulis sec θ − tan θ = 1 tanpa pangkat kuadrat.</p>
  </details>
  <details>
  <summary><h3>B. Keluarga identitas pasangan kosekan–kotangen</h3></summary>
  <p><strong>Catatan:</strong> Menguasai variasi bentuk dari 1 + cot²θ = csc²θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan pemfaktoran csc²θ − cot²θ = (csc θ − cot θ)(csc θ + cot θ) = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan resiprokal antara (csc θ + cot θ) dan (csc θ − cot θ).</li>
    <li>Penggantian cot²θ = csc²θ − 1.</li>
    <li>Syarat domain sin θ ≠ 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Serupa dengan pasangan sekan–tangen, identitas 1 + cot²θ = csc²θ melahirkan pasangan konjugat csc θ + cot θ dan csc θ − cot θ yang hasil kalinya tepat 1. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun ekspresi untuk mengisolasi csc²θ − cot²θ. 2. Faktorkan sebagai perkalian dua binomial konjugat. 3. Terapkan substitusi atau pencoretan sesuai target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(csc θ − cot θ) = (csc θ + cot θ)/[(csc θ − cot θ)(csc θ + cot θ)] = csc θ + cot θ. Latihan: Jika csc θ + cot θ = 5, hitung nilai csc θ dan sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku saat sin θ = 0.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar penuh dengan subbab 9.A untuk melengkapi penguasaan fungsi sekunder.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menulis cot²θ − csc²θ = 1.</p>
  </details>
  <details>
  <summary><h3>C. Identitas pecahan khas sec θ ± tan θ terhadap sin θ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesetaraan antara sec θ + tan θ dan (1 + sin θ)/cos θ serta cos θ/(1 − sin θ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan bentuk sekan–tangen langsung dengan pecahan sinus–kosinus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sec θ + tan θ = (1 + sin θ)/cos θ = cos θ/(1 − sin θ).</li>
    <li>sec θ − tan θ = (1 − sin θ)/cos θ = cos θ/(1 + sin θ).</li>
    <li>Penerapan perkalian sekawan (1 − sin θ).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyatakan sec θ + tan θ ke dalam sinus dan kosinus lalu mengalikan sekawan langsung menghubungkan keluarga sekan–tangen dengan bentuk rasional sederhana. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah sec θ + tan θ menjadi (1 + sin θ)/cos θ. 2. Kalikan pembilang dan penyebut dengan (1 − sin θ). 3. Sederhanakan pembilang menjadi cos²θ lalu coret satu faktor cos θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + sin θ)/cos θ = (1 − sin²θ)/[cos θ(1 − sin θ)] = cos²θ/[cos θ(1 − sin θ)] = cos θ/(1 − sin θ). Latihan: Buktikan bahwa csc θ − cot θ = sin θ/(1 + cos θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemakaian rumus ini dalam integral sec θ (ranah kalkulus).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh identitas klasik yang sering muncul pada evaluasi dan kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat sin θ ≠ ±1 dan cos θ ≠ 0 saat mencoret.</p>
  </details>
  <details>
  <summary><h3>D. Substitusi kuadrat untuk mereduksi pangkat tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan bentuk seperti tan⁴θ + tan²θ atau sec⁴θ − sec²θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan dan mengonversi pangkat tinggi pada keluarga sec–tan dan csc–cot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>tan⁴θ + tan²θ = tan²θ(tan²θ + 1) = tan²θ sec²θ.</li>
    <li>sec⁴θ − sec²θ = sec²θ(sec²θ − 1) = sec²θ tan²θ.</li>
    <li>Kesamaan identik keduanya: tan⁴θ + tan²θ = sec⁴θ − sec²θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspresi berderajat empat dalam tan θ dan sec θ sering dapat ditransformasikan satu sama lain menggunakan satu kali pemfaktoran dan substitusi Pythagoras. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan suku kuadrat persekutuan. 2. Ganti faktor (tan²θ + 1) menjadi sec²θ atau (sec²θ − 1) menjadi tan²θ. 3. Bila target berbeda keluarga, substitusi kembali suku luarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sec⁴θ − sec²θ = sec²θ(sec²θ − 1) = (1 + tan²θ) tan²θ = tan²θ + tan⁴θ. Latihan: Buktikan bahwa csc⁴θ − csc²θ = cot⁴θ + cot²θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan pangkat ke sudut ganda (ranah Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih keluwesan pindah keluarga fungsi sebelum masuk ke Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tan⁴θ + 1 = sec⁴θ.</p>
  </details>
  <details>
  <summary><h3>E. Menilai efisiensi penggunaan keluarga sec–tan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan manipulasi dalam keluarga sec–tan dengan konversi ke sin–cos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan harus tetap di sec–tan dan kapan beralih ke sin–cos.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetap di sec–tan saat kedua ruas hanya memuat sec dan tan.</li>
    <li>Beralih ke sin–cos saat sec–tan bercampur dengan csc–cot.</li>
    <li>Menghindari langkah bolak-balik yang mubazir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menjaga homogenitas keluarga fungsi memperpendek pembuktian dan menekan risiko kesalahan manipulasi pecahan. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa daftar fungsi pada kedua ruas. 2. Bila pasangan konsisten (hanya sec–tan atau hanya csc–cot), terapkan 1 + tan²θ = sec²θ atau 1 + cot²θ = csc²θ. 3. Bila lintas keluarga, konversi semua ke sin dan cos.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membuktikan (sec θ + tan θ)(sec θ − tan θ) = 1 langsung selesai dalam 1 baris dengan selisih kuadrat dibandingkan 4 baris via sin–cos. Latihan: Selesaikan (sec θ cot θ)² − 1 = cot²θ dengan strategi tercepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melarang metode konversi apabila pembaca lebih nyaman dengannya.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan kecepatan pemecahan masalah pada Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah sec θ menjadi 1/cos θ terlalu dini saat berpasangan dengan tan²θ.</p>
  </details>
  <details>
  <summary><h3>F. Kasus gabungan sec–tan dan csc–cot dalam satu identitas</h3></summary>
  <p><strong>Catatan:</strong> Menangani identitas silang yang mempertemukan keempat fungsi sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi identitas silang seperti (1 + tan²θ)/(1 + cot²θ) = tan²θ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan Pythagoras simultan pada pembilang dan penyebut.</li>
    <li>Penyederhanaan sec²θ/csc²θ menjadi sin²θ/cos²θ = tan²θ.</li>
    <li>Penentuan syarat domain gabungan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas yang mempertemukan keluarga sec–tan dan csc–cot paling bersih diselesaikan dengan mereduksi tiap keluarga dulu lewat Pythagoras lalu mengonversinya ke sinus dan kosinus. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sederhanakan pembilang dan penyebut memakai identitas Pythagoras masing-masing. 2. Konversi rasio sec/csc ke sin/cos. 3. Catat syarat bahwa baik sin θ ≠ 0 maupun cos θ ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + tan²θ)/(1 + cot²θ) = sec²θ / csc²θ = (1/cos²θ) / (1/sin²θ) = sin²θ/cos²θ = tan²θ. Latihan: Buktikan bahwa (sec²θ − 1)/(csc²θ − 1) = tan⁴θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ekspresi sudut majemuk.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh instrumen sekunder Bab 2 sampai Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat hanya syarat cos θ ≠ 0 dan melupakan syarat sin θ ≠ 0 dari cot θ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Identitas Kofungsi dan Sudut Sekutu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas identitas kofungsi (pasangan sudut berkomplemen π/2 − θ) serta keterkaitannya dengan sudut berelasi pada lingkaran satuan untuk mempercepat penyederhanaan ekspresi.</p>
  <details>
  <summary><h3>A. Keenam identitas kofungsi pada sudut berkomplemen</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hubungan sin(π/2 − θ) = cos θ, tan(π/2 − θ) = cot θ, dan sec(π/2 − θ) = csc θ beserta kebalikannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan keenam identitas kofungsi dalam derajat maupun radian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan kofungsi: sin↔cos, tan↔cot, sec↔csc.</li>
    <li>Bentuk radian (π/2 − θ) dan bentuk derajat (90° − θ).</li>
    <li>Makna geometris dari dua sudut lancip segitiga siku-siku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas kofungsi berlaku karena dua sudut lancip pada segitiga siku-siku berjumlah π/2 (90°), sehingga sinus suatu sudut sama dengan kosinus komplemennya. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Deteksi argumen berbentuk (π/2 − θ) atau (90° − θ). 2. Tukar fungsi dengan pasangan kofungsinya. 3. Hilangkan bagian π/2 atau 90° dan pertahankan tanda positifnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(π/2 − θ) = cos θ dan cot(90° − θ) = tan θ. Latihan: Sederhanakan tan(π/2 − θ) · sin(π/2 − θ) · sec(π/2 − θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang seluruh tabel sudut kuadran I–IV dari Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep sudut berelasi Buku 04 ke dalam verifikasi identitas Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah tanda minus secara keliru pada kuadran I untuk bentuk (π/2 − θ).</p>
  </details>
  <details>
  <summary><h3>B. Kombinasi identitas kofungsi dan identitas paritas</h3></summary>
  <p><strong>Catatan:</strong> Menangani argumen berbentuk (θ − π/2) menggunakan sifat genap-ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan sin(θ − π/2) = −cos θ dan cos(θ − π/2) = sin θ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan ulang θ − π/2 = −(π/2 − θ).</li>
    <li>Penerapan paritas sebelum atau sesudah kofungsi.</li>
    <li>Penerapan pada verifikasi identitas campuran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Argumen berbentuk (θ − π/2) dapat ditulis sebagai −(π/2 − θ) sehingga identitas paritas dan kofungsi langsung bekerja berurutan. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan tanda negatif: θ − π/2 = −(π/2 − θ). 2. Terapkan identitas genap-ganjil. 3. Terapkan identitas kofungsi untuk mendapat fungsi tunggal dalam θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(θ − π/2) = sin(−(π/2 − θ)) = −sin(π/2 − θ) = −cos θ. Latihan: Tunjukkan bahwa cos(θ − π/2) = sin θ dan tan(θ − π/2) = −cot θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus umum sin(A − B) yang menjadi cakupan Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan menggabungkan dua kelompok identitas sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sin(θ − π/2) sama dengan cos θ karena lupa tanda negatif.</p>
  </details>
  <details>
  <summary><h3>C. Pasangan sudut sekutu: komplemen dalam identitas Pythagoras</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan jumlah kuadrat sudut-sudut berkomplemen seperti sin²(20°) + sin²(70°).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah salah satu suku dengan kofungsi untuk memunculkan identitas Pythagoras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sin²(α) + sin²(90° − α) = sin²α + cos²α = 1.</li>
    <li>cos²(α) + cos²(90° − α) = cos²α + sin²α = 1.</li>
    <li>Penerapan pada deret pasangan sudut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika dua sudut berjumlah 90° (π/2), identitas kofungsi memungkinkan pengubahan salah satu suku kuadrat menjadi pasangan Pythagorasnya sehingga jumlahnya bernilai 1. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasangkan sudut-sudut yang jumlahnya 90° atau π/2. 2. Ganti salah satu fungsi dengan kofungsinya. 3. Terapkan sin²α + cos²α = 1 untuk tiap pasangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin²(15°) + sin²(75°) = sin²(15°) + cos²(15°) = 1. Latihan: Hitung nilai eksak cos²(10°) + cos²(40°) + cos²(50°) + cos²(80°).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus deret teleskopik lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menampilkan aplikasi praktis kofungsi dalam perhitungan nilai eksak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah kedua suku sekaligus sehingga tidak terbentuk pasangan sin² + cos².</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi identitas yang memuat sudut komplemen dan resiprokal</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pembuktian identitas berbentuk cos(π/2 − θ) csc θ = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi ekspresi berargumen (π/2 − θ) hingga seragam dalam θ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembersihan argumen (π/2 − θ) sebagai langkah pembuka.</li>
    <li>Penerapan lanjutan identitas kebalikan atau hasil bagi.</li>
    <li>Penulisan syarat domain yang akurat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seperti halnya argumen negatif, argumen komplemen sebaiknya langsung diubah menjadi fungsi tunggal berargumen θ di baris pertama verifikasi. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti setiap fungsi berargumen (π/2 − θ) dengan kofungsinya dalam θ. 2. Lanjutkan penyederhanaan memakai kebalikan, hasil bagi, atau Pythagoras. 3. Tutup bukti dengan pencatatan domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Verifikasi sec(π/2 − θ) sin θ = 1. LHS = csc θ · sin θ = (1/sin θ)·sin θ = 1 = RHS (sin θ ≠ 0). Latihan: Buktikan bahwa sin(π/2 − θ) tan θ = cos(π/2 − θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi pergeseran grafik sinus–kosinus (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik penyeragaman argumen sebelum Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan derajat (90°) dan radian (π/2) dalam satu argumen.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan sudut berelasi sederhana sebagai identitas</h3></summary>
  <p><strong>Catatan:</strong> Menautkan kembali sin(π − θ) = sin θ dan cos(π − θ) = −cos θ sebagai identitas bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali identitas sudut berelasi kuadran II dan III sebagai alat bantu penyederhanaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas suplemen: sin(π − θ) = sin θ, cos(π − θ) = −cos θ.</li>
    <li>Identitas periodik dasar: sin(θ + 2π) = sin θ, tan(θ + π) = tan θ.</li>
    <li>Penerapan langsung pada penyederhanaan berantai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat periodik dan simetri sudut berelasi memungkinkan penyederhanaan ekspresi yang memuat kelipatan π tanpa perlu menguraikan rumus jumlah-selisih. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali apakah argumen berpola (π ± θ) atau (θ + 2kπ). 2. Ganti dengan fungsi dasar berargumen θ disertai tanda sesuai kuadran acuan. 3. Lanjutkan dengan identitas fundamental.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(π − θ) cos(π − θ) = (sin θ)(−cos θ) = −sin θ cos θ. Latihan: Sederhanakan tan(π − θ) + cot(π/2 − θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal dari rumus jumlah-selisih baru disajikan di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 04, Buku 10, dan Buku 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menetapkan tanda kosinus pada kuadran II.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Menyusun Bukti Bertahap yang Logis dan Terstruktur</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh instrumen Bab 1–10 untuk menyusun bukti identitas panjang yang berurutan, jelas, dan mudah diaudit oleh pembaca maupun penguji.</p>
  <details>
  <summary><h3>A. Anatomi bukti identitas yang lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan komponen wajib pada setiap pembuktian: pernyataan target, syarat domain, rantai langkah, dan kesimpulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memproduksi lembar pembuktian identitas yang memenuhi standar akademik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan domain awal.</li>
    <li>Rantai transformasi satu langkah per baris.</li>
    <li>Anotasi nama identitas di sisi kanan dan kesimpulan akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti identitas yang baik tidak sekadar benar secara hasil akhir, melainkan transparan pada setiap transisi aljabar dan tegas menyatakan kondisi domain keberlakuannya. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan klaim dan identifikasi syarat penyebut ≠ 0. 2. Susun langkah dari ruas awal dengan satu perubahan utama per baris. 3. Akhiri dengan pernyataan '= RHS (terbukti untuk ...)'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim cos θ/(1 − sin θ) = sec θ + tan θ (cos θ ≠ 0). Bukti: LHS = [cos θ(1 + sin θ)]/(1 − sin²θ) [Konjugat] = [cos θ(1 + sin θ)]/cos²θ [Pythagoras] = (1 + sin θ)/cos θ [Coret cos θ ≠ 0] = sec θ + tan θ [Pecah pecahan] = RHS. Latihan: Lengkapi anotasi alasan pada bukti tan θ + cot θ = sec θ csc θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode induksi matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi standar penulisan seluruh soal pembuktian pada Bab 15 dan Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompati langkah aljabar krusial sehingga pembaca bingung dari mana hasil muncul.</p>
  </details>
  <details>
  <summary><h3>B. Strategi dekomposisi masalah saat menemui jalan buntu</h3></summary>
  <p><strong>Catatan:</strong> Memberikan daftar periksa terurut ketika langkah pertama tidak langsung menuju ruas target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melepaskan diri dari kebuntuan dengan menerapkan algoritma evaluasi ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: Apakah ada argumen negatif atau (π/2 − θ)?</li>
    <li>Cek 2: Apakah ada pemfaktoran atau pecahan yang bisa digabung?</li>
    <li>Cek 3: Konversi seluruh suku ke sinus dan kosinus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebuntuan dalam pembuktian biasanya terjadi akibat menahan terlalu banyak jenis fungsi sekaligus; beralih kembali ke sinus dan kosinus sering langsung membuka pola tersembunyi. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hentikan langkah bila ekspresi makin panjang selama lebih dari 3 baris. 2. Evaluasi kembali dari ruas sebelahnya atau konversi semua ke sin–cos. 3. Bandingkan dengan target untuk melihat faktor yang kurang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika membuktikan (sin θ + cos θ)² = 1 + 2 sin θ cos θ, jangan ubah ke tan; cukup jabarkan kuadrat binomial lalu terapkan sin²θ + cos²θ = 1. Latihan: Terapkan daftar periksa pada (1 − cos θ)/(1 + cos θ) = (csc θ − cot θ)².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan latihan soal terarah di Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketangguhan pemecahan masalah pada soal pembuktian tak dikenal.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus mengulang substitusi siklik (misalnya mengubah sin² ke 1 − cos² lalu kembali ke sin²).</p>
  </details>
  <details>
  <summary><h3>C. Membuktikan identitas berantai tiga bentuk (A = B = C)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rantai kesamaan yang menghubungkan tiga ekspresi ekuivalen sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kesetaraan A = B = C secara efisien tanpa mengulang kerja dua kali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai berurutan A → B → C.</li>
    <li>Pendekatan alternatif A → C dan B → C.</li>
    <li>Penyelarasan irisan domain ketiga bentuk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan identitas tiga ruas A = B = C, cukup dibuktikan dua kesamaan terhubung (misalnya A = B dan B = C) yang kemudian menyimpulkan A = C lewat sifat transitif. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan domain bersama D = D_A ∩ D_B ∩ D_C. 2. Buktikan A = B secara terstruktur. 3. Lanjutkan dari B menuju C atau dari A menuju C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan tan²θ = sec²θ − 1 = (1 − cos²θ)/cos²θ. Dari LHS = tan²θ = sec²θ − 1 [Pythagoras] = 1/cos²θ − cos²θ/cos²θ = (1 − cos²θ)/cos²θ. Latihan: Buktikan rantai cot²θ = csc²θ − 1 = (1 − sin²θ)/sin²θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian identitas untuk fungsi hiperbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pemanasan bagi kajian kasus verifikasi berantai di Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuktikan A = B namun lupa memastikan B = C.</p>
  </details>
  <details>
  <summary><h3>D. Substitusi berurutan identitas Pythagoras pada pangkat genap</h3></summary>
  <p><strong>Catatan:</strong> Memanipulasi ekspresi berpangkat 4 dan 6 seperti sin⁴θ − cos⁴θ dan sin⁶θ + cos⁶θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan identitas pangkat tinggi menggunakan pola jumlah dan selisih pangkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi sin⁴θ − cos⁴θ = sin²θ − cos²θ.</li>
    <li>Faktorisasi jumlah kubus a³ + b³ = (a + b)(a² − ab + b²).</li>
    <li>Pembuktian sin⁶θ + cos⁶θ = 1 − 3 sin²θ cos²θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memandang sin⁶θ sebagai (sin²θ)³, pola aljabar jumlah kubus segera memunculkan faktor sin²θ + cos²θ = 1 yang mereduksi derajat secara signifikan. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis pangkat enam sebagai kubus dari kuadrat. 2. Faktorkan memakai a³ + b³ = (a + b)(a² − ab + b²). 3. Sederhanakan a² + b² = (a + b)² − 2ab lalu substitusi a + b = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin⁶θ + cos⁶θ = (sin²θ + cos²θ)(sin⁴θ − sin²θ cos²θ + cos⁴θ) = 1 · [(sin²θ + cos²θ)² − 3 sin²θ cos²θ] = 1 − 3 sin²θ cos²θ. Latihan: Buktikan bahwa sin⁴θ + cos⁴θ = 1 − 2 sin²θ cos²θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan rumus sudut ganda cos 2θ (ranah Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menampilkan sinergi puncak antara aljabar polinomial dan identitas dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap (a² + b²)² = a⁴ + b⁴ tanpa suku tengah 2a²b².</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi mandiri draf bukti dengan rubrik ketelitian</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan daftar cek 5 butir untuk mengaudit bukti sendiri sebelum diserahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kualitas draf buktinya secara objektif dari sisi logika dan domain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Butir 1: Satu ruas atau temu tengah sah?</li>
    <li>Butir 2: Tiap tanda '=' benar secara matematis?</li>
    <li>Butir 3: Domain dikecualikan dengan tepat?</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit mandiri dengan rubrik sederhana membantu menangkap kesalahan tanda, penyederhanaan terlarang, serta syarat domain yang terlupakan. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tidak ada pemindahan suku melintasi '='. 2. Uji satu sudut istimewa (misal θ = π/6) di baris awal dan baris akhir. 3. Pastikan semua pembagi dicatat tidak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika baris awal bernilai 2 dan baris tengah bernilai −2 pada θ = π/6, segera periksa kembali tanda pada langkah transisi. Latihan: Audit bukti sin θ/(1 + cos θ) = csc θ − cot θ menggunakan 5 butir rubrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan koreksi substantif oleh pengajar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian konstruksi bukti sebelum masuk ke tabel referensi Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan tanda pada langkah pengurangan pecahan.</p>
  </details>
  <details>
  <summary><h3>F. Pengarsipan pola bukti berulang sebagai pustaka pribadi</h3></summary>
  <p><strong>Catatan:</strong> Membangun kebiasaan mencatat pola kunci seperti perkalian konjugat dan faktorisasi kubus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan teknik verifikasi ke dalam kategori pola yang siap pakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola A: Konjugat untuk 1 ± sin θ dan 1 ± cos θ.</li>
    <li>Pola B: Pecah pembilang saat penyebut satu suku.</li>
    <li>Pola C: Ubah ke sin–cos untuk campuran lintas keluarga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengenali pola struktur ekspresi secara cepat mengurangi waktu pengerjaan sekaligus menurunkan ketergantungan pada hafalan mekanis. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat pola bentuk awal dan pemicu utamanya. 2. Tuliskan 1 contoh ringkas di samping tiap pola. 3. Perbarui catatan ketika menemukan identitas baru di Bab 15 dan Buku 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setiap melihat 1/(1 − cos θ) + 1/(1 + cos θ), langsung kenali pola penjumlahan konjugat menuju 2 csc²θ. Latihan: Buat peta pola pribadi berisi 4 strategi utama yang paling sering muncul pada Bab 6–11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pemahaman konsep dasar di balik setiap pola.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju Tabel Identitas Dasar pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin ratusan soal utuh tanpa mengekstrak pola intinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel Referensi Identitas Dasar dan Syarat Domainnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun referensi ringkas seluruh identitas dasar (kebalikan, hasil bagi, Pythagoras, paritas, dan kofungsi) lengkap dengan irisan domain serta kondisi pembagian nol.</p>
  <details>
  <summary><h3>A. Peta lengkap identitas kebalikan dan hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan keenam identitas resiprokal dan dua identitas hasil bagi beserta domain validnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih dan menyalin rumus resiprokal maupun hasil bagi lengkap dengan syarat penyebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sin θ = 1/csc θ (sin θ ≠ 0), cos θ = 1/sec θ (cos θ ≠ 0).</li>
    <li>tan θ = 1/cot θ = sin θ/cos θ (cos θ ≠ 0).</li>
    <li>cot θ = 1/tan θ = cos θ/sin θ (sin θ ≠ 0).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap identitas rasional berlaku pada seluruh bilangan real kecuali nilai θ yang menyebabkan salah satu penyebut di kedua ruas bernilai nol. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi fungsi asal pada soal. 2. Pilih bentuk resiprokal atau hasil bagi padanannya. 3. Pastikan sudut uji atau syarat domain menghindari kπ atau π/2 + kπ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tan θ cot θ = 1 mensyaratkan sekaligus cos θ ≠ 0 dan sin θ ≠ 0, yaitu θ ≠ kπ/2 (k ∈ ℤ). Latihan: Tuliskan syarat domain gabungan untuk identitas sec θ cot θ = csc θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fungsi hiperbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi referensi cepat bagi seluruh latihan Bab 14 sampai Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat domain hanya dilihat dari ruas hasil akhir saja.</p>
  </details>
  <details>
  <summary><h3>B. Peta lengkap tiga identitas Pythagoras dan bentuk ulangnya</h3></summary>
  <p><strong>Catatan:</strong> Merangkum sembilan variasi aljabar dari tiga identitas Pythagoras utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengakses bentuk isolasi sin², cos², tan², sec², cot², dan csc² secara instan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sin²θ + cos²θ = 1 serta isolasinya.</li>
    <li>1 + tan²θ = sec²θ serta bentuk sec²θ − tan²θ = 1.</li>
    <li>1 + cot²θ = csc²θ serta bentuk csc²θ − cot²θ = 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga identitas Pythagoras beserta bentuk penataan ulangnya merupakan identitas kuadrat yang paling sering dipakai dalam penyederhanaan maupun pembuktian. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi pasangan kuadrat dalam soal. 2. Tarik bentuk isolasi yang menyisakan fungsi target. 3. Periksa tanda positif/negatif sebelum mengganti suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bentuk ulang cos²θ = 1 − sin²θ dan tan²θ = sec²θ − 1 sama-sama siap pakai untuk substitusi langsung. Latihan: Tuliskan ketiga bentuk ekuivalen dari 1 + cot²θ = csc²θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan identitas sudut ganda (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai indeks praktis untuk Bab 14–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda antara 1 − sec²θ dan sec²θ − 1.</p>
  </details>
  <details>
  <summary><h3>C. Peta identitas genap–ganjil (paritas)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keenam rumus paritas θ → −θ dalam satu panduan ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menata ulang argumen negatif tanpa keraguan tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Genap: cos(−θ) = cos θ, sec(−θ) = sec θ.</li>
    <li>Ganjil: sin(−θ) = −sin θ, csc(−θ) = −csc θ.</li>
    <li>Ganjil: tan(−θ) = −tan θ, cot(−θ) = −cot θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya kosinus dan kebalikannya (sekan) yang mempertahankan tanda ketika argumennya dinegasikan; empat fungsi lainnya membalik tanda. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah fungsi termasuk pasangan genap {cos, sec}. 2. Bila ya, hapus tanda minus di dalam argumen. 3. Bila tidak, keluarkan tanda minus ke depan fungsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sec(−π/4) = √2, sedangkan csc(−π/4) = −√2. Latihan: Lengkapi tabel nilai untuk sin, cos, tan pada θ = −π/6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas paritas fungsi invers (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rujukan Bab 5 untuk verifikasi cepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tan(−θ) = tan θ.</p>
  </details>
  <details>
  <summary><h3>D. Peta identitas kofungsi (komplemen π/2 − θ)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keenam pasangan kofungsi dalam radian maupun derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi fungsi berargumen (π/2 − θ) atau (90° − θ) secara seketika.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sin(π/2 − θ) = cos θ dan cos(π/2 − θ) = sin θ.</li>
    <li>tan(π/2 − θ) = cot θ dan cot(π/2 − θ) = tan θ.</li>
    <li>sec(π/2 − θ) = csc θ dan csc(π/2 − θ) = sec θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain yang terdefinisi, nilai suatu fungsi trigonometri di sudut θ sama dengan nilai kofungsinya di komplemen π/2 − θ. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan sudut dalam bentuk (π/2 − θ) atau (90° − θ). 2. Ganti fungsi dengan kofungsinya. 3. Evaluasi domain bila melibatkan tan, cot, sec, atau csc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tan(π/2 − θ) = cot θ berlaku untuk θ ≠ kπ/2 (k ∈ ℤ). Latihan: Sebutkan domain valid untuk identitas sec(π/2 − θ) = csc θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus umum cos(α − β) yang menjadi bagian Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 10 sebagai lembar acuan terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar pasangan kofungsi sec dengan cos.</p>
  </details>
  <details>
  <summary><h3>E. Cara menyusun lembar ringkasan identitas bebas hafalan buta</h3></summary>
  <p><strong>Catatan:</strong> Membimbing pembaca menurunkan seluruh tabel hanya dari 4 fakta inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi ulang seluruh identitas dasar bila sewaktu-waktu lupa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat fakta inti: sin²+cos²=1, tan=sin/cos, kebalikan, dan simetri lingkaran satuan.</li>
    <li>Penurunan cepat 1+tan²=sec² dan 1+cot²=csc².</li>
    <li>Latihan rekonstruksi dalam 2 menit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh tabel identitas fundamental dapat diturunkan kembali secara logis dalam hitungan detik dari lingkaran satuan dan identitas utama sin²θ + cos²θ = 1. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis sin²θ + cos²θ = 1 dan definisi tan θ, cot θ, sec θ, csc θ. 2. Bagi dengan cos²θ dan sin²θ untuk memperoleh dua identitas Pythagoras lain. 3. Turunkan paritas dari pencerminan (cos θ, −sin θ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari sin²θ + cos²θ = 1 dibagi cos²θ langsung muncul tan²θ + 1 = sec²θ. Latihan: Tutup buku lalu turunkan kembali seluruh 8 identitas fundamental dari koordinat (x, y) lingkaran satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perlunya latihan penerapan di Bab 14 dan Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok referensi sebelum beralih ke analisis kesalahan di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal daftar panjang tanpa melatih proses penurunan singkatnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum dalam Verifikasi dan Penyederhanaan Identitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan yang paling sering muncul dalam pekerjaan siswa: pembagian nol, penghapusan pangkat sembarangan, manipulasi lintas tanda sama dengan, dan kekeliruan domain.</p>
  <details>
  <summary><h3>A. Kesalahan pembatalan suku (bukan faktor)</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kekeliruan fatal seperti mencoret sin θ pada (sin θ + cos θ)/sin θ menjadi cos θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan faktor yang boleh dicoret dari suku penjumlahan yang tidak boleh dicoret.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pecahan: (a + b)/a = 1 + b/a, bukan b.</li>
    <li>Uji angka cepat untuk membongkar pencoretan ilegal.</li>
    <li>Cara pemfaktoran yang benar sebelum mencoret.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya faktor pengali bersama pada pembilang dan penyebut yang dapat dicoret; mencoret satu suku dari penjumlahan selalu mengubah nilai ekspresi. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah elemen yang akan dicoret dihubungkan oleh tanda kali (·) atau tambah (+). 2. Bila dihubungkan tanda (+), faktorkan terlebih dahulu atau pecah pecahan. 3. Uji dengan θ = π/4 untuk memastikan nilai tidak berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh salah: (1 + sin θ)/sin θ = 1 (SALAH). Contoh benar: (1 + sin θ)/sin θ = 1/sin θ + sin θ/sin θ = csc θ + 1. Latihan: Perbaiki penyederhanaan keliru (cos²θ − sin²θ)/cos²θ = −sin²θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang aritmetika pecahan SD.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kebersihan aljabar pada Bab 14 sampai Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pencoretan selalu sah asal simbol terlihat sama di atas dan di bawah.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan mendistribusikan fungsi ke dalam penjumlahan</h3></summary>
  <p><strong>Catatan:</strong> Membongkar miskonsepsi sin(a + b) = sin a + sin b atau √(sin²θ + cos²θ) = sin θ + cos θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menyangkal sifat linearitas palsu pada fungsi trigonometri dan akar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sin(π/2 + π/2) = 0 ≠ sin(π/2) + sin(π/2) = 2.</li>
    <li>√(sin²θ + cos²θ) = √1 = 1 ≠ sin θ + cos θ.</li>
    <li>Penerapan nilai uji istimewa sebagai penangkal cepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi trigonometri dan operasi akar kuadrat tidak bersifat aditif terhadap penjumlahan argumen maupun sukunya. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Setiap melihat f(a + b), jangan pernah langsung memecahnya menjadi f(a) + f(b). 2. Bila terdapat √(a² + b²), periksa apakah a² + b² bisa disederhanakan dulu sebelum ditarik akar. 3. Gunakan contoh penyangkal angka jika ragu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = π/4, √(sin²(π/4) + cos²(π/4)) = √1 = 1, sedangkan sin(π/4) + cos(π/4) = √2 ≠ 1. Latihan: Sanggah klaim tan(π/4 + π/4) = tan(π/4) + tan(π/4) dengan perhitungan eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus jumlah sudut yang benar sin(a + b) dibahas tuntas di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari salah konsep paling umum pada soal verifikasi dan ujian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik fungsi sin atau cos keluar dari penjumlahan seperti variabel pengali.</p>
  </details>
  <details>
  <summary><h3>C. Penalaran melingkar dan pemindahan suku lintas '='</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa mengalikan silang klaim identitas awal tidak sah sebagai bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi draf bukti melingkar menjadi bukti satu arah atau temu tengah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya mengasumsikan LHS = RHS untuk membuktikan LHS = RHS.</li>
    <li>Contoh bukti palsu dari 0 = 0.</li>
    <li>Konversi kembali ke format vertikal satu ruas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penalaran yang memindahkan suku melintasi tanda sama dengan mengandaikan pernyataan sudah benar; padahal pernyataan yang masih salah pun dapat direduksi menjadi 0 = 0 lewat operasi non-reversibel seperti penguadratan. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit setiap draf bukti: apakah tanda '=' asli dari soal ikut dioperasikan? 2. Bila ya, pisahkan LHS dan RHS lalu kerjakan secara mandiri. 3. Satukan kembali sebagai rantai lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh cacat: 'Buktikan sin θ = −sin θ; kuadratkan → sin²θ = sin²θ (benar)'. Ini salah fatal karena penguadratan tidak reversibel. Latihan: Ubah bukti lintas-ruas sec θ − cos θ = tan θ sin θ menjadi bukti satu ruas yang sah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melarang metode temu tengah yang dikerjakan pada dua blok terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan disiplin pembuktian Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap munculnya hasil benar 1 = 1 dari penguadratan sudah membuktikan klaim.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan tanda mutlak saat menarik akar kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa √(cos²θ) = |cos θ|, bukan selalu cos θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyertakan tanda mutlak atau membatasi kuadran ketika berhadapan dengan akar kuadrat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi √(x²) = |x| untuk semua real x.</li>
    <li>√(1 − sin²θ) = |cos θ| dan kapan bernilai −cos θ.</li>
    <li>Uji pada kuadran II dan III.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap sudut real θ, akar kuadrat utama selalu tak negatif sehingga √(cos²θ) = |cos θ| dan baru sama dengan cos θ pada kuadran tempat cos θ ≥ 0. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti setiap √(f²(θ)) dengan |f(θ)|. 2. Cek apakah soal membatasi kuadran θ (misal 0 kurang dari θ kurang dari π/2). 3. Hanya hapus tanda mutlak bila tanda fungsi dijamin tak negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = π, √(cos²π) = √((−1)²) = 1 = |cos π|, bukan −1. Latihan: Tentukan hasil sederhana √(1 − cos²θ) / sin θ untuk θ di Kuadran III.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bilangan kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian pada verifikasi yang memuat akar kuadrat.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencoret akar dengan pangkat dua tanpa memeriksa tanda.</p>
  </details>
  <details>
  <summary><h3>E. Kehilangan syarat pengecualian domain</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti titik-titik yang hilang ketika faktor (sin θ) atau (1 − cos θ) dicoret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melampirkan syarat domain lengkap di akhir setiap bukti dan penyederhanaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan domain sebelum dan sesudah pencoretan.</li>
    <li>Mencatat semua nilai θ pembuat nol pada pembagi awal maupun tengah.</li>
    <li>Contoh tan θ cos θ = sin θ untuk cos θ ≠ 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua ekspresi hasil penyederhanaan aljabar hanya benar-benar identik sebagai fungsi pada irisan domain ekspresi asli sebelum pencoretan. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap penyebut di baris awal dan baris substitusi. 2. Kumpulkan seluruh kondisi '≠ 0'. 3. Tuliskan domain lengkap di kalimat kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 − cos²θ)/(1 − cos θ) = 1 + cos θ hanya berlaku untuk cos θ ≠ 1 (θ ≠ 2kπ). Latihan: Sebutkan seluruh nilai θ pada [0, 2π) yang dikecualikan pada (tan θ sin θ)/sec θ = sin²θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menganalisis kekontinuan epsilon-delta.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis kesalahan sebelum memasuki blok latihan intensif Bab 14–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa dua ekspresi sama untuk seluruh ℝ setelah pencoretan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terarah Menyederhanakan Ekspresi Trigonometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan latihan berjenjang mulai dari ekspresi satu langkah hingga pecahan bertingkat untuk membangun kelincahan manipulasi aljabar dan pemilihan identitas.</p>
  <details>
  <summary><h3>A. Latihan tingkat dasar: kebalikan dan hasil bagi</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan soal pendek 1–2 langkah untuk memperkuat refleks substitusi dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ekspresi rasional dasar menjadi satu fungsi tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh perkalian silang sin–cos–tan–cot–sec–csc.</li>
    <li>Pemeriksaan syarat domain sederhana.</li>
    <li>Uji cepat pada θ = π/4.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan otomatis enam identitas kebalikan dan dua hasil bagi menjadi fondasi kecepatan saat menghadapi soal tingkat lanjut. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti fungsi sekunder ke bentuk sin/cos atau resiprokal. 2. Coret faktor sama dengan mencatat pembagi ≠ 0. 3. Cek hasil dengan nilai θ = π/6 atau π/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos θ · csc θ = cos θ · (1/sin θ) = cot θ (sin θ ≠ 0). Latihan: Sederhanakan (1) tan θ · cos θ, (2) sin θ · sec θ, dan (3) csc θ / sec θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai sudut ganda atau jumlah-selisih.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan siswa untuk latihan tingkat menengah di subbab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyisakan bentuk pecahan ganda seperti 1/(1/sin θ).</p>
  </details>
  <details>
  <summary><h3>B. Latihan tingkat menengah: kombinasi Pythagoras dan pemfaktoran</h3></summary>
  <p><strong>Catatan:</strong> Soal yang menuntut pengeluaran FPB atau penguraian selisih kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memfaktorkan ekspresi 2–3 suku lalu mereduksinya memakai identitas Pythagoras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemfaktoran FPB dan binomial kuadrat.</li>
    <li>Penerapan 1 − sin²θ dan sec²θ − 1.</li>
    <li>Penggabungan dengan identitas paritas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar soal penyederhanaan menengah memiliki kunci tunggal: kenali faktor persekutuan atau selisih kuadrat yang mengungkap identitas Pythagoras. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hilangkan tanda negatif dalam argumen bila ada. 2. Faktorkan FPB atau selisih kuadrat. 3. Substitusi identitas Pythagoras yang muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cos θ + cos θ tan²θ = cos θ(1 + tan²θ) = cos θ sec²θ = sec θ. Latihan: Sederhanakan (1) (1 − cos²θ) sec²θ, (2) sin θ(csc θ − sin θ), dan (3) tan(−θ) cot(−θ) − 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencari solusi numerik persamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketepatan langkah sebelum masuk ke pecahan majemuk di 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjabarkan kurung padahal seharusnya memfaktorkan.</p>
  </details>
  <details>
  <summary><h3>C. Latihan tingkat mahir: pecahan bertingkat dan konjugat</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan penjumlahan pecahan berpenyebut binomial dan pecahan majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan dan merasionalkan pecahan trigonometri menjadi bentuk tunggal paling ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyamakan penyebut menuju sin²θ atau cos²θ.</li>
    <li>Perkalian sekawan (1 ± sin θ) atau (sec θ ± 1).</li>
    <li>Penyederhanaan hasil akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pecahan berpenyebut binomial dalam sinus dan kosinus hampir selalu dapat dibuka memakai konjugat atau penyamaan penyebut. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi penyebut binomial. 2. Samakan penyebut atau kalikan konjugatnya. 3. Reduksi pembilang dan penyebut memakai Pythagoras lalu catat domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin θ/(1 + cos θ) + sin θ/(1 − cos θ) = [sin θ(1 − cos θ + 1 + cos θ)]/(1 − cos²θ) = 2 sin θ/sin²θ = 2 csc θ. Latihan: Sederhanakan (1) (sec θ − 1)/(1 − cos θ) dan (2) (tan θ)/(sec θ − 1) − (tan θ)/(sec θ + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan dekomposisi integral.</p>
  <h4>Keterkaitan</h4>
  <p>Bertransisi mulus ke latihan verifikasi penuh di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan distribusi tanda minus pada pembilang pecahan kedua.</p>
  </details>
  <details>
  <summary><h3>D. Latihan pangkat tinggi dan faktorisasi khusus</h3></summary>
  <p><strong>Catatan:</strong> Menangani ekspresi berpangkat tiga dan empat dalam sin, cos, tan, dan sec.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan pola kuadrat sempurna, selisih kuadrat, dan jumlah kubus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspresi sin⁴θ − cos⁴θ.</li>
    <li>Ekspresi tan³θ + tan θ.</li>
    <li>Pemeriksaan bentuk akhir paling sederhana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pangkat tinggi pada ekspresi trigonometri sering kali menyembunyikan faktor bernilai 1 seperti (sin²θ + cos²θ) atau (sec²θ − tan²θ). Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pandang ekspresi sebagai polinomial pangkat 3 atau 4. 2. Faktorkan hingga muncul pasangan Pythagoras. 3. Sederhanakan faktor tersisa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin⁴θ − cos⁴θ = (sin²θ − cos²θ)(sin²θ + cos²θ) = sin²θ − cos²θ. Latihan: Sederhanakan (sec⁴θ − 1)/(tan²θ) dan (sin³θ + cos³θ)/(sin θ + cos θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus de Moivre atau bilangan kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kreativitas aljabar sebelum kajian kasus berantai di Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengonversi semua pangkat empat ke pecahan panjang tanpa memfaktorkan.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi bentuk akhir dan kunci pemeriksaan numerik</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca mengenali kapan ekspresi sudah dianggap paling sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfirmasi ekuivalensi bentuk awal dan bentuk akhir dengan satu titik uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria paling sederhana: sesedikit mungkin suku, tanpa pecahan bila memungkinkan.</li>
    <li>Uji numerik dengan θ = π/6 atau π/3.</li>
    <li>Perbandingan dua bentuk sederhana yang setara.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu ekspresi dikatakan paling sederhana apabila memuat jumlah suku dan fungsi sesedikit mungkin tanpa penyebut yang dapat dirasionalkan. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tidak ada lagi faktor persekutuan atau pasangan Pythagoras tersembunyi. 2. Hitung nilai ekspresi awal dan hasil akhir pada θ = π/6. 3. Pastikan kedua angka tepat sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ekspresi awal bernilai 2/√3 pada θ = π/6 dan hasil akhir sec θ bernilai 2/√3, keduanya konsisten. Latihan: Periksa kesetaraan (1 − cos²θ)/sin θ dan sin θ pada θ = π/3 dan θ = 4π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menganggap satu sudut uji sebagai bukti mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan kebiasaan verifikasi angka yang sehat.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di tengah jalan saat hasil masih berbentuk sin θ/cos θ padahal bisa ditulis tan θ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Terarah Verifikasi Identitas Trigonometri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan paket pembuktian identitas berjenjang dari tingkat pemula hingga mahir lengkap dengan peta strategi dan penulisan bukti berjustifikasi.</p>
  <details>
  <summary><h3>A. Paket verifikasi dasar satu jalur</h3></summary>
  <p><strong>Catatan:</strong> Soal pembuktian 2–3 langkah untuk melatih struktur vertikal LHS = ... = RHS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis bukti satu ruas rapi tanpa melompati justifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buktikan cos θ sec θ = 1.</li>
    <li>Buktikan tan θ csc θ = sec θ.</li>
    <li>Buktikan sin²θ(1 + cot²θ) = 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan terstruktur dari identitas pendek membangun kebiasaan menulis rantai kesamaan yang disiplin sebelum beralih ke soal panjang. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih ruas yang lebih rumit. 2. Terapkan identitas kebalikan, hasil bagi, atau Pythagoras. 3. Tulis label alasan di kanan tiap baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buktikan sin²θ(1 + cot²θ) = 1. LHS = sin²θ · csc²θ [Pythagoras] = sin²θ · (1/sin²θ) [Kebalikan] = 1 [sin θ ≠ 0] = RHS. Latihan: Buktikan (1) cos²θ(1 + tan²θ) = 1 dan (2) cot θ sec θ sin θ = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memindah suku melintasi '='.</p>
  <h4>Keterkaitan</h4>
  <p>Pemanasan langsung untuk paket menengah pada 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencatatan syarat sin θ ≠ 0 atau cos θ ≠ 0.</p>
  </details>
  <details>
  <summary><h3>B. Paket verifikasi berbasis pecahan dan konjugat</h3></summary>
  <p><strong>Catatan:</strong> Pembuktian identitas yang memerlukan perkalian sekawan atau penyamaan penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan verifikasi klasik berpenyebut 1 ± sin θ dan 1 ± cos θ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buktikan cos θ/(1 − sin θ) = sec θ + tan θ.</li>
    <li>Buktikan (1 − cos θ)/sin θ = sin θ/(1 + cos θ).</li>
    <li>Penggunaan metode temu tengah bila diperlukan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengalikan pembilang dan penyebut oleh konjugat membuka identitas Pythagoras yang segera memisahkan atau menyederhanakan pecahan. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih ruas yang memuat penyebut binomial. 2. Kalikan atas-bawah dengan sekawannya. 3. Reduksi penyebut menjadi sin²θ atau cos²θ lalu pecah atau coret faktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 − cos θ)/sin θ = [(1 − cos θ)(1 + cos θ)]/[sin θ(1 + cos θ)] = sin²θ/[sin θ(1 + cos θ)] = sin θ/(1 + cos θ). Latihan: Buktikan (1 + sin θ)/cos θ = cos θ/(1 − sin θ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah nilai dengan menguadratkan kedua ruas.</p>
  <h4>Keterkaitan</h4>
  <p>Mematangkan teknik konjugat Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoret faktor (1 + cos θ) sebelum memfaktorkan pembilang.</p>
  </details>
  <details>
  <summary><h3>C. Paket verifikasi berbasis pemfaktoran dan ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Identitas yang melibatkan kuadrat binomial dan selisih pangkat empat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjabarkan (sin θ ± cos θ)² serta memfaktorkan bentuk kuadratik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buktikan (sin θ + cos θ)² = 1 + 2 sin θ cos θ.</li>
    <li>Buktikan (sin θ + cos θ)² + (sin θ − cos θ)² = 2.</li>
    <li>Buktikan sec⁴θ − tan⁴θ = sec²θ + tan²θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengombinasikan ekspansi binomial dengan identitas utama sin²θ + cos²θ = 1 langsung menyingkirkan suku kuadrat menjadi konstanta. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jabarkan kuadrat binomial secara lengkap (jangan lupa suku tengah 2ab). 2. Kelompokkan sin²θ + cos²θ menjadi 1. 3. Sederhanakan suku tengah yang saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (sin θ + cos θ)² + (sin θ − cos θ)² = (1 + 2 sin θ cos θ) + (1 − 2 sin θ cos θ) = 2. Latihan: Buktikan (tan θ + cot θ)² = sec²θ + csc²θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai rumus sudut ganda untuk 2 sin θ cos θ.</p>
  <h4>Keterkaitan</h4>
  <p>Mengeksekusi penuh keterampilan aljabar Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis (sin θ + cos θ)² = sin²θ + cos²θ = 1.</p>
  </details>
  <details>
  <summary><h3>D. Paket verifikasi berargumen negatif dan komplemen</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan identitas paritas, kofungsi, dan identitas dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membersihkan argumen (−θ) dan (π/2 − θ) sebelum menyelesaikan bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buktikan sin(−θ) cot(−θ) = cos θ.</li>
    <li>Buktikan cos(π/2 − θ) sec(π/2 − θ) = tan θ.</li>
    <li>Buktikan 1 + tan²(−θ) = sec²(−θ).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Langkah penyeragaman argumen di awal pembuktian mencegah kesalahan tanda dan memungkinkan penggunaan langsung seluruh identitas standar. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah argumen (−θ) memakai identitas genap-ganjil. 2. Ubah argumen (π/2 − θ) memakai identitas kofungsi. 3. Lanjutkan rantai bukti satu ruas hingga RHS.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(−θ) cot(−θ) = (−sin θ)(−cot θ) = sin θ · (cos θ/sin θ) = cos θ (sin θ ≠ 0). Latihan: Buktikan tan(π/2 − θ) sin(−θ) = −cos θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan argumen (α + β) umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 5 dan Bab 10 dalam latihan terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru mengganti cos(−θ) menjadi −cos θ.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi perbandingan dua bukti berbeda untuk soal sama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi bukti langsung vs bukti konversi sin–cos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu meninjau dan memilih rute pembuktian yang paling ringkas dan transparan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan panjang baris dan kejelasan alasan.</li>
    <li>Audit syarat domain pada kedua rute.</li>
    <li>Refleksi kapan memilih rute cadangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu identitas dapat terbukti sah melalui beberapa rute aljabar berbeda; membandingkan rute membantu mempertajam intuisi strategi matematis. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis bukti pertama menggunakan konversi ke sin–cos. 2. Tulis bukti kedua menggunakan identitas Pythagoras langsung. 3. Bandingkan jumlah langkah dan potensi kesalahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk (1 + tan²θ) cos²θ = 1, rute Pythagoras selesai dalam 2 baris (sec²θ cos²θ = 1), sedangkan rute sin–cos butuh 4 baris. Latihan: Selesaikan csc²θ − cot²θ − sin²θ = cos²θ melalui dua cara berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim hanya satu cara yang benar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup latihan formal sebelum aplikasi soal cerita pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai bukti yang lebih panjang otomatis lebih benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal Cerita dan Pembuktian Klaim Matematis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan identitas fundamental untuk menguji klaim rumus dalam fisika dasar, geometri, dan teknik tanpa masuk ke perhitungan persamaan lanjut.</p>
  <details>
  <summary><h3>A. Memverifikasi klaim ekuivalensi rumus bidang miring dan vektor</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah dua formula komponen gaya menghasilkan nilai yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kesetaraan dua penulisan rumus trigonometri terapan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah kuadrat komponen gaya (F cos θ)² + (F sin θ)² = F².</li>
    <li>Rasio gaya gesek statis μ_s = tan θ saat tepat akan bergerak.</li>
    <li>Keabsahan rumus untuk sudut lancip 0 kurang dari θ kurang dari π/2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Pythagoras menjamin bahwa besar resultan komponen ortogonal vektor (F cos θ, F sin θ) selalu tepat sama dengan F untuk sebarang sudut arah θ. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan kedua klaim rumus dari deskripsi soal. 2. Isolasi bentuk trigonometri murni. 3. Verifikasi kesetaraan memakai identitas Pythagoras atau hasil bagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (F cos θ)² + (F sin θ)² = F²(cos²θ + sin²θ) = F². Latihan: Seorang teknisi menulis rumus tinggi h = d sin θ / cos θ sementara rekannya menulis h = d tan θ; buktikan keduanya setara pada 0 kurang dari θ kurang dari π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dinamika benda tegar penuh yang menjadi materi fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan nilai guna nyata identitas pada sains dan rekayasa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan dua rumus berbeda tanpa menguji penyederhanaan hasil bagi.</p>
  </details>
  <details>
  <summary><h3>B. Menyederhanakan ekspresi rasio sudut pada pengukuran lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mereduksi ekspresi sudut elevasi bertingkat menjadi bentuk yang mudah dihitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan rumus survei yang memuat sec, tan, dan cot.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi bentuk d(sec²θ − tan²θ) atau d·tan θ·cot θ.</li>
    <li>Pengurangan jumlah operasi tombol kalkulator.</li>
    <li>Pengurangan galat pembulatan akibat penyederhanaan awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyederhanakan rumus trigonometri secara aljabar sebelum substitusi angka mengurangi risiko kesalahan pembulatan berulang. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Terapkan identitas fundamental pada rumus yang diberikan. 2. Pastikan variabel sudut dan satuan tetap konsisten. 3. Baru masukkan nilai numerik sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rumus jarak L = 50(1 + tan²θ) cos²θ dapat langsung disederhanakan menjadi L = 50 sec²θ cos²θ = 50 m tanpa perlu menghitung θ. Latihan: Sederhanakan rumus P = 120(sin θ + cos θ)² − 240 sin θ cos θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan analisis ketidakpastian instrumen survei.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Buku 10 dengan keterampilan hitung praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka pendekatan desimal sejak langkah pertama sehingga memunculkan galat.</p>
  </details>
  <details>
  <summary><h3>C. Membongkar klaim keliru dalam laporan atau solusi rekan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis argumen tertulis yang mengandung identitas palsu menggunakan contoh penyangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sanggahan logis yang tegas dan berbasis bukti angka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Memeriksa klaim 'percepatan total sama dengan sin θ + cos θ'.</li>
    <li>Menentukan sudut uji sederhana seperti θ = π/4 atau θ = π/6.</li>
    <li>Menulis perbaikan rumus yang benar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu sudut penyangkal pada domain fisis yang sah sudah cukup untuk menggugurkan klaim ekuivalensi rumus dalam laporan teknis. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca klaim kesetaraan dua rumus. 2. Uji dengan sudut realistis di domain masalah (misal 30° atau 45°). 3. Tunjukkan selisih kedua nilai dan sarankan bentuk yang benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim 1/(sin θ + cos θ) = csc θ + sec θ disangkal dengan θ = π/4: LHS = 1/√2 ≈ 0,707, RHS = 2√2 ≈ 2,828. Latihan: Sanggah klaim seorang mahasiswa bahwa sin θ cos θ = 1 pada sudut lancip.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyalahkan kesalahan tanpa menyertakan angka pembanding.</p>
  <h4>Keterkaitan</h4>
  <p>Mengasah daya kritis terhadap rumus yang ditemui di literatur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan klaim salah hanya secara lisan tanpa perhitungan penyangkal.</p>
  </details>
  <details>
  <summary><h3>D. Identitas bantu pada pembuktian sifat segitiga siku-siku</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hubungan antar-rasio sudut lancip α dan β dengan α + β = 90°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan identitas kofungsi dan Pythagoras pada soal geometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan sin α = cos β dan tan α · tan β = 1.</li>
    <li>Pembuktian cos²α + cos²β = 1.</li>
    <li>Keterkaitan langsung dengan segitiga siku-siku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena dua sudut lancip segitiga siku-siku saling berkomplemen (β = 90° − α), seluruh identitas kofungsi langsung menjadi sifat geometri segitiga tersebut. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi β = 90° − α. 2. Terapkan identitas kofungsi untuk menyeragamkan argumen ke α. 3. Selesaikan bukti dengan identitas Pythagoras atau kebalikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada segitiga siku-siku dengan sudut lancip α dan β, tan α tan β = tan α tan(90° − α) = tan α cot α = 1. Latihan: Buktikan sin²α + sin²β = 1 untuk segitiga siku-siku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Hukum Sinus dan Kosinus segitiga sembarang (Buku 16–17).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri dasar dengan identitas kofungsi Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus ini pada segitiga tumpul atau sembarang.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun argumen verifikasi ringkas untuk pembaca non-teknis</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan langkah aljabar menjadi penjelasan naratif yang jernih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan ekuivalensi dua rumus secara ringkas dan akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyebutkan identitas yang dipakai secara lugas.</li>
    <li>Menyertakan satu contoh numerik pendukung.</li>
    <li>Menyatakan batas domain berlakunya rumus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjelasan praktis yang baik selalu memadukan bukti simbolik singkat, contoh numerik konkret, dan pernyataan batas berlaku. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ringkas tujuan perbandingan dua rumus. 2. Tampilkan 2–3 baris penyederhanaan inti. 3. Tambahkan satu uji angka (misal θ = 30°) dan syarat sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena tan θ = sin θ / cos θ, menulis tinggi sebagai d tan θ selalu setara dengan d sin θ / cos θ selama sudut di bawah 90°. Latihan: Buat penjelasan singkat 3 kalimat bahwa (1 − cos²θ) selalu sama dengan sin²θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengorbankan ketelitian matematis demi penyederhanaan bahasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab aplikasi sebelum pembahasan taksiran numerik di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjelaskan secara kabur tanpa menyertakan contoh angka atau syarat domain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menaksir Kesetaraan Bentuk dan Pengujian Numerik Terkendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menggunakan perhitungan desimal terukur dan sudut uji strategis untuk menyaring dugaan identitas sebelum melakukan pembuktian simbolik.</p>
  <details>
  <summary><h3>A. Pemilihan sudut uji strategis yang bebas kebetulan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari sudut terlalu sederhana (seperti 0 atau π/2) yang sering memberi positif palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih nilai sudut asimetris (seperti θ = 0,7 rad atau θ = π/6) untuk uji saring.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan θ = 0 (sin 0 = 0 menyamarkan kesalahan faktor).</li>
    <li>Kelemahan θ = π/4 (sin = cos sehingga pertukaran tidak terdeteksi).</li>
    <li>Keunggulan θ = π/6 atau nilai sembarang dalam radian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut uji yang terlalu simetris seperti 0 atau π/4 berisiko menyembunyikan kekeliruan pertukaran fungsi sin dan cos sehingga menghasilkan kecocokan palsu. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hindari memilih hanya θ = 0, π/4, atau π/2. 2. Gunakan θ = π/6 (nilai sin = 1/2 dan cos = √3/2 berbeda jelas) serta satu sudut di Kuadran II. 3. Pastikan kedua ruas terdefinisi di titik uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim palsu sin θ = cos θ tampak benar di θ = π/4 (keduanya 0,7071), namun langsung gugur di θ = π/6 (0,5000 ≠ 0,8660). Latihan: Pilih satu sudut uji yang langsung menggugurkan klaim tan θ = cot θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjadikan uji saring sebagai bukti mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Menajamkan keterampilan uji awal dari Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji θ = 0 dan menyimpulkan identitas benar.</p>
  </details>
  <details>
  <summary><h3>B. Toleransi pembulatan desimal saat membandingkan dua ruas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan selisih akibat pembulatan kalkulator dari perbedaan matematis sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas toleransi (misal 10⁻⁴) saat mengevaluasi secara numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh pembulatan 4 angka desimal terhadap pecahan.</li>
    <li>Contoh selisih 0,0001 yang wajar vs selisih 0,05 yang bermakna.</li>
    <li>Penggunaan modus angka penuh (unrounded) pada kalkulator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat membandingkan evaluasi numerik dengan nilai eksak yang dibulatkan, periksa seluruh rantai sampai minimal empat angka di belakang koma agar perbedaan kecil tidak terlewat. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kedua ruas dengan ketelitian minimal 4–6 desimal. 2. Bandingkan selisih mutlak |LHS − RHS|. 3. Bila selisih lebih besar dari 10⁻³, curigai klaim bukan identitas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = 0,5 rad, sin²(0,5) + cos²(0,5) = 0,229849 + 0,770151 = 1,000000; pembulatan kasar 0,23 + 0,77 = 1,00 dapat menyembunyikan galat kecil di tempat lain. Latihan: Evaluasi LHS dan RHS dari (1 − cos θ)/sin θ = sin θ/(1 + cos θ) pada θ = 0,8 rad dengan 4 desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis galat floating-point IEEE 754 secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan komputasi sederhana dengan ketelitian simbol Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan 0,50 dan 0,52 sama karena keduanya dekat dengan 0,5.</p>
  </details>
  <details>
  <summary><h3>C. Uji tanda di empat kuadran sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada perbedaan tanda tersembunyi antara ekspresi awal dan hasil penyederhanaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil satu sudut sampel dari tiap kuadran I–IV.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan khusus bentuk yang memuat √(...) atau fungsi ganjil.</li>
    <li>Contoh kegagalan di Kuadran III–IV akibat melupakan nilai mutlak.</li>
    <li>Tabel cek tanda sederhana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas palsu yang melibatkan penarikan akar sering bernilai benar di Kuadran I namun berlawanan tanda di Kuadran II, III, atau IV. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan 4 sudut wakil: π/6 (KI), 5π/6 (KII), 7π/6 (KIII), 11π/6 (KIV). 2. Cek tanda positif/negatif kedua ruas pada keempat kuadran. 3. Jika satu kuadran berbeda tanda, klaim bukan identitas global.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim sin θ = √(1 − cos²θ) cocok di KI dan KII, tetapi gagal di KIII (sin(7π/6) = −1/2 ≠ +1/2). Latihan: Uji kesetaraan √(1 + tan²θ) dan sec θ di keempat kuadran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pengenalan dasar kuadran dari Buku 04.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pembahasan kesalahan nilai mutlak pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menguji setelah Kuadran I terlihat cocok.</p>
  </details>
  <details>
  <summary><h3>D. Memanfaatkan tabel nilai cepat untuk mendeteksi bentuk setara</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel evaluasi 3 titik guna mencocokkan bentuk misterius dengan kandidat fungsi dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan hasil penyederhanaan sebelum melakukan manipulasi panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian 3 nilai θ pada ekspresi yang belum disederhanakan.</li>
    <li>Pencocokan pola dengan sin, cos, tan, sec, csc, cot.</li>
    <li>Pembuktian aljabar sebagai langkah pengesahan akhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi pada tiga sudut berbeda memungkinkan pembaca menebak target penyederhanaan secara akurat sehingga pembuktian aljabar memiliki arah yang jelas. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai ekspresi pada θ = π/6, π/4, dan π/3. 2. Bandingkan dengan tabel nilai enam fungsi trigonometri dasar. 3. Setelah menemukan kandidat cocok, buktikan secara aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspresi E(θ) menghasilkan √3/3 di π/6, 1 di π/4, dan √3 di π/3 — pola ini mengarah kuat ke tan θ. Latihan: Taksir hasil sederhana (sec θ − cos θ)/tan θ dengan mengevaluasi pada π/6, π/4, dan π/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berhenti di tahap tebakan tanpa bukti simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu siswa mengatasi soal 'sederhanakanlah' yang tidak memberi petunjuk ruas kanan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tebakan tabel pasti benar tanpa menurunkan buktinya.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan batas kapan uji numerik harus berhenti</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan transisi tegas dari eksplorasi numerik ke pembuktian deduktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memposisikan uji numerik sebagai alat saring, bukan bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji numerik gagal → klaim gugur seketika.</li>
    <li>Uji numerik lolos → lanjutkan bukti aljabar.</li>
    <li>Disiplin pelaporan hasil uji.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam matematika formal, sejuta kecocokan numerik tidak mampu membuktikan satu identitas, sedangkan satu contoh penyangkal cukup untuk membatalkannya. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan maksimal 2–3 uji sudut strategis untuk menyaring klaim. 2. Bila ada ketidakcocokan, berhenti dan laporkan contoh penyangkal. 3. Bila cocok semua, lanjutkan bukti aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji f(θ) = sin(2θ) − 2 sin θ cos θ pada 10 sudut tidak membuktikan nilainya selalu nol; tetap diperlukan pembuktian identitas. Latihan: Jelaskan perbedaan logis antara 'tidak ditemukan penyangkal' dan 'terbukti identitas'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian probabilistik ilmu komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani eksplorasi numerik dengan ketelitian simbol di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tabel 5 baris angka sudah cukup sebagai pengganti bukti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Identitas, Konvensi Penulisan, dan Ketelitian Simbol</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas disiplin notasi trigonometri yang menjamin kejelasan komunikasi matematis dan mencegah salah tafsir antara pangkat, invers, dan argumen.</p>
  <details>
  <summary><h3>A. Konvensi pangkat fungsi vs pangkat argumen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas sin²θ = (sin θ)² dari sin(θ²) dan sin(2θ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menulis notasi pangkat trigonometri tanpa ambiguitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sin²θ artinya (sin θ)².</li>
    <li>sin(θ²) artinya sinus dari kuadrat sudut θ.</li>
    <li>Peringatan khusus: sin⁻¹θ selalu berarti arcsin θ, bukan 1/sin θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi baku menulis (sin θ)^n sebagai sin^n θ berlaku untuk bilangan bulat positif n, namun pengecualian wajib berlaku untuk n = −1 yang melambangkan fungsi invers. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk pangkat n ≥ 2, sin^n θ ditulis sebagai (sin θ)^n saat menghitung. 2. Untuk argumen berpangkat, wajib beri tanda kurung sin(θ²). 3. Untuk kebalikan perkalian, tulis 1/sin θ atau csc θ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = π/2, sin²(π/2) = 1² = 1, sedangkan sin((π/2)²) = sin(π²/4) ≈ 0,624. Latihan: Hitung dan bandingkan cos²(π/3) dengan cos((π/3)²).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi penulisan fungsi hiperbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan sumber salah baca terbesar pada kalkulator ilmiah dan kode program.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sin²θ = sin(θ²) atau (sin θ)⁻¹ = arcsin θ.</p>
  </details>
  <details>
  <summary><h3>B. Konsistensi penggunaan tanda kurung pada argumen majemuk</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah tafsir seperti sin θ + 1 (berarti (sin θ) + 1) vs sin(θ + 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan tanda kurung penjelas pada setiap argumen lebih dari satu suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan keterbacaan: sin(θ + 1) vs (sin θ) + 1.</li>
    <li>Ambiguitas pada sin 2θ cos θ vs sin(2θ cos θ).</li>
    <li>Penulisan rapat dan jernih pada pecahan bertingkat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda kurung eksplisit menghilangkan ambiguitas urutan operasi ketika fungsi trigonometri berdampingan dengan penjumlahan atau perkalian. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selalu bungkus argumen yang berisi tanda +, −, atau pecahan dalam kurung. 2. Bila ada konstanta di luar fungsi, letakkan di depan seperti 2 sin θ. 3. Periksa kembali letak penutup kurung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sin(π/6) + 1 = 0,5 + 1 = 1,5, sedangkan sin(π/6 + 1) = sin(1,5236) ≈ 0,9989. Latihan: Beri tanda kurung tegas pada ekspresi 'sin θ cos θ + sin θ' agar urutannya tidak ambigu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaksis parser bahasa pemrograman tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan kerapian seluruh bukti pada Bab 19–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan kurung pada pembilang atau penyebut pecahan panjang.</p>
  </details>
  <details>
  <summary><h3>C. Konsistensi variabel sudut dalam satu identitas</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar θ, x, α, dan t tidak tertukar di tengah pembuktian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ulang langkah dengan satu nama variabel yang konsisten dari awal hingga akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Larangan mengganti x menjadi θ tanpa pemberitahuan di tengah bukti.</li>
    <li>Perbedaan identitas satu variabel dengan identitas dua variabel (α, β).</li>
    <li>Penulisan syarat domain dengan variabel yang seragam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergantian nama variabel di tengah pembuktian dapat menimbulkan kesan adanya dua sudut berbeda yang seharusnya tidak digabung oleh identitas satu sudut. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa variabel yang digunakan pada soal awal (misal x atau t). 2. Pertahankan variabel tersebut pada setiap baris bukti. 3. Tuliskan syarat domain menggunakan variabel yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika soal meminta verifikasi 1 + tan²x = sec²x, hindari menulis tan²θ di baris kedua. Latihan: Perbaiki konsistensi variabel pada bukti yang mencampur t dan θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi indeks vektor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin kerapian editorial dalam karya tulis maupun ujian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis sin²x + cos²y = 1 seolah sama dengan 1.</p>
  </details>
  <details>
  <summary><h3>D. Penulisan satuan derajat vs radian secara disiplin</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pencampuran simbol ° dengan bilangan radian tanpa satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai 90° saat berderajat dan π/2 saat beradian secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan: θ berderajat memakai tanda ° eksplisit.</li>
    <li>Aturan: tanpa tanda ° berarti radian.</li>
    <li>Konsistensi pada identitas kofungsi dan periodik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radian adalah rasio tak berdimensi sehingga tidak memerlukan simbol satuan, sedangkan derajat wajib ditandai simbol ° agar tidak tertukar. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih satu sistem sudut sesuai soal (derajat atau radian). 2. Pertahankan tanda ° di setiap konstanta sudut jika memakai derajat. 3. Jangan pernah menulis (π/2 − θ°) atau (90° − π/6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh benar: sin(90° − θ) = cos θ (θ dalam derajat) atau sin(π/2 − θ) = cos θ (θ dalam radian). Latihan: Koreksi penulisan campuran 'sin(180° − x) = sin(x) dengan x = π/6'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus konversi derajat-radian dari Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan keabsahan seluruh pernyataan domain.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda ° pada sin 90 sehingga kalkulator radian menghitung sin(90 rad).</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan tanda '=' yang akurat (tanpa menyalahgunakan '⇒')</h3></summary>
  <p><strong>Catatan:</strong> Menegakkan penggunaan tanda kesamaan '=' dalam rantai ekspresi aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan '=' (untuk ekspresi bernilai sama) dan '⇒' (untuk implikasi antar-pernyataan).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda '=' menghubungkan dua ekspresi matematika.</li>
    <li>Tanda '⇒' menghubungkan dua kalimat atau persamaan.</li>
    <li>Struktur bukti vertikal yang sesuai kaidah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda sama dengan (=) menghubungkan ekspresi bernilai setara, sedangkan tanda implikasi (⇒) dipakai antara pernyataan penuh seperti 'sin²θ + cos²θ = 1 ⇒ cos²θ = 1 − sin²θ'. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan '=' bila melanjutkan nilai dari ekspresi di baris sebelumnya. 2. Gunakan '⇒' hanya untuk menurunkan satu persamaan utuh dari persamaan utuh lain. 3. Hindari tanda panah tunggal '→' di dalam bukti formal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh tepat: cos²θ = 1 − sin²θ ⇒ cos²(π/3) = 1 − 3/4 = 1/4. Latihan: Koreksi penggunaan tanda '=' dan '⇒' pada sebaris rantai manipulasi pecahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simbol logika predikat tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mematangkan gaya penulisan matematis sebelum Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis '= sin θ = cos θ' pada pernyataan yang sebenarnya berbeda makna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Transformasi Ekspresi Trigonometri ke Satu Fungsi Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan strategis menyatakan suatu ekspresi campuran hanya dalam satu fungsi target (misalnya hanya dalam sin θ atau hanya dalam tan θ) beserta pemantauan tanda kuadrannya.</p>
  <details>
  <summary><h3>A. Menyatakan seluruh fungsi trigonometri dalam sin θ saja</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi cos, tan, cot, sec, dan csc menjadi ekspresi aljabar dari sin θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ulang sebarang ekspresi hanya memakai sin θ pada kuadran tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>cos θ = ±√(1 − sin²θ) sesuai kuadran.</li>
    <li>tan θ = sin θ / (±√(1 − sin²θ)).</li>
    <li>csc θ = 1/sin θ tanpa akar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan identitas Pythagoras dan tanda kuadran, kelima fungsi trigonometri lain dapat dinyatakan seluruhnya sebagai fungsi aljabar dari sin θ. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tanda cos θ dari kuadran θ yang diketahui. 2. Ganti cos θ dengan ±√(1 − sin²θ). 3. Turunkan tan, cot, dan sec dari rasio dan kebalikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Kuadran I, cos θ = √(1 − sin²θ) dan sec θ = 1/√(1 − sin²θ). Latihan: Nyatakan cot θ dan tan θ hanya dalam sin θ untuk θ di Kuadran II.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku tanpa kepastian kuadran bila tanpa tanda mutlak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teknik penting pada substitusi trigonometri kalkulus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan tanda negatif pada akar ketika θ berada di Kuadran II atau III.</p>
  </details>
  <details>
  <summary><h3>B. Menyatakan seluruh fungsi trigonometri dalam cos θ saja</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi sin, tan, cot, sec, dan csc ke dalam bentuk aljabar dari cos θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi ekspresi campuran menjadi satu variabel u = cos θ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sin θ = ±√(1 − cos²θ).</li>
    <li>sec θ = 1/cos θ.</li>
    <li>Penerapan pada ekspresi kuadratik tanpa akar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika ekspresi hanya memuat pangkat genap sinus seperti sin²θ, substitusi sin²θ = 1 − cos²θ langsung menghasilkan polinomial murni dalam cos θ tanpa tanda ±. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah semua sinus berpangkat genap. 2. Bila ya, ganti langsung sin²θ = 1 − cos²θ. 3. Bila ganjil, sertakan tanda sesuai kuadran saat memakai ±√(1 − cos²θ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2 sin²θ + 3 cos θ − 1 = 2(1 − cos²θ) + 3 cos θ − 1 = −2 cos²θ + 3 cos θ + 1. Latihan: Ubah 3 cos²θ − sin²θ + 2 hanya dalam cos θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan persamaan kuadratik (dibahas di Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik penyederhanaan langsung untuk persamaan trigonometri Buku 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah sin θ menjadi 1 − cos θ tanpa akar atau kuadrat.</p>
  </details>
  <details>
  <summary><h3>C. Menyatakan seluruh fungsi dalam tan θ dan sec θ</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi ekspresi berbentuk rasional ke dalam bentuk polinomial tan θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan identitas 1 + tan²θ = sec²θ untuk mengeliminasi sec²θ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>sec²θ = 1 + tan²θ tanpa tanda akar.</li>
    <li>sec θ = ±√(1 + tan²θ) sesuai kuadran.</li>
    <li>Rasio sin θ/cos θ = tan θ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ekspresi yang memuat sec²θ dan tan θ, substitusi langsung sec²θ = 1 + tan²θ segera mereduksi seluruh ekspresi menjadi polinomial dalam tan θ. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti sec²θ menjadi 1 + tan²θ. 2. Ganti cot θ menjadi 1/tan θ. 3. Gabungkan suku sejenis dan sederhanakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sec²θ − 2 tan θ − 3 = (1 + tan²θ) − 2 tan θ − 3 = tan²θ − 2 tan θ − 2. Latihan: Nyatakan 2 sec²θ + 5 tan θ − 4 hanya dalam tan θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup substitusi Weierstrass tan(θ/2) (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk persamaan tangen–sekan di Buku 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda dengan menulis sec²θ = tan²θ − 1.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi eliminasi parameter sudut pada kurva sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menghapus parameter θ dari pasangan x = a cos θ, y = b sin θ memakai identitas utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan parametrik dasar ke persamaan kartesius lingkaran atau elips.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi cos θ = x/a dan sin θ = y/b.</li>
    <li>Substitusi ke cos²θ + sin²θ = 1.</li>
    <li>Hasil akhir (x/a)² + (y/b)² = 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Pythagoras memungkinkan penghapusan parameter sudut θ pada persamaan parametrik sehingga hubungan geometris langsung terlihat dalam koordinat (x, y). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isolasi fungsi trigonometri dari masing-masing persamaan x dan y. 2. Pilih identitas yang mengaitkan kedua fungsi (sin²+cos²=1 atau sec²−tan²=1). 3. Substitusi hingga θ lenyap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari x = 3 cos θ dan y = 2 sin θ, diperoleh (x/3)² + (y/2)² = 1 (elips). Latihan: Eliminasi parameter θ dari x = 4 sec θ dan y = 4 tan θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulus parametrik atau panjang busur.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan lintas-cabang antara Trigonometri dan Geometri Analitik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguadratkan x dan y sebelum membagi dengan koefisien a dan b.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi keutuhan domain setelah eliminasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan hasil transformasi tidak melanggar syarat domain asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyertakan syarat tanda dan pengecualian titik nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek syarat tan θ ≠ 0 saat menggunakan cot θ = 1/tan θ.</li>
    <li>Cek batas −1 ≤ x/a ≤ 1 pada elips.</li>
    <li>Verifikasi kembali dengan satu sudut sampel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun variabel sudut θ berhasil dihilangkan secara aljabar, rentang nilai fungsi trigonometri asal tetap membatasi domain koordinat hasil transformasi. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat rentang asal (misal −1 ≤ sin θ ≤ 1). 2. Terjemahkan ke batasan variabel baru. 3. Uji satu titik dari himpunan solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x = cos²θ dan y = sin²θ, eliminasi menghasilkan x + y = 1, tetapi terbatas hanya pada segmen 0 ≤ x ≤ 1 dan 0 ≤ y ≤ 1. Latihan: Tentukan batas nilai x dan y dari x = 2 sin θ, y = 2 cos θ − 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas domain topologis lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 19 dengan penegasan konsistensi domain.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar seluruh garis x + y = 1 padahal parameternya hanya berada di segmen [0, 1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Membandingkan Jalur Pembuktian dan Optimasi Langkah</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembaca menilai beberapa alternatif pembuktian yang sama sahnya berdasarkan kejelasan, keringkasan, dan daya tahan terhadap kesalahan aljabar.</p>
  <details>
  <summary><h3>A. Kriteria kualitas suatu bukti identitas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tiga tolok ukur: kesahihan logis, kelengkapan domain, dan keringkasan langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kualitas bukti di luar sekadar 'hasil akhirnya cocok'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesahihan logis: tidak ada langkah ilegal atau melingkar.</li>
    <li>Kelengkapan domain: seluruh pembagi dicatat ≠ 0.</li>
    <li>Keringkasan: tidak ada putaran substitusi berulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti yang ringkas dan jelas bukan hanya menghemat waktu, melainkan juga menekan peluang munculnya salah hitung tanda maupun kehilangan syarat domain. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan bukti valid secara deduktif. 2. Pastikan syarat domain tercantum. 3. Hitung jumlah baris dan identifikasi apakah ada langkah yang dapat diringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membuktikan tan θ cos θ = sin θ dalam 2 baris langsung lebih jelas daripada memperpanjangnya lewat identitas Pythagoras. Latihan: Bandingkan kejelasan dua draf bukti (1 − cos²θ) csc θ = sin θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut hanya satu bukti terbaik tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih refleksi kritis sebelum puncak kajian kasus Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukti yang panjang dan penuh pecahan otomatis lebih bermutu.</p>
  </details>
  <details>
  <summary><h3>B. Studi banding: jalur konjugat vs jalur pecahan biasa</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kecepatan kedua metode pada identitas berbentuk pecahan trigonometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rute yang tepat berdasarkan bentuk penyebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rute konjugat untuk satu pecahan berpenyebut 1 ± sin θ.</li>
    <li>Rute samakan penyebut untuk dua pecahan berpenyebut konjugat.</li>
    <li>Analisis jumlah langkah masing-masing.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan antara konjugat dan penyamaan penyebut bergantung pada apakah target ruas kanan berbentuk pecahan tunggal atau jumlah beberapa suku. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati jumlah pecahan di kedua ruas. 2. Bila ada dua pecahan berbeda penyebut sekawan, langsung samakan penyebut. 3. Bila satu pecahan menuju jumlah suku, gunakan konjugat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk cos θ/(1 − sin θ) − cos θ/(1 + sin θ) = 2 tan θ, langsung menyamakan penyebut jauh lebih singkat daripada merasionalkan masing-masing. Latihan: Pilih metode tercepat untuk membuktikan sin θ/(1 + cos θ) = csc θ − cot θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membatasi kebebasan eksplorasi pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kemampuan memilih strategi Bab 6–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengonversi ke konjugat dua kali berturut-turut sehingga berputar di tempat.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari jebakan over-simplification atau ekspansi berlebih</h3></summary>
  <p><strong>Catatan:</strong> Menjaga fokus pada target agar tidak menjabarkan ekspresi yang sebenarnya siap dicoret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menahan diri sebelum menjabarkan perkalian faktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trik: biarkan penyebut tetap terfaktor.</li>
    <li>Amati potensi pembatalan sebelum mendistribusikan.</li>
    <li>Contoh nyata penghematan 3 baris kerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membiarkan penyebut dalam bentuk terfaktor memudahkan pengamatan pembatalan faktor bersama setelah pembilang disederhanakan. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Saat menyamakan penyebut, tulis penyebut sebagai hasil kali (a)(b) tanpa segera dikalikan. 2. Sederhanakan pembilang terlebih dahulu. 3. Cari faktor di pembilang yang cocok dengan penyebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada [sin²θ + (1 + cos θ)²]/[sin θ(1 + cos θ)], biarkan penyebut terfaktor sehingga (1 + cos θ) langsung tercoret di baris akhir. Latihan: Terapkan prinsip ini pada cos θ/(1 − sin θ) − 1/cos θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila penyebut merupakan selisih kuadrat langsung (1 − sin θ)(1 + sin θ).</p>
  <h4>Keterkaitan</h4>
  <p>Menekan risiko kesalahan hitung pada Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengalikan sin θ(1 + cos θ) menjadi sin θ + sin θ cos θ sehingga faktor pencoretan tersembunyi.</p>
  </details>
  <details>
  <summary><h3>D. Mengidentifikasi identitas yang merupakan variasi dari identitas lain</h3></summary>
  <p><strong>Catatan:</strong> Melihat keserupaan pola di balik perubahan nama fungsi (misal pasangan sin–cos vs tan–cot).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mentransfer bukti dari keluarga sec–tan ke keluarga csc–cot secara simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simetri peran sin↔cos, tan↔cot, dan sec↔csc.</li>
    <li>Penghematan usaha dengan prinsip dualitas.</li>
    <li>Pengecekan tanda minus pada fungsi tertentu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak identitas pada keluarga kosekan–kotangen memiliki struktur aljabar yang persis simetris dengan identitas pada keluarga sekan–tangen. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan struktur identitas baru dengan identitas yang sudah pernah dibuktikan. 2. Periksa apakah menukar pasangan kofungsi menghasilkan struktur identik. 3. Verifikasi tanda masing-masing suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bukti (sec⁴θ − tan⁴θ) = sec²θ + tan²θ langsung memiliki kembaran simetris (csc⁴θ − cot⁴θ) = csc²θ + cot²θ. Latihan: Turunkan versi csc–cot yang setara dengan tan θ + 1/tan θ = sec θ csc θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pemeriksaan tanda khusus kofungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan penguasaan pola struktural menjelang akhir buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin bukti tanpa mengecek apakah tanda identitas tetap sama.</p>
  </details>
  <details>
  <summary><h3>E. Checklist peninjauan cepat sebelum melangkah ke Buku 11</h3></summary>
  <p><strong>Catatan:</strong> Menyusun evaluasi kesiapan mandiri sebelum berpindah ke Identitas Jumlah dan Selisih Sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan delapan identitas dasar dan teknik satu ruas telah dikuasai penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: Menurunkan 3 identitas Pythagoras tanpa melihat catatan.</li>
    <li>Cek 2: Menyelesaikan 3 bukti konjugat dan pemfaktoran.</li>
    <li>Cek 3: Konsistensi pencatatan domain dan tanda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan memasuki identitas jumlah-selisih pada Buku 11 bertumpu penuh pada kelancaran manipulasi identitas dasar yang dipelajari pada Buku 10. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji kemampuan menurunkan seluruh identitas fundamental dari lingkaran satuan. 2. Selesaikan 2 soal verifikasi acak dari Bab 15 tanpa bantuan. 3. Catat topik yang masih perlu diulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seseorang masih ragu menulis 1 + cot²θ = csc²θ atau mencoret suku penjumlahan, ulangi Bab 2 dan Bab 13 sebelum membuka Buku 11. Latihan: Lakukan evaluasi mandiri 3 soal dari Bab 15 dengan batas waktu 10 menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji materi jumlah-selisih sudut Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang kesiapan menuju kajian kasus puncak Bab 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke rumus lanjut sebelum dasar verifikasi kokoh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Kajian Kasus Verifikasi Berantai dan Sintesis Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan kajian kasus verifikasi berantai multi-tahap yang menggabungkan seluruh instrumen Bab 1–20 sekaligus menegaskan batas cakupan Buku 10 terhadap buku berikutnya.</p>
  <details>
  <summary><h3>A. Kajian kasus 1: verifikasi berantai tiga bentuk pecahan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesetaraan penuh (1 − cos θ)/sin θ = sin θ/(1 + cos θ) = csc θ − cot θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai dua teknik berbeda (konjugat dan pemecahan pecahan) dalam satu bukti utuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rantai A → B memakai konjugat (1 + cos θ).</li>
    <li>Rantai A → C memakai pemecahan penyebut monomial.</li>
    <li>Penggabungan syarat domain sin θ ≠ 0 dan cos θ ≠ −1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas tiga bentuk memperlihatkan bagaimana ekspresi yang sama dapat berganti rupa sesuai kebutuhan analisis, baik rasional maupun selisih fungsi kebalikan. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buktikan A = B lewat konjugat. 2. Buktikan A = C lewat pemecahan pecahan 1/sin θ − cos θ/sin θ. 3. Gabungkan ketiga syarat domain dan uji satu sudut sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = π/2, A = 1, B = 1, dan C = 1 − 0 = 1. Latihan: Buktikan rantai (1 + sin θ)/cos θ = cos θ/(1 − sin θ) = sec θ + tan θ beserta syarat domainnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan metode integrasi kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan teknik Bab 6, Bab 7, dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa cos θ = −1 menyebabkan penyebut B menjadi nol.</p>
  </details>
  <details>
  <summary><h3>B. Kajian kasus 2: verifikasi identitas simetris pangkat tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan (sin⁶θ + cos⁶θ) + 3 sin²θ cos²θ = 1 dan variasi selisihnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan faktorisasi kubus, pemisahan suku, dan identitas Pythagoras.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktorisasi a³ + b³ dengan a = sin²θ, b = cos²θ.</li>
    <li>Reduksi memakai a + b = 1.</li>
    <li>Verifikasi silang memakai θ = π/6.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kajian pangkat tinggi menegaskan kekuatan memandang identitas trigonometri melalui lensa struktur polinomial aljabar. Sumber: (Lippman &amp; Rasmussen, 2017), Precalculus: An Investigation of Functions (OpenTextBookStore, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Nyatakan sin⁶θ + cos⁶θ sebagai (sin²θ)³ + (cos²θ)³. 2. Faktorkan dan ganti sin²θ + cos²θ = 1. 3. Tambahkan 3 sin²θ cos²θ dan amati bentuk akhir bernilai 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada θ = π/6, (1/2)⁶ + (√3/2)⁶ + 3(1/4)(3/4) = 1/64 + 27/64 + 36/64 = 64/64 = 1. Latihan: Buktikan (sin⁴θ + cos⁴θ) + 2 sin²θ cos²θ = 1 dan uji pada θ = π/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan rumus sudut ganda atau ekspansi binomial Newton.</p>
  <h4>Keterkaitan</h4>
  <p>Memantapkan penguasaan aljabar identitas tingkat lanjut.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung pangkat (√3/2)⁶ sehingga gagal memverifikasi angka.</p>
  </details>
  <details>
  <summary><h3>C. Kajian kasus 3: audit dan perbaikan bukti cacat multi-langkah</h3></summary>
  <p><strong>Catatan:</strong> Menelaah satu contoh pembuktian yang tampak meyakinkan namun memuat dua kesalahan tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kesalahan pencoretan nol serta asumsi tanda akar dalam draf bukti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi langkah ilegal pada draf.</li>
    <li>Koreksi menggunakan metode temu tengah atau satu ruas.</li>
    <li>Penulisan ulang versi bersih berdomain lengkap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Melatih mata untuk menangkap kesalahan halus di dalam bukti orang lain adalah puncak pemahaman aturan verifikasi identitas. Sumber: (Abramson, 2021), Algebra and Trigonometry 2e (OpenStax, Bab 9.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca tiap baris dan uji dengan θ = 7π/6 (Kuadran III) serta θ = π/4. 2. Tandai baris pertama tempat nilai numerik berubah atau melanggar aturan aljabar. 3. Tulis ulang bukti yang benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Draf yang menulis √(1 − sin²θ) = cos θ tanpa syarat kuadran gagal di θ = 7π/6 karena LHS = +√3/2 sementara RHS = −√3/2. Latihan: Temukan dan perbaiki cacat logika pada klaim 'sin θ/(1 − cos θ) = (sin θ)/1 − sin θ/cos θ'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji kembali identitas di luar ruang lingkup Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh pelajaran Bab 13 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya baris pertama dan terakhir tanpa mengaudit transisi tengah.</p>
  </details>
  <details>
  <summary><h3>D. Sintesis pustaka strategi verifikasi Buku 10</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh strategi ke dalam satu diagram alur keputusan praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menavigasi sebarang soal identitas dasar memakai urutan keputusan yang jelas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Bersihkan argumen (−θ) dan (π/2 − θ).</li>
    <li>Langkah 2: Cek pemfaktoran, FPB, atau identitas Pythagoras langsung.</li>
    <li>Langkah 3: Gunakan konjugat, samakan penyebut, atau ubah semua ke sin–cos.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memiliki alur keputusan ringkas mengubah penyelesaian soal verifikasi dari tebak-tebakan menjadi proses analitik yang dapat diulang secara konsisten. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan alur 3 tahap di atas pada setiap soal baru. 2. Selalu tutup bukti dengan pengecekan satu sudut sampel. 3. Pastikan syarat domain tertera jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tan(−θ) + cot(π/2 − θ) = 0, Langkah 1 langsung memberi −tan θ + tan θ = 0 tanpa perlu langkah lain. Latihan: Terapkan diagram alur 3 tahap untuk menyederhanakan (1 + tan²(−θ))/(1 + cot²(π/2 − θ)) menjadi nilai konstanta tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan identitas jumlah-selisih Buku 11 ke dalam alur dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi ringkasan eksekutif seluruh 21 bab Buku 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke langkah paling rumit sebelum membersihkan argumen negatif.</p>
  </details>
  <details>
  <summary><h3>E. Peta transisi menuju Buku 11–15 dan batas cakupan rumpun</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas akhir Buku 10 dan menghubungkannya dengan buku lanjutan dalam Rumpun 03.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan topik mana yang sudah selesai di Buku 10 dan mana yang dilanjutkan pada Buku 11–15.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 11: Identitas Jumlah dan Selisih Sudut.</li>
    <li>Buku 12–13: Identitas Sudut Ganda, Turun Pangkat, dan Hasil Kali.</li>
    <li>Buku 14–15: Persamaan dan Pertidaksamaan Trigonometri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 10 menuntaskan seluruh identitas fundamental satu sudut dan teknik verifikasinya; perluasan ke kombinasi dua sudut serta pencarian himpunan penyelesaian persamaan menjadi fokus buku berikutnya dalam rumpun ini. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 7.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi apakah ekspresi masih melibatkan satu sudut tunggal θ atau sudah dua sudut (α ± β). 2. Gunakan instrumen Buku 10 untuk verifikasi dasar dan penyederhanaan. 3. Lanjutkan ke Buku 11–15 sesuai topik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembuktian sin²θ + cos²θ = 1 adalah ranah Buku 10; pembuktian sin(α + β) = sin α cos β + cos α sin β adalah ranah Buku 11; penyelesaian 2 sin²θ − 1 = 0 adalah ranah Buku 14. Latihan: Kelompokkan tiga soal berikut ke Buku 10, 11, atau 14: (a) sec θ − cos θ = tan θ sin θ, (b) cos(2θ) = 1 − 2 sin²θ, (c) tan θ = √3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan silabus lengkap di luar cabang Trigonometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 21 bab Blueprint Buku 10 secara utuh dan terarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh materi identitas dan persamaan trigonometri sudah berakhir di Buku 10.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan primer dan buku ajar akademik standar yang melandasi seluruh definisi identitas fundamental, teknik verifikasi, syarat domain, serta evaluasi contoh pada Buku 10.</p>
<ul>
  <li>Abramson, J. (2021). <em>Precalculus 2e</em> (Bab 7.1 Simplifying and Verifying Trigonometric Identities). OpenStax, Rice University. https://openstax.org/books/precalculus-2e/pages/7-1-simplifying-and-verifying-trigonometric-identities</li>
  <li>Abramson, J. (2021). <em>Algebra and Trigonometry 2e</em> (Bab 9.1 Verifying Trigonometric Identities and Using Trigonometric Identities to Simplify Trigonometric Expressions). OpenStax, Rice University. https://openstax.org/books/algebra-and-trigonometry-2e/pages/9-introduction-to-trigonometric-identities-and-equations</li>
  <li>Lippman, D., &amp; Rasmussen, M. (2017). <em>Precalculus: An Investigation of Functions</em> (Bab 7.1 Solving Trigonometric Equations with Identities). OpenTextBookStore. https://math.libretexts.org/Bookshelves/Precalculus/Book%3A_Precalculus__An_Investigation_of_Functions_(Lippman_and_Rasmussen)/07%3A_Trigonometric_Equations_and_Identities/7.01%3A_Solving_Trigonometric_Equations_with_Identities</li>
</ul>
</details>
