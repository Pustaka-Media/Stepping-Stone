<h1>Model Jaringan: Rute dan Kapasitas</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / Rumpun 08. Matematika Terapan / Cabang 04. Jaringan, Proyek, dan Pemrograman Dinamis / Blueprint Buku 23.md.</p>

<p><strong>Sumber Utama Terverifikasi:</strong> <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

<h2>Daftar Bab Buku 23</h2>
<ol>
  <li>Bab 1: Gagasan model jaringan</li>
  <li>Bab 2: Menyusun jaringan dari masalah nyata</li>
  <li>Bab 3: Lintasan terpendek satu tujuan</li>
  <li>Bab 4: Lintasan terpendek ke semua tujuan</li>
  <li>Bab 5: Lintasan terpendek dengan bobot waktu</li>
  <li>Bab 6: Lintasan terpendek dengan biaya berbeda</li>
  <li>Bab 7: Lintasan terpendek berulang</li>
  <li>Bab 8: Jaringan berkapasitas</li>
  <li>Bab 9: Memeriksa kelayakan rute</li>
  <li>Bab 10: Tabel jarak antarsimpul</li>
  <li>Bab 11: Kesalahan umum model jaringan</li>
  <li>Bab 12: Latihan rute terpendek</li>
  <li>Bab 13: Latihan jaringan berkapasitas</li>
  <li>Bab 14: Soal cerita rute pengiriman</li>
  <li>Bab 15: Menaksir penghematan jarak</li>
  <li>Bab 16: Rute dan keputusan armada</li>
  <li>Bab 17: Gabungan rute dan kapasitas</li>
  <li>Bab 18: Kajian kasus rute bus kota</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan model jaringan</h2></summary>

