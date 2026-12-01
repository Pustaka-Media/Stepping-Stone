<h1>Kontrol Torsi dan Kecepatan: Vector Control</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> FOC (field-oriented control); direct torque control (DTC); coordinate transformation (Clarke, Park); SVPWM (space vector PWM). TIDAK membahas vector control untuk DC motor (dibahas di Buku 30, rumpun Penggerak Elektrik dan Kontrol Motor)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park); Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah; Penerapan coordinate transformation (Clarke, Park) pada kasus nyata; Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok hubungan dasar coordinate transformation (Clarke pada subbab ini</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme coordinate transformation (Clarke dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan coordinate transformation (Clarke, Park) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan coordinate transformation (Clarke dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai coordinate transformation (Clarke dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang coordinate transformation (Clarke dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Pertanyaan terbuka seputar FOC (field-oriented control)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui penerapan FOC (field-oriented control) pada kasus nyata; Batas keabsahan dan kegagalan model FOC (field-oriented control); Pertanyaan terbuka terkait FOC (field-oriented control); Teknik pengukuran yang terkait dengan FOC (field-oriented control). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar FOC (field-oriented control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan FOC (field-oriented control) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FOC (field-oriented control) pada kasus nyata dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Pokok kegagalan model FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan FOC (field-oriented control) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait FOC (field-oriented control) dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar FOC (field-oriented control). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model FOC (field-oriented control)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan FOC (field-oriented control) dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait FOC (field-oriented control)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam FOC (field-oriented control) dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan FOC (field-oriented control)") dan subbab berikutnya ("Sintesis sementara mengenai FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai FOC (field-oriented control) dalam pertanyaan terbuka seputar FOC (field-oriented control)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teknik analisis terkait coordinate transformation (Clarke, Park)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park); Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah; Batas keabsahan dan kegagalan model coordinate transformation (Clarke, Park); Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait coordinate transformation (Clarke, Park) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok hubungan dasar coordinate transformation (Clarke pada subbab ini</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme coordinate transformation (Clarke dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok kegagalan model coordinate transformation (Clarke pada subbab ini</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai coordinate transformation (Clarke dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang coordinate transformation (Clarke dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan coordinate transformation (Clarke dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke dalam teknik analisis terkait coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Bukti dan data mengenai SVPWM (space vector PWM)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SVPWM (space vector PWM); Bukti, data, dan contoh pendukung SVPWM (space vector PWM); Penerapan SVPWM (space vector PWM) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai SVPWM (space vector PWM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SVPWM (space vector PWM) dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Pokok hubungan dasar SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab sebelumnya ("Pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") dan subbab berikutnya ("Penerapan SVPWM (space vector PWM) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan SVPWM (space vector PWM) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SVPWM (space vector PWM) pada kasus nyata dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SVPWM (space vector PWM) dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan SVPWM (space vector PWM) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM) dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SVPWM (space vector PWM)") dan subbab berikutnya ("Sintesis sementara mengenai SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SVPWM (space vector PWM) dalam bukti dan data mengenai SVPWM (space vector PWM)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai SVPWM (space vector PWM). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Besaran dan hubungan kunci pada direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui mekanisme direct torque control (DTC) langkah demi langkah; Bukti, data, dan contoh pendukung direct torque control (DTC); Penerapan direct torque control (DTC) pada kasus nyata; Pertanyaan terbuka terkait direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme direct torque control (DTC) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme direct torque control (DTC) langkah demi langkah dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada direct torque control (DTC). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada direct torque control (DTC). Ruang subbab sebelumnya ("Mekanisme direct torque control (DTC) langkah demi langkah") dan subbab berikutnya ("Penerapan direct torque control (DTC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan direct torque control (DTC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan direct torque control (DTC) pada kasus nyata dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada direct torque control (DTC). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") dan subbab berikutnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait direct torque control (DTC) dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan direct torque control (DTC) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang direct torque control (DTC) dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada direct torque control (DTC). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait direct torque control (DTC)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam direct torque control (DTC) dalam besaran dan hubungan kunci pada direct torque control (DTC)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bukti dan data mengenai direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar direct torque control (DTC); Bukti, data, dan contoh pendukung direct torque control (DTC); Salah tafsir yang lazim mengenai direct torque control (DTC); Pertanyaan terbuka terkait direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai direct torque control (DTC)</li>
    <li>Pokok hubungan dasar direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai direct torque control (DTC). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai direct torque control (DTC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai direct torque control (DTC). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar direct torque control (DTC)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai direct torque control (DTC) dalam bukti dan data mengenai direct torque control (DTC)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai direct torque control (DTC). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") dan subbab berikutnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait direct torque control (DTC) dalam bukti dan data mengenai direct torque control (DTC)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam direct torque control (DTC) dalam bukti dan data mengenai direct torque control (DTC)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai direct torque control (DTC). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Contoh penerapan gagasan SVPWM (space vector PWM)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar SVPWM (space vector PWM); Bukti, data, dan contoh pendukung SVPWM (space vector PWM); Pertanyaan terbuka terkait SVPWM (space vector PWM); Sejarah singkat pemahaman tentang SVPWM (space vector PWM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan SVPWM (space vector PWM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Pokok hubungan dasar SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan SVPWM (space vector PWM). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") dan subbab berikutnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SVPWM (space vector PWM) dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan SVPWM (space vector PWM). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SVPWM (space vector PWM) dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan SVPWM (space vector PWM). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM) dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SVPWM (space vector PWM)") dan subbab berikutnya ("Sintesis sementara mengenai SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SVPWM (space vector PWM) dalam contoh penerapan gagasan SVPWM (space vector PWM)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan SVPWM (space vector PWM). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Model teoretis untuk direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian direct torque control (DTC) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung direct torque control (DTC); Penerapan direct torque control (DTC) pada kasus nyata; Salah tafsir yang lazim mengenai direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian direct torque control (DTC) dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk direct torque control (DTC). Ruang subbab sebelumnya ("Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan direct torque control (DTC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan direct torque control (DTC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan direct torque control (DTC) pada kasus nyata dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung direct torque control (DTC)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai direct torque control (DTC) dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan direct torque control (DTC) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan direct torque control (DTC) dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk direct torque control (DTC). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") dan subbab berikutnya ("Sintesis sementara mengenai direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai direct torque control (DTC) dalam model teoretis untuk direct torque control (DTC)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk direct torque control (DTC). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pertanyaan terbuka seputar direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian direct torque control (DTC) dan kedudukannya dalam bab ini; Mekanisme direct torque control (DTC) langkah demi langkah; Salah tafsir yang lazim mengenai direct torque control (DTC); Pertanyaan terbuka terkait direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian direct torque control (DTC) dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar direct torque control (DTC). Ruang subbab berikutnya ("Mekanisme direct torque control (DTC) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme direct torque control (DTC) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme direct torque control (DTC) langkah demi langkah dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar direct torque control (DTC). Ruang subbab sebelumnya ("Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai direct torque control (DTC) dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar direct torque control (DTC). Ruang subbab sebelumnya ("Mekanisme direct torque control (DTC) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait direct torque control (DTC) dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar direct torque control (DTC). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai direct torque control (DTC)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang direct torque control (DTC) dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait direct torque control (DTC)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan direct torque control (DTC) dalam pertanyaan terbuka seputar direct torque control (DTC)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar direct torque control (DTC). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Sejarah perkembangan pemahaman tentang FOC (field-oriented control)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian FOC (field-oriented control) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar FOC (field-oriented control); Bukti, data, dan contoh pendukung FOC (field-oriented control); Penerapan FOC (field-oriented control) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang FOC (field-oriented control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian FOC (field-oriented control) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian FOC (field-oriented control) dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control)</li>
    <li>Pokok hubungan dasar FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control). Ruang subbab sebelumnya ("Pengertian FOC (field-oriented control) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar FOC (field-oriented control)") dan subbab berikutnya ("Penerapan FOC (field-oriented control) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Penerapan FOC (field-oriented control) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FOC (field-oriented control) pada kasus nyata dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung FOC (field-oriented control)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang FOC (field-oriented control) dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang FOC (field-oriented control). Ruang subbab sebelumnya ("Penerapan FOC (field-oriented control) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang FOC (field-oriented control)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar FOC (field-oriented control); Penerapan FOC (field-oriented control) pada kasus nyata; Salah tafsir yang lazim mengenai FOC (field-oriented control); Sejarah singkat pemahaman tentang FOC (field-oriented control). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang FOC (field-oriented control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang FOC (field-oriented control)</li>
    <li>Pokok hubungan dasar FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan FOC (field-oriented control) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan FOC (field-oriented control) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FOC (field-oriented control) pada kasus nyata dalam batas keabsahan uraian tentang FOC (field-oriented control)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar FOC (field-oriented control)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai FOC (field-oriented control) dalam batas keabsahan uraian tentang FOC (field-oriented control)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan FOC (field-oriented control) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang FOC (field-oriented control) dalam batas keabsahan uraian tentang FOC (field-oriented control)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang FOC (field-oriented control) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai FOC (field-oriented control)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan FOC (field-oriented control) dalam batas keabsahan uraian tentang FOC (field-oriented control)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang FOC (field-oriented control). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini; Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah; Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park); Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian coordinate transformation (Clarke dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme coordinate transformation (Clarke dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang coordinate transformation (Clarke dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan coordinate transformation (Clarke dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pendalaman: coordinate transformation (Clarke, Park)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui mekanisme coordinate transformation (Clarke, Park) langkah demi langkah; Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park); Penerapan coordinate transformation (Clarke, Park) pada kasus nyata; Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: coordinate transformation (Clarke, Park) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme coordinate transformation (Clarke dalam pendalaman: coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: coordinate transformation (Clarke, Park)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung coordinate transformation (Clarke pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme coordinate transformation (Clarke, Park) langkah demi langkah") dan subbab berikutnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan coordinate transformation (Clarke, Park) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan coordinate transformation (Clarke dalam pendalaman: coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai coordinate transformation (Clarke dalam pendalaman: coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai coordinate transformation (Clarke dalam pendalaman: coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini; Penerapan coordinate transformation (Clarke, Park) pada kasus nyata; Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park); Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Ruang subbab berikutnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan coordinate transformation (Clarke, Park) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian coordinate transformation (Clarke, Park) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan coordinate transformation (Clarke, Park) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Sintesis sementara mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai coordinate transformation (Clarke dalam studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: coordinate transformation (Clarke, Park) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park); Pertanyaan terbuka terkait coordinate transformation (Clarke, Park); Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park); Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung coordinate transformation (Clarke pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Ruang subbab berikutnya ("Pertanyaan terbuka terkait coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait coordinate transformation (Clarke dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan coordinate transformation (Clarke dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan coordinate transformation (Clarke, Park)") dan subbab berikutnya ("Sintesis sementara mengenai coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai coordinate transformation (Clarke, Park)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai coordinate transformation (Clarke dalam perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park)</li>
    <li>Pokok park) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami coordinate transformation (Clarke, Park) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam coordinate transformation (Clarke, Park)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar direct torque control (DTC); Penerapan direct torque control (DTC) pada kasus nyata; Batas keabsahan dan kegagalan model direct torque control (DTC); Sejarah singkat pemahaman tentang direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: direct torque control (DTC)</li>
    <li>Pokok hubungan dasar direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: direct torque control (DTC). Ruang subbab berikutnya ("Penerapan direct torque control (DTC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan direct torque control (DTC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan direct torque control (DTC) pada kasus nyata dalam pendalaman: direct torque control (DTC)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: direct torque control (DTC). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar direct torque control (DTC)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: direct torque control (DTC)</li>
    <li>Pokok kegagalan model direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: direct torque control (DTC). Ruang subbab sebelumnya ("Penerapan direct torque control (DTC) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang direct torque control (DTC) dalam pendalaman: direct torque control (DTC)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: direct torque control (DTC). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model direct torque control (DTC)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan direct torque control (DTC) dalam pendalaman: direct torque control (DTC)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Salah tafsir yang lazim tentang direct torque control (DTC)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian direct torque control (DTC) dan kedudukannya dalam bab ini; Mekanisme direct torque control (DTC) langkah demi langkah; Penerapan direct torque control (DTC) pada kasus nyata; Batas keabsahan dan kegagalan model direct torque control (DTC). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang direct torque control (DTC) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian direct torque control (DTC) dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang direct torque control (DTC). Ruang subbab berikutnya ("Mekanisme direct torque control (DTC) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme direct torque control (DTC) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme direct torque control (DTC) langkah demi langkah dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian direct torque control (DTC) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan direct torque control (DTC) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan direct torque control (DTC) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan direct torque control (DTC) pada kasus nyata dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang direct torque control (DTC). Ruang subbab sebelumnya ("Mekanisme direct torque control (DTC) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Pokok kegagalan model direct torque control (DTC) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang direct torque control (DTC) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan direct torque control (DTC) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait direct torque control (DTC) dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang direct torque control (DTC). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model direct torque control (DTC)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam direct torque control (DTC)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam direct torque control (DTC) dalam salah tafsir yang lazim tentang direct torque control (DTC)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang direct torque control (DTC). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait direct torque control (DTC)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar SVPWM (space vector PWM); Penerapan SVPWM (space vector PWM) pada kasus nyata; Batas keabsahan dan kegagalan model SVPWM (space vector PWM); Pertanyaan terbuka terkait SVPWM (space vector PWM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami SVPWM (space vector PWM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</li>
    <li>Pokok hubungan dasar SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan SVPWM (space vector PWM) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan SVPWM (space vector PWM) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SVPWM (space vector PWM) pada kasus nyata dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</li>
    <li>Pokok kegagalan model SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Ruang subbab sebelumnya ("Penerapan SVPWM (space vector PWM) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SVPWM (space vector PWM) dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: VFD mengatur kecepatan lewat frekuensi dan tegangan</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SVPWM (space vector PWM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM) dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SVPWM (space vector PWM). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Mekanisme di balik SVPWM (space vector PWM)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui besaran penentu dan hubungan dasar SVPWM (space vector PWM); Mekanisme SVPWM (space vector PWM) langkah demi langkah; Bukti, data, dan contoh pendukung SVPWM (space vector PWM); Salah tafsir yang lazim mengenai SVPWM (space vector PWM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik SVPWM (space vector PWM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Pokok hubungan dasar SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik SVPWM (space vector PWM). Ruang subbab berikutnya ("Mekanisme SVPWM (space vector PWM) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme SVPWM (space vector PWM) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SVPWM (space vector PWM) langkah demi langkah dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik SVPWM (space vector PWM). Ruang subbab sebelumnya ("Mekanisme SVPWM (space vector PWM) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SVPWM (space vector PWM) dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik SVPWM (space vector PWM). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SVPWM (space vector PWM)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SVPWM (space vector PWM) dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik SVPWM (space vector PWM). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SVPWM (space vector PWM)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SVPWM (space vector PWM) dalam mekanisme di balik SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; kerangka kerja terkait: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik SVPWM (space vector PWM). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Model teoretis untuk FOC (field-oriented control)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui bukti, data, dan contoh pendukung FOC (field-oriented control); Penerapan FOC (field-oriented control) pada kasus nyata; Batas keabsahan dan kegagalan model FOC (field-oriented control); Teknik pengukuran yang terkait dengan FOC (field-oriented control). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk FOC (field-oriented control) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk FOC (field-oriented control). Ruang subbab berikutnya ("Penerapan FOC (field-oriented control) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan FOC (field-oriented control) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan FOC (field-oriented control) pada kasus nyata dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk FOC (field-oriented control). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung FOC (field-oriented control)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Pokok kegagalan model FOC (field-oriented control) pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk FOC (field-oriented control). Ruang subbab sebelumnya ("Penerapan FOC (field-oriented control) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan FOC (field-oriented control) dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk FOC (field-oriented control). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model FOC (field-oriented control)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam FOC (field-oriented control) dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; dimensi hitung terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk FOC (field-oriented control). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan FOC (field-oriented control)") dan subbab berikutnya ("Sintesis sementara mengenai FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai FOC (field-oriented control)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai FOC (field-oriented control) dalam model teoretis untuk FOC (field-oriented control)</li>
    <li>Kerangka: VFD mengatur kecepatan lewat frekuensi dan tegangan; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk FOC (field-oriented control). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam FOC (field-oriented control)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SVPWM (space vector PWM); Pertanyaan terbuka terkait SVPWM (space vector PWM); Sejarah singkat pemahaman tentang SVPWM (space vector PWM). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SVPWM (space vector PWM) dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: kendali skalar menjaga rasio V/f tetap</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Pokok hubungan dasar SVPWM (space vector PWM) pada subbab ini</li>
    <li>Kerangka: kendali skalar menjaga rasio V/f tetap; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ruang subbab sebelumnya ("Pengertian SVPWM (space vector PWM) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SVPWM (space vector PWM) dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SVPWM (space vector PWM)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SVPWM (space vector PWM) dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SVPWM (space vector PWM)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SVPWM (space vector PWM) dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor loop tertutup: akurasi torsi di atas 95%; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SVPWM (space vector PWM)") dan subbab berikutnya ("Sintesis sementara mengenai SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai SVPWM (space vector PWM)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SVPWM (space vector PWM) dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM)</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada SVPWM (space vector PWM). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SVPWM (space vector PWM)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Kontrol Torsi dan Kecepatan: Vector Control" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Penggerak Elektrik dan Kontrol Motor). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini; Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: soft starter membatasi arus dan torsi saat start; kerangka kerja terkait: vektor tanpa sensor mengestimasi keadaan motor dari model</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: hukum kubik: daya kipas-pompa sebanding putaran pangkat tiga; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; dimensi hitung terkait: soft starter membatasi arus dan torsi saat start</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: vektor tanpa sensor mengestimasi keadaan motor dari model; kerangka kerja terkait: vektor loop tertutup: akurasi torsi di atas 95%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: kontrol Torsi dan Kecepatan: Vector Control. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
