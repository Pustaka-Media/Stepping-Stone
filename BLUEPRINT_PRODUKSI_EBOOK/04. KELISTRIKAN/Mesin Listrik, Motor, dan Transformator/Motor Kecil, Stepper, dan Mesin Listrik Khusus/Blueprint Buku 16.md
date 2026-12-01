<h1>Motor Stepper: Bipolar vs Unipolar</h1>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Stepper motor (1.8°/step, 200 steps/rev); bipolar (H-bridge) vs unipolar (center-tap); driver A4988; microstepping; torque curve; aplikasi CNC dan 3D printer. TIDAK membahas servo (dibahas di Buku 17, rumpun Motor Kecil, Stepper, dan Mesin Listrik Khusus)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok bukti dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Pendalaman: stepper motor (1.8°/step, 200 steps/rev)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian stepper motor (1.8°/step, 200 steps/rev) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev); Penerapan stepper motor (1.8°/step, 200 steps/rev) pada kasus nyata; Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: stepper motor (1.8°/step, 200 steps/rev) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian stepper motor (1.8°/step, 200 steps/rev) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: stepper motor (1.8°/step, 200 steps/rev) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok hubungan dasar stepper motor (1.8°/step pada subbab ini</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Pengertian stepper motor (1.8°/step, 200 steps/rev) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan stepper motor (1.8°/step, 200 steps/rev) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan stepper motor (1.8°/step, 200 steps/rev) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: stepper motor (1.8°/step, 200 steps/rev) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan stepper motor (1.8°/step, 200 steps/rev) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai stepper motor (1.8°/step dalam pendalaman: stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: stepper motor (1.8°/step, 200 steps/rev) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Salah tafsir yang lazim tentang microstepping</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar microstepping; Mekanisme microstepping langkah demi langkah; Penerapan microstepping pada kasus nyata; Salah tafsir yang lazim mengenai microstepping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang microstepping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Pokok hubungan dasar microstepping pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme microstepping langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme microstepping langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme microstepping langkah demi langkah dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar microstepping") dan subbab berikutnya ("Penerapan microstepping pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan microstepping pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan microstepping pada kasus nyata dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang microstepping. Ruang subbab sebelumnya ("Mekanisme microstepping langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai microstepping dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan microstepping pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait microstepping dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang microstepping. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai microstepping") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan microstepping dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang microstepping. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait microstepping") dan subbab berikutnya ("Sintesis sementara mengenai microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai microstepping dalam salah tafsir yang lazim tentang microstepping</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap); Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah; Bukti, data, dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bipolar (H-bridge) vs unipolar (center-tap) dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok hubungan dasar bipolar (H-bridge) vs unipolar (center-tap) pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap) pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap) dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan bipolar (H-bridge) vs unipolar (center-tap) dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait driver A4988</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar driver A4988; Mekanisme driver A4988 langkah demi langkah; Penerapan driver A4988 pada kasus nyata; Batas keabsahan dan kegagalan model driver A4988. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait driver A4988 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar driver A4988</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait driver A4988</li>
    <li>Pokok hubungan dasar driver A4988 pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait driver A4988. Ruang subbab berikutnya ("Mekanisme driver A4988 langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme driver A4988 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme driver A4988 langkah demi langkah dalam teknik analisis terkait driver A4988</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait driver A4988. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar driver A4988") dan subbab berikutnya ("Penerapan driver A4988 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan driver A4988 pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan driver A4988 pada kasus nyata dalam teknik analisis terkait driver A4988</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait driver A4988 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme driver A4988 langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model driver A4988") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model driver A4988</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait driver A4988</li>
    <li>Pokok kegagalan model driver A4988 pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait driver A4988 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan driver A4988 pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai driver A4988") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai driver A4988</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai driver A4988 dalam teknik analisis terkait driver A4988</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait driver A4988. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model driver A4988") dan subbab berikutnya ("Sejarah singkat pemahaman tentang driver A4988") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang driver A4988</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang driver A4988 dalam teknik analisis terkait driver A4988</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait driver A4988. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai driver A4988") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam driver A4988") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam driver A4988</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam driver A4988 dalam teknik analisis terkait driver A4988</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait driver A4988. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang driver A4988") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Keterkaitan torque curve dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian torque curve dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar torque curve; Batas keabsahan dan kegagalan model torque curve; Pertanyaan terbuka terkait torque curve. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan torque curve dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian torque curve dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian torque curve dalam keterkaitan torque curve dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan torque curve dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan torque curve dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar torque curve pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan torque curve dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian torque curve dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan torque curve dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model torque curve pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan torque curve dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar torque curve") dan subbab berikutnya ("Pertanyaan terbuka terkait torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait torque curve dalam keterkaitan torque curve dengan bahasan lain di buku ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan torque curve dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model torque curve") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam torque curve dalam keterkaitan torque curve dengan bahasan lain di buku ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan torque curve dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer; Mekanisme aplikasi CNC dan 3D printer langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi CNC dan 3D printer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi CNC dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok hubungan dasar aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi CNC dan 3D printer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi CNC dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi CNC pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi CNC dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbandingan pendekatan dalam memahami torque curve</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar torque curve; Mekanisme torque curve langkah demi langkah; Bukti, data, dan contoh pendukung torque curve; Pertanyaan terbuka terkait torque curve. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami torque curve sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Pokok hubungan dasar torque curve pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami torque curve dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme torque curve langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme torque curve langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme torque curve langkah demi langkah dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami torque curve. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar torque curve") dan subbab berikutnya ("Bukti, data, dan contoh pendukung torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung torque curve pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami torque curve. Ruang subbab sebelumnya ("Mekanisme torque curve langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait torque curve dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami torque curve. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung torque curve") dan subbab berikutnya ("Sejarah singkat pemahaman tentang torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang torque curve dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami torque curve dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait torque curve") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan torque curve dalam perbandingan pendekatan dalam memahami torque curve</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami torque curve dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini; Mekanisme aplikasi CNC dan 3D printer langkah demi langkah; Penerapan aplikasi CNC dan 3D printer pada kasus nyata; Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi CNC dan 3D printer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi CNC dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ruang subbab berikutnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi CNC dan 3D printer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi CNC dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi CNC dan 3D printer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi CNC dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada kasus nyata pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi CNC dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi CNC dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev); Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah; Batas keabsahan dan kegagalan model stepper motor (1.8°/step, 200 steps/rev); Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok hubungan dasar stepper motor (1.8°/step pada subbab ini</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme stepper motor (1.8°/step dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok 200 steps/rev) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok kegagalan model stepper motor (1.8°/step pada subbab ini</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai stepper motor (1.8°/step dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang stepper motor (1.8°/step dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan stepper motor (1.8°/step dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai stepper motor (1.8°/step dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: stepper motor (1.8°/step, 200 steps/rev) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Batas keabsahan uraian tentang aplikasi CNC dan 3D printer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer; Mekanisme aplikasi CNC dan 3D printer langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer; Sejarah singkat pemahaman tentang aplikasi CNC dan 3D printer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi CNC dan 3D printer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok hubungan dasar aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Ruang subbab berikutnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi CNC dan 3D printer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi CNC dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer langkah demi langkah pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok kegagalan model aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Mekanisme aplikasi CNC dan 3D printer langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi CNC dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi CNC dalam batas keabsahan uraian tentang aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi CNC dan 3D printer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi CNC dan 3D printer</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer; Penerapan aplikasi CNC dan 3D printer pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi CNC dan 3D printer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi CNC dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi CNC dan 3D printer dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok hubungan dasar aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Pengertian aplikasi CNC dan 3D printer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi CNC dan 3D printer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi CNC dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada kasus nyata pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok kegagalan model aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi CNC dan 3D printer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi CNC dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi CNC dan 3D printer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi CNC dan 3D printer") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi CNC dalam aplikasi CNC dan 3D printer</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi CNC dan 3D printer. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev); Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah; Bukti, data, dan contoh pendukung stepper motor (1.8°/step, 200 steps/rev); Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok hubungan dasar stepper motor (1.8°/step pada subbab ini</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ruang subbab berikutnya ("Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme stepper motor (1.8°/step dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung stepper motor (1.8°/step pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Mekanisme stepper motor (1.8°/step, 200 steps/rev) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai stepper motor (1.8°/step dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam stepper motor (1.8°/step dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk stepper motor (1.8°/step, 200 steps/rev) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai stepper motor (1.8°/step, 200 steps/rev)") dan subbab berikutnya ("Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai stepper motor (1.8°/step, 200 steps/rev)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai stepper motor (1.8°/step dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev)</li>
    <li>Pokok 200 steps/rev) pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk stepper motor (1.8°/step, 200 steps/rev). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam stepper motor (1.8°/step, 200 steps/rev)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Perbandingan pendekatan dalam memahami microstepping</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar microstepping; Penerapan microstepping pada kasus nyata; Salah tafsir yang lazim mengenai microstepping; Pertanyaan terbuka terkait microstepping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami microstepping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Pokok hubungan dasar microstepping pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan microstepping pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan microstepping pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan microstepping pada kasus nyata dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar microstepping") dan subbab berikutnya ("Salah tafsir yang lazim mengenai microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai microstepping dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami microstepping. Ruang subbab sebelumnya ("Penerapan microstepping pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait microstepping dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai microstepping") dan subbab berikutnya ("Sejarah singkat pemahaman tentang microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang microstepping dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait microstepping") dan subbab berikutnya ("Sintesis sementara mengenai microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai microstepping dalam perbandingan pendekatan dalam memahami microstepping</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Batas keabsahan uraian tentang microstepping</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar microstepping; Mekanisme microstepping langkah demi langkah; Bukti, data, dan contoh pendukung microstepping; Batas keabsahan dan kegagalan model microstepping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang microstepping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang microstepping</li>
    <li>Pokok hubungan dasar microstepping pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme microstepping langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Mekanisme microstepping langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme microstepping langkah demi langkah dalam batas keabsahan uraian tentang microstepping</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang microstepping. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar microstepping") dan subbab berikutnya ("Bukti, data, dan contoh pendukung microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang microstepping</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung microstepping pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang microstepping. Ruang subbab sebelumnya ("Mekanisme microstepping langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang microstepping</li>
    <li>Pokok kegagalan model microstepping pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang microstepping. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung microstepping") dan subbab berikutnya ("Pertanyaan terbuka terkait microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait microstepping dalam batas keabsahan uraian tentang microstepping</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang microstepping. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model microstepping") dan subbab berikutnya ("Sejarah singkat pemahaman tentang microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang microstepping dalam batas keabsahan uraian tentang microstepping</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait microstepping") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam microstepping dalam batas keabsahan uraian tentang microstepping</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang microstepping. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap); Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah; Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian bipolar (H-bridge) vs unipolar (center-tap) dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok hubungan dasar bipolar (H-bridge) vs unipolar (center-tap) pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Pengertian bipolar (H-bridge) vs unipolar (center-tap) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Pokok kegagalan model bipolar (H-bridge) vs unipolar (center-tap) pada subbab ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Mekanisme bipolar (H-bridge) vs unipolar (center-tap) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap) dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap) dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap) dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap)</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada bipolar (H-bridge) vs unipolar (center-tap). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Torque curve</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui batas keabsahan dan kegagalan model torque curve; Salah tafsir yang lazim mengenai torque curve; Sejarah singkat pemahaman tentang torque curve; Perbandingan dengan pendekatan lain dalam torque curve. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan torque curve sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam torque curve</li>
    <li>Pokok kegagalan model torque curve pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam torque curve. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai torque curve dalam torque curve</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam torque curve. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model torque curve") dan subbab berikutnya ("Sejarah singkat pemahaman tentang torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang torque curve dalam torque curve</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini torque curve dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai torque curve") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam torque curve dalam torque curve</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam torque curve. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang torque curve") dan subbab berikutnya ("Sintesis sementara mengenai torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai torque curve</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai torque curve dalam torque curve</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam torque curve. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam torque curve") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap); Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap); Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap); Perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model bipolar (H-bridge) vs unipolar (center-tap) pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap) dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap) dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; dimensi hitung terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap) dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: torsi tahan stepper unggul di bawah 300 rpm</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang bipolar (H-bridge) vs unipolar (center-tap)") dan subbab berikutnya ("Sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai bipolar (H-bridge) vs unipolar (center-tap) dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan bipolar (H-bridge) vs unipolar (center-tap) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam bipolar (H-bridge) vs unipolar (center-tap)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sejarah perkembangan pemahaman tentang microstepping</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui bukti, data, dan contoh pendukung microstepping; Penerapan microstepping pada kasus nyata; Batas keabsahan dan kegagalan model microstepping; Sejarah singkat pemahaman tentang microstepping. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang microstepping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung microstepping pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: microstepping menghaluskan langkah sampai ±0,1 derajat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang microstepping. Ruang subbab berikutnya ("Penerapan microstepping pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan microstepping pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan microstepping pada kasus nyata dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang microstepping. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung microstepping") dan subbab berikutnya ("Batas keabsahan dan kegagalan model microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Pokok kegagalan model microstepping pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang microstepping dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan microstepping pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang microstepping dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang microstepping. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model microstepping") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam microstepping dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang microstepping. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang microstepping") dan subbab berikutnya ("Sintesis sementara mengenai microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai microstepping</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai microstepping dalam sejarah perkembangan pemahaman tentang microstepping</li>
    <li>Kerangka: servo berumpan balik encoder dengan kendali PID; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang microstepping. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam microstepping") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer; Penerapan aplikasi CNC dan 3D printer pada kasus nyata; Pertanyaan terbuka terkait aplikasi CNC dan 3D printer; Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi CNC dan 3D printer pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</li>
    <li>Pokok hubungan dasar aplikasi CNC pada subbab ini</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Ruang subbab berikutnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi CNC dan 3D printer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi CNC dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</li>
    <li>Pokok 3D printer pada kasus nyata pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi CNC dan 3D printer pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi CNC dan 3D printer") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi CNC dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: BLDC berefisiensi 85-90% lewat komutasi elektronik; kerangka kerja terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Ruang subbab sebelumnya ("Penerapan aplikasi CNC dan 3D printer pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi CNC dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi CNC dan 3D printer") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi CNC dan 3D printer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi CNC dalam studi kasus: aplikasi CNC dan 3D printer pada sistem nyata</li>
    <li>Pokok 3D printer pada subbab ini</li>
    <li>Kerangka: stepper standar 1,8 derajat per langkah; 0,9 setengah langkah; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi CNC dan 3D printer pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi CNC dan 3D printer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Motor Stepper: Bipolar vs Unipolar" (Bidang Kelistrikan, cabang Mesin Listrik, Motor, dan Transformator, kelompok Motor Kecil, Stepper, dan Mesin Listrik Khusus). Isi bab bergerak melalui mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; dimensi hitung terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: sensor Hall atau back-EMF membaca posisi rotor BLDC; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: servo berumpan balik encoder dengan kendali PID</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: microstepping menghaluskan langkah sampai ±0,1 derajat; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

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
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; kerangka kerja terkait: BLDC berefisiensi 85-90% lewat komutasi elektronik</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p></p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: torsi tahan stepper unggul di bawah 300 rpm; dimensi hitung terkait: sensor Hall atau back-EMF membaca posisi rotor BLDC</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p></p>

  <h4>Rumus &amp; prosedur</h4>
  <p></p>

  <h4>Contoh &amp; latihan</h4>
  <p></p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: motor Stepper: Bipolar vs Unipolar. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p></p>

  </details>

</details>
