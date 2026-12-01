<h1>Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</h1>

<h2>Daftar Bab Buku 70</h2>

<p><strong>Batas Cakupan:</strong> Pemodelan matematis: sistem mekanik (massa-pegas-peredam), listrik (RLC), translasi fluida (hidrolik/pneumatik sederhana), termo; transformasi Laplace sebagai alat; fungsi alih (zero/pole) dan impulse response; representasi ruang keadaan (state, input, output) — konversi TF ↔ SS tingkat pengantar; linearisasi sekitar titik operasi; sinyal uji (step, ramp, impulse, sinusoida). Matematika prasyarat (kalkulus, aljabar linear) milik bidang 01 MATEMATIKA. Penurunan persamaan gerak sistem massa–pegas–peredam dan analisis getarannya ada di rumpun Getaran Mekanik (Buku 26–28 (Kontrol Mekatronika dan Robotika)); di sini model disusun sebagai fungsi alih dan ruang keadaan. TIDAK membahas model nonlinier mendalam (milik Buku 80 (Kontrol Mekatronika dan Robotika)), tidak membahas identifikasi sistem eksperimental penuh (di luar cakupan seri ini), dan tidak membahas dinamika struktur dan vibrasi (milik rumpun Getaran Mekanik di Konstruksi dan Perancangan Mekanikal)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Teknik analisis terkait fungsi alih (zero/pole) dan impulse response</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian fungsi alih (zero/pole) dan impulse response dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar fungsi alih (zero/pole) dan impulse response; Mekanisme fungsi alih (zero/pole) dan impulse response langkah demi langkah; Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait fungsi alih (zero/pole) dan impulse response sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fungsi alih (zero/pole) dan impulse response dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fungsi alih (zero/pole) dalam teknik analisis terkait fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait fungsi alih (zero/pole) dan impulse response dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok hubungan dasar fungsi alih (zero/pole) pada subbab ini</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Pengertian fungsi alih (zero/pole) dan impulse response dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme fungsi alih (zero/pole) dan impulse response langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme fungsi alih (zero/pole) dan impulse response langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fungsi alih (zero/pole) dalam teknik analisis terkait fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response langkah demi langkah pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait fungsi alih (zero/pole) dan impulse response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar fungsi alih (zero/pole) dan impulse response") dan subbab berikutnya ("Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fungsi alih (zero/pole) pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Mekanisme fungsi alih (zero/pole) dan impulse response langkah demi langkah") dan subbab berikutnya ("Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fungsi alih (zero/pole) dalam teknik analisis terkait fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada kasus nyata pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait fungsi alih (zero/pole) dan impulse response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Batas keabsahan dan kegagalan model fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok kegagalan model fungsi alih (zero/pole) pada subbab ini</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dalam teknik analisis terkait fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait fungsi alih (zero/pole) dan impulse response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pendalaman: representasi ruang keadaan (state, input, output) — konversi TF</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar representasi ruang keadaan (state, input, output) — konversi TF; Mekanisme representasi ruang keadaan (state, input, output) — konversi TF langkah demi langkah; Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF; Penerapan representasi ruang keadaan (state, input, output) — konversi TF pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: representasi ruang keadaan (state, input, output) — konversi TF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok hubungan dasar representasi ruang keadaan (state pada subbab ini</li>
    <li>Pokok input pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab berikutnya ("Mekanisme representasi ruang keadaan (state, input, output) — konversi TF langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme representasi ruang keadaan (state, input, output) — konversi TF langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme representasi ruang keadaan (state dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung representasi ruang keadaan (state pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: representasi ruang keadaan (state, input, output) — konversi TF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme representasi ruang keadaan (state, input, output) — konversi TF langkah demi langkah") dan subbab berikutnya ("Penerapan representasi ruang keadaan (state, input, output) — konversi TF pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan representasi ruang keadaan (state, input, output) — konversi TF pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan representasi ruang keadaan (state dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada kasus nyata pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: representasi ruang keadaan (state, input, output) — konversi TF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait representasi ruang keadaan (state dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Penerapan representasi ruang keadaan (state, input, output) — konversi TF pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang representasi ruang keadaan (state dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam representasi ruang keadaan (state dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung pemodelan matematis: sistem mekanik (massa-pegas-peredam); Penerapan pemodelan matematis: sistem mekanik (massa-pegas-peredam) pada kasus nyata; Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam); Sejarah singkat pemahaman tentang pemodelan matematis: sistem mekanik (massa-pegas-peredam). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pemodelan matematis: sistem mekanik (massa-pegas-peredam) pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab berikutnya ("Penerapan pemodelan matematis: sistem mekanik (massa-pegas-peredam) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan pemodelan matematis: sistem mekanik (massa-pegas-peredam) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan pemodelan matematis: sistem mekanik (massa-pegas-peredam) pada kasus nyata dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pemodelan matematis: sistem mekanik (massa-pegas-peredam)") dan subbab berikutnya ("Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Penerapan pemodelan matematis: sistem mekanik (massa-pegas-peredam) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pemodelan matematis: sistem mekanik (massa-pegas-peredam)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar representasi ruang keadaan (state, input, output) — konversi TF; Mekanisme representasi ruang keadaan (state, input, output) — konversi TF langkah demi langkah; Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF; Batas keabsahan dan kegagalan model representasi ruang keadaan (state, input, output) — konversi TF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok hubungan dasar representasi ruang keadaan (state pada subbab ini</li>
    <li>Pokok input pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme representasi ruang keadaan (state, input, output) — konversi TF langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme representasi ruang keadaan (state, input, output) — konversi TF langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme representasi ruang keadaan (state dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung representasi ruang keadaan (state pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Mekanisme representasi ruang keadaan (state, input, output) — konversi TF langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok kegagalan model representasi ruang keadaan (state pada subbab ini</li>
    <li>Pokok input pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait representasi ruang keadaan (state dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Sejarah singkat pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang representasi ruang keadaan (state dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam representasi ruang keadaan (state dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian sinyal uji (step, ramp, impulse, sinusoida). Matematika dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika; Penerapan sinyal uji (step, ramp, impulse, sinusoida). Matematika pada kasus nyata; Pertanyaan terbuka terkait sinyal uji (step, ramp, impulse, sinusoida). Matematika. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sinyal uji (step, ramp, impulse, sinusoida). Matematika dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sinyal uji (step dalam sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sinyal uji (step pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sinyal uji (step, ramp, impulse, sinusoida). Matematika dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sinyal uji (step, ramp, impulse, sinusoida). Matematika pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan sinyal uji (step, ramp, impulse, sinusoida). Matematika pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sinyal uji (step dalam sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika") dan subbab berikutnya ("Pertanyaan terbuka terkait sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sinyal uji (step dalam sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika. Ruang subbab sebelumnya ("Penerapan sinyal uji (step, ramp, impulse, sinusoida). Matematika pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sinyal uji (step dalam sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sinyal uji (step, ramp, impulse, sinusoida). Matematika") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sinyal uji (step dalam sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sinyal uji (step dalam sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response; Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata; Salah tafsir yang lazim mengenai fungsi alih (zero/pole) dan impulse response; Teknik pengukuran yang terkait dengan fungsi alih (zero/pole) dan impulse response. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fungsi alih (zero/pole) pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response. Ruang subbab berikutnya ("Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fungsi alih (zero/pole) dalam besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response") dan subbab berikutnya ("Salah tafsir yang lazim mengenai fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai fungsi alih (zero/pole) dalam besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan fungsi alih (zero/pole) dalam besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai fungsi alih (zero/pole) dan impulse response") dan subbab berikutnya ("Sintesis sementara mengenai fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fungsi alih (zero/pole) dalam besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian sinyal uji (step, ramp, impulse, sinusoida). Matematika dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sinyal uji (step, ramp, impulse, sinusoida). Matematika; Mekanisme sinyal uji (step, ramp, impulse, sinusoida). Matematika langkah demi langkah; Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sinyal uji (step, ramp, impulse, sinusoida). Matematika dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sinyal uji (step dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata</li>
    <li>Pokok hubungan dasar sinyal uji (step pada subbab ini</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata. Ruang subbab sebelumnya ("Pengertian sinyal uji (step, ramp, impulse, sinusoida). Matematika dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme sinyal uji (step, ramp, impulse, sinusoida). Matematika langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme sinyal uji (step, ramp, impulse, sinusoida). Matematika langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sinyal uji (step dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sinyal uji (step, ramp, impulse, sinusoida). Matematika") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sinyal uji (step pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme sinyal uji (step, ramp, impulse, sinusoida). Matematika langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sinyal uji (step dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika") dan subbab berikutnya ("Pertanyaan terbuka terkait sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sinyal uji (step dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: sinyal uji (step, ramp, impulse, sinusoida). Matematika pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian fungsi alih (zero/pole) dan impulse response dan kedudukannya dalam bab ini; Mekanisme fungsi alih (zero/pole) dan impulse response langkah demi langkah; Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response; Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian fungsi alih (zero/pole) dan impulse response dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian fungsi alih (zero/pole) dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response. Ruang subbab berikutnya ("Mekanisme fungsi alih (zero/pole) dan impulse response langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme fungsi alih (zero/pole) dan impulse response langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme fungsi alih (zero/pole) dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response langkah demi langkah pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Pengertian fungsi alih (zero/pole) dan impulse response dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fungsi alih (zero/pole) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Mekanisme fungsi alih (zero/pole) dan impulse response langkah demi langkah") dan subbab berikutnya ("Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fungsi alih (zero/pole) dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada kasus nyata pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response") dan subbab berikutnya ("Batas keabsahan dan kegagalan model fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok kegagalan model fungsi alih (zero/pole) pada subbab ini</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fungsi alih (zero/pole) dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model fungsi alih (zero/pole) dan impulse response") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response; Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata; Sejarah singkat pemahaman tentang fungsi alih (zero/pole) dan impulse response; Perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dan impulse response. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung fungsi alih (zero/pole) pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan fungsi alih (zero/pole) dalam pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada kasus nyata pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung fungsi alih (zero/pole) dan impulse response") dan subbab berikutnya ("Sejarah singkat pemahaman tentang fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang fungsi alih (zero/pole) dalam pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Penerapan fungsi alih (zero/pole) dan impulse response pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dalam pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang fungsi alih (zero/pole) dan impulse response") dan subbab berikutnya ("Sintesis sementara mengenai fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai fungsi alih (zero/pole) dan impulse response</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai fungsi alih (zero/pole) dalam pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response</li>
    <li>Pokok impulse response pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar fungsi alih (zero/pole) dan impulse response. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam fungsi alih (zero/pole) dan impulse response") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Di sini model disusun sebagai fungsi alih dan ruang keadaan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian di sini model disusun sebagai fungsi alih dan ruang keadaan dan kedudukannya dalam bab ini; Mekanisme di sini model disusun sebagai fungsi alih dan ruang keadaan langkah demi langkah; Penerapan di sini model disusun sebagai fungsi alih dan ruang keadaan pada kasus nyata; Salah tafsir yang lazim mengenai di sini model disusun sebagai fungsi alih dan ruang keadaan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan di sini model disusun sebagai fungsi alih dan ruang keadaan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian di sini model disusun sebagai fungsi alih dan ruang keadaan dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian di sini model disusun sebagai fungsi alih dalam di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab berikutnya ("Mekanisme di sini model disusun sebagai fungsi alih dan ruang keadaan langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme di sini model disusun sebagai fungsi alih dan ruang keadaan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme di sini model disusun sebagai fungsi alih dalam di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab sebelumnya ("Pengertian di sini model disusun sebagai fungsi alih dan ruang keadaan dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan di sini model disusun sebagai fungsi alih dan ruang keadaan pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan di sini model disusun sebagai fungsi alih dan ruang keadaan pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan di sini model disusun sebagai fungsi alih dalam di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan pada kasus nyata pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini di sini model disusun sebagai fungsi alih dan ruang keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme di sini model disusun sebagai fungsi alih dan ruang keadaan langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai di sini model disusun sebagai fungsi alih dan ruang keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai di sini model disusun sebagai fungsi alih dan ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai di sini model disusun sebagai fungsi alih dalam di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab sebelumnya ("Penerapan di sini model disusun sebagai fungsi alih dan ruang keadaan pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait di sini model disusun sebagai fungsi alih dan ruang keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait di sini model disusun sebagai fungsi alih dan ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait di sini model disusun sebagai fungsi alih dalam di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai di sini model disusun sebagai fungsi alih dan ruang keadaan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan di sini model disusun sebagai fungsi alih dan ruang keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan di sini model disusun sebagai fungsi alih dan ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan di sini model disusun sebagai fungsi alih dalam di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait di sini model disusun sebagai fungsi alih dan ruang keadaan") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam di sini model disusun sebagai fungsi alih dan ruang keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam di sini model disusun sebagai fungsi alih dan ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam di sini model disusun sebagai fungsi alih dalam di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan di sini model disusun sebagai fungsi alih dan ruang keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian pemodelan matematis: sistem mekanik (massa-pegas-peredam) dan kedudukannya dalam bab ini; Mekanisme pemodelan matematis: sistem mekanik (massa-pegas-peredam) langkah demi langkah; Bukti, data, dan contoh pendukung pemodelan matematis: sistem mekanik (massa-pegas-peredam); Batas keabsahan dan kegagalan model pemodelan matematis: sistem mekanik (massa-pegas-peredam). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pemodelan matematis: sistem mekanik (massa-pegas-peredam) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme pemodelan matematis: sistem mekanik (massa-pegas-peredam) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme pemodelan matematis: sistem mekanik (massa-pegas-peredam) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme pemodelan matematis: sistem mekanik (massa-pegas-peredam) langkah demi langkah dalam contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Pengertian pemodelan matematis: sistem mekanik (massa-pegas-peredam) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung pemodelan matematis: sistem mekanik (massa-pegas-peredam) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Mekanisme pemodelan matematis: sistem mekanik (massa-pegas-peredam) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Pokok kegagalan model pemodelan matematis: sistem mekanik (massa-pegas-peredam) pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung pemodelan matematis: sistem mekanik (massa-pegas-peredam)") dan subbab berikutnya ("Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model pemodelan matematis: sistem mekanik (massa-pegas-peredam)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Batas keabsahan uraian tentang linearisasi sekitar titik operasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian linearisasi sekitar titik operasi dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar linearisasi sekitar titik operasi; Penerapan linearisasi sekitar titik operasi pada kasus nyata; Salah tafsir yang lazim mengenai linearisasi sekitar titik operasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang linearisasi sekitar titik operasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian linearisasi sekitar titik operasi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian linearisasi sekitar titik operasi dalam batas keabsahan uraian tentang linearisasi sekitar titik operasi</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang linearisasi sekitar titik operasi. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar linearisasi sekitar titik operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang linearisasi sekitar titik operasi</li>
    <li>Pokok hubungan dasar linearisasi sekitar titik operasi pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang linearisasi sekitar titik operasi. Ruang subbab sebelumnya ("Pengertian linearisasi sekitar titik operasi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan linearisasi sekitar titik operasi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan linearisasi sekitar titik operasi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan linearisasi sekitar titik operasi pada kasus nyata dalam batas keabsahan uraian tentang linearisasi sekitar titik operasi</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang linearisasi sekitar titik operasi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar linearisasi sekitar titik operasi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai linearisasi sekitar titik operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai linearisasi sekitar titik operasi dalam batas keabsahan uraian tentang linearisasi sekitar titik operasi</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang linearisasi sekitar titik operasi. Ruang subbab sebelumnya ("Penerapan linearisasi sekitar titik operasi pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam linearisasi sekitar titik operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam linearisasi sekitar titik operasi dalam batas keabsahan uraian tentang linearisasi sekitar titik operasi</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang linearisasi sekitar titik operasi. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian representasi ruang keadaan (state, input, output) — konversi TF dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF; Penerapan representasi ruang keadaan (state, input, output) — konversi TF pada kasus nyata; Salah tafsir yang lazim mengenai representasi ruang keadaan (state, input, output) — konversi TF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian representasi ruang keadaan (state, input, output) — konversi TF dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian representasi ruang keadaan (state dalam parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung representasi ruang keadaan (state pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Pengertian representasi ruang keadaan (state, input, output) — konversi TF dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan representasi ruang keadaan (state, input, output) — konversi TF pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan representasi ruang keadaan (state, input, output) — konversi TF pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan representasi ruang keadaan (state dalam parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada kasus nyata pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Salah tafsir yang lazim mengenai representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai representasi ruang keadaan (state dalam parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan representasi ruang keadaan (state, input, output) — konversi TF pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait representasi ruang keadaan (state dalam parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian sinyal uji (step, ramp, impulse, sinusoida). Matematika dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika; Batas keabsahan dan kegagalan model sinyal uji (step, ramp, impulse, sinusoida). Matematika; Pertanyaan terbuka terkait sinyal uji (step, ramp, impulse, sinusoida). Matematika. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sinyal uji (step, ramp, impulse, sinusoida). Matematika dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sinyal uji (step dalam salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sinyal uji (step pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sinyal uji (step, ramp, impulse, sinusoida). Matematika dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok kegagalan model sinyal uji (step pada subbab ini</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sinyal uji (step, ramp, impulse, sinusoida). Matematika") dan subbab berikutnya ("Pertanyaan terbuka terkait sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sinyal uji (step dalam salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sinyal uji (step, ramp, impulse, sinusoida). Matematika") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sinyal uji (step dalam salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sinyal uji (step, ramp, impulse, sinusoida). Matematika") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sinyal uji (step, ramp, impulse, sinusoida). Matematika</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sinyal uji (step dalam salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika</li>
    <li>Pokok ramp pada subbab ini</li>
    <li>Pokok impulse pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang sinyal uji (step, ramp, impulse, sinusoida). Matematika dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sinyal uji (step, ramp, impulse, sinusoida). Matematika") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui penerapan linearisasi sekitar titik operasi pada kasus nyata; Batas keabsahan dan kegagalan model linearisasi sekitar titik operasi; Sejarah singkat pemahaman tentang linearisasi sekitar titik operasi; Teknik pengukuran yang terkait dengan linearisasi sekitar titik operasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan linearisasi sekitar titik operasi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan linearisasi sekitar titik operasi pada kasus nyata dalam keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model linearisasi sekitar titik operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model linearisasi sekitar titik operasi pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan linearisasi sekitar titik operasi pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang linearisasi sekitar titik operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang linearisasi sekitar titik operasi dalam keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model linearisasi sekitar titik operasi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan linearisasi sekitar titik operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan linearisasi sekitar titik operasi dalam keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang linearisasi sekitar titik operasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam linearisasi sekitar titik operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam linearisasi sekitar titik operasi dalam keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan linearisasi sekitar titik operasi dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar di sini model disusun sebagai fungsi alih dan ruang keadaan; Mekanisme di sini model disusun sebagai fungsi alih dan ruang keadaan langkah demi langkah; Bukti, data, dan contoh pendukung di sini model disusun sebagai fungsi alih dan ruang keadaan; Pertanyaan terbuka terkait di sini model disusun sebagai fungsi alih dan ruang keadaan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar di sini model disusun sebagai fungsi alih dan ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok hubungan dasar di sini model disusun sebagai fungsi alih pada subbab ini</li>
    <li>Pokok ruang keadaan pada subbab ini</li>
    <li>Kerangka: galat tunak ditentukan tipe sistem dan bentuk masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme di sini model disusun sebagai fungsi alih dan ruang keadaan langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme di sini model disusun sebagai fungsi alih dan ruang keadaan langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme di sini model disusun sebagai fungsi alih dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan langkah demi langkah pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar di sini model disusun sebagai fungsi alih dan ruang keadaan") dan subbab berikutnya ("Bukti, data, dan contoh pendukung di sini model disusun sebagai fungsi alih dan ruang keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung di sini model disusun sebagai fungsi alih dan ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung di sini model disusun sebagai fungsi alih pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab sebelumnya ("Mekanisme di sini model disusun sebagai fungsi alih dan ruang keadaan langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait di sini model disusun sebagai fungsi alih dan ruang keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait di sini model disusun sebagai fungsi alih dan ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait di sini model disusun sebagai fungsi alih dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung di sini model disusun sebagai fungsi alih dan ruang keadaan") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan di sini model disusun sebagai fungsi alih dan ruang keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan di sini model disusun sebagai fungsi alih dan ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan di sini model disusun sebagai fungsi alih dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait di sini model disusun sebagai fungsi alih dan ruang keadaan") dan subbab berikutnya ("Sintesis sementara mengenai di sini model disusun sebagai fungsi alih dan ruang keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai di sini model disusun sebagai fungsi alih dan ruang keadaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai di sini model disusun sebagai fungsi alih dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan</li>
    <li>Pokok ruang keadaan pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: di sini model disusun sebagai fungsi alih dan ruang keadaan. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan di sini model disusun sebagai fungsi alih dan ruang keadaan") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian representasi ruang keadaan (state, input, output) — konversi TF dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar representasi ruang keadaan (state, input, output) — konversi TF; Batas keabsahan dan kegagalan model representasi ruang keadaan (state, input, output) — konversi TF; Salah tafsir yang lazim mengenai representasi ruang keadaan (state, input, output) — konversi TF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian representasi ruang keadaan (state, input, output) — konversi TF dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian representasi ruang keadaan (state dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok hubungan dasar representasi ruang keadaan (state pada subbab ini</li>
    <li>Pokok input pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Pengertian representasi ruang keadaan (state, input, output) — konversi TF dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok kegagalan model representasi ruang keadaan (state pada subbab ini</li>
    <li>Pokok input pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; kerangka kerja terkait: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Salah tafsir yang lazim mengenai representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai representasi ruang keadaan (state dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait representasi ruang keadaan (state dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan representasi ruang keadaan (state dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait representasi ruang keadaan (state, input, output) — konversi TF") dan subbab berikutnya ("Sintesis sementara mengenai representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai representasi ruang keadaan (state, input, output) — konversi TF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai representasi ruang keadaan (state dalam perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF</li>
    <li>Pokok input pada subbab ini</li>
    <li>Pokok output) — konversi TF pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami representasi ruang keadaan (state, input, output) — konversi TF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan representasi ruang keadaan (state, input, output) — konversi TF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Bukti dan data mengenai linearisasi sekitar titik operasi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian linearisasi sekitar titik operasi dan kedudukannya dalam bab ini; Mekanisme linearisasi sekitar titik operasi langkah demi langkah; Sejarah singkat pemahaman tentang linearisasi sekitar titik operasi; Teknik pengukuran yang terkait dengan linearisasi sekitar titik operasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai linearisasi sekitar titik operasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian linearisasi sekitar titik operasi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian linearisasi sekitar titik operasi dalam bukti dan data mengenai linearisasi sekitar titik operasi</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai linearisasi sekitar titik operasi. Ruang subbab berikutnya ("Mekanisme linearisasi sekitar titik operasi langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme linearisasi sekitar titik operasi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme linearisasi sekitar titik operasi langkah demi langkah dalam bukti dan data mengenai linearisasi sekitar titik operasi</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai linearisasi sekitar titik operasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian linearisasi sekitar titik operasi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang linearisasi sekitar titik operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang linearisasi sekitar titik operasi dalam bukti dan data mengenai linearisasi sekitar titik operasi</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai linearisasi sekitar titik operasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme linearisasi sekitar titik operasi langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan linearisasi sekitar titik operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan linearisasi sekitar titik operasi dalam bukti dan data mengenai linearisasi sekitar titik operasi</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai linearisasi sekitar titik operasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang linearisasi sekitar titik operasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam linearisasi sekitar titik operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam linearisasi sekitar titik operasi dalam bukti dan data mengenai linearisasi sekitar titik operasi</li>
    <li>Kerangka: PID menggabungkan koreksi kini, lampau, dan antisipasi; kerangka kerja terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai linearisasi sekitar titik operasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan linearisasi sekitar titik operasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui pengertian pemodelan matematis: sistem mekanik (massa-pegas-peredam) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar pemodelan matematis: sistem mekanik (massa-pegas-peredam); Salah tafsir yang lazim mengenai pemodelan matematis: sistem mekanik (massa-pegas-peredam); Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian pemodelan matematis: sistem mekanik (massa-pegas-peredam) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: margin gain dan fasa Bode mengukur kestabilan relatif</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Pokok hubungan dasar pemodelan matematis: sistem mekanik (massa-pegas-peredam) pada subbab ini</li>
    <li>Kerangka: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak; kerangka kerja terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Pengertian pemodelan matematis: sistem mekanik (massa-pegas-peredam) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; dimensi hitung terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar pemodelan matematis: sistem mekanik (massa-pegas-peredam)") dan subbab berikutnya ("Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai pemodelan matematis: sistem mekanik (massa-pegas-peredam)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PID menggabungkan koreksi kini, lampau, dan antisipasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait pemodelan matematis: sistem mekanik (massa-pegas-peredam)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: root locus Evans (1948): jejak kutub saat gain berubah; kerangka kerja terkait: fungsi transfer: rasio Laplace keluaran terhadap masukan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang pemodelan matematis: sistem mekanik (massa-pegas-peredam)") dan subbab berikutnya ("Sintesis sementara mengenai pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai pemodelan matematis: sistem mekanik (massa-pegas-peredam)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai pemodelan matematis: sistem mekanik (massa-pegas-peredam) dalam besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam)</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: kriteria Routh-Hurwitz membaca kestabilan dari kolom pertama</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada pemodelan matematis: sistem mekanik (massa-pegas-peredam) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan pemodelan matematis: sistem mekanik (massa-pegas-peredam)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan" (Bidang Teknik Mesin, cabang Kontrol Mekatronika dan Robotika, kelompok Teori Sistem Kendali). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: galat tunak ditentukan tipe sistem dan bentuk masukan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: margin gain dan fasa Bode mengukur kestabilan relatif; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: fungsi transfer: rasio Laplace keluaran terhadap masukan; kerangka kerja terkait: root locus Evans (1948): jejak kutub saat gain berubah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sistem orde dua: overshoot dan waktu puncak dari zeta dan omega-n; dimensi hitung terkait: PD dan lead memperbaiki transien; PI dan lag memperbaiki tunak</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: model Matematika Sistem Fisik: Fungsi Alih dan Ruang Keadaan dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
