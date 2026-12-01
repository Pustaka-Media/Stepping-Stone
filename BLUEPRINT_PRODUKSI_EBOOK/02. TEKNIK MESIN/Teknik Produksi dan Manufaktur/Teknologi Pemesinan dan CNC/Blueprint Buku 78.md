<h1>CNC dari Nol: Sumbu, G-Code, dan M-Code</h1>

<h2>Daftar Bab Buku 78</h2>

<p><strong>Batas Cakupan:</strong> Mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary); G-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08, M30); offset kerja dan tool offset; DNC dan program transfer; simulasi kering (dry run) dan keselamatan saat menjalankan program; contoh program bubut CNC sederhana; perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik Produksi dan Manufaktur)). TIDAK membahas CAD/CAM dan pemrograman otomatis (milik Buku 79 (Teknik Produksi dan Manufaktur)), tidak membahas perancangan kontrol mesin elektronik (milik bidang 04 KELISTRIKAN), dan tidak membahas sinkronisasi multi-channel penuh (di luar cakupan seri ini)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: CNC dari Nol: Sumbu, G-Code, dan M-Code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian simulasi kering (dry run) dan keselamatan saat menjalankan dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar simulasi kering (dry run) dan keselamatan saat menjalankan; Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan; Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian simulasi kering (dry run) dan keselamatan saat menjalankan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian simulasi kering (dry run) dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok hubungan dasar simulasi kering (dry run) pada subbab ini</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Pengertian simulasi kering (dry run) dan keselamatan saat menjalankan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung simulasi kering (dry run) pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok kegagalan model simulasi kering (dry run) pada subbab ini</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai simulasi kering (dry run) dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Sejarah singkat pemahaman tentang simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang simulasi kering (dry run) dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan simulasi kering (dry run) dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik; Bukti, data, dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik; Batas keabsahan dan kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Batas keabsahan dan kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui besaran penentu dan hubungan dasar contoh program bubut CNC sederhana; Mekanisme contoh program bubut CNC sederhana langkah demi langkah; Penerapan contoh program bubut CNC sederhana pada kasus nyata; Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar contoh program bubut CNC sederhana pada subbab ini</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme contoh program bubut CNC sederhana langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme contoh program bubut CNC sederhana langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme contoh program bubut CNC sederhana langkah demi langkah dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar contoh program bubut CNC sederhana") dan subbab berikutnya ("Penerapan contoh program bubut CNC sederhana pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan contoh program bubut CNC sederhana pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan contoh program bubut CNC sederhana pada kasus nyata dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme contoh program bubut CNC sederhana langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model contoh program bubut CNC sederhana pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan contoh program bubut CNC sederhana pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai contoh program bubut CNC sederhana dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan contoh program bubut CNC sederhana dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui mekanisme contoh program bubut CNC sederhana langkah demi langkah; Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana; Salah tafsir yang lazim mengenai contoh program bubut CNC sederhana; Pertanyaan terbuka terkait contoh program bubut CNC sederhana. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme contoh program bubut CNC sederhana langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme contoh program bubut CNC sederhana langkah demi langkah dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh program bubut CNC sederhana pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme contoh program bubut CNC sederhana langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai contoh program bubut CNC sederhana dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana") dan subbab berikutnya ("Pertanyaan terbuka terkait contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait contoh program bubut CNC sederhana dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai contoh program bubut CNC sederhana") dan subbab berikutnya ("Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang contoh program bubut CNC sederhana dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait contoh program bubut CNC sederhana") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam contoh program bubut CNC sederhana dalam perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami contoh program bubut CNC sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini; Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah; Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata; Batas keabsahan dan kegagalan model g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab berikutnya ("Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok kegagalan model g-code (G00 pada subbab ini</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") dan subbab berikutnya ("Sejarah singkat pemahaman tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan g-code (G00 dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada offset kerja dan tool offset</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini; Mekanisme offset kerja dan tool offset langkah demi langkah; Bukti, data, dan contoh pendukung offset kerja dan tool offset; Penerapan offset kerja dan tool offset pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada offset kerja dan tool offset sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian offset kerja dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Ruang subbab berikutnya ("Mekanisme offset kerja dan tool offset langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme offset kerja dan tool offset langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme offset kerja dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok tool offset langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Ruang subbab sebelumnya ("Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung offset kerja pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Ruang subbab sebelumnya ("Mekanisme offset kerja dan tool offset langkah demi langkah") dan subbab berikutnya ("Penerapan offset kerja dan tool offset pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan offset kerja dan tool offset pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan offset kerja dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok tool offset pada kasus nyata pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung offset kerja dan tool offset") dan subbab berikutnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait offset kerja dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada offset kerja dan tool offset. Ruang subbab sebelumnya ("Penerapan offset kerja dan tool offset pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai offset kerja dalam besaran dan hubungan kunci pada offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk offset kerja dan tool offset</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar offset kerja dan tool offset; Bukti, data, dan contoh pendukung offset kerja dan tool offset; Batas keabsahan dan kegagalan model offset kerja dan tool offset. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk offset kerja dan tool offset sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian offset kerja dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk offset kerja dan tool offset. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok hubungan dasar offset kerja pada subbab ini</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung offset kerja pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk offset kerja dan tool offset. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar offset kerja dan tool offset") dan subbab berikutnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok kegagalan model offset kerja pada subbab ini</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung offset kerja dan tool offset") dan subbab berikutnya ("Salah tafsir yang lazim mengenai offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai offset kerja dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") dan subbab berikutnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait offset kerja dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk offset kerja dan tool offset. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai offset kerja dan tool offset") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan offset kerja dalam model teoretis untuk offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang contoh program bubut CNC sederhana</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui mekanisme contoh program bubut CNC sederhana langkah demi langkah; Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana; Penerapan contoh program bubut CNC sederhana pada kasus nyata; Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang contoh program bubut CNC sederhana sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme contoh program bubut CNC sederhana langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme contoh program bubut CNC sederhana langkah demi langkah dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung contoh program bubut CNC sederhana pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Mekanisme contoh program bubut CNC sederhana langkah demi langkah") dan subbab berikutnya ("Penerapan contoh program bubut CNC sederhana pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan contoh program bubut CNC sederhana pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan contoh program bubut CNC sederhana pada kasus nyata dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung contoh program bubut CNC sederhana") dan subbab berikutnya ("Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Pokok kegagalan model contoh program bubut CNC sederhana pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Penerapan contoh program bubut CNC sederhana pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang contoh program bubut CNC sederhana dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang contoh program bubut CNC sederhana dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model contoh program bubut CNC sederhana") dan subbab berikutnya ("Sintesis sementara mengenai contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai contoh program bubut CNC sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai contoh program bubut CNC sederhana dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang contoh program bubut CNC sederhana. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang contoh program bubut CNC sederhana") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh penerapan gagasan offset kerja dan tool offset</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini; Mekanisme offset kerja dan tool offset langkah demi langkah; Batas keabsahan dan kegagalan model offset kerja dan tool offset; Pertanyaan terbuka terkait offset kerja dan tool offset. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan offset kerja dan tool offset sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian offset kerja dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan offset kerja dan tool offset. Ruang subbab berikutnya ("Mekanisme offset kerja dan tool offset langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme offset kerja dan tool offset langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme offset kerja dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok tool offset langkah demi langkah pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok kegagalan model offset kerja pada subbab ini</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme offset kerja dan tool offset langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait offset kerja dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam offset kerja dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan offset kerja dan tool offset. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait offset kerja dan tool offset") dan subbab berikutnya ("Sintesis sementara mengenai offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai offset kerja dalam contoh penerapan gagasan offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik; Penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata; Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Penerapan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pertanyaan terbuka seputar offset kerja dan tool offset</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar offset kerja dan tool offset; Penerapan offset kerja dan tool offset pada kasus nyata; Batas keabsahan dan kegagalan model offset kerja dan tool offset. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar offset kerja dan tool offset sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian offset kerja dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar offset kerja dan tool offset. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok hubungan dasar offset kerja pada subbab ini</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian offset kerja dan tool offset dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan offset kerja dan tool offset pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan offset kerja dan tool offset pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan offset kerja dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok tool offset pada kasus nyata pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar offset kerja dan tool offset. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar offset kerja dan tool offset") dan subbab berikutnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok kegagalan model offset kerja pada subbab ini</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar offset kerja dan tool offset. Ruang subbab sebelumnya ("Penerapan offset kerja dan tool offset pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang offset kerja dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar offset kerja dan tool offset dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model offset kerja dan tool offset") dan subbab berikutnya ("Sintesis sementara mengenai offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai offset kerja dan tool offset</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai offset kerja dalam pertanyaan terbuka seputar offset kerja dan tool offset</li>
    <li>Pokok tool offset pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar offset kerja dan tool offset. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang offset kerja dan tool offset") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui mekanisme mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) langkah demi langkah; Bukti, data, dan contoh pendukung mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary); Penerapan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada kasus nyata; Pertanyaan terbuka terkait mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung mesin CNC: arsitektur (bed pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) langkah demi langkah") dan subbab berikutnya ("Penerapan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") dan subbab berikutnya ("Pertanyaan terbuka terkait mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Ruang subbab sebelumnya ("Penerapan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam mesin CNC: arsitektur (bed dalam pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)</li>
    <li>Pokok spindle pada subbab ini</li>
    <li>Pokok axis X/Y/Z pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan mesin CNC: arsitektur (bed, spindle, axis X/Y/Z, rotary)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Salah tafsir yang lazim tentang DNC dan program transfer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui besaran penentu dan hubungan dasar DNC dan program transfer; Bukti, data, dan contoh pendukung DNC dan program transfer; Penerapan DNC dan program transfer pada kasus nyata; Batas keabsahan dan kegagalan model DNC dan program transfer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang DNC dan program transfer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar DNC dan program transfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok hubungan dasar DNC pada subbab ini</li>
    <li>Pokok program transfer pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang DNC dan program transfer. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung DNC dan program transfer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung DNC dan program transfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DNC pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: G90 absolut; G91 inkremental</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang DNC dan program transfer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DNC dan program transfer") dan subbab berikutnya ("Penerapan DNC dan program transfer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan DNC dan program transfer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DNC dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok program transfer pada kasus nyata pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang DNC dan program transfer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DNC dan program transfer") dan subbab berikutnya ("Batas keabsahan dan kegagalan model DNC dan program transfer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model DNC dan program transfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok kegagalan model DNC pada subbab ini</li>
    <li>Pokok program transfer pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang DNC dan program transfer. Ruang subbab sebelumnya ("Penerapan DNC dan program transfer pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DNC dan program transfer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai DNC dan program transfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DNC dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok program transfer pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang DNC dan program transfer. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model DNC dan program transfer") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DNC dan program transfer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam DNC dan program transfer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DNC dalam salah tafsir yang lazim tentang DNC dan program transfer</li>
    <li>Pokok program transfer pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang DNC dan program transfer. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DNC dan program transfer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08; Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah; Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian g-code (G00 dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok hubungan dasar g-code (G00 pada subbab ini</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); kerangka kerja terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme g-code (G00 dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") dan subbab berikutnya ("Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan g-code (G00 dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Mekanisme g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 langkah demi langkah") dan subbab berikutnya ("Sintesis sementara mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai g-code (G00 dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08</li>
    <li>Pokok g02/03 pada subbab ini</li>
    <li>Pokok g54–59) pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08. Ruang subbab sebelumnya ("Penerapan g-code (G00, G01, G02/03, G54–59) dan M-code (M03, M05, M08 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini; Mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah; Salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik; Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab berikutnya ("Mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Pengertian perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G96 kecepatan potong konstan; G97 putaran konstan; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") dan subbab berikutnya ("Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam perbandingan 3-axis versus multi-axis (milik Buku 80 (Teknik") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui mekanisme simulasi kering (dry run) dan keselamatan saat menjalankan langkah demi langkah; Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan; Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan; Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme simulasi kering (dry run) dan keselamatan saat menjalankan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme simulasi kering (dry run) dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; kerangka kerja terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung simulasi kering (dry run) pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Mekanisme simulasi kering (dry run) dan keselamatan saat menjalankan langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok kegagalan model simulasi kering (dry run) pada subbab ini</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; kerangka kerja terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai simulasi kering (dry run) dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan simulasi kering (dry run) dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: umur pahat Taylor: V T^n = C</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam simulasi kering (dry run) dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan simulasi kering (dry run) dan keselamatan saat menjalankan") dan subbab berikutnya ("Sintesis sementara mengenai simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai simulasi kering (dry run) dan keselamatan saat menjalankan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai simulasi kering (dry run) dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan</li>
    <li>Pokok keselamatan saat menjalankan pada subbab ini</li>
    <li>Kerangka: G90 absolut; G91 inkremental; dimensi hitung terkait: laju penghasilan geram menentukan waktu pemesinan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar simulasi kering (dry run) dan keselamatan saat menjalankan. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam simulasi kering (dry run) dan keselamatan saat menjalankan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "CNC dari Nol: Sumbu, G-Code, dan M-Code" (Bidang Teknik Mesin, cabang Teknik Produksi dan Manufaktur, kelompok Teknologi Pemesinan dan CNC). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: umur pahat Taylor: V T^n = C; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kekasaran permukaan memburuk dengan feed besar; dimensi hitung terkait: M03/M04/M05 mengatur arah dan henti spindel</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: putaran spindel n = 1000 Cs / (pi D); dimensi hitung terkait: G96 kecepatan potong konstan; G97 putaran konstan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; dimensi hitung terkait: kekasaran permukaan memburuk dengan feed besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: laju penghasilan geram menentukan waktu pemesinan; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: M03/M04/M05 mengatur arah dan henti spindel; kerangka kerja terkait: putaran spindel n = 1000 Cs / (pi D)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: CNC dari Nol: Sumbu, G-Code, dan M-Code. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
