<h1>Sistem yang Andal: Reliability Block Diagram dan Fault Tree</h1>

<h2>Daftar Bab Buku 04</h2>

<p><strong>Batas Cakupan:</strong> Diagram blok keandalan (RBD): seri, paralel, k-out-of-n, redundancy dan diversity; fault tree analysis (FTA): top event, gerbang AND/OR, basic events, minimal cut sets; event tree sekilas; kapan RBD dan kapan FTA; perhitungan R(t) sistem dari komponen. TIDAK membahas FTA sebagai metode RCA investigasi insiden (milik Buku 12 (Rekayasa Terapan dan Keandalan)), tidak membahas desain redundansi perangkat keselamatan SIL/PL (milik rumpun PLC, SCADA, dan Otomasi Pabrik di Kontrol Mekatronika dan Robotika), dan tidak membahas perancangan sirkuit keandalan elektronik (milik bidang 04 KELISTRIKAN)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; dimensi hitung terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n; Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah; Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian diagram blok keandalan (RBD): seri dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok hubungan dasar diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme diagram blok keandalan (RBD): seri dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n langkah demi langkah pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan diagram blok keandalan (RBD): seri dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada kasus nyata pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok kegagalan model diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang diagram blok keandalan (RBD): seri dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri dalam teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui mekanisme kapan RBD dan kapan FTA langkah demi langkah; Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA; Pertanyaan terbuka terkait kapan RBD dan kapan FTA; Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme kapan RBD dan kapan FTA langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kapan RBD dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</li>
    <li>Pokok kegagalan model kapan RBD pada subbab ini</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Mekanisme kapan RBD dan kapan FTA langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kapan RBD dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan RBD dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kapan RBD dan kapan FTA") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kapan RBD dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui besaran penentu dan hubungan dasar perhitungan R(t) sistem dari komponen; Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen; Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen; Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Sintesis sementara mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perhitungan R(t) sistem dari komponen dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan perhitungan R(t) sistem dari komponen dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Fault tree analysis (FTA): top event, gerbang AND/OR, basic</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung fault tree analysis (FTA): top event, gerbang AND/OR, basic; Penerapan fault tree analysis (FTA): top event, gerbang AND/OR, basic pada kasus nyata; Pertanyaan terbuka terkait fault tree analysis (FTA): top event, gerbang AND/OR, basic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fault tree analysis (FTA): top event dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fault tree analysis (FTA): top event pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan fault tree analysis (FTA): top event, gerbang AND/OR, basic pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan fault tree analysis (FTA): top event, gerbang AND/OR, basic pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fault tree analysis (FTA): top event dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada kasus nyata pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fault tree analysis (FTA): top event, gerbang AND/OR, basic") dan subbab berikutnya ("Pertanyaan terbuka terkait fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait fault tree analysis (FTA): top event dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini fault tree analysis (FTA): top event, gerbang AND/OR, basic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan fault tree analysis (FTA): top event, gerbang AND/OR, basic pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fault tree analysis (FTA): top event dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini fault tree analysis (FTA): top event, gerbang AND/OR, basic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teknik analisis terkait perhitungan R(t) sistem dari komponen</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian perhitungan R(t) sistem dari komponen dan kedudukannya dalam bab ini; Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah; Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen; Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait perhitungan R(t) sistem dari komponen sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian perhitungan R(t) sistem dari komponen dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian perhitungan R(t) sistem dari komponen dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait perhitungan R(t) sistem dari komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Pengertian perhitungan R(t) sistem dari komponen dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Pokok kegagalan model perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait perhitungan R(t) sistem dari komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait perhitungan R(t) sistem dari komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Sintesis sementara mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perhitungan R(t) sistem dari komponen dalam teknik analisis terkait perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); kerangka kerja terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada event tree sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui bukti, data, dan contoh pendukung event tree sekilas; Salah tafsir yang lazim mengenai event tree sekilas; Sejarah singkat pemahaman tentang event tree sekilas; Teknik pengukuran yang terkait dengan event tree sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada event tree sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada event tree sekilas</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung event tree sekilas pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai event tree sekilas dalam besaran dan hubungan kunci pada event tree sekilas</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada event tree sekilas. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung event tree sekilas") dan subbab berikutnya ("Sejarah singkat pemahaman tentang event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang event tree sekilas dalam besaran dan hubungan kunci pada event tree sekilas</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada event tree sekilas. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai event tree sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan event tree sekilas dalam besaran dan hubungan kunci pada event tree sekilas</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang event tree sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam event tree sekilas dalam besaran dan hubungan kunci pada event tree sekilas</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada event tree sekilas. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk kapan RBD dan kapan FTA</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui besaran penentu dan hubungan dasar kapan RBD dan kapan FTA; Mekanisme kapan RBD dan kapan FTA langkah demi langkah; Penerapan kapan RBD dan kapan FTA pada kasus nyata; Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk kapan RBD dan kapan FTA sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok hubungan dasar kapan RBD pada subbab ini</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk kapan RBD dan kapan FTA. Ruang subbab berikutnya ("Mekanisme kapan RBD dan kapan FTA langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kapan RBD dan kapan FTA langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kapan RBD dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA langkah demi langkah pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kapan RBD dan kapan FTA") dan subbab berikutnya ("Penerapan kapan RBD dan kapan FTA pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan kapan RBD dan kapan FTA pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan RBD dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada kasus nyata pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk kapan RBD dan kapan FTA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kapan RBD dan kapan FTA langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kegagalan model kapan RBD pada subbab ini</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Penerapan kapan RBD dan kapan FTA pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kapan RBD dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk kapan RBD dan kapan FTA dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan RBD dan kapan FTA") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan RBD dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kapan RBD dan kapan FTA") dan subbab berikutnya ("Sintesis sementara mengenai kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kapan RBD dan kapan FTA</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kapan RBD dalam model teoretis untuk kapan RBD dan kapan FTA</li>
    <li>Pokok kapan FTA pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk kapan RBD dan kapan FTA. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan RBD dan kapan FTA") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Bukti dan data mengenai event tree sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian event tree sekilas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar event tree sekilas; Mekanisme event tree sekilas langkah demi langkah; Bukti, data, dan contoh pendukung event tree sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai event tree sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian event tree sekilas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian event tree sekilas dalam bukti dan data mengenai event tree sekilas</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; dimensi hitung terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai event tree sekilas. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai event tree sekilas</li>
    <li>Pokok hubungan dasar event tree sekilas pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai event tree sekilas. Ruang subbab sebelumnya ("Pengertian event tree sekilas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme event tree sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme event tree sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme event tree sekilas langkah demi langkah dalam bukti dan data mengenai event tree sekilas</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai event tree sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar event tree sekilas") dan subbab berikutnya ("Bukti, data, dan contoh pendukung event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai event tree sekilas</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung event tree sekilas pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme event tree sekilas langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai event tree sekilas</li>
    <li>Pokok kegagalan model event tree sekilas pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung event tree sekilas") dan subbab berikutnya ("Pertanyaan terbuka terkait event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait event tree sekilas dalam bukti dan data mengenai event tree sekilas</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai event tree sekilas. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model event tree sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan event tree sekilas dalam bukti dan data mengenai event tree sekilas</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai event tree sekilas. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pertanyaan terbuka seputar event tree sekilas</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui besaran penentu dan hubungan dasar event tree sekilas; Mekanisme event tree sekilas langkah demi langkah; Bukti, data, dan contoh pendukung event tree sekilas; Pertanyaan terbuka terkait event tree sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar event tree sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Pokok hubungan dasar event tree sekilas pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; dimensi hitung terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar event tree sekilas. Ruang subbab berikutnya ("Mekanisme event tree sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme event tree sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme event tree sekilas langkah demi langkah dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar event tree sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar event tree sekilas") dan subbab berikutnya ("Bukti, data, dan contoh pendukung event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung event tree sekilas pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar event tree sekilas. Ruang subbab sebelumnya ("Mekanisme event tree sekilas langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait event tree sekilas dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar event tree sekilas. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung event tree sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam event tree sekilas dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar event tree sekilas. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait event tree sekilas") dan subbab berikutnya ("Sintesis sementara mengenai event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai event tree sekilas dalam pertanyaan terbuka seputar event tree sekilas</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar fault tree analysis (FTA): top event, gerbang AND/OR, basic; Batas keabsahan dan kegagalan model fault tree analysis (FTA): top event, gerbang AND/OR, basic; Salah tafsir yang lazim mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fault tree analysis (FTA): top event dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok hubungan dasar fault tree analysis (FTA): top event pada subbab ini</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Pengertian fault tree analysis (FTA): top event, gerbang AND/OR, basic dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok kegagalan model fault tree analysis (FTA): top event pada subbab ini</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fault tree analysis (FTA): top event, gerbang AND/OR, basic") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fault tree analysis (FTA): top event dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fault tree analysis (FTA): top event, gerbang AND/OR, basic") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fault tree analysis (FTA): top event dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); dimensi hitung terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fault tree analysis (FTA): top event dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fault tree analysis (FTA): top event, gerbang AND/OR, basic") dan subbab berikutnya ("Sintesis sementara mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai fault tree analysis (FTA): top event, gerbang AND/OR, basic</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fault tree analysis (FTA): top event dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic</li>
    <li>Pokok gerbang AND/OR pada subbab ini</li>
    <li>Pokok basic pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik fault tree analysis (FTA): top event, gerbang AND/OR, basic. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fault tree analysis (FTA): top event, gerbang AND/OR, basic") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n; Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah; Bukti, data, dan contoh pendukung diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian diagram blok keandalan (RBD): seri dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok hubungan dasar diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); dimensi hitung terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Pengertian diagram blok keandalan (RBD): seri, paralel, k-out-of-n dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme diagram blok keandalan (RBD): seri dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n langkah demi langkah pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Bukti, data, dan contoh pendukung diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait diagram blok keandalan (RBD): seri dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada event tree sekilas</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui pengertian event tree sekilas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar event tree sekilas; Sejarah singkat pemahaman tentang event tree sekilas; Teknik pengukuran yang terkait dengan event tree sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada event tree sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian event tree sekilas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian event tree sekilas dalam parameter penentu dan sensitivitasnya pada event tree sekilas</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada event tree sekilas</li>
    <li>Pokok hubungan dasar event tree sekilas pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada event tree sekilas. Ruang subbab sebelumnya ("Pengertian event tree sekilas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang event tree sekilas dalam parameter penentu dan sensitivitasnya pada event tree sekilas</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada event tree sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar event tree sekilas") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan event tree sekilas dalam parameter penentu dan sensitivitasnya pada event tree sekilas</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada event tree sekilas. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang event tree sekilas") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam event tree sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam event tree sekilas dalam parameter penentu dan sensitivitasnya pada event tree sekilas</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada event tree sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan event tree sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n; Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata; Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n; Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok hubungan dasar diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab berikutnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan diagram blok keandalan (RBD): seri dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada kasus nyata pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait diagram blok keandalan (RBD): seri dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: MTBF = eta x Gamma(1 + 1/beta)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Sintesis sementara mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai diagram blok keandalan (RBD): seri dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah; Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata; Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n; Salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme diagram blok keandalan (RBD): seri dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n langkah demi langkah pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab berikutnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan diagram blok keandalan (RBD): seri dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada kasus nyata pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme diagram blok keandalan (RBD): seri, paralel, k-out-of-n langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok kegagalan model diagram blok keandalan (RBD): seri pada subbab ini</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Penerapan diagram blok keandalan (RBD): seri, paralel, k-out-of-n pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: MTBF = eta x Gamma(1 + 1/beta); kerangka kerja terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai diagram blok keandalan (RBD): seri, paralel, k-out-of-n") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri, paralel, k-out-of-n</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam diagram blok keandalan (RBD): seri dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n</li>
    <li>Pokok paralel pada subbab ini</li>
    <li>Pokok k-out-of-n pada subbab ini</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang diagram blok keandalan (RBD): seri, paralel, k-out-of-n. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan diagram blok keandalan (RBD): seri, paralel, k-out-of-n") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah; Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen; Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen; Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: redundansi paralel menaikkan keandalan sistem; kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme perhitungan R(t) sistem dari komponen langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Pokok kegagalan model perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; dimensi hitung terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Sintesis sementara mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai perhitungan R(t) sistem dari komponen dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; kerangka kerja terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: perhitungan R(t) sistem dari komponen pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen; Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen; Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen; Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Pokok kegagalan model perhitungan R(t) sistem dari komponen pada subbab ini</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: availability = MTBF / (MTBF + MTTR)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; kerangka kerja terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang perhitungan R(t) sistem dari komponen") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam perhitungan R(t) sistem dari komponen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam perhitungan R(t) sistem dari komponen dalam salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen</li>
    <li>Kerangka: kurva bak mandi: awal, acak, aus; dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang perhitungan R(t) sistem dari komponen dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan perhitungan R(t) sistem dari komponen") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sistem yang Andal: Reliability Block Diagram dan Fault Tree" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Teknik Keandalan). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: Weibull: R(t) = exp(-(t/eta)^beta); dimensi hitung terkait: redundansi paralel menaikkan keandalan sistem</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); kerangka kerja terkait: Weibull: R(t) = exp(-(t/eta)^beta)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: availability = MTBF / (MTBF + MTTR); dimensi hitung terkait: keandalan adalah peluang berfungsi pada waktu dan kondisi tertentu</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: beta &lt; 1 kegagalan awal; beta &gt; 1 keausan; dimensi hitung terkait: kurva bak mandi: awal, acak, aus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: sistem yang Andal: Reliability Block Diagram dan Fault Tree. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
