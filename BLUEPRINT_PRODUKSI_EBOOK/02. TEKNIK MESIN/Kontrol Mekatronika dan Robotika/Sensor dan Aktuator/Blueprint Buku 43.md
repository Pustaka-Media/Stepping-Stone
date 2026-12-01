<h1>Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</h1>

<h2>Daftar Bab Buku 43</h2>

<p><strong>Batas Cakupan:</strong> Sensor kedekatan (proximity): induktif (target logam), kapasitif (target non-logam), magnetik (reed switch, sensor hall), ultrasonik switch, fotoelektrik (through-beam, retro-reflective, diffuse — dengan background suppression); istilah sensing distance, hysteresis, frekuensi switching; output NPN/PNP, NO/NC; wiring 2-, 3-, 4-kawat; pemilihan terhadap target, lingkungan, dan kecepatan; debounce dan proteksi noise. Sensor jarak dan proximity dalam persepsi robot ada di Buku 32 (Kontrol Mekatronika dan Robotika); di sini jenis, output, dan pemasangannya. TIDAK membahas desain osilator/TX-RX di tingkat elektronik (milik cabang Elektronika, Semikonduktor, dan Mikroelektronika di bidang 04 KELISTRIKAN), tidak membahas keselamatan fungsional dan safety-rated sensor (milik Buku 22 di rumpun PLC, SCADA, dan Otomasi Pabrik dan rumpun K3 dan Ergonomi Industri), dan tidak membahas pemilihan saklar listrik detail untuk panel (di luar cakupan seri ini)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar wiring 2-, 3-, 4-kawat; Penerapan wiring 2-, 3-, 4-kawat pada kasus nyata; Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wiring 2- dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</li>
    <li>Pokok hubungan dasar wiring 2- pada subbab ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan wiring 2-, 3-, 4-kawat pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan wiring 2-, 3-, 4-kawat pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan wiring 2- dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar wiring 2-, 3-, 4-kawat") dan subbab berikutnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai wiring 2- dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan wiring 2-, 3-, 4-kawat pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wiring 2- dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini; Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah; Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat; Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wiring 2- dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme wiring 2- dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</li>
    <li>Pokok 4-kawat langkah demi langkah pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model wiring 2- pada subbab ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai wiring 2- dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam wiring 2- dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan wiring 2-, 3-, 4-kawat dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pendalaman: sensor kedekatan (proximity): induktif (target logam)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini; Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata; Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam); Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: sensor kedekatan (proximity): induktif (target logam) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sensor kedekatan (proximity): induktif (target logam) dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: sensor kedekatan (proximity): induktif (target logam). Ruang subbab berikutnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam) dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam) dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam) dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam) dalam pendalaman: sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui bukti, data, dan contoh pendukung sensor kedekatan (proximity): induktif (target logam); Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata; Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam); Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik sensor kedekatan (proximity): induktif (target logam) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sensor kedekatan (proximity): induktif (target logam) pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ruang subbab berikutnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam) dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam) dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam) dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam) dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching; Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata; Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hubungan dasar istilah sensing distance pada subbab ini</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada kasus nyata pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Sintesis sementara mengenai istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai istilah sensing distance dalam bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Pertanyaan terbuka seputar output NPN/PNP, NO/NC</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC; Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC; Penerapan output NPN/PNP, NO/NC pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar output NPN/PNP, NO/NC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian output NPN/PNP dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC</li>
    <li>Pokok hubungan dasar output NPN/PNP pada subbab ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung output NPN/PNP pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC") dan subbab berikutnya ("Penerapan output NPN/PNP, NO/NC pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan output NPN/PNP, NO/NC pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan output NPN/PNP dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada kasus nyata pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC") dan subbab berikutnya ("Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai output NPN/PNP dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Penerapan output NPN/PNP, NO/NC pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan di sini jenis, output, dan pemasangannya</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya; Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya; Batas keabsahan dan kegagalan model di sini jenis, output, dan pemasangannya; Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan di sini jenis, output, dan pemasangannya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok hubungan dasar di sini jenis pada subbab ini</li>
    <li>Pokok output pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung di sini jenis pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Batas keabsahan dan kegagalan model di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok kegagalan model di sini jenis pada subbab ini</li>
    <li>Pokok output pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai di sini jenis dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait di sini jenis dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Sintesis sementara mengenai di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini jenis dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah; Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata; Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam); Sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam) dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam). Ruang subbab sebelumnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam) dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sensor kedekatan (proximity): induktif (target logam) dalam sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam)</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang sensor kedekatan (proximity): induktif (target logam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sensor kedekatan (proximity): induktif (target logam); Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah; Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sensor kedekatan (proximity): induktif (target logam) dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar sensor kedekatan (proximity): induktif (target logam) pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sensor kedekatan (proximity): induktif (target logam) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sensor kedekatan (proximity): induktif (target logam)") dan subbab berikutnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sensor kedekatan (proximity): induktif (target logam) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam) dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan sensor kedekatan (proximity): induktif (target logam) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sensor kedekatan (proximity): induktif (target logam) dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan sensor kedekatan (proximity): induktif (target logam) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sensor kedekatan (proximity): induktif (target logam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching; Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah; Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching; Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hubungan dasar istilah sensing distance pada subbab ini</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme istilah sensing distance dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung istilah sensing distance pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah") dan subbab berikutnya ("Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan istilah sensing distance dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada kasus nyata pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai istilah sensing distance dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Penerapan istilah sensing distance, hysteresis, frekuensi switching pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan istilah sensing distance dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam istilah sensing distance dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian pemilihan terhadap target, lingkungan, dan kecepatan dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pemilihan terhadap target, lingkungan, dan kecepatan; Bukti, data, dan contoh pendukung pemilihan terhadap target, lingkungan, dan kecepatan; Penerapan pemilihan terhadap target, lingkungan, dan kecepatan pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pemilihan terhadap target, lingkungan, dan kecepatan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pemilihan terhadap target dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok lingkungan pada subbab ini</li>
    <li>Pokok dan kecepatan pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pemilihan terhadap target, lingkungan, dan kecepatan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pemilihan terhadap target, lingkungan, dan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok hubungan dasar pemilihan terhadap target pada subbab ini</li>
    <li>Pokok lingkungan pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian pemilihan terhadap target, lingkungan, dan kecepatan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung pemilihan terhadap target, lingkungan, dan kecepatan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung pemilihan terhadap target, lingkungan, dan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pemilihan terhadap target pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pemilihan terhadap target, lingkungan, dan kecepatan") dan subbab berikutnya ("Penerapan pemilihan terhadap target, lingkungan, dan kecepatan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan pemilihan terhadap target, lingkungan, dan kecepatan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pemilihan terhadap target dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok lingkungan pada subbab ini</li>
    <li>Pokok dan kecepatan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pemilihan terhadap target, lingkungan, dan kecepatan") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pemilihan terhadap target, lingkungan, dan kecepatan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model pemilihan terhadap target, lingkungan, dan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok kegagalan model pemilihan terhadap target pada subbab ini</li>
    <li>Pokok lingkungan pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Ruang subbab sebelumnya ("Penerapan pemilihan terhadap target, lingkungan, dan kecepatan pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai pemilihan terhadap target, lingkungan, dan kecepatan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai pemilihan terhadap target, lingkungan, dan kecepatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pemilihan terhadap target dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan</li>
    <li>Pokok lingkungan pada subbab ini</li>
    <li>Pokok dan kecepatan pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: pemilihan terhadap target, lingkungan, dan kecepatan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pemilihan terhadap target, lingkungan, dan kecepatan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching; Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching; Batas keabsahan dan kegagalan model istilah sensing distance, hysteresis, frekuensi switching; Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hubungan dasar istilah sensing distance pada subbab ini</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung istilah sensing distance pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Batas keabsahan dan kegagalan model istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok kegagalan model istilah sensing distance pada subbab ini</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai istilah sensing distance dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait istilah sensing distance dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Sejarah singkat pemahaman tentang istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang istilah sensing distance dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan istilah sensing distance dalam model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar output NPN/PNP, NO/NC; Mekanisme output NPN/PNP, NO/NC langkah demi langkah; Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC; Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar output NPN/PNP pada subbab ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme output NPN/PNP, NO/NC langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme output NPN/PNP, NO/NC langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme output NPN/PNP dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok NO/NC langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar output NPN/PNP, NO/NC") dan subbab berikutnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model output NPN/PNP pada subbab ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme output NPN/PNP, NO/NC langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai output NPN/PNP dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") dan subbab berikutnya ("Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang output NPN/PNP dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai output NPN/PNP, NO/NC") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan output NPN/PNP dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC") dan subbab berikutnya ("Sintesis sementara mengenai output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai output NPN/PNP dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan output NPN/PNP, NO/NC dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya; Mekanisme di sini jenis, output, dan pemasangannya langkah demi langkah; Penerapan di sini jenis, output, dan pemasangannya pada kasus nyata; Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok hubungan dasar di sini jenis pada subbab ini</li>
    <li>Pokok output pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Ruang subbab berikutnya ("Mekanisme di sini jenis, output, dan pemasangannya langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme di sini jenis, output, dan pemasangannya langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya langkah demi langkah pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Penerapan di sini jenis, output, dan pemasangannya pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan di sini jenis, output, dan pemasangannya pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada kasus nyata pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme di sini jenis, output, dan pemasangannya langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Penerapan di sini jenis, output, dan pemasangannya pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Sintesis sementara mengenai di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini jenis dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Output NPN/PNP, NO/NC</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini; Mekanisme output NPN/PNP, NO/NC langkah demi langkah; Penerapan output NPN/PNP, NO/NC pada kasus nyata; Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan output NPN/PNP, NO/NC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme output NPN/PNP, NO/NC langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme output NPN/PNP, NO/NC langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC langkah demi langkah pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Pengertian output NPN/PNP, NO/NC dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan output NPN/PNP, NO/NC pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan output NPN/PNP, NO/NC pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada kasus nyata pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Mekanisme output NPN/PNP, NO/NC langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam output NPN/PNP, NO/NC</li>
    <li>Pokok kegagalan model output NPN/PNP pada subbab ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Penerapan output NPN/PNP, NO/NC pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait output NPN/PNP, NO/NC") dan subbab berikutnya ("Sintesis sementara mengenai output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai output NPN/PNP dalam output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Teknik analisis terkait di sini jenis, output, dan pemasangannya</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya; Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya; Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya; Perbandingan dengan pendekatan lain dalam di sini jenis, output, dan pemasangannya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait di sini jenis, output, dan pemasangannya sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait di sini jenis, output, dan pemasangannya</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung di sini jenis pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait di sini jenis, output, dan pemasangannya. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai di sini jenis dalam teknik analisis terkait di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan di sini jenis dalam teknik analisis terkait di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam di sini jenis dalam teknik analisis terkait di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait di sini jenis, output, dan pemasangannya. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan di sini jenis, output, dan pemasangannya") dan subbab berikutnya ("Sintesis sementara mengenai di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai di sini jenis, output, dan pemasangannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini jenis dalam teknik analisis terkait di sini jenis, output, dan pemasangannya</li>
    <li>Pokok output pada subbab ini</li>
    <li>Pokok dan pemasangannya pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait di sini jenis, output, dan pemasangannya dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam di sini jenis, output, dan pemasangannya") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Istilah sensing distance, hysteresis, frekuensi switching</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini; Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah; Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching; Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan istilah sensing distance, hysteresis, frekuensi switching sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian istilah sensing distance dalam istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab berikutnya ("Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme istilah sensing distance dalam istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Pengertian istilah sensing distance, hysteresis, frekuensi switching dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait istilah sensing distance dalam istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme istilah sensing distance, hysteresis, frekuensi switching langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan istilah sensing distance dalam istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini istilah sensing distance, hysteresis, frekuensi switching dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait istilah sensing distance, hysteresis, frekuensi switching") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam istilah sensing distance, hysteresis, frekuensi switching</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam istilah sensing distance dalam istilah sensing distance, hysteresis, frekuensi switching</li>
    <li>Pokok hysteresis pada subbab ini</li>
    <li>Pokok frekuensi switching pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam istilah sensing distance, hysteresis, frekuensi switching. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan istilah sensing distance, hysteresis, frekuensi switching") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Contoh penerapan gagasan wiring 2-, 3-, 4-kawat</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini; Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah; Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat; Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan wiring 2-, 3-, 4-kawat sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wiring 2- dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan wiring 2-, 3-, 4-kawat dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme wiring 2- dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat langkah demi langkah pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Pengertian wiring 2-, 3-, 4-kawat dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok kegagalan model wiring 2- pada subbab ini</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Mekanisme wiring 2-, 3-, 4-kawat langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai wiring 2- dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas; dimensi hitung terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model wiring 2-, 3-, 4-kawat") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam wiring 2- dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai wiring 2-, 3-, 4-kawat") dan subbab berikutnya ("Sintesis sementara mengenai wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai wiring 2-, 3-, 4-kawat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wiring 2- dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat</li>
    <li>Pokok 4-kawat pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan wiring 2-, 3-, 4-kawat. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam wiring 2-, 3-, 4-kawat") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Debounce dan proteksi noise. Sensor jarak dan proximity dalam</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme debounce dan proteksi noise. Sensor jarak dan proximity dalam langkah demi langkah; Bukti, data, dan contoh pendukung debounce dan proteksi noise. Sensor jarak dan proximity dalam; Salah tafsir yang lazim mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam; Pertanyaan terbuka terkait debounce dan proteksi noise. Sensor jarak dan proximity dalam. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan debounce dan proteksi noise. Sensor jarak dan proximity dalam sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme debounce dan proteksi noise. Sensor jarak dan proximity dalam langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam langkah demi langkah pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung debounce pada subbab ini</li>
    <li>Kerangka: aktuator mengubah sinyal kendali menjadi gerak mekanik; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab sebelumnya ("Mekanisme debounce dan proteksi noise. Sensor jarak dan proximity dalam langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung debounce dan proteksi noise. Sensor jarak dan proximity dalam") dan subbab berikutnya ("Pertanyaan terbuka terkait debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini debounce dan proteksi noise. Sensor jarak dan proximity dalam dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam") dan subbab berikutnya ("Sejarah singkat pemahaman tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam pada subbab ini</li>
    <li>Kerangka: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti; dimensi hitung terkait: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait debounce dan proteksi noise. Sensor jarak dan proximity dalam") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: LVDT mengukur 0,25 mm sampai 250 mm tanpa gesekan inti</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang debounce dan proteksi noise. Sensor jarak dan proximity dalam") dan subbab berikutnya ("Sintesis sementara mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai debounce dan proteksi noise. Sensor jarak dan proximity dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai debounce dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam</li>
    <li>Pokok proteksi noise. Sensor jarak pada subbab ini</li>
    <li>Pokok proximity dalam pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam debounce dan proteksi noise. Sensor jarak dan proximity dalam") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Model teoretis untuk output NPN/PNP, NO/NC</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme output NPN/PNP, NO/NC langkah demi langkah; Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC; Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC; Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk output NPN/PNP, NO/NC sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme output NPN/PNP, NO/NC langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme output NPN/PNP dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung output NPN/PNP pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Mekanisme output NPN/PNP, NO/NC langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok kegagalan model output NPN/PNP pada subbab ini</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung output NPN/PNP, NO/NC") dan subbab berikutnya ("Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang output NPN/PNP dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; kerangka kerja terkait: strain gauge: faktor gauge ±2 untuk foil logam</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model output NPN/PNP, NO/NC") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan output NPN/PNP dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang output NPN/PNP, NO/NC") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam output NPN/PNP dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: sinyal standar 4-20 mA kebal gangguan dan putus terdeteksi; kerangka kerja terkait: encoder inkremental menghitung pulsa; absolut membaca kode posisi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk output NPN/PNP, NO/NC dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan output NPN/PNP, NO/NC") dan subbab berikutnya ("Sintesis sementara mengenai output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai output NPN/PNP, NO/NC</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai output NPN/PNP dalam model teoretis untuk output NPN/PNP, NO/NC</li>
    <li>Pokok NO/NC pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk output NPN/PNP, NO/NC. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam output NPN/PNP, NO/NC") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Sensor dan Aktuator). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; kerangka kerja terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: encoder inkremental menghitung pulsa; absolut membaca kode posisi; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: servo berumpan-balik tertutup; stepper umumnya terbuka; dimensi hitung terkait: aktuator mengubah sinyal kendali menjadi gerak mekanik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: RTD Pt100 linear; termokopel berjangkauan suhu lebih lebar; dimensi hitung terkait: servo berumpan-balik tertutup; stepper umumnya terbuka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: strain gauge: faktor gauge ±2 untuk foil logam; dimensi hitung terkait: karakteristik statis: linearitas, histeresis, resolusi, sensitivitas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: mata Mesin: Proximity Switch Induktif, Kapasitif, dan Fotoelektrik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
