<h1>Security Testing: SAST dan DAST</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Security testing (SAST: static analysis; DAST: dynamic analysis; dependency scanning; aplikasi: SDLC aman); aplikasi di industri (perbankan, pemerintah). TIDAK membahas penetration testing (dibahas di Buku 07-12, rumpun Keamanan Siber dan Ethical Hacking)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: security Testing: SAST dan DAST</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: security Testing: SAST dan DAST sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: security Testing: SAST dan DAST</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: security Testing: SAST dan DAST. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: security Testing: SAST dan DAST</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: security Testing: SAST dan DAST. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam peta dan kedudukan bahasan: security Testing: SAST dan DAST</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: security Testing: SAST dan DAST dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: security Testing: SAST dan DAST</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: security Testing: SAST dan DAST. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: security Testing: SAST dan DAST</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: security Testing: SAST dan DAST. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Besaran dan hubungan kunci pada security testing (SAST: static analysis</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar security testing (SAST: static analysis; Mekanisme security testing (SAST: static analysis langkah demi langkah; Penerapan security testing (SAST: static analysis pada kasus nyata; Batas keabsahan dan kegagalan model security testing (SAST: static analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada security testing (SAST: static analysis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada security testing (SAST: static analysis</li>
    <li>Pokok hubungan dasar security testing (SAST: static analysis pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada security testing (SAST: static analysis. Ruang subbab berikutnya ("Mekanisme security testing (SAST: static analysis langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme security testing (SAST: static analysis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme security testing (SAST: static analysis langkah demi langkah dalam besaran dan hubungan kunci pada security testing (SAST: static analysis</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada security testing (SAST: static analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar security testing (SAST: static analysis") dan subbab berikutnya ("Penerapan security testing (SAST: static analysis pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan security testing (SAST: static analysis pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan security testing (SAST: static analysis pada kasus nyata dalam besaran dan hubungan kunci pada security testing (SAST: static analysis</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada security testing (SAST: static analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme security testing (SAST: static analysis langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada security testing (SAST: static analysis</li>
    <li>Pokok kegagalan model security testing (SAST: static analysis pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada security testing (SAST: static analysis. Ruang subbab sebelumnya ("Penerapan security testing (SAST: static analysis pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai security testing (SAST: static analysis dalam besaran dan hubungan kunci pada security testing (SAST: static analysis</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada security testing (SAST: static analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model security testing (SAST: static analysis") dan subbab berikutnya ("Pertanyaan terbuka terkait security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait security testing (SAST: static analysis dalam besaran dan hubungan kunci pada security testing (SAST: static analysis</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada security testing (SAST: static analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") dan subbab berikutnya ("Sintesis sementara mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai security testing (SAST: static analysis dalam besaran dan hubungan kunci pada security testing (SAST: static analysis</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada security testing (SAST: static analysis. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi di industri (perbankan, pemerintah); Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, pemerintah); Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (perbankan pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah). Ruang subbab berikutnya ("Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (perbankan dalam pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, pemerintah)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (perbankan dalam pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (perbankan dalam pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, pemerintah)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan dalam pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Perbandingan pendekatan dalam memahami dependency scanning</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian dependency scanning dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar dependency scanning; Penerapan dependency scanning pada kasus nyata; Batas keabsahan dan kegagalan model dependency scanning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami dependency scanning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian dependency scanning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian dependency scanning dalam perbandingan pendekatan dalam memahami dependency scanning</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami dependency scanning. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar dependency scanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami dependency scanning</li>
    <li>Pokok hubungan dasar dependency scanning pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami dependency scanning. Ruang subbab sebelumnya ("Pengertian dependency scanning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan dependency scanning pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan dependency scanning pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan dependency scanning pada kasus nyata dalam perbandingan pendekatan dalam memahami dependency scanning</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami dependency scanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar dependency scanning") dan subbab berikutnya ("Batas keabsahan dan kegagalan model dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model dependency scanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami dependency scanning</li>
    <li>Pokok kegagalan model dependency scanning pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami dependency scanning. Ruang subbab sebelumnya ("Penerapan dependency scanning pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai dependency scanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai dependency scanning dalam perbandingan pendekatan dalam memahami dependency scanning</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami dependency scanning. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dependency scanning") dan subbab berikutnya ("Sejarah singkat pemahaman tentang dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang dependency scanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang dependency scanning dalam perbandingan pendekatan dalam memahami dependency scanning</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami dependency scanning. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai dependency scanning") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan dependency scanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan dependency scanning dalam perbandingan pendekatan dalam memahami dependency scanning</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami dependency scanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait aplikasi: SDLC aman)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian aplikasi: SDLC aman) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: SDLC aman); Mekanisme aplikasi: SDLC aman) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi: SDLC aman). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi: SDLC aman) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: SDLC aman) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: SDLC aman) dalam teknik analisis terkait aplikasi: SDLC aman)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi: SDLC aman). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait aplikasi: SDLC aman)</li>
    <li>Pokok hubungan dasar aplikasi: SDLC aman) pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi: SDLC aman). Ruang subbab sebelumnya ("Pengertian aplikasi: SDLC aman) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi: SDLC aman) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi: SDLC aman) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: SDLC aman) langkah demi langkah dalam teknik analisis terkait aplikasi: SDLC aman)</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi: SDLC aman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: SDLC aman)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait aplikasi: SDLC aman)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: SDLC aman) pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi: SDLC aman). Ruang subbab sebelumnya ("Mekanisme aplikasi: SDLC aman) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: SDLC aman) dalam teknik analisis terkait aplikasi: SDLC aman)</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi: SDLC aman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: SDLC aman)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: SDLC aman) dalam teknik analisis terkait aplikasi: SDLC aman)</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi: SDLC aman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Sejarah perkembangan pemahaman tentang dependency scanning</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian dependency scanning dan kedudukannya dalam bab ini; Mekanisme dependency scanning langkah demi langkah; Batas keabsahan dan kegagalan model dependency scanning; Pertanyaan terbuka terkait dependency scanning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang dependency scanning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian dependency scanning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian dependency scanning dalam sejarah perkembangan pemahaman tentang dependency scanning</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang dependency scanning. Ruang subbab berikutnya ("Mekanisme dependency scanning langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme dependency scanning langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme dependency scanning langkah demi langkah dalam sejarah perkembangan pemahaman tentang dependency scanning</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang dependency scanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian dependency scanning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model dependency scanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang dependency scanning</li>
    <li>Pokok kegagalan model dependency scanning pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang dependency scanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme dependency scanning langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait dependency scanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait dependency scanning dalam sejarah perkembangan pemahaman tentang dependency scanning</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang dependency scanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model dependency scanning") dan subbab berikutnya ("Sejarah singkat pemahaman tentang dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang dependency scanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang dependency scanning dalam sejarah perkembangan pemahaman tentang dependency scanning</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang dependency scanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait dependency scanning") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan dependency scanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan dependency scanning dalam sejarah perkembangan pemahaman tentang dependency scanning</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang dependency scanning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang dependency scanning") dan subbab berikutnya ("Sintesis sementara mengenai dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai dependency scanning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai dependency scanning dalam sejarah perkembangan pemahaman tentang dependency scanning</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang dependency scanning. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan dependency scanning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: DAST: dynamic analysis</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui mekanisme DAST: dynamic analysis langkah demi langkah; Batas keabsahan dan kegagalan model DAST: dynamic analysis; Salah tafsir yang lazim mengenai DAST: dynamic analysis; Pertanyaan terbuka terkait DAST: dynamic analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan DAST: dynamic analysis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme DAST: dynamic analysis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DAST: dynamic analysis langkah demi langkah dalam DAST: dynamic analysis</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini DAST: dynamic analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model DAST: dynamic analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model DAST: dynamic analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam DAST: dynamic analysis</li>
    <li>Pokok kegagalan model DAST: dynamic analysis pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini DAST: dynamic analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme DAST: dynamic analysis langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DAST: dynamic analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai DAST: dynamic analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DAST: dynamic analysis dalam DAST: dynamic analysis</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam DAST: dynamic analysis. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model DAST: dynamic analysis") dan subbab berikutnya ("Pertanyaan terbuka terkait DAST: dynamic analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait DAST: dynamic analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DAST: dynamic analysis dalam DAST: dynamic analysis</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam DAST: dynamic analysis. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DAST: dynamic analysis") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DAST: dynamic analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan DAST: dynamic analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DAST: dynamic analysis dalam DAST: dynamic analysis</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini DAST: dynamic analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DAST: dynamic analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Security testing (SAST: static analysis</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini; Penerapan security testing (SAST: static analysis pada kasus nyata; Salah tafsir yang lazim mengenai security testing (SAST: static analysis; Pertanyaan terbuka terkait security testing (SAST: static analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan security testing (SAST: static analysis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian security testing (SAST: static analysis dalam security testing (SAST: static analysis</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam security testing (SAST: static analysis. Ruang subbab berikutnya ("Penerapan security testing (SAST: static analysis pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan security testing (SAST: static analysis pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan security testing (SAST: static analysis pada kasus nyata dalam security testing (SAST: static analysis</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam security testing (SAST: static analysis. Ruang subbab sebelumnya ("Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai security testing (SAST: static analysis dalam security testing (SAST: static analysis</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam security testing (SAST: static analysis. Ruang subbab sebelumnya ("Penerapan security testing (SAST: static analysis pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait security testing (SAST: static analysis dalam security testing (SAST: static analysis</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini security testing (SAST: static analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan security testing (SAST: static analysis dalam security testing (SAST: static analysis</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam security testing (SAST: static analysis. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait security testing (SAST: static analysis") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis dalam security testing (SAST: static analysis</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam security testing (SAST: static analysis. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan security testing (SAST: static analysis") dan subbab berikutnya ("Sintesis sementara mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai security testing (SAST: static analysis dalam security testing (SAST: static analysis</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam security testing (SAST: static analysis. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sejarah perkembangan pemahaman tentang security testing (SAST: static analysis</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar security testing (SAST: static analysis; Salah tafsir yang lazim mengenai security testing (SAST: static analysis; Sejarah singkat pemahaman tentang security testing (SAST: static analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang security testing (SAST: static analysis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian security testing (SAST: static analysis dalam sejarah perkembangan pemahaman tentang security testing (SAST: static analysis</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang security testing (SAST: static analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang security testing (SAST: static analysis</li>
    <li>Pokok hubungan dasar security testing (SAST: static analysis pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang security testing (SAST: static analysis. Ruang subbab sebelumnya ("Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai security testing (SAST: static analysis dalam sejarah perkembangan pemahaman tentang security testing (SAST: static analysis</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang security testing (SAST: static analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar security testing (SAST: static analysis") dan subbab berikutnya ("Sejarah singkat pemahaman tentang security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang security testing (SAST: static analysis dalam sejarah perkembangan pemahaman tentang security testing (SAST: static analysis</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang security testing (SAST: static analysis. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis dalam sejarah perkembangan pemahaman tentang security testing (SAST: static analysis</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang security testing (SAST: static analysis. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Studi kasus: security testing (SAST: static analysis pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui mekanisme security testing (SAST: static analysis langkah demi langkah; Batas keabsahan dan kegagalan model security testing (SAST: static analysis; Salah tafsir yang lazim mengenai security testing (SAST: static analysis; Sejarah singkat pemahaman tentang security testing (SAST: static analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: security testing (SAST: static analysis pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme security testing (SAST: static analysis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme security testing (SAST: static analysis langkah demi langkah dalam studi kasus: security testing (SAST: static analysis pada sistem nyata</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: security testing (SAST: static analysis pada sistem nyata. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: security testing (SAST: static analysis pada sistem nyata</li>
    <li>Pokok kegagalan model security testing (SAST: static analysis pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: security testing (SAST: static analysis pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme security testing (SAST: static analysis langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai security testing (SAST: static analysis dalam studi kasus: security testing (SAST: static analysis pada sistem nyata</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: security testing (SAST: static analysis pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model security testing (SAST: static analysis") dan subbab berikutnya ("Sejarah singkat pemahaman tentang security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang security testing (SAST: static analysis dalam studi kasus: security testing (SAST: static analysis pada sistem nyata</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: security testing (SAST: static analysis pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan security testing (SAST: static analysis dalam studi kasus: security testing (SAST: static analysis pada sistem nyata</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: security testing (SAST: static analysis pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang security testing (SAST: static analysis") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis dalam studi kasus: security testing (SAST: static analysis pada sistem nyata</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: security testing (SAST: static analysis pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pertanyaan terbuka seputar security testing (SAST: static analysis</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung security testing (SAST: static analysis; Batas keabsahan dan kegagalan model security testing (SAST: static analysis; Salah tafsir yang lazim mengenai security testing (SAST: static analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar security testing (SAST: static analysis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian security testing (SAST: static analysis dalam pertanyaan terbuka seputar security testing (SAST: static analysis</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar security testing (SAST: static analysis. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar security testing (SAST: static analysis</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung security testing (SAST: static analysis pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar security testing (SAST: static analysis. Ruang subbab sebelumnya ("Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar security testing (SAST: static analysis</li>
    <li>Pokok kegagalan model security testing (SAST: static analysis pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar security testing (SAST: static analysis. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung security testing (SAST: static analysis") dan subbab berikutnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai security testing (SAST: static analysis dalam pertanyaan terbuka seputar security testing (SAST: static analysis</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar security testing (SAST: static analysis. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model security testing (SAST: static analysis") dan subbab berikutnya ("Pertanyaan terbuka terkait security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait security testing (SAST: static analysis dalam pertanyaan terbuka seputar security testing (SAST: static analysis</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar security testing (SAST: static analysis. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") dan subbab berikutnya ("Sejarah singkat pemahaman tentang security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang security testing (SAST: static analysis dalam pertanyaan terbuka seputar security testing (SAST: static analysis</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar security testing (SAST: static analysis. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait security testing (SAST: static analysis") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan security testing (SAST: static analysis dalam pertanyaan terbuka seputar security testing (SAST: static analysis</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar security testing (SAST: static analysis. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Perbandingan pendekatan dalam memahami aplikasi: SDLC aman)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi: SDLC aman); Mekanisme aplikasi: SDLC aman) langkah demi langkah; Penerapan aplikasi: SDLC aman) pada kasus nyata; Pertanyaan terbuka terkait aplikasi: SDLC aman). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aplikasi: SDLC aman) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman)</li>
    <li>Pokok hubungan dasar aplikasi: SDLC aman) pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman). Ruang subbab berikutnya ("Mekanisme aplikasi: SDLC aman) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi: SDLC aman) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: SDLC aman) langkah demi langkah dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman)</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi: SDLC aman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: SDLC aman)") dan subbab berikutnya ("Penerapan aplikasi: SDLC aman) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi: SDLC aman) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: SDLC aman) pada kasus nyata dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman)</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman). Ruang subbab sebelumnya ("Mekanisme aplikasi: SDLC aman) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: SDLC aman) dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman)</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman). Ruang subbab sebelumnya ("Penerapan aplikasi: SDLC aman) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: SDLC aman) dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman)</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi: SDLC aman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: SDLC aman)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: SDLC aman) dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman)</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: SDLC aman)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: SDLC aman) dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman)</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi: SDLC aman). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian aplikasi: SDLC aman) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: SDLC aman); Mekanisme aplikasi: SDLC aman) langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi: SDLC aman). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: SDLC aman) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: SDLC aman) dalam keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aplikasi: SDLC aman) pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian aplikasi: SDLC aman) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi: SDLC aman) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi: SDLC aman) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: SDLC aman) langkah demi langkah dalam keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: SDLC aman)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: SDLC aman) dalam keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme aplikasi: SDLC aman) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: SDLC aman) dalam keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: SDLC aman)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: SDLC aman) dalam keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi: SDLC aman) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pendalaman: security testing (SAST: static analysis</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar security testing (SAST: static analysis; Mekanisme security testing (SAST: static analysis langkah demi langkah; Teknik pengukuran yang terkait dengan security testing (SAST: static analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: security testing (SAST: static analysis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian security testing (SAST: static analysis dalam pendalaman: security testing (SAST: static analysis</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: security testing (SAST: static analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: security testing (SAST: static analysis</li>
    <li>Pokok hubungan dasar security testing (SAST: static analysis pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: security testing (SAST: static analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme security testing (SAST: static analysis langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme security testing (SAST: static analysis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme security testing (SAST: static analysis langkah demi langkah dalam pendalaman: security testing (SAST: static analysis</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: security testing (SAST: static analysis. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar security testing (SAST: static analysis") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan security testing (SAST: static analysis dalam pendalaman: security testing (SAST: static analysis</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: security testing (SAST: static analysis. Ruang subbab sebelumnya ("Mekanisme security testing (SAST: static analysis langkah demi langkah") dan subbab berikutnya ("Sintesis sementara mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai security testing (SAST: static analysis dalam pendalaman: security testing (SAST: static analysis</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: security testing (SAST: static analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendalaman: aplikasi di industri (perbankan, pemerintah)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian aplikasi di industri (perbankan, pemerintah) dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri (perbankan, pemerintah) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, pemerintah); Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi di industri (perbankan, pemerintah) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (perbankan, pemerintah) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (perbankan dalam pendalaman: aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi di industri (perbankan, pemerintah). Ruang subbab berikutnya ("Mekanisme aplikasi di industri (perbankan, pemerintah) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri (perbankan, pemerintah) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri (perbankan dalam pendalaman: aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Pengertian aplikasi di industri (perbankan, pemerintah) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (perbankan pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi di industri (perbankan, pemerintah) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri (perbankan, pemerintah) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (perbankan dalam pendalaman: aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (perbankan, pemerintah)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok kegagalan model aplikasi di industri (perbankan pada subbab ini</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi di industri (perbankan, pemerintah) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (perbankan dalam pendalaman: aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri (perbankan, pemerintah)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (perbankan dalam pendalaman: aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi di industri (perbankan, pemerintah) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini; Mekanisme security testing (SAST: static analysis langkah demi langkah; Penerapan security testing (SAST: static analysis pada kasus nyata; Salah tafsir yang lazim mengenai security testing (SAST: static analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian security testing (SAST: static analysis dalam keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme security testing (SAST: static analysis langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme security testing (SAST: static analysis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme security testing (SAST: static analysis langkah demi langkah dalam keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan security testing (SAST: static analysis pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan security testing (SAST: static analysis pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan security testing (SAST: static analysis pada kasus nyata dalam keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme security testing (SAST: static analysis langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai security testing (SAST: static analysis dalam keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan security testing (SAST: static analysis pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait security testing (SAST: static analysis dalam keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") dan subbab berikutnya ("Sejarah singkat pemahaman tentang security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang security testing (SAST: static analysis dalam keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan security testing (SAST: static analysis dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini; Mekanisme security testing (SAST: static analysis langkah demi langkah; Salah tafsir yang lazim mengenai security testing (SAST: static analysis; Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian security testing (SAST: static analysis dalam parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis. Ruang subbab berikutnya ("Mekanisme security testing (SAST: static analysis langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme security testing (SAST: static analysis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme security testing (SAST: static analysis langkah demi langkah dalam parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis. Ruang subbab sebelumnya ("Pengertian security testing (SAST: static analysis dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai security testing (SAST: static analysis dalam parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis. Ruang subbab sebelumnya ("Mekanisme security testing (SAST: static analysis langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis dalam parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai security testing (SAST: static analysis") dan subbab berikutnya ("Sintesis sementara mengenai security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai security testing (SAST: static analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai security testing (SAST: static analysis dalam parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada security testing (SAST: static analysis. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam security testing (SAST: static analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Salah tafsir yang lazim tentang DAST: dynamic analysis</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar DAST: dynamic analysis; Mekanisme DAST: dynamic analysis langkah demi langkah; Penerapan DAST: dynamic analysis pada kasus nyata; Batas keabsahan dan kegagalan model DAST: dynamic analysis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang DAST: dynamic analysis sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar DAST: dynamic analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang DAST: dynamic analysis</li>
    <li>Pokok hubungan dasar DAST: dynamic analysis pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang DAST: dynamic analysis. Ruang subbab berikutnya ("Mekanisme DAST: dynamic analysis langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme DAST: dynamic analysis langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DAST: dynamic analysis langkah demi langkah dalam salah tafsir yang lazim tentang DAST: dynamic analysis</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang DAST: dynamic analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DAST: dynamic analysis") dan subbab berikutnya ("Penerapan DAST: dynamic analysis pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan DAST: dynamic analysis pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DAST: dynamic analysis pada kasus nyata dalam salah tafsir yang lazim tentang DAST: dynamic analysis</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang DAST: dynamic analysis. Ruang subbab sebelumnya ("Mekanisme DAST: dynamic analysis langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model DAST: dynamic analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model DAST: dynamic analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang DAST: dynamic analysis</li>
    <li>Pokok kegagalan model DAST: dynamic analysis pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang DAST: dynamic analysis. Ruang subbab sebelumnya ("Penerapan DAST: dynamic analysis pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DAST: dynamic analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang DAST: dynamic analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DAST: dynamic analysis dalam salah tafsir yang lazim tentang DAST: dynamic analysis</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang DAST: dynamic analysis. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model DAST: dynamic analysis") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DAST: dynamic analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan DAST: dynamic analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DAST: dynamic analysis dalam salah tafsir yang lazim tentang DAST: dynamic analysis</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang DAST: dynamic analysis dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DAST: dynamic analysis") dan subbab berikutnya ("Sintesis sementara mengenai DAST: dynamic analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai DAST: dynamic analysis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DAST: dynamic analysis dalam salah tafsir yang lazim tentang DAST: dynamic analysis</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang DAST: dynamic analysis. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan DAST: dynamic analysis") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian aplikasi di industri (perbankan, pemerintah) dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri (perbankan, pemerintah) langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, pemerintah); Pertanyaan terbuka terkait aplikasi di industri (perbankan, pemerintah). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (perbankan, pemerintah) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (perbankan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah). Ruang subbab berikutnya ("Mekanisme aplikasi di industri (perbankan, pemerintah) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri (perbankan, pemerintah) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri (perbankan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Pengertian aplikasi di industri (perbankan, pemerintah) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (perbankan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri (perbankan, pemerintah) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri (perbankan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (perbankan, pemerintah)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri (perbankan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri (perbankan, pemerintah)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan dalam parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di industri (perbankan, pemerintah) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Aplikasi: SDLC aman)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui salah tafsir yang lazim mengenai aplikasi: SDLC aman); Pertanyaan terbuka terkait aplikasi: SDLC aman); Sejarah singkat pemahaman tentang aplikasi: SDLC aman); Teknik pengukuran yang terkait dengan aplikasi: SDLC aman). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi: SDLC aman) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah tafsir yang lazim mengenai aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: SDLC aman) dalam aplikasi: SDLC aman)</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi: SDLC aman). Ruang subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: SDLC aman) dalam aplikasi: SDLC aman)</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi: SDLC aman). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: SDLC aman)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: SDLC aman) dalam aplikasi: SDLC aman)</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi: SDLC aman) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: SDLC aman)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: SDLC aman) dalam aplikasi: SDLC aman)</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi: SDLC aman). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: SDLC aman)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: SDLC aman) dalam aplikasi: SDLC aman)</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi: SDLC aman). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: SDLC aman)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi: SDLC aman)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: SDLC aman) dalam aplikasi: SDLC aman)</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi: SDLC aman). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi: SDLC aman)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Model teoretis untuk aplikasi di industri (perbankan, pemerintah)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui pengertian aplikasi di industri (perbankan, pemerintah) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, pemerintah); Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata; Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di industri (perbankan, pemerintah) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (perbankan, pemerintah) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (perbankan, pemerintah) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok hubungan dasar aplikasi di industri (perbankan pada subbab ini</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; kerangka kerja terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Pengertian aplikasi di industri (perbankan, pemerintah) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: TDD berirama merah-hijau-refaktor; dimensi hitung terkait: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri (perbankan, pemerintah)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi di industri (perbankan, pemerintah). Ruang subbab sebelumnya ("Penerapan aplikasi di industri (perbankan, pemerintah) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (perbankan, pemerintah) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri (perbankan, pemerintah)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di industri (perbankan, pemerintah)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (perbankan dalam model teoretis untuk aplikasi di industri (perbankan, pemerintah)</li>
    <li>Pokok pemerintah) pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di industri (perbankan, pemerintah) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri (perbankan, pemerintah)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Security Testing: SAST dan DAST" (Bidang Ilmu Komputer, cabang Rekayasa Perangkat Lunak, kelompok Pengujian Perangkat Lunak dan QA). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: Postman dan REST Assured mengotomasi uji API</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: piramida Cohn: sekitar 70 unit, 20 integrasi, 10 ujung-ke-ujung; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis; dimensi hitung terkait: mock dan stub mengisolasi unit yang diuji</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; dimensi hitung terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: mock dan stub mengisolasi unit yang diuji; kerangka kerja terkait: cakupan kode bukan kualitas assertion</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: cakupan kode bukan kualitas assertion; dimensi hitung terkait: unit tiap komit; integrasi pasca gabung; E2E per tonggak rilis</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Postman dan REST Assured mengotomasi uji API; kerangka kerja terkait: TDD berirama merah-hijau-refaktor</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: security Testing: SAST dan DAST. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
