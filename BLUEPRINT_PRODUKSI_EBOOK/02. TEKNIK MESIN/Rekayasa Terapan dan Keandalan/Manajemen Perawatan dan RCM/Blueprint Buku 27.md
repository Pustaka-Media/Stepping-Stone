<h1>Perawatan Berbasis Kondisi: Menutup Loop dengan PDM</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Condition-based maintenance (CBM): arsitektur (deteksi → data → trigger → analisis → WO → aksi); integrasi output teknologi PDM (getaran, oli, termografi, ultrasonik → rumpun Perawatan Prediktif dan Condition Monitoring); penentuan trigger level dan alarm; follow-through dan verifikasi; kapan on-condition versus scheduled. TIDAK membahas teknologi pemantauan per teknologi (milik Buku 32–41 (Rekayasa Terapan dan Keandalan)), tidak membahas alarm management di sistem kontrol (milik rumpun PLC, SCADA, dan Otomasi Pabrik di Kontrol Mekatronika dan Robotika), dan tidak membahas statistik alarm (milik bidang 01 MATEMATIKA)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Bukti dan data mengenai kapan on-condition versus scheduled</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian kapan on-condition versus scheduled dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar kapan on-condition versus scheduled; Bukti, data, dan contoh pendukung kapan on-condition versus scheduled; Penerapan kapan on-condition versus scheduled pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai kapan on-condition versus scheduled sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kapan on-condition versus scheduled dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kapan on-condition versus scheduled dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Pokok hubungan dasar kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Pengertian kapan on-condition versus scheduled dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kapan on-condition versus scheduled") dan subbab berikutnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan kapan on-condition versus scheduled pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan on-condition versus scheduled pada kasus nyata dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan on-condition versus scheduled dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi; Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah; Batas keabsahan dan kegagalan model integrasi output teknologi PDM (getaran, oli, termografi; Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok hubungan dasar integrasi output teknologi PDM (getaran pada subbab ini</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab berikutnya ("Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme integrasi output teknologi PDM (getaran dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Batas keabsahan dan kegagalan model integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok kegagalan model integrasi output teknologi PDM (getaran pada subbab ini</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini; Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata; Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi; Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian integrasi output teknologi PDM (getaran dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan integrasi output teknologi PDM (getaran dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada kasus nyata pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Sintesis sementara mengenai integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai integrasi output teknologi PDM (getaran dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar kapan on-condition versus scheduled; Mekanisme kapan on-condition versus scheduled langkah demi langkah; Penerapan kapan on-condition versus scheduled pada kasus nyata; Batas keabsahan dan kegagalan model kapan on-condition versus scheduled. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Pokok hubungan dasar kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab berikutnya ("Mekanisme kapan on-condition versus scheduled langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kapan on-condition versus scheduled langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kapan on-condition versus scheduled langkah demi langkah dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kapan on-condition versus scheduled") dan subbab berikutnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan kapan on-condition versus scheduled pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan on-condition versus scheduled pada kasus nyata dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kapan on-condition versus scheduled langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Pokok kegagalan model kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kapan on-condition versus scheduled dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled") dan subbab berikutnya ("Sintesis sementara mengenai kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kapan on-condition versus scheduled dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pendalaman: follow-through dan verifikasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme follow-through dan verifikasi langkah demi langkah; Batas keabsahan dan kegagalan model follow-through dan verifikasi; Pertanyaan terbuka terkait follow-through dan verifikasi; Sejarah singkat pemahaman tentang follow-through dan verifikasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: follow-through dan verifikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme follow-through dan verifikasi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme follow-through dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok verifikasi langkah demi langkah pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: follow-through dan verifikasi. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok kegagalan model follow-through pada subbab ini</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: follow-through dan verifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme follow-through dan verifikasi langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait follow-through dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: follow-through dan verifikasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model follow-through dan verifikasi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang follow-through dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: follow-through dan verifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait follow-through dan verifikasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam follow-through dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: follow-through dan verifikasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang follow-through dan verifikasi") dan subbab berikutnya ("Sintesis sementara mengenai follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai follow-through dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: follow-through dan verifikasi. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini; Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah; Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata; Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab berikutnya ("Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Sintesis sementara mengenai integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah; Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →; Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →; Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab berikutnya ("Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data → dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data → dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data → dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian penentuan trigger level dan alarm dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar penentuan trigger level dan alarm; Mekanisme penentuan trigger level dan alarm langkah demi langkah; Batas keabsahan dan kegagalan model penentuan trigger level dan alarm. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian penentuan trigger level dan alarm dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian penentuan trigger level dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok alarm pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar penentuan trigger level dan alarm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar penentuan trigger level dan alarm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok hubungan dasar penentuan trigger level pada subbab ini</li>
    <li>Pokok alarm pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ruang subbab sebelumnya ("Pengertian penentuan trigger level dan alarm dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme penentuan trigger level dan alarm langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme penentuan trigger level dan alarm langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme penentuan trigger level dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok alarm langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar penentuan trigger level dan alarm") dan subbab berikutnya ("Batas keabsahan dan kegagalan model penentuan trigger level dan alarm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model penentuan trigger level dan alarm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok kegagalan model penentuan trigger level pada subbab ini</li>
    <li>Pokok alarm pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ruang subbab sebelumnya ("Mekanisme penentuan trigger level dan alarm langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait penentuan trigger level dan alarm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait penentuan trigger level dan alarm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait penentuan trigger level dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok alarm pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model penentuan trigger level dan alarm") dan subbab berikutnya ("Sintesis sementara mengenai penentuan trigger level dan alarm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai penentuan trigger level dan alarm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai penentuan trigger level dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok alarm pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait penentuan trigger level dan alarm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata; Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →; Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →; Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data → dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi; Bukti, data, dan contoh pendukung integrasi output teknologi PDM (getaran, oli, termografi; Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi; Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok hubungan dasar integrasi output teknologi PDM (getaran pada subbab ini</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung integrasi output teknologi PDM (getaran pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait integrasi output teknologi PDM (getaran dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini; Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah; Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →; Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab berikutnya ("Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah") dan subbab berikutnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data → dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →; Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata; Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →; Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata; Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data → dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar condition-based maintenance (CBM): arsitektur (deteksi → data →; Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah; Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →; Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok hubungan dasar condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab berikutnya ("Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data → dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data → dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data → dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pertanyaan terbuka seputar follow-through dan verifikasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar follow-through dan verifikasi; Penerapan follow-through dan verifikasi pada kasus nyata; Salah tafsir yang lazim mengenai follow-through dan verifikasi; Pertanyaan terbuka terkait follow-through dan verifikasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar follow-through dan verifikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok hubungan dasar follow-through pada subbab ini</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Ruang subbab berikutnya ("Penerapan follow-through dan verifikasi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan follow-through dan verifikasi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan follow-through dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar follow-through dan verifikasi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai follow-through dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Ruang subbab sebelumnya ("Penerapan follow-through dan verifikasi pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait follow-through dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai follow-through dan verifikasi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang follow-through dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar follow-through dan verifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait follow-through dan verifikasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam follow-through dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kapan on-condition versus scheduled</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar kapan on-condition versus scheduled; Bukti, data, dan contoh pendukung kapan on-condition versus scheduled; Penerapan kapan on-condition versus scheduled pada kasus nyata; Salah tafsir yang lazim mengenai kapan on-condition versus scheduled. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kapan on-condition versus scheduled sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam kapan on-condition versus scheduled</li>
    <li>Pokok hubungan dasar kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam kapan on-condition versus scheduled</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kapan on-condition versus scheduled") dan subbab berikutnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan kapan on-condition versus scheduled pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan on-condition versus scheduled pada kasus nyata dalam kapan on-condition versus scheduled</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kapan on-condition versus scheduled dalam kapan on-condition versus scheduled</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kapan on-condition versus scheduled dalam kapan on-condition versus scheduled</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kapan on-condition versus scheduled") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan on-condition versus scheduled dalam kapan on-condition versus scheduled</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kapan on-condition versus scheduled") dan subbab berikutnya ("Sintesis sementara mengenai kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kapan on-condition versus scheduled dalam kapan on-condition versus scheduled</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme kapan on-condition versus scheduled langkah demi langkah; Bukti, data, dan contoh pendukung kapan on-condition versus scheduled; Penerapan kapan on-condition versus scheduled pada kasus nyata; Batas keabsahan dan kegagalan model kapan on-condition versus scheduled. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme kapan on-condition versus scheduled langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kapan on-condition versus scheduled langkah demi langkah dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kapan on-condition versus scheduled langkah demi langkah") dan subbab berikutnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan kapan on-condition versus scheduled pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan on-condition versus scheduled pada kasus nyata dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Pokok kegagalan model kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kapan on-condition versus scheduled dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") dan subbab berikutnya ("Pertanyaan terbuka terkait kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kapan on-condition versus scheduled dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Batas keabsahan uraian tentang kapan on-condition versus scheduled</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme kapan on-condition versus scheduled langkah demi langkah; Batas keabsahan dan kegagalan model kapan on-condition versus scheduled; Sejarah singkat pemahaman tentang kapan on-condition versus scheduled; Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang kapan on-condition versus scheduled sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme kapan on-condition versus scheduled langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kapan on-condition versus scheduled langkah demi langkah dalam batas keabsahan uraian tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang kapan on-condition versus scheduled</li>
    <li>Pokok kegagalan model kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Mekanisme kapan on-condition versus scheduled langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan on-condition versus scheduled dalam batas keabsahan uraian tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kapan on-condition versus scheduled dalam batas keabsahan uraian tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled dalam batas keabsahan uraian tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
