<h1>Mempercepat Waktu Kegagalan: ALT dan HALT</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas pengujian umur dipercepat (ALT) meliputi model Arrhenius, IPL, Coffin-Manson, Peck, constant-stress, step-stress, ukuran sampel dan confidence, HALT/HASS/HASA, burn-in, uji lingkungan, reliability growth, instrumentasi, dan failure analysis. Mekanisme fisika dasar dibahas pada Buku 05 dan RAM/availability pada Buku 07.</p>

<details>
<summary><h2>Bab 1: Fondasi Pengujian Umur Dipercepat (ALT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan uji ALT kuantitatif dari uji HALT kualitatif serta merumuskan strategi penghematan waktu pengujian.</p>
  <details>
  <summary><h3>A. Mengapa uji umur normal tidak ekonomis</h3></summary>
  <p><strong>Catatan:</strong> Produk berumur 10 tahun mustahil diuji pada beban nominal sebelum diluncurkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis mengapa uji umur normal tidak ekonomis menggunakan besaran Mengapa secara terukur.</p>
  <h4>Poin bahasan</h4><p>Produk berumur 10 tahun mustahil diuji pada beban nominal sebelum diluncurkan. (Nelson, 2004, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>t_uji jauh lebih kecil dari t_misi melalui faktor akselerasi AF = L_use / L_stress.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji mengapa uji umur normal tidak ekonomis: identifikasi kondisi kerja, ukur besaran umur, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Target umur 87.600 jam (10 tahun) dengan AF = 100 hanya butuh 876 jam (36,5 hari) pengujian. Hitung durasi jika AF = 50 (1.752 jam).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 21A: mekanisme tunggal dominan pada mengapa uji umur normal tidak ekonomis tanpa efek interaksi di luar data Nelson.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep umur dari &#x27;Bab 0&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Klasifikasi ALT kuantitatif versus HALT kualitatif&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Mengapa melampaui rentang eksperimen sehingga prediksi umur meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi ALT kuantitatif versus HALT kualitatif</h3></summary>
  <p><strong>Catatan:</strong> ALT memprediksi umur B10/MTTF lapangan, sedangkan HALT mencari titik lemah desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator klasifikasi alt kuantitatif versus halt kualitatif berdasarkan hubungan kuantitatif dan versus.</p>
  <h4>Poin bahasan</h4><p>ALT memprediksi umur B10/MTTF lapangan, sedangkan HALT mencari titik lemah desain. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>ALT mematuhi batas perubahan mekanisme; HALT sengaja melampaui spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Klasifikasi serta kuantitatif, jalankan kalkulasi versus, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika ALT menemukan 5 kegagalan pada 800 jam untuk estimasi B10, HALT cukup memakai 4-6 unit untuk menaikkan batas getaran dari 15 ke 30 Grms. Hitung persen kenaikan batas.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 21B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Mengapa uji umur normal tidak ekonomis&#x27; (Bab 1) menuju penerapan &#x27;C. Prinsip kompresi waktu versus kompresi stres&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Klasifikasi saat mensubstitusi nilai klasifikasi alt kuantitatif versus halt kualitatif ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip kompresi waktu versus kompresi stres</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pengujian lewat siklus kerja kontinu atau menaikkan amplitudo stresor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak prinsip kompresi waktu versus kompresi stres terhadap keandalan komponen lewat parameter Prinsip.</p>
  <h4>Poin bahasan</h4><p>Mempercepat pengujian lewat siklus kerja kontinu atau menaikkan amplitudo stresor. (Nelson, 2004, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Compression factor CF = duty_test / duty_field.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data kompresi lapangan, transformasikan ke skala rumus prinsip kompresi waktu versus kompresi stres, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Mesin bekerja 4 jam/hari di lapangan tetapi diuji 24 jam/hari menghasilkan CF = 6x. Hitung total CF jika digabung akselerasi termal 10x (60x).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 21C berhenti pada pemodelan prinsip kompresi waktu versus kompresi stres; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Klasifikasi ALT kuantitatif versus HALT kualitatif&#x27; dan memasok parameter Prinsip untuk &#x27;D. Kriteria kegagalan dan definisi censoring&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta kompresi generik tanpa menguji apakah kondisi kerja cocok dengan prinsip kompresi waktu versus kompresi stres.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria kegagalan dan definisi censoring</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kegagalan keras (berhenti total) dari kegagalan lunak serta data tersensor kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi kriteria kegagalan dan definisi censoring untuk mendukung keputusan desain berbasis kegagalan.</p>
  <h4>Poin bahasan</h4><p>Membedakan kegagalan keras (berhenti total) dari kegagalan lunak serta data tersensor kanan. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Right-censoring (tipe I berhenti di waktu T; tipe II berhenti di r gagal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Kriteria, hitung koreksi faktor definisi, dan dokumentasikan deviasi kriteria kegagalan dan definisi censoring bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 20 unit diuji 1.000 jam, 4 gagal dan 16 tersensor kanan sehingga fraksi gagal teramati = 20%. Hitung jika 6 unit gagal (30%).</p>
  <h4>Batas Cakupan</h4><p>Bab 1D membatasi bahasan pada kriteria kegagalan dan definisi censoring; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Prinsip kompresi waktu versus kompresi stres&#x27;, hasil kriteria kegagalan dan definisi censoring diteruskan langsung guna memodelkan &#x27;E. Kesesuaian mekanisme gagal dengan model Buku 05&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas definisi untuk semua paduan logam saat mengevaluasi kriteria kegagalan dan definisi censoring.</p>
  </details>
  <details>
  <summary><h3>E. Kesesuaian mekanisme gagal dengan model Buku 05</h3></summary>
  <p><strong>Catatan:</strong> Memastikan mode gagal saat uji akselerasi identik dengan kondisi lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman kesesuaian mekanisme gagal dengan model buku 05 memakai kriteria gagal sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Memastikan mode gagal saat uji akselerasi identik dengan kondisi lapangan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi fraktografi dan analisis kegagalan pasca uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Kesesuaian. 2) Masukkan ke persamaan pada Kesesuaian mekanisme gagal dengan model Buku 05. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Bila 4 dari 4 sampel gagal menunjukkan retak fatik di fillet yang sama, validitas mekanisme = 100%. Hitung jika 1 sampel meleleh akibat overheat (75%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 21E khusus fenomena Kesesuaian dan mekanisme; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Kriteria kegagalan dan definisi censoring&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;F. Perencanaan anggaran dan jadwal laboratorium ALT&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi kesesuaian mekanisme gagal dengan model buku 05 secara signifikan.</p>
  </details>
  <details>
  <summary><h3>F. Perencanaan anggaran dan jadwal laboratorium ALT</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan jumlah sampel, durasi chamber, dan biaya per jam uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis perencanaan anggaran dan jadwal laboratorium alt menggunakan besaran Perencanaan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menyeimbangkan jumlah sampel, durasi chamber, dan biaya per jam uji. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya total = n x biaya_unit + T_chamber x tarif_jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji perencanaan anggaran dan jadwal laboratorium alt: identifikasi kondisi kerja, ukur besaran anggaran, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Uji 10 unit (Rp2 juta/unit) selama 500 jam (Rp100 ribu/jam) menelan biaya Rp70 juta. Hitung total bila durasi dipangkas ke 300 jam (Rp50 juta).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 21F: mekanisme tunggal dominan pada perencanaan anggaran dan jadwal laboratorium alt tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep anggaran dari &#x27;E. Kesesuaian mekanisme gagal dengan model Buku 05&#x27; sekaligus menjadi masukan kritis bagi &#x27;Bab 2&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Perencanaan melampaui rentang eksperimen sehingga prediksi anggaran meleset jauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Model Akselerasi Arrhenius dan Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rencana uji suhu tinggi serta analisis ketidakpastian energi aktivasi E_a.</p>
  <details>
  <summary><h3>A. Persamaan faktor akselerasi Arrhenius</h3></summary>
  <p><strong>Catatan:</strong> Rasio umur pakai terhadap umur uji sebagai fungsi selisih kebalikan suhu Kelvin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis persamaan faktor akselerasi arrhenius menggunakan besaran Persamaan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Rasio umur pakai terhadap umur uji sebagai fungsi selisih kebalikan suhu Kelvin. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>AF = exp[(E_a/k_B)(1/T_use - 1/T_stress)]; k_B = 8,617x10^-5 eV/K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji persamaan faktor akselerasi arrhenius: identifikasi kondisi kerja, ukur besaran faktor, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Untuk E_a = 0,8 eV, T_use = 313 K (40 C), T_stress = 383 K (110 C), AF = exp(9.284 x 0,000584) = 226x. Hitung AF bila T_stress = 363 K (90 C).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 22A: mekanisme tunggal dominan pada persamaan faktor akselerasi arrhenius tanpa efek interaksi di luar data Nelson.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep faktor dari &#x27;Bab 1&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Pemilihan level suhu uji multi-tingkat&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Persamaan melampaui rentang eksperimen sehingga prediksi faktor meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan level suhu uji multi-tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan minimal 3 level suhu agar kelurusan plot Arrhenius dapat diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator pemilihan level suhu uji multi-tingkat berdasarkan hubungan level dan suhu.</p>
  <h4>Poin bahasan</h4><p>Menggunakan minimal 3 level suhu agar kelurusan plot Arrhenius dapat diuji. (Nelson, 2004, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Level terendah memberi ketepatan ekstrapolasi; level tertinggi mempercepat gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Pemilihan serta level, jalankan kalkulasi suhu, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tiga level suhu 85 C, 105 C, dan 125 C dengan T_g material = 140 C menyisakan margin 15 C di bawah T_g. Hitung jarak aman pada 120 C.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 22B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika level.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Persamaan faktor akselerasi Arrhenius&#x27; (Bab 2) menuju penerapan &#x27;C. Aturan praktis kenaikan suhu 10 C&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Pemilihan saat mensubstitusi nilai pemilihan level suhu uji multi-tingkat ke rumus Nelson.</p>
  </details>
  <details>
  <summary><h3>C. Aturan praktis kenaikan suhu 10 C</h3></summary>
  <p><strong>Catatan:</strong> Aproksimasi cepat pelipatan laju degradasi kimia setiap kenaikan 10 C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak aturan praktis kenaikan suhu 10 c terhadap keandalan komponen lewat parameter Aturan.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi cepat pelipatan laju degradasi kimia setiap kenaikan 10 C. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>AF_approx = 2^(Delta T / 10) untuk E_a mendekati 0,7 eV di sekitar suhu ruang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data praktis lapangan, transformasikan ke skala rumus aturan praktis kenaikan suhu 10 c, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Kenaikan dari 40 C ke 80 C (Delta T = 40 C) memberi AF sekitar 2^4 = 16x. Hitung untuk Delta T = 30 C (8x).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 22C berhenti pada pemodelan aturan praktis kenaikan suhu 10 c; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Pemilihan level suhu uji multi-tingkat&#x27; dan memasok parameter Aturan untuk &#x27;D. Sensitivitas prediksi umur terhadap galat E_a&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta praktis generik tanpa menguji apakah kondisi kerja cocok dengan aturan praktis kenaikan suhu 10 c.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas prediksi umur terhadap galat E_a</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan kecil 0,1 eV pada E_a dapat menggandakan atau memotong dua proyeksi umur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi sensitivitas prediksi umur terhadap galat e_a untuk mendukung keputusan desain berbasis prediksi.</p>
  <h4>Poin bahasan</h4><p>Kesalahan kecil 0,1 eV pada E_a dapat menggandakan atau memotong dua proyeksi umur. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>d(ln AF)/dE_a = (1/k_B)(1/T_use - 1/T_stress).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Sensitivitas, hitung koreksi faktor umur, dan dokumentasikan deviasi sensitivitas prediksi umur terhadap galat e_a bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pada T_use = 300 K dan T_stress = 373 K, selisih E_a sebesar 0,1 eV mengubah AF sebesar exp(0,1 x 7,57) = 2,13x. Hitung untuk selisih 0,05 eV.</p>
  <h4>Batas Cakupan</h4><p>Bab 2D membatasi bahasan pada sensitivitas prediksi umur terhadap galat e_a; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Aturan praktis kenaikan suhu 10 C&#x27;, hasil sensitivitas prediksi umur terhadap galat e_a diteruskan langsung guna memodelkan &#x27;E. Uji thermal aging pada elastomer dan pelumas&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas umur untuk semua paduan logam saat mengevaluasi sensitivitas prediksi umur terhadap galat e_a.</p>
  </details>
  <details>
  <summary><h3>E. Uji thermal aging pada elastomer dan pelumas</h3></summary>
  <p><strong>Catatan:</strong> Aplikasi khusus Arrhenius untuk pengerasan seal karet dan oksidasi oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman uji thermal aging pada elastomer dan pelumas memakai kriteria pada sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Aplikasi khusus Arrhenius untuk pengerasan seal karet dan oksidasi oli. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria gagal: penurunan elongasi &gt;= 50% atau kenaikan viskositas &gt;= 20%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input thermal. 2) Masukkan ke persamaan pada Uji thermal aging pada elastomer dan pelumas. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Seal berumur 2.000 jam di 120 C dengan E_a = 0,85 eV; pada 60 C proyeksi umur naik drastis menjadi lebih dari 100.000 jam. Hitung selisih 1/333 - 1/393.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 22E khusus fenomena thermal dan aging; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Sensitivitas prediksi umur terhadap galat E_a&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 3&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi uji thermal aging pada elastomer dan pelumas secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Model Inverse Power Law (IPL) dan Multi-Stresor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan akselerasi beban mekanik, tegangan listrik, getaran, serta kombinasi suhu-kelembapan.</p>
  <details>
  <summary><h3>A. Inverse Power Law untuk beban dan tegangan listrik</h3></summary>
  <p><strong>Catatan:</strong> Hubungan pangkat negatif antara umur komponen dan intensitas stres non-termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis inverse power law untuk beban dan tegangan listrik menggunakan besaran Inverse secara terukur.</p>
  <h4>Poin bahasan</h4><p>Hubungan pangkat negatif antara umur komponen dan intensitas stres non-termal. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>AF = (S_stress / S_use)^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji inverse power law untuk beban dan tegangan listrik: identifikasi kondisi kerja, ukur besaran Power, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Kapasitor diuji pada 1,5x tegangan kerja dengan eksponen n = 5 menghasilkan AF = 1,5^5 = 7,59x. Hitung AF pada 1,8x.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 23A: mekanisme tunggal dominan pada inverse power law untuk beban dan tegangan listrik tanpa efek interaksi di luar data Nelson.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep Power dari &#x27;Bab 2&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Model Coffin-Manson untuk siklus suhu dipercepat&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Inverse melampaui rentang eksperimen sehingga prediksi Power meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Model Coffin-Manson untuk siklus suhu dipercepat</h3></summary>
  <p><strong>Catatan:</strong> Mengakselerasi fatik termal solder dan sambungan mekanik lewat Delta T besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator model coffin-manson untuk siklus suhu dipercepat berdasarkan hubungan Coffin dan Manson.</p>
  <h4>Poin bahasan</h4><p>Mengakselerasi fatik termal solder dan sambungan mekanik lewat Delta T besar. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>AF = (Delta T_stress / Delta T_use)^m; m umumnya 1,9 hingga 2,5 untuk solder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Model serta Coffin, jalankan kalkulasi Manson, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Uji Delta T = 100 C terhadap lapangan Delta T = 40 C dengan m = 2 menghasilkan AF = 2,5^2 = 6,25x. Hitung jika m = 2,3.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 23B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika Coffin.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Inverse Power Law untuk beban dan tegangan listrik&#x27; (Bab 3) menuju penerapan &#x27;C. Model Peck untuk kombinasi suhu dan kelembapan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Model saat mensubstitusi nilai model coffin-manson untuk siklus suhu dipercepat ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Model Peck untuk kombinasi suhu dan kelembapan</h3></summary>
  <p><strong>Catatan:</strong> Menguji korosi dan delaminasi PCB/kemasan dengan chamber THB atau HAST.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak model peck untuk kombinasi suhu dan kelembapan terhadap keandalan komponen lewat parameter Model.</p>
  <h4>Poin bahasan</h4><p>Menguji korosi dan delaminasi PCB/kemasan dengan chamber THB atau HAST. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>AF = (RH_stress / RH_use)^n exp[(E_a/k_B)(1/T_use - 1/T_stress)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data Peck lapangan, transformasikan ke skala rumus model peck untuk kombinasi suhu dan kelembapan, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Kondisi 85 C / 85% RH vs 30 C / 60% RH dengan n = 2,66 dan E_a = 0,79 eV memberi rasio RH = 2,53x kali rasio suhu. Hitung rasio (85/60)^2,66.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 23C berhenti pada pemodelan model peck untuk kombinasi suhu dan kelembapan; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Model Coffin-Manson untuk siklus suhu dipercepat&#x27; dan memasok parameter Model untuk &#x27;D. Akselerasi getaran acak (PSD dan Grms)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta Peck generik tanpa menguji apakah kondisi kerja cocok dengan model peck untuk kombinasi suhu dan kelembapan.</p>
  </details>
  <details>
  <summary><h3>D. Akselerasi getaran acak (PSD dan Grms)</h3></summary>
  <p><strong>Catatan:</strong> Memadatkan umur getaran jalan raya berjam-jam menjadi beberapa jam uji shaker.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi akselerasi getaran acak (psd dan grms) untuk mendukung keputusan desain berbasis getaran.</p>
  <h4>Poin bahasan</h4><p>Memadatkan umur getaran jalan raya berjam-jam menjadi beberapa jam uji shaker. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>AF = (Grms_stress / Grms_use)^b; b = 4 sampai 8 tergantung kurva S-N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Akselerasi, hitung koreksi faktor acak, dan dokumentasikan deviasi akselerasi getaran acak (psd dan grms) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan b = 6, menaikkan Grms dari 1,0 ke 2,0 Grms mempercepat kerusakan 2^6 = 64x. Hitung AF bila Grms_stress = 1,5 Grms.</p>
  <h4>Batas Cakupan</h4><p>Bab 3D membatasi bahasan pada akselerasi getaran acak (psd dan grms); uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Model Peck untuk kombinasi suhu dan kelembapan&#x27;, hasil akselerasi getaran acak (psd dan grms) diteruskan langsung guna memodelkan &#x27;E. Uji interaksi dua stresor dalam rancangan faktorial&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas acak untuk semua paduan logam saat mengevaluasi akselerasi getaran acak (psd dan grms).</p>
  </details>
  <details>
  <summary><h3>E. Uji interaksi dua stresor dalam rancangan faktorial</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi apakah efek suhu dan getaran bersifat aditif atau sinergis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman uji interaksi dua stresor dalam rancangan faktorial memakai kriteria dalam sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi apakah efek suhu dan getaran bersifat aditif atau sinergis. (Nelson, 2004, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Desain faktorial 2x2 menguji empat sudut kombinasi (rendah-rendah sampai tinggi-tinggi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input interaksi. 2) Masukkan ke persamaan pada Uji interaksi dua stresor dalam rancangan faktorial. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika masing-masing stresor memberi AF = 5x tetapi gabungannya memberi AF = 40x (bukan 25x), rasio sinergi = 1,6x. Hitung bila gabungan 35x.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 23E khusus fenomena interaksi dan stresor; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Akselerasi getaran acak (PSD dan Grms)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 4&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi uji interaksi dua stresor dalam rancangan faktorial secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Constant-Stress ALT dan Analisis Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pelaksanaan uji beban konstan dan estimasi parameter umur dari data tersensor.</p>
  <details>
  <summary><h3>A. Rancangan matriks uji constant-stress</h3></summary>
  <p><strong>Catatan:</strong> Membagi jumlah unit tidak merata: lebih banyak di level stres rendah untuk presisi ekstrapolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis rancangan matriks uji constant-stress menggunakan besaran Rancangan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Membagi jumlah unit tidak merata: lebih banyak di level stres rendah untuk presisi ekstrapolasi. (Nelson, 2004, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi optimal sering 50% rendah, 30% sedang, 20% tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji rancangan matriks uji constant-stress: identifikasi kondisi kerja, ukur besaran matriks, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 30 unit uji, alokasi 15 di stres rendah, 9 di sedang, dan 6 di tinggi menekan variansi ekstrapolasi. Hitung alokasi untuk 40 unit.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 24A: mekanisme tunggal dominan pada rancangan matriks uji constant-stress tanpa efek interaksi di luar data Nelson.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep matriks dari &#x27;Bab 3&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Probabilitas plotting Weibull dan Lognormal&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Rancangan melampaui rentang eksperimen sehingga prediksi matriks meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Probabilitas plotting Weibull dan Lognormal</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah garis sebaran tiap level stres sejajar (asumsi beta konstan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator probabilitas plotting weibull dan lognormal berdasarkan hubungan plotting dan Weibull.</p>
  <h4>Poin bahasan</h4><p>Memeriksa apakah garis sebaran tiap level stres sejajar (asumsi beta konstan). (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Garis sejajar menandakan mekanisme kegagalan seragam antar level suhu/beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Probabilitas serta plotting, jalankan kalkulasi Weibull, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Level 85 C memberi beta = 2,1 dan 105 C memberi beta = 2,2 (beda hanya 4,8%, masih konsisten). Hitung beda jika level 125 C memberi beta = 4,5.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 24B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika plotting.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Rancangan matriks uji constant-stress&#x27; (Bab 4) menuju penerapan &#x27;C. Maximum Likelihood Estimation (MLE) untuk ALT&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Probabilitas saat mensubstitusi nilai probabilitas plotting weibull dan lognormal ke rumus Elsayed.</p>
  </details>
  <details>
  <summary><h3>C. Maximum Likelihood Estimation (MLE) untuk ALT</h3></summary>
  <p><strong>Catatan:</strong> Estimasi parameter skala eta dan eksponen model akselerasi secara simultan dari data censored.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak maximum likelihood estimation (mle) untuk alt terhadap keandalan komponen lewat parameter Maximum.</p>
  <h4>Poin bahasan</h4><p>Estimasi parameter skala eta dan eksponen model akselerasi secara simultan dari data censored. (Nelson, 2004, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Memaksimalkan fungsi log-likelihood untuk data gagal dan tersensor kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data Likelihood lapangan, transformasikan ke skala rumus maximum likelihood estimation (mle) untuk alt, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Estimasi MLE dari 18 sampel (10 gagal, 8 sensor) menghasilkan eta_use = 42.000 jam pada beta = 2,0. Hitung B10 = eta (-ln 0,9)^(1/2) = 13.640 jam.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 24C berhenti pada pemodelan maximum likelihood estimation (mle) untuk alt; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Probabilitas plotting Weibull dan Lognormal&#x27; dan memasok parameter Maximum untuk &#x27;D. Uji kebaikan suai (goodness-of-fit) model akselerasi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta Likelihood generik tanpa menguji apakah kondisi kerja cocok dengan maximum likelihood estimation (mle) untuk alt.</p>
  </details>
  <details>
  <summary><h3>D. Uji kebaikan suai (goodness-of-fit) model akselerasi</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kelengkungan atau penyimpangan residual sebelum ekstrapolasi resmi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi uji kebaikan suai (goodness-of-fit) model akselerasi untuk mendukung keputusan desain berbasis suai.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi kelengkungan atau penyimpangan residual sebelum ekstrapolasi resmi. (Nelson, 2004, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Plot residual terstandarisasi tidak boleh membentuk pola busur sistematis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal kebaikan, hitung koreksi faktor goodness, dan dokumentasikan deviasi uji kebaikan suai (goodness-of-fit) model akselerasi bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 12 dari 12 residual jatuh dalam rentang plus-minus 2 simpangan baku, asumsi model linear diterima. Hitung persentase bila 1 titik di luar batas.</p>
  <h4>Batas Cakupan</h4><p>Bab 4D membatasi bahasan pada uji kebaikan suai (goodness-of-fit) model akselerasi; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Maximum Likelihood Estimation (MLE) untuk ALT&#x27;, hasil uji kebaikan suai (goodness-of-fit) model akselerasi diteruskan langsung guna memodelkan &#x27;E. Interval kepercayaan hasil ekstrapolasi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas goodness untuk semua paduan logam saat mengevaluasi uji kebaikan suai (goodness-of-fit) model akselerasi.</p>
  </details>
  <details>
  <summary><h3>E. Interval kepercayaan hasil ekstrapolasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan batas bawah kepercayaan satu sisi (LCB) untuk keputusan rilis produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman interval kepercayaan hasil ekstrapolasi memakai kriteria hasil sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menyajikan batas bawah kepercayaan satu sisi (LCB) untuk keputusan rilis produk. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Semakin jauh ekstrapolasi dari stres uji ke stres pakai, semakin lebar pita CI.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Interval. 2) Masukkan ke persamaan pada Interval kepercayaan hasil ekstrapolasi. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Estimasi titik B10 = 15.000 jam tetapi LCB 90% = 9.200 jam karena sampel kecil (n = 15). Hitung rasio ketidakpastian LCB/titik (61,3%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 24E khusus fenomena Interval dan kepercayaan; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Uji kebaikan suai (goodness-of-fit) model akselerasi&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 5&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi interval kepercayaan hasil ekstrapolasi secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Step-Stress dan Progressive-Stress ALT</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengujian bertahap naik untuk memicu kegagalan lebih cepat dengan unit lebih sedikit.</p>
  <details>
  <summary><h3>A. Profil tangga step-stress ALT</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan level stres setiap interval waktu tetap Delta t hingga unit gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis profil tangga step-stress alt menggunakan besaran Profil secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menaikkan level stres setiap interval waktu tetap Delta t hingga unit gagal. (Nelson, 2004, Ch. 10)</p>
  <h4>Definisi &amp; notasi</h4><p>Sederhana dilaksanakan saat waktu lab terbatas dan parameter awal belum pasti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji profil tangga step-stress alt: identifikasi kondisi kerja, ukur besaran tangga, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tiga tahap masing-masing 200 jam pada 80 C, 100 C, dan 120 C total 600 jam per unit. Hitung total jam jika 4 tahap @ 150 jam.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 25A: mekanisme tunggal dominan pada profil tangga step-stress alt tanpa efek interaksi di luar data Nelson.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep tangga dari &#x27;Bab 4&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Model akumulasi kerusakan kumulatif (CEM)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Profil melampaui rentang eksperimen sehingga prediksi tangga meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Model akumulasi kerusakan kumulatif (CEM)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu ekivalen saat unit berpindah dari level stres S_1 ke S_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator model akumulasi kerusakan kumulatif (cem) berdasarkan hubungan akumulasi dan kerusakan.</p>
  <h4>Poin bahasan</h4><p>Menghitung waktu ekivalen saat unit berpindah dari level stres S_1 ke S_2. (Nelson, 2004, Ch. 10)</p>
  <h4>Definisi &amp; notasi</h4><p>t_ekiv = t_1 x (L_2 / L_1) = t_1 / AF_12.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Model serta akumulasi, jalankan kalkulasi kerusakan, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Unit telah bertahan 200 jam di 80 C; saat naik ke 100 C dengan AF = 4, waktu ekivalen awal di 100 C = 200/4 = 50 jam. Hitung jika AF = 5.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 25B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika akumulasi.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Profil tangga step-stress ALT&#x27; (Bab 5) menuju penerapan &#x27;C. Progressive-stress (ramp-stress) ALT&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Model saat mensubstitusi nilai model akumulasi kerusakan kumulatif (cem) ke rumus Nelson.</p>
  </details>
  <details>
  <summary><h3>C. Progressive-stress (ramp-stress) ALT</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan stres secara kontinu dengan laju tetap dS/dt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak progressive-stress (ramp-stress) alt terhadap keandalan komponen lewat parameter Progressive.</p>
  <h4>Poin bahasan</h4><p>Menaikkan stres secara kontinu dengan laju tetap dS/dt. (Nelson, 2004, Ch. 10)</p>
  <h4>Definisi &amp; notasi</h4><p>Berguna untuk uji kekuatan dielektrik atau beban tarik monotonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data stress lapangan, transformasikan ke skala rumus progressive-stress (ramp-stress) alt, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tegangan dinaikkan linear 10 V/menit dari 100 V; kegagalan terjadi di menit ke-40 pada 500 V. Hitung laju kenaikan bila gagal 500 V dicapai di 25 menit.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 25C berhenti pada pemodelan progressive-stress (ramp-stress) alt; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Model akumulasi kerusakan kumulatif (CEM)&#x27; dan memasok parameter Progressive untuk &#x27;D. Perbandingan presisi step-stress vs constant-stress&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta stress generik tanpa menguji apakah kondisi kerja cocok dengan progressive-stress (ramp-stress) alt.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan presisi step-stress vs constant-stress</h3></summary>
  <p><strong>Catatan:</strong> Step-stress menghemat waktu tetapi memiliki ketidakpastian model transisi lebih tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi perbandingan presisi step-stress vs constant-stress untuk mendukung keputusan desain berbasis presisi.</p>
  <h4>Poin bahasan</h4><p>Step-stress menghemat waktu tetapi memiliki ketidakpastian model transisi lebih tinggi. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan step-stress untuk skrining cepat dan constant-stress untuk sertifikasi akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Perbandingan, hitung koreksi faktor step, dan dokumentasikan deviasi perbandingan presisi step-stress vs constant-stress bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Step-stress selesai 45% lebih cepat (550 jam vs 1.000 jam) namun pita CI 20% lebih lebar. Hitung selisih durasi uji tersebut.</p>
  <h4>Batas Cakupan</h4><p>Bab 5D membatasi bahasan pada perbandingan presisi step-stress vs constant-stress; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Progressive-stress (ramp-stress) ALT&#x27;, hasil perbandingan presisi step-stress vs constant-stress diteruskan langsung guna memodelkan &#x27;E. Analisis kesalahan akibat terlalu cepat menaikkan tangga&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas step untuk semua paduan logam saat mengevaluasi perbandingan presisi step-stress vs constant-stress.</p>
  </details>
  <details>
  <summary><h3>E. Analisis kesalahan akibat terlalu cepat menaikkan tangga</h3></summary>
  <p><strong>Catatan:</strong> Kenaikan terlalu ekstrem memicu gagal overstress seketika pada tahap akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman analisis kesalahan akibat terlalu cepat menaikkan tangga memakai kriteria akibat sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Kenaikan terlalu ekstrem memicu gagal overstress seketika pada tahap akhir. (Nelson, 2004, Ch. 10)</p>
  <h4>Definisi &amp; notasi</h4><p>Batasi langkah kenaikan maksimal 15-20% atau 10-20 C per tangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Analisis. 2) Masukkan ke persamaan pada Analisis kesalahan akibat terlalu cepat menaikkan tangga. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tangga suhu 60 ke 110 C sekaligus memicu gagal retak kejut termal, bukan penuaan kimia. Bagi menjadi 3 tangga setara (~16,7 C per langkah).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 25E khusus fenomena Analisis dan kesalahan; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Perbandingan presisi step-stress vs constant-stress&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 6&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi analisis kesalahan akibat terlalu cepat menaikkan tangga secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ukuran Sampel dan Tingkat Kepercayaan (Confidence)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan metode kuantitatif menentukan berapa unit harus diuji agar klaim keandalan sah secara statistik.</p>
  <details>
  <summary><h3>A. Uji demonstrasi nol kegagalan (zero-failure testing)</h3></summary>
  <p><strong>Catatan:</strong> Rumus binomial untuk membuktikan keandalan R dengan kepercayaan C saat r = 0 gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis uji demonstrasi nol kegagalan (zero-failure testing) menggunakan besaran demonstrasi secara terukur.</p>
  <h4>Poin bahasan</h4><p>Rumus binomial untuk membuktikan keandalan R dengan kepercayaan C saat r = 0 gagal. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>n = ln(1 - C) / ln(R).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji uji demonstrasi nol kegagalan (zero-failure testing): identifikasi kondisi kerja, ukur besaran kegagalan, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Untuk membuktikan R = 90% pada kepercayaan C = 90% tanpa kegagalan, n = ln(0,1)/ln(0,9) = 21,85 -&gt; minimal 22 unit. Hitung n untuk R = 95%, C = 90% (45 unit).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 26A: mekanisme tunggal dominan pada uji demonstrasi nol kegagalan (zero-failure testing) tanpa efek interaksi di luar data Elsayed.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep kegagalan dari &#x27;Bab 5&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Demonstrasi uji dengan kegagalan diizinkan (c = 1, 2)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva demonstrasi melampaui rentang eksperimen sehingga prediksi kegagalan meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Demonstrasi uji dengan kegagalan diizinkan (c = 1, 2)</h3></summary>
  <p><strong>Catatan:</strong> Memungkinkan sampel tertentu gagal namun menuntut ukuran sampel lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator demonstrasi uji dengan kegagalan diizinkan (c = 1, 2) berdasarkan hubungan dengan dan kegagalan.</p>
  <h4>Poin bahasan</h4><p>Memungkinkan sampel tertentu gagal namun menuntut ukuran sampel lebih besar. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>P(X kurang dari atau sama dengan c) = sum C(n,k) (1-R)^k R^(n-k) kurang dari atau sama dengan 1 - C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Demonstrasi serta dengan, jalankan kalkulasi kegagalan, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Untuk R = 90%, C = 90% dengan 1 kegagalan diizinkan (c = 1), dibutuhkan minimal 38 unit (naik dari 22 unit saat c = 0). Hitung tambahan unit (+16 unit).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 26B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika dengan.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Uji demonstrasi nol kegagalan (zero-failure testing)&#x27; (Bab 6) menuju penerapan &#x27;C. Pertukaran ukuran sampel versus durasi uji (Weibull)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Demonstrasi saat mensubstitusi nilai demonstrasi uji dengan kegagalan diizinkan (c = 1, 2) ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Pertukaran ukuran sampel versus durasi uji (Weibull)</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan waktu uji di atas umur misi mengurangi jumlah unit sampel melalui beta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak pertukaran ukuran sampel versus durasi uji (weibull) terhadap keandalan komponen lewat parameter Pertukaran.</p>
  <h4>Poin bahasan</h4><p>Menaikkan waktu uji di atas umur misi mengurangi jumlah unit sampel melalui beta. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>n_baru = n_0 x (t_misi / t_uji)^beta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data ukuran lapangan, transformasikan ke skala rumus pertukaran ukuran sampel versus durasi uji (weibull), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika beta = 2 dan waktu uji digandakan (t_uji / t_misi = 2), ukuran sampel turun menjadi 1/4-nya (misal dari 22 menjadi 6 unit). Hitung bila t_uji = 1,5x t_misi.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 26C berhenti pada pemodelan pertukaran ukuran sampel versus durasi uji (weibull); eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Demonstrasi uji dengan kegagalan diizinkan (c = 1, 2)&#x27; dan memasok parameter Pertukaran untuk &#x27;D. Distribusi chi-square untuk uji MTTF eksponensial&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta ukuran generik tanpa menguji apakah kondisi kerja cocok dengan pertukaran ukuran sampel versus durasi uji (weibull).</p>
  </details>
  <details>
  <summary><h3>D. Distribusi chi-square untuk uji MTTF eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas bawah MTTF saat laju gagal konstan dan r kegagalan terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi distribusi chi-square untuk uji mttf eksponensial untuk mendukung keputusan desain berbasis square.</p>
  <h4>Poin bahasan</h4><p>Menghitung batas bawah MTTF saat laju gagal konstan dan r kegagalan terjadi. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>MTTF_L = 2 T_total / chi^2_(1-C, 2r+2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Distribusi, hitung koreksi faktor untuk, dan dokumentasikan deviasi distribusi chi-square untuk uji mttf eksponensial bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan T_total = 20.000 jam-unit, r = 1 gagal, C = 90% (chi^2_0,90,4 = 7,78), MTTF_L = 40.000 / 7,78 = 5.141 jam. Hitung jika r = 0 (chi^2 = 4,61).</p>
  <h4>Batas Cakupan</h4><p>Bab 6D membatasi bahasan pada distribusi chi-square untuk uji mttf eksponensial; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Pertukaran ukuran sampel versus durasi uji (Weibull)&#x27;, hasil distribusi chi-square untuk uji mttf eksponensial diteruskan langsung guna memodelkan &#x27;E. Analisis risiko produsen (alpha) dan konsumen (beta)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas untuk untuk semua paduan logam saat mengevaluasi distribusi chi-square untuk uji mttf eksponensial.</p>
  </details>
  <details>
  <summary><h3>E. Analisis risiko produsen (alpha) dan konsumen (beta)</h3></summary>
  <p><strong>Catatan:</strong> Merancang kurva karakteristik operasi (OC curve) uji penerimaan keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman analisis risiko produsen (alpha) dan konsumen (beta) memakai kriteria produsen sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Merancang kurva karakteristik operasi (OC curve) uji penerimaan keandalan. (Smith, 2021, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Alpha: menolak batch baik; Beta: meloloskan batch buruk.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Analisis. 2) Masukkan ke persamaan pada Analisis risiko produsen (alpha) dan konsumen (beta). 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Target umum alpha = 5% dan beta = 10% untuk uji kualifikasi pemasok. Hitung peluang menerima batch buruk bila beta = 0,10 (10%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 26E khusus fenomena Analisis dan risiko; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Distribusi chi-square untuk uji MTTF eksponensial&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 7&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi analisis risiko produsen (alpha) dan konsumen (beta) secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: HALT: Highly Accelerated Life Testing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur penemuan cacat desain lewat stres bertahap hingga batas destruksi.</p>
  <details>
  <summary><h3>A. Filosofi robustness dan perluasan margin operasi</h3></summary>
  <p><strong>Catatan:</strong> HALT bertujuan memperlebar jarak antara spesifikasi kerja dan batas kerusakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis filosofi robustness dan perluasan margin operasi menggunakan besaran Filosofi secara terukur.</p>
  <h4>Poin bahasan</h4><p>HALT bertujuan memperlebar jarak antara spesifikasi kerja dan batas kerusakan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Fokus pada penemuan akar masalah desain, bukan menghitung angka MTBF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji filosofi robustness dan perluasan margin operasi: identifikasi kondisi kerja, ukur besaran robustness, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Produk dengan spek 40 C awalnya gagal di 65 C (margin 25 C); setelah perbaikan desain naik ke 95 C (margin 55 C, +120%). Hitung rasio margin baru.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 27A: mekanisme tunggal dominan pada filosofi robustness dan perluasan margin operasi tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep robustness dari &#x27;Bab 6&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Lima tahapan stres utama dalam HALT&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Filosofi melampaui rentang eksperimen sehingga prediksi robustness meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Lima tahapan stres utama dalam HALT</h3></summary>
  <p><strong>Catatan:</strong> Dingin, panas, ramp suhu cepat, getaran 6-DOF, dan kombinasi suhu-getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator lima tahapan stres utama dalam halt berdasarkan hubungan tahapan dan stres.</p>
  <h4>Poin bahasan</h4><p>Dingin, panas, ramp suhu cepat, getaran 6-DOF, dan kombinasi suhu-getaran. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Laju ramp termal HALT tipikal 40-70 C/menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Lima serta tahapan, jalankan kalkulasi stres, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Siklus -40 C ke +120 C dengan ramp 50 C/menit menempuh waktu transisi 3,2 menit. Hitung waktu jika ramp turun ke 40 C/menit (4 menit).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 27B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika tahapan.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Filosofi robustness dan perluasan margin operasi&#x27; (Bab 7) menuju penerapan &#x27;C. Penentuan Lower/Upper Operating Limit dan Destruct Limit&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Lima saat mensubstitusi nilai lima tahapan stres utama dalam halt ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan Lower/Upper Operating Limit dan Destruct Limit</h3></summary>
  <p><strong>Catatan:</strong> Mencatat ambang di mana produk berhenti bekerja sementara (OL) dan rusak permanen (DL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak penentuan lower/upper operating limit dan destruct limit terhadap keandalan komponen lewat parameter Penentuan.</p>
  <h4>Poin bahasan</h4><p>Mencatat ambang di mana produk berhenti bekerja sementara (OL) dan rusak permanen (DL). (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu lakukan uji fungsional penuh di setiap anak tangga stres.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data Lower lapangan, transformasikan ke skala rumus penentuan lower/upper operating limit dan destruct limit, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Sampel menunjukkan UOL = 105 C dan UDL = 135 C; selisih pemulihan adalah 30 C. Hitung margin dari batas spek 70 C ke UOL (35 C).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 27C berhenti pada pemodelan penentuan lower/upper operating limit dan destruct limit; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Lima tahapan stres utama dalam HALT&#x27; dan memasok parameter Penentuan untuk &#x27;D. Perbaikan desain cepat (find-fix-verify)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta Lower generik tanpa menguji apakah kondisi kerja cocok dengan penentuan lower/upper operating limit dan destruct limit.</p>
  </details>
  <details>
  <summary><h3>D. Perbaikan desain cepat (find-fix-verify)</h3></summary>
  <p><strong>Catatan:</strong> Setiap kegagalan dianalisis dan diperbaiki agar margin terus bergeser naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi perbaikan desain cepat (find-fix-verify) untuk mendukung keputusan desain berbasis desain.</p>
  <h4>Poin bahasan</h4><p>Setiap kegagalan dianalisis dan diperbaiki agar margin terus bergeser naik. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak berhenti di cacat pertama; lanjutkan hingga keterbatasan teknologi dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Perbaikan, hitung koreksi faktor cepat, dan dokumentasikan deviasi perbaikan desain cepat (find-fix-verify) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tiga putaran perbaikan menaikkan batas getaran dari 12 Grms ke 18, lalu 28, dan akhirnya 42 Grms (+250%). Hitung kenaikan total dalam Grms.</p>
  <h4>Batas Cakupan</h4><p>Bab 7D membatasi bahasan pada perbaikan desain cepat (find-fix-verify); uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Penentuan Lower/Upper Operating Limit dan Destruct Limit&#x27;, hasil perbaikan desain cepat (find-fix-verify) diteruskan langsung guna memodelkan &#x27;E. Dokumentasi laporan HALT untuk rilis produksi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas cepat untuk semua paduan logam saat mengevaluasi perbaikan desain cepat (find-fix-verify).</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi laporan HALT untuk rilis produksi</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan peta margin akhir sebagai acuan penetapan batas uji HASS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman dokumentasi laporan halt untuk rilis produksi memakai kriteria HALT sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menyimpan peta margin akhir sebagai acuan penetapan batas uji HASS. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Minimal 4-6 unit prototipe produksi diuji dengan rekaman foto kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Dokumentasi. 2) Masukkan ke persamaan pada Dokumentasi laporan HALT untuk rilis produksi. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 5 temuan HALT, 4 ditutup dengan perubahan desain permanen (80%). Hitung jumlah temuan yang wajib ditinjau ulang sebelum rilis.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 27E khusus fenomena Dokumentasi dan laporan; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Perbaikan desain cepat (find-fix-verify)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 8&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi dokumentasi laporan halt untuk rilis produksi secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: HASS dan HASA untuk Skrining Produksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan penerapan profil stres turunan HALT pada lini produksi massal guna menangkap cacat manufaktur.</p>
  <details>
  <summary><h3>A. Menurunkan batas HASS dari hasil HALT</h3></summary>
  <p><strong>Catatan:</strong> Batas skrining ditempatkan di atas spek normal tetapi di bawah batas operasi HALT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis menurunkan batas hass dari hasil halt menggunakan besaran Menurunkan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Batas skrining ditempatkan di atas spek normal tetapi di bawah batas operasi HALT. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan umum: 80% jarak spek menuju OL untuk suhu, dan 50% menuju DL untuk getaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji menurunkan batas hass dari hasil halt: identifikasi kondisi kerja, ukur besaran batas, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika spek 50 C dan UOL HALT 100 C, batas HASS atas = 50 + 0,8(50) = 90 C. Hitung batas bila UOL = 90 C (82 C).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 28A: mekanisme tunggal dominan pada menurunkan batas hass dari hasil halt tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep batas dari &#x27;Bab 7&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Proof-of-Screen (POS) untuk mencegah kelelahan berlebih&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Menurunkan melampaui rentang eksperimen sehingga prediksi batas meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Proof-of-Screen (POS) untuk mencegah kelelahan berlebih</h3></summary>
  <p><strong>Catatan:</strong> Memastikan HASS tidak menghabiskan umur pakai produk baik sebelum dikirim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator proof-of-screen (pos) untuk mencegah kelelahan berlebih berdasarkan hubungan Screen dan untuk.</p>
  <h4>Poin bahasan</h4><p>Memastikan HASS tidak menghabiskan umur pakai produk baik sebelum dikirim. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Jalankan 10-20 siklus HASS pada sampel lalu cek sisa margin di HALT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Proof serta Screen, jalankan kalkulasi untuk, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika sampel masih lulus 15 siklus HASS tanpa gagal (target produksi 1 siklus), konsumsi umur diperkirakan di bawah 6,7%. Hitung konsumsi untuk 20 siklus lulus (5%).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 28B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika Screen.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Menurunkan batas HASS dari hasil HALT&#x27; (Bab 8) menuju penerapan &#x27;C. Transisi dari HASS 100% ke HASA sampling&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Proof saat mensubstitusi nilai proof-of-screen (pos) untuk mencegah kelelahan berlebih ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Transisi dari HASS 100% ke HASA sampling</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi cakupan skrining dari seluruh unit menjadi sampel statistik saat proses stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak transisi dari hass 100% ke hasa sampling terhadap keandalan komponen lewat parameter Transisi.</p>
  <h4>Poin bahasan</h4><p>Mengurangi cakupan skrining dari seluruh unit menjadi sampel statistik saat proses stabil. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>HASA (Highly Accelerated Stress Audit) menekan biaya energi chamber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data dari lapangan, transformasikan ke skala rumus transisi dari hass 100% ke hasa sampling, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Lini memproduksi 1.000 unit/minggu; HASS 100% menguji 1.000 unit sedangkan HASA 10% hanya 100 unit (hemat 90% kapasitas). Hitung bila sampling 5%.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 28C berhenti pada pemodelan transisi dari hass 100% ke hasa sampling; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Proof-of-Screen (POS) untuk mencegah kelelahan berlebih&#x27; dan memasok parameter Transisi untuk &#x27;D. Pengendalian false alarm dan cacat lolos&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta dari generik tanpa menguji apakah kondisi kerja cocok dengan transisi dari hass 100% ke hasa sampling.</p>
  </details>
  <details>
  <summary><h3>D. Pengendalian false alarm dan cacat lolos</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan instrumentasi agar unit baik tidak tertolak dan unit cacat tak lolos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi pengendalian false alarm dan cacat lolos untuk mendukung keputusan desain berbasis false.</p>
  <h4>Poin bahasan</h4><p>Mengoptimalkan instrumentasi agar unit baik tidak tertolak dan unit cacat tak lolos. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Monitoring kontinu saat siklus getaran/termal berlangsung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Pengendalian, hitung koreksi faktor alarm, dan dokumentasikan deviasi pengendalian false alarm dan cacat lolos bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 500 unit produksi, 10 cacat terdeteksi HASS dan 1 false alarm (tingkat false alarm = 0,2%). Hitung bila 2 false alarm (0,4%).</p>
  <h4>Batas Cakupan</h4><p>Bab 8D membatasi bahasan pada pengendalian false alarm dan cacat lolos; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Transisi dari HASS 100% ke HASA sampling&#x27;, hasil pengendalian false alarm dan cacat lolos diteruskan langsung guna memodelkan &#x27;E. Analisis biaya-manfaat skrining HASS&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas alarm untuk semua paduan logam saat mengevaluasi pengendalian false alarm dan cacat lolos.</p>
  </details>
  <details>
  <summary><h3>E. Analisis biaya-manfaat skrining HASS</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya uji per unit dengan biaya klaim garansi lapangan yang dicegah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman analisis biaya-manfaat skrining hass memakai kriteria manfaat sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Membandingkan biaya uji per unit dengan biaya klaim garansi lapangan yang dicegah. (Smith, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Titik impas: biaya HASS/unit kurang dari atau sama dengan tingkat cacat tertangkap x biaya garansi/unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Analisis. 2) Masukkan ke persamaan pada Analisis biaya-manfaat skrining HASS. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Biaya HASS Rp50 ribu/unit; jika menangkap 2% cacat dengan biaya klaim Rp5 juta/unit, penghematan bersih = Rp50 ribu/unit. Hitung rasio ROI (100%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 28E khusus fenomena Analisis dan biaya; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Pengendalian false alarm dan cacat lolos&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 9&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi analisis biaya-manfaat skrining hass secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Burn-In dan Skrining Cacat Dini</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyaringan kegagalan bayi (infant mortality) pada awal kurva bathtub.</p>
  <details>
  <summary><h3>A. Fisika di balik efektivitas burn-in</h3></summary>
  <p><strong>Catatan:</strong> Burn-in hanya bermanfaat bila laju gagal menurun (Weibull beta di bawah 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis fisika di balik efektivitas burn-in menggunakan besaran Fisika secara terukur.</p>
  <h4>Poin bahasan</h4><p>Burn-in hanya bermanfaat bila laju gagal menurun (Weibull beta di bawah 1). (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Merugikan bila diterapkan pada populasi beta &gt; 1 karena menguras umur pakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji fisika di balik efektivitas burn-in: identifikasi kondisi kerja, ukur besaran balik, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika populasi memiliki beta = 0,6, laju gagal awal 3x lebih tinggi dari jam ke-100. Hitung rasio laju gagal bila beta = 1 (konstan, 1x).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 29A: mekanisme tunggal dominan pada fisika di balik efektivitas burn-in tanpa efek interaksi di luar data Elsayed.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep balik dari &#x27;Bab 8&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Penentuan durasi burn-in optimal&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Fisika melampaui rentang eksperimen sehingga prediksi balik meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan durasi burn-in optimal</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan burn-in saat laju gagal populasi sisa mencapai batas stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator penentuan durasi burn-in optimal berdasarkan hubungan durasi dan burn.</p>
  <h4>Poin bahasan</h4><p>Menghentikan burn-in saat laju gagal populasi sisa mencapai batas stabil. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Menyeimbangkan biaya oven/daya versus pengurangan kegagalan garansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Penentuan serta durasi, jalankan kalkulasi burn, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Populasi cacat 5% tersaring 80% dalam 48 jam sehingga sisa cacat di pasar tinggal 1%. Hitung persentase cacat tersaring jika tersisa 0,5% (90%).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 29B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika durasi.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Fisika di balik efektivitas burn-in&#x27; (Bab 9) menuju penerapan &#x27;C. Thermal cycling vs steady-state burn-in&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Penentuan saat mensubstitusi nilai penentuan durasi burn-in optimal ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Thermal cycling vs steady-state burn-in</h3></summary>
  <p><strong>Catatan:</strong> Siklus termal jauh lebih efektif memicu retak solder dibanding rendam suhu konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak thermal cycling vs steady-state burn-in terhadap keandalan komponen lewat parameter Thermal.</p>
  <h4>Poin bahasan</h4><p>Siklus termal jauh lebih efektif memicu retak solder dibanding rendam suhu konstan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan suhu menciptakan tegangan mekanik CTE mismatch berulang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data cycling lapangan, transformasikan ke skala rumus thermal cycling vs steady-state burn-in, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: 8 siklus suhu -20 C ke +85 C sering menyamai efektivitas 168 jam rendam statis 85 C (hemat 90% waktu). Hitung jam rendam untuk 2 minggu (336 jam).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 29C berhenti pada pemodelan thermal cycling vs steady-state burn-in; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Penentuan durasi burn-in optimal&#x27; dan memasok parameter Thermal untuk &#x27;D. Burn-in pada komponen elektronik daya dan EV&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta cycling generik tanpa menguji apakah kondisi kerja cocok dengan thermal cycling vs steady-state burn-in.</p>
  </details>
  <details>
  <summary><h3>D. Burn-in pada komponen elektronik daya dan EV</h3></summary>
  <p><strong>Catatan:</strong> Pengujian tegangan/arus terbeban untuk menyaring cacat die semikonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi burn-in pada komponen elektronik daya dan ev untuk mendukung keputusan desain berbasis pada.</p>
  <h4>Poin bahasan</h4><p>Pengujian tegangan/arus terbeban untuk menyaring cacat die semikonduktor. (Nelson, 2004, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan suhu junction mendekati rating maksimum aman tanpa melampaui T_j,max.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Burn, hitung koreksi faktor komponen, dan dokumentasikan deviasi burn-in pada komponen elektronik daya dan ev bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Modul inverter 1.200 V diburn-in pada 900 V (DF = 0,75) dan 100 C selama 24 jam. Hitung selisih terhadap rating 1.200 V (300 V).</p>
  <h4>Batas Cakupan</h4><p>Bab 9D membatasi bahasan pada burn-in pada komponen elektronik daya dan ev; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Thermal cycling vs steady-state burn-in&#x27;, hasil burn-in pada komponen elektronik daya dan ev diteruskan langsung guna memodelkan &#x27;E. Kapan burn-in dapat dihentikan secara aman&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas komponen untuk semua paduan logam saat mengevaluasi burn-in pada komponen elektronik daya dan ev.</p>
  </details>
  <details>
  <summary><h3>E. Kapan burn-in dapat dihentikan secara aman</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketergantungan burn-in seiring perbaikan kualitas manufaktur hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman kapan burn-in dapat dihentikan secara aman memakai kriteria dapat sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menurunkan ketergantungan burn-in seiring perbaikan kualitas manufaktur hulu. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Pantau tingkat jatuh (fallout rate) 3 kuartal berturut-turut.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Kapan. 2) Masukkan ke persamaan pada Kapan burn-in dapat dihentikan secara aman. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika fallout burn-in turun dari 1,8% menjadi di bawah 0,1% selama 6 bulan, uji dapat dialihkan ke audit sampel. Hitung penurunan relatif (94,4%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 29E khusus fenomena Kapan dan burn; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Burn-in pada komponen elektronik daya dan EV&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 10&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi kapan burn-in dapat dihentikan secara aman secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengujian Getaran, Kejut, dan Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum standar profil uji lingkungan mekanik dan klimatik yang melengkapi ALT.</p>
  <details>
  <summary><h3>A. Uji getaran sinus sweep untuk mencari resonansi</h3></summary>
  <p><strong>Catatan:</strong> Menyapu frekuensi 5-2.000 Hz untuk memetakan frekuensi alami struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis uji getaran sinus sweep untuk mencari resonansi menggunakan besaran getaran secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menyapu frekuensi 5-2.000 Hz untuk memetakan frekuensi alami struktur. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Transmisibilitas Q = respons puncak / input dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji uji getaran sinus sweep untuk mencari resonansi: identifikasi kondisi kerja, ukur besaran sinus, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Bila input 1 G dan akselerometer pada komponen membaca 8 G di 120 Hz, faktor Q = 8. Hitung percepatan puncak bila input naik ke 1,5 G (12 G).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 30A: mekanisme tunggal dominan pada uji getaran sinus sweep untuk mencari resonansi tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep sinus dari &#x27;Bab 9&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Uji getaran acak (random vibration) berbasis PSD&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva getaran melampaui rentang eksperimen sehingga prediksi sinus meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Uji getaran acak (random vibration) berbasis PSD</h3></summary>
  <p><strong>Catatan:</strong> Mensimulasikan beban jalan raya atau mesin multi-frekuensi secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator uji getaran acak (random vibration) berbasis psd berdasarkan hubungan acak dan random.</p>
  <h4>Poin bahasan</h4><p>Mensimulasikan beban jalan raya atau mesin multi-frekuensi secara bersamaan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Luas di bawah kurva PSD (G^2/Hz) setara dengan kuadrat nilai Grms.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter getaran serta acak, jalankan kalkulasi random, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Profil PSD datar 0,04 G^2/Hz pada rentang 20-520 Hz (lebar 500 Hz) memberi Grms = akar(0,04 x 500) = 4,47 Grms. Hitung jika lebar pita 250 Hz.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 30B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika acak.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Uji getaran sinus sweep untuk mencari resonansi&#x27; (Bab 10) menuju penerapan &#x27;C. Uji kejut mekanik (drop dan half-sine shock)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan getaran saat mensubstitusi nilai uji getaran acak (random vibration) berbasis psd ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Uji kejut mekanik (drop dan half-sine shock)</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketahanan terhadap jatuh pengiriman atau benturan operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak uji kejut mekanik (drop dan half-sine shock) terhadap keandalan komponen lewat parameter kejut.</p>
  <h4>Poin bahasan</h4><p>Menilai ketahanan terhadap jatuh pengiriman atau benturan operasional. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan kecepatan Delta v = (2/pi) x a_puncak x T_durasi (half-sine).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data mekanik lapangan, transformasikan ke skala rumus uji kejut mekanik (drop dan half-sine shock), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pulsa 50 G selama 11 ms (0,011 s) memberi Delta v = 0,637 x 490,5 x 0,011 = 3,44 m/s. Hitung jika puncak 100 G (6,87 m/s).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 30C berhenti pada pemodelan uji kejut mekanik (drop dan half-sine shock); eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Uji getaran acak (random vibration) berbasis PSD&#x27; dan memasok parameter kejut untuk &#x27;D. Uji semprot garam (salt fog) dan korosi siklik&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta mekanik generik tanpa menguji apakah kondisi kerja cocok dengan uji kejut mekanik (drop dan half-sine shock).</p>
  </details>
  <details>
  <summary><h3>D. Uji semprot garam (salt fog) dan korosi siklik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketahanan lapisan cat dan pelapisan logam terhadap lingkungan laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi uji semprot garam (salt fog) dan korosi siklik untuk mendukung keputusan desain berbasis garam.</p>
  <h4>Poin bahasan</h4><p>Membandingkan ketahanan lapisan cat dan pelapisan logam terhadap lingkungan laut. (Smith, 2021, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>NaCl 5% pada 35 C selama 240-1.000 jam sesuai spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal semprot, hitung koreksi faktor salt, dan dokumentasikan deviasi uji semprot garam (salt fog) dan korosi siklik bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Lapisan uji menunjukkan karat merah pertama pada jam ke-720 (target minimal 480 jam, margin +50%). Hitung selisih jam (240 jam).</p>
  <h4>Batas Cakupan</h4><p>Bab 10D membatasi bahasan pada uji semprot garam (salt fog) dan korosi siklik; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Uji kejut mekanik (drop dan half-sine shock)&#x27;, hasil uji semprot garam (salt fog) dan korosi siklik diteruskan langsung guna memodelkan &#x27;E. Uji ingress protection (debu dan air IP65/IP67)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas salt untuk semua paduan logam saat mengevaluasi uji semprot garam (salt fog) dan korosi siklik.</p>
  </details>
  <details>
  <summary><h3>E. Uji ingress protection (debu dan air IP65/IP67)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi keutuhan gasket dan seal terhadap kontaminasi luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman uji ingress protection (debu dan air ip65/ip67) memakai kriteria debu sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Memverifikasi keutuhan gasket dan seal terhadap kontaminasi luar. (Smith, 2021, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>IP67: rendam air 1 meter selama 30 menit tanpa kebocoran fungsional.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input ingress. 2) Masukkan ke persamaan pada Uji ingress protection (debu dan air IP65/IP67). 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Selisih tekanan uji vakum 10 kPa harus turun kurang dari 0,1 kPa selama 60 detik (laju bocor maksimal). Hitung batas laju per detik.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 30E khusus fenomena ingress dan protection; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Uji semprot garam (salt fog) dan korosi siklik&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 11&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi uji ingress protection (debu dan air ip65/ip67) secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pertumbuhan Keandalan (Reliability Growth)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan peningkatan MTBF prototipe seiring siklus uji-analisis-perbaiki (TAAF).</p>
  <details>
  <summary><h3>A. Konsep Test-Analyze-And-Fix (TAAF)</h3></summary>
  <p><strong>Catatan:</strong> Setiap kegagalan prototipe dianalisis akar masalahnya lalu ditutup sebelum uji berlanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis konsep test-analyze-and-fix (taaf) menggunakan besaran Konsep secara terukur.</p>
  <h4>Poin bahasan</h4><p>Setiap kegagalan prototipe dianalisis akar masalahnya lalu ditutup sebelum uji berlanjut. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Perbaikan permanen menaikkan MTBF kumulatif dari waktu ke waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji konsep test-analyze-and-fix (taaf): identifikasi kondisi kerja, ukur besaran Test, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Prototipe awal gagal tiap 50 jam; setelah 3 perbaikan akar masalah naik menjadi 150 jam (+200%). Hitung rasio perbaikan (3x).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 31A: mekanisme tunggal dominan pada konsep test-analyze-and-fix (taaf) tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep Test dari &#x27;Bab 10&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Model Duane untuk kurva pertumbuhan keandalan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Konsep melampaui rentang eksperimen sehingga prediksi Test meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Model Duane untuk kurva pertumbuhan keandalan</h3></summary>
  <p><strong>Catatan:</strong> Plot log-log antara MTBF kumulatif terhadap total waktu uji membentuk garis lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator model duane untuk kurva pertumbuhan keandalan berdasarkan hubungan Duane dan untuk.</p>
  <h4>Poin bahasan</h4><p>Plot log-log antara MTBF kumulatif terhadap total waktu uji membentuk garis lurus. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>MTBF_c = a x T^alpha; alpha berkisar 0,1 (pasif) sampai 0,5 (agresif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Model serta Duane, jalankan kalkulasi untuk, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika alpha = 0,4 dan waktu uji digandakan 4x (dari 500 ke 2.000 jam), MTBF kumulatif naik 4^0,4 = 1,74x. Hitung jika waktu naik 10x.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 31B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika Duane.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Konsep Test-Analyze-And-Fix (TAAF)&#x27; (Bab 11) menuju penerapan &#x27;C. Model AMSAA/Crow untuk MTBF sesaat&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Model saat mensubstitusi nilai model duane untuk kurva pertumbuhan keandalan ke rumus Elsayed.</p>
  </details>
  <details>
  <summary><h3>C. Model AMSAA/Crow untuk MTBF sesaat</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan laju gagal saat akhir fase uji dari rata-rata kumulatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak model amsaa/crow untuk mtbf sesaat terhadap keandalan komponen lewat parameter Model.</p>
  <h4>Poin bahasan</h4><p>Memisahkan laju gagal saat akhir fase uji dari rata-rata kumulatif. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>MTTF_sesaat = MTBF_c / (1 - alpha).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data AMSAA lapangan, transformasikan ke skala rumus model amsaa/crow untuk mtbf sesaat, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Untuk MTBF_c = 400 jam dan alpha = 0,4, MTBF sesaat sebenarnya = 400 / 0,6 = 667 jam. Hitung jika alpha = 0,3 (571 jam).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 31C berhenti pada pemodelan model amsaa/crow untuk mtbf sesaat; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Model Duane untuk kurva pertumbuhan keandalan&#x27; dan memasok parameter Model untuk &#x27;D. Efektivitas perbaikan (fix effectiveness factor)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta AMSAA generik tanpa menguji apakah kondisi kerja cocok dengan model amsaa/crow untuk mtbf sesaat.</p>
  </details>
  <details>
  <summary><h3>D. Efektivitas perbaikan (fix effectiveness factor)</h3></summary>
  <p><strong>Catatan:</strong> Tidak semua modifikasi desain menutup 100% laju kegagalan mode terkait.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi efektivitas perbaikan (fix effectiveness factor) untuk mendukung keputusan desain berbasis perbaikan.</p>
  <h4>Poin bahasan</h4><p>Tidak semua modifikasi desain menutup 100% laju kegagalan mode terkait. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>FEF rata-rata industri sekitar 0,70 hingga 0,85.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Efektivitas, hitung koreksi faktor effectiveness, dan dokumentasikan deviasi efektivitas perbaikan (fix effectiveness factor) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Mode gagal berfrekuensi 0,002/jam yang diperbaiki dengan FEF = 0,75 menyisakan laju gagal 0,0005/jam. Hitung sisa laju jika FEF = 0,90.</p>
  <h4>Batas Cakupan</h4><p>Bab 11D membatasi bahasan pada efektivitas perbaikan (fix effectiveness factor); uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Model AMSAA/Crow untuk MTBF sesaat&#x27;, hasil efektivitas perbaikan (fix effectiveness factor) diteruskan langsung guna memodelkan &#x27;E. Kapan menghentikan program reliability growth&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas effectiveness untuk semua paduan logam saat mengevaluasi efektivitas perbaikan (fix effectiveness factor).</p>
  </details>
  <details>
  <summary><h3>E. Kapan menghentikan program reliability growth</h3></summary>
  <p><strong>Catatan:</strong> Menghentikan iterasi TAAF saat MTBF sesaat melampaui target rilis atau biaya marjinal membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman kapan menghentikan program reliability growth memakai kriteria program sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menghentikan iterasi TAAF saat MTBF sesaat melampaui target rilis atau biaya marjinal membesar. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan kurva pengembalian (diminishing returns) untuk keputusan rilis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Kapan. 2) Masukkan ke persamaan pada Kapan menghentikan program reliability growth. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Target rilis MTBF = 500 jam; jika akhir fase 3 mencapai 540 jam (margin +8%), program siap pindah ke kualifikasi akhir. Hitung selisih jam.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 31E khusus fenomena Kapan dan menghentikan; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Efektivitas perbaikan (fix effectiveness factor)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 12&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi kapan menghentikan program reliability growth secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Instrumentasi, Akuisisi Data, dan Kalibrasi Chamber</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjaga akurasi pengukuran selama pengujian agar data ALT/HALT valid secara teknis.</p>
  <details>
  <summary><h3>A. Pemetaan distribusi suhu (thermal mapping) chamber</h3></summary>
  <p><strong>Catatan:</strong> Memastikan keseragaman suhu di seluruh sudut rak pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis pemetaan distribusi suhu (thermal mapping) chamber menggunakan besaran Pemetaan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Memastikan keseragaman suhu di seluruh sudut rak pengujian. (Nelson, 2004, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi keseragaman tipikal plus-minus 2 C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji pemetaan distribusi suhu (thermal mapping) chamber: identifikasi kondisi kerja, ukur besaran distribusi, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika sensor tengah membaca 100 C tetapi sudut rak membaca 94 C (beda 6 C), faktor AF bisa meleset hampir 50%. Hitung selisih terhadap batas 2 C.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 32A: mekanisme tunggal dominan pada pemetaan distribusi suhu (thermal mapping) chamber tanpa efek interaksi di luar data Nelson.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep distribusi dari &#x27;Bab 11&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Penempatan termokopel dan akselerometer&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Pemetaan melampaui rentang eksperimen sehingga prediksi distribusi meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Penempatan termokopel dan akselerometer</h3></summary>
  <p><strong>Catatan:</strong> Sensor harus menempel pada bodi komponen kritis, bukan hanya mengukur suhu udara bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator penempatan termokopel dan akselerometer berdasarkan hubungan termokopel dan akselerometer.</p>
  <h4>Poin bahasan</h4><p>Sensor harus menempel pada bodi komponen kritis, bukan hanya mengukur suhu udara bebas. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan perekat termal tipis atau dudukan stud kaku untuk frekuensi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Penempatan serta termokopel, jalankan kalkulasi akselerometer, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Suhu udara chamber 85 C namun suhu komponen aktif mencapai 103 C akibat self-heating (+18 C). Hitung suhu sebenarnya jika self-heating 25 C.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 32B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika termokopel.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Pemetaan distribusi suhu (thermal mapping) chamber&#x27; (Bab 12) menuju penerapan &#x27;C. Frekuensi sampling dan anti-aliasing getaran&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Penempatan saat mensubstitusi nilai penempatan termokopel dan akselerometer ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi sampling dan anti-aliasing getaran</h3></summary>
  <p><strong>Catatan:</strong> Mematuhi teorema Nyquist f_s &gt;= 2,56 f_max guna menghindari distorsi spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak frekuensi sampling dan anti-aliasing getaran terhadap keandalan komponen lewat parameter Frekuensi.</p>
  <h4>Poin bahasan</h4><p>Mematuhi teorema Nyquist f_s &gt;= 2,56 f_max guna menghindari distorsi spektrum. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk getaran hingga 2.000 Hz, sampling rate minimal 5.120 Hz (lazim 10 kHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data sampling lapangan, transformasikan ke skala rumus frekuensi sampling dan anti-aliasing getaran, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Hitung f_s minimal untuk rentang pengujian hingga 1.000 Hz (2.560 Hz).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 32C berhenti pada pemodelan frekuensi sampling dan anti-aliasing getaran; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Penempatan termokopel dan akselerometer&#x27; dan memasok parameter Frekuensi untuk &#x27;D. Kalibrasi tertelusur dan ketidakpastian ukur&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta sampling generik tanpa menguji apakah kondisi kerja cocok dengan frekuensi sampling dan anti-aliasing getaran.</p>
  </details>
  <details>
  <summary><h3>D. Kalibrasi tertelusur dan ketidakpastian ukur</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi rutin sertifikat kalibrasi sensor untuk menjaga keabsahan audit ISO 17025.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi kalibrasi tertelusur dan ketidakpastian ukur untuk mendukung keputusan desain berbasis tertelusur.</p>
  <h4>Poin bahasan</h4><p>Verifikasi rutin sertifikat kalibrasi sensor untuk menjaga keabsahan audit ISO 17025. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Interval kalibrasi standar 12 bulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Kalibrasi, hitung koreksi faktor ketidakpastian, dan dokumentasikan deviasi kalibrasi tertelusur dan ketidakpastian ukur bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 20 instrumen laboratorium, 19 memiliki kalibrasi aktif (95%); 1 sensor suhu kadaluarsa wajib dikarantina. Hitung persen kepatuhan baru jika dikalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Bab 12D membatasi bahasan pada kalibrasi tertelusur dan ketidakpastian ukur; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Frekuensi sampling dan anti-aliasing getaran&#x27;, hasil kalibrasi tertelusur dan ketidakpastian ukur diteruskan langsung guna memodelkan &#x27;E. Redundansi logging dan pencegahan hilang data&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas ketidakpastian untuk semua paduan logam saat mengevaluasi kalibrasi tertelusur dan ketidakpastian ukur.</p>
  </details>
  <details>
  <summary><h3>E. Redundansi logging dan pencegahan hilang data</h3></summary>
  <p><strong>Catatan:</strong> Mengamankan catatan waktu gagal (timestamp) selama ratusan jam uji kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman redundansi logging dan pencegahan hilang data memakai kriteria pencegahan sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Mengamankan catatan waktu gagal (timestamp) selama ratusan jam uji kontinu. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Simpan cadangan log lokal dan server setiap 15 menit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Redundansi. 2) Masukkan ke persamaan pada Redundansi logging dan pencegahan hilang data. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pada uji 1.000 jam, backup tiap 15 menit membatasi kehilangan data maksimal hanya 0,25 jam (0,025%). Hitung bila backup harian (2,4%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 32E khusus fenomena Redundansi dan logging; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Kalibrasi tertelusur dan ketidakpastian ukur&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 13&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi redundansi logging dan pencegahan hilang data secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Analisis Kegagalan Pasca-Uji (Failure Analysis)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan setiap unit yang gagal di laboratorium dibedah sampai ke akar fisik sebenarnya.</p>
  <details>
  <summary><h3>A. Prinsip preservasi bukti fisik gagal</h3></summary>
  <p><strong>Catatan:</strong> Melarang pembongkaran paksa atau pembersihan agresif sebelum foto awal diambil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis prinsip preservasi bukti fisik gagal menggunakan besaran Prinsip secara terukur.</p>
  <h4>Poin bahasan</h4><p>Melarang pembongkaran paksa atau pembersihan agresif sebelum foto awal diambil. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi mikroskopi sebelum pengujian destruktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji prinsip preservasi bukti fisik gagal: identifikasi kondisi kerja, ukur besaran preservasi, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: 5 tahap FA baku: dokumentasi visual, uji elektrik non-destruktif, X-ray/CT, pembongkaran bertahap, SEM/EDS. Hitung progres jika tahap 3 selesai (60%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 33A: mekanisme tunggal dominan pada prinsip preservasi bukti fisik gagal tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep preservasi dari &#x27;Bab 12&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Membedakan gagal primer dari kerusakan sekunder&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Prinsip melampaui rentang eksperimen sehingga prediksi preservasi meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan gagal primer dari kerusakan sekunder</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah diagnosis saat satu komponen pendek membakar jalur tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator membedakan gagal primer dari kerusakan sekunder berdasarkan hubungan gagal dan primer.</p>
  <h4>Poin bahasan</h4><p>Mencegah salah diagnosis saat satu komponen pendek membakar jalur tetangga. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Telusuri urutan jejak arus dan propagasi panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Membedakan serta gagal, jalankan kalkulasi primer, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 4 komponen terbakar pada PCB, inspeksi membuktikan hanya 1 kapasitor pemicu primer (25%). Hitung jumlah kerusakan sekunder (3).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 33B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika gagal.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Prinsip preservasi bukti fisik gagal&#x27; (Bab 13) menuju penerapan &#x27;C. Verifikasi kesamaan dengan mekanisme lapangan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Membedakan saat mensubstitusi nilai membedakan gagal primer dari kerusakan sekunder ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi kesamaan dengan mekanisme lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengecek apakah mode gagal di stres tinggi sama dengan keluhan pelanggan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak verifikasi kesamaan dengan mekanisme lapangan terhadap keandalan komponen lewat parameter Verifikasi.</p>
  <h4>Poin bahasan</h4><p>Mengecek apakah mode gagal di stres tinggi sama dengan keluhan pelanggan. (Nelson, 2004, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Membandingkan morfologi retak striasi fatik versus patahan ulet dimple.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data kesamaan lapangan, transformasikan ke skala rumus verifikasi kesamaan dengan mekanisme lapangan, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Bila 8 dari 8 patahan uji berupa fatik lentur yang sama dengan klaim garansi, korelasi = 100%. Hitung jika 6 cocok dan 2 korosi (75%).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 33C berhenti pada pemodelan verifikasi kesamaan dengan mekanisme lapangan; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Membedakan gagal primer dari kerusakan sekunder&#x27; dan memasok parameter Verifikasi untuk &#x27;D. Tindakan korektif permanen dan verifikasi ulang&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta kesamaan generik tanpa menguji apakah kondisi kerja cocok dengan verifikasi kesamaan dengan mekanisme lapangan.</p>
  </details>
  <details>
  <summary><h3>D. Tindakan korektif permanen dan verifikasi ulang</h3></summary>
  <p><strong>Catatan:</strong> Setiap temuan menghasilkan CAPA terukur dan uji konfirmasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi tindakan korektif permanen dan verifikasi ulang untuk mendukung keputusan desain berbasis korektif.</p>
  <h4>Poin bahasan</h4><p>Setiap temuan menghasilkan CAPA terukur dan uji konfirmasi. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Ditutup hanya setelah uji ulang tidak memunculkan mode yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Tindakan, hitung koreksi faktor permanen, dan dokumentasikan deviasi tindakan korektif permanen dan verifikasi ulang bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Rata-rata waktu penutupan temuan kritis 14 hari kerja; jika 3 temuan selesai dalam 12 hari, kecepatan +14,3%. Hitung total hari hemat untuk 3 temuan.</p>
  <h4>Batas Cakupan</h4><p>Bab 13D membatasi bahasan pada tindakan korektif permanen dan verifikasi ulang; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Verifikasi kesamaan dengan mekanisme lapangan&#x27;, hasil tindakan korektif permanen dan verifikasi ulang diteruskan langsung guna memodelkan &#x27;E. Database historis kegagalan untuk proyek masa depan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas permanen untuk semua paduan logam saat mengevaluasi tindakan korektif permanen dan verifikasi ulang.</p>
  </details>
  <details>
  <summary><h3>E. Database historis kegagalan untuk proyek masa depan</h3></summary>
  <p><strong>Catatan:</strong> Mengarsipkan nilai E_a, beta, dan modus gagal sebagai aset pengetahuan tim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman database historis kegagalan untuk proyek masa depan memakai kriteria kegagalan sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Mengarsipkan nilai E_a, beta, dan modus gagal sebagai aset pengetahuan tim. (Smith, 2021, Ch. 13)</p>
  <h4>Definisi &amp; notasi</h4><p>Meningkatkan ketepatan prediksi proyek generasi berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Database. 2) Masukkan ke persamaan pada Database historis kegagalan untuk proyek masa depan. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Arsip 50 kasus uji memangkas waktu pemilihan model stresor proyek baru dari 10 hari menjadi 2 hari (-80%). Hitung hari hemat.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 33E khusus fenomena Database dan historis; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Tindakan korektif permanen dan verifikasi ulang&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 14&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi database historis kegagalan untuk proyek masa depan secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus ALT 1: Komponen Elektronik dan Solder</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan alur lengkap dari perencanaan suhu, pengumpulan data, hingga perhitungan B10 lapangan.</p>
  <details>
  <summary><h3>A. Profil misi dan penentuan stres uji</h3></summary>
  <p><strong>Catatan:</strong> Modul kontrol mesin bekerja rata-rata 55 C selama 15 tahun (131.400 jam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis profil misi dan penentuan stres uji menggunakan besaran Profil secara terukur.</p>
  <h4>Poin bahasan</h4><p>Modul kontrol mesin bekerja rata-rata 55 C selama 15 tahun (131.400 jam). (Nelson, 2004, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih level constant-stress 105 C dan 125 C dengan T_g PCB 150 C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji profil misi dan penentuan stres uji: identifikasi kondisi kerja, ukur besaran misi, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Margin suhu tertinggi terhadap T_g = 25 C aman dari perubahan mekanisme. Hitung rasio waktu misi 131.400 jam terhadap 1.000 jam uji (131,4x).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 34A: mekanisme tunggal dominan pada profil misi dan penentuan stres uji tanpa efek interaksi di luar data Nelson.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep misi dari &#x27;Bab 13&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Perhitungan faktor akselerasi dan ekstrapolasi B10&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Profil melampaui rentang eksperimen sehingga prediksi misi meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan faktor akselerasi dan ekstrapolasi B10</h3></summary>
  <p><strong>Catatan:</strong> Estimasi E_a = 0,72 eV dari dua level uji menghasilkan AF tinggi pada 125 C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator perhitungan faktor akselerasi dan ekstrapolasi b10 berdasarkan hubungan faktor dan akselerasi.</p>
  <h4>Poin bahasan</h4><p>Estimasi E_a = 0,72 eV dari dua level uji menghasilkan AF tinggi pada 125 C. (Nelson, 2004, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi kesamaan beta sekitar 2,0 pada kedua level.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Perhitungan serta faktor, jalankan kalkulasi akselerasi, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika B10 di 105 C adalah 2.400 jam dan AF(105-&gt;55 C) = 42x, maka B10 lapangan = 100.800 jam (11,5 tahun). Hitung bila E_a = 0,65 eV.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 34B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika faktor.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Profil misi dan penentuan stres uji&#x27; (Bab 14) menuju penerapan &#x27;C. Analisis interval kepercayaan 90% satu sisi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Perhitungan saat mensubstitusi nilai perhitungan faktor akselerasi dan ekstrapolasi b10 ke rumus Nelson.</p>
  </details>
  <details>
  <summary><h3>C. Analisis interval kepercayaan 90% satu sisi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan apakah batas bawah LCB memenuhi target garansi 5 tahun (43.800 jam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak analisis interval kepercayaan 90% satu sisi terhadap keandalan komponen lewat parameter Analisis.</p>
  <h4>Poin bahasan</h4><p>Memastikan apakah batas bawah LCB memenuhi target garansi 5 tahun (43.800 jam). (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>LCB = B10_estimasi x faktor koreksi sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data interval lapangan, transformasikan ke skala rumus analisis interval kepercayaan 90% satu sisi, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan LCB = 68.000 jam dibanding target garansi 43.800 jam, margin keamanan = +55,3%. Hitung margin bila target 7 tahun (61.320 jam).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 34C berhenti pada pemodelan analisis interval kepercayaan 90% satu sisi; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Perhitungan faktor akselerasi dan ekstrapolasi B10&#x27; dan memasok parameter Analisis untuk &#x27;D. Verifikasi mode gagal dan pelaporan akhir&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta interval generik tanpa menguji apakah kondisi kerja cocok dengan analisis interval kepercayaan 90% satu sisi.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi mode gagal dan pelaporan akhir</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan X-ray mengonfirmasi keretakan seragam pada sambungan solder QFN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi verifikasi mode gagal dan pelaporan akhir untuk mendukung keputusan desain berbasis mode.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan X-ray mengonfirmasi keretakan seragam pada sambungan solder QFN. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ditemukan cacat delaminasi PCB yang tidak wajar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Verifikasi, hitung koreksi faktor gagal, dan dokumentasikan deviasi verifikasi mode gagal dan pelaporan akhir bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Seluruh 12 unit gagal konsisten (100%). Hitung rasio unit tersensor kanan jika total sampel 20 unit (40%).</p>
  <h4>Batas Cakupan</h4><p>Bab 14D membatasi bahasan pada verifikasi mode gagal dan pelaporan akhir; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Analisis interval kepercayaan 90% satu sisi&#x27;, hasil verifikasi mode gagal dan pelaporan akhir diteruskan langsung guna memodelkan &#x27;E. Rekomendasi peningkatan keandalan desain&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas gagal untuk semua paduan logam saat mengevaluasi verifikasi mode gagal dan pelaporan akhir.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi peningkatan keandalan desain</h3></summary>
  <p><strong>Catatan:</strong> Penggantian underfill meningkatkan umur siklus termal sebesar 60%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman rekomendasi peningkatan keandalan desain memakai kriteria keandalan sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Penggantian underfill meningkatkan umur siklus termal sebesar 60%. (Smith, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya tambah Rp8 ribu/unit dibanding penghematan klaim Rp25 ribu/unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Rekomendasi. 2) Masukkan ke persamaan pada Rekomendasi peningkatan keandalan desain. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Penghematan bersih per unit = Rp17 ribu (ROI 212%). Hitung total hemat untuk produksi 50.000 unit (Rp850 juta).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 34E khusus fenomena Rekomendasi dan peningkatan; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Verifikasi mode gagal dan pelaporan akhir&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 15&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi rekomendasi peningkatan keandalan desain secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus ALT 2: Komponen Mekanik dan Elastomer</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan IPL dan Arrhenius pada uji kelelahan pegas katup dan seal karet hidrolik.</p>
  <details>
  <summary><h3>A. Uji kelelahan pegas katup (IPL)</h3></summary>
  <p><strong>Catatan:</strong> Beban uji dinaikkan 1,3x dari beban kerja untuk mempercepat jutaan siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis uji kelelahan pegas katup (ipl) menggunakan besaran kelelahan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Beban uji dinaikkan 1,3x dari beban kerja untuk mempercepat jutaan siklus. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Eksponen kurva S-N pegas baja m = 6.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji uji kelelahan pegas katup (ipl): identifikasi kondisi kerja, ukur besaran pegas, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Faktor akselerasi AF = 1,3^6 = 4,83x; target 10 juta siklus cukup diuji 2,07 juta siklus. Hitung pada beban 1,4x (7,53x).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 35A: mekanisme tunggal dominan pada uji kelelahan pegas katup (ipl) tanpa efek interaksi di luar data Nelson.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep pegas dari &#x27;Bab 14&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Uji penuaan seal elastomer dalam oli panas&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva kelelahan melampaui rentang eksperimen sehingga prediksi pegas meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Uji penuaan seal elastomer dalam oli panas</h3></summary>
  <p><strong>Catatan:</strong> Rendam seal NBR pada 100 C, 115 C, dan 130 C hingga kompresi set &gt;= 40%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator uji penuaan seal elastomer dalam oli panas berdasarkan hubungan seal dan elastomer.</p>
  <h4>Poin bahasan</h4><p>Rendam seal NBR pada 100 C, 115 C, dan 130 C hingga kompresi set &gt;= 40%. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Mengukur penurunan gaya segel secara berkala (degradation data).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter penuaan serta seal, jalankan kalkulasi elastomer, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pada 130 C ambang dicapai di 400 jam, di 115 C pada 1.100 jam. Hitung rasio percepatan (2,75x per 15 C).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 35B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika seal.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Uji kelelahan pegas katup (IPL)&#x27; (Bab 15) menuju penerapan &#x27;C. Koreksi efek swelling fluida kerja&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan penuaan saat mensubstitusi nilai uji penuaan seal elastomer dalam oli panas ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi efek swelling fluida kerja</h3></summary>
  <p><strong>Catatan:</strong> Memastikan oli sintetis uji identik dengan spesifikasi oli lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak koreksi efek swelling fluida kerja terhadap keandalan komponen lewat parameter Koreksi.</p>
  <h4>Poin bahasan</h4><p>Memastikan oli sintetis uji identik dengan spesifikasi oli lapangan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan volume seal diizinkan -2% hingga +10%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data efek lapangan, transformasikan ke skala rumus koreksi efek swelling fluida kerja, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Seal uji mengembang +6% (masih dalam batas aman). Hitung sisa margin menuju batas atas (+4%).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 35C berhenti pada pemodelan koreksi efek swelling fluida kerja; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Uji penuaan seal elastomer dalam oli panas&#x27; dan memasok parameter Koreksi untuk &#x27;D. Perencanaan ulang jadwal pengujian akibat keterbatasan rig&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta efek generik tanpa menguji apakah kondisi kerja cocok dengan koreksi efek swelling fluida kerja.</p>
  </details>
  <details>
  <summary><h3>D. Perencanaan ulang jadwal pengujian akibat keterbatasan rig</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan urutan uji paralel untuk menekan waktu peluncuran produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi perencanaan ulang jadwal pengujian akibat keterbatasan rig untuk mendukung keputusan desain berbasis ulang.</p>
  <h4>Poin bahasan</h4><p>Mengoptimalkan urutan uji paralel untuk menekan waktu peluncuran produk. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Penggunaan 2 rig sekaligus memangkas waktu kalender hingga 50%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Perencanaan, hitung koreksi faktor jadwal, dan dokumentasikan deviasi perencanaan ulang jadwal pengujian akibat keterbatasan rig bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: 400 jam pengujian dengan 2 rig paralel selesai dalam 200 jam kalender (8,3 hari). Hitung untuk 4 rig.</p>
  <h4>Batas Cakupan</h4><p>Bab 15D membatasi bahasan pada perencanaan ulang jadwal pengujian akibat keterbatasan rig; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Koreksi efek swelling fluida kerja&#x27;, hasil perencanaan ulang jadwal pengujian akibat keterbatasan rig diteruskan langsung guna memodelkan &#x27;E. Penetapan batas umur ganti preventif&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas jadwal untuk semua paduan logam saat mengevaluasi perencanaan ulang jadwal pengujian akibat keterbatasan rig.</p>
  </details>
  <details>
  <summary><h3>E. Penetapan batas umur ganti preventif</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi B10 hasil ALT menjadi rekomendasi jadwal perawatan di Buku 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman penetapan batas umur ganti preventif memakai kriteria umur sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Mengonversi B10 hasil ALT menjadi rekomendasi jadwal perawatan di Buku 07. (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>Rekomendasi ganti pada 70-80% B10 untuk komponen kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Penetapan. 2) Masukkan ke persamaan pada Penetapan batas umur ganti preventif. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika B10 seal = 12.000 jam, jadwal ganti preventif aman ditetapkan pada 9.000 jam (75%). Hitung pada faktor 80%.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 35E khusus fenomena Penetapan dan batas; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Perencanaan ulang jadwal pengujian akibat keterbatasan rig&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 16&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi penetapan batas umur ganti preventif secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Eksekusi ALT dan HALT</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyoroti kekeliruan statistik dan fisik yang paling sering menggagalkan validitas pengujian.</p>
  <details>
  <summary><h3>A. Mengklaim MTBF dari hasil uji HALT</h3></summary>
  <p><strong>Catatan:</strong> HALT tidak dirancang untuk ekstrapolasi numerik karena stresnya melampaui batas mekanisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis mengklaim mtbf dari hasil uji halt menggunakan besaran Mengklaim secara terukur.</p>
  <h4>Poin bahasan</h4><p>HALT tidak dirancang untuk ekstrapolasi numerik karena stresnya melampaui batas mekanisme. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan ALT untuk angka MTBF/B10, gunakan HALT untuk margin desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji mengklaim mtbf dari hasil uji halt: identifikasi kondisi kerja, ukur besaran MTBF, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Mengekstrapolasi gagal 2 jam di 150 C (HALT) menjadi prediksi umur 5 tahun adalah cacat metodologis. Hitung selisih 150 C terhadap spek 70 C (+80 C).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 36A: mekanisme tunggal dominan pada mengklaim mtbf dari hasil uji halt tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep MTBF dari &#x27;Bab 15&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Menggabungkan mode gagal berbeda dalam satu plot Weibull&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Mengklaim melampaui rentang eksperimen sehingga prediksi MTBF meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Menggabungkan mode gagal berbeda dalam satu plot Weibull</h3></summary>
  <p><strong>Catatan:</strong> Mencampur fatik, korosi, dan cacat perakitan merusak estimasi beta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator menggabungkan mode gagal berbeda dalam satu plot weibull berdasarkan hubungan mode dan gagal.</p>
  <h4>Poin bahasan</h4><p>Mencampur fatik, korosi, dan cacat perakitan merusak estimasi beta. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Pisahkan analisis tiap mode dengan memperlakukan mode lain sebagai right-censored.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Menggabungkan serta mode, jalankan kalkulasi gagal, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 10 gagal terdiri dari 7 fatik dan 3 cacat perakitan, pisahkan menjadi dua plot tersendiri. Hitung fraksi masing-masing (70% vs 30%).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 36B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika mode.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Mengklaim MTBF dari hasil uji HALT&#x27; (Bab 16) menuju penerapan &#x27;C. Ukuran sampel terlalu kecil pada level stres rendah&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Menggabungkan saat mensubstitusi nilai menggabungkan mode gagal berbeda dalam satu plot weibull ke rumus Elsayed.</p>
  </details>
  <details>
  <summary><h3>C. Ukuran sampel terlalu kecil pada level stres rendah</h3></summary>
  <p><strong>Catatan:</strong> Hanya menempatkan 2 unit di suhu terendah menghasilkan pita CI super lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak ukuran sampel terlalu kecil pada level stres rendah terhadap keandalan komponen lewat parameter Ukuran.</p>
  <h4>Poin bahasan</h4><p>Hanya menempatkan 2 unit di suhu terendah menghasilkan pita CI super lebar. (Nelson, 2004, Ch. 6)</p>
  <h4>Definisi &amp; notasi</h4><p>Alokasikan porsi terbesar sampel pada level stres paling dekat kondisi pakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data sampel lapangan, transformasikan ke skala rumus ukuran sampel terlalu kecil pada level stres rendah, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Menambah sampel level rendah dari 2 menjadi 10 unit dapat memangkas lebar CI sekitar 55%. Hitung selisih unit (+8 unit).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 36C berhenti pada pemodelan ukuran sampel terlalu kecil pada level stres rendah; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Menggabungkan mode gagal berbeda dalam satu plot Weibull&#x27; dan memasok parameter Ukuran untuk &#x27;D. Mengabaikan efek self-heating selama pengujian&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta sampel generik tanpa menguji apakah kondisi kerja cocok dengan ukuran sampel terlalu kecil pada level stres rendah.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan efek self-heating selama pengujian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung AF memakai suhu udara chamber padahal komponen jauh lebih panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi mengabaikan efek self-heating selama pengujian untuk mendukung keputusan desain berbasis efek.</p>
  <h4>Poin bahasan</h4><p>Menghitung AF memakai suhu udara chamber padahal komponen jauh lebih panas. (Nelson, 2004, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu ukur langsung suhu permukaan komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Mengabaikan, hitung koreksi faktor self, dan dokumentasikan deviasi mengabaikan efek self-heating selama pengujian bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Koreksi self-heating +15 C pada rumus Arrhenius menurunkan faktor AF semu dan mencegah over-claim umur. Hitung selisih 1/358 - 1/373.</p>
  <h4>Batas Cakupan</h4><p>Bab 16D membatasi bahasan pada mengabaikan efek self-heating selama pengujian; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Ukuran sampel terlalu kecil pada level stres rendah&#x27;, hasil mengabaikan efek self-heating selama pengujian diteruskan langsung guna memodelkan &#x27;E. Melewatkan verifikasi pasca-perbaikan HALT&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas self untuk semua paduan logam saat mengevaluasi mengabaikan efek self-heating selama pengujian.</p>
  </details>
  <details>
  <summary><h3>E. Melewatkan verifikasi pasca-perbaikan HALT</h3></summary>
  <p><strong>Catatan:</strong> Mengasumsikan modifikasi desain berhasil tanpa diuji ulang sampai batas baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman melewatkan verifikasi pasca-perbaikan halt memakai kriteria pasca sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Mengasumsikan modifikasi desain berhasil tanpa diuji ulang sampai batas baru. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Jalankan uji konfirmasi minimal 2 unit dengan profil HALT yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Melewatkan. 2) Masukkan ke persamaan pada Melewatkan verifikasi pasca-perbaikan HALT. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika perbaikan ternyata menurunkan margin getaran dari 25 ke 18 Grms (-28%), cacat harus langsung diperbaiki ulang. Hitung selisih Grms.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 36E khusus fenomena Melewatkan dan verifikasi; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Mengabaikan efek self-heating selama pengujian&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 17&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi melewatkan verifikasi pasca-perbaikan halt secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Model Uji, Rumus, dan Daftar Periksa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi panduan cepat insinyur laboratorium dalam memilih metode uji dan memvalidasi hasil.</p>
  <details>
  <summary><h3>A. Pohon keputusan ALT vs HALT vs Burn-In</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kebutuhan proyek (prediksi umur, robustness, atau skrining) ke jenis uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis pohon keputusan alt vs halt vs burn-in menggunakan besaran Pohon secara terukur.</p>
  <h4>Poin bahasan</h4><p>Memetakan kebutuhan proyek (prediksi umur, robustness, atau skrining) ke jenis uji. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Rute cepat: perlu MTBF -&gt; ALT; perlu cari cacat desain -&gt; HALT; saring cacat pabrik -&gt; HASS/burn-in.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji pohon keputusan alt vs halt vs burn-in: identifikasi kondisi kerja, ukur besaran keputusan, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 3 tujuan berbeda, pilih tepat 1 metode utama per fase agar tidak membuang anggaran. Hitung efisiensi bila 1 dari 3 uji dihilangkan (33,3%).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 37A: mekanisme tunggal dominan pada pohon keputusan alt vs halt vs burn-in tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep keputusan dari &#x27;Bab 16&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Tabel rumus akselerasi dan demonstrasi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Pohon melampaui rentang eksperimen sehingga prediksi keputusan meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Tabel rumus akselerasi dan demonstrasi</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan persamaan Arrhenius, IPL, Coffin-Manson, Peck, dan zero-failure.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator tabel rumus akselerasi dan demonstrasi berdasarkan hubungan rumus dan akselerasi.</p>
  <h4>Poin bahasan</h4><p>Kumpulan persamaan Arrhenius, IPL, Coffin-Manson, Peck, dan zero-failure. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Siap pakai untuk kalkulasi awal perencanaan uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Tabel serta rumus, jalankan kalkulasi akselerasi, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Cek cepat: R = 90%, C = 95% tanpa gagal butuh n = ln(0,05)/ln(0,90) = 28,4 -&gt; 29 unit. Hitung untuk R = 95%, C = 95% (59 unit).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 37B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika rumus.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Pohon keputusan ALT vs HALT vs Burn-In&#x27; (Bab 17) menuju penerapan &#x27;C. Daftar periksa kesiapan sebelum memulai chamber&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Tabel saat mensubstitusi nilai tabel rumus akselerasi dan demonstrasi ke rumus Elsayed.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa kesiapan sebelum memulai chamber</h3></summary>
  <p><strong>Catatan:</strong> 8 item wajib: sampel, fixture, kalibrasi, batas aman, logging, kriteria gagal, jadwal, K3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak daftar periksa kesiapan sebelum memulai chamber terhadap keandalan komponen lewat parameter Daftar.</p>
  <h4>Poin bahasan</h4><p>8 item wajib: sampel, fixture, kalibrasi, batas aman, logging, kriteria gagal, jadwal, K3. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan nyalakan chamber sebelum 100% item tercentang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data periksa lapangan, transformasikan ke skala rumus daftar periksa kesiapan sebelum memulai chamber, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 7 dari 8 item siap (87,5%), tunda penyalaan sampai item terakhir beres. Hitung kekurangan item (1).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 37C berhenti pada pemodelan daftar periksa kesiapan sebelum memulai chamber; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Tabel rumus akselerasi dan demonstrasi&#x27; dan memasok parameter Daftar untuk &#x27;D. Panduan pelaporan eksekutif hasil pengujian&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta periksa generik tanpa menguji apakah kondisi kerja cocok dengan daftar periksa kesiapan sebelum memulai chamber.</p>
  </details>
  <details>
  <summary><h3>D. Panduan pelaporan eksekutif hasil pengujian</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan B10, LCB, margin HALT, dan status temuan dalam satu halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi panduan pelaporan eksekutif hasil pengujian untuk mendukung keputusan desain berbasis pelaporan.</p>
  <h4>Poin bahasan</h4><p>Menyajikan B10, LCB, margin HALT, dan status temuan dalam satu halaman. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Memudahkan manajemen mengambil keputusan Go/No-Go rilis produk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Panduan, hitung koreksi faktor eksekutif, dan dokumentasikan deviasi panduan pelaporan eksekutif hasil pengujian bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Ringkasan 4 metrik utama: B10 = 12.000 jam, LCB90 = 9.000 jam, Margin termal = +35 C, CAPA terbuka = 0. Hitung rasio LCB/B10 (75%).</p>
  <h4>Batas Cakupan</h4><p>Bab 17D membatasi bahasan pada panduan pelaporan eksekutif hasil pengujian; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Daftar periksa kesiapan sebelum memulai chamber&#x27;, hasil panduan pelaporan eksekutif hasil pengujian diteruskan langsung guna memodelkan &#x27;E. Referensi batas aman perubahan mekanisme&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas eksekutif untuk semua paduan logam saat mengevaluasi panduan pelaporan eksekutif hasil pengujian.</p>
  </details>
  <details>
  <summary><h3>E. Referensi batas aman perubahan mekanisme</h3></summary>
  <p><strong>Catatan:</strong> Rujukan singkat suhu T_g, titik luluh, dan tegangan tembus umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman referensi batas aman perubahan mekanisme memakai kriteria aman sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Rujukan singkat suhu T_g, titik luluh, dan tegangan tembus umum. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Digunakan sebagai plafon atas penentuan suhu dan beban uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Referensi. 2) Masukkan ke persamaan pada Referensi batas aman perubahan mekanisme. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Polimer umum T_g = 90-140 C; batas atas uji disarankan T_g - 15 C. Hitung plafon uji untuk T_g = 120 C (105 C).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 37E khusus fenomena Referensi dan batas; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Panduan pelaporan eksekutif hasil pengujian&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 18&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi referensi batas aman perubahan mekanisme secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Availability, Maintainability, dan RAM (Buku 07)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan data umur hasil ALT/HALT menuju pemodelan ketersediaan sistem pada Buku 07.</p>
  <details>
  <summary><h3>A. Menyuplai nilai MTTF dan B10 ke model RAM</h3></summary>
  <p><strong>Catatan:</strong> Mengubah parameter tingkat komponen menjadi input diagram blok keandalan (RBD).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis menyuplai nilai mttf dan b10 ke model ram menggunakan besaran Menyuplai secara terukur.</p>
  <h4>Poin bahasan</h4><p>Mengubah parameter tingkat komponen menjadi input diagram blok keandalan (RBD). (Smith, 2021, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>Laju gagal konstan lambda = 1 / MTTF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji menyuplai nilai mttf dan b10 ke model ram: identifikasi kondisi kerja, ukur besaran nilai, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika hasil ALT menunjukkan MTTF = 25.000 jam, maka lambda = 4x10^-5/jam untuk dimasukkan ke perhitungan seri-paralel Buku 07. Hitung untuk MTTF 50.000 jam.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 38A: mekanisme tunggal dominan pada menyuplai nilai mttf dan b10 ke model ram tanpa efek interaksi di luar data Smith.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep nilai dari &#x27;Bab 17&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Menggabungkan waktu gagal dengan waktu perbaikan (MTTR)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Menyuplai melampaui rentang eksperimen sehingga prediksi nilai meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Menggabungkan waktu gagal dengan waktu perbaikan (MTTR)</h3></summary>
  <p><strong>Catatan:</strong> Availability menggabungkan keandalan uji dengan kemudahan servis lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator menggabungkan waktu gagal dengan waktu perbaikan (mttr) berdasarkan hubungan waktu dan gagal.</p>
  <h4>Poin bahasan</h4><p>Availability menggabungkan keandalan uji dengan kemudahan servis lapangan. (Smith, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>A_i = MTBF / (MTBF + MTTR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Menggabungkan serta waktu, jalankan kalkulasi gagal, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Komponen MTBF = 1.000 jam dan MTTR = 10 jam memberi ketersediaan inheren 99,01%. Hitung A_i bila MTTR turun ke 5 jam (99,50%).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 38B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika waktu.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Menyuplai nilai MTTF dan B10 ke model RAM&#x27; (Bab 18) menuju penerapan &#x27;C. Menetapkan stok suku cadang awal dari hasil ALT&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Menggabungkan saat mensubstitusi nilai menggabungkan waktu gagal dengan waktu perbaikan (mttr) ke rumus Smith.</p>
  </details>
  <details>
  <summary><h3>C. Menetapkan stok suku cadang awal dari hasil ALT</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan proyeksi jumlah gagal selama tahun pertama untuk menghitung safety stock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak menetapkan stok suku cadang awal dari hasil alt terhadap keandalan komponen lewat parameter Menetapkan.</p>
  <h4>Poin bahasan</h4><p>Menggunakan proyeksi jumlah gagal selama tahun pertama untuk menghitung safety stock. (Smith, 2021, Ch. 15)</p>
  <h4>Definisi &amp; notasi</h4><p>N_gagal = jumlah_unit x t_operasi / MTBF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data stok lapangan, transformasikan ke skala rumus menetapkan stok suku cadang awal dari hasil alt, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Armada 50 mesin beroperasi 4.000 jam/tahun dengan MTBF 20.000 jam menghasilkan rata-rata 10 kegagalan/tahun. Hitung jika armada menjadi 100 mesin (20 gagal).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 38C berhenti pada pemodelan menetapkan stok suku cadang awal dari hasil alt; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Menggabungkan waktu gagal dengan waktu perbaikan (MTTR)&#x27; dan memasok parameter Menetapkan untuk &#x27;D. Paket serah terima hasil uji ke tim perawatan dan RAM&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta stok generik tanpa menguji apakah kondisi kerja cocok dengan menetapkan stok suku cadang awal dari hasil alt.</p>
  </details>
  <details>
  <summary><h3>D. Paket serah terima hasil uji ke tim perawatan dan RAM</h3></summary>
  <p><strong>Catatan:</strong> Menyerahkan tabel mode gagal, MTTF, LCB, dan jadwal ganti preventif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi paket serah terima hasil uji ke tim perawatan dan ram untuk mendukung keputusan desain berbasis serah.</p>
  <h4>Poin bahasan</h4><p>Menyerahkan tabel mode gagal, MTTF, LCB, dan jadwal ganti preventif. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Menutup celah antara laboratorium uji dan operasi pabrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Paket, hitung koreksi faktor terima, dan dokumentasikan deviasi paket serah terima hasil uji ke tim perawatan dan ram bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dokumen mencakup 5 elemen utama: nilai MTTF/B10, beta, mode gagal, batas HALT, dan interval PM. Hitung kelengkapan bila 5/5 selesai (100%).</p>
  <h4>Batas Cakupan</h4><p>Bab 18D membatasi bahasan pada paket serah terima hasil uji ke tim perawatan dan ram; uji fisik chamber dikerjakan terpisah pada Buku 05.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Menetapkan stok suku cadang awal dari hasil ALT&#x27;, hasil paket serah terima hasil uji ke tim perawatan dan ram diteruskan langsung guna memodelkan &#x27;E. Penutup rangkaian Buku 05-06 menuju Buku 07&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas terima untuk semua paduan logam saat mengevaluasi paket serah terima hasil uji ke tim perawatan dan ram.</p>
  </details>
  <details>
  <summary><h3>E. Penutup rangkaian Buku 05-06 menuju Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Buku 05 memodelkan fisika, Buku 06 menguji percepatan, dan Buku 07 mengoptimalkan ketersediaan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman penutup rangkaian buku 05-06 menuju buku 07 memakai kriteria Buku sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Buku 05 memodelkan fisika, Buku 06 menguji percepatan, dan Buku 07 mengoptimalkan ketersediaan sistem. (Elsayed, 2021, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Menjadikan pengambilan keputusan rekayasa keandalan utuh berbasis bukti.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Penutup. 2) Masukkan ke persamaan pada Penutup rangkaian Buku 05-06 menuju Buku 07. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan 18 bab terselesaikan, seluruh pondasi ALT/HALT siap diterapkan pada analisis RAM Buku 07. Hitung persentase penyelesaian 18 bab (100%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 38E khusus fenomena Penutup dan rangkaian; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Paket serah terima hasil uji ke tim perawatan dan RAM&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Buku 07 RAM&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi penutup rangkaian buku 05-06 menuju buku 07 secara signifikan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>O&#x27;Connor, P. D. T., &amp; Kleyner, A. V. (2025). Practical Reliability Engineering (6th ed.). John Wiley &amp; Sons. ISBN 978-1-394-19996-9.</li>
<li>Elsayed, A. E. (2021). Reliability Engineering (3rd ed.). John Wiley &amp; Sons. ISBN 978-1-119-66592-2.</li>
<li>Nelson, W. B. (2004). Accelerated Testing: Statistical Models, Test Plans, and Data Analysis. Wiley-Interscience. ISBN 978-0-471-69736-7.</li>
<li>Smith, D. J. (2021). Reliability, Maintainability and Risk: Practical Methods for Engineers (10th ed.). Butterworth-Heinemann. ISBN 978-0-323-91261-7.</li>
</ul>