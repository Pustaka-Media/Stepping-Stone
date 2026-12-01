<h1>DDL dan DML: CREATE, ALTER, INSERT</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> DDL (CREATE TABLE, ALTER, DROP; constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML (INSERT, UPDATE, DELETE); aplikasi (desain database, migrasi). TIDAK membahas SQL query (dibahas di Buku 01)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Batas keabsahan uraian tentang aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (desain database, migrasi); Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi); Pertanyaan terbuka terkait aplikasi (desain database, migrasi); Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (desain database pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok kegagalan model aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (desain database dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain database dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui penerapan aplikasi (desain database, migrasi) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi); Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi); Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan aplikasi (desain database, migrasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah; Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP; Batas keabsahan dan kegagalan model DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DDL (CREATE TABLE dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DDL (CREATE TABLE pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok kegagalan model DDL (CREATE TABLE pada subbab ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DDL (CREATE TABLE dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah; Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP; Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP; Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DDL (CREATE TABLE dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DDL (CREATE TABLE pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DDL (CREATE TABLE dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DDL (CREATE TABLE dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah; Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata; Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme constraint: PK dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung constraint: PK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah") dan subbab berikutnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan constraint: PK dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok kegagalan model constraint: PK pada subbab ini</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan constraint: PK dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah; Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme constraint: PK dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung constraint: PK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok kegagalan model constraint: PK pada subbab ini</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai constraint: PK dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait constraint: PK dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan constraint: PK dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP; Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah; Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok hubungan dasar DDL (CREATE TABLE pada subbab ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DDL (CREATE TABLE dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP langkah demi langkah pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DDL (CREATE TABLE pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") dan subbab berikutnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DDL (CREATE TABLE dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DDL (CREATE TABLE dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (desain database, migrasi) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi); Penerapan aplikasi (desain database, migrasi) pada kasus nyata; Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (desain database, migrasi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (desain database dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok hubungan dasar aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Pengertian aplikasi (desain database, migrasi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (desain database, migrasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain database dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain database dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (desain database dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain database dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pendalaman: aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme aplikasi (desain database, migrasi) langkah demi langkah; Penerapan aplikasi (desain database, migrasi) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi); Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (desain database, migrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (desain database, migrasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok kegagalan model aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (desain database, migrasi); Mekanisme aplikasi (desain database, migrasi) langkah demi langkah; Penerapan aplikasi (desain database, migrasi) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok hubungan dasar aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (desain database, migrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain database dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)") dan subbab berikutnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (desain database, migrasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain database dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok kegagalan model aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (desain database dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain database dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah; Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Sejarah singkat pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme constraint: PK dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung constraint: PK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai constraint: PK dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Sejarah singkat pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang constraint: PK dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam constraint: PK dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai constraint: PK dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP; Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP; Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DDL (CREATE TABLE pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DDL (CREATE TABLE dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DDL (CREATE TABLE dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata; Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP; Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Ruang subbab berikutnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DDL (CREATE TABLE dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DDL (CREATE TABLE dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP; Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah; Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok hubungan dasar DDL (CREATE TABLE pada subbab ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DDL (CREATE TABLE dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP langkah demi langkah pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DDL (CREATE TABLE dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DDL (CREATE TABLE dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme aplikasi (desain database, migrasi) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi); Pertanyaan terbuka terkait aplikasi (desain database, migrasi); Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi (desain database, migrasi) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (desain database, migrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain database dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</li>
    <li>Pokok migrasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (desain database pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (desain database dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (desain database dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah; Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian constraint: PK dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok hubungan dasar constraint: PK pada subbab ini</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme constraint: PK dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan constraint: PK dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait constraint: PK dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam constraint: PK dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Mekanisme di balik aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (desain database, migrasi); Mekanisme aplikasi (desain database, migrasi) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi); Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik aplikasi (desain database, migrasi)</li>
    <li>Pokok hubungan dasar aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (desain database, migrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain database dalam mekanisme di balik aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik aplikasi (desain database, migrasi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (desain database pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain database dalam mekanisme di balik aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam mekanisme di balik aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Teknik analisis terkait aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme aplikasi (desain database, migrasi) langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi); Pertanyaan terbuka terkait aplikasi (desain database, migrasi); Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (desain database, migrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain database dalam teknik analisis terkait aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait aplikasi (desain database, migrasi)</li>
    <li>Pokok kegagalan model aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (desain database dalam teknik analisis terkait aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain database dalam teknik analisis terkait aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam teknik analisis terkait aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini; Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata; Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab berikutnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah; Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata; Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP; Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata; Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian constraint: PK dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok hubungan dasar constraint: PK pada subbab ini</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan constraint: PK dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok kegagalan model constraint: PK pada subbab ini</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Ruang subbab sebelumnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai constraint: PK dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam constraint: PK dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai constraint: PK dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP; Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP; Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DDL (CREATE TABLE dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DDL (CREATE TABLE dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
