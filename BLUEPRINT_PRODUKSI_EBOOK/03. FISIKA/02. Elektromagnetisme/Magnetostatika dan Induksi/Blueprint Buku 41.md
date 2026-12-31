<h1>Hukum Biot-Savart: Menghitung Medan dari Arus</h1>

<h2>Daftar Bab Buku 41</h2>

<p><strong>Batas Cakupan:</strong> Hukum Biot–Savart untuk arus garis I, permukaan K, dan volume J; medan dari kawat lurus berhingga dan tak hingga; loop poligon dan busur; loop lingkaran di sepanjang sumbu z; kumparan Helmholtz dan anti-Helmholtz; solenoida berhingga dan tak hingga; toroid; superposisi medan dan komputasi numerik diskrit; perbandingan terhadap Hukum Ampère; potensial vektor magnetik A pengantar; serta aplikasi elektromagnet MRI. TIDAK membahas penurunan penuh Hukum Ampère (milik Buku 42 Elektromagnetisme), tidak membahas gaya Lorentz dan motor DC dasar (milik Buku 40), dan tidak membahas induktansi serta transformator.</p>

<p>Ringkasan arsitektur buku: 18 bab dan 91 subbab (Bab 1: 6 subbab; Bab 2–18: 5 subbab), merujuk Griffiths (2024) dan Purcell &amp; Morin (2013).</p>

