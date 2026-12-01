<h1>Refactoring: Code Smell dan Teknik</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> Refactoring (code smell: long method, god class, duplicate code; teknik: extract method, rename, move; aplikasi: maintainability, tech debt); aplikasi di industri. TIDAK membahas clean code dasar (dibahas di Buku 22)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Teknik analisis terkait aplikasi: maintainability, tech debt)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt); Batas keabsahan dan kegagalan model aplikasi: maintainability, tech debt); Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi: maintainability, tech debt) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: maintainability dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok hubungan dasar aplikasi: maintainability pada subbab ini</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok kegagalan model aplikasi: maintainability pada subbab ini</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: maintainability dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: maintainability dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: maintainability dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: maintainability dalam teknik analisis terkait aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keterkaitan aplikasi di industri dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri; Mekanisme aplikasi di industri langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi di industri dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi di industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi di industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri langkah demi langkah dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di industri dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di industri dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di industri dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan aplikasi di industri dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Model teoretis untuk refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code; Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code; Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code; Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok kegagalan model refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ruang subbab berikutnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait refactoring (code smell: long method dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang refactoring (code smell: long method dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan refactoring (code smell: long method dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam refactoring (code smell: long method dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai refactoring (code smell: long method dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code; Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah; Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code; Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok hubungan dasar refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme refactoring (code smell: long method dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code langkah demi langkah pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok kegagalan model refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait refactoring (code smell: long method dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan refactoring (code smell: long method dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam refactoring (code smell: long method dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai refactoring (code smell: long method dalam contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code; Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah; Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata; Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok hubungan dasar refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme refactoring (code smell: long method dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code langkah demi langkah pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan refactoring (code smell: long method dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada kasus nyata pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan refactoring (code smell: long method dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam refactoring (code smell: long method dalam besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bukti dan data mengenai aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Penerapan aplikasi di industri pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di industri; Teknik pengukuran yang terkait dengan aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam bukti dan data mengenai aplikasi di industri</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di industri. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Studi kasus: aplikasi di industri pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Mekanisme aplikasi di industri langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di industri; Pertanyaan terbuka terkait aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi di industri pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di industri pada sistem nyata. Ruang subbab berikutnya ("Mekanisme aplikasi di industri langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di industri langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di industri langkah demi langkah dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi di industri pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di industri pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme aplikasi di industri langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di industri dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam studi kasus: aplikasi di industri pada sistem nyata</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi di industri pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code; Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah; Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata; Salah tafsir yang lazim mengenai refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok hubungan dasar refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ruang subbab berikutnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code langkah demi langkah pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada kasus nyata pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme refactoring (code smell: long method, god class, duplicate code langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai refactoring (code smell: long method dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai aplikasi: maintainability, tech debt)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt); Bukti, data, dan contoh pendukung aplikasi: maintainability, tech debt); Penerapan aplikasi: maintainability, tech debt) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi: maintainability, tech debt) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: maintainability dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok hubungan dasar aplikasi: maintainability pada subbab ini</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi: maintainability pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Penerapan aplikasi: maintainability, tech debt) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi: maintainability, tech debt) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi: maintainability dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: maintainability dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Penerapan aplikasi: maintainability, tech debt) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: maintainability dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: maintainability dalam bukti dan data mengenai aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri; Bukti, data, dan contoh pendukung aplikasi di industri; Teknik pengukuran yang terkait dengan aplikasi di industri. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi di industri</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam aplikasi di industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di industri. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri dalam aplikasi di industri</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di industri. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini; Mekanisme aplikasi: maintainability, tech debt) langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt); Pertanyaan terbuka terkait aplikasi: maintainability, tech debt). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi: maintainability, tech debt) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi: maintainability, tech debt) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme aplikasi: maintainability, tech debt) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi: maintainability dalam studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi: maintainability, tech debt) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung refactoring (code smell: long method, god class, duplicate code; Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata; Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian refactoring (code smell: long method dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung refactoring (code smell: long method pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan refactoring (code smell: long method dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada kasus nyata pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok kegagalan model refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam refactoring (code smell: long method dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Batas keabsahan uraian tentang aplikasi di industri</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi di industri dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di industri; Bukti, data, dan contoh pendukung aplikasi di industri; Penerapan aplikasi di industri pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi di industri sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok hubungan dasar aplikasi di industri pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Pengertian aplikasi di industri dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di industri") dan subbab berikutnya ("Penerapan aplikasi di industri pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi di industri pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri pada kasus nyata dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Pokok kegagalan model aplikasi di industri pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Penerapan aplikasi di industri pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di industri dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di industri. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di industri") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan aplikasi di industri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di industri dalam batas keabsahan uraian tentang aplikasi di industri</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di industri dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di industri") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Besaran dan hubungan kunci pada teknik: extract method, rename, move</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar teknik: extract method, rename, move; Mekanisme teknik: extract method, rename, move langkah demi langkah; Penerapan teknik: extract method, rename, move pada kasus nyata; Salah tafsir yang lazim mengenai teknik: extract method, rename, move. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada teknik: extract method, rename, move sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok hubungan dasar teknik: extract method pada subbab ini</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada teknik: extract method, rename, move. Ruang subbab berikutnya ("Mekanisme teknik: extract method, rename, move langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme teknik: extract method, rename, move langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move langkah demi langkah pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar teknik: extract method, rename, move") dan subbab berikutnya ("Penerapan teknik: extract method, rename, move pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan teknik: extract method, rename, move pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme teknik: extract method, rename, move langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan teknik: extract method, rename, move pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai teknik: extract method, rename, move") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang teknik: extract method, rename, move") dan subbab berikutnya ("Sintesis sementara mengenai teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai teknik: extract method dalam besaran dan hubungan kunci pada teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada teknik: extract method, rename, move. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini; Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata; Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code; Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian refactoring (code smell: long method dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab berikutnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan refactoring (code smell: long method dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada kasus nyata pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Pengertian refactoring (code smell: long method, god class, duplicate code dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok kegagalan model refactoring (code smell: long method pada subbab ini</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan refactoring (code smell: long method, god class, duplicate code pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang refactoring (code smell: long method dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model refactoring (code smell: long method, god class, duplicate code") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan refactoring (code smell: long method, god class, duplicate code</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan refactoring (code smell: long method dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code</li>
    <li>Pokok god class pada subbab ini</li>
    <li>Pokok duplicate code pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada refactoring (code smell: long method, god class, duplicate code. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang refactoring (code smell: long method, god class, duplicate code") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Teknik analisis terkait teknik: extract method, rename, move</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian teknik: extract method, rename, move dan kedudukannya dalam bab ini; Mekanisme teknik: extract method, rename, move langkah demi langkah; Bukti, data, dan contoh pendukung teknik: extract method, rename, move; Salah tafsir yang lazim mengenai teknik: extract method, rename, move. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait teknik: extract method, rename, move sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian teknik: extract method, rename, move dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian teknik: extract method dalam teknik analisis terkait teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait teknik: extract method, rename, move. Ruang subbab berikutnya ("Mekanisme teknik: extract method, rename, move langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme teknik: extract method, rename, move langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme teknik: extract method dalam teknik analisis terkait teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian teknik: extract method, rename, move dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait teknik: extract method, rename, move</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung teknik: extract method pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme teknik: extract method, rename, move langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai teknik: extract method dalam teknik analisis terkait teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait teknik: extract method, rename, move dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung teknik: extract method, rename, move") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam teknik: extract method, rename, move</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam teknik: extract method dalam teknik analisis terkait teknik: extract method, rename, move</li>
    <li>Pokok rename pada subbab ini</li>
    <li>Pokok move pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait teknik: extract method, rename, move. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai teknik: extract method, rename, move") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Model teoretis untuk aplikasi: maintainability, tech debt)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini; Pertanyaan terbuka terkait aplikasi: maintainability, tech debt); Sejarah singkat pemahaman tentang aplikasi: maintainability, tech debt); Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi: maintainability, tech debt) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi: maintainability dalam model teoretis untuk aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: maintainability, tech debt). Ruang subbab berikutnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi: maintainability dalam model teoretis untuk aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Pengertian aplikasi: maintainability, tech debt) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi: maintainability dalam model teoretis untuk aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi: maintainability, tech debt) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi: maintainability dalam model teoretis untuk aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; dimensi hitung terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi: maintainability, tech debt)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi: maintainability, tech debt)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi: maintainability dalam model teoretis untuk aplikasi: maintainability, tech debt)</li>
    <li>Pokok tech debt) pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi: maintainability, tech debt). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi: maintainability, tech debt)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Refactoring: Code Smell dan Teknik" (Bidang Ilmu Komputer, cabang Pemrograman dan Bahasa Pemrograman, kelompok Pola Desain dan Kode Bersih). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; dimensi hitung terkait: komentar hanya menjelaskan mengapa, bukan apa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi yang perlu kata dan saat dijelaskan sudah terlalu besar; kerangka kerja terkait: S pada SOLID: satu alasan untuk berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: S pada SOLID: satu alasan untuk berubah; kerangka kerja terkait: angka ajaib diganti konstanta bernama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kode baik: mudah dibaca, dipelihara, diperluas; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: komentar hanya menjelaskan mengapa, bukan apa; kerangka kerja terkait: PEP 8 adalah konvensi gaya Python</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: angka ajaib diganti konstanta bernama; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: PEP 8 adalah konvensi gaya Python; dimensi hitung terkait: kode baik: mudah dibaca, dipelihara, diperluas</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: refactoring: Code Smell dan Teknik dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