<p><strong>Catatan:</strong> Representasi sistem transportasi, distribusi, dan komunikasi sebagai graf berarah berbobot. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Unsur dasar simpul (node) dan ruas (arc)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali komponen G = (V, E) dalam memodelkan lokasi dan jalur penghubung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Unsur dasar simpul (node) dan ruas (arc): G = (V, E), |V| = n, |E| = m.</li>
    <li>Mengenali komponen G = (V, E) dalam memodelkan lokasi dan jalur penghubung.</li>
    <li>Contoh acuan: Peta 5 kota dengan 7 ruas jalan dua arah dimodelkan sebagai |V|=5 dan 14 ruas berarah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>G = (V, E), |V| = n, |E| = m (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan semua titik lokasi sebagai himpunan V dan sambungan aktif sebagai E.</p>
  <ul>
    <li>Gunakan relasi G = (V, E), |V| = n, |E| = m sesuai konteks unsur dasar simpul (node) dan ruas (arc).</li>
    <li>Jalankan langkah hitung: Daftarkan semua titik lokasi sebagai himpunan V dan sambungan aktif sebagai E.</li>
    <li>Uji silang hasil numerik terhadap contoh: Peta 5 kota dengan 7 ruas jalan dua arah dimodelkan sebagai |V|=5 dan 14 ruas berarah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta 5 kota dengan 7 ruas jalan dua arah dimodelkan sebagai |V|=5 dan 14 ruas berarah.</p>
  <ul>
    <li>Bedakan graf berarah dan tak berarah pada jalan satu arah kota.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1A berfokus pada unsur dasar simpul (node) dan ruas (arc) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Bobot jarak, waktu, dan biaya ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan nilai numerik c_ij untuk setiap ruas dari simpul i ke simpul j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bobot jarak, waktu, dan biaya ruas: c_ij ≥ 0 (non-negatif).</li>
    <li>Menetapkan nilai numerik c_ij untuk setiap ruas dari simpul i ke simpul j.</li>
    <li>Contoh acuan: Ruas A→B memiliki jarak 12 km, waktu 20 menit, atau biaya tol Rp15.000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c_ij ≥ 0 (non-negatif) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat satu jenis bobot seragam pada seluruh ruas sebelum optimasi.</p>
  <ul>
    <li>Gunakan relasi c_ij ≥ 0 (non-negatif) sesuai konteks bobot jarak, waktu, dan biaya ruas.</li>
    <li>Jalankan langkah hitung: Catat satu jenis bobot seragam pada seluruh ruas sebelum optimasi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ruas A→B memiliki jarak 12 km, waktu 20 menit, atau biaya tol Rp15.000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruas A→B memiliki jarak 12 km, waktu 20 menit, atau biaya tol Rp15.000.</p>
  <ul>
    <li>Jelaskan dampak memilih bobot waktu dibanding bobot jarak pada jam sibuk.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1B berfokus pada bobot jarak, waktu, dan biaya ruas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Simpul sumber, transit, dan tujuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan peran setiap simpul dalam keseimbangan pasokan-permintaan b_i.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul sumber, transit, dan tujuan: b_s &gt; 0; b_t &lt; 0; b_i = 0 (transit).</li>
    <li>Mengklasifikasikan peran setiap simpul dalam keseimbangan pasokan-permintaan b_i.</li>
    <li>Contoh acuan: Gudang A memasok +40 unit, kota B transit 0, toko C meminta -40 unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>b_s di atas  0; b_t di bawah  0; b_i = 0 (transit) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jumlah seluruh pasokan dan permintaan jaringan sama dengan nol (Σb_i = 0).</p>
  <ul>
    <li>Gunakan relasi b_s &gt; 0; b_t &lt; 0; b_i = 0 (transit) sesuai konteks simpul sumber, transit, dan tujuan.</li>
    <li>Jalankan langkah hitung: Pastikan jumlah seluruh pasokan dan permintaan jaringan sama dengan nol (Σb_i = 0).</li>
    <li>Uji silang hasil numerik terhadap contoh: Gudang A memasok +40 unit, kota B transit 0, toko C meminta -40 unit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Gudang A memasok +40 unit, kota B transit 0, toko C meminta -40 unit.</p>
  <ul>
    <li>Verifikasi keseimbangan bila terdapat dua gudang dan tiga toko.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1C berfokus pada simpul sumber, transit, dan tujuan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Lintasan (path) dan siklus (cycle)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rute sederhana tanpa simpul berulang dari perjalanan melingkar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lintasan (path) dan siklus (cycle): Path: v_0→v_1→...→v_k tanpa simpul ganda.</li>
    <li>Membedakan rute sederhana tanpa simpul berulang dari perjalanan melingkar.</li>
    <li>Contoh acuan: Rute A→B→D berbobot 12 + 18 = 30 km, lebih pendek dari A→C→D (20 + 15 = 35 km).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Path: v_0→v_1→...→v_k tanpa simpul ganda (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung panjang lintasan dengan menjumlahkan c_ij seluruh ruas yang dilalui.</p>
  <ul>
    <li>Gunakan relasi Path: v_0→v_1→...→v_k tanpa simpul ganda sesuai konteks lintasan (path) dan siklus (cycle).</li>
    <li>Jalankan langkah hitung: Hitung panjang lintasan dengan menjumlahkan c_ij seluruh ruas yang dilalui.</li>
    <li>Uji silang hasil numerik terhadap contoh: Rute A→B→D berbobot 12 + 18 = 30 km, lebih pendek dari A→C→D (20 + 15 = 35 km).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute A→B→D berbobot 12 + 18 = 30 km, lebih pendek dari A→C→D (20 + 15 = 35 km).</p>
  <ul>
    <li>Temukan satu siklus tertutup pada jaringan 4 simpul.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1D berfokus pada lintasan (path) dan siklus (cycle) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Ragam masalah optimasi jaringan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan rute terpendek, aliran maksimum, aliran biaya minimum, dan pohon rentang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ragam masalah optimasi jaringan: Shortest Path · Max Flow · Min-Cost Flow · MST.</li>
    <li>Memetakan rute terpendek, aliran maksimum, aliran biaya minimum, dan pohon rentang.</li>
    <li>Contoh acuan: Navigasi GPS memakai rute terpendek, sedangkan jaringan pipa air memakai aliran maksimum.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Shortest Path · Max Flow · Min-Cost Flow · MST (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih formulasi matematis sesuai tujuan operasional masalah.</p>
  <ul>
    <li>Gunakan relasi Shortest Path · Max Flow · Min-Cost Flow · MST sesuai konteks ragam masalah optimasi jaringan.</li>
    <li>Jalankan langkah hitung: Pilih formulasi matematis sesuai tujuan operasional masalah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Navigasi GPS memakai rute terpendek, sedangkan jaringan pipa air memakai aliran maksimum.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Navigasi GPS memakai rute terpendek, sedangkan jaringan pipa air memakai aliran maksimum.</p>
  <ul>
    <li>Tentukan model yang cocok untuk merancang kabel fiber terpendek antargedung.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 1E berfokus pada ragam masalah optimasi jaringan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 1E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Menyusun jaringan dari masalah nyata</h2></summary>

<p><strong>Catatan:</strong> Mengonversi deskripsi verbal logistik menjadi diagram graf dan tabel ruas terstruktur. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Identifikasi simpul dari daftar lokasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyaring titik asal, persimpangan, dan tujuan akhir dari cerita soal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi simpul dari daftar lokasi: Pemetaan entitas fisik → kode simpul 1..n.</li>
    <li>Menyaring titik asal, persimpangan, dan tujuan akhir dari cerita soal.</li>
    <li>Contoh acuan: Empat depot dan dua pasar menghasilkan 6 simpul utama pada jaringan distribusi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan entitas fisik → kode simpul 1..n (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label singkat S (sumber), T (tujuan), dan kode numerik/huruf pada titik transit.</p>
  <ul>
    <li>Gunakan relasi Pemetaan entitas fisik → kode simpul 1..n sesuai konteks identifikasi simpul dari daftar lokasi.</li>
    <li>Jalankan langkah hitung: Beri label singkat S (sumber), T (tujuan), dan kode numerik/huruf pada titik transit.</li>
    <li>Uji silang hasil numerik terhadap contoh: Empat depot dan dua pasar menghasilkan 6 simpul utama pada jaringan distribusi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Empat depot dan dua pasar menghasilkan 6 simpul utama pada jaringan distribusi.</p>
  <ul>
    <li>Daftar semua simpul relevan untuk rute bus kampus.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2A berfokus pada identifikasi simpul dari daftar lokasi tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan arah dan keterhubungan ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan ruas searah untuk jalan satu arah atau alur kronologis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan arah dan keterhubungan ruas: Ruas (i, j) ≠ (j, i) pada graf berarah.</li>
    <li>Menetapkan ruas searah untuk jalan satu arah atau alur kronologis.</li>
    <li>Contoh acuan: Jalan lingkar satu arah hanya mengizinkan busur A→B dan melarang B→A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruas (i, j) ≠ (j, i) pada graf berarah (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jalan terputus atau terlarang tidak digambar sebagai ruas aktif.</p>
  <ul>
    <li>Gunakan relasi Ruas (i, j) ≠ (j, i) pada graf berarah sesuai konteks menentukan arah dan keterhubungan ruas.</li>
    <li>Jalankan langkah hitung: Pastikan jalan terputus atau terlarang tidak digambar sebagai ruas aktif.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jalan lingkar satu arah hanya mengizinkan busur A→B dan melarang B→A.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalan lingkar satu arah hanya mengizinkan busur A→B dan melarang B→A.</p>
  <ul>
    <li>Kapan jalan dua arah perlu dipecah menjadi dua busur berlawanan?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2B berfokus pada menentukan arah dan keterhubungan ruas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengonversi batasan kapasitas menjadi u_ij</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat batas maksimum unit per periode yang diizinkan melintasi setiap ruas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengonversi batasan kapasitas menjadi u_ij: 0 ≤ x_ij ≤ u_ij.</li>
    <li>Mencatat batas maksimum unit per periode yang diizinkan melintasi setiap ruas.</li>
    <li>Contoh acuan: Jembatan B→D hanya mampu dilewati maksimal 25 truk/jam sehingga u_BD = 25.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>0 ≤ x_ij ≤ u_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis pasangan (bobot, kapasitas) pada tiap panah diagram.</p>
  <ul>
    <li>Gunakan relasi 0 ≤ x_ij ≤ u_ij sesuai konteks mengonversi batasan kapasitas menjadi u_ij.</li>
    <li>Jalankan langkah hitung: Tulis pasangan (bobot, kapasitas) pada tiap panah diagram.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jembatan B→D hanya mampu dilewati maksimal 25 truk/jam sehingga u_BD = 25.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jembatan B→D hanya mampu dilewati maksimal 25 truk/jam sehingga u_BD = 25.</p>
  <ul>
    <li>Bagaimana memodelkan batas kapasitas yang terletak di simpul (node split)?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2C berfokus pada mengonversi batasan kapasitas menjadi u_ij tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menyederhanakan simpul transit tidak relevan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus cabang buntu yang tidak berada di antara sumber dan tujuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyederhanakan simpul transit tidak relevan: Pangkas simpul berderajat 1 non-terminal.</li>
    <li>Menghapus cabang buntu yang tidak berada di antara sumber dan tujuan.</li>
    <li>Contoh acuan: Membuang dua gang buntu memangkas matriks dari 8 simpul menjadi 6 simpul bersih.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pangkas simpul berderajat 1 non-terminal (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek konektivitas akhir agar tidak ada tujuan terisolasi.</p>
  <ul>
    <li>Gunakan relasi Pangkas simpul berderajat 1 non-terminal sesuai konteks menyederhanakan simpul transit tidak relevan.</li>
    <li>Jalankan langkah hitung: Cek konektivitas akhir agar tidak ada tujuan terisolasi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Membuang dua gang buntu memangkas matriks dari 8 simpul menjadi 6 simpul bersih.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membuang dua gang buntu memangkas matriks dari 8 simpul menjadi 6 simpul bersih.</p>
  <ul>
    <li>Uji apakah pemangkasan mengubah panjang rute terpendek.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2D berfokus pada menyederhanakan simpul transit tidak relevan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Validasi diagram terhadap deskripsi soal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa silang seluruh angka jarak, arah panah, dan kapasitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi diagram terhadap deskripsi soal: Cek total ruas = jumlah kalimat koneksi.</li>
    <li>Memeriksa silang seluruh angka jarak, arah panah, dan kapasitas.</li>
    <li>Contoh acuan: Tujuh koneksi di teks cocok tepat dengan 7 pasangan (i,j) pada tabel ruas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek total ruas = jumlah kalimat koneksi (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Minta orang kedua membaca ulang diagram menjadi kalimat untuk uji ketepatan.</p>
  <ul>
    <li>Gunakan relasi Cek total ruas = jumlah kalimat koneksi sesuai konteks validasi diagram terhadap deskripsi soal.</li>
    <li>Jalankan langkah hitung: Minta orang kedua membaca ulang diagram menjadi kalimat untuk uji ketepatan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tujuh koneksi di teks cocok tepat dengan 7 pasangan (i,j) pada tabel ruas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tujuh koneksi di teks cocok tepat dengan 7 pasangan (i,j) pada tabel ruas.</p>
  <ul>
    <li>Lanjut ke algoritma lintasan terpendek di Bab 3.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 2E berfokus pada validasi diagram terhadap deskripsi soal tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 2E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Lintasan terpendek satu tujuan</h2></summary>

<p><strong>Catatan:</strong> Algoritma Dijkstra bertahap untuk bobot non-negatif dari satu simpul sumber ke satu tujuan. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Gagasan relaksasi label jarak d(j)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperbarui taksiran jarak terbaik ketika ditemukan jalur antara yang lebih pendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gagasan relaksasi label jarak d(j): Jika d(i) + c_ij &lt; d(j), maka d(j) = d(i) + c_ij.</li>
    <li>Memperbarui taksiran jarak terbaik ketika ditemukan jalur antara yang lebih pendek.</li>
    <li>Contoh acuan: Dari A (0) menuju B (∞) via ruas 6: perbarui label d(B) menjadi 6 dengan pendahulu A.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika d(i) + c_ij di bawah  d(j), maka d(j) = d(i) + c_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Awali d(s) = 0 dan seluruh d(v) = ∞.</p>
  <ul>
    <li>Gunakan relasi Jika d(i) + c_ij &lt; d(j), maka d(j) = d(i) + c_ij sesuai konteks gagasan relaksasi label jarak d(j).</li>
    <li>Jalankan langkah hitung: Awali d(s) = 0 dan seluruh d(v) = ∞.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dari A (0) menuju B (∞) via ruas 6: perbarui label d(B) menjadi 6 dengan pendahulu A.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari A (0) menuju B (∞) via ruas 6: perbarui label d(B) menjadi 6 dengan pendahulu A.</p>
  <ul>
    <li>Mengapa label awal semua simpul selain sumber wajib ∞?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3A berfokus pada gagasan relaksasi label jarak d(j) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Langkah iteratif algoritma Dijkstra</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengunci simpul berlabel sementara terkecil hingga simpul tujuan terkunci.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah iteratif algoritma Dijkstra: Pilih u = argmin d(v) dari simpul belum tetap.</li>
    <li>Mengunci simpul berlabel sementara terkecil hingga simpul tujuan terkunci.</li>
    <li>Contoh acuan: Jaringan 5 simpul (S→A:4, S→B:2, B→A:1, A→T:5, B→T:8) mengunci B(2), A(3), lalu T(8).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih u = argmin d(v) dari simpul belum tetap (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah u dikunci, relaksasi seluruh ruas keluar dari u.</p>
  <ul>
    <li>Gunakan relasi Pilih u = argmin d(v) dari simpul belum tetap sesuai konteks langkah iteratif algoritma dijkstra.</li>
    <li>Jalankan langkah hitung: Setelah u dikunci, relaksasi seluruh ruas keluar dari u.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jaringan 5 simpul (S→A:4, S→B:2, B→A:1, A→T:5, B→T:8) mengunci B(2), A(3), lalu T(8).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan 5 simpul (S→A:4, S→B:2, B→A:1, A→T:5, B→T:8) mengunci B(2), A(3), lalu T(8).</p>
  <ul>
    <li>Catat urutan penguncian simpul jika ruas B→T berubah menjadi 4.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3B berfokus pada langkah iteratif algoritma dijkstra tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Melacak balik rute optimal (backtracking)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merekam penunjuk simpul pendahulu pred(j) untuk menyusun urutan kota terbaik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Melacak balik rute optimal (backtracking): Rute dibaca mundur dari T → ... → S.</li>
    <li>Merekam penunjuk simpul pendahulu pred(j) untuk menyusun urutan kota terbaik.</li>
    <li>Contoh acuan: Dari tabel pendahulu T←A←B←S, rute terpendek adalah S→B→A→T dengan jarak 2+1+5 = 8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rute dibaca mundur dari T → ... → S (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti pred(v) secara berulang hingga kembali ke simpul asal S.</p>
  <ul>
    <li>Gunakan relasi Rute dibaca mundur dari T → ... → S sesuai konteks melacak balik rute optimal (backtracking).</li>
    <li>Jalankan langkah hitung: Ikuti pred(v) secara berulang hingga kembali ke simpul asal S.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dari tabel pendahulu T←A←B←S, rute terpendek adalah S→B→A→T dengan jarak 2+1+5 = 8.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari tabel pendahulu T←A←B←S, rute terpendek adalah S→B→A→T dengan jarak 2+1+5 = 8.</p>
  <ul>
    <li>Mengapa satu jarak minimum bisa memiliki lebih dari satu lintasan optimal?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3C berfokus pada melacak balik rute optimal (backtracking) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Syarat wajib bobot non-negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan Dijkstra gagal jika terdapat ruas berbobot negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat wajib bobot non-negatif: Syarat sah: c_ij ≥ 0 untuk semua (i,j).</li>
    <li>Membuktikan Dijkstra gagal jika terdapat ruas berbobot negatif.</li>
    <li>Contoh acuan: Ruas C→B berbobot -5 dapat membuat simpul B yang sudah terkunci sebenarnya masih bisa lebih pendek.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah: c_ij ≥ 0 untuk semua (i,j) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan algoritma Bellman-Ford apabila bobot negatif tidak terhindarkan.</p>
  <ul>
    <li>Gunakan relasi Syarat sah: c_ij ≥ 0 untuk semua (i,j) sesuai konteks syarat wajib bobot non-negatif.</li>
    <li>Jalankan langkah hitung: Gunakan algoritma Bellman-Ford apabila bobot negatif tidak terhindarkan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ruas C→B berbobot -5 dapat membuat simpul B yang sudah terkunci sebenarnya masih bisa lebih pendek.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruas C→B berbobot -5 dapat membuat simpul B yang sudah terkunci sebenarnya masih bisa lebih pendek.</p>
  <ul>
    <li>Berikan contoh nyata masalah rute yang memuat nilai negatif (misal insentif/subsidi).</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3D berfokus pada syarat wajib bobot non-negatif tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Kompleksitas komputasi Dijkstra</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alasan algoritma ini cepat bahkan pada peta jalan jutaan simpul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompleksitas komputasi Dijkstra: O(n^2) dasar; O((m+n) log n) dengan heap.</li>
    <li>Memahami alasan algoritma ini cepat bahkan pada peta jalan jutaan simpul.</li>
    <li>Contoh acuan: Pada 10 simpul, Dijkstra cukup belasan pembaruan dibanding ratusan permutasi rute.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>O(n^2) dasar; O((m+n) log n) dengan heap (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pertumbuhan operasi terhadap pencarian kasar semua kombinasi lintasan.</p>
  <ul>
    <li>Gunakan relasi O(n^2) dasar; O((m+n) log n) dengan heap sesuai konteks kompleksitas komputasi dijkstra.</li>
    <li>Jalankan langkah hitung: Bandingkan pertumbuhan operasi terhadap pencarian kasar semua kombinasi lintasan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pada 10 simpul, Dijkstra cukup belasan pembaruan dibanding ratusan permutasi rute.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 10 simpul, Dijkstra cukup belasan pembaruan dibanding ratusan permutasi rute.</p>
  <ul>
    <li>Lanjut ke pohon lintasan terpendek ke semua tujuan di Bab 4.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 3E berfokus pada kompleksitas komputasi dijkstra tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 3E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Lintasan terpendek ke semua tujuan</h2></summary>

<p><strong>Catatan:</strong> Membentuk pohon lintasan terpendek (SPT) satu-ke-semua serta matriks semua-pasangan. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Pohon lintasan terpendek (SPT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan Dijkstra hingga seluruh simpul terjangkau terkunci permanen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pohon lintasan terpendek (SPT): SPT memiliki tepat (n - 1) ruas pada graf terhubung.</li>
    <li>Menjalankan Dijkstra hingga seluruh simpul terjangkau terkunci permanen.</li>
    <li>Contoh acuan: Dari gudang pusat S, SPT menghubungkan 4 cabang dengan jarak optimal [2, 3, 6, 8].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>SPT memiliki tepat (n - 1) ruas pada graf terhubung (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil seluruh ruas (pred(v), v) untuk menggambar SPT.</p>
  <ul>
    <li>Gunakan relasi SPT memiliki tepat (n - 1) ruas pada graf terhubung sesuai konteks pohon lintasan terpendek (spt).</li>
    <li>Jalankan langkah hitung: Ambil seluruh ruas (pred(v), v) untuk menggambar SPT.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dari gudang pusat S, SPT menghubungkan 4 cabang dengan jarak optimal [2, 3, 6, 8].</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari gudang pusat S, SPT menghubungkan 4 cabang dengan jarak optimal [2, 3, 6, 8].</p>
  <ul>
    <li>Buktikan tidak pernah ada siklus di dalam SPT.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4A berfokus pada pohon lintasan terpendek (spt) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Prinsip optimalitas sublintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan setiap bagian dari rute terpendek juga merupakan rute terpendek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip optimalitas sublintasan: Jika S→...→u→...→T optimal, maka S→...→u optimal.</li>
    <li>Membuktikan setiap bagian dari rute terpendek juga merupakan rute terpendek.</li>
    <li>Contoh acuan: Jika S→B→A→T terpendek (8), maka S→B→A pasti terpendek ke A (3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika S→...→u→...→T optimal, maka S→...→u optimal (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip ini untuk menghindari perhitungan ulang segmen sama.</p>
  <ul>
    <li>Gunakan relasi Jika S→...→u→...→T optimal, maka S→...→u optimal sesuai konteks prinsip optimalitas sublintasan.</li>
    <li>Jalankan langkah hitung: Gunakan prinsip ini untuk menghindari perhitungan ulang segmen sama.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika S→B→A→T terpendek (8), maka S→B→A pasti terpendek ke A (3).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika S→B→A→T terpendek (8), maka S→B→A pasti terpendek ke A (3).</p>
  <ul>
    <li>Bagaimana prinsip ini mendasari pemrograman dinamis?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4B berfokus pada prinsip optimalitas sublintasan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Gagasan algoritma Floyd-Warshall</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jarak terpendek antara seluruh pasangan simpul (i, j) serentak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gagasan algoritma Floyd-Warshall: D_ij^{(k)} = min(D_ij^{(k-1)}, D_ik^{(k-1)} + D_kj^{(k-1)}).</li>
    <li>Menghitung jarak terpendek antara seluruh pasangan simpul (i, j) serentak.</li>
    <li>Contoh acuan: Pada 3 simpul (A→B=10, A→C=3, C→B=4), melewati k=C memangkas jarak A→B menjadi 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D_ij^{(k)} = min(D_ij^{(k-1)}, D_ik^{(k-1)} + D_kj^{(k-1)}) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap simpul k = 1..n sebagai perantara yang mungkin memperpendek jarak.</p>
  <ul>
    <li>Gunakan relasi D_ij^{(k)} = min(D_ij^{(k-1)}, D_ik^{(k-1)} + D_kj^{(k-1)}) sesuai konteks gagasan algoritma floyd-warshall.</li>
    <li>Jalankan langkah hitung: Uji setiap simpul k = 1..n sebagai perantara yang mungkin memperpendek jarak.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pada 3 simpul (A→B=10, A→C=3, C→B=4), melewati k=C memangkas jarak A→B menjadi 7.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 3 simpul (A→B=10, A→C=3, C→B=4), melewati k=C memangkas jarak A→B menjadi 7.</p>
  <ul>
    <li>Lengkapi satu iterasi penuh pada matriks 3×3.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4C berfokus pada gagasan algoritma floyd-warshall tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Membaca tabel asal-tujuan (OD matrix)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan jarak minimum dari setiap kota i ke kota j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membaca tabel asal-tujuan (OD matrix): Sel (i, j) menyimpan d*(i, j).</li>
    <li>Menyusun ringkasan jarak minimum dari setiap kota i ke kota j.</li>
    <li>Contoh acuan: Matriks 4 kota memudahkan penentuan lokasi depot paling tengah (median graf).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sel (i, j) menyimpan d*(i, j) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa simetri sel (i, j) = (j, i) pada jaringan dua arah.</p>
  <ul>
    <li>Gunakan relasi Sel (i, j) menyimpan d*(i, j) sesuai konteks membaca tabel asal-tujuan (od matrix).</li>
    <li>Jalankan langkah hitung: Periksa simetri sel (i, j) = (j, i) pada jaringan dua arah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Matriks 4 kota memudahkan penentuan lokasi depot paling tengah (median graf).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Matriks 4 kota memudahkan penentuan lokasi depot paling tengah (median graf).</p>
  <ul>
    <li>Bagaimana mencari simpul dengan jarak terjauh terkecil (pusat graf)?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4D berfokus pada membaca tabel asal-tujuan (od matrix) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Memilih SPT vs Floyd-Warshall</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi menjalankan satu-ke-semua berulang vs semua-pasangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memilih SPT vs Floyd-Warshall: Satu sumber → Dijkstra; Semua pasangan padat → Floyd.</li>
    <li>Membandingkan efisiensi menjalankan satu-ke-semua berulang vs semua-pasangan.</li>
    <li>Contoh acuan: Untuk satu gudang pusat cukup jalankan Dijkstra sekali, bukan Floyd-Warshall O(n^3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu sumber → Dijkstra; Semua pasangan padat → Floyd (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perkiraan operasi berdasarkan nilai n dan m.</p>
  <ul>
    <li>Gunakan relasi Satu sumber → Dijkstra; Semua pasangan padat → Floyd sesuai konteks memilih spt vs floyd-warshall.</li>
    <li>Jalankan langkah hitung: Hitung perkiraan operasi berdasarkan nilai n dan m.</li>
    <li>Uji silang hasil numerik terhadap contoh: Untuk satu gudang pusat cukup jalankan Dijkstra sekali, bukan Floyd-Warshall O(n^3).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satu gudang pusat cukup jalankan Dijkstra sekali, bukan Floyd-Warshall O(n^3).</p>
  <ul>
    <li>Lanjut ke bobot waktu tempuh pada Bab 5.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 4E berfokus pada memilih spt vs floyd-warshall tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 4E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Lintasan terpendek dengan bobot waktu</h2></summary>

<p><strong>Catatan:</strong> Optimasi rute berbasis durasi tempuh, kemacetan, dan jendela waktu pengiriman. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Mengubah kecepatan dan jarak ke waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung bobot menit t_ij = d_ij / v_ij untuk tiap segmen jalan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah kecepatan dan jarak ke waktu: t_ij = (jarak km / kecepatan km/jam) × 60.</li>
    <li>Menghitung bobot menit t_ij = d_ij / v_ij untuk tiap segmen jalan.</li>
    <li>Contoh acuan: Ruas 10 km kecepatan 40 km/jam berbobot 15 menit, dibanding tol 14 km kecepatan 70 km/jam (12 menit).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_ij = (jarak km / kecepatan km/jam) × 60 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kecepatan rata-rata aktual ruas, bukan batas kecepatan maksimum.</p>
  <ul>
    <li>Gunakan relasi t_ij = (jarak km / kecepatan km/jam) × 60 sesuai konteks mengubah kecepatan dan jarak ke waktu.</li>
    <li>Jalankan langkah hitung: Gunakan kecepatan rata-rata aktual ruas, bukan batas kecepatan maksimum.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ruas 10 km kecepatan 40 km/jam berbobot 15 menit, dibanding tol 14 km kecepatan 70 km/jam (12 menit).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruas 10 km kecepatan 40 km/jam berbobot 15 menit, dibanding tol 14 km kecepatan 70 km/jam (12 menit).</p>
  <ul>
    <li>Mana yang lebih cepat meski jarak fisiknya lebih jauh?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5A berfokus pada mengubah kecepatan dan jarak ke waktu tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menambahkan waktu tunggu persimpangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan penalti lampu merah atau antrean gerbang tol ke bobot ruas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan waktu tunggu persimpangan: t_total = t_jalan + t_tunggu.</li>
    <li>Memasukkan penalti lampu merah atau antrean gerbang tol ke bobot ruas.</li>
    <li>Contoh acuan: Jalur kota 15 menit + 8 lampu merah (8 menit) berbobot total 23 menit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_total = t_jalan + t_tunggu (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat t_tunggu secara konsisten agar tidak terhitung dua kali di simpul.</p>
  <ul>
    <li>Gunakan relasi t_total = t_jalan + t_tunggu sesuai konteks menambahkan waktu tunggu persimpangan.</li>
    <li>Jalankan langkah hitung: Catat t_tunggu secara konsisten agar tidak terhitung dua kali di simpul.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jalur kota 15 menit + 8 lampu merah (8 menit) berbobot total 23 menit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur kota 15 menit + 8 lampu merah (8 menit) berbobot total 23 menit.</p>
  <ul>
    <li>Bagaimana memodelkan waktu belok kanan yang lebih lama dari lurus?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5B berfokus pada menambahkan waktu tunggu persimpangan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan rute terpendek jarak vs waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan dua kriteria bobot berbeda sering melahirkan rute optimal berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan rute terpendek jarak vs waktu: argmin Σ d_ij ≠ argmin Σ t_ij.</li>
    <li>Menunjukkan dua kriteria bobot berbeda sering melahirkan rute optimal berbeda.</li>
    <li>Contoh acuan: Jalur tol lebih panjang 4 km namun memangkas waktu tempuh 11 menit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>argmin Σ d_ij ≠ argmin Σ t_ij (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan Dijkstra dua kali: satu memakai jarak, satu memakai waktu.</p>
  <ul>
    <li>Gunakan relasi argmin Σ d_ij ≠ argmin Σ t_ij sesuai konteks perbandingan rute terpendek jarak vs waktu.</li>
    <li>Jalankan langkah hitung: Selesaikan Dijkstra dua kali: satu memakai jarak, satu memakai waktu.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jalur tol lebih panjang 4 km namun memangkas waktu tempuh 11 menit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur tol lebih panjang 4 km namun memangkas waktu tempuh 11 menit.</p>
  <ul>
    <li>Kapan perusahaan kurir memprioritaskan waktu daripada jarak?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5C berfokus pada perbandingan rute terpendek jarak vs waktu tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Jaringan waktu bergantung jam (time-dependent)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali pergeseran bobot t_ij(τ) antara jam sibuk pagi dan malam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jaringan waktu bergantung jam (time-dependent): Bobot ruas menjadi fungsi waktu keberangkatan τ.</li>
    <li>Mengenali pergeseran bobot t_ij(τ) antara jam sibuk pagi dan malam.</li>
    <li>Contoh acuan: Pada jam 07.30, ruas arteri pusat melambat dari 10 menit menjadi 28 menit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bobot ruas menjadi fungsi waktu keberangkatan τ (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil pada dua tabel waktu: normal dan jam puncak.</p>
  <ul>
    <li>Gunakan relasi Bobot ruas menjadi fungsi waktu keberangkatan τ sesuai konteks jaringan waktu bergantung jam (time-dependent).</li>
    <li>Jalankan langkah hitung: Bandingkan hasil pada dua tabel waktu: normal dan jam puncak.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pada jam 07.30, ruas arteri pusat melambat dari 10 menit menjadi 28 menit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jam 07.30, ruas arteri pusat melambat dari 10 menit menjadi 28 menit.</p>
  <ul>
    <li>Apakah rute tercepat jam 05.00 tetap optimal pada jam 17.00?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5D berfokus pada jaringan waktu bergantung jam (time-dependent) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi ketepatan waktu SLA pengiriman</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah waktu rute tercepat masih memenuhi tenggat pelanggan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi ketepatan waktu SLA pengiriman: T_rute ≤ T_SLA.</li>
    <li>Memeriksa apakah waktu rute tercepat masih memenuhi tenggat pelanggan.</li>
    <li>Contoh acuan: Rute tercepat 42 menit dengan buffer 15% (48,3 menit) aman untuk SLA 60 menit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_rute ≤ T_SLA (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan margin buffer 10%–15% untuk gangguan cuaca atau jalan.</p>
  <ul>
    <li>Gunakan relasi T_rute ≤ T_SLA sesuai konteks evaluasi ketepatan waktu sla pengiriman.</li>
    <li>Jalankan langkah hitung: Tambahkan margin buffer 10%–15% untuk gangguan cuaca atau jalan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Rute tercepat 42 menit dengan buffer 15% (48,3 menit) aman untuk SLA 60 menit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute tercepat 42 menit dengan buffer 15% (48,3 menit) aman untuk SLA 60 menit.</p>
  <ul>
    <li>Lanjut ke bobot biaya berbeda pada Bab 6.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 5E berfokus pada evaluasi ketepatan waktu sla pengiriman tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 5E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Lintasan terpendek dengan biaya berbeda</h2></summary>

<p><strong>Catatan:</strong> Pemodelan biaya bahan bakar, tol, perawatan, dan fungsi biaya gabungan dalam pemilihan rute. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Komponen biaya variabel per kilometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung biaya BBM dan keausan ban sebanding dengan jarak tempuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen biaya variabel per kilometer: c_bbm = (d_ij / efisiensi) × harga_BBM.</li>
    <li>Menghitung biaya BBM dan keausan ban sebanding dengan jarak tempuh.</li>
    <li>Contoh acuan: Jarak 40 km pada 10 km/L dan BBM Rp10.000/L berbiaya Rp40.000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c_bbm = (d_ij / efisiensi) × harga_BBM (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seragamkan seluruh komponen ke satuan rupiah per perjalanan.</p>
  <ul>
    <li>Gunakan relasi c_bbm = (d_ij / efisiensi) × harga_BBM sesuai konteks komponen biaya variabel per kilometer.</li>
    <li>Jalankan langkah hitung: Seragamkan seluruh komponen ke satuan rupiah per perjalanan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jarak 40 km pada 10 km/L dan BBM Rp10.000/L berbiaya Rp40.000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jarak 40 km pada 10 km/L dan BBM Rp10.000/L berbiaya Rp40.000.</p>
  <ul>
    <li>Hitung biaya BBM bila rute tol lebih panjang 6 km namun lebih irit 12 km/L.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6A berfokus pada komponen biaya variabel per kilometer tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menambahkan tarif tol dan retribusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan biaya tetap ruas ke dalam bobot total c_ij.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menambahkan tarif tol dan retribusi: c_ij = c_bbm,ij + tarif_tol,ij.</li>
    <li>Memasukkan biaya tetap ruas ke dalam bobot total c_ij.</li>
    <li>Contoh acuan: Tol menghemat 15 menit namun menambah tarif Rp25.000 per lintasan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>c_ij = c_bbm,ij + tarif_tol,ij (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tarif tol sesuai golongan kendaraan yang dioperasikan.</p>
  <ul>
    <li>Gunakan relasi c_ij = c_bbm,ij + tarif_tol,ij sesuai konteks menambahkan tarif tol dan retribusi.</li>
    <li>Jalankan langkah hitung: Pastikan tarif tol sesuai golongan kendaraan yang dioperasikan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tol menghemat 15 menit namun menambah tarif Rp25.000 per lintasan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tol menghemat 15 menit namun menambah tarif Rp25.000 per lintasan.</p>
  <ul>
    <li>Kapan nilai penghematan waktu lebih besar dari tarif tol?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6B berfokus pada menambahkan tarif tol dan retribusi tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Bobot komposit (biaya + nilai waktu)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan rupiah dan menit memakai nilai waktu α (Rp/menit).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bobot komposit (biaya + nilai waktu): w_ij = c_ij + α · t_ij.</li>
    <li>Menggabungkan rupiah dan menit memakai nilai waktu α (Rp/menit).</li>
    <li>Contoh acuan: Dengan α = Rp1.000/menit, penghematan 15 menit bernilai Rp15.000 — masih di bawah tol Rp25.000.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>w_ij = c_ij + α · t_ij (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan α dari upah pengemudi ditambah biaya depresiasi armada per menit.</p>
  <ul>
    <li>Gunakan relasi w_ij = c_ij + α · t_ij sesuai konteks bobot komposit (biaya + nilai waktu).</li>
    <li>Jalankan langkah hitung: Tetapkan α dari upah pengemudi ditambah biaya depresiasi armada per menit.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dengan α = Rp1.000/menit, penghematan 15 menit bernilai Rp15.000 — masih di bawah tol Rp25.000.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan α = Rp1.000/menit, penghematan 15 menit bernilai Rp15.000 — masih di bawah tol Rp25.000.</p>
  <ul>
    <li>Cari nilai α titik impas agar jalur tol menjadi pilihan optimal.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6C berfokus pada bobot komposit (biaya + nilai waktu) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung batas biaya maksimum (budget path)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari rute tercepat dengan syarat total biaya tidak melebihi plafon B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung batas biaya maksimum (budget path): min Σ t_ij  dengan syarat  Σ c_ij ≤ B.</li>
    <li>Mencari rute tercepat dengan syarat total biaya tidak melebihi plafon B.</li>
    <li>Contoh acuan: Jika anggaran perjalanan Rp50.000, rute tol Rp65.000 otomatis gugur meski tercepat.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>min Σ t_ij  dengan syarat  Σ c_ij ≤ B (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saring rute yang melampaui anggaran sebelum memilih waktu tercepat.</p>
  <ul>
    <li>Gunakan relasi min Σ t_ij  dengan syarat  Σ c_ij ≤ B sesuai konteks menghitung batas biaya maksimum (budget path).</li>
    <li>Jalankan langkah hitung: Saring rute yang melampaui anggaran sebelum memilih waktu tercepat.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika anggaran perjalanan Rp50.000, rute tol Rp65.000 otomatis gugur meski tercepat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika anggaran perjalanan Rp50.000, rute tol Rp65.000 otomatis gugur meski tercepat.</p>
  <ul>
    <li>Bagaimana menyusun urutan alternatif rute bila anggaran diperlonggar Rp20.000?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6D berfokus pada menghitung batas biaya maksimum (budget path) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan trade-off biaya versus waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kurva pilihan efisien (Pareto frontier) antarrute.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan trade-off biaya versus waktu: Rute Pareto: tidak ada rute lain lebih cepat dan lebih murah.</li>
    <li>Memetakan kurva pilihan efisien (Pareto frontier) antarrute.</li>
    <li>Contoh acuan: Tiga rute non-terdominasi memudahkan pemilihan sesuai urgensi paket.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rute Pareto: tidak ada rute lain lebih cepat dan lebih murah (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus rute terdominasi untuk menyederhanakan keputusan manajer.</p>
  <ul>
    <li>Gunakan relasi Rute Pareto: tidak ada rute lain lebih cepat dan lebih murah sesuai konteks ringkasan trade-off biaya versus waktu.</li>
    <li>Jalankan langkah hitung: Hapus rute terdominasi untuk menyederhanakan keputusan manajer.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tiga rute non-terdominasi memudahkan pemilihan sesuai urgensi paket.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga rute non-terdominasi memudahkan pemilihan sesuai urgensi paket.</p>
  <ul>
    <li>Lanjut ke rute terpendek berulang di Bab 7.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 6E berfokus pada ringkasan trade-off biaya versus waktu tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 6E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Lintasan terpendek berulang</h2></summary>

<p><strong>Catatan:</strong> Menangani banyak perjalanan berurutan, pembaruan bobot dinamis, dan rute alternatif k-terpendek. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Mencari rute kedua terbaik (second-shortest path)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan jalur cadangan dengan memblokir satu ruas optimal secara bergantian.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari rute kedua terbaik (second-shortest path): Blokir tiap ruas pada P* lalu jalankan ulang Dijkstra.</li>
    <li>Menyiapkan jalur cadangan dengan memblokir satu ruas optimal secara bergantian.</li>
    <li>Contoh acuan: Jika rute utama S→B→A→T (8) terganggu di B→A, alternatif terbaik S→A→T berjarak 9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Blokir tiap ruas pada P* lalu jalankan ulang Dijkstra (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih rute cadangan terpendek dari semua hasil pemblokiran.</p>
  <ul>
    <li>Gunakan relasi Blokir tiap ruas pada P* lalu jalankan ulang Dijkstra sesuai konteks mencari rute kedua terbaik (second-shortest path).</li>
    <li>Jalankan langkah hitung: Pilih rute cadangan terpendek dari semua hasil pemblokiran.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jika rute utama S→B→A→T (8) terganggu di B→A, alternatif terbaik S→A→T berjarak 9.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rute utama S→B→A→T (8) terganggu di B→A, alternatif terbaik S→A→T berjarak 9.</p>
  <ul>
    <li>Mengapa penting memiliki rute kedua saat terjadi kecelakaan?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7A berfokus pada mencari rute kedua terbaik (second-shortest path) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Penjadwalan rute pulang-pergi asimetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rute berangkat dan rute kembali pada jalan satu arah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjadwalan rute pulang-pergi asimetris: Total PP = d*(S, T) + d*(T, S).</li>
    <li>Membedakan rute berangkat dan rute kembali pada jalan satu arah.</li>
    <li>Contoh acuan: Berangkat S→T berjarak 8 km, pulang T→S harus memutar sejauh 11 km (total 19 km).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total PP = d*(S, T) + d*(T, S) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan Dijkstra terpisah dari T menuju S jika graf berarah.</p>
  <ul>
    <li>Gunakan relasi Total PP = d*(S, T) + d*(T, S) sesuai konteks penjadwalan rute pulang-pergi asimetris.</li>
    <li>Jalankan langkah hitung: Jalankan Dijkstra terpisah dari T menuju S jika graf berarah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Berangkat S→T berjarak 8 km, pulang T→S harus memutar sejauh 11 km (total 19 km).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Berangkat S→T berjarak 8 km, pulang T→S harus memutar sejauh 11 km (total 19 km).</p>
  <ul>
    <li>Kapan jarak pulang-pergi tepat 2 × d*(S, T)?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7B berfokus pada penjadwalan rute pulang-pergi asimetris tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Pembaruan lokal setelah gangguan ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi simpul mana saja yang labelnya perlu dihitung ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembaruan lokal setelah gangguan ruas: Tandai ulang hanya subpohon terdampak ruas rusak.</li>
    <li>Mengidentifikasi simpul mana saja yang labelnya perlu dihitung ulang.</li>
    <li>Contoh acuan: Penutupan jembatan pinggir kota hanya mengubah jalur menuju 2 dari 20 simpul.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tandai ulang hanya subpohon terdampak ruas rusak (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari mengulang seluruh kota bila hanya satu jalan pinggir terputus.</p>
  <ul>
    <li>Gunakan relasi Tandai ulang hanya subpohon terdampak ruas rusak sesuai konteks pembaruan lokal setelah gangguan ruas.</li>
    <li>Jalankan langkah hitung: Hindari mengulang seluruh kota bila hanya satu jalan pinggir terputus.</li>
    <li>Uji silang hasil numerik terhadap contoh: Penutupan jembatan pinggir kota hanya mengubah jalur menuju 2 dari 20 simpul.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penutupan jembatan pinggir kota hanya mengubah jalur menuju 2 dari 20 simpul.</p>
  <ul>
    <li>Sebutkan kondisi saat seluruh pohon perlu dibangun ulang.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7C berfokus pada pembaruan lokal setelah gangguan ruas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menjaga beban lalu lintas pada rute berulang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari seluruh armada menumpuk di satu jalan terpendek yang sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menjaga beban lalu lintas pada rute berulang: Bagilah armada ke 2–3 rute mendekati optimal.</li>
    <li>Menghindari seluruh armada menumpuk di satu jalan terpendek yang sama.</li>
    <li>Contoh acuan: Mengirim 50 truk lewat satu jalan lokal memicu macet; membagi 30/20 menjaga kelancaran.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagilah armada ke 2–3 rute mendekati optimal (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Amati kenaikan waktu tempuh bila volume melebihi kapasitas ruas.</p>
  <ul>
    <li>Gunakan relasi Bagilah armada ke 2–3 rute mendekati optimal sesuai konteks menjaga beban lalu lintas pada rute berulang.</li>
    <li>Jalankan langkah hitung: Amati kenaikan waktu tempuh bila volume melebihi kapasitas ruas.</li>
    <li>Uji silang hasil numerik terhadap contoh: Mengirim 50 truk lewat satu jalan lokal memicu macet; membagi 30/20 menjaga kelancaran.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengirim 50 truk lewat satu jalan lokal memicu macet; membagi 30/20 menjaga kelancaran.</p>
  <ul>
    <li>Mengapa pendekatan ini mengantar langsung ke konsep kapasitas di Bab 8?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7D berfokus pada menjaga beban lalu lintas pada rute berulang tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Transisi dari jarak menuju kapasitas ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyiapkan kerangka jaringan berkapasitas pada bab berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transisi dari jarak menuju kapasitas ruas: Jarak (Bab 3–7) → Kapasitas (Bab 8–9).</li>
    <li>Menyiapkan kerangka jaringan berkapasitas pada bab berikutnya.</li>
    <li>Contoh acuan: Rute terpendek hanya layak bila kapasitasnya cukup menampung volume pengiriman.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak (Bab 3–7) → Kapasitas (Bab 8–9) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan batas atas u_ij pada setiap ruas.</p>
  <ul>
    <li>Gunakan relasi Jarak (Bab 3–7) → Kapasitas (Bab 8–9) sesuai konteks transisi dari jarak menuju kapasitas ruas.</li>
    <li>Jalankan langkah hitung: Tambahkan batas atas u_ij pada setiap ruas.</li>
    <li>Uji silang hasil numerik terhadap contoh: Rute terpendek hanya layak bila kapasitasnya cukup menampung volume pengiriman.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute terpendek hanya layak bila kapasitasnya cukup menampung volume pengiriman.</p>
  <ul>
    <li>Lanjut ke jaringan berkapasitas di Bab 8.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 7E berfokus pada transisi dari jarak menuju kapasitas ruas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 7E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Jaringan berkapasitas</h2></summary>

<p><strong>Catatan:</strong> Konsep batas aliran ruas u_ij, hambatan leher botol (bottleneck), dan jaringan multi-rute. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Pengertian kapasitas ruas u_ij</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas maksimum unit barang/kendaraan/data yang diizinkan melintas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian kapasitas ruas u_ij: 0 ≤ x_ij ≤ u_ij.</li>
    <li>Menetapkan batas maksimum unit barang/kendaraan/data yang diizinkan melintas.</li>
    <li>Contoh acuan: Pipa A→B berkapasitas u = 15 liter/detik tidak boleh dialiri 18 liter/detik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>0 ≤ x_ij ≤ u_ij (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satuan laju aliran seragam (misal unit/jam atau truk/hari).</p>
  <ul>
    <li>Gunakan relasi 0 ≤ x_ij ≤ u_ij sesuai konteks pengertian kapasitas ruas u_ij.</li>
    <li>Jalankan langkah hitung: Gunakan satuan laju aliran seragam (misal unit/jam atau truk/hari).</li>
    <li>Uji silang hasil numerik terhadap contoh: Pipa A→B berkapasitas u = 15 liter/detik tidak boleh dialiri 18 liter/detik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pipa A→B berkapasitas u = 15 liter/detik tidak boleh dialiri 18 liter/detik.</p>
  <ul>
    <li>Berikan contoh batasan kapasitas pada jaringan telekomunikasi.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8A berfokus pada pengertian kapasitas ruas u_ij tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menemukan bottleneck satu lintasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung aliran maksimum satu jalur sebagai kapasitas ruas terkecil sepanjang jalur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menemukan bottleneck satu lintasan: Cap(P) = min_{(i,j) ∈ P} u_ij.</li>
    <li>Menghitung aliran maksimum satu jalur sebagai kapasitas ruas terkecil sepanjang jalur.</li>
    <li>Contoh acuan: Rute S→A(20)→B(12)→T(18) memiliki kapasitas leher botol tepat 12 unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cap(P) = min_{(i,j) ∈ P} u_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri seluruh ruas dari sumber ke tujuan dan ambil angka terendah.</p>
  <ul>
    <li>Gunakan relasi Cap(P) = min_{(i,j) ∈ P} u_ij sesuai konteks menemukan bottleneck satu lintasan.</li>
    <li>Jalankan langkah hitung: Telusuri seluruh ruas dari sumber ke tujuan dan ambil angka terendah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Rute S→A(20)→B(12)→T(18) memiliki kapasitas leher botol tepat 12 unit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute S→A(20)→B(12)→T(18) memiliki kapasitas leher botol tepat 12 unit.</p>
  <ul>
    <li>Mengapa melebarkan ruas S→A menjadi 30 tidak menaikkan kapasitas rute ini?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8B berfokus pada menemukan bottleneck satu lintasan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Kapasitas sisa (residual capacity)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ruang kosong tersisa pada ruas setelah sebagian aliran x_ij terisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas sisa (residual capacity): r_ij = u_ij - x_ij.</li>
    <li>Menghitung ruang kosong tersisa pada ruas setelah sebagian aliran x_ij terisi.</li>
    <li>Contoh acuan: Ruas u=20 yang sudah terisi aliran x=12 menyisakan kapasitas r=8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_ij = u_ij - x_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbarui sisa kapasitas setiap kali sebuah pengiriman dialokasikan.</p>
  <ul>
    <li>Gunakan relasi r_ij = u_ij - x_ij sesuai konteks kapasitas sisa (residual capacity).</li>
    <li>Jalankan langkah hitung: Perbarui sisa kapasitas setiap kali sebuah pengiriman dialokasikan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ruas u=20 yang sudah terisi aliran x=12 menyisakan kapasitas r=8.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruas u=20 yang sudah terisi aliran x=12 menyisakan kapasitas r=8.</p>
  <ul>
    <li>Bila r_ij = 0, apa arti operasionalnya bagi rute tersebut?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8C berfokus pada kapasitas sisa (residual capacity) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Membagi pengiriman ke beberapa rute</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari pelanggaran kapasitas dengan memecah volume total ke dua lintasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membagi pengiriman ke beberapa rute: x_total = Σ x(P_k).</li>
    <li>Menghindari pelanggaran kapasitas dengan memecah volume total ke dua lintasan.</li>
    <li>Contoh acuan: Volume 18 unit dikirim 12 lewat rute A (penuh) dan 6 lewat rute B (u=10).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>x_total = Σ x(P_k) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasikan rute terpendek hingga penuh, lalu pindah ke rute terbaik berikutnya.</p>
  <ul>
    <li>Gunakan relasi x_total = Σ x(P_k) sesuai konteks membagi pengiriman ke beberapa rute.</li>
    <li>Jalankan langkah hitung: Alokasikan rute terpendek hingga penuh, lalu pindah ke rute terbaik berikutnya.</li>
    <li>Uji silang hasil numerik terhadap contoh: Volume 18 unit dikirim 12 lewat rute A (penuh) dan 6 lewat rute B (u=10).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Volume 18 unit dikirim 12 lewat rute A (penuh) dan 6 lewat rute B (u=10).</p>
  <ul>
    <li>Hitung sisa kapasitas pada rute B sesudah alokasi tersebut.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8D berfokus pada membagi pengiriman ke beberapa rute tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Hukum kekekalan aliran di simpul transit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan total aliran masuk tepat sama dengan total aliran keluar di tiap simpul tengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum kekekalan aliran di simpul transit: Σ x_in = Σ x_out (untuk i ≠ s, t).</li>
    <li>Memastikan total aliran masuk tepat sama dengan total aliran keluar di tiap simpul tengah.</li>
    <li>Contoh acuan: Simpul B menerima 12 masuk dan wajib menyalurkan tepat 12 keluar (tanpa tumpukan).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ x_in = Σ x_out (untuk i ≠ s, t) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi keseimbangan simpul sebelum menyatakan rencana aliran sah.</p>
  <ul>
    <li>Gunakan relasi Σ x_in = Σ x_out (untuk i ≠ s, t) sesuai konteks hukum kekekalan aliran di simpul transit.</li>
    <li>Jalankan langkah hitung: Verifikasi keseimbangan simpul sebelum menyatakan rencana aliran sah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Simpul B menerima 12 masuk dan wajib menyalurkan tepat 12 keluar (tanpa tumpukan).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Simpul B menerima 12 masuk dan wajib menyalurkan tepat 12 keluar (tanpa tumpukan).</p>
  <ul>
    <li>Lanjut ke pemeriksaan kelayakan rute di Bab 9.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 8E berfokus pada hukum kekekalan aliran di simpul transit tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 8E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Memeriksa kelayakan rute</h2></summary>

<p><strong>Catatan:</strong> Tiga syarat uji kelayakan rencana aliran jaringan dan deteksi pelanggaran kapasitas. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>.</p>

  <details>
  <summary><h3>A. Uji batas non-negatif dan kapasitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa setiap ruas memenuhi 0 ≤ x_ij ≤ u_ij.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji batas non-negatif dan kapasitas: Tidak ada ruas melampaui u_ij.</li>
    <li>Memeriksa setiap ruas memenuhi 0 ≤ x_ij ≤ u_ij.</li>
    <li>Contoh acuan: Rencana x_AB = 14 pada u_AB = 12 dinyatakan tidak layak (kelebihan 2 unit).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada ruas melampaui u_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai warna merah tiap ruas dengan selisih (u_ij - x_ij) bernilai negatif.</p>
  <ul>
    <li>Gunakan relasi Tidak ada ruas melampaui u_ij sesuai konteks uji batas non-negatif dan kapasitas.</li>
    <li>Jalankan langkah hitung: Tandai warna merah tiap ruas dengan selisih (u_ij - x_ij) bernilai negatif.</li>
    <li>Uji silang hasil numerik terhadap contoh: Rencana x_AB = 14 pada u_AB = 12 dinyatakan tidak layak (kelebihan 2 unit).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rencana x_AB = 14 pada u_AB = 12 dinyatakan tidak layak (kelebihan 2 unit).</p>
  <ul>
    <li>Berapa unit yang harus dialihkan ke jalur alternatif?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9A berfokus pada uji batas non-negatif dan kapasitas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Uji keseimbangan simpul transit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan tidak ada barang hilang atau muncul mendadak di simpul tengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji keseimbangan simpul transit: Δ_i = Σ x_masuk - Σ x_keluar = 0.</li>
    <li>Memastikan tidak ada barang hilang atau muncul mendadak di simpul tengah.</li>
    <li>Contoh acuan: Simpul B menerima 10 dan mengirim 8 (Δ=+2) menandakan kesalahan penjadwalan 2 unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ_i = Σ x_masuk - Σ x_keluar = 0 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih Δ_i pada setiap simpul transit.</p>
  <ul>
    <li>Gunakan relasi Δ_i = Σ x_masuk - Σ x_keluar = 0 sesuai konteks uji keseimbangan simpul transit.</li>
    <li>Jalankan langkah hitung: Hitung selisih Δ_i pada setiap simpul transit.</li>
    <li>Uji silang hasil numerik terhadap contoh: Simpul B menerima 10 dan mengirim 8 (Δ=+2) menandakan kesalahan penjadwalan 2 unit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Simpul B menerima 10 dan mengirim 8 (Δ=+2) menandakan kesalahan penjadwalan 2 unit.</p>
  <ul>
    <li>Di mana tumpukan 2 unit itu biasanya tersembunyi?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9B berfokus pada uji keseimbangan simpul transit tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Uji pemenuhan pasokan dan permintaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi total aliran keluar sumber tepat sama dengan aliran masuk tujuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pemenuhan pasokan dan permintaan: Σ x_keluar(S) = Σ x_masuk(T) = V.</li>
    <li>Memverifikasi total aliran keluar sumber tepat sama dengan aliran masuk tujuan.</li>
    <li>Contoh acuan: Gudang mengirim 30 unit, pasar menerima 28 unit berarti ada selisih 2 unit bocor.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ x_keluar(S) = Σ x_masuk(T) = V (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh permintaan pelanggan terpenuhi tanpa kekurangan.</p>
  <ul>
    <li>Gunakan relasi Σ x_keluar(S) = Σ x_masuk(T) = V sesuai konteks uji pemenuhan pasokan dan permintaan.</li>
    <li>Jalankan langkah hitung: Pastikan seluruh permintaan pelanggan terpenuhi tanpa kekurangan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Gudang mengirim 30 unit, pasar menerima 28 unit berarti ada selisih 2 unit bocor.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Gudang mengirim 30 unit, pasar menerima 28 unit berarti ada selisih 2 unit bocor.</p>
  <ul>
    <li>Gabungkan uji A, B, dan C menjadi satu daftar periksa.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9C berfokus pada uji pemenuhan pasokan dan permintaan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung margin keamanan kapasitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan persentase utilisasi x_ij / u_ij untuk mencegah kemacetan puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung margin keamanan kapasitas: Utilisasi = x_ij / u_ij × 100%.</li>
    <li>Menentukan persentase utilisasi x_ij / u_ij untuk mencegah kemacetan puncak.</li>
    <li>Contoh acuan: Ruas u=20 dengan aliran x=18 (90%) tergolong rawan penuh saat permintaan melonjak.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Utilisasi = x_ij / u_ij × 100% (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Usahakan utilisasi harian di bawah 85% agar tersedia ruang cadangan.</p>
  <ul>
    <li>Gunakan relasi Utilisasi = x_ij / u_ij × 100% sesuai konteks menghitung margin keamanan kapasitas.</li>
    <li>Jalankan langkah hitung: Usahakan utilisasi harian di bawah 85% agar tersedia ruang cadangan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ruas u=20 dengan aliran x=18 (90%) tergolong rawan penuh saat permintaan melonjak.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ruas u=20 dengan aliran x=18 (90%) tergolong rawan penuh saat permintaan melonjak.</p>
  <ul>
    <li>Hitung sisa unit sebelum ruas mencapai batas 85%.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9D berfokus pada menghitung margin keamanan kapasitas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa validasi rencana rute</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat cek cepat sebelum instruksi jalan diserahkan ke lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa validasi rencana rute: Kapasitas · Kekekalan · Total V · Utilisasi.</li>
    <li>Merangkum empat cek cepat sebelum instruksi jalan diserahkan ke lapangan.</li>
    <li>Contoh acuan: Rencana yang lolos keempat cek siap dieksekusi tanpa hambatan kapasitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas · Kekekalan · Total V · Utilisasi (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan daftar periksa tiap kali rute berubah.</p>
  <ul>
    <li>Gunakan relasi Kapasitas · Kekekalan · Total V · Utilisasi sesuai konteks daftar periksa validasi rencana rute.</li>
    <li>Jalankan langkah hitung: Jalankan daftar periksa tiap kali rute berubah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Rencana yang lolos keempat cek siap dieksekusi tanpa hambatan kapasitas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rencana yang lolos keempat cek siap dieksekusi tanpa hambatan kapasitas.</p>
  <ul>
    <li>Lanjut ke penyusunan tabel jarak antarsimpul di Bab 10.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 9E berfokus pada daftar periksa validasi rencana rute tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 9E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel jarak antarsimpul</h2></summary>

<p><strong>Catatan:</strong> Merancang matriks ketetanggaan, tabel daftar ruas (edge list), dan konversi cepat. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Matriks ketetanggaan berbobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel n×n dengan bobot c_ij di sel (i,j) dan ∞ bila tak terhubung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks ketetanggaan berbobot: A[i][i] = 0; A[i][j] = c_ij atau ∞.</li>
    <li>Menyusun tabel n×n dengan bobot c_ij di sel (i,j) dan ∞ bila tak terhubung.</li>
    <li>Contoh acuan: Jaringan 4 kota rapi tergambar dalam 16 sel dengan diagonal bernilai nol.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>A[i][i] = 0; A[i][j] = c_ij atau ∞ (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan matriks untuk jaringan padat berukuran kecil hingga sedang.</p>
  <ul>
    <li>Gunakan relasi A[i][i] = 0; A[i][j] = c_ij atau ∞ sesuai konteks matriks ketetanggaan berbobot.</li>
    <li>Jalankan langkah hitung: Gunakan matriks untuk jaringan padat berukuran kecil hingga sedang.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jaringan 4 kota rapi tergambar dalam 16 sel dengan diagonal bernilai nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan 4 kota rapi tergambar dalam 16 sel dengan diagonal bernilai nol.</p>
  <ul>
    <li>Mengapa diagonal utama selalu bernilai 0?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10A berfokus pada matriks ketetanggaan berbobot tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Format tabel daftar ruas (edge list)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merekam kolom Asal, Tujuan, Bobot, dan Kapasitas secara hemat ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format tabel daftar ruas (edge list): Baris = (i, j, c_ij, u_ij).</li>
    <li>Merekam kolom Asal, Tujuan, Bobot, dan Kapasitas secara hemat ruang.</li>
    <li>Contoh acuan: Tujuh ruas jaringan 5 kota cukup 7 baris, jauh lebih ringkas dari matriks 25 sel.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baris = (i, j, c_ij, u_ij) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan edge list pada spreadsheet/Solver untuk jaringan ber-simpul banyak.</p>
  <ul>
    <li>Gunakan relasi Baris = (i, j, c_ij, u_ij) sesuai konteks format tabel daftar ruas (edge list).</li>
    <li>Jalankan langkah hitung: Gunakan edge list pada spreadsheet/Solver untuk jaringan ber-simpul banyak.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tujuh ruas jaringan 5 kota cukup 7 baris, jauh lebih ringkas dari matriks 25 sel.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tujuh ruas jaringan 5 kota cukup 7 baris, jauh lebih ringkas dari matriks 25 sel.</p>
  <ul>
    <li>Ubah satu contoh matriks 3×3 ke bentuk edge list.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10B berfokus pada format tabel daftar ruas (edge list) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali matriks simetris vs asimetris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa apakah arah balik memiliki bobot sama dengan arah pergi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengenali matriks simetris vs asimetris: Simetris: c_ij = c_ji.</li>
    <li>Memeriksa apakah arah balik memiliki bobot sama dengan arah pergi.</li>
    <li>Contoh acuan: Jarak fisik jalan dua arah biasanya simetris, tetapi waktu tempuh jam sibuk sering asimetris.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simetris: c_ij = c_ji (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waspadai tanjakan/jalan searah yang membuat matriks tidak simetris.</p>
  <ul>
    <li>Gunakan relasi Simetris: c_ij = c_ji sesuai konteks mengenali matriks simetris vs asimetris.</li>
    <li>Jalankan langkah hitung: Waspadai tanjakan/jalan searah yang membuat matriks tidak simetris.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jarak fisik jalan dua arah biasanya simetris, tetapi waktu tempuh jam sibuk sering asimetris.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jarak fisik jalan dua arah biasanya simetris, tetapi waktu tempuh jam sibuk sering asimetris.</p>
  <ul>
    <li>Berikan satu contoh lain jaringan yang selalu asimetris.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10C berfokus pada mengenali matriks simetris vs asimetris tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung kepadatan jaringan (density)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur rasio jumlah ruas aktif terhadap maksimum pasangan simpul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung kepadatan jaringan (density): Density = m / [n(n - 1)].</li>
    <li>Mengukur rasio jumlah ruas aktif terhadap maksimum pasangan simpul.</li>
    <li>Contoh acuan: Graf 5 simpul dengan 8 ruas berarah memiliki kepadatan 8/20 = 40%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Density = m / [n(n - 1)] (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kepadatan untuk memilih struktur penyimpanan data yang tepat.</p>
  <ul>
    <li>Gunakan relasi Density = m / [n(n - 1)] sesuai konteks menghitung kepadatan jaringan (density).</li>
    <li>Jalankan langkah hitung: Gunakan kepadatan untuk memilih struktur penyimpanan data yang tepat.</li>
    <li>Uji silang hasil numerik terhadap contoh: Graf 5 simpul dengan 8 ruas berarah memiliki kepadatan 8/20 = 40%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Graf 5 simpul dengan 8 ruas berarah memiliki kepadatan 8/20 = 40%.</p>
  <ul>
    <li>Apakah peta jalan raya suatu negara tergolong padat atau jarang?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10D berfokus pada menghitung kepadatan jaringan (density) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Validasi silang tabel dan diagram</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan setiap entri di tabel muncul tepat satu kali di gambar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Validasi silang tabel dan diagram: Cek derajat simpul &amp; total baris = m.</li>
    <li>Memastikan setiap entri di tabel muncul tepat satu kali di gambar.</li>
    <li>Contoh acuan: Jumlah panah keluar tiap simpul di diagram harus cocok dengan hitungan baris edge list.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek derajat simpul &amp; total baris = m (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 10 sebelum mengaudit kesalahan umum di Bab 11.</p>
  <ul>
    <li>Gunakan relasi Cek derajat simpul &amp; total baris = m sesuai konteks validasi silang tabel dan diagram.</li>
    <li>Jalankan langkah hitung: Tutup Bab 10 sebelum mengaudit kesalahan umum di Bab 11.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jumlah panah keluar tiap simpul di diagram harus cocok dengan hitungan baris edge list.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jumlah panah keluar tiap simpul di diagram harus cocok dengan hitungan baris edge list.</p>
  <ul>
    <li>Lanjut ke enam kesalahan umum model jaringan di Bab 11.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 10E berfokus pada validasi silang tabel dan diagram tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 10E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum model jaringan</h2></summary>

<p><strong>Catatan:</strong> Enam kekeliruan teknis paling sering terjadi saat memodelkan dan menyelesaikan masalah jaringan. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Mengira rute tersingkat pasti optimal secara waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan jebakan mengabaikan kemacetan dan kecepatan ruas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengira rute tersingkat pasti optimal secara waktu: Cek satuan bobot sebelum optimasi.</li>
    <li>Menunjukkan jebakan mengabaikan kemacetan dan kecepatan ruas.</li>
    <li>Contoh acuan: Rute 8 km macet (40 menit) kalah jauh dibanding jalur 12 km lancar (18 menit).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek satuan bobot sebelum optimasi (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan waktu tempuh aktual bila sasaran adalah kecepatan tiba.</p>
  <ul>
    <li>Gunakan relasi Cek satuan bobot sebelum optimasi sesuai konteks mengira rute tersingkat pasti optimal secara waktu.</li>
    <li>Jalankan langkah hitung: Gunakan waktu tempuh aktual bila sasaran adalah kecepatan tiba.</li>
    <li>Uji silang hasil numerik terhadap contoh: Rute 8 km macet (40 menit) kalah jauh dibanding jalur 12 km lancar (18 menit).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute 8 km macet (40 menit) kalah jauh dibanding jalur 12 km lancar (18 menit).</p>
  <ul>
    <li>Berikan satu contoh lain saat dua kriteria menghasilkan pemenang berbeda.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11A berfokus pada mengira rute tersingkat pasti optimal secara waktu tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Lupa arah panah pada jalan satu arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah solusi mustahil yang melanggar rambu lalu lintas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lupa arah panah pada jalan satu arah: Graf berarah: (i,j) bukan berarti (j,i).</li>
    <li>Mencegah solusi mustahil yang melanggar rambu lalu lintas.</li>
    <li>Contoh acuan: Menganggap S→A bolak-balik padahal satu arah membatalkan seluruh rute pulang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf berarah: (i,j) bukan berarti (j,i) (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau tanda panah saat melakukan backtracking dari tujuan ke asal.</p>
  <ul>
    <li>Gunakan relasi Graf berarah: (i,j) bukan berarti (j,i) sesuai konteks lupa arah panah pada jalan satu arah.</li>
    <li>Jalankan langkah hitung: Tinjau tanda panah saat melakukan backtracking dari tujuan ke asal.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menganggap S→A bolak-balik padahal satu arah membatalkan seluruh rute pulang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menganggap S→A bolak-balik padahal satu arah membatalkan seluruh rute pulang.</p>
  <ul>
    <li>Cek arah semua panah pada tabel OD matrix asimetris.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11B berfokus pada lupa arah panah pada jalan satu arah tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan Dijkstra pada bobot negatif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari hasil suboptimal akibat mengunci simpul terlalu cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggunakan Dijkstra pada bobot negatif: Bobot negatif → gunakan Bellman-Ford.</li>
    <li>Menghindari hasil suboptimal akibat mengunci simpul terlalu cepat.</li>
    <li>Contoh acuan: Satu ruas berbobot -4 dapat mengoreksi jarak yang sudah dianggap final oleh Dijkstra.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bobot negatif → gunakan Bellman-Ford (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa nilai minimum seluruh c_ij sebelum menjalankan Dijkstra.</p>
  <ul>
    <li>Gunakan relasi Bobot negatif → gunakan Bellman-Ford sesuai konteks menggunakan dijkstra pada bobot negatif.</li>
    <li>Jalankan langkah hitung: Periksa nilai minimum seluruh c_ij sebelum menjalankan Dijkstra.</li>
    <li>Uji silang hasil numerik terhadap contoh: Satu ruas berbobot -4 dapat mengoreksi jarak yang sudah dianggap final oleh Dijkstra.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu ruas berbobot -4 dapat mengoreksi jarak yang sudah dianggap final oleh Dijkstra.</p>
  <ul>
    <li>Sebutkan gejala siklus negatif pada model biaya.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11C berfokus pada menggunakan dijkstra pada bobot negatif tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan kapasitas bottleneck</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari rencana pengiriman yang melebihi batas fisik jembatan atau pipa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengabaikan kapasitas bottleneck: Bandingkan aliran rencana dengan min(u_ij).</li>
    <li>Menghindari rencana pengiriman yang melebihi batas fisik jembatan atau pipa.</li>
    <li>Contoh acuan: Mengirim 20 truk lewat jembatan berbatas 12 truk membuat rencana gagal di lapangan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan aliran rencana dengan min(u_ij) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa residual r_ij = u_ij - x_ij ≥ 0.</p>
  <ul>
    <li>Gunakan relasi Bandingkan aliran rencana dengan min(u_ij) sesuai konteks mengabaikan kapasitas bottleneck.</li>
    <li>Jalankan langkah hitung: Selalu periksa residual r_ij = u_ij - x_ij ≥ 0.</li>
    <li>Uji silang hasil numerik terhadap contoh: Mengirim 20 truk lewat jembatan berbatas 12 truk membuat rencana gagal di lapangan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengirim 20 truk lewat jembatan berbatas 12 truk membuat rencana gagal di lapangan.</p>
  <ul>
    <li>Hitung kelebihan beban pada ruas paling sempit.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11D berfokus pada mengabaikan kapasitas bottleneck tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Melanggar kekekalan aliran di simpul transit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah ketidaksinkronan masuk-keluar di titik persimpangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Melanggar kekekalan aliran di simpul transit: Σ x_in = Σ x_out wajib nol selisih.</li>
    <li>Mencegah ketidaksinkronan masuk-keluar di titik persimpangan.</li>
    <li>Contoh acuan: Selisih 3 unit di simpul transit menyebabkan perhitungan biaya ikut meleset.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Σ x_in = Σ x_out wajib nol selisih (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit seluruh simpul non-terminal setelah menetapkan aliran.</p>
  <ul>
    <li>Gunakan relasi Σ x_in = Σ x_out wajib nol selisih sesuai konteks melanggar kekekalan aliran di simpul transit.</li>
    <li>Jalankan langkah hitung: Audit seluruh simpul non-terminal setelah menetapkan aliran.</li>
    <li>Uji silang hasil numerik terhadap contoh: Selisih 3 unit di simpul transit menyebabkan perhitungan biaya ikut meleset.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Selisih 3 unit di simpul transit menyebabkan perhitungan biaya ikut meleset.</p>
  <ul>
    <li>Tambahkan kolom audit saldo di lembar spreadsheet.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11E berfokus pada melanggar kekekalan aliran di simpul transit tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>F. Mencampur satuan kilometer, menit, dan rupiah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga konsistensi dimensi bobot di setiap ruas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencampur satuan kilometer, menit, dan rupiah: Semua c_ij wajib satu satuan sama.</li>
    <li>Menjaga konsistensi dimensi bobot di setiap ruas.</li>
    <li>Contoh acuan: Menjumlahkan 10 km + 15 menit menghasilkan angka 25 tanpa makna fisik.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua c_ij wajib satu satuan sama (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi dulu melalui nilai waktu α sebelum menjumlahkan.</p>
  <ul>
    <li>Gunakan relasi Semua c_ij wajib satu satuan sama sesuai konteks mencampur satuan kilometer, menit, dan rupiah.</li>
    <li>Jalankan langkah hitung: Konversi dulu melalui nilai waktu α sebelum menjumlahkan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menjumlahkan 10 km + 15 menit menghasilkan angka 25 tanpa makna fisik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjumlahkan 10 km + 15 menit menghasilkan angka 25 tanpa makna fisik.</p>
  <ul>
    <li>Lanjut ke latihan rute terpendek di Bab 12.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 11F berfokus pada mencampur satuan kilometer, menit, dan rupiah tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 11F terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan rute terpendek</h2></summary>

<p><strong>Catatan:</strong> Latihan iterasi Dijkstra 5 simpul, pelacakan balik, dan pembandingan rute alternatif. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Iterasi Dijkstra graf 5 simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan S→A(4), S→B(2), B→A(1), A→T(5), B→T(8).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Iterasi Dijkstra graf 5 simpul: Mulai d(S)=0; kunci terkecil tiap tahap.</li>
    <li>Menyelesaikan S→A(4), S→B(2), B→A(1), A→T(5), B→T(8).</li>
    <li>Contoh acuan: Urutan kunci: S(0), B(2), A(3), T(8). Rute optimal: S→B→A→T (jarak 8).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mulai d(S)=0; kunci terkecil tiap tahap (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pembaruan label di setiap iterasi hingga T terkunci.</p>
  <ul>
    <li>Gunakan relasi Mulai d(S)=0; kunci terkecil tiap tahap sesuai konteks iterasi dijkstra graf 5 simpul.</li>
    <li>Jalankan langkah hitung: Catat pembaruan label di setiap iterasi hingga T terkunci.</li>
    <li>Uji silang hasil numerik terhadap contoh: Urutan kunci: S(0), B(2), A(3), T(8). Rute optimal: S→B→A→T (jarak 8).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Urutan kunci: S(0), B(2), A(3), T(8). Rute optimal: S→B→A→T (jarak 8).</p>
  <ul>
    <li>Ulangi bila bobot B→A naik dari 1 menjadi 4.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12A berfokus pada iterasi dijkstra graf 5 simpul tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menyusun tabel pendahulu pred(v)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencatat asal label terbaik untuk tiap simpul di latihan 12A.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyusun tabel pendahulu pred(v): pred(B)=S, pred(A)=B, pred(T)=A.</li>
    <li>Mencatat asal label terbaik untuk tiap simpul di latihan 12A.</li>
    <li>Contoh acuan: Jejak balik T←A←B←S mengonfirmasi urutan lintasan S→B→A→T.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>pred(B)=S, pred(A)=B, pred(T)=A (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak mundur dari T sampai kembali ke S.</p>
  <ul>
    <li>Gunakan relasi pred(B)=S, pred(A)=B, pred(T)=A sesuai konteks menyusun tabel pendahulu pred(v).</li>
    <li>Jalankan langkah hitung: Lacak mundur dari T sampai kembali ke S.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jejak balik T←A←B←S mengonfirmasi urutan lintasan S→B→A→T.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jejak balik T←A←B←S mengonfirmasi urutan lintasan S→B→A→T.</p>
  <ul>
    <li>Apakah ada ikatan (tie) jika B→T bernilai 6?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12B berfokus pada menyusun tabel pendahulu pred(v) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Latihan satu-ke-semua (SPT)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil seluruh cabang jarak optimal dari S ke semua simpul lainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan satu-ke-semua (SPT): Jarak SPT = {S:0, B:2, A:3, T:8}.</li>
    <li>Mengambil seluruh cabang jarak optimal dari S ke semua simpul lainnya.</li>
    <li>Contoh acuan: SPT berisi 3 ruas untuk 4 simpul utama dengan total bobot ruas 2+1+5 = 8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak SPT = {S:0, B:2, A:3, T:8} (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar ulang hanya ruas terpilih sebagai pohon SPT.</p>
  <ul>
    <li>Gunakan relasi Jarak SPT = {S:0, B:2, A:3, T:8} sesuai konteks latihan satu-ke-semua (spt).</li>
    <li>Jalankan langkah hitung: Gambar ulang hanya ruas terpilih sebagai pohon SPT.</li>
    <li>Uji silang hasil numerik terhadap contoh: SPT berisi 3 ruas untuk 4 simpul utama dengan total bobot ruas 2+1+5 = 8.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>SPT berisi 3 ruas untuk 4 simpul utama dengan total bobot ruas 2+1+5 = 8.</p>
  <ul>
    <li>Hitung selisih total jarak bila dibandingkan memakai jalur langsung S→A dan B→T.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12C berfokus pada latihan satu-ke-semua (spt) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Latihan rute kedua terbaik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memblokir ruas B→A pada soal 12A lalu menjalankan ulang Dijkstra.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Latihan rute kedua terbaik: Cari min lintasan tanpa ruas (B,A).</li>
    <li>Memblokir ruas B→A pada soal 12A lalu menjalankan ulang Dijkstra.</li>
    <li>Contoh acuan: Tanpa B→A, rute terbaik menjadi S→A→T berjarak 4+5 = 9 (+1 km).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cari min lintasan tanpa ruas (B,A) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jarak rute kedua terhadap jarak optimal 8.</p>
  <ul>
    <li>Gunakan relasi Cari min lintasan tanpa ruas (B,A) sesuai konteks latihan rute kedua terbaik.</li>
    <li>Jalankan langkah hitung: Bandingkan jarak rute kedua terhadap jarak optimal 8.</li>
    <li>Uji silang hasil numerik terhadap contoh: Tanpa B→A, rute terbaik menjadi S→A→T berjarak 4+5 = 9 (+1 km).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa B→A, rute terbaik menjadi S→A→T berjarak 4+5 = 9 (+1 km).</p>
  <ul>
    <li>Berapa persen selisih rute kedua terhadap rute utama?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12D berfokus pada latihan rute kedua terbaik tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Audit kunci Bab 12</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa setiap label d(j) memenuhi d(j) ≤ d(i) + c_ij.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kunci Bab 12: Uji ketaksamaan segitiga pada semua ruas.</li>
    <li>Memverifikasi bahwa setiap label d(j) memenuhi d(j) ≤ d(i) + c_ij.</li>
    <li>Contoh acuan: Seluruh 5 ruas pada soal 12A lolos uji d(j) ≤ d(i) + c_ij.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji ketaksamaan segitiga pada semua ruas (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak boleh ada satu pun ruas melanggar kondisi optimalitas.</p>
  <ul>
    <li>Gunakan relasi Uji ketaksamaan segitiga pada semua ruas sesuai konteks audit kunci bab 12.</li>
    <li>Jalankan langkah hitung: Tidak boleh ada satu pun ruas melanggar kondisi optimalitas.</li>
    <li>Uji silang hasil numerik terhadap contoh: Seluruh 5 ruas pada soal 12A lolos uji d(j) ≤ d(i) + c_ij.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 5 ruas pada soal 12A lolos uji d(j) ≤ d(i) + c_ij.</p>
  <ul>
    <li>Lanjut ke latihan jaringan berkapasitas di Bab 13.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 12E berfokus pada audit kunci bab 12 tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 12E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan jaringan berkapasitas</h2></summary>

<p><strong>Catatan:</strong> Latihan menentukan bottleneck, menghitung sisa kapasitas, dan memecah aliran multi-rute. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>.</p>

  <details>
  <summary><h3>A. Mencari kapasitas bottleneck jalur tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan arus maksimum pada rute S→A(15)→B(9)→T(14).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari kapasitas bottleneck jalur tunggal: Cap = min(15, 9, 14).</li>
    <li>Menentukan arus maksimum pada rute S→A(15)→B(9)→T(14).</li>
    <li>Contoh acuan: Bottleneck berada di A→B sehingga kapasitas jalur tepat 9 unit/jam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cap = min(15, 9, 14) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai ruas tersempit sebagai target pelebaran prioritas.</p>
  <ul>
    <li>Gunakan relasi Cap = min(15, 9, 14) sesuai konteks mencari kapasitas bottleneck jalur tunggal.</li>
    <li>Jalankan langkah hitung: Tandai ruas tersempit sebagai target pelebaran prioritas.</li>
    <li>Uji silang hasil numerik terhadap contoh: Bottleneck berada di A→B sehingga kapasitas jalur tepat 9 unit/jam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Bottleneck berada di A→B sehingga kapasitas jalur tepat 9 unit/jam.</p>
  <ul>
    <li>Jika A→B diperlebar menjadi 16, di mana bottleneck berpindah?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13A berfokus pada mencari kapasitas bottleneck jalur tunggal tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung sisa kapasitas sesudah alokasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalokasikan 6 unit ke rute S→A(15)→B(9)→T(14).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung sisa kapasitas sesudah alokasi: r_ij = u_ij - 6.</li>
    <li>Mengalokasikan 6 unit ke rute S→A(15)→B(9)→T(14).</li>
    <li>Contoh acuan: Kapasitas sisa menjadi S→A(9), A→B(3), dan B→T(8).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>r_ij = u_ij - 6 (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbarui ketiga nilai ruas pada diagram residual.</p>
  <ul>
    <li>Gunakan relasi r_ij = u_ij - 6 sesuai konteks menghitung sisa kapasitas sesudah alokasi.</li>
    <li>Jalankan langkah hitung: Perbarui ketiga nilai ruas pada diagram residual.</li>
    <li>Uji silang hasil numerik terhadap contoh: Kapasitas sisa menjadi S→A(9), A→B(3), dan B→T(8).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kapasitas sisa menjadi S→A(9), A→B(3), dan B→T(8).</p>
  <ul>
    <li>Berapa unit maksimum lagi yang masih bisa melewati jalur ini?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13B berfokus pada menghitung sisa kapasitas sesudah alokasi tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Memecah pengiriman 14 unit ke dua rute</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai rute 1 (u=9) dan rute 2 (u=8) secara berurutan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Memecah pengiriman 14 unit ke dua rute: 9 lewat Rute 1 + 5 lewat Rute 2 = 14.</li>
    <li>Memakai rute 1 (u=9) dan rute 2 (u=8) secara berurutan.</li>
    <li>Contoh acuan: Setelah alokasi 14 unit, Rute 1 penuh (r=0) dan Rute 2 menyisakan r=3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>9 lewat Rute 1 + 5 lewat Rute 2 = 14 (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua rute tidak berbagi ruas bottleneck sama.</p>
  <ul>
    <li>Gunakan relasi 9 lewat Rute 1 + 5 lewat Rute 2 = 14 sesuai konteks memecah pengiriman 14 unit ke dua rute.</li>
    <li>Jalankan langkah hitung: Pastikan kedua rute tidak berbagi ruas bottleneck sama.</li>
    <li>Uji silang hasil numerik terhadap contoh: Setelah alokasi 14 unit, Rute 1 penuh (r=0) dan Rute 2 menyisakan r=3.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah alokasi 14 unit, Rute 1 penuh (r=0) dan Rute 2 menyisakan r=3.</p>
  <ul>
    <li>Uji kelayakan bila permintaan naik menjadi 18 unit.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13C berfokus pada memecah pengiriman 14 unit ke dua rute tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Audit kekekalan aliran 4 simpul</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi Σ x_in = Σ x_out pada simpul transit A dan B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kekekalan aliran 4 simpul: Δ_A = 0 dan Δ_B = 0.</li>
    <li>Memverifikasi Σ x_in = Σ x_out pada simpul transit A dan B.</li>
    <li>Contoh acuan: Total keluar S = 14 tepat sama dengan total masuk T = 14.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Δ_A = 0 dan Δ_B = 0 (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan semua aliran keluar sumber dan bandingkan terhadap masuk tujuan.</p>
  <ul>
    <li>Gunakan relasi Δ_A = 0 dan Δ_B = 0 sesuai konteks audit kekekalan aliran 4 simpul.</li>
    <li>Jalankan langkah hitung: Jumlahkan semua aliran keluar sumber dan bandingkan terhadap masuk tujuan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Total keluar S = 14 tepat sama dengan total masuk T = 14.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Total keluar S = 14 tepat sama dengan total masuk T = 14.</p>
  <ul>
    <li>Lakukan koreksi jika ditemukan selisih 1 unit di simpul A.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13D berfokus pada audit kekekalan aliran 4 simpul tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Audit kunci Bab 13</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh hasil batas kapasitas dan kelayakan pengiriman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit kunci Bab 13: 0 ≤ x_ij ≤ u_ij di seluruh ruas.</li>
    <li>Merangkum seluruh hasil batas kapasitas dan kelayakan pengiriman.</li>
    <li>Contoh acuan: Keempat latihan Bab 13 terverifikasi tanpa pelanggaran kapasitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>0 ≤ x_ij ≤ u_ij di seluruh ruas (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 13 sebelum masuk ke soal cerita pengiriman di Bab 14.</p>
  <ul>
    <li>Gunakan relasi 0 ≤ x_ij ≤ u_ij di seluruh ruas sesuai konteks audit kunci bab 13.</li>
    <li>Jalankan langkah hitung: Tutup Bab 13 sebelum masuk ke soal cerita pengiriman di Bab 14.</li>
    <li>Uji silang hasil numerik terhadap contoh: Keempat latihan Bab 13 terverifikasi tanpa pelanggaran kapasitas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Keempat latihan Bab 13 terverifikasi tanpa pelanggaran kapasitas.</p>
  <ul>
    <li>Lanjut ke soal cerita rute pengiriman di Bab 14.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 13E berfokus pada audit kunci bab 13 tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 13E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita rute pengiriman</h2></summary>

<p><strong>Catatan:</strong> Aplikasi langsung model jarak dan kapasitas ke skenario distribusi barang antarkota. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Pengiriman paket ekspres vs reguler</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih rute tercepat untuk ekspres dan termurah untuk reguler.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengiriman paket ekspres vs reguler: Ekspres: min Σ t_ij ; Reguler: min Σ c_ij.</li>
    <li>Memilih rute tercepat untuk ekspres dan termurah untuk reguler.</li>
    <li>Contoh acuan: Ekspres lewat tol 28 menit (Rp35.000); reguler lewat arteri 46 menit (Rp15.000).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspres: min Σ t_ij ; Reguler: min Σ c_ij (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan kedua kasus memakai bobot berbeda pada graf sama.</p>
  <ul>
    <li>Gunakan relasi Ekspres: min Σ t_ij ; Reguler: min Σ c_ij sesuai konteks pengiriman paket ekspres vs reguler.</li>
    <li>Jalankan langkah hitung: Selesaikan kedua kasus memakai bobot berbeda pada graf sama.</li>
    <li>Uji silang hasil numerik terhadap contoh: Ekspres lewat tol 28 menit (Rp35.000); reguler lewat arteri 46 menit (Rp15.000).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Ekspres lewat tol 28 menit (Rp35.000); reguler lewat arteri 46 menit (Rp15.000).</p>
  <ul>
    <li>Kapan keduanya bisa digabung ke satu truk?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14A berfokus pada pengiriman paket ekspres vs reguler tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Rencana pengiriman saat satu jalan ditutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalihkan distribusi armada akibat perbaikan jembatan di jalur utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rencana pengiriman saat satu jalan ditutup: Hapus ruas rusak → hitung ulang.</li>
    <li>Mengalihkan distribusi armada akibat perbaikan jembatan di jalur utama.</li>
    <li>Contoh acuan: Penutupan jembatan memindahkan aliran ke jalur lingkar yang menambah jarak 7 km.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hapus ruas rusak → hitung ulang (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah rute cadangan mampu menampung seluruh volume harian.</p>
  <ul>
    <li>Gunakan relasi Hapus ruas rusak → hitung ulang sesuai konteks rencana pengiriman saat satu jalan ditutup.</li>
    <li>Jalankan langkah hitung: Cek apakah rute cadangan mampu menampung seluruh volume harian.</li>
    <li>Uji silang hasil numerik terhadap contoh: Penutupan jembatan memindahkan aliran ke jalur lingkar yang menambah jarak 7 km.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penutupan jembatan memindahkan aliran ke jalur lingkar yang menambah jarak 7 km.</p>
  <ul>
    <li>Hitung tambahan biaya BBM per hari untuk 20 truk.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14B berfokus pada rencana pengiriman saat satu jalan ditutup tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengatur beban dua jalur cabang paralel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi 30 ton muatan ke jalur A (batas 18 ton) dan jalur B (batas 15 ton).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengatur beban dua jalur cabang paralel: Pilih biaya terendah dulu hingga penuh.</li>
    <li>Membagi 30 ton muatan ke jalur A (batas 18 ton) dan jalur B (batas 15 ton).</li>
    <li>Contoh acuan: 18 ton lewat jalur A termurah + 12 ton lewat jalur B memenuhi seluruh pesanan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih biaya terendah dulu hingga penuh (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alokasikan sisa muatan ke jalur kedua.</p>
  <ul>
    <li>Gunakan relasi Pilih biaya terendah dulu hingga penuh sesuai konteks mengatur beban dua jalur cabang paralel.</li>
    <li>Jalankan langkah hitung: Alokasikan sisa muatan ke jalur kedua.</li>
    <li>Uji silang hasil numerik terhadap contoh: 18 ton lewat jalur A termurah + 12 ton lewat jalur B memenuhi seluruh pesanan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>18 ton lewat jalur A termurah + 12 ton lewat jalur B memenuhi seluruh pesanan.</p>
  <ul>
    <li>Berapa sisa kapasitas cadangan jalur B?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14C berfokus pada mengatur beban dua jalur cabang paralel tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir penghematan biaya bulanan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengalikan selisih jarak rute lama vs optimal dengan frekuensi trip bulanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaksir penghematan biaya bulanan: Hemat = Δd × frekuensi × biaya_km.</li>
    <li>Mengalikan selisih jarak rute lama vs optimal dengan frekuensi trip bulanan.</li>
    <li>Contoh acuan: Hemat 4 km × 25 trip × 20 truk × Rp2.500/km = Rp5 juta per bulan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hemat = Δd × frekuensi × biaya_km (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil penghematan terhadap biaya langganan perangkat navigasi.</p>
  <ul>
    <li>Gunakan relasi Hemat = Δd × frekuensi × biaya_km sesuai konteks menaksir penghematan biaya bulanan.</li>
    <li>Jalankan langkah hitung: Bandingkan hasil penghematan terhadap biaya langganan perangkat navigasi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Hemat 4 km × 25 trip × 20 truk × Rp2.500/km = Rp5 juta per bulan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Hemat 4 km × 25 trip × 20 truk × Rp2.500/km = Rp5 juta per bulan.</p>
  <ul>
    <li>Hitung penghematan tahunan dari angka tersebut.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14D berfokus pada menaksir penghematan biaya bulanan tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa eksekusi rute harian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum empat cek: tutup jalan, kapasitas, SLA waktu, dan bahan bakar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar periksa eksekusi rute harian: Akses · Kapasitas · Waktu · Biaya.</li>
    <li>Merangkum empat cek: tutup jalan, kapasitas, SLA waktu, dan bahan bakar.</li>
    <li>Contoh acuan: Saringan harian mencegah keterlambatan dan kelebihan muatan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akses · Kapasitas · Waktu · Biaya (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan sebelum armada meninggalkan gudang pagi.</p>
  <ul>
    <li>Gunakan relasi Akses · Kapasitas · Waktu · Biaya sesuai konteks daftar periksa eksekusi rute harian.</li>
    <li>Jalankan langkah hitung: Terapkan sebelum armada meninggalkan gudang pagi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Saringan harian mencegah keterlambatan dan kelebihan muatan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Saringan harian mencegah keterlambatan dan kelebihan muatan.</p>
  <ul>
    <li>Lanjut ke teknik menaksir penghematan jarak di Bab 15.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 14E berfokus pada daftar periksa eksekusi rute harian tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 14E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir penghematan jarak</h2></summary>

<p><strong>Catatan:</strong> Taksiran cepat jarak tempuh, batas bawah garis lurus, dan penghematan konsolidasi rute. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>.</p>

  <details>
  <summary><h3>A. Batas bawah jarak Euclidean (garis lurus)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan jarak lurus peta sebagai batas bawah teoritis setiap rute.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bawah jarak Euclidean (garis lurus): d_jalan ≥ d_lurus (faktor kelok 1,2–1,4×).</li>
    <li>Menggunakan jarak lurus peta sebagai batas bawah teoritis setiap rute.</li>
    <li>Contoh acuan: Dua kota berjarak udara 10 km biasanya terhubung jalan sepanjang 12–14 km.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>d_jalan ≥ d_lurus (faktor kelok 1,2–1,4×) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran hasil algoritma dengan membandingkan terhadap garis lurus.</p>
  <ul>
    <li>Gunakan relasi d_jalan ≥ d_lurus (faktor kelok 1,2–1,4×) sesuai konteks batas bawah jarak euclidean (garis lurus).</li>
    <li>Jalankan langkah hitung: Uji kewajaran hasil algoritma dengan membandingkan terhadap garis lurus.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dua kota berjarak udara 10 km biasanya terhubung jalan sepanjang 12–14 km.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua kota berjarak udara 10 km biasanya terhubung jalan sepanjang 12–14 km.</p>
  <ul>
    <li>Curigai salah input bila hasil Dijkstra lebih pendek dari garis lurus!</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15A berfokus pada batas bawah jarak euclidean (garis lurus) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir rasio efisiensi konsolidasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan penghematan saat dua perjalanan terpisah digabung menjadi satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaksir rasio efisiensi konsolidasi: Hemat ≈ d(S,A) + d(S,B) - [d(S,A) + d(A,B) + d(B,S)]/2.</li>
    <li>Memperkirakan penghematan saat dua perjalanan terpisah digabung menjadi satu.</li>
    <li>Contoh acuan: Menggabung pengiriman A dan B menghemat sekitar 30% total kilometer dibanding 2 trip terpisah.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hemat ≈ d(S,A) + d(S,B) - [d(S,A) + d(A,B) + d(B,S)]/2 (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jarak pulang-pergi terpisah terhadap satu putaran segitiga.</p>
  <ul>
    <li>Gunakan relasi Hemat ≈ d(S,A) + d(S,B) - [d(S,A) + d(A,B) + d(B,S)]/2 sesuai konteks menaksir rasio efisiensi konsolidasi.</li>
    <li>Jalankan langkah hitung: Bandingkan jarak pulang-pergi terpisah terhadap satu putaran segitiga.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menggabung pengiriman A dan B menghemat sekitar 30% total kilometer dibanding 2 trip terpisah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggabung pengiriman A dan B menghemat sekitar 30% total kilometer dibanding 2 trip terpisah.</p>
  <ul>
    <li>Hitung penghematan pasti untuk segitiga sama sisi 10 km.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15B berfokus pada menaksir rasio efisiensi konsolidasi tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mendeteksi rute memutar tidak perlu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menandai selisih jarak rute aktual terhadap optimal di atas 15%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mendeteksi rute memutar tidak perlu: Indeks deviasi = (d_aktual - d*) / d*.</li>
    <li>Menandai selisih jarak rute aktual terhadap optimal di atas 15%.</li>
    <li>Contoh acuan: Rute aktual 25 km saat d* = 20 km memberi deviasi 25% yang perlu ditinjau.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks deviasi = (d_aktual - d*) / d* (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit perjalanan pengemudi yang melampaui ambang 15%.</p>
  <ul>
    <li>Gunakan relasi Indeks deviasi = (d_aktual - d*) / d* sesuai konteks mendeteksi rute memutar tidak perlu.</li>
    <li>Jalankan langkah hitung: Audit perjalanan pengemudi yang melampaui ambang 15%.</li>
    <li>Uji silang hasil numerik terhadap contoh: Rute aktual 25 km saat d* = 20 km memberi deviasi 25% yang perlu ditinjau.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute aktual 25 km saat d* = 20 km memberi deviasi 25% yang perlu ditinjau.</p>
  <ul>
    <li>Sebutkan alasan sah pengemudi melampaui 15% (misal banjir/macet).</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15C berfokus pada mendeteksi rute memutar tidak perlu tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir efek pelebaran satu bottleneck</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan tambahan aliran dari proyek pelebaran ruas paling sempit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menaksir efek pelebaran satu bottleneck: ΔFlow ≤ u_baru - u_lama.</li>
    <li>Memperkirakan tambahan aliran dari proyek pelebaran ruas paling sempit.</li>
    <li>Contoh acuan: Melebarkan A→B dari 9 ke 15 hanya menaikkan kapasitas ke 14 karena ruas B→T berkapasitas 14.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔFlow ≤ u_baru - u_lama (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah bottleneck baru langsung muncul di ruas sebelah.</p>
  <ul>
    <li>Gunakan relasi ΔFlow ≤ u_baru - u_lama sesuai konteks menaksir efek pelebaran satu bottleneck.</li>
    <li>Jalankan langkah hitung: Cek apakah bottleneck baru langsung muncul di ruas sebelah.</li>
    <li>Uji silang hasil numerik terhadap contoh: Melebarkan A→B dari 9 ke 15 hanya menaikkan kapasitas ke 14 karena ruas B→T berkapasitas 14.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Melebarkan A→B dari 9 ke 15 hanya menaikkan kapasitas ke 14 karena ruas B→T berkapasitas 14.</p>
  <ul>
    <li>Berapa biaya sia-sia bila ruas diperlebar melebihi bottleneck berikutnya?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15D berfokus pada menaksir efek pelebaran satu bottleneck tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Kalibrasi aturan cepat terhadap hasil exact</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan penggunaan perhitungan penuh untuk kontrak logistik bernilai besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalibrasi aturan cepat terhadap hasil exact: Estimasi → saringan; Eksak → kontrak.</li>
    <li>Menegaskan penggunaan perhitungan penuh untuk kontrak logistik bernilai besar.</li>
    <li>Contoh acuan: Aturan praktis membantu rapat cepat sebelum verifikasi angka penuh di spreadsheet.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi → saringan; Eksak → kontrak (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lanjut ke hubungan rute dan keputusan armada di Bab 16.</p>
  <ul>
    <li>Gunakan relasi Estimasi → saringan; Eksak → kontrak sesuai konteks kalibrasi aturan cepat terhadap hasil exact.</li>
    <li>Jalankan langkah hitung: Lanjut ke hubungan rute dan keputusan armada di Bab 16.</li>
    <li>Uji silang hasil numerik terhadap contoh: Aturan praktis membantu rapat cepat sebelum verifikasi angka penuh di spreadsheet.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Aturan praktis membantu rapat cepat sebelum verifikasi angka penuh di spreadsheet.</p>
  <ul>
    <li>Lanjut ke keputusan armada di Bab 16.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 15E berfokus pada kalibrasi aturan cepat terhadap hasil exact tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 15E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Rute dan keputusan armada</h2></summary>

<p><strong>Catatan:</strong> Kaitan antara panjang rute, jumlah kendaraan minimum, dan utilisasi kapasitas armada. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Menghitung jumlah trip maksimum per truk</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi jam kerja shift efektif dengan waktu tempuh pulang-pergi satu trip.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung jumlah trip maksimum per truk: Trip = ⌊Jam_kerja / Waktu_PP⌋.</li>
    <li>Membagi jam kerja shift efektif dengan waktu tempuh pulang-pergi satu trip.</li>
    <li>Contoh acuan: Shift 8 jam (480 menit) dengan waktu PP+muat 120 menit memberi maksimal 4 trip/hari.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Trip = ⌊Jam_kerja / Waktu_PP⌋ (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan waktu bongkar-muat di gudang dan tujuan ke Waktu_PP.</p>
  <ul>
    <li>Gunakan relasi Trip = ⌊Jam_kerja / Waktu_PP⌋ sesuai konteks menghitung jumlah trip maksimum per truk.</li>
    <li>Jalankan langkah hitung: Sertakan waktu bongkar-muat di gudang dan tujuan ke Waktu_PP.</li>
    <li>Uji silang hasil numerik terhadap contoh: Shift 8 jam (480 menit) dengan waktu PP+muat 120 menit memberi maksimal 4 trip/hari.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Shift 8 jam (480 menit) dengan waktu PP+muat 120 menit memberi maksimal 4 trip/hari.</p>
  <ul>
    <li>Hitung penurunan jumlah trip bila kemacetan menambah 25 menit per arah.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16A berfokus pada menghitung jumlah trip maksimum per truk tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan jumlah armada minimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi total permintaan harian dengan kapasitas angkut per truk × trip.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menentukan jumlah armada minimum: Armada = ⌈Total_unit / (Kapasitas × Trip)⌉.</li>
    <li>Membagi total permintaan harian dengan kapasitas angkut per truk × trip.</li>
    <li>Contoh acuan: Permintaan 120 ton dengan truk 10 ton × 4 trip butuh minimal ⌈120/40⌉ = 3 truk.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Armada = ⌈Total_unit / (Kapasitas × Trip)⌉ (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bulatkan ke atas agar seluruh pesanan selesai pada hari yang sama.</p>
  <ul>
    <li>Gunakan relasi Armada = ⌈Total_unit / (Kapasitas × Trip)⌉ sesuai konteks menentukan jumlah armada minimum.</li>
    <li>Jalankan langkah hitung: Bulatkan ke atas agar seluruh pesanan selesai pada hari yang sama.</li>
    <li>Uji silang hasil numerik terhadap contoh: Permintaan 120 ton dengan truk 10 ton × 4 trip butuh minimal ⌈120/40⌉ = 3 truk.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Permintaan 120 ton dengan truk 10 ton × 4 trip butuh minimal ⌈120/40⌉ = 3 truk.</p>
  <ul>
    <li>Berapa truk cadangan disarankan bila 1 unit berisiko perawatan?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16B berfokus pada menentukan jumlah armada minimum tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Trade-off truk besar vs truk kecil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi biaya per ton terhadap kelincahan akses jalan sempit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Trade-off truk besar vs truk kecil: Truk besar: biaya/ton rendah, akses terbatas.</li>
    <li>Membandingkan efisiensi biaya per ton terhadap kelincahan akses jalan sempit.</li>
    <li>Contoh acuan: Dua truk 5 ton mampu masuk jalan kota berbatas 6 ton tempat truk 10 ton dilarang.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Truk besar: biaya/ton rendah, akses terbatas (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kecocokan kapasitas ruas u_ij dengan ukuran kendaraan.</p>
  <ul>
    <li>Gunakan relasi Truk besar: biaya/ton rendah, akses terbatas sesuai konteks trade-off truk besar vs truk kecil.</li>
    <li>Jalankan langkah hitung: Uji kecocokan kapasitas ruas u_ij dengan ukuran kendaraan.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dua truk 5 ton mampu masuk jalan kota berbatas 6 ton tempat truk 10 ton dilarang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua truk 5 ton mampu masuk jalan kota berbatas 6 ton tempat truk 10 ton dilarang.</p>
  <ul>
    <li>Bagaimana memadukan armada besar antarkota dan kecil dalam kota?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16C berfokus pada trade-off truk besar vs truk kecil tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Menyeimbangkan beban jam kerja pengemudi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendistribusikan rute panjang dan pendek secara merata antar sopir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menyeimbangkan beban jam kerja pengemudi: Varians jam kerja diminimalkan.</li>
    <li>Mendistribusikan rute panjang dan pendek secara merata antar sopir.</li>
    <li>Contoh acuan: Membagi tiga rute (6, 7, 7 jam) lebih sehat dan aman dibanding (3, 7, 10 jam).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Varians jam kerja diminimalkan (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada pengemudi melebihi batas jam berkendara aman.</p>
  <ul>
    <li>Gunakan relasi Varians jam kerja diminimalkan sesuai konteks menyeimbangkan beban jam kerja pengemudi.</li>
    <li>Jalankan langkah hitung: Pastikan tidak ada pengemudi melebihi batas jam berkendara aman.</li>
    <li>Uji silang hasil numerik terhadap contoh: Membagi tiga rute (6, 7, 7 jam) lebih sehat dan aman dibanding (3, 7, 10 jam).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Membagi tiga rute (6, 7, 7 jam) lebih sehat dan aman dibanding (3, 7, 10 jam).</p>
  <ul>
    <li>Apa risiko operasional jika beban rute terlalu timpang?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16D berfokus pada menyeimbangkan beban jam kerja pengemudi tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan ke masalah gabungan kapasitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan kapasitas armada dengan kapasitas ruas jalan di Bab 17.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jembatan ke masalah gabungan kapasitas: Armada + Jaringan → Kapasitas Gabungan.</li>
    <li>Mengaitkan kapasitas armada dengan kapasitas ruas jalan di Bab 17.</li>
    <li>Contoh acuan: Penambahan truk tidak membantu jika jembatan penghubung sudah penuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Armada + Jaringan → Kapasitas Gabungan (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup Bab 16 sebelum menyatukan rute dan kapasitas di Bab 17.</p>
  <ul>
    <li>Gunakan relasi Armada + Jaringan → Kapasitas Gabungan sesuai konteks jembatan ke masalah gabungan kapasitas.</li>
    <li>Jalankan langkah hitung: Tutup Bab 16 sebelum menyatukan rute dan kapasitas di Bab 17.</li>
    <li>Uji silang hasil numerik terhadap contoh: Penambahan truk tidak membantu jika jembatan penghubung sudah penuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan truk tidak membantu jika jembatan penghubung sudah penuh.</p>
  <ul>
    <li>Lanjut ke gabungan rute dan kapasitas di Bab 17.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 16E berfokus pada jembatan ke masalah gabungan kapasitas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 16E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan rute dan kapasitas</h2></summary>

<p><strong>Catatan:</strong> Menyatukan optimasi biaya/jarak terpendek dengan batasan kapasitas ruas secara simultan. Rujukan: <a href="https://www.pearson.com/en-us/subject-catalog/p/network-flows-theory-algorithms-and-applications/P200000003456/9780136175490">Ahuja, Magnanti, &amp; Orlin (1993)</a>; <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>.</p>

  <details>
  <summary><h3>A. Pengantar rute termurah berkapasitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyalurkan aliran di jalur termurah pertama hingga penuh lalu beralih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengantar rute termurah berkapasitas: Urutkan rute dari c termurah, isi hingga u_ij.</li>
    <li>Menyalurkan aliran di jalur termurah pertama hingga penuh lalu beralih.</li>
    <li>Contoh acuan: Jalur 1 (Rp10/unit, u=8) penuh dulu, sisa 4 unit masuk Jalur 2 (Rp14/unit, u=10).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutkan rute dari c termurah, isi hingga u_ij (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prinsip ini sebagai jembatan menuju Min-Cost Flow Buku 24.</p>
  <ul>
    <li>Gunakan relasi Urutkan rute dari c termurah, isi hingga u_ij sesuai konteks pengantar rute termurah berkapasitas.</li>
    <li>Jalankan langkah hitung: Gunakan prinsip ini sebagai jembatan menuju Min-Cost Flow Buku 24.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jalur 1 (Rp10/unit, u=8) penuh dulu, sisa 4 unit masuk Jalur 2 (Rp14/unit, u=10).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jalur 1 (Rp10/unit, u=8) penuh dulu, sisa 4 unit masuk Jalur 2 (Rp14/unit, u=10).</p>
  <ul>
    <li>Hitung total biaya pengiriman 12 unit tersebut.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17A berfokus pada pengantar rute termurah berkapasitas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung biaya marginal tiap tambahan unit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat kenaikan biaya satuan ketika jalur termurah sudah mencapai batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung biaya marginal tiap tambahan unit: Biaya marginal melompat saat bottleneck penuh.</li>
    <li>Melihat kenaikan biaya satuan ketika jalur termurah sudah mencapai batas.</li>
    <li>Contoh acuan: Unit ke-1 sampai ke-8 berbiaya Rp10, tetapi unit ke-9 melonjak ke Rp14.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya marginal melompat saat bottleneck penuh (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan angka ini untuk menetapkan tarif kirim jam sibuk.</p>
  <ul>
    <li>Gunakan relasi Biaya marginal melompat saat bottleneck penuh sesuai konteks menghitung biaya marginal tiap tambahan unit.</li>
    <li>Jalankan langkah hitung: Gunakan angka ini untuk menetapkan tarif kirim jam sibuk.</li>
    <li>Uji silang hasil numerik terhadap contoh: Unit ke-1 sampai ke-8 berbiaya Rp10, tetapi unit ke-9 melonjak ke Rp14.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit ke-1 sampai ke-8 berbiaya Rp10, tetapi unit ke-9 melonjak ke Rp14.</p>
  <ul>
    <li>Berapa harga jual minimum agar pengiriman unit ke-9 tetap menguntungkan?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17B berfokus pada menghitung biaya marginal tiap tambahan unit tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Mengalokasikan anggaran pelebaran ruas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih ruas yang memberi penurunan biaya/waktu terbesar per rupiah investasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengalokasikan anggaran pelebaran ruas: ROI_ruas = Hemat_tahunan / Biaya_upgrade.</li>
    <li>Memilih ruas yang memberi penurunan biaya/waktu terbesar per rupiah investasi.</li>
    <li>Contoh acuan: Upgrade jembatan Rp200 juta yang menghemat Rp100 juta/tahun balik modal dalam 2 tahun.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ROI_ruas = Hemat_tahunan / Biaya_upgrade (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan pelebaran bottleneck berbiaya rendah dengan volume tinggi.</p>
  <ul>
    <li>Gunakan relasi ROI_ruas = Hemat_tahunan / Biaya_upgrade sesuai konteks mengalokasikan anggaran pelebaran ruas.</li>
    <li>Jalankan langkah hitung: Prioritaskan pelebaran bottleneck berbiaya rendah dengan volume tinggi.</li>
    <li>Uji silang hasil numerik terhadap contoh: Upgrade jembatan Rp200 juta yang menghemat Rp100 juta/tahun balik modal dalam 2 tahun.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Upgrade jembatan Rp200 juta yang menghemat Rp100 juta/tahun balik modal dalam 2 tahun.</p>
  <ul>
    <li>Uji apakah pelebaran ruas kedua ikut diperlukan sesudah ruas pertama selesai.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17C berfokus pada mengalokasikan anggaran pelebaran ruas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi skenario ganda biaya &amp; kapasitas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketahanan rencana pada skenario permintaan normal vs puncak +30%.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi skenario ganda biaya &amp; kapasitas: Uji kelayakan di V_normal dan 1,3·V_normal.</li>
    <li>Menguji ketahanan rencana pada skenario permintaan normal vs puncak +30%.</li>
    <li>Contoh acuan: Jaringan aman pada 100 unit tetapi meluap di dua ruas saat puncak 130 unit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji kelayakan di V_normal dan 1,3·V_normal (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi ruas pertama yang jebol saat permintaan naik 30%.</p>
  <ul>
    <li>Gunakan relasi Uji kelayakan di V_normal dan 1,3·V_normal sesuai konteks evaluasi skenario ganda biaya &amp; kapasitas.</li>
    <li>Jalankan langkah hitung: Identifikasi ruas pertama yang jebol saat permintaan naik 30%.</li>
    <li>Uji silang hasil numerik terhadap contoh: Jaringan aman pada 100 unit tetapi meluap di dua ruas saat puncak 130 unit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Jaringan aman pada 100 unit tetapi meluap di dua ruas saat puncak 130 unit.</p>
  <ul>
    <li>Rancang cadangan rute alternatif khusus musim puncak.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17D berfokus pada evaluasi skenario ganda biaya &amp; kapasitas tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Peralihan menuju Buku 24 (Max Flow &amp; Min-Cost)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyambungkan materi dasar rute dan kapasitas menuju algoritma aliran penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peralihan menuju Buku 24 (Max Flow &amp; Min-Cost): Buku 23 (Rute) → Buku 24 (Ford-Fulkerson &amp; Min-Cost).</li>
    <li>Menyambungkan materi dasar rute dan kapasitas menuju algoritma aliran penuh.</li>
    <li>Contoh acuan: Buku 24 akan memformalkan aliran maksimum serta potongan minimum secara menyeluruh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 23 (Rute) → Buku 24 (Ford-Fulkerson &amp; Min-Cost) (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai batas akhir cakupan model rute dasar.</p>
  <ul>
    <li>Gunakan relasi Buku 23 (Rute) → Buku 24 (Ford-Fulkerson &amp; Min-Cost) sesuai konteks peralihan menuju buku 24 (max flow &amp; min-cost).</li>
    <li>Jalankan langkah hitung: Tandai batas akhir cakupan model rute dasar.</li>
    <li>Uji silang hasil numerik terhadap contoh: Buku 24 akan memformalkan aliran maksimum serta potongan minimum secara menyeluruh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Buku 24 akan memformalkan aliran maksimum serta potongan minimum secara menyeluruh.</p>
  <ul>
    <li>Lanjut ke kajian kasus rute bus kota di Bab 18.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 17E berfokus pada peralihan menuju buku 24 (max flow &amp; min-cost) tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 17E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus rute bus kota</h2></summary>

<p><strong>Catatan:</strong> Bab penutup mengintegrasikan jaringan berarah, bobot waktu, kapasitas penumpang, dan evaluasi alternatif pada layanan bus kota. Rujukan: <a href="https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf">Hillier &amp; Lieberman (2021)</a>; <a href="https://ocw.mit.edu/courses/15-053-optimization-methods-in-management-science-spring-2013/pages/lecture-notes/">MIT OCW 15.053 (2013)</a>.</p>

  <details>
  <summary><h3>A. Pemetaan 6 halte dan koridor bus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun graf berarah 6 halte dengan waktu tempuh dan kapasitas bus/jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan 6 halte dan koridor bus: 6 simpul, 9 ruas berarah, batas 40 penumpang/bus.</li>
    <li>Menyusun graf berarah 6 halte dengan waktu tempuh dan kapasitas bus/jam.</li>
    <li>Contoh acuan: Koridor utama S→H2→H4→T memiliki waktu tempuh 22 menit pada kondisi lancar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>6 simpul, 9 ruas berarah, batas 40 penumpang/bus (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan halte Terminal sebagai sumber S dan Stasiun Pusat sebagai tujuan T.</p>
  <ul>
    <li>Gunakan relasi 6 simpul, 9 ruas berarah, batas 40 penumpang/bus sesuai konteks pemetaan 6 halte dan koridor bus.</li>
    <li>Jalankan langkah hitung: Tetapkan halte Terminal sebagai sumber S dan Stasiun Pusat sebagai tujuan T.</li>
    <li>Uji silang hasil numerik terhadap contoh: Koridor utama S→H2→H4→T memiliki waktu tempuh 22 menit pada kondisi lancar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Koridor utama S→H2→H4→T memiliki waktu tempuh 22 menit pada kondisi lancar.</p>
  <ul>
    <li>Catat seluruh parameter jam sibuk pagi untuk dibandingkan.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18A berfokus pada pemetaan 6 halte dan koridor bus tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18A terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>B. Penentuan koridor tercepat dengan Dijkstra</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan iterasi Dijkstra guna menemukan jalur waktu terpendek jam sibuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan koridor tercepat dengan Dijkstra: Hitung d(v) memakai bobot menit jam 07.30.</li>
    <li>Menjalankan iterasi Dijkstra guna menemukan jalur waktu terpendek jam sibuk.</li>
    <li>Contoh acuan: Pada jam sibuk, jalur lingkar S→H3→H5→T (29 menit) mengalahkan koridor utama (35 menit).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung d(v) memakai bobot menit jam 07.30 (MIT OCW 15.053, 2013).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan koridor utama vs jalur lingkar alternatif.</p>
  <ul>
    <li>Gunakan relasi Hitung d(v) memakai bobot menit jam 07.30 sesuai konteks penentuan koridor tercepat dengan dijkstra.</li>
    <li>Jalankan langkah hitung: Bandingkan koridor utama vs jalur lingkar alternatif.</li>
    <li>Uji silang hasil numerik terhadap contoh: Pada jam sibuk, jalur lingkar S→H3→H5→T (29 menit) mengalahkan koridor utama (35 menit).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jam sibuk, jalur lingkar S→H3→H5→T (29 menit) mengalahkan koridor utama (35 menit).</p>
  <ul>
    <li>Tunjukkan urutan penguncian keenam halte pada kondisi jam sibuk.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18B berfokus pada penentuan koridor tercepat dengan dijkstra tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18B terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>C. Uji kapasitas penumpang dan kebutuhan armada</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung frekuensi bus minimum untuk melayani 240 penumpang/jam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kapasitas penumpang dan kebutuhan armada: Frekuensi = ⌈240 / 40⌉ = 6 bus/jam (headway 10 menit).</li>
    <li>Menghitung frekuensi bus minimum untuk melayani 240 penumpang/jam.</li>
    <li>Contoh acuan: Dengan waktu putar PP 60 menit dan headway 10 menit, dibutuhkan minimal 6 bus aktif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi = ⌈240 / 40⌉ = 6 bus/jam (headway 10 menit) (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah terminal mampu menampung antrean 6 keberangkatan/jam.</p>
  <ul>
    <li>Gunakan relasi Frekuensi = ⌈240 / 40⌉ = 6 bus/jam (headway 10 menit) sesuai konteks uji kapasitas penumpang dan kebutuhan armada.</li>
    <li>Jalankan langkah hitung: Periksa apakah terminal mampu menampung antrean 6 keberangkatan/jam.</li>
    <li>Uji silang hasil numerik terhadap contoh: Dengan waktu putar PP 60 menit dan headway 10 menit, dibutuhkan minimal 6 bus aktif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan waktu putar PP 60 menit dan headway 10 menit, dibutuhkan minimal 6 bus aktif.</p>
  <ul>
    <li>Hitung tambahan bus bila waktu putar membengkak menjadi 70 menit.</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18C berfokus pada uji kapasitas penumpang dan kebutuhan armada tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18C terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi rute ekspres pengurang waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan penambahan layanan ekspres tanpa berhenti di halte sepi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi rute ekspres pengurang waktu: Ekspres memangkas waktu henti 8 menit.</li>
    <li>Membandingkan penambahan layanan ekspres tanpa berhenti di halte sepi.</li>
    <li>Contoh acuan: Menjalankan 2 bus ekspres + 4 reguler memangkas rata-rata waktu tunggu 18%.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspres memangkas waktu henti 8 menit (Ahuja, Magnanti, &amp; Orlin, 1993).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perubahan kapasitas efektif dan kepuasan penumpang koridor utama.</p>
  <ul>
    <li>Gunakan relasi Ekspres memangkas waktu henti 8 menit sesuai konteks evaluasi rute ekspres pengurang waktu.</li>
    <li>Jalankan langkah hitung: Hitung perubahan kapasitas efektif dan kepuasan penumpang koridor utama.</li>
    <li>Uji silang hasil numerik terhadap contoh: Menjalankan 2 bus ekspres + 4 reguler memangkas rata-rata waktu tunggu 18%.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Menjalankan 2 bus ekspres + 4 reguler memangkas rata-rata waktu tunggu 18%.</p>
  <ul>
    <li>Apa konsekuensi bagi penumpang yang menunggu di halte perantara?</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18D berfokus pada evaluasi rute ekspres pengurang waktu tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18D terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

  <details>
  <summary><h3>E. Rekomendasi akhir dan penutup Buku 23</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum desain jaringan optimal bus kota beserta pemantauan berkala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi akhir dan penutup Buku 23: Rekomendasi: Jalur dinamis + 6 bus aktif + 1 cadangan.</li>
    <li>Merangkum desain jaringan optimal bus kota beserta pemantauan berkala.</li>
    <li>Contoh acuan: Kombinasi Dijkstra jam sibuk dan audit kapasitas menjaga waktu tempuh di bawah 30 menit.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekomendasi: Jalur dinamis + 6 bus aktif + 1 cadangan (Hillier &amp; Lieberman, 2021).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup seluruh pembelajaran Buku 23 dengan kesiapan ke Buku 24.</p>
  <ul>
    <li>Gunakan relasi Rekomendasi: Jalur dinamis + 6 bus aktif + 1 cadangan sesuai konteks rekomendasi akhir dan penutup buku 23.</li>
    <li>Jalankan langkah hitung: Tutup seluruh pembelajaran Buku 23 dengan kesiapan ke Buku 24.</li>
    <li>Uji silang hasil numerik terhadap contoh: Kombinasi Dijkstra jam sibuk dan audit kapasitas menjaga waktu tempuh di bawah 30 menit.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Kombinasi Dijkstra jam sibuk dan audit kapasitas menjaga waktu tempuh di bawah 30 menit.</p>
  <ul>
    <li>Tutup Buku 23 dan bersiap beralih ke Buku 24 (Aliran Maksimum).</li>
    <li>Periksa apakah solusi tetap optimal ketika satu bobot ruas dinaikkan 2 satuan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Cakupan 18E berfokus pada rekomendasi akhir dan penutup buku 23 tanpa memasukkan model stokastik acak.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab 18E terhubung ke pemodelan terpadu pada bab berikutnya dalam buku ini.</p>

  </details>

</details>