<ol>
<li>Bab 1: Fondasi Hukum Biot–Savart dan Batas Cakupan (6 subbab)</li>
<li>Bab 2: Medan dari Kawat Lurus Berhingga dan Tak Hingga (5 subbab)</li>
<li>Bab 3: Medan dari Loop Poligon dan Segmen Bersudut (5 subbab)</li>
<li>Bab 4: Medan dari Loop Lingkaran pada Sumbu z (5 subbab)</li>
<li>Bab 5: Kumparan Helmholtz dan Medan Hampir Seragam (5 subbab)</li>
<li>Bab 6: Solenoida Berhingga dan Tak Hingga (5 subbab)</li>
<li>Bab 7: Toroid dan Kurungan Medan Tertutup (5 subbab)</li>
<li>Bab 8: Arus Permukaan Lembar dan Arus Volume Silinder (5 subbab)</li>
<li>Bab 9: Superposisi Kompleks dan Metode Cakram/Bola Berputar (5 subbab)</li>
<li>Bab 10: Komputasi Numerik Biot–Savart untuk Geometri Sembarang (5 subbab)</li>
<li>Bab 11: Perbandingan Biot–Savart dengan Hukum Ampère (5 subbab)</li>
<li>Bab 12: Sifat Energi Medan Magnet dan Aplikasi MRI (Pengantar) (5 subbab)</li>
<li>Bab 13: Eksperimen dan Verifikasi Hukum Biot–Savart di Laboratorium (5 subbab)</li>
<li>Bab 14: Studi Kasus 1: Merancang Magnet Solenoida Laboratorium (5 subbab)</li>
<li>Bab 15: Studi Kasus 2: Pemetaan Medan Kabel Daya dan Lingkungan (5 subbab)</li>
<li>Bab 16: Medan dari Konfigurasi Arus Tiga Dimensi dan Dipol (5 subbab)</li>
<li>Bab 17: Potensial Vektor Magnetik A (Pengantar) (5 subbab)</li>
<li>Bab 18: Ringkasan Rumus, Kesalahan Umum, dan Uji Mandiri (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Fondasi Hukum Biot–Savart dan Batas Cakupan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan fondasi hukum biot–savart dan batas cakupan berdasarkan Hukum Biot–Savart.</p>
  <details>
  <summary><h3>A. Dari Percobaan Oersted ke Rumus Diferensial Biot–Savart</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hukum sumber medan magnet dari elemen arus I dl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan rumus vektor dan skalar dB = (µ₀ I / 4π) (dl × r̂) / r².</p>
  <h4>Poin bahasan</h4><p>Hubungan analogi terhadap hukum Coulomb listrik; arah tegak lurus dl dan r̂.</p>
  <h4>Definisi &amp; notasi</h4><p>dB = (µ₀ I / 4π) (dl × r̂) / r², dengan µ₀ = 4π × 10⁻⁷ T·m/A (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi semua jarak ke meter dan arus ke Ampere sebelum integrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elemen arus I = 5 A panjang dl = 1 mm pada jarak r = 0,10 m tegak lurus r̂ menghasilkan dB = 5.00e-08 T. Latihan: Hitung dB bila sudut antara dl dan r̂ adalah 30°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan hukum Ampère penuh (milik Buku 42).</p>
  <h4>Keterkaitan</h4><p>Dasar seluruh integrasi Bab 2–10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor sin θ dalam perkalian silang dl × r̂.</p>
  </details>
  <details>
  <summary><h3>B. Batas Disiplin Terhadap Buku 40 dan Buku 42</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan gaya oleh B (Buku 40), sumber B integral (Buku 41), dan simetri Ampère (Buku 42).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu soal diselesaikan dengan Biot–Savart atau Ampère.</p>
  <h4>Poin bahasan</h4><p>Buku 40: F = qv×B &amp; IL×B; Buku 41: B dari integral arus (Biot–Savart); Buku 42: hukum Ampère dan induktansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Biot–Savart berlaku umum untuk semua geometri arus tunak; Ampère praktis hanya saat simetri tinggi (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Biot–Savart untuk kawat pendek, loop tunggal, atau titik di luar sumbu simetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Medan pada sumbu loop lingkaran tunggal tidak punya simetri cukup untuk Ampère sehingga wajib dihitung dengan Biot–Savart. Latihan: Pilah 3 kasus (segmen kawat 5 cm, solenoida tak hingga, gaya Lorentz).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas induktansi diri L atau hukum Faraday.</p>
  <h4>Keterkaitan</h4><p>Menjaga bebas tumpang tindih lintas buku.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memakai hukum Ampère sederhana pada segmen kawat berhingga.</p>
  </details>
  <details>
  <summary><h3>C. Konstanta Permeabilitas Vakum µ₀ dan Hubungan dengan c</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan nilai µ₀ = 4π × 10⁻⁷ N/A² serta hubungannya dengan ε₀ dan laju cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi 1/√(µ₀ ε₀) = c.</p>
  <h4>Poin bahasan</h4><p>Orde besaran µ₀/(4π) = 10⁻⁷ T·m/A yang memudahkan hitung cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>c = 1 / √(µ₀ ε₀) (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan µ₀/(4π) = 10⁻⁷ untuk mempercepat evaluasi numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 1/√(4π×10⁻⁷ × 8,854×10⁻¹²) = 2,998 × 10⁸ m/s = c. Latihan: Tuliskan satuan SI setara µ₀ dalam H/m dan T·m/A.</p>
  <h4>Batas Cakupan</h4><p>Koreksi redefinisi SI 2019 dijelaskan singkat tanpa metrologi lanjut.</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh bab perhitungan.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan pangkat µ₀ sebagai 10⁻⁹ atau 10⁻⁵.</p>
  </details>
  <details>
  <summary><h3>D. Vektor Posisi Sumber r′, Titik Uji r, dan Separasi ℛ</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan notasi standar Griffiths untuk menghindari salah tanda dalam integral vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung vektor separasi ℛ = r − r′ dan unit vektor ℛ̂.</p>
  <h4>Poin bahasan</h4><p>r′ lokasi elemen arus; r lokasi titik pengamatan; ℛ = r − r′; ℛ̂ = ℛ / |ℛ|.</p>
  <h4>Definisi &amp; notasi</h4><p>dB(r) = (µ₀ I / 4π) (dl′ × ℛ̂) / ℛ² (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar selalu kedua titik sumber dan pengamatan pada sumbu Kartesius/silinder sebelum berhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sumber di r′ = (0, 0, 2) m dan titik uji di r = (3, 0, 2) m memiliki ℛ = (3, 0, 0) m dan ℛ̂ = (1, 0, 0). Latihan: Hitung ℛ jika titik uji berada di (0, 4, 2) m.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas potensial vektor A lanjut secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Alat matematika inti Bab 2–8.</p>
  <h4>Kesalahan umum</h4><p>Menukar arah ℛ menjadi r′ − r sehingga tanda arah medan B terbalik.</p>
  </details>
  <details>
  <summary><h3>E. Syarat Arus Tunak (Steady Current) dan Keterbatasan Statis</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa Biot–Savart tepat hanya bila kerapatan arus konstan terhadap waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa kondisi ∇ · J = 0 sebelum menerapkan Biot–Savart.</p>
  <h4>Poin bahasan</h4><p>Arus kontinu tanpa penumpukan muatan (∂ρ/∂t = 0); batas kuasi-statis frekuensi rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas berlaku: panjang alat ≪ λ gelombang EM (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu bahwa jalur arus membentuk lintasan tertutup penuh untuk realisasi fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat pendek terisolasi secara fisik tidak mungkin memiliki arus tunak tanpa sumber/tampungan; Biot–Savart segmen tunggal dipakai sebagai blok superposisi rangkaian tertutup. Latihan: Jelaskan mengapa gelombang radio GHz melanggar asumsi Biot–Savart statis.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Jefimenko berubah waktu berada di elektrodinamika lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas asumsi Bab 17 Buku 40.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Biot–Savart mentah pada antena pemancar pulsa nanodetik.</p>
  </details>
  <details>
  <summary><h3>F. Bentuk Umum Biot–Savart untuk Arus Permukaan K dan Volume J</h3></summary>
  <p><strong>Catatan:</strong> Memperluas hukum dari kawat tipis ke pelat arus dan silinder berarus padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pasangan I dl, K dA, dan J dτ beserta satuannya.</p>
  <h4>Poin bahasan</h4><p>I (A) garis; K (A/m) permukaan; J (A/m²) volume.</p>
  <h4>Definisi &amp; notasi</h4><p>B(r) = (µ₀/4π) ∫ (J(r′) × ℛ̂)/ℛ² dτ′ (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemeriksaan dimensi sebelum mengganti I dl menjadi K dA atau J dτ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pita tembaga lebar w = 0,02 m membawa arus I = 10 A merata memiliki rapat arus permukaan K = 10/0,02 = 500 A/m. Latihan: Hitung J untuk kawat berjari-jari 1 mm membawa I = 5 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi arus kulit (skin effect) AC.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan membuka Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan A/m dan A/m² di dalam satu integral.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Medan dari Kawat Lurus Berhingga dan Tak Hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan medan dari kawat lurus berhingga dan tak hingga berdasarkan Hukum Biot–Savart.</p>
  <details>
  <summary><h3>A. Integrasi Biot–Savart Segmen Kawat Lurus Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus sudut θ₁ dan θ₂ untuk sepotong kawat lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B = (µ₀ I / 4π s)(sin θ₂ − sin θ₁).</p>
  <h4>Poin bahasan</h4><p>Jarak tegak lurus s dari kawat; konvensi tanda sudut θ₁ dan θ₂.</p>
  <h4>Definisi &amp; notasi</h4><p>B = (µ₀ I / 4π s) (sin θ₂ − sin θ₁) (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sin θ untuk masing-masing ujung dengan memperhatikan letak kaki tegak lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat I = 4 A dengan s = 0,10 m dan kedua ujung simetris θ₂ = +45°, θ₁ = −45° memberi B = 10⁻⁷×4/0,10 × (2×0,7071) = 5.66e-06 T. Latihan: Hitung B jika θ₁ = 0° dan θ₂ = 45°.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gaya antar-kawat paralel penuh (lihat Buku 40).</p>
  <h4>Keterkaitan</h4><p>Blok penyusun poligon Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai θ terhadap kawat alih-alih terhadap garis tegak lurus s.</p>
  </details>
  <details>
  <summary><h3>B. Limit Kawat Lurus Tak Hingga: B = µ₀ I / (2π s)</h3></summary>
  <p><strong>Catatan:</strong> Mengambil limit θ₁ → −90° dan θ₂ → +90°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B(s) dan mengevaluasi syarat L ≫ s.</p>
  <h4>Poin bahasan</h4><p>Hukum 1/s; arah melingkar sesuai genggaman tangan kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>B = µ₀ I / (2π s) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan panjang kawat minimal ≥ 10 s agar limit tak hingga akurat &gt; 98%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat panjang I = 10 A pada jarak s = 0,05 m menghasilkan B = 4.00e-05 T (40 µT). Latihan: Pada jarak berapa B turun menjadi 10 µT?</p>
  <h4>Batas Cakupan</h4><p>Medan dalam inti kawat tebal dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Pembanding utama Hukum Ampère pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus kawat tak hingga saat jarak titik uji sebanding panjang kawat.</p>
  </details>
  <details>
  <summary><h3>C. Kawat Semi-Tak Hingga (Ujung di Dekat Titik Uji)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung B = µ₀ I / (4π s) saat salah satu ujung tepat berada di atas titik uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai mengapa nilainya tepat setengah kawat tak hingga.</p>
  <h4>Poin bahasan</h4><p>θ₁ = 0°, θ₂ = 90° → sin 90° − sin 0° = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>B = µ₀ I / (4π s) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip superposisi: dua kawat semi-tak hingga membentuk satu kawat tak hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat semi-tak hingga I = 10 A pada s = 0,05 m memberi B = 20 µT (tepat setengah dari 40 µT). Latihan: Apa yang terjadi bila titik uji berada segaris di perpanjangan sumbu kawat?</p>
  <h4>Batas Cakupan</h4><p>Kabel penyambung rangkaian harus selalu ditambahkan dalam model nyata.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sudut Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira ujung kawat memutus medan menjadi nol seketika.</p>
  </details>
  <details>
  <summary><h3>D. Garis Lurus Segaris dengan Kawat (B = 0)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa perpanjangan kawat lurus tidak menyumbang medan sama sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dl × ℛ̂ = 0 untuk titik pada garis lurus kawat.</p>
  <h4>Poin bahasan</h4><p>Sudut 0° atau 180° membuat perkalian silang bernilai nol.</p>
  <h4>Definisi &amp; notasi</h4><p>B_sumbu = 0 (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi otomatis semua segmen lurus yang perpanjangannya melewati titik uji P!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada bentuk huruf L atau U dengan titik uji di perpanjangan salah satu kaki lurus, kontribusi kaki tersebut tepat 0 T. Latihan: Identifikasi segmen mana yang bernilai nol pada rangka persegi setengah terbuka.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku tepat di sumbu garis nol tebal.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan superposisi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Tetap memasukkan integral segmen yang sejajar garis posisi.</p>
  </details>
  <details>
  <summary><h3>E. Galat Pendekatan Kawat Tak Hingga vs Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung persentase kesalahan saat menyederhanakan kawat panjang L menjadi tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ε = 1 − sin θ_max untuk memvalidasi aproksimasi.</p>
  <h4>Poin bahasan</h4><p>B_berhingga / B_inf = L / √(L² + 4s²) untuk titik tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ketelitian R = L / √(L² + 4s²) (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio L/s sebelum mengabaikan efek ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk L = 1,0 m dan s = 0,10 m (L/s = 10), rasio B/B_inf = 1/√1,04 = 0,981 (galat hanya 1,9%). Bila s = 0,5 m (L/s = 2), galat melonjak ke 29%! Latihan: Hitung rasio L/s minimum agar galat ≤ 0,5%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek ujung pada kawat melengkung.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kawat 1 meter selalu 'tak hingga' tanpa memeriksa jarak s.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Medan dari Loop Poligon dan Segmen Bersudut</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan medan dari loop poligon dan segmen bersudut berdasarkan Hukum Biot–Savart.</p>
  <details>
  <summary><h3>A. Pusat Loop Persegi Berarus</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan empat segmen kawat lurus identik di pusat persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B_pusat = 2√2 µ₀ I / (π a).</p>
  <h4>Poin bahasan</h4><p>Setiap sisi berjarak s = a/2, θ = ±45°; arah sama-sama keluar/masuk bidang.</p>
  <h4>Definisi &amp; notasi</h4><p>B_pusat = 2√2 µ₀ I / (π a) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan kontribusi satu sisi dengan 4 hanya bila seluruh sisi searah putaran arus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persegi bersisi a = 0,20 m membawa I = 5 A → B = 2.83e-05 T (28,3 µT). Latihan: Bandingkan nilainya dengan loop lingkaran berjari-jari R = 0,10 m.</p>
  <h4>Batas Cakupan</h4><p>Titik off-center memerlukan penjumlahan 4 segmen tak simetris.</p>
  <h4>Keterkaitan</h4><p>Latihan superposisi Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan 4 atau memakai s = a bukan a/2.</p>
  </details>
  <details>
  <summary><h3>B. Pusat Segitiga Sama Sisi Berarus</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus segmen pada sudut ±60°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B di pusat berat segitiga sama sisi.</p>
  <h4>Poin bahasan</h4><p>Jarak s = a / (2√3); sin 60° = √3/2; tiga sisi searah.</p>
  <h4>Definisi &amp; notasi</h4><p>B = 9 µ₀ I / (2π a) (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jarak tegak lurus s dari pusat berat ke sisi terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Segitiga sisi a = 0,30 m, I = 2 A menghasilkan B = 9×4π×10⁻⁷×2/(2π×0,30) = 12,0 µT. Latihan: Tunjukkan bahwa rasio B segitiga terhadap persegi untuk keliling sama lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Poligon tak beraturan dihitung dengan kode numerik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Memakai tinggi segitiga penuh alih-alih jarak pusat berat ke sisi.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Kawat Hairpin (U-Shape) dan Busur Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua kawat semi-tak hingga dengan satu busur 180°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total B di pusat kelengkungan busur.</p>
  <h4>Poin bahasan</h4><p>Tiap kaki menyumbang µ₀I/(4πR); busur 180° menyumbang µ₀I/(4R).</p>
  <h4>Definisi &amp; notasi</h4><p>B_tot = (µ₀ I / 4R) (1 + 2/π) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan arah ketiga segmen searah menggunakan aturan tangan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hairpin R = 0,05 m, I = 10 A → B = 1.03e-04 T. Latihan: Hitung B bila busur dipotong menjadi sudut 90°.</p>
  <h4>Batas Cakupan</h4><p>Efek ketebalan kawat sudut tajam diabaikan.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke loop lingkaran Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira kontribusi dua kaki lurus saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>D. Segmen Kawat Lengkung Umum Ber-busur φ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan B = (µ₀ I φ) / (4π R) di pusat kelengkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B untuk sudut pusat φ dalam radian.</p>
  <h4>Poin bahasan</h4><p>Semua elemen dl ⊥ r̂ sehingga sin 90° = 1; panjang total s = R φ.</p>
  <h4>Definisi &amp; notasi</h4><p>B = (µ₀ I φ) / (4π R), φ dalam radian! (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu konversi derajat ke radian (× π/180).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Busur 60° (π/3 rad), R = 0,10 m, I = 6 A menghasilkan B = 6,28 µT. Latihan: Buktikan rumus berubah ke µ₀I/(2R) saat φ = 2π.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah tepat di pusat kelengkungan busur.</p>
  <h4>Keterkaitan</h4><p>Dipakai di gabungan loop–lurus Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka sudut 60° langsung dalam derajat tanpa konversi radian.</p>
  </details>
  <details>
  <summary><h3>E. Loop Koaksial Berpasangan (Berlawanan vs Searah)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan superposisi tanda pada dua loop paralel kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah medan neto di titik tengah kedua loop.</p>
  <h4>Poin bahasan</h4><p>Arus searah → saling menguatkan; arus berlawanan → saling mengurangi (nol tepat di tengah jika identik!).</p>
  <h4>Definisi &amp; notasi</h4><p>B_tot = B₁ + B₂ (vektor) (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu kesesuaian arah arus sebelum menjumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua loop identik terpisah dengan arus berlawanan menghasilkan B = 0 tepat di bidang tengah, namun gradien dB/dz ≠ 0 (dasar anti-Helmholtz!). Latihan: Jelaskan manfaat kumparan anti-Helmholtz di laboratorium atom dingin.</p>
  <h4>Batas Cakupan</h4><p>Analisis rinci Helmholtz ada di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua loop identik selalu saling memperkuat tanpa memeriksa arah lilitan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Medan dari Loop Lingkaran pada Sumbu z</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan medan dari loop lingkaran pada sumbu z berdasarkan Hukum Biot–Savart.</p>
  <details>
  <summary><h3>A. Penurunan Biot–Savart di Sepanjang Sumbu Loop Lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung komponen aksial dan menunjukkan pembatalan komponen radial oleh simetri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan B_z(z) = (µ₀ I R²) / (2 (R² + z²)^(3/2)).</p>
  <h4>Poin bahasan</h4><p>Komponen radial saling meniadakan; sin θ = R / √(R²+z²).</p>
  <h4>Definisi &amp; notasi</h4><p>B_z(z) = (µ₀ I R²) / [2 (R² + z²)^(3/2)] (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor N di pembilang bila kumparan memiliki N lilitan rapat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop R = 0,10 m, I = 2 A pada z = 0,10 m menghasilkan B_z = 4.44e-06 T. Latihan: Hitung B_z tepat di pusat loop (z = 0).</p>
  <h4>Batas Cakupan</h4><p>Titik di luar sumbu membutuhkan integral eliptik lengkap (Bab 4.E).</p>
  <h4>Keterkaitan</h4><p>Rumus paling penting bagi Helmholtz dan solenoida.</p>
  <h4>Kesalahan umum</h4><p>Memakai pangkat 1/2 atau 2 pada penyebut (R²+z²) alih-alih 3/2.</p>
  </details>
  <details>
  <summary><h3>B. Limit Jarak Jauh (z ≫ R) dan Bentuk Dipol Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan B_z dengan momen dipol m = I π R².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan B_z ≈ (µ₀ / 2π) (m / z³).</p>
  <h4>Poin bahasan</h4><p>Peluruhan 1/z³ khas dipol magnetik jauh (dibanding 1/s kawat lurus!).</p>
  <h4>Definisi &amp; notasi</h4><p>B_dip,z = µ₀ m / (2π z³) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio z/R ≥ 5 sebelum memakai limit dipol jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop R = 0,05 m, I = 10 A (m = 0,0785 A·m²) pada z = 0,5 m menghasilkan B_z ≈ 1,26×10⁻⁷ T. Latihan: Berapa kali lipat B turun bila jarak z digandakan di zona dipol?</p>
  <h4>Batas Cakupan</h4><p>Medan dipol arah ekuator (−µ₀m/4πr³) dirujuk ke buku lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 ke dipol Buku 40.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan loop meluruh sebagai 1/z² seperti muatan titik listrik.</p>
  </details>
  <details>
  <summary><h3>C. Kumparan Tipis N Lilitan dan Ketebalan Gulungan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus loop saat jari-jari kawat jauh lebih kecil dari R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B(0) = µ₀ N I / (2R).</p>
  <h4>Poin bahasan</h4><p>Semua lilitan bertumpuk di radius rata-rata R.</p>
  <h4>Definisi &amp; notasi</h4><p>B(0) = µ₀ N I / (2R) (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah panjang aksial kumparan jauh lebih pendek dari diameter 2R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kumparan N = 50 lilitan, R = 0,10 m, I = 1 A memberi B(0) = 3,14×10⁻⁴ T (3,14 G). Latihan: Hitung I yang diperlukan untuk mencapai 1 mT.</p>
  <h4>Batas Cakupan</h4><p>Kumparan panjang beralih ke rumus solenoida Bab 6.</p>
  <h4>Keterkaitan</h4><p>Dasar eksperimen galvanometer tangen.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lebar gulungan bila panjang kumparan sebanding dengan R.</p>
  </details>
  <details>
  <summary><h3>D. Variasi Gradien dB_z/dz di Sumbu Loop</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik di mana kemiringan medan paling curam (titik belok).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan d²B_z/dz² = 0 tepat pada z = ±R/2.</p>
  <h4>Poin bahasan</h4><p>Sifat geometris mendasar yang langsung melatarbelakangi desain kumparan Helmholtz.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik belok loop tunggal: z = ±R/2 (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan titik z = R/2 untuk meniadakan turunan kedua medan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk loop R = 0,20 m, titik perubahan kelengkungan medan tercepat terletak tepat di z = ±0,10 m dari pusat loop. Latihan: Hitung rasio B(R/2) terhadap B(0).</p>
  <h4>Batas Cakupan</h4><p>Turunan orde-4 untuk Maxwell coils hanya disebut ringkas.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung Bab 5 (Helmholtz).</p>
  <h4>Kesalahan umum</h4><p>Mencari keseragaman medan hanya dari nilai B tanpa mengecek turunannya.</p>
  </details>
  <details>
  <summary><h3>E. Medan di Luar Sumbu (Off-Axis) Secara Kualitatif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa rumus tertutup analitik tidak lagi sederhana di luar sumbu z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kebutuhan integral eliptik atau simulasi numerik untuk medan off-axis.</p>
  <h4>Poin bahasan</h4><p>Integral Biot–Savart menghasilkan integral eliptik K(k) dan E(k); peta kontur medan toroidal-like.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk r ≠ 0, gunakan metode numerik Python/Biot–Savart diskrit (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan integrasi segmen-pendek (discretization) di komputer bila membutuhkan B(r, z).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memecah lingkaran menjadi 360 segmen lurus pendek di Python menghitung B di sembarang titik (x, y, z) akurat hingga &lt; 0,01%. Latihan: Sebutkan 1 kelemahan saat titik pengamatan terlalu dekat ke satu kawat.</p>
  <h4>Batas Cakupan</h4><p>Detail penurunan integral eliptik di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Bab 10 (komputasi numerik).</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasukkan jari-jari off-axis ke rumus sumbu z.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kumparan Helmholtz dan Medan Hampir Seragam</h2></summary>
<p><strong>Catatan:</strong> Membahas pasangan dua loop berjarak d = R yang menghasilkan daerah homogen terbaik di laboratorium.</p>
  <details>
  <summary><h3>A. Syarat Jarak Helmholtz d = R</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembatalan turunan pertama dan kedua di titik tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B_H = (4/5)^(3/2) µ₀ N I / R.</p>
  <h4>Poin bahasan</h4><p>Jarak pisah d tepat sama dengan jari-jari R; arus searah sama besar.</p>
  <h4>Definisi &amp; notasi</h4><p>B_H ≈ 0,7155 µ₀ N I / R (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa toleransi jarak mekanik penyangga kedua kumparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R = 0,20 m, N = 100, I = 1 A → B_H = 4.50e-04 T. Latihan: Hitung arus agar B_H = 1,0 mT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem Maxwell 3-koil.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Memasang jarak dua kumparan sebesar 2R (diameter, bukan radius!).</p>
  </details>
  <details>
  <summary><h3>B. Daerah Homogenitas ±1% di Sekitar Pusat</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi ukuran bola ruang kerja seragam Helmholtz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah sampel uji muat di dalam zona ±1%.</p>
  <h4>Poin bahasan</h4><p>Homogenitas sangat baik hingga ~±0,3 R dari pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>Variasi orde-4: ΔB/B ∝ (z/R)⁴ (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kumparan lebih besar bila sampel uji memerlukan volume homogen luas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Helmholtz R = 0,50 m, sampel hingga diameter ~30 cm berada dalam keseragaman ±1%. Latihan: Berapa perubahan relatif bila z/R naik dua kali lipat?</p>
  <h4>Batas Cakupan</h4><p>Simulasi 3D penuh di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Panduan desain eksperimen.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh ruang antara dua loop seragam hingga dekat kawat.</p>
  </details>
  <details>
  <summary><h3>C. Pasangan Anti-Helmholtz (Gradien Konstan)</h3></summary>
  <p><strong>Catatan:</strong> Membalik arus salah satu kumparan untuk menciptakan B=0 dan gradien linier di pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pemakaian anti-Helmholtz pada perangkap atom (MOT).</p>
  <h4>Poin bahasan</h4><p>B(0) = 0; gradien dB/dz konstan maksimum pada jarak d ≈ √3 R.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip nol-medan di pusat untuk menahan atom netral dingin (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan polaritas salah satu kumparan benar-benar terbalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jarak z kecil di pusat anti-Helmholtz, B_z ≈ g_B z menciptakan gaya tarik proporsional posisi. Latihan: Bandingkan arah medan di pusat Helmholtz vs anti-Helmholtz.</p>
  <h4>Batas Cakupan</h4><p>Fisika laser pendingin atom dibahas di Fisika Atom.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap anti-Helmholtz menghasilkan medan lebih kuat di pusat.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi Medan Bumi Tiga Sumbu</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tiga pasang Helmholtz ortogonal (x, y, z).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus tiap sumbu untuk menolkan B Bumi lokal.</p>
  <h4>Poin bahasan</h4><p>Tiga sumbu independen; kontrol arus searah presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>B_coil = −B_Bumi untuk tiap komponen (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi nol medan dengan magnetometer 3-sumbu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk menolkan B_z = 30 µT, B_y = 40 µT, dan B_x = 0, hanya sumbu z dan y yang diberi arus proporsional. Latihan: Sebutkan 1 eksperimen yang memerlukan ruang nol medan.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh fluktuasi harian ionosfer tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata Helmholtz.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu pasang kumparan cukup menolkan vektor 3D B Bumi.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Daya Listrik dan Pemanasan Kumparan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung konsumsi daya I²R saat merancang Helmholtz medan kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya disipasi dari N, R, dan resistansi kawat.</p>
  <h4>Poin bahasan</h4><p>P = I² R; kompromi memperbanyak N vs memperbesar arus I.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk B tetap, N·I konstan tetapi P ∝ N (untuk luas kawat tetap) (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kawat lebih tebal bila target medan di atas beberapa mT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila resistansi sepasang kumparan total 5 Ω pada I = 2 A, daya panas mencapai 20 W (mudah dingin alami). Latihan: Hitung daya jika arus dinaikkan 3×.</p>
  <h4>Batas Cakupan</h4><p>Analisis pendinginan air tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan arus tanpa mengecek batas suhu isolasi email.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Solenoida Berhingga dan Tak Hingga</h2></summary>
<p><strong>Catatan:</strong> Menghitung medan aksial solenoida menggunakan integrasi tumpukan loop Biot–Savart.</p>
  <details>
  <summary><h3>A. Integrasi Solenoida Berhingga (Sudut θ₁ dan θ₂)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan B_z = (µ₀ n I / 2)(cos θ₂ − cos θ₁).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B di pusat maupun di ujung mulut solenoida.</p>
  <h4>Poin bahasan</h4><p>n = N/L rapat lilitan per meter; sudut θ terhadap sumbu dari titik uji ke ujung solenoida.</p>
  <h4>Definisi &amp; notasi</h4><p>B_z = (µ₀ n I / 2) (cos θ₂ − cos θ₁) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan menggunakan cos θ (bukan sin θ seperti kawat lurus!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solenoida panjang L = 0,40 m, R = 0,05 m, n = 1000/m, I = 2 A di pusat memiliki B_z = 2.44e-03 T. Latihan: Hitung B di pusat bila L = 1,0 m.</p>
  <h4>Batas Cakupan</h4><p>Titik di luar sumbu solenoida berhingga di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dasar Bab 6.B–C.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memakai rumus sin θ milik kawat lurus.</p>
  </details>
  <details>
  <summary><h3>B. Limit Solenoida Tak Hingga: B = µ₀ n I</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan medan di dalam seragam penuh dan di luar bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B = µ₀ n I dan memeriksa syarat L ≫ R.</p>
  <h4>Poin bahasan</h4><p>Medan konstan tak bergantung posisi radial maupun jarak dari pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>B = µ₀ (N / L) I (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan L ≥ 10 R agar pendekatan tak hingga akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 2000 lilitan/m, I = 5 A → B = 0.0126 T (12,6 mT). Latihan: Berapa rapat lilitan n untuk mencapai 0,1 T dengan I = 10 A?</p>
  <h4>Batas Cakupan</h4><p>Pemasangan inti besi menaikkan B sebesar faktor µ_r.</p>
  <h4>Keterkaitan</h4><p>Pembanding langsung hukum Ampère Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus µ₀ n I masih eksak tepat di tepi mulut solenoida.</p>
  </details>
  <details>
  <summary><h3>C. Medan di Ujung Solenoida (B_ujung = ½ B_pusat)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa medan jatuh tepat separuhnya di mulut ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan B(ujung) = µ₀ n I / 2.</p>
  <h4>Poin bahasan</h4><p>Di ujung, satu sudut = 90° (cos=0) dan satu lagi → 0° (cos=1).</p>
  <h4>Definisi &amp; notasi</h4><p>B_ujung = ½ µ₀ n I (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selalu faktor ½ saat sensor diletakkan rata di mulut solenoida.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solenoida yang menghasilkan 12,6 mT di tengah hanya menghasilkan 6,3 mT tepat di lubang ujungnya. Latihan: Jelaskan mengapa garis medan mulai melebar keluar di mulut ujung.</p>
  <h4>Batas Cakupan</h4><p>Profil radial fringing detail di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fenomena gaya tarik paku di mulut solenoida.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai pusat µ₀ n I di ujung kumparan.</p>
  </details>
  <details>
  <summary><h3>D. Solenoida Berlapis Banyak (Thick Solenoid)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan perhitungan saat gulungan memiliki tebal radial (R_2 − R_1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan faktor geometri Fabry secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Rasio ketebalan terhadap jari-jari dalam; pengaruh kepadatan lilitan efektif.</p>
  <h4>Definisi &amp; notasi</h4><p>B pusat mendekati integral atas lapisan radius R₁ ke R₂ (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi awal, pakai radius rata-rata R_avg = (R₁ + R₂)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solenoida tipis R₁ = 50 mm, R₂ = 60 mm dapat didekati cukup baik dengan R_avg = 55 mm. Latihan: Kapan aproksimasi lapis tipis gagal?</p>
  <h4>Batas Cakupan</h4><p>Optimasi coil Bitter air-cooled berada di teknik magnet tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain solenoida Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan radius dalam saja untuk solenoida ber-dinding tebal.</p>
  </details>
  <details>
  <summary><h3>E. Solenoida Superkonduktor sebagai Pengantar MRI</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana solenoida berarus ratusan A tanpa hambatan menghasilkan 1,5–3 T stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat lilitan solenoida MRI 1,5 T.</p>
  <h4>Poin bahasan</h4><p>Pendinginan helium cair 4,2 K; mode arus persisten; stabilitas ppm.</p>
  <h4>Definisi &amp; notasi</h4><p>B = µ₀ n I tetap berlaku persis! (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perkalian n·I untuk melihat kebutuhan skala arus raksasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mencapai B = 1,5 T dengan arus persisten I = 300 A, dibutuhkan rapat lilitan n = 1,5 / (4π×10⁻⁷ × 300) ≈ 3979 lilitan/m (~4000/m!). Latihan: Mengapa kawat tembaga biasa tidak realistis untuk tugas tersebut?</p>
  <h4>Batas Cakupan</h4><p>Desain cryostat helium cair dan keselamatan quench dibahas pada Bab 12 (12.B dan 12.E).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori solenoida ke aplikasi medis utama.</p>
  <h4>Kesalahan umum</h4><p>Mengira magnet MRI memakai magnet permanen neodimium murni.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Toroid dan Kurungan Medan Tertutup</h2></summary>
<p><strong>Catatan:</strong> Membahas solenoida melingkar tertutup (donat) yang mengurung seluruh garis fluks di dalam.</p>
  <details>
  <summary><h3>A. Medan di Dalam Toroid: B(r) = µ₀ N I / (2π r)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa medan di dalam toroid tidak seragam secara radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B di radius dalam r_a dan luar r_b.</p>
  <h4>Poin bahasan</h4><p>B ∝ 1/r di dalam rongga; B = 0 di luar maupun lubang tengah toroid ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>B(r) = µ₀ N I / (2π r) untuk r_a &lt; r &lt; r_b (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu rasio r_b / r_a untuk menilai keseragaman medan (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Toroid N = 500, I = 2 A, r_a = 0,08 m, r_b = 0,12 m → B(r_a) = 2.50e-03 T dan B(r_b) = 1.67e-03 T. Latihan: Hitung B di radius rata-rata 0,10 m.</p>
  <h4>Batas Cakupan</h4><p>Efek kemiringan heliks lilitan (komponen aksial kecil) diabaikan.</p>
  <h4>Keterkaitan</h4><p>Pembanding solenoida Bab 6 dan Hukum Ampère Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan di dalam toroid benar-benar konstan di seluruh penampang.</p>
  </details>
  <details>
  <summary><h3>B. Fluks Total Menembus Penampang Persegi Toroid</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan B(r) terhadap dr untuk menghitung Φ_B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Φ_B = (µ₀ N I h / 2π) ln(r_b / r_a).</p>
  <h4>Poin bahasan</h4><p>Penampang lebar (r_b − r_a) dan tinggi h.</p>
  <h4>Definisi &amp; notasi</h4><p>Φ_B = (µ₀ N I h / 2π) ln(r_b / r_a) (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan logaritma natural ln, bukan log₁₀!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: N = 500, I = 2 A, h = 0,05 m, r_b/r_a = 1,5 → Φ_B = 4,05×10⁻⁶ Wb. Latihan: Hitung Φ_B jika r_b/r_a = 2,0.</p>
  <h4>Batas Cakupan</h4><p>Induktansi toroid L = NΦ/I dibahas di buku induksi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7.A.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan B rata-rata sederhana dengan luas saat r_b ≫ r_a.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan Pengurungan Fluks vs Kebocoran Medan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa induktor dan trafo toroidal sangat rendah interferensi EMI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan bocoran medan solenoida terbuka terhadap toroid tertutup.</p>
  <h4>Poin bahasan</h4><p>Medan luar toroid ideal hampir nol sehingga tak mengganggu sirkuit sensitif terdekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Aplikasi: power supply audio, SMPS, dan inti tokamak fusi (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih geometri toroid bila kedekatan komponen elektronik sensitif membatasi bocoran B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transformator toroidal pada penguat audio mencegah dengung 50 Hz masuk ke rangkaian penguat awal. Latihan: Sebutkan 1 kelemahan biaya manufaktur toroid dibanding solenoida lurus.</p>
  <h4>Batas Cakupan</h4><p>Kajian tokamak MHD berada di Fisika Plasma.</p>
  <h4>Keterkaitan</h4><p>Konteks teknik elektronika nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kebocoran akibat gulungan yang tidak rapat merata.</p>
  </details>
  <details>
  <summary><h3>D. Toroid dengan Inti Feromagnetik dan Celah Udara</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kenaikan medan oleh µ_r serta peran celah udara mencegah saturasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B dengan faktor µ_r untuk toroid seragam.</p>
  <h4>Poin bahasan</h4><p>B ≈ µ₀ µ_r N I / (2π r); reluktansi celah udara mendominasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Menambah celah udara tipis menstabilkan respons linear terhadap arus (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa batas saturasi besi (~1,6 T) sebelum menaikkan I.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Inti ferrite µ_r = 1000 menaikkan B hingga ratusan kali dibanding inti udara pada arus sama sampai batas jenuh. Latihan: Mengapa celah udara tipis sering sengaja dipotong pada induktor daya DC?</p>
  <h4>Batas Cakupan</h4><p>Rangkaian magnetik lengkap berada di Bidang 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat bahan Buku 40.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan µ_r tetap konstan pada arus sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Limit Jari-Jari Besar Toroid Menuju Solenoida</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan konsistensi matematis kedua rumus saat r_a ≈ r_b ≫ (r_b − r_a).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan n = N / (2π r) mereduksi toroid ke B = µ₀ n I.</p>
  <h4>Poin bahasan</h4><p>Keliling L = 2π r sehingga N/(2πr) = N/L = n.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi internal Biot–Savart (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji limit ini untuk memverifikasi rumus toroid.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila r_a = 1,00 m dan r_b = 1,01 m, selisih B antara dinding dalam dan luar hanya 1%. Latihan: Hitung variasi relatif B untuk r_a = 0,05 m dan r_b = 0,10 m.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kohesi Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira solenoida dan toroid merupakan rumus yang saling bertentangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Arus Permukaan Lembar dan Arus Volume Silinder</h2></summary>
<p><strong>Catatan:</strong> Memperluas Biot–Savart dari kawat tipis 1D ke lembaran K 2D dan silinder J 3D.</p>
  <details>
  <summary><h3>A. Medan dari Lembar Arus Datar Tak Hingga (B = µ₀ K / 2)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa medan tak bergantung pada jarak tegak lurus z!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B = µ₀ K / 2 dan arah berlawanan di atas vs bawah lembar.</p>
  <h4>Poin bahasan</h4><p>K rapat arus permukaan (A/m); analogi kuat terhadap E = σ/(2ε₀) elektrostatika.</p>
  <h4>Definisi &amp; notasi</h4><p>B = µ₀ K / 2 (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan arah panah B di atas dan bawah lembar berlawanan menggunakan tangan kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lembar arus K = 200 A/m menghasilkan B = 1.26e-04 T (0,126 mT) baik pada jarak 1 cm maupun 10 cm! Latihan: Berapa B di antara dua lembar sejajar berarus berlawanan +K dan −K?</p>
  <h4>Batas Cakupan</h4><p>Hanya tepat untuk titik dekat lembar sangat luas.</p>
  <h4>Keterkaitan</h4><p>Pembanding hukum Ampère Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan lembar luas meluruh 1/z.</p>
  </details>
  <details>
  <summary><h3>B. Pelat Konduktor Lebar Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mengamati transisi medan dari K konstan dekat pusat ke kawat lurus 1/s di jarak jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih aproksimasi tepat berdasarkan rasio z/w.</p>
  <h4>Poin bahasan</h4><p>Dekat (z ≪ w): µ₀ K / 2; jauh (z ≫ w): µ₀ I / (2π z).</p>
  <h4>Definisi &amp; notasi</h4><p>K = I / w (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jarak z terhadap lebar pelat w sebelum memilih rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat PCB lebar 10 mm membawa 2 A (K = 200 A/m) tampak seperti lembar pada z = 0,5 mm dan seperti kawat tipis pada z = 10 cm. Latihan: Mengapa jalur ground plane PCB menahan induktansi lebih rendah?</p>
  <h4>Batas Cakupan</h4><p>Efek arus eddy AC tinggi di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kawat lurus dan lembar.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus lembar tak hingga jauh di atas pelat sempit.</p>
  </details>
  <details>
  <summary><h3>C. Silinder Berarus Padat Seragam (Rapat Arus J)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung B di dalam (B ∝ s) dan di luar (B ∝ 1/s) silinder tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B(s) di dalam dan luar kawat berjari-jari R.</p>
  <h4>Poin bahasan</h4><p>Di dalam: B = µ₀ I s / (2π R²); puncak maksimum tepat di permukaan s = R.</p>
  <h4>Definisi &amp; notasi</h4><p>B_max = µ₀ I / (2π R) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio s/R terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel R = 4 mm membawa 10 A → pada s = 2 mm, B = 0,25 mT; di permukaan s = 4 mm, B = 0,50 mT; di s = 8 mm, B = 0,25 mT. Latihan: Di mana letak |B| terbesar pada kabel pejal?</p>
  <h4>Batas Cakupan</h4><p>Efek kulit AC frekuensi tinggi mengubah J menjadi tak seragam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan di pusat sumbu kabel pejal bernilai tak hingga.</p>
  </details>
  <details>
  <summary><h3>D. Kabel Koaksial: Medan di Inti, Celah, dan Luar</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan saling meniadanya medan luar pada kabel koaksial seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan B(s) pada ketiga wilayah koaksial.</p>
  <h4>Poin bahasan</h4><p>s &lt; a: linear; a &lt; s &lt; b: µ₀I/(2πs); s &gt; b: nol!</p>
  <h4>Definisi &amp; notasi</h4><p>Perisai ideal kabel koaksial menekan interferensi EMI (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan arus kembali di kulit luar sama besar dan berlawanan arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kabel koaksial membawa 5 A ke kanan di inti dan 5 A kembali di selubung luar, sensor di luar kabel membaca B = 0 T. Latihan: Apa yang terjadi jika selubung luar tidak membawa arus balik penuh?</p>
  <h4>Batas Cakupan</h4><p>Analisis impedansi gelombang Z₀ berada di transmisi RF.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perisai EMI praktis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan luar koaksial tetap sama dengan kawat tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Transisi 1D–2D–3D Sumber Arus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laju peluruhan jarak ketiga dimensi sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan B(r) untuk dipol (1/r³), kawat (1/r), dan lembar (konstan).</p>
  <h4>Poin bahasan</h4><p>Dipol 1/r³; kawat 1/r; lembar r⁰.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi dimensi panjang integral Biot–Savart (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan skala peluruhan ini sebagai cek cepat kelogisan jawaban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menjauh 2× lipat menurunkan B dipol 8×, B kawat 2×, namun B lembar tetap 1×. Latihan: Susun tabel 3 baris berisi rumus, sumber, dan laju peluruhan jarak.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi medan vektor.</p>
  <h4>Kesalahan umum</h4><p>Tertukar pangkat peluruhan jarak antar-geometri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Superposisi Kompleks dan Metode Cakram/Bola Berputar</h2></summary>
<p><strong>Catatan:</strong> Menggunakan Biot–Savart untuk objek bermuatan yang berputar secara mekanis.</p>
  <details>
  <summary><h3>A. Cakram Bermuatan Berputar sebagai Tumpukan Loop</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rapat muatan permukaan σ yang berputar ω menjadi K = σ ω r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B di pusat cakram berputar.</p>
  <h4>Poin bahasan</h4><p>dI = σ ω r dr; integrasi dari 0 sampai R memberi B(0) = µ₀ σ ω R / 2.</p>
  <h4>Definisi &amp; notasi</h4><p>B(0) = µ₀ σ ω R / 2 (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan satuan ω dalam rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cakram R = 0,1 m, σ = 10⁻⁴ C/m², ω = 100 rad/s → B(0) = 6,28×10⁻¹⁰ T. Latihan: Hitung B(0) jika ω digandakan.</p>
  <h4>Batas Cakupan</h4><p>Efek relativistik rotasi cepat diabaikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan elektrostatika ke magnetostatika.</p>
  <h4>Kesalahan umum</h4><p>Mengira muatan statis yang berputar tidak menimbulkan medan magnet.</p>
  </details>
  <details>
  <summary><h3>B. Cangkang Bola Bermuatan Berputar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa medan di dalam cangkang bola seragam sempurna!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung momen dipol total cangkang bola berputar.</p>
  <h4>Poin bahasan</h4><p>K = σ ω R sin θ; B_dalam = (2/3) µ₀ σ ω R konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Model klasik sederhana planet/bintang bermuatan (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan koordinat bola untuk memeriksa arah sumbu z.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di dalam bola berputar seragam, seluruh titik memiliki kuat dan arah B sama persis. Latihan: Bagaimana bentuk medan di luar bola berputar?</p>
  <h4>Batas Cakupan</h4><p>Dinamo magnetohidrodinamik inti Bumi jauh lebih kompleks.</p>
  <h4>Keterkaitan</h4><p>Menutup perluasan geometri.</p>
  <h4>Kesalahan umum</h4><p>Menyangka medan di dalam bola berputar nol.</p>
  </details>
  <details>
  <summary><h3>C. Pita Arus Berlubang (Metode Superposisi Negatif)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung medan konduktor berongga dengan mengurangi arus negatif fiktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan medan di dalam rongga silinder off-center bersifat seragam!</p>
  <h4>Poin bahasan</h4><p>B_tot = B_penuh(J) + B_rongga(−J) = (µ₀/2) J × d.</p>
  <h4>Definisi &amp; notasi</h4><p>d adalah vektor jarak pusat silinder ke pusat rongga (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tanda arus terbalik untuk setiap lubang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua rongga yang diganti arus fiktif −J langsung menunjukkan pembatalan suku posisi r sehingga medan rongga konstan! Latihan: Hitung |B| di dalam rongga jika J = 10⁶ A/m² dan d = 1 cm.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk rapat arus J seragam.</p>
  <h4>Keterkaitan</h4><p>Teknik klasik Griffiths Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengintegrasikan batas berlubang tak simetris langsung.</p>
  </details>
  <details>
  <summary><h3>D. Kawat Melingkar di Dekat Kawat Lurus (Interaksi Gabungan)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung vektor total dari dua geometri berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjumlahkan kontribusi Biot–Savart kawat lurus + loop.</p>
  <h4>Poin bahasan</h4><p>Uraikan vektor ke sumbu x, y, z sebelum penjumlahan.</p>
  <h4>Definisi &amp; notasi</h4><p>B_tot = B_kawat + B_loop (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan tangan kanan terpisah untuk masing-masing sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila keduanya menunjuk arah +z di pusat loop, besar B dijumlahkan; bila berlawanan, dikurangkan. Latihan: Hitung I kawat agar B neto di pusat loop tepat nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas induksi bersama M.</p>
  <h4>Keterkaitan</h4><p>Melengkapi superposisi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan magnitudo tanpa mengecek arah vektor.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Taktik Memilih Sistem Koordinat</h3></summary>
  <p><strong>Catatan:</strong> Memilih Kartesius, silinder, atau bola agar integral paling singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan geometri arus dengan koordinat optimal.</p>
  <h4>Poin bahasan</h4><p>Kawat lurus → silinder/Kartesius; loop/cakram → silinder; cangkang berputar → bola.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilihan koordinat yang tepat sering memangkas 80% kesulitan aljabar (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu eksploitasi simetri pembatalan komponen sebelum mengintegralkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghitung loop lingkaran di koordinat silinder langsung menghapus komponen radial secara simetris. Latihan: Tentukan koordinat terbaik untuk solenoida panjang.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan komputasi numerik Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan koordinat Kartesius pada geometri bola.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Komputasi Numerik Biot–Savart untuk Geometri Sembarang</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan bagaimana memotong arus menjadi N segmen pendek Δl untuk dihitung komputer.</p>
  <details>
  <summary><h3>A. Diskritisasi Hukum Biot–Savart (Metode Segmen Lurus)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah integral kontinu menjadi jumlah terhingga Σ (µ₀I/4π)(Δl × ℛ̂)/ℛ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang algoritma penjumlahan Biot–Savart diskrit di Python.</p>
  <h4>Poin bahasan</h4><p>Bagi kurva arus menjadi N titik r_k; hitung vektor Δl_k dan jarak ℛ_k.</p>
  <h4>Definisi &amp; notasi</h4><p>B ≈ (µ₀ I / 4π) Σ (Δl_k × ℛ_k) / |ℛ_k|³ (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari titik uji jatuh tepat di atas r_k (singularitas pembagi nol).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loop lingkaran dibagi 360 segmen menghasilkan akurasi medan pusat &lt; 0,01% dibanding nilai analitik µ₀I/(2R). Latihan: Sebutkan 1 cara mencegah error pembagian nol di kode.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi GPU CUDA.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti medan off-axis Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan N terlalu kecil (misal 4) untuk mendekati lingkaran halus.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Kode dengan Solusi Analitik</h3></summary>
  <p><strong>Catatan:</strong> Menguji kebenaran program pada kasus yang jawabannya diketahui eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan galat relatif ε = |B_num − B_eksak| / B_eksak.</p>
  <h4>Poin bahasan</h4><p>Uji benchmark wajib: pusat loop, sumbu loop, kawat panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat turun seiring bertambahnya N segmen (konvergensi) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu jalankan uji konvergensi (N = 20, 100, 500) sebelum mempercayai hasil geometri rumit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika N = 20 memberi galat 1,2% dan N = 100 memberi 0,05%, kode terverifikasi konvergen menuju nilai eksak. Latihan: Sebutkan 2 tanda bug tanda arah pada hasil numerik.</p>
  <h4>Batas Cakupan</h4><p>Pengujian unit software engineering di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Standar praktik fisika komputasi.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai angka kode numerik tanpa benchmark analitik.</p>
  </details>
  <details>
  <summary><h3>C. Memetakan Peta Kontur Medan 2D dan Vektor Panah</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan hasil hitungan Biot–Savart pada bidang potong xz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kontur iso-medan untuk mengevaluasi homogenitas kumparan.</p>
  <h4>Poin bahasan</h4><p>Quiver plot (arah) dan contour plot (kuat |B| dalam % terhadap B_pusat).</p>
  <h4>Definisi &amp; notasi</h4><p>Visualisasi memperjelas lokasi fringing field dan titik gradien tinggi (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi kontur ke nilai B_pusat agar mudah membaca batas ±1% atau ±5%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Plot kontur Helmholtz pada bidang xz langsung menampilkan zona bulat datar ±1% di pusat. Latihan: Mengapa skala warna logaritmik berguna untuk plot dekat kawat?</p>
  <h4>Batas Cakupan</h4><p>Detail pustaka matplotlib di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mendukung evaluasi homogenitas medan MRI pada Bab 12 (12.B dan 12.C).</p>
  <h4>Kesalahan umum</h4><p>Memakai skala linear yang menyamarkan pola lemah jauh dari kawat.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi Numerik: Kumparan Saddle dan Shimming</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan optimasi posisi lilitan untuk memperbaiki keseragaman medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi kumparan koreksi (shim coils) secara kualitatif.</p>
  <h4>Poin bahasan</h4><p>Superposisi beberapa kumparan koreksi kecil menekan ketidakhomogenan hingga ppm.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip linier superposisi Biot–Savart (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ketidakhomogenan sebelum menentukan jumlah kanal shim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Magnet MRI menambahkan belasan kumparan shim agar keseragaman medan di zona pasien mencapai &lt; 1 ppm. Latihan: Mengapa ketidaksempurnaan mekanis gulungan nyata memerlukan shim coil?</p>
  <h4>Batas Cakupan</h4><p>Optimasi kuadratis desain shim penuh dirujuk ke riset MRI.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan komputasi shimming ke aplikasi magnet MRI pada Bab 12 (12.B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap lilitan pabrik selalu sempurna bebas toleransi.</p>
  </details>
  <details>
  <summary><h3>E. Batas Komputasi dan Kapan Beralih ke Elemen Hingga (FEA)</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui bahwa Biot–Savart diskrit hanya berlaku di ruang hampa/linier tanpa besi jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan kapan harus beralih ke solver FEA (misal FEMM).</p>
  <h4>Poin bahasan</h4><p>Kehadiran bahan feromagnetik nonlinier (besi lunak/baja) memaksa solusi persamaan diferensial penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Biot–Savart murni tak memperhitungkan distribusi arus terikat M di dalam besi (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Biot–Savart untuk kumparan inti udara; beralih ke FEA untuk magnet ber-inti besi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kumparan udara Helmholtz sangat akurat dihitung Biot–Savart, namun elektromagnet tapal kuda ber-inti baja wajib dimodelkan FEA. Latihan: Sebutkan 1 alasan mengapa program Biot–Savart gagal pada inti besi jenuh.</p>
  <h4>Batas Cakupan</h4><p>Tutorial penggunaan software FEA di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan µ_r besi langsung sebagai pengali skalar sederhana pada geometri terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perbandingan Biot–Savart dengan Hukum Ampère</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan kapan dua hukum ekuivalen ini saling melengkapi dan mengapa Buku 42 mendalami Ampère.</p>
  <details>
  <summary><h3>A. Ekuivalensi Matematis ∇ × B = µ₀ J dan ∇ · B = 0</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa hukum Biot–Savart memenuhi kedua persamaan Maxwell magnetostatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan persamaan divergen dan curl medan B.</p>
  <h4>Poin bahasan</h4><p>Biot–Savart → ∇·B = 0 dan ∇×B = µ₀J (Griffiths, 2024).</p>
  <h4>Definisi &amp; notasi</h4><p>Keduanya menggambarkan fisika yang persis sama pada rezim statis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Biot–Savart untuk perhitungan langsung dan Ampère untuk eksploitasi simetri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baik Biot–Savart maupun Ampère memberi jawaban identik µ₀I/(2πs) bagi kawat lurus tak hingga. Latihan: Mengapa pada kawat berhingga hukum Ampère sulit dipakai menghitung B?</p>
  <h4>Batas Cakupan</h4><p>Pembuktian identitas Dirac delta penuh di Buku 42.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 41 dan Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Mengira Biot–Savart dan Ampère adalah hukum fisika berbeda yang bersaing.</p>
  </details>
  <details>
  <summary><h3>B. Empat Simetri Emas Hukum Ampère</h3></summary>
  <p><strong>Catatan:</strong> Memetakan geometri yang langsung diselesaikan dalam 3 baris dengan Ampère.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali keempat simetri klasik Ampère.</p>
  <h4>Poin bahasan</h4><p>Kawat lurus tak hingga, solenoida tak hingga, toroid ideal, dan lembar arus tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk semua bentuk di luar keempat simetri ini, Biot–Savart wajib dipakai! (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dulu apakah |B| konstan sepanjang loop Amperian sebelum menarik B keluar integral.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menghitung B di sumbu loop lingkaran tunggal tidak punya loop Amperian ber-|B| konstan sehingga Biot–Savart tetap metode utama. Latihan: Mengapa hukum Ampère tetap 'benar' meski sulit dipakai pada persegi?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan detail loop Amperian berada di Buku 42.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan Buku 41 vs 42.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menarik |B| keluar integral saat tidak ada simetri.</p>
  </details>
  <details>
  <summary><h3>C. Tabel Perbandingan: Biot–Savart vs Ampère</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kelebihan dan keterbatasan praktis kedua metode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih alat hitung tercepat dan teraman untuk tiap soal.</p>
  <h4>Poin bahasan</h4><p>Kemudahan aljabar, kebutuhan simetri, penanganan segmen pendek, kesesuaian numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Biot–Savart = kalkulator universal; Ampère = jalan pintas simetri (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai selalu dengan memeriksa simetri Ampère; bila gagal, beralih ke Biot–Savart.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solenoida tak hingga memakan 1 menit lewat Ampère vs 15 menit integral Biot–Savart; sebaliknya busur 60° hanya dapat dikerjakan Biot–Savart. Latihan: Pilih metode terbaik untuk menghitung B di pusat segiempat berarus.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan arus pergeseran Maxwell.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu mengintegralkan Biot–Savart pada kabel koaksial simetris.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi Arus Pergeseran Maxwell (Tinjauan Singkat)</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan syarat statis yang akan diperluas di bab elektrodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebut suku tambahan µ₀ ε₀ ∂E/∂t.</p>
  <h4>Poin bahasan</h4><p>Saat medan listrik berubah waktu (misal pengisian kapasitor), curl B mendapat suku Maxwell.</p>
  <h4>Definisi &amp; notasi</h4><p>∇ × B = µ₀ J + µ₀ ε₀ ∂E/∂t (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waspadai kapasitor dan frekuensi tinggi di luar domain buku ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di celah pelat kapasitor yang sedang diisi arus, arus konduksi J = 0 namun medan B tetap muncul akibat ∂E/∂t ≠ 0. Latihan: Mengapa suku arus pergeseran dapat diabaikan pada arus DC konstan?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan gelombang EM penuh dirujuk ke cabang Gelombang EM.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan wawasan lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan statis tetap lengkap untuk radiasi cahaya.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Keputusan Memilih Metode (5 Kasus)</h3></summary>
  <p><strong>Catatan:</strong> Menguji kecepatan pembaca memilih Biot–Savart atau Ampère.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membenarkan pilihan metode pada lima geometri acak.</p>
  <h4>Poin bahasan</h4><p>Kawat 20 cm, toroid, loop lingkaran, solenoida pendek 1:1, lembar luas.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan tepat menghemat waktu dan mencegah kesalahan konseptual (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan alasan simetri satu baris sebelum memulai perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solenoida berasio panjang/diameter 1:1 wajib memakai Biot–Savart (Bab 6.A) karena efek ujung terlalu besar untuk Ampère. Latihan: Tentukan metode bagi dua kabel sejajar berjarak d.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan teorema Stokes penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan menyiapkan transisi menuju aplikasi energi medan magnet pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan penerapan Hukum Ampère pada kawat pendek atau loop tunggal tanpa simetri melingkar/silindris.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Sifat Energi Medan Magnet dan Aplikasi MRI (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan kuat medan B hasil Biot–Savart dengan energi tersimpan dan elektromagnet medis.</p>
  <details>
  <summary><h3>A. Kerapatan Energi Magnetik u_B = B² / (2 µ₀)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi yang tersimpan di setiap meter kubik ruang bermedan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung u_B (J/m³) dan energi total U = u_B · V.</p>
  <h4>Poin bahasan</h4><p>Analogi terhadap u_E = ½ ε₀ E² elektrostatika; orde tekanan magnetik.</p>
  <h4>Definisi &amp; notasi</h4><p>u_B = B² / (2 µ₀) (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan SI penuh agar hasil langsung dalam J/m³.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di dalam magnet MRI B = 1,5 T, kerapatan energi mencapai u_B = 8.95 × 10⁵ J/m³ (~0,9 MJ/m³!). Latihan: Hitung energi total di dalam ruang tabung MRI volume 1,0 m³.</p>
  <h4>Batas Cakupan</h4><p>Induktansi penuh L = 2U/I² dibahas di buku induksi.</p>
  <h4>Keterkaitan</h4><p>Dasar keselamatan energi MRI.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi 2 atau menaruh µ₀ di pembilang.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Dasar Elektromagnet MRI 1,5 T – 3 T</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan solenoida superkonduktor, homogenitas ppm, dan kumparan gradien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan fungsi tiga jenis kumparan di dalam mesin MRI.</p>
  <h4>Poin bahasan</h4><p>Main coil (medan statis B₀ superkonduktor); gradient coils (pemetaan posisi); RF coils (eksitasi proton).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh desain mengacu ke hukum Biot–Savart dan keseragaman medan (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan peran medan statis B₀ (T) dari pulsa gradien (mT/m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Magnet MRI 1,5 T menggunakan lilitan superkonduktor NbTi dalam helium cair 4,2 K agar arus besar terus mengalir tanpa rugi panas. Latihan: Mengapa ruang pemeriksaan MRI membutuhkan kumparan shim tambahan?</p>
  <h4>Batas Cakupan</h4><p>Fisika resonansi spin nuklir NMR dibahas di Fisika Kuantum/Medis.</p>
  <h4>Keterkaitan</h4><p>Contoh aplikasi utama di Batas Cakupan buku!</p>
  <h4>Kesalahan umum</h4><p>Mengira magnet MRI dimatikan setiap kali selesai memindai satu pasien.</p>
  </details>
  <details>
  <summary><h3>C. Medan Bocor (Fringe Field) dan Zona Keselamatan MRI</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak aman menggunakan peluruhan dipol 1/r³.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan garis batas keselamatan 5 Gauss (0,5 mT).</p>
  <h4>Poin bahasan</h4><p>Garis 5 Gauss membatasi area terlarang bagi implan pacu jantung; perisai aktif (active shielding) menggunakan lilitan luar berlawanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Active shielding memotong medan jauh tanpa dinding besi ribuan ton (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu batas garis 5 G sebelum membawa barang feromagnetik masuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa perisai aktif, magnet 3 T memiliki medan berbahaya beberapa meter di luar ruangan; kumparan penyeimbang luar memotongnya tajam dalam ~2–3 meter. Latihan: Mengapa benda besi seperti tabung oksigen sangat berbahaya jika dibawa dekat mulut MRI?</p>
  <h4>Batas Cakupan</h4><p>Protokol keselamatan klinis penuh dirujuk ke standar rumah sakit.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4.B (1/r³), Bab 12.B, dan Bab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan magnet MRI langsung bernilai nol di luar bingkai plastik.</p>
  </details>
  <details>
  <summary><h3>D. Pemanfaatan Solenoida dan Toroid pada Akselerator Partikel</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan peran magnet fokus dan pemandu lintasan melingkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan peran solenoida vs dipole bending magnet.</p>
  <h4>Poin bahasan</h4><p>Medan seragam memandu lintasan melingkar; magnet superkonduktor mencapai &gt; 8 T pada LHC.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio medan tinggi memungkinkan radius lintasan lebih ringkas (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan keseimbangan gaya sentripetal dan gaya Lorentz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan B dari 2 T ke 8 T memungkinkan partikel berenergi sama berputar dengan radius 4× lebih kecil. Latihan: Hitung kerapatan energi u_B pada magnet B = 8 T.</p>
  <h4>Batas Cakupan</h4><p>Mekanika berkas relativistik penuh berada di Fisika Partikel.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi teknologi tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mengira solenoida lurus digunakan untuk membelokkan berkas melingkar.</p>
  </details>
  <details>
  <summary><h3>E. Tinjauan Keselamatan Energi Quench Magnet Superkonduktor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pelepasan cepat seluruh energi magnetik tersimpan saat superkonduktivitas hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi volume gas helium yang menguap saat quench.</p>
  <h4>Poin bahasan</h4><p>Quench mengubah seluruh U_B menjadi panas I²R lokal dalam hitungan detik; kewajiban pipa buang helium (quench pipe).</p>
  <h4>Definisi &amp; notasi</h4><p>U_tot = u_B · V (MJ) (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah masuk ke ruang magnet quench tanpa ventilasi oksigen memadai (risiko asfiksia helium).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Energi tersimpan 2 MJ yang dilepaskan tiba-tiba ke helium cair (~2,6 kJ/L kalor uap) menguapkan ratusan liter helium cair menjadi ratusan m³ gas! Latihan: Mengapa ruang MRI selalu memiliki sensor oksigen di dindingnya?</p>
  <h4>Batas Cakupan</h4><p>Prosedur pemulihan quench pabrikan di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 (Energi Medan Magnet dan Aplikasi MRI).</p>
  <h4>Kesalahan umum</h4><p>Menganggap helium hanya berbahaya karena suhu dinginnya saja tanpa risiko asfiksia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Eksperimen dan Verifikasi Hukum Biot–Savart di Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan rumus analitik Bab 2–7 dengan pengukuran sensor Hall nyata.</p>
  <details>
  <summary><h3>A. Memetakan Sumbu Solenoida Panjang vs Pendek</h3></summary>
  <p><strong>Catatan:</strong> Mengukur B_z(z) sepanjang sumbu dan membandingkan terhadap kurva Biot–Savart.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis bentuk kurva lonceng dan rasio B_ujung / B_pusat.</p>
  <h4>Poin bahasan</h4><p>Pemasangan sensor Hall pada rel non-magnetik; pencatatan tiap 1 cm.</p>
  <h4>Definisi &amp; notasi</h4><p>B_ujung / B_pusat ≈ 0,5 untuk solenoida panjang (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan catu daya arus konstan dan pantau suhu lilitan agar I tidak drift.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran di pusat solenoida memberi 4,0 mT dan tepat di tepi ujung memberi 2,05 mT (rasio 0,51, selaras teori!). Latihan: Mengapa pada solenoida sangat pendek (L = R) rasio B_ujung/B_pusat tidak lagi 0,5?</p>
  <h4>Batas Cakupan</h4><p>Koreksi tebal dinding kumparan disinggung terpisah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6.A dan 6.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai batang penggaris baja untuk mendorong sensor Hall.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Hukum 1/s Kawat Lurus Panjang</h3></summary>
  <p><strong>Catatan:</strong> Membuat plot log–log B terhadap jarak s untuk mengekstrak kemiringan −1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai µ₀ eksperimen dari regresi data.</p>
  <h4>Poin bahasan</h4><p>log B = log(µ₀ I / 2π) − 1 · log s; koreksi latar medan Bumi.</p>
  <h4>Definisi &amp; notasi</h4><p>Slope teori tepat −1,0 (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengukuran saat arus +I lalu −I untuk mengeliminasi offset B Bumi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Metode pembalikan arus (+I dan −I) mengambil B = (B_+ − B_−)/2 sehingga gangguan magnet Bumi hilang sempurna dari hasil. Latihan: Jika kemiringan plot log–log terukur −0,95, sebutkan 2 penyebab sistematisnya.</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik chi-kuadrat penuh di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan arah medan magnet Bumi saat mengukur beberapa µT dekat kawat.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi Medan di Pusat Loop dan Helmholtz</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan grafik B vs I pada dua geometri untuk mengonfirmasi faktor (4/5)^(3/2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi rasio B_Helmholtz / B_1-loop ≈ 1,431.</p>
  <h4>Poin bahasan</h4><p>Satu loop: µ₀NI/(2R); dua loop Helmholtz: 2 × (4/5)^(3/2) × B_1-loop.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio teori eksak = 2 × (0,8)^(3/2) = 1,431 (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur di titik tengah persis menggunakan penanda mekanik akrilik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila 1 loop memberi 0,50 mT pada 1 A, sepasang Helmholtz tepat berjarak R wajib memberi 0,716 mT pada 1 A. Latihan: Apa yang terjadi pada B di titik tengah bila jarak digeser menjadi 1,5 R?</p>
  <h4>Batas Cakupan</h4><p>Ralat posisi sumbu x/y tidak dihitung rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Salah membandingkan Helmholtz terhadap dua loop yang bertumpuk di titik sama (rasio 2,0).</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Toroid dan Deteksi Medan Bocor</h3></summary>
  <p><strong>Catatan:</strong> Menguji seberapa kecil medan di luar toroid dibanding di dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara mengukur ketiadaan bocoran memakai probe Hall sensitif.</p>
  <h4>Poin bahasan</h4><p>Gunakan toroid ber-celah kecil vs rapat; catat rasio B_luar / B_dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk toroid rapat ideal, B_luar ≈ 0 (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Putar arah probe untuk mendeteksi komponen residu aksial akibat kemiringan lilitan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran di permukaan luar toroid terlilit rapat hanya membaca &lt; 1% dari medan dalam, sesuai prediksi Biot–Savart. Latihan: Apa penyebab sisa medan kecil di luar toroid nyata?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji kebocoran EMI EMC standar IEC.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mendeteksi komponen kecil medan Bumi dan menganggapnya kebocoran toroid.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Ralat dan Daftar Periksa Praktikum</h3></summary>
  <p><strong>Catatan:</strong> Menyusun standar pencatatan data mentah dan ketidakpastian alat ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber galat terbesar pada praktikum Biot–Savart.</p>
  <h4>Poin bahasan</h4><p>Resolusi sensor Hall, sudut kemiringan probe, ketelitian mistar, drift arus, dan gangguan baja meja.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil eksperimen diterima baik bila teori berada di dalam rentang x̄ ± 2σ (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat suhu, alat ukur, dan jarak eksak dalam tabel sejak awal sesi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Galat kemiringan sudut 10° hanya menyumbang 1,5%, sedangkan galat jarak s sebesar 2 mm pada s = 10 mm langsung memicu galat 20%! Latihan: Sebutkan variabel mana yang paling sensitif terhadap ralat pada pengukuran 1/s dekat kawat.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan peralihan ke studi kasus perancangan pada Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ralat pengukuran jarak s ketika probe terlalu dekat ke kawat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus 1: Merancang Magnet Solenoida Laboratorium</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan perhitungan lilitan, ukuran kawat, resistansi, dan daya untuk target B = 20 mT.</p>
  <details>
  <summary><h3>A. Menentukan Geometri dan Rapat Lilitan n</h3></summary>
  <p><strong>Catatan:</strong> Memilih L = 0,30 m, R = 0,04 m (rasio L/R = 7,5) agar medan cukup seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung produk N·I yang dibutuhkan untuk target 20 mT.</p>
  <h4>Poin bahasan</h4><p>N I = B L / µ₀.</p>
  <h4>Definisi &amp; notasi</h4><p>Target B = 0,020 T → N I = 4775 A-turn (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa pula koreksi solenoida berhingga di pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila dipilih arus kerja I = 5 A, dibutuhkan N = 4775 / 5 = 955 lilitan (n ≈ 3183/m). Latihan: Hitung N bila I diturunkan ke 2,5 A.</p>
  <h4>Batas Cakupan</h4><p>Desain struktur pendingin paksa di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6.A–B.</p>
  <h4>Kesalahan umum</h4><p>Memilih arus sangat tinggi tanpa mengecek kemampuan catu daya.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung Jumlah Lapisan dan Diameter Kawat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan 955 lilitan muat di atas selongsong sepanjang 0,30 m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah lapis M berdasarkan diameter kawat email d.</p>
  <h4>Poin bahasan</h4><p>Lilitan per lapis = L / d; M = ⌈N / (L/d)⌉.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk I = 5 A aman kontinu digunakan kawat tembaga ≈ Ø1,5 mm (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan faktor kerapatan lilitan (~0,9) karena isolasi email.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat d = 1,5 mm pada L = 0,30 m memuat 200 lilitan/lapis, sehingga 955 lilitan memerlukan 5 lapis (tebal total ~7,5 mm). Latihan: Berapa lapis yang dibutuhkan jika d = 1,0 mm?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan termal titik panas dalam gulungan di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah kawat muat sepanjang silinder.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Panjang Kawat, Hambatan, dan Daya Panas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung R dan P = I²R untuk memilih catu daya DC yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan kerja V = I R dan daya P dalam Watt.</p>
  <h4>Poin bahasan</h4><p>L_kawat = N · 2π R_avg; R = ρ_Cu L_kawat / A.</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_Cu = 1,68 × 10⁻⁸ Ω·m (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tegangan dan arus tidak melebihi batas power supply laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: R_avg = 0,044 m, N = 955 → L_kawat ≈ 264 m. Dengan Ø1,5 mm (A = 1,77×10⁻⁶ m²), R ≈ 2,51 Ω → pada I = 5 A butuh V = 12,6 V dan daya panas P = 62,8 W! Latihan: Hitung daya jika kawat diganti Ø2,0 mm.</p>
  <h4>Batas Cakupan</h4><p>Kenaikan resistansi tembaga akibat suhu panas (+0,4%/°C) disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori magnet ke realitas listrik.</p>
  <h4>Kesalahan umum</h4><p>Membeli catu daya 5 V untuk menggerakkan kumparan 2,5 Ω pada 5 A.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi Medan di Pusat dan Ujung Menggunakan Biot–Savart</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan nilai ideal terhadap rumus berhingga θ₁, θ₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor koreksi berhingga L/(√(L²+4R²)).</p>
  <h4>Poin bahasan</h4><p>B_aktual = B_inf × L / √(L² + 4R²).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan L = 0,30 m dan R_avg = 0,044 m, faktor koreksi = 0,960 (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Naikkan arus 4% bila ingin mencapai tepat 20,0 mT di pusat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 20,0 mT × 0,960 = 19,2 mT (galat −4% akibat panjang berhingga). Arus dinaikkan ke 5,21 A untuk mencapai 20,0 mT tepat. Latihan: Berapa panjang L agar faktor koreksi ≥ 0,99?</p>
  <h4>Batas Cakupan</h4><p>Variasi radial tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap L/R = 7,5 selalu memberi B eksak tanpa efek ujung.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Keamanan Energi dan Batas Waktu Operasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemanasan tidak melelehkan isolasi email.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang batas waktu nyala kontinu dan tanda bahaya panas.</p>
  <h4>Poin bahasan</h4><p>Gunakan isolasi kelas B/F (130–155 °C), sekering arus lebih, dan sakelar pemutus darurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk solenoida udara kecil, energi tersimpan masih kecil namun pemanasan Joule cepat (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau suhu permukaan gulungan pada uji 5 menit pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 63 W tanpa kipas, kumparan kecil dapat memanas melewati 80 °C dalam 10–15 menit — perlu kipas pendingin atau mode pulsa. Latihan: Mengapa menaruh sakelar pelepas arus tiba-tiba tanpa dioda proteksi berbahaya pada kumparan besar?</p>
  <h4>Batas Cakupan</h4><p>Proteksi flyback induktif dibahas di bab induksi berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 1.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan kumparan 63 W berjam-jam tanpa ventilasi udara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus 2: Pemetaan Medan Kabel Daya dan Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan superposisi Biot–Savart untuk mengevaluasi medan magnet arus DC di sekitar jalur kabel.</p>
  <details>
  <summary><h3>A. Medan dari Kabel Tunggal vs Pasangan Kabel Rapat (Twisted Pair)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kabel pergi–pulang rapat memangkas medan jauh drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio pengurangan medan pasangan kabel sejajar jarak d.</p>
  <h4>Poin bahasan</h4><p>B_single = µ₀I/(2πs); B_pair ≈ µ₀ I d / (2π s²) untuk s ≫ d!</p>
  <h4>Definisi &amp; notasi</h4><p>Peluruhan berubah dari 1/s menjadi 1/s² (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapatkan selalu kabel daya positif dan negatif untuk menekan EMI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus 10 A pada jarak s = 1 m menghasilkan 2,0 µT untuk kabel tunggal; bila kabel pergi–pulang berjarak d = 1 cm (0,01 m), B turun 100× menjadi hanya 0,02 µT! Latihan: Hitung B pada s = 0,5 m untuk d = 0,02 m.</p>
  <h4>Batas Cakupan</h4><p>Untuk arus AC 50 Hz berlaku pula hukum quasi-statis sama.</p>
  <h4>Keterkaitan</h4><p>Menerapkan superposisi Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Merentangkan kabel daya positif dan negatif berjauhan mengelilingi meja lab.</p>
  </details>
  <details>
  <summary><h3>B. Efek Jarak Aman Sensor Sensitif dari Busbar DC</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak s minimum agar medan pengganggu turun di bawah 1 µT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecahkan s = µ₀ I / (2π B_max).</p>
  <h4>Poin bahasan</h4><p>Busbar arus tinggi 100–500 A pada fasilitas industri/server.</p>
  <h4>Definisi &amp; notasi</h4><p>s_min = µ₀ I / (2π B_max) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan faktor aman 2× bila busbar berbentuk pasangan tidak sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Busbar tunggal I = 200 A menghasilkan B &lt; 1 µT baru pada jarak s &gt; 40 m! Dengan pengembalian rapat (d = 2 cm), jarak aman turun drastis ke &lt; 1 m. Latihan: Hitung s_min untuk arus 50 A kabel tunggal pada batas 5 µT.</p>
  <h4>Batas Cakupan</h4><p>Standar batas paparan EMF publik ICNIRP dirujuk terpisah.</p>
  <h4>Keterkaitan</h4><p>Aplikasi keselamatan EMI nyata.</p>
  <h4>Kesalahan umum</h4><p>Memasang sensor magnetometer presisi tepat di belakang rak daya DC.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Medan di Dekat Kumparan Induktor Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan medan jauh dari induktor lurus vs toroidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan manfaat pilihan bentuk toroid untuk mengurangi interferensi PCB.</p>
  <h4>Poin bahasan</h4><p>Induktor terbuka berperilaku sebagai dipol 1/r³; toroid terkurung penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>B_dip ≈ µ₀ m / (2π r³) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Orientasikan dua induktor terbuka saling tegak lurus bila berdekatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menjauhkan sensor dari 5 cm ke 10 cm dari induktor terbuka memangkas gangguan 8× lipat. Latihan: Sebutkan 1 cara menurunkan gangguan magnetik pada papan elektronik tanpa menambah jarak.</p>
  <h4>Batas Cakupan</h4><p>Kajian kopling induksi bersama M berada di bab induksi berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4.B dan Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jarak beberapa sentimeter cukup aman untuk semua induktor berinti udara.</p>
  </details>
  <details>
  <summary><h3>D. Mengurangi Interferensi Loop Tanah (Ground Loop)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan luas loop kabel dengan sensitivitas penangkapan gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa memperkecil luas loop A menekan kerentanan sinyal.</p>
  <h4>Poin bahasan</h4><p>Luas A kecil mengurangi fluks tautan pengganggu (Φ = B · A).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kabel twisted-pair agar luas tiap segmen kecil saling meniadakan (Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jalur kabel sinyal rapat ke kabel ground baliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memilin kabel sensor memotong luas efektif loop penangkap medan hingga lebih dari 95%. Latihan: Jelaskan hubungan antara luas loop dengan interferensi magnetik luar.</p>
  <h4>Batas Cakupan</h4><p>Topik ggl induksi penuh dibahas di bab Faraday.</p>
  <h4>Keterkaitan</h4><p>Aplikasi praktis bagi mahasiswa lab.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kabel sinyal dan kabel ground membentuk lingkaran lebar di atas meja.</p>
  </details>
  <details>
  <summary><h3>E. Kesimpulan Praktis Desain Rendah Interferensi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga aturan emas penataan kabel berarus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit tata kabel meja laboratorium sederhana.</p>
  <h4>Poin bahasan</h4><p>1. Rapatkan kabel pergi–pulang; 2. Gunakan pilinan twisted pair; 3. Jauhkan jalur arus tinggi dari sensor sensitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh aturan merupakan konsekuensi langsung hukum Biot–Savart (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan sejak awal perakitan praktikum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penataan ulang kabel daya meja laboratorium dengan pilinan rapi menurunkan derau magnetik latar sensor dari 15 µT ke &lt; 0,5 µT. Latihan: Audit satu set kabel perangkat di sekitar Anda.</p>
  <h4>Batas Cakupan</h4><p>Standar uji EMC industri dirujuk terpisah.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira perisai aluminium tipis cukup membungkus kabel arus DC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Medan dari Konfigurasi Arus Tiga Dimensi dan Dipol</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih ekspansi vektor medan B untuk kawat heliks, siku, pita paralel, dan dipol loop.</p>
  <details>
  <summary><h3>A. Medan dari Kawat Berbentuk Spiral/Heliks</h3></summary>
  <p><strong>Catatan:</strong> Memecah komponen aksial dan melingkar lilitan heliks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan kontribusi arus aksial (I) dan melingkar (n I).</p>
  <h4>Poin bahasan</h4><p>B_z ≈ µ₀ n I; komponen keliling B_φ = µ₀ I / (2π s).</p>
  <h4>Definisi &amp; notasi</h4><p>Superposisi solenoida dan kawat lurus (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan kedua komponen secara vektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Heliks pitch rapat (p ≪ R) didominasi B_z seperti solenoida ideal. Latihan: Hitung B_φ pada s = 0,10 m, I = 5 A.</p>
  <h4>Batas Cakupan</h4><p>Koreksi medan riak lokal tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 (solenoida).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan komponen keliling arus aksial.</p>
  </details>
  <details>
  <summary><h3>B. Kawat Menekuk Membentuk Sudut Siku (L-Shape)</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan dua kawat semi-tak hingga pada sudut 90°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B = (µ₀ I / 4π)(1/x + 1/y).</p>
  <h4>Poin bahasan</h4><p>Kedua kaki menyumbang arah sama di kuadran dalam.</p>
  <h4>Definisi &amp; notasi</h4><p>B(x, y) = (µ₀ I / 4π)(1/x + 1/y) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan jarak tegak lurus masing-masing kaki.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: x = y = 0,10 m, I = 10 A → B = 20 µT. Latihan: Hitung B pada (0,05 m; 0,10 m).</p>
  <h4>Batas Cakupan</h4><p>Sudut non-90° umum di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus kawat tak hingga penuh untuk kedua kaki.</p>
  </details>
  <details>
  <summary><h3>C. Pita Arus Paralel Tak Hingga Berlawanan Arah</h3></summary>
  <p><strong>Catatan:</strong> Mengurung medan seragam di antara dua pelat arus paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B_dalam = µ₀ K dan B_luar = 0.</p>
  <h4>Poin bahasan</h4><p>Dua lembar +K dan −K saling menguatkan di tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>B_dalam = µ₀ K (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analogi kapasitor pelat sejajar elektrostatika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: K = 500 A/m → B_dalam = 0,628 mT seragam. Latihan: Hitung B bila kedua arus searah.</p>
  <h4>Batas Cakupan</h4><p>Efek tepi pelat lebar terbatas diabaikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan di tengah saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>D. Ekspansi Dipol Jauh untuk Loop Berbentuk Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung momen dipol m = I A untuk loop poligon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung B_z ≈ µ₀ m / (2π z³).</p>
  <h4>Poin bahasan</h4><p>Hanya luas A dan arus I yang menentukan medan dipol jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>m = I · A (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan z ≥ 5× ukuran loop.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persegi sisi 0,1 m, I = 10 A → m = 0,10 A·m²; z = 1 m memberi 2,0×10⁻⁸ T. Latihan: Bandingkan dengan lingkaran luas sama.</p>
  <h4>Batas Cakupan</h4><p>Suku kuadrupol tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 dan Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira bentuk loop mengubah pangkat 1/z³.</p>
  </details>
  <details>
  <summary><h3>E. Uji Batas dan Dimensi untuk Konfigurasi 3D</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keabsahan akhir rumus 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan uji limit s → ∞ dan dimensi µ₀ I / [panjang].</p>
  <h4>Poin bahasan</h4><p>Konsistensi tanda tangan kanan dan perilaku asimtotik.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua ekspresi B memiliki dimensi µ₀ I / [L] (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji substitusi angka ekstrem untuk mengecek tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada L-shape saat x → ∞, tersisa µ₀ I / (4π y). Latihan: Lakukan uji serupa untuk pita paralel saat K → 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup potensial skalar magnetik.</p>
  <h4>Keterkaitan</h4><p>Menuju Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menerima rumus integrasi tanpa uji batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Potensial Vektor Magnetik A (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan jembatan matematis B = ∇ × A yang menyederhanakan banyak perhitungan sumber arus lanjutan.</p>
  <details>
  <summary><h3>A. Definisi Potensial Vektor B = ∇ × A</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ∇ · B = 0 dengan keberadaan potensial vektor A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat Coulomb gauge ∇ · A = 0.</p>
  <h4>Poin bahasan</h4><p>A(r) = (µ₀/4π) ∫ J(r′)/ℛ dτ′; satuan T·m.</p>
  <h4>Definisi &amp; notasi</h4><p>B = ∇ × A (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Coulomb gauge untuk menyederhanakan persamaan Poisson vektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada solenoida tak hingga, A mengarah keliling φ̂ dengan besar A = ½ B s di dalam. Latihan: Buktikan ∇ × A memberi B_z = B konstan di dalam solenoida.</p>
  <h4>Batas Cakupan</h4><p>Transformasi gauge lanjut dirujuk ke Buku 42.</p>
  <h4>Keterkaitan</h4><p>Pelengkap teori Biot–Savart.</p>
  <h4>Kesalahan umum</h4><p>Menganggap potensial magnetik selalu berupa skalar seperti V listrik.</p>
  </details>
  <details>
  <summary><h3>B. Potensial Vektor Kawat Lurus Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bentuk logaritmik A_z = −(µ₀ I / 2π) ln(s / s₀).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengambil curl A untuk kembali ke B = µ₀ I / (2π s).</p>
  <h4>Poin bahasan</h4><p>Tidak ada nol alami di s → ∞ sehingga butuh titik acuan s₀.</p>
  <h4>Definisi &amp; notasi</h4><p>A_z = −(µ₀ I / 2π) ln(s / s₀) (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan koordinat silinder saat menghitung curl A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengambil −∂A_z/∂s langsung menghasilkan µ₀ I / (2π s). Latihan: Mengapa konstanta s₀ tidak memengaruhi medan B?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kawat lurus panjang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2.B dan Bab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menetapkan A(∞) = 0 pada kawat tak hingga.</p>
  </details>
  <details>
  <summary><h3>C. Potensial Vektor Dipol Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan A_dip = (µ₀ / 4π) (m × r̂) / r².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan peluruhan A_dip (1/r²) terhadap B_dip (1/r³).</p>
  <h4>Poin bahasan</h4><p>A sejajar φ̂; dasar penurunan medan dipol lengkap.</p>
  <h4>Definisi &amp; notasi</h4><p>A_dip = (µ₀ / 4π) (m × r̂) / r² (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus ini untuk menghitung medan di seluruh sudut θ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk m = 1 A·m² di bidang ekuator (θ = 90°), r = 1 m memberi |A| = 10⁻⁷ T·m. Latihan: Sebutkan arah vektor A_dip pada sumbu z (θ = 0°).</p>
  <h4>Batas Cakupan</h4><p>Multipol magnetik orde tinggi tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar pangkat 1/r² milik A dengan 1/r³ milik B.</p>
  </details>
  <details>
  <summary><h3>D. Fluks Magnetik via Teorema Stokes (Φ_B = ∮ A · dl)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah integral luas fluks menjadi integral garis batas loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fluks solenoida dari keliling 2π s · A_φ.</p>
  <h4>Poin bahasan</h4><p>Φ_B = ∫ (∇ × A) · dA = ∮ A · dl.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan langsung dengan efek kuantum Aharonov–Bohm (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih lintasan batas C yang sesuai arah simetri A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solenoida radius R dengan A_φ(R) = ½ B R menghasilkan ∮ A · dl = 2πR (½BR) = B π R² = Φ_B! Latihan: Mengapa A tetap ada di luar solenoida meski B = 0?</p>
  <h4>Batas Cakupan</h4><p>Efek Aharonov–Bohm penuh berada di Fisika Kuantum.</p>
  <h4>Keterkaitan</h4><p>Jembatan elegan menuju Hukum Ampère dan induksi.</p>
  <h4>Kesalahan umum</h4><p>Mengira integral garis A hanya berlaku di daerah B ≠ 0.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan A dengan Induksi Listrik E = −∂A/∂t (Tinjauan)</h3></summary>
  <p><strong>Catatan:</strong> Memberi pratinjau bagaimana potensial vektor bekerja saat arus berubah waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arah ggl induksi melalui perubahan A.</p>
  <h4>Poin bahasan</h4><p>E_ind = −∂A/∂t sejajar arah perubahan arus.</p>
  <h4>Definisi &amp; notasi</h4><p>Menjadi penghubung alami antara magnetostatika dan elektrodinamika (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat selalu buku ini tetap membatasi hitungan utama pada arus tunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika arus solenoida dinaikkan, ∂A/∂t searah φ̂ sehingga E_ind muncul melawan arah kenaikan arus. Latihan: Mengapa medan listrik induksi membentuk loop tertutup?</p>
  <h4>Batas Cakupan</h4><p>Detail hukum Faraday dibahas di buku induksi berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum rekapitulasi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira potensial vektor tidak memiliki makna fisis saat arus berubah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Ringkasan Rumus, Kesalahan Umum, dan Uji Mandiri</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh persamaan Biot–Savart dari kawat hingga toroid serta memetakan transisi ke Buku 42.</p>
  <details>
  <summary><h3>A. Peta Rumus Inti Hukum Biot–Savart</h3></summary>
  <p><strong>Catatan:</strong> Satu lembar rangkuman seluruh hasil analitik buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rumus tepat untuk enam geometri utama.</p>
  <h4>Poin bahasan</h4><p>Kawat tak hingga µ₀I/(2πs); segmen (sinθ₂−sinθ₁); busur µ₀Iφ/(4πR); sumbu loop µ₀IR²/[2(R²+z²)^(3/2)]; Helmholtz 0,7155 µ₀NI/R; solenoida µ₀nI; toroid µ₀NI/(2πr); lembar µ₀K/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu konfirmasi syarat geometri dan batas asumsi sebelum memakai rumus (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dimensi T pada setiap hasil perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat, solenoida, dan toroid semuanya mengandung rasio µ₀ I dibagi satuan panjang (m). Latihan: Tulis satuan SI dari masing-masing µ₀, n, K, dan J.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan rumus hukum Ampère lanjutan.</p>
  <h4>Keterkaitan</h4><p>Rujukan cepat Bab 1–16.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memakai sin θ untuk solenoida dan cos θ untuk kawat lurus.</p>
  </details>
  <details>
  <summary><h3>B. Tujuh Kesalahan Terbanyak Saat Menggunakan Biot–Savart</h3></summary>
  <p><strong>Catatan:</strong> Daftar jebakan aljabar dan vektor yang paling sering muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari seluruh ketujuh kesalahan sebelum mengerjakan ujian.</p>
  <h4>Poin bahasan</h4><p>Salah arah ℛ = r′ − r; lupa sin θ di dl × r̂; memakai derajat pada busur φ; lupa faktor ½ di ujung solenoida; menyamakan B toroid konstan; memakai rumus kawat tak hingga dekat ujung; lupa jarak s ≠ lebar a.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi arah dengan tangan kanan secara independen dari rumus aljabar (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji limit ekstrem (z → 0, z → ∞, L → ∞) pada setiap jawaban akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menguji rumus solenoida berhingga saat L → ∞ langsung mengonfirmasi cos θ₂ − cos θ₁ = 1 − (−1) = 2 sehingga kembali ke µ₀ n I. Latihan: Uji rumus loop sumbu z saat z = 0.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan kalkulus lanjut di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Kesalahan umum Bab 1–16.</p>
  <h4>Kesalahan umum</h4><p>Mengakhiri soal analitik tanpa uji batas dimensi dan arah.</p>
  </details>
  <details>
  <summary><h3>C. Uji Kompetensi Terpadu: Tiga Soal Analisis</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tolok ukur pemahaman penuh seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal gabungan kawat–busur, solenoida berhingga, dan toroid.</p>
  <h4>Poin bahasan</h4><p>Soal 1: hairpin R = 10 cm; Soal 2: solenoida L/R = 5; Soal 3: fluks penampang persegi toroid.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar lulus mandiri: akurasi numerik ±1% dan arah vektor benar (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan sketsa diagram, koordinat, rumus, dan satuan pada tiap langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Soal hairpin R = 0,10 m, I = 10 A → B = 5,14×10⁻⁵ T masuk/keluar sesuai arah arus. Latihan: Selesaikan soal solenoida L = 0,20 m, R = 0,04 m, n = 1000/m, I = 2 A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan kunci panjang penuh.</p>
  <h4>Keterkaitan</h4><p>Menguji kesiapan sebelum Buku 42.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus tanpa menggambar arah vektor.</p>
  </details>
  <details>
  <summary><h3>D. Posisi Buku 41 dalam Rumpun Magnetostatika dan Induksi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan alur kurikulum Buku 40 → 41 → 42.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum kontribusi unik masing-masing buku.</p>
  <h4>Poin bahasan</h4><p>Buku 40: aksi/gaya medan B; Buku 41: sumber medan B integral (Biot–Savart); Buku 42: simetri Hukum Ampère dan lanjutannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiganya bersama membentuk penguasaan penuh magnetostatika klasik (Griffiths, 2024; Purcell &amp; Morin, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan catatan buku ini sebagai referensi saat mempelajari induksi Faraday.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah memahami medan solenoida dari Biot–Savart (Buku 41), pembuktian ulang melalui loop Amperian di Buku 42 akan terasa sangat intuitif. Latihan: Sebutkan 2 topik utama yang menanti di Buku 42.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci silabus lengkap seluruh cabang.</p>
  <h4>Keterkaitan</h4><p>Menutup peta rumpun.</p>
  <h4>Kesalahan umum</h4><p>Melompati Buku 41 langsung ke persamaan Maxwell.</p>
  </details>
  <details>
  <summary><h3>E. Langkah Selanjutnya Menuju Buku 42 (Hukum Ampère)</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan persiapan mental dan teknis untuk hukum integral sirkulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan bentuk awal ∮ B · dl = µ₀ I_enc sebagai jembatan.</p>
  <h4>Poin bahasan</h4><p>Konsep arus terlingkupi I_enc dan loop Amperian tertutup; transisi dari integrasi elemen arus ke simetri lintasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prasyarat: mahir aturan tangan kanan dan empat geometri simetri (Griffiths, 2024).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ulas kembali Bab 11 sebelum membuka Buku 42.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat lurus panjang di Buku 41 membutuhkan integral trigonometri, sedangkan di Buku 42 cukup 2π s B = µ₀ I. Latihan: Gambarkan loop Amperian yang cocok untuk kabel koaksial.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teorema Stokes penuh di bab ini.</p>
  <h4>Keterkaitan</h4><p>Menutup tuntas Blueprint Buku 41.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan fluks permukaan Φ_B dengan sirkulasi garis ∮ B · dl.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>Griffiths, D. J. (2024). <em>Introduction to Electrodynamics</em> (ed. ke-5). Cambridge: Cambridge University Press. ISBN 978-1-009-39775-9. https://doi.org/10.1017/9781009397735.</li>
<li>Purcell, E. M., &amp; Morin, D. J. (2013). <em>Electricity and Magnetism</em> (ed. ke-3). Cambridge: Cambridge University Press. ISBN 978-1-107-01402-2.</li>
</ul>
